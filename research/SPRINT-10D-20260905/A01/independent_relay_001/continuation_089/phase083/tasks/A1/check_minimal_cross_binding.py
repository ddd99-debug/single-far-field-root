"""Exact agreement of A1 compact physical inputs with A2 retained endpoint data."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
p=Path(__file__).resolve().parent;a2=p.parent/'A2'
paths=[p/'MINIMAL_WIDTH4_INPUT.json',a2/'RETAINED_FROZEN_ENDPOINTS.json',p/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json',p/'REF512_LARGER_DIRECTIONAL_NORMS.json']
fixture,retained,mn,rn=[json.loads(x.read_text(encoding='utf-8')) for x in paths]
checks=[]
for case,key in [(0,'current'),(1,'new')]:
    for side in ['plus','minus']:
        d=fixture['sides'][side];a=retained[case]
        assert [F(x) for x in d[key+'_control']]==[F(str(x)) for x in a[side+'_control']]
        assert [[F(x) for x in z] for z in d[key+'_coeffs']]==[[F(str(x)) for x in z] for z in a[side]['coeffs']]
        checks.append({'case':case,'side':side,'control_and_all_primal_coefficients_exactly_equal':True})
overlap={}
for key,m in mn.items():
    if isinstance(m,dict) and 'denominator_power_two' in m:
        r=rn[key]
        ml,mh=[F(int(m[k]),2**m['denominator_power_two']) for k in ['lo_num','hi_num']]
        rl,rh=[F(int(r[k]),2**r['denominator_power_two']) for k in ['lo_num','hi_num']]
        overlap[key]=max(ml,rl)<=min(mh,rh)
        assert overlap[key]
record={'scope':'Exact agreement of compact A1 primal inputs with compact A2 retained wall inputs. Author repeated norm enclosures overlap after exact selected-W collapse; this is not a nonauthor audit.','endpoint_checks':checks,'norm_interval_overlap_checks':overlap,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(p/'MINIMAL_CROSS_BINDING.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record,indent=2))
