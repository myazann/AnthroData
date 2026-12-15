"""Descriptive statistics on the released transcripts, for the Dataset tab of the project doc.

Run: .venv/bin/python -I notes/anthropomorphism-dataset-descriptives.py
Writes exports/anthropomorphism/dataset-descriptives.json and prints the same numbers.
Uses the interviews and turns tables only: no tags, no question split.
"""
import json, math, pathlib, duckdb

ROOT = pathlib.Path(__file__).resolve().parents[1]
c = duckdb.connect(str(ROOT / 'data/thoughts.duckdb'), read_only=True)
q = lambda sql: c.execute(sql).fetchall()
GROUPS = {'all': 'TRUE', 'en': "language = 'en'", 'other': "language <> 'en'"}
out = {}

# 1. Overview per group. Interview-level medians count each interview once; turn-level
#    figures pool every participant turn, so long interviews weigh more there.
ov = {}
for g, w in GROUPS.items():
    (n, countries, langs, turns, uturns, t25, t50, t75, u25, u50, u75, c25, c50, c75, cw) = q(f"""
        SELECT count(*), count(DISTINCT country) FILTER (WHERE country NOT IN ('', 'XD', 'XE', 'XG', 'XI', 'XZ')),
               count(DISTINCT language), sum(n_turns), sum(n_user_turns),
               quantile_cont(n_turns, .25), median(n_turns), quantile_cont(n_turns, .75),
               quantile_cont(n_user_turns, .25), median(n_user_turns), quantile_cont(n_user_turns, .75),
               quantile_cont(user_chars, .25), median(user_chars), quantile_cont(user_chars, .75),
               count(*) FILTER (WHERE has_cw)
        FROM interviews WHERE {w}""")[0]
    (pc25, pc50, pc75, short, uchars, achars) = q(f"""
        WITH t AS (SELECT t.role, length(t.text) AS len FROM turns t JOIN interviews i USING (id) WHERE {w})
        SELECT quantile_cont(len, .25) FILTER (WHERE role = 'user'), median(len) FILTER (WHERE role = 'user'),
               quantile_cont(len, .75) FILTER (WHERE role = 'user'),
               avg((len < 15)::INT) FILTER (WHERE role = 'user'),
               sum(len) FILTER (WHERE role = 'user'), sum(len)
        FROM t""")[0]
    (ok5,) = q(f"""
        SELECT count(*) FROM (
          SELECT id FROM turns t JOIN interviews i USING (id)
          WHERE {w} AND t.role = 'user' AND length(t.text) >= 15
          GROUP BY id HAVING count(*) >= 5)""")[0]
    ov[g] = dict(interviews=n, countries=countries, languages=langs, turns=int(turns), participant_turns=int(uturns),
                 turns_per_interview=[t25, t50, t75], participant_turns_per_interview=[u25, u50, u75],
                 participant_chars_per_interview=[c25, c50, c75], chars_per_participant_turn=[pc25, pc50, pc75],
                 participant_share_of_chars=uchars / achars, short_participant_turns=short,
                 interviews_5_turns_15_chars=ok5, interviews_with_cw=cw)
out['overview'] = ov

# 2. Languages: the 12 largest, then the rest pooled.
lang = q("""
    WITH l AS (SELECT language, any_value(language_name) AS name, count(*) AS n,
                      row_number() OVER (ORDER BY count(*) DESC) AS rk FROM interviews GROUP BY 1)
    SELECT CASE WHEN l.rk <= 12 THEN l.name ELSE 'Other ' || (SELECT count(*) - 12 FROM l) || ' languages' END AS lang,
           min(l.rk) AS rk, count(*) AS n,
           quantile_cont(i.user_chars, .25), median(i.user_chars), quantile_cont(i.user_chars, .75),
           median(i.n_user_turns)
    FROM interviews i JOIN l USING (language) GROUP BY 1 ORDER BY 2""")
out['languages'] = [dict(lang=r[0], n=r[2], chars_p25=r[3], chars_med=r[4], chars_p75=r[5], uturns_med=r[6]) for r in lang]

# 3. Countries: the 15 largest, split by interview language.
out['countries'] = [dict(country=r[0], n=r[1], en=r[2], other=r[1] - r[2]) for r in q("""
    SELECT country_name, count(*), count(*) FILTER (WHERE language = 'en') FROM interviews
    WHERE country NOT IN ('', 'XD', 'XE', 'XG', 'XI', 'XZ') GROUP BY 1 ORDER BY 2 DESC LIMIT 15""")]
out['en_from_other_language_countries'] = dict(zip(('en_interviews', 'countries'), q("""
    WITH k AS (SELECT country, count(*) AS n, count(*) FILTER (WHERE language = 'en') AS en FROM interviews
               WHERE country NOT IN ('', 'XD', 'XE', 'XG', 'XI', 'XZ') GROUP BY 1)
    SELECT sum(en), count(*) FROM k WHERE en * 2 < n""")[0]))
out['regions'] =[dict(region=r[0], n=r[1], en=r[2]) for r in q("""
    SELECT region, count(*), count(*) FILTER (WHERE language = 'en') FROM interviews GROUP BY 1 ORDER BY 2 DESC""")]

# 4. Participant characters per interview: log10 bins of width 0.1, share of each group's interviews.
STEP = 0.1
hist = q(f"""
    SELECT language = 'en' AS en, floor(log10(greatest(user_chars, 1)) / {STEP}) AS b, count(*)
    FROM interviews GROUP BY 1, 2 ORDER BY 1, 2""")
tot = {True: ov['en']['interviews'], False: ov['other']['interviews']}
out['chars_hist'] = [dict(group='English' if en else 'Other languages', lo=round(10 ** (b * STEP)),
                          hi=round(10 ** ((b + 1) * STEP)), n=k, share=k / tot[en]) for en, b, k in hist]
out['chars_min_max'] = q("SELECT min(user_chars), max(user_chars), count(*) FILTER (WHERE n_user_turns = 0) FROM interviews")[0]

# 5. Content warnings.
out['content_warnings'] = [dict(label=r[0], n=r[1], en=r[2]) for r in q("""
    SELECT cw, count(*), count(*) FILTER (WHERE language = 'en')
    FROM (SELECT unnest(content_warnings) AS cw, language FROM interviews) GROUP BY 1 ORDER BY 2 DESC""")]

path = ROOT / 'exports/anthropomorphism/dataset-descriptives.json'
path.write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float))
