# R013 coordinator derivation 001 — an angular-operator obstruction with unitarity retained

Date: 2026-10-20. Status: **AUTHOR_RESEARCH / abstract method diagnostic D**. This is not an actual obstacle pair, not a physical counterexample, not a new CB2D configuration exclusion, and not independently reviewed. No extra physical incident wave is computed. The purpose is to test the possible inference from angular smoothing, finite-dimensional distributional nullspace, reciprocity, unitarity and individual plane-wave nontransparency to exclusion of a fixed delta input.

## Statement

On the circle with normalized measure \(dm=d\theta/(2\pi)\), there exist two distinct unitary operators \(S_a,S_b\) on \(L^2\), each of the form identity plus an operator with a jointly real-analytic kernel, with all the following properties.

1. Their smoothing kernels are symmetric under transposition and satisfy the antipodal reciprocity symmetry \(K(\theta,\omega)=K(\omega+\pi,\theta+\pi)\).
2. Each \(S_t-I\) is injective on \(L^2\). Thus an infinite-dimensional smooth non-scattering kernel is not used.
3. \((S_t-I)\delta_\omega\ne0\) for every \(\omega\). Individual plane-wave nontransparency is retained at this abstract level.
4. \(\ker_{\mathcal D'}(S_a-S_b)\) is finite dimensional, but contains \(\delta_0\) and \(\delta_\pi\). Their common response at either of those two inputs is nonzero.
5. The elementary angular smoothing can be chosen with Fourier multipliers \(\rho^{|n|}/|n|!\), rather than relying on a finite-rank or merely rough output operator.

These properties alone therefore do not prove the original fixed-input exclusion. The original sound-soft geometry and actual full wall Cauchy realization must supply a further property. This note does not assert that the listed operator properties exhaust the constraints of an actual obstacle.

## 1. A continuous projection on distributions

Let \(v_0=1\) denote the constant function as a distribution with respect to \(dm\), and set
\[
v_+=\frac{\delta_0+\delta_\pi}{2}-v_0,\qquad
v_-=\frac{\delta_0-\delta_\pi}{2}.
\]
Define continuous linear functionals on \(\mathcal D'(\mathbb S^1)\) by
\[
\ell_0(u)=u(1),\qquad
\ell_+(u)=u(\cos 2\theta),\qquad
\ell_-(u)=u(\cos\theta).
\]
Direct substitution gives \(\ell_i(v_j)=\delta_{ij}\) for \(i,j\in\{0,+,-\}\).
Consequently
\[
Pu=\ell_0(u)v_0+\ell_+(u)v_++\ell_-(u)v_-
\]
is a continuous projection with range
\[
E=\operatorname{span}\{1,\delta_0,\delta_\pi\}.
\]
If \(J\) is the antipodal shift, \(v_0,v_+\) and \(\ell_0,\ell_+\) are even under \(J\), while \(v_-\) and \(\ell_-\) are odd. Hence \(PJ=JP\). This is an antipodal operation, not reversal of the coordinate angle.

Fix \(0<\rho<1\). Let \(T\) have Fourier multiplier
\[
\sigma_n=\frac{\rho^{|n|}}{|n|!},\qquad n\in\mathbb Z.
\]
Every multiplier is nonzero, so \(T\) is injective on distributions by Fourier coefficients. It maps distributions to entire periodic functions: distributional Fourier coefficients have polynomial growth, while the factorial denominator gives uniform convergence of the Fourier series and all derivatives on every bounded complex strip.
Its real, even convolution kernel is
\[
K_\rho(t)=e^{\rho e^{it}}+e^{\rho e^{-it}}-1.
\]

Define \(A=T(I-P)\). This is a smoothing integral operator, although \(P\) itself has distributional range. More explicitly,
\[
\begin{split}
K_A(\theta,\omega)={}&K_\rho(\theta-\omega)-1\\
&-\left(\frac{K_\rho(\theta)+K_\rho(\theta-\pi)}2-1\right)\cos 2\omega\\
&-\frac{K_\rho(\theta)-K_\rho(\theta-\pi)}2\cos\omega .
\end{split}
\tag{1}
\]
In particular its kernel is real on the real torus and entire in the two complex angles. Since \(T\) is injective,
\[
\ker_{\mathcal D'}A=E. \tag{2}
\]
Both \(A1=0\) and \(AJ=JA\) hold.

## 2. A positive self-adjoint smoothing operator with the same singular kernel

Let \(N=A^*A\), where the adjoint is the ordinary complex Hilbert-space adjoint on \(L^2(dm)\). Its real kernel is the transpose product of (1), so \(N\) is positive self-adjoint, smoothing, real and symmetric, and it commutes with \(J\). Also \(N1=0\).

The kernel identity extends to distributions without treating a distribution as an \(L^2\) vector. If \(u\in\mathcal D'\), then \(Au\) is smooth, and distributional pairing with the conjugate smooth function \(Nu\) gives
\[
u(\overline{Nu})
=u\!\left(\int_{\mathbb S^1}K_A(\theta,\cdot)\overline{Au(\theta)}\,dm(\theta)\right)
=\int_{\mathbb S^1}|Au(\theta)|^2\,dm(\theta).
\tag{3}
\]
The exchange of \(u\) with the integral follows from continuity of a distribution on the compact circle and smooth dependence of the integrand. Thus \(Nu=0\) implies \(Au=0\); the converse is immediate. Therefore
\[
\ker_{\mathcal D'}N=E,\qquad
\ker_{L^2}N=\operatorname{span}\{1\}. \tag{4}
\]
The last assertion uses the elementary fact that a nonzero linear combination of the two distinct point masses is not an \(L^2\) function. In particular, \(N\) is nonzero and has infinite rank. It differs from \(T^2\) by finite rank, but no spectral asymptotic comparison is needed below.

Let \(P_0f=\int f\,dm\) be the orthogonal constant projection, extended to distributions by \(P_0u=u(1)1\). Self-adjointness and \(N1=0\) imply
\[
NP_0=P_0N=0. \tag{5}
\]

## 3. Distinct unitary, reciprocal operators with the same delta column

Write \(M=\|N\|_{L^2\to L^2}>0\). Choose
\[
0<a<b<2\pi/M,\qquad 0<\alpha<2\pi,
\]
and define
\[
S_t=e^{i\alpha P_0}e^{itN},\qquad t=a,b. \tag{6}
\]
Both factors are unitary and commute by (5). Thus \(S_t\) is unitary. The difference \(e^{itN}-I\) has a jointly analytic smoothing kernel. One direct justification expands the exponential: for powers \(N^m\), \(m\ge2\), the holomorphic continuation of their kernels can be estimated using the first and last analytic kernels and the bounded middle operator \(N^{m-2}\), uniformly on each compact complex strip. The factorial exponential series then converges uniformly there. The same argument controls all derivatives. The \(P_0\) term is entire and finite rank.

Every factor is transpose symmetric and commutes with \(J\); their commutation makes the product transpose symmetric too. Therefore the smoothing kernel of \(S_t-I\) obeys
\[
K_t(\theta,\omega)=K_t(\omega,\theta)
=K_t(\omega+\pi,\theta+\pi). \tag{7}
\]
These are explicitly imposed abstract symmetries, not an identification with a convention-dependent physical far-field normalization.

For a distribution \(u\), the constant response is
\[
P_0(S_t-I)u=(e^{i\alpha}-1)u(1)1. \tag{8}
\]
Hence every \((S_t-I)\delta_\omega\) is nonzero. On \(L^2\), decomposition into the constant space and its orthogonal complement, the spectral theorem for \(N\), (4), and \(tM<2\pi\) show
\[
\ker_{L^2}(S_t-I)=\{0\}. \tag{9}
\]
No claim that \(N\) has a positive lower spectral bound is needed; \(0\) may be an accumulation point.

Put \(\tau=b-a\), so \(0<\tau M<2\pi\). On \([0,M]\), the continuous function
\[
\psi(\lambda)=
\begin{cases}(e^{i\tau\lambda}-1)/\lambda,&\lambda>0,\\i\tau,&\lambda=0,\end{cases}
\]
has no zero and is bounded away from zero. Thus \(\psi(N)\) is invertible on \(L^2\). For \(u\in\mathcal D'\), \(Nu\) is smooth and the exponential series gives
\[
(S_b-S_a)u=e^{i\alpha P_0}e^{iaN}\psi(N)\,Nu. \tag{10}
\]
All three factors acting on \(Nu\in L^2\) are invertible. Therefore
\[
\boxed{\ker_{\mathcal D'}(S_b-S_a)=E.} \tag{11}
\]
In particular, using \(N\delta_0=N\delta_\pi=0\),
\[
S_a\delta_0=S_b\delta_0
=\delta_0+(e^{i\alpha}-1)1,
\]
and the corresponding identity holds at \(\pi\). The two smoothing responses coincide and are nonzero. Distinctness of the two operators follows from (10), \(N\ne0\), and invertibility of its displayed factors.

Writing \(Z_t=S_t-I\), unitarity also retains the exact operator energy relation
\[
Z_t+Z_t^*+Z_t^*Z_t=0. \tag{12}
\]
Thus merely adding the abstract optical-theorem algebra to smoothing and finite-dimensionality does not remove (11).

## 4. Scope and the first unpaid actual-source step

The original physical unknowns \(D_1,D_2,q_1,q_2\) do not occur in this construction. There is no proof that (6) is realizable by any sound-soft obstacle, let alone two original legal materials with the same fixed plane wave. This is deliberately an exact abstract inference test, authorized under UNIQUENESS_ONLY; it is not a physical matching or counterexample search.

The model also does not refute a properly proved obstacle-specific regularity theorem. It isolates what such a theorem would have to use beyond the listed angular properties: the full original boundary Cauchy realization and geometry, or another independent property genuinely implied by those physical data.

First unproved implication for an angular route: an actual two-obstacle relative operator has an additional property excluding the singular elements in its finite distributional nullspace. This note does not prove that property and does not register the wish for it as progress toward exclusion.

Difference from R012: the tested claim here concerns angular distribution input, unitarity and reciprocity; no normalized point-pole source, two-color Fredholm trace correction or lower-cost contradiction is used. Historical novelty beyond the checked R013 task/failure summaries is UNKNOWN until targeted deduplication. All equations above are current author derivation, not inherited review.

## Reproduction

Check the nine scalar evaluations \(\ell_i(v_j)\), expand (1), use the positive identity (3) with its actual distribution pairing, and verify the no-zero scalar function in (10). Then evaluate the point masses in (8) and (11). These checks require no numerical approximations, model consensus, physical auxiliary scattering run, or changed original measurement.
