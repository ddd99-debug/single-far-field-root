# C087 REQ3 / REQ4 — exact positive mechanisms, original reviews, and current interfaces

2026-10-21 · sub58 · source reading and interface synthesis, not a new proof submission.

**The original accepted claims are retained at their full stated strength.** REQ3 proves an arbitrary-pair complete-wall identity, a strictly nested resonance-safe factorization, its finite corrections, and a quantitative necessary condition at hypothetical original-plane matching. REQ4 independently proves an exact two-monopole nonrealizability theorem and an infinite signed-spectrum diagnostic for an actual separated-ball pair. These are substantive results, with complete frozen proofs and actual `correct / 0 critical errors / 0 gaps` returns. They are not one combined source-control or general-CB theorem.

**Current outcome:** no additional consumer excluding the original CB source, or separating the new full X source image, was found in these two requests. The useful positive inputs are recorded below, including the precise conditional use of the entire-outgoing lemma. No new registration gate, blanket reproof, role, or continuation is proposed. The C093–C095 comparison uses the existing [positive-reuse card](C093_C095_POSITIVE_REUSE.md), including its 11:55 addendum; R019 was not reread.

## 1. Frozen source and notation

Every C087 source inspected here was accessed from this project's preserved mirror,
`materials/rethlas-history-20261021/repository.git`, at **`5afeef3da02a27edf671e3b35f90083fd504ec03`**. Define

```text
H = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/
P = H/phase081/
S3 = P/SUBMITTED_STATEMENT_REQ3.md
P3 = P/SUBMITTED_PROOF_REQ3.md
S4 = P/SUBMITTED_STATEMENT_REQ4.md
P4 = P/SUBMITTED_PROOF_REQ4.md
```

Line references below refer to these frozen files. `SOURCE_MAP.json` fixes this historical commit; it has no separate C087 source entry. No R-number has been invented for C087. The two RESULT files, actual submitted S/P, returns, bindings, errata, and named original reviews were used directly.

For REQ3 and REQ4-B, the normalization agrees with current FF4:

\[
s_j^g(r\theta)=\frac{e^{ikr}}{4\pi r}(F_jg)(\theta)+O(r^{-2}),
\quad c=\frac{k}{8\pi^2},\quad S_j=I+icF_j,
\quad K=S_1^*(F_2-F_1),\quad C=\operatorname{Re}K.
\]

Inner products are linear in the first argument. Here $C$ is a relative angular operator, not C093's common material, and it is not the new X Gram matrix. REQ4-A uses $q=e^{ikr}F_q/r+O(r^{-2})$; its FF4 amplitude is therefore **$4\pi F_q$**. The source coefficients in that part have physical-distance normalization, with no additional $k^{-1}$.

## 2. REQ3 V2: what was proved, and how

**Geometry and incidence.** Fix any $k>0$. Each $D_j\subset\mathbb R^3$ is a bounded open obstacle with a complete one-sided smooth boundary and connected own exterior. Material components and topology are unrestricted. Start with arbitrary smooth Herglotz density $g$, $Hg=\int_{S^2}e^{ikx\cdot\omega}g(\omega)\,d\omega$, and its actual full solution $U_j^g=Hg+s_j^g$. The complete angular operators are mathematical response objects; equality at unmeasured illuminations is never inferred. Passage to $g=\delta_d$ uses smooth kernels and unit-mass caps, not an $L^2$-norm of the delta. It retains the coefficient-one plane. There is no frequency-uniform or geometry-uniform estimate in the statement. [S3:5–16; original ANALYSIS review:19–23.]

**A. Complete arbitrary-pair source identity.** Let $q_j=\partial_{\nu_j}U_j$, with normal from material to fluid, and extend $U_j$ by zero only into its own material, obtaining $W_j$. Then

\[
(\Delta+k^2)W_j=q_j\delta_{\partial D_j},\qquad
\langle Kg,g\rangle
=\int_{\partial D_1}W_2\overline{q_1}
-\int_{\partial D_2}q_2\overline{W_1}.
\tag{3A}
\]

The mechanism is two weak Green integrations of the **same polarized volume integral**, each on one original smooth exterior, followed by the correctly normalized outgoing/incoming flux. Zero trace makes the extensions locally $H^1$ and retains their wall sources. Every hidden common-fluid component occurs with its two actual fields. Cancellation of the polarized integral does not assert those fields equal there. No smoothness of a union/intersection boundary, transversality, nesting, or absence of hidden fluid is needed. This is a genuine full-source bookkeeping theorem. [P3:39–77; Appendix A1, A4.]

**B–C. Strictly nested factorization with the whole resonance retained.** Only now assume $\overline{D_1}\subset D_2$, put $\Omega=D_2\setminus\overline{D_1}$, $v=A_{\rm vol}g=U_1^g|_\Omega$, $h=\gamma_2v$. The shell may be disconnected. The full exterior DtN map couples all components of the outer obstacle. The actual outgoing difference has outer trace $-h$, so

\[
\langle Kg,g\rangle
=-\int_\Omega(|\nabla v|^2-k^2|v|^2)
+\langle\Lambda^{\rm ext}_{2,k}h,h\rangle,
\qquad -\langle Cg,g\rangle=Q_k(v).
\tag{3B}
\]

This uses the actual shell solution, not an inverted resonant shell Dirichlet problem. The first wall term of (3A) vanishes because of the stated strict nesting. It cannot be erased in an arbitrary pair. [P3:79–107.]

On

\[
X_H=\{v\in H^1(\Omega):(\Delta+k^2)v=0,\ v|_{\partial D_1}=0\},
\qquad E=X_H\cap H^1_0(\Omega),
\]

the Yukawa metric

\[
b_i(v,v)=\int_\Omega(|\nabla v|^2+|v|^2)
-\langle\Lambda^{\rm ext}_{2,i}\gamma_2v,\gamma_2v\rangle
\]

is equivalent to $H^1$. The volume compact embedding and the smoothing difference of the Helmholtz/Yukawa DtN maps give $Q_k=I+\text{compact self-adjoint}$ in this metric. The independent all-order spherical-Hankel argument also gives a Gårding lower bound without a componentwise Poincaré assumption or angular cutoff. This is actual coercive structure on $X_H$, not merely a formal energy identity. [P3:109–141, 181–210.]

Weak Helmholtz compatibility gives **$E\subseteq\operatorname{rad}(Q_k|_{X_H})$**. Equality with the whole radical is not asserted. Writing $P_E$ for the $b_i$-orthogonal projection, $Q_k(v)=Q_k((I-P_E)v)$. With $\alpha=1/2$, the spectral theorem leaves only finitely many eigenvalues $\lambda_\nu<\alpha$ on $X_H\cap E^\perp$, and proves

\[
-\langle Cg,g\rangle\ge
\alpha\|A_{\rm vol}g\|_{b_i}^2
-\alpha\|P_EA_{\rm vol}g\|_{b_i}^2
-\sum_{\lambda_\nu<\alpha}(\alpha-\lambda_\nu)
 |b_i(A_{\rm vol}g,e_\nu)|^2.
\tag{3C}
\]

The actual incident range is not identified with all of $X_H$, and arbitrary $H^1$ trace lifts are not physical Helmholtz responses. Every $A_{\rm vol}^*$ in this theorem uses $b_i$ on its volume side. [S3:24–42; P3:143–179.]

**D. Quantified original-plane return.** If a distinct strictly nested pair matched at the original $\delta_d$, Rellich and continuation would give $v=A_{\rm vol}\delta_d\in E\setminus\{0\}$. Thus the last sum in (3C) vanishes and its two norm terms cancel exactly. The finite correction is not a removable small error. There is also the positive necessary bound

\[
\sum_{\mu_j<0}(-\mu_j)|z_j(d)|^2
\ge\alpha(1+k^2)\|v\|_{L^2(\Omega)}^2>0,
\quad M=-C-\alpha A_{\rm vol}^*A_{\rm vol},
\tag{3D}
\]

where $M$ has finitely many negative eigenvalues $\mu_j$, with smooth normalized eigenfunctions $z_j$. Finite-rank domination followed by cap evaluation of a positive smooth-kernel remainder proves (3D); no pointwise infinite spectral expansion is used. This is a useful quantitative necessary condition, beyond saying only $0=0$. It gives no independent upper bound on that correction at $d$, no reason it should vanish, and no exclusion of $v\in E$. [P3:212–238.]

**E. Actual but different illumination.** For concentric balls of radii $a,a+t$, take $g_0=1/\sqrt{4\pi}$, so $Hg_0=\sqrt{4\pi}j_0(kr)$. The exact total field outside the inner ball is $\sqrt{4\pi}e^{-ika}\sin(k(r-a))/(kr)$, and

\[
\langle Kg_0,g_0\rangle=-\frac{16\pi^2}{k}e^{-ikt}\sin(kt),
\qquad \langle Cg_0,g_0\rangle=-\frac{\sin(2kt)}c.
\]

At $t=\pi/k$, the whole response to this radial input matches and the nonzero shell field has squared $L^2$-norm $8\pi^3/k^3$. It realizes the cancellation physically. It does not match the original plane, which contains all partial waves. [S3:44–51; P3:240–272.]

**Forward inverse actually available.** P3 Appendix A3 proves the fixed-obstacle combined-layer inverse $\frac12I+K_k-iS_k$, with complete-wall impedance uniqueness, for every fixed $k>0$, including interior Dirichlet resonances. It gives the physical solution, collar bounds, and smooth angular kernels. It is not an inverse for moving two walls, an analytic-scale uniform inverse, or a control-surjectivity theorem. Those are different objects.

## 3. REQ4: the two separate positive results

**A. Exact profile exclusion with full physical return.** Fix the original $k,d,p=e^{ikd\cdot x}$ first. In $P_0=\{x:x\cdot d=s_0\}$, choose real centers $c_1,c_2$, heights $\beta_1,\beta_2>0$, disjoint complete closed disks $K_j=\{x\in P_0:|x-c_j|\le\beta_j\}$, and nonzero complex $C_1,C_2$. On $\mathbb R^3\setminus(K_1\cup K_2)$, set

\[
R_j=\sqrt{(x-c_j-i\beta_jd)\cdot(x-c_j-i\beta_jd)},\quad\operatorname{Re}R_j>0,
\qquad q=\sum_{j=1}^2 C_j\frac{e^{ikR_j}}{R_j}.
\tag{4A}
\]

The dot is complex bilinear. Both disk faces and rims remain excluded. The conclusion is that the planar zeros of $p+q$ are relatively closed and locally discrete off those disks, and the complete far field

\[
F_q(\theta)=\sum_{j=1}^2 C_j e^{-ik\theta\cdot c_j}e^{k\beta_j\theta\cdot d}
\]

cannot be the scattered amplitude of **any** nonempty admissible smooth sound-soft obstacle under this same unit plane, using the same normalization. The obstacle need not enclose either disk and need not be CB. Unequal heights, arbitrary nonzero magnitudes and phases, and arbitrary coplanar center positions subject to disk separation are included. [S4:3–15.]

The nontrivial mechanism has three steps:

1. For $f(r)=e^{ir}/r$, the signed-curvature similarity invariant is $I(r)=\kappa_\ell/\kappa^2=1/r+4/r^3$, with $I'(r)<0$. An accumulating solution set of $af(r)+bf(s)=c\ne0$, with both coefficients nonzero, gives a real-analytic local graph. Positive signed curvature forces orientation preservation; invariance then forces $s=r$, contradicting the nonzero constant. This proves local discreteness, not an approximation. [P4:10–24.]
2. On $P_0$, the incident plane is the fixed nonzero constant $e^{iks_0}$. The two-distance map has fibers of size at most two; therefore planar zeros are locally discrete. Removing two disjoint disks and a relatively closed locally discrete set leaves a path-connected planar domain. Infinite global zero sets and accumulation at the disks are allowed. [P4:26–31.]
3. Under hypothetical physical realization, Rellich gives equality only on the true common exterior component connected to infinity. The boundary of its accessible planar component outside the disks consists of actual wall zeros. The preceding connectedness fills the remaining planar complement with accessible fluid. A rim cannot then lie in open material; an explicit exterior ray approaches it with $|p+q|\to\infty$, while the actual field is bounded in fluid or up to its smooth wall. This is the complete physical contradiction, with no continuation through a solid or branch disk. [P4:33–47.]

This is an analytic source-incompatibility mechanism stronger than a finite moment or optical-theorem test. It is not a source-realization/control result. A zero coefficient, extra centers, higher multipoles, intersecting/touching disks, nonparallel imaginary shifts, or arbitrary physical profiles lie outside it. In particular, finite-dimensionality of a source space does not put its functions into (4A).

**B. Complete actual relative spectrum of one nonnested family.** For a unit $e\perp d$, take

\[
D_1=B_{2/k}(-4e/k),\qquad D_2=B_{2/k}(4e/k).
\tag{4B}
\]

These are two separate actual obstacles, each itself CB, with separated closures. They are not one two-component obstacle and are not a matching pair. Reflection across $e^\perp$ fixes the original plane and exchanges the balls. Its angular pullback $J$ satisfies

\[
T=S_1^*S_2=I+icK,\qquad JTJ=T^*,\qquad JCJ=-C.
\]

The full coincidence kernel $\ker(F_2-F_1)\subset L^2(S^2)$ injects into the complete Dirichlet eigenspace of $D_2$: equal far fields make $U_1|_{D_2}$ a zero-boundary eigenfunction, and its vanishing would force the entire incident Herglotz field to be outgoing and hence zero. Separation is what makes $U_1$ defined on **all** of $D_2$. Compactness gives finite eigenspace dimension, hence infinite rank of $F_2-F_1$ and $T-I$. The only nontrivial unitary eigenvalue invisible to $C=(T-T^*)/(2ic)$ is $-1$, whose multiplicity is finite because $T-I$ is compact. Therefore $C$ has infinite rank. Reflection pairs its eigenvalues with their negatives, proving infinitely many of both signs. No finite-rank self-adjoint correction can make either sign nonnegative. [S4:17–22; P4:55–67.]

For the original plane, smooth-kernel cap limits give

\[
\langle C\delta_d,\delta_d\rangle=0,
\qquad f_2(\theta)=e^{-8i\theta\cdot e}f_1(\theta),\quad f_2\not\equiv f_1,
\qquad\operatorname{Im}\langle K\delta_d,\delta_d\rangle
=\frac c2\|f_2-f_1\|_2^2>0.
\tag{4C}
\]

Thus the full complex response detects what the real scalar loses. This is a full-mode spectral-completeness argument on actual responses, not a finite-data completeness certificate, and it does not assert infinite signed spectrum for every X pair. [S4:24–31; P4:69–79.]

## 4. Original review binding and explicit corrections

Both requests have their own frozen input and actual original fresh return. REQ3 was not used as a verdict premise for REQ4: P4:82–182 reproduces the entire carrying exterior appendix. The original nonauthor module reviews and the fresh reviews are distinct evidence.

| Request | Exact frozen version | Actual original completion and scope |
|---|---|---|
| REQ3 | D2 `RELATIVE_STATEMENT_V2.md` / `RELATIVE_PROOF_V2.md`, submitted as S3/P3; 4,810 / 32,075 bytes; 51 / 384 lines | `2026-09-27T11:29:45.933Z`, `correct`, empty critical errors/gaps. Returned statement equals S3. The returned report explicitly checks A–E and Appendix A1–A4, including the full Hankel calculation, $b_i$-adjoints, radical containment, resonance cancellation and auxiliary calibration. |
| REQ4 | Combined two-source return, reflected spectrum and reproduced exterior foundation, submitted as S4/P4; 3,429 / 25,672 bytes; 31 / 187 lines | `2026-09-27T11:45:48.127Z`, `correct`, empty critical errors/gaps. Returned statement equals S4. The returned report checks the two-spiral/planar/rim chain, actual spectrum, original-plane residual and the full appendix. |

Exact SHA-256 binding, rechecked this turn against the preserved bytes:

| Object | SHA-256 |
|---|---|
| S3 | `af8712e0454f98480c98759234da11d20e110974c061305035b4e0fe7ac51fb7` |
| P3 | `5a4e7462cfc1304b61c586e3ff16d14aa4e4659288fbe8c03183b5192d00f590` |
| `req3.json` | `667508ba771c3d4304a5639c5152090a0c7ac0cf273e7edb51ae8c6dc6043c22` |
| `resp3_exposed_text.txt` | `ecbe5405dc02b95c229aa9f17a02a628b4d3b567803c617aa315c3b9ab9002ce` |
| S4 | `abfcb305bdcc42ed6c078cb8d859c4dc7fed01882862ab0fa382e87cb623dcb0` |
| P4 | `29244275d6969fa55b70423cf247c9ac35ddbc3200f326316d6b33e3ba40427a` |
| `req4.json` | `92d6759f6be27bdc09f9a2d8e82d8af8fcc451b333b02bc33095df231ace4c4f` |
| `resp4_exposed_text.txt` | `583a8a44e3f1916560381d50e8d18bcf8cd2848ad8bd55c9bb3d1d22fe19d0a6` |

The decoded `statement`/`proof` fields of each `reqN.json` were separately hashed and match the read S/P. The decoded returned statements also match. This is a byte/provenance check, not mathematical computation or a rerun of verification. Full structured return bodies were read. Bindings explicitly disclaim proof echo and raw HTTP-wire evidence; their structured return is a parsed serialization of exposed native text. Those limitations are preserved here.

The named original nonauthor reviews were read in full:

| Original review under P | Bound input and actual review scope |
|---|---|
| `reviews/ANALYSIS/D2_RELATIVE_REVIEW.md` | The exact S3/P3 hashes above; full reconstruction A–E and Appendix A. Discloses previously read V1 and prior hostile-model work. It also records reviewer-authored computations/diagnostics as such; those do not become extra accepted statements. |
| `reviews/GEOMETRY/TWO_SPIRAL_GLOBAL_RETURN_REVIEW.md` | Lead module hash `e8272143ebaaa3bf672cda12b41b43eb0048ad42433707204641eb93f480606f`; full generalized two-monopole argument. Discloses receiving the invariant/accessibility outline before the saved proof. It is not a pristine blind review. |
| `reviews/PHYSICS/C1_GLOBAL_REVIEW.md` | Same lead hash; additionally binds STRATEGY V3 `64e04e76536cca39e52536fa946467aeff01f30c71c22dda309edab43d85a259`, earlier enclosure V2 and field-definition packet. Checks exact domains, dimensional coefficients, local discreteness, accessible component, disk-rim limits and hostile topology cases. Discloses earlier physical-review exposure. |
| `reviews/ANALYSIS/NONNESTED_RELATIVE_SPECTRUM_REVIEW.md` | Lead module `f3e4e4813cb4036df58a67fda5d31c10d263894fe076b1f9a1d70a037c64aa6e` and P3 Appendix A hash; complete reconstruction of covariance, full coincidence-kernel injection, the $-1$ spectral exception and original-plane residual. |

These module hashes come from their read bindings/reviews; their standalone author-module bytes were not reread or rehashed here. Fresh REQ4 binds the complete assembled P4, whose bytes were checked directly.

Relevant corrections in `P/ERRATA.md` are explicit, and retained:

- **Item 4:** D2 V2 asserts radical containment, not equality, and fixes the $b_i$-adjoint convention. The final submitted S3/P3 include these refinements and the expanded appendix.
- **Item 5:** An earlier generic-operator caution about $C\delta_d$ does not describe the actual relative unitary operator. Here $K-K^*=icK^*K$; $K\delta_d=0$ does give $K^*\delta_d=C\delta_d=0$, through smooth kernels. The D2 review's line 92 retains the older generic wording, but its proof needs only the diagonal identity. The explicit erratum resolves that wording; it is not a new defect in the submitted theorem.
- **Items 6–8:** Single-center multipoles do not cover two centers; the two-spiral proof is separate. Both coefficients and the nonzero constant are essential. Final REQ4 removes enclosure and uses $\overline D\cap P_0$, not the invalid substitution $\overline{D\cap P_0}$. Earlier equal-amplitude/enclosure drafts do not delimit the accepted final scope.
- **Item 3:** B1's claim of arbitrary-target finite-moment completeness was corrected to a same-fixed-response-space statement. B1 is not part of the two fresh scopes audited here; no B1 completeness theorem is attributed to REQ3/REQ4.
- The ERRATA header's “REQ4 pending” is preparation-time text; its final addendum records the actual completed REQ4. Frozen author statements saying no verifier was called are likewise pre-submission status. The actual returns determine original acceptance. No Lean/formal acceptance is claimed.

## 5. Interface with the correctly reviewed C093–C095 chain

This is an applicability comparison with the existing C093–C095 card, not a newly reconstructed dependency genealogy.

| C093–C095 positive mechanism retained from the baseline | What C087 supplies; what does not transfer |
|---|---|
| Complete augmented two-wall section for small **general local axisymmetric analytic Helmholtz** perturbations of $q_0(\lambda)$, with two real controls, real walls and actual outgoing inner response | The C087 appendix supplies a fixed smooth-obstacle forward inverse and complete physical normalization. Its $I+\text{compact}$ shell form is not the analytic two-wall inverse. It supplies no moving-wall surjectivity, modulus normalization, derivative-loss estimate, positive terminal width or control elimination. A merely local input is also outside REQ3's stated smooth Herglotz / original-plane incidence unless a legitimate extension is separately identified. |
| Finite common remote tori illuminated by the **same original unit plane**, with true CFIE response, all mutual scattering, finite Bessel-bundle approximation and small returned field | REQ4-A excludes precisely (4A); it does not exclude these genuine distributed boundary responses. The finite number of tori is not a finite number of complex monopoles. The local $q_0$, actual local incident $g$, and total outgoing response are different objects. No two-disk branch geometry or two-spiral profile has been identified for them. The fixed-obstacle forward inverse alone supplies none of the baseline's quantitative illumination or small-feedback estimates. |
| Joint tight-tail / degree closure: one finite geometry fixed before all projections, nonzero winding, full function limit, $c=0$, and $g=p+S_C[p+w]$ | C087 has neither such parameter controls nor a degree/root theorem. Its compact spectral correction is not this compact nonlinear fixed-point/degree argument. REQ3-A applies to the final complete original-plane obstacles as an identity; it does not obstruct their already established closure. |

For the final pair $D_1=A\cup C_{\rm common}$, $D_2=B\cup C_{\rm common}$, strict closure inclusion fails on the common material boundary. REQ3-B–D therefore cannot be applied to the full pair by declaring it strictly nested. Keeping only the central $A\Subset B$ changes the actual incident field to the local $g$, and drops the original-plane return through the common material. In (3A), a common-wall pairing can vanish because the other field has zero trace there; this does **not** mean the actual common-material sources vanish from either scattering problem or from $g$.

The baseline's early entire auxiliary family $(1-t)q_0+tp$ also remains valid in its stated scope. It is not the pure original $p$, and it is not the outgoing branch-singular family (4A). REQ3's physical radial calibration illustrates why auxiliary input distinctions matter; it cannot change that affine family into a plane-wave match. REQ4-B is an unmatched pair, so it cannot contradict the baseline's exact matched final pair.

Thus C087 and C093–C095 are consistent positive history: an exact source-family impossibility and a precisely delimited energy mechanism coexist with a later full distributed-source realization and joint closure. No universal source impossibility follows by combining their verdicts.

## 6. Current fixed-original-CB and full-X use/debt

The current X object is used only as the **candidate interface** recorded in [GENERAL_X_NEW_ARCHITECTURE.md](GENERAL_X_NEW_ARCHITECTURE.md) and the already returned [constant-modulus consumer card](CONSTANT_MODULUS_CONSUMER_INTERFACE.md). Let $E_\infty$ denote their common unbounded exterior, avoiding confusion with REQ3's shell eigenspace $E$. The architecture takes

\[
O_j=G_j\setminus\overline{E_\infty},\qquad
\mathcal E_j=\ker(-\Delta_{D,O_j}-k^2),\qquad
\mathfrak G=\{\mathcal S_\Sigma^+r_e|_B:e\in\mathcal E_1\oplus\mathcal E_2\}.
\]

It retains both full variational spaces and hidden fields. Its all-state weak traces, edge extension, exact source kernel, entire continuation and one-sided assertion belong to a11's probe. None is newly claimed proved by this card. The desired downstream separator would exclude $p|_B\in\mathfrak G$, or the stronger constant-norm PSD feasibility. The sibling's completed consumer search is not repeated.

| Already proved C087 input | Exact present use or missing hypothesis |
|---|---|
| (3A), with the complete own-solid distributional sources | Valid source audit for any smooth original pair, including the current class. It preserves hidden fields and both walls. At matching it is a consequence of the actual data, not a second incompatible source restriction. It gives no sign for the full X cross terms. |
| (3B)–(3D), full $E$ and finite angular correction | For an actual strict N pair, it rules out deleting the resonant correction and gives its quantitative lower bound. A consumer would need an independent original-plane upper bound incompatible with (3D). C087 supplies none. X is not strictly nested, so its full source-image matrix cannot inherit this form by a union/hull replacement. |
| Fixed-obstacle CFIE inverse, smooth angular kernels and cap passage | Useful legitimate forward-response foundations at a fixed smooth geometry, with no nonresonance exclusion. They do not establish uniform analytic control, the all-state conormals on the current $O_j$, or a source inequality for the X image. |
| (4A), a genuine original-plane source-family exclusion | This would be a non-equivalent obstruction **if** an actual source were proved to have exactly that complete far field, with all listed branch/profile parameters. No such reduction of the current CB response or full $\mathfrak G$ is available. Finite dimension, two real phases, two original walls, or a finite number of eigenfunctions is not that reduction. |
| Entire outgoing Helmholtz field is zero; complete Rellich/continuation [P4:63, 108–131] | This can support the new X one-sided argument **after** its source-support complement is proved connected and the continued entire component is legally identified with the outgoing branch. It supplies that final standard implication, not the support connectivity, edge trace, image kernel or two-sided identification. No new general transfer has been proved here. Two-sided interference is precisely what that one-sided implication leaves. |
| Full coincidence-kernel injection used in (4B) | Proved for separated balls because $D_2\subset G_1$. In crossing X geometry, $U_1$ is not defined through $D_1\cap D_2$, so this map into the **whole** $E(D_2,k^2)$ is unavailable. The existing finite $\mathcal E_j$ interface is the appropriate different object; C087 does not pay its remaining source estimate. |
| Infinite signed relative spectrum and zero real scalar at an unmatched original plane | A decisive countertest to a universal finite-rank positivity repair over arbitrary pairs, even when each obstacle is CB. It does not refute a condition specific to matched crossing X pairs, which the balls do not satisfy. Nor does it turn the relative angular operator into the finite X Gram form. |

The positive answer is therefore precise: C087 already supplies a complete source identity, a useful coercive framework with an unavoidable quantified resonance correction, an actual analytic family exclusion beyond moment tests, a fixed-geometry forward inverse, and full-spectrum/physical-return arguments. **None currently supplies the missing independent two-sided original-plane comparison.** The entire-outgoing lemma is a possible foundation for a11's already assigned one-sided step; it does not furnish a separate consumer. A general PSD separator, pure-$p$ incompatibility, or source classification would still need an additional proved geometric/analytic input. This conclusion is about applicability, not the validity of the original accepted history or its current fact-id registration.

## 7. Exact S/P/review reading ledger

This ledger records **sub58's reading in this turn**. It does not assert that main read the originals or that C087 as a whole has been audited. Root can update its ledger after actually reading this card.

| Source | Actual coverage |
|---|---|
| Current `PROBLEM.md`, `expert_guidance/GUIDANCE.md` | Full text, before selecting sources. No goal/control action taken. |
| `H/RESULT.md`; `P/RESULT.md` | All 1–37; all 1–52. |
| **S3** | **All 1–51**, including every A–E quantifier and scope sentence. |
| **P3** | **All 1–384**: §§1–3, 1–107; §4, 109–210; §5, 212–238; §§6–8, 240–286; Appendix A, 288–384. An initial combined display truncated part of the calibration; 240–288 were subsequently read separately. No unread proof range remains. |
| **S4** | **All 1–31**, including different normalizations and separate A/B scopes. |
| **P4** | **All 1–187**, obtained as 1–85 and 86–187: source/spiral/topology/return 1–47; actual spectrum 49–79; reproduced foundation 82–182; final scope 185–187. No unread proof range remains. |
| `P/reviews/ANALYSIS/D2_RELATIVE_REVIEW.md` | **All 1–126**. Initial truncation was repaired by separate 55–85 reading. Includes the hostile off-solution lift, adjoints, calibration, appendix, reviewer computation disclosure and limits. |
| `P/reviews/GEOMETRY/TWO_SPIRAL_GLOBAL_RETURN_REVIEW.md` | **All 1–111**. |
| `P/reviews/PHYSICS/C1_GLOBAL_REVIEW.md` | **All 1–137**. Initial truncation was repaired by separate 26–95 reading. |
| `P/reviews/ANALYSIS/NONNESTED_RELATIVE_SPECTRUM_REVIEW.md` | **All 1–132**. |
| `P/resp3_structured.json`; `P/resp4_structured.json` | **All 11 lines each**, including full echoed statements, full exposed verification reports, verdicts, empty errors/gaps, and endpoint fields. These are actual preserved returns, not an author's status summary. |
| `P/INPUT_BINDING_REQ3.json`, `RETURN_BINDING_REQ3.json`, `INPUT_BINDING_REQ4.json`, `RETURN_BINDING_REQ4.json` | Full contents, including input/module review lists and exposure limitations. |
| `P/ACCEPT_REQ3.md`; `P/ACCEPT_REQ4.md`; `P/ERRATA.md` | All 1–7; all 1–15; all 1–21. |
| `P/reviews/PHYSICS/C1_GLOBAL_INPUT_BINDING.json`; `P/reviews/ANALYSIS/NONNESTED_RELATIVE_SPECTRUM_INPUT_RECHECK.txt` | Full contents. Bindings only; not a claim to have reread every bound standalone file. |
| `H/root_checks/request_snapshots/req3/EXPOSED_NATIVE_TEXT_BINDING.json` and corresponding `req4/` file | Full contents; distinguishes exact exposed text from parsed structured return and raw HTTP evidence. |
| `P/req3.json`, `req4.json`; raw `resp3_exposed_text.txt`, `resp4_exposed_text.txt` | Container keys and SHA-256 checks; request S/P fields and returned statement fields also checked against read originals. Raw duplicate text/wrapper serialization was not separately read as a second report. |
| `materials/task_packet/SOURCE_MAP.json` | Initial whole-file output truncated: **not a full read**. Subsequently read the baseline, integrity policy, scope limits and R014/R019 entries explicitly; queried for C087 and found no entry. |
| `materials/rethlas-history-20261021/START_HERE.md`; `materials/history-preservation-20261021/README.zh-CN.md` | Full contents. No other project's files accessed. |
| `C093_C095_POSITIVE_REUSE.md` | **All 1–90**, including addendum, mechanisms, exact-review distinctions and its own reading ledger. This turn did **not** reread its underlying R019 or C093/C095 reviews. |
| `GENERAL_X_NEW_ARCHITECTURE.md`; `CONSTANT_MODULUS_CONSUMER_INTERFACE.md` | **All 1–77**; **all 1–103**. Interface/status context only; no in-flight a11 proof read or duplicate analysis undertaken. |
| `ROUTES.md`, `N_HISTORY_AUDIT.md`, `X_HISTORY_AUDIT.md`, `RESEARCH_REVIEW.md`, `PURE_PLANE_NEW_ARCHITECTURE.md` | Targeted search excerpts only, including ROUTES' C087 warning and current source-image context. No whole-file reading claim. No additional historical theorem is inferred from these excerpts. |

**Exact unread relevant author-version ranges:** `P/tasks/D2/RELATIVE_STATEMENT.md` (V1) 1–49 and `RELATIVE_PROOF.md` (V1) 1–284; `P/lead/TWO_SPIRAL_GLOBAL_RETURN.md` 1–38; `P/lead/NONNESTED_RELATIVE_SPECTRUM_TEST.md` 1–29; `P/tasks/STRATEGY/TWO_SOURCE_ENCLOSURE_V2.md` 1–156; `TWO_SOURCE_GLOBAL_RETURN_V3.md` 1–197. Only their line counts and/or the original reviewers' bindings were inspected. The actual carrying arguments were read in the final submitted P3/P4, so these unread duplicate/earlier versions are not a gap in the claimed final-S/P reading. D2 V2's separate author-path copies were not mechanically reread; the bound submitted S3/P3 were read completely.

REQ1/REQ2 statements/proofs and other C087 tasks, reviewer PDFs/search files, certificate programs, stored arithmetic outputs, and other unlisted archive files were not read. No historical certificate was executed. No external paper theorem is newly imported; the original reviews' reports of their own literature/computation checks are reported as their evidence, not this turn's work. C093–C095 R019 lines 1–2044 and its original review package remain entirely unread **in this turn**, with their established baseline preserved through the specified existing card. No C054/C020/C029 audit was duplicated.

Only this requested card was written. No fact/GM submission, mathematical computation, physical construction, private worker-memory access, shared ledger/control edit, helper/worker launch, Goal/model/account change, or external publication was performed.
