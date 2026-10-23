# Fixed-radius Gevrey dual measurements: literature and interface advice

ADVICE_ONLY — sub66, follow-up in the same activation, 2026-10-22 UTC.
execution_backend: PHAROS. No new fact, proof submission, or actual control price is claimed.

**Recommendation.** Attempt a local, weighted, mean-zero-quotient interpolation lemma. At the **same Gevrey order $s>1$**, positive source width and fixed positive control radius support a credible **Hölder** mechanism, with an exponent depending on both widths. A logarithmic prefactor can appear in a direct truncation estimate; fixed strict spectral margins should absorb it at the cost of a smaller Hölder exponent. Localization has a potentially large but priceable fixed cost. None of the sources below already proves the exact physical-adjoint statement.

The important distinction is between an independently fixed control radius and a source regularity radius. They need not be ordered. The proposed mechanism does **not** put the adjoint density itself into the control ball, and does not retain R2B31's square-root exponent without a width comparison.

All local paths in this note are relative to the project root. This is the narrow Step 3 follow-up to `RUNGE_PRICE_ADVICE.md` / GM `41b8f5f3c42bde46`.

## 1. The existing input and the exact gap

Native `fact_get` confirmed R18, **aa9b6ba2ea9d515f**. Its immutable historical AUTHOR_UNVERIFIED header is not its current gate status. Read its statement, proof P.6 in full, and relevant P.7 transport paragraphs.

- R18 S2 uses
  \[
  N_{s,\rho}(h)=\sum_{\alpha\in\mathbb N^2}
       \frac{\rho^{|\alpha|}}{(|\alpha|!)^s}\|\partial^\alpha h\|_\infty.
  \]
  S6 fixes $\rho_r>0$ independently, with real profiles supported in $A_1$ and $\int\mu_0\widehat r\,dw=0$.
- P.6 (60), (63) give complete Poisson and FF4 kernels with source derivatives bounded by $AB^{|\alpha|}(|\alpha|!)^s$, uniformly on the **entire** prescribed complex observation compacts. Observer derivatives have separately paid Cauchy factors. Their order does not consume the source width.
- P.7 after (73), through (74), transports those bounds into the actual $q$-chart, with a positive common source width, and preserves $r_f\,dS_f=\mu_0\widehat r\,dw$. This is the appropriate route to a weighted density in the profile coordinates.

These are strong-side inputs. A worker still must identify the full real $X^*$ adjoint and obtain a bound linear in $M=\|\lambda\|_{X^*}$ for its actual scalar densities in those coordinates. Pointwise kernel estimates should be used as $X$-valued derivative estimates before applying $\lambda$; do not assume that an arbitrary $X^*$ functional is the $H^{-1/2}$ surface density used in R2B31.

R2B31 `workers/stage11r2b/results/launch-20261022/C_PARTIAL_WALL_QUANTITATIVE_PROPAGATION/P.md`, §§3–4, was reread. Its (P12)–(P13) interpolate $H^{-m-2}$ and $H^{m+2}$. The exact replacement needed here is supported fixed-radius dual smallness $\Longrightarrow$ small localized conormal modulo one real scalar. Bounds for each finite Sobolev order, with untracked constants, do not provide this replacement.

## 2. Primary sources and applicability

**[MS03] Fixed-radius algebra, differentiation, and compact support.** Jean-Pierre Marco–David Sauzin, *Stability and instability for Gevrey quasi-convex near-integrable Hamiltonian systems*, Publ. Math. IHÉS 96 (2003), 199–275, [published PDF](https://www.numdam.org/item/PMIHES_2003__96__199_0.pdf). Read Appendix A.1, printed pp.267–270, including all proofs of Lemmas A.1–A.3; also Proposition A.1's composition statement at p.270.

Their norm (A.1) is $\sum_k L^{s|k|}(k!)^{-s}\|\partial^k h\|_\infty$, with multi-index factorial. Lemma A.1 is its Banach algebra estimate; A.2 records a strict $L$-loss for differentiation; A.3 constructs a compactly supported function for **every fixed $L>0$, $s>1$**. Its proof uses a flat exponential with an adjustable coefficient, not rescaling a fixed bump while silently retaining its norm. At $L^s=\rho$, this norm dominates R18's total-factorial norm. The reverse comparison needs a dimension-dependent radius change. Thus the source supplies control-test cutoffs, but its composition theorem cannot identify arbitrary independent radii for free.

**[MS04] Quantitative cost of a fixed-radius cutoff.** Marco–Sauzin, *Wandering domains and random walks in Gevrey near-integrable systems*, ETDS 24 (2004), 1619–1666. Read author [mp_arc PDF](https://web.ma.utexas.edu/mp_arc/c/04/04-43.pdf), Lemma 3.3, Remark 3.1 and complete proof, printed pp.15–16 (PDF pages 16–17). For fixed $s>1,\Lambda>0$ and real $p>2$, it constructs a cutoff equal to one on $[-1/(2p),1/(2p)]$, zero outside $[-1/p,1/p]$, and
\[
\|\eta_{p,\Lambda}\|_{s,\Lambda}
       \le \exp(C_{s,\Lambda}p^{1/(s-1)}).
\]
Remark 3.1 gives its compactly supported real-line version. Integration and normalization of the flat exponential produce the plateau; the proof explicitly prices its normalization. Translates and finite products suggest cutoffs on fixed coordinate rectangles inside the annulus. The displayed cost is controlled for a fixed margin; it is not uniform as that margin vanishes. This source was read through the web PDF; direct download attempts returned HTTP 403, so no local PDF is claimed for MS04.

**[DR14] Fourier decay and the dual quantifiers.** Aparajita Dasgupta–Michael Ruzhansky, *Gevrey functions and ultradistributions on compact Lie groups and homogeneous spaces*, Bull. Sci. Math. 138 (2014), 756–782, [published PDF](https://backoffice.biblio.ugent.be/download/8585191/8585192), also [arXiv:1208.1883v1](https://arxiv.org/abs/1208.1883v1). Theorem 2.3 characterizes Gevrey functions by $e^{-a\langle\xi\rangle^{1/s}}$ decay. Read the theorem and proof, especially Lemma 3.5 and (3.17)–(3.23): optimization over **one all-order factorial bound** yields the exponential decay. The torus case applies to a localized coordinate function extended periodically.

Theorem 2.5 concerns the duals of entire Roumieu/Beurling spaces, with different “every width”/“some width” quantifiers; §§4–5 explain the sequence-space interpretation. It is **not** a norm equivalence for the dual of R18's single supported Banach space. The needed fixed-radius weak estimate must instead come from testing explicitly priced localized Fourier modes. Statements were checked in the published paper; the full Fourier proof was read in v1 and its quantitative steps cross-checked in the published copy.

**[M17] Quantified derivative-to-Fourier conversion.** Baptiste Morisse, *On the action of pseudo-differential operators on Gevrey spaces*, [arXiv:1709.02591v1](https://arxiv.org/abs/1709.02591v1), §2.1, Definitions 2.1–2.2, Proposition 2.1 and proof, pp.2–4; Lemma 2.2(3), p.4. Published as Asymptotic Analysis 117 (2020), 27–42; the proof read here is the arXiv copy.

For compact support and derivative growth $R^{|\alpha|}(|\alpha|!)^s$, Proposition 2.1 states inclusion in $\|e^{\tau\langle D\rangle^{1/s}}u\|_2<\infty$ for $\tau<sR^{-1/s}$, with quantified blow-up at the threshold. The proof expands the exponential and uses factorial bounds and Stirling. In a transplant, retain its intermediate $e^\tau$ factor and pay coordinate/dimension norm conversions; do not advertise that threshold as a sharp constant for R18's norm. A conservative smaller width is sufficient. Lemma 2.2(3) absorbs any fixed polynomial frequency factor using a strict positive spectral margin. No pseudodifferential theorem from later sections is needed here.

**[BS07] The interpolation step once both weighted norms are paid.** Pascal Bégout–Fernando Soria, *A generalized interpolation inequality and its application to the stabilization of damped equations*, JDE 240 (2007), 324–356, [arXiv:1207.2030v2](https://arxiv.org/abs/1207.2030v2). Read §2, hypotheses (2.1)–(2.3), Theorem 2.1 on p.8 and its complete proof pp.9–10. It gives weighted interpolation on an arbitrary measure space when suitable concave functions dominate one through the two weights. The proof normalizes $|f|^p$ to a probability measure and uses Jensen and Cauchy–Schwarz.

For counting measure on Fourier indices, the direct specialization to weights $e^{-2b t_n}$, $e^{2a t_n}$, $t_n=|n|^{1/s}$, and concave powers gives the usual exponent $\theta=a/(a+b)$. This addresses the last weighted interpolation step, **not** localization, the physical adjoint, or the identification of its weak norm.

**[DR16] Spectral alternative and its geometric limitation.** Dasgupta–Ruzhansky, *Eigenfunction expansions of ultradifferentiable functions and ultradistributions*, Trans. AMS 368 (2016), 8481–8498, [arXiv:1410.2637v2](https://arxiv.org/abs/1410.2637v2). Read Theorem 2.3(v), Theorem 2.4, Corollary 2.5, Theorems 2.7–2.8, and the proof of 2.4, pp.11–13. Theorem 2.4 uses the associated function of a weight sequence; Corollary 2.5 gives $e^{-a\lambda_j^{1/(s\nu)}}$ for an elliptic operator of order $\nu$. Its identification with coordinate Gevrey regularity assumes analytic manifold/operator. This does not justify replacing the local R18 chart by the Laplace–Beltrami spectrum of the entire merely smooth wall. Use Euclidean Fourier modes or an artificial flat torus after localization. For more general ultradifferentiable weights, comparison of the two associated functions would determine the modulus; “ultradifferentiable” alone does not select a Hölder exponent.

**[DK23] The supplied Runge hit does not fill this interface.** Andreas Debrouwere–Thomas Kalmes, *Quantitative Runge type approximation theorems for zero solutions of certain partial differential operators*, [arXiv:2209.10794v2](https://arxiv.org/abs/2209.10794v2), latest arXiv revision 16 May 2023; journal DOI 10.1016/j.aim.2025.110413.

Corollary 5.8, p.23, treats $P(t,x)=\alpha t^r-Q(x)$, with $Q$ elliptic, $\deg Q>r$, a principal-symbol separation condition and slice-complement geometry. It approximates free null solutions on tubular domains with a polynomial bound in **compact-set sup norms**. Theorem 5.5 is the relevant elliptic analogue, but still has free PDE solutions. Read both statements/proofs and §2 (2.1)–(2.2); read Proposition 4.7 and its first auxiliary claim. Its proof has exponent $s'=\text{input-dependent}$ followed by an exponent of the form $s'(r_1+d+1)+K+r_2+d$ for finite derivative orders. There is no fixed supported real-control Gevrey norm, weighted quotient, or outgoing physical adjoint. Do not sum those finite-order estimates into a Gevrey claim. Further Runge investigation of this source is unnecessary for Step 3.

## 3. Applicability map

| Interface | Supported mechanism | Input the worker still must supply |
|---|---|---|
| Full $X^*$ to a local all-order bound | R18 P.6/P.7, bounded duality on $X$-valued kernels | Correct real transpose; actual local zero-Dirichlet adjoint; uniform amplitude $C M$, source width and exact measures |
| Supported tests at prescribed $\rho_r$ | MS03/MS04, cutoff times a Fourier mode | Fixed support margin, explicit cutoff norm in R18 convention, frequency growth constant |
| Exact mean-zero quotient | Fixed bounded rank-one correction | A real supported $\psi$ with $\int\mu_0\psi=1$, its norm and one scalar independent of frequency |
| Dual measurement to negative exponential norm | Explicit tests; DR14 supplies the Fourier framework | A norm inequality with $\delta$, not mere membership in an ultradistribution space |
| Positive exponential norm | R18 all-order bound, localization, DR14/M17 | Strict positive width after weight/chart/cutoff operations; dimension and Fourier scaling constants |
| Weighted interpolation | BS07 Theorem 2.1 | The two preceding inequalities at declared independent widths |
| Localized full conormal | Ordinary real component plus balanced phase component | Both measurements, $\min\lvert q\rvert>0$, exact scalar subtraction and finite-order chart conversion |
| Small Cauchy source for continuation | R2B31 P§4 (P14)–(P16), at AUTHOR scope | Recheck for this actual full $X^*$ adjoint; no new Runge-price conclusion here |

## 4. What modulus the mechanism supports

Write $M$ for an a priori amplitude proportional to $\|\lambda\|_{X^*}$, and $\delta$ for the actual restricted dual norm. Distinguish:

- $\rho_c>0$: the fixed input radius of a control factor;
- $r_a>0$: the available same-order density radius after R18 transport;
- $d_0>0$: fixed localization/support separation;
- $a_0>0$: resulting Fourier decay width;
- $b_0>0$: growth width of the oscillatory tests in the **unchanged** control norm.

These are fixed before $\delta/M$ is selected. A cutoff at a larger prescribed norm radius is available at a cost; reducing the control radius is not an admissible shortcut. Test-frequency growth should have the form $C_{\rm cut}e^{b_0N^{1/s}}$, while the source tail has $C_aM e^{-a_0N^{1/s}}$. The project norm suggests $b_0$ proportional to $\rho_c^{1/s}$. The decay width $a_0$ comes from a paid common radius $r_{\rm eff}$ for the localized weighted density $\chi\mu(u-c_u)$, including the separate weight and cutoff widths, and is proportional to $r_{\rm eff}^{1/s}$ after normalization and dimension factors. Do not identify $r_{\rm eff}$ with $r_a$, or $a_0$ with $b_0$, without those payments.

**Conditional technique conclusion, to be verified in the worker lemma:** in the small-measurement regime $0<\delta\ll M$, if these estimates hold, a truncation bound has the structure
\[
\|F\|_{H^j}\le C_j(1+N)^{p_j}
       \bigl(\delta e^{b_0N^{1/s}}+M e^{-a_0N^{1/s}}\bigr).
\tag{T}
\]
Balancing suggests the exponent $\theta_*=a_0/(a_0+b_0)$, with a polynomial in $\log(M/\delta)$ if that exact threshold is retained. Alternatively choose $0<a<a_0$, $b>b_0$, establish positive/negative exponentially weighted $\ell^2$ bounds, and apply BS07. This gives $\theta=a/(a+b)$ for $L^2$; fixed $H^j$ requirements can consume a further strict spectral margin. Hence a slightly smaller positive Hölder exponent is the sensible first deliverable. Neither a universal exponent nor $1/2$ is justified merely by “both radii are positive.”

This is **not a logarithmic-stability obstruction** at equal Gevrey order. However, if the only a priori regularity is order $s_a>s_c$, a cutoff comparison instead has decay $e^{-aN^{1/s_a}}$ against growth $e^{bN^{1/s_c}}$. It suggests a modulus of the type
\[
M\exp\{-c[\log(M/\delta)]^{s_c/s_a}\},
\]
up to polynomial factors, rather than a positive power of $\delta/M$. This is a limitation of this mechanism, not a lower bound for the actual operator. Finite Sobolev a priori tails would produce logarithmic powers instead. R18's current $s$-input family supplies same-order kernel bounds; its $s_+>s$ outputs cannot silently be reused in that conclusion.

MS04 also shows why a support margin is a material constant: fixed-radius localization may cost $\exp(Cd_0^{-1/(s-1)})$ after fixed coordinate scaling. It is finite at fixed $d_0$, potentially very large. No source examined makes it uniform as a seed/chart/channel degenerates. This and a possibly tiny Hölder exponent remain visible costs for a later consumer.

## 5. Best concrete worker lemma to attempt

**Proposed lemma, unproved here: localized weighted quotient recovery at independent fixed Gevrey radii.** Fix $s>1$, nested bounded coordinate sets $K\Subset V_0\Subset V\Subset\operatorname{int}A_1$, a positive Gevrey weight $\mu=\mu_0$ on a neighborhood of $\overline V$, and independent $\rho_c,r_a>0$. Record their separations, upper/lower weight bounds and all-order constants. Let $u$ be real and satisfy
\[
N_{s,r_a}(u;V)\le M,
\qquad
\delta=\sup_{\substack{h\ {m real},\ \operatorname{supp}h\Subset V\\
                         N_{s,\rho_c}(h)\le1,\ \int\mu h=0}}
                   \left|\int\mu u h\right|.
\tag{L1}
\]
Fix once nonnegative $\psi\in G^s_c(V)$ with $N_{s,\rho_c}(\psi)<\infty$ and $\int\mu\psi=1$, and set $c_u=\int\mu u\psi$. Seek explicit $C<\infty,\theta>0$, independent of $u,M,\delta$, such that
\[
|c_u|\le C M,\qquad
\|u-c_u\|_{L^2(K)}\le C M^{1-\theta}\delta^\theta.
\tag{L2}
\]
The zero-mean-free version should give $\|u\|_{L^2(K)}$ from unrestricted supported real tests. A finite $H^j(K)$ version is a useful extension, with all extra margins recorded; $j=0$ already fits R2B31's local surface-source step.

**Mechanism to check, not a proof supplied by this note.** Choose a fixed cutoff $\chi=1$ near $K$, supported in $V_0$. In a fixed Fourier box use
\[
h_n=\chi e^{-in\cdot w}
       -\left(\int\mu\chi e^{-in\cdot w}\right)\psi.
\tag{L3}
\]
Use its real and imaginary parts as real controls. The same real scalar $c_u$ then appears for every frequency, and the measured coefficients correspond to $F=\chi\mu(u-c_u)$. Prove the explicit fixed-radius test estimate and the positive-width tail estimate, then (T) or the weighted interpolation step. The control norm of $\psi$, its normalization denominator, and the weight belong in $C$. Subtracting the unweighted Fourier zero mode would be the wrong quotient. Simply approximating a control by a Fourier polynomial would also lose its support; (L3) is a test construction, not a proposed physical control truncation.

For a physical family, the lemma must hold uniformly only over the declared finite positive-scale R18 input ball. Its constants can depend on that ball's paid kernel and transport bounds. Do not assert uniformity in an unpriced changing seed.

**Additional inputs to reach actual adjoint Cauchy data.** On the protected cap, verify the real control transpose gives, up to its declared signs and R18's factor $1/4$,
\[
A_\lambda=\operatorname{Re}(q\overline{a_\lambda}),
\qquad B_\lambda=\operatorname{Im}(a_\lambda/q),
\qquad a_\lambda=\partial_\nu v_\lambda.
\]
Apply the unrestricted lemma to the ordinary component and the weighted quotient lemma to the phase component. Then the identity to check in the physical convention is
\[
a_\lambda-i c q
       =\frac{A_\lambda}{\overline q}+i q(B_\lambda-c).
\tag{L4}
\]
If $v_\lambda$ and the actual $U$ both have zero Dirichlet trace there, $y=v_\lambda-i cU$ has zero trace and its conormal is (L4). A localized $L^2$ estimate therefore gives the small Cauchy datum needed for the surface source in R2B31 (P15). Phase measurements alone leave the other real component uncontrolled.

The worker must also supply: the local PDE realization of the full $X^*$ adjoint; its source-free collar and $H^1$ a priori bound; all measure factors; $\min|q|>0$ on the cap; and the ordinary factor's admissible oscillatory-test norm. If the ordinary and phase norms live in different native charts, apply the lemma separately in those charts and compare **finite-order output norms**. R18's positive-radius chart composition does not authorize composing arbitrary tests into an independently larger fixed control radius. Keep the full observation sets in $M$; an artificial Fourier box only organizes the local density.

Recommended boundary of a future worker assignment: (L1)–(L4) with a verified localized Cauchy estimate and a complete constant/width ledger. This note only proposes that assignment. No Runge inversion, target extension payment, actual $B(e)$, nonlinear response budget or reentry follows from this note.

## 6. Reading and download ledger

Reused first: `RUNGE_PRICE_ADVICE.md`, GM `41b8f5f3c42bde46`, local survey/note inventory, R2B31 P§§3–4 and native R18. The existing local Gevrey mentions were primarily diffraction or boundary regularity, not this fixed-radius dual conversion. Read current activation guidance and the do-not-cite section; no frozen author packet, route board, global memory, or fact graph was edited. The general prior-work skill was used only for this directed source investigation; its dispatch/store-update workflow was excluded by the explicit assignment.

New local primary PDFs, each with a `.txt` extracted once:

| File under `literature/papers/` | PDF SHA-256 |
|---|---|
| `Marco_Sauzin_2003_Gevrey.pdf` | `da1ec2d4aa11f66d762c6aa55617aeb35bf523c35b08e4352f2bb44f3adba1b5` |
| `1208.1883v1.pdf` | `94485d12215c98c53dd5e67b859754b2ffa4860c14bf80aef0ef74ddae05172d` |
| `Dasgupta_Ruzhansky_2014_Gevrey_published.pdf` | `c26f038085ea43a5c6fcb8e2ea22f0951ddc2c3864a7d138876b29b171751d36` |
| `1410.2637v2.pdf` | `b882b6532b58f3f3eb864d52656277f026a5d258eb5cf3cfb9b7597e54bd6027` |
| `1709.02591v1.pdf` | `0d28f680e5431f9c934da624245d40b51a6cf0a8b88e14c889eed2ebe1c4d27c` |
| `1207.2030v2.pdf` | `2c258501c2653a80fd8b259a8c4c147082b1e89d109040363ac9a551d8e5050a` |
| `2209.10794v2.pdf` | `12052d459657d0657d9a0d7cbe43661375d96439a82cee385b0428f7054f41ad` |

The arXiv records list v1 only for 1208.1883 and 1709.02591, v2 for 1410.2637 (9 January 2016), 1207.2030 (24 March 2015), and 2209.10794 (16 May 2023). The Morisse PDF has an internal 2018 title-page date while retaining its 2017 v1 identifier; no later version number is invented. Targeted correction searches found a separate correction for Dasgupta–Ruzhansky Part III, which is not used here, and no relevant mathematical correction to the specific results relied upon; this is not an exhaustive bibliographic certification.

Native theorem searches for fixed-radius dual interpolation and Gevrey Fourier truncation produced no exact transplant theorem. Primary web searches found the sources above. Reading scopes are explicitly local theorem/proof scopes, not claims to have read every downloaded paper in full.

No mathematical computation, `fact_submit`, dispatch, helper launch, Goal/control action, external publication, other-project access or protected-file edit was performed.
