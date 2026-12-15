"""Query layer over the DuckDB file. The CLI, the web explorer and notebooks share it.

    from taikit import Corpus, Filters
    c = Corpus()
    topic = c.topic()                      # default topic from tai.toml
    c.overview(topic)                      # counts with their denominators
    c.segments(topic, Filters(lang=["en"]), n=10)   # random answers to read
    c.breakdown(topic, by="country")       # where the topic is over- or under-represented
    c.cooccur(topic)                       # tags in other questions that travel with it
    c.search(r"conscious|sentien", topic)  # keyword in context
    c.transcript("r1-pzucd8cq")            # one whole interview

Vocabulary
----------
hit        one (interview, question) pair that belongs to the topic. A tag-based
           topic hits the question the tag was assigned in.
segment    the participant's answer to one main question: their turns from that
           question's interviewer turn up to the next main question.
base       the interviews a topic is compared against: those with at least one tag
           in the topic's taxonomies (they answered that question in a taggable
           way), or, for whole-question and regex topics, those with an answer to it.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import duckdb
import pandas as pd

from .config import Settings, load_settings
from .topics import Topic, list_lenses, resolve


@dataclass
class Filters:
    lang: list[str] = field(default_factory=list)      # language codes, e.g. ["en"]
    country: list[str] = field(default_factory=list)   # two-letter codes, e.g. ["US", "GB"]
    region: list[str] = field(default_factory=list)    # e.g. ["South Asia"]
    main_only: bool = False      # tag must be the answer's main focus
    grep: str | None = None      # regex the answer must match (case-insensitive)
    min_words: int = 0           # minimum words in the answer
    exclude_cw: bool = False     # drop interviews carrying any content warning
    complete_only: bool = False  # only interviews where all nine questions were located

    def describe(self) -> str:
        bits = []
        if self.lang:
            bits.append("language " + "/".join(self.lang))
        if self.country:
            bits.append("country " + "/".join(self.country))
        if self.region:
            bits.append("region " + "/".join(self.region))
        if self.main_only:
            bits.append("main tag only")
        if self.grep:
            bits.append(f"answer matches /{self.grep}/")
        if self.min_words:
            bits.append(f"answer ≥ {self.min_words} words")
        if self.exclude_cw:
            bits.append("no content warnings")
        if self.complete_only:
            bits.append("all 9 questions located")
        return ", ".join(bits) or "none"


def ci(pattern: str) -> str:
    """Make a regex case-insensitive unless it sets its own flags."""
    return pattern if pattern.startswith("(?") else "(?i)" + pattern


def _ph(values) -> str:
    return ",".join("?" * len(values))


class Corpus:
    def __init__(self, settings: Settings | None = None, con=None):
        self.settings = settings or load_settings()
        if con is None:
            if not Path(self.settings.db).exists():
                raise SystemExit(f"No database at {self.settings.db}. Run `./tai build` first.")
            con = duckdb.connect(str(self.settings.db), read_only=True)
        self.con = con

    def cursor(self) -> "Corpus":
        """A Corpus on its own cursor, for use from another thread."""
        return Corpus(self.settings, con=self.con.cursor())

    def sql(self, query: str, params=None) -> pd.DataFrame:
        return self.con.execute(query, params or []).df()

    # ------------------------------------------------------------------ topics
    def topic(self, spec: str | None = None) -> Topic:
        return resolve(spec or self.settings.default_topic, self.con, self.settings.lenses_dir)

    def lenses(self) -> dict[str, dict]:
        return list_lenses(self.settings.lenses_dir)

    def taxonomy(self, question: str | None = None, grep: str | None = None) -> pd.DataFrame:
        where, params = ["TRUE"], []
        if question:
            qk = question.lower().lstrip("q")
            if "." in qk:
                where.append("qkey = ?")
                params.append("q" + qk)
            else:
                where.append("q = ?")
                params.append(int(qk))
        if grep:
            where.append("(regexp_matches(label, ?) OR regexp_matches(slug, ?))")
            params += [ci(grep), ci(grep)]
        return self.sql(f"""
            SELECT slug, qkey, list, path, depth, label, n, n_main, n_answered,
                   share_of_answered, share_of_all
            FROM taxonomy WHERE {' AND '.join(where)}
            ORDER BY qkey, path""", params)

    def questions(self) -> pd.DataFrame:
        return self.sql("SELECT * FROM questions ORDER BY q, qkey")

    # --------------------------------------------------------------- selection
    def _interview_filters(self, f: Filters, alias: str = "i") -> tuple[list[str], list]:
        conds, params = [], []
        if f.lang:
            conds.append(f"{alias}.language IN ({_ph(f.lang)})")
            params += f.lang
        if f.country:
            conds.append(f"{alias}.country IN ({_ph(f.country)})")
            params += [c.upper() for c in f.country]
        if f.region:
            conds.append(f"{alias}.region IN ({_ph(f.region)})")
            params += f.region
        if f.exclude_cw:
            conds.append(f"NOT {alias}.has_cw")
        if f.complete_only:
            conds.append(f"{alias}.n_anchors = 9")
        return conds, params

    def hits_sql(self, topic: Topic, f: Filters | None = None) -> tuple[str, list]:
        """SQL yielding one row per hit: id, q, slugs, is_main (after filters)."""
        f = f or Filters()
        parts, params = [], []
        if topic.slugs:
            cond = f"slug IN ({_ph(topic.slugs)})" + (" AND is_main" if f.main_only else "")
            parts.append(f"SELECT id, q, slug, is_main FROM tags WHERE {cond}")
            params += topic.slugs
        if topic.questions:
            parts.append(
                "SELECT id, q, NULL::VARCHAR AS slug, TRUE AS is_main FROM segments "
                f"WHERE q IN ({_ph(topic.questions)}) AND n_user_turns > 0")
            params += topic.questions
        if topic.match:
            cond, p2 = "regexp_matches(answer, ?)", [ci(topic.match)]
            if topic.match_questions:
                cond += f" AND q IN ({_ph(topic.match_questions)})"
                p2 += topic.match_questions
            parts.append(f"SELECT id, q, NULL::VARCHAR AS slug, TRUE AS is_main FROM segments WHERE {cond}")
            params += p2
        if not parts:
            raise SystemExit(f"Topic {topic.spec!r} selects nothing")
        conds, p3 = self._interview_filters(f)
        if f.grep:
            conds.append("regexp_matches(s.answer, ?)")
            p3.append(ci(f.grep))
        if f.min_words:
            conds.append("s.user_words >= ?")
            p3.append(int(f.min_words))
        where = ("WHERE " + " AND ".join(conds)) if conds else ""
        sql = f"""
            SELECT h.id, h.q,
                   list(DISTINCT h.slug) FILTER (WHERE h.slug IS NOT NULL) AS slugs,
                   bool_or(h.is_main) AS is_main
            FROM ({' UNION ALL '.join(parts)}) h
            JOIN interviews i ON i.id = h.id
            LEFT JOIN segments s ON s.id = h.id AND s.q = h.q
            {where}
            GROUP BY h.id, h.q"""
        return sql, params + p3

    def base_sql(self, topic: Topic, f: Filters | None = None) -> tuple[str, list, str]:
        """SQL for the base interview ids, plus a sentence naming the base."""
        f = f or Filters()
        conds, params = self._interview_filters(f)
        extra = (" AND " + " AND ".join(conds)) if conds else ""
        parts, p, names = [], [], []
        if topic.slugs:
            lists = [r[0] for r in self.con.execute(
                f"SELECT DISTINCT list FROM taxonomy WHERE slug IN ({_ph(topic.slugs)})", topic.slugs).fetchall()]
            parts.append(f"SELECT DISTINCT t.id FROM tags t JOIN interviews i USING (id) "
                         f"WHERE t.list IN ({_ph(lists)}){extra}")
            p += lists + params
            names.append("with ≥1 tag in " + "; ".join(f"'{x}'" for x in lists))
        qs = sorted(set(topic.questions) | set(topic.match_questions))
        if topic.questions or topic.match:
            if qs:
                parts.append(f"SELECT DISTINCT s.id FROM segments s JOIN interviews i USING (id) "
                             f"WHERE s.q IN ({_ph(qs)}) AND s.n_user_turns > 0{extra}")
                p += qs + params
                names.append("with an answer to " + ", ".join(f"Q{q}" for q in qs))
            else:
                parts.append(f"SELECT i.id FROM interviews i WHERE TRUE{extra}")
                p += params
                names.append("all")
        sql = " UNION ".join(parts)
        label = "interviews " + " or ".join(names)
        if conds:
            label += f" (filters: {f.describe()})"
        return sql, p, label

    def count(self, topic: Topic, f: Filters | None = None) -> int:
        sql, params = self.hits_sql(topic, f)
        return self.con.execute(f"SELECT count(DISTINCT id) FROM ({sql})", params).fetchone()[0]

    # --------------------------------------------------------------- summaries
    def overview(self, topic: Topic, f: Filters | None = None) -> dict:
        f = f or Filters()
        hits, hp = self.hits_sql(topic, f)
        base, bp, base_label = self.base_sql(topic, f)
        icond, ip = self._interview_filters(f)
        all_where = ("WHERE " + " AND ".join(icond)) if icond else ""
        row = self.con.execute(f"""
            WITH h AS ({hits}),
                 ids AS (SELECT id, bool_or(is_main) AS is_main FROM h GROUP BY id)
            SELECT (SELECT count(*) FROM h),
                   (SELECT count(*) FROM ids),
                   (SELECT count(*) FROM ids WHERE is_main),
                   (SELECT count(*) FROM ({base})),
                   (SELECT count(*) FROM interviews i {all_where}),
                   (SELECT count(*) FROM h JOIN segments s USING (id, q) WHERE s.n_user_turns > 0),
                   (SELECT median(s.user_words) FROM h JOIN segments s USING (id, q) WHERE s.n_user_turns > 0),
                   (SELECT count(*) FROM ids JOIN interviews i USING (id) WHERE i.has_cw)
            """, hp + bp + ip).fetchone()
        n_hits, n_ids, n_main, n_base, n_all, n_seg, med_words, n_cw = row
        per_q = self.con.execute(
            f"SELECT q, count(*) AS n FROM ({hits}) GROUP BY q ORDER BY q", hp).df()
        per_slug = pd.DataFrame()
        if topic.slugs:
            per_slug = self.con.execute(f"""
                SELECT x.slug, t.label, t.qkey, count(DISTINCT h.id) AS n
                FROM ({hits}) h, unnest(h.slugs) AS x(slug)
                JOIN taxonomy t ON t.slug = x.slug
                GROUP BY ALL ORDER BY n DESC""", hp).df()
        return {
            "topic": topic.name, "definition": topic.describe(), "notes": topic.notes,
            "filters": f.describe(),
            "n_hits": n_hits, "n_interviews": n_ids, "n_main": n_main if topic.slugs else None,
            "n_base": n_base, "base_label": base_label, "n_all": n_all,
            "share_of_base": n_ids / n_base if n_base else None,
            "share_of_all": n_ids / n_all if n_all else None,
            "n_with_answer": n_seg, "median_answer_words": med_words,
            "n_with_content_warning": n_cw, "per_question": per_q, "per_slug": per_slug,
        }

    def breakdown(self, topic: Topic, f: Filters | None = None, by: str = "language",
                  min_base: int = 30) -> pd.DataFrame:
        """Topic share within each group, against the group's share of the base."""
        col = {"language": "i.language_name", "lang": "i.language_name", "country": "i.country_name",
               "region": "i.region", "cw": "unnest(i.content_warnings)"}.get(by)
        if col is None:
            raise SystemExit("--by must be language, country, region or cw")
        f = f or Filters()
        hits, hp = self.hits_sql(topic, f)
        base, bp, _ = self.base_sql(topic, f)
        df = self.con.execute(f"""
            WITH t AS (SELECT DISTINCT id FROM ({hits})),
                 b AS ({base}),
                 tb AS (SELECT id, 1 AS in_topic FROM t),
                 g AS (SELECT {col} AS grp, b.id, coalesce(tb.in_topic, 0) AS in_topic
                       FROM b JOIN interviews i USING (id) LEFT JOIN tb USING (id))
            SELECT grp, count(*) AS n_base, sum(in_topic) AS n_topic
            FROM g GROUP BY grp""", hp + bp).df()
        if df.empty:
            return df
        tot_topic, tot_base = df.n_topic.sum(), df.n_base.sum()
        df["pct_of_group"] = df.n_topic / df.n_base             # topic rate inside the group
        df["topic_rate_overall"] = tot_topic / tot_base if tot_base else 0
        df["lift"] = df.pct_of_group / df.topic_rate_overall    # >1: over-represented
        df["share_of_topic"] = df.n_topic / tot_topic if tot_topic else 0
        df = df[df.n_base >= min_base].sort_values("n_topic", ascending=False)
        return df.reset_index(drop=True)

    def cooccur(self, topic: Topic, f: Filters | None = None, min_n: int = 20,
                qkey: str | None = None, max_depth: int = 2, include_same: bool = False) -> pd.DataFrame:
        """Tags that travel with the topic: rate among topic interviews vs among the rest."""
        f = f or Filters()
        hits, hp = self.hits_sql(topic, f)
        icond, ip = self._interview_filters(f)
        iwhere = ("AND " + " AND ".join(icond)) if icond else ""
        conds, params = ["tx.depth <= ?"], [max_depth]
        if not include_same and topic.slugs:
            conds.append(f"tx.list NOT IN (SELECT DISTINCT list FROM taxonomy WHERE slug IN ({_ph(topic.slugs)}))")
            params += topic.slugs
        if qkey:
            conds.append("tx.qkey = ?")
            params.append(qkey.lower())
        df = self.con.execute(f"""
            WITH t AS (SELECT DISTINCT id FROM ({hits})),
                 pool AS (SELECT i.id, (t.id IS NOT NULL) AS in_topic
                          FROM interviews i LEFT JOIN t USING (id) WHERE TRUE {iwhere}),
                 n AS (SELECT count(*) FILTER (WHERE in_topic) AS n_topic,
                              count(*) FILTER (WHERE NOT in_topic) AS n_rest FROM pool),
                 x AS (SELECT tg.slug,
                              count(DISTINCT tg.id) FILTER (WHERE p.in_topic) AS a,
                              count(DISTINCT tg.id) FILTER (WHERE NOT p.in_topic) AS b
                       FROM tags tg JOIN pool p USING (id) GROUP BY tg.slug)
            SELECT tx.slug, tx.qkey, tx.label, x.a AS n_topic,
                   x.a / n.n_topic AS pct_topic, x.b / n.n_rest AS pct_rest,
                   (x.a / n.n_topic) / nullif(x.b / n.n_rest, 0) AS lift
            FROM x JOIN taxonomy tx USING (slug), n
            WHERE x.a >= ? AND {' AND '.join(conds)}
            ORDER BY lift DESC""", hp + ip + [min_n] + params).df()
        return df

    # ------------------------------------------------------------------ reading
    def segments(self, topic: Topic, f: Filters | None = None, n: int = 20, offset: int = 0,
                 seed: int | str = 0, order: str = "random") -> pd.DataFrame:
        """A page of answers for the topic, with the interviewer's question and the
        interview's tags in that question."""
        f = f or Filters()
        hits, hp = self.hits_sql(topic, f)
        order_sql = {
            "random": "hash(h.id || ':' || h.q || ':' || ?)",
            "longest": "s.user_words DESC NULLS LAST, h.id",
            "shortest": "s.user_words ASC NULLS LAST, h.id",
            "id": "h.id, h.q",
        }[order]
        params = hp + ([str(seed)] if order == "random" else []) + [int(n), int(offset)]
        page = self.con.execute(f"""
            SELECT h.id, h.q, h.slugs, h.is_main,
                   i.country, i.country_name, i.region, i.language, i.language_name,
                   i.content_warnings, i.n_anchors,
                   s.user_words, s.anchor_idx, s.first_idx, s.last_idx, s.answer
            FROM ({hits}) h
            JOIN interviews i ON i.id = h.id
            LEFT JOIN segments s ON s.id = h.id AND s.q = h.q
            ORDER BY {order_sql}
            LIMIT ? OFFSET ?""", params).df()
        return self._decorate(page)

    def _decorate(self, page: pd.DataFrame) -> pd.DataFrame:
        if page.empty:
            page["question_text"] = []
            page["tags_in_q"] = []
            return page
        ids = list(dict.fromkeys(page.id))
        qtext = self.con.execute(
            f"SELECT id, q, text FROM turns WHERE is_anchor AND id IN ({_ph(ids)})", ids).fetchall()
        qmap = {(i, q): t for i, q, t in qtext}
        tg = self.con.execute(f"""
            SELECT id, q, qkey, slug, any_value(label) AS label, min(depth) AS depth, bool_or(is_main) AS is_main
            FROM tags WHERE id IN ({_ph(ids)}) GROUP BY id, q, qkey, slug ORDER BY qkey, slug""", ids).fetchall()
        tmap: dict[tuple, list] = {}
        for iid, q, qk, slug, label, depth, is_main in tg:
            tmap.setdefault((iid, q), []).append(
                {"qkey": qk, "slug": slug, "label": label, "depth": depth, "main": bool(is_main)})
        page["question_text"] = [qmap.get((i, q)) for i, q in zip(page.id, page.q)]
        page["tags_in_q"] = [tmap.get((i, q), []) for i, q in zip(page.id, page.q)]
        return page

    def transcript(self, iid: str) -> dict:
        meta = self.con.execute("SELECT * FROM interviews WHERE id = ?", [iid]).df()
        if meta.empty:
            raise SystemExit(f"No interview with id {iid}")
        turns = self.con.execute(
            "SELECT idx, role, q, is_anchor, text FROM turns WHERE id = ? ORDER BY idx", [iid]).df()
        tags = self.con.execute("""
            SELECT q, qkey, slug, any_value(label) AS label, min(depth) AS depth, bool_or(is_main) AS is_main
            FROM tags WHERE id = ? GROUP BY q, qkey, slug ORDER BY qkey, slug""", [iid]).df()
        return {"meta": meta.iloc[0].to_dict(), "turns": turns, "tags": tags}

    # ------------------------------------------------------------------- search
    def search(self, pattern: str, topic: Topic | None = None, f: Filters | None = None,
               q: int | None = None, role: str = "user", n: int = 30, seed: int | str | None = None
               ) -> tuple[pd.DataFrame, dict]:
        """Turns matching `pattern` (RE2 syntax, case-insensitive by default).

        Returns (sample of matching turns, summary). The summary counts matching
        turns and interviews by question and by language.
        """
        f = f or Filters()
        conds, params = ["regexp_matches(t.text, ?)"], [ci(pattern)]
        if role in ("user", "assistant"):
            conds.append("t.role = ?")
            params.append(role)
        if q is not None:
            conds.append("t.q = ?")
            params.append(int(q))
        ic, ip = self._interview_filters(f)
        conds += ic
        params += ip
        join_topic = ""
        tparams: list = []
        if topic is not None:
            hits, hp = self.hits_sql(topic, f)
            join_topic = f"JOIN (SELECT DISTINCT id, q FROM ({hits})) h ON h.id = t.id AND h.q = t.q"
            tparams = hp
        base = f"""
            SELECT t.id, t.idx, t.q, t.role, t.text, i.language, i.country
            FROM turns t JOIN interviews i ON i.id = t.id {join_topic}
            WHERE {' AND '.join(conds)}"""
        allp = tparams + params
        self.con.execute(f"CREATE OR REPLACE TEMP TABLE _search AS {base}", allp)
        by_q = self.sql("SELECT q, count(*) AS turns, count(DISTINCT id) AS interviews "
                        "FROM _search GROUP BY q ORDER BY q")
        by_lang = self.sql("SELECT language, count(DISTINCT id) AS interviews FROM _search "
                           "GROUP BY language ORDER BY interviews DESC")
        totals = self.con.execute("SELECT count(*), count(DISTINCT id) FROM _search").fetchone()
        order = "hash(id || ':' || idx || ':' || ?)" if seed is not None else "id, idx"
        sample = self.con.execute(
            f"SELECT * FROM _search ORDER BY {order} LIMIT ?",
            ([str(seed)] if seed is not None else []) + [int(n)]).df()
        self.con.execute("DROP TABLE IF EXISTS _search")
        return sample, {"turns": totals[0], "interviews": totals[1], "by_q": by_q, "by_lang": by_lang}

    # ------------------------------------------------------------------- export
    def export_frame(self, topic: Topic, f: Filters | None = None, scope: str = "segments",
                     limit: int | None = None, seed: int | str = 0) -> pd.DataFrame:
        f = f or Filters()
        hits, hp = self.hits_sql(topic, f)
        lim = f"LIMIT {int(limit)}" if limit else ""
        if scope == "segments":
            df = self.con.execute(f"""
                SELECT h.id, h.q, h.slugs, h.is_main, i.country, i.country_name, i.region,
                       i.language, i.content_warnings, s.user_words, s.answer
                FROM ({hits}) h JOIN interviews i ON i.id = h.id
                LEFT JOIN segments s ON s.id = h.id AND s.q = h.q
                ORDER BY hash(h.id || ':' || h.q || ':' || ?) {lim}""", hp + [str(seed)]).df()
            qtext = self.con.execute(f"""
                SELECT t.id, t.q, t.text FROM turns t
                JOIN (SELECT DISTINCT id, q FROM ({hits})) h USING (id, q)
                WHERE t.is_anchor""", hp).fetchall()
            qmap = {(i, q): t for i, q, t in qtext}
            df.insert(df.columns.get_loc("answer"), "question_text",
                      [qmap.get((i, q)) for i, q in zip(df.id, df.q)])
            return df
        if scope == "interviews":
            return self.con.execute(f"""
                WITH ids AS (SELECT id, list(DISTINCT q) AS hit_questions,
                                    flatten(list(slugs)) AS hit_slugs
                             FROM ({hits}) GROUP BY id
                             ORDER BY hash(id || ':' || ?) {lim}),
                     tr AS (SELECT t.id, list({{'idx': t.idx, 'role': t.role, 'q': t.q, 'text': t.text}}
                                         ORDER BY t.idx) AS turns
                            FROM turns t JOIN ids USING (id) GROUP BY t.id),
                     tg AS (SELECT g.id, list(DISTINCT g.slug) AS tags FROM tags g JOIN ids USING (id) GROUP BY g.id)
                SELECT i.id, ids.hit_questions, list_distinct(ids.hit_slugs) AS hit_slugs,
                       i.country, i.country_name, i.region, i.language, i.content_warnings,
                       tg.tags, tr.turns
                FROM ids JOIN interviews i USING (id) JOIN tr USING (id) LEFT JOIN tg USING (id)
                ORDER BY i.id""", hp + [str(seed)]).df()
        raise SystemExit("scope must be segments or interviews")
