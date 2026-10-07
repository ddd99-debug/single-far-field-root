"""Float diagnostics for exterior total-field vortices, not boundary derivatives.

No scan result is a root certificate. The physical sphere has dimensionless radius a.
"""
import cmath
import json
import math
from pathlib import Path


def spherical_j(a, nmax):
    top = nmax + 80
    seq = [0.0] * (top + 2)
    seq[top] = 1.0
    for n in range(top, 0, -1):
        seq[n - 1] = (2 * n + 1) * seq[n] / a - seq[n + 1]
        if abs(seq[n - 1]) > 1e100:
            for j in range(n - 1, top + 2):
                seq[j] *= 1e-100
    true0 = math.sin(a) / a
    true1 = math.sin(a) / a**2 - math.cos(a) / a
    scale = true0 / seq[0] if abs(true0) >= abs(true1) else true1 / seq[1]
    return [x * scale for x in seq[:nmax + 1]]


def spherical_h(s, nmax):
    phase = cmath.exp(1j * s)
    hs = [-1j * phase / s, -phase * (1 + 1j / s) / s]
    for n in range(1, nmax):
        hs.append((2 * n + 1) * hs[-1] / s - hs[-2])
    return hs[:nmax + 1]


class Sphere:
    def __init__(self, a):
        self.a = a
        self.nmax = math.ceil(a + 10 * math.sqrt(a) + 30)
        js = spherical_j(a, self.nmax)
        hs = spherical_h(a, self.nmax)
        self.coeff = [-(2*n+1) * 1j**n * js[n] / hs[n] for n in range(self.nmax+1)]

    def radial_coeff(self, s):
        return [a*b for a,b in zip(self.coeff,spherical_h(s,self.nmax))]

    @staticmethod
    def evaluate(s, mu, coeff):
        terms = [coeff[0]]
        pprev, pcur = 1.0, mu
        if len(coeff) > 1:
            terms.append(coeff[1]*pcur)
        for n in range(1,len(coeff)-1):
            pnext = ((2*n+1)*mu*pcur-n*pprev)/(n+1)
            terms.append(coeff[n+1]*pnext)
            pprev,pcur=pcur,pnext
        scattered = complex(math.fsum(z.real for z in terms),math.fsum(z.imag for z in terms))
        return cmath.exp(1j*s*mu)+scattered

    def field(self,s,mu):
        return self.evaluate(s,mu,self.radial_coeff(s))

    def newton(self,s,mu):
        records=[]
        for _ in range(25):
            f=self.field(s,mu)
            step_s=1e-5
            step_m=1e-6
            fs=(self.field(s+step_s,mu)-self.field(s-step_s,mu))/(2*step_s)
            fm=(self.field(s,mu+step_m)-self.field(s,mu-step_m))/(2*step_m)
            det=fs.real*fm.imag-fs.imag*fm.real
            if abs(det)<1e-20: break
            ds=(f.real*fm.imag-f.imag*fm.real)/det
            dm=(fs.real*f.imag-fs.imag*f.real)/det
            records.append([s,mu,abs(f),det])
            if abs(ds)>1 or abs(dm)>.1: break
            s-=ds
            mu-=dm
            if s<=self.a or abs(mu)>=1: break
            if abs(ds)+abs(dm)<1e-12: break
        return {'s':s,'mu':mu,'absolute_residual':abs(self.field(s,mu)), 'records':records}


def main():
    result={'status':'FLOAT_DIAGNOSTIC_ONLY','object':'sphere exterior total field U, not boundary normal derivative','scans':[],'candidates':[]}
    for a in [0.5,1,2,3,5,8,12,20,30,50]:
        sphere=Sphere(a)
        nr,nm=80,120
        ss=[a+.1+(max(8,2*a)-.1)*j/nr for j in range(nr+1)]
        mus=[-.99+1.98*j/nm for j in range(nm+1)]
        grid=[]
        for s in ss:
            coeff=sphere.radial_coeff(s)
            grid.append([sphere.evaluate(s,mu,coeff) for mu in mus])
        cells=[]
        for ir in range(nr):
            for im in range(nm):
                vals=[grid[ir][im],grid[ir+1][im],grid[ir+1][im+1],grid[ir][im+1]]
                if min(map(abs,vals))<1e-10: continue
                wind=sum(cmath.phase(vals[(j+1)%4]/vals[j]) for j in range(4))/(2*math.pi)
                if abs(wind)>.5:
                    root=sphere.newton((ss[ir]+ss[ir+1])/2,(mus[im]+mus[im+1])/2)
                    cells.append({'r_interval':[ss[ir],ss[ir+1]],'mu_interval':[mus[im],mus[im+1]],'sampled_winding':wind,'newton':root})
        result['scans'].append({'a':a,'nmax':sphere.nmax,'points':(nr+1)*(nm+1),'candidate_cells':len(cells)})
        if cells:
            result['candidates'].append({'a':a,'cells':cells})
        print(json.dumps(result['scans'][-1]),flush=True)
        Path(__file__).with_name('sphere_vortex_scan.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        if len(result['candidates'])>=2: break


if __name__=='__main__':main()
