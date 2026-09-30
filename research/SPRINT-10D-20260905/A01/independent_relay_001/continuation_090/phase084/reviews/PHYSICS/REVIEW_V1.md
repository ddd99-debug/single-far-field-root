# C090 PHYSICS independent nonauthor review of frozen V1

Terminal review-lane verdict: CHECKPOINT.
Scoped mathematical assessment: supported with two explicitly identified editorial clarifications before final submission. No new critical physical or analytic gap found. This is not a fresh verification-service return and not a resolution of the original problem.

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES.
Role: independent NONAUTHOR PHYSICS reviewer; requested gpt-6-astra/ultra; effective backend UNKNOWN.
No descendants, model sessions, verifier call, new scattering solve or numerical optimizer. Wrote only this review directory and native append-only memory. Author A1/A2 packets and their conclusions were not used.

## 1. Exact reviewed objects and exposure

Read both complete files, then independently computed SHA-256:

- DRAFT_STATEMENT_V1.md, 2953 bytes: a2f534c0735f87464bf91ee7c7ee5d2f81ea4c7b3c848a219bc9c074034711e7.
- DRAFT_PROOF_V1.md, 16617 bytes: 064b98d08113e835916575b8de378b23bb1346b1c261c9fb034132ef61946131.
- REVIEW_PACKET_V1_BINDING.json: 58ebd014e3203719933e3a94666ae1535977f8f6c85a1ab18492d8b1523f7a32.

These hashes match the lead's supplied values. Line numbers below refer only to this exact proof version. The proof was not edited.

Before receiving V1 I read the exact original input, C090 common packet, attachment and boundary, C089 result and accepted selected statement, its actual structured return, full amplitude-norm proof, and the complete relevant outgoing/shape/reciprocity foundations specified in INITIAL_ATTACK.md. The prior verdict is not a premise of this review. Historical numerical arrays were not audited and are not required for the new analytic result. No pristine-blind claim is made.

INITIAL_ATTACK.md already recorded independent prospective obligations. The raw second-zero-trace identity there was an audit invariant, not a proposed repair. V1 supplies its own derivation. This review supplies no missing author lemma. The exact algebra program checks identities already present, and cannot serve as a replacement proof of the PDE assertions.

## 2. Precise supported theorem and hypotheses

For a fixed nonempty bounded smooth one-sided D0 with connected exterior, fixed k>0 and one coefficient-one plane exp(ik x dot d), the proof supports the existence of a sufficiently small C^{6,1/2} ball of REAL C-infinity original-normal graphs such that all resulting complete obstacles are admissible and

 ||D²S(g)[h,h]||L²(S²) <= C ||h||H^{1/2}(Gamma0)²

for every ball basepoint g and every real smooth direction h, with one finite constant independent of g, the direction frequency and uncontrolled higher smooth derivatives. Along any full safe straight segment the remainder is at most C||h||H^{1/2}²/2. The ambient diffeomorphism fixes an enclosing sphere; every physical field retains the same k,d, incident coefficient, all wall components and full outgoing response.

The Hessian is initially defined on finite smooth parameter families and then continuously extends as a bilinear response form. This does not give obstacles for arbitrary H^{1/2} controls. The two-sided corollary is a subtraction of the two own-domain estimates; it supplies no actual real-control solution for the residual direction.

## 3. Independent reconstruction of the physical chain

### Geometry, norms and outgoing inverse

The extension in lines7-11 is a global compactly supported perturbation with ||D(Tg-Id)||<1/2. The global lower Lipschitz estimate, properness and local nonsingularity justify an ambient diffeomorphism, so connected exterior and component topology are preserved even for a multiply connected obstacle. Uniform reach follows from uniformly controlled local normal charts plus positive separation of pairs not covered by one common small chart; no disjointness of the two compared obstacles is needed.

The H^{1/2} pullback uses exactly the dimension-two Slobodeckij denominator |x-y|^3. Uniformly bounded Jacobians and chart distances control both the seminorm and L2 term. The Fourier collar lifting has the required H^{1/2}->H1 order. No spectral estimate for a degenerating domain is assumed.

The fixed-sphere DtN retains all modes. Its Hankel Wronskian gives positive imaginary parts for every real k>0, including frequencies at which an interior Dirichlet problem might resonate. The explicit high-mode expansion makes T-T0 compact in the stated trace spaces. The volume compactness and trace contribution give the Fredholm inverse after exterior uniqueness. The forcing Fp=partial_r p-Tp is present; the total field itself is never declared outgoing.

Under the intended notation a_(g=0)=A0, the pullback form perturbation is bounded in L(V,V*) by C||g||C1. A Neumann-series inverse bound on the whole ball then controls all current bases. This is an outgoing PDE inverse and does not imply a shape-control inverse. The weak DtN sign in line56 is correct because the fluid's inner normal is -nu. Collar lifts supported away from the sphere retain the physical surface pairing.

### Uniform test fields and finite regularity

The reciprocal incident functions exp(-ik theta dot x) are used only to represent linear observation functionals. Their outer forcing norms are uniformly bounded over the compact observation sphere; they are not substituted for the physical measured incidence.

The local H4 argument needs three bounded coefficient derivatives after flattening and fixed nested collars. The C^{6,1/2} graph ball supplies more than that: Tg has controlled finite derivatives and the transformed metric coefficients retain uniform ellipticity. Tangential difference quotients provide H2, then H3 and H4; the uniformly positive normal-normal coefficient recovers the missing normal derivatives. The k²Jg u term has the required successive L2, H1 and H2 regularity from previous steps. The use of an inner collar avoids an unproved outer-boundary regularity estimate.

H4 in three dimensions embeds into C^{2,beta}, beta<1/2. Consequently the physical pulled normal derivatives q and K have uniform C1 bounds, including every surface derivative used later. This does not assert bounds on all derivatives of q or on geometry above order6. The finite-slice C2 dependence follows separately from differentiating the uniformly invertible form and then applying those local estimates to difference equations. Constants for establishing differentiability may depend on a chosen smooth direction; the subsequent exact trace estimate removes that dependence from the claimed Hessian bound.

### Complete moving-coordinate second trace

At a current wall the original graph velocity is V=eta e, with e=nu0 composed Xg^-1, eta=h composed Xg^-1. The proof correctly writes V=w nu+tau with w=a eta and tau=b eta. It does not identify w with h at nonzero g. The original-label trajectory X_(g+t h) is affine, so its material acceleration is zero; an Euler transport acceleration need not be zero.

Twice differentiating the actual zero boundary trace gives z=-2V dot grad v-Hess(U)[V,V], with v=-wq. For a general material acceleration W, the additional term is -q W dot nu. Using material-outward curvature convention II(tau,tau)=D_tau nu dot tau gives

 Hess(U)[nu,nu]=-Hq,
 Hess(U)[tau,nu]=tau dot grad_Gamma q,
 Hess(U)[tau,tau]=q II(tau,tau).

The second sign agrees with a sphere (positive outward curvature). Expanding V dot grad v gives the two terms with tau dot grad q of opposite sign. Their cancellation leaves exactly line92 and then line96. The remaining transport term is real-control quadratic and is not discarded.

The kernel representation in lines74-82 has the correct 4pi normalization and bilinear convention: there is no conjugation inside integral bK. Both fields used to discard the infinity Wronskian are outgoing scattered/Euler fields. The physical total plane-plus-scattered field is never subject to an outgoing boundary identity.

### Critical estimate and Taylor

On each complete closed component, 2eta b dot grad eta=b dot grad(eta²). The integration by parts produces -div(Kqa b), and the displayed reference-surface formula correctly retains Jsurf inside the divergence. Thus no base-area derivative is lost. W requires only bounded curvature and first derivatives of K,q,a,b.

The DtN term is paired using H^{-1/2}-H^{1/2} duality. It is not estimated as a pointwise product of rough functions. Multiplication by a C1 coefficient is bounded on H^{1/2}; its difference-quotient remainder kernel is |x-y|^{-1}, integrable on a two-dimensional surface. Together with the L2 product bound for the lower term, this yields a uniform bound at every observation angle, and then the factor sqrt(4pi) for L2(S²). Polarization/rescaling gives the real bilinear extension.

The actual curve is C2 on the whole safe segment, so the Banach-valued Taylor integral in line135 applies. It introduces precisely the factor1/2 and does not reuse a fixed-base formula at other geometries.

## 4. Independent hostile checks and their outcomes

1. At g=0: e=nu, a=1 and b=0. The second source reduces exactly to 2h Lambda(hq)+Hh²q, the complete C089 fixed-base source.

2. A patch at nonzero g: b need not vanish. The proof keeps both 2b dot grad a and the h-gradient term, so it passes the original-chart/current-normal distinction.

3. Pure tangential affine motion on a curved wall: w=0 at the evaluation time but zero material acceleration gives second trace -q II(tau,tau), generally nonzero. The proof's general source reproduces this. Tangential affine motion is therefore not incorrectly treated as an exact reparametrization.

4. Exact fixed-surface reparametrization: its acceleration satisfies W dot nu=-II(tau,tau); the two terms cancel, giving z=0. The explicit nonaffine acceleration sentence is essential and has the correct sign.

5. Constant physical translation cvec: the unchanged incidence gives
   U_t(x)=exp(ik t d dot cvec) U(x-t cvec),
   f_t(theta)=exp(ik t(d-theta) dot cvec) f(theta).
   Put c=ik d dot cvec. Then v=cU-cvec dot grad U and
   z|Gamma=-2c(cvec dot nu)q+Hess(U)[cvec,cvec].
   Substituting v into the raw second trace gives exactly this expression. No incident amplitude is normalized away and no spurious missing translation phase appears.

6. q zeros: neither the kernel pairing, multiplier estimate nor source derivation divides by q. At a zero of q, the nonlocal Lambda(wq) term can still be nonzero; the proof retains it. No nonvanishing-patch hypothesis is used for the upper bound.

7. Multiple wall components: the fixed-domain variational space imposes the complete zero trace and one common full outgoing operator. Moving one component does not block-diagonalize Lambda or remove the unchanged walls' feedback. Separate paired obstacles are solved only on their own true exteriors.

8. C089 high frequency h_n=chi cos(n s1) at fixed physical k: quadratic H^{1/2} size is order n, matching the old nonzero order-n second response. The result supplies no bound for s<1/2 and makes no rough-wall assertion. The safe amplitude for each frequency is allowed to shrink.

9. Uncontrolled derivatives above order6: every constant in the critical estimate uses only the listed inverse norm, finite geometry, q/K C1 bounds and pullback constants. Smooth high derivatives beyond the safety norm are not invoked.

The exact standard-library program exact_transport_check.py independently expands the raw second trace, graph transport, translation trace and reparametrization cancellation using rational formal monomials. The executed raw log records zero symbolic remainders and exit0. This is an identity diagnostic, not a scattering computation or a substitute for the preceding mathematical reconstruction.

## 5. Exact editorial defects, without silently repairing V1

- Proof line47 uses a_0 while line31 already uses a0 for the coercive reference form. Read literally as that earlier form, the claimed smallness at g=0 is false. The author has explicitly identified that a_(g=0) is meant to be the actual Helmholtz form A0 at line33. The proof is mathematically correct with that stated interpretation, but the final submitted bytes should distinguish the two names. This is the earliest defective/ambiguous line in V1, not a missing inverse argument.

- Proof line139 says positive separation of two compact sets after assuming positive Hausdorff distance. The intended conclusion is positive Hausdorff distance, which follows by the triangle inequality and ensures distinctness. It must not be read as positive minimum point-to-point distance or disjointness of the two obstacles; crossing is explicitly allowed. The final text should say positive Hausdorff distance.

No critical mathematical repair or added hypothesis is proposed. These two wording changes must be checked in the final frozen object; this report alone does not bind different bytes.

## 6. Scope, first open implication and disposition

After the explicit notation interpretation above, I found no unproved physical implication within the scoped uniform critical-norm forward theorem. This audit does not give literature priority or numerical usefulness of C, and does not cover a fresh verifier request not yet made.

The first remaining original-problem implication on this route is actual sufficiently controlled real residual-direction correction while retaining the high-regularity safe class. The remainder theorem gives no such existence or cost estimate. An assumed contraction condition remains conditional; there is no established iteration, near-root, equal-data pair, all-class uniqueness or non-diagonal smooth endpoint. The original problem is UNRESOLVED.

Recommendation: apply the two editorial clarifications, freeze the final full statement/proof and obtain final hash-bound independent review before any fresh submission. Do not enlarge this forward theorem into a residual-reachability claim.

## 7. Reproducibility

Read the exact files and verify the hashes in section1. Review the proof's lines in the order listed above; no A1/A2 packet is needed. Run the installed permitted Python interpreter on reviews/PHYSICS/exact_transport_check.py and compare its output with EXACT_TRANSPORT_CHECK_RAW.log. No packages, downloads or environment changes are needed. This program does not claim a floating or exact scattering result. CHECKSUMS.sha256 binds the review artifacts after writing.

