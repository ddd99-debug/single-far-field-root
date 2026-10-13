# D1 result 001: actual source constrains closed flux, not yet vortex periods

Terminal verdict: CHECKPOINT

Independent AUTHOR D1 on the unchanged J-U001. This is a role checkpoint for the main author to synthesize, not a whole-run closeout. N/X/CB/SC remain OPEN. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. Requested gpt-6-astra / ultra; requested priority by inheritance. Effective model, effort, backend, and service tier are UNKNOWN to this author. No descendants or pending owned requests.

## Carrying mathematical outcome

The exact original-plane source can be inserted into the phase-cut calculation. It yields a complex Cauchy-flux identity, with both actual wall sources retained. Making its bulk term positive by testing with conj(U) instead of conj(p) removes the source term. Those two versions cannot be combined into a positive source obstruction.

For one actual field, define W=conj(p)U and C=grad W+2ik d W. For a genuine closed fluid surface bounding T, the full source gives

    integral_boundary(T) C.n
       =integral_{Gamma intersect T} conj(p)q.

The connected complete wall is either wholly inside or wholly outside that surface, so the flux is -F(d) or 0 in FF4. This uses boundary connectedness explicitly. The required vortex cuts are open surfaces; completing them requires genuine fluid chains and counting their mixed fluxes. Closing a mixed-flux surface through a zero of U does not furnish a zero-free homotopy for Im(dU/U).

M8's nonzero discrepancy period also gives an exact necessary pointwise source condition. Somewhere on each selected nonzero-period loop,

    conj(p)S_Gamma q=1+a,  a>0,
    conj(p)s=-(1+a),  hence |s|>1.

This identifies an actual source overshoot that a successful phase argument could exclude. The ordinary radiation identity controls only the integrated source pairing; no estimate excluding this overshoot was found. This is a diagnostic consequence of the prior M8 result, not a newly proved uniqueness subclass.

## Complete derivation locations and dependencies

- FIRST_DERIVATION_001.md: exact source-period equation; own-wall collar winding equals winding of actual q; full scope and first attempted implication.
- DERIVATION_002_WALL_SOURCE_AND_VORTEX_ENDPOINTS.md: the wall PDE does not impose the proposed homogeneous surface phase equation; an exact local logical test confirms the missing normal-current term. The wall Taylor route was then stopped as requested.
- DERIVATION_003_FULL_SOURCE_PHASE_CUT_TEST.md: equations (10)-(13) retain all cut and excision terms; (14) is the actual source overshoot; (15)-(16) give the complete FF4 radiation form and its limited implication.
- DERIVATION_004_SOURCE_SUBSTITUTION_AND_FIRST_GAP.md: full source-kernel substitution into the cut flux, explicit use of connected whole wall, and exact symmetrization showing why phase weights lose the unweighted radiation sign.

The prior M8 text was read in full, including the complete discrepancy-domain, weighted-phase, period, and auxiliary proofs. Its necessary-period result is reused, not recounted as a new finding or accepted by a verdict label. The root's M002 current test was read completely; this role agrees that it is a conserved identity, not a contradiction. Exact input hashes and read scopes are in READ_BINDING_001.json.

## First open arrow

Complete actual two-wall Cauchy/source data -> an exclusion or adequate signed bound for the open vortex-cut contributions, sufficient to contradict the necessary discrepancy period.

A sufficient special realization would exclude the pointwise source overshoot above. The attempted full-source substitutions currently give exact identities with uncontrolled signed terms, not that estimate. Material/boundary connectivity does not fill this gap, and SC was never used to assert that the fluid minus field zeros is simply connected.

## Scope limitations and exact next deduction

The phase-cut Green identity is exact on finite regular truncations; every unresolved excision term remains displayed. No arbitrary-zero-set regularity, finite stratification, absence of hidden fluid, extra symmetry, simple eigenvalue, or uniformly bounded continuation operator is assumed. The density countertests test only proposed algebraic/local implications and are not physical obstacle constructions.

If continuing this branch, use the SAME actual cut kernel K_Sigma in DERIVATION_004 with both complete boundary value and normal relations. Seek a new constrained sign estimate or construct the required completing fluid chains with their flux controlled. A reduction to the old unweighted Green or optical identity is a failed route, not additional source incompatibility. This role has reached that concrete method boundary and is ready for the main author's comparison with other mechanisms.

## Reproduction and runtime evidence

The mathematical computations are explicit differentiation, Green identities, and kernel symmetrization; no numerical certificate or executable experiment is claimed. Each derivation supplies its proof and sign conventions. RECORDS_001.jsonl is append-only local persistence under the explicit no-retry override. TOOL_ERRORS_001.json distinguishes the no-match search outcome from errors and inherited refusals.

The last sampled quota gate was OPEN at 2026-10-13T04:45:42.013213+00:00 with integer remaining_percent=36; this is shared-account evidence, not a D1 usage bill or a threshold observation. T0 remains 2026-10-13T04:16:41Z. No MCP memory/search/verifier retry, public retrieval, new model call, Git/Goal/service/config/account operation, or external write was made. Checksums bind all D1 artifacts except the checksum file itself. No FINAL_READY.json or whole-run terminal state was written.
