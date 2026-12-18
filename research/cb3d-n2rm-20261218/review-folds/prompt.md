Run_id: 20261218T062919Z_5e0c5f562894. Statement: For any $k>0$ and any prescribed nonempty finite set of distinct real axial test heights $t_i$, there exist legal smooth strictly nested coaxial bodies A and B, with all $t_i$ in the open material axis interval of A, having the following obstruction to a method of proof. Use the functions and three **relaxed** nonnegative finite measures of Z1. All assertions concern those continuous moment constraints on this geometry, without assuming the bodies have a prescribed spectral position or common far field.

1. There is a nonnegative direction satisfying the homogeneous moment equations for **every** common holomorphic test simultaneously, with zero individual quadratic moments, all sampled $L_i$ zero, and all sampled bulk and both sets of wall costs strictly positive. Consequently no certificate (M3) with these points, arbitrary affine slopes and any nonzero collection of nonnegative test weights exists, even allowing an arbitrary single common holomorphic test.
2. For every finite list of common holomorphic tests, any prescribed opposite triples of quadratic moments, and arbitrary prescribed real $L_i$, there are simultaneous measures satisfying the selected equalities exactly, having full support on all three components, with each sampled bulk cost and each wall cost larger than any prescribed finite thresholds. Hence the relaxed inequalities for these points, including arbitrary finite-valued quadratic penalties in $L_i$ of either sign, cannot by themselves yield a universal exclusion. This is still true requiring smooth positive densities on the open arcs and open meridian, in the sense of Z3.

The geometry may depend on the finite point set. Neither a single geometry defeating every possible choice of axial points nor feasibility of a nonhomogeneous full infinite moment problem is asserted. No spectral, field, or physical counterexample is being constructed.. Proof:
# A folded-geometry countertest to the moment relaxation

# Lemma Z1. A one-dimensional positive measure

## statement

Use coordinates $x=\rho,z$ and $w=z+ix$. Let M be the positive-radius meridian of a strictly nested shell, with the material-outward normals $(a,b)$ on each of its complete meridian arcs. For any P holomorphic on a neighborhood of the closed meridian and its complex conjugate and respecting conjugation, use
\[
 h_D[P]=\Im((a+ib)^2P(w))/x,\qquad
 V[P]=\frac{(4k^2+x^{-2})F_{xx}-3x^{-3}F_x+3x^{-4}F}{2x},\quad F=\Im P(w).
\]
For finite nonnegative measures $\lambda_A,\lambda_B,\eta$ on the disjoint union of the two compact wall arcs and the closed meridian the equalities in the relaxation are
\[
 \sum_D\int h_D[P]\,d\lambda_D=\int V[P]\,d\eta,\qquad
 \int (h_D[1],h_D[w],h_D[w^2])\,d\lambda_D=b_D^*,\quad b_A^*=-b_B^*.   \tag{Z1}
\]
The first equality is imposed for the common tests under consideration. For each selected axial point $t_i$ define $r_i^2=x^2+(z-t_i)^2,\ \zeta_i=(z-t_i)/r_i$, and
\[
 l_i=\zeta_i/r_i^4,\quad L_i=\int l_i\,d\eta,\qquad
 c_i=4\{r_i^{-6}+k^2(1+\zeta_i)(1-4\zeta_i)r_i^{-4}\},\qquad
 \kappa_{D,i}=h_D[-1/(w-t_i)].
\]
The bulk and wall costs are $\int c_i\,d\eta$ and $\int\kappa_{D,i}\,d\lambda_D$ respectively. These kernels are continuous on their corresponding compact sets for $t_i\in I_A$. At a smooth pole $a=O(x)$ with a smooth quotient, and $F/x$ is smooth in $z,x^2$ at free real points of the test. The latter also follows by Taylor expansion. All values at the axis use these limits.

Suppose at a fixed height $z_0$ a closed horizontal segment with radii $0<a_1<a_2<a_3$ from $a_1$ to $a_3$ lies in $\bar M$. Its endpoints and the point at $a_2$ belong to the same wall D. The tangents are vertical at both ends and horizontal at $a_2$. All other points of the segment are in M. There is a nonzero solution of (Z1) with both $b_D^*=0$, supported on this segment for the bulk and at those three points for the wall, for **all** common tests P. Its bulk measure has full segment support. The two endpoint atoms can be chosen to sum to one, with the middle atom of weight one.

## proof

Put $v=x^2$ and $G(v,z)=F(x,z)/x$. Direct differentiation gives
\[
 V[P]=(2+8k^2v)G_{vv}+12k^2G_v=\mathcal D G.                         \tag{Z2}
\]
Indeed $F_x=G+2vG_v$ and $F_{xx}=6xG_v+4x^3G_{vv}$. At a vertical tangent h equals G and at a horizontal tangent h equals $-G$. For $P=1,w,w^2$, G is respectively $0,1,2z$.

On $[v_1,v_3]$, $v_j=a_j^2$, choose the increasing coordinate $\chi$ with $\chi'=(2+8k^2v)^{-3/2}$. Thus $\mathcal D\chi=0$. With $y=\chi(v)$ and $g(y)=G(v,z_0)$,
$\mathcal DG=(2+8k^2v)(\chi')^2 g''(y)$. Let $y_i=\chi(v_i)$, $\theta=(y_3-y_2)/(y_3-y_1)$. Twice integrating by parts against the piecewise linear tent
\[
 T(y)=\begin{cases}\theta(y-y_1)&y\le y_2,\\(1-\theta)(y_3-y)&y\ge y_2\end{cases}
\]
gives
\[
 \theta g(y_1)+(1-\theta)g(y_3)-g(y_2)=\int_{y_1}^{y_3} T(y)g''(y)\,dy .
\]
Use the three positive wall masses $\theta,1,1-\theta$, and for $\eta$ transport $T(y)dy/[(2+8k^2v)(\chi')^2]$ to the segment. This proves the equality for every P. The individual three quadratic moments vanish by the values of G above.

# Lemma Z2. A geometry for any prescribed finite set

## statement

There are legal smooth A and B admitting configurations as in Z1 on each wall at $z_0=t_i\pm\delta$ for each i, for all sufficiently small $\delta>0$ with the construction below. The tangents at the endpoints can be kept vertical on neighborhoods. Nonnegative combinations of the homogeneous directions realize every prescribed finite vector $(L_i)$. One combination gives all $L_i=0$ with all costs strictly positive.

## proof

Choose $\delta$ small so that all levels $t_i\pm\delta$ have disjoint slabs of half-height $\delta/3$, and the distances between two distinct test heights, if any, exceed $10\delta$. Both bodies have long central cylindrical cores with axial end caps well beyond these slabs. Work in radii $X=x/\delta$ and height $Z=(z-z_0)/\delta$ in a slab. The core radii are 1 and 6. The meridian proceeds upward on each cylinder, except for the following replacements with $\epsilon=1/5$.

On A go from $(1,-\epsilon)$ horizontally to $(4,-\epsilon)$, vertically to $(4,\epsilon)$, left to $(3,\epsilon)$ and down to $(3,-\epsilon/2)$. Go left to $(1,-\epsilon/2)$ on the graph
\[
 Z=-\epsilon(1-\psi(X-2))/2,
\]
then continue upward on the core. Here $\psi$ is a nonnegative smooth bump of support in $(-1/2,1/2)$, maximum one only at zero and derivative zero there. At $Z=0$ the interval $[1,3]$ is in the fluid of A except for its ends and the contact at 2, and is entirely inside B.

On B go from $(6,-\epsilon)$ to $(10,-\epsilon)$, then to $(10,\epsilon/2)$. Go left to $(8,\epsilon/2)$ on the graph
$Z=\epsilon(1-\psi(X-9))/2$, then down to $(8,-\epsilon/2)$, left to $(6,-\epsilon/2)$, and continue upward. At $Z=0$ the interval $[8,10]$ is in the material of B except for its ends and the contact at 9, and entirely outside A. The curves do not cross themselves. The material is on the left in the $(X,Z)$ plane. Round the finitely many corners in mutually disjoint small disks away from the designated horizontal segments, keeping the straight arcs outside the disks. This can be done by replacing the graph of an absolute value in rotated coordinates by its convolution with a smooth compactly supported even mollifier at a sufficiently small scale. Thus all specified tangencies are preserved. The inner body remains inside radius $5\delta$ and the outer contains the core of radius $5\delta$ throughout these heights.

For example the end caps can be made by continuing the cylinders far beyond the slabs to horizontal terminal disks at different heights, rounding their rims by the same procedure. Extend B in both directions strictly beyond the entire A, leaving the radius of B at least $5\delta$ throughout the height range of A. Both arcs have just two axis points with flat smooth pole disks. Their revolutions are embedded smooth spheres with one-sided bounded open connected interiors and connected exteriors by separation. They are strictly nested, and all $t_i$ lie in the open axial interval of A. No claim about suitability of planar patches for an actual match is needed. Only the specific tangencies and zero curvature at the vertical endpoint contacts are used below.

Normalize each Z1 direction to have unit bulk mass. At the two levels for i we have $\delta\le x\le10\delta$, $z-t_i=\pm\delta$, so $l_i$ has fixed sign $\pm$ and magnitude at least $101^{-5/2}\delta^{-4}$. Its own $c_i$ is bounded below by a positive constant times $\delta^{-6}$ for sufficiently small $\delta$. For the wall of this segment the corresponding $\kappa_{D,i}$ integral equals the bulk integral of
\[
 V[-1/(w-t_i)]=4\{r_i^{-6}+k^2(1-4\zeta_i^2)r_i^{-4}\}
\]
by Z1, with the other wall measure zero. This formula follows from (Z2) with $G=1/r_i^2$ and also gives a positive lower bound of order $\delta^{-6}$. All the corresponding moments and costs for different test heights are bounded uniformly as $\delta\downarrow0$, since the distances are then bounded below independently of $\delta$. For the wall costs use the last V formula, so no estimate of the individual atom sizes is needed.

For each i add the two directions at its plus level, one for each wall, and do the same at its minus level. Divide each resulting triple of measures by the absolute value of its own $L_i$, which is bounded above and below by positive multiples of $\delta^{-4}$. The vectors of L values form two square matrices of columns $M_+,M_-$ tending respectively to the identity and its negative. Use coefficients one for the minus columns and $-M_+^{-1}M_-\mathbf1$ for the plus columns. These are positive for small $\delta$, tending to one, and the total L vector is zero. The diagonal costs on each wall and in the bulk grow at least like a positive multiple of $\delta^{-2}$, with off-diagonal costs $O(\delta^4)$. Thus all costs are strictly positive. Since $M_+$ is invertible and this null combination has strictly positive coefficients, adding a sufficiently large multiple of it to a signed solution using $M_+$ gives nonnegative coefficients realizing any prescribed L vector.

# Lemma Z3. Exact finite right sides

## statement

On a fixed sufficiently small construction of Z2 with the selected heights, every finite list of common tests admits solutions of (Z1) with arbitrary prescribed opposite triples of wall moments. The right sides for the L values can also be prescribed arbitrarily and all the sampled costs can be made simultaneously arbitrarily large. Full support with smooth positive densities in the open arcs and M, relative to arclength and area, respectively, is possible.

## proof

Consider a linear combination of the finite equality rows other than the L values, nonnegative on the entire disjoint union. It has the form
\[
 h_A[P+Q_A]\ge0,\qquad h_B[P+Q_B]\ge0,\qquad -V[P]\ge0 ,
\]
with P in the real span of the common tests and $Q_D$ real quadratic polynomials of degree at most two. Pair this with a Z1 homogeneous direction. All nonnegative terms must vanish separately, including the wall values at its three atoms and $V[P]$ along the whole segment. At each interior fluid point of the segment $\partial_z V[P]=0$ as well, since V has a maximum there. Continuity extends this conclusion throughout the segment.

For this wall D apply (Z2) to $G=\Im(P+Q_D)/x$. Both G and $G_z$ on the segment solve $\mathcal D g=0$, since $V[Q_D]=0$. At both endpoints $G=0$ and $G_z=0$ because the vertical wall is straight there, h equals G along that wall, and h has minimum zero. The only solution of this second order equation with two zero endpoint values is zero, by the increasing coordinate of Z1. Thus $\Im(P+Q_D)$ and its z derivative vanish along the segment. By the Cauchy–Riemann equations the real part is constant along it as well. The holomorphic identity theorem implies that $P+Q_D$ is a real constant on the component containing $\bar M$, which is connected. The constant must vanish since $h_D[1]=2ab/x$ takes both signs, for instance on the two rounded rims of the terminal disks. Apply this argument on each wall. Thus $Q_A=Q_B$ and every such nonnegative linear combination is identically zero, also pairing to zero against the required right side because the triples are opposite.

Here is the finite-dimensional cone argument in detail. Let $\psi$ be the vector of those equality rows evaluated pointwise. By the preceding paragraph every linear functional nonnegative on its image vanishes there. The span of the image is the whole closure of its positive cone by separation in that span. Moreover the target is in the span because every annihilator vanishes on the target. The same conclusions hold for the cone of moments of smooth nonnegative densities compactly supported in the open pieces, since these approximate point masses in the finite moments by continuity and density of the open pieces. A convex cone dense in a finite-dimensional vector space equals it. Surround any target by a full-dimensional simplex in the space and approximate its vertices within the cone, preserving interior membership. The zero-dimensional case is immediate. This gives the prescribed equality values.

Next use the finite atomic and segment directions of Z2 to adjust the L values by any amount without changing the earlier equalities, then add a large multiple of the simultaneous zero-L direction to meet any strict cost thresholds. To justify the final density assertion, first note that the cone of all nonnegative measures for the equality moments **including L** is now the product of the preceding span and the entire L space. The simplex argument applies there again, so the same is true with compactly supported smooth nonnegative densities. Approximate the solution with strict cost slack by such densities in every moment and cost. Correct the small equality error by adding small nonnegative combinations of fixed smooth densities realizing positive and negative basis vectors of this product space. The coefficients tend to zero, so the cost slack persists. To have everywhere positive density on the open pieces add a sufficiently small smooth integrable strictly positive background before this correction. It may vanish to all orders at the endpoints and the shell boundary by a convergent positive sum of smooth interior bumps. No prescribed relation to the physical pressure or its phase derivative is implied.

# Theorem. A common obstruction for every preassigned finite axial sample set

## statement
For any $k>0$ and any prescribed nonempty finite set of distinct real axial test heights $t_i$, there exist legal smooth strictly nested coaxial bodies A and B, with all $t_i$ in the open material axis interval of A, having the following obstruction to a method of proof. Use the functions and three **relaxed** nonnegative finite measures of Z1. All assertions concern those continuous moment constraints on this geometry, without assuming the bodies have a prescribed spectral position or common far field.

1. There is a nonnegative direction satisfying the homogeneous moment equations for **every** common holomorphic test simultaneously, with zero individual quadratic moments, all sampled $L_i$ zero, and all sampled bulk and both sets of wall costs strictly positive. Consequently no certificate (M3) with these points, arbitrary affine slopes and any nonzero collection of nonnegative test weights exists, even allowing an arbitrary single common holomorphic test.
2. For every finite list of common holomorphic tests, any prescribed opposite triples of quadratic moments, and arbitrary prescribed real $L_i$, there are simultaneous measures satisfying the selected equalities exactly, having full support on all three components, with each sampled bulk cost and each wall cost larger than any prescribed finite thresholds. Hence the relaxed inequalities for these points, including arbitrary finite-valued quadratic penalties in $L_i$ of either sign, cannot by themselves yield a universal exclusion. This is still true requiring smooth positive densities on the open arcs and open meridian, in the sense of Z3.

The geometry may depend on the finite point set. Neither a single geometry defeating every possible choice of axial points nor feasibility of a nonhomogeneous full infinite moment problem is asserted. No spectral, field, or physical counterexample is being constructed.

## proof

Z1 and Z2 give the direction asserted in part 1. To spell out the obstruction, the first two inequalities of (M3) for arbitrary real slopes $m_i$ would be
\[
 h_D[P+Q_D]\ge\sum_i\theta_{D,i}\kappa_{D,i},\qquad
 -V[P]\ge\sum_i\gamma_i(c_i-m_i l_i)
\]
with nonnegative weights $\theta_{D,i},\gamma_i$ not all zero. Pairing with that direction gives zero on the left from the homogeneous equations and a strictly positive number on the right. This contradicts those two inequalities alone. Part 2 is Z3 applied to thresholds including the prescribed penalties evaluated at the chosen L values. The relaxed solution may depend on the finite list of rows and thresholds. In particular these directions do not preserve a separate spectral calibration, a measured pressure profile, or any exogenous mass cap. They do not show that a real physical pair passes the tests.


Use AGENTS.md to verify the above proof for the statement.