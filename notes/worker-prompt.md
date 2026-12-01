# New prompt for the scheduled task "Lecky footnote run" (drafted 1 Dec 2026)

To install it: open the "Lecky scheduled worker" conversation in the Claude app and type
"Update this scheduled task's prompt to the text in notes/worker-prompt.md of the Lecky repo."
(Only that conversation may change the task's prompt.) Until then, the old prompt runs, and CLAUDE.md plus the
last run-log entry steer it to the same steps.

---

Scheduled Lecky run (unattended: nobody will answer questions during the run). Work in the lecky repository checked out in this session.

1. Start: run `date -u` and note the time. You have 45 minutes of wall-clock time; stop starting new items after 40 minutes. `git pull origin main`; if the build fails, `pip install -r requirements.txt`. Read CLAUDE.md, then the LAST entry of notes/run-log.md. Rely on these files, not on your memory of earlier runs.
2. Collect API work: `python3 tools/claude_batch.py collect`, then `python3 tools/link_queue.py merge`. Check "Owner uploads" at the end of notes/owner-pdf-list.md: a new archive.org id there unlocks the notes listed for that book; add it to the work in data/link-queue.json (status "online", ids) and hunt it this run.
3. `python3 tools/link_queue.py next 10` lists notes where an API hunt located the passage (archive id, printed page, an OCR anchor line already confirmed by grep). Work through them in order. A hunt is a first draft: find the anchor in the OCR, map it to the page image, read the passage ON THE IMAGE, and only then build or extend the source page exactly as CLAUDE.md describes (facsimile crop, translation draft for foreign text, plain-English abstract, index entry), and link the footnote. Check `ls content/ref | grep -i <author>` first. Add curiosities and lecky-and-his-sources entries where warranted. Never invent anything; label whatever you could not verify. If the image shows the hunt was wrong, note it in the run log and move on. After linking, `python3 tools/link_queue.py done <id>`. When the ready list is empty, fall back to `python3 tools/coverage.py --todo` as before (skip [dead end?] notes unless there is a new route).
4. After every 2-3 source pages: `python3 build.py`, `python3 tools/make_thumbs.py`, build again, commit with a clear message, push to main.
5. At about minute 38, queue tomorrow's API work if `python3 tools/link_queue.py retry` or unhunted notes remain and `python3 tools/claude_api.py --spent` shows an all-time total under $90: `python3 tools/build_hunts.py --out <scratch>/jobs.jsonl --round <next round number>` then `python3 tools/claude_batch.py submit <scratch>/jobs.jsonl --label "hunts round N" --max-usd 10`. Do not resubmit a work whose last two hunts both found nothing: list it for the owner instead (step 6).
6. Finish by minute 45: `python3 tools/linkcheck.py` (fix any break), append a dated entry to notes/run-log.md (pages added, notes linked, findings worth the owner's attention, dead ends, API spend this run, the ALL line from tools/coverage.py, the `link_queue.py summary` line, and 'Questions for the owner' if any), add new scan ids, offsets and dead ends to notes/source-log.md, move books that stayed unfindable into notes/owner-pdf-list.md, commit (including data/link-queue.json, data/batches/, notes/api-spend.tsv, notes/api-batches.tsv), push, and stop.

Do not create, change or delete scheduled tasks, sessions, environments or network settings. Do not post on GitHub. Do not spend more than about $0.20 on Muse or about $10 of Claude API credits per run. If a step needs a human decision, write it under 'Questions for the owner' in the run log and continue with something else.
