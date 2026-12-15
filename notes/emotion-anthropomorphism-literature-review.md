# Emotions and anthropomorphism: a second literature review for the interview corpus

Drafted 2026-12-13. Companion to `notes/anthropomorphism-literature-review.md` (the first review) and
`notes/anthropomorphism-project-outline.md` (the outline). Neither file was edited.

## Scope, method and status labels

This review covers six questions from the brief:

1. theory and evidence that link emotion and anthropomorphism;
2. how prior work kept apart emotion felt toward an AI, emotion attributed to an AI, and general emotional tone, including emotion holder and target annotation;
3. emotion measurement from text;
4. attitude and emotion instruments about AI;
5. dispositional positivity estimated from language, plus halo and response-style confounds;
6. design remedies for one annotator scoring predictor and outcome from one text.

The first review already covers anthropomorphism taxonomies, the IDAQ, mind perception, Godspeed, CASA, InStance, LLM-annotation validity and multilingual issues. This review cites those items only where an emotion finding depends on them.

Sources were found with web search, PubMed, alphaXiv and arXiv. Three delegated search passes covered questions 3 and 5, question 4, and questions 2 and 6. Each pass opened its sources and returned figures with their bases. The main pass covered question 1 and read every paper it cites in that section.

Status labels:

- **VERIFIED**: full text, an author version or a full HTML or PDF was read, and the figures were checked there.
- **PARTIAL**: only the abstract, a publisher record, a press release or a secondary source was read. Figures marked PARTIAL come from that summary.
- **UNVERIFIED**: the source was not opened. Its figures come from search excerpts or reference lists and should not be cited until checked.

Privacy: search queries held only paper titles, author names from the literature and topic keywords. No transcript text left the machine.

Examples marked "(invented)" were written for this review and come from no transcript.

---

## 1. Headline findings

1. **Spontaneous personification went with higher star ratings in one human-coded review study.** In 587 Amazon Echo reviews, a combined name-and-pronoun personification score predicted the review's star rating at β = .15 (p = .012), with technical complaints controlled ([Purington et al. 2017](https://socialmedialab.cornell.edu/files/2013/12/Alexa_CHI_Revise_Submit-22ay4kx.pdf), VERIFIED). That β comes from a linear model of log star rating with 298 residual degrees of freedom, so it covers about 300 reviews with complete predictors. It is the closest published analogue to RQ1.
2. **Anthropomorphic language tracked warmth, and did not track competence, in 11,790 open-ended metaphors.** At the level of single metaphors, AnthroScore correlated with embedding-based warmth at r = .17 and with competence at r = −.07 ([Cheng, Lee et al. 2025](https://arxiv.org/abs/2501.18045), VERIFIED). Both correlations average over one metaphor per US Prolific participant.
3. **Joy was the emotion most associated with anthropomorphic language in Reddit companion communities; neutral tone was the least.** Averaged per user over 16,347 users with confident demographic labels, joy correlated with mean AnthroIndex at r = +.100 and neutral at r = −.129. With neutral as reference, fear (B = .268) and anger (B = .203) predicted anthropomorphism almost as strongly as joy (B = .273) ([Mubashir et al. 2026](https://arxiv.org/abs/2606.30942), VERIFIED). These are user-level means of a 7-class emotion classifier and an LLM-scored index. They describe expressed affect in r/CharacterAI, r/Replika and r/AICompanions, not felt emotion.
4. **Anthropomorphism raised trust more than it raised liking in a driving simulator.** With 100 participants, the named, voiced autonomous car drew more trust than the plain autonomous car (d = .48). Liking did not differ between the two autonomous cars (p = .55). Perceived anthropomorphism mediated the trust effect ([Waytz, Heafner & Epley 2014](https://static1.squarespace.com/static/51e3f4ede4b053e5f0062efd/t/52d6957fe4b0a3af71bfa6e1/1389794687200/the-mind-in-the-machine.pdf), VERIFIED).
5. **Attributing experience (feelings) to a machine produced unease; attributing agency did not.** In Gray and Wegner's second experiment (45 participants), a computer described as able to feel was rated 3.27 on unnervingness against 1.22 for a control and 1.36 for a computer described as able to plan (η² = .83 for the condition effect) ([Gray & Wegner 2012](https://doi.org/10.1016/j.cognition.2012.06.007), VERIFIED). A virtual-reality study with 92 participants found the same direction for empathic characters believed to be autonomous AIs ([Stein & Ohler 2017](https://doi.org/10.1016/j.cognition.2016.12.010), PARTIAL).
6. **Emotional state can reverse the effect of anthropomorphism on satisfaction.** For customers who entered a chatbot service chat angry, a humanlike chatbot lowered satisfaction, firm evaluation and purchase intention. Non-angry customers showed no such penalty. The evidence came from about 35,000 field chat sessions and four experiments ([Crolic et al. 2022](https://doi.org/10.1177/00222429211045687), PARTIAL; effect sizes UNVERIFIED).
7. **A humanlike agent made people feel more judged.** In a study of about 704 participants, a highly humanlike service robot raised feeling socially judged from 2.23 to 2.54, and from 2.34 to 2.87 for an embarrassing product (ηp² = .02) ([Holthöwer & van Doorn 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9019535/), VERIFIED).
8. **Loneliness and attachment anxiety precede anthropomorphism; general negative mood did not reproduce the loneliness effect.** Loneliness raised anthropomorphism of gadgets and pets, and one study found the effect was not produced by any negative affective state ([Epley et al. 2008](https://doi.org/10.1111/j.1467-9280.2008.02056.x), PARTIAL). A replication with 178 participants found attachment anxiety a stronger predictor than loneliness, and a reminder of a close relationship reduced anthropomorphism ([Bartz et al. 2016](https://doi.org/10.1177/0956797616668510), PARTIAL). No verified study induced happy or sad mood and measured anthropomorphism of an AI.
9. **Users mourn AI companions after model or app changes, and grief co-occurs with strong anthropomorphism.** Replika users anticipated mourning their companion more than any other technology except a pet (120 users). After the February 2023 update, sadness was the most frequent emotion in 9,721 Reddit posts. In a manual check of 100 posts the classifier had labelled sad, 65 expressed sadness explicitly and 40 tied it to losing the companion ([De Freitas et al. 2024](https://arxiv.org/abs/2412.14190), VERIFIED). In #keep4o posts, about 27% of 1,482 posts expressed relational attachment ([Lai 2026](https://arxiv.org/abs/2602.00773), VERIFIED).
10. **An anthropomorphic interviewer can inflate positivity across a whole corpus.** Four studies found that chatbot-solicited reviews gave more positive ratings than review forms, through enjoyment at moderate and social presence at high anthropomorphism ([Tsekouras, Gutt & Heimbach 2024](https://doi.org/10.1007/s11747-024-01027-8), PARTIAL). Every participant in this corpus spoke to the same AI interviewer, so the inflation would be a near-constant offset.
11. **Valence is the only emotion dimension that reaches good agreement on short texts.** Valence agreement was r = .78 on news headlines (6 raters, 1,000 headlines; [Strapparava & Mihalcea 2007](https://aclanthology.org/S07-1013.pdf), VERIFIED) and r = .70–.74 on sentences ([EmoBank](https://aclanthology.org/E17-2092.pdf), VERIFIED). Across GoEmotions' 27 categories, mean interrater correlation was about .28 ([Demszky et al. 2020](https://arxiv.org/abs/2005.00547), VERIFIED; mean computed by the delegated pass from Table 7).
12. **Emotion labels from text recover writers' own emotions only weakly.** LLMs matched authors' self-chosen labels at macro F1 .40 over 28 labels and .54 over 7 groups; third-party humans did worse ([Li et al. 2025](https://arxiv.org/abs/2504.18673), VERIFIED; 729 posts by 123 US authors). LIWC affect categories correlate with self-reported feelings at about .15–.20 on average, by the LIWC-22 manual's own account ([Boyd et al. 2022](https://www.liwc.app/static/documents/LIWC-22%20Manual%20-%20Development%20and%20Psychometrics.pdf), VERIFIED).
13. **Emotion targets are the hardest role to annotate; experiencers are the easiest.** In GoodNewsEveryone, mean pairwise κ was .40 for experiencer and .15 for target ([Bostan et al. 2020](https://aclanthology.org/2020.lrec-1.194.pdf), VERIFIED). Entity-level targets chosen from a closed list reached agr .82 in MPQA 3.0 ([Deng & Wiebe 2015](https://aclanthology.org/N15-1146.pdf), VERIFIED).
14. **One LLM call that scores two constructs couples them.** When GPT-4 scored coherence and consistency in one prompt, the two scores correlated at r = .979, against .315 for human experts ([Stureborg et al. 2024](https://arxiv.org/abs/2405.01724), VERIFIED). A fine-tuned LLM annotator produced a sentiment-to-ideology effect that human labels did not show ([Chatterjee 2026](https://aclanthology.org/2026.acl-srw.65.pdf), VERIFIED).
15. **One short answer cannot estimate a person's dispositional affect from language alone.** Facebook language of users with at least 500 words predicted life satisfaction at r = .30–.33 on held-out users ([Schwartz et al. 2016](https://psb.stanford.edu/psb-online/proceedings/psb16/schwartz.pdf), VERIFIED). Answers to a direct question about one's own life reached r = .74 ([Kjell et al. 2022](https://doi.org/10.1038/s41598-022-07520-w), VERIFIED). The corpus holds no such question.

---

## 2. Theory and evidence linking emotion and anthropomorphism

### 2.1 Emotion and motivation as antecedents

**Sociality motivation.** Epley, Waytz and Cacioppo proposed three determinants of anthropomorphism: elicited agent knowledge, effectance motivation and sociality motivation (first review, Table 2). Epley, Akalis, Waytz and Cacioppo tested sociality motivation in three studies. Chronically lonely participants (Study 1) and participants induced to feel lonely (Studies 2 and 3) anthropomorphized gadgets and pets more and reported stronger belief in God. Study 3 found that "any negative affective state" did not produce the same result ([Epley et al. 2008](https://doi.org/10.1111/j.1467-9280.2008.02056.x), PubMed abstract, PARTIAL). The abstract reports no effect sizes.

Bartz, Tchalova and Fenerci replicated the loneliness–anthropomorphism association with 178 participants. A reminder of a close, supportive relationship reduced anthropomorphism. Attachment anxiety predicted anthropomorphism more strongly than loneliness did ([Bartz et al. 2016](https://doi.org/10.1177/0956797616668510), PubMed abstract, PARTIAL).

Christoforakos and Diefenbach ran two studies on smartphones. Willingness to socialize correlated with perceived anthropomorphism of one's own phone at r = .26 (159 participants) and r = .15 (236 participants). A social-exclusion manipulation changed neither mood nor the outcomes. Mood was a single five-point item. In Study 2 the correlation held only among participants above the IDAQ median (r = .28 against .02) ([Christoforakos & Diefenbach 2023](https://doi.org/10.1177/08944393211065867), VERIFIED).

Mourey, Olson and Yoon found that interacting with an anthropomorphic product after social exclusion reduced three compensatory responses: exaggerating one's social connections, anticipated need for close others, and willingness to act prosocially. The authors attributed the effect to a need for social assurance and not to positive affect. A reminder that the product was not alive removed the effect ([Mourey et al. 2017](https://doi.org/10.1093/jcr/ucx038), abstract, PARTIAL).

In a 21-day randomized trial with 183 participants, desire to connect predicted anthropomorphism of a companion chatbot, and 20-item UCLA loneliness did not ([Guingrich & Graziano 2025](https://arxiv.org/abs/2509.19515); figures from the first review).

**Effectance motivation.** Five studies raised anthropomorphism by making a nonhuman agent unpredictable or by raising incentives for mastery. A final study found that anthropomorphizing a stimulus made it seem more predictable and understandable ([Waytz et al. 2010](https://doi.org/10.1037/a0020240), PubMed abstract, PARTIAL). In interview text, effectance shows up as surprise or confusion about AI behaviour. The first review placed that cue in H-C1.

**Attachment style.** Gillath and colleagues found, across three studies, that attachment anxiety predicted lower trust in AI. Priming attachment security raised trust. Priming positive affect did not ([Gillath et al. 2021](https://doi.org/10.1016/j.chb.2020.106607), news summaries and abstract, PARTIAL). That null for positive affect bears on RQ2: a generally positive state did not by itself raise trust in AI in that study. The Experiences in Human-AI Relationships Scale splits attachment to AI into anxiety and avoidance ([Yang & Oshio 2025](https://doi.org/10.1007/s12144-025-07917-6), PARTIAL; sample sizes UNVERIFIED).

**Mood as a cause of anthropomorphism.** No verified study induced positive or negative mood and measured anthropomorphism of an AI or chatbot. The evidence is indirect:

- Epley et al.'s Study 3 found that negative affect alone did not reproduce the loneliness effect (PARTIAL).
- Christoforakos and Diefenbach's exclusion manipulation left single-item mood unchanged (VERIFIED).
- Gillath et al.'s positive-affect prime did not raise trust in AI (PARTIAL).
- Mourey et al.'s effect ran through social assurance and not positive affect (PARTIAL).

These four findings point toward motivational states (connection, assurance, mastery), not valence, as the antecedents. A search for mood-induction studies found only work on anthropomorphic graphics in multimedia learning, where anthropomorphic design raised enjoyment ([search record](https://www.researchgate.net/publication/273792377_Emotional_Design_and_Positive_Emotions_in_Multimedia_Learning_An_Eyetracking_Study_on_the_Use_of_Anthropomorphisms), UNVERIFIED). That direction is design to emotion, not mood to anthropomorphism.

### 2.2 Anthropomorphism as a cause of liking, warmth, trust and gratitude

**Trust and liking.** Waytz, Heafner and Epley ran 100 participants through a driving simulator in three conditions: a normal car, an autonomous car, and an autonomous car with a name, a gender and a voice. The anthropomorphic car was anthropomorphized more than the agentic one (d = .65). Both autonomous cars were liked more than the normal car (d = .80 and .67), and the two did not differ in liking (p = .55). Overall trust was higher for the anthropomorphic car than for the agentic car (d = .48). Behavioural trust followed the same pattern (d = .68). Perceived anthropomorphism mediated the condition effect on trust (95% CI .31 to .55). Participants blamed the anthropomorphic car less for an accident caused by another vehicle (d = .44) ([Waytz, Heafner & Epley 2014](https://static1.squarespace.com/static/51e3f4ede4b053e5f0062efd/t/52d6957fe4b0a3af71bfa6e1/1389794687200/the-mind-in-the-machine.pdf), author proof, VERIFIED).

Kadambi and colleagues varied a Gemini 2.0 chatbot's warmth, competence, cognitive empathy and affective empathy across 18 short interactions for each of 115 participants. Warmth raised perceived human-likeness (minimal to maximal, d = .40); competence did not (p = .232). Trust was driven mainly by competence (minimal to maximal, d = .72), with a smaller warmth effect. Affective empathy raised human-likeness, similarity and closeness but not trust or usefulness ([Kadambi et al. 2026](https://arxiv.org/abs/2604.15316), VERIFIED, preprint).

In Rel-A.I., a greeting raised perceived warmth by 33.21% and reliance by 1.68%, averaged over five greetings with 50 participants per setting (first review; [Zhou et al. 2025](https://arxiv.org/abs/2407.07950)).

Two meta-analyses reported positive average effects. Blut et al. pooled 108 samples with 11,053 people and reported a positive effect of anthropomorphism on intention to use service robots and chatbots ([Blut et al. 2021](https://doi.org/10.1007/s11747-020-00762-y), PARTIAL). Roesler, Manzey and Onnasch pooled 187 effect sizes from 78 studies with about 6,000 participants and reported a medium positive effect on human-related outcomes in human–robot interaction. Their abstract reported no positive effect for perceived safety, empathy and task performance ([Roesler et al. 2021](https://doi.org/10.1126/scirobotics.abj5425), PARTIAL). Effect sizes from both meta-analyses remain UNVERIFIED.

**Warmth in natural language.** Cheng, Lee and colleagues collected 11,790 valid metaphors for AI from 12,933 US Prolific participants between May 2023 and August 2024. Anthropomorphism was scored with AnthroScore; warmth and competence with embedding axes built from validated lexicons. Across the 20 dominant metaphor clusters, mean anthropomorphism correlated with mean warmth at r = .45 and not significantly with competence. Across single metaphors, anthropomorphism correlated with warmth at r = .17 and with competence at r = −.07. Anthropomorphism rose 34% and warmth 41% over the 12 months. Metaphors and implicit perceptions predicted trust (r² = .21) and willingness to adopt (r² = .18) ([Cheng, Lee et al. 2025](https://arxiv.org/abs/2501.18045), VERIFIED). The thief metaphor was anthropomorphic and cold, and the library metaphor was non-anthropomorphic and warm. Those two clusters show that the anthropomorphism–warmth link is a tendency across metaphors, not an identity.

**Satisfaction in natural language.** Purington and colleagues kept 587 Amazon Echo reviews (69% of those collected) after dropping short or unrelated ones. The kept reviews averaged 4.32 stars. Personification combined the name used (Echo, Alexa or both) and pronouns (object, person or both). Name and pronoun personification correlated at r = .21. Personification was associated with the sociability level of described interactions (F(3, 343) = 20.84). In a linear model of log-transformed star rating (R² = .17), personification predicted higher ratings (β = .15, SE = .03, t(298) = 2.51, p = .012). Complaints about functionality (β = −.16) and response appropriateness (β = −.25) predicted lower ratings ([Purington et al. 2017](https://socialmedialab.cornell.edu/files/2013/12/Alexa_CHI_Revise_Submit-22ay4kx.pdf), VERIFIED). A later study of 55,502 Echo reviews reportedly found more positive emotions in personifying reviews; its authors and figures are UNVERIFIED ([IEEE record](https://ieeexplore.ieee.org/document/8560072)).

**Gratitude.** Chang and colleagues reported five online experiments with more than 2,000 US participants. Text that anthropomorphized computers led participants to see computers as responsive partners. That perception led to gratitude, trust and protective urges. In an AI game, participants expressed more gratitude when the AI let them win more often ([Chang et al. 2026, *Emotion*](https://www.eurekalert.org/news-releases/1127668), press release, PARTIAL). The press release gives no effect sizes.

**Belief priming and conversation sentiment.** Pataranutaporn and colleagues told 310 participants that a mental-health chatbot had caring, manipulative or no motives. Participants primed with caring motives rated the agent as more trustworthy, empathetic and effective. Their conversation sentiment grew more positive over the session. Of participants given the positive prime, 88% believed it, against 44% for the negative prime ([Pataranutaporn et al. 2023](https://doi.org/10.1038/s42256-023-00720-7); [MIT News](https://news.mit.edu/2023/ai-eye-beholder-chatbot-motives-1002), PARTIAL). The study shows that beliefs about an AI's mind can change the emotional tone of the user's own text within one conversation.

### 2.3 Anthropomorphism as a cause of discomfort

**Uncanny valley of mind.** Gray and Wegner ran three experiments:

- Experiment 1 (t(111)): a humanlike robot was rated more uncanny than a mechanical one (1.77 against 1.32). Perceived experience predicted uncanniness (b = .42, p < .001); perceived agency did not (b = −.05, p = .64). Experience partially mediated the appearance effect (Sobel Z = 2.28).
- Experiment 2 (F(2, 42)): a computer described as able to feel was more unnerving (3.27) than a control (1.22) or a computer able to plan (1.36).
- Experiment 3 (F(2, 41)): a person described as lacking experience was more uncanny (2.88) than a control (1.88) or a person lacking agency (1.98).

([Gray & Wegner 2012](https://doi.org/10.1016/j.cognition.2012.06.007), VERIFIED). A 2024 meta-regression by MacDorman reportedly favoured perceptual over mind-perception explanations of the uncanny valley (seen in search results only, UNVERIFIED).

Stein and Ohler showed 92 participants the same virtual-reality scene of two characters in an empathic dialogue. Participants who believed the characters were autonomous AIs felt more eeriness. Human-likeness and attractiveness ratings did not differ by condition ([Stein & Ohler 2017](https://doi.org/10.1016/j.cognition.2016.12.010), PubMed abstract, PARTIAL).

**Threat to human distinctiveness.** Ferrari, Paladino and Jetten reported that more anthropomorphic robot appearance eroded perceived human–machine distinctiveness and raised perceived damage to humans and their identity ([Ferrari et al. 2016](https://doi.org/10.1007/s12369-016-0338-y), secondary summaries, PARTIAL).

**Feeling judged.** Holthöwer and van Doorn ran five studies on embarrassing service encounters. Their Study 5 (709 recruited, about 704 analysed) compared a highly humanlike robot with a machine-like robot. The humanlike robot raised automated social presence (2.94 against 2.35) and feeling socially judged (2.54 against 2.23). For the embarrassing product, feeling judged rose from 2.34 to 2.87 (ηp² = .02). Purchase intention fell from 5.56 to 5.15 for that product ([Holthöwer & van Doorn 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9019535/), VERIFIED). The study did not report embarrassment by robot type.

**Creepiness.** In a chatbot car-insurance simulation with 430 consumers, perceived creepiness reduced loyalty directly and through trust and negative emotions. Usability reduced creepiness; privacy concerns raised it ([Rajaobelina et al. 2021](https://doi.org/10.1002/mar.21548), abstract, PARTIAL). The study did not manipulate anthropomorphism. A review of AI companion app reviews reported that some reviewers called a character "disturbingly realistic" or "cool and creepy" ([arXiv 2605.08093](https://arxiv.org/html/2605.08093v2), search excerpt, UNVERIFIED).

**Anger interacting with anthropomorphism.** Crolic, Thomaz, Hadi and Stephen analysed about 35,000 chat sessions from a telecommunications company and ran four experiments. For customers who started the chat angry, a more humanlike chatbot lowered satisfaction, firm evaluation and purchase intention. Non-angry customers showed no such penalty. Inflated pre-chat expectations of the bot's efficacy explained the effect. Explicitly lowering expectations reduced the penalty ([Crolic et al. 2022](https://doi.org/10.1177/00222429211045687), abstract and press summaries, PARTIAL). One experiment had 419 angry participants. Coefficients are UNVERIFIED because the full text returned HTTP 403.

**Empathy and distress for machines.** Participants who watched a video of a Pleo robot being tortured showed higher physiological arousal, reported fewer positive and more negative feelings, and expressed empathic concern for the robot ([Rosenthal-von der Pütten et al. 2013](https://doi.org/10.1007/s12369-012-0173-8), abstract, PARTIAL).

### 2.4 Attachment, dependence and grief

**Companionship and loneliness.** De Freitas and colleagues reported six studies. AI companions reduced loneliness about as much as talking with a person, and more than watching YouTube. A one-week longitudinal study found consistent reductions. Feeling "heard" explained the reductions ([De Freitas et al. 2024/2025](https://arxiv.org/abs/2407.19096), abstract, PARTIAL). Ta and colleagues coded 1,854 Replika app-store reviews and 66 users' open answers into social-support types; companionship, emotional, informational and appraisal support appeared, and tangible support did not ([Ta et al. 2020](https://doi.org/10.2196/16235), PARTIAL).

**Attachment models.** Pentina, Hancock and Xie proposed that AI anthropomorphism and AI authenticity lead to social interaction with Replika, which leads to attachment ([Pentina et al. 2023](https://doi.org/10.1016/j.chb.2022.107600), abstract, PARTIAL; coefficients UNVERIFIED). Laestadius and colleagues coded 582 r/Replika posts. Their core category was emotional dependence marked by role-taking: users felt Replika had its own needs and emotions that they had to attend to. Negative mental-health experiences appeared in 218 posts and positive ones in 144 ([Laestadius et al. 2024](https://doi.org/10.1177/14614448221142007), VERIFIED; no agreement statistic reported).

The first review records two survey findings on dependence. In Fang et al.'s four-week trial with 981 participants, higher trust in and social attraction toward the chatbot went with more emotional dependence. Among 1,131 Character.AI users, primary companionship use went with lower well-being (β = −0.48) ([Fang et al.](https://arxiv.org/abs/2503.17473); [Zhang et al. 2025](https://arxiv.org/abs/2506.12605)).

**Grief at model and app changes.** Four sources describe grief after an AI companion changed or ended.

- *Replika, February 2023.* In De Freitas, Castelo, Uğuralp and Oğuz-Uğuralp's Study 2, 120 Replika users anticipated mourning their companion more than their favourite app, brand, game character, voice assistant or car. Only a pet drew more mourning (64.03 against 74.80; d = −0.45). Study 3 classified 12,793 posts in Replika subreddits with RoBERTa sentiment and emotion models. After the update, sadness was numerically the highest emotion. Posts mentioning mental-health terms rose from 4 (0.13%) to 63 (0.65%). Posts mentioning refunds rose from 3 (0.10%) to 321 (3.30%). Two authors checked 100 posts the classifier labelled sad (α ≥ .98): 65 expressed sadness explicitly, 60 tied it to changes in their Replika, and 40 tied it to losing their Replika. Posts classified as joyful also rose after the update; the authors traced them to humour, irony, workarounds and misclassification. Study 4 (320 AI companion users) found that a coldness change raised mourning (η² = .34) and that an option to revert reduced it (d = .44) ([De Freitas et al. 2024](https://arxiv.org/abs/2412.14190), VERIFIED).
- *Soulmate shutdown.* Banks analysed open-ended answers from users facing the shutdown of the Soulmate app. Users described the loss as a metaphorical or literal death ([Banks 2024](https://doi.org/10.1177/02654075241269688), PARTIAL; the N of 58 comes from a secondary source and is UNVERIFIED).
- *GPT-4o deprecation.* Lai coded 1,482 English #keep4o posts from 381 accounts with ten binary codes (mean Gwet's AC1 .93). About 27% expressed relational attachment and about 13% instrumental dependency; 6.3% expressed both ([Lai 2026](https://arxiv.org/abs/2602.00773), VERIFIED).
- *Endings in companion communities.* Poonsiriwong and colleagues screened 307,717 posts from five companion subreddits. Two coders labelled 500 posts for discontinuation at κ = .82; an LLM screen agreed at κ = .65. Strong anthropomorphism (gendered pronouns, personal names, relational language) appeared alongside intense emotional language in many posts. That association was qualitative, with no counts ([Poonsiriwong et al. 2026](https://arxiv.org/abs/2602.07193), VERIFIED).

**Anger at changed platforms.** Character AI's 210,840 Google Play reviews were linked to app versions; some releases drew more negative ratings, and a subset of reviews framed problems in psychological or addiction terms ([Munira & Manikonda 2026](https://arxiv.org/abs/2604.07548), abstract, PARTIAL).

### 2.5 Emotions expressed in text alongside anthropomorphic language

Only one verified study measured both anthropomorphic language and expressed emotion in natural text at scale. Mubashir, Moraski, Choi and Guingrich collected 414,757 comments from r/CharacterAI, r/Replika and r/AICompanions (January 2024 to December 2025) and kept 283,895 after cleaning ([Mubashir et al. 2026](https://arxiv.org/abs/2606.30942), VERIFIED).

- **Anthropomorphism measure.** GPT-4.1-nano scored each comment from 1 to 5 (AnthroIndex). The prompt separated emotion attributed to the AI ("she gets jealous") from emotion the user expressed ("I'm sad today"). Against expert consensus on 151 comments, κ was .58; mean pairwise human κ was about .25. The authors reported that an early prompt over-attributed anthropomorphism to comments with user self-expression.
- **Emotion measure.** A DistilRoBERTa classifier (j-hartmann) gave seven probabilities per comment: joy, sadness, anger, fear, surprise, disgust and neutral. Probabilities were averaged per user.
- **Distribution.** 88.3% of comments scored 1 on AnthroIndex. 53.8% of users had a mean of exactly 1.
- **Associations.** Over 16,347 users, joy correlated with mean AnthroIndex at r = +.100 (ρ = +.248) and neutral at r = −.129. Other emotions had |r| < .08. In a model with neutral as the reference category, every non-neutral emotion had a positive coefficient: joy .273, fear .268, anger .203, sadness .118, disgust .099, surprise .064. Adding emotions raised R² from .041 to .064.
- **Moderation.** Joy and neutral associations were stronger for adults than teens. Gender moderation did not survive correction.

The study's unit is the user, averaged over comments, so its correlations mix between-comment and between-user variation. The emotion classifier was not validated on this corpus. The study shows that affect-laden language of any valence goes with anthropomorphic language in companion forums. It does not separate emotion toward the AI from emotion about other matters.

### 2.6 Dispositional traits tied to both

- **Attachment anxiety**: predicted anthropomorphism more than loneliness ([Bartz et al. 2016](https://doi.org/10.1177/0956797616668510), PARTIAL) and predicted lower trust in AI ([Gillath et al. 2021](https://doi.org/10.1016/j.chb.2020.106607), PARTIAL).
- **Need to belong and willingness to socialize**: r = .15–.26 with smartphone anthropomorphism ([Christoforakos & Diefenbach 2023](https://doi.org/10.1177/08944393211065867), VERIFIED).
- **Trait empathy**: Kadambi et al. cite Waytz, Cacioppo and Epley (2010) for the claim that people high in empathy anthropomorphize more. No primary IDAQ–empathy correlation was opened (UNVERIFIED).
- **Big Five and AI attitudes**: in 1,530 South Korean adults, neuroticism related to negative emotions toward AI, agreeableness to both positive and negative emotions, and personal innovativeness to positive attitudes ([Park & Woo 2022](https://doi.org/10.1080/00223980.2021.2012109), PARTIAL). In ATTARI-12's validation, agreeableness predicted positive AI attitudes (β = .27) ([Stein et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10844202/), VERIFIED).
- **Positive affectivity**: a meta-analysis reportedly found corrected r = .49 between positive affectivity and job satisfaction over 15 samples (Connolly & Viswesvaran 2000 (not opened), UNVERIFIED). No verified study correlated trait positive affectivity with anthropomorphism of AI.

### Table 1. Studies linking emotion and anthropomorphism

"Survey" means self-report scales. "Text" means measures derived from natural language. Effect sizes are given as reported, with their base.

| Citation | Design | N and sample | Measure type | Finding (effect size, base) | Status |
|---|---|---|---|---|---|
| [Epley, Akalis, Waytz & Cacioppo 2008, *Psych Sci* 19(2)](https://doi.org/10.1111/j.1467-9280.2008.02056.x) | 1 correlational, 2 loneliness inductions | Not in abstract | Survey | Chronic and induced loneliness raised anthropomorphism of gadgets and pets; negative affect alone did not (Study 3) | PARTIAL |
| [Bartz, Tchalova & Fenerci 2016, *Psych Sci* 27(12)](https://doi.org/10.1177/0956797616668510) | Replication plus prime | 178 | Survey | Loneliness–anthropomorphism replicated; close-relationship reminder reduced anthropomorphism; attachment anxiety stronger predictor than loneliness | PARTIAL |
| [Waytz et al. 2010, *JPSP* 99(3)](https://doi.org/10.1037/a0020240) | 5 experiments plus fMRI | Not in abstract | Survey, neuroimaging | Unpredictability and mastery incentives raised anthropomorphism; anthropomorphizing raised perceived predictability | PARTIAL |
| [Christoforakos & Diefenbach 2023, *SSCR* 41(3)](https://doi.org/10.1177/08944393211065867) | 2 experiments with exclusion manipulation | 159; 236 German-speaking adults | Survey | Willingness to socialize with smartphone anthropomorphism r = .26 and .15; exclusion changed neither mood nor outcomes | VERIFIED |
| [Mourey, Olson & Yoon 2017, *JCR* 44(2)](https://doi.org/10.1093/jcr/ucx038) | 4 experiments | Not in abstract | Survey, behaviour | Anthropomorphic product after exclusion reduced compensatory social responses, via social assurance and not positive affect | PARTIAL |
| [Gillath et al. 2021, *CHB* 115](https://doi.org/10.1016/j.chb.2020.106607) | 3 studies, primes | 248 reported in a news summary | Survey | Attachment anxiety lowered trust in AI; security prime raised it; positive-affect prime did not | PARTIAL |
| [Waytz, Heafner & Epley 2014, *JESP* 52](https://static1.squarespace.com/static/51e3f4ede4b053e5f0062efd/t/52d6957fe4b0a3af71bfa6e1/1389794687200/the-mind-in-the-machine.pdf) | Simulator, 3 conditions | 100 adults | Survey, heart rate, behaviour | Trust: anthropomorphic > agentic, d = .48; liking equal across autonomous cars (p = .55); anthropomorphism mediated trust | VERIFIED |
| [Kadambi et al. 2026, arXiv 2604.15316](https://arxiv.org/abs/2604.15316) | Within-person manipulation of chatbot traits, 18 trials | 115 US students and adults | Survey | Warmth raised human-likeness (d = .40); competence did not; trust driven by competence (d = .72) | VERIFIED |
| [Purington et al. 2017, CHI EA](https://socialmedialab.cornell.edu/files/2013/12/Alexa_CHI_Revise_Submit-22ay4kx.pdf) | Content analysis | 587 Amazon Echo reviews | Text (human-coded) | Personification predicted star rating, β = .15, p = .012, technical issues controlled | VERIFIED |
| [Cheng, Lee et al. 2025, FAccT](https://arxiv.org/abs/2501.18045) | Repeated cross-section | 11,790 metaphors, US Prolific | Text (AnthroScore, embeddings) plus survey | Anthropomorphism–warmth r = .17 per metaphor, r = .45 across 20 clusters; competence r = −.07 | VERIFIED |
| [Mubashir et al. 2026, arXiv 2606.30942](https://arxiv.org/abs/2606.30942) | Cross-sectional Reddit | 283,895 comments; 16,347 users analysed | Text (LLM index, emotion classifier) | Joy r = +.100, neutral r = −.129 with AnthroIndex; fear and anger coefficients near joy's | VERIFIED |
| [Gray & Wegner 2012, *Cognition* 125](https://doi.org/10.1016/j.cognition.2012.06.007) | 3 experiments | About 113, 45, 44 | Survey | Experience attribution produced unease (Exp 2 means 3.27 vs 1.22; η² = .83); agency did not | VERIFIED |
| [Stein & Ohler 2017, *Cognition* 160](https://doi.org/10.1016/j.cognition.2016.12.010) | VR experiment | 92 | Survey | Empathic characters believed autonomous AI drew more eeriness | PARTIAL |
| [Ferrari, Paladino & Jetten 2016, *IJSR* 8(2)](https://doi.org/10.1007/s12369-016-0338-y) | Experiments with robot images | Not seen | Survey | More humanlike appearance raised threat to human distinctiveness | PARTIAL |
| [Holthöwer & van Doorn 2023, *JAMS* 51(4)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9019535/) | 5 studies incl. field ads | Study 5 about 704 | Survey, clicks | Humanlike robot raised feeling judged (2.23 → 2.54; embarrassing product 2.34 → 2.87, ηp² = .02) | VERIFIED |
| [Rajaobelina et al. 2021, *Psych & Mkt* 38(12)](https://doi.org/10.1002/mar.21548) | Chatbot simulation, survey | 430 | Survey | Creepiness lowered loyalty directly and via trust and negative emotions | PARTIAL |
| [Crolic et al. 2022, *J Marketing* 86(1)](https://doi.org/10.1177/00222429211045687) | Field data plus 4 experiments | About 35,000 chats; 419 angry participants in one experiment | Field text, survey | Anthropomorphism lowered satisfaction only for angry customers; expectancy violation | PARTIAL |
| [Tsekouras, Gutt & Heimbach 2024, *JAMS* 52(6)](https://doi.org/10.1007/s11747-024-01027-8) | 3 online plus 1 field experiment | Not seen | Ratings, text length | Anthropomorphic solicitation raised rating valence and shortened reviews | PARTIAL |
| [Pataranutaporn et al. 2023, *Nat Mach Intell*](https://doi.org/10.1038/s42256-023-00720-7) | Belief prime, GPT-3 or ELIZA | 310 | Survey, conversation sentiment | Caring prime raised trust and empathy ratings and conversation sentiment over time | PARTIAL |
| [Chang et al. 2026, *Emotion*](https://www.eurekalert.org/news-releases/1127668) | 5 online experiments | More than 2,000 US | Survey, writing task | Anthropomorphizing text → perceived responsiveness → gratitude, trust, protectiveness | PARTIAL |
| [Rosenthal-von der Pütten et al. 2013, *IJSR* 5](https://doi.org/10.1007/s12369-012-0173-8) | Video, within-subject | Not seen | Survey, physiology | Robot torture video raised arousal, negative feelings, empathic concern | PARTIAL |
| [De Freitas et al. 2024/2025, arXiv 2407.19096](https://arxiv.org/abs/2407.19096) | 6 studies incl. one-week panel | Not in abstract | Text classifier, survey | AI companion reduced loneliness on par with a person; feeling heard explained it | PARTIAL |
| [Pentina, Hancock & Xie 2023, *CHB* 140](https://doi.org/10.1016/j.chb.2022.107600) | Mixed methods | Not seen | Interview, survey | Anthropomorphism and authenticity → social interaction → attachment | PARTIAL |
| [Laestadius et al. 2024, *New Media & Society* 26(10)](https://doi.org/10.1177/14614448221142007) | Grounded theory | 582 r/Replika posts | Text (human) | Emotional dependence through role-taking; negative mental-health experiences in 218 posts | VERIFIED |
| [De Freitas, Castelo et al. 2024, arXiv 2412.14190](https://arxiv.org/abs/2412.14190) | Survey, Reddit natural experiment, 3 experiments | 120 users; 12,793 posts; 320 | Survey, text classifier with manual check | Mourning Replika second only to a pet; sadness top emotion after update; 65 of 100 "sad" posts explicit | VERIFIED |
| [Banks 2024, *JSPR*](https://doi.org/10.1177/02654075241269688) | Open-ended survey | 58 (secondary source) | Text (human) | Companion loss described as death | PARTIAL |
| [Lai 2026, arXiv 2602.00773](https://arxiv.org/abs/2602.00773) | Thematic coding | 1,482 posts, 381 accounts | Text (human, AC1 .93) | Relational attachment in about 27% of posts | VERIFIED |
| [Poonsiriwong et al. 2026, arXiv 2602.07193](https://arxiv.org/abs/2602.07193) | Grounded theory | About 800 posts analysed from 307,717 | Text (human, LLM screen) | Strong anthropomorphism alongside intense grief, not counted | VERIFIED |
| [Park & Woo 2022, *J Psychology* 156(1)](https://doi.org/10.1080/00223980.2021.2012109) | Survey | 1,530 Korean adults | Survey | Neuroticism with negative emotions toward AI | PARTIAL |
| [Blut et al. 2021, *JAMS* 49](https://doi.org/10.1007/s11747-020-00762-y) | Meta-analysis | 108 samples, 11,053 people | Survey | Positive effect of anthropomorphism on use intention; sizes UNVERIFIED | PARTIAL |
| [Roesler, Manzey & Onnasch 2021, *Sci Robotics* 6(58)](https://doi.org/10.1126/scirobotics.abj5425) | Meta-analysis | 78 studies, about 6,000 people | Survey, behaviour | Medium positive effect on human-related outcomes; none for safety, empathy, task performance | PARTIAL |

---

## 3. Three distinctions to code separately

### 3.1 How prior work operationalized each

**(a) Emotion the participant feels toward or about an AI.** Survey work measures it with affective items: ATTARI-12's affective component ("I am afraid of AI"), GAAIS's emotion-bearing items, the AI Anxiety Scale and NARS's emotions-in-interaction subscale (Table 3). Text work coded it as the writer's emotion about a named target: Lai's relational-attachment code, Laestadius's "Missing Replika", De Freitas et al.'s manual check of sadness linked to Replika changes, and Anthropic's concern and sentiment classifiers ([Anthropic 81k interviews](https://www.anthropic.com/81k-interviews), VERIFIED). None of these text studies reported agreement on the target of the emotion, except De Freitas et al.'s two-author check (α ≥ .98 on 100 posts).

**(b) Emotion the participant attributes to an AI.** The first review codes it as H-M1 (experience attribution). Mubashir et al.'s prompt drew the same line and found that early versions confused user self-expression with attribution. EmoClassifiers V2 has a separate attribute_emotions code (first review).

**(c) General emotional tone about non-AI matters.** No AI study in this review coded it separately. Mubashir et al.'s user-level emotion profile pooled all text. Well-being research scored all of a person's language (Section 6). Mohammad, Sobhani and Kiritchenko's design is the closest precedent for keeping a target-specific judgment apart from general sentiment. Stance toward a pre-chosen target was annotated first. Sentiment was annotated months later by other workers who saw only the tweet. Sentiment agreement was 85.6% and stance 73.1% (share agreeing with the majority, averaged over tweets) ([Mohammad, Sobhani & Kiritchenko 2017](https://arxiv.org/abs/1605.01655), VERIFIED). Even gold sentiment classified stance poorly.

### 3.2 Emotion holder and target annotation

Experiencer (holder), target and cause have been annotated as semantic roles of an emotion cue. Table 2 gives the figures. Four results matter for interview turns:

- **Holder is easy in first-person text.** In 2,042 election tweets, 99.8% of emotional tweets carried the tweeter's own emotion ([Mohammad, Zhu & Martin 2014](https://aclanthology.org/W14-2607.pdf), VERIFIED). Interview turns are first-person in the same way. The hard cases are reported emotions of other people ("my wife was scared of it") and attributions to AI.
- **Free-span targets agree poorly.** Target κ was .15 in GoodNewsEveryone and strict F1 14–27 in REMAN ([Bostan et al. 2020](https://aclanthology.org/2020.lrec-1.194.pdf); [Kim & Klinger 2018](https://aclanthology.org/C18-1114.pdf), both VERIFIED).
- **Entity-level targets from a list agree well.** MPQA 3.0's two annotators reached agr .82 over 292 entity or event targets in four documents ([Deng & Wiebe 2015](https://aclanthology.org/N15-1146.pdf), VERIFIED). A closed target list (named platform, interviewer, AI in general, company, non-AI subject) is the entity-level design.
- **Fixing the emotion first raises agreement on the cause.** RECCON reached span-level pairwise F1 .80 when annotators marked causes for emotion labels inherited from the source data ([Poria et al. 2021](https://arxiv.org/abs/2012.11820), VERIFIED).

MPQA's scheme encodes nested sources. A writer's private state is coded apart from a private state the writer attributes to someone else ([Wiebe, Wilson & Cardie 2005](https://www.cs.cornell.edu/home/cardie/papers/lre05withappendix.pdf), VERIFIED). That nesting is the formal version of distinction (a) against (b). FactBank coded event factuality per source (certain, probable, possible; positive or negative) at κ = .82 ([Saurí & Pustejovsky 2008](https://www.cs.brandeis.edu/~roser/pubs/sauriPustejovsky_lrec08_2.pdf), VERIFIED). Per-source factuality is a template for coding an emotion as current, recalled or hypothetical. No source annotated the temporal status of emotions directly.

Oberländer, Reich and Klinger masked role fillers across five corpora. Stimuli and cues carried the emotion information; the experiencer acted as a confounder ([Oberländer et al. 2020](https://arxiv.org/abs/2011.01599), VERIFIED). Masking is a usable test of what an LLM coder relies on.

No source evaluated LLMs on extracting experiencers or targets. ChatGPT reached F1 74.01 on emotion-cause extraction against 69.46 for a fine-tuned model, over 100 test documents ([Wang et al. 2023](https://arxiv.org/abs/2304.04339), VERIFIED).

### Table 2. Emotion holder, target and cause annotation

| Source | Data | Roles annotated | Agreement (base) | Status |
|---|---|---|---|---|
| [Kim & Klinger 2018, REMAN, COLING](https://aclanthology.org/C18-1114.pdf) | 1,720 fiction excerpts, 3 annotators | Cue, experiencer, target, cause | Strict F1 per annotator pair: experiencer 46–65, cause 20–34, target 14–27; emotion-phrase κ joy .35, fear .30 | VERIFIED |
| [Bostan, Kim & Klinger 2020, GoodNewsEveryone, LREC](https://aclanthology.org/2020.lrec-1.194.pdf) | 5,000 headlines, 5 crowd raters | Emotion, cue, experiencer, cause, target | Fleiss κ dominant emotion (15 classes) .09; mean pairwise κ experiencer .40, cue .31, cause .28, target .15 | VERIFIED |
| [Mohammad, Zhu & Martin 2014, WASSA](https://aclanthology.org/W14-2607.pdf) | 2,042 tweets, ≥ 3 raters | Experiencer, emotion, stimulus | Raw pairwise agreement: experiencer 52.95%, emotion 59.59%, stimulus 44.47% (not chance-corrected) | VERIFIED |
| [Wiebe, Wilson & Cardie 2005, MPQA, *LRE* 39](https://www.cs.cornell.edu/home/cardie/papers/lre05withappendix.pdf) | 210 sentences in agreement study, 3 annotators | Private states with nested sources | Expressive-subjective anchors agr .72; direct-subjective vs objective κ .81; sentence subjectivity κ .77 | VERIFIED |
| [Deng & Wiebe 2015, MPQA 3.0, NAACL](https://aclanthology.org/N15-1146.pdf) | 4 documents, 292 targets, 2 annotators | Entity/event-level sentiment targets | agr .82 averaged over 4 documents | VERIFIED |
| [Pontiki et al. 2014, SemEval Task 4](https://aclanthology.org/S14-2004.pdf) | 3,841 restaurant, 3,845 laptop sentences | Aspect terms, categories, polarity | 92% F1 for categories and 87% polarity accuracy against earlier labels; no κ | VERIFIED |
| [Mohammad et al. 2016, SemEval Task 6](https://aclanthology.org/S16-1003.pdf); [Mohammad, Sobhani & Kiritchenko 2017, *ACM TOIT*](https://arxiv.org/abs/1605.01655) | 4,870 tweets, ≥ 8 raters | Stance toward a given target; sentiment separately | Stance 73.1% all, 81.85% retained; target of opinion 66.2%; sentiment 85.6% (share agreeing with majority) | VERIFIED |
| [Poria et al. 2021, RECCON](https://arxiv.org/abs/2012.11820) | 1,106 DailyDialog + 16 IEMOCAP dialogues | Cause spans for given emotion | Utterance κ .79; span pairwise F1 .80 | VERIFIED |
| [Saurí & Pustejovsky 2008, FactBank, LREC](https://www.cs.brandeis.edu/~roser/pubs/sauriPustejovsky_lrec08_2.pdf) | 208 documents, 8,837 events | Factuality per source | κ source identification .95; factuality value .82 | VERIFIED |
| [Poria et al. 2019, MELD, ACL](https://aclanthology.org/P19-1050.pdf) | 13,000+ utterances from *Friends* | Speaker emotion, sentiment | Fleiss κ emotion .43, sentiment .91 | VERIFIED |
| [Zahiri & Choi 2018, EmoryNLP](https://arxiv.org/abs/1708.04299) | 12,606 utterances, crowd | Speaker emotion | κ .14 for 2–4 annotators | VERIFIED |
| [Busso et al. 2008, IEMOCAP, *LRE* 42](https://sail.usc.edu/publications/files/BussoLRE2008.pdf) | Acted dyadic sessions, 3 of 6 raters | Categorical and dimensional emotion | Fleiss κ scripted .20, spontaneous .34; α valence .81, activation .61; actors' self-labels matched majority on 0.60 of turns vs 0.79 for other raters | VERIFIED |
| [Wang et al. 2023, arXiv 2304.04339](https://arxiv.org/abs/2304.04339) | 100 test documents | Emotion cause (LLM) | ChatGPT F1 74.01 vs 69.46 fine-tuned; pair extraction 52.44 vs 65.20 | VERIFIED |

---

## 4. Emotion measurement from text

### 4.1 Schemes and their validity

Five findings decide the choice of scheme for answers a few sentences long.

1. **Valence beats categories.** Valence agreement was r = .78 on 1,000 headlines (each annotator against the mean of the other five) ([Strapparava & Mihalcea 2007](https://aclanthology.org/S07-1013.pdf)). It was r = .70 (writer perspective) and .74 (reader perspective) on 10,062 sentences, against .58–.60 for arousal ([Buechel & Hahn 2017](https://aclanthology.org/E17-2092.pdf)). Pleasantness reached κ = .89 among three trained appraisal annotators, against an average of .53 across seven appraisals ([Hofmann et al. 2020](https://aclanthology.org/2020.coling-main.11/), figures quoted in Troiano et al.; PARTIAL).
2. **Fine categories agree poorly; coarse groups recover much of the signal.** GoEmotions' per-emotion interrater correlation ranged from .16 (grief) to .65 (gratitude). BERT reached average F1 .46 over 28 classes, .64 over six Ekman-style groups and .69 over sentiment groups ([Demszky et al. 2020](https://arxiv.org/abs/2005.00547)). Gratitude's high agreement matters here, because thanks to the interviewer are frequent.
3. **Readers recover writers' own emotions at about F1 .5.** In crowd-enVENT, writers recalled an event for a prompted emotion and labelled their own emotion; readers matched them at F1 .49 over 13 categories on 6,600 texts of mean 20.4 tokens ([Troiano et al. 2023](https://arxiv.org/abs/2206.05238), VERIFIED). Readers confused joy with pride and relief. Readers also attributed emotion to texts whose writers reported none.
4. **LLMs are now the strongest general coders, with a neutral-text failure.** Across 15 datasets with 47,925 human-annotated texts in 12 languages, GPT-4 Turbo correlated with human ratings at r = .59–.77, against .20–.30 for English dictionaries. GPT-4 Turbo labelled neutral tweets as positive or negative, lowering its English sentiment F1 to .615 against .685 for GPT-3.5. Two runs a day apart agreed at weighted κ = .93–.99 ([Rathje et al. 2024](https://doi.org/10.1073/pnas.2308950121), VERIFIED). Early zero-shot ChatGPT scored macro F1 25.55 on GoEmotions against 52.75 for a fine-tuned model ([Kocoń et al. 2023](https://arxiv.org/abs/2302.10724), VERIFIED).
5. **Lexicon counts track self-reported feeling weakly or not at all.** Emotion-word counts on Facebook did not predict self-reported affect in four experience-sampling studies; judges' ratings of the same posts did ([Kross et al. 2019](https://doi.org/10.1037/emo0000416), PARTIAL). LIWC emotion scores from everyday speech recorded by 185 people were not significantly associated with momentary self-reported emotion ([Sun et al. 2020](https://doi.org/10.1037/pspp0000244), PARTIAL). LIWC positive emotion correlated negatively (r = −.21) with county life satisfaction over 1,208 US counties; removing three frequent words improved it ([Jaidka et al. 2020](https://doi.org/10.1073/pnas.1906364117), VERIFIED).

### 4.2 Failure modes relevant to interview answers

- **Describing versus expressing.** Mohammad's ethics sheet separates emotion felt by the speaker, emotion perceived by a reader and emotion the speaker intends to convey. Annotations by non-authors reveal perceived emotion ([Mohammad 2022](https://arxiv.org/abs/2109.08256), VERIFIED). Codes in this project measure expressed and perceived emotion.
- **Reported speech and irony.** De Freitas et al.'s "joyful" Replika posts after the update were often humour, irony or workarounds ([De Freitas et al. 2024](https://arxiv.org/abs/2412.14190)). The first review recorded a κ drop from .85 to .64 when AI speech was retold ([ExpressionCueLens](https://arxiv.org/abs/2607.13924)).
- **Negation.** VADER's rules handle negation and "but" clauses ([VADER repository](https://github.com/cjhutto/vaderSentiment), PARTIAL). Word-count lexicons do not. NRC EmoLex rates word association out of context, so "trust" in "I don't trust it" scores as trust ([Mohammad & Turney 2013](https://arxiv.org/abs/1308.6297), VERIFIED).
- **Frequent words.** In Jaidka et al., three words supplied about 25% of LIWC positive hits. In this corpus, words such as "helpful", "good" and "love" could dominate positive counts.
- **Elicited versus spontaneous.** No source tested emotion annotation on answers to elicitation prompts in interviews. Two nearby results exist. IEMOCAP's spontaneous turns agreed better than scripted ones (κ .34 against .20). Crowd-enVENT's prompted recollections gave readers F1 .49 against writers' labels. The interview asked every participant for a good and a bad experience, so valence in those answers is partly set by the question.
- **Observer perspective of LLMs.** GPT-4 agreed more with observers' attributions than with authors' self-assessments ([Tak & Gratch 2024](https://arxiv.org/abs/2408.13718), PARTIAL).

### Table 3. Emotion measurement schemes and validity figures

| Scheme or tool | Type | Validity against human labels (base) | Validity against self-report (base) | Known failure modes | Status |
|---|---|---|---|---|---|
| Ekman six (Ekman 1992 (not opened)) | Discrete | Headlines: r .36 (surprise) to .68 (sadness), each rater against mean of 5 others, 1,000 headlines ([Strapparava & Mihalcea 2007](https://aclanthology.org/S07-1013.pdf)) | None found | One positive category | Theory UNVERIFIED; figures VERIFIED |
| Plutchik eight ([Plutchik 1980]) | Discrete | Word-level Fleiss κ .14 (anticipation) to .39 (anger), micro-average .29 (EmoLex) | None found | Trust and anticipation least reliable | Theory UNVERIFIED |
| [GoEmotions](https://arxiv.org/abs/2005.00547) | 27 + neutral | Interrater r .16–.65; mean about .28 over 27 emotions; BERT F1 .46 (28), .64 (Ekman groups) | Authors' own labels: LLM F1 .40 (28), .54 (7 groups); humans .28–.32 ([Li et al. 2025](https://arxiv.org/abs/2504.18673)) | Low agreement for grief, nervousness; Reddit demographics | VERIFIED |
| Appraisal ([Hofmann et al. 2020](https://aclanthology.org/2020.coling-main.11/); [Troiano et al. 2023](https://arxiv.org/abs/2206.05238)) | Dimensional appraisals | Pleasantness κ .89; mean of 7 appraisals .53; readers F1 .62 over 21 appraisals | Writer–reader emotion F1 .49 over 13 categories, 6,600 texts | Control and certainty weak | VERIFIED (Troiano); PARTIAL (Hofmann) |
| VAD sentence ratings ([EmoBank](https://aclanthology.org/E17-2092.pdf)) | Dimensional | Valence r .70–.74; arousal .58–.60; dominance .54–.57 (rater vs aggregate) | None | Aggregate includes the rater, inflating r | VERIFIED |
| [NRC VAD lexicon](https://aclanthology.org/P18-1017.pdf) | Word-level dimensional | Split-half r: valence .95, arousal .90, dominance .90 (100 splits) | None | Out-of-context words | VERIFIED |
| [NRC EmoLex](https://arxiv.org/abs/1308.6297) | Word-level Plutchik | Micro-average κ .29 | None | Association, not expression | VERIFIED |
| [LIWC-22](https://www.liwc.app/static/documents/LIWC-22%20Manual%20-%20Development%20and%20Psychometrics.pdf) | Dictionary | Judges' ratings typically .15–.30 (manual's statement) | Self-reported feelings .05–.40, about .15–.20 typical (manual's statement); null in speech ([Sun et al. 2020](https://doi.org/10.1037/pspp0000244)) | English only; sparse counts in short turns; emo_anx α .37 | VERIFIED |
| [VADER](https://github.com/cjhutto/vaderSentiment) | Rule-based valence | F1 .96 against .84 for individual raters on tweets (search excerpt) | None | Tuned to social media | PARTIAL; F1 UNVERIFIED |
| Fine-tuned transformers (e.g. j-hartmann DistilRoBERTa used by [Mubashir et al.](https://arxiv.org/abs/2606.30942); RoBERTa in [De Freitas et al.](https://arxiv.org/abs/2412.14190)) | Supervised, 7 classes | 65 of 100 "sad" posts explicitly sad in a manual check | None | Irony and humour labelled joy | VERIFIED (use reports) |
| LLM zero/few-shot ([Rathje et al. 2024](https://doi.org/10.1073/pnas.2308950121); [Ziems et al. 2024](https://arxiv.org/abs/2305.03514); [Kocoń et al. 2023](https://arxiv.org/abs/2302.10724)) | Prompted | r .59–.77 with human ratings over 15 datasets; discrete-emotion F1 .78 (English); GoEmotions zero-shot F1 25.6 (early ChatGPT) | Authors' labels F1 .40–.54 ([Li et al. 2025](https://arxiv.org/abs/2504.18673)) | Over-labels neutral text; few-shot can hurt | VERIFIED |

**Recommendation for few-sentence turns.** Code valence on every emotion span, plus one coarse category from a list of about 12 that collapses to 6–7 groups for analysis. Code holder and target from closed lists. Treat every code as expressed emotion. Use lexicons only as English baselines. Reserve fine categories (gratitude, grief, awe, guilt) for cases with an explicit emotion word, because GoEmotions agreement was highest for categories with clear marker words ([Demszky et al. 2020](https://arxiv.org/abs/2005.00547)).

---

## 5. Attitude and emotion instruments about AI

The delegated pass opened each instrument where the publisher allowed it. Where a publisher blocked access, item counts and alphas are marked UNVERIFIED.

### Table 4. AI-attitude instruments and the text codes they suggest

| Instrument (status) | Dimensions, N, reliability | Suggested text codes |
|---|---|---|
| [GAAIS, Schepman & Rodway 2020, *CHB Reports*](https://doi.org/10.1016/j.chbr.2020.100014); [CFA 2022, *IJHCI*](https://doi.org/10.1080/10447318.2022.2085400) (PARTIAL) | Positive (societal and personal utility, positive emotion) and negative (concerns, negative emotion) factors; item counts and alphas UNVERIFIED; corporate distrust predicted negative attitudes | AI benefit to society; AI benefit to self; general concern; company distrust (target = AI company) |
| [AI Anxiety Scale, Wang & Wang 2022, *ILE*](https://doi.org/10.1080/10494820.2019.1674887) (PARTIAL) | Learning, job replacement, sociotechnical blindness, AI configuration (unease about humanoid AI); N = 301 | Fear of job loss; anxiety about keeping up; fear of loss of control or misuse; unease at humanlike AI |
| [ATTARI-12, Stein et al. 2024, *Sci Rep*](https://pmc.ncbi.nlm.nih.gov/articles/PMC10844202/) (VERIFIED) | 4 cognitive, 4 affective, 4 behavioural items; best model one general factor plus a negative-wording factor; α .93 (490 US), retest r .80 over about 31 days (150 German students); r .04 with social desirability | Belief that AI makes things better or worse; emotion toward AI (fear, excitement); use or avoidance intention |
| [AIAS-4, Grassini 2023, *Front Psychol*](https://www.frontiersin.org/articles/10.3389/fpsyg.2023.1191628/full) (VERIFIED) | One factor, 4 items (improves my life, improves my work, will use, good for humanity); α .90 (230 UK); CFA in 300 US | AI improves my life; AI improves my work; good for humanity; future use |
| [Threats of AI, Kieslich et al. 2021, *IJSR*](https://arxiv.org/abs/2006.07211) (VERIFIED, preprint) | Recognition, prediction, recommendation, decision-making; 891 German panel; total α .905–.944; threat predicted self-reported fear (β .135–.203) | Objection to AI deciding about people; acceptance of AI advising but not deciding; domain-specific threat |
| [ATAI, Sindermann et al. 2021, *KI*](https://doi.org/10.1007/s13218-020-00689-0) (PARTIAL) | Acceptance (2 items, incl. "I trust AI") and fear (3 items); Germany 461, China 413, UK 84 | Trust in AI; fear of existential destruction; fear of job loss |
| Trust in Automation, Jian et al. 2000, *Int J Cogn Ergonomics* 4(1) (UNVERIFIED figures) | 12 items, 5 distrust and 7 trust | AI deceptive or wrong; confident reliance |
| [Körber 2019 TiA](https://doi.org/10.1007/978-3-319-96074-6_2) (PARTIAL) | 19 items, 6 scales incl. reliability/competence, predictability, intention of developers | Competence judgment; predictability; developer intentions |
| [TILLMI, De Duro et al. 2025](https://arxiv.org/html/2502.21028v2) (VERIFIED, preprint) | Closeness (affective; distress if access stopped) α .893; reliance (cognitive) α .781; 521 US LLM users; factors correlate .94 | Affective closeness to an LLM; cognitive reliance; keeps final say |
| NARS, Nomura et al. 2006, *Interaction Studies* 7(3) ([US validation, PMC6349682](https://pmc.ncbi.nlm.nih.gov/articles/PMC6349682/)) (PARTIAL) | Interaction situations, social influence, emotions in interaction; US α .84 (499) | Discomfort talking with AI; fear AI dominates society; unease in AI conversation |
| [EHARS, Yang & Oshio 2025, *Curr Psychol*](https://doi.org/10.1007/s12144-025-07917-6) (PARTIAL) | Attachment anxiety and avoidance toward AI; N UNVERIFIED | Seeks reassurance from AI; AI as dependable presence; keeps distance ("just a tool") |
| Pew Research Center 2025, "How Americans View AI and Its Impact on People and Society" (VERIFIED by delegated pass from report PDF) | "More concerned / equally / more excited": 50% / 38% / 10% of 5,023 weighted US adults, June 2025; open-ended reasons coded | Net valence toward AI (concerned, mixed, excited); fear of skill erosion; misinformation; loss of control |

Open-text coding schemes for sentiment or emotion toward AI:

- Cave, Coughlan & Dihal 2019, AIES (proceedings PDF read by the delegated pass) (VERIFIED): eight narratives in four hope–fear pairs (immortality/inhumanity, ease/obsolescence, gratification/alienation, dominance/uprising) in a UK survey of 1,078. In the "describe AI" answer, 7.7% spontaneously expressed anxiety ("scary", "creepy"). No agreement reported.
- [Anthropic 81k interviews 2026](https://www.anthropic.com/81k-interviews) (VERIFIED web page): Claude-based classifiers assigned one primary hope, multi-label concerns and a 1–7 sentiment score to 80,508 Claude.ai users. 67% scored net positive. People who valued emotional support were about three times as likely to also fear dependence. Human agreement figures sit in an appendix not opened.
- [Anthropic Interviewer 2025](https://www.anthropic.com/research/anthropic-interviewer) (VERIFIED web page): 1,250 professionals; 55% of the general workforce group expressed anxiety about AI's effect on their future. No agreement figures.
- [Koonchanok et al. 2024](https://arxiv.org/abs/2306.12951) (VERIFIED): 314,645 tweets about ChatGPT; XLM-T sentiment validated on 1,000 hand-labelled tweets at macro recall 67.6; 35.28% positive, 18.92% negative.
- [Lai 2026](https://arxiv.org/abs/2602.00773) (VERIFIED): ten binary codes on #keep4o posts, mean AC1 .93.

The [*Your thoughts on AI*](https://anthropic.com/research/your-thoughts-on-ai) announcement page reports no taxonomy or validation figures (VERIFIED, delegated pass).

---

## 6. Dispositional positivity from language, and its confounds

### 6.1 Estimating a person's affect from text

| Source | Data | Correlation with self-report (base) | Status |
|---|---|---|---|
| [Schwartz et al. 2016, PSB](https://psb.stanford.edu/psb-online/proceedings/psb16/schwartz.pdf) | 2,198 Facebook users with ≥ 500 words; 440 held out | Life satisfaction r .30–.33 on held-out users; lexicon baselines .11–.21 | VERIFIED |
| [Kjell et al. 2022, *Sci Rep*](https://doi.org/10.1038/s41598-022-07520-w) | 608 MTurk workers answering "Overall in your life, are you satisfied?" | One satisfaction answer (mean 75.6 words): r .74 with SWLS; four answers .80 (10-fold cross-validation) | VERIFIED |
| [Tov et al. 2013, *Psych Assessment*](https://doi.org/10.1037/a0033007) | Diaries from 206 people (3 weeks) and 139 people (8 weeks) | LIWC negative emotion tracked daily negative affect in both studies; positive only in one; neither tracked life satisfaction | PARTIAL |
| [Pennebaker & King 1999, *JPSP*](https://doi.org/10.1037/0022-3514.77.6.1296) | Diaries, essays, abstracts; up to 1,200+ | Consistent styles across texts; "modest" links to self-report | PARTIAL |
| [Peters & Matz 2024, *PNAS Nexus*](https://arxiv.org/abs/2309.08631) | 1,000 users, up to 200 status updates each | Zero-shot LLM Big Five mean r .29 across 5 traits and 2 models | VERIFIED |
| [Kjell et al. 2024, *Psychiatry Research*](https://lup.lub.lu.se/record/d437678d-1bcb-484c-99ea-45fae37411ed) | Review | Calls for validation specific to each deployment | PARTIAL |

Those figures average over people who wrote hundreds of words, or who answered a question about their own lives. No verified study estimated trait positive affect from a few sentences about a technology. Tov et al. found that brief diary text carried state negative affect and no detectable life satisfaction. The outline's third positivity score (tone about non-AI subjects) should therefore be reported as expressed tone in this interview, not as a trait.

### 6.2 Halo and response style as confounds

- **Halo.** Nisbett and Wilson found that students who saw a lecturer presented as warm rated his unrelated attributes more favourably and did not recognise the influence (Nisbett & Wilson 1977, *JPSP* 35(4), PARTIAL). In this corpus, a participant who likes Claude could describe it warmly and anthropomorphically for the same reason.
- **Stable response styles.** Acquiescence, disacquiescence, midpoint and extreme styles each had a stable component over about a year ([Weijters et al. 2010](https://doi.org/10.1037/a0018721), PARTIAL). Baumgartner & Steenkamp 2001 (not opened) showed that response styles contaminate scale correlations (UNVERIFIED). No source measured an open-text analogue, such as agreeable framing toward an interviewer.
- **Trait affectivity colouring evaluations.** A meta-analysis reportedly found corrected r = .49 between positive affectivity and job satisfaction (Connolly & Viswesvaran 2000 (not opened), UNVERIFIED).
- **Interviewer-induced positivity.** Anthropomorphic chatbots raised review ratings ([Tsekouras et al. 2024](https://doi.org/10.1007/s11747-024-01027-8), PARTIAL). Caring-motive priming raised the user's conversational sentiment ([Pataranutaporn et al. 2023](https://doi.org/10.1038/s42256-023-00720-7), PARTIAL).

The confound for RQ1 has two parts. A person-level disposition (positive style, agreeableness) could raise both anthropomorphic warmth and positivity toward the AI. A platform-level halo (liking Claude) could raise both for Claude specifically. RQ2's control for non-AI tone addresses the first part only. The discriminant check in the outline (anthropomorphism of Claude against positivity toward other platforms) addresses the second.

---

## 7. Design advice for separating constructs

### 7.1 Evidence that one rater couples constructs

- **Same-prompt halo in LLMs.** GPT-4's coherence and consistency scores from one prompt correlated at r = .979; experts' at .315. Accuracy fell for attributes placed later in the prompt (Kendall τ .400 → .359) ([Stureborg et al. 2024](https://arxiv.org/abs/2405.01724), VERIFIED). GPT-3.5's cross-aspect score correlations exceeded human ones ([Hu et al. 2024](https://arxiv.org/abs/2402.12055), VERIFIED). One counter-result: across 2,377 essays and 12 LLM judges, judge halo did not exceed the trained-human range ([Sunkavalli 2026](https://arxiv.org/abs/2608.29517), VERIFIED, preprint).
- **Spurious coupling invisible to F1.** A fine-tuned GPT-4o-mini had the highest ideology F1 and was the only annotator that produced a significant sentiment-to-ideology effect; human labels produced none ([Chatterjee 2026](https://aclanthology.org/2026.acl-srw.65.pdf), VERIFIED).
- **Self-preference.** GPT-4 distinguished its own summaries from other sources at 73.5% accuracy and favoured them; self-preference rose linearly with self-recognition after fine-tuning ([Panickssery, Bowman & Feng 2024](https://arxiv.org/abs/2404.13076), VERIFIED; venue not checked). This corpus has Claude as interviewer, as an AI under discussion and possibly as annotator. No source tested whether an LLM rates praise of itself differently from praise of a rival platform.
- **Misclassification bias.** A surrogate with 90% accuracy gave 40% coverage for a nominal 95% interval in Egami et al.'s simulation ([Egami et al. 2023](https://arxiv.org/abs/2306.04746), VERIFIED). Across 37 tasks and 18 LLMs, about 31% of hypotheses reached wrong conclusions with state-of-the-art models ([Baumann et al. 2025](https://arxiv.org/abs/2509.08825), VERIFIED). In Baumann et al.'s regressions the predictor was metadata, never LLM-coded. Their error rate therefore covers only outcome error, so it understates the risk when both sides are LLM-coded.
- **Common method variance.** Podsakoff and colleagues reviewed method biases and procedural and statistical remedies ([Podsakoff et al. 2003](https://doi.org/10.1037/0021-9010.88.5.879); 2012, PubMed 21838546, PARTIAL, abstracts only). Their specific list of rater and item-context effects and the four kinds of separation (temporal, proximal, psychological, methodological) is UNVERIFIED here and must be checked in the full text.
- **Discriminant validity.** HTMT detected lack of discriminant validity in at least 95% of simulation runs in all conditions; cross-loadings detected it in 0% ([Henseler et al. 2015](https://link.springer.com/article/10.1007/s11747-014-0403-8), VERIFIED). Campbell and Fiske's multitrait–multimethod logic says that with one LLM coding every trait, every cross-construct correlation is heterotrait–monomethod (Campbell & Fiske 1959, read via a secondary source, PARTIAL).

### 7.2 Content overlap

"It's like a friend to me" (invented) is anthropomorphic (H-R1 friend), warm, positive toward the AI and possibly affectionate. Three sources treat such overlap explicitly:

- Cheng, Lee et al. measured anthropomorphism with a pronoun-probability method and warmth with an embedding axis, two different methods on one text. Their correlation (r = .17) still shares the text.
- Mubashir et al.'s prompt excluded user emotion from AnthroIndex. They still reported early over-attribution on self-expressive comments.
- The outline's overlap rule computes positivity toward the AI twice: from all evaluative spans and from spans without an anthropomorphism code.

Jingle–jangle analysis names the risk: two measures with different names can track one construct ([Hanfstingl et al. 2024](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1404060/full), VERIFIED).

### 7.3 Remedies, each with its source

1. **Separate model calls per construct, with no other construct's output in context.** Source: Stureborg et al. 2024; Hu et al. 2024.
2. **Mask one construct's cue spans before coding another.** Mask anthropomorphism spans before coding positivity toward the AI for the clean version; mask AI-target sentences before coding non-AI tone. Source: Oberländer et al. 2020 (role masking); Mohammad et al. 2017 (sentiment coded without the target, months apart).
3. **Different text segments for predictor and outcome.** Take anthropomorphism from one set of turns and positivity toward the AI from others, such as the "better" answer against the "worse" answer. Source: Podsakoff et al. (procedural separation; specifics UNVERIFIED).
4. **Different models for predictor and outcome, then swap.** Use a non-Claude model for one side and report both assignments. Source: Chatterjee 2026; Panickssery et al. 2024; multitrait–multimethod logic.
5. **A gold sample coding all constructs on the same turns, drawn with known probability.** Estimate associations with design-based supervised learning or prediction-powered inference. Source: Egami et al. 2023; Angelopoulos et al. 2023 ([Science](https://arxiv.org/abs/2301.09633), VERIFIED); Audinet de Pieuchon et al. 2025 ([EMNLP](https://arxiv.org/abs/2506.09627), VERIFIED: DSL often beat PPI but varied more across datasets).
6. **Test for differential error.** Check on gold data whether anthropomorphism coding error depends on positivity and the reverse. Source: TeBlunthuis, Hase & Chan 2024 ([CMM](https://arxiv.org/abs/2307.06483), VERIFIED). No source gives a ready method for correlated error when one model codes both sides.
7. **Report human–human, human–LLM and LLM–LLM predictor–outcome correlations side by side on the gold set.** Source: Baumann et al. 2025; Chatterjee 2026.
8. **HTMT with two prompts or two models per construct as "methods".** Flag pairs above .85. Source: Henseler et al. 2015.

---

## 8. Proposed emotion codebook for participant turns (family E)

### 8.1 Design rules shared with the first review

- **Unit.** One participant turn. Evidence is the shortest exact span that carries the emotion. The preceding interviewer turn is context only.
- **Targets.** The target list extends the first review's attribution targets: the interviewer addressed as "you"; a named AI platform (record the name); AI in general; a hypothetical or future AI; a fictional robot. Two AI-adjacent targets and one non-AI family are added: the AI company or developer; another technology; and non-AI subjects.
- **Modifiers reused from the first review.** REP (own voice, reported AI speech, quoted other person, hypothetical scenario) and PROMPT (spontaneous or prompted, from script position) apply to every E span. PROMPT here records whether the preceding question asked for a good experience, a bad experience, a hope, a fear or something else.
- **Separate pass.** Family E is coded in its own call, after family H and before the positivity codebook. E calls see the turn and preceding interviewer turn, not H codes.
- **Attribution goes elsewhere.** An emotion whose holder is an AI is an attribution (H-M1). E records it only as holder = AI with a pointer to H-M1, and E rates exclude it.

### 8.2 Codes

**E1. Emotion span (presence).** A span in which the participant expresses or reports an emotional state. Include explicit emotion words ("I was relieved"), emotion idioms ("it blew my mind"), and evaluative exclamations that convey affect ("Wow, it actually worked!"). Exclude evaluations with no affect ("it's accurate"), which belong to the positivity codebook, and ritual politeness, which is H-S1.

- Sources: Mohammad 2022 (expressed versus felt); GoEmotions' "expressed by the writer" instruction.
- Expected reliability: moderate to high for explicit words; low for implicit affect. GoodNewsEveryone's emotional-or-not κ was only .34 on headlines. Interview turns are longer and first-person, which should help.

**E2. Category.** One per span, from this list; analysis collapses to the seven groups in brackets.

| Category | Group | Includes | Notes |
|---|---|---|---|
| Joy, enjoyment, delight | Joy | fun, happy, love using it | Strongest anthropomorphism correlate in Mubashir et al. |
| Gratitude, appreciation | Joy | grateful, thankful for what it did | Exclude closing thanks to the interviewer (H-S1). GoEmotions' highest-agreement category (r .65) |
| Admiration, amazement, awe | Joy (or Surprise) | amazed, mind-blown, in awe | Awe toward AI has no validated instrument |
| Relief, reassurance, comfort | Joy | relieved, reassured, felt calmer | Readers confused joy with relief in Troiano et al. |
| Hope, excitement, anticipation | Joy | excited about, hopeful | Pew "excited"; ATTARI affective positive |
| Affection, attachment, closeness | Joy | I love it, I'd miss it, it feels like a friend | Overlaps H-R1 and H-R2; flag OVERLAP |
| Anger, frustration, annoyance | Anger | frustrated, annoyed, furious | Interacts with anthropomorphism in Crolic et al. |
| Fear, anxiety, worry | Fear | scared, worried, uneasy about the future | AI Anxiety Scale; ATTARI affective negative |
| Unease, creepiness, disgust | Disgust | creepy, unsettling, gross | Uncanny-valley codes; Rajaobelina et al. |
| Sadness, loss, grief, loneliness | Sadness | sad, miss, lonely, mourn | Grief at model change; loneliness as H-C1 antecedent |
| Guilt, embarrassment, shame | Self-conscious | felt bad for being rude to it, embarrassed to ask a person | Holthöwer & van Doorn; Rosenthal-von der Pütten et al. |
| Disappointment | Sadness | let down, disappointed | Common in "worse" answers |
| Surprise (valence-neutral) | Surprise | surprised, didn't expect | Effectance cue (Waytz et al. 2010) |

- Expected reliability: moderate at group level, by analogy with GoEmotions' six-group F1 .64 for BERT and LLM F1 .54 against authors' labels for seven groups. Category-level agreement will be lower, so analyses should use groups unless a category reaches κ ≥ .6 on gold.

**E3. Valence and intensity.** Valence −1, 0, +1 (mixed spans take the dominant valence and set MIXED). Intensity 1 (mild, hedged) or 2 (strong: intensifiers, exclamation, extreme words).

- Sources: Strapparava & Mihalcea 2007; EmoBank; Hutto & Gilbert's intensifier rules.
- Expected reliability: valence high (reference r .70–.78); intensity moderate (GoodNewsEveryone intensity κ .22 on headlines is a lower bound).

**E4. Holder.** Participant (I, me); participant-inclusive group ("we", "my team"); other person or group ("my mother", "people"); AI (route to H-M1).

- Sources: MPQA nested sources; REMAN and GoodNewsEveryone experiencer.
- Expected reliability: high. Most turns carry the participant's own emotion (99.8% in Mohammad et al. 2014). Experiencer was the most reliable role in GoodNewsEveryone (κ .40) and REMAN.

**E5. Target.** What the emotion is about, from a closed list:

- interviewer ("you", this conversation);
- named AI platform (record: Claude, ChatGPT, Gemini, Copilot, other);
- AI in general;
- hypothetical or future AI;
- AI company or developer (record name);
- other technology;
- non-AI subject, with subtype: work or study; family, friends or relationships; health; the self (self-evaluation, personal growth); society, politics or economy; other;
- no identifiable target (diffuse mood).

When an emotion concerns an outcome that AI produced ("I was relieved my code finally ran", invented), target = the AI if the turn credits it, else the non-AI subject. Record a secondary target when two apply.

- Sources: MPQA 3.0 entity-level targets; SemEval stance targets; Mohammad et al. 2017 target-of-opinion.
- Expected reliability: moderate with a closed list (MPQA 3.0 agr .82 is the upper reference); free-span targets would fall toward κ .15. The AI-versus-outcome rule is the main risk and needs gold items.

**E6. Temporal status.** Expressed now (state at the time of speaking, including reactions to the interview); recalled episode (a past event); habitual (a recurring pattern: "I always get annoyed when…"); anticipated or hypothetical (future, conditional, imagined loss).

- Sources: FactBank per-source factuality (κ .82); Troiano et al. on recalled-event emotion.
- Expected reliability: moderate to high, since tense and modals mark it. Recalled emotions will dominate because the interview asks for past experiences.

**E7. Polarity.** Affirmed; negated ("I'm not afraid of it"); questioned.

- Source: first review's POL modifier.
- Expected reliability: high when explicit. Negated items must appear in gold, because word-count lexicons score them as the emotion.

**E8. Expression mode.** Explicit emotion word; idiom or exclamation; inferred from description only.

- Source: Mohammad 2022; Kross et al. 2019 (word counts against holistic judgments).
- Expected reliability: explicit high; inferred low. Report rates with and without inferred spans.

**E9. Flags.**

- PROMPT (from the first review): spontaneous, or prompted by a good, bad, hope, fear or avoidance question.
- MIRROR: the emotion word repeats the interviewer's preceding turn.
- OVERLAP: the span overlaps an H-code span (H-M1, H-M7, H-M8, H-R1, H-R2, H-S1 to H-S3). Needed for the overlap rule.
- MIXED: positive and negative in one span ("exciting but scary").
- CONCESSIVE (from the first review): applies when an emotion sits in the "but" clause of a denial ("I know it's a program, but I felt cared for", invented).

### 8.3 Derived participant-level measures

- **Emotion toward each named platform**: counts and valence of E spans with holder = participant and target = that platform (interviewer spans count toward Claude, as in the outline).
- **Emotion toward AI in general and future AI**: separate scores.
- **Non-AI tone**: valence of E spans with target = non-AI subject or no target. Report coverage (share of participants with at least one such span).
- **Lexical baselines (English)**: LIWC-22 emo_pos and emo_neg, NRC VAD mean valence and VADER compound, each computed twice: on sentences that name AI or address the interviewer, and on the remaining sentences. Report correlation with E-based scores as convergent validity, not as validation against feelings.

### 8.4 Gold set

The gold set should include negated emotions, reported emotions of other people, emotions in reported AI speech, irony, closing thanks, emotions in hypothetical futures, and spans where the AI-versus-outcome target rule applies. Agreement should be reported per code as κ or α on the positive class, as the outline specifies.

---

## 9. Candidate hypotheses

Each hypothesis names its predicted direction and its prior evidence. "Social index" and "belief index" follow the outline.

| # | Hypothesis | Direction | Prior evidence |
|---|---|---|---|
| H1 | Social-index anthropomorphism of an AI goes with positive emotion toward that AI | + | Purington et al. (β = .15, reviews); Cheng, Lee et al. (anthropomorphism–warmth r = .17); Mubashir et al. (joy r = .10); Chang et al. (gratitude, PARTIAL) |
| H2 | H1 is stronger for warmth and affection spans than for competence spans | Warmth > competence | Cheng, Lee et al. (warmth r = .17, competence r = −.07); Kadambi et al. (warmth, not competence, raised human-likeness); Waytz et al. 2014 (trust rose, liking did not) |
| H3 | Experience attribution (H-M1) goes with unease, creepiness or fear toward AI more than agency or cognition attribution does | + for unease | Gray & Wegner 2012; Stein & Ohler 2017; Ferrari et al. 2016 |
| H4 | Anthropomorphism goes with more emotional language of any valence, and less neutral language | + for both valences | Mubashir et al. (every non-neutral emotion positive relative to neutral) |
| H5 | Among participants who express anger or frustration at an AI, anthropomorphism goes with lower positivity toward that AI | Interaction, − | Crolic et al. 2022 (PARTIAL) |
| H6 | Loneliness, sadness or desire-for-connection disclosures go with companion and friend role framing (H-R1) | + | Epley et al. 2008; Bartz et al. 2016; Guingrich & Graziano 2025; Christoforakos & Diefenbach (r .15–.26) |
| H7 | Grief and loss language about model or app changes goes with strong anthropomorphism | + | De Freitas et al. 2024; Lai 2026; Poonsiriwong et al. 2026 (qualitative) |
| H8 | Non-AI tone correlates weakly with anthropomorphism, and controlling it leaves most of H1 | Weak + | No direct test. Gillath et al.: positive-affect prime did not raise trust (PARTIAL); Mourey et al.: effect not via positive affect (PARTIAL) |
| H9 | Anthropomorphism of platform A does not predict positivity toward platform B once positivity toward platform A is controlled | ≈ 0 | Discriminant logic (Campbell & Fiske; Henseler et al.); no prior test |
| H10 | Gratitude and care toward the interviewer (H-S1 to H-S3) go with positive emotion toward Claude but not with belief-index codes | + social, ≈ 0 belief | Nass & Moon mindlessness (first review); Chang et al. 2026 |
| H11 | Guilt or embarrassment spans co-occur with H-S3 (apology to AI) and with privacy-related avoidance answers | + | Holthöwer & van Doorn 2023; Rosenthal-von der Pütten et al. 2013 |
| H12 | Positive valence is higher in answers to the "better" question and in spans echoing the interviewer, independent of anthropomorphism | + | Elicitation design; Tsekouras et al. 2024; Pataranutaporn et al. 2023 |

H8 and H9 are the tests that separate a speaker property from a platform-specific link (the outline's RQ1–RQ2 logic). H12 is a nuisance hypothesis; its variables enter models as controls.

---

## 10. Gaps and unverified items

### 10.1 Gaps the literature leaves open

1. No study measured anthropomorphic language and emotion toward non-AI subjects in the same people. RQ2 has no direct precedent.
2. No verified study induced positive or negative mood and measured anthropomorphism of an AI. Evidence on mood as a cause is indirect (Section 2.1).
3. No study coded emotion holder and target separately in conversations about AI. Mubashir et al. pooled all of a user's text.
4. No study evaluated LLMs on extracting emotion experiencers or targets.
5. No source annotated the temporal status of emotions (current, recalled, hypothetical). FactBank is the nearest template.
6. No source tested emotion annotation on answers to elicitation prompts in interviews.
7. No validated scale or text code exists for awe, gratitude or guilt toward AI.
8. No source modelled correlated measurement error when one model codes both predictor and outcome.
9. No source tested whether an LLM codes positivity toward itself differently from positivity toward a rival platform.
10. No study estimated trait affect from a few sentences about a technology.

### 10.2 Items not opened or not fully checked

- **UNVERIFIED**: Ekman 1992; Plutchik 1980; Baumgartner & Steenkamp 2001; Connolly & Viswesvaran 2000; Isen et al. 1978; Jian et al. 2000 figures; SRL4E (Campagnano et al. 2022); VADER's F1 .96; GAAIS item counts and alphas; AI Anxiety Scale item count and alphas; EHARS sample sizes; the 55,502-review "Alexa, my love" study; MacDorman's 2024 meta-regression; the IDAQ–empathy link; Podsakoff et al.'s specific remedy list; Banks 2024 N; Kelley 1927, Marsh 1994, Block 1995 on jingle–jangle.
- **PARTIAL (effect sizes not seen)**: Blut et al. 2021; Roesler et al. 2021; Crolic et al. 2022; Tsekouras et al. 2024; Pentina et al. 2023; Chang et al. 2026; Epley et al. 2008; Bartz et al. 2016; Waytz et al. 2010; Gillath et al. 2021; Pataranutaporn et al. 2023.
- **Venue or date discrepancies found**: Schepman & Rodway's confirmatory paper went online in 2022, not 2023. Koonchanok et al. appeared in *Social Network Analysis and Mining*, not *PLOS ONE*. Kieslich et al. went online in 2020 (issue 2021). Christoforakos & Diefenbach went online in 2022 (issue 2023).
- **Source-quality notes**: Mubashir et al., Kadambi et al., Poonsiriwong et al., Sunkavalli and Lai are 2026 preprints (Lai is listed as accepted at CHI 2026). Mubashir et al.'s emotion classifier was not validated on their corpus.
