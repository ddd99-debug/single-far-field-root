# N gate interface selection

Recorded during the 2026-10-10 source-bridge gate. Status: unverified working notes; no submission permission.

Selected endpoint: (N4b), normalized spherical-harmonic block decay, rather than H^-1 membership. For fixed arbitrary k>0 and d in S^2, and every original legal strictly nested CB pair, retain the complete complex Dirichlet eigenspace E_C on Omega=D_+ minus closure(D_-). The candidate K_CPP,b is: for every v in E_C whose finite-order flux L_v satisfies L_v(conjugate(R) R)>=0 for every sphere polynomial R with R(d)=0, the block A_l(v)=sum_m |L_v(Y_lm)|^2 obeys A_l(v)/(2l+1) -> 0. No source matching is assumed in this candidate. No equivalence with the H^-1 alternative is claimed.

Probe: reconstruct finite-order transfer and FF4 flux constants, then expose self-wall and cross-wall layer terms with material-outward normals. Seek a second-wall estimate which actually removes the angular atom tail. The pre-existing shell representation, equality of the two wall fluxes and fixed-order smoothing by a positive gap do not count as a new mechanism.

Required exact reads: actual fact_get with full proofs completed for 4438cebb4584682f and 2abf707933a28273; full successful MCP responses saved alongside these notes. The former prevents inferring no-atom from conditional positivity or C0 continuity; the latter preserves eta_d in the real-frequency kernel and blocks projection-based strict source transfer.

First unresolved issue at this checkpoint: whether the second complete zero wall cancels any high-order self-wall or cross-wall component in a way uniform in harmonic degree. No such bound has yet been obtained.

Fixed finite gate ends 2026-10-10T21:04:51.210Z; target report before 20:45Z. No helper, fact_submit, physical counterpair construction, or automatic further round is authorized.
