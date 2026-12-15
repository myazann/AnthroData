"""Agreement between two independent coders on one frame, for the span codebooks anthro and affect.

Run: .venv/bin/python -I notes/anthropomorphism-agreement.py [sample] [codebooks] [coder-1 coder-2]
     defaults: agree-01 anthro,affect agree-01-c1 agree-01-c2. A coder is a file stem in codings/<cb>/,
     e.g. a local-model run: ... agree-01 anthro,affect agree-01-c1 agree-01-qwen4
Reads  codings/<cb>/<sample>-frame.jsonl, codings/<cb>/<sample>-c1.jsonl and -c2.jsonl, for cb = anthro, affect.
Writes codings/anthro/<sample>-summary.md (both codebooks) and codings/<cb>/<sample>-disagreements.csv.

Method
- Two spans match when they sit in the same participant turn and share at least one character. Matching is
  one-to-one, greedy by shared characters as a share of the shorter span.
- Detection agreement for a code = 2 x matched / (coder-1 spans + coder-2 spans): positive specific agreement,
  the F1 of one coder against the other (Hripcsak & Rothschild 2005). It averages over spans, so interviews with
  many spans weigh more. It needs no count of negatives, which free spans do not have.
- Code agreement (Cohen's kappa) uses matched pairs only. It is conditional on both coders finding the span.
- Interview-level agreement: ICC(2,1), absolute agreement, single rater (Shrout & Fleiss 1979), over interviews.
- 95% intervals: percentile bootstrap over interviews, 2,000 resamples, seed 1.
"""
import sys, os, json, csv, io, math, random, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SAMPLE = sys.argv[1] if len(sys.argv) > 1 else "agree-01"
ONLY = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else {"anthro", "affect"}   # e.g. "anthro"
C1 = sys.argv[3] if len(sys.argv) > 3 else f"{SAMPLE}-c1"
C2 = sys.argv[4] if len(sys.argv) > 4 else f"{SAMPLE}-c2"
DEFAULT_PAIR = (C1, C2) == (f"{SAMPLE}-c1", f"{SAMPLE}-c2")
TAG = SAMPLE if DEFAULT_PAIR else f"{C1}--vs--{C2}"     # names the output files
B_REPS, SEED = 2000, 1
buf = io.StringIO()


def p(*a):
    print(*a)
    print(*a, file=buf)


def load(path):
    return [json.loads(l) for l in open(path) if l.strip()]


frame = load(f"codings/anthro/{SAMPLE}-frame.jsonl")
IDS = [r["id"] for r in frame]
N = len(IDS)
CHARS = {r["id"]: r["user_chars"] for r in frame}
TEXT = {r["id"]: {t["idx"]: t["text"] for t in r["turns"] if t["role"] == "user"} for r in frame}
rng = random.Random(SEED)
BOOT = [[rng.choice(IDS) for _ in IDS] for _ in range(B_REPS)]


def spans(recs):
    out = []
    for r in recs:
        if r.get("none"):
            continue
        r = dict(r, turn=int(r["turn"]), flags=r.get("flags") or [])
        i = TEXT[r["id"]][r["turn"]].find(r["span"])
        r["_s"], r["_e"] = i, i + len(r["span"])
        out.append(r)
    return out


def match(A, B, same=None, prefer=None):
    """One-to-one matches (i, j). `same`: field that must be equal. `prefer`: field whose equality wins ties."""
    cand = []
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            if a["id"] != b["id"] or a["turn"] != b["turn"] or (same and a[same] != b[same]):
                continue
            ov = min(a["_e"], b["_e"]) - max(a["_s"], b["_s"])
            if ov > 0:
                share = ov / min(a["_e"] - a["_s"], b["_e"] - b["_s"])
                cand.append((bool(prefer) and a[prefer] == b[prefer], share, i, j))
    used_a, used_b, pairs = set(), set(), []
    for _, _, i, j in sorted(cand, reverse=True):
        if i not in used_a and j not in used_b:
            used_a.add(i); used_b.add(j); pairs.append((i, j))
    return pairs


def pct(xs, q):
    xs = sorted(x for x in xs if not math.isnan(x))
    return xs[min(len(xs) - 1, max(0, int(round(q * (len(xs) - 1)))))] if xs else float("nan")


def ci(stat, per_id):
    """Percentile bootstrap over interviews for a statistic of per-interview tallies."""
    vals = [stat([per_id[i] for i in s]) for s in BOOT]
    return pct(vals, .025), pct(vals, .975)


def f1(rows):
    nA = sum(r[0] for r in rows); nB = sum(r[1] for r in rows); m = sum(r[2] for r in rows)
    return 2 * m / (nA + nB) if nA + nB else float("nan")


def detection(A, B, field=None, code=None, prefer=None):
    """Per-interview (nA, nB, matched) for spans with field == code (all spans when field is None)."""
    if field:
        A = [a for a in A if a[field] == code]; B = [b for b in B if b[field] == code]
    pairs = match(A, B, same=field, prefer=prefer)
    per = {i: [0, 0, 0] for i in IDS}
    for a in A: per[a["id"]][0] += 1
    for b in B: per[b["id"]][1] += 1
    for i, _ in pairs: per[A[i]["id"]][2] += 1
    return per


def det_line(label, per):
    rows = list(per.values())
    nA, nB, m = (sum(r[k] for r in rows) for k in range(3))
    est = f1(rows)
    lo, hi = ci(f1, per) if nA + nB else (float("nan"),) * 2
    few = "  (fewer than 10 spans per coder: no reading)" if max(nA, nB) < 10 else ""
    p(f"  {label:20s} {nA:>5d} {nB:>5d} {m:>7d}   {est:5.2f}  [{lo:4.2f}, {hi:4.2f}]{few}")


def kappa(pairs):
    n = len(pairs)
    if n == 0:
        return float("nan"), float("nan"), 0
    po = sum(a == b for a, b in pairs) / n
    ca = collections.Counter(a for a, _ in pairs); cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan"), n


def icc21(x, y):
    n = len(x)
    if n < 3:
        return float("nan")
    rows = list(zip(x, y)); g = (sum(x) + sum(y)) / (2 * n)
    rm = [(a + b) / 2 for a, b in rows]; cm = [sum(x) / n, sum(y) / n]
    ssr = 2 * sum((m - g) ** 2 for m in rm); ssc = n * sum((m - g) ** 2 for m in cm)
    sst = sum((v - g) ** 2 for r in rows for v in r); sse = sst - ssr - ssc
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


def interview_line(label, s1, s2, note=""):
    common = [i for i in IDS if i in s1 and i in s2]
    x = [s1[i] for i in common]; y = [s2[i] for i in common]
    est = icc21(x, y)
    per = {i: (s1.get(i), s2.get(i)) for i in IDS}
    def stat(rows):
        rows = [r for r in rows if r[0] is not None and r[1] is not None]
        return icc21([r[0] for r in rows], [r[1] for r in rows])
    lo, hi = ci(stat, per)
    m1 = sum(x) / len(x) if x else float("nan"); m2 = sum(y) / len(y) if y else float("nan")
    few = "  (n < 10: no reading)" if len(common) < 10 else ""
    p(f"  {label:38s} {len(common):>3d}   {est:5.2f}  [{lo:5.2f}, {hi:4.2f}]   {pearson(x, y):5.2f}   {m1:6.2f} {m2:6.2f}{few}")


def dims_table(P, dims, A, B):
    p(f"\n  {'dimension':14s} {'pairs':>5s} {'agree':>6s} {'kappa':>6s}")
    for d, cond in dims:
        prs = [(A[i][d], B[j][d]) for i, j in P if cond(A[i], B[j])]
        po, k, n = kappa(prs)
        p(f"  {d:14s} {n:>5d} {po:6.2f} {k:6.2f}")


def flags_table(P, A, B, codes):
    p(f"\n  {'flag':20s} {'c1':>4s} {'c2':>4s} {'both':>5s} {'pos. agreement':>15s}   (matched pairs)")
    for f in codes:
        a = sum(f in A[i]["flags"] for i, _ in P); b = sum(f in B[j]["flags"] for _, j in P)
        both = sum(f in A[i]["flags"] and f in B[j]["flags"] for i, j in P)
        p(f"  {f:20s} {a:>4d} {b:>4d} {both:>5d} {(2 * both / (a + b) if a + b else float('nan')):>15.2f}")


def confusions(P, A, B, d, k=8):
    c = collections.Counter((A[i][d], B[j][d]) for i, j in P if A[i][d] != B[j][d])
    p(f"\n  Most frequent {d} disagreements on matched pairs (coder 1 -> coder 2):")
    for (a, b), n in c.most_common(k):
        p(f"    {a} -> {b}: {n}")


def write_disagreements(cb, A, B, P, keys):
    path = f"codings/{cb}/{TAG}-disagreements.csv"
    mi = {i for i, _ in P}; mj = {j for _, j in P}
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "turn", "status", "differs_on", "span_c1", "span_c2"] + [f"{k}_c1" for k in keys]
                   + [f"{k}_c2" for k in keys] + ["notes_c1", "notes_c2"])
        rows = []
        for i, j in P:
            a, b = A[i], B[j]
            diff = [k for k in keys if a[k] != b[k]]
            if diff:
                rows.append([a["id"], a["turn"], "matched", " ".join(diff), a["span"], b["span"]]
                            + [a[k] for k in keys] + [b[k] for k in keys] + [a.get("notes", ""), b.get("notes", "")])
        for i, a in enumerate(A):
            if i not in mi:
                rows.append([a["id"], a["turn"], "c1 only", "", a["span"], ""] + [a[k] for k in keys]
                            + [""] * len(keys) + [a.get("notes", ""), ""])
        for j, b in enumerate(B):
            if j not in mj:
                rows.append([b["id"], b["turn"], "c2 only", "", "", b["span"]] + [""] * len(keys)
                            + [b[k] for k in keys] + ["", b.get("notes", "")])
        w.writerows(sorted(rows, key=lambda r: (IDS.index(r[0]), r[1])))
    return path


def coders(cb):
    r1 = load(f"codings/{cb}/{C1}.jsonl"); r2 = load(f"codings/{cb}/{C2}.jsonl")
    v = {r.get("codebook") for r in r1 + r2}
    if len(v) != 1:
        sys.exit(f"{cb}: records from more than one codebook version: {v}")
    return spans(r1), spans(r2), v.pop(), r1, r2


def overview(cb, A, B, ver, r1, r2):
    p(f"\n## {cb} ({ver})\n")
    p("```")
    for name, S, R in ((f"coder 1 ({C1})", A, r1), (f"coder 2 ({C2})", B, r2)):
        none = sum(1 for r in R if r.get("none"))
        lc = sum("low-confidence" in s["flags"] for s in S)
        p(f"{name}: {len(S)} spans, {len(S) / N:.1f} per interview, {none} interviews with no span, "
          f"low-confidence {lc} ({100 * lc / max(len(S), 1):.0f}% of spans)")


def always(a, b):
    return True


def have(cb):
    return all(os.path.exists(f"codings/{cb}/{c}.jsonl") for c in (C1, C2))


# ------------------------------------------------------------------ anthro
def section_anthro():
    A, B, ver, r1, r2 = coders("anthro")
    overview("anthro", A, B, ver, r1, r2)
    p(f"\nDetection agreement, base: spans of both coders in {N} interviews")
    p(f"  {'code':20s} {'c1':>5s} {'c2':>5s} {'matched':>7s}   {'F1':>5s}  95% interval")
    det_line("any span", detection(A, B, prefer="family"))
    det_line("any own-voice span", detection([a for a in A if a["voice"] == "own"], [b for b in B if b["voice"] == "own"], prefer="family"))
    fam_counts = collections.Counter(s["family"] for s in A + B)
    p("  same family required:")
    for fam, _ in fam_counts.most_common():
        det_line("  " + fam, detection(A, B, "family", fam))
    P = match(A, B, prefer="family")
    p(f"\nCode agreement on {len(P)} matched pairs (any family)")
    dims_table(P, [("family", always), ("target", always), ("voice", always), ("polarity", always),
                   ("hedge", always), ("figurative", always),
                   ("role_type", lambda a, b: "role" in (a["family"], b["family"]))], A, B)
    flags_table(P, A, B, ["low-confidence", "concessive", "mirrors-interviewer", "reported-act", "prompted", "uptake"])
    confusions(P, A, B, "family"); confusions(P, A, B, "voice", 5); confusions(P, A, B, "target", 5)

    BEL = {"experience", "cognition", "agency", "consciousness"}
    SOC = {"reference", "trait", "humanlike", "thanks", "compliment", "care", "hostility", "personal-question"}
    idx = {
        "belief index": lambda r: r["voice"] == "own" and r["family"] in BEL and r["polarity"] in ("affirmed", "uncertain"),
        "social index": lambda r: r["voice"] == "own" and (r["family"] in SOC or (r["family"] == "role" and r["role_type"] not in ("instrument", "not-role"))),
        "desire count": lambda r: r["voice"] == "desired",
        "mechanistic (own voice)": lambda r: r["voice"] == "own" and r["family"] == "mechanistic",
    }
    p(f"\nInterview-level agreement, spans per 1,000 participant characters, base: {N} interviews")
    p(f"  {'measure':38s} {'n':>3s}   {'ICC':>5s}  95% interval     {'r':>5s}   {'mean c1':>6s} {'mean c2':>6s}")
    for name, fn in idx.items():
        rate = lambda S: {i: 1000 * sum(1 for s in S if s["id"] == i and fn(s)) / max(CHARS[i], 1) for i in IDS}
        interview_line(name, rate(A), rate(B))
    p("```")
    anthro_keys = ["target", "family", "role_type", "polarity", "hedge", "figurative", "voice", "flags"]
    path_a = write_disagreements("anthro", A, B, P, anthro_keys)
    return path_a


# ------------------------------------------------------------------ affect
def section_affect():
    A, B, ver, r1, r2 = coders("affect")
    overview("affect", A, B, ver, r1, r2)
    p(f"\nDetection agreement, base: spans of both coders in {N} interviews")
    p(f"  {'code':20s} {'c1':>5s} {'c2':>5s} {'matched':>7s}   {'F1':>5s}  95% interval")
    det_line("any span", detection(A, B, prefer="kind"))
    for k in ("emotion", "evaluation"):
        det_line("kind " + k, detection(A, B, "kind", k))
    p("  same emotion category required:")
    EA = [a for a in A if a["kind"] == "emotion"]; EB = [b for b in B if b["kind"] == "emotion"]
    for c, _ in collections.Counter(s["category"] for s in EA + EB).most_common():
        det_line("  " + c, detection(EA, EB, "category", c))
    p("  same target required:")
    for t, _ in collections.Counter(s["target"] for s in A + B).most_common():
        det_line("  " + t, detection(A, B, "target", t))
    P = match(A, B, prefer="kind")
    p(f"\nCode agreement on {len(P)} matched pairs (any kind)")
    dims_table(P, [("kind", always), ("holder", always), ("target", always), ("valence", always),
                   ("intensity", always), ("time", always), ("polarity", always),
                   ("category", lambda a, b: "emotion" in (a["kind"], b["kind"])),
                   ("aspect", lambda a, b: "evaluation" in (a["kind"], b["kind"]))], A, B)
    flags_table(P, A, B, ["low-confidence", "prompted", "mirrors-interviewer", "relational"])
    confusions(P, A, B, "target"); confusions(P, A, B, "kind", 3); confusions(P, A, B, "category", 6)

    VAL = {"positive": 1, "negative": -1, "mixed": 0, "neutral": 0}
    AI = {"interviewer", "claude", "chatgpt", "gemini", "other-platform", "ai-general"}
    def net(S, keep):
        d = collections.defaultdict(list)
        for s in S:
            if s["holder"] in ("participant", "we") and s["polarity"] == "affirmed" and keep(s):
                d[s["id"]].append(VAL[s["valence"]])
        return {i: sum(v) / len(v) for i, v in d.items()}
    p("\nInterview-level agreement, net valence (mean of +1/-1/0 over the participant's or 'we' affirmed spans);")
    p("n = interviews that both coders gave at least one span for that target")
    p(f"  {'measure':38s} {'n':>3s}   {'ICC':>5s}  95% interval     {'r':>5s}   {'mean c1':>6s} {'mean c2':>6s}")
    for name, keep in (("toward AI (named or in general)", lambda s: s["target"] in AI),
                       ("same, relational spans removed", lambda s: s["target"] in AI and "relational" not in s["flags"]),
                       ("all targets", lambda s: True),
                       ("non-AI subjects", lambda s: s["target"] == "non-ai")):
        interview_line(name, net(A, keep), net(B, keep))
    p("```")
    affect_keys = ["kind", "holder", "target", "valence", "intensity", "category", "aspect", "time", "polarity", "flags"]
    path_e = write_disagreements("affect", A, B, P, affect_keys)
    return path_e


# ------------------------------------------------------------------ run
p(f"# {SAMPLE}: agreement between two independent coders ({C1} vs {C2})\n")
p(f"Frame: {N} random English interviews outside dev-01 (`codings/anthro/{SAMPLE}-frame.jsonl`). "
  + ("Each codebook was applied by two coding agents that saw only the codebook and the frame. " if DEFAULT_PAIR else
     f"Coder 1: `{C1}`; coder 2: `{C2}` (files in codings/<codebook>/). ")
  + "Script: `notes/anthropomorphism-agreement.py`.\n")
p("Detection agreement = 2 x matched / (c1 spans + c2 spans); it averages over spans, so interviews with many "
  "spans weigh more. Kappa uses matched pairs only. ICC(2,1) averages over interviews scored by both coders. "
  "Brackets: 95% bootstrap interval over interviews.")

paths = []
for cb, section in (("anthro", section_anthro), ("affect", section_affect)):
    if cb in ONLY and have(cb):
        paths.append(section())
    else:
        p(f"\n## {cb}\n\nNot included in this run.")
p("\nDisagreement lists for reading: " + ", ".join(f"`{x}`" for x in paths) + ".")
open(f"codings/anthro/{TAG}-summary.md", "w").write(buf.getvalue())
print(f"\nwrote codings/anthro/{TAG}-summary.md")
