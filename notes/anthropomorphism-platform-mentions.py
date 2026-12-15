"""Count AI platforms and models named in participant turns. Run: .venv/bin/python -I notes/anthropomorphism-platform-mentions.py"""
import duckdb, re, collections
c=duckdb.connect('data/thoughts.duckdb',read_only=True)
P={
 'Claude (any: Claude, Claude Code, Opus, Sonnet, Haiku, Cowork)': r"\b(claude|opus|sonnet|haiku|cowork)\b",
 '  Claude Code': r"\bclaude[- ]?code\b",
 'ChatGPT / GPT / OpenAI': r"\b(chat ?gpt|gpt[- ]?\d?\w*|openai|open ai)\b",
 '  Codex': r"\bcodex\b",
 'Gemini / Bard / NotebookLM': r"\b(gemini|bard|notebook ?lm|nano banana)\b",
 'Copilot (GitHub or Microsoft)': r"\bco-?pilot\b",
 'Grok / xAI': r"\b(grok|xai)\b",
 'DeepSeek': r"\bdeep ?seek\b",
 'Perplexity': r"\bperplexity\b",
 'Meta AI / Llama': r"\b(meta ai|llama)\b",
 'Mistral / Le Chat': r"\b(mistral|le chat)\b",
 'Chinese assistants (Qwen, Kimi, Doubao, Ernie, GLM, MiniMax)': r"\b(qwen|kimi|doubao|ernie|glm|minimax|zhipu)\b",
 'Coding tools (Cursor, Windsurf, Replit, Lovable, v0, Bolt, Antigravity)': r"\b(cursor|windsurf|replit|lovable|v0|bolt\.new|antigravity|cline|aider)\b",
 'Image / video / audio (Midjourney, DALL-E, Stable Diffusion, Sora, Veo, Runway, Suno, ElevenLabs)': r"\b(midjourney|dall-?e|stable diffusion|sora|veo|runway|kling|suno|udio|eleven ?labs)\b",
 'Companion apps (Replika, Character.AI, Nomi, Kindroid)': r"\b(replika|character\.? ?ai|c\.ai|nomi|kindroid|janitor ?ai)\b",
 'Voice assistants (Siri, Alexa, Google Assistant)': r"\b(siri|alexa|google assistant|cortana)\b",
 'Embedded AI (Grammarly, Notion AI, Canva, AI Overview)': r"\b(grammarly|notion ai|canva|ai overviews?|google ai)\b",
 'Local / open models (Ollama, LM Studio, Hugging Face)': r"\b(ollama|lm studio|hugging ?face|local (model|llm)s?)\b",
 'Agents (OpenClaw, Manus)': r"\b(openclaw|manus)\b",
}
rows=c.execute("SELECT i.id, i.language='en', string_agg(lower(t.text),' \n ') FROM interviews i JOIN turns t USING(id) WHERE t.role='user' GROUP BY 1,2").fetchall()
N={True:0,False:0}; cnt={True:collections.Counter(),False:collections.Counter()}; nprod=collections.Counter()
top=['Claude (any','ChatGPT','Gemini','Copilot','Grok','DeepSeek','Perplexity','Meta AI','Mistral','Chinese','Coding tools','Image','Companion','Voice','Embedded','Local','Agents']
C={k:re.compile(p) for k,p in P.items()}
for _,en,txt in rows:
    N[en]+=1; k=0
    for name,rx in C.items():
        if rx.search(txt):
            cnt[en][name]+=1
            if not name.startswith('  '): k+=1
    if en: nprod[min(k,5)]+=1
print(f"Base: interviews with >=1 participant turn naming the platform. English n={N[True]:,}; other languages n={N[False]:,} (Latin-script names only).")
print(f"{'platform':95s} {'English':>16s} {'other langs':>16s}")
for name in P:
    a,b=cnt[True][name],cnt[False][name]
    print(f"{name:95s} {a:>8,} {100*a/N[True]:5.1f}%  {b:>8,} {100*b/N[False]:5.1f}%")
print("English: number of platform groups named per interview:", {k:f"{v:,} ({100*v/N[True]:.1f}%)" for k,v in sorted(nprod.items())})
