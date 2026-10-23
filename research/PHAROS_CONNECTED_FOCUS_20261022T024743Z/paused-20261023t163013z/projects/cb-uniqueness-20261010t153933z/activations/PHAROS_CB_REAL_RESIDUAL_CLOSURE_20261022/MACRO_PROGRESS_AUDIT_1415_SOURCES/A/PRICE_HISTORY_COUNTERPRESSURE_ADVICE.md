**Price history counterpressure — sub65**

ADVICE_ONLY. execution_backend: PHAROS. 2026-10-23 UTC.
Bounded source comparison for the existing N51 task; no new theorem or gate.
GM `915c56cffd56f670` and the preceding whole-N50/interface advice are retained
at advice scope. Fresh native GM readbacks still mark N39 `208a2ff907c5b985`
and N40 `67e790354eab40dc` **unverified**, with `fact_id=null`.
N50, R22 and R39 are used at their exposed candidate scopes below.

**Judgment.** A bounded test of growing-radius thick-exterior chains is
substantively justified by the changed target/domain inputs. “Use adaptive
balls” alone is not new: N40 already did that and proved a broad product
ceiling. The new test must exploit the paid early-state relative target norm,
the fixed separated source/pairing spheres, and expansion out of the shrinking
launch cap. N40's explicit bulk construction capped every radius by the seed
radius; its multiscale terminal part approached the old source wall. It did
not price this new cap-to-bulk interface as the design changes. No favorable
design dependence follows merely from that distinction.

**Source key.** Line references below refer to these exact public files.

| Key | Source |
|---|---|
| N39 P | [actual_target_cost_n39/THEOREM_AND_PROOF.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/actual_target_cost_n39/THEOREM_AND_PROOF.md) |
| N40 P | [adaptive_propagation_n40/THEOREM_AND_PROOF.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/adaptive_propagation_n40/THEOREM_AND_PROOF.md) |
| N50 P/S/R | [round50/P.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round50/P.md), [S.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round50/S.md), [RESULT.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round50/RESULT.md) |
| R22 P/S | [FINITE_CHANNEL_H/P.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11r2a/results/real_residual_closure_20261022/FINITE_CHANNEL_H/P.md), [S.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11r2a/results/real_residual_closure_20261022/FINITE_CHANNEL_H/S.md) |
| R39 P | [UNIFORM_EXPOSED_RESPONSE/P.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11r2b/results/real_residual_closure_20261022/UNIFORM_EXPOSED_RESPONSE/P.md) |

**The old negative exponent has lost its premise.** Write
`vartheta_T(a)` for N39's *target* interpolation exponent, to distinguish it
from N50's Gevrey *dual-observation* exponent `theta_G`. N39 P:467–535 obtains

\[
 M_a\le C_I(a)A^{1-\vartheta_T(a)}e_{\rm old}^{\vartheta_T(a)},
 \qquad 1-\vartheta_T(a)=\frac{\log(1+3a/b)}{\log2}.
\]

Here `e_old` is the corrected wall-trace H^(1/2) norm, **not** today's master-X
residual norm. The target is `z=-T-Q sigma_0`, with
`sigma_0=P_rad delta/||delta||_2²`; its larger norm requires a complete inward
continuation through B. The independent absolute amplitude A retains both
forward problems and the scalar denominator. These exact objects are in
N40 P:55–123; this is not a norm-preserving identification with N50's target.

For absolute error `kappa e_old`, the historical price term is

\[
 C(a)\kappa^{-\mu}C_I(a)^{1/\beta}
 A^{(1-\vartheta_T)/\beta}
 e_{\rm old}^{\,1-(1-\vartheta_T)/\beta},\qquad \mu=1/\beta-1.
\]

N39's common-radius count gives `beta < a/g_* < 1-vartheta_T`
(P:537–626). N40 improves its coefficient to
`beta_ad=beta_0 alpha_*^J alpha(q_f)`, with a positive power lower certificate
in `a/(b-a)`, but still `beta_ad <= a/[2(b-a)] < 1-vartheta_T`
(P:385–464, 584–627). Thus its displayed residual power stays negative.
N40 explicitly says that its power estimate concerns **beta**, not the
entire price prefactor (RESULT:60–66).

The current input is different in three concrete ways.

1. **R22 supplies the missing relative information for its early states.**
   Use `s_m=2pi/n` for its mesh and `t` for its path parameter. Its signed
   expansion and full physical transfer give
   \[
   R_t=(1-t)s_m^2L+\mathcal E_t,\qquad
   \|\mathcal E_t\|_{Y^+}\le
   \Delta_m:=C_Rs_m^3+E_+(h)\le s_m^2L_X/32,
   \]
   where `L_X=||L||_X>0` and L are fixed before n,h. Sources: R22 P:315–351,
   562–570, 608–624; S:38–46 confirms the same X/Yplus norms as N50.
   Put `ell=||L||_Yplus/L_X`. Substitution gives the explicit bounds
   \[
   \frac{\|R_t\|_{Y^+}}{\|R_t\|_X}
   \le\frac{(1-t)\ell+1/32}{1-t-1/32}
   \le 2\ell+1,
   \qquad t\in\{0,3/4,15/16\}.
   \]
   The three individual bounds are `(32ell+1)/31`, `(8ell+1)/7`, and
   `2ell+1`. This is source-specific noncancellation, not an absolute
   forward bound divided by a hoped-for small residual. It loses its
   reserve as t approaches 1 (R22 P:953–958), and does not cover a general
   full-wall neighborhood.

2. **N50 needs no inward extension of the target through B.** Its compatible
   target is `Z=-R+alpha Z_0`, with an O(e²) displacement and
   `7e/8 <= ||Z||_X <= 9e/8`. Thus
   `M <= e L_R`, with `L_R <= 2ell+1+C_+ e` at those eligible matched R22
   states. N50 P:529–583 pays its separate scalar denominator by
   `d_D >= m_B/2` when `e <= e_bar`; it does not import N39's
   `||delta||_2^(-2)` correction. N50 propagates below S48 and pairs on
   S47 inside the paid target domain `|x|>46/k` (P:375–439).

3. **The new local dual estimate is in the consumed norm.** N50 P:219–288
   pays `d_lambda <= C_0 Lambda^(1-theta_G) t_lambda^theta_G`, with
   `t_lambda` the dual of its actual supported, radius-rho Gevrey space.
   This replaces the old finite-Sobolev conversion; it is not a new choice
   of `vartheta_T`. N50 P:443–474 then gives
   `B <= C_* M^(1/beta)(eta E)^(-(1/beta-1))`.
   With the relative input, this is **e times a state-dependent coefficient**,
   not the old negative power of e with an independent A.

Consequently `beta > 1-vartheta_T(a)` is no longer the success criterion for
this consumer. This does not assert that the new coefficient remains bounded
as `s_m -> 0`.

**What N40 still says about the proposed chains.** Its general inequality

\[
 \prod_j\alpha_j\le\frac{d_J-r_J}{d_0-r_0}
\]

uses distance to the **actual source surface** and valid outer-ball
containment. The decisive old endpoint has `d_J-r_J <= a`, while the retained
seed has `d_0-r_0 > g_*/2` (N40 P:629–710). It permits detours and variable
radii, so a renamed adaptive chain on that same domain cannot evade it.
The inequality remains valid where its premises hold. But N50's pairing
sphere is a fixed `1/k` inside its source sphere; even its larger receiving
collar is at least `0.8/k` away. There is no corresponding terminal distance
`a -> 0` forced by R22's mesh. N40 itself excludes a different source surface
and a cancellation-dependent target estimate from its stopping conclusion
(P:712–719).

There is a second, easily missed distinction. N40's core uses
`ell_0=min(b,r_seed)` and
`r_a(x)=min(dist(x,boundary(Omega_a)),ell_0)/16`, with
`n_0=n_cross+ceil(2L_path/r_min)+1` (P:335–377). Although independent of a,
this core is **still capped by r_seed throughout**. Its terminal Whitney
chain shrinks from clearance `b-a` to a. A new construction that expands
from a shrinking R22 cap into fixed thick exterior paths would address a
different dependence. Copying N40's capped core would retain the very
launch-radius loss one hopes to remove.

**Costs that survive the changed target.** Here “uniform in h” always means
after fixing the entire finite design and the relevant state family.

| Cost | Exact surviving source obligation |
|---|---|
| Physical launch support | R22 P:406–423 has `lambda_t ~ s_m²`, parameter radius `r_s ~ s_m³`, physical chart singular values between `c s_m^6/k` and `C s_m³/k`, image diameter at most `C s_m^6/k`, and a contained disk of radius `c s_m^9/k`. These are its certificate's scales. N50's Q_b must fit a **nonzero annular subpatch**, avoid other wall sheets, and contain both material/fluid subballs (P:300–328). A disk around the zero is not automatically that subpatch. The actual annular launch radius and crossing factors must be selected; a mesh-independent radius is not supplied. |
| Actual q chart, reciprocal and area | R22 P:638–675 gives the actual annular floor `|q| >= lambda_t r_s/4`, of scale `s_m^5`, and finite inverse/transport bounds. R39 P:599–629 shows precisely where the derivative floor, both all-order chart constants and image margin enter the inverse radius and area reciprocals. N50 P:281–288 retains these in C_0. Normalizing the q coordinates also changes rho and physical area; it is not a cost-free norm identification. |
| Prescribed-radius cutoff | N50 P:142–168 uses a cutoff of order `sigma_G<s_G` and retains `D_r <= C_0 sum_(n>=0)(n+1)(C_1 r)^n/(n!)^(s_G-sigma_G)`. C_1 changes when the coordinate transition width shrinks. Finiteness at every rho does not bound D_rho over designs, and the displayed construction is not a polynomial-cost assertion. Exact balance also retains `I_chi=integral mu chi` (P:170–175). |
| Source-width/profile-width conversion | N50 P:229–288 gives `a_0=s_G(2rho/R_w)^(1/s_G)`, `b=(log2)/2*(tau/(2sqrt(2)R_w))^(1/s_G)` and `theta_G=(b/2)/(a_0+1+b/2)`. The source width tau, chart scale R_w, and cutoff costs must all use this design. `theta_G=1/2` requires the preselected rho to fit tau; h-uniform local regularity alone does not ensure it. |
| Propagation amplitudes and exponent | N50 P:345–398 retains the large-ball amplitudes, crossing, dimension reduction and complete cover; currently `beta=theta_G 2^(-J)`. Replacing the common radius only changes this after an actual growing-radius construction. A logarithmic number of fixed-ratio steps gives a power-small product exponent; N50 subsequently raises the entire price base to `1/beta`. That can still be a very expensive coefficient. |
| Localizing the physical inverse | Thick paths in G_C avoid the thin channels, but their field norms still need payment. R39 P:44–53 supplies the aperture-measure/separated-kernel mechanism; P:128–158 retains two transmission factors locally while allowing a global `1/t_h` term. The S48-source to S45-load conversion and the receiver bounds on the chosen path union remain the precise interface identified in the prior advice. This does not assert a design-uniform full inverse. |

The ordinary control's physical derivatives and output width also remain
priced by N50 P:476–511. The phase realization still consumes the same
`B_r`, carrier frequency and all three terms of N50 R:82–145, including
`B_r/N`, the `B_r^(3/2)N^(13/2)` term, mixed errors and geometry. Those are
N51's existing budget, not additional tasks introduced here. R22 endpoints
move mouth radii and roots (S:143–156), so matching each endpoint's local
inputs to R39 cannot be replaced by citing R39's fixed-knob shape ball.

**One discriminating quantitative worker question.** At R22's actual first
endpoint `t=3/4`, can the proposed cap-to-thick-exterior construction give
explicitly paid `beta_m=theta_G,m Pi_m` and `C_dual,m` in N50 (P28) such that,
for one permitted finite design and the same positive h,

\[
 \Xi_m:=\frac{\log(C_{\rm dual,m}L_{R,m})}{\beta_m}
       +\left(\frac1{\beta_m}-1\right)\log(128/7)
 \ \le\ \log\!\left(\frac{\mathfrak B_{\rm N51}(m,h)}{e_m}\right)?
\]

Here `Pi_m` includes the actual material crossing and all variable-radius
steps, and `mathfrak B_N51` is N51's independently paid **sufficient** joint
input allowance, not a freely chosen reserve. The displayed diagnostic is
just N50's existing `B_cert=e_m exp(Xi_m)`, using
`C_*=2^(1/beta-1) C_dual^(1/beta)` and S10. The useful incremental answer is
the cap-to-bulk radius/exponent ledger and the resulting Xi, retaining the
cutoff/chart/large-ball constants, or the first factor that prevents this
specific comparison. A smaller step count alone does not answer it. Failure
would reject this upper certificate, not supply a necessary price lower
bound for the full ordinary-plus-phase operator.

**Reading record and binding.** I reused the complete public N39 and N40
SOURCE_READINGS/RESULT files and their complete natural reports
[053117Z](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/worker_report/stage11n/20261022T053117Z.md)
and [055827Z](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/worker_report/stage11n/20261022T055827Z.md).
Direct historical proof reads here were N39 P:467–637 and N40
P:12–125, 286–466, 584–760. Current direct reads cover the N50 proof passages
cited above, R22 S:1–181/P:303–430, 545–677, 918–979 and R39 P:30–158,
599–660. I also read the current N51 task, the complete prior price-interface
card, and RUNGE_PRICE_ADVICE:39–69. This is not a new whole-history audit or
a new primary-paper reading claim. The public ledgers retain the precise
accepted A36/710 and R18/0344 scopes; no earlier author's literature-reading
credit is relabeled as my own.

The proof SHA-256 values checked in this continuation are:

| Source | SHA-256 |
|---|---|
| N39 P | `c61612a9f126822818081999d2264337e2da4b915fd67f5da62f8f3d6fe1729b` |
| N40 P | `69e1c63b6c25ce43aac3bc3c0b4731af7297d7c8b1dde260e94498dbc3efaac0` |
| N50 P | `61e3dc91586d994793f42455efe03df6da61e4fddb386dedf88129f15ac21d22` |
| R22 P | `c6cb4aa6f27716a925cf99b022ec82998eff5a4b37519c22834be4ad3f05581a` |
| R39 P | `47e1456ec6162a83841c23e3a2da11c61337e87bafc20419bfd957b55b0b1d4f` |

Only this advice file was written. No computation, new actor, submission,
Goal/control action, frozen-source edit, worker-local-memory read,
other-project access or outward publication was performed.
