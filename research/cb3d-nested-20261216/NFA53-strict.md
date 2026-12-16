# NFA53-4. Strict full-matrix ordering on an open set of actual shell values

Assume a physical nested match with either meridian topology. Keep the notation of NFA53-1 and set $D=D_\Omega$. There is a nonempty open disk of target values $\alpha$ away from zero and 1, with $D(\alpha)>D(0)>0$, on which **every** meridian preimage is interior, off-axis and regular and the whole finite list obeys
\[
 \boxed{\quad
 \sum_{w(x_i)=\alpha}
     \frac{\rho_i X_i X_i^t}{|J_i|}
       +\varepsilon I
      \ \le\ k\sum_{w(x_i)=\alpha}\operatorname{sgn}J_i\,\rho_i^2 I
       \quad}                                                       \tag{1}
\]
for one strictly positive $\varepsilon$. Here the list is of the shell, $w=\bar p U$, $X=Dw$, $J=\det X$. No global multiplicity bound is required.

Consequently on this disk
\[
           k\sum_i\operatorname{sgn}J_i\,\rho_i^2
                      \ge \sum_i\rho_i+\varepsilon .                \tag{2}
\]
In an off-axis shell there are equally many positive and negative inverse points, and some two genuine points with the same $w$ satisfy $\rho_+-\rho_->1/k$. If the shell meets the axis, the same conclusion holds unless a positive inverse with $\rho_+>1/k$ is paired to an uncompensated axis degree. All constraints apply on an open set; isolated coincidences, pressure turns and interior critical values are insufficient to account for (1).

## 1. The maximum lies away from the zero target

The continuous Airy potential $D/(4\pi^2)$ is compactly supported by NFA53-1. Also $D(0)=\int_\Omega |\Im(\bar U\nabla U)|^2/|U|^2>0$ by NCM36-01. For completeness the zero total trace and Green identity equate the full energy with $k^2\int|U|^2$, and the longitudinal conserved current integrates to zero. These facts give the formula after splitting the energy into modulus and phase parts a.e. Vanishing would force a constant phase on a ball and hence on the connected own exterior by continuation, impossible at the prescribed plane and its real remote end.

Let $\mu$ be the total angular pressure measure at the zero target of N76, counting the two walls with their inward-fluid directions and any regular common internal zero sheets with both directions. Its mass is positive from the genuine conormals. Write $\mathcal S$ for the compact shell stress. N76 gives
\[
                  \operatorname{tr}\mathcal S(B_t(0))
                         =t\,\mu(\mathbb S^1)+o(t).
\]
Indeed the limiting radial rays have no mass on the unit circle, and the convergence holds for the trace on disks: the positive energy measures have this convergence by the zero-sheet calculation in N76, and the weighted absolute Jacobian part is $o(t)$ by that same calculation since it vanishes on the regular zero sheets and is controlled by the energy elsewhere. From $\Delta D=4\pi^2\operatorname{tr}\mathcal S$,
\[
        \fint_{|\alpha|=t} D(\alpha)
                   =D(0)+2\pi t\mu(\mathbb S^1)+o(t).               \tag{3}
\]
One may obtain this by integrating the distributional radial equation for the circular mean. Its derivative is $2\pi\operatorname{tr}\mathcal S(B_t)/t$ a.e., with no extra logarithmic term because of continuity at zero and the displayed linear mass bound. Thus $\max D>D(0)$ irrespective of periods.

## 2. Local semiconvexity without a finite-fold assumption

The signed pushforward $w_*(KJ\,d\rho dz)$ has an essentially bounded density on any compact target set $E\subset\mathbb C\setminus\{0\}$. We give the detail because multiplicities can change at folds and there is no assumed global analytic extension across the inner wall.

Extend $w$ of the shell by zero off the shell. On every fixed vertical line of radius $r\ge0$ this gives a continuous compactly supported path $z\mapsto w(r,z)$ of uniformly bounded length by piecewise smoothness, the zero traces and bounded first derivatives. Equivalently the one-dimensional restriction is Lipschitz by applying the derivative bound on each open fluid interval and using the zero extensions. Write $n(r,\alpha)$ for its winding about $\alpha$ whenever the line misses that value, with $z$ increasing.

The preimage of $E$ on the closed shell is compact away from the two walls. On every vertical line meeting it, $w$ is nonconstant in the relevant fluid interval: a nonzero constant would propagate by real analyticity in $z$ to an endpoint on a true zero wall. The same is true on a free axis interval, with ordinary analytic continuation in signed cylindrical radius near the axis from the three-dimensional regular solution. At each point of the preimage some positive-order $z$ derivative of some real linear component is nonzero. Cover the preimage by finitely many open boxes in which the chosen derivatives stay nonzero. The signed-radius extension is used only for axis boxes. On the complement the distance in the value plane from $E$ is bounded below by a positive number. On each box the selected component minus that of $\alpha$ has at most a fixed number of zeros along the vertical interval, by Rolle's theorem with the nonvanishing highest derivative. Thus the net variation of an argument of $w-\alpha$ on any subinterval there is uniformly bounded, since each portion staying in one open half-plane has argument change at most $\pi$. Partition the vertical line by the finitely many box heights, choosing a covering box on each covered portion. The other portions cost a bounded multiple of the full line length in the value plane by the distance bound. This proves a uniform bound on $|n(r,\alpha)|$ whenever defined for $\alpha\in E$.

For almost every $\alpha\in E$ the inverse points lie off the axis and are regular and finite in number. On a sufficiently large rectangle $[r,R]\times[-R,R]$ the outer three sides have zero image and the left side runs downwards, so for radii unequal to the inverse radii the planar degree formula gives
\[
               n(r,\alpha)=-\sum_{\rho_i>r}\operatorname{sgn}J_i.
\]
One can use small disks around the inverses and homotopy of the boundary maps in the complement of $\alpha$, so the extension through a material interface need not be differentiable. It follows that
\[
      k\sum_i\operatorname{sgn}J_i\,\rho_i^2
                       =-2k\int_0^\infty r\,n(r,\alpha)\,dr .       \tag{4}
\]
The left side is the density asserted above by change of variables on regular charts and the zero Jacobian on the critical set. Formula (4) proves its bound.

By (4) of NFA53-1 and linearity of the cofactor on symmetric two-by-two matrices,
\[
 D^2D=4\pi^2 w_*\{\rho\operatorname{cof}(XX^t)\,d\rho dz\}
                           -4\pi^2 w_*\{KJ\,d\rho dz\} I .
\]
The first term is positive semidefinite as a matrix measure. Thus on any compact target disk avoiding 0 the continuous function $D$ is semiconvex, since its distributional Hessian is bounded below by a constant times $-I$. Adding the appropriate positive quadratic and smoothing locally gives convex smooth approximants on smaller disks and hence the assertion by continuity.

## 3. Sliding a full set of supporting planes

Take a large target disk containing the support of $D$ in its interior. For all sufficiently small $\varepsilon_0>0$ and all real vectors $b$ in a sufficiently small open disk, the maximum of
\[
                          D(\alpha)+\varepsilon_0|\alpha|^2-b\cdot\alpha
\]
on this closed disk is strictly interior and lies in a common compact set away from zero where $D>D(0)$. This uses (3) and the positive strict gap from the boundary values. Put $H=D+\varepsilon_0|\alpha|^2$. The union of these contact points has positive planar area. Here are elementary details. At each such point $x$ the affine upper support of slope $b_x=b$ and the local lower quadratic supports by semiconvexity imply differentiability with that unique gradient. The lower supports have the form
\[
 H(z)\ge H(x)+b_x\cdot(z-x)-C|z-x|^2
\]
on uniform small disks by compactness. At two nearby contacts $x,y$, combine the upper support at $x$ and the lower support at $y$, using also the lower bound from $x$ to $y$. Take $z=y+|x-y|(b_y-b_x)/|b_y-b_x|$ if the denominator is nonzero. This gives $|b_y-b_x|\le2C|x-y|$. Thus the gradient on the contact set is locally Lipschitz. Since its image contains the small open disk of slopes, the contact set cannot have zero area. Equivalently take a smaller closed disk of slopes first for compactness.

By Sard and the null measure of the axis image we can choose a regular contact off those images and also off 1. On its neighborhood compactness gives just finitely many ordinary inverse sheets with smooth data. The distributional Hessian formula there gives a smooth Hessian, with $D^2D\le-2\varepsilon_0 I$ at the contact. By continuity this forces (1) on a smaller disk with some $\varepsilon>0$. The list is nonempty by the inequality. Taking the trace and using $\operatorname{tr}(X_i X_i^t)\ge2|J_i|$ gives (2). For equal numbers of positive and negative signs, pair them arbitrarily. If all positive-minus-negative radius differences were at most $1/k$, then summing $k(\rho_+^2-\rho_-^2)\le\rho_++\rho_-$ would contradict (2). In the off-axis case boundary degree is zero as all complete walls have value zero. When free axis intervals occur, balance the two sign lists by radius-zero entries representing the net axis winding (4). The same proof applies, and the strictly larger positive radius must be genuine.

This result resolves the critical-value issue for a **summed** extremum. It does not force coincidence of two individual action Hessians as in N438, nor impose any topology or regularity on critical curves. Its proof in the shell uses nonconstant phase, zero walls and the real equation. The corrected R998 double wall has those properties too. In particular (1) cannot be used as a pure-wave exclusion by itself.