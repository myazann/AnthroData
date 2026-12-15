"""Turn a topic spec (slug, explorer URL, label, lens, question) into a Topic.

Accepted specs
--------------
  q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status   explorer slug
  https://institute.anthropic.com/.../explore/#q9-...      explorer URL
  @digital-minds  (or digital-minds)                        lens file in lenses/
  q9  or  q4.2                                              every answer to that question
  "moral status"                                            label search (all matches, unioned)
  a+b+c                                                     union of several specs
"""
from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

# The explorer keeps older keys for two renamed Q5 categories.
SLUG_ALIASES = {
    "q5-private-and-sensitive-data": "q5-sharing-private-and-sensitive-data",
    "q5-expert-advice": "q5-health-money-and-legal-questions",
}


@dataclass
class Topic:
    spec: str
    name: str
    slugs: list[str] = field(default_factory=list)       # tag slugs, unioned
    questions: list[int] = field(default_factory=list)   # whole questions (all answers)
    match: str | None = None                             # regex over answers -> also included
    match_questions: list[int] = field(default_factory=list)
    description: str = ""
    notes: list[str] = field(default_factory=list)       # how the spec was resolved

    @property
    def tag_based(self) -> bool:
        return bool(self.slugs) and not self.questions and not self.match

    def describe(self) -> str:
        parts = []
        if self.slugs:
            parts.append(f"{len(self.slugs)} tag(s): " + ", ".join(self.slugs))
        if self.questions:
            parts.append("all answers to " + ", ".join(f"Q{q}" for q in self.questions))
        if self.match:
            scope = ", ".join(f"Q{q}" for q in self.match_questions) or "any question"
            parts.append(f"answers matching /{self.match}/ in {scope}")
        return "; ".join(parts)


def load_lens(path: Path) -> dict:
    with open(path, "rb") as f:
        lens = tomllib.load(f)
    lens.setdefault("name", path.stem)
    return lens


def list_lenses(lenses_dir: Path) -> dict[str, dict]:
    if not lenses_dir.exists():
        return {}
    return {p.stem: load_lens(p) for p in sorted(lenses_dir.glob("*.toml"))}


def _strip_url(spec: str) -> str:
    if "#" in spec and ("http" in spec or "explore" in spec):
        spec = spec.split("#", 1)[1]
    return spec.strip()


def _alias(slug: str) -> str:
    for old, new in SLUG_ALIASES.items():
        if slug == old or slug.startswith(old + "--"):
            return new + slug[len(old):]
    return slug


def resolve(spec: str, con, lenses_dir: Path) -> Topic:
    """Resolve `spec` against the taxonomy table on `con`."""
    raw = spec
    parts = [p for p in (s.strip() for s in _split_top(spec)) if p]
    if len(parts) > 1:
        topics = [resolve(p, con, lenses_dir) for p in parts]
        out = Topic(spec=raw, name=" + ".join(t.name for t in topics))
        for t in topics:
            out.slugs += [s for s in t.slugs if s not in out.slugs]
            out.questions += [q for q in t.questions if q not in out.questions]
            out.notes += t.notes
            if t.match:
                if out.match:
                    out.match = f"(?:{out.match})|(?:{t.match})"
                    out.match_questions = sorted(set(out.match_questions) | set(t.match_questions))
                else:
                    out.match, out.match_questions = t.match, list(t.match_questions)
        return out

    spec = _strip_url(parts[0] if parts else spec)
    lenses = list_lenses(lenses_dir)
    lens_name = spec[1:] if spec.startswith("@") else spec
    if lens_name in lenses:
        lens = lenses[lens_name]
        t = Topic(spec=raw, name=lens.get("name", lens_name), description=lens.get("description", ""))
        for s in lens.get("tags", []):
            s = _alias(s)
            if not con.execute("SELECT 1 FROM taxonomy WHERE slug = ?", [s]).fetchall():
                raise SystemExit(f"Lens {lens_name}: unknown tag slug {s}")
            t.slugs.append(s)
        t.questions = [int(q) for q in lens.get("questions", [])]
        t.match = lens.get("match")
        t.match_questions = [int(q) for q in lens.get("match_questions", [])]
        t.notes.append(f"lens {lens_name} ({lenses_dir / (lens_name + '.toml')})")
        return t
    if spec.startswith("@"):
        raise SystemExit(f"No lens named {lens_name} in {lenses_dir}")

    m = re.fullmatch(r"q([1-9])(?:\.2)?", spec.lower())
    if m:
        q = int(m.group(1))
        title = con.execute("SELECT any_value(title) FROM questions WHERE q = ?", [q]).fetchone()[0]
        return Topic(spec=raw, name=f"Q{q} · {title} (all answers)", questions=[q])

    slug = _alias(spec.lower())
    row = con.execute("SELECT slug, label, qkey FROM taxonomy WHERE slug = ?", [slug]).fetchone()
    if row:
        return Topic(spec=raw, name=f"{row[2]} · {_path_label(con, row[0])}", slugs=[row[0]])

    # Label search: exact label match first, then substring.
    rows = con.execute(
        "SELECT slug, qkey, label FROM taxonomy WHERE lower(label) = lower(?) ORDER BY qkey", [spec]).fetchall()
    how = "label"
    if not rows:
        rows = con.execute(
            "SELECT slug, qkey, label FROM taxonomy WHERE contains(lower(label), lower(?)) ORDER BY qkey, slug",
            [spec]).fetchall()
        how = "label containing"
    if not rows:
        raise SystemExit(
            f"No topic matches {spec!r}. Try `tai topics {spec}` or `tai topics` to browse slugs.")
    t = Topic(spec=raw, name=" + ".join(f"{r[1]} · {r[2]}" for r in rows) if len(rows) <= 3
              else f"{spec!r} ({len(rows)} tags)", slugs=[r[0] for r in rows])
    t.notes.append(f"{how} {spec!r} matched {len(rows)} tag(s): " + ", ".join(r[0] for r in rows))
    return t


def _split_top(spec: str) -> list[str]:
    """Split a union on "+" (labels can contain commas, never "+")."""
    return spec.split("+")


def _path_label(con, slug: str) -> str:
    path = con.execute("SELECT path FROM taxonomy WHERE slug = ?", [slug]).fetchone()[0]
    out: list[str] = []
    for p in path:
        if not out or out[-1] != p:
            out.append(p)
    return " / ".join(out)
