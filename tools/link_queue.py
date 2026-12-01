#!/usr/bin/env python3
"""The work queue for unlinked footnotes (data/link-queue.json), fed by Claude API hunts.

Usage:
  python3 tools/link_queue.py merge            # fold collected batch results (data/batches/*.jsonl) into the queue
  python3 tools/link_queue.py next [N]         # the next N notes ready to write up (a hunt found the passage)
  python3 tools/link_queue.py done ID [ID...]  # mark notes done once their footnote links to a source page
  python3 tools/link_queue.py retry            # list works whose hunt found nothing (candidates for round 2)
  python3 tools/link_queue.py summary

A hunt result is a first draft: the anchor line is confirmed by grep in the OCR when merged ("anchor_in_ocr"),
but the passage must still be read on the page image before anything goes on the site.
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "data" / "link-queue.json"
BOOKS = ROOT / "cache" / "books"


def load():
    return json.loads(QUEUE.read_text(encoding="utf-8"))


def save(q):
    QUEUE.write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")


def parse(text):
    m = re.search(r"\{.*\}", text or "", re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        return None


def in_ocr(ident, anchor):
    p = BOOKS / f"{ident}.txt"
    if not anchor or not p.exists():
        return None
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    book = norm(p.read_text(encoding="utf-8", errors="replace"))
    lines = [norm(l) for l in anchor.splitlines() if len(norm(l)) > 8]
    return bool(lines) and all(l in book for l in lines)


def merge():
    q = load()
    by_id = {n["id"]: n for n in q["notes"]}
    seen = set(q.get("_merged", []))
    added = 0
    for f in sorted((ROOT / "data" / "batches").glob("msgbatch_*.jsonl")):
        if f.name in seen:
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            meta = r.get("meta", {})
            note = by_id.get(meta.get("note"))
            if not note:
                continue
            w = note["works"][meta["work"]]
            ans = parse(r.get("text")) if r["result"] == "succeeded" else None
            hunt = {"round": meta.get("round"), "archive_id": meta.get("archive_id"), "result": r["result"]}
            if ans:
                hunt.update(ans)
                hunt["anchor_in_ocr"] = in_ocr(meta.get("archive_id"), ans.get("anchor", ""))
                if ans.get("terms"):
                    w["terms"] = ans["terms"]
            w.setdefault("hunts", []).append(hunt)
            if ans and ans.get("found") in ("yes", "partial") and note["state"] == "todo":
                note["state"] = "hunted"
            added += 1
        seen.add(f.name)
    q["_merged"] = sorted(seen)
    save(q)
    print(f"merged {added} hunt results")


def next_(n):
    q = load()
    ready = [x for x in q["notes"] if x["state"] == "hunted"]
    for x in ready[:n]:
        print(f"== {x['id']} (priority {x['priority']}, {x['kind']})")
        for w in x["works"]:
            h = (w.get("hunts") or [{}])[-1]
            print(f"   {w.get('author', '')}, {w.get('title', '')} [{w.get('lecky_locator', '')}] "
                  f"status={w.get('status')} slug={w.get('existing_slug')}")
            if h.get("found"):
                print(f"     found={h['found']} id={h.get('archive_id')} page={h.get('page')} "
                      f"anchor_in_ocr={h.get('anchor_in_ocr')}\n     anchor: {h.get('anchor', '')!r}\n     {h.get('match', '')}")
    print(f"{len(ready)} notes ready")


def done(ids):
    q = load()
    for x in q["notes"]:
        if x["id"] in ids:
            x["state"] = "done"
    save(q)


def retry():
    for x in load()["notes"]:
        if x["state"] not in ("todo", "hunted"):
            continue
        for w in x["works"]:
            h = (w.get("hunts") or [{}])[-1]
            if h.get("found") == "no":
                print(f"{x['id']}\t{w.get('title', '')}\t{h.get('archive_id')}\tterms={w.get('terms')}")


def summary():
    q = load()["notes"]
    print(collections.Counter(x["state"] for x in q))
    print(collections.Counter((w.get("hunts") or [{}])[-1].get("found", "not hunted")
                              for x in q if x["state"] != "skip" for w in x["works"] if w.get("status") == "online"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "summary"
    if cmd == "merge":
        merge()
    elif cmd == "next":
        next_(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    elif cmd == "done":
        done(set(sys.argv[2:]))
    elif cmd == "retry":
        retry()
    else:
        summary()
