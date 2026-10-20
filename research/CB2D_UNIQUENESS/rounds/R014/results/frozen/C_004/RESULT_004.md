# CB2D-R014 / C004 — fixed 2/6 full-range result

Terminal verdict: **CHECKPOINT**. Research grade: **D**.
MODE=TERMINAL_DUAL_TRACK; RH_MODE=RETHLAS_ONLY.
This is the continuing C author. The original coefficient-one plane,
fixed \(k,d\), and deadline 2026-10-20T21:03:52Z are unchanged.
This stage does not close R014.
Proof checkpoint clock: 2026-10-20T17:32:22Z, before the original deadline.

The requested whole-operator estimate is obtained on the author side:

\[
 \|h\|_2\le1.86\|\mathcal Lh\|_2<2\|\mathcal Lh\|_2
 \qquad(0\ne h\in L^2_{\rm even}(\mathbb S^1;\mathbb R)).
\]

The exact integer interval calculation gives the sharper bound
1.859850. It checks a finite Laurent left parametrix and the complete
low-row physical operator, including the finite-block cross-column
error and all infinite source/transfer tails:

\[
 \|S\|<1.343039,\qquad
 \|S\mathcal L-I\|<0.277878.
\]

The full transfer is retained; it is not replaced by its principal
symbol. The useful analytic estimate is
\[
 |m_{n+1}-m_n|<24/[n(n-1)]\quad(n\ge21),
\]
used after cancelling the full source symbol. The rigorous unfactored
comparison gave a sufficient bound above 25175 and failed. The earlier
99130 heuristic estimate is separately preserved and does not carry proof.

Combining the new bound with the frozen C003 actual-RHS certificate
\(\|f\|<800\), \(|\langle w,f\rangle|>71\),
\(\|\mathcal L^*w\|<1/32\), \(\|w\|<1\), proves

\[
 f\notin{\rm ran}\mathcal L,\qquad
 \inf_{h\ {\rm real}}\|f-\mathcal Lh\|_2\ge39200/1693>23.15.
\]

The left inverse \(G=(S\mathcal L)^{-1}S\) also gives an exact
adjoint vector \(v=w-G^*\mathcal L^*w\), with
\(\mathcal L^*v=0\), \(\|v-w\|<93/1600\), and
\(\langle v,f\rangle<-24.5\). Its defining Neumann series has an
explicit geometric tail. The simpler direct contradiction already
gives the weaker gap \(336/17\); both derivations are retained.

Here range means the full real \(L^2\) operator, and the residual norm
is the explicitly desmoothed phase norm. Parity reduces any putative
general real solution to its even part. Consequently the complete
two-actual-field equation
\[
 -[H_n(6)/H_n(2)](hq_2)_n+(gq_6)_n=-T_n
 \quad(n\in\mathbb Z)
\]
has no real \(L^2\) solution pair at this nonroot seed, regardless of
control size. No division by \(q_6\), annular determinant, or resonance
kernel is used.

**Decision: DROP this exact \(2/6\) seed as a full Newton launch.**

C003's first unpaid coercivity line is discharged by this author
certificate. Fresh nonauthor reconstruction is still pending; neither
the coordinator's symbol review nor P's C002 reconstruction is assumed
accepted. The new bound is independent of the numerical winding
certificate, though coordinator010 supplied the matched symbol structure.

The first unsupported next arrow is
“linear unsolvability at this nonroot pair implies a nonlinear
original-plane no-go.” No such implication is claimed. There is no
nonlinear remainder estimate, new common field, second legal same-data
member, smooth limit, or positive-difference/source-placement endpoint.
All future graph terms \(tT_s\) and
\(a_--a_+=-r-\mathcal B(g\Lambda T+tT_s)\) remain necessary.

**U/B/N/P: not obtained. Second legal member: no.**
General N2/X2/X0/M and historical FINITE_FIBER statuses are unchanged.
No whole-problem verifier or Lean submission occurred.

The proof is [PERSONAL_RANGE_ATTACK_004.md](PERSONAL_RANGE_ATTACK_004.md).
The carrying executable is `range_certificate_004.cjs`; its complete
final raw return is `range_certificate_final_run_004.log`.
`READ_LEDGER_004.md`, `STATE_DELTA_004.json`,
`DEPENDENCY_GRAPH_004.mmd`, and `CHECKSUMS_004.sha256` bind the scope,
dependencies, exact rational inputs, and source code.
All 001/002/003 artifacts are checked against their frozen manifests.
