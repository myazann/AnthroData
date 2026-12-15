# Codings: anthro and affect (span codebooks)

`codebooks/anthro.toml` and `codebooks/affect.toml` are span codebooks (`unit_kind = "span"`): one record
per coded span inside a participant turn, with `id`, `turn`, `span` (verbatim) and the codebook's dimensions.
An interview with no span gets `{"id": ..., "none": true}`.

- `dev-ids.txt`: interviews read while drafting. Never code them in a sample.
- `dev-01-frame.jsonl`: 100 random English interviews (seed `dev01`), whole transcripts. The same frame sits
  in `codings/affect/`.
- `dev-01.jsonl`: codes for the first 3 frame interviews, coded by Claude in one context on 2026-12-13 as a
  smoke test. The affect pass saw the anthro pass, so these records cannot test independence.
- Code names: both codebooks moved to v0.2 on 2026-12-13, which renamed the target code `other-product`
  to `other-platform` and the name field `product` to `platform`. Every dev-01 record was relabelled to
  match, and coders' `notes` now say "platform". The records were coded under v0.1 and are otherwise
  unchanged; their `codebook` field still reads `@0.1`.
- `anthro` moved to v0.3 on 2026-12-15: voice `desired` for wishes and "should" statements about an AI, family
  `hostility`, flag `prompted`, and inclusive "we" with an AI coded as `role`, `peer`. The dev-01 records were
  not recoded. They still pass `check`, because v0.3 only adds codes. Their wishes sit under `hypothetical`, so
  do not pool dev-01 with v0.3 records in one summary.

Agreement sample agree-01 (2026-12-15):

- `agree-01-frame.jsonl`: 20 random English interviews (seed `agree01`) outside dev-01 and `dev-ids.txt`; the
  excluded ids are in `agree-01-exclude.txt`. The same frame sits in `codings/affect/`. Leave these ids out of
  later samples.
- `agree-01-c1.jsonl`, `agree-01-c2.jsonl` (here and in `codings/affect/`): two coding agents per codebook
  (`anthro@0.3`, `affect@0.2`). Each saw only its codebook and the frame. Both used the same model and prompt,
  so their agreement measures run-to-run stability of one model, not agreement between different coders.
- `agree-01-summary.md`: agreement for both codebooks; `agree-01-disagreements.csv` in each folder lists every
  span the coders split on. Script: `notes/anthropomorphism-agreement.py`.

Human gold set gold-01 (set up 2026-12-15): one human coder labels all 20 agree-01 interviews, blind to the
model's codes.

- Labelling page: `./tai serve`, then http://127.0.0.1:8765/gold (or the `explorer-python` entry in
  `.claude/launch.json`, which runs the server without the `./tai` shell script). The page reads only the frame and
  the codebook. Labels save on every change to `gold-01-<coder>.json`, with a copy in the browser.
- Unit: one participant turn. Each label holds `family`, `voice`, `polarity`, `target` and, for `role`,
  `role_type`; no span text. Each interview also gets three ratings from -2 to +2 (AI as a tool, AI's effects on
  society, non-AI subjects; the last two allow "not discussed").
- Compare: `.venv/bin/python -I notes/anthropomorphism-gold-compare.py <coder>` writes
  `gold-01-<coder>-compare.md` and `gold-01-<coder>-disagreements.csv`. It uses only interviews marked done.
  The disagreements file shows the model's codes: open it only after labelling ends.

```
./tai codes batch codings/anthro/dev-01-frame.jsonl --start 3 --size 5     # read interviews
./tai codes check codings/anthro/dev-01.jsonl --codebook anthro             # codes valid
```

`check --frame` also verifies that every span occurs verbatim in its turn and that every frame interview
has a record. Summary and review commands do not support span codebooks yet.
