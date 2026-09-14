#!/usr/bin/env python3
"""Exact nonconvex-collar sign checks for R026, not a PDE/IFT validator.
Run: python verify_jordan_zero_bridge.py --out NEW_DIRECTORY
Only Python's standard library is needed. Existing raw files are not overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

# Finite Laurent polynomials with Gaussian-rational coefficients.
C = tuple[Q, Q]
P = dict[int, C]
def ca(a: C, b: C) -> C: return a[0]+b[0], a[1]+b[1]
def cm(a: C, b: C) -> C: return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def clean(p: P) -> P: return {n:a for n,a in p.items() if a != (0,0)}
def add(a: P, b: P) -> P:
    p=dict(a)
    for n,c in b.items(): p[n]=ca(p.get(n,(Q(0),Q(0))),c)
    return clean(p)
def scale(p: P, c: C) -> P: return clean({n:cm(a,c) for n,a in p.items()})
def mul(a: P, b: P) -> P:
    p: P={}
    for n,c in a.items():
        for m,d in b.items(): p[n+m]=ca(p.get(n+m,(Q(0),Q(0))),cm(c,d))
    return clean(p)
def star(p: P) -> P: return {-n:(a,-b) for n,(a,b) in p.items()}
def d_alpha(p: P) -> P: return clean({n:cm(c,(Q(0),Q(n))) for n,c in p.items()})
def d_level(p: P) -> P: return clean({n:cm(c,(Q(n),Q(0))) for n,c in p.items()})
def pack(p: P) -> dict:
    return {str(n):[str(a),str(b)] for n,(a,b) in sorted(p.items())}

def run(base: Path) -> dict:
    frozen=[]
    for r in json.loads((base/'INPUT.json').read_text())['source_files']:
        b=(base/r['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if len(b)!=r['bytes'] or sha!=r['sha256'] or git!=r['git_blob']:
            raise ValueError('Source identity mismatch: '+r['path'])
        frozen.append({**r,'verified':True,'executed':False})
    mu={1:(Q(3),Q(0)),-2:(Q(1),Q(0))}
    tangent=d_alpha(mu); normal=d_level(mu)
    assert normal==scale(tangent,(Q(0),Q(-1)))
    speed=mul(star(tangent),tangent)
    assert speed=={0:(Q(13),Q(0)),3:(Q(-6),Q(0)),-3:(Q(-6),Q(0))}
    product=mul(star(tangent),d_alpha(tangent))
    curvature=scale(add(product,scale(star(product),(Q(-1),Q(0)))),(Q(0),Q(-1,2)))
    assert curvature=={0:(Q(1),Q(0)),3:(Q(3),Q(0)),-3:(Q(3),Q(0))}
    flux=mul(star(mu),tangent).get(0)
    assert flux==(Q(0),Q(7))
    # With cos(3 alpha)=1 or -1, the curvature changes sign exactly.
    assert Q(1)+6==7 and Q(1)-6==-5
    # Entire algebra, not a finite-angle certification: chord factor has bound 3-2.
    chord_lower=Q(3)-Q(2)
    assert chord_lower==1
    return {'research_id':'WEB-B01-R026/v001_jordan_zero_bridge',
      'scope':'Exact Laurent identities for the nonconvex tubular sign used in RESULT section 3. No actual zero geometry is claimed.',
      'frozen_sources':frozen,
      'test_curve':pack(mu),'tangent':pack(tangent),'outward_level_vector':pack(normal),
      'identity_level_equals_minus_i_tangent':True,
      'squared_speed':pack(speed),'speed_squared_lower_bound':'1',
      'signed_curvature_numerator':pack(curvature),'curvature_at_cos_plus_one':'7',
      'curvature_at_cos_minus_one':'-5','area_divided_by_pi':'7',
      'global_chord_lower_factor':str(chord_lower),
      'all_angle_proof':'RESULT section 8 uses the exact Fourier identity and triangle inequality, not sampling.',
      'new_physical_double_zero_point':None,'PDE_Newton_executed':False,
      'inverse_norm_numeric':None,'general_Jordan_bridge_proof_checked_by_script':False,
      'old_scripts_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args(); target=a.out/'jordan_zero_bridge_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    b=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    a.out.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    print('R026 exact nonconvex-collar sign/area/chord identities: PASS')
    print('Four frozen full proofs: bytes verified; predecessor scripts NOT_RUN')
    print('No PDE Newton, no numerical inverse bound, no new physical zero, no independent audit')
    print('raw_sha256 = '+hashlib.sha256(b).hexdigest())
if __name__=='__main__': main()
