# Working draft on the single-plane-wave obstacle problem

**Status.** The unrestricted alternative is open. References 31–36 give independent verdicts for the localized smooth-generic singleton theorem, its separate constructive counterpart, and the stated toroidal sector divergence. References 38–43 supply independent checks for the single-obstacle orbit, for parity along a source-free wall, and for the indicated nested tangential contacts. References 45–46 give a further checked signed-contact condition on oblique support caps. Propositions 21–28 examine the cuts of the actual layers, axial continuation on a closed smooth obstacle, and the full relative scattering kernel on a nested pair, finite multipoles at several real centers, a returned field with the prescribed plane and the original radiation, and local passage of the zero surface across an extendible contact. Propositions 12–20 below concern fixed physical fields. They give restrictions on the convex carrier, the actual Cauchy sources of hidden chambers, shell source replacement, and angular dependence. Corollary 13a exhibits a singleton fiber with arbitrarily many apparent cap heights. The sharp two-sheet construction in Proposition 14 supplies no second sound-soft wall. The earlier finite-fiber, Cauchy-pencil, confocal, and toroidal finite-observation arguments are retained. There is no original-level verifier verdict.

Throughout, \(L_k=\Delta+k^2\), \(\Phi^+(x)=e^{ik|x|}/(4\pi |x|)\), and \(p_d(x)=e^{ikd\cdot x}\). The far field includes the factor \(1/(4\pi)\) specified in the problem. For an angular distribution \(\alpha\), put \(H\alpha(x)=\langle\alpha(\omega),e^{ik\omega\cdot x}\rangle\), with complex-linear distribution pairing. Thus \(H\delta_d=p_d\). We write \(\mathcal F_D\alpha\) for the far field of the outgoing response to \(H\alpha\). This extension in the argument permits tests of the incident field. The datum in the problem is \(\mathcal F_D\delta_d\).

The radiation comparison used below can be seen outside any containing sphere by spherical harmonic expansion. At degree \(\ell\) the outgoing radial solution is a multiple of \(h_\ell^{(1)}(kr)\), whose \(e^{ikr}/r\) coefficient is nonzero. Vanishing of the whole far field therefore gives vanishing of the field, first outside the sphere and then throughout its connected continuation. For an entire outgoing solution, Green's identity makes the imaginary flux across a sphere zero. Its limit at infinity is \(k\|F\|_2^2/(16\pi^2)\), so this solution is zero as well.

# Lemma 1. A finite-dimensional space for two complete obstacles

## statement

Let \(D_1,D_2\) be distinct admissible obstacles. Choose a ball \(B_R\) whose interior contains both closures. In \(W_j=B_R\setminus\overline D_j\) take pairs \(v=(v_1,v_2)\) of \(H^1\) Helmholtz solutions, each with zero trace on its own entire obstacle wall. Require that their values and their outward radial derivatives agree on \(\partial B_R\), in \(H^{1/2}\) and \(H^{-1/2}\), respectively. Denote this complex vector space by \(V_R\). It is finite-dimensional, including when the common fluid has bounded components.

## proof

Let \(E\) be the unbounded component of \(G_1\cap G_2\). Both obstacles fit inside a smaller concentric ball. Each \(W_j\) is connected. Indeed a path in \(G_j\) from any interior fluid point to infinity reaches the obstacle-free outer collar before exiting \(B_R\). The same argument shows that \(E\cap B_R\) is connected. Extend \(v_1-v_2\) by zero through the outer sphere in this collar. Its two zero Cauchy traces give a distributional Helmholtz solution there by integration by parts. Analyticity gives \(v_1=v_2\) throughout \(E\cap B_R\).

The one-sided smooth domains satisfy \(D_i=\operatorname{int}\overline D_i\). After exchanging indices there is a ball in \(D_2\setminus\overline D_1\). Hence \(G_1\setminus\overline E\) has a nonempty bounded open component \(C\). At a point of \(\partial C\) on \(\partial D_1\), the trace of \(v_1\) vanishes. Any point of \(\partial C\) in \(G_1\) belongs to \(\partial E\cap\partial D_2\). In fact it is a limit of points of \(E\), and a point in the open common fluid has a connected neighborhood in that fluid. Continuity from \(E\) and the zero trace of \(v_2\) on \(\partial D_2\) give \(v_1=0\) at that point.

On the compact region containing \(\overline C\), \(v_1\) is smooth from the fluid side of its physical wall by local Dirichlet regularity. Its zero extension into \(D_1\) is locally Lipschitz, as one sees in flattened wall coordinates. Thus \(|v_1(x)|\le M\operatorname{dist}(x,\partial C)\) on \(C\) for a finite \(M\), and its gradient there is bounded. Cut it off to zero within distance \(\epsilon\) of \(\partial C\) and to its original value beyond \(2\epsilon\), with cutoff gradient at most \(1/\epsilon\). The extra gradient term is bounded and supported in a layer of volume tending to zero. The cutoffs converge in \(H^1(C)\) and can be mollified inside \(C\). Hence \(v_1|_C\in H^1_0(C)\).

Restriction to \(C\) injects \(V_R\) into the weak Dirichlet eigenspace at \(k^2\). If \(v_1=0\) on \(C\), continuation through \(W_1\), equality in the outer collar and continuation through \(W_2\) give \(v=0\). That eigenspace is finite-dimensional by the energy identity and compactness of \(H^1_0(C)\hookrightarrow L^2(C)\), obtained by zero extension into a cube. This proof compares the two fields only in the unbounded common component. It uses the rough-boundary cutoff argument in supplied reference 02.

# Proposition 2. A test for the prescribed pure plane on an interior ball

## statement

For \(v\in V_R\) let \(\varphi,\psi\) be its common value and radial derivative on \(\partial B_R\), and define
\[
 g_v(x)=\int_{\partial B_R}
       [\Phi^+(x-y)\psi(y)-\partial_{\nu_y}\Phi^+(x-y)\varphi(y)]\,dS_y,
 \qquad x\in B_R .
\]
The integral with \(\psi\) is interpreted by trace duality. Choose any open ball \(B\Subset B_R\). Then
\[
 \mathcal F_{D_1}\delta_d=\mathcal F_{D_2}\delta_d
 \quad\Longleftrightarrow\quad
 \exists\,0\ne v\in V_R:\ 
 \int_B|\nabla g_v-ikd\,g_v|^2\,dx=0.                                      \tag{1}
\]
On \(V_R\) the form on the right is a positive semidefinite Hermitian matrix affine in \(d\in S^2\). Its nullspace has complex dimension at most one for each \(d\).

## proof

For \(f=0\) or any entire Helmholtz solution, solve the exterior Dirichlet problem of the sphere with total field \(w=f+s\), outgoing \(s\), and \(w|_{\partial B_R}=\varphi\). Green's formula on the interior sphere applied to \(f\) gives \(f\) there. For the outgoing field \(s\), Green's formula on an exterior annulus, with the outer radius tending to infinity, gives zero at interior evaluation points. The outer Green integral tends to zero by the outgoing expansions of the two factors. Subtracting the resulting expressions gives
\[
 g_v-f=S_R^+(\psi-\partial_r w)\quad\hbox{in }B_R ,
\]
where \(S_R^+\) is the outgoing single layer on the sphere. A single layer which is zero in \(B_R\) has continuous zero Dirichlet trace, so is zero outside by exterior uniqueness. Its distributional equation \(L_k S_R^+\mu=-\mu\,\delta_{\partial B_R}\) then gives \(\mu=0\). These identities avoid any invertibility assumption on the interior Dirichlet problem of the sphere.

Consequently \(g_v=f\) in \(B_R\) precisely when \(w\) has radial derivative \(\psi\). In that case \(w\) glues to each \(v_j\) across the sphere as a weak Helmholtz field, and is the physical total field in each full exterior by outgoing Dirichlet uniqueness. Taking \(f=0\) shows that \(v\mapsto g_v\) is injective. Conversely equal physical far fields for \(f=p_d\) give equal fields outside the sphere by Rellich uniqueness, so restriction gives a pair in \(V_R\) with \(g_v=p_d\).

If the integral in (1) vanishes, \(e^{-ikd\cdot x}g_v(x)\) is constant on \(B\). Analytic continuation gives \(g_v=c p_d\) on \(B_R\). Injectivity gives \(c\ne0\), and the pair \(v/c\) has exactly the unit incidence in the problem. The same injectivity bounds the nullity by one. In a basis of \(V_R\), let \(G\) map a coefficient vector to \(g_v|_B\), let \(D_i\) map it to \(\partial_i g_v|_B\), and give \(L^2(B)\) its usual complex inner product. The matrix is
\[
 \sum_i D_i^*D_i+k^2G^*G+ik\sum_i d_i(G^*D_i-D_i^*G).
\]
It comes from the complete bounded-domain Cauchy problem. The outer sphere can be placed around any configuration of the two obstacles.

For strict nesting, reference 14 supplies a smaller space with the same pure-plane test. On \(\Omega=D_+\setminus\overline D_-\), take the full \(H^1_0(\Omega)\) eigenspace at \(k^2\). For an eigenfunction \(e\) use the germ \(S_+^+(\partial_{\nu_+}e)\) in \(D_+\). In detail, Green representation on the whole shell gives \(S_+^+r_e-S_-^+q_e=e\) in the shell and zero off its closure, with both normals pointing out of the respective material bodies. If \(S_+^+r_e=p_d\) in \(D_+\), the two fields \(p_d-S_\pm^+\partial_{\nu_\pm}e\) vanish on their respective walls, have outgoing scattered parts, and agree outside \(D_+\). Conversely physical equality makes the inner total field a shell eigenfunction. The single layer of its outer derivative equals \(p_d\) in \(D_+\), as follows by gluing \(p_d\) inside to minus the outer scattered field outside and using the derivative jump. Thus condition (1) distinguishes the *entire* incident germ, including every smooth angular correction.

# Proposition 3. Matching profiles on confocal ellipsoids

## statement

Let \(A=\operatorname{diag}(a_1,a_2,a_3)\), and let \(D_t=\{x:x^T(A+tI)^{-1}x<1\}\) for \(A+tI>0\). Take \(t_-<t_+\). For these two distinct ellipsoids, every distribution \(\alpha\) with \(\mathcal F_{D_{t_-}}\alpha=\mathcal F_{D_{t_+}}\alpha\) is a smooth density on \(S^2\). In particular the two far fields for \(\delta_d\) differ for every \(k>0,d\in S^2\). The statement includes triaxial ellipsoids and concentric balls, and allows a common rigid change of coordinates.

## proof

With \(X_{ij}=x_i\partial_j-x_j\partial_i\), put
\[
 T=\sum_{i<j}X_{ij}^2+\sum_i a_i\partial_i^2.
\]
Translations and rotations commute with the Laplacian, so \(T\) commutes with \(L_k\). In three dimensions \(\sum X_{ij}^2=(|x|^2 I-xx^T):D^2-2x\cdot\nabla\).
Write \(F=x^T(A+tI)^{-1}x-1\) and \(P=A+tI-xx^T\). On \(F=0\),
\[
 P\nabla F=0,\qquad P:D^2F=2(3-1)=4,\qquad 2x\cdot\nabla F=4 .
\]
A smooth one-sided function of zero trace has the form \(u=Fv\) in a boundary collar, by integrating its normal derivative in a defining-function chart. Substitution shows
\[
 [T-(|x|^2-t)\Delta]u=0 \quad\hbox{on }\partial D_t.
\]
Thus \(T\) preserves zero trace for Helmholtz solutions on both walls. In particular it maps the finite-dimensional Dirichlet eigenspace of the bounded smooth shell into itself.

Suppose \(\alpha\) matches. The physical total field \(U=H\alpha+s\) of \(D_{t_-}\) vanishes on both walls. If the shell eigenspace is zero, \(U=0\) by continuation, whence its entire incident field is outgoing and zero. Otherwise let \(p\) be the monic characteristic polynomial of \(T\) on that space. Cayley–Hamilton and connectedness of the inner body's full exterior give \(p(T)U=0\) everywhere there.

Every term of \(p(T)s\) is outgoing. To see this, represent \(s\) outside a sphere by the exterior Green integral on that sphere. Translations differentiate the kernel, and \(X_{ij,x}\Phi^+(x-y)=-X_{ij,y}\Phi^+(x-y)\). Commuting past \(y\)-derivatives produces only further derivatives of this kernel with coefficients bounded on the integration surface. Each fixed multipole derivative satisfies the outgoing condition uniformly in its source on the sphere. Hence the entire solution \(p(T)H\alpha\) equals an outgoing field outside a large ball. An entire outgoing Helmholtz solution is zero by Green's flux identity and Rellich uniqueness.

On the sphere the corresponding operator is
\[
 T H\alpha=H(\mathcal A\alpha),\qquad
 \mathcal A=\Delta_{S^2}-k^2\omega^TA\omega .
\]
This follows by differentiating the exponential and using the skew adjointness of the rotation generators on \(S^2\). The Herglotz transform is injective on distributions. For example its derivatives at \(x=0\) give all polynomial moments, and spherical harmonic partial sums converge in \(C^\infty\) for smooth sphere tests. Hence \(p(\mathcal A)\alpha=0\). The operator is elliptic of order \(2\deg p\) on the sphere, so elliptic regularity gives \(\alpha\in C^\infty(S^2)\). Equivalently one can expand in the smooth eigenfunctions of the selfadjoint elliptic operator \(\mathcal A\) and retain only its finitely many eigenvalues that are roots of \(p\).

For the pure plane the last exclusion also has a direct growth proof. If \(m=\deg p\), the top homogeneous term of \(p(T)p_d/p_d\) is \((-k^2|x\times d|^2)^m\). Differentiation falling on a polynomial coefficient lowers the degree. Each fixed Cartesian derivative of \(s\) is \(O(|x|^{-1})\) by the exterior representation, giving \(p(T)s=O(|x|^{2m-1})\). Along a ray transverse to \(d\) these orders cannot cancel. Orthogonal transformations rotate the angular density, and translation multiplies it by a smooth nonvanishing phase, preserving the conclusion.

# Proposition 4. Uniform separation with bounded corrections near a confocal pair

## statement

Fix a distinct confocal pair as in Proposition 3 and \(k,d\). Given \(M<\infty\), there is a \(C^2\) neighborhood of the two walls and a number \(c(M)>0\) such that every pair of smooth normal graphs in the neighborhood and every \(h\in H^{-1}(S^2)\) with \(\|h\|_{H^{-1}}\le M\) satisfy
\[
 \|(\mathcal F_{D_-}-\mathcal F_{D_+})(\delta_d+h)\|_{L^2(S^2)}\ge c(M).
\]
In particular, along any family approaching that pair, every choice of smooth corrections giving exact matching has \(H^{-1}\) norm tending to infinity.

## proof

Otherwise one could take convergent geometries, bounded \(h_n\) and residuals tending to zero. Pass to a weakly convergent subsequence in \(H^{-1}\), with limit \(h\). The fields \(Hh_n\) converge to \(Hh\) with every fixed number of derivatives on each compact spatial set. Indeed weak convergence gives pointwise convergence on the sphere tests \(\partial_x^\beta e^{ik\omega\cdot x}\), and uniform \(H^1(S^2)\) bounds on these tests and their spatial derivatives give equicontinuity on compact sets.

For clarity, fix a large outer sphere. Impose its exact outgoing Dirichlet-to-Neumann condition on the scattered part. Pull back each total-field problem by a smooth diffeomorphism equal to the identity at that sphere, using a cutoff normal extension of the small wall displacement. The gradient and mass coefficients converge in \(L^\infty\), so the bounded variational operators from the space of \(H^1\) fields with zero inner trace to its dual converge in operator norm. The base operator is invertible by the Fredholm exterior Dirichlet problem and outgoing uniqueness. The inverses converge by the Neumann series. The outer forcing \(\partial_r(H\alpha)-\Lambda^{\rm out}(H\alpha)\) converges in \(H^{-1/2}\) for \(\alpha=\delta_d+h_n\). The scattered traces therefore converge, and the outgoing spherical lift is continuous from \(H^{1/2}\) trace to \(L^2\) far field. This is the fixed-sphere deformation argument in supplied reference 15, here with bounded distributional incident corrections.

Passing to the limit gives a matching \(\delta_d+h\) on the confocal pair. Proposition 3 makes this distribution smooth. But \(\delta_d\notin H^{-1}(S^2)\). Its squared norm truncated at degree \(L\) is
\[
 \sum_{\ell=0}^{L}\frac{2\ell+1}{4\pi[1+\ell(\ell+1)]}
 =\frac{1}{2\pi}\log L+O(1),
\]
by the spherical harmonic addition theorem. A smooth \(\delta_d+h\) with \(h\in H^{-1}\) would imply \(\delta_d\in H^{-1}\), a contradiction.

# Corollary 5. A single observation harmonic detects the missing correction

## statement

Take concentric balls of radii \(a<b\) as the base pair. Let \(B_\epsilon=\mathcal F_{D_-}-\mathcal F_{D_+}\) for two nearby normal graphs, with \(\epsilon\) the maximum of their \(C^2\) graph norms. If \(h\) is supported in harmonic degrees at most \(J\), choose \(\ell>J\) with \(\ell(\ell+1)>k^2 b^2\). Some \(C<\infty\), independent of \(h,\epsilon\) for sufficiently small \(\epsilon\), satisfies
\[
 \|B_\epsilon(\delta_d+h)\|_{L^2}
 \ \ge\ |\beta_\ell|\sqrt{\frac{2\ell+1}{4\pi}}
       - C\epsilon(1+\|h\|_{H^{-1}}),\qquad \beta_\ell\ne0,                 \tag{2}
\]
where \(\beta_\ell\) is the degree-\(\ell\) multiplier of the base far-field difference. Thus any exact correction of bounded harmonic degree has norm at least a positive constant times \(1/\epsilon\) minus one.

## proof

The two ball scattering operators are diagonal in spherical harmonics. For degree \(\ell\) their difference in the stated normalization is
\[
 \beta_\ell=\frac{16\pi^2 i}{k}
 \left(\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}-
       \frac{j_\ell(kb)}{h_\ell^{(1)}(kb)}\right).
\]
Indeed the regular incident radial coefficient is \(4\pi i^\ell j_\ell(kr)\), and the outgoing solution adds a multiple of \(h_\ell^{(1)}(kr)\) to give zero at the specified radius. A zero multiplier would give a nonzero radial solution \(z\) vanishing at \(a,b\). Integrating its equation gives
\[
 \int_a^b\big(r^2|z'|^2+[\ell(\ell+1)-k^2r^2]|z|^2\big)\,dr=0,
\]
which is impossible at the chosen degree. The solution is nonzero because a nonzero regular incident spherical wave cannot be outgoing everywhere.

At degree \(\ell\), the base output of \(h\) is zero, and the base output of \(\delta_d\) has \(L^2\) norm \(|\beta_\ell|\sqrt{(2\ell+1)/(4\pi)}\). In the fixed-sphere argument above the difference of the variational operators is \(O(\epsilon)\), with uniformly bounded inverses. The outer forcing from \(Hh\) is bounded by \(C\|h\|_{H^{-1}}\), and the forcing from \(p_d\) is fixed. The change of the output in \(L^2\) is therefore at most \(C\epsilon(1+\|h\|_{H^{-1}})\), which proves (2).

## An estimate independent of the harmonic degree of the correction

For any sequence of perturbations tending to these balls with \(0<\epsilon\to0\), exact matching \(B_\epsilon(\delta_d+h_\epsilon)=0\), \(h_\epsilon\in H^{-1}(S^2)\), implies
\[
 \liminf_{\epsilon\to0}
 \frac{\|h_\epsilon\|_{H^{-1}}}{\sqrt{\log\log(1/\epsilon)}}
 \ \ge\ \frac1{\sqrt{2\pi}}.                                                \tag{3}
\]
Here the norm has squared harmonic weight \([1+\ell(\ell+1)]^{-1}\), with unnormalized area measure on \(S^2\). Fix \(\ell_0(\ell_0+1)>(kb)^2\) and write \(x_a=ka,\ x_b=kb\). For \(\ell\ge\ell_0\), the radial solution
\[
 z_\ell(x)=j_\ell(x_a)y_\ell(x)-y_\ell(x_a)j_\ell(x)
\]
satisfies \(z_\ell(x_a)=0,\ x_a^2 z_\ell'(x_a)=1\) by the spherical Bessel Wronskian. On \([x_a,x_b]\) its equation is \((x^2 z_\ell')'=[\ell(\ell+1)-x^2]z_\ell\). Starting with positive derivative, \(z_\ell\) stays positive for \(x>x_a\) and \(x^2 z_\ell'\ge1\), by integration up to any putative first failure. Hence \(z_\ell(x_b)\ge 1/x_a-1/x_b>0\), uniformly in \(\ell\). At each fixed endpoint the recurrence \(h_{\ell+1}^{(1)}=(2\ell+1)h_\ell^{(1)}/x-h_{\ell-1}^{(1)}\) gives \(|h_\ell^{(1)}(x)|\le C_x^{\ell+1}(\ell+1)!\) by induction. Subtracting the two ratios defining \(\beta_\ell\) now gives
\[
 |\beta_\ell|\ge c\exp[-C\ell\log(\ell+2)]\qquad(\ell\ge\ell_0).
\]

Let \(\Pi\) project onto degrees \(\ell_0,\dots,L\) and write \(N_\epsilon=\|h_\epsilon\|_{H^{-1}}\). The deformation estimate and exact matching give \(\|B_0(\delta_d+h_\epsilon)\|_2\le C\epsilon(1+N_\epsilon)\). Inverting the base multipliers on this finite band and using \(H^{-1}\) weights at most one yields
\[
 \|\Pi\delta_d\|_{H^{-1}}\le
 N_\epsilon+C\epsilon e^{C L\log(L+2)}(1+N_\epsilon).
\]
The left side is \(\sqrt{(\log L)/(2\pi)+O(1)}\). Set \(t=\log(1/\epsilon)\) and \(L=\lfloor t/(\log t)^2\rfloor\). The coefficient of \(1+N_\epsilon\) tends to zero, and \(\log L/\log t\to1\). Rearrangement proves (3). This argument allows the correction's harmonic content to change with the obstacles.

## Relation to the conditional rank countertest

Reference 15 starts from equality for \(\alpha_1=\delta_d+h\), with \(h\) smooth. Writing \(C\alpha(\omega)=\overline{\alpha(-\omega)}\), reference 14's single-layer identity makes \(\alpha_2=C\alpha_1-ik\,C(\mathcal F_{D_+}\alpha_1)/(8\pi^2)\) a second compatible profile. The two atomic coefficient vectors are \((1,0),(0,1)\). The determinant of the truncated \(H^{-1}\) Gram matrix has leading coefficient \(1/(4\pi^2)\) at order \((\log L)^2\), since the opposite-point harmonic correlation is alternating and the smooth cross terms converge. This calculation alone gives no information about the cancellation of the full smooth remainder.

Reference 15's geometric example assumes the archived local existence assertion J10. Its connected nested pairs approach radii \(a,b=a+2\pi\) at \(k=1\), and the displayed normalized \(h\) has degree at most three. The reference already separates their two pure-plane responses using degree one at the limit and continuity. Conditional on that same J10 input, Proposition 4 applies to **every** possible compatible smooth correction on the approaching pairs, and (2) gives a \(1/\epsilon\) lower bound for every correction of degree at most three. Both statements concern the input needed for equality. The archived construction with remote physical tori in references 05–06 has disconnected material. Reference 13 corrects the differentiated-product estimate there by retaining all differentiated inputs in the Leibniz sum. In the archive's angular spaces the same-width map is \(A_\tau^{r+1/4}\to A_\tau^{r-3/4}\) with norm at most \(C_r\epsilon\). Reference 16's rank-two time reversal and reciprocal operator example use a far-field coefficient equal to the present \(F/(4\pi)\). The rank-two model by itself supplies no two physical walls.

# Proposition 6. Finitely many connected obstacles for a given far field

## statement

Fix the unit plane wave and an attainable full far field \(F\). The set \(\mathscr D(F)\) of **all** admissible CB obstacles with that datum is finite. More precisely, there is an inclusion-minimal member \(D_*\). If \(N_*\) is the number of bounded components of \(\{x\in G_{D_*}:U_{D_*}(x)\ne0\}\), then
\[
 1\le |\mathscr D(F)|\le 2^{N_*}.
\]
For an alternative bound, choose \(R\) so the outgoing exterior germ \(s_F\) determined by \(F\) exists on \(\{|x|>R\}\) and has modulus less than one there. Such radii exist for attainable data. Then \(N_*\le |B_R|/v_k\), where \(v_k=3\pi^2/(2\sqrt{2}\,k^3)\).

## proof

**Enclosure.** Rellich comparison makes the outgoing germ attached to \(F\) unique near infinity. One may take \(R\) larger than any one representative and large enough that its scattered field has modulus less than one outside \(B_R\). In fact every representative lies in \(\overline B_R\) for any radius in the statement. Otherwise take a point \(x\) of its closure of maximum radius, with \(|x|>R\). The open radial ray starting at \(x\) and moving outwards is in both domains of definition, joined to infinity. Continuation and the physical zero trace imply \(p_d(x)+s_F(x)=0\), contrary to \(|s_F(x)|<1\).

**Volume and minimality.** If a bounded open set \(C\) supports a nonzero \(H^1_0(C)\) eigenfunction at \(k^2\), then \(|C|\ge v_k\). Extend such an eigenfunction by zero to \(\mathbb R^3\), normalize it in \(L^2\), and use the unitary Fourier transform. Its squared frequency moment is \(k^2\) by the energy identity. At least half its Fourier mass lies in \(\{|\xi|\le\sqrt2 k\}\), whereas \(\|\widehat u\|_\infty^2\le |C|/(2\pi)^3\) by Cauchy–Schwarz. Comparing with the volume of that frequency ball gives the stated \(v_k\).

For a proper nested pair of representatives \(A\subsetneq D\), \(D\setminus\overline A\) is nonempty by regular openness. The total field of \(A\) has zero trace on every boundary point of each component of this difference. On \(\partial A\) this is the physical boundary condition, and on \(\partial D\cap G_A\) it follows from equality throughout the connected exterior of \(D\). Restriction to any such component is nonzero by unique continuation and belongs to \(H^1_0\) by the distance cutoff in Lemma 1. Thus \(|D|-|A|\ge v_k\). Starting with any representative and choosing a properly contained representative whenever one exists must terminate after finitely many steps, at an inclusion-minimal \(D_*\).

**Counting possible exteriors.** Write \(G_*=G_{D_*}\), \(U_*=U_{D_*}\), and \(Z=\{x\in G_*:U_*(x)\ne0\}\). The whole region \(|x|>R\) belongs to one component of \(Z\). Each other component \(C\) is bounded, has zero continuous trace of \(U_*\) on its boundary, and supplies an \(H^1_0(C)\) eigenfunction by the same cutoff. Consequently the disjoint bounded components have number \(N_*\le |B_R|/v_k\).

For \(D'\in\mathscr D(F)\) let \(E'\) be the unbounded component of \(G_*\cap G_{D'}\). Every point of its relative boundary in \(G_*\) lies on \(\partial D'\) and has \(U_*=0\), by comparison from \(E'\). Each component of \(Z\) is therefore entirely in \(E'\) or entirely outside it. Its unbounded component is always in \(E'\). The obstacle determines a subset of the \(N_*\) bounded components by recording which ones belong to \(E'\).

This subset determines the open set \(E'\). The nonzero set of \(U_*\) is dense in \(E'\) by analyticity. Moreover \(E'\) equals the relative interior of its relative closure in \(G_*\). Indeed any relative boundary point lies on the smooth wall of \(D'\), and each neighborhood within \(G_*\) meets an open part of \(D'\) outside \(\overline{E'}\). Thus one recovers \(E'\) by closing the recorded components together with the unbounded one, then taking relative interior. This step allows arbitrary bounded common-fluid pockets.

**An exposed patch determines at most one connected boundary among competitors.** We give the needed argument from supplied reference 08. Suppose two equal-data obstacles have an exposed common open boundary patch with the same material side. On their first boundary let \(P\) consist of points at which both wall germs coincide with that orientation and are approached from the unbounded common exterior. This set is relatively open by the local connectedness of the common exterior side at coincident germs. At a limit of points of \(P\) there is still exposure, and the outward normals agree. Write the two walls as graphs \(z=f(y),z=g(y)\) above their common tangent plane at this point, with exterior upwards. In a sufficiently small cylinder the region above both graphs is connected and is approached from the unbounded common exterior, hence is part of it.

We recall why distinct graphs cannot start separating here. At a physical wall every nontrivial total field has a first nonzero one-sided Taylor polynomial \(P_m\), homogeneous and harmonic. The boundary finite-order input used in reference 08 is Garofalo–Lin, *Monotonicity Properties of Variational Integrals, \(A_p\) Weights and Unique Continuation*, **paper_id** DOI 10.1512/iumj.1986.35.35015, **theorem_id** Theorem 1.2(i), **arXiv id** none. Its strong continuation statement is that on a connected domain of dimension \(n\ge3\), for a real symmetric Lipschitz uniformly elliptic matrix \(A\), a real \(H^1_{\rm loc}\) weak solution of \(\operatorname{div}(A\nabla w)=0\) whose integrals \(\int_{B_r(x_0)}w^2\) are \(O(r^q)\) for every positive integer \(q\) at an interior point must vanish throughout the domain. The paper derives a local doubling estimate by the frequency method and iterates it against this infinite-order decay. [Primary paper, pp. 245–247 and 255–257](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf).

For the application, lift each real component \(w(x)\) of the field to the harmonic function \(e^{ks}w(x)\) in four dimensions. In boundary normal coordinates the divergence-form metric density is smooth, uniformly positive and block diagonal between the normal variable and the tangential variables, including \(s\). Reflect those blocks evenly and the zero-trace function oddly. The reflected coefficients are Lipschitz and the normal fluxes agree, giving a weak solution across the wall. A flat one-sided jet would give infinite-order \(L^2\) decay after reflection and hence local vanishing of the field. Connected exterior continuation contradicts the unit incident wave at infinity. Smoothness up to the physical wall gives the finite Taylor term, and the one-sided Helmholtz equation makes its leading term harmonic.

If \(\{g>f\}\) accumulates at the point, the first total field vanishes at \(z=g(y)\) for every \(y\) in that open set, by comparison from above. On the first wall write \(U_1=(z-f(y))a(y,z)\) using a smooth extension for the division only. All derivatives of \(a(y,g(y))\) vanish at the limit point, since the function vanishes on the open departure set. With coordinates centered at the point, \(f,g=O(|y|^2)\). If \(Q_{m-1}\) is the first homogeneous term of \(a\), then \(P_m=zQ_{m-1}\) and \(Q_{m-1}(y,0)=0\). This would make the nonzero harmonic polynomial \(P_m\) divisible by \(z^2\), which is impossible by the coefficient recurrence from \(\Delta P_m=0\) in powers of \(z\). The case \(\{f>g\}\) is identical with the roles exchanged. Thus the germs coincide. This proves that \(P\) is also relatively closed. Connectedness of the first whole boundary, compactness, and local openness of inclusion between embedded surfaces of the same dimension give equality of the two whole boundaries. The common orientation then gives equality of the two obstacles. Equivalently, each is the bounded component enclosed by that connected embedded surface.

Finally, \(D'\ne D_*\) cannot be contained in \(D_*\). By regular openness it has interior material in \(G_*\), so \(E'\) is a nonempty proper open subset of the connected \(G_*\) and has a relative boundary point there. In a ball about this point contained in \(G_*\), the fluid side of the smooth \(D'\)-wall touches \(E'\), so a whole patch is exposed. Two competitors with the same recorded subset have the same \(E'\), hence share this patch with the same orientation. The patch is exposed also for the comparison of those two competitors, because \(E'\) connects to infinity in their joint fluid. The preceding argument identifies them. The subset belonging to \(D_*\) has \(E'=G_*\), which no other representative can have. Thus the map into the \(2^{N_*}\) subsets is injective.

The proof gives uniqueness whenever \(N_*=0\). Its counting argument only uses that the common physical field is nonzero near infinity, once the two fields have been identified on the unbounded comparison domain. Indeed for the mixed incidence of reference 15 one still has \(U=p_d+O(r^{-1})\), and the same counting proof applies to competitors for that fixed mixed incidence. Under J10 there are at least two of them. The distinction retained in (1) is that the incident germ equals \(p_d\) throughout a ball. Equivalently, in the smooth mixed example the usual plane-wave asymptotics for a sphere density give
\[
 r(\partial_r-ik)(U-p_d)(r\theta)
 =4\pi e^{-ikr}h(-\theta)+O(r^{-1}).
\]
Here \(Hh=(2\pi/(ikr))(e^{ikr}h(\theta)-e^{-ikr}h(-\theta))+O(r^{-2})\), with the corresponding differentiated expansion by stationary phase at the two poles. Thus a nonzero fixed smooth correction has an incoming radiation term, even though its total field has the same leading plane wave. The counting argument leaves open which additional subsets, if any, occur with this term exactly zero.

## Consequence for the convex hull

Within \(\mathscr D(F)\), the map \(D\mapsto\operatorname{conv}(\overline D)\) is injective. In fact two distinct members cannot have a common supporting plane that touches both at the same point. The normal ray from that point is in the unbounded common exterior. The two smooth walls have the same outer normal there, so the tangent-graph argument in the proof makes the germs equal, and connectedness propagates the equality. If two compact convex hulls are equal, enclose the common hull in a ball centered at any interior point, of smallest radius for that center. At a point of contact the tangent plane to the ball touches it at a unique point. Both original compact material closures must attain their common support value there. This proves the consequence.

There is also an almost-everywhere statement about the geometry at this *fixed* \(k,d,F\). Define \(h_D(\theta)=\max_{x\in\overline D}x\cdot\theta\). For two distinct members of \(\mathscr D(F)\), their support values differ for almost every \(\theta\) on \(S^2\). To prove this, suppose the equality set has positive area. The support functions are Lipschitz, so there is a density point of that set at which both are differentiable. Their tangential derivatives agree there. Otherwise the nonzero differential of their difference would force a whole cone of nearby directions off the equality set, contrary to density one. At a differentiability direction, each maximizing point \(x\) satisfies \(x\cdot\theta=h_D(\theta)\) and \(x\cdot v=dh_D(\theta)[v]\) for every tangent \(v\), by taking positive and negative directional increments in the defining maximum. These coordinates identify \(x\) uniquely. Both closures would therefore touch the same supporting plane at the same point, which forces equality of the obstacles. Since \(\mathscr D(F)\) is finite, outside a single area-zero set the support values of *all* its members are pairwise distinct. The variable \(\theta\) here describes a supporting plane, not an additional measured incidence.

Recovering that hull from the given datum is still an additional problem. One proposed way to do this already fails for an actual ball. Take a centered ball of radius \(a\) with \(t=ka<1/2\). Its analytically continued far field is the series in \(P_\ell(d\cdot\zeta)\) with coefficients \((4\pi i/k)(2\ell+1)j_\ell(t)/h_\ell^{(1)}(t)\), as follows from the ball computation above and the addition theorem. Here \(\zeta\cdot\zeta=1\). The regular Bessel series gives \(|j_\ell(t)|\le C t^\ell/\ell!\). Set \(Y_\ell=-y_\ell(t)\). Then \(Y_0>0\), \(Y_1\ge Y_0/t\), and \(Y_{\ell+1}=(2\ell+1)Y_\ell/t-Y_{\ell-1}\) implies inductively \(Y_{\ell+1}\ge(\ell+1)Y_\ell/t\). The absolute value of the radial ratio is thus bounded by \(C t^{2\ell}/(\ell!)^2\). The Legendre recurrence gives \(|P_\ell(z)|\le(2|z|+1)^\ell\). Summing bounds the far field by \(C\exp(C\sqrt{1+|d\cdot\zeta|})\), since \(\sum u^\ell/(\ell!)^2\le e^{2\sqrt u}\) and a polynomial factor in \(\ell\) can be absorbed into a larger exponential. In particular along \(\zeta=\sqrt{1+\tau^2}\,w+i\tau v\) for unit \(w\perp v\), the positive log growth divided by \(k\tau\) tends to zero. The ball's support value in direction \(v\) is \(a>0\). Thus the leading exponential growth on these complex directions cannot give the hull's support function in general.

# Lemma 7. Return to the prescribed data

## statement

If \(\widehat D\) is given at frequency one and direction \(e_3\), and \(Oe_3=d\) for an orthogonal \(O\), set \(D=k^{-1}O\widehat D\). Then \(F_D(\theta;d,k)=k^{-1}F_{\widehat D}(O^T\theta;e_3,1)\).

## proof

Put \(y=kO^Tx\) and \(U(x)=\widehat U(y)\). Then \(L_kU=k^2(\Delta_y+1)\widehat U\), \(e^{iy_3}=p_d(x)\), and the Sommerfeld condition transforms with radius \(|y|=k|x|\). Substitution in the given far-field expansion gives the factor \(1/k\). The similarity preserves both kinds of connectedness, smooth one-sided embedding, and distinctness.

# Proposition 8. Directional continuation and the physical source at an extreme cap

## statement

Fix an attainable \(F=F_D(\cdot;d,k)\). For a unit vector \(n\) write \(X=y+tn\), \(y\in n^\perp\). For \(\xi\in n^\perp\) put \(\gamma(\xi)=\sqrt{k^2-|\xi|^2}\), taking the nonnegative real or positive imaginary root, and \(Z(\xi)=(\xi+\gamma n)/k\). Extend \(F\) holomorphically to \(Z\cdot Z=1\), with the bilinear dot product. For \(|\xi|>k\) put \(\alpha=\sqrt{|\xi|^2-k^2}\). Define the number determined from \(F\)
\[
 b_F(n)=\inf\left\{t\in\mathbb R:
 \int_{|\xi|>2k}\frac{|F(Z(\xi))|}{\alpha}\,e^{-t\alpha}\,d\xi<\infty\right\}.
 \tag{8}
\]
The value \(-\infty\) is allowed. For every admissible obstacle producing \(F\), write \(h=h_D(n)\). Then \(b_F(n)\le h\). The formula
\[
 V(y,t)=p_d(y+tn)+\frac{i}{8\pi^2}\int_{n^\perp}
       e^{i\xi\cdot y+i\gamma t}\frac{F(Z(\xi))}{\gamma}\,d\xi
 \tag{9}
\]
gives a real analytic Helmholtz field for \(t>b_F(n)\). It gives the actual total field for \(t>h\), including the limits of all its derivatives on \(t=h\). If \(x\) is the unique support point at height \(h\), the following equivalence holds:
\[
 b_F(n)<h \quad\Longleftrightarrow\quad
 U_D\text{ admits a Helmholtz continuation through }x .
 \tag{10}
\]
Here continuation means agreement with the own-exterior field in a neighborhood on the fluid side.

For almost every \(n\), simultaneously for all obstacles producing \(F\), each has a unique support point \(x\), positive Gaussian curvature there, and \(Q=\partial_n U_D(x)\ne0\). Its height is either the finite endpoint \(b_F(n)\) or the height of a point in the open half-space \(t>b_F(n)\) satisfying
\[
 V=0,\qquad \nabla_y V=0,\qquad Q=\partial_tV\ne0,\qquad
 Q^{-1}D_y^2V\ \text{real and positive definite}.
 \tag{11}
\]
These conditions also hold using upper limits if the endpoint is attained. For each fixed \(n\) the points satisfying (11) in the open half-space are isolated; the tested set there is at most countable. At an actual support in this open half-space the zero sheet is real analytic near the contact. Formula (9) gives its physical conormal and (11) gives both principal curvatures at contact.

## proof

Put \(q=\partial_{\nu_D}U_D\), with the material-outward normal. Green's formula, or the distributional Helmholtz equation for its zero extension, gives \(s_D=-\int_{\partial D}\Phi^+(X-Y)q(Y)\,dS_Y\) in \(G_D\). Its far field is \(-\int_{\partial D}q(Y)e^{-ikZ\cdot Y}\,dS_Y\) on the complex quadric. This integral supplies an entire extension in the three coordinates. Its restriction to the quadric is uniquely determined by the real far field, since in local holomorphic sphere coordinates an analytic function vanishing on a real coordinate disk has zero Taylor series. The connected quadric then gives uniqueness throughout.

Use the tangential Fourier transform with forward kernel \(e^{-i\xi\cdot y}\). The partial transform of \(\Phi^+\) is \(i e^{i\gamma|t|}/(2\gamma)\). Indeed at wavenumber \(k+i\eta\), \(\eta>0\), the decaying transformed solution solves \(f''+\gamma_\eta^2 f=-\delta_0\). Continuity and the derivative jump give this formula. Letting \(\eta\downarrow0\) gives the indicated branch and a locally integrable singularity of order \(\big||\xi|-k\big|^{-1/2}\) at grazing. Inverting above every source point gives (9), including its constant, for \(t>h\).

There is a useful estimate exactly on the physical supporting plane. For \(\rho=|\xi|>2k\) and \(e=\xi/\rho\), set
\[
 \varphi(Y)=-ie\cdot Y+(\alpha/\rho)(n\cdot Y-h).
\]
Its real part is nonpositive on the complete wall. Write \(P_Y\) for projection to the tangent plane at \(Y\). The squared Hermitian norm of its surface gradient is
\[
 |P_Ye|^2+(\alpha/\rho)^2|P_Y n|^2\ \ge\ 3/4,
\]
since \(e,n\) are orthonormal and the wall has codimension one. The complex tangent vector \(\overline{\nabla_\Gamma\varphi}/|\nabla_\Gamma\varphi|^2\) differentiates \(e^{\rho\varphi}\) to \(\rho e^{\rho\varphi}\). Its surface derivatives of every fixed order are bounded uniformly in \(e,n,\rho\). Integrating by parts on the compact boundary without boundary terms gives, for every nonnegative integer \(N\),
\[
 e^{-h\alpha}|F(Z(\xi))|\le C_{N,D,k}(1+\rho)^{-N}.
 \tag{12}
\]
Smoothness of the true conormal follows from smooth Dirichlet boundary regularity. This argument keeps that conormal on the whole wall. Estimate (12) proves \(b_F(n)\le h\) and absolute convergence of every differentiated integral at \(t=h\), with the upper limits asserted. At any \(t>b_F(n)\) one can reserve an exponential margin between \(t\) and a lower height at which (8) converges. It controls every derivative and gives holomorphic extension for small complex displacements in \(y,t\). Equation (9) solves the Helmholtz equation termwise.

If \(b_F(n)<h\), this extension agrees with the physical field above \(h\). It agrees throughout a sufficiently small connected fluid-side neighborhood of the contact by analytic continuation. Conversely, suppose the support point \(x\) is unique and a local continuation exists there. Choose a small coordinate neighborhood of \(x\) on which it agrees with \(s_D\) after subtracting \(p_d\), and a smaller ball about \(x\) contained in that neighborhood. The portion of \(\overline D\) outside the smaller ball is a compact set \(K\) of height strictly below \(h\), by uniqueness. The continued scattered field and the exterior scattered field glue on \(\mathbb R^3\setminus K\). Multiply by a smooth cutoff equal to zero near \(K\) and one outside a bounded neighborhood of \(K\) lying below \(h-\epsilon\), for some \(\epsilon>0\). The resulting global smooth outgoing field has the original far field and its Helmholtz right-hand side is smooth, compactly supported below \(h-\epsilon\). Green's volume formula bounds the absolute value of its complex far field by \(C e^{(h-\epsilon)\alpha}\). Thus (8) gives \(b_F(n)<h\). The cutoff proves an assertion about continuation of the given field; its volume source supplies no sound-soft obstacle.

For completeness, the exceptional directions can be discarded independently of the choice of representative. Differentiability of the Lipschitz support function gives a unique support point as in Proposition 6. The smooth Gauss map sends its critical points into a set of area zero. In compact coordinate charts subdivide into squares of side \(r\) and keep those meeting its critical set. Taylor expansion at a critical point puts the image of each such square within \(O(r^2)\) of a segment of length \(O(r)\), because the derivative there has rank at most one. There are \(O(r^{-2})\) squares, so the total image area tends to zero. At every surviving support point the second fundamental form is definite because a supporting graph has a local maximum and its Hessian is nonsingular. The set \(\{q=0\}\) on a physical wall has area zero. Otherwise at a density-one zero the smooth function \(q\) would have zero Taylor series: a first nonzero homogeneous term would exclude a cone of positive density from the zero set. In flattened normal coordinates the zero Dirichlet jet and this zero conormal jet, followed by the Helmholtz equation solved for the second normal derivative and its successive derivatives, make the entire one-sided jet of \(U_D\) zero. This contradicts the finite boundary order established in Proposition 6 and supplied reference 17. The smooth Gauss map takes a surface null set to a null set. Take the finite union of exceptions using Proposition 6.

In orthonormal tangent coordinates write the upper wall locally as \(t=g(y)\), where \(\nabla g=0\) and \(-D^2g\) is positive definite at the contact. Differentiating \(U_D(y,g(y))=0\) twice yields (11) with \(Q^{-1}D_y^2V=-D^2 g\). The assertion at \(t=h\) follows from the actual one-sided jets. At any open-half-space root of (11), freeze \(Q\) at its value at the root and put \(J=\operatorname{Re}(\overline Q V)\). At this root \(J_t=|Q|^2\), \(\nabla_yJ=0\), and \(D_y^2J\) is positive definite. The real map \((J,J_{y_1},J_{y_2})\) has invertible derivative there. This isolates every root of the complex tests, giving countability by second countability of the half-space. The analytic implicit function theorem applied to \(J=0\) determines a unique real analytic graph. At an actual cap the zero sheet coincides with that graph on a smaller neighborhood. Its physical conormal is the normal derivative of (9).

In particular, a nonanalytic wall germ at a regular unique supporting point forces \(h=b_F(n)\). If this happens for two members on the same positive-area set of directions, Proposition 6 identifies them. More generally one can form, from the given \(F\), the candidate heights in (11) together with the finite endpoint, if any. If this list contains just one height for a positive-area set of \(n\), all physical representatives coincide. In a strict support gap the higher body necessarily contributes an analytic cap to the list. Isolated roots at different heights can coexist in this test. The earlier half-space probe (history blob 3463a83f0239997eb4cd9544a4ebb8284a69a7ef) realizes an entire upper spherical cap with the true incident plane and a smooth active source supported strictly below the cap. Its lower source is obtained by cutting off the continued physical field of a ball near its center. This explains precisely why local cap data alone do not establish that the lower source is a second whole-wall Dirichlet source.

# Corollary 8a. At most one physical obstacle can attain the continuation height in any direction

## statement

There is a nonempty compact convex set \(K_F\) determined by the measured datum such that \(b_F(n)=h_{K_F}(n)\) for every \(n\). If distinct obstacles \(D_1,D_2\) have this datum, then
\[
 K_F\Subset\operatorname{int}\operatorname{conv}(\overline D_1\cup\overline D_2).
 \tag{14}
\]
In particular there is an \(\epsilon>0\) for this pair such that
\[
 b_F(n)+\epsilon\le\max\{h_{D_1}(n),h_{D_2}(n)\}\quad(n\in S^2).
\]
For each \(n\) at most one obstacle in the entire fiber can have support height \(b_F(n)\). In particular, two equal-data obstacles coincide if both have a unique regular, nonanalytic supporting wall germ in even one common direction. Here regular means that the conormal is nonzero.

## proof

Call a compact convex set \(K\) a carrier if the measured outgoing germ near infinity extends as a single-valued Helmholtz solution on \(\mathbb R^3\setminus K\). Every physical convex hull is a carrier. The germ is prescribed by the full complex far field, by outgoing uniqueness outside a ball. For two carriers \(K,L\), the complement of \(K\cup L\) is connected. Indeed, at any point \(x\) of this complement use outward separating vectors from the nearest points of \(K,L\) to \(x\). A ray through \(x\) perpendicular to both vectors stays strictly in each separating half-space and reaches the common exterior of a large ball. The fields therefore agree on overlaps. They glue to the complement of the intersection \(K_F\) of all carriers. This intersection is compact and convex. If it were empty the scattered field would be entire and outgoing, hence zero. Its physical total would be \(p_d\), which cannot vanish on the obstacle. Thus \(K_F\) is nonempty and is itself a carrier.

A cutoff supported away from \(K_F\), equal to one outside its \(\eta\)-neighborhood, gives a smooth global outgoing field with the same far field and a smooth volume source within that neighborhood. Consequently \(b_F(n)\le h_{K_F}(n)+\eta\) for all \(\eta>0\). Conversely fix \(s>b_F(n)\). Glue (9), with the incident plane subtracted, on \(\{x\cdot n>s\}\) to the field outside any one physical hull \(K_0\). The overlap is connected: from a point of the overlap a horizontal ray perpendicular to its separating vector from \(K_0\) stays in the half-space and reaches the outer region. Paths there can be joined outside a large ball in the upper half-space. The remaining compact convex set \(K_0\cap\{x\cdot n\le s\}\) is a carrier. Thus \(h_{K_F}(n)\le s\). These inequalities prove (8) equals \(h_{K_F}(n)\) and in particular is finite.

Put \(K=\operatorname{conv}(\overline D_1\cup\overline D_2)\). No \(x\in\partial K\) can lie in both material closures. Otherwise a supporting plane to \(K\) there would touch both smooth walls at \(x\), which Proposition 6 excludes for a distinct pair. Hence at every \(x\in\partial K\) at least one actual field gives a local Helmholtz continuation from outside \(K\). These continuations glue on a collar of the whole convex boundary, even at a nonsmooth face of \(K\). To see this take \(c\in\operatorname{int}K\) and use radial coordinates \(c+s(z-c)\), \(z\in\partial K\). Radial projection is a homeomorphism in a neighborhood of \(s=1\). Take a finite cover by open boundary patches so that each patch times \(1-\delta<s<1+\delta\) lies in one local continuation neighborhood, for a common \(\delta>0\). Patches can be made smaller before choosing \(\delta\) by compactness. On an overlap every connected component of the radial product reaches \(s>1\), where both fields equal the original outgoing germ. Unique continuation gives agreement there. Thus a smaller homothetic copy of \(K\) centered at \(c\) is a carrier. It lies in the interior of \(K\), which proves (14). This gluing uses the exterior of the convex hull and the two real physical fields locally; it needs no field equality on any hidden common-fluid component.

If a wall germ at its unique supporting point is nonanalytic and its conormal is nonzero, (10) and the analytic implicit function theorem force \(h_D(n)=b_F(n)\). Two distinct representatives with this property in the same direction would violate (14). A sphere illustrates the limitation for analytic bodies: the continued outgoing field can be supported, in the carrier sense, much further inside than its physical wall. For comparison, Definition 2 of Kusiak and Sylvester defines the convex scattering support to be the intersection of the convex hulls of supports of all compact sources with the prescribed far field. The proof here constructs the needed continuations and cutoffs directly. An equivalent compact source need not be a physical conormal. [Kusiak–Sylvester, *The Scattering Support*, paper_id 10.1002/cpa.3038, Definition 2](https://doi.org/10.1002/cpa.3038).

# Corollary 8b. A uniqueness test using only the measured field in one half-space

## statement

For a direction \(n\), compute \(H=\{x:x\cdot n>b_F(n)\}\) and the field \(V\) of (9) on \(H\). Let \(m_F(n)\) be the number, possibly infinite, of bounded connected components of \(\{V\ne0\}\cap H\). If \(m_F(n)=0\) for even one direction, the attainable physical far field \(F\) determines the obstacle uniquely. More generally,
\[
 |\mathscr D(F)|\le m_F(n)+1\quad\text{for almost every }n.
\]
The extra one may be omitted in any direction covered by this bound if the endpoint decay (12) fails with \(h=b_F(n)\).

There is also a test on \(O=\mathbb R^3\setminus K_F\). Add \(p_d\) to the single-valued outgoing continuation on \(O\), and let \(N\) count its bounded nonzero components there. If \(N<\infty\), then \(|\mathscr D(F)|\le2^N\). If \(K_F\) has empty interior, or has a point with two distinct nonparallel supporting normals, the bound improves to \(2^N-1\). In particular a single bounded nonzero component suffices for uniqueness in either of these last two cases. This count uses only the measured field and its continuation.

## proof

For a physical representative \(D\) let \(E_D^H\) be the unbounded component of \(G_D\cap H\). Outside a sufficiently large ball the portion of \(H\) is connected, lies in \(E_D^H\), and \(V\) equals the physical total field there. Indeed the field agrees above every source point and then throughout \(E_D^H\) by continuation. In the exterior of a sufficiently large ball \(|s_D|<1\), whereas \(|p_d|=1\). Thus there is exactly one spatially unbounded nonzero component in \(H\). The boundary of \(E_D^H\) relative to \(H\) lies in \(\partial D\), and \(V=0\) there by the physical trace. A nonzero component in \(H\) meeting \(D\) cannot enter \(E_D^H\) and is bounded.

If \(h_D(n)>b_F(n)\), the open set \(D\cap H\) contains a point where \(V\ne0\), since \(V\) is analytic and nontrivial in the connected half-space. There must then be a bounded nonzero component. Consequently \(m_F(n)=0\) forces all representatives to attain \(b_F(n)\). Corollary 8a admits at most one such representative.

At a regular unique support \(x\) of height \(h>b_F(n)\) in Proposition 8, the continued \(V\) vanishes on the local wall and its normal derivative is nonzero. Below that wall there is a small connected inward collar of nonzero values approaching \(x\): divide \(V\) in these coordinates by the signed normal distance and use continuity and its nonzero value at contact. Its nonzero component \(O\) is bounded by the previous paragraph. It cannot meet \(\{x\cdot n>h\}\), which is contained in \(E_D^H\). Therefore \(\sup_{z\in O}z\cdot n=h\). Almost everywhere the distinct representatives have different support heights by Proposition 6. Each height above \(b_F(n)\) thus selects a different bounded component, and Corollary 8a permits at most one endpoint representative. Estimate (12) gives the last assertion.

For the global count work in \(O=\mathbb R^3\setminus K_F\). To each representative assign the nonzero components included in the unbounded component \(E_D^O\) of \(O\cap G_D\). There is one unbounded nonzero component and it is always included. As above the relative boundary of \(E_D^O\) in \(O\) is a zero set of the continued field, so every nonzero component meeting \(E_D^O\) is included in full. Their union is dense in \(E_D^O\), since the field is analytic and nontrivial. The interior in \(O\) of the closure of that union equals \(E_D^O\): at each relative boundary point of \(E_D^O\), the open material side of a smooth wall excludes that point from the interior of the closure. The recorded subset therefore recovers \(E_D^O\). If this set is proper in connected \(O\), two candidates with the same set have a common exposed wall patch on its relative boundary, accessible through \(E_D^O\). Proposition 6 identifies the candidates. If \(E_D^O=O\), then \(\overline D\subset K_F\); since \(K_F\subset\operatorname{conv}(\overline D)\), its convex hull equals \(K_F\), which also identifies at most one candidate. This proves the subset count. The latter choice is impossible if \(K_F\) has empty interior. It is also impossible at a point with two nonparallel supporting normals: express that point as a convex combination of material closure points. Every point with positive coefficient must lie in both supporting planes, which would give two distinct outer normals at a smooth physical wall. Thus in these cases the choice including every bounded component is unavailable. The continued field may be singular on \(K_F\); the argument asserts no general finiteness of \(N\).

# Proposition 9. The subleading complex angular growth for a ball

## statement

Let the actual obstacle be a ball of radius \(a>0\) centered at \(c\). For any real unit \(v\perp d\), put \(Z_\pm(z)=zd\pm i\sqrt{z^2-1}\,v\), \(z>1\). Then
\[
 \log |F(Z_\pm(z))|
 =\pm k\sqrt{z^2-1}\,v\cdot c+\sqrt{2}\,ka\sqrt z+O_{k,a}(\log z)
 \quad (z\longrightarrow+\infty).
 \tag{13}
\]
The geometric mean of the two moduli recovers the radius from the coefficient of \(\sqrt z\), for any center.

## proof

First set \(c=0\), \(t=ka\). Separation in spherical harmonics for the given plane gives
\[
 F(Z)=\frac{4\pi}{k}\sum_{\ell\ge0}(2\ell+1)
         \frac{i j_\ell(t)}{h_\ell^{(1)}(t)}P_\ell(d\cdot Z).
\]
Indeed the incident coefficient is \((2\ell+1)i^\ell j_\ell(kr)\). One cancels its boundary value with the outgoing \(h_\ell^{(1)}(kr)\) and uses its asymptote \((-i)^{\ell+1}e^{ikr}/(kr)\). At fixed \(t>0\) the large-degree leading terms are
\[
 j_\ell(t)=\frac{t^\ell}{(2\ell+1)!!}(1+O_t(1/\ell)),\qquad
 y_\ell(t)=-\frac{(2\ell-1)!!}{t^{\ell+1}}(1+O_t(1/\ell)).
\]
These follow by taking the first terms of the defining series of \(J_{\ell+1/2}\) and \(J_{-\ell-1/2}\) and the half-integer relation for \(y_\ell\). For the negative order the absolute ratio at series index \(m\ge1\) is \(t^2/(4m|m-\ell-1/2|)\le t^2/(2\ell)\). The positive order has the same \(O_t(1/\ell)\) bound. For large \(\ell\), \(j_\ell>0\), \(y_\ell<0\), and the negative real part of \(i j_\ell/(j_\ell+i y_\ell)\) is comparable to its modulus. Both are comparable, with constants depending only on \(t\), to \(t^{2\ell+1}/[(2\ell+1)!!(2\ell-1)!!]\). By Stirling's formula the double-factorial product is asymptotic to \(2\cdot4^\ell(\ell!)^2/\pi\).

For \(z>1\) put \(w=z+\sqrt{z^2-1}\). The integral representation \(P_\ell(z)=\pi^{-1}\int_0^\pi(z+\sqrt{z^2-1}\cos u)^\ell\,du\) follows by summing its geometric-series generating function. Its integrand is positive and bounded by \(w^\ell\). On \(0\le u\le1/\sqrt\ell\) the integrand is at least \(w^\ell(1-1/(2\ell))^\ell\). Thus \(c_0w^\ell/\sqrt\ell\le P_\ell(z)\le w^\ell\) for \(\ell\ge1\) with an absolute \(c_0>0\). The large-degree negative real terms add with one sign. Apart from factors polynomial in \(\ell\), their magnitudes are \(u^\ell/(\ell!)^2\) with \(u=t^2w/4\).

The upper sum is bounded by a polynomial in \(1+\sqrt u\) times \(e^{2\sqrt u}\), as follows by separating the two exponential series for \(e^{\sqrt u}\); the factor \(\ell\) can be bounded by weighting one series by its index. The single term \(\ell=\lfloor\sqrt u\rfloor\) supplies a lower bound \(e^{2\sqrt u-O(\log(2+u))}\) by Stirling. The finitely many low-degree terms contribute only a polynomial in \(z\), so they cannot cancel that lower bound. This proves \(\log|F|=t\sqrt w+O_{k,a}(\log z)\). Translating the ball multiplies its far field by \(e^{ik(d-Z)\cdot c}\). Taking moduli gives (13). The sign used for the lower bound came from the actual radial coefficients of the ball. General smooth walls have no such coefficient sign in this calculation.

The same ball tests Corollary 8b. Its outgoing spherical series continues to every positive distance from the center \(c\). On a fixed annulus the coefficient of the outgoing radial mode, multiplied by \(h_\ell^{(1)}(kr)\), is bounded by a polynomial in \(\ell\) times \(C^\ell/\ell!\), by the large-degree estimates just proved. The series is a locally convergent Helmholtz solution there. Thus \(\{c\}\) is a carrier and the nonempty \(K_F\) equals \(\{c\}\). Its height lies strictly below the ball's supporting height in every direction, so each upper half-space in Corollary 8b contains a bounded nonzero component. The empty-component criterion therefore fails in every direction for these analytic obstacles.

# Proposition 10. A complex zero of every physical far field and a limit on cap filtering

## statement

For every individual obstacle in the original problem, its measured \(F\) has a zero \(Z_0\) on the complex quadric \(\mathcal Q=\{Z\in\mathbb C^3:Z\cdot Z=1\}\). Fix one such zero and any point of the physical wall with \(q\ne0\). For every sufficiently small surface disk \(A\) centered there, the far field
\[
 F_A(Z)=-\int_A e^{-ik Z\cdot y}q(y)\,dS_y
\]
is nonzero at \(Z_0\). Angular polynomial multiples \(P(ik\theta)F(\theta)\) with \(P(ikd)=0\) can approximate \(F_A\) in \(L^2(S^2)\). In every such approximating sequence the outgoing fields \(P(\partial)U_D\) have norms tending to infinity in \(L^2\) of each fixed spherical annulus surrounding the obstacle. This conclusion applies to small disks in an exposed physical face. The integral over a specified entire face could still cancel at \(Z_0\).

## proof

Suppose first that \(F\) has no zero on \(\mathcal Q\). The quadric is simply connected: writing \(Z=x+iy\), its equations are \(x\cdot y=0\) and \(|x|^2=1+|y|^2\). The map \(Z\mapsto(x/|x|,y)\) identifies it with the real tangent bundle of \(S^2\), which retracts to \(S^2\). Thus the holomorphic \(F\) has a single-valued holomorphic logarithm \(g\), obtained by integrating \(dF/F\). The full physical surface integral bounds \(\operatorname{Re}g(Z)\le C+kR|\operatorname{Im}Z|\) when \(D\subset B_R\).

At any real unit \(\theta\) choose a real orthonormal tangent frame \(e_1,e_2\). Both lines \(\theta+w(e_1\pm i e_2)\), \(w\in\mathbb C\), lie on \(\mathcal Q\). On each line \(g\) is affine in \(w\). Indeed for an entire function with real part bounded above by \(C(1+|w|)\), its real part on the radius-\(R\) circle has mean equal to its value at zero. Its absolute integral mean is therefore \(O(1+R)\). The Fourier coefficients of the real part give bounds \(O((1+R)R^{-m})\) on Taylor coefficients of orders \(m\ge1\). Let \(R\to\infty\) for \(m\ge2\).

It follows that the spherical Hessian of \(g|_{S^2}\) vanishes on both complex null tangent directions as a quadratic form. The normal acceleration term for such a tangent direction is zero since its bilinear squared length is zero. Thus \(\operatorname{Hess}_{S^2}g=\lambda\,g_{S^2}\), where \(g_{S^2}\) here denotes the round metric. Taking its divergence, using the unit sphere's Ricci tensor \(g_{S^2}\) and \(\Delta_{S^2}g=2\lambda\), gives \(d\lambda=-dg\). Subtract a constant to obtain a function \(g_0\) with \(\operatorname{Hess}g_0=-g_0 g_{S^2}\). In the ambient \(\mathbb C^3\), \(g_0(\theta)\theta+\nabla_{S^2} g_0(\theta)\) has zero derivative along every tangent, hence is a constant vector. Therefore \(g=c+a\cdot\theta\), and analyticity gives this formula on \(\mathcal Q\).

Write \(C=e^c\ne0\), \(z=ia/k\), so \(F(\theta)=C e^{-ik\theta\cdot z}\). Outside a large ball the unique outgoing field with this far field is \(C e^{ikR_x}/(4\pi R_x)\), \(R_x^2=(x-z)\cdot(x-z)\), with the branch \(R_{r\theta}=r-\theta\cdot z+O(r^{-1})\). The formula solves Helmholtz there by differentiation and has the required outgoing asymptote. We show that it cannot cancel the incident plane on a wall patch. This step extends the axial complex-source calculation in history blob 172b78bcfebc15ae7c4f0528c8f5b641f1faf441.

Put \(b=\operatorname{Im}z\) and \(y=x-\operatorname{Re}z\). The real branch set is a point if \(b=0\), and the circle \(|y|=|b|,\ b\cdot y=0\) otherwise. Take a small physical wall patch disjoint from this set. An exterior path from infinity to its fluid collar can avoid the set, by a small path perturbation in the open connected exterior (a smooth curve in three dimensions has codimension two). Continue the square root along that path and then in a ball at the patch. Unique continuation identifies the resulting branch with the physical scattered field in the fluid collar. The total field must vanish at the patch.

Write \(R_x=u+iv\). Locally on the patch the amplitude and phase equations, for constants \(A=|C|/(4\pi)>0\) and \(c_2\in\mathbb R\), give
\[
 T=u^2+v^2=A^2e^{-2kv},\qquad
 b\cdot y=-uv,\qquad |y|^2=u^2-v^2+|b|^2,\qquad
 k d\cdot y=ku-\arg(u+iv)+c_2.
 \tag{15}
\]
If \(d,b\) are linearly independent, a fixed \(R_x\) gives at most two possible \(y\), by intersecting two independent planes with a sphere. But \(R_x\) takes values in the real curve defined by the first equation in (15). Except at the possible isolated critical value \(u=0,v=-1/k\), its rank on a surface is at most one. If it varies at all on the patch there is a smaller patch of rank one with a one-dimensional level set, a contradiction. A locally constant value also contradicts the finite fibers. If \(b=0\), \(|y|=A\) and \(d\cdot y\) is locally constant, so there is at most a circle of zeros.

It remains to take \(b=b_0d\), \(b_0\ne0\). Then \(k(1+v/b_0)u-\arg(u+iv)\) is constant. On a nonconstant interval in \(v\) with \(u\ne0\), the amplitude equation gives \(u'=(-kT-v)/u\) and \((\arg R_x)'=(1+kv)/u\). Differentiation of the constant expression gives
\[
 [k-k^2(b_0+v)] A^2 e^{-2kv}-2k v(v+b_0)-b_0=0.
\]
This real analytic function cannot vanish on an interval, as seen by letting \(v\to+\infty\). The locus with \(u=0\) gives only discrete \(v\) from (15), and a constant \(v\) gives only discrete \(u\). Thus on a smaller patch \(R_x\) would be fixed. Now \(|y|^2\) and \(d\cdot y\) are fixed, which again allows at most a circle. All possibilities contradict a two-dimensional wall patch. This proves the existence of \(Z_0\).

At a point where \(q\ne0\) the complex integrand for \(F_A(Z_0)\) stays in a fixed open half-plane on a sufficiently small disk after multiplying by a constant phase, so its integral is nonzero. The real analytic \(F\) is nontrivial on \(S^2\), hence nonzero almost everywhere. The weight \((1-\theta\cdot d)F(\theta)\) also has this property. Its polynomial multiples are dense in \(L^2(S^2)\): a function orthogonal to them has its product with the conjugate weight orthogonal to all spherical polynomials, hence zero. These multiples have the stated form with \(P(ikd)=0\).

For the norm assertion fix radii enclosing \(D\), and a smooth radial cutoff \(\chi\) that is zero inside the annulus and one outside it, with derivatives supported strictly in the annulus. For an outgoing solution \(w\) smooth there and beyond, applying the volume source formula to \(\chi w\) and integrating by parts gives
\[
 F_w(Z)=\int_{\mathrm{annulus}}w(x)e^{-ikZ\cdot x}
                  [\Delta\chi(x)-2ik Z\cdot\nabla\chi(x)]\,dx .
\]
If a subsequence had bounded \(L^2\) norms there, a further subsequence would converge weakly on the annulus. The displayed pairing gives pointwise convergence on the complex quadric to a holomorphic function, with uniform bounds on every compact subset. The assumed \(L^2(S^2)\) convergence and uniqueness of holomorphic continuation identify this limit with \(F_A\). For \(w=P(\partial)U_D\) the incident term is annihilated, and outgoing differentiation multiplies its far field by \(P(ikZ)\). Every member of the sequence vanishes at \(Z_0\). This would force \(F_A(Z_0)=0\), a contradiction.

# Proposition 11. A one-obstacle source and eigenvalue test

## statement

For any original obstacle \(D\) with actual conormal \(q\), define
\[
 M_D(x)=\int_{\partial D}\frac{|q(y)|}{4\pi|x-y|}\,dS_y,\qquad
 \Omega_D=\{x\in G_D:M_D(x)>1\}.
\]
This is a bounded exterior open set. If a same-data competitor has any material outside \(\overline D\), then \(\lambda_2(\Omega_D)\le k^2\). If a distinct competitor is contained in \(D\), then \(\lambda_2(D)\le k^2\). The eigenvalues are those of the real Dirichlet energy on \(H_0^1\), counted with multiplicity, with value \(+\infty\) if the form space has dimension less than two. Thus \(\min\{\lambda_2(D),\lambda_2(\Omega_D)\}>k^2\) is a sufficient test for uniqueness against all original competitors. A known physical ball of radius \(a\) with \(ka>4\pi\) fails the exterior inequality in this test.

## proof

The potential is continuous everywhere, harmonic off the wall, positive, and tends to zero at infinity. Continuity at the wall follows by estimating the integral of \(1/|x-y|\) over a surface disk of radius \(\delta\) by \(C\delta\) in smooth wall charts. Also \(-\Delta M_D=|q|\,dS_{\partial D}\ge0\). For a competitor \(D'\) let \(E\) be the unbounded common exterior and \(K=\mathbb R^3\setminus E\). On \(\partial E\) the true single layer \(S_D^+q\) equals \(p_d\). Indeed at an own-wall point this holds by the sound-soft condition. At a point of the other wall that lies in \(G_D\), take limits of the equal fields from \(E\). Every point of \(\partial E\) lies on at least one wall, and the single layer is continuous there. Hence \(M_D\ge1\) on \(\partial E\), and the minimum principle for the continuous superharmonic \(M_D\) gives \(M_D\ge1\) on all of \(K\).

Suppose \(D'\) has material in \(G_D\). The open set \(G_D\setminus\overline E\) has a nonempty component \(C\), and \(C\subset K\). The potential is harmonic there. If it equaled one at an interior point, it would be identically one on \(C\), hence on connected \(G_D\), contrary to decay. Thus \(C\subset\Omega_D\). As in Lemma 1 the actual \(U_D|_C\) belongs to \(H_0^1(C)\) and solves the Helmholtz equation. Its two real components are linearly independent on \(C\): a vanishing fixed real combination would continue throughout \(G_D\), whereas along \(x=sd\) the leading term is a nontrivial sine or cosine and the scattered field tends to zero. The two-dimensional real span, extended by zero into \(\Omega_D\), has Rayleigh quotient \(k^2\) on each nonzero vector. This proves the first inequality. If \(D'\subsetneq D\) then \(E=G_D\). Interchanging the two obstacles places the same two-dimensional test space inside \(D\setminus\overline{D'}\), and yields the second inequality. Regular openness ensures that a competitor with no material in \(G_D\) is contained in \(D\).

There is an elementary lower bound on the mass of every original conormal. Any planar convex disk \(P\Subset D\) perpendicular to \(d\) satisfies
\[
 \int_{\partial D}|q|\,dS\ \ge\ k\,|P|.
 \tag{16}
\]
The zero extension of \(U_D\) gives \(S_D^+q=p_d\) throughout \(D\). The plane wave is constant on \(P\). For every \(y\), integrate \(\Phi^+(x-y)\) over \(P\) in planar polar coordinates centered at the orthogonal projection of \(y\). Each ray intersects \(P\) in an interval, possibly empty. With \(\rho\) the planar radius and \(r=|x-y|\), \(\rho\,d\rho/r=dr\), so the radial integral of \(e^{ikr}\) has modulus at most \(2/k\). The factor \(1/(4\pi)\) and integration over angle give \(\big|\int_P\Phi^+(x-y)\,dA_x\big|\le1/k\). Integrating \(S_D^+q=p_d\) on \(P\) proves (16).

For a ball, increasing central disks to radius \(a\) gives \(\|q\|_1\ge k\pi a^2\). For \(a<|x|<2a\) about its center one has \(M_D(x)\ge ka/12\), by bounding every denominator by \(4\pi(3a)\). If \(ka>4\pi\), the entire shell lies in \(\Omega_D\). It contains two disjoint balls of radius \(a/4\) centered at opposite points of radius \(3a/2\). Each has a Dirichlet test function of quotient \((4\pi/a)^2<k^2\), from the radial sine solution. Their disjoint supports give \(\lambda_2(\Omega_D)<k^2\). The absolute value in the Newtonian majorant has discarded enough phase information to prevent a universal eigenvalue proof, even for a smooth analytic physical wall.

# A finite-observation construction on the fixed torus

## statement

The following is a research deduction from the component estimates in the proof of reference 30. The uniform parameter-family estimate used below is stated explicitly to distinguish this extension from the historical return on be009316fe50f7a8.

Use the fixed smooth outer torus \(B\), inner toroidal housing \(C\Subset B\), material gap \(\delta\), and fixed complex observation collar from reference 30. Prescribe any finite list of observation directions, including either pole if desired, and any finite list of sites on \(\partial B\). Subject to the finite-family transfer estimate below, there are legal inner obstacles \(D_\tau\subset\overline C\) with the prescribed coefficient-one incident plane such that

* \(F_{D_\tau}=F_B\) at all selected directions and \(U_{D_\tau}=0\) at all selected wall sites, exactly.
* The full far-field discrepancy and the full collar discrepancy tend uniformly to zero as \(\tau\downarrow0\).
* For one further wall point \(x_*\), the actual field is nonzero on an entire fixed normal segment through \(x_*\). Every outer obstacle between two sufficiently close fixed inward and outward offsets of \(B\) meets this segment on its boundary and fails to match \(D_\tau\) in full far field.

All channel lists are finite at each \(\tau\). Their sizes, curvature bounds and inverse estimates may depend on the finite observations and on \(\tau\).

## proof

Write \(W\) for the continued actual field of \(B\), \(V=U_C\), \(P\) for the full outgoing exterior Dirichlet Poisson map of \(C\), and \(g=W|_{\partial C}\). Thus \(W=V+Pg\) on \(G_C\). Write \(u^\infty=F_u/(4\pi)\) for the ordinary far field of an outgoing field. Let \(Y\) denote the maximum of the supremum norm on the fixed complex collar and the FF4 supremum on the real observation sphere. All profiles used as variations below are outgoing fields on \(G_C\). The sole incident field of every physical design is \(p_d\).

Here is the finite-family transfer estimate used in the deduction. Given a fixed finite set of routes and fixed unit cavity directions \(\xi_j\), let their positive row strengths vary continuously on a compact set bounded away from zero. The limiting outgoing columns are \(H^m=\sum_j P_{y_j} r_j^T\), \(r_j=\lambda_j\xi_j\), with ordinary far-field columns \(F^m\); write \(G^m=(F^m)^*F^m\), \(b_j^m=4\pi F_j^m(-d)\), in the latter formula indexing columns. With \(c_0=(1,i,0)^T\) use
\[
 \rho_m=-\frac{\operatorname{Im}(c_0^*b^m)}{k c_0^*G^m c_0}.
\]
If the Gram, rank and positivity margins in source equations (8.1)–(8.3) hold uniformly, the required transfer is
\[
 U_{D_h}=V+H^m(\rho_m c_0)+o_Y(1)
 \tag{17}
\]
uniformly in this compact family as \(h\downarrow0\), with continuous actual fields in its parameters at fixed positive \(h\). The geometry and the compact parameter box in this statement are fixed before taking \(h\downarrow0\).

The proof adaptation for (17) uses the real channel radii \(\ell_jh(1+\beta_jh)\) and the logarithmic weight formula (3.4) of reference 30. At a fixed list the \(\beta_j\) range over a compact box. The complementary inverse argument and the six-variable contraction (4.5) apply to the bounded real symmetric target supplied by (8.3); their compactness arguments allow convergent subsequences of \(\beta\) in this fixed box. Formula (7.3) explicitly gives the aperture limits uniformly on such a box. The Cauchy estimate (7.4) transfers them to the same real root \(u_h=O(h^3)\), with \(O(h)\) error after division by the aperture scale. The Poisson bound (8.6), full Gram and load formula (5.2), and the inverse bound (8.7) then give (17), including the background estimate in (8.8). For each positive fixed \(h\) all radii remain positive, the rounded level surface has nonvanishing defining gradient, and the compact parameter variations give continuous smooth boundary charts locally. Continuity of the fixed-domain exterior inverse and of the contraction root gives the stated continuity. This is the extra uniformity needed here. It gives no uniformity as the route list grows.

Choose \(x_*\) distinct from the selected sites with \(q_B(x_*)\ne0\); the conormal cannot vanish on an open wall patch. On outgoing profiles define the complex-linear functional
\[
 L(v)=\int_{\partial B}\overline{q_B}\,v\,dS.
\]
Writing \(w=v|_{\partial C}\), Green's identity on \(B\setminus\overline C\) applied to \(W+v\) and then subtracting the identities for \(W\) and the outgoing \(v\) gives
\[
 \operatorname{Im}\int_{\partial C}\overline w\,q_C\,dS+
 2k\operatorname{Re}\langle(Pg)^\infty,v^\infty\rangle
 =\operatorname{Im}\int_{\partial B}\overline v\,q_B\,dS .
\]
For \(L(v)=0\), the continuum counterpart of \(\rho_m\) for the perturbed trace \(g+w\) consequently differs from one by
\(-\|v^\infty\|_2^2/\|(Pg+v)^\infty\|_2^2\). The denominator at \(v=0\) is positive by reference 30, equation (2.1). The passive rescaling therefore costs second order for these profiles.

Finite complex sums of monopoles \(\Phi^+(\cdot-y)\), \(y\in C\), can prescribe the selected wall values, the value at \(x_*\), the selected far-field values, and \(L\), independently. Indeed, as a function of \(y\in C\), the last functional on a monopole is
\[
 e^{-ikd\cdot y}-\frac{ik}{8\pi^2}\int_{S^2}\overline{F_B(\omega)}
                                      e^{-ik\omega\cdot y}\,d\omega .
\]
This follows from \(S_B^+q_B=p_d\) in \(B\) and the plane-wave integral for \(\Phi^+-\Phi^-\). A complex linear dependence would give an identity in \(y\) extending off all finitely many wall sites. The singularity at each site forces its coefficient to be zero. Fourier uniqueness for finite measures then separates the nonzero absolutely continuous density \(\overline{F_B}\) from the remaining finitely many direction atoms, including a possible atom at \(d\). Hence the moment and the remaining value coefficients all vanish. Finite-dimensional linear algebra proves the interpolation claim.

Choose \(v_j\) with \(L(v_j)=0\) that give unit coordinate vectors in the list of selected wall and FF4 values and vanish at \(x_*\). Choose \(v_0\) zero on the list with \(L(v_0)=0\) and \(v_0(x_*)=i q_B(x_*)\). For \(|a|\le\tau\) use \(v=\tau v_0+\sum_j a_jv_j\). Approximate the three real housing profiles \((\operatorname{Re}(g+w),\operatorname{Im}(g+w),f_3)\), with \(f_3\) as in reference 30, by a family of actual finite rows. Here the port locations, cavity directions and routes can all be fixed over the parameter ball. To see this, partition the housing into cells of diameter \(O(\tau^3)\); take one base row per cell to integrate the unperturbed profiles. Their directions can be made distinct and away from the two protected poles by total perturbation \(O(\tau^3)\). In each cell take four additional distinct port locations and four new directions close to the vertices of a regular tetrahedron. The \(3\times4\) matrix of directions has a bounded right inverse and a positive null vector bounded away from zero, uniformly for these choices. Represent the cell integral of \((\operatorname{Re}w,\operatorname{Im}w,0)\) by the right inverse and add a multiple of the null vector of size \(C\tau\) times the cell area. All four strengths are then positive and vary continuously in \(a\); their sum over all cells is \(O(\tau)\). All directions may be made pairwise distinct. This is a finite list of legitimate row vectors in (3.3)–(3.4). The Poisson kernel's Lipschitz bound in \(Y\) gives uniform column errors \(O(\tau^3)\) relative to the perturbed profiles. All original strict margins persist. The continuum rescaling calculation and (17), taking one sufficiently small \(h>0\) after this list is fixed, yield
\[
 U_{D(a)}=W+\tau v_0+\sum_j a_jv_j+O_Y(\tau^2)
\]
over the parameter ball. The finite-dimensional observation difference is \(a+O(\tau^2)\). It is continuous and has degree one at zero, by the straight-line homotopy on \(|a|=\tau\). Thus all selected complex differences vanish exactly for some \(a\).

On the normal line at \(x_*\) the physical field for this same design is
\[
 U_{D(a)}(x_*+s\nu)=q_B(x_*)[s+i\tau]+O(s^2+\tau|s|+\tau^2).
\]
Taylor expansion of \(W\) and the fixed smooth profiles gives the first two error terms; the last follows directly on the entire collar. For sufficiently small fixed \(b>0\), \(2b<\delta/4\), this is nonzero throughout \(|s|\le2b\) for small positive \(\tau\). Every legal \(E\) between the offsets of \(B\) by \(-b,+b\) strictly contains \(D(a)\) and its boundary crosses this segment. If the far fields agreed, \(U_{D(a)}\) would vanish on that whole boundary by exterior uniqueness. This contradiction proves the assertion. The escape segment also explains why exact agreement on increasingly fine finite observation sets cannot be promoted to a full original counterpair by this construction.

# Proposition 12. Complex zeros at a fixed height of an exposed wall

## statement

Let \(n\) be any unit vector, \(h=h_D(n)>b_F(n)\), and \(x+hn\) any supporting point of a physical representative, with \(x\in n^\perp\). In the two complex tangential coordinates let \(V_t(z)\) be the continuation of (9) at the real height \(t>b_F(n)\). For \(0<\rho<t-b_F(n)\) form the data set
\[
 E_{t,\rho}=\{y+iv:\ |v|=\rho,\quad V_t(y+iv)=V_t(y-iv)=0\},
 \qquad y,v\in n^\perp.
\]
At \(t=h\) this set is nonempty and compact. For every complex polynomial in the two tangential coordinates,
\[
 |P(x)|\ \le\ \max_{E_{h,\rho}} |P|.
 \tag{18}
\]
In particular, a putative supporting point must belong to the polynomial hull of the paired zeros at *each* offset radius. The conclusion includes supporting faces with several contact points and contacts with vanishing conormal.

## proof

On the closed imaginary disk of radius \(\rho\) the scattered term of (9) tends to zero uniformly as \(|y|\to\infty\). Indeed, its tangential Fourier multiplier is multiplied by \(e^{-\xi\cdot v}\). The strict margin \(\rho<t-b_F(n)\) gives a compact continuous family in \(L^1(d\xi)\), including the integrable grazing singularity. The Fourier transform tends to zero uniformly on that family, by approximation by a finite net. This works uniformly for \(t'\) in a sufficiently small closed interval about \(t\). The modulus of the incident plane is at least \(e^{-k\rho}\) there. Thus the common zeros of \(V_t(z)\) and \(V_t^\sharp(z)=\overline{V_t(\bar z)}\) in the closed subtube are compact.

Near a supporting point the continued field agrees with the actual field on its exterior side. One can reach this side locally from above the supporting plane. At a nearby wall point with nonzero conormal, a real part of a constant multiple of the continued field has nonzero normal derivative. Its real analytic zero graph coincides locally with the smooth wall, since the whole wall has zero trace. Both the field and its conjugate reflection vanish on the complexification of this graph by the power-series identity theorem in the two graph coordinates. Intersect the graph with the horizontal complex plane at the height of the point. The slice is defined by one holomorphic equation in two variables. At its zero it contains a complex curve germ, including when its real slice has an isolated point. This follows from local holomorphic preparation in one variable and parametrization of a branch. If the equation vanishes identically on the horizontal plane, the whole local slice works as well.

In the open tangential tube consider the union of positive-dimensional local components of the common zero set. This union is relatively closed, by local finiteness of analytic components. Every one of its points lies on a nonconstant holomorphic disk in the set. Maximize \(|P(z)|e^{\epsilon|z|^2}\) on its intersection with the closed subtube. A positive maximum cannot occur in the interior. On a disk through such a point the logarithm is subharmonic, and \(\epsilon |z|^2\) has strictly positive Laplacian wherever the derivative of the disk is nonzero. This contradicts the maximum principle, including at a ramification point. Taking \(P=1\) first proves that the offset boundary is met. Letting \(\epsilon\downarrow0\) proves (18) at the regular point. Regular wall points are dense on the patch by boundary Cauchy uniqueness. For a conormal-zero contact, take regular points tending to it and apply the inequality at their heights with the same \(n,\rho\). Compactness uniform in height and continuity of (9) put all limits of the maximizing zeros in \(E_{h,\rho}\). This proves the assertion at the original point.

# Proposition 13. Focal heights and the convex carrier of a curved tube

## statement

Let \(x_0\) be a supporting point in direction \(n\), and \(m\perp n\) a unit vector. Suppose a plane curve through \(x_0\) has infinite-order contact there with the physical wall. This means its composition with a local smooth defining function of the wall has all Taylor coefficients zero. An open arc on the wall suffices. The following conclusions use the convex carrier of Corollary 8a.

* For \(z(u)=c+A\cos u\,n+B\sin u\,m\), \(x_0=c+An\), and \(A>B>0\), one has \(h_{K_F}(n)\ge n\cdot c+\sqrt{A^2-B^2}\).
* For \(z(u)=x_0+u m-u^2n/(2R)\), \(R>0\), one has \(h_{K_F}(n)\ge n\cdot x_0-R/2\).
* For the circle \(A=B>0\), one has \(h_{K_F}(n)\ge n\cdot c\) whenever \(d\) has nonzero projection on \(\operatorname{span}(n,m)\).

Consequently, if the physical wall is the tube of constant positive radius \(A\) below the tubular radius of a smooth embedded closed space curve \(C\), then
\[
 \operatorname{conv}(C)\ \subseteq\ K_F\ \subseteq\
 \operatorname{conv}(\overline{D'})\qquad\text{for every representative }D'
 \text{ of the same datum}.
 \tag{19}
\]
The curve may be knotted. A nonplanar centerline gives a carrier with three-dimensional interior. No nesting, topology, or smooth variation is assumed of the competitor beyond the original CB conditions.

## proof

Suppose the relevant height bound fails strictly. The cutoff construction in Corollary 8a gives a compact smooth volume source supported in an arbitrarily small neighborhood of \(K_F\), below the asserted height. Its outgoing potential \(s\) represents the measured field near infinity. At \(x_0\) it is analytic and agrees from the exterior with the physical scattered field. In a local smooth wall chart \(p_d+s\) vanishes on the wall, hence is a smooth multiple of its defining function. The composition \((p_d+s)(z(u))\) is real analytic in \(u\) and flat at zero. It therefore vanishes as a holomorphic germ.

For the ellipse continue to \(u=\pm i\sigma\), \(\sigma\ge0\). Then
\[
 \Re z=c+A\cosh\sigma\,n,\qquad \Im z=\pm B\sinh\sigma\,m .
\]
For every source point \(y\), \(n\cdot(\Re z-y)>|\Im z|\), because
\(A\cosh\sigma-B\sinh\sigma\ge\sqrt{A^2-B^2}\).
Thus \((z-y)\cdot(z-y)\) has positive real part along both paths. Use its principal square root in the outgoing kernel. For large \(\sigma\) the real part of the squared distance is \((A^2-B^2)e^{2\sigma}/4+O(e^\sigma)\), and its imaginary part is \(O(e^\sigma)\), uniformly on the source. The roots have modulus bounded below by a positive multiple of \(e^\sigma\) and bounded imaginary parts. Consequently \(s(z)\to0\). On one of the two paths \(|p_d(z)|\ge1\), contradicting the continued zero identity. For the parabola use \(u=\pm i\sigma\). The inequality preventing a kernel singularity follows from \(\sigma^2/(2R)-\sigma\ge-R/2\). The roots now have modulus comparable to \(\sigma^2\) and imaginary parts \(O(1/\sigma)\) at infinity. The same contradiction follows.

For a circle the leading quadratic growth in the squared distance cancels. Choose a sufficiently small real \(u_0\), put \(r=\cos u_0\,n+\sin u_0\,m\), \(v=-\sin u_0\,n+\cos u_0\,m\), and arrange \(d\cdot v\ne0\). By the strict height gap, \((c-y)\cdot r\) is uniformly positive on the source. At \(u=u_0\pm i\sigma\) the squared distance is
\[
 |c-y|^2+A^2+2A\cosh\sigma\,(c-y)\cdot r
                 \ \pm 2iA\sinh\sigma\,(c-y)\cdot v .
\]
Its real part stays positive and grows at least as a positive multiple of \(e^\sigma\). The modulus of its root is \(O(e^{\sigma/2})\). Thus \(|s(z)|\le C\exp(Ce^{\sigma/2})\), whereas on one sign the modulus of the unit plane is \(\exp(kA|d\cdot v|\sinh\sigma)\). This proves the circular claim even when the first tangent at \(x_0\) annihilates \(d\).

For the tube choose \(n\cdot d\ne0\) and a point \(c\) maximizing \(n\cdot c\) on \(C\). Its tangent is perpendicular to \(n\). The outward point \(c+An\) supports the whole tube. Its normal section about the centerline contains the complete meridian circle, and the section plane contains \(n\), so \(d\) has a nonzero projection there. The circular bound yields \(h_{K_F}(n)\ge h_C(n)\). Continuity extends this to the remaining directions. The support inequalities give (19). Together with \(K_F\subseteq\operatorname{conv}(C)+\overline B_A(0)\), they place the carrier within Hausdorff distance \(A\) of the centerline hull.

There is a fixed-frequency consequence for approximation. If the fields of bodies in a common bounded region converge in \(L^2(S^2)\) in FF4 to this tube datum, while their material heights in one direction stay below \(h_C(n)-\eta\), \(\eta>0\), then the total variations of their physical conormal measures tend to infinity. Otherwise extract a weak-* convergent subsequence of those measures. Its angular Fourier transform at \(k\theta\), with the FF4 minus sign, is the limiting datum by bounded convergence. The convex hull of its support would be a carrier below \(h_C(n)-\eta\), contradicting (19). This requires a directional deficit relative to the centerline. Reference 35 concerns a different limit with stated volume and whole-collar hypotheses.

# Corollary 13a. Many apparent support heights in a singleton fiber

## statement

For every \(N\ge2\) and the prescribed \(k,d\), there exists a smooth legal body with a singleton FF4 fiber and an open set of normals \(n\) with the following property. For each such \(n\) there are at least \(N\) distinct heights above \(b_F(n)\) which pass the regular positive-curvature test (11) and every paired-zero test (18). Each height comes from a genuine spherical patch of the *same* physical wall. Only the largest of these \(N\) heights is its global support height in that direction.

## proof

Take equal balls of radius \(A\) with separated centers \(c_j\) in one horizontal plane. Join them in a chain by smooth material arms with rounded attachments below the top caps. The widths are positive, and a tree of such arms gives one connected smooth wall, connected material, and connected own exterior. Keep the horizontal support plane at height \(H\) and its only contacts at the \(N\) ball tops. On a lower wall patch apply only the existence consequence of the checked theorem in references 31–32. Its input is any original CB body, a nonempty specified patch, a graph disk compactly inside it, and any sufficiently small neighborhood of zero in the smooth perturbations supported on that disk. A residual subset gives body singletons against all CB competitors for the original \(k,d\). Choose one such perturbation below the caps small enough to preserve the strict lower height there. All caps retain their spherical germs. Genericity is used here to construct this example.

The actual total field extends across each spherical cap. Here are the local details, adapting the radial transformation in Colton, *A reflection principle for solutions to the Helmholtz equation and an application to the inverse scattering problem*, paper_id 10.1017/S0017089500003165, Theorem 1, no arXiv id. In the paper's notation, a \(C^2\) solution of \((\Delta+\lambda)u=0\) in the part of a bounded star-shaped domain outside a ball of radius \(A\), continuous with zero trace on the spherical interface, extends as a \(C^2\) and hence analytic solution across that interface to the image of the exterior part by \(r\mapsto A^2/r\). The paper conjugates the equation to the radial harmonic reflection problem. We need only a cap and can carry out the transformation on that angular patch. [Colton, Theorem 1](https://doi.org/10.1017/S0017089500003165)

Put \(s=\log(r/A)\), \(v=e^{s/2}U_D\) relative to the ball's center. Then \(v_{ss}+\Delta_{S^2}v+Q(s)v=0\) for \(s>0\), where \(Q(s)=k^2A^2e^{2s}-1/4\), and \(v(0,\omega)=0\). Let \(J(s)=\frac12\int_0^s[Q(r)-Q(-r)]\,dr\). In \(0<t<s\) take
\[
 K_{ss}-K_{tt}=[Q(t)-Q(-s)]K,\qquad K(s,0)=0,\qquad K(s,s)=J(s).
\]
For construction replace \(Q(t)\) by \(Q(|t|)\) on \(-s<t<s\), with characteristic data \(J(s)\) on \(t=s\) and \(-J(s)\) on \(t=-s\). In \(s+t,s-t\) integrate the mixed derivative equation on rectangles. On a small fixed rectangle the iterates are bounded by a constant times \(C^j/(j!)^2\); the resulting solution is odd in \(t\) by uniqueness. It is differentiable up to the diagonal and smooth on the positive side where used. Direct differentiation and two integrations by parts show that \(w=v+\int_0^s K(s,t)v(t,\omega)\,dt\) solves the equation with \(Q(-s)\) in place of \(Q(s)\). The endpoint terms vanish by \(v(0)=K(s,0)=0\) and \(2(d/ds)K(s,s)=Q(s)-Q(-s)\). Defining the continuation by \(v(-s,\omega)=-w(s,\omega)\) matches the two first-order Cauchy traces. It therefore gives a weak and hence analytic Helmholtz continuation in the original spatial coordinates. The argument is local in the angular patch.

Glue the cap continuations to the exterior field in disjoint neighborhoods of all top contacts. What remains of the material after those neighborhoods is a compact set strictly below \(H\). Its convex hull is a carrier, so \(b_F(n_0)<H\) for the upward normal \(n_0\). For all sufficiently small tilts, \(t_j=n\cdot c_j+A>b_F(n)\). The tilted and vertical half-space continuations agree on their convex intersection by continuation from infinity, in particular near each \(x_j=c_j+An\). Tilts outside finitely many great circles separate all \(t_j\). Each cap Gauss map is regular and the conormal zero set has area zero by Proposition 8, so choose such a tilt with every conormal nonzero. These properties persist on an open set. Each cap is an actual regular local maximum with both principal curvatures \(1/A\), and the complexified graph argument of Proposition 12 applies at each \(x_j\), including for radii larger than the size of the real cap. By compactness the rest of the wall stays below the greatest of the \(t_j\) for these tilts. Thus the complete hierarchy of local cap and paired-zero constraints can give arbitrarily many heights for data having exactly one legal representative.

# Proposition 14. Exact source replacement on one or two inner sheets

## statement

Write \(\Gamma=\partial D\), \(q=\partial_\nu U_D\), \(\sigma=q\,dS\). Suppose \(U_D\) continues into an inner collar of \(\Gamma\), as it does for the outer member of a strictly nested equal-data pair. On a single smooth inner parallel sheet \(\Sigma\) in this collar, the source giving both the same exterior field and the same interior plane has monopole density \(\partial_{\nu_\Sigma}U_D\) and dipole distribution \(\operatorname{div}(U_D\nu_\Sigma\,\delta_\Sigma)\). It is a monopole alone precisely if the complete sheet is a zero wall. Two distinct parallel sheets strictly inside \(D\) always suffice using ordinary complex monopoles. They preserve the interior and exterior potentials for both choices of radiation sign, separately for both real components of the source.

There is a sharp cost for moving the sources inward. Write \(s\) for inward normal distance and let \(0<a<b\). If \(\mu_t\) is supported in \(at\le s\le bt\) and its outgoing potential agrees with that of \(\sigma\) throughout the deep core and exterior, then
\[
 \liminf_{t\downarrow0}\|\mu_t\|_{\rm TV}
       \ \ge\ \frac{a+b}{b-a}\int_\Gamma |q|\,dS .
 \tag{20}
\]
The bound also holds without inner continuation. With continuation, the two sheets at its endpoints attain the bound asymptotically.

## proof

The true potential is \(p_d\) inside the material and \(-s_D=p_d-U_D\) outside. If a single sheet is to reproduce both fields, continuation from its two sides uniquely fixes the potential there. In distributional form it is \(W=p_d-\mathbf 1_{\mathrm{out}(\Sigma)}U_D\), using the continued field in the collar. Differentiating twice gives
\[
 -L_kW=(\partial_{\nu_\Sigma}U_D)\delta_\Sigma+
                \operatorname{div}(U_D\nu_\Sigma\,\delta_\Sigma).
\]
A test function with zero trace and independently prescribed normal derivative on \(\Sigma\) detects the second coefficient. If it vanishes, the exterior total field is the actual one of the inner sheet's material by outgoing uniqueness. The connected inner parallel body and its exterior are diffeomorphic to those of \(D\).

For two sheets prescribe \(V=U_D\) outside \(s=at\), and \(V=0\) inside \(s=bt\). In between, solve \(L_k V=0\) with the two prescribed Dirichlet traces. The first Dirichlet eigenvalue there is at least \(c/t^2\) by the one-dimensional normal Poincaré inequality and the bounded normal-coordinate Jacobian. For sufficiently small \(t>0\) the solution exists uniquely. The continuous potential \(p_d-V\) is outgoing outside a ball and has only two monopole jumps. The difference between it and the true potential is a compactly supported distribution \(h\) in the collar. Convolution of \(-L_kh\) with either fundamental solution recovers \(h\). The same holds for its real and imaginary parts since \(L_k\) is real. This gives the simultaneous two-sided agreements.

For (20) set \(l=(b+1)t\). Test the source discrepancy in \(0<s<l\) against a homogeneous solution \(\psi\) there, obtaining
\(\int\psi\,d\mu_t=\int_\Gamma q\psi|_\Gamma\,dS\).
Indeed the potential difference is zero outside and deep inside, has zero trace at \(s=0\), and its one-sided derivative gives the original \(\sigma\). This also gives the test identity distributionally for measures in the interior band. Prescribe at the two ends the values of \(v(y,s)=g(y)(A+B s/t)\) for a fixed smooth complex \(g\) and constants \(A,B\). In normal coordinates \(L_kv=O_g(1/t)\), while \(-L_k[s(l-s)]\ge1\) for small \(t\). The first-eigenvalue bound gives comparison for real and imaginary parts, so the homogeneous solution satisfies \(\|\psi-v\|_\infty=O_g(t)\). Take \(A=(a+b)/(b-a)\), \(B=-2/(b-a)\) and \(|g|\le1\). On the support, \(|\psi|\le1+O_g(t)\), whereas on \(\Gamma\) its trace is \(Ag\). Use \(g=\bar q/\sqrt{|q|^2+\epsilon^2}\) and then \(\epsilon\downarrow0\) to get (20).

For sharpness approximate the annular solution by \(V_0=U_D(y,at)(bt-s)/((b-a)t)\). Since \(U_D(y,at)=-atq(y)+O(t^2)\) in tangential smooth norms, \(L_kV_0=O(1)\). The same barrier with endpoints \(at,bt\) bounds \(|V-V_0|\) by \(C(s-at)(bt-s)\), including the resulting \(O(t)\) bounds on endpoint normal derivatives. The jump densities with respect to their sheet areas are therefore \(bq/(b-a)+O(t)\) and \(-aq/(b-a)+O(t)\), respectively. Both area Jacobians are \(1+O(t)\). The original obstruction is the existence of a single whole zero wall at finite separation. Exact correlated sources with two components do not establish that existence.

# Proposition 15. An exterior field can generate complete radiation tests while leaving the interior fixed

## statement

Fix a ball containing two arbitrary CB bodies in its interior, then an auxiliary physical wall \(C\) containing the ball with translation slack. Let \(\mu_0=q_C\,dS\), \(\mu_a=e^{ikd\cdot a}(\mathrm{trans}_a)_*\mu_0\), and \(\nu_a=\mu_a-\mu_0\). For all small translations the free outgoing potentials of \(\nu_a\) are zero near both bodies. Their FF4 patterns
\[
 g_a(\theta)=F_C(\theta)\,[1-e^{ik(d-\theta)\cdot a}]
 \tag{21}
\]
nevertheless have dense span in \(L^2(S^2)\). Any finite list for distinct nonzero \(a\) is linearly independent. The difference of the two true outgoing Dirichlet Green operators annihilates *all* these sources even for inequivalent bodies. For distinct bodies the difference of the two true incoming operators annihilates at most finitely many individual sources from this list of distinct shifts.

There is also a synthesis that is dense in an enclosing physical annulus. For a single measured obstacle take a nonzero real \(b\) and set \(w=(b\cdot\nabla-ik b\cdot d)U_D\). The \(L^2\) closure of the span of its small rigid displacements contains every finite outgoing multipole about the center of the annulus, assuming positive clearance inside its inner sphere.

## proof

The physical conormal identity gives \(\Phi^+*\mu_a=p_d\) in the fixed ball. Translation gives (21), including its sign because the outgoing potential of \(\mu_0\) outside is \(-s_C\). Orthogonality to every \(g_a\) gives
\[
 \int F_C(\theta)\bar f(\theta)e^{-ik\theta\cdot a}\,d\theta
 =e^{-ikd\cdot a}\int F_C\bar f\,d\theta .
\]
Both sides extend analytically in the displacement. By uniqueness of the Fourier transform of finite measures, an absolutely continuous spherical measure would equal an atom. Both must vanish. The analytic \(F_C\) is nonzero almost everywhere because an identically zero pattern would force a plane to vanish on the physical wall. Thus \(f=0\). A finite linear dependence, after division off the zero set of \(F_C\), is the zero far field of monopoles at the distinct shifts and at zero. Continuation of their outgoing field down to each pole forces every coefficient to vanish.

For any enclosed obstacle the outgoing Green response minus the free outgoing response solves the radiation problem with boundary data minus the free incident trace. This trace is identically zero for \(\nu_a\). In contrast the free incoming trace in the ball is the Herglotz field \(-ic H g_a\), \(c=k/(8\pi^2)\), by the outgoing-minus-incoming kernel identity. If the two incoming operators agree on the same source, this incident germ belongs to their incoming matching space. Its dimension is finite for a distinct pair, by complex conjugation and Lemma 1. The independent \(g_a\) give independent germs by injectivity of the spherical Fourier transform. This proves the claimed bound on the number of shifts without assuming the two bodies match the plane.

For annular synthesis choose coordinates with center at the origin. The outgoing \(w\) has nonzero angular pattern \(g(\theta)=ik\,b\cdot(\theta-d)F_D(\theta)\). If an annular bounded linear functional kills every small rotation of each small translate of \(w\), analytic dependence on the rotation extends the vanishing to the connected group \(SO(3)\). All rotations of that translate are defined on a neighborhood of the closed annulus by the clearance. For every harmonic degree \(j\) some arbitrarily small translation has a nonzero degree-\(j\) pattern. Otherwise all Fourier transforms of \(g\overline{Y_{jm}}\,d\theta\) would vanish on an open ball. Their measures would vanish, contrary to the spherical harmonic addition formula. The rotation orbit of a nonzero vector in degree \(j\) spans that whole degree. More explicitly, integration against the conjugate degree-\(j\) rotation matrix entries isolates its individual components and removes the other degrees. The orthogonality follows by averaging the maps between harmonic spaces over rotations. An intertwiner commutes with the rotation Casimir of eigenvalue \(j(j+1)\), and within one degree commutation with the axial and raising and lowering generators makes it scalar. The outgoing radial factor in this degree is the same spherical Hankel function for every angular component. Thus the functional kills every finite outgoing multipole. Duality gives the asserted closure. In physical space these operations displace the original wall. Equation (21) shows explicitly why dense radiation on an enclosing surface need not provide the incident tests of a fixed physical Green kernel.

# Proposition 16. The two traces on a hidden planar opening

## statement

Let a mirror plane \(\Pi\) have unit normal \(n\) with \(n\cdot d=0\). Translate the origin to the plane, write \(t=x\cdot n\), and let \(G=G_D\) for a legal physical body. Set \(f=U_D|_{\Pi\cap G}\), \(g=\partial_n U_D|_{\Pi\cap G}\). If \(H\) is a bounded component of \(G\cap\{\epsilon t>0\}\), \(\epsilon=\pm1\), and \(W\) ranges over its fluid windows on \(\Pi\), then with the actual outgoing Dirichlet Green function of \(D\),
\[
 \sum_W\int_W (G_D^+(x,y)g(y)-\partial_{n_y}G_D^+(x,y)f(y))\,dS_y
     =-\epsilon\,\mathbf1_H(x)U_D(x),\qquad x\in G\setminus\Pi .
 \tag{22}
\]
There are smooth CB examples with arbitrarily many bounded windows hidden from the unbounded joint exterior of \(D\) and its reflection. Both genuine traces are nonzero as functions on each of these windows, and \(\Re\int_W\bar f g\) alternates sign on successive windows. This assertion concerns the prescribed plane on the individual obstacles.

## proof

Apply Green's identity with \(L_{k,y}G_D^+(x,y)=-\delta_x\) in \(H\cap\{\epsilon t>\eta\}\) at regular levels \(\eta>0\) of the physical wall. The physical Dirichlet traces of both factors vanish. The outward normal on the cut is \(-\epsilon n\). In a fixed compact projection onto \(\Pi\), the fluid indicator on the levels stabilizes over each open fluid point as \(\eta\downarrow0\). In material interior it tends to zero. At contact points on the wall, each summand of the integrand tends to zero because one factor has zero Dirichlet trace and the first derivatives stay bounded away from the fixed pole. Bounded convergence through regular levels gives (22), also for tangencies and infinitely many windows. For the reflected body both the field and the Dirichlet Green function pull back by reflection. The normal derivative changes sign in both terms. Its copy of (22) therefore gives the reflected identity.

For the sign example indent a solid ball by one smooth blind tube, with one entrance in its upper cap. Take the center arc with successively increasing horizontal coordinate and alternating height at finitely many separated turns. Straighten it normally to \(\Pi\) near each crossing and choose the tube radius smaller than the separations. Round the cap, mouth, and bends off the cut. A short part of the entrance trunk is wholly above the plane with its reflection in solid material, across the whole tube section. Any fluid path from a downstream crossing to the outside has to pass that blocked section, so the crossing disks are hidden from the unbounded joint fluid. The indentation replaces a single disk of the ball's wall by a capped cylinder. The wall is a smooth embedded sphere, and each own material and full exterior are connected.

The downstream tail \(T_j\) from a crossing to the tip has a single artificial boundary disk \(W_j\). The other crossings inside this tail are internal sections. Scale this fixed finite geometry small enough that \(k^2\) is below the first mixed eigenvalue on every \(T_j\), with Dirichlet condition on actual wall and Neumann condition on \(W_j\). These eigenvalues are positive by the Dirichlet portion and scale as inverse length squared. Writing \(\epsilon_j\) for the side into which the tail leaves \(W_j\), Green's formula gives
\[
 -\epsilon_j\int_{W_j}\bar f g
 =\int_{T_j}(|\nabla U_D|^2-k^2|U_D|^2)>0 .
\]
The integral is real and strictly positive by unique continuation and the mixed Rayleigh quotient. The signs \(\epsilon_j\) alternate.

At an actual reflected equality the visible plane windows also have \(g=0\), by reflection of the common exterior field. Equation (22) gives an exact nonradiating combination of the two Cauchy traces on each bounded half-chamber. The examples show why a common sign or chamber nonresonance, taken before imposing the inhomogeneous far-field matching equation, cannot discard those windows. No equal far fields have been shown for these indented bodies.

# Proposition 17. Angular isolation at a fixed exceptional pair

## statement

Suppose a distinct legal pair matches at the prescribed \(d\). Let \(m\) be the dimension of the \(k^2\) Dirichlet eigenspace on any of the nonempty bounded comparison components in Lemma 1. Put \(M=\lfloor m/2\rfloor\). In a neighborhood of \(d\) on \(S^2\) there is a constant \(c>0\), depending on the fixed pair, such that
\[
 \|F_{D_1}(\cdot;\omega,k)-F_{D_2}(\cdot;\omega,k)\|_{L^2(S^2)}
                   \ \ge\ c\,|\omega-d|^M .
 \tag{23}
\]
Here \(M\ge1\). A finite list of observation harmonic coefficients already gives this lower bound. If the complex rank of the first angular derivative of the column difference at \(d\) is \(r\), then \(m\ge 2(3-r)\). The changed incidence is used to characterize an exceptional zero of the forward map.

## proof

In two holomorphic coordinates \(z\) centered at \(d\) on the complex unit quadric, write \(A_j(z)\) for the spherical harmonic coefficients of the column difference. The solutions depend holomorphically on \(z\), since the exponential boundary input is holomorphic and the fixed exterior Dirichlet solution operator is continuous. For any integer \(N\ge0\) take the finite ring of Taylor polynomials modulo \((z_1,z_2)^{N+1}\) and its ideal generated by the jets of all \(A_j\). A linear functional on the quotient represents a finite angular derivative distribution supported at \(d\). Its entire incident field has zero far-field *difference*, since testing against every output harmonic gives zero. These incident fields are independent for independent functionals. Indeed the spatial derivatives of their plane waves at the origin give their values on all restrictions of coordinate polynomials to the quadric. Two coordinate projections provide local coordinates whose polynomials span all jets of each finite order. Equivalently the spherical distribution transform is injective.

For each compatible finite jet \(\alpha\), conjugating its true field produces another compatible angular profile \(C\alpha-ic_0 C F_\alpha\), \(c_0=k/(8\pi^2)\), \(C\alpha(\omega)=\overline{\alpha(-\omega)}\) in distribution notation. This is the kernel-jump identity in reference 14, §3. It applies to either obstacle separately, since \(\Phi^+-\Phi^-=ic_0 H[e^{-ik\theta\cdot y}]\) for a pole at \(y\), and the true wall Fourier trace is minus its FF4. The far-field correction is smooth, whereas the jet of \(C\alpha\) is supported at \(-d\). The original and reversed families are therefore jointly independent. All their physical field pairs inject into the stated comparison eigenspace by Lemma 1 and the incident-germ injectivity of Proposition 2. Thus twice the dimension of every such finite jet quotient is at most \(m\). At order zero it gives \(m\ge2\). At order one the quotient dimension is \(3-r\) since the constant terms of all \(A_j\) vanish.

At order \(M\) the quotient length is at most \(M\). Its maximal ideal has \(M\)-th power zero. Otherwise each of the first \(M+1\) successive filtration quotients would have positive dimension, since equality of successive powers would force them to vanish by nilpotence. In particular \(z_i^M\) belongs to the truncated ideal for \(i=1,2\). Lifting these two finite linear combinations gives \(z_i^M=\sum_j b_{ij}(z)A_j(z)+O(|z|^{M+1})\), with polynomial coefficients and only finitely many \(j\). Absorbing the remainder on a smaller chart proves (23) from those finitely many coefficients. The estimate allows the value at \(d\) itself to be zero.

# Proposition 18. A limitation on using periodic cells for a finite design

## statement

Enclose a complete true wall in the interior of a parallelepiped with opposite-face translations \(a_j\). On its positive faces, with outward normal \(n_j\), put \(J_j v(x)=v(x)-e^{ikd\cdot a_j}v(x-a_j)\), using the same derivative direction on both faces. The prescribed physical field satisfies
\[
 \sum_j\int_{\mathrm{face}_j^+}\!
   \big(\bar p_d J_j\partial_{n_j}U_D-(\partial_{n_j}\bar p_d)J_jU_D\big)
    =-F_D(d).
 \tag{24}
\]
Its imaginary part is strictly negative. This rules out closing all outer Cauchy ports by the pure plane's Bloch character.

## proof

Green's identity with \(\bar p_d\) on the cell fluid gives the left side as \(\int_{\partial D}\bar p_d q= -F_D(d)\), including the phases at the negative faces. The optical identity \(2\Im F_D(d)=k\|F_D\|_2^2/(8\pi^2)\) follows from the outgoing flux of the scattered field or from (2) of reference 14 tested on the actual conormal. The pattern is nonzero for a sound-soft wall and a nonvanishing unit plane.

A closed-cell construction shows the role of this missing boundary term. In orthonormal coordinates with \(d=e_3\) choose periods \(\pi/(2k),\pi/(2k),5\pi/(2k)\) and multipliers \(1,1,i\). The free Floquet wave vectors are \(k(4n_1,4n_2,1+4n_3/5)\). Only \(kd\) has length \(k\), and another mode has energy \(k^2/25\). In the centered cell with lengths \(L_i\), take smooth holes \(\sum_i(2x_i/(tL_i))^{2J}<1\). A cutoff of the lower free mode around a tiny hole costs \(O(t)\) in the energy, so the lowest perforated-cell eigenvalue is below \(k^2\) at small \(t\). By choosing \(J\) large and then \(t<1\) near one, the fluid has arbitrarily small volume. Extend each normalized test function by zero into the hole. Hölder and the three-dimensional Sobolev inequality on the fixed cell with its fixed Floquet gauge give \(1\le C|\mathrm{fluid}|^{1/3}(\|\nabla u\|_2+1)\). Thus that eigenvalue is above \(k^2\) at the chosen upper \(t\). For fixed \(J\) it varies continuously by smooth pullback on compact parameter intervals. At some positive \(t\) a genuine complex eigenfunction therefore vanishes on the complete smooth wall, exactly at \(k^2\). The multiplier \(i\) precludes a real-up-to-phase eigenfunction, since its values and derivatives at the paired faces would both have to vanish. The Bloch cell source has zero pairing with the only free plane at that energy. Equation (24) proves that it cannot coincide with the isolated physical wall source.

# Proposition 19. Finite azimuthal content of the scattered field about a tilted axis

## statement

Fix an axis through \(o\). Express the measured outgoing pattern relative to that center, so the angular function for \(x=o+r\theta\) is \(e^{ik\theta\cdot o}F_D(\theta)\). If this function has finitely many azimuthal Fourier modes about the axis, the axis is parallel to \(d\), the entire material is invariant under its rotations, and only mode zero survives. This holds for any physical representative with that datum. C004 M14 already proves the conclusion under the additional hypothesis that the axis is parallel to \(d\) (archived statement \(e02a0a6c\), proof \(94e4c974\)). Here the finiteness assumption concerns the scattered column, including when the given plane itself has infinitely many azimuthal modes.

## proof

Let \(X\) generate rotation through real angle \(\phi\). The observed finite set \(J\subset\mathbb Z\) contains the modes which actually occur. On the entire physical exterior the polynomial \(\prod_{j\in J}(X-ij)\) annihilates \(s_D\). Indeed the differentiated outgoing field has zero far field, and \(X\) commutes with Helmholtz. Applying the Lagrange polynomials in \(X\) gives true analytic functions \(s_j\) there with \(Xs_j=ij s_j\) and \(s_D=\sum s_j\). On any orbit segment in the exterior,
\(s_D(R_\phi x)=\sum s_j(x)e^{ij\phi}\), with the boundary limit whenever that segment ends on the physical wall.

If \(J\) is a singleton, \(|s_D|^2\) is constant along such orbits. A transverse flow from an open wall patch would therefore make it identically one on an exterior open set. Real analyticity on the connected exterior and decay at infinity exclude this. For general \(J\) assume there is a transverse wall point. Rotating a small wall patch into the exterior sweeps out an open set. For each \(x\) there, some \(|w|=1\) leads back to a wall point and satisfies
\[
 A_x(w) C_x(w)=1,\qquad
 A_x(w)+e^{ikd\cdot R_w x}=0,\qquad
 A_x(w)=\sum_{j\in J}s_j(x)w^j,\quad C_x(w)=\sum_{j\in J}\bar s_j(x)w^{-j}.
 \tag{25}
\]
Here \(R_w\) acts by \(w,w^{-1}\) on the two transverse complex circular coordinates and fixes the axial coordinate, with the affine origin \(o\). The second equality in (25) uses the phase on the whole physical patch.

Let \(L=\max J-\min J>0\). The polynomial \(Q_x(w)=w^L(A_x C_x-1)\) has degree \(2L\) and nonzero constant term wherever its two extreme coefficients are nonzero. This includes a nonempty open part of the swept set by analyticity. Form the product of \(A_x(w)+e^{ikd\cdot R_w x}\) over all roots of \(Q_x\), counting multiplicity. It vanishes there by (25). This product is holomorphic after complexifying \(x\) and the conjugate coefficients as \(s_j^\sharp(x)=\overline{s_j(\bar x)}\), wherever the two extreme coefficients are nonzero. One direct formula is the determinant obtained by substituting the companion matrix of the monic polynomial in the second factor. That matrix and its inverse are holomorphic there, so both negative powers and the matrix exponential are allowed.

The product vanishes at every real exterior point with nonzero extreme coefficients. To justify continuation across real nodal barriers, connect the starting patch to the desired point by a compact real exterior path. The real analytic coefficients and their reflections extend consistently to a chain of complex balls along the path, by their power series on overlapping real balls. Removing the zero sets of the two nonidentically-zero holomorphic extreme coefficients leaves each ball and its open overlaps path connected where needed. For instance two points with nonzero coefficients in a ball can be joined along their complex line by detouring around isolated zeros. The identity theorem propagates the product along the chain.

Take a real unit vector \(\theta\) off the axis with both extreme far-field coefficients nonzero and \(\theta\ne d\). Such directions exist since the individual patterns are nonzero and real analytic. On \(x=o+\theta/t\), \(t>0\) small,
\[
 s_j(x)=t e^{ik/t} b_j(t)
\]
with \(b_j\) holomorphic at zero and nonzero there for the extreme modes. Indeed the compact-source kernel after removal of \(t e^{ik/t}\) is analytic at \(t=0\), uniformly in the source and in directions near the ray. This follows by expanding \(\sqrt{1+2t\theta\cdot(o-y)+t^2|o-y|^2}\) about 1. Applying the angular polynomial projectors preserves the expansion. Thus along the ray \(Q=w^L(t^2 B_t C_t-1)\), with \(B_t=\sum b_j(t)w^j\), \(C_t=\sum \overline{b_j(\bar t)}w^{-j}\). At \(t=0\) it reduces to \(-w^L\).

After a finite ramification \(t=\tau^N\) its roots can be listed as functions meromorphic at \(\tau=0\). For details, separate repeated factors over the field of meromorphic germs. The remaining discriminants have no zeros in a sufficiently small punctured disk, the finitely many distinct roots are locally holomorphic there, and their permutation around the puncture has finite order. After ramification the polynomial root bound from its meromorphic coefficients makes the single-valued roots meromorphic across zero. Each tends to zero or infinity, since a finite nonzero limit contradicts \(t^2 B_t C_t=1\). The product identity on the positive ray continues over the punctured disk. As it is a finite product, some branch \(w(\tau)\) satisfies the second identity in (25) identically. It gives
\[
 t B_t(w)=-\exp\!\left(ik\left[d\cdot o+
  \frac{d_\parallel\theta_\parallel-1+c_+w+c_-/w}{t}\right]\right).
\]
The constants \(c_\pm\) are the two circular-coordinate terms of the transverse dot product. Both are nonzero if \(d\) is tilted, since \(\theta\) is off the axis. The exponent then has a pole at zero, from \(w/t\) or \(1/(wt)\) of strictly larger order than \(1/t\). If \(d\) is axial, \(c_\pm=0\) and \(d_\parallel\theta_\parallel-1\ne0\). In either case the exponential has an essential singularity, whereas \(t B_t(w)\) is meromorphic. This excludes the transverse wall point.

The rotation generator is therefore tangent to the whole compact wall. Its flow preserves the wall and its material side. On any off-axis orbit of this wall, the limiting scattered field is a finite Laurent polynomial in \(w=e^{i\phi}\) and equals \(-p_d(R_w x)\). For tilted \(d\) the latter exponential has essential singularities at zero and infinity, impossible by the one-variable identity theorem. For axial \(d\) the physical problem is rotation invariant, so exterior uniqueness leaves only mode zero. The proof uses a finite polynomial of angular generators. General physical data can have infinitely many azimuthal components, and no finite polynomial for an arbitrary matching pair has been established.

# Proposition 20. A single hidden component must connect two high physical wall patches

## statement

For any equal-data pair put \(A_i=\overline D_i\). Let \(\mathcal H\) consist of the bounded components \(H\) of the joint fluid on which \(U_1\) and \(U_2\) actually differ. For each such component choose independently an index \(i(H)\in\{1,2\}\). Then
\[
 K_F\ \subseteq\ \operatorname{conv}\!\left((A_1\cap A_2)\ \cup\
       \overline{\bigcup_{H\in\mathcal H}(\partial H\cap A_{i(H)})}\right).
 \tag{26}
\]
In particular \(K_F\subseteq\operatorname{conv}(A_1\cap A_2)\) if all hidden continuations agree.

For any \(t<b_F(n)\), consider the open half-space \(P=\{x:n\cdot x>t\}\). Either the two closed materials intersect in \(P\), or **one connected component** of \(H\cap P\), for some \(H\in\mathcal H\), reaches open physical patches of both walls in \(P\). At each such patch on \(\partial D_i\), the Cauchy discrepancy \((U_j,\partial_{\nu_i}U_j-q_i)\), \(j\ne i\), cannot vanish on any open subpatch. This is a restriction on the two true fields above a level determined by their one outgoing column.

## proof

Let \(K\) denote the compact set inside the convex hull in (26). Outside \(K\) use the available field in every exclusive fluid region. Use the common field on the unbounded joint fluid and on agreeing chambers, and \(U_{i(H)}\) on every differing chamber. To check local solvability, the only issue is a point \(x\in G_i\cap A_j\) outside \(K\). Choose a ball about it contained in \(G_i\) and disjoint from \(K\). Within this ball the constructed field must agree with \(U_i\). Otherwise some point would lie in a differing \(H\) assigned to \(j\). The segment in the ball from that point to \(x\) first leaves \(H\) at a point of \(\partial H\cap A_j\), which would lie in \(K\). All points in the open joint fluid have a neighborhood inside their own connected component. This proves that the pieces give a single-valued solution, with the measured outgoing germ after subtracting \(p_d\). Convexifying the omitted set gives (26). The closure in its definition permits infinitely many hidden chambers.

For the stronger directional assertion assume the materials are disjoint within \(P\). If no component of any differing \(H\cap P\) reaches both walls there, assign it to the index whose material its relative boundary avoids. The same local argument, now taking balls and segments inside \(P\), glues a single-valued continuation on the whole half-space. It agrees with the scattered field outside any physical convex hull on the overlap after subtracting the incident plane. That overlap is connected by the separating-ray argument in Corollary 8a. Trimming the hull at \(n\cdot x=t\) would produce a carrier of height at most \(t\). This contradicts \(t<b_F(n)\).

At a relative boundary meeting \(\partial D_i\), the other material is absent locally. The ordinary smooth fluid side of \(\partial D_i\) in a small ball is connected, so the meeting includes a whole open wall patch adjoining the same component. When the local field is chosen as \(U_i\) outside this wall and \(U_j\) across it in \(D_i\), its distributional Helmholtz source \(L_k U\) at the patch is
\[
 (q_i-\partial_{\nu_i}U_j)\delta_{\partial D_i}
                  -\operatorname{div}(U_j\nu_i\delta_{\partial D_i}).
\]
If both coefficients vanished throughout an open subpatch, zero extension of the Cauchy discrepancy of the fields across it would give \(U_i=U_j\) there on the fluid side, then everywhere in \(H\). This contradicts its selection. For strict nesting (26) allows the whole smaller material as the omitted set, so it gives no exclusion of the remaining shell case.

# Proposition 21. The contribution at a physical source cut determines two planar traces

## statement

Let two original obstacles have equal data. Extend their total fields by zero in their respective materials and set \(w=\widetilde U_A-\widetilde U_B\). Write \(x=b+sd\), \(\pi x=b\), and choose a height \(\ell\) regular for both walls. With material-outward conormals define
\[
 \mu=q_A\,dS_A-q_B\,dS_B,\qquad f(b)=w(b+\ell d),\quad g(b)=\partial_d w(b+\ell d).
\]
At a real target off the source, the fundamental solution uses the positive root. At a nonreal target the *principal* layer in this proposition takes the root with positive real part separately at each source point where this determines it. For transverse \(v\) with \(|v|<1\) put \(\rho=\sqrt{1-|v|^2}\). Then
\[
 \lim_{t\to+\infty} t e^{-k\rho t}
 S_{\rm pr}^{+}\mu\big(tv+(\ell+it)d\big)
 =\frac{i e^{-ik\ell/\rho}}{4\pi\rho}
   \int_{y\cdot d>\ell}
        \exp\!\left(\frac{k\,v\cdot\pi y+ik\,y\cdot d}{\rho}\right)\,d\mu(y).
 \tag{27}
\]
The values on any open set of velocities determine both \(f\) and \(g\). If the two material sections differ on an open planar patch where one side is material and the other is fluid, the limit is nonzero on an open dense set of velocities. This conclusion accommodates bounded common-fluid components.

## proof

Rellich's lemma gives \(w=0\) outside a large ball. Green's formula for each zero extension gives \(L_k w=\mu\), including the sources on both complete original boundaries. For \(h=y\cdot d\ne\ell\), the imaginary part of the squared distance to the displayed target is \(2t(\ell-h)\). For \(h>\ell\) its principal root has the expansion
\[
 r_y=-i\rho t+(h-\ell)/\rho-i v\cdot\pi y/\rho+O(t^{-1}).
\]
For \(h<\ell\) the opposite expression holds to the same order. For fixed \(v\) the two expansions are uniform on their respective portions of the compact source. The zero-height slice has zero wall area at a regular value. Thus the growing term in the exponential and the leading factor in \(r_y^{-1}\) give (27) by dominated convergence.

In distributions, integration by parts across the regular plane gives
\[
 L_k(\mathbf1_{s>\ell}w)
   =\mathbf1_{s>\ell}\mu+g\,\delta_\ell+\partial_s(f\,\delta_\ell).
\]
The two flux terms are the ordinary one-sided Cauchy traces almost everywhere on the plane. The zero extensions are continuous across their original walls. The wall-plane intersections have zero surface area there and contribute no line distribution. For the Fourier convention \(e^{-i\xi\cdot x}\), evaluation at a real \(\xi=k\theta\) gives
\[
 \widehat{\mathbf1_{s>\ell}\mu}(k\theta)
   =-e^{-ik\theta_d\ell}
       \big(\widehat g(k\theta_\perp)+ik\theta_d\,\widehat f(k\theta_\perp)\big).
 \tag{28}
\]
The integral in (27) samples the entire transform on the complex frequency quadric \(\xi\cdot\xi=k^2\) at \(\xi=(ikv/\rho,-k/\rho)\) in transverse and axial coordinates. These samples form a maximally totally real open chart. Indeed the first two coordinates are \(i\) times an open set of real transverse vectors, and the last coordinate is their holomorphic square-root graph. The identity theorem continues the restriction from this chart to the connected quadric. The two signs of \(\theta_d\) in (28) give \(\widehat f,\widehat g\) separately on \(|k\theta_\perp|<k\). Both planar traces have compact support, so this determines them everywhere.

If both traces vanish on a planar patch where exactly one body is absent, the own-exterior total for that body has zero Cauchy data on the patch. Unique continuation gives its vanishing throughout its connected fluid, in conflict with the unit plane at infinity. The analytic function in (27) must therefore be nonzero somewhere and its nonzero set is open dense. The full measured transform gives the sum of the two complementary source portions. Splitting the root source by source at a nonreal target makes the additional term in (28) visible.

# Proposition 22. A topological restriction on deformation of the real integration surface

## statement

Fix \(z=x+i\eta\), \(\eta\ne0\), and a smooth compact connected oriented physical wall \(\Gamma\). The real characteristic circle \(C\) is the boundary of the disk centered at \(x\) of radius \(|\eta|\) perpendicular to \(\eta\). Put \(Q(Y)=(z-Y)\cdot(z-Y)\). For a thin tubular neighborhood \(N\) of the real \(\Gamma\) in \(\mathbb C^3\), let \(r:N\to\Gamma\) be the normal retraction. On
\(\mathcal X=\{(Y,R):Y\in N,\ R^2=Q(Y)\}\) a compact oriented integral two-cycle has degree given by its pushforward under \(r(Y)\) to \(H_2(\Gamma;\mathbb Z)\).

If a loop of \(\Gamma\setminus C\) links \(C\) oddly, every such cycle has even degree for sufficiently thin \(N\). In particular this holds whenever \(C\) meets \(\Gamma\) transversely at one point, regardless of further intersections. Conversely, if all the linking numbers are even, each such tube contains a degree-one topological cycle. This converse asserts only a continuous lift.

## proof

The preimage of the negative real axis by \(Q\) on real \(Y\), away from its zeros, is the interior of the spanning disk. Hence for a loop disjoint from \(C\) the winding of \(Q\) about zero is the linking number up to the orientation convention. This follows by transverse intersection with the disk and then by perturbing a loop. It suffices to take a simple loop \(\gamma\) of odd linking, since a generic immersed loop on a surface decomposes at its crossings into simple loops and winding is additive. A transverse source intersection gives one by taking the boundary of a small disk on \(\Gamma\) about that point.

Over a thin collar of \(\gamma\), and inside a sufficiently thin normal tube, \(Q\) stays nonzero. Along the normal retraction it is homotopic through nonzero values to \(Q|_\Gamma\). Any closed lifted curve projecting under \(r\) into \(\gamma\) consequently has even winding around \(\gamma\). Indeed its \(Q\)-winding is even since \(Q=R^2\) on that curve, while a degree-one turn around \(\gamma\) has odd \(Q\)-winding.

Represent an integral two-cycle by maps of closed oriented surfaces. This can be done by pairing oppositely oriented edges of its finitely many singular triangles and separating the circles in each vertex link. Perturb those maps over the collar to make their projections transverse to \(\gamma\). The covering and the tubular projection are smooth submersions there, so the local perturbation does not change the degree. The inverse images of \(\gamma\) are closed curves. The sum of their degrees over \(\gamma\) equals the degree over \(\Gamma\), as seen by counting signs at a regular point of \(\gamma\). Each degree is even. This reasoning allows the cycle to meet \(R=0\) away from this collar.

When all the linking numbers are even, the covering criterion for the square root provides a continuous section on every component of \(\Gamma\setminus C\). Giving it value zero at each source zero preserves continuity since \(|R|=|Q|^{1/2}\). Its graph has degree one. Thus a degree-one physical contour cannot always be moved past a transverse collision by arbitrarily small complex displacements. Substantial contour motion or a separate contribution could change this conclusion for an actual integrated kernel.

# Proposition 23. A single plane-wave term acquired on a fixed axial line of a smooth body

## statement

For each original \(k,d\) there is a single admissible smooth body and an open set of real transverse bases for which continuation of the genuine scattered field twice around the same complex axial loop adds a solitary plane in direction \(-d\) with nonzero coefficient, together with terms decaying as \(O(|x|^{-1})\) at real infinity. The incident wave on the initial physical branch is exactly \(p\).

## proof

Use \(s=d\cdot x\). Choose \(a<c\) with \(2k(c-a)\) an odd multiple of \(\pi\). For \(r>0\) put \(\chi(t)=0\) for \(t\le r^2\), and otherwise put \(\chi(t)=\int_{r^2}^t\exp[-1/(u-r^2)]\,du\). Take the sublevel set
\[
 \frac{(s-(a+c)/2)^2}{((c-a)/2)^2}+\chi(|\pi x|^2)<1.
\]
The defining function is convex and tends to infinity, and its gradient never vanishes at level one. Rays from its center meet the wall once, transversely, by convexity and the strict inequality at the center. This gives a bounded connected smooth body with a connected complete wall, connected exterior, and planar supporting disks at \(a,c\) over \(|b|<r\).

Write \(R_mx=x+2(m-d\cdot x)d\) for axial reflection. For an outgoing physical total \(V=p_V-S^+q_V\) write
\[
 E_V=2p_V+\frac{ik}{8\pi^2}H F_V,\qquad
 H F_V(z)=\int_{S^2}F_V(\theta)e^{ik\theta\cdot z}\,d\sigma(\theta).
\]
Reversal of all physical Green roots turns \(V\) into \(E_V-V\). Indeed changing \(r\) to \(-r\) takes \(\Phi^+(r)\) to \(-\Phi^-(r)\); the entire difference \(\Phi^+-\Phi^-=i\sin(kr)/(2\pi r)\) gives this formula because \(F_V=-\widehat{q_VdS}(k\,\cdot)\). Rigid pullback gives \(E_{V\circ R_m}=E_V\circ R_m\).

Take a real base in the cap disk, start at large positive \(\lambda=M\), descend on the real line to \(-M\), and return to \(M\) on a large semicircle. For an upper supporting disk at \(m\), odd Dirichlet reflection gives the continuation \(-V(R_m x)\) on the descent below \(m\). The reflected ray stays in the exterior supporting half-space. Odd reflection is a weak Helmholtz solution through the disk by its zero trace and agreement of normal derivatives, and so is analytic there. On the semicircle, every reflected root has the form
\[
 (2m-\lambda-y\cdot d)
 \left(1+\frac{|b-\pi y|^2}{(2m-\lambda-y\cdot d)^2}\right)^{1/2}
\]
with the factor in parentheses rooted near one. It starts at the positive physical sign and ends at the negative sign, uniformly over the complete compact source. The return germ is therefore \(V(R_m x)-E_V(R_m x)\). The calculation holds as an identity of spatial germs, by local analyticity in the transverse variables.

Write \(U,E\) for the original total and its \(E_U\). After the first circuit the outgoing part \(U\circ R_c\) belongs to the reflected obstacle with upper cap at \(2c-a\); the entire term \(-E\circ R_c\) returns unchanged. Use \(M\) large enough for both circuits. The second return is
\[
 U(gx)-E(gx)-E(R_c x),\qquad gx=R_cR_{2c-a}x=x-2(c-a)d.
\]
Subtract the initial total, or equivalently subtract the initial scattered germ after removing its same entire incidence. Since the smooth Herglotz terms and the outgoing scattered terms decay as \(O(|x|^{-1})\), the result at real infinity is
\[
 -(1+e^{-2ik(c-a)})\,p(x)-2e^{2ikc}e^{-ikd\cdot x}
       +O(|x|^{-1})=-2e^{2ikc}e^{-ikd\cdot x}+O(|x|^{-1}).
\]
This example concerns a loop in the axial target space. Reference 40, with the independent check in reference 42, concerns paths on which the vanishing physical wall trace is transported while every real-source root stays nonzero.

# Proposition 24. Recovery of two visible supporting planar patches

## statement

Suppose each of two original obstacles has an open supporting planar wall patch with outward unit normal \(n_j\) satisfying \(n_j\cdot d>0\). Suppose the interiors of their projections onto \(d^\perp\) overlap. Equality of their original plane-wave data then implies equality of the obstacles.

## proof

Write \(\Pi_j=\{n_j\cdot x=c_j\}\), let \(O_j=I-2n_j\otimes n_j\), and put \(R_jx=O_jx+2c_jn_j\). Choose an open disk of transverse bases meeting both patches in their interior. Each descending line first meets its body's wall at the corresponding supporting plane. Odd reflection at this patch continues the physical field on that line to arbitrarily negative axial coordinate as \(-U_j(R_jx)\). The reflected points are all in the body's outer supporting half-space. The two ascending germs agree by the original data and Rellich. Continuing along these lines gives \(U_A(R_Ax)=U_B(R_Bx)\) on the negative end of an open real cylinder. By unique continuation the equality holds throughout the exterior of a ball containing both reflected obstacles.

The difference of the two reflected planes therefore decays at real infinity. Averaging its squared modulus over growing balls shows that their wave vectors and phase factors agree. Thus \(O_Ad=O_Bd\), or \((n_A\cdot d)n_A=(n_B\cdot d)n_B\). Positivity of both dot products gives \(n_A=n_B=n\). Write \(O=I-2n\otimes n\). The reflected scattered fields also agree and their FF4 patterns are \(e^{2ikc_j n\cdot O\theta}F(O\theta)\). The common \(F\) is nonzero on an open set: if \(F\) vanished everywhere, Rellich would give zero scattering and \(p\) could not have zero wall trace. Consequently \(e^{2ik(c_A-c_B)n\cdot O\theta}=1\) on an open subset of the sphere and \(c_A=c_B\). The original patches now coincide over the common disk with matching material sides. The ascending rays lie in the unbounded common fluid. The exposed-common-patch theorem of references 17 and 27 applies to exactly these original walls and gives \(A=B\).

For clarity, the part of the cited result used here says that for a fixed unit plane and two bounded smooth one-sided obstacles with connected own exteriors and equal full complex far fields, the exposed set of locally coincident walls with the same material side is relatively open and closed in each complete boundary. In the connected-wall class its nonemptiness implies equality of the obstacles. Its local sources are C033 and fact e069ec44db95bf21, statements and proofs in references 17 and 27. A curved second patch supplies no reflected exterior germ in the argument above.

# Proposition 25. A finite matched space on two genuine walls can lose its common output on the first iterate

## statement

There are strictly nested admissible smooth bodies at every prescribed \(k,d\) whose space of common distributional incidences is one-dimensional and whose common nonzero output lies outside that space. The matched input in this example contains two antipodal atoms. It is a test of a proposed two-wall implication.

## proof

First take \(k=1,d=e_3\), \(P(x)=\cos x_3\). Set
\[
 s(x)=e^{i|x|}/|x|,\qquad V_\epsilon(x)=\Re s(x)+\epsilon P(x).
\]
The full FF4 pattern of \(s\) is \(F=4\pi\). On \(\mathbb R^3\setminus\{0\}\),
\(\Im s=\sin|x|/|x|=H(1/(4\pi))\). Thus
\[
 V_\epsilon=H\alpha_\epsilon+s,\qquad
 \alpha_\epsilon=\tfrac{\epsilon}{2}(\delta_d+\delta_{-d})-\tfrac{i}{4\pi}\,d\sigma .
\]
For sufficiently small real \(\epsilon\ne0\), the implicit function theorem at the consecutive simple radial zeros \(\pi/2,3\pi/2\) gives two smooth zero surfaces which are radial graphs. Uniform radial monotonicity in small collars and the strict sign of \(\cos r/r\) on the compact middle annulus give a strict sign of \(V_\epsilon\) throughout the shell between them. The radial interiors are strictly nested smooth balls with connected exteriors, and the source point lies inside both. Exterior Dirichlet uniqueness makes \(s\) the common scattered field for this input.

The connected shell has \(V_\epsilon\) of one strict sign as a Dirichlet eigenfunction at 1. Its eigenspace is one-dimensional by the principal Dirichlet eigenfunction theorem (equivalently the ground-state identity). For every distributional incidence giving equal data, restriction of the inner total to this shell gives an element of that eigenspace. The map is injective: zero restriction gives zero total in the inner own exterior, an entire outgoing incident is zero, and the angular Fourier transform of a compactly supported distribution is injective. Thus the relative kernel is precisely \(\mathbb C\alpha_\epsilon\). Its common output \(F=4\pi\) is smooth and nonzero and is outside that kernel. For general \(k,d\) choose an orthogonal \(O\) with \(Od=e_3\), use \(y=kOx\), and take the preimages of the two materials. The coefficient of each atom in the mixed input is unchanged, and the new FF4 output is \(F(O\theta)/k\). The example excludes automatic propagation of arbitrary matched inputs through the true scattering operators. The checked obstruction for commuting operators at the prescribed pure input is reference 38, with binding 39.

# Proposition 26. Finite multipoles at several real centers with an arbitrary regular incident correction

## statement

Let \(a_1,\ldots,a_N\) be distinct real points, \(g\in L^1(S^2)\), and \(P_{jl}\) complex homogeneous harmonic polynomials of degree \(l\). Put \(r_j=|x-a_j|\) on real space and let \(h_l^{(1)}\) be the outgoing spherical Hankel function. The field
\[
 e^{ikd\cdot x}+H_g(x)+
 \sum_{j=1}^N\sum_{l=0}^{L_j}
   h_l^{(1)}(k r_j)\frac{P_{jl}(x-a_j)}{r_j^l}
 \tag{29}
\]
has no nonempty \(C^1\) embedded real two-dimensional zero patch away from the sites. In particular no finite collection of real interior sites carrying finite multipoles can give the exact scattered field of an original physical wall under the prescribed unit plane.

## proof

Discard zero sites and take \(P_{jL_j}\ne0\). Write \(z=b+\lambda d\), \(a_j=u_j+h_jd\), \(\lambda=s+it\), and \(Q_j=(b-u_j)\cdot(b-u_j)+(\lambda-h_j)^2\). Complexify (29) and its sharp reflection, using \(r_j^2=Q_j\); the latter uses \(h_l^{(2)}\), conjugated polynomial coefficients and the reflected entire incident field. In each field clear the poles by multiplying by \(\prod_j r_j^{2L_j+1}\). Indeed \(h_l^{(1,2)}(k r)\) is \(e^{\pm ikr}/r\) times a polynomial in \(1/r\) of degree \(l\), with nonzero top coefficient. This follows from the elementary degree recurrence starting with \(h_0^{(1)}(s)=-ie^{is}/s\), \(h_1^{(1)}(s)=-e^{is}(1+i/s)/s\), and their incoming conjugates. Form the product of each cleared field over all sign choices \(r_j\mapsto\pm r_j\). These two products are entire functions \(G_+,G_-\) of \(b,\lambda\): treating the \(r_j\) temporarily as independent variables gives an entire product even in each variable, after which one substitutes \(r_j^2=Q_j\). Their common zeros may include extraneous ones from clearing poles and permit independent signs for the two fields.

For real \(b\) in a bounded set and \(|\lambda|\) large, all \(|r_j|\asymp|\lambda|\) and \(|\Im r_j|\le |t|\), uniformly on either sign. The last inequality follows by writing \((\Im r_j)^2=(|Q_j|-\Re Q_j)/2\) and using \(|Q_j|\le|b+sd-a_j|^2+t^2\). Every individual multipole is \(O(e^{k|t|}/|\lambda|)\). Both regular incident corrections are \(o(e^{k|t|})\) uniformly in real \(b,s\) as \(|t|\to\infty\), by dominated convergence since the endpoint directions have zero surface measure. On bounded imaginary strips they tend uniformly to zero as \(|b+sd|\to\infty\). For the latter assertion approximate an \(L^1\) density by spherical harmonics whose plane-wave integrals decay uniformly, and use compactness in \(L^1\) of the weights obtained by varying \(t\) on a compact interval. Thus at least one sign-product is nonzero for all large \(|\lambda|\), by considering the plane of larger modulus. Each of \(G_\pm(b,\cdot)\) is itself nonzero as a function, by its own dominating imaginary half-line.

It follows that the projection of the common zeros onto the real base plane is locally a real analytic zero set. To check this, take a circle enclosing all common \(\lambda\)-roots locally over real bases and avoiding individual roots at the chosen base. On nearby complex bases the contour power sums of the individual zeros inside this circle give two monic polynomials by Newton's identities. Their resultant vanishes exactly on that projection on nearby real bases. If the projection contains an open set, the closure of its interior is still interior by each local real analytic identity theorem. Hence it would be the entire real base plane.

We exhibit a ray of large real bases outside this projection. Choose \(e\perp d\), \(|e|=1\), such that
\[
 (e\pm i d)\cdot(a_j-a_m)\ne0\quad(j\ne m),
 \qquad P_{jL_j}(e\pm i d)\ne0\quad(1\le j\le N).
\]
The first conditions omit at most finitely many directions. For the second, the projective points represented by \(e+id\) describe a nonconstant arc of the irreducible complex null conic as \(e\) ranges over the transverse circle. A nonzero homogeneous harmonic polynomial cannot vanish on the whole conic. Indeed it would be divisible by \(z\cdot z\); applying the Laplacian to \((z\cdot z)H\) for a degree-\(m\) homogeneous \(H\) gives \((4m+6)H+(z\cdot z)\Delta H\), so divisibility repeats to force zero. Equivalently, injectivity on the conic follows from the harmonic decomposition of homogeneous polynomials. The two signs also give the required nonvanishing for the conjugated polynomials.

Suppose \(b=Be\), \(B\to\infty\), admitted common roots. Put \(A=B+|s|+|t|\). If \(|B^2+(s+it)^2|\ge cA^2\) along a subsequence, all \(|r_j|\asymp A\). Each multipole is \(O(e^{k|t|}/A)\), and the same incident estimates exclude this case. Otherwise normalization by \(A\) and passage to a subsequence give \(s=o(B)\), \(t/B\to 1\) or \(-1\), and \(|r_j|=o(B)\) for every site. Indeed a normalized limit is null and its transverse coordinate cannot vanish since its three real normalized lengths sum to one. Choose the corresponding sign in \(e\pm id\).

When some \(r_j=0\), the differences \(Q_m-Q_j=2(z-a_j)\cdot(a_j-a_m)+|a_j-a_m|^2\) have order \(B\) for \(m\ne j\). At each lift the cleared numerator of either field is then a nonzero constant times \(P_{jL_j}(z-a_j)\) or its sharp, times the nonzero clearing powers at the other sites. This value is nonzero for large \(B\) by the selected direction. Now take all \(r_j\ne0\) and set \(L=\max_j L_j\). Some \(|r_j|\le e^{-\eta B}\) for a fixed sufficiently small \(\eta>0\) along a subsequence: otherwise every multipole is bounded by a polynomial in \(B\) times \(\exp((2L+1)\eta B+o(B))\), whereas the larger plane has modulus \(e^{k|t|}\). Fix such a site \(j\). Again \(|Q_m|\asymp B\) at all other sites, where the terms are at most a polynomial in \(B\) times \(\exp(C\sqrt B)\).

At site \(j\) the leading small-\(r_j\) Hankel pole in its highest nonzero degree has magnitude comparable to
\[
 B^{L_j}|r_j|^{-(2L_j+1)}
\]
for both fields and either sign. The limiting harmonic factors are nonzero, and lower angular degrees and lower pole orders contribute a vanishing ratio. On the lift solving the larger-plane equation, the \(j\)-th term must therefore be at least \((1-o(1))e^{k|t|}\) in modulus. In the smaller-plane equation, even on an independently chosen lift, its counterpart must be \(o(e^{k|t|})\), because the regular incident part and all the other sites obey that bound. Comparability is a contradiction. Thus sufficiently large bases on the chosen ray fail the projection test.

A zero surface patch with a rank-two point of its transverse projection would give an open set of common roots of \(G_+,G_-\). Otherwise \(d\) is tangent everywhere. The patch contains an axial segment over a base distinct from all the finitely many \(u_j\); this follows from the local flow of the tangent vector and the fact that an open surface cannot lie in finitely many lines. Its physical real-axial restriction is analytic on the whole line and would vanish identically, contradicting the plane and the decay of the remaining terms at real infinity. For \(N=0\) the same conclusion follows directly from the entire-field projection in reference 38. If (29) with \(g=0\) gave an exact exterior scattered-field representation with the sites inside the material, exterior uniqueness and continuity up to the wall would give the prohibited patch.

The archived M29 statement treats arbitrarily many real monopoles for the pure input; M1 treats finite multipoles at one center and gives an infinite-order spherical limit with a physical wall. The estimate here uses the presence of a *single finite-order pole* on a selected asymptotic ray and comparable leading coefficients for its two phases. A smooth wall source need not admit such a representation.

# Proposition 27. An exact return with the prescribed plane and the same radiation can lose both real zero walls

## statement

At each prescribed \(k,d\) there is a pair of strictly nested smooth bodies with matching data for an incidence containing two nonzero opposite atoms and a smooth density. On one complex axial loop the common total returns to the exterior germ \(p+s\), where \(p\) is the prescribed unit plane and \(s\) is the very same outgoing field as for the original mixed incidence of this construction. The returned germ extends on the real region containing the two walls and is bounded away from zero there. In particular the loop does not realize the original target.

## proof

Take \(k=1,d=e_3\) first, and write \(c=1/(8\pi^2)\). All angular functions below are also identified with measures against sphere area. We construct an outgoing field \(B_\nu\) with a prescribed additive period \(H\nu\) for any finite complex angular measure \(\nu\). Fix \(z_0=(L+ia)d\), with small real \(L>0,\ a>0\), and let \(0<\ell<a/4\). For \(\omega\in S^2\) take \(\sigma=1\) if \(d\cdot\omega\le0\) and \(-1\) otherwise. Put \(v=\sigma\omega\), \(m=v\cdot d\le0\), and \(d\mu=2i e^{i\omega\cdot z_0}\,d\nu\). On the real exterior of a fixed small ball take
\[
 B_\nu(x)=\int_{S^2}\int_0^\ell
      e^{i\sigma t}\Phi^+(x-z_0-tv)\,dt\,d\mu(\omega)
       +\int_{S^2}\int_0^\ell
      e^{-i\sigma t}\Phi^+(x-\bar z_0-tv)\,dt\,d\bar\mu(\omega).
 \tag{30}
\]
Use the roots continued from positive real distance at infinity. All the real branch disks of the elementary kernels are inside the small ball. On the exterior \(B_\nu\) is outgoing and solves Helmholtz; its FF4 far field \(L_\ell\nu\) is smooth, obtained by replacing each kernel centered at \(z'\) by \(e^{-i\theta\cdot z'}\). This real-linear map has total-variation norm at most \(16\pi e^{2a}\ell\). Conjugating (30) on the real exterior interchanges the two sets of centers and replaces outgoing by incoming kernels. The sine kernel identity thus gives \(B_\nu-\bar B_\nu=ic H(L_\ell\nu)\). The field and its derivatives of any fixed order on a separated wall collar, and its uniform norm on the exterior of a slightly larger core, are bounded by a constant times \(\ell\|\nu\|_{\rm TV}\).

To compute the return, start on \(x=\lambda d\) at large positive real \(\lambda=M\). Move to \(M+ia\), then horizontally to \(L+ia+r\), where \(0<r<\ell/4\). Traverse \(|\lambda-L-ia|=r\) once counterclockwise and retrace the stem. For the upper segment in (30) write \(w=x-z_0\), \(h=v\cdot w\), \(D=w\cdot w-h^2\), and
\[
 u_t=t-h+\sqrt{(t-h)^2+D}.
\]
Substitution changes its integral into \(e^{i\sigma h}/(4\pi)\) times an integral from \(u_0\) to \(u_\ell\) of \(e^{iu}\,du/u\) if \(\sigma=1\), or \(e^{iD/u}\,du/u\) if \(\sigma=-1\). In both cases a primitive is \(\log u\) plus a single-valued holomorphic function for \(u\ne0\), by expanding the exponential. On the axial line write \(\tau=\lambda-L-ia\). The arriving sheet gives \(u_0=(1-m)\tau\). The upper endpoint root is \(\sqrt{\ell^2-2\ell m\tau+\tau^2}\), with value \(+\ell\) at \(\tau=0\) by continuation along positive real \(\tau\). Its zeros are at distance \(\ell\) from zero, so \(u_\ell=2\ell+O(r)\) there uniformly in \(-1\le m\le0\). Only \(u_0\) winds, once. The increment is \(-i e^{i\omega\cdot(x-z_0)}/2\).

For the conjugate segment replace \(\tau\) by \(\tau+2ia\). Its endpoint radical branch points lie outside the little disk, and both endpoints stay nonzero there. For \(-1<m\le0\), a zero endpoint would require \(D=(1-m^2)(\tau+2ia)^2=0\). At \(m=-1\) the endpoints on the arriving sheet are exactly \(2(\tau+2ia)\) and \(2(\tau+2ia+\ell)\). The far vertical stem avoids the endpoint branch points, and the horizontal stem of this lower term stays at imaginary height \(2a>\ell\) in its shifted coordinate. There is no lower increment. On the upper horizontal stem at \(\tau>0\) both endpoint roots are positive. These nonvanishing and winding statements on the compact paths hold uniformly over the closed backward hemisphere, and persist on nearby spatial germs. The explicit primitives therefore continue the integrals over the finite angular measure and give the entire increment \(H\nu\) after returning to the exterior base. The calculation retains the logarithmic term even when both endpoint radicals return to their original signs.

Take \(s_0=e^{i|x|}/|x|\), with \(F_0=4\pi\), and \(\beta=(\delta_d+\delta_{-d})/2\). Fix small nonzero real \(\epsilon\). In the real Banach space of finite complex measures solve
\[
 \nu=\delta_d-\epsilon\beta+\tfrac{ic}{2}(F_0+L_\ell\nu).
\]
The displayed bound on \(L_\ell\) makes this a contraction for sufficiently short \(\ell\), and \(\|\nu\|_{\rm TV}\) stays bounded as \(\ell\) decreases. Set \(s=s_0+B_\nu\), \(F=F_0+L_\ell\nu\), \(\alpha=\epsilon\beta-icF/2\). The physical real-space field
\[
 U=H\alpha+s=\epsilon\cos(d\cdot x)+\Re s
\]
has the two complete smooth zero walls by the same implicit-function and shell-sign argument as Proposition 25. Indeed for small \(\epsilon\) and then small \(\ell\) it is uniformly close with its first derivatives on the relevant collars to \(\cos |x|/|x|\). Choose the whole source core strictly inside the inner wall. Exterior Dirichlet uniqueness gives \(s\) as the true common scattered field, hence also the full physical wall representations, for \(\alpha\). The sign-definite shell still gives a one-dimensional complex relative kernel. Equation (30) supplies a continuation of this actual exterior germ; it does not require continuation of a conormal density off its real wall.

On the described loop \(s_0\) returns unchanged because the contour stays away from its axial pole at zero, and \(U\) gains \(H\nu\). Since \(\alpha+\nu=\delta_d\), the new germ is precisely \(p+s\). On real space \(p+s_0\) has no zero: equality of the moduli would require \(|x|=1\), and the phase difference \(1-d\cdot x\in[0,2]\) cannot be an odd multiple of \(\pi\). It has a positive lower bound outside any fixed ball about zero, by compactness and its behavior at infinity. Choose such a ball containing the entire core and strictly inside the first nodal wall. The uniform exterior estimate for \(B_\nu\) gives a strictly positive lower bound for \(p+s\) on the complement for small \(\ell\). This includes both real walls. Finally take \(y=kOx\), \(Od=e_3\); the physical incidence on the returned branch is \(e^{ikd\cdot x}\) with coefficient one, and the FF4 patterns transform by \(F(O\theta)/k\). The original two bodies in this construction have matched data only at the specified mixed input and its scalar multiples.

# Proposition 28. Passage of a physical zero surface across an extendible grazing contact

## statement

Consider a physical complexified zero hypersurface issuing from a real patch of \(U_A\) in its own fluid. On the cover of the actual real source, follow the common zeros of \(U_A\) and its sharp reflection. Suppose a sequence on this hypersurface reached from that patch approaches a target \(z_*=x+iv\), \(v\ne0\), whose characteristic circle \(C_*\) is in \(\overline{G_A}\). Assume that at every point of \(E_*=C_*\cap\partial A\) the fluid field has a real Helmholtz extension through the wall. Then the hypersurface can be carried to a holomorphic common-zero germ over \(z_*\). For the nonvertical common curve and first projection endpoint in the oblique cap result of references 45–46, its projection continues past that endpoint on this replacement representation.

In particular the real extension condition is satisfied for an actual equal-data pair if every contact point lies in \(G_B\) and its \(A\)-fluid side near that point belongs to the unbounded common fluid. Other intersections of the same characteristic circle with \(\partial B\) do not enter this criterion.

## proof

Write \(s=U_A-p\). On a compact neighborhood of \(E_*\) in the wall one can glue the local extensions of \(s\) into a thin normal collar. To see this, choose small surface charts with a common normal coordinate and shrink their heights over a finite subcover. On any overlap restrict to the product of the overlapping bases and a common normal interval. Each component of this product meets the fluid half-collar, where both extensions are the physical \(s\). Unique continuation gives compatibility. In the equal-data case in the statement use \(U_B-p\) in the local extension, since Rellich gives agreement on the indicated fluid sides.

Take a smooth nonnegative function \(\beta\) on the wall supported in this collar base and positive on \(E_*\). Move the wall to
\[
 \Gamma'=\{y-\epsilon\beta(y)\nu_A(y):y\in\partial A\}.
\]
For small positive \(\epsilon\) this is an embedded normal graph bounding a subdomain of \(A\), and \(s\) solves the outgoing Helmholtz equation in the entire exterior of that subdomain. Green's representation there is
\[
 s(x)=\int_{\Gamma'}\!
 \left[s(y)\,\partial_{\nu_y}\Phi^+(x-y)
             -\Phi^+(x-y)\,\partial_{\nu_y}s(y)\right]dS_y .
 \tag{31}
\]
Here \(\nu\) points out of the smaller domain. The exterior Green formula follows by integration on a large exterior annulus enclosing \(x\), excision at \(x\), and outgoing radiation. Its conjugate uses the incoming kernel and both conjugated Cauchy traces. The moved surface has no imposed zero trace.

Every source-free path starting in the real \(A\)-fluid has all its characteristic circles there. Each circle is connected, varies continuously through its point degeneracy, and cannot change complement component without touching the old wall. Thus these paths avoid every real source location throughout the inward isotopy to \(\Gamma'\). In particular the windings modulo two of the squared distances along each closed path are identical for corresponding points of the old and new surfaces. The continuation cover reached from the initial old germ therefore maps to the new one. The two representations of each field agree initially, so their germs agree along the common paths. This accounts for both Cauchy terms in (31) when the old source is encountered.

The limit circle is disjoint from \(\Gamma'\). Points which were in contact have moved strictly into \(A\), and the rest of the old wall outside the support of the change already missed the circle. Compactness gives a neighborhood of \(z_*\) free of all the new source cones. On each arriving lift the kernels in (31), including their normal derivatives, are holomorphic throughout a smaller such neighborhood. There are at most two local lifts since \(\Gamma'\) is connected. Take a subsequence on one lift.

For the irreducible ambient zero hypersurface through the starting patch, its image under continuation lies in the common irreducible component through that germ on the new cover. Indeed the preimage of this closed analytic component is analytic and contains the initial open hypersurface germ. At a starting top graph with nonzero transverse derivative the component has dimension two, as in reference 45. Closedness puts the subsequence limit on the new component, giving a common analytic hypersurface germ at that contact. The same argument for the irreducible nonvertical curve on the complex two-plane puts its limiting point on the new curve. The projection to its base coordinate is open there by the open mapping theorem on a local normalization of a nonconstant branch. The old interval endpoint is now interior to the projection. If working with a hypersurface whose initial zero has multiplicity, apply the argument to a chosen irreducible component through that hypersurface germ.

References 45–46 establish confinement and signed limiting contact equations on a separated support cap, including for crossing pairs. The author calculation in reference 47 uses integration by parts to obtain compatible derivatives of all orders and a common formal divisor at a smooth grazing. The additional real extension condition here gives actual holomorphic germs on the replacement cover. In strict nesting, the enclosing obstacle's own fluid provides no extension through the inner wall. A collar available at one contact also gives no control at a deeper collision.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
