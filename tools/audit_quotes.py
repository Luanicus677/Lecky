"""Check every quotation in a source page's front matter: python3 tools/audit_quotes.py SLUG...
Prints quotations found neither in Lecky's text, nor in the page's own transcription, nor in the scan's OCR
(downloaded to git-ignored cache/audit/). Translated quotations and ones broken by a footnote mark are false alarms."""
import re,sys,glob,html,unicodedata,os,subprocess
S='cache/audit'; os.makedirs(S,exist_ok=True)
def n(x):
    x=html.unescape(re.sub(r'<[^>]+>','',x)); x=unicodedata.normalize('NFKD',x); x=''.join(c for c in x if not unicodedata.combining(c)).lower().replace('ſ','s')
    x=re.sub(r'-\s+','',x); return re.sub(r'[^a-z0-9α-ω]','',x)
L=n(' '.join(open(f).read() for f in glob.glob('content/rationalism/vol*.md')))
for s in sys.argv[1:]:
    t=open('content/ref/%s.md'%s).read(); h,b=t.split('\n---\n',1); body=n(b); o=''
    for i in set(re.findall(r'archive\.org/details/([^/"\\]+)',t)):
        f='%s/%s.txt'%(S,i)
        if not os.path.exists(f): subprocess.run(['curl','-sSLf','--retry','3','-m','60','-o',f,'https://archive.org/download/%s/%s_djvu.txt'%(i,i)])
        try:o+=n(open('%s/%s.txt'%(S,i),errors='replace').read())
        except OSError: pass
    for q in re.findall(r'“([^”]{12,})”',h.split('abstract:')[-1])+re.findall(r'“([^”]{12,})”',h.split('abstract:')[0]):
        for p in re.split(r'…|\[[^\]]*\]',q):
            k=n(p)
            if len(k)<9: continue
            w='LECKY' if k in L else 'body' if k in body else 'ocr' if k in o else 'NOWHERE'
            if w=='NOWHERE': print(s[:22],'|',p.strip()[:170])
