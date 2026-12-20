"""Floating-point test of the actual mixed graph, including the tangent atom.
All frequencies use the same horizontal plane exp(i*k*z). No free mode selection.
"""
from oblique_probe import *
from scipy.sparse import coo_matrix, bmat, csc_matrix
from scipy.sparse.linalg import splu

def angular(m,phi):
    coef=(1 if m else 1/np.sqrt(2))/np.sqrt(np.pi)
    return coef*np.cos(m*phi),-m*coef*np.sin(m*phi)

def height(q,phi,H,e,power,flat,ripple=0.):
    # q = radius u = 1 - r^2. Analytic in the open disk, flat correction at rim.
    u=1-q*q
    v=(flat/u)**(1/3)
    a=u**power*np.exp(-v)
    b=-2*q*a*(power+v/3)/u
    z=q*np.cos(phi)
    B=H+e*z+ripple*q*q
    return -.5*u+a*B,q+b*B+a*(e*np.cos(phi)+2*ripple*q),-e*a*q*np.sin(phi)

def incident(b,k):
    # Half-sphere expansion of (dn - outgoing DtN) exp(i*k*z)
    m,l,R=b.m,b.l,b.R
    h=sp.spherical_jn(l,k*R)+1j*sp.spherical_yn(l,k*R)
    norm=np.sqrt((2*l+1)*np.exp(sp.gammaln(l-m+1)-sp.gammaln(l+m+1)))
    c=norm*sp.lpmv(m,l,0)*angular(m,0)[0]
    return b.proj.T@(2*np.pi*(1j)**l*c*(-1j)/(k*h))

def system(P,M,k,H,e,power=2,flat=.001,ripple=0.,odd=False,nphi=None):
    b0=Block(P,0,odd=odd)
    blocks=[b0]+[Block(P,j,odd=odd) for j in range(1,M+1)]
    q,t,w,B,Dr,Dt=b0.base
    r=q[:,None]
    rb,wb,N,D,j=b0.edge
    nphi=nphi or (4*M+24)
    phi=(np.arange(nphi)+.5)*np.pi/nphi
    ang=[angular(m,phi) for m in range(M+1)]
    f,fr,fp=height(r,phi,H,e,power,flat,ripple)
    assert np.min(f)>-.95
    J=1+f
    W=(1+(1-t[:,None])**2*(fr*fr+fp*fp/r**2))/J
    left=1-t
    fb,gr,gp=height(rb[:,None],phi,H,e,power,flat,ripple)
    matrices=[[None]*(M+1) for _ in range(M+1)]
    keep=[]; rhs=[]
    for m,b0m in enumerate(blocks):
        ok=b0m.ok.copy()
        if not odd:ok[j]=False
        keep.append(ok)
        rhs.append(incident(b0m,k)[ok] if not odd else np.zeros(sum(ok)))
    for m,br in enumerate(blocks):
        a,ap=ang[m]
        for n,bc in enumerate(blocks):
            if n<m and not odd:
                matrices[m][n]=matrices[n][m].T
                continue
            d,dp=ang[n]
            def av(x,y): return (2*np.pi/nphi)*(x*y)
            ad=av(a,d)
            # Entries vanish off tridiagonal apart from W, whose
            # full Fourier tail in this discrete angular grid is used.
            tile=Dt.T@((w*(W@ad))[:,None]*Dt)
            if abs(n-m)<=1 or getattr(height, "wide", False):
                j0=J@ad
                tile+=Dr.T@((w*j0)[:,None]*Dr)+B.T@((w*((J@av(ap,dp))/q**2-k*k*j0))[:,None]*B)
                temp=Dr.T@((w*left*(fr@ad))[:,None]*Dt)
                tile+=temp+temp.T
                tile+=B.T@((w*left*(fp@av(ap,d))/q**2)[:,None]*Dt)+Dt.T@((w*left*(fp@av(a,dp))/q**2)[:,None]*B)
            if m==n:
                z=br.K-k*k*br.B-br.proj.T@((br.R**2*sph_logder(k,br.R,br.l))[:,None]*br.proj)
            else:z=np.zeros_like(br.K)
            z[np.ix_(br.layout[0],br.layout[0])]+=tile
            if odd and abs(n-m)<=1:
                z[np.ix_(j,j)]+=D.T@((wb*rb*(gr@ad))[:,None]*N)+N.T@((wb*(gp@av(ap,d))/rb)[:,None]*N)
            matrices[m][n]=csc_matrix(z[np.ix_(keep[m],keep[n])])
    return bmat(matrices,format='csc'),np.concatenate(rhs),blocks,keep

def solve_mixed(P,M,k,H,e,power=2,flat=.001,ripple=0.,nphi=None):
    A,F,b,keep=system(P,M,k,H,e,power,flat,ripple,nphi=nphi)
    coef=splu(A).solve(F)
    U=[]
    start=0
    for block,mask in zip(b,keep):
        w=np.zeros(len(mask),complex)
        w[mask]=coef[start:start+sum(mask)];start+=sum(mask)
        U.append(w)
    U=np.array(U)
    # Boundary sample along x=0, r>1, with mixed corner at r=1.
    a=b[0].layout[1].reshape(P+1,P+1)[0,1:]
    rr=b[0].nodes[a,0]
    T=U[:,a]
    return rr,T,U,b,la.norm(A@coef-F)/la.norm(F)
