# A moving-collar obstruction for fixed radial profiles

This author calculation addresses the prospect of iterating the local profile step on one actual material. The result is a restriction on the support and the permitted velocity library in one reference height chart. It permits arbitrary signed amplitudes, any speed of approach to the rim and arbitrarily many overlapping annuli. It is independent of the half-remainder condition of (C8). The primary hypothesis is that an exact limiting wall must agree with the starting wall on some collar. The analytic positive arm in the edge analysis supplies one concrete setting. Two constructions conditional on an exact wall show ways the restriction ceases to apply.

## M1. Statement for an actual trajectory

Fix one true envelope and the same pure plane wave, with one safe reference graph chart for buried heights, fixed genuine pressure and fixed coercive-imaginary symmetric auxiliary operator. Let \(s>0\) be a smooth transverse coordinate into the starting buried face and \(\theta\) a periodic edge coordinate on \(\Gamma\). All displacements below are **increments of reference height**. A prescribed function of a freshly reparametrized wall need not be of this form.

Assume that a smooth limiting exact match in the chart would have height zero on a possibly small full collar of the edge. For example, take the circular configuration of Theorem A in the CR analytic-edge proof, and suppose the initial full wall is real analytic in a neighborhood of the circle. That theorem, including its last section on the forced side, yields precisely the required agreement for a legal mirror match. The positive arm fixes the analytic germ at the circle and the initial buried germ is its real analytic continuation. The use of that theorem in this example requires its full edge hypotheses. Mere agreement with a finite jet would not give this conclusion. The statements below also apply directly whenever the collar agreement is known by other means.

Suppose the actual error is positive at every finite state and tends to zero. Suppose the successive reference graphs have a smooth limit inside the safe chart, with the full one-room hypotheses retained and convergence at least in \(C^1\). By continuity of the exact variational inverse the limit has objective zero, hence is a physical match by the two-way equivalence. In particular its height vanishes near the seam by the above assumption. Take a proposed tail of the trajectory with increments
\[
          u_n(s,\theta)=a_n(\theta)P(s/r_n),\qquad r_n\to0,             \tag{M1}
\]
where \(P\ne0\) is a fixed real \(C_c^\infty(0,\infty)\) profile. No fixed angular shape or sign is imposed on the smooth real amplitudes \(a_n\). Suppose
\[
                \sum_n r_n^{-m}\|a_n\|_\infty<\infty
                           \quad\text{for every integer }m\ge0 .        \tag{M2}
\]
This follows from the all-order summable cost condition of CR because \(\partial_s^m u_n=r_n^{-m}a_n P^{(m)}(s/r_n)\), and no derivative of a nonzero compactly supported smooth profile is identically zero. Finitely many earlier arbitrary compactly supported increments off the seam are allowed.

Then for every sufficiently small **distinct** radius \(r\) used on this tail,
\[
                         \sum_{n:r_n=r}a_n(\theta)=0
                               \quad\text{for all }\theta .             \tag{M3}
\]
In particular a nonzero increment at each step with all late radii distinct is impossible. If repeated occurrences of each late radius are consecutive, strict objective decrease at every step is again impossible. The whole block would return to its starting graph, with exactly the same envelope, impedance, experiment and objective. Nonmonotone revisiting of a radius at separated times is a real exception.

There is a second version with finitely many jointly specified profiles \(P_j(s,\theta)\), compactly supported in \(a<s<b\), \(0<a<b<\infty\). Use
\[
            u_n(s,\theta)=\sum_{j=1}^N a_{nj}P_j(s/r_n,\theta)          \tag{M4}
\]
with real scalar amplitudes. Suppose there are \(N\) fixed continuous linear readings \(L_k\) on continuous functions of the angular variable, complexified by linearity, such that the determinant of the matrix
\[
           B_{kj}(z)=\int_{\mathbb R}e^{zx}
                           L_k\!\big(P_j(e^{-x},\cdot)\big)\,dx
\]
is not identically zero as an entire function of \(z\). Then the same conclusion holds separately for every coefficient in (M4), with (M2) for each \(a_{nj}\). In particular this covers a single fixed nonzero signed profile in both variables. Under the determinant hypothesis, summable all-order motion costs again imply the required coefficient condition. Indeed the profiles are linearly independent, as are their \(m\)-th transverse derivatives, since a linear combination annihilated by \(m\) derivatives would be a compactly supported polynomial in that variable. The finite-dimensional sup norm of these combinations controls each scalar coefficient. Apply this to \(r_n^m\partial_s^m u_n\) in the rescaled variable.

For either version one can also verify (M2) directly from a uniform cost per dyadic level if \(r_n=\tau_n^{o(1)}\), \(\tau_n=\sqrt{\Phi_n}\to0\). For example assume, on each level \(2^{-l-1}<\tau_n\le2^{-l}\), that \(\sum r_n^p\|u_n\|_{C^1}\le C 2^{-l}\) for some fixed \(p\ge0\). The amplitude norm is bounded by \(Cr_n\|u_n\|_{C^1}\). On each sufficiently late level the remaining factor \(r_n^{1-p-m}\) is at most \(2^{l/2}\) for any fixed \(m\). Summing proves (M2). This check does not by itself guarantee that the limit stays in the chart.

## M2. A division argument with no separation between scales

We prove the elementary analytic fact needed here. Let \(b_n\in\mathbb C,\ x_n\to+\infty\) satisfy \(\sum_n|b_n|e^{m x_n}<\infty\) for all integers \(m\ge0\). Then
\[
                      M(z)=\sum_n b_n e^{z x_n}
\]
converges normally on compact sets. Suppose \(D(z)M(z)=F(z)\) with \(D,F\) entire, \(D\not\equiv0\), and both bounded by \(K e^{K|z|}\). We claim all sufficiently large atoms have zero total coefficient.

First, \(M\) also has an exponential bound. Divide out any common zero at zero due to \(D\) by replacing \(D,F\) with \(D/z^l,F/z^l\), where \(l\) is the order of \(D\) at zero. These retain exponential bounds, and the new denominator has nonzero value there. On a circle of radius \(R\ge1\) use
\[
 \log^+|M|\le\log^+|F|+\log^-|D|,\qquad
                    \log^-|D|=\log^+|D|-\log|D|.
\]
The normalized integral of the last logarithm is bounded below by \(\log|D(0)|\) by subharmonicity. Zeros on a circle cause only integrable logarithmic singularities, or one may take nearby radii. Hence the circle average of \(\log^+|M|\) is bounded by \(K'(1+R)\). Applying the disk Poisson majorant to this subharmonic function on a circle with \(2|z|+1\le R\le2|z|+2\) gives \(|M(z)|\le K''e^{K''|z|}\), since the Poisson kernel inside the half-radius is bounded by three times the normalized average kernel. For a family of numerators with common exponential bounds and a single fixed denominator, the constants are uniform. After division by \(z^l\) this follows on the unit disk by the maximum principle.

To recover an atom at \(x_0\), for \(\epsilon>0\) write
\[
 \sum_n b_n e^{-(x_n-x_0)^2/(4\epsilon)}
       =\sqrt{\epsilon/\pi}\int_{\mathbb R}
                   e^{-\epsilon t^2-it x_0}M(it)\,dt .
\]
The identity follows by the elementary Gaussian Fourier integral and absolute summability. Shift to \(t-iR\) for \(R>0\). The vertical edges disappear by the exponential bound just proved and Gaussian decay for fixed \(\epsilon,R\). With \(|M(z)|\le C e^{K|z|}\), the modulus of the shifted integral including its prefactor is at most
\[
              2C\exp\big(-R(x_0-K)+\epsilon R^2+K^2/(4\epsilon)\big),
\]
by completing the square separately on both half-lines. For \(x_0>2K\) take \(R=(x_0-K)/(2\epsilon)\). The bound tends to zero as \(\epsilon\downarrow0\). On the left dominated convergence gives exactly the grouped atom coefficient. This proves the claim.

## M3. Application to the moving heights

Discard a finite prefix so that all supports of the remaining terms lie in the coordinate collar. Put \(x=-\log s\), \(x_n=-\log r_n\), and extend each of the profiles by zero outside its support. The tail sum of the increments vanishes for small \(s\) since the limiting height vanishes there and the finite prefix was supported off the edge. It also vanishes for \(s\) above a fixed finite number since all supports obey the upper collar bound. In \(x\) it is therefore compactly supported, with a uniform bound over \(\theta\) by (M2). Its bilateral Laplace transform has an exponential bound uniform in \(\theta\).

For (M1) the transform is exactly
\[
         F(z,\theta)=
          \left(\int_{\mathbb R}e^{zx}P(e^{-x})\,dx\right)
                     \sum_n a_n(\theta)e^{z x_n}.
\]
Exchange of sum and integration follows from (M2) and the fixed compact support of \(P(e^{-x})\). The first factor is a nonzero entire function of exponential type, since otherwise all its polynomial moments would vanish and polynomial approximation would force \(P=0\). Use M2 with this common denominator. The cutoff \(x_0>2K\) in that argument is independent of \(\theta\), which proves (M3).

For (M4) apply the \(L_k\)'s before taking the transform. The resulting equation is \(F=B M\) with \(M_j=\sum_n a_{nj}e^{z x_n}\). Multiply by the cofactor transpose. Every component of the result is an entire numerator with an exponential bound, and the common denominator \(\det B\) has the same type of bound by finite products and sums. M2 again applies. This uses exact summation of heights in one reference chart. An unquantified first-order comparison between charts cannot replace that summation.

## M4. Two limits of this obstruction

The following sharpness tests **assume** one exact reference wall exists with \(G\ne0\) on an arc. In this section \(G\) is the actual linear pressure coefficient and we use the hypotheses of the physical profile and anchor proofs, including \(C=i\,\mathrm{Id}+J_c\) with \(J_c\) compact. The tests are conditional and provide no initial matching wall. We work in the graph chart of the hypothetical exact wall, using the transverse variable denoted \(y\) in (D1) in place of \(s\) in (M1).

Choose a fixed nonnegative smooth \(P(Y,\theta)\) supported in a compact subinterval of \(0<Y<\infty\) and in the indicated arc, with \(YG P\) nonzero. For a height \(A P(y/r,\theta)\) let \(A/r\to0\) while \(r\to0\). By (E3), (E5) and compactness of \(J_c\), the physical fixed objective satisfies
\[
              \Phi(A P(\cdot/r,\cdot))=
                   (4\|K_P\|^2+o(1)) A^2r^3 ,                         \tag{M5}
\]
where
\[
              K_P(x,\theta)=\frac{G(\theta)}{\pi}
                        \int_0^\infty\frac{xY}{x^2+Y^2}P(Y,\theta)dY .
\]
The sign of \(A\) is immaterial in (M5). We also use its version for linear combinations of a fixed finite number of such profiles with uniformly bounded real coefficients, in which the leading vector is the corresponding linear combination of \(K_P\)'s. Here \(o(1)\) is an additive error in the normalized objective. Indeed the first derivative is linear in the height and the upper derivative estimates of E3 use only scaled first-derivative bounds, without the nondegenerate lower bound in (E2). Equivalently the pulled forms for finitely many scaled directions have uniformly bounded first and second coefficient derivatives on a common small parameter ball, with support in the same \(O(r)\) tube. Applying the argument of E3 to the first and mixed second derivatives bounds the resulting trace derivatives by \(K r^{5/2}\). Thus after factoring the amplitude \(A/r\), Taylor expansion and (E5) give the asserted version also with the first derivative in a bounded coefficient parameter. For the assertion with a parameter derivative, the first derivative of the trace in a unit profile direction differs from its value at the base by \(O((|A|/r) r^{5/2})\) by the mixed second derivative bound.

**Two profiles with dependent angular transforms and strictly decreasing radii.** Fix \(0<\lambda<2^{-1/3}\). Write \(D_\rho P(Y,\theta)=P(Y/\rho,\theta)\). Use the two profiles
\[
                  P_1=D_\lambda P-P,\qquad P_2=D_{\sqrt\lambda}P .
\]
Their angular Mellin columns are scalar entire multiples of the same angular vector, so every determinant for two readings vanishes identically. Let
\[
       r_n=\lambda^n r_0,\qquad A_n=r_n e^{-1/r_n},\qquad
                    w_n=A_nP(y/r_n,\theta).
\]
From \(w_n\) take first the increment \(A_n P_1(y/r_n,\theta)\), reaching \(A_nP(y/r_{n+1},\theta)\). Then take \((A_{n+1}-A_n) P_2(y/(\sqrt\lambda r_n),\theta)\), reaching \(w_{n+1}\). The radii used are strictly decreasing, and all fixed-order height costs sum by the rapid decay of \(A_n\). From (M5) the two objective ratios tend to \(\lambda^3<1/2\) and zero respectively. Each step is strictly positive in error at its endpoint for sufficiently small fixed \(r_0\), by (M5).

In this two-profile example the objective also decreases along each linear segment for sufficiently small \(r_0\). For the first segment, the limiting trace response in its normalized units is proportional to
\[
                 (1-t)K_P+t K_{D_\lambda P},\qquad 0\le t\le1 .
\]
The two vectors at each \((x,\theta)\) are nonnegative multiples of the same \(G(\theta)\). Wherever the first vector is nonzero, the second has strictly smaller positive modulus. Indeed the kernel in the second integral, after changing variables, is \(\lambda^2 xY/(x^2+\lambda^2Y^2)\), strictly smaller than \(xY/(x^2+Y^2)\). The derivative of the squared norm is strictly negative even at \(t=1\), where that derivative is maximal. The uniform first derivative version of (M5) proves strict decrease for the actual segment. The second segment is a monotone amplitude reduction on a fixed scale, covered by (E3). Every state is a legal graph perturbation in the base chart and the limit is the initially assumed exact wall. Taking a reference chart with a different base surface may change the profile formulas. These tests use one chosen chart for all displacements.

**One fixed profile with separated revisits, in the discrete test.** Take \(r_n=\exp(-\sqrt{n+n_0})\), \(A_n=3^{-(n+n_0)}\) for a large integer \(n_0\). Write
\(w_n=(-1)^n A_nP(y/r_n,\theta)\).
From \(w_n\) add \(w_{n+1}\), then subtract \(w_n\). This gives the two states \(w_n+w_{n+1}\), \(w_{n+1}\) by single-profile moves. The radii used in the first and second steps are \(r_{n+1}\) and \(r_n\), so the order is not monotone. Each late radius is visited twice and its total coefficient is zero. All fixed-order costs sum.

Since \(r_{n+1}/r_n\to1\), on the \(r_n\) scale the profile of the intermediate height divided by \((-1)^n A_n\) converges smoothly to \(2P/3\) on a common compact support away from zero. The scaled upper trace derivative estimate of E3 applied to the difference of profiles makes its normalized contribution tend to zero. Hence (M5) gives ratios tending to \(4/9\) and \(1/4\) for the two moves. For sufficiently large fixed \(n_0\) these are strict discrete halvings with positive endpoint errors. There is no assertion of monotonicity throughout the second segment in this example. This shows the need to distinguish the consecutive-block hypothesis from arbitrary revisiting, even for an all-order summable sequence.

These tests do not evade the physical problem by a new source or a change of impedance. Their missing input is exactly the existence of the assumed reference wall. They demonstrate why the support obstruction for a prescribed dictionary cannot decide that existence.
