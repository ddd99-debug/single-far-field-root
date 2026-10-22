"""Stage11-only nonmodel cutoff and no-restart admission policy."""
from pathlib import Path
import datetime as dt,json,sys
OPS=Path(__file__).resolve().parent
def inspect_policy(now=None):
    s=json.loads((OPS/'stage.json').read_text())
    assert s['stage_id']=='20261014T075449Z'
    assert s['project_id']=='cb-uniqueness-20261010t153933z'
    assert s['logical_main_id']=='01a1267c-131b-7d33-9e53-147512812cca'
    assert s['native_goal_id']=='ddcd5d7a-b27f-4124-8db4-a3fe1c405f47'
    t0=dt.datetime.fromisoformat(s['t0_utc'])
    cutoff=min(dt.datetime.fromisoformat(s['hard_deadline_utc']),dt.datetime.fromisoformat(s['T_stop']),t0+dt.timedelta(seconds=36000))
    current=now or dt.datetime.now(dt.timezone.utc)
    reasons=[]
    if s['status']!='ACTIVE':reasons.append('STAGE_NOT_ACTIVE:'+s['status'])
    for name in ['STOPPED.json','WATCHDOG_DONE','STOP_REQUESTED.json','QUOTA_GUARD_STOP_REQUEST.json']:
        if (OPS/name).exists():reasons.append(name)
    live=json.loads((Path(s['project_dir'])/'LIVE_STAGE.json').read_text())
    if live.get('stage_id')!=s['stage_id'] or live.get('native_goal_id')!=s['native_goal_id']:reasons.append('LIVE_STAGE_IDENTITY_MISMATCH')
    if live.get('status')!='ACTIVE':reasons.append('LIVE_STAGE_NOT_ACTIVE')
    if current>=cutoff:reasons.append('ABSOLUTE_CUTOFF_REACHED')
    return {'observed_at_utc':current.isoformat(),'stage_id':s['stage_id'],'status':s['status'],
        'T0':t0.isoformat(),'T_stop':cutoff.isoformat(),'max_wall_seconds':36000,
        'remaining_seconds':max(0,(cutoff-current).total_seconds()),
        'admit_model':not reasons,'denial_reasons':reasons,'no_model_request':True}
def require_model_admission():
    r=inspect_policy()
    if not r['admit_model']:raise SystemExit(json.dumps(r,ensure_ascii=False))
    return r
if __name__=='__main__':
    r=inspect_policy();print(json.dumps(r,ensure_ascii=False))
    if len(sys.argv)>1 and sys.argv[1]=='check-model' and not r['admit_model']:sys.exit(3)
