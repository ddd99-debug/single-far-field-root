from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");P=A/'publication'
p=P/'archive_nonmodel_002.py';orig=p.read_bytes()
backup=P/'archive_nonmodel_002_initial.py'
assert not backup.exists();backup.write_bytes(orig)
s=orig.decode('utf8')
needle="    # C157 exact new artifacts; no private transcript or reasoning export."
extra="""    # Current C157 continuous arithmetic and numerical raw evidence (all UTF-8).
    # These names contain no session transcript, model hidden reasoning or keys.
    if re.fullmatch(r'(FINITE_[A-Z0-9_]+|SURFACE_[A-Z0-9_]+|IEEE_[A-Z0-9_]+|LEBESGUE_[A-Z0-9_]+|FREQUENCY_[A-Z0-9_]+|ANCHOR_[A-Z0-9_]+|PERMISSION_REFUSAL_[0-9]+|OLD_RANGE_COMPARISON_[0-9]+|POINT_FAILURE_[0-9]+)\\.json',name):
        return True
    if re.fullmatch(r'(SURFACE_[A-Z0-9_]+|FREQUENCY_[A-Z0-9_]+)\\.jsonl',name):
        return True
    if re.fullmatch(r'exploration_n[0-9]+_a[0-9]+\\.[0-9]+\\.json',name):
        return True
    if name=='PROCESSPOOL_FAILURE_003.txt' or name.endswith('.npz.base64.txt'):
        return True

"""
assert needle in s;s=s.replace(needle,extra+needle)
needle2="    add('archiver/archive_nonmodel_002.py',Path(__file__))"
extra2="""    for p in sorted(RUN.glob('ACTUAL_AUTHOR_CONTINUATION_*.txt')):
        add('actual_dispatch/'+p.name,p)
    for directory in [RUN/'runtime/controller']+sorted((RUN/'runtime').glob('controller[0-9][0-9][0-9]')):
        if not directory.is_dir():continue
        if (directory/'ACTUAL_THREAD_RESUME_PUBLIC.json').exists():active_controller=directory.name
        names=safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','CONTROLLER_ERROR.json','LIVE_STATUS.json','EFFECTIVE_CAPABILITY_GATE.json','ELICITATION_RESPONSES.jsonl','APPROVAL_RESPONSES.jsonl')
        for name in names:
            p=directory/name
            if p.exists():add(directory.name+'/'+name,p)
        for pattern in ('APPROVAL_*.json','APPROVAL_RESPONSE_*.json','ELICITATION_*.json','STEER_*.json','UNDELIVERED_*.json','RPC_ERROR_*.json'):
            for p in sorted(directory.glob(pattern)):add(directory.name+'/'+p.name,p)
    for pattern in ('RECOVERY_*.json','APPROVAL_DISPOSITION_*.json','COORDINATOR_SOURCE_STAGE_*.json','EXTERNAL_SOURCE_RECOVERY.json','PREPARE_BINDING.json','ROOT_INPUT_READING.json','PREVIOUS_ACTIVATION_READONLY.json','REMOTE_C157_SUCCESSOR_CHECK.json','NONMODEL_CAPACITY_OBSERVATION_*.json','OWNED_COMPUTATION_*'):
        for p in sorted((RUN/'runtime').glob(pattern)):
            if p.is_file():add('runtime/'+p.name,p)
    for p in sorted((RUN/'runtime/producer_sources').glob('*.py')):
        add('runtime_code/producer_sources/'+p.name,p)
    for name in ('FINAL_BUILDER_CAPABILITY_GATE.json','EXACT_BUILDER_BINDING.json','FINAL_BUILDER_CAPABILITY_GATE_PROBE_EXIT.json','NATIVE_IMPLEMENTATION_BINDING.json','native_cli_bridge.py','codex_controlled.cmd','probe_final_builder.py'):
        p=RUN/'runtime/verifier_gate'/name
        if p.exists():add('native_capability/'+name,p)
    for name in ('SOURCE_IDENTITY.json',):
        p=RUN/'native/generation/data/c157.refs/external'/name
        if p.exists():add('external_source_identity/'+name,p)
    p=PUB/'ARCHIVER_C157_EXTENSION_001.json'
    if p.exists():add('archiver/'+p.name,p)

"""
assert needle2 in s;s=s.replace(needle2,extra2+needle2)
compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','original_sha256':hashlib.sha256(orig).hexdigest(),'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'original_bytes_preserved':backup.name,'scope':'Exact C157 computation/error/permission/recovery evidence added to public archive allowlist. No external full paper, hidden instruction, credential or private transcript export. No remote write performed.'}
(P/'ARCHIVER_C157_EXTENSION_001.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
