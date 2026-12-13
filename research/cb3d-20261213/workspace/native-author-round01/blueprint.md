# Working draft on the single-plane-wave obstacle problem

**Status.** The original alternative is open in this draft. Proposition 6 gives a finite upper bound on the number of connected obstacles that can produce any one attainable full far field. Proposition 2 tests the prescribed plane wave for a specified pair. Propositions 3–4 and Corollary 5 exclude matching on confocal ellipsoids and quantify the incident correction required nearby. There is no original-target verifier verdict.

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

**Open.** Proposition 6 gives a finite ambiguity set, with different convex hulls for its different members. An unresolved step is to show that every attainable unit-plane far field permits only one such hull, or to realize two. In the equivalent test (1) the same issue is whether the form can have a null vector for a distinct admissible pair. Proposition 3 excludes this by a common differential operator in the confocal case. The estimates in Proposition 4 and Corollary 5 apply near those geometries. No singular instance of (1) meeting the original hypotheses has been constructed. No full candidate has been submitted to the verifier.
