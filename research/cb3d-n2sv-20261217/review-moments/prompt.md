Run_id: 20261217T060206Z_ae76f177ecb8. Statement: Under the three-dimensional sound-soft assumptions below consider the following obstruction at the N2 spectral position. Fix any $k>0$ and a real unit direction $d$. Let A and B be bounded nonempty connected open materials, each with compact connected embedded one-sided smooth full boundary and connected exterior, with $\overline A\subset B$. A is invariant by rotation around a line parallel to d and its open material meets that line. For $p(x)=e^{ikd\cdot x}$ of coefficient exactly one, impose zero Dirichlet trace on the complete walls and the three-dimensional outgoing Sommerfeld condition on each scattered wave.

If the complete complex far fields agree, B is coaxial and meets the axis. Assume exactly one lower eigenvalue than $k^2$ counting multiplicity for the azimuthal order zero Dirichlet spectrum on $\Omega=B\setminus\overline A$. For either wall, every positive smooth axial weight and every smooth axial function t strictly increasing from zero to one on the generating arc from lower to upper pole, let $z_n$ denote the far amplitude at $-d$ in $e^{ikr}/r$ units of the exterior outgoing solution with Dirichlet data the weight times $t^{2n}$. For no complex constant c can the four real numbers $\Re(cz_n)$, $n=0,1,2,3$, have strictly alternating signs. This condition uses no information about signs on the complementary part of the meridian.

In particular for every $R>0$ there exists $\delta>0$ depending only on k and R such that no such match in the stated spectral position can have the outer material B between the open balls of radii $R-\delta$ and $R+\delta$ centered at the same point of the common axis. There is no bound on derivatives or number of folds of the generating arc, nor any restriction on the inner material beyond the hypotheses. The inferences are conditional exclusions, not a determination of general N2.. Proof:
# An ordered outgoing test without a complementary sign assumption

The physical setting is given in the final theorem. The order on each generating arc is from the lower to the upper pole, regardless of intermediate reversals in height. This extends the approach of the research draft NIC32-1 (commit 8560c0de34ba48aff209868cf59c10743f7bb0bc, research/cb3d-nested-20261216/NIC32-alternation.md). That draft uses three signs and assumes both signs on the complementary arc for its main shell test. Here four signs on the same wall suffice. We include the topology and the argument transporting signs in oscillating boundaries. The tests in this note leave the incident plane unchanged.

# Lemma 1. Four signs and the physical tests

## statement

In a match at the specified spectral position no real projection of the physical pressure $q_D=\partial_{\nu_D}U_D$ can have four strictly alternating values in order on either wall, where $\nu_D$ is the material-outward normal. For the four outgoing auxiliary problems of the theorem the corresponding real parts of their far amplitudes cannot alternate either.

## proof

Use axial coordinates $\rho,z$ with $d=e_z$. Exterior uniqueness makes $U_A$ axial, and Rellich's lemma and continuation on the connected exterior of B give $U_B=U_A$ there. The rotation generator annihilates the field, hence is tangent on the outer wall wherever its pressure is nonzero by the Dirichlet trace. Such points are dense: otherwise both Cauchy traces vanish on a patch and zero extension across that patch solves Helmholtz, forcing a vanishing total by continuation, impossible by the nondecaying plane. Thus the rotation generator is everywhere tangent and its flow preserves the compact wall and its bounded side. B is coaxial and meets the axis by inclusion.

Each closed wall meridian is a compact connected arc with two axis endpoints. Indeed it is the continuous image under $(\rho,z)$ of the connected smooth invariant wall, a one-manifold with interval charts off the axis and half-interval charts at the axis by the invariant horizontal tangent plane there. The bounded open materials meet the axis so their walls do too. The axial material intervals join the respective poles. Completing each arc by the corresponding axis interval bounds its material side by Jordan separation. The two arcs and two intervening free-axis segments therefore form one Jordan boundary of the positive-radius meridian of the shell. This is a disk, and the three-dimensional shell is connected.

Every nonzero phase projection $v=\Re(c U_A)$ with $c\ne0$ is a nontrivial axial shell eigenfunction at $k^2$ by the common exterior, smoothness across the outer wall and continuation to the remote axis, where the incoming projection does not decay. It has just two sign domains. The ground state is positive, simple and axial by invariance. Orthogonality gives both signs. With three or more domains, truncate v to each of two such domains, extending by zero. These functions are in the Dirichlet form space by truncation first above an absolute level tending down to zero in the chosen domain, and axial by connectedness of rotation orbits. Testing with them shows that their span has constant Rayleigh quotient $k^2$. A combination orthogonal to the ground state realizes the minimum on that complement in the axial sector and is an eigenfunction, also for general tests by averaging. Vanishing on the omitted domain contradicts continuation. Removing the axis does not disconnect any open connected three-dimensional set by local perturbation of polygonal paths. Projection off the axis and path lifting at fixed azimuth give the same two sign domains in the meridian. This uses three-dimensional mass and energy, including the factor $2\pi\rho$ in the meridian.

Four alternating strict signs of $\Re(c q_D)$ at positive radius give four alternating strict signs just in the shell, with a common sign reversal at B. At poles a strict value persists nearby, so it suffices to use open arcs. In the Jordan disk join the short inward segments of the first and third points through their sign domain and trim the joining path to a simple crosscut with interior of that sign. It separates the other two inward segments, contradicting connectedness of the other sign. This needs neither a multiplicity upper bound nor a hypothesis about the other wall.

For any smooth Dirichlet datum H, write V for its outgoing solution with amplitude z in $e^{ikr}/r$ units. The bilinear Green pairing of V with the actual total gives
\[
                   4\pi z(-d)=\int_{\partial D} H q_D\,dS .
\]
Indeed the sphere bracket $V\partial_r U_D-U_D\partial_r V$ integrates to the right side as the integration normal at the wall is $-\nu_D$. The two outgoing contributions cancel in the limit, and the plane part is exactly $4\pi z(-d)$ by the exterior representation of V tested with $e^{ikd\cdot x}$ on that sphere. This is where the specified single plane is used.

Let $f=\Re(cq_D)$. If the corresponding four moments have strictly alternating signs, flip c to make the first positive. By the proved sign bound f has at most two sign alternations in arc order. We give the elementary moment argument, allowing intervals of zeros. For a continuous nonzero function with at most two alternations its ordered nonzero signs fall into $r+1$ consecutive constant sign blocks for $0\le r\le2$. Pick cuts between successive blocks where the function is zero. Their coordinates $x_j=t_j^2$ lie in $(0,1)$ in strictly increasing order. Put $P(x)=\prod_{j=1}^r(x_j-x)$, with $P=1$ if there is no cut. Then $fP(t^2)$ has a fixed weak sign and is nonzero on an open subarc. Its weighted integral and that of $t^2 fP(t^2)$ must have the same strict sign. But the coefficients of P alternate starting positive, and the four moments alternate starting positive. Thus those two integrals have strictly opposite signs. This contradiction proves the test.

# Lemma 2. An exact sphere certificate

## statement

On the sphere of radius R about an axial point, for every $x=kR\ge4$ the four tests with unit weight and $t=(1+\cos\theta)/2$ give strictly alternating signs for one common complex multiplier. Hence one projection of the actual pressure has at least four strictly alternating values.

## proof

Place the center at the origin, as translating the sphere multiplies all four directional amplitudes by the same phase. Let $M_n$ be evaluation of the outgoing amplitude at $-d$ for trace $t^n$ divided by that for trace 1, the latter nonzero. With $P_\ell$ the Legendre polynomial and $h_\ell=h_\ell^{(1)}$ the outgoing spherical Hankel function, separation of variables gives the solution for $P_\ell(\cos\theta)$ as its product with $h_\ell(kr)/h_\ell(x)$. Since $P_\ell(-1)=(-1)^\ell$ and $h_\ell(y)\sim(-i)^{\ell+1}e^{iy}/y$, its normalized evaluation is $i^\ell h_0(x)/h_\ell(x)$. The Legendre coefficients of $t^n$ follow by integrating Rodrigues' formula by parts $\ell$ times and using the integral of $t^n(1-t)^\ell$ on the unit interval. Thus
\[
 M_n=\sum_{\ell=0}^n
 \frac{(n!)^2(2\ell+1)}{(n-\ell)!(n+\ell+1)!}
 \frac{(-1)^\ell x^\ell}{D_\ell(x)},\qquad
 D_\ell(x)=\sum_{j=0}^\ell i^j\frac{(\ell+j)!}{2^j j!(\ell-j)!}x^{\ell-j}.
\]
Here $h_\ell(x)=(-i)^{\ell+1} e^{ix}x^{-\ell-1}D_\ell(x)$, obtained from $h_0=-ie^{ix}/x,\ h_1=-(x+i)e^{ix}/x^2$ and the recurrence $h_{\ell+1}=(2\ell+1)h_\ell/x-h_{\ell-1}$. There are no zeros at positive x by the Bessel Wronskian, or outgoing uniqueness.

For $n=0,2,4,6$ put $Q_n(x)=(2n+1)!\prod_{\ell=0}^n |D_\ell(x)|^2$. The polynomials
\[
 (-1)^{n/2} Q_n(4+y)(\Re M_n(4+y)-2\Im M_n(4+y))
\]
have degrees $0,4,16,36$ respectively, with all coefficients positive. The smallest coefficients are respectively $1,60,544320,70053984000$. For reproducibility the complete integer recursion below suffices to check these finite arithmetic assertions. All products are polynomial convolution, coefficient arrays in ascending powers, unlisted coefficients zero.

```text
for n in [0,2,4,6]:
    H = 0
    for l in [0,...,n]:
        A_l, B_l = real and imaginary coefficient arrays of D_l
        G_l = A_l*A_l + B_l*B_l
    for l in [0,...,n]:
        c = (2*n+1)! * (n!)^2 * (2*l+1) / ((n-l)! * (n+l+1)!)
        H += (-1)^(n/2+l) * c * x^l * (A_l+2*B_l) * product(G_j, j != l, 0<=j<=n)
    for j = 0,...,degree(H):
        u_j = sum(binomial(i,j)*4^(i-j)*H_i, j<=i<=degree(H))
    record degree(H), min(u_j)
```

The factor $A_\ell+2B_\ell$ comes from conjugating the denominator. This shows that the real projection after multiplying the normalized evaluations by $1+2i$ alternates as claimed. The moment part of Lemma 1 then forces four alternating values on the actual sphere without any shell assumption.

# Lemma 3. Persistence in the actual meridian order

## statement

Suppose a smooth axial reference material with the stated connectedness and axis conditions has four alternating strict signs of a single real pressure projection at ordered open meridian points. These signs in this order occur on all sufficiently close axial materials on the same axis lying between the inner and outer parallel bodies at distances tending to zero, with no uniform derivative control.

## proof

Write D for the reference body, $D_j$ for a sequence in the indicated inclusions, $U,U_j$ for the physical totals, extended by zero. Work on a fixed large ball with a free spherical collar. There is weak $H^1$ and strong $L^2$ convergence of the extensions to U, and smooth convergence in compact subsets of the limit exterior. Here is a proof to specify the stability needed. Use the exact outer boundary condition $\partial_r U_j-\mathcal T U_j=\partial_r p-\mathcal T p$ with the outgoing spherical Dirichlet-to-Neumann operator at radius T. The weak form on functions vanishing inside $D_j$ has real part
\[
 \int(|\nabla h|^2-k^2|h|^2)-\Re\int_{\partial B_T}\bar h\,\mathcal T h.
\]
Adding a fixed multiple of the squared $L^2$ norm controls $H^1$ uniformly by the trace inequality on the fixed ball. Indeed the spherical harmonic eigenvalues of $\mathcal T$ have real parts bounded above and absolute values $O(1+\ell)$ from
$k h_\ell'(kT)/h_\ell(kT)=-(\ell+1)/T+O(1)$ at fixed argument (the usual fixed-argument large-order spherical Hankel asymptotic and derivative recurrence). If the norms diverged, normalize to one and pass to weak $H^1$ and strong $L^2$ limits. The limit vanishes inside D by the inner inclusions. Test first with functions supported away from $\overline D$ but allowed to touch the outer sphere, then use density for the smooth limiting obstacle. Boundedness of $\mathcal T:H^{1/2}\to H^{-1/2}$ gives the homogeneous outgoing exterior equation with zero obstacle trace. Exterior uniqueness forces the zero limit, contrary to the form estimate and vanishing scaled forcing. The same limit argument with bounded norms yields U. Interior regularity gives the claimed compact convergence.

Let $v=\Re(cU)$ and $v_j=\Re(cU_j)$ for the fixed multiplier. Take four mutually disjoint small meridian boxes in normal coordinates of D about the four open signs, separated from the axis. Write $\sigma_i=\pm1$ for their alternating signs. They extend a short distance across the wall and their exterior parts satisfy $\sigma_i v>0$ by strict positivity of the signed normal derivatives. Use also their rotations in three dimensions. Choose a common small positive offset from the limit surface inside all four boxes, and a point on each offset segment as anchor. In each rotated box retain the component $C_{ij}$ of $\{\sigma_i v_j>0\}$ containing the anchor. Each fixed point in the exterior part is eventually in $C_{ij}$ by compact convergence along a path to the anchor. Rotational invariance preserves the component.

In that box put $w_{ij}=(\sigma_i v_j)^+$ off $C_{ij}$ and zero on it. It tends to zero locally in $L^2$ by the stated convergence and dominated convergence applied first to the limiting positive part with the same changing indicators. The distribution $(\Delta+k^2)w_{ij}$ is a nonnegative measure. Indeed truncate on the retained positive components of this function above small positive levels. They give the local Sobolev restriction by passage to the limit. Test the original equation against a nonnegative compact test times an increasing cutoff from zero to one between two such small levels, restricted to those components. On transferring the Laplacian the cutoff-derivative contribution is nonnegative. Passing to the limit gives the assertion. On any wall patch with strictly positive signed derivative whose adjacent positive component was kept in $w_{ij}$ the measure equals that derivative times area by local integration by parts. These arguments use no regularity at the interior nodal set.

In contrast $(\Delta+k^2)(\sigma_i v_j)=\sigma_i\partial_{\nu_j}v_j\,dS_j$ converges distributionally to the nonzero positive limiting wall measure in the box. Choose a fixed nonnegative compact test positive on a subarc. If $C_{ij}$ did not reach any strictly positive signed normal derivative patch in the box, all such patches would contribute to the measure for $w_{ij}$, which would then dominate the signed integral of this test. This is impossible for large j since its own integral tends to zero. Thus each anchor can be joined within its box by a path through the exterior sign region to a strictly signed point on the actual wall, using a short normal segment at the end.

Project to the meridian, truncate at the last crossing of the common positive offset before reaching the actual wall and choose a simple arc with the same boundary contacts and interior in the fluid. Such simplification is possible by polygonal connection in the open region and short end segments. The four arcs are disjoint by the choice of boxes. For large j the offset arc encloses the entire moving wall. In the disk between the offset and actual meridians completed by two short axis intervals, disjoint crosscuts between those meridians preserve order from lower pole to upper pole by Jordan separation. Hence the four signed points really occur in order, even on a wall folding back and forth in an arbitrarily thin collar.

# Theorem. Ordered physical obstruction and a reference-free inner material

## statement
Under the three-dimensional sound-soft assumptions below consider the following obstruction at the N2 spectral position. Fix any $k>0$ and a real unit direction $d$. Let A and B be bounded nonempty connected open materials, each with compact connected embedded one-sided smooth full boundary and connected exterior, with $\overline A\subset B$. A is invariant by rotation around a line parallel to d and its open material meets that line. For $p(x)=e^{ikd\cdot x}$ of coefficient exactly one, impose zero Dirichlet trace on the complete walls and the three-dimensional outgoing Sommerfeld condition on each scattered wave.

If the complete complex far fields agree, B is coaxial and meets the axis. Assume exactly one lower eigenvalue than $k^2$ counting multiplicity for the azimuthal order zero Dirichlet spectrum on $\Omega=B\setminus\overline A$. For either wall, every positive smooth axial weight and every smooth axial function t strictly increasing from zero to one on the generating arc from lower to upper pole, let $z_n$ denote the far amplitude at $-d$ in $e^{ikr}/r$ units of the exterior outgoing solution with Dirichlet data the weight times $t^{2n}$. For no complex constant c can the four real numbers $\Re(cz_n)$, $n=0,1,2,3$, have strictly alternating signs. This condition uses no information about signs on the complementary part of the meridian.

In particular for every $R>0$ there exists $\delta>0$ depending only on k and R such that no such match in the stated spectral position can have the outer material B between the open balls of radii $R-\delta$ and $R+\delta$ centered at the same point of the common axis. There is no bound on derivatives or number of folds of the generating arc, nor any restriction on the inner material beyond the hypotheses. The inferences are conditional exclusions, not a determination of general N2.

## proof

Lemma 1 gives the general moment obstruction. Lemmas 2 and 3 give the asserted outer-wall exclusion for $kR\ge4$, independently of the inner material. For $kR<4$ choose the outer enclosing ball so its dimensionless radius is still below four. Its second axial Dirichlet eigenvalue is strictly above $k^2$. Indeed the degree-zero second radial zero is $2\pi$ and the degree-one first zero of $\sin x-x\cos x$ exceeds four. The function increases to $\pi$ then decreases to its still positive value at four, since $\tan(4-\pi)<4$. Larger angular degrees have no smaller first zero by radial comparison with the increasing centrifugal potential after multiplication by r. Thus the full shell has second axial eigenvalue strictly above $k^2$ by zero extension and min-max, contradicting the spectral position. This also proves uniformity in the location of the center by axial translation. There is no conclusion for an arbitrary outer wall failing to trigger the sign test.


Use AGENTS.md to verify the above proof for the statement.