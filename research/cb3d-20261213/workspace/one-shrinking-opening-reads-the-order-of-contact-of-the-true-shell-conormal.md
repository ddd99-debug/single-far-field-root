# A single small opening detects the first unmatched conormal jet of a prescribed plane

## Statement

Let \(C\Subset D\) be original three-dimensional sound-soft bodies, with \(k>0,d\in S^2\) and precisely the unit plane \(e^{ikd\cdot x}\). On the outer wall \(\Gamma=\partial D\) let \(g_d=\partial_\nu U_D(k,d)\) and \(\mathcal M\) be the complex span of all outer conormals of real Dirichlet eigenfunctions of \(\Omega=D\setminus\bar C\) at \(k^2\), zero if this is not an eigenfrequency. The normal points out of \(D\). Fix *any* \(x\in\Gamma\); remove just the geodesic disk of radius \(\epsilon\) about it from the complete surface and set \(K_{\epsilon,x}\) equal to the remaining hard surface together with \(\bar C\). Put \(H_{\epsilon,x}=F_{K_{\epsilon,x}}(k,d)-F_D(k,d)\) in FF4 units and use the measured scalar
\[
 L_d(H)=H(d)-\frac{ik}{8\pi^2}
              \int_{S^2}H(\theta)\overline{F_D(k,d;\theta)}\,d\theta .
\]
Use \(\operatorname{ord}_x f\) for the degree of the first nonzero tangential Taylor term at \(x\) in smooth coordinates, with value infinity for a flat germ. Set
\[
                 v=\sup_{q\in\mathcal M}\operatorname{ord}_x(g_d-q).
\]
Coordinates may be taken geodesic and orthonormal at the center. If \(v<\infty\), then
\[
             \lim_{\epsilon\downarrow0}\epsilon^{-(2v+3)}
                          L_d(H_{\epsilon,x})=a_{x,d}>0.              \tag{1}
\]
The limit is real, and is given by the explicit polynomial projection in the proof. A flat residual gives \(H_{\epsilon,x}=O(\epsilon^N)\) in each fixed \(C^a(S^2)\) norm for every \(N\). Thus decay of the scalar faster than all powers is equivalent to formal agreement with **one** shell conormal at that point, at arbitrary multiplicity. A real-analytic connected outer wall makes this equivalent, even at any one chosen point, to \(F_C(k,d)=F_D(k,d)\).

There is a finite-order alternative on *every smooth outer wall*. For this pair and frequency there is an integer \(n\ge0\), independent of \(d\), such that the original columns agree exactly if and only if
\[
                 L_d(H_{\epsilon,x})=o(\epsilon^{2n+5})
                        \quad\hbox{at every }x\in\Gamma .              \tag{2}
\]
Each test opens one disk only. The same incidence and frequency are used throughout. In the analytic-wall case there are also constants \(N,c,C_1,\epsilon_0>0\), with \(N\) an integer, for any one chosen center and any positive-area observation aperture \(P\), such that for *all* \(d,\ 0<\epsilon<\epsilon_0\),
\[
 c\epsilon^{2N+3}\|F_C-F_D\|_{L^2(P)}^2
 \ \le \Re L_d(H_{\epsilon,x})\le
 C_1\epsilon^3\|F_C-F_D\|_{L^2(P)}^2.                               \tag{3}
\]
These are comparisons of the stated physical forward problems. \(K_{\epsilon,x}\) is a partially open sound-soft screen with the actual inner body, and is used only in the diagnostic. Exact equality and distinctness in (2) and (3) refer to the two full-dimensional original solids.

## Proof

Use the trace space \(X_\epsilon\) of the disk, the regular-shell minus outgoing exterior Dirichlet-to-Neumann operator \(L\), and its supported inverse \(S_\epsilon\), from several-shrinking-windows-at-the-exact-shell-eigenfrequency-detect-the-original-plane.md. Coercivity and the local half-Laplacian calculation there precede its finite-array rank assumption and apply unchanged to one disk. Write
\[
 Y_\epsilon=\{w\in X_\epsilon:\int_\Gamma\bar q\,w=0
                          \text{ for every }q\in\mathcal M\}.
\]
The interface trace is the unique \(w\in Y_\epsilon\) with \(\langle Lw,z\rangle=\int g_d\bar z\) for \(z\in Y_\epsilon\). The compatibility is exactly the shell Dirichlet solvability condition. Conormal restrictions of independent shell modes are independent on every open disk by boundary Cauchy uniqueness. Thus the missing finite-dimensional equation supplies unique shell coefficients. The outgoing field on the exterior of \(D\) is the true \(D\)-total plus the outgoing Poisson solution with trace \(w\).

Green's identity there, against the conjugate \(D\)-total for the same \(d\), gives **exactly**
\[
              L_d(H_{\epsilon,x})=\int_\Gamma w\,\bar g_d .           \tag{4}
\]
Indeed the inner flux is \(\int w\bar g_d\), the outer incident flux is \(-H_{\epsilon,x}(d)\), and the outgoing-conjugate-outgoing flux is \(ik/(8\pi^2)\int H_{\epsilon,x}\bar F_D\). Since \(w\in Y_\epsilon\), coercivity, boundedness of \(L\), and the restriction norm quotient in a Hilbert space yield
\[
 \Re L_d(H_{\epsilon,x})\asymp\|w\|_{H^{1/2}(\Gamma)}^2
 \asymp\inf_{q\in\mathcal M}
             \|(g_d-q)|_{X_\epsilon}\|_{X_\epsilon'}^2.               \tag{5}
\]
In the last norm a function denotes its integral functional on the test space. The constants are uniform for small \(\epsilon\); the annihilator of \(Y_\epsilon\) in \(X_\epsilon'\) is exactly the finite span of these conormal functionals. No inverse of point-sampling matrices is used here.

No nonzero element of \(\mathcal M\) is flat at a point. A flat conormal and identically zero Dirichlet trace force all one-sided solution jets to vanish by the equation in boundary normal coordinates. Boundary strong unique continuation on a smooth side then gives the zero mode (Banerjee and Garofalo, Theorem 1.1, https://arxiv.org/abs/1605.02363). Real and imaginary linear combinations may be treated separately. At the fixed point there is consequently a finite jet order at which the restriction to \(\mathcal M\) is injective, by the descending sequence of kernels in a finite-dimensional space. If arbitrarily many jets of \(g_d\) can be matched, the matching function is already unique at that one order and the same function matches every jet.

Take a real basis \(q_l\) of the real conormals adapted to their decreasing vanishing-order filtration at \(x\). Each has order \(n_l<\infty\) and leading homogeneous Taylor polynomial \(P_l\). Within each order the leading polynomials are independent because they represent a basis of that filtered quotient. Across orders this independence also holds by homogeneity. If \(v<\infty\), a fixed residual \(r=g_d-q_*\) attains order \(v\), by integer-valued orders. Its leading homogeneous term \(p\) is outside the span of all \(P_l\): if it were in the same-degree span one could subtract the corresponding modes and raise the order. Other degrees cannot contribute to that homogeneous term in a linear relation.

Use \(S_0=(2|D_y|)^{-1}\) with supported \(H^{1/2}\) traces on the Euclidean unit disk \(B_1\), defined by its weak equation there. The rescaling proof in the multiple-window companion also gives the following variable-load form. If two loads \(f_\epsilon,t_\epsilon\) have uniformly convergent rescaled profiles on the disk, with limits \(f_0,t_0\), then
\[
 \epsilon^{-3}\int_\Gamma\bar t_\epsilon\, S_\epsilon f_\epsilon
                  \longrightarrow \int_{B_1}\bar t_0 S_0 f_0 .
\]
Indeed \(\epsilon^{-1}(S_\epsilon f_\epsilon)(\exp_x(\epsilon y))\) is bounded in the supported \(H^{1/2}\) space by the same energy estimate, and the weak test equation has right side converging to \(f_0\). The uniform convergence of the test load and the chart Jacobian give the result. Only the restrictions of the two loads to the disk occur.

Apply this to the profiles of \(\epsilon^{-n_l}q_l\) and \(\epsilon^{-v}r\). The matrix with entries
\(\epsilon^{-3-n_i-n_l}\int q_iS_\epsilon q_l\) converges to \(B_{il}=\int_{B_1}P_iS_0P_l\), a real positive definite matrix. The analogous mixed vector converges to \(\int P_i S_0 p\). After absorbing \(q_*\) in the shell coefficient, write the fitted coefficients as \(\epsilon^{v-n_l}c_l^\epsilon\). The exact compatibility equations now have this scaled matrix and mixed vector, so \(c^\epsilon\to c\), the coefficients of the orthogonal projection of \(p\) onto the span of the \(P_l\) in the product \((f,g)_0=\int\bar g S_0f\). Some unscaled coefficients may grow; this does not affect the normalized trace calculation. With \(p_\perp=p-\sum_lc_lP_l\), equations (4) and the same scaling give
\[
 a_{x,d}=\int_{B_1}\bar p S_0p_\perp=\int_{B_1}\bar p_\perp S_0p_\perp>0 .
\]
For \(m=0\) the polynomial span is empty. For a flat residual, its sup norm on the disk is \(O(\epsilon^l)\) for every fixed \(l\). The trace bound on \(Y_\epsilon\) is \(O(\epsilon^{l+3/2})\) in \(H^{1/2}\), hence \(O(\epsilon^{l+3})\) in \(L^1\). The exterior Poisson far-field kernel and its angular derivatives are smooth, proving the assertion about all observation norms.

For (2) choose a uniform \(n\) for which the \(n\)-jet of \(\mathcal M\) is injective at every point of \(\Gamma\). Such rank persists in a neighborhood of each point by continuity of a nonzero minor and a finite cover suffices. Take \(n=0\) if \(\mathcal M=0\). In view of (1), condition (2) implies that the jet through order \(n+1\) at every point agrees with some conormal combination. Its coefficients are unique by injectivity of the \(n\)-jet and depend smoothly on the point by solving a nonsingular local minor. In local coordinates differentiate the equalities through order \(n\). Agreement of the next derivatives implies the \(n\)-jet evaluation matrix times each tangential derivative of the coefficient vector is zero. Thus the coefficients are locally constant, and constant globally by connectedness. It follows that \(g_d\in\mathcal M\) on the entire wall. Conversely global agreement gives the genuine eigenmode glued to \(U_D\) and both the original and every window column agree exactly. If the connected wall is analytic, every shell conormal and \(g_d\) is analytic there by homogeneous boundary regularity. Formal agreement at a single point then already gives global agreement.

For (3) choose fixed unisolvent anchors on the complete wall for \(\mathcal M\), and subtract the interpolating shell conormal to obtain the globally anchored residual \(r_d\). We recall the needed compactness argument to specify exactly what is used from a-single-window-array-comparing-all-prescribed-plane-directions-for-a-fixed-nested-pair.md. The exterior Green single layer on \(\Gamma\), taken in the own fluid of \(C\), maps \(r_d\) to \(F_C-F_D\). It is injective into \(L^2(P)\) on the anchored sources, since zero radiation gives a shell eigenfunction whose conormal vanishes at the anchors. The normalized nonzero \(f_d=r_d/\|r_d\|_\infty\) have compact closure in \(C^a(\Gamma)\) for each fixed \(a\). Away from the finitely many matching directions this is ordinary compactness on closed parameter subsets. At such a direction the fixed-pair angular polynomial lower bound for the full discrepancy, together with boundedness of the Green layer on the full observation sphere, gives \(\|r_d\|_\infty\ge c|u|^j\) in local real coordinates. Truncate the parameter Taylor expansion of \(r_d\) at order \(j\); coefficients span a finite-dimensional space of functions analytic in the surface variables when \(\Gamma\) is analytic. The normalized remainder tends to zero in every fixed \(C^a\) norm. Hence every normalized sequential limit is analytic, has sup norm one, and still vanishes on all anchors. Compactness and injectivity give \(\|r_d\|_\infty\asymp\|F_C-F_D\|_{L^2(P)}\).

At the chosen single center there exist a finite \(N\ge n\) and \(c_0>0\) such that the distance of \(j_x^N f_d\) from \(j_x^N\mathcal M\) is at least \(c_0\) for every normalized residual. Otherwise for each increasing order take a sequence with distance tending to zero in ordinary derivative coordinates (choose the unweighted maximum norm on each finite set of coordinates). The approximating conormal coefficients are bounded by injectivity at order \(n\). Pass to a subsequence converging in all finite smooth norms by diagonal extraction. The analytic unit limit agrees to every order with one fixed conormal, so equals it globally. Its zero anchor values would give the zero function, a contradiction.

We need a uniform bound on the dual norms, because on a tiny disk best-fit coefficients can vary with \(\epsilon\). If the required lower bound failed one could take normalized \(f_j\), \(\epsilon_j\downarrow0\), and combinations \(q_j=\sum b_{jl}q_l\) with dual residual \(o(\epsilon_j^{N+3/2})\). For each \(|\alpha|\le N\) choose a fixed smooth compactly supported test on the unit disk extracting the coefficient of \(y^\alpha\) against all polynomials of degree \(\le N\). Such tests exist by independence of polynomial integration functionals. Rescale them to the surface disk, dividing by the smooth chart area density to remove the Jacobian. Their \(H^{1/2}(\Gamma)\) norms are \(O(\epsilon_j^{1/2})\). Pair the residual with each test, divide by \(\epsilon_j^{2+|\alpha|}\), and expand in Taylor coordinates. This yields
\[
 |(j^N f_j-j^N q_j)_\alpha|
 \le o(\epsilon_j^{N-|\alpha|})+
             O(\epsilon_j^{N+1-|\alpha|})(1+|b_j|) .
\]
All normalized \(C^{N+1}\) norms are uniformly bounded. Injectivity of \(j^N\) on \(\mathcal M\) first bounds \(b_j\), by absorbing \(O(\epsilon_j)|b_j|\), and then forces the jet distance to tend to zero. This contradicts \(c_0\). Thus the infimum dual norm for normalized inputs is at least \(c\epsilon^{N+3/2}\). Its upper bound \(C\epsilon^{3/2}\) follows by taking zero correction. Substitute in (5), multiply by \(\|r_d\|_\infty^2\), and use the comparison with the original column difference. At a matching direction both sides vanish. This proves (3).

