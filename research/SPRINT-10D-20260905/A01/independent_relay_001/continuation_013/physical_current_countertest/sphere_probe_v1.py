"""Exploratory double-precision probe, NOT an exact/numerical certificate.

Physical Dirichlet sphere with k=1, incident coefficient-one exp(i*z).
Only Python standard library.  Partial waves and root finding are diagnostic.
"""
import cmath
import json
import math


def hankel(x, n):
    h = [-1j * cmath.exp(1j * x) / x,
         -cmath.exp(1j * x) * (1 + 1j / x) / x]
    for l in range(1, n):
        h.append((2*l+1) * h[-1] / x - h[-2])
    return h[:n+1]


def besselj(x, n):
    m = n + 70
    js = [0.0] * (m+2)
    js[m] = 1.0
    for l in range(m, 0, -1):
        js[l-1] = (2*l+1) * js[l] / x - js[l+1]
        if abs(js[l-1]) > 1e150:
            for s in range(l-1, m+2):
                js[s] *= 1e-150
    exact = [math.sin(x)/x, math.sin(x)/x**2-math.cos(x)/x]
    ix = int(abs(exact[1]) > abs(exact[0]))
    factor = exact[ix]/js[ix]
    return [z*factor for z in js[:n+1]]


class Sphere:
    def __init__(self, a, n=55):
        self.a, self.n = a, n
        j, h = besselj(a, n), hankel(a, n)
        self.cs = [-(2*l+1)*1j**l*j[l]/h[l] for l in range(n+1)]

    def field(self, rho, z):
        r = math.hypot(rho, z)
        mu = z/r
        h = hankel(r, self.n)
        ps = [1, mu]
        for l in range(1, self.n):
            ps.append(((2*l+1)*mu*ps[-1]-l*ps[-2])/(l+1))
        return cmath.exp(1j*z) + sum(c*hh*p for c,hh,p in zip(self.cs,h,ps))

    def root(self, rho, z):
        for _ in range(40):
            if math.hypot(rho, z) < self.a+1e-5 or rho < 1e-5:
                return None
            u = self.field(rho, z)
            eps = 1e-5
            ur = (self.field(rho+eps,z)-self.field(rho-eps,z))/(2*eps)
            uz = (self.field(rho,z+eps)-self.field(rho,z-eps))/(2*eps)
            det = ur.real*uz.imag - ur.imag*uz.real
            if abs(det) < 1e-12:
                return None
            dr = (-u.real*uz.imag+u.imag*uz.real)/det
            dz = (-ur.real*u.imag+ur.imag*u.real)/det
            step = max(1.0, math.hypot(dr,dz)/2)
            rho, z = rho+dr/step, z+dz/step
            if abs(u) < 1e-10 and math.hypot(dr,dz) < 1e-8:
                if math.hypot(rho,z)>self.a+0.02 and rho>0.02:
                    return (rho,z,det)
                return None
        return None


def main():
    out = {"status":"EXPLORATORY_FLOATING_POINT_ONLY", "normalization":"k=1, p=exp(i*z)", "cases":[]}
    for a in (1.0,2.0,3.0,5.0,8.0,12.0):
        sp = Sphere(a)
        found = []
        for ri in range(1,10):
            r = a+ri*0.6
            for ti in range(1,20):
                theta = math.pi*ti/20
                root = sp.root(r*math.sin(theta),r*math.cos(theta))
                if root and all(math.hypot(root[0]-v[0],root[1]-v[1])>1e-4 for v in found):
                    found.append(root)
        case = {"a":a,"n":sp.n,"roots_rho_z_jacdet":found,
                "boundary_residual_max":max(abs(sp.field(a*math.sin(t),a*math.cos(t))) for t in (0.3,0.8,1.5,2.3,2.8))}
        print(json.dumps(case),flush=True)
        out["cases"].append(case)
    with open('results/relay001/continuation_013/sphere_probe_v1.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)


if __name__ == '__main__':
    main()
