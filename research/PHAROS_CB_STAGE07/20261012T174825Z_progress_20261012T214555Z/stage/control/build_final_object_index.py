"""Operational file/version/receipt inventory only; performs no mathematics or publication."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
ROOT=Path(__file__).resolve().parents[3]
STAGE=ROOT/'stages/20261012T174825Z'
OPS=Path('/home/ddd/src/Pharos/runtime/ops/20261012T174825Z')
OUT=STAGE/'delivery'; OUT.mkdir(exist_ok=True)
now=datetime.now(timezone.utc).isoformat()
self_names={'delivery/FULL_STAGE_OBJECT_INDEX.json','delivery/FULL_STAGE_INDEX.json','delivery/UNUPLOADED_INDEX.json'}
remote={}; receipts=[]
registry=OPS/'PUBLISHED_SNAPSHOTS.json'
if registry.exists():
 for snap in json.loads(registry.read_text()).get('snapshots',[]):
  receipt=OPS/snap['readback_receipt']
  if not receipt.exists():continue
  obj=json.loads(receipt.read_text());receipts.append({'file':str(receipt),'sha256':hashlib.sha256(receipt.read_bytes()).hexdigest(),'commit':obj.get('payload_commit'),'all_paths_readback':obj.get('all_paths_readback')})
  for f in obj.get('files',[]):
   if '/stage/' not in f['path'] or not f.get('remote_bytes_equal') or not f.get('path_bound'):continue
   rel=f['path'].split('/stage/',1)[1]
   remote.setdefault(rel,[]).append({'commit':obj['payload_commit'],'path':f['path'],'sha256':f['sha256'],'bytes':f['bytes'],'receipt':receipt.name,'url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+obj['payload_commit']+'/'+f['path']})
accepted={
 'results/max/round29/CANDIDATE_STATEMENT.md':'edce6d1507222d53',
 'results/max/round29/CANDIDATE_PROOF.md':'edce6d1507222d53',
 'results/max2/round32/STATEMENT.md':'cebbd3205314890e',
 'results/max2/round32/PROOF.md':'cebbd3205314890e',
 'results/max/round33/STATEMENT.md':'4cd51a75ed22d09d',
 'results/max/round33/PROOF.md':'4cd51a75ed22d09d',
 'results/max/round34/STATEMENT.md':'f8b1ea68664329c2',
 'results/max/round34/PROOF.md':'f8b1ea68664329c2'}
objects=[]; absent=[]; excluded=[]
for p in sorted(STAGE.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(STAGE).as_posix()
 if rel in self_names:excluded.append({'path':rel,'reason':'self-referential generated inventory; intentionally excluded from its own hash closure'});continue
 if p.is_symlink():excluded.append({'path':rel,'reason':'symlink not followed by public stage inventory'});continue
 if any(x in p.parts for x in ['.codex-home','__pycache__']) or p.name in ['auth.json','config.toml']:
  excluded.append({'path':rel,'reason':'private/runtime/cache material not a public mathematical object'});continue
 data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();matches=[x for x in remote.get(rel,[]) if x['sha256']==sha]
 status='CONTROL_OR_EVIDENCE_RECORD'
 if rel in accepted:status='EXACT_ACCEPTED_STATEMENT_OR_PROOF'
 elif rel.startswith('math-main/') or (rel.startswith('results/') and p.suffix=='.md' and not any(x in p.name for x in ['FACT','GRAPH','LOG','REPORT','READ','SCOPE','MANIFEST','TASK','AUDIT'])):status='AUTHOR_VERSION_UNVERIFIED_UNLESS_EXACT_DEPENDENCY_IDENTIFIED'
 elif rel.startswith('materials/'):status='ACQUIRED_INPUT_OR_INDEX; NOT_A_READING_OR_ACCEPTANCE_CLAIM'
 obj={'path':rel,'bytes':len(data),'sha256':sha,'mtime_utc':datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat(),'evidence_status':status,'exact_accepted_fact_id':accepted.get(rel),'published_matching_current_bytes':matches,'known_published_versions':remote.get(rel,[])}
 objects.append(obj)
 if not matches:absent.append({'path':rel,'sha256':sha,'bytes':len(data),'status':'NO_MATCHING_CURRENT_BYTE_READBACK_OBSERVED; may be in ops publication or intentionally omitted'})
ids={p.stem:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'fact_graph/facts').glob('*.md')}
base={'generated_at':now,'stage':'20261012T174825Z','hard_stop':'2026-10-12T21:48:25.925401+00:00','publication_owner':'ops','meaning':'Current local versions plus actually observed fixed-commit per-path byte receipts; acquired is not read; archives alone are not facts. Live files can change after this inventory. No model research after hardstop.','reading_ledgers':['control/MAIN_READING_LEDGER.md','BASELINE_USE.md','results/max/round33/SOURCE_READING_CORRECTION_LEDGER.md','results/max2/round32/READING_AND_SCOPE.md'],'inherited_source_catalog':'materials/SOURCE_INDEX.json and materials/pinned_sources/FULL_STAGE_OBJECT_INDEX.json','accepted_graph_count':len(ids),'accepted_graph_identities':ids,'new_stage_facts':['edce6d1507222d53','cebbd3205314890e','4cd51a75ed22d09d','f8b1ea68664329c2'],'receipts':receipts,'excluded':excluded}
(OUT/'FULL_STAGE_OBJECT_INDEX.json').write_text(json.dumps({**base,'objects':objects},ensure_ascii=False,indent=2)+'\n')
(OUT/'FULL_STAGE_INDEX.json').write_text(json.dumps({**base,'object_manifest':'FULL_STAGE_OBJECT_INDEX.json','object_count':len(objects),'current_bytes_with_remote_receipt':sum(bool(o['published_matching_current_bytes']) for o in objects),'current_bytes_without_observed_receipt':len(absent),'mathematical_result_index':'RESULTS_INDEX.md','unuploaded_observation_index':'UNUPLOADED_INDEX.json'},ensure_ascii=False,indent=2)+'\n')
(OUT/'UNUPLOADED_INDEX.json').write_text(json.dumps({'generated_at':now,'scope':'Observed absence of matching current-byte remote receipts only. Not a claim that ops has not uploaded a file. Ops owns final reconciliation.','entries':absent,'excluded':excluded},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'at':now,'objects':len(objects),'known_current_remote':len(objects)-len(absent),'no_current_readback_observed':len(absent),'facts':len(ids)}))
