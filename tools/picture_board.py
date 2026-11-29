"""picture_board.py: gather candidate pictures from several free sources and make a numbered mood board.

Usage (any mix of sources, each flag repeatable):
  python3 tools/picture_board.py OUTDIR \
      --wiki "Jeremy_Bentham" --wiki "Panopticon" \
      --commons "Bentham auto-icon" --commons "Adam Smith statue Edinburgh" \
      --openverse "Royal Mile Edinburgh autumn" \
      --cleveland "witch" [--per 6]

  --wiki T       pictures used in the English Wikipedia article T (editors have often chosen well)
  --commons Q    Wikimedia Commons full-text file search
  --openverse Q  Openverse (Commons, Flickr and other CC collections; commercial-use licences only)
  --cleveland Q  Cleveland Museum of Art open access (CC0 only)
  --per N        candidates kept per query (default 6)

Writes OUTDIR/board.jpg (numbered thumbnails: look at it once, pick 2-3) and OUTDIR/candidates.tsv
(number, source, title, licence if known, page URL). Then check each pick's licence and description with
tools/commons_info.py (Commons) or the page URL (others) BEFORE using it. Commons rate-limits this machine:
thumbnails are fetched slowly (several seconds apart) with retries; a grey tile means it failed.
"""
import argparse, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw

UA = "Mozilla/5.0 (compatible; lecky-edition-picture-research)"
SKIP = re.compile(r"(OOjs|Commons-logo|Wikiquote|Wikisource|Wiktionary|Question_book|Ambox|Edit-clear|Symbol_|"
                  r"Crystal|Nuvola|Folder|Text_document|Portal|Wiki_letter|Open_Access|\.svg$|\.pdf$|\.djvu$|\.ogg$|\.webm$)", re.I)


def get(url, binary=False, tries=4, pause=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except Exception as e:
            code = getattr(e, "code", None)
            if code in (403, 404, 410):
                return None
            time.sleep(pause * (i + 1))
    return None


def commons_thumb(name, width=300):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + f"?width={width}"


def from_wiki(title, per):
    html = get("https://en.wikipedia.org/wiki/" + urllib.parse.quote(title)) or ""
    names = []
    for f in re.findall(r'File:([^"&?#<\s]+\.(?:jpe?g|png|gif|tiff?|webp))', html, re.I):
        f = urllib.parse.unquote(f)
        if not SKIP.search(f) and f not in names:
            names.append(f)
    return [("wikipedia:" + title, n, "", "https://commons.wikimedia.org/wiki/File:" + n.replace(" ", "_"),
             commons_thumb(n)) for n in names[:per]]


def from_commons(q, per):
    html = get("https://commons.wikimedia.org/w/index.php?search=" + urllib.parse.quote_plus(q) +
               "&ns6=1&fulltext=1&limit=40") or ""
    names = []
    for f in re.findall(r'title="File:([^"]+)"', html):
        f = f.replace("&#039;", "'").replace("&amp;", "&")
        if not SKIP.search(f) and "(page does not exist)" not in f and f not in names:
            names.append(f)
    return [("commons", n, "", "https://commons.wikimedia.org/wiki/File:" + n.replace(" ", "_"), commons_thumb(n))
            for n in names[:per]]


def from_openverse(q, per):
    d = get("https://api.openverse.org/v1/images/?license_type=commercial&page_size=%d&q=%s" % (per, urllib.parse.quote(q)))
    out = []
    for r in (json.loads(d)["results"] if d else []):
        lic = f"{r.get('license','')} {r.get('license_version','')}".strip()
        out.append(("openverse/" + r.get("source", ""), r.get("title", "")[:80], lic,
                    r.get("foreign_landing_url") or r.get("url"), r.get("thumbnail") or r.get("url")))
    return out


def from_cleveland(q, per):
    d = get("https://openaccess-api.clevelandart.org/api/artworks/?has_image=1&cc0=1&limit=%d&q=%s" % (per, urllib.parse.quote(q)))
    out = []
    for r in (json.loads(d)["data"] if d else []):
        img = ((r.get("images") or {}).get("web") or {}).get("url")
        if img:
            out.append(("cleveland", (r.get("title") or "")[:80], "CC0", r.get("url") or "", img))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    for k in ("wiki", "commons", "openverse", "cleveland"):
        ap.add_argument("--" + k, action="append", default=[])
    ap.add_argument("--per", type=int, default=6)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    cands = []
    for t in a.wiki: cands += from_wiki(t, a.per)
    for q in a.commons: cands += from_commons(q, a.per)
    for q in a.openverse: cands += from_openverse(q, a.per)
    for q in a.cleveland: cands += from_cleveland(q, a.per)
    seen, uniq = set(), []
    for c in cands:
        if c[1] not in seen:
            seen.add(c[1]); uniq.append(c)
    tiles = []
    with open(os.path.join(a.outdir, "candidates.tsv"), "w", encoding="utf-8") as tsv:
        for i, (src, title, lic, page, thumb) in enumerate(uniq, 1):
            data = get(thumb, binary=True, tries=3, pause=8)
            time.sleep(6 if "wikimedia" in thumb or "commons" in thumb else 1)
            p = os.path.join(a.outdir, f"c{i}.jpg")
            try:
                open(p, "wb").write(data or b""); im = Image.open(p).convert("RGB")
            except Exception:
                im = Image.new("RGB", (240, 240), "grey")
            im.thumbnail((240, 240)); tiles.append(im)
            tsv.write(f"{i}\t{src}\t{title}\t{lic}\t{page}\n")
            print(i, src, title[:60], lic, file=sys.stderr)
    cols = 5; rows = max(1, (len(tiles) + cols - 1) // cols)
    board = Image.new("RGB", (cols * 245, rows * 245), "white")
    d = ImageDraw.Draw(board)
    for k, im in enumerate(tiles):
        x, y = (k % cols) * 245, (k // cols) * 245
        board.paste(im, (x, y)); d.rectangle((x, y, x + 24, y + 14), fill="white"); d.text((x + 2, y + 1), str(k + 1), fill="black")
    board.save(os.path.join(a.outdir, "board.jpg"), quality=85)
    print(os.path.join(a.outdir, "board.jpg"), len(tiles), "candidates")


if __name__ == "__main__":
    main()
