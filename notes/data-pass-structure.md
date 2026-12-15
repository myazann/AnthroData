# Data pass: structure and numbers for "AI's nature and meaning"

First exploratory pass, quantitative and structural side. Written 2026-12-12 from the
release file and `data/thoughts.duckdb` only (read-only). Another agent did the close
reading, so I read transcripts only to check tag boundaries.

Markers used below:

- **[read]**: I checked the claim against a sample of answers (sample size given).
- **[numbers]**: the claim rests on counts alone.

Ad-hoc scripts sit in `/private/tmp/claude-501/s/015779848613/scratchpad/` (`overlap.py`,
`slices.py`, `lenctl.py`, `usectl.py`, `cooc.py`, `kw.py`, `lengths.py`). That folder can be
cleared, so each section names what the script computed.

Short names used throughout:

| Short name | Tag (explorer slug) | Interviews |
|---|---|---:|
| Q9-mind | `q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status` (the default topic) | 6,503 |
| Q9-religion | `q9-ai-s-nature-and-meaning--religion-and-faith` | 1,810 |
| Q1-mind … Q4-mind | `qN-society-and-ai--ai-minds-and-consciousness` | 1,002 / 14,733 / 1,967 / 2,238 |
| Q8-welfare | `q8-develop-ai-more-safely--care-for-ai-welfare` | 2,253 |
| lens | `@digital-minds` = union of Q9-mind, Q1–Q4-mind, Q8-welfare | 22,153 |

---

## 1. What the release contains

### Fields in the raw file [numbers]

The Parquet file has six columns: `id`, `country`, `language`, `turns` (idx, role, text),
`tags` (question, list, path, rank) and `content_warnings`. Nothing else is attached to an
interview. The release README confirms this field list.

Metadata the release does not carry:

- no interview date or time (only the study window, 29 Sep – 7 Oct 2026), so no time trends;
- no age, gender, occupation, education or any demographic;
- no plan tier (Free/Pro/Max), product (Claude.ai vs Claude Code), account age or usage level;
- no model or interviewer version;
- no participant identifier beyond the interview ID (all IDs start `r1-`; no structure found).

### Completeness of what exists [numbers]

| Field | Coverage |
|---|---|
| country | 187,091 of 187,098 (7 blank); 155 codes, small countries pooled into XD/XE/XG/XI/XZ |
| language | all 187,098; 82 languages |
| tags | Q1 99.5%, Q2 96.2%, Q3 98.8%, Q4 79.0%, Q5 71.4%, Q6 90.9%, Q7 72.3%, Q8 88.5%, Q9 76.6% of interviews have ≥1 tag (base: all interviews) |
| content warnings | 4,810 interviews (2.6% of all) carry ≥1 label; labels may be missing |
| question split (toolkit-derived) | all nine questions located in 175,636 (93.9%); Q9 located in 99.4% |

English is 93,372 interviews (49.9% of all). Then Spanish 23,744, Portuguese 12,765,
Japanese 11,787, French 11,561, German 7,024, Korean 6,308, Italian 5,276, Russian 3,345,
Chinese 2,426. Every other language has under 2,000.

Country is not the same as language. India has 11,992 interviews, 8,644 of them in English
and 390 in Hindi. The United States has 669 Spanish-language and 436 Chinese-language
interviews among its Q9-tagged ones.

### Derived tables [numbers]

The toolkit adds `segments` (one row per interview × question, the participant's answer),
`turns` with a question number, `tags` with depth and main flag, `taxonomy` with counts,
plus word and character counts and `n_anchors`. These come from the toolkit's splitter and
are not part of the release.

---

## 2. The taxonomy around AI minds

### Q9 "What they added" [numbers]

Q9 asks "Is there anything else about AI or its role in your life or society that you think
is important for us to understand?". Its taxonomy has 10 top-level categories and 26
subcategories, two levels deep. *AI's nature and meaning* is one of the smaller categories.

| Q9 tag | n | % of Q9-tagged (143,361) | main focus |
|---|---:|---:|---:|
| AI's nature and meaning (top level) | 8,083 | 5.6% | 4,234 |
| └ AI's mind and moral status | 6,503 | 4.5% | 3,425 (52.7%) |
| └ Religion and faith | 1,810 | 1.3% | 809 (44.7%) |

230 interviews carry both subtags. No interview carries the top-level tag alone.
For scale, the largest Q9 categories are Harms and safeguards (36.0%), Direction and
impact of AI (32.2%) and AI's place in society (29.5%), same base.

### Mind-related tags in other questions [numbers]

| Tag | n | % of that question's tagged interviews | main focus |
|---|---:|---:|---:|
| Q1 Society and AI › AI minds and consciousness | 1,002 | 0.5% | 49.6% |
| Q2 Society and AI › AI minds and consciousness | 14,733 | 8.2% | 56.2% |
| Q3 Society and AI › AI minds and consciousness | 1,967 | 1.1% | 32.7% |
| Q4 Society and AI › AI minds and consciousness | 2,238 | 1.5% | 42.7% |
| Q8 Develop AI more safely › Care for AI welfare | 2,253 | 1.4% | 55.1% |

Adjacent tags (not in the lens) that a project on AI minds may want:

| Tag | n |
|---|---:|
| Q4.2 Harm to thinking and wellbeing › Getting too attached to AI | 5,709 |
| Q9 AI products and behavior › How AI communicates | 8,110 |
| Q5 Personal and inner life › Religion and philosophy | 3,385 |
| Q8 Improve Claude's responses › Make Claude warmer | 3,313 |
| Q6 Science and technology › How AI is built and behaves | 4,421 |

**Structural gap.** Q5, Q6, Q6.2, Q7, Q7.2 and Q4.2 have no category for AI minds or
consciousness. Mind talk in those answers is invisible to tags. Section 8 sizes the gap.

Depth-3 tags exist only under Q4 *Wider effects* (8 tags, all rank "other").

---

## 3. How the mind tags overlap [numbers]

The six lens tags overlap weakly. Of the 22,153 lens interviews, 17,618 (79.5%) carry
exactly one of the six tags. The Q2 tag dominates the lens.

| Combination (interviews) | n | share of lens |
|---|---:|---:|
| Q2-mind only | 10,817 | 48.8% |
| Q9-mind only | 4,119 | 18.6% |
| Q9-mind + Q2-mind | 1,104 | 5.0% |
| Q4-mind only | 1,024 | 4.6% |
| Q8-welfare only | 849 | 3.8% |
| Q3-mind only | 639 | 2.9% |
| all other combinations | 3,601 | 16.3% |

Conditional shares (row = base: interviews with the row tag; cell = % that also carry the
column tag):

| row tag (n) | Q9-mind | Q2-mind | Q8-welfare | Q4.2 attached | Q9-religion |
|---|---:|---:|---:|---:|---:|
| Q9-mind (6,503) | – | 29.5 | 11.1 | 5.0 | 3.5 |
| Q2-mind (14,733) | 13.0 | – | 7.3 | 5.6 | 1.7 |
| Q8-welfare (2,253) | 32.1 | 47.6 | – | 5.4 | 2.1 |
| Q1-mind (1,002) | 32.0 | 72.8 | 26.8 | 7.3 | 1.5 |
| Q4-mind (2,238) | 18.9 | 44.0 | 12.2 | 30.8 | 1.5 |

Points from the overlap:

- Among interviews tagged in both Q2 and Q9 (138,517), 15.4% of those with a Q2 mind
  moment raise minds again in Q9. The rate is 3.5% for those without one.
- Q3-mind and Q4-mind lean on Q2. 56% of substantive Q3-mind answers (≥10 words) also
  carry Q2-mind, and 66% of short ones (<10 words) do. For Q4 the figures are 41% and 60%.
  This fits Anthropic's Q2→Q3/Q4 fallback. Q3/Q4 mind tags are not independent observations.
- Q4-mind travels with Q4.2 *Getting too attached to AI* (30.8%). Q4-mind is partly an
  attachment tag.
- Q9-religion is a separate cluster. Its strongest co-tags are Q7 *Culture and faith*
  (lift 4.1), Q5 *Religion and philosophy* (4.1), Q6 *Community ties and values* (3.9) and
  Q7.2 *Tradition* (3.4). Its link to Q2-mind is weak (lift 1.65). Base: Q9-tagged
  interviews; lift = rate with Q9-religion ÷ rate without.

---

## 4. What each tag contains (boundary checks)

**Q9-mind** [read, 12 random + 14 shortest + 28 by country/language]. Mostly fits. 10–11 of
12 random answers discussed AI minds or moral status at least in passing. The tag spans
affirming claims ("a being like us", AI deserves respect), denials ("0s and 1s",
"emotional attachment is limited to human beings"), future consciousness, AI rights,
over-attribution worries, and claims about AI intelligence or creativity. Some answers
address the interviewer directly ("even you here doing this interview"). The tag is a
topic tag, not a stance. The existing coded sample (section 9) puts fit at 84% central,
15% passing, 1% none (n=100). In a Japanese sample of 7, two answers were weak fits
(AI-human coexistence, the AI skills divide). Too few to call a looser boundary.

**Q2-mind** [read, 14 random + 9 main + 9 non-main]. Broader than its label. It covers
explicit conversations about AI consciousness, and also moments when the AI seemed like a
someone: it used the participant's name, felt "real", was named by the user, seemed to
understand them deeply, acted proactively, or became a partner or friend. AI-to-AI
communication also lands here. Main-focus answers lean towards companionship and
consciousness experiments. Non-main answers are often coding or learning moments with a
humanlike touch. A fair description: experiences of perceived mind, not views about minds.

**Q8-welfare** [read, 10]. Topic, not stance. About 4 of 10 asked for welfare or
precaution (an exit option for models, being "softer" with models). One was hostile
("stop pretending the models have feelings"), tagged welfare as main. About 3 were about
AI autonomy or the constitution. Two were weak fits.

**Q1/Q3/Q4-mind** [read, 7 each]. Q1: experiments probing AI understanding, AI-to-AI
protocols, research on AI consciousness, companionship. Q3: two of seven segments were
empty (Q2 fallback). Q4: AI psychosis in a relative, emotional over-reliance, "AI doesn't
think", an AI-girlfriend app, guilt that AI might have feelings.

**Q9-religion** [read, 10]. Faith and God references, AI and spirituality, Christian
views of AI consciousness, "AI should have faith". Two of 10 were weak fits.

---

## 5. Slice sizes and answer length

### By language [numbers]

| Language | Q9-mind | of which main | Q9-mind with all 9 questions located | Q2-mind | Q8-welfare | median Q9-mind answer, chars |
|---|---:|---:|---:|---:|---:|---:|
| English | 3,614 | 1,997 | 3,445 | 8,118 | 1,334 | 367 |
| Spanish | 611 | 282 | 573 | 1,221 | 171 | 317 |
| Japanese | 579 | 306 | 549 | 1,285 | 220 | 129 |
| French | 328 | 162 | 306 | 878 | 122 | 383 |
| Korean | 264 | 126 | 226 | 391 | 51 | 187 |
| German | 256 | 119 | 230 | 685 | 88 | 422 |
| Portuguese | 186 | 94 | 173 | 541 | 56 | 317 |
| Italian | 158 | 77 | 146 | 438 | 37 | 312 |
| Russian | 137 | 65 | 132 | 294 | 50 | 317 |
| Chinese | 131 | 81 | 116 | 282 | 61 | 105 |
| Indonesian | 43 | 23 | 37 | 69 | 12 | 202 |
| every other language | ≤24 each | | | ≤89 each | ≤9 each | |

Japanese and Chinese character counts are not comparable with alphabetic ones. Use them
within a language only.

### By country (Q9-mind interviews) [numbers]

United States 1,692; Japan 645; Germany 344; France 285; South Korea 254; India 225;
United Kingdom 211; Brazil 201; Canada 196; Italy 186; Mexico 174; Australia 122;
Argentina 115; Spain 107. Every other country has under 100 (Netherlands 96, Colombia 91).

For Q2-mind, 25 countries pass 100 (US 3,707; Japan 1,397; Germany 902 …).
For Q8-welfare, only the US (720), Japan (246), Germany (123), France (103) pass 100.

### Answer length [numbers]

| Segment set | median words | median chars | % segments empty |
|---|---:|---:|---:|
| Q9-mind answers | 54 | 311 | 0.5 |
| all Q9-tagged answers | 36 | 206 | 0.5 |
| Q2-mind answers | 93 | 531 | 0.8 |
| all Q2-tagged answers | 67 | 375 | 0.6 |
| Q8-welfare answers | 65 | 386 | 0.1 |
| Q3-mind answers | 73 | 421 | 5.3 |

Topic interviews are long overall. Median participant words per whole interview: 530 for
Q9-mind interviews, 502 for other lens interviews, 379 for Q9-tagged interviews outside
the lens, 262 for interviews with no Q9 tag. The median number of participant turns is 16
in all four groups. Topic participants write longer turns; they do not take more turns.

The figure "12.3% of Q9-mind answers under 10 words" is a word-count artefact. In six
European languages only 85 of 5,145 Q9-mind answers (1.7%) are under 10 words. Most
"short" answers are Japanese, Chinese or Thai text, which whitespace counting reads as one
word. [read, 14]

---

## 6. Co-occurrence across questions

Method (`cooc.py`). Base: interviews with ≥1 Q9 tag (143,361). Topic: Q9-mind (6,503).
Rest: the other 136,858. Lift = % of topic interviews with the tag ÷ % of the rest. To check
whether lift only reflects longer interviews (longer interviews get more tags), I also
computed a Mantel-Haenszel odds ratio stratified by deciles of whole-interview length,
deciles computed within each language (OR_MH below). OR_MH averages over the ten length
strata. It does not adjust for country, language mix or use case. Tags with n<30 left out.

### Travels with Q9-mind [numbers]

| Question | Tag | n | % topic | % rest | lift | OR_MH |
|---|---|---:|---:|---:|---:|---:|
| Q8 | Care for AI welfare | 723 | 11.1 | 0.9 | 12.2 | 10.7 |
| Q1 | AI minds and consciousness | 321 | 4.9 | 0.4 | 11.7 | 9.3 |
| Q2 | AI minds and consciousness | 1,917 | 29.5 | 7.7 | 3.8 | 4.3 |
| Q6 | How AI is built and behaves | 471 | 7.2 | 2.3 | 3.2 | 3.1 |
| Q8 | Change the overall approach | 436 | 6.7 | 2.4 | 2.8 | 2.3 |
| Q4.2 | Harsh or hurtful replies | 138 | 2.1 | 0.8 | 2.7 | 2.3 |
| Q4 | Storytelling and roleplay | 84 | 1.3 | 0.5 | 2.7 | 2.3 |
| Q1 | Emotions and mental health | 275 | 4.2 | 1.8 | 2.3 | 2.1 |
| Q8 | Make Claude warmer | 275 | 4.2 | 1.8 | 2.3 | 2.1 |
| Q4.2 | Overcautious refusals | 274 | 4.2 | 2.0 | 2.1 | 1.9 |
| Q3 | Emotions and mental health | 856 | 13.2 | 6.3 | 2.1 | 2.0 |
| Q1/Q3 | Fiction and creative writing | 234 / 203 | 3.6 / 3.1 | 1.8 / 1.5 | 2.0 | 1.9 |
| Q8 | Reduce censorship | 385 | 5.9 | 3.1 | 1.9 | 1.7 |
| Q6.2 | Less concentrated power | 351 | 5.4 | 2.9 | 1.9 | 1.6 |
| Q5 | Creative writing | 478 | 7.4 | 4.4 | 1.7 | 1.4 |
| Q4.2 | Getting too attached to AI | 328 | 5.0 | 3.2 | 1.6 | 1.4 |
| Q7.2 | Personal freedom | 421 | 6.5 | 4.2 | 1.6 | 1.4 |
| Q8 | Refuse military use | 322 | 5.0 | 3.4 | 1.5 | 1.3 |

### Under-represented with Q9-mind [numbers]

| Question | Tag | % topic | % rest | lift | OR_MH |
|---|---|---:|---:|---:|---:|
| Q8 | Teach practical AI skills | 1.2 | 2.4 | 0.51 | 0.49 |
| Q2 | Office documents | 6.4 | 12.3 | 0.52 | 0.52 |
| Q2 | Running a small business | 5.7 | 10.6 | 0.54 | 0.50 |
| Q8 | Lower prices | 6.4 | 10.1 | 0.63 | 0.63 |
| Q6.2 | Faster, cheaper service | 6.8 | 9.8 | 0.69 | 0.64 |
| Q8 | Raise usage limits | 4.6 | 6.5 | 0.71 | 0.70 |
| Q7.2 | Meaningful work | 6.4 | 7.8 | 0.82 | 0.78 |
| Q7.2 | Human connection | 15.9 | 17.9 | 0.88 | 0.76 |

Q1 *Software development* is flat (33.0% vs 34.0%). Coders are neither over- nor
under-represented among Q9-mind interviews.

### What the co-occurrence shows

The profile is consistent across three mind tags. Q2-mind and Q8-welfare show the same
over-represented tags: emotions and mental health, storytelling and roleplay, fiction,
harsh replies, overcautious refusals, reduce censorship, make Claude warmer, change the
overall approach. They show the same under-represented tags: office documents, small
business, lower prices, teaching AI skills. The lifts survive length stratification with
modest shrinkage (OR_MH 7–23% below the raw OR for the tags in the first table). Q8-welfare shows the profile most
strongly; for example, Q4.2 *Harsh or hurtful replies* lift 5.5, Q4.2 *Overcautious
refusals* 3.9, Q3 *Storytelling and roleplay* 3.3. [numbers]

One reading: mind talk concentrates among people who use AI relationally, creatively or
emotionally. It is thinner among people who use it for office work and admin. The
co-occurrence of *Reduce censorship* and *Overcautious refusals* with mind and welfare
tags is a second pattern worth reading for. Both readings need a sample read on both sides
before they count as findings. A further caveat: Anthropic's tagger read the whole
interview for each question, so some co-occurrence may come from the tagger.

---

## 7. Variation by country and language

### Raw rates [numbers]

Base for Q9-mind: Q9-tagged interviews (overall 4.54%). Wilson 95% intervals.

| Country | base | Q9-mind % | 95% CI |
|---|---:|---:|---|
| Ukraine | 826 | 7.3 | 5.7–9.2 |
| United States | 25,969 | 6.5 | 6.2–6.8 |
| Australia | 1,913 | 6.4 | 5.4–7.6 |
| Japan | 10,660 | 6.1 | 5.6–6.5 |
| Canada | 3,314 | 5.9 | 5.2–6.8 |
| United Kingdom | 3,958 | 5.3 | 4.7–6.1 |
| Germany | 6,660 | 5.2 | 4.7–5.7 |
| France | 5,916 | 4.8 | 4.3–5.4 |
| South Korea | 5,334 | 4.8 | 4.2–5.4 |
| Mexico | 4,343 | 4.0 | 3.5–4.6 |
| Spain | 3,156 | 3.4 | 2.8–4.1 |
| India | 9,059 | 2.5 | 2.2–2.8 |
| Brazil | 8,338 | 2.4 | 2.1–2.8 |
| Pakistan | 1,601 | 1.5 | 1.0–2.2 |
| Nigeria | 2,086 | 1.3 | 0.9–1.9 |

By region: North America 6.5%, East Asia & Pacific 5.3%, Europe & Central Asia 4.8%,
Latin America 3.2%, South Asia 2.3%, Middle East & North Africa 2.3%, Sub-Saharan Africa
2.0%. The same ordering holds for Q2-mind (US 11.9%, Japan 11.1% vs Brazil 4.5%, Nigeria
3.4%; base Q2-tagged) and for Q8-welfare (US 2.5% vs India 0.4%, Nigeria 0.07%; base
Q8-tagged). By language, Chinese (7.2%), Japanese (5.9%) and Russian (5.4%) run high;
Portuguese (2.2%), Arabic (2.0%) and Turkish (2.0%) run low.

### Checks on the country gradient

1. **Answer length** [numbers]. Q9-mind rate climbs from 1.7% in the shortest decile of
   Q9 answers to 9.7% in the longest (deciles within language; base Q9-tagged). It also
   climbs with the number of Q9 categories assigned (2.0% with one, 8.4% with three).
   Countries differ in answer length. I computed each country's expected rate from its mix
   of length decile × number of Q9 categories × Q1 main use category, then took
   observed ÷ expected (O/E). O/E averages over those strata and does not adjust for plan,
   tenure or anything unobserved. O/E: US 1.27, Japan 1.36, Australia 1.27, Canada 1.18,
   UK 1.08, Germany 1.11, France 1.03; India 0.60, Brazil 0.55, Nigeria 0.38,
   Pakistan 0.38. The gradient survives. Restricting to Q1 *Software and automation*
   users gives US 6.2% vs India 2.5%.
2. **Tagger language** [numbers]. Within English-language interviews only: US 6.7%,
   Canada 6.2%, Australia 6.2%, UK 5.5% vs India 2.5%, Pakistan 1.6%, Kenya 1.5%,
   Nigeria 1.4% (base Q9-tagged English interviews; O/E 1.32 vs 0.59 / 0.39 / 0.39 / 0.36).
   The gradient is not a translation or tagger-language effect.
3. **A tagger-independent measure** [numbers]. Share of English-language interviews where
   the participant used consciousness vocabulary anywhere (conscious(ness), sentient,
   self-aware, moral status, AI welfare, "has feelings" etc.): US 10.0%, Canada 10.4%,
   UK 9.4%, Australia 9.3% vs India 4.2%, Nigeria 2.5%, Pakistan 3.0%, UAE 2.7%,
   Egypt 3.3%. Base: English-language interviews per country. This measure is not
   length-adjusted. Median interview length is 3,108 chars (US) vs 1,539 (Nigeria). It
   finds English wording only.
4. **Reading both sides** [read, 7 tagged answers from India/Nigeria/Pakistan, 7 from US].
   The tag fits comparably on both sides. Both samples include affirmations and denials.
   The South Asian sample leaned towards "human emotion is irreplaceable" and "AI is just
   a program". That is a possible stance difference for the coding work to test.
5. **Who answers Q9 at all** [numbers]. The share of interviews with any Q9 tag varies:
   Korea 85.4%, Japan 82.7%, US 81.1% vs Brazil 67.2%, Nigeria 61.7%. On an all-interviews
   base the gaps widen.

Conclusion [numbers + light reading]: the country gradient is large and survives the
checks available. The data cannot say why. Candidates the data cannot separate: culture,
user type (plan, tenure, Claude Code vs Claude.ai), age, English fluency, and how heavily
people use AI conversationally.

### Language within country [numbers]

Within several non-English countries, English-language interviews carry the topic more
often than local-language ones (O/E as above; base Q9-tagged):

| Country | English: base, O/E | Local language: base, O/E |
|---|---|---|
| Brazil | 522, 1.04 | Portuguese 7,725, 0.49 |
| Portugal | 288, 1.38 | Portuguese 329, 0.61 |
| Türkiye | 629, 1.17 | Turkish 657, 0.48 |
| Canada | 2,763, 1.26 | French 355, 0.68 |
| Mexico | 560, 1.25 | Spanish 3,766, 0.83 |
| Italy | 520, 1.27 | Italian 3,811, 0.86 |
| United States | 24,347, 1.32 | Spanish 669, 0.55 |
| France | 619, 0.99 | French 5,112, 1.01 |
| South Korea | 156, 0.82 | Korean 5,129, 1.07 |

The pattern is not uniform (France, Korea and Germany show no English advantage). Two
explanations fit: people who choose English in a non-English country are a different user
group, or the tagger catches mind talk more readily in English for Portuguese, Spanish and
Turkish. Reading Portuguese and Turkish answers against the tag would separate the two.
Not done here.

### Keyword vs tag agreement [numbers + read]

Among English Q9 answers, 74.0% of answers using consciousness vocabulary carry Q9-mind.
Only 30.4% of Q9-mind answers use that vocabulary. A keyword approach would miss about 70%
of the tagged set. In 8 English keyword hits without the tag [read], 3 used other senses
("environmentally conscious"), and 2–3 were brief mentions inside answers about other
things. In other languages the comparable keywords are polysemous (Spanish *conciencia*
also means conscience or awareness; Japanese 意識 also means attention; Russian чувств- covers
any feeling). Their agreement rates (27–60%) mostly measure the polysemy, so they cannot
test the tagger across languages.

---

## 8. Artefact checks and structural surprises

- **The lens is mostly Q2.** Q2-mind supplies 14,733 of the lens's 22,153 interviews. 48.8%
  of the lens is Q2-mind alone. A Q2-mind tag records a moment that felt minded (section 4).
  Results reported on `@digital-minds` are mostly results about those moments. [numbers + read]
- **Mind talk outside the tags.** In English, 5,567 interviews use consciousness vocabulary
  after excluding common non-mind senses ("conscious decision", "health-conscious"). 2,213
  of them (39.8%) fall outside the lens. Those cluster in Q5 (512 interviews), Q7 (441),
  Q8 (408) and Q9 (256). In 9 sampled passages from Q5/Q7/Q8 [read], about 6 were real mind
  claims. They often served as grounds for another view ("AI is not currently conscious, so
  its creative works are mimicry"; "until AI becomes self-aware it should stay a tool").
  Denials used as premises live mostly outside the lens.
- **The interviewer follows the participant.** The interviewer used consciousness
  vocabulary in 2,421 English interviews. In 2,007 the participant used it first. The
  interviewer was first in 43. In 6 sampled cases [read] the "interviewer first" cases were
  echoes of misspellings or other senses. Mind talk in this data is participant-initiated.
- **Direct questions to the interviewer are rare.** A pattern for "do you feel / are you
  conscious / how do you feel" found 87 participant turns in 83 interviews (English
  pattern, any question). The interviewer is itself an AI, and the coded sample flags 8 of
  100 Q9-mind answers as addressing the AI.
- **Content warnings double.** 5.6% of Q9-mind interviews carry a content warning vs 2.8%
  of Q9-tagged interviews (base for each: that group's interviews). Every label is about
  twice as common: suicide or self-harm 1.83% vs 0.93%, violence or abuse 1.89% vs 0.85%,
  mental health crises 0.62% vs 0.23%. Not length-adjusted. [numbers]
- **Q3/Q4 fallback.** 5.3% of Q3-mind segments are empty (2.6% for all Q3-tagged). See
  section 3 for the Q2 overlap. [numbers + read]
- **Splitting.** 6.8% of Q9-mind interviews have n_anchors < 9 (6.2% of Q9-tagged). The
  split does not bias the topic much. 33 Q9-mind interviews have no located Q9 answer. [numbers]
- **AI-drafted answers.** Markdown bold, headers or bullets appear in 0.6% of Q9-mind
  answers and 0.3% of other Q9 answers. One Spanish answer in my sample (r1-gn48xpwt)
  announced it was "generating the clean version" and pasted a formatted essay. Answers
  over 3,000 chars: 1.0% of Q9-mind vs 0.2% of other Q9 answers. [numbers + read]
- **No duplicate answers.** All 83,785 Q9 answers of 30+ words are distinct. [numbers]

---

## 9. Existing codebook and codings

State on 2026-12-12 (read only):

- `codebooks/ai-minds.toml` v0.1, rendered to `codebooks/ai-minds.md`. Fourteen
  dimensions: relevance, experience, cognition, future, desirability, moral, capacities,
  treatment, human_side, frame, grounds, ask, flags, confidence. The unit is the Q9 answer
  of Q9-mind interviews only. Drafted from a development sample of 56 answers.
- `codings/ai-minds/sample-01.jsonl`: 100 Q9-mind answers (65 English, 35 in 11 other
  languages), simple random from the 6,470 located answers minus 63 excluded IDs. One coder
  (Claude), one pass, no agreement check. `./tai codes check` passes (100 records valid
  against v0.1).
- Headline codes from sample 01 (base: 99 relevant answers): experience attributed to
  current AI: affirms 6%, open 18%, denies 13%, not-stated 63%. Moral status: strong 14%,
  precautionary 6%, conditional 5%, indirect 7%, denies 1%, not-stated 67%. Relevance
  (base 100): central 84%, passing 15%, none 1%.
- Eight open issues are listed in the codebook, including: add `open` to MORAL, add
  `prudential` and `relational` grounds, split `strong`, add an `ai-drafted` flag, report
  shares among position-takers, and test a second coder before scaling.
- What the coding does not cover: Q2-mind (the largest slice), Q8-welfare, Q1/Q3/Q4-mind,
  Q9-religion, and mind claims in Q5–Q8 answers.
- Precision: at n=100 a 6% share has a 95% interval of roughly 3–13%. To compare stance
  shares between two groups at about ±5 points needs roughly 300–400 coded answers per group.

I read 54 Q9-mind answers for this pass. None is in sample 01 or `dev-ids.txt`. They should
join the exclusion list before the next draw (appendix).

---

## 10. Limits for a public project

- **No population claim.** Participants are Claude users with accounts at least two weeks
  old who chose to publish. Nothing generalizes to the public or to AI users at large.
  Anthropic reports that tag shares in this public subset sit within 2 points of the full
  490,074 for 97% of tags. That compares the subset with the full study, not with any
  population.
- **No who.** No demographics, plan, product or tenure. Country and language are the only
  grouping variables. Any explanation of the country gradient is speculation unless
  participants volunteer it. Combining volunteered details is off-limits under the download
  condition.
- **No when.** No timestamps inside a 9-day window.
- **Tags are topics, chosen by a model.** A tag says an answer was about AI minds. It does
  not say what the participant believes. Stance needs coding. The welfare tag includes
  people opposed to welfare.
- **Uneven coverage.** Q5–Q7 have no mind category. The Q2 tag mixes experience with
  belief. Q3/Q4 tags partly copy Q2.
- **Language.** About half the text is untranslated. Keyword work is English-only in
  practice. Word counts fail for CJK and Thai.
- **Small slices.** Q9-mind has 14 countries and 10 languages with ≥100 interviews.
  Q8-welfare has 4 countries with ≥100. Main-focus restriction halves every slice.
- **Single interviewer.** Everyone spoke with an AI interviewer. Talking about AI minds to
  an AI may shape what people say. The data has no human-interviewer comparison.

---

## 11. Analyses this data can support

| # | Analysis | Slice behind it | Main caveat |
|---|---|---|---|
| 1 | Prevalence of mind and moral-status talk, per question, with both denominators | Q9-mind 6,503; lens 22,153; Q2-mind 14,733 | Tags are model-assigned topics; report the Q2 share of the lens separately |
| 2 | Stance distribution within Q9-mind (experience, moral status, frame, asks) with the existing codebook | 6,470 located answers; 100 coded so far | Needs a second coder, v0.2 fixes, and ~400 answers for stable shares |
| 3 | Typology of "perceived mind" moments in Q2 (companionship, naming, feeling understood, consciousness experiments, AI-to-AI) | 14,733; 8,273 main | Needs its own codebook; tag is broad |
| 4 | Link from experience to view: does a Q2 mind moment predict Q9 mind talk and its direction? | 12,435 Q2-mind interviews with Q9 tags; 1,917 carry both | Same-interview tagging may inflate the link; stance requires coding both answers |
| 5 | Use-profile of people who talk about AI minds (relational/creative/emotional over-represented; admin and office work under-represented) | Q9-mind 6,503 vs 136,858 Q9-tagged others | Length-stratified ORs shrink 7–23%; read both sides before claiming |
| 6 | Mind talk and attitudes to AI restrictions (Reduce censorship, Overcautious refusals, Harsh replies) | Q9-mind: 138–385 interviews per tag; Q2-mind: 303–862 | Small cells; needs reading of what "censorship" means in these answers |
| 7 | AI-welfare asks of Anthropic: content and pro/anti split | 2,253 (1,241 main) | Tag holds opponents; English 1,334, other languages thin |
| 8 | Country gradient (US/Japan/Anglophone high; South Asia, West Africa, Brazil low) | 14 countries ≥100 Q9-mind; 25 countries ≥100 Q2-mind | Cause unidentifiable; length and use-case controls done, plan and age not possible |
| 9 | English vs local language within countries (Brazil, Portugal, Türkiye, Canada, Mexico, US Spanish) | English groups 288–2,763 Q9-tagged; local groups 329–7,725 | Selection vs tagger effect unresolved; needs reading in Portuguese/Turkish |
| 10 | Mind claims used as premises in other answers (creative work, decisions, staying a tool) | ~2,200 English interviews outside the lens with vocabulary | Keyword-found, English only, roughly 1 in 3 hits off-topic |
| 11 | Religion and faith as a separate frame on AI's nature | 1,810 (809 main) | Small; 2 of 10 sampled were weak fits; ties to values tags, not to mind tags |
| 12 | Attachment and harm: Q4-mind × Q4.2 Getting too attached | 689 interviews with both | Q4 fallback from Q2; content warnings frequent |

Analyses the data cannot support: change over time; age, gender or occupation
differences; plan or product effects; population prevalence; causal claims about why
countries differ.

---

## Appendix A. Q9-mind answers read in this pass

Exclude these from future `ai-minds` coding samples. None overlaps sample 01 or
`dev-ids.txt`.

```
r1-02zg52ky r1-05ftb4x8 r1-0fccnmc9 r1-0kbpr0ba r1-0y0xbtrl r1-191jhdve r1-2kgnoakx
r1-3t8a4tdu r1-4ynnj0ex r1-5n8w37ov r1-5setarn0 r1-6u7kpezs r1-7egl9js7 r1-7f6lh9gn
r1-7hovh6ff r1-ai4tnx0v r1-az3g8b6g r1-bwuyl650 r1-bzvc3f3m r1-c6uvx6nw r1-f9gfav7q
r1-fc2tt09t r1-gn48xpwt r1-h45kplku r1-hcgk0yl0 r1-ih4jslwz r1-iq3kzjh7 r1-ix7ws9zy
r1-j2zl2g39 r1-jiyvtym1 r1-ju2asb8u r1-jx1yb1sh r1-l8zhezsw r1-ltjl05eq r1-mfls967s
r1-mgqqewem r1-napl5gdw r1-onj0yq75 r1-pe4ygaft r1-pyi44u5l r1-qoxuib6v r1-rrpc4yfq
r1-rtytd62z r1-s2ty8b77 r1-tqx7u1qk r1-u88kt1vw r1-vgp16bnx r1-x0j6jpf7 r1-x325tldt
r1-xfreqpqs r1-y81sex9o r1-ycn6c0rp r1-yxx27ekf r1-zqddbqo9
```

Other answers read (Q2-mind, Q8-welfare, Q1/Q3/Q4-mind, Q9-religion, keyword checks) are
outside the coding frame and need no exclusion.

## Appendix B. Commands to reproduce the main numbers

```
./tai topic                                  # Q9-mind sizes and both denominators
./tai topic @digital-minds                   # lens composition
./tai topics -q q9                           # Q9 tree
./tai cooccur --sort n -q q8                 # Q8 tags with Q9-mind (base: all other interviews)
./tai compare --by country                   # rates per country (base: Q9-tagged)
./tai search '\b(conscious(ness)?|sentien(t|ce)|self-aware(ness)?|qualia|moral (status|patient)|ai (welfare|rights)|model welfare|subjective experience)\b' -n 0
./tai codes check codings/ai-minds/sample-01.jsonl --frame codings/ai-minds/sample-01-frame.jsonl
```

`./tai cooccur` compares topic interviews with all other interviews, including those
without Q9 tags. Section 6 uses Q9-tagged interviews as the base and adds length
stratification, so its lifts differ slightly from the toolkit's.
