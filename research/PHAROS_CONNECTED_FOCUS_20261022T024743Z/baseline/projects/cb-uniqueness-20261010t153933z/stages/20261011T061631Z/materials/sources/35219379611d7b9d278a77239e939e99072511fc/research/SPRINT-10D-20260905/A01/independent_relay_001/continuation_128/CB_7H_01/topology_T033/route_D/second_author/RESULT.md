# AUTHOR D2 result

AUTHOR_RESEARCH. Terminal verdict: CHECKPOINT.

The proposed non-small many-body forward inverse survives as an author derivation. For both fixed actual backgrounds, the full commensurate sphere matrix is uniformly coercive for small fixed beta and sufficiently large fixed R, independently of finite N. Its norm may grow like beta log N; its inverse norm need not. The natural conjugation by diag((-1)^i sqrt(b_i)) also proves the variable-radius version for max_i b_i/h sufficiently small. All surface harmonics, imaginary radiation and complete old-wall responses remain in the solved operator.

The proof is **D2_001_FULL_ARRAY_COERCIVITY.md**, including exact trace norms, surface-derivative remainder bounds, the all-finite-N Toeplitz proof, both true background constants, and physical identification on every old and new wall. The source test and scope are **D2_002_ACTUAL_SOURCE_AND_WEIGHTED_TEST.md**.

**D2_003_BOUND_CHECKS_AND_SOURCE_PROFILE.md** gives a compact, nonsingular definition of the universal remainder constant and the sharper actual paired source profile exp(ikR)F(-d)sqrt(b_i)exp(ikb_i xi·d)/(4pi r_i), with a complete weighted O(sqrt(sum b_i/r_i^4)) error. This does not evaluate the Green-return term or the output.

The explicit coercivity margin is

    1-4a_*²-2beta_*log2(1+2a_*²/3)
      -C_sum beta_*²(1+a_*)-C_D b_*/(hR), a_*=pi beta_*.

Choose beta_* and then R so this is at least 1/2. Constants are defined from elementary kernel bounds and the actual two fixed forward norms; no numerical values or geometry-specific numerical certificate are asserted.

For the real D007 radii b_i=m(R+ih)/N, any fixed 0<m<beta_* is covered once N>=mR/[h(beta_*-m)]. This does NOT make the actual solved charges equal to the isolated derivative weights. The true plane RHS has norm comparable to sqrt(sum b_i); the exact paired density identity retains (B_1-B_2)v_2. In fact a direct all-mode test shows that the actual isolated one-sphere responses have a many-body boundary residual divided by the true RHS norm growing at least like a positive multiple of beta log N. They cannot be installed as a uniform approximation to the full solved array.

First unpaid physical arrow: **a source-specific estimate for Q_1v_1-Q_2v_2 that yields a useful finite contraction of the complete original-plane residual, with its full error**. Bounded inverse alone does not pay it. M retains the full-output/endpoint task.

Every test array is disconnected from its background. Identical exposed sphere walls cannot serve as a distinct exact whole-CB same-data endpoint after attachments that preserve those exposed walls. There is no bounded-support N-to-infinity limit, connected realization, new matched state, CB/SC solution, or terminal bridge here. No independent novelty claim is made.

Targeted prior comparison only: C068 phase062/P_CORE has the single remote-ball complete scaled inverse and old-wall far/far return; C069 phase063/P_CORE sections 1 and 7 has a fixed finite several-ball system and its small operator test; phase065/P_CORE section 1 has the fixed finite all-sphere Neumann inverse and physical identification. They already retain all modes and old sources. This derivation replaces the count-sensitive smallness test for this specific half-wavelength array by a Hermitian lower bound; it does not inherit the older cone, local moment inverse, endpoint, or acceptance claims. Full original cores were read via the C107 index; appended dependencies/certificates not used here were not audited or rerun.

D006_ERRATUM001 is included in the source binding. Only its corrected L²/C0 remainder is used; no uniform strong angular remainder is inherited.

The user-reported Challa–Sini arXiv:1308.3228 abstract is recorded as a possible method predecessor only. Its paper proof and the lead's public request records were not read by this leaf; no theorem or novelty conclusion is imported from it.

Acceptance: author derivation only; independent review NOT_RUN; fresh NOT_SUBMITTED; Lean NOT_FORMALIZED. No memory/search/fresh retry, descendant, Goal, Git, account, service, database, installation or model test was made. Requested model/effort: gpt-6-astra/ultra. Actual backend/effort echo: UNKNOWN; FAST_UNCONFIRMED. Work returns normally at this bounded mechanism boundary; this leaf does not close itself, pause a Goal, or end the seven-hour stage.

Reproduction: read the two derivations in order; recompute equations (3.1)-(3.4), the Abel-integrated finite Toeplitz bound and (7.1) algebraically. No numerical run is needed. SOURCE_READS.json and CHECKSUMS.sha256 bind local sources and outputs. Source/error records distinguish truncated exploratory reads from complete source reads.
