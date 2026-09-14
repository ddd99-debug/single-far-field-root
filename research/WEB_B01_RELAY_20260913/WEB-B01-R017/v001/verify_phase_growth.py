#!/usr/bin/env python3
"""Exact R017 identities, not a PDE solve or an independent theorem audit.

Run: python verify_phase_growth.py --out NEW_DIR [--check-local-inputs]
Existing raw output is never overwritten. Python standard library only.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from typing import Sequence

Poly = list[F]
Gaussian = tuple[F, F]


def padd(a: Sequence[F], b: Sequence[F]) -> Poly:
    n = max(len(a), len(b))
    c = [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(n)]
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return c


def pscale(a: Sequence[F], s: F) -> Poly:
    return [s*x for x in a]


def pmul(a: Sequence[F], b: Sequence[F]) -> Poly:
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return c


def peval(a: Sequence[F], x: F) -> F:
    r = F(0)
    for v in reversed(a):
        r = r*x+v
    return r


def gmul(a: Gaussian, b: Gaussian) -> Gaussian:
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def ginv(a: Gaussian) -> Gaussian:
    r = a[0]**2+a[1]**2
    if r == 0:
        raise ZeroDivisionError('zero Gaussian rational')
    return a[0]/r, -a[1]/r


def pack(a: Gaussian) -> dict[str, str]:
    return {'real': str(a[0]), 'imag': str(a[1])}


def orbit_sum(h: F, x: F) -> F:
    # L=1. Beyond this exact finite range every positive-part term vanishes.
    nmax = int(h//2)+3
    return sum((max(F(0), h-abs(x+2*n)) for n in range(-nmax, nmax+1)), F(0))


def floor_bound(h: F) -> F:
    r = int((h+1)//2)
    return 2*r*h-2*r*r


def run(root: Path, check_inputs: bool) -> dict:
    identities = []
    a_values = [(F(1,3),F(1,4)),(F(-1,4),F(1,3)),(F(1,2),F(-1,4))]
    denominators = []
    weights = []
    for u, v in a_values:
        norm2=u*u+v*v
        assert v != 0 and norm2 < 1
        d1=[norm2,-2*u,F(1)]
        d2=[F(1),-2*u,norm2]
        actual=padd(d2,pscale(d1,F(-1)))
        expected=[1-norm2,F(0),norm2-1]
        assert actual == expected
        den=pmul(d1,d2)
        denominators.append(den); weights.append(v*(1-norm2))
        samples=[]
        for x in (F(-3,4),F(0),F(2,3)):
            direct=v/peval(d1,x)-v/peval(d2,x)
            full=v*(1-norm2)*(1-x*x)/peval(den,x)
            assert direct == full and full*v > 0
            samples.append({'xi':str(x),'exact_phase_derivative':str(full)})
        identities.append({'zero':pack((u,v)),'denominator_polynomial':[str(c) for c in den],
                           'difference_D2_D1':[str(c) for c in actual],
                           'real_samples':samples})

    numerator_degree=[]
    for r in (1,2,3):
        p=[F(0)]
        for j in range(r):
            t=[F(1)]
            for k in range(r):
                if j != k:
                    t=pmul(t,denominators[k])
            p=padd(p,pscale(t,weights[j]))
        assert p != [F(0)] and len(p)-1 <= 4*(r-1)
        numerator_degree.append({'distinct_phase_zeros':r,'degree':len(p)-1,
                                 'degree_upper_bound':4*(r-1),
                                 'full_numerator':[str(c) for c in p]})

    growth=[]
    for x in (F(1,7),F(1,2),F(6,7)):
        for h in (F(0),F(1,4),F(1),F(3,2),F(2),F(7,3),F(3),F(4)):
            s=orbit_sum(h,x); b=floor_bound(h)
            explicit=2*sum((max(F(0),h-(2*j+1)) for j in range(int(h//2)+2)), F(0))
            assert s >= b == explicit
            increment=orbit_sum(h+2,x)-s
            assert increment == 2*(h+1)
            growth.append({'x_over_L':str(x),'h_over_L':str(h),'S_over_L':str(s),
                           'B_over_L':str(b),'increment_over_L':str(increment)})
        for n in range(1,9):
            assert orbit_sum(F(2*n),x)==2*n*n

    # These rational points test the Joukowski/lattice identities only.
    # No normal, incident wave, or PDE field is claimed to realize them.
    q=F(1,3); r0=F(3,2); phase=(F(3,5),F(4,5))
    assert phase[0]**2+phase[1]**2 == 1
    counting=[]
    for width in range(1,13):
        kmax=width+2
        indices=[]; values=[]
        lo=q**width; hi=q**(-width)
        for n in range(-kmax,kmax+1):
            r=r0*q**(-2*n)
            if lo < r < hi:
                indices.append(n)
                t=(r*phase[0],r*phase[1]); ti=ginv(t)
                c=((t[0]+ti[0])/2,(t[1]+ti[1])/2)
                assert c[1] != 0
                assert (c[1] > 0) == (n >= 0)
                values.append(c)
        assert len(indices)==width and len(set(values))==width
        expected=list(range(-(width//2),width//2)) if width%2==0 else list(range(-(width//2),width//2+1))
        assert indices==expected
        counting.append({'ellipse_width_multiple_n':width,'orbit_indices':indices,
                         'positive_phase_zero_count':len(indices),
                         'first_mu':pack(values[0]),'last_mu':pack(values[-1])})

    # Exact exponents for the single-factor angular Jensen formula.
    jensen=[]
    for h in (F(0),F(1,4),F(1),F(3,2),F(4)):
        for a in (F(0),F(1,3),F(2)):
            actual=max(h,a)+max(h,-a)-h-a
            expected=max(F(0),h-a)
            assert actual==expected
            jensen.append({'h':str(h),'elliptic_distance_a':str(a),
                           'full_factor_log_mean_difference':str(actual)})

    input_checks=[]
    if check_inputs:
        manifest=json.loads((Path(__file__).parent/'INPUT.json').read_text(encoding='utf-8'))
        for item in manifest['local_dependencies']:
            data=(root/item['path']).read_bytes()
            sha=hashlib.sha256(data).hexdigest()
            if sha != item['sha256'] or len(data)!=item['bytes']:
                raise ValueError('Input mismatch: '+item['path'])
            input_checks.append({**item,'verified':True,'executed':False})
    return {'research_id':'WEB-B01-R017/v001',
            'scope':'New exact structural formula checks; not a numerical certification of a physical symbol',
            'blaschke_derivative_identities':identities,'phase_numerator_degree':numerator_degree,
            'growth_and_two_contour_checks':growth,'integer_width_counts':counting,
            'single_factor_Jensen_exponents':jensen,'input_hash_checks':input_checks,
            'all_orders_or_all_widths_proof':'RESULT.md sections 2-5, not inferred from finite checks',
            'lattice_points_are_actual_PDE_data':False,
            'complete_actual_contour_norm_bounds_obtained':False,
            'new_actual_physical_zero_point':None,
            'universal_z_nonzero_implies_D_nonidentical':'NOT_PROVED',
            'old_solvers':'NOT_RUN','PDE_discretization':'NOT_RUN',
            'independent_audit':'NOT_RUN','local_rh_action':'NONE'}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--check-local-inputs',action='store_true')
    args=parser.parse_args()
    dest=args.out/'phase_growth_checks.json'
    if dest.exists():
        raise FileExistsError(str(dest))
    result=run(Path(__file__).resolve().parents[2],args.check_local_inputs)
    data=(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode('utf-8')
    args.out.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(data)
    print('R017 exact structural identities: PASS')
    print('Blaschke identities: 3; growth/increment cases: 24; integer-width counts: 12')
    print('Actual PDE contour certificate or new physical zero: NOT_CONSTRUCTED')
    print('Old solvers / independent audit / local RH: NOT_RUN / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())


if __name__=='__main__':
    main()
