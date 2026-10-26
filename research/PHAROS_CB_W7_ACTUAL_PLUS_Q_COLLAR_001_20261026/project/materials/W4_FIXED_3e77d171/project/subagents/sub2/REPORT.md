# Helper 2: actual-source correlations and the first new price lemma

Status: **UNVERIFIED helper advice**, 2026-10-24. This is a bounded source/interface audit, not a replacement theorem, independent review, or fact submission. The exact personal read record is `READING.md`.

The useful correlations are the linked load/Gram solve of the original complete source, the signed history of the residual, the optical projection's actual mixed pairings, and the complete inverse acting on one fixed load and one actual direction. They survive as identities at the specified interfaces. W3 already uses the first two to pay a strong-observation ratio; it does **not** use them to pay the fresh quarter-target control. The old frequency suppression cannot supply that missing estimate.

There is also a concrete alternative worth a worker's bounded check: the bound `affc` source construction contains an entire compensated, same-root finite radius path, not just a static seed. A newly registered path from D0 could first reverse the actual W2 update, paying that reversal, and then follow that already specified family with B fixed at its W1 endpoint. This would avoid selecting a new quarter-target control. Its applicability, fixed-B residual comparison, full path costs and endpoint qualification must be established together; none is claimed proved here.

## 1. Source and evidence names

All paths below are relative to `/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024`.

- **W1**: `materials/history/W1/PROOF.md`, SHA `0a06d267…7321`.
- **W2**: `materials/history/W2/PROOF.md`, SHA `18183d6d…8327`.
- **W3a/b**: `materials/history/W3/files/math/frozen_001/author_001/PROOF.md` and `author_002/PROOF.md`, SHA `fc55a6c5…cade` / `b6f1ec81…6e93`.
- **ac6**: bound historical proof `20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md` in `materials/history/HISTORICAL_CORPUS/`.
- **affc**: bound historical proof `564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md` in that directory.

The W3 public review says correct only for P1–P5 and the explicitly conditional diagnostics, relative to the W1 initial-source/six-root and W2 finite interfaces. It does not re-certify original source existence. Historical native registration remains BLOCKED. No historical identifier here is asserted to be a newly accepted W4 fact.

To avoid collisions, write `B_ini` for the original macroscopic torus, `B=B_af` for the fixed W4 outer body, `D−=D*` for the W1 inner body, and `D0` for its actual W2 endpoint. Write `e_ini=||Obs(U_Bini−U_D−)||_X`; W1 calls this quantity `e0`, but W4's `e0` is different. Below, `e0` always means the W4 residual norm.

## 2. What is actually fixed, and where it comes from

No numerical k,d, evaluated n,h, discretized body, control coefficients, or evaluated inverse norms occur in the inspected package. This is a symbolic finite witness. That is a legitimate form of choice, not evidence that one may choose it again.

| Data, in original order | Actual source and qualification |
|---|---|
| k,d, coefficient-one plane; complete FF4 and physical area | W1 §0; affc lines 28–84. Initial torus has major/minor radii 32/k and 8/k and axis d. |
| Phase point, one real finite Fourier profile f, collar, macro constants | ac6 §§1,4 (lines 311–368,576–631): choose a phase point from actual q, a physical bump whose response approximates the actual odd Poisson field, then a finite Fourier approximation. Its entire support is the outer torus. |
| One gap δ and full leading source L | ac6 §4, W1 §§1–3. δ is fixed after the profile and before n,h. The even passive term remains in L although it disappears from one odd pairing. `ell=||L||_X`, `v0`, `eta`, `mu=eta/8`, `t0=1/4` are then fixed. |
| First admissible finite even n; s=2π/n | W1 lines 99–109 and its PARAMETER_WINDOW. All original source predicates, `max(1,C_R)s≤ell eta/32`, `max(1,C_R)s≤ell/64`, `s²ell≤e*/8`, and the macro optical bound are imposed before h. |
| Full finite source design | W1 lines 111–137; affc §§2,3,6. Shifted n×n nodes, all real three-entry rows, total perturbation ≤s⁸, fixed nonzero horizontal feedback, positive whole-row strengths, routes/endpoints, compact boxes K_beta,K_A and full Gram lower bound g_K. The feedback is a fixed point of affc (2.11), not a new adjustable complex source. |
| One positive dyadic h and the six-root witness | W1 lines 119–137; ac6 (8.3)–(8.5). Radii are `ell_p h(1+h beta_p)/k`, rounding width h²/100 in dimensionless coordinates. Same branch solves `Re Z_h=t_h² A`, `t_h=h³ exp(−mu_ch/h)`, `|u_h|≤C_A h³`. All complete transfer, root, geometric and exposed-zero thresholds are imposed at the same frozen n. |
| B=B_af and D− | W1 lines 139–155: `a=t0(R_ini,V0)_R/v0²`, `B=B_af`, D remains D*. This fixes V, m_B and W_B for W2/W3/W4. |
| The old real pair (phi−,r−) | W1 §§6–10: actual q inverse chart, physical H4 pair space, complete incoming56 solve, fixed corridors, Hilbert separation and density-correct smoothing. It is one selected pair, not numerically enumerated and not retrospectively optimizable. |
| Actual W2 endpoint | W2 (6.4) on r−≠0: alpha=1/2, `N*=1+ceil max{N0,1,128Cerr/e−,2Cgeom/delta_geom,(alpha²/tau_cap)^(1/15)}`, `t*=alpha N*^−7`, `tau*=alpha²N*^−15`; actual path (4.6). If r−=0, use only the finite minimum (7.4). |
| New-state parameters | W3a §§1–3,10: outgoing45 and incoming56 inverses are separately defined on D0; current q, density, reciprocal, support, cap, corridors and kernel orders are paid there. The Y-target construction uses source45.75, pairing45.625 and the specified Y2 collars. |

The root equation is six **real** symmetric equations; it is not a license to prescribe an arbitrary complex three-vector or discard its third component. The original effective coefficient may have c3=0, but the actual coefficient generally does not.

## 3. Exact correlations before norm splitting

### 3.1 The linked complete source

Let C be the original housing, P its complete exterior Poisson map, and let `H^c` denote its continuous three-column source map, so `H^c c0=Pg`, `c0=(1,i,0)^T`. At the fixed initial finite source (family parameter zero), affc §§2–4 and W3b (9)–(10) give

```
F=H^infinity,  G=F*F,  b=4π F(−d),
rho_src=−Im(c0* b)/(k ||F c0||²),
c=rho_src c0,  (A−ikG)c=b,
H=H^c−s²D+E_H,  rho_src=1−s²r_D+epsilon_rho,
L=Dc0+r_D H^c c0,
R_src−s²L=−rho_src E_H c0
             +s²(rho_src−1)Dc0−epsilon_rho H^c c0.
```

Here far fields in F are **ordinary** far fields; their FF4 observations include the factor 4π. The full linked load, passive quotient and all Gram cross terms are shared. Estimating each independently forfeits their cancellation. This is exactly why raw quadrature error O(s⁴) cannot be substituted for the complete residual error O(s³).

The actual same-root identities (W1 lines 119–129; affc (6.5)–(6.7)) are

```
Z_h=t_h² A−ik G_h,  G_h=F_h*F_h,
b_h=4πF_h(−d),  Z_h alpha_h=b_h,
U_D−=w_h^phys alpha_h+v_h^phys.
```

A useful unsplit bookkeeping version is obtained by putting
`Gtilde=t_h^−2 G_h`, `btilde=t_h^−1 b_h`, `ctilde=t_h alpha_h`, and `Htilde=t_h^−1 w_h^phys`, on the legitimate exterior observation region. Then

```
ctilde−c=(A−ikGtilde)^−1[(btilde−b)+ik(Gtilde−G)c],
Delta_phys=Obs(U_D−−[U_C+Hc])
          =Obs[(v_h^phys−U_C)+(Htilde−H)c
                      +Htilde(A−ikGtilde)^−1
                         ((btilde−b)+ik(Gtilde−G)c)].
```

This is an algebraic reassembly of the exact normalized system, not a new convergence theorem. W3b's E2 bound replaces this correlated expression by `C_bg K0^(2)h³+e_H,2 C_c+(H_K,2+e_H,2)e_c`. An improvement could estimate the displayed combined forcing in its actual direction. It may not delete the complementary background or the actual third coefficient. Nor can this original-source representation simply be asserted on D0.

### 3.2 The target retains the whole signed history

Put `I_B=integral_0^a V_u du`. W1 gives `R−=R_ini−I_B`; W2 gives
`R0=R−+tau* K−+epsilon−`, where epsilon− denotes the actual signed residual error. Therefore, as exterior observations,

```
R0=R_src−Delta_phys−I_B+tau* K−+epsilon−.             (H)
```

This transfers source information through the legitimate physical updates; it is not an inward continuation of U_B through B or a reuse of the initial source as a new-domain solver.

For `Tq=e0 V/(4v)`, `Zq=R0−Tq`, define `W=W_B` and

```
lambda_q = [gamma ||F_R0||²
              −gamma e0 Re integral(F_V conjugate(F_R0))/(2v)]
            /[m_B+2gamma Re integral(F_W conjugate(F_R0))],
Zc,q=Zq−lambda_q W,             T_eff=−Zc,q.
```

This is the exact optical formula from W1 §5/W3a §2. The numerator's mixed pairing is retained, not assigned a favorable sign. Its conservative estimate is `|ell_D0(Zq)|≤3gamma e0²/2`. Substituting (H) gives the actual fixed target

```
T_eff=−R_src+Delta_phys+I_B−tau* K−−epsilon−
                         +e0 V/(4v)+lambda_q W.       (T)
```

Thus source cancellation, outer-path correlation and old-step correlation remain available inside **one** pairing with an adjoint. They need not be replaced first by the sum `B2,0+||V||Y2/(4v)+3gamma e0 C_W2/m_B`.

### 3.3 The place the universal control price loses target information

W1 (C2) and W3a (10.1) bound every compatible target by its strong norm and every adjoint by a worst-case propagation estimate. Before that split, for a real `xi in Y*`, the complete incoming adjoint and `y_xi=v_xi−ic_xi U_D0` give the sphere45.625 pairing

```
xi(T_eff)=Re integral [T_eff partial_n conjugate(y_xi)
                         −partial_n T_eff conjugate(y_xi)].
```

The optical term is zero. Insert (T) into this pairing **before** absolute values. On the control support the exact dual decomposition is

```
xi K0(phi,r)=integral phi Re(q0 conjugate(a_xi)) dS0
                +(1/4) integral r Im(a_xi/q0) dS0.
```

These are different real control components. A source-specific estimate of this one target functional could be cheaper than a uniform Hölder estimate for all compatible targets. No such improved bound is established in the inspected W3 text. Small Y2 norm by itself is not an inverse-control estimate.

### 3.4 One-load curvature and density-correct transport

W2 (1.2),(1.5),(1.7) supplies a second possible improvement without changing the PDE. With `S_rho=A(rho)^−1`, `u_rho=S_rho l_p`, and the fixed observation map C, retain

```
DO(rho)[h]=−C S_rho A'_rho[h] u_rho,
D²O(rho)[h,h]
 =C S_rho[2A'_rho[h] S_rho A'_rho[h]−A''_rho[h,h]]u_rho.
```

The usual `Cobs Pload(2K³L1²+K²L2)||h||C1²` splits every factor. A bound on the displayed actual-direction expression would pay curvature more directly. It must hold on the required segment, not just at rho=0; a small value at one point is insufficient for the Taylor remainder. H4→C1/C2 is already paid; H4→C6 is unavailable.

For transport, let P_Phi be the **pulled complete Dirichlet solution map**, A_Phi the pulled weak operator, `qtilde=q_Phi composed Phi`, and `J=J_surf`. Using the same trace lift, the unsplit comparison is

```
g_Phi=qtilde phi0+i r0/(4J conjugate(qtilde)),
K_Phi−K0
 =C P_Phi(g_Phi−g0)
    −C A_Phi^−1(A_Phi^ext−A_0^ext)P_0 g0.              (Tr)
```

The second line follows by solving the zero-trace difference equation. It preserves possible cancellation between the boundary-data change and the operator change; W3's `C_K H0 ||Phi−I||C6` splits them. In a block the same advantage may occur only after summing the weighted defects. Here J is cumulative physical area; separately `qtilde=|D Phi^−T nu0| partial_nu0 u_Phi`. Substituting J for that scalar factor is invalid.

## 4. What is paid, what failed already

W3b (1) uses the **realized** old selector to pay old increments with the four powers `N*^−14, N*^−9, N*^−11, N*^−15`. W3b (8)–(13) pays
`||R0||Y2/e0≤B2,0=(B2−+S_Y2)/q*`, with all new observer/kernel ratios. Those are useful inherited relations. They do not attach an N* negative power to (T)'s new approximate inverse.

In particular the following are already failed W3 attempts, not fresh mechanisms:

- Replacing an old standalone H4 price by the selector-correlated increment and then claiming fresh-control entry.
- Using W2 C6 smallness to bound all higher kernel/chart derivatives uniformly. The actual `G_j` contains `alpha A_h,j N*^(j−7)`.
- Subdividing the same oscillatory family without paying the increase in its certified cost per weight `e0[A_h,6 N^7/delta+(A_g,6/2)N^10+P6]`.
- Extending the deliberately small P5 schedule. Its total travel class has a proved residual floor; that cap is not the whole admissible budget.

The conservative fresh-price rows remain

```
e0 P6_cert ≤ eta6/3,
(M2,0/2)e0(P1_cert)² ≤ 1/1024.
```

They are sufficient tests, not necessary conditions. Even their proof would leave the other frequency bounds, integer intersection, mixed terms, full graph/path checks and endpoint data. Failure to obtain them establishes neither an opposite inequality nor a physical obstruction. The ordinary branch must be assessed with actual phi norms and no manufactured carrier.

## 5. Smallest credible quarter-target price assignment

Ask a worker for a **fixed-target, separate-component forward certificate**, not a universal cheap controllability theorem. At D0 set `K_o phi=Obs E(q0 phi)` and `K_p r=(i/4)Obs E(r/conjugate(q0))`, on the actual supported real H4 spaces, with the r space physically mean zero.

Find explicit forward-defined `B_phi,B_r` such that, for every real `xi in Y*`,

```
|xi(T_eff)| ≤ (e0/128)||xi||Y*
               +B_phi ||K_o*xi||_(H4_0)*
               +B_r ||K_p*xi||_(H4_0,mean0)*.          (P)
```

The intended proof input is the exact functional (T), the source's linked matrix solve and the complete adjoint pairing above. Budgets must come from that estimate or a constructed witness, not be defined as the least norms of successful controls. The same separation argument already in W1 turns (P) into a pair with separate H4 bounds and error e0/128. Density-correct smoothing can use another e0/128, after which the optical correction remains within the existing 3e0/128 total allowance.

To be a carrying improvement, the worker must return the **same pair's** separate smoothing costs, in particular a useful bound on `||phi0||C6` and on the phase/carrier derivatives actually consumed. Reproducing (P) with both budgets equal to the old `e0 Bhat_q` is no progress. If the ordinary nonlinear row is the bottleneck, estimate the actual-direction curvature from §3.4 on its whole segment instead of immediately multiplying full norms again. This is a price lemma only; it does not claim unit-weight realization or halving.

## 6. A second, concrete source-family probe for main

This is a bounded alternative, explicitly **not a completed W4 theorem**. It seems more concrete than another attempt to suppress the new price by N*.

Affc (S2)–(S9), §§3,6–8 specifies a finite physical family on the **same frozen design**:

```
sigma_w(t)=1+t,  sigma_±(t)=1+x_±(t),
beta_p(t)=beta_p(0)+mu_ch^−1 log sigma_p(t),
(A_t−ikG_t)rho_t c0=b_t,
Re Z(h,beta(t),u_h(t))=t_h² A_t,
R_src(t)=(1−t)s² L+O_Y(s³).
```

The two balancing variables preserve the fixed feedback condition; the six real roots remain on their unique original branch. Full physical transfer is uniform on the preselected `K_beta×K_A`. W1 explicitly retained those boxes and their h thresholds, rather than selecting h for only an isolated scalar error.

A candidate new path can reverse the actual W2 path from D0 to D−, then follow this family to a preassigned finite t, keeping `B=B_af`. This is a **new charged path**, not a rewrite of the W3 prefix. It uses the source representation only after returning to the body/family for which the transfer was proved. It must retain n,h, original feedback, routes, all channels, all source columns, and the same root branch. It does not authorize a new seed.

The fixed-B endpoint comparison to test is particularly explicit:

```
R_B(t)=Obs(U_Baf−U_D(t))
      =Obs(U_Bini−U_D(t))−I_B,
||R_B(1)||X ≤ C_R s³+Eplus(h)+||I_B||X,
||I_B||X ≤ a v0+M a².                                (F)
```

Compare (F) with the **actual W4** e0, using the W1 lower factor and the actual W2 selector, not merely the loose `tau*≤1/4`. This is a finite residual test with no fresh approximate-control inversion. The quarter-target need not be attained by this alternative; W4 permits another finite real path if the same half-block goal and all costs close.

Its geometric price is genuinely different from the quarter-target's mollifier price. Affc (8.2) gives the conservative radius velocity
`v_j(h)≤C_j h^(2−2j) sup|beta'|`; (8.3)–(8.5) retain the six-root derivative, composition and inverse costs. These are finite but can be large. A worker must either compare the complete reversal-plus-family debit to a proved admissible budget, or give the expressly permitted more precise path-safety certificate. It may not set a safe budget equal to the cost of a successful path by definition.

Required checks are: identity of the retained family and same h; fixed-B separation throughout; reverse-path Eulerian costs and all new family costs; complete outgoing45 and incoming56 inverses on the consumed portions; actual moving q/area charts and nonzero supports; which ac6 auxiliary tests are used along the path; and a fresh block-end strong-observation/control certificate. Affc's complete forward family, positive reach/channel bounds and actual q charts are promising inputs, not a substitute for this reconciliation. The old finite-endpoint floor belongs to its old fixed outer target and cannot simply be transferred to B_af.

I have not proved (P), certified a new curvature/transport bound, or completed this family comparison. The deliverable is the exact surviving correlations, parameter provenance, and these bounded worker questions. No new carrying estimate or finite-halving result is claimed.
