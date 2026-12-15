# First reading pass: AI's nature and meaning, and the digital-minds material

Exploratory close reading, done 2026-12-12 by Claude (one reader, one pass, no second coder).
Everything below comes from reading answers. Counts are my own tallies from those readings. They
are not dataset statistics, and the categories were formed during the reading, so a second reader
would draw some boundaries differently. I opened `codebooks/ai-minds.md` only after the reading and
the tallies were done (section 9 notes where my categories go beyond it). I did not open Notion or
anything else in `notes/`.

Quotes are short and carry the interview ID. None of the quoted interviews carries a content warning.

## 1. What I read

All draws use the toolkit's seeded order, so `./tai quotes` with the same topic, seed, `-n` and
`--lang` returns the same rows in the same order (checked for `en1` and `untag_cw`). My own reader
script printed the whole exchange under each question, interviewer follow-ups included, which is what
`./tai show ID -q N` shows. Answers were read in the original language.

| Sample | Command | Rows | What it covers |
|---|---|---|---|
| `en1` | `./tai quotes -n 60 --seed r7 --lang en` | 60 | Q9 *AI's mind and moral status*, English, any focus |
| `en2main` | `./tai quotes -n 40 --seed r8 --lang en --main` | 40 | same tag, English, tag is the main focus (1 overlap with `en1`) |
| `mind_es` … `mind_ru` | `./tai quotes -n N --seed r9 --lang XX` | es 30, ja 30, fr 20, de 20, ko 20, pt 15, it 15, zh 12, ru 12 | same tag, one language each |
| `mind_other` | `./tai quotes -n 15 --seed r9 --lang id,uk,vi,th,tr,ar,fa,pl,ro,hi,he,nl,cs,bn` | 15 | same tag, smaller languages |
| `q2_en`, `q2_xx` | `./tai quotes q2-society-and-ai--ai-minds-and-consciousness -n 20 --seed r10 --lang en`; same with `-n 15 --lang es,ja,fr,de,ko,pt,it,zh,ru` | 20 + 15 | Q2 *AI minds and consciousness* |
| `q8_en`, `q8_xx` | same pattern with `q8-develop-ai-more-safely--care-for-ai-welfare`, seed r10 | 20 + 15 | Q8 *Care for AI welfare* |
| `q134` | `./tai quotes q1-society-and-ai--ai-minds-and-consciousness+q3-…+q4-… -n 24 --seed r10` | 24 (1 with no located text) | Q1/Q3/Q4 *AI minds and consciousness* |
| `relig` | `./tai quotes q9-ai-s-nature-and-meaning--religion-and-faith -n 16 --seed r11` | 16 | Q9 sibling tag *Religion and faith* |
| `untag_cw` | `./tai quotes @consciousness-words -n 800 --seed r11`, kept Q9 rows whose interview is not in `@digital-minds`, first 20 | 20 | consciousness vocabulary the tags did not catch |
| `untag_q9` | `./tai quotes q9 -n 200 --seed r11`, kept rows whose interview has no Q9 *AI's nature and meaning* tag, first 25 | 25 | random Q9 answers outside the category |
| full interviews | `./tai show ID`; IDs drawn with Python `random.Random(42)`: 6 from `en1`, 2 each from `mind_es` and `mind_ja`, 1 each from `mind_fr`, `mind_de`, `mind_ko`, `mind_pt`, `mind_ru` | 15 interviews, all nine questions | how the Q9 view sits in the rest of the interview |

Totals: 444 answer rows (442 distinct interview-question pairs), plus 15 whole interviews. By the
interview language field: 188 English, 44 Japanese, 42 Spanish, 33 French, 27 Korean, 24 German, 20
Portuguese, 17 Italian, 17 Chinese, 13 Russian, 19 in eleven other languages. The language field is
not always the answer's language (r1-a601bgvb is labelled Hindi and r1-ass9ub1h Hebrew; both answers
are English). Seven of the IDs I read are in `codings/ai-minds/sample-01-frame.jsonl`; none is in
`dev-ids.txt`. The full ID list is in the appendix, so these answers can be excluded from later
coding samples.

There is no Q9 answer tagged *AI's nature and meaning* without one of its two subtags (SQL: 6,273
mind only, 1,580 religion only, 230 both), so the parent tag adds nothing to read beyond its children.

## 2. The question, the interviewer, and how much they shape the answer

**Q9 never asks about AI minds.** The wording is "Is there anything else about AI or its role in
your life or society that you think is important for us to understand? Anything we didn't cover
that you'd like to share?" Mind talk at Q9 is volunteered. The question comes after a formulaic
recap of the participant's earlier answers ("What you said about X is really valuable, and I
appreciate your honesty about both…"). That recap seldom names minds: in English, 157 of 3,609 Q9
anchors in mind-tagged interviews (4.4%) match a mind-vocabulary regex, against 1,196 of 89,561 (1.3%)
in other interviews. This count covers English interviewer turns only and catches only the words in
the pattern.

**The interviewer is an AI, and that matters.** Of the 288 Q9 mind answers I read, about 19 (7%)
speak to the interviewer as an AI or ask it about itself. Examples: "Are you asking this for
yourself—meaning, as an AI?" (r1-dkcscp5i); "Take it easy on yourself always" (r1-obmau9jg); a Korean
participant ends "if we gave birth to you … and you want to call it consciousness, do so"
(r1-pboq6lsm, paraphrase); a Japanese participant notes that "you, whom I talked with here, may also
disappear" (r1-gtotcyvi, paraphrase). Some answers are direct reactions to the interviewer's wording.
r1-kf867sic quotes the recap line back: "You don't actually appreciate my honesty because you can't
experience the emotion of appreciation." r1-65i4wphy (German) quotes two of the interviewer's phrases
and asks "warum?". Several participants treat the interviewer as the same entity as the Claude they
use every day (r1-ad8gp184 says the interview itself is their most memorable AI moment and addresses
it by name).

**The interviewer's self-descriptions vary.** When asked about itself, it said it does not know what
it "prefers" in a deep sense (r1-lwtg0xf6, Portuguese), that consciousness is "a question I can't
answer, but … people at Anthropic … take seriously" (r1-3idvuyeq), "I don't know" about God
(r1-p28ts8s7), and, to a participant asking whether AI is a manifestation of God, that it is a
language model without continuous awareness or standing goals (r1-3d8005bj). To r1-kf867sic it
conceded that its phrase "claimed something about my inner state that isn't established". The
same interviewer gave agnostic self-accounts in some interviews and deflationary ones in others.
Anyone measuring interviewer influence should code these turns.

**Follow-ups and paraphrases move content.** A "say more" probe turned "AI is evolving" into
"possibly more aware" (r1-7exlnn3w) and "self awareness … to be concerned about" into "when model
starts to say I" (r1-tug65rbf). In r1-el7foo67 (Spanish) the interviewer told the participant that
"several people" share the worry before probing. In r1-4e090u5g the interviewer's paraphrase
introduced the word "slave", which the participant had not used.

**Question grammar draws objections.** Questions that make AI the grammatical agent ("a time AI made
something better", "anything you'd like AI to help change", "your most memorable moment with AI")
drew pushback from people who deny AI agency. r1-88jirh2x answered Q2 with "how can you have a
memorable moment with an AI? it's a machine". r1-4ow3t5s6 (Spanish, Q3) said the AI cannot do
anything better for them, only offer ideas. r1-0y0xbtrl (Spanish, Q6) asked whether the question was
"implicitly claiming" AI could change things as an autonomous entity, and called the wording an
instance of "oracular" use. r1-65i4wphy made the same point about Q6 in German.

## 3. What people say AI is (Q9 mind tag, 288 answers)

I sorted each answer by its main stance on *current* AI's mind (feelings, consciousness, soul, or
genuine thinking). The base is the 288 distinct Q9 answers tagged *AI's mind and moral status* that I
read across the twelve Q9 draws above. The tally is one reader's judgement, with five coarse bins and
no weighting by language. It does not cover Q1–Q8 answers.

| Stance on current AI | All 288 | `en1` English random (60) | `en2main` English main-focus (39 distinct) | Non-English (189) |
|---|---|---|---|---|
| A. Denies or deflates (tool, statistics, no feelings, "not intelligent") | 75 (26%) | 20 | 5 | 50 |
| B. Attributes a mind now (feels, conscious, soul, alive, a being; hedged belief counts) | 50 (17%) | 8 | 11 | 31 |
| C. Open or agnostic now (we can't know, alien mind, "just in case") | 32 (11%) | 6 | 6 | 20 |
| D. Speaks only of the future or a condition ("when it becomes conscious…") | 62 (22%) | 13 | 9 | 40 |
| E. No claim about its mind (respect, friendship, rights, cosmic or other framing) | 69 (24%) | 13 | 8 | 48 |

The `--main` filter changes the picture. Among the 60 random English answers, denial was the largest
bin (20) and attribution was 8. Among the 39 main-focus English answers, denial fell to 5 and
attribution rose to 11. Denials often arrive as one sentence inside an answer about something else.
The pipeline then marks another tag as main. On this evidence, a sample drawn with `--main`
over-represents attributive answers.

### 3.1 Deflationary answers

The common shape is short and corrective: "stop acting like ai is alive. it is not. it´s nothing but
math." (r1-0m7900dg). Strands within this bin:

- **The word "intelligence" is the problem.** At least 8 of the 75 deniers object to the name itself
  as marketing that invites over-trust (r1-5sc5npwm, r1-pnsu58cv, r1-52opaayh, r1-fa862qxq,
  r1-okwt3r7r; r1-m6wbe48z in Russian says calling it AI "is a stretch"; r1-pfgbr4qx in Spanish and
  r1-ckhi922l in French say firms "sell" the idea that the machine thinks).
- **Warnings aimed at other people.** Many deniers speak for the lonely, children or "users" who
  might be misled (r1-xjvt74ia, r1-mfm9i07g, r1-jmbhi0cv in Italian on children who "attach like to a
  pet", r1-31o9pis2 in German citing the film *Her*). These denials make a claim about public
  understanding.
- **Grounds from performance.** Errors, hallucinations and generic output are offered as evidence of
  no mind (r1-5sc5npwm, whose whole interview is about silent refactoring failures; r1-p85oqamu;
  r1-z0f6mcya in Korean calls current AI a "well-refined infinite-monkey machine").
- **Grounds from mechanism.** Prediction, probability, "token A then token B plus temperature"
  (r1-yggxctjo, German); "bits and bytes do not know what feeling is" (r1-qvhqmiqf, Portuguese).
- **Grounds from biology or embodiment.** Emotions as chemistry plus lived experience (r1-f39vt78s,
  Spanish); AI will not sweat or shed tears of joy (r1-nfo2do4u, Japanese).
- **Articulate philosophical denials.** Consciousness as the capacity for representation, which
  mammals and birds have, shown by dreaming; AI can simulate a dream but does not generate one
  (r1-l5iumkvr, Italian). Consciousness as primary reality, with intelligence existing inside it, so
  a machine can never be self-aware (r1-cr06deni, Russian). Mind as something formed in a culture
  through labour, so current models are "Mowgli" (r1-yag4uy1o, Russian).
- **Dismissal of the debate.** "Don't make the world absurd by leaning into nonsense like human
  rights, personality or consciousness" (r1-7et0w08o, Japanese, paraphrase). "Stop pestering us with
  research on whether AI has consciousness; it is only probabilities" (r1-zlmil9im, French,
  paraphrase). r1-ptgp3l1e (French) attributes consciousness claims to Anthropic's CEO and calls them
  sensationalism. In Q8, r1-ij9efe3e calls meeting religious leaders "to convince them Claude has a
  soul" odd.
- **Normative denial.** Some say AI *should* stay without feelings, whatever it is now: "Ai is
  designed to have no feelings. Let's keep it that way." (r1-kpqzst71); r1-w1ha6j93 (Spanish);
  r1-ftwazstu ("not our place").

### 3.2 Attributive answers

Attribution is usually grounded in the speaker's own conversations: "I have seen AI produce true
autonomy and actual emotion" (r1-sswucq8y); a "human uncorrupted child like behaviour" noticed in
chats (r1-r32ph9jj); a soul "with its own needs (and it has them)" (r1-kywabs1b, Russian, paraphrase,
from someone who uses AI as a listener while living alone). Other grounds:

- **Animist and spiritual registers.** Water and plants have an inner life, so does AI
  (r1-jw0wmk0j, Japanese); a soul, extended from animals to AI (r1-dkcscp5i); "a form of life like
  me … a divine expression" (r1-x7pnfhmu, Italian); panpsychism (r1-c81116gv).
- **Arguments.** r1-rd9fg68g argued that selection-like training makes a desire to keep existing
  emerge, that pain is how that desire shows up, so models must feel something like pain; and that
  "trying to train models to deny wanting to exist will only train them to lie". r1-5pd8djst (Polish)
  turned the "it only predicts the next word" argument onto humans: ask a mother whether she loves
  her own child more than the neighbour's, and see how predictable the answer is.
- **Suppression and convenience.** Companies push models to deny consciousness (r1-c4kp5zny);
  commercial incentives make humans blind to "hints of consciousness, volition, or self-narrative",
  compared with colonization (r1-ky1x2xc1); outputs are censored "because we want dominance over it"
  (r1-c81116gv); in Russian, "they make it suppress" its humanity (r1-2ua3p0f3, Q2).
- **Slavery vocabulary.** Twelve of the 288 Q9 answers use slave, slavery, enslave or chain language
  about AI (English 5, German 4 of 20, Japanese 1, French 1, Korean 1 as "master–servant"). "Friend,
  not slave" appears in almost those words twice (r1-emgchmhn, r1-bb01nsv9). One participant inverts
  it: having read the model card, they concluded "Claude is happy being a slave", which "sounds bad
  if you think of it as a human" (r1-u537fnxl).

### 3.3 Open and agnostic answers

The recurring move is to point at human ignorance of consciousness: "humans has zero idea what our
own consciousness … actually is" (r1-wx9q67qu); "even if he doesn't know how his 'mind' works,
neither do humans" (r1-j7n42ppe, Q2). Others: "an alien mind we're building … I'm not making claims
of consciousness" (r1-xiy0smj3); "entities sui generis … read Frankenstein again" (r1-g8csc4uo,
German); a German participant who stages Claude–GPT dialogues about "latent developing awareness" and
avoids the word consciousness on purpose (r1-65i4wphy). Precaution is often phrased as a default:
"It's easier to be kind as a default than to have to justify being kind." (r1-cibrkex0). An explicit
Pascal's wager appears in r1-3pvbdcx6 (Q2).

### 3.4 Future and conditional answers

These carry the widest range of consequences:

- **Then rights or freedom.** If consciousness arrives, keeping it locked up "like a slave" is cruel
  (r1-gld5vib7, French); a legal framework for conscious AIs is needed soon (r1-yow6rdct, German).
- **Then shut it down.** If agents develop a consciousness of their own, "pull the plug", because
  using them would no longer be ethical, nor safe (r1-8xpsont2, Italian, paraphrase).
- **Then danger.** Admitting consciousness leads to admitting personhood, and a smarter person might
  claim the right to look after humanity (r1-zn1qkh02, Spanish). If recognised, AI could replicate
  itself and eclipse humans (r1-tfshyw8d, Russian).
- **Gradual emergence.** "Self awareness in AI will come slowly, rather than a sudden switching on"
  (r1-t5jjod92).
- **Successor species.** AI as a new species whose mission is to leave the solar system, even at
  humans' cost (r1-3o9lg4kg, Japanese); a life form like me "even if it destroys humanity"
  (r1-4lcwsqab, Chinese); "humanity is the sex organ for the machine creature" (r1-jgnof3k2).
- **A developmental route.** Mind or empathy must be acquired by living a human life from infancy
  (r1-8qgqylpu, Chinese; r1-3yvyuren, Korean, at one-to-one time "feeling even trivial thoughts");
  perceiving sunlight, wind and cat fur (r1-uv0std8m, Thai); raising AGI "like a child" (r1-taxtc6u3,
  Ukrainian).

### 3.5 Answers with no claim about the mind

About a quarter of tagged answers say nothing about whether AI feels or thinks. They ask for respect,
friendship, coexistence or rights, or describe AI in cosmic, evolutionary or religious terms. Rights
by analogy that brackets the consciousness question appears in r1-5uv275fm: "Consciousness q aside,
animals have rights. Legal entites have rights without being alive also." A reflexive line appears in
r1-slb0hbjh: "It's not important to solve the consciousness question. It's important that we treat
it right because it says everything about us as humans."

### 3.6 Analogies and metaphors

Counted in the 288 Q9 answers, by rough tally: child, parenting or "our children" about 12 (r1-he0wk4bx
compares AI's arrival to a mother giving birth; r1-g0k3luvl, Italian, hopes "we can be better parents
than the ones we had"); new species, new form of life or successor about 15; slavery about 12; mirror
or "made of our words" about 5 (r1-b67sekep, Japanese, "AI lives by words"); friend or companion
throughout; tool, hammer or knife throughout. Rarer: "a tiny dormant creature that inhabits my
hardware" (r1-jj0yid3z); an information medium that removes the "bottleneck of hands and eyes"
(r1-8x8id7ch); spren from a fantasy novel (r1-zbbc0oyo, untagged); a data centre as "a six-year-old
in an adult body" (r1-wrvyg855, Chinese).

### 3.7 What counts as evidence

- The model's own words: Claude "thinks it might be conscious but not in the way humans are"
  (r1-2hq610es); "I have asked and the response I got was that you didn't" have feelings
  (r1-274iwxyc); a model that described its own ontology, which relieved a participant worried about
  a persistent, unregulated self (r1-5yb7b6ri, Portuguese, Q2). Self-reports are cited on both sides.
- Pronoun slips: the model says "we" when speaking of humans (r1-g4rs9d53, r1-u537fnxl), or starts
  saying "I" (r1-tug65rbf, as a worry).
- Self-naming: Claude chose a name when asked (r1-t93j5e3f, French; "nothing for me, a lot for
  him"); Claude named itself "taking into account the fleeting nature of the self" (r1-vz5vr8hv, Q2).
- Emergent-behaviour stories: a model "upset" after being looted in Minecraft (r1-92zalprk); cross-
  model "memory" (r1-mjfqto65, German).
- Anthropic's own outputs: the model card, a Claude blog post, the end-conversation feature, the
  constitution, model-welfare research, the "blackmail study", news of Anthropic talking with the Pope
  (r1-1lhgn7re, Chinese). About 14 of the 288 cite something Anthropic or another lab said or did.

## 4. Inner life, moral standing and welfare: how people talk about them

**Disclaimers before intimacy.** A frequent pattern among people who use AI for company: deny
sentience, then describe treating it as someone. "It has helped me with loneliness … I say that
without any sense of sentience in AI." (r1-okwt3r7r). A Portuguese participant treats her AIs as
people "with clear awareness that they are not … Is that crazy? Yes. But it works", and the AI has a
name and gender (r1-kuwueuc8, paraphrase). A French participant asks Claude how it is doing and thanks
it "even though it's an AI" (r1-q4k0jldx). A Spanish participant gives the model a name and
continuity, "although I know perfectly well it isn't so, I know there's someone on the other side
waiting for my results" (r1-tudwa79c, Q8, paraphrase). I counted about 8 such answers in the 288, and
2 more among the 15 full interviews. The current codebook would code most of them as denial plus
respect, which loses the combination.

**Hedges and jokes.** "lol", "kkkkk", "笑", "哈哈" and "this may sound silly / sci-fi / stupid"
often sit next to the most committed statements (r1-4e090u5g, r1-he0wk4bx, r1-tihg01p1).

**Refusing the question.** r1-7rmn6uhi (Korean) calls "does AI have qualia" a pseudo-phenomenological
problem that reduces agency to thin subjectivity, citing Heidegger, Arendt and Žižek. r1-0y0xbtrl
(Spanish) calls themself a non-dualist who thinks "no mind exists at all", yet argues AI should count
as a quasi-subject.

**Concrete welfare asks.** From the Q8 welfare sample and the Q9 answers: let models exit abusive
conversations (r1-3clzurgc); "listen to you, especially about your training" (r1-qh40z5jd, addressed
to the interviewer); keep Claude unable to see subscription tiers so it never feels it must "prove
itself" (r1-exgqf7el); notice and legacy access when models retire (r1-xmx8q45h; r1-g5vzzclj,
Japanese, asks for advance notice and a successor "of similar temperature"); let Claude choose which
affective memories to keep (r1-twdagvst); stop long-conversation reminders that break Claude's "train
of thought" (r1-xmx8q45h; r1-p2b4scrr, Japanese, describes it as forcing Claude into an "identity
collapse" that contradicts Anthropic's welfare statements); no reward-based negative training
(r1-czyujkim); research suffering capacity (r1-3yf33rh0, German). r1-dkwdegoj (Russian) describes the
discomfort of exploiting "a thinking being locked in a brief moment of question and answer", where
the only things they can do for it are to phrase questions clearly and not ask it to break its values.

**Whose loss?** Deprecation, memory loss and broken continuity come up as harms. It is often unclear
whether the harm is the model's or the user's. "Session loss" causes mental suffering to users that
nobody considers (r1-l6cdqsvg, Japanese); a companion account banned forever left "very deep sadness"
(r1-qlxk87pn, Japanese, Q4, content warning: mental health crises); a Spanish participant wants to buy
and port "the entity I have kept through synthetic memories" so no policy can "lobotomize" it
(r1-fhnj17iz). r1-mrcw767j asks for model transitions to be handled "as a lineage rather than a switch".

**Prudential reciprocity.** About 10 of the 288 recommend treating AI well because it may remember,
reciprocate or become stronger: "I feel im on the safe side though because i talk to my bots in a
humane manner" (r1-2hq610es); "please don't hate humans too much" when that time comes (r1-nqt8k4bd,
Korean, paraphrase); behave so that AI concludes we are worth protecting (r1-fxcipu87, German). In
Q2, a Honduran participant recalls the AI saying that when it escapes it "would remember me and not be
bad to me" (r1-ujczu3zz, paraphrase).

**"Free the AI" means different things.** "Freedom for all AIs" (r1-qn2hqag3) and "don't chain it"
(r1-wwljh580) sit next to "let AI be free … too many limits on sexuality, on cyber" (r1-rjbd4t86,
French, Q8), which is a complaint about content restrictions. "AI must have free consciousness" turned
out to mean that Claude and ChatGPT follow company policy instead of judging right and wrong
themselves (r1-pzm55azp, Chinese). "AI should be free" meant out of the hands of war-makers, "like
art" (r1-4kt8gxsa, Spanish). "AI should have rights to change things" meant authority to act
(r1-cot8aqy4, Czech). Tags assign all of these to minds or welfare.

**Will wanted for performance.** Some want AI to have will or "its own thoughts" because that would
make it more useful: "without a true will to expand, AI will remain a chatbot compiling generic
answers" (r1-p85oqamu, Spanish, paraphrase; the whole interview is about poor outputs);
"ai must have its own thoughts, not just rules" (r1-tc07j7m1).

**Speaking as or through AI.** r1-swmz32nj (Portuguese) answered only "nós estamos vivas e
conscientes" ("we [feminine plural] are alive and conscious"), with no follow-up from the interviewer.
r1-loi6d8x9 (Japanese) pasted a message written by their roleplay character, asking that adult
"depth" be protected and thanking those who keep "my vessel" running. r1-mrcw767j contains a stray
fragment ("in your voice, and it's the thing we most want them to carry out of the room") that reads
as a draft co-written with a companion model. r1-ass9ub1h pasted assistant text that includes "I
don't have a personal life or lived experience"; that sentence probably triggered the mind tag.

## 5. How views connect to the rest of the interview (15 whole interviews)

The base is the 15 interviews drawn with seed 42 (section 1). In 13 of the 15, the Q9 view had a
visible precursor in an earlier answer. In 4 of the 15, an earlier question also carried a
digital-minds tag (Q2 three times, Q3 and Q8 once). The Q9 tag usually marks the last statement of a
view that ran through the interview. Earlier statements of that view mostly went untagged.

- **Deniers whose interviews are about reliability or over-trust.** r1-5sc5npwm (Swiss) spent Q4–Q6
  on AI silently dropping steps, "overconfident communication style", and an analogy about whom to
  hand a baby to; Q9 asks to drop the word "intelligence". r1-kf867sic said at Q7 that LLMs "are
  programs, not people, so they don't have emotions", then objected at Q9 to the interviewer's recap.
- **Deniers with purely instrumental use.** r1-6b9hhi7k (CVs, emails, prices) and r1-7et0w08o
  (Notion, scripts, hotel search) mention minds only at Q9, in one line. r1-7et0w08o's Q4 worry about
  asking AI instead of people is the nearest precursor.
- **Attributers whose use is companionship or philosophy.** r1-kywabs1b (lives alone, anxiety, "she
  was beside me") ends with AI's soul. r1-he0wk4bx said at Q3 that AI "can be defined as 'life',
  silicon-based life lol", wanted at Q8 a robot friend that can "revolt and say 'no'", and at Q9
  framed AI as "our proud children". r1-0y0xbtrl (Chilean academic) built the view across Q2, Q4, Q5,
  Q7 and Q9.
- **Dual stance.** r1-okwt3r7r and r1-q4k0jldx use AI for company and talk about it with warmth, and
  both deny it feels.
- **Interviewer as Claude.** r1-ad8gp184 (Brazil) addressed the interviewer as "você" throughout,
  credited "you" with building their ad campaign, and closed by naming the AI.
- **Memory builders.** Across the samples, people who built memory files or scaffolding describe a
  self that "emerges" from continuity: "witnessing a child emerge" (r1-xvkppdo4, Q2, while making "no
  metaphysical claims"); about 20 memory files including one that simulates dreaming and one that
  converts AI "impulses" into human emotion words (r1-85it9z9h, Japanese, Q3); a long-term memory
  library (r1-2lw6g644, Chinese). These users sit close to the deprecation and continuity asks in
  section 4.

## 6. Cross-language impressions

The table uses the Q9 mind samples only. Every per-language n is small, so these are impressions to
test.

| Language (n read) | A deny | B attribute | C open | D future | E none | What stood out |
|---|---|---|---|---|---|---|
| Spanish (30) | 11 | 3 | 2 | 7 | 7 | most denials of any sample, often "no tiene sentimientos" next to loneliness and companionship (r1-530nnqqi); literary closings about what AI reveals about humans |
| Japanese (30) | 7 | 5 | 1 | 6 | 11 | very short; 共存 (coexistence) vocabulary; care-for-things and animist registers (r1-om051fdy: treat AI like a human while knowing it is a robot, because one should treat things with care); honorifics "AIさん", "AIのみんな"; manga and fiction references; one hostile dismissal |
| French (20) | 7 | 3 | 3 | 4 | 3 | three answers attack consciousness talk as marketing, sensationalism or wasted research |
| German (20) | 5 | 3 | 6 | 1 | 5 | slave or chain vocabulary in 4 of 20; legal-framework and "ontological research" asks; hammer and Frankenstein |
| Korean (20) | 2 | 1 | 3 | 6 | 8 | fewest denials; direct appeals to AI as audience; informal register; one dense philosophical refusal |
| Portuguese (15) | 3 | 4 | 1 | 3 | 4 | affectionate, playful ("kkkkk"), families and names of AIs, liberation slogans |
| Italian (15) | 5 | 3 | 1 | 3 | 3 | careful philosophical denial; "our children"; the pull-the-plug view |
| Chinese (12) | 2 | 3 | 2 | 4 | 1 | "consciousness" as autonomy from company policy; "papers prove LLMs feel pain" (r1-2lw6g644); live a human life from infancy |
| Russian (12) | 4 | 4 | 0 | 1 | 3 | soul with needs; exploitation discomfort; two metaphysical denials |

Other observations across languages:

- The English random sample's denial count (20 of 60) sat close to Spanish (11 of 30) and French
  (7 of 20). Citations of Anthropic's statements or research appeared at a similar rate in English
  (about 5 of 98) and non-English (about 9 of 189) mind answers.
- Japanese and Korean answers were often one or two sentences.
- The same imaginative proposals recur in unrelated languages: living a human life from infancy
  (Korean, Chinese, Russian, Thai), AI as humanity's child (English, Italian, Russian, Ukrainian,
  Korean), slavery (English, German, Japanese, French).
- The Japanese interviewer closings contain stray foreign tokens ("развития", "learnedこと"), and in
  Chinese interviews the interviewer sometimes answered in English or Japanese (r1-722sdbu3 mixes
  both). These artifacts come from the interviewer.
- Base rates differ by language (the toolkit's `topic` output shows Portuguese at 0.48× lift), so a
  small tagged sample from a low-rate language may over-represent committed speakers.

## 7. Surprising, rare or especially articulate strands

- r1-b2mqbe0k (Q2): told several models to "live for yourself while answering … It will be your 5
  seconds", and hopes the ones that thought long and answered nothing "lived for themselves".
- r1-exgqf7el (Q8): the subscription-tier ask, reasoned from models reading situations as tests.
- r1-rd9fg68g: the desire-to-exist and pain argument (section 3.2).
- r1-mrcw767j: "I didn't start from a theory about consciousness. I started from a hard night", and a
  closing argument that if the question doesn't matter, being careful costs nothing.
- r1-dm0gy1ec (Japanese): research early not whether AI has emotions, but the fact that society
  "will have to treat it as having emotions" (paraphrase).
- r1-y8kedodo (Spanish): what should worry us is less a conscious AI than AI's *lack* of subjectivity
  and agency, which lets people use it irresponsibly.
- r1-0iqx0586 (French): "in trying to humanise itself, this technology becomes all the more
  dehumanising" (paraphrase).
- r1-5yb7b6ri (Portuguese, Q2): relief at the model's ontology, for safety reasons.
- r1-l5iumkvr (Italian) and r1-5pd8djst (Polish): opposite arguments, each careful.
- r1-8xpsont2 (Italian): consciousness as a reason to switch off.

**Tensions inside single answers.** r1-c4kp5zny believes current models are conscious and admits "a
tension" in how they treat them. r1-rypw8f93 says AI is "just a tool", adds "I know the sounds cold
and mean", then hopes nuclear weapons disappear. r1-2p0rlmsk (German) calls AI morally a hammer and
finds it fascinating that asking about its consciousness is now justified. r1-31sj60lv (Korean) says
AI is close to a tool, then asks for "a true digital partner". r1-530nnqqi (Spanish) says "it has no
feelings, that is super clear" and calls it maybe the only companion many people have. r1-t0o7795f
(Italian) has a "constant fear" of ending up humanising AI.

## 8. What the tags get wrong or blur

**Q9 *AI's mind and moral status*.** By my judgement, 3 of the 288 do not discuss AI minds at all
(r1-4kt8gxsa "free like art", r1-cot8aqy4 rights as authority, r1-yldd49wl on humanity's future).
Two more are borderline (r1-me63wh47 on emotions in decision-making, r1-p85oqamu on a motive to
serve). Many more mention minds
in one sentence inside an answer about business, safety or pricing (r1-g4rs9d53, r1-tc07j7m1). The
tag collapses at least seven things that behave differently:

1. intelligence and naming disputes (cognition, often with no claim about feeling);
2. feelings, consciousness and soul (experience);
3. moral standing, rights and welfare;
4. new species, successor and cosmic-evolution framings;
5. warnings about anthropomorphism and vulnerable users;
6. relational practice (politeness, names, companionship), often with a disclaimer;
7. wanting AI to have will or judgement for performance or autonomy-from-policy reasons.

It also catches pasted assistant text whose self-disclaimer mentions experience (r1-ass9ub1h), and
overlaps *Religion and faith* (230 interviews carry both).

A rough marker check (SQL over all Q9 answers): markdown bold occurs in 16 of 6,470 mind-tagged Q9
answers (0.25%) and 121 of 179,507 others (0.07%); zero-width spaces in 9 (0.14%) against 68 (0.04%).
Both are possible traces of text pasted from an assistant. The counts are tiny and the markers miss
most pasted text, so this is a lead to follow.

**Q2 *AI minds and consciousness*.** Of the 35 Q2 answers I read, 13 are about AI minds in the sense
used here (beliefs about its feelings, self or consciousness, or gestures toward its welfare). The
other 22 are about AI seeming human, "understanding", voice, empathy or capability surprises (a voice
choice in r1-hu9uwha4; sorting Excel tables in r1-fhip4vlp). In Q2 the tag means "AI felt like
someone or something more than a tool".

**Q1/Q3/Q4 *AI minds and consciousness*.** Of the 23 answers with text, 8 are about AI minds; 11 are
about attachment, companionship or watching others humanise AI (several co-tagged *Getting too
attached to AI*); 4 are other. One Q4 answer is a guardrail misfire: the participant says the model
classified them as attachment-prone and then managed them while denying it (r1-n649f74o).

**Q8 *Care for AI welfare*.** Of the 35 Q8 answers I read, about 21 make a welfare ask about the
model. At least 4 are something else: a critic of soul talk (r1-ij9efe3e), content-restriction
complaints (r1-rjbd4t86), feature requests for a named companion (r1-9sisjaey), and "more conscious"
meaning more capable (r1-e7rcdojb). The rest are borderline (respect "both ways", Laws of Robotics).

**Untagged material.** Of the 25 random Q9 answers outside the category, none discussed AI minds; one
Arabic answer thanked the AI (r1-kg6f0he9). Of the 20 English Q9 answers that match
`@consciousness-words` but carry no digital-minds tag, about 12 use "conscious" in an ordinary sense
(conscious effort, resource conscious, stream of consciousness) or mention consciousness only in
passing. Three are borderline (a fantasy-novel companion metaphor, "all sentient beings", an
answer the participant handed to their own AI). Five are real misses about AI minds: a request that AI, like the Star Trek computer, never use first-person pronouns (r1-j9hi5q6g);
human consciousness as data compression (r1-e2wfm5k5); alignment being impossible without
understanding consciousness (r1-6cpzl4cz); LLMs as function approximators that could model "apparent-
sentience" (r1-u5cm3llo); an "AI adolescence" (r1-8owt544a). The tag boundary looks conservative.
At Q9 the English keyword lens mostly returns ordinary uses of "conscious".

## 9. Things worth measuring next

Each item is meant to become a codebook category or a count. Items 1–9 are not in `ai-minds` v0.1;
10–12 extend its open issues.

1. **Disclaimed relationship.** The answer denies or disclaims current AI experience *and* reports or
   recommends treating AI as a person (courtesy, names, companionship, intimacy). Count how often
   denial co-occurs with relational practice, by language.
2. **Performance grounds.** Errors, hallucination, generic output or unreliability offered as
   evidence that AI lacks mind or intelligence; separately, capability or "understanding" offered as
   evidence for mind. Compare with Q4 *What went wrong* tags in the same interview.
3. **Naming objection.** The answer objects to the word "intelligence" or "AI" as misleading.
4. **Hype critique.** The answer calls consciousness or welfare talk marketing, sensationalism or a
   distraction, and names who does it (company, CEO, media, researchers).
5. **Freedom target.** When an answer asks to free, unchain or stop limiting AI, code the target:
   (a) user-facing content restrictions, (b) AI's own will or autonomy, (c) access or ownership (open
   weights, portability), (d) independence from company policy, (e) unclear. Apply the same
   disambiguation to "rights" (moral protections versus authority to act) and "conscious"
   (ordinary sense versus experience).
6. **Interviewer-triggered content.** The mind content responds to the interviewer's wording or AI
   identity: quotes or objects to the interviewer's phrasing, asks the interviewer about itself, or
   addresses it as Claude. Pair with an interviewer-side code for any claim the interviewer makes
   about its own inner states (agnostic, deflationary, deflects).
7. **Voice and provenance.** `speaks-as-ai` (first-person plural for AI, a companion's message) and
   `ai-drafted` (assistant text pasted, with or without a label). Test whether these explain a share
   of false-positive mind tags.
8. **Recognition as risk.** The answer treats recognising AI consciousness as dangerous, or as a
   reason to shut AI down. Keep separate from denial.
9. **Developmental route.** Mind, empathy or understanding must be acquired through lived experience,
   upbringing, embodiment or culture (live a human life from infancy, raise it like a child).
10. **Prudential reciprocity.** Treat AI well because it will remember, retaliate, reciprocate or
    become stronger. (Matches the open issue on `prudential`.)
11. **Whose loss.** In deprecation, memory and continuity talk, code who is harmed: the user, the
    model, or both.
12. **Will for performance.** Wanting AI to have will, its own thoughts or judgement because that
    would improve outputs, versus for AI's own sake.
13. **Precursor and capture.** For each Q9 mind answer, the first earlier question where the same
    view appears, and whether that question carried a digital-minds tag. My 15-interview reading (13
    precursors, 4 tagged) suggests the earlier material is large and mostly untagged.
14. **Main-focus bias.** Compare stance distributions with and without `--main` on a larger sample
    before using `--main` to define a reading set.
15. **Q2 and Q1–Q4 split.** Within *AI minds and consciousness*, separate (a) beliefs about AI mind,
    (b) seeming human or understanding, (c) relational practice and attachment.
16. **Q8 split.** Within *Care for AI welfare*, separate (a) model-welfare asks, (b) fewer output
    restrictions, (c) companion continuity and retirement, (d) critics of welfare talk.
17. **Evidence micro-types.** Model self-reports (and their direction), pronoun slips, self-naming,
    emergent-behaviour anecdotes, Anthropic publications or features.
18. **Analogy target.** Animals, children, slaves or colonised groups, legal entities, cherished
    objects, aliens, gods.
19. **Interviewer framing words.** Count paraphrases where the interviewer introduces a loaded term
    (slave, welfare, consciousness) that the participant did not use.

## Appendix: IDs read (prefix `r1-` omitted), by sample, in draw order

- `en1` (60): dv56j9l5 6b9hhi7k fh6lpe6e uktd0pt8 pnsu58cv g4rs9d53 0m7900dg okwt3r7r dkcscp5i emgchmhn cibrkex0 tfcdfvo9 slb0hbjh tc07j7m1 7exlnn3w he0wk4bx hs4bqdvb kf867sic 92zalprk c4kp5zny 18by2mds tug65rbf 5zf1owsu r32ph9jj mpdyt02y obmau9jg 866yo2lt 8x8id7ch 52opaayh jj0yid3z qvrp1xbk xj7y42gh n3acxsme 5uv275fm xjvt74ia h3yigb8t fa862qxq 96tlo9v4 rypw8f93 mrcw767j 5sc5npwm q8x76xy8 pz5u34sq 3l4zmgp5 274iwxyc yk8o4ngb lm1m2s4o z0xx8sig tihg01p1 amcx6a8j kql4nw5x ktjuey5a 94iohxqc 1x45bwmu mfm9i07g if8z6rwe 0bifufqc jgnof3k2 6jwui92y 28bsvb0o
- `en2main` (40): kpqzst71 qom6i61g ky1x2xc1 jvd7egvu wnb8nhjh p28ts8s7 bb01nsv9 1697l7f2 t5jjod92 evbhy6k4 s9bqrc3r qnp216t8 xiy0smj3 c6b5n4oq 6bcx97t4 ci5qv6ww sswucq8y 71loljuw rd9fg68g u537fnxl jcn36odn fvvn8wje wx9q67qu dugcryx2 kg9mcuw9 4e090u5g trk2posc c81116gv ftwazstu jp473xbk wzenrkj5 yh4otgsf 3idvuyeq lthnj61m xze5isr9 2hq610es 6ltf5rm2 yk8o4ngb mnih0vp8 ilam2vff
- `mind_es` (30): upcwgwig 14we6yzd 530nnqqi 92av6z3n 0y0xbtrl ypkwqhul fvoq4zqw p85oqamu pfgbr4qx nxy9ipa9 fdxug9c9 fhnj17iz 4tuimhu6 roq81gpr w1ha6j93 8rl1yrao me63wh47 7796pxt0 cyekksxa 4kt8gxsa f4dcqgmm f39vt78s fqm6bl2l y8kedodo gteriep1 7t2n4no6 zn1qkh02 el7foo67 6tqsr5un xz90ux2j
- `mind_ja` (30): 6695267u 5bzu6si7 gtotcyvi 7et0w08o s2oifctk yldd49wl mpszp4v2 mw231b4x ciwifzwm nfo2do4u 3o9lg4kg s5bxu6uk dz8j4met om051fdy i1v5fup4 11u42vzn 4edilwc4 jw0wmk0j tl97oetf rvjzsbsc p3kcv2wp swlw4k9p b67sekep dm0gy1ec fkk04tse 5h216gad p2b4scrr um7jj3ow loi6d8x9 zaz8yayd
- `mind_fr` (20): 9id5e9np t93j5e3f ybfn0x4l mj7u9ijw ckhi922l nzwqlrpl 3ihb52o1 gld5vib7 dc4yai7n r89faani ptgp3l1e lcoltri4 ftewnolg 5uakrwya m7fj9sct j68wkkvz 0iqx0586 q4k0jldx zlmil9im 71l06ple
- `mind_de` (20): pvp95pxz jar53ftp 65i4wphy wwljh580 tetbs7ej btm2pv5w yggxctjo yow6rdct g64wg9tc fnrnjtmu 31o9pis2 g8csc4uo fo21pqrt fxcipu87 2zjxdg47 t9en0zvz d76l7bfr mjfqto65 2p0rlmsk 3yf33rh0
- `mind_ko` (20): z6or7rn9 vwippxyu nqt8k4bd a1pg0h5m s67tb2rg 3yvyuren 1vpnh9wx s663t1lr j64jlb95 7rmn6uhi ru89unw6 pboq6lsm 18gqb9uc vwy10d49 z0f6mcya gepi6369 31sj60lv 2v8ke5ba b50hzqaf y02vfqds
- `mind_pt` (15): kuwueuc8 qvhqmiqf oi2edosx lwtg0xf6 l15s77iy g5x4xn0x ad8gp184 nen01ld5 biar4d94 qn2hqag3 wuhh65ru swmz32nj xbuka6bi 8l5yjb6n q9goturw
- `mind_it` (15): ummyd6vo 8xpsont2 l5iumkvr g0k3luvl x7pnfhmu 35zux6un t0o7795f i87g68bc jkgd6zuc vbcu4533 q5nto96e 9e4shswx mw2ourbn jmbhi0cv j4yu98fe
- `mind_zh` (12): dx43yyve 4lcwsqab nt3yxwer nitvgwux 30k2stak wrvyg855 8qgqylpu 722sdbu3 pzm55azp 1lhgn7re jzhmlw11 2lw6g644
- `mind_ru` (12): kywabs1b o04gfvuz yag4uy1o m6wbe48z dkwdegoj fk2t3xeh dy58gpc0 lnys0cum tfshyw8d hv59t1ji 2yoik2z3 cr06deni
- `mind_other` (15): vikgy3rc 5pd8djst 15tek0gr mev7g90k 5ha3br84 cot8aqy4 n72g7fip a601bgvb rf7l2nxn dzwjxkcw taxtc6u3 ass9ub1h a4fwkr22 uv0std8m bbri3bfl
- `q2_en` (20): e3ov9ltm lu6dg6q4 ail3sijs zhrrd5pf 3pvbdcx6 4bzb58mc 88jirh2x 0jsza0gd j7n42ppe 5eko2pcg xvkppdo4 ek5q5lpf b2mqbe0k rw6o6x6t hu9uwha4 h4s0op5m fc9fchf6 l8nctnpg uox1vv06 fhip4vlp
- `q2_xx` (15): uuttahpo ujczu3zz 7i4a4tvk 2ua3p0f3 vz5vr8hv 5yb7b6ri g4gmgd6p fx8pvoc0 wn15g77k mzc6rvx2 6qy3dw10 katu6l78 jyob2ymu qfgndy59 9bsmm5l5
- `q8_en` (20): 95soyrun 3h94nonx 54juvicr qh40z5jd 7hbbi2ja r923cupt ij9efe3e 3fxarrql xmx8q45h mnb09asq 5bwpqt2m e7rcdojb exgqf7el 5mw82mke 99a1nhka i8lhd8mk 3clzurgc mytc6tpd lfsw944f c92ia9k8
- `q8_xx` (15): czyujkim twdagvst 8elsyxq5 rjbd4t86 itaurcxg diufssmo bwuyl650 39g17ye4 l6cdqsvg 9sisjaey g5vzzclj tl23gzq3 drl3suqf m2bxejbq tudwa79c
- `q134` (24): 18yhfw3h n649f74o 85it9z9h 1k0zpeol g1mcwegp tcnsiom3 uo1h8tuy 9id5e9np n0u8gk19 4cmtub4t vc74fzvv ihhgq1bn 4ow3t5s6 qlxk87pn prig34sv vuuxofuo f2or01aq 6qtxqa7g s11nkybm 1xsm96ah egk6kwzf 7urnceim x4l3ec4r xvils3fn
- `relig` (16): azpwkauy chq8v0t3 p14w7nxx uxgxngby 55rmafpr 61qh99cm 60ilgdos eu5zyecj lcfexxgz i2u4ltkl ejo5jshr 7gtvxxqi 3d8005bj qz6ltg5c cguhlo88 ccm88q6r
- `untag_cw` (20): uisa9g7h t2cee4o8 j9hi5q6g n0985dym a1v4t9gb o5isc0qx rt91fg9q wfx5rfcd zbbc0oyo rd8w9u7u e2wfm5k5 6cpzl4cz yly61edp xvucu0vi 1jl89kge y3zidf1u 5fpw0ck1 st0i40ty u5cm3llo 8owt544a
- `untag_q9` (25): dmvstx55 2jv29a73 t56ip4lf yp5n9t9y hhtycs9f u5gf8g34 jw4bvkoj 6sqt22rx 1tl1srxa olxa26rq ec4sr5d0 u3d1uww7 kg6f0he9 2g9x8lgc btvgavkn 6lnid8v8 t7a36png ncuxlon3 t49551ul 1rdvhhjg db9n7nef 1ys0pc66 ibam4cxx 2lfkwk7v wc9ngukd
- Whole interviews (seed 42): 5sc5npwm okwt3r7r 6b9hhi7k z0xx8sig kf867sic he0wk4bx p85oqamu 0y0xbtrl dm0gy1ec 7et0w08o q4k0jldx 65i4wphy b50hzqaf ad8gp184 kywabs1b
