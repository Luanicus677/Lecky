#!/usr/bin/env python3
"""Helpers for the daily audit of source pages (images and OCR go to git-ignored cache/audit/).

  python3 tools/audit_kit.py check SLUG...     sections against the index count; do the chapter links hit real section ids?
  python3 tools/audit_kit.py images SLUG...    fetch (in parallel) and test every scan image the pages link to
  python3 tools/audit_kit.py context SLUG...   Lecky's text and note for each citation; archive.org records; download the OCR
  python3 tools/audit_kit.py sheets SLUG...    contact sheets: cache/audit/pages.jpg (scans), crops_a.jpg, crops_b.jpg (facsimiles)
  python3 tools/audit_kit.py find ID REGEX [BEFORE AFTER]   print OCR passages with whitespace collapsed
In Python: from audit_kit import recut, trim   (re-cut a crop from a page image / trim half lines; edges snap to blank rows).
"""
import glob, html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'cache', 'audit')
IMG = os.path.join(ROOT, 'assets', 'img', 'ref')
os.makedirs(C, exist_ok=True)


def page(s):
    return open(os.path.join(ROOT, 'content', 'ref', s + '.md')).read()


def img(i, n):
    return os.path.join(C, '%s_n%s.jpg' % (i[-60:], n))


def links(s):
    return sorted(set(re.findall(r'archive\.org/details/([^/"\\]+)/page/n(\d+)', page(s))), key=lambda t: (t[0], int(t[1])))


def chapters():
    return {os.path.basename(f)[:-3]: open(f).read() for f in glob.glob(os.path.join(ROOT, 'content/rationalism/vol*.md'))}


def check(slugs):
    idx = open(os.path.join(ROOT, 'content/ref/index.md')).read(); ch = ''.join(chapters().values())
    for s in slugs:
        ids = re.findall(r'<section id="([^"]+)" class="passage', page(s))
        m = re.search(r'href="%s\.html".{0,400}?work-status">(\d*)([^<]*)' % re.escape(s), idx, re.S)
        n = m.group(1) if m else None
        bad = [a for a in re.findall(r'ref/%s\.html#([\w-]+)' % re.escape(s), ch) if a not in ids]
        print(s, len(ids), 'sections; index:', (n or '') + (m.group(2) if m else 'NOT IN INDEX'), 'OK' if n == str(len(ids)) else 'MISMATCH', '; bad anchors', bad)


def images(slugs):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    todo = sorted({t for s in slugs for t in links(s)})

    def ok(f):
        try:
            Image.open(f).load(); return True
        except Exception:
            return False

    def go(t):
        f = img(*t)
        for _ in range(3):
            if os.path.exists(f):
                if ok(f): return None
                os.remove(f)
            try:
                subprocess.run(['bash', os.path.join(ROOT, 'tools/ia_page.sh'), t[0], t[1], f], capture_output=True, timeout=45)
            except subprocess.TimeoutExpired:
                pass
        return None if os.path.exists(f) and ok(f) else 'FAILED %s n%s' % t
    with ThreadPoolExecutor(6) as p:
        print(len(todo), 'images;', [r for r in p.map(go, todo) if r] or 'all good')


def text(i):
    f = os.path.join(C, i + '.txt')
    if not (os.path.exists(f) and os.path.getsize(f) > 5000):
        subprocess.run(['curl', '-sSLf', '--retry', '3', '-m', '60', '-o', f, 'https://archive.org/download/%s/%s_djvu.txt' % (i, i)], capture_output=True)
    return re.sub(r'\s+', ' ', open(f, errors='replace').read()) if os.path.exists(f) else ''


def context(slugs):
    strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x)); ch = chapters(); ids = []
    for s in slugs:
        t = page(s); ids = list(dict.fromkeys(ids + re.findall(r'archive\.org/details/([^/"\\]+)', t)))
        print('=====', s)
        for c, n in sorted(set(re.findall(r'rationalism/(vol\d-ch\d)\.html#fn(\d+)', t))):
            x = ch[c]; m = re.search(r'^\[\^%s\]:.*' % n, x, re.M); k = re.search(r'\[\^%s\](?!:)' % n, x)
            print('--', c, 'n' + n, '\nTEXT …', strip(x[max(0, k.start() - 600):k.end() + 300]) if k else None, '\nNOTE', strip(m.group(0))[:1800] if m else None)

    def rec(i):
        r = subprocess.run(['curl', '-sSL', '-m', '30', 'https://archive.org/metadata/%s/metadata' % i], capture_output=True, text=True).stdout
        try: m = json.loads(r).get('result', {})
        except ValueError: m = {}
        return i, len(text(i)), {k: m.get(k) for k in ('title', 'date', 'publisher', 'creator', 'volume')}
    with ThreadPoolExecutor(6) as p:
        for r in p.map(rec, ids): print(r)


def pack(items, w, cols, out):
    from PIL import Image, ImageDraw
    hs = [0] * cols; pl = []
    for n, i in items:
        i = i.convert('RGB'); i = i.resize((w, max(1, i.height * w // i.width))); k = hs.index(min(hs))
        pl.append((n, i, k, hs[k])); hs[k] += i.height + 24
    s = Image.new('RGB', ((w + 10) * cols, max(hs)), 'red'); d = ImageDraw.Draw(s)
    for n, i, k, y in pl:
        d.text((k * (w + 10) + 3, y + 4), n, fill='white'); s.paste(i, (k * (w + 10), y + 18))
    s.save(out, quality=82); print(out, s.size)


def sheets(slugs):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    pg = [(s[:14] + ' n' + n, Image.open(img(i, n))) for s in slugs for i, n in links(s) if os.path.exists(img(i, n))]
    cr = [(f, Image.open(os.path.join(IMG, f))) for s in slugs for f in re.findall(r'<img src="\.\./assets/img/ref/([^"]+)"', page(s))]
    if pg: pack(pg, 480, 4, os.path.join(C, 'pages.jpg'))
    h = (len(cr) + 1) // 2
    for part, q in ((cr[:h], 'a'), (cr[h:], 'b')):
        if part: pack(part, 640, 3, os.path.join(C, 'crops_%s.jpg' % q))


def snap(im, y, r):
    """The blankest row within r of y."""
    import numpy as np
    a = np.asarray(im.convert('L')).astype(int); a = a[:, int(a.shape[1] * .05):int(a.shape[1] * .9)]
    lo = max(0, y - r); d = (a < np.median(a, axis=1, keepdims=True) - 45).sum(1)[lo:min(a.shape[0], y + r)]
    return lo + min((k for k in range(len(d)) if d[k] <= d.min() + 1), key=lambda k: abs(k - (y - lo)))


def recut(ident, n, box, out=None, width=1000, r=30):
    """Cut box (x0, y0, x1, y1, in units of a page 480 wide, as on pages.jpg) from a page image; save to assets/img/ref/out."""
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    i = Image.open(img(ident, n)).convert('RGB'); k = i.width / 480; x0, y0, x1, y1 = [int(v * k) for v in box]
    c = i.crop((x0, 0, x1, i.height)); a, b = (snap(c, y0, r), snap(c, y1, r)) if r else (y0, y1)
    c = c.crop((0, a, c.width, b)); c = c.resize((width, c.height * width // c.width), Image.LANCZOS)
    if out: c.save(os.path.join(IMG, out), quality=80)
    print(out, 'rows', a, b, c.size); return c


def trim(name, left=0, top=0, right=0, bottom=0, r=14):
    """Trim pixels off an existing crop; top and bottom snap to the nearest blank row."""
    from PIL import Image
    f = os.path.join(IMG, name); i = Image.open(f).convert('RGB'); w, h = i.size; c = i.crop((left, 0, w - right, h))
    a = snap(c, top, r) if top else 0; b = snap(c, h - bottom, r) if bottom else h
    c = c.crop((0, a, c.width, b)); c.save(f, quality=86); print(name, (w, h), '->', c.size); return c


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('check', 'images', 'context', 'sheets', 'find'): sys.exit(__doc__)
    if a[0] == 'find':
        t = text(a[1]); b, e = (int(a[3]), int(a[4])) if len(a) > 4 else (300, 600)
        for m in list(re.finditer(a[2], t, re.I))[:4]: print(m.start(), t[max(0, m.start() - b):m.end() + e], '\n--')
    else:
        globals()[a[0]](a[1:])
