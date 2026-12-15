"""Command line: ./tai <command> --help"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

from . import render
from .config import QUESTIONS, ROOT, load_settings
from .query import Corpus, Filters

TOPIC_HELP = ("topic: explorer slug or URL, @lens, q1..q9 (all answers), a tag label, "
              "or several joined with + (default: tai.toml default_topic)")


def _csv(v: str | None) -> list[str]:
    return [x.strip() for x in v.split(",") if x.strip()] if v else []


def add_filters(p: argparse.ArgumentParser) -> None:
    g = p.add_argument_group("filters")
    g.add_argument("--lang", help="language codes, comma-separated (en,es,ja…)")
    g.add_argument("--country", help="two-letter country codes, comma-separated (US,GB…)")
    g.add_argument("--region", help="World Bank region(s), comma-separated, e.g. 'South Asia'")
    g.add_argument("--main", action="store_true", help="only answers where the tag is the main focus")
    g.add_argument("--grep", help="only answers matching this regex (case-insensitive)")
    g.add_argument("--min-words", type=int, default=0, help="only answers with at least N words")
    g.add_argument("--no-cw", action="store_true", help="drop interviews with content warnings")
    g.add_argument("--complete", action="store_true",
                   help="only interviews where all nine questions were located")


def filters_from(a) -> Filters:
    return Filters(lang=_csv(a.lang), country=_csv(a.country), region=_csv(a.region),
                   main_only=a.main, grep=a.grep, min_words=a.min_words,
                   exclude_cw=a.no_cw, complete_only=a.complete)


def _print_topic_header(c: Corpus, topic, f: Filters, ov: dict | None = None) -> dict:
    ov = ov or c.overview(topic, f)
    print(f"Topic: {topic.name}")
    print(f"  definition: {ov['definition']}")
    for note in topic.notes:
        print(f"  resolved: {note}")
    if topic.description:
        print(render.wrap(topic.description, "  ", render.width()))
    print(f"  filters: {ov['filters']}")
    return ov


# ------------------------------------------------------------------- commands
def cmd_build(a):
    from .build import build
    build(load_settings(), force=a.force, workers=a.workers)


def cmd_info(a):
    c = Corpus()
    meta = dict(c.con.execute("SELECT key, value FROM meta").fetchall())
    n = int(meta["n_interviews"])
    print(f"Database: {c.settings.db}")
    print(f"Built {meta['built_at']} from {meta['source']} ({int(meta['source_bytes']) / 1e6:.0f} MB)")
    print(f"Interviews: {n:,}\n")
    qs = c.questions()
    qs["pct_answered"] = qs.n_answered / n
    qs["pct_located"] = qs.n_segmented / n
    print("Questions. 'tagged' = interviews with ≥1 tag in that taxonomy (of all interviews);")
    print("'located' = interviews where the splitter found that question's turn (of all interviews).")
    print(render.table(qs, [("qkey", "key", "str:5"), ("title", "question", "str:40"),
                            ("list", "taxonomy", "str:46"), ("n_answered", "tagged", "int"),
                            ("pct_answered", "%", "pct"), ("pct_located", "located", "pct")]))
    anch = c.sql("SELECT n_anchors, count(*) AS n FROM interviews GROUP BY 1 ORDER BY 1 DESC")
    full = int(anch.loc[anch.n_anchors == 9, "n"].sum())
    print(f"\nAll nine questions located in {full:,} of {n:,} interviews ({full / n:.1%}).")
    lang = c.sql("""SELECT language_name AS language, count(*) AS n,
                           avg((n_anchors = 9)::INT) AS complete
                    FROM interviews GROUP BY 1 ORDER BY n DESC LIMIT 12""")
    print("By language (top 12): share of interviews with all nine questions located")
    print(render.table(lang, [("language", "language", "str:12"), ("n", "interviews", "int"),
                              ("complete", "all 9 located", "pct")]))


def cmd_topics(a):
    c = Corpus()
    df = c.taxonomy(a.question, a.grep)
    if a.depth:
        df = df[df.depth <= a.depth]
    if a.min:
        df = df[df.n >= a.min]
    if a.json:
        print(df.to_json(orient="records", force_ascii=False))
        return
    print("n = interviews with the tag; % = of interviews with ≥1 tag in the same taxonomy;"
          " main = tag was the answer's main focus.\n")
    for (qkey, lst), g in df.groupby(["qkey", "list"], sort=True):
        qq = next(x for x in QUESTIONS if x.q == int(qkey[1]))
        print(f"{qkey} · {qq.title} · taxonomy: {lst}  (tagged: {int(g.n_answered.iloc[0]):,})")
        for _, r in g.iterrows():
            ind = "  " * int(r.depth)
            print(f"  {ind}{r.label:<{46 - 2 * int(r.depth)}} {int(r.n):>7,} {render.pct(r.share_of_answered):>6}"
                  f"  main {int(r.n_main):>6,}   {r.slug}")
        print()


def cmd_lenses(a):
    c = Corpus()
    lenses = c.lenses()
    if not lenses:
        print(f"No lenses in {c.settings.lenses_dir}")
    for name, lens in lenses.items():
        t = c.topic("@" + name)
        print(f"@{name}: {lens.get('name', name)}  ({c.count(t):,} interviews)")
        if lens.get("description"):
            print(render.wrap(lens["description"], "    "))
        print("    " + t.describe() + "\n")


def cmd_topic(a):
    c = Corpus()
    topic, f = c.topic(a.topic), filters_from(a)
    ov = c.overview(topic, f)
    if a.json:
        out = {k: (v.to_dict("records") if isinstance(v, pd.DataFrame) else v) for k, v in ov.items()}
        print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
        return
    _print_topic_header(c, topic, f, ov)
    print()
    print(f"  {ov['n_interviews']:,} interviews"
          + (f" ({ov['n_main']:,} with it as the answer's main focus)" if ov["n_main"] is not None else "")
          + f", {ov['n_hits']:,} answer segments")
    print(f"  = {render.pct(ov['share_of_base'])} of {ov['n_base']:,} {ov['base_label']}")
    print(f"  = {render.pct(ov['share_of_all'])} of all {ov['n_all']:,} interviews"
          + (" matching the filters" if f.describe() != "none" else ""))
    print(f"  answer text located for {ov['n_with_answer']:,} of {ov['n_hits']:,} segments;"
          f" median answer length {ov['median_answer_words'] or 0:.0f} words")
    print(f"  {ov['n_with_content_warning']:,} of these interviews carry a content warning")
    if len(ov["per_question"]) > 1:
        print("\n  Segments by question:")
        print(render.table(ov["per_question"], [("q", "Q", "int"), ("n", "segments", "int")]))
    if len(ov["per_slug"]) > 1:
        print("\n  Interviews per tag in this topic:")
        print(render.table(ov["per_slug"], [("slug", "tag", "str:70"), ("n", "interviews", "int")]))

    print("\nLanguages. rate = share of the base in that language that is in the topic;"
          " lift = rate ÷ overall rate.")
    lang = c.breakdown(topic, f, "language", min_base=a.min_base)
    print(render.table(lang, [("grp", "language", "str:14"), ("n_topic", "in topic", "int"),
                              ("n_base", "base", "int"), ("pct_of_group", "rate", "pct"),
                              ("lift", "lift", "lift")], max_rows=8))
    print("\nRegions:")
    reg = c.breakdown(topic, f, "region", min_base=a.min_base)
    print(render.table(reg, [("grp", "region", "str:28"), ("n_topic", "in topic", "int"),
                             ("n_base", "base", "int"), ("pct_of_group", "rate", "pct"),
                             ("lift", "lift", "lift")]))
    co = c.cooccur(topic, f, min_n=a.min_n)
    print(f"\nTags in other questions with the highest lift (≥{a.min_n} topic interviews)."
          " pct_topic = share of topic interviews with the tag; pct_rest = share of all other interviews.")
    print(render.table(co, [("qkey", "q", "str:5"), ("label", "tag", "str:38"), ("n_topic", "n", "int"),
                            ("pct_topic", "pct_topic", "pct"), ("pct_rest", "pct_rest", "pct"),
                            ("lift", "lift", "lift")], max_rows=a.top))
    t = f" {a.topic}" if a.topic else ""
    print(f"\nNext: ./tai quotes{t} -n 10   ·   ./tai cooccur{t}   ·   ./tai compare{t} --by country")


def cmd_quotes(a):
    c = Corpus()
    topic, f = c.topic(a.topic), filters_from(a)
    total = c.count(topic, f)
    page = c.segments(topic, f, n=a.n, offset=a.offset, seed=a.seed, order=a.order)
    if a.json:
        print(page.to_json(orient="records", force_ascii=False, default_handler=str))
        return
    print(f"{topic.name} — {len(page)} of {total:,} interviews "
          f"(order: {a.order}{', seed ' + str(a.seed) if a.order == 'random' else ''}, offset {a.offset};"
          f" filters: {f.describe()})\n")
    for _, r in page.iterrows():
        print(render.segment_block(r, full_question=a.full_question, max_chars=a.max_chars))
        print()


def cmd_show(a):
    c = Corpus()
    tr = c.transcript(a.id)
    print(render.transcript_text(tr, only_q=a.q, show_tags=not a.no_tags))


def cmd_search(a):
    c = Corpus()
    topic = c.topic(a.topic) if a.topic else None
    f = filters_from(a)
    sample, summ = c.search(a.pattern, topic, f, q=a.q, role=a.role, n=a.n, seed=a.seed)
    scope = f"in {topic.name}" if topic else "in all interviews"
    print(f"/{a.pattern}/ ({a.role} turns) {scope}: {summ['turns']:,} turns in {summ['interviews']:,} interviews"
          f" (filters: {f.describe()})")
    if a.json:
        print(sample.to_json(orient="records", force_ascii=False))
        return
    print("By question (interviews):  " + "  ".join(
        f"Q{int(r.q)}:{int(r.interviews):,}" for _, r in summ["by_q"].iterrows()))
    langs = summ["by_lang"]
    print("By language (interviews):  " + "  ".join(
        f"{r.language}:{int(r.interviews):,}" for _, r in langs.head(10).iterrows()))
    if len(langs) and (langs.iloc[0].language == "en") and not f.lang:
        print("  note: text search is literal. Non-English interviews are stored untranslated,"
              " so an English pattern mostly finds English interviews.")
    print()
    import re as _re
    try:
        rx = _re.compile(a.pattern, _re.I)
    except _re.error:
        rx = None
    for _, r in sample.iterrows():
        text = " ".join(r.text.split())
        snippet = text[: 2 * a.context]
        if rx and (m := rx.search(text)):
            s0, s1 = max(0, m.start() - a.context), min(len(text), m.end() + a.context)
            snippet = ("…" if s0 else "") + text[s0:m.start()] + "【" + m.group(0) + "】" + text[m.end():s1] + ("…" if s1 < len(text) else "")
        print(f"{r.id} [{r.idx}] Q{r.q} {r.language}/{r.country}: {snippet}\n")


def cmd_compare(a):
    c = Corpus()
    topic, f = c.topic(a.topic), filters_from(a)
    df = c.breakdown(topic, f, a.by, min_base=a.min_base)
    _, _, base_label = c.base_sql(topic, f)
    if a.sort == "lift":
        df = df.sort_values("lift", ascending=False)
    if a.json:
        print(df.to_json(orient="records", force_ascii=False))
        return
    print(f"{topic.name} by {a.by}. base = {base_label}; groups with base ≥ {a.min_base}.")
    print("rate = share of the group's base interviews that are in the topic; lift = rate ÷ overall rate;"
          " share = group's share of all topic interviews.\n")
    print(render.table(df, [("grp", a.by, "str:32"), ("n_topic", "in topic", "int"), ("n_base", "base", "int"),
                            ("pct_of_group", "rate", "pct"), ("lift", "lift", "lift"),
                            ("share_of_topic", "share", "pct")], max_rows=a.top))
    if len(df):
        print(f"\nOverall rate: {render.pct(df.topic_rate_overall.iloc[0])}")


def cmd_cooccur(a):
    c = Corpus()
    topic, f = c.topic(a.topic), filters_from(a)
    df = c.cooccur(topic, f, min_n=a.min_n, qkey=a.q, max_depth=a.depth, include_same=a.same)
    if a.sort == "n":
        df = df.sort_values("n_topic", ascending=False)
    if a.json:
        print(df.to_json(orient="records", force_ascii=False))
        return
    print(f"{topic.name}: tags on the same interviews (filters: {f.describe()}).")
    print("pct_topic = share of topic interviews carrying the tag; pct_rest = share of all other interviews;"
          f" lift = ratio. Tags with ≥{a.min_n} topic interviews.\n")
    print(render.table(df, [("qkey", "q", "str:5"), ("label", "tag", "str:40"), ("n_topic", "n", "int"),
                            ("pct_topic", "pct_topic", "pct"), ("pct_rest", "pct_rest", "pct"),
                            ("lift", "lift", "lift"), ("slug", "slug", "str:60")], max_rows=a.top))


def cmd_export(a):
    c = Corpus()
    topic, f = c.topic(a.topic), filters_from(a)
    df = c.export_frame(topic, f, scope=a.scope, limit=a.limit, seed=a.seed)
    out = Path(a.out) if a.out else ROOT / "exports" / f"{_safe(topic.spec or 'topic')}-{a.scope}.{a.format}"
    out.parent.mkdir(parents=True, exist_ok=True)
    if a.format == "jsonl":
        df.to_json(out, orient="records", lines=True, force_ascii=False, default_handler=str)
    elif a.format == "csv":
        df2 = df.copy()
        for col in df2.columns:
            if df2[col].map(lambda v: isinstance(v, (list, tuple, dict)) or hasattr(v, "tolist")).any():
                df2[col] = df2[col].map(lambda v: json.dumps(v.tolist() if hasattr(v, "tolist") else v,
                                                             ensure_ascii=False, default=str))
        df2.to_csv(out, index=False)
    elif a.format == "parquet":
        df.to_parquet(out, index=False)
    elif a.format == "md":
        if a.scope != "segments":
            raise SystemExit("--format md works with --scope segments")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(f"# {topic.name}\n\n{topic.describe()}. Filters: {f.describe()}. "
                     f"{len(df):,} answers, random order (seed {a.seed}).\n\n"
                     "Source: *Your thoughts on AI* (Anthropic, 2026), CC BY 4.0. Participants' own words;"
                     " non-English answers are untranslated.\n\n")
            for i, (_, r) in enumerate(df.iterrows(), 1):
                fh.write(render.segment_markdown(i, r) + "\n\n")
    print(f"Wrote {len(df):,} rows to {out}")


def _safe(s: str) -> str:
    import re
    s = s.split("#")[-1]
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:80] or "topic"


def cmd_sql(a):
    c = Corpus()
    q = a.query if a.query != "-" else sys.stdin.read()
    df = c.sql(q)
    if a.json:
        print(df.to_json(orient="records", force_ascii=False, default_handler=str))
        return
    with pd.option_context("display.max_rows", a.max_rows, "display.max_columns", 50,
                           "display.width", render.width(), "display.max_colwidth", a.colwidth):
        print(df.to_string(max_rows=a.max_rows))


def cmd_serve(a):
    from .server import serve
    serve(host=a.host, port=a.port)


# ------------------------------------------------------------------ coding
def cmd_codebook(a):
    from . import coding
    cb = coding.load_codebook(a.name)
    md = coding.render_markdown(cb)
    if a.write:
        out = coding.codebook_path(a.name).with_suffix(".md")
        out.write_text(md, encoding="utf-8")
        print(f"Wrote {out}")
    else:
        print(md)


def _read_ids(path: str | None) -> set[str]:
    if not path:
        return set()
    ids = set()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            ids.add(line.split()[0])
    return ids


def cmd_codes_draw(a):
    from . import coding
    c = Corpus()
    cb = coding.load_codebook(a.codebook)
    span = coding.is_span(cb)
    fn = coding.draw_interviews if span else coding.draw
    sample, meta = fn(c, cb, a.n, a.seed, _read_ids(a.exclude), filters_from(a))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sample.to_json(out, orient="records", lines=True, force_ascii=False)
    meta["exclude_file"] = a.exclude
    out.with_suffix(".meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    langs = sample.language.value_counts()
    print(f"Drew {len(sample)} of {meta['frame_size']:,} answers ({meta['excluded']} excluded) -> {out}")
    print("Languages: " + ", ".join(f"{k} {v}" for k, v in langs.items()))
    if not span:
        print(f"Tag was main focus in {int(sample.tag_main.sum())} of {len(sample)}")


def cmd_codes_batch(a):
    from . import coding
    fr = coding.read_jsonl(a.frame)
    part = fr.iloc[a.start:a.start + a.size]
    for _, r in part.iterrows():
        if "turns" in fr:
            print(f"[{int(r.n)}] {r.id} {r.language}/{r.country} chars={int(r.user_chars)}")
            for t in r.turns:
                who = "P" if t["role"] == "user" else "I"
                text = t["text"] if who == "P" or a.full else t["text"][-a.context:]
                print(f"  {who}{t['idx']:>3}: " + " ".join(text.split()))
            print()
            continue
        print(f"[{int(r.n)}] {r.id} {r.language}/{r.country} tag_main={bool(r.tag_main)} words={int(r.user_words)}")
        print(render.wrap(r.answer, "    "))
        print()


def cmd_codes_check(a):
    from . import coding
    cb = coding.load_codebook(a.codebook)
    codes = coding.read_jsonl(a.file)
    frame = coding.read_jsonl(a.frame) if a.frame else None
    errs = coding.validate(codes, cb, frame)
    if errs:
        print(f"{len(errs)} problem(s) in {a.file}:")
        for e in errs:
            print("  " + e)
        raise SystemExit(1)
    print(f"OK: {len(codes)} records valid against {cb['name']} v{cb['version']}")


def cmd_codes_summary(a):
    from . import coding
    cb = coding.load_codebook(a.codebook)
    codes = coding.read_jsonl(a.file)
    frame = coding.read_jsonl(a.frame) if a.frame else None
    md = coding.summary_markdown(codes, cb, frame, by=a.by)
    if a.out:
        Path(a.out).write_text(md, encoding="utf-8")
        print(f"Wrote {a.out}")
    else:
        print(md)


def cmd_codes_review(a):
    from . import coding
    cb = coding.load_codebook(a.codebook)
    df = coding.review_frame(coding.read_jsonl(a.file), cb, coding.read_jsonl(a.frame))
    df.to_csv(a.out, index=False)
    print(f"Wrote {len(df)} rows to {a.out}")


# ------------------------------------------------------------------ annotate
def _ann_source(a) -> dict:
    return {"frame": a.frame, "lang": a.lang, "exclude": a.exclude, "limit": a.limit}


def _ann_interviews(src: dict):
    from . import annotate
    return annotate.load_interviews(frame=src.get("frame"), lang=src.get("lang"),
                                    exclude=_read_ids(src.get("exclude")), limit=src.get("limit"))


def cmd_annotate_run(a):
    from . import annotate
    if bool(a.frame) == bool(a.lang):
        raise SystemExit("give --frame or --lang")
    cbs = _csv(a.codebook)
    try:
        extra = json.loads(a.extra_body) if a.extra_body else {}
    except json.JSONDecodeError as e:
        raise SystemExit(f"--extra-body is not JSON: {e}")
    model = a.model or ("claude-opus-5-5" if a.backend == "anthropic" else None)
    if not model:
        raise SystemExit("--model: the name the local server serves, e.g. Qwen/Qwen4-35B-A3B")
    annotate.init_run(a.run, cbs, model, a.effort, a.max_tokens, _ann_source(a), a.mode, backend=a.backend,
                      base_url=a.base_url, temperature=a.temperature, extra_body=extra,
                      schema_mode=a.schema_mode, max_chars=a.max_chars)
    ivs = _ann_interviews(_ann_source(a))
    where = a.base_url if a.backend == "openai" else "Claude API"
    print(f"run {a.run}: {len(ivs):,} interviews, codebooks {cbs}, {model} via {where}, mode {a.mode}")
    for cb in cbs:
        if a.mode == "direct":
            print(f"  {cb}: {dict(annotate.run_direct(a.run, cb, ivs, workers=a.workers))}")
        else:
            bs = annotate.submit_batches(a.run, cb, ivs)
            print(f"  {cb}: {len(bs)} batch(es) recorded in data/annotate/{a.run}/batches-{cb}.json")


def cmd_annotate_status(a):
    from . import annotate
    for cb in _csv(a.codebook):
        for b in annotate.batch_status(a.run, cb):
            print(f"{cb} {b['batch_id']} {b['status']:>11s} processing {b['processing']:>6} succeeded "
                  f"{b['succeeded']:>6} errored {b['errored']:>4} expired {b['expired']:>4} collected {b['collected']}")


def cmd_annotate_collect(a):
    from . import annotate
    for cb in _csv(a.codebook):
        print(f"{cb}: {dict(annotate.collect_batches(a.run, cb))}")


def cmd_annotate_parse(a):
    from . import annotate
    cfg = json.loads((annotate.run_dir(a.run) / "config.json").read_text())
    ivs = _ann_interviews(cfg["source"])
    for cb in _csv(a.codebook) or list(cfg["codebooks"]):
        meta = annotate.parse_run(a.run, cb, ivs)
        print(f"{cb}: {meta['counts']}")
        print(f"   usage {meta['usage']}  cost estimate ${meta['cost_usd_estimate']}")
        print(f"   -> codings/{cb}/{a.run}.jsonl")


def cmd_annotate_tokens(a):
    """Input tokens of the requests for a random sample of interviews, by count_tokens."""
    import random
    import anthropic
    from . import annotate
    from .coding import load_codebook
    ivs = _ann_interviews(_ann_source(a))
    sample = random.Random(a.seed).sample(ivs, min(a.n, len(ivs)))
    client = anthropic.Anthropic()
    for cb_name in _csv(a.codebook):
        cb = load_codebook(cb_name)
        prompt = annotate.coding_prompt(cb)
        sys_tok = client.messages.count_tokens(model=a.model, system=prompt,
                                               messages=[{"role": "user", "content": "x"}]).input_tokens
        tot, chars = 0, 0
        for iv in sample:
            p = annotate.request_params(cb, prompt, iv["id"], iv["turns"], a.model, "low", 1000)
            tot += client.messages.count_tokens(model=a.model, system=p["system"], messages=p["messages"]).input_tokens
            chars += sum(len(t["text"]) for t in iv["turns"])
        print(f"{cb_name}: system prompt ~{sys_tok} tokens; mean request {tot / len(sample):.0f} tokens over "
              f"{len(sample)} interviews; {(tot - sys_tok * len(sample)) / chars:.3f} transcript tokens per character")


# ----------------------------------------------------------------------- main
def main(argv=None):
    p = argparse.ArgumentParser(prog="tai", description="Explore the 'Your thoughts on AI' interviews.")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("build", help="build data/thoughts.duckdb from the Parquet file (~1 min)")
    s.add_argument("--force", action="store_true", help="overwrite an existing database")
    s.add_argument("--workers", type=int, help="processes for question splitting")
    s.set_defaults(fn=cmd_build)

    s = sub.add_parser("info", help="dataset, build, and question-splitting coverage")
    s.set_defaults(fn=cmd_info)

    s = sub.add_parser("topics", help="browse the tag tree with counts and slugs")
    s.add_argument("grep", nargs="?", help="regex over tag labels/slugs")
    s.add_argument("-q", "--question", help="q1..q9 or q4.2/q6.2/q7.2")
    s.add_argument("--depth", type=int, help="max nesting depth (1 = top level)")
    s.add_argument("--min", type=int, default=0, help="hide tags with fewer interviews")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_topics)

    s = sub.add_parser("lenses", help="list saved topic lenses (lenses/*.toml)")
    s.set_defaults(fn=cmd_lenses)

    s = sub.add_parser("topic", help="overview of a topic: size, denominators, languages, regions, co-tags")
    s.add_argument("topic", nargs="?", help=TOPIC_HELP)
    add_filters(s)
    s.add_argument("--min-base", type=int, default=200, help="hide groups with a smaller base")
    s.add_argument("--min-n", type=int, default=30, help="co-tags need this many topic interviews")
    s.add_argument("--top", type=int, default=15)
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_topic)

    s = sub.add_parser("quotes", help="read answers for a topic (random sample by default)")
    s.add_argument("topic", nargs="?", help=TOPIC_HELP)
    add_filters(s)
    s.add_argument("-n", type=int, default=8)
    s.add_argument("--offset", type=int, default=0)
    s.add_argument("--seed", default="1", help="random order seed; change it for a fresh sample")
    s.add_argument("--order", choices=["random", "longest", "shortest", "id"], default="random")
    s.add_argument("--full-question", action="store_true", help="print the interviewer's whole turn")
    s.add_argument("--max-chars", type=int, help="truncate long answers")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_quotes)

    s = sub.add_parser("show", help="print one interview, split by question")
    s.add_argument("id")
    s.add_argument("-q", type=int, help="only this question (1-9; 0 = greeting)")
    s.add_argument("--no-tags", action="store_true")
    s.set_defaults(fn=cmd_show)

    s = sub.add_parser("search", help="regex search with keyword-in-context and counts")
    s.add_argument("pattern", help="RE2 regex, case-insensitive unless it starts with (?…)")
    s.add_argument("--topic", help="limit to a topic's answers (" + TOPIC_HELP + ")")
    s.add_argument("-q", type=int, help="limit to one question (1-9)")
    s.add_argument("--role", choices=["user", "assistant", "any"], default="user")
    add_filters(s)
    s.add_argument("-n", type=int, default=20, help="how many hits to print")
    s.add_argument("--seed", default=None, help="print a random sample of hits instead of the first ones")
    s.add_argument("--context", type=int, default=140, help="characters of context on each side")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_search)

    s = sub.add_parser("compare", help="topic rate by language, country, region or content warning")
    s.add_argument("topic", nargs="?", help=TOPIC_HELP)
    s.add_argument("--by", default="country", choices=["language", "country", "region", "cw"])
    add_filters(s)
    s.add_argument("--min-base", type=int, default=300, help="hide groups with a smaller base")
    s.add_argument("--sort", choices=["n", "lift"], default="n")
    s.add_argument("--top", type=int, default=30)
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_compare)

    s = sub.add_parser("cooccur", help="tags that travel with a topic (lift against the rest)")
    s.add_argument("topic", nargs="?", help=TOPIC_HELP)
    s.add_argument("-q", help="only tags from this taxonomy key (q1..q9, q4.2, q6.2, q7.2)")
    s.add_argument("--depth", type=int, default=2, help="max tag depth (1 = top level only)")
    s.add_argument("--same", action="store_true", help="include tags from the topic's own taxonomy")
    add_filters(s)
    s.add_argument("--min-n", type=int, default=30)
    s.add_argument("--sort", choices=["lift", "n"], default="lift")
    s.add_argument("--top", type=int, default=30)
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_cooccur)

    s = sub.add_parser("export", help="write a topic's answers or whole interviews to a file")
    s.add_argument("topic", nargs="?", help=TOPIC_HELP)
    s.add_argument("--scope", choices=["segments", "interviews"], default="segments")
    s.add_argument("--format", choices=["jsonl", "csv", "md", "parquet"], default="jsonl")
    s.add_argument("-o", "--out", help="output path (default: exports/<topic>-<scope>.<format>)")
    s.add_argument("--limit", type=int, help="random subset of this size")
    s.add_argument("--seed", default="1")
    add_filters(s)
    s.set_defaults(fn=cmd_export)

    s = sub.add_parser("sql", help="run SQL against the database (read-only); '-' reads stdin")
    s.add_argument("query")
    s.add_argument("--max-rows", type=int, default=60)
    s.add_argument("--colwidth", type=int, default=80)
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_sql)

    s = sub.add_parser("serve", help="start the web explorer on localhost")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8765)
    s.set_defaults(fn=cmd_serve)

    s = sub.add_parser("codebook", help="show or render a codebook (codebooks/<name>.toml)")
    s.add_argument("name", help="codebook name, e.g. ai-minds")
    s.add_argument("--write", action="store_true", help="write codebooks/<name>.md instead of printing")
    s.set_defaults(fn=cmd_codebook)

    s = sub.add_parser("codes", help="draw, check and summarize coded samples")
    csub = s.add_subparsers(dest="codes_cmd", required=True)
    d = csub.add_parser("draw", help="draw a random sample of topic answers to code")
    d.add_argument("codebook")
    d.add_argument("-n", type=int, default=100)
    d.add_argument("--seed", required=True)
    d.add_argument("--exclude", help="file of interview ids to leave out (one per line, # comments)")
    d.add_argument("--out", required=True, help="frame file to write (.jsonl)")
    add_filters(d)
    d.set_defaults(fn=cmd_codes_draw)
    d = csub.add_parser("batch", help="print part of a frame for reading and coding")
    d.add_argument("frame")
    d.add_argument("--start", type=int, default=0)
    d.add_argument("--size", type=int, default=25)
    d.add_argument("--context", type=int, default=220,
                   help="span frames: characters kept from the end of each interviewer turn")
    d.add_argument("--full", action="store_true", help="span frames: print interviewer turns in full")
    d.set_defaults(fn=cmd_codes_batch)
    d = csub.add_parser("check", help="validate a coding file against its codebook")
    d.add_argument("file")
    d.add_argument("--codebook", default="ai-minds")
    d.add_argument("--frame", help="also check every frame id is coded")
    d.set_defaults(fn=cmd_codes_check)
    d = csub.add_parser("summary", help="code shares with 95%% intervals and cross-tabs")
    d.add_argument("file")
    d.add_argument("--codebook", default="ai-minds")
    d.add_argument("--frame", help="frame file, to add language and tag columns")
    d.add_argument("--by", help="column to split by, e.g. lang_group or tag_main")
    d.add_argument("--out", help="write Markdown here instead of printing")
    d.set_defaults(fn=cmd_codes_summary)
    d = csub.add_parser("review", help="write codes plus answer text as CSV for checking")
    d.add_argument("file")
    d.add_argument("--frame", required=True)
    d.add_argument("--codebook", default="ai-minds")
    d.add_argument("--out", required=True)
    d.set_defaults(fn=cmd_codes_review)

    s = sub.add_parser("annotate", help="code whole interviews with a span codebook through the Claude API")
    asub = s.add_subparsers(dest="ann_cmd", required=True)

    def ann_source(d):
        d.add_argument("--frame", help="frame file of whole interviews (.jsonl)")
        d.add_argument("--lang", help="instead of a frame: every interview in these languages, e.g. en")
        d.add_argument("--exclude", help="file of interview ids to leave out")
        d.add_argument("--limit", type=int, help="first N interviews only (by id order)")

    d = asub.add_parser("run", help="start or resume a run (direct requests, or submit batches)")
    d.add_argument("--run", required=True, help="run name; outputs go to data/annotate/<run>/ and codings/<cb>/<run>.jsonl")
    d.add_argument("--codebook", required=True, help="anthro, affect, or both comma-separated")
    ann_source(d)
    d.add_argument("--backend", choices=["anthropic", "openai"], default="anthropic",
                   help="anthropic: Claude API; openai: an OpenAI-compatible server (llama.cpp, vLLM, SGLang)")
    d.add_argument("--base-url", default="http://localhost:8000/v1",
                   help="openai backend: server address up to /v1; several, comma-separated, share the requests "
                        "round-robin (e.g. one llama-server per GPU)")
    d.add_argument("--mode", choices=["direct", "batch"], default="direct")
    d.add_argument("--model", help="anthropic default claude-opus-5-5; openai: the served model name")
    d.add_argument("--effort", default="low", choices=["low", "medium", "high", "xhigh", "max"],
                   help="anthropic backend only; for a local model pass its thinking switch in --extra-body")
    d.add_argument("--max-tokens", type=int, default=16000)
    d.add_argument("--temperature", type=float, help="openai backend: sampling temperature (e.g. 0 for greedy)")
    d.add_argument("--extra-body", help="openai backend: JSON merged into each request, e.g. "
                   "'{\"chat_template_kwargs\": {\"reasoning_effort\": \"off\"}, \"seed\": 1}'")
    d.add_argument("--schema-mode", choices=["response_format", "none"], default="response_format",
                   help="openai backend: constrain output with the JSON schema (default) or rely on the prompt")
    d.add_argument("--max-chars", type=int, help="skip interviews longer than this many characters (marked too_long)")
    d.add_argument("--workers", type=int, default=8,
                   help="direct mode: concurrent requests (local servers: the total of their parallel slots)")
    d.set_defaults(fn=cmd_annotate_run)
    for name, fn, hlp in (("status", cmd_annotate_status, "batch progress"),
                          ("collect", cmd_annotate_collect, "download results of ended batches"),
                          ("parse", cmd_annotate_parse, "turn raw outputs into codings/<cb>/<run>.jsonl")):
        d = asub.add_parser(name, help=hlp)
        d.add_argument("--run", required=True)
        d.add_argument("--codebook", default="" if name == "parse" else "anthro,affect")
        d.set_defaults(fn=fn)
    d = asub.add_parser("tokens", help="count request tokens on a random sample (no generation)")
    d.add_argument("--codebook", default="anthro,affect")
    ann_source(d)
    d.add_argument("-n", type=int, default=40)
    d.add_argument("--seed", type=int, default=1)
    d.add_argument("--model", default="claude-opus-5-5")
    d.set_defaults(fn=cmd_annotate_tokens)

    a = p.parse_args(argv)
    try:
        a.fn(a)
    except BrokenPipeError:
        pass
