# Mechanism P: principal-symbol sign and actual stationary descent

Terminal verdict: **CHECKPOINT**. The proposed symbol and its conditional descent implication pass this bounded author-side check. No independent verifier was called. The phase-locked case remains unresolved, and the original inverse-obstacle problem remains unresolved.

Same sole reused gpt-6-astra / ultra support; effective backend identity UNVERIFIED; RH_MODE=RETHLAS_ONLY. The lead reports its separate request is in flight; this note does not use or predict that verifier's result. No new agent, model session, parameter campaign, or numerical test was run.

## 1. Precise functional and admissibility hypotheses

Let B,C be the fixed disjoint smooth physical obstacles from the companion reports, with positively separated closures and connected exterior of their union. The observation wall Gamma_B remains fixed. The incident wave remains exactly exp(ik x dot d) with the original k>0 and d. Write

\[
F(C)=g_B(C)=\partial_{\nu_B}U_{B\cup C}|_{\Gamma_B}.
\]

Let Q be a FIXED bounded orthogonal projection on the complex Hilbert space L2(Gamma_B), viewed also as a real Hilbert space with pairing Re integral conjugate(z)f. For the shell application, Q is projection onto N_Omega-perp with A,B and Omega=B minus closure(A) fixed, so Q does not change when C moves. Define

\[
\mathcal J(C)=\tfrac12\|QF(C)\|_{L^2(\Gamma_B)}^2,
\qquad z=QF(C).
\tag{1.1}
\]

The stated formula z=QF is correct because Q*=Q=Q². For a general bounded observation operator Q, the adjoint datum would instead be Q*QF. For a C-dependent projection there would be additional derivative terms; that different functional is not covered here.

Assume C is stationary for (1.1) with respect to every smooth REAL normal velocity compactly supported in an allowed open C patch P. No volume, area, sign, or other constraint on those velocities is imposed. A constrained stationarity equation could differ from the one below.

For a velocity rho, use the actual normal graph x -> x+t rho(x)nu_C(x), extended to a smooth ambient diffeomorphism fixed near B and outside a large ball. Let J1 rho and J2(rho,rho) be the first and second derivatives of F in this chart. The standard smooth exterior dependence and exact boundary formulas were checked in HOSTILE_SECOND_JET_CHECK.md. They apply to each fixed smooth rho; no frequency-uniform estimate on a shape neighborhood is assumed.

Let V be the actual outgoing adjoint with V|B=conjugate(z), V|C=0, and put

\[
g=\partial_{\nu_C}U_{B\cup C},\qquad
q=\partial_{\nu_C}V.
\]

Stationarity and the exact Green identity give Re(gq)=0 on P. On a small patch P0 inside P where g is nonzero, write

\[
g=u+iv=r e^{i\theta},\quad r>0,\qquad
q=i b\overline g,\quad b\in\mathbb R.
\tag{1.2}
\]

Here u,v are the REAL and IMAGINARY PARTS of g; they are not the adjoint field V. The functions r,theta,b are smooth on P0. All subsequent division or phase notation is restricted to this nonvanishing patch; nothing is asserted at zeros of g.

## 2. The FULL objective Hessian and its exact symmetric operator

Differentiating the squared norm with Q fixed gives

\[
\mathcal J''(C)[\rho,\rho]
=\|QJ_1\rho\|^2
 +\operatorname{Re}\int_{\Gamma_B}\overline z\,J_2(\rho,\rho).
\tag{2.1}
\]

Thus freezing z in the second term does not discard its derivative: that derivative is exactly the nonnegative first term. The actual second boundary trace is

\[
a_C=2\rho\Lambda(\rho g)+H\rho^2g,
\]

where Lambda=Lambda_CC is the physical outgoing C-to-C DtN block with zero B trace. The curvature term vanishes in the pairing by Re(gq)=0. Therefore the second term in (2.1) is exactly

\[
\mathcal H_z(\rho)=2\operatorname{Re}\int\rho q\Lambda(\rho g).
\tag{2.2}
\]

Write Lambda=Rop+i Iop entrywise. Both operators have real kernels and are symmetric for the real L2 pairing; Rop has order one and principal symbol -|xi|, while Iop is smoothing. These facts, including the exterior-normal sign, were independently checked by the outgoing/incoming layer-parametrix argument in HOSTILE_SECOND_JET_CHECK.md, Section 4.

Let M_f denote multiplication by a real function f. Substituting (1.2) into (2.2), the Rop contribution is

\[
2\langle\rho,
(M_bM_vRopM_u-M_bM_uRopM_v)\rho\rangle_{\mathbb R}.
\]

Symmetrizing EXACTLY, rather than dropping antisymmetric terms informally, gives

\[
\boxed{\quad
A_R=M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v.
\quad}
\tag{2.3}
\]

In particular there is no missing factor of two: if K=M_bM_vRopM_u-M_bM_uRopM_v, then A_R=K+K* and 2<rho,K rho>=<rho,A_R rho>.

The Iop contribution is minus the quadratic form of the symmetric smoothing operator

\[
S=M_u(M_bIop+IopM_b)M_u
 +M_v(M_bIop+IopM_b)M_v.
\tag{2.4}
\]

Consequently

\[
\mathcal H_z(\rho)=\langle\rho,(A_R-S)\rho\rangle_{\mathbb R}.
\tag{2.5}
\]

The minus sign in front of this smoothing term is correct. It does not mean S has a definite sign for variable b. The sign is immaterial for the high-frequency principal-symbol test, because S is smoothing.

## 3. Principal symbol: independent sign calculation and subprincipal cancellation

Set C0=[M_b,Rop]. Because multipliers commute,

\[
A_R=M_v[C0,M_u]-M_u[C0,M_v].
\tag{3.1}
\]

This identity is useful for counting orders. The first commutator has order zero, and the second commutators have order minus one. An order-zero/subprincipal term of Rop first becomes order minus one and then order minus two. Thus such a term cannot contribute to the order-minus-one symbol of A_R. Multiplication or diagonal terms cannot restore a missing order-zero contribution, since the exact double-commutator identity already removes that order.

Use the Fourier convention D=-i partial_x, so [D_j,M_f]=-i M_partial_j f. For p1(x,xi)=-|xi|_Gamma, the principal symbol of the first commutator is

\[
c_0=i\,db\cdot\partial_\xi p_1
=-i\,db\cdot\widehat\xi.
\]

At a point in orthonormal/geodesic coordinates,

\[
\sigma_{-1}([C0,M_u])
=\frac1i\partial_\xi c_0\cdot du
=-\frac{db\cdot du-(db\cdot\widehat\xi)(du\cdot\widehat\xi)}{|\xi|}.
\tag{3.2}
\]

Combining the two terms of (3.1) and using

\[
u\,dv-v\,du=r^2d\theta
\]

gives exactly

\[
\boxed{\quad
a_{-1}(x,\xi)
=\frac{r(x)^2}{|\xi|}
\big[db\cdot d\theta
 -(db\cdot\widehat\xi)(d\theta\cdot\widehat\xi)\big].
\quad}
\tag{3.3}
\]

All contractions and norms use the induced surface metric. This confirms the proposed PLUS sign. Derivatives of the amplitude r cancel in u dv-v du. Coordinate-density corrections and the subprincipal symbol of Rop only affect lower orders.

There is a second, kernel-based sign check. Off the diagonal, the exact Rop part of (2.3) has kernel

\[
[b(x)-b(y)]\,[v(x)u(y)-u(x)v(y)]\,Rop(x,y).
\]

For y=x+h, the two bracketed first differences multiply to

\[
r(x)^2\,(db\cdot h)(d\theta\cdot h)+O(|h|^3).
\]

The leading Rop kernel is +(2pi)^{-1}|h|^{-3}. Multiplying the inverse Fourier kernel of -|xi| by h_i h_j corresponds to minus differentiating -|xi| twice in xi. It therefore gives PLUS partial_i partial_j |xi|, which is (delta_ij-hatxi_i hatxi_j)/|xi|. This reproduces (3.3), including its sign and normalization. The lower-order Rop kernel is multiplied by two first differences and cannot contribute at order minus one.

## 4. Negative directions and the precise necessary phase-lock condition

The C surface is two-dimensional. For unit covector n=hatxi, choose a unit covector m perpendicular to n. If beta=db and tau=dtheta, then

\[
\beta\cdot\tau-(\beta\cdot n)(\tau\cdot n)
=(\beta\cdot m)(\tau\cdot m).
\tag{4.1}
\]

The symmetric matrix associated with the right side is sym(beta tensor tau), whose two eigenvalues are

\[
\frac{\beta\cdot\tau+|\beta||\tau|}{2},
\qquad
\frac{\beta\cdot\tau-|\beta||\tau|}{2}.
\tag{4.2}
\]

If beta and tau are not parallel, the smaller eigenvalue is strictly negative. Negative parallelism also gives a negative direction. When tau!=0, nonnegativity in every covector direction is equivalent to

\[
\boxed{db=\lambda\,d\theta,\qquad\lambda\ge0.}
\tag{4.3}
\]

The case beta=0 is included by lambda=0. Thus the proposed necessary condition is correct; its proof must exclude negative parallelism in addition to nonparallelism. Where dtheta=0, (3.3) gives no pointwise restriction on db. Where g=0, the local phase parametrization was not made.

Locally on a region where dtheta!=0, (4.3) says that b is a nondecreasing function of the phase coordinate theta. This is only a necessary microlocal condition. It is not asserted to be sufficient for a local minimum or to be realized by an actual adjoint.

## 5. Real oscillatory controls beat the positive first-derivative term

Suppose a_-1(x0,xi0)<0 at a point of P0 and a nonzero tangent covector. Choose coordinates and a REAL affine phase psi with dpsi(x0)=xi0, then shrink the patch so that dpsi never vanishes and

\[
a_{-1}(x,d\psi(x))<-c<0
\]

throughout the support of a nonzero real chi in C_c^infinity(P0). Set

\[
\rho_N=\chi\cos(N\psi).
\tag{5.1}
\]

These are real, smooth, admissible velocities. Classical symbol expansion for an order-minus-one operator applied to chi exp(plus/minus iN psi) gives

\[
A_R(\chi e^{\pm iN\psi})
=N^{-1}e^{\pm iN\psi}
 a_{-1}(x,\pm d\psi)\chi+O_{L^2}(N^{-2}).
\]

The principal symbol is even in xi. Nonstationary-phase integration removes the cross terms with phase 2N psi, so

\[
\langle\rho_N,A_R\rho_N\rangle
=\frac1{2N}\int\chi^2a_{-1}(x,d\psi)\,dS+O(N^{-2}).
\tag{5.2}
\]

The coefficient 1/2 is the real-cosine average and is positive. Smoothing operators applied to rho_N are O(N^{-M}) for every M.

The map J1 from C velocities to the B normal response also has a smooth cross-boundary kernel, since B and C are positively separated. Multiplication by the fixed smooth g does not change this property. Repeated integration by parts against exp(plus/minus iN psi) therefore gives

\[
\|QJ_1\rho_N\|_{L^2(\Gamma_B)}=O(N^{-M})
\quad\text{for every }M,
\tag{5.3}
\]

because Q is bounded. This remains true for the finite-shell projection even though Q is nonlocal.

Combining (2.1), (2.5), (5.2), and (5.3), the FULL objective Hessian satisfies

\[
\boxed{\quad
\mathcal J''(C)[\rho_N,\rho_N]
=\frac1{2N}\int\chi^2a_{-1}(x,d\psi)\,dS
 +O(N^{-2})<0
\quad}
\tag{5.4}
\]

for all sufficiently large integers N. The nonnegative squared first-derivative norm has not been neglected; its smoothing decay is the reason it cannot remove this negative direction.

## 6. From negative Hessian to an ACTUAL physical descent

Choose one sufficiently large but FIXED N in (5.4). Then choose t small. The normal graph C_t exists and is smooth; an ambient diffeomorphism fixed near B and at infinity realizes it. For sufficiently small |t|, the obstacles stay separated, their union's exterior stays connected, and all original physical hypotheses remain valid. The direction's high derivatives may make the permitted t interval very small, but there is no requirement that it be uniform in N.

Actual C2 shape dependence and stationarity give

\[
\mathcal J(C_t)=\mathcal J(C)
+\tfrac12t^2\mathcal J''(C)[\rho_N,\rho_N]+o(t^2).
\]

Since the fixed coefficient of t² is strictly negative, both signs of sufficiently small nonzero t give

\[
\mathcal J(C_t)<\mathcal J(C).
\tag{6.1}
\]

This is strict descent of the actual same-plane physical objective, not descent of a truncated mode model or an arbitrary-source replacement. Any local minimum in the ordinary smooth normal-graph topology must therefore obey (4.3) wherever g!=0 and dtheta!=0. The same contradiction applies to a local minimum defined using any fixed sufficiently regular C^m shape norm: once N is fixed, t rho_N tends to zero in that norm. It also tends to zero in the C-infinity topology.

No uniform shape-step size, improvement rate, compactness of a minimizing sequence, bounded inverse, or convergent iteration follows from this argument. In particular it does not exclude a stationary residual with the phase-locked configuration (4.3). Along its null principal directions, lower-order and smoothing terms would need a separate analysis.

## 7. Dependencies, source provenance, and first remaining arrow

The exact physical first/second derivative identities, the outgoing DtN principal symbol and smoothing imaginary part, and the smooth cross-boundary kernel are the carrying dependencies from this support's earlier HOSTILE_SECOND_JET_CHECK.md. Their normal signs and physical scopes were checked there. The present commutator symbol, symmetrization, and cosine test were reconstructed directly; no additional paper theorem is imported. A fresh native theorem query for commutator symbols and oscillatory tests returned no directly applicable result, and its raw output is preserved. The local mathematical provenance remains the existing downloaded GKLP primary-source context and the explicit exterior layer-parametrix derivation already recorded; no bounded-interior nonresonance restriction is imposed here.

Reproduction requires checking the exact symmetrization (2.3)-(2.5), the commutator convention (3.2), the independent kernel sign check, and the nonstationary-phase estimates (5.2)-(5.3). No numerical output is used. The file's hash is recorded in append-only native memory for the lead's package manifest.

No sign or missing-order flaw was found under the exact hypotheses in Section 1. The first remaining arrow is to exclude or exploit an ACTUAL nonzero stationary residual satisfying db=lambda dtheta with lambda>=0, including the lower-order/null-symbol directions. The present result neither resolves that phase-locked case nor converts conditional local descent into an original equal-data obstacle pair or a general uniqueness proof.
