"""Prepare NEW C158 copies of inspected C157 source; never run old entry points."""
from pathlib import Path
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
OLD=ROOT/'data/c158.refs/dependencies/C157/fetched/math'
OUT=ROOT/'results/c158/certificate_005'
OUT.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,s):
    p=OUT/n;assert not p.exists();p.write_text(s,encoding='utf8')
bindings=json.loads((ROOT/'data/c158.refs/ADDITIONAL_DEPENDENCIES_003.json').read_text())
checked=[]
for b in bindings['files']:
    raw=(ROOT/'data/c158.refs/dependencies/C157/fetched'/b['logical_path']).read_bytes()
    assert len(raw)==b['bytes'] and sha(raw)==b['sha256'];checked.append(b)
provenance=[]
for name in ['certify_surface_002.py','audit_ieee_002.py','frequency_surface_evaluator_001.py','audit_frequency_surface_001.py']:
    raw=(OLD/name).read_bytes();s=raw.decode('utf8')
    provenance.append(dict(source='data/c158.refs/dependencies/C157/fetched/math/'+name,source_sha256=sha(raw)))
    # All local paths use extended Windows syntax, including imported helpers.
    s=s.replace('Path(__file__).resolve().parent',"Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))")
    if name in ['certify_surface_002.py','audit_ieee_002.py']:
        s=s[:s.index('\ndef main():')]+'\n# Old executable entry point deliberately omitted in C158 helper copy.\n'
    if name=='frequency_surface_evaluator_001.py':
        s=s.replace('J=5;Q=8;DEG=J+Q;KAP=19737/1600;HH=177/1000','J=9;Q=12;DEG=J+Q;KAP=33/2;HH=1/4')
        s=s.replace('FREQUENCY_FIELD_EXACT_INPUT_005.json','INPUT.json').replace('==2564','==4496')
        s=s.replace('Target-specific J5/Q8','C158 J9/Q12')
    if name=='audit_frequency_surface_001.py':
        s=s.replace('N=2564;J=5;Q=8;L=14','N=4496;J=9;Q=12;L=22')
        s=s.replace('FREQUENCY_FIELD_EXACT_INPUT_005.json','INPUT.json')
        s=s.replace('len(weights)==6','len(weights)==10').replace('2**44','2**42')
        s=s.replace('kap=B(F(19737,1600),e=13*u);hh=B(F(177,1000),e=u)','kap=B(F(33,2));hh=B(F(1,4))')
        s=s.replace('EXACT_RATIONAL_J5_Q8','EXACT_RATIONAL_C158_J9_Q12')
    save(name,s);provenance[-1]['adapted_sha256']=sha((OUT/name).read_bytes())
raw=(ROOT/'results/c158/families_004/family_16.5.json').read_bytes()
assert not (OUT/'INPUT.json').exists();(OUT/'INPUT.json').write_bytes(raw)
save('SOURCE_PROVENANCE.json',json.dumps(dict(additional_bindings_verified=checked,adaptations=provenance,input_sha256=sha(raw)),indent=2)+'\n')
print(json.dumps(dict(status='prepared',input_sha256=sha(raw),verified_additional_bindings=len(checked))))
