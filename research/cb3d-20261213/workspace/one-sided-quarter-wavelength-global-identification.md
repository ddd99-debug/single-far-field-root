# One-sided global identification from a quarter-wavelength housing

## Statement

Let \(k>0\), \(d\in S^2\) be fixed. Use precisely \(p(x)=e^{ikd\cdot x}\), exterior Dirichlet scattering and its whole complex far field in three dimensions. Let \(A,B\) be bounded smooth CB obstacles: each material, its complete smooth surface and its own exterior are connected. Genus is arbitrary. If only \(\bar A\) is contained in some closed ball of radius \(33/(20k)\), then equality of the prescribed far fields implies \(A=B\). No containment, separation, prior diameter, joint-exterior connectivity or spectral assumption on \(B\) is imposed. For every such \(A\), its physical outgoing field satisfies \(|u_A^s|^2\le49/50\) outside the ball with the same centre and radius \(112/(25k)\). The first radius exceeds one quarter of the wavelength \(2\pi/k\).

## Proof

Rescale \(k=1\), centre the ball at zero, and remove the constant unit phase produced by translation. Put \(a=33/20,\ R=112/25,\ t=11/10\). First assume \(\bar A\subset B_a\). In the ball, the quadratic form of the real Dirichlet equation is \(J(f)=\int(|\nabla f|^2-|f|^2)\). For any given trace on its outer sphere the unconstrained minimizer is the regular Helmholtz solution, since the first ball eigenvalue is \((\pi/a)^2>1\). Requiring the function to vanish on the obstacle (zero extend to the material) restricts this minimization; the same Poincaré inequality gives existence and uniqueness. Thus the difference \(M=\Lambda_A-\Lambda_0\) of the constrained and unconstrained *interior* outward Dirichlet-to-Neumann maps is self-adjoint and nonnegative, including complex inputs by complexification. Let \(T\) denote the *outgoing exterior* sphere Dirichlet-to-Neumann map with derivative in the same increasing-radius direction. The trace of the physical incident plane is denoted by \(p\) and the unknown scattered trace by \(v\). Matching the total radial derivative gives
\[
 M(p+v)=-(P-iQ)v,\qquad P=\Lambda_0-\Re T,\quad Q=\Im T .
\]
Here real and imaginary parts of this diagonal map are its Hermitian parts. Take the usual pairing conjugate-linear in the first factor, using \(d\omega\) on the unit angular sphere (the omitted constant \(a^2\) is common). In the complex orthonormal spherical harmonics the eigenvalues, with \(h_\ell=j_\ell+i y_\ell\), are
\[
 P_\ell=-{y_\ell(a)\over a^2 j_\ell(a)|h_\ell(a)|^2},\qquad
 Q_\ell={1\over a^2 |h_\ell(a)|^2}.
\]
This follows directly by taking real and imaginary parts of \(h'_\ell/h_\ell\), with \(j_\ell y'_\ell-j'_\ell y_\ell=a^{-2}\). All \(j_\ell(a)>0\) by the alternating series below.

Define \(w_\ell=j_\ell(a)/(t j_\ell(a)-y_\ell(a))\); positivity and convergent sums are established below. \(H=P+tQ\) has eigenvalues \(1/(a^2 w_\ell |h_\ell(a)|^2)>0\). Write \(K=(1+it)(P-iQ)\). Since \(\langle p+v,(P-iQ)v\rangle\) is nonpositive real, \(\Re\langle p+v,Kv\rangle\le0\). Completing the square gives \(\|v+b/2\|_H\le\|b\|_H/2\), where \(b=H^{-1}K^*p\) and direct substitution gives \(b_{\ell m}=(t+i)h_\ell(a)p_{\ell m}/(t j_\ell(a)-y_\ell(a))\). Consequently \(\|v\|_H\le\|b\|_H\). The expansions here apply to smooth traces since the sphere has a positive distance from the material in this first case. In particular \(\|b\|_H^2=4\pi(1+t^2)S/a^2\), where \(S=\sum_{\ell\ge0}(2\ell+1)w_\ell\): insert \(p_{\ell m}=4\pi i^\ell j_\ell(a)\overline{Y_{\ell m}(d)}\) and use the addition formula.

Evaluation of the outgoing solution at \(r\theta,\ r\ge R\), uses coefficients \(h_\ell(r)v_{\ell m}Y_{\ell m}(\theta)/h_\ell(a)\). Cauchy-Schwarz in \(H\), and the addition formula again, yield
\[
 |u_A^s(r\theta)|^2\le(1+t^2)S V(r),\qquad
 V(r)=\sum_{\ell\ge0}(2\ell+1)w_\ell |h_\ell(r)|^2 .
\]
For real \(r>0\), \( |h_\ell(r)|^2=r^{-2}\sum_{m=0}^\ell c_m r^{-2m}\), \(c_0=1\), \(c_{m+1}=c_m(2m+1)(\ell(\ell+1)-m(m+1))/(2(m+1))\). For example this follows by inserting the finite expansion of \(r h_\ell(r)\) into the differential equation for its squared modulus: if \(f''+Q_0 f=0\), \(g=|f|^2\) has \(g'''+4Q_0g'+2Q_0'g=0\), here \(Q_0=1-\ell(\ell+1)/r^2\). The finite expansion and normalization at infinity give the indicated coefficient recurrence. Thus \(V(r)\le V(R)\).

We detail the numerical inequalities with rational arithmetic to keep the radius test reproducible. For the high modes set \(Y_\ell=-a^{\ell+1}y_\ell(a)/(2\ell-1)!!\), with \((-1)!!=1\). Its initial values are \(\cos a,\cos a+a\sin a\) and \(Y_{\ell+1}=Y_\ell-a^2Y_{\ell-1}/((2\ell-1)(2\ell+1))\). At \(L=14\) enclose the first values by alternating Taylor sums and interval recurrence as below. For \(D\) the larger upper bound on \(Y_{L-1},Y_L\), the lower bound on \(Y_L\) minus \(Da^2/[2(2L-1)]\) exceeds \(4/5\), and \(Y_{L-1}>0\). By induction and the telescoping sum of \(1/((2\ell-1)(2\ell+1))\) this gives \(Y_\ell>4/5\) for \(\ell\ge L\). Using \(0<j_\ell(a)\le a^\ell/(2\ell+1)!!\) from its alternating series and \(t>0\) gives
\[
 (2\ell+1)w_\ell\le {5\over4}\,{a^{2\ell+1}\over ((2\ell-1)!!)^2}.
\]
The finite expansion
\[
 h_\ell(R)={(-i)^{\ell+1}e^{iR}\over R}
 \sum_{m=0}^\ell {(\ell+m)!\over m!(\ell-m)!}\left({i\over2R}\right)^m
\]
bounds its modulus above by \((2\ell-1)!!\,e^R/R^{\ell+1}\): the absolute term \(s\) positions back from the top divided by the top is at most \(R^s/s!\). These two bounds give the geometric tails displayed in the appended exact certificate. It evaluates the first \(L+1\) terms by intervals and the positive polynomial, giving \(S<719/250,\ V(R)<769/5000,\ (1+t^2)SV(R)<49/50\). It uses consecutive truncations of alternating series whose tails are decreasing from their specified cut index. In the exponential estimate \(e<11/4\) follows for example from the Taylor series for \(e\). All inequalities are strict at \(a\), including the tail constants, and the same finitely many bounds and strict tests hold for \(a'\) in a neighbourhood of \(a\), by continuity (the strict inequality \(Y_{L-1}>0\) is included). Thus any \(\bar A\subset\overline B_a\) may be enclosed in \(B_{a'}\) for \(a'>a\) sufficiently close to \(a\) and \(a'<\min(R,\pi)\), preserving the squared-amplitude bound at the original \(R\).

Suppose there is an equal-data \(B\). Rellich's lemma and unique continuation identify the two total fields on the unbounded component \(E\) of the common fluid. If the largest radius of \(\bar B\) were at least \(R\), a maximizing point would be a smooth wall point outside \(\bar A\); the outward ray from it is in \(E\), and the common field tends to zero at that wall. This contradicts \(|u_A^s|^2\le49/50\) and \(|p|=1\). Hence \(\bar B\subset B_R\).

For completeness a distinct pair inside \(B_R\) forces three Dirichlet Rayleigh directions of quotient at most one in \(B_R\). Interchange the names if necessary so that \(B\setminus\bar A\) is nonempty (regular open sets). Choose a connected component \(W\) of \(G_A\setminus\bar E\) containing a point of \(B\setminus\bar A\), where \(G_A=\mathbb R^3\setminus\bar A\). It is bounded and contained in \(B_R\), since the exterior of this housing is in \(E\). Each point of \(\partial W\) is on \(\partial A\) or on \(\partial E\cap G_A\); the latter set is on \(\partial B\). The field \(U_A=p+u_A^s\) is zero there by Dirichlet data and the equality on \(E\). Both of its real quadratures on \(W\) belong to \(H^1_0(W)\), without a boundary regularity hypothesis on \(W\): they are continuous on \(\bar W\), zero along \(\partial W\), have bounded gradient there by smoothness up to the original \(\partial A\), and their signed level truncations away from zero have compact support inside \(W\) and converge in \(H^1\). They are independent real eigenfunctions of eigenvalue one, since a vanishing real combination would extend to the connected \(G_A\), contradicting the oscillating unit plane plus a field tending to zero at infinity. The ground eigenvalue on bounded connected \(W\) is simple, so strictly below one. These three orthogonal eigenfunctions extend by zero to \(B_R\) with Rayleigh quotient at most one on their span. But the first positive zero of \(j_1\) is greater than \(R\): its numerator \(\sin r-r\cos r\) increases up to \(\pi\) and then decreases up to \(R<3\pi/2\), where it still exceeds \(1/25\) by the rational bounds below. Higher angular orders have no lower first eigenvalue by the radial Rayleigh quotient with centrifugal potential. The second radial zero is \(2\pi>R\). Hence the ball has at most one eigenvalue at or below one and \(\lambda_3(B_R)>1\). The contradiction proves equality of the materials.

## Reproducible arithmetic

The following standalone Python uses only integer rational arithmetic for its tests. The final float conversions are optional displays. It is the byte-exact certificate one-sided-radius-rational-certificate.py, SHA-256 0e61494e1a1256694cad8391c2bef3130fbcfbabf07319cc2c70f2b0d78f388c.

```python
"""Exact rational estimates used in the one-sided Dirichlet obstacle theorem."""
from fractions import Fraction as F
from math import factorial, prod

a, R, t = F(33,20), F(112,25), F(11,10)
L = 14

def cos_sin(x, odd):
    b = [(-1)**n * x**(2*n+odd) / factorial(2*n+odd) for n in range(31)]
    u, v = sum(b[:-1]), sum(b)
    return min(u,v), max(u,v)

def j_interval(ell):
    term = a**ell / prod(range(1,2*ell+2,2))
    total = term
    for n in range(1,23):
        term *= -a*a / (2*n*(2*ell+2*n+1))
        prev, total = total, total+term
    return min(prev,total), max(prev,total)

def hankel_squared(ell):
    c = F(1)
    total = c
    for m in range(ell):
        c *= F((2*m+1)*(ell*(ell+1)-m*(m+1)),2*(m+1))
        total += c/R**(2*m+2)
    return total/R**2

def scale(I,s):
    return min(s*I[0], s*I[1]), max(s*I[0], s*I[1])

def plus(I,J):
    return I[0]+J[0],I[1]+J[1]

# Y_l = -a^(l+1)y_l(a)/(2l-1)!!.
C, S = cos_sin(a,0),cos_sin(a,1)
Y = [C,plus(C,scale(S,a))]
for ell in range(1,L+1):
    beta = -a**2/((2*ell-1)*(2*ell+1))
    Y.append(plus(Y[-1],scale(Y[-2],beta)))
B = max(Y[L-1][1],Y[L][1])
assert Y[L-1][0] > 0 and Y[L][0]-B*a**2/(2*(2*L-1)) > F(4,5)
part_S = part_V = F(0)
for ell in range(L+1):
    jl,jh = j_interval(ell)
    assert jl > 0
    yh = -Y[ell][0] * prod(range(1,2*ell,2))/a**(ell+1)
    ratio_upper = yh/(jl if yh>=0 else jh)
    assert t > ratio_upper
    weight = (2*ell+1)/(t-ratio_upper)
    part_S += weight
    part_V += weight*hankel_squared(ell)
n = L+1
D = prod(range(1,2*n,2))
S_tail = F(5,4)*a**(2*n+1)/D**2/(1-a*a/(2*n+1)**2)
# R < 9/2, exp(R) < 100, since e < 11/4 and (11/4)^9 < 10000.
assert R < F(9,2) and F(11,4)**9 < 10000
V_tail = F(5,4)*a/R**2 * 10000*(a/R)**(2*n)/(1-(a/R)**2)
s_bound, v_bound = part_S+S_tail, part_V+V_tail
assert s_bound < F(719,250) and v_bound < F(769,5000)
assert (1+t*t)*s_bound*v_bound < F(49,50)
sR,cR = cos_sin(R,1),cos_sin(R,0)
assert sR[0]-R*cR[1] > F(1,25)
print("S,V upper, output amplitude squared upper (decimal displays only)")
for x in (s_bound,v_bound,(1+t*t)*s_bound*v_bound):
    print(float(x))
```
