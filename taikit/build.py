"""Build the analysis database (DuckDB) from the released Parquet file.

Tables
------
interviews  one row per interview: country, region, language, sizes, warnings,
            n_anchors (how many of the nine main questions the splitter found)
turns       one row per turn, with `q` = the main question it belongs to (0 = greeting)
            and `is_anchor` = this interviewer turn asks the main question
segments    one row per (interview, question): where it sits in the transcript
            (first_idx, last_idx, anchor_idx = the interviewer turn asking it) and
            the participant's answer (all their turns under that question, joined)
tags        one row per tag on an interview, with the explorer slug
taxonomy    one row per tag slug, with counts and shares
questions   one row per taxonomy (12): question number, labels, wording, n_answered
countries, languages, meta
"""
from __future__ import annotations

import os
import time
from pathlib import Path

import duckdb
import pandas as pd

from . import segment
from .config import QUESTIONS, TAXONOMY_BY_LIST, Settings, tag_slug
from .countries import country_rows, language_rows


def _log(msg: str, t0: float) -> None:
    print(f"[{time.time() - t0:6.1f}s] {msg}", flush=True)


def _tag_definitions(con, src) -> pd.DataFrame:
    rows = con.execute(
        "SELECT DISTINCT g.question, g.list, g.path FROM (SELECT unnest(tags) AS g FROM read_parquet(?))",
        [str(src)]).fetchall()
    out = []
    for question, lst, path in rows:
        qq, tax = TAXONOMY_BY_LIST[lst]
        slug = tag_slug(tax.qkey, path)
        parent = tag_slug(tax.qkey, path[:-1]) if len(path) > 1 else None
        if parent == slug:  # "Health care / Health care": the child is its parent
            parent = tag_slug(tax.qkey, path[:-2]) if len(path) > 2 else None
        out.append({
            "question": question, "list": lst, "path_key": " / ".join(path),
            "q": qq.q, "qkey": tax.qkey, "slug": slug, "parent_slug": parent,
            "label": path[-1], "depth": len(path), "path": list(path),
        })
    return pd.DataFrame(out)


def build(settings: Settings, force: bool = False, workers: int | None = None) -> Path:
    src, dst = settings.parquet, settings.db
    if not src.exists():
        raise SystemExit(f"Parquet file not found: {src}")
    if dst.exists() and not force:
        raise SystemExit(f"{dst} exists; pass --force to rebuild")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.stem + ".building.duckdb")
    if tmp.exists():
        tmp.unlink()

    t0 = time.time()
    con = duckdb.connect(str(tmp))
    p = str(src)
    unnest_turns = "SELECT id, unnest(turns) AS t FROM read_parquet(?)"
    unnest_tags = "SELECT id, unnest(tags) AS g FROM read_parquet(?)"

    _log("splitting interviews by main question (parallel)", t0)
    anchors = pd.DataFrame(segment.segment_parquet(p, workers))
    con.register("anchors_df", anchors)
    con.execute("CREATE TABLE anchors AS SELECT * FROM anchors_df ORDER BY id, idx")
    con.unregister("anchors_df")

    # Long free text compresses about 3x with ZSTD; DuckDB leaves it raw by default.
    con.execute("SET force_compression = 'zstd'")
    _log("turns, assigned to questions", t0)
    con.execute(f"""
        CREATE TABLE turns AS
        SELECT r.id, r.t.idx AS idx, r.t.role AS role,
               coalesce(a.q, 0) AS q,
               coalesce(a.idx = r.t.idx, false) AS is_anchor,
               r.t.text AS text
        FROM ({unnest_turns}) r
        ASOF LEFT JOIN anchors a ON r.id = a.id AND r.t.idx >= a.idx
        ORDER BY r.id, idx""", [p])

    _log("per-question segments", t0)
    con.execute("""
        CREATE TABLE segments AS
        SELECT id, q,
               min(idx) AS first_idx, max(idx) AS last_idx,
               max(idx) FILTER (WHERE is_anchor) AS anchor_idx,
               count(*) FILTER (WHERE role = 'user') AS n_user_turns,
               coalesce(sum(length(text)) FILTER (WHERE role = 'user'), 0) AS user_chars,
               coalesce(sum(len(regexp_split_to_array(trim(text), '\\s+'))) FILTER (WHERE role = 'user'), 0) AS user_words,
               string_agg(text, chr(10) || chr(10) ORDER BY idx) FILTER (WHERE role = 'user') AS answer
        FROM turns
        WHERE q > 0
        GROUP BY id, q
        ORDER BY id, q""")
    con.execute("SET force_compression = 'auto'")

    _log("interviews table", t0)
    con.execute("CREATE TABLE countries (code VARCHAR, name VARCHAR, region VARCHAR)")
    con.executemany("INSERT INTO countries VALUES (?, ?, ?)", country_rows())
    con.execute("CREATE TABLE languages (code VARCHAR, name VARCHAR)")
    con.executemany("INSERT INTO languages VALUES (?, ?)", language_rows())
    con.execute("""
        CREATE TABLE interviews AS
        WITH u AS (
            SELECT id,
                   count(*) AS n_user_turns,
                   sum(length(text)) AS user_chars,
                   sum(len(regexp_split_to_array(trim(text), '\\s+'))) AS user_words
            FROM turns WHERE role = 'user' GROUP BY id),
        a AS (SELECT id, count(*) AS n_anchors FROM anchors GROUP BY id)
        SELECT i.id, i.country,
               coalesce(c.name, i.country) AS country_name,
               coalesce(c.region, 'Unknown') AS region,
               i.language, coalesce(l.name, i.language) AS language_name,
               i.n_turns, coalesce(u.n_user_turns, 0) AS n_user_turns,
               coalesce(u.user_words, 0) AS user_words, coalesce(u.user_chars, 0) AS user_chars,
               i.content_warnings, len(i.content_warnings) > 0 AS has_cw,
               coalesce(a.n_anchors, 0) AS n_anchors
        FROM (SELECT id, coalesce(country, '') AS country, language,
                     len(turns) AS n_turns, content_warnings
              FROM read_parquet(?)) i
        LEFT JOIN countries c ON c.code = i.country
        LEFT JOIN languages l ON l.code = i.language
        LEFT JOIN u USING (id)
        LEFT JOIN a USING (id)
        ORDER BY i.id""", [p])

    _log("tags and taxonomy", t0)
    defs = _tag_definitions(con, src)
    con.register("defs_df", defs)
    con.execute("CREATE TABLE tag_paths AS SELECT * FROM defs_df")
    con.unregister("defs_df")
    con.execute(f"""
        CREATE TABLE tags AS
        SELECT DISTINCT r.id, d.q, d.qkey, d.slug, d.parent_slug, d.label, d.depth,
               r.g.rank AS rank, r.g.rank = 'main' AS is_main, r.g.list AS list
        FROM ({unnest_tags}) r
        JOIN tag_paths d ON d.list = r.g.list AND d.path_key = array_to_string(r.g.path, ' / ')
        ORDER BY d.slug, r.id""", [p])
    # One canonical row per slug (the shortest path among duplicates).
    con.execute("""
        CREATE TABLE taxonomy AS
        WITH canon AS (
            SELECT DISTINCT ON (slug) slug, q, qkey, question, list, path, depth, label, parent_slug
            FROM tag_paths ORDER BY slug, depth),
        counts AS (
            SELECT slug, count(DISTINCT id) AS n,
                   count(DISTINCT id) FILTER (WHERE is_main) AS n_main
            FROM tags GROUP BY slug),
        answered AS (SELECT list, count(DISTINCT id) AS n_answered FROM tags GROUP BY list)
        SELECT c.*, k.n, k.n_main, a.n_answered,
               k.n / a.n_answered AS share_of_answered,
               k.n / (SELECT count(*) FROM interviews) AS share_of_all
        FROM canon c JOIN counts k USING (slug) JOIN answered a USING (list)
        ORDER BY c.qkey, c.path""")

    con.execute("""
        CREATE TABLE questions (q INTEGER, qkey VARCHAR, label VARCHAR, title VARCHAR,
                                asked VARCHAR, list VARCHAR)""")
    con.executemany(
        "INSERT INTO questions VALUES (?, ?, ?, ?, ?, ?)",
        [(qq.q, t.qkey, qq.label, qq.title, qq.asked, t.list) for qq in QUESTIONS for t in qq.taxonomies],
    )
    con.execute("""
        CREATE OR REPLACE TABLE questions AS
        SELECT qs.*, a.n_answered, s.n_segmented
        FROM questions qs
        LEFT JOIN (SELECT list, count(DISTINCT id) AS n_answered FROM tags GROUP BY list) a USING (list)
        LEFT JOIN (SELECT q, count(*) AS n_segmented FROM segments GROUP BY q) s USING (q)
        ORDER BY qkey""")

    stat = src.stat()
    meta = {
        "built_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source": str(src),
        "source_bytes": str(stat.st_size),
        "source_mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(stat.st_mtime)),
        "n_interviews": str(con.execute("SELECT count(*) FROM interviews").fetchone()[0]),
        "duckdb_version": duckdb.__version__,
    }
    con.execute("CREATE TABLE meta (key VARCHAR, value VARCHAR)")
    con.executemany("INSERT INTO meta VALUES (?, ?)", list(meta.items()))
    con.execute("CHECKPOINT")
    con.close()
    os.replace(tmp, dst)
    wal = tmp.with_name(tmp.name + ".wal")
    if wal.exists():
        wal.unlink()
    _log(f"done: {dst} ({dst.stat().st_size / 1e6:.0f} MB)", t0)
    return dst
