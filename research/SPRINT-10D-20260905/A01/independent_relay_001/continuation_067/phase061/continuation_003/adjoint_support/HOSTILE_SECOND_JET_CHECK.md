# Bounded hostile check of the lead's first-plus-second-jet argument

Terminal verdict: **CHECKPOINT**. This is an author-side hostile check of a new derivation sent by the lead after the earlier RESULT.md was saved. It is not an independent verifier result. I find no mathematical counterexample or sign failure in the stated three-dimensional argument, subject to the standard smooth elliptic/shape-calculus dependencies spelled out below. The conclusion is density of a REAL LINEAR SPAN of jets, not exact physical attainability or a positive-cone statement.

The original problem remains unresolved. Same bounded helper, gpt-6-astra / ultra requested, backend UNVERIFIED; no new agent or verifier.

## 1. Scope and the exact statement being checked

Use B,C,U_*,g,T and the obstacle-outward normals from companion RESULT.md. Let P be any nonempty relatively open patch of Gamma_C. For real rho in C_c^infinity(P), vary C by the exact normal graph x -> x+t rho(x)nu_C(x), keep B and the coefficient-one incident plane fixed, and let

\[
J_1(\rho)=\partial_{\nu_B}w,\qquad
J_2(\rho,\rho)=\partial_{\nu_B}a,
\]

where w and a are the first and second Eulerian derivatives of the actual total field at t=0. The statement checked is

\[
\overline{\operatorname{span}_{\mathbb R}\{J_1(\rho),J_2(\rho,\rho):
\rho\in C_c^\infty(P;\mathbb R)\}}
=L^2(\Gamma_B;\mathbb C)_{\mathbb R}.
\tag{1.1}
\]

Consequently the projected jets span densely in N_Omega-perp for any fixed finite shell normal space. The proof does not require classifying the first-order annihilator alone. Thus (1.1), if accepted, does not contradict the earlier report's unresolved first-order kernel question.

## 2. Actual second derivative: sign and missing-term test

On the moved wall, U_t(x+t rho nu)=0. Differentiating twice in the fixed normal-graph chart gives

\[
w=-\rho g,
\qquad
a=-2\rho\partial_\nu w-\rho^2\partial_\nu^2U_*
\quad\text{on }\Gamma_C.
\tag{2.1}
\]

Here the particle acceleration is zero, because the chart is x+t rho nu with the BASE normal held fixed along the path. The tangential trace of U_* is identically zero. The normal-coordinate Laplacian therefore gives

\[
\partial_\nu^2U_*=-H g,
\qquad H=\operatorname{div}\nu_C.
\]

Let Lambda=Lambda_CC be the C-to-C block of the actual outgoing exterior Dirichlet-to-Neumann map for B union C, with zero Dirichlet data on B. Since partial_nu w=-Lambda(rho g),

\[
a|_{\Gamma_C}=2\rho\Lambda(\rho g)+H\rho^2 g,
\qquad a|_{\Gamma_B}=0.
\tag{2.2}
\]

No tangential derivative of rho is missing from this Dirichlet trace formula. Such terms enter other material-normal or Neumann formulas; the direct twice-differentiated trace in this specified chart is (2.1). The observation wall B is fixed, so its normal derivative has no additional transport term.

To make this more than a formal derivative calculation, one uses the standard smooth dependence of the physical exterior solution under smooth compactly supported diffeomorphisms. A direct justification is to extend the normal graph to a diffeomorphism equal to the identity near B and outside a large ball, pull the PDE to a fixed truncated exterior with its fixed exact outgoing outer DtN condition, and differentiate the inverse of the resulting elliptic Fredholm operator. Its coefficients and boundary forcing are C2 in t; the operator at t=0 is invertible by exterior Dirichlet uniqueness. The inverse remains C2 locally by the resolvent identity. Elliptic regularity then yields the classical traces in (2.1)-(2.2). Small t preserves the smooth physical geometry and connected exterior. The fixed Eulerian incident wave has derivative zero.

## 3. Paired Hessian and polarization

Let z be a real-Hilbert annihilator of every first jet supported in P, and let v be its outgoing adjoint with v_B=conjugate(z), v_C=0; write q=partial_nu_C v. Companion RESULT.md gives

\[
\operatorname{Re}(gq)=0\quad\text{on }P.
\tag{3.1}
\]

The same bilinear Green identity, now for a and v, gives a PLUS boundary-data pairing,

\[
\operatorname{Re}\int_{\Gamma_B}\overline z\,J_2(\rho,\rho)
=\operatorname{Re}\int_{\Gamma_C}a q
=2\operatorname{Re}\int_P\rho q\Lambda(\rho g).
\tag{3.2}
\]

The curvature term vanishes by (3.1). Thus the sign in the lead's Hessian formula is correct. Bilinear reciprocity for outgoing fields implies Lambda(x,y)=Lambda(y,x), with kernels taken relative to surface measure.

If (3.2) vanishes for every real rho, real polarization and disjointly supported test functions imply, for distinct x,y in P,

\[
\operatorname{Re}\{\Lambda(x,y)
[q(x)g(y)+q(y)g(x)]\}=0.
\tag{3.3}
\]

Distributional terms supported on the kernel diagonal do not affect this conclusion and cannot cancel an off-diagonal singularity. No factor of two changes the zero condition.

## 4. The precise DtN kernel dependency and its physical derivation

The needed local lemma is the following, for smooth compact boundaries in R3, any fixed real k>0, and the exterior normal convention used here:

\[
\begin{split}
\operatorname{Re}\Lambda(x,y)
&=\frac{1}{2\pi}\,d_\Gamma(x,y)^{-3}
 +O(d_\Gamma(x,y)^{-2}(1+|\log d_\Gamma(x,y)|)),\\
\operatorname{Im}\Lambda(x,y)&\text{ extends smoothly across }x=y.
\end{split}
\tag{4.1}
\]

The error bound is deliberately weaker than sharp expansions and is sufficient below. The lemma concerns a fixed frequency and a local elliptic singularity, not a high-frequency nontrapping approximation.

Here is a boundary-integral verification reducing it to the standard classical pseudodifferential calculus on a smooth compact surface. On the FULL boundary Gamma_B union Gamma_C let S+ and K+ be respectively the single-layer trace and the principal-value double-layer operator for Phi+(x,y)=e^{ik|x-y|}/(4pi|x-y|). The exterior representation and exterior trace, with nu pointing into the fluid, give

\[
w=D^+f-S^+\Lambda^+f,
\qquad S^+\Lambda^+=-\tfrac12 I+K^+.
\tag{4.2}
\]

The local single-layer singularity 1/(4pi|x-y|) has principal symbol 1/(2|xi|_Gamma). The double-layer operator is order -1: the numerator nu_y dot (x-y) is O(|x-y|²) on a smooth surface, canceling two powers of its cubic denominator. Thus S+ is elliptic of order -1 and K+ has order -1. A classical pseudodifferential PARAMETRIX of S+, applied to (4.2), gives

\[
\Lambda^+\in\Psi^1,\qquad
\sigma_1(\Lambda^+)=-|\xi|_\Gamma,
\tag{4.3}
\]

with remainder of order zero after subtracting that principal part. No global inverse of S+ is assumed: interior Dirichlet eigenvalues can obstruct such an inverse, but do not obstruct an elliptic parametrix. The smoothing remainder composed with Lambda remains smoothing by its usual Sobolev mapping properties.

In geodesic coordinates at x, the off-diagonal kernel of -|D| on a two-dimensional tangent plane is +(2pi)^{-1}|x-y|^{-3}; this follows from the singular-integral formula for the half-Laplacian. An order-zero classical remainder has off-diagonal singularity no worse than the error displayed in (4.1). Coordinate and surface-density corrections are lower order. Restricting to the CC block leaves the same local diagonal singularity.

For the smoothing assertion, repeat (4.2) for the incoming fundamental solution Phi- and incoming map Lambda-. Their difference satisfies

\[
S^+(\Lambda^+-\Lambda^-)
=(K^+-K^-)-(S^+-S^-)\Lambda^-.
\tag{4.4}
\]

Both kernel differences on the right are smoothing, since

\[
\Phi^+-\Phi^- =\frac{i\sin(k|x-y|)}{2\pi|x-y|}
\]

is smooth across x=y, as are all its boundary-normal derivatives. Applying an elliptic parametrix again proves Lambda+ minus Lambda- smoothing. Because the PDE, surfaces and normals are real, Lambda- is the ENTRYWISE conjugate of Lambda+. Therefore Im Lambda+ is smoothing, and so is its CC block. This proves the needed distinction between the real singular part and the smooth radiation part without excluding any positive interior eigenfrequency.

As an independent consistency check, reciprocity gives Lambda^T=Lambda, while the sesquilinear outgoing Green identity gives (Lambda-Lambda*)/(2i)=k F*F for the far-field normalization e^{ikr}F/r. The boundary-to-angle Poisson far-field operator F has a smooth kernel. This also identifies the imaginary part as smoothing. The singular proof uses neither an optical identity for the physical plane nor a finite angular truncation.

## 5. The singular limit forces the variable multiplier to be constant

Choose a small connected patch P0 compactly inside P on which g is nonzero. Such a patch exists because g cannot vanish on an open wall patch. Write, only on P0,

\[
g=|g|e^{i\theta},\qquad q=i a\overline g,
\qquad a\text{ real and smooth}.
\]

No assertion at zeros of g is used. Put Z=conjugate(g(x))g(y)=R+iI and Lambda=L+iM. Substitution into (3.3) gives, up to a common minus sign,

\[
[a(x)-a(y)]I L+[a(x)+a(y)]R M=0.
\tag{5.1}
\]

For y=exp_x(t e), t>0 and a unit tangent e, Taylor expansion gives

\[
a(x)-a(y)=-t\,d a_x(e)+O(t^2),
\]

\[
I=t|g(x)|^2\,d\theta_x(e)+O(t^2).
\]

The first product in (5.1) therefore has the leading term

\[
-\frac{|g(x)|^2}{2\pi t}\,d a_x(e)d\theta_x(e).
\]

The order-zero kernel remainder contributes at worst O(1+|log t|), and the M term is bounded because M is smooth. Multiplying (5.1) by t and taking the limit gives

\[
d a_x(e)d\theta_x(e)=0\quad\text{for every tangent }e.
\tag{5.2}
\]

Whenever d theta_x is nonzero, the product of these two real linear forms vanishes identically only if d a_x=0. One may see this by choosing e with d theta_x(e)!=0 and perturbing it in every tangent direction.

The set where d theta is nonzero is dense in P0. Otherwise some nonempty open subpatch has d theta=0 and thus constant phase for g. After multiplying U_* by a constant phase, its imaginary part would have zero Dirichlet and Neumann data on that subpatch. Boundary Cauchy uniqueness makes U_* constant-phase throughout connected G_*. This contradicts U_*=exp(ik x dot d)+O(1/|x|): choose a sequence of points along d where the rotated incident plane has imaginary part one. Hence no constant-phase patch exists.

Continuity now gives d a=0 everywhere on P0, so a is constant there. The constant-multiplier Cauchy argument from companion RESULT.md then gives v=i a conjugate(U_*) throughout G_*. Outgoing decay forces a=0 and v=0, hence z=0. This contradicts any nonzero common first-and-second annihilator.

This order comparison uses the actual surface dimension TWO. In physical dimension two, the leading kernel would scale as |t|^{-2}; after the two first-order differences its contribution would be bounded and could compete with the smooth imaginary part. The argument is not silently transferred to that different dimension.

## 6. Density: the L2 dual and the projection require explicit handling

For z merely in L2(Gamma_B), the cross-boundary Dirichlet Poisson kernel gives a well-defined outgoing adjoint in the transposition sense, smooth near Gamma_C, and q is smooth there. This follows because Gamma_B and Gamma_C have positive separation: all derivatives of the cross kernel are smooth on their compact product. Equivalently approximate z by smooth z_j, use the cross-kernel estimates to obtain C^m convergence of q_j near C for every m, and pass the pairings to the limit. The adjoint retains boundary value conjugate(z) on B and outgoing behavior. Thus a proof restricted to smooth annihilators need not be silently substituted for the L2 claim.

Apply the previous contradiction to every L2 real-Hilbert annihilator of the jet family. Its annihilator is zero; the Hilbert-space orthogonal-complement criterion proves (1.1). A bounded orthogonal projection of a dense real span is dense in its range, so the same conclusion holds after projection off any fixed finite N_Omega. No shell eigenfield is extended in this density argument.

The span allows arbitrary REAL linear coefficients. In particular a negative multiple of a quadratic jet is a member of the linear span but is not supplied by replacing rho with -rho, since J2(-rho,-rho)=J2(rho,rho). This is the precise obstruction to inferring a cone or attainable-set conclusion from (1.1). No tame inverse, quantitative control cost, or convergent nonlinear correction follows merely from dense span.

## 7. Source and dependency audit

The lead supplied the proposed second-jet proof after the first-order report. This note reconstructs the potentially fragile signs, local kernel order, surface dimension, dense-phase step, and L2 dual extension. It does not claim independent verifier status or authorship of the lead's proposal.

Actual native theorem search was run for the local DtN symbol. Targeted primary-source retrieval found Girouard, Karpukhin, Levitin and Polterovich, *The Dirichlet-to-Neumann map, the boundary Laplacian, and Hörmander's rediscovered manuscript*, Journal of Spectral Theory 12 (2022), 195-225, DOI 10.4171/JST/399, arXiv:2102.06594. The publisher PDF was downloaded here as GKLP_JST399.pdf, extracted, and its Section 2.1 symbol calculation context and Section 4.1 Helmholtz discussion were read. The first mirror download failed and is recorded separately. [Primary paper](https://ems.press/content/serial-article-files/33866).

The source's relevant statement is: for a smooth boundary of a bounded Riemannian domain and a real Helmholtz parameter outside its Dirichlet spectrum, the interior DtN map is a classical elliptic operator of order one with principal symbol |xi| for its outward-normal convention. Section 2.1 writes the Laplace DtN map as the boundary square-root Laplacian plus an order-zero operator and points to detailed symbolic-calculus references. There is no numbered standalone theorem for the particular symbol statement in Section 4.1. This source is context, not a theorem applied unchanged to a radiating exterior or to resonant bounded interiors. Section 4 above supplies the exterior sign and incoming/outgoing smoothing argument directly through the layer operators and an elliptic parametrix.

The remaining standard dependencies for a complete lead proof are explicit: smooth elliptic boundary regularity and boundary Cauchy continuation; smooth exterior Dirichlet well-posedness under small diffeomorphisms; classical smooth-surface layer-operator pseudodifferential calculus, its elliptic parametrices, and its off-diagonal kernel expansion; and Hilbert-space separation. This bounded note checked their exact uses but is not a formal proof of the general pseudodifferential calculus.

## 8. Outcome and first next arrow

No flaw was found in the stated 3D joint first/second-jet density argument under those standard dependencies. The earlier first-order annihilator question remains unclassified, but no nonzero first-order annihilator can also kill every second normal-graph derivative on an open C patch.

For physical continuation the first next arrow is now the signed/cone and quantitative realization problem: turn a dense real linear span of first and second jets into an actual small smooth shape path with the required whole-boundary correction. This note does not supply that arrow and does not promote jet density to the original fixed-incidence theorem.
