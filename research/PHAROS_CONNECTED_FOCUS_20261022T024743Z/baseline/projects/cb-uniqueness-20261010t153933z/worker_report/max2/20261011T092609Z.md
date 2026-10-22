# max2 round10 — formal theorem accepted; complement synthesis obstruction isolated

- Project: cb-uniqueness-20261010t153933z.
- Stage: 20261011T061631Z; worker max2; controlled round10.
- Report time: 2026-10-11T09:26:09Z.
- New accepted fact: **c3b12ad171482057**.
- Native submissions: **1**; mathematical repairs: **0**; service/write errors: **0**.
- Route worth continuing: **yes**, for the coupled complement/kernel synthesis problem. The arbitrary-analytic-input inversion route for the specified projection should be abandoned, subject to native verification of the new counterexample.
- General N/X/CB/SC: **OPEN**. No actual-germ convergence or physical uniqueness bridge was established.
- **Exclusive verifier turn RELEASED TO MAIN.** The native call is complete. No verifier call, computation, or helper is in flight. This report ends the one authorized round; no automatic further round or stage.

## 1. Accepted result and exact scope

Native fact [c3b12ad171482057](../../fact_graph/facts/c3b12ad171482057.md), with sole predecessor **9186596065d1c965**, establishes the complete formal solution space above a separated resonance for the two exact walls
f_1=a_1 t^4 and f_2=a_2 t^4+epsilon cos(r theta)t^5.
The statement keeps both alpha=pi/3 and 2pi/3 and the printed hypothesis
mu'(x)>=r/3+delta for every x>=n.

It proves existence and uniqueness of the normalized seed inside its Fourier support cone, retains every actual periodic kernel before normalization, classifies all higher formal solutions as coefficientwise sums of the positive and negative seeds, and gives the uniform estimate
||V_(n+s)||_(tau,m)<=[C_tau(n+1)^2]^s s!.
When infinitely many admissible seed orders exist, unrestricted seed arrays can produce divergent formal sums. That assertion concerns the unrestricted sum; it proves no divergence of an individual normalized seed.

Together with predecessor9186596065d1c965, this now pays the **formal** premise of its conditional compact-perturbation obstruction, when the additional infinitude and epsilon!=0 hypotheses hold. Arithmetic infinitude is not established or searched here. The estimate has an s! factor and gives no ordinary transverse analytic radius. Actual germs on a common full-circle sector, the actual fixed relation space, lawful fluid propagation, and the original-plane source consumer remain separate unpaid steps.

The frozen round9 statement/proof were fully audited, including complete wall multiplicities and all n-uniform constants. They were submitted **without any mathematical change**. In particular no newly obtained row estimate, block identity, or complement counterexample was inserted into this accepted fact.

## 2. Native acceptance and binding

Main's exact marker control/X_ROUND10_VERIFIER_RELEASED.md was absent during preparation and was read when it appeared at approximately09:16:23UTC. It explicitly released max's completed turn and allocated the sole turn to this existing max2 round. Its exact contents are preserved in round10_verify/RELEASE_READBACK.md.

The single native fact_submit began at **2026-10-11T09:17:00.293289+00:00**.

- Actual run: **20261011T091700Z_a931dff247be**.
- Actual verifier session: **01a12a40-53ed-7f70-a2b1-882203eff448**.
- Receipt: accepted=true, fact_id=c3b12ad171482057, no write_error.
- Verdict: **correct**, critical_errors=[], gaps=[], repair_hints="".
- Full verifier log: **91,027 bytes**, preserved byte-for-byte.
- Verifier-reported token use:46,710.
- Automatic verification finding: **3141d4312e10c142**.

The native fact_get(with_proof=true) statement and proof were read back in full. Both equal the exact submitted strings except that the graph removed exactly one terminal LF from each. There are no other byte differences. Predecessors and glossary match the tool readback; raw graph front matter independently confirms predecessors=[9186596065d1c965], external_refs=[], glossary_introduces={}. Both complete submitted strings occur in the actual bound run log. The verdict file was separately read.

Stable verification directory:
[round10_verify](../../stages/20261011T061631Z/results/max2/round10_verify/).

It contains STATEMENT.md, PROOF.md, CANDIDATE.json, exact SUBMISSION_v1.json, AUTHOR_AUDIT.md, PREDECESSOR_READBACK.json, PAYLOAD_BINDING.json, RELEASE_READBACK.md, NATIVE_RECEIPT_v1.json, ACCEPTED_FACT_READBACK.json, FACT_ON_DISK.md, VERIFIER_LOG_v1.md, VERIFICATION_v1.json, ACCEPTANCE_BINDING.json and HASH_MANIFEST.json. The binding records every comparison and the real run/session. The manifest contains sizes and SHA256 values.

Unchanged frozen hashes:

- STATEMENT.md: a931dff247bef91d120a0e272d07d04ff5112c08c2c13d15c25c0b6d6a60159f
- PROOF.md: cf9218805fe8222ea81e611a7e070d06be6ed4acadfd80de1033245f1cab800c
- CANDIDATE.json and SUBMISSION_v1.json: eb2d0b63daa77ed3f77111c8ca607e177fdda6b0cde0665fc5f0533126fdb750

There was no repair, second submission, scope reduction, reference rewriting, or independent KEY-bridge reconstruction. The accepted intermediate theorem is the complete candidate described above.

## 3. Separate integrated synthesis findings — all UNVERIFIED

The productive work while the verifier turn was occupied is saved separately under
[round10_synthesis](../../stages/20261011T061631Z/results/max2/round10_synthesis/).
These documents are author findings, not new fact-graph premises.

### Full first row, background, and analytic norm estimate

FULL_FIRST_ROW.md derives the full fixed nonzero ORDER-shift row inverse:
on an infinite sequence of true resonances, sqrt(b) is irrational, and for each fixed R!=0 the whole T_(n+R) inverse is O(1/n). Finite exceptions and actual kernels are retained. This does not give a uniform growing-R bound.

For the complete predecessor first row, the apparently derivative-losing bracket has the exact identity

g''A+2g'A'-4J_n gA/(n+1)=T_(n+3)(gA)-Omega_n gA,

where the derivatives use the predecessor s convention and
Omega_n=2kappa^2 b(n+5)+4k^2/(n+1)>0.
Thus the full target-kernel compatibility is exactly Pi(gA)=0, and

B=beta_n A+C_n[gA-Omega_n G(gA)]+B_kernel.

No target kernel amplitude is silently removed. In weighted Fourier l1 or L2, this gives an O(n)(1+||g||) first-row estimate without norms of g' or g''. The exact cos-wall support gap gives the corresponding support-restricted estimate without assuming infinitely many resonances.

The full R0 background was independently substituted. Its n^2 terms cancel; the surviving coefficient is

R1=-Delta d+15kappa^3 b a1/8+eta zeta kappa^6 b(1-b)/64.

The file gives the complete constant and O(1/n) remainder, beta_n/n, both leading frequency signs, and the limiting demodulated Fourier multiplier. These are statements about the calculated first row. They do not establish an actual normalized-field asymptotic or amplitude concentration.

Published finding: **a740766db46818fd**.

### Exact full complement/kernel block and stated radius losses

CORRELATED_COMPLEMENT.md starts from the actual flattened PDE, retaining its mixed angular/normal terms, all lower-order coefficients, both wall graphs and all periodic kernels. It defines the canonical polynomial Dirichlet complement G, the exact compatibility projection Q and the complete formal block

W=(I+G R)^(-1)H(a),

together with every resonant compatibility equation
tau_d[(R(I+G R)^(-1)H(a))_(d-2)]=0.

The three-degree delayed diagonal is exactly K_l T_l a_l, independently recovered from the flattened coefficients. A one-step estimate in ordinary Taylor/Fourier analytic norms includes the precise transverse and angular radius losses and the factor1/(n+1); it is not asserted to sum the complete inverse.

For the constant J part, the radial extension on harmonic kernel input is explicitly summable and analytic after angular strip loss kappa*rho. On arbitrary complementary input, the proved author bound instead gives a Gaussian angular domain loss proportional to kappa^2*rho^2. That distinction led to the counterexample below.

Published findings: **d34875a76e8c9ca0**, **75c3df7872a4bbe0**.

### Substantial new author counterexample: arbitrary analytic complement elimination fails

[CANONICAL_COMPLEMENT_COUNTEREXAMPLE.md](../../stages/20261011T061631Z/results/max2/round10_synthesis/CANONICAL_COMPLEMENT_COUNTEREXAMPLE.md)
is a complete self-contained statement and written proof, currently **UNVERIFIED / NOT_SUBMITTED**. Its derivation is also retained in CONSTANT_COMPLEMENT_WORKING.md.

For the explicitly stated complement G, let
J=k^2+kappa^2(partial_theta^2+1/4),
P4=((x^2+y^2)C2-C4)/12,
and a(theta)=sum_(ell>=L)exp(-tau*ell)exp(i*ell*theta), with L large enough that J_ell<0.
The input F=aP4 is periodic analytic in theta, polynomial in the transverse variables, and zero on both straight walls. The formal solution U=(I+GJ)^(-1)F nevertheless cannot be a jointly holomorphic germ at the origin, even with arbitrary positive radius loss.

The written mechanism is an exact scalar residue recurrence. Its normalized coefficients v_j satisfy

v_j+sum_(s=1)^j (6j-6s+5)_(3s)v_(j-s)/(3s+1)!=j+1,

and a full induction retaining all terms proves

6^j(j!)^3<=(-1)^j v_j<=11^j(j!)^3.

After restoring J, all Fourier summands in the residual at theta=0 have the same sign. Its degree6j+4 coefficient has the lower bound
c A^j(j!)^3/(j+1)^2.
The residual therefore diverges at every positive ray radius. If U were analytic, applying Delta+J and subtracting the analytic source would yield an analytic residual, a contradiction. Reflection gives the same result for alpha=2pi/3.

This rejects only an arbitrary-analytic-data estimate for **this specified projected inverse**. The input has not been shown to belong to the actual curved-wall PDE's reachable forcing range and does not satisfy the remaining Schur compatibility system. It is not a normalized seed, actual fluid field, physical counterpair, or obstruction to every possible projection.

Published findings: **90bdad41ce6af839** (earlier scalar equation), **5b8fcfc0ea663d94** (complete factorial-growth argument), **10203e471807dd90** (precise failed route and remaining coupled problem). No second fact_submit was authorized or made for this new result.

## 4. Sources, computations, and evidence quality

SOURCE_AND_PROBE_LEDGER.md records the exact sources actually read and the two computations. The circular-edge Laplace paper, HAL00490971v2 (8October2010), was read in the carrying Laplace setup and recurrences on pages1–5 and10–14, using the existing PDF and one text extraction. Its elasticity part and appendix were not read. The original author URL failed to open through the web tool. No newer-version/corrigendum check was completed and no theorem from the paper was imported. The read recurrence gives no checked uniform analytic synthesis result for this full operator. The Mandai screen remains only a lead, not a theorem used. Two Matlas searches supplied no applicable carrying result. Empty external_refs is intentional.

Two small scripts ran through **pharos compute DEFAULT** only:

1. max2_round10_complement_probe.py: exact polynomial recurrence over Q(exp(i*pi/3)), three zero-wall inputs,60 iterations, with all wall/kernel identities checked. Numerical coefficient norms were diagnostic only. The finite test alone was inconclusive; no factorial exponent was inferred from it.
2. max2_round10_residue_identity_check.py:21 exact comparisons, j=0,...,20, between the newly derived residue formula and the independent full-polynomial recurrence. All passed. The infinite lower bound rests on the written induction, not this finite check.

Scripts and JSON outputs are preserved both under project computation/ and in round10_synthesis/. One initial relative-path wrapper invocation was rejected before computation; the corrected absolute-path invocation succeeded. No heavy tier or bare mathematical interpreter was used. No computation remains running.

The midrun packet, its actual instructions, current guidance/operator files, and MAIN_10/operator row advice were read. Their advice remained author-exposed and unverified. No independent expert reconstruction or new source theorem is claimed. No helper, Git change, outward message, model/account change, new project, or automatic round was launched.

## 5. Decision and next step

**Continue the correlated synthesis route; do not pursue an unrestricted analytic inverse estimate for the present G.** The first-row derivative cancellation and fixed-order row bound are useful, but they do not control the all-degree coupled system. The new explicit counterexample shows why the complement cannot be detached from the kernel equations on an arbitrary analytic domain.

The next mathematical task should identify the genuinely reachable correlated forcing space in the complete flattened Schur system and test whether its compatibility equations eliminate the factorial residue mechanism, or choose a different projection with a proved analytic coupled inverse. All changing/growing-order resonant kernels must remain. The constant-J harmonic extension supplies a concrete positive model; the arbitrary-input counterexample supplies a concrete negative test.

Before any downstream proof uses the new counterexample or synthesis estimates, submit the appropriate substantial self-contained result under a newly allocated native turn. This round makes no such extra submission and requests no automatic continuation. The accepted formal theorem can already be cited by **fact_id c3b12ad171482057**.

**Turn release:** max2's sole fact_submit turn is fully completed and explicitly **RELEASED TO MAIN** with this natural report. Main may allocate the next turn after its own report/evidence readback. No task remains in flight. General target claims remain OPEN.

