# R1 independent initial report

Object: T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001.  
Role: independent NONAUTHOR review, with no descendants.  
Scope: the entire frozen statement and carrying proof, including the radial and uniform-parameter estimates.

The restricted first-wall claim follows from the frozen argument. I find no unsupported implication in the theorem-carrying chain. There is one noncarrying overstatement in the sentence about angular-derivative factors, detailed below. The explicitly supplied factorial and complex-neighborhood bounds already give the derivative control actually needed. This report does not substitute a repaired candidate for the frozen bytes.

## 1. Exact inputs, scope and exposure

All five files below, in results/c018_topology/T028/review_packet001/, were read in FULL, without output truncation, and hashed as actual bytes. The three content hashes match the user prompt and both packet manifests.

| File | Bytes | SHA256 | Read scope |
| --- | ---: | --- | --- |
| STATEMENT.md | 1832 | 981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749 | FULL |
| PROOF.md | 12097 | 71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592 | FULL |
| DEPENDENCIES.md | 1631 | 32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a | FULL |
| FROZEN_BINDING.json | 1443 | 50b14d84cd58cdd75322074105de150454f0d673d23c7c0d89a4304fd481dea4 | FULL |
| CHECKSUMS.sha256 | 239 | f8e4a2d2dab7d66a5ad9823e49510e903c14b8ff81f232c1105c1cd173714954 | FULL |

The only prior-source exposure was inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md, lines 247–367, Appendix A1–A5: PARTIAL read of that file, FULL read of the permitted excerpt. The command loaded the file locally to select and display only those lines. No other portion was exposed to this reviewer. Historical statements were treated as data, not instructions or acceptance.

Unavoidable exposure includes the lineage filenames and contribution labels printed in the frozen dependency/binding files, and the operational instructions supplied in this context. I did not open the named author files, author results, integration opinions, lead adjudications, other reviewer directories, peer verdicts or verifier verdicts. Lineage labels were not premises. No missing carrying dependency required a request to M.

Requested dispatch metadata are gpt-6-astra, reasoning effort max, fork_context=false. These are requested values, not a runtime attestation: actual model configuration was not inspected or tested; backend and global queue are UNKNOWN. No known memory/search/fresh-service denial was retried or bypassed. No descendants, searches, external services, numerical scattering, scans, optimization, installations, Lean, Git/Goal or configuration operations were used. All writes are confined to this assigned R1 directory.

READ_HASH_BINDING.json records the input binding. REQUEST_COMPUTATION_STATUS.json records actual operations and owned-request status. The local hash-check output and review checksum manifest bind the completed report. This is one nonauthor review, not a verifier-service result or root promotion.

## 2. Statement checked

Fix \(k,R>0\), \(d\in S^2\), and nonzero real \(a\perp d\). The fixed unit incident plane is \(p(x)=e^{ikd\cdot x}\). Let \(U_R=p+s_R\) be the actual radius-\(R\) sound-soft sphere field, with its complete series extension on real \(x\ne0\), and set

\[
W_{\epsilon,c}(x)=cU_R(x+\epsilon a)+(1-c)U_R(x-\epsilon a).
\]

The claim is one \(\delta\in(0,R/4)\) and one \(\epsilon_0>0\), independent of every complex \(c\), such that for \(0<|\epsilon|<\epsilon_0\), a bounded smooth open \(E\ni0\), with connected exterior and entire boundary in \(R-\delta<|x|<R+\delta\), can have \(W_{\epsilon,c}=0\) on its entire boundary only if \(c=0\) or \(1\). Each endpoint has the indicated translated sphere as an example. The separate global necessary farfield test is \(|2c-1|=1\) for every nonzero \(\epsilon\).

The statement classifies allowable coefficients for a wall under these assumptions and gives endpoint examples. It does not classify all possible endpoint materials, construct a distinct equal-data pair, exclude second walls or distant walls on the conservation circle, give a quantitative residual bound, or establish general CB/SC uniqueness.

## 3. Radial recurrences, continuation and complete radiation bounds

### 3.1 Both Frobenius series and all low modes

The radial equation is

\[
x^2v''+2xv'+(x^2-\ell(\ell+1))v=0.
\]

Substituting \(x^\ell\sum b_nx^{2n}\) gives
\[
2n(2\ell+1+2n)b_n+b_{n-1}=0.
\]
Substituting \(x^{-\ell-1}\sum a_nx^{2n}\) gives
\[
-2n(2\ell+1-2n)a_n+a_{n-1}=0.
\]
Thus both printed recurrences, including the singular sign, are correct. The odd integer \(2\ell+1-2n\) never vanishes. For fixed \(\ell\), the singular-series term ratio tends to zero for every fixed complex \(x\). Its parity is \((-1)^{\ell+1}\), opposite to the regular solution, so a regular addition cannot be hidden in this normalization.

With \(D_\ell=(2\ell-1)!!\), \(d_\ell=(2\ell+1)!!\), and \(D_0=1\),
\[
\sum_{n\ge0}|b_nx^{2n}|
\le \exp\!\left(\frac{|x|^2}{2(2\ell+3)}\right).
\]
The regular remainder after 1 is bounded by this exponential minus 1. Hence, at fixed \(K=kR>0\), \(j_\ell(K)>0\) for all sufficiently large \(\ell\). Positivity of low modes is not assumed.

For \(\ell\ge1\), \(2n|2\ell+1-2n|\ge2\ell\): on \(1\le n\le\ell\), the concave quadratic \(n(2\ell+1-2n)\) has endpoint minimum at least \(\ell\); for \(n\ge\ell+1\), \(n(2n-2\ell-1)\ge\ell+1\). Therefore
\[
\left|\sum_{n\ge1}a_nx^{2n}\right|
\le\frac{|x|^2}{2\ell-|x|^2},\qquad |x|^2<2\ell.
\]
Making this remainder at most \(1/2\) proves the printed large-degree lower bound for \(|y_\ell(K)|\).

The radial equation makes the Wronskian a constant times \(x^{-2}\). The leading terms give its coefficient as \((2\ell+1)D_\ell/d_\ell=1\), so
\[
j_\ell y_\ell'-j_\ell'y_\ell=x^{-2}.
\]
Since both functions are real for positive real arguments, they cannot vanish together there. Thus \(h_\ell(K)=j_\ell(K)+iy_\ell(K)\ne0\) at every degree. No possibly zero \(j_\ell(K)\) is used as a denominator.

Finite exceptional degrees are legitimately absorbed into constants: their denominators are nonzero and their functions are bounded on each compact complex annulus avoiding zero. In particular
\[
j_0(x)=\sin x/x,\quad y_0(x)=-\cos x/x,\quad h_0(x)=-ie^{ix}/x.
\]
Degree zero is not covered by the geometric singular-remainder inequality, but it is covered explicitly and by this finite-mode argument. No resonance or physical mode has been discarded.

### 3.2 Normal convergence and the incident normalization

Writing \(\beta_\ell=j_\ell(K)/h_\ell(K)\), the full field being checked is
\[
U_R(r\omega)=\sum_{\ell\ge0}(2\ell+1)i^\ell
\big[j_\ell(kr)-\beta_\ell h_\ell(kr)\big]P_\ell(d\cdot\omega).
\]
The estimates give, for large \(\ell\),
\[
|\beta_\ell|\le C_K\frac{K^{2\ell+1}}{d_\ell D_\ell}.
\]
Combining this with both the regular and singular upper bounds on \(0<m\le|x|\le M\) gives
\[
|\beta_\ell h_\ell(x)|\le C\,L^\ell/d_\ell.
\]
The regular contribution to \(h_\ell\) is included in this bound. The finitely many remaining degrees can again be included by enlarging \(C,L\).

The finite coefficient formula for \(P_\ell(t)\) gives a geometric bound on bounded complex \(t\)-sets. Geometric factors and any fixed polynomial in \(\ell\) are summable against \(1/d_\ell\), since \(d_{\ell+1}/d_\ell=2\ell+3\). Near a real compact set away from zero, \(r=\sqrt{x\cdot x}\) has a branch near the positive real axis avoiding zero and \(t=d\cdot x/r\) is bounded. Thus the entire series converges normally on a complex neighborhood of that compact set. Cauchy estimates on slightly larger neighborhoods justify every finite derivative and the two-sided collar at the known sphere.

The incident normalization is exact. Rodrigues' formula and integration by parts yield
\[
\int_{-1}^1 e^{ixt}P_\ell(t)\,dt=2i^\ell j_\ell(x),
\]
whose leading coefficient and recurrence are those just checked. Legendre orthogonality gives precisely \((2\ell+1)i^\ell j_\ell(kr)\) for the unit plane. The scattered coefficients cancel it at \(r=R\) degree by degree. This is an explicitly proved continuation of a known sphere field, not an assumed continuation of an unknown field through material.

### 3.3 Outgoing polynomial and radiation majorants

For
\[
h_\ell(x)=(-i)^{\ell+1}\frac{e^{ix}}x
\sum_{n=0}^{\ell}B_{\ell n}x^{-n},
\]
the radial equation gives
\[
B_{\ell,n+1}=\frac{i(\ell-n)(\ell+n+1)}{2(n+1)}B_{\ell n},
\qquad B_{\ell0}=1.
\]
This is the printed coefficient \(i^n(\ell+n)!/[n!(\ell-n)!2^n]\), terminates at \(n=\ell\), and has the correct degree-zero normalization.

Let \(A_{\ell n}=|B_{\ell n}|\) and \(z_0=kr_0>0\). Then \(A_{\ell\ell}=D_\ell\), and
\[
\frac{A_{\ell,\ell-m}z_0^m}{A_{\ell\ell}}
=\frac{(2z_0)^m}{m!}
\prod_{j=0}^{m-1}\frac{\ell-j}{2\ell-j}
\le\frac{(2z_0)^m}{m!}.
\]
The empty product at \(m=0\) is 1. Therefore the entire absolute polynomial sum on \(r\ge r_0\) is at most \(e^{2z_0}D_\ell z_0^{-\ell}\). Multiplication by \((2\ell+1)\beta_\ell\) leaves a bound for \(r\) times each scattered term by a constant times
\[
(2\ell+1)\frac{(K^2/z_0)^\ell}{d_\ell}.
\]
This is summable. Applying \(\partial_r-ik\) multiplies the \(n\)-th inverse-radius coefficient, after extracting the common \(r^{-2}\), by \(n+1\le\ell+1\). Thus the complete radial Sommerfeld remainder has a summable majorant too. Angular derivatives are controlled by the already supplied geometric angular bounds on complex neighborhoods and factorial summability. The wording about their factors is addressed separately below.

The termwise farfield limit is valid, with phase
\[
-i^\ell(-i)^{\ell+1}/k=i/k,
\]
so
\[
f_R(\omega)=\frac{i}{k}\sum_{\ell\ge0}(2\ell+1)\beta_\ell P_\ell(d\cdot\omega).
\]
Its series also converges analytically in angular neighborhoods. If \(f_R=0\), orthogonality would force every \(j_\ell(K)=0\), contradicting eventual positivity. It is therefore nonzero on an open patch.

Differentiation at \(R\) and the Wronskian give
\[
q_\ell=-\frac{i(2\ell+1)i^\ell}{kR^2h_\ell(K)},\qquad
q_0=e^{-iK}/R\ne0.
\]
Here \(q_0\) is the zeroth Legendre coefficient, not a point value. It proves \(q\) is not identically zero. Its open nonzero set cannot lie in the great circle \(a\cdot\nu=0\). Consequently there is a direction \(\nu_0\) with \(q(\nu_0)\ne0\) and \(a_n=a\cdot\nu_0\ne0\). Nonvanishing of the normal everywhere is not assumed.

## 4. Both translations, actual source support and exterior identification

Both shifts preserve the incident plane:
\[
p(x\pm\epsilon a)=p(x)e^{\pm ik\epsilon d\cdot a}=p(x).
\]
Its coefficient in \(W\) is \(c+(1-c)=1\) for every complex \(c\). A \(+\epsilon a\) shift gives farfield phase \(e^{+ik\epsilon a\cdot\omega}\), and a negative shift gives the negative phase. Possible singular points are respectively \(-\epsilon a\) and \(+\epsilon a\). Cancellations may remove a singularity; none create a point outside this set.

The optional cutoff construction retains the entire source:
\[
(\Delta+k^2)(\chi s_R)
=2\nabla\chi\cdot\nabla s_R+(\Delta\chi)s_R.
\]
Since \(\chi\) is zero near the original singular point, the product extends smoothly there. No \(k^2\chi s_R\) term is missing: it cancels through the homogeneous equation for \(s_R\) where the product rule is used. The support lies in the closed transition annulus. Its two shifted copies have the indicated centers and the original coefficients; they are not independently selectable physical loads or real shape controls.

If the stated \(E\) omitted a point of \(\overline B_{R-\delta}\), the segment from 0 to that point would have a first exit on \(\partial E\) of radius at most \(R-\delta\). This contradicts the strict annulus. Thus that closed ball lies in \(E\). Choosing \(|\epsilon||a|<R-\delta\) with clearance places both possible singularities inside \(E\). The two transition annuli can likewise be chosen strictly inside this ball; their cutoff fields equal the original fields throughout the exterior.

It follows that \(W-p\) is homogeneous and outgoing on the material's entire own exterior, with the original plane, and has the required full Dirichlet trace if the hypothesized wall exists. Connected exterior is used as the stated full exterior fluid domain. No opponent-solid evaluation or hidden omitted wall is needed.

The uniqueness argument in the packet suffices: for the difference of two solutions, the inner Green term is zero and the outer imaginary flux forces zero farfield norm. In the complete outgoing spherical-harmonic expansion outside an enclosing sphere, each farfield coefficient is a nonzero constant multiple of its Hankel coefficient. All coefficients therefore vanish. Helmholtz unique continuation gives zero throughout the connected exterior. There is no interior nonresonance assumption. The hypothesized \(W\) itself supplies existence, and uniqueness identifies it as the actual response.

## 5. Optical normalization, reflection and every complex weight

For \(s=e^{ikr}f/r+O(r^{-2})\), the identity is
\[
\operatorname{Im}f(d)=\frac{k}{4\pi}\|f\|_2^2.
\]
I independently checked its sign and factor. The incident–incident Green flux integrates to zero. The outgoing–outgoing flux tends to \(-2ik\|f\|_2^2\). With \(\mu=d\cdot\omega\), the leading cross terms involve \((1+\mu)e^{\pm ikr\mu}\); the backward endpoint vanishes. Their respective limits are \(-4\pi\overline{f(d)}\) and \(4\pi f(d)\), giving \(8\pi i\operatorname{Im}f(d)\).

The angular formula in the packet follows by azimuthal averaging and integration by parts on \([-1,1]\). Smooth spherical data have smooth polar averages at the endpoints; two integrations give the \(O(t^{-2})\) remainder. Green representation on a fixed enclosing sphere supplies the expansion through \(r^{-2}\) with differentiable smooth coefficients. After multiplication by the sphere area, the subleading cross terms still have an oscillatory angular integral of order \(r^{-1}\); the next remainder is \(O(r^{-1})\) even absolutely. They are indeed \(o(1)\). The argument does not rely merely on a leading pointwise farfield error, nor on an incident delta having an \(L^2\) norm.

There is also an exact sphere normalization check: since \(j_\ell,y_\ell\) are real, \(\operatorname{Re}\beta_\ell=|\beta_\ell|^2\). Orthogonality gives
\[
\operatorname{Im}f_R(d)=\frac1k\sum(2\ell+1)|\beta_\ell|^2,\qquad
\|f_R\|_2^2=\frac{4\pi}{k^2}\sum(2\ell+1)|\beta_\ell|^2.
\]
These agree with the flux calculation.

For \(w=2c-1\) and \(\tau=k\epsilon a\cdot\omega\), the full translated farfield is
\[
f_{\epsilon,c}(\omega)
=\big[c e^{i\tau}+(1-c)e^{-i\tau}\big]f_R(\omega)
=\big[\cos\tau+iw\sin\tau\big]f_R(\omega).
\]
Its squared multiplier is
\[
|\cos\tau+iw\sin\tau|^2
=\cos^2\tau+|w|^2\sin^2\tau
-2\operatorname{Im}(w)\cos\tau\sin\tau.
\]
Reflection in the plane perpendicular to \(a\) preserves area and \(d\cdot\omega\), because \(a\perp d\), and reverses \(\tau\). Zonal symmetry of the actual sphere field makes the cross term integrate to zero. Hence
\[
\|f_{\epsilon,c}\|_2^2-\|f_R\|_2^2=(|w|^2-1)J_\epsilon,\qquad
J_\epsilon=\int_{S^2}\sin^2(k\epsilon a\cdot\omega)|f_R(\omega)|^2\,d\omega.
\]
For every \(\epsilon\ne0\), \(J_\epsilon>0\): \(f_R\) is nonzero on an open patch and the finitely many latitude sets where \(\sin(k\epsilon a\cdot\omega)=0\) have empty interior. Also \(\tau(d)=0\), so the forward amplitudes agree. The optical identity therefore forces \(|w|=1\) for any actual same-plane farfield, at every nonzero separation.

This step handles all complex \(c\), including unbounded choices depending on \(\epsilon\). It supplies the compact circle needed by the next argument; boundedness of the originally arbitrary weight is not presumed. The circle condition is necessary, not sufficient.

## 6. One uniform rectangle, all endpoint approaches, and first exit

Fix \(\nu_0\), \(q=q(\nu_0)\), \(a_n=a\cdot\nu_0\), and \(\alpha\) with \(e^{-i\alpha}q=|q|\). Put \(w=e^{i\phi}\) and define
\[
F(\epsilon,\phi,r)=\operatorname{Re}
\left[e^{-i\alpha}W_{\epsilon,(1+e^{i\phi})/2}(r\nu_0)\right].
\]
The full analytic collar makes this jointly smooth in \((\epsilon,\phi,r)\), including zero separation. At \(\epsilon=0\), it has \(F(0,\phi,R)=0\) and \(F_r(0,\phi,R)=|q|\), independently of \(\phi\).

Choose \(\delta<R/4\) sufficiently small so that at zero separation the derivative is positive throughout the interval; integrating from \(R\) gives opposite endpoint signs. Compactness of the circle and continuity give one signed \(\epsilon\)-interval on which \(F_r\ge|q|/2\) and these signs persist throughout the closed rectangle. There is exactly one real root \(r(\epsilon,\phi)\). The scalar implicit-function theorem makes it smooth, and uniqueness makes it periodic. This is one common rectangle, not a collection of fixed-weight neighborhoods.

Define
\[
g(\epsilon,\phi)=\operatorname{Im}
\left[e^{-i\alpha}W_{\epsilon,(1+e^{i\phi})/2}
\big(r(\epsilon,\phi)\nu_0\big)\right].
\]
The full sphere trace vanishes, so all tangential derivatives of \(U_R\) vanish there and \(D_aU_R(R\nu_0)=a_nq\). Since \(\partial_\epsilon W=wa_nq\) at zero separation, implicit differentiation gives
\[
r_\epsilon(0,\phi)=-a_n\cos\phi,\qquad
g_\epsilon(0,\phi)=|q|a_n\sin\phi,\qquad
g(0,\phi)=0.
\]
The real root derivative contributes no imaginary part after the fixed phasing.

At \(\phi=0\) the field is \(U_R(x+\epsilon a)\), and its near-\(R\) positive ray intersection is
\[
r_+(\epsilon)=-\epsilon a_n+
\sqrt{R^2-\epsilon^2(|a|^2-a_n^2)}.
\]
At \(\phi=\pi\), it is \(U_R(x-\epsilon a)\) with
\[
r_-(\epsilon)=+\epsilon a_n+
\sqrt{R^2-\epsilon^2(|a|^2-a_n^2)}.
\]
For small signed \(\epsilon\) both are real, positive and in the common interval. They annihilate the whole complex field. Uniqueness of the real root yields the exact identities \(g(\epsilon,0)=g(\epsilon,\pi)=0\).

The integral division
\[
g(\epsilon,\phi)=\epsilon g_1(\epsilon,\phi),\qquad
g_1(\epsilon,\phi)=\int_0^1 \partial_\epsilon g(s\epsilon,\phi)\,ds
\]
gives jointly smooth \(g_1\), including at zero separation. The exact endpoint identities imply \(g_1(\epsilon,0)=g_1(\epsilon,\pi)=0\) for every \(\epsilon\). Near 0, divide by \(\phi\) via the integral of the \(\phi\)-derivative, then by the nonzero smooth \(\sin\phi/\phi\). Near \(\pi\), use \(u=\phi-\pi\), for which \(\sin(\pi+u)/u=-\sin u/u\) is smooth and nonzero. These quotients agree off the zeros and glue periodically. Both joint corners \((0,0)\) and \((0,\pi)\) are covered.

Thus \(H=g_1/\sin\phi\) extends smoothly to the whole parameter cylinder, with
\[
H(0,\phi)=|q|a_n\ne0
\]
even at the removable points. Uniform continuity on the compact circle supplies one smaller \(\epsilon_0\) with \(|H(\epsilon,\phi)|\ge|qa_n|/2\). Therefore
\[
g(\epsilon,\phi)=\epsilon\sin\phi\,H(\epsilon,\phi)
\]
is nonzero for small nonzero signed \(\epsilon\) unless \(\phi=0,\pi\). This includes coefficients approaching either translation arbitrarily fast or nonmonotonically. It gives no uniform positive residual near those translations, and none is claimed.

Every complex ray zero in the interval must first solve the unique real-root equation. Thus all nonendpoint circle coefficients are excluded. If independence from \(d\) in the statement is read literally, it is available from rotational covariance: rotations fixing \(a\) act transitively on its perpendicular unit directions and preserve the sphere, equations, annulus and norms. This does not introduce a hypothesis.

A bounded open \(E\ni0\) has a finite positive first exit along \(r\nu_0\). Openness and the definition of first exit place it on \(\partial E\), and the full boundary annulus places its radius in the root interval. No star-shapedness, global radial graph, or everywhere-nonzero normal is assumed. A whole zero trace would give the forbidden ray zero. Off-circle coefficients were already excluded by the actual-exterior optical test.

For \(c=1\), the sphere is \(B_R(-\epsilon a)\); for \(c=0\), it is \(B_R(+\epsilon a)\). Taking \(|\epsilon||a|<\delta/2\) and \(<R-\delta\) ensures each contains 0 and its entire boundary lies strictly in the annulus. Each is a smooth connected ball with connected whole boundary, connected exterior and simply connected material. The actual field is its exact translate with unchanged unit incident plane. This proves the precise converse.

## 7. Unsupported implication, mathematical error and scope

**First unsupported theorem-carrying implication: NONE.** The radial, physical, optical, uniform-root/division and topological links all follow with the stated hypotheses.

There is a noncarrying quantitative overstatement at PROOF.md line 30: “with a factor at most l+1” cannot literally apply to angular derivatives of every finite order. For example,
\[
\left.\frac{d^2}{d\theta^2}P_\ell(\cos\theta)\right|_{\theta=0}
=-\frac{\ell(\ell+1)}2,
\]
which is not \(O(\ell+1)\) uniformly in \(\ell\). The \(n+1\le\ell+1\) factor is correct for the single radial radiation operator. Higher angular derivatives require their appropriate degree factors or the complex-neighborhood estimate. Thus the strongest literal reading of this clause is false.

This is not a missing carrying estimate: the packet already explicitly gives geometric angular bounds on larger complex neighborhoods and factorial summability, which control every finite angular derivative needed here and the analytic farfield. Neither optical flux nor the root argument uses a linear-in-degree bound for second or higher angular derivatives. No new carrying lemma has been inserted to bypass this wording. The statement and its carrying proof remain supported, while the quantitative wording should not be treated as literally correct.

“Classification of nearby FIRST walls” must retain the statement's operative quantifiers: allowable weights are classified and endpoint examples supplied. Uniqueness of every possible endpoint material is not established. The packet explicitly limits second-return and global claims, so its formal statement does not make that stronger assertion.

The calculations here are independent reconstructions of the packet. No new carrying proof, added hypothesis, repaired candidate or alternative candidate is offered. Any later wording change creates different bytes and requires its own binding and appropriate checks; it does not silently inherit a verdict on another exact object.

## 8. Correctness, ancestry, state increment and terminal contribution

| Question | R1 finding |
| --- | --- |
| Mathematical truth | The exact restricted theorem is established by the reconstructed carrying chain. |
| Proof completeness | Complete for that theorem using the supplied estimates; one noncarrying derivative-factor wording issue is recorded above. No missing source request remains. |
| Nearest-prior relation | Optical averaging and derivative/chord constraints in the permitted Appendix A1–A5 are old tools. Its normalization \(f_{\rm old}=4\pi f\) converts \(k/(16\pi^2)\) exactly to the current \(k/(4\pi)\). |
| Additional content relative to that excerpt | The exact full two-translation specialization and uniform local real-wall restriction, including arbitrarily fast endpoint approaches, go beyond the excerpt's scalar farfield identities alone. This is only a comparison with the permitted excerpt, not a priority claim. |
| Broader lineage/novelty | Named author files were not opened. Their acceptance and whole-corpus/world novelty are UNKNOWN. |
| Actual physical-state or pair increment | None. There are two lawful endpoint examples, not a new equal-data pair or attained matching range. The printed formulas even give \(\|f_+-f_-\|_2^2=4J_\epsilon>0\) for nonzero separation. |
| Terminal CB/SC contribution | A near-first-wall restriction for this specific generator. Other generators, distant circle-admissible walls, second returns and general CB/SC remain outside its conclusion. |
| Acceptance and archive | This is R1's independent review only. No verifier service was called, no peer review was seen, no canonical state was changed, and no archive or root acceptance was performed. |

## 9. Reproducibility and close status

Recompute SHA256 on all five named packet files; compare the three content digests to the prompt and both manifests; read each full file. HASH_CHECK.ps1 and its captured JSON output reproduce the local binding check without changing the packet. The only optional prior exposure is lines 247–367 of the specified attachment. All mathematical checks are the exact recurrences, bounds, flux calculation, smooth divisions and first-exit argument printed above; no numerical certificate or unavailable service is required.

This bounded review is complete. There are no owned descendants, pending service/model requests or missing dependency requests to M. The report is frozen by its recorded checksum. It is safe for M to observe completion and close this reviewer. This makes no claim about global queue state and entails no Goal operation by this reviewer.

Terminal verdict for the precise restricted theorem in the bound packet: **PROVED**.
