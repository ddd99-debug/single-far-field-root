# R2 clarification review of frozen packet002

## Independent judgment on the new bytes

**Terminal verdict: PROVED**, limited to T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002 and its precise nearby-first-wall generator assertion, following this separate check of the revised bytes.

The declared replacement is mathematically accurate. The first radial radiation derivative has the stated \(l+1\) factor; each fixed angular derivative order is controlled by the already printed complex-angular majorant and Cauchy estimates. The full carrying chain and its limited scope remain complete. **First unsupported carrying implication: NONE.**

New hypotheses: **NONE**. New carrying lemma or carrying mathematical content: **NONE**. New mathematical scope: **NONE**. Reviewer-authored repair or replacement proof: **NONE**. The computations below test the clarification directly from the packet's formulas; the change note's labels and the earlier review verdict are not premises.

The initial report, its binding, logs, request record, scripts, predecessor excerpt, and original checksum manifest remain unchanged. This separately bound report applies to new proof bytes. It does not retroactively edit the initial report or automatically transfer its byte acceptance.

## Inputs, full reads, and exact comparison

Workspace root:

G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation

All six files under results/c018_topology/T028/review_packet002/ were read **FULL** in this turn. Actual raw-byte values are:

| File | Bytes | SHA256 |
|---|---:|---|
| STATEMENT.md | 1832 | 981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749 |
| PROOF.md | 12302 | 8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3 |
| DEPENDENCIES.md | 1631 | 32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a |
| CHANGE_NOTE.json | 936 | 66668dc1549cbbae49dc1d0fe6e0d7e1a964677943b188f2b40a1dc826fec2eb |
| FROZEN_BINDING.json | 1872 | b9e114d347f3291d24a1eb028516445ce0914a9e7d2ca4f4d48671d84fedc3f5 |
| CHECKSUMS.sha256 | 405 | ce332a246bed8831d0a9cf642decf02b3ceacd9b682615c1b4c2681760df746c |

The supplied new proof hash and byte count match. The packet's four file-binding entries and five checksum-manifest entries agree with actual bytes. Its object and parent identifiers agree with packet002 and packet001, respectively.

All five packet001 files were rehashed against the exact initial review binding and remain unchanged. Their full initial reads belong to this same R2 context. This turn additionally decoded the entire old proof for the exact replacement comparison and directly compared all statement/dependency bytes.

The check did not rely on a line-oriented diff alone. It strictly decoded the old proof as UTF-8, confirmed that the declared old span occurs exactly once, replaced that span with the declared new span, re-encoded the complete result, and compared **every byte** with the new proof. Equality held. The replacement begins on line 30 at zero-based byte offset 3153, removes 113 bytes, and inserts 318 bytes, a net increase of 205. No newline, encoding, or other content change remains outside that span. STATEMENT.md and DEPENDENCIES.md were independently compared byte-for-byte and are identical.

The exact old text is:

> The same argument with a factor at most l+1 controls radial radiation derivatives and finite angular derivatives.

The exact replacement is:

> For the first radial radiation derivative, the same argument adds a factor at most l+1. Every fixed angular derivative order is controlled by the bounded-complex-angular majorant and Cauchy estimates already given above; its bound may depend on the derivative order, and no single l+1 bound is asserted for all orders.

This is one declared replacement span: the old sentence is replaced by two more precise sentences.

The eight original R2 checksum entries all still verify, and the original checksum manifest itself was only read and hashed. In particular the initial report remains 33886 bytes with SHA256 2570d9122aab1ac988ec6d0f30aedf725988295d03b740832ce289de948083f5. No original artifact was regenerated.

## Direct test of the first radiation derivative

Keep the packet's definitions
\[
K=kR,\quad x_0=kr_0>0,\quad
A_{ln}=\frac{(l+n)!}{n!(l-n)!2^n},\quad
Q_l(x)=\sum_{n=0}^{l}i^nA_{ln}x^{-n}.
\]
The already printed finite Hankel formula is
\[
h_l(kr)=\frac{(-i)^{l+1}}{k}\frac{e^{ikr}}rQ_l(kr).
\]
For the radiation operator \(D_r=\partial_r-ik\), direct differentiation gives
\[
D_rh_l(kr)=
-\frac{(-i)^{l+1}}{k}\frac{e^{ikr}}{r^2}
\sum_{n=0}^{l}(n+1)i^nA_{ln}(kr)^{-n}.
\]
Thus for real \(r\ge r_0\),
\[
r^2|D_rh_l(kr)|
\le\frac{l+1}{k}\sum_{n=0}^{l}A_{ln}x_0^{-n}.
\]
The factor \(n+1\) is at most \(l+1\) for every retained term. This is the first radiation derivative, with its additional \(r^{-1}\) decay relative to the field, not a statement about arbitrary ordinary radial derivatives.

The packet's reverse-coefficient bound is independently consistent:
\[
\frac{A_{l,l-m}}{A_{ll}}
=\frac{2^m}{m!}\prod_{j=0}^{m-1}\frac{l-j}{2l-j}
\le\frac{2^m}{m!},\qquad A_{ll}=D_l.
\]
Hence
\[
\sum_{n=0}^{l}A_{ln}x_0^{-n}
\le e^{2x_0}D_lx_0^{-l}.
\]
The unchanged large-\(l\) Frobenius estimates give
\[
\left|\frac{j_l(K)}{h_l(K)}\right|
\le C_K\frac{K^{2l+1}}{d_lD_l}.
\]
Consequently the weighted first-radiation-derivative series has a majorant of the form
\[
C(2l+1)(l+1)\frac{B^l}{d_l},
\]
before any additional fixed complex-angular geometric factor. This series converges because \(d_{l+1}/d_l=2l+3\). The finite low modes remain included: the Wronskian gives \(h_l(K)\ne0\) for every \(l\) and every positive real \(K\), and their finitely many constants are harmless. No small-\(K\), spectral simplicity, or nonresonance hypothesis has appeared.

The first new sentence is therefore accurate, including \(l=0\), the whole tail, and all finite modes.

## Direct test of each fixed angular derivative order

The geometric bound for Legendre polynomials on bounded complex \(t\)-sets and the larger-complex-neighborhood derivative argument were already printed in packet001 immediately before the outgoing calculation. They are unchanged in packet002.

To check that they genuinely suffice here, keep \(r\ge r_0\) real. The above radial majorants are independent of angle. On a bounded complex neighborhood of the real unit sphere, \(t=d\cdot z\) remains in a bounded complex set, so the printed estimate has the form
\[
|P_l(d\cdot z)|\le C B^l.
\]
Choose a fixed smaller neighborhood with positive distance \(\rho\) from its boundary. Cauchy estimates then give, for each fixed ambient derivative multi-index \(\beta\),
\[
|\partial_z^\beta P_l(d\cdot z)|
\le C\,\beta!\,\rho^{-|\beta|}B^l
\]
on the smaller neighborhood. Restricting to a finite smooth/analytic coordinate cover of the sphere, or expressing tangential derivatives through the rotation vector fields \(z_i\partial_{z_j}-z_j\partial_{z_i}\), converts these into bounds for every fixed angular differential order. The conversion has finitely many bounded coefficients at each fixed order. There is no coordinate-pole exception and no requirement that the order be uniform or unbounded.

Combining these angular bounds with the radial ones yields, for each fixed order \(m\), summable majorants of the forms
\[
C_m(2l+1)\frac{B_m^l}{d_l},
\qquad
C_m(2l+1)(l+1)\frac{B_m^l}{d_l}
\]
for the appropriately scaled field and its first radiation derivative. Constants may depend on \(m\), the chosen fixed neighborhoods, \(k,R,r_0\), and the angular differential operator. They are independent of \(l\) and of \(r\ge r_0\). These majorants justify termwise fixed-order angular differentiation and the corresponding farfield limit. The local collar derivatives used later follow as before from the normally convergent complex-neighborhood series.

This calculation uses the already printed complex-angular bound and the already printed factorial radial bound. It does not add analyticity of an unknown material, an estimate for a different source, a finite truncation, or a new global regularity hypothesis.

The replacement also correctly removes the overstrong reading identified in the initial report: for example,
\[
\left.\partial_\theta^2P_l(\cos\theta)\right|_{\theta=0}
=-\frac{l(l+1)}2
\]
is not bounded by a single \(l+1\) factor for arbitrary \(l\). Packet002 no longer makes that assertion. The mathematical clarification resolves that wording issue without changing the theorem's content.

## Check that the whole carrying chain and scope still close

I reread the entire new proof, not just the changed line. The following connections remain valid in the actual new packet:

1. **Full sphere source and normal.** The two Frobenius recurrences, Wronskian, finite-mode treatment, normally convergent analytic collar, and outgoing bounds retain every angular degree. They give the same actual sound-soft sphere field, nonzero farfield, and actual normal coefficient \(q_0=e^{-iK}/R\). A point with both \(q(\nu_0)\ne0\) and \(a\cdot\nu_0\ne0\) exists. The new estimate preserves every regularity input needed for this choice.

2. **Original plane, both signs, and complete source support.** Transversality still gives \(p(x+\epsilon a)=p(x-\epsilon a)=p(x)\) exactly for the fixed unit original plane. The two singular centers remain \(\mp\epsilon a\); their outgoing phases remain \(e^{\pm ik\epsilon a\cdot\omega}\). The complete cutoff source, if used, keeps both product-rule terms. Entire annular boundary together with \(0\in E\) forces the full inner closed ball into \(E\), so both sources are buried. The field is defined throughout the actual connected exterior, with no opponent-solid evaluation or arbitrary physical loading.

3. **Optical identity and every complex coefficient.** The convention \(s=e^{ikr}f/r+O(r^{-2})\) still gives \(\operatorname{Im}f(d)=k\|f\|_2^2/(4\pi)\), with the unchanged Green-flux sign and normalization. For \(w=2c-1\), exact transverse reflection kills the cross term in \(|\cos\tau+iw\sin\tau|^2\). The positive integral \(J_\epsilon\) remains positive for every nonzero real \(\epsilon\), because \(f_R\) is nonzero on an open patch and the sine zero set has empty interior. Forward amplitude is unchanged. Thus all off-circle coefficients, including unbounded and parameter-dependent ones, are excluded globally without an annular assumption on a putative different physical farfield.

4. **One uniform root rectangle.** On the remaining compact circle \(w=e^{i\phi}\), the phased real part at the chosen ray has \(F_r(0,\phi,R)=|q|>0\). Its smoothness in one neighborhood, uniform endpoint signs, and strict monotonicity give one root rectangle independent of \(\phi\). The clarification supplies rather than weakens the required derivative justification. It does not substitute separate neighborhoods for separate weights.

5. **Both translation endpoints and all approach rates.** At \(\phi=0,\pi\), the exact translated sphere radii remain
\[
-\epsilon(a\cdot\nu_0)+\sqrt{R^2-\epsilon^2(|a|^2-(a\cdot\nu_0)^2)},\quad
+\epsilon(a\cdot\nu_0)+\sqrt{R^2-\epsilon^2(|a|^2-(a\cdot\nu_0)^2)}.
\]
They give exact zeros of the imaginary part at both endpoint angles for both signs of small \(\epsilon\). Division first by \(\epsilon\) and then smoothly by \(\sin\phi\), in charts at both 0 and \(\pi\), leaves a smooth periodic \(H\) with
\[
H(0,\phi)=|q|\,(a\cdot\nu_0)\ne0.
\]
Compactness yields one nonzero lower bound on \(H\) for all angles and small separations. The exact identity \(g=\epsilon\sin\phi\,H\) therefore covers coefficients approaching either translation arbitrarily fast. It asserts no uniform numerical residual gap.

6. **First exit and full exterior/topology.** Every bounded open \(E\) containing 0 has a positive finite first exit on the fixed ray, lying on its entire boundary and hence in the specified annulus. No star-shapedness or material-family differentiability is required. Whole zero trace is incompatible with the ray test for the remaining nontranslation weights. The two surviving coefficients have the corresponding actual translated balls, with all stated connectivity and simple-connectivity properties. Connected exterior and outgoing uniqueness use the actual field and do not hide an interior eigenvalue assumption.

The statement still quantifies over all complex coefficients and all smooth materials of its declared type, but only in a fixed sufficiently small annulus and for this exact two-translation generator. The clarification neither narrows that theorem silently nor widens it to other generators or distant walls.

## Contribution and operational boundaries

| Item | Result of this bounded clarification check |
|---|---|
| Precise theorem correctness | The new frozen packet supports the same restricted theorem. |
| Changed bytes | Independently checked; exactly the declared replacement and no other proof changes. |
| Earlier initial finding | Preserved; the new bytes remove its auxiliary derivative-wording qualification. |
| New hypothesis or carrying content | NONE. |
| Nonauthor repair | NONE; no replacement mathematical route was authored or accepted. |
| Broader novelty | UNKNOWN; no world or whole-corpus search was made or inferred. |
| Actual obstacle pair increment | Zero. The two exhibited translations have different farfields for nonzero separation, since their squared difference is \(4J_\epsilon>0\). |
| New attained physical range | Zero. |
| General CB/SC problem | Unresolved; the result remains a generator restriction near its first wall. |
| Verification service | NOT_SUBMITTED. No call or retry by R2. |
| Formalization | NOT_FORMALIZED. No Lean or other formalizer invoked. |
| Root acceptance/archive | Not performed or decided by R2. |

Exposure in this turn consists of the six specified packet002 files, packet001 comparison bytes, and this R2 context's own initial report/binding/manifest. The change note and new binding expose their authors' precision labels and NOT_SUBMITTED/NOT_FORMALIZED status; these labels were not mathematical premises. No peer verdict was supplied or read. No other review, lead adjudication, author followthrough, or verifier result was opened. The previously authorized historical excerpt was not reread and no additional literature was consulted.

The same role assignment requests gpt-6-astra with reasoning_effort=max. Actual model/effort/backend and global queue remain unverified/UNKNOWN; no configuration or model probe was made. No descendants, Goal, Git/GitHub, service, configuration, account, database, numerical scattering, scan, optimization, installation, or permission operation occurred.

The prior R2 turn returned normally, as also acknowledged by the follow-up assignment. This bounded review is complete and ready for normal return; no child context, request, or computation is pending. The report does not claim that M has already observed this turn's return or closed the context.

## Separate reproducibility records

READ_HASH_BINDING002.json binds the six full reads, unchanged old packet bytes, exact replacement, preserved initial artifacts, and exposure. BYTE_CHECK002.log records the actual successful byte comparison; PROOF_DIFF002.txt displays the exact replacement. check_clarification002.ps1 is the corresponding local source.

CLARIFICATION_REPORT002_BINDING.json and CHECKSUMS002.sha256 separately bind this report and its new evidence. REQUEST_EXPOSURE_STATUS002.json records actual own operations and pending/returned status distinctions. The original INITIAL_REPORT.md, original bindings/logs, and original CHECKSUMS.sha256 are not modified.
