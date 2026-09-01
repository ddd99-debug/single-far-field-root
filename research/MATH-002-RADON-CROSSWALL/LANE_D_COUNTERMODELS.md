# Lane D — exact countermodels and route separation

## Isolated scope

This first report was derived without using the conclusions of Lanes A--C.
Its purpose is not to construct a counterexample to the coefficient-one
problem.  It tests which parts of a proposed Radon/cross-wall proof survive
when the final singleton-incidence gate is removed.

LANE_D_ROUTE_CLASSIFICATION = BLOCKED_BY_EXACT_GENERALIZED_INCIDENCE_COUNTERMODEL

PHYSICAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE

## D1 — an exact ball-annulus countermodel

Fix an integer \(\ell\geq1\), choose \(m\) with \(1\leq |m|\leq\ell\), and let
\(\alpha<\beta\) be consecutive positive zeros of the spherical Bessel
function \(j_\ell\).  Put

\[
D=B_{\alpha/k}(0),\qquad
G=\{x:\alpha/k<|x|<\beta/k\},
\]

and

\[
h(x)=j_\ell(k|x|)Y_\ell^m(\widehat x).
\tag{D1.1}
\]

Here \(Y_\ell^m\) is a complex spherical harmonic with the standard
\(e^{im\varphi}\) azimuthal factor.

### Exact Helmholtz and incidence checks

The function \(h\) is an entire solution of

\[
(\Delta+k^2)h=0.
\]

The plane-wave expansion gives the exact Herglotz representation

\[
h(x)=\int_{S^2}e^{ikx\cdot\omega}g_{\ell m}(\omega)\,dS(\omega),
\qquad
g_{\ell m}=(4\pi i^\ell)^{-1}Y_\ell^m
\tag{D1.2}
\]

under the usual orthonormal spherical-harmonic convention.  Thus \(h\) is a
legitimate entire incident wave, but its angular spectrum is an \(L^2\)
spherical-harmonic density rather than the required singleton
\(\delta_d\).

Since \(j_\ell(\alpha)=0\), \(h=0\) on \(\partial D\).  Take the total field
to be \(u=h\) and the scattered field to be zero.  The scattered field is
outgoing, \(D\) is smooth and bounded, and \(X_D\) is connected.  This is an
exact sound-soft direct problem for the Herglotz incidence (D1.2).

Since \(j_\ell(\alpha)=j_\ell(\beta)=0\),

\[
0\ne h|_G\in H_0^1(G).
\tag{D1.3}
\]

The annulus \(G\) is a bounded connected open subset of \(X_D\).  Hence
(D1.1)--(D1.3) form an exact obstacle-plus-pocket configuration after only
the prescribed singleton incidence is relaxed.

### Exact generalized-incidence boundary-source check

Let \(\nu_D\) point outward from \(D\) into \(X_D\) and set

\[
q_D=\partial_{\nu_D}h
=k j_\ell'(\alpha)Y_\ell^m
\quad\text{on }\partial D.
\]

With

\[
S_\Gamma\rho(x)=\int_\Gamma\Phi_k^+(x-y)\rho(y)\,dS_y,
\qquad
(\Delta+k^2)\Phi_k^+=-\delta,
\]

exterior Green representation gives

\[
S_{\partial D}q_D=0\quad\text{in }X_D,
\qquad
V_{\partial D}q_D=h|_{\partial D}=0.
\tag{D1.4}
\]

Consequently the exact affine system for this generalized incidence is

\[
u=h-S_{\partial D}q_D=h,
\qquad
h|_{\partial G}-\gamma_{\partial G}S_{\partial D}q_D=0.
\tag{D1.5}
\]

No source surface has been crossed by analytic continuation; (D1.4) is the
ordinary interior-eigenvalue kernel of the single-layer operator.
This is not the frozen coefficient-one affine system: it has
\[
V_{\partial D}q_D=h|_{\partial D}=0,\qquad u=h-S_{\partial D}q_D,
\tag{D1.5a}
\]
whereas the target requires
\[
V_{\partial D}q_D=p_d|_{\partial D}\ne0,\qquad
u=p_d-S_{\partial D}q_D.
\tag{D1.5b}
\]

### Current and phase checks

Writing \(Y_\ell^m(\theta,\varphi)=A_{\ell m}(\theta)e^{im\varphi}\), with
\(A_{\ell m}\) real, gives away from the angular zero set

\[
J[h]
=\operatorname{Im}(\overline h\nabla h)
=\frac{m\,j_\ell(k r)^2|Y_\ell^m|^2}{r\sin\theta}\,e_\varphi.
\tag{D1.6}
\]

The current is azimuthal and has closed circular streamlines.  Because
\(h|_G\in H_0^1(G)\), its zero-extended current is distributionally
divergence-free and all B1 affine-slice fluxes vanish.  Therefore every
one-dimensional Fourier-slice consequence of that divergence equation is
also satisfied.

On either spherical wall, the nonzero normal derivative is a real radial
constant times \(Y_\ell^m\).  Its phase varies as \(m\varphi\).  On no
relatively open patch of the regular part of either wall does it lie in one
fixed real line \(e^{i\theta_0}\mathbb R\).  Thus the countermodel also
satisfies the phase-twisting conclusion analogous to MATH-001 D1.

### The target hypothesis that is relaxed

The incidence in (D1.2) is not

\[
p_d(x)=e^{ikd\cdot x}
\]

with coefficient one. Accordingly, the frozen affine equations (D1.5b), the
plane-wave asymptotic \(d\cdot J\to k\), and its physical sign/slab
consequences are unavailable. These mismatches all arise from relaxing the
one singleton-incidence hypothesis, but they are load-bearing target equations
and are not hidden. The model is therefore a countermodel only to the
Radon/current plus homogeneous Fredholm-kernel subroute, not to a
singleton-aware affine range argument.

## D2 — real radial equality model

Taking \(\ell=m=0\) and two consecutive positive zeros of \(j_0\) produces
the same ball-annulus construction with real \(h=j_0(k|x|)\).  Then

\[
J[h]\equiv0.
\]

It satisfies every current-flux and slice-evolution identity with maximal
degeneracy.  It fails the phase-twisting condition as well as singleton
incidence.  This model is useful for detecting claims that a compactly
supported slice mass or zero current alone is contradictory; it is not the
strong route-separation model, which is D1 with \(m\ne0\).

## D3 — exact nonradiating-source reduction

For either annular pocket let

\[
W=E_G(h|_G)\in H_c^1(\mathbb R^3),
\qquad
\mu=(\Delta+k^2)W\in H_c^{-1}(\mathbb R^3).
\]

Then, distributionally,

\[
\widehat\mu(\xi)=(k^2-|\xi|^2)\widehat W(\xi),
\tag{D3.1}
\]

and with the outgoing fundamental solution,

\[
\Phi_k^+*\mu=-W.
\tag{D3.2}
\]

Thus \(\mu\) is exactly nonradiating and its Fourier transform vanishes on
\(|\xi|=k\).  The Radon transform of the zero-extended current adds no
information to (D3.1)--(D3.2): its Fourier-slice identity is simply the
Fourier transform of

\[
\operatorname{div}\bigl(1_GJ[h]\bigr)=0.
\]

This supplies an exact countermodel to any inference from on-shell
annihilation, slice flux, or homogeneous layer-potential kernels to
\(W=0\).

## D4 — attempts at a true coefficient-one construction

For a sound-soft ball under \(p_d\), the partial-wave coefficients are fixed
simultaneously in every angular order.  A second concentric zero sphere would
require the same Bessel/Hankel ratio at two radii for all \(\ell\), and the
large-order asymptotic forces the radii to coincide.  This is the already
audited MATH-001 ball obstruction.

Replacing the obstacle density by an arbitrary source on the proposed pocket
wall can force a compact nodal field, but then the source lies on
\(\partial G\), not on \(\partial D\).  Continuing the resulting layer
potential through that source wall is invalid.  Conversely, prescribing a
single-layer field on \(\partial D\) that equals \(h-p_d\) on an exterior
open set would, by UCP, make an outgoing field equal the nonoutgoing
difference \(h-p_d\) throughout the unbounded exterior.  The far-zone
asymptotics rule this out.

No exact coefficient-one physical pocket is obtained.

## Route-separation verdict

The complex ball-annulus model D1 satisfies:

1. the Helmholtz equation and a smooth sound-soft obstacle;
2. an exact generalized-incidence homogeneous boundary-source system;
3. a nonzero \(H_0^1\) pocket;
4. every Radon-resolved current cancellation identity;
5. the slice-evolution identities;
6. phase-twisting normal data on every regular wall patch.

It does not satisfy the frozen coefficient-one equations
\(Vq=p_d|_{\partial D}\) and \(u=p_d-Sq\). Rather, it relaxes the incidence
to an exact Herglotz field and then satisfies the corresponding homogeneous
kernel system. Therefore the Radon/current and homogeneous cross-wall
subroute does not encode the singleton. A still-possible singleton-aware
affine range argument is precisely the non-tautological input left open.

LANE_D_FINAL = RADON_CROSSWALL_ROUTE_REFUTED_BY_EXACT_COUNTERMODEL

LANE_D_ROUTE_SCOPE = RADON_CURRENT_PLUS_HOMOGENEOUS_FREDHOLM_KERNEL_SUBROUTE

FIRST_MISSING_INPUT = A coefficient-one affine range obstruction that survives multiplication by the unknown pocket indicator.

This is a route-refutation result, not a refutation of UA-GLOBAL-001.
