# Native author snapshot of propositions 215–218

These are author proofs. The original CB conjecture remains open. The distinct scopes of the four propositions are retained.

# Proposition 215. Analytic far fields of a room with a fixed anisotropic quadratic integral

## statement

Use the bounded comparison room with dense smooth reflecting faces in reference 1513. Fix its quadratic specular integral \(K\), \(k,d\), and the coordinates of Proposition 214. Suppose \(B=bdd^T\ne0\) and the trace-free transverse block in the mixed coefficient has \(a\ne0\). All original columns that admit such a room belong to a countable union of finite-dimensional complex linear spaces of real-analytic functions on \(S^2\).

## proof

Reference 1513 gives the polynomial orbit equation for the actual total field. The symmetric differential operator on the finite-dimensional cyclic space of room eigenfunctions diagonalizes, so its annihilating polynomial can be chosen with simple real roots. Continuation on the connected own exterior gives the corresponding equation there. The incident plane is an eigenplane. Taking the radiating coefficient gives \(H(\widehat K)F=0\), in the centered frame, for a polynomial \(H\) with simple roots. Lagrange interpolation splits \(F\) into analytic eigenfunctions at those roots.

Let \(\tau\) be any one eigenvalue. For an eigenfunction with vanishing order \(N\) at \(d\), its first homogeneous Taylor coefficient satisfies the degree-\(N\) matrix equation of Proposition 214, with the additional diagonal term \(\lambda_0-\tau\), where \(\lambda_0\) is the value of the zeroth order term at \(d\). For fixed \(\tau\) its real part still bounds the second moment \(\sum m^2|c_{Nm}|^2\) independently of \(N\) after unit normalization. Division by \(N\) along either parity subsequence would again give a nonzero square-summable four-periodic limit if \(N\) were unbounded. Thus for this \(\tau\) a fixed finite Taylor jet is injective on the analytic eigenspace. Each possible \(\tau\) belongs to the spectrum of a finite homogeneous matrix at some integer order. The countably many finite sums of the resulting eigenspaces prove the assertion. This argument also covers a room without a complete reflecting wall.

# Proposition 216. A heat response that distinguishes any two distinct realizers of the same plane

## statement

For a candidate \(C\), let \(P_s^C\) denote its ordinary Dirichlet heat semigroup. Start two Brownian paths in its own exterior at \(x,y\), with marginal generators \(\Delta\) and quadratic cross variation \(2cI\,dt\), and kill the pair when either path hits the material. Denote the expectation of \(U_C(X_t)\overline{U_C(Y_t)}\) on survival by \(H_C(c,t;x,y)\). At \(c=0\) this equals \(e^{-2k^2t}U_C(x)\overline{U_C(y)}\). Its derivative at zero is the positive kernel
\[
 R_C(t;x,y)=2\int_0^t e^{-2k^2(t-s)}
 \sum_{i=1}^3 (P_s^C\partial_i U_C)(x)\overline{(P_s^C\partial_i U_C)(y)}\,ds .
\]
For any two distinct realizers, at every \(t>0\) the two diagonals of \(R_C\) differ on every open patch of the unbounded common fluid, in the sense that they cannot coincide identically there. The same holds for \(H_C(c,t;x,x)\) at every \(0<c<1\).

## proof

The bounded product \(\psi=U_C(x)\overline{U_C(y)}\) vanishes on both absorbing boundaries. The correlated generator applied to \(\psi\), plus \(2k^2\psi\), equals \(2c\sum_i\partial_iU_C(x)\overline{\partial_iU_C(y)}\). Stopped Itô integration gives the asserted derivative. Indeed represent the second Brownian motion by \(cB_1+\sqrt{1-c^2}B_2\) for independent standard motions. The paths converge uniformly on finite intervals as \(c\to0\). After a first hit, Brownian motion enters the smooth material immediately almost surely. For almost every fixed integration time the survival indicator therefore converges almost surely. Bounded convergence and independence at zero factor the integrand.

At a genuine exposed wall patch of \(B\) in the own fluid of \(A\), choose \(z\) where \(q_B\ne0\). Such a patch exists on one side of a distinct matched pair by the original entrance argument. Equality in the unbounded common fluid gives \(\nabla U_A(z)=q_B(z)\nu_B(z)\). Small positive \(s\) therefore contributes strictly to \(R_A(t;z,z)\), whereas the diagonal for \(B\) tends to zero there by killing. For interior analyticity put \(w=P_s^C\partial_iU_C-e^{-k^2s}\partial_iU_C\). This solves the heat equation locally with zero initial value. Localizing by \(\chi\) near an interior point yields the sources \(-2\operatorname{div}(w\nabla\chi)+w\Delta\chi\) supported away from that point. Their free Gaussian convolutions extend holomorphically in a fixed complex neighborhood, uniformly for \(0\le s\le t\), by the off-diagonal Gaussian bound including first derivatives. This proves real analyticity of the diagonal. Equality on an open patch would continue to the exposed cap.

For fixed \(x\) expand the single-path payoff in orthogonal Hermite degrees on Wiener space. Finite lists of Gaussian increments approximate it in \(L^2\). The Hermite generating function shows that pairing two correlated copies multiplies the squared norm of the degree \(j\) component by \(c^j\). The terms of degree zero and one give
\[
 H_C(c,t;x,x)\ \ge\ e^{-2k^2t}|U_C(x)|^2+cR_C(t;x,x),\qquad 0<c<1.
\]
The same cap distinguishes the two bodies. Interior analyticity follows by the preceding cutoff argument for the positive constant diffusion matrix in six dimensions, now with the free convolution of the cutoff initial datum at positive time. Finally, at an interior point the difference between \(P_s^C\partial_iU_C\) and \(e^{-k^2s}\partial_iU_C\) is bounded by a constant times the probability of traveling to the wall before \(s\), by stopped Itô integration. Thus \(R_C(t;x,x)-2te^{-2k^2t}|\nabla U_C(x)|^2\) is flat at \(t=0\) on compact interior patches and Gaussian small at spatial infinity for fixed time. The prescribed measurement gives the independent response. The correlated responses depend on the unknown absorbing wall.

# Proposition 217. Singular angular mass needed to reproduce one physical plane column

## statement

For a finite angular measure \(\mu\) write \(H_\mu(x)=\int e^{ik\omega\cdot x}\,d\mu(\omega)\). Write \(\mathcal R\) for the measures satisfying \(H_\mu(x)\to0\) as \(|x|\to\infty\). For every original obstacle \(C\) and every exact representation \(T_C\mu=T_C\delta_d\),
\[
                    \inf_{\rho\in\mathcal R}\|\mu-\rho\|_{\rm TV}\ge1 .
\]
Equality is attained by the prescribed atom. More generally, if \(H_\mu\) vanishes on a complete bounding wall and \(\mu\{d\}=a\ne0\), the closed convex hull of the cluster values of \(e^{-ikd\cdot x}H_\mu(x)\) at real spatial infinity contains zero.

## proof

If that convex hull misses zero, rotate by \(|\zeta|=1\) so the real part of the modulated field is greater than some \(c>0\) outside a ball. Its averages on increasing balls tend to \(\Re(\zeta a)\), by bounded convergence for the spherical measure and averaging each nonzero Fourier frequency. In particular \(\Re(\zeta a)\ge c\). On the complex line \(x=b+\lambda d\) with real \(b\perp d\), the normalized field at \(\Im\lambda=-t<0\) is the axial Poisson average of its real-line values. Indeed the relative frequencies \(k(\omega\cdot d-1)\) are nonpositive, precisely giving the Poisson multiplier. For \(t\to\infty\) it tends to \(a\) uniformly in \(b,\Re\lambda\) by dominated convergence. For bounded \(t\) and \(|b+(\Re\lambda)d|\to\infty\) the exceptional ball has uniformly vanishing Poisson mass. Consequently the field has no lower-half zeros outside a compact set. The reflected conjugate excludes upper-half zeros there, for the pair together.

No axial slice vanishes identically, by the lower-half limit. The projected common-root set of the entire field and its sharp conjugate is closed and locally real analytic on the real transverse plane. To see this isolate its finitely many roots over each base in disks, prepare one function as its finite inside-zero polynomial and take its resultant with the remainder of the other. Compactness excludes further common roots locally. The projected set is bounded, yet it contains the open projection of the material if the wall is a zero wall. The real analytic identity principle gives a contradiction. Finally a measure in \(\mathcal R\) has no atoms, by modulating and taking ball averages at each direction. If \(\|\mu-\rho\|_{\rm TV}<1\), the field of \(\delta_d-\mu\), after modulation, stays in a strict right half-plane at infinity and has nonzero atomic mass at \(d\). Transparency would force it to vanish on the complete wall by exterior uniqueness. This contradicts the preceding result.

# Proposition 218. Logarithmic reach of a real zero wall from a compact source

## statement

Let a finite complex measure \(\mu\) of total variation \(M\) be supported in a ball of radius \(a>0\) about \(o\). Add its outgoing Helmholtz potential with kernel \(e^{ikr}/(4\pi r)\) to the prescribed unit plane. Every smooth two-dimensional real zero patch outside the ball, and the entire material of every original hard realizer of this field at infinity, lie in
\[
             |x-o|\ \le\ C\left[a+k^{-1}\log\left(1+\frac{M}{4\pi a}\right)\right]
\]
with an absolute constant \(C\).

## proof

Translate the center to zero and normalize the resulting constant unit phase. Choose a unit \(e\) with \(|d\cdot e|>1/3\). Set \(z=b+\lambda e\), \(b\in e^\perp\) real and \(\rho=|b|>5a\). For every \(y\) in the entire housing the branch points in \(\lambda\) are \(y\cdot e\pm i|b-\pi_e y|\), inside the two squares of halfwidth \(a\) centered at \(\pm i\rho\). Work outside the squares of halfwidth \(2a\) with these centers. Choosing one of the two roots at \(y=0\) determines continuous roots \(r_y^2=(z-y)\cdot(z-y)\) throughout the contractible ball. Retain both choices on the resulting cover. A simultaneous zero must cancel \(p\) by the outgoing integral and \(p^{-1}\) by the integral with conjugated measure and \(e^{-ikr_y}/(4\pi r_y)\) on the same sheet.

On either square boundary the factorization at the two branch points gives
\[
                 \sqrt{a(\rho-a)}\ \le\ |r_y|\ \le\ C_1\sqrt{a\rho}.
\]
The larger required plane modulus is at least \(e^{k(\rho-2a)/3}\). Its integral has modulus at most \(M e^{C_1k\sqrt{a\rho}}/(4\pi\sqrt{a(\rho-a)})\). Thus there are no common roots on either square boundary when \(\rho>D=C_2[a+k^{-1}\log(1+M/(4\pi a))]\) for a sufficiently large absolute \(C_2\).

Common roots outside the two squares cannot escape to infinity for fixed \(a,M,k\). Put \(Z^2=|b|^2+|\lambda|^2,\ L=|b|^2+\lambda^2\). If \(|L|\ge\epsilon Z^2\) along an escaping sequence, the coherent roots equal a single root of \(L\) plus \(O_\epsilon(a)\) throughout the housing. The product of the two integral moduli is then \(O_{\epsilon,k,a}(M^2/Z^2)\), while the product of the plane moduli is one. Along the only remaining alternative \(L=o(Z^2)\), one has \(|\Im\lambda|/Z\to1/\sqrt2\) and \(\sup_y|r_y|=o(Z)\). Outside the squares the same lower bound \(\sqrt{a(\rho-a)}\) holds. The larger plane modulus now dominates either possible source bound.

The projection of the common roots on this cover is a relatively closed, bounded, locally real analytic set in \(\{|b|>D\}\). Near a given \(b\) one may hold the squares fixed since their boundary collars are clear of common roots and branch points. There are finitely many fiber roots by holomorphy, boundedness, and nonvanishing on both real branches at large real \(\lambda\). Small disjoint disks on the cover and the local resultants of Proposition 217 give the assertion. A bounded locally analytic subset of the connected exterior \(\{|b|>D\}\) cannot contain an open subset. At every point of a smooth zero patch one can choose \(e\) with \(|d\cdot e|>1/3\) and \(|\pi_e x|>|x|/3\), transverse to the patch. The first two inequalities hold for an open set of directions, and tangency excludes only a great circle. The patch projects openly, which forces \(|x|\le3D\). For a hard realizer with a farther outermost point, an open cap there is outside the housing with its outer side accessible from infinity. Its physical total therefore agrees there with the stated plane plus potential and vanishes on the cap. This proves the material bound without any restrictions on hidden common fluid.

