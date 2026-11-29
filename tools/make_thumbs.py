"""Make the small pictures used in the 'rabbit hole' boxes.

For each source page, take its first title-page image (or, failing that, its
first facsimile; a figure with class "thumb-source" wins) and write a 360x240 crop to
assets/img/ref/thumbs/. Tall pictures keep the top, wide ones the left, unless the figure has
data-thumb-y="0.6" (centre of the crop as a fraction of the height; 0 = top) or data-thumb-x.
Run after adding a source page with a picture:  python3 tools/make_thumbs.py
(delete the old thumbnail first if only the crop changed).
"""
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "content" / "ref"
OUT = ROOT / "assets" / "img" / "ref" / "thumbs"
W, H = 360, 240


def first_image(text):
    for cls in ("thumb-source", "title-page", "facsimile"):
        m = re.search(r'<figure class="[^"]*\b' + cls + r'\b[^"]*"([^>]*)>.*?<img src="\.\./assets/img/ref/([^"]+)"', text, re.S)
        if m:
            fx = re.search(r'data-thumb-x="([\d.]+)"', m.group(1))
            fy = re.search(r'data-thumb-y="([\d.]+)"', m.group(1))
            return m.group(2), float(fx.group(1)) if fx else None, float(fy.group(1)) if fy else None
    return None, None, None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    for md in sorted(REF.glob("*.md")):
        name, fx, fy = first_image(md.read_text())
        if not name:
            continue
        src, dst = ROOT / "assets" / "img" / "ref" / name, OUT / Path(name).with_suffix(".jpg").name
        if not src.exists() or (dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime):
            continue
        im = Image.open(src).convert("RGB")
        w, h = im.size
        if w / h > W / H:      # wide strip: keep the left part (or around data-thumb-x), full height
            cw = int(h * W / H)
            x0 = 0 if fx is None else min(max(int(fx * w - cw / 2), 0), w - cw)
            im = im.crop((x0, 0, x0 + cw, h))
        else:                  # tall page: keep the top (or around data-thumb-y)
            ch = int(w * H / W)
            y0 = 0 if fy is None else min(max(int(fy * h - ch / 2), 0), h - ch)
            im = im.crop((0, y0, w, y0 + ch))
        im.resize((W, H), Image.LANCZOS).save(dst, "JPEG", quality=72, optimize=True)
        made += 1
    print(f"{made} thumbnails written to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
