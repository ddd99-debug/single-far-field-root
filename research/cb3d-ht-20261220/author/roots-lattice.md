# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A developed lattice need not have a reciprocal vector along the curvature direction

This author supplement to [roots-cylinder.md](roots-cylinder.md) treats a genuinely oblique lattice, including irrational orientations. We retain all the actual physical hypotheses, the coefficient-one incident plane, the cylinder (C1), the two sorted profiles in (C2), and the full physical proof taking the cell limit. Replace the rectangular period lattice in the developed coordinates by any full-rank lattice $\Lambda\subset\mathbb R^2$. Its reciprocal lattice is
\[
      \Lambda^*=\{G:G\cdot v\in2\pi\mathbb Z\text{ for all }v\in\Lambda\}.
\]
For the irrational case assume the coincidence set of the two limit profiles is empty or that its graph consists of finitely many smooth compact arcs and their endpoints. It is also enough for that graph to have zero ordinary $H^1$ capacity in the three-dimensional cell. No simplicity of a chamber level or of diffraction thresholds is assumed.

**Claim.** Under these hypotheses and $c\not\equiv o$ the genuine bounded obstacles cannot match along the given sequence. The limit graph condition in the irrational case is used only to test an upper conormal by restriction of a source measure. The rectangular result of the cylinder proof did not need it.

## 1. The analytic equations

The proof through (C9) on the torus $\mathbb R^2/\Lambda$ is unchanged. In (C4) average with the probability area of this torus and use the Fourier exponentials with $G\in\Lambda^*$. The two components of the fixed experiment are $(\alpha,b)$ with $\alpha$ varying on a real interval and $b$ constant. Each root is now
\[
                 \gamma_G(\alpha)^2
                 =1-(\alpha+G_1)^2-(b+G_2)^2 .                     \tag{D1}
\]
The homogeneity and real coercivity proof in §3.1 there never used the shape of the fundamental parallelogram. The same meromorphic continuation argument works with (D1), since the root set is locally finite by discreteness of the reciprocal lattice. As there, the identity of the two fields above the upper graph holds on every continued branch reached from the initial open interval. Choose a smaller real interval $I$ of regular physical values with closure avoiding all root zeros.

If $\Lambda^*$ contains a nonzero horizontal vector $(g,0)$, choose $g>0$ and use exactly the continuation by shifts $N(g,0)$ in §4 of the cylinder proof. The triangular rows at $M(g,0)$ still have (C11)–(C12), and no condition on the other lattice points is needed.

Assume henceforth
\[
                    \Lambda^*\cap(\mathbb R\times\{0\})=\{0\}.
                                                                    \tag{D2}
\]
There are reciprocal vectors $G_j$ with $G_{j,1}\to+\infty$ and $G_{j,2}\to0$ nonzero and distinct. Indeed the vertical projections of two lattice generators have irrational ratio by (D2). The pigeonhole principle on fractional parts gives nonzero integer combinations arbitrarily close to zero in vertical projection. Discreteness forces unbounded horizontal components, and changing sign and taking a subsequence suffices.

### 1.1. Exceptional sign choices in continuation

We record a useful detail of (D2). Only **finitely many** real values of $\alpha$ are zeros of two distinct rows in (D1), or double zeros of one row. For a coincidence of rows $G,H$, the point $(\alpha,b)+G$ lies on the unit circle and on its translate by $G-H$. There are finitely many possibilities for nonzero $G-H$ of length at most two, and at most two intersection points per choice. The vertical coordinate of the point specifies $G_2$ and hence by (D2) specifies $G$ uniquely. A double zero requires $b+G_2=\pm1$, again with finitely many possibilities. This proves the assertion.

Take an initial point $\alpha_*$ inside $I$ and a smaller open interval $I_0$ about it with compact closure in $I$. Pass to large $j$ so that the whole target interval $I_0+G_{j,1}$ has no zeros. Indeed after reindexing by $G_j$ the target parameters are $(\alpha,b-G_{j,2})$ with $\alpha\in \bar I_0$, and the possible nearby root zeros involve only finitely many lattice indices. Choose the same regular real path as in the cylinder proof from $\alpha_*$ to $\alpha_*+G_{j,1}$ with small complex detours. At every simple noncoincident crossing choose the semicircle giving the physical branch on the next real interval. At the finitely many exceptional crossings permit any signs, except that the initially forced row must be continued to its physical positive imaginary root on crossing its positive threshold. This is possible by taking the lower semicircle there, independently of the other rows.

There is consequently a **fixed finite set** $\mathcal B\subset\Lambda^*$ such that all the original rows outside $\mathcal B$ end on the physical branch at every target. Take all rows involved in the finitely many exceptional crossings, and include row zero if convenient. Other simple real crossings are handled individually. Small detours can be chosen in disks disjoint from all other root zeros on the finite path. Isolated solution poles do not affect these statements by the meromorphic continuation proof. After gauge shifting, the potentially incorrect branches are confined to $G_j+\mathcal B$, hence they leave every fixed finite set of indices. The new forced row $G_j$ is always physical in the sense of the sign just specified.

As in the cylinder proof choose one $\alpha_0\in I_0$ avoiding poles at every translated target. Multiplication by $e^{iG_j\cdot\theta}$ returns the continued functions to the real quasi-momentum
\[
                    \xi_j=(\alpha_0,b_j),\qquad b_j=b-G_{j,2}.
\]
The shifted chamber vector $d_j$ belongs to the same fixed test space $\mathcal H$ of (C10) and solves (C10) at $\xi_j$. The difference here is that the real parameters $b_j$ are **distinct** and converge to $b$. A direct dimension count at a single momentum is not yet available.

## 2. A finite analytic frame for the full chamber

Consider the chamber form of (C10) on the fixed closed subspace $\mathcal H$, with $\xi=(\alpha_0,z)$ and complex $z$ near $b$, expanding the horizontal factors as in §3.2 of the cylinder calculation. The form defines an analytic operator from $\mathcal H$ into its dual. At $z=b$ this operator is Fredholm of index zero since adding a large mass term makes it coercive and the mass embedding is compact. Split off its finite-dimensional kernel and cokernel at $b$. The complementary block stays invertible in a disk about $b$ by the inverse series. Elimination reduces the kernel problem to a finite square analytic matrix. If its maximal rank in this disk is $r$, choose a nonzero $r$-minor and shrink the disk so that this minor never vanishes in the punctured disk, using the constant minor one when $r=0$. Solve the pivot equations for the pivot coordinates as meromorphic linear functions of the remaining coordinates. The other equations follow by rank. Multiplying by the pivot determinant and restoring the complementary block produces finitely many analytic vectors $d_1(z),\ldots,d_q(z)$ spanning the full kernel for every $z\ne b$ close enough. Their values at $b$ may be dependent. They solve the chamber equation also at $b$ by analyticity. If there are no such nonzero vectors on the punctured disk, the shifted chamber vectors vanish eventually, which already contradicts the nonzero forced row by unique continuation as in (C11).

For the rest of this proof write $D_j$ for the shifted physical-continuation chamber vectors previously denoted $d_j$, to distinguish them from this analytic frame. The finite frame is constructed from the volume form and has no prescribed upper radiation or Cauchy extension.

### 2.1. Upper conormals as analytic functionals on the frame

For each analytic vector $d_s(z)$ use its ambient zero extension and put
\[
            \nu_s(z)=\big(\partial_t^2+(D_\theta+i\xi)^2+1\big)d_s(z)
\]
as a distribution on the periodic cell with the vertical ends outside the chamber. Its support is on the two height graphs. It is a finite measure, with variation bounded uniformly on a smaller disk of complex $z$. Here is a proof that does not assume regularity at a pinched edge.

In the open difference region the ordinary Laplacian of $d_s(z)$ equals
\[
           F=-2i\xi\cdot D_\theta d_s(z)
                              +(\xi\cdot\xi-1)d_s(z),
\]
which has uniformly bounded mass norm. This weak relation holds for all tests in $\mathcal H$ by the chamber form, integrating the cross derivative by parts on the ambient torus for zero extensions. For a real part $v$ of the vector and the corresponding real part $f$ of $F$, convexly smooth $v^+$ with derivative zero at the origin. The derivative times a nonnegative smooth test belongs to $\mathcal H$ by the Sobolev chain rule and the support definition. The result is
\[
                 \Delta v^+\ \ge\ \mathbf1_{v>0} f
\]
in distributions, by dominated convergence, using a smoothing with derivative zero on the nonpositive half-line. Use $-v$ as well. The difference of these identities with their nonnegative error measures gives a uniform variation bound for $\Delta v$, since the positive measures have masses bounded by testing against a cutoff equal to one on the fixed support. The same argument for the imaginary component and the lower derivatives in $\nu_s$ proves the asserted bound. The positive measures are locally in $H^{-1}$ as well, being differences of an $H^{-1}$ Laplacian and a mass function. They assign no mass to a set of zero $H^1$ capacity by testing against arbitrarily small norm cutoffs. A compact smooth arc in three dimensions has that capacity: use a radial cutoff about the arc decreasing linearly in the logarithm of distance between $\delta^2$ and $\delta$. The tube-volume bound $O(r^2)$ gives squared gradient cost $O(1/|\log\delta|)$ by dyadic summation, and the mass term vanishes. Slightly enlarging and smoothing the cutoff preserves the bound.

The distribution $\nu_s(z)$ is analytic as an $H^{-1}$ distribution. Its integral against any fixed bounded Borel test on the support is analytic as well. For continuous tests use uniform approximation by smooth tests and the uniform variation bound. For a bounded Borel test, one may equivalently apply the Cauchy formula to the measures: the integrals of continuous tests on a parameter circle define bounded measures by duality, and the Cauchy power-series coefficients have variation at most $C r^{-k}$ for the chosen parameter radius $r$. Their norm-convergent series on smaller disks equals $\nu_s(z)$ on all continuous tests by the scalar Cauchy formula, hence as measures. In particular restriction to the Borel graph $t=o(\theta)$ preserves this analyticity, and the coincidence set has no mass by the preceding capacity argument.

## 3. A common finite list of pressure rows

Shrink the disk about $b$ so that for every $G\in\Lambda^*$ the functions
\[
             \lambda_G(z)=
             \sqrt{1-(\alpha_0+G_1)^2-(z+G_2)^2}
\]
have analytic branches with the physical value at $b$. This is possible on a **single disk** by absence of zeros at $(\alpha_0,b)$ and local finiteness. For each $G$ form the row of $q$ analytic functions
\[
   \ell_{G,s}(z)=
       -e^{-i\lambda_G(z)T}
         \int_{t=o(\theta)}
                 e^{-iG\cdot\theta+i\lambda_G(z)t}\,d\nu_s(z).
                                                                    \tag{D3}
\]
Measures and Fourier coefficients use the same probability area convention. The row may be large for large $G$, which does not affect the following finite-rank argument.

At a shifted parameter $b_j$, choose $v_j\in\mathbb C^q$ with $D_j=\sum_s v_{j,s}d_s(b_j)$. Let $\widetilde V_j,\widetilde W_j$ be the shifted lower and upper fields. Then
\[
      \ell_G(b_j)v_j
            =(\partial_t-i\lambda_G(b_j))(\widetilde V_j)_G(T).
                                                                    \tag{D4}
\]
Indeed the upper-sheet restriction of the source of $D_j$ is the **negative** of the source of the upper field extended by zero below its graph. The lower field is homogeneous across each open upper face, and the coincidence set has no mass. For the last assertion the same convex test proof applies to the Dirichlet upper and lower fields locally in the collar of their graphs, using a vertical cutoff away from $T$. On the upper outer collar $\widetilde V_j=\widetilde W_j$. The $G$-coefficient of the latter zero-extended field solves the scalar distribution equation $w''+\lambda_G(b_j)^2w=\mu_G$ with zero data below the graph. Multiplication by $e^{i\lambda_G(b_j)t}$ and integration give
\[
       (w'-i\lambda_G(b_j)w)(T)
          =e^{-i\lambda_G(b_j)T}\int e^{i\lambda_G(b_j)t}\,d\mu_G(t),
\]
which proves (D4), including its sign. We did not assume an extension of an arbitrary analytic chamber mode through the higher surface.

Select a maximal independent list of the rows $\ell_G$ over the field of meromorphic functions on the common disk. It has at most $q$ rows, indexed by a **fixed finite** set $\mathcal F$. A witnessing minor is nonzero on a sufficiently small punctured disk by analyticity, unless the rank is zero, in which case all rows vanish identically. Every larger minor vanishes identically on the disk. Therefore for every $z$ in that punctured disk **all** rows belong to the span of the rows in $\mathcal F$ at that point. There is no need to choose smaller neighborhoods separately for the increasing indices $G_j$.

For large $j$ the potentially exceptional orders $G_j+\mathcal B$ and the forced order $G_j$ miss $\mathcal F$. Every row in $\mathcal F$ then satisfies $\ell_G(b_j)v_j=0$ by (D4) and its actual physical-branch outgoing condition. But the forced row satisfies
\[
                   \ell_{G_j}(b_j)v_j
                      =-2i\lambda_{G_j}(b_j)e^{-i\lambda_{G_j}(b_j)T}
                      \ne0
\]
because its initial row zero was continued with the specified sign. This contradicts the finite analytic row span. The independence argument works with all chamber multiplicities and does not truncate the rows of the pressure equation.

The continuation was inferred from the one varying tangential component supplied by the true cylindrical experiment. The analytic chamber family in the nearby second momentum is a device for testing the shifted physical identities. It is not an additional family of incident measurements. The result leaves nonrepeating profiles and unrestricted CB open.
