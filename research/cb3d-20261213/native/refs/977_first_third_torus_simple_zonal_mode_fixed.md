# The first and third circular meridian walls leave only one axial state

## Statement

Let \(a=j_{0,1}\) and \(b=j_{0,3}\), the first and third positive zeros of \(J_0\). The planar Dirichlet annulus \(a<r<b\) has exactly nine real eigenstates, counted with multiplicity, below eigenvalue \(1\). Its tenth eigenvalue is \(1\) and is simple. There is a strictly positive gap on either side.

Fix \(k>0\). For all sufficiently large \(kR\), rotate about the \(z\) axis two meridian curves near the circles of radii \(a,b\) in the dimensionless coordinates \((u,v)=(k(\rho-R),kz)\). Throughout, wall candidates are smooth embedded original solids; the neighborhood controls only their first derivatives. There is a fixed \(C^1\)-neighborhood in the space of smooth meridian embeddings of the pair of circles in which the two positive-distance sound-soft tori cannot match for the axial unit plane at any finite real feedback gain, including the original gain zero. The two meridian curves can vary independently through nonsymmetric curves. This also excludes the zero of the unrestricted complex-source continuous residual in [the full-wall graph formula](./audit-20261203-tikhonov-complete-wall-graph-and-real-source-kernel.md) throughout this neighborhood.

## Proof

At meridional angular index \(\ell\ge0\) the unitary radial substitution \(v(r)=\sqrt r\,u_\ell(r)\) gives the Dirichlet operator on \((a,b)\)
\[
             -\frac{d^2}{dr^2}+\frac{\ell^2-1/4}{r^2}.
\]
The \(\ell=0\) solution \(J_0(r)\) at eigenvalue \(1\) has precisely one interior zero. Sturm oscillation therefore makes it the second radial eigenvalue. The second at every \(\ell\ge1\) is at least \(1+\ell^2/b^2\), by the min–max principle. The first radial eigenvalue is strictly increasing with \(\ell\).

To place its transition through \(1\), use the interval \(A=241/100<r<B=865/100\) inside \((a,b)\). For \(\ell=4\) use \(v=r(r-A)(B-r)\) there and extend by zero. Direct polynomial integration gives
\[
 \frac{\int_A^B [(v')^2+63v^2/(4r^2)]\,dr}{\int_A^B v^2\,dr}
                       =\frac{21382431875}{27232069176}<0.786 .
\]
For \(\ell=5\), extending the annular mode by zero to the radius-\(b\) disk bounds its first eigenvalue below by the disk value \((j_{5,1}/b)^2\). One has \(j_{5,1}>8.66>b\). For a fully rational check, put \(T=(8.66)^2/4\). The odd Taylor truncation through degree eleven of
\[
       5!\,(2/x)^5J_5(x)
       =\sum_{n=0}^{\infty}{(-1)^n 5!\over n!(n+5)!}(x^2/4)^n
\]
is a lower bound for \(0\le x^2/4\le T\), by the decreasing alternating tail. On putting \(x^2/4=Tz\), each of its twelve degree-eleven Bernstein coefficients on \(0\le z\le1\) exceeds \(10^{-3}\). The first three \(J_0\) root brackets used here are \((2.4,2.41),(5.51,5.53),(8.65,8.654)\). Their endpoint signs and the Bernstein bounds can be checked with the following exact rational arithmetic.

~~~python
from fractions import Fraction as F
from math import comb, factorial

T = F(866, 100)**2 / 4
c = [(-1)**n * F(factorial(5), factorial(n)*factorial(n+5)) * T**n
     for n in range(12)]
assert all(sum(c[n]*F(comb(i,n), comb(11,n)) for n in range(i+1))
           > F(1, 1000) for i in range(12))

def j0_partial(x, n):
    w = x*x/4
    return sum((-w)**h / factorial(h)**2 for h in range(n+1))

for x, sign in [(F(240,100),1), (F(241,100),-1),
                (F(551,100),-1), (F(553,100),1),
                (F(865,100),1), (F(8654,1000),-1)]:
    assert min(sign*j0_partial(x,n) for n in (23,24)) > 0
~~~

Indeed \(J_0'=-J_1\) and \(J_1(x)\ge(x/2)(1-x^2/8)>0\) on \(0<x\le2.4\), so there is no preceding zero. Beyond \(r=2.4\), consecutive zeros of \(\sqrt r J_0(r)\) are at least \(\pi/\sqrt{1+1/(4(2.4)^2)}\) apart, by the interval Poincaré inequality in its radial equation. This spacing and the stated brackets exclude an extra zero between the listed roots. The Bessel series and conventions agree with [NIST DLMF §10.2](https://dlmf.nist.gov/10.2).

It follows that exactly the first radial state at \(\ell=0,1,2,3,4\) is below \(1\). The positive \(\ell\)'s each contribute a sine and cosine. Every mode at \(\ell\ge5\) is strictly higher. This proves the count and the simple tenth eigenvalue.

For a true three-dimensional torus, conjugating the axisymmetric Laplacian by \(\sqrt{\rho}\) and using the dimensionless coordinates above gives the planar meridian Dirichlet operator
\[
                 -\Delta_{u,v}-\frac{1}{4(kR+u)^2}.
\]
Its energy \(1\) is the physical axisymmetric energy \(k^2\). The potential tends uniformly to zero on a fixed neighborhood of the limiting annulus. A \(C^1\)-small normal graph of each boundary gives a \(C^1\)-small diffeomorphism of annuli by cutoffs in two disjoint collars. The pulled-back energy and mass forms are uniformly close, so the ninth eigenvalue stays below \(1\) and the eleventh above \(1\) when \(kR\) is large and both perturbations are small. At most one real axial state can then have energy \(1\).

If the two tori had the same feedback pattern for axial incidence, uniqueness of the real-gain single-obstacle problem and rotational invariance would make its full total field axisymmetric. In the shell its real and imaginary parts would be two linearly independent real Dirichlet eigenfunctions at energy \(k^2\). Their dependence on any open shell would extend to the whole fluid exterior of the inner wall by real analytic continuation. Every nontrivial real linear combination of the unit plane has a nondecaying standing part at infinity, whereas the outgoing field and the Herglotz transform of the smooth feedback pattern both decay. Thus such dependence is impossible. The shell count excludes the match. On every subfamily of smooth meridians compact in the \(C^{2,\alpha}\) topology in this neighborhood, with fixed rotation radius and with the continuous wall norms taken with smooth area measure, at fixed finite \(\lambda\), continuity makes the strictly positive complex-source continuous residual gap uniform.
