# A full relative scattering phase turn forced by any strictly nested original collision

## Statement

Suppose \(\bar A\Subset B\) are two original CB obstacles at a preassigned \(k>0,d\in S^2\) with identical complete FF4 for the coefficient-one plane \(p_d=e^{ikd\cdot x}\). No convexity, wall analyticity, isotopy or equality of topology is assumed. Put \(\Omega=B\setminus\bar A\). Choose ANY real bounded measurable \(w\) on \(\Omega\) with \(0<c_0\le w\le C_0\) a.e. In the fluid of \(A\) consider the mathematical comparison family with potential \(\lambda w\mathbf1_\Omega\), \(0\le\lambda<\infty\), Dirichlet wall \(A\), and the outgoing condition. The equation is \((\Delta+k^2-\lambda w\mathbf1_\Omega)U_\lambda=0\). Write \(F_\lambda(\theta;e)\) for its full FF4 kernel, \(\mathcal F_\lambda\) for its integral operator with usual sphere area measure on \(L^2(S^2)\), \(c=k/(8\pi^2)\), and \(S_\lambda=I+ic\mathcal F_\lambda\). Thus \(S_0=S_A\). Define
\[
 V_\lambda=S_A^*S_\lambda,\qquad
 (H_\lambda g)(x)=\sqrt{w(x)}\int_{S^2} U_\lambda(x;e)g(e)\,de\quad (x\in\Omega).
\]
For every \(0<\alpha<2\pi\) there is some **finite strictly positive** \(\lambda_\alpha\) and a nonzero smooth angular density \(h_\alpha\) with
\[
        S_{\lambda_\alpha}h_\alpha=e^{-i\alpha}S_A h_\alpha .
\]
In addition, define the arclength of the true prescribed column through strength \(T\) by \(L(T)=\int_0^T\|\partial_\lambda F_\lambda(\cdot;d)\|_{L^2(S^2)}d\lambda\), and the scalar energy \(E(T)=\int_0^T\int_\Omega w|U_\lambda(x;d)|^2\,dx\,d\lambda\). Then
\[
 \liminf_{T\to\infty}\frac{L(T)^2}{E(T)}\ge\frac{2\pi}{c},
 \qquad c\int_0^\infty\|H_\lambda\|_{L^2(S^2)\to L^2(\Omega)}^2\,d\lambda\ge2\pi .
\]
The second integral may have value \(+\infty\). This bound uses operator norm and the first uses only the evolving original column. The comparison family gives necessary consequences of one hypothetical original equality. No extra measurement, potential, or incidence is added to its hypotheses. General CB uniqueness remains open.

## Proof

We use the inner product linear in the first entry and the FF4 convention \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). A real bounded compactly supported potential exterior to the soft core has the usual unique outgoing solution. One may truncate on an enclosing sphere with the exact outgoing Dirichlet-to-Neumann map. Fredholm follows from its elliptic principal part, and uniqueness from the imaginary Green flux, Rellich and unique continuation for a bounded zeroth-order potential. The inhomogeneous data on the sphere account for the entire incident, leaving an outgoing scattered part. Dependence on \(\lambda\) is differentiable on all finite intervals by the bounded potential perturbation and local analytic inversion. In both angular variables the far kernel and its \(\lambda\)-derivative are smooth: incidence derivatives are fixed incoming entire solutions, and observation derivatives can be taken in the compact enclosing-surface representation. The operators \(\mathcal F_\lambda\) are smoothing.

**Hard outer limit.** On a ball \(B_R\) strictly containing \(\bar B\), work in \(B_R\setminus\bar A\) with zero inner trace and the exact outgoing outer sphere condition \(\partial_r U-T_k U=(\partial_r-T_k)p\). We record the compactness estimate as \(\lambda\to\infty\). The real energy estimate bounds \(\|\nabla U\|_2^2+\lambda\|\sqrt w U\|_{L^2(\Omega)}^2\) by \(k^2\|U\|_2^2+C\|U\|_{L^2(\partial B_R)}^2\) plus the absolute boundary forcing pairing. Here \(\Re\langle T_k f,f\rangle\le C\|f\|_{L^2(\partial B_R)}^2\), by the outgoing spherical harmonic eigenvalues \(k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)=-(l+1)/R+O(1)\) at fixed \(kR\) and high order. If bounded incoming boundary data allowed unbounded \(H^1\) norm for \(\lambda_n\to\infty\), divide by that norm. Weak \(H^1\) compactness, strong volume \(L^2\) and strong boundary \(L^2\), with the displayed bound, give a limit zero throughout \(\Omega\). On the exterior of \(B\) it has zero Dirichlet trace at \(\partial B\), the homogeneous outgoing condition on the sphere and the homogeneous Helmholtz equation. Test functions zero in \(B\) give this problem, and exterior uniqueness gives zero. The energy estimate then forces the normalized full \(H^1\) norm to tend to zero, a contradiction. Actual solutions are bounded and converge weakly to the hard outer solution extended by zero into \(\Omega\), by the same limit argument with the real forcing. Elliptic interior regularity in a free annulus between \(\partial B\) and the truncation sphere upgrades convergence on an intermediate enclosing sphere to \(C^j\) for all finite \(j\). Applying this proof also to differentiated incident waves and to convergent varying direction sequences proves uniformity over the compact direction sphere. Differentiation of the far formula on the intermediate sphere gives \(F_\lambda\to F_B\) with both angular variables in every finite \(C^j\). In particular smoothing operators converge in \(H^{-s}\to H^s\) norms for fixed finite \(s\). The argument requires no regularity for \(w\) beyond the stated bounds.

**Flux and monotone unitary path.** For \(g,h\) smooth angular densities, use the total field for \(h\) as the conjugate test in Green's identity against the derivative for \(g\). The derivative has zero incident part and its equation has right side \(w\mathbf1_\Omega U_\lambda[g]\). On the core wall both traces vanish. At infinity the flux against the conjugate incident is \(-\langle\mathcal F_\lambda' g,h\rangle\), by the plane Green representation and integration in directions. The flux against the outgoing scattered field conjugate is \(ic\langle\mathcal F_\lambda' g,\mathcal F_\lambda h\rangle\). Thus
\[
 (I-ic\mathcal F_\lambda^*)\mathcal F_\lambda'=-H_\lambda^*H_\lambda .
\]
Taking two undifferentiated fields in the same flux calculation gives \(\mathcal F_\lambda-\mathcal F_\lambda^*=ic\mathcal F_\lambda^*\mathcal F_\lambda\). This gives \(S_\lambda^*S_\lambda=I\); \(S_\lambda=I+\text{compact}\) of Fredholm index zero is unitary. Consequently
\[
        iV_\lambda^*V_\lambda'=iS_\lambda^* S_\lambda'=cH_\lambda^*H_\lambda\ge0.                 \tag{1}
\]
These identities of smooth kernels and scalar identity terms apply to distributional angular inputs with the indicated smoothing factors. Fix \(g=\delta_d\), for instance in \(H^{-s}(S^2)\) with \(s>1\). Although \(g\) has no Hilbert norm in \(L^2\), \((V_\lambda-I)g\) is smooth and \(H_0g=\sqrt w U_A(\cdot;d)\ne0\) in the open shell by unique continuation and \(p_d\) at infinity. By the assumed equality, \(V_\infty g=g\) where \(V_\infty=S_A^*S_B\).

Fix \(0<\alpha<2\pi\). Suppose \(e^{-i\alpha}\) is absent from \(\operatorname{spec}V_\lambda\) for every finite \(\lambda\). Put \(Z=e^{i\alpha}V_\lambda\) and introduce the self-adjoint bounded operator
\[
 C_\lambda=i(Z+I)(Z-I)^{-1}-\cot(\alpha/2)I.
\]
On a scalar phase \(e^{-i\theta}\), with \(\alpha-2\pi<\theta<\alpha\), this is \(\cot((\alpha-\theta)/2)-\cot(\alpha/2)\), which is increasing in \(\theta\) and vanishes at zero. \(C_0=0\). Differentiating the inverse and using \((Z-I)^{-1}Z=-(Z^*-I)^{-1}\) gives
\[
 C_\lambda'=2(Z-I)^{-*}(iV_\lambda^*V_\lambda')(Z-I)^{-1}\ge0.
\]
Thus \(C_\lambda\ge0\) and the entire finite-strength spectrum is in the oriented arc \(e^{-i[0,\alpha)}\). By norm convergence the limit spectrum lies in its closure (unitary normal operators have norm-continuous compact spectrum). To handle possible contact with the missing phase only in the hard limit, set \(D_\lambda=C_\lambda(I+C_\lambda)^{-1}\). It is smoothing, starts at zero, and
\[
 D_\lambda'=(I+C_\lambda)^{-1} C_\lambda'(I+C_\lambda)^{-1}\ge0.
\]
It is a rational function of \(V_\lambda\) whose scalar value is \(f/(1+f)\) for \(f=\cot((\alpha-\theta)/2)-\cot(\alpha/2)\). This rational function has no pole on the closed arc, extends at \(e^{-i\alpha}\) with value 1, and vanishes at 1. Hence \(D_\lambda\to D_\infty\) in smoothing norms sufficient to pair with \(g\) twice. More explicitly a rational function with these properties factors as \((z-1)b(z)\) with \(b\) rational and regular on the spectra; inverses of nonzero scalar multiples of \(I\) plus smoothing kernels have the same form and converge in each fixed Sobolev operator norm by inversion. Combine with the smoothing convergence for \(V_\lambda-I\). Since \(V_\infty g=g\), \(D_\infty g=0\).

Positivity of the smooth derivative kernel remains valid on \(g\) by smooth approximation in \(H^{-s}\) and duality. At zero its quadratic form on \(g\) is \(2c\|H_0g\|^2/|e^{i\alpha}-1|^2>0\). Thus the real scalar \(\langle D_\lambda g,g\rangle\) increases initially strictly and is nondecreasing for every finite strength. Its zero hard-limit value is impossible. The phase is therefore attained at finite positive strength. Since \(V_\lambda-I\) is compact smoothing and the phase differs from 1, it is a genuine eigenvalue, and the eigenvector is smooth by its eigenvalue equation. This proves the first conclusion without treating the original plane as an \(L^2\) angular density.

**Length of the original column.** Put \(F_\lambda^d=F_\lambda(\,\cdot\,;d)\). The same differentiated flux calculation on the single plane gives
\[
 (F_\lambda^d)'(d)-ic\langle (F_\lambda^d)',F_\lambda^d\rangle
 =-\|\sqrt w\,U_\lambda(\cdot;d)\|_2^2 .
\]
Let \(X_\lambda=F_\lambda^d-F_0^d\), \(\ell(H)=H(d)-ic\langle H,F_0^d\rangle\). Integration and real parts give
\[
 E(T)=-\Re \ell(X_T)-c\operatorname{Im}\int_0^T\langle X_\lambda',X_\lambda\rangle\,d\lambda .
\]
Close the Hilbert-space path \(X\) by the straight chord back to zero. This chord contributes no imaginary integral. For any rectifiable piecewise smooth closed curve of length \(L_*\) in a complex Hilbert space, the absolute value of that imaginary integral is at most \(L_*^2/(2\pi)\). Indeed use constant-speed arc length on period one, subtract the mean, apply Cauchy–Schwarz and the mean-zero period-one Wirtinger inequality in Hilbert space (Fourier series). This also follows by approximation if the path has stationary segments. Hence
\[
 E(T)\le |\ell(X_T)|+\frac{c}{2\pi}\big(L(T)+\|X_T\|_2\big)^2 .
\]
Here \(X_T\to0\) in \(C^\infty\); \(E(T)\) is nondecreasing and is bounded below by a positive constant once \(T\) is bounded away from zero. Dividing and taking lower limits gives the asserted lower bound on \(L(T)^2/E(T)\), without presupposing either integral finite over the full half-line. Finally the operator identity above gives \(\mathcal F_\lambda'=-S_\lambda H_\lambda^* H_\lambda\). Unitarity bounds the prescribed derivative norm by \(\|H_\lambda\|\,\|\sqrt w U_\lambda(\cdot;d)\|\). Integrating and applying Cauchy–Schwarz gives \(L(T)^2\le E(T)\int_0^T\|H_\lambda\|^2\,d\lambda\), proving the operator-norm claim.

The same argument works no matter which positive profile \(w\) is chosen. The necessity of these relative phases does not assert that any one such spectrum, or even all those phase attainments, constructs an original collision.
