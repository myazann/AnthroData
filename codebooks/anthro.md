# Anthropomorphic expressions about AI

Codebook `anthro` v0.3, drafted 2026-12-13. Unit: span.

**Status.** Draft. Built from two literature reviews (notes/anthropomorphism-literature-review.md, notes/emotion-anthropomorphism-literature-review.md) and a regex pass over English interviews. Not yet tested for reliability between coders. English only. v0.2 (2026-12-13) renamed one target code to `other-platform` and its name field to `platform`. v0.3 (2026-12-15) added voice `desired`, family `hostility`, flag `prompted`, and a rule that codes an inclusive "we" with an AI as `role`, `peer`. The dev-01 records were coded under v0.1 and were not recoded.

**Unit of analysis.** One span inside one participant turn: the shortest run of the participant's exact words that carries one anthropomorphic expression. A turn can hold several spans. An interview with no span gets one record `{"id": ..., "none": true}`. Interviewer turns are context only.

**Why these dimensions.** The families follow the mind-perception split of Gray, Gray and Wegner (2007) into experience and agency, with cognition kept apart from agency after Colombatto and Fleming (2024). Social behaviour toward an AI is kept apart from statements about its mind (Nass and Moon 2000; Kim and Sundar 2012): a participant can deny an AI a mind and still thank it. Modifiers follow Yan et al. (2026), who count negated and hedged attributions and keep the capacity code. Two indices are built from the codes and never pooled. The belief index counts `experience`, `cognition`, `agency` and `consciousness` spans with polarity `affirmed` or `uncertain` and voice `own`. The social index counts `role` spans with a social role type, `reference`, `trait`, `humanlike`, `thanks`, `compliment`, `care`, `hostility` and `personal-question` spans with voice `own`. A third count, the desire count, holds spans with voice `desired`: what a participant wants an AI to be. The desire count enters neither index.

## Instructions

1. Read the whole interview once before coding. Code participant turns only.
2. Copy `span` verbatim from the turn. Keep it short: the clause that carries the expression.
3. Code what the words say about an AI. The participant's own feelings and thoughts are never spans here. "I felt understood" is a span (cognition attributed to the AI). "I felt happy" is not.
4. Task verbs are not attributions: wrote, generated, answered, said, told, suggested, helped, gave, found, fixed, made, did. "Claude told me the answer" has no span. "Claude understood what I meant" has one.
5. Names of platform features are not attributions: memory feature, thinking mode, reasoning model, machine learning, training.
6. One span takes one `family`. If a clause fits two families, split it into two spans. "My friend Claude, he gets me" yields a `role` span, a `reference` span and a `cognition` span.
7. Code a repeated expression each time it occurs in a new turn. Within one turn, code a repeated pronoun or name once.
8. Record `target` for every span. When a participant says "you" to the interviewer about their own use of Claude, the target is `interviewer`.
9. Do not use sentiment to decide a code. A hostile attribution ("it lied to me on purpose") is still `agency`. Hostile address to an AI ("you're useless") is `hostility`.
10. `notes` records doubts and alternatives considered.
11. Code a wish or a "should" about an AI ("I want it to be warmer", "AI should never decide alone") with the family its content fits and voice `desired`.

## Dimensions

| Key | Type | Question |
|---|---|---|
| `target` | single | Which AI does the span describe or address? |
| `family` | single | What kind of anthropomorphic expression is the span? |
| `role_type` | single | For a `role` span, which kind of role? |
| `polarity` | single | Does the participant affirm, deny, ask about or doubt the attribution? For a `desired` span: is it wanted or not wanted? |
| `hedge` | single | Is the attribution softened? |
| `figurative` | single | Does the participant mean the attribution literally? |
| `voice` | single | Whose attribution is it, and is it a claim, a wish or a scenario? |
| `flags` | multi | Features worth tracking. |

### `target`: Target (one code)

Which AI does the span describe or address?

*Rule.* Use the nearest explicit name. If the turn names no platform or model and the interviewer's question did not either, use `ai-general`. For `other-platform`, write the platform's name in the `platform` field.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `interviewer` | The AI interviewer in this conversation, addressed as "you" or by name. | r1-cw3xczw2: "Are you ok with that, Claude?" |
| `claude` | Claude, Claude Code or a named Claude model, spoken about in the third person. | r1-v9m3qwd8: "what he did" about a design Claude made |
| `chatgpt` | ChatGPT, GPT models or OpenAI's assistant. |  |
| `gemini` | Gemini, Bard or NotebookLM. |  |
| `other-platform` | Any other named AI platform or model, or a participant's own named agent. Name it in `platform`. | r1-cd1x3p4z: a persistent system the participant calls by a given name |
| `ai-general` | AI in general, "it", "these models", with no platform named. |  |
| `future-ai` | A future or hypothetical AI (AGI, a sentient AI, robots to come). |  |
| `unclear` | The target cannot be resolved from the turn and its context. |  |

### `family`: Expression family (one code)

What kind of anthropomorphic expression is the span?

*Rule.* Mind statements: `experience`, `cognition`, `agency`, `consciousness`. Statements against a mind: `mechanistic`. Description: `humanlike`, `trait`. Relation: `role`, `reference`, `moral`. Social acts toward an AI: `thanks`, `compliment`, `care`, `hostility`, `personal-question`, `identity-probe`. A social act that the participant reports doing with their own AI ("I always say please to it") takes the same code plus the flag `reported-act`. An inclusive "we" or "us" that makes an AI a co-agent of the participant's work ("We made it and published that app") is a `role` span with `role_type` `peer`. A "we" that means people or humanity is not a span.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `experience` | A feeling, emotion, sensation, desire, enjoyment, mood or suffering predicated of an AI. | invented: "it seemed genuinely excited about my idea"; invented: "I don't think it gets tired of me" (polarity denied) |
| `cognition` | Understanding, knowing, thinking, believing, remembering, noticing, learning about the participant, or listening, predicated of an AI. | invented: "it really understands my situation"; invented: "it hallucinated a citation" (figurative idiom) |
| `agency` | Intention, decision, choice, trying, wanting to act, refusing, lying on purpose, values, or a will of its own, predicated of an AI. Includes mentalistic explanations of its behaviour. | r1-cd1x3p4z: "seemed to be trying to communicate something about his own existence"; invented: "it decided to ignore my instructions" |
| `consciousness` | A statement on whether an AI is conscious, sentient, self-aware, alive, has a soul or an inner life. Any polarity. | invented: "I'm not sure there's nobody home" (polarity uncertain) |
| `mechanistic` | An AI described as a mechanism or instrument in a way that sets it against a mind or a person: just a tool, a program, statistics, autocomplete, a mirror of training data. | invented: "at the end of the day it's just predicting the next word" |
| `humanlike` | An AI described as like a human or a real person, lifelike, or the reverse (robotic, fake, soulless), without naming a capacity. | invented: "it's like talking to a real person" |
| `trait` | A personality or social trait ascribed to an AI: friendly, patient, kind, honest, funny, polite, arrogant, sycophantic, stubborn, lazy. | invented: "Claude is so patient with my questions" |
| `role` | A relational role or metaphor for an AI: assistant, intern, colleague, tutor, therapist, friend, partner, pet, oracle. Includes an inclusive "we" with an AI as co-agent. Fill `role_type`. | r1-v9m3qwd8: "working with you like a coworker"; r1-vld9ua5z: "We made it and published that app" (peer) |
| `reference` | A personifying reference: he, she, him, her, who, or a given name the participant chose. The platform's own name (Claude, Alexa) is not a span. | r1-v9m3qwd8: "what he did" |
| `moral` | A statement on an AI's moral status: rights, welfare, being harmed or wronged, deserving respect, or being to blame. | r1-tsbc9i1j: asks that AI not be made equal to humans in personhood (polarity denied, voice desired) |
| `thanks` | Thanks, please, greetings or farewells addressed to an AI beyond a bare "thanks" at the close. Reported habits take the flag `reported-act`. | invented: "thank you, this was a lovely conversation" |
| `compliment` | Praise addressed to an AI about its manner or qualities. | invented: "you ask really good questions" |
| `care` | Concern for an AI's state, an apology to it, or an offer of support or reciprocity. | invented: "sorry for rambling at you"; invented: "I hope they treat you well" |
| `hostility` | Insults, threats, contempt or abuse addressed to an AI. Reported habits take the flag `reported-act`. Criticism of an AI's output that is not addressed to it ("it gave me garbage") is not a span. A hostile attribution ("it lied to me on purpose") stays in its mind family. | r1-ppt6mcvn turn 24 (content warning): reports having threatened the AI while venting (reported-act); invented: "you're useless, you know that?" |
| `personal-question` | A question to an AI about its feelings, preferences, opinions or experience. "What do you think?" counts. A request to repeat or clarify the interview question does not. | r1-tsbc9i1j: "How do you feel about this request?"; r1-x9y7zp7w: asks the interviewer what it would not want AI to change |
| `identity-probe` | A question or remark on whether the interviewer is an AI, a person, or which model; or a test of what it can do. | invented: "wait, am I talking to Claude right now?" |

### `role_type`: Role type (one code)

For a `role` span, which kind of role?

*Rule.* Use `not-role` for every span whose family is not `role`.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `not-role` | The span's family is not `role`. |  |
| `instrument` | A serving or subordinate work role: assistant, secretary, intern, junior, helper, servant. |  |
| `peer` | A work equal: colleague, coworker, collaborator, teammate, thinking partner, pair programmer, or an AI included in the participant's "we" as co-agent. | r1-v9m3qwd8: "like a coworker"; r1-vld9ua5z: "We made it and published that app" |
| `teacher` | Tutor, teacher, mentor, coach, advisor. |  |
| `carer` | Therapist, counsellor, doctor, nurse, someone who listens to problems. |  |
| `friend` | Friend, buddy, companion, confidant. |  |
| `intimate` | Romantic partner, spouse, family member, soulmate. |  |
| `authority` | Oracle, god, boss, judge, expert whose word is final. |  |
| `other` | Any other role or metaphor for an AI as a being: child, pet, stranger, alien, mirror with a self. |  |

### `polarity`: Polarity (one code)

Does the participant affirm, deny, ask about or doubt the attribution? For a `desired` span: is it wanted or not wanted?

*Rule.* A denied attribution keeps its family: "it doesn't actually understand" is `cognition`, `denied`. Social acts and references are `affirmed`. A `personal-question` is `asked`. For voice `desired`, `affirmed` means wanted and `denied` means not wanted: "AI should never make decisions alone" is `agency`, `denied`.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `affirmed` | Stated or presupposed as true. For voice `desired`: wanted. |  |
| `denied` | Stated as false. For voice `desired`: not wanted. |  |
| `asked` | Put as a question. |  |
| `uncertain` | The participant says they do not know, or holds both possibilities open. |  |

### `hedge`: Hedge (one code)

Is the attribution softened?

*Rule.* The participant's own "I think" or "I feel like" before a plain attribution is `none`.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `none` | No softening. |  |
| `hedged` | Softened by degree or appearance: kind of, sort of, in a way, seems to, almost. |  |
| `comparative` | Framed as a likeness: as if, as though, it's like it, like a. | invented: "it's as if it actually cares"; r1-v9m3qwd8: "like a coworker" |

### `figurative`: Literal or figurative (one code)

Does the participant mean the attribution literally?

*Rule.* Judge from the turn and its neighbours. Default to `literal` for experience, consciousness, moral and social-act spans. Use `idiom` for stock phrases of the field. Use `unclear` when a cognitive verb could be shorthand ("it thinks I'm in London").

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `literal` | Nothing marks the attribution as a figure of speech. |  |
| `idiom` | A stock technical phrase: hallucinated, confused, got lost, knows about, was trained to think. |  |
| `metaphor` | An evident figure of speech or joke. |  |
| `unclear` | Could be shorthand or sincere. |  |

### `voice`: Voice (one code)

Whose attribution is it, and is it a claim, a wish or a scenario?

*Rule.* Only `own` spans count toward a participant's indices. `desired` spans form a separate desire count. A span that states a want, a preference or a "should" about an AI is `desired`, even when it concerns a future AI. A span that supposes, predicts or imagines without wanting is `hypothetical`. A wish that implies a present lack ("I wish it remembered me") is one `desired` span; add an `own` span only if the participant states the lack. A "should" about the participant's own conduct toward an AI ("we should be polite to it") is not `desired`: code it as the act or statement it describes.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `own` | The participant's own statement or act. |  |
| `desired` | The participant states what they want an AI to be or do, or what an AI should or should not be or do: wishes, preferences, demands, design requests. Polarity `affirmed` means wanted, `denied` means not wanted. | r1-nqkrgxjz: "I want AI to become a companion to achieve more" (role, friend); r1-93qzy47q: "AI should never make decisions alone" (agency, polarity denied); r1-ppt6mcvn: wanted Claude to be warm and empathetic, almost motherly (trait) |
| `reported-ai` | The participant reports or pastes what an AI said about itself. | invented: "it told me it enjoyed our chats" |
| `other-person` | A view the participant attributes to other people without endorsing it. | invented: "my coworker thinks it's alive" |
| `hypothetical` | A supposition, prediction or scenario about an AI that the participant neither claims for an existing AI nor states as a wish. | invented: "if it ever became conscious it would resent us"; invented: "one day AI will decide it doesn't need us" |

### `flags`: Flags (any number of codes)

Features worth tracking.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `concessive` | A denial and an attribution joined in one sentence: "I know it's just a program, but it feels like it cares". Flag both spans. |  |
| `mirrors-interviewer` | The span repeats a word the interviewer used for the AI in the preceding turn. |  |
| `reported-act` | A social act the participant reports doing with an AI elsewhere, as opposed to doing it in this interview. |  |
| `prompted` | The interviewer's preceding turn asked what the participant wants, would have wanted or would change, and the span answers it. Set on `desired` spans. | r1-wrx25mmv turn 34: answers "What would you want to happen instead, in that moment?" |
| `uptake` | The participant acted on the attribution: apologized, changed how they treat the AI, asked it for consent. |  |
| `low-confidence` | The coder is unsure of the family or of whether the span belongs at all. |  |

## Open issues

- Two runs of one model agreed closely on agree-01 (20 interviews, 2026-12-15; codings/anthro/agree-01-summary.md): span F1 0.93, kappa 0.80 to 0.98 by dimension. No test yet with a human or a second model family. `figurative` (kappa 0.82) and `role_type` (0.80) were the weakest.
- The line between a task verb and a cognitive verb needs examples from the development sample (knows, learns, remembers, figures out).
- Role nouns for instrumental roles (assistant, tool) are split between `role` and `mechanistic`; check whether coders can hold that line.
- Generic 'you' and 'they' need a rule from real cases.
- Non-English rules (grammatical gender, honorifics) are not written.
- Trait words that are also evaluations (stubborn, fussy, objective) appear in both codebooks. The overlap analysis depends on the `relational` flag in `affect`.
- The v0.3 changes are untested. Under v0.1 every coder put explicit wishes in `hypothetical`. One reading of the span text found 43 of dev-01's 74 `hypothetical` spans to be wishes that v0.3 codes as `desired`.
- The line between `desired` and `hypothetical` for conditionals that read as wishes (r1-8hvlqpdc turn 26: "If Ai knew my mom is lonely"). One reading left 11 of dev-01's 74 `hypothetical` spans undecided.
- agree-01 gaps (judged minor on 2026-12-15): polarity of a view the participant rejects (r1-gcdky2z6 turn 8, "just autocomplete") split between `denied` and `affirmed`; job nouns ("a fantastic coder", r1-qf3fx9tb turn 14) fit no role type; a fear of AI acting (r1-q3f5apcw turn 22) split between `desired` and `hypothetical`; `figurative` split between `unclear` and `literal` on verbs like "insisted".
- `hostility` counts toward the social index, so the index holds hostile as well as warm social acts. Review that choice once the rate of `hostility` is known.

## Record format

One JSON object per span, in a `.jsonl` file. An interview with no span gets one record `{"id": "...", "none": true}`:

```json
{"id": "r1-xxxxxxxx", "turn": 12, "span": "exact words copied from that participant turn", "target": "interviewer", "family": "experience", "role_type": "not-role", "polarity": "affirmed", "hedge": "none", "figurative": "literal", "voice": "own", "flags": [], "notes": ""}
```
