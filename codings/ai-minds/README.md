# Coding with the `ai-minds` codebook

Codebook: [codebooks/ai-minds.md](../../codebooks/ai-minds.md) (source: `codebooks/ai-minds.toml`, v0.1).

## Files

| File | What |
|---|---|
| `dev-ids.txt` | 56 development-sample ids used to draft the codebook, plus 14 ids seen in passing. All left out of coding samples. |
| `sample-01-frame.jsonl` | The 100 answers drawn for coding, with their text. |
| `sample-01-frame.meta.json` | How sample 01 was drawn: frame, seed, exclusions. |
| `sample-01.jsonl` | The codes, one record per answer (coder: claude-opus-5.5, single pass). |
| `sample-01-summary.md` | Shares with Wilson 95% intervals, cross-tabs, and an English vs other-language split. |
| `sample-01-review.csv` | Codes next to the answer text, for checking in a spreadsheet. |

## Sample 01

- Frame: the 6,470 interviews tagged *AI's mind and moral status* in Q9 whose Q9 answer the toolkit located (33 of the tag's 6,503 interviews have no located answer).
- Draw: order the frame by `hash(id:q:s01)`, drop the 63 excluded ids found in it, keep the first 100.
- The draw is a simple random sample of the frame minus 63 answers. It carries no weights.
- Composition: 65 English, 35 in 11 other languages; the tag was the answer's main focus in 55.
- Coding: one coder (Claude), one pass, coded from the original language. `evidence_en` paraphrases each answer's key passage in English.
- Reliability: not yet measured. Treat every share as provisional.

Reproduce or extend:

```
./tai codes draw ai-minds -n 100 --seed s01 --exclude codings/ai-minds/dev-ids.txt --out codings/ai-minds/sample-01-frame.jsonl
./tai codes check codings/ai-minds/sample-01.jsonl --frame codings/ai-minds/sample-01-frame.jsonl
./tai codes summary codings/ai-minds/sample-01.jsonl --frame codings/ai-minds/sample-01-frame.jsonl --by lang_group
```

A new sample should use a new seed and add sample 01's ids to the exclusion file.
