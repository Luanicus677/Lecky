#!/usr/bin/env python3
"""Audit queue for source pages (content/ref/*.md), newest first.

Usage:
  python3 tools/audit_queue.py init              # build data/audit-queue.json (keeps existing results)
  python3 tools/audit_queue.py next [N]          # list the next N unaudited pages (default 8)
  python3 tools/audit_queue.py done SLUG "note"  # mark a page audited, with a one-line result
  python3 tools/audit_queue.py summary           # counts and the last few results

Each entry: {"slug", "added" (date of the git commit that created the page), "status": "todo"|"done"|"recheck", "date", "note"}.
"recheck" = audited lightly before, wants a full read; `next` lists these only after every "todo" page.
New pages created after init are added to the front of the queue on the next `init` or `next`.
"""
import json, os, subprocess, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QFILE = os.path.join(ROOT, 'data', 'audit-queue.json')
REF = os.path.join(ROOT, 'content', 'ref')


def added_date(slug):
    out = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%as', '--',
                          'content/ref/%s.md' % slug], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return out[-1] if out else '0000-00-00'


def load():
    if os.path.exists(QFILE):
        with open(QFILE) as f:
            return json.load(f)
    return []


def save(q):
    with open(QFILE, 'w') as f:
        json.dump(q, f, indent=1, ensure_ascii=False)
        f.write('\n')


def sync(q):
    have = {e['slug'] for e in q}
    pages = sorted(f[:-3] for f in os.listdir(REF) if f.endswith('.md') and f != 'index.md')
    new = [{'slug': s, 'added': added_date(s), 'status': 'todo', 'date': '', 'note': ''}
           for s in pages if s not in have]
    q = [e for e in q if os.path.exists(os.path.join(REF, e['slug'] + '.md'))] + new
    q.sort(key=lambda e: (e['added'], e['slug']), reverse=True)
    return q


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'summary'
    q = load()
    if cmd in ('init', 'next'):
        q = sync(q)
        save(q)
    if cmd == 'next':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        for e in [e for s in ('todo', 'recheck') for e in q if e['status'] == s][:n]:
            print('%s\t(added %s)\tcontent/ref/%s.md%s' % (e['slug'], e['added'], e['slug'],
                                                           '\t(full re-read)' if e['status'] == 'recheck' else ''))
    elif cmd == 'done':
        slug, note = sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else '')
        for e in q:
            if e['slug'] == slug:
                e.update(status='done', date=datetime.date.today().isoformat(), note=note)
                break
        else:
            sys.exit('not in queue: ' + slug)
        save(q)
    elif cmd in ('summary', 'init'):
        done = [e for e in q if e['status'] == 'done']
        again = sum(e['status'] == 'recheck' for e in q)
        print('audit: %d done, %d to do, %d to re-read, %d pages' % (len(done), len(q) - len(done) - again, again, len(q)))
        for e in sorted(done, key=lambda e: e['date'])[-5:]:
            print('  %s %s: %s' % (e['date'], e['slug'], e['note']))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
