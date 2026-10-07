from pathlib import Path
from urllib.request import Request, urlopen
from html.parser import HTMLParser
import hashlib, json, datetime

ROOT = Path.cwd()
OUT = ROOT / 'data/relay001/continuation_016_complex_order.refs/retrieval'
OUT.mkdir(parents=True, exist_ok=True)
class Extract(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.skip+=1
        if tag in ('p','div','section','tr','h1','h2','h3','h4'): self.parts.append('\n')
        if tag == 'math':
            a=dict(attrs)
            if a.get('alttext'): self.parts.append(a['alttext'])
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip-=1
    def handle_data(self,data):
        if not self.skip: self.parts.append(data)

records=[]
for page in ('10.2','10.4','10.47','10.19','5.5','5.9'):
    url='https://dlmf.nist.gov/'+page
    rec={'url':url,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urlopen(Request(url,headers={'User-Agent':'Research source archiver'}),timeout=40) as response:
            raw=response.read()
        html_path=OUT/(page+'.html'); html_path.write_bytes(raw)
        p=Extract();p.feed(raw.decode('utf-8'))
        txt='\n'.join(line.strip() for line in ''.join(p.parts).splitlines() if line.strip())
        txt_path=OUT/(page+'.txt');txt_path.write_text(txt,encoding='utf-8')
        rec.update(html_path=str(html_path.relative_to(ROOT)),text_path=str(txt_path.relative_to(ROOT)),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
    except Exception as exc:
        rec['failure']=repr(exc)
    records.append(rec);print(json.dumps(rec),flush=True)
(OUT/'retrieval_manifest.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
