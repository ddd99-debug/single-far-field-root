# Revision map for all THREE actual N41 gaps

execution_backend: PHAROS. Worker stage11a, round43.
**AUTHOR mapping only. No native verdict on this revision.**

Original whole source: GM 8a60d5bf823868e5,
workers/stage11n/results/annular_response_n41/{S,P,RESULT,SOURCE_READINGS,SELF_AUDIT}.md.
Original run: 20261022T071840Z_6cd647ce7bee.
Original result: wrong / zero critical errors / THREE gaps / no fact.
The complete actual issues and repair hints are preserved in
sources/old_gate/VERIFICATION.json. No diagnostic is deleted or amended.
The full earlier independent opinion is preserved in
sources/N41_WHOLE_COST_INDEPENDENT_READ.md and remains ADVICE_ONLY.

Accepted construction input: be009316fe50f7a8, complete statement and
proof obtained by fresh native fact_get. All references below refer to
that accepted fact, not to the unsigned seed GM or metadata alone.

## Gap 1 — self-contained family, routes, smoothing, controls, branch and width

Actual location: old statement §1, "finite design, actual material D_h,
retuning map and seed interface." The terminal identifies P6: the
smoothing, T_u, selected root, normal end collars/curvature and complex
kernel-extension condition were imported without complete statement
hypotheses or a signed construction citation.

The integrated replacement is S §1A–1E and P §1, not an attached
assumption appendix:

| Missing input | Exact new text / clause | Accepted same-family input |
|---|---|---|
| Quantified family | S §1A: "The family quantified over here is exactly a finite design and its selected root family constructed in accepted fact be009316fe50f7a8"; all finite choices are frozen before h. | Statement items 1–4 and proof §§3,4,8,9. |
| Fixed full kernel width | S §1A specifies bounded single-valued holomorphic P_y, its first tangential source derivative and V on O_(2η), complete far-field source derivative bounds, and K_Y,0,K_Y,1. P §1 states their use for complete measures into Y. | Proof §1, (1.2)–(1.4), from separation ≥3δ/4; width fixed before m,h. |
| Original physical finite design | S §1B defines f1,f2,f3, the same quadrature rows R_p, ξ_p, linked b_m, full G_m, ρ_m and exact A_m interpolation. | Proof §§2–3 and §8, (8.1)–(8.3). |
| Route geometry | S §1B specifies disjoint C∞ arclength curves, exact inner/outer endpoints, straight normal positive-length end collars, positive tubular/mutual/unintended-wall/protected-patch clearances and fixed finite curvature bounds. | Proof §3, lines 231–246 in the native proof copy. |
| Precise smoothing | S §1B defines G_in,G_C,G_p, extensions through walls, r_p(h), and Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0}, with the same even smooth product mollifier. | Proof §3, (3.3)–(3.5) and its following active-constraint/topology argument. |
| Six fixed maps and their supports | S §1C writes f_u=χΣu_αY^TT_αY and T_u explicitly, with the identical third-patch/radial cutoffs and identity near all routes, Γ_C, junctions and doubled polar caps. | Proof §3, lines 311–323. |
| Root, neighborhoods and exact fields | S §1C defines V_h,W_h,B_u,w_j,S_h, (C1),(C2); S §1D identifies U_Dh,H_h,M_h and linked b_h. | Statement item 2; proof §4, (4.1)–(4.5); proof §5, (5.1)–(5.4). |
| Preserved conditional interface | S §1E: "ASSUME the following original (I1)–(I3), with exactly their norms and error moduli"; it defines the measures and separates aperture d_ap,h from target d_h. | Exact interface locations are proof (5.4), (8.5)–(8.7), (9.1)–(9.2); their conditional status remains in this theorem. |

P §1 also supplies the exact notation map: seed Z→S_h, H^m→H_m,
c^m→c_m, rows r_(p,j)→R_(p,j), unnormalized far fields/t_h→F_h.
Thus "same" has an explicit meaning in the actual mathematical text.

## Gap 2 — actual small root, form bounds and all-profile closed comparison

Actual location: old proof §2 (perturbation to actual root) and §4
(uniform closed-cavity comparison/transmission). The terminal says
u_h=O(h³) and the coefficient bounds do not follow from (I1)–(I3) or
from the Schur equation alone; fixed-domain fact 710 does not pay them.

The integrated replacement is S §1C (C1),(C2), P §2 and the beginning
of P §4:

- S (C1) gives the actual finite-design C^(j+1) bound on T_u-Id,
  C^j bounds on A_u-I,J_u-1, and bounded first/second parameter
  derivatives on a fixed complex coefficient ball.
  P §2 derives them from T_u=Id+Σu_αV_α, with exactly the six fixed
  smooth fields of accepted proof §3; the inverse-matrix geometric
  series and determinant polynomial give their norms. No h-dependent
  control map or unspecified form perturbation is assumed.
- P (2.0) is the explicit estimate
  |(B_u-B_0)(v,z)|≤C_m|u| ||v||_H1 ||z||_H1.
  The full W_h inverse at zero has a fixed bound K_m, and the
  Neumann ball is selected so K_m C_m|u|≤1/2. Its inverse norm is
  ≤2K_m. This uses accepted proof §4's complete complementary
  inverse, with the original full compactness argument retained.
- S (C2) and P §2 explicitly select
  u_h=(L_h^ctl)^-1[t_h²A_m-Re S_h(0)-R_h^ctl(u_h)].
  Accepted proof (4.2)–(4.5) provides O(h³) base error, bounded
  second derivatives, invertible six-control Gram, bounded
  (L_h^ctl)^-1 and the contraction on |u|≤C_mh³.
  The same A_m is the fixed accepted passive matrix of (8.3).
  For small h this SAME selected root lies in both the fixed
  Neumann ball and |u|≤c_ctl,m h². P §2 explicitly says:
  "None of this is inferred from Re S_h=t²A_m alone."
- P §2 applies the identical coefficient perturbation to
  W_c={v∈H¹_0(K0):∫φ_jv=0 for all three j}. It does not tune a
  second closed-cavity equation or discard other cavity modes.
- P §4 identifies the same root and coefficients before the
  closed-cavity lifting/comparison. It specifies fixed separated
  mouth patches, identity of T_u there and on the cap, uniform
  coefficient/forcing bounds, and a common H^(1/2) trace lifting.
  Every fixed derivative of the mouth conormal is controlled by
  ||f||_H^(1/2), without C^j norms of f.
- P §4 retains the original complete all-profile proof: aperture
  residual O(h^(3/2)), full W_h comparison, straight-inlet scaling,
  weighted curved tubes and one COMPLETE outgoing receiver.
  Accepted proof §6, (6.1)–(6.4), is cited for the same receiver
  geometry and its arbitrary complex-cut-data class, not to
  substitute the three lifts for arbitrary profiles.

This pays the application of original (4.1) to this exact construction.
It does not assert a transmission estimate for loads near mouths,
arbitrary nonresonant forcing, changing designs or ordinary wall motion.

## Gap 3 — complete tubular radius and preservation under tuning

Actual location: old statement §5 and proof §9. The terminal says
a rounding-width label and qualitative route disjointness do not
establish the full c_m h²/k normal radius, and the old unsigned
reference to seed P §9 does not supply a signed geometric conclusion.

The integrated replacement is S §1D and §5, and P §9:

- S §1D cites accepted statement items 1,2,4 and proof §§3,9 for
  the SAME D_h, and states positive design-dependent
  c_geo,m,C_geo,m,h_geo,m, the actual channel and rounding scales,
  curvature, complete normal-map injectivity for
  |s|<c_geo,m h²/k, unchanged caps, outer gap, and all CB/whole-
  shell connectivity conditions.
- P §9 expressly identifies the accepted (3.5) smoothing with the
  statement's constraints and h²/100 mollifier. It matches the
  gradient lower bound, independent active corner coordinates,
  mollifier second-derivative O(h^-2) and tube Hessian O(h^-1)
  to the accepted curvature bound.
- P §9 then cites and matches the accepted h²-rescaled local
  graphs with bounded second derivative and gradient lower bound,
  and the nonlocal separation of routes, distant wall pieces and
  opposite tube sides. Both inputs are used for the complete
  normal radius; curvature alone is expressly insufficient.
- The last step matches the accepted identity of the controls
  at junctions/tubes and T_(u_h)-Id=O(h³) in C² at the selected
  root. It invokes accepted proof §9 to preserve the radius after
  reducing the constant and the positive h threshold.
- S §5 and P §9 state design dependence, the common eventual
  positive interval, and that a geometric allowance is not a
  nonlinear field-response radius or a physical profile cost.

The accepted input is statement item 4 and proof §9, lines 1015–1077,
together with its §3 smoothing/control definitions. No new global-
radius theorem is assumed or proved for an unspecified family.

## Whole conclusion and boundary audit

Original S §§2–5 and P §§3–10 remain integrated, including all equations
I4–I5, R1–R4, T1–T7. The statement's new leading section is a full
replacement of its dependency boundary, not an alternative target.

The retained whole result contains:
1. Exact full Schur response and full H^(1/2) all-profile t_h² remainder.
2. Physical-area density transport and finite-order normalized/raw-q
   chart bounds.
3. Real-four leading balanced range with all three physical columns
   and stable fixed-design Gram/inverse.
4. Exact ACTUAL original-target decomposition and projections, nonzero
   d_m outside all three columns, finite-h d_h and its stability.
5. Necessary h^-6exp(2μ/h) profile cost at the original accuracy.
6. Same-parameter complete geometry and all original exclusions.

No uniform-m estimate, outer-corrected-target positivity, ordinary-
inner/full-system lower bound, physical shape price, nonlinear closure,
second zero wall or original pair is added. No inferred acceptance
from the seed, the independent card, or this revision map occurs.
