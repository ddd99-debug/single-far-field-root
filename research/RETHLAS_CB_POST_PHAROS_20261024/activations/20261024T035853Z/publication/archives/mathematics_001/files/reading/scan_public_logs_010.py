from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,hashlib,gzip
A=Path('/mnt/g/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
R=Path('/home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z')
U=json.loads((A/'reading/UNIQUE_CONTENT_INITIAL.json').read_text())
files=[x for x in U if x['ext']in['.log','.jsonl']]
counts=Counter();errors=[];total=0;sections=0
with gzip.open(A/'reading/PUBLIC_LOG_SECTION_INDEX.jsonl.gz','wt',encoding='utf8')as out:
 for n,x in enumerate(files):
  p=R/x['representative'];hashall=hashlib.sha256();offset=0;start=0;line=0;sline=1;mode='UNCLASSIFIED_PREAMBLE';h=hashlib.sha256();blockbytes=0
  def emit(endline):
   global sections
   if blockbytes:
    row={'source_sha256':x['sha256'],'logical_path':x['representative'],'start_byte':start,'end_byte':offset,'start_line':sline,'end_line':endline,'section_kind':mode,'section_sha256':h.hexdigest(),'bytes':blockbytes,'read_status':'UNREAD','classification':'NEEDS_CLASSIFICATION','no_text_export':True}
    out.write(json.dumps(row,ensure_ascii=False)+'\n');counts[mode]+=1;sections+=1
  with p.open('rb')as f:
   for b in f:
    line+=1;hashall.update(b);st=b.strip()
    new=None
    if st==b'codex':new='PUBLIC_CODEX_SECTION'
    elif st==b'exec' or st.startswith(b'tool '):new='PUBLIC_TOOL_SECTION'
    elif st==b'user':new='ARCHIVED_INPUT_SECTION'
    elif st in[b'thinking',b'reasoning']:new='REASONING_SECTION_NOT_EXPORTED'
    elif st==b'tokens used':new='USAGE_SECTION'
    if new is not None:
     emit(line-1);start=offset;sline=line;h=hashlib.sha256();blockbytes=0;mode=new
    h.update(b);blockbytes+=len(b);offset+=len(b)
  emit(line)
  if offset!=x['bytes']or hashall.hexdigest()!=x['sha256']:errors.append(x['sha256'])
  total+=offset
  if(n+1)%250==0:print(json.dumps({'logs_parsed':n+1,'bytes':total,'sections':sections}),flush=True)
(A/'reading/LOG_PARSE_STATUS.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'files':len(files),'bytes':total,'sections':sections,'section_counts':dict(counts),'errors':errors,'full_read_count':0,'grammar_limit':'Marker-based structural pass only. Nested source/JSON content may contain coincident markers; no completeness of mathematical extraction or NON_MATH exclusion is claimed. Every source log remains UNREAD pending semantic extraction and reading. No hidden reasoning exported.','index':'PUBLIC_LOG_SECTION_INDEX.jsonl.gz'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'complete_structural_scan':True,'files':len(files),'bytes':total,'sections':sections,'errors':errors,'reading_complete':False}),flush=True)

