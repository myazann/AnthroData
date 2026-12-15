"""Plain-text and Markdown rendering for terminal output and exports."""
from __future__ import annotations

import re
import shutil
import textwrap

import pandas as pd

from .config import QUESTIONS

QTITLE = {qq.q: qq.title for qq in QUESTIONS}
_SENT = re.compile(r"(?<=[.?!。？！؟])\s+")


def width() -> int:
    return max(60, min(110, shutil.get_terminal_size((100, 20)).columns))


def pct(x, digits: int = 1) -> str:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return "–"
    return f"{100 * x:.{digits}f}%"


def wrap(text: str, indent: str = "  ", w: int | None = None) -> str:
    w = w or width()
    out = []
    for para in (text or "").split("\n"):
        para = para.strip()
        if not para:
            if out and out[-1] != "":
                out.append("")
            continue
        out.append(textwrap.fill(para, w, initial_indent=indent, subsequent_indent=indent))
    return "\n".join(out).rstrip()


def question_tail(text: str | None, max_chars: int = 240) -> str:
    """The question part of an interviewer turn: its last sentence or two."""
    if not isinstance(text, str) or not text:
        return ""
    sents = [s for s in _SENT.split(text.strip()) if s]
    tail: list[str] = []
    for s in reversed(sents):
        if tail and len(" ".join([s] + tail)) > max_chars:
            break
        tail.insert(0, s)
    out = " ".join(tail)
    return ("… " if len(tail) < len(sents) else "") + out


def tag_line(tags: list[dict]) -> str:
    """'Label*' marks the main tag; nested tags show as Parent › Child."""
    if not tags:
        return "(no tags)"
    slugs = {t["slug"] for t in tags}
    parts = []
    for t in tags:
        # Skip a parent when one of its children is listed (the child names it).
        if any(s.startswith(t["slug"] + "--") for s in slugs):
            continue
        parts.append(t["label"] + ("*" if t["main"] else ""))
    return ", ".join(dict.fromkeys(parts))


def table(df: pd.DataFrame, cols: list[tuple[str, str, str]], max_rows: int | None = None) -> str:
    """cols: (column, header, format) where format is 'pct', 'int', 'float', 'lift' or 'str:N'."""
    if df is None or df.empty:
        return "  (none)"
    rows = df if max_rows is None else df.head(max_rows)
    cells = []
    for _, r in rows.iterrows():
        line = []
        for col, _, fmt in cols:
            v = r[col]
            if fmt == "pct":
                s = pct(v)
            elif fmt == "int":
                s = "–" if pd.isna(v) else f"{int(v):,}"
            elif fmt == "lift":
                s = "–" if pd.isna(v) else f"{v:.2f}×"
            elif fmt == "float":
                s = "–" if pd.isna(v) else f"{v:.2f}"
            elif fmt.startswith("str:"):
                n = int(fmt.split(":")[1])
                s = str(v) if v is not None else ""
                s = s if len(s) <= n else s[: n - 1] + "…"
            else:
                s = str(v)
            line.append(s)
        cells.append(line)
    heads = [h for _, h, _ in cols]
    widths = [max(len(h), *(len(c[i]) for c in cells)) for i, h in enumerate(heads)]
    right = [fmt in ("pct", "int", "lift", "float") for _, _, fmt in cols]

    def fmt_row(vals):
        return "  " + "  ".join(v.rjust(w) if r else v.ljust(w) for v, w, r in zip(vals, widths, right))

    out = [fmt_row(heads), "  " + "  ".join("─" * w for w in widths)]
    out += [fmt_row(c) for c in cells]
    if max_rows is not None and len(df) > max_rows:
        out.append(f"  … {len(df) - max_rows} more")
    return "\n".join(out)


def segment_block(r, full_question: bool = False, max_chars: int | None = None) -> str:
    w = width()
    cw = list(r["content_warnings"]) if r["content_warnings"] is not None else []
    head = f"── {r['id']} · {r['country_name']} · {r['language_name']} · Q{r['q']} {QTITLE[r['q']]}"
    if cw:
        head += f" · ⚠ {', '.join(cw)}"
    head = head + " " + "─" * max(0, w - len(head) - 1)
    lines = [head]
    qt = r.get("question_text")
    if isinstance(qt, str) and qt:
        lines.append(wrap("Interviewer: " + (qt if full_question else question_tail(qt)), "  ", w))
    ans = r.get("answer")
    if ans is None or (isinstance(ans, float) and pd.isna(ans)):
        lines.append("  (answer not located: this question's turn was not found in the transcript;"
                     f" read it with `tai show {r['id']}`)")
    else:
        if max_chars and len(ans) > max_chars:
            ans = ans[:max_chars].rstrip() + f" … [{len(ans) - max_chars} more chars]"
        lines.append(wrap("Participant: " + ans, "  ", w))
    lines.append(f"  tags in Q{r['q']}: {tag_line(r.get('tags_in_q') or [])}")
    return "\n".join(lines)


def transcript_text(tr: dict, only_q: int | None = None, show_tags: bool = True) -> str:
    m, turns, tags = tr["meta"], tr["turns"], tr["tags"]
    w = width()
    cw = list(m["content_warnings"]) if m["content_warnings"] is not None else []
    out = [f"{m['id']} · {m['country_name']} ({m['country']}) · {m['region']} · {m['language_name']}"
           f" · {int(m['n_turns'])} turns · {int(m['user_words']):,} participant words"
           f" · questions located: {m['n_anchors']}/9" + (f" · ⚠ {', '.join(cw)}" if cw else "")]
    by_q: dict[int, list] = {}
    for _, t in tags.iterrows():
        by_q.setdefault(int(t["q"]), []).append(
            {"slug": t["slug"], "label": t["label"], "main": bool(t["is_main"]), "qkey": t["qkey"]})
    current = None
    for _, t in turns.iterrows():
        q = int(t["q"])
        if only_q is not None and q != only_q:
            continue
        if q != current:
            current = q
            title = "Greeting" if q == 0 else f"Q{q} · {QTITLE[q]}"
            bar = f"━━ {title} "
            out.append("\n" + bar + "━" * max(0, w - len(bar)))
            if show_tags and q in by_q:
                out.append(wrap("tags: " + tag_line(by_q[q]), "  ", w))
        who = "Interviewer" if t["role"] == "assistant" else "Participant"
        mark = " ◆" if t["is_anchor"] else ""
        out.append(f"\n  [{t['idx']}] {who}{mark}")
        out.append(wrap(t["text"], "    ", w))
    return "\n".join(out)


def segment_markdown(i: int, r) -> str:
    cw = list(r["content_warnings"]) if r["content_warnings"] is not None else []
    head = f"## {i}. {r['id']} · {r['country_name']} · {r['language']} · Q{r['q']}"
    lines = [head]
    if cw:
        lines.append(f"> Content warning: {', '.join(cw)}")
    if isinstance(r.get("question_text"), str):
        lines.append(f"**Interviewer:** {question_tail(r['question_text'])}")
    ans = r.get("answer")
    lines.append("**Participant:** " + (ans if isinstance(ans, str) else "_(answer not located in transcript)_"))
    if r.get("slugs") is not None and len(r["slugs"]):
        lines.append("*Topic tags:* " + ", ".join(r["slugs"]))
    return "\n\n".join(lines)
