# Uniform interior observations for complete local two-wall pairs

Worker: stage11r2b. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED; no native fact submission in this round.**
The historical input is the original accepted C046/phase035 statement (B),
in its exact local scope. Its original acceptance does not verify this new
stability proposition. Source identifiers and reading limits are in
SOURCE_SCOPE.md.

## Reference geometry and fixed operators

Fix \(k>0\), \(R>0\), \(o\in\mathbb R^3\), and a unit vector \(a\).
Choose a positively oriented orthonormal frame \((e_1,e_2,a)\). Write

\[
x=o+\rho(\cos\phi\,e_1+\sin\phi\,e_2)+za,
\qquad \phi\in\mathbb R/(2\pi\mathbb Z).
\]

Let \(c_1=o+\sqrt3Ra/2\), \(c_2=o-\sqrt3Ra/2\),

\[
b_j(x)=|x-c_j|^2-R^2,\qquad
\Gamma=\{\rho=R/2,\ z=0\},\qquad
T_t=\{(\rho-R/2)^2+z^2<t^2\}.
\]

Fix \(0<t_0<t_b<R/16\), reduced if necessary so that C046(B) applies on
\(T_{t_0}\). Fix signs \(\sigma_1,\sigma_2\in\{-1,1\}\), and set

\[
\Omega_j^t=T_t\cap\{\sigma_jb_j>0\},\qquad
\Sigma_j^t=T_t\cap\{b_j=0\},\qquad
\mathcal O^t=\Omega_1^t\cap\Omega_2^t.
\]

These are complete tubes around the entire circle, not angular patches.
Each meridian side and the meridian overlap are connected. The bounded
domains \(\Omega_j^{t_b}\) are Lipschitz; their only nonsmooth boundary
points are the transverse artificial edges at \(\partial T_{t_b}\).
Either side of each spherical band is permitted.

Fix a nonempty bounded Lipschitz open set \(W\) with
\(\overline W\subset\mathcal O^{t_0}\). The observation norm is exactly

\[
X(W)=H^1(W),\qquad
\|f\|_{H^1(W)}^2=\int_W(|f|^2+|\nabla f|^2)\,dx.
\]

Set \(K=(kR)^2\), and define the fixed finite symmetric set

\[
F_K=\left\{m\in\mathbb Z:\ 
K=3m^2+6n^2+36n+\frac{165}{4}
\text{ for some }n\in3\mathbb N_{>0}\right\}.
\]

Let

\[
Z=[a\times(x-o)]\cdot\nabla_x,\qquad
P(t)=\prod_{m\in F_K}(t-im),\qquad
Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
\]

Every empty product is one. Both polynomials are real, and \(Q(0)=1\).
They depend on the fixed reference geometry, not on a perturbed field.
Put \(D=1+\max\{\deg P,\deg Q\}\), a fixed finite integer.

## Nearby complete local pairs

A permitted map \(\Phi\) is a \(C^\infty\) diffeomorphism on a neighborhood
of \(\overline{T_{t_b}}\) onto its image. The SAME map is used for both
walls, both full sides, and their full overlap. Its distance from the
identity is measured in the fixed, scaled \(C^1\) norm

\[
d_1(\Phi)=t_b^{-1}\sup_{\overline{T_{t_b}}}|\Phi(x)-x|
 +\sup_{\overline{T_{t_b}}}\|D\Phi(x)-I\|_{\rm op}.
\tag{1}
\]

Thus the sufficient fixed differentiability index is **\(r=1\)**. Individual
maps are smooth, but no uniform second or higher derivative bound is assumed.

Define the actual domains and bands by

\[
\Omega_{j,\Phi}=\Phi(\Omega_j^{t_b}),\qquad
\Sigma_{j,\Phi}=\Phi(\Sigma_j^{t_b}).
\]

Let \(u_j\in H^1(\Omega_{j,\Phi};\mathbb C)\), \(j=1,2\), satisfy

1. \((\Delta_x+k^2)u_j=0\) weakly on its WHOLE own side
   \(\Omega_{j,\Phi}\), with the original Euclidean Laplacian.
2. Its own trace is zero on the WHOLE band \(\Sigma_{j,\Phi}\).
   No boundary condition is imposed on the artificial outer tube boundary.
3. \(u_1=u_2\) on the actual common-fluid overlap
   \(\Omega_{1,\Phi}\cap\Omega_{2,\Phi}=\Phi(\mathcal O^{t_b})\).

The complete buffered-side size is

\[
\mathcal N_\Phi(u_1,u_2)=
\|u_1\circ\Phi\|_{H^1(\Omega_1^{t_b})}
+\|u_2\circ\Phi\|_{H^1(\Omega_2^{t_b})}.
\tag{2}
\]

Both full sides are included, including their exclusive-fluid portions.
There is no incident-wave, radiation, source-selection, angular-cutoff,
or phase-normalization assumption on this local class.

## Proposition

There exist \(\delta_*>0\) and finite nondecreasing functions
\(\omega_P,\omega_Q:[0,\delta_*]\to[0,\infty)\), depending only on the
fixed data above, such that

\[
\omega_P(0)=\omega_Q(0)=0,\qquad
\lim_{\delta\downarrow0}\omega_P(\delta)
=\lim_{\delta\downarrow0}\omega_Q(\delta)=0.
\tag{3}
\]

For every permitted map and pair with \(d_1(\Phi)\le\delta\le\delta_*\),
the fixed PHYSICAL set \(\overline W\) is contained in both actual sides,
and

\[
\max_{j=1,2}\|P(Z)u_j\|_{H^1(W)}
\le\omega_P(\delta)\,\mathcal N_\Phi(u_1,u_2),
\tag{4}
\]

\[
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_{j=1,2}
\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}
\le\omega_Q(\delta)\,\mathcal N_\Phi(u_1,u_2).
\tag{5}
\]

In (5), a representative of \(\beta\) is a single spatially CONSTANT
real number, common to both fields. The norm is independent of its
representative modulo \(\pi\). In particular (4)--(5) give the requested
unit bounds when (2) is at most one. The minimum is attained; continuity
of a minimizing phase as the field varies is not asserted.

All differential operators in (4)--(5) act in the original Euclidean
coordinates BEFORE any optional pullback. In particular, the expressions
are not \(P(Z)(u_j\circ\Phi)\) or \(Q(Z)(u_j\circ\Phi)\).

The proposition includes \(F_K=\varnothing\), absence of \(m=0\), arbitrary
complex amplitudes, and zero limiting fields. No positive power rate or
computable size for the moduli is asserted. The proof establishes their
convergence by a compactness contradiction over the entire normalized
local class; a supremum definition alone is not used as a proof.

The scope is this fixed reference neighborhood and bounded complete local
solution class. The proposition does not provide an original-unit-plane
response bound, global propagation constants, full exterior trace or tail
bounds, or a general X/CB exclusion. RESULT.md maps its precise output
to the separately conditional B-P and B-Q budgets.
