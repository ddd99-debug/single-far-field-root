"""Parse raw JSON numerals directly as Fractions; verify no float-roundtrip premise."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
p=Path(__file__).resolve().parent;a2=p.parent/'A2'
paths=[a2/'REFINED_ESCAPE_BEFORE.json',a2/'REFINED_LARGER_RESPONSE.json',p/'MINIMAL_WIDTH4_INPUT.json']
old,new,fixture=[json.loads(x.read_text(encoding='utf-8'),parse_float=F) for x in paths]
checks=0
for side in ['plus','minus']:
    d=fixture['sides'][side]
    for obj,tag in [(old,'current'),(new,'new')]:
        assert [F(x) for x in d[tag+'_control']]==[F(x) for x in obj[side]['control']];checks+=9
        assert [[F(x) for x in z] for z in d[tag+'_coeffs']]==[[F(x) for x in z] for z in obj[side]['coeffs']];checks+=2*len(d[tag+'_coeffs'])
    eta=[F(v)-F(u) for u,v in zip(old[side]['control'],new[side]['control'])]
    assert eta==[F(x) for x in d['eta']];checks+=9
    cols=old[side]['derivative_coeffs']
    for n,z in enumerate(d['selected_derivative_coeffs']):
        for c in range(2):
            assert F(z[c])==sum((eta[j]*F(cols[j][n][c]) for j in range(9)),F());checks+=1
record={'scope':'Exact direct lexical parsing of all carrying raw coefficients/controls and selected-W combination; no binary float-roundtrip assumption.','parse_float':'fractions.Fraction','rational_scalar_equalities_checked':checks,'all_equalities_hold':True,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(p/'LEXICAL_INPUT_BINDING.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record,indent=2))
