"""Exact sample checks for spectrum-load-confocal.md.

Construct the Taylor expansion by solving the planar PDE directly in
homogeneous degrees. Neither a transmutation nor a parity projection nor
any graph truncation within the tested degree is used by the solver.
"""
from fractions import Fraction as Q


def powers(coefficients, top):
    row = [Q(1)] + [Q(0)] * top
    out = [row]
    for _ in range(top):
        new = [Q(0)] * (top+1)
        for i, v in enumerate(row):
            if v:
                for j, a in coefficients.items():
                    if i+j <= top:
                        new[i+j] += v*a
        out.append(new)
        row = new
    return out


def direct(m, target, h, g, potential, seed):
    """W[d][j] is [u^j v^(d-j)] W. Report raw two-axis incompatibility."""
    hpowers = powers(h, target)
    gpowers = powers(g, target)
    W = {}
    for d in range(m, target+1):
        rhs = [Q(0)] * (d-1)
        for (i,j), value in potential.items():
            for a, w in enumerate(W.get(d-2-i-j, [])):
                rhs[i+a] -= value*w
        P = [Q(0)] * (d+1)
        H0 = P.copy()
        H1 = P.copy()
        H0[0] = H1[1] = Q(1)
        for i in range(d-1):
            for row in (P,H0,H1):
                source = rhs[i] if row is P else Q(0)
                row[i+2] = (source-(d-i)*(d-i-1)*row[i])/((i+1)*(i+2))
        W[d] = P
        R1 = sum(w*hpowers[i][d-degree+i]
                 for degree, row in W.items() for i,w in enumerate(row))
        R2 = sum(w*gpowers[degree-i][d-i]
                 for degree, row in W.items() for i,w in enumerate(row))
        if d % 2:
            assert H0[d] == 0
            b = -R2/H1[d]
        else:
            assert H1[d] == 0
            eps = (-1)**(d//2)
            assert H0[d] == eps
            diff = R1-eps*R2
            if d == target:
                return diff
            assert diff == 0, (m, d, target, diff)
            b = Q(1) if d == m else Q(seed+d, d+1)
        W[d] = [row-R1*a+b*c for row,a,c in zip(P,H0,H1)]
    raise AssertionError("expected an even terminal degree")


def potential_data(c,s,lam,k,gamma):
    """Compute potential using the power expansion of F and J/rho^2."""
    def mul(z,w):
        x,y = z
        a,b = w
        return (a*x-b*y,a*y+b*x)
    def dot(z,w):
        return z[0]*w[0]+z[1]*w[1]
    def scale(x,z):
        return (x*z[0], x*z[1])
    def on_line(e):
        a = c,s
        b = lam,c*s
        ee = mul(e,e)
        eee = mul(ee,e)
        fp = [a,mul(e,b),scale(lam/2,mul(ee,a)),scale(lam/6,mul(eee,b))]
        R1,R2,R3 = (mul(e,fp[i])[0]/(i+1) for i in range(3))
        V = [k+gamma,-2*gamma*R1,
             gamma*(3*R1**2-2*R2),gamma*(-4*R1**3+6*R1*R2-2*R3)]
        row = [sum(dot(fp[a],fp[b])*V[j-a-b]
                   for a in range(j+1) for b in range(j-a+1))
               for j in range(4)]
        row[0] /= 2
        return row
    return on_line((1,0)), on_line((0,1))


def data(m,p,c,s,seed,axial):
    sigma = (-1)**(p//2)
    lam = Q(seed-2,7)
    k = Q(2+seed,3)
    gamma = Q(1,4)-seed**2
    A,B = potential_data(c,s,lam,k,gamma)
    J = Q(5,4)
    h = {j: Q(j+seed,2*j+1) for j in range(p,p+6)}
    g = {j: Q(seed-j,3*j+2) for j in range(p,p+6)}
    d = m+1
    if axial:
        for j in range(4,p,2):
            h[j] = Q(seed+j,11)
        h[p+1] = -sigma*g[p+1]
        Y = Q(1,d) - Q(1,d+p)
        expected = (h[p+3]-sigma*g[p+3]+(4-p)*sigma*g[p]*h[4]
                    -Y*(-sigma*A[1]*g[p]+2*(A[0]+B[0])*h[p+1])/4)
        target = m+p+2
    else:
        h[p] = J*c
        g[p] = -J*s*sigma
        h[p+1] = -J*c*s*(2*lam+s*s-c*c)
        g[p+1] = -sigma*h[p+1]
        g[p+3] = sigma*h[p+3]
        C = h[p+5]+sigma*g[p+5]
        D = ((B[0]*h[p+3]+sigma*A[0]*g[p+3])/2
             +(B[1]*h[p+2]+sigma*A[1]*g[p+2])/4
             +p*(B[3]*h[p]+sigma*A[3]*g[p])/(8*(p+2))
             +(p+1)*(B[2]-A[2])*h[p+1]/(6*(p+2)))
        if p == 4:
            C += 2*(g[4]*h[6]+h[4]*g[6])
            D += 2*(A[0]+B[0])*h[4]*g[4]
        I = J*c*s*(gamma**2+2*gamma-k**2)
        y = d*(d+p+2)
        expected = C-(p+2)*D/y+p*(p-2)*I/(8*y*(y+2*p))
        target = m+p+4
    V = {(0,0): A[0]+B[0]}
    for j in range(1,target):
        V[j,0] = A[j] if j < 4 else Q(1,j+seed)
        V[0,j] = B[j] if j < 4 else Q(0 if axial and j%2 else -seed,j)
    got = direct(m,target,h,g,V,seed)
    assert got == expected, (m,p,c,s,seed,got,expected)


def run():
    counts = [0,0,0]
    for m in [2,4,6,10]:
        for seed in [1,4]:
            h = {4: Q(seed,3),5: Q(2,7)}
            g = {4: Q(1,2),5: Q(-1,5)}
            V = {(i,j): Q(i-seed*j+1,3+i+j) for i in range(3) for j in range(3)}
            expected = h[5]+g[5]+V[1,1]/(12*(m+1)*(m+3))
            assert direct(m,m+4,h,g,V,seed) == expected
            counts[0] += 1
            for p in [4,6,8,10,12,16]:
                for c,s in [(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13))]:
                    data(m,p,c,s,seed,False)
                    counts[1] += 1
                data(m,p,Q(1),Q(0),seed,True)
                counts[2] += 1
    print("LC3, LC12-14, LC15 exact checks:",counts)


if __name__ == "__main__":
    run()
