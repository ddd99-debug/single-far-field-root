# Uniformly sparse radial bands of common zero surfaces over clear nonaxial lines

## Statement

Fix \(k>0,\ |d|=1,\ p(X)=e^{ikd\cdot X}\). The scattering problem has a nonempty bounded path connected open material \(A\), connected compact embedded one-sided smooth complete wall, connected full exterior, zero Dirichlet total \(U=p+s_{\rm out}\) on the wall, and outgoing correction with expansion \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Topology is unrestricted. The result concerns both physical signs \(U_+=U,\ U_-=\bar U\), with holomorphic continuation of the latter from real points. Use
\[
                   A_\pm=e^{\pm ikd\cdot X}-U_\pm .
\]
In continuation the squared distances for the two signs use the same determination, continued from the real exterior. The local assertions hold on either available kernel lift separately and on their union. All complex spatial dot products are bilinear.

Use a bounded real center \(Y\), real orthonormal \(n,v,e\), and
\[
 B=(n-iv)/2,\quad w(u)=n+iv+u e-u^2 B/2,\quad
 X=Y+s w(u)+a B,\qquad q=(a,u),\quad \alpha=d\cdot w(u).
\]
The two complex parameters \(q\) describe the oriented real line \(w(u)\cdot(y-Y)=a\). Work locally where \(\alpha\ne0\) and this line misses the wall. In particular the assertion includes trapped components of line space. For either \(\sigma=1,-1\) take the radial coordinate
\[
                 t=\sqrt{\sigma\alpha s},\qquad \Re t>0 .
\]
We consider points at large \(|s|\) on the **common hypersurfaces** of both totals over the open parameter chart. Equivalently take their common zero divisor with minimum vanishing multiplicities. One can reduce the multiplicities. On each fiber count the orders of this divisor restricted to the fiber, without adding accidental coincidences of higher codimension in the ambient space.

For every compact parameter subset \(K\) in such charts, the following hold.

1. In a neighborhood of the indicated positive radial end, \(|\Im t|\le C_K\) on the common divisor. The two choices of \(\sigma\) cover all sufficiently high common points by such strips.
2. The number of integers \(m\in [R,2R]\) for which the band
\[
                      m\le\Re t\le m+1
\]
contains even one such point over **any** \(q\in K\), within the strip, is \(o(R)\) as \(R\to\infty\). The other determination and both signs of the end may be included at the same time. In particular there are arbitrarily long entirely empty runs of bands simultaneously over \(K\).
3. At any \(q=q_R\in K\) the counts with \(R\le\Re t\le2R\) are \(O(R)\), including multiplicities. Put mass \(1/R\) per count at \((\Re t)/R\). Every weak subsequential limit of these measures is singular with respect to length and has no atoms. In particular a band of width \(o(R)\) in this range contains \(o(R)\) counts uniformly over individual fibers.

Consequently high common returns, if present, can be separated into finite proper families over each relatively compact open base polydisk in the chart. One can take separating radial cuts with gaps between successive cuts \(o(R)\) at height \(R\), the cuts themselves surrounded by empty intervals of width tending to infinity. This produces no uniform bound on the degrees of the families. The assertions permit sparse infinite returns. There is no assertion that any two real walls force returns over these lines, nor that there are no returns or no second wall.

## Proof

### The scaled equation

It suffices to work over a sufficiently small fixed base polydisk with closure in a larger one. Write \(z=\alpha s/R^2\) and use fixed small rectangles in \(z\) about compact intervals of the nonzero real axis. They can be enlarged slightly without meeting zero. The notation \(A_\pm\) will also denote the pullbacks, with index \(R\) implicit.

Green's formula applied to the zero extension gives the outgoing conormal single layer for \(A_+\), with kernel \(e^{ikr_y}/(4\pi r_y)\), conormal pointing into the fluid and \(r_y^2=(X-y)^2\). Conjugation gives the other sign with conjugated density. The leading term of \(r_y^2\) is \(2s(a-w(u)\cdot(y-Y))\) with bounded remainder. It is uniformly separated from zero after division by \(s\). If there is a continuous leading root on the wall at the center, it extends on a small base disk by the near-one square root, and the same construction gives the actual distances using a square root of \(s\). Otherwise no such marked points are available locally at high radius. The connected wall gives just two choices. This proves on each of our product neighborhoods
\[
                      |A_\pm|\le e^{C R}.
\]
At common zeros \(A_\pm=e^{\pm ikd\cdot X}\), so \(|\Im(\alpha s)|\le C\sqrt{|s|}\) for large \(|s|\) without initially restricting the argument. This proves part 1 and confines the scaled common divisor to \(|\Im z|\le C/R\) in the rectangles. In particular it has no entire radial fiber. The zero divisor of
\[
                         H=A_+A_- -1
\]
contains the common divisor with its indicated multiplicities whenever \(H\) is not identically zero. This follows by substitution of \(A_\pm=e^{\pm ikd\cdot X}-U_\pm\).

The spatial metric is \(2\,ds\,da+s^2du^2\) by direct differentiation. Thus for either correction, on each scaled chart,
\[
 2\alpha A_{za}+\frac{\alpha}{z} A_a+
 \frac{\alpha^2}{R^2 z^2}D^2 A+k^2R^2 A=0,\qquad
 D=\partial_u+\frac{\alpha'}{\alpha}z\partial_z.                       \tag{1}
\]
Here \(D\) differentiates at fixed \(s,a\). In particular the coefficient of \(A_a\) is present even though the leading product calculation below does not need it.

### Excluding cancellation on an open set

It is impossible, on any fixed smaller open product along a sequence, that
\[
                              |H|\le e^{-\delta R},\qquad\delta>0.      \tag{2}
\]
In fact both factors would be nonzero and bounded in modulus between \(e^{-C'R}\) and \(e^{C'R}\). On a smaller simply connected product take \(l_R=R^{-1}\log A_+\), choosing bounded imaginary part at an interior point. By the holomorphic real-part estimate on disks these functions are locally bounded. A subsequence converges holomorphically to \(l\). The other scaled log is \(-l_R+O(e^{-\delta R}/R)\) with all fixed derivatives on smaller sets by taking the small logarithm of \(1+H\). Divide (1) by its solution. Taking the sum divided by \(2R^2\) and the difference divided by \(2R\) gives
\[
                 2\alpha l_z l_a+k^2=0,\qquad
                         2l_{za}+l_a/z=0 .
\]
For fixed \(u\), \(l=C(a)/\sqrt z+E(z)\) locally. Hence
\[
                \alpha C'(a)(2E'(z)/\sqrt z-C(a)/z^2)=-k^2 .
\]
Divide by \(C'(a)\ne0\) and subtract at two different \(z\)'s with different squares. This forces \(C(a)\) constant, impossible. This argument rules out identically zero \(H\) for arbitrarily large \(R\) as well.

### Limits of logarithms and their first derivatives

We detail the regularity needed for taking limits on a real radial slice. We use ordinary subharmonic and plurisubharmonic compactness and the planar logarithmic potential representation, as in D.-V. Vu, [An introduction to pluripotential theory](https://www.mi.uni-koeln.de/~vuviet/Vu_lectures.chapter1-3.pdf), Sections 1.5–1.6 and 2.4. The derivative and slice arguments used here are given below.

Take an arbitrary sequence \(R\to\infty\). Pass to subsequences for the upper bounded plurisubharmonic functions
\[
       m_{\pm,R}=R^{-1}\log|A_\pm|,\qquad M_R=R^{-1}\log|H| .
\]
On connected charts each either tends to \(-\infty\) locally uniformly above or converges in local \(L^1\) to a plurisubharmonic function. If the first alternative holds for a correction there are no common zeros on smaller charts for large \(R\), by the other correction's bound. For \(H\) this alternative is excluded by (2). Write the limits \(m_\pm,M\). We have
\[
                   M=\max(0,m_++m_-).                                 \tag{3}
\]
Indeed \(M\ge0\) everywhere. A strictly negative value would give a strictly negative bound on a neighborhood by upper semicontinuity, hence (2) on a smaller one by the submean inequality and \(L^1\) convergence. The upper bound in (3) holds almost everywhere by the triangle inequality and subsequential pointwise convergence. At positive sums equality holds directly. Plurisubharmonic representatives agreeing almost everywhere agree everywhere.

For any one of the three convergent sequences the first real derivatives converge in local \(L^1\). Here and below derivatives of the logarithms are weak derivatives, equal to the classical ones almost everywhere. To see the convergence, on an inner ball decompose by cutting off the positive Laplacian measure on a slightly larger ball and convolving it with the fundamental solution, leaving a harmonic term. The measures have uniformly bounded local masses by distributional convergence. Both the fundamental solution and its first derivatives are locally integrable, and the convolutions converge in \(L^1\) on smaller balls by approximation of the kernels by continuous kernels. The harmonic remainders converge with derivatives by interior estimates. This argument applies also to a single variable.

For \(A=A_\pm\) the classical second derivatives of the local holomorphic logarithm divided by \(R^2\) tend to zero in measure on compact subcharts. Here are details to avoid any inference from a distributional second derivative at zeros. Slice by complex lines in any fixed coordinate direction, or a sum of two such directions, on smaller product charts in linear coordinates. In the one-dimensional decomposition of \(R^{-1}\log|A|\) each zero of order \(j\) contributes \((j/R)\log|\zeta-\zeta_i|\). On an inner disk the integrated mass of these atoms on an enlarged disk is bounded after integrating over the other variables, by testing the positive slice Laplacian against a cutoff and using the \(L^1\) bound. Identically zero slices are negligible by that same bound. With a cutoff on the enlarged disk equal to one on an intermediate disk, the harmonic remainder has bounded integrated interior second derivatives by the integrated \(L^1\) bound and the log kernel. Omit disks of radius \(R^{-2}\) about all the included zeros, losing integrated area \(O(R^{-3})\). The classical second derivatives of each log kernel integrate in absolute value to \(O(1+\log R)\) on what remains. Thus the second derivatives of the scaled log modulus divided by one further \(R\) tend to zero in measure. The Cauchy–Riemann identities and polarization give the assertion for the holomorphic logarithm.

Write \(g_\pm=2\partial_a m_\pm,\ b_\pm=2\partial_z m_\pm\), with Wirtinger derivatives. Substitution of the logarithmic derivatives into (1), after division by \(R^2 A\), now gives almost everywhere
\[
                        2\alpha g_\pm b_\pm=-k^2 .                    \tag{4}
\]
In fact the scaled holomorphic first derivatives are twice the Wirtinger derivatives of the scaled log moduli and converge in measure. Their products converge in measure as well. The terms from \(D^2\) have an extra \(R^{-2}\), with locally bounded coefficients. No eikonal relation on a preassigned exceptional slice has been assumed.

### Normal derivatives across the real radial line

Write \(z=x+iy\), with \(x,y\) real. We work on smaller compact rectangles and base polydisks, with conclusions understood locally. We give the trace facts for \(m\) equal to any of \(m_\pm,M\). For almost every \(q\) its \(z\)-slice is subharmonic with Riesz measure
\[
                \mu_q=(2\pi)^{-1}\Delta_z m(\cdot,q).
\]
The mass on an inner rectangle is integrable in \(q\), by the same cutoff argument. Locally the slice is a harmonic function plus the potential
\[
                     \int \log|z-\zeta|\,d\mu_q(\zeta)                \tag{5}
\]
with measure restricted by a larger cutoff, equal to one around the rectangle. The sup norms of the harmonic terms and of their first derivatives on smaller rectangles are integrable in \(q\), by the interior estimate. Thus \(m(x+iy,q)\to m(x,q)\) in local \(L^1(dx\,dq)\) as \(y\to0\). Indeed for each pole the convergence in \(L^1(dx)\) follows by splitting off a small interval about its real part, on which the absolute log integrals are uniformly small. These integrals on the full interval are uniformly bounded for poles in a compact set. This also gives local integrability of the real trace.

On these slices \(2\partial_a m(x+iy,q)\) converges in measure in \((x,q)\) to the tangential weak derivative of the real trace, along heights of full measure as \(y\to0\). To see this, take any such sequence of heights and pass to a further subsequence with local \(L^1\) convergence in \(a\) for almost every \((x,u)\). The restrictions in \(a\) are subharmonic, including the limiting one, for almost all these parameters, by plurisubharmonicity and integrability. The one-variable first derivative argument above gives \(L^1\) convergence in \(a\) on inner disks for these parameters. Integrating the measures of the exceptional sets gives convergence in measure on the product. The subsequence criterion proves the claim. We take good heights also for Fubini's theorem for all the identities and representatives being used, including both \(y\) and \(-y\).

For the derivatives \(2\partial_z m(x+iy,q)\) we need two facts.

* They are bounded in measure uniformly as \(y\to0\) through good heights.
* If their imaginary parts have difference tending to zero in measure between heights \(y,-y\) for \(y\downarrow0\), then for almost every \(q\) the restriction of \(\mu_q\) to the real interval is singular with respect to length.

Here are proofs. The derivative of the potential (5) in this convention is the integral of \(1/(z-\zeta)\) almost everywhere. The imaginary part has uniformly bounded \(L^1(dx)\) by the Poisson kernel and integration of the mass. For the real part we include a weak estimate. At fixed good height and parameter replace the denominator by
\[
                    x-\Re\zeta+i|y-\Im\zeta|.
\]
This preserves the real part. There is no mass at \(\Im\zeta=y\) for almost every such slice, and the integrals of the absolute original kernels are locally finite for almost every \(x\) by Fubini with the height variable. Add \(i\epsilon,\ \epsilon>0\), to the denominator and write \(C_\epsilon(x)\) for the new integral against the cutoff measure of mass \(m_0\). This is the boundary value of a holomorphic function on the upper half-plane with nonpositive imaginary part. For \(L>0\),
\[
         \int_{\mathbb R}\log|1+i C_\epsilon(x)/L|\,dx=\pi m_0/L .
\]
Indeed the argument of the logarithm before taking the modulus has real part at least one, and its holomorphic log has expansion \(i m_0/(Lz)+O(|z|^{-2})\) at infinity. Integrate on a large upper semicircle closed by the real segment and take real parts. The integrand is nonnegative and at least \(\log\sqrt2\) where \(|\Re C_\epsilon|\ge L\). The bound passes to the limit by pointwise convergence almost everywhere and Fatou's lemma. Integrate in \(q\) to get the stated boundedness in measure.

For the second fact, the contribution of the off-real poles to the difference of imaginary parts tends to zero in local \(L^1(dx\,dq)\). For each such pole the two kernels approach the same integrable kernel, with \(L^1(dx)\) norms bounded by \(\pi\). The harmonic part has vanishing difference as well. The real poles contribute exactly
\[
              -2\pi\, (P_y*\mu_q^{\,0})(x),\qquad
                  P_y(x)=\frac{y}{\pi(x^2+y^2)}
\]
for \(y>0\), where \(\mu_q^{\,0}\) is the real part of the support in the sense of restriction of the positive cutoff measure to the real axis. By positivity this dominates in absolute value the Poisson convolution of its absolutely continuous part times \(2\pi\). If the difference tends to zero in measure, take a subsequence with almost everywhere convergence to zero and apply the approximate identity at Lebesgue points of the density for almost every \(q\). It follows that the density vanishes. This proves both facts.

Apply these observations first to \(m_\pm\). Let \(g_\pm^0\) be twice the tangential Wirtinger derivatives in \(a\) of their real traces. Equation (4), the tangential convergence and the boundedness in measure of the radial derivatives show
\[
        g_\pm^0\ne0\ \text{almost everywhere},\qquad
        b_\pm(x+iy,q)\ \longrightarrow\
                    -k^2/(2\alpha g_\pm^0)
                         \quad\text{in measure from both sides}.        \tag{6}
\]
Indeed on a positive-measure zero set of \(g_\pm^0\), the left product in (4) would converge to zero in measure.

Finally let \(h=m_++m_-\). By (3) and the weak derivative rule for the positive part,
\[
                   2\partial_z M=1_{\{h>0\}}(b_++b_-) \quad\text{a.e.}
\]
On the sets where the real trace of \(h\) is positive or negative this right side has matching limits in measure from the two sides by the already proved trace convergence. On its zero set \(g_+^0+g_-^0=0\) almost everywhere, since a Sobolev function has zero derivative almost everywhere on a fixed level. This is applied in \(a\) for almost every \((x,u)\), using the one-variable potential decomposition, or absolute continuity on almost every coordinate line. Therefore on that set the sum of the limits in (6) vanishes, which suffices regardless of the indicator. The second trace fact, now for \(M\), proves
\[
  \left.(2\pi)^{-1}\Delta_z M(\cdot,q)\right|_{\mathbb R}
         \ \text{is singular with respect to length for a.e. }q.      \tag{7}
\]
The slice measures are also atomless there. An atom in a log potential forces value \(-\infty\) at its point, whereas \(M\ge0\).

### The common divisor on the moving fibers

For clarity we pass from the almost-everywhere assertion to a simultaneous one. Averages of unrelated singular measures need not be singular. We will use positivity of traces of the common divisor in the base variables before averaging.

Denote by \(\nu_{R,q}\) the radial counting measure of the common divisor on a fiber, divided by \(R\), in the \(z\) variable. It is locally finite on our product. The associated measures \(d\nu_{R,q}\,dq\), with \(dq\) ordinary four-dimensional volume, are dominated on the product by
\[
                            (2\pi)^{-1}\Delta_z M_R .                  \tag{8}
\]
Indeed almost every fiber of \(H\) is not identically zero, and the one-variable log formula counts all its zeros, including the indicated divisor with at least its fiber orders. Fubini's theorem gives (8). The possible exceptional fibers of \(H\) do not affect this inequality of product measures.

We explain the traces used below. In a compact subrectangle take any nonnegative subharmonic radial test that vanishes near the rectangle boundary on the support of the common divisor. It suffices to have this vanishing near the two vertical edges in a fixed narrow strip about the real axis, since the divisor is inside \(|\Im z|\le C/R\). Then its fiber sum against \(\nu_{R,q}\) is plurisubharmonic for the continuous tests used below. Locally on the base, around the finitely many relevant radial zeros one uses disjoint small disks with root-free contours and the monic Weierstrass polynomials of the common divisor there. No extra terms enter from the edges by the vanishing condition. The unordered roots with multiplicities vary continuously, and on any complex base line the sum is subharmonic. Indeed away from the discrete branch values the roots are holomorphic with fixed multiplicities, separating persistent multiplicities by square-free factorization over the field of meromorphic functions on that line. Continuity gives the conclusion across the discrete set. This works also on exceptional base lines using the restricted monic polynomials. All tests below are positive parts of real parts of holomorphic functions. They can be applied on just the specified rectangle and summed there.

For a compact inner interval of the real axis there is such a test at least one on the interval and its shrinking strip, with fixed bound. Use a multiple of
\[
                \big(r^2-\Re((z-x_0)^2)\big)_+
\]
with real \(x_0\) and radius placing the two real ends strictly between the interval and the rectangle ends. The submean inequality on fixed base balls, (8) and local convergence of \(M_R\) bound \(\nu_{R,q}\) on smaller rectangles uniformly for **every** \(q\) in smaller compact base sets.

Along a further subsequence let \(d\nu_{R,q}\,dq\) converge vaguely to a measure \(\Lambda\) on smaller products. It is supported on the real radial line in the radial variable. By (8) it is dominated by the corresponding restriction of \((2\pi)^{-1}\Delta_z M\). The latter measure before restriction is precisely the integral of the slice measures against \(dq\), by the definition of the distributional derivative. Thus
\[
                        d\Lambda=d\nu_q(x)\,dq
\]
with \(\nu_q\) singular and atomless for almost every \(q\), by (7) and measure domination. One can take the Radon–Nikodym density of \(\Lambda\) against that dominating measure and multiply each slice by it.

Fix an inner open base ball \(B_1\) with compact closure in a larger ball \(B_2\), and an open real interval \(I\) compactly inside the rectangle. Write \(\lambda_i=\int_{B_i}\nu_q\,dq\) restricted to \(I\). We claim
\[
         \nu_q\le C\lambda_2\quad\text{on }I
                    \quad\text{for a.e. }q\in B_1 .                  \tag{9}
\]
In fact the same domination holds for every vague limit on \(I\) of the individual fibers with \(q_R\in\bar B_1\) along the selected subsequence. For any nonnegative continuous test compactly supported in \(I\), extend by zero over a slightly larger closed interval. Approximate uniformly there by real polynomials \(P\) made strictly negative at both ends by a small downward shift. Then \((\Re P(z))_+\) is an admissible subharmonic test on the associated rectangle for all sufficiently large \(R\). Its sum at any \(q\in\bar B_1\) is bounded by \(C\) times its integrated sum over \(B_2\), using the same fixed ball radius in the submean inequality for all tests. The integral converges to the corresponding integral of \(P_+\) against the base average, since the limit charges no base sphere, the tests vanish at the vertical edges near the support and the radial supports collapse to the real axis. Equivalently insert a fixed cutoff in the imaginary direction equal to one near zero. Passage to individual weak limits and then uniform approximation gives the individual assertion. Integrating the same inequality against continuous nonnegative base tests supported in \(B_1\) before passing to the limit gives (9), using a countable dense family of real interval tests. These arguments work on intervals slightly enlarged around any compact range of interest.

Now \(\lambda_1\) is singular and atomless. Indeed let \(N\) be a length-null carrier for the singular part of \(\lambda_2\). Off \(N\) almost every slice in \(B_1\) is absolutely continuous by (9), and is also singular. Thus it vanishes there, proving the assertion by integration. Atomlessness follows directly from the slices. Taking three successively nested balls in place of two shows that all individual limits for base points in the innermost ball are dominated by a fixed **singular atomless** middle average times a constant. Finitely many such balls suffice on a compact subset.

Local bounds and this domination prove part 3. In passing to \((\Re t)/R\) use the smooth change \(x=\sigma ((\Re t)/R)^2+O(R^{-2})\) in the strip, a diffeomorphism in the limit on intervals away from zero. The lack of atoms on slightly larger intervals handles the endpoints. A concentration of a positive normalized mass in intervals of length tending to zero would give an atom on taking subsequences.

### Simultaneously empty bands

Take a compact base subset inside the innermost ball. For each occupied integer band of part 2 select a point of its common divisor over this subset. The holomorphic radial coordinate \(t=R\sqrt{\sigma z}\) in our rectangle uses the positive real determination on the central interval. With \(t_m=m+1/2\), take the test
\[
                         W_m=\big(1-\Re((t-t_m)^2)\big)_+ .
\]
It is at least \(3/4\) at the selected point. On the divisor it is bounded by \(1+C^2\) and can be nonzero only for \(|\Re t-t_m|\le\sqrt{1+C^2}\), with \(C\) fixed for the larger ball. The test is used on a slightly enlarged radial range. By the same submean inequality, applied to this test for each \(R,m\), the integral of the **unnormalized** number of points in that enlarged band over the middle ball is bounded below by a positive constant independent of \(m,R\).

If the occupied integers are given mass \(1/R\) each at \(t_m/R\), their weak limits are absolutely continuous with density at most one by the mesh spacing. On the other hand these limits are dominated by a constant times the pushforward of the singular middle average by \(x\mapsto\sqrt{\sigma x}\). To see this, multiply the preceding band estimates by a nonnegative continuous test at \(t_m/R\), divide by \(R\), and sum. Each point of the divisor is counted at most a fixed number of times, and replacing the test value by its value at \((\Re t)/R\) costs \(o(1)\) by uniform continuity and the integrated mass bound. Vague convergence on a larger interval gives the domination. Thus every such limit is zero. Since the argument starts from any sequence, this proves part 2. Finite covers of the base and real interval and finite unions of markings or signs do not affect the conclusion.

Finally in the dyadic range \([R,2R]\), \(R=2^j\), let \(N_R=o(R)\) count occupied unit bands, using the compact closure of the proposed base polydisk. Choose integers \(l_R\to\infty\) so slowly that \(l_R(1+N_R)=o(R)\). Forbid the \(2l_R\)-neighborhoods of occupied bands and of the two endpoints. This removes total length \(o(R)\). Select, for instance, one cut in each unit interval left wholly available. Consecutive cuts, also across dyadic endpoints, have separations \(o(R)\), and have empty neighborhoods of radii tending to infinity. Between two cuts the projection of the common divisor in the strip is proper over the open base by the uniform confinement and those empty boundaries. It has finite fibers by isolated radial intersection. The local polynomial description above gives finite families, allowing branching. No passage to a single holomorphic root on a fixed disk has been used.
