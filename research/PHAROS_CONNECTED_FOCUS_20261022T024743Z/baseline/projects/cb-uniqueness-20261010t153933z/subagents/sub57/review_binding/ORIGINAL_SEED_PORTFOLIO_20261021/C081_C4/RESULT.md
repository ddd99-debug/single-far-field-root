# C081 C4 result

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded support, configured gpt-6-astra/ultra; backend identity UNVERIFIED. No descendants, model sessions, verifier, Git, Goal, service changes, installations, or edits outside tasks/C4 were performed (native memory calls used the authorized shared memory store). Original alternatives A and B remain UNRESOLVED.

## Outcome

The new executed diagnostic is a nonsymmetric analytic solid-torus direct problem with exactly the original incident type, tested by outgoing interior-source approximations. It supplies a specific candidate for nontrivial winding of the physical BOUNDARY NORMAL TRACE and a pair of candidate isolated zeros of that trace. It does not supply an actual zero wall, a near-root of the full two-wall matching problem, an exact physical normal-zero certificate, or a same-data obstacle pair.

The exact geometry, original-k/d transformation, complete source fields, conditional winding-transfer proof, and all scope limitations are in PROOF.md. The exact candidate statement and next certificate are in EXACT_NEXT_TEST.md.

## Strongest executed data

Normalized geometry: R=3,a=4/5,epsilon=3/20,
 h=1+(3/20)[sin(phi)+(37/100)sin(2phi+theta)+(23/100)cos(3phi-2theta)].
Incidence exp(i x dot (sin(7/10),0,cos(7/10))), coefficient one. Rotate/scale the geometry as proved in PROOF.md to the original fixed k,d.

The complete80x24 interior-source field has1920 source points, all strictly inside that exact torus, and every coefficient is saved in fine80.json. Its scattered part is exactly outgoing and homogeneous on the complete exterior. Its WHOLE Dirichlet boundary condition is not exact.

- Shifted-grid boundary residual:3.73985848947373e-5. This is NOT a certified whole-wall supremum.
- On the exact longitude theta=51/32,1025 samples give winding+1, minimum modulus0.012743555768507341, largest phase step0.38394772004680894.
- An independent64x20 solve with source-radius fraction.3 (instead of.4) has shifted-grid residual0.00012815000568685506 and the same sampled winding, minimum0.012748564170524957.
- Maximum difference of their normal traces on those1025 samples is0.00046856709540424356. This agreement is not a bound for the true physical error.
- Two roots of the finite-source normal trace stabilize near
  (phi,theta)=(0.8780975424353165,1.5645721001745063)
  and(5.519782105989509,1.6195631181748615).
  Finite-difference Jacobian determinants are approximately-.35273628 and+.38584918. They are auxiliary floating-point roots, not proved zeros of the actual physical normal derivative.

All actual sources, logs, fine/coarse results, rejected outputs, and Newton histories remain. Coarse high-winding readings with large off-grid residuals were rejected, including unstable large-deformation runs. The first NumPy import failure is preserved; a standard-library-only implementation completed the work without installation.

## Exact first unsupported implication

Let V_N be the saved finite-source field, r_N its COMPLETE wall residual, E_D the actual outgoing exterior Dirichlet solution operator, and q_N=partial_nu V_N. Then

 U_D=V_N+E_D[-r_N],
 q_D=q_N+Lambda_D[-r_N],  Lambda_D=partial_nu E_D.

To transfer the candidate winding one must establish on the WHOLE loop gamma

 ||Lambda_D[-r_N]||_(C0(gamma)) < min_gamma |q_N|,

with certified residual, loop coverage, and roundoff. This complete operator/trace bound is NOT established. Neither a tiny collocation residual nor refinement agreement implies it.

A candidate actual q zero can instead be tested by a validated correction bound on a small surrounding parameter rectangle and nonzero degree there. This also remains unproved.

## Hostile interpretation

Different longitude degrees at two theta values would force boundary-normal critical zeros between them if the physical values were certified. That would obstruct the simple toroidal doublet whose normal trace is nowhere zero; it would NOT create the second wall. The stronger proposed restriction for physical q that is nonzero on the entire torus remains unproved and is not refuted by this diagnostic.

Generic physical vortex existence is already present in phase013. This report neither reclaims it nor treats a boundary-normal numerical candidate as terminal progress. The independent phase-lift argument was a duplicate of phase013, and the Hadamard/Riesz spectral repair was a duplicate of phase064. Both were disclosed and preserved in FAILED_ATTEMPTS.md rather than promoted.

## Original first open arrow

Realize or exclude a second distinct admissible COMPLETE zero boundary for one ACTUAL prescribed-unit-plane field with legitimate outgoing continuation on both complete exteriors. This bounded work does not close that arrow.

## Files

PROOF.md: exact derivations, geometry and scope.
EXACT_NEXT_TEST.md: unproved precise physical normal-winding candidate.
FAILED_ATTEMPTS.md: complete failed/deduplicated attempts.
torus_final_refine_summary.json and depth_comparison.json: strongest summarized outputs.
fine80.json and depth30.json: complete source coefficients and sampled normal traces.
fine80_qzeros.json and torus_candidate_qzeros.json: auxiliary zero searches with iteration histories.
SEARCH_RAW.json: actual native theorem-search and web results; no external paper theorem imported as a premise.
STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, CHECKSUMS.sha256: bounded-lane state and hashes.

No verifier request or acceptance is claimed.
