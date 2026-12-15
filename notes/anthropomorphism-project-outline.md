# Project outline: anthropomorphism of Claude in *Your thoughts on AI* interviews

Drafted 2026-12-13. Sources: `notes/anthropomorphism-literature-review.md` (20,442 words,
185 source links, 21 items marked UNVERIFIED) and a first data pass
(`notes/anthropomorphism-regex-baseline.py`).

Every measure comes from participants' own turns across a whole transcript. Anthropic's
tags and the toolkit's question split play no part.

## 1. Questions

- **RQ1.** Do participants who anthropomorphize Claude speak more positively about Claude?
- **RQ2.** Do they speak more positively in general, about things other than Claude?
- **RQ3.** How does a participant's overall emotional tone relate to anthropomorphic
  expressions? The tone score covers a whole interview, independent of any one AI.
  A second part asks which specific emotions go with anthropomorphic expressions.

Decisions on 2026-12-13: targets cover every AI platform, with the platform as a variable.
English comes first. Personality inference is set aside in favour of emotions.

"Claude" in RQ1 and RQ2 stands for any named AI platform. Each platform a participant names
gets its own anthropomorphism and positivity scores.

RQ1 and RQ2 form one test. A link to Claude positivity that survives control for general
positivity is specific to Claude. A link that disappears is a property of the speaker.

## 2. What the data allows

- 187,098 interviews, one sitting each, median 33 turns. No participant ID, date or
  demographic field exists. Country and language exist.
- A participant turn named Claude in 44,574 of 93,372 English interviews (47.7%). Among
  those interviews, a median of 2 participant turns named Claude.
- A participant turn named Claude in 32,573 of 93,726 non-English interviews (34.8%). That
  pattern matched Latin, Japanese, Korean and Russian spellings only.
- Platforms named in participant turns, base 93,372 English interviews: Claude 50.1%,
  ChatGPT/GPT/OpenAI 20.0%, Gemini 6.9%, Grok 2.7%, local models 2.5%, Copilot 1.9%;
  every other group under 1.5%. 40.6% named no platform and spoke of "AI" generically.
  Script: `notes/anthropomorphism-platform-mentions.py`.
- The interviewer is Claude, prompted to stay neutral. Its first-person language was
  sparse and scripted. It declined questions about its own views. The interviewer serves as
  a near-constant stimulus.
- Participants reach Claude in two registers: talk about Claude, and talk to the interviewer
  as Claude ("working with you like a coworker", r1-v9m3qwd8).

## 3. Constructs and measures

Each construct gets its own codebook and its own coding pass.

### 3.1 Anthropomorphic expressions (predictor)

Unit: one participant turn, with the shortest exact span as evidence. Every span records a
target: Claude, the interviewer as "you", another named platform, AI in general, a
hypothetical future AI. RQ1 pairs anthropomorphism and positivity within one AI. The
interviewer counts as Claude.

Code families, cut down from the merged scheme in the literature review (section 5):

| Family | Codes | Prior agreement in the literature |
|---|---|---|
| Mind attribution | experience (feels, wants, suffers); cognition (understands, knows, remembers); agency (decides, intends) | α 0.84–0.93 on simulated users (Yan et al. 2026); weaker on real text |
| Consciousness stance | affirms / denies / uncertain / speculates | no text agreement figure |
| Mechanistic description | "just a tool", "only statistics" | untested; explicit forms likely easy |
| Role framing | tool, assistant, colleague, teacher, therapist, friend, partner | κ 0.83 for sociability levels (Purington et al. 2017) |
| Personifying reference | he/she/it, given names | κ 0.90 in English (Purington et al. 2017); no figure outside English |
| Social behaviour toward the interviewer | thanks, compliments, care or apology, questions about its feelings | α 0.90 for user-to-assistant attribution (Yan et al. 2026) |

Modifiers on every span:

- polarity: affirmed, denied, asked, uncertain;
- hedge: none, "kind of", "as if it understood";
- figurative: literal, technical idiom ("it hallucinated"), metaphor;
- voice: own voice, reported AI speech, quoted other person, scenario, wish (`desired`, added
  2026-12-15);
- concessive: "I know it's just a program, but…".

Two indices stay separate, following Kim & Sundar's mindful/mindless split:

- a **belief index**: mind attribution plus consciousness stance;
- a **social index**: role framing, personifying reference, social behaviour.

A third count, the **desire count**, holds wishes for what an AI should be ("I want AI to
become a companion"). Wishes enter neither index, because a wish attributes nothing to an
existing AI.

A participant can deny Claude a mind and still thank it. Pooling the two indices would hide
those participants.

### 3.2 Positivity toward Claude (outcome, RQ1)

Evaluative spans whose target is Claude or Anthropic, scored from −2 to +2. Sub-types:
competence (accurate, fast, useful), character (honest, kind, safe), and the company.

**Overlap rule.** "Claude is like a friend to me" is anthropomorphic and positive at once.
Scoring that span on both measures would build RQ1's answer into the coding. The outcome
is computed twice: from all evaluative spans, and from spans that carry no anthropomorphism
code. Competence spans form the cleanest version.

### 3.3 Positivity in general (outcome and control, RQ2)

Three scores, each from −2 to +2:

- toward other AI platforms (ChatGPT, Gemini and others);
- toward AI's effect on society and the future;
- toward non-AI subjects the participant raises: work, family, health, institutions.

The third score is the closest proxy for dispositional positivity. Its coverage is uneven,
because the interview asked about AI throughout. The pilot will report how many
participants produce enough non-AI evaluative text to score.

A lexical tone score on the participant's own-state language ("I was thrilled", "I worry")
serves as a second, method-independent estimate.

### 3.4 Emotions (RQ3)

Source: `notes/emotion-anthropomorphism-literature-review.md` (about 11,900 words). Three
things stay separate in coding:

**Overall sentiment score (added 2026-12-13).** One score per participant on −1 to 1,
computed from all participant turns of an interview. Related to two things:

- anthropomorphism levels: the belief index and the social index, per 1,000 participant
  characters;
- single markers: personal pronouns for AI, role nouns, mind attributions, thanks,
  mechanistic denials.

Three versions of the score, so that one method does not carry RQ3:

1. an LLM rating of a whole interview's participant turns;
2. a mean of per-turn LLM ratings, which also yields a spread and a most-negative turn;
3. a lexical score (VADER or a similar lexicon) as a method-independent check.

Preview on 2026-12-13 (`notes/anthropomorphism-sentiment-compare.py`, random English
sample): VADER's interview score correlated 0.46 with log participant characters, LIWC-22
`tone_pos − tone_neg` −0.19, a RoBERTa classifier −0.09. Pairwise correlations between
methods sat at 0.25–0.56 (0.79 between two LIWC scores). Every score needs a length
control. LIWC-22 runs locally through `LIWC-22-cli` once its license server is started.

Two cautions. Spans where an AI holds the emotion ("Claude was happy to help") are removed
before scoring, because those spans are anthropomorphism markers. A second score drops
every AI-targeted span and keeps only non-AI subjects; that score is the stricter reading
of "independent of any one AI", and its coverage is thin.

- emotions a participant feels toward an AI;
- emotions a participant attributes to an AI (an anthropomorphism code in 3.1);
- a participant's emotional tone about non-AI subjects.

**Emotion codes (family E).** Same unit as 3.1: one participant turn, shortest evidence
span. The coding call does not see the anthropomorphism codes.

| Code | Values | Expected reliability (source) |
|---|---|---|
| Presence | explicit emotion word, idiom or exclamation; excludes plain evaluation and ritual thanks | high for explicit forms |
| Valence and intensity | −1 / 0 / +1; intensity 1–2; mixed flag | valence r = .70–.78 between raters on sentences and headlines (EmoBank; headline data) |
| Category | about 12 categories that collapse to 7 groups: joy/gratitude/awe/relief/hope/affection; anger; fear; unease; sadness/loss; guilt/embarrassment; surprise | moderate; GoEmotions' 27 categories reached a mean interrater r of about .28 |
| Holder | participant / "we" / another person / an AI (routed to 3.1 as experience attribution) | high |
| Target | closed list: interviewer, named platform, AI in general, future AI, AI company, other technology, non-AI subject, none | moderate; free-span targets reached κ .15 (GoodNewsEveryone), entity lists .82 (MPQA 3.0) |
| Temporal status | expressed now / recalled / habitual / anticipated | no figure for emotions |
| Flags | prompted by the interviewer's question; mirrors the interviewer's word; overlaps an anthropomorphism span | set by rule |

Every code records expressed emotion. Text labels matched 123 authors' own emotion labels at
macro F1 .40 over 28 labels (Li et al. 2025), so no code here claims felt emotion.

### 3.5 Hypotheses from prior work

| # | Hypothesis | Prior evidence |
|---|---|---|
| H1 | The social index goes with positive emotion toward that same AI | Purington et al. 2017: personification predicted log star rating, β = .15, in 587 Echo reviews |
| H2 | The link is stronger for warmth than for competence | Cheng, Lee et al. 2025: anthropomorphism–warmth r = .17, –competence r = −.07, per metaphor, 11,790 metaphors |
| H3 | Experience attribution goes with unease more than agency attribution does | Gray & Wegner 2012 |
| H4 | Anthropomorphism goes with more emotional language of both valences | Mubashir et al. 2026: joy r = +.10, neutral r = −.13, per user, 16,347 users |
| H5 | Angry participants who anthropomorphize speak worse of that AI | Crolic et al. 2022 (abstract only) |
| H6 | Loneliness or desire for connection goes with friend or companion framing | Epley et al. 2008; Bartz et al. 2016 (abstracts only) |
| H7 | Grief about model changes goes with strong anthropomorphism | De Freitas et al. 2024; Lai 2026 |
| H8 | Non-AI tone is weakly linked to anthropomorphism | no direct precedent |
| H9 | Anthropomorphism of platform A does not predict positivity toward platform B | discriminant check |

RQ2 has no direct precedent: no study related anthropomorphic language to emotional tone
about non-AI subjects.

### 3.6 Inferred personality (set aside)

The corpus has no self-report questionnaire. Any trait score from text is an expressed
style in one interview with an AI. It has no ground truth here.

Two options:

- **Big Five by LLM rating** of all participant turns. Familiar, with unknown validity in
  this setting.
- **Narrow, observable markers**: self-disclosure depth, emotional expressiveness,
  certainty versus tentativeness, elaboration, humour, trust in others, need for control.
  Each marker has a countable definition.

The literature review did not cover text-based personality inference or sentiment
measurement. Both need their own review before a codebook is written.

## 4. Confounds and controls

- **Shared rater.** One LLM pass that scores anthropomorphism and positivity together
  inflates their correlation. GPT-4's two criterion scores from one prompt correlated
  r = .979, against .315 for human experts (Stureborg et al. 2024). Passes are separate. Where possible, predictor and outcome
  come from different turns.
- **Exposure.** A participant who talks about Claude more has more chances to do both.
  Rates use Claude-targeted turns as their base.
- **Length.** Longer answers hold more of everything. Models control for participant
  characters; word counts fail for Japanese, Chinese and Thai.
- **Use context.** A participant who uses Claude for emotional support differs from one
  who uses Claude for code. Use context is coded from the text as a covariate.
- **Mirroring.** The interviewer reflects participants' words back. A span that repeats the
  interviewer's preceding turn is flagged.
- **Language and grammar.** German "die KI" takes "sie" by agreement. Pronoun codes record
  the antecedent noun. Comparisons run within a language.
- **Elicitation.** The interview asked every participant for one good and one bad
  experience. Valence in direct reply to those two prompts is flagged, judged from the
  interviewer's preceding turn.
- **Selection.** Participants are Claude users who chose to publish. Findings describe this
  group.

## 5. Coding method

- LLM annotation with a written codebook, one code family per call, on original-language
  text. Few-shot examples are negative only (Ibrahim et al. found positive examples raised
  false positives).
- A pinned model version, three runs per item, and human review of items whose runs
  disagree (Pangakis et al.).
- A second judge from another model family on a subsample. The interviewer, the AI
  under discussion and the annotator would otherwise all be Claude.
- Regex baselines for closed-class cues only: thanks, pronouns, role nouns. Each rate is
  reported before and after LLM validation. Dictionary hits fell from 65.5% to 41.7% of 621
  units after validation in Li & Banks 2026.
- Human gold labels: 100–300 turns per code family, at least two coders, with negated,
  hedged and reported-speech items included. Agreement is reported as κ or α on the
  positive class.

Codebooks go in `codebooks/` as TOML and codings in `codings/<codebook>/`, using the
existing `./tai codes` commands.

## 6. Analysis

Unit: one participant.

1. Describe: rates for each anthropomorphism family, by target and language.
2. RQ1: Claude positivity regressed on belief index and social index, with controls from
   section 4.
3. RQ2: add the three general-positivity scores. Compare the anthropomorphism coefficient
   before and after.
4. Discriminant check: anthropomorphism of Claude against positivity toward other AI
   platforms, and anthropomorphism of other platforms against positivity toward Claude.
5. RQ3: anthropomorphism indices regressed on personality markers.
6. Correct for annotation error with the human-labelled sample before reporting any
   coefficient. Baumann et al. estimated that about 31% of hypotheses reached wrong
   conclusions under uncorrected LLM labels; their base averaged uniformly over 37 tasks and
   plausible configurations.

Hypotheses and model specifications are written down before step 2 runs on the full sample.

## 7. Phases

| Phase | Work | Output |
|---|---|---|
| 0 | Second literature pass: emotions and anthropomorphism (done 2026-12-13) | `notes/emotion-anthropomorphism-literature-review.md` |
| 1 | Codebooks v0.1 for sections 3.1–3.3; development sample of 100 English interviews | TOML codebooks, open-issues list |
| 2 | Human gold labels and agreement; revise codebooks | agreement table per code |
| 3 | Pilot: 2,000 English interviews in which a participant named Claude | rates, coverage of non-AI text, first RQ1/RQ2 estimates |
| 4 | Preregistration | frozen analysis plan |
| 5 | Full English sample, then languages with native-speaker gold sets | main results |

## 8. Decisions

1. Target scope: every AI platform (decided 2026-12-13).
2. English first (decided 2026-12-13).
3. Human gold set: the user may code it. It is due in phase 2, after codebook v0.1 exists.
4. Personality: set aside. Emotions take its place (decided 2026-12-13).
5. `anthro` v0.3 (decided 2026-12-15): an inclusive "we" with an AI as co-agent is a `peer`
   role; hostile address to an AI gets its own social-act code, `hostility`; wishes get voice
   `desired` and form the desire count.
6. Human gold set (decided 2026-12-15): the user labels all 20 agree-01 interviews alone, blind to
   the model, at the level of participant turns, and rates each interview's positivity three ways.
   Agreement is human against model. A second human coder may label a subset later.

## 9. Gaps in the literature that this project would fill

- No source coded anthropomorphism in an AI-led interview.
- No verified study linked spontaneous anthropomorphic language to attitudes; prior outcome
  studies used surveys or manipulated cues.
- No source coded the "I know it's just a program, but…" construction.
- No study measured pronoun choice for AI outside English.
