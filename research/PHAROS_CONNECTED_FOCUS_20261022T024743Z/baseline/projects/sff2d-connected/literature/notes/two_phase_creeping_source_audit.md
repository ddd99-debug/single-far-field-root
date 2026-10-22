# Primary-source audit: two-path creeping waves and the real-phase cap Gram gap

Advisory source report by sub3, 2026-10-21. No fact submission, mathematical computation, additional actor, or physical counterexample construction. The literature statements below are external results, not newly accepted project facts.

## Verdict

**The requested primary paper is now available and has been read in full.** The official Göttingen State and University Library (GDZ) supplies the Russian original, Zayaev–Filippov, *О строгом оправдании формул Фридлендера–Келлера*, Zap. Nauchn. Sem. LOMI **140** (1984), 49–60. Its English translation is *Rigorous justification of the Friedlander–Keller formulas*, J. Soviet Math. **32** (1986), 134–143, DOI [10.1007/BF01084150](https://link.springer.com/article/10.1007/BF01084150). The English full text was **not** obtained; Springer supplied a subscription preview. The readable Russian original is saved [here](../papers/zayaev-filippov-1984-friedlander-keller-gdz.pdf).

Theorem 2, p.51, is a genuine **complex, two-path, exponentially weighted remainder theorem** for the boundary-source Green kernel. Equation (3.7), p.58, identifies that kernel with a normal derivative of the ordinary Dirichlet Green function. Thus the source is stronger than a norm upper bound and is relevant to actual point-source currents. It does not discard the opposite creeping path.

It is **not a ready-made theorem for max's real-phase cap eigenvalue**. Its relevant far-from-wall statement is an additive error measured against an exponential weight, not an error relative to the possibly cancelling sum, nor separately relative to an exponentially weaker path. DGS07 explicitly extends its consequence to a plane-wave **upper** bound. The inspected sources do not give a standalone, quantitatively normalized plane-wave theorem with the phase, remainder, source-distance, and shape-family uniformity needed to import the desired determinant lower bound. This is a remaining interface to justify, not a claim that such an extension is false.

The retrieval obstacle is therefore removed. The mathematical handoff is: **start from the full Theorem 2 and its proof; establish the coefficient-one plane-wave limit with the required error normalization; then prove quantitative phase separation for the complete two-path current on the relevant caps.** Neither scalar nonvanishing nor the existence of two geometrical paths proves that separation.

No all-weight pressure result follows from this audit. Even a bound of the proposed form \(m_L\ge cK^{-N}e^{-AK^{1/3}}\) would only locate max's sufficient tail cutoff; the growing-interval pressure sign remains a separate bridge.

## Exact source and scope

Here \(K\) denotes the paper's frequency \(\kappa\), and \(c(s)=1/\rho(s)>0\) denotes its curvature, printed as an æ-like symbol. This notation keeps curvature separate from frequency. The setting is the exterior of a fixed smooth convex planar closed curve with the nonvanishing curvature used in the ray construction. The equation is scalar Helmholtz with the Dirichlet condition and outgoing radiation. These hypotheses concern the convex subclass used by W; they do not narrow the fixed project problem.

The paper first defines \(\Phi(M,\xi)\), \(\xi\in\Gamma\), by

\[
(\Delta+K^2)\Phi=0,\qquad \Phi|_\Gamma=\delta_\xi,
\]

with the outgoing condition, equation (1.1), p.49. This is the boundary-source/Poisson kernel, **not** the usual interior-point Green function \(G\). Later \(G\) solves \((\Delta+K^2)G=\delta_{M_0}\), \(G|_\Gamma=0\), equation (1.14). Equation (3.7) identifies

\[
\partial_{n_\xi}G(\xi,M)=\Phi(M,\xi)
\]

in the paper's conventions. A worker using this identity must retain the project's own normal and fundamental-solution normalization. The paper does control this particular derivative; it would be inaccurate to describe it as only an estimate of \(G\)'s norm.

Its Figure 1 defines ray coordinates as follows: \(A\) is a tangency point from \(M\) to \(\Gamma\), \(\alpha=s_{A\xi}\) is the corresponding boundary arc from \(\xi\) to \(A\), and \(\tau=|AM|\) is the outgoing tangent distance. The coordinate \(n\) is normal distance from the wall. The two orientations give the two branches denoted \(+\) and \(-\). This is a boundary point and an exterior point in geometric shadow, not yet an incident plane wave.

### Theorem 2: the relevant finite-source statement

Theorem 2 on p.51 assumes, in the paper's ray-coordinate notation,

\[
\alpha_M>C K^{-1/3+\epsilon/2},\qquad
n_M>C K^{-2/3+\epsilon},\qquad 0<\epsilon<1/6,\qquad
c\in C^N[0,\ell].
\]

It states, equation (1.13),

\[
\Phi(M,\xi)=\Phi_3^+(M,\xi)+\Phi_3^-(M,\xi)
             +O(K^{-N_1}\lambda_0(M,\xi,K)),\qquad
N_1=N/3-\epsilon_0,
\]

where \(\epsilon_0\) is proportional to \(\epsilon\). The proportionality constant and a numerical lower threshold for \(N\) are not specified in the theorem. A positive error order requires choosing the indicated regularity and small parameters accordingly.

The introduction describes the new range as **any finite distance** of the exterior point from the wall. The theorem excludes the grazing/source-transition region where the ray arc is at most the stated \(K^{-1/3+\epsilon/2}\) scale. It is also outside the \(K^{-2/3+\epsilon}\) boundary layer. Theorem 1 covers the corresponding near-wall shadow layer. No extra exclusion of equal-path, symmetry, or interference directions is stated. Both branches are retained in (1.13). There is no single-path geographic restriction to substitute for the two-path problem.

The source uses one \(\alpha_M\) and one \(\lambda_0\) in the stated error. It does **not** state a separate remainder bound normalized by each of the two branch amplitudes. Identifying its chosen ray coordinate with a minimum of two attenuation actions, or strengthening it to a bound relative to the smaller branch, requires tracking the source's conventions; neither replacement is made here.

Equations (1.4)–(1.5), p.50, give the outgoing Friedlander–Keller branches:

\[
\Phi_3^\pm(P,\xi)
 =\tau^{-1/2}q^\pm(\alpha,\tau,K)e^{iK(\alpha+\tau)},
\]

\[
q^\pm
 =\mathrm{const}\,K^{1/2}
   \exp\!\left\{iz_1(K/2)^{1/3}\int_0^\alpha c(u)^{2/3}\,du
                       +O(K^{-1/3})\right\}
   \left[1+O(K^{-2/3}\tau^{-2})\right].
\]

The power \(K^{1/2}\) above is transcribed as printed in the Russian scan; it is not a conversion to max's normalized plane-wave source. The leading factor is written “const”, rather than supplied as a shape-uniform nonzero coefficient with a lower bound. The terms and coefficients of the formal waves refer to the Babich–Buldyrev and Babich–Kirpichnikova constructions cited by the authors. This audit has not read those books. The companion 1983 paper specifies \(z_1\) as the first zero of its outgoing Airy function \(w_1\); one must not substitute an ordinary negative-real zero of \(\mathrm{Ai}\) without checking the Airy convention. The formulas exhibit a complex attenuation/phase correction, not just the magnitude of a ray.

**Printed-weight discrepancy requiring attention.** Equation (1.11), p.51, prints

\[
\lambda_0(M,\xi,K)
 =\exp\!\left\{-\operatorname{Im}z_1(K/2)^{1/3}
                     \int_0^{\alpha_M}c(u)^{-2/3}\,du\right\}.
\]

The minus sign in the curvature power is visible in the scan and was rechecked at higher resolution. In contrast, (1.5), (1.6), (1.15), and the attenuation calculation (2.17)–(2.19) in the proof use \(c^{2/3}\). The 1983 companion's (1.15) and (5.11) also use \(c^{2/3}\). Both papers define \(c=1/\rho\). This is an internal mismatch, strongly suggesting a typographical error in (1.11); **it is not silently corrected here**. The theorem may be cited with its named weight and this qualification, but an explicit curvature-dependent attenuation constant should be reconciled in the worker's source use. No correction notice was located in the bounded searches; that is not a claim that none exists.

### Relative estimates elsewhere in the same source chain

It would also be inaccurate to claim that the authors never state a multiplicative estimate:

* **1983 main theorem, p.51, (1.12)–(1.13):** for the boundary-source kernel in the near-wall shadow, \(n_M=O(K^{-2/3+\epsilon})\), \(|M\xi|>C K^{-1/3+\epsilon/2}\), \(0<\epsilon<1/6\), it prints
  \(\Phi=\widetilde\Phi[1+O(K^{-N_1})]\). The composite \(\widetilde\Phi\) retains the two creeping waves. Its proof uses exponential weighted norms and residual estimates.
* **1984 Theorem 3, p.52, (1.16)–(1.18):** both \(M\) and \(M_0\) are in the near-wall layer, \(n_M,n_{M_0}=O(K^{-2/3+\epsilon})\), and in mutual shadow, with
  \(\widetilde\sigma_M-\sqrt{\nu_M}-\sqrt{\nu_{M_0}}>C K^{\epsilon/2}\),
  where
  \(\widetilde\sigma=(K/2)^{1/3}\int_0^s c^{2/3}\,ds\) and
  \(\nu=K^{2/3}(2c(s))^{1/3}n\).
  It prints \(G=(G_2^++G_2^-)[1+O(K^{-N_1})]\).

These are different geometries from a remote plane-wave source. Theorem 3 is a statement about \(G\), with both points near the boundary; a differentiated error estimate at the wall is not stated with it. Neither multiplicative statement supplies a positive lower bound at a degenerate leading sum, a lower bound for a two-point phase determinant, or a quantified passage to a remote normalized source. They cannot be silently substituted for Theorem 2 in max's task.

## What the proof actually does

The proof is not obtained by ignoring an algebraically small remainder. It constructs an approximation from the osculating-circle solution, the two boundary creeping waves, and the two outgoing Friedlander–Keller waves, joined by cutoffs at the displayed transition scales. It writes the exact-minus-formal solution as a volume-defect integral plus a boundary integral operator, 1984 (2.1)–(2.3), p.53.

The defect is split by path and region. For the outgoing part, the contour in the ray distance is moved into the complex plane by a distance of order \(K^{-1/3}\log K\); the arclength/ray coordinate is kept real in that step. The oscillatory factor then yields the same exponential attenuation appearing in the creeping action. The proof separates a narrow neighborhood of the relevant ray from the farther region: the latter gives additional exponential or arbitrarily high algebraic suppression; the former incurs controlled polynomial losses. The bounds (2.11), (2.24)–(2.31), pp.54–57, feed the weighted boundary-operator argument from the 1983 paper. The negative branch is handled by the analogous construction, rather than removed.

The 1983 paper, read in full, supplies that operator mechanism. In (1.14)–(1.18), pp.51–52, it uses norms divided by an exponential weight, a small boundary defect operator, and a finite Neumann expansion. Equations (2.7)–(2.8), pp.52–53, identify the corrected approximation with the formal creeping expansion by formal uniqueness. Its bound \(c_1<\|\widetilde\Phi\|_1<c_2\) is a weighted **norm** statement; it is not a pointwise noncancellation or phase-Gram lower bound.

The finite-smoothness argument is also explicit, rather than a Gevrey assumption:

* The 1984 proof begins with analytic \(c(s)\), continued to a complex strip with bounded curvature, (1.19)–(1.20), p.53, and refers to the 1983 reduction for finitely smooth curves.
* In 1983 §5, pp.61–64, a \(C^m\) curvature gives a \(C^{m+2}\) parametrization. Fourier-polynomial curves approximate the original curve with positional error \(O(p^{-(m+2)})\). A small affine adjustment puts the approximating analytic curve inside the original one and tangent at the selected point.
* The analytic curvature remains bounded in the needed strip if \(p=O(K^{1/3})\). Taking \(p=K^a\), the source sets \(a=((N+2)/3-\epsilon_0)/(m+2)\); \(m\ge N\) makes this admissible. Its Green-identity comparison bounds the new boundary defect by \(O(K^{-N/3+\epsilon_0}\lambda_0)\), and its two exponential weights differ by \(1+o(1)\).

Thus the planar results are stated for sufficient **finite smoothness**, with the attainable algebraic error order tied to regularity; \(C^\infty\) permits choosing finite orders. Analyticity is a proof stage, not a final hypothesis. No Gevrey index is assumed or quantified. Neither paper states a uniform theorem over a moving family of curves with explicit curvature lower bounds, \(C^N\) norm bounds, strip widths, or remainder constants. Those dependencies must be established if a worker needs a family-uniform statement.

## Source / hypothesis / error / geometry / dimension table

| Readable primary statement | Hypotheses and geometry | Error actually stated | Dimension and legitimate use |
|---|---|---|---|
| Zayaev–Filippov 1984, Thm. 1, p.51, (1.9)–(1.11) | Fixed convex wall, positive curvature in the construction, \(c\in C^N\); boundary source, near-wall shadow; \(\alpha_M>C K^{-1/3+\epsilon/2}\), \(n_M=O(K^{-2/3+\epsilon})\) | Complex sum \(\Phi_2^++\Phi_2^-\) plus \(O(K^{-N_1}\lambda_0)\); printed weight mismatch noted above | 2D; boundary-source response, not normalized plane-wave determinant |
| Zayaev–Filippov 1984, Thm. 2, p.51, (1.12)–(1.13) | Same wall and regularity; shadow outside the boundary layer; \(n_M>C K^{-2/3+\epsilon}\); arbitrary finite source/observation distance | Complex sum \(\Phi_3^++\Phi_3^-\) plus \(O(K^{-N_1}\lambda_0)\); no separate weak-path-relative estimate | 2D; actual finite-point-source normal derivative via (3.7); strongest relevant new source |
| Zayaev–Filippov 1984, Thm. 3, p.52, (1.16)–(1.18) | Both points in the \(K^{-2/3+\epsilon}\) layer and mutual shadow, with the scaled margin displayed above | Printed multiplicative \(G=(G_2^++G_2^-)(1+O(K^{-N_1}))\) | 2D; ordinary Green function in a different geometry; no differentiated-error theorem stated |
| Zayaev–Filippov 1983, main theorem, p.51, (1.12)–(1.13), with §5 | Boundary source; near-wall shadow; \(c\in C^N\); finite-smoothness reduction in pp.61–64 | Printed multiplicative \(\Phi=\widetilde\Phi(1+O(K^{-N_1}))\); weighted-defect proof | 2D; explains mechanism and regularity of the 1984 input; no phase determinant |
| DGS07, Cor. 5.3, pp.496–498 | Fixed \(C^\infty\) convex planar wall, nonzero curvature; actual plane-wave current | All-order algebraic symbol expansion, with derivative remainder; global extension into shadow arbitrary at this precision | 2D; glancing/illuminated and algebraic control; cannot determine the exponentially small physical coefficient |
| DGS07, Thm. 6.5 / Rem. 6.6, pp.503–504 | Same planar setting; shadow outside the specified \(K^{-1/3+\delta}\) transitions; sufficient smoothness for the cited shadow theorem | Exponential \(L^2\) and pointwise **upper** estimates; explicit source-position-uniformity assertion for taking a plane-wave limit | 2D; usable shadow upper input, not a lower bound. The remark's higher-dimensional extension requires analytic surfaces and deep shadow; it is not imported here |
| Ecevit–Reitich 2009, Thm. 2.1 / Cor. 2.1 / Rem. 2.1, pp.280–282 | Smooth strictly convex planar obstacle; fixed incoming direction; glancing expansion and its extension | Symbol/algebraic remainder, relying on DGS for global extension | 2D; no exponentially relative two-phase upgrade in the inspected passages |

## DGS07 and the exact plane-wave limitation

DGS07 defines the actual total-field normal derivative by
\(v(\gamma(s),K)=K V(s,K)e^{iK d\cdot\gamma(s)}\).
Theorem 5.1 and Corollary 5.3 expand \(V\) in Airy terms. For truncation indices \(J,M\), the global error obeys a bound of the form

\[
|\partial_s^n R_{J,M}(s,K)|
 \le C_{J,M,n}(1+K)^{\mu+n/3},
\qquad \mu=-\min\{2(J+1)/3,M+1\}.
\]

The proof on pp.496–498 explains why the deep-shadow coefficients of the ordinary inverse-frequency expansion vanish and why arbitrary smooth continuation of the Airy coefficients is sufficient there. Thus the complex exponential asymptotic of the special function in (5.5) is not, by itself, an exponentially relative approximation of the **actual** deep-shadow current.

For
\(\Lambda_4=[t_2-2\pi+c_2K^{-1/3+\delta},\,t_1-c_2K^{-1/3+\delta}]\),
with the paper's periodic parametrization and \(0<\delta\le1/3\), Theorem 6.5 states

\[
\|v\|_{L^2(\Lambda_4)}\le c'_0e^{-c_0K^\delta}.
\]

Remark 6.6 gives the sufficient pointwise estimate (6.11)

\[
|v(s,K)|\le C_1(1+K)^{2/3}
 \exp[-C_2K^{1/3}\rho(s)],\qquad
\rho(s)=\min\{t_1-s,\ s-t_2+2\pi\}.
\]

The constants in this bound are independent of \(s,K\) for the fixed setting. The remark explicitly says that the source-location uniformity of Zayaev–Filippov (1.13), (1.11) permits passage from a remote point source to a plane wave by the procedure in Corollary 5.3. **This affirmative statement is retained.** It would be wrong to report that even the plane-wave exponential upper estimate lacks support.

What is not furnished there is the stronger, normalized complex two-path estimate needed for the present lower-bound task. In particular, the displayed error in 1984 (1.13) has no explicit outgoing-distance factor matching the \(\tau^{-1/2}\) in (1.4). Reading an error bound that is uniform for an unnormalized point source is not the same as having a bound after the source is multiplied by its diverging plane-wave normalization. DGS provides that passage for its upper-bound purpose; a worker importing the full complex approximation must track the normalization, oscillatory phase, remainder and relevant spatial seminorms through the limit. This audit does not supply that derivation.

No inspected theorem gives a differentiated remainder in boundary arclength, frequency, incident angle or shape at the exponential scale in that normalized plane-wave limit. DGS's differentiated bounds are algebraic. The special derivative \(\partial_{n_\xi}G=\Phi\) is the explicit exception already recorded; no additional differentiation of an \(O\)-term is authorized by it.

## Interference, symmetry, and the worker interface

The two geometric paths and the two real components \((\Re w,\Im w)\) answer different questions. A complex two-path expansion is meaningful source information, but merely having both paths in a formula does not make the cap Gram uniformly nondegenerate.

For Theorem 2, the additive error remains an additive statement when the two leading waves interfere. It does not give a relative error after division by a nearly cancelling sum. Nor does the paper give a uniform lower bound for the weaker individual path when one action is much more attenuated. The printed multiplicative theorems for the near-wall geometries should be quoted honestly, but they do not assert a positive lower bound for a degenerate leading expression.

No inspected passage singles out a symmetry direction as a source of a quantitative lower bound, excludes all such directions to obtain a lower theorem, or controls phase degeneracy. There is no estimate for

\[
\left|\operatorname{Im}\big(w(y)\overline{w(z)}\big)\right|
\]

its squared double integral, or the smallest real-phase Gram eigenvalue. Pointwise phase is itself ill-conditioned near a zero of the complex current; the published complex-additive estimate should not be paraphrased as a uniform phase-angle estimate there.

**Precisely justified handoff:** max can now read and cite a real, full primary theorem for both finite-source creeping paths with an exponentially weighted complex error, together with its normal-derivative identification and finite-smoothness proof. This replaces metadata-only access. It supports a narrowly defined worker source-transfer task, not acceptance of the desired cap bound.

The remaining interfaces are:

1. Reconcile the attenuation-weight printing discrepancy and the exact Green/normal/Airy conventions; track the branch coefficients rather than replacing them by unspecified nonzero amplitudes.
2. Establish the required coefficient-one plane-wave limit of the complete two-path formula with an appropriately normalized remainder and the spatial control actually used.
3. Obtain quantitative phase separation on the caps, uniformly over their centers, treating comparable-path interference, symmetry and phase-degenerate points without discarding one physical path. Any uniformity over shape parameters is an additional quantified obligation.
4. Keep the growing-weight pressure sign separate from this source estimate.

These are source/proof interfaces for the existing worker, not new proved statements or a request for another fixed-\(S\) construction. The prior cross-weight audit is unchanged and is not promoted to a universal failure of W.

## Full reading and retrieval ledger

All searches used public mathematical titles/claims. No private draft was uploaded, no access controls were bypassed, and no paid account or unofficial full-text mirror was used.

### Project context actually read

* Fixed PROBLEM.md and current expert_guidance/GUIDANCE.md; current OPERATOR instructions relevant to reporting.
* **Full** worker_report/max/20261021T123529Z.md.
* **Full** workers/max/drafts/W6_all_weight_bridge_audit.md, and the source-related portion of W6_joint_weight_phase.md.
* Pinned global-memory search surfaced the corresponding worker/main summaries; no project argument was supplied. The native arXiv theorem query returned four unrelated results, not an applicable theorem. This is not evidence of nonexistence.
* The current task's C093–C095 and native-fact summaries are treated as handoff context. No claim here is a re-verification of those results, and no worker-local memory was read.

### Primary documents read

| Document | Exact reading completed | Saved evidence and provenance |
|---|---|---|
| Zayaev–Filippov 1984 Russian original, LOMI 140, 49–60 | **All 12 pages**, including all three theorem statements, the full proofs, references and English abstract. Printed pp.50–51 rechecked at higher resolution | [Article PDF](../papers/zayaev-filippov-1984-friedlander-keller-gdz.pdf); original [GDZ record](https://gdz.sub.uni-goettingen.de/id/PPN502543140); official [article download route](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502543140/LOG_0013.pdf). The locally saved article was extracted without altering page content from the official full-volume PDF |
| Zayaev–Filippov 1983, *О строгом оправдании асимптотических решений типа «волн соскальзывания»*, LOMI 128, 48–64 | **All 17 printed pages**, including the weighted operator proof and §5's finite-smoothness reduction. Download also contains one GDZ cover page | [Article PDF](../papers/zayaev-filippov-1983-creeping-gdz.pdf); official [article download](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502541903/LOG_0012.pdf); [GDZ record](https://gdz.sub.uni-goettingen.de/id/PPN502541903). This is the proof dependency cited as [2] in 1984, not an unrelated substitute |
| Domínguez–Graham–Smyshlyaev, *A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering*, Numer. Math. 106 (2007), 471–510 | Source definitions/introduction pp.471–474; §5 pp.493–498 including Thm.5.1, Rem.5.2 and full Cor.5.3 proof; zone definitions p.500; Thm.6.5 and Rem.6.6 pp.503–504; references pp.509–510. Other sections not claimed read | [PDF](../papers/dominguez-graham-smyshlyaev-2007.pdf), [text](../papers/dominguez-graham-smyshlyaev-2007.txt), copied from max's existing downloads. [DOI](https://doi.org/10.1007/s00211-007-0071-4); an institutional [Newton Institute preprint record](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) was also located |
| Ecevit–Reitich, *Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case*, Numer. Math. 114 (2009), 271–354 | Thm.2.1, Cor.2.1, Rem.2.1, pp.280–282. No claim of full-paper reading | [PDF](../papers/ecevit-reitich-2009.pdf), [text](../papers/ecevit-reitich-2009.txt), copied from max's existing downloads; [DOI](https://doi.org/10.1007/s00211-009-0249-z) |
| Springer English 1986 translation | Public metadata/abstract/preview only; **English full text unavailable in this retrieval** | [Publisher page](https://link.springer.com/article/10.1007/BF01084150). The English translation has not been used to resolve the Russian printing discrepancy |

The Russian scans have no useful text layer. Their full reading was visual, using rendered page images in the corresponding zayaev-filippov-1984-pages and zayaev-filippov-1983-pages directories. This report is a reader's source audit, not a publisher translation or OCR edition.

For the 1984 volume, the GDZ manifest maps the article to LOG_0013 and canvas labels 49–60. The full PDF has a cover, so its PDF pages **52–63** are the article; the extracted article contains those 12 pages. The remainder of the 203-page volume was not read. Saved provenance includes znsl140-gdz-record.html, znsl140-gdz-mets.xml, znsl140-gdz-manifest.json and znsl140-1984-gdz-volume.pdf. For 1983, LOG_0012 in znsl128-gdz-mets.xml identifies the article; PDF pages 2–18 are printed pp.48–64. Both GDZ catalogue records and the available METS records are saved in literature/papers.

Checksums of the 1984 files:

* Article SHA-256: bdbd1f9fbc2f8a87bafdff4ec546a76ee5c4f4be217eab2d22856579fd54b1ed.
* Downloaded volume SHA-256: 99fef180cd3d45804b3fd70425972a6fc14b0a1290893fa61105af20eb56d584.

### Retrieval attempts, including failures

| Endpoint or search | Outcome |
|---|---|
| MathNet znsl4071 metadata, including the journal archive record | Search-index metadata/abstract located the original and advertised a PDF; full document not obtained there |
| https://www.mathnet.ru/eng/znsl4071, /rus/znsl4071, /znsl4071, and the archive query with jrnid=znsl, paperid=4071, wshow=paper, option_lang=rus/eng | Browser cache/retrieval failures; direct HTTPS attempts produced SSL_ERROR_SYSCALL (curl error 35) |
| https://www.math-net.ru/eng/znsl4071; https://mathnet.ru/eng/znsl4071; https://m.math-net.ru/eng/znsl4071; https://m.mathnet.ru/eng/znsl4071; https://mi.mathnet.ru/znsl4071; mobile archive variant | Browser failures; tested direct HTTPS variants also failed TLS. No full text |
| http://www.mathnet.ru/eng/znsl4071 | Browser upgraded to the failing HTTPS route; direct HTTP returned 502 |
| MathNet public getFT.phtml with jrnid=znsl, paperid=4071, what=fullt, option_lang=eng/rus, on mathnet.ru / math-net.ru | Browser failure; direct public PDF request still failed TLS, including a retry without certificate validation. No authentication or access-control step was involved |
| https://www.mathnet.ru/eng/znsl/v140/p49 | Browser Unicode-decoding failure; no readable text |
| DOI route and https://link.springer.com/article/10.1007/BF01084150 | DOI browser route failed initially; direct Springer page yielded a readable subscription preview. No English full-text download |
| https://www.pdmi.ras.ru/znsl/1984/v140.html | Certificate-issuer error, then 404 on a public retry without certificate validation |
| https://www.pdmi.ras.ru/znsl/ | Public index obtained and saved; its listed archive starts in 1997, so it did not supply the 1984 original |
| Official ZVDD series catalogue https://www.zvdd.de/dms/load/toc/?PPN=PPN496971018 | Successful; its volume links identified PPN502543140 (140) and PPN502541903 (128). This led to GDZ |
| Guessed GDZ identifier PPN496971018_0140 | 404; replaced by the actual catalogue identifier |
| https://gdz.sub.uni-goettingen.de/id/PPN502543140 and /mets/PPN502543140.xml | Successful through direct public HTTP retrieval; saved record and METS |
| https://manifests.sub.uni-goettingen.de/iiif/presentation/PPN502543140/manifest?version=29486bf2 | Successful; saved manifest identified the article's exact pages |
| https://gdz.sub.uni-goettingen.de/download/pdf/PPN502543140/PPN502543140.pdf | Successful official full-volume download, 203 pages, 12,539,592 bytes; article extracted as above. Browser-tool failures on GDZ endpoints did not prevent direct retrieval |
| GDZ PPN502541903 record and METS | Successful; saved. METS identified 1983 article LOG_0012 |
| PPN502541903 IIIF manifest, with and without version=29486bf2 | Each direct request timed out after 25 seconds. The METS/article route succeeded, so this did not prevent reading |
| https://gdz.sub.uni-goettingen.de/download/pdf/PPN502541903/LOG_0012.pdf | Successful official article download, 18 pages including cover, 1,108,783 bytes |
| Varied English/Russian title, author-transliteration, Friedlander–Keller, creeping-wave, rigorous-remainder and correction searches | Led to the sources above. Popov's higher-dimensional analytic-shadow result, a 1987 Zayaev Green-function paper, and later tangent-ray/boundary-layer papers were screened at metadata/abstract level only; no unseen theorem from them is imported |
| Native arXiv theorem search for an exponentially relative shadow expansion of the Dirichlet normal derivative | Returned unrelated papers (2007.11220, 1610.04015, 2111.12288, 1209.5363). Service responded; no applicable hit, not a mathematical absence result |

Some failed HTTP attempts left small or empty header files with the zayaev-filippov-1984-* prefix. They record retrieval attempts, not readable papers. The public full-text retrieval succeeded through an institutional digitization, so there was no need to seek a paywall workaround or claim an unavailable primary theorem had been read.
