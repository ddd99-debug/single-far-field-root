from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R/'resumption_001'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
proof=ROOT/'results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md'
assert proof.is_file()
assert read(R/'dispatches/MAIN_005/COMPLETION.json')['exit_code']==0
publication=read(ROOT/'delivery/FINAL_MATH_005_PUBLICATION.json')
receipts=[p for p in (ROOT/'delivery').glob('FINAL_MATH_005_REMOTE_READBACK*.json') if 'RETRY' not in p.name and '_001.' not in p.name]
assert any(read(p).get('all_equal') and read(p).get('commit')==publication['commit'] for p in receipts),'No complete fixed math readback'
out=C/'EARLY_CLOSE_REQUEST.json';assert not out.exists()
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authorized_scope':'User-authorized bounded R008 with independent close; original deadline not extended','reason':'Completed actual distinct source attacks and exact limited reviews; original main adjudicated bounded mathematical checkpoint, complete M/N2/X2 still unproved','main_adjudication_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'fixed_math_commit':publication['commit'],'activation_id':read(R/'RUN_CLOCK.json')['activation_id'],'original_clock':read(R/'RUN_CLOCK.json'),'close_dispatch':True,'stop_registered_owned_tasks':True,'pause_same_goal_and_read_back':True,'no_next_round':True,'not_goal_complete':True}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
