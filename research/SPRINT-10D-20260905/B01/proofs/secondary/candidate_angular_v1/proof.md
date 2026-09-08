# Scope

This is an auxiliary operator theorem testing a proposed uniqueness bridge. These operators are not asserted to be scattering operators of admissible obstacles. The theorem does not resolve either terminal alternative.

The conjectural bridge being tested is: analyticity of the scattering kernel, reciprocity, unitarity, and finite-dimensionality of the difference kernel on distributions force that distributional kernel to contain only smooth functions, excluding a Dirac incoming direction. The construction below disproves that implication at the stated abstract level, even when the difference has trivial kernel on \(L^2\).

We use ordinary spectral calculus for bounded self-adjoint operators, the complete real spherical harmonic basis on \(\mathbb S^2\), convergence of its partial sums in \(C^\infty\) for smooth functions, and the holomorphic Cauchy estimates for polynomials. No external research-paper theorem is needed.

# definition def:adjusted-polynomials

## statement

Fix \(p\in\mathbb S^2\), and write \(M=\mathbb S^2\), with surface measure of total mass \(4\pi\). Let
\[
V=\{f\in C^\infty(M):f(p)=f(-p)=0\}.
\]
From each real spherical harmonic \(Y_{\ell m}\), form
\[
g_{\ell m}(\theta)=
\begin{cases}
Y_{\ell m}(\theta)-Y_{\ell m}(p),&\ell\text{ even},\\
Y_{\ell m}(\theta)-Y_{\ell m}(p)(p\cdot\theta),&\ell\text{ odd}.
\end{cases}
\]
Discard identically zero functions and enumerate the rest as \(g_1,g_2,\ldots\). Each is the restriction of a real polynomial \(G_n\) on \(\mathbb R^3\), extended as a polynomial on \(\mathbb C^3\). Choose such extensions, and put
\[
M_n=\max_{|z|\le n+2}|G_n(z)|,\qquad
\varepsilon_n=\frac{2^{-n}}{1+M_n^2},\qquad
\gamma=\frac1{100\pi}.
\]

# lemma lem:dense-vanishing-polynomials

## statement

Each \(g_n\) lies in \(V\), has definite even or odd antipodal parity, and the complex span of all \(g_n\) is dense in \(V\) for the \(C^\infty\) topology.

## proof

The parity identity \(Y_{\ell m}(-\theta)=(-1)^\ell Y_{\ell m}(\theta)\) proves the first two assertions. For \(f\in V\), let \(P_N\) be its finite spherical harmonic partial sums. They converge to \(f\) in \(C^\infty\). Define
\[
\widetilde P_N(\theta)
=P_N(\theta)-\frac{P_N(p)+P_N(-p)}2
-\frac{P_N(p)-P_N(-p)}2(p\cdot\theta).
\]
The correction terms tend to zero in \(C^\infty\), and \(\widetilde P_N\in V\). Splitting its harmonic expansion into even and odd degrees shows it is exactly the corresponding linear combination of adjusted harmonics \(g_{\ell m}\). Thus \(\widetilde P_N\to f\) in \(C^\infty\). ∎

# lemma lem:analytic-positive-operator

## statement

The kernel
\[
K(z,w)=\gamma\sum_{n=1}^\infty\varepsilon_nG_n(z)G_n(w)
\]
is entire on \(\mathbb C^3\times\mathbb C^3\). Its restriction to \(M\times M\) defines a positive self-adjoint compact operator \(T\) on \(L^2(M)\), of norm at most \(1/25\), with a continuous extension \(T:\mathcal D'(M)\to C^\infty(M)\). It is injective on \(L^2(M)\), while
\[
\ker_{\mathcal D'(M)}T=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]
Its real kernel obeys \(K(\theta,\eta)=K(\eta,\theta)=K(-\theta,-\eta)\).

## proof

On any fixed compact subset of \(\mathbb C^3\times\mathbb C^3\), all sufficiently large \(n\) satisfy \(|G_n(z)G_n(w)|\le M_n^2\). The corresponding weighted terms are bounded by \(2^{-n}\). Locally uniform convergence of the series of polynomials proves that \(K\) is entire, with locally uniform convergence of all derivatives. Its restriction is smooth and so is a smoothing kernel. This defines its action on distributions by pairing in the second variable.

The kernel is real and symmetric on real points. Each term is a positive rank-one operator on \(L^2(M)\), so the sum is positive and self-adjoint. Furthermore
\[
\|T\|\le\gamma\sum_n\varepsilon_n\|g_n\|_2^2
\le4\pi\gamma\sum_n2^{-n}=\frac1{25}.
\]
Compactness follows either from smoothness of the kernel or from norm convergence of the rank-one sums. The parity of each \(g_n\) gives joint antipodal invariance.

For a complex distribution \(u\), let \(\bar u(\phi)=\overline{u(\bar\phi)}\). The following identity is justified by convergence in the smooth test-function topology:
\[
\bar u(Tu)=\gamma\sum_n\varepsilon_n|u(g_n)|^2.
\]
For clarity, every distribution on compact \(M\) has finite order \(m\). Cauchy estimates on a fixed-radius complex neighborhood of the real sphere imply \(\|g_n\|_{C^m(M)}\le C_m M_n\); finitely many initial indices can be absorbed in the constant. Thus the scalar series is absolutely summable, bounded by a constant times \(\sum_n2^{-n}\). This also justifies both distributional pairings and their interchange with the sum.

If \(Tu=0\), positivity of the right side forces \(u(g_n)=0\) for every \(n\). By the preceding density lemma, \(u\) annihilates \(V\). The evaluation map \(f\mapsto(f(p),f(-p))\) from \(C^\infty(M)\) onto \(\mathbb C^2\) is surjective (use \(1\) and \(p\cdot\theta\)), with kernel \(V\). Its annihilator is therefore exactly the span of \(\delta_p,\delta_{-p}\). Conversely each of these point masses annihilates every \(g_n\), hence is killed by \(T\).

No nonzero linear combination of these two distinct point masses is represented by an \(L^2\) function. Therefore the \(L^2\) kernel of \(T\) is zero. ∎

# lemma lem:analytic-unitary-pair

## statement

Set \(S_1=e^{iT}\) and \(S_2=e^{2iT}\). They are distinct unitary operators on \(L^2(M)\). Each \(S_j-I\) has an analytic kernel, symmetric under transposition and invariant under joint antipodal reversal. They extend to distributions by the identity plus this smoothing kernel, and
\[
\ker_{\mathcal D'(M)}(S_1-S_2)
=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]

## proof

Bounded self-adjointness of \(T\) makes both exponentials unitary. To verify analyticity of their smoothing parts, use the series for the exponentials. For \(n\ge2\), the kernel of \(T^n\), continued to complex \(z,w\), can be written by composing the two end kernels of \(T\) with \(T^{n-2}\) on \(L^2(M)\). On each fixed compact set in \(z,w\), its absolute value is at most
\[
C_R^2\|T\|^{n-2},
\]
where \(C_R\) bounds the \(L^2\) norms of the two end kernels there. Hence the exponential kernel series converges locally uniformly in complex \(z,w\), proving analyticity. Powers of the symmetric kernel are symmetric, and \(T\) commutes with the antipodal map, so these properties persist.

Define the entire scalar function
\[
\psi(z)=
\begin{cases}
(e^{iz}-e^{2iz})/z,&z\ne0,\\
-i,&z=0.
\end{cases}
\]
It has no zeros on \([0,1/25]\). Functional calculus therefore makes \(\psi(T)\) boundedly invertible on \(L^2(M)\).

For any distribution \(u\), \(Tu\) is smooth and belongs to \(L^2(M)\). The exponential series gives
\[
(S_1-S_2)u=\psi(T)\,Tu.
\]
This equality is justified by the convergent power series applied after the first smoothing factor \(T\). Since \(\psi(T)\) is invertible on \(L^2(M)\), the left side vanishes exactly when \(Tu=0\). The previous lemma identifies the distributional kernel. It also implies that \(S_1-S_2\) is injective on \(L^2(M)\), and in particular \(S_1\ne S_2\). ∎

# theorem thm:angular-regularity-bridge-fails

## statement

For every \(p\in\mathbb S^2\), there are distinct unitary operators \(S_1,S_2\) on \(L^2(\mathbb S^2)\) such that:

1. \(S_j-I\) has a real-analytic complex-valued kernel \(A_j(\theta,\eta)\) satisfying the reciprocity symmetry
\[
A_j(\theta,\eta)=A_j(-\eta,-\theta).
\]
2. \(S_1-S_2\) is injective on \(L^2(\mathbb S^2)\).
3. Their natural identity-plus-smoothing extensions to distributions have the finite-dimensional nonsmooth kernel
\[
\ker_{\mathcal D'(\mathbb S^2)}(S_1-S_2)
=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]

Consequently analyticity, this reciprocity symmetry, unitarity, and finite-dimensionality of the distributional difference kernel do not imply that the kernel consists of smooth functions, and do not exclude agreement on a Dirac incoming direction.

## proof

Use the construction and the three preceding lemmas. Symmetry under transposition and joint antipodal reversal imply
\[
A_j(-\eta,-\theta)=A_j(\eta,\theta)=A_j(\theta,\eta).
\]
The other assertions are exactly those of Lemma lem:analytic-unitary-pair. In particular \(S_1\delta_p=S_2\delta_p\) despite \(S_1\ne S_2\) and the trivial \(L^2\) difference kernel. These are auxiliary operators; no realization by physical Dirichlet obstacles has been proved. ∎
