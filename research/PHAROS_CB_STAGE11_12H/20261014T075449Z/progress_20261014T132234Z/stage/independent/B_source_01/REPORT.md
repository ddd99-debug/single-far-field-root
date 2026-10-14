# Complete B06 source/adjoint check — advice only

**Verdict: conditional pass at the intended regular-C endpoint scope, with one statement-level hypothesis clarification required.** I found no further error in the complete finite recurrence, adjoint calculation, original-source moments, radiation bounds/profiles, successor dependence, or exact compensation. The literal statement does not quite match the regular-interval hypothesis of its accepted endpoint input; see G1 below and [GAPS.md](GAPS.md).

The reviewed object is authors/B/round06/WHOLE.md, v02, **57067 bytes**, SHA-256 **0d21fb101d4e330eef644a8afad9943ba172ade3e3d2b0b1057f3deb206d6fea**. Its entire statement and proof, including Appendix A, were read and checked. It is exactly the concatenation of the current STATEMENT.md and PROOF.md. SOURCE_READINGS, FAILED_TESTS and SOURCE_COMPARISON were also read in full.

This is a nonauthor advisory review. No submission, acceptance, new fact, novelty certificate, permission for an author call, or follow-on assignment is supplied.

## 1. Independent reconstruction and provenance

The [reconstruction](RECONSTRUCTION_FROZEN.md) was written before opening B06 PROOF/WHOLE or its source-comparison documents. It was frozen at **2026-10-14T13:05:32.198791839Z**, SHA-256 **606a490c5d43243964eb1d4e5d6efb04b378ff4bd9b40376430d77aaae1a674f**, as recorded in [FREEZE_RECEIPT.txt](FREEZE_RECEIPT.txt).

Before that freeze I read B06's statement, the required current instructions and fixed task/targets, and the carrying proof portions of its six accepted inputs listed in the frozen record. Further statement and scope checks were made after freeze. The protocol documents expose historical mathematical summaries, and acceptance bindings expose summaries of accepted-input reviews. This is therefore a statement-first nonauthor reconstruction with disclosed exposure, not a strict-blind or OS-isolation claim. The [reading ledger](READING_EXPOSURE_LEDGER.md) records the order and qualifications.

Native fact_search and fact_get each failed once. The task-authorized baseline/native/current-acceptance-binding plus actual-graph fallback was used without retries or changes to the backend. Graph and decoded native payload hashes matched the recorded accepted inputs. Their exact scopes and original standard references are in [SOURCE_AUDIT.md](SOURCE_AUDIT.md).

## 2. G1: one literal hypothesis mismatch

B06 defines n and assumes independence of Re A and Im A on I=(-eta,0), while requiring only C(0)≠0. It then invokes d7d67e80115d22f9 for n≥6 and w0≠0.

That accepted statement first shrinks I so C is nowhere zero there, and only then defines n and assumes independence. Its proof uses uniqueness of the real second-order equation on that same regular interval. Independence on a longer named arc containing an interior zero of C does not automatically survive restriction to the terminal regular subarc. Nor does whole-field finite boundary order justify continuation of a selected leading section across such a degeneracy.

The intended local statement is repaired by explicitly choosing eta so C is nonzero on [-eta,0], **before defining n and imposing independence on I**. No other assumption needs to be strengthened for the calculations checked here. If the author intended that standard local convention already, G1 is a necessary clarification of the printed scope. If the longer-arc wording is intentional, an additional propagation proof is missing. I have not supplied a physical counterexample or declared that stronger assertion false.

The frozen reconstruction provisionally treated independence on the regular endpoint interval. The post-freeze exact wording comparison revealed G1; the frozen file has not been revised. All positivity and nonzero-scale conclusions below are assessed with the intended regular-interval entrance made explicit. The absent general endpoint exclusion is a separate, explicitly open goal, not G1.

## 3. Original own fluids and complete finite system

The physical quantifiers are preserved: k>0 and d are fixed first; the incident plane has coefficient one; both complete original walls and both entire own exteriors remain; all resonances and hidden fluids are retained. The two real phases are components of the same physical field, not additional measured incidences. Herglotz functions are mathematical tests only.

Equal far fields identify the fields on E. The local common positive quadrant is connected and exposed, so it lies in E. Matching derivatives and smooth own-fluid limits give common edge jets, with both wall substitutions. No PDE is extended into the missing material quadrant. Lower sections vanish on the negative arc, hence are flat with every longitudinal derivative at 0, but are not discarded on the positive side. At the clarified regular-C scope, accepted d7d67 supplies n≥6 and w0≠0 even with infinitely many accumulating nonzero-twist components.

I checked the complete gauged operator and each homogeneous Qa in (2.1)–(2.2). The finite harmonic-free inverse, the binomial wall-shift sum, and the odd/even ray prescription in (2.3)–(2.5) determine all lower differential loads. The free even harmonic is retained at every degree; the inverse divides only by nonzero integer constants. Projection of the radial particular sections removes apparent third/fourth A derivatives by exact angular orthogonality, not by omitting them.

The most consequential normalization is correct. With j=n+2, the first-wall and averaged cosine representatives differ by

    eta = -n T_n A/[2(n+1)].

The defect contributes the entire operator

    D_j eta = -(j+2)/(2(j+1))
      {eta''+[k²+(x²+y²)/4-j²tau²+j(j²-1)(a²+e²)]eta}.

Its first-normal derivatives on both tangent rays vanish, so there is no missing odd response. The quadratic wall shifts supply exactly the displayed a²+e² term. Therefore the row operation

    Rcal_(n+4) + D_j Rcal_(n+2)/(2j)

gives Rn A+Kj Tj Z+Gn with Gn=Gn_raw+D_j Fn/(2j). This matches the independently frozen derivation. In particular Fn'', all lower-coordinate derivatives, and all differentiated geometric multipliers remain. The full endpoint jet of Rn is κn Ln because tau and delta are flat, and c2(0)=κn C(0) is nonzero.

## 4. Complete adjoints, endpoint terms and forced moments

The finite telescoping concomitant (3.1) is correct entry by entry. The A,Z boundary terms are exactly

    Kn tau alpha A + Kj tau beta Z
        +c2 beta A' + [c1 beta-(c2 beta)']A.

Every lower concomitant vanishes at 0 by actual lower-state flatness. The last-column adjoint equation is Kj Tj*beta=0. Hence tau(beta0 beta1'−beta1 beta0')=0; continuity along nonzero-twist points approaching 0 gives zero endpoint Wronskian. The endpoint row determinant is c2(0)² times that Wronskian. This argument is valid for accumulating components and does not assume an adjacent interval or a singular inverse bound.

The converse forced reconstruction is also complete. The two regular Rn* solutions in (4.5) have the stated initial data and recover A(0),A'(0), while (4.6) retains the Z endpoint/integral and every lower-load integral. Their nonzero endpoint determinant does not contradict the homogeneous-annihilator result because they do not both annihilate Z.

For the actual Q tests, (4.2)–(4.3) define exact finite moment kernels and a separate actual higher-source tail. The terminal-value solution (4.4a) is a regular companion-system integral with zero right terminal data. Its sign and coefficients are correct. The resulting identity (4.4b) keeps the left zero-arc concomitant, direct Z response, all lower terms, and the actual tail. Each fixed derivative of this **regular** adjoint has a finite polynomial R^-1 bound; multiplying by flat lower coefficients or tau/delta gives flat integrals. No such bound is transferred to a divided-tau inverse.

The tails have the stated estimates O(R^(2n+4)) and O(R^(2n+5)). They are not flat and are not relabeled lower-state errors. The direct Z bounds O(R^(2n+2)), O(R^(2n+3)) leave the leading Q0,Q1 terms at the left boundary. Equations (4.7)–(4.8), including Fn', follow by exact undivided algebra; the latter is dependent, not an extra restriction.

## 5. Curved current, physical derivative and interfaces

The gauged coefficient matrix is A_metric=diag(0,1,1)+h^-2 d dᵀ with d=(1,tau Y,−tau X) and div d=0. Thus the full current and the commutator

    [Lcal,∂t] = -div(A_metric,t grad)-V_metric,t

are correct. I checked both the curvature derivative and tau' parts of A_metric,t. The current derivative (5.3) retains the metric term; the current of two differentiated phases has the nonzero right side in (5.4). Their wall traces are −f1,t W_Y and f2,t W_X. The paired wall fluxes cancel together, not separately. No homogeneous Dirichlet condition is assigned to differentiated fields.

At zero twist, the first cap flux is π wA R^(2n+2)/[8(n+1)], while the radial flux is −π wA' R^(2n+2)/[8(n+1)]. The radial current retains both the forced P and free Z terms before angular integration. The Z cross harmonic integrates to zero at that order. The leading cap is nonzero when w0≠0; it is not replaced by a tau-weighted scalar.

For X=B·grad, the physical commutator is (ΔB)·grad+2(∂a Bᵇ)∂ab. Zero extension gives precisely the Hessian interface qν⊗ν. The two surface terms in (6.1)–(6.2), including the annular term

    2 Σ epsilon_i (∂nu_i chi_R)(B·nu_i) q_i delta_Gamma_i,

have the correct sign. The distributional adjoint of X includes div B. Substitution gives exactly −k²Q1+E0=H0 and Q0+E1=H1. All hidden-fluid bulk values and all interface terms remain; there is no undefined product of interface distributions or missing crossing-line source. These are consequences of Lw=S and its cutoff derivative.

## 6. Both complete source-moment determinants

The conormal formulas, area factors and degree-two Cartesian wall maps in §1 are correct. Their cutoff corrections are essential and have the printed sign. For Q1 every A(0) contribution at the two relevant orders is odd in t, including the second wall, area and cutoff corrections. The sole even leading term is n A'(0)t²r^(2n−2). For P1 the analogous term is n A'(0)t²r^n. All higher source terms remain in the exact moments and are bounded by finite Taylor remainders.

Consequently the two determinant formulas are correct:

    Im(conj(Q0)Q1)
      = n² I_n J_n w0 R^(4n+2) + O(R^(4n+3)),

    Im(conj(P0)P1)
      = n² I-hat_n J-hat_n w0 R^(2n+6) + O(R^(2n+7)).

The four cutoff integrals are positive. The Herglotz normalizations give psi0=xi1+O(|x-o|³), psi1=z xi1+O(|x-o|⁴), squared density norms 3/(4πk²), 15/(4πk⁴), and zero mutual inner product. No 4π belongs in the bare source moments. The comparison D_P/D_Q in (9.2) has the correct exponent 4−2n and causes no inconsistency.

## 7. Full radiation Gram and both upper and lower scales

Fubini and the exact sphere kernel give all four signed wall-pair terms in (S7), including both cross terms. Real source densities imply antipodal conjugation of F and a real symmetric Gram. Orthogonal projection onto the two fixed g densities gives

    det G_R ≥ (16π²k⁶/45) Im(conj(P0)P1)².

The lower bound is therefore for the entire localized source, not selected self-wall energies.

The upper estimates are independently paid. The leading density r^(n−1) is odd and its monopole vanishes, giving O(R^(n+2)) for every unit real phase. In the phase with A(0)=0, the degree-n source is proportional to t r^(n−1). Its mass vanishes, and every possible next R^(n+3) contribution is odd under simultaneous (t,r) inversion. This includes the n+2 free harmonic, the forced radial section, the first cutoff/area corrections and the first plane-wave correction. Hence the whole phase radiation is O(R^(n+4)), without setting Z to zero.

The determinant lower bound, the largest-column lower bound, and these two upper bounds give exactly

    s_max comparable to R^(n+2),
    s_min comparable to R^(n+4),
    det G_R comparable to R^(4n+12).

Constants concern the fixed actual pair and fixed k,chi, not a uniform class of obstacles.

## 8. Complete limiting profiles, all successor terms and exact determinant

The first monopole uses the radial integration-by-parts identity (A1). The cutoff corrections cancel the −x/2 and −sigma y/2 area/gauge contributions. The remaining coefficient is c_geo=(n+1)(sigma a−e). Thus the full first limiting profile is

    n a_* I-hat_n [c_geo-ik v·omega],
    v=e1+sigma e2.

For the imaginary phase, (A2) is a complete finite coefficient prescription for m_*,p_* from the original q_i, exact wall maps, exact areas and exact cutoff. Replacing q_i there by q_i^[n+3] changes no coefficient at the required order. It does not prescribe a density or discard an unknown source response.

The full leading second spatial moment is n b_* J-hat_n(T⊗v+v⊗T). All other contributions to that tensor and the exponential's cubic remainder have higher order. Hence the full second profile is

    m_*-ik p_*·omega-k² n b_* J-hat_n(T·omega)(v·omega).

The last term is trace-free and has nonzero degree-two spherical harmonic content. It is orthogonal to the entire constant and linear response. The relevant sphere norm is 8π/15. Computing both norms and their inner product gives exactly S12 and the stronger lower bound S13, including the universal constant 64π²k⁶/45 when the geometric square is dropped.

The entire successor contribution is

    (n+2) I-hat_(n+2) z_*
      [(n+3)(-sigma a-e)-ik(e1-sigma e2)·omega].

This includes its whole odd response and the same cutoff/area cancellation. Z'(0) has the only possible mass integrand t r^(n+1), whose integral is zero. Higher Z derivatives cannot enter this order. The residual m_A,p_A keep all required A derivatives, which the regular zero-arc equation determines from the imaginary phase's data (0,b_*).

Writing u=e1−sigma e2, we have v·u=0 and |u|²=|v|²=2. The exact coefficient of r_*² in the determinant bracket is

    (2k²/3)(c_geo²+c_successor²)+4k⁴/9 > 0,

where r_*=(n+2)I-hat_(n+2)z_*. This verifies strict convexity in the actual successor scalar. It does not permit optimizing a physical source, and no successor value can cancel the forced quadratic harmonic.

## 9. Entire complementary source and annular cancellation

The signed original source S=Lw has zero radiation because w is compactly supported. This holds separately for the two real densities; it is not an identification of the far field of Re S with the pointwise real part of the far field of S. Therefore (1−chi_R)S radiates exactly −F_R in both channels.

Also

    Phi_k*(S_R+f_R) = -chi_R w,

since L Phi_k=−delta. The full annular load radiates exactly −F_R as well. Both conclusions retain all actual hidden-fluid values and all complete original sources. The full four-column Gram is exactly [[G_R,−G_R],[−G_R,G_R]], rank two for small R. Its nonzero eigenvalues are twice those of G_R; its two-dimensional kernel consists of matching local/complementary coefficient vectors. The complementary source is never treated as a negligible remainder.

## 10. Claim coverage and progress judgment

| Requested part | Outcome |
|---|---|
| Original own-fluid/two-phase entrance and lower flatness | Checked; G1 qualifies the inference of nonzero endpoint Wronskian |
| Full finite polynomial and both-wall recurrence | Checked for arbitrary even n, by the complete finite prescription |
| Cosine-defect correction and all lower derivatives | Checked, including D_j Fn and Fn'' |
| Smooth-adjoint rank loss with accumulating components | Checked, no neighboring-interval assumption |
| Regular forced adjoints, endpoint boundary, exact source tail | Checked, including the two actual moment kernels |
| Curved-current, longitudinal and interface commutators | Checked in full, with wall and annular terms |
| Both exact source determinant coefficients | Checked, including cutoff and area corrections |
| Four-wall sinc Gram and both upper/lower singular scales | Checked, with complete successor in the upper estimate |
| Both full limiting radiation profiles and forced quadrupole | Checked, including m_*,p_* coefficient extraction |
| All n+2 successor terms, exact determinant, strict convexity | Checked, including Z' parity and all lower-degree response |
| Entire complementary-original-source and annular cancellation | Checked exactly |
| Independent endpoint-excluding upper bound | Explicitly not claimed or proved; not counted as a scoped-theorem error |

No requested B06 calculation is left unmarked or replaced by sampling. No mathematical computation was needed or run. No native submission or child actor was launched.

**Progress grade: modest but real mathematical progress toward the general endpoint problem.** The source profiles, exact determinant, successor sensitivity and complete dependence of the specified regular adjoint/current tests add concrete understanding beyond the accepted endpoint lower-rank restriction. They identify two precise radiation channels which the rest of the original source must cancel. They do not exclude a new class of original pairs: the lower-state-to-source incompatibility remains unpaid, and exact compensation remains fully possible within these identities. It would overstate this result to call it an endpoint exclusion or substantial progress on the missing global source obstruction.

After G1 is clarified, the source theorem is a coherent complete candidate for whatever separately authorized review the main process may choose. This report itself grants no such authorization. General N, X, CB and SC remain open.
