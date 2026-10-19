"""Nonmodel representation-only UTC correction. No clock, Goal, model or process restart."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
R=Path('\\\\?\\'+str(Path(__file__).resolve().parents[4]));M=R/'native/generation/results/c149';P=R/'publication'
get=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def atomic(p,x):
    t=p.with_name(p.name+'.c149tmp');t.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
k=get(R/'RUN_CONTRACT.json');assert k['run_id']=='C149_20261019T054305Z' and k['status']=='CLOSED_CHECKPOINT'
changes={};prior=sha(R/'RUN_CONTRACT.json')
for key,v in list(k.items()):
    if key.endswith('_utc') and isinstance(v,str):
        dt=datetime.fromisoformat(v);assert dt.tzinfo is not None
        normalized=dt.astimezone(timezone.utc).isoformat().replace('+00:00','Z')
        assert datetime.fromisoformat(normalized).timestamp()==dt.timestamp()
        if normalized!=v:changes[key]={'prior':v,'UTC':normalized,'same_unix_timestamp':True};k[key]=normalized
assert k['T0_utc']=='2026-10-19T05:43:05Z' and k['hard_end_utc']=='2026-10-19T15:43:05Z'
k['clock_representation_normalized_at']=now();k['clock_reset']=False
atomic(R/'RUN_CONTRACT.json',k)
old=M/'FINAL_OPERATIONAL_RECEIPT.json';out=get(old)
out.update({'original_T0_utc':k['T0_utc'],'original_hard_end_utc':k['hard_end_utc'],'T0_Hong_Kong':'2026-10-19T13:43:05+08:00','hard_end_Hong_Kong':'2026-10-19T23:43:05+08:00','representation_correction_at':now(),'predecessor_receipt_sha256':sha(old),'predecessor_receipt_preserved':True,'timestamp_representation_changes':changes,'reason':'PowerShell ConvertFrom-Json/ConvertTo-Json converted date strings to local-offset representations of identical instants. Normalize *_utc display only; no T0/deadline/reset change.','prior_run_contract_sha256':prior,'normalized_run_contract_sha256':sha(R/'RUN_CONTRACT.json'),'archive_acknowledgement':get(P/'FINAL_ARCHIVE_DONE.json'),'archive_acknowledgement_sha256':sha(P/'FINAL_ARCHIVE_DONE.json'),'no_model_or_goal_or_process_action':True})
dest=M/'FINAL_OPERATIONAL_BINDING_002.json';assert not dest.exists();atomic(dest,out)
print(json.dumps({'timestamp_representation_only':True,'T0_UTC':k['T0_utc'],'hard_end_UTC':k['hard_end_utc'],'changed_representations':len(changes),'clock_reset':False,'prior_receipt_preserved':True}))
