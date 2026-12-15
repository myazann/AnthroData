"""Codebooks and coded samples.

A codebook is a TOML file in codebooks/ (see codebooks/ai-minds.toml). A coding file
is JSONL: one object per coded answer, keyed by the codebook's dimension keys, plus
`id`, `evidence_en` and `notes`. Single-choice dimensions hold a string; multi-choice
dimensions hold a list (an omitted multi-choice key means none).

Workflow (see README):
    ./tai codebook ai-minds --write                       # render codebooks/ai-minds.md
    ./tai codes draw ai-minds -n 100 --seed s01 --exclude codings/ai-minds/dev-ids.txt \
        --out codings/ai-minds/sample-01-frame.jsonl
    ./tai codes batch codings/ai-minds/sample-01-frame.jsonl --start 0 --size 25
    ./tai codes check codings/ai-minds/sample-01.jsonl
    ./tai codes summary codings/ai-minds/sample-01.jsonl --frame codings/ai-minds/sample-01-frame.jsonl
"""
from __future__ import annotations

import json
import math
import time
import tomllib
from pathlib import Path

import pandas as pd

from .config import ROOT
from .query import Corpus, Filters

CODEBOOKS = ROOT / "codebooks"
META_KEYS = {"id", "evidence_en", "notes", "coder", "codebook"}
# Span codebooks (unit_kind = "span"): one record per coded span inside a participant turn.
SPAN_KEYS = {"turn", "span", "none", "platform"}


def is_span(cb: dict) -> bool:
    return cb.get("unit_kind") == "span"


# ----------------------------------------------------------------- codebooks
def codebook_path(name: str) -> Path:
    p = Path(name)
    if p.suffix == ".toml" and p.exists():
        return p
    p = CODEBOOKS / f"{name}.toml"
    if not p.exists():
        raise SystemExit(f"No codebook {name!r} (looked for {p})")
    return p


def load_codebook(name: str) -> dict:
    with open(codebook_path(name), "rb") as f:
        cb = tomllib.load(f)
    for d in cb.get("dimension", []):
        if d.get("type") not in ("single", "multi"):
            raise SystemExit(f"Dimension {d.get('key')} needs type single or multi")
        d["codes"] = [c["code"] for c in d.get("code", [])]
        if len(set(d["codes"])) != len(d["codes"]):
            raise SystemExit(f"Dimension {d['key']} repeats a code")
    cb["dims"] = {d["key"]: d for d in cb["dimension"]}
    return cb


def render_markdown(cb: dict) -> str:
    out = [f"# {cb['title']}", "",
           f"Codebook `{cb['name']}` v{cb['version']}, drafted {cb['drafted']}. "
           + (f"Topic: `{cb['topic']}` (Q{cb['question']})." if cb.get("topic") else "Unit: span."), "",
           f"**Status.** {cb.get('status', '').strip()}", "",
           f"**Unit of analysis.** {cb['unit'].strip()}", ""]
    if cb.get("background"):
        out += [f"**Why these dimensions.** {cb['background'].strip()}", ""]
    out += ["## Instructions", "", cb["instructions"].strip(), "", "## Dimensions", ""]
    out.append("| Key | Type | Question |")
    out.append("|---|---|---|")
    for d in cb["dimension"]:
        out.append(f"| `{d['key']}` | {d['type']} | {d['question']} |")
    out.append("")
    for d in cb["dimension"]:
        kind = "one code" if d["type"] == "single" else "any number of codes"
        out += [f"### `{d['key']}`: {d['label']} ({kind})", "", d["question"], ""]
        if d.get("rules"):
            out += [f"*Rule.* {d['rules'].strip()}", ""]
        out += ["| Code | Definition | Example (paraphrased) |", "|---|---|---|"]
        for c in d.get("code", []):
            ex = "; ".join(c.get("examples", []))
            out.append(f"| `{c['code']}` | {c['definition']} | {ex} |")
        out.append("")
    if cb.get("open_issues"):
        out += ["## Open issues", ""] + [f"- {x}" for x in cb["open_issues"]] + [""]
    out += ["## Record format", "",
            ("One JSON object per span, in a `.jsonl` file. An interview with no span gets one record "
             '`{"id": "...", "none": true}`:' if is_span(cb) else
             "One JSON object per answer, in a `.jsonl` file:"), "", "```json",
            json.dumps(example_record(cb), ensure_ascii=False), "```", ""]
    return "\n".join(out)


def example_record(cb: dict) -> dict:
    rec = {"id": "r1-xxxxxxxx"}
    if is_span(cb):
        rec.update(turn=12, span="exact words copied from that participant turn")
    for d in cb["dimension"]:
        rec[d["key"]] = d["codes"][0] if d["type"] == "single" else []
    if not is_span(cb):
        rec["evidence_en"] = "English paraphrase of the passage behind the main codes"
    rec["notes"] = ""
    return rec


def draw_interviews(corpus: Corpus, cb: dict, n: int, seed: str, exclude: set[str],
                    f: Filters | None = None) -> tuple[pd.DataFrame, dict]:
    """Random whole interviews for a span codebook. Only the language filter applies."""
    f = f or Filters()
    cond, params = "", []
    if f.lang:
        cond = f"WHERE language IN ({','.join('?' * len(f.lang))})"
        params = list(f.lang)
    df = corpus.con.execute(f"""
        SELECT id, language, country, user_chars FROM interviews {cond}
        ORDER BY hash(id || ':' || ?)""", params + [str(seed)]).df()
    frame_size = len(df)
    df = df[~df.id.isin(exclude)]
    sample = df.head(n).reset_index(drop=True)
    turns = corpus.con.execute(
        "SELECT id, idx, role, text FROM turns WHERE id IN (SELECT unnest(?)) ORDER BY id, idx",
        [sample.id.tolist()]).df()
    by = {i: g[["idx", "role", "text"]].to_dict("records") for i, g in turns.groupby("id")}
    sample["turns"] = sample.id.map(by)
    sample.insert(0, "n", range(1, len(sample) + 1))
    meta = {
        "codebook": f"{cb['name']}@{cb['version']}", "frame": "whole interviews, all turns",
        "frame_size": frame_size, "excluded": int(frame_size - len(df)), "seed": str(seed),
        "n": len(sample), "filters": "language " + "/".join(f.lang) if f.lang else "none",
        "drawn_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "order": "hash(id || ':' || seed), excluded ids removed, first n kept",
    }
    return sample, meta


def validate_spans(codes: pd.DataFrame, cb: dict, frame: pd.DataFrame | None = None) -> list[str]:
    errs = []
    if "id" not in codes:
        return ["no id column"]
    texts = {}
    if frame is not None:
        for _, fr in frame.iterrows():
            texts[fr["id"]] = {int(t["idx"]): t["text"] for t in fr["turns"] if t["role"] == "user"}
        missing = sorted(set(frame.id) - set(codes.id))
        extra = sorted(set(codes.id) - set(frame.id))
        if missing:
            errs.append(f"{len(missing)} frame ids have no record: {missing[:8]}")
        if extra:
            errs.append(f"{len(extra)} coded ids not in frame: {extra[:8]}")
    known = set(cb["dims"]) | META_KEYS | SPAN_KEYS
    errs += [f"unknown field {c!r}" for c in codes.columns if c not in known]
    empty = set()
    for n, r in enumerate(codes.to_dict("records"), 1):
        rid = r["id"]
        if r.get("none") is True:
            empty.add(rid)
            continue
        where = f"{rid} (line {n})"
        turn, span = r.get("turn"), r.get("span")
        if turn is None or (isinstance(turn, float) and math.isnan(turn)) or not isinstance(span, str) or not span:
            errs.append(f"{where}: needs turn and span")
            continue
        if rid in texts:
            t = texts[rid].get(int(turn))
            if t is None:
                errs.append(f"{where}: turn {int(turn)} is not a participant turn")
            elif span not in t:
                errs.append(f"{where}: span not found verbatim in turn {int(turn)}: {span[:40]!r}")
        for key, d in cb["dims"].items():
            v = r.get(key)
            if d["type"] == "single":
                if not isinstance(v, str) or v not in d["codes"]:
                    errs.append(f"{where}: {key}={v!r} not in {d['codes']}")
            else:
                vals = [] if v is None or (isinstance(v, float) and math.isnan(v)) else v
                if not isinstance(vals, list) or [x for x in vals if x not in d["codes"]]:
                    errs.append(f"{where}: {key} has unknown codes {vals}")
    both = empty & set(codes[codes.get("none", False) != True].id) if "none" in codes else set()
    if both:
        errs.append(f"ids marked none that also have spans: {sorted(both)[:8]}")
    return errs


# ------------------------------------------------------------------ samples
def draw(corpus: Corpus, cb: dict, n: int, seed: str, exclude: set[str],
         f: Filters | None = None) -> tuple[pd.DataFrame, dict]:
    """Random answers from the codebook's topic, with located answer text."""
    topic = corpus.topic(cb["topic"])
    hits, hp = corpus.hits_sql(topic, f)
    q = int(cb["question"])
    df = corpus.con.execute(f"""
        SELECT h.id, h.q, h.is_main AS tag_main, i.language, i.country, i.country_name, i.region,
               s.user_words, s.answer
        FROM ({hits}) h
        JOIN interviews i ON i.id = h.id
        JOIN segments s ON s.id = h.id AND s.q = h.q
        WHERE h.q = ? AND s.answer IS NOT NULL
        ORDER BY hash(h.id || ':' || ?)""", hp + [q, str(seed)]).df()
    frame_size = len(df)
    df = df[~df.id.isin(exclude)]
    sample = df.head(n).reset_index(drop=True)
    sample.insert(0, "n", range(1, len(sample) + 1))
    meta = {
        "codebook": f"{cb['name']}@{cb['version']}", "topic": cb["topic"], "question": q,
        "frame": f"interviews with the topic tag whose Q{q} answer was located",
        "frame_size": frame_size, "excluded": int(frame_size - len(df)),
        "seed": str(seed), "n": len(sample), "filters": (f or Filters()).describe(),
        "drawn_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "order": "hash(id || ':' || q || ':' || seed), excluded ids removed, first n kept",
    }
    return sample, meta


def read_jsonl(path: str | Path) -> pd.DataFrame:
    rows = []
    with open(path, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"{path}:{i}: invalid JSON ({e})")
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- validation
def validate(codes: pd.DataFrame, cb: dict, frame: pd.DataFrame | None = None) -> list[str]:
    if is_span(cb):
        return validate_spans(codes, cb, frame)
    errs = []
    if "id" not in codes:
        return ["no id column"]
    dup = codes.id[codes.id.duplicated()].tolist()
    if dup:
        errs.append(f"duplicate ids: {dup}")
    if frame is not None:
        missing = sorted(set(frame.id) - set(codes.id))
        extra = sorted(set(codes.id) - set(frame.id))
        if missing:
            errs.append(f"{len(missing)} frame ids not coded: {missing[:8]}")
        if extra:
            errs.append(f"{len(extra)} coded ids not in frame: {extra[:8]}")
    known = set(cb["dims"]) | META_KEYS
    for col in codes.columns:
        if col not in known:
            errs.append(f"unknown field {col!r}")
    for _, r in codes.iterrows():
        rid = r["id"]
        for key, d in cb["dims"].items():
            v = r.get(key)
            if d["type"] == "single":
                if not isinstance(v, str):
                    errs.append(f"{rid}: {key} missing")
                elif v not in d["codes"]:
                    errs.append(f"{rid}: {key}={v!r} not in {d['codes']}")
            else:
                vals = [] if v is None or (isinstance(v, float) and math.isnan(v)) else v
                if not isinstance(vals, list):
                    errs.append(f"{rid}: {key} should be a list")
                    continue
                bad = [x for x in vals if x not in d["codes"]]
                if bad:
                    errs.append(f"{rid}: {key} has unknown codes {bad}")
                if len(set(vals)) != len(vals):
                    errs.append(f"{rid}: {key} repeats a code")
        if r.get("relevance") == "none":
            for key, d in cb["dims"].items():
                if key in ("relevance", "confidence", "flags"):
                    continue
                v = r.get(key)
                if d["type"] == "single" and v != "not-stated":
                    errs.append(f"{rid}: relevance none but {key}={v}")
                if d["type"] == "multi" and isinstance(v, list) and v:
                    errs.append(f"{rid}: relevance none but {key}={v}")
        ev = r.get("evidence_en")
        if not isinstance(ev, str) or not ev.strip():
            errs.append(f"{rid}: evidence_en missing")
    return errs


def normalized(codes: pd.DataFrame, cb: dict) -> pd.DataFrame:
    df = codes.copy()
    for key, d in cb["dims"].items():
        if d["type"] == "multi":
            if key not in df:
                df[key] = [[] for _ in range(len(df))]
            df[key] = df[key].map(lambda v: v if isinstance(v, list) else [])
    return df


# ------------------------------------------------------------------- summary
def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def _pct(x: float) -> str:
    return "–" if x != x else f"{100 * x:.0f}%"


def summary_markdown(codes: pd.DataFrame, cb: dict, frame: pd.DataFrame | None = None,
                     by: str | None = None) -> str:
    df = normalized(codes, cb)
    if frame is not None:
        keep = [c for c in ("id", "language", "country", "region", "tag_main", "user_words") if c in frame]
        df = df.merge(frame[keep], on="id", how="left")
        df["lang_group"] = df["language"].map(lambda x: "English" if x == "en" else "other languages")
    n = len(df)
    rel = df[df.relevance != "none"]
    nr = len(rel)
    out = [f"# Coded sample summary: {cb['title']}", "",
           f"{n} answers coded with `{cb['name']}` v{cb['version']}. "
           "Shares carry Wilson 95% intervals. They describe this sample only: no weighting, "
           "one coder, no agreement check yet.", ""]
    if frame is not None and "language" in df:
        langs = df.language.value_counts()
        out.append("Languages in the sample: " + ", ".join(f"{k} {v}" for k, v in langs.items()) + ".")
        if "tag_main" in df:
            out.append(f"The topic tag was the answer's main focus in {int(df.tag_main.sum())} of {n}.")
        out.append("")
    for key, d in cb["dims"].items():
        base = df if key in ("relevance", "confidence", "flags") else rel
        nb = len(base)
        label = "all coded answers" if base is df else "answers with relevance central or passing"
        out += [f"## `{key}`: {d['label']}", "", f"Base: {nb} {label}.", ""]
        if d["type"] == "single":
            counts = base[key].value_counts()
            rows = [(c, int(counts.get(c, 0))) for c in d["codes"]]
        else:
            rows = [(c, int(base[key].map(lambda v, c=c: c in v).sum())) for c in d["codes"]]
            rows.append(("(none)", int(base[key].map(lambda v: len(v) == 0).sum())))
        out += ["| Code | n | Share | 95% CI |", "|---|---:|---:|---:|"]
        for c, k in rows:
            lo, hi = wilson(k, nb)
            out.append(f"| {c} | {k} | {_pct(k / nb if nb else float('nan'))} | {_pct(lo)}–{_pct(hi)} |")
        if d["type"] == "multi":
            out.append("")
            out.append("Multi-choice: an answer can carry several codes, so shares do not sum to 100%.")
        out.append("")
    # Cross-tabs that matter for this codebook's questions.
    for a, b in (("experience", "moral"), ("experience", "future")):
        if a in df and b in df:
            ct = pd.crosstab(rel[a], rel[b])
            ct = ct.reindex(index=[c for c in cb["dims"][a]["codes"] if c in ct.index],
                            columns=[c for c in cb["dims"][b]["codes"] if c in ct.columns])
            out += [f"## `{a}` × `{b}` (counts; base {nr} relevant answers)", "",
                    "| " + a + " \\ " + b + " | " + " | ".join(ct.columns) + " |",
                    "|---|" + "---:|" * len(ct.columns)]
            for idx, row in ct.iterrows():
                out.append(f"| {idx} | " + " | ".join(str(int(v)) for v in row) + " |")
            out.append("")
    if by and by in df:
        out += [f"## By `{by}` (single-choice dimensions; base: relevant answers in each group)", ""]
        for key, d in cb["dims"].items():
            if d["type"] != "single" or key in ("relevance", "confidence"):
                continue
            ct = pd.crosstab(rel[key], rel[by])
            ct = ct.reindex([c for c in d["codes"] if c in ct.index])
            out += [f"**{key}**", "", "| code | " + " | ".join(str(c) for c in ct.columns) + " |",
                    "|---|" + "---:|" * len(ct.columns)]
            tot = ct.sum()
            for idx, row in ct.iterrows():
                out.append(f"| {idx} | " + " | ".join(
                    f"{int(v)} ({_pct(v / tot[c]) if tot[c] else '–'})" for c, v in row.items()) + " |")
            out.append("")
    return "\n".join(out)


def review_frame(codes: pd.DataFrame, cb: dict, frame: pd.DataFrame) -> pd.DataFrame:
    """Codes joined to answer text, multi-choice codes as 'a; b', for spreadsheet review."""
    df = normalized(codes, cb)
    for key, d in cb["dims"].items():
        if d["type"] == "multi":
            df[key] = df[key].map(lambda v: "; ".join(v))
    cols = ["id"] + list(cb["dims"]) + [c for c in ("evidence_en", "notes") if c in df]
    out = frame[["n", "id", "language", "country", "tag_main", "user_words", "answer"]].merge(
        df[cols], on="id", how="left")
    return out[["n", "id", "language", "country", "tag_main", "user_words"] + cols[1:] + ["answer"]]
