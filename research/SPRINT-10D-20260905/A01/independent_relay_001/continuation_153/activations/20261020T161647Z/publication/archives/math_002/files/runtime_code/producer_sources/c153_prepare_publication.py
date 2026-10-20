from pathlib import Path
import hashlib,json,shutil
from datetime import datetime,timezone
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
P=A/"publication/archive_nonmodel_002.py"
old=P.read_bytes()
assert not (A/"publication/LAST_PUBLICATION.json").exists()
backup=A/"runtime/unexecuted_archive_template_002.py"
assert not backup.exists()
backup.write_bytes(old)
s=old.decode("utf8")
s=s.replace("roots={'math':longpath(contract['output']),'input':longpath(binding['input'])}",
            "roots={'math':longpath(contract['output']),'input':longpath(binding['input']),'coordinator':RUN/'coordinator'}")
s=s.replace("bb.get('sources',bb.get('files',[]))","bb.get('objects',bb.get('sources',bb.get('files',[])))")
s=s.replace("entry.get('ref',entry.get('immutable_commit'))","entry.get('commit',entry.get('ref',entry.get('immutable_commit')))")
s=s.replace("if allowed_math(r):add(group+'/'+r.as_posix(),p)",
"""if p.name in ('petkov_stoyanov_book47.extracted.txt','NATIVE_SEARCH_RAW.json'):
                skipped.append({'logical_path':group+'/'+r.as_posix(),'reason':'External source full text or retrieval output not needed for proof archive; exact source identity retained','included':False})
                continue
            if allowed_math(r):add(group+'/'+r.as_posix(),p)""")
s=s.replace("add('archiver/archive_nonmodel_006.py',Path(__file__))","add('archiver/archive_nonmodel_002.py',Path(__file__))")
s=s.replace("archive Rethlas C153 fixed quartic reference versus strictly nested CB ","archive Rethlas C153 actual high-frequency physical separation ")
marker="    # Preserve the preceding exact readback only in a later snapshot/commit."
extra="""    # C153-specific supported-client repair, capability and exact prompt evidence.
    for name in ('AUTHOR_RESTART_PROMPT_002.txt','AUTHOR_ROUTE_RESUME_003.txt'):
        p=RUN/name
        if p.exists():add('actual_dispatch/'+name,p)
    for directory in (RUN/'runtime/controller_resumed',RUN/'runtime/controller_routed'):
        if not directory.is_dir():continue
        if (directory/'ACTUAL_THREAD_START_PUBLIC.json').exists():active_controller=directory.name
        for name in safe_controller+('LIVE_STATUS.json','EFFECTIVE_CAPABILITY_GATE.json','ELICITATION_RESPONSES.jsonl','CONTROLLER_ERROR.json'):
            p=directory/name
            if p.exists():add(directory.name+'/'+name,p)
        for p in sorted(directory.glob('ELICITATION_*.json')):
            add(directory.name+'/'+p.name,p)
        for p in sorted(directory.glob('STEER_*.json')):
            add(directory.name+'/'+p.name,p)
    for name in ('EFFECTIVE_CAPABILITY_GATE.json',):
        p=RUN/'runtime/controller'/name
        if p.exists():add('controller/'+name,p)
    for name in (
        'INPUT_BYTE_BINDINGS.json','BOOTSTRAP_CORRECTION.json','DISPATCH_CAPABILITY_DESIGN.json',
        'CLIENT_PROTOCOL_CORRECTION_001.json','MEMORY_ROUTE_REPAIR_002.json','STATUS_TRANSITION_001.json',
        'AUTHOR_CONTROLLER_RESUME_001.json','AUTHOR_CONTROLLER_ROUTE_LAUNCH.json',
        'PRIMARY_SOURCE_RECOVERY_002.json','PRIMARY_PAGE_READ.json','PUBLICATION_ADAPTER_BINDING.json',
        'C153_LOCAL_PROCESS_CHECK.json','STACK_OBSERVATION_RECORD.json','FINAL_ROLE_AUDIT.json',
        'INPUT_SOURCE_LINEAGE.json','MODEL_ROLE_SCOPE.json','FINAL_PROCESS_READBACK.json'
    ):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    gate=RUN/'runtime/verifier_gate'
    for name in ('EFFECTIVE_NATIVE_CAPABILITY_GATE.json','NATIVE_IMPLEMENTATION_BINDING.json','PREFLIGHT_EXIT.json','codex_controlled.cmd'):
        p=gate/name
        if p.exists():add('native_capability/'+name,p)
    for name in ('native_controller_003.py','native_controller_004.py','native_review_owned_001.py','source_recovery_001.py',
                 'finish_c153_controls_003.py','finalize_c153_math_001.py','bind_c153_native_001.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for p in sorted((RUN/'runtime/producer_sources').glob('*')):
        if p.is_file():add('runtime_code/producer_sources/'+p.name,p)
"""
assert marker in s
s=s.replace(marker,extra+"\n"+marker)
# Only remove repeated empty lines; preserve code strings.
s="\n".join(line for i,line in enumerate(s.splitlines()) if line.strip() or (i and s.splitlines()[i-1].strip()))+"\n"
compile(s,str(P),"exec")
P.write_text(s,encoding="utf8")
dst=A/"runtime/producer_sources";dst.mkdir(exist_ok=True)
producer_rows=[]
for name in ("c153_bootstrap_readonly.py","c153_finish_input_read.py","c153_prepare_native.py",
             "c153_repair_client_prepare.py","c153_memory_route_repair.py","c153_launch_routed.py",
             "c153_prepare_native_verifier_gate.py","c153_prepare_review_runner.py","c153_prepare_publication.py"):
 p=Path("G:/")/name
 if p.exists():
  q=dst/name;shutil.copyfile(p,q)
  producer_rows.append({"actual_path":str(p),"archived_copy":str(q.relative_to(A)),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
record={"at":datetime.now(timezone.utc).isoformat(),"old_template_sha256":hashlib.sha256(old).hexdigest(),
        "old_template_not_executed_for_publication":True,
        "actual_helper_sha256":hashlib.sha256(P.read_bytes()).hexdigest(),
        "shared_channel_unchanged":True,"original_source_files":producer_rows,
        "same_hard_stop_archiver_path":True,"no_remote_writes_yet":True}
(A/"runtime/PUBLICATION_ADAPTER_BINDING.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf8")
print(json.dumps({"publication_helper_ready":True,"sha256":record["actual_helper_sha256"],"remote_writes":0}))
