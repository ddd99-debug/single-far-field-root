# Stage07 heartbeat 19:27 — final read of the frozen mathematical increment

Same activation, T0=2026-10-12T17:48:25.925401Z, absolute stop=
2026-10-12T21:48:25.925401Z (Beijing October13 05:48:25.925401).
This small follow-up records the completed passages which arrived while
the first snapshot was frozen. It does not start or extend any research.

## Fixed mathematical objects

- [A30 complete anisotropic source comparison, through Section17](https://github.com/ddd99-debug/single-far-field-root/blob/5506b6e75a020b20b7c5343d86978b2d61301035/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T193740Z/stage/results/max2/round30/FULL_ANISOTROPIC_SOURCE_COMPARISON.md): 47340 bytes, SHA256 `23f4fbcc8ef38ebba6950b91a749cb3c698f68f4b92c90f5d8153c6143e2558a`.
- [B30 complete noncommuting source/hidden-fluid comparison, through Section9](https://github.com/ddd99-debug/single-far-field-root/blob/5506b6e75a020b20b7c5343d86978b2d61301035/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T193740Z/stage/results/max/round30/NONCOMMUTING_SOURCE_COMPARISON.md): 28449 bytes, SHA256 `0a03d204dbd8b050b77af61f1855e36d24f7359dc581eda5bc37288a15e2d5e3`.
- [Exposed weighted-normal derivation](https://github.com/ddd99-debug/single-far-field-root/blob/5506b6e75a020b20b7c5343d86978b2d61301035/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T193740Z/stage/control/OPS_MATH_1927_WEIGHTED_NORMAL_TEST.md), with the exact gauge/mixed/source terms and scope limits.
- [Main's completed mathematical body, including the new Section12](stage/math-main/MAIN_01_COMPACT_RELATIVE_SOURCE.md), frozen in this increment. Prior Sections1--11 were fixed in the first payload. Section12 checks the exposed test and pays a stronger leading-state bound.

All new mathematics listed here is **AUTHOR / UNVERIFIED**. Original main's
check is exposed synthesis, not a blind independent review or native acceptance.

The first payload's21 paths passed authenticated fixed-commit byte, SHA256,
Gitblob and path comparison; its
[readback receipt](https://github.com/ddd99-debug/single-far-field-root/tree/5855f0ed5f2af9f5d6301a8ebb58b4bec19b14ff/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T193922Z)
was itself committed and all4 receipt paths read back. The present increment
has its own manifest and subsequent readback receipt.

## What was actually derived

**A/main local source cost.** A30 explicitly computes the full resonant
projection, the opposite interface and the complete mixed forcing. Its
radial geometric test has cap-scale cost; its incident-orthogonal test has
pressure-scale cost with leading coefficient one. A30 Section16 and main
Section11 then calculate the first signed correction, including the actual
later-jet remainder and its zeros for r>=4 and for axial incidence.

The exposed weighted-normal alternative is now checked by the ORIGINAL main:

    lambda(delta)=1+e(1-delta^2), 0<e<1/2,
    Z=h0[nu-lambda(delta)delta d],
    I=Im integral_G2 conjugate((d.grad-ik)U+D_ZU)[Delta+k^2,D_Z]U,
    I/(kP_e) -> 1-e*g0/p0.

It retains the nonzero Z.d gauge, all commutator derivatives, opposite
common-fluid costs and full filled resonance. On the ACTUAL least-degree
ODE, Q=A exp(im theta)+B exp(-im theta), m a positive integer. Main Section12
evaluates the Fourier coefficients of n_d^2(1-n_d^2) and obtains

    g0 >= (133/2368)||Q||^2 > ||Q||^2/20,
    0<p0<=||Q||^2,
    (1-2e)/(1-e) <= theta_local <= 1-e/20 <1,
    I <= (1-e/40) kP_e

for sufficiently small s for each SAME fixed actual field. The proof does
not claim a uniform radius over original geometries or later seed arrays.
This is a candidate strict LOCAL complete-source cost comparison. It does
not turn P_e into Fwd, decrease extension-invariant L_j, or prove uniqueness.

**B full original-wall/angular source.** B30's completed Sections4--8 go
beyond the initial source-return cancellation: they retain all Cauchy traces
for U, vD and vK, the geometric DtN adjoint and the actual opposite wall.
With H=K_S F and I_w=integral_S2(1-d.omega)|H|^2, it derives

    I_w = H_21-C_21,
    |H_21| <= alpha_1 sqrt(I_w) T_1(W),
    |C_21| <= M_21 ||q2||_L2 alpha_1 sqrt(I_w),
    sqrt(I_w) <= alpha_1[T_1(W)+M_21||q2||_L2].

Here W is the actual compact relative zero-extended field, including
U1-U2 on bounded common fluid. T_1(W) is an explicit tubular H1 trace
bound. M_21 is the full cross-wall layer Schur bound, including intersecting
walls. alpha_1 is bounded by printed geometric moments and the full exterior
DtN H1-to-L2 constant; no interior nonresonance, starshape or nontrapping
assumption is inserted. The manuscript also retains the corresponding
whole remaining-wall torque/current estimate.

These are finite source estimates, not a strict contraction. If H_21=0,
the exact relation is C_21=-I_w, not zero. The same-source one-wall check
therefore prevents a false contraction based only on adjoint positivity;
it does not refute a genuinely distinct-two-wall estimate.

## Dependencies and actual acceptance

| New object | Bearing input | Status and exact limit |
|---|---|---|
| A30 and main weighted-normal comparison |8648267cb5989c98 actual exact-cosine collar;24e75b775030b033 analytic physical entrance;652aba28e912217b actual least row;edce6d1507222d53 complete source currents|New object unverified; all original lower-jet/slope/metric/fluid conditions retained|
| Main uniform leading ratio |Accepted least-degree ODE, explicit two-mode Fourier computation in Section12|Uniform leading coefficient only; field-dependent small-radius threshold; no arbitrary angular input|
| B30 full source/hidden-fluid estimates |edce6d1507222d53 full source/rotation identities; explicit exterior DtN theorem quoted with its original proof interface in B30 Section8|Whole B30 unverified; response constants finite, not proved small|
| Global source consumer |Full L, original plane, original walls, hidden fluid, resonances|Still OPEN; no local-to-global transfer asserted|

**No new accepted fact this heartbeat.** The actual graph check keeps all24
entry facts and edce6d1507222d53 unchanged/unrevoked (25 total). The latter's
[actual native terminal binding](https://github.com/ddd99-debug/single-far-field-root/blob/cbfda06ae15346a61bdd73a33c6c8d1d71f571c6/research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T191319Z/stage/control/FACT_BINDING_EDCE_HEARTBEAT_MAIN.json)
is inherited; no new acceptance is inferred from main's agreement or a gm
proof_attempt. See [BASELINE_USE.md](BASELINE_USE.md),
[ACTUAL_STATE.json](ACTUAL_STATE.json), [MANIFEST.json](MANIFEST.json) and
[SOURCE_COVERAGE.json](SOURCE_COVERAGE.json) for the incremental bindings.

## First missing steps and actual continuation

A still needs to transfer any local gain into an independent bound for the
ENTIRE original remainder. For the current negative-part route this is

    N_j <= E_s/2+E_D/k,

on the same actual source vector, with all outside-wall/volume/hidden-fluid
terms paid. B's corresponding first missing strict comparison is, for example,
|H_21|+|C_21| <= theta I_w with theta<1, or a valid signed alternative.
The finite constants just derived do not prove that inequality.

The actual original main read the exposed new test and wrote its Section12
check; the latest worker status and queue are captured in this increment.
B30 naturally reached its existing round limit, while A30 was still working
at the19:39 read. Only original main may decide their existing-stage follow-up.
No extra author, helper, model review, duplicate submission or changed budget
was created by this heartbeat. The80-minute method adjustment is recorded;
unfinished global steps remain research targets, not early-stop conditions.

General N/X/CB/SC uniqueness each remains **OPEN**. Same hard stop Beijing
05:48:25.925401; approximately2h07m remained at19:41UTC. Actual publication
and readback timestamps are separate and do not extend that deadline.
