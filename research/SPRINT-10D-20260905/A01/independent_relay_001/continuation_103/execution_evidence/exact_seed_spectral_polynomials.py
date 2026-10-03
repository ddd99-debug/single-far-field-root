"""Small exact symbolic check; no scattering, scan or old certificate replay."""
from pathlib import Path
import json
import sympy as s

r, a, b, T, S = s.symbols('r a b T S')
C = [s.Integer(1), s.Integer(1)]
D = [s.Integer(0), -r]
for ell in range(1, 6):
    C.append(s.expand((2*ell+1)*C[ell]-r*r*C[ell-1]))
    D.append(s.expand((2*ell+1)*D[ell]-r*r*D[ell-1]))

rows = []
for ell in range(1, 7):
    numerator = s.expand(C[ell].subs(r,b)*D[ell].subs(r,a)
                         - D[ell].subs(r,b)*C[ell].subs(r,a))
    quotient = s.cancel(numerator/(b-a))
    assert s.Poly(quotient,a,b).is_symmetric
    symmetric, rem, mapping = s.symmetrize(quotient,[a,b], formal=True)
    assert rem == 0
    e1, e2 = [item[0] for item in mapping]
    # All powers of a+b are even in this symmetric quotient.
    polynomial = s.Poly(symmetric,e1,e2)
    assert all(exponents[0]%2 == 0 for exponents,_ in polynomial.terms())
    in_TS = s.expand(sum(coefficient*(S+4*T)**(exponents[0]//2)
                         *T**exponents[1]
                         for exponents,coefficient in polynomial.terms()))
    seed = s.factor(in_TS.subs(S,(2*T*T+15*T+75)/5))
    # Exact sign enclosure on T in [49/10,5], using Bernstein coefficients.
    x=s.symbols('x')
    shifted=s.Poly(s.expand(seed.subs(T,s.Rational(49,10)+x/s.Integer(10))),x)
    degree=max(0,shifted.degree()) if seed != 0 else 0
    power=[shifted.nth(j) for j in range(degree+1)] if seed != 0 else [s.Integer(0)]
    bernstein=[s.factor(sum(power[j]*s.binomial(k,j)/s.binomial(degree,j)
                            for j in range(k+1))) for k in range(degree+1)]
    sign='ZERO' if seed == 0 else ('POSITIVE' if min(bernstein)>0
                                  else ('NEGATIVE' if max(bernstein)<0 else 'UNDETERMINED'))
    rows.append({'ell':ell,'radial_quotient_T_S':str(in_TS),
                 'exact_seed_relation':str(seed),'bernstein_coefficients':[str(v) for v in bernstein],
                 'sign_on_T_interval_49_10_to_5':sign})

result={'grade':'AUTHOR_EXACT_SYMBOLIC_CHECK_ONLY',
        'parameter_interval_is_not_a_scan':True,
        'seed_relation':'S=(b-a)^2=4*pi^2=(2*T^2+15*T+75)/5',
        'numerator_convention':'a^(ell+1)*b^(ell+1)*phi_ell(b)',
        'seed_interval_requires_separate_pi_or_old_radius_bounds':True,
        'rows':rows,'new_float_scattering':0,'old_certificate_replays':0,
        'no_spectral_or_physical_verdict_from_script_alone':True}
print(json.dumps(result,ensure_ascii=False,indent=2))
