# External-source supplement for fact 4438cebb4584682f

Status: COMPLETE SOURCE AUDIT / ADVICE ONLY. This is a dependency-packet supplement, not a mathematical verifier report, author assignment, fresh final review, or native acceptance.

Native Pharos actor: **sub44**, home **subagents/sub44**, native log **subagents/sub44/logs/20261014T124704.log**. Same Stage11/project/main/Goal. Audit began 2026-10-14T04:47:10Z. Target 04:55:00Z; immutable ALLSTOP 2026-10-14T05:01:03.796838Z. The final completion timestamp is recorded at the end and in READ_LEDGER.json.

The actual complete accepted-file object was read: fact_graph/facts/4438cebb4584682f.md, lines 1–143, including front matter, full statement, carrying proof Steps 1–7, and intuition. SHA-256 before and after source investigation: **5112f50441710689e273a0a6f181f6ec352d191cffd4af5f6737cf175b0aaafd**. Its external_refs field is empty. “Already accepted” is the task's status premise; this helper did not fetch or issue a new native verdict.

**Finding:** primary author sources were located and read for all three requested dependencies. The finite-tuple projection-valued formulation, polynomial-support conclusion, and matrix-density positivity are explicit corollaries below, distinguished from verbatim numbered source theorems. No missing source hypothesis was identified at these specified invocation points after the separability and regularity checks below. This statement reports source applicability, not a correctness verdict on the whole accepted theorem.

No historical-first-discovery attribution is claimed. These are original author-hosted textbooks/lecture notes containing the results, not claims that these authors first discovered the theorems. No acquired PDF is called wholly read, and no source read is called verifier-accepted.

## 1. Sources and exact read scope

All PDF page numbers in this report are **1-based**, distinct from printed pages. Browser line ranges identify the actual extracted passages read; they are a read ledger, not substitutes for the stable source URLs and page/theorem locations.

| ID | Author, source and link | Actual mathematical passages read |
|---|---|---|
| K-A | Anthony W. Knapp, *Advanced Real Analysis*, **Digital Second Edition, 2016, published by the author** ([author PDF](https://www.math.stonybrook.edu/~aknapp/download/a2-realanal-inside.pdf#page=194)) | Printed pp. 165–166 / PDF pp. 193–194: introductory multiplication-operator paragraph and **Theorem 4.54, complete statement and its proof**, browser lines 9274–9314. Title/edition/copyright PDF pp. 1–4, lines 0–49. Upstream Theorem 4.53's full proof was **not** audited. |
| T | Gerald Teschl, *Mathematical Methods in Quantum Mechanics: With Applications to Schrödinger Operators*, **2nd ed., AMS Graduate Studies in Mathematics 157 (2014)**, author-hosted edition with AMS posting permission ([author PDF](https://radon.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe2.pdf)) | **§1.7, Theorems 1.16–1.17**, statements and proofs, printed pp. 59–60 / PDF pp. 71–72, browser lines 3331–3395. **§4.2, Lemma 4.5 and Corollary 4.7**, statements and proofs, plus surrounding commuting-operator discussion/equation (4.28), printed pp. 135–138 / PDF pp. 147–150, read in local extraction. **Appendix A.4, Lemma A.14 and Corollary A.15**, statements and proofs, printed pp. 309–310 / PDF pp. 321–322, browser lines 20712–20788 and local text lines 14302–14366. Title/copyright PDF pp. 1–2, lines 0–49. |
| H | John K. Hunter, *Measure Theory*, UC Davis author notes, **2011** ([complete notes, title/copyright](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), [Chapter 6](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch6.pdf)) | **Theorem 6.21** and total variation, printed pp. 73–74 / chapter-PDF pp. 11–12, lines 908–926; **Definition 6.22**, p. 74 / PDF p. 12, lines 932–938; **Theorem 6.27**, complete statement/proof, printed pp. 75–77 / PDF pp. 13–15, lines 998–1123; **§6.9, Definition 6.29 and Theorem 6.30**, complete statement and reduction to signed measures, printed pp. 77–78 / PDF pp. 15–16, lines 1137–1168. Complete-notes title and 2011 copyright, PDF pp. 1–2, lines 0–11. |
| K-B | Anthony W. Knapp, *Basic Real Analysis*, **Digital Second Edition, 2016, published by the author** ([author PDF](https://www.math.stonybrook.edu/~aknapp/download/b2-realanal-inside.pdf#page=590)) | **§XI.2/Theorem 11.1**, setting, regularity definition and statement, printed pp. 539–540 / PDF pp. 567–568, lines 30241–30262. **§XI.4**, compact-space reduction and Proposition 11.24 statement/reduction, printed p. 559 / PDF p. 587, lines 31250–31288. **Theorem 11.26**, statement, uniqueness argument and norm proof, printed pp. 562–563 / PDF pp. 590–591, lines 31383–31447; **complex-measure extension paragraph**, printed p. 563 / PDF p. 591, lines 31448–31459. Title/edition/copyright PDF pp. 1–4, lines 0–49. The entire existence proof of Theorem 11.1 was **not** read. |

The earlier project note literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md was read narrowly for access/source leads. Its earlier reads and archives were not treated as this helper's evidence. The launch record stages/20261013T170103Z/control/SOURCE_AUDIT_SHORT_HELPER_LAUNCH.json identifies this native home and log.

Other opened material was exploratory and is **not carrying evidence**: Hunter Chapter 7 (an Lp-duality passage), Jordan Bell's author note §7/Theorem 12 (which cites Rudin), Sunder's homepage (bibliographic lead only), and a Toronto course spectral-theory webpage. In particular, Bell's Rudin citation is not credited as a read of Rudin.

## 2. Joint spectral theorem and polynomial support

### Source theorem and exact form needed

**K-A, Theorem 4.54:** on a complex **separable** Hilbert space, a family of bounded normal operators commuting with one another and with one another's adjoints is simultaneously unitarily equivalent to multiplication by L-infinity functions on one finite measure space.

For finitely many commuting bounded selfadjoint operators \(T_1,\ldots,T_m\), the form used in fact line 35 is: there is a normalized, strongly countably additive projection-valued Borel measure \(E\) on \(\mathbb R^m\), supported in a compact box, such that
\[
T_j=\int x_j\,dE(x),\qquad p(T)=\int p(x)\,dE(x)
\]
for every complex polynomial \(p\). It is uniquely determined by these operators. The support can be used as their joint spectrum. Every polynomial identity \(p(T)=0\) implies
\[
\operatorname{supp}E\subseteq\{x:p(x)=0\}.
\]
**The PVM and support sentences are the corollaries derived next, not wording attributed to Theorem 4.54.**

### Explicit passage from K-A to this formulation

Apply K-A to obtain \(UT_jU^{-1}=M_{a_j}\). Selfadjointness makes each \(a_j\) real almost everywhere. Choose measurable versions, altering the common null set if necessary; let \(a=(a_1,\ldots,a_m)\). Define
\[
E(B)=U^{-1}M_{\mathbf 1_{a^{-1}(B)}}U
\quad(B\in\mathcal B(\mathbb R^m)).
\]
Indicators multiply by intersection, so these are orthogonal projections with \(E(\mathbb R^m)=I\). For disjoint Borel sets, the partial indicator sums converge pointwise and in their action on every \(L^2\) vector, by dominated convergence. Thus countable additivity is strong. Simple-function integration and bounded approximation give
\(\int h\,dE=U^{-1}M_{h\circ a}U\), hence the polynomial formulas. Essential boundedness of the \(a_j\) gives compact-box support.

For uniqueness, the marginal projections are the individual spectral projections. Multiplicativity gives \(E(B_1\times\cdots\times B_m)=\prod_j E_j(B_j)\). Agreement on rectangles extends to all Borel sets by scalar-measure uniqueness on a generating pi-system, applied to matrix coefficients. Only existence and the calculus, rather than this uniqueness clause, carry the fact's construction.

For polynomial support, if \(p(T)=0\), then for each \(v\),
\[
0=\|p(T)v\|^2=\int |p|^2\,d\langle v,E(\cdot)v\rangle.
\]
On \(B_n=\{|p|\ge 1/n\}\), the scalar measure is zero for every \(v\), hence \(E(B_n)=0\). Their union is \(\{p\ne0\}\), so its projection is zero. Continuity of \(p\) makes this a support assertion, not merely a formal equality almost everywhere.

K-A is stated for separable spaces. The general finite-family version follows by decomposing an arbitrary Hilbert space into orthogonal cyclic reducing subspaces: the closure of \(\{p(T)v\}\) is separable (countably many monomials), invariant under each \(T_j\), and reducing by selfadjointness. A maximal orthogonal family exhausts the space; apply the preceding construction on each summand and take the orthogonal sum of the PVMs. Strong countable additivity is tested on vectors, which have at most countably many nonzero summand components. This generalization is not required for this fact because its actual space is separable.

### Checks at fact Steps 1–2

- **Complex Hilbert space:** line 39 uses the Hermitian positive semidefinite form on \(I_d\), takes its null quotient and completion.
- **Separable:** \(I_d\) is spanned by the countable collection of restricted monomials \(x^\alpha-d^\alpha\). Finite linear combinations with rational real and imaginary coefficients are dense in its Hilbert completion: approximate coefficients within each finite span. This does not assume uniform-norm continuity of \(L\).
- **Boundedness and domain:** lines 40–43 give contractions on the quotient. Their extensions act on all of \(H\), so the unbounded-operator distinction between formal and strong commutation does not arise.
- **Selfadjointness:** the displayed symmetry at line 44 extends by continuity to all of \(H\); a bounded everywhere-defined symmetric operator equals its adjoint.
- **Commutation/relation:** coordinate multiplication commutes and \(\sum_j\omega_j^2=1\) on the dense quotient. Boundedness extends both identities to \(H\). Put \(p(x)=\sum_jx_j^2-1\) in the support corollary: \(E\) is supported on \(S^2\).
- **Step 2 calculus:** bounded coordinate functions commute with every \(E(B)\). Therefore pairing line 56 with \(E(B)\xi_j\) gives the measure identity at line 58. No differentiation of spectral measures is involved.

Teschl Lemma 4.5/Corollary 4.7 supplies an independently read commuting-functional-calculus statement: bounded operator commutation with a selfadjoint operator entails commutation with its bounded Borel functions. It was not mistaken for a directly stated joint-PVM theorem.

## 3. Finite signed/complex Radon–Nikodym and matrix positivity

### Precise theorem used

For a measurable space \((X,\Sigma)\), a finite positive measure \(\eta\), and a finite signed or complex measure \(\tau\) of finite total variation with \(\tau\ll\eta\), there is \(f\in L^1(\eta)\), unique up to \(\eta\)-almost-everywhere equality, such that
\[
\tau(B)=\int_B f\,d\eta\quad(B\in\Sigma).
\]
For real \(\tau\), choose \(f\) real; for positive \(\tau\), \(f\ge0\) almost everywhere. Hunter **6.27** supplies the signed result and **6.30** the complex result. These theorems allow a sigma-finite positive reference measure; the fact uses the easier finite case. In the absolutely continuous case their singular part vanishes. No topological regularity or completeness assumption on the measurable space is needed for this use.

### Checks and explicit matrix-density corollary

The fact's \(\Sigma\) is \(\mathcal B(S^2)\). Each \(\tau_{ij}(B)=\langle\xi_i,E(B)\xi_j\rangle\) is countably additive. Finite **total variation**, not merely bounded single-set values, follows as follows. For any disjoint finite partition \(\{B_k\}\),
\[
\sum_k|\tau_{ij}(B_k)|
 \le\sum_k\|E(B_k)\xi_i\|\,\|E(B_k)\xi_j\|
 \le\|\xi_i\|\,\|\xi_j\|.
\]
Here the last inequality uses scalar Cauchy–Schwarz and orthogonality of spectral projections. Also
\(\eta(S^2)=\sum_j\|\xi_j\|^2<\infty\).
If \(\eta(B)=0\), positivity of its summands gives \(E(B)\xi_j=0\) for every \(j\). The same holds for every Borel subset of \(B\), giving \(\tau_{ij}\ll\eta\). Hunter's theorem therefore applies entry by entry.

The following is an **explicit corollary**, not a separately located matrix Radon–Nikodym theorem:

1. Write \(\tau_{ij}=M_{ij}\eta\). Step 1 has already made \(\tau_{ij}\) real and symmetric by polynomial density/measure uniqueness. RN uniqueness then makes \(M\) real symmetric outside a common null set. All its entries are finite there.
2. \(\sum_i\tau_{ii}=\eta\) gives \(\operatorname{tr}M=1\) almost everywhere, again by RN uniqueness.
3. For every fixed \(z\in(\mathbb Q+i\mathbb Q)^3\), the measure \(z^*\tau z\) is positive and has density \(z^*Mz\), so that density is nonnegative almost everywhere. Remove the **countable** union of the exceptional sets for these \(z\). Continuity of the quadratic form in \(z\) now gives \(z^*M(\omega)z\ge0\) for **every** \(z\in\mathbb C^3\) at each remaining \(\omega\). This resolves the uncountably-many-vectors issue compressed into fact line 59.
4. Multiplication of measures by bounded \(u_\ell\) multiplies their RN densities by \(u_\ell\). Thus the finitely many identities \(u_\ell\tau_{ij}=u_i\tau_{\ell j}\) hold for the densities outside one further common null set.

If \(\eta=0\), all these almost-everywhere assertions are vacuous and all matrix measures vanish; no division by zero is needed. Off \(d\), \(g=|\omega-d|^2>0\), so the fact's measure \(g^{-1}\eta\) is defined by integration of a nonnegative Borel function. It is sigma-finite on the punctured sphere, using the sets \(\{g\ge1/n\}\). Its total mass need not be finite. This is compatible with using RN only on the original finite \(\tau_{ij}\) and \(\eta\).

## 4. Complex sphere-polynomial density and finite-measure uniqueness

### Source statements

**Teschl 1.17:** if \(K\) is compact metric and a family in \(C(K,\mathbb C)\) contains \(1\) and separates points, its generated conjugation-closed algebra is uniformly dense.

**Knapp K-B 11.26 and the complex extension on p. 563:** on compact Hausdorff \(K\), integration identifies finite regular signed measures with the real continuous dual; the identification is injective. The corresponding complex-measure map is also injective and onto. Consequently, two finite regular signed/complex Borel measures agreeing on all continuous functions are equal.

**Teschl A.14–A.15:** a Borel measure on a metric space, finite on bounded balls, has outer/closed-inner approximation; on a proper metric space the inner approximation is by compact sets. In particular, every finite positive Borel measure on a compact metric space is regular. Applied to total variations or positive/negative parts, this supplies the required regularity here.

### Hypothesis checks and precise use

\(S^2\) is compact metric, hence Hausdorff and proper. Restricted complex polynomials form an algebra containing constants. Distinct sphere points differ in a real coordinate, which is in the algebra, so it separates points. Conjugating a polynomial conjugates its coefficients while leaving the real coordinate functions fixed; hence the algebra is closed under conjugation. This last hypothesis is essential for the complex theorem.

For finite complex measures \(\mu,\lambda\), let \(\rho=\mu-\lambda\). If their polynomial integrals agree, and \(p_n\) converges uniformly to \(f\in C(S^2)\), then
\[
\left|\int f\,d\rho\right|
=\left|\int(f-p_n)\,d\rho\right|
\le\|f-p_n\|_\infty\,|\rho|(S^2)\longrightarrow0.
\]
Regular-measure uniqueness gives \(\rho=0\). The continuity being used is that of integration against these already constructed finite measures. It is **not** a continuity assumption on the original polynomial functional \(L\).

- **Step 1, line 51:** equality of polynomial moments identifies \(\tau_{ij}\) with \(\tau_{ji}\). Real-valued moments on real polynomials show that the imaginary part of \(\tau_{ij}\) annihilates real polynomials; real density and signed-measure uniqueness make it zero. The variation estimate in §3 supplies finiteness.
- **Step 4, lines 97–99:** each candidate \(Q_{ij}\delta_d+u_i u_j\nu\), with the off-point term extended by zero at \(d\), is a finite signed measure because \(|u_i u_j|\le g\) and \(\int g\,d\nu<\infty\). Polynomial agreement therefore identifies these measures entrywise. Their atoms at \(d\) recover \(Q_{ij}\); summing the off-point diagonal measures recovers \(g\nu\). Recover \(\nu(B)=\int_B g^{-1}\,d(g\nu)\) for Borel \(B\subset S^2\setminus\{d\}\), allowing infinity. No compact-space uniqueness theorem is applied directly to an infinite measure \(\nu\).
- **Step 6, line 132:** after that step's additional uniform bound has led to finite \(\nu\), the explicitly displayed \(\mu=\nu-\nu(S^2\setminus\{d\})\delta_d\) is a finite regular signed measure. Density gives uniqueness. Its existence is explicit in the proof; applying a representation theorem directly to \(L\) before proving boundedness would be unnecessary and is not what this proof does.

## 5. Acquisition, limits, and unresolved source gaps

Teschl's complete PDF was freshly downloaded and stored in this directory as teschl_schroe2.pdf, SHA-256 **ee2cfd1c9fdc41ef5a585ef8e9657dc632f92b557aeb9c052afe5164a02a2917**. The accompanying full text extraction is an acquired derivative, not a claim of whole-book reading. The pp. 135–138 extraction was actually read.

Fresh browser access succeeded for both Knapp books and Hunter's Chapter 6. Direct HTTPS downloads of Hunter Chapter 6 and Knapp Advanced Real Analysis failed with curl exit 35 / SSL_ERROR_SYSCALL, so neither has a local PDF archive or hash from this helper. Knapp Basic Real Analysis was read online only; no direct download was attempted. Teschl's separate Functional Analysis / Real Analysis draft URLs failed or were inaccessible in the browser; they are not relied on.

Remaining limits are explicit:

- The joint-PVM theorem in exactly the proof's wording was not found as a single numbered statement in the carrying source. K-A 4.54 plus the written corollary supplies it; separability is checked, and the optional general-space reduction is spelled out.
- Matrix-density positivity is a written scalar-RN corollary, not a claim that Hunter states a matrix theorem.
- No complete independent reproving of the foundational textbooks or their upstream dependencies was attempted. Read scope is exactly listed above.
- Online-only sources remain unarchived locally. Browser access/read success and archive failure are separate statuses.
- This audit leaves external_refs unchanged and does not retrospectively alter the accepted payload, dependency graph, or acceptance receipt.

**No physical transfer is established.** The audited fact remains a statement about abstract sphere-polynomial functionals. None of these sources identifies a physical Helmholtz shell functional with the required hypotheses, realizes the representation by a shell eigenfield, gives an obstacle pair, or proves general CB/SC uniqueness. Source support is not new mathematical acceptance or physical coverage.

No mathematical computation, helper/descendant, fact_submit, Goal operation, model/account change, Git operation, outward publication, or automatic follow-up was performed. Document extraction and hashing were solely source handling.

Completion: full report written at 04:53:43 UTC; ledger written at 04:55:03 UTC on 2026-10-14. The ledger missed the 04:55 target by three seconds; this timing correction and delivery remain before the immutable 05:01:03.796838 UTC absolute stop. Native actor sub44 stops after this delivery; no automatic follow-up.
