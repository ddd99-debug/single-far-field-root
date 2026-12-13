# A spectral interval excluding every strictly nested competitor of a fixed analytic outer obstacle

## Statement

Let \(B\) be a fixed original CB obstacle with complete real-analytic boundary. Write \(\lambda_i(B)\) for its increasing Dirichlet eigenvalues with multiplicity, and put \(\Lambda=\lambda_2(B)\). Suppose \(H^1(B;\mathbb Z/2)=0\), as holds when \(B\) is topologically a ball. There is an \(\eta_B>0\) such that for every \(0<k^2<\Lambda+\eta_B\) and every \(d\in S^2\), the complete complex FF4 for \(e^{ikd\cdot x}\) distinguishes \(B\) from **every** smooth original \(A\) with \(\bar A\Subset B\). The inner material can have arbitrary topology. There is no symmetry assumption on either material.

When \(\lambda_3(B)>\Lambda\), the elementary shell bound already gives the assertion up to \(\lambda_3(B)\). The additional interval is obtained when \(\lambda_2(B)=\lambda_3(B)\). In this case it suffices that the simultaneous interior zero set of every pair of independent real \(\Lambda\)-eigenfunctions have locally zero Newtonian capacity. The argument below proves this condition under the stated cohomology hypothesis.

For each fixed \(d\), any distinct competitor at all but finitely many frequencies in this interval would have to be strictly inside \(B\). Hence uniqueness against all original CB competitors holds there apart from the finite exceptional set. The nested exclusion is uniform in \(d\), while its upper endpoint can depend on the fixed \(B\). [Fixed-obstacle frequency theorem](./frequency-divisor-exclusion.md)

This written derivation has status AUDIT_FINDING_ONLY. The unrestricted CB problem remains OPEN and NOT_LEAN_FORMALIZED.

## Three low-energy states in the fixed outer domain

Suppose \(\bar A\Subset B\) gives an exact match. The shell \(\Omega=B\setminus\bar A\) is connected. Every point can be joined through \(G_A\) to infinity, so the segment of such a path before its first exit from \(B\) reaches the connected inner collar of \(\partial B\) which is disjoint from \(\bar A\). The actual field of \(A\) agrees with the field of \(B\) outside \(B\), by Rellich and connectedness of \(G_B\). Its two real quadratures therefore have zero trace on both shell walls. They are independent real \(H^1_0(\Omega)\) eigenfunctions at \(k^2\). A real dependence would continue through \(G_A\) and contradict the two real phases of the incident wave at infinity. The positive shell ground state is simple, with eigenvalue strictly below \(k^2\). Its span together with the two quadratures is three-dimensional and every vector in it has Rayleigh quotient at most \(k^2\).

Extending by zero embeds this space in \(H^1_0(B)\), giving \(k^2\ge\lambda_3(B)\). In fact the inequality is strict. At equality, an appropriate nonzero combination is orthogonal to all \(B\)-eigenfunctions below \(\lambda_3(B)\). It attains the lower Rayleigh bound there, hence is a genuine \(B\)-eigenfunction. It vanishes on the nonempty open set \(A\), contradicting unique continuation.

Now let \(\lambda_3(B)=\Lambda\). If no interval as stated existed, there would be inner materials \(A_j\), directions \(d_j\to d_*\) after extraction, and exact matches at \(k_j^2\downarrow\Lambda\). Put \(k_*=\sqrt{\Lambda}\). In each extended three-dimensional space choose two real \(L^2(B)\)-orthonormal vectors \(v_j,w_j\) orthogonal to the positive first \(B\)-eigenfunction. Their Rayleigh quotients lie in \([\Lambda,k_j^2]\). Rellich compactness gives simultaneous weak \(H^1_0\), strong \(L^2\) limits \(v,w\), still orthonormal and orthogonal to that first state. Their Rayleigh quotients are exactly \(\Lambda\), so \(v,w\) belong to the real \(\Lambda\)-eigenspace of \(B\). Weak convergence and convergence of the Dirichlet norms give
\[
      v_j\longrightarrow v,\qquad w_j\longrightarrow w
      \quad\text{strongly in }H^1_0(B).
      \tag{1}
\]
Both \(v_j,w_j\) vanish quasi-everywhere on \(\overline A_j\).

## Common zeros of two second eigenfunctions

Both \(v,w\) are real analytic in \(B\). Their local real analytic greatest common divisors \(g\) agree on chart overlaps up to nowhere-zero real analytic units. To see this, complexify the convergent power series and use unique factorization of the local holomorphic ring (Weierstrass preparation and division). In a real generic Weierstrass coordinate, monic common factors with minimum multiplicities form a product fixed by conjugation. The coprime residual holomorphic pair has a common zero set of complex dimension at most one in a smaller three-dimensional chart, so the same common product generates the divisor locally also at nearby points. This gives the real line bundle and section represented by \(g\). These local facts are also derived in [the archived divisor proof](./frequency-divisor-exclusion.md).

The hypothesis on \(H^1(B;\mathbb Z/2)\) trivializes the underlying real line bundle. Choose a continuous orientation. At any real zero of the section, let \(P\) be the first nonzero homogeneous term of a local representative. The leading Taylor polynomial \(H\) of \(v\) there is a nonzero real homogeneous harmonic polynomial and \(H=PQ\) for a nonzero real homogeneous \(Q\). Since \(\deg Q<\deg H\), harmonic orthogonality gives
\[
      \int_{S^2}P Q^2\,d\omega=\int_{S^2}H Q\,d\omega=0 .
\]
Thus \(P\) changes sign, so a section zero would produce nonempty open positive and negative sets in the chosen global orientation. Take one connected component \(V_+\) and \(V_-\) of each sign. On either component both eigenfunctions vanish continuously at every boundary point, by the common divisor on interior boundaries and the original Dirichlet condition on \(\partial B\). Clipping a real eigenfunction at levels \(\pm\epsilon\) gives compactly supported \(H^1\) truncations on the chosen component. Interior approximation shows that the restrictions belong to \(H^1_0(V_\pm)\). The truncations converge in \(H^1\) since the gradient vanishes almost everywhere on a zero level set. The restrictions are still linearly independent by unique continuation in \(B\).

Therefore on each of the two connected bounded open sets, \(\Lambda\) is an eigenvalue of multiplicity at least two, and the simple first eigenvalue is strictly below \(\Lambda\). The two disjointly supported ground states extend to \(H^1_0(B)\). Their two-dimensional span has maximum Rayleigh quotient strictly below \(\Lambda=\lambda_2(B)\), a contradiction. The common divisor has **no real zeros** in \(B\). The real simultaneous zero set \(Z=\{v=w=0\}\) in \(B\) has local real dimension at most one, since a real analytic stratum of dimension two would complexify to a two-dimensional common germ of the complexified functions. Each compact portion of \(Z\) has Newtonian capacity zero. It is covered by countably many compact regular analytic curve pieces and points. A finite smooth arc in three dimensions has zero capacity by a logarithmic cutoff in its distance tube.

## A fixed analytic wall controls concentration up to its boundary

Let \(U_j=U_B(k_j,d_j)\), \(U_*=U_B(k_*,d_*)\). The fixed exterior solution for smooth incident data is continuous in \(k>0,d\) in local norms up to the wall. For instance the truncated outgoing Dirichlet problem on a fixed large ball is Fredholm and uniquely solvable, with coefficients, outer radiation condition and incident load depending continuously on the parameters. The inverse remains bounded and ordinary fixed-wall elliptic estimates give convergence on compact exterior charts.

The exterior fields have analytic continuations into a **common** collar of \(\partial B\), converging there in \(C^1\) on every sufficiently small closed chart. Uniformity can be seen without differentiating in the scattering parameters. On the exterior chart times a real interval, each
\[
                   V_j(x,s)=e^{k_j s} U_j(x)
\]
is harmonic in \((x,s)\in\mathbb R^4\), with zero Dirichlet data on the fixed analytic wall \(\partial B\times(-1,1)\). Their larger-chart \(H^1\) norms are uniformly bounded. Fixed-chart analytic elliptic boundary estimates bound all smaller-chart derivatives by \(C^{m+1}m!\) in total order \(m\), uniformly in \(j\), using a fixed additional Sobolev order to pass to pointwise derivatives. Analytic boundary flattening and Taylor expansion now give a complex neighborhood of each smaller wall chart with uniform bounds on a further shrinking. Compactness of the fixed wall gives a common collar, and the local continuations coincide on overlaps from their exterior values. Normal families and convergence on the physical exterior identify every subsequential limit with the extension of \(U_*\). Restrict at \(s=0\) and shrink once more for \(C^1\) convergence. [Costabel, Dauge and Nicaise, Part I, §2.7](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.html)

Let \(q_*=\partial_\nu U_*|_{\partial B}\). Its complex zero set \(N\) on the real wall is compact and has Newtonian capacity zero. Indeed \(q_*\) is real analytic in the two real wall coordinates, and cannot vanish on a wall patch, since zero Cauchy data imply the field vanishes identically in the exterior, contradicting the prescribed plane. Some real quadrature of \(q_*\) is a nontrivial real analytic function on the connected wall. Its zero set covers \(N\) and has real dimension at most one.

For each \(y\in\partial B\setminus N\), some fixed real quadrature of \(q_*(y)\) is strictly positive after choosing the phase. By the \(C^1\) convergence and continuity, the derivative of this quadrature along the real wall-normal coordinate retains a positive lower bound throughout a signed normal chart about \(y\), for all large \(j\). Integrating from the zero outer value shows the analytically continued \(U_j\) is nonzero along all inward normal segments of this chart at positive depth. If \(\bar A_j\) met this smaller normal tube, take the first contact from its outer wall base along the corresponding inward normal. The segment preceding contact is in \(G_{A_j}\). Continuation from the exterior identifies the actual field of \(A_j\) with the known continued \(U_j\) along the segment. Its continuous inner wall trace would be both zero and the indicated nonzero value. We have proved that every \(y\in\partial B\setminus N\) has a neighborhood avoiding \(\bar A_j\) for all sufficiently large \(j\).

## Collapse of the inner capacity contradicts its measured response

Given \(\epsilon>0\), cover \(N\) by an open set \(O\) of Newtonian capacity \(<\epsilon\). A finite union \(V\) of the preceding neighborhoods covers \(\partial B\setminus O\) and misses \(\bar A_j\) for all large \(j\). The remaining compact \(K=\bar B\setminus(O\cup V)\) lies strictly inside \(B\). Cover \(Z\cap K\) by an open set \(O'\) of capacity \(<\epsilon\), and put \(L=K\setminus O'\). If \(L\) is nonempty, \(a=\min_L(|v|+|w|)>0\). Each competitor obeys
\[
   \operatorname{cap}_N(\bar A_j\cap L)
     \ \le\ C a^{-2}\bigl(
        \|v_j-v\|_{H^1_0(B)}^2+\|w_j-w\|_{H^1_0(B)}^2\bigr).
\]
Indeed \(2(|v_j-v|+|w_j-w|)/a\), extended by zero, is at least two on the compact set in question. The fields are continuous there, so clipping at one supplies a capacitary test equal to one in a neighborhood. Smooth approximation gives the same capacity bound. Alternatively use the quasi-continuous characterization. By (1) and subadditivity the full capacities have limsup at most \(2\epsilon\). Thus \(\operatorname{cap}_N(\bar A_j)\to0\).

Here this gives a short independent physical contradiction. Choose a ball \(T\) strictly containing \(\bar B\) for which \(\Lambda\) is not a Dirichlet eigenvalue. Such radii exist by scaling. For each fixed index the Dirichlet eigenvalues of \(T\setminus\bar A_j\) converge to those of \(T\). The lower bound is domain monotonicity. For the upper bound take cutoffs \(0\le\chi_j\le1\) equal to one near \(\bar A_j\) with \(\|\nabla\chi_j\|_2\to0\) in all space. Their \(L^2(T)\) norms tend to zero by the Sobolev inequality. Multiplying each of finitely many smooth \(T\)-eigenfunctions by \(1-\chi_j\) approximates them in \(H^1_0(T)\) and gives admissible tests on the perforated balls. Min–max proves convergence. Monotonicity also bounds all sufficiently high perforated eigenvalues away from \(\Lambda\), so the Dirichlet inverses at \(k_j^2\) on the perforated balls have uniformly bounded \(L^2\) norm.

The physical \(A_j\)-fields coincide with \(U_j\) on a fixed annulus about \(\partial T\). With a fixed smooth cutoff on the exterior of \(B\), lift these outer traces by \(\beta U_j\), equal to \(U_j\) near \(\partial T\) and zero near \(\bar B\). The lift and its Helmholtz residual have uniformly bounded \(H^1\), respectively \(L^2\), norms. Subtract the lift on \(T\setminus\bar A_j\). The uniform Dirichlet inverse just proved bounds the resulting homogeneous-boundary fields in \(L^2\), and testing their equations bounds their gradients. Extension by zero through \(\bar A_j\) gives a bounded \(H^1(T)\) sequence of physical total fields. Pass to a weak \(H^1\) limit. For any compactly supported smooth test \(\psi\) in \(T\), \((1-\chi_j)\psi\to\psi\) strongly in \(H^1\), so the limit solves \((\Delta+\Lambda)U=0\) in all of \(T\). On the fixed outer annulus it agrees with \(U_*\). Glue it there to \(U_*\) outside \(T\). The difference of this entire solution from \(e^{ik_*d_*\cdot x}\) is outgoing and therefore zero. This would give \(U_*=e^{ik_*d_*\cdot x}\) throughout \(G_B\) by unique continuation, contradicting its Dirichlet wall. This proves the stated interval.

## A fixed nonspherical example with repeated second eigenvalue

Consider the single analytic convex body
\[
 B=\{\,|x|^2+x_1^4+x_2^4+x_3^4<1\,\}.
\]
It has no axis of revolution. Its radial function on \(S^2\) assumes its minimum precisely at the six signed coordinate axes, and the origin is its volume centroid. Any continuous rotational symmetry would fix the centroid and permute these six extremizers continuously, hence would fix them all and be the identity.

To verify the repeated eigenvalue, consider \(B_t=\{|x|^2+t\sum x_i^4<1\}\) for \(0\le t\le1\). Its smallest and largest radii \(r_t,R_t\) satisfy
\[
 \frac{R_t}{r_t}
 =\left(\frac{1+\sqrt{1+4t}}{1+\sqrt{1+4t/3}}\right)^{1/2}
 \le\left(\frac{1+\sqrt5}{1+\sqrt{7/3}}\right)^{1/2}<\frac76.
\]
The ratio is increasing, since \(\partial_t\log(1+\sqrt{1+4ta})=(1-1/\sqrt{1+4ta})/(2t)\) increases with \(a\). For the unit three-ball the first radial wave number is \(\pi\), the next cluster has multiplicity three at the first zero \(b_1\) of the spherical \(j_1\), and the next wave number \(b_2\) exceeds \(7\pi/4\). Indeed \(4\pi/3<b_1<3\pi/2\) follows from \(\tan b_1=b_1\). The first \(j_2\) zero exceeds \(7\pi/4\) since its numerator \((3-x^2)\sin x-3x\cos x\) is positive at \(7\pi/4\), and the second \(j_2\) zero lies beyond \(2\pi\) by interlacing with \(j_1\). The second radial \(j_0\) zero is \(2\pi\), and higher orders have increasing first zeros. Thus \(R_t/r_t<\min(b_1/\pi,b_2/b_1)\). Comparison with the two concentric bounding balls separates indices \(2,3,4\) from the ground state and the fifth eigenvalue for every \(t\). [DLMF, Bessel zero interlacing, §10.21](https://dlmf.nist.gov/10.21)

The three-dimensional spectral cluster carries a representation of the fixed group of signed coordinate permutations. Along \(t\) it remains equivalent to the representation at the ball. For clarity, a smooth group-equivariant diffeomorphism from the ball to \(B_t\) can be made radial in a boundary collar and chosen as the identity near the origin, varying continuously locally along the path. Under the resulting unitary change of variables the cluster projections are norm-continuous by the isolated spectral gap and continuous elliptic forms. For nearby \(t\), one orthogonal projection restricts to an invertible group intertwiner from the other range. At the ball this is the standard real three-dimensional representation. Invariance under the individual coordinate sign flips and the permutations forces every nonzero invariant subspace to contain all three coordinate directions. An eigenvalue splitting within the cluster would give a proper invariant eigenspace. Thus \(\lambda_2(B)=\lambda_3(B)=\lambda_4(B)\) for the displayed fixed body. The theorem supplies a strict interval above this repeated eigenvalue against all inner competitors. Its size has not been computed.
