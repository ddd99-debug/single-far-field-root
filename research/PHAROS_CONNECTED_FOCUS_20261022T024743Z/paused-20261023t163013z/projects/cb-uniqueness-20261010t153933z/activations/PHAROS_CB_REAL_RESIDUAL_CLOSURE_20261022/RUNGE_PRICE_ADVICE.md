# Runge price advice for the actual residual

ADVICE_ONLY — speculative helper sub66 — 2026-10-22 UTC.
Task: PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022. execution_backend: PHAROS.
This is a literature/interface assessment, not a submitted theorem or native acceptance.

**Recommendation.** Reuse the existing R2B31 quantitative propagation candidate, then attack its missing conversion to the actual R18 profile norm and fixed full observation space. Do not start another qualitative Runge argument. Even granting the requested relative estimate
\[
M:=\|Z\|_{Y^+}\le L(e,\mathcal C)e,
\]
the literature does not yet give the price of this physical control. There is a plausible mechanism: quantitative recovery of the restricted adjoint modulo its real flux direction, propagation to a separator inside the paid extension, and real duality. The useful output must be a bound for the actual residual-dependent target in the norm consumed by the nonlinear construction.

All project-relative paths below are relative to
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z.

**Original source and the exact reusable mechanism.**

Angkana Rüland–Mikko Salo, [Quantitative Runge Approximation and Inverse Problems](https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf), Theorems 2–3, Proposition 3.3, Lemma 4.1 and §4. The [arXiv record](https://arxiv.org/abs/1708.06307) currently lists only v1, dated 21 August 2017. Reused literature/papers/1708.06307v1.pdf and .txt; fetched the previously absent named author PDF as literature/papers/Classical_Runge_L12.pdf and extracted its .txt once. Read author PDF pp. 1–8, including both theorem proofs.

The setting is bounded Lipschitz \(D_1\Subset D_2\), connected \(D_2\setminus\overline{D_1}\), nonempty open \(\Gamma\subset\partial D_2\), and Dirichlet nonresonance on \(D_2\). The operator is real, symmetric, uniformly elliptic, with bounded potential and Lipschitz principal coefficients in dimension three. Boundary controls range freely over \(\widetilde H^{1/2}(\Gamma)\). Writing \(g=u|_{\partial D_2}\), the conclusions are
\[
\begin{array}{lll}
\text{Theorem 2:}&
\|h-u\|_{L^2(D_1)}\le\epsilon\|h\|_{H^1(D_1)},&
\|g\|_{H^{1/2}}\le C\exp(C\epsilon^{-\mu})\|h\|_{L^2(D_1)},\\
\text{Theorem 3:}&
\|\widetilde h-u\|_{L^2(D_1)}
 \le\epsilon\|\widetilde h\|_{H^1(\widetilde D)},&
\|g\|_{H^{1/2}}\le C\epsilon^{-\mu}
 \|\widetilde h\|_{L^2(D_1)},
\end{array}
\]
where \(D_1\Subset\widetilde D\Subset D_2\) and \(\widetilde h\) solves the equation throughout \(\widetilde D\).

The adjoint solves a zero-Dirichlet source problem. Singular-value cutoff gives control cost \(\alpha^{-1}\|h\|_{L^2}\). General targets use logarithmic continuation; extended targets move Green's pairing to \(\partial\widetilde D\), where interior Hölder continuation gives error \(C\|\widetilde h\|_{H^1}\alpha^\delta\). That displacement of the pairing surface is the useful idea.

The phrase “full complex controls” needs precision here: the paper works in the real scalar setting; complexification allows independent real and imaginary Dirichlet data. It does not establish control by a single real shape coefficient multiplying a prescribed complex conormal.

**Existing project work already reaches part of this bridge.**

R2B31 is global-memory entry **eb39d040fec6b17d**, status unverified, with public packet
workers/stage11r2b/results/launch-20261022/C_PARTIAL_WALL_QUANTITATIVE_PROPAGATION/.
Its complete S.md and P.md §§3–4, 6–7 were read for this assessment; this is not a new whole-proof audit.

It already claims, at one fixed actual geometry, for compatible outgoing targets extending through a specified complete inward collar,
\[
\|E_D^+g-Z\|_{X_{m,\tau}}\le\epsilon M,\qquad
\|g\|_{H^{m+2}(\Gamma_D)}\le C_m\epsilon^{-\mu}M,
\quad
\operatorname{Im}\int_{\Gamma_D}\overline q_D g=0.
\tag{R31}
\]
Its \(X_{m,\tau}\) contains a complete real collar with finitely many derivatives and a positive complex tube. It does not explicitly include the full complex FF4 norm. It encodes the balanced real controls by
\[
g=-q_Dh+i r/\overline q_D,\qquad
h=-\operatorname{Re}(g/q_D),\quad
r=\operatorname{Im}(\overline q_Dg),\quad \int r\,dS=0,
\]
on a nonzero-\(q_D\) patch. This is an intermediate representation, not a physical realization theorem.

The normalization matters. Put \(E=\|Z\|_X\). If the domain/norm conversions to the chosen \(X\) are paid, (R31) would give
\[
B_m\ \lesssim\ M^{\mu+1}(\eta E)^{-\mu}
\ \le\ C_m e\,L^{\mu+1}(e/E)^\mu\eta^{-\mu}.
\tag{1}
\]
When \(E\asymp e\), this is \(C_m eL^{\mu+1}\eta^{-\mu}\). The literal Rüland–Salo Theorem 3 has the smaller-domain norm in the price prefactor; its ideal norm-matched scaling would instead be \(Ce(L/\eta)^\mu\). Do not silently substitute that prefactor into R2B31. Both formulas are conditional price bookkeeping, not an accepted current control estimate.

For fixed relative accuracy, a bounded or polylogarithmic \(L\) is therefore potentially useful. An absolute bound \(M=o(1)\) is insufficient. Existing author report **67e790354eab40dc**, workers/stage11n/results/adaptive_propagation_n40/RESULT.md, records why the older N39 absolute-to-relative interpolation combined with its specified three-ball certificates did not pay the residual exponent. Reuse that diagnosis; it excludes neither optimal physical control nor the newly granted relative input. I read its result, not its full proof.

**The operator must remain the actual one.**

For residual \(R=U_B-U_D\), a convenient signed effective control operator is
\[
\mathscr L(f_D,f_B,r)
=E_D^+(q_Df_D)-E_B^+(q_Bf_B)
 -\frac{i}{4}E_D^+(r/\overline q_D).
\tag{2}
\]
Here \(f_D,f_B\) are real ordinary controls on the complete respective walls. The phase profile is real, supported in the paid annulus, and has zero actual surface mean. The factor \(1/4\) is R18's normalization. The last column is an effective response realized asymptotically by its compensated nonlinear construction; it is not an additional ordinary first derivative. All fields in (2) must be compared on the same paid domain. Opposite controls approximate \(-Z\) when a decrement is required.

Actual fact **3079f11ab880c409 (A36)** has, instead,
\[
K(h,r)=\gamma_\Sigma E_D^+[-q_Dh+i r/\overline q_D],
\qquad L_{\rm A36}(h,r,\sigma)=K(h,r)+Q\sigma,
\quad Q=\partial_NU_D.
\]
Its \(\Sigma=\partial B\) is an observation surface. Thus its outer column is not the physical \(-q_Bf_B\) in (2).

For the trace-only version of (2), A36's incoming adjoint \(v_\lambda\), with \(a_\lambda=\partial_\nu v_\lambda|_{\Gamma_D}\), indicates the three restricted observations
\[
\operatorname{Re}(q_D\overline{a_\lambda}),\qquad
-\operatorname{Re}(q_B\overline\lambda),\qquad
-\tfrac14[\operatorname{Im}(a_\lambda/q_D)]_{\mathrm{mod\ constants}}.
\tag{3}
\]
The final quotient comes from testing against actual-area mean-zero profiles. In R18 coordinates its pairing uses the fixed weight \(\mu_0\,dw\), through \(r_f(x_f(w))=\mu_0\widehat r/\mu_f\). Formula (3) is an interface calculation, not a new accepted theorem about the full \(X\) adjoint. For that adjoint the complete observation operator and its transpose must also be included.

A36 gives the inner annihilator
\[
\lambda_D=i(Q-\Lambda_B^-T),\quad
T=U_D|_\Sigma,\quad
\ell_D(-T)=\Pi(T)
=\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(S^2)}^2.
\tag{4}
\]
It proves range closure only in \(H^t(\Sigma)\), \(t\le1/2\). For an actual outer displacement the relevant scalar coupling is \(\operatorname{Re}(q_B\overline{\lambda_D})\), not A36's \(Q\)-column coupling. Its smallness is a price issue. The packet's \(O(e^2)\) projection may supply a compatible \(Z\), but remains AUTHOR_RESEARCH and needs its own strong-domain bounds. No projection makes a forbidden geometric endpoint accessible.

**Precise transplant obstacles.**

| Interface | Payment still required |
|---|---|
| Bounded nonresonant solver | Use complete outgoing/incoming exterior inverses, with recorded inverse norms and exact radiation boundary operators. Do not assume the physical shell is Dirichlet nonresonant or discard its kernels. An auxiliary small coercive ball, as in R2B31, is a different matter. |
| Restricted real data | Quantify approximate phase locking from (3), including the mean-zero quotient and all multiplier constants. Qualitative vanishing of the adjoint is not quantitative recovery of both Cauchy components. Divide by \(q_D\) only on the protected annulus; keep its zeros elsewhere. |
| Actual outer wall and flux | Recompute the physical adjoint using \(q_B\), preserve (4), and either pay the scalar correction or prove the claimed compatible projection. Near a root, a disappearing scalar sensitivity cannot be assigned a uniform inverse price. |
| Extension and topology | The same actual \(Z\) must solve Helmholtz on the larger paid domain, in the appropriate connected fluid branch. Track separating surfaces, source clearances, collar width and target Cauchy norms. Moving \(B\) does not inherit the old \(U_B\) continuation through material. |
| Full \(X\) | R18 uses \(\sup_{\mathcal O}|v|+\sup_{Q_\sigma}|F_v|\), with the entire complex collar and entire complex quadric fixed. A trace \(L^2\) or \(H^{1/2}\) estimate is insufficient. Full outgoing Green representation can potentially price FF4 from complete Cauchy traces, but its surface, constants and complex margins must fit this \(X\). R2B31's smaller tube cannot silently replace it. |
| R18 input norm | A separate smooth control for each finite \(m\) in (R31) gives neither one Gevrey control nor a bound in the fixed-radius R18 profile norm. Smoothing, cutoffs, division, exact mean correction and area transport all need a joint price. Merely selecting a sufficiently smooth approximant is inadequate. |
| Uniform state dependence | Record dependence on the complete exterior inverse, gap/reach/channel scales, annular \(\min|q_D|\), transverse-chart inverse, support and observation margins, Gevrey widths, and any scalar denominator. Fixed-state finite constants do not establish a reusable class. |
| Physical consumer | R18's base ball is local and its output order is \(s_+>s\). It does not provide full-wall forward bounds, mixed ordinary/phase/outer errors, or reentry after complete double-wall motion. Those remain part of H even after a linear price succeeds. |

**One plausible architecture, using the work already available.**

1. Fix the actual state, full \(X\), paid \(Y^+\), and admissible control norms before selecting accuracy. Use a compatible residual-dependent target with its projection error and \(E/e\) comparison paid. Keep complete ordinary controls available on both walls; a fixed-state inner subcontrol estimate is not permission to freeze housing or the outer body throughout a trajectory.
2. Reuse A36's exact incoming jump and real scalar quotient and R2B31's farther-surface Green pairing. Replace the bounded-domain adjoint by the complete physical one. Establish a quantitative estimate after removing only the actual flux direction, with constants on the declared class.
3. The promising new input is **R18 proof P.6**, equations (60), (63): positive-width Gevrey bounds in the source variable for the complete Poisson and FF4 kernels. They suggest an a priori bound for adjoint boundary densities driven by the full \(X^*\), retaining both complex observation compacts. Try to combine that bound with smallness in the dual of the actual fixed-radius profile space, yielding small Cauchy data on a subannulus after the real scalar subtraction. R2B31 P§4 instead interpolates \(H^{-m-2}\) with \(H^{m+2}\); replacing that step by a paid Gevrey estimate is unproved. Explicitly track the width and cutoff losses and resulting continuation exponent.
4. Pair the extended target on a separator strictly inside its paid continuation domain; use real convex duality to obtain a priced control in the physical profile norm. A Hilbert singular-value construction is useful only if all conversions to that norm and to full \(X\) are bounded and priced. Then hand the resulting bound, actual controls and constants to the single nonlinear H consumer.

This is a candidate architecture. R18 P.6 was read directly; its kernel estimates do not themselves prove Step 3 for the restricted adjoint, nor do they cover an arbitrary full-wall moving family.

**First unproved estimate and a worker question.**

Write \(\mathcal U_{\rm phys}\) for a declared real control space: its phase factor must be R18's supported, exactly balanced, fixed-order/fixed-radius transported profile space; its two ordinary factors must price the full-wall norms used by the chosen forward budget. Given the paid relative extension, the first missing consumer estimate is a target-specific bound of the form
\[
|\langle Z,\lambda\rangle_{\mathbb R}|
\le \frac{\eta E}{2}\|\lambda\|_{X^*}
 +B_{\mathcal C}(e,\eta)\,
       \|\mathscr L^*\lambda\|_{\mathcal U_{\rm phys}^*}
\quad\hbox{for every real }\lambda\in X^*,
\tag{5}
\]
with an explicit usable upper bound on \(B_{\mathcal C}\). A worthwhile candidate, when \(E\asymp e\), is
\[
B_{\mathcal C}(e,\eta)
\le C_{\mathcal C}e(1+L(e,\mathcal C))^\nu\eta^{-\mu}.
\tag{6}
\]
Neither (5) nor (6) is currently established here in that control norm. The half-error slack permits approximation of a convex-image closure without asserting attainment in a nonreflexive Gevrey space. The corresponding desired deliverable is an actual control of this budget with \(X\)-error at most \(\eta E\), not a density statement.

**Sharply framed question:** On one fixed finite, positive-scale actual seed pair, with the stated paid \(Y^+\) estimate and its actual compatible \(Z\), can R2B31's scalar-subtracted quantitative adjoint argument be upgraded using R18's complete source-kernel Gevrey bounds to produce, at fixed \(\eta_0=1/16\), real complete-wall controls and an exactly area-balanced R18 profile satisfying (2), \(X\)-error \(\le\eta_0\|Z\|_X\), and a bound (6) in explicitly declared physical norms? Supply the exponent, width losses, geometric dependencies and actual \(B(e)\). If this fails, identify the first quantitative inequality that cannot be paid; do not replace the target by an arbitrary source or return only smooth density.

The question is for the main agent to assign if useful; no worker was dispatched.

**What the resulting price must pass in R18.**

Distinguish Runge accuracy \(\eta_0\), which can remain fixed for one net reduction, from R18's normalized response tolerance. If the selected profile is \(r=B(e)\widehat r\), then
\[
\epsilon=\theta B(e),\qquad
\eta_{\rm R18}\lesssim e/B(e).
\]
All three terms of R18 S13 must fit that latter tolerance:
\[
C_1\sqrt\lambda\,\epsilon^{-1/2}N^{1/2}e^{-cN^{1/s}}
+C_2\lambda/N
+C_3\lambda^{3/2}\epsilon^{1/2}N^{13/2}
\ \lesssim\ e/B(e).
\tag{7}
\]
In particular \(N\gtrsim\lambda B(e)/e\) is a sufficient certification choice for the middle term, not a necessary lower bound on optimal control.

R18's stated construction also fixes \(N=\lceil(A\log(1/\epsilon))^s\rceil\). Thus even \(B(e)/e=O((\log(1/e))^p)\) needs an exponent comparison: for fixed \(\theta\), a price actually of order \((\log(1/e))^p\) with \(p>s\) exceeds what that stated carrier choice pays through the middle term. A changed carrier selection would need its own complete error and geometry budget. Finite Sobolev polynomial cost or the word “polylogarithmic” alone does not close this interface.

The \(s\to s_+\) output, its \(s_+/(s_+-s)\) threshold, whole-wall mixed terms, and same-state reentry remain unpaid by a Runge price. The near-sphere anti-test **710f3a7e2925744b, statement D**, with **c9b870abbc056ca4**, still excludes separated exact endpoints in its stated reference class against arbitrary original CB competitors. A successful local price must not be promoted to such an endpoint without the additional geometric and recurrence payments.

**Reading and provenance ledger.**

- Read PROBLEM.md, AGENTS.md; OPERATOR.md current activation lines 1–22; expert_guidance/GUIDANCE.md current activation and relevant R18/status entries (lines 1–64) and standing source exclusions (347–366). No claim to reread the full historical guidance archive.
- Read the complete materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md and MATHEMATICAL_DIAGNOSTICS.md. Consulted SOURCE_INDEX.md's relevant object/source entries.
- In that packet read reviews/STRATEGY_AUDIT.md §§5–6; reviews/NONLINEAR_CLOSURE_AUDIT.md §§5–7 through its R18 subsection; reviews/FINAL_PROMPT_REVIEW_NONLINEAR.md §§5–7; and the relevant scope/consumer portions of reviews/FINAL_PROMPT_REVIEW_STRATEGY.md. These reviews and diagnostics remain author/advisory material.
- Reused literature/SURVEY.md and literature/notes/1708.06307v1_C3_range_scope.md. The note's older scope check was not treated as the quantitative consumer.
- Read complete statements from fact_graph/facts/3079f11ab880c409.md and aa9b6ba2ea9d515f.md, then retrieved those statements through native fact_get. Read R18 proof P.6 directly. Read 710f3a7e2925744b statement D–E and c9b870abbc056ca4's physical definitions and complete theorem; native 710 statement retrieval also succeeded. Frozen historical AUTHOR_UNVERIFIED headers inside accepted fact text were not rewritten.
- Native calls with an explicit project-name argument initially errored; using the already project-bound tools without that argument succeeded. No verifier service or configuration was changed.
- R2B31 and N40 reading scopes/IDs are recorded above. No worker-local memory was read, no historical whole-archive re-audit was attempted, and no new theorem acceptance is claimed.
- Named author PDF SHA-256: d0137b0638ecec9e109d7e830d30d844814c456aac25acbb7bf9dd8b6399c758. Extracted text SHA-256: 53fb136bd3f055301a9d7a3591c7c78b4f44970cb7dc4e221031d0af3ec66123. Existing arXiv PDF SHA-256: 86168bda9309d38a88813083a08fdcb64ef5a9bc6c696e8a4a885b6d690470f4. The author PDF is identified by URL and hash, not assigned an invented version number.
- No mathematical computation, fact_submit, worker/helper launch, Goal change, external publication, or protected-file edit was performed.
