# Independent reconstruction 002-B: boundary matching and continuation

This continues Part A with the exact actual-source hypotheses and fixed
Banach space. It supplies the entire local continuation chain, not an
exclusion of any end or measure class.

## B1. Boundary-initial existence and uniqueness on the WHOLE actual arc

At \(b_0=b(t_0)\), flatten the smooth arc only by a real coordinate rotation
and translation, so it is \(y=h(x)\), \(h(0)=h'(0)=0\). A sufficiently small
cap on the given exterior side is simply connected and quasiconvex, with
path lengths at most a constant times distance. This follows by joining
points with two vertical segments and a horizontal segment above the
intervening Lipschitz graph (reverse the direction for a lower cap).
No analytic flattening of an unknown smooth wall is used.

A bounded holomorphic Banach-valued function continuous to that cap has
an interior primitive. The path bound makes its limit at \(b_0\) unique.
Subtract that limit. For cap diameter \(O(r)\),
\[
                   \|\mathcal P f\|_\infty\le Cr\|f\|_\infty.
\]
Consequently \(Z\mapsto Z_0+\mathcal P(G(z,Z))\) is a self-map of the
\(\varepsilon\)-ball in the continuous-on-closure holomorphic functions
when \(CrK<\varepsilon\), and is a contraction when \(CrL_G<1\).
This constructs the solution without evaluating \(\phi\) on the other
side of the wall. Uniform convergence and \(Z'=G(z,Z)\) yield a derivative
continuous to the edge.

By integrating along offset curves and passing to the edge, its trace obeys
\[
                  \frac{dZ(b(t))}{dt}=\tau(t)G(b(t),Z(b(t))).
\]
The actual complete \(F_t,C_t,Y(t)\) obey exactly the same equation on the
WHOLE assumed open \(P=0\) interval, by (A5)--(A8), with the same initial
state. Continuity keeps them in the same state ball after shrinking.
Real Banach-space Gronwall uniqueness, separately in both orientations
from \(t_0\), identifies the states on an open boundary interval:
\[
                 Z(b(t))=(F_t,C_t,\bar b(t),\bar g(t)).       \tag{B1}
\]
A zero set of positive measure, a nonisolated zero, or vanishing jets at
one point would not supply this ordinary differential equation on the
intervening gaps. None is substituted for the open interval.

Now \(z\mapsto C_2^z(Y(z))\) is scalar holomorphic in the cap and continuous
to its smooth edge. By (B1) and the original second phase, its entire
edge trace is zero. Glue it to zero on the other side. Morera's theorem
applies: split triangles across the rectifiable smooth edge, approximate
the cut from both sides, and cancel the identical continuous traces.
The glued function is holomorphic and zero on an open set, hence zero.
This proves \(C_2(Y)=0\) for the ACTUAL matched solution.
It does not prove invariance of this constraint for arbitrary states.

## B2. Correct side, full Schwarz function, and the SAME graph

Set \(\sigma_0=Y_1\) on the cap. Equation (B1) gives
\[
 \sigma_0(b(t))=\bar b(t),\qquad
 \sigma_0'(b(t))=\bar\tau(t)/\tau(t)\ne0.                     \tag{B2}
\]
Uniform closeness of \(\sigma_0'\) to its value at \(b_0\), together with
the quasiconvex path bound, gives
\[
 |\sigma_0(z)-\sigma_0(\zeta)-\sigma_0'(b_0)(z-\zeta)|
 \le C\sup|\sigma_0'-\sigma_0'(b_0)|\,|z-\zeta|.
\]
Choose the coefficient smaller than \(|\sigma_0'(b_0)|\).
This proves injectivity up to the edge. The antiholomorphic map
\(r_0=\overline{\sigma_0}\) fixes the arc, maps its tangent \(\tau\) to
\(\tau\), and maps its normal \(i\tau\) to \(-i\tau\).
Thus its image is on the OTHER physical side. A \(C^1\) extension in
a flattened real boundary chart and the real inverse function theorem
give a one-sided collar in its image; there is no appeal to an already
analytic wall.

On that interior collar define
\[
                 \sigma_i(z)=\overline{\sigma_0^{-1}(\bar z)}.
\]
It is holomorphic with the same boundary trace \(\bar z\).
The preceding Morera gluing gives a full holomorphic \(\sigma\).
With \(\tau_0=\tau(t_0)\),
\[
 W(z)=\frac12\left(\frac{z-b_0}{\tau_0}
                +\frac{\sigma(z)-\bar b_0}{\bar\tau_0}\right)
\]
is real on the actual arc and satisfies \(W'(b_0)=1/\tau_0\).
Its local holomorphic inverse parametrizes that actual smooth arc by a
real interval. The original wall is therefore real analytic locally.

On the interior side, \(r(z)=\overline{\sigma(z)}\) is in the exterior cap.
The formula
\[
                \phi_i(z)=\overline{Y_2(\overline{\sigma(z)})}       \tag{B3}
\]
is holomorphic and has boundary trace \(\phi(b(t))\), by (B1).
Moreran gluing therefore continues the ORIGINAL graph. The argument
does not select a different zero root at an intersection or a different
arriving layer.

## B3. Histories, original densities, and both mixed fields

After (B3), \(X\) and \(v\) are holomorphic on a full disk. Ordinary
Banach-valued Picard with the same full initial state extends \(Z\)
to that disk. Its exterior restriction agrees with the cap solution
by the same local uniqueness (or the boundary primitive contraction).
In particular the full histories, including their remote source terms,
are analytic in the endpoint \(z\).

Since \(\sigma'\ne0\), choose \(T=(\sigma')^{-1/2}\) with \(T(b_0)=\tau_0\).
Equation (B2), \(|\tau|=1\), and continuity imply \(T(b(t))=\tau(t)\).
Therefore
\[
 q_{\rm an}=2iTL_1,\qquad \bar q_{\rm an}=2iTL_2               \tag{B4}
\]
extend the ORIGINAL two density traces. The second notation means the
extension of the conjugate boundary trace; it is not conjugation at
a complex point. The primitive \(u(z)=\int_{b_0}^z d\zeta/T(\zeta)\)
has \(u(b(t))=t-t_0\) and nonzero derivative. Its inverse supplies analytic
arclength extensions. Factorial derivative bounds follow from Cauchy's
formula AFTER this continuation; they are not assumed source estimates.

Separate the endpoint and field variables in \(F^z(\xi)\). Define
\[
                         \mathcal U_j(z,w)=F_j^z(z,w).        \tag{B5}
\]
This is jointly holomorphic on a smaller full mixed product.
Equations (A2), (B1) identify its edge trace with the original
\(U_{j,n}^{ee}\) for EVERY local \(w\). Their difference is holomorphic
on the exterior side with continuous zero edge trace; the same zero
gluing argument gives equality there. Hence (B5) extends BOTH actual
mixed phases, not only their zero graph.

One may verify its PDE directly. The extra endpoint contribution to
\(\mathcal U_{j,zw}\) is
\[
 -J'((\xi_1-z)(\xi_2-Y_1))(\xi_1-z)L_j\big|_{\xi_1=z}=0.
\]
The remaining contribution is \(F_{j,12}=-\kappa F_j\).
Thus \(\mathcal U_{j,zw}=-\kappa\mathcal U_j\).
The preserved \(F^z(X(z))=0\) gives both mixed zeros on the extended
graph. This diagonal evaluation is a standard consequence of the
analytic endpoint state, not a new global source bound.

## B4. Physical two-arm transport and the actual integer corrections

For \(u_{zw}+\kappa u=0\), horizontal datum \(g(z)=u(z,c)\) and vertical
datum \(h(w)=u(z_1,w)\), with \(g(z_1)=h(c)\), the characteristic formula is
\[
\begin{split}
u(z,w)={}&h(c)J((z-z_1)(w-c))\\
 &+\int_{z_1}^z J((z-\zeta)(w-c))g'(\zeta)\,d\zeta\\
 &+\int_c^w J((z-z_1)(w-\eta))h'(\eta)\,d\eta.                \tag{B6}
\end{split}
\]
Checking the two axes uses \(J(0)=1\); differentiating and using
\(uJ''+J'+\kappa J=0\) verifies the PDE. Uniqueness for zero axis data
follows from
\((m+1)(n+1)a_{m+1,n+1}=-\kappa a_{mn}\).
This also proves matching on overlapping finite path charts.

The first mixed phase supplies a horizontal disk through \(b_0\) while
its second coordinate is near \(g(t_0)\). The physical reflection of
the SECOND phase, with exchanged and conjugated log lift,
\[
 U_\ell^\#(z,w)=\overline{U_{\bar\ell}(\bar w,\bar z)},
\]
supplies a vertical disk through \(\bar b_0\) near first coordinate
\(\bar g(t_0)\). This step is not coefficient reflection \(C\).

Choose smaller positive transverse radii for these two already existing
extensions first. Then choose exterior \(z_1\) sufficiently close to
\(b_0\), with \(w_1=\bar z_1\) inside the corresponding disks. Use (B6)
along a fixed finite path in the ORIGINAL second-coordinate exterior
from the mixed point to \(w_1\), anchored at exterior \(z_1\).
The other characteristic data are the original full source field at
that fixed exterior anchor. Entire \(J\), bounded data on the finite
path, and a finite compact chain of charts retain a smaller fixed
horizontal radius. The exchanged construction transports the reflected
vertical arm along an original first-coordinate exterior path, anchored
at \(w_1\). These are fixed paths; no radius uniform over all paths, or
limit of collapsing radii as the anchor tends to the boundary, is claimed.

At the final physical exterior overlap, the logarithmic lift of each
transported arm differs from the physical lift by a determined
\(2\pi i m\). For that original source, the corresponding field
difference is \(-imH/2\), with \(H=-B\). Add back that determined
entire field, separately for each arm. This corrects their physical
lift and preserves their PDE and analyticity. The integers are fixed
by continuation, not selected to enforce a zero. A zero of \(H\) at
one point does not permit dropping the correction as a function.

The corrected horizontal and vertical data now agree with the original
physical field on their genuine exterior overlaps and at \((z_1,w_1)\).
Equation (B6) fills a full physical bidisk. By the just-checked uniqueness
it equals the original physical field on the exterior product overlap.
Restriction to \(w=\bar z\) is the required local analytic continuation.
It need not equal the zero extension on the inner side.

The two original wall source integrals remain distinct. This continuation
of the original inner exterior/annular field is not identification with
the outer representation \(p-S_+q_+=0\) in its own interior. No remote
hidden fluid field is identified with another component. No resonance
correction, end term, original density, regular part, or actual layer
has been discarded.

For the same reason an expression involving a holomorphic multiplier \(h\)
cannot silently be made homogeneous. If \(p=e^{\lambda z+\eta w}\),
\(\lambda\eta=-\kappa\), then
\[
       (\Delta+k^2)(ph)=4\eta p h',\qquad
       (\partial_z\partial_w+\kappa)(U^\#-hU)=-h'U_w.
\]
These body terms survive unless independently zero. The present local
matrix proof does not remove them or use an auxiliary physical incident wave.

## B5. Reconstructed conditional local theorem and precise quantifiers

For EACH actual regular mixed collar with its specified original source,
two phases, fixed cut and arriving integer, and EACH \(t_0\) in a WHOLE
open source interval on which the actual fixed-end \(P\) is zero, assume
the stated smooth exterior graph/traces and \(q(t_0)A(t_0)v(b(t_0))
\rho(t_0)\ne0\). Then there EXISTS a smaller interval and corresponding
local neighborhoods on which the original wall is real analytic, the
same graph continues holomorphically, the complete endpoint histories
and both mixed phase germs continue, the two original density traces
have analytic arclength extensions, and the original physical field
continues through the wall point as above. All constants and radii may
depend on the actual source, point, histories and prescribed lift.

Parts A--B reconstruct this statement without an open \(\Delta=0\)
premise or a phase condition \(h'\ne0\). They do not establish existence
of such an open interval from a measurable zero set; do not quantify
uniformly over arbitrary collars or layers; and do not show that any
original-\(\mu\) arrival class is null, contradictory, or excluded.

