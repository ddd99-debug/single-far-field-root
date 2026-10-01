from pathlib import Path
import os,json,hashlib,csv,zipfile,datetime
O=Path(__file__).resolve().parent
if os.name=='nt' and not str(O).startswith(chr(92)*2+'?'+chr(92)):O=Path(chr(92)*2+'?'+chr(92)+str(O))
P=O/'expert_packet'
expected=['reviews/REVISION_EQUIVALENCE.md','reviews/COMPLETENESS_AND_PACKAGE.md']
for rel in expected:
 source=O/rel
 if not source.is_file():raise SystemExit('Missing actual review: '+rel)
 target=P/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(source.read_bytes())
# The exact reports remain unchanged, with detailed native receipts outside the portable bundle.
review_hashes={r:hashlib.sha256((P/r).read_bytes()).hexdigest() for r in expected}
(P/'REVIEW_STATUS.json').write_text(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'C095 editorial equivalence and complete-package review, not external human peer review, a fresh service result, formalization or canonical promotion','reports':review_hashes,'source_map_status_note':'PENDING_C095_NONAUTHOR_REVIEW in the frozen source map records its preparation state; these separately bound actual reports supersede that operational state only within their explicit scope.','release':'NOT_SENT_NOT_PUBLIC','formalization':'NOT_FORMALIZED'},indent=2)+'\n',encoding='utf-8')
files=[]
for p in sorted(P.rglob('*')):
 if not p.is_file() or p.name in ['PACKET_MANIFEST.json','CHECKSUMS.sha256']:continue
 rel=p.relative_to(P).as_posix()
 if any(x in rel for x in ['private_metadata','memory/','tooling_versions','build_records','__pycache__']):raise SystemExit('Disallowed portable path: '+rel)
 if p.suffix.lower() not in ['.md','.tex','.pdf','.py','.json','.txt','.csv','.diff']:raise SystemExit('Unexpected extension: '+rel)
 files.append({'path':rel,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
manifest={'packet':'C095 specialist review v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'release':'NOT_SENT_NOT_PUBLIC','files':files,'exclusions':'No native transcripts, memory, private metadata, machine-specific paths, account/configuration data or third-party full papers. Full private input source index is separate.'}
(P/'PACKET_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
check=files+[{'path':'PACKET_MANIFEST.json','sha256':hashlib.sha256((P/'PACKET_MANIFEST.json').read_bytes()).hexdigest()}]
(P/'CHECKSUMS.sha256').write_text(''.join(x['sha256']+'  '+x['path']+'\n' for x in check),encoding='utf-8')
Z=O/'C095_specialist_packet_v1.zip'
if Z.exists():raise SystemExit('Immutable final ZIP already exists; no overwrite')
with zipfile.ZipFile(Z,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(P.rglob('*')):
  if p.is_file():z.write(p,'C095_specialist_packet/'+p.relative_to(P).as_posix())
with zipfile.ZipFile(Z) as z:
 assert z.testzip() is None
 bad=[]
 for x in files:
  raw=z.read('C095_specialist_packet/'+x['path'])
  if len(raw)!=x['bytes'] or hashlib.sha256(raw).hexdigest()!=x['sha256']:bad.append(x['path'])
 assert not bad
receipt={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'zip':Z.name,'bytes':Z.stat().st_size,'sha256':hashlib.sha256(Z.read_bytes()).hexdigest(),'entries':len(z.namelist()),'payload_files_hash_readback':len(files),'mismatches':bad,'zip_crc_test':'PASS','scope':'Local byte readback, not remote publication or proof verification'}
(O/'FINAL_PACKET_READBACK.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt,indent=2))
