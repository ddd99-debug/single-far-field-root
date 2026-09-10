"""Exact finite instantiations of the proved analytic radial bounds.

No model/verifier calls. The uniform analytic estimate is a declared premise,
not something a finite interval table independently proves.
"""
from pathlib import Path
from fractions import Fraction
from math import factorial
import json, hashlib, sys
from certify_blocks import I,Z,Q

ROOT=Path.cwd();DEST=ROOT/'logs/relay001/continuation_016_complex_order'
source=Path(__file__)
cert_path=DEST/'block_02_certificate.json'
cert=json.loads(cert_path.read_text())
roots=[I(int(lo),int(hi),True) for lo,hi in cert['root_intervals']]
a,b=roots
def norm_sq_lower(z):
    def low(v):
        if v.lo<=0<=v.hi:return 0
        return min(v.lo*v.lo,v.hi*v.hi)
    return Fraction(low(z.r)+low(z.i),Q*Q)
def sn(nu,r,N):
    term=Z(1);total=term
    for k in range(1,N):
        term=term*Z(r*r)/(Z(4*k)*(nu-Z(k)));total=total+term
    return total
def enclosed_normalized(nu,r,N):
    # At all sampled Re nu >= 1024, all three actual normalized Y/H
    # functions are within 1e-100 of S_N by the analytic bound below.
    s=sn(nu,r,N);err=I(Fraction(1,10**100))
    return Z(s.r+I(-err.hi,err.hi,True),s.i+I(-err.hi,err.hi,True))

# Uniform conservative majorants: e<3, pi<4; t>=1023.
# B(t) decreases there, and B(1023)<Bcap by the formula in the proof.
Bcap=4*3**6*1023*Fraction(16*3**6,1023**2)**1023
assert Bcap<Fraction(1,2**6500)
tailcap=2*Fraction(32,1023)**128/Fraction(factorial(128))
assert tailcap<Fraction(1,2**511)
totalcap=tailcap+10*Bcap  # exp(16/t)<2
assert totalcap<Fraction(1,10**100)
assert Fraction(32,991)+totalcap<Fraction(1,16)
assert Fraction(9,25)*Fraction(17,15)**2<Fraction(1,2)

cases=[(1024,0),(Fraction(2049,2),0),(1024,1774),(1024,-1774),(1024,2048)]
tests=[]
for x,y in cases:
    nu=Z(I(x),I(y));na=enclosed_normalized(nu,a,128);nb=enclosed_normalized(nu,b,128)
    na2=enclosed_normalized(nu+Z(2),a,128);nb2=enclosed_normalized(nu+Z(2),b,128)
    # This single rectangle encloses Q, H1 and H2 shifted quotient ratios.
    ratio=Z((a/b)**2)*nb2*na/(na2*nb)
    diff=Z(1)-ratio
    assert ratio.norm1().hi<Q//2
    assert diff.r.lo>Q//2
    assert norm_sq_lower(na)>Fraction(9,10)**2
    assert norm_sq_lower(nb)>Fraction(9,10)**2
    rec={'nu':[str(x),str(y)],'N':128,'normalized_at_a':na.out(),'normalized_at_b':nb.out(),'shifted_ratio_rectangle':ratio.out(),'shifted_ratio_abs_upper_numerator':str(ratio.norm1().hi),'relative_shifted_difference_real_lower_numerator':str(diff.r.lo),'interpretation':'same inclusive rectangles apply to normalized actual Y, H1 and H2'}
    tests.append(rec)

residues=[]
for r in roots:
    N=32;u=r*r/I(4);term=total=I(1)
    for k in range(1,129):
        term=term*(-u)/I(k*(N+k));total=total+term
    nextmag=term.mag()*I(16)/I(129*(N+129))
    rem=I(2)*nextmag
    P=total+I(-rem.hi,rem.hi,True)
    residue=u**N*P/I(factorial(N-1)*factorial(N))
    assert P.lo>Q//2
    assert residue.lo>0
    residues.append({'order_integer':N,'r_interval':r.out(),'P_interval':P.out(),'residue_interval':residue.out(),'exact_meaning':'Res_{nu=N} S_nu(r) = (r²/4)^N P_N(r)/[(N-1)! N!] > 0; actual normalized Y is regular because cot(pi nu)E has this same residue.'})

report={'kind':'EXACT_INTEGER_INTERVAL_INSTANTIATION_AND_POSITIVE_RESIDUES','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'arithmetic_dependency_sha256':hashlib.sha256((source.parent/'certify_blocks.py').read_bytes()).hexdigest(),'root_certificate_sha256':hashlib.sha256(cert_path.read_bytes()).hexdigest(),'python':sys.version,'scale':str(Q),'uniform_rational_checks':{'Bcap_lt_2_to_minus_6500':True,'tailcap_lt_2_to_minus_511':True,'all_normalized_error_lt_1_over_16':True,'shifted_ratio_bound_lt_one_half':True},'tests':tests,'positive_actual_radius_residues':residues,'scope':'Finite enclosures use the independently written analytic theorem, whose proof covers the unsampled domain. No signed-sum lower bound, infinite QTAIL conclusion, or verifier verdict.'}
(DEST/'radial_interval_tests.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'kind':report['kind'],'source_sha256':report['source_sha256'],'uniform_rational_checks':report['uniform_rational_checks'],'complex_order_samples':len(tests),'positive_residues':len(residues)},indent=2))
