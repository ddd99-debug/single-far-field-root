from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md', '''# Phase011 selected physical test

Original goal remains UNRESOLVED; same problem, k,d and coefficient-one plane. RH_MODE=RETHLAS_ONLY; mathematical role configured gpt-6-astra/ultra; backend UNVERIFIED. No new support role.

Proposed route (unproved): if the canonical affine family's actual incidence is entire at nonzero t, continue its actual inner outgoing response by complex azimuthal rotations to the certified nonreal-angle crossing. This would turn that crossing into an actual obstruction to this coupled family, rather than an inaccessible local nodal test. The exponential-gap repair remains a separate candidate.

The first executable test is exact: does the complex-rotated actual inner boundary remain noncharacteristic throughout the azimuthal disk needed to reach either affine crossing? Its velocity has precisely azimuthal orders +/-1, so this direction could improve the old all-rotation logarithmic domain. Neither growing-radius estimates nor the old crossing calculation answers this anisotropic PDE condition.

At mu=0 put A=-G''(0)/kappa_a, B=-G^(3)(0)/kappa_a, w=t exp(i phi). The actual inner radius is a+A w+conjugate(A)t^2/w. Its normal is characteristic precisely when
 J_t(w)=a^2+2a(Aw+conjugate(A)t^2/w)+(Bw+conjugate(B)t^2/w)^2+4|A|^2 t^2=0.
At t=0 the nonzero roots solve B^2 w^2+2a A w+a^2=0. I will compute these from the FULL canonical F/core enclosure, compare them to BOTH actual affine crossing limits, and test the resulting pullback inverse on localized high-frequency functions. No finite coefficient truncation is accepted without its existing uniform tail bound.

If this refutes the proposed Sobolev continuation, I will examine whether a characteristic transport or contour bypass gives an actual-field repair. A geometric characteristic point alone is not an outgoing singularity or failure of entire incidence. The complete first field and all original plane moments remain required.
''')
put('RESUME.md', '''# Phase011 live resume
Status: active research; original goal UNRESOLVED. Phase010 full packet and phase007 actual source-domain/crossing proofs have been read; phase004 F and phase007 core source obtained. No earlier PASS is a premise. NEXT_ACTION.md states the selected new anisotropic actual-inner-wall test. No candidate is yet accepted and no verifier is active. Write only phase011 and append-only native memory. The one permitted support role was already used in phase002; do not spawn another.
''')
for n in ['core.py','angle.py']:
    (p/n).write_bytes((p.parent/'phase_007'/n).read_bytes())
files=['NEXT_ACTION.md','RESUME.md','core.py','angle.py']
put('start.json',json.dumps({n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in files},indent=2))
print(json.dumps({'created':files}))
