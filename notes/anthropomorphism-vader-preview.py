"""Lexical preview: VADER sentiment of participant turns vs regex anthropomorphism markers.
English interviews, random sample. Run: .venv/bin/python -I notes/anthropomorphism-vader-preview.py [n]"""
import duckdb, re, sys, numpy as np
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
n=int(sys.argv[1]) if len(sys.argv)>1 else 20000
c=duckdb.connect('data/thoughts.duckdb',read_only=True)
AI=r"(claude|chatgpt|chat gpt|gpt|gemini|copilot|grok|the ai|ai)"
M={
 'thanks to interviewer': r"\b(thank you|thanks)\b",
 'asks interviewer about itself': r"\b(do you (feel|think|have|want|like|remember|enjoy|ever|get|experience|know)|are you (conscious|sentient|aware|alive|real|able|claude|an? ai|happy|ok)|how (do|are) you|what do you think|what about you)\b[^?]{0,120}\?",
 'addresses interviewer as their AI': r"\b(like you|you,? claude|claude,? you|(talking|speaking|chatting|working) (to|with) you|you (helped|told|said|gave|wrote|suggested) |your (training|creators?|developers?|makers?|constitution|model|weights))\b",
 'relational role noun near AI name': AI+r"\b[^.?!]{0,60}\b(friend|buddy|companion|partner|colleague|co-?worker|collaborator|teammate|therapist|confidant|mentor)s?\b|\b(friend|buddy|companion|partner|colleague|co-?worker|collaborator|teammate|therapist|confidant|mentor)s?\b[^.?!]{0,40}\b"+AI+r"\b",
 'he/she near AI name': r"\b(claude|chatgpt|gpt|gemini|grok|copilot|the ai)\b[^.?!]{0,60}\b(he|she|him|her|his)\b",
 'mental verb with AI subject': r"\b"+AI+r"\s+(really |truly |actually |genuinely |just |always |never |also )?(understands?|understood|cares?|cared|feels?|felt|knows|knew|listens?|listened|thinks|thought|wants|wanted|remembers?|remembered|loves?|believes?|decided|realized|noticed|tries|tried|lied|lies|refused|apologi[sz]ed|admitted)\b",
 'hedged attribution (as if / feels like ...)': r"\b(as if|as though|almost like|feels? like|felt like|seems? like|seemed like)\b[^.?!]{0,60}\b(understand|understood|car(e|ed|es)|person|human|friend|someone|somebody|knew|know|listen|alive|real)\w*",
 'mechanistic denial (just a tool ...)': r"\b(just|only|merely|simply|nothing more than) (a |an )?(tool|program|machine|computer|bot|chatbot|algorithm|software|llm|language model|autocomplete|calculator)\b|\b(it'?s|it is|ai is) not (a |an )?(real |actual )?(human|person|friend|conscious|sentient|alive)\b",
 'consciousness vocabulary': r"\b(conscious(ness)?|sentien(t|ce)|self-?aware(ness)?|inner life|personhood|moral (status|patient))\b",
 'names the AI (call it/him/her)': r"\b(call|called|named|nicknamed) (it|him|her|my (ai|claude|chatgpt|assistant))\b",
}
C={k:re.compile(p) for k,p in M.items()}
ids=[r[0] for r in c.execute(f"SELECT id FROM interviews WHERE language='en' ORDER BY hash(id||'vader1') LIMIT {n}").fetchall()]
c.execute("CREATE TEMP TABLE s(id VARCHAR)"); c.executemany("INSERT INTO s VALUES (?)",[(i,) for i in ids])
rows=c.execute("SELECT t.id,t.text FROM turns t JOIN s USING(id) WHERE t.role='user' AND length(t.text)>=15 ORDER BY t.id,t.idx").fetchall()
sia=SentimentIntensityAnalyzer(); per={}
for i,t in rows:
    low=t.lower().replace('’',"'"); sc=sia.polarity_scores(t)['compound']
    per.setdefault(i,[]).append((sc,len(t),{k for k,rx in C.items() if rx.search(low)}))
I=[i for i in per if len(per[i])>=5]
allm=np.array([np.mean([x[0] for x in per[i]]) for i in I]); logc=np.log(np.array([sum(x[1] for x in per[i]) for i in I]))
print(f"Sample: {len(I):,} English interviews with >=5 participant turns of >=15 characters.")
print(f"Score: mean VADER compound (-1..1) over a participant's turns. Sample mean {allm.mean():.3f}, SD {allm.std():.3f}.")
print("d_all: standardized gap in that score, interviews with the marker minus interviews without.")
print("d_other: same gap, with marker-bearing turns removed from the score of interviews that have the marker.")
print("b_len: gap in SD units after a linear control for log participant characters (other-turn score).\n")
print(f"{'marker':46s} {'n with':>7s} {'share':>6s} {'d_all':>6s} {'d_other':>8s} {'b_len':>6s}")
for k in M:
    has=np.array([any(k in x[2] for x in per[i]) for i in I])
    oth=np.array([np.mean([x[0] for x in per[i] if k not in x[2]] or [np.nan]) for i in I])
    y=np.where(has,oth,allm); ok=~np.isnan(y)
    d_all=(allm[has].mean()-allm[~has].mean())/allm.std()
    d_oth=(np.nanmean(y[has])-y[~has].mean())/np.nanstd(y)
    X=np.c_[np.ones(ok.sum()),has[ok],(logc[ok]-logc[ok].mean())]
    b=np.linalg.lstsq(X,(y[ok]-y[ok].mean())/y[ok].std(),rcond=None)[0][1]
    print(f"{k:46s} {has.sum():>7,} {100*has.mean():5.1f}% {d_all:6.2f} {d_oth:8.2f} {b:6.2f}")
