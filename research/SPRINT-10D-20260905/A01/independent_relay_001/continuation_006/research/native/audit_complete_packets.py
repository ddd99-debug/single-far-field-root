"""Exact artifact checks; this is not mathematical proof verification."""
from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_006'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
for target,sources in [
 ('bridge_tests_v1/blueprint.md',['circulation_v1/blueprint.md','PHASE_POWER_ATTEMPT.md','current_helper/CUP_BACKFLOW_COMPLETE_PROOF.md']),
 ('bridge_tests_v2/blueprint.md',['bridge_tests_v1/blueprint.md','current_helper/LOW_FREQUENCY_NONVANISHING_COMPLETE_PROOF.md'])]:
    body=(lane/target).read_bytes()
    for source in sources:
        exact=(lane/source).read_bytes()
        ok=exact in body
        checks.append({'kind':'complete_byte_embedding','target':target,'source':source,'source_sha256':sha(lane/source),'ok':ok})
        assert ok,(target,source)
index=[]
for name in ('circulation_v1','bridge_tests_v1','bridge_tests_v2','product_cell_v1'):
    p=lane/name
    req=json.loads((p/'verification_request.json').read_text(encoding='utf-8'))
    assert req['statement']==(p/'statement.md').read_text(encoding='utf-8')
    assert req['proof']==(p/'blueprint.md').read_text(encoding='utf-8')
    item={'candidate':name,'proof_sha256':sha(p/'blueprint.md'),'request_sha256':sha(p/'verification_request.json'),'proof_bytes':(p/'blueprint.md').stat().st_size,'request_matches_complete_files':True}
    if name=='bridge_tests_v1':
        status=json.loads((p/'STATUS.json').read_text(encoding='utf-8'))
        assert status['submission_status']=='NOT_RUN'
        assert not (p/'verification.json').exists()
        item.update({'submission_status':'NOT_RUN','native_verdict':None,'reason':status['reason']})
    else:
        raw=json.loads((p/'verification_raw.json').read_text(encoding='utf-8'))
        report=json.loads((p/'verification.json').read_text(encoding='utf-8'))
        assert raw['structuredContent']==report
        assert report['statement']==req['statement']
        ok=report['verdict']=='correct' and not report['verification_report']['critical_errors'] and not report['verification_report']['gaps']
        assert ok,name
        assert (p/'blueprint_verified.md').read_bytes()==(p/'blueprint.md').read_bytes()
        item.update({'submission_status':'COMPLETED','native_verdict':report['verdict'],'critical_errors':len(report['verification_report']['critical_errors']),'gaps':len(report['verification_report']['gaps']),'endpoint':report.get('endpoint'),'verification_sha256':sha(p/'verification.json'),'verified_copy_identical':True})
    index.append(item)
(lane/'COMPLETE_PACKET_AUDIT.json').write_text(json.dumps({'checks':checks,'all_pass':True},indent=2)+'\n',encoding='utf-8')
(lane/'VERIFICATION_INDEX.json').write_text(json.dumps({'problem_id':'relay001/main','original_goal_verified':False,'candidates':index},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'byte_embeddings_checked':len(checks),'accepted_native_packets':3,'prepared_not_run_packets':1,'all_checks_pass':True}))
