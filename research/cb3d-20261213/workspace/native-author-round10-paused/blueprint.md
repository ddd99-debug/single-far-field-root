# Working draft on the single-plane-wave obstacle problem

**Status.** The unrestricted alternative is open. References 31–36 give independent verdicts for the localized smooth-generic singleton theorem, its separate constructive counterpart, and the stated toroidal sector divergence. References 38–43 supply independent checks for the single-obstacle orbit, for parity along a source-free wall, and for the indicated nested tangential contacts. References 45–48 give checked signed-contact and full formal-divisor conditions on oblique support caps. References 49–52 check restrictions for thin real source sets and algebraic wall patches. Reference 53 gives a thick-body loop countertest, and references 54–55 and 57–58 independently check the absolute and distributed one-reference capacity conditions. Proposition 39 gives a two-body condition on the material intersection when the fields agree throughout the joint fluid. Reference 56 gives an author-side leading-source estimate. References 59–60 check convex comparisons at high frequency, and 61–62 check an axial line-source classification. References 63–64 check small capacity of the shared material together with all hidden chambers. References 65–66 check an obstruction for at most three positive longitudinal spectral levels, and references 67–68 check complementary enclosing screens. References 69–72 check the finite axial and finite-isometry restrictions. References 73–74 check thin-ring identification at unbounded major radius. References 75–76 check a planar crack-edge test and its thick-body gap. Proposition 48 gives the full phase-gradient dichotomy on any actual bounded common chamber by recurrence of the physical current. Proposition 47 shows that any algebraic relation between two physical phases on an open fluid patch forces a constant real-linear relation of the actual fields. Propositions 45–46 analyze real amplitude correction under inversion and determine when two physical fields can have projectively related phases in a hidden chamber. Propositions 43–44 couple ordinary inner-wall grazes and transverse outer-source punctures on actual circles of a hypothetical strictly nested pair. Propositions 41–42 show how the outgoing interference pattern fixes a local field from its intensity and why different intensities are necessary in a hidden chamber when the shared material has small diameter. Propositions 35–36 give a genuine grazing set with nonisotropic field gradients and, at nonumbilic caps, positive area on the actual source wall. Propositions 33–34 establish strict nesting at distinct projective amplitudes, an upper bound on one physical ray, and the exact quadratic form between consecutive levels. Propositions 29–32 select a limiting sign on an open contact family, compute the two true null-line jets at their real anchors, and constrain the normalized field in the fluid. Propositions 21–28 examine the cuts of the actual layers, axial continuation on a closed smooth obstacle, and the full relative scattering kernel on a nested pair, finite multipoles at several real centers, a returned field with the prescribed plane and the original radiation, and local passage of the zero surface across an extendible contact. Propositions 12–20 below concern fixed physical fields. They give restrictions on the convex carrier, the actual Cauchy sources of hidden chambers, shell source replacement, and angular dependence. Corollary 13a exhibits a singleton fiber with arbitrarily many apparent cap heights. The sharp two-sheet construction in Proposition 14 supplies no second sound-soft wall. The earlier finite-fiber, Cauchy-pencil, confocal, and toroidal finite-observation arguments are retained. There is no original-level verifier verdict.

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

References 45–46 establish confinement and signed limiting contact equations on a separated support cap, including for crossing pairs. Reference 47, independently checked in 48 with 45 as its premise, uses integration by parts to obtain compatible derivatives of all orders and a common formal divisor at a smooth grazing. The additional real extension condition here gives actual holomorphic germs on the replacement cover. In strict nesting, the enclosing obstacle's own fluid provides no extension through the inner wall. A collar available at one contact also gives no control at a deeper collision.

# Proposition 29. The two entire defects have no common formal hypersurface at any complex point

## statement

Let \(H(z)=a e^{ikd\cdot z}+H_g(z)\), \(a\ne0\), \(g\in L^1(S^2)\), and \(H^\sharp(z)=\overline{H(\bar z)}\). Their common zero set \(\mathcal Z\) in \(\mathbb C^3\) projects properly with finite fibres onto its image in the **complex** transverse base \(\mathbb C^2\), in direction \(d\). It has complex dimension at most one. At every complex point the two germs have no common nonunit formal divisor. In particular \(H\) cannot vanish to infinite order on a smooth real surface at even one of its points.

## proof

Write \(z=b+\lambda d\), \(b=u+iv\) in the complexified transverse plane, \(\lambda=s+it\). On each tube \(|v|\le M\), at \(t=-T\) the error in the normalized \(H\) from its plane is bounded by
\[
 e^{kM}\int_{S^2}|g(\omega)| e^{-kT(1-d\cdot\omega)}\,d\sigma(\omega)=o(1).
\]
The estimate is uniform in \(u,s\); the corresponding estimate holds for \(H^\sharp\) at \(t=T\). On \(|v|\le M,\ |t|\le T\), the imaginary-translation weights form a compact family in \(L^1\). Their spherical Fourier integrals tend uniformly to zero as \(|u+sd|\to\infty\), by finite spherical-harmonic approximation and uniform decay for each fixed harmonic. The plane is bounded away from zero on the strip. Thus \(\mathcal Z\) is bounded on each tube, and its preimage over any compact set of complex bases is compact. Each individual function has a nonzero vertical slice at every complex base by its dominant half-line estimate, so the fibres of the joint zero set are finite.

At any complex \(b_0\), enclose all common axial roots over a neighborhood in a circle free of both individual zeros at \(b_0\). The power sums computed by the argument principle give two monic root polynomials with coefficients holomorphic in \(b\), as in the real-base proof of reference 38. Their resultant \(R(b)\) cuts out the projection locally. That projection excludes all sufficiently large real \(b\). If it had interior, the identity theorem at every boundary point of its interior would make the interior closed in \(\mathbb C^2\). Consequently no such local resultant vanishes identically.

At a common root the respective root polynomials agree with \(H,H^\sharp\) up to local analytic units. Indeed each contains the distinguished Weierstrass factor for this root, and all its remaining factors are locally nonvanishing. The nonzero \(R(b)\) belongs to the resulting local ideal by the polynomial resultant identity. The quotient of the formal local ring by the two germs is therefore finite over the two-variable formal base ring, by division by the distinguished polynomial, and is annihilated by \(R\). Its Krull dimension is at most one. If a nonunit divided both germs, this quotient would surject onto the quotient by its principal ideal, of dimension two. This also gives the asserted bound on the local analytic dimension. In particular \(\mathcal Z\) has real Hausdorff dimension at most two, by local parametrization of complex analytic curves. Finally an infinite-order zero of the trace on a smooth real graph would put its real formal defining function into both germs as a factor, by formal substitution in graph coordinates. This is impossible.

# Proposition 30. The sign on a measured family of grazing contacts

## statement

Suppose an original equal-data pair has a support gap in one of the directions of references 45–48. Let
\[
 E=2p+\frac{ik}{8\pi^2}H F
\]
be its measured entire defect. At every forced grazing target above the separated cap, a common formal factor on one limiting sign cannot be a common factor on the reversed sign. On a smaller nonempty open three-parameter block of the family of reference 47, every one of its indicated grazing targets admits exactly one compatible root sign for the simultaneous zeroth-order cancellations. The opposite sign has a uniform positive lower bound for the sum of the moduli of its two field values on this block.

## proof

The contact circle \(C\) is centered at \(x\) with \(x\cdot n>h_A(n)\). If the whole circle belonged to \(\Gamma_A\), averaging its points would give \(x\cdot n\le h_A(n)\). Thus \(K=C\cap\Gamma_A\) is a proper closed subset of the circle. The complement of \(K\) in the connected wall is connected. Here is a direct argument including contacts along arcs. Near the preimage of \(K\) in a parametrization of the circle, compose that parametrization with nearest-point projection onto \(\Gamma_A\). On \(K\) the composition is injective and its derivative is nonzero since the circle is tangent to the wall. It is an injective immersion on some neighborhood of this compact preimage. Otherwise a sequence of double points on successively smaller neighborhoods would limit to a double point on \(K\) or contradict local injectivity at a common limit. Omit a parameter outside \(K\) and cover \(K\) by the interiors of finitely many disjoint compact arcs in this neighborhood. Their projections are disjoint embedded arcs containing \(K\). The complement of finitely many disjoint such arcs in a connected closed surface is connected and dense, as paths can be detoured around each arc in a disk. Adding back the points outside \(K\) preserves connectedness.

The limiting continuous roots on \(\Gamma_A\setminus C\) can consequently differ only by a common sign. On sign reversal the two full formal field jets \(J^+,J^-\) change to \(E-J^+, E^\sharp-J^-\), with \(E,E^\sharp\) here interpreted by their Taylor series at the target. This follows from the entire difference of the Green exponentials, as in Proposition 23, on the prelimit cover, and then from the same-sequence derivative limits of reference 47. Any formal factor shared by both pairs would divide both entire defects. Proposition 29 excludes it.

The contact construction of references 45 and 47 supplies a bounded target region over a compact subblock of eligible directions \(e\) and transverse offsets \(w\), with \(|\Im z|\) bounded below and \(d\cdot e\) bounded away from zero. Its map \(z\mapsto(e,w)\) is Lipschitz on the separated orientation pieces, and the attainable parameters include an open three-dimensional block. The compact subset of this region where \(E=E^\sharp=0\) has real Hausdorff dimension at most two by Proposition 29. Its parameter image is compact with empty interior. Choose a smaller open block with compact closure avoiding the image. On the compact target box over that closure, \(|E|+|E^\sharp|\) has a positive lower bound. At each indicated target the two true integrals vanish after subtraction of their incident terms on one limiting sign. Their reversed values are \(E,E^\sharp\). This gives both the claimed uniform bound and uniqueness of the sign.

The premises used here are the checked results in 45–46 and 47–48. The first gives the signed limiting equations at a real exterior tangency of the actual conormal layer for a separated support cap, including crossing pairs. The second gives positive three-dimensional content, the displayed parameter recovery, and a full common formal divisor for the two physical one-sided jets, conditional on the first. The sign test does not produce a continuation path through a nonextendible part of the source.

# Proposition 31. The physical null-line jet at a real wall point

## statement

Fix an original wall point \(y\), its outward unit normal \(\nu\) and a unit tangent \(u\). On the complex line \(z=y+\tau(\nu+i u)\), the Kelvin inversion of the real wall describes the possible further source contacts. The true outgoing and reflected fields have holomorphic restrictions to regular portions of this line, even though \(Q_y(z)=0\) there. On the branch adjacent to small positive \(t\), the actual field \(U\) has the expansion
\[
 U(y+t\nu+it u)=t^m P_m(\nu+i u)+O(t^{m+1})\qquad(t\downarrow0),
 \tag{32}
\]
where \(P_m\) is its first nonzero homogeneous Taylor term from the real exterior. In particular its value is \(tq(y)+O(t^2)\) when \(q(y)\ne0\). The full reversed field \(E-U\) also has a finite first order and obeys (32) with its own leading polynomial. For each \(y\) only finitely many tangent directions can kill the displayed leading polynomial on either sheet.

## proof

Put \(I_y(Y)=(Y-y)/|Y-y|^2\), \(P(Y)=(\nu+i u)\cdot I_y(Y)\), \(w=1/(2\tau)\). For \(Y\ne y\),
\[
 Q_Y(z)=2\tau |Y-y|^2(w-P(Y)).
\]
Thus the circle with anchor \(y\) corresponds under inversion to the straight line \(P=w\). Outside the closed projection of the punctured wall, on a compact subdisk of \(\tau\ne0\), the kernel is bounded by \(C/|Y-y|\). This is integrable on a smooth surface. An arriving sign away from the anchor extends holomorphically on a smaller disk, uniformly for the nonzero factored radical. Morera's theorem gives holomorphy of each integrated field there. The projection near \(y\) has bounded real part by the smooth graph Taylor formula, as does the rest of the punctured wall by compactness; sufficiently small positive \(\tau\) therefore belongs to the regular right-hand region in \(w\).

For such real \(t>0\) the closed ball of radius \(t\) centered at \(y+t\nu\) lies in the own fluid except at \(y\), by the local exterior ball property with a smaller radius. For \(V=U\) or \(V=E-U\), let \(f_t(\omega)=V(y+t\nu+t\omega)\). The regular ball expansion evaluating \(V(y+t\nu+i a t u)\) multiplies its boundary spherical harmonics of degree \(l\) by \(j_l(i a kt)/j_l(kt)\) and evaluates them at \(u\), for \(0\le a<1\). This follows from separation of the regular Helmholtz solution into spherical harmonics and analytic continuation along the radial variable. For small \(kt\), the power series for the regular spherical Bessel functions is \(j_l(z)=z^l(1+O(|z|^2/(2l+3)))/(2l+1)!!\), uniformly in \(l\) in a fixed small disk. The multipliers are uniformly bounded through \(a=1\); evaluation is uniformly bounded on \(H^3(S^2)\) by the addition theorem. The limit agrees with the physical grazing integral on its arriving sign. Before contact the characteristic circles are inside the real exterior ball. At contact the kernel is uniformly integrable as in reference 45. The reversal follows by subtracting from the entire \(E\).

For the actual exterior field the finite boundary order follows from the full boundary-order lemma in reference 17: a nonzero real Helmholtz solution smooth up to a one-sided smooth graph and zero on that graph has a nonzero finite-order derivative at each graph point. Apply it to a nonzero real component on the connected own fluid. The reversed field cannot be flat either, since its trace equals \(E\) on the smooth wall and Proposition 29 excludes an infinitely flat trace there. The first nonzero homogeneous Taylor term \(P_m\) is harmonic by the Helmholtz equation. Taylor expansion on the real tangent spheres gives \(f_t=t^mP_m(\nu+\omega)+O_{H^3}(t^{m+1})\). The polynomial trace has degrees at most \(m\); the corresponding multipliers at \(a=1\) tend to \(i^l\) with error \(O(t^2)\). The harmonic polynomial on the unit ball with that boundary trace is \(P_m(\nu+x)\). Evaluation at \(x=iu\) gives (32). The final finite-exception statement for \(m>0\) follows because a nonzero homogeneous harmonic polynomial cannot contain the complex null conic, by the divisibility and Laplacian argument in Proposition 26. The projective points \(\nu+i u\) form a nonconstant arc of that conic. The case \(m=0\) has no exceptional directions.

# Proposition 32. Rank of the normalized pure total field in the true fluid

## statement

For every original obstacle the map \(x\mapsto e^{-ikd\cdot x}U_D(x)\) to \(\mathbb C\) has real rank two on an open dense subset of its connected own exterior. The same holds in any open part of a true matched shell. In particular no real scalar level coordinate can parametrize this full normalized field on an open cell.

## proof

Put \(a(\theta)=1-d\cdot\theta\) and \(\tau=r a(\theta)\) away from \(\theta=d\). With \(W=p^{-1}U_D\) and \(A(\theta)=a(\theta)F_D(\theta)\), the true FF4 representation gives
\[
 W=1+\frac{e^{ik\tau}}{4\pi\tau}A(\theta)+e^{ik\tau}O(\tau^{-2}).
\]
The factored remainder and its angular derivatives at fixed \(\tau\) are \(O(\tau^{-2})\) on each compact angular chart away from \(d\), and its \(\tau\)-derivative is \(O(\tau^{-3})\). These estimates follow by Taylor expansion in \(1/r\) of the compact whole-wall kernel after removing \(e^{ikr}/r\). For any real angular tangent vector \(X\),
\[
 \Im\big(\overline{\partial_\tau W}\,\partial_XW\big)
   =-\frac{k}{32\pi^2\tau^2}\,X(|A|^2)+O(\tau^{-3}).
\]
The nonempty actual body has nonzero far field by Rellich and its unit-plane trace condition. Since \(A(d)=0\) and \(A\) is nonzero somewhere, there is a chart and a direction where \(X(|A|^2)\ne0\). There \(W\) has rank two for large \(\tau\). Its real Jacobian minors are analytic on the connected own exterior and therefore cannot all vanish on any nonempty open set. A representation \(W=G(h)\) by a differentiable curve \(G\) and one differentiable real parameter \(h\) would have rank at most one.

# Proposition 33. Strict inclusion and a finite upper bound along a complex line of far fields

## statement

Fix a nonzero attainable FF4 pattern \(F\) at the prescribed unit plane. For every physical body on its complex line write \(F_j=\gamma_j F\), \(a_j=-1/\gamma_j\), and \(v_j=s_j/\gamma_j\). Bodies with different \(\gamma_j\) are strictly nested. For any member \(A\), only finitely many members contain \(\overline A\) in their interiors. The entire complex line contains at most countably many physical bodies. If there are infinitely many different \(\gamma_j\), they can be ordered in a strictly descending chain.

## proof

A zero pattern would give \(s_j=0\) in the own exterior and \(p=0\) on the wall, so all coefficients are nonzero. The normalized waves have the same outgoing far field and hence agree in the unbounded common exterior \(E\). At an exposed point belonging to both walls, their continuous limits would be \(a_i p=a_j p\). This gives \(a_i=a_j\).

Suppose the coefficients differ. The visible part \(\Gamma_i\cap\partial E\) of either wall \(\Gamma_i\) is closed. Every point of it lies in the other body's exterior. In a ball missing the other body the fluid side of \(\Gamma_i\) is connected, meets \(E\), and hence lies in \(E\). This proves openness in \(\Gamma_i\). Each visible wall is therefore visible in full. If only \(\Gamma_j\) is visible then \(\partial E=\Gamma_j\), and connectedness of \(G_j\) gives \(E=G_j\). As \(\Gamma_j\subset G_i\), we obtain \(\overline D_i\subset D_j\).

If both walls are visible, they are disjoint and each lies outside the other body. Separation by each complete one-sided connected wall then gives disjoint closures. Their common exterior is connected. For example, a path avoiding one body can be rerouted around the other along its connected exterior collar, chosen disjoint from the first. One can take a transverse path with finitely many boundary intersections before rerouting. The two normalized fields consequently glue across their whole overlap to an entire outgoing Helmholtz field, which must vanish. This contradicts its nonzero far field.

Use the material-outward normal on each wall. Integration over a wall carrying \(v_j=a_jp\) gives
\[
 Q=\int_{\Gamma_j}(\bar p\,\partial_\nu v_j-v_j\partial_\nu\bar p)\,dS=-F(d),
 \qquad
 P=\Im(\bar a_j Q)=\frac{k}{16\pi^2}\|F\|_{L^2(S^2)}^2>0.
\]
For the first identity, extend \(v_j\) by \(a_jp\) inside its body and take the outgoing far field of its single-layer representation. The term from the normal derivative of \(p\) integrates to zero since \(\int_{\Gamma_j} d\cdot\nu=0\). For the second, integrate the imaginary outgoing flux on a large sphere. In particular \(Q\ne0\).

Fix \(A\) and use \(v_A\) in its entire own fluid. There the real function
\[
 R(x)=P+\Im\big(\bar Q\,e^{-ikd\cdot x}v_A(x)\big)
\]
tends uniformly to \(P\) at infinity. At every enclosing physical wall it vanishes, by the two flux identities and agreement of the normalized fields outside that wall. It also vanishes on \(\Gamma_A\). If \(f=p^{-1}v_A\), then \(\Delta f+2ik\partial_d f=0\). Applying \(\Delta-2ik\partial_d\) shows that \(R\) satisfies \((\Delta^2+4k^2\partial_d^2)R=0\).

Choose a supporting point of \(A\) in a direction \(n\). A wall patch about it is the last intersection graph \(y=b+g(b)n\) above a transverse disk. Indeed the graph property holds at the support point, and compactness excludes other hits above it in a sufficiently small disk. Every ray \(y+tn\), \(t>0\), above that patch is in \(G_A\). At some \(y\) in each such patch a finite derivative of \(R(y+tn)\) at \(0^+\) is nonzero. Otherwise all these derivatives vanish everywhere on the patch. Differentiation in \(b\) makes all mixed jets vanish. Zero extension across the patch solves the same constant-coefficient elliptic equation in a neighborhood, thus is real analytic and vanishes there. Continuation in \(G_A\) contradicts the positive limit \(P\).

For such a \(y\), the positive real zeros on the ray are finite. They cannot accumulate at zero by the nonzero derivative, at an interior point by analyticity, or at infinity by the limit \(P\). Each enclosing body supplies its last-intersection zero on the ray. Two distinct coefficients cannot give the same last point because the fixed \(v_A/p\) there would take two different values. The possible coefficients are finite, and the complete fixed-pattern theorem C023, references 25–26, gives finitely many bodies for each. Finally choose one representative of each coefficient. Their volumes are strictly ordered and each has only finitely many greater ones. The number of greater elements gives an injection into the nonnegative integers. This proves countability and the asserted order.

# Proposition 34. The Helmholtz quadratic form between projectively matched walls

## statement

For finitely many strictly nested projective representatives with consecutive distinct coefficients, write \(a_j=a_*+t_j Q\), \(t_j\in\mathbb R\), in order from the inside to the outside. On functions taking a constant multiple \(r_jp\) on each successive wall there is an explicit finite-dimensional subspace on which the Helmholtz quadratic form is
\[
 \sum_j\frac{|r_{j+1}-r_j|^2}{t_{j+1}-t_j},\qquad r_0=r_N=0 .
\]
If a single coefficient is repeated at the ends of a shell, the quadratic form vanishes on the field \(v-a_jp\) there.

## proof

The imaginary flux identity fixes \(\Im(\bar a_j Q)\) for every \(j\), giving the real coordinates \(t_j\). Write \(v\) for the innermost normalized scattered field. It continues through each outer wall with the correct exterior trace. On a shell the sesquilinear Helmholtz energy of \(p\) with \(v\) is zero by Green's formula applied with \(\partial_\nu p=ik(d\cdot\nu)p\) and the constant multiples on the boundary. The energy of \(p\) is zero pointwise. That of \(v\) is
\[
  (\bar a_{j+1}-\bar a_j)Q=|Q|^2(t_{j+1}-t_j).
\]
Here \(\int_{\Gamma_j}\bar p\,\partial_\nu v=Q\) follows from the first flux identity above. Hence the energy of \(x_jp+y_jv\) on the shell is \(|y_j|^2|Q|^2(t_{j+1}-t_j)\). For distinct levels choose \(y_j=(r_{j+1}-r_j)/(a_{j+1}-a_j)\) and \(x_j=r_j-y_ja_j\). The matching traces give a single \(H^1\) function on the chain, whose zero extension is in \(H^1_0\) of a containing ball. Summing gives the displayed form. In particular the number of negative increments is at most one more than the number of Dirichlet eigenvalues of that ball below \(k^2\), with multiplicity. Indeed increments supported on the negative edges and summing to zero form a negative subspace of dimension one less than their number when that number is positive. For a repeated coefficient the separate energy calculation gives zero directly, as does the shell Dirichlet eigenvalue equation. It gives no contradiction to the original equality.

# Proposition 35. Actual grazing contacts with nonisotropic field gradients

## statement

In the support-gap configuration of references 45–48, each regular physical cap germ has genuinely reached contacts with a real-source footprint of positive one-dimensional Hausdorff content. At these contacts both lifted field gradients have nonzero bilinear square. The union obtained by varying the cap germ has positive three-dimensional Hausdorff content in target space. The contacts here may be limits over an arbitrarily narrow complex strip about a real support ray. They need not be endpoints with a real ray parameter.

## proof

We first give a local holomorphic support function for an individual touched real source \(y\). At a nonreal exterior grazing circle choose an orthonormal frame \(\nu,\tau_0,\sigma_0\) at \(y\), with \(\nu\) material-outward, and put
\[
 \tau(\theta)=\cos\theta\,\tau_0+\sin\theta\,\sigma_0,\qquad
 z=y+\lambda(\nu+i\tau(\theta))+u(\nu-i\tau(\theta)).
\]
At grazing \(u=0,\ \lambda\ne0,\ \theta\) is real. The three complex parameter derivatives are independent there. In neighborhoods of this pair the parameters are holomorphic in \(z\) and smooth in the real source \(y\), with \(Q_y=4\lambda u\).

Write \(\theta=\alpha+i\beta\). At \(u=0\) the characteristic circle passes through \(y\) and an oriented unit tangent has normal component \(\tanh\beta\). Indeed its direction is \((\sigma_\alpha+\sinh\beta\,\nu)/\cosh\beta\), where \(\sigma_\alpha=\nu\times\tau(\alpha)\). For \(u\) near zero take the point \(c\) on the circle nearest \(y\); it is smooth in these local parameters by orthogonal projection onto the circle plane and radial normalization. Its exterior signed distance obeys
\[
 \delta(c)\le 2\Re u+C(|\beta||u|+|u|^2).
\]
At \(\beta=0,\ u=0\) differentiating \((z-c)^2=0\) gives \((\nu+i\tau)\cdot dc=2du\), while \(c=y\) for all \(\beta\) when \(u=0\). This proves the estimate. The arclength derivative \(g\) of the signed distance at \(c\) is \(\tanh\beta+O(|u|)\). A point at arclength \(-a g\), for fixed small \(a>0\), has distance at most \(\delta(c)-a g^2/2\), by the uniform second derivative bound. The entire physical circle is on the exterior side. Combining these inequalities gives \(\Re u\ge-C'|u|^2\), hence \(\Re u\ge-2C'(\Im u)^2\) after shrinking the chart. For fixed large \(D\),
\[
 H_y(z)=u-Du^2
\]
has positive real part on nearby source-free physical targets and vanishes where this circle touches \(y\). These local estimates work at each point of a multiple contact. They imply \(|H_y(z_*)|\le C|y-y_*|\) when \(z_*\) touches a nearby \(y_*\).

Use the normalized analytic curve from reference 45 in \(z=b_0+\zeta n+\lambda_1 e\), \(n\perp e,\ d\cdot e\ne0\), issuing from the genuine outer-wall cap with \(\partial_e U^\pm\ne0\). Its points lie on the same ambient common divisor by reference 47. The projection to \(\zeta\) is locally regular at the initial germ. Choose a thin rectangle \(L<\Re\zeta<R,\ |\Im\zeta|<s\) with \(L<0\) retaining a strict real support gap. All common zeros in this strip are bounded by the estimate in reference 45. Indeed along any unbounded sequence that estimate would force \(|\Im z|\) comparable with \(|z|\); bounded \(\Im\zeta\) would give \(\Im z/|\Im z|\to\pm e\) on a subsequence, contrary to its bound for \(|d\cdot\Im z|\). Choose \(R\) beyond that bound. A terminal source hit has \(|\Im z|\) bounded below by the support gap.

Starting in the regular germ, make the following mean-value walk on the normalized curve. From a regular point take the inverse over a disk about its projection contained in the rectangle, with radius one quarter of the supremal such inverse radius (truncated at a fixed positive number). Pick a uniform point on its boundary and continue. The countably many critical and singular projection values are avoided almost surely. Move the starting point slightly within the cap germ if needed. Both coordinates \(\zeta,\lambda_1\) are bounded complex martingales and converge. Their summed expected squared increments are finite by the \(L^2\) martingale identity. The disk radii therefore tend to zero and the conditional \(L^2\) oscillations of \(\lambda_1\) on their circles tend to zero almost surely. The rescaled inverse is bounded on a disk of twice the step radius. Cauchy's estimate upgrades this to vanishing sup oscillation, also inside each step disk.

An excluded projection value \(a\) has zero probability as a limit, by the positive superharmonic barrier \(\log(C/|\zeta-a|)\). At a source-free interior limit over a regular value, local closedness of the analytic curve, its finite physical lifts in a neighborhood, and regularity of the projection give inverse disks of a fixed positive radius on a subsequence. Consequently every interior limit, outside a null event, hits a real source and is approached on the true common divisor. The Lebesgue mean-value identity for
\[
 \sinh\big(c(\Re\zeta-L)\big)\cos(c\Im\zeta),\qquad c=\pi/(2s),
\]
gives positive probability to interior limits. This function is positive at the start and zero on the three reachable rectangle sides.

Any fixed polynomial \(g\) in finitely many holomorphic jets of \(U^+,U^-\) that is nonzero at the start stays nonzero at almost every interior terminal contact. Its absolute value is uniformly bounded on the strip by compactness and the integrations by parts and uniform integrability of reference 47. For \(M>\sup |g|\), the nonnegative supermartingale \(-\log(|g|/M)\) has finite limiting value almost surely. Take both \(\partial_e U^\pm\) and both \(\nabla U^\pm\cdot\nabla U^\pm\) as the tested polynomials. They are nonzero at the real cap because its nonzero normal derivatives have real unit normal there. All terminal jets are limits along the same physical lift after subsequence. Their common formal factor follows by the rank argument of reference 47.

At each interior terminal choose a touched source, for example by successive lexicographic minimization on the compact contact set. This choice can be made measurable since the contact relation is closed on compact subcharts. A positive part of the terminal law belongs to one of the smaller product charts for \(H_y\) above. On this event all sufficiently late step disks stay in the larger chart. By a countable restriction retain positive terminal mass with a fixed such starting index \(j\) and \(\inf_y|H_y(z_j)|>1/N\) on the compact smaller source chart, for some fixed \(N\). This infimum is positive at any source-free \(z_j\) in the chart. For \(y\) there and small \(r>0\) the positive harmonic function
\[
 \Re\frac{a r}{a r+H_y}
\]
is bounded by one on the source-free chart and is at least \(1/2\) at terminals with source in \(B(y,r)\), for a fixed sufficiently large \(a\). From time \(j\) kill a path before any step disk leaving the larger chart. The killed positive expectations are bounded by their starting value, at most \(aNr\) on the indicated starting event. Fatou's lemma bounds the restricted terminal-source measure of \(B(y,r)\) by \(2aNr\). This positive finite measure gives positive one-dimensional Hausdorff content. The same bound for target balls follows by choosing a source at a terminal center and using local Lipschitz dependence of \(H_y(z)\) on \(z\).

Finally fix \(n\) and vary \(e\) in a short circle of directions perpendicular to \(n\) with \(d\cdot e>0\), and independently vary the transverse real intercept \(w\) of reference 47. Both parameters can be recovered Lipschitzly from a terminal target on bounded charts by normalizing the projection of \(\Im z\) to \(n^\perp\), with its fixed choice of sign, and taking \(w=\Re z\cdot(e\times n)\). The strip may be taken so thin that this projection is bounded away from zero and the two signs split into separate charts. On an open set of these two real parameters each fiber has positive one-dimensional Hausdorff content as just proved. A cover of a three-dimensionally null target set by balls of radii \(r_i\) would bound the fiber contents by sums of \(O(r_i)\) over labels in disks of area \(O(r_i^2)\). Integration over labels gives zero for almost every fiber. This proves the claimed positive three-dimensional content.

# Proposition 36. The real source area at a nonumbilic cap

## statement

If the initial separated cap in Proposition 35 can be chosen nonumbilic, its actual divisor reaches a family of contacts for which the touched inner-wall anchors have positive surface area as the cap parameters vary. A positive-area subset has both \(q_A\ne0\) and \(d_{\Gamma_A}\arg q_A\ne0\). Every strictly nested hypothetical original pair has a nonumbilic cap as in this statement.

## proof

There are finitely many real \(C^3\) extensions near any one grazing target that together cover the genuine jets of both lifted layer fields there. To construct them, in a source chart at a contact write \(y=y(t,b,0)\) and use a transverse height \(n'\) into the exterior. Choose \(t\) along the unit tangent \(\tau\) in \(z_*-y=\lambda_*(\nu+i\tau)\). Put \(A_0=2\lambda_*\). At the chart center \(\partial_t\Im(Q/A_0)=-1\); on that imaginary zero slice the derivative of \(\Re(Q/A_0)\) with respect to \(n'\) is \(-1\). Thus \(a=\Im(Q/A_0)\) is a valid source coordinate. At \(n'=0\) write \(\Re(Q/A_0)=s_b(z)+aB(a,b,z)\). For a nearby physical circle wholly in the fluid, \(s_b(z)>0\): the real point on the circle at the same \(b\), found by solving both equations in \(t,n'\), has positive height and the real derivative is negative.

Treat \(s\ge0\) temporarily as an independent variable in the local signed kernel integral with argument \(A_0(s+a(B+i))\). Use a smooth chart cutoff. For \(s>0\) this uses the principal square root of \(s+a(B+i)\) and either fixed sign of \(\sqrt{A_0}\). Every target or parameter derivative can be transferred from the kernel to the amplitude by integration by parts in \(a\), since \(\partial_a[a(B+i)]=B+a\partial_aB+i\) never vanishes. The residual kernel is bounded by \(C|a|^{-1/2}\), uniformly down to \(s=0\). All derivatives consequently have continuous limits on this ordinary product half-space. Extend to \(s<0\) by a finite Taylor polynomial of adequate order and compose with the actual smooth \(s_b(z)\). A finite partition of the compact contact set and ordinary root charts elsewhere give the asserted finite list for each fixed differentiability order. It reproduces the true holomorphic jets on physical limits. It grants no holomorphic continuation through the cut.

Nonisotropy of the normal gives a nondegenerate complex tangent plane to the limiting zero surface. The discriminant of its shape operator is a rational expression in the first two jets, whose denominator is a power of the squared normal after taking its square if necessary. At a nonumbilic real seed it is nonzero. Clear the denominator and apply the nonzero polynomial transfer in Proposition 35 on a smaller open parameter family. At its good terminals no nonzero complex null vector \(w\) can have both \(\nabla U^+\cdot w=0\) and \(\operatorname{Hess}U^+(w,w)=0\). In an orthonormal complex tangent frame the two null directions are \((1,\pm i)\); the product of the two corresponding quadratic evaluations is the usual discriminant of the symmetric two-by-two second fundamental form.

Write a terminal as \(z=y+\lambda w\), \(w=\nu(y)+i\tau_y(\theta)\). In the finite ambient charts set \(f(y,\theta,\lambda)=\widetilde U^+(y+\lambda w)\). Where \(f_\lambda\ne0\), the real implicit function theorem gives a \(C^1\) graph for \(\lambda\) over \(y,\theta\). Where \(f_\lambda=0\), apply it to \(\partial_{\Re\lambda}f=0\): at the terminal its Jacobian in the two real \(\lambda\) variables is multiplication by \(\operatorname{Hess}U^+(w,w)\ne0\). These countably many local graph restrictions contain all the chosen terminal tuples. If their real anchors had zero surface measure, their product with the bounded direction parameter would have zero three-dimensional Hausdorff measure, by ball coverings. Its locally Lipschitz target images could not contain the positive-content family of Proposition 35.

The zero set of \(q_A\) has surface measure zero. At a density point of a positive-measure zero set all tangential jets would vanish, since the first nonzero homogeneous polynomial excludes an open cone of density. The zero Dirichlet trace and the equation then give a flat full jet, contrary to the finite one-sided boundary order of reference 17 (complete source \(d2b94c7d09af6c6396abff487bba327d5fb3879b\)). On a phase chart with \(q_A\ne0\) apply this reasoning to the components of \(d\arg q_A\). At a density point \(y_0\) of their joint zero set the conormal of \(\Im(e^{-i\arg q_A(y_0)}U_A)\) would be tangentially flat. This real physical quadrature is nonzero by the prescribed traveling plane and the outgoing decay. Finite boundary order again gives a contradiction.

For strict nesting the whole outer wall lies in the actual analytic fluid of \(A\). A spherical or planar open patch there propagates over the entire connected \(\Gamma_B\). At a limit point of coincident wall germs the field still vanishes on the sphere or plane by its analytic restriction. Write \(U_A=gV\) using an analytic graph coordinate \(g\) defining that surface. The outer wall has graph \(g=h(b)\) flat at the limit point because it agrees on approaching open patches. If it differs arbitrarily nearby, \(V(b,h(b))=0\) on approaching open sets where \(h\ne0\). All its derivatives vanish at the limit, so the analytic \(V(b,0)\) has zero Taylor series there. Hence \(U_A\) has zero full Cauchy data on a real open patch, impossible. The set of coincident germs is thus clopen. A complete compact embedded wall cannot be a plane. A whole sphere is excluded for a distinct matched pair by the sphere theorem C139 \(B_{\rm all}\) (commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, reconstructed in §9.3 of the complete C142 source c466ae4eac3653b03fb737d5d8f8d77c54ec2354): every ball at the original \(k,d\) is determined by its FF4 among all CB obstacles, irrespective of their relative positions. Finally an open totally umbilic surface patch is spherical or planar, since the Codazzi equations make its common principal curvature constant. Each open regular separated outer cap therefore contains a nonumbilic point in the strictly nested case.

# Proposition 37. The conormal phase at a real source and the gradient ratio at its grazing target

## statement

At any prescribed \(k>0\) there is an exact two-wall experiment with a smooth Herglotz illumination, strictly nested analytic solid tori and a common **nonzero** outgoing field. An open set of inner-wall anchors and tangent directions gives genuinely reached nonumbilic grazing targets of the complexified outer wall. At such a target the ratio of the two field gradients can have modulus strictly greater than one although \(|\bar q_A/q_A|=1\) at the real source. Both tangent components of the real conormal phase gradient can be nonzero on an open set of the contact parameters.

## proof

Use cylindrical coordinates \((\rho,\phi,h)\) about the given \(d\) and an integer \(m\ge1\). The starting field of the archived proof \(44b10807ff5f6416dce4922fb053477d3c82c2bf\), formulas T1–T6, is the entire smooth Herglotz wave
\[
 I_0=e^{im\phi}F_R(\rho,h),\qquad
 F_R=R\int_{-k}^k J_m(R\kappa)J_m(\rho\kappa)e^{i\eta h}\,d\eta,\qquad
 \kappa=\sqrt{k^2-\eta^2}.
\]
Here \(F_R\) is real for real arguments and even in \(h\). Near the circle \(\rho=R,\ h=0\), in the variable \(s=\rho-R\), the meridional field tends to \(J_0(k\sqrt{s^2+h^2})\) on fixed compact sets in \(C^1\). For clarity the \(C^2\) version used here follows from the same integral. Substitute \(\eta=k\cos\theta\). Away from the endpoints, the leading Bessel product, after multiplication by \(R\kappa\), is
\[
 \frac{1}{\pi}\sqrt{\frac R{R+s}}\big[\cos(s\kappa)+
 \cos((2R+s)\kappa-m\pi-\pi/2)\big].
\]
The endpoint intervals of length \(R^{-1/2}\) contribute \(O(R^{-1/2})\) with the first two derivatives, by the bounded small-argument derivatives and the fixed-order large-argument derivative estimates. The interior remainder integrates to \(O(R^{-1}\log R)\). A second \(h\) derivative inserts a bounded factor, and for two \(s\) derivatives Bessel's equation gives \(J_m''=-J_m+O(t^{-3/2})\) at large real \(t\). Thus the second oscillatory cosine and its differentiated versions still integrate to \(O(R^{-1/2})\) by splitting about \(\theta=\pi/2\) and integration by parts. The first cosine integrates to the stated radial \(J_0\) with its derivatives. At two consecutive positive zeros, simplicity and the implicit function theorem give two \(C^2\)-close meridian circles and hence two strictly nested real analytic torus walls. At large \(R\) their outermost cylindrical radii are attained at \(h=0\), uniquely in the meridian: use strict curvature near the equatorial maximum, evenness and compact separation elsewhere. The principal curvatures there are unequal.

Inside the inner torus put a ring of radius \(r\) at \(h=0\) with density \(e^{im\psi}d\psi\); denote its two potentials by \(S^\pm\). The standing potential \(S_c=(S^++S^-)/2=e^{im\phi}C(\rho,h)\) has \(C\) real on the real meridian and even in \(h\), by pairing opposite azimuth offsets. Choose \(r\) so \(S^+\) is nonzero at the original outer equator. For fixed observation azimuth zero the potential is analytic in \(0<r<\rho_B\). As \(r\uparrow\rho_B\) its real part has a nonzero logarithmic singularity from the diagonal of the angular integral, which has weight one there. It therefore cannot vanish throughout the radial interval in the inner material. The ring has nonzero radiation since its angular Fourier integral contains \(J_m(kr\sin\vartheta)e^{im\phi}\).

For sufficiently small nonzero real \(\epsilon\), set
\[
 U=I_0+\epsilon S_c,\qquad
 I=I_0-\tfrac{\epsilon}{2}(S^+-S^-),\qquad s=\epsilon S^+ .
\]
The difference of kernels in \(I\) is entire and is a smooth Herglotz wave by the spherical exponential integral. Compact implicit continuation gives two regular complete zero walls of \(U\), retaining the separated analytic meridian disks, their equatorial extrema and the internal source. Their rotations bound connected solid tori with connected exteriors; those exteriors have genuine physical total field \(I+s\). In particular both real-wall layer representations use the actual conormals \(q_j=e^{im\phi}\partial_{\nu_j}(F_R+\epsilon C)\), and the common outgoing field is nonzero. Nonvanishing at the outer equator persists under the perturbation.

Let \(\rho_A<\rho_B\) now be the perturbed equatorial radii. The outer complex wall contains
\[
 z(t)=(\rho_B\cosh t,\ i\rho_B\sinh t,\ 0),\qquad
 0\le t\le t_0=\log(\rho_B/\rho_A).
\]
This is complex azimuthal rotation of the real equator. Its characteristic circle has minimum first coordinate \(\rho_B e^{-t}\), strictly greater than \(\rho_A\) before \(t_0\). Thus the whole path up to that endpoint carries the actual two physical germs on the same source-free lift of the inner wall. At \(t_0\) the circle touches it only at \(y=(\rho_A,0,0)\), with a nondegenerate signed-distance minimum and transversal derivative \(-\rho_A\) of the minimum along the path. On the complex outer wall the ratio of the reflected gradient to the outgoing gradient is \(e^{-2im\phi}\). Both are multiples of the same meridional gradient. At complex azimuth \(\phi=it_0\) their ratio is \(e^{2mt_0}>1\), whereas \(q_A(y)\) is real and nonzero. Complex rotation preserves nonisotropy and the principal-curvature discriminant.

In a neighborhood of this contact set \(w=\nu_A(y)+i\tau\) for real unit tangent \(\tau\). The derivative in \(\lambda\) of the complex outer meridian equation at \(y+\lambda w\) is its nonzero radial derivative times \(e^{-t_0}\) at the base \(\tau=e_\phi\). The implicit function theorem gives a target on that same outer wall for every nearby \((y,\tau)\). Each new circle goes through \(y\) tangently. The strictly separated remainder of the original circle and the nondegenerate minimum give exterior grazing for all these contacts, while the transversal gap derivative keeps their exterior side connected to the original real cap on the carried wall. The gradient-ratio inequality persists. The real source phase has gradient \((m/\rho)e_\phi\), so for open sets of nearby directions its projections onto both \(\tau\) and \(\nu_A\times\tau\) are nonzero. This settles the local comparison of the two ratios. Recovering \(p\) would require a separate global argument, since the actual \(I\) in this experiment has a smooth angular density.

# Proposition 38. The downstream port of a continuously distributed axial source

## statement

Let a proposed free outgoing field be the potential of a finite complex measure \(\lambda\) on a compact line segment parallel to \(d\) inside a candidate obstacle. Write \(y=x_0+td\), \(x_0\cdot d=0\), and \(d\mu(t)=e^{-ikt}d\lambda(t)\). If \(\mu\) is a complex constant times a real signed measure, no nonzero scalar multiple of its radiation is the pure-plane scattering of an enclosing wall. Two strictly nested enclosing walls cannot have the specified equal pure response if \(d\mu=(\alpha+\beta t)d\sigma(t)\) for a positive measure \(\sigma\), even when \(\alpha,\beta\) are complex.

## proof

For its outgoing potential \(v\), \(F(d)=M=\int d\mu\). Above the segment on its own axis,
\[
 v(x_0+zd)/p(x_0+zd)=\frac{1}{4\pi}\int\frac{d\mu(t)}{z-t}.
\]
On any enclosing physical wall with constant level \(a=v/p\) the flux identities of Proposition 33 give \(\Im(-\bar a M)=k\|F\|_2^2/(16\pi^2)>0\). Its last downstream axial point exists strictly beyond the segment. For a phase times a signed real \(\mu\), both \(a\) and \(M\) belong to the same real line through zero, a contradiction. For equal responses on two nested walls, their distinct downstream last intersections \(z_1,z_2\) give \(\int d\mu/[(z_1-t)(z_2-t)]=0\) by subtraction. With the stated affine density the two real weighted moments of \(1,t\) show that either \(\mu=0\) or \(\alpha/\beta\) is real; the latter returns to the first obstruction. Arbitrary complex profiles can satisfy this two-point interpolation, and the full upstream and meridian traces still have to hold.

# Proposition 39. Small capacity of the shared material forces a hidden discrepancy

## statement

Let \(K=k(\overline A\cap\overline B)\). For a compact set \(K\) put
\[
 \alpha(K)=\sup_x\sum_{i\in\mathbb Z^3}
 \frac{\operatorname{cap}_N(K\cap\overline{B(i,2)})}{1+|x-i|}.
\]
Here \(\operatorname{cap}_N\) is Newtonian capacity with energy \(\int|\nabla f|^2\). For an absolute \(c>0\), if \(\alpha(K)<c\) and the two original fields agree on every component of their joint fluid, then \(A=B\). Consequently, for a distinct pair with equal far fields and such a small intersection, some hidden common fluid has different physical fields. No common internal source, of any finite distributional order, can give an exact construction on that intersection. The bodies individually may have large capacity.

## proof

Scale by \(k\), preserving unit incidence at frequency one in the direction \(d\), and use \(K\) for the scaled intersection. Glue both actual fields on \(G_A\cup G_B=\mathbb R^3\setminus K\) and set \(U=0\) on \(K\). Agreement on all the overlap is used here. At a limit in \(K\) approached from \(G_j\) its own continuity gives a point of \(\partial D_j\) and zero value. Thus \(U\) is continuous. It is locally Lipschitz, being a continuous selection among the two locally Lipschitz individual zero extensions and zero. For instance on a fixed segment its upper right metric slope is bounded by the maximum of the finitely many individual Lipschitz constants: only choices agreeing with the chosen value at a point can occur arbitrarily close to that point. Applying the elementary Dini derivative bound to all real linear projections gives the Lipschitz estimate. Put \(s=U-p\) and \(\sigma=-(\Delta+1)U\). The distribution \(\sigma\) is supported on the compact \(K\) and has finite homogeneous \(H^{-1}\) norm by local \(H^1\) regularity, cutoff and the local Sobolev bound. Thus \(s=G_+*\sigma\), where \(G_+=e^{i|x|}/(4\pi |x|)\), by outgoing uniqueness for the difference. If \(K\) is empty the field would be the bare plane and could have no original wall.

We give the modifications of the distributed-capacity argument in references 57–58 for this potentially rough intersection. Write \(Y=e^{-|x|}/(4\pi |x|)\), \(L=G_+-Y\), \(u=Y*\sigma\), \(h=-p-L*\sigma\), \(M=\|h\|_{W^{1,\infty}}\). The latter is finite for the fixed compactly supported distribution: on a bounded neighborhood of its support the kernel and its first target derivatives have bounded \(H^1\) norms after cutoff, since its weak Hessian is locally \(O(1+|x|^{-1})\). Translates are uniformly bounded there, including distant targets. In particular \(u=s-L*\sigma\) is locally Lipschitz and \(u=h\) on \(K\).

Take a bounded smooth open neighborhood \(O\) of \(K\) inside its \(\epsilon\)-tube. Its closure can have \(\alpha_O=\alpha(\overline O)\) arbitrarily close to \(\alpha(K)\) from above, using continuity of capacity from above on the finitely many relevant lattice balls. Choose it sufficiently small also for \(|u|\le M+1\) throughout \(\overline O\). Let \(V_O\) be one there and the decaying exterior screened harmonic potential with boundary value one, on all complementary components. The positive finite measure \(\lambda_O=(-\Delta+1)V_O\) has Newtonian potential \(P_O\ge V_O\). The maximum principle on all real unit-phase projections of \(u\) gives \(|u|\le(M+1)V_O\). In the notation \(c_i=\operatorname{cap}_N(\overline O\cap\overline{B(i,2)})\), \(a_j=\sum_{|i-j|\le8}c_i\), \(s_j=\sum_i e^{-c_1|i-j|}c_i\), reference 57, equation (1), bounds \(\|V_O\|_{L^2(B(j,4))}\le C s_j\) and \(\sup_x\|P_O\|_{L^2(B(x,4))}\le C\alpha_O\). Its proof only uses the positive measure on the smooth test neighborhood \(O\): the mass at site \(i\) is at most \(C c_i\) by local comparison of Newtonian and screened energies; their kernel \(L^2\) norms give the two bounds by summing.

For a fixed lattice partition \(\chi_i\) put \(b_i=\|\chi_i\sigma\|_{\dot H^{-1}}\). The lifted screened energy test from reference 57 gives
\[
 b_j\le C(M+1)(\sqrt{a_j}+s_j),\qquad
 |\langle\chi_i\sigma,f\rangle|\le C b_i\sqrt{c_i}\,
                          \|f\|_{W^{1,\infty}(B(i,3))}.
\]
Indeed a clipped local capacitary cutoff for \(\overline O\) times \(h\) lifts the boundary data on \(K\) at cost \(CM\sqrt{a_j+\delta}\). The corresponding localized difference from \(u\) annihilates \(\sigma\): it is a compactly supported Lipschitz function zero on \(K\), and its real and imaginary signed truncations away from zero approximate it in \(H^1\) by functions vanishing near \(K\). Testing \((-\Delta+1)u=\sigma\) gives the local \(H^1\) norm from that lift and the local \(L^2\) estimate. Testing against \(f\) times a cutoff equal to one near the localized support gives the second bound even for distributions. Let \(\delta\) decrease to zero.

For \(L*\sigma\) and its first derivative, the bounded local \(H^1\) kernel norms cost \(C\sum_{\rm near} b_i\), and sites at distance at least eight cost \(C\sum_i\sqrt{c_i}b_i/(1+|x-i|)\) by the displayed tests and kernel derivative decay through order two. The finite-neighbor sums and the exponential convolution preserve the reciprocal-distance weight up to a fixed constant. Thus
\[
 \|L*\sigma\|_{W^{1,\infty}}\le C(M+1)
          (\sqrt{\alpha_O}+\alpha_O+\alpha_O^{3/2}).
\]
Since \(h=-p-L*\sigma\), universal smallness gives \(M\le C\) and \(\|L*\sigma\|_\infty\le1/2\).

The filled union \(H=\mathbb R^3\setminus G_\infty\) has \(U=0\) on \(\partial H\) by equality on its visible side and the true wall values. Therefore \(|s|=1\) there and \(P_O\ge V_O\ge |u|/(M+1)\ge c_2>0\). Superharmonicity gives this bound throughout \(H\). Consequently \(\sup_x|H\cap B(x,4)|\le C\alpha_O^2\). For a distinct pair there is a bounded true difference component in \(H\) carrying a nonzero \(H^1_0\) Dirichlet eigenfield \(w\) at eigenvalue one, by Lemma 1. Hölder and the local \(H^1\)-to-\(L^6\) inequality on unit cubes, summed with bounded overlap, imply
\(\|w\|_2^2\le C\alpha_O^{4/3}(\|\nabla w\|_2^2+\|w\|_2^2)\), contradicting \(\|\nabla w\|_2^2=\|w\|_2^2\). Finally, a proposed outgoing free source supported inside \(K\) that has the measured far field would give the physical scattered wave on *each* connected own exterior by Rellich and continuation. It would therefore enforce the hidden agreement used in this proof.

# Proposition 40. Simultaneous wall contacts on the boundary of a hidden chamber

## statement

For any bounded component \(V\) of \(G_A\cap G_B\), the set \(Z=\partial V\cap\Gamma_A\cap\Gamma_B\) has positive one-dimensional Hausdorff measure. A sewing construction in which the sum of the two actual hidden branches is exactly the incident plane is impossible.

## proof

If \(Z\) were length-null, \(\Gamma_j\setminus Z\) would be path connected. In a surface chart, radial projection on countably many annuli about a point outside \(Z\) sends it to a length-null set of directions. Two points in a convex chart can then be joined by two straight segments through a generic intermediate point; chain charts on the connected wall. The part of \(\Gamma_j\setminus Z\) in \(\partial V\) is closed there and relatively open, since any such point lies in the other fluid and its own local exterior half-ball is connected and meets \(V\). Neither visible part can be empty, since then \(\partial V\) would lie wholly in the other wall and \(V\) would be a clopen subset of that body's connected unbounded exterior. Hence all of each \(\Gamma_j\setminus Z\) lies in \(\partial V\) and in the other fluid.

Join a point of \(V\) to infinity in \(G_B\) by a path transverse to \(\Gamma_A\). Its finite intersections lie in the connected \(\Gamma_A\setminus Z\). Reroute the portion from first entrance to last exit using a path in that wall set and its arbitrarily small exterior collar. Compactness of the detour keeps it in \(G_B\). This gives an escape from \(V\) inside the common fluid, a contradiction. At every point of \(Z\) both actual Dirichlet limits from this very component vanish. A sum equal to \(p\), which has no real zero, violates those limits. A general source on a second sheet need not have this trace sum.

# Proposition 41. Local determination of the phase of a physical field by its intensity

## statement

Let \(U=e^{ikd\cdot x}+s\) be the actual total field of one original obstacle. If \(v\) is any complex Helmholtz solution on a connected open subset of its own fluid and \(|v|=|U|\) there, then on that subset \(v=cU\) or \(v=c\overline U\), with constant \(|c|=1\). No incident or radiation condition is imposed on \(v\). In particular, equality of physical intensities on any open part of a hidden chamber of a matched pair forces one of these two relations throughout that chamber. Different chambers could have different relations.

## proof

For any Helmholtz solution \(u\), put \(I=|u|^2\). Repeated differentiation of the same real-coefficient equation gives
\[
 (k^2+\tfrac12\Delta)^m I
 =\sum_{i_1,\ldots,i_m=1}^3|\partial_{i_1}\cdots\partial_{i_m}u|^2.
 \tag{48}
\]
Indeed the formula at one derivative follows by differentiating the squared modulus, and applies to each differentiated solution at the next step. Fix \(I=|U|^2\), real analytic on the entire own exterior. On a compact neighborhood inside that exterior its derivatives satisfy \(|\partial^\alpha I|\le C Q^{|\alpha|}|\alpha|!\). Expanding the left of (48) bounds the squared norm of each derivative of a germ with this intensity by \(C_1^{m+1}(2m)!\). Since \(\sqrt{(2m)!}\le 2^m m!\), all such germs have a uniform positive Taylor radius on smaller compact neighborhoods. Along any real path, successive overlapping Taylor balls therefore continue the germ, preserving both its equation and the intensity by real analyticity. In particular, a path in the connected own exterior takes it to the exterior of a sufficiently large ball. The latter is simply connected, so the continued germ is single-valued there by monodromy.

We now work only in this far exterior. Write \(A=|U|=1+a\). For \(\theta=x/|x|\) and \(r=|x|\), the true layer representation gives
\[
 a(x)=\frac{1}{4\pi r}\Re\!\left(F(\theta)e^{ik(r-d\cdot x)}\right)+O(r^{-2}).
 \tag{49}
\]
The remainder and each of its fixed Cartesian derivatives through the orders used below are \(O(r^{-2})\). This follows by expanding the distance to a bounded source in the FF4 kernel, differentiating under its compact integral, and expanding \(|1+\bar p s|\) near 1. The pattern \(F\) is nonzero as a function, since Rellich's lemma and the real sound-soft trace would otherwise give \(p=0\) on the wall.

Since \(A>0\), a global smooth real phase gives \(v=Ae^{i\phi}\) outside the ball. Its equations are
\[
 \operatorname{div}(A^2\nabla\phi)=0,\qquad
 |\nabla\phi|^2=k^2+\Delta A/A .
 \tag{50}
\]
All fixed derivatives of \(\nabla\phi\) are bounded there. The boundedness of \(v\) and interior Helmholtz estimates on fixed-radius balls give the derivative bounds for \(v\), and \(A\) is bounded away from zero. Put \(b=(1-A^2)\nabla\phi\). Extend \(b,\phi\) smoothly to the whole real space. Then \(\Delta\phi=\operatorname{div}b+g\) with \(g\) smooth and compactly supported, and \(b\) and each fixed derivative are \(O((1+r)^{-1})\). The Newtonian solution of this Poisson equation has gradient \(O(\log r/r)\). To justify the estimate, normalize the potential of \(\operatorname{div}b\) by subtracting a fixed-base first derivative of the kernel at large \(|y|\). This makes the potential integral converge at infinity. For its gradient the singular unit ball costs \(O(r^{-1})\) after subtracting \(b(x)\), including the point-supported term in the second derivative of the kernel. From \(1<|x-y|<r/2\) the bound is \(C\log r/r\). On the rest, \(|y|\le2r\) costs \(Cr^{-3}\int_{|y|\le2r}(1+|y|)^{-1}dy=O(r^{-1})\), and \(|y|>2r\) costs \(C\int_{2r}^\infty t^{-2}dt\). The compact \(g\) gives \(O(r^{-2})\) for the gradient. Integration by parts with the derivatives of \(b\) gives the same bound for all the required higher derivatives. Boundary terms at infinity vanish, by the kernel bounds and the decay of \(b\) and its derivatives. The difference from \(\phi\) is entire harmonic with bounded gradient, hence affine. We may write \(\phi=q\cdot x+h\), with \(\nabla h=O(\log r/r)\) and the same bounds for its fixed derivatives. Equation (50) implies \(|q|=k\).

Expanding (50) gives
\[
 \Delta h=-2q\cdot\nabla a+O(\log r/r^2),\qquad
 2q\cdot\nabla h=\Delta a+O(\log^2r/r^2).
\]
The stated errors can be differentiated as needed because every term in them contains a product of the already-estimated derivatives. Commuting the indicated derivatives gives
\[
   (\Delta^2+4(q\cdot\nabla)^2)a=O(\log^2r/r^2).
\]
At any fixed \(\theta\ne d\) with \(F(\theta)\ne0\), the leading oscillation in (49) has covector \(\xi=k(\theta-d)\). Along a sequence of radii its real numerator equals \(|F(\theta)|\). The last estimate therefore forces \(|\xi|^4-4(q\cdot\xi)^2=0\). On an open set of the sphere this means \(((q/k-d)\cdot(\theta-d))((q/k+d)\cdot(\theta-d))=0\). Each nonzero affine linear factor has zero set of empty interior on the sphere. Hence \(q=kd\) or \(q=-kd\).

After conjugating \(v\) if necessary, take \(q=kd\). The physical phase \(U=Ae^{i\psi}\) has \(\nabla\psi=kd+O(r^{-1})\), directly from \(U=p(1+\bar p s)\). Equal intensities in (50) give
\[
   (\nabla\phi+\nabla\psi)\cdot\nabla(\phi-\psi)=0.
\]
In a far forward half-space, follow the vector field \((\nabla\phi+\nabla\psi)/(d\cdot(\nabla\phi+\nabla\psi))\). Its denominator is bounded away from zero and \(t=d\cdot x\) increases at unit speed. Its transverse velocity is \(O(\log t/t)\), so any two fixed starting points have trajectories separated at common height \(t\) by \(O(1+\log^2t)\). Along their connecting segment the gradient of \(\phi-\psi\) is \(O(\log t/t)\). The phase difference is constant on each trajectory, so the two constants agree on letting \(t\) tend to infinity. This proves \(v=cU\) or \(v=c\bar U\) on the far exterior by unique continuation. Return along the original path, using the already single-valued \(cU\) or \(c\bar U\) throughout the own fluid, to obtain the same equality for the original local germ and then its entire connected domain.

# Proposition 42. A small shared core forces an intensity discrepancy

## statement

There is a universal \(c>0\) such that if \(k(\bar A\cap\bar B)\) lies in a ball of radius \(c\), a distinct original equal-data pair must have different physical intensities on some bounded component of its joint fluid. This criterion allows arbitrarily large bodies and arbitrarily large hidden chambers. The preceding proposition then excludes equality on any open subset of a chamber where the intensities differ as analytic functions.

## proof

Scale to \(k=1\) and translate the ball to the origin. The translation multiplies both incidents by the same unit scalar, which may be divided out. Write \(K=\bar A\cap\bar B\subset B_r\). Suppose that all intensities agree in all hidden chambers. By Rellich they also agree on the unbounded joint exterior. A single real analytic \(I=|U_j|^2\) is therefore defined on \(\mathbb R^3\setminus K\). Equation (48) continues the physical exterior germ throughout \(|x|>r\) as a single Helmholtz solution \(v\) with \(|v|^2=I\), since this exterior is simply connected. Near infinity \(v=p+s\) for the actual outgoing field.

Set \(I=0\) on \(K\) and \(D=|\nabla U_j|^2\) off \(K\), with \(D=0\) on \(K\). The value of \(D\) on overlaps follows from (48) at \(m=1\). In the distributional sense \(\Delta I/2=D-I\) on the whole space. Indeed the squared modulus of each individual Dirichlet zero extension is \(C^{1,1}\) locally, since both its value and its first derivatives vanish at the corresponding smooth wall and its one-sided second derivatives are bounded. Their chosen values and gradients agree on the overlaps, with zero limits at points of \(K\) approached from the respective exteriors. The chosen gradient is locally Lipschitz as a continuous selection of finitely many locally Lipschitz vectors, by the segment argument of Proposition 39. The interface \(\partial K\) has zero volume, being contained in the two original walls. The almost-everywhere identity is thus the asserted weak identity.

Take \(\psi=(1-\eta)p\), equal to zero for \(|x|\le 6r/5\) and to \(p\) for \(|x|\ge2r\), using a fixed rescaled smooth radial cutoff, \(r<1\). For \(f=-(\Delta+1)\psi\), the two cutoff derivative bounds and annulus volume give \(\|f\|_{6/5}\le C\sqrt r\). In \(|x|>r\), set \(w=v-\psi\), \(W=|w|\), \(D_w=|\nabla w|^2\). In the inner region set \(W=\sqrt I,\ D_w=D\), consistently on a collar. The nonnegative \(W\) is locally Lipschitz, \(|\nabla W|^2\le D_w\) almost everywhere, and
\[
  \tfrac12\Delta W^2=D_w-W^2+\Re(\bar w f).
\]
The last term is supported where \(w\) is single-valued. Fix \(R=1/4\) and take \(2r<R/2\). On and outside \(\partial B_R\), \(w\) is outgoing. Its normal derivative satisfies
\[
  -\Re\int_{\partial B_R}\bar w\,\partial_r w\ \ge\ R^{-1}\int_{\partial B_R}|w|^2.
\]
For details, the degree \(l\) outgoing radial coefficient is proportional to the spherical Hankel function \(h_l^{(1)}(t)\), \(t=r\). The standard radial recurrence starting from \(h_0^{(1)}=-ie^{it}/t\) makes \(|t h_l^{(1)}(t)|^2=\sum_{j=0}^{l}c_j t^{-2j}\), \(c_0=1\). For \(L=l(l+1)\) the reduced radial equation gives \(A'''+4(1-L/t^2)A'+4L A/t^3=0\) for this squared modulus \(A\). Coefficient comparison gives \(c_{j+1}=(2j+1)[L-j(j+1)]c_j/(2(j+1))\), which is nonnegative. Thus \(\Re(h_l'/h_l)\le-1/t\); sum by spherical orthogonality.

Put \(\mathcal E^2=\int_{B_R}D_w+R^{-1}\int_{\partial B_R}W^2\). Integrating \(\operatorname{div}(xW^2)\) and using Cauchy–Schwarz gives \(\|W\|_{L^2(B_R)}^2\le R^2\mathcal E^2\). The scaled \(H^1\)-to-\(L^6\) inequality on the ball gives \(\|W\|_{L^6(B_R)}\le C\mathcal E\). Integrating the equation for \(W^2\) therefore gives \(\mathcal E^2\le R^2\mathcal E^2+C\sqrt r\,\mathcal E\). In particular the \(H^1\) norm of \(w\) on \(R/2<|x|<3R/4\) is \(O(\sqrt r)\). Multiply \(w\) by a fixed cutoff from zero to one across this annulus. The result is outgoing with a compact Helmholtz source of \(L^1\) norm \(O_R(\sqrt r)\). The outgoing representation thus gives \(\sup_{|x|\ge R}|v-p|\le C_R\sqrt r<1\) for sufficiently small \(r\). Every original wall point outside \(B_R\) would have \(I=0\) by continuity and would require \(|v-p|=1\). Both walls and bounded materials are consequently in \(\bar B_R\). The nonzero difference eigenfield of Lemma 1, extended by zero to a slightly larger ball of radius less than 1, contradicts the same radial \(L^2\) inequality there with zero boundary trace at eigenvalue one. This proves the claim.

# Proposition 43. An open set of ordinary inner grazes with different phase moduli

## statement

Under the nonumbilic cap hypothesis of Proposition 36, the arriving physical zero hypersurface has an open three-real-dimensional family of ordinary contacts parametrized by an open subset of the unit tangent bundle of the touched wall. Each circle in this family has one or two physical tangencies, each with strictly positive second derivative of exterior clearance. The multiplier \(\rho\) relating the two complex field gradients at the target has modulus different from one on a smaller open family. The real source conormal is nonzero there. These assertions hold for every strictly nested hypothetical original pair.

## proof

We provide the geometric and measure arguments since the contact conditions on the two actual fields are essential. Use Propositions 35–36, retaining \(f=\partial_e U^+\), \(g=\partial_e U^-\), the nonisotropic normal \(N=\nabla U^+\), and the nonzero shape discriminant. At a regular real cap the gradient ratio is \(\rho=g/f=\bar q_B/q_B\). Choose the cap where its tangential differential is nonzero, as is possible by the boundary-order argument of Proposition 36. A component of \(N\wedge(f\nabla g-g\nabla f)\) is then nonzero. Carry that component and the earlier nonzero jet polynomials to the terminal set by Proposition 35, with the nonvanishing of the measured entire defect pair from Proposition 30. There is still a positive three-dimensional family. A local finite-order smooth extension and the real implicit function theorem give a real four-dimensional target graph \(M\) of \(U^+=0\) on each chart. At a reached contact its tangent is the complex plane \(T=N^\perp\). On the physical source-free part the graph containing the arriving germ is a complex hypersurface of common zeros.

Write an anchor as \(z=y+\lambda w\), \(w=\nu+i\tau(\theta)\), \(\sigma=\partial_\theta\tau\). The graph solving \(\partial_\lambda U^+=0\) at a double null root exists by the nonzero shape discriminant of Proposition 36. On this graph the derivative of the outgoing value in \(\theta\) is \(i\lambda N\cdot\sigma\) at the double root. It is nonzero, since \(N\cdot w=0\) and \(w,\sigma\) span \(w^\perp\), whereas \(N\) is nonisotropic. Thus the target images of all double-root points are three-dimensionally null, by charts of at most two real dimensions. For a simple root the graph \(F(y,\theta)=y+\lambda(y,\theta)w\) satisfies \(dF\in T\) at each physical contact. Its circle has signed exterior clearance of second arclength derivative
\[
  c=\Re(1/\lambda)-{\rm II}(\sigma,\sigma),\qquad
  {\rm II}(\sigma,\sigma)=\langle D_\sigma\sigma,\nu\rangle .
\]
This follows from its real acceleration \((\Re z-y)/|\Im z|^2\). If \(c=0\), choose \(\delta y=\sigma\) and vary the frame angle so that \(\sigma\cdot\delta\tau=-\Im(1/\lambda)\). Then \(w\cdot\delta F=w\cdot\delta y=0\) and \(\sigma\cdot\delta F=1+\lambda[-{\rm II}(\sigma,\sigma)-i\Im(1/\lambda)]=0\). Hence \(\delta F\) is a multiple of \(w\), but \(N\cdot w\ne0\), so \(\delta F=0\). The critical target images are three-dimensionally null by the area formula. Conversely when \(c>0\) the same equations show that \(dF\) is injective. Also \(w\cdot dF=i\tau\cdot dy\). The kernel of the real contact form \(\tau\cdot dy\) maps onto the complex line \(T\cap w^\perp\).

Here are the boundary arguments needed to pass to an open chart. The reached subset is countably three-rectifiable, by the root charts above and in Proposition 36; outer-null statements may be made on Borel enlargements inside those charts with the indicated true jet equalities and closed-exterior circles. At almost every three-dimensional density point of such a subset of \(M\) there is a real tangent three-plane. At each touched \(y\) the local support \(\Re H_y\) of Proposition 35 is nonnegative on these circles, zero at contact, and has differential \(\tfrac12\Re(w\cdot dz)\). That form is nonzero on \(T\). Every such support differential kills the same tangent three-plane, by taking limiting secants of both signs. Consequently the complex covectors for any two anchors restrict to \(T\) proportionally by a real number \(a\ne0\), as is seen by also testing \(i\,dz\). A distinct anchor must have
\[
       w_2=a\left(w_1-2\frac{w_1\cdot N}{N\cdot N}N\right).
\]
Indeed \(w_2=aw_1+bN\), both vectors are null, and different real points of the same circle give different projective null lines. The latter follows because \(\Im(z-y)\) is fixed and nonzero, while \(\Re(z-y)\) is perpendicular to it. Thus there are at most two anchors. This reasoning also applies at almost every reduced boundary point of the arriving part of \(M\).

On the positive-measure family obtained above, \(d\rho|_T\ne0\). On a simple nonfocal parameter chart \(\rho\circ F\) has a \(C^2\) extension from the true jets. If \(|\rho\circ F|=1\) on a positive-measure part, at density points its derivative takes values in a real line. On the complex line given by the contact distribution it is complex linear in the target, so it vanishes there. Choose local contact generators \(X=\partial_\theta\) and \(Y\) a lift of \(\sigma\) in the source coordinates. Then \(X(\rho\circ F)=Y(\rho\circ F)=0\) almost everywhere on that part. Their derivatives also vanish at almost every density point of their common zero set, whence \([X,Y](\rho\circ F)=0\). The bracket projects to \(-\tau\) modulo the contact plane, so all three derivatives vanish. This would annihilate a real three-plane in a complex two-plane by the nonzero complex-linear \(d\rho|_T\), impossible. Applying this on countably many charts leaves a positive family with \(\big||\rho|-1\big|\) bounded below. A measurable enlargement, if needed, is obtained by imposing the zero, derivative, rank and complex-linearity identities on the fixed finite ambient extensions.

Fix one such reached point. Near it the arriving source-free common component occupies an open part \(D\) of the regular graph \(M\). A limit within the chart which is still source-free belongs to that same component by the local closedness of the analytic component on its lift. The chosen sign is isolated by the nonzero measured defect, or fixed directly in the local kernel charts of Proposition 36. At a contact the footprint is a proper closed subset of the real circle because the center lies above the support. There is no other limiting sign on different components of the punctured wall: a proper closed subset of a circle has zero first Čech cohomology, so cannot separate a connected closed surface, equivalently one can reroute paths about its subarcs. Thus each relative boundary point of \(D\) is a contact. The supports \(\Re H_y\) give uniform excluded cones there, after shrinking to compact charts, by the uniform second derivative bounds and their nonzero restrictions to \(T\). Group the normals into finitely many small direction caps. Secants between sufficiently close boundary points in one group avoid a fixed cone in either sign, putting their set in a Lipschitz graph over three coordinates. The boundary has locally finite three-dimensional measure and \(D\) has locally finite perimeter. Every neighborhood of the starting contact contains both open \(D\) and an open excluded cone, so its boundary perimeter is positive there (a zero distributional gradient would make the indicator constant). Choose a reduced boundary point still retaining the strict jet inequalities where all anchors are simple and nonfocal, and where the preceding two-anchor bound holds. The clearance derivatives now all point into the same reduced half-space on \(M\).

At each of these one or two ordinary minima on the real circle the implicit function theorem gives a smooth signed minimum as the target varies. Compactness excludes any other approaching contact nearby. In a common normal coordinate \(t\) on \(M\) the source-free exterior side is thus \(t>\max_i h_i(u)\) for one or two smooth functions of three variables, with each derivative of the clearance in \(t\) positive. In a small cylinder with full upper slice this side is connected. The arriving open part is relatively closed on it by the same analytic continuation argument, so it fills the side. Take an open subpatch where one graph is strictly higher, or where the two agree identically if they never differ in the cylinder. The whole resulting open boundary patch is reached on the physical lift. Its smooth minimum-anchor map inverts the simple nonfocal source parametrization locally, giving an open subset of the real unit tangent bundle. Shrinking preserves the modulus gap and permits \(q_A\ne0\) and varying real conormal phase on the anchor patches. The conjugate contact has reciprocal multiplier modulus. This is a necessary condition on the actual source, not an identification of the multiplier with either real conormal phase.

# Proposition 44. Two transverse outer source punctures at the inner grazing circle

## statement

For every strictly nested original equal-data pair, an open family in Proposition 43 can be taken with circle centers above the supports of both bodies in one real direction. On the very same circle there are at least two transverse intersections with the true outer wall, with opposite oriented crossing signs. The two outer points move over genuine open wall patches, where both outer conormals can be taken nonzero and of nonstationary phase. A sufficiently thin complex neighborhood of the outer wall cannot carry its original closed source cycle of degree one at these targets.

## proof

Choose a unique nondegenerate maximum of \(x\cdot n\) on \(\Gamma_B\), with \(n\ne\pm d\). Almost every normal direction is a regular value of the Gauss map and a differentiability direction of the convex support function. Such a maximum is elliptic and unique, and persists under small tilts by nondegeneracy and compactness. On this open family of maxima one can choose a nonumbilic point where \(q_B\ne0\) and \(d\arg q_B\ne0\), by Proposition 36. The nonzero measured-defect condition can be included on the initial cap by Proposition 29, since a whole open real analytic cap cannot belong to that simultaneous entire zero set. Both true inner fields are analytic in a complex neighborhood of the support point since it belongs to \(G_A\). The outer wall there is their regular common real graph.

Fix \(e\perp n,\ d\cdot e\ne0\) and a nearby real transverse intercept in the \(e\times n\) direction. Locally the complexified real graph has \(n\)-height \(f(\lambda)\) in the \(e\)-coordinate, with a nondegenerate real maximum \(h\). Write \(f=h-u(\lambda)^2\) with \(u'\ne0\) by the analytic one-variable Morse change. Choose a common height \(a>h_B(n)\) close to \(h_B(n)\). From a real cap point continue on this actual germ to \(u=i\sqrt{a-h}\). All these continuations lie in the fixed analytic neighborhood for a small family of \(e\)'s and intercepts. The \(e\)-projection is simple again there. The gradient ratio and its surface differential extend through the fold using a nonzero normal-coordinate derivative in place of \(f=\partial_eU^+\) before returning to the simple chart. All strict seed jet conditions persist by choosing the height close enough. The strip in the harmonic walk of Proposition 35 can now have its left side strictly between \(h_B(n)\) and \(a\). The boundedness at the other end and the positive interior hitting probability are exactly as there. Thus the open boundary chart of Proposition 43 may be taken with \(\Re z\cdot n>h_B(n)+\delta\), \(\delta>0\). The circle contains its touched inner source in \(\Gamma_A\subset B\), hence an open arc in \(B\). Its mean point is \(\Re z\), so it also has an open arc outside \(\bar B\).

The focal and double-null-root exclusions in Proposition 43 hold for all tangencies of this circle with \(\Gamma_B\) at almost every target on that chart. For clarity, a \(B\) tangency also writes \(z=y'+\lambda'(\nu_B+i\tau')\). The \(B\) source integral need not be defined on an uncut sign there. Instead use the same \(C^3\) ambient target extension of the *inner* field. Its nonisotropy and nonumbilic discriminant give null-root order at most two in any null direction, as in Proposition 36. The derivative in the source angle excludes double roots except on a three-dimensionally null image. At \( \Re(1/\lambda')={\rm II}_B(\sigma',\sigma')\) the simple-root graph has rank at most two by the identical differential calculation of Proposition 43; the calculation requires no prescribed side of \(B\). Removing these null images leaves only transverse intersections and ordinary isolated tangencies. They are finite by compactness of the circle. A sign-changing intersection must then be transverse. The two open arcs give at least two, with opposite signs.

Choose two such crossings; both persist on a smaller open contact chart. At a transverse crossing, \(Q_{y'}(z)=0\) solves smoothly for \(y'\in\Gamma_B\), and \((z-y')\cdot dy'=(z-y')\cdot dz\). The latter nonzero null covector cannot be proportional to the nonisotropic \(N\); on the real three-plane tangent to the chart its real rank is at least one. If the rank of the crossing map were one on a set of positive measure, the restriction of this complex-linear functional to the chart's complex line would vanish there. Both contact derivatives of \(y'\), and therefore their bracket at almost every density point, would vanish. This would give rank zero, impossible. Each of the two maps thus has rank two almost everywhere. Take a common open submersion patch; the area-null exceptional set for \(q_B\) or its phase gradient has null preimage under either submersion. Shrinking once more makes both true outer conormals nonzero with varying phase.

At each transverse point \(Q_{y'}(z)\) has local winding \(+1\) or \(-1\) on a sufficiently small loop of the real outer wall. Proposition 22 forbids a degree-one closed outer-source contour in a sufficiently thin complex tube there, including when other contacts are present. Points on the arriving inner-source-free complex wall arbitrarily close to a regular terminal can also be chosen with exclusively transverse outer intersections. Any remaining ordinary outer tangency has a smooth minimum or maximum clearance function with nonzero real differential on the full complex tangent plane \(N^\perp\), since its null covector is not proportional to \(N\). Avoid the finitely many corresponding hypersurfaces inside the adjacent open physical side; the chosen side-changing intersections persist. In all these assertions the two sides of each branch cut still contribute to the physical source problem. The geometry alone gives no cancellation of their integrals.

# Proposition 45. A real amplitude correction on a backward axial tube

## statement

Let \(V=p+s\) be a physical field in the problem, \(b\perp d\) and \(x=c+b-td\). Suppose \(a\) is a smooth real function on a backward tube over a transverse disk for all sufficiently large \(t\), and
\[
                    (\Delta+Q)(aV)=0 .
\]
Assume that \(Q\) is real and has a smooth asymptotic expansion \(q_0+\sum_{j\ge1}t^{-j}Q_j(b)\), with constant \(q_0\), on compact subdisks. Then \(Q_j(b)f(b)=0\) for every \(j\ge1\), where \(f\) is the limiting amplitude at the endpoint of the phase trajectories and \(\Delta_b f=(k^2-q_0)f\). In particular, a Kelvin transform of a constant positive wavenumber, whose new coefficient is \(K^2R^4/|x-c|^4\), admits no nonzero real amplitude correction of this kind. This allows a position-dependent real correction with unrestricted transverse dependence.

## proof

Divide \(V\) by \(e^{ikd\cdot c}\). On the tube write
\[
  V=e^{-ikt}(1+\alpha S),\qquad \alpha=e^{2ikt},\qquad
  S=\sum_{j\ge1}t^{-j}P_j(b).
\]
The last series is convergent for \(t^{-1}\) near zero on compact transverse disks, with derivatives. In the single-layer formula over the actual compact wall, factor out \(e^{ikt}\) from the outgoing kernel. The remaining distance is obtained by expanding
\(t\sqrt{1+2d\cdot(y-c)/t+|b-y+c|^2/t^2}\).
Each \(P_j\) is a polynomial in \(b\), and \(P_1\) is constant.

The imaginary part of the two field equations gives \(\nabla\arg V\cdot\nabla a=0\), since \(Q\) is real. Thus \(a_t=v\cdot\nabla_b a\) with
\[
 v=\frac{\nabla_b\Im\log(1+\alpha S)}{k-\partial_t\Im\log(1+\alpha S)} .
\]
All transverse derivatives of \(v\) are \(O(t^{-2})\). At each inverse power of \(t\) its coefficient is a finite sum of harmonics \(\alpha^h\) with polynomial coefficients in \(b\). The trajectories \(b'=-v(t,b)\) approach transverse endpoints, and on smaller disks the endpoint map is a smooth diffeomorphism onto its image. This follows for its first derivative by integrating the variational equation with an \(O(t^{-2})\) coefficient, and for higher derivatives by induction. Therefore \(a=f(B_\infty(t,b))\) for a smooth function of the endpoint.

The endpoint map also has an inverse-power expansion of the same kind. For a direct remainder estimate use Picard iteration of \(X(s)=b-\int_t^s v(u,X(u))du\) for \(s\ge t\). Each further iteration gains \(O(t^{-1})\) in any fixed transverse derivative norm, using bounded higher derivatives on a slightly larger disk. Taylor expansion about \(b\) reduces its iterated integrals to products and tail primitives of \(u^{-j}e^{2ihku}\) with \(j\ge2\). For \(h=0\) the tail is \(t^{1-j}/(j-1)\). For \(h\ne0\) repeated integration by parts gives an expansion starting at \(t^{-j}\). At finite intermediate endpoints one takes differences of tail primitives. Thus all coefficients are polynomials in \(b\). Composing with \(f\) shows that every coefficient of \(a\), and of \(M=a(1+\alpha S)\), is a finite linear combination of polynomial-coefficient transverse derivatives of \(f\). Time derivatives of the expansions follow from transport.

The leading equation for \(aV\) gives \(Df=0\), where \(D=\Delta_b-(k^2-q_0)\). Each polynomial-coefficient derivative of \(f\) is killed by some power of \(D\), since commutation with it lowers the polynomial degree. At any fixed harmonic \(h\notin\{0,1\}\), the first potentially nonzero coefficient \(m\) of \(M\) satisfies
\[
                 (\Delta_b+q_0-k^2(2h-1)^2)m=0 .
\]
The coefficient \(Q\) carries no fast harmonics. The displayed operator is \(D\) plus a nonzero constant, injective on \(\bigcup_{n\ge1}\ker D^n\). This proves by induction that all coefficients in this harmonic vanish. To compare harmonics at a fixed inverse power, take \(t\to\infty\) successively with each prescribed value of \(e^{2ikt}\).

Write \(M=A+\alpha B\) in these formal expansions, with no fast harmonics in \(A,B\). Reality of \(a\) gives
\[
 (A+\alpha B)(1+\alpha^{-1}\bar S)=(\bar A+\alpha^{-1}\bar B)(1+\alpha S).
\]
Thus \(B=\bar A S\) and \((A-\bar A)(1-|S|^2)=0\). Since \(S=O(t^{-1})\), \(A\) is real and \(a=A\) formally. In the transport equation this yields
\[
 k A_t=\Im\frac{\alpha[(2ikS+S_t)A_t+\nabla_b S\cdot\nabla_b A]}{1+\alpha S}.
\]
The fast mean of the right side is zero at each order. Hence \(A_t=0\) and \(A=f(b)\). The incident harmonic of the equation for \(aV\) now gives \(Q_j f=0\) for each \(j\ge1\). For the Kelvin coefficient the fourth coefficient is \(K^2R^4>0\). Vanishing \(f\) makes the transported solution zero on a smaller tube. This also covers a fixed phase times a real multiplier. A variable complex phase changes the transport equation used here.

# Proposition 46. The local phase of two physical fields in a common chamber

## statement

Let \(U_A,U_B\) be the physical fields of two original obstacles. Suppose on a nonempty open subset of any component of their common fluid a fixed invertible real matrix \(M\) sends the direction of \((\Re U_A,\Im U_A)\) to that of \((\Re U_B,\Im U_B)\), as unoriented real lines wherever both vectors are nonzero. Throughout that component
\[
                (\Re U_B,\Im U_B)=c\,M(\Re U_A,\Im U_A)
\]
for a constant real \(c\ne0\). The hypothesis allows distinct intensities and applies in a bounded hidden chamber. For one physical field \(U\) and an arbitrary local Helmholtz field \(v\) with \(\Im(v\bar U)=0\), the only additional local possibilities away from the symmetry axis are \(v=(c_0+c_1\vartheta)U\), where \(U\) is invariant under rotations about a line parallel to \(d\) and \(\vartheta\) denotes a local branch of azimuth around that line.

## proof

On a subpatch with \(U\ne0\), \(a=v/U\) is real analytic and real. Put
\[
       L=\Delta+2\nabla\log|U|\cdot\nabla,\qquad
       X=\nabla\arg U\cdot\nabla .
\]
Then \(La=Xa=0\). The coefficients are real analytic rational expressions in the two quadratures of \(U\) and their derivatives, with denominators powers of \(|U|^2\). Their holomorphic extensions define complex-linear equations for the continued \(a\).

At a point where \(X\ne0\) and the Hessian of \(\arg U\) on \(X^\perp\) has unequal eigenvalues, the third derivatives of \(a\) are linear combinations of its derivatives of order at most two. The principal equations from two derivatives of \(Xa=0\) kill every homogeneous symmetric cubic symbol with an \(X\) index. A derivative of \(La=0\) and one of \([L,X]a=0\) take the two remaining tensor traces, against the identity and \(2\operatorname{Hess}\arg U\). In a transverse diagonal basis these equations give \(T_{11j}=T_{22j}=0\) for each \(j\). This exhausts a symmetric cubic in two transverse dimensions.

Such a point exists in the actual fluid. Its outgoing far field \(F\) is nonzero by Rellich and the nonvanishing of \(p\) on the wall. In a direction \(\theta\ne\pm d\) with \(F(\theta)\ne0\), the phase gradient is \(kd+O(r^{-1})\), and the leading Hessian is
\[
 -\frac{k^2}{4\pi r}(\theta-d)\otimes(\theta-d)
             \Im\big(F(\theta)e^{ikr(1-d\cdot\theta)}\big)+O(r^{-2}).
\]
This follows by differentiating the compact-source expansion of the total field. Along suitable radii the transverse restriction has unequal eigenvalues. Fix a nonzero Cartesian minor of the third-derivative system at this point. Clearing denominators and multiplying by \(|U|^2\) gives a nonidentically zero analytic function \(D\) throughout the connected own exterior. On \(D\ne0\) the jet \(J=(a,\partial a,\partial^2a)\) solves a complete first-order system \(\partial_iJ=C_iJ\) with analytic rational coefficients.

Choose regular real endpoints in the initial patch and at a remote backward port. A compact embedded real path in the own exterior between them has a connected complex neighborhood carrying the holomorphic extensions of the true quadratures. One obtains it by shrinking a finite chain of real-centered neighborhoods with matching analytic germs. Within this neighborhood the endpoints can be joined while avoiding \(D=0\). Locally in complex balls this follows by detouring around the isolated zeros on complex lines through regular points. A solution germ of the jet system can be carried along this path. On each regular ball the radial linear ODE continued from its center has a solution holomorphic in the endpoint, agrees with the given germ near the center, and thus satisfies all the original jet equations on the ball by the identity theorem. Reversing the chain recovers the initial germ. This step only continues a solution of the two scalar equations; the second obstacle need not have fluid along the path.

At the real backward port the real and imaginary parts of the continued amplitude solve both equations separately. Extend each along \(X\) into a backward tube by the analytic transport equation. Small transverse disks flow to disks with nonsingular limiting map since the transverse drift is \(O(t^{-2})\). On the transported open set \(La=0\) persists by analytic identity. Apply Proposition 45 with \(Q=k^2\) on a smaller fixed disk at large \(t\). It gives a harmonic \(f(b)\) and \(a=f\) to every inverse power. The first harmonic of its transport equation also gives \(\nabla_b S\cdot\nabla f=0\) to every order. The convergent expansion of the true \(S\) makes this identity exact. Hence \(f(b)\) solves the actual transport equation with the same limits, so \(a=f\) exactly and \(\nabla_b f\cdot\nabla_b s=0\).

If \(f\) is nonconstant, choose a small transverse disk where \(f\) and a harmonic conjugate \(g\) are conformal coordinates. Write \(s=H(g,t)\). Its physical equation becomes
\[
                   |\nabla g|^2 H_{gg}+ H_{tt}+k^2H=0 .
\]
If \(H_{gg}\) vanishes identically, \(H\) is affine in \(g\) and its two coefficients are combinations of \(\cos kt,\sin kt\). Decay at two different \(g\)'s forces \(s=0\), which is impossible. Differentiating with respect to \(f\) now gives \(\partial_f|\nabla g|^2=0\) by analyticity. For the holomorphic function \(h=f+ig\) of \(w=b_1+ib_2\), \(\log|h'|\) is harmonic and depends only on \(g\), so it equals \(C g+C_0\). Thus \(h'\) is a constant multiple of \(e^{-iCh}\). If \(C=0\), \(f\) is affine and a fixed transverse translation derivative kills \(s\) locally, hence throughout the connected fluid. Decay along that direction in a remote open half-space forces \(s=0\). If \(C\ne0\), \(e^{iCh}\) is affine in \(w\). Therefore \(f\) is a constant plus a real multiple of \(\arg(w-w_0)\). The corresponding angular derivative kills \(s\) and \(p\) locally, hence throughout the own fluid. Two distinct parallel axes would give a nonzero transverse translation derivative by subtracting their generators. The two real components of the transported amplitude consequently use the same axis if either is nonconstant.

Locally continue the azimuth back along the complex path. Its differential is single-valued off \((b_1-\Re w_0)^2+(b_2-\Im w_0)^2=0\). One can slightly perturb the reverse path within the same finite chain of regular balls to avoid that additional divisor, initially choosing a generic real starting patch off the axis. The continued azimuth is defined up to a constant and the jet germs are unaffected in that chain. This gives the stated local form back on the real patch, with real coefficients by reality. Rotational invariance of the field near infinity also gives rotational invariance of the body by Proposition 6 and continuity of its rotation orbit, if this geometric conclusion is desired.

Finally apply \(M^{-1}\) to the actual two quadratures of \(U_B\) and use them as the quadratures of \(v\). A nonconstant angular multiplier would yield \(J_\ell^2 U_B=0\) on the patch for the generator \(J_\ell\) about the axis, since \(J_\ell U_A=0\) and \(J_\ell\vartheta=1\). This analytic identity continues to all of \(G_B\). Full circular orbits in a remote open set lie in \(G_B\). Periodicity on those circles makes \(J_\ell U_B=0\) there, hence everywhere in its own fluid. This contradicts a nonzero angular slope on the original patch. The multiplier is constant, and continuation inside the common component proves the conclusion. For an arbitrary second local solution the angular exception occurs already for \(v=\vartheta U\) in a sector in the exterior of a ball.

# Proposition 47. Algebraic relations between the two physical phases

## statement

On any component of the common fluid, let \(r_j=U_j/\overline{U_j}\) wherever \(U_j\ne0\). If any nonzero polynomial in the two complex variables \(r_A,r_B\) vanishes on an open patch, one fixed invertible real matrix relates the two full quadrature vectors throughout the component. Consequently, on a chamber without that constant linear relation the two phase values satisfy no polynomial relation on any open patch.

## proof

A real phase cannot be constant on an open set of either own exterior. Otherwise a real quadrature would vanish identically there and then at infinity, in conflict with the traveling plane. An irreducible factor of the given polynomial therefore supplies an algebraic curve with both coordinate projections nonconstant. On a smaller regular patch \(r_B\) is an algebraic function of \(r_A\), and in local real angle coordinates \(\phi_B=h(\phi_A)\) modulo \(\pi\), with \(h'\ne0\). Put
\[
 \Psi(\phi)=|h'(\phi)|^{-1/2}e^{ih(\phi)},\qquad
 \gamma=-\Psi''/\Psi.
\]
The real and imaginary parts of \(\Psi\) have constant nonzero Wronskian \(\operatorname{sgn} h'\). Thus \(\gamma\) is real. It is algebraic in \(r=r_A\) because
\[
 h'=\frac r{r_B}\frac{dr_B}{dr},\quad
 \frac d{d\phi}=2ir\frac d{dr},\quad
 \gamma=(h')^2+\frac{h'''}{2h'}-\frac34\left(\frac{h''}{h'}\right)^2 .
\]
Derivatives of an algebraic branch are algebraic by implicit differentiation. Choose an irreducible polynomial \(H(r,\gamma)=0\). Locally write \(U_B=a|U_A|\Psi(\phi_A)\) with \(a\) real and nonzero. Substitution in the field equation and the Wronskian give
\[
              Xa=0,\qquad La=(\gamma-1)|\nabla\phi_A|^2 a
\]
with \(X,L\) from Proposition 46. Indeed the coefficient of \(\Psi'\) is \(2|U_A|\nabla\phi_A\cdot\nabla a\), using the imaginary part of the equation for \(U_A\).

The zeroth-order term leaves the third-derivative minor from Proposition 46 unchanged. Continue the linear system to a regular backward port along a complex path avoiding its determinant and the pullbacks of the finitely many exceptional \(r\)-values of the algebraic branch, including poles. These extra analytic hypersurfaces can be avoided in the same connected complex tube, since \(r\) is nonconstant. Continue the chosen algebraic branch along the path. At the new real port \(a,\gamma\) can both be complex. Start where \(a\ne0\) and extend \(a\) along the real transport into a full backward tube. There
\[
                    g=1+\frac{La}{|\nabla\phi_A|^2 a}
\]
is real analytic with complex values, after shrinking the initial disk. By analytic identity \(H(r_A,g)=0\) everywhere on the tube, including angles where the original choice of algebraic formula might have had a branch point. The transport expansions of Proposition 45 give \(a=f(b)+O(t^{-1})\) with transverse derivative convergence and vanishing time derivatives. At any fixed \(b\) in a smaller disk with \(f(b)\ne0\),
\[
                      g(t,b)\longrightarrow 1+\frac{\Delta_b f(b)}{k^2 f(b)} .
\]
But \(r_A=e^{2i(-kt+c+O(t^{-1}))}\) approaches every point of the unit circle along sequences. The polynomial \(H(r,g_\infty)\) therefore vanishes for all \(r\). Irreducibility gives \(\gamma=g_\infty\) constant on the initial branch, and that value is real.

The cases \(\gamma=0\) and \(\gamma=-\eta^2<0\) make \(r_B=\Psi/\bar\Psi\), on the real phase interval, an invertible Möbius transformation of \(\log r\) and \(r^{-i\eta}\), respectively. This follows from the two independent solutions of the constant-coefficient equation for \(\Psi\). Both have infinite monodromy around \(r=0\), whereas an algebraic branch has finitely many values at a regular point. For \(\gamma=l^2>0\) it gives a Möbius transform of \(r^l\). In particular \(l\) is positive rational.

Use any nonzero real or imaginary component of the continued \(a\), since the potential is now real and constant times \(|\nabla\phi_A|^2\). The two scalar equations imply that \(W=a|U_A|e^{il\phi_A}\) solves Helmholtz on the backward tube. Absorb constant phases. With \(\xi=e^{2ikt}\), the factor of \(W\) following \(e^{-ilkt}\) is
\[
  a(1+\xi S)^{(1+l)/2}(1+\xi^{-1}\bar S)^{(1-l)/2}.
\]
Its coefficients in inverse powers of \(t\) are finite sums of polynomial-coefficient derivatives of \(f\), by Proposition 45. Here \(\Delta_b f=k^2(l^2-1)f\). Comparing each fast harmonic using the Helmholtz equation for \(W\) gives only indices \(0\) and \(l\): at any other index \(h\) the first nonzero coefficient would be killed both by a power of \(\Delta_b-k^2(l^2-1)\) and by that operator plus \(k^2[l^2-(2h-l)^2]\). The latter constant is nonzero.

Fix \(b\) where \(f\ne0\) and \(S(t,b)\) is nonzero as a series. Such \(b\) exists since the physical expansion of \(S\) converges and \(s\) cannot vanish on an open patch. For nonintegral \(l\) the factor of \(W\) has only its constant fast harmonic, while its quotient by its conjugate has, after removing the carrier oscillation, the factor \((1+\xi S)^l/(1+\xi^{-1}\bar S)^l\). Its first nonzero positive fast coefficient at the leading order of \(S\) is \(l\) times that coefficient of \(S\), a contradiction. For integral \(l\) write the factor as \(A+\xi^l B\). Its phase identity gives
\[
        (A+\xi^l B)(\xi+\bar S)^l
             =(\xi^l\bar A+\bar B)(1+\xi S)^l .
\]
Over the Laurent series field in \(t^{-1}\), the right side has a root of multiplicity at least \(l\) at \(\xi=-1/S\). There \(\xi+\bar S\ne0\), and \(A+\xi^l B\) has at most a simple nonzero root since \(A\) has nonzero leading coefficient \(f\). Thus \(l=1\). The two quadratures of \(\Psi\) are independent real linear combinations of \(\cos\phi,\sin\phi\). Proposition 46 gives the asserted constant relation between the two physical fields.

The nonempty physical scatterer enters in the use of \(S\ne0\). For comparison the unobstructed field \(e^{ikz}\) and the local Helmholtz field \(e^{imkz+k\sqrt{m^2-1}\,b_1}\) have \(r_B=r_A^m\) for every integer \(m\ge2\). This calculation imposes no algebraic relation on a hidden chamber of an arbitrary equal-data pair.

# Proposition 48. Independent phase gradients in a bounded common chamber

## statement

Let \(V\) be a bounded component of the common fluid of two original obstacles and \(J_j=\Im(\overline{U_j}\nabla U_j)\) their actual currents. Either one constant invertible real matrix relates their quadrature vectors on \(V\), or \(J_A,J_B\) are linearly independent on an open dense subset of full measure there. In the second case the two real phase angles are independent local coordinates in two directions. No algebraic dependence hypothesis is needed.

## proof

Suppose \(J_A\times J_B\) vanishes identically on \(V\). At a point of \(\partial V\cap\Gamma_B\cap G_A\) the full \(B\)-fluid half of a small neighborhood belongs to \(V\). Writing \(t\) for its normal distance, \(q\) for the true \(B\) conormal and \(H\) for the coefficient of the first normal derivative in the Laplacian there, one has
\[
 U_B=tq-\tfrac12t^2Hq+O(t^3),\qquad
 t^{-2}J_B\longrightarrow\Im(\bar q\nabla_{\Gamma_B}q).
\]
The expansion follows from the zero boundary trace and the Helmholtz equation. Its limit is tangent and is nonzero on a dense open subset of each face. Indeed if it vanished on a patch, either both Cauchy traces would vanish on a subpatch, or a nonzero conormal there would have constant phase. A real quadrature would then have zero Cauchy data, contrary to the traveling plane at infinity. Collinearity and continuity imply that \(J_A\) is tangent to the entire \(B\)-only face. At points on \(\Gamma_A\) it is zero.

Extend \(J_A\) by zero into \(A\), giving a locally Lipschitz field by smoothness up to the own wall and its zero boundary value. A trajectory from \(V\) cannot reach an equilibrium on \(\Gamma_A\) in finite time, or cross a smooth \(B\)-only face where the field is tangent. The flow thus exists in the bounded chamber for all time and preserves volume by \(\operatorname{div}J_A=0\). Almost every point is recurrent. For example, for the time-one map the set of points of any given ball that never return has disjoint forward iterates of equal measure and hence measure zero. Taking the points visiting only finitely often and a countable base gives recurrence.

Start at a recurrent point where both fields have regular nonzero phases. Along its orbit \(J_A\) never vanishes and a continuous lift of the phase increases at rate \(|U_A|^2|\nabla\phi_A|^2\). Infinitely many returns to a smaller regular neighborhood each give a fixed positive increase over a short subsequent interval. After a sufficiently large return close the trajectory by a short path in this neighborhood. The projective phase of \(U_A\) has nonzero winding on this loop, which avoids its zeros.

The projective phase of either actual field extends as a real-analytic submersion off an exceptional set of real dimension at most one in each own fluid. To see this, on a regular analytic zero surface of one quadrature the other either vanishes identically on a local patch or has zeros there of dimension at most one. In the former case write \(U=wG\) for a real analytic defining coordinate \(w\) and nonzero analytic \(G\); the projective phase is that of \(G\). A nonzero real Helmholtz quadrature cannot have a two-dimensional stratum of critical zeros, which would supply zero Cauchy data. Where \(U\ne0\), a two-dimensional stratum of zero phase gradient likewise gives zero Cauchy data for a quadrature. On the common regular zero surface a constant repaired phase on an open patch also makes its same real quadrature's normal derivative vanish. Real analytic preparation or stratification on countably many charts therefore leaves at most countably many smooth curves and points to avoid. Perturb the loop a little off these sets for both fields, keeping its winding and staying in \(V\). In a ball a polygonal perturbation suffices since the cone over a smooth curve from a fixed endpoint has three-dimensional measure zero.

Along the resulting loop the local projective phases are submersions with collinear differentials, including at ordinary repaired zeros by continuity. Locally \(\phi_B=h(\phi_A)\) for a real analytic \(h\) with \(h'\ne0\), on real lifts. On a closed trip the lifted \(\phi_A\) changes by \(m\pi\), \(m\ne0\). The successive germs of \(h\) extend along this path of one real variable, with retraced intervals giving the same germs by analytic identity. They cover the whole interval between the two endpoints. The return to the identical physical germs gives \(h(s+m\pi)=h(s)+N\pi\) near the initial angle, and \(N\ne0\) since \(h'\) has constant nonzero sign. Repetition gives an analytic immersion on the entire real phase line with this period relation.

Use \(\Psi,\gamma,a,X,L\) as in Proposition 47. The scalar \(\gamma\) is real analytic and periodic on the finite phase cover with period \(|m|\pi\). To continue the jet system to a backward port, choose a real path in \(G_A\) avoiding the at most one-dimensional exceptional set of the repaired \(A\) phase. Its phase lifts along the path, so the chosen \(\gamma\) is analytic on a complex tube about the compact embedded path, including through regular common zero walls. In that tube take the determinant-avoiding complex path of Proposition 46. On the backward real tube continue the lifted periodic \(\gamma\) along the true phase and extend \(a\) by transport. The scalar equation with this coefficient persists by analytic identity. Taking a nonzero real or imaginary part of \(a\), its transverse limit is nonzero at some \(b\). There the limit of \(1+La/(|\nabla\phi_A|^2a)\) exists as in Proposition 47. The lift of the phase has form \(-kt+\mathrm{constant}+O(t^{-1})\), so \(\gamma\) has this same value at every point of its period. Thus it is constant.

The two independent real solutions comprising \(\Psi\) return after \(m\pi\) with multiplier \((-1)^N\). The constant-coefficient scalar equation for them therefore has \(\gamma=l^2>0\). The harmonic and root-multiplicity argument in Proposition 47 applies for all real \(l>0\), and gives \(l=1\). Hence the phase map is projective linear near the initial point. Proposition 46 yields the constant relation of the true quadratures on all of \(V\). Conversely a constant matrix \(M\) gives \(J_B=(\det M)J_A\). If collinearity fails somewhere, a component of the real analytic cross product is nonzero, giving the asserted dense and full-measure alternative.

For the original comparison, each hidden chamber is subject to this dichotomy. Equal far fields say which alternative holds on the unbounded component but do not determine which one holds on each bounded component.

# Proposition 49. Physical Cauchy data after a complex radial half-turn

## statement

Let \(S=\partial B_a(c)\) intersect each of two original walls transversely, allowing an empty intersection. Extend each total field by zero inside its own material. Write \(f,g\) for its value and outward radial derivative on \(S\), in the distributional sense or by taking the ordinary traces off the intersection curves. Set \(r=ae^{i t}\) in the spherical radial equation. The initial data for the field on this real time cylinder are \(f,ia g\). At \(t=\pi\) relabel the angular variable by its antipode and divide the time derivative by \(ia\) to get a new pair of Cauchy traces on the original real sphere.

If both physical trace pairs agree on an open spherical cap, and the two returned trace pairs agree there as well, the physical trace pairs agree on the whole sphere. In particular, for a hypothetical equal-data pair, take a sphere meeting its unbounded common exterior on one open cap and the material of just one member and the own fluid of the other on another. The two returned value-and-derivative pairs differ on every open exterior cap of that sphere.

For an individual wall write \(q=\partial_\nu U\) with the normal directed out of the material, and let \(K_\pm(x)=e^{\pm ik|x|}/(4\pi|x|)\). The returned pair is the sum of the initial pair and the two real spherical traces of
\[
                 \int_{\partial D\cap B_a(c)}
                     (K_++K_-)(x-y)\,q(y)\,dS_y .
\]
The normal derivative in this expression holds the integration set fixed. The reflected physical field has the same return rule with the conjugate conormal.

## proof

Use angular variable \(\omega\) and the normalized field \(\psi=e^{it/2}U\). Substitution of \(r=ae^{it}\) in the radial equation yields
\[
  \partial_t^2\psi-\Delta_{S^2}\psi+
                \big(\tfrac14-k^2a^2e^{2it}\big)\psi=0.
\]
This wave evolution makes sense also for distributional spherical data. For example, the energy of each angular coefficient with the positive weight \(1+l(l+1)\) bounds its growth over a fixed time interval by a constant independent of \(l\), by differentiating that energy. Multiplication by \(e^{it/2}\) and its inverse is smooth. This defines the value and the derivative of \(U\) used in the statement without requiring a holomorphic field in the material.

For the spherical harmonic of order \(l\) and index \(m\) write the radial solution as \(A_{lm}j_l(kr)+B_{lm}y_l(kr)\). The Wronskian \(j_l(ka)k y'_l(ka)-k j'_l(ka)y_l(ka)=1/(ka^2)\) determines both coefficients at every \(a>0\). Both radial functions are single-valued at nonzero complex \(r\). The parities of \(j_l,y_l\) are respectively \((-1)^l,(-1)^{l+1}\), while the angular harmonic has parity \((-1)^l\). At the antipodal endpoint \(\partial_t/(ia)\) is the real outward radial derivative in the relabeled direction. Thus if \(D_{\rm reg},D_{\rm sing}\) denote the two Cauchy contributions at \(a\), the input is \(D_{\rm reg}+D_{\rm sing}\) and the output is \(D_{\rm reg}-D_{\rm sing}\).

The first contribution is the trace of a Helmholtz solution throughout the ball. The second is the trace of a Helmholtz solution on its full exterior. For clarity, on compact real \(s>0\) intervals the large-order estimates are
\[
 j_l(s)=\frac{s^l}{(2l+1)!!}\big(1+O(l^{-1})\big),\qquad
 y_l(s)=-\frac{(2l-1)!!}{s^{l+1}}\big(1+O(l^{-1})\big).
\]
These follow from the regular power series for orders \(l+\tfrac12\) and \(-l-\tfrac12\), or the fixed-argument spherical Bessel recurrences. Their first derivatives follow from \(s u_l'=l u_l-s u_{l+1}\), using the equivalent backward recurrence for the regular term. The Wronskian formulas therefore give only polynomial factors in \(l\) in each projected pair on \(S\). At distance from \(S\) the regular series acquires a factor \((r/a)^l\) inside, and the singular series a factor \((a/r)^{l+1}\) outside. The projected traces and their derivatives are attained distributionally at \(S\). For the physical traces \(f\in H^1(S)\), \(g\in L^2(S)\), the projected Dirichlet traces are \(H^1\) and the normal traces \(L^2\), by the same estimates. Both extensions are locally \(H^1\) up to \(S\). If the input and output differences vanish on the cap, both extensions have zero Cauchy data there. Extension by zero across a smaller cap gives a local Helmholtz solution in distributions. Unique continuation in the connected ball and in its connected exterior kills both extensions. A zero full pair on a material/fluid discrepancy patch would also force one actual total field to vanish throughout its own exterior by the same Cauchy uniqueness. Its prescribed plane at infinity precludes this.

To identify the physical source terms, take a real point \(y\) off \(S\). The two roots in \(r\) of \((c+r\omega-y)^2=0\) both have modulus \(|y-c|\). Coincident roots for an aligned source have the same modulus. The continued root along the half-circle cannot encounter a zero. Its endpoint sign is constant for \(y\) in either component of \(\mathbb R^3\setminus S\). Take \(y=c\) to get the negative real root for the interior component and a sufficiently distant source to get the positive one for the exterior. Each inner source thus changes \(K_+\) into \(-K_-\). The plane is entire. Applying these rules to the physical zero extension \(p-K_+*(q\,dS_{\partial D})\) gives the formula for sources separated from \(S\).

One may exclude a collar of width \(\epsilon\) around \(S\) in the source integral and then let \(\epsilon\) decrease to zero. Pair the spherical field or its radial derivative with any smooth angular test. The resulting single-point-source integrals stay bounded uniformly as \(y\) tends to \(S\). For the derivative, in local coordinates on \(S\) with transverse separation \(b\) and tangential distance \(\rho\), its singular part in absolute value is bounded by \(C(|b|+\rho^2)(b^2+\rho^2)^{-3/2}\). Its integral against \(\rho\,d\rho\) is uniformly bounded. The value has the weaker inverse-distance bound. The same estimates apply to the switched kernels. The transverse intersection curves have zero area on the source wall. Dominated convergence for the paired data and continuity of the wave evolution on distributions give the asserted return, including all sources on either side of a crossing sphere. These arguments use the Cauchy data of the genuine zero extensions. Equality of the outgoing measured fields on the unbounded common exterior gives their initial exterior cap traces. It does not prescribe the returned traces on a sphere that cuts the materials.

# Proposition 50. Spherical returns at one real observation point

## statement

Fix \(x\) in the unbounded common exterior of two original bodies with equal far fields. For centers \(c\ne x\), take the sphere through \(x\) about \(c\), and evaluate the returned field of Proposition 49 at \(x\). If the returned values agree for almost every center, the bodies coincide. For distinct bodies a nonempty open set of regular centers gives different returned values at \(x\). If \(x\) lies strictly beyond a supporting plane for both bodies, the same uniqueness implication holds using just a nonempty open cone of center directions \(e\) for which \(e\cdot(y-x)>0\) on both walls, with all positive distances along those directions.

## proof

Put \(\mu=q_A\,dS_A-q_B\,dS_B\), so \((\Delta+k^2)w=\mu\) for the compact difference \(w\) of the two zero-extended physical fields. The initial values agree at \(x\). Apply the inversion \(y\mapsto \xi=(y-x)/|y-x|^2\) to the measure
\[
              \frac{\cos(k|y-x|)}{2\pi|y-x|}\,d\mu(y)
\]
and denote its image by \(\sigma\). The walls are bounded and at positive distance from \(x\), so \(\sigma\) has compact support disjoint from the origin. Write \(c=x+t\). The inequality \(|y-c|<|x-c|\) becomes \(t\cdot\xi>1/2\). The preceding proposition identifies the difference of the two returned values with exactly \(\sigma\{\xi:t\cdot\xi>1/2\}\). Almost every center is regular. Indeed, for a fixed direction \(e\) the exceptional positive radii are critical levels of the smooth function \(e\cdot\xi\) on either inverted wall, under the change of variable \(t=s e\). Sard's theorem gives them one-dimensional measure zero.

If the returns agree almost everywhere, for almost every \(e\) the pushforward of \(\sigma\) to the real axis under \(\xi\mapsto e\cdot\xi\) has vanishing upper tail for almost every positive threshold. Taking its distributional derivative gives zero measure on the positive half-line. The opposite direction gives zero measure on the negative half-line. Its Fourier transform is consequently the constant \(\sigma(\mathbb R^3)\) on the entire line of frequencies parallel to \(e\). By continuity this holds for all directions. Fourier injectivity gives \(\sigma=\sigma(\mathbb R^3)\delta_0\), and its support excludes zero. In the cone case the projected measures were supported strictly on their positive half-lines from the start. The compact measure's Fourier transform vanishes on an open real cone and thus everywhere by real analyticity.

It follows that \(\mu\) is supported on the finitely many spheres about \(x\) in the housing on which \(\cos(k|y-x|)=0\). Each such sphere has an open patch free of \(\mu\). A path from \(x\) to infinity in the open common exterior crosses that sphere at a point a positive distance from both walls. In each intervening annulus \(w\) solves the homogeneous Helmholtz equation. It vanishes on the unbounded outer annulus by the data. Passing inward through the source-free patches and applying unique continuation in each connected annulus gives \(w=0\) everywhere by continuity. If the materials differed, the regular one-sided open materials would give a ball in one material and in the other's own fluid. The latter field would vanish there, contrary to continuation to its prescribed plane at infinity. This proves the implication. At a regular center the integrals over spherical source portions are continuous under small changes of center by dominated convergence and the zero area of the cut curves. A discrepancy at almost-everywhere level therefore gives an open set of discrepancies among regular centers. The extra returned values in this statement involve portions of the physical sources on spheres that can traverse the two materials.

# Proposition 51. The first cap swept from an exterior point

## statement

Suppose two distinct original bodies have equal data, and fix any \(x\) in their unbounded common exterior. Invert each material about \(x\) by \(I_x(y)=(y-x)/|y-x|^2\), writing \(h_A',h_B'\) for the support functions of the inverted materials. They differ for almost every direction \(e\). For almost every such \(e\) for which \(h=\max(h_A'(e),h_B'(e))>0\), let \(y_0\) be the physical source point attaining that larger support in inverted coordinates. The maximizer is unique and has nonzero physical conormal \(q(y_0)\). Its inverted wall has positive Gaussian curvature \(K\) there.

Let \(c=x+s e,\ a=s\), \(R=|y_0-x|\), \(C(R)=\cos(kR)/(2\pi R)\) and \(\epsilon=h-1/(2s)\). For sufficiently small positive \(\epsilon\), exactly one of the two walls meets the open sweeping ball. The difference, between the two members, of the returned Cauchy pair minus the initial Cauchy pair at \(x\) is
\[
       \pm\frac{2\pi R^4 q(y_0)}{\sqrt K}\,
        \epsilon\,\big(C(R),\,hR C'(R)\big)+o(\epsilon).
\]
At least one coefficient is nonzero. The sign is positive if the first wall belongs to the first member. The derivative refers to the sphere's outward radial direction at \(x\). Curvature positivity here is a consequence at almost every selected support direction.

## proof

A common supporting point of the two inverted materials would have the same outward normal on both. Its supporting open outer half-space is accessible from inverted infinity, which represents the arbitrarily small common fluid neighborhood of the original \(x\). In the one-point compactification that neighborhood belongs to the same complementary component as the neighborhood of the original infinity. Paths may avoid either isolated point in its open three-dimensional neighborhood. Pull the contact and access back through the smooth inversion at the supporting point. They give two parallel physical walls at an exposed point. The complete original exposed-contact proof, reproduced in reference 17, gives equality of their connected oriented boundaries and bodies in precisely this situation. No covariance of the scattering equation under inversion enters.

The support functions are Lipschitz. At a density point of their equality set where both are differentiable, their difference has zero derivative. The maximizing point of a differentiable support is unique and equals \(h e+\nabla_{S^2}h\), by taking directional derivatives of its homogeneous support function. A positive-measure equality set would therefore give a common supporting point. Almost every direction is also a regular value of both smooth Gauss maps. At a maximizer with such a normal, the supporting second form is positive semidefinite and invertible, hence positive definite. The physical complex conormal is nonzero for almost all the selected directions. Indeed its zero set on a wall has area zero. Otherwise its vanishing at a density point would be flat to all tangential orders, as seen from the first nonzero Taylor polynomial if one exists. The true zero Dirichlet condition and the Helmholtz equation would then give vanishing of the full boundary jet. This contradicts the finite boundary vanishing order proved in reference 17 for any nontrivial real quadrature of the physical wave. Inversion and the smooth Gauss map preserve area-nullity of the image.

For one of these directions put \(\xi_0=I_x(y_0)\). Compactness, uniqueness and the strict gap between supports show that for small \(\epsilon>0\) the entire cap \(\{e\cdot\xi>h-\epsilon\}\) comes from one small neighborhood of \(\xi_0\) on just the one wall. Its spherical-source area in the *inverted* surface is \(2\pi\epsilon/\sqrt K+o(\epsilon)\): in orthonormal tangent coordinates the height loss is a positive definite quadratic form divided by two, plus \(o(|u|^2)\). Rescaling \(u\) by \(\sqrt\epsilon\) gives the area of the limiting ellipse, and the smooth surface area Jacobian tends to one. The original-to-inverted length scale is \(R^{-2}\), so the conormal measure in inverted surface area has density \(R^4 q(y_0)+o(1)\). Proposition 49 supplies the value kernel \(C(R)\) and its true radial derivative with the ball held fixed. The unit direction for that derivative at \(x\) is \(-e\), with
\[
       (-e)\cdot(x-y_0)/R=hR .
\]
Continuity of both kernels at positive distance from the observer proves the formula. The cosine kernel and its radial derivative have no common positive zero.

If the first contact occurs away from both real endpoints of the radial half-circle, the other true wall stays completely outside the sphere for a whole interval about the crossing. Along the half-circle it supplies a physical analytic continuation of the common germ that returns to its original value and derivative at \(x\). In fact its roots never meet zero, have positive real endpoint sign, and the starting real endpoint remains in the unbounded common fluid by continuing from just before contact. The displayed term must then be compensated when one tries to represent that same continuation by the first wall. A single real-analytic physical wall can already realize such compensation for a small penetration: extend its exterior Dirichlet solution through its analytic collar and apply Green's representation with both actual Cauchy traces on a slightly interior parallel surface. At a unique first tangency that replacement surface stays outside the sweeping ball for a short interval beyond the original contact. This local construction supplies no second physical zero wall.

# Proposition 52. A compact planar source with prescribed transverse jets around a full circle

## statement

Take a plane \(P\) containing the prescribed incident direction \(d\), use coordinates with \(P=\{z=0\}\), and let \((\rho,\phi)\) be polar coordinates there. Fix \(0<r_0<R\). For every integer \(N\ge0\), prescribe functions \(f_0,\ldots,f_N\) of \(\phi\) whose Fourier coefficients decay faster than \(e^{-T|m|}\) for every fixed \(T>0\). A smooth complex single-layer density supported compactly in \(\{\rho<r_0,z=0\}\) gives an exact field consisting of the unit plane and its outgoing potential such that
\[
             \partial_\rho^j U(R,\phi,0)=f_j(\phi)
                  \qquad(0\le j\le N,\ \phi\in\mathbb R).
\]
The same field and source give both exterior half-space solutions.

For every \(M\ge2\) this construction can give two transverse real analytic surfaces through that entire circle on which \(U\) vanishes to order greater than \(M\) along the circle, while the circle itself is the whole real zero set in a sufficiently small neighborhood. The leading complex factor of the two transverse jets may have any prescribed integer winding. Such finite-order fits leave the two exact zero walls in the original problem unconstructed.

## proof

For \(a<\rho\) let \(H_m(\rho,a)\) be the \(m\)-th angular Fourier coefficient of the outgoing kernel on a source ring,
\[
   (4\pi\sqrt Q)^{-1}e^{ik\sqrt Q},\qquad
   Q=\rho^2+a^2-2\rho a\cos\phi .
\]
Write \(l=|m|,\ \tau=a/\rho,\ b_l=\binom{2l}{l}/4^l\). On compact positive parameter sets \(a<\rho\),
\[
  (b_l\tau^l)^{-1}H_m(\rho,a)\longrightarrow
                             (4\pi\sqrt{\rho^2-a^2})^{-1},                 \tag{53}
\]
including every fixed number of parameter derivatives. To verify this, factor \(Q=\rho^2(1-\tau w)(1-\tau/w)\) for \(w=e^{i\phi}\). The coefficient for \(1/(4\pi\sqrt Q)\) is
\((4\pi\rho)^{-1}\tau^l\sum_{j\ge0} b_{l+j} b_j\tau^{2j}\). Now \(b_{l+j}/b_l\le1\) and tends to one for every fixed \(j\). The power series and its differentiated versions converge uniformly on the indicated compacts. Multiplication by \(\cos(k\sqrt Q)\), which is entire in \(Q\), multiplies this limit by its value at \(w=1/\tau\), namely one. Indeed its Laurent coefficients decay faster than any fixed geometric rate on parameter compacts by contour deformation. Each fixed index shift \(p\) of the preceding normalized coefficients tends to \(\tau^{-p}\) times the limit as \(m\) goes to positive infinity. The shifted terms are bounded by a polynomial in \(1+|p|\) times \(\tau^{-|p|}\), also after fixed derivatives: the exponent difference \(\big||m-p|-|m|\big|\) is at most \(|p|\), and \(b_{|m-p|}/b_{|m|}\le C\sqrt{1+|p|}\). This justifies the convolution limit. The sine term divided by \(\sqrt Q\) is entire in \(Q\) and gives zero in (53). Evenness in \(\phi\) treats negative indices.

Use \(D_l=\partial_\rho+l/\rho\) in the radial jet rows. After division by \(b_l(a/R)^l\), the limiting column of values at \(\rho=R\) consists of the first \(N+1\) ordinary derivatives of the right side of (53). For distinct \(a_j\) these columns form an invertible matrix. After division by their zeroth entries, row \(s\) is a polynomial of degree \(s\) in \((R^2-a_j^2)^{-1}\) with leading coefficient \((-1)^s(2s-1)!!R^s\), with zeroth row one.

For any fixed \(m\), the analytic functions \(a\mapsto \partial_\rho^s H_m(R,a)\), \(0\le s\le N\), are linearly independent on \((0,r_0)\). At \(a=R\) from below the kernel integral has an analytic coefficient times \(\log(\rho-a)\) plus an analytic term locally at positive \(\rho=a\), with nonzero leading logarithmic coefficient. For this expansion localize the angular integral at zero and set \(v=2\sqrt{\rho a}\sin(\phi/2)\). Its even part integrates an even analytic amplitude against \(dv/\sqrt{(\rho-a)^2+v^2}\); the sine part of the original kernel is regular. Use a small fixed endpoint in \(v\) and expand the amplitude there. Integrating each \(v^{2j}\) gives analytic terms and a multiple of \((\rho-a)^{2j}\log(\rho-a)\), by the elementary integral recurrence. Taking an endpoint smaller than the radius of convergence justifies summation locally. Away from zero the remaining angular integral is analytic. Thus the successive derivatives have distinct leading pole orders, starting with the logarithm. An analytic linear dependence on \((0,r_0)\) would persist up to \(R\) and contradict these orders. The determinant in \(N+1\) distinct source radii is therefore a nontrivial analytic function for each \(m\). The triangular change from ordinary derivatives to \(D_l\) retains this property. Choose the radii in \((0,r_0)\) outside the countably many null determinant sets.

Replace each ring in each mode by a smooth radial bump of integral one in the radial area measure. Use disjoint supports about the fixed radii. For large \(l\) take fixed rescaled bump profiles of width comparable to \((1+l)^{-2}\). Since \((a/a_j)^l=1+o(1)\) on these bumps, the normalized columns still have the invertible limit in (53). For the finitely many other modes reduce the widths until the finite matrices are invertible. Subtract the exact incident jet from the prescribed jet and apply \(D_l\)'s triangular change to these rows mode by mode. The incident plane and its fixed derivatives have supergeometric angular Fourier decay by contour translation. The row change only costs a polynomial in \(l\). The normalized matrix inverses are bounded, and the individual inverse column scales grow at most geometrically times \(1/b_l\). The solved source amplitudes therefore still decay faster than every fixed geometric rate. Angular derivatives and radial derivatives of the chosen bumps cost fixed polynomial powers of \(1+l\). Summing the normalized bump densities times the solved Fourier amplitudes, with the usual \(2\pi\) angular integration factor absorbed in the columns, gives the required smooth compact density. Its actual single-layer potential is outgoing in all directions, even under \(z\mapsto-z\). The incident plane is also even in this choice of plane.

For the last assertion set \(h=\rho-R\), take an integer \(m_0\), and prescribe the derivatives at \(h=0\) of \(e^{im_0\phi}(h^2+i h^N)\) through an odd order \(N>M\). The two real local even meridional Helmholtz solutions \(V,W\) with angular order \(m_0\) and Cauchy values \(h^2,h^N\), respectively, and zero \(z\)-derivatives, exist by local analytic Cauchy theory since \(R>0\). Substitution into the equation \(\partial_{zz}+\partial_{\rho\rho}+\rho^{-1}\partial_\rho+k^2-m_0^2/\rho^2\) gives
\[
 V=h^2-z^2+O((|h|+|z|)^3),\qquad
 W=\Re(h+iz)^N+O((|h|+|z|)^{N+1}).
\]
The finite Taylor recurrence of the full equation and evenness in \(z\) give
\(e^{-im_0\phi}U=V+iW+O((|h|+|z|)^{N+1})\) uniformly about the circle. The two real sheets of \(V=0\) have slopes \(h=(\pm1+O(z))z\), by the analytic implicit function theorem applied to \(z^{-2}V(uz,z)\) near \(u=\pm1\). The vanishing through order \(M\) follows on each. Any actual nearby real zero off the circle would likewise have \(h=\pm z+O(z^2)\) from the real part, with \(z\ne0\). The imaginary part there has leading coefficient \(\Re(\pm1+i)^N z^N\), nonzero for odd \(N\). This proves the asserted failure of both sheets.

If one instead forces the full real reference \(e^{im_0\phi}h^2\) to every Taylor order, analyticity forces that trace throughout the unbounded planar region \(\rho>r_0\). Its growth contradicts the prescribed plane plus outgoing decay. Any sequence of these jet fits with increasing order and the fixed compact source housing must therefore have unbounded source total variation. A bounded subsequence would converge weakly as measures after extraction, and every fixed kernel derivative on the separated observation circle would pass to its limit. The constructed radiators are genuine compact sources. Their status as conormals of two complete zero walls would require additional global information.

# Proposition 53. Local transformations of one radiating field

## statement

Let \(U=I+s\) be a physical field outside a ball, where \(I=\sum_{j=1}^J a_j e^{ikd_j\cdot x}\) has finitely many plane atoms and \(s\) is outgoing with nonzero far field \(F\). Let \(K\) be a fixed closed ball centered at the origin and \(U_x(y)=U(x+y)\) for \(y\in K\). Suppose an autonomous real \(C^4\) function \(\Phi\) on neighborhoods in \(C^m(K;\mathbb C)\) of the profiles used and of the incident translate closure gives a Helmholtz solution \(V(x)=\Phi(U_x)\) for all sufficiently large \(|x|\). Then
\[
                    V(x)=L(U_x)+M(\overline{U_x})
\]
there for two fixed bounded complex-linear functionals \(L,M\). If \(V\) has finitely many incident atoms and purely outgoing remainder, \(M\) annihilates every Helmholtz solution on a neighborhood of \(K\). If its incoming atoms and full outgoing far field are those of \(U\), then at every member of the incident translate closure the differential of \(\Phi\) agrees with evaluation at the center on all such local Helmholtz solutions.

For a rule on a spatial jet of finite order \(m\), the first conclusion reads \(V=P(\partial)U+Q(\partial)\bar U\) for two constant-coefficient polynomials of degree at most \(m\). In the purely outgoing case the second term vanishes. In particular a jet rule applied to the original prescribed plane cannot produce a different plane direction with a purely outgoing remainder. These statements concern a rule tested on just the one physical input.

## proof

Write \(t(x)=(k d_j\cdot x)_j\bmod 2\pi\) and let \(H\) be the closure of these translations in the \(J\)-torus. Put \(j(t)(y)=\sum a_l e^{it_l}e^{ikd_l\cdot y}\). A character indexed by \(m'\in\mathbb Z^J\) is constant on \(H\) precisely when \(D_{m'}=\sum m'_j d_j=0\). For almost every \(\theta\), the ray \((t(r\theta),kr\bmod 2\pi)\), \(r>0\), is dense and recurrent on \(H\times S^1\). Indeed, for each \((m',n)\) with \((D_{m'},n)\ne(0,0)\), the equation \(\theta\cdot D_{m'}+n=0\) excludes at most a circle, a point or the empty set. Off their countable union the average of every nonconstant character on the ray tends to zero as its length tends to infinity. Uniform approximation by trigonometric polynomials gives uniform-distribution averages for continuous functions, and hence recurrence in every open set of positive Haar measure. Discard also the directions with \(F(\theta)=0\), and the circles or points where \(|D_{m'}|^2\pm2\theta\cdot D_{m'}=0\) for some \(D_{m'}\ne0\). The nonzero set of the real analytic \(F\) is open dense, so the remaining directions are dense.

Let \(L_t,M_t\) be the two complex-linear parts of the real differential, in the convention \(D\Phi_{j(t)}h=L_t(h)+M_t(\bar h)\). Expanding the physical outgoing kernel at \(r\theta+y\) on the fixed ball gives the leading term \(e^{ikr}F(\theta)e^{ik\theta\cdot y}/(4\pi r)\), with \(C^m(K)\) error \(O(r^{-2})\). The expansion is differentiable through two outer spatial derivatives with errors of the same order, by the exterior layer representation. Set \(V_0(t)=\Phi(j(t))\),
\[
 A(t,\theta)=L_t(e^{ik\theta\cdot y}),\qquad B(t,\theta)=M_t(e^{-ik\theta\cdot y}).
\]
Real Taylor expansion gives
\[
 V(r\theta)=V_0(t(r\theta))+
 \frac{e^{ikr} F(\theta)A(t(r\theta),\theta)+
       e^{-ikr}\overline{F(\theta)}B(t(r\theta),\theta)}{4\pi r}+O(r^{-2}).
\]
Compactness of the incident hull and \(C^4\) regularity give the same bound after two spatial differentiations of the remainder. Let \(D\) denote differentiation by translation in the three physical coordinates on \(H\). Applying \(\Delta+k^2\) and taking recurrent limits first gives \((D\cdot D+k^2)V_0=0\). In the coefficient of \(1/r\), angular derivatives of the explicit direction argument contribute only lower-order terms. The independent last circle phase separates the two exponentials, giving
\[
 (D\cdot D+2ik\theta\cdot D)A=0,\qquad
 (D\cdot D-2ik\theta\cdot D)B=0 .
\]
The Fourier multipliers on a nonconstant character of \(H\) are respectively \(-k^2(|D_{m'}|^2+2\theta\cdot D_{m'})\) and \(-k^2(|D_{m'}|^2-2\theta\cdot D_{m'})\). Both are nonzero in each retained direction. Thus \(A,B\) are independent of \(t\), for every direction by continuity. Set \(L=L_0,M=M_0\). Apply the chain rule to spatial translations of \(V_0(t(x))\). The derivatives of \(j(t(x))\) are linear combinations of plane waves on \(K\) at directions \(d_j\), where the two parts of the differential have just been fixed. Consequently \(V_0(t(x))-L(I_x)-M(\overline{I_x})\) is constant. Each term satisfies Helmholtz, so the constant is zero. Subtraction now leaves an exterior Helmholtz field uniformly \(O(r^{-2})\). Its spherical-harmonic coefficients each solve the free radial equation and are combinations of the two spherical Hankel waves. A combination decaying faster than \(1/r\) at every sufficiently large radius has both coefficients zero. This gives the formula for \(V\).

In the purely outgoing case the finite incident sums on the two sides must agree. Their difference is \(O(1/r)\) and a finite sum of distinct plane waves cannot decay at infinity, as follows by averaging its squared modulus over expanding cubes. The incoming spherical amplitude is then \(M_t(e^{-ik\theta\cdot y})\bar F(\theta)=0\), first on the nonzero set and then on the whole sphere. Equal full far fields also give \(L_t(e^{ik\theta\cdot y})=1\). To extend the plane-wave tests to all free germs on \(K\), represent a bounded functional on \(C^m(K)\) as a distribution on ambient tests by restriction to \(K\). If it annihilates every plane atom, its outgoing single-source potential has zero far field and hence vanishes off \(K\), since the exterior of a ball is connected. Applying the distributional Helmholtz equation to this compact potential against a cutoff of any free solution on a neighborhood of \(K\) proves the desired annihilation. Apply this to \(M_t\) and, when the far fields agree, to \(L_t-\mathrm{ev}_0\). For a finite jet the two functionals on jet space are constant-coefficient differential operators, and the same argument applies. Nonzero radiation holds for every original pure-plane obstacle, since vanishing radiation would leave its nonvanishing incident plane on the Dirichlet wall.

# Proposition 54. A quadratic differential operator preserving a complete sound-soft wall

## statement

Let a nonzero physical Helmholtz field \(U\) have zero trace on its entire compact connected smooth wall \(\Gamma\). Suppose \(P(\partial)U\) also has zero trace there, for \(P(\partial)=A:D^2+b\cdot\nabla+c\). If subtraction of a multiple of \(\Delta+k^2\) and multiplication by a nonzero complex scalar make the symmetric principal matrix real, then \(P(\partial)\) acts on Helmholtz fields as a constant. The lower-order coefficients may be complex.

## proof

After the indicated operations suppose \(A\) is real symmetric. Use the material-outward unit normal \(\nu\), \(S=D_\Gamma\nu\), \(q=\partial_\nu U\), \(t=\nu\cdot A\nu\), \(X=A\nu-t\nu\), and \(\mu=|q|^2\). The Hessian on two tangents is \(qS\), its mixed component is the tangential derivative of \(q\), and its normal component is \(-q\operatorname{tr}S\) by the equation. Thus the second trace gives
\[
 2X\cdot\nabla_\Gamma q+(\operatorname{div}_\Gamma X+b\cdot\nu)q=0,\qquad
 \operatorname{div}_\Gamma(\mu X)=-(\Re b\cdot\nu)\mu .
\]
The second equation uses multiplication by \(\bar q\) and the real part, including at its zeros. The conormal is nonzero densely by unique continuation from zero Cauchy data.

If \(A\) is nonscalar in three dimensions it has a simple extreme eigenvalue. Replace \(P\) by \(-P\) as needed to make this its largest eigenvalue \(\lambda\), with unit eigenvector \(n\). Put \(h(x)=n\cdot x\). Sufficiently high on this wall, \(\nu\cdot n>1/2\) by compactness and the outward support normal at every global maximum. Also \(X\cdot n=(\lambda-t)\nu\cdot n\). If \(\Re b\cdot n\ne0\), choose the sign of \(n\) making it negative. On a sufficiently high cap \(\Re b\cdot\nu<0\). Test the divergence identity with \(\psi(h)\), smooth, nonnegative and increasing, zero below that cap and positive above its lower level. The integrand in \(\int_\Gamma\mu[X\cdot\nabla\psi-(\Re b\cdot\nu)\psi]=0\) is nonnegative and positive on an open set where \(q\ne0\), a contradiction.

If \(\Re b\perp n\), solve \((A-\lambda I)\beta=\Re b\) in real vectors. Using \(e^{\beta\cdot x}\psi(h)\) in the same identity gives integrand
\[
 \mu e^{\beta\cdot x}(\lambda-t)
       [\psi'(h)\nu\cdot n+\psi(h)\beta\cdot\nu] .
\]
Choose \(\psi'>(2|\beta|+1)\psi\) on the open cap, by multiplying a smooth increasing cutoff by a positive exponential. The bracket is positive throughout the cap. Consequently \(t=\lambda\) everywhere on this cap, by the conormal density and continuity. Simplicity and the orientation force \(\nu=n\) there. Then \(h\) has zero tangential derivative on the open cap. A path on the connected wall from a highest point to a point below the cap must attain intermediate heights there, a contradiction. Such lower points exist because the wall bounds a nonempty open material. Finally if \(A\) is scalar, the wall condition reduces to \(q(b\cdot\nu)=0\). All unit normals occur at supporting points, so continuity gives \(b=0\). This proves the assertion on arbitrary allowed topologies.

# Proposition 55. Distinguishing a fixed pair with translates of its own scattered field

## statement

Suppose two distinct original obstacles have equal prescribed data. Write \(s\) for their measured common scattered germ outside a housing ball. For each sufficiently distant center \(x\in\mathbb R^3\), illuminate each original wall with the local incident field \(y\mapsto s(x+y)\), imposing the ordinary outgoing condition on its scattered response. For **every** sufficiently distant center the two responses have different full far fields. No direction exclusion is needed. On the exact forward ray \(x=rd\) their difference has a nonzero coefficient at a finite order \(e^{ikr}r^{-j-1}\), with \(1\le j\le \dim_\mathbb C V_R\) in the notation of Lemma 1. These are additional incident fields defined by the original measurement.

## proof

Use a housing ball containing both materials with a free collar. Let \(\mathcal M\) send any incident Helmholtz solution on a neighborhood of the closed ball to the difference of the two outgoing responses, using its negative traces as Dirichlet data. This map is continuous in the two boundary trace norms. Its kernel, as a space of germs on the ball, has dimension at most \(N=\dim_\mathbb C V_R\). Indeed the two total fields in the ball have equal Cauchy data on the outer sphere by Rellich and belong to \(V_R\). If their pair is zero, the incident solution can be glued across a collar sphere to the negative of one outgoing response, giving an entire outgoing solution. Thus the incident germ is zero. The physical atom \(p\) is in this kernel.

Take any \(N\) distinct large centers \(x_j\). The translated sources lie within balls of fixed radius about \(-x_j\). Choose the lower bound on \(|x_j|\) so large that all these balls miss the housing ball and their summed solid angles at the origin are smaller than \(4\pi\). There is a ray out of the housing that avoids them all. A linear relation \(c_0p(y)+\sum c_js(x_j+y)=0\) on the housing therefore continues into the unbounded complement of the translated balls. At infinity the decaying scattered terms force \(c_0=0\). Their outward amplitude is \(F(\theta)\sum c_j e^{ik\theta\cdot x_j}\). The nonzero analytic \(F\) forces the exponential sum to vanish everywhere. The outgoing point sources at \(-x_j\) with these coefficients have that sum as far field. Rellich, continuation through their finite complement and the individual pole singularities give \(c_j=0\) for every \(j\). Hence \(p\) and these \(N\) other incident germs are linearly independent. At most \(N-1\) centers in the whole large outer region can have equal responses. Enlarging the radius past this finite set proves the first assertion.

For the forward ray, put \(t=1/r\). Expanding the complete physical layer for \(s(rd+y)\) gives a convergent series
\[
 4\pi r e^{-ikr}s(rd+y)=\sum_{\ell\ge0} t^\ell H_\ell(y),
 \qquad H_\ell(y)=p(y)P_\ell(y)
\]
on the fixed housing, with convergence in any fixed finite smooth norm for sufficiently small \(|t|\). Indeed expand the analytic square root of \(1+2t\,d\cdot(y-z)+t^2|y-z|^2\) for wall source \(z\). Each \(P_\ell\) is polynomial of degree at most \(2\ell\), with top homogeneous term
\[
 F(d)\,\frac{(ik|y-(d\cdot y)d|^2/2)^\ell}{\ell!}.
\]
The linear-in-\(t\) phase correction gives this term. A later \(t^a\) phase correction has degree at most \(a+1<2a\), and denominator corrections also have smaller degree. The forward value \(F(d)\) is nonzero by the lossless optical identity and the nonzero physical radiation. The free germs \(H_0,\ldots,H_N\) are independent by their degrees. The first is \(F(d)p\). Applying \(\mathcal M\) to the convergent series proves the finite-order assertion. A translation of both bodies under the original plane leaves equality of their data with the usual translation phase. It supplies no measurement of these new responses.

# Proposition 56. Extension of matched local fields and physical remote reference bodies

## statement

For two fixed distinct original bodies and a fixed \(k\), there is a finite enclosing radius \(R_*\) with the following property. Every member of \(V_{R_*}\) of Lemma 1 extends uniquely to the two full exteriors and has a common entire incident field with ordinary outgoing remainders. In particular every locally defined incident Helmholtz solution on a neighborhood of \(\overline B_{R_*}\) giving equal responses extends to an entire incident solution.

If the original bodies match the prescribed plane, adding the same nonempty sound-soft reference body wholly outside a sufficiently large fixed ball makes their augmented far fields different under that same plane. The reference body can have arbitrary diameter and topology with its own exterior connected. All interactions with the reference body are included.

There is also a uniform finite collection of auxiliary experiments for bases known to lie strictly inside \(B_R\). Write
\[
 M=\#\{n\in\{1,2,\ldots\}^3:\ \pi^2 |n|^2/(2R)^2\le k^2\}.
\]
In addition to the baseline, take \(M\) disjoint reference balls outside \(\overline B_R\), each of radius less than \(\pi/k\), and add just one of them in each experiment. Equality of the baseline and of every augmented comparison entails equality of the bases. With \(M+1\) such reference experiments the baseline comparison can be omitted. These extra experiments use disconnected unions. The original problem provides only the baseline measurement.

## proof

Choose a housing radius \(R_0\) and restrict each \(V_R\), \(R>R_0\), to \(V_{R_0}\). The outer equality continues through the free annulus between the spheres, so the map really takes values there. Each restriction is injective by connectedness and unique continuation in both own fluids. The images form a decreasing chain in one finite-dimensional space. On integer radii the dimension reaches its smallest value at a finite \(R_*\). From then on all images agree. An element at \(R_*\) therefore has a unique extension to each larger integer housing, compatible on overlaps, and thus defines a global pair \(v_A,v_B\). With the material-outward conormals \(q_j\), extend each \(v_j\) by zero into its body. Then \(I_j=\widetilde v_j+S^+q_j\) is an entire distributional Helmholtz solution. The difference \(I_A-I_B\) is outgoing at infinity, since the total fields agree there. It vanishes by entire outgoing uniqueness. This proves the common-incident assertion without an imposed growth condition on that incident. If the local pair came from a locally specified incident \(h\) and two true outgoing responses, its difference from the entire incident can be glued in an outer collar to a difference of outgoing fields outside that sphere. The resulting entire outgoing solution is zero. Thus \(h\) itself has the asserted extension.

Enlarge the housing until the original \(U_A\) has modulus greater than \(1/2\) outside it. Suppose a reference material \(C\) disjoint from this closed housing gave equal augmented data. The smooth exterior collar of its whole boundary is accessible from the unbounded common fluid. Indeed nearby points can be joined to infinity in \(G_C\), and any portion of such a path entering a slightly enlarged, still \(C\)-free housing can be bypassed on its sphere, outside both bases. This works even when \(C\) has handles. Rellich and continuation give the same total field on those collars and hence the same induced conormal on \(C\) in both experiments. The actual single-layer representation for the disjoint union is the sum of its two full boundary integrals. Denote the common outgoing contribution from \(C\) by \(g_C\). The base contributions have equal far fields and have boundary data \(-(p+g_C)\) on their respective own walls. Thus \(p+g_C\) is a matched local incident and extends to an entire incident. The difference from \(p\) agrees with \(g_C\) in the housing and hence throughout the connected \(G_C\). It is an entire outgoing solution, so \(g_C=0\) in \(G_C\). The base response is now the original one by exterior Dirichlet uniqueness. Its total \(U_A\) cannot vanish on \(\partial C\), where its modulus exceeds \(1/2\). This proves the remote reference assertion. In particular replacing two actual free kernels by the Green kernel of a distant reflector cannot silently create a second incident match on the original unmodified exteriors.

For the finite assertion the dimension of the local incident kernel of Proposition 55 is at most \(M\). Indeed Lemma 1 embeds it through \(V_R\) into one Dirichlet eigenspace on a bounded difference component \(C_0\subset B_R\). Extend \(H^1_0(C_0)\) by zero into the cube of side \(2R\) containing that ball. The min–max principle bounds the eigenspace dimension by the Dirichlet eigenvalue count of the cube up to \(k^2\), which is \(M\) by separation of variables. If the full far fields for one reference ball \(C_i\) are equal, the preceding complete source decomposition supplies a common \(g_i\) and \(p+g_i\) in this local kernel. Here \(g_i\) is nonzero in its exterior even without a lower bound on the distance to the bases. Otherwise the undisturbed \(U_A\) would vanish on \(\partial C_i\). It solves Helmholtz across the whole reference ball, whose first Dirichlet eigenvalue \(\pi^2/a_i^2\) exceeds \(k^2\), so continuation would force \(U_A=0\).

The local germs \(p,g_1,\ldots,g_j\) are independent. A relation holds throughout the connected complement of these disjoint reference balls by continuation. Decay removes the coefficient of \(p\). For each ball, the sum over all other balls is regular throughout it. Glue this regular field, with the appropriate sign, to the chosen term outside its ball. An entire outgoing solution results, forcing that term zero and its coefficient zero. With the baseline included, \(p\) and the \(M\) functions \(g_i\) would all belong to the local kernel. Without it, the \(M+1\) functions \(p+g_i\) would already be independent there. Both contradict its dimension for a distinct pair.

# Proposition 57. Physical obstacles on a meromorphic curve of full patterns

## statement

Fix the original incident plane. Let \(X\) be a compact connected Riemann surface with an antiholomorphic involution \(\iota\). In a finite-dimensional affine space of full complex far-field patterns let \(F(w)\) have meromorphic affine coordinates on \(X\). Consider physical obstacles realizing \(F(w)\) at fixed points of \(\iota\) away from the poles. There are at most countably many such obstacles. The same countability holds for an arbitrary complex affine line of full patterns.

## proof

A constant pattern has finite fiber by C023, whose complete statement and proof are in references 25 and 26. If there were uncountably many bodies over a nonconstant curve, they would include an uncountable subfamily in one small normal-graph chart about a smooth closed surface. Indeed the compact connected orientable surfaces have countably many diffeomorphism types. For each fixed reference surface the space of its smooth embeddings has a second-countable \(C^1\) topology. A countable cover by neighborhoods on which the images are small normal graphs suffices. Material lies on the lower side of each graph in the common outward normal coordinate. Remove all members lying in basic chart neighborhoods with at most countably many members. In the remaining uncountable set \(M\), every neighborhood of every member contains uncountably many members of \(M\). C023 gives infinitely many distinct realized patterns in each such neighborhood.

Write \(m\) for the complex affine dimension of the image of the curve. Every infinite subset of distinct image points spans this same space. An affine functional vanishing on infinitely many image points pulls back to a meromorphic function with infinitely many zeros on \(X\), hence vanishes identically. In particular, any chart neighborhood meeting \(M\) provides \(m+1\) physical reference fields with affinely independent patterns \(F_0,\ldots,F_m\). Let \(s_j\) denote their outgoing fields and \(E\) their unbounded common exterior. In this basis write the meromorphic barycentric coordinates of \(F(w)\) as \(c_j(w)\), with \(\sum c_j=1\), and put \(c_j^\#(w)=\overline{c_j(\iota w)}\).

Consider the simultaneous zeros on \(X\) of the two sections
\[
 p(x)+\sum_j c_j(w)s_j(x),\qquad
 p(x)^{-1}+\sum_j c_j^\#(w)\overline{s_j(x)}.
\]
Here and below each section is made holomorphic in \(w\) by its fixed pole divisor. We first show that the locus of \(x\in E\) admitting such a zero has no real interior. Where \(p+s_0\ne0\) the first section is nonzero as a section, since evaluation at the parameter of the zeroth reference gives \(p+s_0\). Enclose its finitely many zeros in disjoint small coordinate disks with fixed holomorphic frames. The product of the second section at the zeros in these disks, counted with multiplicity, is holomorphic in the complexified \(x\) near the real point. For instance the root power sums of the first section follow from the integrals of \(w^n f_w/f\) over the disk boundaries in their local coordinates. Symmetric holomorphic products at the roots are holomorphic in their elementary symmetric functions. This local product detects a common zero. Both the real physical functions and their reflected germs have holomorphic extensions along real paths in \(E\) by interior analyticity.

If the locus contained a real open set, it would contain one with \(p+s_0\ne0\). Its local product would vanish identically. This property propagates to real neighborhoods at large distance where \(p+s_0\ne0\). To see this even across a real zero surface of \(p+s_0\), cover a connecting real path by overlapping complex balls extending the germs. Within each ball join neighboring points off the zero set by complex line segments with detours around isolated zeros. All along this path the local products detect the same incidence condition on the compact \(X\), so the holomorphic identity propagates.

Take \(x=\theta/t\) on a generic ray with \(\theta\ne d\). The compact wall representations give
\[
 s_j(\theta/t)=t e^{ik/t} A_j(t),\qquad
 \overline{s_j(\theta/t)}=t e^{-ik/t} B_j(t)
\]
for real \(t>0\), with the reflected expression understood by continuation for complex \(t\). The factors are holomorphic through \(0\), with \(4\pi A_j(0)=F_j(\theta)\) and \(4\pi B_j(0)=\overline{F_j(\theta)}\). This follows by expanding the distance to each point of the compact source after factoring out its leading radial phase. Put \(a=\sum c_j A_j,\ b=\sum c_j^\# B_j\). For each pole \(P\) of either coefficient system, the two orders \(\alpha,\beta\) in a local coordinate \(\zeta\) centered at \(P\) can be taken uniformly for small \(t\). Indeed, in each Laurent expansion take the first coefficient which gives a nonzero full angular function in the corresponding sum of far fields. All earlier combinations vanish as complete exterior fields by Rellich. Along a generic \(\theta\) all of the finitely many chosen angular coefficients are nonzero. Thus \(a=\zeta^\alpha a_0(t,\zeta)\) and \(b=\zeta^\beta b_0(t,\zeta)\) with holomorphic nonvanishing factors. A pole of barycentric coordinates gives a genuine pole of the associated sum, since its top polar coefficients sum to zero and the patterns are affinely independent.

The common-root identity on the ray propagates to its small punctured complex \(t\)-disk off the discrete zero set of \(p+s_0\). The cleared sections with a pole at \(P\) are nonzero there for small \(t\ne0\), by the preceding choice of ray. Thus actual roots satisfy
\[
 \omega=-t a,\qquad \omega^{-1}=-t b,\qquad
 \omega=\exp\big(ik(d\cdot\theta-1)/t\big).
\]
Take \(t=-i\tau\) with \(\tau\downarrow0\), so that \(|\omega|\) grows exponentially and \(p+s_0\ne0\). By compactness a subsequence of the roots tends to a point of \(X\). It must be a pole since \(t^2ab=1\). There \(\alpha+\beta<0\), and \(|\zeta|\) is bounded above and below by constant multiples of \(|t|^{2/(-\alpha-\beta)}\). In particular \(|ta|\) grows at most as a power of \(1/|t|\). This contradicts the equation for \(\omega\), proving the no-interior assertion.

Take now any \(g,h\in M\), denoting their walls by their normal heights. Near any base point with \(h>g\) choose \(m+1\) reference bodies from a neighborhood of \(g\), including \(g\), all uniformly below the patch of \(h\). This is possible by the affine spanning property. All members of \(M\) sufficiently near \(h\) also lie above these references on a smaller patch. Every point on each of these upper patches is a simultaneous zero for that member's parameter. Indeed its outward normal-coordinate ray reaches the collar above all graphs and thence infinity. The affine sum of the reference fields equals the member's true total field on this common fluid side by its full pattern and the radiation condition. The reflected equation follows at the same real parameter. No equality in a bounded overlap is used.

If the total field of \(g\) were nonzero anywhere on this patch of \(h\), take a smaller physical box where it stays nonzero and use \(g\) as the zeroth reference. There the common-zero locus is contained in the zeros of a nontrivial real-analytic function, by the local product and no-interior assertion. In the box the normal lines fill an open set, so at least one has a non-identically-zero restriction of this function to its height interval. Its \(h\)-root is isolated. Every member sufficiently close to \(h\) thus has the very same wall point on this line. There are infinitely many distinct realized patterns among these members. The first meromorphic section at that point vanishes at infinitely many parameters and hence identically. At the parameter of \(g\) this contradicts the choice of box.

We have proved that the field of \(g\) vanishes on the wall of \(h\) wherever \(h>g\). Interchanging the two shows that both fields vanish on the entire Lipschitz graph of \(\max(g,h)\). Its exterior is connected by the common collar. Exterior Dirichlet uniqueness gives \(F_g=F_h\). This holds for every pair in \(M\), contradicting the finite fiber of C023.

Finally, on a complex affine line \(F_0+\gamma V\), \(V\ne0\), the physical optical theorem
\[
 \Im F(d)=\frac{k}{16\pi^2}\|F\|_{L^2(S^2)}^2
\]
confines \(\gamma\) to a circle, a singleton, or the empty set. A circle has a rational parametrization by the real projective line. The meromorphic-curve assertion therefore applies. It allows finite fibers with more than one member.

# Proposition 58. The number of independent wall controls in a finite-dimensional response space

## statement

Let all full patterns of a \(C^1\) immersed real \(p\)-dimensional family of original walls lie in a complex affine space of dimension \(m\ge1\). Then \(p<m\).

## proof

Suppose \(p\ge m\). In a local normal-graph chart choose a nonempty open parameter subchart whose pattern image has the least affine dimension \(n\) among nonempty open subcharts. Every open subset there spans all \(n\) dimensions, with \(1\le n\le m\) by C023. The \(p\) independent variations of normal height admit \(n\) linearly independent point evaluations. The \(n\) heights can consequently vary independently in a box by the submersion theorem, also when the \(n\) base points vary in small patches. Choose a parameter with all these heights lowered. An open neighborhood there contains \(n+1\) reference bodies with affinely independent patterns \(F_0,\ldots,F_n\). At an upper parameter value choose all heights higher than all the references on the chosen patches. The \(2n\) base coordinates and \(n\) independent height variations sweep an open set of \(n\)-tuples \((x_1,\ldots,x_n)\) of physical wall points in the product of the references' unbounded common exterior \(E\).

Put \(v_a=s_a-s_0,\ V_a=F_a-F_0,\ U_0=p+s_0\). On each such tuple the actual affine coefficients of the upper member satisfy
\[
 U_0(x_j)+\sum_{a=1}^n c_a v_a(x_j)=0 \quad (1\le j\le n).
\]
The normal-collar argument of Proposition 57 justifies these values at all the different wall points of this same member. The determinant of \(M=(v_a(x_j))\) is not identically zero on connected \(E^n\), since the functions are linearly independent by their far fields, and their point evaluations span the dual of their finite-dimensional span. On a nonempty open part of the swept set insert \(c=-M^{-1}(U_0(x_j))_j\) in the optical theorem for \(F_0+\sum c_a V_a\). Clearing \(|\det M|^2\) gives a real-analytic identity on all of \(E^n\). Choose \(x_j=r\theta_j\) with \((V_a(\theta_j))\) invertible. For large \(r\), \(M\) is invertible and has norm \(O(1/r)\), whereas \(|U_0(r\theta_j)|\to1\). Thus \(\|c\|\) grows at least linearly in \(r\). The optical identity bounds \(\|c\|\) uniformly, since the Gram matrix of \(V_1,\ldots,V_n\) is positive definite and forward evaluation is affine linear. This contradiction proves the claim.

# Proposition 59. Coincident Green radiation in the entire common fluid

## statement

Suppose two distinct original bodies give the same prescribed data. Let \(E\) be their unbounded common exterior and \(Q\) a nonempty component of \(G_A\setminus\bar E\), interchanging the bodies if needed. Write \(N\) for its real Dirichlet multiplicity at \(k^2\). Call a point in the common fluid exceptional if a point source there has identical full outgoing Green far fields on the two bodies. If \(Z\) is the set of all these points, including those in hidden chambers, then
\[
              2+\# Z+\#(Z\setminus\bar Q)\le N.
\]

More generally, use finite real point multipoles, allowing arrays with arbitrary real coefficients at arbitrary common-fluid points. Identify configurations differing by \(Lh\), where \(L=\Delta+k^2\) and \(h\) is a distribution supported at the source points. Let \(J\) be the real space of configurations with equal complete radiation on the two bodies, and \(J_0\subset J\) those supported off \(\bar Q\) modulo this equivalence. Then
\[
              2+\dim_{\mathbb R}J+\dim_{\mathbb R}J_0\le N.
\]
In particular a single finite set contains the active source points of every configuration in \(J\).

## proof

Write \(u_j[f]\) for the true radiating Dirichlet solution of \(Lu=-f\) in the own exterior. For point multipoles it is given by the corresponding derivatives in the pole of the outgoing Green function. The equivalence in the statement removes exactly the free multipoles vanishing outside their poles, by exterior uniqueness and point support of the resulting field. A representative change by \(Lh\) therefore has no effect off those poles.

For \(f\in J\), \(v_j=\Im u_j[f]\) solves the homogeneous Helmholtz equation everywhere in \(G_j\), including all the source points, since \(f\) is real. The two \(v_j\) agree on \(E\) by their common full radiation and uniqueness. For \(g\in J_0\) we can also use \(\Re u_j[g]\) near \(Q\). Its two values agree from \(E\), where the difference solves the homogeneous equation even at a common pole. Each of these fields on the \(A\) side restricts to a real Dirichlet eigenfunction on \(Q\). The trace vanishes at its own wall and at the exposed boundary of \(E\) by continuity from \(E\) and the other body's zero trace. The truncations \((1-\epsilon/|v|)_+v\) give membership in \(H^1_0(Q)\) as in Lemma 1. This applies also to \(\Re U_A,\Im U_A\).

Consider a real linear relation on \(Q\) involving these last two functions and \(\Im u_A[f]+\Re u_A[g]\). Continue through the connected own exterior punctured at the finitely many poles. Decay of the Green terms and the two leading plane quadratures at infinity force the coefficients of \(\Re U_A,\Im U_A\) to vanish. The remaining real part of the outgoing field \(u_A[g-if]\) is zero. An outgoing field with zero real part outside a sphere has zero far field, by taking radii along two distinct radial phases in the Sommerfeld expansion. It vanishes throughout the punctured own exterior. Therefore \(g-if\) equals \(L\) of a distribution supported at those poles. Taking its real and imaginary parts makes \(f,g\) both zero in the quotient. This proves the dimension bound and hence the point count, since distinct real unit monopoles are independent modulo the point-supported \(L\)-images. A basis of the finite-dimensional \(J\) involves only finitely many source points, proving the support assertion.

As a consequence, a fixed real finite source array with nonzero free radiation can match after at most \(N-2\) different translations for which all its source points lie in the common fluid. Distinct translates are independent in the quotient. In fact the free far field of a relation is the nonzero analytic pattern of the array times an exponential sum \(\sum c_j e^{-ik\theta\cdot a_j}\). Such a sum can vanish identically only when all coefficients vanish, by Rellich applied to the outgoing monopoles at the distinct \(a_j\).

# Proposition 60. Uniform separation of distant point sources near every matched direction

## statement

For a fixed distinct pair let \(D_0\) be the set of matched real plane directions at the fixed \(k\), and let \(N\) be as in Proposition 59. If \(D_0\ne\varnothing\), there are \(c>0,R_0<\infty\), depending on the fixed pair, such that for every \(R\ge R_0,\ \xi\in S^2\),
\[
 \|G_A^\infty(\,\cdot\,,-R\xi)-G_B^\infty(\,\cdot\,,-R\xi)\|_{L^2(S^2)}
 \ \ge\ \frac{c}{R}\min\{1,(\operatorname{dist}(\xi,D_0)+R^{-1})^{\lfloor N/2\rfloor}\}.
\]
If \(D_0=\varnothing\), the bound is \(c/R\). Directions may depend arbitrarily on \(R\).

## proof

Restriction to \(Q\) makes the totals for any distinct matched plane directions linearly independent, since a finite sum of distinct incident planes cannot decay at infinity unless all its coefficients vanish. For example the average of its squared modulus over growing balls tends to the sum of squared coefficients. Thus \(D_0\) is finite. At \(\xi_0\in D_0\), let \(r\) be the complex dimension of the space of matched entire Helmholtz incidences of the form \(p_{\xi_0}(y)P(y)\) for polynomials \(P\). Any independent list of their totals and the complex conjugates of that list restrict independently to \(Q\). A relation would continue to infinity, where \(p_{\xi_0}P_1+p_{-\xi_0}P_2=O(|y|^{-1})\). On each line parallel to \(\xi_0\) the two exponentials have polynomial coefficients. Comparing the highest power along sequences with different phases forces both leading coefficients to vanish, and descent gives both polynomials zero there. Vary the line to get the claim. Hence \(1\le r\le\lfloor N/2\rfloor\).

Put \(t=1/R\). Omitting the common factor \(t e^{ik/t}/(4\pi)\), the incoming Green function on a fixed housing has the expression
\[
 H(\xi,t;y)=\frac{\exp\!\left(ik[\sqrt{1+2t\xi\cdot y+t^2|y|^2}-1]/t\right)}
                  {\sqrt{1+2t\xi\cdot y+t^2|y|^2}} .
\]
It is real analytic through \(t=0\) with value \(p_\xi\), uniformly in every fixed finite derivative norm on the housing. Its response contrast \(C(\xi,t)\) is analytic by bounded linear dependence on the two Dirichlet traces. The incident free pole is identical in both full Green measurements.

Use local angular coordinates \(\xi=\sqrt{1-|v|^2}\xi_0+v\), \(v\perp\xi_0\). For every nonzero real parameter direction \((\beta,\gamma)\) in \((v,t)\), the \(j\)-th directional derivative of \(H\) at the origin is independent modulo all parameter derivatives of total order less than \(j\). Each is \(p_{\xi_0}\) times a polynomial in \(y\). If \(\gamma\ne0\), the unique top degree \(2j\) term is \(p_{\xi_0}(ik\gamma|y_\perp|^2/2)^j\), since an order \(a\) derivative in \(t\) and order \(b\) in \(v\) has degree at most \(2a+b\). If \(\gamma=0\), the angular Fourier weights in the transverse variable \(y_\perp\) of an order \(b\) derivative in \(v\) have absolute value at most \(b\), also after any \(t\)-derivatives. The only noninvariant factors come from \(v\cdot y_\perp\). For \(\beta\ne0\) the \(j\)-th derivative of \(p_\xi\) in this direction has nonzero weight \(j\) from \(p_{\xi_0}(ik\beta\cdot y_\perp)^j\).

If \(\|C(v,t)\|\) had no positive lower bound relative to \(|(v,t)|^r\) near the origin, take a sequence \((v_n,t_n)=a_n e_n\) with \(a_n\downarrow0\), \(e_n\to e\) unit and \(\|C(v_n,t_n)\|=o(a_n^r)\). For \(0\le j\le r\) project onto the quotient of the far-field space by the finite-dimensional span of all derivatives of \(C\) of order less than \(j\). Divide Taylor's formula by \(a_n^j\) and pass to the limit. The \(j\)-th directional derivative along \(e\) lies in the lower span. Subtracting the corresponding lower derivatives of \(H\) gives \(r+1\) matched polynomial-plane inputs, independent by the preceding degree and angular weight arguments. This contradicts the definition of \(r\). Away from neighborhoods of \(D_0\) the norm of the contrast at \(t=0\) has a positive minimum by compactness. Restoring the factor \(t/(4\pi)\) proves the bound.

# Proposition 61. Common radiation from real sources on the two physical exteriors

## statement

Let \(\mathcal P\) be the FF4 patterns of free outgoing germs outside a finite ball. Write \(Ch(\theta)=\overline{h(-\theta)}\), \(S_D=I+icT_D\), \(c=k/(8\pi^2)\), and \(J_D=S_D C\). The patterns of outgoing Dirichlet fields produced in \(G_D\) by real compact smooth volume sources are exactly
\[
                \mathcal R_D=\mathcal P\cap\operatorname{Fix}(J_D).
\]
Every \(h\in\mathcal R_A\cap\mathcal R_B\) can be produced on both bodies by the same real source in a free enclosing annulus. For a distinct pair matching the original plane the real dimension of this intersection is at most \(N-2\).

For one body let \(F_+=F_D(\cdot;d)\), \(F_-=F_D(\cdot;-d)\). For each phase the distance to physically attainable real-source radiation is
\[
        \operatorname{dist}(e^{i\alpha}F_+,\mathcal R_D)
         =\tfrac12\|e^{i\alpha}F_+-e^{-i\alpha}F_-\|_{L^2(S^2)}.
\]
Its minimum over phase is positive. For a pair with common original pattern \(F_+\), a decomposition \(F_+=h_1+i h_2\) with both \(h_1,h_2\in\mathcal R_A\cap\mathcal R_B\) exists exactly when the opposite pure columns also agree.

## proof

For an outgoing field \(w\) produced by a real source and zero on the whole wall, \(v=\Im w\) is a real homogeneous Dirichlet solution throughout the own exterior. If \(h\) is the FF4 pattern of \(w\), the incoming and outgoing spherical coefficients of \(v\) are those of the scattering solution with Herglotz density \(g=cCh/2\) and outgoing angular density \(ch/2\). Indeed the incident Herglotz wave has coefficients \(-2\pi g(-\theta)/(ik)\) and \(2\pi g(\theta)/(ik)\) at the two radial phases. The difference with \(v\) has no incoming part, and exterior uniqueness identifies the total field. Thus \(S_D Ch=h\).

Conversely take \(h\in\mathcal P\) with \(S_D Ch=h\), and an outgoing germ \(w^+\) with FF4 pattern \(h\). The true total for \(g=cCh/2\) has the same incoming and outgoing coefficients as \(\Im w^+\), so it equals \(\Im w^+\) outside a housing by the spherical expansion and is real throughout \(G_D\). Call it \(v_D\). Choose a real cutoff \(\chi\) zero on the inner housing and one beyond an enclosing annulus where \(w^+\) is defined. The field \(\chi\Re w^++iv_D\) has exactly the required radiation, zero wall trace and real compact source \(-(\Delta+k^2)(\chi\Re w^+)\). This source works for every compared body satisfying the same condition on \(h\). Real independent common patterns give independent matched \(v_D\) on \(Q\), also independent of \(\Re U_D,\Im U_D\) by their behavior at infinity. This proves the dimension bound.

Unitarity and reciprocity give \(CS_DC=S_D^*\), so \(J_D\) is an antilinear isometric involution. Applying \(S_D C S_D=C\) to the atomic input gives \(J_D F_+=F_-\). The real orthogonal projection onto the fixed vectors of the involution sends \(f\) to \((f+J_D f)/2\). For \(f=e^{i\alpha}F_+\) this projection is a combination of two genuine outgoing patterns and belongs to \(\mathcal P\), so the distance is attained by the preceding construction. The two columns \(F_+,F_-\) are independent. Otherwise a nonzero sum of the two opposite plane waves would vanish on the complete wall by Rellich. The zero set of such a sum is empty or a union of parallel planes, which cannot contain a compact embedded closed surface. Compactness of the phase circle gives the positive minimum.

Finally the unique real coordinates of \(F_+\) for the involution on each body are \((F_++F_-)/2\) and \((F_+-F_-)/(2i)\). They are both in \(\mathcal P\). They coincide for the two walls exactly when the opposite columns coincide. These controllers impose the zero trace in each own exterior. Separating a buried free-space layer into real and imaginary densities uses the free-space involution \(C\) and gives no such exterior conclusion.

# Proposition 62. Prescribing finitely many physical conormal derivatives along a full latitude

## statement

Fix the original \(k,d\), a nonnegative integer \(m\) and \(0<s_0<1\). There is a spherical band, with normal latitude \(s=d\cdot\nu\), on a family of smooth connected bodies of revolution, each diffeomorphic to a ball, such that the realized vectors
\[
       (\partial_s^j\partial_\nu U(s_0))_{0\le j\le m}
\]
contain a neighborhood of the origin in \(\mathbb C^{m+1}\). Each jet is attained on the entire latitude by the actual scattering of the prescribed unit plane on a body of strictly positive thickness.

## proof

Use a unit sphere and direction \(e_3\) at an auxiliary frequency \(K\). Denote its two physical conormals for opposite incidences by \(q_+,q_-\). The strict shadow and illumination asymptotics on a closed band about \(s_0\) give
\[
       q_+=O_{C^j}(K^{-n}),\qquad K^{-1}e^{iKs}q_-\longrightarrow-2is
              \quad\text{in }C^j
\]
for each fixed \(n,j\). Here the normal points into the fluid. The asymptotics used here concern only the constructed unit sphere. The underlying statement in Anand, Boubendir, Ecevit and Reitich, *Analysis of multiple scattering iterations for high-frequency scattering problems. II. The three-dimensional scalar case*, paper_id MPI MiS Preprint 147/2006, theorem_id Theorem 2.1 and (2.7), (2.9)–(2.13), is the following. For smooth positive-curvature convex geometry, the total normal current for \(e^{iK\alpha\cdot x}\), after removal of its incident phase, has for every \(P,Q\) the expansion
\[
 \sum_{p=0}^P\sum_{q=0}^Q K^{2/3-2p/3-q}b_{pq}(\alpha,x)
       \Psi^{(p)}(K^{1/3}Z(\alpha,x))+R_{P,Q}.
\]
The coefficients and \(Z\) are smooth, with \(Z>0\) on the illuminated side, \(Z<0\) on the shadow side, and a simple zero at grazing. The Airy function factor \(\Psi\) has a classical expansion in powers \(1-3j\) as its real argument tends to positive infinity and a rapidly decreasing tail at negative infinity. The remainder's derivative of order \(\gamma\) is bounded by \(C(1+K)^{-\min(2P/3,Q+1/3)+|\gamma|/3}\). The illuminated leading conormal for the outgoing solution with boundary value \(+e^{-iKx\cdot\omega}\) is \(iK|\nu\cdot\omega|e^{-iKx\cdot\omega}\). This is the illuminated term in Michael Taylor, *Diffraction Effects in the Scattering of Waves*, paper_id Taylor-Diffraction-Effects, theorem_id Theorem 5.3 and corrected Kirchhoff formula (5.6), §§4–5. Subtract this Dirichlet solution from the incident field for the physical total. Expanding on the two fixed-sign bands gives the stated asymptotics. The differentiated asymptotics also follow by local interpolation of the arbitrary-order scalar remainders using the symbol bounds on higher spatial derivatives. The two source texts and their proofs of the asymptotic assertions used here are retained in the workspace. [Anand et al.](https://web.njit.edu/~boubendi/highfreq1.pdf) [Taylor](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf)

Let \(E_K f\) be the jet at \(s_0\) of \(e^{iKs}f\) through order \(m\), and let \(G^+\) be the true outgoing Dirichlet Green kernel of the sphere. For \(z=\ell e_3\) put \(b_\ell=4\pi\ell e^{-iK\ell}\partial_{\nu_y}G^+(y,z)\). At \(\ell\asymp L=K^M\), its expansion is
\[
 b_\ell=\sum_{j=0}^m\ell^{-j} b_j+O_{E_K}(K^C L^{-m-1}),\qquad
 b_j=\frac{\prod_{a=0}^{j-1}(\mathcal L_s+a(a+1))}{(2iK)^j j!}q_- ,
 \quad \mathcal L_s f=((1-s^2)f')' .
\]
To obtain the error, expand the normalized free point kernel on a fixed neighborhood of the sphere in \(1/\ell\) on the complex disk of radius \(c/K\), and apply the sphere's incidence-to-conormal map \(h\mapsto\partial_\nu h-\Lambda_{\rm out}h\). On harmonic degree \(l\), \(|K h_l'(K)/h_l(K)|\le K+l+1\) for the outgoing spherical Hankel function. Indeed \(h_l'=h_{l-1}-(l+1)h_l/K\) for \(l\ge1\), and the positive coefficient expansion of \(|K h_l|^2\) gives \(|h_{l-1}|\le |h_l|\). Its coefficients in \(K^{-2a}\) start at one and have ratio \((2a+1)(l(l+1)-a(a+1))/(2a+2)\) up to termination. The \(l=0\) bound follows directly. Thus the finitely many required norms cost only a polynomial in \(K\). In the source variable, the radial Helmholtz equation for the normalized expansion gives the displayed coefficient recurrence. Rotational covariance on the sphere identifies its angular Laplacian with \(\mathcal L_s\). The illuminated asymptotics show that \(K^{-j-1}E_K b_j\) converges to the jet of
\[
             (i/2)^j(1-s^2)^j(-2is)/j! .
\]
These columns are independent because the common factor and the derivative of \(1-s^2\) are nonzero at \(s_0\).

Choose \(m+1\) distinct constants \(C_j>0\) and \(\ell_j=C_jL+O(1/K)\) with \(e^{2iK\ell_j}=1\). Set \(B=(E_K b_{\ell_j})_j\). Its main part is \(D V\), where \(D\) has columns \(E_Kb_a\) from the coefficient expansion and \(V_{aj}=\ell_j^{-a}\). Their least singular values are at least \(cK\) and \(cL^{-m}\), respectively. Choose \(M\) larger than the polynomial losses in the remainder. Then \(B\) is invertible with polynomially bounded inverse, and for \(v=0,1,2\),
\[
          B^{-1}E_K b_{\ell_{j,v}}=e_j+o(1),\qquad
          \ell_{j,v}=\ell_j+v\pi/(3K).
\]
For \(DV\) the coefficients are the Lagrange interpolation coefficients at \(L/\ell_{j,v}\) for the separated nodes \(L/\ell_j\). They tend to \(e_j\). The two remainders after inversion are \(O(K^C/L)\) upon enlarging \(M\).

Add genuine sound-soft balls centered at \(z_{j,v}=\ell_{j,v}e_3\), with radii in \([\delta/2,3\delta/2]\), \(\delta=K^{-A}\). On the retained spherical band the new physical conormal satisfies
\[
 E_K q_{\rm new}=E_K q_+-4\pi\sum_{j,v}\rho_{j,v}
          U_{\rm sphere}(z_{j,v};e_3) E_K\partial_\nu G^+(\cdot,z_{j,v})
          +O(K^{C'}\delta^2).
\]
For this bound rescale the background Dirichlet Green single layers from the small spheres to unit spheres, taking \(\rho\) times the original density as unknown. The self block has as its main term the Newton single layer, with eigenvalues \(1/(2l+1)\) and bounded inverse \(H^{1/2}\to H^{-1/2}\). The rescaled Helmholtz correction has norm \(O(K\delta)\) from \(H^{-1/2}\) to \(H^{1/2}\). Its constant term has that size, and the remaining radial kernel starts with \(O((K\delta)^2|x-y|)\). A tangential derivative in each argument is bounded by \(C(K\delta)^2/|x-y|\), which is integrable on the unit sphere. Duality and interpolation give the stated bound. The regular background correction and the off-diagonal blocks have norm \(O(K^C\delta)\) from separation at least \(\pi/(3K)\), the preceding sphere estimate and the compact wall representation. The scaled density on each sphere is therefore its constant equilibrium density times \(-U_{\rm sphere}(z_{j,v};e_3)\) with error \(O(K^C\delta)\). Evaluating the full coupled layers and their observation derivatives gives the formula, since the unit sphere has capacity \(4\pi\) in the present convention.

The genuine background value is \(e^{iK\ell_{j,v}}+O(K^C/L)\), by the compact sphere representation. After increasing \(M\) if needed and applying \({\rm diag}(\ell_j)B^{-1}\), the linear coefficient of each radius tends to \(-e_j e^{2\pi iv/3}\). The transformed background is rapidly decreasing. Take \(A\) beyond the fixed polynomial losses. Set \(\rho_{j,2}=\delta\) and \(\rho_{j,v}=\delta(1+t_{j,v})\) for \(v=0,1\), \(|t_{j,v}|\le1/2\). On this whole real cube the transformed jet divided by \(\delta\) tends uniformly to the invertible real-linear map
\[
                         t\longmapsto -(t_{j,0}+e^{2\pi i/3}t_{j,1})_j .
\]
Fix a sufficiently large finite \(K\). The degree at each target in a small ball about zero is nonzero.

Join the balls, including the base, by smooth solid tubes of radius \(O(\eta)>0\) around the positive axis. Smooth the sphere-cylinder maximum near each joining circle, retaining the exact spherical band. This gives a continuous family of smooth balls with connected exteriors as the radii vary. For fixed \(K,\delta\), the jets converge as \(\eta\to0\) uniformly in the compact parameter cube to the disconnected calculation. To see uniformity, take a sequence of converging radii and vanishing tube widths. On a large bounded truncation extend the Dirichlet fields by zero inside the material. A weak \(H^1\) limit vanishes in the limiting balls. All test functions for those balls can be approximated in \(H^1\) by functions avoiding them and the joining segments, since a line segment in three dimensions has zero capacity by a logarithmic cylindrical cutoff and endpoint cutoffs. The exact outgoing Dirichlet-to-Neumann map on the truncating sphere gives a uniform bound. Otherwise normalize a diverging sequence to unit norm. Testing with the approximations gives a homogeneous outgoing limit, hence zero. The real energy identity, compact volume and outer \(L^2\) trace convergence, and the upper bound for the real part of the sphere Dirichlet-to-Neumann map on \(L^2\) then force convergence to zero in \(H^1\), a contradiction. This argument identifies the inhomogeneous limit as well. On the unchanged spherical band the local Dirichlet estimates give convergence of the conormal and all its fixed derivatives. The degree persists for a strictly positive finite \(\eta\). All target jets in a neighborhood of zero are attained by connected bodies at this thickness.

Finally take \(Oe_3=d\) with \(O\) orthogonal and let \(x=(K/k)Oy\). The transported field has exactly the incident \(e^{ikd\cdot x}\), conormal scaled by \(k/K\), and FF4 scaled by \(K/k\) with rotated observation. The demodulation of the jet at fixed \(K\) is invertible.

# Proposition 63. Finite crossing data with just one physical zero sheet

## statement

For every finite \(L\), there is a body as in Proposition 62 for which both real quadratures of the actual total field agree through degree \(L\) along a whole latitude with two independent local real Helmholtz fields vanishing on the sphere and the transverse latitude cone. In a collar of this latitude the joint real zero set of the two physical quadratures consists solely of the original spherical wall.

## proof

Work in the normalized coordinates of Proposition 62. At two distinct real separation constants \(\lambda,\mu\) use the local analytic functions \(u_\lambda(r,s)=R_\lambda(r)Y_\lambda(s)\) given by
\[
 (r^2R_\lambda')'+(K^2r^2-\lambda)R_\lambda=0,\quad R_\lambda(1)=0,\ R_\lambda'(1)=1,\qquad
 ((1-s^2)Y_\lambda')'+\lambda Y_\lambda=0,\quad Y_\lambda(s_0)=0,\ Y_\lambda'(s_0)=1 .
\]
Both separated solutions vanish on \(r=1\) and \(s=s_0\), with independent angular factors. Choose an odd \(n>\max(L,2)\). Use Proposition 62 through order \(n\) with target the jet of
\[
             \epsilon(Y_\lambda+iY_\mu)+ia(s-s_0)^{n-1},
                \qquad \epsilon>0,\quad a\ne0
\]
for sufficiently small real \(\epsilon,a\). On the analytic spherical band the zero Dirichlet solution has an analytic continuation across its boundary by analytic boundary regularity and the local Cauchy problem. Let \(t=r-1\) and let \(x\) be signed unit angular arclength from the latitude in a meridian. They are orthonormal to first order there. The Helmholtz equation recursively determines higher normal derivatives from the zero trace and conormal. Hence \(\Re U-\epsilon u_\lambda\) vanishes through degree \(n\), and the first nonzero homogeneous term of \(\Im U-\epsilon u_\mu\) is \(c\Im(x+it)^n\), \(c\ne0\). Indeed the changed normal derivative starts at order \(n-1\), and the leading transverse polynomial is harmonic and vanishes on \(t=0\). The axial first-order cylindrical term is regular here.

The analytic quotient \(\Re U/t\) has nonzero derivative in \(x\), so its zero is a single graph \(x=h(t)\). The corresponding graph of \(u_\lambda/t\) is \(x=0\). Since the quotients agree through degree \(n-1\), \(h(t)=O(t^n)\). On this graph \(u_\mu=O(t^{n+1})\), whereas the physical imaginary correction is \(c\sin(n\pi/2)t^n+O(t^{n+1})\). It has no zero for small nonzero real \(t\). Rotation supplies the assertion along the whole latitude, and the final similarity of Proposition 62 restores the prescribed \(k,d\).

# Proposition 64. Disjoint far fields from sources behind the common exterior

## statement

Let \(E\) be the unbounded common fluid of two admissible bodies. Give each body any independent complex compact source supported inside its own fluid outside \(\overline E\), with zero Dirichlet data and outgoing radiation. Their spaces of possible full far fields have intersection \(\{0\}\). For one common compact source supported entirely in hidden common fluid, equal far fields occur exactly when its free-space far field vanishes. Consequently, in Proposition 59 all blind individual poles lie in \(E\), and their total number is at most \(\lfloor (N-2)/2\rfloor\) for any true comparison multiplicity \(N\).

## proof

Rellich and continuation give a common source-free outgoing field in \(E\) whenever the two far fields agree. At every point of \(\partial E\) one physical wall gives zero trace. The local true fields have bounded first derivatives up to their own walls since the compact sources stay away from \(\overline E\). The variational zero trace on the possibly rough boundary follows by truncating the two real parts outside \([-\epsilon,\epsilon]\) on compact portions, as in Proposition 59. Integration by parts in \(E\) cut off at a large sphere gives zero imaginary outgoing flux. Sommerfeld radiation forces zero far field and hence zero field throughout \(E\).

For the second statement let \(K\) be the compact support in hidden common fluid. Existence of hidden fluid excludes nesting since the outer body's exterior is connected. Each material thus has an interior point in the other's fluid. An escaping path from that point within the other's connected fluid has a last encounter with the first material closure. A smooth exterior wall collar at that last point joins \(E\). The complete wall is connected and misses \(K\), so a sufficiently thin connected exterior collar of it also misses \(K\). On a match, continuation of the zero field from \(E\) gives zero throughout that collar. Extending by zero across the body produces a global outgoing solution of the free equation with exactly the common source. It has zero far field. Conversely the connected closure of each material lies in the unbounded component of \(\mathbb R^3\setminus K\), by the same exposed path and the disjointness from \(K\). A free-silent source has zero free field near both complete walls. Its free field therefore solves both physical problems. A finite array of point multipoles can be free-silent only modulo Helmholtz multiples of distributions supported at its points, by continuation on punctured space. In particular no hidden point monopole is blind, and the double count for all remaining points follows from Proposition 59.

# Proposition 65. The frequency difference in the analytic ideal of the measured differences

## statement

Fix two distinct original bodies with a full match at \(k,d\), and any nonempty open observation aperture \(O\). Near this match vary both the frequency \(k+s\) and the pure incident direction \(a(w)\), with two analytic coordinates \(w\) centered at \(d\). Let \(D(s,w,\theta)\) be the full FF4 difference and \(I_k\) its fixed-frequency angular coincidence ideal in \(w\). In the joint local ring of holomorphic germs the ideal generated by the actual observations in \(O\) is
\[
                         (s,\ I_k).
\]
If the local angular algebra has length \(\ell\), there are finitely many observation angles \(\theta_j\in O\) and a constant \(c>0\) such that
\[
      \max_j |D(s,w,\theta_j)|\ge c\bigl(|s|+|w|^\ell\bigr)
\]
for all sufficiently small \(s,w\).

More generally, for any finite-dimensional holomorphic parameter \(y\), let \(\kappa(y)\) be the frequency with \(\kappa(0)=k\), and let \(H_y\) be any holomorphically varying entire incident at that frequency, with nonzero \(H_0\) giving a match. There are finitely many fixed angles in \(O\) and holomorphic scalar germs \(b_j\) such that
\[
                 \kappa(y)-k=\sum_j b_j(y)D(y,\theta_j).
\]
This last formula also holds for analytic motions of both true walls supported away from a neighborhood of the closure of one fixed bounded comparison component \(Q\). Source variations outside \(\overline Q\) can be included when the exterior forcing is the same in both experiments throughout the common fluid at the base in Eulerian jets and the base total is nonzero in \(Q\).

## proof

Use a true component \(Q\) of either own fluid minus the closure of the unbounded common fluid \(E\). The analytic dependence near a positive real frequency follows by inversion of the outgoing boundary problem on a fixed housing with the sphere radiation map, which is holomorphic near that frequency and invertible for the real exterior Dirichlet problem. For analytic motions take Eulerian derivatives on each compact subset of the base fluids. Local changes of variables near the moving walls yield the parameter regularity of the boundary value problem. The normalizations do not change the outgoing condition for the difference.

Let \(\mathfrak m\) be the maximal ideal of holomorphic germs in \(y\) and \(I=(D(y,\theta):\theta\in O)\). Take a linear functional \(\Lambda\) on the jets through degree \(r\) annihilating \(I+\mathfrak m^{r+1}\). Multiplication by any scalar germ preserves this annihilator. For every such multiplier \(a\), \(\Lambda(aD)\) vanishes on \(O\) and hence on the whole observation sphere by real analyticity. On a sphere of any sufficiently large radius \(R\), each spherical harmonic coefficient of the outgoing physical difference is its FF4 coefficient times an analytic scalar proportional to \(\kappa h_l^{(1)}(\kappa R)\). This proves equality of the two differentiated totals outside the housing for every such functional. Set \(\rho=\kappa^2-k^2\). Throughout the base common exterior the jet difference satisfies the hierarchy given by
\[
      (\Delta+k^2)\Lambda U_j=-(\rho\Lambda)U_j
\]
for source-free incidence, with common forcing canceled in the difference otherwise. Since \(\rho^{r+1}\Lambda=0\), descending homogeneous unique continuation proves equality on all of \(E\).

On \(Q\) the same hierarchy is homogeneous in the sense displayed. Every member has variational zero Dirichlet trace on \(\partial Q\), using the own wall and equality from \(E\) at the other exposed wall. The signed truncations of the real and imaginary parts justify this on rough \(Q\). When other wall parts move, the faces that supply this trace stay fixed by hypothesis. The cyclic span of \(u_t=(\rho^t\Lambda)U_j|_Q\) is therefore a finite-dimensional invariant subspace of the Dirichlet Laplacian on \(Q\), and its real shift by \(k^2\) acts nilpotently there. A selfadjoint operator has no nonzero vector in both its range and its kernel. Applied at the last nonzero member of a putative chain, this gives \(u_1=0\). Choose \(x_0\in Q\) with \(U_j(0,x_0)\ne0\), which exists for the original wave by continuation in its own fluid. Apply the conclusion to \(\Lambda/U_j(y,x_0)\), then evaluate at \(x_0\). This proves \(\Lambda(\rho)=0\). Duality in each finite jet space gives \(\rho\in I+\mathfrak m^{r+1}\) for every \(r\).

The holomorphic germ ring at a point of \(\mathbb C^n\) is Noetherian, meaning that every ideal is finitely generated. This is Jiří Lebl, *Tasty Bits of Several Complex Variables*, paper_id Lebl-SCV, theorem_id 6.4.1. Its proof uses Weierstrass division in one coordinate and induction over the remaining coordinates. For a Noetherian local ring \(R\), proper ideal \(\mathfrak a\) and finite \(R\)-module \(M\), \(\bigcap_n\mathfrak a^n M=0\), by the Artin–Rees and Nakayama lemmas. This is the Stacks Project, paper_id Stacks-Project, theorem_id 10.51.4, tag 00IP. Here \(M=R/I\) is cyclic and \(\mathfrak a=\mathfrak m\). Thus \(\rho\in I\), and \(\kappa+k\) is a unit. Membership gives the finite analytic combination asserted. [Lebl, Theorem 6.4.1](https://jirilebl.github.io/scv/scv.pdf) [Stacks Project, Lemma 10.51.4](https://stacks.math.columbia.edu/tag/00IP)

For the pure-plane variables, \(D(s,w,\theta)-D(0,w,\theta)\) is divisible by \(s\), now known to belong to the ideal. This gives the claimed equality of ideals. At fixed frequency the dual finite jets of the angular coincidence algebra inject into the Dirichlet eigenspace on \(Q\) by restricting their true matched totals. Distinct angular jet functionals give independent entire waves by injectivity of the Fourier transform on sphere-supported distributions. A zero restriction would give an entire outgoing incident by continuation and hence a zero incident. The truncated quotient dimensions are consequently bounded and stabilize. Nakayama applied to the stabilized maximal-ideal power gives finite local length \(\ell\), with \(\mathfrak m_w^\ell=0\) in that algebra. Each \(w_i^\ell\) and \(s\) thus has an expression through finitely many actual observations with bounded analytic coefficients near the base. Their union gives the lower estimate.

# Proposition 66. Independent distant additions cannot compensate an isolated fixed pair

## statement

For any two fixed distinct original core bodies \(A_0,B_0\) there is a finite radius \(R\) such that the following two augmented tests have different full FF4s. Add arbitrary, independently chosen passive material systems \(C_A,C_B\) outside \(\overline B_R\) to the respective cores, at least one nonempty. Assume a common free collar separating the cores from the additions is accessible from infinity in the joint fluid. The additions may differ in number, position, geometry and angular response. The augmented test bodies may be disconnected. The bound \(R\) can be chosen uniformly in the direction of the coefficient-one plane for fixed cores and \(k\).

## proof

Enlarge the radius in Proposition 56 so that it leaves a free annulus between the central housing and the possible remote supports and so that both isolated scattered waves have modulus less than \(1/2\) outside \(\overline B_R\). Uniformity in \(d\) follows from compactness of the incident sphere and the compact-wall representation with continuously varying physical densities.

Split the true outgoing scattered wave of each augmented problem into its conormal layer on the core, \(v_j\), and the layers on its remote walls, \(w_j\). The former is an outgoing field off the core. The latter is regular in \(B_R\) and outgoing outside all the bodies. Were the far fields equal, Rellich and the accessible collar would give \(v_A+w_A=v_B+w_B\) on a separating annulus. Gluing \(v_A-v_B\) outside a sphere in that annulus to \(-(w_A-w_B)\) inside produces an entire outgoing solution, hence zero. Consequently \(w_A=w_B\) throughout the central ball, and the core responses to the common local incident \(h=p+w_A\) agree there on the free collar. These responses are the genuine outgoing \(v_j\), by the complete core Dirichlet condition.

Proposition 56 extends \(h\) to an entire Helmholtz wave \(H\). Each \(H-p=w_j\) continues from the central ball through the unbounded exterior of the corresponding remote system by the accessibility hypothesis. It is outgoing near infinity, so the entire \(H-p\) is zero. Both core responses are now precisely their isolated responses to \(p\), and \(w_j\) is zero in the unbounded exterior of each remote system. At a smooth exposed face of any nonempty remote system its physical zero condition requires \(p+v_j=0\), impossible from the strict modulus bound. This retains all mutual interactions and does not use a common controller or a small-scatterer approximation.

# Proposition 67. A different bounded nodal domain for each competing connected wall

## statement

Fix an original obstacle \(A\) and its full far field for the prescribed plane. Within any family of obstacles with this datum, each \(B\not\subset A\) can be assigned a different bounded connected component \(V_B\) of \(\{U_A\ne 0\}\) in \(G_A\). This component lies in \(G_A\setminus\overline{E_{A,B}}\) and has a regular boundary patch on the actual wall of \(B\) facing \(E_{A,B}\).

Suppose a compact convex housing \(H\) contains the closures of the family and \(A\) is inclusion-minimal in the family. Write \(r\) for the number of distinct bounded nonzero domains of \(U_A\) contained in \(G_A\setminus\overline{E_{A,B}}\) for at least one family member \(B\). If \(N_\Omega(t)\) counts the Dirichlet eigenvalues of \(\Omega\) at most \(t\) with multiplicity, then
\[
 |\mathscr D|\le 1+r,\qquad 3r\le N_{H^\circ\setminus\overline A}(k^2),\qquad
 \gamma_3 r\le k^3|H\setminus\overline A|.
\]
Here \(\gamma_3\) is the universal Dirichlet third-eigenvalue volume constant in references 120 and 125. Proposition 6 provides a common housing and a minimal member for the full fiber.

## proof

Give a vertex to each connected nonzero domain of \(U_A\). Join two distinct vertices across a regular open common zero face in \(G_A\) with those domains on its two sides. This graph is connected. For the real-valued \(f=\Re U_A\) we use the corrected nodal adjacency theorem of Alessandrini and Rondi, *Corrigendum to “Determining a sound-soft polyhedral scatterer by a single far-field measurement”*, paper_id and arXiv id math/0601406, theorem_id Proposition 3.2. For a nonzero real solution of \(\Delta f+k^2 f=0\) on any connected open \(G\subset\mathbb R^n\), \(n\ge2\), its domains of nonzero sign can be ordered so that each after the first shares an open connected analytic hypersurface of noncritical zeros with an earlier domain. The corrected proof connects successively through regular nodal neighborhoods in a relatively compact exhaustion of the complement of the critical zeros. In our application \(G=G_A\), and the plane asymptotics give \(f\not\equiv0\). At each such regular face, either \(\Im U_A\) is nonzero at a point, joining the two real sign domains inside the same complex nonzero domain, or \(\Im U_A\) vanishes on the whole face, which yields an edge whenever the complex domains are distinct. Every complex nonzero domain contains a point with \(f\ne0\) by continuation. This proves connectivity.

The graph is finite by Proposition 6. Root a spanning tree at the unbounded nonzero domain, and choose one regular face witnessing each tree edge. For each \(B\), a vertex lies wholly in \(E_{A,B}\) or wholly outside its closure since the relative boundary of \(E_{A,B}\) in \(G_A\) lies in \(\{U_A=0\}\). Mark the vertices outside its closure. The root always lies inside. When \(B\not\subset A\), regular openness gives material of \(B\) in \(G_A\), so there is a marked vertex. Choose a marked vertex nearest to the root, resolving ties by a fixed order. All its strict ancestors lie in \(E_{A,B}\). At its parent edge the chosen face separates a half-neighborhood in \(E_{A,B}\) from one outside its closure. Hence it lies on \(\Gamma_B\) with the parent side exterior. At every earlier edge of this root path both adjacent sides are in \(E_{A,B}\). Its chosen face lies in \(G_B\), because a point of \(\overline B\) there would have open material of \(B\) arbitrarily close in the two free half-neighborhoods.

If \(B,C\) have the same selected vertex, the same parent face belongs to both walls with the same exterior side. The ancestor domains and their chosen open passages connect this side to infinity in \(G_B\cap G_C\). Thus the face is exposed for the comparison of \(B\) with \(C\). The exposed-germ continuation proved in Proposition 6 (reference 17) and connectedness of the complete walls yield \(B=C\). In particular a shared face whose approach to infinity is obstructed is never used in this inference.

Each marked \(V\) lies in \(H^\circ\) since all points outside the convex housing escape to infinity. The real and imaginary parts of \(U_A\) restrict to \(H^1_0(V)\) by the zero-boundary truncations in Proposition 6. They are linearly independent over \(\mathbb R\), since dependence extends throughout \(G_A\) and contradicts \(U_A(x)=e^{ikd\cdot x}+O(|x|^{-1})\). They both solve the Dirichlet eigenvalue equation. The first eigenvalue of a connected bounded open set is simple, hence \(\lambda_1(V)<k^2\) and \(\lambda_3(V)\le k^2\). Three eigenfunctions per disjoint \(V\), extended by zero, prove the counting bound by minmax. In references 120 and 125, \(\gamma_3\) is the infimum of \(\lambda_3(O)^{3/2}\) over unit-volume quasi-open \(O\subset\mathbb R^3\). Scaling each open \(V\) gives \(\gamma_3\le k^3|V|\); summing gives the volume bound. Minimality makes all other comparison materials protrude beyond \(A\).

# Proposition 68. Measured cycles required by a sign reversal in hidden fluid

## statement

For the measured full pattern \(F\) set
\[
 M(x)=p(x)+\frac{ik}{16\pi^2}\int_{S^2} F(\omega)e^{ik\omega\cdot x}\,d\sigma(\omega),
 \qquad L_F=\{x\in\mathbb R^3:M(x)=0\}.
\]
Count bounded joint-fluid components \(V\) on which the two actual fields satisfy \(U_A+U_B=2M\). Their number is at most \(b_1(L_F)\), the cycle rank of a compact finite graph. Each such \(V\) has an entire measured cycle on its simultaneous contact set. This relation holds in particular if the positive complete-source branch of one wall agrees there with the globally sign-reversed branch of the other.

At every such contact of real rank two for \(M\), the two walls intersect transversely and their respective true conormals \(q_A,q_B\) are linearly independent over \(\mathbb R\). Given \(A\), at most two distinct original competitors can use any one such point as a contact of this kind. If all the real zeros are regular, each counted compartment uses one or more complete disjoint measured circles. All those circles on the anchor satisfy
\[
  \Re(2\nabla M-q_A\nu_A)\mathbin{\times}\Im(2\nabla M-q_A\nu_A)=0.
\]

## proof

Replacing the positive root \(r=|x-y|\) by \(-r\) in the full outgoing source formula gives \(p+S^-q=2M-U\). This follows directly from \(F(\omega)=-\int q(y)e^{-ik\omega\cdot y}\,dS_y\) and \(\Phi^+-\Phi^-=(ik/(8\pi^2))\int_{S^2}e^{ik\omega\cdot(x-y)}d\sigma\). Thus \(M=0\) at every simultaneous wall contact in the boundary of a counted compartment.

Select any \(r\) such compartments and let \(S\) be the union of their boundaries, \(P=S\cap\Gamma_A,\ Q=S\cap\Gamma_B,\ Z=P\cap Q\). Each selected open compartment is a component of \(S^3\setminus S\), distinct from the component of infinity. We use compact-set duality as stated in John Pardon, *The Hilbert–Smith conjecture for three-manifolds*, paper_id and arXiv id 1112.2324, theorem_id Lemmas 3.1–3.3. For compact \(X\) in a manifold, its Čech cohomology is the direct limit of the singular cohomologies of its open neighborhoods. For compact \(X,Y\) in a manifold the Čech groups of \(X\cup Y,X,Y,X\cap Y\) have the usual long exact Mayer–Vietoris sequence. For compact \(X\subset S^n\), \(\widetilde{\check H}^{j}(X)\simeq\widetilde H_{n-1-j}(S^n\setminus X)\). The neighborhood formulation passes the ordinary open-cover exact sequence and smooth-neighborhood duality to the limit. These statements apply to the compact boundary sets here without a regularity assumption on their intersections.

Both \(P,Q\) are proper subsets of their connected full walls. Neither material can be contained in the other when there is a bounded joint-fluid component. A path in \(G_B\) from \(A\)-material to infinity gives an \(A\)-only face adjoining the unbounded joint fluid. No selected compartment touches this face. The same holds with \(A,B\) exchanged. A proper compact subset of a connected closed surface has zero top Čech cohomology, using proper open surface neighborhoods. Applying duality and Mayer–Vietoris, with ranks over the rationals, now gives
\[
 \dim \check H^1(Z)\ \ge\ \dim \check H^2(S)\ \ge\ r .
\]
This particular inequality holds for any \(r\) bounded joint-fluid components of the two legal bodies, even in the absence of a sign relation.

In the stated application \(Z\subset L_F\). Proposition 29 bounds the complex dimension of the common zero germ of \(M,M^\sharp\) by one. The real locus is bounded because the regular Herglotz correction decays uniformly. It is a compact finite graph, allowing isolated points. Indeed a complex analytic curve germ has finitely many branches, each normalized by a disk. Conjugation exchanges branches or induces an antiholomorphic involution of a preserved branch. The fixed set on such a disk is a real analytic arc, as seen by linearizing the involution in a local parameter. Distinct branches meet discretely. Compactness gives finitely many edges, vertices and circle components. A compact subset of a finite graph has first Čech rank at most the graph's \(b_1\); if it contains no embedded cycle, that rank is zero. To see this, subdivide each circle by a vertex, remove a missing interior point from each edge not wholly in the subset, and use small finite unions of interval neighborhoods. Their cycles can use only the intact edges. This proves both the count and the claim of an entire cycle for one compartment.

At a joint contact \(y\) the identity on \(V\) gives \(2\nabla M=q_A\nu_A+q_B\nu_B\) by the actual limits from its interior. In particular
\[
 4\nabla\Re M\times\nabla\Im M
  =\Im(\overline{q_A}q_B)\,\nu_A\times\nu_B .
\]
At rank two there is a unique transverse common-fluid quadrant, which belongs to \(V\). Its edge is locally the measured zero curve. If all zeros are regular, the contacts of \(V\) are consequently relatively open and closed in the measured link. Two different compartments cannot share a regular point because the local common-fluid quadrant is unique.

For fixed \(A,y\), the vector \(2\nabla M-q_A\nu_A=q_B\nu_B\ne0\) determines the real normal line of \(B\). Fix either orientation. A real quadrature of \(2M-U_A\) with nonzero normal derivative defines one smooth sheet up to the wall of \(A\), by the implicit function theorem in a smooth collar extension. Its half-face in \(G_A\) at \(y\) is exactly the local \(B\) wall, by transversality and the vanishing trace from the quadrant. Two competitors with this same coorientation share an open face, and both their fields equal \(2M-U_A\) in its adjacent open quadrant. Continue their equality throughout that component of their own common fluid. The proof of exposed tangency propagation in Proposition 6 applies with this component in place of the unbounded one. At any limit point of the coincident cooriented germs the connected region above both local graphs is in the same component and carries the common field. The finite-order departure argument gives coincidence there, so connectedness extends the common wall to both complete bodies. This proves the two-orientation bound.

# Proposition 69. An exact measured cycle failing the opposite conormal condition

## statement

For the prescribed plane there exists a connected smooth CB body whose physical wall contains an entire regular measured zero circle of \(M\). The circle separates its wall. At every point of that circle the real differential of \(2M-U\) has rank two.

## proof

Take \(k=1,d=e_3\) first. On the sphere of radius \(a\), the outgoing coefficient of \(h_l^{(1)}(r)P_l(z/r)\) is \(-(2l+1)i^l j_l(a)/h_l^{(1)}(a)\). The spherical plane expansion and the FF4 convention therefore give
\[
 M_a=\sum_{l\ge0}(2l+1)i^l A_l(a)j_l(r)P_l(z/r),\qquad
 A_l=\frac{i y_l}{j_l+i y_l}.
\]
These functions and their derivatives converge locally in the spatial variables near any fixed positive \(a\), by the fixed-argument Bessel expansions. In meridian coordinates \((z,\sigma)\), \(\sigma=x_1^2+x_2^2\), the linear Taylor coefficients at the center are \(iA_1\) and \((A_2-A_0)/6\) respectively. At \(s=\pi/2\), \(A_0=0,\ A_0'=i\), and
\[
 iA_1=\frac{s+i s^2}{1+s^2},\qquad
 A_2=\frac{9s^2-3i s(3-s^2)}{(3-s^2)^2+9s^2}.
\]
Thus \(\mathcal D=\Im(\overline{iA_1}A_2/6)<0\), with numerator \(-9s^2-6s^4\) before dividing by 6 and the positive denominators. The implicit zero through the center satisfies \(\sigma'(s)=-\Re(iA_1)/\mathcal D>0\). Fix \(a>s\) sufficiently close. There is a regular real zero circle at spherical radius \(b_*>0\) as small as desired and polar angle \(\theta_*\) close to \(\pi/2\).

For nearby \(b\), take the material shell \(b<r<a\) with one passage of angular radius \(\epsilon\) at the north pole connecting its inner and outer fluids. Round its two rims smoothly within the angular cap \(2\epsilon\), preserving axial symmetry and the exact spherical walls elsewhere. It is a bounded connected material with one compact smooth spherical-topology boundary and a connected exterior. Radial diffeomorphisms fixing \(a\) give continuous dependence on \(b\) at fixed \(\epsilon>0\).

The true far field tends to that of the outer ball uniformly on a small fixed compact \(b\)-interval as \(\epsilon\downarrow0\). To check this, use zero extensions in a fixed larger ball with the exact outgoing Dirichlet-to-Neumann map on its boundary. For \(b_n\to b\) any bounded weak \(H^1\) limit vanishes on the whole limiting open shell, since every compact ball there away from the north ray eventually lies in material. It has zero trace from the inner cavity and outer fluid. Testing in each limiting open fluid gives the homogeneous Dirichlet problem in the cavity and sphere scattering in the outer fluid. Choose \(0<b<\pi\) throughout the interval, so the homogeneous cavity field vanishes. For uniform boundedness, an unbounded sequence normalized in \(H^1\) would instead have zero forcing, hence zero limit in both fluids. Strong \(L^2\) convergence, compactness of the outer \(L^2\) trace, and the fixed truncated Helmholtz Gårding bound contradict normalization. Interior estimates in a fixed outer annulus and Green representation give convergence of all angular derivatives of the far field. Smooth Dirichlet boundary estimates on the unchanged spherical inner band similarly give convergence of the true inner-face conormal to zero there, uniformly along the varying \(b_n\). In particular the measured \(M_{b,\epsilon}\) and its first spatial derivatives converge to \(M_a\) on that band.

The map \((b,\theta)\mapsto M_a(b\sin\theta,0,b\cos\theta)\) has a simple real zero at \((b_*,\theta_*)\). The change to \((z,\sigma)\) has Jacobian \(2b^2\sin\theta\). On a small closed parameter disk the degree about zero is therefore \(1\) or \(-1\). Uniform convergence preserves this degree for the actual \(M_{b,\epsilon}\) at a sufficiently small fixed positive opening. Choose an exact zero of this finite-body map. Axial invariance supplies the entire physical wall circle. The meridian derivative of \(M\) has rank two with a uniform margin, while the true \(q\) tends uniformly to zero. For the chosen sufficiently small opening, \(2\nabla M-q\nu\) has real rank two on the entire circle. A transverse wrong-bank hidden wall there would contradict Proposition 68. Rotating \(e_3\) to \(d\) by \(R\) and taking the material \(R D/k\) gives \(U(x)=U_1(kR^\top x)\) and \(F(\theta;d,k)=k^{-1}F_1(R^\top\theta)\), which transport the circle and its rank to the prescribed problem.

# Proposition 70. Opposite complete-source radiation and the standing layer in a ball

## statement

Let \(Jg=\overline g\) on angular distributions, with no antipodal reflection. For any two original obstacles \(A,B\), including equal ones, let \(T_j\) be their FF4 operators at \(k\). Suppose each fits in a ball of radius \(R_j\), choosing the radii to avoid zeros of the spherical Bessel functions \(j_l,y_l\) at \(kR_j\). Put
\[
 m(t)=\sum_{l\ge0}(2l+1)\#\{0<x<t:y_l(x)=0\}.
\]
Then \(\dim_{\mathbb C}\ker(T_B+JT_AJ)\le m(kR_A)+m(kR_B)\) even on all angular distributions. An individual pure plane in this kernel requires that sum to be at least two. In particular if \(A\) fits a ball of radius strictly less than \(\pi/(2k)\), an enclosing smooth complete wall on which the reversed coherent field \(p+S_A^-q_A\) vanishes must have circumradius at least \(t'/k\), where \(t'\) is the first positive zero of \(y_1\).

## proof

For angular input \(g\) let \(q\) be its true conormal. The boundary equation \(S^+q=H_g\) and the angular Fourier expression for \(Tg\) give
\[
 -\Re\langle g,Tg\rangle=\langle q,C_k q\rangle,\qquad
 C_k(x,y)=\frac{\cos(k|x-y|)}{4\pi|x-y|}.
\]
The pairing on the left uses the smooth outgoing pattern and the possibly distributional input. The map \(g\mapsto q\) is injective by Cauchy uniqueness on the true wall and the fact that an entire outgoing Helmholtz field vanishes. For an element of the stated kernel, the sum of the two standing forms on \(q_{B,g},\overline{q_{A,Jg}}\) is zero. This pair of sources depends complex-linearly on \(g\).

For a wall source \(\mu\) inside a ball, \(v=C_k\mu\) is in \(H^1\) there and solves \((-\Delta-k^2)v=\mu\). Its exterior radial factor in degree \(l\) is \(y_l(kr)\), by adding the outgoing and incoming spherical expansions of the free kernel. The sphere logarithmic normal derivative \(Y\) is the real diagonal operator with multiplier \(k y_l'(kR)/y_l(kR)\). The standing form equals
\[
 a(v,v)=\int_{B_R}(|\nabla v|^2-k^2|v|^2)-\langle\gamma v,Y\gamma v\rangle .
\]
In each spherical harmonic sector split off the unique regular Helmholtz function with the same boundary trace. It is proportional to \(j_l(kr)\), and the complementary Dirichlet functions are orthogonal to it for \(a\). The latter contribute the number of positive \(j_l\)-zeros below \(kR\) to the negative index. The trace line contributes one exactly when \(j_l(kR)y_l(kR)>0\), by the Wronskian identity \(k(j_l'/j_l-y_l'/y_l)=-k/[(kR)^2j_l y_l]\). This sum counts precisely the positive \(y_l\)-zeros below \(kR\), by \((y_l/j_l)'=1/(t^2j_l^2)\), its poles and its limit \(-\infty\) at zero. Large degrees contribute none by the fixed-argument expansions. The form has no nullspace at the chosen radius. The images of the input kernel form an isotropic space for the two ball forms. Projection onto their negative subspaces is injective, yielding the dimension bound.

Write \(S=I+icT\), \(c=k/(8\pi^2)\), and \(C g(\omega)=\overline{g(-\omega)}\). Time reversal and unitarity give \(CSC=S^{-1}\); the same relation holds for \(JSJ\). When \(S_Bg=JS_AJg\), it follows that \(CS_Bg\) also gives equality. For \(g=\delta_d\) this has an atom at \(-d\) and a smooth correction, giving an independent input. On a complete enclosing wall of the reversed \(A\) field, its incoming far field is \(-F_A(-\theta;d)\). Complex conjugation and inversion \(x\mapsto-x\) give an outgoing physical wall \(B\) with \(F_B(\theta;d)=-\overline{F_A(\theta;d)}\).

Finally \(m(t)=0\) for \(0<t<\pi/2\) and \(m(t)=1\) for \(\pi/2<t<t'\). For the first interval, \(y_0<0\), \(r_1=y_1/y_0=1/t+\tan t>2\), and \(r_{l+1}=(2l+1)/t-1/r_l\) gives \(r_l>1\) thereafter. On the second interval \(y_0>0,\ y_1<0,\ r_2>3/t\), with \(t<t'<3\). Hence \(r_3>2/3,\ r_4>5/6,\ r_5>1\), and subsequent ratios exceed one. These counts and the independent opposite atom prove the radius assertion.

# Proposition 71. Concentration at the first possible housing radius

## statement

Normalize a ball containing two distinct equal-data bodies to \(B_1\), and put \(\kappa=kR\) for its original radius \(R\). Let \(t_1\) be the first positive zero of \(j_1\), and \(\delta=\kappa^2-t_1^2\). Then \(\delta>0\). For each nonempty component \(Q\) of \(G_A\setminus\overline E\) or \(G_B\setminus\overline E\), every \(r<1\), and \(0<\rho<1/4\), as \(\delta\downarrow0\),
\[
 \operatorname{cap}(\overline B_r\setminus Q)
 \le C_r\left(\delta/\rho^2+1/|\log\rho|\right),\qquad
 |B_1\setminus Q|\le C\sqrt\delta .
\]
Here capacity is Newtonian. Along any such sequence of crossing pairs, one actual bounded common-fluid component \(V\) satisfies \(\operatorname{cap}(\overline B_r\setminus V)\to0\) for every fixed \(r<1\). The two branches in \(V\) may differ.

## proof

The positive ground state and two independent true quadratures at eigenvalue \(\kappa^2\) on \(Q\) give a real three-dimensional trial space in \(H^1_0(B_1)\) by zero extension, with Rayleigh quotients at most \(\kappa^2\). In the unit ball the ground eigenvalue is \(\pi^2\) and the next eigenspace is
\[
 E_1=\{c\,j_1(t_1|x|)\,e\cdot x/|x|:e\in\mathbb R^3\}.
\]
This follows by spherical harmonic separation, the strictly increasing centrifugal term for the first radial mode in each \(l\), and \(\pi<t_1<2\pi\). There is a strict gap above this three-dimensional eigenspace. Choose an orthonormal real two-frame \(w_1,w_2\) in the trial space orthogonal to the ball ground mode. Expanding in ball eigenfunctions gives \(\delta\ge0\) and shows that the squared \(H^1_0\) norms of both components outside \(E_1\) are \(O(\delta)\). Equality of the eigenvalues would force both frame elements to belong to \(E_1\) and vanish on the open original material, which is impossible.

Orthonormalize the two projections for small \(\delta\). This gives \(v_1,v_2\in E_1\) with \(\sum\|\nabla(w_i-v_i)\|_2^2\le C\delta\). The corresponding directions in \(\mathbb R^3\) are orthonormal when the common radial factor is normalized. Denote their perpendicular line by \(\ell\). On \(\overline B_r\), \(\sum |v_i|^2\ge c_r\operatorname{dist}(x,\ell)^2\), while \(w_i=0\) quasi-everywhere off \(Q\). Truncate \(|w_i-v_i|/(c'_r\rho)\) at one for each \(i\) to bound capacity off the \(\rho\)-tube about \(\ell\) by \(C_r\delta/\rho^2\). On the tube itself a logarithmic transverse cutoff, with a fixed longitudinal cutoff beyond both ends of the diameter, costs \(C/|\log\rho|\) in energy. This proves the first estimate and yields local capacity convergence on taking \(\rho=\delta^{1/4}\).

On the full ball \(j_1(t_1s)/s\ge c(1-s)\), by positivity in the interior and the simple first Bessel zero. The Dirichlet Hardy inequality on the ball therefore gives
\[
 \int_{B_1\setminus Q}\operatorname{dist}(x,\ell)^2\le C\sum_i
 \int_{B_1}\frac{|w_i-v_i|^2}{(1-|x|)^2}\le C\delta .
\]
The Hardy estimate follows from its one-dimensional integration-by-parts proof in a radial collar, with the inner cutoff controlled by Poincaré. The tube of radius \(\rho\) has volume \(O(\rho^2)\). This gives the stated volume estimate with the same \(\rho\).

A side with any comparison chamber has only one for small \(\delta\), since two disjoint chambers cannot each occupy almost the whole ball. In a crossing pair both sides have one, and \(Q_A\cap Q_B\) consists only of bounded common fluid. Its complement has vanishing capacity on compact interior subballs by subadditivity. Fix \(r<r'<1\). The first eigenvalue of \(O=B_{r'}\cap Q_A\cap Q_B\) converges to that of \(B_{r'}\). For the upper bound multiply a smooth compactly supported ball test by a cutoff vanishing near its missing set, of arbitrarily small \(H^1\) cost; the lower bound is monotonicity. Choose a normalized nonnegative first eigenfunction supported in one component of \(O\), which exists by the compact embedding and the componentwise splitting of energy. After extension by zero, simplicity of the ball ground state, compactness and convergence of the energies imply strong \(H^1_0(B_{r'})\) convergence to that positive mode. On \(\overline B_r\) it is bounded below, so the same capacitary truncation shows that the complement of this component has vanishing capacity there. Pass to the full hidden component containing it. The choices for different fixed \(r\) eventually agree by the volume occupied in a common smaller ball.

# Proposition 72. The limiting measured field and the true boundary openings

## statement

In the setting of Proposition 71, for every fixed \(m\),
\[
 \|F-F_{B_1}(\cdot;d,\kappa)\|_{C^m(S^2)}\le C_m\sqrt\delta
\]
in normalized coordinates for small \(\delta\). For every \(\epsilon>0\) there are \(\eta_\epsilon,c_\epsilon>0\) such that \(0<\delta<\eta_\epsilon\) implies
\[
 \operatorname{cap}(\overline D\cap\overline B_\epsilon(y))\ge c_\epsilon
 \quad(y\in S^2,\ D=A,B).
\]
Consequently both convex hulls approach the housing ball along any threshold sequence. The shapes, true conormals and private field energies need satisfy no compactness assumptions.

## proof

First let \(D_0\) be a fixed smooth reference material, and enlarge its fluid to a hard exterior \(E\supset G_{D_0}\) allowing a small fluid volume \(v=|E\cap D_0|\) in the reference material. Use a fixed enclosing sphere and the usual zero-extended Dirichlet spaces with its exact outgoing boundary condition. For \(v\) sufficiently small, the inverse of the truncated Helmholtz form is bounded uniformly on these spaces for frequencies in a compact positive interval. Otherwise take unit \(H^1\) functions with dual residual tending to zero. Their weak limit vanishes in \(D_0\) by the uniform \(L^6\) bound and the small fluid volume. All exterior reference tests remain available, including near the outer sphere. Thus the limit is a zero-Dirichlet homogeneous outgoing exterior solution, hence is zero. Strong \(L^2\) convergence, compactness of the outer \(L^2\) trace and the fixed-sphere Helmholtz Gårding bound contradict normalization.

The zero extension of the reference field \(U_0\) is an admissible comparison, by its collar approximation in \(G_{D_0}\). The equation for \(w=U_E-U_0\) has forcing equal up to sign to the reference conormal paired with the test trace on \(\partial D_0\). The \(W^{1,1}(D_0)\) trace estimate gives
\[
 \|\gamma\phi\|_{L^1(\partial D_0)}\le C\sqrt v\,\|\phi\|_{H^1}
\]
on the enlarged-fluid test space because both \(\phi\) and its gradient vanish almost everywhere on the removed material. The inverse bound gives \(\|w\|_{H^1}\le C\sqrt v\); applying the trace estimate again gives \(\|\gamma w\|_1\le Cv\). On the fixed exterior \(G_{D_0}\), Green reciprocity pairs this trace with the smooth reference conormal at each reciprocal observation direction. Its angular derivatives are uniformly bounded, so the \(C^m\) far-field difference is \(O_m(v)\). In the actual problem \(D_0=B_1\) and the common field on \(E\) is its hard exterior solution by Rellich and zero trace. The visible transverse charts of reference 17 ensure the variational restriction, without a uniform chart estimate. Proposition 71 gives \(v\le C\sqrt\delta\).

Suppose the capacity assertion fails at points \(y_n\to y\) for materials \(D_n\) along a threshold sequence. If \(D_n\) is the larger material in a nested pair, it contains the smaller body's comparison chamber, and hence almost all of a fixed interior subball of this window. This contradicts a capacity tending to zero. In the other cases \(D_n\) has a nonempty comparison chamber, so its material loses capacity on every strict interior subball by Proposition 71. It also loses capacity in the assumed fixed window about \(y\), after decreasing the radius. Smooth tests supported in either type of region can be multiplied by cutoffs of vanishing \(H^1\) cost to become admissible tests for the true \(D_n\)-fluid.

If the individual zero-extended total-field norms in the truncating ball diverge, normalize by those norms. The weak limit is zero outside \(B_1\) by the preceding estimate and the bounded common exterior fields. It solves the free Helmholtz equation inside \(B_1\) and across the window by the test recovery just proved. Continuation makes it zero throughout. The fixed Gårding inequality again contradicts normalization. With the resulting boundedness, an unnormalized subsequential limit equals the true sphere field outside and is a regular Helmholtz solution inside, with zero interior trace on the whole sphere by global \(H^1\). Its normal derivative agrees with the outer sphere conormal in the window. Both are real analytic on the full sphere, by the finite-dimensional ball Dirichlet eigenspace and the spherical exterior expansion for the plane. They agree everywhere, giving an entire glued solution with the pure plane plus outgoing asymptotics. Outgoing uniqueness makes it the plane, which cannot vanish on the sphere. This proves uniform aperture saturation, and the convex hull conclusion follows. For an original center \(c\), the normalized total field is \(e^{-ikd\cdot c}U(c+Rz)\) and its FF4 coefficient is \(R^{-1}e^{ik(\theta-d)\cdot c}F(\theta;d,k)\).

# Proposition 73. A rotational symmetry of the measured column in a known housing

## statement

Assume all the competing materials under consideration lie in \(B_R(c)\). If their centered column \(e^{ik(\theta-d)\cdot c}F(\theta;d)\) is invariant under an axial rotation about \(d\) of finite order at least three, and \(kR\) is at most the first positive zero \(t_2\) of \(j_2\), this confined fiber is a singleton. The same conclusion holds for a comparison of two materials sharing any one nonidentity rotation about \(c+\mathbb R d\). No symmetry of the materials is required in the first assertion.

## proof

Normalize to \(B_1\). A trial space with energy at most \(\kappa^2\), supported outside a nonempty open material, has dimension at most the number of ball eigenvalues *strictly* below \(\kappa^2\). Otherwise a nonzero vector orthogonal to all lower ball modes would itself be a ball eigenfunction and vanish on the open material. The strictly lower count is at most four for \(\kappa\le t_2\), by the radial ground mode and the three \(l=1\) modes. Higher angular first eigenvalues increase, and \(t_2<2\pi\) since \(j_2\) starts positive and \(j_2(2\pi)<0\). Proposition 67 thus leaves at most two confined representatives. Rotation covariance permutes them, so the square of the prescribed rotation fixes each and is nonidentity.

If two distinct representatives share such a rotation, some side has a nonempty comparison chamber. It has only one because two would supply six independent disjoint trial directions and the same ambient count is at most four. Its simple positive first mode and the two true quadratures at \(\kappa^2\) are all invariant. In the invariant ball sector the same strict counting argument applies, but below \(t_2^2\) only the radial ground mode and the \(l=1\) mode along the axis can be invariant under a nonidentity rotation. This contradicts the three trial directions.

# Proposition 74. The pressure required in each real phase near the first housing threshold

## statement

Use the normalization and notation of Propositions 71 and 72. In a strictly nested equal pair \(A\Subset B\), put \(Q=B\setminus\overline A\). For all sufficiently small \(\delta=\kappa^2-t_1^2>0\),
\[
 \inf_{\beta\in\mathbb R}\|\Re(e^{-i\beta}U_A)\|_{L^2(Q)}
       \ge c\,\delta^{-1/2}.
\]
For a sequence of crossing pairs at this threshold, let \(w_j\) equal \(U_j\) on \(G_j\setminus\overline E\), extended by zero. Let \(q_0(s)\) denote the actual conormal on the unit sphere at \(t_1\), with \(s=d\cdot\omega\). If \(\beta_n\to\beta\) and \(\Re(e^{-i\beta}q_0(0))\ne0\), the maximum of the two \(L^2\) norms of \(\Re(e^{-i\beta_n}w_j)\) tends to infinity.

## proof

Write \(t=t_1\). On either nonempty comparison component the first eigenvalue tends to \(\pi^2\). Indeed any compactly supported smooth test in the ball can be cut off the missing set at vanishing energy cost by Proposition 71. The lower bound follows by inclusion. Let \(g\) be its normalized ground state and \(W\) the actual two-dimensional real quadrature space at \(\kappa^2\). In \((W+\mathbb Rg)\cap\phi_0^\perp\), where \(\phi_0\) is the ball ground state, a normalized \(z\) has energy
\[
 t^2\le \|\nabla z\|_2^2=\kappa^2-(\kappa^2-\lambda_1)|\langle z,g\rangle|^2 .
\]
It follows that \(|\langle z,g\rangle|\le C\sqrt\delta\). The ball gap likewise gives \(\operatorname{dist}_{H^1}(z,E_1)\le C\sqrt\delta\) for its dipole eigenspace \(E_1\). Projecting these two-dimensional spaces along \(g\) onto \(W\) changes norms by \(O(\sqrt\delta)\) and is onto. Hence every \(w\in W\) is within \(C\sqrt\delta\|w\|_2\) in \(H^1\) of \(E_1\).

For any complex quantity use a subscript \(\beta\) for its real phase \(\Re(e^{-i\beta}\cdot)\). Write \(\mu_j=q_j\,dS_j\) for the actual wall source, \(\widetilde U_E\) for the zero extension of the common total and \(\mu_E=(\Delta+\kappa^2)\widetilde U_E\). On either side, \(w_j=\widetilde U_j-\widetilde U_E\), hence
\[
 (\Delta+\kappa^2)w_j=\mu_j-\mu_E,\qquad
 |\mu_{A,\beta}|+|\mu_{B,\beta}|
   \le(\Delta+\kappa^2)(|w_{A,\beta}|+|w_{B,\beta}|).
\]
To see the inequality, the absolute value of each real comparison eigenfunction has nonnegative \((\Delta+\kappa^2)\) in its chamber by convex approximation. Truncating at a positive absolute value before zero extension proves the same on all of space. On its own wall buried in the filled region the normal derivative contributes \(|q_{j,\beta}|\,dS\). On an exposed face the other comparison field has that contribution by true exterior agreement. The exposed double contacts for distinct representatives are transverse and have zero surface measure by the original exposed-contact alternative. At buried coincident walls the two own fields contribute separately. Proposition 72 gives \(\mu_E\to q_0\,dS_{\mathbb S^2}\) in the dual of compactly supported \(H^1\) tests, since its zero-extended total converges strongly in \(H^1\) on an enclosing ball.

No \(\beta\) and real unit vector \(a\) have \(q_{0,\beta}(d\cdot\omega)(a\cdot\omega)\ge0\) everywhere. Each \(q_{0,\beta}\) is analytic and nontrivial, by the sphere evaluations below. If \(a\) has a transverse component then \(a\cdot\omega\) has both signs on each latitude close enough to the equator. If \(a\) is axial the sign test requires \(q_{0,\beta}(0)=0\) and a fixed sign of \(q_{0,\beta}(s)/s\). The one possible phase line vanishing at zero is proportional to \(s\mapsto\Im(\overline{q_0(0)}q_0(s))\). Its ratio to \(s\) has opposite signs at \(-1\) and \(-1/4\).

Here are reproducible bounds for these fixed sphere values. The Wronskian in the spherical Dirichlet solution gives
\[
 q_0(s)=-\frac{i}{t}\sum_{l\ge0}
 \frac{(2l+1)i^lP_l(s)}{j_l(t)+i y_l(t)} .
\]
The endpoints \(4.4934094579090641753078809272803\) and \(4.4934094579090641753078809272804\) give respectively positive and negative values of \(\sin t-t\cos t\). Evaluate through \(l=24\) on this interval using \(f_{l+1}=(2l+1)f_l/t-f_{l-1}\), \(j_0=\sin t/t,\ j_1=0,\ y_0=-\cos t/t,\ y_1=-\cos t/t^2-\sin t/t\), and the Legendre recurrence. Outward rounding at 256 bits gives \(y_{25}/y_{24}>10\) and \(102/(t|y_{25}|)<3\cdot10^{-14}\). Subsequent ratios exceed three by the same recurrence, so the latter quantity bounds the entire tail, using \(|P_l|\le1\). Inflating both coordinates of the partial sum by \(10^{-13}\) gives \(2.127<\Re q_0(0)<2.129\) and \(-2.310<\Im q_0(0)<-2.308\). The two stated ratios lie respectively in \((-29,-27)\) and \((53,55)\).

In the nested case set \(w=w_{A,\beta}\) and take its projection \(v\) to \(E_1\). The preceding relative approximation makes it nonzero. Its inner-side sign on any ray is opposite that of its outward derivative \(a'\cdot\omega\), because the first radial dipole is positive inside and has a simple zero at one. By strict sign mismatch there is a nonnegative smooth test \(\psi\) in a cone across the sphere and a sign \(\sigma\) for which \(|v|=\sigma v\) on its support and \(\sigma\int\psi q_{0,\beta}\,dS>c\). Compactness in \((\beta,a'/|a'|)\) gives a fixed finite choice of tests and one \(c>0\). Since \(w_B=0,\ \mu_E=\mu_B\), the two distributional relations above give
\[
 (\Delta+\kappa^2)(|w|-\sigma w)\ge 2(\sigma\mu_{B,\beta})_+ .
\]
The chosen test bounds the right side below by a fixed positive number for small \(\delta\). The left side is bounded above by \(2\|(\Delta+\kappa^2)\psi\|_2\|w-v\|_2\). This proves the uniform lower bound.

For crossing pairs suppose both real pressures stay bounded on a subsequence. By the spectral approximation they converge in \(H^1_0(B_1)\), after extraction, to \(v_A,v_B\in E_1\). Their conormals on the sphere are \(a_A\cdot\omega,a_B\cdot\omega\). The real wall measures have bounded variation by the distributional inequality with a cutoff equal to one on the housing. The equation for \(w_j\) gives their distributional limits \((q_{0,\beta}-a_j\cdot\omega)dS\). Lower semicontinuity of variation now gives on the sphere
\[
 |q_{0,\beta}-a_A\cdot\omega|+|q_{0,\beta}-a_B\cdot\omega|
       \le |a_A\cdot\omega|+|a_B\cdot\omega|.
\]
Indeed the surface term of \((\Delta+t^2)|v_j|\) is \(|a_j\cdot\omega|dS\), as follows by splitting the interior dipole at its nodal plane. The inequality holds pointwise by continuity. At two equatorial antipodes where \(a_A\cdot\omega=0\) it requires \(q_{0,\beta}(0)\) to lie in both segments with endpoints \(0,\pm a_B\cdot\omega\). This contradicts the hypothesis.

# Proposition 75. The limiting Dirichlet condition for the entire physical fluid

## statement

Under Proposition 71, on any \(B_R\), \(R>1\), the energy spaces of each member with nonempty comparison chamber converge to
\[
 X=\{h\in H^1(B_R):\operatorname{Tr}_{\mathbb S^2}h=0\}
\]
in the sense of Mosco. These are the true own-fluid spaces with zero extension into the material and free trace on the outer sphere. For the larger member in a strictly nested pair the limit consists of functions vanishing throughout \(B_1\). On every compact interval of positive frequencies avoiding the Dirichlet eigenfrequencies of \(B_1\), the two individual full scattering kernels converge uniformly to the sphere kernel, with every fixed number of incident and observation angular derivatives.

## proof

For the first limit space there are strongly convergent approximants for every test. Use smooth interior and exterior pieces supported away from the unit sphere, dense by zero trace, and remove the missing interior material in a compact subball by Proposition 71. For the thick nested member the missing fluid volume inside the unit ball tends to zero, so every weak limit vanishes there by the \(L^6\) bound, and smooth exterior tests give all approximants.

Consider any bounded weakly convergent sequence \(h_n\rightharpoonup h\) from the true spaces of a member with a chamber. Use the fixed real physical quadrature and divide \(\Re\widetilde U_j=\Re\widetilde U_E+\Re w_j\) by \(\max(1,\|\Re w_j\|_2)\). By Propositions 72 and 74 it converges strongly in \(H^1(B_R)\), on a subsequence, to a function \(Z\) equal outside to \(b\Re U_0\) and inside to \(v\in E_1\). Here \(b\ge0\), and if \(b=0\) the interior mode has unit norm. Its distributional source on the sphere has the real-analytic density
\[
 J(\omega)=b\Re q_0(d\cdot\omega)-\partial_n v .
\]
If \(b>0\), the first term takes the same nonzero value at equatorial antipodes, and the second is odd. If \(b=0\), the nonzero dipole has nonzero conormal. Thus the zero set of \(J\) has surface measure zero. This also follows directly by resolving the linear form in latitude and azimuth.

Use \(\psi h_n\) as a test in the actual physical equation for each compactly supported smooth \(\psi\) in \(B_R\). Strong convergence of the normalized field and weak convergence of the tests give \(\int_{\mathbb S^2}J\psi\operatorname{Tr}h\,dS=0\). This forces zero trace. The test uses the whole own fluid, including every hidden chamber. It proves the weak-limit condition for Mosco convergence.

For scattering on the indicated real frequency intervals, truncate at \(R\) with the true outgoing sphere map. The forms have uniformly bounded inverses on the moving spaces. Otherwise normalized solutions with vanishing residual would converge weakly to a solution on the limiting space by testing against the strong approximants. This limit is zero by exterior uniqueness and absence of a ball Dirichlet eigenfrequency inside. Compactness in \(L^2\), compactness of the outer \(L^2\) trace and the fixed-sphere Gårding estimate contradict normalization. For actual incident data the same argument gives convergence to the sphere solution outside and zero inside. Testing by the difference with a strong approximant yields strong energy convergence, or one may pass to the smooth exterior traces on an intermediate sphere by interior regularity. Applied to the compact families of incident directions, their angular derivatives and frequencies, the exterior trace-to-far representation gives the stated uniform kernel convergence.

# Proposition 76. Scattering poles forced by one column at the first housing threshold

## statement

For each thin member in Proposition 75 and each fixed positive Dirichlet eigenfrequency \(\tau\) of the unit ball of multiplicity \(m\), exactly \(m\) outgoing resolvent poles, counted algebraically, approach \(\tau\) in the open lower half-plane. For the inner member of a strictly nested pair, at least two poles have distance \(o(\sqrt\delta)\) from the actual normalized incident frequency \(\kappa\).

## proof

On \(H^1(B_R)\) use the equivalent real inner product given by the gradient and mass terms minus the exterior harmonic sphere map on the outer trace. Let \(P_n,P\) be its orthogonal projections onto the true and limiting energy spaces. The two Mosco conditions give \(P_n\to P\) strongly by the best-approximation characterization of each projection. In this norm the outgoing variational pencil extended by identity on the orthogonal complement is
\[
 A_n(k)=I+P_n K(k)P_n .
\]
Here \(K(k)\) is compact and holomorphic in a small disk around \(\tau\). The mass perturbation is compact. For the sphere trace term its difference from the harmonic map has entries \(k h_l'(kR)/h_l(kR)+(l+1)/R=O(1/l)\) there, by \(zh_l'=zh_{l-1}-(l+1)h_l\) and the fixed-argument factorial series for the spherical Hankel functions. The finitely many remaining denominators are nonzero at positive real \(\tau\). Hence \(A_n\to I+PKP\) locally uniformly in norm, also for derivatives, by compactness on both sides of the projections.

The limiting interior eigenspace \(W\) at \(\tau\) is reducing, with pencil equal to \(f(k)I=(\tau^2-k^2)I/(1+\tau^2)\). The complementary block is invertible near \(\tau\) by the ball spectral gap and exterior uniqueness. Eliminating this block in the approximating pencils gives holomorphic \(m\)-dimensional Schur matrices converging uniformly to \(fI\). Rouché's theorem on their determinants gives exactly \(m\) zeros with multiplicities in every sufficiently small fixed disk. They are genuine poles of the outgoing resolvent on the connected actual fluids. Compactly supported volume forcing detects any nonzero adjoint null vector, and unique continuation exposes a nonzero homogeneous resonant field in the physical fluid. Real outgoing uniqueness and the nonnegative selfadjoint exterior Dirichlet Laplacian exclude the closed upper half-plane in this positive-frequency disk.

For a nested pair take \(W=E_1\). Each unit vector in the real quadrature two-space on \(Q\) uses coefficients of size \(O(\sqrt\delta)\) by Proposition 74. In the inner obstacle's energy form at \(\kappa\), its residual on the true test space is just that real combination of outer conormal measures. The norm of each outer conormal on the inner test space goes to zero. Indeed it converges in the fixed \(H^1\) dual to the sphere conormal by Proposition 72, and every weak limit of bounded admissible tests has zero sphere trace by Proposition 75. Consequently the residual is \(o(\sqrt\delta)\) uniformly on this real two-space. Its projection to \(E_1\) is nearly isometric by Proposition 74. Complementary block elimination preserves the residual bound. In a real orthonormal basis aligned with that projected two-plane, the first two columns of the three-dimensional Schur matrix at \(\kappa\) are \(o(\sqrt\delta)\). So are the first two rows by complex symmetry, since the full forms, real projections and Schur elimination preserve bilinear symmetry.

Choose \(\epsilon_n=o(\sqrt{\delta_n})\) positive bounding these rows and columns. For \(z\) near zero the Schur matrix is
\[
 \operatorname{diag}(0,0,c_n)+[f(\kappa_n+z)-f(\kappa_n)]I+
 O(\epsilon_n)+o(|z|).
\]
The derivative limit has \(f'(\tau)\ne0\). Take a large fixed \(L\). If \(|c_n|>3L|f'(\tau)|\epsilon_n\), the diagonal model on \(|z|=L\epsilon_n\) has inverse norm \(O(1/(L\epsilon_n))\) and two determinant zeros inside. Homotopy adding the error preserves their count. Otherwise a still larger fixed multiple of \(\epsilon_n\) encloses all three diagonal zeros with the same inverse bound. Thus at least two true poles occur within \(o(\sqrt\delta)\) of \(\kappa\).

# Proposition 77. Lower bounds for pressure on concentric spheres

## statement

Write \(E\) for the unbounded common exterior of a distinct matched pair, \(K=\mathbb R^3\setminus E\), and \(w_j=\widetilde U_j-\widetilde U_E\), where each tilde extends the indicated field by zero. Let \(\mu_j=q_j\,dS_j\) be the complete physical conormal, using the sign \(U_j=p-\Phi^+*\mu_j\). The entire field \(H=(\sin(k|\cdot|)/(4\pi|\cdot|))*\mu_j\) is determined by the common FF4. For \(0<t<\pi\) set
\[
r_l=(t+l\pi)/k,\qquad M_t=\sin(t)p-e^{it}H,\qquad f_\beta=\sum_j|\Re(e^{-i\beta}w_j)|.
\]
For every real \(x,\beta\),
\[
2|\Re(e^{-i\beta}(M_t(x)-\sin(t)\widetilde U_E(x)))|
 \le {k\over2\pi}\sum_{l\ge0}r_l^{-1}\int_{|y-x|=r_l} f_\beta(y)\,dS_y .
\]
In particular, for every real \(\alpha\),
\[
 {k^2\over4\pi}\sum_j\int_{\mathbb R^3}
 {|\Im(e^{-i\alpha-ik|y-x|}w_j(y))|\over |y-x|}\,dy
 \ \ge\ |p(x)-\widetilde U_E(x)|.
\]
The right side is one throughout the filled region \(K\).

## proof

Set \(C_t(x)=\sin(t-k|x|)/(4\pi |x|)\). The Fourier sphere formula for the sinc kernel expresses \(H\) in terms of the angular source transform, which agrees for both bodies. The single-layer identity gives
\(\sin(t)\widetilde U_j=M_t-C_t*\mu_j\) throughout space. Use the real Kato inequality for the complete conormals established in Proposition 74,
\(\sum_j|\Re(e^{-i\beta}\mu_j)|\le(\Delta+k^2)f_\beta\).
On every annulus between two successive zeros the absolute kernel solves Helmholtz. Its Newtonian pole has coefficient \(\sin(t)\) and its radial derivative increases by \(k/(2\pi r_l)\) at each zero. Consequently
\[
 (\Delta+k^2)|C_t|=-\sin(t)\delta_0+
 {k\over2\pi}\sum_{l\ge0}{1\over r_l}\,\delta_{\{|x|=r_l\}},
\]
where the sphere distributions use surface area. Convolve the Kato inequality with this nonnegative absolute kernel and take the triangle inequality in each physical identity. The two terms \(\sin(t)f_\beta\) cancel. One can first regularize by a nonnegative spatial mollifier. The wall single layers are continuous, as are the spherical integrals of the compactly supported continuous pressures, so the resulting bound holds at every center.

Take \(\beta=t+\alpha+\pi/2\) and integrate from \(0\) to \(\pi\). At the \(l\)-th sphere the rotated phase differs from \(kr_l+\alpha+\pi/2\) by an integer multiple of \(\pi\). The coarea formula converts the sum on the right to the displayed volume integral with coefficient \(k^2/(2\pi)\). Before taking the absolute real projection, the left-hand field multiplied by \(e^{-it}\) is a constant in \(t\) plus \(-(p-\widetilde U_E)e^{-2it}/(2i)\). Over a full period the integral of its absolute projection is at least \(|p-\widetilde U_E|\), since zero is a median for a sinusoid. Dividing by two proves the result. Also, as \(x=R\theta\) tends to infinity, the freedom to absorb \(kR\) into \(\alpha\) yields \(k^2\sum_j\int|\Im(e^{-i\alpha+ik\theta\cdot y} w_j(y))|\,dy\ge|F(\theta)|\). This estimate uses the comparison fields in their actual fluid chambers.

# Proposition 78. Exponential growth of the shell pressure near the first housing threshold

## statement

In the notation of Propositions 71–76, let \(A\Subset B\) be a strictly nested matched pair in the normalized unit ball, \(Q=B\setminus\bar A\), \(t_1\) the first positive root of \(j_1\), and \(\delta=\kappa^2-t_1^2>0\). For sufficiently small \(\delta\), with absolute positive constants,
\[
 \inf_{\beta}\|\Re(e^{-i\beta}U_A)\|_{L^2(Q)}
 \ge c\exp(c'/\sqrt\delta).
\]
At least two outgoing scattering poles of \(A\), counted with algebraic multiplicity, are within \(C\exp(-c'/\sqrt\delta)\) of the measured frequency \(\kappa\).

## proof

For the real quadrature \(u\) extended by zero off \(Q\), take its approximating ball dipole \(v\) from Proposition 74. That proposition gives finitely many strict sign tests. For one chosen test of sign \(\sigma\) and a sphere point \(x_0\), there is a fixed ball \(B_R(x_0)\), with \(\kappa R<\pi/4\), on whose intersection with the unit ball \(\sigma v\ge c\|u\|_2(1-|x|)\). The signed outer conormal tested with a fixed nonnegative smooth function supported in \(B_{R/4}(x_0)\) has the opposite pressure sign and magnitude at least a fixed positive constant. These choices are uniform in the dipole and phase by compactness, as in Proposition 74. The Dirichlet Hardy estimate and \(\|u-v\|_{H^1}\le C\sqrt\delta\|u\|_2\) give
\[
 |\{x\in B_R(x_0):-\sigma u(x)>0\}|\le C\delta .
\]
The nonnegative truncation \(h=(-\sigma u)_+\) satisfies \((\Delta+\kappa^2)h\ge0\) globally by the weak Dirichlet equation and convex truncation. Thus \(h(x)\le C e^{\kappa b} b^{-3}\int_{B_b(x)}h\), by the subharmonic ball mean of \(e^{\kappa s}h(x)\) in four dimensions. In particular \(\|h\|_\infty\le C\|u\|_2\). For every concentric ball of radius \(r<R\) its interior supremum is bounded by twice its boundary supremum, by applying the maximum principle after division by \(j_0(\kappa|x-x_0|)>1/2\).

Divide the radii from \(R/3\) to \(2R/3\) into \(N\asymp1/\sqrt\delta\) annuli of width \(b\asymp L\sqrt\delta\) for large fixed \(L\). Call an annulus good when the support of positive \(h\) there has volume at most \(c_1 b^3\). The volume estimate bounds the number of bad annuli by \(C\delta/(c_1b^3)\), at most \(N/2\) for large \(L\). At every point on the middle sphere of a good annulus its \(b/3\)-ball lies inside the annulus. The mean bound followed by the radial maximum principle shows that the supremum on its inner ball is at most half that on its outer ball, for sufficiently small fixed \(c_1\). Monotonicity of suprema handles the other annuli. Therefore \(\sup_{B_{R/4}} h\le C e^{-c'/\sqrt\delta}\|u\|_2\). The signed Kato test from Proposition 74 gives \(c\le\int h(\Delta+\kappa^2)\psi\) on this last ball and proves the pressure estimate.

The Schur reduction in Proposition 76 applies to the same two real quadratures. The new lower bound on their smallest real singular value bounds by \(C e^{-c'/\sqrt\delta}\) the coefficients needed for a normalized vector in their real span. The outer conormal functionals remain bounded on admissible unit variational tests. The two almost-null columns therefore have exponentially small errors. The symmetric three-dimensional reduction and contour estimate in Proposition 76 give the asserted pole distances.

# Proposition 79. The number of star-shaped pieces required at the first housing threshold

## statement

In any distinct matched pair within the same normalized housing, take a member \(j\) for which \(G_j\setminus\bar E\) has a nonempty component. If \(\bar D_j\) is the union of \(N\) compact star-shaped sets, each with its own center, then \(N\ge c\delta^{-2/9}\) for small positive \(\delta\). This concerns the inner body in a nested pair and both members of a crossing pair.

## proof

Put \(b=1/\max(1,\|\Re w_j\|_2)\). Propositions 72 and 74 give \(H^1\) error at most \(C\delta^{1/4}\) in a fixed sphere collar between \(b\Re\widetilde U_j\) and the function given by \(b\Re U_0\) outside the ball and a ball dipole inside. Write \(a\cdot\omega\) for the normal derivative of the dipole and \(J(\omega)=b\Re q_0(d\cdot\omega)-a\cdot\omega\) for the jump. The coefficients satisfy \(c\le b+|a|\le C\). Testing the genuine own-fluid equation yields
\[
 \left|\int_{S^2}J\psi\,dS\right|\le C\delta^{1/4}\|\psi\|_{H^1}
\]
for any collar test vanishing on the material. The frequency error is \(O(\delta)\). The analytic functions \(J\) never vanish identically, by the sphere conormal test in Proposition 74. Uniformly for the normalized coefficients and any unit vector \(\ell\), a set of area at least \(c>0\) in \(\{|\omega\cdot\ell|>1/4\}\) satisfies \(|J|>c\), by compactness and continuity.

For each such \(y\) and small \(\epsilon\) with \(\epsilon^{3/2}\ge C_0\delta^{1/4}\), the Newtonian capacity of \(\bar D_j\cap\bar B_{2\epsilon}(y)\) is at least \(c'\epsilon\). Otherwise choose a cutoff \(0\le\eta\le1\), one near that set, with gradient energy below \(2c'\epsilon\). The local \(H^1\) trace into \(L^4(S^2)\) and homogeneous \(L^6\) Sobolev bound give \(\|\eta\|_{L^4(S^2)}\le C\|\nabla\eta\|_2\). A bump \(\phi_\epsilon\) supported in \(B_\epsilon(y)\), equal to one on the half ball, makes \(\psi=\phi_\epsilon(1-\eta)\) an admissible test of \(H^1\) norm at most \(C\sqrt\epsilon\). The integral of \(\eta\) on the sphere patch is at most \(C\epsilon^{3/2}\sqrt{c'\epsilon}\). Uniform Lipschitz control of \(J\) therefore bounds \(|\int J\psi|\) below by \(c''\epsilon^2\). Take \(c'\) small and \(C_0\) large to contradict the preceding trace estimate.

Take the two orthonormal ball dipoles from Proposition 71, with common null axis \(\mathbb R\ell\). Their pointwise Euclidean norm in the ball dominates \(c(1-|x|)\operatorname{dist}(x,\mathbb R\ell)\). A two-frame in \(H^1_0(Q)\) approximates them with total squared \(H^1\) error at most \(C\delta\). For the \(N\) centers \(c_i\) put \(\epsilon=\epsilon_0/\sqrt N\). Some \(y\) in the preceding good region satisfies \(|y-c_i|>8\epsilon\) and \(|\pi_{\ell^\perp}(y+c_i)|>8\epsilon\) for all \(i\), since each excluded set has area \(O(\epsilon^2)\) there. For the second set use the bounded inverse projection Jacobian on each hemisphere with \(|\omega\cdot\ell|>1/4\). For \(x\) in piece \(i\) within \(2\epsilon\) of \(y\), the midpoint \((x+c_i)/2\) is in the material closure, at distance at least \(3\epsilon\) from the null axis and at least \(c\epsilon^2\) from the sphere. The last estimate follows by squaring its norm and subtracting \(|x-c_i|^2/4\). At these midpoints the dipoles have norm at least \(c\epsilon^3\), while the comparison frame vanishes quasi-everywhere. The truncated absolute frame error divided by \(c\epsilon^3\) is a capacity test, giving midpoint capacity at most \(C\delta/\epsilon^6\). Capacity scales linearly under the midpoint homothety. Summing over \(i\) yields the upper bound \(CN\delta/\epsilon^6\) in the same window where the lower bound is \(c'\epsilon\). Hence \(N^{9/2}\ge c/\delta\). If the window scale condition fails, \(N\ge c\delta^{-1/3}\) already.

# Proposition 80. Transparent finite plane-wave sums on a fixed smooth wall

## statement

Let \(S\subset\{v\in\mathbb R^3:|v|=k\}\) be finite and \(W_S\) the space of coefficients \(c\) for which \(\sum_{v\in S}c_v e^{iv\cdot x}\) vanishes on one complete original wall. If \(W_S\ne0\), there is a centrally symmetric three-dimensional polytope \(L\) such that restriction to the atoms in the open normal cone of each of its vertices is injective on \(W_S\). In particular
\[
 \dim W_S\le\lfloor |S|/6\rfloor .
\]
Every nonzero such wave uses at least eight frequencies. If the convex hull of the active frequencies of a subspace is simplicial, its dimension is at most one. A wave whose own support hull is simplicial is a real standing wave times a constant phase, with antipodally symmetric support.

## proof

Comparison with an enclosing sphere at a farthest point gives a wall patch with definite second fundamental form. A nonzero real quadrature of one nonzero transparent wave has nonzero gradient somewhere on this patch. Otherwise extension by zero across a smaller wall patch gives an analytic Helmholtz solution with an open zero set, which contradicts nontriviality. Thus the wall is analytic on a smaller definite patch, with a complexification \(Y\). Let \(b_1,\ldots,b_r\) be a free integral basis for the additive group generated by \(S\). In the Laurent ring \(R=\mathbb C[X_1^{\pm1},\ldots,X_r^{\pm1}]\) evaluate \(X_j=\exp(i b_j\cdot z)\) on \(Y\). The kernel \(I\) is prime and contains a nonzero Laurent polynomial representing the given wave.

Here we use the one-variable functional theorem of James Ax, *On Schanuel's conjectures*, paper_id DOI 10.2307/1970774, theorem_id (SF), no arXiv ID. Its statement in the form used here is that for convergent complex germs \(y_1(t),\ldots,y_r(t)\) vanishing at zero and linearly independent over \(\mathbb Q\), the field \(\mathbb C(y_1,\ldots,y_r,e^{y_1},\ldots,e^{y_r})\) has transcendence degree at least \(r+1\). The one-variable formulation is also stated by Ax in his 1970 ICM report on differential algebraic geometry. To see the hypotheses in this application, cut the definite real patch transversely by a plane whose normal is parallel to no nonzero element of the countable frequency group. The real section is curved, since its normal curvature on the wall is nonzero. Its affine span is consequently the cutting plane. On its analytically parametrized complexification \(z(t)\), the germs \(y_j=i b_j\cdot(z(t)-z(0))\) are rationally independent, since any relation would place the entire section in an additional plane. Their joint transcendence degree is at most two by the affine-plane constraint. Ax's inequality then gives transcendence degree at least \(r-1\) for the exponentials. The kernel on the section has height at most one in \(R\). It contains the nonzero prime \(I\); hence these ideals coincide, and \(I=(P)\) for an irreducible Laurent polynomial.

Conjugating coefficients and inverting the variables preserves \(I\), since the original patch is real. Thus \(P^\sharp=cX^b P\) for some unit \(cX^b\), and the physical convex hull \(L\) of its frequencies is centrally symmetric. If all its frequencies lay in an affine plane, division by one phase would give a nonzero exponential polynomial in at most two projections of \(x\). The definite patch projects onto a relatively open subset of their span, by full rank of its Gauss map. Vanishing there contradicts independence of the distinct exponential frequencies. Thus \(L\) is three-dimensional and has at least six vertices.

For each nonzero transparent \(f\) write its Laurent polynomial \(f=PQ\). Its physical frequency hull equals \(L+\operatorname{Newt}(Q)\), since a generic real linear functional exposes a unique monomial in each factor. For any vertex \(a\) of \(L\), a generic exposing functional produces a frequency \(v=a+b\) at a vertex of the sum, with its unique vertex decomposition. As all frequencies of \(f\) lie on the same origin-centered sphere, the radial direction \(v\) itself uniquely exposes \(v\). It must consequently uniquely expose \(a\) in \(L\). Restriction of coefficients to \(S\cap\operatorname{int}N_L(a)\) is injective. These cones are disjoint, giving the dimension bound.

A generic member of a finite-dimensional transparent subspace uses its entire active spectrum. If the hull \(K\) of this spectrum is simplicial, every summand of \(K\) with positive dimension is homothetic to \(K\) up to translation. Indeed, on each triangular face the summand's oriented edge increments are nonnegative multiples of the three increments of the triangle, allowing zero. Closing the face forces the three ratios to be equal. The connected edge-adjacency graph of faces propagates that ratio to every edge, after which integration along edge paths identifies the summand. Thus \(K\) and \(L\) have the same normal fan. Each cone contains a single active frequency, so the dimension is at most one. The central symmetry of \(K\) is about the origin, since equality of the radii of its opposite vertices makes its center perpendicular to three spanning differences. For a single wave with simplicial hull the conjugate wave has the same support and vanishes on the same wall. The dimension bound on this entire support makes the two proportional, proving the phase assertion.

For six or seven active atoms, \(L\) would have exactly six vertices by central symmetry and the cone argument, and would be an affine octahedron. With six atoms the two normal fans coincide, \(K\) is simplicial, and its spectrum is \(\{\pm v_i:1\le i\le3\}\) for independent \(v_i\). A nonzero real quadrature is a sum of at most three cosines in independent linear coordinates. Every point where it is positive can be joined to infinity in its positive set. Move each active coordinate monotonically to a maximum of its cosine, and then vary a coordinate of smallest amplitude, keeping the other two at their maxima. If one coordinate is inactive vary it freely. Negative points satisfy the same assertion after changing sign. The bounded material contains a nonzero point, giving a contradiction to the complete zero wall.

With seven atoms, the normal fan of \(K\) refines that of \(L\) and splits exactly one of its six quadrangular cones into two. A transverse section is a quadrilateral. Its four sides cannot gain vertices since its neighboring full cones are intact, so the split must use a diagonal. In coordinates of the octahedron write the eight old rays as \((\pm1,\pm1,\pm1)\), with support values \(h_{abc}\) there. Linearity on an old cone means equality of its diagonal sums, or zero mixed difference in its two free signs. Suppose the cone with \(a=+\) is split. The mixed difference in \(b,c\) vanishes at \(a=-\), and the mixed difference in \(a,c\) vanishes at each \(b=\pm\). Hence the triple mixed difference is zero and the mixed difference in \(b,c\) vanishes also at \(a=+\). Its four ray values therefore agree with one linear functional. Linearity on each new cone now makes the entire old cone linear, contradicting a genuine new vertex. This proves the eight-atom minimum.

# Proposition 81. A global count of matched directions for arbitrary complete walls

## statement

Fix a distinct original pair at \(k\). Let \(D_0\) be its set of matched real incidence directions, let \(M=|D_0|\), and put \(s=|D_0\cap(-D_0)|\). For every nonempty true comparison chamber of Dirichlet multiplicity \(N\),
\[
 2M-\lfloor s/6\rfloor\le N,\qquad M\le \lfloor 6N/11\rfloor .
\]
If \(s\le7\), one has \(2M\le N\). In particular if \(N\le3\) there can be at most one matched direction.

## proof

The chamber injection of Lemma 1 applied to the point masses \(\delta_d\), \(d\in D_0\), first gives \(M\le N\). For each, its physical conjugate mode has incident distribution \(C\delta_d-ic_0 C F_{A,d}\) in the same comparison space, in the notation of Proposition 17. Modulo smooth densities these \(2M\) profiles have rank \(2M-s\), by independence of point masses on distinct directions. For each paired \(d\), subtract \(\delta_{-d}\) to obtain its smooth term in the span. These terms have rank \(s-\dim W_S\), with \(S=k(D_0\cap(-D_0))\). Indeed a linear relation among the common radiation columns is, after conjugation, exactly a finite atomic incidence with zero total scattering on \(A\). By Rellich and the boundary condition this is exactly the space in Proposition 80. Adding ranks gives \(2M-\dim W_S\le N\), which yields both estimates. The counting argument allows one prescribed direction to match with a nonzero common scattered field.

# Lemma 82. The size of a source met by paths in a complex zero surface

## statement

Let an analytic complex surface \(X\) in \(\mathbb C^3\) pass through a regular real wall disk. Suppose a path on its regular part leaves the disk and reaches a second real disk in the same surface. Require the complex normal \(N\) to satisfy \(N\cdot N\ne0\) along the path. For a possible real source at \(y\), the incidence equation is \(Q_y(z)=(z-y)\cdot(z-y)=0\). The paths between smaller disks can be varied so that the probability that one path meets the incidence of any point of \(B(y,r)\) is at most \(Cr\), uniformly in the real center \(y\) and small \(r>0\). Both endpoints have bounded positive densities on their real disks.

There is also a one-sided version. If the terminal disk is replaced by a three-real-dimensional smooth part \(S\) of the boundary of the arriving complex surface, the same estimate holds, provided the targets there are nonreal and their limiting tangent planes have nonisotropic complex normals. The terminal points can be chosen with bounded positive density in a small chart of \(S\).

## proof

By a small perturbation keep the path nonreal between its ends. The real locus is locally of real codimension two at a real regular disk; the interior path can avoid it, as well as any proper complex analytic subset. Take a thin family of paths with uniformly bounded speeds. With \(\tau=\min(t,1-t)\), it may be taken to have \(|\Im z|\asymp\tau\) and four-dimensional sampling density at most \(C\tau^{-2}\) at each fixed interior time \(t\). Indeed in real holomorphic endpoint coordinates choose \(z=\varphi(u+i t(v_0+v))\) near \(t=0\), with \(u,v\) sampled in small two-dimensional real disks and \(v_0\ne0\). Use \(1-t\) at the other end. On a compact middle interval take small full four-dimensional coordinate balls about the path. A smooth trivialization of its tangent space interpolates their frames, with the endpoint charts fixed on smaller collars. Uniform chart radii and Jacobian bounds follow by shrinking the parameter disks. In particular only the two imaginary parameters shrink at each real end.

Write \(r\) for the radius of the proposed source ball. A hit with \(\tau\le Lr\) puts the corresponding real path endpoint within \(Cr\) of \(y\). This follows from bounded speed and the exact equality \(|\Re z-y'|=|\Im z|\) at real incidence \(y'\). Its probability is \(O(r^2)\). For the other times take a mesh of size comparable to \(r\). A hit within one mesh step implies at the sample point
\[
 |z-y|\le C\tau,\qquad |\Im z|\ge c\tau,\qquad |Q_y(z)|\le Cr\tau .
\]
This subset of the four-dimensional surface corridor has volume at most \(C\tau^2r^2\). To see this, divide \(z-y\) by \(\tau\). The resulting vector stays bounded and away from zero, and its bilinear square is \(O(r/\tau)\). For large fixed \(L\), a normalized vector this close to the null cone cannot be parallel to a normal from the compact family of nonisotropic normals. Hence \(|d_XQ_y|\ge c\tau\). A bounded number of graph boxes of diameter \(c'\tau\) covers the relevant part of \(B(y,C\tau)\); this uses a finite smooth embedded chart cover of the fixed corridor. On a box containing a relevant point choose one complex coordinate with derivative of \(Q_y\) at least \(c\tau\). Its variation stays below half its initial modulus by uniform second derivative bounds after shrinking the box. Integration of the derivative along segments proves injectivity on the one-coordinate disks, with a lower Lipschitz bound \(c\tau/2\). Thus the area where \(|Q_y|\le Cr\tau\) is at most \(Cr^2\) on each such disk, while the remaining complex coordinate has area \(O(\tau^2)\). This proves the volume estimate. Multiplication by the sampling density gives \(O(r^2)\) per mesh point, and summing \(O(1/r)\) mesh points costs \(O(r)\).

At a nonreal terminal three-dimensional front use a flow box \((t,u)\), \(u\in\mathbb R^3\), filled by trajectories with \(u\) constant and with a bounded four-dimensional Jacobian in both directions. Throughout the last box the real differential of \(Q_y\) on the arriving surface has rank two with both singular values bounded below near its zeros. Indeed \(|\Im z|\ge c>0\) and the tangent normals are nonisotropic; the same estimate at the boundary follows from the one-sided complex tangent jets. The volume of \(|Q_y|\le Cr\) here is \(O(r^2)\), by uniform local submersion charts. For each trajectory which hits the ball incidence, this larger sublevel persists over time of length at least \(cr\), using the bounded speed and one-sided truncation at an endpoint. Fubini's theorem gives \(O(r)\) for the measure of its corresponding \(u\)'s. In adjoining this flow box to the preceding middle corridor, an extra independent fourth parameter may be taken as a bounded small time shift tending to zero at the endpoint. For fixed shift parameter the time coordinate stays strictly increasing, with uniformly bounded inverse Jacobian; in the overlap where the shift has positive width the four-dimensional cross sections may be matched by a smooth trivialization to the interior ones. This proves the one-sided assertion.

The initial real field must also be reached from infinity. Take a smooth embedded curve in the actual connected fluid from a free exterior ray to the wall disk, meeting its wall transversely. Vary it in a thin embedded tube of two-dimensional transverse parameters ending at the real disk points. Real path parameters meeting \(B(y,r)\) have area \(O(r^2)\) since their projection in tube coordinates is locally Lipschitz; the exterior continuation by parallel unobstructed rays has the same estimate. This applies to a wall patch of a second body lying in the first body's exterior as well, using an open physical access tube.

# Proposition 83. Positive linear content of equivalent sources

## statement

For a compact real source support \(K\) write \(\mathcal C_1(K)=\inf\sum_j r_j\) over covers by real balls of radii \(r_j\). Fix any original obstacle wall \(A\). Each of the following conditions yields \(c>0\) such that every compact distributional source of the measured original FF4 satisfies \(\mathcal C_1(K)\ge c\), with arbitrary source locations, phases and order.

1. The measured column is phase-Hermitian, \(CF=e^{i\gamma}F\), where \(Ch(\theta)=\overline{h(-\theta)}\).
2. A real wall patch lies on a complex-irreducible real algebraic hypersurface with a nonisotropic projective point at infinity. Here \(c\) is independent of \(k>0,d\).

The first assertion also holds if, independently of measurement symmetry, the complexification of a real wall disk has a connected regular nonisotropic continuation to an unbounded real sheet that is a graph over the exterior of a disk in a real plane.

## proof

In the first case choose \(\beta\) so \(e^{-i\beta}F\) is \(C\)-real. For \(h=e^{-i\beta}\delta_d\) use the physical time reversal \(\Theta=C(I+ic_0T)\) of Proposition 17. One has \(U_{\Theta h}=\overline{U_h}\) and \(T\Theta h=CTh\). Thus \(h-\Theta h\) has zero scattering. The nontrivial true field \(W=\Im(e^{-i\beta}U)\) is an entire real standing solution of the form \(\sin(kd\cdot x-\beta)+H_g(x)\), with smooth angular density \(g\). It vanishes on the complete wall. On an elliptic real patch take a noncritical point of \(W\) with nonvertical wall projection to \(d^\perp\); existence follows by unique continuation and the Gauss map. Let \(X\) be the irreducible analytic component of the entire zero surface containing that disk.

For \(|\Im b|<1,\ b\perp d,\ z=b+\lambda d\), both atoms dominate the regular term as \(|\Im\lambda|\) tends to infinity in their respective halves. This follows by dominated convergence after division by the growing atom. Within the remaining bounded imaginary strip the regular term tends uniformly to zero as \(|\Re b|+|\Re\lambda|\to\infty\), by approximation by spherical harmonics and compactness of the imaginary translation weights in \(L^1\). Take a rectangle in \(\lambda\) with high horizontal edges and distant vertical edges at real extrema of the sine enclosing the wall disk. No root meets the rectangle boundary for any \(b\) in that transverse tube. The portion of \(X\) inside the rectangle projects properly with finite fibers. The projection is open by local Weierstrass preparation on each root germ, and closed by properness. It consequently reaches every real \(b\). At large real \(b\) there is precisely one simple real root near each sine zero in the rectangle, by Rouché and conjugation. The connected real graph of the root belonging to \(X\) then stays in \(X\) over this entire unbounded region. The connected regular locus of \(X\) admits a path between its two real disks avoiding \(N\cdot N=0\), a proper analytic subset since the normals at both ends are nonzero real directions.

Apply Lemma 82. Continue each terminal base point \(b_1\) on its real sheet along \(b_1+se,\ s\ge0\), where a fixed outward \(e\) keeps the ray in the exterior base region. Its chance of meeting \(B(y,r)\) is \(O(r)\) uniformly in \(y\) because the coordinate of \(b_1\) perpendicular to \(e\) in the base remains constant and has bounded one-dimensional density. A cover with sufficiently small \(\sum_j r_j\) leaves an entire path from the physical exterior to this real infinity avoiding every source incidence. Near its real starting point the coefficient-one plane plus the source's outgoing potential vanishes on the wall by Rellich and continuation through the actual fluid port. Restricting to \(X\) gives the zero holomorphic germ. Along the compact path one can continue all source roots simultaneously, holomorphically in the target and smoothly in the real source near \(K\). On the terminal real tail, their signs, possibly different on different parts of \(K\), are fixed. The two compact sign sets admit a fixed smooth separating partition. Every fixed source derivative of either signed spherical kernel is \(O(1/|x|)\) there. This contradicts the unit modulus of the plane. The same argument proves the stated geometric version.

In the second case intersect the projective surface with a general plane through the chosen nonisotropic point and take a normalized affine-regular branch there. No infinity component or singular curve of the surface need be included in the chosen generic plane. The resulting meromorphic \(z(t)\) satisfies \(z(t)\sim t^{-m}v_*\), with \(v_*\cdot v_*\ne0\). This is the end used in references 167–168. Choose a meromorphic \(w=\sqrt{z\cdot z}\). On a fixed sector at large \(w\), inverse Puiseux expansion gives \(z(w)=wv+O(|w|^{1-\alpha})\), \(z'(w)=v+O(|w|^{-\alpha})\), \(z''(w)=O(|w|^{-1-\alpha})\), with \(v\cdot v=1,\ \alpha>0\). Restrict \(\arg w\) to a closed interval strictly in \((0,\pi)\).

Set \(R=|w|\). At a near collision \(|Q_y(z(w))|\le C\epsilon R\), with \(\epsilon\) small and \(R\) large, the real length \(|y|\) is comparable to \(R\). There \(|\partial_w Q_y|\ge cR\). Otherwise a normalized limit with \(w/R=e^{i\phi}\), \(y/R=Y\in\mathbb R^3\) gives \((e^{i\phi}v-Y)^2=0\) and \(e^{i\phi}=v\cdot Y\). Hence \(e^{2i\phi}=Y\cdot Y\ge0\), which would force \(e^{i\phi}\) real. After rescaling \(w\) by \(|y|\), the possible positions occupy a fixed annular sector. The rescaled function \(Q_y(z(|y|s))/|y|^2\) has bounded second derivative and derivative bounded below at all relevant \(s\). Cover by a fixed number of sufficiently small convex disks. In each disk containing a near collision, the derivative stays within half its nonzero initial magnitude. Thus the possible arguments of rays on the end which meet the incidence of \(B(y,\epsilon)\) have total length at most \(C\epsilon/\max(R_0,|y|)\), where \(R_0\) is the fixed start scale. This also controls arbitrarily distant sources.

Choose the endpoint \(w_1\) in a small complex disk about a point of that sector, with bounded area and angular densities. Follow its outward ray in \(w\). In a small terminal chart of the complex surface use the coordinates \((w,h)\) with this end given by \(h=0\). For all relevant real \(y\) the derivative in \(w\) of \(Q_y\) stays bounded below at near collisions for small \(h\). Use \(w_1\) as the freely varying complex coordinate and \(h=(1-t)(v_0+v')\) near the terminal time. At each mesh time and every such \(h\), the near-collision probability in \(w\) is \(O(\epsilon^2)\). Summing the \(O(1/\epsilon)\) mesh points costs \(O(\epsilon)\). In the preceding corridor use Lemma 82 connecting the real disk to this chart, avoiding normal isotropy on its regular part; the \(w\)-derivative controls the final chart even if the particular curve end lies in the isotropy locus. Together with the estimated infinite rays and the real access port, this again produces a coherent path for any cover of sufficiently small total radii.

At large \(w(t)\) the entire punctured Puiseux end clears the fixed compact support. After continuation the two sign parts give the exact identity
\[
 e^{ikd\cdot z(t)}+w(t)^{-1}e^{ikw(t)}A_+(t)+w(t)^{-1}e^{-ikw(t)}A_-(t)=0.
\]
The \(A_\pm\) are holomorphic at zero: for bounded \(y\) the canonical root is \(w-(z/w)\cdot y+O(1/w)\), and after factoring the displayed exponent and reciprocal radius all needed source derivatives are holomorphic there. Group equal Laurent polar parts of the three phases. Distinct such exponentials are independent over meromorphic germs, as a ray avoiding the finitely many ties of leading real parts separates every pair by more than any power of \(|t|\). The incident group has nonzero limiting coefficient because the other terms carry \(1/w\). This proves the contradiction. Neither the corridor nor the allowable linear content depends on \(k,d\) in the algebraic case.

# Proposition 84. Incidence and continuation on an actual grazing front

## statement

Let \(S\) be a sufficiently small, relatively compact regular three-dimensional chart of the physical front in Proposition 43. The three-dimensional measure of those points at which the two arriving germs have no joint ambient holomorphic extension is at most \(C_S\mathcal C_1(K)\) for every compact source support \(K\) carrying the measured column.

Independently of the arriving sheets, for every real compact \(L\) the portion of this chart whose characteristic circle hits \(L\) has measure at most \(C_S\inf\sum_j r_j^{3/2}\), over ball covers of \(L\).

## proof

For the first inequality follow the true nonisotropic smooth complex zero surface from its real cap to the one-sided collar of \(S\). It lies on the specified arriving cover, so a narrow tube of paths has the same physical continuation. Apply the three-dimensional terminal version of Lemma 82. Except for endpoints of measure at most \(C\sum_j r_j\), some path from the original open real patch avoids all characteristic roots from the given covering balls. Both the outgoing integral of the equivalent source and its conjugate incoming integral are then holomorphic in an ambient neighborhood of the terminal target. Their transported signs are fixed from the physical exterior along this very path, so they agree with the arriving physical germs on the open source-free side. Infimize over the covers. This argument allows the uncorrected principal integrals on opposite sides of a genuine fold to disagree.

For the incidence bound fix a real \(y\) in the bounded incidence range. The coordinate \(f=Q_y|_X\) has nonzero differential up to the front at each of its zeros by the nonisotropic normal. Its real rank on \(S\) is at least one. Rank two gives \(O(r^2)\) measure for \(|f|\le Cr\) by submersion coordinates. At a rank-one point rotate \(f\) to a complex coordinate \(\zeta\) and choose another coordinate \(w\) in the arriving two-dimensional surface. The front is \(\Re\zeta=h(w,\Im\zeta)\) with \(h_w=0\) at the chosen point. Smooth one-sided coordinates suffice. The Levi form on the complex tangent line is nonzero. Explicitly, at a true source write \(z=y_1+\lambda(\nu+i\tau)\), \(\sigma=\nu\times\tau\), \(c=\Re(1/\lambda)-{\rm II}(\sigma,\sigma)>0\). The contact form \(\alpha=\tau\cdot dy_1\) has differential on a tangent pair \(V,iV\) equal to \(-|\sigma\cdot V/\lambda|^2/c\). Indeed writing \(dy_1=b\sigma\) there gives \(b=\Re(\sigma\cdot V/\lambda)/c\), with angle derivative \(\Im(\sigma\cdot V/\lambda)-b\Im(1/\lambda)\). Substitution in \(d\alpha\) gives the formula. Its numerator is nonzero since the radial null direction is excluded at a simple root. Thus \(h_{w\bar w}\ne0\), making one fixed real second derivative in \(w\) bounded away from zero in a smaller chart. This persists uniformly for \(y\) nearby. On each line in that direction the length where \(|h|\le Cr\) is \(O(\sqrt r)\) by one-variable strict curvature. The other real \(w\) coordinate ranges over a bounded interval, and \(|\Im\zeta|\le Cr\) costs \(O(r)\). A compact cover proves \(O(r^{3/2})\) uniformly in \(y\). A ball hit implies the corresponding sublevel of \(Q_y\), giving the claim. At a true anchor \(y_0\) its entire angular fiber has \(Q_{y_0}=0\); source-coordinate widths \(cr\) along \(\tau\) and \(c\sqrt r\) along \(\sigma\) stay in this sublevel by \(w_1\cdot dF=i\tau\cdot dy_1\) and Taylor's formula. Thus actual ordinary anchor sublevels attain the \(r^{3/2}\) scale. Terminal incidences alone give no control of earlier sheet crossings.

# Lemma 85. Analytic continuation at one ordinary physical contact

## statement

In the single-contact case of Proposition 43, suppose the arriving regular common zero hypersurface has a holomorphic extension through the contact. Write \(N\) for its complex normal at the contact and \(w\) for the true source covector. If \(N\cdot N\ne0\) and \(N\cdot w\ne0\), both arriving physical fields have holomorphic extensions to an ambient neighborhood.

## proof

Translate the contact to the origin. The unique nondegenerate contact, strict clearance of the remaining circle, and the implicit function theorem give a smooth defining function \(h\) of the physical clear side with \(dh(0)=\Re(w\cdot dz)\) up to positive scaling. Here \(w\cdot w=0\). The fields are holomorphic on this side with smooth one-sided ambient jets by references 45–48. All signs refer to the lifts reached from the real exterior.

Take \(e_3=N/\sqrt{N\cdot N}\), write \(a=w\cdot e_3\), and put \(e_1=(w-ae_3)/(ia)\). Complete these to a complex orthonormal frame. A common unit scalar on this frame gives vectors \(E_j\) with \(w\cdot E_3=|a|\), \(w\cdot E_1=i|a|\), \(w\cdot E_2=0\). The complex wall has a graph \(E_1v_1+E_2v_2+E_3f(v)\), where \(f(0)=df(0)=0\). Put
\[
 v_1=s_1-iM(s_1^2+s_2^2),\qquad v_2=s_2,\qquad
 z=E_1v_1+E_2v_2+E_3(f(v)+b).
\]
For \(s_1,s_2,b\) real and \(b\ge0\), a sufficiently large fixed \(M\) followed by a sufficiently small half-ball gives \(h(z)\ge c(|s|^2+b)\). The displayed quadratic shift supplies \(M|a||s|^2\). The face \(b=0\) belongs to the arriving wall, and the half-ball interior lies in the actual physical clear side.

The restriction of each field satisfies an elliptic analytic equation with homogeneous Dirichlet data on the flat face. The complexified coordinate change is biholomorphic. At zero its principal part is a nonzero scalar times the real Laplacian, so the scalar-normalized operator satisfies the local Dirichlet estimate on a small half-ball. Indeed, lift the trace from \(H^{3/2}\) to \(H^2\). Odd reflection and the Fourier estimate for the Laplacian bound the homogeneous-trace \(H^2\) norm by the equation and a lower norm. The varying principal part is an arbitrarily small perturbation and the first-order terms are absorbed by interpolation. Localized cutoffs give the corresponding interior-collar terms.

The analytic estimate used here is as follows. In a real half-ball, an elliptic linear equation with analytic coefficients and analytic boundary operators satisfying the local Sobolev boundary estimate of Section 2 has local analytic regularity up to the flat face for a smooth solution with analytic forcing and analytic boundary values. Only scalar, second-order homogeneous Dirichlet data are needed here. The proof iterates the localized estimate for tangential derivatives, uses the equation for the highest normal derivative and then takes Sobolev bounds to get convergent Taylor series. The source is M. K. Venkatesha Murthy, *A remark on the regularity at the boundary for solutions of elliptic equations* (1961), paper_id NUMDAM ASNSP_1961_3_15_4_355_0, theorem_id Section 2 main theorem, pp. 359–360, arXiv id inapplicable. The half-ball estimate above checks admissibility in this application. The resulting convergent real Taylor series complexifies and agrees with the incoming germ on the adjacent totally real open slice. This proves ambient extension of each true field.

# Proposition 86. Analytic phase combinations at an ordinary single contact

## statement

Under the regular single-contact assumptions of Lemma 85, an ambient convergent analytic equation, nonzero as a germ, for the arriving one-sided wall already gives the holomorphic wall extension required there. The space of constant combinations of the two physical phases that extend analytically at the contact has complex dimension zero or two.

## proof

Choose a generic projection in which the arriving wall is a smooth one-sided graph \(v=g(s)\) over a complex two-dimensional base with interior cone at the endpoint. It is holomorphic on the reached side. Weierstrass preparation of the assumed equation gives a monic polynomial \(P(s,v)\) with convergent coefficients and \(P(s,g)=0\). The smooth endpoint jet is a formal holomorphic root by differentiation from the interior. Take the product of the distinct irreducible factors of \(P\) and select a factor containing the formal root. Its discriminant is nonzero as a germ.

Choose a small complex ball of directions \(u\) where the initial homogeneous term of the discriminant stays away from zero. The roots of \(P(tu,v)\) stay uniformly bounded. On a common finite cyclic cover of \(0<|t|<r\), the distinct roots of the selected factor are single-valued holomorphic and extend at zero by boundedness. One of their Puiseux series is the formal root evaluated along \(tu\). It has only integer powers. Cauchy estimates give \(|g_j(u)|\le C(2/r)^j\) for the homogeneous degree-\(j\) coefficients on this ball of directions. Apply the one-variable Cauchy bound to the highest coefficient of \(g_j(u_0+\varepsilon t w)\), uniformly for \(|w|\le1\), to obtain \(|g_j(w)|\le C(2/(\varepsilon r))^j\). The formal root thus defines an analytic graph. On generic rays inside the physical cone the discriminant of the full squarefree product bounds the distance between distinct roots below by \(ct^M\), uniformly on a smaller set of directions. Flat agreement between the analytic root and the actual one-sided graph forces equality there. Holomorphic identity identifies the arriving wall with that root. Apply Lemma 85.

A constant combination \(aU^++bU^-\) that vanishes identically would give \(a e^{ikd\cdot x}+b e^{-ikd\cdot x}=O(|x|^{-1})\) on real exterior rays, forcing \(a=b=0\). Every nonzero extended combination therefore gives the required convergent equation. At points with nonconstant wall conormal ratio of nonzero tangential differential, the same argument applies to a nonconstant holomorphic function of the two field values after subtracting its value at zero. Indeed \(U^-=R U^+\) by regular one-sided graph division, and \(dU^+\wedge dR\ne0\) near the point, so the map of field values has rank two on an interior open set. No nonconstant observable is thereby guaranteed to extend.

# Lemma 87. An angular norm for the full outgoing expansion

## statement

Let \(Q(z)=z\cdot z\), \(u=(a,b)\in S^3\), \(v=(-\bar b,\bar a)\), and \(V(u)=(a^2-b^2,i(a^2+b^2),2ab)\). Write \(h_\ell(u)=H_\ell(V(u))\) for the binary form associated with a homogeneous harmonic polynomial \(H_\ell\) of degree \(\ell\). For every \(j\), the map
\[
 A_jh_\ell=(-1)^j{\ell\choose j}
 h_\ell[u^{\,2\ell-2j},v^{\,2j}]
\]
has norm at most one on the orthogonal sum of these columns in \(L^2(S^3)\), with output zero when \(j>\ell\). Brackets denote symmetric polarization. In particular a bounded multiplier depending on the frame can be applied after this map.

## proof

One has \(Q(V)=0\), \(V\cdot\bar V=2\), \(V(v)=-\bar V(u)\), and \(V(x)\cdot V(u)=-2\det(x,u)^2\). Testing the null powers \((V(x)\cdot z)^\ell\) and polarizing gives the exact expansion \(H_\ell(V+e\bar V)=\sum_{j=0}^\ell e^j A_jh_\ell\). These powers span, since their binary restrictions span the binary forms by Vandermonde interpolation and harmonic restriction to the null cone is injective. For the latter assertion, divisibility of a harmonic polynomial by \(Q\) and application of the Laplacian imply repeated divisibility until the polynomial vanishes.

Identify \(S^3\) with the spin frames \((u,v)\) of \(SU(2)\) with probability Haar measure. A normalized degree-\(2\ell\) symmetric tensor basis has the coefficient \(\binom{2\ell}{2j}^{1/2}h_\ell[u^{2\ell-2j},v^{2j}]\) in the indicated column. Distinct irreducible degrees are orthogonal and the columns in a fixed degree have equal norm for fixed coefficient vector. Indeed group averaging gives an intertwiner, hence a scalar in each irreducible block, fixed by its trace, and gives zero for inequivalent degrees. Irreducibility follows from the distinct diagonal weights and the raising and lowering operators linking adjacent monomials. The assertion follows from \(\binom{\ell}{j}^2\le\binom{2\ell}{2j}\).

For the application, write the genuine outgoing spherical expansion centered at the origin on \(r^2=Q(z)\) as
\[
 r s(z)=\sum_{\ell\ge0} Z_\ell(kr)\,H_\ell(z/Q(z)),\qquad
 Z_\ell(w)= i w^{\ell+1}h_\ell^{(1)}(w)/(2\ell-1)!! .
\]
Here \(Z_\ell(0)=1\). Its normalized finite outgoing polynomial times \(e^{iw}\) gives \(|Z_\ell(w)|\le e^{2|w|}\) since the absolute coefficient of its degree \(j\) is \(2^j(\ell)_j/((2\ell)_j j!)\le1/j!\), using falling factorials. For large \(\ell\) the Taylor coefficients at zero satisfy \(|[w^n]Z_\ell|\le C(C/\sqrt\ell)^n\). One direct verification uses the radial equation \(Z''-2\ell Z'/w+Z=0\). The even coefficients through degree \(2\ell\) are obtained from \(c_n=c_{n-2}/[n(2\ell+1-n)]\), and the odd coefficients below \(2\ell+1\) vanish. For \(2\le n\le2\ell\) the denominator is at least \(2\ell\). For \(n\ge2\ell+1\), Cauchy's estimate with \(|Z_\ell(w)|\le e^{2|w|}\) gives \(|c_n|\le(2e/n)^n\). Together these estimates give the stated bound.

# Proposition 88. A geometric source exclusion at an algebraic wall patch

## statement

Let a physical wall contain a regular real disk of an irreducible real algebraic hypersurface \(X=\{P=0\}\). If \(P(c)\ne0\) and \(X\) is not a sphere centered at \(c\), there exists \(\epsilon>0\), depending only on this geometry and \(c\), such that no compact equivalent source for the prescribed column at any \(k,d\) is supported in \(B(c,\epsilon)\). If \(P(c)=0\) and \(X\) has an immersed regular real-analytic two-dimensional branch through \(c\), the same exclusion holds. Thus if all real points of a nonspherical \(X\) in the material convex hull satisfy the branch condition, the diameter of the convex scattering support has a positive lower bound independent of \(k,d\).

## proof

Translate \(c\) to zero, retaining the constant incident phase. The fixed-ball reduction in references 169–170 has the following scope. For a regular real algebraic physical patch, unless a geometric source ball is already excluded, its defining polynomial can be chosen in the form
\[
 P=Q^m+\sum_{j+h<m}Q^jH_{jh}, \qquad \deg H_{jh}=h,\quad \Delta H_{jh}=0 ,
\]
and \(Q\) restricts to a rational square on \(X\). The references give the algebraic-end and radial-lift proof for a compact source in a sufficiently small ball, with the radius fixed before the incidence. Use the irreducible component of the finite radial normalization \(r^2=Q\) over \(X\) reached from the positive real patch. This retains the actual radial sign wherever the root is continued.

On each spin frame of Lemma 87 put \(R>0,\ t=(4R)^{-1},\ z=sV+t\bar V\). Then \(Q=s/R\) and \(z/Q=R(V+(t/s)\bar V)\). The polynomial in \(s\) has degree \(m\) with leading coefficient \(R^{-m}\) and constant \(P(t\bar V)\). Since \(P(0)\ne0\), for \(R\) above a fixed \(R_1\) all roots satisfy \(|s|\ge c_0>0\). Their product has modulus at most \(CR^m\). At least one has \(|s|\le C_1R\), so \(|r|\le C_2\), \(|t/s|\le C_3/R\) there, uniformly on every angular frame.

We first justify use of the true trace at arbitrarily large \(R\) starting with sources in just one ball. In an initial compact interval about \(R_1\), the union of all lifted roots is compact and disjoint from \(Q=0\). A finite set of relatively compact connected charts and connecting paths in the radial normalization away from \(Q=0\) joins it to the real disk. The complement of a proper analytic divisor in the irreducible regular locus is connected, and points on the finite normalization are approached in connected local charts. Shrink the source ball until for every source point \(y\) all these paths carry the root
\[
 r\left(1+\frac{-2z\cdot y+Q(y)}{Q(z)}\right)^{1/2}
\]
with the near-one square root. Shrink once more for a real own-fluid path from infinity to the disk. The roots then transport the true zero identity throughout the initial family. A physical source in \(B(0,\epsilon)\) gives an initial angular coefficient radius at least \(c/\epsilon\), independently of \(k,d\). Indeed the outgoing expansion on any larger real sphere and \(Z_\ell(kb)\to1\) at each fixed radius \(b> \epsilon\) bound its harmonic coefficients by \(C_b b^\ell\) on the real sphere. Polarization from the real sphere to the complex null unit vectors costs at most an absolute exponential in \(\ell\) times a polynomial. Choose \(\epsilon\) geometrically so the coherent radius exceeds \(2R_1\).

Let \(R_*\) be the convergence radius of \(\sum R^{2\ell}\|h_\ell\|_2^2\) in the variable \(R\). Suppose \(R_*<\infty\). For each compact subinterval below \(R_*\), Lemma 87 gives normal convergence of the spherical series at all roots. For example each binomial-weighted polarized coefficient in degree \(\ell\) is bounded by \(\sqrt{2\ell+1}\|h_\ell\|_2\) by its matrix coefficient norm. The factors \((t/s)^j\) have a fixed geometric bound there. Finite algebraic continuation from the initial roots therefore preserves their identities. Exceptional isolated branch values are filled by continuity or by going around them.

At \(R_*\) choose, for each frame, a circle of radius in \([C_4R_*,2C_4R_*]\) a uniform positive distance from every root modulus, enclosing at least one root, with \(C_4>C_1\). A finite list of radii suffices. Hold the measurable choice fixed in a common complex \(R\) disk about \(R_*\), shrinking the disk by uniform continuity of the roots. Normalized sums over the enclosed roots on the physical radial normalization are holomorphic in \(R\), counting multiplicities. Permutations leave them invariant and boundedness removes isolated branch points. A null set of exceptional frames can be omitted in \(L^2\). The bounds \(|r|\le C\), \(|t/s|\le C/R_*\) hold throughout. Cauchy's integral formula gives holomorphic dependence also for the resulting bounded frame multipliers. In particular take the average of \((kr)^n(t/s)^j\). Applied after \(A_j\) and the degreewise diagonal \([w^n]Z_\ell\), these multipliers express the full high-degree trace as \(I+E(R)\) on the coherent subspace of degrees \(\ell\ge L\). The term \(n=j=0\) is \(I\). Geometric summation in \(n,j\) using Lemma 87 gives \(\|E\|\le C(k/\sqrt L+1/R_*)<1/2\) by first fixing a sufficiently large geometric \(R_1\), then \(L\) for the actual \(k\). The bounds and series apply on a smaller disk.

The average of the right side \(-r p(z)\) and the finite low-degree trace are holomorphic \(L^2\)-valued functions of \(R\). Subtract the latter and orthogonally project onto the coherent high-degree subspace. The projected \(I+E(R)\) is invertible on that subspace by a locally uniform Neumann series. Its holomorphic solution agrees for real \(R<R_*\) nearby with \(\sum_{\ell\ge L}R^\ell h_\ell\). Each degree projection therefore continues as exactly \(R^\ell h_\ell\). At a real point just above \(R_*\) this implies square summability, a contradiction.

We now have entire convergence. At each large real \(R\) select one true root with \(c_0\le|s|\le C_1R\). The same high-degree estimate bounds the coherent norm of \(\sum R^\ell h_\ell\) by the \(L^2\) norm of the actual incident trace plus a fixed-degree polynomial error. Hence \(\|\sum R^\ell h_\ell\|_2\le \exp(CR)\). Taking \(2R\) and the degree projections shows \(\sum R^\ell\sup|h_\ell|\le\exp(C'R)\).

If \(P\) has a nonradial term, choose a homogeneous degree having one and take the smallest power \(j\) of \(Q\) present at that degree. At generic \(V\) its monomial \(s^{j+h}t^j\) has nonzero coefficient, with \(h>0\); terms with larger \(j\) at the same degree cannot cancel it. Thus a coefficient of \(s^q\) has order less than \(q\) in \(t\), for some \(q<m\). Vieta with leading coefficient \((4t)^m\) forces a root \(s\sim a t^{-\beta}\), \(\beta>1\), on a Puiseux branch. Choose \(d\cdot V\ne0\) and a ray of \(t\) with \(-\Im(k s d\cdot V)\ge c|s|\). Rotating \(V\) by a unit scalar restores real \(R=1/(4|t|)\) in the coefficient estimate. Since \(R=o(|s|)\), \(|r|=o(|s|)\), and \(|t/s|=o(1)\), the outgoing expansion is bounded by \(\exp(CR+2k|r|)=\exp(o(|s|))\). The required \(-r p(z)\) grows at least as \(\exp(c'|s|)\). This contradiction leaves only a radial irreducible hypersurface, necessarily a centered sphere if it has a real regular wall disk.

Finally let \(P(c)=0\) and pull the rational square root of \(Q_c\) back to an immersed real-analytic branch through \(c\), complexified on a regular parameter disk. It is meromorphic there and integral over the regular local ring, hence holomorphic. The quadratic part of \(Q_c\) in two real tangent parameters has rank two, while the square of a holomorphic germ vanishing at zero has a quadratic part of rank at most one. The rational-square fixed-ball obstruction applies. For the diameter assertion cover the material convex hull by finitely many balls \(B(c_i,\epsilon_i/4)\) obtained above. A smaller-than-\(\min_i\epsilon_i/4\) convex scattering support, contained in this hull, would lie in one of the forbidden balls with a positive margin. The equivalent source in every neighborhood of that support would then violate the exclusion. The argument imposes no algebraicity assumption away from the one actual patch.


# Lemma 89. Growth on the Kelvin meridians through a singular center

## statement

Use the notation of Lemma 87 and Proposition 88, with \(P(0)=0\). Assume that the first nonzero homogeneous part \(P_q\) is not identically zero on any real plane. For a nonspherical wall patch set
\[
 \beta=\max_{H_{jh}\ne0}\frac{m-j}{m-j-h}>1.
\]
A point source core forces the coherent coefficients to have growth bounded above and below by \(\exp(CR^\beta)\) and \(\exp(cR^\beta)\), respectively, in the norm \(\sum_\ell R^\ell\sup|h_\ell|\). Failure of an all-radius consequence below excludes every compact equivalent source in one sufficiently small ball, chosen before \(k,d\).

## proof

At \(s=ta\), the coefficients of \(t^{-q}P(t(aV+\bar V))\) converge to those of \(P_q(aV+\bar V)\), a nonzero polynomial at every unit frame. Their largest modulus is uniformly bounded above and below. For a polynomial of bounded degree the quantity given by its leading coefficient in modulus times the product of \(\max(1,|\text{root}|)\) is comparable to its largest coefficient. The upper bound follows from the circular logarithmic mean and the coefficient-sum bound, and the reverse bound follows by expanding the factors. Returning to \(s\), the product of \(\max(|s_i|,t)\) is comparable to \(t^{q-m}\). Since \(q\le2m-2\), the maximum of \(|s_i|/t\) tends uniformly to infinity. On the other hand expansion of the lower terms \(Q^j H_{jh}\) and balance against \((4t)^m s^m\) bound all roots by \(Ct^{-\beta}\). A monomial of \(s\)-degree \(j+n\), \(0\le n\le h\), has a coefficient of order at least \(j+h-n\) in \(t\). Its possible growth exponent is at most \((m-j)/(m-j-h)\).

For the fixed-ball statement, the whole convergence region is needed when the largest root changes with the frame or scale. For \(\zeta\in\mathbb C^3\) write \(\zeta=A V(u)+B\bar V(u)\), \(|A|\ge|B|\), by rotating its scalar phase so that its real and imaginary parts are orthogonal and the real part is the longer one. Then
\[
 \Lambda(\zeta)=\max(|A|,|B|)
 =\tfrac12\sqrt{|\zeta|^2+\sqrt{|\zeta|^4-|Q(\zeta)|^2}} .
\]
Every degree-\(\ell\) harmonic value is bounded by \((\ell+1)\sqrt{2\ell+1}\|h_\ell\|_2\Lambda^\ell\), from the column formula in Lemma 87. The series is normally convergent on compact subsets of \(r\ne0,\ \Lambda(z/Q)<R_*\) on the oriented radial normalization, where \(R_*\) is its coherent radius.

On the regular locus \(Y\) of the irreducible oriented algebraic lift, with \(r=0\) removed, the function \(h=\Lambda(z/Q)\) is continuous semialgebraic, and \(Y\) is path connected. Every sufficiently large open sublevel of \(h\) is path connected. Indeed decompose its graph cylindrically with \(h\) as first coordinate. The result used here says that for any finite real polynomial family and a prescribed coordinate order there is a finite cylindrical decomposition adapted to the signs of all these polynomials. Its cells at each successive stage are graphs of continuous semialgebraic functions or the bands between them over earlier cells. Each cell is semialgebraically homeomorphic to an open cube of its dimension. The inductive homeomorphism for a band retains the earlier coordinates and adds its normalized interval coordinate; a graph adds no free parameter. The source is M. Coste, *An Introduction to Semialgebraic Geometry*, paper_id arXiv:2611.31550, theorem_id Theorem 2.20 and Proposition 2.15, arXiv id 2611.31550, Section 2.3. Its proof projects the coefficients and subresultants, uses constancy of real-root counts and multiplicities on connected base cells, and lifts by the ordered roots. The graph here is given by real polynomial sign conditions in the real and imaginary coordinates, with the nonnegative square roots uniquely specified. A graph cell with interval base is a product of that interval and an open cube, preserving \(h\). Mark one point in each of the finitely many cells and connect those points and the initial disk by finitely many compact paths in \(Y\). Above the maximum of their heights, every point below a level joins its cell's marked point while keeping the first coordinate between its two endpoint heights. The fixed connecting paths stay below the level. This proves the sublevel assertion without a properness hypothesis at the deleted divisor.

Choose the initial source ball so that \(R_*\) exceeds this geometric threshold and a fixed large \(R_1\). The convergent multipole series has the true oriented zero trace on the initial real wall disk by the physical own-fluid path as in Proposition 88. The identity theorem extends it throughout the connected convergence sublevel. For an escaping root with \(|s/t|>1\), its two coherent radii are \(R\) and \(1/(4|s|)\), so \(h=R\) exactly. Thus at any putative finite \(R_*\) the maximal outer cluster just below \(R_*\) carries the genuine identity. Choose its lower contour in a uniform gap in root moduli with all retained \(|s/t|\) large (the maximum-modulus estimate above is uniform); the root count is bounded. At the fixed terminal scale \(|r|\) is bounded there. The normalized holomorphic cluster traces, the high-degree cutoff chosen after \(k,R_*\), the projected Neumann inverse, and the degree projections give continuation across \(R_*\) as in Proposition 88. Consequently the coherent radius is infinite.

Let \(t=(4R)^{-1}\). On the maximum-modulus roots \(|r|\le Ct^{(1-\beta)/2}\). Using the high-degree estimate in Lemma 87 at degrees \(\ell\ge K R^{\beta-1}\) gives arbitrarily small relative error for large \(K\) and \(R\). The lower degrees contribute at most \(\exp(O(R^{\beta-1}\log R+R^{(\beta-1)/2}))\). This bounds the coherent angular norm above by \(\exp(CR^\beta)\). Degree projection at \(2R\) gives the claimed supremum norm bound. For generic \(V\), rescaling \(s=t^{-\beta}w\) gives the limiting monic polynomial
\[
 w^m+\sum_{(j,h)\in E}4^{j-m}H_{jh}(V)w^{j+h},
 \qquad E=\{(j,h):(m-j)/(m-j-h)=\beta\}.
\]
Its nonleading coefficients do not all vanish. A term of lower \(j\) contributing to the same monomial \(s^{j+h}t^j\) would have a larger maximum slope and is absent. Some fast branch therefore has \(w\to a\ne0\). Choose a phase of \(t\) with \(-\Im(k s\,d\cdot V)\ge c|s|\). The full trace at this root and the normalized Hankel bound give the lower estimate, since \(|r|=o(|s|)\).

# Proposition 90. Uniqueness of the escaping algebraic root

## statement

Under the all-radius and tangent assumptions of Lemma 89, a generic meridian \(z=sV+tW\), with \(V,W\) null and \(V\cdot W=2\), has exactly one root of the irreducible wall equation with \(|s/t|\to\infty\) as \(t\to0\). Two actual algebraic wall patches with those assumptions and the same physical point core must belong to the same irreducible algebraic hypersurface. For one such nonspherical hypersurface \(m\) is odd, \(q=m-1\), and \(H_{0,m-1}(V(u))\) is a polynomial square up to constant.

## proof

Let \(j_0\) be the smallest \(j\) occurring in \(P_q\). At generic \(V\), \(P_q(aV+W)\) has degree \(q-j_0\). Thus \(n=m-q+j_0\) of the \(s/t\) roots escape. On a compact neighborhood of a generic projective spin direction this count is uniform by a root-separating circle in \(a=s/t\). The \(n\) rescaled roots \(t^\beta s\) have the nonzero roots of Lemma 89's limiting equation as their nonzero limits, with zero included for each slower escaping root. Their products with \(d\cdot V\) form a multiset \(B(u)\). Under \(u\mapsto \lambda u\) it scales by \(\lambda^{2\beta}\), with a local phase determination and root permutations understood.

For \(L\in SL_2(\mathbb C)\) use \(V'=V(Lu), W'=-V(Lv)\) and \(h_\ell(Lu)\) throughout Lemma 87. The bilinear form and the degreewise harmonic maps are preserved. For these fixed transformed frames the uniform maximum-root estimate of Lemma 89 holds provided a transformed real meridian is never a plane factor of \(P_q\). A generic \(L\) works. The finitely many factors with two distinct projective null endpoints must avoid having their transformed-back endpoints antipodal; a repeated endpoint cannot form a real meridian. The same reasoning applies to a finite number of patches. For any choice of uniformly escaping roots with \(|s|\le C_Lt^{-\beta}\), the true incident trace \(f=-r\exp(ikd\cdot(sV'+tW'))\) has distance at most
\[
 o(1)\|G\|+\exp(o(t^{-\beta})),\qquad
 G=\sum_\ell (4t)^{-\ell}h_\ell(Lu),
\]
from the same coherent vector \(G\) in frame \(L^2\). Indeed at degrees \(\ell\ge t^{-\beta+1/2}\) we have \(|kr|/\sqrt\ell=O(t^{1/4})\) and \(\sup|t/s|=o(1)\). The low-degree bound of Lemma 89 is still subleading with this cutoff, since the coefficients converge at all radii. Traces in this proof always use the actual oriented radial lift.

Fix a generic \(u_0\) with \(d\cdot V(u_0)\ne0\). Choose \(\det(u_0,v_0)=1\) and take \(L(a,b)=Ma u_0+M^{-1}b v_0\). On \(|a|\ge\eta>0\), for fixed large \(M\), the rescaled multiset \(M^{-2\beta}B(Lu)\) is uniformly close to \(|a|^{2\beta}e^{2i\beta\arg a}B(u_0)\). Elsewhere all its entries are bounded by \(C(\eta+M^{-2})^{2\beta}\) by homogeneity and the bounded coefficients of the limiting monic polynomial on unit directions. An arbitrarily small subsequent perturbation of \(L\) suffices for any exceptional plane factors. If the entries of \(B(u_0)\) differ, then
\[
 \max_\phi\min_{b\in B(u_0)}\Re(e^{i\phi}b)<\max_{b\in B(u_0)}|b|.
\]
On the first region select the minimizing escaping true root for the upper bound, or the maximizing root on an open set of near-extremal phases for the lower bound. On the remaining frames use maximal-modulus roots. Choosing \(\eta\) small and then \(M\) large gives a strict exponential gap between the two \(L^2\) trace norms, contradicting comparison with the same \(G\). The reasoning applies also to the combined multisets of two actual patches, since Lemma 89 first identifies their exponents from the same coefficients. Thus all \(n\) escaping roots have one nonzero leading coefficient \(a(V)\). The limiting equation is \(w^{m-n}(w-a(V))^n\). Its degree \(m-1\) coefficient gives the integer \(\beta=m-j\) and
\[
 a(V)=-4^{-\beta}H_{m-\beta,\beta-1}(V)/n .
\]

We need finer control of differences of the fast roots. Write \(u=(1,\xi)\), \(v=(0,1)\) in a canonical complex chart. Changing the companion to \(v+b u\) replaces \(sV(u)-tV(v+bu)\) by \(\sigma V(u+\delta v)-\tau V(v)\), where
\[
 \sigma=s-b^2t,\qquad \delta=-bt/\sigma,\qquad
 \tau=t+b^2t^2/\sigma .
\]
In the canonical chart the fast branches \(\sigma_i(\xi,t)\) are convergent Puiseux functions on a generic direction disk after a common cyclic substitution in \(t\). Indeed the squarefree discriminant is nonzero on the punctured parameter cylinder after choosing the direction generically; the bounded-pole branches then extend after scaling. The canonical map from \((s,\xi,t)\) to \(z\) is birational on \(s\ne0\), so generic separability applies to the individual irreducible polynomials and to their reduced product. The equation \(s=b^2t+\sigma_i(\xi+\delta,\tau)\) has derivative \(O(t^{\beta+1})\) on its right side as a function of \(s\), because \(\partial_\xi\sigma_i=O(t^{-\beta})\) and \(\partial_t\sigma_i=O(t^{-\beta-1})\). The rescaled implicit equation has nonzero derivative. For any two such branches their first gap coefficient and order agree with those in the canonical chart. For gaps bounded as \(t\to0\), every gap coefficient through order \(\beta\) is unaffected by the change of companion, since the argument shifts have relative size \(O(t^{\beta+1})\) and the implicit difference multiplier is \(1+O(t^{\beta+1})\).

For a generic \(u_0\), put \(D(u)=(d\cdot V(u))a(V(u))\). Choose \(v_0\) above also satisfying \(dD(u_0)[v_0]=0\), possible by Euler's identity. If \(M\) is large, \(|D(Lu)|\) now has a unique nondegenerate projective maximum at \([e_1]\). In fact the leading binary monomial is \(M^{2\beta}a^{2\beta}D(u_0)\), the term linear in \(b\) is zero, and the remainder is bounded by \(CM^{2\beta-4}|b|^2\). The real part of \(ikD(Lu)\) on the unit frames has finitely many nondegenerate maxima on the phase circle of \(e_1\). Avoid the finitely many null endpoints of plane factors when choosing \(u_0\). Both endpoints of each distinct pair then tend to \([e_2]\) under \(L^{-1}\) as \(M\to\infty\), so this particular choice of \(L\) preserves the global maximum-root estimate.

In each peak chart take one analytic reference fast branch. With a common Puiseux parameter the moving maximum of the logarithm of \(|f|\) is analytic, by the implicit function theorem after removing a frame-independent logarithm and scaling by \(X^{-1}=t^\beta\). The peak heights thus have Laurent expansions apart from the common logarithm. At least one fixed peak carries a positive fraction of the squared norm for all sufficiently small \(t\). A Taylor expansion around its moving maximizer \(g_t\) gives a positive Gaussian density on each bounded set of coordinates \(g=g_t+X^{-1/2}y\), uniformly comparable there after normalization by the peak mass. A quadratic upper bound controls the tails. Outside all these charts the leading exponential is strictly smaller. Replacing only the branch on the chosen chart in the \(L^2\) comparison proves that for any two fast roots there,
\[
 \frac{r_j}{r_i}\exp(ik(d\cdot V')(s_j-s_i))\longrightarrow1
\]
in measure on every fixed bounded Gaussian-coordinate ball. Each of the finitely many choices has positive comparable mass on such a ball.

Here a divergent Puiseux gap cannot be hidden by phase winding. Expand the phase in a common small parameter in these Gaussian coordinates through exponent zero. Its finitely many coefficients are polynomials in \(y\), uniformly with derivatives on compact sets. The imaginary phase cannot have a nonzero divergent coefficient, by convergence of the modulus in measure. For the real phase, if a divergent coefficient depends on \(y\), choose a box on which the first such coefficient has a nonzero directional derivative. After extracting the preceding constant phases, integration by parts against a smooth compact test there forces its unit oscillatory integral to tend to zero, contrary to convergence in measure to a unit constant. If only constant divergent coefficients occur, the divergent real Laurent polynomial passes through opposite phases along sequences tending to zero, while its remaining bounded exponential has a uniform limit. This also contradicts convergence. At a generic central direction the leading coefficient of any unbounded canonical gap is nonzero at every optimizing phase rotation, by the companion comparison. Thus all gaps are bounded. Their limits \(C(V)\) satisfy \(k(d\cdot V)C(V)\in\pi\mathbb Z\). The product is scaling invariant and holomorphic locally in the generic direction, hence constant.

For a bounded gap \(\Delta s\), compare the two high traces more accurately. On a fixed peak chart the multiplier \((kr)^p(t/s)^j\), using consistent radial signs, changes by at most
\[
 C(p+j)\sup|kr|^p\sup|t/s|^j\, O(t^\beta)\sup|\Delta s|
\]
by differentiating along the short segment between the roots. The constant multiplier does not change. Geometric summation by Lemma 87 bounds the high operator difference by \(o(t^\beta)\sup|\Delta s|\). The opposite radial determination, if present in the physical trace, changes \(Z_\ell\) first at degree \(2\ell+1\). Its further high error is smaller than every power of \(t\), even relative to \(\|G\|\). The low terms are subexponential as before. These estimates only need multiplication by the indicator of the chart after the angular maps.

If \(C=0\) and the roots are distinct, write \(\Delta s\sim a_1(V)t^\gamma\), \(\gamma>0\), with nonzero coefficient at generic direction. Their signs must agree at the chosen peak. The ratio of incident traces minus one has leading term \(ik(d\cdot V')\Delta s\); the radial amplitude changes only by \(O(t^\beta\Delta s)\). Its local \(L^2\) cost is at least \(c t^\gamma\|G\|\), in contradiction with the high difference estimate. If \(C\ne0\), the radial sign compensates \(\exp(ik(d\cdot V')C)\) on the chart. Expanding \((1+\Delta s/s_i)^{1/2}\exp(ik(d\cdot V')(\Delta s-C))\) shows that no gap coefficient at orders strictly between zero and \(\beta\) can be nonzero at any generic direction, by the same peak estimate. Its coefficient at order \(\beta\) must vanish too, giving
\[
 ik(d\cdot V)C_\beta(V)+\frac{C(V)}{2a(V)}=0.
\]
Both terms have the same homogeneity under scaling of the spin direction, so vanishing at whichever phase maximizer carries the mass gives this identity at the chosen direction. The coefficient comparison did not depend on the choice of companion. The reflected true field has plane \(e^{-ikd\cdot z}\), the same algebraic roots, and normalized incoming Hankel factors \(Z_\ell(-kr)\). Applying the proof to it gives the same identity with the first sign reversed. Therefore \(C=0\), contrary to this case.

Every distinct fast root has now been excluded. For two distinct irreducible surfaces a common meridian root on a generic direction disk would give a common two-dimensional component in the birational chart. Consequently the surface is unique. For a single reduced equation \(n=1\) gives \(q-j_0=m-1\). All terms satisfy \(2j+h\ge q,\ j+h\le m-1\), hence \(j\ge j_0\). Irreducibility and nonsphericity force \(j_0=0\). Thus \(q=m-1,\ \beta=m\). The unique fast root is simple and has Laurent series with coefficients in the rational function field of the projective spin direction. Its radial square \(4st\) has a rational square root on the oriented hypersurface, hence even pole order \(m-1\), and leading coefficient \(4a(V)\) a rational square. Since \(a\) is a binary polynomial up to constant, polynomial factorization yields the asserted binary square.

This identifies an irreducible complex surface for walls satisfying the hypotheses. Distinct complete real components of one irreducible surface can both enclose the source. Native records 49-S4 and 49-point-B exhibit two such smooth radial components in degree ten. Existence of the required physical outgoing field on them is a separate condition.


# Proposition 91. The true pressure required at a lateral support point

## statement

Suppose two distinct fixed original bodies have at least one equal-data measurement. There exist a ball \(H\), constants \(a>0,C>0\) and \(k_0>0\), depending on the bodies, such that every equal-data measurement of those bodies at \(k\ge k_0\) satisfies
\[
  \max_{D=A,B}\|U_D^0(\cdot;d,k)\|_{L^2(H)}\ge C e^{ak}.
\]
Here \(U_D^0\) denotes extension by zero through the material. Under strict nesting the bound holds for the inner body. The constants are uniform in the incident direction.

## proof

Fix a test direction \(d_0\) and a unit \(n\perp d_0\). On the supporting plane of \(\overline A\cup\overline B\) normal to \(n\), the two supporting sets cannot share a point. At a shared point the plane would expose both walls with the same normal, and the cooriented exposed-contact result in reference 27 would identify the bodies. Minimize \(d_0\cdot x\) on the union of the two compact supporting sets. Choose a minimizer \(x_0\), say on \(\partial B\). The closed ray \(x_0-t d_0\), \(t\ge0\), misses \(\overline A\). Every intersection would be on the same supporting plane, either at a strictly smaller height in direction \(d_0\) or at the forbidden shared point. At \(x_0\) the reflected direction \(d_0-2(d_0\cdot\nu_B)\nu_B\) is also \(d_0\). Compactness of the material and of the bounded ray segments gives a wall disk \(S\) about \(x_0\) and a fixed compact neighborhood of \(\overline A\) missed by both corresponding backward rays from every point on \(S\). These clearances persist for \(d\) in an open neighborhood of \(d_0\). Under strict nesting \(B\) here is always the outer body.

The exterior side of a sufficiently small such disk is in the unbounded common exterior. Indeed the upper supporting half-space reaches its local exterior side and the local fluid half-neighborhood is connected and disjoint from the other body. At the assumed equal-data measurement the true \(U_A\), analytic on a whole neighborhood of \(S\), vanishes there by Rellich and the sound-soft condition. One can shrink to a regular analytic subdisk. Take a nonidentically zero real quadrature of \(U_A\) and use the smallest Taylor vanishing order \(j\) it attains on \(S\). A derivative of order \(j-1\) vanishes on \(S\) and is regular at a point of order \(j\). Its analytic implicit graph contains a wall subdisk with both strict clearances. This only uses the first equality for the fixed geometries. At any subsequently tested equality the same exterior access again gives \(U_A=0\) on that subdisk.

Use analytic coordinates \(x=X(v)\), \(v\in\mathbb R^2\), centered at an interior point of this subdisk. Choose a smooth nonnegative \(\chi\) supported in the chart, equal to one near zero. Choose a real spatial cutoff \(\psi\) equal to one near \(\overline A\), supported in its ray-free neighborhood and disjoint from the chart. For \(y\in\operatorname{supp}\psi\) put
\[
 I(y)=\int \chi(v)e^{-k|v|^2}
 \frac{\exp(ik(|X(v)-y|-d\cdot X(v)))}{4\pi |X(v)-y|}\,dv .
\]
The \(v\)-gradient of the real phase at zero is uniformly bounded away from zero. Otherwise the unit directions \((X(0)-y)/|X(0)-y|\) and \(d\) would have the same tangential projection and would be identical or related by the wall reflection. Both corresponding backward rays miss the neighborhood. On a sufficiently small real square around zero the square root and its derivatives have uniformly bounded holomorphic continuations in \(v\). Up to an exponentially small error one may replace the integral by the integral over the square where \(\chi=1\). Shift the square a fixed small imaginary distance \(\epsilon\) in the direction of the phase gradient at zero. On the shifted square the imaginary part of the phase is at least \(c\epsilon\), while the Gaussian costs only \(\exp(k\epsilon^2)\). On each connecting side the real Gaussian gives \(\exp(-c_1k)\), which absorbs the perturbation on choosing \(\epsilon\) smaller if necessary. The same contour estimate after one \(y\)-derivative costs a polynomial factor. Hence \(|I|+|\nabla I|\le C e^{-a_1k}\) on the cutoff support, uniformly for the retained directions.

On the chart \(p=-s_A\) at a match. Pairing this identity against \(\chi e^{-k|v|^2-ikd\cdot X(v)}\,dv\) gives a positive incident contribution at least \(c/k\) for large \(k\). The scattered contribution has modulus \(|\int_{\partial A}q_A I\,dS|\) by the genuine single layer. In the spatial cutoff region \(I\) solves Helmholtz. The full distributional identity \((\Delta+k^2)U_A^0=q_A\,dS\) gives
\[
 \left|\int_{\partial A}q_A I\,dS\right|
 \le \|U_A^0\|_{L^2(H)}
      \|2\nabla\psi\cdot\nabla I+I\Delta\psi\|_{L^2(H)}
\]
in any common ball containing the cutoff. This proves the exponential bound locally in \(d_0\). A finite cover of \(S^2\) gives the assertion.

# Proposition 92. Frequency exclusion for fixed pairs and for deformations of two separated balls

## statement

Two distinct fixed star-shaped smooth bodies can have equal original data at only finitely many pairs \((k,d)\). In a strictly nested configuration only the inner body needs to be star-shaped. The same finiteness holds under a subexponential bound for the corresponding true local pressure envelopes over \(d\). For each pair of concentric balls of fixed radii \(0<a<b\), some full \(C^3\) neighborhood of that pair distinguishes every two members compared across the two neighborhoods, at every \(k>0\) and \(d\).

## proof

The Dirichlet specialization of Graham, Pembery and Spence, **paper_id** *The Helmholtz equation in heterogeneous media: a priori bounds, well-posedness, and resonances*, **arXiv id** 1801.08095, **theorem_id** Theorem 2.5 with (1.9)–(1.10), is as follows. With \(A_{\rm coeff}=I,\ n=1\) in dimension three, a Lipschitz obstacle star-shaped about the origin, forcing \(f\in L^2\) supported in the enclosing ball \(B_R\), and the outgoing, zero-Dirichlet solution of \((\Delta+k^2)w=-f\), one has
\[
 \|\nabla w\|^2_{L^2(B_R\cap G)}+
 k^2\|w\|^2_{L^2(B_R\cap G)}
 \le4[R^2+(R+1/k)^2]\|f\|^2 .
\]
The multiplier proof uses the material-outward normal and \(x\cdot\nu\ge0\) at the actual wall. Translation takes the star center to the origin. Apply this estimate to \(w=U-\chi_{\rm out}p\), with \(\chi_{\rm out}=0\) around the body and \(1\) near infinity. Its compact forcing is \(O(1+k)\) in \(L^2\), uniformly in direction. Thus the full pressure is uniformly bounded in every fixed housing for \(k\ge1\). Proposition 91 excludes all sufficiently large frequencies. The same comparison excludes them for the stated subexponential envelopes.

The geometry fixes a bounded nonempty true comparison region independently of \(k,d\). For if an interior piece of one material is outside the other closure, take a component \(W\) of the latter own exterior minus the closure of the unbounded common fluid containing this piece's chosen point. Every matching total of the latter body vanishes on \(\partial W\). Its real quadratures restrict to \(H^1_0(W)\) by truncation away from the zero level followed by interior smoothing, using the bounded own-field gradient on this bounded region. Thus each matching \(k^2\) is in the Dirichlet spectrum of \(W\), discrete with finite multiplicities by compactness of the zero-extended \(H^1_0\) embedding. At each such frequency any finite list of different matching directions gives independent restrictions: a dependence extends by continuation in the connected own exterior and the mean square on large balls recovers the sum of the squared coefficients of the incident planes. Only finitely many pairs remain below the high-frequency threshold.

For the neighborhood assertion use the outer ball's lateral supporting patches. Both backward rays there strictly miss a neighborhood of the inner closed ball at a tangency. Shrink finitely many patches and direction neighborhoods to cover all directions, retaining these margins for all sufficiently small \(C^3\) deformations of both walls. In the integral of Proposition 91 now omit the Gaussian and use the positive compactly supported smooth amplitude \(\chi\) on each fixed chart. The incident contribution is the fixed positive integral of \(\chi\). Two integrations by parts using \(\nabla_v\phi/|\nabla_v\phi|^2\) give \(|I|+|\nabla_y I|\le C/k\) for \(k\ge1\), uniformly by the \(C^3\) bounds and ray clearances. The inner bodies remain star-shaped with uniform housing estimates by the stated resolvent inequality. The spatial cutoff identity excludes every match for \(k\ge K\) with a common \(K\). This step needs no uniformly analytic charts on the varying walls.

At small \(k\) extend any bounded-shell Dirichlet eigenfunction by zero into a common containing ball. Its first eigenfrequency supplies a uniform positive lower threshold. In the remaining compact band the concentric balls have different complete columns at every \(k,d\). In degree \(l\) their scattering factors are \(j_l(ka)/h_l^{(1)}(ka)\) and \(j_l(kb)/h_l^{(1)}(kb)\). The ratio of their moduli is asymptotic to \((a/b)^{2l+1}\) for fixed \(k\), and the incident atom has nonzero projection in every degree. Continuity gives a positive minimum of the column discrepancy in \(L^2(S^2)\) on the compact band times \(S^2\). Pull small normal graph deformations back by diffeomorphisms equal to the identity near a fixed outer sphere. The variational exterior problem there uses the fixed outgoing spherical Dirichlet-to-Neumann map. Its Gårding inequality, uniqueness and compact embedding give invertibility, locally uniform in positive \(k\). The pulled-back coefficients and incident terms converge in the form norms under these deformations. Compactness of the band gives a uniform inverse bound, and the unchanged outer-sphere representation gives continuous far fields. The positive minimum therefore persists. The radii \(a,b\) remain separated throughout the argument.

# Proposition 93. A finite observation for positive mixtures near a matched plane

## statement

Fix distinct bodies and a comparison chamber \(Q\) of Dirichlet multiplicity \(N\) at \(k^2\). Let \(D\) consist of \(M\ge1\) matched real incident directions at this \(k\). In any open observation aperture, finitely many true far-field evaluations have a constant complex linear combination \(L\) such that
\[
 \Re L\big(F_A(\cdot;e,k)-F_B(\cdot;e,k)\big)
       \ \ge\ c\,\operatorname{dist}(e,D)^{2m}
\]
on a neighborhood of \(D\) in the incoming sphere. One can take \(m\le N-M+1\). If \(D\cap(-D)=\varnothing\), one can take \(m\le\lfloor N/2\rfloor-M+1\). The inequality integrates against any finite nonnegative angular measure supported in this neighborhood, with the same \(L\) applied to its coherent far-field response.

The same assertion holds with point evaluations of \(U_A(x;e,k)\) on the true wall facing \(Q\), choosing the names so \(Q\subset G_A\). The allowed points may be restricted to one prescribed nonempty relatively open window per connected component of \(\partial Q\cap G_A\). In strict nesting any one open disk on the enclosing wall suffices.

## proof

At the centers in \(D\), fix a joint finite space of Taylor jets of order \(r\) in the incidence variables. The dual consists of angular distributions supported at those centers. Denote by \(K_r\) the annihilator of all true contrast observation jets on the chosen aperture. Each \(J\in K_r\) gives equal outgoing fields on the unbounded joint exterior \(E\), by angular analyticity, Rellich's lemma and linearity of the two physical solves. The restriction of the common experiment on its own side to \(Q\) is in \(H^1_0(Q)\) and solves the Dirichlet eigenvalue equation there. On the own wall it vanishes by its boundary condition. At the other points of \(\partial Q\) its zero trace follows from equality through \(E\). The zero-boundary truncation argument used in Proposition 59 covers nonsmooth chambers. The restriction is injective. Vanishing on \(Q\) would imply vanishing in the connected own fluid, hence an entire regular incident field that is outgoing outside a ball. Such a field is zero by the regular and outgoing spherical expansions. The Fourier transform of an angular distribution on the momentum sphere is injective. Consequently \(\dim K_r\le N\). For disjoint \(D,-D\), the conjugates of these eigenfunctions give an equal number of additional independent eigenfunctions. At infinity the two incident exponential polynomials have frequencies in the disjoint sets \(kD\) and \(-kD\); their scattered terms, even after the finite angular differentiations, are \(O(1/|x|)\). Restriction to generic real rays and averaging each distinct real exponential frequency shows that a decaying combination has every incident polynomial zero.

Set \(b=N\), or \(b=\lfloor N/2\rfloor\) in the disjoint case, and let \(n=b-M+1\), \(r=2n\). Prescribe at each \(d_j\in D\) the jet of the same radial polynomial
\[
 \sum_{l=1}^n a_l |e-d_j|^{2l}.
\]
These \(n\) basis jets are linearly independent. The \(M\) evaluations at the matched centers belong to \(K_r\) and annihilate all of them. The remaining constraints have rank at most \(b-M<n\). Choose a nonzero solution and normalize its first nonzero coefficient, at \(l=m\), to \(1\). In the finite jet space \(K_r^\perp\) is the linear span of the observation jets. Thus a finite linear combination with constant coefficients has exactly this Taylor polynomial through order \(r\) at every center. Taylor's estimate for real \(e\), followed by shrinking the finitely many neighborhoods, proves the bound.

For the wall version, put \(S=\partial Q\cap G_A\). Locally each point of \(S\) lies on the smooth wall of \(B\), with \(E\) on its fluid side. The true matched \(U_A\) is analytic there and vanishes on \(S\). The smooth graph in a real analytic zero set lemma used above shows that these open surface patches are real analytic. For any incident jet \(J\), its true \(A\)-field is analytic across \(S\). If its values vanish on the specified windows, they vanish on each whole component of \(S\) by analytic continuation. The rest of the boundary of \(Q\) lies on the true \(A\)-wall. The same chamber injection, conjugate independence and polynomial interpolation apply to the point observation jets. In strict nesting \(Q=B\setminus\bar A\) is connected. Each of its points reaches the inner collar of \(\partial B\) by a path in \(G_A\) up to the first exit from \(B\); that collar is connected. Hence \(S=\partial B\). These point observations use the true field even in a configuration with hidden common fluid.

# Proposition 94. One spatial detector for positive mixtures of frequencies and directions

## statement

Group any finite collection of matched real incidences for the two fixed bodies by their distinct positive frequencies \(k_i\), with respective direction sets \(D_i\). In any fixed open ball compactly contained in \(E\), a constant complex linear combination of finitely many actual pressure differences at fixed receiver points has real part at least
\[
 c\big(|k-k_i|^2+\operatorname{dist}(e,D_i)^{2m_i}\big)
\]
in small product neighborhoods of \(\{k_i\}\times D_i\). The \(m_i\) have the bounds of Proposition 93 for their respective chambers. Thus the measurements at those same points distinguish all nonnegative coherent joint frequency and direction measures in those neighborhoods that give positive mass away from the matched incidences.

## proof

Write \(P(J)\) for the pressure difference after applying a finite joint frequency and incidence jet distribution \(J\) at these centers. The fixed outgoing problems depend analytically on the parameters near each real \(k_i>0\) by local inversion of their combined-field equations. The kernel of measurements on the open ball is stable under multiplying \(J\) by polynomials in \(k^2\), since \(-\Delta_x P(J)=P(k^2J)\). Finite Hermite interpolation in \(k^2\) separates the components supported at the different \(k_i\). For one of these components let \(\rho=k^2-k_i^2\). All \(P(\rho^aJ)\) vanish in \(E\) by analyticity. The corresponding total fields \(T(\rho^aJ)\) on the chosen side have zero trace on the full boundary of \(Q\), and
\[
 (H_Q-k_i^2)T(\rho^aJ)=T(\rho^{a+1}J).
\]
All belong to the Dirichlet operator domain by the weak equation and the boundary truncations. The finite tower ends at zero. Its span is invariant under the selfadjoint shifted Dirichlet operator. A selfadjoint nilpotent operator on such a span is zero, so \(T(\rho J)=0\) on \(Q\) and throughout the connected own fluid by analyticity.

A joint jet \(J'\) with zero total throughout the own fluid must itself vanish. If the highest frequency derivative has order \(l\), multiplication by \(\rho^l\), realized by spatial differentiation of the zero total, isolates that highest angular distribution with nonzero factor. Its regular entire incident is outgoing and hence zero, as in Proposition 93. Descending induction proves the assertion. We conclude \(\rho J=0\) distributionally, so \(J\) has order zero in frequency. The remaining constraints on angular jets are precisely the fixed-frequency ones in the proof of Proposition 93.

For each frequency prescribe the jet of \((k-k_i)^2\) plus the radial polynomial constructed there about every \(d_j\in D_i\). Use the same joint truncation order at all centers, at least the largest \(2n_i\) in that construction. Increasing the jet truncation preserves the dimension bound used to choose each polynomial. The prescribed joint jets annihilate the entire pressure kernel by the preceding argument. Finite linear duality realizes them with a single constant combination of fixed receiver evaluations. The real Taylor remainder of joint order \(r+1\) is \(o(|k-k_i|^2+|e-d_j|^{2m_i})\). This proves the lower bound and its integral version.

# Proposition 95. A global distinction at chamber multiplicity two

## statement

Suppose two distinct original obstacles match at \(k,d\) and some true comparison chamber has Dirichlet multiplicity two at \(k^2\). In any open observation aperture one finite linear combination of true far-field contrasts has real part at least \(c|e-d|^2\) on the entire incoming sphere. Thus every finite nonnegative angular measure giving these two obstacles equal complete far fields is a nonnegative multiple of \(\delta_d\).

## proof

The chamber injection applies to every angular distribution, since its incident Herglotz field is smooth on compact spatial sets. The entire distributional kernel therefore has dimension at most two. Besides \(\delta_d\) it contains
\[
 J=\delta_{-d}+g(e)\,d\sigma(e),\qquad
 g(e)=-ic_0\overline{F(-e)},\qquad c_0=k/(8\pi^2).
\]
Indeed the conjugate true total equals \(p^{-1}+(S^+-S^-)\bar q-S^+\bar q\) on its own exterior, with \(q\) the material-outward conormal. The signed kernel difference is \(ic_0\int e^{ik e\cdot(x-y)}d\sigma(e)\) and \(\int\bar q(y)e^{-ik e\cdot y}dS(y)=-\overline{F(-e)}\). This represents a true outgoing experiment for the same \(J\) on both bodies. The two atoms have different support, giving a basis for the kernel. The optical identity \(2\Im F(d)=c_0\|F\|_2^2>0\) implies \(\Re g(-d)<0\). In any positive measure \(a\delta_d+bJ\) the atom weights are nonnegative; if \(b>0\) its continuous real part is negative on an open punctured neighborhood of \(-d\).

To obtain the detector, start with \(f_0(e)=|e-d|^2\). Choose a nonnegative smooth bump \(v\) near but off \(-d\) with \(\Re\int g v<0\), and a narrower bump \(u\ge0\), \(u(-d)=1\), with \(J(u)\) sufficiently close to \(1\) that \(\Re(J(v)/J(u))<0\). Both bumps have support disjoint from \(d\). Add a nonnegative real multiple of either \(v\) or \(u\) to \(f_0\) to make \(\Re(J(f)/J(u))=0\), then add a purely imaginary multiple of \(u\) to make \(J(f)=0\). Now \(f(d)=0\), \(\Re f\ge f_0\), and \(f=f_0\) near \(d\).

The complex linear span of the physical contrast observation functions in the given aperture is dense in the smooth functions annihilated by \(\delta_d,J\), in the \(C^\infty\) topology. Indeed its continuous annihilators are exactly distributions giving zero far field there, hence everywhere by angular analyticity, and the preceding paragraphs identify them all. The linear separation theorem gives the claimed density. Approximate \(f\) in \(C^2\) while retaining its first jet exactly at \(d\). For this last condition subtract corrections from a fixed finite-dimensional subspace mapping onto the first-jet range of the observation span; the corrections tend to zero. Taylor's formula gives an error at most \(C\epsilon|e-d|^2\) near \(d\), and the uniform error gives the same estimate away from \(d\). Choosing \(\epsilon\) small proves the assertion with a finite combination. The original experiment is concentrated at the zero of this detector.

# Proposition 96. A negative bound state for each bounded component of the nonzero fluid

## statement

Fix one of the original obstacles \(D\) and its actual total field \(U\). Write \(G=G_D\), \(\rho=|U|\), and \(b=\operatorname{Im}(\nabla U/U)\) where \(U\ne0\). Define the real potential almost everywhere and take the form
\[
 a_D(f)=\int_G\left\{|\nabla f|^2+(|b|^2-k^2)|f|^2\right\},\qquad
 f\in H^1_0(G)\cap L^2(G,|b|^2\,dx).
\]
The corresponding self-adjoint operator has at least as many strictly negative eigenvalues as there are bounded components of \(\{U\ne0\}\) in \(G\). No essential spectrum lies below zero. Every nonempty original comparison chamber forces such a negative eigenvalue for the field on its own side.

## proof

A real analytic common factor of \(\Re U\) and \(\Im U\) drops out of \(b\). More explicitly, take their greatest common divisor \(g\) in the local ring of real analytic germs. Neither quadrature is identically zero, by the two traveling phases at infinity. The residual quadratures of \(U/g\) have no common analytic divisor. Their common zero set has local real dimension at most one. Indeed, complexification gives germs in three complex variables. A common factor together with its conjugate would yield a real factor, using a real generator for an invariant single factor. Equivalently one may complexify the real analytic factorial-ring factorization. The intersection after removal of the common factors has complex dimension at most one. The residual zero sets are independent of the choice of local unit and define a relatively closed set \(\Sigma\) in \(G\). Its analytic stratification consists locally of points and arcs. Such sets have zero Newtonian capacity by logarithmic transverse cutoffs, and their complement in a connected three-dimensional domain is path connected. On \(G\setminus\Sigma\), the formula with \(U/g\) continues \(b\) as a real analytic vector field. This uses the local divisor argument also used for exterior waves in references 208 and 211.

The shifted form \(a_D+(k^2+1)\|\cdot\|_2^2\) is closed, and compact tests off \(\Sigma\) give density in \(L^2\). At infinity the prescribed plane and the differentiated outgoing expansion give \(b=kd+O(1/|x|)\). Split the domain by an enclosing sphere and allow independent Neumann traces there. The bounded part has compact form embedding by its \(H^1\) estimate. The exterior part has a lower bound tending to zero from below as the radius grows. The min–max principle gives discreteness below zero and finite multiplicity below each strictly negative threshold.

On a bounded component \(W\) of the nonzero set, \(U\) has zero Dirichlet trace in the variational sense. To see this, approximate its restriction by \((\rho-\epsilon)_+U/\rho\). The approximants have compact support in \(W\), and the bound \(\rho|\nabla(U/\rho)|\le|\nabla U|\) gives convergence in \(H^1\). Thus its Dirichlet energy is \(k^2\int_W\rho^2\). The decomposition
\[
 |\nabla U|^2=|\nabla\rho|^2+\rho^2|b|^2
\]
shows that \(w_W=\rho\mathbf1_W\) is in the form domain and has zero form. Functions constructed from distinct components have disjoint supports up to their boundaries and orthogonal weak gradients. If \(m\) such components gave fewer than \(m\) negative eigenvalues, their span would contain a nonzero vector orthogonal to the negative spectral subspace. Its form is zero, so the spectral theorem puts it in the global zero eigenspace. This vector vanishes on the far exterior. On the connected open set \(G\setminus\Sigma\) it is a solution with locally analytic potential. Unique continuation makes it zero there and hence almost everywhere, a contradiction. These bounded components are finite in number, since their actual Dirichlet eigenfunctions also give orthogonal nonpositive directions for the Laplacian minus \(k^2\) on a ball containing the material and all fluid zeros.

In a nonempty true comparison chamber the physical field is nonzero somewhere and vanishes on the chamber boundary. At least one bounded nonzero component therefore occurs. In particular both active sides of a crossing must pass the negative-eigenvalue test. In a strict nesting the inner obstacle must pass it.

# Proposition 97. The limit of the phase operators on perturbing a physical zero wall

## statement

Let \(D_j\) converge to \(D\) by smooth normal graphs, at the same prescribed \(k,d\) and incident plane. Suppose the actual fluid zero sets of \(U_j\) have locally real dimension at most one. On a fixed large enclosing Dirichlet ball, after a common coercive shift, the forms in Proposition 96 converge in the sense of Mosco to the form with the same physical potential for \(D\) and zero trace also on every interior zero of \(U\). Exactly \(m\) eigenvalues of the unshifted approximating operators tend to zero, where \(m\) is the number of bounded components in Proposition 96. The remaining eigenvalues are bounded away from zero. Here the outer sphere is chosen beyond the material and the entire fluid zero set with a free annular collar. The form convergence also holds on the full fluid using zero extensions.

## proof

Write \(S\) for an ordinary interior zero patch with nonvanishing normal derivative. In its signed normal coordinates, \(U(y,r)=r\,a(y,r)\) with \(a\ne0\). Work first on a compact subpatch. The actual fields converge smoothly there by the smooth exterior Dirichlet problem. Choose \(\ell_j\downarrow0\) with \(\sup|U_j/a-r|=o(\ell_j)\) on the collar. Almost every normal fiber misses the entire zero set of \(U_j\) in the collar, since its projection has zero surface area. At the endpoints \(r=\pm\ell_j\) the phases differ by \(\pi+o(1)\) modulo \(2\pi\), uniformly, including the variation of \(a\). The total absolute variation of the phase on the fiber is at least \(\pi-o(1)\). Thus
\[
 \int_{-\ell_j}^{\ell_j}|b_j\cdot\nu|^2\,dr
 \ \ge\ \frac{(\pi-o(1))^2}{2\ell_j}.
\]
The minimum of \(|f|^2\) along the fiber is at most \(C\ell_j\int |b_j|^2|f|^2\,dr\). The one-dimensional \(H^1\) estimate from a minimizing point to \(r=0\), integrated with the bounded collar Jacobian, gives
\[
 \|\operatorname{Tr}_{S} f\|_2^2
 \ \le\ C\ell_j\int_{\mathrm{collar}} (|\nabla f|^2+|b_j|^2|f|^2).
\]
This forces the additional zero trace in any bounded-energy limit. All remaining local common zeros outside the ordinary hypersurfaces form a set of dimension at most one. Use the residual set in Proposition 96 together with the singularities of the real divisors and the critical zeros of a nonzero real quadrature. The latter cannot contain a hypersurface by Cauchy uniqueness. Hence the remaining set is locally polar.

Weak convergence of the zero extensions under the shifted energy gives weak \(H^1\) convergence on the ball or on full space. The limit has zero trace on the material and on the additional set just identified. Local uniform convergence of \(b_j\) on compact subsets of the nonzero fluid, weak lower semicontinuity and exhaustion give the form lower bound. For the recovery, compact smooth tests in this open nonzero fluid converge with their form values. They are dense in the intersection of its Dirichlet space with \(L^2(|b|^2dx)\). For a nonnegative \(f\) choose compact smooth approximants \(g_l\to f\) in \(H^1\) and almost everywhere, and first replace them by \(\min(f,(g_l)_+)\). These converge in \(H^1\) by continuity of the lattice operations, and in the weighted norm by domination. Mollification within their compact supports is now valid since the potential is locally bounded. Splitting real, imaginary and signed parts proves the full density and recovery.

On each nonzero component \(W\), the amplitude solves \((-\Delta+|b|^2)\rho=k^2\rho\). For compact tests the form equals \(\int_W \rho^2|\nabla(f/\rho)|^2\), by integration by parts. The density argument proves nonnegativity and shows that any zero-energy limit vector is a constant multiple of \(\rho\) on each component. Every bounded component supplies its multiple by Proposition 96. The unbounded component truncated by the chosen ball is connected, since portions of paths outside the ball can be replaced in the free annular collar. It meets the outer Dirichlet sphere where \(\rho>0\), so its multiple must vanish. The limiting nullity is exactly \(m\). For each \(j\) the actual zero set is locally polar, hence the same ground-state identity proves nonnegativity without any extra wall. Uniform compactness of the shifted ball forms follows from the \(H^1\) bound on zero extensions. Applying the min–max principle to the recovery vectors and to converging subsequences of orthonormal eigenvectors gives the asserted convergence with multiplicity.

# Proposition 98. First eigenvalue slopes across all regular faces of a fixed field

## statement

Let \(D_t\) be a smooth deformation of one original material, illuminated throughout by the prescribed plane. Assume the perturbed fields have no interior zero sheets for sufficiently small \(t\ne0\). Use the ball, the transmitting scalar phase operators and the bounded nonzero components \(W_1,\ldots,W_m\) of Propositions 96 and 97. Write \(W_0\) for the unbounded component, \(M_i=\int_{W_i}|U_D|^2\), \(V\) for the true first shape derivative, and \(q\) for either signed normal derivative of \(U_D\) on a regular interior zero sheet. Let \(S_{ij}\) be the union of the regular faces between \(W_i\) and \(W_j\), counted once. Put \(c_0=0\). The first \(m\) ball eigenvalues divided by \(|t|\) converge, with multiplicities, to the eigenvalues of the form
\[
  \sum_{0\le i<j\le m}\frac{|c_i-c_j|^2}{\pi}
       \int_{S_{ij}}|\operatorname{Im}(\bar q V)|\,dS
  \quad\hbox{with mass}\quad \sum_{i=1}^m M_i |c_i|^2 .
\]
The coefficients may vanish. The formula allows singular intersections of zero sheets and their contacts with the true material.

## proof

Pull all domains back by a smooth collar deformation. Its metric and volume differ by \(O(t)\) from the original ones. On a regular interior sheet the change from the Eulerian derivative to the transported derivative adds a real multiple of \(q\). Write \(\rho_t=|U_t|\). Away from its polar zero set the quadratic form is \(\int \rho_t^2|\nabla v|^2\) on \(f=\rho_t v\). The approximation in Proposition 97 extends this identity as needed, and its compactness identifies a normalized state of vanishing energy in the limit with \(\sum_i c_i\rho\mathbf1_{W_i}\), where \(\rho=|U_D|\).

In normal coordinates on a compact regular face write \(U_D=r a\), \(a(y,0)=q(y)\), and \(\beta=\operatorname{Im}(V/q)\). On a compact subpatch where \(|\beta|\) is bounded below, \(\operatorname{Re}(U_t/a)\) has a unique zero \(l_t(y)=O(t)\). At distance \(O(|t|)\) from this graph the imaginary part is \(t\beta+o(t)\) and the real part is \((r-l_t)(1+o(1))\). For a normal volume factor \(J\) this gives
\[
 |t|\int_{-\delta}^{\delta}(J\rho_t^2)^{-1}dr
    \longrightarrow \frac{\pi}{J(y,0)|q(y)|^2|\beta(y)|}.
\]
The real normal slope bounds the tails after rescaling. Cauchy–Schwarz between the ends of each normal segment gives the lower form bound. On each fixed parallel end surface, bounded normalized states of vanishing energy converge locally in trace to their respective constants after division by \(\rho_t\). This follows from the local \(H^1\) convergence of that quotient away from the zeros. Exhaust the faces by disjoint compact subpatches and decrease the lower bound on \(|\beta|\) to zero.

For the upper bound let \(f_i=\rho\mathbf1_{W_i}\) extended by zero, and consider compact subsets inside the outer ball. Each \(f_i\) is Lipschitz. In \(W_i\), \(\Delta\rho=(|b|^2-k^2)\rho\), where \(b=\operatorname{Im}(\nabla U_D/U_D)\). Testing with \(\eta\min(f_i/\epsilon,1)\), using positive truncations away from zero first, gives local integrability of \(\rho |b|^2\) and the weak measure limit
\[
  \epsilon^{-1}\mathbf1_{0<f_i<\epsilon}|\nabla f_i|^2 dx
  \ \longrightarrow\ \nu_i=(\Delta+k^2)f_i-\mathbf1_{W_i}|b|^2\rho\,dx .
\]
Both terms before subtraction are positive measures. A ball cutoff bounds \((\Delta+k^2)f_i(B_r)\) by \(Cr^2\|\nabla f_i\|_{\infty,B_{2r}}+Cr^3\|f_i\|_{\infty,B_{2r}}\). The interior singular analytic strata of dimension at most one carry no mass. At a true wall point with zero conormal this bound is \(o(r^2)\), so the restriction to such points on the smooth wall also vanishes by surface measure differentiation. On regular boundary portions integration by parts gives \(\nu_i=|q|dS\) for each adjoining side of \(W_i\). All displayed interface weights are consequently finite.

A preliminary choice \(v_t=\sum c_i\min(f_i/|t|,1)\) costs, after division by \(|t|\), at most a constant times the approximating measures above. This uses \(\rho_t\le\rho+C|t|\) on the pulled back domain. On each compact regular interior chart replace the transition from \(c_-\) to \(c_+\) by interpolation with fraction
\[
 \tfrac12+\pi^{-1}\arctan\!\left(\frac{r-l_t}{|t|\sqrt{\beta^2+\epsilon^2}}\right).
\]
Its limiting normal cost per unit area, after division by \(|t|\), is
\(|c_+-c_-|^2|q|^2(\gamma+\beta^2/\gamma)/(2\pi)\), \(\gamma=\sqrt{\beta^2+\epsilon^2}\), by the normal rescaling. The tangential cost is \(o(|t|)\) for fixed chart and \(\epsilon>0\). At regular own wall patches use the constant of the adjoining cell. The actual test \(\rho_t v_t\) has zero Dirichlet trace there. Blend finitely many replacements with a smooth nonnegative partition. On every overlap the difference of either choice from its limiting step function, multiplied by \(\rho_t\), is \(O(|t|)\), so partition derivatives cost \(O(t^2)\) in squared norm. Convexity bounds the remaining gradient mixture. Exhaust all but arbitrarily small \(\sum_i\nu_i\) mass of the regular charts and then send \(\epsilon\) to zero. The resulting upper approximation is linear in the finite vector of cell constants, converges in the mass norm, and together with the lower bound proves the eigenvalue limit by min–max.

# Proposition 99. Independent physical wall pressures at finitely many points

## statement

At any finite collection \(a_1,\ldots,a_N\) of distinct wall points of one original body, all sufficiently small complex changes in the values of \(\partial_\nu U_D(a_j)\) are possible under the same prescribed unit plane. The real normal wall motions may be supported in arbitrarily small punctured neighborhoods of the points. Each chosen motion fixes a neighborhood of all the evaluation points. A single set of \(2N\) such controls has full real first-order rank for fluid evaluations \(U_D(x_j)\) for all \(x_j\) sufficiently near \(a_j\) in the fluid, after normalization by their distances to the wall.

## proof

Write \(\Lambda\) for the exterior outgoing Dirichlet-to-Neumann map with normal into the fluid and \(K\) for its off-diagonal kernel. Its true Poisson formula and principal symbol \(-|\xi|\) are derived in reference 31, sections 1 and 2, with the independent scoped review in reference 32. The shape derivative has boundary value \(-hq\), \(q=\partial_\nu U_D\). For controls avoiding \(a_j\) its normal derivative there is \(-\int K(a_j,y)q(y)h(y)\,dS_y\). In orthonormal geodesic coordinates at \(a\),
\(\operatorname{Re}K(a,y)=c_0|y|^{-3}(1+o(1))\), \(c_0=1/(2\pi)\). Differentiating the half-space Poisson kernel \(t/(2\pi(t^2+|y|^2)^{3/2})\) gives the principal kernel. The order-zero remainder is \(O(|y|^{-2})\) off diagonal by dyadic localization and integration by parts.

The kernel is symmetric by reciprocity. Its imaginary part \(I\) is smooth and the finite matrix \(I(a_j,a_l)\) is strictly positive definite. In fact the outgoing flux gives the quadratic form of \(\operatorname{Im}\Lambda\) as \(k/(16\pi^2)\) times the square of the far-field norm of the Poisson solution. The Poisson-to-far-field kernel is smooth by Green representation on a separated enclosing sphere. Taking limits of smooth approximations to finite sums of wall deltas proves the matrix identity. A zero far field gives zero Poisson field by Rellich. Its conormal off the finite points is the same combination of the \(K(\cdot,a_j)\), whose isolated inverse-cube leading terms prevent this for nonzero coefficients.

The Taylor order of \(q\) is finite at each wall point. If it were flat, the normal-coordinate equation and zero boundary value would make all jets of \(U_D\) vanish there. The harmonic lift \(e^{ks}U_D(x)\) in four dimensions can be reflected oddly across the product wall in Fermi coordinates. The even block-diagonal metric with its density gives a real symmetric, uniformly elliptic Lipschitz divergence-form equation for each reflected real phase. The result used here is that a weak \(H^1_{\rm loc}\) solution of \(\operatorname{div}(A\nabla u)=0\) in a connected open set, for such a real matrix in dimension at least three, vanishes identically if the integrals of \(|u|^2\) in balls about an interior point are \(O(r^L)\) for every \(L\). This is Theorem 1.2(i) of Garofalo and Lin, *Monotonicity properties of variational integrals, \(A_p\) weights and unique continuation*, Indiana Univ. Math. J. 35 (1986), 245–268, paper_id DOI 10.1512/iumj.1986.35.35015, no arXiv identifier. The doubling estimate in their Theorem 1.3 yields the implication by iteration. The lift and reflection meet the homogeneous weak equation and dimension requirements. Continuation in the connected physical fluid would contradict the incident plane.

If a nonzero real row annihilated all controls, there would be complex \(c_j\), not all zero, with \(\operatorname{Im}(q(y)\sum_l c_l K(a_l,y))=0\) on all punctured neighborhoods. For \(c_j\ne0\), split the sum as \(c_j\operatorname{Re}K(a_j,y)+H_j(y)\), where \(H_j\) is smooth near \(a_j\). If \(m\) is the Taylor order of \(q\), this equation first gives a real nonzero leading homogeneous polynomial \(P_m\) for \(c_j q\). Its imaginary part vanishes to order at least \(m+3\), and its homogeneous degree-\((m+3)\) Taylor term would equal
\[
 -c_0^{-1}|y|^3P_m(y)\operatorname{Im}(H_j(a_j)/c_j).
\]
No nonzero polynomial \(P_m(y)(y_1^2+y_2^2)^{3/2}\) is a polynomial. Squaring would give opposite parities for the multiplicity of the irreducible factor \(y_1^2+y_2^2\). Hence the imaginary coefficient vanishes at every active \(j\). Multiply by \(|c_j|^2\) and sum. The real off-diagonal part cancels by symmetry and the resulting identity \(c^* I c=0\) contradicts strict positivity. Choose a real finite basis of controls realizing the surjection and apply the inverse function theorem on that basis. For each control the outgoing shape derivative vanishes near the observation points on the fixed wall, so its value divided by physical distance tends to its normal derivative there. This proves the collar assertion. Independent values at finitely many locations leave the complete second-wall condition open.

# Proposition 100. Critical points of the measured field at infinity

## statement

Write \(v=U/p\), \(C=F/(4\pi)\), and \(A(\theta)=k(1-d\cdot\theta)|C(\theta)|\). A critical point of \(v\) means a point at which its real differential has rank less than two. Every nondegenerate critical point of \(A\) where \(C\ne0\) gives one real analytic branch of critical points of \(v\) extending to infinity. Every such branch over a compact zero-free angular region accumulates only at critical directions of \(A\). A simple zero of the complex function \(C\) has a whole angular neighborhood free of critical points at sufficiently large radius.

There is always exactly one branch approaching \(d\). In the coordinates \(x=Ld+y\), \(y\perp d\), it satisfies
\[
 y=-k^{-1}\operatorname{Im}\nabla_{S^2}\log C(d)+O(L^{-1}).
\]
If all zeros of \(C\) are simple and all the critical points of \(A\) on \(\{C
e0\}\) are nondegenerate, these branches exhaust the critical set outside a ball. Their gradient indices on the small positive levels of \(|s|\) sum to \(2-\#C^{-1}(0)\).

## proof

Put \(t=1/r\) and \(C_t(\theta)=r e^{-ikr}s(r\theta)\). The real-source representation on the compact wall gives an analytic function of \(t,\theta\) near \(t=0\), with \(C_0=C\). Indeed the distance in the kernel is \(r\sqrt{1-2t\theta\cdot y+t^2|y|^2}\) and subtracting \(r\) removes the simple pole in its phase uniformly over the source. The true optical identity is \(\operatorname{Im}F(d)=k\|F\|_2^2/(16\pi^2)>0\). It follows by integrating the Dirichlet flux on an enclosing sphere and using the incident plane and the outgoing expansion. Vanishing of \(F\) would give \(s=0\) throughout the own exterior and contradict the Dirichlet trace.

Where \(C\ne0\), \(\rho=|s|=t|C_t|\) gives a local radial coordinate down to \(\rho=0\). Rank drops precisely when the phase of \(s/p=v-1\) is critical on the surface of constant \(\rho>0\). With a local phase lift and \(t=t(\rho,\theta)\), that phase multiplied by \(\rho\) is
\[
 k(1-d\cdot\theta)|C_t(\theta)|+\rho\arg C_t(\theta).
\]
This extends analytically to \(A\). The implicit function theorem gives the branches and compactness excludes additional limiting directions where the gradient of \(A\) is nonzero. At \(d\) its Hessian is \(k|C(d)|\) times the round metric. The order-\(\rho\) angular gradient of the first term still vanishes at \(d\), since \(1-d\cdot\theta\) vanishes to order two. The angular displacement to first order is therefore \(-\rho\nabla\arg C(d)/(k|C(d)|)\). Using \(r=|C_t|/\rho\) gives the stated transverse limit.

At a simple complex zero \(\theta_0\), the two real coordinates \(u=C_t(\theta)\) have a local analytic inverse \(\theta(t,u)\). Write \(f(t,u)=k(1-d\cdot\theta(t,u))\). The optical identity gives \(\theta_0\ne d\) and hence \(f(0,0)>0\). Now \(s/p=tu\exp(if/t)\). At \(u=0\) its two \(u\)-derivatives have real rank two. At \(u=\lambda e^{i\alpha}\ne0\), take the \(\lambda\)-derivative with \(\rho=t\lambda\) and \(\alpha\) fixed. The phase derivative is
\[
 \rho^{-1}\bigl(f-t f_t+\lambda \partial_\lambda f\bigr)>0
\]
in a fixed neighborhood of \((0,0)\). This proves the assertion even for directions tending to the moving zero of \(C_t\). A simple zero contributes index \(+1\) to the angular gradient of \(A\) on its surrounding small circle, since its leading model is a positive multiple of the norm of an invertible real linear image. Removing these disks and applying the index formula on \(S^2\) gives the count.

# Proposition 101. The position and pressure on a regular zero wall from one-sided phase critical values

## statement

Let \(S\) be a smooth zero face of the true field, let \(\nu\) point to a known fluid side and put \(q=\partial_\nu U\). Suppose \(q(x)\ne0\). For real \(\beta\in\mathbb R^3\), assume \(x\) is a nondegenerate critical point on \(S\) of the local phase \(\arg q-\beta\cdot x\). On the nearby fluid-side levels \(|U|=\rho>0\), the phase \(\arg(e^{-i\beta\cdot X}U(X))\) has a critical point \(X(\rho,\beta)\) and a smooth local critical value \(C_*(\rho,\beta)\) down to zero. They satisfy
\[
 \nabla_\beta C_*=-X,\qquad
 C_*(0,\beta)=\arg q(x)-\beta\cdot x,\qquad
 \partial_\rho C_*(0,\beta)=-\frac{\beta\cdot\nu(x)}{|q(x)|}.
\]
Every nonzero-pressure point with nonzero Gaussian curvature admits such a \(\beta\) with \(\beta\cdot\nu\ne0\). The weights are applied to the given total field. One physical illumination suffices.

## proof

In normal coordinates \(U(x+h\nu)=hq(x)(1-Hh/2)+O(h^3)\), where \(H=\operatorname{div}_S\nu\) is real. This follows from the Helmholtz equation and the zero tangential trace. Thus \(h=\rho/|q|+O(\rho^2)\) and \(\arg U(x+h\nu)=\arg q(x)+O(\rho^2)\). The phase on the new surface is \(\arg q-\beta\cdot x-\rho(\beta\cdot\nu)/|q|+O(\rho^2)\), with smooth remainders. Nondegeneracy continues its critical point. When differentiating its value, the displacement tangent to the level surface makes zero contribution. This proves both derivative formulas, with the first one exact also for \(\rho>0\). Take \(\beta=\nabla_S\arg q+c\nu\). The leading term of the surface Hessian as \(|c|\) increases is a nonzero scalar multiple of \(c\) times the second fundamental form. This gives the final assertion.

On a side accessible from the unbounded component of \(\{U\ne0\}\), a compact outgoing collar segment and a compact nonzero path from its end to a far sphere have a positive minimum away from the wall. Thus sufficiently small positive levels on this side can be reached in the component of \(\{|U|>\rho\}\) selected at infinity. Before a first possible contact with any competing material, both fields agree there. The contact would have field zero, which excludes it. A smooth virtual wall surrounding a smaller material can have exactly this same outside branch of critical values.

# Proposition 102. Smooth crossing at a complete circular seam need not give analytic continuation of the two local phases

## statement

At every \(k>0\) there is a local Helmholtz field around a whole circular edge, on the union of the exterior sides of two smooth walls meeting at right angles. Its two real phases are independent. Both full local Dirichlet traces vanish, and each real phase has finite order at each edge point. The exposed wall germ at every point of the circle fails to be subanalytic, and the field has no free continuation through any edge point. The assertion concerns the Helmholtz fields near the seam.

## proof

Take cylindrical coordinates \((r,\phi,z)\) near \(r=R>0,z=0\), and put \(w=r-R+iz\). For a nonzero integer \(m\), \(r^{-1/2}e^{im\phi}u(r,z)\) solves Helmholtz if
\[
 \Delta_{r,z}u+V(r)u=0,\qquad V(r)=k^2+(1/4-m^2)/r^2 .
\]
A real analytic solution is \(u_0=f(r)\sin z\), where \(f''+(V-1)f=0\), \(f(R)=0\) and \(f'(R)=1\). Its two meridian zero curves are the coordinate axes through \(w=0\).

Enlarge the closed sector \(\pi/2\le\arg w\le2\pi\) by a small fixed angle at both ends, keeping its width less than \(2\pi\). On this sector use \(G(w)=\exp(-e^{5\pi i/16}w^{-1/4})\) with the indicated argument. Its modulus is at most \(\exp(-c|w|^{-1/4})\) for some \(c>0\). With an independent complex variable \(\eta\) in a small disk solve
\[
 H(w,\eta)=G(w)-\frac14\int_0^w\int_0^\eta
           V\bigl(R+(s+t)/2\bigr)H(s,t)\,dt\,ds .
\]
On radial segments the \(n\)-th iterated term is bounded by \(|G(w)|(M|w\eta|/4)^n/(n!)^2\), where \(M\) bounds \(|V|\). Here \(|G|\) increases with radius on each ray. The convergent holomorphic series gives \(4H_{w\eta}+VH=0\) and \(H-G=O(|w\eta|\,|G|)\). Thus \(h=\Re H(w,\bar w)\) solves the required real meridian equation. Cauchy estimates on disks of radius proportional to \(|w|\) inside the enlarged sector give smooth flatness at zero, with every derivative, on a slightly smaller sector still containing all four rays.

For the sole purpose of specifying the two walls, extend \(h\) smoothly through the unused angular sector with a cutoff equal to one near the prescribed rays and the original closed sector. On the real polar blowup \((u_0+h)/|w|^2\) has limiting angular function \(\cos\theta\sin\theta\). All four angular zeros are simple. The four resulting arcs differ to infinite order from the corresponding rays, since \(h\) is flat and \(u_0\) has the exact axes. Join opposite arcs to obtain two smooth transverse curves. Choose their material sides so that their common material is the deformed first quadrant. In a sufficiently small meridian disk their entire fluid union stays in the sector where \(h\) solves the equation. Revolving the curves gives the asserted complete seam. Its actual local field is \(r^{-1/2}e^{im\phi}(u_0+h)\), smooth from each own fluid. Each real quadrature has order two or three at an edge point, according to whether its azimuthal factor is nonzero or has a simple zero there.

On the negative real ray \(u_0=0\), and \(h=\Re G+O(|w|^2|G|)\). The argument of \(G\) is \(-\sin(\pi/16)|w|^{-1/4}\), so the sign of \(h\) changes infinitely often, while \(h\) is analytic on the punctured ray. The exposed zero curve has infinitely many isolated intersections with this line tending to the seam. A one-dimensional subanalytic subset of a compact interval cannot have this behavior near an interior point. A free continuation would give an analytic restriction to the line with zero Taylor series and nonzero values arbitrarily close. This also proves the failure of continuation.

The rotational factor rules out this field as a global original counterpair. If it agreed with a physical single-plane total on a fluid open set, \((\partial_\phi-im)U=0\) would continue to the whole connected own exterior. The angular derivative of the outgoing wave on far spheres centered on the axis is \(O(1/r)\), while the prescribed unit plane cannot have the nonzero azimuthal weight \(m\). The example isolates the additional role of radiation in a crossing argument.

# Proposition 103. A real surface source modulated by the prescribed plane is determined by its far field

## statement

Let \(\Gamma=\partial D\) be a complete original wall. For \(\beta\in\mathbb R^3\setminus\{0\}\), the far field of \(e^{i\beta\cdot y}a(y)\,dS_y\) determines the real density \(a\in H^{-1/2}(\Gamma;\mathbb R)\) if
\[
 |k^2-|\beta|^2|\le\sqrt{\lambda_{\rm cl}(D)},\qquad
 \lambda_{\rm cl}(D)=\inf_{0\ne f\in H^2_0(D)}
              \frac{\|\Delta f\|_2^2}{\|f\|_2^2}.
\]
This holds for \(\beta=kd\) at every positive frequency. Equivalently, the real and imaginary parts of \(e^{ik(\theta-d)\cdot x}\), for all \(\theta\in S^2\), have real linear span dense in \(H^{1/2}(\Gamma;\mathbb R)\). At an interior Dirichlet eigenfrequency no nonzero eigenfunction has its whole conormal equal to \(p\) times a real function up to a constant phase.

## proof

Write \(t=|\beta|,\ n=\beta/t,\ c=k^2-t^2,\ \mu=a\delta_\Gamma\). It suffices to consider zero far field. The outgoing single layer \(u\) with \((\Delta+k^2)u=-e^{i\beta\cdot x}\mu\) then vanishes on the connected exterior by Rellich's lemma and unique continuation. Local elliptic regularity gives \(u\in H^1_{\rm loc}\), since the surface trace formula gives \(\mu\in H^{-1}\). The real functions \(h,g\) defined by \(h+ig=e^{-i\beta\cdot x}u\) are compactly supported and satisfy on all of space
\[
 (\Delta+c)h-2t\partial_n g=-\mu,\qquad
 (\Delta+c)g+2t\partial_n h=0.
\]
Integration of the second equation along lines parallel to \(n\) gives a compactly supported solution of \((\Delta_\perp+c)\int g\,ds=0\), which vanishes by the Fourier transform. Hence the primitive \(G(b,s)=\int_{-\infty}^s g(b,\sigma)\,d\sigma\) has compact support. Integrating the same equation once and substituting into the first gives
\[
 G_n=g,\qquad (\Delta+c)G=-2t h,\qquad
 PG:=((\Delta+c)^2+4t^2\partial_n^2)G=2t\mu .
\]
The second identity gives \(G\in H^3\) by the Fourier transform. In the exterior \(G\) satisfies \((\Delta+c)G=0\) and vanishes near infinity. It vanishes throughout that exterior. In particular \(G\) and its gradient have zero trace on \(\Gamma\), and \(G|_D\) belongs to \(H^2_0(D)\).

Set \(I=\|\Delta G\|_2^2,\ J=\|\nabla G\|_2^2,\ B=\|G\|_2^2,\ N=\|G_n\|_2^2\). Both \(G\) and \(x\cdot\nabla G\) pair to zero with \(\mu\). Integration by parts on all of space gives
\[
 I-2cJ+c^2B-4t^2N=0,\qquad
 \tfrac12 I+cJ-\tfrac32 c^2B+2t^2N=0 .
\]
For the second formula use \(\Delta(x\cdot\nabla G)=x\cdot\nabla\Delta G+2\Delta G\). Compact support and the established \(H^3\) regularity justify each pairing by approximation. Addition of half the first identity to the second gives \(I=c^2B\). For a nonzero \(G\) this requires \(c^2\ge\lambda_{\rm cl}(D)\).

At equality the variational equation is \(\Delta^2G=\lambda_{\rm cl}G\) in \(D\). The traces of both \(G\) and \(\Delta G=-cG-2th\) vanish. For the positive Dirichlet Laplacian \(L\) on the smooth domain this gives \(G\in{\rm Dom}(L^2)\) and \(L^2G=\lambda_{\rm cl}G\). Indeed \(G\in{\rm Dom}(L)\) and \(-\Delta G\in H^1_0(D)\) has distributional Laplacian in \(L^2(D)\). Positivity and the spectral expansion imply \(LG=\sqrt{\lambda_{\rm cl}}G\). The additional zero normal trace gives a compactly supported free Helmholtz eigenfunction by zero extension, which must vanish. Thus \(G=0\) throughout the stated range, and the displayed equations give \(a=0\). The density conclusion follows by real duality and the single-layer far-field formula. Extending an interior eigenfunction by zero identifies its conormal with a silent layer up to sign, proving the last assertion.

# Proposition 104. The complete modulated conormal has full real rank in a crossing comparison chamber

## statement

Let \(E\) be the unbounded common fluid of an actual matched crossing pair \(A,B\) with a true exposed transverse intersection, and \(Q\) any nonempty component of \(G_A\setminus\overline E\), or its counterpart on the \(B\) side. For the complex Dirichlet eigenspace \(\mathcal E_Q=\ker(-\Delta_{D,Q}-k^2)\) on \(H^1_0(Q)\), and zero extension \(e^0\), the real-linear map
\[
 e\longmapsto\Im\!\left[\bar p(\Delta+k^2)e^0\right]
\]
is injective. Its real rank equals \(2\dim_{\mathbb C}\mathcal E_Q\). This includes chambers with irregular boundaries and with hidden common fluid.

## proof

The same conclusion holds for any bounded open \(Q\) whose boundary lies in the closure of an unbounded connected open set \(Y\) disjoint from \(\bar Q\). For an element in the kernel, \(\mu=-\bar p(\Delta+k^2)e^0\) is a real \(H^{-1}\) distribution supported on \(\partial Q\). Apply the whole-space construction in Proposition 103 to \(h+ig=\bar p e^0\), with \(c=0,\ t=k,\ n=d\). The compact primitive \(G\in H^3\) is harmonic on \(Y\) and hence vanishes there. Continuity gives \(\nabla G=0\) on \(\partial Q\). For any center \(x_0\), the real compact \(H^2\) function \(\phi=(x-x_0)\cdot\nabla G\) therefore annihilates \(\mu\). Indeed the functions \({\rm sgn}(\phi)(|\phi|-\varepsilon)_+\) have supports at positive distance from \(\partial Q\) and converge to \(\phi\) in \(H^1\), by the Sobolev chain rule and vanishing of the weak gradient almost everywhere on a level set. Mollification away from \(\partial Q\) then justifies the pairing. The dilation identity from Proposition 103 gives
\[
 0=2k\langle\mu,\phi\rangle
   =\tfrac12\|\Delta G\|_2^2+2k^2\|\partial_d G\|_2^2 .
\]
It follows that \(G=e^0=0\).

For the chamber in the statement, \(\partial Q\subset\bar A\cup\bar E\). A true exposed transverse edge gives an adjacent open patch of \(\partial A\) contained in \(G_B\), with its exterior half-neighborhood in \(E\). A sufficiently small ball about an interior point of that patch lies in \(\bar A\cup\bar E\), misses \(\bar Q\), and joins \(A\) to \(E\). Their connectedness places both in the same unbounded open component \(Y\) of \(\mathbb R^3\setminus\bar Q\). Its closure contains \(\partial Q\). Interchanging \(A,B\) proves the other case. The rank follows from real-linear injectivity.

For strict nesting \(A\Subset B\), the inner material can contribute to the same identity. If a nonzero shell mode has real \(\mu\), its primitive in \(A\) satisfies \(\Delta G=G_d=0\). The displayed positive quantity is supplied entirely by the pairing on \(\partial A\), since \(\nabla G=0\) on \(\partial B\). For a general complex pressure the construction has a second source in the equation for \(g\). No implication that the actual pressure is real after multiplication by \(\bar p\) follows from equality of the original columns.

# Proposition 105. Uniformly sublinear high-frequency extent for competitors of one fixed body

## statement

Fix an original body \(A\) and a coordinate origin. Then
\[
 \lim_{k\to\infty}\ \frac{1}{k}
 \sup_{\substack{d\in S^2,\ B\ {\rm original}\\F_B(\cdot;d,k)=F_A(\cdot;d,k)}}
 \max_{x\in\bar B}|x|=0 .
\]
This holds for trapping references and for varying competitors without common geometric bounds. Each equality uses just the prescribed plane of that experiment. The full auxiliary argument and its independent review are retained in [reference 449](../../../data/cb3d/original.refs/449_author_downstream_sublinear_full_proof.md) and [reference 450](../../../data/cb3d/original.refs/450_author_downstream_sublinear_independent_native.json).

## proof

Suppose there is a violating sequence \(k_j\to\infty\). Rotate the coordinates of each experiment so that its true incident direction is vertical, and write \(x=(v,z)\). The fixed-reference extent estimate and its upstream refinement in reference 449 bound \(|v|\) and \((-z)_+\) by \(C(1+\sqrt{k_j})\), and \(|x|\) by \(C(1+k_j)\). There is therefore a compact interval \(I\) of positive length strictly between zero and the lower limit of the maximal forward height divided by \(k_j\), after extraction. A source \(f_j\) supported in a fixed housing ball represents the actual outgoing field outside the ball and has \(\|f_j\|_2\le C(1+k_j)\). This is the outer cutoff commutator of the free field on an annulus in reference 424.

Let \(Q_j=G_{A_j}\setminus\overline E_j\), where \(A_j\) denotes the rotated reference and \(E_j\) the unbounded common fluid. We use the following two slice estimates, proved in reference 449, steps 58-NR10 and 58-NR11. For \(t=z/k_j\) in \(I\), the whole section of \(Q_j\) meets a fixed transverse disk, whereas its area in every disk of fixed radius tends uniformly to zero. For the first estimate one uses the vanishing of the flux of \(\Im(\bar U_{A_j}\nabla U_{A_j})\) through each section: the lateral boundary in this range is a true zero face, and the room is bounded. Along a transverse radial interval avoiding the axis, the Green phase has derivative \(k_j\rho/\sqrt{z^2+\rho^2}\); integration by parts has purely imaginary endpoint terms because the total field vanishes at both ends. Thus the entire section cannot lie far from the axis. For the area estimate, the flux bounds the squared integral of the demodulated field on the section by \(O(k_j^{-1})\). In a translated fixed disk, compact-source expansion gives a quadratic chirp times a Fourier transform, with a possible additional linear phase. A bounded linear frequency gives a nonidentically-zero analytic limiting total. An unbounded one gives equidistribution of its phase with a uniformly small fraction of each cycle at near-zero modulus. Either case excludes positive limiting area. These estimates apply to the entire actual room, including any hidden fluids.

The functions
\[
 w_j(v,t)=e^{-ik_j^2t}U_{A_j}(v,k_jt)
\]
converge along a subsequence, locally holomorphically around positive-time real cylinders, to
\[
 W(v,t)=1+\frac{1}{4\pi t}\int_{\mathbb R^2}
                     e^{i(v-y)\cdot(v-y)/(2t)}\,\rho(y)\,dy .
\]
Indeed the transverse projections of \(k_j^{-1}e^{-ik_j y_3}f_j(y)\,dy\) are disk-supported and bounded in \(L^2\) by Cauchy–Schwarz on the vertical fibers. Their weak limit \(\rho\) has compact support and is in \(L^1\). The physical Green root at positive \(t\) expands uniformly on the indicated complex neighborhoods as \(k_jt-y_3+|v-y_\perp|^2/(2k_jt)+O(k_j^{-2})\), with the square interpreted bilinearly there.

Write \(W^\sharp(v,t)=\overline{W(\bar v,\bar t)}\) and let \(C\) be the union of common complex hypersurface components of \(W,W^\sharp\). At every \(t\in I\), the two slice estimates give actual room boundary points converging to some \((v_t,t)\) in a fixed compact real box, along a further subsequence. Choose a real line direction at that point on which neither limit germ vanishes identically and which is transverse to the tangent planes at the countably many selected smooth boundary points. Isolate the central slice zero in a disk and shrink the two-coordinate base. The disk boundary avoids both limit functions and their approximants. The monic polynomials of their zeros inside the disk converge coefficientwise by contour integration and Newton's identities. At every sufficiently late index the physical zero patch projects to a real open base set; hence the two monic polynomials have resultant identically zero. The same holds in the limit. Monicity, local factorization, and the isolated central root give a common hypersurface factor through \((v_t,t)\). In particular the real locus of \(C\) projects onto all of \(I\).

We prove this projection impossible. In each real coordinate ball the reduced product of the common hypersurface factors has a local defining function \(g\) real on the real slice: prepare in a real regular direction and use the monic squarefree common factor, invariant under conjugation. The units relating these local equations on overlaps have constant sign on connected overlap pieces. Their signs define a double cover over \(\mathbb R^2\times(0,\infty)\), which is trivial. Orient the signs positively for all large times, where \(|W-1|\le\|\rho\|_1/(4\pi t)<1\). The resulting negative open set \(N\) is spatially bounded on each compact positive-time slab. Indeed the Fourier transform of \(e^{i|y|^2/(2t)}\rho(y)\) tends uniformly to zero at transverse infinity on that slab and all subsequent times up to the zero-free slab. Every boundary point of \(N\) is a zero of \(W\).

The free Schrödinger equation \(2iW_t+\Delta_vW=0\) makes \((\Im(\bar W\nabla_vW),|W|^2)\) divergence free in spacetime. This vector also vanishes on \(\partial N\). Its restriction by zero to \(N\) is divergence free: approximate the indicator inside by the distance to \(N^c\) divided by \(\varepsilon\) and truncated at one. The vector is \(O(\varepsilon)\) on the shrinking transition strip on compact tests, by local Lipschitz continuity. Thus \(\int_{N_t}|W|^2\,dv\) is distributionally constant and vanishes at late times. Analyticity forces \(N\) empty. In particular no real point of a local defining function \(g\) can be a sign-changing regular zero.

If the real divisor projected onto \(I\) in the compact box, finite real-analytic stratification there would supply a local analytic section \(v=v(t)\). Shrink to an interval on which the finite spatial order \(m\ge1\) of \(W\) is constant. In coordinates centered on the moving section, differentiation in time lowers spatial order by at most one. The lowest spatial term \(P_m\) is consequently harmonic by the Schrödinger equation. The initial polynomial of \(g(\cdot,t)\) at the section is nonconstant and divides both \(P_m\) and \(P_m^\sharp\). No entire spatial slice vanishes since the total tends to one at transverse infinity. Write \(P_m=a(x+iy)^m+b(x-iy)^m\). For \(|a|\ne|b|\), its span with its sharp contains both coprime monomials, ruling out a common factor. For \(|a|=|b|\), it is a constant times a product of distinct real linear forms. The nonconstant initial factor of \(g\) is then also such a product. On every sufficiently small positive-radius circle its simple angular roots persist, by the implicit function theorem after division by the radius to the initial degree. This gives a regular sign-changing real point of \(g\), which was excluded. The contradiction proves the claim.

The limiting argument depends on a single fixed reference as frequency tends to infinity. A simultaneous similarity of an arbitrary putative matched pair leaves its dimensionless size unchanged and supplies no such sequence.

# Proposition 106. A size bound on one material determines it against competitors of every size

## statement

Let \(A\) be an original material contained in a closed ball of radius \(1/k\). For the prescribed unit plane its scattered field satisfies \(|s_A|<0.93\) outside the concentric ball of radius \(3/k\). Every original material giving that complete column is \(A\).

## proof

Translate the center to the origin, remove the constant unit translation phase, and use \(kx\) as spatial coordinate. Write \(k=1\) for the normalized problem. Suppose first that \(\bar A\Subset B_1\). On the unit sphere use \(p\) also for the incident trace, \(v\) for the scattered trace and \(T\) for the outgoing Dirichlet-to-Neumann operator with radially increasing normal. Let \(\Lambda_A\) be the interior Dirichlet-to-Neumann operator in \(B_1\setminus\bar A\) with the sound-soft condition on \(A\), and let \(\Lambda_0\) be the interior operator of the free unit ball. For a prescribed complex trace the free interior solution minimizes \(\int(|\nabla u|^2-|u|^2)\), because \(\lambda_1(B_1)=\pi^2>1\). Zero extension through \(A\) restricts the admissible class in this minimum. Thus \(M=\Lambda_A-\Lambda_0\) is nonnegative and self-adjoint as a boundary form. Exact matching at the unit sphere gives
\[
 M(p+v)=-(P-iQ)v,\qquad P=\Lambda_0-\Re T,\quad Q=\Im T.
\]
Here the real and imaginary parts are the diagonal spherical multipliers. For the inner product anti-linear in the first entry, positivity gives
\[
 \|v\|_P^2\le-\Re\langle (I+iP^{-1}Q)p,v\rangle_P,\qquad
 \|v\|_P\le\|(I+iP^{-1}Q)p\|_P.
\]

Write \(j_l,y_l,h_l=j_l+i y_l\) for the spherical Bessel, Neumann and outgoing Hankel functions. At argument one the Wronskian gives \(P_l=-y_l/(j_l|h_l|^2)>0\) and \(Q_l=1/|h_l|^2\). The signs also follow from the estimates below. In degree \(l\) the plane trace has squared coefficient norm \(4\pi(2l+1)j_l^2\). At radius \(r\) the outgoing propagator of that trace multiplies each harmonic by \(h_l(r)/h_l(1)\). The squared norm of evaluation on the degree-\(l\) harmonic space is \((2l+1)/(4\pi)\). Cauchy–Schwarz in the \(P\) norm now gives
\[
 |s_A(r\theta)|^2\le S V(r),\qquad
 S=\sum_{l\ge0}w_l,\quad V(r)=\sum_{l\ge0}w_l|h_l(r)|^2,\quad
 w_l=(2l+1)\frac{j_l(1)}{-y_l(1)}.
\]
In particular \(V(r)\le V(3)\) for \(r\ge3\). Indeed \(B_l(r)=|rh_l(r)|^2\) is an even polynomial in \(1/r\) with constant one by the finite Hankel expansion. The radial equation gives
\(B_l'''+4(1-L/r^2)B_l'+4LB_l/r^3=0\), \(L=l(l+1)\). Its coefficients obey \(c_{m+1}=(2m+1)(L-m(m+1))c_m/[2(m+1)]\) and are nonnegative.

For explicit bounds the alternating series yields \(0<j_l(1)\le1/(2l+1)!!\). Put \(Y_l=-y_l(1)/(2l-1)!!\). Then \(Y_0=\cos1,\ Y_1=\sin1+\cos1\) and
\[
 Y_{l+1}=Y_l-\frac{Y_{l-1}}{(2l-1)(2l+1)}.
\]
Use \(0.54<\cos1<0.55\) and \(0.84<\sin1<0.85\). Starting with \(Y_2>1.196\), the sum of all subsequent decrements is at most \(1.4/6\) by induction and telescoping. Thus \(Y_l>0.95\) for \(l\ge2\), while \(w_0<1.58,\ w_1<0.675\). For \(l\ge2\) we have \(w_l\le(20/19)/[(2l-1)!!]^2\), giving \(S<2.38\). At \(r=3\) the first three squared Hankel moduli are \(1/9,10/81,13/81\). In the finite Hankel polynomial the coefficient of degree \(l-s\) in absolute value divided by the top coefficient is \(2^s(l)_s/[(2l)_s s!]\le1/s!\), where \((l)_s\) is a falling factorial. Consequently \(|h_l(r)|\le(2l-1)!!e^r/r^{l+1}\). The contribution of \(l\ge3\) to \(V(3)\) is less than \((20/19)e^6(9/8)3^{-8}<0.074\). We obtain \(V(3)<0.354\), hence \(S V(3)<0.93^2\). The bound extends to a material touching the unit sphere by smooth dilation from \((1-\epsilon)A\). The uniform estimates survive convergence of its exterior fields on \(r\ge3\), pointwise at every such point.

If another original \(B\) has the same far field, its material is contained in the closed radius-three ball. Otherwise an outward ray started in \(B\) outside that ball has a last contact with \(\bar B\). Rellich equality on the unbounded common fluid and the true trace on \(B\) give \(U_A=0\) at that contact, whereas \(|s_A|<1\). Let \(O\) be the unbounded common fluid. If the two materials differ, after a possible interchange \(E=G_A\setminus\bar O\) contains a nonempty open part of \(B\). Its boundary carries zero \(U_A\), from the true wall of \(A\) or from the common exterior limit at \(\partial B\). The restriction to \(E\) belongs to \(H^1_0(E)\). Truncation by \((1-\epsilon/|U_A|)_+U_A\) gives compact support in \(E\) and strong \(H^1\) convergence, followed by interior smoothing. Unique continuation makes its norm positive. Testing its equation and extending by zero to \(B_3\) gives Rayleigh quotient one, contradicting \(\lambda_1(B_3)=\pi^2/9>1\). This reasoning applies also when the common fluid has bounded components.

# Proposition 107. Negative transmitted current through a single genuine sound-soft body

## statement

At the prescribed \(k,d\) there is a smooth finite solid torus of revolution whose total current has strictly negative flux in direction \(d\) through the cross-section of its axial tunnel. The construction can lie inside a ball of radius \(1/k\).

## proof

Normalize \(k=1,d=e_3\). First use a filled sphere of radius \(a\). Its north and south material-outward pressure derivatives at axial incidence are
\[
 q_\pm=-\frac{i}{a^2}\sum_{l\ge0}(2l+1)\frac{(\pm i)^l}{h_l(a)}.
\]
This follows by differentiating the regular-minus-outgoing radial solution in each degree and taking its Wronskian. At \(a=1\), put \(H_l=a e^{-ia}h_l(a)\). Starting at \(H_0=-i,\ H_1=-1-i\), use \(H_{l+1}=(2l+1)H_l-H_{l-1}\). The sums through \(l=8\) of \((2l+1)(-i)^l/H_l\) and \((2l+1)i^l/H_l\), respectively, lie in the rectangles
\[
 (2.365,2.367)+i(1.427,1.430),\qquad
 (-0.192,-0.189)+i(-0.884,-0.880).
\]
These bounds use rational arithmetic with the displayed recurrence. Since \(|H_{l+1}|\ge2l|H_l|\) for \(l\ge1\), each remaining absolute tail is less than \(3\cdot10^{-6}\). The common prefactor therefore gives \(\Im(\bar q_-q_+)<0\). By continuity choose a radius slightly below one with the same strict inequality.

Flatten the two polar caps on a smaller disk each, leaving fixed horizontal faces and an axial solid cylinder between them. This can be done within the unit ball. A cutoff at polar radius \(\delta\) changes graph height by \(O(\delta^2)\), slope by \(O(\delta)\) and preserves a uniform second derivative bound. The collar diffeomorphisms tend to the identity in \(C^{1,\alpha}\), \(\alpha<1\). Pullback of the bounded-housing outgoing problem gives strong \(H^1\) convergence by operator perturbation. Uniform boundary gradient estimates in these \(C^{1,\alpha}\) charts give \(C^1\) convergence at the poles. Choose one such smooth filled material \(K\) with \(\Im(\bar q_-q_+)<0\) for its actual two conormals. Write \(L>0\) for the distance between the flat faces.

Open a cylindrical bore of radius \(\epsilon\) between the faces. Pull each true mouth trace \(a_\pm\) back to the unit disk \(B\). In unit-disk Dirichlet modes \(\phi_m\) of eigenvalues \(\lambda_m\), the tube map from the two end values to its outward derivatives has diagonal entries \(\gamma_m\coth(L\gamma_m)\) and off-diagonal entries \(-\gamma_m\operatorname{csch}(L\gamma_m)\), where \(\gamma_m=(\lambda_m/\epsilon^2-1)^{1/2}\). The exterior of the filled body contributes exactly \(q_K+\Lambda_E a\), with its full outgoing map and zero extension from the two mouths. With the normals just given the trace equation is \((T_{\rm tube}-\Lambda_E)a=q_K\).

After pullback and multiplication by \(\epsilon\), the left operator converges in form norm to two copies of
\[
 M=\sqrt{-\Delta_B^D}+r_B |D_{\rm flat}|e_0 .
\]
The first term is the spectral square root on the unit disk and the second restricts the flat multiplier of symbol \(|\xi|\) on its zero extension. Use the trace norm consisting of the sum of these two energies. Tube convergence follows from the exact multipliers, uniformly in \(m\). On a flat cap the outgoing map is \(-|D_{\rm flat}|\) modulo an operator bounded on \(L^2\) for localized traces. To see this directly, use the half-space extension with Fourier multiplier \(\exp[-t\sqrt{1+|\xi|^2}]\), multiplied by a cutoff supported on the flat chart and equal to one at the mouth. Its Helmholtz residual is bounded in volume \(L^2\) by the trace \(L^2\) norm. Derivatives of the cutoff meet only kernels spatially separated from the trace support or at positive normal distance. The zero-Dirichlet outgoing correction has a local \(H^2\) bound and hence bounded \(L^2\) normal trace. The difference of the two flat boundary multipliers is bounded on \(L^2\). This also controls the cross-cap remainder. Under the two equal planar scalings an \(L^2\) operator norm bound stays bounded before multiplication by \(\epsilon\). These remainders tend to zero. The limit \(M\) is coercive. It follows that \(a_\pm/\epsilon\to q_\pm H\) in the trace spaces, \(H=M^{-1}1\). This \(H\) is nonnegative and nonzero. Both quadratic energies are minima of Dirichlet energies of harmonic extensions into a half-tube and a half-space respectively. Taking the absolute value of the real minimizing extensions cannot increase either energy or the functional with linear term \(-\int_B H\). Strict convexity and the nonzero load give the assertion. Thus \(c_1=\int_B H\phi_1>0\) with the positive disk ground state.

Writing \(a_{\pm,m}\) for the true modal traces, the exact positive-\(z\) current flux is
\[
 \Phi_\epsilon=\epsilon^2\sum_m
 \gamma_m\operatorname{csch}(L\gamma_m)\Im(\bar a_{-,m}a_{+,m}).
\]
This follows from the axial derivative at the lower mouth. After division by \(\epsilon^4\gamma_1\operatorname{csch}(L\gamma_1)\), the ground term tends to \(c_1^2\Im(\bar q_-q_+)<0\). The normalized trace norms are bounded, and the largest ratio of a higher-mode coefficient to the ground coefficient tends to zero exponentially since \(\lambda_2>\lambda_1\).

Fix one finite bore with the strict sign. Round its two circular rims axisymmetrically in shrinking neighborhoods, away from its middle cross-section. The zero-extended Dirichlet spaces converge in the enclosing ball. Every compact subset of the old material interior eventually stays solid and the old solid is Lipschitz, giving the weak condition. For recovery, cut off shrinking tubes about the two circles with logarithmic radial cutoffs of energy tending to zero and use smooth approximation on the fixed Dirichlet domain. The outgoing energy identity, compactness and connected exterior uniqueness give convergence of the true solutions. Fixed-domain boundary regularity on the unchanged middle cylindrical wall and interior regularity give convergence of the middle flux. A sufficiently small finite rounding therefore has the required negative flux and connected genus-one material, full wall and exterior. Scaling by \(1/k\) and rotating \(e_3\) to \(d\) preserves the incident coefficient and multiplies the flux by \(1/k\).

# Proposition 108. Complete shielding by the stationary current is compatible with a singleton hard fiber

## statement

One prescribed-plane datum with a singleton original sound-soft fiber has a continuum of strictly enclosing smooth real Robin realizers. Every through trajectory of the actual stationary current misses a full collar of the unique hard material.

## proof

Use Proposition 107 within the housing of Proposition 106. In meridian coordinates \((\rho,z)\) the actual current \(J=\Im(\bar U\nabla U)\) has no azimuthal component. Extend it by zero in material. The true full trace is zero, hence \(\partial_\rho(\rho J_\rho)+\partial_z(\rho J_z)=0\) distributionally. The globally defined function
\[
 \Psi(\rho,z)=\int_0^\rho rJ_z(r,z)\,dr
\]
satisfies \(\Psi_\rho=\rho J_z,\ \Psi_z=-\rho J_\rho\). It vanishes on the axis and equals \(c=\Phi_\epsilon/(2\pi)<0\) on the whole meridian material, as seen by integrating across the bore. When \(|z|\) is large we have \(J_z>k/2\) everywhere on that radial line. For bounded \(|z|\) the positive outer part of the integral dominates as \(\rho\to\infty\). Thus every sublevel at \(t<0\) is bounded away from infinity and, when nonempty, from the axis.

Choose a regular value \(c<t<0\). The compact level lies in the smooth free region and consists of finitely many meridian circles. The sublevel component containing the entire material has an outer Jordan boundary at this level. Its filled disk stays in \(\rho>0\), strictly encloses the meridian material, and revolves into a smooth solid torus with connected complete wall and exterior. The outer hulls nest strictly for distinct regular values. At each such boundary \(\Sigma\), \(J\) is nonzero and tangent. Hence \(U\ne0\) there, and \(\sigma=\partial_\nu U/U\) is real and smooth. On the whole exterior the given \(U\) solves the real Robin condition \(\partial_\nu U=\sigma U\), with the original plane and full far field. The outgoing homogeneous Robin problem has only zero solution by flux and Rellich. Uniqueness for the current ODE prevents crossing \(\Sigma\) in either time direction, so the entire hard body lies behind a positive-clearance invariant surface. Proposition 106 identifies the unique sound-soft realizer of this same datum. The argument for a compact enclosing current surface uses the axial meridian integral.

# Proposition 109. The physical amplitude to second order in the Newtonian capacity

## statement

Let \(a=\operatorname{cap}_N(\bar A)\), with Newton kernel \(G(x)=1/(4\pi |x|)\). Let \(\lambda\) be the positive equilibrium measure of \(\bar A\). For \(ka\) sufficiently small, put \(p(x)=e^{ikd\cdot x}\), \(f(x)=e^{-ik\theta\cdot x}\) and \(r=|x-y|\). Then
\[
 F_A(\theta;d)=-\int fp\,d\lambda+
 \iint f(x)\frac{e^{ikr}p(y)-p(x)}{4\pi r}\,d\lambda(x)d\lambda(y)
 +O(k^2a^3).
\]
The constant is universal over the directions, diameters and topologies. Throughout space the zero-extended physical field also satisfies
\[
 \big|p^{-1}U_A^0-(1-G*\lambda)\big|\le Cka.
\]

## proof

Write \(\mu=\partial_\nu U_A\,dS\) with the normal pointing into the fluid. The physical layer is \(U_A^0=p-G_k*\mu\), where \(G_k=e^{ikr}G\). For a charge supported on the wall use the Newton energy norm \(E(v)=\|\nabla G*v\|_2\). Choose a compactly supported smooth cutoff \(\eta\), equal to one near the material, with \(\|\nabla\eta\|_2\le C\sqrt a\), \(|\operatorname{supp}\eta|\le Ca^3\), and \(\|\eta\|_2\le Ca^{3/2}\). Indeed compose a near-optimal smooth capacitary test with a smooth clipping function that vanishes below \(1/2\) and equals one above one. The support estimate follows from the homogeneous three-dimensional Sobolev inequality.

The kernel \(H=G_k-G\) obeys \(|H|\le Ck\), \(|\nabla H|\le Ck^2\), and \(|\nabla^2 H|\le Ck^2/r\). These follow by expansion at the origin and differentiation away from it. In the bilinear form of \(H\), insert \(\eta\) in both slots and integrate once by parts against each Newton potential. The term with both derivatives on cutoffs has norm at most \(Ck\|\nabla\eta\|_2^2\). Terms with a single cutoff derivative cost \(Ck^2\|\eta\|_2\|\nabla\eta\|_2\). The remaining mixed derivative has Schur norm \(Ck^2|\operatorname{supp}\eta|^{2/3}\), by the integral of \(1/r\) over a ball of the same volume. These bounds hold for regularized kernels before passage to the limit. For smooth finite wall measures convergence of the original \(H\) form follows from continuity of \(H\), and the bounded form extends to the energy completion. Thus
\[
 |\langle u,H*v\rangle|\le C(ka+(ka)^2)E(u)E(v).
\]
The bilinear Newton form identifies the complex energy space with its conjugate dual in the usual real structure. The full outgoing form \(B(u,v)=\langle u,G_k*v\rangle\) is therefore invertible there for \(ka\) sufficiently small. Since \(G_k*\mu=p\) on the material, testing with \(\bar\mu\) gives \(E(\mu)\le C\sqrt a\) from the lift \(\eta p\).

Let \(V=G*\lambda\), equal to one on \(\bar A\), at most one everywhere, with \(\lambda(\bar A)=a\). The difference \(b=G*(p\lambda)-pV\) has magnitude at most \(ka/(4\pi)\) because \(|p(y)-p(x)|\le k r\). Its weak gradient has magnitude at most \(CkV\), obtained by differentiating the same difference under the integral. Thus \(E^*(b|_{\partial A})\), the infimal homogeneous energy norm of a lift, is at most \(\|\nabla(\eta b)\|_2\le Cka^{3/2}\). Testing \(G*(\mu-p\lambda)=-H*\mu-b\) on the wall gives \(E(\mu-p\lambda)\le Cka^{3/2}\). A single cutoff test gives \(\|H*\mu\|_\infty\le Cka\) on all of space. The exterior harmonic potential \(G*(\mu-p\lambda)\) has trace \(O(ka)\) and decays at infinity. The maximum principle on its real projections gives the same bound throughout the fluid. Substitution in the physical layer proves the estimate on \(U_A^0\).

For the observation test let \(\mu_f\) solve \(B(v,\mu_f)=\langle v,f\rangle\) in the wall energy dual problem. Its construction uses only this test function. The preceding energy estimate gives \(E(\mu_f-f\lambda)\le Cka^{3/2}\). Symmetry and bilinearity yield
\[
 \langle f,\mu\rangle
 =2\int fp\,d\lambda-B(f\lambda,p\lambda)
       +B(\mu_f-f\lambda,\mu-p\lambda).
\]
The last term has magnitude \(O(k^2a^3)\). Since \(F_A=-\langle f,\mu\rangle\) and \(V=1\) on the wall, the formula follows. At forward observation the real part of the second term is
\[
 -\iint \frac{1-\cos(kr)\cos(kd\cdot(x-y))}{4\pi r}\,d\lambda(x)d\lambda(y).
\]
Its imaginary part is \(k/(16\pi^2)\) times the squared spherical \(L^2\) norm of the leading transform, by the elementary spherical mean of a plane. Reference 56 previously obtained the leading phased equilibrium charge at arbitrary diameter with error \(O(a^{3/2})\) in the unit-frequency amplitude. The small-capacity singleton conclusion itself is in references 54–55.

# Proposition 110. Second-order separation of two genuine families having the same entire leading angular pattern

## statement

At every prescribed \(k,d\) there are two sequences of original smooth bodies with the same capacity \(a_j\) at each index and \(a_j\to0\). Their normalized equilibrium measures have different limits. Their full physical columns divided by \(a_j\) have the same uniform limit on the observation sphere, while \(\Re(F_{+,j}-F_{-,j})(d)/a_j^2\) has a nonzero limit.

## proof

Any compactly supported probability can be obtained as a weak limit of normalized equilibrium measures of such bodies in a fixed ball. Approximate it by finite positive point masses \(w_i\) at distinct \(y_i\). For each fixed discrete stage take solid balls centered there of radii \(\tau w_i/(4\pi)\). The equilibrium mass on each ball in their union is between \(\tau w_i(1-C\tau/s)\) and \(\tau w_i\), where \(s\) is the minimum separation and \(\tau\ll s\). Integrate the common unit equilibrium trace against the individual equilibrium measure. Other balls contribute a potential at most \(C\tau/s\), and mutual Newton energy is symmetric.

Join the balls by an embedded tree of arcs. Its arcs have zero Newtonian capacity by logarithmic tubular cutoffs. Neighborhoods of the union of the balls and tree have capacities decreasing to that of the balls. Smooth connected thickenings within those neighborhoods can contain all the balls and have a single embedded boundary of genus zero, by attaching a narrow tube for each edge between distinct components and rounding inside the available margin. Their own exteriors are connected. If \(M\) is the union of balls and \(D\) a thickening, the squared Newton-energy distance of their equilibrium charges is exactly \(\operatorname{cap}D-\operatorname{cap}M\), by their mutual energy. The cost can be made \(o(\tau)\). A smooth test times the cutoff in Proposition 109 has energy norm \(O(\sqrt\tau)\), so the error in its normalized charge pairing tends to zero. Choose the radii, tubes and atomic stages successively, testing a countable determining family. A final dilation by \(\tau/\operatorname{cap}\bar D\to1\) gives capacitance exactly \(\tau\) with the same limiting probability. Both designs can use the same sequence of \(\tau\)'s.

Take a smooth radial probability density \(\rho_0\) constant \(c>0\) on a ball, and a nonzero nonnegative \(h\in C_c^\infty\) inside that ball. Set \(L=\Delta^2+4k^2\partial_d^2\). For small \(\epsilon>0\) the densities \(\rho_\pm=\rho_0\pm\epsilon Lh\) are different nonnegative probabilities. The symbol of \(L\) vanishes on the full shifted observation sphere, so both phased Fourier observations agree. Proposition 109 gives uniform convergence of the normalized physical patterns to this same observation. Weak convergence of the measures gives uniformity because all supports lie in a common compact set.

Let \(K=(1-\cos(k|x|)\cos(kd\cdot x))/(4\pi |x|)\), continuous with value zero at the origin. Distributionally \(LK=4k^2\partial_d^2 G\). To see this, \(LG=-\Delta\delta+4k^2\partial_d^2G\). Applying the factors \(\Delta\pm2ik\partial_d\) of \(L\) to \(e^{\pm ikd\cdot x}\cos(k|x|)/(4\pi|x|)\) in their respective cancelling order gives \(-\Delta\delta\) after averaging the two signs. The Newton potential of \(\rho_0\) on its constant central ball is \(C-c|x|^2/6\). Hence
\[
 \int \rho_0(K*Lh)=-\frac{4k^2c}{3}\int h .
\]
The difference of the two quadratic forward corrections equals \(4\epsilon\) times this cross pairing, with the additional minus sign in the real physical amplitude. Continuity of \(K\) gives convergence of the pair integrals, and the identical capacities cancel the leading forward term at each index. The limiting difference is \(16\epsilon k^2 c\int h/3\). The optical imaginary coefficient is the same for both limits. This construction tests what the exact angular first-order cancellation entails for finite smooth hard scatterers.

# Proposition 111. Pressure phase and the full translation tensor

## statement

Write \(q=\partial_\nu U\), \(j=\Im(\bar q\nabla_\Gamma q)\), and \(F=F_D(\cdot;d,k)\) for the original experiment. For \(X=b+\omega\times x\) put \(X_\nu=X\cdot\nu\), \(h=d\times\omega\), \(c=ikb\cdot d\), and \(g_X=ik(b\cdot\theta)F+(\omega\times\theta)\cdot\nabla_S F\). Then
\[
 \int_\Gamma X_\nu X_T\cdot j
 =\frac{k}{16\pi^2}\int_{S^2}|g_X|^2
 -\Im\{\bar c\,g_X(d)+\partial_hg_X(d)\}.
\]
In particular the symmetric tensor
\[
 \int_\Gamma \nu\odot j
 =\frac{k^3}{16\pi^2}\int_{S^2}
      (\theta\otimes\theta-d\otimes d)|F(\theta)|^2\,d\theta
\]
has two positive eigenvalues and one negative eigenvalue.

## proof

The incident part of \(X\cdot\nabla U\) is \(c p+ik(h\cdot x)p\). Its scattered part has pattern \(g_X\). Its wall traces are \(X_\nu q\) and \(X_T\cdot\nabla_\Gamma q-HX_\nu q\), where \(H=\operatorname{div}_\Gamma\nu\). These follow from \(\partial_\nu^2 U=-Hq\) and \(\partial_\nu X\cdot\nu=0\). Integrate the imaginary Green flux in the whole own exterior. The outgoing part contributes \(k\|g_X\|^2/(16\pi^2)\). For an outgoing field \(v\) with pattern \(g\), its Wronskian with \(\bar p_\eta\) on an enclosing sphere equals \(-g(\eta)\), as follows by applying Green's identity to its compact source representation. Directional differentiation of this mathematical test supplies the \(h\) term. The pure entire incident part contributes zero. For a translation insert \(g_X=ik(b\cdot\theta)F\) and the optical identity \(\Im F(d)=k\|F\|^2/(16\pi^2)\). Polarize over real \(b\). The tensor has trace zero and is strictly positive on \(d^\perp\), since \(F\) is nonzero on an angular open set. This proves the inertia. The true pressures on distinct walls in a putative match would give the same tensor. Their difference across a nested shell also satisfies the interior Green identity.

# Proposition 112. Downstream pressure on a narrow body and a failure of longitudinal averaging

## statement

Choose any maximizer \(x\in\Gamma\) of \(d\cdot x\). Put \(\rho=p^{-1}q\), \(r=|x-y|\), \(t=d\cdot(x-y)\), \(c=t/r\), \(v=k(r-t)\), and \(K=e^{iv}(c+iv)/r^2\). Then
\[
 2\pi\rho(x)=\int_\Gamma K(x,y)\rho(y)\,dS_y .
\]
If \(k\max_{y\in\Gamma}|\pi_{d^\perp}(x-y)|\le\pi/2\), the left side of
\[
 0<\int_\Gamma (\Im K)|\rho|
 \ \le\ \int_\Gamma |K|\,|\rho|\,|\rho/|\rho|-\eta|
\]
is positive. Here \(\eta=\rho(x)/|\rho(x)|\) if \(\rho(x)\ne0\), and any unit phase otherwise. A zero of \(\rho\) contributes zero to the right side. Thus a positive pressure density of constant dephased angle cannot realize the original experiment on this housing, at any axial length.

Nevertheless on arbitrarily long finite smooth capped tubes of every transverse radius \(R>0\) there are strictly positive smooth trial charges \(m\) on the complete wall for which
\[
 I_k(m)=\iint \partial_t\!\left[
 \frac{\cos(kr)\sin(kt)}{4\pi r}\right]dm(x)\,dm(y)=0 .
\]

## proof

The zero extension of the total field gives \(S^+q=p\) in the material. Differentiate \(p^{-1}S^+q=1\) in direction \(d\), which is the outward normal at \(x\). The interior derivative of the single layer contributes its jump \(q/2\); differentiating its dephased kernel gives \(-K/(4\pi)\). At the support point \(t=O(r^2)\) locally on the smooth wall, so \(K\) is integrable. Here \(0\le v\le k|\pi_{d^\perp}(x-y)|\). The imaginary numerator \(c\sin v+v\cos v\) is positive except possibly on the axial line and, at equality, a circle in the supporting plane. Both have zero wall area. The conormal cannot vanish on an open disk by Cauchy continuation. Rotate the boundary identity by \(\bar\eta\) and take its imaginary part to obtain the inequality.

On the cylindrical side use \(d\mu_R(b)L^{-1}\psi(z/L)\,dz\), with \(\mu_R\) uniform probability on a transverse circle, \(z=d\cdot y\), and \(\psi\ge0\) a nonzero smooth compactly supported bump. Cap the tube beyond this support. Write \(\chi(s)=\int\psi(a+s)\psi(a)\,da\), so \(\chi''(0)=-\|\psi'\|^2\). For fixed transverse separation \(B\), axial integration by parts gives
\[
 -\frac{2}{L^2}\int_0^\infty
 \frac{\cos(k\sqrt{t^2+B^2})\sin(kt)}{4\pi\sqrt{t^2+B^2}}\,
                    \chi'(t/L)\,dt .
\]
The averaged surface kernel is locally integrable. For \(t>T>1+2R\), the term with phase \(k(t-\sqrt{t^2+B^2})\) equals \(-kB^2/(16\pi t^2)+O(t^{-4})\), including its radial denominator. In the other term \(\chi'(t/L)/\sqrt{t^2+B^2}\) has sup norm and total variation \(O(L^{-1})\) on \([T,\infty)\), by factoring it into \(L^{-1}\), the smooth compactly supported \(\chi'(s)/s\), and \(t/\sqrt{t^2+B^2}\). Its phase derivative is at least \(k\) with reciprocal bounded in variation. One integration by parts bounds its contribution by \(O(L^{-3})\). On \(t\le T\), \(|\sin(kt)|/\sqrt{t^2+B^2}\le k\), also giving \(O(L^{-3})\). The slow part, using \(\int B^2\,d\mu_R d\mu_R=2R^2\), yields
\[
 I_k=-\frac{kR^2}{4\pi}\|\psi'\|^2\frac{\log L}{L^3}+O(L^{-3}) .
\]
A charge concentrated in a small disk near a transverse end has positive \(I_k\), since its difference vectors obey \(|t|/r<1/2\) and the leading kernel there is \(k(1-t^2/r^2)/(4\pi r)\). Add a sufficiently small smooth strictly positive density everywhere to each trial, preserving the two signs, and interpolate. For \(2kR\le\pi/2\) the exact positive trial at zero cannot be the physical conormal after any constant rephasing and multiplication by \(p\).

# Proposition 113. Two Green periods of a true shell eigenfunction

## statement

Let \(S\subset G_D\) be a compact closed smoothly embedded connected surface cooriented out of its bounded side. Put \(m=1\) if it encloses \(D\), and \(m=0\) otherwise. Write \([f,g]_S=\int_S(f\partial_n g-g\partial_n f)\). For small real \(t\) and \(R\in SO(3)\) near \(I\), set \(U_{R,t}(x)=U(Rx+t)\). The following identities specify entire continuations in \(t\) of the local periods:
\[
 \frac{8\pi^2}{ik}[\bar U,U_{I,t}]_S
 =m\left(\int e^{ik\theta\cdot t}|F(\theta)|^2\,d\theta
               -e^{ikd\cdot t}\|F\|^2\right),
\]
\[
 [U,U_{R,t}]_S=m\left(
 e^{ikd\cdot t}F(-R^Td)-e^{-ik(Rd)\cdot t}F(-Rd)\right).
\]
In a strict nesting a separating cycle inside the true comparison shell recovers \(d\) and the full complex \(F\) from the physically normalized shell eigenfunction. In a nonnested crossing all such cycles within a bounded component of \(G_D\setminus\bar E\) have zero period, with \(E\) the unbounded common exterior.

## proof

Small rigid displacements leave both copies of the compact material on the same side of \(S\). Green's identity can therefore transport the Wronskian to infinity when \(m=1\), or fill the bounded side when \(m=0\). The entire-incident pair has zero Wronskian. In the first formula the outgoing self term is \(2ik/(16\pi^2)\) times the angular Fourier integral. The two mixed terms sum to \(e^{ikd\cdot t}(\bar F(d)-F(d))\). Use the optical identity from Proposition 111. In the second formula both scattered fields are outgoing, and the leading terms in their bilinear Wronskian cancel. The rotated scattered pattern is \(e^{ik(R\theta)\cdot t}F(R\theta)\), and its plane has direction \(R^Td\). The two remaining plane tests give the formula.

The normalized Hermitian period has a unique singular Fourier measure, a negative atom at the oriented \(d\). For \(m=1\) its real part after multiplication by \(e^{-ikd\cdot t}\) is strictly negative at every real \(t\ne0\), since the angular density \(|F|^2\) is positive on an open set. In the bilinear period its two plane directions are distinct for \(R\) near \(I\). Their coefficients determine \(F(-Rd)\) even when \(F(-d)=0\), and these observations determine the real-analytic function \(F\) on the entire sphere.

If a point of \(D\) lies in the other body's exterior, take a path from there to infinity in that exterior and its last exit from \(\bar D\). The rest of this path lies in \(E\). Its initial part can be replaced by a path in the path-connected \(\bar D\) to the exit. No compact \(S\subset G_D\setminus\bar E\) encloses \(D\). At a nested contact a path from the shared point through the larger body's exterior gives the same conclusion. Strict inclusion with positive clearance admits an enclosing offset of the inner wall. These arguments make no identification of two fields on a hidden fluid bank.

# Proposition 114. What rigid Green tests determine about the incoming wave

## statement

Compare \(u=p+s\) and \(v=H_f+s\), where \(H_f=\int e^{ik\omega\cdot x}\,df(\omega)\), \(f\) is any finite complex sphere measure and \(s\) has the same nonzero analytic outgoing pattern \(F\) in both fields. On an enclosing cycle representing the exterior Wronskian, all local bilinear and Hermitian rigid-motion periods agree if and only if
\[
                         f=\delta_d+c F\,d\theta,\qquad c\in\mathbb R .
\]
When \(u\) is the true original field, every \(c\ne0\) in this family changes the trace on the complete physical wall.

## proof

Set \(\lambda=f-\delta_d\). Applying the plane/outgoing Wronskian to each direction of the finite measure in the bilinear identity gives
\[
 F(-R^T\eta)\lambda(d\eta)=F(\eta)(-R)_*\lambda(d\eta).
\]
The measures are determined by their Fourier transforms on a ball of translations. On an area-null carrier of the singular part of \(\lambda\), the right side has zero variation for almost every small rotation by Fubini and rotation invariance of area. At each \(\eta\) the small-rotation integral of \(|F(-R^T\eta)|\) is positive. Integrating the left side in \(R\) therefore kills the singular part. For the density \(l\), \(l/F\) is defined almost everywhere and invariant under \(\eta\mapsto -R^T\eta\). First use \(R=I\), then use the small rotations, which generate \(SO(3)\). Haar-averaging the level sets gives \(l=cF\). The extra mixed terms of the Hermitian period for \(R=I\) are \((c-\bar c)\int e^{ik\eta\cdot t}|F|^2\,d\eta\). At zero this forces \(c\) real. Conversely the bilinear correction is zero, and for general \(R\) the Hermitian correction is \((c-\bar c)\int e^{ik\eta\cdot t}\overline{F(R^T\eta)}F(\eta)\,d\eta\), also zero.

For a true body, vanishing of \(H_F\) on its entire wall would give \(T_DF=0\), contrary to the previously checked single-body conclusion \(T_D^2\delta_d\ne0\) recorded in references 485/487 and 490/491. Here \(F=T_D\delta_d\) and \(T_D\) is the outgoing far-field operator for this same Dirichlet exterior. The finite-measure extension assumed for \(v\) is a substantive requirement on a trial shell eigenfunction.

# Proposition 115. Local rigid reciprocity in a ball

## statement

Let \(\sigma\) be a finite compactly supported complex measure in a ball \(H\), and set \(F(\theta)=\int e^{-ik\theta\cdot y}\,d\sigma(y)\). Assume \(F\ne0\). If a Helmholtz solution \(\psi\) in \(H\) satisfies
\[
 \int\psi(gy)\,d\sigma(y)=\int\psi(g^{-1}y)\,d\sigma(y)
\]
for all Euclidean rigid motions \(g\) near the identity, then \(\psi=c H_F\) throughout \(H\) for one constant \(c\in\mathbb C\). Here \(H_F(x)=\int_{S^2}e^{ik\eta\cdot x}F(\eta)\,d\eta\).

## proof

Translate the centre of \(H\) to zero. The induced modulation of \(F\) gives precisely the translated field \(H_F\). Write \(g y=Ry+t\). For all sufficiently small \(|t|\), both integrals are real analytic in \(R\) on the whole of \(SO(3)\), because the source lies in a smaller concentric ball. Their equality extends to every rotation.

Use real orthonormal spherical harmonics \(Y_{lm}\). On each compact subball write
\[
 \psi(x)=4\pi\sum_{l,m} i^l j_l(k|x|)Y_{lm}(\widehat x)h_{lm}.
\]
The angular truncations are \(H_{h^N}\) with densities \(h^N=\sum_{l\le N,m}h_{lm}Y_{lm}\). They converge with all derivatives on compact subballs. Indeed regularity at zero picks the regular solution \(j_l\) of each radial equation. On a slightly larger interior sphere one can avoid all zeros of the countably many radial functions. Angular smoothness there and the regular radial power series give geometric decay of \(j_l(kr)/j_l(kr')\) on every strictly smaller sphere. The plane-wave expansion identifies the displayed normalization. The full sequence \(h\) need only act on polynomials at this stage.

For a truncation, the two rigid correlations are the integrals of \(e^{ik\eta\cdot t}\) times \(h^N(\eta)F(-R^T\eta)\) and \(F(\eta)h^N(-R^T\eta)\), respectively. Differentiate by any polynomial \(P((ik)^{-1}\partial_t)\) at zero, and project the result onto the degree-\(l\) matrix coefficients on the rotation group. The difference tends uniformly to zero before this projection. To compute it, expand the rotated factor in harmonics. Its degree-\(l\) coefficients transform by the real orthogonal degree-\(l\) rotation matrix and by the common sign \((-1)^l\). Haar orthogonality isolates its entries, with factor \(1/(2l+1)\). This orthogonality follows by averaging a rank-one map between irreducible harmonic spaces. For fixed \(P,l\) the remaining coefficients of \(h^N\) stabilize, since \(P Y_{lm}\) is a spherical polynomial. Thus, with \(\Pi_l\) denoting the coefficient vector of degree \(l\),
\[
 \Pi_l(P h)\otimes\Pi_l F=\Pi_l(P F)\otimes\Pi_l h .
\]
Choose a single \(l\) with \(\Pi_l F\ne0\). First \(P=1\) gives \(\Pi_l h=c\Pi_l F\). For every polynomial \(P\) the identity now gives \(\Pi_l[P(h-cF)]=0\). Take \(P=QY_{lm}\) for any polynomial \(Q\) and sum the \(m\)-th component over \(m\). The rotation-invariant sum \(\sum_mY_{lm}^2=(2l+1)/(4\pi)\) shows that \(h-cF\) annihilates \(Q\). Every harmonic coefficient therefore agrees, proving \(\psi=cH_F\).

# Proposition 116. A sufficient shell test at an interior resonance

## statement

Let \(A\) be an original outer body with measured column \(F\), and suppose that \(\bar B\) is compactly contained in a ball inside \(A\). Then the original body \(B\) has that same pure-plane column exactly when there exists a Dirichlet \(k^2\)-eigenfunction \(w\) in \(A\setminus\bar B\) satisfying both of the following conditions. The outgoing layer \(s=-S^+(\partial_{\nu_B}w)\) has pattern \(F\). On one smooth enclosing cycle in the shell the bilinear periods of \(w\) satisfy the second identity of Proposition 113 for small \(R,t\) with \(m=1\).

## proof

Necessity follows by taking the actual inner body's field in the shell. Conversely, let \(q_A=\partial_{\nu_A}w\) be the interior trace at the outer wall and \(q_B=\partial_{\nu_B}w\) the exterior trace at the inner wall. Zero extension from the shell gives \(w=S^+q_A-S^+q_B\) there, and the same expression vanishes outside \(A\) and inside \(B\). The pattern of \(s=-S^+q_B\) agrees with the known physical \(F\), so \(s=s_A\) in \(G_A\). Consequently \(\psi=S^+q_A-p\) is regular in \(A\), vanishes on the entire outer wall, and \(w=p+s+\psi\) in the shell. This retains any possible interior Dirichlet mode in \(A\).

The bilinear periods for \(p+s\) already have the stipulated form by the exterior Green identity, regardless of its trace on \(B\). In the difference of the two periods, terms involving two regular fields integrate to zero. The bounded side of an embedded cycle in \(A\) is in \(A\), since the connected exterior of \(A\) can reach infinity without crossing that cycle. A small displacement retains the needed clearance. The two remaining terms, by integrating over the enclosed sources, give
\[
 \int [\psi(gy)-\psi(g^{-1}y)]\,d\sigma(y)=0,\qquad
 d\sigma=-q_B\,dS .
\]
Proposition 115 yields \(\psi=cH_F\) in the ball containing \(\bar B\) and hence throughout \(A\). The true outer column satisfies \(T_AF=T_A^2\delta_d\ne0\) as used in Proposition 114, so \(H_F\) cannot vanish on the entire outer wall. It follows that \(c=0\). Thus \(p+s=w=0\) on \(\partial B\), and the outgoing Dirichlet problem gives \(s=s_B\) in \(G_B\). The test leaves open whether a distinct pair of shapes can satisfy its two hypotheses.

# Proposition 117. A sign test for the oriented physical line

## statement

Let \(S\) be a smooth closed surface in the true fluid enclosing the material, oriented out of its bounded side. Suppose the real span of \(\Re U,\Im U\) is given on a collar of \(S\), with its two generators unlabelled. For \(e\in S^2\) and \(w\) in its complexification, put \(L_e w=(ik)^{-1}\partial_e w-w\). In the span of all sufficiently small proper rigid motions of \(L_e w\), test the Hermitian form
\[
 Q_S(f,h)=\frac{1}{2i}\int_S(\bar f\,\partial_\nu h-h\,\partial_\nu\bar f).
\]
This form is nonnegative with some strictly positive value precisely when \(e=d\) and \(w\) is a nonzero multiple of \(U\). The opposite sign picks \(e=-d\) and the line of \(\bar U\).

## proof

Consider first an exterior field with finitely many distinct planes of coefficients \(c_\eta\), outgoing amplitude \(A(\theta)\) and incoming amplitude \(B(\theta)\), both with denominator \(4\pi r\). Write \(C(\theta)=A(\theta)+B(-\theta)\). On a large sphere the flux of this field is
\[
 \frac{k}{16\pi^2}(\|A\|_2^2-\|B\|_2^2)
       -\Im\sum_\eta\bar c_\eta C(\eta).
\]
Plane pairs integrate to zero by Green's identity. The outgoing and incoming radial derivatives cancel in the mixed radiation term. Pairing with one plane gives the outgoing amplitude evaluated in its direction, by the plane and layer Green identity. Conjugating gives the incoming term with the opposite angular argument. Moving the sphere to \(S\) preserves the form. Under \(v(x)\mapsto v(R(x+t))\), the paired amplitudes \(A(\theta),B(-\theta)\) are pulled back by \(R\) and multiplied by \(e^{ik\theta\cdot t}\). The plane coefficients transform by the same rule on their finite set of directions.

Suppose there is at least one plane and \(C\) is nonzero. For any \(N\), choose \(N\) small rotations with pairwise disjoint rotated sets of plane directions and mark one direction \(\eta_j\) in each. Call these rotated fields \(X_j\). Choose another small rotation \(R_0\) whose planes miss all these sets and with \(C(R_0\eta_j)\ne0\) for every \(j\). Each excluded angular zero set has empty interior by real analyticity. Form finite sums of small translates of the \(R_0\) field with angular multipliers \(P_{j,n}\) equal to one at \(\eta_j\), zero at every other marked or unmarked plane direction, including those for \(R_0\), and tending to zero in \(L^2(S^2)\). Such exponential sums are dense in \(L^2\) for area plus the finite point masses. Indeed, the Fourier transform of any annihilating finite measure vanishes on an open set and hence identically. The evaluation map onto the finite samples has full rank, so one fixed finite right inverse corrects the vanishing sample errors while preserving convergence in area norm.

The resulting \(Y_{j,n}\) have no plane, both radiative norms tend to zero, and their paired amplitudes at \(\eta_j\) stay nonzero. Polarization of the flux gives a limiting block matrix on the \(X_j,Y_{j,n}\) of the form
\[
 \begin{pmatrix}H&D\\D^*&0\end{pmatrix}
\]
with \(D\) diagonal and invertible. It has \(N\) positive and \(N\) negative eigenvalues, as do all sufficiently close finite matrices. If \(C=0\), every linear combination of local rigid motions instead has zero flux, by the same formula.

Now write \(w=aU+b\bar U\). These two fields are independent by their antipodal plane terms at infinity. The multiplier \(m_e(\theta)=e\cdot\theta-1\) multiplies each plane and both paired amplitudes. The surviving plane coefficients are \(a m_e(d)\) and \(b m_e(-d)\), and the paired amplitude is
\[
 m_e(\theta)\big(aF(\theta)+b\overline{F(-\theta)}\big).
\]
When a plane survives, either all fluxes vanish or both signs occur. If no plane survives and \(w\ne0\), the only possibilities are the two lines in the statement. The remaining radiation is purely outgoing or purely incoming and \(m_eF\), or its corresponding reflection, has positive norm. This also treats the case of a real quadrature with an entire continuation.

# Proposition 118. The flux on the buried sides of a crossing

## statement

For a matched pair put \(E\) equal to its unbounded common fluid, \(I_j=\partial j\setminus\bar E\) for \(j=A,B\), and let \(C_+\) be the common wall points in \(\bar E\) with equal material-outward normals. For any two Helmholtz fields on each full own exterior that are smooth to its wall and agree across banks on \(E\), write \(V=\bar f\nabla h-h\nabla\bar f\). On a large common sphere,
\[
 \int_S V\cdot n=\int_{I_A}V_A\cdot\nu_A+
                  \int_{I_B}V_B\cdot\nu_B+
                  \int_{C_+}V_E\cdot\nu_A .
\]
The same identity holds without conjugation. Each integrand on \(I_j\) is available from its actual bounded comparison chamber. Applying Proposition 117 with finite words in infinitesimal rotations and translations to this summed form recovers the physical line and \(d\) from the synchronized real quadratures on those chambers, supplemented by the common visible jets on \(C_+\). At any point of \(C_+\) without a common open wall neighborhood, its jets are limits of the buried jets.

## proof

Apply Green's identity on each whole own fluid and subtract its application on \(E\), always truncating at the same sphere. To integrate on \(E\), take lines parallel to each coordinate axis in turn. Almost every such line meets both compact smooth walls and the sphere transversely, in finitely many points, by regular projection and compactness. Between successive intersections an interval either belongs to \(E\) or misses it. Integrating each coordinate derivative interval by interval and projecting the surface graphs gives its boundary flux. The absolute boundary terms are integrable by the two finite wall areas and bounded one-sided jets. This argument also applies when the envelope has cusps.

A sole exposed wall contributes its full outer half to \(E\) and cancels. Transverse mutual intersections are locally curves and have surface area zero. At a same-oriented tangency approached by \(E\), the local epigraph above the maximum of the two graphs belongs to \(E\). Subtracting it leaves one copy of the common jets. At an oppositely oriented tangency approached by \(E\), the two own-fluid intervals on a transverse line through the point are on opposite sides. There is no interval of \(E\) abutting the point on that line. The two own fluxes cancel because the fields and all jets agree in the limit from \(E\). Finally every point of \(I_j\) has a ball missing \(\bar E\) whose own-fluid half is connected and belongs to one bounded component of \(G_j\setminus\bar E\). At a same-oriented contact approached by differing graphs the lower graph is strictly buried; its jets converge to the common value. These arguments retain both copies of each hidden common-fluid region.

Every finite differential word used in Proposition 117 commutes with the Helmholtz equation and has the required one-sided regularity. At the large sphere alone, the fields are analytic on a collar, so finite Taylor polynomials of the infinitesimal motions approximate small rigid transforms with their first derivatives there. Conversely a differential word is a limit of finite differences there. Positivity on the finite words of the summed form is precisely the sign condition in Proposition 117. The continuation in this argument is taken after the boundary integrals have been summed. It puts no analyticity assumption on the physical walls.

# Proposition 119. Radiation from measurable pieces of the visible two-body wall

## statement

For an actual match let \(\Gamma_{\rm vis}\) consist of the sole exposed faces of both bodies and \(C_+\) counted once, and write \(q\) for the common exterior conormal into \(E\) there. Let \((a(y),b(y))\) take at most countably many values almost everywhere and suppose \(a q+b\bar q\) is bounded. Its surface charge has zero complete far field if and only if the coefficients equal one constant pair \((a_0,b_0)\) almost everywhere and
\[
 a_0F(\theta)+b_0\overline{F(-\theta)}=0\qquad(\theta\in S^2).
\]
In particular the emissions of \(q\) restricted to the parts of any finite positive-area measurable partition are linearly independent. When both \(q\) and \(\bar q\) are used on each part, their angular rank is twice the number of parts less the dimension of the constant kernel in the displayed equation.

## proof

Put \(\Omega=\mathbb R^3\setminus\bar E\). Each component of \(\Omega\) contains points of the interior of a material. Indeed, from any hidden common-fluid component follow a path in \(G_A\) toward infinity to its first exit from that component. There the other smooth wall separates this fluid from the interior of \(B\), in a neighborhood missing \(E\). The same argument in \(G_B\) reaches \(A\). Therefore a hidden component puts both materials in the same component of \(\Omega\). If \(A,B\) were in different components, there would be no hidden region, no overlap and no \(I_j\): an \(\Omega\)-ball about any point of \(I_j\) contains own-fluid points and therefore part of the other material. There would also be no \(C_+\), since same-side touching material halves overlap. Proposition 118 with an entire plane as test would give \(F=0\). This is impossible since otherwise the total field would be the nonvanishing plane on the whole wall. Thus \(\Omega\) is connected.

Let \(h\) be the outgoing single layer of the charge in the statement. Its vanishing far field gives \(h=0\) in \(E\). The layer is continuous and locally \(H^1\); extend the bounded densities by zero on the two smooth compact surfaces. Their area growth makes the absolute integral over a radius-\(r\) surface ball \(O(r)\), and the surface trace inequality gives the local energy regularity. Hence \(h=0\) on \(\bar E\), and it solves the free equation in \(\Omega\).

On any smooth visible patch, the conormal of \(h\) from the bounded side equals \(a q+b\bar q\) almost everywhere by the single-layer jump; it is smooth on that side by the zero Dirichlet trace and local regularity. Every nonzero constant combination of the two true wall conormals \(q_j,\bar q_j\) has a nonflat tangential jet at every point. Indeed, the corresponding Dirichlet solution \(aU_j+b\bar U_j\) is nonzero by its antipodal plane terms. A flat conormal would make all its jets zero by the normal equation. The strong continuation result used here is Garofalo and Lin, *Monotonicity Properties of Variational Integrals, \(A_p\) Weights and Unique Continuation*, paper_id DOI 10.1512/iumj.1986.35.35015, theorem_id Theorem 1.2(i), arXiv id none. On a connected domain of dimension at least three, a real local \(H^1\) solution of \(\operatorname{div}(A\nabla u)=0\), for a uniformly elliptic real symmetric Lipschitz matrix, that vanishes to infinite \(L^2\) order at an interior point vanishes identically. Apply it to real components lifted harmonically as \(e^{ks}u(x)\) in four dimensions. Odd reflection in the smooth product wall, in normal coordinates with evenly reflected block diagonal metric density, preserves the weak equation and gives Lipschitz coefficients. The primary proof uses its doubling estimate at the vanishing point. [Primary paper, Theorem 1.2 and proof](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf).

Consequently there are two tangential derivative rows of \(q_j,\bar q_j\) with an invertible matrix locally at any point. At almost every point of the visible patch the conormal equality for one fixed coefficient pair holds on a set of density one there, by countability. At such a point the equality holds to all Taylor orders, since a first nonzero Taylor polynomial would contradict density one of its zero set. Apply the inverse of the two-row matrix to the corresponding derivatives of the conormal of \(h\). This gives a smooth pair with zero first derivatives at every such density point, and hence a constant pair locally. The conormal equality with this pair now holds throughout the patch.

On a sole exposed face the bounded side belongs to a room \(W\) of the opposite own fluid \(G_j\setminus\bar E\). Its true field \(U_j\) is regular across the face and agrees on the outside with the measured field. Equality of the value and conormal thus gives \(h=a_W U_j+b_W\bar U_j\) throughout \(W\). Every such room meets a sole exposed open face: its relative boundary in the connected \(G_j\) is nonempty, lies on the other wall in \(\bar E\), and has the smooth half-chart just described. It follows also that \(h\) vanishes on both entire original walls. A wall point either lies in \(\bar E\) or has an outer half belonging to a room of that body. Thus \(h\) is a smooth Dirichlet solution inside each full material.

On each smooth connected wall the conormal from its material side is locally a constant linear combination of \(q_j,\bar q_j\) on a dense relatively open set. On a buried piece this follows from the adjacent room in the own fluid, since \(h\) is regular across that wall in \(\Omega\). On a sole visible face it follows from the visible conormal calculation. On the relative interior of the coincidence set one can use that same visible calculation or the buried one, according to whether \(E\) meets its local exterior. The relative boundary of the coincidence set has empty interior. Apply the smooth two-row jet selector again. Its derivative is zero on the dense open part, so it is constant on each coordinate neighborhood, and its unique coefficients agree on overlaps. This supplies one constant pair on each complete wall.

Glue \(h\) in body \(j\) to the resulting \(a_jU_j+b_j\bar U_j\) in its exterior. Both Dirichlet traces vanish and the normal derivatives agree, giving an entire Helmholtz solution. The entire continuations from the two bodies both equal \(h\) on connected \(\Omega\), and hence equal each other everywhere. Their plane coefficients at infinity agree. Testing this entire field against every entire plane on a large sphere gives \(a_0F+b_0\overline{F(-\cdot)}=0\) by the bilinear Green identity for its two source amplitudes. Conversely the visible charge \(q\) gives \(-F\) and \(\bar q\) gives \(-\overline{F(-\cdot)}\), by the same identity on \(E\).

Finally \(h\) equals the common entire continuation \(H\) in \(\Omega\) and vanishes on \(\bar E\). Integrating the distribution \((-\Delta-k^2)({\bf1}_\Omega H)\) along coordinate lines as in Proposition 118 gives exactly the visible charge \(a_0q+b_0\bar q\). At every sole or same-side visible point the bounded side contributes once. An opposed cusp contributes no additional endpoint. A nonzero constant combination of the two conormals has area-null zero set on either smooth true wall, by the same density-point and nonflat-jet argument. Countability therefore identifies the given coefficient pair almost everywhere, even on a positive-area coincidence set without interior. The possible constant kernel has complex dimension at most one because \(F\ne0\). With \(b=0\) it is trivial. These constraints on a true match do not establish that every candidate geometry supplies a silent reweighting.

# Proposition 120. A positive pressure identity in each true exterior

## statement

Suppose that two original obstacles have equal data and let \(E\) be their unbounded common fluid. Fix either own exterior \(G\) with physical field \(U_G\). Extend the common field from \(E\) by zero to \(G\), obtaining \(f\), and put \(w=U_G-f\). Write \(H_V=-\Delta^D_V\), \(R_V=(H_V+\kappa^2)^{-1}\), \(c=(k^2+\kappa^2)^{-1}\), where \(\kappa>0\). Extend the operator on \(E\) by zero. The compact field \(w\) and its signed pressure \(h=(H_G-k^2)w\) satisfy
\[
 \langle f,(R_G-R_E)f\rangle
 =\langle w,R_Gw\rangle-c\|w\|_2^2
 =c^2\langle h,R_G h\rangle .
\]
This number is positive whenever \(G\setminus\overline E\) contains a room. The formula uses the field of \(G\) in every hidden common-fluid component.

## proof

The nested alternative has a smooth outer boundary. At a transverse exposed crossing the local common-fluid sector is Lipschitz. On its exposed faces the total trace is zero. The zero extensions across these faces give \(w\in H^1_0(G)\), supported in a bounded set, with \(\int|\nabla w|^2=k^2\int|w|^2\) by the Dirichlet identity on the rooms. Relative to \(G\), only an exposed face of the opposite wall can occur in \(h\). Its density is the outward normal derivative from the room. The own wall carries zero test trace, and integration on each Lipschitz sector gives no edge measure. This argument uses the exposed geometry from reference 27 and allows the two fields to differ in hidden fluid.

The bounded Dirichlet solution of \((H_G+\kappa^2)v=U_G\) is \(cU_G\). Indeed it solves the equation and has zero trace, and a bounded homogeneous solution is zero by the maximum principle on expanding balls with the regular radial solution of \((-\Delta+\kappa^2)b=0\) scaled to be one on the large sphere. The same assertion holds on \(E\). Thus \((R_G-R_E)f=cw-R_Gw\). Symmetry gives \(\langle U_G,R_Gw\rangle=c\langle U_G,w\rangle=c\|w\|^2\). The pairing converges absolutely by compact support and Yukawa decay. Subtracting \(w\) from \(U_G\) yields the first equality. For the second, integrate
\[
 (\lambda+\kappa^2)^{-1}-c+(\lambda-k^2)c^2
 =c^2(\lambda-k^2)^2/(\lambda+\kappa^2)
\]
against the spectral measure of \(w\). The linear term integrates to zero by its energy identity. If \(h=0\), the compactly supported field solves the homogeneous equation throughout the connected \(G\) and vanishes there by continuation. A true physical field cannot vanish in an open room.

# Proposition 121. The shortest return of the signed outer pressure under strict nesting

## statement

Suppose \(\overline B\subset A\) with positive clearance \(\ell=\operatorname{dist}(\partial A,\overline B)\). Freeze the actual complex pressure \(h=q_A\,dS\) on \(\partial A\) from the prescribed plane. One can also take its conjugate or a nonzero real quadrature. For the free and true inner-body Dirichlet resolvents set \(J(\kappa)=\langle h,(R_0-R_{G_B})h\rangle\). Then
\[
 \lim_{\kappa\to\infty}-\frac{\log J(\kappa)}{2\kappa}=\ell .
\]
The pressure autocorrelation of the difference of the two cosine wave propagators has first positive support point \(2\ell\).

## proof

Use the energy norm \(\|v\|_\kappa^2=\int(|\nabla v|^2+\kappa^2|v|^2)\). Then \(R_{G_B}h\), extended by zero, is the orthogonal projection of \(v=R_0h\) onto the extended space \(H^1_0(G_B)\). Consequently \(J\ge\kappa^2\int_B|v|^2\). Cutting off \(v\) in an \(\varepsilon\)-neighborhood of \(\overline B\) yields \(J\le C_\varepsilon(1+\kappa)^C e^{-2\kappa(\ell-\varepsilon)}\) by the free kernel \(e^{-\kappa r}/(4\pi r)\) and its first derivative.

There is an open ball inside \(B\) where the distance to \(\partial A\) is less than \(\ell+\varepsilon\). Almost every point has a unique nearest foot by differentiability of the distance. Almost every point is also a regular value of the smooth normal-coordinate map from \(\partial A\times\mathbb R\). At a point with both properties, compactness and local inversion preserve the unique nonfocal minimum on a smaller open neighborhood, and the nearest-foot map is a submersion. The true pressure, including any fixed nonzero real quadrature, is nonzero on a dense open part of \(\partial A\) by Dirichlet Cauchy uniqueness and the plane at infinity. Thus a still smaller closed ball of positive radius has uniformly bright feet. At each foot the distance has a positive definite tangential Hessian. Rescaling the two surface coordinates by \(\kappa^{-1/2}\) in the free layer integral gives \(v(x)=\kappa^{-1}e^{-\kappa\,\mathrm{dist}(x,\partial A)}(c(x)q_A(\pi x)+o(1))\) uniformly on that ball, with \(c(x)>0\). Gaussian domination on a small foot chart and a uniform distance gap off the chart justify the asymptotic. The lower bound on \(J\) now gives the opposite exponential rate as \(\varepsilon\downarrow0\).

For the wave assertion, the free and Dirichlet waves from a regularized source at distance \(\ell-\varepsilon\) from \(B\) agree until they can reach \(\partial B\). The difference then has zero initial data and boundary forcing there. It cannot return to the support of the test source before \(2(\ell-\varepsilon)\). Both finite-speed assertions follow by integrating the wave energy on backward light cones, where the lateral flux has the sign of outward energy loss. Approximation in the spatial form dual and a smooth time test give the gap up to \(2\ell\) for the actual pressure. The even cosine difference is tempered, since \(h\) is in the form dual for both Laplacians. The Fourier transform of \(e^{-\kappa|t|}\) in the spectral variable is \(2\kappa/(\kappa^2+\lambda^2)\). Thus pairing with the even wave difference gives \(2\kappa J(\kappa)\), with smoothing at \(t=0\) justified by the gap and spectral domination. A longer support gap would give a strictly faster exponential bound, contrary to the limit just proved.

# Proposition 122. The two pressure reflection energies at an exposed crossing

## statement

Let a distinct original match have nonempty transverse exposed seam \(C\). Let \(\Sigma_j\) be the open faces of \(\partial D_j\) facing \(E\) in the other open fluid, and put \(\sigma_j={\bf1}_{\Sigma_j}q_j\,dS_j\). Along each smooth seam circle use arclength \(s\) and inward face distance \(t\). Let \(n\) be the first transverse order with a nonzero coefficient somewhere on either seam trace and put \(q_j=a_j(s)t^n+O(t^{n+1})\). Write \(\alpha(s)\in(0,\pi)\) for the angle between the two cap rays. For \(i\ne j\) the two limits
\[
 \lim_{\kappa\to\infty}\kappa^{2n+2}
 \langle \sigma_j,(R_0-R_{G_{D_i}})\sigma_j\rangle
 =\int_C c_n(\alpha(s))|a_j(s)|^2\,ds
\]
are equal and positive. Here
\[
 c_n(\alpha)=\int_{u,v>0,\ z\in\mathbb R}
 (uv)^n\frac{e^{-L}}{4\pi L}\,du\,dv\,dz,\qquad
 L^2=z^2+u^2+v^2-2uv\cos(2\alpha).
\]

## proof

The two physical jets coincide on the common sector. The gradient at the rim is normal to both tangent planes, hence vanishes. Finiteness of \(n\ge1\) follows from boundary unique continuation as in references 550 and 567. Indeed vanishing of every conormal coefficient along an arc would kill every tangential derivative there. The zero trace and the normal recurrence in the Helmholtz equation then kill the full jet. At the first global order \(n+1\), the possibly nonzero transverse field polynomial is harmonic in the normal two-plane and independent of the longitudinal coordinate. To see this, use the zero Dirichlet trace and the conormal Taylor series on the first face to recover the transverse Taylor coefficients successively from the equation. All transverse jets through degree \(n\) vanish identically along the rim, as do their derivatives along the rim. The degree \(n+1\) term must vanish on each ray. In polar coordinates starting at the first ray it is \(A(s)r^{n+1}\sin((n+1)\theta)\). Wherever \(A(s)\ne0\) one has \((n+1)\alpha(s)\in\pi\mathbb Z\), with equal moduli of the two conormal coefficients. Both coefficients are zero where \(A(s)=0\).

For the kernel \(B_i=R_0-R_{G_{D_i}}\), positivity and the maximum principle bound \(0\le B_i(x,y)\) by each of the free Yukawa kernel and \(e^{-\kappa\,\mathrm{dist}(y,\partial D_i)}/(4\pi\,\mathrm{dist}(y,\partial D_i))\). Symmetry gives the latter bound also in \(x\). Localize the face integrals to small neighborhoods of the diagonal over \(C\). Off these neighborhoods at least one of the distance or chord bounds is exponentially small. In a seam chart set \(t_x=u/\kappa,\ t_y=v/\kappa,\ s_y=s_x+z/\kappa\). The rescaled kernel \(\kappa^{-1}B_i\) tends off the diagonal to the unit-mass halfspace reflection kernel \(e^{-L}/(4\pi L)\). Indeed uniform interior and exterior tangent balls bound the domain on the two sides. After dilation the fluid balls increase to its tangent halfspace and the complements of the material balls decrease to its closure. Their Dirichlet energy projections converge to the halfspace projection. In the decreasing case the limiting subspace consists precisely of \(H^1\) functions vanishing in the opposite open halfspace. The Green kernel convergence off the pole follows from the free bound and interior elliptic estimates. The halfspace kernel itself is given by reflection.

In these coordinates the geometric mean of the earlier bounds for \(\kappa^{-1}B_i\) is at most \(C e^{-c(r+b)}/\sqrt{rb}\), with \(r=(z^2+(u-v)^2)^{1/2}\) and \(b=\max(u,v)\). Transversality supplies the distance comparison with \(b\). Multiplication by \((uv)^n\) leaves an integrable majorant. Surface Jacobians tend to one in the chosen unit coordinates, so dominated convergence gives the formula. Interchanging the walls preserves \(\cos(2\alpha)\) and \(|a_j|\). This calculation uses both physical pressures only on their exposed sides.

These source tests use an auxiliary real decay parameter on the pressure frozen at the prescribed frequency. For instance a smooth angular incidence with regular wave \(j_1(kr)(\omega_x+i\omega_y)\) gives the same nonzero outgoing signal at concentric spheres \(b<a\) whenever \(j_1(ka)y_1(kb)-y_1(ka)j_1(kb)=0\) and \(j_1(kb)\ne0\). The outer pressure varies in phase and the return in Proposition 121 remains strictly detectable. The incident wave in this example has a smooth angular density. The implication for the prescribed unit plane remains open.

# Proposition 123. Independent pressure phases on the two sides of a closed crossing

## statement

Let \(C\) be one closed exposed transverse intersection of a distinct original pair with equal data. Let \(q_j\) be its two actual wall pressures. For any \(\beta\in\mathbb R^3\setminus\{0\}\) there do not exist constant pairs \((a_j,b_j)\ne(0,0)\), chosen separately for \(j=1,2\), such that
\[
 e^{-i\beta\cdot x}(a_j q_j+b_j\bar q_j)\in\mathbb R
\]
on the two respective exposed collars of \(C\). Each collar can be arbitrarily narrow. The same assertion holds for \(e^{-i\phi(x)}\) if \(\phi\) is smooth and single-valued near \(C\) and \(\nabla\phi\) never vanishes on it.

## proof

Fix \(V=aU+b\bar U\), using the physical common exterior sector. Along a dense union of open arcs its first nonzero homogeneous transverse term \(P_m\) has constant degree and its coefficient is nowhere zero. Indeed on any given open arc choose the lowest degree with a coefficient that is nonzero somewhere, and shrink to where it is nonzero. If there is no degree on an open arc, all transverse Taylor coefficients vanish identically there. Their tangential derivatives vanish too, contradicting boundary unique continuation on the smooth own wall. The two planes \(e^{ikd\cdot x}\) and \(e^{-ikd\cdot x}\) are linearly independent at infinity modulo decaying fields, so the nonzero selector cannot produce the zero solution.

Use coordinates \(x=C(s)+y_1e_1(s)+y_2e_2(s)\) in an orthonormal frame of the normal planes, with the first ray at angle zero. As in Proposition 122,
\[
 P_m=A(s)r^m\sin(m\theta),\qquad \sin(m\alpha)=0,\qquad A(s)\ne0 .
\]
Here \(\alpha\) is the angle between the two rays in the exposed sector. At transverse degree \(m-1\) in the equation, \(\Delta_yP_{m+1}\) has coefficients that are real multiples of \(A(s)\). In fact the coefficients of \(\partial_s\partial_y\) are \(O(|y|)\), the purely transverse second-order coefficients are \(\delta_{ij}+O(|y|^2)\), and the normal first-order coefficients are real. Thus no derivative of \(A\) in \(s\) enters this degree. The two true face curves in each fixed normal section have parametrizations \(t\tau_j+t^2v_j+O(t^3)\), with \(\tau_j\) unit and \(v_j\) real. Their zero traces give \(P_{m+1}(\tau_j)=-v_j\cdot\nabla P_m(\tau_j)\). It follows that \(\operatorname{Im}(\bar A P_{m+1})\) is harmonic homogeneous of degree \(m+1\) and vanishes on both rays. A planar harmonic of this degree vanishing on the first ray is a multiple of \(r^{m+1}\sin((m+1)\theta)\). Since \(\sin((m+1)\alpha)=\cos(m\alpha)\sin\alpha\ne0\), that multiple is zero.

Consequently the conormal of \(V\) on each punctured face has the expansion
\[
 q_{V,j}(s,t)=A(s)t^{m-1}\bigl(c_j(s)+b'_j(s)t+O(t^2)\bigr),
 \qquad c_j,b'_j\in\mathbb R,\quad c_j\ne0 .
\]
The normal has longitudinal component \(O(t)\), so its product with the longitudinal derivative \(O(t^m)\) does not enter these two orders. All the other first geometric corrections are real. The inward phase derivative therefore tends to zero on each face as \(t\downarrow0\). This calculation takes place on the true common wedge throughout.

Apply the conclusion independently to the selectors on the two faces. Their regular arc sets have dense open intersection. The asserted real-phase condition would give \(\nabla\phi\cdot\tau_1=\nabla\phi\cdot\tau_2=0\) on this intersection. The two rays span the normal plane, so \(\nabla\phi\) is tangent to \(C\) everywhere by continuity. At an extremum of \(\phi|_C\) its tangential component also vanishes, a contradiction.

In particular, two complete physical pressures with phases of possibly different ellipses \(C_j e^{i\beta\cdot x}+D_j e^{-i\beta\cdot x}\), \(|C_j|\ne|D_j|\), cannot give an equal-data crossing. An invertible real-linear change of each pressure takes the corresponding ellipse to a single exponential. Even one pressure satisfying the asserted condition forces each closed exposed seam to be tangent to the surface gradient of \(\beta\cdot x\). On a strictly convex wall with regular Gauss poles this puts both poles on every seam, leaving at most one circle and requiring the other body to extend past both support heights. An arbitrary prescribed-plane pressure need not have such a phase. The complete-chamber rank for the prescribed \(\beta=kd\) and one common selector was previously obtained in native source 58-PV2 by a global argument. Here the two selectors are independent and only local collars are tested.

# Proposition 124. Directional moments of a single physical field

## statement

Let \(U=e^{ikd\cdot x}+s\) be the total field of an original obstacle. Let \(\chi\) be a compactly supported bounded weight that equals a nonzero constant on some open subset of its fluid. The products below are assumed integrable. Zero extension through the material is allowed. Given any finite list of distinct monomials \(U^j\bar U^l\), including the constant if desired, the functions
\[
 t\longmapsto\int_{e\cdot x=t}\chi U^j\bar U^l\,dS
\]
are linearly independent over \(\mathbb C\) for every slicing direction \(e\) outside a proper real algebraic subset of \(S^2\). For a fixed window, one full-measure residual set of directions works for all polynomial degrees.

## proof

Suppose first that \(\sum P_{jl}(\partial)(U^j\bar U^l)=0\) on an open fluid patch, where all symbols are homogeneous of one degree \(m\). This identity continues to infinity in the connected own fluid. The compact wall representation gives asymptotic expansions to every finite order, with their differentiated expansions. The only spherical radial carrier of \(s\) is \(e^{ikr}\), and its leading coefficient is \(C(\theta)/r\), where \(C=F/(4\pi)\). Rellich's lemma and \(|p|=1\) on the wall give \(C\not\equiv0\).

A term on the ray \(r\theta\) has phase \(kr(A\,d\cdot\theta+B)\) for integer labels \(A,B\). On an open part of \(\{C\ne0\}\) the finitely many different labels under consideration have distinct frequencies. Their coefficients vanish at each inverse order, by induction and radial averaging against each frequency. At order \(r^{-a}\), \(a\ge1\), a term with \(B=a\) uses exactly \(a\) copies of the leading outgoing wave and uses no incoming spherical factor. For fixed \(h=j-l\), the coefficient with \(A=h-a\) is
\[
 (ik)^m C(\theta)^a
 \sum_{j-l=h}\binom ja P_{jl}\big((h-a)d+a\theta\big).
\]
The rays through the displayed sphere patch fill an open cone after omitting its tangent directions. Homogeneity makes the polynomial sum identically zero. Starting at the largest \(j\) for each \(h\) and decreasing \(a\) eliminates every \(P_{jl}\) with \(j>0\). The conjugate calculation eliminates the remaining nonconstant monomials. Only a positive-order operator applied to the constant can survive.

For the finite list of length \(N\) form the rows \(M_r(\xi)=(\int(\xi\cdot x)^r\chi U^j\bar U^l\,dx)_{jl}\). If their rank over the rational function field of \(\xi\) were \(h<N\), the cofactors of \(h\) independent rows on \(h\) pivot columns and one additional column would give a nonzero polynomial vector \(P\) killing every row. All its entries have the same homogeneous degree, the sum of the chosen row orders. The rank-zero case uses a constant coordinate vector. Summing the moment series gives the vanishing of \(\sum P_{jl}(\xi)\int e^{\xi\cdot x}\chi U^j\bar U^l\,dx\). Fourier inversion gives the preceding differential identity with the weight inside the derivatives. On the constant-weight patch all nonconstant-monomial coefficients vanish by the far-field argument. A remaining coefficient of the constant monomial times the transform of \(\chi\) also vanishes, forcing that coefficient to be zero. Thus an \(N\)-row determinant is a nonzero homogeneous polynomial. Its squared modulus on real directions gives the required algebraic exception. Countable intersection proves the simultaneous assertion.

# Proposition 125. Coupling of the two quadratures in a bounded comparison chamber

## statement

Let \(W\) be a connected bounded comparison chamber in which a true original field has two independent real quadratures \(u,v\in H^1_0(W)\) at \(k^2\). For almost every axis \(e\), put \(I=e\cdot W\) and view the two zero-extended slices as columns \(X(t)\) in \(L^2(e^\perp;\mathbb R)\). There is an orthonormal frame \(Z\) for their span satisfying \(Z^*Z'=0\). In that frame the true fields give an invertible \(2\times2\) ground-state matrix \(P(t)\) on \(I\) for the Dirichlet form of
\[
 -\partial_t^2+V(t),\qquad
 V=(\nabla_\perp Z)^*(\nabla_\perp Z)+Z'^*Z'.
\]
The bottom is \(k^2\) with multiplicity exactly two. The traceless parts of \(V(t)\) span the plane of real traceless symmetric matrices. Every nonzero real linear functional on this plane takes both signs on sets of positive measure.

## proof

A deficient slice contains an open planar patch on which a real quadrature of the physical total vanishes. Where \(U\ne0\) such a patch belongs to a constant-phase leaf. Some open subpatch has nonzero phase gradient, since vanishing of both normal Cauchy data would make the quadrature zero globally. Cover the regular phase set by countably many analytic coordinate boxes with connected plaques and one phase parameter. Flatness on an open part extends to the plaque by analyticity. Its normal is attained on the chosen transversal of the box, so all such normals lie in countably many analytic curve images on the sphere. Patches with \(U=0\) lie on a regular nodal component of \(u\) after shrinking, by the same Cauchy argument. There are at most countably many flat regular components. Outside these exceptions \(M=X^*X>0\) at every interior height.

Zero extension gives \(X\in H^1(\mathbb R;L^2)\) with zero endpoint traces. Testing each weak equation with the other field times a function of \(t\) gives \(X^*X'=M'/2\), since the antisymmetric part is constant and compactly supported. Testing the symmetric products gives
\[
 M''=2X'^*X'+2(\nabla_\perp X)^*(\nabla_\perp X)-2k^2M .
\]
In particular \(M\in W^{2,1}\). Solve \(P'=PM^{-1}M'/2\) with \(P(t_0)=M(t_0)^{1/2}\) at one interior height. Then \(P^TP=M\), \(Z=XP^{-1}\) has \(Z^*Z'=0\), and substitution in the last equation gives \(P''=(V-k^2I)P\). All coefficients here are locally integrable. The matrix \(L=P'P^{-1}\) is symmetric. For compactly supported vector tests \(b\) the form minus \(k^2\|b\|^2\) equals \(\int |b'-Lb|^2\). Each \(Pc\) has zero endpoint traces and finite form energy \(k^2\|Pc\|^2\), by the weak energy identity for \(Xc\). Endpoint cutoffs converge in the form norm since \(\varepsilon^{-2}\int_0^{2\varepsilon}|b|^2\le C\int_0^{2\varepsilon}|b'|^2\) in endpoint coordinates. Thus these columns belong to the Friedrichs form domain. The square identity forces every ground section to satisfy \(b'=Lb\) on compact interior intervals. There are exactly two independent ground sections.

If one constant orthogonal basis diagonalized \(V\) almost everywhere, the two scalar sectors would each supply a ground section. This follows by projection and invertibility of \(P(t_0)\), since the entire ground space has dimension two. Hence two fixed coefficient vectors \(a,b\) would satisfy \(a^TM(t)b=0\) everywhere. Proposition 124 applied to \(\mathbf1_W\) and the three degree-two observables gives \(\operatorname{span}_{\mathbb R}\{M(t)\}=\operatorname{Sym}_2\) outside a proper algebraic exceptional set. This precludes simultaneous diagonalization and gives the claimed two-dimensional traceless span.

Every nonzero linear functional on traceless symmetric matrices is a multiple of an off-diagonal coefficient in some constant orthogonal basis. Suppose such a coefficient \(V_{12}\le0\). At an interior \(t_0\) take a ground state \(b=Pc\) with \(b_1(t_0)=0,b_2(t_0)=1\). Replacing its components by their absolute values cannot increase the form. The resulting nonnegative vector \(h\) is another ground state. On each compact subinterval \(h_i''\le(V_{ii}-k^2)h_i\). An interior zero of \(h_i\) also has zero first derivative, and integration twice on a sufficiently short interval forces \(h_i\) to vanish there and then throughout \(I\). Hence \(h_1=0\) and \(h_2>0\), giving \(V_{12}=0\) everywhere in the almost-everywhere sense. This would diagonalize \(V\), already excluded. The reverse sign follows by a constant change of basis. This coupling is a necessary condition on an actual room of either original configuration.

# Proposition 126. A uniform lower bound for scattered amplitude inside a comparison chamber

## statement

Fix a ball \(H\) and \(0<a\le A<\infty\). There exists \(\eta>0\) depending only on these parameters such that for every open \(W\subset H\), every Dirichlet eigenfield \(U\in H^1_0(W;\mathbb C)\) at \(a\le k\le A\), every unit \(e\), and every \(\beta\), both signs of \(\Re(e^{-i\beta-ik e\cdot x}U)\) have \(L^2(W)\) norm at least \(\eta\|U\|_2\). In an actual comparison room for the prescribed plane this gives
\[
 \big\|(|s_D|-1)_+\big\|_{L^2(W)}\ge\eta\|U\|_{L^2(W)} .
\]
There is a set of volume bounded below by a positive constant depending only on \(H,a,A\) where \(|s_D|\ge1+\eta\|U\|_2/\sqrt{2|H|}\).

## proof

Suppose a normalized failing sequence exists. After changing \(\beta\) and extracting, take the negative parts tending to zero, \(b_n=k_ne_n\to b\), and write the demodulated zero extensions as \(r_n+ih_n\). They converge strongly in \(L^2(H)\) and weakly in \(H^1_0(H)\) to \(r+ih\) of norm one, with \(r\ge0\). In \(W_n\), \(\Delta r_n=f_n=2b_n\cdot\nabla h_n\), whose zero extensions converge weakly to \(f=2b\cdot\nabla h\).

For \(t=1,1/2,\ldots\) extract strong limits \(R_t\) of the zero-extended Dirichlet resolvents \((1-t\Delta_{W_n})^{-1}\) on \(L^2(H)\). The extraction follows by compactness in \(L^2\) for a countable dense set of inputs and contraction. For fixed \(t\), weakly convergent inputs have strongly convergent outputs, by the uniform \(H^1_0(H)\) bound and self-adjointness. On nonnegative inputs \(R_t\) is dominated by the full-space resolvent \(S_t=(1-t\Delta)^{-1}\) by the weak maximum principle before taking limits. The resolvent identity gives \(R_t=R_1(tI+(1-t)R_1)^{-1}\), so \(R_t\to\Pi\) strongly as \(t\downarrow0\), with \(\Pi\) the projection onto the closed range closure of \(R_1\).

This projection is multiplication by the indicator of a measurable subset \(S\) of \(H\). Indeed its range is the closure of the strong \(L^2\) limits of sequences in \(H^1_0(W_n)\) bounded in \(H^1\). These limits include the range of \(R_1\). Conversely, for \(g\perp\operatorname{ran}R_1\) and any such sequence \(v_n\),
\[
 |\langle g,v_n\rangle|^2\le
 \langle g,(1-\Delta_{W_n})^{-1}g\rangle\,\|v_n\|_{H^1}^2\ \longrightarrow\ 0 .
\]
This closed space and its orthogonal complement are invariant under bounded smooth real multipliers. Commuting the projection with those multipliers and applying it to \(1\) shows it is multiplication by an idempotent bounded function. Thus \(r,h\) are supported in \(S\), and the Sobolev level-set property gives \(\nabla h=0\) almost everywhere off \(S\). In particular \(\Pi f=f\).

Passing the exact resolvent equation to the limit gives \(r=R_t(r-tf)\). Positivity and domination give \(S_t r\ge r+tR_t f\) on all of space by zero extension. Testing against smooth nonnegative functions and taking \(t\downarrow0\) shows that \(\Delta r-2b\cdot\nabla h\) is a positive compact distribution. It has total mass zero. Integration along \(b\) now makes the line projection of \(r\) compact and harmonic on \(b^\perp\). Since \(r\ge0\), this implies \(r=0\). The resolvent equation gives \(R_t f=0\), whence \(f=0\). Since \(b\ne0\), compact support and \(b\cdot\nabla h=0\) give \(h=0\), a contradiction. This proves the uniform sign assertion.

For \(e=d,\beta=0\), one has \((|s_D|-1)_+\ge r_-\). The uniform Dirichlet bound \(\|U\|_\infty\le Ck^{3/2}\|U\|_2\) follows by applying the Dirichlet heat semigroup at time \(k^{-2}\) and dominating by the free Gaussian kernel. The part with \(r_-\le\eta\|U\|_2/\sqrt{2|H|}\) accounts for at most half the squared lower bound for \(\|r_-\|_2\). The uniform pointwise bound gives the positive volume asserted above. The single far field does not give the integral over the private chamber.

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

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
