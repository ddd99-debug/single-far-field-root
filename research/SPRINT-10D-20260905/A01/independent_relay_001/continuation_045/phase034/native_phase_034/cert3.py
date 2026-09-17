import sys
sys.dont_write_bytecode=True
from arith1 import *
p=Path(__file__).resolve().parent
N=int(sys.argv[1]) if len(sys.argv)>1 else 80
C=D('7.898134241737266');MU=D('.858404163805996')
ETA=D('.005');STEP=D('1e-8');DELTA=D('1e-13')
K=D(10)**9;RHO=D('.44');COL=D(4)/11;TAU=D('1.1')
def log(*args):
    s=' '.join(str(x) for x in args)
    print(s,flush=True)
    with (p/('cert3_'+str(N)+'.log')).open('a',encoding='utf-8') as f:f.write(s+'\n')
def matrices(cs):
    fac=[math.factorial(j) for j in range(4*N+4)]
    j=js(3,N);ha=hs(3,N);weights=[B(1)]
    for l in range(1,N):weights.append(weights[-1]*frac(11,10))
    hsets=[hs(c*2,2*N) for c in cs]
    mats=[[] for c in cs]
    for m in range(N):
        rows=[[] for c in cs]
        for l in range(N):
            ss=[B(0) for c in cs]
            for n in range(abs(l-m),l+m+1,2):
                g=(l+m+n)//2
                num=(2*n+1)*fac[g]**2*fac[2*g-2*l]*fac[2*g-2*m]*fac[2*g-2*n]
                den=fac[g-l]**2*fac[g-m]**2*fac[g-n]**2*fac[2*g+1]
                t=frac(num,den)
                for z,hv in enumerate(hsets):ss[z]=ss[z]+hv[n].rot(m+l+n)*t
            factor=(2*m+1)*j[m]/ha[l]*weights[m]/weights[l]
            for z in range(len(cs)):rows[z].append(ss[z]*factor)
        for z in range(len(cs)):mats[z].append(rows[z])
        if m%16==0:log('matrix row',m)
    gs=[]
    for c in cs:
        ep=ei(c);em=ei(-c)
        gc=[];gsi=[]
        for m in range(N):
            pp=ep.rot(m);mm=em.rot(-m)
            gc.append(-(2*m+1)*j[m]*(pp+mm)/2*weights[m])
            gsi.append((-(2*m+1)*j[m]*(pp-mm)/2).rot(3)*weights[m])
        gs.append([gc,gsi])
    return mats,gs,j,ha,weights
def Aof(M,sign):
    return [[B(int(i==j))+sign*M[i][j] for j in range(N)] for i in range(N)]
def finite_res(A,g,x):
    total=D(0)
    for row,v in zip(A,g):
        s=ZERO;rr=v.r;work=norm(v.z)
        for aa,xx in zip(row,x):
            s=pa(s,pm(aa.z,xx));rr+=aa.r*norm(xx);work+=norm(aa.z)*norm(xx)
        total+=norm(ps(s,v.z))+rr+U*(N+2)*(work+1)
    return total
def approx(A,g,inv):
    x=mv(inv,[v.z for v in g])
    am=[[v.z for v in row] for row in A]
    for it in range(5):
        ax=mv(am,x);res=[ps(v.z,w) for v,w in zip(g,ax)]
        xx=mv(inv,res);x=[pa(a,b) for a,b in zip(x,xx)]
    return x
def levals(x):
    P=[B(1),B(x)];Q=[B(0),B(1)];E=[B(0),B(0)]
    for l in range(1,N-1):
        P.append(((2*l+1)*B(x)*P[-1]-l*P[-2])/(l+1))
        Q.append(((2*l+1)*(P[-2]+B(x)*Q[-1])-l*Q[-2])/(l+1))
        E.append(((2*l+1)*(2*Q[-2]+B(x)*E[-1])-l*E[-2])/(l+1))
    return P,Q,E
def normal(xs,ys,j,ha,weights):
    P,Q,E=levals(MU)
    vals=[B(0),B(0),B(0)]
    for l in range(N):
        b=(B.make(xs[l])-B.make(ys[l]).rot(1))*(1 if l%2==0 else -1)/weights[l]
        kap=B(0,1)/(9*j[l]*ha[l])
        for t,L in enumerate([P,Q,E]):vals[t]=vals[t]+kap*b*L[l]
    return vals
def asout(b):return {'center':[str(v) for v in b.z],'radius':str(b.r)}
def main():
    start=time.time()
    cs=[B(C,0,2*ETA),B(C),B(C+STEP),B(C-STEP)]
    mats,gs,j,ha,weights=matrices(cs)
    assert (B(0,1)/(9*j[0]*ha[0])).size()<16
    assert (B(0,1)/(9*j[1]*ha[1])).size()<8
    tailop=2*K*RHO**N/(1-RHO)
    force=36*D('3.3')**N/D(math.prod(range(1,2*N,2)))
    invs=[];betas=[];uniform=[]
    for z,sgn in enumerate([1,-1]):
        inv,beta,q0=cert_inverse(Aof(mats[0],sgn));beta=max(beta,D(1))
        contract=q0+beta*tailop
        report={'beta':str(beta),'q0_uniform':str(q0),'tail_operator':str(tailop),'contraction':str(contract)}
        log('uniform inverse',z,report)
        assert contract<D('.5')
        invs.append(inv);betas.append(beta)
        gn=sum(v.size() for v in gs[0][z])+force
        uniform.append(2*beta*gn)
    MF=88*sum(uniform)
    log('full holomorphic normal bound',MF)
    sol=[];errs=[];solreports=[]
    for t in range(1,4):
        sols=[];ers=[];reports=[]
        for z,sgn in enumerate([1,-1]):
            A=Aof(mats[t],sgn);g=gs[t][z];x=approx(A,g,invs[z])
            finite=finite_res(A,g,x)
            tail=K*RHO**N/(1-RHO)*sum(COL**l*norm(v) for l,v in enumerate(x))+force
            error=2*betas[z]*(finite+tail)
            sols.append(x);ers.append(error)
            reports.append({'finite_residual':str(finite),'tail_residual':str(tail),'solution_error':str(error),'weighted_solution_norm':str(sum(norm(v) for v in x))})
        sol.append(sols);errs.append(sum(ers));solreports.append(reports)
        log('actual coefficients',t,reports)
    vals=[normal(*v,j,ha,weights) for v in sol]
    alpha=[B.make(v[0].z,v[0].r+88*er) for v,er in zip(vals,errs)]
    am=B.make(vals[0][1].z,vals[0][1].r+88*errs[0]/ETA)
    amm=B.make(vals[0][2].z,vals[0][2].r+176*errs[0]/ETA**2)
    dc=(alpha[1]-alpha[2])/(2*STEP)
    dc.r+=2*MF*STEP**2/ETA**3
    # Exact rational inverse of the stored two-column real Jacobian.
    J=[[F(dc.z[0]),F(am.z[0])],[F(dc.z[1]),F(am.z[1])]]
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    assert det!=0
    invj=[[J[1][1]/det,-J[0][1]/det],[-J[1][0]/det,J[0][0]/det]]
    bnF=max(sum(abs(v) for v in row) for row in invj)
    bn=D(bnF.numerator)/D(bnF.denominator)
    constant=bn*alpha[0].size()
    linear=bn*2*max(dc.r,am.r)*DELTA
    nonlinear=bn*10*MF*(DELTA/ETA)**2
    rootbound=constant+linear+nonlinear
    log('root boundary comparison',rootbound,'<',DELTA)
    assert rootbound<DELTA
    amroot=B.make(am.z,am.r+12*MF*DELTA/ETA**2)
    ammroot=B.make(amm.z,amm.r+64*MF*DELTA/ETA**3)
    ratio=ammroot/amroot
    lower=ratio.z[1]-ratio.r
    log('ratio imaginary lower',lower)
    assert lower>1
    out={'status':'EXECUTED_DIRECTED_BALL_CERTIFICATE_REQUIRES_INDEPENDENT_REVIEW','N':N,'precision':100,'rounding':'ROUND_CEILING','roundoff_padding':str(U),'c_center':str(C),'mu_center':str(MU),'cauchy_eta':str(ETA),'parameter_ball_l1_radius':str(2*ETA),'finite_difference_step':str(STEP),'root_square_delta':str(DELTA),'all_mode_K':str(K),'all_mode_q':'2/5','weight_tau':'11/10','tail_operator':str(tailop),'forcing_tail':str(force),'uniform_solution_norms':[str(v) for v in uniform],'full_alpha_holomorphic_bound':str(MF),'solves':solreports,'alpha_center':asout(alpha[0]),'alpha_mu_center':asout(am),'alpha_mumu_center':asout(amm),'alpha_c_center':asout(dc),'Jacobian_determinant':str(det),'Jacobian_inverse_inf_bound':str(bn),'degree_constant':str(constant),'degree_linear_error':str(linear),'degree_nonlinear_error':str(nonlinear),'degree_total':str(rootbound),'alpha_mu_at_root':asout(amroot),'alpha_mumu_at_root':asout(ammroot),'ratio_at_root':asout(ratio),'ratio_imaginary_lower':str(lower),'seconds':time.time()-start}
    (p/('cert3_'+str(N)+'.json')).write_bytes(json.dumps(out,indent=2).encode())
    (p/('coef3_'+str(N)+'.json')).write_bytes(json.dumps({'weighted_even':[[str(z) for z in v] for v in sol[0][0]],'weighted_odd':[[str(z) for z in v] for v in sol[0][1]]},indent=2).encode())
    log(json.dumps(out,indent=2))
if __name__=='__main__':
    try:main()
    except Exception as e:
        (p/('cert3_'+str(N)+'_ERR.json')).write_bytes(json.dumps({'error':repr(e),'type':type(e).__name__},indent=2).encode())
        raise

