"""Continue the ALREADY frozen J5 serial computation after Goal rebind.
No fit, no new family, no model, no child, no permission retry.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os,traceback
O=Path(__file__).resolve().parent;A=O.parents[3];R=A/'runtime'
now=lambda:datetime.now(timezone.utc).isoformat()
log=O/'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl'
def emit(event,**kw):
 v=dict(event=event,at=now(),pid=os.getpid(),**kw)
 with log.open('a',encoding='utf8') as f:f.write(json.dumps(v)+'\n')
 print(json.dumps(v),flush=True)
def main():
 assert not log.exists()
 binding=json.loads((R/'goal_amendment/GOAL_BINDING.json').read_bytes())
 assert binding['activation_id']=='C157_20261021T031027Z' and binding['status']=='active'
 assert binding['fixed_research_deadline'] is None
 assert (R/'goal_amendment/CONTINUE_EXISTING_WORK.json').exists()
 assert not (O/'FREQUENCY_SURFACE_RUN_001.jsonl').exists()
 emit('START',predecessor='serial_author_continuation_001.py',
      predecessor_boundary='ANCHOR_SAVED_FULL_SURFACE_NOT_STARTED',
      script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      fixed_research_deadline=None,new_author=False,new_model_request=False)
 stage='FULL_J5_SURFACE'
 try:
  import run_frequency_surface_001 as surface
  surface.main()
  stage='COMBINE_FULL_BOX'
  import combine_full_box_001 as combine
  combine.main();emit('FULL_BOX_STRICT_MARGIN')
  stage='FREEZE_AUTHOR_PACKAGE'
  import assemble_author_package_001 as package
  package.main()
  emit('COMPUTATION_FINISHED',next='Coordinator freezes full candidate then independent native review; no automatic next request.')
 except BaseException as exc:
  (O/'AUTHOR_PIPELINE_FAILURE_002.txt').write_text(traceback.format_exc(),encoding='utf8')
  emit('FAILURE_PRESERVED',stage=stage,error=repr(exc),automatic_retry=False)
  raise
if __name__=='__main__':main()

