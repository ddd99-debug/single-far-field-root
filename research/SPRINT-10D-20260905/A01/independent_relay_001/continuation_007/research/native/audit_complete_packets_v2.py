from pathlib import Path
import hashlib,json,sys
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def text_sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def check_embeddings(source, seen=None):
    seen=set() if seen is None else seen
    assert source.resolve().is_relative_to(lane)
    if source in seen: return [],[]
    seen.add(source)
    proof=source.read_bytes()
    byte_paths=[]
    text_paths=[]
    if source.name=='blueprint_v2.md' and source.parent.name=='rotation_helper':
        audit=json.loads((source.parent/'assembly_audit_v2.json').read_text(encoding='utf-8'))
        normalized=source.read_text(encoding='utf-8')
        assert text_sha(normalized)==audit['blueprint_sha256']
        parts=dict(audit['component_sha256'])
        parts['statement_v2.md']=audit['statement_sha256']
        for name,digest in parts.items():
            part=source.parent/name
            assert part.resolve().is_relative_to(lane)
            content=part.read_text(encoding='utf-8')
            assert text_sha(content)==digest
            assert content in normalized
            text_paths.append(part.relative_to(root).as_posix())
        return byte_paths,text_paths
    assembly=source.parent/'ASSEMBLY_AUDIT.json'
    if not assembly.exists(): return byte_paths,text_paths
    audit=json.loads(assembly.read_text(encoding='utf-8'))
    assert 'sources' in audit, 'Unrecognized assembly schema'
    for item in audit['sources']:
        component=root/item['path']
        assert component.resolve().is_relative_to(lane)
        data=component.read_bytes()
        assert len(data)==item['bytes'] and sha(component)==item['sha256']
        assert data in proof
        byte_paths.append(item['path'])
        child_bytes,child_text=check_embeddings(component,seen)
        byte_paths.extend(child_bytes)
        text_paths.extend(child_text)
    return list(dict.fromkeys(byte_paths)),list(dict.fromkeys(text_paths))
reports=[]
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
    byte_paths,text_paths=check_embeddings(p/'blueprint.md')
    proof=(p/'blueprint.md').read_bytes()
    verified=p/'blueprint_verified.md'
    if verified.exists(): assert verified.read_bytes()==proof
    else: verified.write_bytes(proof)
    reports.append({'packet':name,'verdict':'correct','critical_errors':0,'gaps':0,'endpoint':report['endpoint'],'proof_sha256':sha(p/'blueprint.md'),'request_sha256':sha(p/'verification_request.json'),'report_sha256':sha(p/'verification.json'),'raw_report_preserved':True,'exact_request_text':True,'verified_copy_identical':True,'complete_source_embeddings':byte_paths,'normalized_nested_component_embeddings':text_paths})
index={'problem_id':'relay001/main','continuation':'007','original_goal_resolved':False,'accepted_packets':reports}
(lane/'VERIFICATION_INDEX.json').write_text(json.dumps(index,indent=2)+'\n',encoding='utf-8')
(lane/'COMPLETE_PACKET_AUDIT.json').write_text(json.dumps({'all_assertions_passed':True,'audit_script':'audit_complete_packets_v2.py','preserved_failed_audit':'packet_audit_raw.json',**index},indent=2)+'\n',encoding='utf-8')
print(json.dumps(index))
