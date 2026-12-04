#!/usr/bin/env python3
"""Build a batch of narrowed hunts (jobs.jsonl for tools/claude_batch.py) from data/link-queue.json.

For each queued note and each of its online works, the book's OCR is cut into ~3000-character blocks; blocks are
scored by search terms (the queue's "hunt" words, words Lecky quotes, any "terms" a previous round suggested;
long-s spellings matched too), and blocks that look like Lecky's page number are added. Only the best blocks
are sent (default about 40k characters, ~12k tokens), so a hunt costs a few cents at the batch price instead of
dollars for a whole book.

Usage:
  python3 tools/build_hunts.py --books DIR --out jobs.jsonl [--context ctx.json] [--ids vol1-ch1#61,...]
     [--max-chars 40000] [--round 1] [--force]
DIR holds <archive-id>.txt files (the _djvu.txt OCR); missing ones are downloaded into it (default cache/books,
which is git-ignored). --context is a JSON map id -> {"before": text before the
note marker, "note": note text}; by default it is read from the chapter files. Notes whose book file is missing are listed on stderr and skipped.
A work whose last two hunts both found nothing ("no", or a failed request) is not hunted again: it is listed on
stderr as "exhausted" for the owner's list. --force (or --ids) hunts it anyway, e.g. after a better scan is found.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set("""the and that which with from this they their have were been would there about into than them
these those other when what where while after before being under upon some such only also very more most
lecky's lecky says said book chapter passage find look page note work author quotes quoted where describes""".split())
BLOCK = 3000

SYSTEM = ("You search excerpts of the raw OCR of a public-domain book for the passage that W. E. H. Lecky "
          "(Rationalism in Europe, 1865) cites in a footnote. Excerpts are marked [block N]; they are not "
          "contiguous. Answer with ONE line of JSON and nothing else: {\"found\": \"yes\"|\"partial\"|\"no\", "
          "\"anchor\": 1-3 consecutive OCR lines copied verbatim, errors included, so grep finds them (\"\" if "
          "not found), \"page\": printed page number or running head seen near it (\"\" if none), "
          "\"match\": at most 40 words on how well it fits Lecky's words and any difference, "
          "\"terms\": if not found, 3-6 words in the book's own language and spelling likely to occur in the "
          "passage, for a new search}. Never guess: if the excerpts do not contain it, say \"no\".")


def terms_for(note, ctx):
    words = set()
    for src in (note.get("hunt", ""), ctx.get("note", "")):
        for q in re.findall(r"[‘'\"“]([^’'\"”]{4,80})[’'\"”]", src):
            words.update(w.lower() for w in re.findall(r"\w{5,}", q))
        words.update(w.lower() for w in re.findall(r"\w{6,}", note.get("hunt", "")))
    words.update(t.lower() for t in note.get("terms", []))
    return [w for w in words if w not in STOP and not w.isdigit()][:25]


def pattern(w):
    # OCR of old type reads long s as f: match either
    return re.compile(re.sub("s", "[sf]", re.escape(w)), re.I)


def pages_for(locators):
    ps = set()
    for loc in locators:
        for a, b in re.findall(r"(\d{1,4})(?:\s*[-–]\s*(\d{1,4}))?", loc or ""):
            a = int(a)
            ps.add(a)
            if b and int(b) - a < 10:
                ps.update(range(a, int(b) + 1))
    return ps


def select(text, terms, pages, max_chars):
    text = re.sub(r"[ \t]+", " ", text)
    blocks = [text[i:i + BLOCK] for i in range(0, len(text), BLOCK)]
    pats = [pattern(t) for t in terms]
    score = [sum(len(p.findall(b)) for p in pats) for b in blocks]
    chosen = set()
    for p in pages:
        rx = re.compile(r"(?m)^\s*(?:\S+\s+){0,6}%d\s*$|^\s*%d(?:\s+\S+){0,6}\s*$" % (p, p))
        for i, b in enumerate(blocks):
            if rx.search(b):
                chosen.update({i, i + 1} & set(range(len(blocks))))
    limit = max_chars // BLOCK
    for i in sorted(range(len(blocks)), key=lambda i: -score[i]):
        if len(chosen) >= limit or score[i] == 0:
            break
        chosen.add(i)
    chosen = sorted(chosen)[: limit + 4]
    return "\n\n".join(f"[block {i}]\n{blocks[i]}" for i in chosen), len(chosen)


def fetch(ident, books):
    import time
    import urllib.parse
    import urllib.request
    p = Path(books) / f"{ident}.txt"
    if p.exists() and p.stat().st_size > 20000:
        return p
    p.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):  # archive.org sometimes returns a tiny error page
        try:
            with urllib.request.urlopen(f"https://archive.org/download/{ident}/{ident}_djvu.txt", timeout=120) as r:
                b = r.read()
            if len(b) > 20000:
                p.write_bytes(b)
                return p
        except Exception:
            pass
        time.sleep(4 * (attempt + 1))
    # Uploads made from a PDF name their files after the PDF (e.g. upper case), not after the item id.
    try:
        import json
        with urllib.request.urlopen(f"https://archive.org/metadata/{ident}/files", timeout=60) as r:
            names = [f["name"] for f in json.load(r).get("result", []) if f["name"].endswith("_djvu.txt")]
        for name in names[:1]:
            with urllib.request.urlopen(f"https://archive.org/download/{ident}/{urllib.parse.quote(name)}", timeout=300) as r:
                b = r.read()
            if len(b) > 20000:
                p.write_bytes(b)
                return p
    except Exception:
        pass
    return None


def chapter_context():
    """id -> {"before": 300 characters before the note marker, "note": note text}, from the chapter files."""
    out = {}
    strip = lambda x: re.sub(r"<[^>]+>", "", x).strip()
    for f in sorted((ROOT / "content" / "rationalism").glob("vol*-ch*.md")):
        s = f.read_text(encoding="utf-8")
        for num, t in re.findall(r"(?m)^\[\^(\d+)\]:(.*)$", s):
            i = s.find(f"[^{num}]")
            while i != -1 and s.startswith(":", i + len(num) + 3):
                i = s.find(f"[^{num}]", i + 1)
            out[f"{f.stem}#{num}"] = {"before": strip(s[max(0, i - 300):i]) if i != -1 else "", "note": strip(t)[:800]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--books", default=str(ROOT / "cache" / "books"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--context")
    ap.add_argument("--ids")
    ap.add_argument("--max-chars", type=int, default=40000)
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--force", action="store_true", help="also hunt works whose last two hunts found nothing")
    a = ap.parse_args()
    queue = json.loads((ROOT / "data" / "link-queue.json").read_text(encoding="utf-8"))["notes"]
    ctxs = json.loads(Path(a.context).read_text(encoding="utf-8")) if a.context else chapter_context()
    want = set(a.ids.split(",")) if a.ids else None
    n = skipped = exhausted = 0
    with open(a.out, "w", encoding="utf-8") as out:
        for note in queue:
            if note["state"] != "todo" or (want and note["id"] not in want):
                continue
            ctx = ctxs.get(note["id"], {})
            for k, w in enumerate(note["works"]):
                if w.get("status") != "online" or not w.get("ids"):
                    continue
                last2 = (w.get("hunts") or [])[-2:]
                if (len(last2) == 2 and not a.force and not want
                        and all(h.get("found") not in ("yes", "partial") for h in last2)):
                    exhausted += 1
                    print(f"exhausted (two empty hunts): {note['id']} {w.get('author', '')}, {w.get('title', '')[:60]}",
                          file=sys.stderr)
                    continue
                book = fetch(w["ids"][0], a.books)
                if not book:
                    skipped += 1
                    print(f"no text: {note['id']} {w['ids'][0]}", file=sys.stderr)
                    continue
                terms = terms_for({**note, "terms": w.get("terms", [])}, ctx)
                excerpt, nb = select(book.read_text(encoding="utf-8", errors="replace"), terms,
                                     pages_for([w.get("lecky_locator", "")]), a.max_chars)
                if not nb:
                    skipped += 1
                    print(f"no blocks: {note['id']} {w['ids'][0]}", file=sys.stderr)
                    continue
                prompt = (f"Footnote {note['id']} of Lecky. Text before the note marker: \"...{ctx.get('before', '')}\"\n"
                          f"The note: \"{ctx.get('note', '')}\"\n"
                          f"The cited work: {w.get('author', '')}, {w.get('title', '')}; Lecky's locator: "
                          f"\"{w.get('lecky_locator', '')}\". What to look for: {note.get('hunt', '')}\n"
                          f"Book: archive.org {w['ids'][0]}. Excerpts follow.\n\n{excerpt}")
                out.write(json.dumps({"id": f"{note['id']}|{k}|r{a.round}", "prompt": prompt, "system": SYSTEM,
                                      "effort": "medium", "max_tokens": 8000,
                                      "meta": {"note": note["id"], "work": k, "archive_id": w["ids"][0],
                                               "round": a.round, "blocks": nb}}, ensure_ascii=False) + "\n")
                n += 1
    print(f"{n} jobs written to {a.out}; {skipped} skipped; {exhausted} exhausted (not re-hunted)", file=sys.stderr)


if __name__ == "__main__":
    main()
