**R44 deep screen — independent whole mathematical advice**

ADVICE_ONLY / WHOLE_REVIEW. Reviewer: project sub67, 2026-10-23 UTC. The reviewed object is workers/stage11r2b/results/real_residual_closure_20261022/round44_deep_corridor_screen, together with the final natural report worker_report/stage11r2b/20261023T081118Z.md.

**Verdict: no substantive proof gap found in the declared spectral, sealed-torus, and conditional retained-patch screen.** Two noncarrying wording issues are recorded below. This assessment covers the entire new mathematical object, including the continuation/class screen and the explicit exterior-analyticity countertest. It is advice, not native acceptance. R44 remains AUTHOR_UNVERIFIED, and PARTIAL_SCREEN_NO_CERTIFIED_DEEP_CORRIDOR is an accurate outcome. Actual deep continuation, an actual singularity obstruction, a physical deep corridor, source rank on that corridor, first H, and an exact CB pair have not been established.

At the first inspection, ps for the earlier R28 wrapper PID 2044414 returned exit code 1 and no process row. No actor was launched by this review. The already main-read R28 advice was not reopened as a new proof project.

The decisive distinction survives the whole review: an actual first-eigenvalue crossing does occur, but equal original-plane far fields for the complete sealed tori would require enough axisymmetric eigenspace dimension to accommodate both real components of their physical complex field. R44 bounds that dimension at most one throughout its stated screen. The broader patch argument additionally needs the actual whole-wall continuation W.

1. **The complete toroidal form and both first-eigenvalue estimates are correct.**

   After scaling by k, the map u to w=sqrt(s rho)u is unitary from the physical L2 measure s rho ds dtheta dphi to flat measure. The first conjugation removes the cylindrical first derivative and contributes -1/(4rho²); the second removes the meridional polar weight and contributes -1/(4s²). Zero radial traces remove the integration-by-parts boundary terms, and periodicity removes angular endpoint terms. The displayed form retains both s^-2|w_theta|² and rho^-2|w_phi|². In particular, the rho dependence of the conjugation has not silently discarded an angular term.

   On this whole shell, beta<=s<=8 and 24<=rho<=40. The two bounds on the positive potential V=1/(4s²)+1/(4rho²) therefore have the stated constants. Radial Dirichlet Poincare gives the lower bound for the unrestricted first eigenvalue. The angle-independent radial sine in the w variable is a legitimate trial function for the full operator; it gives the stated upper bound. It need not be angle-independent in the original u variable. Neither estimate is a finite-mode approximation.

   The Sobolev-form and compactness justification is sufficient for each fixed beta in (0,8). No uniform ellipticity down to beta=0 is asserted or needed.

2. **The second eigenvalue is controlled on the entire axisymmetric space, and the first crossing is genuine and unique.**

   For T0, the n=0 angular sector orthogonal to the first radial sine has radial energy at least 4pi²/(8-beta)². Every nonzero meridional Fourier mode, with no cutoff on n, has energy at least pi²/(8-beta)²+n²/64. Parseval and the variational characterization yield the displayed lower bound for lambda_2(T0). Subtracting the supremum of V is valid by the form ordering and min-max principle even though the actual potential couples meridional modes. This establishes the bound for the second ENTIRE axisymmetric eigenvalue, counting multiplicity. It supplies no bound of the same size for the unrestricted three-dimensional second eigenvalue.

   I checked the rational endpoint comparisons in P2, including 2199/1207801<13/3200, the upper estimate at beta_0=243/50, and the lower estimate at beta=5. They give actual lambda_1(beta_0/k)<k² and lambda_1(5/k)>k², while the lower bound for lambda_2^ax is already above k² at beta_0 and increases with beta.

   The continuity argument uses local affine radial changes of variables with uniformly converging coefficients and a common shifted coercive form. Strict monotonicity uses nested shells: equality would make the zero extension of a smaller-shell ground minimizer a weak eigenfunction on the larger connected shell. Interior regularity and analyticity then contradict its vanishing on the nonempty added region. These are sufficient arguments. Continuity, strict monotonicity and the two signs prove exactly one crossing of the actual first eigenvalue in (243/50,5). There is no inference from the mere failure of a lower estimate, and no assertion that all higher unrestricted eigenvalues have only one crossing.

3. **Actual rotational symmetry and the fixed-phase contradiction apply at resonance as well.**

   B, C_b and the original coefficient-one plane exp(ikx3) are invariant under rotations about the same e3 axis. Rotating the actual exterior problem and invoking its complete outgoing uniqueness therefore proves symmetry of the actual fields. This uses the given plane and the sealed tori; it does not impose symmetry on an arbitrary perforated material.

   If the full FF4 data agreed, zero-far-field uniqueness would give U_Cb=U_B on the connected G_B. The actual U_Cb is defined smoothly across Gamma_B because Gamma_B lies inside G_Cb. Its restriction to the shell consequently has zero trace on both boundaries and lies in the entire axisymmetric k² eigenspace.

   Lambda_2^ax>k² makes that real eigenspace at most one-dimensional. Thus Re U_Cb and Im U_Cb are real-linearly dependent there, including the case when both vanish. One constant phase makes the imaginary part zero on the whole shell. It is a real Helmholtz solution on connected G_Cb, so interior continuation makes it zero throughout that exterior. The sequence on x=t e3 for which sin(kt-chi)=1 contradicts the physical asymptotic sin(kt-chi)+O(t^-1).

   Nothing in this argument inverts the shell operator at k². It retains the possible one-dimensional resonant axisymmetric kernel and contradicts the physical field even at beta_res. Nor does it delete cavity/channel kernels from a different, drilled material. This verifies S2 throughout 243/(50k)<=b<8/k.

4. **The retained-patch conclusion has the necessary whole-wall W premise and actual fluid access.**

   The continuation premise supplies W on the whole connected G_Cb, agreeing with U_B outside B, and through a neighborhood of every point of Gamma_b. W-p is outgoing at infinity. If its entire trace g_b vanished, exterior uniqueness would identify it with U_Cb, contradicting S2. Its trace is real analytic on the connected analytic torus, so it cannot vanish on a nonempty open torus patch.

   Rotational comparison, where needed, can be made on the invariant domain G_Cb and on a sufficiently small invariant toroidal collar contained in the supplied whole-surface neighborhood. No rotational invariance of an arbitrarily shaped larger continuation neighborhood is needed.

   For a legal D with closure D contained in closure C_b, G_Cb is a connected subset of G_D containing G_B. Equal FF4 first identifies U_D and W on G_B and then on G_Cb. The exposed patch is taken from this same fluid side, so the physical zero boundary trace of U_D gives g_b=0 there. The access is supplied by the containment and exposed-side hypotheses; no identification of hidden common-fluid components is used. D itself need not be axisymmetric.

   The conclusion is qualitative exclusion for this specified class. It provides neither a quantitative master-X residual floor nor an unconditional patch screen beyond the known W domain.

5. **The explicit exterior-analyticity countertest is valid at its stated auxiliary scope.**

   The periodic trace h(cos(theta)-1/2), with h(t)=exp(-1/t) for t>0 and zero otherwise, is smooth on the whole torus. It is positive near theta=0 and zero on the nonempty open region cos(theta)<1/2. The accepted general exterior Dirichlet solver gives an outgoing solution with exactly that trace. Interior Helmholtz analyticity makes this solution analytic at every open-exterior point, while its boundary trace is not analytic on the whole connected torus.

   This disproves the inference from open-exterior analyticity to whole-wall analytic trace. It does not constitute a physical counterexample involving U_B, and it says nothing negative about whether that particular field has deeper continuation. The final S/P and its separate counterexample GM keep those distinctions.

6. **The deeper target and shallow-collar comparisons are correct, with their limitations retained.**

   The accepted z1 bound gives
   19/4-z1 > 19/4-33/7 = 1/28.
   Since S is distance to the core circle, the reference cavity fits in the target housing with the stated clearance. The radial trial estimate, together with 13/4>pi, places the actual full first shell eigenvalue below k² there. This is a strictly stronger observation than losing a sufficient nonresonance estimate.

   For the original ball V, its fixed radius r_V<delta and center on Gamma_b_initial give S(x)>=b_initial-r_V>7/k on V. Points of the whole closed target housing satisfy S(y)<=19/(4k). The 1-Lipschitz property of S gives the claimed whole-housing separation greater than 9/(4k), also for every material contained in that housing. No marked-point substitution is involved.

   The existing short interval has width delta+z<2delta<=epsilon_B/2 and <1/k, so its housings have minor radius greater than 7/k. The 21/40 Jacobian comparison remains a full-shell estimate. The continuation reserve, the shell spectral estimate and the retained analytic patch are distinct ingredients. R41/N54 remain author awareness; the elementary uses of those ingredients are supplied in the R44 discussion and were checked directly.

   The target beta_deep=19/4 is below beta_0=243/50. R44 does not extend its S2/S3 exclusion to that target. Lambda_1<k² there proves neither admissibility nor exclusion of an exact wall. It also proves no controllability and no universal obstruction to fixed-B approaches.

   The requested W on G_C_(19/(4k)-1/(100k)) is a concrete sufficient new domain input. Its positive wall reserve is smaller than the printed cavity clearance. It remains unproved. The accepted epsilon_B is qualitative and cannot be assigned the depth needed for this target.

   The actual jet q_B=partial_nu p-Lambda_B(p|Gamma_B) and the signs of U_B=p-S_Bq_B outside and S_Bq_B=p inside match the accepted source. Evaluating that same layer inside gives the zero extension, with a surface source/jump, rather than a homogeneous continuation of the actual jet. R44 correctly refrains from substituting it for W. No actual interior singularity was located or proved.

7. **The remaining source and physical-transfer obligations are stated accurately.**

   With an independently established W, the identity W=U_Cb+P_bg_b has the correct outgoing and trace data. The shell imaginary flux gives the printed
   Im(c0*ell_b)+k c0*G_b^0 c0=0.
   Here ell_b=4pi F_b^0(-d) uses ordinary far-field columns, and the Hermitian convention makes c0*ell_b the pairing with conjugate(g_b). The material-to-fluid normal and the inner-shell orientation are consistent. This identity does not require shell nonresonance.

   The identity also does not supply a positive full three-column Gram. Nonzero g_b alone is insufficient for independence of Re g_b and Im g_b; the packet correctly leaves the actual phase-rank issue to be checked across the deeper interval. All three profiles, all Gram entries, the passive scalar, the original load, all three finite-h coefficients and six real controls remain in the consumer.

   Accepted428 is correctly consumed as a theorem for one independently supplied smooth path, with complete geometry, real rows, all routes, full Gram and source data. Compact sealed-housing geometry gives finite ordinary exterior bounds in the fixed external master observer; it does not construct the source/route data or a physical corridor. A fixed positive tolerance chosen before h can be met at one joint INITIAL positive h. The qualitative E_plus(h)->0 does not certify an arbitrary old h or a tolerance shrinking with h. Literal same-start data are still needed when claiming reuse of the old affc seed. No unnecessary rectangle theorem or unused phase-chart requirement is imposed.

   The old ball's geometric clearance and the first spectral crossing each leave the full operational-class question open. The report neither requires an exact root or infinite invariance before a finite component/first H, nor treats a class already covered by its patch exclusion as an adequate final closure class.

8. **The new reflection algebra is consistent; primary-method applicability remains the separately assigned review.**

   For the actual axisymmetric meridian equation, v=sqrt(rho)u gives
   Delta v+[1+1/(4rho²)]v=0.
   With rho=32+(zeta+eta)/2 and Delta=4 partial_zeta partial_eta, the displayed characteristic coefficient is exactly
   1/4+1/[4(64+zeta+eta)²].
   The circle Schwarz map is 64/zeta. Inversion s to 64/s preserves 32/7<s<14, which contains the deeper target and an exterior annulus. The product |zeta|,|eta|<14 avoids the coefficient pole. The focal radius 8sqrt(15)/k and the distinction between fixed-major-radius parallel tori and confocal toroidal leaves are also consistent.

   Those algebraic/domain observations do not prove the reflected-kernel estimates, branch consistency, whole-circle gluing or matching to the actual q_B germ. R44 expressly leaves them unproved. Its S/P imports no reflection theorem as a premise. I did not duplicate sub65's primary-source applicability review, reread the primary PDFs, or infer a theorem's nonexistence from a failed download. The literature ledger is an accurately bounded reading claim to be assessed separately where primary applicability matters; the mathematical verdict here does not certify a global reflection application.

There are two precise wording qualifications. They do not affect the preceding carrying arguments, but an unqualified assertion that every sentence is literally correct would miss them.

- **S.md line 59:** “All radii above enclose closure K0 with positive margin” must refer to the screened radii in S2/S3, together with the separately discussed deep target. It is false if read over the unrestricted 0<b<8/k range introduced in line 13 for the spectral estimates. The spectral formulas remain valid over that unrestricted range, but cavity enclosure does not. The intended scope should be stated explicitly before reusing this sentence.
- **P.md line 172 and CONTINUATION_CLASS_SCREEN.md line 52:** “separated from B” and “gap to B” mean distance to Gamma_B=partial B. The housing is contained in B, so its set-distance to B is zero. The meaningful positive estimate is dist(closure C_b,partial B)>=delta over the proposed interval. All calculations use this correct nested-wall interpretation.

No author file was edited to address these points.

The complete reading and binding ledger follows. “Full” means the entire named mathematical body was read, rather than merely fetched, searched, or hash-compared. The review does not claim to have reread the entire proofs of every already accepted predecessor.

| Object | Actual reading in this review | Role |
|---|---|---|
| R44 S.md | Full, lines 1–69 | Every assertion and quantifier |
| R44 P.md | Full, lines 1–177 | Every proof section, including resonance and the countertest |
| R44 CONTINUATION_CLASS_SCREEN.md | Full, lines 1–207 | All new geometry, source, class, reflection-algebra and transfer claims |
| R44 SOURCE_READ_LEDGER.md | Full, lines 1–150 | Exact claimed primary reading and its limitations |
| R44 RESULT.md; SELF_AUDIT.md | Both full, 61 and 34 lines | Final scope and self-audit, checked against the proofs |
| R44 GM d1c2c6b5a40b0949 | Whole 39,667-character evidence; all six component bodies above and their wrapper | Fresh native evidence equals the local GM_EVIDENCE.md exactly; every component equals its local file exactly |
| Natural report 20261023T081118Z.md | Full, 170 lines / 9,142 characters | Required worker report and packet copy are identical; full native report evidence also identical |
| GM ea1b453c743b9e38 | Full, 1,294-character evidence plus metadata | Explicit auxiliary trace countertest |
| GM 7849734b3496753f | Full, 3,184-character evidence plus metadata | Exact unpaid input and revisit scope |
| R44 STATE_DELTA.json; DEPENDENCY_GRAPH.mmd | Full | No hidden additional achieved arrow |
| R44 TASK_SNAPSHOT.md | Full, 25 lines | Bounded worker task and scope |
| R44 publication/binding JSON files, CHECKSUMS.sha256, FROZEN_SOURCE_CHECKS.json and LITERATURE_SHA256SUMS | Full documentary records; all four native entry objects compared to fresh returns | Identity and integrity, not mathematical acceptance |
| Native be009316fe50f7a8 | Full statement; proof lines 1–270, covering the actual collar, full thin-shell bound, source/Gram/load identities and cavity fit | Exact carrying accepted scopes; later physical construction not reproved here |
| Native edce6d1507222d53 | Full statement; proof lines 1–366, sections 0–2 | Complete exterior solver/regularity, interior analyticity, zero-FF uniqueness, actual source and interior layer identity; its separate two-wall collar is not imposed on these one-exterior uses |
| Native 428d11a65fe08077 | Full statement; proof lines 527–662 and 829–917, complete sections 6 and 8 | Original load/full Gram/background and joint-initial/same-start consumer scope |
| Native affc6ad13adab66d | Full statement, 316 lines | Master external norms, literal seed and finite-scope interface; full proof fetched/bound, not mathematically reread |
| N54 GM54b099e08d71a8d4, R44 source snapshot | Lines 15–64, 305–408, 1033–1140 and 1427–1595: fixed interval, P1, P9/P10, matching and result | Author awareness only; full evidence freshly bound but no new whole N54 review |
| GM29a7122d864d2c79, R41 main-review receipt | Full 1,198-character evidence | Advice awareness only; no claim of a new full R41 proof read |
| PROBLEM.md | Full, 74 lines | Fixed target, unchanged |
| OPERATOR.md | Lines 1–115 | Current activation and context, not a reread of all historical directives |
| R44 current GUIDANCE snapshot; master INTERFACE and MIGRATION_INTERFACE snapshots | Each full | Current task/class/norm context; historical guidance outside the snapshot not reread |
| R44 pinned task snapshot | Lines 1–180, including all of sections 3.1–3.3 and 4.1 | Original first-H and geometric-screen requirements; no claim of full remaining long-term-task reading |
| Primary literature PDFs and original R42/R43 frozen assets | Not reread or independently rehashed in this review | Their author reading/preservation records were read; sub65 separately owns primary-reflection applicability |

Fresh native membership and status are bound as follows. Historical AUTHOR headings inside an accepted source's stored text do not change its native fact membership.

| Native object | Fresh result | Exact binding |
|---|---|---|
| d1c2c6b5a40b0949 | proof_attempt; unverified; fact_id=null | Entire entry equals GM_NATIVE_READBACK.json; evidence equals local GM_EVIDENCE.md |
| ea1b453c743b9e38 | counterexample; unverified; fact_id=null | Entire entry equals COUNTEREXAMPLE_NATIVE_READBACK.json |
| 7849734b3496753f | obstacle; open; fact_id=null | Entire entry equals OBSTACLE_NATIVE_READBACK.json |
| 31054f92b4cbb4b6 | direction; open; fact_id=null | Entire entry equals REPORT_GM_READBACK.json; evidence equals both report copies |
| be009316fe50f7a8 | Returned by native fact_get with full proof | R44 source statement and proof each equal the native string plus one documentary terminal LF |
| edce6d1507222d53 | Returned by native fact_get with full proof | Same exact one-LF comparison for both source files |
| 428d11a65fe08077 | Returned by native fact_get with full proof | Same exact one-LF comparison for both source files |
| affc6ad13adab66d | Returned by native fact_get with full proof | Same exact one-LF comparison for both source files |
| 54b099e08d71a8d4; 29a7122d864d2c79 | Both unverified; fact_id=null | Each R44 awareness snapshot equals fresh native evidence plus one LF |

The source SHA-256 values most directly identifying the reviewed mathematical object are:

| File | SHA-256 |
|---|---|
| S.md | 5e087871864dad82630f49a0311eca06720b4e6185884921457ecbeafcd2b0ef |
| P.md | 704202cd3e4bbfb4da451fed0642d5ca43bd01211328f161f2dfa9e816a6058c |
| CONTINUATION_CLASS_SCREEN.md | 087c5770f60e868434803becc37363cc4c0f4ac80025591f7281bbc68c234276 |
| GM_EVIDENCE.md | f1018b3f0ccbadad40655b4899d0d217c39a9797406be87d7698caeb59834b99 |
| Required natural report / packet copy | e30bae3ec0c77ff6edcd1832e089b33dc22914b3901d744115bf19b89094dd73 |

All **37** entries in the final R44 CHECKSUMS.sha256 passed an independent sha256sum -c. This includes the exact accepted-source snapshots, awareness snapshots and documentary records. It does not mean that the six underlying literature files or the original R42/R43 frozen packets were rehashed by this reviewer.

The full machine-readable comparisons, all input hashes and the fresh native returns are retained in the same project's sub67 home:

- [FINAL_BINDINGS.json](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r44_20261023/FINAL_BINDINGS.json)
- [R44_INPUTS.sha256](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r44_20261023/R44_INPUTS.sha256) — paths relative to the R44 packet directory
- [R44_CHECKSUM_STATUS.txt](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r44_20261023/R44_CHECKSUM_STATUS.txt)
- [REVIEW_PROVENANCE.sha256](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub67/provenance_r44_20261023/REVIEW_PROVENANCE.sha256) — fresh readback and review-artifact hashes, with paths relative to sub67

Project-bound read-only MCP calls supply the successful native bindings. Initial calls with an explicit project alias failed; the CLI fallback was denied in this subagent home. Omitting the optional project argument on the already bound native tools succeeded. No role bypass or service restart was used.

This bounded review made no fact submission, author interruption/edit, proof-production assignment, mathematical computational probe, actor launch, private-worker-memory access, protected/frozen modification, other-project access, Goal/model/account action, or outward publication. Documentary hashing and string comparisons were the only automated checks. The author object and all accepted sources remain unchanged; the deliverable is this independent whole advice.
