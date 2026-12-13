# Proposition 194. Two unit atoms in an angular measure determined by the true room

## statement

Let \(A\) be an admissible body and \(W\subset G_A\) a nonempty bounded open room. Put \(Lg=U_A^g|_W\) for a regular angular incidence \(g\) and let \(M\) be the complex Dirichlet eigenspace of \(W\) at \(k^2\), of dimension \(m\). Define
\[
 {\cal G}_\lambda=(L^*L+\lambda I)^{-1}L^*M,\qquad
 \kappa_\lambda(d\theta)=\sum_j|v_{\lambda,j}(\theta)|^2\,d\theta
\]
using an angular \(L^2\)-orthonormal basis of \({\cal G}_\lambda\). Let \(V\subset\ell^2(S^2)\) be the space of point-mass coefficient vectors of finite measures \(\mu\) with \(L\mu\in M\), where \(L\mu\) is the actual total field for that incidence on \(W\). For every weak limit \(\kappa\) as \(\lambda\downarrow0\),
\[
                  \kappa\ \ge\
           \sum_{\omega\in S^2}\|P_V{\bf1}_\omega\|^2\,\delta_\omega,
             \qquad \dim V\le m .
\]
Here \({\bf1}_\omega\) is the unit point vector. On every proper true zero room of an original match this requires mass at least one at each of \(d,-d\) in every limit. At \(m=2\), \(\kappa_\lambda\) converges to \(\delta_d+\delta_{-d}\).

## proof

Write \(n=\log(1/\sqrt\lambda)/\log\log(1/\sqrt\lambda)\), write \(\Pi_l\) for the spherical harmonic projection through degree \(l\), and set \(g_\lambda=(L^*L+\lambda I)^{-1}L^*L\mu\). We first prove
\[
                      \|g_\lambda-\Pi_{\lfloor n\rfloor}\mu\|_2=o(n).
\]
Fix \(0<\epsilon<1/3\). Compare the regularized minimizer with \(\Pi_J\mu\) for \(J=\lceil(1+\epsilon)n\rceil\). The regular spherical Bessel expansion on a fixed ball surrounding the body and the room gives a tail bounded by a polynomial in \(J\) times \(\exp(-J\log J+CJ)\|\mu\|_{\rm TV}\). Applying the true exterior solution operator on a slightly larger ball gives the same bound on \(W\). Thus \(\|g_\lambda\|_2^2\le\|\Pi_J\mu\|_2^2+o(1)\) and \(\|L(g_\lambda-\mu)\|=O(\sqrt\lambda\,n)\). The finite harmonic observability estimate of native 71-JWS2, using any free ball in \(W\) and continuation through the connected own exterior to an enclosing annulus, gives
\(\|\Pi_N(g_\lambda-\mu)\|_2=o(1)\) for \(N=\lfloor(1-\epsilon)n\rfloor\). Indeed the inverse bound \(\exp(N\log N+CJ)\) multiplies at most the preceding room error plus the factorial tails of both inputs above \(J\). This estimate uses \(L\) of the one physical background, including its full Dirichlet response.

The addition kernel \(K_N(\theta,\omega)\) has diagonal \((N+1)^2/(4\pi)\). Dividing by this diagonal gives a kernel bounded in modulus by one and tending to zero off the diagonal by the Legendre Christoffel–Darboux formula, also at antipodes. Dominated convergence on the product of the variation measures gives
\[
  4\pi\|\Pi_N\mu\|^2/(N+1)^2\longrightarrow
                                      \sum_\omega|\mu(\{\omega\})|^2 .
\]
The upper norm bound and recovery through \(N\) leave \(O(\sqrt\epsilon)n+o(n)\) in norm above \(N\), both for the minimizer and for the projection through \(\lfloor n\rfloor\). Let \(\epsilon\) decrease to zero.

The normalized squared kernel for a unit atom tends weakly as a measure to that atom. Its exact mean of \(1-\theta\cdot\omega\) is \(1/(N+1)\), since multiplication by \(\theta\cdot\omega\) in \(K_N\) produces just one degree \(N+1\) term, of value \((N+1)/(4\pi)\) at \(\omega\). Kernels for distinct atoms have vanishing normalized mixed weak limits by Cauchy–Schwarz in disjoint neighborhoods. Diffuse measures have \(o(N)\) projected norm by the diagonal calculation. Approximation in total variation handles an infinite atomic tail.

Take any finite list of orthonormal atomic vectors from the image defining \(V\), with representing measures \(\mu_i\). Their corresponding \(\sqrt{4\pi}\,g_{\lambda,i}/n\) are asymptotically orthonormal in \({\cal G}_\lambda\). Orthonormalization changes them by \(o(1)\) in norm. For any nonnegative continuous test, their total angular mass is bounded by \(\kappa_\lambda\). Its lower limit is the sum of the atomic masses computed above. In particular the list has length at most \(m\). This gives the displayed inequality with \(V\) itself. At an original match the forward plane and the physical time reversal of the same wave have atomic vectors \({\bf1}_d,{\bf1}_{-d}\). The latter's additional angular density is smooth. For \(m=2\) the two masses exhaust the whole trace. A smooth incident correction leaves this leading angular measure unchanged. Native record 72-JP1.

# Proposition 195. Least regular correction on the two actual sides together

## statement

For a candidate pair with Lipschitz accessible exterior \(E\), let \(W_j=G_j\setminus\bar E\), omitting empty sides. Set \(Tg=(U_j^g|_{W_j})_j\) in \(Y=\bigoplus_j L^2(W_j)\) and let \(M\) be the direct sum of its rooms' complex Dirichlet eigenspaces at \(k^2\). For any angular distribution \(\alpha\), let \(y=(U_j^\alpha|_{W_j})_j\). Then
\[
 \min_{e\in M}\big\|(TT^*+\lambda I)^{-1/2}(y-e)\big\|^2
 \ \uparrow\ 
 \inf\big\{\|g\|_{L^2}^2 : (F_A-F_B)(\alpha-g)=0\big\}
               \quad(\lambda\downarrow0).
\]
On the right \(F_A,F_B\) act as angular far-field operators. The infimum of the empty set is \(+\infty\). If finite, the minimum-norm correction is the strong angular limit of \(T^*(TT^*+\lambda I)^{-1}(y-e_\lambda)\) for the minimizing \(e_\lambda\). A zero limit is equivalent to a match at the uncorrected incidence.

## proof

The two-side equivalence \(y\in M\) and equality of the columns follows from the filled-exterior argument of Proposition 191. A matched total has zero trace on both the own and the accessible part of each room boundary, with \(H^1_0\) membership by clipping its real phases. Conversely, at every exposed single opponent patch in the other fluid the room has a full material half-neighborhood, so the \(H^1_0\) trace and continuity of the own total give zero there. The own-wall portion already has zero trace, and exposed rims in the native crossing charts have surface measure zero. More generally, on a Lipschitz accessible boundary, points in the own open fluid are locally on the smooth opponent wall with its material side in \(W_j\); points on the own boundary have the prescribed zero value. Exterior Dirichlet uniqueness identifies the two columns.

For \(z\in Y\) the squared regularized norm equals \(\min_g(\|g\|^2+\lambda^{-1}\|Tg-z\|^2)\), attained at \(T^*(TT^*+\lambda I)^{-1}z\). This taxes directions orthogonal to \(\operatorname{Ran}T\) in the stacked rooms, so independent boundary controls on the two sides are unnecessary. Minimize also over their finite-dimensional eigenspace \(M\). The optimum increases as \(\lambda\) decreases, and any exact correction bounds it above by the squared norm of that correction. If the optimum is bounded, its minimizing \(g_\lambda,e_\lambda\) are bounded and \(Tg_\lambda-y+e_\lambda=O(\sqrt\lambda)\). Along a subsequence pass to a weak angular limit of the first and a strong limit of the second. The resulting \(g\) is an exact correction and lower semicontinuity gives the claimed limiting norm. The exact corrections form a closed affine subspace. Its unique minimum-norm member is consequently the weak limit of the whole family, and equality of norms yields strong convergence. This criterion still uses the true fields on the complete rooms of the two proposed geometries. Native record 72-JP2.

