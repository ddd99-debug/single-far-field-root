from pathlib import Path
from urllib.request import urlopen,Request
from html.parser import HTMLParser
import hashlib,json,datetime,traceback
ROOT=Path.cwd().resolve();PID='relay001/continuation_016_mellin_borel'
DEST=ROOT/'data'/f'{PID}.refs'/'retrieval';DEST.mkdir(parents=True,exist_ok=True)
class Text(HTMLParser):
    def __init__(self):super().__init__();self.parts=[];self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'):self.skip+=1
        if self.skip:return
        a=dict(attrs)
        if 'alttext' in a:self.parts.append('\n'+a['alttext']+'\n')
        if tag in ('p','div','tr','section','h1','h2','h3'):self.parts.append('\n')
    def handle_endtag(self,tag):
        if tag in ('script','style') and self.skip:self.skip-=1
    def handle_data(self,data):
        if not self.skip:self.parts.append(data)
rows=[]
for page in ['10.2','10.4','10.47','5.5','5.9']:
    url='https://dlmf.nist.gov/'+page
    row={'url':url,'start_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urlopen(Request(url,headers={'User-Agent':'mathematical-source-audit'}),timeout=45) as response:
            raw=response.read();row['http_status']=response.status;row['final_url']=response.url
        html=DEST/f'DLMF_{page}.html';assert not html.exists();html.write_bytes(raw)
        parser=Text();parser.feed(raw.decode('utf-8'));text='\n'.join(line.strip() for line in ''.join(parser.parts).splitlines() if line.strip())+'\n'
        txt=DEST/f'DLMF_{page}.txt';assert not txt.exists();txt.write_text(text,encoding='utf-8')
        row.update({'html':str(html.relative_to(ROOT)),'html_sha256':hashlib.sha256(raw).hexdigest(),'text':str(txt.relative_to(ROOT)),'text_sha256':hashlib.sha256(txt.read_bytes()).hexdigest()})
    except Exception:
        row['failure']=traceback.format_exc()
    row['end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();rows.append(row);print(json.dumps(row),flush=True)
p=DEST/'RETRIEVAL.json';assert not p.exists();p.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
