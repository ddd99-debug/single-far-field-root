from pathlib import Path
import hashlib, json, sys
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
reports=[]
def check_embeddings(packet, proof, seen=None):
    seen=set() if seen is None else seen
    assembly=packet/'ASSEMBLY_AUDIT.json'
    if not assembly.exists(): return []
    found=[]
    for s in json.loads(assembly.read_text(encoding='utf-8'))['sources']:
        source=root/s['path']
        assert source.resolve().is_relative_to(lane)
        content=source.read_bytes()
        assert len(content)==s['bytes']
        assert sha(source)==s['sha256']
        assert content in proof
        found.append(s['path'])
        if source not in seen:
            seen.add(source)
            found.extend(check_embeddings(source.parent,content,seen))
    return list(dict.fromkeys(found))
for name in sys.argv[1:]:
    p=lane/name
    assert p.resolve().is_relative_to(lane)
    req=json.loads((p/'verification_request.json').read_text(encoding='utf-8'))
    raw=json.loads((p/'verification_raw.json').read_text(encoding='utf-8'))
    report=json.loads((p/'verification.json').read_text(encoding='utf-8'))
    assert req['statement']==(p/'statement.md').read_text(encoding='utf-8')
    assert req['proof']==(p/'blueprint.md').read_text(encoding='utf-8')
    assert raw['structuredContent']==report
    assert report['statement']==req['statement']
    assert report['endpoint']=='http://127.0.0.1:8093/verify'
    assert report['verdict']=='correct'
    assert not report['verification_report']['critical_errors']
    assert not report['verification_report']['gaps']
    proof=(p/'blueprint.md').read_bytes()
    verified=p/'blueprint_verified.md'
    if verified.exists(): assert verified.read_bytes()==proof
    else: verified.write_bytes(proof)
    embeddings=check_embeddings(p,proof)
    reports.append({'packet':name,'verdict':'correct','critical_errors':0,'gaps':0,'endpoint':report['endpoint'],'proof_sha256':sha(p/'blueprint.md'),'request_sha256':sha(p/'verification_request.json'),'report_sha256':sha(p/'verification.json'),'raw_report_preserved':True,'exact_request_text':True,'verified_copy_identical':True,'complete_source_embeddings':embeddings})
index={'problem_id':'relay001/main','continuation':'007','original_goal_resolved':False,'accepted_packets':reports}
(lane/'VERIFICATION_INDEX.json').write_text(json.dumps(index,indent=2)+'\n',encoding='utf-8')
(lane/'COMPLETE_PACKET_AUDIT.json').write_text(json.dumps({'all_assertions_passed':True,**index},indent=2)+'\n',encoding='utf-8')
print(json.dumps(index))
