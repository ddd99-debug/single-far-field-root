"""Additive R017 checkpoint; original third-party full texts remain local only."""
from pathlib import Path
import sys,json,hashlib,datetime
from publication import publish,readback
R=Path(__file__).resolve().parents[1];REPO=R.parents[3]
tag=sys.argv[1]
assert tag.replace('_','').isalnum()
assert not (R/'delivery'/f'{tag}_PUBLICATION.json').exists()
excluded=[];paths=[]
def include(p):
 if not p.is_file() or p.suffix=='.pyc':return
 # These files contain full third-party text/tool extraction, not our proof.
 if p.suffix.lower()=='.pdf' or p.name.startswith('SCWGS11_web_') or p.name in {'CWMonkSIMA2008.txt','CWMonkSIMA2008.pdf'}:
  b=p.read_bytes();excluded.append({'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'reason':'Third-party full text retained locally; cited and scoped in authored proof, not republished.'});return
 paths.append(p)
for folder in ['results/frozen','results','input/prompts']:
 it=(R/folder).rglob('*') if folder=='results/frozen' else (R/folder).iterdir()
 for p in it:include(p)
for name in ['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md','CONTROL_AND_DELIVERY.md']:
 include(R/name)
include(R/'INPUT_BINDING.json')
for p in (R/'input/references').glob('*.md'):include(p)
for p in (R/'runtime').glob('*.py'):include(p)
for name in ['ACTIVATION_BINDING.json','NATIVE_CONTEXT_MANIFEST.json','NATIVE_PREPARATION.json','GOAL_TOOL_ACTIVE_READBACK.json','GOAL_TOOL_REVIEW_STAGE_READBACK.json']:
 include(R/'runtime'/name)
for role in ['generation','P','C','R','R1','R2']:
 for name in ['AGENTS.md','input/PROJECT_BINDING.json','input/EXACT_INPUTS.json']:
  include(R/'native'/role/name)
for stage in sorted((R/'runtime/dispatches').iterdir()):
 if not stage.is_dir():continue
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','COMPLETION.json','FINAL.md']:
  include(stage/name)
for pattern in ['DELIVERY_*.json','MAIN_INPUT_DELIVERY_*.json']:
 for p in (R/'runtime').glob(pattern):include(p)
for name in ['FIRST_DRAFTS_002_REQUEST.json','FIRST_DRAFTS_002_ADD_RETURN.json','FIRST_DRAFTS_002_INDEX_BYTE_AUDIT.json','FIRST_DRAFTS_002_LIVE_RPC_SNAPSHOT.jsonl']:
 include(R/'runtime'/name)
for name in ['DISPATCH_GATE.json','DEADLINE_GATE_READBACK.json','DEADLINE_OWNED_STOP.json','DEADLINE_GOAL_PAUSE_READBACK.json','WATCHDOG_FINISHED.json','EARLY_CLOSE_REQUEST.json','request_early_close.py','GOAL_TOOL_FINAL_READBACK.json','MODEL_LIFECYCLE_CLOSURE.json','record_model_closure.py','PAUSE_PENDING.json','PAUSE_PENDING_RESOLVED.json']:
 include(R/'runtime'/name)
for name in ['PROCESS.json','RPC.jsonl','STOP.json']:
 # An open Windows log can report stale stat size while its bytes are readable.
 # Preserve it in place, and publish it only once its owned writer is closed.
 if name=='RPC.jsonl' and not (R/'runtime/production_goal_rpc/STOP.json').exists():continue
 include(R/'runtime/production_goal_rpc'/name)
for p in (R/'delivery').glob('*.json'):include(p)
scope=R/'delivery'/f'{tag}_PUBLICATION_SCOPE.json'
assert not scope.exists()
scope.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'included':'Own visible prompts, proofs, scripts, exact outputs and compact public receipts; immutable frozen stages may duplicate earlier own files.','excluded_local_only':excluded,'private_reasoning_and_full_public_tool_exports':'Not selected; preserve locally without publishing private analysis or full third-party extraction.'},indent=2)+'\n',encoding='utf-8')
include(scope);include(Path(__file__))
ref,changed=publish(tag,[p.relative_to(REPO).as_posix() for p in paths])
receipt=readback(tag,ref,changed)
print(json.dumps({'commit':ref,'files':len(changed),'all_equal':receipt['all_equal'],'third_party_local_only':len(excluded)}))
