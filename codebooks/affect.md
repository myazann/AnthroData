# Expressed emotion and evaluation, by target

Codebook `affect` v0.2, drafted 2026-12-13. Unit: span.

**Status.** Draft. Built from notes/emotion-anthropomorphism-literature-review.md. Not yet tested for reliability between coders. English only. Code this codebook in a pass that does not see `anthro` codes. v0.2 (2026-12-13) renamed one target code to `other-platform` and its name field to `platform`; no other change yet.

**Unit of analysis.** One span inside one participant turn: the shortest run of the participant's exact words that carries one expressed emotion or one evaluation. A turn can hold several spans. An interview with no span gets one record `{"id": ..., "none": true}`. Interviewer turns are context only.

**Why these dimensions.** Valence is the dimension human raters agree on for short texts (r = .70 to .78 on sentences and headlines); fine emotion categories agree poorly (GoEmotions, mean interrater r about .28). The codebook therefore codes valence on every span and a coarse category on emotion spans. Targets come from a closed list, because free-text targets reached kappa .15 and entity lists .82 in prior annotation projects. Every code records what a participant expressed. No code claims what a participant felt. Emotions held by an AI ("Claude was happy to help") belong to the `anthro` codebook as experience attributions and are not coded here.

## Instructions

1. Read the whole interview once before coding. Code participant turns only.
2. Copy `span` verbatim from the turn. Keep it short.
3. `kind` = `emotion` when the participant names or shows a feeling of their own or of other people: an emotion word, an idiom ("blew my mind"), an exclamation. `kind` = `evaluation` when the participant judges something good or bad without a feeling word ("it's accurate", "the pricing is unfair").
4. Plain reports are not spans: "I use it for email". Ritual thanks to the interviewer are not spans.
5. Record the `target`: what the emotion or evaluation is about. "I was relieved when my code finally ran" has target `claude` only if the turn credits Claude with the result; otherwise `non-ai`.
6. Code each distinct emotion or evaluation once per turn. Do not code every adjective in a list separately unless targets or valences differ.
7. A negated emotion keeps its category with polarity `negated`: "I'm not worried about jobs" is `fear`, `negated`.
8. Ignore how human-like the participant makes the AI sound. Judge only feeling and judgement.
9. `notes` records doubts and alternatives considered.

## Dimensions

| Key | Type | Question |
|---|---|---|
| `kind` | single | Is the span an expressed emotion or an evaluation? |
| `holder` | single | Whose emotion or evaluation is it? |
| `target` | single | What is the emotion or evaluation about? |
| `valence` | single | Is the emotion or evaluation positive or negative? |
| `intensity` | single | How strong is the expression? |
| `category` | single | For an `emotion` span, which emotion? |
| `aspect` | single | For an `evaluation` span, what is judged? |
| `time` | single | When does the emotion or evaluation hold? |
| `polarity` | single | Is the emotion or evaluation affirmed? |
| `flags` | multi | Features worth tracking. |

### `kind`: Kind (one code)

Is the span an expressed emotion or an evaluation?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `emotion` | A feeling named or shown: emotion word, idiom, exclamation. | invented: "I was honestly terrified"; invented: "that blew my mind" |
| `evaluation` | A judgement of good or bad, better or worse, with no feeling word. | invented: "it's far more reliable than the others"; r1-v9m3qwd8: says Claude's paid plans are expensive and out of reach |

### `holder`: Holder (one code)

Whose emotion or evaluation is it?

*Rule.* An AI as holder is never coded in this codebook.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `participant` | The participant, including "I" inside a recalled episode. |  |
| `we` | A group that includes the participant: we, my team, my family, people like me. |  |
| `other-person` | Someone else: a child, a coworker, people in general. | r1-v9m3qwd8: the children were excited to see their drawings printed |

### `target`: Target (one code)

What is the emotion or evaluation about?

*Rule.* Choose the most specific target the turn supports. For `other-platform`, write the name in the `platform` field. An outcome the participant credits to an AI takes that AI as target. A social consequence of AI (jobs, misinformation, children's learning) takes `ai-society`.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `interviewer` | The AI interviewer or this interview. |  |
| `claude` | Claude, Claude Code or a named Claude model, and what it did for the participant. |  |
| `chatgpt` | ChatGPT, GPT models or OpenAI's assistant, and what it did. |  |
| `gemini` | Gemini, Bard or NotebookLM, and what it did. |  |
| `other-platform` | Any other named AI platform or model. Name it in `platform`. |  |
| `ai-general` | AI as the participant uses it, with no platform named. |  |
| `ai-society` | AI's effects on society, work, education, truth, or the future, including future AI. |  |
| `ai-company` | Anthropic, OpenAI, Google or the AI industry: conduct, pricing, limits, policy. | r1-v9m3qwd8: trusts Anthropic more for being open when things go wrong |
| `non-ai` | A subject other than AI: the participant's work, family, health, self, institutions, other technology. |  |
| `unclear` | No target can be resolved. |  |

### `valence`: Valence (one code)

Is the emotion or evaluation positive or negative?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `positive` | Pleasant feeling or favourable judgement. |  |
| `negative` | Unpleasant feeling or unfavourable judgement. |  |
| `mixed` | Both in one span that cannot be split: bittersweet, "scary but exciting". |  |
| `neutral` | Neither: plain surprise, curiosity. |  |

### `intensity`: Intensity (one code)

How strong is the expression?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `mild` | Unmarked or moderate: liked, a bit worried, useful, annoying. |  |
| `strong` | Marked by an intensifier, an extreme word or emphasis: love, terrified, life-changing, furious, useless. |  |

### `category`: Emotion category (one code)

For an `emotion` span, which emotion?

*Rule.* Use `not-emotion` for every `evaluation` span. Groups for analysis are given in each definition.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `not-emotion` | The span's kind is `evaluation`. |  |
| `joy` | Happiness, delight, fun, pride, satisfaction. Group: positive. |  |
| `gratitude` | Thankfulness for something received, beyond ritual thanks. Group: positive. |  |
| `admiration` | Awe, amazement, being impressed. Group: positive. |  |
| `relief` | A burden or worry lifted. Group: positive. |  |
| `hope` | Hope, excitement or optimism about something to come. Group: positive. |  |
| `affection` | Fondness, attachment, feeling close, feeling understood or cared for. Group: positive. |  |
| `anger` | Anger, frustration, annoyance, resentment, feeling betrayed. Group: anger. |  |
| `fear` | Fear, anxiety, worry, dread. Group: fear. |  |
| `unease` | Discomfort, creepiness, distrust, disgust, feeling watched or judged. Group: unease. |  |
| `sadness` | Sadness, loss, grief, loneliness, disappointment, hopelessness. Group: sadness. |  |
| `guilt` | Guilt, shame, embarrassment. Group: self-conscious. |  |
| `surprise` | Surprise or curiosity without clear valence. Group: surprise. |  |

### `aspect`: Evaluation aspect (one code)

For an `evaluation` span, what is judged?

*Rule.* Use `not-evaluation` for every `emotion` span.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `not-evaluation` | The span's kind is `emotion`. |  |
| `competence` | Quality of work: accuracy, speed, reliability, usefulness, errors, following instructions. |  |
| `character` | Manner or conduct of an AI or company: honest, safe, respectful, preachy, sycophantic, transparent. |  |
| `access` | Price, limits, availability, fairness of access. |  |
| `impact` | Effect on the participant's life or on society: made things better or worse. |  |
| `other` | Any other judged aspect. |  |

### `time`: Temporal status (one code)

When does the emotion or evaluation hold?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `now` | Expressed as current, or about this interview. |  |
| `recalled` | About a past episode. |  |
| `habitual` | A standing attitude or a repeated experience. |  |
| `anticipated` | About something expected, feared or hoped for, or a hypothetical. |  |

### `polarity`: Polarity (one code)

Is the emotion or evaluation affirmed?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `affirmed` | Stated as held. |  |
| `negated` | Stated as not held: "I'm not afraid of it". |  |

### `flags`: Flags (any number of codes)

Features worth tracking.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `prompted` | The span answers an interviewer question that asked for that valence (a time AI made something better or worse, a hope, a worry). |  |
| `mirrors-interviewer` | The span repeats an emotion or evaluation word from the interviewer's preceding turn. |  |
| `relational` | The span's wording casts the target AI in a social relation or gives it a mind ("it's like a friend to me", "I feel understood by it"). Used to compute positivity with and without such spans. |  |
| `low-confidence` | The coder is unsure of the kind, target or valence. |  |

## Open issues

- Two runs of one model agreed closely on agree-01 (20 interviews, 2026-12-15; codings/anthro/agree-01-summary.md): span F1 0.92, kappa 0.79 to 0.97 by dimension. No test yet with a human or a second model family.
- The line between `emotion` and `evaluation` needs cases ("I love how fast it is", "amazing").
- Spans that are both warm and anthropomorphic ("it's like a friend to me") are coded here by rule 8 and flagged `relational`; check that the flag is usable for the overlap analysis.
- Intensity has two levels; test whether coders agree on it at all.
- Non-AI spans may be too rare for a per-participant score. Report coverage.
- agree-01 gaps (judged minor on 2026-12-15): a bare "no" to the unease question (r1-afet35yb turn 18) was a negated `unease` span for one coder and no span for the other; "I don't like" split between negated `joy` and `unease` (r1-qt59huhf turn 28); trust has no positive category; `time` split between `now` and `habitual`; `aspect` between `impact` and `competence`; `target` between `ai-society` and `ai-general`; `prompted` does not say whether follow-up questions count.

## Record format

One JSON object per span, in a `.jsonl` file. An interview with no span gets one record `{"id": "...", "none": true}`:

```json
{"id": "r1-xxxxxxxx", "turn": 12, "span": "exact words copied from that participant turn", "kind": "emotion", "holder": "participant", "target": "interviewer", "valence": "positive", "intensity": "mild", "category": "not-emotion", "aspect": "not-evaluation", "time": "now", "polarity": "affirmed", "flags": [], "notes": ""}
```
