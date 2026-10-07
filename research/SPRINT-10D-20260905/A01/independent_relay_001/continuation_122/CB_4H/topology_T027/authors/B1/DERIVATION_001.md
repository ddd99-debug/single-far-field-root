# B1 independent initial device and equations — 001

Saved 2026-10-07, before reading any C122 peer output. Author B1; requested gpt-6-astra/max, backend UNKNOWN, no descendants. RH_MODE=RETHLAS_ONLY. This is an author derivation, not a reviewed result.

## Exact object selected for continued work

Fix the original k,d,p(x)=exp(ik d.x), coefficient one. After a rigid coordinate rotation only, take d=e_z; no amplitude change. The selected device is a thickened planar theta graph with a central junction and two peripheral return arms. It is a single finite positive-thickness solid of genus two, not separate central and peripheral obstacles joined in a limiting argument. Every junction, arm and smooth cap belongs to the material at the start. The fluid passes through both handles and around the entire solid. A reference smooth regular neighborhood D0 of the graph is chosen first; its radius is a fixed positive number below the embedded-graph separation scale. The two candidates are real normal deformations D_1,D_2 of the WHOLE boundary of this same device. There is no agreement requirement on any open patch. Detailed coordinates and topology payment follow in 002.

The physical mechanism to test is return-arm feedback driven only by p: the two return arms may develop different phases; their feedback on the central junction might cancel the complete exterior change. This is a hypothesis to test, not an independently prescribed two-port load. The material is bounded; no infinite-waveguide or zero-thickness graph limit is taken.

Let Gamma_j=boundary D_j, normal nu_j material-outward, and q_j=partial_nu_j U_j from its own fluid. On G_j=R^3\closure(D_j), (Delta+k^2)U_j=0, U_j=0 on ALL Gamma_j, U_j=p+s_j, only s_j outgoing. For a fixed containing sphere Sigma, the only matching residual is R=Tr_Sigma(U_1-U_2) in H^(1/2)(Sigma;C). All angular modes are retained.

## First nonautomatic deduction: exact cancellation cannot start as a dark physical shape mode

Consider the same symmetric reference device D0 for both sides and a differentiable family of real whole-wall normal displacements h_1,h_2. Write q=partial_nu U_D0[p]. The Eulerian first variation v of U_1-U_2 is the unique outgoing exterior Helmholtz solution with

    v|Gamma0 = -(h_1-h_2) q.

If Tr_Sigma v=0, outgoing exterior uniqueness implies v=0 outside Sigma, then unique continuation implies v=0 on G0. Thus (h_1-h_2)q=0 on Gamma0. On no nonempty open wall patch can q vanish identically: U=q=0 there, so zero extension across that patch solves Helmholtz distributionally, interior unique continuation gives U=0 on G0, contradicting its coefficient-one incident wave and outgoing scattered part. Since h_1-h_2 is continuous, any nonzero value gives an open patch on which it is nonzero, forcing q=0 there. Hence h_1=h_2.

Consequently, exact anti-phase cancellation of central and peripheral shape responses is impossible to first order at the diagonal unless the two physical normal motions agree everywhere. A finite complex coefficient cancellation in a reduced circuit is not a physical real shape kernel. This proves no bounded inverse or finite-amplitude uniqueness, and says nothing yet about distinct nonnested finite devices.

Dependencies to source-check: outgoing exterior uniqueness; interior unique continuation for Helmholtz; the genuine real shape-derivative boundary condition. A direct finite-difference boundary derivation of the last condition will be included. This calculation itself was independent of project predecessor claims.

## First open arrow

Construct a finite, nondiagonal return-arm feedback state for this same whole theta-graph device that matches the full original-p response on Sigma. The linear dark-mode route above cannot supply that state. No near-root, inverse, degree or numerical evidence is asserted.

## Immediate-conclusion record

Claim B1-IC001/v1 is the conditional infinitesimal injectivity statement just proved. Confidence is author-level, not verification. It is not a CB terminal result. The proposed implication from this injectivity to nonlinear/local uniqueness is fragile and is NOT used; a compact injective derivative need not have a usable inverse in these norms.

## Runtime and exposure

Read in full: current USER_TASK.md, USER_AUTHORIZATION.md, BOUNDARY_C122.json, OBJECT_AND_SCOPE.md; local immediate-conclusions, counterexample and search skills. Read exact alias metadata in INPUT_MANIFEST_C107.json and a targeted C122 manifest projection. No current peers read. No denied MCP memory/search/fresh endpoint called; local files are ordinary records, not actual MCP memory. Public query count at this save: zero. One harmless directory listing reported B1 output directory absent; it was then created within the authorized owned directory.
