# Anthropomorphism in *Your thoughts on AI* interviews: project summary

**Data.** 187,098 public interviews in which an AI interviewer asked people about AI in their
lives. Each interview is one sitting. We start with the 93,372 English interviews. Every
measure comes from participants' own words.

**Aim.** Detect how participants anthropomorphize AI, then test what goes with it.

## Research questions

1. **Positivity toward the AI.** Do participants who anthropomorphize an AI speak more
   positively about that AI?
2. **General positivity.** Are those participants more positive overall, about other AI platforms
   and about subjects other than AI?
3. **Emotional tone.** How does a participant's overall sentiment across an interview relate
   to the level and kind of anthropomorphic expression?

## How

- **Anthropomorphism.** A codebook marks each expression in a participant's turn: mind
  attributions (feels, understands, decides), statements on consciousness, "just a tool"
  denials, roles (friend, colleague), he/she, and social acts toward the interviewer. Each
  expression records which AI it concerns. Two indices result: a belief index and a social index.
- **Emotion and evaluation.** A second codebook marks each expressed emotion or judgement,
  with its valence and its target (Claude, ChatGPT, AI in general, AI companies, non-AI subjects).
- **Overall sentiment.** One score per interview from three methods: an LLM rating, LIWC-22,
  and a sentiment classifier. Every score is controlled for answer length.
- **Coding.** An LLM applies each codebook in a separate pass. A human-labelled sample checks
  the labels and corrects the estimates.
- **Analysis.** One row per participant. Models relate the anthropomorphism indices to
  positivity toward each AI, with general positivity, length and use context as controls. A
  cross-platform check asks whether anthropomorphizing platform A predicts positivity toward
  platform B.

## Status (2026-12-15)

- Two literature reviews done; no prior study coded an AI-led interview.
- Codebooks v0.1 drafted (`codebooks/anthro.md`, `codebooks/affect.md`).
- Development sample of 100 English interviews drawn and coded with both codebooks
  (`codings/anthro/dev-01-summary.md`).
- `anthro` v0.3 (2026-12-15) added a code for wishes, a code for hostile address, and a rule for
  inclusive "we".
- Next: close the other open issues in both codebooks, measure agreement on a double-coded
  slice, then a human-labelled check.

Details: `notes/anthropomorphism-project-outline.md`.
