# Proof of the fixed-patch quantitative propagation candidate

AUTHOR_UNVERIFIED. This is the single complete proof for S.md.
All lemmas below are internal steps, not separately accepted facts.

## 1. Fixed exterior inverse, offsets and the target norm

We use accepted fact 710f3a7e2925744b, proof §§1,6,8, only for the
fixed smooth-exterior linear problem. Its relevant content is as follows.
Truncating a connected smooth exterior at a large sphere and retaining
the complete outgoing sphere DtN gives a Fredholm form of index zero on
the space with zero obstacle trace. Its homogeneous nullspace vanishes
by the imaginary radiation identity and connected unique continuation.
Consequently it has a bounded \(H^{-1}\)-to-\(H^1\) inverse. Lifting a
Dirichlet trace gives the bounded \(H^{1/2}\)-to-local-\(H^1\) outgoing
solution. Smooth-boundary local elliptic estimates hold, and separated
interior sources give arbitrarily smooth inner conormals. Conjugation
gives the incoming version. No shell Dirichlet inverse is involved.
Thus no spectral exclusion at \(k\) is made in this proof.

For clarity, the energy-space source problem needed here is obtained
directly from this accepted inverse. If \(S\) is a smooth complete
surface separated from \(\Gamma\), and
\(\lambda\in H^{-1/2}(S;\mathbb C)\), then the functional
\[
w\longmapsto\langle\lambda,\overline{w|_S}\rangle
\]
is bounded on the truncated zero-\(\Gamma\)-trace \(H^1\) space. The
incoming form therefore supplies a unique field \(v\) with
\[
(\Delta+k^2)v=-\lambda\delta_S,\qquad v|_\Gamma=0,
\qquad v\text{ incoming},\qquad
\|v\|_{H^1(B_R\setminus\overline D)}
\le C_R\|\lambda\|_{H^{-1/2}(S)}.                       \tag{P1}
\]
Here \(R\) is any fixed sufficiently large truncation radius and the
same incoming field is continued beyond it by the exact DtN.
The trace is continuous across \(S\), since the field is locally \(H^1\).
Testing its distributional equation gives
\[
[\partial_{N_S}v]_{\rm out-in}=-\lambda.               \tag{P2}
\]
The sign uses the same material-outward normal on both sides.
There is no value jump. One can also write
\[
v=S_S^-\lambda-E_D^-(S_S^-\lambda|_\Gamma),\qquad
\Phi^-(x)=e^{-ik|x|}/(4\pi|x|),
\]
where \(S_S^-\) is the incoming single layer. This representation is
not inverted on its own boundary; no interior layer nonresonance is
assumed. The weak construction (P1) justifies it at the stated regularity.

The compact smooth embedded wall has a tubular neighborhood.
Decrease \(a\) so that the tube \(|t|<4a\) misses \(\overline D\).
For every fixed \(t_0\in[0,3a]\), take a smooth increasing diffeomorphism
of \((-4a,4a)\) onto itself that sends \(0\) to \(t_0\) and is the identity
near its endpoints. Acting on each normal fiber with this map, and by
the identity outside the tube, gives a global ambient diffeomorphism.
It fixes \(\overline D\), sends \(B\) to the inward-offset body \(B_{t_0}\),
and sends \(B\setminus\overline D\) to
\(B_{t_0}\setminus\overline D\). Hence all the bodies and shells in
(S2) have the required connectedness and smoothness. Ordering the
signed-distance levels gives the nesting. This construction imposes no
restriction on the genus of either body.

The target continuation \(Z\) is homogeneous on \(G_{B_{3a}}\);
\(\overline{\mathcal A}\) is compact inside that open domain.
It is therefore smooth on a neighborhood of \(\overline{\mathcal A}\),
and the norm \(M=\|Z\|_{H^1(\mathcal A)}\) is finite. Interior estimates
on fixed subcollars give
\[
\|Z|_{\Sigma_a}\|_{H^{1/2}}+
\|Z|_{\Sigma_{2a}}\|_{H^{1/2}}+
\|\partial_{N_{2a}}Z|_{\Sigma_{2a}}\|_{H^{-1/2}}
\le C M.                                               \tag{P3}
\]
For example, trace the \(H^1\) field in a small two-sided collar;
for the normal trace, integrate its homogeneous equation against a
bounded \(H^1\) lift of the test trace. All those collars lie strictly
inside \(\mathcal A\). Unique continuation in the connected
\(G_{B_{3a}}\) makes the continuation unique.
If \(M=0\), this same continuation is zero and the theorem follows with
zero control. Assume \(M>0\) below.

## 2. Complete flux and its sign

For any smooth outgoing control field \(w=E_D^+g\), the bilinear
Green identity for \(\bar U,w\) on the full shell gives
\[
\int_\Sigma(\bar T\,\partial_Nw-w\bar b)
 =-\int_\Gamma g\bar q.                                \tag{P4}
\]
Indeed the fluid-outward inner normal is \(-\nu\), \(U=0\) there,
and its contribution is \(+\int_\Gamma g\bar q\). On \(G_B\) the
field \(w\) is outgoing, so \(\partial_Nw=\Lambda_B^+Kg\).
Since \(\operatorname{Im}(-w\bar b)=
\operatorname{Im}(\bar w b)\), imaginary parts in (P4) prove (S9).

The bilinear exterior reciprocity identity is
\[
\int_\Sigma f\Lambda_B^+h=\int_\Sigma h\Lambda_B^+f .
\]
It follows by applying Green to the two outgoing solutions; their
bilinear Wronskian at infinity vanishes. Conjugation then gives
\((\Lambda_B^+)^*=\Lambda_B^-\) in sesquilinear trace duality.
Consequently
\[
\ell(z)=\operatorname{Im}\langle\bar z,
                         b-\Lambda_B^-T\rangle
       =-[z,i(b-\Lambda_B^-T)]_\mathbb R.               \tag{P5}
\]
Continuity on \(H^{1/2}\) follows at once. All quantities multiplying
the weak trace are smooth.

To check that this functional is nonzero, define a piecewise field
equal to \(iU\) in \(B\setminus\overline D\) and to \(iE_B^-T\)
on \(G_B\). The values agree at \(\Sigma\), and its derivative jump
is \(-i(b-\Lambda_B^-T)=-\lambda_*\). It is incoming at infinity
and has zero inner Dirichlet trace. If \(\lambda_*=0\), (P1) and
uniqueness make it zero throughout \(G_D\). Thus \(U=0\) on a shell
open set and then on the connected \(G_D\). This contradicts
\(U=p+O(|x|^{-1})\) and \(|p|=1\). This proves (S10) without
declaring the actual total field to be outgoing or incoming.

The real shell energy of \(U\) gives
\(\operatorname{Im}\int_\Sigma\bar T b=0\).
For \(w=E_B^+T\), the outgoing imaginary energy identity, with the
full FF4 normalization, gives
\[
\operatorname{Im}\int_\Sigma\bar T\Lambda_B^+T
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}|F_w|^2.            \tag{P6}
\]
This is also the flux normalization in accepted
edce6d1507222d53, part 1. Vanishing far field implies zero outgoing
field and then \(T=0\). Inserting \(-T\) in (S1) proves (S11).

There is also an exact transport identity for the target. Put
\(z_t=Z|_{\Sigma_t}\), \(T_t=U|_{\Sigma_t}\), and
\(b_t=\partial_{N_t}U|_{\Sigma_t}\), and define
\[
\ell_t(z_t)=\operatorname{Im}\int_{\Sigma_t}
       (\bar T_t\,\partial_{N_t}Z-Z\bar b_t).
\]
The current \(\bar U\nabla Z-Z\nabla\bar U\) has zero divergence
where both fields are homogeneous. Applying the divergence theorem
to the whole region between any two offset walls proves
\[
\ell_t(z_t)=\ell_0(z)=0,\qquad 0\le t\le 2a.            \tag{P7}
\]
The restriction of \(Z\) to \(G_{B_t}\) is outgoing, so
\(\partial_{N_t}Z=\Lambda_{B_t}^+z_t\). Thus (P7) is precisely the
same full outgoing flux constraint at every offset, not an artificial
collar target condition.

## 3. Real Hilbert control space and the full adjoint

Fix \(m\ge2\) and set \(s=m+2\). Let
\[
X=\overline{C_c^\infty(P;\mathbb C)}^{H^s(\Gamma)}_\mathbb R,
\qquad X_0=\ker(\mathcal M|_X),\qquad
Y=H^{1/2}(\Sigma_a;\mathbb C)_\mathbb R .
\]
The norm on \(X\) is the inherited complete-wall norm.
The operator
\[
A:X_0\longrightarrow Y,\qquad Ag=(E_D^+g)|_{\Sigma_a}
\]
is bounded and compact. In fact the full exterior Dirichlet bound and
interior regularity in the positive gap give bounded maps from \(X\)
to \(H^r(\Sigma_a)\) for every fixed \(r\), and the embedding
\(H^r\hookrightarrow H^{1/2}\) is compact for \(r>1/2\).
These are bounds at the fixed actual geometry.

Take a real continuous dual functional of \(Y\), represented uniquely
by \(\lambda\in H^{-1/2}(\Sigma_a;\mathbb C)\) with pairing
\([f,\lambda]_\mathbb R=\operatorname{Re}\langle f,\bar\lambda\rangle\).
Set \(L=\|\lambda\|_{H^{-1/2}}\). The real dual norm equals this norm:
the complex Sobolev dual supremum can be made real by rotating a test.
Let \(v=v_\lambda\) be (P1) for \(S=\Sigma_a\), and let
\(a_\lambda=\partial_\nu v|_\Gamma\).
For each finite integer \(j\), separated-source zero-boundary
regularity gives
\[
\|a_\lambda\|_{H^j(\Gamma)}\le C_j L.                  \tag{P8}
\]
One obtains this by applying smooth boundary elliptic estimates to
the homogeneous field in a fixed neighborhood of \(\Gamma\), with
zero trace and no surface source there. Iterated estimates on nested
fixed neighborhoods bound every finite derivative by (P1).

For any smooth \(g\) on \(\Gamma\), use \(w=E_D^+g\) and
\(\bar v\), which are both outgoing. Green's identity, split at
\(\Sigma_a\), has zero bilinear Wronskian at infinity, inner
contribution \(-\int_\Gamma g\bar a_\lambda\), and source contribution
\(\langle w|_{\Sigma_a},\bar\lambda\rangle\). Therefore
\[
[ (E_D^+g)|_{\Sigma_a},\lambda]_\mathbb R
 =\operatorname{Re}\int_\Gamma g\bar a_\lambda.         \tag{P9}
\]
Approximation of \(\lambda\) in \(H^{-1/2}\) and of \(g\) in \(H^s\)
extends this formula to the Hilbert spaces just defined.
This is the actual incoming adjoint, with the complete jump (P2).

Define the nonnegative restricted dual norm
\[
\eta=\|A'\lambda\|_{X_0'}
 =\sup_{\substack{g\in X_0\\\|g\|_{H^s}\le1}}
   |[Ag,\lambda]_\mathbb R|.
\]
In particular \(\eta\le C L\).
Choose once \(\chi_0\in C_c^\infty(P;\mathbb R)\), nonnegative and
not zero, and put
\[
g_*=\frac{i q\chi_0}{\int_\Gamma |q|^2\chi_0}.
\]
The denominator is strictly positive, \(g_*\in X\), and
\(\mathcal M(g_*)=1\). Define a single real number
\[
c=\operatorname{Re}\int_\Gamma g_*\bar a_\lambda ,
\qquad |c|\le C L.                                    \tag{P10}
\]
For every \(g\in X\), the function
\(g-\mathcal M(g)g_*\) lies in \(X_0\). Substituting it into (P9)
gives the quantitative quotient estimate
\[
\left|\operatorname{Re}\int_\Gamma
       g\,\overline{(a_\lambda-i c q)}\right|
\le C\eta\|g\|_{H^s}.                                 \tag{P11}
\]
The factor \(i c q\) has the correct sign because
\(\operatorname{Re}(g\,\overline{i c q})=
c\,\operatorname{Im}(\bar qg)\).
This uses a fixed complement of the moment-zero space, not a projected
control whose output is assumed unchanged.

## 4. From the projected weak conormal to a small actual surface source

Choose a small real cutoff \(\chi\in C_c^\infty(P)\), equal to one
on a neighborhood of a smaller nonempty wall patch. For every
\(\varphi\in H^s(\Gamma)\), \(\chi\varphi\in X\), with its norm
bounded by \(C\|\varphi\|_{H^s}\). Applying (P11) to both real
directions, or using the equality of real and complex dual suprema,
shows that the smooth function
\[
f_\lambda=\chi(a_\lambda-i c q)
\]
satisfies
\[
\|f_\lambda\|_{H^{-s}(\Gamma)}\le C\eta,\qquad
\|f_\lambda\|_{H^s(\Gamma)}\le C_s L.                  \tag{P12}
\]
The second estimate follows from (P8), (P10), and the fixed smooth \(q\).
With the spectral Sobolev definitions, Cauchy--Schwarz on the full
eigenfunction expansion gives
\[
\|f_\lambda\|_{L^2}^2
\le\|f_\lambda\|_{H^{-s}}\|f_\lambda\|_{H^s},
\qquad
\|f_\lambda\|_{L^2}\le C_s(\eta L)^{1/2}.              \tag{P13}
\]
No high-frequency truncation or unknown inverse is used here.

In the shell \(\Omega_a=B_a\setminus\overline D\), set
\[
y=v_\lambda-i cU .
\]
It is homogeneous, has zero trace on all \(\Gamma\), and
\(\partial_\nu y=a_\lambda-i c q\). The a priori bound is
\[
\|y\|_{H^1(\Omega_a)}\le C L.                          \tag{P14}
\]
The fixed norm of \(U\) is included in \(C\).

Choose a Euclidean ball \(Q\) centered on the patch where \(\chi=1\).
Its closure meets \(\Gamma\) only there, misses \(\Sigma_a\), has a
smooth one-sided material interface, and is so small that
\(k^2<\lambda_1(-\Delta,Q)/2\). Such a ball exists at the already fixed
\(k\). Extend \(y\) by zero from \(Q\cap G_D\) into \(Q\cap D\),
calling this extension \(\widetilde y\). Zero Dirichlet trace gives
\(\widetilde y\in H^1(Q)\). Its distributional equation is
\[
(\Delta+k^2)\widetilde y
 =(a_\lambda-i c q)\delta_{\Gamma\cap Q}.              \tag{P15}
\]
For example, integrate by parts twice against a compactly supported
test in \(Q\); the value term vanishes and the derivative with normal
into the fluid has the displayed positive sign. This is the
zero-extension identity also used in fact 710f3a7e2925744b, §6.

The right side of (P15) has \(H^{-1}(Q)\) norm at most
\(C\delta\), where \(\delta=C_s(\eta L)^{1/2}\).
Indeed the smooth-interface trace theorem bounds a test's
\(L^2(\Gamma\cap Q)\) trace by its \(H^1(Q)\) norm, and (P13)
bounds the density on this cap.
The coercive Dirichlet form on the small ball gives a correction
\(w_0\in H_0^1(Q)\) with the same source and
\[
\|w_0\|_{H^1(Q)}\le C\delta.                           \tag{P16}
\]
Consequently \(H_0=\widetilde y-w_0\) is a homogeneous Helmholtz
field on the entire ball \(Q\), including through the actual curved
wall. Its \(H^1(Q)\) norm is at most \(CL\).
On any fixed smaller ball \(Q_-\Subset Q\cap D\), it equals \(-w_0\)
and hence has \(L^2\) norm at most \(C\delta\).
Only the auxiliary small ball was chosen coercive; the shell and
physical bodies may be resonant.

## 5. A finite chain proof of the quantitative continuation bound

Here we prove the only quantitative unique continuation estimate used,
instead of assuming an observability inequality.

If a complex field \(u\) solves \((\Delta+k^2)u=0\) on an open
subset of \(\mathbb R^3\), then
\[
\mathscr H(x,t)=e^{kt}u(x)
\]
is complex harmonic in four real dimensions. On any fixed bounded
\(t\)-interval, its \(L^2\) norms on fixed balls and cylinders are
controlled by those of \(u\), with constants depending on the radii
and \(k\). In the reverse direction, the norm of \(\mathscr H\)
on a four-ball of radius \(r\) controls the norm of \(u\) on the
concentric three-ball of radius \(r/2\): integrate over
\(|t|<r/2\) for \(|x-x_0|<r/2\).

For a harmonic function on a neighborhood of the closed four-ball
of radius \(4r\), expand into homogeneous harmonic polynomials.
Orthogonality of different degrees on the three-sphere gives
\[
\|\mathscr H\|_{L^2(B_\rho^4)}^2
 =\sum_{j\ge0}A_j\rho^{2j+4},\qquad A_j\ge0 .
\]
The expansion converges at all smaller radii. Applying
Cauchy--Schwarz to the sum at \(\rho=2r\) yields
\[
\|\mathscr H\|_{L^2(B_{2r}^4)}
\le
\|\mathscr H\|_{L^2(B_r^4)}^{1/2}
\|\mathscr H\|_{L^2(B_{4r}^4)}^{1/2}.                  \tag{P17}
\]
The formula applies to a complex function because the squared norms
and the degree orthogonality are Hermitian.

Take centers \(x_0,\ldots,x_J\) at \(t=0\), with successive distances
at most \(r\), and require every closed four-ball \(B_{4r}^4(x_j,0)\)
to lie in the harmonicity region. The next radius-\(r\) ball is
contained in the previous radius-\(2r\) ball. If every larger-ball
norm is at most \(CL\) and the initial small-ball norm is at most
\(C\delta\), repeated (P17) gives, after \(J\) enlargements,
\[
\|\mathscr H\|_{L^2(B_r^4(x_J,0))}
\le C L^{1-2^{-J}}\delta^{\,2^{-J}}.                  \tag{P18}
\]
Index the chain to include every enlargement actually used; adding
one unnecessary step only weakens the exponent and is permitted.
Constants absorb the finite chain lengths and fixed radii.

First apply this construction to \(H_0\) in \(Q\).
Choose a fixed material ball inside \(Q_-\), a fixed fluid ball
\(Q_+\Subset Q\cap G_D\), and a finite chain joining their centers
inside \(Q\). The lifted function is harmonic in \(Q\times(-1,1)\).
Choose a sufficiently small common chain radius so that all the
radius-\(4r\) four-balls stay inside that cylinder.
The starting four-ball norm is \(O(\delta)\), while the a priori
norms are \(O(L)\). After \(n_0\) enlargements, (P18), dimension
reduction, and (P16) give on a smaller fixed fluid ball
\[
\|y\|_{L^2(Q_+')}
\le C L^{1-2^{-n_0}}\delta^{\,2^{-n_0}}.               \tag{P19}
\]
In adding back \(w_0\), use \(\delta\le CL\), which follows from
\(\eta\le CL\). Thus its \(O(\delta)\) term is bounded by the
right side of (P19), after adjusting a fixed constant.

Next choose two fixed complete collars \(V\Subset V'\Subset\Omega_a\)
of \(\Sigma_{2a}\), with
\[
V'\subset\Psi(\Sigma\times(3a/2,5a/2)).
\]
The shell \(\Omega_a\) is connected and open. Cover the compact
\(\overline{V'}\) by finitely many small balls. Join their centers
to the seed \(Q_+'\) by finitely many paths inside \(\Omega_a\).
Their union is compact inside the open shell; choose a positive
common radius smaller than its distance to the boundary and the
seed radius. Each path then has a finite subdivision with consecutive
centers at distance at most that radius. The same construction in
\(\Omega_a\times(-1,1)\) gives finite chains whose radius-\(4r\)
four-balls remain inside it. The initial lifted norm is bounded by
(P19), and all a priori norms are \(O(L)\) by (P14).
If the chosen common radius is smaller than the original cover radii,
take a finite net in each original cover ball and connect its points
to that ball's center by straight subchains inside a slightly larger
ball still compact in the shell. Decrease the common radius once to
fit those larger balls. This supplies a finite cover of
\(\overline{V'}\) by the smaller final balls without assuming that the
first set of centers alone covers it at the reduced radius.

Let \(n_1\) bound the number of additional enlargements in these
finitely many chains and any final enlargement used to cover
\(\overline{V'}\). Applying (P18), summing a finite cover, and using
interior Caccioppoli on \(V\Subset V'\) gives
\[
\|y\|_{H^1(V)}
\le C L^{1-\theta}\delta^\theta,\qquad
\theta=2^{-n},\quad n=n_0+n_1 .                       \tag{P20}
\]
For chains shorter than \(n\), weaken their exponents to \(\theta\);
\(\delta\le CL\) justifies this with fixed constants. Taking
\(n\ge1\) covers a degenerate zero-step choice too.
This constructs the integer in S.md solely from fixed geometry and
finite ball choices. No control or target occurs in those choices.

Substitution of \(\delta=C_s(\eta L)^{1/2}\) into (P20) proves
\[
\boxed{\quad
\|v_\lambda-i cU\|_{H^1(V)}
\le C L^{1-\beta}\eta^\beta,\qquad
\beta=2^{-(n+1)}\in(0,1).
\quad}                                                 \tag{P21}
\]
If \(\eta=0\), (P13)--(P19) have zero right sides, so the same
conclusion holds exactly. If \(L=0\), the adjoint and all quantities
are zero. Thus no quotient by a potentially zero norm is required.

The global shell may have handles and long narrow passages.
They only increase a finite chain length or decrease a chosen radius.
This proof claims no uniform exponent or constant for such
degenerating geometries.

## 6. Exact target pairing, with the scalar term retained

Let \(z_a=Z|_{\Sigma_a}\). Apply the bilinear Green identity to
\(Z,\bar v_\lambda\) on the exterior of the entire \(B_{2a}\),
split at \(\Sigma_a\), and truncate at a large sphere.
Both \(Z\) and \(\bar v_\lambda\) are outgoing beyond \(\Sigma_a\);
their bilinear Wronskian at infinity vanishes.
The source jump (P2) and inner orientation give
\[
\langle z_a,\bar\lambda\rangle_{\Sigma_a}
 =
\int_{\Sigma_{2a}}
 \left(Z\,\partial_{N_{2a}}\bar v_\lambda
                 -(\partial_{N_{2a}}Z)\bar v_\lambda\right). \tag{P22}
\]
Every component of both surfaces is included. For weak \(\lambda\),
pass from smooth densities by (P1), or interpret the two traces
by energy duality.

Write \(v_\lambda=y+i cU\) on the interior surface.
The part of (P22) involving \(i cU\) is
\[
i c\int_{\Sigma_{2a}}
       \left(\bar U\,\partial_{N_{2a}}Z
                           -Z\,\partial_{N_{2a}}\bar U\right).
\]
Its real part is \(-c\ell_{2a}(z_{2a})=-c\ell(z)\).
In particular the exact real identity, before imposing compatibility,
is
\[
[z_a,\lambda]_\mathbb R
 =
\operatorname{Re}\int_{\Sigma_{2a}}
       (Z\,\partial_{N_{2a}}\bar y
                   -(\partial_{N_{2a}}Z)\bar y)
-c\ell(z).                                             \tag{P23}
\]
This is where the physical scalar moment matters. For the targets in
S.md the last term vanishes by (P7). It is not discarded because \(c\)
is small, and \(c\) need not be zero.

The trace and homogeneous normal-trace estimates on the fixed collar
\(V\), together with (P3), bound the remaining pairing by
\(CM\|y\|_{H^1(V)}\). Combining with (P21) gives, for every dual density,
\[
|[z_a,\lambda]_\mathbb R|
\le C_0 M\|\lambda\|_{H^{-1/2}}^{1-\beta}
                 \|A'\lambda\|_{X_0'}^\beta.           \tag{P24}
\]
The right side has been proved from the actual geometry, full incoming
source and local ball construction. It is not an assumption equivalent
to the sought approximation conclusion.

## 7. Quantitative real duality and the power-law cost

Set \(\mu=(1-\beta)/\beta=2^{n+1}-1\).
For any \(0<e<1\), concavity of \(t^\beta\), or its tangent at
\(t_0=[e/(C_0(1-\beta))]^{1/\beta}\), yields for all \(t\ge0\)
\[
C_0t^\beta\le e+C_1 e^{-\mu}t,\qquad
C_1=\beta C_0^{1/\beta}(1-\beta)^{(1-\beta)/\beta}.
\]
Apply this to (P24), with \(t=\|A'\lambda\|/\|\lambda\|\);
the case \(\lambda=0\) is separate and trivial. We obtain
\[
|[z_a,\lambda]_\mathbb R|
\le eM\|\lambda\|_{Y'}+
          C_1e^{-\mu}M\|A'\lambda\|_{X_0'}.             \tag{P25}
\]

Here is the complete approximate-solvability argument. Let
\(R=C_1e^{-\mu}M\), and in the real Hilbert space \(Y\) consider
\[
\mathcal S=A\{g\in X_0:\|g\|_X\le R\}
                +\{w\in Y:\|w\|_Y\le eM\}.
\]
The first summand is compact. To see this, a bounded sequence in the
Hilbert ball has a weakly convergent subsequence with limit in the
ball, and compactness of \(A\) gives strong convergence of its images.
The sum of this compact set and the closed ball is closed.
Both summands are convex and centrally symmetric.
If \(z_a\) were outside \(\mathcal S\), real Hahn--Banach separation
would produce a real continuous dual density \(\lambda\) with
\[
[z_a,\lambda]_\mathbb R>
\sup_{s\in\mathcal S}[s,\lambda]_\mathbb R
=R\|A'\lambda\|+eM\|\lambda\|,
\]
contradicting (P25). Thus there is \(g\in X_0\) satisfying
\[
\|Ag-z_a\|_Y\le eM,\qquad
\|g\|_{H^s}\le C_1e^{-\mu}M.                           \tag{P26}
\]
This proof needs neither a closed full range nor an exact right inverse.
All dual spaces in it are the actual Sobolev spaces already specified.

The obtained control can be made smooth without losing its moment.
Choose \(f_j\in C_c^\infty(P;\mathbb C)\) converging to \(g\) in \(X\),
and put
\[
g_j=f_j-\mathcal M(f_j)g_* .
\]
Then \(g_j\in C_c^\infty(P)\), \(\mathcal M(g_j)=0\) exactly, and
\(g_j\to g\) in \(H^s\), since \(\mathcal M(g)=0\).
Choose one sufficiently late index so that the new trace error is
at most \(2eM\) and the control bound is at most
\(2(1+C_1)e^{-\mu}M\). This step only selects an index by convergence;
the requested \(H^s\) bound is already uniform. It does not claim a
bound for all higher smooth norms at once.

## 8. Transfer from the interior observation wall to a complete strong collar

For a smooth control selected in §7, set \(W=E_D^+g-Z\) on
\(G_{B_a}\). Both fields are homogeneous there and outgoing at infinity.
Consequently
\[
W=E_{B_a}^+(Ag-z_a).
\]
The fixed exterior bound from §1, for a fixed large surrounding sphere,
gives an \(H^1\) norm at most \(C eM\).
The compact collar \(\mathcal C\) lies strictly outside \(B_a\);
its distance to \(\Sigma_a\) is positive. Choose a slightly larger
open neighborhood of \(\mathcal C\) still compact in \(G_{B_a}\).
Interior derivative estimates on that neighborhood give
\[
\sum_{|\alpha|\le m}\sup_{\mathcal C}|\partial^\alpha W|
\le C_m eM.                                           \tag{P27}
\]
These estimates concern ambient Helmholtz solutions, so no analytic
regularity of the walls is required.

We also justify one positive complex width, independent of \(e,Z,g\).
For a homogeneous solution on a real ball of fixed radius \(r\),
lift it to the harmonic function \(e^{kt}W(x)\) in four dimensions.
The harmonic Poisson formula on a smaller four-ball bounds its order
\(j\) derivatives by \(C A^j j!r^{-j}\) times its local \(L^2\) norm.
To obtain this bound directly, differentiate the Poisson kernel with
the evaluation point at distance at least a fixed fraction of \(r\)
from the boundary; each derivative has the indicated factorial
bound, and an intermediate radius with controlled surface \(L^2\)
norm is supplied by integration over radii. Evaluating at \(t=0\)
gives the same factorial bound for the Cartesian \(x\) derivatives
of \(W\). A finite real-ball cover of a neighborhood of
\(\mathcal C\) therefore provides uniform constants \(C,A,r>0\)
and convergent holomorphic Taylor expansions on complex balls of
one radius \(\tau_0>0\), with sup norms at most \(CeM\) on their
half-radius balls.

For precision about gluing, choose the Taylor radius uniformly for
every real center in a fixed neighborhood of \(\mathcal C\), using
the same interior distance bound. Two equal-radius complex Euclidean
balls with real centers that intersect have an open real intersection
as well. The Taylor realizations agree with the same real field there,
so the holomorphic identity theorem gives agreement on their connected
complex intersection. Shrinking the common radius once, their union
contains all \(\mathcal T_\tau(\mathcal C)\) and carries one holomorphic
field with
\[
\sup_{\mathcal T_\tau(\mathcal C)}|W^{\rm hol}|
\le C eM.                                             \tag{P28}
\]
The real-overlap argument uses equality on an open subset of
\(\mathbb R^3\), which determines a holomorphic function of three
variables by its Taylor coefficients. No monodromy or unrelated germs
are being assumed away.

Let \(C_{\rm prop}\) dominate the constants in (P27)--(P28).
In §7 take \(e=\varepsilon/[4(1+C_{\rm prop})]\) and then the
smooth moment-corrected approximation described there.
Its error in (S5) is at most \(\varepsilon M\), and its norm is
at most \(C_m\varepsilon^{-\mu}M\). This proves (S6).
The full value trace has \(H^m\) norm bounded by its ambient \(C^m\)
norm. The outgoing normal trace equals the actual normal derivative
of \(W\) and has \(H^{m-1}\) norm bounded by the same ambient norm
and fixed smooth wall charts. This proves (S7).

## 9. Control multipliers and exact limit of the result

On the fixed patch \(P\), the functions \(q,\bar q\) and their
reciprocals have bounded derivatives of every specified finite order.
On a two-dimensional compact smooth surface,
\(H^{m+2}\) embeds continuously into \(C^m\).
The definitions in (S8) therefore obey their claimed norm bound.
Multiplication gives
\[
-q\{-\operatorname{Re}(g/q)\}
 +\frac{i\,\operatorname{Im}(\bar qg)}{\bar q}
=q\,\operatorname{Re}(g/q)+i q\,\operatorname{Im}(g/q)=g.
\]
Also \(\int r=\mathcal M(g)=0\).
The compact supports ensure smooth zero extension to the rest of the
complete wall. All zero sets of \(q\) off the patch remain untouched.

For an absolute requested error \(\delta_{\rm out}<M\), (S6) can be
written as
\[
\|g\|_{H^{m+2}}\le
C_m M^{1+\mu}\delta_{\rm out}^{-\mu}.                 \tag{P29}
\]
For an actual residual of weak size \(e_{\rm res}\), obtaining a
relative error \(\vartheta e_{\rm res}\) would therefore require
\(\varepsilon=\vartheta e_{\rm res}/M\) when this is below one.
No estimate of \(M/e_{\rm res}\) is supplied here.
The polynomial bound as \(\varepsilon\downarrow0\) neither proves
small exact controls nor rules out some more efficient control for a
special target. It is an upper bound, not a lower bound.

The proof has never made \(Z=-U\) on a collar. The target is the
outgoing lift of a wall trace, and (S11) excludes \(-T\) from the
fixed-wall moment-zero space whenever \(T\ne0\). Ordinary motion of
the outer wall, the separate nonlinear realization of \(r\), and
summability of the actual geometry costs are different questions.
The fixed positive \(\tau\) in this theorem is an error-estimation
width for one geometry; it is not a uniform positive terminal width
for a changing-body iteration.

This completes the author proof at the claimed scope. It remains
unverified until an authorized native gate; no gate is used this round.
