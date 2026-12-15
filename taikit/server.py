"""Local web explorer: ./tai serve, then open http://127.0.0.1:8765

Standard library HTTP server plus the same Corpus the CLI uses. Read-only, except that the
gold-set labelling page (/gold) saves a coder's labels to codings/anthro/<sample>-<coder>.json.
Binds to localhost by default. Each request runs on its own DuckDB cursor.
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np
import pandas as pd

from .config import EXPLORE_URL, QUESTIONS, ROOT
from .query import Corpus, Filters

WEB = Path(__file__).resolve().parent / "web"

# Gold-set labelling (/gold): one frame of whole interviews, labelled blind by a human coder.
# The page never receives model codings; it reads only the frame and the codebook.
GOLD_DIR = ROOT / "codings" / "anthro"
GOLD_SAMPLES = {"gold-01": "agree-01"}  # gold sample -> frame it labels
GOLD_CODEBOOK = "anthro"
NAME_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,30}")


def _gold_paths(sample: str, coder: str = "") -> tuple[Path, Path | None]:
    if sample not in GOLD_SAMPLES:
        raise SystemExit(f"unknown gold sample {sample!r}")
    if coder and not NAME_RE.fullmatch(coder):
        raise SystemExit("coder name: lowercase letters, digits and hyphens, up to 31 characters")
    frame = GOLD_DIR / f"{GOLD_SAMPLES[sample]}-frame.jsonl"
    return frame, (GOLD_DIR / f"{sample}-{coder}.json") if coder else None


def _clean(v):
    """Make pandas/numpy values JSON-safe."""
    if isinstance(v, pd.DataFrame):
        return [_clean(r) for r in v.to_dict("records")]
    if isinstance(v, dict):
        return {str(k): _clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_clean(x) for x in v]
    if isinstance(v, np.ndarray):
        return [_clean(x) for x in v.tolist()]
    if isinstance(v, np.generic):
        v = v.item()
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return None
    if v is pd.NA or v is pd.NaT:
        return None
    return v


def _filters(qs: dict) -> Filters:
    def lst(k):
        return [x for x in (qs.get(k, [""])[0] or "").split(",") if x]

    def flag(k):
        return qs.get(k, ["0"])[0] in ("1", "true", "on")

    return Filters(lang=lst("lang"), country=lst("country"), region=lst("region"),
                   main_only=flag("main"), grep=qs.get("grep", [None])[0] or None,
                   min_words=int(qs.get("minw", ["0"])[0] or 0),
                   exclude_cw=flag("nocw"), complete_only=flag("complete"))


class Handler(BaseHTTPRequestHandler):
    corpus: Corpus = None  # set in serve()

    def log_message(self, fmt, *args):  # quieter console
        if "/api/" in (self.path or "") and " 200 " not in (fmt % args):
            sys.stderr.write("%s\n" % (fmt % args))

    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200):
        self._send(code, json.dumps(_clean(obj), ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def do_GET(self):
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            return self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        if url.path in ("/gold", "/gold.html"):
            return self._send(200, (WEB / "gold.html").read_bytes(), "text/html; charset=utf-8")
        if not url.path.startswith("/api/"):
            return self._send(404, b"not found", "text/plain")
        qs = parse_qs(url.query)
        name = url.path[len("/api/"):]
        c = self.corpus.cursor()
        try:
            fn = getattr(self, "api_" + name, None)
            if fn is None:
                return self._json({"error": f"unknown endpoint {name}"}, 404)
            return self._json(fn(c, qs))
        except SystemExit as e:  # topic resolution and validation errors
            return self._json({"error": str(e)}, 400)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            return self._json({"error": f"{type(e).__name__}: {e}"}, 500)
        finally:
            c.con.close()

    def do_POST(self):
        url = urlparse(self.path)
        if url.path != "/api/gold_save":
            return self._json({"error": "unknown endpoint"}, 404)
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if not 0 < n <= 5_000_000:
                raise SystemExit("empty or oversized body")
            body = json.loads(self.rfile.read(n).decode("utf-8"))
            sample, coder = str(body.get("sample", "")), str(body.get("coder", ""))
            _, path = _gold_paths(sample, coder)
            if path is None:
                raise SystemExit("coder name required")
            doc = {"sample": sample, "frame": str(_gold_paths(sample)[0].relative_to(ROOT)),
                   "codebook": body.get("codebook"), "coder": coder,
                   "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "client_ts": body.get("client_ts"),
                   "turns": body.get("turns") or {}, "interviews": body.get("interviews") or {}}
            if not isinstance(doc["turns"], dict) or not isinstance(doc["interviews"], dict):
                raise SystemExit("turns and interviews must be objects")
            tmp = path.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, path)
            return self._json({"ok": True, "saved_at": doc["updated_at"], "file": str(path.relative_to(ROOT))})
        except SystemExit as e:
            return self._json({"error": str(e)}, 400)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            return self._json({"error": f"{type(e).__name__}: {e}"}, 500)

    # ------------------------------------------------------------- gold set
    def api_gold_frame(self, c: Corpus, qs):
        """Frame interviews and codebook definitions for the labelling page. No model codings."""
        from .coding import load_codebook
        sample = qs.get("sample", ["gold-01"])[0]
        frame, _ = _gold_paths(sample)
        rows = [json.loads(l) for l in frame.read_text(encoding="utf-8").splitlines() if l.strip()]
        cw = dict(c.con.execute("SELECT id, has_cw FROM interviews WHERE id IN (SELECT unnest(?))",
                                [[r["id"] for r in rows]]).fetchall())
        cb = load_codebook(GOLD_CODEBOOK)
        dims = {k: {"label": d.get("label"), "question": d.get("question"), "rules": d.get("rules", ""),
                    "codes": [{"code": x["code"], "definition": x.get("definition", "")} for x in d.get("code", [])]}
                for k, d in cb["dims"].items()}
        return {"sample": sample, "frame": str(frame.relative_to(ROOT)),
                "codebook": f"{cb['name']}@{cb['version']}", "instructions": cb.get("instructions", ""),
                "dims": dims,
                "interviews": [{"id": r["id"], "n": r["n"], "user_chars": r["user_chars"],
                                "has_cw": bool(cw.get(r["id"])), "turns": r["turns"]} for r in rows]}

    def api_gold_load(self, c: Corpus, qs):
        _, path = _gold_paths(qs.get("sample", ["gold-01"])[0], qs.get("coder", [""])[0])
        if path is None:
            raise SystemExit("coder name required")
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    # ------------------------------------------------------------- endpoints
    def api_meta(self, c: Corpus, qs):
        meta = dict(c.con.execute("SELECT key, value FROM meta").fetchall())
        langs = c.sql("SELECT language AS code, any_value(language_name) AS name, count(*) AS n "
                      "FROM interviews GROUP BY 1 ORDER BY n DESC")
        regions = c.sql("SELECT region AS name, count(*) AS n FROM interviews GROUP BY 1 ORDER BY n DESC")
        countries = c.sql("SELECT country AS code, any_value(country_name) AS name, count(*) AS n "
                          "FROM interviews GROUP BY 1 ORDER BY n DESC")
        lenses = [{"name": k, "title": v.get("name", k), "description": v.get("description", "")}
                  for k, v in c.lenses().items()]
        return {
            "n_interviews": int(meta["n_interviews"]), "built_at": meta["built_at"],
            "default_topic": c.settings.default_topic, "explore_url": EXPLORE_URL,
            "questions": [{"q": qq.q, "title": qq.title, "asked": qq.asked,
                           "taxonomies": [{"qkey": t.qkey, "list": t.list} for t in qq.taxonomies]}
                          for qq in QUESTIONS],
            "languages": langs, "regions": regions, "countries": countries, "lenses": lenses,
        }

    def api_taxonomy(self, c: Corpus, qs):
        return c.sql("SELECT slug, q, qkey, list, path, depth, label, parent_slug, n, n_main, "
                     "n_answered, share_of_answered FROM taxonomy ORDER BY qkey, path")

    def api_overview(self, c: Corpus, qs):
        topic = c.topic(qs.get("t", [None])[0])
        ov = c.overview(topic, _filters(qs))
        ov["spec"] = topic.spec
        ov["description"] = topic.description
        ov["slugs"] = topic.slugs
        return ov

    def api_segments(self, c: Corpus, qs):
        topic = c.topic(qs.get("t", [None])[0])
        f = _filters(qs)
        n = min(int(qs.get("n", ["20"])[0]), 200)
        page = c.segments(topic, f, n=n, offset=int(qs.get("offset", ["0"])[0]),
                          seed=qs.get("seed", ["1"])[0], order=qs.get("order", ["random"])[0])
        return {"total": c.count(topic, f), "rows": page}

    def api_breakdown(self, c: Corpus, qs):
        topic = c.topic(qs.get("t", [None])[0])
        f = _filters(qs)
        by = qs.get("by", ["language"])[0]
        df = c.breakdown(topic, f, by, min_base=int(qs.get("min_base", ["100"])[0]))
        _, _, base_label = c.base_sql(topic, f)
        return {"by": by, "base_label": base_label, "rows": df}

    def api_cooccur(self, c: Corpus, qs):
        topic = c.topic(qs.get("t", [None])[0])
        df = c.cooccur(topic, _filters(qs), min_n=int(qs.get("min_n", ["30"])[0]),
                       qkey=qs.get("q", [None])[0] or None, max_depth=int(qs.get("depth", ["2"])[0]))
        if qs.get("sort", ["lift"])[0] == "n":
            df = df.sort_values("n_topic", ascending=False)
        return {"rows": df.head(int(qs.get("top", ["60"])[0]))}

    def api_interview(self, c: Corpus, qs):
        tr = c.transcript(qs.get("id", [""])[0])
        return {"meta": tr["meta"], "turns": tr["turns"], "tags": tr["tags"]}

    def api_search(self, c: Corpus, qs):
        pattern = qs.get("pattern", [""])[0]
        if not pattern:
            raise SystemExit("Enter a pattern")
        t = qs.get("t", [None])[0]
        topic = c.topic(t) if t else None
        q = qs.get("q", [None])[0]
        sample, summ = c.search(pattern, topic, _filters(qs), q=int(q) if q else None,
                                role=qs.get("role", ["user"])[0], n=min(int(qs.get("n", ["50"])[0]), 300),
                                seed=qs.get("seed", [None])[0])
        return {"rows": sample, **summ}


def serve(host: str = "127.0.0.1", port: int = 8765):
    Handler.corpus = Corpus()
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"Explorer running at http://{host}:{port}  (Ctrl-C to stop)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
