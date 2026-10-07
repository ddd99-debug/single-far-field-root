# Immutable nonlinear proof revision ledger

Terminal verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Original problem remains UNRESOLVED.

| Module | Version | SHA256 | Status and byte change |
| --- | --- | --- | --- |
| D rate barrier | 1 | 7e21de84175a94f136bbcbb5adcc0d73ea0bf247ff56678b11f3ecaf4758a3ec | Preserved; reviewers requested an explicit material/Eulerian bridge. |
| D rate barrier | 2 | 39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff | Current selected D; adds the actual derivative bridge and fixed-outer identification in section3. |
| E actual contraction | 1 | 8c95be452afb8d7e8dfa5363c9de89700b88e402c3e83c03d06e787cb0d09d07 | Preserved initial complete author proof. |
| E actual contraction | 2 | 6389487ffdfca2551a904e10e81d0d64083a0a88c4cd69c1f76186e116be42c3 | Preserved; cites D_V2 and repeats material/Eulerian identification. |
| E actual contraction | 3 | 5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3 | Current selected E; conditional iteration discussion now explicitly requires an admissible C-infinity limiting pair. Main finite-step theorem unchanged. |

The V3 scope correction follows ANALYSIS's observation that C^(m,α) convergence of smooth iterates alone need not preserve C-infinity regularity. No wider finite-regularity barrier theorem is asserted. The actual far-field map is continuous by the proved chart analyticity, so an admissible smooth limit with residual tending to zero would be an actual same-data pair, precisely within D's stated scope.

`NONLINEAR_V2_RESULT.md`, `NONLINEAR_V2_STATE_DELTA.json`, `NONLINEAR_V2_DEPENDENCY_GRAPH.mmd`, and `NONLINEAR_V2_CHECKSUMS.sha256` are immutable snapshots of the V2 state. This ledger and the V3 state/checksum files select D_V2 and E_V3 without overwriting those historical snapshots. All proof versions are author material pending completion of the independent review pipeline; no root adjudication or service-verification verdict is manufactured here.

The exact finite algebra script and log support both selected versions unchanged. No numerical PDE certificate is claimed. The first open original physical arrow remains controlled continuation of actual full-residual corrections, with admissible limits and eventual coefficient-one pure-plane incidence; neither D nor E supplies it.
