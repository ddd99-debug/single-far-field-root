from pathlib import Path
import shutil,json,csv,hashlib,datetime,re,os,difflib
O=Path(__file__).resolve().parent
if os.name=='nt' and not str(O).startswith(chr(92)*2+'?'+chr(92)): O=Path(chr(92)*2+'?'+chr(92)+str(O))
packet=O/'expert_packet'
packet.mkdir(exist_ok=True)
def copy(src,dst):
 target=packet/dst;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(O/src,target)
for p in (O/'manuscript').rglob('*.tex'):copy(p.relative_to(O),p.relative_to(O))
copy('manuscript/main.pdf','manuscript/main.pdf')
for p in (O/'packet_content').iterdir():
 if p.is_file():copy(p.relative_to(O),p.name)
fence=(O/'reproducibility/original_certificates/seed_interval_fence_exact.py').read_text(encoding='utf-8').splitlines(keepends=True)
export=(O/'reproducibility/original_certificates/seed_interval_original.py').read_text(encoding='utf-8').splitlines(keepends=True)
(O/'reproducibility/FENCE_EXTRACTION.diff').write_text(''.join(difflib.unified_diff(fence,export,fromfile='seed_interval_fence_exact.py',tofile='seed_interval_original.py')),encoding='utf-8')
for rel in ['FENCE_EXTRACTION.diff','FENCE_EXTRACTION_BINDING.json','original_certificates/seed_interval_fence_exact.py','README.md','run_reproduction.py','PORTABLE_HARNESS.diff','REPLAY_RECEIPT.json','READBACK.json','original_certificates/seed_interval_original.py','original_certificates/radial_original.py','reproduction_001/seed_interval.py','reproduction_001/radial_replay.py','reproduction_001/CERT.json','reproduction_001/radial_replay.json','reproduction_001/seed_interval.py.stdout.txt','reproduction_001/seed_interval.py.stderr.txt','reproduction_001/radial_replay.py.stdout.txt','reproduction_001/radial_replay.py.stderr.txt']:
 copy('reproducibility/'+rel,'reproducibility/'+rel)
copy('NOTATION_MAP.csv','NOTATION_MAP.csv')
# Alias repository paths in the portable index; full exact repository map stays private.
rows=list(csv.DictReader((O/'SOURCE_MAP.csv').open(encoding='utf-8',newline='')))
for r in rows:
 p=r['old_path'];r['old_path']=('frozen-candidate/'+p.split('/phase087/')[-1]) if '/phase087/' in p else 'frozen-audit/'+p.split('/phase088/')[-1]
with (packet/'SOURCE_MAP.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# E0/E1 table from exact consolidated coverage, with one row per distinct editorial block.
seen=set();classes=[]
for r in rows:
 key=(r['new_id'],r['new_location'],r['E0_E1_M1'])
 if key not in seen:
  seen.add(key);classes.append({'change_id':r['new_id'],'new_location':r['new_location'],'classification':r['E0_E1_M1'],'description':r['reviewer_note'],'new_hypotheses':'NONE_IDENTIFIED_BY_EDITOR','new_bearing_estimate':'NONE_IDENTIFIED_BY_EDITOR','review_status':'PENDING_C095_NONAUTHOR_REVIEW'})
classes.append({'change_id':'MINIMAL-1364','new_location':'revision/CORRECTED_PROOF_MINIMAL.md','classification':'E1','description':'False full differentiated-product signature replaced and adjacent input/output moment calculation explicit. See exact private diff and portable ERRATUM.','new_hypotheses':'NONE_IDENTIFIED_BY_EDITOR','new_bearing_estimate':'NONE_IDENTIFIED_BY_EDITOR','review_status':'PENDING_C095_NONAUTHOR_REVIEW'})
for target in [O/'CHANGE_CLASSIFICATION.csv',packet/'CHANGE_CLASSIFICATION.csv']:
 with target.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(classes[0]));w.writeheader();w.writerows(classes)
e=(O/'revision/ERRATUM_1364.md').read_text(encoding='utf-8').split('## Editorial assessment and provenance limits')[0]
e+='## Scope of this edition\n\nThe corrected calculation retains the input derivatives and only uses r=0,4. The companion manuscript reproduces its complete proof. This editorial correction does not confer a new service verdict or external peer acceptance. The exact minimal revision/diff and unmodified original are retained in the private provenance archive; this portable note states the mathematical correction without requiring that archive to follow the new manuscript.\n'
(packet/'ERRATUM.md').write_text(e,encoding='utf-8')
# Actual successful build receipt, with a portable command only.
records=sorted((O/'build_records').glob('*_receipt.json')); build=json.loads(records[-1].read_text(encoding='utf-8'))
assert build['successful'] and build['source_unchanged_during_build']
for item in build['passes']:item['command'][0]='pdflatex'
(packet/'BUILD_RECEIPT.json').write_text(json.dumps(build,indent=2)+'\n',encoding='utf-8')
# Complete manuscript source/PDF, minimal revision, source maps, and packet are immutable review inputs.
freeze=O/'review_freeze'/'v003';freeze.mkdir(parents=True,exist_ok=False)
include=[]
for root in ['manuscript','revision','expert_packet']:
 for p in (O/root).rglob('*'):
  if p.is_file() and (root!='manuscript' or p.suffix in ['.tex','.pdf']):include.append(p)
for rel in ['SOURCE_MAP.csv','SOURCE_MAP_EVIDENCE.json','SOURCE_MAP_QA.json','CHANGE_CLASSIFICATION.csv','CHANGELOG.md','NOTATION_MAP.csv','HISTORICAL_HEADING_MAP.md','READ_COVERAGE.json','SOURCE_METADATA_LOG.md']:
 include.append(O/rel)
manifest=[]
for p in sorted(include):
 rel=p.relative_to(O);target=freeze/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 manifest.append({'path':rel.as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
receipt={'freeze_id':'C095_REVIEW_V003','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':manifest,'source_and_pdf_binding':build,'editing_verdict':'NOT_YET_REVIEWED','fresh_submissions':0,'formalization':'NOT_FORMALIZED'}
(freeze/'INPUT_BINDING.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
# Pure scan, not a claim of human privacy review.
findings=[]
patterns=[r'[A-Za-z]:[\\/]',r'/Users/',r'api[_-]?key',r'BEGIN.*PRIVATE KEY',r'github.com/.*/(issues|pull)/',r'01a09429-b8f7']
for p in packet.rglob('*'):
 if p.is_file() and p.suffix!='.pdf':
  text=p.read_text(encoding='utf-8',errors='replace')
  for pat in patterns:
   if re.search(pat,text,re.I):findings.append({'path':p.relative_to(packet).as_posix(),'pattern':pat})
scan={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'findings':findings,'scope':'Text-pattern scan only. PDF metadata and independent package review separate.'}
(O/'PACKET_PRIVACY_SCAN.json').write_text(json.dumps(scan,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'freeze':str(freeze.relative_to(O)),'files':len(manifest),'binding_sha256':hashlib.sha256((freeze/'INPUT_BINDING.json').read_bytes()).hexdigest(),'privacy_findings':findings},indent=2))
