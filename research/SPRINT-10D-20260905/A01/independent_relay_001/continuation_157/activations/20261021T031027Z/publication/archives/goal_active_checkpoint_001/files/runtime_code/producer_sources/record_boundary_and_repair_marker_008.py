"""Record the actual saved boundary and repair only the marker location.
The denied runtime write is NOT retried and no permissions change.
"""
from pathlib import Path
from datetime import datetime,timezone
import sys,json,hashlib,ast,os
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment';O=A/'native/generation/results/c157'
sys.path.insert(0,str(R));from hard_stop_watchdog import process_time
now=lambda:datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(p,v):
 q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(q,p)
failed=O/'AUTHOR_PIPELINE_FAILURE_001.txt'
assert "SAVE_BOUNDARY_READY.json" in failed.read_text(encoding='utf8') and "PermissionError" in failed.read_text(encoding='utf8')
assert process_time(50968) is None and process_time(19040) is None
assert not (O/'FREQUENCY_SURFACE_RUN_001.jsonl').exists()
cert=json.loads((O/'ANCHOR_SUBBOX_CERTIFICATE_003.json').read_bytes())
assert cert['advertised_strict_margin'][0]>0
live=json.loads((R/'controller002/LIVE_STATUS.json').read_bytes())
assert live['turn_id'] is None and live['main_returned']
assert process_time(46320)==134370282276056631 and process_time(50604)==134370282277278312
p=O/'run_frequency_surface_001.py'
backup=D/'run_frequency_surface_001.failed_runtime_marker.py'
assert not backup.exists();backup.write_bytes(p.read_bytes())
s=p.read_text(encoding='utf8')
a=s.index("    # A save boundary before");b=s.index("    anchor=read(",a)
s=s[:a]+"""    activation=O.parents[3]
    released=json.loads((O/'C157_GOAL_CONTINUATION_RELEASE.json').read_bytes())
    assert released['activation_id']=='C157_20261021T031027Z'
    assert released['fixed_research_deadline'] is None and released['goal_readback_active']
""" +s[b:]
ast.parse(s);p.write_text(s,encoding='utf8',newline='\n')
wrapper=O/'serial_full_after_goal_002.py'
backup2=D/'serial_full_after_goal_002.pre_local_release.py'
assert not backup2.exists();backup2.write_bytes(wrapper.read_bytes())
s=wrapper.read_text(encoding='utf8')
s=s.replace("binding=json.loads((R/'goal_amendment/GOAL_BINDING.json').read_bytes())","binding=json.loads((O/'C157_GOAL_CONTINUATION_RELEASE.json').read_bytes())")
s=s.replace("assert (R/'goal_amendment/CONTINUE_EXISTING_WORK.json').exists()","assert binding['goal_readback_active']")
ast.parse(s);wrapper.write_text(s,encoding='utf8',newline='\n')
atomic(D/'SAVE_BOUNDARY_OBSERVED_AFTER_MARKER_REFUSAL.json',{
 'at':now(),'activation_id':'C157_20261021T031027Z','state':'ANCHOR_SAVED_PIPELINE_EXITED_FULL_BOX_NOT_STARTED',
 'anchor_certificate_sha256':sha(O/'ANCHOR_SUBBOX_CERTIFICATE_003.json'),
 'original_failure_path':str(failed),'original_failure_sha256':sha(failed),
 'responsibility':'Coordinator-added marker attempted runtime write outside native author workspace. Mathematics/evaluator not implicated.',
 'repair':'Marker is coordinator-provided public Goal evidence in author-owned results directory; no failed runtime write retried.',
 'driver_failed_source_sha256':sha(backup),'driver_repaired_sha256':sha(p),
 'no_permission_config_change':True,'old_computation_pids_absent':[50968,19040],
 'current_author_turn':live,'independent_review':'NONE'})
atomic(R/'commands/091_goal_amendment_saved_boundary_stop.json',{'action':'stop','reason':'GOAL_AMENDMENT_AT_SAVED_ANCHOR_BOUNDARY_OLD_COMPUTATION_EXITED'})
print(json.dumps({'state':'SAVED_BOUNDARY_STOP_REQUESTED','at':now(),'anchor_advertised_margin':cert['advertised_strict_margin']}))

