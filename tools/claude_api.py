#!/usr/bin/env python3
"""Send one prompt (optionally with page images) to the Claude API, paid from the owner's Console credits.

Usage:
  python3 tools/claude_api.py --label "hunt: Bodin p. 240" "prompt text"
  python3 tools/claude_api.py --label "proof: wier p. 3" --image page.jpg "Transcribe the footnotes"
  cat ocr.txt | python3 tools/claude_api.py --label "hunt: Delrio" --stdin-prefix "Find the passage ..."
  python3 tools/claude_api.py --spent          # totals from the ledger

The key is read from the environment variable LECKY_ANTHROPIC_KEY, which the owner sets in the
environment's settings (network secrets cannot be used for Anthropic's own API). It is deliberately
NOT called ANTHROPIC_API_KEY: Claude Code itself would pick that name up and bill whole sessions to
the credits. Never print, log or commit the key.

Every call is appended to notes/api-spend.tsv (date, label, tokens, estimated dollars), and the tool
can refuse to run once today's ledger total passes --daily-cap (default 0 = no cap: the owner lifted the
$8/day cap on 1 Dec 2026). The hard backstop is the
monthly spend limit on the Console workspace "Lecky". Costs are estimates at Claude Opus 5.5 list
prices ($4 per million input tokens, $20 per million output tokens); the Console's Usage page is
the real figure.

Public-domain material only is sent (Lecky, his sources, scans); never personal data. Treat answers
as first drafts: verify every reading, page number and quotation on the scan before it goes on the site.
"""
import argparse
import base64
import datetime
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "notes" / "api-spend.tsv"
MODEL = "claude-opus-5-5"
PRICE_IN, PRICE_OUT, PRICE_CACHE_READ = 4.0, 20.0, 0.20  # dollars per million tokens (Opus 5.5)


def ledger_rows():
    if not LEDGER.exists():
        return []
    rows = []
    for line in LEDGER.read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) >= 6:
            rows.append(parts)
    return rows


def spent(day=None):
    return sum(float(r[5]) for r in ledger_rows() if day is None or r[0].startswith(day))


def record(label, usage, model, cost):
    new = not LEDGER.exists()
    with LEDGER.open("a", encoding="utf-8") as f:
        if new:
            f.write("time\tlabel\tmodel\tinput_tokens\toutput_tokens\tusd_estimate\n")
        f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{label}\t{model}\t"
                f"{usage.input_tokens}\t{usage.output_tokens}\t{cost:.4f}\n")


def image_block(path, max_side):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(path).convert("RGB")
    if max(im.size) > max_side:
        im.thumbnail((max_side, max_side), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=88)
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                        "data": base64.standard_b64encode(buf.getvalue()).decode()}}


def ask(prompt, label, images=(), system=None, effort="medium", max_tokens=32000, max_side=1568, daily_cap=0.0):
    """Return the answer text. Streams the reply (the environment's proxy drops silent connections)."""
    import anthropic
    key = os.environ.get("LECKY_ANTHROPIC_KEY")
    if not key:
        sys.exit("LECKY_ANTHROPIC_KEY is not set: the owner adds it in the environment's settings "
                 "(Edit environment > environment variables); a new session then picks it up.")
    today = datetime.date.today().isoformat()
    if daily_cap and spent(today) >= daily_cap:
        sys.exit(f"Daily cap reached: ${spent(today):.2f} spent today (cap ${daily_cap:.2f}). See notes/api-spend.tsv.")
    content = [image_block(p, max_side) for p in images] + [{"type": "text", "text": prompt}]
    client = anthropic.Anthropic(api_key=key)
    kwargs = dict(model=MODEL, max_tokens=max_tokens, output_config={"effort": effort},
                  messages=[{"role": "user", "content": content}],
                  betas=["server-side-fallback-2026-07-01"], fallbacks="default")
    if system:
        kwargs["system"] = system
    with client.beta.messages.stream(**kwargs) as stream:
        msg = stream.get_final_message()
    u = msg.usage
    cache_read = getattr(u, "cache_read_input_tokens", 0) or 0
    cost = (u.input_tokens * PRICE_IN + u.output_tokens * PRICE_OUT + cache_read * PRICE_CACHE_READ) / 1e6
    record(label, u, msg.model, cost)
    if msg.stop_reason == "refusal":
        sys.exit("The model declined this request (stop_reason: refusal).")
    text = "".join(b.text for b in msg.content if b.type == "text")
    if msg.stop_reason == "max_tokens":
        text += "\n[TRUNCATED: hit max_tokens]"
    print(f"[{label}: {u.input_tokens} in, {u.output_tokens} out, ~${cost:.3f}; today ~${spent(today):.2f}]",
          file=sys.stderr)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", nargs="?", default="")
    ap.add_argument("--label", default="unlabelled", help="what the call is for (goes in the ledger)")
    ap.add_argument("--image", action="append", default=[], help="page image to attach (repeatable)")
    ap.add_argument("--stdin-prefix", help="instruction placed before text read from stdin")
    ap.add_argument("--system")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--max-side", type=int, default=1568, help="downscale images to this long edge")
    ap.add_argument("--daily-cap", type=float, default=0.0, help="0 = no cap")
    ap.add_argument("--max-tokens", type=int, default=32000,
                    help="output cap; thinking counts toward it (high effort can use it all up)")
    ap.add_argument("--spent", action="store_true", help="print ledger totals and exit")
    a = ap.parse_args()
    if a.spent:
        today = datetime.date.today().isoformat()
        print(f"today ${spent(today):.2f}; all time ${spent():.2f} over {len(ledger_rows())} calls")
        return
    prompt = a.prompt
    if a.stdin_prefix is not None:
        prompt = a.stdin_prefix + "\n\n" + sys.stdin.read()
    elif not prompt:
        prompt = sys.stdin.read()
    print(ask(prompt, a.label, a.image, a.system, a.effort, max_tokens=a.max_tokens, max_side=a.max_side,
              daily_cap=a.daily_cap))


if __name__ == "__main__":
    main()
