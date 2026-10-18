"""Freeze an honest interrupted R006 checkpoint, not a successful proof verdict."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=R.parents[4]
G=R/'native/generation'
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def js(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def writej(p,x):
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

source_root=ROUND.parent/'R005/runtime'
adapters=[]
for name in ['remote_readback.py','remote_delivery.py','publish_research.py']:
    source=source_root/name
    before=source.read_bytes()
    s=before.decode('utf-8').replace('R005','R006').replace('r005','r006')
    s=s.replace('3211eaaa6a287d20c820cb15e80181d4aa9da02c','c1a8552dfc72addae57bdc91335dfcf1fbbaa20c')
    s=s.replace('MATHEMATICAL_TARGETS.md','REVIEW_AND_TARGET.md')
    s=s.replace('CB2D R006: preserve independently audited corner exclusion and unresolved mixed-source obligation',
                'CB2D R006: archive interrupted mixed-source research and accurate stop evidence')
    dest=R/name
    assert not dest.exists(),name
    dest.write_text(s,encoding='utf-8',newline='\n')
    adapters.append({'source':source.relative_to(REPO).as_posix(),'source_sha256':sha(before),'destination':name,'destination_sha256':sha(dest.read_bytes()),'scope':'R006 paths, fixed parent, branch and truthful archive commit message only'})
writej(R/'PUBLICATION_ADAPTER_PROVENANCE.json',{'recorded_at_utc':now(),'adapters':adapters})

inv=js(ROUND/'results/PROOF_INVENTORY.json')['proofs']
proofchecks=[]
read_chunks={
    'M_SAME_MEASURE_ENTRANCE_001.md':'fec491',
    'RATIO_TRANSFER_AND_FORCED_JET_001.md':'fec491',
    'GLOBAL_SOURCE_GREEN_CORRELATION_002.md':'5da351',
    'B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md':'d9ece2',
    'B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md':'d9ece2',
    'C001_PLANE_RADIATION_MATRIX.md':'ed9a4a',
    'C002_PHASE_ENERGY_AND_ZERO_SET.md':'92c198'}
for row in inv:
    source=G/row['native_path']; dest=ROUND/row['publication_path']
    proofchecks.append({'path':row['publication_path'],'source_sha256':sha(source.read_bytes()),'archive_sha256':sha(dest.read_bytes()),'byte_equal':source.read_bytes()==dest.read_bytes(),'original_read_public_chunk':read_chunks[source.name]})
writej(R/'SUPERVISOR_READING_002_ARCHIVAL.json',{'recorded_at_utc':now(),'meaning':'Full public reads completed before the interruption; binding recorded during archive. No new independent acceptance or post-deadline proof is claimed.','proofs':proofchecks})
audit=js(R/'DISPATCH_AUDIT.json')
checks={
    'seven_existing_proofs_copied_exactly':len(proofchecks)==7 and all(x['byte_equal'] for x in proofchecks),
    'visible_prompt_hashes_match':all(x['saved_file_hash_matches'] for x in audit['ledger_records']),
    'all_actual_dispatches_associated':not audit['unassociated_dispatch_calls'] and not any(x.get('temporal_match') is False for x in audit['dispatch_time_associations']),
    'owned_local_processes_and_port_stopped':js(R/'STOP_EVIDENCE.json')['owned_local_stop_checks_pass'],
    'same_goal_actually_paused':js(R/'GOAL_AFTER_PAUSE.json')['goal']['status']=='paused',
    'old_round_bytes_and_paths_unchanged':js(R/'ISOLATION_AUDIT.json')['old_rounds_all_unchanged'],
    'fixed_task_bytes_unchanged':js(R/'ISOLATION_AUDIT.json')['all_frozen_input_bytes_unchanged'],
    'open_obligations_explicit':js(ROUND/'results/STATE_DELTA.json')['M']=='UNPROVED' and js(ROUND/'results/STATE_DELTA.json')['main_second_synthesis']=='MISSING',
    'late_pause_explicit':js(ROUND/'results/STATE_DELTA.json')['pause_lateness_seconds']==87219}
packet={'recorded_at_utc':now(),'scope':'Archive assembly only; not mathematical verification, task completion or on-time Goal compliance','checks':checks,'proof_checks':proofchecks,'all_assembly_checks_pass':all(checks.values()),'research_requirements_complete':False,'Goal_paused_on_time':False,'independent_new_acceptances':[]}
writej(R/'FINAL_PACKET_AUDIT.json',packet)
assert packet['all_assembly_checks_pass']

raw=[]
for p in sorted(R.rglob('*')):
    if p.is_file() and not any(x in {'.git','.lake','__pycache__','evidence'} for x in p.relative_to(R).parts):
        b=p.read_bytes();raw.append({'local_path':p.relative_to(ROUND).as_posix(),'bytes':len(b),'sha256':sha(b)})
writej(ROUND/'delivery/LOCAL_EVIDENCE_INDEX.json',{'recorded_at_utc':now(),'status':'PRESERVED_LOCALLY','scope':'Exact file hashes. Native raw events/protected payloads, external retrieval bodies, old source bodies and bulk old memory are not mirrored in publication.','files':raw})

public={}
def remember(p):
    assert p.resolve().is_relative_to(ROUND.resolve())
    b=p.read_bytes(); public[p.relative_to(REPO).as_posix()]={'bytes':len(b),'sha256':sha(b),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
for name in ['TASK.md','REVIEW_AND_TARGET.md','MANIFEST.json','.gitattributes']: remember(ROUND/name)
for folder in ['input','results','delivery']:
    for p in sorted((ROUND/folder).rglob('*')):
        if p.is_file(): remember(p)
exclude={'NATIVE_MAIN.events.jsonl','ENVIRONMENT_RECEIPTS.json','SUPERVISOR_MONITOR_CURSOR.json'}
for p in sorted(R.iterdir()):
    if p.is_file() and p.suffix in {'.json','.jsonl','.md','.py','.ps1'} and p.name not in exclude: remember(p)
for p in sorted((R/'evidence').rglob('*')):
    if p.is_file(): remember(p)

manifest=ROUND/'delivery/MANIFEST.json'
writej(manifest,{'round':'CB2D-R006','prepared_at_utc':now(),'status':'INTERRUPTED_RESEARCH_CHECKPOINT','fixed_task_commit':'c1a8552dfc72addae57bdc91335dfcf1fbbaa20c','mathematical_baseline':'f5b186aa48bf1b36d50439b5116a1755068e265f','sealed_baseline':'54f7103bc5fbc3c21ac86265a8fd97f708f2b705','files':public.copy(),'scope':'Only R006 additions and unchanged fixed inputs. Seven mathematical drafts, no new independent acceptance. Goal pause late; current Goal paused.','excluded':'Raw protected event transport, credentials, external full texts, bulk old memory and copied old proof bodies remain local with hashes.'})
remember(manifest)
(R/'PUBLICATION_PATHS.txt').write_text('\n'.join(sorted(public))+'\n',encoding='utf-8')
print(json.dumps({'files':len(public),'bytes':sum(x['bytes'] for x in public.values()),'all_assembly_checks_pass':True,'research_requirements_complete':False}))
