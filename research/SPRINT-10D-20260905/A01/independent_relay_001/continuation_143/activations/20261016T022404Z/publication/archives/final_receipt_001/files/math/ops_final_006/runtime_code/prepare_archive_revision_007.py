from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast
A=Path(__file__).resolve().parents[1];P=A/'publication';M=A/'native/generation/results/c143'
old=P/'archive_nonmodel_003.py';b=old.read_bytes()
assert hashlib.sha256(b).hexdigest()=='8085aa57ffdf668976cd72ae8216cb2a3d269fafa514e041431aae9abd38aac6'
s=b.decode('utf8')
needle="    s=relative.as_posix();name=relative.name\n"
extra="""    # Exact public activation records only; no transcript/log wildcard.
    exact_public={
      'ops_continuation_005/ACTUAL_PROMPT.txt',
      'ops_controller_race_005/ACTUAL_ATTEMPTED_COMMAND_076.json',
      'ops_controller_race_005/CONTROLLER_ERROR.json',
      'ops_controller_race_005/PROCESS_EXIT.json',
      'ops_controller_race_005/SCOPE.json',
      'ops_final_006/AUTHOR_READONLY_STATUS.json',
      'ops_final_006/OLD_GOAL_READONLY.json',
      'ops_final_006/PROCESS_EXIT.json',
      'ops_final_006/PROCESS_START.json',
      'ops_final_006/QUOTA_READONLY.json',
      'ops_final_006/STOP_EVIDENCE.json',
      'ops_final_006/WATCHDOG_ACTUAL_CLOSED.json',
      'ops_final_006/WATCHDOG_CLOSE.json',
      'ops_final_006/FINAL_ARCHIVE_DONE.json',
      'ops_final_006/DEADLINE_ARCHIVER_CLOSED.json',
      'ops_final_006/NONMODEL_TERMINAL_LIVENESS.json',
      'FOCUSED_LOOP_CHECKPOINT_035.json',
      'MEMBERSHIP_CHECKPOINT_034.json'}
    if s in exact_public or re.fullmatch(r'PACKET_[0-9]{3}_CHECKSUMS\\.sha256',s) or re.fullmatch(r'review_[0-9]{3}/ACTUAL_FINAL_STATE\\.json',s):return True
"""
assert s.count(needle)==1;s=s.replace(needle,needle+extra)
needle2="    add('archiver/archive_nonmodel_003.py',Path(__file__))"
assert s.count(needle2)==1
s=s.replace(needle2,"    for p in sorted(RUN.glob('ACTUAL_CONTINUATION_PROMPT_*.txt')):\n        add('actual_dispatch/'+p.name,p)\n    add('archiver/archive_nonmodel_004.py',Path(__file__))")
ast.parse(s)
target=P/'archive_nonmodel_004.py';assert not target.exists();target.write_text(s,encoding='utf8')
record={'at':datetime.now(timezone.utc).isoformat(),'new_helper':'archive_nonmodel_004.py','sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'old_helper_sha256':hashlib.sha256(b).hexdigest(),'purpose':'exact allowlist supplement for user-requested actual continuation prompt, checksum originals and selected final public metadata; no transcript wildcard','shared_configuration_changed':False,'existing_math_or_acceptance_changed':False,'remote_mutations':0,'superseded_unpublished_snapshot':'final_001 (GET-only preparation; never publish)','new_final_label':'final_002'}
(P/'ARCHIVER_IDENTITY_007.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
(M/'ARCHIVER_IDENTITY_007.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))

