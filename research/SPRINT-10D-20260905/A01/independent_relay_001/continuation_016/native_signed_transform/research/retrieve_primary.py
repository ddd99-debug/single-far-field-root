"""Retrieve only primary mathematical formula sources, inside this lane."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from urllib.request import urlopen, Request
from html.parser import HTMLParser
import json,hashlib
ROOT=Path(__file__).resolve().parents[3]
DEST=ROOT/'data/relay001/continuation_016_signed_transform.refs/retrieval'
class Text(HTMLParser):
    def __init__(self):super().__init__();self.parts=[]
    def handle_data(self,data):
        if data.strip():self.parts.append(data.strip())
rows=[]
for path in ('18.5','10.49','18.5.E8.tex','10.49.E6.tex'):
    url='https://dlmf.nist.gov/'+path
    name=path.replace('.E','_E')+('' if path.endswith('.tex') else '.html')
    dest=DEST/name
    if dest.exists():raise FileExistsError(dest)
    with urlopen(Request(url,headers={'User-Agent':'Mathematical-source-audit/1.0'}),timeout=30) as response:
        data=response.read()
    dest.write_bytes(data)
    if name.endswith('.html'):
        parser=Text();parser.feed(data.decode('utf-8'))
        dest.with_suffix('.txt').write_text('\n'.join(parser.parts)+'\n',encoding='utf-8')
    rows.append({'url':url,'local':str(dest.relative_to(ROOT)),'sha256':hashlib.sha256(data).hexdigest()})
(DEST/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows,indent=2))
