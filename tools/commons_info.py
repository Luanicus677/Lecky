"""commons_info.py "File name.jpg" [--save OUT.jpg --width 800]

Prints what a Wikimedia Commons file page says (description, date, author, source, licence templates) so a
caption can state only what the record supports and the credit can name the author and licence. With --save,
also downloads a resized copy (Special:FilePath ?width=..., which works where original files over ~1 MB are
refused). Commons rate-limits this machine (HTTP 429): the script waits and retries.
"""
import argparse, re, sys, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (compatible; lecky-edition-picture-research)"


def get(url, binary=False):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except Exception as e:
            if getattr(e, "code", None) == 404:
                return None
            time.sleep(8 * (i + 1))
    return None


ap = argparse.ArgumentParser()
ap.add_argument("name")
ap.add_argument("--save")
ap.add_argument("--width", type=int, default=800)
a = ap.parse_args()
name = a.name.replace("File:", "").replace(" ", "_")
raw = get("https://commons.wikimedia.org/w/index.php?title=File:" + urllib.parse.quote(name) + "&action=raw")
if raw is None:
    sys.exit("no such file (or Commons refused): " + name)
lines = [l for l in raw.splitlines() if l.strip() and not l.startswith("[[Category")]
print("\n".join(l[:300] for l in lines[:40]))
lic = sorted(set(re.findall(r"\{\{\s*((?:self\|)?(?:cc-[^}|]+|PD[^}|]*|GFDL[^}|]*|FoP[^}|]*|CC0|Cc-zero|cc-zero|Wellcome[^}|]*|CNG[^}|]*))", raw, re.I)))
print("\nLICENCE TEMPLATES:", ", ".join(lic) or "none found: do not use until the licence is clear")
print("PAGE: https://commons.wikimedia.org/wiki/File:" + name)
if a.save:
    time.sleep(3)
    data = get("https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + f"?width={a.width}", binary=True)
    if not data or len(data) < 5000:
        sys.exit("download failed (rate limit?); retry later or use the original source named above")
    open(a.save, "wb").write(data)
    print("saved", a.save, len(data), "bytes")
