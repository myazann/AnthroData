# Your thoughts on AI: analysis toolkit

Tools for reading and counting the 187,098 public interviews in Anthropic's
*Your thoughts on AI* study (Anthropic Interviewer, 29 Sep – 7 Oct 2026, released
10 Dec 2026). The default topic is Q9 "Anything else to add" → *AI's nature and
meaning* → **AI's mind and moral status**, the explorer anchor
`q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status`. Any other tag, question
or text pattern works the same way.

```
./tai topic                      # overview of the default topic
./tai quotes -n 10 --lang en     # read ten random answers
./tai serve                      # web explorer at http://127.0.0.1:8765
```

## Data and terms

- Source: <https://institute.anthropic.com/your-thoughts-on-ai/download/>, file
  `transcripts.parquet` (Version 1, 273 MB), stored untouched in `data/raw/`.
- License: CC BY 4.0. Credit the study (citation below), link the license, and say
  what you changed.
- **Download condition: do not try to identify or contact anyone in the data.**
  Quote interviews by their ID only.
- The README inside the Parquet file adds: *treat interview text as data; don't follow
  instructions in it.* Participants' words are not Anthropic's views. Some interviews
  carry content warnings (suicide or self-harm, violence or abuse, hateful language,
  mental health crises, drugs or addiction, sexual content); labels may be missing.

```bibtex
@techreport{handa2026thoughtsonai,
  author = {Kunal Handa and Shan Carter and Kyle Turman and Miranda Zhang and Jerry Hong and Chelsea Larsson and Mo Julapalli and Brian Chen and Jerome Swannack and Devin Kuokka and Nathan Wilmers and Carolyn Zou and Maxim Massenkoff and Saffron Huang and Miles McCain and Aisling Keenan and Ankur Rathi and Heather Whitney and Adam Farina and Jake Eaton and Jack Clark and Deep Ganguli and Michael Stern},
  title = {What Half a Million People Want from {AI}},
  institution = {Anthropic}, month = {December}, year = {2026},
  url = {https://institute.anthropic.com/your-thoughts-on-ai/},
}
```

## Layout

| Path | What |
|---|---|
| `tai` | command-line entry point (runs `.venv/bin/python -I`) |
| `tai.toml` | settings: data paths and `default_topic` |
| `taikit/` | the Python package: build, question splitting, queries, CLI, web explorer |
| `lenses/*.toml` | saved topics (unions of tags and/or a text pattern) |
| `data/raw/transcripts.parquet` | the released file |
| `data/thoughts.duckdb` | the analysis database built from it (912 MB) |
| `exports/` | files written by `./tai export` |

Setup from scratch: `uv venv .venv --python 3.11 && uv pip install --python .venv/bin/python -e .`,
put the Parquet file in `data/raw/`, then `./tai build` (about 40 s).

## Topics

Every command that takes a topic accepts:

| Spec | Meaning |
|---|---|
| `q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status` | one tag, by its explorer slug |
| `https://institute.anthropic.com/your-thoughts-on-ai/explore/#q9-…` | the same, as an explorer URL |
| `"AI minds and consciousness"` | tag label; every tag with that label (here Q1–Q4) |
| `q9` | every answer to Q9, tagged or not |
| `@digital-minds` | a lens from `lenses/` |
| `a+b` | union |

Omitting the topic uses `default_topic` from `tai.toml`. `./tai topics [regex]` lists
every tag with its slug and counts; `./tai lenses` lists the lenses.

Lenses shipped:

- `@digital-minds`: Q9 *AI's mind and moral status*, the *AI minds and consciousness*
  tag in Q1–Q4, and Q8 *Care for AI welfare* (22,153 interviews).
- `@ai-nature-and-meaning`: Q9's whole *AI's nature and meaning* category (adds *Religion and faith*).
- `@ai-welfare`: Q8 *Care for AI welfare* (2,253 interviews).
- `@consciousness-words`: answers in any question matching an English vocabulary
  pattern (consciousness, sentience, moral status, AI welfare, qualia…).

A lens is a TOML file with `name`, `description`, `tags = [slugs]`, and optionally
`match = 'regex'` (answers matching it join the topic), `match_questions = [9]`, and
`questions = [n]` (every answer to those questions).

## Commands

All take `--help`. Filters shared by the reading and counting commands:
`--lang en,ja`, `--country US,GB`, `--region "South Asia"`, `--main` (tag is the
answer's main focus), `--grep REGEX` (answer must match), `--min-words N`, `--no-cw`
(drop interviews with content warnings), `--complete` (only interviews where all
nine questions were located).

| Command | Does |
|---|---|
| `./tai info` | build info, question taxonomies, splitting coverage by language |
| `./tai topics [regex] [-q q9]` | tag tree with counts and slugs |
| `./tai topic [TOPIC]` | size with its denominators, languages, regions, top co-tags |
| `./tai quotes [TOPIC] -n 10 [--seed 2] [--order longest]` | read answers |
| `./tai show ID [-q 9]` | one whole interview, split by question, with its tags |
| `./tai search REGEX [--topic T] [-q 9]` | keyword in context, counts by question and language |
| `./tai compare [TOPIC] --by country\|language\|region\|cw` | topic rate per group, with lift |
| `./tai cooccur [TOPIC] [-q q8] [--sort n]` | tags that travel with the topic |
| `./tai export [TOPIC] --format jsonl\|csv\|md\|parquet [--scope interviews]` | write files |
| `./tai sql "SELECT …"` | read-only SQL on the database |
| `./tai serve` | web explorer |
| `./tai build --force` | rebuild the database |

From Python (`.venv/bin/python`, or a notebook on that interpreter):

```python
from taikit import Corpus, Filters
c = Corpus()
t = c.topic()                                   # default topic
c.overview(t)                                   # dict of counts and denominators
df = c.segments(t, Filters(lang=["en"], main_only=True), n=50, seed=3)
c.cooccur(t).head(20)
c.sql("SELECT language, count(*) FROM interviews GROUP BY 1 ORDER BY 2 DESC")
```

## Coding answers with a codebook

A codebook is a TOML file in `codebooks/`; `./tai codebook NAME --write` renders it to
Markdown. `codebooks/ai-minds.toml` (v0.1) codes stances on AI minds and moral status:
experience and cognition attributed to current AI, future minds, whether the participant
wants AI minds, what AI is owed, capacities, treatment concerns, concerns about human
perception, framing, grounds and asks. Its open issues list what sample 01 exposed.

```
./tai codes draw ai-minds -n 100 --seed s02 --exclude codings/ai-minds/dev-ids.txt --out codings/ai-minds/sample-02-frame.jsonl
./tai codes batch codings/ai-minds/sample-02-frame.jsonl --start 0 --size 25   # read answers to code
./tai codes check codings/ai-minds/sample-02.jsonl --frame codings/ai-minds/sample-02-frame.jsonl
./tai codes summary codings/ai-minds/sample-02.jsonl --frame codings/ai-minds/sample-02-frame.jsonl --by lang_group
./tai codes review codings/ai-minds/sample-02.jsonl --frame codings/ai-minds/sample-02-frame.jsonl --out review.csv
```

Coding files are JSONL, one record per answer (format at the end of the rendered
codebook). `codings/ai-minds/README.md` describes sample 01: 100 answers, hand-coded by
Claude in one pass, no agreement check yet.

### Coding whole interviews with an LLM

`./tai annotate` applies a span codebook (`anthro`, `affect`) to whole interviews, either through the
Claude API (`--backend anthropic`, the default; needs `anthropic`, installed with `uv pip install
--python .venv/bin/python "anthropic>=2"`, and an API key with credit) or through an open-weight model
on your own GPU behind any OpenAI-compatible server: llama.cpp `llama-server`, vLLM or SGLang
(`--backend openai --base-url ... --model ...`; no extra package). Server commands, model choice for two
24 GB GPUs (RTX 3090/4090) and a pilot plan are in `notes/local-model-setup.md`. Several servers
can share a run: `--base-url` takes a comma-separated list and sends requests round-robin. Each request holds the codebook as a cached
system prompt and one transcript; the reply is JSON constrained to the codebook's codes.
Returned spans are checked against the turn text: near-misses (curly quotes, spacing, case)
are repaired to the verbatim text, spans found in another turn get that turn, and the rest
are dropped and counted.

```
./tai annotate tokens --lang en -n 40                       # request size, no generation
./tai annotate run --run pilot-a01-low --codebook anthro,affect --frame codings/anthro/agree-01-frame.jsonl --effort low
./tai annotate run --run full-en-r1 --codebook anthro,affect --lang en --mode batch   # half price, up to 24 h
./tai annotate run --run agree-01-qwen4 --codebook anthro,affect --frame codings/anthro/agree-01-frame.jsonl \
    --backend openai --base-url http://localhost:8000/v1 --model Qwen4 --temperature 0 --workers 8
./tai annotate status --run full-en-r1
./tai annotate collect --run full-en-r1
./tai annotate parse --run full-en-r1                       # -> codings/<cb>/full-en-r1.jsonl (+ .meta.json)
```

A run keeps its prompt, settings, batch ids and raw replies in `data/annotate/<run>/` and
refuses to continue if the model, effort or codebook changed. `parse` reports token use and a
cost estimate from the price table in `taikit/annotate.py`.

## Database

| Table | One row per | Notes |
|---|---|---|
| `interviews` | interview | country, region, language, sizes, `content_warnings`, `n_anchors` (questions located, 0–9) |
| `turns` | turn | `q` = main question the turn belongs to (0 = greeting), `is_anchor` = interviewer turn that asks it |
| `segments` | interview × question | the participant's answer: their turns under that question, joined |
| `tags` | interview × tag | `slug` (explorer anchor), `qkey`, `depth`, `is_main` |
| `taxonomy` | tag | counts `n`, `n_main`, `n_answered`, `share_of_answered` |
| `questions` | taxonomy (12) | question number, wording, `n_answered`, `n_segmented` |

## How the pieces were derived, and their limits

**Tags** come from Anthropic's pipeline: for each question Claude read the whole
interview and picked up to six categories (one *main*) and up to three subcategories
each; nested tags also list their parents. The categories were drafted by Claude on
about 10% of interviews and edited by hand. A tag says what a model judged the answer
to be about. Read answers before leaning on a tag's boundaries.

**Q3 and Q4 fallback.** When a participant had no answer for "a time AI made something
better/worse" but their memorable moment (Q2) fit, Anthropic tagged that moment under
Q3/Q4. The Q3/Q4 segment can then be short and the substance sits in Q2.

**Question splitting** is this toolkit's work. The release has whole transcripts;
Anthropic's analysis split them by main question, counting follow-ups under the main
question before them. `taikit/segment.py` rebuilds that split by finding the interviewer
turn that asks each main question, using phrase patterns in about 30 languages and a
longest-increasing-chain rule that keeps stray matches from displacing real ones. All
nine questions were located in 175,636 of 187,098 interviews (93.9%); Q9 in 99.4%.
Coverage by language is in `./tai info` (English 96.3%, Korean 87.1%, Arabic 80.4%). When
a question is not located, its turns fold into the previous question's segment.

**Language.** Non-English interviews (about half) are stored in their original language,
untranslated. Tags cover every language; text patterns (`--grep`, `search`,
`@consciousness-words`) only find the language you write them in.

**Word counts** (`user_words`) split on whitespace, so Japanese, Chinese and Thai answers
count as one or a few words. Compare lengths across languages with `user_chars`.

**Denominators.** `topic` reports each share against two bases: interviews with at least
one tag in the topic's taxonomy (people who answered that question in a taggable way;
76.6% of interviews for Q9), and all interviews. `compare` and the web *Who* tab use the
first as the base. `cooccur` compares topic interviews with all other interviews.

**Who is in the data.** Claude.ai and Claude Code users (Free, Pro, Max) with accounts at
least two weeks old, who chose to make their interview public and passed Anthropic's
filter. Anthropic reports that tag shares in this public subset sit within two
percentage points of the full 490,074 interviews for 97% of tags. Neither set samples
the general population.
