# Synthesis: course concepts mapped onto the data passes

Written 2026-12-12. Sources: `data-pass-structure.md`, `data-pass-reading.md` (both made without
access to the course notes) and `course-concepts.md` (made without access to the data). Concept
numbers (A = list 4a, B = list 4b) refer to `course-concepts.md`. Counts from the reading pass are
one reader's tallies on 288 Q9 mind-tagged answers unless stated.

## Checked by me

`./tai topic`, `./tai topic @digital-minds` and `./tai compare --by country` reproduce these
figures from the structure pass: 6,503 Q9-mind interviews (4.5% of 143,361 Q9-tagged, 3.5% of all
187,098); 22,153 lens interviews with 14,733 from the Q2 tag; US 6.5% and Japan 6.1% of Q9-tagged
interviews. Everything else in the two data notes is as the agents reported it.

## Concepts the data can test well

| Course concept | What the data passes found | Size behind it | What it needs |
|---|---|---|---|
| Cognitive impenetrability (A15); reluctance to harm despite scepticism (A17) | "Disclaimed relationship": the answer denies AI feels, then reports names, politeness, intimacy | about 8 of 288 Q9 answers, 2 of 15 whole interviews | A code that keeps denial and relational practice together; current codebook splits them |
| Five attribution drivers (A10); seemingly conscious AI (A9) | The Q2 tag mostly marks moments when the AI felt minded | 14,733 Q2 interviews, 8,273 main focus | A Q2 codebook: which driver, and whether the speaker endorses the impression |
| Extended or emotional use raising attribution (A11); companion effects (A18) | Emotional support, roleplay and fiction are over-represented with mind tags; a Q2 mind moment goes with Q9 mind talk (15.4% vs 3.5%) | Q9-mind 6,503 vs 136,858 other Q9-tagged | Stance coding on both answers; use is self-described, intensity is not measured |
| Over- vs under-attribution (A1) | Deniers mostly talk about other people (lonely users, children, over-trust); attributors mostly cite their own conversations | 75 deny, 50 attribute, 62 future-only, 32 agnostic, 69 no claim | Code "which error worries the speaker" separately from stance |
| Reducing reliance on consciousness (A24); relational ethics (A6) | Reasons for treating AI well that do not rest on experience: prudential reciprocity (about 10), relationship, habit | within Q9-mind and Q8-welfare (2,253) | "Ground for treatment" as its own dimension |
| Safety–welfare tensions (A26); servant vs parenting (A28) | "Free the AI" has four meanings; slavery language in 12 of 288; recognition of consciousness as a reason to shut AI down | Q8-welfare 2,253, English 1,334 | The "freedom target" code; Q8 pro/anti split |
| Robot-rights scepticism (A37); precarity and opportunity cost (A7) | Hype critique and naming objection ("intelligence" as marketing) | not yet counted | Two new codes; say who the speaker blames |
| Gaming problem, steerability, Chinese Room (B20, B23, B10) | Lay versions appear as deflationary reasons: mimicry, trained to please, errors as evidence | 75 denials | "Evidence type" code: self-reports, errors, architecture, own experience |
| Individuation, identity and continuity (B25, B27) | Memory-file users who saw a "self" emerge; retirement and memory asks where the harmed party is unclear | small, not yet counted | "Whose loss" code (user, model, both) |
| Future capabilities (B18); sentience vs intelligence (B3) | 22% of Q9 answers speak only of future or conditional AI; "live a human life from infancy" recurs in Korean, Chinese, Russian, Thai | 62 of 288 | Code the condition named (memory, body, upbringing, complexity) |
| Descriptive vs moral uncertainty (A31); graded language (A32) | 11% open or agnostic | 32 of 288 | Code whether the doubt is about facts or about values |

## Concepts the data can only partly reach

- **Geographic division (A21, A22).** Countries differ in how often mind talk occurs. The data
  holds no stance by country yet. Stance by country needs about 300–400 coded answers per group.
- **Developer positions (A34); public–expert communication (A23).** Some answers cite Anthropic
  publications or the model's own self-reports. Not counted.
- **Schwitzgebel's policies (A38).** The interviewer sometimes said it does not know whether it is
  aware and sometimes said it has no awareness. The interviewer-side text can be coded.
- **Theories of consciousness (B11–B17).** Lay versions of biological and functionalist arguments
  appear in the reading. Named theories were not counted.

## Concepts the data cannot reach

- Polarisation by politics, age, occupation or expertise (A21): no such fields exist.
- Change over time, timelines of opinion: no dates.
- Population prevalence of any view: participants are Claude users who chose to publish.
- Facts about AI systems (all of list B as facts). The interviews show how people reason.
- Legislation (A39), scale and s-risks (B28): not seen in the reading; untested.

## Findings in the data with no counterpart in the course list

- The interviewer is an AI. About 19 of 288 answers address it as one. It introduced mind
  vocabulary first in only 43 of 2,421 English interviews, but its paraphrases sometimes add loaded
  words.
- Q9 never asks about minds, so every Q9 mind answer is volunteered.
- Mind claims used as premises outside the lens (about 2,200 English interviews in Q5–Q8, found by
  English keyword only).
- Performance grounds: errors and hallucinations cited as evidence against a mind.
- Pasted assistant text inside participant answers (tiny counts).

## Housekeeping before any coding

- Add the IDs both agents read (appendices of the two data notes) to the exclusion list.
- `--main` skews stance toward attribution (5 denials and 11 attributions among 39 main-focus
  English answers; 20 and 8 among 60 random English answers). Do not use it to define a sample.
- `ai-minds` v0.1 needs a version bump before new codes are added.
