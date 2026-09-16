#!/usr/bin/env python3
"""Complete, no-quadrature phase-coordinate head at the existing GOAL20 endpoint.
Uses only standard-library outward 512-bit arithmetic and exact integer convolutions.
This does NOT certify the physical shape/source Jacobian or a new F=0 point.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, sys
from pathlib import Path
from fractions import Fraction as F
BASE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('ar',BASE/'inputs/interval_helpers_original.py')
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,S=ar.I,ar.SCALE
iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
ub=lambda x:I(x).upper()

def check_inputs():
    d=json.loads((BASE/'INPUT_FILES.json').read_text())
    for n,rec in d.items():
        assert hashlib.sha256((BASE/n).read_bytes()).hexdigest()==rec['sha256'],n
    return {n:r['sha256'] for n,r in d.items()}

def conv_nonnegative(a,b):
    if not a or not b:return []
    mx=max(a,default=0);my=max(b,default=0)
    if mx==0 or my==0:return [0]*(len(a)+len(b)-1)
    width=(mx.bit_length()+my.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def encode(x):return int.from_bytes(b''.join(v.to_bytes(width,'little') for v in x),'little')
    n=len(a)+len(b)-1
    raw=(encode(a)*encode(b)).to_bytes(n*width,'little')
    return [int.from_bytes(raw[i*width:(i+1)*width],'little') for i in range(n)]

def convolution(a,b):
    ap=[max(x,0) for x in a];an=[max(-x,0) for x in a]
    bp=[max(x,0) for x in b];bn=[max(-x,0) for x in b]
    aa=conv_nonnegative(ap,bp);bb=conv_nonnegative(an,bn)
    cc=conv_nonnegative(ap,bn);dd=conv_nonnegative(an,bp)
    return [w+x-y-z for w,x,y,z in zip(aa,bb,cc,dd)]

class LP:
    """Real Laurent polynomial center / S plus a complete l1 error / S."""
    def __init__(self,c,off=0,e=0):self.c=list(c);self.off=int(off);self.e=int(e)
    def normraw(self):return sum(map(abs,self.c))
    def norm(self):return I(self.normraw()+self.e,raw=True)
    def coeff(self,n):
        j=n-self.off;c=self.c[j] if 0<=j<len(self.c) else 0
        return I(c-self.e,c+self.e,raw=True)
    def mul(self,b):
        cc=convolution(self.c,b.c)
        out=[x//S for x in cc]
        error=ar.ceildiv(self.normraw()*b.e+b.normraw()*self.e+self.e*b.e,S)+len(cc)
        return LP(out,self.off+b.off,error)
    def dump(self):return {'offset':self.off,'center_integers':list(map(str,self.c)),'l1_error_integer':str(self.e),'binary_scale':512}

def load_matrix(path):
    tok=path.read_text().split();m,n=map(int,tok[:2]);vals=tok[2:]
    assert len(vals)==2*m*n
    return [[I(F(vals[2*(i*n+j)])) for j in range(n)] for i in range(m)], max((abs(F(vals[i])) for i in range(1,len(vals),2)),default=F(0))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);aarg=ap.parse_args();aarg.out.mkdir(exist_ok=False,parents=True)
    hashes=check_inputs();N=128;J=12;A=I('1.0003');s=I('1.001');rho=I('1.0033')
    co=json.loads((BASE/'inputs/constants_original.json').read_text())['constants'];a=iv(co['a'])
    vals=(BASE/'inputs/generator_input.txt').read_text().split();assert len(vals)==519
    ag=I(F(vals[0]));kc=[I(F(x)) for x in vals[7:]]
    rec=json.loads((BASE/'inputs/reconstruction_refined_original.json').read_text())
    ca=json.loads((BASE/'inputs/candidate_M256_original.json').read_text())
    ki=rec['geometry_coefficient_intervals'];assert len(ki)==512
    err=iv(rec['geometry_entire_error_Xrho']);t=s/rho
    ss=[1/(1-t),t/(1-t)**2,t*(1+t)/(1-t)**3]
    # The stored generator center is NOT silently identified with the true endpoint.
    gap=[I(0),I(0),I(0)];norms=[I(0),I(0),I(0)];centernorm=I(0)
    sp=I(1)
    for n in range(512):
        true=iv(ki[n])+(I(F(ca['unknowns'][n])) if n<64 else 0)
        for d in range(3):
            gap[d]+=((true-kc[n]).ab()*sp)*n**d
            norms[d]+=(true.ab()*sp)*n**d
        centernorm+=kc[n].ab()*sp
        sp*=s
    gap=[ub(x+err*y) for x,y in zip(gap,ss)]
    norms=[ub(x+err*y) for x,y in zip(norms,ss)]
    egap=ub(gap[0]/a+centernorm*(1/a-1/ag).ab())
    eta0,eta1,eta2=[ub(x/a) for x in norms]
    assert gap[0].hi<I('5e-19').lo
    print('INPUT_VALUE_GAP',gap[0].approx(),'EPSILON_GAP',egap.approx(),flush=True)
    # Exact Legendre Laurent coefficients; P_n(x(A t)) has positive Laurent coefficients.
    B=511;clo=[0]*(2*B+1);chi=[0]*(2*B+1)
    apow=[I(1)];ainv=[I(1)]
    for n in range(1,512):apow.append(apow[-1]*A);ainv.append(ainv[-1]/A)
    central=[math.comb(2*n,n) for n in range(512)]
    for n in range(512):
        kn=kc[n]/ag
        for j in range(n+1):
            p=n-2*j
            binom=I(F(central[j]*central[n-j],1<<(2*n)))
            z=kn*binom*(apow[p] if p>=0 else ainv[-p])
            clo[p+B]+=z.lo;chi[p+B]+=z.hi
    mid=[(x+y)//2 for x,y in zip(clo,chi)]
    eps=LP(mid,-B,sum(max(z-x,y-z) for x,y,z in zip(clo,chi,mid)))
    ec=eps.norm();etamax=ub(ec+egap)
    assert etamax.hi<I('.00003').lo
    powers=[LP([S]),eps]
    for j in range(2,J+1):
        powers.append(powers[-1].mul(eps));print('POWER',j,'DEGREE',len(powers[-1].c)-1,flush=True)
    (aarg.out/'laurent_powers.json').write_text(json.dumps({'epsilon':eps.dump(),'powers':[x.dump() for x in powers],'full_endpoint_epsilon_difference':egap.dump()},indent=2))
    def power_coeff(m,k):
        z=I(0)
        for j in range(min(m,J)+1):z+=math.comb(m,j)*powers[j].coeff(k)
        if m>J:
            tail=math.comb(m,J+1)*ec**(J+1)*(1+ec)**(m-J-1)
            z+=ar.sym(tail)
        return z
    def log_coeff(k):
        z=I(0)
        for j in range(1,J+1):z+=((-1)**(j+1))*powers[j].coeff(k)/j
        z+=ar.sym(ec**(J+1)/((J+1)*(1-ec)))
        return z
    # These are exact continuous coefficients, not sampled Fourier values.
    Hc=[[I(0) for n in range(N)] for m in range(N)]
    Hs=[[I(0) for n in range(N)] for m in range(N)]
    Hc[0][0]=Hs[0][0]=I(1)
    for n in range(1,N):
        d=(1/A)**(2*n)
        Hc[0][n]=n*(log_coeff(-n)-d*log_coeff(n))
        Hs[0][n]=Hc[0][n]+ar.sym(n*(1+d)*egap/(1-etamax))
    for m in range(1,N):
        pc={k:power_coeff(m,k) for k in range(m-N+1,m+N)}
        per=m*egap*(1+etamax)**(m-1)
        for n in range(1,N):
            d=(1/A)**(2*n)
            Hc[m][n]=(pc[m-n]-d*pc[m+n])*F(n,m)
            Hs[m][n]=Hc[m][n]+ar.sym(F(n,m)*(1+d)*per)
        if m%16==0:print('CONTINUOUS_ROW',m,flush=True)
    wt=[I(max(1,n)).sqrt() for n in range(N)]
    row=[I(0)]*N;col=[I(0)]*N
    for m in range(N):
        for n in range(N):
            e=(Hs[m][n]-(1 if m==n else 0)).ab()*wt[m]/wt[n]
            row[m]+=e;col[n]+=e
    rinv=ub(ar.maximum(*row));cinv=ub(ar.maximum(*col));qn=ub((rinv*cinv).sqrt())
    assert qn.hi<I(1).lo
    inv=ub(1/(1-qn))
    print('H_MINUS_I_D_NORM',qn.approx(),'INVERSE',inv.approx(),flush=True)
    # An actual high-coordinate witness: this head is NOT the exact J^-1 Fourier head.
    wm,wn=163,127
    wd=(1/A)**(2*wn)
    witness=F(wn,wm)*(power_coeff(wm,wm-wn)-wd*power_coeff(wm,wm+wn))
    witness+=ar.sym(wn*(1+wd)*egap*(1+etamax)**(wm-1))
    assert witness.lo>I('1.2278758007e-5').hi
    graph_lower0=I(witness.lo,raw=True)*I(F(wm,wn)).sqrt()/(1+qn)
    graph_lower=I(graph_lower0.lo,raw=True)
    print('ACTUAL_HIGH_LIFT_WITNESS',witness.approx(),'GRAPH_LOWER',graph_lower.approx(),flush=True)
    # Compare to the prior saved Fourier-quadrature matrix AFTER the exact basis change.
    old,imag=load_matrix(BASE/'inputs/head128_Hmap.txt');assert len(old)==N
    Cref=[[I(0) for n in range(N)] for m in range(N)]
    for n in range(N):
        fac=I(F(2*n+1,2)).sqrt()
        for m in range(n%2,n+1,2):
            j=(n-m)//2
            Cref[m][n]=fac*I(F(central[j]*central[n-j],1<<(2*n)))*(1/A)**(n-m)
    err_center=[];err_true=[]
    for m in range(N):
        rr=[];rs=[]
        for n in range(N):
            v0=sum((Hc[m][j]*Cref[j][n] for j in range(n%2,n+1,2)),I(0))
            vs=sum((Hs[m][j]*Cref[j][n] for j in range(n%2,n+1,2)),I(0))
            rr.append(ub((v0-old[m][n]).ab()));rs.append(ub((vs-old[m][n]).ab()))
        err_center.append(rr);err_true.append(rs)
    ecmax=ub(ar.maximum(*[ar.maximum(*row) for row in err_center]));esmax=ub(ar.maximum(*[ar.maximum(*row) for row in err_true]))
    ecrow=ub(ar.maximum(*[sum(row,I(0)) for row in err_center]));esrow=ub(ar.maximum(*[sum(row,I(0)) for row in err_true]))
    print('SAVED_HMAP_CENTER_MAX',ecmax.approx(),'TRUE_MAX',esmax.approx(),flush=True)
    # A complete Wiener fixed point for t(zeta)=zeta(1+v(zeta)), with both signs of Fourier modes.
    rv=ub(2*eta0);L=s/A
    comp=ub(eta1/(1-rv))
    assert (1/(1-rv)).hi<L.lo and comp.hi<I(1).lo
    vd=ub(eta1/(1-comp));vnorm=eta0
    hs=I(0);tailcols=[]
    for n in range(1,N):
        d=(1/A)**(2*n)
        bn=(1+vnorm)**(n-1)+d*(1/(1-vnorm))**(n+1)
        b0=ub(n*vnorm*bn);b1=ub(n*b0+n*bn*vd)
        hn=ub((b0*b1/n).sqrt());tailcols.append({'n':n,'trace_change_l1':b0.dump(),'trace_change_D_l1':b1.dump(),'normalized_positive_tail_Hhalf':hn.dump()})
        hs+=b0*b1/n
    Qbound=ub(hs.sqrt());Zbound=ub(Qbound*inv)
    print('WHOLE_TAIL_GRAPH_BOUND',Zbound.approx(),'WIENER_LIP',comp.approx(),flush=True)
    out={
      'scope':'ACTUAL_ENDPOINT_CONTINUOUS_INPUT_COORDINATE_LIFT_ONLY; NOT PDE_JACOBIAN',
      'round':13,'N':N,'power_order':J,'input_sha256':hashes,
      'basis':'b0=1; bn=2 A^-n Tn(mu), n>=1; A=1.0003',
      'norm':'|x0|^2+sum_{n>=1}n|xn|^2',
      'true_endpoint_value_gap_s':gap[0].dump(),'true_endpoint_G_gap_s':ub(sum(gap,I(0))).dump(),
      'epsilon_center_l1':ec.dump(),'epsilon_true_error_l1':egap.dump(),
      'epsilon_true_value_s':eta0.dump(),'epsilon_true_D_s':eta1.dump(),'epsilon_true_DD_s':eta2.dump(),
      'scaled_matrix_error_row_sum':rinv.dump(),'scaled_matrix_error_column_sum':cinv.dump(),
      'actual_prefix_H_minus_I_operator_upper':qn.dump(),'actual_prefix_inverse_operator_upper':inv.dump(),
      'previous_Hmap_center_max_entry_difference':ecmax.dump(),'previous_Hmap_true_max_entry_difference':esmax.dump(),
      'previous_Hmap_center_infinity_difference':ecrow.dump(),'previous_Hmap_true_infinity_difference':esrow.dump(),
      'previous_Hmap_max_saved_imaginary':str(imag),
      'whole_Wiener_inverse_circle_radius':rv.dump(),'whole_Wiener_map_lipschitz':comp.dump(),
      'whole_phase_v_derivative_bound':vd.dump(),
      'actual_high_witness_row':wm,'actual_high_witness_column':wn,'actual_high_witness':witness.dump(),
      'whole_high_graph_operator_lower':graph_lower.dump(),
      'whole_high_graph_operator_upper':Zbound.dump(),'whole_coordinate_shear_and_inverse_upper':ub(1+Zbound).dump(),
      'energy_J_inverse_upper_squared':2,
      'entire_finite_to_infinite_coordinate_lift_certified':True,
      'full_physical_compact_tail_inverse_certified':False,'full_physical_Schur_certified':False,'new_F_zero':False,
      'independent_audit':'NOT_RUN','local_RH_action':'NONE'
    }
    (aarg.out/'phase_lift_certificate.json').write_text(json.dumps(out,indent=2))
    (aarg.out/'continuous_prefix_matrices.json').write_text(json.dumps({'center':[[x.dump() for x in row] for row in Hc],'true_endpoint':[[x.dump() for x in row] for row in Hs],'sphere_legendre_to_chebyshev':[[x.dump() for x in row] for row in Cref]},indent=2))
    (aarg.out/'coordinate_graph_bounds.json').write_text(json.dumps({'columns':tailcols,'complete_graph_upper':Zbound.dump(),'complete_remainder_kept':True},indent=2))
    (aarg.out/'comparison_all_entries.json').write_text(json.dumps({'center_error':[[x.dump() for x in row] for row in err_center],'true_error':[[x.dump() for x in row] for row in err_true]},indent=2))
    print('ACCEPTED_COORDINATE_LIFT; FULL_PHYSICAL_SCHUR=false; NEW_F_ZERO=false',flush=True)
if __name__=='__main__':main()
