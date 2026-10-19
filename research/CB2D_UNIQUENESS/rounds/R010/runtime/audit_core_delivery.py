from pathlib import Path
import json,hashlib,re,datetime,sys
ROOT=Path(__file__).resolve().parents[1];tag=sys.argv[1]
assert tag in {'MATH','STOP'}
names=['REPORT.md','PROOF_INVENTORY.md','DEPENDENCIES.md','REVIEW_SCOPE.md','CASE_COVERAGE.md','MAIN_CONFLUENCE.md','DECISION.md','RESUME.md']
if tag=='STOP':names+=['STOP_EVIDENCE.md','REMOTE_READBACK.md']
pending={'STOP_EVIDENCE.md','REMOTE_READBACK.md'} if tag=='MATH' else set()
rows=[];missing=[]
for name in names:
 p=ROOT/name;b=p.read_bytes();s=b.decode('utf-8')
 assert '\ufffd' not in s and s.count('\\[')==s.count('\\]')
 for target in re.findall(r'\]\(([^)]+)\)',s):
  if re.match(r'^[a-zA-Z]+:|^#',target):continue
  dest=(p.parent/target.split('#')[0]).resolve()
  if not dest.is_file():
   if target not in pending:missing.append({'source':name,'target':target})
 rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
binding=json.loads((ROOT/'delivery/PROOF_BINDINGS.json').read_text(encoding='utf-8'))
for e in binding['files']:
 b=(ROOT/e['path']).read_bytes();assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'documents':rows,'proof_bindings_equal':True,'missing_local_links':missing,'deferred_control_links':sorted(pending),'mathematical_validation':'No new theorem acceptance from this structural audit'}
with (ROOT/f'delivery/{tag}_CORE_DELIVERY_AUDIT.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'documents':len(rows),'proof_bindings':len(binding['files']),'missing_links':missing,'deferred_control_links':sorted(pending)}))
assert not missing
