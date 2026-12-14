# Analytic extension from contracting trees of simultaneous meridian contacts

## Statement

This is a local analytic continuation theorem. Its intended use is on the common complex zero curves of a physical field and its reflected conjugate in the axial single-plane problem. It permits smooth boundary coordinates which are not assumed to continue analytically, and maps between different boundary arcs. Ordinary exits with opposite endpoint in the open product can terminate a step of the argument. No global existence of the trees in the statement is asserted.

Use two plane variables \(x,y\) and \(k>0\). In a product of open sides, off \(x+y=0\), use the system
\[
 Z_{xy}=V(x,y)Z,\qquad
 V(x,y)=-\tfrac14\big(k^2+(x+y)^{-2}\big),\qquad Z\in\mathbb C^2.        \tag{1}
\]
It is symmetric in the independent variables. Use finitely many closed parameter intervals, each with an open buffer on both ends. For interval \(i\) on one of the two copies let \(X_i(t)\) be its physical coordinate on a smooth boundary arc. It is a regular simple parametrization, holomorphic on one half of a neighborhood (take the upper half), smooth on the closed half-neighborhood, locally conformal there up to the boundary, with the half mapped into the open side. The parameter on the real interval is oriented accordingly.

On each interval choose a reference trace \(F_i(x)\) of the two entries at an opposite coordinate fixed in the open side, holomorphic and smooth up to the boundary. All functions below referring to the two entries have the same regularity from the product side, including at the relevant corners, in local charts. Coordinates and traces may be localized to smaller intervals.

A step from \(i\) to \(j\) consists of a real analytic function \(h\) on an open subinterval, \(h'>0\), and a determination \(Z_e\) of (1) with source variable \(x\) written first. For all nearby real parameters one has
\[
 Z_e\big(X_i(t),X_j(h(t))\big)=0,                                     \tag{2}
\]
and \(h(t)\) belongs to the opposite interval with its buffer. Thus both arguments are on the boundary. In the intended application the zero holds also for the adjoining open-side graph. Only the boundary identity is needed. An ordinary exit at \(i\) has the analogous zero \(Z_o(X_i(t),D(t))=0\) where \(D\) is smooth and takes values in an open opposite disk, and \(Z_{o,y}\ne0\) as a vector.

We specify the compatibility of determinations used in this local result. At either endpoint of each step, and at the boundary endpoint of an ordinary exit, the following change of fixed neighbor is available. Starting with the reference determination and its fixed opposite coordinate, one can continue in the opposite coordinate to the indicated neighbor center along a finite piecewise smooth path avoiding the exceptional sum, with interior in the open side. In the variable near the given vertex, the family still satisfies (1) with smooth one-sided limits along the path. The result near the end agrees with the required determination up to a constant sign and an additive vector holomorphic **through** the corner. At an ordinary exit take this agreement in an open opposite disk. Use compatible signs on each local chart. Use compact restrictions of these data: paths can locally be taken with uniformly bounded lengths, uniform clearance from the exceptional sum, and common neighborhoods and bounds for the stated continuations, including the holomorphic additions. One can use fixed middle paths with short end extensions. Equivalently, the local trace representations (4) below, with their diagonal derivative property (5) and uniform analytic bounds, suffice. In particular the statement does not require single-valued full exterior continuation through the comparison boundary.

Normalize each step or exit at its source by multiplying \(Z_e\) by the sign for which the change of the source trace has leading term \(+F_i\). Define \(P_e=Z_{e,x}\) evaluated at its zero, with this normalization. Use the same rule for \(P_o\).

Suppose there is a rooted tree of parameter points \((i,t)\), allowing repeated points, built with the following choices at each node. The children are the targets of the selected steps. The local alternatives may vary with the node.

* Two steps have \(P_1\ne P_2\) at the node.
* One step and one ordinary exit have \(P_e\) and \(Z_{o,y}\) linearly independent over \(\mathbb C\) at their zeros.
* Two steps satisfy \(P_1=P_2=P\) on an open interval about the node. Write \(x=X_i(t)\) and \(y_1,y_2\) for their respective physical targets. Assume \(P\ne0,\ y_1\ne y_2\) at the node. Put \(I=\int_{y_2}^{y_1} V(x,b)\,db\), using its single-valued primitive. Use any of these cases
  1. \(I\ne0\) at the node.
  2. \(k^2(x+y_1)(x+y_2)+1=0\) on the interval and \(2x+y_1+y_2\ne0\) at the node.
  3. \(2x+y_1+y_2=0\) on the interval.

Use only finitely many local charts on compact subsets where the chosen conditions hold, including interval identities when used. More explicitly the real intervals on which those identities and the zero relations hold have a uniform margin about the nodes, the maps \(h\) have common positive analytic radius and bounds there, and the nonvanishings used in each choice are uniform. The tree itself need not be finite, periodic, or defined on a whole interval of starting points. Require for every path of \(n\ge1\) steps starting **at any node** that the product of its \(n\) parameter derivatives at the visited points satisfy
\[
                         \prod h'\le C\gamma^n,\qquad 0<\gamma<1 .       \tag{3}
\]

Then the boundary parametrization \(X_i\) and the reference trace in its physical coordinate \(F_i\) both admit holomorphic extension through the root. The same is true at every node. Thus if even one entry of the reference trace fails to extend through the root in the physical coordinate, such a tree is impossible. In particular this rules out a uniformly contracting pair of returning branches whenever it meets the indicated derivative tests on a compact invariant set. It does not rule out all trees with nonuniform losses at degeneracies.

## Proof

### Characteristic traces

Fix centers \(x_0,y_0\) at a step and abbreviate the source and target reference traces as \(F,G\). For the local determination normalized at the source one has, in physical coordinates,
\[
 \begin{split}
 Z(x,y)={}&F(x)+\sigma G(y)+A(x,y)\\
 &+\int_{x_0}^x K(x,y,s)F(s)\,ds+
   \int_{y_0}^y L(x,y,s)G(s)\,ds,\qquad \sigma=\pm1 .                  \tag{4}
 \end{split}
\]
The scalar kernels and vector \(A\) are holomorphic on full small polydisks with uniform bounds after shrinking. At an ordinary exit there is no \(G,L\) part. At the source one has
\[
                    K(x,y,x)=\int_{b_i}^{y} V(x,b)\,db ,               \tag{5}
\]
where \(b_i\) is the opposite coordinate of the reference. The integral is independent of paths avoiding the pole.

Here are details of the representation. For a fixed determination with data \(l(x)=Z(x,y_0),\ r(y)=Z(x_0,y)\), integrate (1) twice to get \(Z=l+r-Z(x_0,y_0)+\int_{x_0}^x\int_{y_0}^y V Z\). Iterate. In the \(n\)-th term acting on \(l\), if \(s\) is the innermost first variable, the remaining \(n-1\) first variables and \(n\) second variables are ordered. The resulting kernel is bounded on small complex segments by
\[
       M^n |x-s|^{n-1}|y-y_0|^n/((n-1)!n!)
\]
for \(M\) bounding \(|V|\). This gives a holomorphic kernel, with diagonal \(\int_{y_0}^y V(x,b)\,db\) from \(n=1\) only. The other kernel is obtained with roles reversed. The series represents the actual solution by the factorial remainder bound using path lengths and bounded solution values. Integrals on the open sides have smooth endpoint limits along short paths in the closed sides. The analytic kernels can be computed on straight segments in the full disks by independence of the inner holomorphic integrals.

The same iteration changes the opposite neighbor from \(b_i\) to \(y_0\) along the specified fixed path, based at \(x_0\). For the kernel on \(F\), replace \(|y-y_0|\) in the estimate by the whole path length. For the contribution of \(Z(x_0,b)\) along that path one integrates bounded fixed data against kernels holomorphic in the first variable, giving a holomorphic vector through \(x_0\). This uses integration of the mixed equation along the continued determination on the path, including across its chart overlaps. The input \(l\) above then has the form \(F+\int K_0 F+A_0\) after sign normalization, with diagonal kernel \(\int_{b_i}^{y_0}V(x,b)\,db\). Products of two primitive kernels have zero diagonal, as follows by integration over the intervening variable from \(s\) to \(x\). Substitution gives (4) and (5), including any holomorphic changes of determination. At an ordinary endpoint the entire \(r\)-input is holomorphic in a full disk and gets absorbed into \(A\). Uniformity follows from the compact chart assumptions and the same estimates.

### Solving for the three source derivatives

Use as unknown curve at each node \(Y(t)=(X_i(t),F_i(X_i(t)))\) with three complex entries. At a node using an ordinary exit append a fourth entry \(D(t)\). Each step evaluates the first three entries of its child curve at the child's parameter \(h(t)\). In (4) write the first integral in the parameter from the node center to the current argument, with integrand \(K(x,y,X_i(s))F_i(X_i(s))X_i'(s)\), and similarly integrate in the child's own parameter from its center for the last integral. The unknown functions occur as coordinate entries and there is no need to differentiate a trace in a physical coordinate outside its known side.

Differentiate the zero equations (2) in the parameter. In the matrix on the three current source derivatives \((\dot x,\dot F)\), the two rows for a single step are
\[
                 \big[\,P_e-F_i'(x)\ \ \mathrm{Id}_2\,\big].           \tag{6}
\]
Here \(F_i'\) denotes the physical derivative only for identifying the value on the true input. In the functional equation the first column is computed by differentiating the analytic coefficient functions and integral kernels of (4) with respect to \(x\) and adding the upper endpoint contribution \(K(x,y,x)F_i(x)\). It therefore uses no current physical trace derivative. Child derivatives on the other side of the equation have the factor \(h'(t)\). Their coefficients have the same analytic structure. At an ordinary exit one adjoins the column \(Z_{o,y}\) for \(\dot D\), zero in the step rows. The rows (6) from two steps have rank three in the first alternative. In the second alternative note \(P_o\) is proportional to \(Z_{o,y}\) by differentiation along the zero and \(X_i'\ne0\). Subtracting the two row blocks therefore gives rank four by the stated independence.

In the third alternative define, with the two targets treated separately,
\[
               C(x,y_1,y_2)=Z_{1,x}(x,y_1)-Z_{2,x}(x,y_2).
\]
The unknown \(F_i'(x)\) cancels from this expression. By (4) and (5) the result has analytic terms, primitive integrals and a current \(F_i(x)\) term with coefficient \(I\). There is no current derivative. The function vanishes along the two steps on the given interval. At the zeros its partial derivatives in the two opposite coordinates are zero by (1). Consequently \(C_x=0\) there as well, by differentiation in the parameter. Differentiating the representation of \(C=0\) therefore gives source columns
\[
                          [-I F_i'(x)\ \ I\,\mathrm{Id}_2].
\]
The kernel vectors of the first block (6) have \(\delta F=(F_i'-P)\delta x\), so these new rows act on them as \(-I P\delta x\). This suffices in case 1. If \(I\) vanishes identically, integration of the potential and \(y_1\ne y_2\) give the algebraic equation of case 2. Its derivative has nonzero source coefficient in that case. The equation of case 3 itself has coefficient two. These last two arguments use the stated interval identities, not an inference of a neighborhood identity from a pointwise zero.

Choose a square minor of full column rank at each center, uniformly invertible by the finite compact restrictions, using the augmented rows when necessary. The differentiated equations solved by that minor have the form, in centered parameters \(u\) at a node \(p\),
\[
 Y_p'(u)=\sum_{e:p\to q} M_{p,e}(u)\,Y_q'(\varphi_e(u))\,\varphi_e'(u),
 \qquad \varphi_e(u)=h(t_p+u)-h(t_p).                                 \tag{7}
\]
Unused fourth child coordinates are discarded. We use \(Y_p\) here to denote the recentered curve. The matrices are analytic functions of the current source and target entries and finitely many path integrals of the described form, possibly with differentiated holomorphic kernels. The path integrals use one derivative of an entry in the integrand. In particular the matrices contain no unintegrated derivatives of unknowns. The inverse minor is evaluated on those same variables. All functions of these arguments are uniformly holomorphic and bounded on small neighborhoods of the center data, since the center determinants are uniformly separated from zero. The actual smooth curves satisfy (7) on real intervals about the centers.

### Disc sizes and analytic continuation

Choose \(\gamma<\lambda<\lambda'<1\). At each node put
\[
 R_p=\left(\sup_{n\ge0,\ p\leadsto q,\ |p\leadsto q|=n}
                   \lambda^{-n}(h_{p\leadsto q})'(t_p)\right)^{-1},
\]
where the empty product is one. Thus \(c\le R_p\le1\) uniformly by (3), and \(\varphi_e'(0)R_p/R_q\le\lambda\) for every step, by prepending the step to paths from \(q\). For a small common \(r>0\), on \(|u|\le rR_p\),
\[
                  |\varphi_e(u)|/R_q\le\lambda' |u|/R_p .
\]
This uses the uniform second derivative bound on smaller complex disks and \(R_q\ge c\).

We give the contraction details to justify extension even for a tree with infinitely many different centers. Use the unknown derivatives \(H_p=Y_p'\), recovering \(Y_p\) by integration from its true center value. Prescribe for \(H_p\) the polynomial \(T_p\) of degree \(N\) from its true real Taylor coefficients there. Work on the closed unit ball
\[
          \|H-T\|_*=\sup_p\sup_{0<|u|\le rR_p}
                     |H_p(u)-T_p(u)|/(|u|/R_p)^N\le1 ,
\]
using complex holomorphic entries continuous on closed disks. This is a complete affine ball by division by \(u^N\). For each fixed \(N\) the polynomials are uniformly bounded after shrinking \(r\), by the smooth compact data. Bounds for \(H\), the center neighborhoods and the analytic coefficient bounds can all be chosen independent of \(N\) by shrinking \(r\) after \(N\) is fixed: the constant Taylor coefficients are uniformly bounded, and for each fixed finite degree the terms of positive order tend uniformly to zero. The path integrals are now evaluated on segments in the respective parameter disks.

Let \(\mathcal T H\) be the right side of (7). Set \(s=|u|/R_p\) and \(D_*=\|H-\widetilde H\|_*\) for differences. Differences of current entries \(Y_p\) are bounded by \(r s^N D_*\), and analogously at the child arguments, with the same bound by contraction. For every path integral entering a coefficient the difference is at most \(C_1 r s^N D_*\). Indeed the integrands have uniformly bounded Lipschitz dependence on all entries and depend linearly on an integrated derivative. The segments have length at most \(r\) and the scale along either segment is at most \(s\). The same bound, with another constant, follows for the matrix differences. The explicit child derivatives in (7) differ by at most \((\lambda')^N s^N D_*\). Consequently
\[
              \|\mathcal T H-\mathcal T\widetilde H\|_*
                      \le C_2\big(r+(\lambda')^N\big)D_* .
\]
The constants are independent of \(N\) under the choices just described. Choose \(N\) large and then decrease \(r\) so the factor is less than \(1/3\).

The defect \(\mathcal T T-T\) vanishes through degree \(N\) by the true differentiated equations. Here we included the coefficient of degree \(N\) in every polynomial while retaining norm exponent \(N\), so no smallness of that coefficient is needed. The defect is \(O_N(s^{N+1})\) uniformly by Cauchy estimates on an initially fixed sufficiently small family of disks for this \(N\). On further shrinking \(r\), the ball is mapped into itself. The contraction gives a holomorphic solution on the disks.

Exactly the same estimates give uniqueness for continuous derivatives on the real intervals within the same ball. The true derivatives belong to it for small \(r\) by the uniform real Taylor remainder with the included coefficient. Thus they agree there with the holomorphic solution. All three entries of the original curve extend. Agreement with the given half-side functions follows by boundary uniqueness on an interval, for instance by applying Morera to the difference extended by zero across that interval. Since \(X_i'\ne0\), inversion of its holomorphic extension gives extension of the original physical trace \(F_i\).

### Connection with the axial equation

For axisymmetric Helmholtz fields with coordinates \(x=\rho+iz,\ y=\rho-iz\) in a signed radial variable, conjugating by the local weight \(\sqrt{\rho}\) gives (1) by direct differentiation. The two entries may be the continued total and the continuation of its real-space complex conjugate, both multiplied by that weight. At ordinary boundary correspondences of two open sides a holomorphic local graph smooth to a boundary arc and mapping that arc into the other boundary gives an analytic step in the flattened conformal parameters by Schwarz reflection, provided its derivative is positive there. This application requires the continuation and trace compatibility stated above. No analytic continuation of the physical boundary arcs was used as an input. The argument supplies no proof that a general second sound-soft wall would force the required contractions or even this product of meridian variables.
