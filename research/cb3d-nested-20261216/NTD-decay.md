# NTD. The decaying entry forbids a second root at bounded separation on the same local radial determination

This is a consequence of the actual two equations, not a condition
on the multiplicity of a resonant eigenspace. Work only in the
one-axial-puncture alternative of R2243 and NRS-9. Use the characteristic
heights of NDS-root and N142, \(a=z+i\rho,\ b=z-i\rho\), and \(t\) for
a variable first height. The meridian radius is a determination of
\(\sqrt{tb}\). The signs \(\sigma=\pm1\) are the physical plane and its
continued conjugate. Throughout, a marked joint point is on the
one-dimensional simultaneous zero set, not an isolated intersection.

## NTD-01. Statement and range

Consider a sequence \(s\to\infty,\ b_0\to0\) of nonzero opposite
coordinates with joint first heights \(a_0\) satisfying
\[
       c s\le |\Im a_0|\le |a_0|\le C s .
\]
Pass to a fixed sign \(\epsilon=\operatorname{sgn}\Im a_0\). Set
\[
 P_\sigma(t,b)=\sqrt{t-b}\exp(\sigma ik(t+b)/2),\quad
 G_\sigma(t,b)=\sqrt{t-b}\,S_\sigma(t,b),\quad H_\sigma=\partial_t G_\sigma
\]
with the scattered terms of N142. Suppose that for every fixed
\(0<c'<C'<\infty\), uniformly on both radial marks,
\[
   \sup_{c's\le |t|\le C's}|G_\sigma(t,b_0)|
                         \ \le\ C_{c',C'}\,|P_{-\epsilon}(a_0,b_0)|.    \tag{1}
\]
It suffices instead to have (1) with a uniform constant on the growing
annuli described below. Then no distinct joint height \(a'_0\) on
the **same local determination** can satisfy \(|a'_0-a_0|=O(1)\).
Same local determination means that the marks agree under continuation
over the short straight segment between these points.

In particular this excludes all such bounded spacings on the diagonal
sequences of successful high terminal fibers of NTH-terminal where
\(K\to\infty\), with \(|a_0|\le Cs\). Indeed on the good hits
\(J\le\exp n\) on the entire N142 cone and at the marked point the
growing plane has modulus \(\exp n(1+o(1))\). The sign follows from the
exact root test. The result does not assume that a second comparable
start exists. It does not exclude a singleton, an opposite-mark pair,
or two roots whose separation tends to infinity.

## 1. Choosing a larger scale and following the growing root

Take \(S/s\to\infty\) sufficiently slowly so that on
\(c s/20\le |t|\le 30S\) the bound in (1) costs a factor \(C_s\)
with \(\log C_s=o(S)\). This is possible by diagonal selection using
the fixed annuli in (1). On a fixed neighborhood
\(|t-a_0|\le c s/4\) keep the original uniform constant of (1).
Let
\[
            A(u)=a_0+i\epsilon u,\qquad 0\le u\le5S ,
\]
also writing \(A\) for this complex affine function. Use a finite
angular strip on the universal cover of the \(t\)-plane, for instance
\[
 \mathcal V=\{c s/10<|t|<20S,\quad
                 |\arg t-\epsilon\pi/2|<5\pi\}.
\]
The current height lies in the middle part, with the actual radial
determination. All needed paths over both radial determinations fit
inside this strip. Margins can be increased by fixed angular amounts.

We use the **exact** NDS-03 reduction on \(\mathcal V\). For clarity,
\(V(t,b)=-k^2/4+1/[4(t-b)^2]\), \(H_{\sigma,b}=VG_\sigma\).
Let \(L(a,\xi)f=V(\cdot,\xi)\int_a^\cdot f\),
\(W_\xi=LW,\ W(a,0)=I\),
\(\Psi_{\sigma,\xi}=L\Psi_\sigma-V(\cdot,\xi)P_\sigma(a,\xi)\),
\(\Psi_\sigma(a,0)=0\). Write
\[
 H_\sigma=WZ_\sigma+\Psi_\sigma,\qquad
 K_0(t;a,b)=\int_0^b [W(a,\xi)^{-1}V(\cdot,\xi)](t)\,d\xi .
\]
Then along the joint curve
\[
              d Z_\sigma(t)=K_0(t;a,b)
                  (Z_\sigma(a)+P_{\sigma,t}(a,0))\,da .              \tag{2}
\]
This is NDS-03 (4) with no \(db\) term. The auxiliary analytic
integration in \(\xi\) is not continuation of a physical solution
through 0. The rank-one identity needs the exact axial potential
above.

Write \(\|f\|_{a,\eta}=\sup_{\mathcal V}|f(t)|e^{-\eta d(a,t)}\)
where \(d\) is the lifted intrinsic Euclidean distance. For each fixed
\(\eta>0\), the operator estimates of NDS-03 on this truncated strip give
\[
 \|W^{\pm1}\|\le e^{C|b|/\eta},\quad
 \|\Psi_\sigma\|_{a,\eta}\le C_\eta |b|\,|P_\sigma(a,0)|,\quad
 \|K_0\|_{a,\eta}\le C_\eta |b|.
\]
We will also use
\[
 |K_0(t;a,b)|\le C |b|\exp(C\sqrt{|b|\,d(a,t)}).                       \tag{3}
\]
Indeed the term with \(j\) iterates for \(W^{-1}\) uses an ordered
\(\xi\)-simplex of volume \(|\xi|^j/j!\). Its \(j\) Volterra
integrations in \(t\) can be taken successively on initial portions
of a path of length arbitrarily close to \(d\), costing \(d^j/j!\).
The bounded factors \(V\) cost \(C^{j+1}\). Sum using
\(\sum x^j/(j!)^2\le e^{2\sqrt x}\) for \(x\ge0\). The analogous
estimate along any chosen path holds for the action of \(W^{\pm1}\)
on a profile bounded there. The strip diameter is \(O(S)\).

We next produce one lift, using small absolutely continuous perturbations
in law to avoid presuming continuation on a particular line. The
starting point may be taken regular under \(a\)-projection. If necessary
perturb the starting point on the joint curve by an arbitrarily small
amount. In detail, on the initial small disk at \(a_0\), Cauchy's
bound on (1) gives
\[
 \partial_t G_{-\epsilon}=O(|P_{-\epsilon}(a_0,b_0)|/s).
\]
Consequently any bounded companion on the same mark, by the root
test and local uniform convergence, has after a subsequence
\[
               a'_0-a_0\to d_0\in (4\pi/k)\mathbb Z\setminus\{0\}.   \tag{4}
\]
Indeed the normalized total near the root tends to
\(\exp(-\epsilon ikv/2)-1\) in the displacement \(v\); Rouché
counts just one zero near each of its simple zeros. Both roots
are simple in \(t\) for this entry. Each defines a joint graph over
\(b\) near the start: the other entry vanishes identically on that
graph by the joint-curve condition and the one-variable identity
theorem. The \(a\)-projection is nonconstant by the escape bounds of
R2243 and the swap, or the absence of constant-coordinate curves there.
Perturb \(b_0\) in the common neighborhood if necessary, preserving
(4) and all compact bounds above up to a fixed factor by continuity.

Run \(a(u)=A(u)+e^{-S^3}B_u\) with planar Brownian motion \(B\).
As in NDS-04, on any finite interval the drifted law is absolutely
continuous with respect to a time-changed planar Brownian law; the
possibly huge cost of this absolute continuity does not enter a
quantitative estimate. On the tube \(|a-A|<e^{-S^2}\), lifting cannot
fail almost surely by the compactness and polarity argument of NDS-04:
\(b\) is bounded in this high band and the time-changed Brownian
projection for the undrifted law cannot limit to zero at a finite
clock. We avoid the polar exceptional values. Along the whole tube
\[
               |b|\le\delta_s:=\sup_{D,\ |a|\ge c s/2}|b|
                         \longrightarrow0
\]
by R2243. One can take the whole one-dimensional joint set here.
Use a continuously transported determination along the lift.

The following estimates hold on a choice of such a lift:
\[
 \begin{split}
 Z_{\sigma,u}(t)&= Z_{\sigma,0}(t)
     +i\epsilon\int_0^u K_0(t;a(v),b(v))
             [Z_{\sigma,v}(a(v))+P_{\sigma,t}(a(v),0)]\,dv
     +E_{\sigma,u}(t),\\
 \sup_{u,t}|E_{\sigma,u}(t)|&\le e^{-S^2},\\
 \sup_{u,t}|Z_{\epsilon,u}(t)|&\le e^{o(S)},\qquad
 \sup_u\frac{\|Z_{-\epsilon,u}\|_{A(u),\eta}}
                 {|P_{-\epsilon}(a(u),0)|}=o(1)
                       \quad(0<\eta<k/2\text{ fixed}).                \tag{5}
 \end{split}
\]
Here the second subscript denotes the profile at the given time, not
a derivative. To justify the error and bounds, stop additionally at
the first time the strip supremum of either \(Z\) reaches
\(\exp(S^{3/2})\). Localized Itô in (2) gives the first identity,
since the complex quadratic variation without conjugation vanishes.
For the stopped stochastic integral \(E\), (3) bounds the integrands
before the noise factor by \(\exp(2S^{3/2})\) even on a slightly
larger strip. Indeed only \(Z(a)\), not \(Z(t)\), enters there.
The scalar martingale maximum inequality, integration over that
larger strip of area \(O(S^2)\), and area mean on unit disks give
the error bound with probability tending to one. The stochastic
integrals can be taken holomorphic in \(t\) by stochastic integration
in the area square norm and the continuous interior evaluations
(or by Cauchy on compact disks). The tube also has probability tending
to one.

On these stopped good events, in the moving norm of (5), changing the
center from \(A(v)\) to \(A(u)\) costs at most \(e^{\eta(u-v)}\).
The first identity gives the Gronwall bound with growth exponent
\(\eta+C_\eta\delta_s\) and forcing
\(C_\eta\delta_s|P_\sigma(a(v),0)|\) convolved with that exponential,
plus the negligible error and the initial norm. The initial norm
for the growing entry is \(o(|P_{-\epsilon}(a_0,0)|)\): use Cauchy
on the fixed small disk above and the fixed exponential weight on
its complement. For this last use take \(S/s\) slowly enough that
also \(\log C_s=o(s)\), possible by the same diagonal choice.
The \(W^{-1}\) and \(\Psi\) estimates preserve the bound.
The growing plane increases at least as
\(e^{k(u-v)/2-O(1)}\) in modulus between the indicated times up to
a fixed constant, giving the last claim in (5). For the decaying
entry the initial norm is \(\exp(o(S))\) and the forcing is bounded.
Converting the moving norm to a strip supremum costs
\(\exp(C\eta S)\). With any one fixed small \(\eta\) these estimates
exclude the extra stop, since both bounds are at most \(\exp(O(S))\).
For the decaying entry now take arbitrarily small fixed \(\eta\)
in this deterministic estimate on the same good events to obtain
\(\exp(o(S))\). This proves (5).

By (5) and \(H=WZ+\Psi\) the growing entry has
\(|H_{-\epsilon}|=o(|P_{-\epsilon}(a(u),0)|)\) on every fixed
radius disk at \(a(u)\), uniformly in \(u\). The same Rouché argument
as in (4) therefore supplies the unique moving nearby zero
\(a(u)+d(u)\), \(d(u)=d_0+o(1)\), on the same local mark. These are
joint zeros: on each local \(b\)-chart the growing root is simple,
so the analytic continuation of the vanishing second entry persists.
Overlaps agree by uniqueness of the nearby zero. No continuation
of an arbitrary second, more distant label is being assumed.

## 2. There is non-negligible decaying derivative on the central line

Suppress the sign \(\epsilon\) in the decaying entry and set
\[
        T_u(t)=Z_u(t)-E_u(t),\qquad g(u)=T_u(A(u)).
\]
Thus \(T_u\) is holomorphic in \(t\) and continuously differentiable
in the *real time* \(u\) by (5). On \(S\le u\le4S\),
\[
 T'_u(t)= i\epsilon K_0(t;a(u),b(u))\,[g(u)+O(e^{-c_1 S})],            \tag{6}
\]
where the prime here means time derivative and \(c_1>0\). Indeed the
noise is negligible by (5), the center error is negligible by Cauchy
and \(\sup|Z|\le e^{o(S)}\), and the decaying plane derivative is
exponentially small there. We claim
\[
              \max_{2S\le u\le3S}|g(u)|\ \ge\ \exp(-o(S)).            \tag{7}
\]
If this fails along a subsequence, that maximum is \(\le e^{-c_2 S}\)
for fixed \(c_2>0\). By (6) and (3), \(T_{2S}\) then has size
\(\le e^{-c_3S}\) on the whole center segment \(A([2S,3S])\),
and on the whole angular strip it has the upper bound \(e^{o(S)}\).
In the rescaled variable \(t/S\), two constants on a fixed disk
slit by a subsegment give exponential smallness on a smaller disk
about its midpoint. For example take a disk centered at \(A(5S/2)/S\)
of radius \(1/3\), slit by its central diameter; the harmonic measure
of the diameter on the disk of radius \(1/6\) on either side is
bounded below by an absolute positive number. A finite chain of
overlapping disks and three circles propagates exponential smallness
to the compact subannulus \(1\le |t|/S\le4\) on a fixed angular
window of width \(6\pi\) centered at \(\epsilon\pi/2\). The disk
chains fit in the original strip with a uniform positive rescaled
margin because \(a_0/S\to0\). The same estimates hold for \(Z_{2S}\).

On the circle \(|t|=2S\), over both determinations, this implies
exponential smallness of \(G(t,b(2S))\). Indeed paths from \(a(2S)\)
to each lifted test point can stay in this compact subannulus with
length \(O(S)\); use the path estimate of (3) for \(W\), the forcing
\(\Psi\) with exponentially small anchor plane and the same ordered
iterations, then integrate \(H\) from the prescribed root value.
All intervening costs are \(\exp(O(\sqrt S))\) times polynomial
factors.

Here is the obstruction from the actual end. In the *unweighted*
scattered field, the sum of the two radial marks is an entire regular
axisymmetric field \(E(t,b)\), not identically zero. Indeed use the
fixed real sphere Green representation as in NSY-01 (5).
Changing radial determination replaces the fundamental solution
\(e^{\epsilon ik\sqrt Q}/(4\pi\sqrt Q)\) by
\(-e^{-\epsilon ik\sqrt Q}/(4\pi\sqrt Q)\), with \(Q=(x-\xi)^2\).
Their sum and the source derivatives are entire in the spatial
variables. The identity holds first at bounded complex angle and
sufficiently large radius where the sign of every source square root
is the radial sign, then by analytic identity. If the entire sum
vanished, the scattered wave on the physical exterior of that sphere
would also be a wave with the opposite radiation condition, hence
zero by the exterior radiation uniqueness theorem and its far-field
expansion. This is impossible for a nonvanishing prescribed plane on
the complete sound-soft wall.

Moreover \(E(t,0)\) cannot vanish identically. The lowest nonzero
homogeneous Taylor term of an entire axisymmetric Helmholtz solution
at the center is harmonic and rotationally invariant, hence a nonzero
multiple of the zonal solid harmonic. On \(b=0\) the spatial square
is zero and \(z=t/2\); the coefficient of \(z^j\) in that harmonic
of degree \(j\), written in \(z,x^2\), is the nonzero leading Legendre
coefficient. Thus the restriction has a nonzero leading term. At a
fixed \(t_*\) with \(E(t_*,0)\ne0\) one has
\(|E(t_*,b(2S))|\) bounded below. The smallness just proved on both
marks of \(|t|=2S\), divided by the square-root weight of size
comparable to \(\sqrt S\), contradicts the maximum principle in \(t\).
This proves (7).

## 3. Normalization transverse to the lifted line

Choose \(u_c\in[2S,3S]\) maximizing \(|g|\) there. Fix constants
\(0<\alpha<\eta\) and put
\[
 M=\max_{S\le u\le4S}e^{-\alpha(u-u_c)^2/S}|g(u)| ,
\]
attained at \(u_*\). Then \(\log M=o(S)\) and
\(u_*-u_c=o(S)\) by (5) and (7). For \(z=x+iy\) in the square
\(|x|,|y|\le S/3\) define
\[
 f_s(z)=\frac{\gamma_s}{M}
      e^{-\alpha(u_*+z-u_c)^2/S}\,T_{u_*+x}(A(u_*+z)),
                 \qquad |\gamma_s|=1,\quad f_s(0)=1 .
\]
The real-line bound is \(|f_s(x)|\le1\). The only nonholomorphic
dependence comes from the real time parameter: by (3), (6),
\[
 |\partial_{\bar z}f_s(z)|
 \le C\delta_s\exp\{C\sqrt{\delta_s(1+|y|)}+\alpha y^2/S\}.           \tag{8}
\]
The segment from \(a(u_*+x)\) to \(A(u_*+z)\) has length
\(\le |y|+1\) in the strip. The Gaussian times \(g\) is at most \(M\)
on the real axis, and the residual \(O(e^{-c_1 S})\) obeys the same
bound after division by \(M\). This use of a moving time parameter
avoids a loss proportional to a previous maximum of the profile.

On the upper and lower half-squares, respectively, set
\(v_s=e^{\pm i\eta z} f_s\). The three nonreal outer edges have
\(|v_s|\le e^{-c_4 S}\) by (5), the Gaussian, \(u_*-u_c=o(S)\)
and the damping \(e^{-\eta|y|}\). Also
\[
           |\partial_{\bar z}v_s|\le C_\eta\delta_s e^{-c_5 |y|}
\]
by (8). On each compact set in either closed half-plane one has
\(|v_s|\le1+o(1)\). To verify it at an interior point \(z_0\) use
Cauchy–Pompeiu on the appropriate half-square with kernel
\[
        \frac{z_0-\bar z_0}{(z-z_0)(z-\bar z_0)} .
\]
The reflected pole is outside and the residue at \(z_0\) is 1.
The absolute boundary integral on the real segment, with the factor
\(1/(2\pi)\), is at most 1 by the Poisson kernel. The three other
edges contribute \(o(1)\). In the area term the kernel is bounded
by \(2/|z-z_0|\) near \(z_0\), and by \(C_R/(1+|x|^2)\) for
\(|x|>2R+2,\ |z_0|\le R\). Its integral with the displayed exponential
decay is uniformly bounded for those \(z_0\), even on approaching the
real axis. The area term tends to zero, proving the assertion.

Thus a subsequence converges uniformly on compact sets to an entire
function \(f\), \(f(0)=1\), with \(|f(x+iy)|\le e^{\eta|y|}\).
Indeed on each fixed disk subtract the Cauchy area transform of
\(\partial_{\bar z} f_s\), uniformly \(o(1)\) there by (8), then use
ordinary normal families and a diagonal sequence.

## 4. Passing the decaying mean condition to the limit

At each \(u\in[S,4S]\) the two actual root values give
\[
        \int_0^{d(u)}H_u(a(u)+v)\,dv=O(e^{-c_6S}).                    \tag{9}
\]
This uses exactly the decaying plane at both endpoints on their common
local mark. No bound on the derivative relative to that plane is used.

Fix a bounded real \(x\), set \(u=u_*+x\), and multiply by
\(B_u=\gamma_s e^{-\alpha(u-u_c)^2/S}/M\). Then, uniformly for complex
\(v\) in any fixed disk,
\[
             B_u\, T_u(A(u)+v)=f_s(x-i\epsilon v)+o(1).              \tag{10}
\]
In fact \(A(u)+v=A(u-i\epsilon v)\), and the real time in the right
side is \(u+\epsilon\Im v\). Changing it back costs \(O(\delta_s)\)
after multiplication by \(B_u\), by (6) on this bounded interval,
(3), and the maximum defining \(M\). The ratios of the Gaussian
factors tend to 1 since \((u-u_c)/S\to0\); the functions on the
right have the proved compact bounds. Replacing \(T_u,A(u)\) by
\(Z_u,a(u)\) in (10) costs \(o(1)\) by (5) and Cauchy. On the short
segments of (9) the Volterra expansion for \(W-I\) now costs
\(O(\delta_s)\) in this same normalization. Its forcing \(\Psi\)
is exponentially small by the decaying anchor. Hence (10) applies
also with \(H_u(a(u)+v)\) on the left.

Taking the limit in (9) gives, for every real \(x\),
\[
                   \int_0^{d_0} f(x-i\epsilon v)\,dv=0 .
\]
The identity holds for complex \(x\) by analyticity. Differentiation
makes \(i\epsilon d_0\) a nonzero imaginary period. Together with
\(|f(x+iy)|\le e^{\eta|y|}\) this makes \(f\) bounded on the whole
plane, hence constant, and the mean forces zero. This contradicts
\(f(0)=1\), proving NTD-01.

## Scope of the obstruction

If the two roots are on opposite local marks, their decaying values
give an extra entire radial term in (9), not controlled by the
exponentially small plane. If the separation diverges, the compact
passage (10) does not control an integral of that length. The argument
also has no second endpoint in the singleton case. It is exactly the
unmodified plane which gives the growing simple zero lattice and the
exponentially small decaying source in (6) and (9). A Herglotz
supplement cannot be dropped from any of these formulas, even if it is
smooth or small at real infinity.
