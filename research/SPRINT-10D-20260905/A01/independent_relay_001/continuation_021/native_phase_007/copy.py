from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
root=p.parent
core=(root/'phase_006/core.py').read_bytes()
(p/'core.py').write_bytes(core)
old=(root/'phase_004/alln.py').read_text(encoding='utf-8')
prefix=old.split('disc=bb*bb-4*beta')[0]
prefix=prefix.replace('p=Path(chr(92)*2+\'?\'+chr(92)+str(Path(__file__).resolve().parent))',"p=Path(__file__).resolve().parent\nif not str(p).startswith('\\\\\\\\?\\\\'):p=Path('\\\\\\\\?\\\\'+str(p))")
prefix+='''
Aa=C(a)*aa;Ab=C(b)*bb;gap=Ab-Aa
assert absR(gap).lo>1
assert absR(beta).lo>1
out={'scope':'Only canonical signed velocity/second-quadratic coefficients needed for the actual affine-six-control crossing test. No all-N LOG loop.', 'tail_X':str(X),'tail_Hb_cap':str(Et),'tail_J_each_cap':str(EJ),'tail_velocity_each_component':str(Ev),'J':[z.ser() for z in J],'beta':beta.ser(),'values':{k:v.ser() for k,v in vals.items()},'Aa':Aa.ser(),'Ab':Ab.ser(),'gap':gap.ser(),'gap_modulus':absR(gap).ser(),'all_assertions_passed':True}
(p/'cross.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))
'''
(p/'cross.py').write_bytes(prefix.encode('utf-8'))
(p/'copy.json').write_bytes(json.dumps({'core_source':'phase_006/core.py','core_sha256':hashlib.sha256(core).hexdigest(),'cross_source':'phase_004/alln.py prefix through the four velocity values; deleted all later LOG-cutoff arithmetic; added two modulus assertions and byte writer'},indent=2).encode())
