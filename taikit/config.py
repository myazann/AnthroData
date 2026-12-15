"""Paths, settings and the fixed facts about the study's nine questions."""
from __future__ import annotations

import os
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPLORE_URL = "https://institute.anthropic.com/your-thoughts-on-ai/explore/"


@dataclass(frozen=True)
class Taxonomy:
    qkey: str   # explorer key: "q4" or "q4.2"
    list: str   # taxonomy name in the data's `tags.list`


@dataclass(frozen=True)
class Question:
    q: int
    label: str        # `tags.question` in the data
    title: str        # heading the explorer uses
    asked: str        # wording from the About page
    taxonomies: tuple[Taxonomy, ...] = field(default_factory=tuple)


QUESTIONS: tuple[Question, ...] = (
    Question(1, "The last thing they used AI for", "The last thing you used AI for",
             "To start, what's the last thing you used AI for?",
             (Taxonomy("q1", "What they used AI for"),)),
    Question(2, "Their most memorable moment with AI", "Your most memorable moment with AI",
             "Can you tell me about your most memorable moment with AI?",
             (Taxonomy("q2", "What the moment was about"),)),
    Question(3, "A time AI made something better", "A time AI made something better",
             "Tell me about a time AI made something better, for you or for people around you. What happened?",
             (Taxonomy("q3", "What the better time was about"),)),
    Question(4, "A time AI made something worse", "A time AI made something worse",
             "On the flip side, tell me about a time AI made something worse, for you or for people around you. What happened?",
             (Taxonomy("q4", "What the worse time was about"), Taxonomy("q4.2", "What went wrong"))),
    Question(5, "What they won't use AI for, or are uneasy about", "What you hold back from using AI for",
             "Is there anything you've decided not to use AI for, or something you do use it for that makes you uneasy?",
             (Taxonomy("q5", "What they hold back from AI or feel uneasy about"),)),
    Question(6, "What they'd like AI to help change", "What you'd like AI to help change",
             "Given what you've seen, is there anything about how the world works (work, school, healthcare, government) that you'd like AI to help change?",
             (Taxonomy("q6", "The part of life they'd like changed"), Taxonomy("q6.2", "The kind of change they want"))),
    Question(7, "What they wouldn't want AI to change", "What you wouldn't want AI to change",
             "Conversely, is there anything you wouldn't want AI to change?",
             (Taxonomy("q7", "What they'd keep as it is"), Taxonomy("q7.2", "Why they'd keep it"))),
    Question(8, "What they'd want Anthropic to do", "What Anthropic should do differently",
             "Given that, is there anything you'd want Anthropic to do, or do differently?",
             (Taxonomy("q8", "What they want from Anthropic"),)),
    Question(9, "Anything else they wanted to share", "Anything else to add",
             "Is there anything else about AI or its role in your life or society that you think is important for us to understand? Anything we didn't cover that you'd like to share?",
             (Taxonomy("q9", "What they added"),)),
)

QUESTION_BY_LABEL = {qq.label: qq for qq in QUESTIONS}
TAXONOMY_BY_LIST = {t.list: (qq, t) for qq in QUESTIONS for t in qq.taxonomies}


def slugify(text: str) -> str:
    """Explorer-style slug: "AI's mind and moral status" -> "ai-s-mind-and-moral-status"."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def tag_slug(qkey: str, path: list[str]) -> str:
    """Explorer anchor for a tag, e.g. q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status.

    A top-level tag with a single child repeats its name in the data; the explorer
    shows that pair once, so consecutive duplicates collapse.
    """
    parts: list[str] = []
    for p in path:
        if not parts or parts[-1] != p:
            parts.append(p)
    return qkey + "-" + "--".join(slugify(p) for p in parts)


@dataclass
class Settings:
    parquet: Path
    db: Path
    default_topic: str
    lenses_dir: Path


def load_settings() -> Settings:
    cfg_path = Path(os.environ.get("TAI_CONFIG", ROOT / "tai.toml"))
    cfg = {}
    if cfg_path.exists():
        with open(cfg_path, "rb") as f:
            cfg = tomllib.load(f)

    def _path(key: str, default: str) -> Path:
        p = Path(os.environ.get("TAI_" + key.upper(), cfg.get(key, default)))
        return p if p.is_absolute() else (ROOT / p)

    return Settings(
        parquet=_path("parquet", "data/raw/transcripts.parquet"),
        db=_path("db", "data/thoughts.duckdb"),
        default_topic=os.environ.get(
            "TAI_DEFAULT_TOPIC",
            cfg.get("default_topic", "q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status"),
        ),
        lenses_dir=_path("lenses_dir", "lenses"),
    )
