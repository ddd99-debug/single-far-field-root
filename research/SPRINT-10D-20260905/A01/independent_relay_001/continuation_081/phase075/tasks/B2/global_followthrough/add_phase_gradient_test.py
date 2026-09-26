from pathlib import Path
p=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/global_followthrough/PROOF.md')
s=p.read_text(encoding='utf-8')
old='Nonzero phase circulation creates no positive stress torque of this type.'
new='Nonzero phase circulation creates no positive stress torque of this type. A further repair uses the globally defined vector X=grad(theta)=m e_phi/rho instead of the multivalued scalar theta. This also fails to produce a positive integrand on the exact toroidal mode: in the orthonormal cylindrical frame, Hess(theta) has only H_rho,phi=H_phi,rho=-m/rho^2, while T_rho,phi=T_z,phi=0 because amplitude derivatives are real multiples of exp(im phi) and the angular derivative is an imaginary multiple. Consequently T:grad X=0, and X dot n=0 on the axisymmetric wall, although E_phase>0. This test does not assume a global scalar lift.'
assert old in s
p.write_text(s.replace(old,new),encoding='utf-8')
p=p.parent/'FAILED_ATTEMPTS.md'
s=p.read_text(encoding='utf-8')
s += '\n8. Executed phase-gradient multiplier repair: X=grad(theta) is globally defined on the torus even though theta is not. Its Hessian has only rho-phi cross entries, while the angular eigenfield stress has zero such entries, so the stress contraction and boundary work both vanish despite positive phase energy. Thus avoiding a scalar lift does not by itself create coercivity.\n'
p.write_text(s,encoding='utf-8')
