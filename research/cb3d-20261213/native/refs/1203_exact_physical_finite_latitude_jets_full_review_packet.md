# Strictly nested analytic sound-soft solids with identical finite latitude jets, including the forward direction

## Statement

Fix any \(k>0\) and \(d\in S^2\). Let \(\beta_1,\ldots,\beta_m\in[-1,1]\) be distinct, \(m\ge1\), and \(p_1,\ldots,p_m\ge0\) integers. Both endpoints are allowed. There is a real-analytic bounded solid of revolution \(A\) about the incident axis, and a smooth one-parameter family of real-analytic solids of revolution \(B_t\), \(0<t<t_0\), all with closure diffeomorphic to a closed three-ball, such that \(\bar A\subset B_t\) and \(B_t\to A\) in the smooth normal-graph topology. Write \(f_A(\beta)\) for the physical FF4 amplitude of \(A\) for the unit plane \(e^{ikd\cdot x}\), at \(\beta=d\cdot\theta\), and likewise for \(B_t\). Then
\[
              f_{B_t}^{(j)}(\beta_i)=f_A^{(j)}(\beta_i)
               \quad(1\le i\le m,\ 0\le j\le p_i),                  \tag{1}
\]
with exact complex values. Thus each interior latitude is an entire matched circle. In particular any prescribed finite set of ordinary real receivers, including the forward point, can give exact equal data. At the same original frequency and incidence the two complete complex far fields differ. The two actual materials, full smooth one-sided walls and own exteriors are connected.

For the forward value alone \(A\) can be the sphere of radius \(4/k\), and \(B_t\) can be strictly convex, real analytic, centrally symmetric and rotationally invariant about \(d\). All angular derivatives at a latitude mean derivatives in \(\beta\) of the analytic axial amplitude, including the one-sided physical values of its analytic extension at the endpoints.

## Proof

Rotate and scale to \(d=e_3,\ k=1\); scaling back multiplies the far amplitudes by a common real factor and preserves \(\beta\). For real normal velocity \(h\) on a true wall, the directional derivative of its FF4 amplitude is
\[
             -\int_{\partial A} h q_d q_{-\theta}\,dS,              \tag{2}
\]
where \(q_\omega\) is the material-outward total conormal for the plane with incidence \(\omega\). Indeed the differentiated outgoing solution has boundary value \(-h q_d\); the bilinear Green identity with the total for the opposite receiving direction gives (2). Smooth dependence under each finite-dimensional family of small smooth embeddings follows by the exterior boundary equation, or pulling back the variational equation on a fixed enclosing sphere. Its outgoing Dirichlet inverse exists at the physical real frequency; operator perturbation gives the differentiated equation there. On surfaces of revolution with axial incidence and axial \(h\), average the receiving total over rotations about the axis. At height \(z\), cylindrical radius \(\rho\), the averaged receiving *incident* is
\[
                 e^{-i\beta z}J_0(\rho\sqrt{1-\beta^2}).
\]
This is entire in \(\beta\) by the series for \(J_0\), with bounds for all fixed derivatives on compact spatial sets. Its outgoing solution depends linearly on its boundary forcing. This justifies (2) differentiated in \(\beta\), including \(\pm1\), and establishes the asserted analytic axial dependence.

**A sphere supplies both signs of each forward quadrature.** On the radius-4 sphere denote by \(q(t)\) the conormal for axial incidence at normal coordinate \(t=\nu\cdot d\). Separation of variables for the plane and the spherical Hankel Wronskian give
\[
 q(t)=-\frac{i}{16}\sum_{n=0}^\infty
               \frac{(2n+1)i^nP_n(t)}{h_n^{(1)}(4)} .
\]
The forward integrand apart from the real sign in (2) is \(q(t)q(-t)\). Here is a rational certificate that its positive cone is the entire complex plane. The table encloses the two coordinates of \(1000e^{8i}q(t)q(-t)\), with open endpoints.
\[
\begin{array}{c|rr}
t&{\rm Re}&{\rm Im}\\ \hline
0&(539,540)&(51,52)\\
11/12&(-133,-132)&(148,149)\\
1&(-298,-297)&(-140,-139).
\end{array}                                                        \tag{3}
\]
For reproducibility, use \(H_n=e^{-4i}h_n^{(1)}(4)\), \(H_0=-i/4,\ H_1=-1/4-i/16,\ H_{n+1}=(2n+1)H_n/4-H_{n-1}\), and the ordinary Legendre recurrence for \(P_n(t)\). Sum \((-i/16)(2n+1)i^nP_n(t)/H_n\) through degree 24 for \(t,-t\), then multiply the Gaussian rational results. The two coordinates of each truncated product lie at least \(10^{-12}\) inside the bounds in (3) after the table is divided by 1000; each truncated conormal has modulus \(<4\). The complete rational loop and the integer comparisons are appended. At degrees 25 and 26 the recurrence gives \({\rm Re}\,H_{25}>10^{16}\) and \({\rm Re}\,H_{26}>2{\rm Re}\,H_{25}\). The recurrence preserves at least a doubling thereafter. Using \(|P_n(t)|\le1\) the omitted conormal series has modulus at most \(\sum_{j\ge0}(51+2j)/(16\cdot10^{16}2^j)<10^{-14}\). The product error is \(<10^{-12}\). Successive oriented cross products of the three tabulated rectangles have strictly positive lower bounds \(86504,62304,59425\) in the table's squared units. Hence zero is strictly inside the triangle. Continuity allows the polar sample to be moved off the pole. Nonnegative smooth axial bumps of integral one supported in small latitude bands, avoiding both poles, therefore provide forward variations whose positive cone is \(\mathbb C\). These bumps may be chosen as squares.

For the forward-only sphere assertion one can take *even analytic* nonnegative latitude weights concentrating at the pairs \(t=\pm t_j\), for example multiples of \(e^{-M(t^2-t_j^2)^2}\). The integrand \(q(t)q(-t)\) is even, so positive spanning persists for large \(M\). The implicit-function construction below then takes place on this sphere with even analytic controls, and strict convexity persists in \(C^2\).

**Several latitudes, including arbitrary finite derivatives.** For each smooth nonnegative square axial bump \(h\) on the radius-4 sphere away from the poles let \(v_i(h)\) be (2) at \(\beta_i\). For each \(i\) some such \(h\) satisfies \(v_i(h)\ne0\). The two factors in the axial integrand are analytic functions of the normal latitude. The first is \(q\), not identically zero. The second is the axial average of the sphere conormal for the receiving plane. Its degree-zero spherical coefficient is independent of incidence and nonzero by the Wronskian formula. Their product cannot vanish on an open interval; a sufficiently localized nonnegative bump proves the claim.

Write \(\omega_i=1-\beta_i\) and let \(T\) be the compact subgroup closure in the complex unit torus of \(\chi(t)=(e^{i\omega_i t})_{i=1}^m\), \(t\in\mathbb R\). In \(\mathbb C^{\sum_i(p_i+1)}\), considered as a real vector space, the vectors
\[
        [\,\chi_i\,(-iu)^j v_i(h)\,]_{i,j},\qquad
                    1<u<2,\quad\chi\in T,                           \tag{4}
\]
as \(h\) ranges over the bumps above, positively span the whole space. To prove it, suppose a real linear form \({\rm Re}\sum\lambda_{ij}w_{ij}\) is nonnegative on them all. Average over Haar probability on \(T\). Nontrivial characters average to zero. If the forward index \(i_0\) is present, then
\({\rm Re}[v_{i_0}(h)\sum_j\lambda_{i_0 j}(-iu)^j]\ge0\) for every \(h,u\). The forward cone from (3) forces this complex polynomial to vanish on the interval, so all its coefficients vanish. Now for each \(u,h\) the nonnegative continuous function of \(\chi\) has zero average, hence is identically zero. The characters belonging to distinct remaining positive \(\omega_i\) and their conjugates are pairwise distinct on \(T\), by restriction to the defining one-parameter group. Character orthogonality gives \(v_i(h)\sum_j\lambda_{ij}(-iu)^j=0\) for every remaining \(i\). Their individually nonzero variations and the interval of \(u\) force all coefficients zero. For each unit linear form there is therefore a generator where it is strictly negative. A finite covering of the unit dual sphere selects finitely many generators with a uniform negative margin, which proves positive spanning and its stability under small errors. Perturb their finitely many \(u_l\) to distinct values in \((1,2)\) while preserving that margin.

We realize these independent variations on one axisymmetric geometry. For a large real \(M\) choose axial centers \(t_l e_3\) with \(t_l/M\) close to \(u_l\) and \(\chi(t_l)\) close to the selected \(\chi_l\). This can be made arbitrarily accurate while the pairwise separations are at least \(cM\): for fixed phase accuracy a bounded interval of the one-parameter group is a net of that accuracy in its compact closure; add a correction in that interval to \(M u_l\). First fix the accuracy smaller than the positive-spanning margin and then enlarge \(M\). On the disjoint union of the spheres at those centers, use the chosen local bump on the \(l\)-th sphere.

For clarity, multiply every output row of derivative order \(j\) by \(M^{-j}\). The shape variation vectors for the separated spheres in these coordinates approach the vectors (4), up to the chosen phase accuracy. At any one sphere the axial incident plane carries the factor \(e^{it_l}\). The averaged opposite receiving plane after \(j\) differentiations and row scaling has leading local expression
\(e^{-i\beta_i t_l}(-it_l/M)^j e^{-i\beta_i z}J_0(\rho\sqrt{1-\beta_i^2})\)
in local sphere coordinates, with \(O(1/M)\) remainders for each fixed number of spatial derivatives. For \(j=0\) this expression is exact. This follows by differentiating before setting \(\beta=\beta_i\); only derivatives falling on the translated axial exponential contribute at top order. All incident loads on every sphere are uniformly bounded after this scaling. The physical conormals there differ by \(O(1/M)\) from the isolated-sphere conormals for these local incidents in any fixed smooth norm needed in (2). One verification solves for the outgoing scattered traces from each sphere: extend each trace by the isolated-sphere outgoing Dirichlet solution. Its restriction and its first several derivatives on every other fixed-radius sphere are \(O(1/M)\) times a fixed smooth trace norm. This follows from the enclosing-sphere layer representation and the bounded isolated-sphere DtN, since a fixed number of derivatives of \(e^{i|x-y|}/|x-y|\) have that bound between the two spheres. For instance take \(H^s\) traces with integer \(s\ge4\), estimate the other-sphere smooth restriction in that same norm, and the local conormal in \(H^{s-1}\). Solving the resulting block system with identity diagonal and small off-diagonal blocks by a Neumann series proves the assertion for these finitely many spheres and loads. Equation (2) consequently gives (4) with the asserted small errors. Choose one finite \(M\) large enough. Undoing the invertible row scaling preserves full positive spanning.

Connect the spheres in axial order by very thin smooth axial tubes, joining only at small polar caps disjoint from the controls. The surface can be taken as a single radius profile over height between its two extremal poles, round near the two ends. This is accomplished by smoothing each axial sphere-to-cylinder junction inside a shrinking neighborhood of the axial segment and its endpoints and keeping the balls inside the new body. The connected body is diffeomorphic to a ball, with connected complete wall and exterior. The true conormals of the finitely many fields used in (2), including differentiated receiving incidents, converge on the unchanged control patches to those of the separated spheres as tube width tends to zero with \(M\) fixed. Here are the details. The finitely many straight segments added outside the balls have zero \(H^1\) capacity in three dimensions, by logarithmic radial cutoffs in tubes (energy \(O(1/|\log\epsilon|)\)) and vanishing-radius end balls. On a fixed enclosing ball the zero-material Dirichlet spaces converge in the Mosco sense to the space for the union of spheres. Weak limits vanish on the original balls by containment. For recovery approximate first by functions smooth and zero in a neighborhood of those balls, with arbitrary exterior-sphere trace, then multiply by the segment cutoffs using a diagonal choice. The common bounded variational equation with the outer outgoing DtN has a Gårding inequality after zero extension, by the compact interior and \(L^2\) trace embeddings and the order-zero upper bound of the real part of the DtN form. For the fixed finite loads the solutions are bounded in \(H^1\): otherwise normalization, the recovery tests and compact interior and trace convergence would give an outgoing homogeneous solution for the union, necessarily zero, and the Gårding inequality contradicts the unit norm. The same limit testing then identifies the weak limits and gives strong \(L^2\) convergence locally. On the fixed smooth patches homogeneous Dirichlet boundary regularity upgrades this convergence to conormal convergence on compactly supported controls (apply local estimates to the difference on unchanged one-sided charts). Thus a finite positive tube width preserves the spanning property.

We may arrange a real-analytic base wall. For this fixed smooth profile choose affine increasing height \(z=a+b\mu\), \(-1\le\mu\le1\). Parametrize it as \((g(\mu)\nu_1,g(\mu)\nu_2,a+b\mu)\) for \(\nu\in S^2,\ \mu=\nu_3\). The radius profile is \(g(\mu)\sqrt{1-\mu^2}\), with \(g\) smooth positive up to both ends by the round caps. Approximate \(g\) by positive polynomials in a sufficiently high finite \(C^s\) norm, and approximate the smooth square roots defining the finitely many controls on the parameter interval by polynomials before squaring. The resulting embedded analytic sphere and nonnegative analytic normal controls retain the spanning margin by continuity of the exterior fields, their conormals and (2) under smooth perturbation. For instance use a fixed compactly supported extension of the embedding change to a diffeomorphism of the exterior fixing the enclosing sphere, invert the small perturbation of the fixed variational Dirichlet operator, and use local boundary regularity on the smooth charts. All loads, including the angular derivatives, are finite in number. Fix such an analytic base \(A\) and controls \(h_l\).

**Exact equalities.** Let \(\mathcal M\) be the vector of physical jets in (1). The positive cone of \(\mathcal M'_A[h_l]\) fills its real target. Choose nonnegative coefficients with \(\sum_l c_l\mathcal M'_A[h_l]=-\mathcal M'_A[1]\). Then \(h_0=1+\sum_l c_l h_l\ge1\) has zero derivative vector. Select from the controls a real basis of derivative images, with wall functions \(g_1,\ldots,g_q\), \(q=2\sum_i(p_i+1)\). For normal graphs with displacement \(t h_0+\sum_j b_j g_j\), the ordinary implicit function theorem gives \(b_j(t)\) smooth, \(b_j(0)=b'_j(0)=0\), imposing exactly \(\mathcal M(B_t)=\mathcal M(A)\). For small positive \(t\) the displacement is strictly positive everywhere and \(O(t)\) in every fixed smooth norm. The complete embedded walls are real analytic for each \(t\), and are surfaces of revolution with connected bounded side and connected exterior. On the even sphere controls in the forward-only case central symmetry and strict convexity also hold.

If the entire far fields were equal, Rellich and connectedness of the outer own fluid would make \(U_A\) vanish on both walls of the thin shell \(B_t\setminus\bar A\). The Jacobians in its normal coordinates are uniformly comparable to one; the one-dimensional Dirichlet inequality on each normal interval of length \(O(t)\) gives \(\|w\|_2^2\le C t^2\|\nabla w\|_2^2\) there for \(w\in H^1_0\). Thus the shell has no Dirichlet mode at \(k^2\) for small \(t\). Vanishing throughout it contradicts unique continuation of the nonzero unit-plane total in the own exterior of \(A\). The unmeasured part of the angular function differs. The construction never changes the incident wave on the actual pair.

## Exact arithmetic for (3)

The finite rational calculation is reproduced in the file certify_sphere_forward_shape_cone.py, appended to the independent review packet. No approximate root solving is used in (1).


```python
"""Exact rational certificate for the forward shape derivative at kR = 4."""
from fractions import Fraction as F

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

def scale(t, a):
    return t * a[0], t * a[1]

def product(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def reciprocal(a):
    norm = a[0]**2+a[1]**2
    return a[0]/norm, -a[1]/norm

def truncated_conormal(t):
    hankel = (F(0), -F(1,4))
    next_hankel = (-F(1,4), -F(1,16))
    legendre, next_legendre = F(1), t
    phase = (F(0), F(-1))
    result = (F(0), F(0))
    for n in range(25):
        term = product(phase,reciprocal(hankel))
        result = add(result,scale(F(2*n+1,16)*legendre,term))
        hankel, next_hankel = next_hankel, add(scale(F(2*n+3,4),next_hankel),scale(-1,hankel))
        legendre, next_legendre = next_legendre, ((2*n+3)*t*next_legendre-(n+1)*legendre)/(n+2)
        phase = (-phase[1],phase[0])
    assert hankel[0] > 10**16 and next_hankel[0] > 2*hankel[0]
    assert result[0]**2+result[1]**2 < 16
    return result

def certify():
    # The true conormal differs by < 10^-14 in modulus from the sum.
    # Its product therefore differs from the two truncated products by < 10^-12.
    margin = F(1,10**12)
    rows = [(F(0),(539,540),(51,52)),(F(11,12),(-133,-132),(148,149)),
            (F(1),(-298,-297),(-140,-139))]
    for t, real, imag in rows:
        value = product(truncated_conormal(t),truncated_conormal(-t))
        for coordinate, bounds in zip(value,(real,imag)):
            assert F(bounds[0],1000)+margin < coordinate < F(bounds[1],1000)-margin
        print(t, real, imag)
    # Cross products of all possible consecutive rows, bounds in 10^-6 units.
    for number in range(3):
        _, (ax,bx), (ay,by) = rows[number]
        _, (cx,dx), (cy,dy) = rows[(number+1)%3]
        lower = min(x*y for x in (ax,bx) for y in (cy,dy))
        lower -= max(x*y for x in (ay,by) for y in (cx,dx))
        assert lower > 0
        print("cross lower",lower)

if __name__ == "__main__":
    certify()


```
