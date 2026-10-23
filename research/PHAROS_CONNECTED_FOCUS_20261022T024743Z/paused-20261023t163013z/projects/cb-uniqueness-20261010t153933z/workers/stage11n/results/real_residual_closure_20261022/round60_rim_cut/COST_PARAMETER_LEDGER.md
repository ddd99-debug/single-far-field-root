# N60 complete source, cost and parameter ledger

All constants refer to the SAME finite design. They may depend on n,
the selected profile f, every route jet, wall slope, mollifier and
positive margin. The profile's original dependence on h_* is retained.
Uniformity as h tends to zero holds with that finite design held fixed;
no uniformity across redesigned f or n is asserted.

## Order and frozen binding

1. The original k,d, unit plane, X/Y+, sphere/support radii, N58 n,h_*,
   source/ordinary paths, f,a_R and all structural data are fixed.
2. The only new parameter is N59's a: same outer normal chart, housing
   normal graph with f_C, fixed real rows, normal-ended centerline flow,
   new ACTUAL lengths and literal circular radii. No feedback/load is
   solved anew. At a=0 every defining function and extension agrees.
3. Geometric strip b_geo is selected from old strict margins. Improved
   low-order charts preserve the entire rounded domain, housing and
   K0, fix all controls and the observer, and match at the straight cuts.
4. On the old h impose the P8 saddle, root, receiver, weight and Gram
   tests. They may shrink b. They never select a new h. Not all their
   numerical constants are evaluated in the supplied symbolic design.
5. The same small root is continued. Localized cap-functional bounds,
   not a value-root estimate, price u_a,u_aa. Value cells on the new
   compact strip define e0 and eta_in/out independently of success.
6. A proposed step must fit b and all actual geometry/field budgets.
   Its current-residual source predictor must be supplied. The final
   comparison uses the actual e and Omega(h_*). The old C0 tolerance
   alone does not pass this check.

## Complete derivatives and costs

| Object | Retained definition/cost | Proof location |
|---|---|---|
| Physical incident load | Fixed coefficient-one p; full sphere weak load; bhat=4pi Fhat(-d) | P2, P7 |
| Rows | R_p real, nonzero, fixed in a; original tau dependence retained | S1, P1 |
| Endpoints and routes | Current housing normals, exact normal straight ends, actual arclength | P1.1–1.4 |
| Radius | r=ell h(1+h beta), beta=log(|R|/(cell ell^3))/mu; first/second derivatives explicit | P1.1 |
| Smoothing | Original m_epsilon, epsilon=h^2/100; actual slope retained; two off-wall cutoffs | P1 |
| Low chart jets | Spatial first jet plus first two a jets bounded at fixed design | P1.5 |
| High chart jets | Finite product/inverse/mollifier recurrences; powers of h^-1/h^-2 charged | P8 |
| Matching trace | Full disk spectral space on straight cuts, two-sided strip lift | P1 |
| Complete cap | Ambient zero-extension trace on smooth housing, entire fringe included | P1.6, P5.9 |
| Cut normal/area/flux | One conormal DENSITY; derivatives include r^2, normal, frame, moving slice | P3.2–3.4 |
| Length scalar | -ell_a/ell Q and -2s Q_a+(2s^2-ell_aa/ell)Q kept | P3.2 |
| Receiver | Every mouth and whole exterior; zero-cut inverse, forced penalty and full sphere | P3.5–3.6 |
| Moving moments | phi_j composed with Phi times determinant; exact moving right inverse | P2.1 |
| Complement/saddle | Base complement, explicit M0, Neumann strip; no tiny Schur inverse | P2.2 |
| Inlet/cavity | Cap residual jets O(h^1.5); protected-control residual; all eigenmodes retained | P2.3–2.7 |
| Six roots | Same Re Z=vartheta^2 A; u_a,u_aa<=C_u h^3, all six equations occupied | P2.10 |
| Tube curvature | Full V_r and perpendicular-space chi, reflected and higher modes retained | P6.1–6.2 |
| Weighted energies | Q_h, deficit c_Q, forced recurrence W0,W1,W2 | P5.2–5.8 |
| Normalized cap derivatives | Mj from trace/Jacobian/receiver constants, no explicit vartheta^-1 | P5.9 |
| Rim forcing | Strong-energy defect d_E plus exact limit rim energy; no algebraic exponent | P4.1–4.3 |
| Value cells | eta_in/out on actual strip; C0 extension is proved by parameter subsequences | P6.4 |
| Mass derivative modulus | min(M1, inf(e0/s+M2 s/2)); optimizer must fit b | P6.6 |
| Background | v_h-V and first/second a derivatives O_Y+(h^3); V_a retained | P6.5 |
| Passive rho and A | Complete E,N,G,b_load and real symmetric interpolation; third equation | P2.8–2.9 |
| Physical coefficients | Full chat, Ghat, bhat; all first and second products | P7.1 |
| Source error | Signed Xi_h and explicit Omega assembly using actual physical Gram gap | P7.2–7.4 |
| Mixed tau,a | Exact root/moment/source chain, finite saddle costs only; no small mixed modulus | P7 |
| Actual outer q_B | Current normal, area, scalar q and full Poisson/DtN derivative | P7 |
| Full weak inverse | M_saddle+sqrt(3)M_saddle^2/(k g_h vartheta^2), separate from normalized estimate | P8 |
| Full Cj field/conormal | Complete inverse, actual atlas, finite differentiated weak regularity | P8 |
| Ambient maps/inverses | Partition/Gronwall recurrence; original six-root composition | P8 |
| Normal regraphs | Finite subdivision using c_geo h^2/(8k), height and derivative tests | P8 |
| Geometry | Whole isotopy; radius >=ell_min h/(4k), reach >=c'_geo h^2/k, positive outer gap | P8 |
| Whole step | Actual-start predictor plus integral Xi_h, including maximum along the step | P7.5 |

No price is replaced by a merely asserted finite smooth-dependence constant:
the constants above are generated from geometric jets, complementary and
receiver margins, trace constants, sealed-source kernels and the displayed
recurrences. Their actual numeric evaluation is a DIFFERENT issue from
deriving them. This packet does not claim that evaluation was performed.

## Exact remaining numerical/physical obligations

At h_*, e0_strip is not furnished by the original one-path C0 budget.
The fallback e0_strip<=e_base+2bM1 does not make the derivative allowance
smaller than M1. P7.6 is the available bounded certificate. It can be
too large for a proposed step without giving a lower bound on any
physical control. The actual source predictor is independent: fixed
rows are not a target-following quadrature after B's ordinary motion.
Any alternate row law must include its own actual continued target,
entry motion, calibration, root jets and all new costs.

No sum over infinitely many steps, no reentry qualification and no
new actual residual contraction are established by this ledger.
