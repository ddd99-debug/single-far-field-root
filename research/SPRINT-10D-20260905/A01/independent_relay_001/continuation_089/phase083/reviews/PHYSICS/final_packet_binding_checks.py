"""Independent final selected-packet byte/string and exact scope checks."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, sys
sys.stdout.reconfigure(encoding='utf-8')
OUT=Path(__file__).resolve().parent
BASE=OUT.parent.parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def txt(p): return p.read_text(encoding='utf-8')
def read(p): return json.loads(txt(p),parse_float=str)
binding=read(BASE/'REQ1_INPUT_BINDING.json')
checked=[]
for kind in ['statement','proof','request']:
    row=binding[kind]; p=BASE/row['path']
    assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
    checked.append({'role':kind,'path':str(p.relative_to(BASE)), 'bytes':p.stat().st_size,'sha256':sha(p)})
proof=txt(BASE/binding['proof']['path']); rest=proof
for row in binding['modules']:
    p=BASE/row['path']; s=txt(p).strip()
    assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
    assert proof.count(s)==1
    rest=rest.replace(s,'[AUDITED MODULE '+row['module']+']')
    checked.append({'role':'module '+row['module'],'path':row['path'],'bytes':p.stat().st_size,'sha256':sha(p)})
request=read(BASE/binding['request']['path'])
request_keys=list(request)
for role in ['statement','proof']:
    expected=txt(BASE/binding[role]['path'])
    matches=[k for k,v in request.items() if isinstance(v,str) and v.replace('\r\n','\n')==expected]
    assert len(matches)==1,(role,matches,request_keys)
    checked.append({'role':'request '+role,'key':matches[0],'unicode_text_equal':True})
a1=read(BASE/'tasks/A1/FINAL_PACKET_MANIFEST.json')
btext=txt(BASE/'submission_001_inputs/A1_COMPLETE_SELECTED_PROOF.md')
for row in a1['carrying_files']:
    p=BASE/'tasks'/row['path']
    assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
    assert txt(p).strip() in btext
checked.append({'role':'A1 all carrying files','count':len(a1['carrying_files']),
                'bytes_hashes_and_embedded_text_equal':True,
                'manifest_sha256':sha(BASE/'tasks/A1/FINAL_PACKET_MANIFEST.json')})
for frozen,live in [('A2_RETAINED_PROOF.md','A2/RETAINED_PROOF.md'),
                    ('A3_COMPLETE_PROOF.md','A3/FULL_PROOF_WITH_INPUTS.md'),
                    ('AMPLITUDE_NORM_PROOF.md','A1/SUP_NORM_REMAINDER_OBSTRUCTION.md')]:
    assert (BASE/'submission_001_inputs'/frozen).read_bytes()==(BASE/'tasks'/live).read_bytes()
etext=txt(BASE/'submission_001_inputs/ANGULAR_COMPLETE_PROOF.md')
ecomponents=['ANGULAR_ENERGY_OBSTRUCTION.md','escape_angular_certificate.py','ESCAPE_ANGULAR_CERTIFICATE.json']
for n in ecomponents: assert txt(BASE/n).strip() in etext
erest=etext
for n in ecomponents: erest=erest.replace(txt(BASE/n).strip(),'[AUDITED '+n+']')
checked.append({'role':'E physical proof and exact source/output','files':ecomponents,
                'all_embedded_text_equal':True})
assert F(1787143,10000)/F('190.42')<F('.94')
assert F('180.21745610')/F('181.53871580')<F('.992722')
assert F('190')-F('150')*F(1,2)==115
assert F(1000,1001)*115==F(115000,1001)
result={'scope':'Exact frozen A-E packet binding and wrapper inequalities; physical module proofs separately read. Not a rerun of every continuous-wall source.',
        'bindings':checked,'request_keys':request_keys,
        'all_checks_passed':True,'original_target':'UNRESOLVED'}
(OUT/'final_packet_binding_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
(OUT/'final_packet_unembedded_wrappers.txt').write_text(rest+'\n\nMODULE E WRAPPER\n'+erest,encoding='utf-8')
print(json.dumps(result,indent=2))
print('\nUNEMBEDDED TEXT\n'+rest+'\n\nMODULE E WRAPPER\n'+erest)
