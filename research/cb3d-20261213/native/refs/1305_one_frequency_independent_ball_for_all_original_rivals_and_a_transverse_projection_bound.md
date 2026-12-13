# All single-plane rivals of a fixed smooth obstacle lie in one ball at every frequency

## Statement

Fix a nonempty bounded sound-soft material \(A\subset\mathbb R^3\) with connected material, compact connected smooth embedded one-sided complete wall \(\Gamma\) and connected own exterior. For each \(k>0,d\in S^2\) use just \(p(x)=e^{ikd\cdot x}\) and the full complex FF4 column with \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). Write \(\mathcal B_A(k,d)\) for all original obstacles giving this column, including \(A\). No topology, size, trapping condition, regularity bound or joint-fluid connectivity is imposed on the competitors beyond the original assumptions.

1. There is one finite ball \(H_A\), depending only on the fixed reference and the coordinate origin, that contains the closures of **every** member of **every** \(\mathcal B_A(k,d)\), for all \(k>0,d\in S^2\) at once. In particular the outer volume of the union, even over all experiments, is bounded by a constant of \(A\), and the number of realizers in each individual fiber is \(O_A((1+k)^3)\).

2. For \(k\ge1\), write \(q=\partial_\nu U_A(\cdot;k,d)\) for the actual conormal, \(K=\pi_d\bar A\) for the transverse planar projection, and \(\operatorname{fill}(L)\) for the compact planar set obtained by adjoining the bounded complementary components of a compact set \(L\). With constants \(C_A\ge 2\) depending only on \(A\), put
\[
 \rho_A(k,d)=C_A\left(\frac{\log(C_A(1+\|q\|_{L^\infty(\Gamma)}))}{k}\right)^{1/3}.
\]
For every \(B\in\mathcal B_A(k,d)\), even when it crosses the reference,
\[
           \pi_d\bar B\ \subset\ \operatorname{fill}\bigl(\{b:\operatorname{dist}(b,K)\le\rho_A(k,d)\}\bigr). \tag{1}
\]
In particular \((h_B(n)-h_A(n))_+\le\rho_A(k,d)\) for every unit \(n\perp d\), where \(h_D(n)=\sup_{x\in\bar D}x\cdot n\). A transverse protrusion by \(\delta>0\) requires \(C_A(1+\|q\|_\infty)\ge \exp(c_A k\delta^3)\) on the **smaller-in-that-direction fixed reference**. The field, resonant energy and curvature of the protruding obstacle are unrestricted.

For every \(\epsilon>0\) there is a measurable exceptional set \(J_{A,\epsilon}\subset[1,\infty)\) of length at most \(\epsilon\), independent of \(d\) and \(B\), outside which the radius in (1) can be taken to be \(C_{A,\epsilon}(\log(2+k)/k)^{1/3}\). The same rate holds without exclusions along any family where the physical conormal grows at most polynomially, with the constants depending on that bound. Along a sequence \(k_j\to\infty,\ d_j\to d_0\) with \(\log(2+\|q_j\|_\infty)=o(k_j)\), every Hausdorff limit \(L\) of the compact material closures of matched \(B_j\) satisfies
\[
                        \pi_{d_0} L\ \subset\ \operatorname{fill}(\pi_{d_0}\bar A).
\]
Such subsequential limits exist by part 1. Filling is retained for a general nonconvex projection.

## Proof

**The established contact input.** For completeness the packet includes the oblique signed-contact proof, the longitudinal source-cone proof and the full exterior-circle projection argument. For a unit normal \(n\) of a support gap \(g=h_B(n)-h_A(n)>0\), choose any \(e\perp n\) with \(\alpha=|d\cdot e|>0\), and start above the midpoint of the gap. The oblique theorem produces \(z=x+it e\), with \(x\cdot n>h_A(n)+g/2\), and a real source point \(y_*\in\Gamma\) satisfying
\[
 (x-y_*)\cdot e=0,\qquad |x-y_*|=T,\qquad T=|t|>g/2 .
\]
There is a single limiting family \(r_y^2=Q_y(z)=(z-y)\cdot(z-y)\) on the complement of the contact circle in \(\Gamma\), with both equations
\[
 4\pi p(z)=\int_\Gamma q(y)e^{ikr_y}/r_y\,dS_y,\qquad
 4\pi p(z)^{-1}=\int_\Gamma\bar q(y)e^{-ikr_y}/r_y\,dS_y .                    \tag{2}
\]
The longitudinal projection theorem uses these equations for \(e=d\). Its set of exterior contact centers is denoted by \(\mathcal C_A\subset d^\perp\setminus K\) here. It gives \(\pi_d\bar B\subset\operatorname{fill}(K\cup\mathcal C_A)\). At each center \(b\) in that set one has \(b=\pi_d x\) and a point \(y_*\) satisfying the same two displayed geometric identities. All these results compare fields only on the unbounded common fluid. Their original fixed-frequency constants are not taken to be uniform in \(k\) in what follows.

**An integrable kernel uniformly down to a real contact.** There is \(C_\Gamma\) independent of the real unit \(e\), \(x\) and \(T\) such that, for all the contacts above,
\[
                              \int_\Gamma |Q_y(z)|^{-1/2}\,dS_y\le C_\Gamma .    \tag{3}
\]
For large \(T\) the large-target estimate in the attached oblique argument gives (3), in fact \(O(T^{-1/2})\). For \(T\) in a compact subinterval of \((0,\infty)\), \(x\) ranges in a compact set because \(|x-y_*|=T\). At any zero of \(Q_y\) the two real vectors \((x-y)/T,e\) are perpendicular and unit. Projected into a two-dimensional tangent plane, at least one has projection length at least \(1/\sqrt2\). A tangential coordinate derivative of \(\Re Q/T\) or \(\Im Q/T\) is therefore bounded away from zero on a neighborhood. Integration of \(|u|^{-1/2}\) in that coordinate is uniformly bounded there, also if the chosen real coordinate vanishes; a finite cover and the bound away from zeros prove the assertion on the compact parameter set.

Here the small \(T\) endpoint matters. A fixed compact smooth embedded surface has \(|\Gamma\cap B_r(x)|\le C r^2\) at all sufficiently small radii, uniformly in the center, by a finite family of graph charts. On \(|x-y|\ge2T\), \(|Q_y|\ge \frac34 |x-y|^2\), so the integral is uniformly bounded by this area bound and dyadic annuli. On \(|x-y|\le2T\) use coordinates \(Y=(y-x)/T\); in these coordinates the surface inside \(B_2(0)\) is covered by a bounded number of small graph rectangles with uniformly bounded metric and a uniform modulus of variation of their tangent planes, for all sufficiently small \(T\). For clarity, all their physical points lie within \(3T\) of the same contact point \(y_*\). The uniformly parametrized graph of the fixed embedded surface through \(y_*\) contains all those points for \(T\) small, and after rescaling it has bounded slopes and second derivatives on a fixed larger disk. One may cover a disk of fixed size by fixed smaller squares. Where the normalized quantity \(T^{-2}Q_y=(ie\,\operatorname{sgn}t-Y)^2\) is small, some tangential coordinate derivative of its real or imaginary part is bounded below in modulus by a universal positive constant up to graph metric constants, using the same projection observation. Small rectangles preserve this sign and lower bound, and the other derivative bounds are uniform. Integrating one coordinate and then the other bounds the normalized integral on the graph. The Jacobian and kernel prefactors contribute \(T^2/T=T\). This proves (3).

**A diameter estimate at the actual source contact.** Put \(D=\operatorname{diam}\Gamma\). Since \(Q_{y_*}=0\) and the complex vector \(z-y_*\) has Hermitian norm \(\sqrt{2}T\),
\[
 |Q_y(z)|=\bigl|-2(z-y_*)\cdot(y-y_*)+|y-y_*|^2\bigr|
            \ \le D^2+2\sqrt2 DT .
\]
In particular every sign of every root satisfies \(|\Im r_y|\le \sqrt{D^2+2\sqrt2 DT}\). Choosing the larger incident exponential in (2), (3) gives
\[
                k\left(\alpha T-\sqrt{D^2+2\sqrt2 DT}\right)
                   \le \log\!\big(C_\Gamma'(1+\|q\|_\infty)\big).               \tag{4}
\]
Multiplying the old far-target constants by frequency-dependent factors would not yield this estimate. It uses the actual finite contact and the same real source point \(y_*\) for the bound over the whole wall.

For the fixed smooth obstacle, \(\|q(\cdot;k,d)\|_\infty\le C_A e^{C_A k}\) for \(k\ge1\) uniformly in direction, including trapping. Indeed take a smooth spatial cutoff \(\chi=1\) near \(A\) with compact support. The total minus \((1-\chi)p\) is an outgoing field of zero Dirichlet trace with compact volume source given up to sign by \([\Delta,\chi]p\), of polynomial norm. Burq's cutoff exterior Dirichlet resolvent bound, Theorem 2, equation (0.5) and Remark 0.1, controls its local \(H^1\) norm by an exponential. Changing the sign convention for the radiation is harmless by conjugation. Fixed smooth boundary elliptic estimates applied to \(\Delta U=-k^2 U\), with nested cutoffs, give a fixed power of \(1+k\) times this norm as an \(H^4\) bound on a smaller collar. The trace theorem and Sobolev embedding on the two-dimensional compact wall bound the conormal in \(L^\infty\). On a compact positive band continuity of the exterior problem fills in bounded frequencies. [Burq, Acta Mathematica, Theorem 2](https://doi.org/10.1007/BF02392877).

Thus whenever \(k\ge1,\ \alpha\ge c_0>0\), (4) bounds \(T\) by a constant \(T_A(c_0)\) independent of frequency, incidence and unknown competitor: a linear function of \(T\) exceeds a fixed square root plus a fixed constant for large \(T\). Choose an orthonormal basis \(n_1,n_2,n_3\) with \(|n_i\cdot d|=1/\sqrt3\), by orthogonal invariance. For each of its six signed normals choose \(e\) along the normalized projection of \(d\) onto \(n^\perp\), so that \(\alpha=\sqrt{2/3}\). Every positive support gap in one of these directions is bounded by \(2T_A(\sqrt{2/3})\). The support inequalities in these orthonormal coordinates enclose each \(B\) in a ball of radius \(\sqrt3(\max_{\bar A}|x|+2T_A(\sqrt{2/3}))\) independent of the chosen frame.

At \(0<k\le1\) the physical conormals on the fixed reference are uniformly bounded. One direct justification is truncation on a large sphere: the outgoing spherical DtN has a continuous limit at zero (the decaying harmonic exterior map), with operator-norm continuity \(H^{1/2}\to H^{-1/2}\) by the spherical harmonic multipliers. Equivalently use the compact smooth combined-field equation whose kernels extend continuously to \(k=0\). The exterior decaying harmonic zero-Dirichlet problem is unique and the static truncated variational form is coercive (the gradient and the positive form of minus the harmonic exterior DtN control constants). Bounded inversion near zero and ordinary compact positive-band estimates, followed by the same fixed smooth-boundary estimates for the total, give the uniform conormal bound. The real single layer then has \(|s_A(x)|\le C_A/\operatorname{dist}(x,\Gamma)\), so no physical zero occurs outside a fixed large ball. If a candidate \(B\) protruded past that ball, its point of largest radius would be approached along a radial half-ray lying outside both obstacles in the unbounded common fluid, forcing the total of \(A\) to vanish there. This completes uniform confinement. Alternatively the established unrestricted fiber housing bound \(C_A(1+k)\) already covers this compact range.

Enlarge the resulting ball slightly. All closed representatives in one experiment fit strictly in this same housing. The attached original spectral-budget proof gives \(3(m-1)\le n_H(k^2)\) for \(m\) such representatives. Dirichlet monotonicity and comparison with a containing cube whose sine modes have an explicit integer-lattice count imply \(n_H(k^2)\le C_H(1+k)^3\). The volume of any union is bounded by the housing volume.

**Transverse penetration of the measured plane.** Apply (4) for \(e=d\), \(\alpha=1\). On every exterior contact producing a center \(b\in\mathcal C_A\), \(0<T\le T_A(1)\). Put \(\delta=\operatorname{dist}(b,K)>0\), so \(T\ge\delta\). For \(r_y=u+iv\) write \(R_y=|\pi_d(x-y)|\ge\delta\). The real and imaginary parts of the square-root equation give exactly
\[
          (T^2-v^2)(T^2+u^2)=T^2R_y^2 .
\]
This follows by using \(u^2-v^2=(d\cdot(x-y))^2+R_y^2-T^2\) and \(uv=t\,d\cdot(x-y)\). It holds for either sign and at a zero by continuity. Hence \(|v|\le T\). Also \(T^2+u^2\le T^2+D^2+2\sqrt2 DT\le C_A\). Consequently
\[
                     T-|v|=\frac{T^2R_y^2}{(T+|v|)(T^2+u^2)}
                                 \ge c_A T\delta^2\ge c_A\delta^3 .
\]
Select the growing longitudinal incident exponential in (2). With (3) this gives \(e^{c_A k\delta^3}\le C_A(1+\|q\|_\infty)\). All centers in \(\mathcal C_A\) therefore lie within the radius in (1) of \(K\). Filling is monotone under inclusion, which proves (1). The convex hull of a compact planar set contains its fill, and the support function of the closed \(\rho\)-neighborhood increases by exactly \(\rho\), yielding the support inequality.

Lafontaine, Spence and Wunsch give a polynomial cutoff-resolvent estimate outside a frequency set of prescribed arbitrarily small total measure for a fixed smooth Dirichlet obstacle. Their Theorem 1.1 applies in dimension three (see also Corollary 3.7 for the Dirichlet case). Apply it to the fixed cutoff enclosing the above forcing. The cutoff, obstacle and exceptional set depend on no incident direction, and the forcing bounds and elliptic estimates are uniform in \(d\). This yields \(C_{A,\epsilon}(1+k)^M\) for the physical conormal there, hence the claimed rate. [Lafontaine, Spence and Wunsch, CPAM](https://doi.org/10.1002/cpa.21932).

Finally if \(\rho_A(k_j,d_j)\to0\), rotate the varying transverse planes to the limiting one by rotations tending to the identity. The projections of the fixed compact material then converge in Hausdorff distance. Every compact subset of the unbounded complement of \(\pi_{d_0}\bar A\) is eventually outside the filled neighborhoods in (1): each of its points has a path of positive clearance to a circle enclosing all the sets, with an open tube around an initial neighborhood, and finitely many such neighborhoods cover the compactum. Together with compactness of all the \(B_j\) in one ball this proves the stated limit inclusion. It does not require limits of the walls to be smooth.

## Comparison with the existing arguments

The mathematical inputs about contact and spectral counts are enclosed below. The former high-frequency estimate for an unrestricted competitor was \(|x|\le C_A(1+k)\) with transverse size \(O_A(\sqrt{1+k})\); the volume and cardinality bounds were \(O_A(1+k)\) and \(O_A((1+k)^4)\). The analytic transverse-cap estimate controlled pressure on a lower obstacle using a fixed analytic upper reference and a supplied housing. Here the body with smaller transverse support is the fixed smooth reference, the other wall is arbitrary, and the entire filled planar inclusion retains nonconvex information. A rival contained inside the new housing and projected sets remains possible. The original CB question is open.

