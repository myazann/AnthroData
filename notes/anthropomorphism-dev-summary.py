"""Merge and summarize the dev-01 span codings (anthro and affect).
Run: .venv/bin/python -I notes/anthropomorphism-dev-summary.py"""
import sys, json, os, collections, math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,ROOT); os.chdir(ROOT)
from taikit import coding
def load(cb):
    recs=[]
    for f in ['dev-01.jsonl']+[f'dev-01-p{k}.jsonl' for k in range(1,5)]:
        p=f'codings/{cb}/{f}'
        if os.path.exists(p): recs+=[json.loads(l) for l in open(p) if l.strip()]
        else: print('missing',p)
    out=f'codings/{cb}/dev-01-all.jsonl'
    open(out,'w').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in recs)+'\n')
    errs=coding.validate(coding.read_jsonl(out),coding.load_codebook(cb),coding.read_jsonl(f'codings/{cb}/dev-01-frame.jsonl'))
    print(f"{cb}: {len(recs)} records; check: {'OK' if not errs else errs[:6]}")
    return recs
frame=[json.loads(l) for l in open('codings/anthro/dev-01-frame.jsonl')]
ids=[r['id'] for r in frame]; N=len(ids)
chars={r['id']:r['user_chars'] for r in frame}
A=[r for r in load('anthro') if not r.get('none')]; E=[r for r in load('affect') if not r.get('none')]
own=[r for r in A if r['voice']=='own']
print(f"\nBase for every share below: {N} development interviews (random English, seed dev01).")
print(f"\nANTHRO: {len(A)} spans, {len(own)} in the participant's own voice. Interviews with >=1 own-voice span: {len({r['id'] for r in own})}")
def tab(recs,key,title):
    c=collections.Counter(r[key] for r in recs); k=collections.defaultdict(set)
    for r in recs: k[r[key]].add(r['id'])
    print(f"\n{title}\n  {'code':22s} {'spans':>6s} {'interviews':>11s}")
    for code,n in c.most_common(): print(f"  {code:22s} {n:>6d} {len(k[code]):>6d} ({100*len(k[code])/N:.0f}%)")
tab(own,'family','Family (own voice)'); tab(own,'target','Target (own voice)')
tab([r for r in own if r['family']=='role'],'role_type','Role type (own voice)')
for key in ('polarity','hedge','figurative'): tab(own,key,key.capitalize()+' (own voice)')
tab(A,'voice','Voice (all spans)')
fl=collections.Counter(f for r in A for f in r.get('flags',[])); print('\nFlags:',dict(fl))
BEL={'experience','cognition','agency','consciousness'}; SOC={'reference','trait','humanlike','thanks','compliment','care','personal-question'}
def belief(r): return r['family'] in BEL and r['polarity'] in('affirmed','uncertain')
def social(r): return r['family'] in SOC or (r['family']=='role' and r['role_type'] not in('instrument','not-role'))
b=collections.Counter(r['id'] for r in own if belief(r)); s=collections.Counter(r['id'] for r in own if social(r)); m=collections.Counter(r['id'] for r in own if r['family']=='mechanistic')
print(f"\nBelief index >0: {len(b)} interviews; social index >0: {len(s)}; both: {len(set(b)&set(s))}; mechanistic span: {len(m)}; mechanistic and social: {len(set(m)&set(s))}")
print(f"\nAFFECT: {len(E)} spans. Interviews with >=1 span: {len({r['id'] for r in E})}")
tab(E,'kind','Kind'); tab(E,'target','Target'); tab(E,'valence','Valence'); tab([r for r in E if r['kind']=='emotion'],'category','Emotion category'); tab([r for r in E if r['kind']=='evaluation'],'aspect','Evaluation aspect')
print('\nFlags:',dict(collections.Counter(f for r in E for f in r.get('flags',[]))))
val={'positive':1,'negative':-1,'mixed':0,'neutral':0}
P=[r for r in E if r['holder']!='other-person' and r['polarity']=='affirmed']
AI={'interviewer','claude','chatgpt','gemini','other-platform','ai-general'}
def net(recs):
    d=collections.defaultdict(list)
    for r in recs: d[r['id']].append(val[r['valence']])
    return {i:sum(v)/len(v) for i,v in d.items()}
prod=net([r for r in P if r['target'] in AI]); prod_nr=net([r for r in P if r['target'] in AI and 'relational' not in r.get('flags',[])])
overall=net(P); nonai=net([r for r in P if r['target']=='non-ai'])
print(f"\nPer-interview net valence = mean of span valences (+1/-1/0), participant or 'we' as holder, affirmed spans.")
print(f"  interviews with a score: AI (named or in general) {len(prod)}; same without relational-flag spans {len(prod_nr)}; all targets {len(overall)}; non-AI subjects {len(nonai)}")
def corr(x,y,label):
    i=[k for k in ids if k in y]; 
    if len(i)<10: print(f"  {label}: n={len(i)}, too few"); return
    a=[x.get(k,0) for k in i]; c=[y[k] for k in i]; ma,mc=sum(a)/len(a),sum(c)/len(c)
    sa=math.sqrt(sum((v-ma)**2 for v in a)); sc=math.sqrt(sum((v-mc)**2 for v in c))
    r=sum((u-ma)*(v-mc) for u,v in zip(a,c))/(sa*sc) if sa and sc else float('nan')
    print(f"  {label}: Pearson r = {r:+.2f} (n = {len(i)} interviews)")
rate=lambda cnt:{k:1000*cnt.get(k,0)/max(chars[k],1) for k in ids}
print("\nPreview correlations (development sample; spans per 1,000 participant characters vs net valence):")
for nm,cnt in (('social index',s),('belief index',b)):
    corr(rate(cnt),prod,f"{nm} x valence toward AI"); corr(rate(cnt),prod_nr,f"{nm} x same, relational spans removed")
    corr(rate(cnt),overall,f"{nm} x valence over all targets"); corr(rate(cnt),nonai,f"{nm} x valence toward non-AI subjects")
