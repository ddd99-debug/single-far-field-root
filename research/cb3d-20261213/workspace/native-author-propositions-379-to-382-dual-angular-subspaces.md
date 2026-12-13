# Proposition 379. Retaining the exact atomic equation while accounting for every interior resonance

## statement

For an original \(D\), write \(f_D=-F_D\) and \(H_h=E^*h\) with \(E\) as in Proposition 370. In this proposition use the full, unconstrained \(P_{\bar D}(T)\) of Proposition 374. For sufficiently large fixed \(T\) let
\[
            x_D=\delta_d+(T-ib)f_D,\qquad P=P_{\bar D}(T).
\]
There is a compact positive injective angular operator \(\widetilde P\) with smooth kernel satisfying
\[
 \begin{split}
 \widetilde P&=P+\sum_{j=1}^{m}(E G_j)(E G_j)^*,
             \qquad G_j\in C_c^\infty(D),\qquad m=\dim {\cal E}_D,\\
 \widetilde P x_D&=P x_D=f_D,\\
 c_D\|H_h\|_{H^1(D)}^2
          &\le \langle h,\widetilde P h\rangle
           \le C_D\|H_h\|_{H^1(D)}^2 .
 \end{split}                                                         \tag{379.1}
\]
The last assertion holds also for angular distributions by testing smooth kernels. When \(m=0\) nothing is added. The added terms are mathematical, with support inside this one material. At a true match one uses the very same \(x_D\) at both walls, with both equations unchanged.

More explicitly, \(\widetilde P h=E\omega_h\) where
\[
 \omega_h=\rho_h+\sum_{j=1}^m G_j\langle G_j,H_h\rangle,\qquad
 \rho_h\in X_{\partial D},\qquad
 \|\rho_h\|_{H^{-1}}+\sum_j|\langle G_j,H_h\rangle|
             \le C_D\langle h,\widetilde P h\rangle^{1/2}.
\]
For each \(h\) there is \(e_h\in{\cal E}_D\) with
\[
 H_h=(R+T E^*E)\rho_h+e_h\quad\text{in }D .                           \tag{379.2}
\]

## proof

Use \(I=H_{x_D}=p+(T-ib)E^* f_D\), which has nonzero trace, since
\(\langle q_D,I\rangle=\Re f_D(d)+T\|f_D\|^2>0\)
for sufficiently large \(T\). Choose a real orthonormal basis \(e_1,\ldots,e_m\) of the interior Dirichlet eigenspace. By independence in the open material choose smooth complex compactly supported densities \(G_j\) with
\[
       \langle e_i,G_j\rangle=\delta_{ij},\qquad
       \langle I,G_j\rangle=0 .
\]
Indeed a deficient linear map on all test densities would give a distributional dependence of \(I,e_1,\ldots,e_m\) there. These conditions give the unchanged equation by (374.2).

Write \(B=R+T E^*E\) in the proof. On \(X_{\partial D}\) its form is nonnegative with kernel \(L{\cal E}_D\) for large \(T\). To see it directly, the silent sources on this support are exactly \(Le\) for zero-extended Dirichlet eigenfunctions, by exterior uniqueness, interior homogeneity and the \(H^1\) trace. They pair to zero under the form with all wall charges. Apply the stabilization argument of Proposition 370 to \(R\) and the full penalty on this support. There is a coercive bound on every fixed closed complement of the kernel by the compact perturbation property.

Solve \(B\mu=H_h\) on the full support \(\bar D\), by the invertibility in Proposition 374. Applying \(L\) in \(D\) shows that \(\mu\) is a boundary source. Its image is \(P h=E\mu\). Take the representative \(\rho_h\) modulo \(L{\cal E}_D\) specified by
\[
                  \langle l_i,\rho_h\rangle=0,\qquad
               l_i=\partial_\nu e_i|_{\partial D}.
\]
Indeed \(Le_i=l_i\,dS\) after zero extension and the conormals are independent by Cauchy uniqueness, so the associated Gram matrix is invertible. This gauge works in \(H^{-1}\) since the traces \(l_i\) are smooth. The difference \(\mu-\rho_h\) yields (379.2) by (370.3). We have
\[
 \langle h,P h\rangle=\langle \rho_h,B\rho_h\rangle
           \asymp\|\rho_h\|_{H^{-1}}^2
           \asymp\|H_h|_{\partial D}\|_{H^{1/2}}^2 .
\]
For the final comparison use the bounded trace of \(B\rho_h\), which equals the trace of \(H_h\), in one direction. In the other use \(\langle\rho_h,B\rho_h\rangle=\langle\rho_h,H_h\rangle\) and the bounded trace lift. These estimates also give the asserted bound for \(\omega_h\).

For any \(H^1(D)\) Helmholtz solution \(u\),
\[
 \|u\|_{H^1(D)}\le C\left(\|u|_{\partial D}\|_{H^{1/2}}
                                    +\sum_j|\langle G_j,u\rangle|\right).
\]
Otherwise a sequence with norm one and vanishing right side converges weakly, and strongly in \(L^2\) along a subsequence, to a Dirichlet eigenfunction annihilated by all \(G_j\), hence zero. Subtract trace lifts tending to zero in \(H^1\), and test the weak equation against the resulting zero-trace functions to obtain strong convergence of the gradients as well. The reverse estimate follows by continuity. This proves (379.1). An angular \(L^2\) density whose entire wave vanishes in \(D\) is zero by continuation and Fourier uniqueness. Smooth kernels follow from smooth dependence in all Sobolev norms on plane directions, bounded inversion on the compact source space and the smooth entire-wave tests.

# Proposition 380. Testing a small angular tail against true interior solutions through a smooth or analytic boundary

## statement

For a fixed original \(D\), suppose \(\omega\in X_{\bar D}\), \(\|\omega\|_{H^{-1}}\le 1\), \(\|E\omega\|_2\le\sqrt\epsilon\). Write
\[
                 n=n(\epsilon)=
             \frac{\log(1/\epsilon)}{2\log\log(1/\epsilon)}
\]
for small \(\epsilon>0\). For any family of interior Helmholtz solutions \(u\) bounded in each fixed \(C^m(\bar D)\),
\[
                  |\langle u,\omega\rangle|\le C_N n^{-N}
                  \qquad\text{for every }N.
\]
If all the solutions extend as uniformly bounded Helmholtz solutions to a fixed neighborhood of \(\bar D\), the right side improves to \(C e^{-c n}\) with \(c>0\). Pairing uses any local \(H^1\) extension, independent of the choice by the trace property. These estimates use only the actual connected exterior of \(D\).

## proof

Let \(w=S^+\omega\). Its \(H^1\) norm on each fixed ball is bounded by Proposition 370. On some fixed exterior annulus it is bounded in supremum by \(C e^{-c n}\). Here are details. Enclose \(D\) in a fixed ball and take a much larger annulus \(R_0<|x|<2R_0\). Up to spherical degree \(n/2\), use the outgoing expansion with coefficient \(E\omega\) and radial multiplier \(ik\,i^\ell h_\ell^{(1)}(k|x|)/(4\pi)\) in degree \(\ell\). Its modulus is at most \(C\exp(\ell\log(2+\ell)+C\ell)\) by the finite Hankel sum. The addition formula and Cauchy–Schwarz thus bound the low portion by
\(\sqrt\epsilon\,\exp((n/2)\log n+O(n))\), including polynomial factors. For higher degrees expand the outgoing kernel with \(x=r\theta\) by Taylor series in the scalar \(z\) replacing \(y\) by \(zy\). For \(R_0\) sufficiently large the binomial series for the distance converges with uniform bounds on \(|z|\le 2\), also with one source derivative near \(\bar D\). The Taylor polynomial of order \(j\) is an angular polynomial of degree at most \(j\). Pairing with \(\omega\) and cutting off near the fixed support gives coefficient bounds \(C2^{-j}\). Thus the degree-\(\ell\) spherical projection has \(L^2\) norm \(O(2^{-\ell})\), and its sup norm costs at most a constant times \((1+\ell)^{1/2}\). This proves the annulus estimate.

We detail its inward propagation. The function \(e^{ks}w(x)\) is harmonic in four real variables in the lifted exterior. The \(L^2\) ball norms of a harmonic function at radii \(r,2r,4r\) satisfy the geometric mean bound for the middle norm by the homogeneous harmonic expansion, orthogonality and Cauchy–Schwarz. Consequently along a fixed finite chain of overlapping interior balls a bound \(C e^{-c n}\) propagates with other positive constants, using the local a priori bound on the largest balls. For instance transfer the \(r\)-ball estimate to a ball of the same radius displaced by at most \(r\) using the \(2r\)-ball estimate. Shrinking radii causes no loss for unnormalized \(L^2\) norms. The exterior connects the annulus to a fixed small parallel outer surface of the wall. Compactness of this surface, finite polygonal path covers, and the uniform tubular neighborhood yield a common estimate at positive fixed distance \(s_0\), on balls centered at \((y+s_0\nu(y),0)\) of radius \(s_0/16\).

Toward the wall take normal distances \(s_{j+1}=(1-1/32)s_j\), with radii \(s_j/16\). The next ball lies in the doubled one and the quadrupled one remains exterior. At each step at worst the exponential exponent is halved, with a uniform prefactor since the larger ball norms are uniformly bounded. Using also the intervening radii and the harmonic submean bound gives, for \(0<\delta<s_0/4\),
\[
              \sup_{\delta\le\operatorname{dist}(x,\bar D)\le 2\delta}
                  |w(x)|\le C\delta^{-C}\exp(-c n\delta^{C})
\]
on the outside. One can take a ball of radius \(s_j/64\) about any intermediate center inside the previous \(s_j/16\)-ball. Constants need not be uniform under a change of wall.

If \(u\) extends, multiply it by a cutoff equal to one on \(\bar D\) and supported in the given neighborhood, with transition in a fixed exterior strip. Test \(Lw=\omega\) against this extension. Only the exterior strip contributes and gives the exponential estimate. For smooth \(u\) use outside the wall its Taylor polynomial in normal distance of degree \(J\ge 3\), with the interior one-sided derivatives, then cut off between distances \(\delta\) and \(2\delta\). The joined function has no distributional boundary term under \(L\). Its residual on the uncut outer strip is \(O_J(\delta^{J-1})\), by the interior equation and its differentiated boundary traces in smooth normal coordinates. In the transition it is \(O_J(\delta^{-2})\). Pair the first with the fixed \(L^2\) bound and the second with the propagated estimate. Take \(\delta=n^{-\beta}\) with a fixed sufficiently small \(\beta>0\) and then \(J\) large for each \(N\). This proves the uniform superpolynomial estimate.

# Proposition 381. Uniform continuation of the dual tests and analyticity of a strictly enclosing realizer

## statement

If two original walls match with \(\bar A\subset B\), the complete wall of \(B\) is real analytic. For any original \(D\) with analytic wall the interior Dirichlet eigenfunctions at \(k^2\) extend through a fixed collar. So do the solutions of the compatible interior Helmholtz Dirichlet problems orthogonal in \(L^2(D)\) to these eigenfunctions, for boundary data uniformly bounded and analytic in common fixed complex neighborhoods in a finite analytic atlas. The latter extensions are uniformly bounded after decreasing the collar. Compatibility means that the boundary data annihilate the conjugates of the normal derivatives of all these eigenfunctions in surface integration.

## proof

The first assertion uses the smooth-graph fact also invoked in reference 164. We give details including singular zeros. Near any point of \(\partial B\), the true total for \(A\) is real analytic and vanishes on the wall by Rellich. A real quadrature \(u\) is not identically zero by continuation to infinity. Choose as vertical direction a transverse vector on which the first nonzero Taylor polynomial of \(u\) does not vanish. In these coordinates a smooth graph \(y=\varphi(x)\), \(x\in\mathbb R^2\), through the origin is contained in \(u=0\), with \(u(0,y)\) of finite order. The roots in \(y\) near zero are given by a monic polynomial with analytic coefficients in complex \(x\). Indeed use a small fixed circle enclosing just the zero at the base point, integrate \(y^j u_y/u\) to obtain power sums of the inside roots with multiplicity, and apply Newton's identities.

For every real line \(x=t v\) the smooth selected root has a convergent Taylor series at zero. To verify this, take the square-free part of the specialized monic polynomial over the field of meromorphic germs of \(t\), using the polynomial greatest common divisor with the derivative. On a small punctured disk its coefficients have no poles and its discriminant is nonzero. Its roots there are precisely the distinct roots of the original polynomial, by the factorizations over that field after shrinking the disk. On a finite cover \(t=z^m\) they become holomorphic and single-valued by the finite permutation of the roots. Boundedness removes the puncture. On the positive ray a continuous selection uses one branch. A noninteger exponent in its convergent expansion would contradict smoothness at the first such exponent by Taylor's formula. This proves convergence of its integer Taylor series, which is all that is needed from each line.

Let \(P_j(v)\) be the degree \(j\) homogeneous Taylor polynomial of the graph at zero. On \(v=(1,s)\), \(-1\le s\le1\), the closed sets \(\{|P_j(1,s)|\le M^{j+1}\text{ for all }j\}\) for integers \(M\ge1\) cover the interval. By Baire one contains a subinterval of positive length. Interpolating at \(j+1\) equally spaced points of a fixed such interval bounds all polynomial coefficients by \(C^{j+1}\). Indeed the denominator for node \(l\) has modulus \((\mathrm{length}/j)^j l!(j-l)!\), and the sum of absolute coefficients of each numerator is at most \(2^j\). Hence the full Taylor series defines an analytic \(g\). If \(\varphi\ne g\) arbitrarily near zero, divide \(u(x,y)\) by the maximal power of \(y-g(x)\) as an analytic germ, obtaining \(u_0\) with \(u_0(x,g(x))\) not identically zero. The order is finite by the vertical choice. On open sets accumulating at zero where \(\varphi\ne g\), \(u_0(x,\varphi(x))\) is zero. Every derivative at zero thus vanishes, and the same holds for \(u_0(x,g(x))\) by equality of jets. Analyticity gives a contradiction. This proves the first assertion without assuming nonzero pressure.

For the second assertion we give a parameter argument for uniformity at resonance. The ordinary smooth Dirichlet problem has precisely the stated compatibility conditions by Green's identity: lift the boundary value, then solve the inhomogeneous zero-trace equation using the Dirichlet spectral inverse on the orthogonal complement of the kernel of \(L\). Normalize by subtracting the kernel projection. Use smooth elliptic estimates on the fixed domain in any fixed Sobolev order. In particular for smooth data the \(L^2\)-orthogonal inverse of \(L\) with zero trace maps \(H^s\) boundedly into \(H^{s+2}\) for every fixed nonnegative integer \(s\). This follows from the Dirichlet estimate with an added \(L^2\) term and the spectral gap on the complement.

On the analytic wall take the analytic tangent projections of the three constant coordinate vectors and their short time flows. These flows are analytic in position and time by the convergent local analytic ODE, with a common small time by compactness. Compose the flows in a fixed order with small parameters \(\tau_i\). Extend this reparametrization to a diffeomorphism \(\Phi_\tau\) of \(\bar D\) by keeping normal distance unchanged and using the flows on the foot with times \(\chi(r)\tau_i\), where \(\chi\) is a smooth cutoff equal to one near \(r=0\) and supported in a tubular collar. Use the identity outside the collar. In every fixed \(C^m\) norm this family depends real analytically on \(\tau\), by the analytic flow on a fixed compact atlas and substitution of the bounded smooth cutoff. The cutoff can leave a fixed open ball inside \(D\) untouched.

The pulled-back operator \(L_\tau\), with \(L_\tau(u\circ\Phi_\tau)=(Lu)\circ\Phi_\tau\), depends analytically from the fixed zero-trace \(H^{s+2}\) domain into \(H^s\). To see analyticity of the spectral projection about zero take a small complex circle separating zero from the remaining fixed spectrum. The resolvents there are bounded between these spaces by the same Dirichlet estimates. The Neumann series on that circle and contour integration give analytic projection \(J_\tau\) and analytic inverse off the projection, equivalently use \((L_\tau+J_\tau)^{-1}(1-J_\tau)\) with zero boundary condition. For real parameters the projection is conjugated by the change of variables. Each fixed eigenfunction pulled back is analytic in \(\tau\) as an \(H^{s+2}\) vector: the images under \(J_\tau\) of a fixed basis are an analytic local basis, and the desired coefficients in this basis are recovered by pairings on the untouched ball. The original basis is independent there by unique continuation. For the varying boundary values in the statement, their compositions with the boundary flows are uniformly analytic in \(\tau\) in each fixed finite order, by the assumed common analytic neighborhoods. Use a fixed bounded lift, apply the reduced inverse to the residual as above, and remove the \(J_\tau\) projection of the lift. For real parameters this is exactly the pullback of the normalized solution. All analyticity bounds are uniform for the family. In these assertions one can take a single \(s\) large enough for embedding into \(C^2\) after the two-derivative gain.

Evaluate the pullbacks on fixed short normal lines. Wherever two of the tangential fields are independent, their flow parameters give analytic coordinates on the boundary, extended constantly in normal distance. Taking finitely many such patches gives uniform tangential derivative bounds \(C A^{|\alpha|}|\alpha|!\) for the solution and its first normal derivative throughout a smaller closed inner collar. Here and below changing constants or shrinking charts is allowed independently of the boundary datum. For clarity, in these coordinates the equation is
\[
  \partial_r^2 u=\sum_{|\beta|+j\le2,\ j\le1}
                     a_{\beta j}(x,r)\partial_x^\beta\partial_r^j u
\]
with uniformly analytic coefficients. All derivatives satisfy
\[
     |\partial_x^\alpha\partial_r^l u|
                  \le C A^{|\alpha|+l} K^l (|\alpha|+l)!
\]
after enlarging \(A,K\). Indeed induct on \(l\), differentiating the equation \(l-2\) times normally. For total target order \(m=|\alpha|+l\), when \(s'\) derivatives hit a coefficient the summed binomial factor is at most \(\binom{m-2}{s'}\). With coefficient derivative bound \(C_0 A_0^{s'}s'!\), the remaining derivative has order at most \(m-s'\) and normal order at most \(l-1\). Relative to the proposed bound the terms for one coefficient sum to at most \(C_0 K^{-1}\sum_{s'\ge0}(A_0/A)^{s'}\). Take \(A>2A_0\) and \(K\) sufficiently large. The bounds give convergent Taylor extension at the boundary, agreeing on the inner side by Taylor remainders. The analytic extensions glue on a common smaller normal collar by uniqueness, proving the claims.

# Proposition 382. Separation of the actual angular subspaces across an interior gap

## statement

Use the positive angular operators of Proposition 379, with a common sufficiently large fixed \(T\), and denote the high-value spectral projections by
\[
                Q_D(s)={\bf1}_{[e^{-s},\infty)}(\widetilde P_D),
                \qquad N(s)=s/(2\log s).
\]
For any original \(B\), any open \(V\Subset B\), and large \(s\),
\[
 \sup_{h\in\operatorname{Ran}(1-Q_B(s)),\ \|h\|_2=1}
                       \|H_h\|_{H^1(V)}
               \le C_M e^{-s/2}N(s)^{-M}\qquad(M>0).                 \tag{382.1}
\]
For a real analytic outer boundary the right side improves to
\(C e^{-s/2-c N(s)}\).
Consequently every hypothetical strict match \(\bar A\subset B\) has, for some \(\alpha,c>0\),
\[
                \|Q_A(s+\alpha N(s))(1-Q_B(s))\|_{2\to2}
                         \le C e^{-c N(s)} .                         \tag{382.2}
\]
For arbitrary strict containment without the matching hypothesis, (382.2) holds with any fixed \(M_1\log N(s)\) replacing \(\alpha N(s)\) and any \(C_{M_1,M_2}N(s)^{-M_2}\) on the right. These are statements about the products of the projections in the same angular coordinates, not solely their ranks. If both interiors are nonresonant, the operators require no added terms.

## proof

Fix such an \(h\). By Proposition 379,
\[
             \|\omega_h\|_{H^{-1}}\le C e^{-s/2},\qquad
             \|E\omega_h\|_2=\|\widetilde P_B h\|_2\le e^{-s}.
\]
Write \(\sigma_h=e^{s/2}\omega_h\) and use Proposition 380 after division by a fixed constant at least one, with \(\epsilon=e^{-s}\). Denote by \(\eta(s)\) a quantity bounded by all inverse powers of \(N(s)\), or by \(C e^{-cN(s)}\) in the analytic case. We can add finitely many such bounds or change their fixed constants.

First test \(\sigma_h\) against each interior \(e_i\). The pairing with \(\rho_h\) vanishes by zero trace. By the choice of \(G_j\) we obtain
\[
                    e^{s/2}|\langle G_i,H_h\rangle|\le \eta(s).
\]
For the analytic case the uniform extension here is Proposition 381. Hence for any uniformly bounded smooth family of interior tests to which Proposition 380 applies, the same estimate on the pairing holds for \(e^{s/2}\rho_h\), by subtracting the \(G_j\) terms.

Fix a compact subset of \(B\) containing \(\bar V\) in its interior and all the supports of the \(G_j\). We claim that on this compact set
\[
                    |(R+T E^*E)\rho_h(x)|\le e^{-s/2}\eta(s).         \tag{382.3}
\]
The kernel in question is real symmetric. For each target \(x\) the function of \(y\in\partial B\) given by that kernel is uniformly smooth and, on an analytic wall, uniformly analytic. Subtract its \(L^2(\partial B)\) projection onto the span of the conormals \(l_i\) from Proposition 379. These are smooth, and analytic in the analytic case by Proposition 381. The modified trace has exactly the Dirichlet compatibility conditions. Solve the interior problem orthogonally to its eigenspace. The resulting tests have uniform bounds of each finite smooth order by the fixed reduced Dirichlet inverse, and have the common collar of Proposition 381 in the analytic case. Their pairings with \(\rho_h\) give the unchanged kernel integral since \(\langle l_i,\rho_h\rangle=0\). This proves (382.3).

Finally pair (379.2) with the \(G_i\) on this compact set. Both \(H_h\) and its potential term give pairings of size at most \(e^{-s/2}\eta(s)\). Therefore the coefficients of \(e_h\) satisfy the same bounds. This recovers the value estimate for \(H_h\) on a neighborhood of \(\bar V\). The fixed interior gradient estimate, or the submean derivative estimate on its harmonic lift, proves (382.1). In particular we have not inferred smallness of a resonant interior field from its small boundary trace alone.

If \(\bar A\subset B\), apply the upper bound of (379.1) for \(A\) and (382.1) for \(B\) to such an \(h\). For \(l\ge0\),
\[
             \|Q_A(s+l)h\|
              \le e^{(s+l)/2}\langle h,\widetilde P_A h\rangle^{1/2}
              \le C e^{l/2}\eta(s).
\]
Taking \(l\) as stated gives the smooth version, and taking it to be a sufficiently small positive multiple of \(N(s)\) gives the exponential version. For an actual strict match, Proposition 381 supplies the required analytic outer boundary. No such global analyticity is inferred at an arbitrary crossing.
