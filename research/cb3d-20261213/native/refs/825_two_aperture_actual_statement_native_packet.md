# Periodic phase-current trajectories for a single incident plane and a smooth sound-soft obstacle

## Statement

For every \(k>0\) and \(d\in S^2\) there exists a bounded \(C^\infty\) solid of revolution \(A\), with connected material, connected wall and connected exterior, such that the true total field
\[
 U=e^{ikd\cdot x}+U^s,\qquad J=\operatorname{Im}(\bar U\nabla U)
\]
has a bounded open solid torus \(T\Subset\mathbb R^3\setminus\bar A\) invariant under \(J\). The core circle consists of regular complex zeros of \(U\). Every other point of \(T\) lies on a periodic, nonstationary trajectory of \(J\). The phase increases by \(2\pi\) on each positive circuit. The same curves are periodic trajectories of \(\nabla\arg U=J/|U|^2\) off the core. The physical solid has genus one.

One may also require \(A\) to be **real analytic** and simultaneously identifiable among all original smooth obstacles by each individual experiment at every positive frequency and every unit incident direction. More precisely, given \(k_*>0,d\in S^2\), a single such \(A\) has the periodic-trajectory property above for both axial illuminations \(e^{ik(\pm d)\cdot x}\) at every \(k\) in an open interval containing \(k_*\). The invariant tori may depend on the frequency and the illumination. All observations in the identifiability assertion use one coefficient-one incident plane and its complete complex far field.

This addresses a necessary condition for a hypothetical strict comparison shell. If \(\bar A\Subset B\) have the same far field, their common-exterior field gives \(U_A=0\) on both walls of \(W=B\setminus\bar A\). Its current is divergence-free, vanishes on both walls, and generates a volume-preserving flow of this bounded invariant shell. Almost every shell point is recurrent by Poincaré recurrence. The current is nonzero almost everywhere. Indeed a real-analytic current vanishing on an open set would force a constant phase on some nonempty open subset and then a vanishing real quadrature on the connected physical exterior, contrary to the incident plane at infinity. The construction below disproves an almost-everywhere escape principle for the actual single-plane field. The tori bounding the constructed periodic flows have nonzero field. The existence of a second sound-soft obstacle remains open.

## Proof

### The two spherical apertures

Use \(k=1,d=e_3\), and write \(S_R=\{|x|=R\}\), \(p_\pm=\pm R e_3\). Fix \(R\) away from the Dirichlet frequencies of the unit-wavenumber interior problem. Two spherical caps \(D_\pm\) of geodesic radius \(\epsilon\) centered at \(p_\pm\) are removed from \(S_R\). Their complement \(\Gamma_\epsilon\) is a closed annular Dirichlet screen. Let \(U_B\) be the outgoing total field of the full solid ball illuminated by \(e^{iz}\), let \(q=\partial_r U_B|_{S_R}\), and set \(q_\pm=q(p_\pm)\). Let \(P_R(x,y)\) be the real interior Helmholtz Dirichlet Poisson kernel, normalized relative to surface measure.

If \(U_\epsilon\) denotes the outgoing total field of the screen, there are positive real numbers \(m_\epsilon\asymp\epsilon^3\) for which
\[
 \frac{U_\epsilon(x)}{m_\epsilon}
   \longrightarrow q_+P_R(x,p_+)+q_-P_R(x,p_-)
       \quad\hbox{in } C^j(K)                                      \tag{1}
\]
for every fixed \(j\) and compact \(K\Subset B_R\). We give the argument because the relative phases of the two coefficients matter.

Write \(T_i,T_e\) for the interior and outgoing exterior Dirichlet-to-Neumann maps on the full sphere, both using differentiation in the increasing radial direction. The common trace \(g\) belongs to the subspace \(X\) of \(H^{1/2}(S_R)\) supported on the closures of the two caps. Testing against arbitrary \(h\in X\), it solves
\[
 \langle (T_i-T_e)g,h\rangle=\int_{S_R}q\,\bar h.
                                                                    \tag{2}
\]
Indeed the interior solution has trace \(g\) and the exterior solution is \(U_B\) plus the outgoing extension of \(g\). Equation (2) matches the two radial derivatives across the openings. The zero trace on the screen and this transmission condition give the Dirichlet screen solution. For a smooth cap the supported space here is the closure of smooth tests inside the cap in the whole-sphere \(H^{1/2}\) norm. The smooth rim curves have zero \(H^1\)-capacity in three dimensions, as follows with logarithmic tubular cutoffs.

Let \(L\) be the same difference at wavenumber zero, with decaying exterior condition. In degree \(\ell\), \(L\) has eigenvalue \((2\ell+1)/R\), so it gives an equivalent \(H^{1/2}\) energy inner product. The difference \(K_0=T_i-T_e-L\) is bounded on \(L^2(S_R)\). In fact its eigenvalues are
\[
 \frac{j_\ell'(R)}{j_\ell(R)}
       -\frac{h_\ell^{(1)\prime}(R)}{h_\ell^{(1)}(R)}
       -\frac{2\ell+1}{R}=O_R(1/\ell).
\]
The derivative recurrence gives
\(j_\ell'/j_\ell=\ell/R-j_{\ell+1}/j_\ell\) and
\(h_\ell'/h_\ell=-(\ell+1)/R+h_{\ell-1}/h_\ell\).
Both adjacent ratios in these remainders are \(O_R(1/\ell)\) by their fixed-argument large-order series. The finitely many other degrees have finite multipliers by the choice of \(R\).

Decompose \(X=X_+\oplus X_-\) by smooth cutoffs separating the two caps. Give the sum the diagonal norm \(\|g\|_*^2=\sum_\pm\langle Lg_\pm,g_\pm\rangle\). For \(f\) supported in either cap, Hölder's inequality and \(H^{1/2}(S_R)\hookrightarrow L^4(S_R)\) give
\[
 \|f\|_2\le C\epsilon^{1/2}\|f\|_{H^{1/2}},\qquad
 \|f\|_1\le C\epsilon^{3/2}\|f\|_{H^{1/2}}.                       \tag{3}
\]
The off-diagonal pairings of \(L\) have smooth kernels on the separated caps. This also follows from \(L=2T_i^0+R^{-1}I\) and the ordinary ball Poisson kernel differentiated away from its diagonal. Thus they cost \(O(\epsilon^3)\) in the diagonal energy norm. The \(K_0\) pairing costs \(O(\epsilon)\) by (3). Consequently the form in (2) differs from the diagonal energy product by an operator of norm \(O(\epsilon)\) in \(X\to X^*\) and has a uniformly bounded inverse for small \(\epsilon\).

On each individual cap let \(w_\pm\in X_\pm\) solve
\(\langle Lw_\pm,h\rangle=\int\bar h\) for \(h\in X_\pm\). These solutions are real, and spherical symmetry gives
\[
 m_\epsilon=\int w_+=\int w_-=\|w_\pm\|_L^2
    =\sup_{f\in X_\pm\setminus\{0\}}
       \frac{|\int f|^2}{\langle Lf,f\rangle}\asymp\epsilon^3.
\]
The upper bound follows from (3). For the lower bound use a fixed nonnegative smooth bump rescaled to the cap. Its integral is of order \(\epsilon^2\), and its squared \(H^{1/2}\) norm is \(O(\epsilon)\) by the two-dimensional fractional seminorm scaling. Smoothness of \(q\) gives \(\sup_{D_\pm}|q-q_\pm|=O(\epsilon)\). The preceding operator estimate in (2) now yields
\[
 \left\|g-q_+w_+-q_-w_-\right\|_*=O(\epsilon^{5/2}).
\]
In particular the total \(L^1\) error is \(O(\epsilon^4)\) and \(\|w_\pm\|_1=O(\epsilon^3)\). In the Poisson representation in the whole ball, the kernel and each prescribed \(x\)-derivative differ from their values at the respective pole by \(O_K(\epsilon)\). This proves (1) with an \(O_{K,j}(\epsilon)\) error after normalization.

## A transverse common zero of the two real kernels

Put \(\mu=z/r\). The north-pole kernel has the expansion
\[
 H_R(r,\mu):=4\pi R^2P_R(x,p_+)
 =\sum_{\ell\ge0}(2\ell+1)\frac{j_\ell(r)}{j_\ell(R)}P_\ell(\mu).
                                                                    \tag{4}
\]
The south-pole expression is \(H_R(r,-\mu)\). Let \(R_0=2\pi\). Only \(j_0(R_0)\) vanishes. For degrees \(1\le\ell\le8\) this follows by the finite recurrence below. For \(\ell\ge9\), use the first two terms of the alternating spherical Bessel series,
\[
 \frac{x^\ell}{(2\ell+1)!!}
 \left(1-\frac{x^2}{2(2\ell+3)}\right)
 \le j_\ell(x)\le \frac{x^\ell}{(2\ell+1)!!},
 \qquad 0<x\le2\pi .
                                                                    \tag{5}
\]
The terms decrease because \( (2\pi)^2<40\) and \(\ell\ge9\). The same bounds hold with slightly increased upper radius in a fixed neighborhood of \(R_0\) if that radius still has square below \(40\).

Near \((R,r)=(2\pi,\pi)\), the expression \(j_0(R)H_R(r,0)\) extends smoothly across \(R=2\pi\) with value \(j_0(r)\). This follows termwise from (5), the ratio \(r/R<1\) staying uniformly below one, and the adjacent-order recurrences for differentiated terms. Since \(j_0'(\pi)\ne0\), there is a smooth radius \(r(R)\) near \(\pi\) with \(H_R(r(R),0)=0\) and \(\partial_r H_R(r(R),0)\ne0\) for nearby nonresonant \(R\). For transversality we need the angular derivative, whose degree-zero term vanishes identically. Its value at the limiting point is
\[
 D=\sum_{\ell\ {\rm odd}}(2\ell+1)
              \frac{j_\ell(\pi)}{j_\ell(2\pi)}P_\ell'(0)<0.        \tag{6}
\]

Here are explicit bounds for (6). In degrees \(1,3,5,7\) the summands belong respectively to \(\{-6\},(-18,-17),(2,3),(-1,0)\). For a reproducible rational check use \(p=314159265358979323846/10^{20}\in(\pi-10^{-20},\pi)\), \(p\le\pi\le p+10^{-20}\), the starting values \(j_0(c\pi)=0\), \(j_1(c\pi)=-(-1)^c/(c\pi)\) for \(c=1,2\), and \(j_{\ell+1}(x)=(2\ell+1)j_\ell(x)/x-j_{\ell-1}(x)\). The derivatives in these degrees are \(1,-3/2,15/8,-35/16\). The same recurrence encloses \(j_\ell(2\pi)\) for \(\ell=1,\ldots,8\) in order in
\[
 (-0.160,-0.159),\ (-0.077,-0.075),\ (0.098,0.100),\
 (0.185,0.187),\ (0.167,0.169),\ (0.107,0.109),\
 (0.054,0.056),\ (0.023,0.025).
\]
The bound on \(\pi\) follows for example from Machin's formula and the alternating series for arctangent. For every odd \(\ell\ge9\), (5) gives
\(0<j_\ell(\pi)/j_\ell(2\pi)\le21\,2^{-\ell}\), and
\(|P_\ell'(0)|=|\ell P_{\ell-1}(0)|\le\ell\).
The absolute tail of (6) is bounded by
\(21\sum_{\ell\ge9,\ {\rm odd}}(2\ell+1)\ell\,2^{-\ell}
=12607/1152<11\).
Together the bounds give \(D<-9\). Continuity therefore gives \(\partial_\mu H_R(r(R),0)\ne0\) for all sufficiently close nonresonant \(R\). The two reflected kernels have respective gradients \((H_r,H_\mu)\) and \((H_r,-H_\mu)\) at their common equatorial zero and hence independent differentials. The change to meridian coordinates \((\rho,z)\) is nonsingular there.

## The actual incident wave supplies independent complex weights

For every positive radius, including interior Dirichlet frequencies, the exterior full-ball conormal has the convergent series
\[
 q(\mu)=\sum_{\ell\ge0}(2\ell+1)i^\ell
                 \frac{-i}{R^2 h_\ell^{(1)}(R)} P_\ell(\mu).
\]
This follows from the spherical Wronskian in the full-ball partial-wave solution. At \(R_0=2\pi\), direct estimates of this **physical** conormal give
\[
 \begin{array}{c|cc}
       &\operatorname{Re}q&\operatorname{Im}q\\ \hline
 p_+ &(0.00817,0.00818)&(-0.07735,-0.07733)\\
 p_- &(0.30015,0.30017)&(-2.03692,-2.03690).
 \end{array}
\]
In particular \(0.0065<\operatorname{Im}(\bar q_+q_-)<0.0067\). The exterior conormal is defined at this radius even though the full-ball *interior* Dirichlet problem is resonant. To verify the bounds, truncate at degree 25 using \(j_0(R_0)=0,\ j_1(R_0)=-1/R_0,\ y_0(R_0)=-1/R_0,\ y_1(R_0)=-1/R_0^2\). The three-term recurrence, performed in the rational intervals specified below, yields \(y_{25}/y_{24}>25/R_0\) with \(y_{24},y_{25}<0\), and \(51/(R_0^2|y_{25}|)<10^{-11}\). Inductively \(y_\ell/y_{\ell-1}\ge\ell/R_0\) for all \(\ell\ge25\) since \(\ell^2\ge R_0^2\). Consequently the upper bounds \((2\ell+1)/(R_0^2|y_\ell|)\) on the moduli of the individual pole terms have successive ratio below \(1/3\) from degree 25 onward. The full tail after degree 25 therefore has modulus below \(10^{-11}\). The rational code at the end of the new proof checks all four displayed bounds and the determinant, including this tail.

By exterior forward continuity in \(R>0\) the determinant stays nonzero in a neighborhood of \(2\pi\). This continuity also follows directly from the fixed-argument large-order Hankel series, uniformly on compact positive radius intervals. Fix any \(R\) sufficiently close to \(2\pi\) and different from it. The preceding Bessel test and continuity in finitely many low degrees show that this full-ball interior problem is nonresonant. The two coefficients in (1) give an invertible real-linear transformation of the two real kernels. In particular, the normalized true screen field converges with its first derivatives to the asserted complex field with transverse meridian zero.

By (1) the screen field, divided by \(m_\epsilon\), has a regular zero in the meridional plane near \((r(R),0)\) for every sufficiently small fixed positive \(\epsilon\). The assertion follows from \(C^1\) stability of a transverse zero in two variables, using a closed small disk on whose boundary the limiting map has nonzero degree and on which the differential is uniformly invertible. Rotational invariance turns the meridian point into a regular zero circle.

## Positive thickness and the periodic trajectories

Fix one of these small openings. The screen can be approximated from outside by nested smooth solids of revolution \(K_h\) shrinking to it. For example use \(r,\mu\) as above, put \(c=\cos(\epsilon/R)\), and define \(\Phi(\mu)=0\) for \(|\mu|\le c\) and \(\Phi(\mu)=\exp(-1/(|\mu|-c))\) for \(|\mu|>c\). Take
\[
               K_h=\{(r-R)^2+\Phi(\mu)\le h^2\}
\]
at small positive \(h\) in the radial neighborhood \(R/2<r<3R/2\). Each level boundary is regular by differentiation in \(r\) except at \(r=R\), where \(\Phi'\ne0\). Choose \(h\) so small that the whole set avoids both polar axes. The meridional cross section is a smooth disk at positive cylindrical radius, so \(K_h\) is a solid torus with connected exterior.

On an enclosing ball impose the exact outgoing Dirichlet-to-Neumann condition on the scattered field. The \(H^1\) spaces of zero extensions from the exteriors of \(K_h\) increase as \(h\downarrow0\), and their union is dense in the corresponding screen space. To see the latter statement, define the Dirichlet screen space by the closure of smooth functions vanishing in a neighborhood of \(\Gamma_\epsilon\), with free outer trace. Each such function vanishes on \(K_h\) for small \(h\). Equivalently the space imposes zero trace on the two faces, since the rim is a smooth curve of zero capacity. The enclosing-ball variational forms on these subspaces have the same bounded coefficients and a common Gårding inequality. If the \(H^1\) norms of the total fields were unbounded, a sequence normalized by its norms would converge weakly in \(H^1\) and strongly in \(L^2\) along a subsequence. Testing first on the dense union gives a homogeneous outgoing screen solution in the weak limit. Exterior Rellich uniqueness and continuation in the connected complement of the perforated sphere give zero; the Gårding inequality contradicts normalization. Applying the same test argument to the bounded physical solutions gives weak \(H^1\) and strong \(L^2\) convergence to the screen field. Interior elliptic regularity gives \(C^j\) convergence on compact subsets disjoint from the screen. Thus sufficiently small positive \(h\) preserves the transverse meridional zero for an actual smooth obstacle \(A=\operatorname{int}K_h\). Uniqueness preserves exact axial symmetry at every stage.

At its zero \((\rho_0,z_0)\), set \(U=u+iv\) and \(\delta=u_\rho v_z-u_zv_\rho\ne0\). In a small meridian disk there is a real stream function \(\psi\) satisfying
\[
 \partial_\rho\psi=\rho J_z,\qquad \partial_z\psi=-\rho J_\rho .
\]
Its compatibility is precisely \(\partial_\rho(\rho J_\rho)+\partial_z(\rho J_z)=0\). At the zero, the meridian differential of \((J_\rho,J_z)\) is \(\delta\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\). Hence \(D^2\psi=\rho_0\delta I\), a definite matrix. By the Morse lemma, small adjacent levels are smooth circles bounding a disk about the zero. The current has no azimuthal component and is nonvanishing and tangent to each such circle. Every trajectory on one of them is periodic. Rotating this disk about the physical axis gives \(T\), whose regular trajectories each enclose exactly one transverse meridian zero. The local degree has absolute value one and \(d(\arg U)(J)=|J|^2/|U|^2>0\), so each positive period gains \(2\pi\). Rotations and Euclidean scaling recover the specified \(k,d\).

The earlier comparison-shell winding argument gives constraints on bounded components of the nonzero set. The torus here is a bounded invariant region of the current with a regular nonzero streamline boundary. The previous physical vortex construction produces closed zero curves under nonsymmetric approximations, which do not supply the meridional first integral used here. The compact Dirichlet-scatterer formulation used for the intermediate screen is also given by Caetano and coauthors. [Comparison-shell winding](./winding-cover-propagating-shell-bands-and-exterior-flux-splitting.md), [closed vortices in a physical single-plane field](./resume-closed-vortices-of-one-physical-soft-body-12.md), and [Caetano et al., *Integral equation methods for acoustic scattering by fractals*](https://arxiv.org/abs/2309.02184).

## One real-analytic reference for a frequency interval and both axial directions

Take the smooth thick solid just constructed at the prescribed \(k_*\), keeping its axis parallel to \(d\). At that frequency the geometry is invariant under reflection through its equatorial plane, so the total field for the other axial incidence is the reflected original field. It too has a regular meridional zero. Choose a small closed positive-radius meridian disk about each indicated zero, lying in the true fluid, on whose boundary that field is nonzero, and on which its two real differentials form an invertible matrix. Each boundary map has nonzero degree.

The \(C^1\) norm of the physical meridian field on these fixed disks depends continuously on a small \(C^2\) deformation of the meridian profile and on \(k\) near \(k_*>0\), for each of the two axial incidences. One proof extends the deformation to an axisymmetric collar diffeomorphism supported away from the disks and an enclosing sphere, with its derivative close to identity. Pulling the variational problem back to the fixed domain makes the coefficients and the incident outer forcing continuous in operator norm. The exact spherical outgoing Dirichlet-to-Neumann map is continuous in \(k>0\) from \(H^{1/2}\) to \(H^{-1/2}\). This follows from its spherical Hankel multipliers and the locally uniform adjacent-degree estimate used above. The unperturbed Dirichlet scattering problem is invertible. Bounded inversion thus gives \(H^1\) continuity, and interior elliptic estimates on slightly larger fluid disks (using fixed three-dimensional neighborhoods) give \(C^1\) continuity there. Smaller disks or smaller parameter neighborhoods retain the same boundary degrees and invertible differentials for both signs. Consequently there are a smooth neighborhood of the meridian and a common open interval about \(k_*\) such that every member has a regular zero for both axial incidences throughout this interval. Rotation symmetry and the stream-function argument give the asserted positive-volume periodic flow for each such experiment.

We use the established analytic toroidal density theorem. For *every* smooth toroidal solid of revolution with a positive-radius disk meridian and every prescribed smooth neighborhood there exists in that neighborhood a single analytic toroidal solid of revolution which is uniquely identified among all original smooth solids, of any topology, by the full complex far field of *each* single incident plane at *each* positive frequency. Its axis may be kept fixed. The complete statement and proof used for this step, and the comparison result for nonaxial incidence, are reproduced below. [Analytic toroidal density theorem](./analytic-toroidal-references-all-positive-frequencies-all-single-planes.md) and [independent native verification of the full theorem](./analytic-toroidal-all-frequencies-all-single-planes-full-chain-review-01/verification.json).

Choose its reference in the open meridian neighborhood obtained above. This one real-analytic body has the required recurrence for both axial signs through the prescribed frequency and the stated uniqueness for all single-plane experiments. Its meridian need not retain equatorial reflection symmetry after the choice. The two separate open conditions already preserved the two original transverse zeros.

## Rational verification of the kernel and conormal bounds

This stand-alone Python 3 code uses exact rational arithmetic and rounds every elementary interval endpoint outward. The analytic bounds in the main text cover all degrees beyond its two finite recurrences.

```python
from fractions import Fraction as Q
D = 10**38
class I:
    def __init__(self, a, b=None):
        a, b = Q(a), Q(a if b is None else b)
        self.a, self.b = Q((a*D)//1,D), Q(-((-b*D)//1),D)
    @staticmethod
    def c(x): return x if isinstance(x,I) else I(x)
    def __neg__(s): return I(-s.b,-s.a)
    def __add__(s,t):
        t=I.c(t); return I(s.a+t.a,s.b+t.b)
    __radd__=__add__
    def __sub__(s,t): return s+-I.c(t)
    def __mul__(s,t):
        t=I.c(t); w=[u*v for u in (s.a,s.b) for v in (t.a,t.b)]
        return I(min(w),max(w))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=I.c(t); assert t.a*t.b>0
        return s*I(1/t.b,1/t.a)
    def __rtruediv__(s,t): return I.c(t)/s
def ai(q,n):
    a=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    b=a+Q((-1)**n,(2*n+1)*q**(2*n+1))
    return I(min(a,b),max(a,b))
pi=16*ai(5,40)-4*ai(239,14)
R=2*pi
def rec(x,v0,v1,L):
    a=[I.c(v0),I.c(v1)]
    for l in range(1,L): a.append((2*l+1)*a[l]/x-a[l-1])
    return a
def bounds(x,a,b):
    assert Q(a)<x.a and x.b<Q(b),(float(x.a),float(x.b),a,b)
p=rec(pi,0,1/pi,7)
j=rec(R,0,-1/R,25)
y=rec(R,-1/R,-1/(R*R),25)
for l,lo,hi in [(1,'-.160','-.159'),(2,'-.077','-.075'),(3,'.098','.100'),
               (4,'.185','.187'),(5,'.167','.169'),(6,'.107','.109'),
               (7,'.054','.056'),(8,'.023','.025')]:
    bounds(j[l],lo,hi)
for l,d,lo,hi in [(3,Q(-3,2),-18,-17),(5,Q(15,8),2,3),(7,Q(-35,16),-1,0)]:
    bounds((2*l+1)*d*p[l]/j[l],lo,hi)
assert (y[25]/y[24]-25/R).a>0
bounds(51/(R*R*(-y[25])),0,'1e-11')
qp=[I(0),I(0)]
qm=[I(0),I(0)]
for l in range(26):
    g=(2*l+1)/(R*R*(j[l]*j[l]+y[l]*y[l]))
    a,b=-g*y[l],-g*j[l]
    for _ in range(l%4): a,b=-b,a
    for n,v in enumerate((a,b)):
        qp[n]=qp[n]+v
        qm[n]=qm[n]+(-1)**l*v
tail=I(Q(-1,10**11),Q(1,10**11))
qp=[v+tail for v in qp]
qm=[v+tail for v in qm]
for v,lo,hi in zip(qp+qm,['.00817','-.07735','.30015','-2.03692'],
                       ['.00818','-.07733','.30017','-2.03690']):
    bounds(v,lo,hi)
det=qp[0]*qm[1]-qp[1]*qm[0]
bounds(det,'.0065','.0067')
print('two-kernel and physical conormal inequalities passed')
```

---

## Retained all-frequency analytic toroidal density theorem

# Real analytic toroidal obstacles identified among all smooth obstacles for every frequency and every single plane at once

## Statement

Let \(D_*\) be any smooth bounded three-dimensional solid of revolution with connected material and complete connected smooth one-sided embedded boundary, whose meridian is a regular simple closed curve lying at positive distance from the axis and bounding its solid section. In every prescribed smooth neighborhood of this solid there are real analytic toroidal profiles with the following property: for every \(k>0\) and every unit direction \(d\), the full complex far field at just that one experiment for the plane \(e^{ikd\cdot x}\) uniquely identifies the single fixed solid among all original smooth CB obstacles. The competing material, boundary and own exterior are connected and can have any allowed topology. The chosen analytic profile is independent of both frequency and direction. More precisely a residual set in a complete fixed-width analytic parametrization chart constructed below has this property. This is a reference-shape theorem. General smooth-reference uniqueness is open.

## Proof

Choose a regular real analytic counterclockwise approximating profile \(f_*(e^{i\theta})\) by truncating the Fourier series in an arclength parametrization of the given smooth meridian. The complex number \(f=r+iz\) records the two real meridian coordinates. Real and imaginary parts on the circle are the actual real coordinates; Laurent coefficients are freely complex. Choose \(r_0<1<R\), \(R>1/r_0\), close enough to one that \(f_*\) is holomorphic and univalent through the closed annulus \(r_0\le |w|\le R\), with positive real part and nonzero derivative. Let \(X\) be the completion of complex Laurent polynomials in the \(C^m\) norm on that closed annulus, for a fixed integer \(m\ge3\), viewed as a real Banach space. Take the analytic approximant to be a trigonometric polynomial so it belongs to this space. In a sufficiently small open ball \(\mathcal B\) about it all profiles are regular \(C^m\) embeddings of the annulus, holomorphic in its interior, with the same orientation and positive real part. Indeed small \(C^1\) perturbations preserve regular injective maps on the compact collar, by local inverse estimates and compact separation away from the diagonal. Every unit-circle profile is real analytic and defines a legitimate rotational torus \(D_f\) of the original isotopy type. For the given smooth neighborhood one may choose the approximation first and then reduce the Banach ball: all derivatives on the unit circle are bounded by the uniform annular norm times Cauchy constants of the fixed interior circle.

For a residual set of \(\mathcal B\), the parametrization of the inner circle \(w=r_0e^{i\theta}\) has no open arc where its \(m\)-th angular derivative is Lipschitz. To see this, for each closed rational subarc of positive length and each integer bound exclude the closed condition that this Lipschitz seminorm is at most the bound. Starting arbitrarily close to any test profile, approximate by a Laurent polynomial. To it add \(\varepsilon N^{-m}(r_0/w)^N\), with \(\varepsilon>0\) as small as needed and \(N\) arbitrarily large. Its \(C^m\) norm on the closed annulus is at most \(C_m\varepsilon\); the \(m\)-th angular derivative on the inner circle has oscillations of magnitude \(2\varepsilon\) on intervals of length \(\pi/N\), which violate the test after accounting for the bounded Lipschitz constant of the polynomial. Hence these closed sets have empty interior. In particular \(f\) has a natural boundary along the inner circle. Its image curve cannot itself be smooth on any open arc there: on the physical image of the annulus the harmonic function \(u(z)=\log(|f^{-1}(z)|/r_0)\) is positive with constant zero value on its inner boundary. On any smooth open subarc local smooth harmonic Dirichlet regularity makes \(u\) smooth up to it, with nonzero normal derivative by Hopf; the local harmonic conjugate is smooth up to it by the Cauchy–Riemann equations. Therefore the holomorphic coordinate \(f^{-1}\), locally \(r_0\exp(u+i\tilde u)\) up to a constant phase, would have a smooth regular inverse up to that arc, a contradiction. The closed inner solid \(K_f\) obtained by filling and rotating this Jordan curve thus fails to be the closure of a smooth original obstacle. Appendix A proves for each such \(f\), for every axial experiment, that the physical total continues on the whole complement of \(K_f\), with actual singularities at every point of its boundary. Every matching smooth realizer \(C\) contains \(K_f\) in its **closed** material.

We next establish for a residual set of the *same* ball that under both axial waves the continued meridian total has no common zero arc in the open collar \(f(r_0<|w|<1)\), simultaneously for all \(k>0\). Natural boundary is not required in establishing these open dense tests. Take two distinct parallel lines, horizontal or vertical with distinct rational transverse coordinates in the positive-radius half-plane. The receiver points have coordinates \(x_i=b_i+t_i e\) in this physical meridian. For a given integer \(j\) restrict \(k\in[1/j,j]\), \(|t_i|\le j\) and each receiver to points of the *open* physical interior collar at distance at least \(1/j\) from its two boundary curves. For the chosen sign of the incident plane require that \(F=(U^{\rm cont}(x_1),U^{\rm cont}(x_2))\) be nonzero throughout this compact configuration set. Here all values are at fixed real spatial receivers, and the configuration parameters \((k,t_1,t_2)\) have dimension three.

These tests are open. To be explicit about continuity of the evaluations, near any compact interior test the inverse meridian parameters stay in a smaller closed subannulus, and the local reflected products from Appendix A can be taken with room on all edges. On the unit profile the real exterior Dirichlet problem has continuous dependence, also for complex parametrized profiles sufficiently close to the real base by a fixed-domain collar pullback and bounded inverse perturbation. To obtain a common initial analytic conormal strip one can shift the real tangential parametrization \(\theta\mapsto\theta+\sigma\) by real small \(\sigma\). The pulled-back conormal is exactly the physical conormal composed with that shift. The shifted Cartesian profile vector and all coefficients extend holomorphically for small complex \(\sigma\), uniformly for converging profiles by the fixed original Banach width about the unit circle. Invertibility on the fixed real hull gives the same extension for the conormal and its finite boundary norms. The analytic noncharacteristic Cauchy problem with that conormal and zero trace supplies an actual common starting collar, with continuous dependence on these analytic data (convergent Cauchy series on a smaller collar). Green representation there and the uniformly convergent Goursat integrals of Appendix A give the claimed continuity at each test. The same argument gives smooth dependence on real finite-dimensional profile changes, \(k\), and the receiver locations. Compactness deals with the change of the test sets. No regularity estimates at \(|w|=r_0\) for the physical waves are used.

At a base profile and each compact configuration, Appendix B proves that Laurent-polynomial perturbations span all four real first-derivative outputs for the two interior points. Choose finitely many directions by compactness, giving full rank on the enlarged base compact with distance at least \(1/(2j)\). Use all of them as a single finite-dimensional real family \(a\) of Laurent-polynomial perturbations inside the ball. Small \(a\) retain the rank on an open neighborhood of this compact, and all configurations of the new test at \(1/j\) belong to this enlarged region, by embedding and compact clearance. Where rank in \(a\) is four, the zero locus in \((a,k,t_1,t_2)\) has dimension \(\dim(a)-1\). Its local projections to \(a\) have Lebesgue measure zero, using countably many smooth charts. Thus arbitrarily small \(a\) avoid the compact test. Intersection over both signs, the rational line pairs and \(j\) excludes every regular zero arc in the collar: a subarc projects onto an interval transverse to one coordinate family and meets two such lines.

For the true exterior meridian use the same compact tests on exterior receivers separated from the wall and axis. Appendix C proves density using the meridian shape Hessian for smooth rotational normal controls. The tests also give density and openness in the present Banach chart, a point which does not follow simply by restriction from a smooth residual set. Each of the finitely many normal vector controls at a base selected for a nonzero first derivative or a nonsingular second-derivative minor can be approximated as Cartesian vector displacements along the physical circle in any prescribed finite smooth norm by complex Laurent polynomials. The exterior evaluation and its first two shape derivatives depend continuously in these norms by forward regularity for straight profile displacements, polarizing the Hessian in the chosen finite directions. For a pure normal vector the straight Cartesian family is exactly the normal graph family used in the computation. For sufficiently close polynomial approximants all nonzero first-derivative tests or Hessian minors remain nonzero on the required neighborhoods of the base configuration and unit covector. Compactness allows finitely many of the tests; equivalently first choose a finite cover with strictly positive margins, then approximate the selected controls together. These finitely many polynomials belong to the fixed-width Banach space even if their norms there are large, so their scalar coefficients can be taken arbitrarily small there. The dimension argument for avoiding loss of rank and simultaneous zeros in Appendix C is unchanged. The resulting residual set has no regular zero arc at any axial experiment in the genuine exterior meridian either.

Intersect the three residual sets in \(\mathcal B\). For any axial experiment the real analytic meridian total on the complement of \(K_f\) has locally discrete zeros off the unit wall in the positive-radius meridian. This follows from real analytic stratification in the plane and exclusion of regular zero arcs; there is no two-dimensional zero component by unique continuation. For any matching original realizer \(C\), \(K_f\subset\overline C\) by Appendix A. Its actual total on its connected exterior equals the constructed continued field there by Rellich and continuation, so the latter vanishes on every open piece of \(\partial C\) outside \(K_f\). If such a piece lies off the wall of \(D_f\), it contains a positive-radius subpatch (the axis alone cannot contain a wall patch). A discrete meridian zero set rotates locally into at most a locally finite collection of circular arcs, which cannot contain a two-dimensional smooth surface patch. Consequently
\[
                   \partial C\ \subset\ K_f\ \cup\ \partial D_f .
\]
The two closed sets are positively separated. Since the whole wall of \(C\) is connected, it lies in one of them. In the first case \(C\) has no boundary in the connected exterior of \(K_f\); since \(C\) is bounded it is absent there. Containment of \(K_f\) in \(\overline C\) would then give equality \(\overline C=K_f\), excluded by the rough inner curve. In the second case compact embedded walls of the same dimension, one contained in the other, coincide by the local submanifold theorem and connectedness. Their bounded one-sided materials then coincide. This proves uniqueness at all axial \(k\) against every original competitor. At nonaxial incidence use the independently verified original comparison for any smooth rotational reference against arbitrary smooth competitors (nonaxial-body-of-revolution-singleton.md, Rethlas 20261129T093242Z_511638d98218). All assertions concern equality of the complete complex column for the same single prescribed unit plane. No second incident direction or frequency is required in any comparison.


### Appendix A. The exact axial continuation core



Use the original coefficient-one axial plane at an arbitrary prescribed \(k>0\) and its full complex FF4 on an original material of revolution \(D\). Suppose the positive-radius meridian of its wall is \(f(|w|=1)\). The holomorphic map \(f\) is embedded with nonzero derivative on a collar \(r_0<|w|<r_0^{-1}+\eta\), extends as a regular \(C^2\) embedding on the inner edge, and the closed collar from \(r_0\) to \(r_0^{-1}\) lies in the positive-radius half-plane. All its circles are oriented counterclockwise about the filled section, with the circles of radius \(t<1\) inside the unit wall. No open arc of \(|w|=r_0\) admits holomorphic continuation of \(f\). Let \(K\) be the closed solid obtained by rotating the filled inner Jordan region \(f(|w|=r_0)\), meaning the curve together with its bounded inside. Use \(u=r+iz\) in the meridian.

The set reachable from infinity by real analytic continuation through real Helmholtz germs of the **measured total field**, including through zeros, is exactly \(\mathbb R^3\setminus K\). The continuation there is single-valued. At every individual point of \(\partial K\) even local analytic extension of the genuine nearby exterior branch fails. In particular this generally nonconvex \(K\) is determined by one experiment. The answer is the same for every positive frequency and either axial incidence, measured separately. Every original smooth competitor with the same datum contains \(K\) in its closed material, including competitors intersecting the wall of \(D\). More generally the filled hull of every compact equivalent source contains \(K\); the filled hull is the complement of the unbounded component of its complement. Smooth equivalent volume sources exist in every neighborhood of \(K\), and the minimal convex scattering support in the sense of arbitrarily small carrier neighborhoods is exactly \(\operatorname{conv} K\).

These hypotheses can be achieved in every smooth neighborhood of a positive-radius smooth meridian torus. Take an analytic regular, counterclockwise parametrization approximating that meridian by Fourier truncation. Its holomorphic extension is univalent on a two-sided collar. Choose \(r_0\) sufficiently close to one and add \(i\varepsilon\sum_{j\ge1}2^{-3j}(r_0/w)^{2^j}\). The sum converges through the required first two derivatives up to the inner circle, and on the unit circle an arbitrarily small \(\varepsilon>0\) controls any prescribed finite number of derivatives. Embedding, sides and positive radius persist. The third Euler derivative diverges radially at every dyadic root angle on the inner circle since the tail terms have a common phase and their moduli sum to infinity at the limit. The original wall at \(|w|=1\) remains analytic.

#### Argument

Write \(\alpha=r+iz,\ \beta=r-iz\) as independent complex variables, \(f^\#(u)=\overline{f(\bar u)}\). For the actual axisymmetric total put \(\psi=\sqrt r\,U_D\) off the axis. Direct differentiation gives
\[
 \psi_{\alpha\beta}=-\tfrac14(k^2+(\alpha+\beta)^{-2})\psi .
\]
The physical solution extends into a real collar of the analytic wall by analytic elliptic Dirichlet boundary regularity, analytic Cauchy continuation and compactness. It is single-valued there by Cauchy uniqueness. Choose \(t_0<1\) close enough to one that the artificial torus \(f(|w|=t_0)\) lies in this collar. The actual continued scattered field outside this smaller torus is represented by its ordinary outgoing Green single and double layers there, with its rotation-invariant smooth Cauchy densities. Roots initially have the positive physical determination.

We recall precisely the continuation of an angular period that will be used twice. For a compact rotation-invariant source set with positive source radii \(r'\) and heights \(z'\), the squared target-source distance with source azimuth \(\zeta=e^{i\phi}\) is
\[
 Q=r^2+(z-z')^2+r'^2-rr'(\zeta+\zeta^{-1}).
\]
When \(r\ne0\), its two roots in \(\mathbb C^*\) are distinct if \(\alpha\) and \(\bar\beta\) avoid both signed sets \(\{\pm r'+iz'\}\). Along any compact path satisfying these conditions the physical unit circle and the square root on it can be transported together. For a fixed real source parameter subdivide the path into pieces with small displacements of the two roots in mutually disjoint disks away from zero and infinity. Isotopies supported in these disks transport the contour; lifting its homotopy preserves the closed initial loop on the square-root cover. On a sufficiently small neighborhood of that source parameter the same contour homotopy works by uniform separation from the roots. A finite cover of the source parameter set and a partition of unity suffice for integration. At each target along the path a contour may be fixed locally and the root and integrand varied holomorphically on a target bidisk. Green source derivatives for the double layer are accommodated by differentiating the free kernel prior to period integration, giving the same branch locus. The local holomorphic periods agree under adjacent contour deformations by Cauchy's theorem on the cover. This proves continuation along each indicated path; on simply connected product rectangles it is single-valued by monodromy. We use no analyticity of real source densities in meridian variables.

Fix \(\theta\) and \(0<L<-\log r_0\). Set
\[
 \alpha=f(e^{i\theta+x}),\qquad \beta=f^\#(e^{-i\theta+y}).
\]
Take complex rectangles about \([-L,L]\) in the \(x,y\) planes, slightly enlarged at the ends and symmetric under negation and conjugation. Their transverse widths can be small. The paired \(\alpha,\bar\beta\) have positive real part throughout these rectangles by compactness, so \(r=(\alpha+\beta)/2\) has positive real part. The equation becomes \(P_{xy}=W(x,y)P\) for the pulled back \(\psi\), where \(W\) is the preceding coefficient times \(\alpha_x\beta_y\), holomorphic on the entire product. On the initial subrectangles \(\Re x,\Re y>-\delta\), with \(e^{-\delta}>t_0\), the source coordinates are avoided on both signed copies: the two image points lie on circles of the embedded collar strictly outside the artificial source circle. The angular-period result and the analytic incident plane give the actual physical holomorphic germ throughout that initial product. Its zero wall is \(P(x,-x)=0\) near zero, first for imaginary \(x\) by the real trace and then by holomorphic identity.

For completeness we solve the reflection problem to *the whole prescribed depth* \(L\). Write \(a(x)=P(x,0)\), \(b(y)=P(0,y)\), initially known across zero and up to the positive endpoints. For \(u\) in the positive half of the rectangle recover \(b(-u)\) from \(a\) by the square integral equation
\[
 T(r,s)=a(ru)-a(su)
       -u^2\int_s^r\int_0^s W(vu,-tu)\,T(v,t)\,dt\,dv,\qquad 0\le r,s\le1.
\]
For small \(u\) this is integration of the mixed derivative for \(P(ru,-su)\), using its known diagonal zero. The iterated operator has norm at most \(M^j/j!\) on every compact parameter set, since the inner time variables are ordered and the signed outer integrations have length at most one. Its Neumann series defines \(T\) holomorphically in \(u\). Set \(b(-u)=T(0,1)\) and analogously recover \(a(-u)\) by interchanging \(x,y\) and transposing \(W\). Agreement on initial connected overlaps follows by the identity theorem from zero. Both characteristic data now extend across their rectangles. The ordinary rectangular Goursat integral equation with data \(a(x)+b(y)\) and operator \(\int_0^x\int_0^y WP\) converges by the bound \((M'|xy|)^j/(j!)^2\). It recovers \(P\) on the full product and agrees with the physical initial product. In particular \(x=y=\log t\), for \(e^{-L}<t<1\), yields the real physical continuation into the annulus. Local sectors in \(\theta\) agree: small changes of angle correspond to opposite imaginary shifts in the two rectangle variables, and the overlapping radial strips connect to the initial near-wall strip, where both branches coincide. Finite covers, periodicity of the initial data, and exhaustion by \(L<-\log r_0\) glue these true local solutions to a single Helmholtz field on the whole complement of \(K\). Off the original annulus it is the original physical exterior solution. The axis is already in that exterior for a meridian torus.

Suppose this continuation extended across a point of \(\partial K\), at angle parameter \(\theta\) on its meridian. Rotate the extension to obtain it in a tube about that real azimuthal orbit. Locally the patches agree by continuation from their exterior collar; one can take a single meridian disk and lift using axial invariance, which holds there by analytic uniqueness. Write \(s\) for the continued scattered branch. Multiply it by a smooth rotational cutoff which is one outside \(D\) and on a neighborhood of the entire radial arc \(f(t e^{i\theta})\), \(r_0\le t\le1\), and its rotations, and is zero on a neighborhood of the remaining singular region. More explicitly the compact complement of the extended open domain lies in \(K\) and is disjoint from the compact radial orbit strip including its endpoint. Choose the support of \(1-\chi\) in \(D\), with \(\chi=0\) near that compact complement and \(\chi=1\) near the radial strip and off a compact positive-radius neighborhood of \(K\) in \(D\). A smooth cutoff with these separated closed sets is obtained by partitions of unity and rotational averaging. Then \(\chi s\), extended by zero through the excluded set, is outgoing and has a smooth compact volume source supported in \(D\), avoiding this actual arc, with positive source radii. It represents the same far field; in a neighborhood of the whole original wall it is the same physical scattered field. The uniform real Green convolution with this source is exact by outgoing uniqueness.

Use the paired path
\[
 \alpha=f(t e^{i\theta}),\qquad
 \beta=f^\#(1/(t e^{i\theta})),\qquad 1\ge t\ge r_0 .
\]
The first physical meridian point misses the compact source by the cutoff, and \(\bar\beta=f(t^{-1}e^{i\theta})\) is outside \(D\) or on its boundary. Both have positive radius and avoid the signed source mirrors; the complex \(r\) has positive real part. The angular period of the *actual* volume source transports the scattered germ along this entire path, including its last point. Adding the plane gives a holomorphic germ \(\Psi(\alpha,\beta)\) on a bidisk about the last target; it is a nonzero germ because near the starting real wall the physical total is not identically zero, and a chain of analytic continuations preserves this fact.

Write \(w_*=r_0e^{i\theta}\), \(h(w)=f^\#(1/w)\). On the initial unit-circle arc the physical zero trace gives \(\Psi(f(w),h(w))=0\), first in the starting germ and then in an open \(w\)-neighborhood by holomorphic identity. Continue this identity along the paired path for \(t>r_0\). The last bidisk, continuity of \(f\) up to the circle and regularity of \(h\) put an entire connected one-sided cap about \(w_*\) in this terminal bidisk. On an open subset of the cap the identity already holds by the path transport, hence it holds throughout. The germ \(G(w,v)=\Psi(v,h(w))\) at \((w_*,f(w_*))\) is nonzero since \(h'(w_*)\ne0\) on the reciprocal circle. Divide out any common power of \(w-w_*\) in the germ to make the fiber at \(w_*\) not identically zero. Continuity still gives a zero at \(v=f(w_*)\). Weierstrass preparation gives a monic polynomial in \(v\) with holomorphic coefficients in \(w\) vanishing on the one-sided graph. Over meromorphic coefficient germs take its square-free part. Poles and discriminant zeros form a discrete exceptional set; away from it the roots are the same and simple. At a nearby nonexceptional point on the inner circle the continuous value of \(f\) selects a root. The implicit function theorem extends \(f\) across an open subarc there, contradicting the natural boundary. Thus no selected orbit admits extension.

Any path of real Helmholtz germs starting in the far zone and entering \(K\) must hit its boundary first. Before this contact the branch agrees with the single-valued continuation constructed on the complement, by uniqueness along each initial path segment. A germ at first contact would agree on the whole local exterior side after shrinking the ball, since that side is connected for a \(C^2\) boundary and the germs agree on a nonempty open subset. This is the forbidden extension. Consequently the reachable set, specified completely by the far-field germ and the given plane, is precisely the claimed complement. Every genuine competitor and every compact equivalent source permits true real continuation throughout its own unbounded fluid; for the obstacle this is the entire own exterior by hypothesis. The containment conclusions follow immediately. Conversely, cutting off the continued scattered field near \(K\) inside any prescribed neighborhood gives a smooth compact volume source there. Every enclosing closed convex carrier with sources in all its neighborhoods contains \(K\) by applying the preceding containment to arbitrarily small convex neighborhoods, whose complements are connected. The sources constructed above suffice for every neighborhood of its convex hull. This proves the asserted minimal convex carrier and the theorem.


### Appendix B. Independent interior real controls



Consider a regular analytic toroidal profile \(f\) as in exact-real-continuation-core-for-analytic-rotational-meridians.md, embedded on a positive-radius two-sided annulus including \(e^{-s}<|w|<e^s\), \(s>0\). The natural-boundary hypothesis is not needed in this lemma. Let the exterior total \(U=e^{\pm ikz}+\mathrm{outgoing}\), \(k>0\), vanish on its wall \(f(S^1)\). Use its real analytic continuation into the collar. For any finite list of distinct positive-radius interior meridian receivers \(x_i=f(w_i)\), \(e^{-s}<|w_i|<1\), the derivative of the complex values of this continued physical total at the **fixed spatial receivers** under real analytic profile movements is surjective as a real map to \(\mathbb C^m\). Laurent-polynomial perturbations of the complex-valued parametrization \(f\) on \(S^1\) suffice. The parameter is a real shape movement; a complex value of a vector displacement just records its two real Cartesian coordinates.

#### Argument

We first collect the continuation and continuity facts used to evaluate interior derivatives. Write \(P[g]\) for the outgoing solution with boundary value \(g(\theta)\) on the wall. For \(0<L<s\), analytic data in a strip wider than \(|\log |w||\le L\) give continuation to the exterior augmented by \(f(e^{-L}<|w|\le1)\). In the integral construction for the axial total in exact-real-continuation-core-for-analytic-rotational-meridians.md replace the zero diagonal in the reflected Goursat square by its prescribed holomorphic boundary value \(\Gamma(x)=\sqrt{(\alpha(x)+\beta(-x))/2}\,g(e^{i\theta+x})\). Thus the square equation has the additional summand \(\Gamma(s_1 u)\), where \(s_1\) is its second integration parameter. Interchange the variables for the other characteristic trace, using \(\Gamma(-s_1u)\). The last rectangular integration uses subtraction of the common corner value. The local starting product comes from the actual solution through an analytic real wall collar by analytic Dirichlet boundary regularity, followed by its Green representation on a slightly smaller torus and angular contour transport. The same construction shows that its physical conormal continued along the complex wall parameter is holomorphic on every smaller strip when the original Dirichlet data are zero. All coefficients and the square roots are regular on the thin rectangles along real log-radial segments because the paired radii have positive real parts. Local sectors agree by continuation from the exterior on overlaps.

These linear continuations into the open augmented exterior are continuous from the Banach space of boundary functions holomorphic and continuous on a slightly wider closed strip, with its uniform norm, to the local smooth topology. Indeed their graph is closed: a convergent sequence of data and convergent local solutions has the usual outgoing Poisson limit in the true exterior by forward continuity (Cauchy estimates on the wall control each finite norm). The two candidate limits therefore agree throughout the connected augmented exterior. Apply the closed graph theorem using the Fréchet space of smooth functions on this open region. A second continuous linear operator, for real smooth boundary data \(g\), is the continuation of \(\Im P[g]\) to this whole collar. It has zero physical Dirichlet trace. Its exterior incoming part can be supplied by an entire Herglotz wave with smooth far density determined by \(P[g]\): for smooth \(g\), the usual difference of an outgoing solution and its conjugate has smooth incoming amplitude, canceled by the incoming part of an entire Herglotz integral, leaving an outgoing solution by the spherical expansion. Both the incident Herglotz part and the outgoing part have the required layer-plus-entire representation on the smaller torus after analytic homogeneous Dirichlet continuation. Thus the zero-diagonal proof applies for each \(g\). The same closed graph reasoning gives continuity from real \(C^\infty(S^1)\); this map can be complexified linearly for testing analytic parameter dependence.

For a real wall displacement of normal speed \(h\), the Eulerian derivative at a fixed receiver is \(-P[hq]\), with \(q=\partial_\nu U\). In the exterior this is differentiation of the actual zero trace. For analytic finite-dimensional shape families the identity continues to the interior receiver by uniqueness. We spell out dependence needed here. On a small neighborhood of the base the real Dirichlet problem pulled back to a fixed exterior is smoothly invertible, and its coefficients are analytic in a wall collar under analytic profile perturbations. Uniform analytic estimates there for the homogeneous boundary problem, on reducing the initial collar width, give uniform analyticity of the real physical fields through that collar, also for each fixed finite number of parameter derivatives (equivalently use analytic pullback in the tangential variable, obtain the analytic conormal by boundary regularity and solve the analytic Cauchy problem). For analytic profiles in finitely many analytic parameters the coefficients and solutions depend holomorphically on small complex parameter variations of the fixed-domain problem by bounded operator inversion. Tangential reparametrization in a small complex strip followed by this same inversion on the fixed real hull gives joint analytic conormal traces for real spatial parameter and shape parameters. The analytic boundary Cauchy problem then supplies the initial collar uniformly. At any interior test point strictly inside the two-sided collar the angular period transport using that initial collar and the remaining convergent Volterra integrals are locally uniform in the parameters; admissible small contours in the source azimuth can be fixed locally. The resulting locally analytic dependence survives inversion of the regular physical coordinate chart at the fixed receiver. This justifies differentiation of the interior values. The preceding linear continuity also shows: if a covector annihilates the derivatives for all Laurent-polynomial movements, it annihilates \(h\mapsto (P[hq](x_i))\) for any real-on-the-circle \(h\) holomorphic on a closed strip strictly wider than all the receivers' depths. Approximate the planar vector \(n(w)h(w)\), \(n\) the analytic unit normal, by Laurent-polynomial complex vector displacements on a slightly narrower strip, still wider than all the depths. Projection of the real displacement to the real unit normal uses the reflected holomorphic conjugate off the real circle and preserves convergence there.

To distinguish radial depths we may precompose the profile with the inverse of a small holomorphic automorphism of the unit disk. Such automorphisms commute with reflection \(w\mapsto1/\bar w\). The receivers can all be made to have distinct moduli: in \(\zeta=(w-a)/(1-\bar a w)\), any pair of distinct equal-modulus nonzero \(w\)'s has different first derivatives of \(\log|\zeta|\) in a suitable real direction of \(a\), because \((1-|w|^2)/w\) is different. Exclude finitely many conditions. The prescribed receiver depths and all compact comparison strips remain strictly inside the old collar under a sufficiently small change, possibly narrowing the old collar first. Analytic normal speeds in the new parameter needed below can be approximated by old Laurent polynomials on a neighborhood of the **new** closed subannulus: explicitly approximate in the new variable first, then approximate each rational composition of a fixed new Laurent polynomial and the disk automorphism by its old Laurent series on the old collar, choosing the small Möbius poles/zeros outside that old closed annulus. For normal vector displacements use the same two-stage approximation applied to the new normal times the speed. No density assumption outside the receiver collar is needed.

Suppose \(\Re\sum_i\lambda_i P[hq](x_i)=0\) for all those real controls. Discard zero weights and choose the receiver \(x\) of greatest depth \(L=-\log|w_x|\), coefficient \(\lambda\ne0\); other depths are strictly smaller. In signed meridian coordinates write \(a=f(w_x)\), with \(\Re a>0\), and \(b=f^\#(1/w_x)\). Thus \(b\ne\bar a\). Set \(q_0=\Re(\lambda q)\), \(q_1=\Im(\lambda q)\) on the real wall, extending by reflected conjugation to the complex strip. The real analytic \(q_0\) is not identically zero: the corresponding true real quadrature of \(U\) would have zero Cauchy data and hence vanish in the exterior, impossible for a nonzero real quadrature of the single plane plus a decaying wave. Choose a closed strip of depth \(L+\epsilon<s\) with no zeros of \(q_0\) strictly between depths \(L\) and \(L+\epsilon\) on either side. Zeros of \(q_0\) there form a finite conjugate-paired list with multiplicities. Here conjugation on wall parameters means \(w\mapsto1/\bar w\).

Let \(y\) move on the real meridian near \(x\) on the strictly deeper side. Let \(G(z,y)\) be the uniform probability azimuthal ring mean of \(\cos(k|z-Y|)/(4\pi |z-Y|)\), where \(Y\) runs over the orbit of \(y\). Its real wall trace \(g_y\) is holomorphic on some closed strip of depth strictly greater than \(L\) (depending on \(y\)): its first possible positive-radius source collisions occur when \(f(w)=y\) or \(f(1/\bar w)=y\). Within the embedded strip this occurs only at the deeper parameter of \(y\) and its reciprocal; the negative meridian and zero complex radius are avoided on the angular wall graph because \(\Re f(w)>0\) and \(\Re f(1/\bar w)>0\). Transport of the physical periods about the wall and their periodicity follow from continuation along the radial parameter and homotopy to the physical unit circle. Choose a real-linear Hermite interpolation \(H\) by Laurent polynomials matching the prescribed jets at every zero of \(q_0\) through multiplicity minus one. Ordinary finite Hermite interpolation followed by symmetrizing with the reflected conjugate works for reflected-real data. Use angular log derivatives or equivalent local derivatives consistently. Then
\[
 h_y=(g_y-Hg_y)/q_0
\]
is an available real control in the above density sense, since the divided zeros are removable on a strip wider than \(L\).

We give precisely the resulting identity as a function of the real source parameter \(y\) approaching \(x\). All coefficients multiplying the finite interpolation jets are constants independent of \(y\). At the deepest receiver the real evaluation is
\[
 \Re P[g_y](x)-\Re P[Hg_y](x)-\Im P[q_1h_y](x).
\]
The middle term is a linear combination of the finitely many jets since the polynomial basis has continued Poisson solutions. In the last term the operator is continuous on the **real smooth wall** data, with no complex width needed. For the other receivers the corresponding operators are continuous on a shallower strip. Choose such a closed strip strictly deeper than the other receivers (or a small strip if there are none), with depth \(<L\) and no zeros on its limiting circles. Interpolate first at just its zeros, and then correct by fixed Laurent polynomial basis functions vanishing to the prescribed multiplicities at all those shallower zeros. Thus on the shallower strip \(h_y\) is an analytic function of two real parameters \(y\) with values in the holomorphic trace space, plus a fixed finite combination of the deeper jet evaluations times fixed holomorphic functions. Indeed the trace \(g_y\) on that smaller strip is jointly holomorphic for \(y\) in a complex neighborhood of \(x\) by compact contour separation. Division after Hermite interpolation at the shallower zeros is continuous on smaller closed strips by removable singularities and Cauchy estimates. All interpolation jets for nodes other than \(w_x,1/\bar w_x\) also continue analytically in \(y\) through the real point \(x\). For nodes of depth \(L\) at other angles transport to them on radial segments at their own angles, staying separated from \(x\) and its signed orbit, and for shallower nodes use the previous argument. This proves the asserted analytic dependence of all the remaining contributions except jets at that single pair.

For the first term, write \(G^+\) for the outgoing ring potential and \(J=\Im G^+\) for the regular entire angular mean of \(\sin(k|z-Y|)/(4\pi|z-Y|)\). Since \(y\) is inside \(D\), \(P[g_y]=G^+(\cdot,y)-iP[J(\cdot,y)|_{\partial D}]\) in the actual exterior. The equality continues to \(x\) without passing the physical source, as \(y\) is deeper. The regular sine trace is holomorphic on every closed substrip in question, locally uniformly in complex \(y\). Consequently \(\Re P[g_y](x)=G(x,y)\) plus a real analytic remainder in \(y\) near \(x\). The supposed annihilator therefore requires an identity there, initially on the open deeper real side, expressing \(G(x,y)\) as an analytic germ at \(x\) plus a finite linear combination of complex tangential jets of the same ring kernel at the two wall points in complexified meridian coordinates
\[
                     (a,b),\qquad(\bar b,\bar a).
\]

We show this identity is impossible. Use independent source coordinates \((\gamma,\delta)=(r_y+iz_y,r_y-iz_y)\). For local singularity calculations conjugate the kernel by \(\sqrt{r_y r_{\rm target}}\); nonsingular target factors modify a finite jet combination triangularly and the common source factor preserves the analytic remainder. The conjugated kernel solves in source variables
\[
  \partial_\gamma\partial_\delta H = V(\gamma,\delta)H,\qquad
  V=-\tfrac14(k^2+(\gamma+\delta)^{-2})
\]
off its characteristics. At a real meridian source collision it has a nonzero logarithmic part
\[
   c\,R_{\alpha,\beta}(\gamma,\delta)
       \log((\gamma-\alpha)(\delta-\beta)),
\]
modulo a holomorphic germ; the constant \(c\ne0\) is independent of the target after the conjugation. Here \(R\) solves \(R_{\gamma\delta}=V R\), with \(R(\alpha,\delta)=R(\gamma,\beta)=1\). To see the logarithmic form directly, in the cosine ring integral put \(A=(\gamma-\alpha)(\delta-\beta)\), \(B=4r_y r_{\rm target}\). The squared distance is \(A+B\sin^2(\phi/2)\). Away from \(\phi=0\) the integral is analytic near \(A=0,B>0\). In the near part put \(t=\sqrt B\sin(\phi/2)\); expand the analytic cosine numerator and angular Jacobian in \(t^2,A\), and integrate \(t^{2j}/\sqrt{A+t^2}\) up to a small positive endpoint. The primitive for \(j=0\) has a nonzero logarithm, and the reduction by integration by parts for higher \(j\) gives a holomorphic function plus a holomorphic coefficient times \(\log A\). Convergence of both parts on a smaller neighborhood follows by geometric bounds of the convergent Taylor expansion on a larger integration interval; equivalently expand the analytic weight on a disk of radius greater than the small endpoint and use the recursion \(I_j=t^{2j-1}\sqrt{A+t^2}/(2j)-(2j-1)A I_{j-1}/(2j)\) at that endpoint. At \(A=0\) its log coefficient is a constant times \(1/\sqrt B\), made constant by the conjugation. Equating log terms in the equation now gives the stated Goursat problem and hence uniqueness by its convergent rectangular integral equation.

The same single \(\gamma\)-characteristic logarithm at the target \((a,b)\), for \(\delta\) near \(\bar a\) but \(\delta\ne\bar a,b\), has this coefficient continued with its second target argument \(b\). This can be seen in the same angular integral: near \(\gamma=a\), \(A\) tends to zero, and \(B=4r_y r_{\rm target}\) stays nonzero; the singular part is the local colliding-root period times a sheet-dependent nonzero constant, or is absent on a branch without that period. Local regular periods contribute analytic terms. For the physical branch one may follow the real radial parameter of the target wall pair from the real wall and approach \(y\) from the deeper side. At \(A=0\) the second singularity \(A+B=0\) is separated, and analytic transport along the positive-radius collar gives the same local logarithmic coefficient up to the constant from the contour. More explicitly the local coefficient after conjugation is an analytic function of \(A,B\), with constant value whenever \(A=0\), determined near the diagonal by the logarithm just computed; transport it at \(A=0\), keeping the nonzero \(B\) on a fixed branch. For a nonvanishing-period branch the coefficient has the same Goursat normalization up to a factor constant on a small target neighborhood. The other complex wall target is analytic in \(\gamma\) at \(a\) when \(\delta\ne\bar a\). One can compare these germs on punctured product neighborhoods: the real identity on the deeper side complexifies on a bidisk avoiding the two characteristic hypersurfaces and continues to a slit neighborhood of \(\gamma=a\) at fixed nearby \(\delta\ne\bar a\). The analytic remainder has trivial monodromy and no poles. Different log determinations differ by holomorphic terms.

If the first complex wall kernel has no log on this branch it cannot supply the physical log. Otherwise each positive-order tangential jet \(m\) of that kernel has a pole of exact leading order \(m\) in \(\gamma-a\) with nonzero coefficient, since \(d f/d\theta\ne0\) there and the log coefficient is a nonzero constant at \(\gamma=a\). Only the highest such jet can contribute that pole, whereas the real target has only a log. Descending eliminates all positive-order jets of this first wall kernel, independent of what happens at the second characteristic. Comparing the remaining log coefficients normalized by their value at \(\gamma=a\) would require
\(R_{a,\bar a}(\gamma,\delta)=R_{a,b}(\gamma,\delta)\).
The first \(\gamma\)-derivatives at \(\gamma=a\) differ by
\[
 \int_{\bar a}^{b}V(a,s)\,ds
     =-\tfrac14(b-\bar a)
        \left(k^2+\frac1{(a+\bar a)(a+b)}\right)\ne0 .
\]
This integral follows from the Goursat data, or by the same local transport at \(A=0\); it has a single-valued rational primitive apart from its elementary linear term. Nonvanishing uses \(a+\bar a>0,\ \Re(a+b)>0,\ b\ne\bar a\). This contradiction removes every putative covector, proving real surjectivity. The argument uses the second term of logarithmic propagation even when the true real conormal vanishes at both relevant complexified boundary parameters.


### Appendix C. The exterior evaluation and meridian Hessian



Fix a line in three-space and the class of smooth, bounded original sound-soft CB bodies invariant under its rotations. Use the original unit incident plane, full complex far field, connected material, complete connected one-sided embedded wall and connected own exterior. In every smooth profile chart, perturbations may be confined to any relatively open meridian subarc off the axis. A residual subset of this chart has the following simultaneous property for all positive frequencies and both axial planes. Its complex total field has no common zero arc in the positive-radius meridian exterior. Its three-dimensional exterior set where that total is nonzero is connected. In particular, on any prescribed compact positive frequency band, connectedness of these axial nonzero sets for both signs is open dense in the rotational chart. Every different original competitor of such a body at an axial experiment on the band has closure strictly inside it. Moreover a residual subset of the localized rotational chart is uniquely identifiable against all original competitors simultaneously for both axial incidences at all positive frequencies. The proof does not assume a rotational competitor when deriving containment.

#### Argument

Use cylindrical variables \((r,\phi,z)\) and keep the axis fixed. For either axial plane the actual total \(U\) is invariant in \(\phi\). Fix two distinct positive-radius meridian receiver points in the fluid. Their rotation orbits are two disjoint compact circles. Write \(F=(U(x_1),U(x_2))\), evaluated at any representatives of the two orbits. Let \(G_i\) be the outgoing three-dimensional Dirichlet Green function averaged over the uniform probability measure on the \(i\)-th orbit as its first argument. These functions are smooth away from the rings and the wall has smooth Dirichlet traces. Their distributional Helmholtz sources are the two ring measures with a common nonzero normalization. The meridian exterior minus the two points is connected: the actual exterior minus the axis and both rings is path connected by a small path perturbation in an open three-manifold away from finitely many closed smooth curves. Project it to the positive-radius meridian. Write \(q=\partial_\nu U,\ P_i=\partial_\nu G_i\), with normal into the fluid. For real, axially invariant wall normal controls \(h\) supported on the movable subarc, differentiation in a straight normal graph gives
\[
 DF_i[h]=-\int hqP_i\,2\pi r\,ds,\qquad
 D^2 F_i[h,h]=\int P_i\{2h\Lambda(hq)+Hh^2q\}\,2\pi r\,ds .
\]
Here \(s\) is meridian arclength, \(\Lambda\) the outgoing normal derivative for invariant Dirichlet data and \(H=\operatorname{div}\nu\). These follow by differentiating the actual zero boundary value, using \(\partial_\nu^2U=-Hq\), and representing the derivative fields by Dirichlet Green's formula. Smooth dependence in a finite-dimensional smooth graph family, \(k>0\), and receiver positions away from the wall follows by a compactly supported change of variables and smooth inversion of the exterior boundary value problem on a truncated ball with the outgoing DtN boundary condition, followed by regularity.

Let a nonzero real covector \(l(Z)=\Re\sum c_iZ_i\) annihilate all first derivatives. Put \(P=\sum c_iP_i\). Then \(\Re(Pq)=0\) on the subarc. Both traces are nonzero on some common open subinterval because neither can vanish on an open subinterval. Zero Cauchy data on the associated open surface imply unique continuation, conflicting with the incident plane or the ring source. A nonzero ring is nonremovable even in the sense of distributions: its single layer has a nonzero logarithmic coefficient in distance to the ring; this follows by integrating the \(1/(4\pi |x-y|)\) kernel along a regular arclength parametrization locally. The remaining incident-plane and smooth Green corrections are bounded there. On a smaller interval write \(q=|q|e^{i\theta},\ P=ib\bar q\) with real smooth \(b,\theta\). Neither \(b\) nor \(\theta\) is constant on any subinterval. The former would equate the actual ring-field combination with a constant times \(\bar U\) by zero Cauchy data and continuation to a ring with nonzero weight. The latter would force a real quadrature of \(U\) identically zero by the same argument, conflicting at infinity with the true plane and decaying scattered field. Thus \(b'\theta'\ne0\) somewhere in the common interval.

We compute the singular part of the **restricted** Hessian. The meridian unknown \(\psi=\sqrt r\,U\) satisfies \((\Delta_{r,z}+V)\psi=0\), \(V=k^2+1/(4r^2)>0\). Localize on the subinterval away from the axis. Choose boundary conformal coordinates \((s_0,n)\), \(n>0\) in the fluid, with conformal length factor \(a>0\). They can be obtained by taking a positive harmonic function zero on this local boundary with nonzero inward derivative by Hopf's lemma and taking its harmonic conjugate in a small simply connected patch. The functions are smooth up to the smooth arc. Then the Euclidean normal derivative on the arc is \(a^{-1}\partial_n\), meridian arclength is \(a\,ds_0\) and the conjugated equation is \((\partial_n^2+\partial_{s_0}^2+W)\psi=0\), \(W=a^2V>0\). The normal derivative of the conjugating scalar contributes only a real multiplication term to the original map, which vanishes in the covector Hessian because \(\Re(Pq)=0\). The curvature term vanishes likewise. Consequently, up to a common positive factor, the Hessian form is
\[
  2\Re\int i b\bar Q\,h\,T(Qh)\,ds_0,\qquad Q=\sqrt r\,q,
\]
where \(T\) is the localized Dirichlet-to-\(\partial_n\) operator of the conjugated equation. Only the diagonal singularity will be used. Away from the arc endpoints and after local cutoffs, the imaginary part of its kernel is smooth; bilinear symmetry holds modulo smoothing by Green reciprocity, or exactly after taking corresponding cutoffs on both sides. These facts also follow by restriction of the symmetric outgoing three-dimensional kernel with the indicated surface weights, followed by conjugation. Outgoing and incoming boundary parametrices agree modulo smoothing for this real elliptic problem.

For clarity, the real symmetric part \(L\) has symbol in these conformal coordinates
\[
 -|\xi|+\frac{W(s_0,0)}{2|\xi|}+S^{-2}
\]
microlocally at nonzero frequency. Indeed the decaying normal root in the boundary elliptic factorization is \(-|\xi|\); at height \(n\) its tangential symbol \(A\) obeys \(\partial_n A+A\# A-\xi^2+W=0\) to all symbolic orders. The root has no position or height dependence, so the order-one equation gives zero term of degree zero. The order-zero equation gives the displayed degree-minus-one coefficient. This uses just the local elliptic parametrix: solve recursively on each half-cone and use the decaying root for the Poisson extension; interior and outgoing boundary conditions change a localized parametrix only by a smooth kernel. Tangential cutoffs can be taken identically one around the computation point.

Writing \(Q=u+iv\), the symmetric operator of the covector form modulo smooth kernels and a fixed nonzero scalar factor is
\[
  M_v[[M_b,L],M_u]-M_u[[M_b,L],M_v].
\]
This follows by expanding the two real quadratures and transposing multiplication and \(L\). On either one-dimensional half-cone the leading term \(-|\xi|\) is linear in \(\xi\), so its double commutators are smoothing locally. The next coefficient contributes the degree-minus-three symbol, up to sign,
\[
 W(s_0,0)|\xi|^{-3}\,b'(s_0)\,|Q|^2\theta'(s_0).
\]
Indeed \(\partial_\xi^2(1/(2|\xi|))=|\xi|^{-3}\) and \(uv'-vu'=|Q|^2\theta'\). Lower coefficients give order at most minus four. The displayed symbol is nonzero somewhere. A localized symmetric finite-rank form with smooth outputs on smooth inputs would have smooth finite-sum kernel (use a smooth orthonormal basis for its range and symmetry). Hence \(lD^2F\) has infinite algebraic rank on the available real controls. Its symmetric restriction has nonsingular subspaces of arbitrarily large finite dimension by successively selecting vectors of nonzero square in the orthogonal complement of the preceding subspace.

Here are the parameter counts to turn this computation into a simultaneous assertion. In the positive-radius meridian half-plane choose two parallel horizontal or vertical lines with distinct rational transverse coordinates, intersected with that half-plane; take one point on each. For each choice of axial sign the parameters \(z=(t_1,t_2,k)\) have dimension three, where \(t_i\) are receiver coordinates on those lines. Unit real covectors have dimension three. On compact configuration sets separated from the axis and the current wall and lying in the own fluid, at the base graph choose, for each \((z,l)\), either a control with nonzero \(lDF\), or seven controls on which \(lD^2F\) is nonsingular. A finite collection of the ensuing open tests suffices by compactness. Use all these controls in a single straight normal graph family of dimension \(N\); the tests persist near the base. For the seven-control tests the functions \(lD_aF[h_i]\) have full rank seven in the corresponding parameter directions. Their simultaneous zero set in \((a,z,l)\) has dimension \(N+6-7<N\), so its projection to \(a\) has measure zero locally, also over a countable cover. Together with the first-derivative tests this excludes any loss of rank of \(D_aF\) on the compact, for almost all small \(a\). On the open full-rank locus the equation \(F=0\) in \((a,z)\) has codimension four and projects to another measure-zero set. Thus one can avoid all simultaneous zeros on the compact with arbitrarily small controls. Use countably many bounded configuration sets with \(k\in[1/j,j]\), \(|t_i|\le j\), and both radii and distances to the closed body at least \(1/j\). To obtain density for the moving obstacle use the enlarged base compact with clearance \(1/(2j)\), valid for small graph perturbations by Hausdorff continuity and ambient isotopy; openness follows by compactness and smooth dependence. Intersect the open dense conditions, the line choices and the two signs. Any regular meridian zero arc would meet two rational parallel lines by a coordinate projection containing an interval. Thus none exists.

The meridian total is real analytic off the axis in the fluid. The local real-analytic zero set of its two real components in the plane is locally discrete if it contains no regular arc (local real analytic stratification, with two-dimensional strata excluded by unique continuation). Removal of such a set preserves path connectedness of the open meridian fluid. Lifting meridian paths and using rotations yields connectedness of the nonzero positive-radius fluid set. Any nonzero point on the axis joins it in a small fluid ball of nonzero values. For a compact band and both signs, stability now follows from the previously proved open stability of connectedness under smooth graph convergence with varying experiment in stable-connected-nonzero-sets.md, by parameter compactness. The same result gives strict containment of every different competitor, since a portion of the competitor outside the material would trap a nonempty bounded component of the nonzero set, and the original exposed-contact theorem excludes contact for distinct nested realizers.

Finally one can intersect the residual conditions above with the residual local shape condition that a fixed off-axis meridian subarc has no real-analytic open subinterval. In a Cartesian graph chart this follows by excluding countably many bounds \(|f^{(n)}(s)|\le m^{n+1}n!\) for all \(n\) at prescribed dense interior centers \(s\): each closed bound set has empty interior by varying a higher jet with a compactly supported bump preserving the prescribed finite norms. If another realizer were strictly inside, its actual analytic total in a neighborhood of that arc's rotated wall would vanish there by Rellich. Its normal derivative cannot vanish on the whole open wall, by zero Cauchy data and continuation. On a smaller piece a real quadrature has nonzero normal derivative, so the zero wall is analytic by the implicit function theorem. Intersecting the wall with a transverse meridian gives a real analytic subinterval there. This contradiction proves the final claim.


### Direct check of the first two logarithmic coefficients used in Appendix B

Put \(C=(\alpha+\beta)(\gamma+\delta)\) and \(m=(\gamma-\alpha)(\delta-\beta)/C\). Up to a common nonzero constant the conjugated cosine ring integral is
\[
 2\int_0^1\frac{\cos(k\sqrt{C(s^2+m)})}{\sqrt{(s^2+m)(1-s^2)}}\,ds .
\]
Near the colliding root at \(s=0\), use \(p=s+\sqrt{s^2+m}\), \(v=m/p\). The differential \(ds/\sqrt{s^2+m}=dp/p\) and the analytic coefficient is \(\cos(k\sqrt C(p+v)/2)/\sqrt{1-(p-v)^2/4}\). Its constant and \(pv\) terms give, with normalization of the constant logarithm to \(-1\), the log coefficient \(-1+(k^2 C+1)m/4+O(m^2)\). Indeed a term \(p^jv^j=m^j\) times \(dp/p\) gives the logarithm; all off-diagonal terms integrate to powers. The quadratic numerator contributes \(-k^2 C\,pv/4\) and the denominator contributes \(-pv/4\); the lower endpoint of the integral is \(\sqrt m\). All these expansions converge near \(m=0\) on a fixed choice of sheet. Thus the normalized first derivative in \(\gamma\) is determined using only \(C\) and \(\delta-\beta\), and differs for \(\beta=\bar a,b\) by a nonzero multiple of \((b-\bar a)[k^2+1/((a+\bar a)(a+b))]\). An absent log on a transported branch cannot provide the physical log. Nonzero period multiples cancel in this normalized comparison. All coefficients in the finite Hermite-jet combination in Appendix B are constants; equality up to functions of the source coordinates would not suffice.

---

## Retained comparison for nonaxial incidence

# Nonaxial single-plane uniqueness for every smooth body of revolution against unrestricted three-dimensional competitors

## Statement

Fix any \(k>0\), \(d\in S^2\), and exactly the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(A\) be any original smooth sound-soft CB material invariant under all rotations about a real line \(\ell\). Suppose \(d\) is not parallel to \(\ell\). For any original CB material \(B\), equality of the complete complex FF4 for this one plane implies \(B=A\). The material, entire embedded one-sided smooth boundary, and whole exterior of each body are connected. There is no restriction on size, location, meridian shape, topology, intersection of the exteriors, analyticity of either wall, symmetry of the competitor, or possible interior Dirichlet eigenvalues. This includes every solid circular ring torus at every nonaxial incidence. The unrestricted conjecture for general references and the all-size axial-incidence question are separate.

## Proof

Work in coordinates on the reference axis with cylindrical variables \(r,\phi,z\), \(\xi=e^{i\phi}\). A coordinate translation contributes the same fixed unit phase to the original plane in both physical problems. Its horizontal component is nonzero, so
\[
 p=p_c\exp\{ik(r\mu(\xi)+d_z z)\},\qquad
 \mu(\xi)=c\xi+\bar c/\xi,\quad c\ne0,\quad |p_c|=1 .
\]
The rational map \(\mu:\mathbb C^*\to\mathbb C\) is proper of degree two, and \(|\xi|+|\xi|^{-1}\le C(1+|\mu|)\).

**The actual exterior germ at large radius.** Let \(m\in\mathbb Z\) denote azimuthal order. Projection commutes with the exterior Dirichlet problem for \(A\). On a fixed bounded neighborhood of its wall the \(m\)-th projected incident plane and any fixed finite number of its Cartesian derivatives are bounded by \(C D^{|m|}/|m|!\). Indeed the projection is proportional to \(e^{im\phi+ikd_z z}J_{|m|}(k|d_\perp|r)\). The leading azimuth monomial is a multiple of \((x_1\pm ix_2)^{|m|}/|m|!\), and the remaining Bessel series in \(r^2\) and its fixed derivatives are uniformly bounded after taking a fixed exponential slack. This includes the axis. The bounded fixed-geometry exterior Dirichlet solution map, with ordinary up-to-boundary regularity on the smooth wall, gives the same type of bound in \(L^1(\partial A)\) for each **projected actual conormal** \(q_m\), since its problem has precisely the projected incident field. All constants are independent of \(m\); one may use the solution map from a sufficiently high fixed Sobolev boundary norm to the conormal norm.

For \(|r|>r_*\) and \(z\) in any fixed bounded complex disk, first take real observation azimuth zero. The true layer representation of each scattered projection has physical root
\[
 \sqrt{(Z-y)^2}=r-y_1+O(1/r)
\]
on the entire complex infinity disk, by expanding the root of \(r^2-2r y_1+y_1^2+y_2^2+(z-y_3)^2\), uniformly on the real compact wall. Thus the radial coefficients of \(r e^{-ikr}s_A\) there are bounded by \(C D^{|m|}/|m|!\) and holomorphic even at \(1/r=0\). Normal summation against \(\xi^m\) gives a single-valued holomorphic outgoing amplitude bounded by \(C\exp\{C(1+|\mu|)\}\) for all \(\xi\in\mathbb C^*\), uniformly on this radial exterior and the specified height disk. In particular the total field there is entire as a function of the added complex rotation angle, also locally uniformly on complex neighborhoods of large-radius real points.

**Propagation of entire dependence on rotation through the true fluid of the competitor.** Denote its physical field by \(V=U_B\) and let \(X=-x_2\partial_{x_1}+x_1\partial_{x_2}\). For any \(x\in G_B\), the functions \(a_j(x)=X^jV(x)/j!\) are real analytic. On small complexified neighborhoods of any compact fluid path they are holomorphic and locally bounded by \(C^{j+1}\). Indeed the real analytic solution extends holomorphically to smaller complex balls and \(V(Q_s x)\) there is holomorphic for a fixed small complex angle \(s\), with Taylor coefficients \(a_j(x)\). By Rellich, on a far open region these are the coefficients of the actual reference field. On some open complex ball there the radial estimate above gives
\(\limsup_j\sup|a_j|^{1/j}=0\), by Cauchy's estimate on every fixed circle of the complex rotation angle.

This zero root bound propagates locally uniformly along any compact path in the connected own fluid \(G_B\). To see this take a finite chain of overlapping complex balls along the path, with a larger fixed ball of holomorphy at each step, and use the three-radius inequality for the supremum of a holomorphic function on concentric balls. It follows by applying the one-variable three-circle inequality on complex lines through the center. A root bound tending to zero on an inner ball and the fixed \(C^{j+1}\) bound on the outer ball give a root bound tending to zero on any fixed intermediate ball. The chain can be chosen by taking a uniform sufficiently small radius on each compact complex chart chain, stepping by less than a quarter of that radius, so the next inner ball lies in the previous intermediate one. Analytic extensions on overlaps used along the path agree with the actual fluid germ. Consequently
\[
                 T(s,x)=\sum_{j\ge0}s^j a_j(x)
\]
is entire in \(s\) and holomorphic on a **fixed local complex neighborhood of each fluid point for all \(s\)**, with normal convergence on every compact \(s\)-disk. The function is \(2\pi\)-periodic in \(s\), since this identity holds for the far reference germ and propagates in \(x\) by the identity theorem for each \(s\). For sufficiently small real \(\delta\) in a fluid chart, \(T(s,Q_\delta x)=T(s+\delta,x)\) follows first near small angles from the actual field and then for every complex \(s\) by its identity theorem. Equivalently, on any short real fluid orbit arc the angular continuation agrees with \(V\). These arguments only differentiate the physical solution in its own open fluid.

Suppose that at some \(x_0=(r_0,\phi_0,z_0)\in\partial B\), \(X\cdot\nu_B\ne0\). In particular \(r_0>0\). In a small real chart its smooth wall is the graph \(\phi=f(r,z)\); one side is its fluid. Choose a neighboring angular value \(\phi_*\) on the fluid side at the *same* \((r_0,z_0)\), still in the graph chart. The local angular continuation based at \(\phi_*\) is holomorphic across that graph for \((r,z)\) in a fixed complex bidisk and for all \(\xi\in\mathbb C^*\), by the preceding propagation and periodicity. For real \((r,z)\) near \((r_0,z_0)\) it has value zero at \(\xi=e^{if(r,z)}\), by continuation along the short true fluid arc and continuity at the real wall. This requires no analytic regularity of \(f\).

**A meridian path to the physical infinity germ.** Take a continuous piecewise smooth path in \(G_B\) from \((r_0,\phi_*,z_0)\) to a distant point and then on a radially outward horizontal ray at fixed height and azimuth. It may be chosen to miss the real axis: a curve in an open three-dimensional set can be perturbed off a line, or one can use a small polygonal perturbation of its compact portion. Its finite portion has positive clearance from the wall and the axis. Parametrize by \(0\le t<\infty\) so \(r_{\rm path}(t)=t+C_0\), \(z_{\rm path}(t)=z_\infty\) for all sufficiently large \(t\), and choose a continuous real lift \(\phi_{\rm path}(t)\). The two continuous functions \(r_{\rm path}(t)-t,z_{\rm path}(t)\) extend to continuous functions of \(u=1/(1+t)\) on \([0,1]\). Approximate them uniformly by real polynomials \(P(u),H(u)\), keeping their values at \(u=1\) exact by an arbitrarily small constant adjustment. Then
\[
                 r(t)=t+P((1+t)^{-1}),\qquad z(t)=H((1+t)^{-1})
\]
are rational functions real on the positive ray. With the approximation sufficiently close, the lift by the same \(\phi_{\rm path}(t)\) stays in the true fluid, has positive radius and starts at \((r_0,\phi_*,z_0)\). On the unbounded tail this follows also from boundedness of \(B\) and divergence of radius. At complex infinity \(r(t)=t+O(1)\) and \(z(t)=O(1)\).

For each finite path point choose a fixed nearby base azimuth \(\phi_b\) from its fluid chart. At \((r(t),\phi_b,z(t))\) apply \(T(s,x)\), with \(\phi_b+s=\phi\) and \(\xi=e^{i\phi}\); the choice of logarithm does not matter by periodicity. This gives holomorphy on a fixed small complex \(t\)-disk times the entire \(\mathbb C^*\). Consecutive such charts along the lifted path agree on overlaps: their nearby real base angles are joined in a common fluid chart, the short-angle shift identity gives equality for every \(\xi\) at nearby real \(t\), and holomorphic uniqueness gives the complex overlap. One may localize the \(t\)-disks in their natural order along the real interval. Repetitions in the spatial projection of the path correspond to different real parameter values and need no identification. The resulting branch therefore exists on a thin complex neighborhood of any fixed compact interval of the positive \(t\)-axis, times \(\mathbb C^*\). On the large positive tail it agrees with the reference germ. On a full complex infinity disk \(|t|>L_0\) that germ exists by the radial estimate, since \(r(t)=t+O(1),z(t)=O(1)\) there.

There is thus a conjugation-invariant compact \(K\subset\mathbb C_t\), with connected complement \(D\) containing \(0\) and \([0,\infty)\), on whose full product \(D\times\mathbb C^*\) this branch \(W(t,\xi)\) is single-valued and holomorphic. Explicitly take a large closed disk together with a narrow open notch removed along the nonnegative real radius, extending a little to the left of 0, and let \(K\) be the remainder. Cut the notch through the right edge of the disk. Take the disk radius well past \(L_0\) and the notch sufficiently narrow inside the path neighborhoods so that its overlap with the infinity germ is confined to the positive end where the two agree. Rounded ends or a finite thin rectangle suffice. The complement of the resulting compact set is connected. Its shape can depend on this individual path. In particular no statement about global continuation through a prescribed flat cut or through the interior of a competing body has been used.

On \(|t|\) large the two physical phases have the form
\[
 W=p_c\exp\{ik(r(t)\mu+d_z z(t))\}+t^{-1}e^{ikt}A_+(t,\xi)
\]
and \(W^\sharp(t,\xi)=\overline{W(\bar t,1/\bar\xi)}\) has the conjugate plane phase and \(t^{-1}e^{-ikt}A_-(t,\xi)\). Both amplitudes are bounded by \(C e^{C(1+|\mu|)}\). The factor \(t/r(t)\) and \(e^{\pm ik(r(t)-t)}\) are bounded at infinity. Removing \(r(t)-t\) and \(d_z z(t)\) from the plane phases costs at most \(C e^{C(1+|\mu|)}\) in either sense.

**Compact-cut argument.** On the common zeros of \(W,W^\sharp\) at large radius the product of their two phase equations gives \(|t|^2=|A_+A_-|\), and their separate absolute values give \(|\operatorname{Im}(k(\mu-1)t)|\le C(1+|\mu|)\). The latter bound extends trivially to bounded \(|t|\). The common zero set is proper, since for large positive real \(t\) and real azimuth the plane has unit modulus while the scattered field decays. On each irreducible one-dimensional analytic component, \(|t|\) is bounded over bounded \(\mu\)-disks by the product bound. The following compact-cut conclusion forces \(t\) constant there.

For completeness, the closure of the part above \(|\mu-1|\le n\) is compact in \(\mathbb C^*\times\mathbb C\) by properness of \(\mu\); added ends are in \(t\in K\). The holomorphic maximum comparison uses the base circle and all cut ends. An excess interior maximum on a local parametrized analytic branch is excluded by adding a small positive multiple of \(|\xi|^2+|t|^2\) to the logarithm of the modulus and applying the subharmonic maximum principle. Weierstrass preparation and local curve parametrization supply the finitely many branches and include ramification and vertical branches. Put \(L_n=L(n+2)\) with \(L\) larger than the phase constant and \(4k(1+\sup_K|t|)\). On the base circle and ends the holomorphic function
\[
 \frac{\tanh\big(\pi k(\mu-1)t/(8L_n)\big)}{\mu-1}
\]
with its removable value at \(\mu=1\), has modulus at most \(1/n\). On the curve the argument has imaginary part of modulus \(\le\pi/8\), so \(|\tanh|\le1\); at cut ends the argument has modulus \(<1/2\) and \(|\tanh w|\le2|w|\). Compact comparison and \(n\to\infty\) give \(|t|\le8L/(\pi k)\) throughout the curve.

For any point there at \(t_1\notin K\), polynomial separation in one complex variable gives a polynomial \(P_1\) with \(\sup_K |P_1|=1<|P_1(t_1)|\). This follows by Runge approximation on \(K\cup\{t_1\}\), whose complement is connected. The logarithm of the supremum of \(\max(1,|P_1(t)|)\) over each \(\mu\)-fiber of the curve, with floor one also at an empty fiber before taking the logarithm, is bounded above, upper semicontinuous, and subharmonic on \(\mathbb C\). Upper semicontinuity follows by the compactness and cut-end floor. For harmonic comparison on a disk with nonnegative harmonic majorant \(h\) at its boundary, take a holomorphic \(H_1\) with real part \(h\) and compare \(P_1(t)e^{-H_1(\mu)}\) on the curve over the disk. The floor ensures the bound also at cut ends. Continuous harmonic boundary data may first be approximated by harmonic polynomials on the closed disk. The subharmonic function is constant by Liouville's theorem, with positive value by the selected fiber. Its maximum is therefore attained at an actual curve point. The maximum principle on the complex curve makes \(P_1(t)\) constant on its irreducible component, hence \(t\) constant. This proves the asserted conclusion, including for cuts not lying on the real line.

At the initial wall chart, for every real \(t\) sufficiently close to zero on the positive side,
\((t,e^{if(r(t),z(t))})\) is a common zero by the physical trace and conjugation. Near its initial point a proper analytic set in the complex surface has finitely many curve branches and isolated points. Each of those branches belongs to a closed irreducible analytic curve component of the one-dimensional part in the product and hence has constant \(t\). This cannot contain the displayed arc with its interval of different \(t\). The contradiction rules out every transverse angular wall point of \(B\).

**Returning to the original pair.** The vector field \(X\) is thus tangent to the full smooth compact wall of \(B\), including the axis where \(X=0\). Its rotation flow preserves the wall and its bounded material side. Both obstacles now possess the same rotation symmetry. Rotating the one measured equality gives equality of the two *actual* columns for every incident direction \(Qd\) in the nontrivial circular orbit, with the common unit phase from any affine origin correctly canceling. If \(A,B\) were distinct, regular openness gives for one \(j\) a nonempty bounded open \(W_j=G_j\setminus\bar E\), where \(E\) is the unbounded common exterior: take an interior point of the other material outside the first closure. For each such direction the true \(U_j\) vanishes continuously on the boundary of \(W_j\), coming from its own smooth wall or from the exposed boundary of \(E\) by equality there. The restriction belongs to \(H^1_0(W_j)\), by truncating each continuous real and imaginary part away from its zero level then smoothing in the interior; bounded gradients up to the true wall on the bounded region and vanishing of the gradient almost everywhere on the zero set give convergence in \(H^1\). These are Dirichlet eigenfunctions at \(k^2\). Any finite number associated to distinct directions are linearly independent: a dependence continues throughout connected \(G_j\), while at infinity a sum of distinct plane waves cannot decay unless all coefficients vanish, as its growing-ball mean squared modulus tends to their squared-coefficient sum. There are infinitely many distinct \(Qd\). Bounded open sets have finite-dimensional Dirichlet eigenspaces by the compact embedding of zero-extended \(H^1_0\). This contradiction proves \(A=B\).

The two-phase compact-cut continuation uses the historical C140/C142 curve method. The transport of entire angular dependence through the unrestricted competitor's **own** fluid and the rational meridian through a transverse wall chart are what allow the compact exceptional parameter set to be chosen afresh for every path.
