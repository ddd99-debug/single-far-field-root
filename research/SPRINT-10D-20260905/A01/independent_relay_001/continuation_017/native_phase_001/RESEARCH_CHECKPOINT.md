# C017 research checkpoint

**Terminal verdict: CHECKPOINT. Original problem: UNRESOLVED.**

RH_MODE=RETHLAS_ONLY; exposure FRESH_CONTEXT_POST_REVEAL_REASSESSMENT.
The original fixed k,d, coefficient-one incident plane wave, smooth whole-boundary condition, connected exteriors, and full complex far fields are unchanged.

The run investigated the general physical gap directly. It did not select a finite-source or restricted obstacle class as the target.

The strongest exact findings of this run are:

- A filled-mismatch construction handles crossing, tangent, nonnested and disconnected obstacles without continuing through unavailable domains. An unequal pair would yield a nonempty bounded region carrying two independent real Dirichlet eigenfunctions at k². This reconstructs established machinery; multiplicity is unrestricted, so it is not a contradiction.
- Physical zero extensions give T_j=p_d−S q_j and S q_j=p_d throughout D_j. Equality of far fields yields a compact nonradiating difference w with (Δ+k²)w=q_1δ_{∂D_1}−q_2δ_{∂D_2}. This keeps all original physical conditions.
- Time reversal supplies one additional shared illumination, but applying it twice returns exactly to the original. This procedure cannot create infinitely many independent fields.
- A fresh exact source-class counterattack gives compact nonradiating fields with forcing only on smooth spherical sheets and energies exactly −8πk and +8πk, at the same k and outer radius. Thus compactness, surface support and radiation cancellation do not give coercivity. These sources do not meet the simultaneous physical reproduction conditions and are not counterpairs.

Other serious failed attempts are preserved: complex weighted comparison loses positivity; amplitude has the wrong supersolution sign; vortices invalidate phase-lift/current shortcuts; stress/virial identities give no contradiction; rational crossings survive local exact tests; reciprocity, unitarity and far-field analyticity alone do not determine an operator from one column.

**Exactly one first open arrow**

For arbitrary admissible D_1,D_2, prove that the simultaneous conditions

    S_{∂D_j}q_j=p_d throughout D_j  (j=1,2),
    (q_1δ_{∂D_1}−q_2δ_{∂D_2})̂(kω)=0 for all ω∈S²

force D_1=D_2.

No proof of this implication or admissible physical counterpair was obtained. Its absence is not evidence that uniqueness is false.

**Concrete next mathematical action:** derive and test an identity using both interior reproduction conditions that forces the compact difference to have zero Cauchy data on an accessible mismatch sheet. It must retain one-sided terms at crossings and cannot reduce to the already-refuted source-energy sign or two-field time-reversal closure. An exact construction satisfying the displayed conditions would instead provide a route to B.

The working [blueprint](blueprint.md) contains the original statement in full at its end and marks its proof unfinished. The [lead research](general_physical_20260912/LEAD_RESEARCH.md), [exact surface-source test](general_physical_20260912/EXACT_SURFACE_ENERGY.md), and both support reports preserve detailed proofs, failed routes, source checks and actual computation logs.

No incomplete original proof was submitted to the native verifier. No scoped verifier run or verified blueprint is claimed. Exact arithmetic checks passed; they are not proof-verification verdicts. A support sign error was corrected, with its rejected report and append-only memory correction retained. All work stayed in the isolated workspace; no Git publication, branch change, installation, server operation, Device B contact or Goal operation occurred.

