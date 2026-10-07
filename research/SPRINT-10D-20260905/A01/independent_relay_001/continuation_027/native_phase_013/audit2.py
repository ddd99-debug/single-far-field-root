from pathlib import Path
import hashlib,json,re
p=Path(__file__).resolve().parent
base=p.parent
workspace=p.parents[3]
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
out={'original_goal':'UNRESOLVED','bindings':[],'older_manifests':[],'older_checked':0,'older_mismatches':[]}
for reqn,sn,pn,rn in [('req1.json','S.md','P.md','resp1.json'),('reqv.json','SV.md','PV.md','respv.json')]:
    req=json.loads((p/reqn).read_bytes())
    assert req['statement']==(p/sn).read_bytes().decode()
    assert req['proof']==(p/pn).read_bytes().decode()
    row={'request':reqn,'request_sha256':sha(p/reqn),'statement_file':sn,'statement_sha256':sha(p/sn),'proof_file':pn,'proof_sha256':sha(p/pn),'source_strings_match_request':True}
    if (p/rn).exists():
        response=json.loads((p/rn).read_bytes())
        a=json.loads(response['content'][0]['text']);b=response['structuredContent']
        assert a==b and b['statement']==req['statement']
        row.update({'response':rn,'response_sha256':sha(p/rn),'response_representations_equal':True,'response_statement_matches':True,'verdict':b['verdict'],'critical_errors':b['verification_report']['critical_errors'],'gaps':b['verification_report']['gaps']})
    else:row['response_status']='pending'
    out['bindings'].append(row)
proof=(p/'PV.md').read_bytes().decode()
code=proof.split('## Complete executable certificate\n\n```python\n',1)[1].split('\n```',1)[0]
assert code==(p/'cert2.py').read_bytes().decode()
certificate=proof.split('## Actual complete certificate output\n\n```json\n',1)[1].split('\n```',1)[0]
assert certificate==(p/'c2.json').read_bytes().decode()
out['vortex_appended_source_and_output_exact']=True
for directory in [base]+[base/f'phase_{i:03d}' for i in range(1,13)]:
    manifest=directory/'CHECKSUMS.sha256'
    if not manifest.exists():continue
    checked=0
    for line in manifest.read_bytes().decode().splitlines():
        m=re.match(r'^([0-9a-fA-F]{64})\s+\*?(.+)$',line)
        if not m:continue
        name=m.group(2).replace('\\','/')
        if directory==base and not name.startswith('results/c018_original/C018_NATIVE_LEAD_001/'):continue
        target=((workspace if directory==base else directory)/name).resolve()
        if not target.is_relative_to(workspace):raise ValueError('manifest target outside workspace')
        checked+=1
        if not target.exists() or sha(target)!=m.group(1).lower():out['older_mismatches'].append(str(target.relative_to(workspace)))
    out['older_checked']+=checked
    out['older_manifests'].append({'path':str(manifest.relative_to(workspace)),'sha256':sha(manifest),'entries_checked':checked})
assert not out['older_mismatches']
(p/'BIND.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps({'request_bindings':out['bindings'],'older_entries_checked':out['older_checked'],'older_mismatches':out['older_mismatches'],'vortex_appendices_exact':True},indent=2))
