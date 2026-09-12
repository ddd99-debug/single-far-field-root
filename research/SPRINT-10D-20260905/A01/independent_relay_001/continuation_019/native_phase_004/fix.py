from pathlib import Path
import json,hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
s=(p/'A.md').read_text(encoding='utf-8')
old='In particular the degree-one plane derivative is included, though j_1(a)=j_1(b)=0. Discarding this term would change beta. Equations (22)–(25) are the beta calculation in alln.py.'
new='''In particular the degree-one regular plane derivative is included, though j_1(a)=j_1(b)=0. Its contribution to each J_R is 2i R² kappa_R f_(R,1), but it CANCELS EXACTLY in J_b-J_a. Indeed f_(b,1)=t_1 f_(a,1) because the incident j_1 trace is zero at both radii, and R² kappa_R h_1(R)=-i gives b² kappa_b t_1=a² kappa_a. Thus omission of this particular regular derivative from the difference would not change beta. The full derivative formula is retained unchanged in the executable. Equations (22)–(25) are its complete signed calculation.'''
assert old in s;s=s.replace(old,new)
s=s.replace('This is an obstruction for the actual phase003 finite-cutoff logarithmic representation,','Revision after resp2: A.md is retained unchanged as the rejected version. The degree-one sensitivity sentence is corrected below and complete C.md supplies the formal-compatibility dependency. No computation changed.\n\nThis is an obstruction for the actual phase003 finite-cutoff logarithmic representation,',1)
s=s.replace('and alln.py/alln.json (the new signed invariant with BOTH infinite tails).','alln.py/alln.json (the new signed invariant with BOTH infinite tails), and C.md (the complete formal recursion and simultaneous cutoff realization).',1)
s=s.replace('even though their actual common trial residual is entire angular and their formal boundary jet vanishes at every order.','even though their particular actual common trial residual is entire angular and their formal boundary jet vanishes at every order, as proved in supplied C.md. This contextual compatibility applies to that recursive choice, not to arbitrary higher quadratics.',1)
(p/'A2.md').write_text(s,encoding='utf-8')
(p/'repair2.json').write_text(json.dumps({'rejected_request':'req2.json','rejected_response':'resp2.json','preserved_proof':'A.md','revision':'A2.md','false_line_repair':'exact l=1 regular-plane derivative cancellation supplied; executable unchanged','missing_evidence_repair':'complete formal interpolation, moving-shell recursion and simultaneous cutoff proof supplied as C.md','computation_changed':False},indent=2),encoding='utf-8')
print('A2.md and repair2.json written; A.md remains unchanged')
