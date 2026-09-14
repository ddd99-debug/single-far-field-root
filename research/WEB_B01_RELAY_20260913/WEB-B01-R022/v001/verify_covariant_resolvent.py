#!/usr/bin/env python3
"""R022 exact structural checks, not a PDE solver or independent audit.
Run: python verify_covariant_resolvent.py --out NEW_DIRECTORY
Outputs are immutable; an existing output file is an error.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sympy as sp


def matrix_text(m: sp.Matrix) -> list[list[str]]:
    return [[str(sp.simplify(m[i,j])) for j in range(m.cols)] for i in range(m.rows)]


def ry(c: sp.Expr, s: sp.Expr) -> sp.Matrix:
    return sp.Matrix([[c,0,s],[0,1,0],[-s,0,c]])


def is_zero(m: sp.Matrix) -> bool:
    return all(sp.simplify(x)==0 for x in m)


def check_inputs(base: Path) -> list[dict]:
    m=json.loads((base/'INPUT.json').read_text(encoding='utf-8'))
    out=[]
    for x in m['byte_dependencies']:
        b=(base/x['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if sha!=x['sha256'] or blob!=x['git_blob'] or len(b)!=x['bytes']:
            raise ValueError('Input identity mismatch: '+x['path'])
        out.append({**x,'verified':True,'executed':False})
    return out


def run(base: Path) -> dict:
    I=sp.eye(3)
    # These are exact linear coefficient models, not claimed to be full PDE geometries.
    B=sp.diag(sp.Rational(3,2),sp.Rational(4,3),sp.Rational(7,5))
    real_rotations=[(sp.Rational(3,5),sp.Rational(4,5)),
                    (sp.Rational(5,13),sp.Rational(12,13))]
    imaginary_rotations=[(sp.Rational(5,4),sp.I*sp.Rational(3,4)),
                         (sp.Rational(13,12),sp.I*sp.Rational(5,12))]
    records=[]
    for c,s in real_rotations:
        Rt=ry(c,s)
        assert is_zero(Rt.T*Rt-I)
        for C,S in imaginary_rotations:
            Rz=ry(C,S)
            assert is_zero(Rz.T*Rz-I)
            assert is_zero(Rz*Rt-Rt*Rz)
            for cutoff in (sp.Rational(1,3),sp.Rational(2,3)):
                full=(1-cutoff)*I+cutoff*B
                Xz=Rz.T*full*Rz
                Xzt=(Rz*Rt).T*full*(Rz*Rt)
                assert is_zero(Xzt-Rt.T*Xz*Rt)
                jac_z=sp.factor(Xz.det())
                jac_zt=sp.factor(Xzt.det())
                assert sp.simplify(jac_z-jac_zt)==0
                Az=jac_z*Xz.inv()*Xz.inv().T
                Azt=jac_zt*Xzt.inv()*Xzt.inv().T
                assert is_zero(Azt-Rt.T*Az*Rt)
                naive_z=(1-cutoff)*B+cutoff*(Rz.T*B*Rz)
                naive_zt=(1-cutoff)*B+cutoff*((Rz*Rt).T*B*(Rz*Rt))
                defect=naive_zt-Rt.T*naive_z*Rt
                predicted=(1-cutoff)*(B-Rt.T*B*Rt)
                assert is_zero(defect-predicted) and not is_zero(defect)
                records.append({'real_cos':str(c),'real_sin':str(s),
                                'imaginary_cos':str(C),'imaginary_sin':str(S),
                                'cutoff':str(cutoff),'jacobian':str(jac_z),
                                'covariant_map_difference':matrix_text(Xzt-Rt.T*Xz*Rt),
                                'covariant_density_tensor_difference':matrix_text(Azt-Rt.T*Az*Rt),
                                'noncovariant_cutoff_defect':matrix_text(defect),
                                'full_PDE_geometry':False})

    z=sp.symbols('z')
    P=sp.diag(1,0,0)
    model=I+z*z*P
    assert sp.factor(model.det())==z*z+1
    assert model.subs(z,sp.I).rank()==2
    assert model.subs(z,-sp.I).rank()==2
    countertest={'family':'I+zeta^2*rank_one_projection',
                 'determinant':str(sp.factor(model.det())),
                 'real_axis': '1+t^2 > 0 for every real t (analytic proof)',
                 'singular_parameters':['I','-I'],
                 'role':'Analytic Fredholm plus real invertibility alone is insufficient; not a physical counterexample.'}

    # A is diagonal and W is deliberately noncommuting.
    A=sp.diag(sp.Rational(1,2),sp.Rational(3,2),sp.Rational(7,2))
    W=sp.Matrix([[1,2,-1],[3,-2,4],[1,5,2]])
    assert not is_zero(A*W-W*A)
    def ep(j:int)->sp.Matrix:
        # Real time t=2*j*log(2): all entries are exact integer powers of two.
        return sp.diag(*[sp.Integer(2)**(2*j*a) for a in A.diagonal()])
    kernel=[]
    for ns,nv in ((2,0),(3,1),(5,2),(7,4)):
        d=ns-nv
        lhs=ep(-ns)*(ep(d)-ep(-d))/2*A.inv()*W*ep(nv)
        K=(I-ep(-2*d))/2*A.inv()
        rhs=K*ep(-nv)*W*ep(nv)
        assert is_zero(lhs-rhs)
        wrong=K*W
        kernel.append({'s_units':ns,'v_units':nv,'time_unit':'2*log(2)',
                       'exact_Duhamel_difference':matrix_text(lhs-rhs),
                       'incorrect_commutation_changes_operator':not is_zero(rhs-wrong)})

    integrals=[]
    for m in (0,1):
        for j in (0,1,2):
            for n in (0,1,7,31):
                lam=sp.Rational(2*n+1,2)
                power=4-2*j
                actual=sp.factorial(power)/(2*lam)**(power+1)*lam**(2*m+4-2*j)
                predicted=sp.factorial(power)*lam**(2*m-1)/sp.Integer(2)**(5-2*j)
                assert sp.simplify(actual-predicted)==0
                integrals.append({'m':m,'j':j,'n':n,'lambda':str(lam),
                                  'full_gamma_integral':str(actual),'difference':'0'})

    paired=[]
    for q in (sp.Rational(1,4),sp.Rational(4,9)):
        # e^{-L}=q, e^{-a}=r; no Hankel values or physical branch are evaluated.
        for r in (sp.Rational(1,2),sp.Rational(2,3)):
            for n in (0,1,8):
                lam=sp.Rational(2*n+1,2)
                assert sp.simplify(q**lam-r**(-lam)*(q*r)**lam)==0
                normalized=sp.simplify(q**(-n)*q**lam)
                assert sp.simplify(normalized-sp.sqrt(q))==0
                paired.append({'Q':str(q),'exp_minus_retreat':str(r),'n':n,
                               'paired_exponent_difference':'0',
                               'normalized_factor':str(normalized),
                               'no_actual_domain_or_source_point_asserted':True})
    return {'research_id':'WEB-B01-R022/v001',
            'scope':'Exact finite identities only. General covariance, Fredholm, endpoint reflection and actual PDE conclusions are proved in RESULT.md.',
            'covariance_tests':records,'noncovariant_Fredholm_countertest':countertest,
            'noncommuting_Volterra_tests':kernel,'jet_integral_tests':integrals,
            'paired_width_tests':paired,'frozen_input_checks':check_inputs(base),
            'reference_exterior_inverse_computed':False,
            'geometric_ellipticity_verified_on_unknown_limit':False,
            'complex_resolvent_norm_numeric':None,'new_physical_double_zero_point':None,
            'old_solvers':'NOT_RUN','PDE_discretization':'NOT_RUN',
            'independent_audit':'NOT_RUN','local_rh_action':'NONE'}


def main()->None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    target=args.out/'covariant_resolvent_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    b=(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode('utf-8')
    args.out.mkdir(parents=True,exist_ok=True)
    target.write_bytes(b)
    print('R022 exact covariance / Volterra / paired-width checks: PASS')
    print('Covariance models: '+str(len(data['covariance_tests'])))
    print('Noncommuting Volterra identities: '+str(len(data['noncommuting_Volterra_tests'])))
    print('Complete monomial-exponential integral identities: '+str(len(data['jet_integral_tests'])))
    print('Matched exponent identities: '+str(len(data['paired_width_tests'])))
    print('PDE norm / new zero point / independent audit / RH: NOT_COMPUTED / NONE / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(b).hexdigest())

if __name__=='__main__': main()
