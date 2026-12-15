"""Compare sentiment methods (VADER, LIWC-22, RoBERTa classifier) against regex anthropomorphism markers.
Inputs are CSVs of participant turns from a random English sample.
Run: .venv/bin/python -I notes/anthropomorphism-sentiment-compare.py TURNS.csv LIWC.csv [ROBERTA.csv]"""
import sys, csv, re, os, numpy as np, importlib.util
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
csv.field_size_limit(10**9)
spec=importlib.util.spec_from_file_location('vp', os.path.join(os.path.dirname(os.path.abspath(__file__)),'anthropomorphism-vader-preview.py'))
src=open(spec.origin).read(); ns={}; exec(src[src.index("AI=r"):src.index("C={k:re.compile")], {'re':re}, ns); M=ns['M']
C={k:re.compile(p) for k,p in M.items()}
turns={(r[0],r[1]):r[2] for r in list(csv.reader(open(sys.argv[1])))[1:]}
L={}
for r in csv.DictReader(open(sys.argv[2])):
    i,idx=r['Row ID'].split(';'); L[(i,idx)]=r
R={}
if len(sys.argv)>3: R={(r['id'],r['idx']):float(r['score']) for r in csv.DictReader(open(sys.argv[3]))}
ids=sorted({k[0] for k in (R or turns)})
sia=SentimentIntensityAnalyzer(); per={}
for (i,idx),t in turns.items():
    if R and (i,idx) not in R: continue
    if (i,idx) not in L: continue  # LIWC dropped a few rows
    l=L[(i,idx)]; wc=float(l['WC'])
    f={'VADER compound (turn mean)':(sia.polarity_scores(t)['compound'],1),
       'LIWC tone_pos - tone_neg (% of words)':((float(l['tone_pos'])-float(l['tone_neg']))*wc,wc),
       'LIWC emo_pos - emo_neg (% of words)':((float(l['emo_pos'])-float(l['emo_neg']))*wc,wc),
       'LIWC Tone index (turn mean, 1-99)':(float(l['Tone']),1)}
    if R: f['RoBERTa P(pos)-P(neg) (turn mean)']=(R[(i,idx)],1)
    low=t.lower().replace('’',"'")
    per.setdefault(i,[]).append((f,len(t),{k for k,rx in C.items() if rx.search(low)}))
I=[i for i in per if len(per[i])>=5]; meth=list(per[I[0]][0][0])
def score(ts,m):
    w=sum(x[0][m][1] for x in ts); return sum(x[0][m][0] for x in ts)/w if w else np.nan
logc=np.log(np.array([sum(x[1] for x in per[i]) for i in I])); logc-=logc.mean()
A={m:np.array([score(per[i],m) for i in I]) for m in meth}
print(f"Sample: {len(I):,} English interviews with >=5 participant turns of >=15 characters.\n")
print("Each method's interview score: mean, SD, and Pearson r with log participant characters.")
for m in meth: print(f"  {m:40s} mean {np.nanmean(A[m]):7.3f}  SD {np.nanstd(A[m]):6.3f}  r(length) {np.corrcoef(A[m],logc)[0,1]:5.2f}")
print("\nPearson r between methods (interview scores):")
print(' '*42+' '.join(f"{j:>5d}" for j in range(len(meth))))
for a,m in enumerate(meth): print(f"  {a} {m:38s} "+' '.join(f"{np.corrcoef(A[m],A[n])[0,1]:5.2f}" for n in meth))
print("\nGap in SD units, interviews with a marker minus interviews without. Score of marker interviews uses only turns")
print("that lack the marker. Linear control for log participant characters. Columns follow the method numbers above.")
print(f"{'marker':46s} {'n':>6s} "+' '.join(f"{j:>6d}" for j in range(len(meth))))
for k in M:
    has=np.array([any(k in x[2] for x in per[i]) for i in I]); out=[]
    for m in meth:
        y=np.array([score([x for x in per[i] if k not in x[2]],m) if h else A[m][j] for j,(i,h) in enumerate(zip(I,has))]); ok=~np.isnan(y)
        X=np.c_[np.ones(ok.sum()),has[ok],logc[ok]]
        out.append(np.linalg.lstsq(X,(y[ok]-y[ok].mean())/y[ok].std(),rcond=None)[0][1])
    print(f"{k:46s} {has.sum():>6,} "+' '.join(f"{b:6.2f}" for b in out))
