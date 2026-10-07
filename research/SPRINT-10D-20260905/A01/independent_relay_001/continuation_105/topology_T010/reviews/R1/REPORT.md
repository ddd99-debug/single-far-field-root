# R1 first independent mathematical report — C105 / c018_topology/T010

Role: fresh NONAUTHOR R1. RH_MODE: AUDIT_RH. Requested model: gpt-6-astra; requested reasoning effort: ultra; fork_context=false; backend UNKNOWN. No descendants were launched. No model/service test, certificate replay, proof-service request, or peer consultation was performed.

This is the first report. It covers the original packet02 wording issue and the independently bound clarified current object packet03. The clarification arrived before this report was frozen. It was an author-side statement clarification, not a reviewer verdict or a carrying proof supplied by this reviewer. R1 did not modify the theorem or its proof.

## 1. Exact object and byte verification

All paths in this report are relative to the authorized generation workspace. P denotes the current packet03/PROOF.md and D denotes its DEPENDENCIES.md. Line numbers are unchanged by the clarification.

| Object | Bytes | SHA256 |
|---|---:|---|
| packet02/STATEMENT.md | 4941 | aa8874a0c7210f7ef9686ebe0a531e216d5b0cca6cf281f8aa7730ba57fcbff2 |
| packet02/PROOF.md | 88208 | 68142068e95450faac8e9e8af1f6471df7b61d23c2faacb9d8f5f43dc6a145e7 |
| packet03/STATEMENT.md | 5001 | 9b2b47bd619f57b4c7a98af0d3b001a59515404a387d6bdc33e4b1cf488146a3 |
| packet03/PROOF.md | 88268 | eb34176f859c961b27f46eed9d638ec95a6dba94b01ff93b3089b4886ae1692f |
| Both DEPENDENCIES.md files | 133236 | 7cd422d10e68fbd5b8458c8293ed6715d203c8853b5aaf0f45a632c879752218 |
| Both SOURCE_BINDING.json files | 5133 | 457486e84a3193798708f81457b5c7cab8698cf00e28d3eb3239911aa7e556de |
| submission01/PROOF_WITH_DEPENDENCIES.md, original object | 221507 | 11caaff25f5d2596dcc8f4efc568531e658ab1a7119516885b1b9bb6e75c22eb |
| verification01/PROOF_WITH_DEPENDENCIES.md, current object | 221567 | f0fe52b6557902521c4fd0421d6ea13396ea38d63eda5383ad46387e1f1869c8 |

The directory prefix for the table is results/c018_topology/T010/. The original submission statement equals the original packet statement. Both combined proofs were independently compared byte for byte against their respective proof, the specified literal separator, and the unchanged dependency corpus.

The packet02 checksum manifest, all 24 bound source entries, and all 12 internal dependency fences passed the checks recorded in INTEGRITY.json. The repeated source entry is retained as such. Fence comparison normalizes only CRLF/LF and final newline count; actual source hashes and byte lengths are checked separately without normalization. Packet03's six checksum entries also match. INTEGRITY_PACKET03.json establishes that exactly one occurrence in each of statement and proof was replaced, with no other byte change in those files. Dependencies and source binding are identical.

The current combined proof was described by the requester as PREPARED NOT SENT. R1 independently checked its bytes, not the state of an external service. R1 itself made no service call.

## 2. The original wording issue and its resolution

The original conclusion 1 at STATEMENT.md line 17, and its copy at P line 1420, said “fixed pulled-back H1 exterior space.” P lines 859–870 actually construct a fixed truncated exterior with the exact outer spherical outgoing DtN, followed by separate complete outgoing reconstruction.

I independently recorded this distinction before the clarification. A nonzero radiating three-dimensional field with a nonzero far-field coefficient is not in ordinary unweighted H1 on the whole unbounded exterior: its leading 1/r term already gives a divergent L2 radial integral. A global unweighted H1 reading therefore would be false; merely repeating an old acceptance would not fix it.

Packet03 now says “fixed pulled-back H1 space on a TRUNCATED exterior, with the exact outer outgoing DtN condition.” This agrees with the actual variational construction and its global outgoing reconstruction. No new estimate or geometric hypothesis is needed for that clarified claim. The original observation remains part of this report; it is not retroactively erased. The terminal conclusion below is for the clarified current object, not an unqualified approval of a global-H1 interpretation of packet02.

## 3. Reconstructed theorem and hypotheses

The claim is local G1 for the same selected C095 iteration. The exact fixed radii are determined by

    T=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2pi, Qbar=a/b.

The source cylinder is u in [2/25,9/100], chi modulo 2pi, with v=1/10, zeta=u+iv. The fixed entire fields q0 and Q1,Q2 are those displayed in the statement; p=exp(ix3). The iteration starts at (Phi,Q,c)=(bw,Qbar,0) for incident (1-t)q0+tp and adds c_sec,1 Q1+c_sec,2 Q2, without a factor 1-t on those controls.

The geometry remains in the specified small twelve-derivative annular neighborhood. H_n decreases to a positive H_infinity exceeding all required log(1/|Q|) by a positive margin. The incident compact and its derivative margin are fixed first. The source parameter strip and complex Q disk are sufficiently small, fixed neighborhoods; their size need not be numerical.

The conclusions are analyticity of this same selected section, an actual ramified analytic zero-control arc, recovery of strict nested ball-like materials and their common auxiliary-incident scattered field, bounded C1 wall motion in increasing t, integrable source/field rates, and an attained positive state with a protected finite further step and centered temporal differentness. There is no original-plane endpoint or continuation beyond the old local section in the theorem.

The substantive dependencies are the exact seed and complete infinite inverse, the corrected r=0,4 conormal/propagation arguments, the original real selected iteration and winding argument, the actual-source continuation argument, the supplied finite directed certificate data, and BM1988 Theorem 0.2 at its finite-dimensional scope. Their proof mechanisms, rather than any status labels, are reconstructed below.

## 4. Seed, all degrees, certificates, and complex seed inverse

D lines 153–218 establish the exact degree-0 and degree-3 seed zeros from the radial recurrence and Wronskian. In particular E0 and E3 are real, the seed normal factors are gamma(1+zeta P3) and alpha+beta zeta P3, and the two source-control denominators do not vanish. For the latter, the explicit positive formulas for phi1(b), phi2(b) suffice; no resonance extrapolation is needed.

The scalar wall equation uses the complete matrix

    A=alpha ei+v(alpha er M-beta M er)
      +u(alpha ei M+beta M ei)+(u^2+v^2)beta M ei M.

The double multiplication retains every intermediate degree. The two loads are the fixed real/imaginary sequences of f and -if. Moving u is never conjugated in their complexification. Row zero is exactly redundant at the round seed by E0,E3 and the zero mismatch coefficients, not omitted from the later nonlinear problem.

I inspected the complete-tail derivation and the directed source/data. The finite head includes all columns through 40 for its 32 rows. The full tail has columns n-3 through n+9, with superfactorially small backward couplings. The contraction bound is on the entire operator, not only the finite block. The endpoint candidate vectors are supported through degree 200, residuals include rows through 203, and the proved monotone forcing tail supplies the rest. Low-row errors use complete row sums. The recorded endpoint determinant intervals have opposite nonzero signs.

The code uses outward interval operations for the evidence-producing residuals; finite decimal inverse/solution candidates are exact rational candidates even though their construction uses ordinary decimal arithmetic. The Machin enclosure, square-root enlargement, trigonometric/Bessel remainders, exact P3 coefficients, resonant substitutions, and residual-to-solution-error step agree with the specified analytic objects. I did not execute these programs, regenerate their numbers, or infer any nonlinear root from them. Their recorded enclosures remain explicit reused computational inputs.

The Hilbert completion is valid independently of an unjustified infinity-to-two norm implication. After exponential/polynomial conjugation, a sufficiently late weighted tail has row sum below .1 and column sum below 1.2. Its Schur norm is below sqrt(.12). Fixing the finite head of the bounded full solution gives a weighted tail solution, and unweighted tail uniqueness identifies them. This yields the full weighted inverse, uniformly for widths in the compact positive interval, and then both unchanged low rows give the augmented inverse.

P lines 175–222 give an additional legitimate complex seed argument. Freezing the tail row denominator at u=17/200 makes T(u) a bounded quadratic operator polynomial. The denominator rescaling is tiny and commutes with the head-supported preconditioner. Interpolation at the three real points bounds the Taylor polynomial by .289(1+5(.2)+2(.2)^2)=3757/6250<1 on the stated disk union. The same full tail estimates apply with |u|<.1. This extends the complete weighted inverse; it neither finds a simple determinant root nor replaces the infinite pencil by a finite one.

## 5. The delta-free conormal and multiplier chain

This is the principal issue examined by R1. The early margin-based multiplier argument at D lines 1069–1085, by itself, would not justify a constant independent of a disappearing angular margin. The proof must use the later corrected endpoint argument, which is actually present.

D lines 1224–1327 prove, for r=0,4,

    Lambda_X-Lambda_b : A_H^(r+1/4) -> A_H^(r-3/4),
    norm <= C_r epsilon.

The pulled-back variational coefficients are det(DPsi)DPsi^-1DPsi^-T and det(DPsi), with a fixed exact outgoing spherical DtN. Inversion is about the actual spherical variational inverse. Differentiating this inverse gives finite products of bounded inverses and coefficient derivatives. Differences contain a small geometric factor. This works for complex coefficients by bounded perturbation; real coercivity of the perturbed form is not invoked.

For covariance g_z=A(z)f_z, the entire Leibniz sum contains all differentiated inputs. Rotation moments convert the input H^(1/2) factor into exponent r+1/4 and the output H^(-1/2) factor into r-3/4. At r=4 this is 17/4 to 13/4. No bound from undifferentiated A_H^(1/4) to A_H^(13/4) is asserted or used.

Twelve controlled logarithmic map derivatives supply the finite derivatives required at r=0,4. Near the meridian poles, the root centers have a fixed positive distance from the annulus boundary; removable divided differences and the potential are handled in fixed pole disks. Away from these disks direct differentiation is bounded. The endpoint passage uses uniform finite-derivative constants and Fatou, not an unproved spare analytic width. The scalar multiplier analogue has the same mechanism.

Thus the full corrected proof supports the needed endpoint, delta-free estimates. The common-scaling countertest in the erratum rejects the stronger undifferentiated-input signature, but does not reject the signature actually used here. No unrestricted-r conclusion follows from this argument.

## 6. Complex Q, full propagation, and both endpoint normals

Put D(Q)=Re log(1/Q), s(x)=(1-x)log Q, and angular width w(x)=sigma+xD(Q), where sigma=H-D(Q). The smallest modulus of a meridian argument is |Q| exp(-sigma)=exp(-H); its largest is at most exp(H). A complex phase of Q rotates the arguments without changing these inequalities. The pole-disk margins also persist. These are norm estimates, not a claim that Re log Q is holomorphic.

The complexified real problem has paired plus/minus source coefficients, with the same complex Phi,Q,c in both slots. Fixed coefficients are reflected, not moving variables. The minus solver is incoming. On the real slice the pair is conjugate and only the plus scattered field is the physical outgoing solution.

The exact Green kernels retain the inner Dirichlet zero, the true outer outgoing/incoming condition, and the reflected product. Low Hankel denominators remain nonzero on a fixed small Q disk; the full high-degree complex radial asymptotics control the rest. Conjugation by Q^(-xN) cancels the forward exponential, while the reverse exponential has modulus at most one. The integration segment has bounded length. There is no shell Dirichlet-spectrum inverse.

At orders p=1/4 and p+4, the same endpoint multiplier/conormal estimates bound the perturbation on the increasing-width Green space by O(epsilon), uniformly. One radial kernel derivative loses one polynomial order. The outer lift therefore sends its order p+3 load to an order p+3 normal trace. Finite-harmonic density and uniform bounds give the two one-sided endpoint limits, including x=0 and x=1.

The exact normal conversion in P lines 729–745 retains Q at the inner wall, the gauge derivative, and both square-root factors. Adding the incident normal derivative gives the total phase-normal factors. Comparison first with a sphere at the same complex Q, then with Qbar, proves U4 with order p+3 inner/outer norms. Only degrees 0 and 3 occur in the latter spherical comparison.

These estimates give the full-ellipse nonvanishing of b_R near alpha. The construction never divides by an individual possibly zero complex normal. Its two source-response columns are the actual deformed responses G_j; only at the seed are they P_j.

## 7. Full normalized augmented operator, not just its diagonal

The key exact identification is Q^N:A_sigma^p -> A_H^p. Indeed |Q|=exp(-(H-sigma)), so this is an isometry of the weighted coefficient norms, including the harmless diagonal phases. Hence, for the entire output multiplier B,

    ||Q^-N B Q^N|| on A_sigma^p = ||B|| on A_H^p.

Applied to U8, this transports the whole deformed output multiplier remainder. It controls all tail-to-head and head-to-tail entries. Only the seed polynomial part has finite bandwidth; comparing its conjugations at Q and Qbar involves finitely many powers Q^(j-l), |j-l|<=3. This does not truncate the deformed multiplier.

The normalized spherical transfer has uniformly bounded Q derivative because

    partial_Q log[Q^-l H_l(b)/H_l(bQ)] = 1/Q+O(1/l).

Together with the full transfer perturbation, the actual inner normal multiplier, and the output projection multiplier, telescoping gives the h-block estimate. In the original Legendre coefficients the high identification is exactly

    f_(n+3)/D_n(Q,u)=Q^2 d_n(u)^-1 (Q^-N f)_(n+3),

with d_n=D_n(u)/Qbar^(n+1). The two low rows are f1 and f2, recovered by the finite factors Q and Q^2. P lines 770–775 also disclose the bounded extra diagonal when changing to normalized harmonics.

The seed controls have no high coefficients, while the entire normalized remainders G_j-P_j are O(epsilon). Both low control columns are retained. The resulting U1 is a full operator-norm bound, with no delta factor, on A_sigma^p times C^2. The uniform complex seed inverse then gives U11 by a genuine Neumann argument. The shape-only high restriction is a perturbation of its own seed inverse as well; it is not inferred just from invertibility of the augmented map.

I find no missing inverse upgrade in this chain.

## 8. Holomorphy, weighted constant, and the common external domain

A moving norm by itself does not prove analyticity. P lines 788–824 instead fix sigma_c in a small neighborhood of an arbitrary complex state, with reserved angular slack. U11 applies throughout that neighborhood on fixed spaces. Finite matrix entries are holomorphic and the full operator is locally uniformly bounded. Scalar Cauchy formulas on finite vectors, density, and a norm-bounded Cauchy remainder give norm holomorphy. Local inversion is therefore holomorphic. Uniqueness at the smaller common width identifies overlapping constructions and retains the same Laurent gauge.

The Laurent denominators 1-Q^(2n) stay uniformly nonzero. The inner/outer Fourier weights match at the same Q. The delta^-15 geometric estimate has exactly the allocated twelve Cauchy derivatives. The outer tangential transport term is retained, and the inner tangential term vanishes because the entire inner value is zero.

For complex states the remaining scalar is removed by a paired bilinear Green identity on the same complexified shell. It uses the symmetric transpose coefficients and the actual analytic area/normal factors. Both inner values vanish. The coefficient of the common constant at the seed is

    -8 pi i b^2 v alpha,

which is nonzero; its modulus remains bounded below in a fixed complex neighborhood. Thus the full paired residual, not just its nonconstant projection, obeys the quadratic estimate. Positivity of a real flux is not assumed at complex parameters.

Initially both residuals are exactly O(t), uniformly in the fixed complex u neighborhood and phase strip. The single choice of |t|<tau makes the geometric and control increments summable and keeps all states within the same strict operator/source/modulus neighborhoods. The double-exponential majorant also enforces e_n<=c delta_n^16 at every step.

Every finite iterate is consequently holomorphic on one common external domain. Uniform convergence in E_Hinfinity times C^3 permits Banach Cauchy integrals on compact parameter polydisks. This proves actual limit analyticity and derivatives, rather than assuming that analytic finite iterates have an analytic limit. On real inputs, complete correction and gauge uniqueness identify the limit with the original selected section.

## 9. Actual normalized core and the primary arc theorem

Since c_sec(0,lambda)=0, division by t is removable analytically, with d(0,lambda)=C_seed(u)(cos chi,sin chi). The old first-step computation and summable later corrections give precisely this sign and these two controls. The original winding argument supplies exact positive-t zeros, not approximate determinant roots. Compactness supplies a limiting lambda*, and the nonzero endpoint determinants force u* into the interior.

The primary source checked locally is Bierstone–Milman, Semianalytic and subanalytic sets, Publications mathematiques de l'IHES 67 (1988), 5–42; paper_id DOI 10.1007/BF02699126; theorem_id 0.2; arXiv id not applicable. The LOCAL_ONLY PDF/text bindings are respectively 86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38 and d0b3da02cf4fd502718cc696ef7b8e9af127a59716157a72b01671e6ad3de088.

Theorem 0.2 says: for a subanalytic subset X of a pure m-dimensional real analytic manifold M and a compact K in M, finitely many real analytic maps from R^m to M have compact lift sets whose images cover a neighborhood of K, and the preimage of X under each map is a union of quadrants. The relevant definitions allow finite Boolean combinations of analytic inequalities/equalities, locally relatively compact semianalytic projections, and coordinate quadrants with zero as well as positive/negative coordinates.

I read the original statement, definitions 2.1, 3.1, 5.4, and full proof on printed pages 32–33, together with its distance-function, uniformization, and normal-crossings context. The proof uses closed subanalytic differences, analytic lifts of distance functions, and proper normal-crossings modifications. It is rectilinearization, not a mislabeled infinite-dimensional curve-selection theorem.

Here Z={d1=d2=0,t>0} is semianalytic in an open three-dimensional real chart. Compact lifts of a sequence approaching (0,lambda*) have a convergent subsequence in one chart and then in the closure of one quadrant. A segment from the limiting lift to a point of that quadrant stays in the quadrant for positive segment parameter. Its analytic image gives the required arc. Positive t(s) has a finite first nonzero term kappa s^m and positive derivative after shortening. This gives every sufficiently small positive t on the arc, with no m=1 or simple-root assertion.

## 10. Physical fields, source center, and the two different cores

Smallness preserves the radial charts, embeddings, positive radius, strict nesting gap, and ball topology. Actual normals and area factors are recovered from the same embeddings. The true axial barycenter is the ratio of the stated radial volume integrals, with a nonzero volume denominator. These constructions are analytic on fixed smaller spatial domains.

On a fixed truncated exterior the cutoff pullback is the identity near the enclosing sphere. The variational inverse is analytic in its coefficients and in the pulled incident data. Interior estimates near the outer sphere give the entire value/normal data, and the exact spherical DtN glues these to the complete outgoing field. The scattered field is defined on the true exterior of A; B traces are in that exterior. No opponent-solid evaluation occurs.

The physical compatibility response C_S(f) is obtained by solving every high row and taking the two remaining low residuals. It is real-linear. At the seed, the actual two incidence controls give K_Q=-I. Perturbation of the complete operator, including those source columns, keeps K_Q invertible. Differentiating the selected section yields

    C_S(f0)+K_Q D c_sec=0.

At zero control, t K_Q Dd=-C_S(f0). Neither C_S nor K_Q is a finite-parameter root Jacobian, and C_S is not identified with c_sec.

The weighted constant formula is also correct. Green's identity for the actual real shell components gives the b_R-weighted mean constraint, with true dS. Inner values vanish, but the inner normal source for a shape response remains and cancels in the paired real-normal expression. This gives C0=-omega1 C1-omega2 C2 and the complete outgoing Eulerian response.

The synchronized centering operation is q_z(x)=exp(-iz)q0(x+ze3). It keeps the coefficient-one plane invariant. Its derivative is +(partial3-i)q_z. The identity L(tau_A,tau_B)=M D I checks the plus sign and ensures that source motion is counted once. The barycenter constraint removes actual translation of the walls; it does not remove the source-coordinate cost.

## 11. Rates, nonzero centered motion, and the protected step

The seed geometry is independent of lambda, so analytic division gives G=G_seed+t W_G in fixed strong spaces. Along t(s)=kappa s^m+..., the estimate t/t_s<=3s/m gives the displayed finite V(t), including the lambda_s contribution. It follows that geometry is C1 through t=0 even when lambda_t is unbounded.

Source derivatives include u_t, chi_t, and z_t Dq_z. Their dt integrals are finite because lambda is analytic in s. The outgoing seed field does depend on lambda; P lines 1299–1304 correctly retain D_lambda w0 lambda_t. Complete field and radiation-data variation is integrable; bounded field speed at zero is not asserted.

The reused actual-source lemma follows the combined-field density under complex rotations, controls the full outgoing coefficient vectors, and obtains the stated exponential radius improvement. Fixing A and eta_source with A exp(-eta_source)<a permits a generating sphere strictly between that convergence radius and every nearby inner wall. The sphere generates the actual whole outgoing field. After centering its center moves to -z e3; its clearance is preserved by the common translation.

The centered differentness argument uses the whole trace equation, not an old lower-cost verdict. The fixed-collar variational Taylor estimate gives

    L_lambda* V^c(0)+Z(0) M0 Dq0(lambda*)+M0p=0.

The source cancellation M0q0(lambda)=0 holds for every lambda, so no uncontrolled lambda_t enters the divided limit. Dq0 has degrees at most four. The degree-7 plane mismatch is nonzero: a two-endpoint zero of phi7 would contradict the energy integral with 56-r^2>0 on [a,b]. The exact b<7 estimate suffices. Hence V^c(0) is nonzero. Its fixed real L2 functional is strictly increasing after shortening the arc, proving temporal differentness of the centered pair.

The protected finite step is an evaluation at a second point of the actual arc. Choosing s0=s*/4 and the positive minimum defining delta_s keeps s1<s*/2. The geometry budget controls gap and source clearance; the independently fixed-space composite operator budget controls inverse/projection margins. The argument does not infer weighted inverse stability solely from C3 wall displacement. All margins remain positive on the intervening arc. Smooth radial cutoff diffeomorphisms prove ball-like topology and connected complete exteriors. Restriction of A's outgoing field to the exterior of B and exterior uniqueness give equal complete scattered fields for the same auxiliary incidence.

## 12. Objections tested, limitations, and the first open arrow

I found no unsupported carrying implication in the clarified G1 proof after reconstructing the preceding chain. In particular:

- The delta-free estimate is supported by the full corrected terminal-width proof; it is not justified by the earlier margin-dependent paragraph alone.
- Neither a finite block nor the normalized spherical diagonal alone proves U1; the packet supplies the multiplier, normal, full-tail, and two-control arguments.
- Real invertibility and continuous real limits alone would not establish analyticity; the complex perturbation and common-domain induction supply the additional work.
- The ramified arc does not require a simple determinant zero, m=1, or bounded lambda_t.
- The original global-H1 reading is excluded explicitly by packet03, not silently used as an alternative theorem.

The reused directed numerical enclosures remain scoped dependencies. This review inspected their mathematics, source, exact outputs, and binding; it is not a fresh arithmetic replay, a proof-assistant verification, or a proof-service result. Standard local elliptic estimates and bounded operator calculus are used in the scopes displayed by the proof. No author/editorial label, consensus, historical verifier result, or peer report was used as a mathematical premise.

Within the current local theorem there is no first unproved line identified by this audit. The single first open arrow beyond its scope is:

    old local zero-control section
        -> protected actual continuation outside that section,
           with complete operator, width, source, and geometry bounds.

That is the stated G2 boundary. This report gives no t=1/2 or t=1 state, no original-plane counterpair, and no full-class CB/SC uniqueness or nonuniqueness conclusion.

## 13. Reproducibility and scope conclusion

The complete review can be reproduced by reading the bound packet and internal source proofs, the local BM primary theorem and definitions/proof, and following the operator and physical calculations above. INTEGRITY_CHECK.ps1 and INTEGRITY_PACKET03.ps1 perform only read-only hashing/content comparison and write logs within R1. They do not execute any mathematical certificate or call a service. Their source, outputs, and the final artifact hashes accompany this report.

The clarified current packet establishes the asserted local G1 theorem under its exact seed, source, small-neighborhood, and reused finite-data dependencies. This independent mathematical finding does not promote canonical state, substitute for the other fresh review or requested service gate, or authorize transfer of acceptance to later edited bytes.

Terminal verdict: PROVED.

