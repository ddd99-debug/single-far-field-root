#!/usr/bin/env python3
"""Exact rational regression of round16 formulas; not a PDE or independent audit."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import argparse,json

class C:
    def __init__(self,r=0,i=0):self.r,self.i=F(r),F(i)
    def __add__(a,b):
        if not isinstance(b,C):b=C(b)
        return C(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a):return C(-a.r,-a.i)
    def __sub__(a,b):return a+-b
    def __mul__(a,b):
        if not isinstance(b,C):b=C(b)
        return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,C):return C(a.r/b,a.i/b)
        d=b.r*b.r+b.i*b.i
        return a*b.conj()/d
    def conj(a):return C(a.r,-a.i)
    def __eq__(a,b):
        if not isinstance(b,C):b=C(b)
        return a.r==b.r and a.i==b.i

def toeplitz(symbol,vec):
    out={}
    for j,x in vec.items():
        for k,a in symbol.items():
            if j+k>=0:out[j+k]=out.get(j+k,F(0))+a*x
    return {k:x for k,x in out.items() if x}
def mul(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():out[i+j]=out.get(i+j,F(0))+x*y
    return {k:x for k,x in out.items() if x}
def shift(x,n):return {k+n:v for k,v in x.items() if k+n>=0}
def restrict(x,n):return {k:v for k,v in x.items() if k>=n}

def run():
    checks=[]
    def ok(name,statement):
        if not statement:raise AssertionError(name)
        checks.append(name)
    for n in range(1,33):
        u=F(3*n+2,7);v=F(1,10);c=C(u,v)
        b=C(F(2*n-7,5),F(n+3,11));f=C(F(n-4,13),F(2*n+1,17))
        bb=(b.conj()*b).r
        h=-(b.conj()*f).r/bb; t=(b.conj()*f).i/bb
        ok(f'inner_complete_real_split_{n}',-b*h+C(0,1)*b*t==f)
        ok(f'inner_constraint_equals_weighted_t_{n}',(b.conj()*f).i/v==bb*t/v)
        ar=F(2*n+1,19);ai=F(n-3,23);xx=F(7-n,29);yy=F(n+5,31)
        V=C(ar,ai)*(C(xx)+c*yy)
        r=b.i/v;s=b.r-u*b.i/v
        decomp=-r*ar*xx+s*ar*yy+b.r/v*ai*xx+(c*b.conj()).r/v*ai*yy
        ok(f'full_real_imag_outgoing_decomposition_{n}',(b.conj()*V).i/v==decomp)
        alpha=F(-2,7);H=F(n+4,13);beta=F(5,9);p=F(n-6,8);m=F(n+2,37)
        du=F(n-11,41);tau=F(2*n+1,43)
        bplus=C(F(n+3,4),F(n+1,5));d=(bplus.r-u*bplus.i/v)/alpha
        if d==0:raise AssertionError('unexpected zero test d')
        Pu=lambda Z:(Z.r-u*Z.i/v)/alpha
        hp=-(Pu(V)-du*m/alpha)/d
        direct=H/v*(V.i+bplus.i*hp)-beta*v*p*m*du+tau*hp
        reduced=H/(alpha*v*d)*(bplus.conj()*V).i+(H*bplus.i/(alpha*v*d)-beta*v*p)*m*du+tau*hp
        ok(f'full_outer_root_source_and_transport_{n}',direct==reduced)
        # homogeneous-source 2x2 symbol in (y,x) order
        hom=H/(alpha*v*d)*(bplus.conj()*V).i-tau/d*Pu(V)
        rr=bplus.i/v;ss=bplus.r-u*bplus.i/v
        principal=H/(alpha*d)*(-rr*ar*xx+ss*ar*yy)-tau/(alpha*d)*ar*xx
        imaginary=H/(alpha*v*d)*(bplus.r*ai*xx+(u*bplus.r+v*bplus.i)*ai*yy) +tau/(alpha*v*d)*(u*ai*xx+(u*u+v*v)*ai*yy)
        ok(f'outer_real_and_imaginary_channel_split_{n}',hom==principal+imaginary)
        e,Ft,R1,R2=F(n+1,53),F(n+2,59),F(n+3,61),F(n+4,67)
        # normalized Hankel quotient imaginary numerator identity
        ratio=C(R1,R2)/C(e,Ft)
        ok(f'outgoing_quotient_imaginary_identity_{n}',ratio.i==(R2*e-R1*Ft)/(e*e+Ft*Ft))

    for n in range(1,17):
        c={0:F(2),-1:F(n,19),-3:F(-1,23)}
        f={2:F(3,7),0:F(4,11),-2:F(n,29),-5:F(1,31)}
        v={0:F(1),1:F(2),7:F(n,13)}
        ok(f'coanalytic_left_product_{n}',toeplitz(c,toeplitz(f,v))==toeplitz(mul(c,f),v))
        for offset in [0,3]:
            # For a nonnegative input vector after a shift, output compression
            # to N+offset has the exact Toeplitz symbol zeta^-offset f.
            N=n+7
            lhs=shift(restrict(toeplitz(f,shift(v,N)),N+offset),-(N+offset))
            fs={k-offset:a for k,a in f.items()}
            rhs=toeplitz(fs,v)
            ok(f'full_high_shift_{offset}_{n}',lhs==rhs)
    c={-1:F(1)};f={1:F(1)};v={0:F(1)}
    ok('reverse_toeplitz_product_not_assumed',toeplitz(f,toeplitz(c,v))!=toeplitz(mul(c,f),v))

    # Check weighted two-channel norm and full block feedback identities.
    for n in range(1,17):
        z11,z12,z21,z22=[F(n+j,101+j) for j in range(4)]
        omega=F(8)
        row1=z11+z12/omega; row2=omega*z21+z22
        for sy,sx in [(1,1),(1,-1),(-1,1),(-1,-1)]:
            y=sy*omega;x=F(sx)
            ok(f'weighted_product_majorant_{n}_{sy}_{sx}',
               abs(z11*y+z12*x)/omega<=row1 and abs(z21*y+z22*x)<=row2)
        a,b,c,d=F(n+2,7),F(n-3,11),F(n+1,13),F(n+9,17)
        g=F(n+4,19)
        ok(f'full_schur_feedback_retained_{n}',(a+b*g)-b/d*(c+d*g)==a-b*c/d)
    return {'checks_passed':len(checks),'checks':checks,
            'scope':'Exact finite algebra only. General PDE/operator proofs are in RESULT.md.',
            'independent_audit':'NOT_RUN','physical_F_zero':False}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    result=run();(args.out/'identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Exact finite identity checks:',result['checks_passed'],'PASS')
    print('PDE independence audit: NOT_RUN')
if __name__=='__main__':main()
