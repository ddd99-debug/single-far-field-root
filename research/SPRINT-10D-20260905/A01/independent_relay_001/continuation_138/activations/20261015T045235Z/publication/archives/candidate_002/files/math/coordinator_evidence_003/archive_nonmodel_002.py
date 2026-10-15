"""Append-only archive adapter for the same C138 run after its documented recovery.

Original archiver and historical stop evidence are immutable. This adapter adds
the recovery records and uses the current controller for the actual final stop.
No configuration, Git index, mathematical verdict, or old branch is modified.
"""
from pathlib import Path

source = (Path(__file__).resolve().parent/'archive_nonmodel_001.py').read_text(encoding='utf-8')
source = source.replace("'runtime/controller'", "'runtime/controller_recovery_002'")
source = source.replace("'runtime/controller/STOP_EVIDENCE.json'", "'runtime/controller_recovery_002/STOP_EVIDENCE.json'")
source = source.replace("'SOURCE_BINDINGS_003.json')", "'SOURCE_BINDINGS_003.json','ACTUAL_RECOVERY_PROMPT_002.txt')")
source = source.replace("safe_controller=('ACTUAL_THREAD_START_PUBLIC.json',", "safe_controller=('ACTUAL_THREAD_RESUME_PUBLIC.json','AUTHOR_BEFORE_RECOVERY.json','RECOVERY_SCOPE.json','ACTUAL_THREAD_START_PUBLIC.json',")
anchor = '    # Preserve the preceding exact readback only in a later snapshot/commit.\n'
assert source.count(anchor) == 1
history = """    # Keep the first controller's true interruption, distinct from current state.
    for name in safe_controller:
        p=RUN/'runtime/controller'/name
        if p.exists():add('controller_history_001/'+name,p)
    for p in sorted((RUN/'runtime/controller').glob('STEER_*.json')):
        add('controller_history_001/'+p.name,p)
    for name in ('RECOVERY_IMPLEMENTATION_002.json','native_controller_001.py','native_controller_recovery_002.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_public/'+name,p)
"""
source = source.replace(anchor, history+anchor)
source = source.replace("'quota_epoch':contract['week_resets_at'],", "'initial_quota_epoch':contract['week_resets_at'],'quota_epoch':quota.get('resets_at','UNKNOWN'),")
source = source.replace("+'; quota epoch: '+str(contract['week_resets_at'])", "+'; initial quota epoch: '+str(contract['week_resets_at'])+'; last quota epoch: '+str(quota.get('resets_at','UNKNOWN'))")
exec(compile(source,__file__,'exec'))
