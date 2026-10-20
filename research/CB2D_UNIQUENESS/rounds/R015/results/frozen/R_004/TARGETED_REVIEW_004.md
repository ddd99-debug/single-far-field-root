# R_004 participating nonauthor review of frozen P_002

Verdict: CHECKPOINT. The new incoming formula and the full-source criterion pass the reconstruction below at their explicit geometric scope. Two geometry proofs absent at the first-report freeze were supplied locally before the final freeze; their subsequent complete reconstruction supports coverage of every hypothetical distinct original same-data pair by the stated two geometry classes. No complete original exclusion branch, terminal U/B result or near-root is established.

This is one targeted participating nonauthor review. I authored R_001's predecessor spectral/Cauchy interface, which P uses in its optional section 10. I did not author P_002's new paired incoming calculation, corner-normal argument, interior-layer criterion or finite witness. Reviewing P's new connection does not independently certify my R_001 work. This review is not either of the two fresh terminal reviews.

The complete frozen PERSONAL_DERIVATION_002.md is SHA256 28ac5320e0df826281a4b11528a7579e3d71bdf17e8b9e41c82c951153f18edd. The first independent report was frozen at 2026-10-20T20:28:52.6718025Z, SHA256 6096bac0ad192e6c683af2d10a792e46f1053585ae19f28b15580ae416bd9c0a, before later feedback or the reviewer addition below. The original activation and 2026-10-21T01:14:23Z hard end remain unchanged.

## 1. Scope and dependencies actually reconstructed

The original object is the same coefficient-one plane p(x)=exp(ik d.x), with pre-fixed k>0,d, complete smooth Jordan walls and actual outgoing scattered fields. The original two-dimensional normalization is used throughout. No extra incidence, adjustable plane amplitude, physical normal-source variable, deleted resonance or hidden-fluid identification is introduced.

The complete P_002 proof, dependency graph, read ledger, scope clarification, result, state delta, first-freeze record, frozen manifest and algebra source/output were read. The available R001_GEOMETRY, R001_FULL_SOURCE and R001_ERRATA texts were read completely. Only the optical/source section of FULL_SOURCE carries the incoming computation; its different radiation-matrix theorem is not imported as an exclusion. The geometry text supplies its exposed-graph argument conditional on its stated boundary-order premise, and the errata correctly warns against treating old chronological missing-proof wording as a current mathematical refutation.

At the first-report freeze, the files P calls R001_BOUNDARY_ORDER.md and R001_ACTIVE_CELLS.md were absent from this workspace's data packet and allowed staged paths. P's ledger and reading claims were not used as substitute proof contents. The first report preserves that input limitation. A later preservation guard detected that both files had become available locally and stopped before writing manifests. They were then read completely and reconstructed, with a full geometry-text reread, in LATE_INPUT_RECONSTRUCTION_004.md. Their hashes match the previously recorded P inputs. This resolves the missing-input limitation without outside-workspace retrieval or prohibited retry. The complete weighted boundary-frequency argument, accessible-contact argument and complete-cell topology now support the historical coverage implication, at the targeted scope needed here.

The following nonnested criterion is reviewed on the exact geometry stated by P: E is the actual common unbounded fluid; its filled hull Omega is a connected bounded piecewise smooth Jordan domain with finite exposed arcs Sigma_1,Sigma_2 and their actual accessible vertices; Q_j=G_j intersect Omega are the complete bounded comparison components, with their stated finite Lipschitz Jordan structure and interior angles in (0,pi). These are sets formed from the two actual original materials. They are not freely selected cell tuples. Each complete component meets an open opposite-color exposed arc. A common material core contains a protected disk. The nested criterion requires only the stated arbitrary strict nesting of two smooth original walls.

## 2. Incoming coefficients and optical finite part

Write d=(cos alpha,sin alpha). The signed angular-index convention is important:

\[
p=\sum_{n\in\mathbb Z}c_nJ_{|n|}(kr)e^{int},\quad
c_n=i^{|n|}e^{-in\alpha},\qquad
s=\sum_n a_nH_{|n|}^{(1)}(kr)e^{int}.
\]

For negative n the two signs in the usual J_n convention cancel, yielding the displayed absolute order. Comparison of the Hankel asymptotic with the original prefactor e^(i pi/4)/sqrt(8 pi k r) gives F_n=-4i i^(-|n|)a_n, hence

\[
a_n=(i/4)i^{|n|}F_n.
\tag{R4.1}
\]

The incoming coefficient of U is c_n/2; its outgoing coefficient is A_n=c_n/2+a_n. Complex conjugation exchanges outgoing and incoming Hankel functions and reverses the angular index. Therefore for u=Re U, v=Im U,

\[
b_n^u={c_n/2+\overline{A_{-n}}\over2},\qquad
b_n^v={c_n/2-\overline{A_{-n}}\over2i}.
\]

Since conjugate(c_-n)=(-1)^n c_n, these are precisely

\[
b_n^u=1_{n\ {m even}}c_n/2+\overline{a_{-n}}/2,\quad
b_n^v=-i1_{n\ {m odd}}c_n/2+i\overline{a_{-n}}/2.
\tag{R4.2}
\]

The correction is determined by the same actual F for both phases. Neither complete incoming column is in unweighted l2: its fixed parity atom has nonzero modulus and the correction is rapidly decaying.

Let F_N retain the exact Fourier modes |n|<=N, let E_N=||F_N||_2^2, Z_N=F_N(-d), and let e_N,o_N be the exact parity counts. With the Hermitian Gram convention conjugate(first) times second, direct multiplication gives

\[
\Gamma_N={1\over4}\operatorname{diag}(e_N,o_N)
 +{Q(Z_N)\over16}+\eta_N J_c,
\quad
\eta_N={E_N/(8\pi)-\Im F_N(d)\over16},
\tag{R4.3}
\]

\[
Q(z)=\begin{pmatrix}-\Im z&\Re z\\\Re z&\Im z\end{pmatrix},
\qquad J_c=\begin{pmatrix}1&i\\-i&1\end{pmatrix}.
\]

The relevant finite sums are sum |conjugate(a_-n)/2|^2=E_N/(128 pi), and

\[
\sum_{n\ {m even}}\bar c_n\bar a_{-n}
=-{i\over8}\overline{F_N(d)+F_N(-d)},\qquad
\sum_{n\ {m odd}}\bar c_n\bar a_{-n}
=-{i\over8}\overline{F_N(-d)-F_N(d)}.
\]

These verify all four entries of (R4.3). A useful explicit check at N=0 is

\[
64\Gamma_0=
\begin{pmatrix}
(4-y)^2+x^2&4x+i(x^2+y^2-4y)\\
4x-i(x^2+y^2-4y)&x^2+y^2
\end{pmatrix},\quad F_0=x+iy.
\]

This is a symbolic algebra check, not a physical far-field example. It exhibits exactly the imaginary cross term that would be lost by applying the full optical theorem inside a finite cutoff.

The optical constant was independently checked from the source identity. For v=s and boundary f=-p, its left side is conjugate(F(d)), whereas its right side is F(d)-i||F||_2^2/(4 pi). Hence

\[
\Im F(d)=\|F\|_2^2/(8\pi).
\]

The k cancels against the squared outgoing normalization in the flux. No three-dimensional constant occurs. The compact smooth actual source makes F smooth, so its Fourier series converges pointwise with its tails. Orthogonality gives E-E_N=||F-F_N||_2^2. Thus

\[
|\eta_N|\le {\|F-F_N\|_2^2\over128\pi}
 +{|F_N(d)-F(d)|\over16},
\]

and ||J_c||=2, ||Q(z)||=|z|. The finite remainder bound in P (3.5) follows and proves

\[
\lim_N\left[\Gamma_N-\tfrac14\operatorname{diag}(e_N,o_N)\right]
={Q(F(-d))\over16}.
\tag{R4.4}
\]

Its eigenvalues are +/-|F(-d)|/16. Positive semidefiniteness of Gamma_N is not preserved after the divergent atomic subtraction. This sign failure is supported; it does not imply uniqueness. The exact parity subtraction also matters: replacing it by a scalar average would retain an oscillating parity correction.

For continued shell modes, the Wronskian H^(1)(H^(2))'-(H^(1))'H^(2)=-4i/(pi kR) verifies P's incoming extractor i pi R/4 times [H^(1)chi'-k(H^(1))'chi]. Finite incoming Gram matrices are meaningful without any growth assumption on individual continued modes. Equation (3.7) is a necessary restriction on the two actual real coefficient columns, not a proof that all shell modes continue, are tempered, or have square-summable incoming sequences. The stronger all-row coefficient equation cannot be replaced by that Gram identity.

The phase-rotation identity for Q and the stated translation rule also check. They rotate the two real phases together and do not rescue a sign argument by a choice of center.

## 3. Complete cells, normal traces and injectivity of T

In strict nesting, K is the full real Dirichlet eigenspace on the annulus and T is its outward derivative on the outer wall. A zero T gives zero Cauchy data on an open smooth outer patch. Weak extension by zero through that patch and interior unique continuation give zero on the connected annulus. Every resonant direction remains in K.

In the stated nonnested geometry, Q_j=G_j intersect Omega is the complete actual-fluid part inside the hull. On Sigma_1, the adjacent interior fluid is Q_2, and conversely. The normal of that cell on the exposed arc points out of the hull. Accordingly

\[
(Tw)|_{\Sigma_1}=\partial_{\nu_\Sigma}w_2,\qquad
(Tw)|_{\Sigma_2}=\partial_{\nu_\Sigma}w_1
\tag{R4.5}
\]

has the correct sign and color. On a hidden piece of Gamma_2 inside Q_1 there is no artificial cut or zero condition. The two copies of hidden common fluid belong to their respective complete Q_1,Q_2 components and remain separate fields.

The contact geometry is necessary in this assertion. For these complete components, an outer arc is unavoidable: a path in the connected original G_j from a component to infinity must exit the bounded hull at a point of Sigma inside G_j. Such a point is on an opposite-color open arc; the accessible vertices lie on Gamma_j and cannot be the exit point of such a path in G_j. Equivalently, P's Jordan-boundary argument rules out a component with its entire boundary on Gamma_j. This observation applies to the actual complete components, not arbitrary extra disconnected cell tuples. Zero T therefore gives zero Cauchy data on an arc of every component and makes T injective.

The corner lemma covers all the allowed kernel modes. At a convex fluid corner with interior angle beta in (0,pi), a constant vector has strictly positive dot product with both outward normals. After shrinking charts and using a finite smooth partition, obtain a fixed smooth Y with positive normal component on all sides. Rounding each corner from inside produces nested smooth exhaustions with Y.nu>=c/2 also on the short rounding arcs. Curvature of those arcs need not be uniformly bounded.

For a real kernel eigenfunction w, put f=(k^2+1)w and solve (-Delta+1)w_epsilon=f with zero boundary on the exhaustion. Zero extensions converge strongly in H1_0 to w by coercive variational projection and density of compact tests. The Rellich vector used by P has divergence

\[
2(DY\nabla w_\epsilon)\cdot\nabla w_\epsilon
 -(\operatorname{div}Y)|\nabla w_\epsilon|^2
 +2(Y\cdot\nabla w_\epsilon)(w_\epsilon-f).
\]

The final body term is present. On a zero-value smooth boundary its flux is (Y.nu)|partial_nu w_epsilon|^2. Bulk Cauchy-Schwarz and coercivity yield a uniform complete normal L2 bound. Approximation in f legitimizes the calculation with L2 forcing. On fixed side arcs, Green's formula identifies the limit conormal; the bounds exhaust the whole sides. On a rounding arc, pairing its normal with a fixed smooth test is bounded by its L2 norm times the square root of arc length, and hence tends to zero. There is no vertex point term. Complex kernels follow by applying this to both real components.

Thus all normals used in (R4.5) are L2 and their zero extensions have the stated distributional sources. The finite dimension of K follows from the compact coercive Dirichlet inverse on the bounded Lipschitz components; it is not a finite outgoing ansatz or a removal of resonant columns.

## 4. Interior H and the two directions of physical realization

Let B be a disk compactly inside the actual common material core, and let

\[
Hw(x)=S_\Sigma(Tw)(x),\qquad x\in\Omega.
\]

For a compact Lipschitz interface and L2 density q, q delta_Sigma belongs locally to H^(-1) by the trace bound. Its Helmholtz single-layer potential belongs to H1 locally, is homogeneous off Sigma, has the common value trace and the normal jump specified by (Delta+k^2)Sq=-q delta_Sigma. These statements can be obtained from the local elliptic fundamental-solution mapping and the distributional equation; they do not require an interior inverse at frequency k. They apply to the reentrant material corners of the hull as well as its smooth arcs.

Necessity in strict nesting takes w=U_D restricted to the shell. Both full traces vanish, its outer derivative is q_Omega, and the zero-extension source identity gives S q_Omega=p in Omega. In the stated nonnested geometry, take the actual U_j on every complete Q_j component. Their zero values on the original wall and the opposite exposed hull arc put them in the full kernel. The common exterior zero extension has source equal to the common outer normal on each exposed arc, exactly (R4.5). It gives Hw=p inside Omega. Nothing equates the two fields in hidden fluid.

For sufficiency suppose Hw=p on B. Both functions are homogeneous on connected Omega, so equality propagates there. Put q=Tw and W_*=p-Sq. Then

\[
W_*=0\text{ on }\Omega,\qquad
(\Delta+k^2)W_*=q\delta_\Sigma.
\tag{R4.6}
\]

The outside restriction has zero boundary value and exterior material-to-fluid derivative q. This derivative sign follows from the jump: the interior derivative of W_* is zero and its exterior-minus-interior jump is q.

For any zero-trace interior kernel field, Green's formula gives

\[
(\Delta+k^2)\widetilde w=-\partial_{\nu_V}w\,\delta_{\partial V}.
\tag{R4.7}
\]

In the nested case, W_* plus the annular zero extension cancels (R4.6) on the outer wall; only an original inner-wall source remains. It is homogeneous in the original inner obstacle's fluid, has zero trace on the entire original wall, and has incident p and an outgoing scattered part. It is therefore the actual inner total field. Outside the outer wall it is the actual outer total field.

In the nonnested case, do this separately for each j:

\[
W_j=W_*+\sum_{V\subset Q_j}\widetilde w_j|_V.
\tag{R4.8}
\]

On the opposite-color hull arcs inside G_j, (R4.5)--(R4.7) cancel the source exactly. Remaining sources are supported on Gamma_j, not inside the open G_j. Every hidden own-wall trace is zero because it is part of the complete Q_j boundary, and every exposed own-wall trace is zero from W_*. The functions are H1 locally, and the corner lemma ensures no unaccounted point sources. The outgoing correction agrees with -Sq at infinity. Exterior uniqueness identifies each restriction W_j|G_j with the original actual U_j. Elliptic regularity on its original smooth wall then supplies the physical endpoint regularity; vanishing normal derivatives forced at exposed crossings are consequences, not deleted constraints.

This proves the stated-geometry equivalence. It does not assume that the zero-extended kernel fields solve homogeneous Helmholtz through their own original material boundaries. Their sources on those boundaries remain. It also does not identify the entire original q_Dj with Tw: Tw is the hull source, while hidden own-wall sources come from the appropriate complete cell field.

To check H injectivity, if Hw=0 on B the layer vanishes throughout Omega. Its exterior has zero Dirichlet trace and is outgoing, so it vanishes there too. The distributional equation implies Tw=0, and T injectivity implies w=0. A density can have zero exterior radiation while a nonzero interior layer remains; such a mode does not lie in this nullspace. P's diagnostic regular Bessel modes satisfy S n=psi inside the outer disk and zero outside, with the correct sign from (R4.7). They therefore disprove radiation-Gram coercivity without challenging the proved interior Gram. No other resonances are asserted absent in that diagnostic.

## 5. The complete real block and finite witness

For a real complete kernel basis, write h_j=A_j+iB_j with A from -Y_0/4 and B from J_0/4. Both are parts of the same fundamental solution. For complex coefficients z=a+ib, the two actual equations are A a-B b=cos(kd.x), B a+A b=sin(kd.x). Taking real normal equations gives

\[
G=H_0+iK_0,\quad H_0=A^TA+B^TB,\quad K_0=A^TB-B^TA,
\]

\[
M_{\mathbb R}=\begin{pmatrix}H_0&-K_0\\K_0&H_0\end{pmatrix},\qquad
f_{\mathbb R}=\binom{A^T\cos+B^T\sin}{A^T\sin-B^T\cos}.
\tag{R4.9}
\]

K_0 is real skew, so this real matrix is symmetric and is the real form of the Hermitian Gram. H injectivity proves G>0. It does not prove that the prescribed plane lies outside the range. The exact projection formula is

\[
\delta=\operatorname{dist}_{L^2(B)}(p,H K_{\mathbb C})^2
=\pi\rho^2-b^*G^{-1}b\ge0,
\quad b_j=\int_B\overline{h_j}p.
\tag{R4.10}
\]

For m=0 it is pi rho^2. In either case delta=0 gives the original physical endpoint by the criterion, not merely a representation fit. The right side has the original unit amplitude.

The complete addition expansion on a protected disk gives the coefficients in P (8.1). Signed modes use J_|n| and H_|n|, and the interior plane coefficient is c_n=exp(ikd.o)i^|n|exp(-in alpha), without the incoming factor 1/2. All columns are included. Uniform convergence on a smaller separated disk justifies integration of the L2 densities. The volume weights

\[
\gamma_n=2\pi\int_0^\rho J_{|n|}(kr)^2r\,dr>0
\]

make sum gamma_n|c_n|^2=pi rho^2. This weighted volume identity does not place the incoming atom in unweighted l2.

Finite-row least squares retains every one of the m full kernel columns. A row nullspace is handled by the Hermitian pseudoinverse, not by deleting a resonant column. Its minimum delta_N is increasing and bounded by delta. Each Gram entry and right-hand-side entry converges by weighted Cauchy-Schwarz. Since the limiting finite matrix G is positive definite, G_N is eventually invertible, its minimizer converges, and delta_N tends to delta. Consequently delta>0 implies a positive finite witness for that fixed geometry. It does not establish delta>0 for every geometry, nor license an incomplete numerical spectral basis. A positive residual obtained after dropping a kernel column need not exclude the full problem.

## 6. The volume test, its forcing and the full tail

Let r_N=P_N(p-Hz_N), where P_N projects onto the exact regular disk modes retained at cutoff N. Its normal equations give integral_B conjugate(h_j)r_N=0 for every complete kernel column. With the incoming adjoint potential

\[
v_N(y)=\int_B\overline{\Phi(x,y)}r_N(x)\,dx,
\]

Fubini and the reality of n_j=T psi_j give

\[
\int_\Sigma n_jv_N=0,\qquad
\int_B\overline p\,r_N=\|r_N\|_2^2=\delta_N,
\qquad (\Delta+k^2)v_N=-1_Br_N.
\tag{R4.11}
\]

The last equality is global distributional, including the body B. The test is not an additional physical illumination and cannot be used as homogeneous on that body.

For a full outer source q_* with S q_*=p inside the hull, the conjugation is essential:

\[
\int_\Sigma\overline{q_*}\,v_N
=\int_B\overline{S q_*}\,r_N=\delta_N.
\tag{R4.12}
\]

If q_*=Tw, its conjugate is a complex linear combination of the real n_j, and the left side vanishes by (R4.11). For delta_N>0 Cauchy-Schwarz yields P's source-distance lower bound. The denominator cannot be zero in that case, by (R4.12). The outer source is the smooth outer obstacle's actual source in strict nesting; for the filled hull it is the auxiliary hull exterior source for the same original plane, not a declaration that the hull is a new legal smooth original material. Under an original same-data hypothesis it is also the common source assembled from the actual original fields. Its needed normal regularity on the stated finite hull follows locally from the same convex-fluid-corner estimate and smooth-arc regularity.

For 0<=t<=1 the alternating Bessel series has decreasing terms and first correction at most one quarter of the leading term. Thus (3/4)(t/2)^m/m!<=J_m(t)<=(t/2)^m/m!. Squaring and integrating gives

\[
{\gamma_n(\rho)\over\gamma_n(\rho_1)}
\le {16\over9}(\rho/\rho_1)^{2|n|+2}.
\]

The first omitted |n| is N+1. Since the full residual evaluated at the finite minimizer has norm squared delta_N plus its entire tail,

\[
\delta_N\le\delta\le\delta_N+
{16\over9}(\rho/\rho_1)^{2N+4}
\|p-Hz_N\|_{L^2(B_{\rho_1})}^2.
\tag{R4.13}
\]

The kernel supremum bound in P is finite by the core-to-wall distance and pays this last norm directly. No unweighted l2 assertion, analytic continuation inverse, far-field contraction or actual near-root follows. A positive lower witness needs no omitted-row estimate because all omitted squares are nonnegative; an upper approximation or zero conclusion needs the complete tail.

## 7. Shared Schur dependency and honest execution status

I reread my R_001 sections 5--8 for the optional connection. The predecessor's complete spectral projection, complement inverse and nonlinear body operator remain author-only shared material. P's new transformation algebra checks: with F=DTheta,

\[
A_V=J F^{-1}F^{-T},\quad
J_\Sigma=J|F^{-T}\nu|,\quad
\partial_{\nu_{new}}w_{phys}\circ\Theta
={\nu\cdot A_V\nabla w\over J_\Sigma}.
\]

Since ds_new=J_Sigma ds, the source layer has the integrand Phi(x,Theta(y)) nu.A_V grad w_a ds. The surface Jacobian cancels; the metric A_V, mass coefficient J and complete complementary reconstruction do not disappear. This applies only when M(V)a=0 and the deformation hypotheses are met. The disk used in the source equation must lie in the actual common core of the deformed pair; a fixed disk over a family requires its own protection. P's warning against least squares over all PH instead of ker M(V) is necessary and correct. Finite source rows alone do not replace the complete all-row equation.

P supplied a 24-predicate integer-polynomial program and its successful author output; both were read. The program checks the cutoff Gram at alpha=0 for N=0,...,4 and a rational phase rotation. These are limited algebra predicates, not PDE or geometry proofs. General alpha and arbitrary cutoff were reconstructed analytically above.

An optional reviewer path-only copy was made under new *_004 names. The reviewer launcher failed with ENOENT when it attempted to read the absent new output. The child stdout/stderr files were empty, and the launcher did not preserve spawnSync.error, so the child failure cause is UNKNOWN. There is no successful new replay claim, no asserted automatic-approval rejection, and no retry or permission bypass. The failed wrapper, copied source, logs and failure receipt are preserved. This does not show P's algebra failed, and does not replace the independent formula derivation with an exit-code claim.

## 8. Failed promotions, reviewer addition and allocation

The following promotions are unsupported or false as stated:

- Subtracting the divergent atoms preserves Gram positivity: false; the actual finite part is trace free.
- Whole-kernel radiation coercivity follows from interior injectivity: false; nonradiating modes can have a nonzero interior layer.
- G>0 and finite dimension imply delta>0: false linear algebra. Whether the original geometry forces positivity remains the principal mathematical problem.
- A positive finite-row residual with missing kernel columns excludes the full problem: unsupported.
- The test v_N is homogeneous on its body, or its body source can be discarded in Green's identity: false; (R4.11) is mandatory.
- Supplied metadata replaces geometry proof contents in a fresh coverage review: unsupported. The original input gap was resolved only by reading and reconstructing the subsequently supplied proofs.

The new calculation in REVIEWER_COUNTERTEST_004.md is isolated as reviewer-authored, not independently accepted. For a fixed complete comparison geometry with nonzero K, choose an interior layer h nonzero at a core point o, put z0=p(o)/h(o), and keep the geometry and original incidence fixed. On smaller probe disks,

\[
\delta_\rho\le(\pi/2)L^2\rho^4,\qquad
\delta_\rho/\|p\|_{L^2(B_\rho)}^2\le L^2\rho^2/2,
\]

where L is a finite complete-layer derivative bound displayed in that file. Even the relative defect can become arbitrarily small by changing only the mathematical probe. For m>=2 the normalized Gram tends to a rank-one matrix, so positive definiteness supplies no probe-radius-independent inverse bound. This does not refute positivity at any fixed disk; it prevents shrinking the disk or reporting a smaller interior residual from being counted as physical progress. No numerical seed is used.

The allocation judgment is NO-GO for another general stage consisting only of forming the same finite witnesses and asking for a geometry-independent positive prescribed-plane pairing. The constructed pairing is exactly delta_N. Its sign is the unknown source incompatibility, not an additional consequence of the construction. No candidate-specific complete kernel/positive witness or new universal source inequality was supplied in P_002.

Conditional GO: retain these formulas as a diagnostic interface when genuinely new actual physical input is available, with a specified protected probe and all kernel columns. The next proof-stage allocation should require a concrete inequality or mechanism using the original source beyond the projection identity; it should not redirect P into another D seed certificate. The concurrent main attack and current C_003 numerical work are not assessed by inheritance or by this review, and the round is not closed.

## 9. Final supported scope and first remaining obligations

Supported by this participating reconstruction: the finite-N incoming Gram/optical formula and its trace-free limit; the stated convex-corner conormal lemma; the full-kernel interior-layer physical criterion on arbitrary strict nesting and on the exact complete nonnested comparison geometry described above; the real cross block; all-column finite witnesses; the adjoint body's forcing and same-volume-norm tail. No mathematical repair was needed for those statements at that scope.

The subsequent targeted reconstruction of the restored geometry proofs supports coverage of every hypothetical distinct original same-data pair by strict nesting or the stated complete nonnested geometry. It does not assert that arbitrary original geometries have that structure without the same-data hypothesis, or that arbitrary cell tuples are physical. No full-general exclusion branch is accepted. The optional Schur predecessor remains shared author work. The new probe countertest remains reviewer-authored.

The first unproved mathematical terminal arrow is to force delta>0 for every distinct admissible original comparison geometry, or to construct one exact physically closed delta=0 with all original walls and phases. Restoring the historical geometry chain does not close that arrow. U, B, certified near-root N and general N2/X2/X0/M remain open.

All earlier bytes and first reports are preserved. Only new *_004 artifacts are written under results/R015_R. No Goal, Git, control, service, permission, nested-model, forbidden memory/search retry or whole-problem verification action is used. The read ledger and checksums distinguish source reading, analytic reconstruction, failed optional replay and reviewer-authored additions. This stage does not end R015.
