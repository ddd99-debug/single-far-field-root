# Original mixed-end transition probe: exact reduction and unpaid return energy

Author research, max2, 2026-10-21. **Substantive failure report, not an
accepted fact or a proof of the requested half moment.** The current TASK
authorizes this probe and expressly withholds a native submission. No
verification was requested. All new deductions below are internal parts of
this diagnostic argument, not new predecessors.

The question is the original-measure estimate
\[
 \int_{\mathrm{Mixed}_z}\sqrt{1+|c|}\,d\mu+
 \int_{\mathrm{Mixed}_w}\sqrt{1+|b|}\,d\mu<\infty.                 \tag{T}
\]
The source, component, logarithm, based disk and endpoint probability are
exactly those of **fact_id 62d3bf00a06845a8**, for every hypothetical
distinct equal-data admissible pair in its full scope. No nested-pair
assumption is added. All source integrals use the selected complete smooth
Jordan wall and its actual density for the original coefficient-one plane.

**Outcome.** Two direct closures have been tested: passage through the
narrowing anti-Stokes region, and differentiation of the complete two-row
system. Neither closes (T). There is a sharper reduction than in the older
return probe:

* after a summably small large-sheet contribution is removed, the precise
  unresolved endpoint shells have angular width \(O(T^{-1/2})\);
* native62/native45 zero singular loss makes (T) equivalent to coordinate
  radial \(H^{1/2}\) control and to explicit positive Green energy;
* consequently the uncapped, full-circle **return moment**, on one fixed
  permissible cutoff, is now an equivalent target. The old singular-atom
  countertest to such an equivalence does not apply at this scope.

The first unpaid estimate is (25) below. Its full-source integrand is
(30) on the regular set; the unquotiented term is retained at zeros
of the denominator. The narrowing strip pays a
crossing from a controlled entrance; it does not pay entrances at large
height after excursions through the other coordinate. The actual two-row
derivatives retain the complete cancellation responsible for this cost.
No counterexample satisfying the complete source hypotheses is asserted.

## 1. Fixed objects and the scope of the accepted inputs

Write \(D,\Gamma,G,q,a_0,\rho,S,\pi,s_0\) for the once-selected objects
of native62. Thus \(\overline{B(a_0,\rho)}\subset D\),
\(G=\mathbb C\setminus\overline D\), and
\(\pi:\Delta\to S\) is the original based universal cover. Put
\[
 Z=z\circ\pi,\quad W=w\circ\pi,\quad \mathcal R=R\circ\pi,\quad
 Q=1+\mathcal R-2\log\rho,\quad
 \lambda={ik\over2}e^{-i\alpha},\quad
 \eta={ik\over2}e^{i\alpha}.
\]
Here \(Q\) denotes the disk function; the same formula without composition
will be used on \(S\). It has \(\Re Q>1\). Its powers always use the
right-half-plane logarithm. They never reset the canonical \(R\).

The finite boundary triple is \((b,c,r)\), \(m=d\theta/(2\pi)\), and
\(\mu=\beta_*m\). The two faces and reflection are those of native62:
\[
 \mathrm{Mixed}_z=\{b\in\Gamma,\ c\in G^*\},\quad
 \mathrm{Mixed}_w=\{b\in G,\ c\in\Gamma^*\},\quad
 (b,c,r)\mapsto(\bar c,\bar b,\bar r).
\]
The reflection preserves \(\mu\); it exchanges the two terms in (T).
Both faces have positive mass, and their positive logarithmic Green means
are already established. None of these assertions is a moment bound.

Native62, consuming **45afb76ace565c1e**, gives
\[
 u_z:=\log {|Z-a_0|\over\rho}=P[u_{z,b}],\qquad
 u_w:=\log {|W-\bar a_0|\over\rho}=P[u_{w,b}],              \tag{1}
\]
where \(u_{z,b},u_{w,b}\ge0\) belong to \(L^1(m)\). There is no singular
Herglotz term in either equality. **e4c1af8963ee1d40** supplies the
canonical removable quotient and common logarithm behind this statement.
The normalization is proper over compact subsets of \(G\times G^*\);
properness of either coordinate projection is not supplied.

**0e9e4b0317bb0e20** is used as an analytic proof template only. Its
accepted statement has a hypothetical strictly nested pair. Sections 2
and 5 below rederive the bounded-coordinate majorant and original-circle
comparison directly from native62's equations. They do not relabel 0e9
as an accepted general-pair theorem.

**f783607d295976c1(3)** fixes the integer kernel convention. If \(L_0\)
is a legal local product logarithm and \(R=L_0+2\pi i n\), both kernels
change by \(-inJ/2\). The source factors therefore have the exact form
\[
 P_n=S_++{in\over2}H=p,\qquad
 M_n=S_-+{in\over2}H^\#=p^{-1}.                           \tag{2}
\]
The integer is fixed on the actual connected arriving sheet; it is not
chosen at its endpoint. The scalar equation \(P_nM_n=1\) is not used in
place of the two equations.

The three assigned source reports were read in full. Their fixed-cone
tail calculation, local continuation, source compensation and restriction
map warnings are retained. R007 collars and R008 finite-base logarithm
bounds keep their reviewed historical scope. They do not bound a
coordinate tending to infinity or give growth of the finite-base constant.
The physical-oval topology report does not supply a global separating side
for the current general-pair entrance.

## 2. Uniform source estimate at every bounded source coordinate

This section records the general-scope input actually needed below.
It does not use analyticity of the source wall. Let \(A_0\ge1\) exceed
\(|a_0|\) and \(\sup_\Gamma |a|\), and set
\[
 T_0=(|z|+A_0)(|w|+A_0).
\]
Use exactly native62's series \(J,E_k,E_k^c\) and logarithms \(l_a,l_a^*\).
The coefficient inequality
\((2j)!/(j!)^2\le4^j\), together with \(h_j\le j+1\), gives
\[
 |J(t_a)|\le e^{k\sqrt{T_0}},\qquad
 |E_k(t_a)|+|E_k^c(t_a)|\le C(1+T_0)e^{k\sqrt{T_0}}.       \tag{3}
\]
The normalized source logarithms satisfy
\[
 \sup_{z\in G}\int_\Gamma |l_a(z)|\,|q(a)|\,ds_a<\infty,   \tag{4}
\]
and the reflected bound holds with either density. To see the uniformity
up to a source collision, a finite smooth graph cover gives
\(\operatorname{length}(\Gamma\cap B(z,t))\le Ct\) for small \(t\).
Layer-cake integration bounds \(\int\log^-|z-a|\,ds_a\).
The term \(\log|z-a_0|\) stays away from its pole. In a graph chart with
small slope, exterior vectors \(z-a\) omit a fixed inward cone; their
arguments have a bounded branch. Its difference from the infinity-normalized
branch is a constant integer on each connected chart. Finitely many such
charts, compact off-diagonal continuity, and the \(O(1/|z|)\) logarithm
series at infinity prove (4), including the imaginary parts.

The COMPLETE two equations in native62 now imply
\[
 |p|+|p|^{-1}\le
 C(1+T_0)(1+|R|)e^{k\sqrt{T_0}}.
\]
Because \(1+|R|\le C_\rho|Q|\), for each fixed \(B\ge1\) one obtains
\[
 |\Re F|\le a_B\sqrt{1+|F|}+b_B+\log|Q|,
 \qquad F=\eta w,\quad |z|\le B,                         \tag{5}
\]
with finite \(a_B,b_B\ge0\) depending on the fixed source and \(B\).
The reflected formula has \(F=\lambda z\) and \(|w|\le B\).
All one-sided finite endpoint traces obey the same inequality by native62.
No local nonzero \(q(b)\), amplitude denominator, or angular asymptotic was
used to obtain (5).

For \(0<\theta<1\), the positive harmonic function \(\Re Q^\theta\) obeys
\[
 \cos(\pi\theta/2)|Q|^\theta\le\Re Q^\theta.
\]
Its disk means and Fatou give, for the original endpoint law,
\[
 \int |1+r-2\log\rho|^\theta\,d\mu
 \le {\Re Q(0)^\theta\over\cos(\pi\theta/2)}
 =:C_\theta<\infty.                                    \tag{6}
\]
This keeps every actual integer. It does not use zero singular loss.

## 3. What zero singular loss changes: an exact energy target

Put
\[
 Y=W-\bar a_0,\quad f=|Y|^{1/2},\qquad
 \mathcal E=e^{\mathcal R/2}.
\]
Both \(Y\) and \(\mathcal E\) are nowhere zero. The latter notation is
local to this report and is distinct from the kernel \(E_k\).
By (1), Jensen's inequality for the Poisson probability gives
\[
 |Y(\zeta)|^{1/2}
 =\rho^{1/2}\exp\!\left({1\over2}P[u_{w,b}](\zeta)\right)
 \le P[|c-\bar a_0|^{1/2}](\zeta).                     \tag{7}
\]
If the boundary integral is finite, its circle average bounds every
radial mean on the left. If it is infinite, Fatou applied to the finite
endpoint limits forces the liminf of the radial means to be infinite.
Since \(f\) is subharmonic, its radial means increase. In the extended
nonnegative sense,
\[
 \int |c-\bar a_0|^{1/2}\,d\mu
 =\sup_{0<r<1}\int_{\mathbb T}|Y(r\xi)|^{1/2}\,dm(\xi). \tag{8}
\]
Changing \(|c-\bar a_0|^{1/2}\) to \(\sqrt{1+|c|}\) changes finiteness
by at most an additive constant. Outside \(\mathrm{Mixed}_z\), the
coordinate \(c\) lies on the compact \(\Gamma^*\). Thus the first term
of (T) is finite if and only if (8) is finite. Reflection gives the
same condition for the other term.

This is a statement about coordinate \(H^{1/2}\) means, equivalently
the \(H^1\) means of the canonical square root
\(\rho^{1/2}e^{L_w/2}\). It is not a mean theorem for arbitrary source
tests.

For \(r<1\), let
\[
 G_r(0,\zeta)=\log{r\over|\zeta|}.
\]
The normalization is \(-\Delta G_r=2\pi\delta_0\). Direct Green
representation and
\(\Delta |Y|^{1/2}=\tfrac14|Y|^{-3/2}|W'|^2\) yield
\[
 \int_{\mathbb T}|Y(r\xi)|^{1/2}dm
 =|Y(0)|^{1/2}
  +{1\over8\pi}\int_{|\zeta|<r}
       G_r(0,\zeta)|Y|^{-3/2}|W'|^2\,dA.               \tag{9}
\]
There are no zeros of \(Y\), so the integrand is smooth away from the
Green pole. Deleting a small circle about zero and applying Green's
second identity proves (9); the small-circle term tends to \(f(0)\).
Monotone convergence in \(r\), followed by (8), proves that (T) is
equivalent to
\[
 \int_\Delta\log{1\over|\zeta|}
       |W-\bar a_0|^{-3/2}|W'|^2\,dA<\infty.           \tag{10}
\]

There is also a canonical-product form. At an endpoint at least one
coordinate belongs to its compact source wall, and both distances from
the interior anchors are bounded below by \(\rho\). Consequently
\[
 |\mathcal E_b|=\sqrt{|b-a_0||c-\bar a_0|}
\]
is comparable to the appropriate large-coordinate half weight on each
Mixed face, with a bounded Corner contribution. Moreover
\(\log|\mathcal E|=\tfrac12P[u_{z,b}+u_{w,b}]+\log\rho\).
Repeating Jensen and Green, now with
\(\Delta|\mathcal E|=\tfrac14|\mathcal E||\mathcal R'|^2\), gives
\[
 (T)\quad\Longleftrightarrow\quad
 \mathcal E\in H^1(\Delta)
 \quad\Longleftrightarrow\quad
 \int_\Delta\log{1\over|\zeta|}
        |\mathcal E|\,|\mathcal R'|^2\,dA<\infty.       \tag{11}
\]
All these are equivalent targets, not newly established finite bounds.

This is the precise update to GM4ef007853b3eb38a. Its old example with
a common singular Herglotz atom cannot satisfy (1). At the present
scope, discarding a cap is no longer automatically a stronger *coordinate*
problem: (8) proves the equivalence. Without (1), that earlier warning
was correct. No old finding or fact has been overwritten.

## 4. The unresolved shells really have width \(O(T^{-1/2})\)

Fix \(B\) larger than \(\sup_\Gamma|a|\), and fix \(0<\theta<1\) and
\(\varepsilon>0\). For \(T_j=2^j\) sufficiently large define
\[
 \begin{split}
 A_j={}&\{(b,c,r)\in\mathrm{Mixed}_z:
       T_j\le |c|<2T_j,\ 
       \log|1+r-2\log\rho|>\varepsilon\sqrt{T_j}\},\\
 C_j={}&\{(b,c,r)\in\mathrm{Mixed}_z:
       T_j\le |c|<2T_j\}\setminus A_j.
 \end{split}
\]
Equation (6) implies
\[
 \mu(A_j)\le C_\theta e^{-\theta\varepsilon\sqrt{T_j}},
 \qquad \sum_j\sqrt{T_j}\mu(A_j)<\infty.               \tag{12}
\]
Thus, after a finite bounded-coordinate contribution,
\[
 \int_{\mathrm{Mixed}_z}\sqrt{1+|c|}\,d\mu<\infty
 \quad\Longleftrightarrow\quad
 \sum_j\sqrt{T_j}\,\mu(C_j)<\infty.                   \tag{13}
\]
On \(C_j\), (5) gives
\[
 |\Re(\eta c)|\le D_B\sqrt{T_j},\qquad
 |\eta c|\asymp T_j.                                 \tag{14}
\]
The constant also depends on the fixed \(\varepsilon\). Hence the relative
angular width is \(O(T_j^{-1/2})\), not a fixed cone with constants later
sent to zero. This is the finite reduction used in this probe.

For large \(j\), split by the sign of \(\Im(\eta c)\).
On the positive sign use \(s=\sqrt{-i\eta w}\), and on the negative sign
use \(s=\sqrt{i\eta w}\), with \(\Re s>0\). These are holomorphic on
the corresponding sectorial coordinate neighborhoods. If \(s=x+iy\),
\[
 x^2={|\eta w|+|\Im(\eta w)|\over2},\qquad
 |y|={|\Re(\eta w)|\over2x}.
\]
Thus (14) becomes
\[
 c_1\sqrt{T_j}\le x\le c_2\sqrt{T_j},\qquad |y|\le D. \tag{15}
\]
On an interior shell with \(|z|<B\),
\(T_j/4<|w|<4T_j\), and \(\log|Q|<\varepsilon\sqrt{T_j}\),
the same calculation gives a fixed strip width, with enlarged constants.
No univalence, finite degree or finite number of lifted components is
implied by this statement.

The \(Q\) cutoff itself has a valid finite-domain hitting estimate.
On a component of \(\{|Q|<L\}\cap r\Delta\) containing zero, use
\(\Re Q^\theta\) as a positive harmonic barrier. Its value on the
\(|Q|=L\) portion is at least
\(\cos(\pi\theta/2)L^\theta\). Harmonic representation therefore
bounds the probability of hitting that portion before the other boundary
by \(C_\theta L^{-\theta}\). Regular approximations handle exceptional
levels. With \(L=e^{\varepsilon\sqrt{T_j}}\), this is summable with
the weight in (13). It does not estimate exits through \(|Z|=B\).

For a genuine strip-contained passage starting at \(x\le a<L\), choose
\(0<\kappa D<\pi/2\). The positive harmonic function
\[
 h_L(s)={e^{\kappa(x-L)}\cos(\kappa y)\over\cos(\kappa D)}
\]
is at least one on \(x=L\). Composing with the holomorphic \(s\) and
using harmonic measure proves
\[
 \Pr_{\zeta_0}\{\hbox{hit }x=L\hbox{ before other passage boundary}\}
 \le {\exp[-\kappa(L-x(\zeta_0))]\over\cos(\kappa D)}. \tag{16}
\]
This proof works on a lifted component and does not require injectivity
of \(w\). It is an estimate from its **specified entrance point**.
If that entrance already has \(x\) close to \(L\), it supplies no small
factor. Returning through \(|Z|=B\) at such a height is precisely an
unpaid entrance. Projecting the picture to a planar strip and starting
afresh at a low point would change the measure in (T).

## 5. The exact original return moment at the general native62 scope

Here the analytic majorant from 0e9 is proved at the scope in section 1.
For (5) write \(a=a_B,b=b_B\), put
\[
 \tau={1\over16(a+1)},\quad \epsilon=8\tau^2,\quad c={\tau\over\sqrt2},
\]
and define the entire function by even series
\[
 C_\tau(F)=\cosh(\tau\sqrt{-iF})+\cosh(\tau\sqrt{iF}).
\]
The notation denotes the entire series, not a square-root selection.
The following pointwise inequality follows from (5):
\[
 e^{c\sqrt{|F|}}\le
 4\Re C_\tau(F)+18e^{1+\epsilon b}\Re Q^\epsilon.       \tag{17}
\]
For completeness let \(t=|F|\), \(\ell=\log|Q|\ge0\).
If \(t\ge\tau^{-2}\) and \(\sqrt t\ge8\tau(b+\ell)\), choose the sign
of \(iF\) with nonnegative real part and its square root \(u+iv\),
\(u\ge0\). Then \(u\ge\sqrt{t/2}\),
\(|v|=|\Re F|/(2u)\), and
\(\tau|v|\le\tau a+1/(8\sqrt2)<1/4\).
Writing the other summand as \(\cos(\tau(u+iv))\) gives
\(\Re C_\tau(F)\ge\tfrac14e^{c\sqrt t}-2\).
If either condition fails,
\(\sqrt t\le\tau^{-1}+8\tau(b+\ell)\).
Both \(e^{c\sqrt t}\) and
\(\tfrac12|C_\tau(F)|\) are at most
\(e^{1+\epsilon b}|Q|^\epsilon\).
These two cases give (17) using
\(|Q|^\epsilon\le2\Re Q^\epsilon\).

It follows, after multiplying by \(e^c\) and reducing the exponent
by the fixed comparison between \(1+|w|\) and \(1+|\eta w|\), that a
globally real harmonic function \(H_B\) on \(S\) satisfies
\[
 H_B\ge e^{\gamma_B\sqrt{1+|w|}}>0
 \quad\hbox{where } |z|\le B,\qquad \gamma_B>0.         \tag{18}
\]
Its explicit expression is
\(e^c[4\Re C_\tau(\eta w)+18e^{1+\epsilon b}\Re Q^\epsilon]\).
Positivity elsewhere is not asserted. This construction used only
native62's complete source equations and the estimates proved in section 2.

Choose \(B>\max(1,|Z(0)|,\sup_\Gamma|a|,|a_0|+\rho)\) outside the
countable critical-modulus set of \(Z\), and transverse \(r_n\uparrow1\).
For one such \(r\), let \(\Omega_{B,r}\) be the component of
\(\{|\zeta|<r,\ |Z|<B\}\) containing zero. Write \(A_{B,r}\) for its
artificial boundary \(|Z|=B\), \(L_{B,r}\) for its remaining
\(|\zeta|=r\) boundary, and \(\omega_{B,r}\) for its harmonic measure
from zero. The critical points of nonconstant \(Z\) are isolated and
countable. At a permissible \(B\), its modulus level is a smooth
real-analytic one-dimensional manifold. Regular values of the radius
on that level provide the transverse sequence; constant-radius
components add only countably many exceptions. Compactness on each
closed smaller disk gives a finite arc cover, so the chosen domain
has piecewise smooth boundary with finitely many corners. A logarithmic
barrier at each corner gives it zero harmonic measure. These are
domains in the original disk.

Set
\[
 f(\zeta)=|W(\zeta)-\bar a_0|^{1/2},\qquad
 h_r=P_{r\Delta}[f|_{r\mathbb T}],\qquad
 J_{B,r}=\int_{A_{B,r}}h_r(a)\,d\omega_{B,r}(a).
\]
The datum of \(h_r\) is on the ENTIRE original circle. Its value on an
artificial boundary includes every subsequent excursion and return.
Harmonic representation gives the exact splitting
\[
 M_r:=\int_{\mathbb T}f(r\xi)dm
 =\int_{L_{B,r}}f\,d\omega_{B,r}+J_{B,r}.              \tag{19}
\]
Since \(f\le C_BH_B\) on \(|Z|\le B\), (18) and the mean of \(H_B\)
on \(\Omega_{B,r}\) imply
\[
 0\le M_r-J_{B,r}\le C_BH_B(s_0),\qquad
 \int_{A_{B,r}}f\,d\omega_{B,r}\le C_BH_B(s_0).        \tag{20}
\]
Therefore (8) proves, for this one fixed permissible \(B\),
\[
 (T)\quad\Longleftrightarrow\quad
 \sup_n J_{B,r_n}<\infty.                             \tag{21}
\]
This is a general-pair argument written here, not an application of
0e9 with a changed hypothesis. No limiting artificial-boundary law or
conditioned endpoint measure has been substituted.

For clarity there is an exact positive representation of the unpaid
return. Define on \(r\Delta\)
\[
 \mathcal G_{B,r}(\zeta)=
 \int_{A_{B,r}}G_r(a,\zeta)\,d\omega_{B,r}(a),\qquad
 G_r(a,\zeta)=\log\left|
 {r^2-\bar a\zeta\over r(\zeta-a)}\right|.
\]
Cancellation of the pole followed by harmonic representation gives
\[
 \mathcal G_{B,r}
 =G_r(0,\cdot)-\mathbf1_{\Omega_{B,r}}G_{\Omega_{B,r}}(0,\cdot),
 \qquad 0\le\mathcal G_{B,r}\le G_r(0,\cdot)            \tag{22}
\]
off boundary sets of area zero. For a point outside \(\Omega_{B,r}\),
the first Green function is harmonic in its starting variable on
\(\Omega_{B,r}\). For a point inside, subtracting the domain Green
function removes its pole. The outer-circle Green value is zero in
both cases. This proves (22).

Apply the disk Green formula for \(f\) at \(a\in A_{B,r}\) and
integrate. Every term is nonnegative, and Tonelli is valid at this
finite radius. One obtains
\[
 J_{B,r}=I_{B,r}+{1\over8\pi}
  \int_{r\Delta}\mathcal G_{B,r}
       |W-\bar a_0|^{-3/2}|W'|^2\,dA,\quad
 I_{B,r}=\int_{A_{B,r}}f\,d\omega_{B,r}.               \tag{23}
\]
The first term has the uniform bound (20). Thus the first unpaid
inequality in this version of the proof is exactly
\[
 \boxed{\displaystyle
 \sup_n\int_{r_n\Delta}\mathcal G_{B,r_n}
       |W-\bar a_0|^{-3/2}|W'|^2\,dA<\infty.}         \tag{25}
\]
By (21)-(23) this is equivalent, not just sufficient, for (T).

This does not retroactively delete the high-level flux in the older
*capped* identity: that identity still has its negative cap-boundary
term. Here the uncapped function is smooth and bounded on each fixed
\(r\Delta\), and its limiting mean is identified with the boundary
moment by the new input (1). Both reasons are necessary. No limit
exchange from a truncated Fubini formula has been used.

## 6. Both full source rows in the missing energy

This is the second direct attempt. On \(S\) put
\[
 T_a=R+l_a(z)+l_a^*(w),\quad
 D_a^+=E_k'(t_a)-J'(t_a)T_a/(4\pi),\quad
 D_a^-=(E_k^c)'(t_a)-J'(t_a)T_a/(4\pi).
\]
The exact canonical identity implies
\[
 dT_a={dz\over z-a}+{dw\over w-\bar a}.                \tag{26}
\]
There are no discarded integer derivatives: the integer is locally
constant while the full \(R\) is differentiated as in (26).
For \(f_+=q,f_-=\bar q\), define
\[
 \begin{split}
 A_z^+&=\lambda p-
   \int_\Gamma[(w-\bar a)D_a^+-J(t_a)/(4\pi(z-a))]q\,ds,\\
 A_w^+&=\eta p-
   \int_\Gamma[(z-a)D_a^+-J(t_a)/(4\pi(w-\bar a))]q\,ds,\\
 A_z^-&=-\lambda p^{-1}-
   \int_\Gamma[(w-\bar a)D_a^--J(t_a)/(4\pi(z-a))]\bar q\,ds,\\
 A_w^-&=-\eta p^{-1}-
   \int_\Gamma[(z-a)D_a^--J(t_a)/(4\pi(w-\bar a))]\bar q\,ds.
 \end{split}                                                    \tag{27}
\]
On compact product-interior sets differentiation under the complete
integral is justified by uniform holomorphy. Pullback to the original
disk gives
\[
 A_z^\pm Z'+A_w^\pm W'=0.
\]
With
\(\mathsf D=|A_w^+|^2+|A_w^-|^2\) and
\(\mathsf N=|A_z^+|^2+|A_z^-|^2\), the undivided identity is
\[
 \mathsf D\,|W'|^2=\mathsf N\,|Z'|^2.                 \tag{28}
\]
The expressions for its denominator, in native62's regular-part notation,
are exactly
\[
 A_w^+=V_w-{R H_w\over4\pi}-{H\over4\pi(w-\bar a_0)},\qquad
 A_w^-=V^\#_w-{R H^\#_w\over4\pi}
                         -{H^\#\over4\pi(w-\bar a_0)}.           \tag{29}
\]
On \(\{\mathsf D>0\}\), the integrand in (25) is therefore
\[
 \mathcal G_{B,r}|W-\bar a_0|^{-3/2}
             {\mathsf N\over\mathsf D}|Z'|^2.          \tag{30}
\]
At a zero of \(\mathsf D\), the formulation remains (28) and the
unquotiented integrand in (25). This report does not remove those points
or assert their absence. A small denominator alone is not evidence of a
divergent invariant energy; \(Z'\) can compensate it.

The corresponding canonical-product identity is also undivided:
\[
 \mathsf D|\mathcal R'|^2
 =\sum_{\pm}\left|
 {A_w^\pm\over Z-a_0}-{A_z^\pm\over W-\bar a_0}
 \right|^2|Z'|^2.                                    \tag{31}
\]
It follows by multiplying
\(\mathcal R'=Z'/(Z-a_0)+W'/(W-\bar a_0)\)
by each \(A_w^\pm\). Thus (11) retains the same complete source
cancellation in a different intrinsic weight.

Absolute kernel estimates bound complete integrals above. They do not
bound the two simultaneous differences (29) below, or estimate (30)
with its original Green weight. The nonconstant physical phase ratio
\(\bar q/q\) on a legal regular arc does not identify these transforms
at a remote complex \(w\) with pointwise source values.

Nor does integration around the single complete wall turn (29) into a
positive density. For \(K_a^+=E_k(t_a)-J(t_a)T_a/(4\pi)\) and a
positive unit-speed parameter with \(\tau=\gamma'\),
\(\partial_sK_a^+=-\tau(K_a^+)_z-\bar\tau(K_a^+)_w\).
The closed, single-valued source logarithms give
\[
 A_w^+=\eta p-\int_\Gamma K_a^+(\tau q)'\,ds
                    +\int_\Gamma\tau^2q(K_a^+)_z\,ds. \tag{32}
\]
The minus row has its full analogous expression. Both terms on the
right are complex complete-source terms; the integration by parts
does not leave a nonnegative local quantity. This is where the actual
single-wall support has been used and where an additional source estimate
is still needed.

## 7. Why the available Jacobian and tract arguments stop

There are two separate failures to check, not a generic claim that
transversality or harmonic measure cannot work.

First, native45's successful joint-infinity variables are
\[
 r_*=\pm e^{R/2},\qquad v={z-a_0\over r_*}.
\]
Its nonzero main Jacobian is uniform on a compact
\(K\Subset\mathbb C^*\) away from actual angular-amplitude zeros,
with both coordinates tending to infinity and
\(1+|n|\le|r_*|^{1/4}\). At a finite-coordinate end with
\(|w|\asymp T\) instead,
\[
 |r_*|\asymp T^{1/2},\qquad |v|\asymp T^{-1/2},\qquad
 {a-a_0\over r_*v}={a-a_0\over z-a_0}.                \tag{33}
\]
The last ratio is not uniformly small over the complete source.
The compact-angular Taylor expansion has left its domain.
At \(z\to b=\gamma(s_0)\), the collision zone
\(|z-b|,|s-s_0|=O(T^{-1})\) even keeps \(t_a=O(1)\).
An all-source large-Hankel-argument substitution fails there. A matched
expansion might be possible, but has not been derived with both rows,
all remote arcs and actual integers retained.

There is a quantitative sheet mismatch as well. Here the native45
cutoff would be \(n=O(T^{1/8})\). On a finite source chart and a fixed
large-\(w\) sector the reference imaginary logarithm is bounded, so
\(|n|\le C(1+|Q|)\). The moment (6) alone supplies only
\[
 \mu\{|n|>T^{1/8}\}\le C_\theta T^{-\theta/8},\qquad \theta<1. \tag{34}
\]
This bound is not summable with the \(\sqrt T\) dyadic weight. Even
a hypothetical extension of the Jacobian error criterion to
\(n=o(T^{1/4})\) would not fix that summation by this argument.
Equation (34) is an inadequacy of the available estimate, not a lower
bound or a claim that the actual bad-sheet mass is large.

Second, on any original regular common branch the two row gradients
annihilate the same nonzero tangent, so their ambient determinant
vanishes. Proving it nonzero in a transition region would **exclude**
the original component there; it is not a free parametrization theorem
that can be assumed while keeping the branch. The exact rank test
therefore exposes the missing analytic content of a proposed vector
implicit-function shortcut.

The strip argument (16) does work without a planar graph or bounded
projection degree. Its limitation is instead its entrance law. The
original domain can leave \(|Z|<B\), acquire large \(W\) while both
coordinates are unbounded, and reenter at a high strip coordinate.
This sentence describes a possibility not excluded by the current
hypotheses; it is not a constructed physical trajectory. Formula (19)
retains exactly the contribution whose exclusion would be needed.
Using an auxiliary disk covering a favorable strip component supplies
another harmonic measure, not the original law in (13).

I also checked the old countertests rather than importing their
conclusions. The common-singular-atom exponential model fails native45;
an abstract geometrically killed return chain is not a source system.
Neither refutes (T). No legitimate countertest at all the actual-source
hypotheses emerged, and no physical construction was attempted.

## 8. Downstream meaning and reassessment

The strongest finite reduction obtained here is the original-measure
dyadic sum (13), together with the equivalent original return energy
(25). There is no proof that either is finite. The full-source
expressions (27)-(32) exhibit the exact unbounded weighted transport,
rather than replacing it with an arbitrary probability or a convenient
local covering.

If (T) were later established, (11) would give a positive harmonic
majorant for \(|e^{\mathcal R/2}|\) on this same disk. For the finite
point-pole pullbacks in the assigned two-color report, the complete kernel
bound has
\[
 \log^+|h^S|\le C\bigl(1+\sqrt{(|z|+A)(|w|+A)}
                           +\log(1+|R|)\bigr).
\]
The interior-anchor distances are uniformly bounded below, so the square
root on the right is at most \(C|e^{R/2}|\). The canonical \(Q\) bounds
control the logarithmic term. This explains the legitimate log-growth
consumer of the requested moment. It still does not give absolute
integrability of \(h^S\), of a complete test/source product, or two-color
source annihilation. No such conclusion is claimed here.

**Route worth continuing: uncertain.** The zero-loss upgrade gives a
cleaner exact target than the earlier signed-cap diagnosis. Nevertheless,
repeating a planar strip crossing estimate, unweighted return contraction,
or fixed-slice order argument does not address (25). A further allocation
should be tied to an actual-source bound for (30), a complete finite-coordinate
two-row asymptotic with its exceptional sets and original entrance weights,
or a concrete theorem controlling those same entrance weights. Merely
asking for the desired return inequality again would not be a new mechanism.
The project target and full mixed-source compensation remain open.

## 9. Complementary primary screen: read and checked at its interfaces

The completed 250-line
literature/notes/mixed_end_antistokes_harmonic_measure_screen.md
was read in full before closing the round. It is advisory and supplies
no fact premise. Its narrowing calculation agrees with (12)-(15); no
novelty is claimed for that calculation independently of this diagnostic.

I separately read the 2019 accepted manuscript of Barański--Fagella--
Jarque--Karpińska, *Escaping points in the boundaries of Baker domains*,
Theorem 2.3, the harmonic-measure definition following it, and the complete
hyperbolic and simply parabolic proof of Lemma 3.1 (text lines 300-345 and
511-746 of the shared accepted text). Theorem 2.3 requires a conformal
map \(\Phi:\Delta\to\mathbb C\), an open \(V\subset\Phi(\Delta)\),
a boundary set \(A\), a distance normalization, and a lower bound
\(\beta\) for the length spent in \(V\) by **every** image path from zero
to \(A\). Its estimate has an exponential factor
\(\exp(-\pi\beta^2/\operatorname{area}V)\).
The paper's application pays those conditions using its dynamical
coordinates, bounded overlap and a boundary parameter comparison.
[Accepted manuscript](https://diposit.ub.edu/bitstreams/b9cb8958-7aa2-46f8-ab85-ec930c7869da/download)

Those conditions are not proved for the current source normalization.
Our elementary barrier (16) avoids a univalence assumption, but it still
requires the specified entrance to the lifted strip. It cannot erase
\(J_{B,r}\). Thus the paper has not supplied an additional estimate for
(25). I have not read Pommerenke's original proof of the theorem quoted
there, and no black-box application of it is made in this report.

Sub5 also checked the direct-tract version of Aspenberg--Bergweiler's
angular concentration theorem. I have read sub5's exact hypothesis
audit, not that separate author's full paper this round. The alleged
application would first need an actual scalar holomorphic growth tract
with constant-modulus sides, plus growth on its common parameter.
The two-row zero component has not been identified with such a tract.
Since no result from that paper is imported here, its unverified
application is not used to strengthen either the failure claim or a
mathematical conclusion.

The screen therefore does not close either direct attempt. It also does
not contradict the zero-loss equivalence in section 3: its warning about
arbitrary entire compositions remains valid, whereas (7)-(11) concern
these particular zero-free coordinates and their canonical product.

## 10. Reading and evidence ledger

* TASK, fixed PROBLEM and current GUIDANCE were read; TASK was reread
  during the probe. No gate, goal, model, account, actor or physical
  construction was opened.
* The entire 240-line finite-coordinate source report, 209-line common
  component screen and 270-line native/two-color source revisit were read,
  with initially truncated portions read separately.
* Fresh full statements: native62, native45, native0e9, nativee4 and
  nativef783. Proof reading used native62 sections 6-9; native45 sections
  1-2 and 4-6; native0e9 all five sections; nativee4 actual file sections
  2-3; nativef783 steps 1-2. No claim is made to have reverified the five
  complete theorems or all their external dependencies.
* The own prior return finding GM4ef007853b3eb38a was recovered through
  indexed memory and its full relevant argument read. It is awareness,
  not a predecessor. The topology audit was read for its separating-side,
  properness and scope interfaces; its old singular-loss status is
  superseded by native45. C093-C095's local input, actual same-plane
  illumination and complete feedback lessons are retained at their
  three-dimensional scope, not imported as planar facts.
* A targeted theorem search for the endpoint/Hardy/Green interface returned
  Poletsky-Stessin Hardy results whose stated extra domains or \(p>1\)
  hypotheses were not used. The needed disk formulas are proved above.
* Re-read the existing local Xianjing Dong--Shuangshuang Yang,
  *Nevanlinna theory via holomorphic forms*, arXiv:2201.02360v4,
  section 2.2 and the complete Lemma 3.1 statement/proof in section 3.1.2.
  The arXiv version page still lists v4 (5 July 2022) and the journal
  reference Pacific J. Math. 319 (2022), 55-74. The lemma uses
  \(-(\Delta/2)g_D=\delta_o\) and
  \(\int_{\partial D}u\,d\omega-u(o)=\frac12\int_Dg_D\Delta u\,dA\)
  on a relatively compact piecewise smooth domain for a \(C^2\) function
  (with its stated allowance for polar singularities). Only the smooth
  finite-disk case is relevant here, with \(g_D=G_D/\pi\), and it was
  proved directly in (9) and (23). No special holomorphic-form exhaustion
  is assumed for \(S\). A targeted correction search found no applicable
  correction; this is not a guarantee of its absence.
* The complementary sub5 narrowing-tract screen and the additional
  accepted-paper passages were subsequently read at the precise scope
  recorded in section 9. No theorem from the advisory screen is a premise.

No mathematical computation was required. No new fact was submitted.
The manuscript is a coherent failure boundary for the assigned probe,
not a stopping judgment on the main mathematical problem.
