#!/usr/bin/env python3
"""Exact positive-frequency spherical countertest for R012.

The arithmetic is symbolic over rational Laurent polynomials, not a numerical
PDE calculation. It does not certify the existential constants in RESULT.md.
Old proof inputs may be hashed but are never imported or executed.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

Poly = dict[int, F]
Trig = tuple[Poly, Poly]  # sin(r) and cos(r) coefficients


def clean(p: Poly) -> Poly:
    return {n: c for n, c in p.items() if c}


def add(p: Poly, q: Poly) -> Poly:
    out = dict(p)
    for n, c in q.items():
        out[n] = out.get(n, F(0)) + c
    return clean(out)


def scale(p: Poly, c: F) -> Poly:
    return clean({n: v*c for n, v in p.items()})


def mul(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for n, a in p.items():
        for m, b in q.items():
            out[n+m] = out.get(n+m, F(0)) + a*b
    return clean(out)


def deriv(p: Poly) -> Poly:
    return clean({n-1: n*c for n, c in p.items() if n})


def tadd(f: Trig, g: Trig) -> Trig:
    return add(f[0], g[0]), add(f[1], g[1])


def tmul(f: Trig, p: Poly) -> Trig:
    return mul(f[0], p), mul(f[1], p)


def td(f: Trig) -> Trig:
    s, c = f
    return add(deriv(s), scale(c, F(-1))), add(s, deriv(c))


def ode(f: Trig, ell: int) -> Trig:
    # f'' + 2 f'/r + (1-l(l+1)/r^2) f, identically for r>0.
    return tadd(tadd(td(td(f)), tmul(td(f), {-1: F(2)})),
                tmul(f, {0: F(1), -2: F(-ell*(ell+1))}))


def at_pi_multiple(f: Trig, t: F, sine: F, cosine: F) -> Poly:
    # Result is a Laurent polynomial in pi, not a floating-point value.
    s, c = f
    return add({n: v*t**n*sine for n, v in s.items()},
               {n: v*t**n*cosine for n, v in c.items()})


def serial(p: Poly) -> dict[str, str]:
    return {str(n): str(c) for n, c in sorted(p.items())}


def frozen_checks(here: Path, inp: dict) -> list[dict]:
    root = here.parents[1]
    rows = []
    for e in inp['files']:
        data = (root/e['path']).read_bytes()
        dg = hashlib.sha256(data).hexdigest()
        if dg != e['sha256'] or len(data) != e['bytes']:
            raise ValueError('Frozen input mismatch: '+e['path'])
        rows.append({'path': e['path'], 'sha256': dg, 'bytes': len(data),
                     'executed': False})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--check-local-inputs', action='store_true')
    args = ap.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit('Refusing a nonempty output directory')
    args.out.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    inp = json.loads((here/'INPUT.json').read_text(encoding='utf-8'))
    j0: Trig = ({-1:F(1)}, {})
    y0: Trig = ({}, {-1:F(-1)})
    j1: Trig = ({-2:F(1)}, {-1:F(-1)})
    y1: Trig = ({-1:F(-1)}, {-2:F(-1)})
    basis = [(0,j0,y0),(1,j1,y1)]
    ode_rows, values, outgoing = [], [], []
    for ell, j, y in basis:
        for name, f in [('j',j),('y',y)]:
            res = ode(f, ell)
            assert res == ({},{})
            ode_rows.append({'ell':ell, 'function':name,
                             'sin_residual':serial(res[0]),'cos_residual':serial(res[1])})
        ja = at_pi_multiple(j,F(1,2),F(1),F(0))
        ya = at_pi_multiple(y,F(1,2),F(1),F(0))
        jb = at_pi_multiple(j,F(3,2),F(-1),F(0))
        yb = at_pi_multiple(y,F(3,2),F(-1),F(0))
        phi = add(mul(jb,ya),scale(mul(yb,ja),F(-1)))
        phid = add(mul(at_pi_multiple(td(j),F(3,2),F(-1),F(0)),ya),
                   scale(mul(at_pi_multiple(td(y),F(3,2),F(-1),F(0)),ja),F(-1)))
        values.append({'ell':ell,'j_at_a':serial(ja),'y_at_a':serial(ya),
                       'j_at_b':serial(jb),'y_at_b':serial(yb),
                       'phi_at_b':serial(phi),'dphi_at_b':serial(phid)})
        # H_l(r)=exp(i r)*(A(r)+i B(r)), exactly including all terms.
        A, B = ({}, {-1:F(-1)}) if ell==0 else ({-1:F(-1)},{-2:F(-1)})
        assert (scale(B,F(-1)), A) == j
        assert (A, B) == y
        outgoing.append({'ell':ell,'exp_ir_factor_real':serial(A),
                          'exp_ir_factor_imag':serial(B),'identity_exact':True})
        # -i H_l(a) j_l(r)+i j_l(a) H_l(r) has real coefficients ya,-ja.
        assert add(scale(ja,F(-1)),ja)=={}
        assert add(mul(ja,ya),scale(mul(ya,ja),F(-1)))=={}
    assert values[0]['phi_at_b']=={}
    assert values[0]['dphi_at_b']=={'-2':'4/3'}
    assert values[1]['phi_at_b']=={'-3':'-16/9'}
    assert values[0]['j_at_a']=={'-1':'2'}
    hashes = frozen_checks(here,inp) if args.check_local_inputs else []
    raw = {
        'research_id':'WEB-B01-R012/v001',
        'scope':'Exact spherical Helmholtz countertest, not the original l0/l3+plane branch',
        'variable_for_laurent_values':'pi',
        'dimensionless_inner_radius':'pi/2',
        'dimensionless_outer_radius':'3*pi/2',
        'radial_ODE_identities':ode_rows,
        'full_outgoing_Hankel_identities':outgoing,
        'exact_radial_values':values,
        'whole_inner_wall_zero_for_all_real_s':True,
        'real_outer_root_for_all_real_s':'r=3*pi/2 in |r-3*pi/2|<pi/2',
        'full_outer_imaginary_mismatch':'-16*s*mu/(9*pi^3)',
        'nearby_full_outer_wall_exists_iff':'s=0',
        'source_family_changed_for_countertest':True,
        'countertest_realized_on_original_branch':False,
        'main_theorem_is_numerically_certified':False,
        'uniform_isolation_eta_numeric':None,
        'holder_exponent_numeric':None,
        'uniform_fibre_count_numeric':None,
        'frozen_input_hash_checks':hashes,
        'old_solvers':'NOT_RUN','PDE_discretization':'NOT_RUN',
        'independent_audit':'NOT_RUN','local_rh_action':'NONE'
    }
    (args.out/'countertest.json').write_text(json.dumps(raw,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    print('Four complete radial ODE identities: exact zero')
    print('Two full outgoing Hankel representations: exact')
    print('phi0(b)=0; phi0\'(b)=4/(3*pi^2); phi1(b)=-16/(9*pi^3)')
    print('Actual inner sphere: zero for all s; full nearby outer zero iff s=0')
    print('Original source family: NOT the countertest family')
    print(f'Old input files hashed, never executed: {len(hashes)}')
    print('Isolation/Hölder constants: existential, not numerically certified')
    print('Independent audit: NOT_RUN; local RH action: NONE')

if __name__=='__main__':
    main()
