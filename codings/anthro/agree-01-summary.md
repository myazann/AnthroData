# agree-01: agreement between two independent coders (agree-01-c1 vs agree-01-c2)

Frame: 20 random English interviews outside dev-01 (`codings/anthro/agree-01-frame.jsonl`). Each codebook was applied by two coding agents that saw only the codebook and the frame. Script: `notes/anthropomorphism-agreement.py`.

Detection agreement = 2 x matched / (c1 spans + c2 spans); it averages over spans, so interviews with many spans weigh more. Kappa uses matched pairs only. ICC(2,1) averages over interviews scored by both coders. Brackets: 95% bootstrap interval over interviews.

## anthro (anthro@0.3)

```
coder 1 (agree-01-c1): 103 spans, 5.2 per interview, 1 interviews with no span, low-confidence 37 (36% of spans)
coder 2 (agree-01-c2): 106 spans, 5.3 per interview, 1 interviews with no span, low-confidence 36 (34% of spans)

Detection agreement, base: spans of both coders in 20 interviews
  code                    c1    c2 matched      F1  95% interval
  any span               103   106      97    0.93  [0.88, 0.97]
  any own-voice span      77    80      74    0.94  [0.89, 0.98]
  same family required:
    role                  24    25      22    0.90  [0.83, 0.96]
    cognition             23    24      22    0.94  [0.88, 1.00]
    agency                19    18      16    0.86  [0.76, 0.96]
    trait                 17    18      15    0.86  [0.60, 0.95]
    mechanistic            5     6       5    0.91  [0.67, 1.00]  (fewer than 10 spans per coder: no reading)
    humanlike              4     4       4    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    consciousness          3     3       3    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    moral                  3     3       3    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    reference              2     1       1    0.67  [0.00, 1.00]  (fewer than 10 spans per coder: no reading)
    experience             1     2       1    0.67  [0.00, 1.00]  (fewer than 10 spans per coder: no reading)
    thanks                 1     1       1    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    identity-probe         1     1       1    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)

Code agreement on 97 matched pairs (any family)

  dimension      pairs  agree  kappa
  family            97   0.97   0.96
  target            97   0.99   0.98
  voice             97   0.98   0.95
  polarity          97   0.96   0.91
  hedge             97   0.97   0.83
  figurative        97   0.92   0.82
  role_type         24   0.83   0.80

  flag                   c1   c2  both  pos. agreement   (matched pairs)
  low-confidence         33   29    26            0.84
  concessive              2    2     2            1.00
  mirrors-interviewer     0    0     0             nan
  reported-act            0    0     0             nan
  prompted               11   10    10            0.95
  uptake                  1    1     1            1.00

  Most frequent family disagreements on matched pairs (coder 1 -> coder 2):
    role -> trait: 1
    agency -> cognition: 1
    reference -> role: 1

  Most frequent voice disagreements on matched pairs (coder 1 -> coder 2):
    desired -> hypothetical: 1
    reported-ai -> own: 1

  Most frequent target disagreements on matched pairs (coder 1 -> coder 2):
    future-ai -> ai-general: 1

Interview-level agreement, spans per 1,000 participant characters, base: 20 interviews
  measure                                  n     ICC  95% interval         r   mean c1 mean c2
  belief index                            20    0.97  [ 0.92, 1.00]    0.98     0.66   0.71
  social index                            20    0.96  [ 0.83, 1.00]    0.96     0.52   0.55
  desire count                            20    0.95  [ 0.67, 1.00]    0.95     0.35   0.30
  mechanistic (own voice)                 20    0.86  [ 0.09, 1.00]    0.86     0.06   0.08
```

## affect (affect@0.2)

```
coder 1 (agree-01-c1): 310 spans, 15.5 per interview, 0 interviews with no span, low-confidence 73 (24% of spans)
coder 2 (agree-01-c2): 306 spans, 15.3 per interview, 0 interviews with no span, low-confidence 40 (13% of spans)

Detection agreement, base: spans of both coders in 20 interviews
  code                    c1    c2 matched      F1  95% interval
  any span               310   306     282    0.92  [0.89, 0.94]
  kind emotion            87    83      78    0.92  [0.87, 0.96]
  kind evaluation        223   223     201    0.90  [0.87, 0.93]
  same emotion category required:
    fear                  20    22      20    0.95  [0.93, 1.00]
    unease                20    15      12    0.69  [0.50, 0.86]
    joy                   11     9       8    0.80  [0.40, 1.00]
    anger                  9    11       9    0.90  [0.80, 1.00]
    hope                   9     8       8    0.94  [0.67, 1.00]  (fewer than 10 spans per coder: no reading)
    surprise               4     4       3    0.75  [0.50, 1.00]  (fewer than 10 spans per coder: no reading)
    affection              4     3       3    0.86  [0.67, 1.00]  (fewer than 10 spans per coder: no reading)
    admiration             3     3       2    0.67  [0.00, 1.00]  (fewer than 10 spans per coder: no reading)
    sadness                3     3       3    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    guilt                  2     3       2    0.80  [0.67, 1.00]  (fewer than 10 spans per coder: no reading)
    gratitude              2     2       2    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
  same target required:
    ai-general           139   133     122    0.90  [0.86, 0.93]
    ai-society            78    84      69    0.85  [0.79, 0.91]
    claude                33    29      27    0.87  [0.73, 1.00]
    non-ai                27    27      22    0.81  [0.70, 0.94]
    ai-company            18    17      16    0.91  [0.78, 1.00]
    chatgpt                9     9       9    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    gemini                 4     4       4    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    interviewer            2     2       2    1.00  [1.00, 1.00]  (fewer than 10 spans per coder: no reading)
    unclear                0     1       0    0.00  [0.00, 0.00]  (fewer than 10 spans per coder: no reading)

Code agreement on 282 matched pairs (any kind)

  dimension      pairs  agree  kappa
  kind             282   0.99   0.97
  holder           282   1.00   0.92
  target           282   0.96   0.95
  valence          282   0.98   0.96
  intensity        282   0.96   0.91
  time             282   0.90   0.84
  polarity         282   0.99   0.79
  category          81   0.89   0.87
  aspect           204   0.90   0.85

  flag                   c1   c2  both  pos. agreement   (matched pairs)
  low-confidence         56   33    23            0.52
  prompted               75   59    51            0.76
  mirrors-interviewer     2    3     2            0.80
  relational              6    8     6            0.86

  Most frequent target disagreements on matched pairs (coder 1 -> coder 2):
    ai-society -> ai-general: 4
    ai-general -> ai-society: 3
    claude -> ai-society: 2
    non-ai -> ai-general: 1
    ai-general -> unclear: 1

  Most frequent kind disagreements on matched pairs (coder 1 -> coder 2):
    evaluation -> emotion: 2
    emotion -> evaluation: 1

  Most frequent category disagreements on matched pairs (coder 1 -> coder 2):
    joy -> unease: 2
    hope -> joy: 1
    unease -> anger: 1
    unease -> fear: 1
    affection -> admiration: 1
    not-emotion -> unease: 1

Interview-level agreement, net valence (mean of +1/-1/0 over the participant's or 'we' affirmed spans);
n = interviews that both coders gave at least one span for that target
  measure                                  n     ICC  95% interval         r   mean c1 mean c2
  toward AI (named or in general)         20    0.97  [ 0.91, 1.00]    0.97     0.15   0.19
  same, relational spans removed          20    0.97  [ 0.91, 1.00]    0.97     0.13   0.17
  all targets                             20    0.98  [ 0.95, 0.99]    0.98    -0.09  -0.07
  non-AI subjects                         14    0.76  [ 0.13, 1.00]    0.77    -0.49  -0.33
```

Disagreement lists for reading: `codings/anthro/agree-01-disagreements.csv`, `codings/affect/agree-01-disagreements.csv`.
