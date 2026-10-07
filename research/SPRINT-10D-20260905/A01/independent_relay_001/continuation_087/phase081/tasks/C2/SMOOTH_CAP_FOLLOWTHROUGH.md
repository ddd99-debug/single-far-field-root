# Smooth-cap follow-through: the fixed-body repair is already excluded

Terminal verdict: **CHECKPOINT**. Original problem: **UNRESOLVED**. This addendum is AUTHOR_RESEARCH and DIRECT_REUSE_OF_C033; no new theorem priority or fresh verification is claimed.

## Actual order and correction

The first C2 packet derived a physical finite-channel obstruction, an exact evanescent tail calculation, and a smooth-cap Schur complement. It incorrectly described the forced-trace kernel equation as a genuinely open realization arrow for cap changes inside one fixed smooth body. The pre-correction packet remains intact in RESULT_v1_before_C033_read.md and STATE_DELTA_v1_before_C033_read.json.

At the lead's follow-through request, C2 chose a concrete finite C-infinity bump cap and derived the two-wall Taylor obstruction below. Before C2 read old contact proofs, the lead identified this as already covered by C033 and instructed a source check. C2 then read the complete finite-boundary-order lemma and Lemmas A, B and C in

`staged_continuation/terminal_stage_20260926d/carrying_inputs/C033_P.md`.

The exact proof is stronger than the proposed bump calculation: no tangent secondary zero sheet is permitted, and a shared exposed patch propagates to entire connected physical boundary components. No old verifier verdict is used as a premise. This is the first C2 exposure to that exact old proof, after the independent modal packet and bump derivation.

## 1. The finite smooth family actually tested

Start with one bounded C-infinity cup-like solid D0 whose connected boundary has a smooth finite dimple opening into its connected exterior. Choose local Cartesian coordinates (y,z) on a planar open disk strictly inside its bottom cap, so the cap is z=0 and the fluid locally lies above it. The disk is a proper subpatch of the cap; it does not terminate at the neck wall. The fixed rounded remainder joins the cap to a neck, lip and outside wall, with no physical corner. A smooth bowl can be constructed as a large sphere whose upper graph is changed by a smooth radial cutoff to a deep flat central patch, leaving the sphere unchanged near its equator. This is one connected smooth boundary and the fluid above the dimple connects vertically to infinity.

Choose R>0 with the closed disk |y|<=2R inside that planar patch. Let

\[
\phi(y)=
\begin{cases}
\exp\{-1/(1-|y|^2/R^2)\},&|y|<R,\\
0,&|y|\geq R.
\end{cases}
\]

For a in [0,A], replace only the cap subgraph z<0 by z<a phi(y). Choose finite A so A/e is less than the distance to the chosen mouth plane. Then every D_a is bounded and C-infinity, its cavity remains connected to the exterior through the same strictly positive finite aperture, and its entire cap is smooth at |y|=R. No neck pinches or zero-width passages are used. Distinct a give distinct actual physical geometries; for a<b, D_a is contained in D_b. The outer wall, lip, neck and cap annulus R<|y|<2R remain exactly fixed. Neither kR nor kA is assumed small, and the proof below uses no below-cutoff or chamber eigenvalue exclusion.

This is an actual admissible geometry family. Its scattering fields are the original U_a=p+u_a^s, with p=e^(ik x dot d) of coefficient one, zero on every physical wall and outgoing scattered part. No incident profile is selected at the cavity mouth.

## 2. Exact complete-field bound obtained before reading C033

Suppose a<b had equal complete complex far fields. Because G_b is the common connected exterior, Rellich and continuation give U_a=U_b throughout G_b. For every |y|<R, the true fluid vertical segment between h_a=a phi and h_b=b phi lies in G_a. Both endpoint values of U_a are zero: the lower is its own original trace, and the upper comes from U_b and equality from G_b.

Let M be the finite supremum of |partial_z² U_a| on a sufficiently small closed one-sided neighborhood of one rim point. Smooth physical wall regularity supplies this bound. The exact integral Taylor identity is

\[
0=U_a(y,h_b)-U_a(y,h_a)
=(h_b-h_a)\partial_zU_a(y,h_a)
+\int_{h_a}^{h_b}(h_b-z)\partial_z^2U_a(y,z)\,dz.
\]

Consequently,

\[
|\partial_zU_a(y,h_a)|\leq
\tfrac12 M(b-a)\phi(y).
\tag{2.1}
\]

This bound is for the **whole actual field**. It contains all transverse modes, all cap couplings, the full background scatter, and the exterior plane-wave forcing. No matrix entry or high-mode tail is deleted. It is not a claimed uniform quantitative lower bound for a measured far-field difference: M depends on the actual field and geometry.

At a rim point, phi is flat to every order, and the positive disk side contains an inward cone. If any Taylor jet of q(y)=partial_z U_a(y,h_a) were nonzero, its first nonzero homogeneous polynomial would be nonzero in some direction of that open cone, contradicting (2.1). Thus all q jets vanish at the rim. The zero Dirichlet trace and the Helmholtz equation then force all jets of U_a there to vanish. C2 initially pursued boundary strong unique continuation via normal-coordinate odd reflection. That route is valid only with its exact coefficient checks and was still being source-checked; it is unnecessary after the complete C033 proof was read.

The public primary-source search for the alternate route is preserved: native_sucp_search.json, Armstrong–Silvestre arXiv:1102.1673 PDF/text, and Aronszajn–Krzywicki–Szarski (1962) PDF/text. The latter's Carleman reduction/proof in sections 2–3 and second-order reduction in section 5, Remark 3 were read. These sources do not create a new result here, and no dependence on an unchecked reflection argument is needed for the final exclusion.

## 3. Exact old theorem used, with its actual hypotheses

The carrying C033 exposed-component assertion is:

Fix the original k>0 and d in S². For j=1,2 let D_j be bounded open one-sided C-infinity obstacles in R³ with connected exteriors; neither obstacles nor boundaries need be connected. Let U_j=e^(ik x dot d)+u_j^s be their actual sound-soft fields, zero on **all** of partial D_j, with outgoing u_j^s. Suppose the full complex far fields agree. Let E be the unbounded component of G_1 intersect G_2. Let C consist of common boundary points possessing a neighborhood where the boundaries and obstacle sides coincide and where the common exterior half-neighborhood belongs to E. Then C is a finite union of entire connected components of each physical boundary, with the same orientations. In particular, a common relatively open physical boundary patch incident to E propagates to complete shared boundary components.

The exact argument read is not a mere verdict. Its finite-order lemma uses the harmonic lift exp(kt)Re U, a weighted frequency identity including its signed original-wall term, a shifted-center sign check, and a dyadic power lower bound. Lemma A divides the difference of two zero traces by their positive geometric gap via the fundamental theorem of calculus. This quotient is zero on an accumulating open set. Its leading jet is the normal derivative of the first nonzero homogeneous harmonic Taylor polynomial. Both the value and this normal polynomial would be zero on a plane, forcing the harmonic polynomial to vanish by coefficient recursion, a contradiction. Lemma B applies this to same-normal exposed contacts and obtains local coincidence. Lemma C makes the coincidence set both open and closed in each compact connected boundary component. These are the exact mathematical dependencies used below.

## 4. Direct reuse gives a complete nonlinear cap-repair obstruction

### Scoped statement

No two distinct members D_a,D_b of the smooth finite family in section 1 have equal original full complex far fields. More generally, no two different smooth caps attached to the same unchanged neck and outside wall can produce a same-data original pair when the changed cap and a shared exposed open wall patch belong to the same connected physical boundary component, and all other components are unchanged.

### Proof

Assume equality of the full original data. The unchanged outside wall supplies a common relatively open boundary patch whose common exterior side is connected to infinity; hence it is incident to E. The cap, fixed neck and this outer patch all belong to one connected physical boundary component of each obstacle. Apply C033's exact exposed-component assertion: the component containing the shared patch must coincide in its entirety, with orientation. Therefore its cap also coincides. Since other components are unchanged, the obstacles coincide, contradicting the selected distinct cap geometry. The bump family has connected boundary and distinct graphs for a<b, so the contradiction applies to every pair of finite amplitudes in the allowed interval. QED.

This is a direct use of an already available theorem. The new activity here is the concrete physical repair test and the correction of C2's mistaken open-arrow classification; the exclusion itself is **not new**.

### Consequence for the full off-diagonal interface equation

In the fixed-mouth class of the first packet, write the actual cap map as T and keep

\[
\Lambda_L=A_L-B_L(A_L+T)^{-1}B_L,
\]

where no commutation of T with the transverse operator is assumed. Also retain the exact exterior forcing

\[
(N_E+\Lambda_1)f=-q_0,\qquad
(\Lambda_1-\Lambda_2)f=0.
\]

The gluing proof in RESULT.md shows that a solution of these equations arising from two such admissible cap geometries would give an actual same-data pair. Section 4 excludes that pair. Thus **there is no physically realizable solution of this simultaneous system for distinct caps in the fixed-component class**, regardless of every off-diagonal cap interaction and every evanescent channel. This is an exact failure of the proposed full cap-repair mechanism, not a finite-dimensional rank count or below-cutoff argument. It does not assert that the abstract operator difference has trivial kernel for arbitrary, nonphysical f.

## 5. Researched boundary of this scheme and the remaining arrow

The first packet's smooth-cap construction is therefore closed off before any presumed inverse theorem. Keeping the finite mouth operator, outer forcing, and a common open neck/outside patch while modifying the attached cap cannot reach a distinct exact endpoint. Changing the shape of the cap more elaborately, using two propagating channels, or adding all high-mode entries cannot remove this geometric obstruction.

A genuinely unclosed extension must move the **entire affected connected boundary component**, including any formerly shared outside wall, or create/replace a separate complete component at positive distance. The former changes the exterior operator and its plane-wave forcing as well as the cap; the fixed-E equation is no longer the physical equation. The latter is the complete new zero-wall problem, not an attached cap repair. Neither extension is constructed or excluded by this packet.

The exact first open arrow now is: realize a distinct original-plane exact pair after a controlled change of an entire boundary component, with no unchanged exposed patch on that component, preserving a finite positive aperture when a cavity is used and retaining the full exterior forcing and complete field. C2 has no proved mechanism or certified near root for this arrow. The missing proof is not a proof of its falsity.

The prior modal calculation remains correct in its limited auxiliary geometry. It is not promoted as terminal progress, and it cannot justify continuing a cap-only route already excluded by C033. The recommended decision for this precise channel scheme is to retire cap-only/fixed-body repair; no further finite-channel matching experiment on that class addresses an open original problem.
