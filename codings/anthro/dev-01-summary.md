# dev-01 summary: 100 English interviews, coded 2026-12-13 with anthro@0.1 and affect@0.1 (code names as in v0.2)

```
anthro: 600 records; check: OK
affect: 1228 records; check: OK

Base for every share below: 100 development interviews (random English, seed dev01).

ANTHRO: 591 spans, 481 in the participant's own voice. Interviews with >=1 own-voice span: 87

Family (own voice)
  code                    spans  interviews
  cognition                 107     52 (52%)
  role                       80     37 (37%)
  agency                     64     35 (35%)
  mechanistic                51     30 (30%)
  trait                      43     29 (29%)
  experience                 30     14 (14%)
  reference                  27     16 (16%)
  humanlike                  22     17 (17%)
  moral                      16      6 (6%)
  consciousness              12      8 (8%)
  personal-question          10      7 (7%)
  thanks                      7      7 (7%)
  care                        6      4 (4%)
  identity-probe              4      4 (4%)
  compliment                  2      2 (2%)

Target (own voice)
  code                    spans  interviews
  ai-general                284     78 (78%)
  claude                     86     28 (28%)
  other-platform             53      6 (6%)
  interviewer                39     17 (17%)
  chatgpt                    12      6 (6%)
  future-ai                   4      2 (2%)
  gemini                      2      1 (1%)
  unclear                     1      1 (1%)

Role type (own voice)
  code                    spans  interviews
  peer                       29     17 (17%)
  friend                     20     11 (11%)
  instrument                 11      9 (9%)
  other                       6      6 (6%)
  teacher                     6      4 (4%)
  authority                   4      4 (4%)
  carer                       3      3 (3%)
  intimate                    1      1 (1%)

Polarity (own voice)
  code                    spans  interviews
  affirmed                  371     82 (82%)
  denied                     87     39 (39%)
  asked                      14     10 (10%)
  uncertain                   9      7 (7%)

Hedge (own voice)
  code                    spans  interviews
  none                      418     83 (83%)
  comparative                34     21 (21%)
  hedged                     29     21 (21%)

Figurative (own voice)
  code                    spans  interviews
  literal                   328     66 (66%)
  unclear                    79     46 (46%)
  idiom                      49     38 (38%)
  metaphor                   25     16 (16%)

Voice (all spans)
  code                    spans  interviews
  own                       481     87 (87%)
  hypothetical               74     40 (40%)
  other-person               23     14 (14%)
  reported-ai                13      3 (3%)

Flags: {'low-confidence': 205, 'concessive': 10, 'mirrors-interviewer': 3, 'uptake': 11, 'reported-act': 9}

Belief index >0: 61 interviews; social index >0: 55; both: 38; mechanistic span: 30; mechanistic and social: 20

AFFECT: 1228 spans. Interviews with >=1 span: 100

Kind
  code                    spans  interviews
  evaluation                854     99 (99%)
  emotion                   374     90 (90%)

Target
  code                    spans  interviews
  ai-general                494     98 (98%)
  ai-society                251     76 (76%)
  claude                    164     48 (48%)
  non-ai                    116     58 (58%)
  ai-company                109     58 (58%)
  chatgpt                    41     20 (20%)
  other-platform             24     13 (13%)
  interviewer                15     10 (10%)
  gemini                     12      9 (9%)
  unclear                     2      2 (2%)

Valence
  code                    spans  interviews
  positive                  602    100 (100%)
  negative                  595     98 (98%)
  neutral                    19     17 (17%)
  mixed                      12     11 (11%)

Emotion category
  code                    spans  interviews
  fear                       72     39 (39%)
  joy                        65     42 (42%)
  unease                     53     38 (38%)
  hope                       41     32 (32%)
  admiration                 31     26 (26%)
  anger                      27     16 (16%)
  sadness                    25     16 (16%)
  surprise                   20     18 (18%)
  affection                  19     11 (11%)
  relief                     10      8 (8%)
  guilt                       8      6 (6%)
  gratitude                   3      3 (3%)

Evaluation aspect
  code                    spans  interviews
  competence                327     92 (92%)
  impact                    290     87 (87%)
  other                     108     63 (63%)
  character                  99     50 (50%)
  access                     30     22 (22%)

Flags: {'low-confidence': 222, 'relational': 39, 'prompted': 319, 'mirrors-interviewer': 27}

Per-interview net valence = mean of span valences (+1/-1/0), participant or 'we' as holder, affirmed spans.
  interviews with a score: AI (named or in general) 99; same without relational-flag spans 99; all targets 100; non-AI subjects 56

Preview correlations (development sample; spans per 1,000 participant characters vs net valence):
  social index x valence toward AI: Pearson r = -0.10 (n = 99 interviews)
  social index x same, relational spans removed: Pearson r = -0.14 (n = 99 interviews)
  social index x valence over all targets: Pearson r = +0.06 (n = 100 interviews)
  social index x valence toward non-AI subjects: Pearson r = -0.19 (n = 56 interviews)
  belief index x valence toward AI: Pearson r = -0.16 (n = 99 interviews)
  belief index x same, relational spans removed: Pearson r = -0.13 (n = 99 interviews)
  belief index x valence over all targets: Pearson r = -0.06 (n = 100 interviews)
  belief index x valence toward non-AI subjects: Pearson r = -0.27 (n = 56 interviews)
```
