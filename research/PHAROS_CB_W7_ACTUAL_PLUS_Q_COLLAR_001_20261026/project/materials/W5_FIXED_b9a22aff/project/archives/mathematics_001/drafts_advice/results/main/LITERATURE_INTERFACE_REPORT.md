# W5 literature and inherited-method interface report

2026-10-24. Helper sub2. **Exploratory advice only; no fact, review, or new acceptance.**

The useful literature supports differentiating the complete physical problem and retaining its actual loading. It does **not** supply the missing small, correlated error estimate or an affordable correction for this frozen instance. The most direct next interface is already present in the inherited construction: combine the complete weak resolvent identity with the retained six-root equation, then estimate the signed source increment before taking separate norms. If a wall correction is needed, first make its target optically compatible at the actual intermediate body and then price an actual real control and its finite realization.

This report keeps the fixed task in [PROBLEM.md](../../PROBLEM.md): start at `D_in=D_src(3/5)`, fixed current `B`, the same unit plane wave, `k,d,n,h`, root branch, parameter boxes, complete fluid domain, and original `X,Y,Y2`. No source floor or generic impossibility search was undertaken. No literature result below settles the second halving.

## 1. What was reused and what was newly inspected

The local W4 [SURVEY](../../materials/W4_FIXED_3e77d17/project/literature/SURVEY.md), [main reading ledger](../../materials/W4_FIXED_3e77d17/project/control/MAIN_READING_LEDGER.md), six relevant shape-paper notes, Runge note, and helper reading/source maps were reused. These are reading records and advice, not new verification. Targeted source inspections covered AFFC §§4,6 and the derivative/full-inverse part of §8; W4 submitted proof §5; W3 author's optical/control interface; and W4's **unverified**, old-`D_W2` directional-curvature draft §§1–4. The entire historical corpus was not reread.

The accepted W4 result remains `bd62f7fad5a34b2f` with its stated historical-premise scope. This helper did not obtain a new native fact readback or independently audit that result. Neither the inherited source registration status nor the status of A/B/S drafts changes.

New paper: Kirsch (1993), downloaded and read selectively, including a visual check of Theorem 2.1 where OCR omitted its boundary condition. Harbrecht–Hohage (2007) was inspected selectively through the author's PDF in the browser; shell PDF retrieval failed and no HTML response is mislabeled as a PDF. No existing W4 PDF was downloaded again. Exact sections, versions, searches, and failures are in the [reading ledger](../../literature/notes/W5-LITERATURE-READING.md).

## 2. Precise existing sources and the interface they offer

| Source | Result/mechanism worth using | Transfer boundary in W5 |
|---|---|---|
| [Spence–Wunsch, 2203.10270v2](https://arxiv.org/abs/2203.10270v2), Thm. 1.1 | Complete weak inverse under relative coefficient perturbation; exact sphere DtN | Bound the actual inverse and norm conversions. No nontrapping assumption or favorable reserve is supplied. |
| [Dölz–Henríquez, 2305.19853v2](https://arxiv.org/abs/2305.19853v2), Assumptions 2.8,4.4; Cor. 4.8–4.9; Lemma 4.10 | Combined-field solution dependence, including the changing trace of the fixed plane wave | Its affine charts and holomorphy do not automatically apply to the nonlinear retained root/rounding path. Pointwise far-field output is not the whole `H2` observation certificate. |
| [Costabel–Le Louër, 1105.2474v2](https://arxiv.org/abs/1105.2474v2), Cor. 4.6, Thm. 4.8 | Differentiate kernels, area and geometry together; separated observations | Keep density/normal/area correlations; pay full-solver and strong-trace estimates separately. |
| [Kirsch (1993)](https://doi.org/10.1088/0266-5611/9/1/005), Thm. 2.1 | Real shape derivative for a fixed incident plane, via the complete exterior Dirichlet problem | Local response characterization, not target controllability, safe travel, or finite halving. [Focused note](../../literature/notes/Kirsch-1993-domain-derivative.md). |
| [Ivanyshyn–Kress–Serranho (2010)](https://doi.org/10.1007/s10444-009-9135-6), Thm. 3.3 | Eliminate the density increment jointly with the shape increment | Their single-layer inverse excludes an interior Dirichlet eigenvalue. Transfer the elimination to the full weak/combined-field solver, not that assumption. |
| [Harbrecht–Hohage (2007)](https://num.math.uni-goettingen.de/hohage/obstacle3D.pdf), §2, Thm. 3/§5 | Real shape adjoint and target-dependent regularized Newton construction | Far-field `L2` setting and stated topology differ; use W3's full incoming dual for the actual `X` target. [Focused note](../../literature/notes/Harbrecht-Hohage-2007.md). |
| [Rüland–Salo, 1708.06307v1](https://arxiv.org/abs/1708.06307v1), Thm. 3, §4 | Extended-target Runge construction; retain actual singular coefficients before a coarse estimate | W3 already uses the analogous extension/propagation mechanism. A new estimate needs the actual real balanced operator's coefficients and smoothing cost. |
| [Bao–Ma–Lai–Li, 2501.03719v2](https://arxiv.org/abs/2501.03719v2), Thm. 3.3, §5.1 | Recursive full shape derivative boundary problems | Reconcile graph versus sequential-flow acceleration and all mixed terms; no finite remainder price follows from the recursion alone. |

The additional inherited [2610.14888v1](https://arxiv.org/abs/2610.14888v1), Theorem 3.1, treats non-affine shape dependence of the Calderón projector on a compact `C1,1` family. Its simply connected bodies and connected-boundary hypotheses must be checked; a projector is not the full Dirichlet inverse. This is a calculus alternative, not a reason to replace the existing complete weak formulation.

Detailed assumptions for the main dependence sources and the key analyticity distinction are in [W5-correlated-parameter-interface.md](../../literature/notes/W5-correlated-parameter-interface.md). The original W4 notes remain the precise inherited reading record for sources not newly reread in full.

## 3. Same-root dependence: use the inherited exact system

AFFC §6 explicitly distinguishes two statements:

1. At **fixed positive** `h`, the rounded geometry, complete weak operator, pulled moments and unique root are smooth in parameters. Local roots agree because they remain in the same contraction ball.
2. The normalized physical source approximation is a **uniform C0** statement on the fixed parameter box. Its anchored error is bounded by twice the uniform error; it is explicitly not differentiated.

AFFC (8.4)–(8.7) and accepted W4 proof §5 give a finite recipe for coefficient derivatives, moment-Gram derivatives, complete complement derivatives, implicit root derivatives, and full inverse reconstruction. Thus existence of parameter derivatives need not be rediscovered. Their *useful size and correlation* are the unpaid part. In particular, the full inverse contains the retained resonance scale `t_h^(-2)` with `t_h=h^3 exp(-mu/h)`; a finite bound need not be comparable to `e_in`.

Use the exact chain

`(beta(t), A_target(t)) -> same root u_h(t) -> full pulled operator A_t -> actual plane-loaded field -> observation`.

Do not freeze the root during channel differentiation. Do not differentiate a three-column surrogate while suppressing the complement, moving moment coordinates, third coefficient, or the actual loading. In a normalized Schur implementation, retain together the inherited relations `G_h=F_h* F_h`, `b_h=4pi F_h(-d)`, the root equation for `Re Z`, and the complementary field. They constrain the variations of the matrix and right-hand side; treating those variations as independent worst-case inputs loses the proposed benefit.

### A finite-difference interface that does not differentiate the asymptotic remainder

The following is a **candidate worker interface**, conditional on the complete fixed-space identifications and estimates. Let `t0=3/5`, pull the actual source family back by `Theta_t=Phi_src(t) Phi_src(t0)^(-1)`, and denote its complete weak operator and total field by `A_t` and `u_t`. The map fixes a neighborhood of the artificial sphere, so the original sphere load `f_p` and separated observation operator `C` are fixed:

\[
 A_tu_t=f_p,\qquad
 u_t-u_{t_0}=-A_t^{-1}(A_t-A_{t_0})u_{t_0}.
\]

With the problem's residual convention this gives the signed combination to estimate:

\[
 \epsilon_t-\epsilon_{t_0}
 =C A_t^{-1}(A_t-A_{t_0})u_{t_0}+(t-t_0)S l. \tag{I}
\]

Once actual fixed-`h` differentiability is established in the required spaces, its differential version is

\[
 \epsilon'_t=C A_t^{-1}A'_t u_t+Sl. \tag{II}
\]

The useful object is the **sum** in (I)/(II), not the separate bound `||C|| ||A_t^-1|| ||A'_t|| ||u_t|| + S`. The root derivative enters `A'_t`. If another representation has a varying load or observation, keep its `f'_t-A'_t u_t` and `C'_t u_t` terms instead; the physical plane is fixed even when its pulled wall trace changes.

Identity (I) only needs the two complete inverses. It does **not** require the whole retained source interval to lie in a newly imposed Neumann ball. W4's independently safe source family can be used at its actual scope. Relative Neumann estimates become relevant if a new all-wall path needs a new safety certificate.

### The exact quantitative row still needed

Set `delta=t-t0`, `E=epsilon_t-epsilon_t0`, and `A=R_in-delta S l`. Then the endpoint test is

\[
 \|A\|_X^2+2(A,E)_{X,\mathbb R}+\|E\|_X^2
 \le e_{\rm in}^2/4. \tag{H}
\]

If the old `V,mu` consumer is retained, also pay

\[
 (R_{\rm in},V)_{X,\mathbb R}
 -\delta S(l,V)_{X,\mathbb R}+(E,V)_{X,\mathbb R}
 \ge\mu\|V\|_X\|A+E\|_X. \tag{D}
\]

These rows may benefit from signed pairings even when a uniform `Y` bound does not improve. Positivity of the final residual remains separate. No inspected paper supplies either row for the frozen data. The source travel price remains the favorable `delta C_src,m`; it is not free budget for a different wall direction.

## 4. Target correction: optical compatibility precedes control and realization

At an actual intermediate body `E_*`, write `R_*=Obs(U_B-U_E*)`, `e_*=||R_*||X`, and use its own `q_*`, optical functional `ell_*`, solvers and atlas. The inherited full FF4 identities give

\[
 \ell_*(R_*)=\gamma\|F_{R_*}\|_{L^2}^2,
 \quad \ell_*\big(\operatorname{Obs}E_*^+(q_*\phi)\big)=0
 \quad(\phi\text{ real}),\quad \gamma=k/(16\pi^2).
\]

A secant between two physical fields is therefore not generally an exact first-order ordinary shape response. The defect is quadratic in the actual far-field difference. It is neither a new physical obstruction nor a license to ignore the defect.

W3 §2 already supplies the appropriate correction. For a chosen residual target `T_*`, set `Z=R_*-T_*`, keep the fixed outer response `W=Obs E_B^+(i q_B)`, and form

\[
 Z_c=Z-\frac{\ell_*(Z)}{\ell_*(W)}W,
 \qquad \ell_*(Z_c)=0.
\]

The denominator satisfies the inherited bound `ell_*(W)>=m_B-2 gamma C_W e_*`; verify its reserve at the actual state being used. At `D_in` the accepted descending-endpoint reserve is available. At a later nonmonotone intermediate state, it must be checked again. `W` here defines a target correction; it does not authorize moving `B` or changing illumination.

Next construct a real supported pair for the actual operator

\[
 K_*(\phi,r)=\operatorname{Obs}E_*^+(q_*\phi)
       +\frac{i}{4}\operatorname{Obs}E_*^+(r/\overline q_*),
 \qquad \int_{\partial E_*}r\,dS=0,
\]

with `K_*` approximating `-Z_c`. The mean is with physical area. W3's incoming56/dual construction is the relevant full-observation mechanism. The external shape-adjoint literature suggests retaining the actual target-normal-trace product, but does not replace those `X,Y` and physical-density identities.

**Two separate unpaid prices remain.** First, the target-specific real control norm, support/smoothing and `q_*^-1` prices. Second, realization of this response by a complete legal finite wall path with all mixed errors and actual Eulerian costs. An ordinary-only control is not furnished merely by projecting onto `ker ell_*`; if `r` is nonzero, its finite realization still has the carrier/mixed/window obligations of the chosen mechanism.

The old unverified [directional-curvature draft](../../materials/W4_FIXED_3e77d17/project/results/max2/DIRECTIONAL_CURVATURE.md) is useful as an organization of the second price: a full loaded predictor defect, finite resolvent powers and tail, and optical completion of the projected error. Its actual fields, inverse, projection, safety neighborhood and `B_dir` must all be rebuilt at `E_*`. Its condition `B_dir(1,phi)<=e_*/160` is **not** established for a target-accurate ordinary control here. A small observed leading defect does not eliminate later resolvent recoupling. See the [optical note](../../literature/notes/W5-optical-target-interface.md).

## 5. What transfers, and what should not be imported

- The complete fixed-load resolvent/implicit-root calculus is directly aligned with the missing correlation. Generic analyticity is auxiliary, not a new smallness estimate.
- A boundary-field/density elimination keeps the physical constraint while varying the shape. Recompute or exactly characterize the physical density at the new body; a freely updated density is not the actual solution.
- An actual-target adjoint or singular-coefficient estimate can improve a selected direction. No paper supplies a uniform lower bound on its useful gain relative to safe `C^m` travel in this instance.
- Far-field `L2` density statements do not imply density in `H2(S2)` plus annular `H2`. Evaluation at `d` is continuous in the latter, while it is not a bounded functional on `L2`; the optical constraint therefore cannot be transferred by an `L2` density slogan.
- Neither smooth finite-order dependence nor a compact parameter interval supplies the normalized derivative error automatically. Cauchy bounds need a quantified holomorphic neighborhood, and holomorphy in an ambient deformation does not make a merely smooth parameter path holomorphic.
- Exterior uniqueness is not a single-layer inverse theorem. Retained resonance does not justify dropping full modes or assuming the interior eigenvalue exclusions in the Huygens formulation.
- The fixed-source safety class can pay its own continuation; a new all-wall correction needs an independently justified safety class and, if the source family is used afterward, an actual matching point or paid connection.

## 6. Bounded next questions for the main author

1. **Source correlation:** on the already safe interval, bound (I), or just its two signed pairings in (H)/(D), from the exact weak/root/moment equations. A useful result must display the surviving cancellation and its constant at the fixed `h`; restating that all derivatives are finite does not pay this row.
2. **Only if a specific component remains:** at an explicit source endpoint, form its optical-compatible target and test the actual ordinary or balanced real control against one full finite predictor/safety certificate. Rebase all local fields and densities there, preserve the global map from `D_in`, and express the final bound relative to `e_in` rather than silently substituting `e_*`.

No numerical computation was necessary for this survey. A later concrete evaluation, if wanted, belongs to a worker through `pharos compute`; it would need an explicit full-operator truncation/error certificate before serving as proof evidence. No actor was spawned, no worker was assigned, no fact/review was requested, and no outward publication occurred.

**First unpaid arrow:** useful correlated control of the complete source increment (or an actual target correction with safe finite cost), sufficient for (H) and the selected successor's real endpoint conditions. The literature identifies ways to formulate that arrow; it does not pay it.
