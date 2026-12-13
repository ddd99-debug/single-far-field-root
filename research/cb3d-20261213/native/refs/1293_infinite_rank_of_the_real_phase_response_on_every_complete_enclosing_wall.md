# Real shape variations have infinite phase rank on every complete enclosing surface

## Statement

Fix an original nonempty bounded smooth sound-soft solid \(A\subset\mathbb R^3\) with connected material, compact connected embedded one-sided wall and connected own exterior. Use one preassigned plane \(p_d=e^{ikd\cdot x}\), \(k>0\), \(|d|=1\), of coefficient one. Let \(U_A\) be its true total and \(q_A=\partial_{\nu_A}U_A\). Throughout, both surface normals point out of the respective materials. On any prescribed nonempty open disk \(Y\subset\partial A\) allow real smooth normal velocities \(h\) supported compactly in \(Y\). The physical shape derivative \(v_h\) is the outgoing solution with boundary trace \(-q_A h\).

Let \(B\) be any original smooth solid with \(\bar A\subset B\); put \(\Gamma=\partial B\). Its topology, size and positive clearance are arbitrary. For **every** measurable unit complex function \(\ell\) on \(\Gamma\),
\[
 C_c^\infty(Y;\mathbb R)\longrightarrow L^2(\Gamma;\mathbb R),\qquad
                h\longmapsto \Im(\bar\ell\,v_h|_\Gamma)                       \tag{1}
\]
has infinite real rank. In particular on a nonempty relatively open part of this specific enclosing surface the map \(h\mapsto v_h(x)\) attains the whole complex plane over the reals. Any prescribed finite number of real linear restrictions on the smooth controls leaves (1) of infinite rank. No holding fixed of the incident amplitude, frequency or direction is relaxed.

If \(\Gamma\) is real analytic, then for every \(m\) there is an open dense set of \(m\)-tuples in \(\Gamma^m\) on which the simultaneous map \(h\mapsto(v_h(x_1),\ldots,v_h(x_m))\) is onto \(\mathbb C^m\) over the reals. The tuple can therefore be selected in any prescribed product of open wall disks. The same holds after any fixed finite list of real homogeneous linear restrictions on \(h\).

If \(A,B\) are a putative *actual* strictly nested pair with equal full complex far field at the one prescribed plane, no assumption of analyticity of the competitor is needed in this last conclusion. On its whole wall let \(q_B=\partial_{\nu_B}U_A=\partial_{\nu_B}U_B\). The unresolved physical operator in the archived real boundary-control calculation satisfies
\[
             h\longmapsto \Im\big(\overline{q_B}\,v_h|_\Gamma\big)
                \quad\hbox{has infinite real rank on every open wall disk}.       \tag{2}
\]
At arbitrarily many generic wall points, independent residuals in this phase cannot be canceled to first order by arbitrary real motions of the outer wall. The same infinite-rank conclusion in the quotient persists if variations of \(k,d\) are allowed, because they contribute at most three real directions. It is a conclusion about a stipulated positive-clearance configuration, not an exclusion of an isolated pair. The kernel or cokernel of (1) is not asserted to be finite.

## Proof

We first prove the wave propagation identities needed at the real frequency, including at Dirichlet shell eigenvalues. Write \(\Gamma_0=\partial A,\ \Gamma_1=\Gamma\). Let \(P^\pm:L^2(\Gamma_0)\to L^2(\Gamma_1)\) denote the trace on the outer wall of the outgoing or incoming exterior Dirichlet solution for an arbitrary complex inner trace. The kernels are \(P^\pm(x,y)=\partial_{\nu_A(y)}G_A^\pm(x,y)\), \(x\in\Gamma_1,\ y\in\Gamma_0\), with \((\Delta+k^2)G=-\delta\). They are smooth on the separated compact product and are complex conjugate. Thus each \(P^\pm\) is Hilbert-Schmidt. Both are injective with dense range. For injectivity, zero outer trace eliminates the wave in the exterior of \(B\) by radiation uniqueness, then everywhere in \(G_A\) by continuation. The recovered inner Dirichlet datum is zero. For an \(L^2\) datum the Poisson representation has that datum as its weak trace. One can see this by transposition: for a compactly supported \(L^2\) volume load in a fixed ball the local opposite-radiation Dirichlet resolvent is bounded into \(H^2\) near the smooth wall, so its conormal in \(L^2(\Gamma_0)\) is bounded by the norm of the load. Green's identity therefore bounds the local \(L^2\) norm of the Poisson field by its \(L^2\) boundary datum. Approximation by smooth data preserves the Green testing identity against smooth compact collar functions with zero wall value. Their conormals can be prescribed arbitrarily in \(C^\infty(\Gamma_0)\) using a normal linear cutoff, which proves the weak-trace assertion. For density, if a trace on \(\Gamma_1\) is orthogonal to the range, form its opposite-radiation single layer on \(\Gamma_1\) using \(G_A^\mp\). It has zero Cauchy data on \(\Gamma_0\). The shell \(B\setminus\bar A\) is connected: a path in \(B\) from any of its points to \(A\) meets the connected full exterior collar of \(\partial A\) inside \(B\) before entering \(A\). Continuation makes the layer zero in the shell. Its trace on \(\Gamma_1\) is continuous in the Sobolev sense. Radiation uniqueness outside \(B\) then makes its exterior value zero, so its normal jump and hence its density are zero.

There is a bounded invertible \(H:L^2(\Gamma_1)\to L^2(\Gamma_1)\) such that
\[
                     P^+=H P^-,\qquad H-I\ \text{is trace class}.              \tag{3}
\]
Let \(\Lambda_1^\pm\) be the exterior outgoing and incoming Dirichlet-to-Neumann operators for \(B\), with the same outward-from-material normal. Their difference is smoothing. Indeed \(\Lambda_1^-=(\Lambda_1^+)^*\) on smooth traces by the incoming-outgoing Green identity. The polarized flux identity gives \((\Lambda_1^+-\Lambda_1^-)/(2i)= k E^*E/(16\pi^2)\), where \(E\) is the outgoing Dirichlet-trace-to-FF4 operator (the FF4 outgoing coefficient is \(e^{ikr}F/(4\pi r)\)). The kernel of \(E\) is smooth on \(S^2\times\Gamma_1\) by the fixed smooth obstacle Green representation, or by reciprocity with the smooth plane-wave conormal. Thus the difference extends to a smoothing trace-class operator on \(L^2\). Let \(S_A^+\) now denote the *trace on \(\Gamma_1\)* of the single layer on that wall with outgoing Green kernel of \(A\). It is bounded on \(L^2(\Gamma_1)\): the only diagonal singularity is the ordinary integrable \(1/(4\pi|x-y|)\) on a smooth compact surface. Put
\[
                   H=I+S_A^+(\Lambda_1^+-\Lambda_1^-).
\]
Given smooth inner trace \(f\), keep its incoming solution in the shell and continue its trace \(g=P^-f\) outside \(B\) by the outgoing exterior solution. The outer-minus-inner normal jump at \(\Gamma_1\) is \((\Lambda_1^+-\Lambda_1^-)g\). Adding the outgoing single layer with this density cancels the jump since a positive density has jump minus that density. Its trace on \(\Gamma_0\) is zero. The glued field is the outgoing Dirichlet solution for \(f\) at \(A\), proving (3) on a dense class. Reversing the two radiation signs gives \(H'=I+S_A^-(\Lambda_1^--\Lambda_1^+)\) with \(H'P^+=P^-\). By the two dense ranges \(H'H=HH'=I\). This proof uses no Dirichlet inverse on the bounded shell.

Every disk \(Y\) contains a smaller disk on which \(q_A\ne0\) and the phase map \(m=q_A/\bar q_A\) has a regular point. Indeed if the conormal vanished on any wall disk the total would have zero Cauchy data there; if it took values in one fixed real line on such a disk a fixed real quadrature would have zero Cauchy data. Extension by zero locally and unique continuation rule out both cases. No real quadrature can vanish in the entire true exterior: on distant points along incident-axis lines that quadrature of the plane takes values of modulus one, whereas the scattered wave decays. Thus on any sufficiently small disk avoiding zeros a smooth phase cannot be constant on any open subdisk. Its differential is nonzero somewhere. Choose a smaller relatively compact coordinate rectangle \(Y_0\subset Y\) about such a point with \(|q_A|\) bounded below and, in coordinates \((s,t)\in J\times L\), \(m=e^{is}\), where \(J\) is an open arc of positive length less than \(2\pi\), \(L\) a nonempty interval. The surface measure has a smooth positive density.

Write \(K=P^-|_{Y_0}\) with extension by zero from \(L^2(Y_0)\). This is an injective Hilbert-Schmidt map. Suppose (1) had finite real rank already for smooth controls supported inside \(Y_0\). The sign of \(v_h\) is irrelevant. On real \(h\) the complex-linear operator
\[
            P^+(q_A h)-\ell^2 P^-(\bar q_A h)
             = 2i\ell\,\Im\big(\bar\ell\,P^+(q_A h)\big)
\]
therefore has finite-dimensional image on those controls. By complexification and density its complex \(L^2(Y_0)\)-operator has finite rank. Division by \(\bar q_A\) on \(Y_0\) and (3) give
\[
       K M=QK+R,\qquad M f=m f,\qquad Q=H^{-1}M_{\ell^2},                     \tag{4}
\]
where \(R\) has finite rank \(r\) and \(M_{\ell^2}\) denotes multiplication by \(\ell^2\). The angular symbol \(M\) in (4) is unitary on \(L^2(Y_0)\). Since \(H^{-1}-I\) is trace class and \(|\ell|=1\), \(Q\) is bounded invertible with \(Q^*Q-I\) trace class.

We give the operator obstruction explicitly. Set \(D=K^*K\), \(D_1=M^*DM\), \(D_2=K^*Q^*QK\). For \(\epsilon>0\) put \(p_\epsilon(D)=D(D+\epsilon I)^{-1}\). These are positive trace-class contractions since \(D\) is trace class, and tend strongly to \(I\) as \(\epsilon\downarrow0\) by injectivity. Formula (4) gives \(\operatorname{rank}(D_1-D_2)\le2r\): expand the difference as \((QK)^*R+R^*(QK+R)\). The resolvent identity gives the same rank bound for \(p_\epsilon(D_1)-p_\epsilon(D_2)\), of operator norm at most one as a difference of positive contractions.

Moreover \(\|p_\epsilon(D_2)-p_\epsilon(D)\|_1\to0\), where the subscript denotes trace norm. Its difference, with the indicated order, equals
\[
 \sqrt\epsilon(D+\epsilon I)^{-1}K^*
   (Q^*Q-I)\,K(D_2+\epsilon I)^{-1}\sqrt\epsilon .
\]
The left factor and its adjoint are uniformly bounded and converge strongly to zero, by polar decomposition of \(K\) and the spectral multipliers \(\sqrt{\epsilon\lambda}/(\lambda+\epsilon)\). The right factor is uniformly bounded, by \(K=Q^{-1}(QK)\) and the same estimate for \(QK\). Finite-rank approximation to the middle trace-class factor now proves trace-norm convergence. Consequently
\[
            \limsup_{\epsilon\downarrow0}\|[p_\epsilon(D),M]\|_1\le2r .      \tag{5}
\]

To contradict (5), identify \(L^2(Y_0)\) unitarily with \(L^2(J,ds/(2\pi))\otimes L^2(L,dt)\) by removing the smooth density; \(M\) is multiplication by \(e^{is}\) on the first factor. On the full circle let \(S\) be multiplication by \(e^{is}\) and \(P_+\) projection on the Fourier modes \(n\ge0\). Then \([S,S^*P_+]\) is the negative rank-one projection on the mode \(n=-1\), as is checked on \(e^{ins}\). Compress \(S^*P_+\) to \(L^2(J)\) by extension by zero followed by restriction. Since the arc projection commutes with \(S\), its commutator with the arc multiplication is the same compressed rank-one operator. Its trace is \(-|J|/(2\pi)\) and the compressed test has norm at most one. Tensor this test with a rank-\(N\) orthogonal projection in \(L^2(L)\), giving a contraction \(Y_N\). Then \([M,Y_N]\) has finite rank and trace \(-N|J|/(2\pi)\). By strong convergence of \(p_\epsilon(D)\) and cyclicity of the trace,
\[
 \frac{N|J|}{2\pi}
   =\lim_{\epsilon\downarrow0}
       \left|\operatorname{Tr}\big(p_\epsilon(D)[M,Y_N]\big)\right|
   =\lim_{\epsilon\downarrow0}
       \left|\operatorname{Tr}\big([p_\epsilon(D),M]\,Y_N\big)\right|
   \le 2r .
\]
The interval \(L\) supplies arbitrarily large \(N\). This contradicts finite rank and proves (1) on arbitrary input patches. Restricting the controls further by finitely many real linear conditions alters their algebraic image by at most finite codimension.

For the evaluation assertions, work in any such finite-codimensional space of smooth controls. If the real values of its outputs had dimension at most one at every \(x\), choose measurable lines containing those values: choose a countable dense subset of the output functions in their uniform norm and at each point take the line of the first nonzero value, or a fixed line if all vanish. Such a dense subset exists as \(C(\Gamma)\) is separable. A measurable unit representative \(\ell\) gives zero projection on the restricted space and hence finite-rank projection on all controls. This contradicts (1). Thus two outputs have nonzero real determinant at some point, and on a disk by continuity. Impose vanishing of all complex evaluations already selected as extra real linear constraints and repeat. Induction supplies a tuple with full simultaneous rank, since the next evaluation is surjective on the kernel of the preceding evaluations. With an analytic \(\Gamma\), the outputs for fixed smooth controls are analytic in the open fluid of \(A\), and their restrictions are analytic on the wall. Choose \(2m\) controls exhibiting full rank at that tuple. Their real evaluation determinant is analytic on connected \(\Gamma^m\), so full rank holds on an open dense set.

For a true strict match the true \(A\)-field is analytic across \(\Gamma\) and vanishes there. In any compact coordinate box in that fluid, the analytic common zero set is subanalytic of dimension at most two by unique continuation. In its open regular two-dimensional locus the compact smooth wall is relatively closed and locally open wherever it meets a stratum. Thus it takes entire connected regular sheets, locally finitely many; its remaining points are limits of these, since the lower-dimensional locus cannot contain a wall disk. Taking smaller boxes to discard their artificial edges makes the wall locally subanalytic. In a graph chart a smooth subanalytic graph is analytic by Tamm’s theorem (van den Dries and Miller, https://doi.org/10.5802/aif.1438). This is also the compact-sheet recognition in the archived full proof of enclosure classification. The analytic \(q_B\) does not vanish on any disk and is nonzero almost everywhere. Choose \(\ell=q_B/|q_B|\) there, with any values at its zeros. Multiplication by \(|q_B|\) is injective on \(L^2\); hence (2) has infinite rank globally. All its smooth-control images are real analytic, so restriction to any open disk is injective on this image by continuation. For the physical marked wall trace the first variation equals \(v_h(x)+h_B(x)q_B(x)\) when the outer wall moves with real speed \(h_B\). The imaginary projection in (2) kills the second term pointwise. Choose full-rank tuples with \(q_B\) nonzero at every point, an open dense condition. The imaginary coordinates there can be prescribed independently. Derivatives in the three experiment parameters add only a finite-dimensional subspace of the residual space. These facts establish the stated scope without asserting persistence or absence of an exact original match.

## Prior work and sources

The full archived proof at Git object ca5bd8b5e32425123a5b606df905b4425eb55a7d, especially Sections 2, 5 and 8, established the smooth real boundary operator, the physical adjoint constraint, rank at generic points of the *three-dimensional fluid*, and left the prescribed complete outer wall undecided. Its accepted-scope report is 33f05166092605f14aa9a5c19e1a02b48179888f. B001, 08c8a9319b2bbf59013724132c151dd5bce025d7, gives the constant adjoint obstruction at a genuine root. Infinite rank here is compatible with that obstruction and supplies neither dense range nor an exact nonlinear counterpair. The classification and full smooth-wall analyticity proof are in all-smooth-enclosing-rivals-and-uniform-exposed-curvature-for-an-analytic-reference.md and its accompanying complete packet. For the standard exterior Dirichlet layer argument see R. Kress, *Boundary integral equations in time-harmonic acoustic scattering*, Section 1, https://doi.org/10.1016/0895-7177(91)90068-I. The trace-class and Fourier commutator argument above is proved explicitly.

