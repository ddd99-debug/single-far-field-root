import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import mpmath as mp
import numpy as np
from scipy.linalg import svdvals
mp.mp.dps=100
T=(-15+mp.sqrt(160*mp.pi**2-375))/4
a=-mp.pi+mp.sqrt(mp.pi**2+T); b=a+2*mp.pi; q=a/b
s0=-1/a**2; alpha=-1/(a*b)
def H(n,x): return mp.sqrt(mp.pi/(2*x))*(mp.besselj(n+mp.mpf('.5'),x)+1j*mp.bessely(n+mp.mpf('.5'),x))
def j(n,x): return mp.sqrt(mp.pi/(2*x))*mp.besselj(n+mp.mpf('.5'),x)
beta= -1/(b*b*mp.re(H(3,b)/H(3,a)))
print('frozen constants',mp.nstr(a,18),mp.nstr(b,18),mp.nstr(q,18),mp.nstr(alpha,18),mp.nstr(beta,18), flush=True)

def build(J=80):
    size=J+10
    M=np.zeros((size,size))
    for n in range(size):
        rows=[n-3,n-1,n+1,n+3]
        vals=[mp.mpf(5)*n*(n-1)*(n-2)/(2*(2*n-3)*(2*n-1)*(2*n+1)),mp.mpf(3)*n*(n-1)*(n+1)/(2*(2*n-3)*(2*n+1)*(2*n+3)),mp.mpf(3)*n*(n+1)*(n+2)/(2*(2*n-1)*(2*n+1)*(2*n+5)),mp.mpf(5)*(n+1)*(n+2)*(n+3)/(2*(2*n+1)*(2*n+3)*(2*n+5))]
        for l,v in zip(rows,vals):
            if 0<=l<size: M[l,n]=float(v)
    e=[H(n,b)/H(n,a) for n in range(size)]
    e[0]=q; e[3]=-1/(b*b*beta)
    V=[(2*n+1)*1j**n*(j(n,b)-j(n,a)*e[n]) for n in range(size)]
    V[0]=0;V[3]=0
    # row l normalized by q^(l-2), lowest principal column l-3.
    R=np.array([float(mp.re(e[n])/q**(n+1)) for n in range(size)])
    Im=np.array([float(mp.im(e[n])/q**(n+1)) for n in range(size)])
    Kn=[np.zeros((J+3,J)) for _ in range(3)]
    src=np.zeros((J+3,2),complex) # C_l = C0_l + u C1_l
    for l in range(J+3):
        qscale=q**(l-2)
        for k in range(max(0,l-6),min(J,l+7)):
            # accurate mp components using floating rational M okay diagnostic only
            m=mp.mpf(M[l,k]); er=e[l];ek=e[k]
            mjm=sum(mp.mpf(M[l,r])*mp.im(e[r])*mp.mpf(M[r,k]) for r in range(max(0,l-3),min(size,l+4)))
            const=s0*(mp.mpf('.1')*m*(alpha*mp.re(er)-beta*mp.re(ek))+(alpha*mp.im(er) if l==k else 0)+beta*mp.mpf('.01')*mjm)
            lin=s0*m*(alpha*mp.im(er)+beta*mp.im(ek))
            quad=s0*beta*mjm
            Kn[0][l,k]=float(const/qscale); Kn[1][l,k]=float(lin/qscale); Kn[2][l,k]=float(quad/qscale)
        mv=sum(mp.mpf(M[l,r])*V[r] for r in range(max(0,l-3),min(size,l+4)))
        src[l,0]=complex((alpha*V[l]-1j*mp.mpf('.1')*beta*mv)/qscale)
        src[l,1]=complex(beta*mv/qscale)
    # source scaling astronomic but constant doesn't affect rank
    src_scale=np.max(np.abs(src));src/=src_scale
    return Kn,src,float(src_scale)

if __name__=='__main__':
    Kn,src,scale=build(70)
    print('src_scale',scale,flush=True)
    def mat(u):
        K=Kn[0]+u*Kn[1]+u*u*Kn[2]; C=src[:,0]+u*src[:,1]
        A=np.column_stack((K,-C.imag,-C.real))[1:]
        # column and row scaling to avoid domination
        A=A/np.maximum(np.linalg.norm(A,axis=0),1e-300)
        A=A/np.maximum(np.linalg.norm(A,axis=1),1e-300)[:,None]
        return A
    for u in [0,.03,.05,.08,.1,.2,.5,1,2,5,10,20,50,100,1e3,1e4,1e6]:
        A=mat(u); sign,ld=np.linalg.slogdet(A);s=svdvals(A)
        print(u,sign,ld,s[-3:],flush=True)
    us=np.geomspace(.12,1e10,600)
    old=None;changes=[]
    for u in us:
        A=mat(u);sign,ld=np.linalg.slogdet(A)
        if old and sign!=old[1]:changes.append((old[0],u))
        old=(u,sign)
    print('changes',changes,flush=True)
    np.savez('/mnt/data/goal20_work/compatibility_matrix_70.npz',K0=Kn[0],K1=Kn[1],K2=Kn[2],src=src,src_scale=scale)
