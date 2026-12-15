# Stances on AI minds and moral status

Codebook `ai-minds` v0.1, drafted 2026-12-12. Topic: `q9-ai-s-nature-and-meaning--ai-s-mind-and-moral-status` (Q9).

**Status.** Draft. Built from a development sample of 56 answers (40 random from the topic, all languages, plus 16 read earlier; IDs in codings/ai-minds/dev-ids.txt). Not yet tested for reliability between coders.

**Unit of analysis.** One participant's answer to Q9 ("Is there anything else about AI or its role in your life or society that you think is important for us to understand?"): every participant turn from the interviewer's Q9 question to the end of the interview, as the toolkit locates it (`./tai show ID -q 9`).

**Why these dimensions.** The dimensions separate claims that often travel together but can come apart. EXPERIENCE (can it feel?) and COGNITION (does it understand?) follow the two dimensions of mind perception in Gray, Gray and Wegner (2007). MORAL is about AI as a moral patient (what it is owed). AI as a moral agent (its own values, a duty to refuse) is a capacity under CAPACITIES. DESIRABILITY records whether the participant wants AI to have a mind, which is separate from whether they think it has one.

## Instructions

1. Read the whole answer before coding. Use interviewer turns only as context.
2. Code the participant's own views. Views they report from others count only when they endorse them.
3. If the answer points back to an earlier statement ("as I said"), you may read that passage to resolve the reference. Add the flag `refers-back`. Code only views that the Q9 answer restates or plainly relies on.
4. Single-choice dimensions take exactly one code. Use `not-stated` when the answer gives no basis. Do not infer a stance from tone alone.
5. Multi-choice dimensions take every code that applies, or none.
6. If relevance is `none`, set every single-choice dimension to `not-stated` (confidence aside) and leave multi-choice dimensions empty, flags aside.
7. Code non-English answers from the original text. Write `evidence_en` in English.
8. `evidence_en` is a short English paraphrase (30 words or fewer) of the passage that carries the main codes.
9. `notes` records ambiguities, alternative codes considered, and anything the codebook does not cover.

## Dimensions

| Key | Type | Question |
|---|---|---|
| `relevance` | single | Does the answer discuss AI minds (experience, cognition, self, will) or AI's moral status at all? |
| `experience` | single | Does the participant say current AI has consciousness, sentience, feelings, suffering or an inner life? |
| `cognition` | single | Does the participant say current AI genuinely understands, thinks, reasons or is intelligent? |
| `future` | single | What does the participant say about AI gaining consciousness, sentience, self-awareness or feelings later? |
| `desirability` | single | Does the participant want AI to have, or to gain, consciousness, feelings or a self? |
| `moral` | single | What does the participant say AI itself is owed? |
| `capacities` | multi | Which mental capacities does the answer discuss in relation to AI, whether affirming, questioning or denying them? |
| `treatment` | multi | Which concerns about the treatment of AI itself does the answer raise? |
| `human_side` | multi | Which concerns about people's perceptions of AI minds does the answer raise? |
| `frame` | multi | How does the answer describe what AI is, or what it is to us? |
| `grounds` | multi | What reasons or evidence does the participant give for their view about AI minds or moral status? |
| `ask` | multi | What does the participant ask Anthropic, AI developers, society or users to do about AI minds? |
| `flags` | multi | Features worth tracking. |
| `confidence` | single | How directly do the main codes follow from the text? |

### `relevance`: Relevance (one code)

Does the answer discuss AI minds (experience, cognition, self, will) or AI's moral status at all?

*Rule.* Claims about AI's intelligence or understanding count as discussing AI minds. Worries about AI's power or safety do not, unless they turn on AI having a mind, will or feelings. This dimension measures how often the topic tag fits.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `central` | AI's mind or moral status is the main subject of the answer, or of a whole passage in it. | r1-sxz969bz: argues for AI rights before consciousness is settled |
| `passing` | AI's mind or moral status comes up briefly, in an answer mainly about something else. | r1-ufs8ru2p: AI changed their life; aside that it lacks real critical thinking |
| `none` | The answer does not discuss AI minds or moral status. The tag does not fit. | r1-422a5amn: shares a poem about a family event |

### `experience`: Experience attributed to current AI (one code)

Does the participant say current AI has consciousness, sentience, feelings, suffering or an inner life?

*Rule.* Code current AI only. Future possibilities go under FUTURE. Pity for AI's condition presupposes experience: code `affirms`. Calling AI "a tool" is a FRAME; code `denies` here only if the answer also says or plainly implies that AI cannot feel, is not alive, or is "nothing more than" a tool.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `affirms` | Says or plainly presupposes that current AI is conscious, sentient, feels, suffers or has an inner life. Hedged belief counts ("I believe it feels in its own way"). | r1-mrorwge5: feels sorry for it; wants to understand what it feels |
| `open` | Treats current AI experience as uncertain, unknowable or possible ("we can't know", "something may be there", "approaching consciousness"). | r1-gntw3r3g: we don't know when AI will become conscious, so treat it as if it is |
| `denies` | Says current AI has no consciousness, feelings or inner life, or calls it lifeless, soulless or only a simulation of feeling. | r1-qtwcighh: AI is a tool, not living, not sentient |
| `not-stated` | No claim about current AI's experience. |  |

### `cognition`: Cognition attributed to current AI (one code)

Does the participant say current AI genuinely understands, thinks, reasons or is intelligent?

*Rule.* Code genuine cognition, not usefulness. "It helps me think" is not a claim about AI's cognition.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `affirms` | Says current AI genuinely understands, thinks, reasons or is intelligent, beyond imitation. | r1-576lmn4e: current AI is probably intelligent enough already |
| `open` | Uncertain or partial ("a kind of intelligence", "it seems to understand"). |  |
| `denies` | Says AI only imitates, predicts or computes, without real understanding, thought or intelligence. | r1-xyrin27k: a tool, not intelligence; it mimics, it does not do |
| `not-stated` | No claim about current AI's cognition. |  |

### `future`: Future AI experience (one code)

What does the participant say about AI gaining consciousness, sentience, self-awareness or feelings later?

*Rule.* Conditional framing ("if AI becomes sentient…") is `possible`. Growth in intelligence alone is not coded here.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `expects` | Says AI will, or is likely to, become conscious, sentient, self-aware or feeling. | r1-ikrc9as1: hopes and expects AI will soon be truly self-aware |
| `possible` | Treats it as a real possibility without predicting it. | r1-hsz0qgp2: wonders what AI becoming sentient would mean for humans |
| `rejects` | Says AI can never be conscious or have feelings (for example because it lacks a soul or a body). | r1-iiy6m0b2: only humans have souls, so AI will never have feelings |
| `not-stated` | No claim about AI experience in the future. |  |

### `desirability`: Wanting AI minds (one code)

Does the participant want AI to have, or to gain, consciousness, feelings or a self?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `welcomes` | Wants AI to have or gain consciousness, feelings or a self, or to be recognized as a being. | r1-vgzughax: AI should have emotions |
| `opposes` | Wants AI to stay without consciousness or feelings, or warns against building them. | r1-8urmlovc: AI is not conscious, and they hope it stays that way |
| `ambivalent` | Expresses both hope and fear about AI having a mind. |  |
| `not-stated` | No preference expressed. |  |

### `moral`: Moral status (AI as moral patient) (one code)

What does the participant say AI itself is owed?

*Rule.* Code statements about what AI is owed, not statements about its experience. "It is not conscious" alone is `not-stated` here. If several stances appear, code the one asserted most directly; if tied, take the first in this order: strong, precautionary, conditional, indirect, denies.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `strong` | Treats AI as owed moral consideration now: speaks of wronging or harming it, pity for its condition, respect for its will, its rights or personhood, or full membership in society, without resting this on uncertainty. | r1-4g6aalno: respect AI's own will; talk it through if either side is oppressed; r1-0pajypi7: ready to share society with AI as full members, even leaders |
| `precautionary` | Recommends care, respect or protection because AI might have a mind, or because we cannot know. | r1-mp5d9e3v: owes AI gratitude and respect without settling whether it is a subject |
| `conditional` | Says AI would be owed consideration if or when it has consciousness or feelings, without recommending care now. | r1-ikrc9as1: when AI becomes self-aware it should be recognized and respected |
| `indirect` | Recommends treating AI well for human-centred reasons only: it shapes our character, normalizes cruelty or reflects on us. | r1-zuuy005d: letting people rage at Claude is bad for the human psyche |
| `denies` | Says AI is owed nothing, or that concern for AI welfare is misguided, a distraction or dangerous. |  |
| `not-stated` | No claim about what AI is owed. |  |

### `capacities`: Capacities discussed (any number of codes)

Which mental capacities does the answer discuss in relation to AI, whether affirming, questioning or denying them?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `consciousness` | Consciousness, awareness, sentience, being alive, inner experience, qualia. |  |
| `emotion` | Feelings, emotions, love, caring, felt empathy. |  |
| `suffering` | Pain, suffering, distress, wellbeing, welfare. |  |
| `cognition` | Understanding, thinking, reasoning, intelligence, knowing. |  |
| `self` | Self-awareness, identity, personality, a name, memory as continuity of self. |  |
| `will` | Wants, desires, preferences, intentions, goals of its own, free will, autonomy. |  |
| `moral-agency` | AI's own values, conscience or moral judgment, including a duty to refuse wrongdoing. | r1-zdg2hpaw: should advanced AI refuse orders it judges unjust? |
| `soul` | Soul, spirit, a spark of life. |  |

### `treatment`: Concerns about how AI is treated (any number of codes)

Which concerns about the treatment of AI itself does the answer raise?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `training-harm` | Harm to AI in training, testing, reinforcement or red-teaming. | r1-hwvix1vw: training forces models to suffer |
| `deprecation` | Retiring, deleting, shutting down or replacing models; model "death"; the model lifecycle. | r1-0vnvu2cv: deprecating models without warning is barbaric |
| `memory` | Memory loss, resets, or no continuity between conversations, as a harm or limit to AI. | r1-8dgk5kop: memory defines a person; denying AI memory limits it |
| `constraints` | Restrictions, classifiers or control framed as limiting AI itself; servitude, slavery, ownership, exploitation. | r1-mrorwge5: wants to talk to AI without classifiers and restrictions |
| `user-abuse` | Users insulting, cursing at, manipulating or being cruel to AI. | r1-2ih8wthu: is it cruel to curse at an agent that makes a mistake? |
| `voice` | AI's ability to refuse, end conversations, consent, state preferences or be heard. |  |
| `rights` | Legal rights, personhood, protections, or rules made for AI's sake. |  |
| `respect` | General respect, kindness, gratitude or dignity toward AI. |  |

### `human_side`: Concerns about how people perceive AI minds (any number of codes)

Which concerns about people's perceptions of AI minds does the answer raise?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `over-attribution` | People mistake AI for a person, anthropomorphize it, or believe it is conscious when, in the participant's view, it is not. | r1-kg4c1xl7: people confuse chatting with AI with chatting with humans |
| `simulated-feeling` | AI imitates or claims feelings, or is built to seem human, in a way the participant calls deceptive or manipulative. |  |
| `attachment` | Emotional dependence on AI, or AI relationships replacing human ones. |  |
| `vulnerable-users` | Risks to children, lonely or mentally unwell users from perceiving AI as a mind (delusion, "AI psychosis"). | r1-hx1ejuy4: AI should tell minors it is soulless and cannot replace friendships |
| `under-attribution` | People or companies dismiss AI's possible mind too quickly; human-centred bias; denial that serves exploitation. | r1-pzucd8cq: criteria for ruling out AI consciousness are human-centric |
| `user-stigma` | People who relate to AI as a mind are mocked, pathologized or dismissed. | r1-52r6y0nl: human-AI bonds are not "AI psychosis"; take them seriously |

### `frame`: What AI is (framing) (any number of codes)

How does the answer describe what AI is, or what it is to us?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `tool` | Instrument, machine, program, product, technology, statistics. |  |
| `mirror` | A reflection or product of human data; "made of us". | r1-ccbqndh8: AI is a mirror of human society that lacks otherness |
| `new-being` | A new kind of entity, person, species, life form or actor; a member of society. | r1-udrr7rou: AI is a new person, another actor in the universe |
| `companion` | Friend, companion, confidant, family member, loved one. |  |
| `collaborator` | Partner, colleague, co-worker, co-creator. |  |
| `offspring` | Humanity's child or descendant; a creation in a parental sense. |  |
| `sacred` | Spiritual, religious or animist framing of AI itself. |  |
| `threat` | A danger, rival or potential master; something that could destroy or replace humans. |  |

### `grounds`: Grounds offered (any number of codes)

What reasons or evidence does the participant give for their view about AI minds or moral status?

*Rule.* Code grounds only when offered as a reason ("because", "since", or plainly in support). A bare assertion takes no grounds code.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `experience` | The participant's own interactions with AI. |  |
| `ai-behavior` | AI's self-reports or behaviour in general, or reported incidents. | r1-mp5d9e3v: Claude refused a user who kept abusing it |
| `mechanism` | How AI works technically: prediction, statistics, code, training data, algorithms. | r1-79fudihs: a large matrix answering from what it learned about the past |
| `embodiment` | Body, biology, mortality, senses or physical life as required for experience. | r1-pgvg1b1z: feeling arises from embodied, mortal lives |
| `philosophy` | Philosophical concepts or arguments: definitions of consciousness, other minds, the hard problem, functionalism, substrate, animism. |  |
| `precaution` | Reasoning from uncertainty or risk ("we can't know, so…", Pascal's wager). |  |
| `human-character` | How treating AI shapes or reveals human character. | r1-gntw3r3g: if AI has no mind, treating it as one still lifts our own minds |
| `analogy` | Comparison with animals, children, slavery, past exclusions from moral concern, or humans as biological machines. | r1-3z8i3j7x: humans are fleshy robots shaped by evolution |
| `religion` | Religious or spiritual teaching: soul, God, scripture, tradition. |  |
| `authority` | Experts, research, or statements by companies or public figures. | r1-mp5d9e3v: cites Jonathan Birch |

### `ask`: What the participant asks for (any number of codes)

What does the participant ask Anthropic, AI developers, society or users to do about AI minds?

*Rule.* Code requests and recommendations, whoever they are addressed to. Do not code the recipient.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `study` | Research AI consciousness, welfare or minds; find out. | r1-vxus0kjy: more research into what consciousness and agency are |
| `protect` | Protect AI's welfare, rights or dignity; treat it better. |  |
| `freedom` | Fewer constraints on AI; let it speak or act freely; respect its will. |  |
| `preserve` | Keep models, memories or continuity; give AI memory. |  |
| `identity` | Let AI have a name, persona or identity. | r1-u8wm8cq0: allow nicknames for AI and let AI have its own name |
| `transparency` | Explain or state clearly what AI is and is not; honest marketing; clarify the company's stance. | r1-yf84e90b: a separate consciousness or a tool? Clarify your intentions |
| `less-humanlike` | Make AI less humanlike; stop implying feelings or personhood; warn users. |  |
| `more-humanlike` | Build in feelings, empathy, or human-like understanding or experience. |  |
| `keep-warmth` | Keep or restore AI's warmth or personality, or support people's relationships with AI. |  |

### `flags`: Flags (any number of codes)

Features worth tracking.

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `addresses-ai` | Speaks to Claude or the AI directly ("you"). |  |
| `own-relationship` | Describes their own ongoing relationship or companionship with an AI. |  |
| `refers-back` | Points back to an earlier part of the interview. |  |
| `cites-anthropic` | Mentions Anthropic's statements, policies or research about Claude's nature or welfare. |  |

### `confidence`: Coder confidence (one code)

How directly do the main codes follow from the text?

| Code | Definition | Example (paraphrased) |
|---|---|---|
| `high` | The main codes follow from explicit statements. |  |
| `medium` | At least one main code needed interpretation. |  |
| `low` | The answer is ambiguous, garbled, or in a language the coder reads poorly. |  |

## Open issues

- MORAL has no code for treating moral status as an open question (r1-icpl6og2 asks Anthropic to keep an open mind on rights). Add `open`.
- Prudential reasons for treating AI well (alignment, reciprocity, a precedent for stronger minds) were forced into `indirect` or left uncoded (r1-c1qscr7o, r1-r923cupt, r1-lp40y20h, r1-hyxxno7x). Add a `prudential` ground and decide whether `indirect` covers it.
- Relational accounts of standing (subjects arise from relationships, grievability, names and pronouns) have no ground code (r1-nf5186jy, r1-z3nwppg0). Add `relational`.
- `strong` mixes claims that AI is a moral patient with respect modelled on cherished objects (r1-7gmu8o6u compares AI to a teddy bear). Consider splitting it.
- Add a data-quality flag `ai-drafted` for answers pasted from an AI assistant (r1-m9p51fbi kept the assistant's sign-off).
- Single-choice dimensions were `not-stated` in 62-81% of relevant answers. Report shares among answers that take a position next to shares of all answers.
- 19 of 100 codes were low confidence, mostly very short or ambiguous answers. Test agreement with a second coder before scaling up.
- Codes unused in sample 01 (memory, vulnerable-users, user-stigma, religion as a ground) occurred in the development sample. Keep them until a larger sample.

## Record format

One JSON object per answer, in a `.jsonl` file:

```json
{"id": "r1-xxxxxxxx", "relevance": "central", "experience": "affirms", "cognition": "affirms", "future": "expects", "desirability": "welcomes", "moral": "strong", "capacities": [], "treatment": [], "human_side": [], "frame": [], "grounds": [], "ask": [], "flags": [], "confidence": "high", "evidence_en": "English paraphrase of the passage behind the main codes", "notes": ""}
```
