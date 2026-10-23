# R18 regularity source advice

ADVICE_ONLY — speculative helper sub67 — 2026-10-22 UTC. Execution backend: PHAROS.
Bounded source reading for the already assigned stage11r2a first-reentry task; no reentry proof or target-price assertion. H remains unproved.

**Finding.** R18 already proves several same-order Gevrey estimates at smaller, fixed positive widths. Its strict order increase is spent in absorbing carrier norm growth after choosing the logarithmic frequency. Neither the local elliptic estimate, the real q inverse, nor regraphing introduces a further order increase. This does **not** give a same-order small update or membership in the next independent input ball.

The source is the complete native accepted fact **aa9b6ba2ea9d515f**, [statement and proof](../../fact_graph/facts/aa9b6ba2ea9d515f.md). Its frozen AUTHOR_UNVERIFIED headings describe the submitted bytes, not its present fact-graph status. References below are to its P-sections and equation numbers. Internal estimates belong to this accepted whole object; they are not separate accepted facts.

| Source | Nontrivial step and constants | What is actually paid |
|---|---|---|
| P.1–P.4, (11)–(48) | Component-summed algebra; composition recipe `Comp((A,B),(H,C))=(2A,2C(1+2BH))`; actual flattened coefficients; tangential **and normal** factorial recursion with the nonzero starting norm. Initial widths are `r_a=min(rho/4,r_ref)`, `r_c=r_a/2`; the recursion gives `r_G=1/(2B_U)`, `r_q=1/(2B_q)`. The entrance is bounded by `C_st C_pull 2K_* norm(ell_p)`. | Same input order **s**, uniformly on the independent local ball. Widths depend on real collar gaps, coefficient bounds and the recurrence. Full exterior amplification is retained. The repaired norm conversion is `m A(1-Br)^(-d)`, including every output component. |
| P.5, (49)–(53) | Complete nonhomogeneous exterior solution with `C_E=C_L(1+2K_* M_B)`. Subtract the local constant-normal trace lift; its forcing includes two tangential derivatives. Use `r_b=min(r_c,rho_b/2)` and the displayed `D_1,D_2` factors in `C_F`. Keep the tangential conormal term in (53). | A **same-order** local DtN bound at a fixed positive `r_Lambda=1/(2B_Lambda)`, linear in the local Gevrey trace norm plus `C_E` times the complete `H^(1/2)` trace norm. It preserves neither the input radius nor a global Gevrey norm on the remote smooth wall. |
| P.6, (54)–(63) | Full Green correction and complete FF4 test-plane load, using `E_G <= C_st(H_Phi+C_pull C_E L_Phi)` and `2K_* L_Z`. Source derivative pairs `(A_P,B_P)`, `(A_Z,B_Z)` yield a common positive `r_K`. | Same order s in the **real source variable**, uniformly on the entire fixed complex observer collar and quadric. Observer derivatives cost their independent Cauchy margins; they do not consume a new source width for each derivative. This is the P.6 interface identified in RUNGE_PRICE_ADVICE. |
| P.7, (64)–(75) | Common actual q-image from finite `C^6 -> C^1` continuity; then a separate factorial inverse majorant. With `L_inv=max(1,sqrt(2)/sigma)`, `a_inv=min(1/4,1/[16(1+L_inv A_Q B_Q)])`, take `r_inv=a_inv/(2B_Q L_inv)` and `r_Z=min(r_inv/2,eta_w/4)`. Composition, determinant, square root and reciprocal recipes pay the metric and density. | Same order s at smaller fixed widths. `mu_min=m_J^2/L_Q^2` pays area division; `r_div=min(a_0/32,eta_ann/4)` pays annular division by q. Exact transport is `r_f(x_f(w))=mu_0 rhat/mu_f`; its mean is the actual surface mean. No holomorphic q-chart inverse is asserted. |
| P.8, (76)–(88) | Finite symbol dependence algorithm, forty exact parametrix corrections, and the retained remainder `R^40 Lambda`. The C28 kernel allowance and full finite-order estimate (76) give the required C12 remainder/radiation bounds. | Uniform **finite** seminorms needed for the mixed quadratic calculation, including remote geometry and the full inverse. This is not an all-order Gevrey symbol theorem or a claim that every smooth radiative remainder has factorial bounds. P.5 and P.6, not that extrapolation, supply the Gevrey estimates. |
| P.9, (89)–(102) | Actual-area divergence construction; fixed polar charts and integrations; supported Gevrey cutoffs; positive tensor decomposition with `lambda_phase=1+2 C_B M/gamma`; fixed nonzero carrier and mixed-frequency gaps. Amplitudes have `(A_a sqrt(lambda_phase),B_a)` pairs. | Same-order s amplitudes, uniformly before N is selected. Cutoff constants depend on support margins and `beta=1/(s-1)`; their deterioration near s=1 is explicit. Full mixed and radiative terms give (102), hence the `C_2 lambda/N` error. |
| P.10, (103)–(109) | First-jet decay `exp(-c N^(1/s))`, where `c=(log 2)/2 (kappa_min/(2B_A))^(1/s)`. At output order `v=s_+`, carrier growth is `exp(b N^(1/v))`, with `b=v max_j(r_h norm_1(kappa_j))^(1/v)`. Compose through q **before** applying P.5 at order v. | The order-v widths are fixed independently of N and epsilon. `B_h=2B_Q(1+2A_Q/r_h)` gives `r_in`; the full DtN gives `r_Lambda`; cutoff/division and curvature give `r_m,r_H`. Finally `rho_+=(1/2)min(r_in,r_Lambda,r_m,r_H,1)`. The complete compensator grows as `lambda exp(2b N^(1/v))`. |
| P.11–P.13, (110)–(121) | Common actual Taylor ball from the full inverse; all mixed Hessian and cubic terms; C6 geometry protection; exact tubular projection and inverse reparameterization in (119)–(120). | Fixed finite norms obey `norm_C^m(h_N) <= C_m sqrt(lambda)N^m`, `norm_C^m(g_N) <= C_m lambda N^(m+3)`. Regraphing preserves order v while spending additional positive widths `rho_vec,rho_ref`. Its increment bound is linear in the order-v, radius-rho_+ norm of u once that norm is small. It does not put the result back into S3. |

Here `lambda_phase` is the construction constant (92), denoted lambda in S13. It is different from the auxiliary PDE recurrence constant also called lambda in (37). All constants remain tied to one fixed finite design, full inverse, source/support/observer margins and declared input radii.

**The exact place where the order gap is spent.** P.10 selects `v=s_+`; P.12 then uses the strict inequality, with

\[
L=\log(1/\epsilon),\quad N=\lceil(AL)^s\rceil,\quad
A=\max(1,2/c),\quad a=s/v<1,
\]
\[
|u|_{v,\rho_+}\le C_G\lambda L^s
  \exp(-L/2+B_0L^a),\qquad B_0=2^{1+1/v}bA^a. \tag{113}
\]

The threshold (114) contains

\[
\left(\frac{2B_0}{1/2-\alpha}\right)^{v/(v-s)}.
\]

This pays the carrier exponential by the displacement prefactor. It is not a PDE derivative-loss exponent. There is no gap-uniform estimate as v decreases to s. P.13 only spends widths and constants after this smallness is available; it does not spend another order gap. Its constants include derivatives of the base graph and the inverse of the real projection map. The conversion to ambient C6 in P.12 also costs the explicit finite sum involving `(j!)^v rho_+^(-j)`, so a very small positive width is not free geometry.

**What can be reused at the same order, and what cannot.** P.5 explicitly proves, on its protected local patch, an estimate of the form

\[
|\Lambda_f b\circ X_f|_{s,r_\Lambda}
 \le C_\Lambda\bigl(|b\circ X_f|_{s,\rho_b}
              +C_E\|b^\#\|_{H^{1/2}(\Gamma_*)}\bigr).
\]

Its retained positive output width is common over the local input family and independent of the trace amplitude. P.4, P.6, P.7 and P.9 likewise explicitly retain order s, with their own fixed width losses. Thus a same-order consumer is **not** missing a local Gevrey theorem for the full DtN.

The exponential-series inequality used in (105) is valid also at v=s, and the earlier calculus is available at that order. But the complete small-update conclusion (S12)/(121) is carried through only for v>s. A v=s rerun with a smaller measuring radius is a source-supported possibility, not an already accepted same-order update theorem. In particular, (104) shows how reducing that radius reduces the carrier growth coefficient; it also worsens the composition/DtN widths and constants. The source does not carry that new choice through a reentry budget.

**First unpaid regularity payment for a same-order consumer.** Within R18's local class, establish a complete same-order small-update bound at explicitly assigned positive output and reference widths. Simply setting v=s in (114) is invalid. If the resulting bound has the form (113) with coefficient `B_s`, its absorption must pay

\[
s\log L+B_sL\le(1/2-\alpha)L+O(1).
\]

A strict comparison `B_s<1/2-alpha` would suffice for that displayed estimate. R18 supplies no such comparison at its stated widths; making epsilon smaller alone cannot repair a failed linear-exponent comparison. This is an unpaid sufficient-certificate interface, **not** a lower bound against every possible control. After paying it, one must still fit the total regraphed height and its support into the predeclared next input ball. A bound on the increment or C6 smallness alone is insufficient.

**First unpaid payment for a variable-order consumer.** R18 already supplies a small increment at order `s_1=s_+` and width `rho_ref`. What it does not supply is

\[
\operatorname{supp}f_{\rm new}\subset X_0(S_1),\qquad
|f_{\rm new}\circ X_0|_{s_1,\rho_1}\le\delta_1,
\]

for the **predeclared next** independent class, with its own input radius, admissible ball size, profile radius/bound, q-image and support reserves, and constants. The total old graph plus increment must fit; `delta_1` cannot be defined retrospectively by successful outputs. The analytic reference D_* can in principle remain the reference: R18 does not require the updated physical wall to become analytic. What must be paid is its eligibility as a new Gevrey graph, and the ensuing actual conormal/profile/domain bounds, rather than another mere existence of a smooth regraph or transverse zero. One first reentry also must not be reported as control of an infinite order/width sequence.

Both alternatives must evaluate **all three** S13 errors and the Taylor/geometry conditions at the actual consumer parameters. For a normalized target `r=B(e) rhat`, those include `epsilon=theta B(e)` and response tolerance of order `e/B(e)`. This note supplies no B(e). Changing the frequency schedule requires a new full budget rather than retaining the old (117) threshold by name.

**Scope before full-double-wall H.** All the positive estimates above are for R18's local supported inner graph family. Its enclosing observer B is fixed; there is no physical outer-wall control column or arbitrary complete-wall moving input class in the theorem. Full-wall ordinary motions, actual outer geometry, their mixed costs and their source regularity therefore require a class-extension argument independently of the order bookkeeping. P.12 proves a nearby actual transverse zero by C1 persistence, not the next complete set of Gevrey/chart/profile bounds. Support under regraph must also fit the chosen next support set.

**P.6 and the Runge interface.** Equations (60),(63) are real-source Gevrey bounds for the full physical Poisson and FF4 kernels, retaining both complete complex observation compacts and the full inverse. P.7 transports them to q coordinates and physical area without a source-width loss depending on observer derivative order. This is concrete reusable input for the suggested full-X adjoint estimate. It does not itself establish restricted-real adjoint recovery modulo the actual mean-zero/flux direction, conversion from the dual of the fixed-radius profile norm to small Cauchy data, or an actual target price. RUNGE_PRICE_ADVICE correctly leaves that conversion unpaid; P.8's finite smoothing estimates cannot fill it by being relabeled Gevrey.

Reading ledger for this note:

- Fresh project-pinned `fact_get(aa9b6ba2ea9d515f, with_proof=true)`: complete statement and **all P.0–P.13**, 1,600 proof lines, read in consecutive bounded ranges. Local accepted-file section positions were checked for navigation.
- Read the complete 94-line [R18 SOURCE_READINGS.md](../../workers/stage11r2a/public/moving_gevrey_response/SOURCE_READINGS.md), and its source hash list. The ledger attributes Murthy to the local recursion, Grubb to finite calculus, and Taylor to the layer mechanism; R18 rebuilds the moving-family uniformity internally. This activation did not newly read those external papers or inherit their earlier reader credit.
- Read complete [RUNGE_PRICE_ADVICE.md](RUNGE_PRICE_ADVICE.md) and [TASK_stage11r2a.md](TASK_stage11r2a.md), plus current activation/R18 portions of GUIDANCE. PROBLEM was consulted first with OPERATOR; the initial combined historical output was truncated, and no complete historical OPERATOR read is claimed.
- No worker-local memory, complete archive re-audit, mathematical computation, fact submission, actor dispatch, Goal change, protected-file edit or external publication. The only output is this activation-owned advice file.
