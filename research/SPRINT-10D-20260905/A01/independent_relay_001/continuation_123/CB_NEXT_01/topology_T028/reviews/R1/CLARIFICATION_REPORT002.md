# R1 clarification review 002

Object: T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002.  
Parent object: T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001.  
Reviewer: the SAME independent NONAUTHOR R1 context, no descendants.  
Scope: separate exact-byte review of packet002 and its single declared replacement, followed by a check of the complete unchanged carrying chain and claim boundary.

The replacement is mathematically accurate. It removes the earlier overbroad angular-derivative wording without introducing a hypothesis, carrying lemma, or larger conclusion. The precise restricted theorem remains established by the complete proof in packet002. This is a new determination on the new bytes, not an inherited acceptance.

## 1. Read and hash binding

All six files in results/c018_topology/T028/review_packet002/ were read in FULL without truncation. Actual byte hashes and lengths are:

| File | Bytes | SHA256 |
| --- | ---: | --- |
| STATEMENT.md | 1832 | 981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749 |
| PROOF.md | 12302 | 8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3 |
| DEPENDENCIES.md | 1631 | 32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a |
| CHANGE_NOTE.json | 936 | 66668dc1549cbbae49dc1d0fe6e0d7e1a964677943b188f2b40a1dc826fec2eb |
| FROZEN_BINDING.json | 1872 | b9e114d347f3291d24a1eb028516445ce0914a9e7d2ca4f4d48671d84fedc3f5 |
| CHECKSUMS.sha256 | 405 | ce332a246bed8831d0a9cf642decf02b3ceacd9b682615c1b4c2681760df746c |

The new proof matches the user-supplied digest and length. All four binding entries and all five checksum entries agree with actual files. All five packet001 files still match their original R1 binding.

The comparison used raw file bytes with strict UTF-8 decoding for the specified replacement, with no newline or encoding normalization. It checked literal byte equality of the statement and dependencies. The old sentence occurs exactly once; the new passage occurs exactly once. Replacing that one occurrence in the old proof reproduces every byte of the new proof. The replaced sentence starts at zero-based byte offset 3153. The proof grows from 12097 to 12302 bytes, a difference of 205 bytes. There are no other proof changes. More precisely, one original sentence was replaced by the two-sentence passage below.

Old:

> The same argument with a factor at most l+1 controls radial radiation derivatives and finite angular derivatives.

New:

> For the first radial radiation derivative, the same argument adds a factor at most l+1. Every fixed angular derivative order is controlled by the bounded-complex-angular majorant and Cauchy estimates already given above; its bound may depend on the derivative order, and no single l+1 bound is asserted for all orders.

The initial R1 report remains 25273 bytes, SHA256 ac7ca592679c7f5e5df27576e77d321f9acd45e2c8ab2ea8c3e566e57a4695a9. Every artifact listed in the original R1 checksum manifest still matches. The manifest itself is preserved: 541 bytes, SHA256 2caec6495ac05e790279dc574235caef99e9db133459c0c25be4e14bd3752c64. No original report, binding, log, script, output or checksum manifest was modified or rerun so as to overwrite its output.

The reproducible comparison code and its actual returned output are CLARIFICATION_COMPARE002.ps1 and CLARIFICATION_READ_HASH_DIFF002.json.

## 2. Independent test of the revised estimate

Put \(z=kr\), \(z_0=kr_0>0\), \(\beta_\ell=j_\ell(K)/h_\ell(K)\), \(K=kR\), \(D_\ell=(2\ell-1)!!\), \(d_\ell=(2\ell+1)!!\), and
\[
b_{\ell n}=i^n\frac{(\ell+n)!}{n!(\ell-n)!2^n}.
\]
These are the coefficients of the full outgoing polynomial already printed in both packets:
\[
h_\ell(kr)=(-i)^{\ell+1}\frac{e^{ikr}}{kr}
\sum_{n=0}^{\ell}b_{\ell n}(kr)^{-n}.
\]

For the first radiation operator \(\mathcal R=\partial_r-ik\), exact differentiation gives
\[
\mathcal R h_\ell(kr)
=-\frac{(-i)^{\ell+1}e^{ikr}}{kr^2}
\sum_{n=0}^{\ell}(n+1)b_{\ell n}(kr)^{-n}.
\]
After the explicit common radial factors are removed, the multiplier is \(n+1\le\ell+1\). Thus the revised radial clause is literally correct. At \(\ell=0\) it gives the correct factor 1. It asserts no bound on arbitrary repeated radiation derivatives or on a plain unphased derivative with its uncancelled \(ik\) term.

I also checked that the angular clause has enough printed evidence for the outgoing region, not merely for an unspecified bounded spatial compact set. The proof already supplies the following three bounds:

1. For large \(\ell\), \(|\beta_\ell|\le C_K K^{2\ell+1}/(d_\ell D_\ell)\), with all finite low degrees absorbed using \(h_\ell(K)\ne0\).
2. Uniformly for real \(r\ge r_0\), the complete absolute outgoing polynomial is at most \(e^{2z_0}D_\ell z_0^{-\ell}\).
3. On a bounded complex angular neighborhood, \(|P_\ell(d\cdot\omega)|\le C B^\ell\), from its finite polynomial coefficients.

In local holomorphic angular coordinates on a slightly larger neighborhood of the real sphere, the third bound has a fixed radius. A finite collection of such charts covers the sphere. Multiplying it by the independent radial majorant gives a uniform bound for each scattered degree \(T_\ell\):
\[
|T_\ell(r,\omega)|
\le\frac{C}{r}(2\ell+1)\frac{A^\ell}{d_\ell},
\qquad r\ge r_0,
\]
where \(A\) incorporates \(K^2/z_0\) and the fixed complex-angular factor. Applying Cauchy estimates on a smaller angular neighborhood yields, for each fixed derivative multiindex \(\gamma\),
\[
|D_\omega^\gamma T_\ell|
\le\frac{C_\gamma}{r}(2\ell+1)\frac{A^\ell}{d_\ell},\qquad
|D_\omega^\gamma\mathcal R T_\ell|
\le\frac{C_\gamma}{r^2}(2\ell+1)(\ell+1)\frac{A^\ell}{d_\ell}.
\]
The order-dependent Cauchy constants are allowed. These series converge because \(d_{\ell+1}/d_\ell=2\ell+3\). Finite low degrees are ordinary smooth terms; they require no positivity or nonresonance beyond the already proved nonzero Hankel denominators.

These are direct checks of the already printed majorants, rather than a new uniform spatial-continuation hypothesis. In particular, the unbounded range \(r\ge r_0\) is handled by the real radial polynomial estimate; the complex neighborhood is needed only in the angular variables. No unknown material field is assumed to extend through its solid.

The same factorial control applies to the farfield series and justifies finite angular differentiation and its analytic angular regularity. This does not require a single order-independent derivative constant. The prior countercheck
\[
\left.\frac{d^2}{d\theta^2}P_\ell(\cos\theta)\right|_{\theta=0}
=-\frac{\ell(\ell+1)}2
\]
still stands and is now fully compatible with the text: packet002 no longer bounds this by a single \(\ell+1\) factor.

**New hypothesis: NONE. New carrying content: NONE.** The replacement states accurately which existing estimate controls which derivative. No reviewer-authored repair or substitute lemma is being accepted.

## 3. Carrying chain checked against the full new proof

The exact theorem still fixes \(k,R>0\), a unit \(d\), a nonzero real \(a\perp d\), and the original unit plane \(p=e^{ikd\cdot x}\). It restricts the existence of a whole legal zero wall of
\[
W_{\epsilon,c}=cU_R(x+\epsilon a)+(1-c)U_R(x-\epsilon a)
\]
in one fixed annulus for sufficiently small nonzero signed \(\epsilon\), uniformly over every complex \(c\).

On rereading packet002, the following links remain complete:

- The regular and singular Frobenius recurrences have their correct signs, nonzero denominators and factorial/geometric bounds. The Wronskian is \(x^{-2}\); \(h_\ell(K)\ne0\) for every degree. No finite modes are removed. The continuation gives a genuine two-sided collar for the explicit sphere field.
- Both shifts preserve the unit plane exactly since \(a\cdot d=0\). Their farfield factors are \(e^{+ik\epsilon a\cdot\omega}\) and \(e^{-ik\epsilon a\cdot\omega}\); their possible source points are \(-\epsilon a\) and \(+\epsilon a\). The optional cutoff includes both product-rule source terms and both translated copies.
- An \(E\ni0\) with its entire boundary outside \(\overline B_{R-\delta}\) contains that ball by the segment first-exit argument. Both source points therefore lie in \(E\). A full zero boundary trace, outgoing character and connected exterior identify \(W\) with its actual original-plane response; no opponent-solid evaluation or interior nonresonance enters.
- The optical identity has the correct normalization \(\operatorname{Im}f(d)=k\|f\|_2^2/(4\pi)\). Reflection perpendicular to \(a\) preserves \(d\cdot\omega\) and removes the odd cross term. For every nonzero \(\epsilon\), \(J_\epsilon=\int\sin^2(k\epsilon a\cdot\omega)|f_R|^2>0\), and the forward amplitude is unchanged. This forces \(|2c-1|=1\), including for arbitrarily large complex coefficients. It gives necessity, not sufficiency.
- The nonzero coefficient \(q_0=e^{-iK}/R\) provides a direction with both \(q(\nu_0)\ne0\) and \(a\cdot\nu_0\ne0\). On the remaining compact coefficient circle, the phased real part has one common strictly monotone radial root rectangle. The argument does not silently use separate fixed-weight neighborhoods.
- Exact translated-sphere roots give \(g(\epsilon,0)=g(\epsilon,\pi)=0\) for both signs of \(\epsilon\), and \(g(0,\phi)=0\). Smooth division first by \(\epsilon\), then by \(\sin\phi\) at both zeros, gives \(g=\epsilon\sin\phi\,H\), with \(H(0,\phi)=|q|(a\cdot\nu_0)\ne0\) on the whole circle. Compact continuity gives a single small separation interval. This excludes all other circle coefficients, including coefficients approaching the translations arbitrarily fast.
- Every bounded open \(E\ni0\) has a first exit along that ray, in the stated annulus. A full zero wall contradicts the ray exclusion. The endpoint examples \(B_R(-\epsilon a)\) for \(c=1\) and \(B_R(+\epsilon a)\) for \(c=0\) satisfy containment, whole-boundary annulus, connected material/boundary/exterior and simple connectivity. No star-shapedness or global normal nonvanishing is assumed.

The clarification improves the derivative wording used in the first link. It changes none of the hypotheses or later quantifiers. The proof remains uniform in all complex \(c\) because the exact optical test reduces the admissible coefficients to a compact circle before uniform small-separation estimates are needed.

**First unsupported implication in packet002: NONE.** No mathematical error or carrying gap appeared in this bounded check. The packet001 finding remains preserved in its original report; its nonessential wording issue does not recur in the revised passage.

## 4. Exposure, scope and disposition

This same R1 context necessarily retains its own original independent reconstruction and initial finding. New exposure was limited to the six full packet002 files, the user clarification instruction, packet001 bytes for comparison, and R1's own preserved records. The change-note descriptions and lineage labels were treated as claims to test, not proof premises. No peer verdict was supplied or read. No other reviewer, lead adjudication or author followthrough was opened. No further prior-source or public-source retrieval occurred.

Requested model/effort remain gpt-6-astra/max; actual runtime configuration was not inspected or tested. Backend/global queue remain UNKNOWN. No descendants, service, memory/search retry, Git/Goal/configuration, numerical scattering, parameter scan, installation or formalization was used.

| Dimension | Finding on packet002 |
| --- | --- |
| Precise theorem correctness | Established for the stated nearby first-wall restriction. |
| New bytes | Separately read, byte-compared and mathematically checked; no automatic inheritance of changed-byte acceptance. |
| New hypotheses/carrying content | NONE. |
| Wider novelty | UNKNOWN. No new literature or corpus search was undertaken. |
| Actual pair or matching-range increment | Zero. Two endpoint examples do not supply equal farfields or a new attained joint response. |
| CB/SC status | General CB/SC remains unresolved by this result. Other generators, distant walls on the conservation circle and second-return questions are outside its conclusion. |
| Service verification | NOT_SUBMITTED in the frozen packet; R1 made no service submission. This is not a service acceptance or a claim about later external queue activity. |
| Formalization | NOT_FORMALIZED in the frozen packet; R1 performed no formalization. |
| Root adjudication/archive | Not performed by R1. This report is only the requested independent clarification check. |

Actual operations and returned/pending status are recorded separately in CLARIFICATION_REQUEST_STATUS002.json. CLARIFICATION_REPORT002_BINDING.json and CLARIFICATION_CHECKSUMS002.sha256 bind the new review artifacts without altering the original manifest.

This bounded clarification is complete. No owned descendants or pending requests remain, and no missing dependency has been requested. No deadline is used as proof evidence. M may observe completion and close this reviewer through its normal process.

Terminal verdict for the exact packet002 restricted theorem: **PROVED**.
