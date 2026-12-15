"""Human gold labels against model codes, for the anthro codebook and the three positivity ratings.

Run: .venv/bin/python -I notes/anthropomorphism-gold-compare.py CODER [gold-sample]   (default sample: gold-01)
Reads  codings/anthro/<gold-sample>-<CODER>.json   (written by the labelling page, ./tai serve -> /gold)
       codings/anthro/agree-01-frame.jsonl, codings/{anthro,affect}/agree-01-c1.jsonl and -c2.jsonl
Writes codings/anthro/<gold-sample>-<CODER>-compare.md and codings/anthro/<gold-sample>-<CODER>-disagreements.csv.
Do not open the disagreements file before labelling is finished: it shows the model's codes.

Method
- Base: participant turns of the interviews the coder marked done. Other interviews are left out.
- Unit: one participant turn x one family. A family is present in a turn when the coder gave it at least one label,
  or the model coded at least one span of it. Model spans are reduced to turns, so span boundaries play no part.
- The human labels are the reference. Precision = share of model turn-families the human also marked; recall = share
  of human turn-families the model also marked. Kappa counts every turn x family cell, absences included.
- Indices: turns per 1,000 participant characters that hold at least one qualifying label (belief, social, desire,
  mechanistic), per interview. ICC(2,1), absolute agreement, single rater, over done interviews.
- Ratings: the coder's -2..+2 ratings against the model's net valence per interview (affect codings: mean of
  +1/-1/0 over the participant's or 'we' affirmed spans). Spearman rho over interviews with both values.
- Model against model (c1 x c2) uses the same turn x family unit, as a reference point.
- 95% intervals: percentile bootstrap over interviews, 2,000 resamples, seed 1.
"""
import sys, os, json, csv, io, math, random, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
if len(sys.argv) < 2:
    sys.exit(__doc__)
CODER = sys.argv[1]
GOLD = sys.argv[2] if len(sys.argv) > 2 else "gold-01"
FRAME_SAMPLE = {"gold-01": "agree-01"}[GOLD]
buf = io.StringIO()


def p(*a):
    print(*a)
    print(*a, file=buf)


def load(path):
    return [json.loads(l) for l in open(path) if l.strip()]


gold = json.load(open(f"codings/anthro/{GOLD}-{CODER}.json"))
frame = load(f"codings/anthro/{FRAME_SAMPLE}-frame.jsonl")
DONE = [r["id"] for r in frame if (gold["interviews"].get(r["id"]) or {}).get("done")]
if not DONE:
    sys.exit("No interview is marked done yet.")
TEXT = {(r["id"], t["idx"]): t["text"] for r in frame for t in r["turns"] if t["role"] == "user"}
TURNS = [k for k in TEXT if k[0] in DONE]
CHARS = {r["id"]: r["user_chars"] for r in frame}
FAMS = ["experience", "cognition", "agency", "consciousness", "mechanistic", "humanlike", "trait", "role",
        "reference", "moral", "thanks", "compliment", "care", "hostility", "personal-question", "identity-probe"]
BEL = {"experience", "cognition", "agency", "consciousness"}
SOC = {"reference", "trait", "humanlike", "thanks", "compliment", "care", "hostility", "personal-question"}
rng = random.Random(1)
BOOT = [[rng.choice(DONE) for _ in DONE] for _ in range(2000)]

# ------------------------------------------------------------------ labels per turn
def human_labels():
    out = collections.defaultdict(list)
    for key, t in gold["turns"].items():
        i, idx = key.rsplit(":", 1)
        if i in DONE:
            out[(i, int(idx))] += t.get("labels", [])
    return out


def model_labels(run):
    out = collections.defaultdict(list)
    for r in load(f"codings/anthro/{FRAME_SAMPLE}-{run}.jsonl"):
        if not r.get("none") and r["id"] in DONE:
            out[(r["id"], int(r["turn"]))].append(r)
    return out


H, M = human_labels(), {run: model_labels(run) for run in ("c1", "c2")}


def present(L, fam, pred=lambda l: True):
    return {k for k, ls in L.items() if any(l["family"] == fam and pred(l) for l in ls)}


# ------------------------------------------------------------------ statistics
def kappa2x2(ref, test, universe):
    n = len(universe)
    a = len(ref & test); b = len(test - ref); c = len(ref - test); d = n - a - b - c
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n ** 2
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def prf(ref, test):
    tp = len(ref & test)
    pr = tp / len(test) if test else float("nan")
    rc = tp / len(ref) if ref else float("nan")
    f1 = 2 * tp / (len(ref) + len(test)) if ref or test else float("nan")
    return pr, rc, f1


def pct(xs, q):
    xs = sorted(x for x in xs if not math.isnan(x))
    return xs[min(len(xs) - 1, max(0, int(round(q * (len(xs) - 1)))))] if xs else float("nan")


def boot_f1(ref, test, iid):
    by = collections.defaultdict(lambda: [0, 0, 0])
    for k in ref: by[iid(k)][0] += 1
    for k in test: by[iid(k)][1] += 1
    for k in ref & test: by[iid(k)][2] += 1
    vals = []
    for s in BOOT:
        r = sum(by[i][0] for i in s); t = sum(by[i][1] for i in s); m = sum(by[i][2] for i in s)
        vals.append(2 * m / (r + t) if r + t else float("nan"))
    return pct(vals, .025), pct(vals, .975)


def icc21(x, y):
    n = len(x)
    if n < 3:
        return float("nan")
    g = (sum(x) + sum(y)) / (2 * n)
    rm = [(a + b) / 2 for a, b in zip(x, y)]
    ssr = 2 * sum((m - g) ** 2 for m in rm); ssc = n * ((sum(x) / n - g) ** 2 + (sum(y) / n - g) ** 2)
    sst = sum((v - g) ** 2 for v in x + y); sse = sst - ssr - ssc
    msr, msc, mse = ssr / (n - 1), ssc, sse / (n - 1)
    den = msr + mse + 2 * (msc - mse) / n
    return (msr - mse) / den if den else float("nan")


def pearson(x, y):
    n = len(x)
    if n < 3:
        return float("nan")
    mx, my = sum(x) / n, sum(y) / n
    sx = math.sqrt(sum((v - mx) ** 2 for v in x)); sy = math.sqrt(sum((v - my) ** 2 for v in y))
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else float("nan")


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]: j += 1
        for k in range(i, j + 1): r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


spearman = lambda x, y: pearson(ranks(x), ranks(y))

# ------------------------------------------------------------------ report
n_lab = sum(len(v) for v in H.values())
p(f"# {GOLD}: coder `{CODER}` against the model (anthro and positivity)\n")
p(f"Frame: `codings/anthro/{FRAME_SAMPLE}-frame.jsonl`. Interviews marked done: {len(DONE)} of {len(frame)}; "
  f"participant turns in them: {len(TURNS)}. Human labels: {n_lab}. Codebook: {gold.get('codebook')}. "
  f"Labels saved {gold.get('updated_at')}. Script: `notes/anthropomorphism-gold-compare.py`.\n")
p("Unit: one participant turn x one family, over the done interviews. The human labels are the reference. "
  "Kappa counts every turn x family cell, absences included. F1 averages over turn-families, so interviews with "
  "many of them weigh more. Brackets: 95% bootstrap interval over interviews.\n")
p("```")
p(f"Turn-families: human {sum(len(present(H, f)) for f in FAMS)}, model c1 {sum(len(present(M['c1'], f)) for f in FAMS)}, "
  f"model c2 {sum(len(present(M['c2'], f)) for f in FAMS)}")
for scope, pred in (("any voice", lambda l: True), ("own voice", lambda l: l["voice"] == "own")):
    p(f"\nFamily presence per turn ({scope}), human as reference")
    p(f"  {'family':18s} {'human':>5s} | {'c1':>4s} {'prec':>5s} {'rec':>5s} {'F1':>5s} {'kappa':>6s} | {'c2':>4s} {'prec':>5s} {'rec':>5s} {'F1':>5s} {'kappa':>6s} | c1xc2 kappa | F1 c1 95%")
    U = set(TURNS)
    rows = [("all families", None)] + [(f, f) for f in FAMS]
    for label, fam in rows:
        if fam is None:
            ref = {(k, f) for f in FAMS for k in present(H, f, pred)}
            tests = {run: {(k, f) for f in FAMS for k in present(M[run], f, pred)} for run in M}
            Ux = {(k, f) for k in U for f in FAMS}; iid = lambda x: x[0][0]
        else:
            ref = present(H, fam, pred); tests = {run: present(M[run], fam, pred) for run in M}; Ux = U
            iid = lambda x: x[0]
            if not ref and not tests["c1"] and not tests["c2"]:
                continue
        cells = []
        for run in ("c1", "c2"):
            pr, rc, f1 = prf(ref, tests[run])
            cells.append(f"{len(tests[run]):>4d} {pr:5.2f} {rc:5.2f} {f1:5.2f} {kappa2x2(ref, tests[run], Ux):6.2f}")
        few = "  (under 10 human turns: no reading)" if fam and len(ref) < 10 else ""
        ci = "" if few else "[{:.2f}, {:.2f}]".format(*boot_f1(ref, tests["c1"], iid))
        p(f"  {label:18s} {len(ref):>5d} | {cells[0]} | {cells[1]} | {kappa2x2(tests['c1'], tests['c2'], Ux):11.2f} | {ci}{few}")

# voice / polarity / target on turn-families both sides hold exactly once
p("\nCodes where human and model each hold one label of a family in the same turn")
p(f"  {'dimension':10s} {'run':>3s} {'pairs':>5s} {'agree':>6s}")
for run in ("c1", "c2"):
    pairs = []
    for k in TURNS:
        for f in FAMS:
            hl = [l for l in H.get(k, []) if l["family"] == f]; ml = [l for l in M[run].get(k, []) if l["family"] == f]
            if len(hl) == 1 and len(ml) == 1:
                pairs.append((hl[0], ml[0]))
    for d in ("voice", "polarity", "target"):
        ag = sum(a[d] == b[d] for a, b in pairs)
        p(f"  {d:10s} {run:>3s} {len(pairs):>5d} {ag / len(pairs) if pairs else float('nan'):6.2f}")

# indices
idx = {
    "belief index": lambda l: l["voice"] == "own" and l["family"] in BEL and l["polarity"] in ("affirmed", "uncertain"),
    "social index": lambda l: l["voice"] == "own" and (l["family"] in SOC or (l["family"] == "role" and l["role_type"] not in ("instrument", "not-role", ""))),
    "desire count": lambda l: l["voice"] == "desired",
    "mechanistic (own voice)": lambda l: l["voice"] == "own" and l["family"] == "mechanistic",
}
p(f"\nInterview level: turns with a qualifying label per 1,000 participant characters, base: {len(DONE)} done interviews")
p(f"  {'measure':26s} {'ICC c1':>7s} {'ICC c2':>7s} {'r c1':>6s} {'mean human':>10s} {'mean c1':>8s}")
for name, fn in idx.items():
    def rate(L):
        return [1000 * sum(1 for k, ls in L.items() if k[0] == i and any(fn(l) for l in ls)) / max(CHARS[i], 1) for i in DONE]
    h_, c1, c2 = rate(H), rate(M["c1"]), rate(M["c2"])
    p(f"  {name:26s} {icc21(h_, c1):7.2f} {icc21(h_, c2):7.2f} {pearson(h_, c1):6.2f} {sum(h_) / len(h_):10.2f} {sum(c1) / len(c1):8.2f}")

# ratings
VAL = {"positive": 1, "negative": -1, "mixed": 0, "neutral": 0}
AI = {"interviewer", "claude", "chatgpt", "gemini", "other-platform", "ai-general"}
groups = {"rating_ai": lambda s: s["target"] in AI, "rating_society": lambda s: s["target"] == "ai-society",
          "rating_nonai": lambda s: s["target"] == "non-ai"}
p("\nRatings against model net valence (affect codings), Spearman rho over interviews with both values")
p(f"  {'rating':16s} {'n':>3s} {'rho c1':>7s} {'rho c2':>7s}   human ratings (-2..+2, none)")
aff = {run: [s for s in load(f"codings/affect/{FRAME_SAMPLE}-{run}.jsonl") if not s.get("none")] for run in ("c1", "c2")}
for k, keep in groups.items():
    nets = {}
    for run, S in aff.items():
        d = collections.defaultdict(list)
        for s in S:
            if s["id"] in DONE and s["holder"] in ("participant", "we") and s["polarity"] == "affirmed" and keep(s):
                d[s["id"]].append(VAL[s["valence"]])
        nets[run] = {i: sum(v) / len(v) for i, v in d.items()}
    hr = {i: gold["interviews"][i].get(k) for i in DONE}
    ok = [i for i in DONE if isinstance(hr[i], (int, float)) and i in nets["c1"] and i in nets["c2"]]
    dist = collections.Counter(str(v) for v in hr.values())
    rho = [spearman([hr[i] for i in ok], [nets[r][i] for i in ok]) for r in ("c1", "c2")]
    few = "  (n < 10: no reading)" if len(ok) < 10 else ""
    p(f"  {k:16s} {len(ok):>3d} {rho[0]:7.2f} {rho[1]:7.2f}   {dict(sorted(dist.items()))}{few}")
p("```")

# ------------------------------------------------------------------ disagreements for reading
path = f"codings/anthro/{GOLD}-{CODER}-disagreements.csv"
with open(path, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "turn", "family", "human", "c1", "c2", "human_labels", "c1_spans", "turn_text"])
    for k in sorted(TURNS, key=lambda k: (DONE.index(k[0]), k[1])):
        for f in FAMS:
            hv = f in {l["family"] for l in H.get(k, [])}
            mv = [f in {l["family"] for l in M[r].get(k, [])} for r in ("c1", "c2")]
            if hv != mv[0] or hv != mv[1]:
                w.writerow([k[0], k[1], f, int(hv), int(mv[0]), int(mv[1]),
                            "; ".join(f"{l['voice']}/{l['polarity']}/{l['target']}" for l in H.get(k, []) if l["family"] == f),
                            "; ".join(f"{l['span']} [{l['voice']}/{l['polarity']}/{l['target']}]" for l in M["c1"].get(k, []) if l["family"] == f),
                            TEXT[k]])
p(f"\nTurn-families where the human and a model run differ: `{path}`.")
open(f"codings/anthro/{GOLD}-{CODER}-compare.md", "w").write(buf.getvalue())
print(f"\nwrote codings/anthro/{GOLD}-{CODER}-compare.md")
