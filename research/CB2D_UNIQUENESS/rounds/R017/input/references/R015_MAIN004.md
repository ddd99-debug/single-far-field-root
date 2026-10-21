# R015 MAIN004 — executing the augmented spectral/full-source attack

Date: 2026-10-20 UTC. Verdict: CHECKPOINT. Evidence level of the new calculations: AUTHOR_RESEARCH / D. This is the original main's mathematical stage, not a control, publication, service-verification, or round-stop receipt.

Same main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`; same problem `cb2d/CB2D-R001-20261016`; activation `CB2D-R015-20261020T191423Z-96ce6c64`. T0 and hard end remain 2026-10-20T19:14:23Z and 2026-10-21T01:14:23Z. Requested Astra/ultra; backend weights UNKNOWN. TERMINAL_DUAL_TRACK remains in force. No auxiliary physical incident wave is used.

## 1. Statement, scope, and what was actually attempted

MAIN003 proposed replacing the discontinuous exact-kernel defect by a fixed-space joint equation. This stage EXECUTES its off-root physical closure, rather than again proposing that equation. The object is a positively separated pair of smooth Jordan materials

\[
\overline D\subset\Omega,\quad A=\Omega\setminus\overline D,
\quad\Gamma=\partial D,\quad\Sigma=\partial\Omega.                 \tag{1.1}
\]

The incident field is the original `p(x)=exp(ik d.x)` with coefficient ONE. Let `U_D,U_Omega` and `q_D,q_Omega` be their two actual forward fields and normal sources. All wall normals point from the corresponding material into fluid. Thus the annular outward normal on Gamma is `-nu_D`, and on Sigma is `nu_Omega`. A fixed open probe disk B lies strictly inside D and is protected under the chart below.

The new calculation gives an exact finite-amplitude map from BOTH augmented residuals to the complete physical far-field difference. It also constructs a source-specific off-shell stress test: the entire original source equation can hold while a nonzero body source supplies all of the original plane on B. This is not a physical counterpair and does not disprove the joint equation. Projecting that test through the FULL spectral complement exposes the exact source error that returns.

No general N2, X2, X0, M, U or B is concluded. In particular this smooth strictly nested calculation does not identify hidden X2 fluid fields. It proves no new individual-pair exclusion, near-root, or nonlinear physical step. Its usefulness is a precise decision about the proposed augmented method, including a forward estimate in an honest norm and the failure of the attempted terminal inference.

## 2. Dependencies and fixed-variable construction

The exact source convention is

\[
L=\Delta+k^2,\quad L\Phi=-\delta,\quad
W_D=p-S_\Gamma q_D,\quad
F_D(\theta)=-\int_\Gamma e^{-ik\theta\cdot y}q_D(y)\,ds_y.       \tag{2.1}
\]

This is the unchanged original problem's normalization, reconstructed in the supplied full-source foundations. No Hankel regular part is removed.

Use a reference shell `A0=Omega0\cl(D0)`, its walls `Gamma0,Sigma0`, and a REAL compactly supported C-infinity deformation `Theta=id+V`, identity near B. It preserves embedding, positive separation, and the common core. Put

\[
J=\det D\Theta>0,\qquad A_V=J(D\Theta)^{-1}(D\Theta)^{-T}.
\]

The reference Hilbert space is the complexification of
`H=H0^1(A0;R)`, with energy inner product
`(w,z)_H=int(grad w.grad bar z+k^2 w bar z)`, linear in the first variable. The real self-adjoint operator `T_V=T0+E_V` represents

\[
(T_Vw,z)_H=\int_{A_0}(A_V\nabla w\cdot\nabla\bar z-k^2Jw\bar z).
                                                                    \tag{2.2}
\]

Let P be a fixed finite spectral projection of T0 containing its ENTIRE kernel and any retained near-resonant modes; Q=I-P. Require the actual complement gap and deformation bound from R001 sections 5–6, so

\[
C_V=(QT_VQ)^{-1},\quad
M_V=PT_0P+PE_VP-PE_VQC_VQE_VP,\qquad
w_a=a-C_VQE_Va,\quad a\in(PH)_\mathbb C.                       \tag{2.3}
\]

All of Q is retained. These are not truncated angular equations. Realness of the coefficients preserves the two real phases; a is complex only to encode those phases. The complement condition is an optional chart assumption, not a new hypothesis on the original arbitrary-pair target.

R001 proves `T_V w_a=M_V a`, not merely an equivalence at zero. Write

\[
r=M_Va,\qquad D_0=-\Delta_{A_0}+k^2,\qquad
f_r(\Theta y)=-J(y)^{-1}D_0r(y).                              \tag{2.4}
\]

Here D0 acts on the finite smooth reference eigenfunction sum r, not on a boundary distribution. Directly testing (2.2) gives the crucial off-root equation

\[
u_a=w_a\circ\Theta^{-1},\qquad
Lu_a=f_r\text{ in }A,\qquad u_a=0\text{ on BOTH walls}.       \tag{2.5}
\]

Indeed `(r,z)_H=int D0 r bar z`, whereas integration by parts in (2.2) gives `-div(A_V grad w_a)-k^2Jw_a=D0r`. The pullback of `L u_a` is `J^-1[div(A_V grad w_a)+k^2Jw_a]`. This proves the MINUS sign in (2.4). Smooth elliptic regularity gives smooth u_a up to the two smooth walls. It uses no inverse at an interior resonance: those modes remain in P.

If reference eigenfunctions are H-orthonormal, `-Delta e_j=lambda_j e_j`, then

\[
\|f_r\|_{L^2(A)}^2
=\int_{A_0}\frac{|D_0r|^2}{J}
\le \frac{\lambda_{\max}(P)+k^2}{\inf J}\|r\|_H^2.           \tag{2.6}
\]

This is a finite-dimensional forcing conversion, not a smallness claim. If P is empty the corresponding reconstructed field is zero; the original source condition is then not satisfied.

Define the OUTER conormal DENSITY on the fixed wall and its original counterpart by

\[
b_Va=\nu_{\Sigma_0}\cdot A_V\nabla w_a,\qquad
Q_V=J_\Sigma(q_\Omega\circ\Theta),\qquad
\epsilon=b_Va-Q_V,                                         \tag{2.7}
\]

where `J_Sigma=J |(DTheta)^(-T)nu_Sigma0|`. Thus the physical source error is `e(Theta y)=epsilon(y)/J_Sigma(y)`. Retaining this density Jacobian fixes both the moving geometry and the full boundary functional. No normal zero is divided out.

The interior source map from P002 is exactly

\[
H_Va(x)=\int_{\Sigma_0}\Phi(x,\Theta y)b_Va(y)\,ds_y,
\qquad h=H_Va-p=S_\Sigma e\text{ in }\Omega.                 \tag{2.8}
\]

It is smooth inside Omega, including B. The identity uses `S_Sigma q_Omega=p` INSIDE the original outer material. There is no assertion that the physical total field extends as zero through that material.

For smooth e, `h=0` on B is equivalent to `e=0` on the full outer wall: unique continuation first gives `S e=0` throughout connected Omega, continuity gives its zero wall trace, exterior outgoing uniqueness makes the outside layer zero, and the derivative jump is `-e`. This argument retains every interior resonance. It is an exact-zero statement, not a stable inverse from L2(B) to a conormal norm.

## 3. The full outgoing residual identity, with the body term paid

For a compact body f in A, let `R_D^vol f` solve

`L z=f` in `G_D`, `z=0` on Gamma, z outgoing.

For a conormal density e on the embedded outer wall Sigma, let `R_D^surf e` solve

`L z=e delta_Sigma` in `G_D`, `z=0` on Gamma, z outgoing,

with a continuous value and the indicated derivative jump. These are mathematical forced response operators, NOT new physical measurements. They exist at every k>0. One may construct the first as `-V_A f` plus its outgoing Dirichlet boundary correction and the second as `-S_Sigma e` plus its correction on Gamma. This uses the original smooth obstacle exterior problem, not an inverted annular kernel. Their complete far fields in the normalization (2.1) are denoted `R_D^{vol,infinity}` and `R_D^{surf,infinity}`.

Glue the actual outer field to the augmented shell field:

\[
W_a=u_a\text{ on }A,\qquad W_a=U_\Omega\text{ on }G_\Omega.
\]

Both traces at Sigma vanish, so W_a is H1_loc on G_D. Its outer-normal derivative jump is
`q_Omega-partial_nuOmega u_a=-e`; therefore

\[
LW_a=1_Af_r-e\delta_\Sigma,\quad W_a|_\Gamma=0.
\]

The incident parts of W_a and U_D are exactly the SAME p. Their difference is outgoing. Exterior uniqueness now yields the exact all-output identity

\[
\boxed{\mathcal R(V):=F_D-F_\Omega
 =-R_D^{\mathrm{vol},\infty}f_r
   +R_D^{\mathrm{surf},\infty}e.}                            \tag{3.1}
\]

It holds for EVERY a, including `M_Va!=0`. No outgoing condition is imposed on p or u_a. The signs can also be checked with a=0: W_a is the zero extension of U_Omega across A, `e=-q_Omega`, and `R_D^surf q_Omega` has far field `F_Omega-F_D`.

In fixed variables define

\[
\mathcal E_V(a)=(M_Va,b_Va-Q_V),\qquad
\mathcal K_V(r,\epsilon)
=-R_D^{\mathrm{vol},\infty}f_r+
 R_D^{\mathrm{surf},\infty}(\epsilon/J_\Sigma)\circ\Theta^{-1}.
\]

The last line means application to the transformed surface density, not composition of the far field. Then

\[
\boxed{\mathcal K_V\mathcal E_V(a)=\mathcal R(V).}           \tag{3.2}
\]

The construction also proves necessity/sufficiency of the zero augmented system within the stated chart. If `(r,epsilon)=0`, W_a is the actual U_D, hence equal data. Conversely equal data give `U_D|A` in the full zero-Dirichlet shell kernel; the exact Schur reconstruction supplies a and its full outer conormal equals q_Omega. This is the paid existing physical closure, not a new exclusion.

At fixed geometry the displayed operators have bounded forward maps
`L2(A)->L2(S1)` and `H^(-1/2)(Sigma)->L2(S1)`. The volume construction and the separated layer at Gamma give these bounds, followed by the bounded smooth exterior Dirichlet map. Combining with (2.6), for finite fixed constants,

\[
\|\mathcal R(V)\|_{L^2(S^1)}
\le C_{\mathrm{vol},V}
 \sqrt{\frac{\lambda_{\max}(P)+k^2}{\inf J}}\|M_Va\|_H
 +C_{\mathrm{surf},V}\|\epsilon\|_{H^{-1/2}(\Sigma_0)}.       \tag{3.3}
\]

The pullback constant is included in the second C. No constants are numerically paid for a new seed, and no step is certified by (3.3). This is a STANDARD conditional forward estimate. It does not identify the physical output norm with a probe norm. In particular (2.8) by itself supplies no uniform replacement of epsilon in (3.3) by `||h||_L2(B)`. The separated layer is a compact smoothing map from the infinite-dimensional full source space to L2(B). It is injective but cannot have a bounded inverse onto that entire range: otherwise an orthonormal sequence would remain separated after a compact map. On a particular finite-dimensional coefficient image one may instead have norm equivalence; its constants and rank behavior would have to be paid for that image. Nothing here denies such a conditional finite-dimensional estimate.

## 4. Exact coefficient cancellation and the genuinely nonlinear accounting

This is the decisive test of the proposed new interface. Let
`Acal_V a=(M_Va,b_Va)`. For the same u_a but zero exterior field, its compact zero extension to G_D satisfies

`L(1_Au_a)=1_Af_r-(partial_nuOmega u_a)delta_Sigma`,

and has zero value at Gamma. Its far field is zero. Hence, coefficient by coefficient in the COMPLETE reconstruction,

\[
\boxed{\mathcal K_V\mathcal A_V=0,\qquad
\mathcal R(V)=-\mathcal K_V(0,Q_V).}                         \tag{4.1}
\]

Thus an arbitrary change of the complex modal coefficient a at fixed physical V does not change either actual material's field, nor their physical residual. It merely reallocates the body and conormal errors. This is an exact nonlinear-in-geometry identity, not only a first variation and not a finite-mode numerical cancellation. It uses the original q_Omega in Q_V, with its coefficient-one incoming plane. It does not allow q_Omega to be chosen to fit a.

All spaces in (3.2) are fixed after the indicated pullbacks. For two legal real deformations V,V' and arbitrary a,a', the exact finite-step identity is

\[
\mathcal R(V')-\mathcal R(V)
=\mathcal K_{V'}[\mathcal E_{V'}(a')-\mathcal E_V(a)]
 +(\mathcal K_{V'}-\mathcal K_V)\mathcal E_V(a).              \tag{4.2}
\]

In any smooth finite-direction chart where the usual exterior variational derivatives exist, this gives

\[
D\mathcal R[V]\dot V
 =\mathcal K_V D\mathcal E[V,a](\dot V,\dot a)
  +(D\mathcal K[V]\dot V)\mathcal E_V(a),\qquad
\mathcal K_V\mathcal A_V\dot a=0.                          \tag{4.3}
\]

The second term in (4.2)/(4.3) is NOT zero at an off-root point. It includes moving body support, the complete exterior response, and the moving-wall surface density. A scalar decrease in a projected source residual does not remove it. These formulas do not require exact Newton solvability at every nonroot. A successful inexact step would instead have to control their actual sum in L2(S1), together with the full response on the new legal geometry. No such geometry/control with a paid contraction is produced in this stage.

The tempting inference tested here was: smoothing the exact-kernel objective by adding coefficients a provides a new physical correction direction once its source residual decreases. Equations (4.1)–(4.3) show its failure: the a direction has identically ZERO physical effect, and the V direction still carries the original full response derivative and its off-root transfer term. This does NOT disprove a joint method using real V; it identifies precisely what that method has not gained for free.

## 5. Both actual walls and every plane-wave output row

Let `j_a=partial_nuD u_a` on Gamma; this is initially a representation conormal, not q_D. The global compact zero extension gives the distributional identity

\[
L(1_Au_a)=1_Af_r+j_a\delta_\Gamma
                -(q_\Omega+e)\delta_\Sigma.                \tag{5.1}
\]

Using `L Phi=-delta`, its complete representation is

\[
1_Au_a=-V_Af_r-S_\Gamma j_a+S_\Sigma(q_\Omega+e).
\]

Taking its value in B, and using the ACTUAL original `S_Gamma q_D=p` there, yields

\[
\boxed{h=S_\Gamma(j_a-q_D)+V_Af_r\quad\hbox{on }B.}          \tag{5.2}
\]

This is the exact two-wall version of (2.8). Its volume term cannot be suppressed by saying that the desired endpoint is homogeneous. In particular a source-fit condition `h=0` off-shell allows complete cancellation with the actual inner-wall error.

Since the left side of (5.1) is compactly supported, its full far field is zero. Equivalently test Green's formula by every mathematical plane `exp(-ik theta.x)`; this does not change the one physical incident wave. Define hats as the complete integrals with this exponential and the indicated area or arclength measure. Then, for EVERY observation theta,

\[
\widehat f_r(\theta)
=\widehat{q_\Omega+e}_\Sigma(\theta)-\widehat{j_a}_\Gamma(\theta),
\qquad
\boxed{\mathcal R(\theta)=\widehat f_r(\theta)
             -\widehat e_\Sigma(\theta)
             +\widehat{j_a-q_D}_\Gamma(\theta).}             \tag{5.3}
\]

No factors of 4pi are added: in the specified 2D normalization the far field of `Phi` is exactly `exp(-ik theta.y)`. At theta=d, (5.3) is precisely the original conjugate-plane moment. None of its three terms has an available sign.

The complete two-phase energy test supplies only symmetry. With u_a=u+iv and f_r=f+ig,

\[
\int_A\bar u_a f_r=-\int_A(|\nabla u_a|^2-k^2|u_a|^2)
=-(M_Va,a)_H\in\mathbb R,\qquad
\int_Au g=\int_Av f.                                     \tag{5.4}
\]

The form is indefinite, and its test is u_a, not the fixed p. Replacing it by a positive original-plane moment, or inferring f_r=0 from its imaginary part, would be false. This explicitly retains the second phase rather than converting a bilinear source relation into a modulus square.

## 6. Actual-source stress test of the missing forcing implication

This section tests only an OFF-SHELL inference, with the original q_Omega. It is not a new physical construction, a free-density choice, or an equal-data pair.

Fix ANY legal separated D inside Omega as above. In a thin outer collar inside A choose arclength s and inward depth t>=0, `x=gamma(s)-t nu(s)`. Choose a real smooth cutoff chi(t), equal to one near zero and zero before the collar reaches Gamma. Set

\[
u_c(s,t)=-t\chi(t)q_\Omega(s),
\quad u_c=0\text{ off the collar in }A.                    \tag{6.1}
\]

This is a C-infinity complex field on the closed shell, zero on both walls, with

\[
\partial_{\nu_\Omega}u_c=q_\Omega,\qquad
\partial_{\nu_D}u_c=0,\qquad f_c=Lu_c.                     \tag{6.2}
\]

Both real phases are the actual phases of q_Omega; no replacement density is selected. For completeness, choose curvature convention `partial_s nu=kappa tau`; the collar metric is `dt^2+(1-kappa t)^2 ds^2`. Writing `a(s,t)=1-kappa(s)t`, the FULL forcing is

\[
f_c=-\Big[(2\chi'+t\chi'')q_\Omega
 -\frac{\kappa}{a}(\chi+t\chi')q_\Omega
 +\frac{t\chi}{a^2}q_\Omega''
 +\frac{t^2\chi\kappa'}{a^3}q_\Omega'
 +k^2t\chi q_\Omega\Big].                                 \tag{6.3}
\]

It follows by applying `partial_t^2-(kappa/a)partial_t+a^-2 partial_s^2+(t kappa'/a^3)partial_s` to `-t chi q_Omega`. All curvature, cutoff, mass and source derivatives remain. No analytic boundary is assumed.

This forcing is nonzero. Otherwise u_c would be homogeneous on the connected shell and vanish on an open set near Gamma, hence vanish everywhere. Then q_Omega would vanish identically. The original nonzero plane and exterior uniqueness forbid simultaneous zero value and conormal of U_Omega. This also follows from the source representation: q_Omega=0 would give W_Omega=p, inconsistent with W_Omega=0 inside Omega.

Applying (5.2) with j_c=0 and e_c=0 proves the source-specific exact identity

\[
\boxed{V_Af_c=p\text{ on }B,\qquad
\mathcal R(D,\Omega)=-R_D^{\mathrm{vol},\infty}f_c.}          \tag{6.4}
\]

The second equality is (3.1), not a claim that a new physical source f_c is allowed. The original plane is supplied on the probe ENTIRELY by the retained body forcing. For
`ell_p(y)=int_B conj(p(x)) Phi(x,y) dx`, the coefficient-one normalization makes

\[
\int_A f_c(y)\ell_p(y)\,dy=\|p\|_{L^2(B)}^2=|B|.           \tag{6.5}
\]

The integrals are legitimate because the protected B is positively separated from A. The same source's complete circular/far-field moment obeys
`widehat f_c=-F_Omega`; the two moments are different, not an omitted constant. Thus an exact source fit on the core does not force the body contribution to be zero even with the actual original plane and the actual original outer normal.

### 6.1 Paying the FULL Q correction, rather than declaring this a Schur solution

In a deformed chart pull u_c back to w_c. In general it does NOT satisfy the Q equation. Its exact Q correction is

\[
\eta=C_VQT_Vw_c,\qquad
\widetilde w=w_c-\eta=w_{Pw_c}.                             \tag{6.6}
\]

Indeed P eta=0 and `QT_V eta=QT_Vw_c`; Q-equation uniqueness proves the last equality. The new outer error and body are

\[
\widetilde e=-\partial_{\nu_\Omega}(\eta\circ\Theta^{-1}),
\qquad \widetilde f=f_c-L(\eta\circ\Theta^{-1}).             \tag{6.7}
\]

The homogeneous transfer identity for eta gives exactly

\[
-R_D^{\mathrm{vol},\infty}\widetilde f
 +R_D^{\mathrm{surf},\infty}\widetilde e
=-R_D^{\mathrm{vol},\infty}f_c=\mathcal R.                  \tag{6.8}
\]

Consequently the actual full-complement projection restores the missing source error, unless its special conormal happens to vanish; that exceptional assertion has not been proved. It does not make (6.1) a joint solution. This is the concrete correction and its exact cost/remainder that the attack required, not a generic warning about compactness.

At V=0 one can check this within the actual spectral system even more directly. Let P_n be the increasing spectral projections containing all resonances. Then `w_{a_n}=P_nu_c` for `a_n=P_nu_c`. Since u_c lies in the domain of the smooth Dirichlet Laplacian, its spectral sums converge in the graph norm, hence in H2(A), to u_c. This last implication follows from the elliptic estimate for the fixed smooth Dirichlet problem; it uses the shifted coercive graph norm, not an inverse at k^2. Therefore

\[
\widetilde e_n\longrightarrow0\text{ in }H^{1/2}(\Sigma),
\qquad \widetilde f_n\longrightarrow f_c\ne0\text{ in }L^2(A),
\quad M_0a_n=T_0P_nu_c\longrightarrow T_0u_c\ne0\text{ in }H.
                                                                    \tag{6.9}
\]

This is an analytic countercheck of deleting the spectral/volume row. It is not a numerical budget-enlargement program or a claim that a specific fixed P admits an exact source fit. It shows that driving all source tails to zero by richer mathematical representations need not reduce the physical residual at all: the nonzero volume term survives. There is no new candidate material and no new physical illumination.

## 7. Exact failure position and limits of this result

The proposed joint residual has a legitimate zero set and can be made smooth in fixed variables. What the actual calculation does NOT supply is a real deformation V for which BOTH rows decrease with a paid change of the original response while positive distinctness and regular geometry persist. Algebraic coefficients a are not independent physical controls: (4.1) proves their cancellation at fixed geometry. The original forward map still appears in Q_V and in the transfer operator, with the full original incoming condition.

The first unsupported implication is therefore:

> From a source/spectral residual representation and its controllable coefficient row, infer a non-diagonal legal real shape change whose COMPLETE original far-field residual contracts, with the full off-root transfer/body remainder paid (or infer that such a joint zero is impossible for every original pair).

Equations (4.2), (5.3) and (6.7) give the exact unpaid terms. They do not establish the desired contraction, a global nonmembership, or a universal sign. The method has not been proved impossible; no near-root or independent nonzero source separation has emerged from this calculation. A generic inverse theorem, another radius sweep, or demanding exact Newton solvability at every nonroot would add unsupported conditions rather than supply the missing physical input.

## 8. Evidence and stage disposition

### 8.1 Delivered R004: actual first-report and late-input boundaries

R004 was absent at the earlier 20:44:32Z readiness observation and was actually present as FROZEN_READY at the final synthesis observation, 20:48:26Z. Its coordinator delivery stamp is 20:47:39Z. Its complete FIRST_REPORT, TARGETED_REVIEW, LATE_INPUT_RECONSTRUCTION, REVIEWER_COUNTERTEST, RESULT, reading/dependency ledgers and failure/freeze receipts were then read. No provisional position is substituted for those files. Exact hashes are bound in the stage ledger.

The immutable first report, hash `6096bac0ad192e6c683af2d10a792e46f1053585ae19f28b15580ae416bd9c0a`, was frozen at 20:28:52.6718025Z. It supports P002's new formulas on their explicit geometry, while recording missing boundary-order/complete-cell proof bodies. R's later local input guard detected their arrival. The late reconstruction read and derived those supplied proofs and removed that REVIEW-INPUT limitation prospectively. Neither the original absence nor the first report has been rewritten. The final report supports coverage of hypothetical same-data pairs, not an assertion that arbitrary independently selected geometries already possess the same-data comparison graph.

The personally checked overlaps with this stage are specific:

- R's signs `L zeroext(w)=-partial_nu w delta` and `L(p-Sq)=q delta` yield exactly the two interface signs used in (3.1)/(5.1).
- Its interior-layer injectivity does not discard exterior-nonradiating modes. The equivalence (2.8) uses BOTH the interior zero and the exterior outgoing zero, so it is consistent with that distinction.
- Its incoming finite part is trace free, not positive. Its complete source dual has a body forcing and pairing exactly delta_N. Nothing in those formulas forces f_r in (2.4) to vanish or supplies a sign for (5.3).
- Its optional Schur predecessor is R's own R001 author work. R004 does not independently accept that predecessor, MAIN003, or any MAIN004 calculation.

The reviewer's later shrinking-probe calculation has the bound `delta_rho <= (pi/2)L^2 rho^4`, obtained by integrating `|x-o|^2` over the disk. Its normalized Gram tends to the rank-one matrix `conj(h_i(o))h_j(o)`. These are consistent diagnostics; they are reviewer-AUTHORED additions, not already independently accepted by another reviewer, and are not needed to prove (3.1)–(6.9). Our probe B stays fixed and protected.

R004's optional algebra replay did not produce its output; the wrapper then raised ENOENT. The underlying child cause remains UNKNOWN because it was not preserved by that wrapper. This is neither a mathematical refutation nor an automatic-approval denial. No successful new replay, bypass, or retry is claimed. P's original 24 algebra predicates remain author execution evidence; R reconstructed the formulas analytically. No terminal two-fresh-review gate has been met.

R004's actual nonleading decision is NO-GO for another general stage that merely reconstructs the same witnesses and asks for universal positive delta_N. Its conditional GO requires new actual-source information. This is a challenge of P002, not an advance agreement with this main's new proof. It supports the allocation boundary, not acceptance of our off-root extension.

### 8.2 One mathematical allocation decision

**Recommend bounded mathematical freezing of the currently executed lines.** Preserve the joint interface and its exact forcing/transport identities as D diagnostics; do not allocate another stage merely to a smoother source residual, more coefficient fitting, or a radius/budget sweep. This is a recommendation to the coordinator, not a claim that the round, Goal, models or publication have been stopped.

The reason is the paid sequence of different attacks, not author completion or the clock. MAIN001 produced an actual original full-field translation decrease but a positive orbit floor. MAIN002's complete reflection-source combination balanced and its radial guard blocked the old narrow-band chart. C's separate wider-shell endpoint calculation retained two forward errors and remained far from zero; its new chain is author-only, not inherited R002 acceptance. P002 and MAIN003 derived full-source/phase tests, but the positive witness was paid by the inner actual wall and the atomic finite part supplied no positivity. The present fixed-space joint calculation now closes the remaining suggested interface: the residual body and the complete conormal error transfer to the physical output by (3.1), and every purely auxiliary coefficient change cancels exactly by (4.1). The actual-source test (6.1)–(6.8) shows where an apparently perfect source fit stores its entire forcing and how full-complement correction returns the missing boundary error.

No new real geometry control, actual source sign, or complete nonlinear state survives these calculations as a supported executable terminal lead. A future genuinely different input could change this decision; this is not a claim that all mathematics or the original problem is exhausted. The root decision must not count a mere request for a universal positive defect or for a right inverse as such input. P has remained an independent general researcher, not a seed auditor.

The SINGLE first unpaid line of this selected joint attack is the nonlinear geometric feasibility of

\[
\boxed{M_Va=0,\qquad b_Va=Q_V}
\quad\text{at a legal positively separated DISTINCT pair}.          \tag{8.1}
\]

The implication from an exact solution to original equal data is paid; existence or exclusion of such a solution is not. Equations (4.2), (5.3), (6.7) identify why a source fit or coefficient adjustment has not paid it. This local strictly nested representation is not a reduction of all X2 to nesting. General X2 and the original universal theorem retain their other geometry obligations.

| Scope | Actual status after this stage |
|---|---|
| U, complete original uniqueness | UNPROVED |
| B, exact original-plane counterpair | NOT_CONSTRUCTED |
| N, certified non-diagonal near-root | NOT_ESTABLISHED |
| P, new controlled nonlinear physical advance in MAIN004 | NONE; earlier finite decreases keep their exact prior scopes |
| D | New author-level complete off-root source/volume transfer and actual-source diagnostic; zero new physical classes excluded |
| General N2 | UNPROVED; (8.1) remains undecided |
| General X2 / X0 | UNPROVED; no hidden-fluid identification or new exclusion |
| M and original same-S/angular-mu obligation | UNPROVED; this boundary-source system is not a replacement measure |
| Old R005 C, R007/R008, R010/R011, R013 | Exact inherited scopes unchanged; no promotion |

The new proof is author's work; neither earlier R002/R003 nor R004's check of P002 automatically reviews it. No RETHLAS_VERIFIED or HORIZON_LEAN_VERIFIED level is claimed.

The mathematical record is entirely file-based under the current user override. No memory/search retry, direct store update, whole-problem verifier, formalization, role creation, control action or external publication was performed. The full original target remains unchanged, except the separately authorized constructive direction. No complete U/B/general-branch blueprint is available.

## 9. Reproducibility and dependency boundary

1. Read R001 `TARGETED_CHALLENGE_001` sections 5–7 for the full Schur operator, its complement assumptions and physical Cauchy closure; section 2 supplies the original exterior response convention.
2. Read P002 section 10 and nested parts of sections 4,6 for H_V and the same original source; MAIN003 sections 3–5 record the prior buried-wall compensation and exact-kernel discontinuity.
3. Recompute (2.4) by weak integration by parts. Recompute the jumps in (3.1) and (5.1) with the inner annular normal NEGATIVE to nu_D. This checks every sign and physical k factor.
4. Set a=0 in (3.1), or set exterior field zero in (4.1), to check the outgoing normalization independently. Equations (5.3) are then the same identities in every observation direction, not collocation data.
5. Substitute (6.1) into the displayed collar Laplacian and keep every term of (6.3). No numerical script or truncated source evaluation is used in this stage.
6. Hash/read bindings and preserved-old-file checks are in `READ_LEDGER_004.json`, `DEPENDENCY_GRAPH_004.json`, and `CHECKSUMS_004.json`. Byte verification is not proof verification.

Only the optional local chart uses the reference complement gap. The physical identity (3.1) and the collar stress test apply to any such fixed separated smooth nested pair. No assertion covers touching nested walls, general X2 hidden fluid, the old mixed-arrival measure, or arbitrary nonsmooth comparison shells. All old R005/R007/R008/R010/R011/R013 scopes remain unchanged.
