ADVICE_ONLY — sub67 — 2026-10-23 UTC — execution_backend: PHAROS.

The required bridge is a **mixed parameter–space estimate for the actual exterior solution, followed by uniformly convergent continuation**. Exterior $C^\infty$ dependence and separate fixed-parameter analyticity do not supply that bridge. Both mechanisms below are viable conditional applications. For this affine family, complexifying the fixed-domain PDE is the cleaner way to obtain one collar supporting every fixed finite parameter order. This note is neither a verified theorem nor an N56 proof review.

Write $F_t=\operatorname{diag}(1+t,1,1)$, $I=[0,T]$, and choose a smooth ambient map $\Phi_t$ equal to $F_t$ on a complete neighborhood of the outer wall and the intended inner collar, and identity near an enclosing sphere $S_R$. “Common collar” initially means a fixed reference collar of $\partial B$; its physical images are compared through $\Phi_t$. Eulerian derivatives require restricting to points remaining in all relevant physical domains and applying the chain rule.

On the fixed truncated exterior, the total-field pullback is
\[
 u_t=\mathcal B_t^{-1}\ell_p,
 \quad A_t=\det(D\Phi_t)(D\Phi_t)^{-1}(D\Phi_t)^{-T},
 \quad J_t=\det(D\Phi_t),
\]
\[
 \langle\mathcal B_tu,v\rangle
 =\int(A_t\nabla u\cdot\nabla\bar v-k^2J_tu\bar v)
  -\langle T_R\gamma_Ru,\gamma_Rv\rangle,
 \qquad
 \ell_p(v)=\langle\partial_rp-T_Rp,\gamma_Rv\rangle.
\]
Here the inner trace is zero, $T_R$ is the **complete** outgoing sphere DtN, and $p=e^{ikd\cdot x}$ retains coefficient one. These identify the actual $U_{B_t}$, with all exterior coupling retained. Equivalently its wall conormal is $q_t=\partial_{\nu_t}p+\Lambda_{B_t}^{+}(-p)$; it is not freely selected analytic Cauchy data. The cached 9c source supplies this real fixed-domain formulation, not the complex/collar conclusion below.

The primary spatial input is Costabel–Dauge–Nicaise (CDN), *Part I: Smooth domains*, Theorem 2.7.1, especially (2.68). Its hypotheses are analytic boundary charts, analytic coefficients and data, and an elliptic complementing boundary system. Proposition 2.6.4 includes nonzero volume forcing with homogeneous boundary conditions; Proposition 2.6.7 also includes boundary forcing. Remark 2.6.8 records dependence on the chart radius, basic $H^2$ estimate (2.47), inverse highest-normal coefficient, and coefficient analyticity moduli. Uniformity of these quantities is what must be checked. The smooth cutoff away from the wall need not be spatially analytic. [Primary author text](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf).

The minimum local geometric input is a finite analytic atlas covering the entire wall, with common chart and tubular margins. Zero pulled-back Dirichlet data are analytic. The complete exterior inverse controls the amplitude; it need not have a frequency-uniform or nontrapping bound. Compact real-parameter invertibility gives a finite bound only after operator-norm continuity is established. An analytic wall by itself does not turn the DtN image of arbitrary smooth data into analytic data.

For the differentiated-PDE mechanism, fix a finite order $J$. Require a uniformly bounded real exterior inverse, its $C^J$ operator dependence, and uniform spatial analytic coefficient bounds for its first $J$ parameter derivatives near the wall. The affine family has, before flattening,
\[
 L_t=a(t)\partial_1^2+\partial_2^2+\partial_3^2+k^2,
 \quad a(t)=(1+t)^{-2}.
\]
Actual exterior derivatives $v_j=\partial_t^ju_t$ therefore satisfy
\[
 L_tv_j=f_j:=-\sum_{\ell=1}^{j}\binom j\ell
 a^{(\ell)}(t)\partial_1^2v_{j-\ell},\qquad
 v_j|_{\partial B}=0,
 \quad a^{(\ell)}(t)=(-1)^\ell(\ell+1)!(1+t)^{-\ell-2}.
\]
Their $H^1$ bounds come from differentiating the global inverse. Local regularity then bootstraps these derivatives, rather than assuming derivatives of $W_t$ already exist. In another pullback convention, every differentiated boundary term must also enter CDN (2.67).

Here is a concrete conservative width ledger. In fixed spatial units choose nested exterior collars $E_{-1},E_0,\ldots,E_J$ of widths
\[
 d_j=\rho\left(1-\frac{j+1}{2(J+2)}\right),\qquad -1\le j\le J.
\]
All contain the complete wall and have widths exceeding $\rho/2$. Take one CDN estimate constant $A\ge1$ for these finitely many pairs, uniformly in $t$. If
$\|v_i\|_{H^m(E_i)}\le M_iK_i^m m!$, then the displayed forcing has bounds
$\|f_j\|_{H^m(E_{j-1})}\le D_j(2K_{j-1})^m m!$, after making $K_i$ increasing and at least one. The factor two absorbs $(m+2)!/m!$; $D_j$ retains every binomial and parameter coefficient. CDN (2.68) permits
\[
 K_j=2AK_{j-1},\qquad K_0\ge\max(1,A),
\]
with enlarged amplitudes $M_j$. Fixed-order Sobolev embedding gives spatial sup bounds with rate $2K_j$. One admissible Taylor/gluing width is consequently
\[
 r_j=\min\left\{r_{\rm geom},\frac{1}{4\sqrt3K_0(2A)^j}\right\}.
\]
Here $r_{\rm geom}>0$ is a separately chosen tubular/overlap margin. This is an explicit sufficient loss, not an intrinsic sharp loss; $A$ depends on the chosen finite $J$ and nesting. Uniform convergence of boundary Taylor series, including their first $J$ parameter derivatives, identifies the continued $v_j$ with derivatives of the continued $u_t$ on a strict subcollar of $r_J$. Agreement on exterior overlaps glues them. Reference width $r$ yields physical width $\inf_{t\in I}\sigma_{\min}(F_t)r$, which here equals $r$. This route does not by itself preserve the original $r_0$ for unbounded $J$.

For the holomorphic mechanism, extend the **coefficients on the fixed real domain** to $z$ in a complex neighborhood of $I$. Use determinants and transpose inverses, not absolute determinants or conjugate transposes. Require a uniform inverse bound $N=\sup_{t\in I}\|\mathcal B_t^{-1}\|$ and select $\eta>0$ so that
\[
 \sup_{t\in I, |z-t|<\eta}
 \|\mathcal B_z-\mathcal B_t\|<(2N)^{-1}.
\]
Neumann inversion gives $\|\mathcal B_z^{-1}\|\le2N$ and holomorphic $u_z=\mathcal B_z^{-1}\ell_p$ in $H^1$. No physical domain at complex $z$ is asserted. Separately shrink $\eta$ so the principal coefficients remain elliptic, the highest-normal coefficient stays nonzero, and the fixed-chart $H^2\to L^2$ perturbation can be absorbed in (2.47). Near the wall the unflattened coefficients are explicitly $\operatorname{diag}((1+z)^{-2},1,1)$; small complex perturbations preserve a positive lower bound on their real principal quadratic form. Local elliptic regularity first supplies $H^2$ regularity of the weak solve. Together with uniform spatial analytic coefficient moduli, CDN then gives
\[
 \sup_z\|D_x^\alpha u_z\|_{\infty,\text{wall collar}}
 \le ML^{|\alpha|}|\alpha|!.
\]
These are bounds for complex $z$, which the real-parameter estimate alone did not provide. Local elliptic estimates upgrade $H^1$ holomorphy to holomorphic boundary jets. This upgrade is checkable: the difference quotient of $u_z$ solves the fixed-boundary equation with forcing given by a coefficient difference quotient acting on $u_{z+h}$. Subtract its candidate derivative equation; the residual tends to zero, and the uniform elliptic estimates bootstrap convergence through each finite Sobolev order. Boundary jet evaluation is then continuous. Uniformly convergent Taylor extensions of those jets are holomorphic on a common two-sided collar; on real $t$ they coincide with the actual continuation by exterior agreement. This justifies interchanging continuation and differentiation.

After selecting one strict spatial subcollar $r<r_*$, Cauchy gives, with a fixed geometric constant $C$,
\[
 \sup_{t\in I}\|\partial_t^jD_x^\alpha\widetilde W_t\|_{\infty,K_r}
 \le M'j!(2/\eta)^j |\alpha|!
       \left(\frac{C}{r_*-r}\right)^{|\alpha|},
 \qquad \widetilde W_t=W_t\circ\Phi_t.
\]
Thus **there is no additional spatial-width loss per parameter derivative** in this mechanism: $j$ costs parameter radius. Spatial differentiation costs the fixed remaining spatial margin. A single choice such as $r=r_*/2$ supports all fixed finite orders, with order-dependent constants. Bounds on physical derivatives follow from the inverse-map chain rule and uniform distortion bounds.

Dölz–Henríquez v2 is a compatible parameter input, not a substitute for the preceding bridge. Assumption 2.8 requires bijective bi-Lipschitz affine boundary maps giving bounded Lipschitz domains, and coefficient norms in $\ell^p$, $0<p<1$. Assumption 4.4 requires piecewise $C^{1,1}$ parametrizations. The finite affine torus family meets these after interval rescaling and checking its embedding margins. Corollary 4.9 supplies pulled-back solution/physical Neumann-trace holomorphy in $L^2$. Its direct equation (4.14) retains the original plane load and the invertible combined operator (4.13), with real coupling $\eta_{\rm CF}\ne0$, including interior eigenfrequencies. Proposition 2.5 supplies perturbative inverse bounds. None of these statements supplies a spatial collar or permits point evaluation of an $L^2$ density. [arXiv:2305.19853v2](https://arxiv.org/abs/2305.19853v2).

For $g_t(Y_t)=W_t(Y_t)$, require the **whole** prescribed housing layer to fit inside the derivative collar, with a positive remaining margin. With $Y_t=F_tY$ in the affine region, $g_t\circ Y_t=\widetilde W_t\circ Y$. The mixed estimates therefore support arbitrary prescribed finite label and parameter derivatives. This does not certify an already chosen deeper housing; any necessary initial choice of its depth must precede $n,h$. Real and imaginary source profiles inherit these real-parameter derivative bounds even though taking real parts is not a holomorphic operation.

The physical-area Poisson kernel needs its own complete exterior solve on $C_t$, uniform inverse/geometry bounds, and positive separation from the observation annuli. Construct its kernel through the normal trace of the outgoing Dirichlet Green function. Its singularity stays away from the source-wall neighborhood; CDN boundary estimates with the actual smooth incident Green trace, followed by parameter differentiation, give all prescribed finite source-label derivatives, uniformly in the observation $H^2$ norm. Fixed-sphere representations give the corresponding full far-field angular derivatives. This is a conditional kernel application, not evaluation of a delta density in the Dölz–Henríquez $L^2$ theorem. Physical-area conversion also differentiates the surface Jacobian. The kernel is required only on these separated observation sets; no joint bound at its boundary diagonal is implied.

The pre-$n$ ledger contains $T$, the complete collar/housing margin, inverse bounds, analytic moduli and each prescribed derivative-order constant for $W,g,P$. After $n$ is fixed, row separations, route clearances and finite route derivative norms are post-$n$/pre-$h$ costs and may deteriorate with $n$. They cannot establish a missing pre-$n$ source estimate. Nothing here differentiates accepted428's $C^0$ transfer or makes these absolute constants proportional to the original residual.

What remains to instantiate is precise: the complete ambient collar and overlap cover; the real/complex inverse and local-estimate perturbation inequalities; the entire housing inclusion with margin; and the Poisson-kernel observation-space bounds. These are conditional analytic inputs, not a reconstruction of N56's finite source or geometry argument.

---

Exact primary read ledger and provenance (outside the approximately 1500-word method advice).

All paths beginning `literature/` or `workers/` below are relative to `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`. Other relative paths are within this sub67 home. Line numbers bind to the text hashes below. Quoted theorem numbers identify the primary text actually read, not a claim to have read an entire book or paper.

| Source | Exact substantive scope read in this invocation |
|---|---|
| CDN, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains*, preliminary author text, February 2010 | `literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.txt`: 1–65 (title/foreword); 735–780 (complex-valued Sobolev conventions); 3825–3990 (local setup, Proposition 2.2.15 including its perturbation proof, Corollary 2.2.16); 4685–4758 (finite Sobolev estimates and basic estimate (2.47)); 4960–5623 (normal recovery preceding §2.6, §2.6.a–b, Propositions 2.6.3–2.6.7 and their proofs, Remark 2.6.8, Theorem 2.7.1 and its proof through (2.71)). Main carrying printed pages: 94, 98–107. This invocation did not reprove the earlier constant-coefficient half-space theory. |
| Dölz–Henríquez, *Parametric Shape Holomorphy of Boundary Integral Operators with Applications*, arXiv:2305.19853v2, 7 July 2024 | `literature/papers/2305.19853v2.txt`: 1–76; 190–235 (Banach holomorphy and inverse perturbation, Proposition 2.5); 250–335 (Definition 2.6, affine maps, Assumption 2.8); 352–375 (Lemmas 2.11–2.12); 416–445 (Lemma 2.13 statement); 498–520 (normal holomorphy, Lemma 2.15); 1155–1405 (end of operator proof, Corollary 3.3, physical model, direct/indirect formulations, Theorem 4.3 and beginning of proof); 1480–1515 (Assumption 4.4, Theorem 4.5 and opening of proof); 1600–1748 (Theorem 4.7/proof, Corollaries 4.8–4.9/proof, beginning of far-field formulas). Main carrying printed pages: 4–6, 18–21, 23, 25–27. Earlier singular-kernel proofs were not read in full. |

The v2 display (4.52) omits the factor $i$ in the first plane-wave derivative term. Formula (4.14) gives the correct physical load $\partial_\nu p-i\eta_{\rm CF}p$; the omission does not change its holomorphic dependence. Definition 2.6 distinguishes a holomorphic extension domain from the set on which its uniform bound is asserted. The method above uses explicitly bounded smaller complex disks, not an unexamined identification of these sets.

Public access was restricted to the two primary URLs after local reading. The arXiv version page was opened and confirms v2's date; the CDN author-PDF web fetch timed out. Its existing local PDF/text supplied the substantive reading. No broad literature search or new download was needed. No additional primary article is imported silently.

| Context, not new primary literature or a fresh fact-graph verification | Actual scope |
|---|---|
| Project instructions | `PROBLEM.md` read in full; `OPERATOR.md` opening 1–82 reread without truncation. A previous combined output was truncated and is not credited as a full OPERATOR read. The current bounded user assignment controls this invocation. |
| Earlier provisional N56 context | `provenance_n56_20261023/S.current.md`, all 200 lines. This is a prior local author snapshot, not a current statement certification. The named `N56_CORRELATED_SOURCE_WHOLE_ADVICE.md` was absent from this home on lookup; exact `gm_get(0e6d52974f7fd9e2)` returned a tool error. The user's main-read/distillation receipt is acknowledged, but no fresh read of that unavailable note or GM entry is claimed. |
| Existing continuation advice | `workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/CONTINUATION_ADVICE.md`, substantive advice paragraphs and its source-scope ledger. Used to locate the two primary sources; it remains advice. Fresh primary passages above carry the present assessment. |
| Cached 9c proof | `provenance_n56_20261023/native/9c6765dbbdd8695f_proof.md`, lines 159–265 and 872–965: full-sphere inverse, complete fixed-domain formulation and original load. Cached document only; no fresh graph-membership claim. |
| Cached edce proof | `provenance_n56_20261023/native/edce6d1507222d53_proof.md`, lines 1–114: source conventions, complete exterior well-posedness/regularity framework and fixed-sphere far-field representation. Its cited CWGLS and Hunter originals were not reread here and are not relabeled as fresh primary reads. |

SHA-256 bindings, read directly with `sha256sum`:

```text
768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c  literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.pdf
6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e  literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.txt
115256c0866f807b92effc4eddcaba8e8ade08a6c9c6160488dea8ecbc8b9f6f  literature/papers/2305.19853v2.pdf
b79c090c9beae61bb9c81a51bb01d5f16e100a77f97891f2d85a86668052dc97  literature/papers/2305.19853v2.txt
d73eeed05ed8401827a3098313acae7fb221634979077eb01e428f896019618f  provenance_n56_20261023/S.current.md
4a192775dd8f3876296fb24f37df76960756142d391955376e156bb98c8996c2  workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/CONTINUATION_ADVICE.md
10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07  provenance_n56_20261023/native/9c6765dbbdd8695f_proof.md
83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387  provenance_n56_20261023/native/edce6d1507222d53_proof.md
```

N56 pointer only: `workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/` now contains newly appeared `P.md`, `RESULT.md`, `COST_LEDGER.md` and `CLASS_SCOPE.md`. A metadata check of `P.md` reported 35,121 bytes and mtime `2026-10-23T09:05:31.560866700Z`. None of these new files was opened; no final-bundle completeness, finality, correctness or whole-review claim is made. This is a pointer for the later separate whole review.

Only this advice file was written. No fact submission, mathematical computation, actor launch, private worker-memory access, protected/frozen/other-project operation, Goal/model/account change, or outward message was performed.
