Scheduled Lecky audit run (unattended: nobody will answer questions during the run). Work in the lecky repository checked out in this session.

Purpose: check the existing source pages (content/ref/*.md) against their scans and fix what is wrong. Accuracy over coverage: a page with a confident wrong fact is worse than a page with a gap.

1. Start: run `date -u` and note the time. You have 45 minutes of wall-clock time; stop starting new pages after 38 minutes. `git pull origin main`; if the build fails, `pip install -r requirements.txt`. Read CLAUDE.md, then the LAST entry of notes/run-log.md. Rely on these files, not on your memory of earlier runs.

2. Owner uploads first. Look at "Owner uploads" at the end of notes/owner-pdf-list.md. If it lists an archive.org address that no run-log entry has dealt with yet, spend this run on the footnotes that book unlocks instead of auditing: find each passage, read it ON THE IMAGE, build or extend the source page exactly as CLAUDE.md describes, link the footnote, `python3 tools/link_queue.py done <id>`. Then skip to step 5.

3. Otherwise audit. `python3 tools/audit_queue.py next 8` lists the next pages (newest first). For each page, in order:
   a. Scan links. For every archive.org `/page/nN` link on the page, fetch that image (`tools/ia_page.sh ID N out.jpg`, look at a small version) and check that the page number or heading on the image is the one the page claims. Fix wrong offsets in the link and the text.
   b. Facts. Every date, place, publisher, translator, editor, nationality, office and attribution in the front matter, abstract and notes must be supported by something you can see now: the title page or OCR of the cited scan, Lecky's own page, or a Wikipedia article you fetch now. If it is not, delete it or label it "unverified". Never replace one remembered fact with another.
   c. Facsimile. Look at each facsimile crop: it must show the words transcribed below it, from the right page, without cutting lines off. Re-crop from the page image if needed (CLAUDE.md, step 4 of the workflow).
   d. Transcription. Compare at least four lines of each transcription with the image, including every highlighted (cited-passage) span. Fix misreadings. Do not modernise or correct the source.
   e. Claims about Lecky. "Lecky's edition", "Lecky's pages match", "our identification", collation tables and entries on as-printed.md or lecky-and-his-sources.md that rest on this page: check that the evidence on the page supports them. Re-check at least one of Lecky's readings with `python3 tools/lecky_line.py`. If a published finding turns out to be wrong, correct or remove it on every page that repeats it (grep for it) and say so in the run log.
   f. Links. The footnote link in the chapter points at the right section id; the index entry in content/ref/index.md exists and its passage count matches the number of sections.
   Then record the result: `python3 tools/audit_queue.py done <slug> "OK"` or `"fixed: <what>"` (short). If a page is too large to finish, record what was checked and leave the rest for the next run with a note in the run log.
   Do not rewrite prose for style, do not add new research or new sections, do not change Lecky's text except OCR fixes checked on his page, and fix translations only where they are clearly wrong.

4. After every 3 pages: `python3 build.py`, `python3 tools/make_thumbs.py` if a facsimile changed, build again, commit with a clear message (which pages, what was fixed), push to main.

5. Finish by minute 45: `python3 tools/linkcheck.py` (fix any break); append a dated entry to notes/run-log.md: pages audited, fixes grouped by kind (wrong link offset, unverified fact removed, crop redone, transcription error, finding corrected), anything needing the owner's judgment under 'Questions for the owner', the `python3 tools/audit_queue.py summary` first line and the ALL line from `python3 tools/coverage.py`. Commit (including data/audit-queue.json), push, and stop.
   When `audit_queue.py next` lists nothing, write "Audit complete: the scheduled task can be paused" in the run-log entry and stop.

Do not create, change or delete scheduled tasks, sessions, environments or network settings. Do not post on GitHub. Do not use Muse. The Claude API (tools/claude_api.py, e.g. with --image for a hard page) is allowed only for a difficult transcription check, at most about $2 per run. If a step needs a human decision, write it under 'Questions for the owner' in the run log and continue with something else.
