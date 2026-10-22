# max — 2026-10-21 — Finite-weight actual-source compatibility probe

## Where the project stands

Read PROBLEM.md as the fixed goal, quoted here at its decisive implication:

“主目标：对上述任意一对障碍，
\[F_{D_1}^{(2)}(\theta;d,k)=F_{D_2}^{(2)}(\theta;d,k)\quad\forall\theta\in\mathbb S^1\quad\Longrightarrow\quad D_1=D_2.\]”

All geometry/data hypotheses are exactly those of PROBLEM.md: fixed k>0 and d before the obstacles, coefficient-one same plane wave, full complex far field, smooth connected planar obstacles/boundaries/full exteriors. Do not add measurements or nonresonance.

The project native fact graph is currently empty. R001–R017 are supplied sources, not native predecessors. Main has recovered a full history ledger and literature/SURVEY.md. The general strict-nesting source mismatch, nonnested full comparison cells, and same-source complex-cover route remain open. This task probes route W, a necessary physical-source pressure family left genuinely unresolved in R017. It is neither an original physical counterexample construction nor a near-root search.

Historical source claim, **not a fact_id**: for a hypothetical strictly nested equal-data pair cl(D) subset Omega, A=Omega\cl(D), the complete two-real-phase pressure difference below is positive definite for every tau>0 and every weight direction a. For arbitrary actual nested pairs (without equal data), it is positive definite for sufficiently large tau at each fixed a. R017 did not settle all finite tau. Translations, frozen source detuning and deleted weighted infinity terms are already diagnosed failures.

The first central question is whether the finite-weight family adds any source restriction beyond its zero-weight necessary matrix rows. That is more informative than finding a pair whose ordinary force already differs.

## Your question

For each of two **independently solved actual** strictly nested admissible obstacles D and Omega at the original same k,d,p, let nu_j point from material to fluid, q_j=partial_nu_j U_j, and qvec_j=(Re q_j,Im q_j)^T in the common coefficient-one phase convention. Define, for a in S1 and tau>=0,

P_j(tau,a)=integral_(partial j) exp(2 tau a.x) (a.nu_j) qvec_j qvec_j^T ds.

Determine the validity of the following precisely framed candidate implication on actual physical sources:

**C_W:** If P_Omega(0,a)=P_D(0,a) for every a in S1, then P_Omega(tau,a)-P_D(tau,a) is positive definite for every tau>0 and every a in S1.

This is an auxiliary lemma test. Do NOT assume the actual far fields coincide: that would make the pressure sign the historical matched-field identity and render the probe circular. Keep the full original sources and all angular modes. The zero-weight hypothesis is equality of the full real symmetric phase matrices, not merely their scalar traces; equivalently check the two coordinate directions. Its compatibility/nonemptiness is part of the analysis, not an assumed fact. If you prove that no distinct nested pair can satisfy those zero-weight rows, state and submit that stronger result with complete physical justification rather than declaring the implication vacuously resolved without a proof.

Deliver one coherent result:

- a full proof of C_W (or the stronger impossibility of its antecedent), with hypotheses and scope;
- or a checkable counterexample to this candidate implication using genuine nested forward-scattering sources, with exact zero-weight matrix equality and an explicit finite tau,a,real phase vector giving a nonpositive difference;
- or, if neither closes, an exact decomposition identifying the first uncontrolled source functional and why historical identities do not determine it. Submit only genuinely proved mathematical claims and publish the precise unresolved arrow in GM.

A simple negative zeroth-order force difference for an arbitrary nested pair may refute the older unconditioned automatic-positivity guess, but it does not answer C_W and must not be the sole claimed advance. Explain whether any finite-weight sign found adds information after already imposed zero-weight rows. Do not search for equal-data materials or optimize far-field discrepancy; any countertest concerns only this auxiliary implication. A counterexample to C_W does not prove a universal separator, and a proof of C_W would establish redundancy only under the stated necessary rows, not solve the original target.

Use prose/analytic reasoning first. You may choose an exact family or asymptotic regime only as a legitimate test of this quantified auxiliary lemma, not as a replacement for the original goal. Do not infer monotonicity of actual source magnitudes from geometric inclusion. If a numerical check is mathematically necessary for a concrete conjecture already framed, you are the evidentiary worker authorized to run it **only through pharos compute**, default tier, scripts and output only in computation/. No bare python/node/inline mathematical scripts and no --heavy job. Numerical output is evidence, not a proof; full continuous source, inverse, tail, quadrature and arithmetic errors are needed for any claimed certificate. No computation is required merely to use capacity.

## Materials

- expert_guidance/GUIDANCE.md (especially current actor/verification cap, fixed-source priority and human-closed construction).
- literature/notes/history_r017_interfaces.md, L11–L12 and §§3–4, for exact historical scope, pressure matrix and normalization. This note is advice, not a predecessor.
- literature/SURVEY.md; GM 07ab5bb4ce0c4a29 (complete compensation), ff1cbec3da3cd8ca (history), ea0adade92804074 (survey).
- materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/P_002/P002/PERSONAL_DERIVATION.md: exact pressure identity and eventual large-weight positivity; read the complete proof before relying on it.
- Same R017 root, results/frozen/R_003/R003/CHALLENGE.md and REVIEW_MATRIX.md: actual scoped review, not acceptance of all adjacent statements.
- Same root, results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md §§2–4: one-obstacle translation skew, complete off-root remainder T,J,T_s, both physical source updates; new portions remain author-level.
- Same root, input/references/R001_FULL_SOURCE.md: full two-dimensional source and radiation formulas. New far field equals c_k times old, c_k=exp(i*pi/4)/sqrt(8*pi*k). Pressure uses unchanged q; never import an old energy coefficient without conversion.

No fact_id is supplied because none exists in this project yet. Search the native graph before proving; reconstruct any needed historical lemma in a coherent submission with exact external_refs to its sources. Import only what this probe truly uses, and distinguish accepted groundwork from new progress. Do not bulk re-submit historical facts ceremonially.

## What already failed here

R017 proved only eventual large-tau compatibility for arbitrary actual nested pairs; it did not prove all finite weights are automatic. Matching gives positivity by an exact bounded annular PDE identity. Off matching, the outer trace T and actual normal difference J=Lambda_out T plus T_s introduce an unsigned complete remainder. One may not set them to zero or replace the original fields by selected homogeneous kernel elements. Weighted outgoing caps grow; cancellation of equal exteriors leaves annular bulk. Abstract shell sources, local PDE examples, and finite source projections are not actual forward sources. This project's force-conditioned C_W has not been tested or assigned before.

## Why this task / allocation

This is your first assignment, not a reassignment; no completed worker report exists. sub1's source audit has naturally completed, freeing one of the two research roles. The other role is sub2 on independent operator-method applicability. The choice tests an explicit unresolved physical-source condition across all multiplicities, rather than re-proving already settled outer-wall analyticity or adding another symmetric subclass exclusion. Its outcome will decide whether finite-weight pressure deserves further proof effort. It is a bounded probe, not a standing commitment to a primary route.

You are currently the sole active evidentiary worker and may submit one candidate at a time through the native verifier. No other in-flight project verification is authorized concurrently. Do not spawn helpers or other workers. Publish a completed timestamped worker_report when the round ends so main can assess the exact result before any reassignment.
