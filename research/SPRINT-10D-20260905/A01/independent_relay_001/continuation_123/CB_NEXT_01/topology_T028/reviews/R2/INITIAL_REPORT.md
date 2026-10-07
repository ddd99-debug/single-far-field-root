# R2 independent initial review of T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001

## Judgment and its scope

**Terminal verdict: PROVED**, scoped to the mathematical assertion in the exact frozen T028 packet and to this independent informal review. The carrying implication chain is complete. **First unsupported carrying implication: NONE.** No author-side certificate, earlier acceptance, peer report, or verification-service verdict is a premise of this judgment.

There is one noncarrying precision issue in the wording of the outgoing derivative estimate, discussed below: one factor \(l+1\) is sufficient for the displayed first radiation derivative; arbitrary higher angular derivative orders require order-dependent factors. The printed factorial and complex-angular majorants already supply the required convergence. I do not certify the stronger literal interpretation of a single \(l+1\) factor for every derivative order.

This result restricts the complex coefficient of one explicitly specified two-translation generator near its first sphere wall. It does not construct a distinct equal-data obstacle pair, extend the attained physical-state range, classify all possible materials even at the two remaining coefficients, or establish full CB/SC uniqueness. Root acceptance, any subsequent service verification, and archival status are separate decisions and were not performed here.

No carrying repair or replacement theorem is submitted in this report. The calculations below reconstruct and check the frozen argument, including its full tails and uniform parameter divisions.

## Bound inputs, read scope, and independence

All paths in this report are relative to the generation workspace:

G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation

All five assigned packet files were read **FULL**, including the complete 100-line proof. Their actual raw-byte hashes were computed before reasoning and checked again by the local binding script. The input packet was not edited.

| File under results/c018_topology/T028/review_packet001/ | Bytes | Actual SHA256 |
|---|---:|---|
| STATEMENT.md | 1832 | 981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749 |
| PROOF.md | 12097 | 71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592 |
| DEPENDENCIES.md | 1631 | 32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a |
| FROZEN_BINDING.json | 1443 | 50b14d84cd58cdd75322074105de150454f0d673d23c7c0d89a4304fd481dea4 |
| CHECKSUMS.sha256 | 239 | f8e4a2d2dab7d66a5ad9823e49510e903c14b8ff81f232c1105c1cd173714954 |

The first three hashes agree exactly with the user assignment, the checksum manifest, and FROZEN_BINDING.json. The binding also gives the correct object identity and byte counts. Its source-path strings were checked as metadata only; the named draft files were not opened.

The only predecessor text read was **PARTIAL**: lines 247–367 inclusive of inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md, namely the allowed Appendix A1–A5 excerpt. Its 121 lines are retained as PRIOR_EXCERPT_247_367.txt with UTF-8/LF normalization, SHA256 ae0a964353c3827b96525fc55bcb4a7e051177667568ec926f500b8ae3a5a946. This is an excerpt hash, not a claim to have read or hashed the entire historical file.

Unavoidable exposure was limited to the assignment and repository contract, the packet's own titles and assertions of self-containment/limited contribution, author-lineage path names, the C098/C121 descriptions in DEPENDENCIES.md, and C087/C064 labels in the allowed historical excerpt. These labels were treated as data. No author RESULT, draft-integration opinion, lead adjudication, other reviewer directory, peer verdict, or verifier verdict was read. None of the author-lineage source files was needed or opened.

The assignment requests gpt-6-astra, reasoning_effort max, fork_context=false. Actual model/effort configuration was not independently exposed or tested; backend and global queue remain UNKNOWN. No descendants were launched. No memory, theorem-search, fresh-service, verification-service, Goal, Git/GitHub, configuration, account, database, permission, model-test, numerical-scattering, scan, optimization, installation, or Lean operation was invoked. An initial inspection of tool metadata did not invoke any listed service.

## Exact assertion being audited

Fix \(k,R>0\), \(d\in S^2\), and real \(a\ne0\) with \(a\cdot d=0\), and fix the original unit plane
\[
p(x)=e^{ikd\cdot x}.
\]
Let \(U_R=p+s_R\) be the actual sound-soft field of \(B_R(0)\), continued by its complete spherical series to \(x\ne0\). For real \(\epsilon\) and arbitrary complex \(c\), set
\[
W_{\epsilon,c}(x)=cU_R(x+\epsilon a)+(1-c)U_R(x-\epsilon a).
\]
The scattered part is outgoing and the incident part is exactly \(p\).

There are \(\delta\in(0,R/4)\) and \(\epsilon_0>0\), independent of \(c\), such that whenever \(0<|\epsilon|<\epsilon_0\), a bounded smooth open material \(E\) containing 0, with connected exterior and entire boundary in
\[
R-\delta<|x|<R+\delta,
\]
can have \(W_{\epsilon,c}=0\) on its entire boundary only if \(c=0\) or \(c=1\). These two coefficients do admit their respective translated balls; each ball has connected material, connected whole boundary, connected exterior, and simply connected material.

Uniformity includes coefficients depending arbitrarily on \(\epsilon\), including coefficients approaching either translation at any rate. The additional global necessary condition, without the annular restriction and for every nonzero real \(\epsilon\), is
\[
f_{\epsilon,c}\text{ is an actual same-plane sound-soft farfield}
\quad\Longrightarrow\quad |2c-1|=1.
\]
This is a necessary condition only. The packet asserts neither distant-wall exclusion on this circle nor general obstacle uniqueness, a new actual matching state, a quantitative radius, or residual stability.

## 1. Reconstruction of the full spherical source and its tails

Write \(K=kR\), \(D_l=(2l-1)!!\), \(d_l=(2l+1)!!\), and \(h_l=j_l+iy_l\). The \(l=0\) double-factorial convention is \(D_0=1\). Substitution of a Frobenius series into
\[
x^2v''+2xv'+(x^2-l(l+1))v=0
\]
gives exactly the two recurrences printed in proof lines 14–19:
\[
j_l(x)=\frac{x^l}{d_l}\sum_{n\ge0}b_nx^{2n},
\qquad b_n=-\frac{b_{n-1}}{2n(2l+1+2n)},
\]
\[
y_l(x)=-D_lx^{-l-1}\sum_{n\ge0}a_nx^{2n},
\qquad a_n=\frac{a_{n-1}}{2n(2l+1-2n)}.
\]
The second denominator never vanishes because \(2l+1-2n\) is odd. Its absolute ratio tends to \(1/(4n^2)\), so the factored series is entire. Its parity is opposite to that of the regular solution; after fixing the singular leading coefficient this excludes addition of \(j_l\). This checks that it is the specified \(y_l\), including the passage beyond \(n=l\).

For the regular series,
\[
|b_n|\le\frac{1}{n![2(2l+3)]^n},
\qquad
\left|\sum_{n\ge1}b_nx^{2n}\right|
\le e^{|x|^2/[2(2l+3)]}-1.
\]
Thus \(j_l(K)>0\) for all sufficiently large \(l\): the real parenthesis tends to 1, not merely to a nonzero complex number.

For the singular series and \(l\ge1\),
\[
2n|2l+1-2n|\ge2l
\]
holds for every \(n\ge1\). On \(1\le n\le l\), the concave quadratic has its minimum at an endpoint; for \(n\ge l+1\), the increasing positive expression has its minimum at \(l+1\). Consequently \(|a_n|\le(2l)^{-n}\), and, if \(|x|^2<2l\),
\[
\left|\sum_{n\ge1}a_nx^{2n}\right|
\le\frac{|x|^2}{2l-|x|^2}.
\]
For fixed \(K\), this is at most \(1/2\) once \(l\) is large enough. Therefore
\[
|h_l(K)|\ge |y_l(K)|\ge \tfrac12D_lK^{-l-1}.
\]

The Wronskian is also correct. The radial equation gives \(W=C/x^2\); the leading regular and singular terms give
\[
C=\frac{(2l+1)D_l}{d_l}=1.
\]
Since \(j_l(K)\) and \(y_l(K)\) are real, they cannot both vanish. Thus \(h_l(K)\ne0\) for **every** positive real \(K\), including all finite low modes and all interior Dirichlet resonances of the ball. No division by \(j_l(K)\), and no nonresonance assumption, occurs.

On any fixed complex radial annulus \(0<m\le |x|\le M\), the preceding bounds give, for large \(l\),
\[
|j_l(K)/h_l(K)|\le C_K\frac{K^{2l+1}}{d_lD_l},
\qquad
|h_l(x)|\le C_{m,M}\left(D_lm^{-l-1}+\frac{M^l}{d_l}\right).
\]
Their product is bounded by \(CL^l/d_l\) for suitable fixed \(C,L\). The finitely many remaining \(l\) are absorbed into \(C\), because their denominators do not vanish and their radial functions are bounded on the compact annulus. This is an all-mode estimate, not a discarded finite block.

The finite coefficient formula for \(P_l\) gives a geometric bound on bounded complex \(t\)-sets. Multiplication by \(2l+1\) and any further fixed geometric factor preserves summability, since \(d_{l+1}/d_l=2l+3\). Near a real compact set avoiding 0, \(r(z)=\sqrt{z\cdot z}\) has the positive-real branch and stays away from 0, while \(d\cdot z/r(z)\) remains bounded. These estimates therefore prove the claimed normally convergent holomorphic series there. A slightly larger neighborhood and Cauchy estimates justify every fixed-order spatial derivative.

It follows that
\[
U_R(x)=\sum_{l\ge0}(2l+1)i^l
\left[j_l(k|x|)-\frac{j_l(K)h_l(k|x|)}{h_l(K)}\right]
P_l(d\cdot x/|x|)
\]
is a homogeneous Helmholtz solution on the punctured space, is analytic in a two-sided collar of the sphere, and vanishes at \(|x|=R\). The regular part is the plane-wave expansion with unit amplitude. This is an explicitly justified continuation of this particular source, not an assertion of continuation through a proposed unknown obstacle.

## 2. Outgoing estimates, finite modes, farfield, and the actual normal

For the finite Hankel polynomial let
\[
A_{ln}=\frac{(l+n)!}{n!(l-n)!2^n},\qquad
Q_l(x)=\sum_{n=0}^li^nA_{ln}x^{-n}.
\]
Then \(h_l(x)=(-i)^{l+1}e^{ix}Q_l(x)/x\). The coefficient recurrence
\[
\frac{i^{n+1}A_{l,n+1}}{i^nA_{ln}}
=\frac{i(l-n)(l+n+1)}{2(n+1)}
\]
is exactly the recurrence obtained by substituting \(e^{ix}Q_l(x)\) into the reduced radial equation; it terminates at \(n=l\). This checks the finite formula used in proof line 29.

Fix \(x_0=kr_0>0\). For \(0\le m\le l\),
\[
\frac{A_{l,l-m}}{A_{ll}}
=\frac{2^m}{m!}\prod_{j=0}^{m-1}\frac{l-j}{2l-j}
\le\frac{2^m}{m!}.
\]
Since \(A_{ll}=D_l\), for real \(x\ge x_0\),
\[
|Q_l(x)|\le\sum_{n=0}^l A_{ln}x_0^{-n}
\le e^{2x_0}D_lx_0^{-l}.
\]
Multiplying by \(j_l(K)/h_l(K)\) leaves a bound of the form
\[
C\frac{(K^2/x_0)^l}{d_l}.
\]
The factor \(2l+1\), the finite low modes, and bounded-complex-angular geometric factors do not spoil this summability.

There is also a direct uniform Sommerfeld estimate. Differentiating \(e^{ikr}Q_l(kr)/r\) with \(\partial_r-ik\) yields terms whose absolute coefficients are \(n+1\). Thus
\[
r^2|(\partial_r-ik)h_l(kr)|
\le \frac{l+1}{k}e^{2x_0}D_lx_0^{-l},\qquad r\ge r_0.
\]
The weighted full series is therefore \(O(r^{-2})\) after the radiation derivative, uniformly in real angle. The zeroth-order bound permits the farfield limit term by term. Its sign is
\[
-(i^l)(-i)^{l+1}=i,
\]
so
\[
f_R(\omega)=\frac{i}{k}\sum_{l\ge0}(2l+1)
\frac{j_l(K)}{h_l(K)}P_l(d\cdot\omega).
\]
The coefficient bound and complex-angular bound also show directly that this farfield is analytic. It is not identically zero, since orthogonality would then force every \(j_l(K)=0\), contrary to the positive large-\(l\) regular-series estimate.

**Derivative wording issue.** Proof line 30 says “a factor at most \(l+1\)” controls radiation and finite angular derivatives. The displayed first radiation derivative has exactly the bound above. For arbitrary higher angular orders, the factor depends on the order; a single \(l+1\) factor cannot apply to all orders. For example,
\[
\left.\frac{d^2}{d\theta^2}P_l(\cos\theta)\right|_{\theta=0}
=-\frac{l(l+1)}2.
\]
The carrying estimates do not need this overstrong interpretation. Fixed-order angular derivatives are controlled by the already printed bounded-complex-angular majorant and Cauchy estimates (or order-dependent polynomial factors), and the factorial tail absorbs them. Local derivatives for the wall argument come from the explicit normal convergence in line 26. The required outgoing zeroth and first radiation estimates were checked above. This is a precision qualification, not an added missing physical assumption or a replacement carrying argument.

Differentiation of the boundary series gives
\[
q_l=(2l+1)i^lk\left(j_l'(K)-\frac{j_l(K)h_l'(K)}{h_l(K)}\right)
=-\frac{i(2l+1)i^l}{kR^2h_l(K)}.
\]
With \(h_0(K)=-ie^{iK}/K\), \(q_0=e^{-iK}/R\ne0\). Here \(q_0\) is the zeroth coefficient, not a claim that \(q(\nu)\) is constant. Hence \(q\) is not identically zero. Its nonzero set is open and cannot be contained in the great circle \(a\cdot\nu=0\). We may fix one \(\nu_0\) with
\[
q=q(\nu_0)\ne0,\qquad b=a\cdot\nu_0\ne0.
\]
Since the entire original sphere trace is zero, all tangential derivatives there vanish, so
\[
D_aU_R(R\nu_0)=bq.
\]
This is the actual radial/normal trace of the centered sphere. No assumption about the normal of the unknown material \(E\) is made.

## 3. Both shifts, actual source support, and the entire exterior

Transversality gives the exact identities
\[
p(x+\epsilon a)=p(x-\epsilon a)=p(x).
\]
Since \(c+(1-c)=1\), the incident wave has unit amplitude for every complex \(c\); it is not renormalized after superposition. The possible singular points are \(-\epsilon a\) and \(+\epsilon a\), respectively. A zero coefficient can remove one of them, which only strengthens the domain assertion.

For \(x=r\omega\), expansion of \(|x\pm\epsilon a|\) gives the outgoing phases \(e^{\pm ik\epsilon a\cdot\omega}\). Thus, with \(\tau=k\epsilon a\cdot\omega\),
\[
f_{\epsilon,c}(\omega)
=\left(ce^{i\tau}+(1-c)e^{-i\tau}\right)f_R(\omega).
\]
The plus argument has the plus farfield phase and center \(-\epsilon a\); the minus argument has the minus phase and center \(+\epsilon a\). These signs are consistent for either sign of \(\epsilon\).

The optional smooth source construction is also valid at its stated scope. Choose \(0<\rho_1<\rho_2\) and a cutoff \(\chi\) equal to 0 near the closed \(\rho_1\)-ball and 1 outside the \(\rho_2\)-ball. Extending \(\chi s_R\) by 0 through the center is smooth, and
\[
(\Delta+k^2)(\chi s_R)=2\nabla\chi\cdot\nabla s_R+(\Delta\chi)s_R.
\]
Its support is in the closed transition annulus. For the two translated copies the source is the same fixed linear combination with weights \(c,1-c\) and supports translated to centers \(\mp\epsilon a\). Both derivative terms remain. Outside those supports the cutoff representation agrees exactly with the original generator.

If \(0\in E\) and all of \(\partial E\) lies outside the closed ball of radius \(R-\delta\), then
\[
\overline{B_{R-\delta}(0)}\subset E.
\]
Otherwise the segment from 0 to an omitted point of this closed ball has a first exit in that ball, contrary to the boundary hypothesis. Thus, after choosing \(\epsilon_0|a|<R-\delta\) with clearance, both source points lie inside every proposed \(E\). One can take the cutoff radii so that \(\rho_2+\epsilon_0|a|<R-\delta\), placing both closed smooth source supports strictly inside every such \(E\).

Consequently \(W-p\) is outgoing and \(W\) is homogeneous on the **entire own exterior** \(\Omega=\mathbb R^3\setminus\overline E\), with a smooth collar of its boundary. If its whole boundary trace is zero, it is a solution of the sound-soft original-\(p\) exterior problem. This is not a freely chosen two-phase or interior-eigenmode field.

The uniqueness argument in proof line 47 has the right hypotheses. For a difference \(v\) of two outgoing zero-Dirichlet solutions, Green's identity on the exterior truncated by a large sphere gives zero imaginary flux and hence \(k\|f_v\|_2^2=0\). The full outgoing spherical-harmonic expansion outside an enclosing sphere then has all coefficients zero, not just a finite collection. Local analyticity/unique continuation for the constant-coefficient Helmholtz equation propagates this zero through the connected open exterior. Precisely the fact used is: a Helmholtz solution on a connected open set that vanishes on a nonempty open subset vanishes on the whole set. Local analyticity follows from the regular spherical expansion in small balls; overlapping balls give the continuation assertion. No interior eigenvalue exclusion is involved.

For the wall-exclusion argument one can also apply the Green flux identity directly to \(W\) on this exterior. The physical identification is not concealing a further existence or shape-inverse theorem. No field is evaluated inside an opponent's unknown solid, and no hidden fluid component is silently substituted for the stipulated connected whole exterior.

## 4. Optical normalization and the exact conservation circle

The frozen convention is \(s=e^{ikr}f/r+O(r^{-2})\). With
\[
\Phi(x)=\frac{e^{ik|x|}}{4\pi|x|},\qquad(\Delta+k^2)\Phi=-\delta_0,
\]
the flux identity for \(U=p+s\), integrated on a large sphere, is
\[
\int(U\partial_r\overline U-\overline U\,\partial_rU)\,dS=0.
\]
The inner-boundary flux vanishes because the total trace is zero on the whole sound-soft boundary. The pure plane-wave integral is zero, since its integrand is proportional to \(d\cdot\omega\). The pure outgoing contribution is \(-2ik\|f\|_2^2+o(1)\).

To check the cross term explicitly, write \(\mu=d\cdot\omega\), \(t=kr\). Its leading part is
\[
-ikr\left[
e^{-it}\int e^{it\mu}(1+\mu)\overline f\,d\omega+
e^{it}\int e^{-it\mu}(1+\mu)f\,d\omega
\right].
\]
Azimuthal averaging followed by integration by parts gives, for smooth \(H\),
\[
\int e^{it\mu}H(\omega)d\omega
=\frac{2\pi}{it}\left(e^{it}H(d)-e^{-it}H(-d)\right)+O(t^{-2}).
\]
The factor \(1+\mu\) cancels the backward endpoint. The displayed cross term therefore tends to \(4\pi(f(d)-\overline{f(d)})=8\pi i\,\operatorname{Im}f(d)\). The smooth \(r^{-2}\) coefficients contribute \(o(1)\) by the same integration formula, and the remaining \(r^{-3}\) field terms contribute \(O(r^{-1})\) to the flux. These expansions are justified by the exterior representation on a fixed enclosing sphere; no incident delta is assigned an \(L^2\) norm.

It follows that
\[
\operatorname{Im}f(d)=\frac{k}{4\pi}\|f\|_2^2.
\]
As an independent normalization check within the printed sphere series, put \(\alpha_l=j_l(K)/h_l(K)\). Then \(\operatorname{Re}\alpha_l=|\alpha_l|^2\), and Legendre orthogonality gives
\[
\operatorname{Im}f_R(d)=\frac1k\sum_l(2l+1)|\alpha_l|^2,\qquad
\|f_R\|_2^2=\frac{4\pi}{k^2}\sum_l(2l+1)|\alpha_l|^2.
\]
The same constant and sign result. In the permitted predecessor's \(e^{ikr}F/(4\pi r)\) convention, \(F=4\pi f\), giving \(k/(16\pi^2)\) as in its Appendix A1. There is no normalization conflict.

Put \(w=2c-1\), \(C=\cos\tau\), \(S=\sin\tau\). Direct complex algebra gives
\[
|C+iwS|^2=C^2+|w|^2S^2-2(\operatorname{Im}w)CS.
\]
The reflection
\[
\omega\longmapsto \omega-\frac{2(a\cdot\omega)}{|a|^2}a
\]
preserves spherical measure and \(d\cdot\omega\), because \(a\cdot d=0\), and reverses \(\tau\). The actual sphere farfield is a function of \(d\cdot\omega\), so \(|f_R|^2\) is invariant. The last displayed cross term consequently integrates to zero, exactly, for arbitrary complex \(w\). Therefore
\[
\|f_{\epsilon,c}\|_2^2-\|f_R\|_2^2=(|w|^2-1)J_\epsilon,
\qquad
J_\epsilon=\int\sin^2(k\epsilon a\cdot\omega)|f_R(\omega)|^2d\omega.
\]

For every real \(\epsilon\ne0\), \(J_\epsilon>0\). The nonzero analytic farfield is nonzero on an open patch. The sine factor cannot vanish on an open patch: its zeros are the finitely many latitude levels \(k\epsilon a\cdot\omega\in\pi\mathbb Z\) that meet the sphere. Hence the two factors have a region of positive measure on which their product is positive.

At the forward direction \(\tau=0\), so \(f_{\epsilon,c}(d)=f_R(d)\). If the generated farfield is the farfield of any actual same-plane sound-soft obstacle, both it and the actual sphere obey the same optical identity. Subtraction forces \(|w|=1\). This proves the global necessary test even when there is no proposed enclosing wall for \(W\); only equality to some physical farfield is needed. No small-\(\epsilon\) expansion, lower bound uniform in \(\epsilon\), or sufficiency of the optical identity is asserted.

## 5. One uniform root rectangle and both exact translation endpoints

After the global exclusion, \(w=e^{i\phi}\) lies on a compact circle and \(c=(1+e^{i\phi})/2\). Fix the single point \(\nu_0\) from section 2, write \(q=Qe^{i\alpha}\) with \(Q=|q|>0\), and keep \(b=a\cdot\nu_0\ne0\). Define
\[
F(\epsilon,\phi,r)=\operatorname{Re}\!\left(e^{-i\alpha}
W_{\epsilon,(1+e^{i\phi})/2}(r\nu_0)\right).
\]
The full source is smooth for all parameters in a small strip about \(\epsilon=0,r=R\); neither shifted point approaches the puncture there. At \(\epsilon=0\), it is independent of \(\phi\), and
\[
F(0,\phi,R)=0,\qquad F_r(0,\phi,R)=Q.
\]

The compact-parameter root construction in proof line 69 is uniform, not a separate IFT neighborhood for each \(\phi\). For example, first choose a positive \(\delta<R/4\) such that \(F_r(0,\phi,r)\ge3Q/4\) throughout the radial interval. At its endpoints the signs are separated by at least \(3Q\delta/4\). Smoothness and compactness of the \(\phi\)-circle allow one common bound on \(|\epsilon|\) preserving \(F_r\ge Q/2\) and the two endpoint signs. Strict monotonicity and the intermediate value theorem then give exactly one root \(r(\epsilon,\phi)\) for every parameter pair in that rectangle. The scalar IFT makes it smooth; uniqueness identifies neighboring charts and makes it periodic in \(\phi\).

At \(\epsilon=0\), \(\partial_\epsilon W=wD_aU_R=w bq\). Differentiating the root equation thus yields
\[
r_\epsilon(0,\phi)=-b\cos\phi.
\]
Let
\[
g(\epsilon,\phi)=\operatorname{Im}\!\left(e^{-i\alpha}
W_{\epsilon,(1+e^{i\phi})/2}(r(\epsilon,\phi)\nu_0)\right).
\]
Since \(r_\epsilon\) is real and the phased \(q\) is real,
\[
g(0,\phi)=0,\qquad
g_\epsilon(0,\phi)=Qb\sin\phi.
\]
This calculation uses no derivative of a family of materials and no control of their normals.

At \(\phi=0\), \(c=1\) and the exact field is \(U_R(x+\epsilon a)\). Its positive ray intersection with the zero sphere satisfies
\[
r_+(\epsilon)=-\epsilon b+
\sqrt{R^2-\epsilon^2(|a|^2-b^2)}.
\]
At \(\phi=\pi\), \(c=0\) and the intersection is
\[
r_-(\epsilon)=+\epsilon b+
\sqrt{R^2-\epsilon^2(|a|^2-b^2)}.
\]
For either sign of small \(\epsilon\), the square root is real, the positive roots lie in the same uniform interval, and the translated total field is exactly zero there. Uniqueness of the real root of \(F\) identifies these with \(r(\epsilon,0)\) and \(r(\epsilon,\pi)\). Consequently
\[
g(\epsilon,0)=g(\epsilon,\pi)=0
\]
throughout the parameter interval. These are exact identities, not first-order cancellations.

## 6. Uniform smooth divisions, including both sine zeros

The first division is Hadamard's integral formula, valid for positive and negative \(\epsilon\):
\[
g(\epsilon,\phi)=\epsilon g_1(\epsilon,\phi),\qquad
g_1(\epsilon,\phi)=\int_0^1 g_\epsilon(s\epsilon,\phi)\,ds.
\]
It defines a smooth periodic function across \(\epsilon=0\). Because \(g(\epsilon,0)\) and \(g(\epsilon,\pi)\) are identically zero functions of \(\epsilon\), \(g_1\) vanishes at both angles, including at \(\epsilon=0\).

Away from those angles set \(H=g_1/\sin\phi\). In a chart centered at 0,
\[
g_1(\epsilon,\phi)=\phi\int_0^1\partial_\phi g_1(\epsilon,t\phi)\,dt,
\]
and \(\sin\phi/\phi\) is smooth and nonzero. In a chart centered at \(\pi\), put \(\theta=\phi-\pi\); the same formula divides by \(\theta\), while
\[
\frac{\sin(\pi+\theta)}{\theta}=-\frac{\sin\theta}{\theta}
\]
is smooth and nonzero. The quotient is therefore smooth through both zeros, including the periodic seam at 0. On overlaps it agrees with the same quotient \(g_1/\sin\phi\), so no incompatible patching choices occur.

At \(\epsilon=0\),
\[
g_1(0,\phi)=Qb\sin\phi,\qquad H(0,\phi)=Qb
\]
on the whole circle, including both removable points. Compactness and continuity yield a single smaller \(\epsilon_0>0\) for which
\[
|H(\epsilon,\phi)|\ge \frac{|Qb|}{2}\quad\text{for all }\phi
\]
whenever \(|\epsilon|<\epsilon_0\). Thus the exact identity
\[
g(\epsilon,\phi)=\epsilon\sin\phi\,H(\epsilon,\phi)
\]
excludes every nonendpoint angle for every nonzero \(\epsilon\) in this one interval.

No rate assumption on \(\phi(\epsilon)\) is used. It may approach 0 or \(\pi\) faster than any power, irregularly, or along an arbitrary sequence. At each nonendpoint parameter pair the product is still nonzero. Its value can be arbitrarily small, so this argument supplies no positive numerical residual gap uniform over all nonendpoint weights. Off-circle coefficients, however large or parameter-dependent, were already excluded by the exact optical identity.

Every complex zero on this ray must first have real part zero, hence must occur at the unique real root of \(F\). The nonzero value of \(g\) there therefore excludes **all** complex zeros in this interval for every remaining nontranslation coefficient. This is the required uniform factor proof, not a fixed-\(c\) asymptotic argument.

## 7. First exit, complete boundary, converse, and constants

For any bounded open \(E\) containing 0, define the first exit on the chosen ray by the endpoint of the initial interval of radii lying in \(E\). Openness at 0 makes that endpoint positive; boundedness makes it finite. Points of the initial interval approach the endpoint from within \(E\), and openness would extend the interval if the endpoint were inside \(E\). Hence the endpoint \(r_*\nu_0\) belongs to \(\partial E\).

The entire-boundary annulus hypothesis forces \(r_*\in(R-\delta,R+\delta)\), regardless of whether the material is star-shaped, has other connected components, or the ray reenters it later. No regular dependence of \(E\) on \(\epsilon\) or \(c\), and no transverse intersection of the ray with its boundary, is required. Whole zero trace forces a complex zero at this first exit. Section 6 rules this out for every nontranslation point of the conservation circle; section 4 rules out every coefficient off that circle. Thus \(c=0\) or \(1\) is necessary.

The available bounds on \(\epsilon_0\) can all be imposed together: the uniform root rectangle, nonvanishing of \(H\), positive square roots, buried source clearance, and \(|\epsilon||a|<\delta/2\). They depend only on the fixed geometric and frequency data and not on \(c\) or on a proposed \(E\).

For \(c=1\), take \(E=B_R(-\epsilon a)\); for \(c=0\), take \(E=B_R(+\epsilon a)\). Each contains 0 for the chosen small separation. Every boundary radius lies in
\[
[R-|\epsilon||a|,\ R+|\epsilon||a|]\subset(R-\delta,R+\delta).
\]
These are actual smooth balls with connected material, sphere boundary, connected whole exterior, and simply connected material. Their actual original-\(p\) fields are precisely the corresponding translates because \(a\cdot d=0\). This checks both signs and all topology assertions of the converse.

The wording “depending on \(k,R,a\)” does not require a hidden direction-dependent constant: rotations about the axis \(a\) carry any transverse unit \(d\) to any other, transport the displayed sphere solution and \(\nu_0\), and preserve all radial and material conditions. Thus the same constants transport between those directions. In particular, the fixed original incident direction is never replaced during the proof.

This identifies allowable coefficients for existence of an annular zero wall. It does not prove that every wall for an endpoint coefficient is that translated sphere. It also does not use a second zero wall, a shared-wall connection, a normal control chosen independently of an actual field, or a shell spectral truncation.

## Quantifier and failure-mode audit

| Requested test | Reconstruction outcome |
|---|---|
| Exact original unit plane | Both shifted incident factors equal \(p\), and their weights sum to 1. |
| Both shift signs and both signs of separation | Centers, phases, ray intersections, and translated balls agree with the signs in the packet. |
| All modes and finite low modes | Full sums converge; the Wronskian protects every denominator; finite exceptions to asymptotic bounds are retained in constants. |
| Source support in actual material | The entire inner closed ball lies in \(E\); both punctures and optional cutoff source supports have strict clearance. |
| Outgoing behavior and optical constant | Uniform full-series radiation bound and direct flux calculation give \(k/(4\pi)\). |
| Exact reflection and \(J_\epsilon>0\) | The sphere symmetry and transverse reflection are exact; positivity holds for every nonzero real separation. |
| All complex, possibly unbounded weights | The global optical identity first reduces every candidate to a compact circle without a size assumption. |
| One uniform root rectangle | Compactness in \(\phi\), endpoint signs, and monotonicity give one interval and one smooth periodic root. |
| Exact endpoint zeros | They are furnished by the two genuine translated spheres, not an expansion truncated at first order. |
| Divisions at \(\epsilon=0,0,\pi\) | Integral division and the two local sine charts give a smooth periodic quotient with a nonzero constant limit. |
| Arbitrarily fast approach to translations | The exact product identity handles every point or sequence; no rate or parameter smoothness is assumed. |
| Actual normal and first exit | Only the known sphere normal is used in the derivative; the unknown wall contributes only its zero value at a guaranteed first exit. |
| Whole exterior and topology | All sources are buried, the connected exterior is the actual domain, and the endpoint materials satisfy every claimed connectivity condition. |
| No hidden general conclusion | The proof restricts this family and annulus; it leaves full CB/SC and non-diagonal actual matching open. |

## Correctness, ancestry, state increment, and terminal contribution

**Mathematical correctness.** The exact stated restricted theorem follows. I found no counterexample mechanism or unsupported carrying implication. The proof does not mistake an optical identity for a shape-realization theorem.

**Proof completeness.** The full source, analytic collar, outgoing behavior, finite-mode handling, optical identity, compact reduction of coefficients, uniform root construction, exact division, and first-exit bridge are all accounted for. The derivative wording qualification above concerns a stronger reading of an auxiliary estimate, not a missing carrying lemma. No historical certificate or source-lineage file is needed to close the stated argument.

**Relative-prior scope.** Appendix A1–A5 already supplies the optical identity, the arithmetic-average obstruction, and real-path tangent/chord constraints, with express warnings that these do not provide a shape inverse or actual geometry. Those are old tools. The present exact two-translation phases specialize that algebra; the restricted near-wall conclusion further uses the actual sphere normal and exact endpoint identities to obtain a compact-parameter uniform factor. That latter wall argument is not present in the 121-line predecessor excerpt I was authorized to read. This is not a whole-corpus or worldwide novelty finding. The broader C098/C121 ancestry descriptions remain labels from DEPENDENCIES.md, not independently audited facts about those unread files.

**Physical-state increment.** None is established. The only exhibited lawful materials are the known translated balls. As a diagnostic consequence of the already proved formulas, their farfields actually satisfy
\[
\|e^{i\tau}f_R-e^{-i\tau}f_R\|_2^2=4J_\epsilon>0
\]
for every nonzero separation. They are therefore not an equal-data pair. This observation is a check on scope, not an additional submitted carrying theorem or repair.

**Terminal contribution.** The result is a complete exclusion module for nontranslation coefficients in this nearby-first-wall generator. It does not close the project's actual joint-real-response problem. The unsupported promotion would be from this family-specific exclusion to a general statement about arbitrary obstacle pairs; the packet explicitly does not make that promotion.

**Acceptance and archive.** This independent mathematical review is complete. It does not certify a later edited packet, perform a service acceptance, modify canonical state, or authorize a merge/archive by itself. No service verdict is supplied or inferred.

## Reproducibility and final local status

Run the local script results/c018_topology/T028/reviews/R2/verify_read_binding.ps1 in PowerShell to recheck the five packet hashes, declared byte counts, object identifier, checksum manifest, and the permitted excerpt binding. It writes only into the assigned R2 directory. READ_HASH_BINDING.json and BINDING_VERIFICATION.log record the actual successful check.

The mathematical computations in this report are exact recurrence, coefficient, Green-flux, complex-modulus, derivative, and elementary-topology calculations. No finite numerical experiment, scattering computation, or optimization supports the judgment. No external paper was required, and no missing staged dependency is requested from M.

REQUEST_COMPUTATION_STATUS.json records actual own requests, the local pre-execution scripting error and its correction, completed read/hash operations, and the absence of service submissions. INITIAL_REPORT_BINDING.json binds the frozen report bytes and records completion time. CHECKSUMS.sha256 binds the local review artifacts other than itself.

At return there are no owned child contexts, no pending requests, and no outstanding computation. Only the assigned R2 output directory has been written. This report is the initial independent report, frozen before any exposure to peer or verifier findings.
