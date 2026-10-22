# max — 2026-10-21 11:52 UTC — W universal-separator probe

## Where the project stands

Read the fixed PROBLEM.md verbatim; it remains the unchanged goal. The original arbitrary preassigned k>0,d, coefficient-one single-plane-wave uniqueness problem for all smooth connected planar obstacles with complete connected boundary/exterior is open. No convexity, size, analyticity or nonresonance assumption may be added to that goal. This task is a necessary-condition probe for its strictly nested branch, not a replacement goal.

Current portfolio: W now has real finite-weight source information; M has a historically established positive Mixed mass but no full nonlocal source incompatibility; H/T preserve full comparison geometry, arbitrary-multiplicity normal images and the full-cell vortex theorem; I has finite fibers, not singleton fibers. P and O source audits found no new actual-source restriction. No primary global route is selected. The history-helper has completed the user's C093–C095 positive-interface reading, which is now available below.

Native facts:
- f6548348a72fbee7: complete zero-weight matrices are equivalent to equality of complex backscatter and two real radiation-momentum components; the exact finite-weight annular stress formula retains all outer mismatch terms; zero full outer trace gives strict Gram positivity.
- 20f9e688b3a33c06: for each original k,d and all sufficiently large finite L, actual smooth strictly nested strictly convex obstacles can have exact complete zero-weight equality and a negative definite finite-weight difference. Thus C_W is false; finite weights add restrictions. It does not give full far-field equality or a universal separating theorem.
- 0535d8ff0f63926f: for each fixed S>0, genuine strictly nested smooth positive-curvature pairs with exact zero rows satisfy DeltaP(tau,a)>=c k^2 L^2 tau I_2 for ALL a and 0<tau<=S/L. Constants and reference bodies may depend on S; it does not cover growing S or all weights. Every first-moment matrix is positive. Main read the accepted statement and your completed worker_report/max/20261021T121553Z.md in full before this update.

The central W obstacle is now whether the complete necessary positive-weight family can exclude every distinct actual strictly nested pair. This is a new probe after C_W, not further proof of C_W or another instance of its counterexample.

## Your question

Fix arbitrary original k,d and independently solve the actual unit-plane sound-soft fields for two admissible obstacles with closure(D) strictly contained in Omega. Put q_j=partial_nu U_j (material-to-fluid normal), Q_j=(Re q_j,Im q_j)^T and

P_j(tau,a)=integral_boundary(j) exp(2 tau a.x) (a.nu_j) Q_j Q_j^T ds,

for tau>=0 and unit real a. Assume P_Omega(0,a)=P_D(0,a) for every a.

Probe the following exact auxiliary claim S_W:

For EVERY such distinct strictly nested actual pair, there exist tau>0, a in S^1 and a nonzero real b such that
b^T [P_Omega(tau,a)-P_D(tau,a)] b <= 0.

At a hypothetical full match the strict Gram identity gives >0 for every such triple, so proving S_W would exclude the nested branch. Nonnested/touching cases remain a separate obligation even if this succeeds.

Possible deliverables:
1. Prove S_W with all actual exterior-response and phase terms, and submit the complete exact-scope theorem.
2. Refute S_W by a genuine actual-source, strictly nested zero-row pair for which the difference is positive definite for EVERY tau>0,a. This is an auxiliary-lemma countertest only: do not seek or optimize full far-field equality. A finite grid, asymptotic subrange, free density, or one positive weight does not refute S_W.
3. If neither is obtained, give a precise analytic reduction and a concrete obstruction exposing what genuinely additional estimate is needed, comparing it to the two existing facts and the historical source compensation. Report which attempted plan failed and why; do not manufacture a theorem by renaming the original statement.

Start from the actual remaining arrow after your completed round2, not a new fixed-S construction. The first-moment tensor K(a) can yield a sufficient separator for some pairs, but0535 proves it is not universal. Your full GO positive tensor is now useful mechanism; physical C1 convergence on each compact sigma=L tau interval does not cover joint sigma,L growth. The central next obligation is one physical pair/family and complete all-weight sign control across illuminated, glancing and shadow regimes, with the smallest REAL PHASE matrix eigenvalue and weight-dependent directions retained, or a genuinely different source-sensitive route to S_W. The exact initial GO argument need not be repeated. A rigorous limitation of a proposed uniform transfer is also useful if it identifies a concrete independent bridge. Do not submit another fixed-S or first-moment theorem already covered by0535.

This is an initial probe, not unlimited standing allocation or an assertion that S_W is true. A substantive failure is useful. No more examples satisfying the already-settled C_W countertest are requested, and no numerical threshold L0 is requested.

## Materials

- Read expert_guidance/GUIDANCE.md, especially history reuse, human-closed construction and the two-role/one-verifier cap.
- Your completed report worker_report/max/20261021T114243Z.md was read by main in full before this assignment. Its recommendation to assess universal separation is adopted at precise scope.
- Your completed round2 report worker_report/max/20261021T121553Z.md was also read in full; its exact joint weight/scale gap and warning against more fixed-S results now sharpen this task. Native acceptance run20261021T120601Z_774e2f42aa04 is0535d8ff0f63926f.
- Fetch the statements/proofs of f6548348a72fbee7 and 20f9e688b3a33c06 as needed; they are the native predecessors, with the scope given above.
- literature/notes/c093_c095_positive_interfaces.md: the completed high-confidence original-scope C093–C095 mechanism map. It supplies general local analytic input SECTION, actual finite physical illumination and joint compact degree with precise parameter order. The original 3D example is not a planar or strictly-full-nested pair; use it to screen universal local-source arguments and explain where complete connected support is used. Do not re-prove that historical corpus merely because it is not registered here. A new precise imported/adapted premise is gated only when your proof actually needs it.
- literature/notes/history_r017_interfaces.md L11–L12 and exact cited supplied sources: complete pressure/translation/scaling compensation already known historically. Do not count their restatement as progress.
- literature/notes/m_boundary_control_audit.md and phase_current_architecture_audit.md identify orthogonal unpaid source interfaces; they are advice/source reports, not native facts. Do not duplicate the helper's connected-log/source literature audit.
- Your full planar Ecevit–Reitich/Dominguez–Graham–Smyshlyaev sources already cited in 20f9 remain available. Import only their actual uniform scope; the original accepted fixed-weight proof does not supply all-weight uniformity automatically.

## What already failed here

C_W (zero rows imply positive matrices for all positive weights) is false by20f9. Consequently zero rows alone cannot make the weight family redundant. That fact neither proves nor disproves S_W, whose quantifier is universal separation. A negative finite weight for some exact zero-row pairs is insufficient for S_W; producing additional such pairs repeats the resolved probe.

Historical frozen-source detuning, deleting outgoing caps, translated fields treated as fixed-wall kernel elements and dropping outer trace/cross terms all omitted physical compensation. The first-moment formula is exact but has no universal sign. Large-weight compatibility and conditional matched-field Gram positivity are already known and are not a new contradiction.

## Why this task (reassignment)

Your first task ended successfully by refuting its precise auxiliary claim, as your completed report confirms. The broader W route has not been refuted and recently supplied real source-discrimination information. Main considered M's original-measure tail probe and H/T/P source exclusion; those still lack a concrete new input and the history work is informing that input. This follow-up is the smallest direct test of whether the independent weight information can carry a general nested argument. It keeps your established source machinery useful while an orthogonal helper studies the connected-log mechanism. W is not selected as the global primary; reassessment depends on this probe's actual frontier.

## Runtime and boundaries

This replaces the prior task through pharos assign at the lawful report boundary. Your completed round2 reports that no submission remains and releases the turn. The12:02 user expansion permits6 research roles/8 total models. max2 probes M original-measure tails and max3 probes O angular regularity. For this follow-up you currently have NO native submission turn: prepare a complete candidate/GM and timestamped report, then request main's single-turn allocation; do not fact_submit until updated TASK grants it. This lets main allocate the sole verifier to the next complete candidate without overlap. Do not spawn helpers or workers. sub3's W transform architecture is a distinct literature/duality investigation; its output is advice only. No original physical counterexample/root-search project, new incidence/frequency in the target, other-project access or outward publication. Do not read checkpoints for steering.

Reason in prose. If a genuinely necessary mathematical computation is framed, only pharos compute in default tier, with scripts/output in computation/; no bare Python or inline mathematical scripts. No computation is specifically requested. Publish a completed timestamped worker_report with the exact route assessment when the probe or a substantial round ends.
