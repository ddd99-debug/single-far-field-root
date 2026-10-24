Correction-interface audit — W5 helper sub1, 2026-10-24

Status: **applicability/proof-architecture advice only**. All four W4 candidate files remain AUTHOR/UNVERIFIED. This is not an independent correctness review, a new theorem, or a fact submission. The earlier `SOURCE_INTERFACE_REPORT.md` is the inherited source-interface baseline (main's finding `a32cbeb5ff22d966`); its missing useful actual source secant or target projection remains missing here.

The drafts contain two materially different **candidate certificate mechanisms**: optical completion removes one real component from the nonlinear-error test, and H4 safety changes the regularity norm in which a proposed path must be small. Their loaded formulas also preserve useful correlations before taking norms. None constructs a targeted correction at `D_in` or a later source point, and none supplies a favorable current-state comparison. They can support a correction after source preconditioning; they do not themselves provide that correction or a second source-contraction estimate.

Below, `A` means `materials/W4_FIXED_3e77d17/project/results/max2/DIRECTIONAL_CURVATURE.md`; `S`, `M`, and `P` mean respectively `SAFETY_CERTIFICATE.md`, `MARGIN_ADDENDUM.md`, and `PRICE_AND_WINDOW.md` in the adjacent `results/max4/` directory. References are to those local originals.

**The actual correction input.** Let `E_*=D_src(t_*)`, `3/5<=t_*<=1`, be a specified actual source point, with `R_*=Obs(U_B-U_E*)` and `e_*=||R_*||X>0`. The source author must supply the actual residual information needed to select this point; the leading line `S[(1-t_*)l-bw]` alone is not that input. In particular, the fixed outer offset and the actual source error cannot be replaced by a freely chosen observation-space correction.

Given a target `T_*` qualified by the chosen consumer, the missing control is a real supported pair on the **current** nonzero-q patch,

\[
K_* = \operatorname{Obs}\left[E_*^+(q_*\phi_*)+
              \frac{i}{4}E_*^+(r_*/\overline{q_*})\right],
\qquad \int_{\partial E_*}r_*\,dS_*=0,
\]

whose actual response approximates `T_*-R_*` with the required accuracy and affordable realization. For the unchanged quarter-target example the draft's interface is

\[
T_* = e_*V/(4\|V\|_X),\qquad
\|R_*+K_*-T_*\|_Y\le 3e_*/128.                 \tag{C-target}
\]

The optical tangent deficit is `Pi_*(T_*-R_*)`, where `Pi_*` is built from the current scattered field's functional `ell_*`. The normal mismatch must also fit the full target tolerance; projecting the target does not establish (C-target). Real ordinary controls and physically mean-zero phase controls give `ell_*(K_*)=0` in A's proposed interface. The Riesz vector defining `Pi_*` is not an additional illumination or a realizable wall control. Ordinary-only realization (`r_*=0`) is not supplied by these drafts. When phase is needed, it must be realized by the complete finite carrier/compensator construction, not by inserting its observation vector directly into the physical field.

This separates two tasks: source preconditioning identifies a smaller or better-oriented **actual deficit**; the correction must lift that deficit through current physical controls with a useful price. Neither mere finiteness of the source derivatives nor mere existence of a finite control inverse provides the needed quantitative link.

**What differs in the loaded formulas.** The following are the drafts' structures, written with a proposed current base `E_*`; their hypotheses must be reinstantiated there. They are not newly paid estimates.

| Structure | Actual load and quantity tested | What it does not supply |
|---|---|---|
| Source interface, earlier report | After the common pullback is justified, the residual secant is `O A_t^{-1}(A_t-A_in)u_in`, with the original fixed plane load. The useful test concerns this actual increment, or its target projections, after comparison with the source model. | No sign, small normalized remainder, or useful target projection follows from invertibility. The retained safe source path need not lie in a single small Neumann perturbation ball. |
| S §§2–4, (S3)–(S8) | With `mathcal T_*` the reference forcing solver, `N_b=mathcal T_* Delta L_b`, `D_b=||mathcal T_* Delta L_b u_*||H4`, and `w_b=-(I+N_b)^(-1)mathcal T_* Delta L_b u_*`. This is the full field increment, measured strongly enough to control the scalar conormal. | Small useful observation error does not pay this H4 quantity. A finite `D_b` does not make the conormal perturbation smaller than its remaining margin or produce a target-directed response. |
| A §3, (3.1)–(3.4) | With `S_*=A_*^{-1}`, `Delta=A_rho-A_*`, `T_rho=S_*Delta`, and `u_1=-S_*A_1[rho]u_*`, the predictor load is `z_rho=S_*[(Delta-A_1[rho])u_*+Delta u_1]`. The nonlinear observation defect is `-Cobs(I+T_rho)^(-1)z_rho`. | This is the error **after subtracting the genuine first response**, not the total secant or the full safety load. Smallness of its leading observed term does not remove the recoupling tail. |
| A §5, (5.1)–(5.2) | The phase/ordinary defect uses the signed finite difference `V_J(p+v)-V_J(p)` before its norm, together with both resolvent tails. | Neither a bound on the total linear response nor a pure-ordinary curvature estimate bounds all phase/ordinary interactions. Leakage and the complete phase nonlinear terms remain. |

The common feature is a complete reference inverse acting on an actual coefficient defect and actual loaded fields. The distinct features are the subtracted predictor and the measured norm/projection. Applying A to a source path would require its actual path derivative/predictor and valid graph/inverse hypotheses; the source model slope `-Sl` cannot simply be identified with `DO_*(0)phi`. Repeating either resolvent identity without a favorable comparison does not advance the earlier source interface.

**The exact unpaid correction tests.** A's optical completion (A §2, especially (2.1)–(2.6)) is a substantive proposed conditional relation: with its optical reserve, target-response bound and whole-path legality, a bound on `sup ||Pi_*[O_*(rho(u))+lambda(u)K_*]||Y` completes the missing real normal component. It does not prove the projected bound or path safety.

For an actual ordinary-only quarter-target pair, the sharper sufficient response test is exactly A (4.6), now at the new base:

\[
B_{\rm dir,*}(1,\phi_*)=
 \|\Pi_* C_{\rm obs,*}z_{2,*}\|_Y+
 \frac{C_{\Pi,*}}{1-\theta_*}
       \sup_{0\le u\le1}\|\chi_{u,*}\|_{V_w}
 \le e_*/160.                                             \tag{C-response}
\]

Here `z_2,*` and `chi_u,*` are the three-reference-field expressions in A (4.1)–(4.3); the recoupling term is retained. The inequality is unproved for any target-accurate current-state control in the read packet. The finite-vector-plus-tail certificate (3.4) is another possible way to pay the projected path bound, not a payment already made.

For safety, S (S10)–(S11), **with M's reductions**, proposes a current allowance `eta_H,*`. On the ordinary path the unpaid sufficient test is

\[
\|\phi_*\|_{H^4}=e_*p_{H,*}\le\eta_{H,*}.          \tag{C-safety}
\]

This is P (P8). The `eta_H,*/3` row in OPEN-H/P6 reserves room for the other two graph components in the carrier branch; it is not an obligatory loss for a pure ordinary graph. The coarse ordinary response alternative remains `(M_2,*/2)e_*p_1,*^2<=1/128`. A verified use of (C-response) could replace that response sufficient test, while safety remains separate.

The more directional safety option retains the following unpaid whole-path comparison from S (S8):

\[
\sup_u C_{\rm mul,*}\left[
 \|a_{b(u)}-1\|_{C^1}Q_*+
 \|a_{b(u)}\|_{C^1}C_{\rm tr,q,*}
 \frac{\|\mathcal T_*\Delta L_{b(u)}u_*\|_{H^4}}
      {1-\|\mathcal T_*\Delta L_{b(u)}\|_{Z_4\to Z_4}}
 \right]<\epsilon_{q,*}.                              \tag{C-q}
\]

It also requires a positive denominator, the separate outgoing45/incoming56 weak-inverse tests, actual geometry tests, and all other consumed eligibility conditions. It replaces the coarse conormal majorant, not the entire safety proof. M requires both physical inverse norm-conversion slack and the extra moving-cap/corridor margins. None is supplied by an optical observation projection.

For a phase pair, A (5.2) instead leaves, at unit weight `delta^2=e_*N`,

\[
 C_{\rm leak,L,*}N^{1-L}/\delta+C_{\rm osc,*}/(2N)
 +C_{\rm nl,*}\delta N^6+B_{\rm mix,*,path}/e_*\le1/160. \tag{C-phase}
\]

The full path and auxiliary mixed segments must satisfy safety, including P's H4 majorant `G_H(N)<=eta_H,*`, and `delta N^3<=1`; there must be an actual finite integer choice. Retaining P's original coarse allocation leaves OPEN-H, `(M_2,*/2)e_*p_1,*^2<=1/1024`, and `ceil N_min(e_*)<=floor N_max(e_*)` unpaid. If the sharper mixed defect is used, only the rows it actually replaces may be changed; the other carrier restrictions remain. P (P2) reduces the same-scale high-order mollifier loss to `sigma^{-(m-3)}` for `m>=4`, but the resulting Eulerian costs remain charged by (P7)/(S12). Neither that improvement nor replacing C6 smallness by H4 smallness proves that a current useful window is nonempty.

**What must change at the new base.** All four drafts are formulated at the old W2 endpoint. At `D_in`, the accepted W4 endpoint data provide the starting interfaces described in the earlier report; they do not certify these alternate drafts there. At a later `E_*`, independently bind the needed outgoing45/incoming56 inverses and physical norm conversions, actual unit-plane field and scalar q, supported density/reciprocal charts, remaining zero/nonzero and cap/corridor/gap margins, and finite higher kernel/DtN inputs. Rebuild the control, optical functional/projection, predictor fields, `M_2/M_3`, forcing constants, extension constants and safety radius from that state. Check A's optical reserve `gamma e_* C_W/m_B<=1/512`: the fixed-B quantities retain their identities and the smaller W4 endpoint residual improves this particular test, but a chosen later state needs its own residual bound. The inner-body quantities and normalized strong price `||R_*||Y2/e_*` change. A smaller residual alone need not improve the resulting control or safety ratios.

Use the actual W5 source map `Theta_*=Phi_src(t_*) Phi_src(3/5)^(-1)`. A local correction `Psi_u` produces the global map `Psi_u Theta_*`; its area Jacobian composes with the source Jacobian, and its Eulerian debit is added to the source debit. Local rebasing does not reset the W5 ledger. Keep the scalar normal factor distinct from the physical area factor. After a general correction, resuming the retained source family requires a proved matching/connection.

Local and global targets must also be compared. P's conditional quarter-target conclusion is `7e_*/32<=e_out<=9e_*/32` with its stated angle. To use that conclusion for W5, the actual source point must also satisfy `9e_*/32<=e_in/2`, equivalently `e_*/e_in<=16/9`. At `D_in` the ratio is one; it cannot be silently reset at an intermediate state. Another target uses its own paid terminal comparison. Endpoint Y2 normalization, actual next-control prices and the chosen consumer's positive-step qualification must be rebuilt. This one-source-segment/one-correction architecture introduces no multistep control transport, so max3 is not needed.

**First narrow question that could add carrying information.** Once the existing source author and consumer supply a named actual `E_*`, a qualified target and the required tolerance, ask a correction author:

> Can the particular optical-tangent deficit at this state be lifted by one real supported ordinary control `phi_*`, with the full target accuracy and the independently fixed bound `||phi_*||H4<=eta_H,*` both proved? For the unchanged quarter target these are precisely (C-target) with `r_*=0` and (C-safety). Give the actual construction and its linked source-dependent price, not another arbitrary-target inverse-norm formula.

An affirmative answer would supply a **new current-state control/safety relation**; (C-response) would remain explicitly unpaid. It would be different work from deriving the source secant or deciding the residual/angle consumer. If ordinary realization cannot be obtained, that does not prove ordinary impossibility: identify the actual missing phase component before considering the full phase window. A target-specific (C-q) payment can replace the coarse conormal part when justified, but still needs the separate safety conditions.

The read drafts give no such target-specific lift or bound. Without a named current state and an actual control paying a displayed comparison, rebasing their symbols merely reproduces OPEN-H and the projected-defect line. This audit therefore adds an applicability distinction and a concrete next interface, **not a new W5 carrying estimate or a physical obstruction**. No worker assignment is made here.

Reading scope: directly read A §§1–6 and §8 (lines 1–475 and 586–605); its §7 diagnostic proof was not read or used as a correctness/exclusion result. Directly read S, M and P, including their margin and endpoint clauses; external dependencies were not independently reviewed. Read the earlier local source-interface report, affected PROBLEM clauses and current guidance. No max3 file, worker memory, other project, external source, computation, new actor, submission or shared truth-store mutation was used. The only new artifact is this report.
