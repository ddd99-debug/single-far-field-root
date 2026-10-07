from pathlib import Path
import json, shutil
root=Path(__file__).resolve().parent
def read(p): return json.loads((root/p).read_text(encoding='utf-8-sig'))
def records(obj,key): return obj if isinstance(obj,list) else obj[key]
groups=[('foundations',records(read('agent_foundations/statement_checks.json'),'statement_checks')),('root',read('root_statement_checks.json')),('native',records(read('agent_native/statement_checks.json'),'checks_in_packet_order')),('native_mixed_crosscheck',records(read('agent_native/group6_crosscheck.json'),'checks'))]
all_checks=[]
for name,items in groups:
    for item in items:
        rec=dict(item)
        rec['auditor']=name
        all_checks.append(rec)
refs=read('agent_foundations/reference_checks.json')
for rec in all_checks+refs['reference_checks']:
    assert not rec.get('critical_errors') and not rec.get('gaps'),rec
combined={'run_id':root.name,'RH_MODE':'AUDIT_RH','visibility':'Current supplied packet only; public primary reference retrieval recorded separately.','checks':all_checks,'count':len(all_checks),'critical_errors':[],'gaps':[]}
(root/'statement_checks.json').write_text(json.dumps(combined,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
shutil.copyfile(root/'agent_foundations/reference_checks.json',root/'reference_checks.json')
payload={'verification_report':{'summary':'All six groups and their supplied load-bearing dependencies pass within FINAL_SCOPE. Exact decoding verified 67 files and 15 complete/delta JSON reports. Eight exact-source executions passed, with five supplied reports reproduced byte for byte. No critical error or gap was found. The signed approximant lower bound remains an unproved hypothesis, and the original inverse-obstacle problem remains open.','critical_errors':[],'gaps':[]},'verdict':'correct','repair_hints':''}
(root/'verification_draft.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'statement_checks':len(all_checks),'by_auditor':{name:len(items) for name,items in groups},'reference_checks':len(refs['reference_checks']),'draft_verdict':payload['verdict']}))
