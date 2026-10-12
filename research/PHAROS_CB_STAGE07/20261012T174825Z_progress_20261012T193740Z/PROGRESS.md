# Stage07 heartbeat 19:27 — new geometric source comparisons

Actual reading/control: 2026-10-12 19:27--19:37 UTC. Same activation
20261012T174825Z; T0=17:48:25.925401 UTC, hard stop=21:48:25.925401 UTC
(Beijing October13 05:48:25.925401). Goal active, original main and the
existing A30/B30 authors running. No duplicate assignment or submission.
This is an incremental mathematical archive, not a filesystem mirror.

## Actual mathematical changes

### A30: full resonant forcing, full mixed source, then a different test

The complete new body is
[FULL_ANISOTROPIC_SOURCE_COMPARISON.md](stage/results/max2/round30/FULL_ANISOTROPIC_SOURCE_COMPARISON.md).
It is AUTHOR / UNVERIFIED, not an accepted fact.

The geometric test D_Z U=Z.grad U-ik(Z.d)U preserves the original unit-plane
source. On the full filled difference domain O1, including hidden fluid,
the manuscript derives

    ||Pi_fill [Delta+k^2,D_Z]U1|| >= P_test(s)/||U1||_L2(O1)>0.

The projection is onto the ENTIRE Dirichlet kernel. Its matrix has full
column rank on the real joint-field space. A zero-wall pseudoinverse repair
cannot discard this forcing. Equal-and-opposite actual common-fluid costs
are computed explicitly; changing the extension still does not change L_j.

For the radial geometric test, the full pairing with the original derivative
v=(d.grad-ik)U, not just the self correction, has cap-scale order s^(2q).
Its ratio to local pressure of order s^(2q+3) grows as s^(-3), after a lawful
angular localization for every fixed d. This is an evaluated limitation of
that particular test, not a refutation of the desired global estimate.

A different, incident-orthogonal test Z=h0[nu-(d.nu)d] keeps all mixed terms
and reduces its full source cost to

    I_perp=kP_perp+O(s^(2q+4)),    P_perp asymptotic to c s^(2q+3), c>0.

The leading coefficient is one; the signed next term must be calculated.

### Main: actual first signed term, and the finite-family pressure bound

[MAIN_01_COMPACT_RELATIVE_SOURCE.md](stage/math-main/MAIN_01_COMPACT_RELATIVE_SOURCE.md)
now contains Sections9--11 beyond the preceding snapshot; all are
AUTHOR / UNVERIFIED. Section9 explicitly limits a finite source-jet escape
argument: excluding nearby virtual directions does not exclude the original
fixed direction. Section10 pays a finite-family pressure filtration and a
full-resonance forcing lower bound, with its analytic entrance identified;
it supplies no upper bound for the negative global load.

Main's new Section11 computes, for the same actual least jet,

    I_perp-kP_perp
       =4 tau epsilon j0 J1(q) B_r(d) s^(2q+4)+O(s^(2q+5)),
    B_r(d)=pi r f_r sin(r varphi) for r=1,2,3; B_r(d)=0 for r>=4.

The manuscript prints f1,f2,f3 and derives the extra radial jet needed for
this coefficient. It keeps later resonant amplitudes in the higher remainder.
The sign depends on the SAME actual source-selected j0, not on freely chosen
coefficients. No uniform favorable sign or global conclusion is claimed.

### Exposed controller derivation: a candidate strict local gain

[OPS_MATH_1927_WEIGHTED_NORMAL_TEST.md](stage/control/OPS_MATH_1927_WEIGHTED_NORMAL_TEST.md)
gives a further explicit test, with auxiliary 0<epsilon_test<1/2 distinct from
the wall parameter:

    lambda(delta)=1+epsilon_test(1-delta^2),
    Z=h0[nu-lambda(delta)delta d],   delta=d.nu,
    I/(kP_e) -> 1-epsilon_test g0/p0 in (0,1).

Both positive integrals p0,g0 and the exact full source identity are printed.
Gauge terms are retained because Z.d is now nonzero. This is a conditional
AUTHOR / UNVERIFIED derivation using A30's exposed local metric/jet inputs;
the actual leading ODE interface was checked against accepted652aba's
statement(11), proof PartA(18)--(19) and PartG(7). It is not a native-accepted
new theorem. At19:35 the notice was delivered to the original main, whose
terminal then showed that it read this note. No new author was launched.

The gain concerns LOCAL pressure, not Fwd. The full resonant projection,
opposite interface, unchanged remaining wall and complete exterior load
remain to be paid. It must not be relabelled as the global theta<1 target.

### B30: the first noncommuting source return is fully evaluated

[NONCOMMUTING_SOURCE_COMPARISON.md](stage/results/max/round30/NONCOMMUTING_SOURCE_COMPARISON.md)
is AUTHOR / UNVERIFIED. It constructs the actual outgoing field

    v2=(ik-d.grad)K^2U-ik|a cross d|^2 p,

and prints both complete original-wall traces, retaining curvature,
tangential derivatives and all plane terms. The U pairing is evaluated as

    Re integral_Gamma ((ik-d.grad)K^2U) bar(q)
       =-beta k integral_S2(1-d.omega)|K_S F|^2+Q_t/2.

The apparently useful returned plane-source term cancels exactly with the
corresponding optical-force component. This specific pairing supplies no
independent strictly favorable remainder. Existing B30 continues the other
whole source/torque pairings and the complete geometric adjoint cost.

## Acceptance and exact dependencies

**No new accepted fact since the preceding heartbeat.** The24 entry facts
are unchanged and unrevoked, and edce6d1507222d53 remains the only Stage07
accepted addition so far (total25). This is a status check, not a progress
metric. The latest verifier run remains the terminal B29 run; A30/B30 have
no authorized fact_submit in flight. No formal whole review was started for
these ongoing incomplete bodies.

The actual prior acceptance binding is fixed at
[FACT_BINDING_EDCE_HEARTBEAT_MAIN.json](https://github.com/ddd99-debug/single-far-field-root/blob/cbfda06ae15346a61bdd73a33c6c8d1d71f571c6/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T191319Z/stage/control/FACT_BINDING_EDCE_HEARTBEAT_MAIN.json).
It records native accepted/correct/nonemptyID, no write error, exact statement
and proof strings, source finding, graph and complete verifier-log binding.
The accepted body and complete log remain fixed in the preceding
[proof snapshot](https://github.com/ddd99-debug/single-far-field-root/tree/5f0e89538c7a122313d9833c7f8205aebd800af6/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T190546Z/stage/results/max/round29).

| Object | Actual bearing input | Scope/status |
|---|---|---|
| A30 geometric/current comparison |8648267cb5989c98; edce6d1507222d53; internally reconstructed finite joint/filled space|Accepted premises only at printed scopes; new comparison unverified|
| Actual least-degree ODE used in A/main/ops |24e75b775030b033 physical entrance;652aba28e912217b exact residual and leading row|Older forcing is zero only at the actual least occupied degree; later sources and kernels remain|
| Main finite-family pressure filtration |Same original finite joint space, analytic own-wall regularity, all filled resonances|New author derivation; no arbitrary-state bounded propagation or general CB claim|
| Ops weighted-normal local gain |A30 complete Green/metric/jet formulas exposed; above accepted leading row|Conditional candidate, not accepted; local pressure is not Fwd|
| B30 complete K^2 source pairing |Accepted edce6d1507222d53 full translation/rotation/source identities|New full pairing is author-unverified; plane/curvature/remaining wall kept|

See also [BASELINE_USE.md](BASELINE_USE.md),
[SOURCE_COVERAGE.json](SOURCE_COVERAGE.json) and
[MANIFEST.json](MANIFEST.json) for exact object/version/dependency references.
Unchanged accepted and historical bodies are referenced, not republished as
new findings. Local graph identity alone never grants a new claim acceptance.

## First missing global step and actual continuation

The complete negative-part route still needs an INDEPENDENT estimate on the
same physical coefficients c_p:

    N_j <= E_s/2+E_D/k,

which, together with the full anisotropic comparison, would imply
L_j>=-C-E_D/k, with 0<E_D/k<Fwd. Equivalently another fully paid actual-source
contradiction is needed. None of the local pressure costs, finite-family
reductions, or source-return cancellations currently proves this inequality.

The80-minute content/method decision is present. Main is actively deriving
and comparing, A30 and B30 continue their existing assignments, the fourth
model slot is free and no verifier is active. Goal is active and the original
deadline watchdog is alive. The weighted-normal alternative has been handed
to and read by original main for use within that work. No reset, extra main,
duplicate fact submission, early stop or next stage was created.

General N, X, CB and SC uniqueness are each **OPEN**. Every exact-collar result
retains its own analytic/cosine/slopes/lower jets/actual-fluid hypotheses;
no local model has been promoted to general geometry. At19:37 UTC about
2h11m remained to the original stop. Publication time does not extend it.
