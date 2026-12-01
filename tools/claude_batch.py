#!/usr/bin/env python3
"""Overnight jobs through the Message Batches API: half price, results usually within an hour (24 h at most),
kept by Anthropic for 29 days. The submitting session can end; any later session collects.

Usage:
  python3 tools/claude_batch.py submit jobs.jsonl --label "hunts 2 Dec" --max-usd 15
  python3 tools/claude_batch.py status              # every batch in notes/api-batches.tsv
  python3 tools/claude_batch.py collect             # fetch all ended, uncollected batches

jobs.jsonl: one JSON object per line:
  {"id": "vol1-ch1#61", "prompt": "...", "text_file": "path/to/ocr.txt" (optional, appended after the prompt),
   "images": ["page.jpg", ...] (optional), "system": "..." (optional), "effort": "medium" (optional),
   "meta": {...} (optional, copied into the results)}

submit estimates the cost (characters / 3 per input token, at the batch price) and refuses above --max-usd.
collect writes data/batches/<batch_id>.jsonl (id, meta, text, stop_reason, tokens, usd) and adds each request
to notes/api-spend.tsv at half price. Batches cannot use the server-side refusal fallback: a refused request
is marked "refusal" in the results; re-run it with tools/claude_api.py, which has the fallback.
Public-domain material only. Treat answers as first drafts; verify on the scan.
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_api  # noqa: E402  (ledger, image encoding, model and prices)

ROOT = claude_api.ROOT
BATCHES = ROOT / "notes" / "api-batches.tsv"
OUT = ROOT / "data" / "batches"
DISCOUNT = 0.5
HEAD = "batch_id\tsubmitted\tlabel\trequests\test_usd\tstatus\n"


def client():
    import anthropic
    key = os.environ.get("LECKY_ANTHROPIC_KEY")
    if not key:
        sys.exit("LECKY_ANTHROPIC_KEY is not set.")
    return anthropic.Anthropic(api_key=key)


def rows():
    if not BATCHES.exists():
        return []
    return [l.split("\t") for l in BATCHES.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]


def write_rows(rs):
    BATCHES.write_text(HEAD + "".join("\t".join(r) + "\n" for r in rs), encoding="utf-8")


def build(job, max_side):
    text = job["prompt"]
    if job.get("text_file"):
        raw = Path(job["text_file"]).read_text(encoding="utf-8", errors="replace")
        text += "\n\n" + re.sub(r"[ \t]+", " ", raw)
    content = [claude_api.image_block(p, max_side) for p in job.get("images", [])]
    content.append({"type": "text", "text": text})
    params = dict(model=claude_api.MODEL, max_tokens=job.get("max_tokens", 16000),
                  output_config={"effort": job.get("effort", "medium")},
                  messages=[{"role": "user", "content": content}])
    if job.get("system"):
        params["system"] = job["system"]
    chars = len(text) + len(job.get("system", "")) + 5000 * len(job.get("images", []))
    est = (chars / 3 * claude_api.PRICE_IN + 2000 * claude_api.PRICE_OUT) / 1e6 * DISCOUNT
    return params, est


def submit(a):
    from anthropic.types.messages.batch_create_params import Request
    jobs = [json.loads(l) for l in Path(a.jobs).read_text(encoding="utf-8").splitlines() if l.strip()]
    ids = [j["id"] for j in jobs]
    if len(set(ids)) != len(ids):
        sys.exit("Duplicate job ids.")
    reqs, total, meta = [], 0.0, {}
    for i, j in enumerate(jobs):
        params, est = build(j, a.max_side)
        total += est
        cid = f"r{i:04d}"  # custom_id allows only [a-zA-Z0-9_-]; map back via the manifest
        meta[cid] = {"id": j["id"], "meta": j.get("meta", {})}
        reqs.append(Request(custom_id=cid, params=params))
    print(f"{len(reqs)} requests, estimated ${total:.2f} at the batch price", file=sys.stderr)
    if total > a.max_usd:
        sys.exit(f"Estimate ${total:.2f} is over --max-usd {a.max_usd:.2f}; nothing submitted.")
    if a.dry_run:
        return
    b = client().messages.batches.create(requests=reqs)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{b.id}.manifest.json").write_text(json.dumps({"label": a.label, "requests": meta},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")
    rs = rows()
    rs.append([b.id, datetime.datetime.now().isoformat(timespec="seconds"), a.label, str(len(reqs)),
               f"{total:.2f}", "submitted"])
    write_rows(rs)
    print(b.id)


def status(a):
    c = client()
    for r in rows():
        if r[5] == "collected":
            print("\t".join(r))
            continue
        b = c.messages.batches.retrieve(r[0])
        n = b.request_counts
        print(f"{r[0]}\t{r[2]}\t{b.processing_status}\tok {n.succeeded} err {n.errored} "
              f"expired {n.expired} processing {n.processing}")


def collect(a):
    c, rs = client(), rows()
    for r in rs:
        if r[5] == "collected" or (a.batch_id and r[0] != a.batch_id):
            continue
        b = c.messages.batches.retrieve(r[0])
        if b.processing_status != "ended":
            print(f"{r[0]}: still {b.processing_status}")
            continue
        man = json.loads((OUT / f"{r[0]}.manifest.json").read_text(encoding="utf-8"))["requests"]
        out, spent = [], 0.0
        for res in c.messages.batches.results(r[0]):
            m = man.get(res.custom_id, {"id": res.custom_id, "meta": {}})
            rec = {"id": m["id"], "meta": m["meta"], "result": res.result.type}
            if res.result.type == "succeeded":
                msg = res.result.message
                u = msg.usage
                cache = getattr(u, "cache_read_input_tokens", 0) or 0
                usd = (u.input_tokens * claude_api.PRICE_IN + u.output_tokens * claude_api.PRICE_OUT
                       + cache * claude_api.PRICE_CACHE_READ) / 1e6 * DISCOUNT
                claude_api.record(f"batch {r[2]}: {m['id']}", u, msg.model, usd)
                spent += usd
                rec.update(stop_reason=msg.stop_reason, input_tokens=u.input_tokens,
                           output_tokens=u.output_tokens, usd=round(usd, 4),
                           text="".join(x.text for x in msg.content if x.type == "text"))
                if msg.stop_reason == "refusal":
                    rec["result"] = "refusal"
            elif res.result.type == "errored":
                rec["error"] = str(res.result.error)
            out.append(rec)
        (OUT / f"{r[0]}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out),
                                           encoding="utf-8")
        r[5] = "collected"
        bad = sum(x["result"] != "succeeded" for x in out)
        print(f"{r[0]} ({r[2]}): {len(out)} results, {bad} not succeeded, ${spent:.2f} -> data/batches/{r[0]}.jsonl")
    write_rows(rs)


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("submit")
    s.add_argument("jobs")
    s.add_argument("--label", required=True)
    s.add_argument("--max-usd", type=float, required=True, help="refuse if the estimate is higher")
    s.add_argument("--max-side", type=int, default=1568)
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(f=submit)
    sp.add_parser("status").set_defaults(f=status)
    cl = sp.add_parser("collect")
    cl.add_argument("batch_id", nargs="?")
    cl.set_defaults(f=collect)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
