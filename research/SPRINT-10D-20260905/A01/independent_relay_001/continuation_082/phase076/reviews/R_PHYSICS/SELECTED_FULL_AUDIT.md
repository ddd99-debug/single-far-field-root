# C082 selected A–C proof: independent nonauthor physical audit

Terminal verdict: CHECKPOINT.

## Exact carrying objects and finding

Reviewer: R_PHYSICS. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested model gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is independent informal proof audit, not a verifier-service verdict or formalization.

The COMPLETE selected statement S_DRAFT2.md and COMPLETE proof P_DRAFT1.md were read, including both appended carrying proofs. Their SHA256 bindings are:

- S_DRAFT2.md: 987eb8827b91ee6d7f971a42b6f26b69e23ecd2fca7c861c0aa7a54f424145bd.
- P_DRAFT1.md: 7b31816287f930aca1b9d201b8df7e8fae9f2c8d2002694425a9fd7afd419c15.

No remaining gap was identified in selected parts A–C at these exact bindings. The complete physical affine response, all three real Gram constraints, semidefinite obstruction, rough quotient/slab bounds, and frequency/dilation statements are supported with the stated hypotheses.

The normalized-content binding check confirms that Appendix A3 is the entire previously reviewed A3/PROOF.md, SHA256 08d31fba1a55f319bfddd132ae096a030e22c812419aede0b41bc01b712a402a, and Appendix B4 is the entire CARRYING_FOUNDATIONS.md, SHA256 a628f01cab6efeddb9d38bc2a651ab164d36bc1b0f923dc4f3ab0a423a2b04fa. Both were read again in their assembled context. The check normalizes CRLF and trims only whole-object outer whitespace; it does not edit either source. Its source and actual JSON output are saved locally.

The scoped proof is ready for the lead's separate verification gate. This finding does not approve original-goal completion.

## 1. Statement repair, preserved

S_DRAFT1.md, SHA256 b1c4545da8bbc35c666e5f7b265ac3c40f1bdc6b68dfeec88b76cce7caacce46, left the part(B) alternative V=Omega without explicitly binding D to D2. Read literally after quantifying an arbitrary D, U_D might not even be defined on Omega.

The reviewer identified this before giving an acceptance finding. S_DRAFT2 now states D=D2, U_D=U2, and w_D=w2 in that alternative. A line comparison showed this is the only statement change. The intended proof always used those bindings, so no proof modification was needed. The initial statement and lead erratum remain preserved. This is a scope/signature repair, not a new theorem restriction.

Part(B)'s one-obstacle alternative is independent of whether a same-data pair exists. It is conditional on an actual bounded GLOBAL nonzero component of that field. Part(C)'s component claim has the same conditional meaning.

## 2. Actual geometry and fixed incident wave

For sufficiently small real t, A_t=I+tM is invertible with positive determinant. Thus Phi_t(x)=A_t x+t b is a diffeomorphism of all R3 and sends each complete original obstacle to a bounded, open, one-sided smooth obstacle with connected exterior. The common invertible map preserves distinctness, every component, and topology.

The response is solved for the actual moved obstacles with the ORIGINAL fixed k,d and coefficient-one p(x). No old solution is falsely pulled through an anisotropic coordinate map as a Helmholtz solution. The pulled-back boundary integral operator is only a representation of that new physical problem. Its incident trace is exp(ik Phi_t(x).d), with unchanged coefficient.

## 3. Complete affine pullback and parameter dependence

The source area and normal factors in the proof have the correct form:

    J_t=det(A_t)|A_t^{-T}nu|,
    nu_t=A_t^{-T}nu/|A_t^{-T}nu|.

In particular the potentially delicate double-layer cancellation survives EXACTLY. With r=x-y,

    (A_t^{-T}nu).(A_t r)=nu.r,

so the transformed normal numerator remains second order along the original smooth surface. Multiplication by its area factor cancels the normal denominator as expected. Parameter derivatives therefore do not silently create a stronger singularity. Both transformed distance and all geometric factors are retained.

The fixed smooth boundary, uniform invertibility of A_t, and ordinary smooth-surface layer mapping/jump estimates give the claimed operator-norm analytic family on each fixed C^{m,alpha} space. At t=0 the combined-field operator is invertible even at interior Dirichlet eigenvalues. The proof supplies the injectivity argument through an auxiliary interior impedance potential, using eta>0 and the imaginary Green identity on every component, followed by its Fredholm index-zero conclusion. A local Neumann inverse suffices; no global frequency/shape resolvent bound is claimed.

This justifies differentiability of complete far fields, local Eulerian fields, and material fields up to the old walls. These are actual scattering responses; no free complex boundary loading is chosen.

## 4. Radiation, wall traces, and the commutator

At fixed k the incident field is independent of t. The Eulerian derivative w_j is therefore a homogeneous scattered-field derivative. Differentiating the exact representation on a fixed enclosing sphere leaves the fixed outgoing kernel untouched; its complete differentiated densities give an outgoing field with far field equal to the physical shape derivative. There is no finite-mode truncation or omitted incidence term.

The material derivative is

    z_j=w_j+X.grad U_j.

Differentiating the full own-wall identity U_j(t,Phi_t y)=0 gives z_j=0 on every old component. Since the original total trace is zero, its tangential derivatives are zero, so w_j=-(X.nu_j)partial_nu_j U_j. The velocity is real, as required for actual boundary motion.

The material derivative is not asserted outgoing. Direct calculation gives

    (Delta+k^2)z_j=2 sym(M):Hess U_j.

There is no extra zeroth-order term, because w_j is Eulerian at fixed coefficients and X is affine. The trace/skew pieces do not disappear by assumption; the antisymmetric part contracts to zero against a symmetric Hessian. The translation has zero derivatives.

The optional compact cutoff is equal to one on a ball containing both obstacles AND closure(Omega). Thus it does not create missing commutator terms in the comparison domain. Outgoing uniqueness identifies the same wall response w_j.

## 5. Full comparison defect and all original walls

Only the unbounded common exterior E is used for physical continuation. Hidden common-fluid pockets are retained in Omega=G2 minus closure(E); no equality of fields is assumed there.

Equal original full far fields give U1=U2 on E. If the complete shape-derivative far fields also match, ordinary homogeneous outgoing Rellich gives w1=w2 on E. The common X and spatial derivative equality then give z1=z2 on E.

Each z_j has whole own-wall zero trace. Consequently z2 vanishes on every boundary point of Omega: own-wall trace on boundary(D2), and the limit from E of z1's own-wall trace on the exposed pieces of boundary(D1). Points on both walls are included. No old physical source is removed and no solution is evaluated through a solid.

The local zero extension through D2 is used only at first Sobolev order. Its bounded first derivatives follow from up-to-own-wall smoothness and zero value trace. The distance cutoff then gives both u and z2 in H01(Omega). It requires only that the interior boundary-layer measure tend to zero; no linear collar-volume estimate or boundary normal is invoked.

The comparison region, rather than an arbitrary smaller global nonzero component V, is essential in part(A). The proof makes this distinction correctly.

## 6. Three real Gram constraints and semidefinite obstruction

For a,b in {R,I}, the real fields u_a,z_b belong to H01(Omega). Their weak equations and an integration by parts against u_a give

    B(z_b,u_a)=2 integral_Omega grad u_a . S grad u_b.

The left side vanishes by the eigenfunction equation for u_a, tested with z_b. These are all four matrix entries, with symmetry leaving three real constraints. No independence assumption or spectral multiplicity bound is needed to obtain them. Pairing only complex u with itself would have yielded less information; the proof explicitly uses the separate real tests.

If S is nonzero positive semidefinite, an eigenvector e with eigenvalue lambda>0 gives zero L2 directional derivative of the complex u. The H01 zero extension has no first-order boundary distribution and is compactly supported. Almost-everywhere H1 line slicing forces its line restrictions to be constants, hence zero. This contradicts u nonzero. The argument covers rank-one S and arbitrary rough topology; full positive definiteness is unnecessary. The negative-semidefinite case has the same proof after sign reversal.

The skew part and arbitrary translation cannot undo that implication. This is conditional nonvanishing of a derivative, not exclusion of the base coincidence.

Differentiability into L2 gives the claimed pair-dependent linear opening. A nonzero derivative entails the lower bound after shrinking the t interval; no uniform c or global monotonicity is used.

## 7. Part(B) quotient and slab constants

For an actual bounded global component, the complete-boundary zero trace and rough cutoff give u in H01(V). For the comparison alternative, the repaired statement binds u=U2|Omega, for which this was proved. The actual material response z belongs to H1(V) without any claimed zero trace.

Testing the commutator equation by u gives the real identity

    B_V(z,u)=2 E_S,
    E_S=integral_V grad u . S grad conjugate(u).

For any h in H01(V), B_V(h,u)=0 and the Dirichlet energy identity gives ||u||_k=sqrt(2)k m. Therefore

    2|E_S| <= ||z-h||_k sqrt(2)k m.

Taking the infimum proves exactly the displayed coefficient sqrt(2)/(k m). With S>=s I, E_S>=s k^2 m^2 gives sqrt(2)s k m.

For the rank-deficient positive case, zero extension and slicing through the containing slab give the one-dimensional Dirichlet inequality. The precise support fact needed is that the extension vanishes almost everywhere outside the slab; its support may touch the slab's bounding planes. H1 slicing makes the endpoint traces zero nevertheless. Thus

    E_S>=lambda pi^2 m^2/L^2,

and the stated bound sqrt(2)lambda pi^2 m/(k L^2) is correct. This is not a boundary surface integral and assumes no regularity of boundary(V). The k norm is an equivalent H1 norm because k>0, so its distance to the closed H01 subspace is well-defined.

There is no deduction from this boundary-class norm to a uniform full far-field norm. The proof explicitly leaves that propagation estimate unproved.

## 8. Part(C) and appended foundations

Appendix A3 supplies the complete fixed-frequency-family regularity, with fixed obstacles, fixed d, and coefficient-one exp(i kappa x.d). Individual frequency derivatives are forced fields and are not used as homogeneous outgoing waves.

At a matched pair the zeroth-order complete Cauchy difference on a fixed enclosing sphere is zero. Differentiating the exact representation removes every differentiated-kernel term. The derivative difference is therefore homogeneous outgoing with ordinary far field delta_F'. If delta_F' also vanished, both u and its frequency derivative would lie in H01(Omega). Hermitian pairing then gives 2k||u||^2=0. This proves only transversality.

The separate component bound retains the generally nonzero frequency trace. Exact scaling/translation restores the original fixed k,d and coefficient one in the common-dilation statement. Its phase factor and derivative coefficient k are correct.

Appendix B4 gives the required original-wall regularity, first-order zero extension, interior analyticity, outgoing representation/Rellich and legal comparison domain. No premise depends on a historical verifier verdict.

The sphere and radial calculations appended to A3 are auxiliary hostile tests. Their elementary formulas check directly and are not required as numerical evidence for the theorem.

## 9. Dependency, provenance, and acceptance boundary

The mathematical argument carries from the original physical direct problem, complete scattering representation, rough H01 cutoff, and weak Hermitian pairing. The exact source/Cauchy diagnostics in the reviewer's earlier file are compatible with this proof: the new argument does not attempt to turn automatic source nonradiation into a contradiction.

The nested frequency identity and sphere cautions already occur in phase030. Classical comparison/H01 provenance is credited by the author. Those historical claims are not inherited as proof or counted as original full-class uniqueness. The selected contribution is the explicit actual common-affine response restriction on the full rough comparison domain, with its quantitative quotient consequences and the stated arbitrary-pair frequency extension.

No claim of external literature novelty is validated by this audit.

## 10. First open arrow and reproducibility

No unsupported mathematical implication remains inside the exact selected A–C statement as repaired. The first unsupported arrow toward the ORIGINAL target is:

    nonvanishing in the selected common affine/frequency directions
    => absence of the original same-frequency coincidence.

An isolated simple zero satisfies all such transversality conclusions. The theorem does not physically realize or exclude the bounded global component, construct a second legal wall, or settle either original alternative.

Reproduce this audit from the two hashes above and SELECTED_BINDINGS.json. Run check_selected_bindings.ps1 from the generation workspace for the appendix identity checks. The mathematical checks are the explicit affine kernel transformation, exact outgoing differentiation, whole-wall rough cutoff, weak real Gram pairing, directional H01 slicing, and the coefficient computations reproduced above. No reviewer-side verifier, new runtime, nested agent, external workspace, or author-file edit occurred.

