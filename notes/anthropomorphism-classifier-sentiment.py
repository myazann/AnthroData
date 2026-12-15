"""Score participant turns with a RoBERTa sentiment classifier. Score = P(positive) - P(negative), in -1..1.
Run: .venv/bin/python -I notes/anthropomorphism-classifier-sentiment.py IN.csv OUT.csv [n_interviews]"""
import sys, csv, torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
csv.field_size_limit(10**9)
MODEL="cardiffnlp/twitter-roberta-base-sentiment-latest"
inp,out=sys.argv[1],sys.argv[2]; lim=int(sys.argv[3]) if len(sys.argv)>3 else None
rows=list(csv.reader(open(inp)))[1:]
if lim:
    keep=sorted({r[0] for r in rows})[:lim]; keep=set(keep); rows=[r for r in rows if r[0] in keep]
dev='mps' if torch.backends.mps.is_available() else 'cpu'
tok=AutoTokenizer.from_pretrained(MODEL); m=AutoModelForSequenceClassification.from_pretrained(MODEL, use_safetensors=True).to(dev).eval()
lab=m.config.id2label; pi=[k for k,v in lab.items() if v.lower().startswith('pos')][0]; ni=[k for k,v in lab.items() if v.lower().startswith('neg')][0]
order=sorted(range(len(rows)), key=lambda i: len(rows[i][2])); res=[None]*len(rows)
with torch.no_grad():
    for b in range(0,len(order),64):
        ix=order[b:b+64]
        enc=tok([rows[i][2] for i in ix], truncation=True, max_length=256, padding=True, return_tensors='pt').to(dev)
        p=torch.softmax(m(**enc).logits,-1).cpu()
        for j,i in enumerate(ix): res[i]=float(p[j,pi]-p[j,ni])
        if b%6400==0: print(b,len(order),flush=True)
with open(out,'w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','idx','score']); w.writerows([rows[i][0],rows[i][1],f"{res[i]:.4f}"] for i in range(len(rows)))
