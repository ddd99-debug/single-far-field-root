"""Exploratory floating-point only. No exact certificate is asserted."""
import cmath, math, json

def linspace(a,b,n):
    return [a+(b-a)*j/(n-1) for j in range(n)]

def spherical_j_all(x,L):
    M=L+45
    arr=[0.]*(M+2)
    arr[M]=1.
    for l in range(M,0,-1):
        arr[l-1]=(2*l+1)*arr[l]/x-arr[l+1]
        if abs(arr[l-1])>1e200:
            arr=[z*1e-200 for z in arr]
    j0=math.sin(x)/x
    j1=math.sin(x)/(x*x)-math.cos(x)/x
    den=arr[0]*arr[0]+arr[1]*arr[1]
    if not math.isfinite(den):
        fac=max(abs(arr[0]),abs(arr[1]))
        arr=[z/fac for z in arr]
        den=arr[0]*arr[0]+arr[1]*arr[1]
    scale=(j0*arr[0]+j1*arr[1])/den
    return [z*scale for z in arr[:L+1]]

def hs_all(x,L):
    e=cmath.exp(1j*x)
    hs=[-1j*e/x,-e*(1+1j/x)/x]
    for l in range(1,L): hs.append((2*l+1)*hs[-1]/x-hs[-2])
    return hs

def make_field(a,L=70):
    js=spherical_j_all(a,L)
    hs=hs_all(a,L)
    coeff=[-(2*l+1)*1j**l*js[l]/hs[l] for l in range(L+1)]
    def field(r,mu):
        hs=hs_all(r,L)
        ps=[1.,mu]
        ds=[0.,1.]
        for l in range(1,L):
            ps.append(((2*l+1)*mu*ps[-1]-l*ps[-2])/(l+1))
            ds.append(((2*l+1)*(ps[-2]+mu*ds[-1])-l*ds[-2])/(l+1))
        p=cmath.exp(1j*r*mu)
        f=p; fr=1j*mu*p; fm=1j*r*p
        for l,c in enumerate(coeff):
            hp=(1j-1/r)*hs[0] if l==0 else hs[l-1]-(l+1)*hs[l]/r
            f+=c*hs[l]*ps[l]
            fr+=c*hp*ps[l]
            fm+=c*hs[l]*ds[l]
        return f,fr,fm
    return field

def newton(f,a,r,mu):
    for it in range(35):
        v,vr,vm=f(r,mu)
        det=vr.real*vm.imag-vr.imag*vm.real
        if abs(v)<1e-11 and r>a+1e-3:return [r,mu,abs(v),det]
        if abs(det)<1e-14:return None
        dr=(v.real*vm.imag-v.imag*vm.real)/det
        dm=(vr.real*v.imag-vr.imag*v.real)/det
        fac=1.
        while fac>1e-5:
            rr,mm=r-fac*dr,mu-fac*dm
            if a+1e-5<rr<a+35 and abs(mm)<.99999 and abs(f(rr,mm)[0])<abs(v):break
            fac*=.5
        if fac<=1e-5:return None
        r,mu=rr,mm
        if abs(v)<1e-11 and r>a+1e-3:return [r,mu,abs(v),det]
    return None

def main():
    results=[]
    for a in [1.,3.,5.,10.,20.]:
        f=make_field(a)
        found=[]
        for r in linspace(a+.1,a+12,15):
            for mu in linspace(-.97,.97,23):
                z=newton(f,a,r,mu)
                if z and all(math.hypot(z[0]-w[0],z[1]-w[1])>1e-4 for w in found):found.append(z)
        results.append({'a':a,'zeros_r_mu_residual_jacobian':found})
    print(json.dumps({'status':'EXPLORATORY_FLOAT_ONLY','incident':'exp(i z), coefficient one','L':70,'results':results},indent=2))

if __name__=='__main__':main()
