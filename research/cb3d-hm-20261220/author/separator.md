# A capacity test on a cut through the hidden fluid

HM author theorem for the actual unit plane. The test admits discontinuous choices between the two hidden continuations. The chambers can have arbitrary shape and size. It is useful when filling **all** the hidden fluid would make a small-capacity test inapplicable. Neither a smooth cut nor bounds on its curvature, surface measure, number of pieces or normal derivatives are assumed. There is no mirror assumption in the main theorem.

## 1. Geometry and statement

Scale lengths by $k$ so that the wavenumber is one. The prescribed plane is $p=e^{id\cdot X}$. Use any legal $A,B$ in the question. Let $E$ be the unbounded common fluid, $H$ the union of all other open components of $G_A\cap G_B$, and $K=\bar A\cap\bar B$. Take a compact set $S\supset K$. For every component of $H\setminus S$ select one label $A$ or $B$, requiring the following.

* Where its boundary outside $S$ meets a wall of $A$, select $B$.
* Where its boundary outside $S$ meets a wall of $B$, select $A$.

Thus a component incident to both types outside $S$ cannot be so labeled. These requirements have a local interpretation since at a wall outside $S$ there is just one actual body and the common fluid is locally its fluid half. The other field is the one available **through** that wall. Write $D_A$ for the union of components where the omitted label is $A$ (the selection was $B$), and similarly $D_B$. They are bounded open sets. Off $S$, the boundary of $D_A$ is on $\partial A$, and correspondingly for $D_B$. In particular the physical omitted function has zero trace there. Indeed a boundary inside $H$ must be in the cut, and every boundary of $H$ lies on the original walls. The interior common fluid cannot have a boundary against another fluid component at an open fluid point.

Use Newtonian capacity in three dimensions with energy $\int|\nabla\phi|^2$ for smooth compact cutoffs at least one near the compact set. Define
$$
 c_i=\operatorname{cap}_N(S\cap\bar B(i,2)),\quad i\in\mathbb Z^3,
 \qquad \alpha=\sup_y\sum_i\frac{c_i}{1+|y-i|},\qquad
 \tau=(\sum_i c_i^2)^{1/2}.
$$
Let $L_D=-\Delta_D$ with Dirichlet form domain $H^1_0(D)$, including all multiplicities. Empty sets have empty spectrum.

**Theorem.** There are absolute $c,C>0$ with the following property. Suppose distinct materials have equal complete complex FF4 for the single prescribed plane, and such a selection exists with $\alpha<c$. Then $\alpha>0$ and
$$
 \begin{split}
       M&=\max(\|U_A\|_{L^\infty(G_A)},\|U_B\|_{L^\infty(G_B)})
                                                    \ge c/\alpha,\\
 \min_{j=A,B}\operatorname{dist}(1,\operatorname{spec} L_{D_j})
                                            &\le C\min(\tau,\alpha^{2/3}).
 \end{split}                                                       \tag{S1}
$$
More precisely, at least one actual omitted branch has a cutoff with a fixed fraction of its mass in this spectral window. It is a cutoff of the **physical complex total field** on $D_j$. An unrelated resonant state elsewhere does not suffice.

In the mirror experiment take $S=K\cup\bar I$. Select $A$ on the negative half of $H$, $B$ on the positive half. Thus $D_A=Q_+$ and $D_B=M Q_+$. In particular for **every positive graph closure** there is an absolute lower bound
$$
                       \alpha(K\cup\bar I)\ge c_1                \tag{S2}
$$
at a match. This involves the aperture and the common material only. There is no diameter, height, slope, or frequency-dependent detuning condition on the graph. It also holds if the omitted chambers merely have uniformly small volume in every unit cube. Overhanging reservoirs without that property must satisfy (S1). All lengths here, including the lattice, are in the scaled coordinates.

The distributed capacity in this test is the one in R57 and R63. R63 counts the entire closed hidden region together with the common material. The earlier records proof_steps#79 and #209 concern a whole-chamber assignment and near-resonant mass at a small ball separator. Here one may cut *inside* a chamber through mismatched fields. The estimate below permits an arbitrary compact cut and simultaneous jumps in both Cauchy rows. In particular it does not estimate a double layer by pretending it is a measure.

## 2. Control of any bounded selection

Use zero extensions where indicated. Define $W$ away from $S$ by the selected true field on the hidden fluid, the common total on $E$, and the sole available true field in each exclusive fluid. At a wall off $S$ continue using the field from the other body. This gives a Helmholtz solution throughout $\mathbb R^3\setminus S$. Indeed the two definitions agree in $E$ by Rellich and unique continuation, and the labeling rule is precisely the remaining local check. Set $W=0$ on $S$. Then $|W|\le M$ and
$$
   W=p+\Phi*\sigma,\qquad \sigma=(-\Delta-1)W,\qquad
   \operatorname{supp}\sigma\subset S,\qquad
   \Phi(X)=e^{i|X|}/(4\pi|X|).
$$
This is a distribution identity by the fundamental solution and entire outgoing uniqueness. $M$ is finite for each pair, and at least one.

For arbitrarily small positive errors $b_i$ on the finitely many sites meeting $S$ let $a_i=c_i+b_i$, zero otherwise. There are smooth cutoffs $\chi_i$ supported in $B(i,4)$, between zero and one, equal to one near $S\cap\bar B(i,2)$, with
$$
 \|\chi_i\|_2+\|\nabla\chi_i\|_{6/5}+
 \|\Delta\chi_i\|_1+\int_{\chi_i>0}\frac{|\nabla\chi_i|^2}{\chi_i}
                                                       \le C a_i . \tag{S3}
$$
Here and below these are spatial norms. To see this, choose an open neighborhood compactly in $B(i,5/2)$ with a smooth admissible cutoff of energy at most $2a_i$. Minimize Dirichlet energy in $\dot H^1(\mathbb R^3)$ among functions at least one a.e. on that open neighborhood. The set is closed convex by Sobolev embedding and admits the indicated competitor. The minimizer $v$ is in $[0,1]$ by truncation and $-\Delta v$ is a nonnegative measure supported on the closure of the neighborhood by positive variations and free variations outside. Mollify it at sufficiently small scale. It is still one near the given compact set, superharmonic, and has $\|\nabla v\|_2+\|v\|_6\le C\sqrt{a_i}$, using the same symbol for the smoothing. Take $\chi_i=\zeta^2 v^2$ with a standard unit cutoff $\zeta$ supported in $B(i,4)$ and one on $B(i,3)$. The gradient bounds follow from Hölder and $\int|\nabla(\zeta v)|^2\le C a_i$. In the Laplacian estimate the only extra term is $\int\zeta^2 v(-\Delta v)$, nonnegative and at most $C a_i$ by integration by parts.

For every ball of unit radius we have
$$
                         \|W-p\|_{L^2(B_1)}\le C M\alpha.           \tag{S4}
$$
Test with a smooth function of norm one in $L^2$ supported there. Its bilinear outgoing convolution $\psi$ with $\Phi$ obeys on $B(i,4)$
$$
 \|\psi\|_\infty+\|\nabla\psi\|_6+\|(\Delta+1)\psi\|_2
                                       \le C/(1+|i-X_0|)
$$
where $X_0$ is the test ball center. This follows by the far kernel bounds, local square integrability of the kernel, interior $H^2$ estimates and Sobolev embedding.

Take a smooth partition of unity $\theta_i$ subordinate to the balls $B(i,2)$ with uniform derivative bounds. The pairing of $\sigma$ with $\theta_i\psi$ equals that with $\chi_i\theta_i\psi$. Move $-\Delta-1$ onto the product. By (S3) its $L^1$ cost is at most $C a_i/(1+|i-X_0|)$. Hence the total pairing is bounded by the corresponding sum times $M$. Taking $b_i$ to zero proves (S4).

## 3. A quantitative reason the amplitude must be large

There is an absolute lower bound $M\alpha\ge c_2>0$. Otherwise take a sequence with product tending to zero. On every translated unit ball $W-p\to0$ strongly in $L^2$. The zero extension $Z_E$ of the common total from $E$ has $L^2$ norm locally uniformly bounded, since it equals $\mathbf1_E W$ a.e. if $E\cap S=\varnothing$. For this argument, if $S$ was larger than necessary, first **replace $S$ by $S\cap(K\cup\bar H)$**. In $H$ and $K$ nothing changes, no new wall requirements occur except possibly on $\partial H$, which is retained in the intersection wherever it was in the cut. The two capacity quantities do not increase. Thus we may and do assume $E\cap S=\varnothing$ throughout the proof.

$Z_E$ has uniformly bounded local $H^1$ norm by Caccioppoli with its zero boundary value. In detail, its trace is zero at every boundary point by continuity from the exterior, since at least one actual wall contains each point. For a fixed pair its gradients are locally bounded up to the boundary. Zero extensions on compact sets are Lipschitz by the line segment argument to a first boundary contact. Tests with a compact cutoff times the field are allowed by first truncating the real and imaginary values towards zero. This avoids any regularity hypothesis at wall contacts. The same applies to each bounded piece of $G_j\setminus\bar E$ with the physical total of $j$.

The filled set $\mathbb R^3\setminus E$ occupies at least a fixed positive volume in some unit ball. Indeed a distinct pair has a nonempty open exclusive region, by the one-sided wall property. It lies in some such bounded piece of a true fluid and the restriction there is a nonzero Dirichlet mode, by own continuation and the zero values on $\partial E$ from that fluid.

For any Dirichlet mode of eigenvalue one extended by zero, Hölder and the local $H^1\to L^6$ inequality on a tiling of side-one cubes give
$$
       \|w\|_2^2\le C \sup_i |\{w\ne0\}\cap (i+[0,1]^3)|^{2/3}
                           (\|\nabla w\|_2^2+\|w\|_2^2).
$$
The energy identity proves the volume assertion since each cube is contained in a unit ball. Translate a unit ball from that position to one clear of the bounded set. By continuity there is a position where both the occupied and unoccupied volumes are bounded below by absolute positive constants.

Translate these last balls to the unit ball at zero. Pass to subsequences with the translated incident phases convergent and $Z_E$ strongly convergent in $L^2$ there (use the bounds on slightly larger balls). By (S4) the translated $\mathbf1_E$ converge strongly in $L^2$ to a characteristic function in $H^1$, by division by the limiting smooth nonvanishing unit plane. That function is constant on the ball because the gradient of a Sobolev function vanishes a.e. on each level set. This contradicts both volume bounds. This proof of the first part of (S1) uses the *pure incident* at precisely the division step and in (S4). A change to arbitrary illuminations without a uniform lower bound there is not justified.

## 4. The amplitude goes into an omitted physical branch

Take $j$ attaining $M$ in the sense of maximum of the two suprema. Put $u=\widetilde U_j/M$ using zero extension in its own material. It is bounded by one. If $\alpha$ is small enough the following estimates hold for some center $X_*$ and every center $Y$:
$$
       \|u\|_{L^2(B(X_*,1))}\ge c_3,\qquad
       \|u\|_{L^2(B(Y,1)\setminus D_j)}\le C\alpha .             \tag{S5}
$$
For the first use a point with $|u|\ge1/2$. The function $e^{2t}|u(X)|^2$ is subharmonic in four variables even through the wall. Away from it compute with the harmonic lift, and the square and first derivatives vanish on the wall. The unit-ball mean inequality proves the bound. For the second use (S4) and $1/M\le C\alpha$. Outside $D_j$ the field, where present off $S$, always equals $W/M$. The cut itself costs at most $C\alpha$ in local $L^2$ by (S3) and boundedness.

We may choose $\sum b_i\le\min(\tau,\alpha)$ now that both are positive. If the cut was reduced, use its reduced parameters. Combine the cutoffs by $\rho=1-\prod(1-\chi_i)$. It equals one near $S$, and on any unit cube at $i$ satisfies (S3) with right side $C A_i$, $A_i=\sum_{|j-i|\le 10} a_j$. This follows by finite overlap, $\rho\ge\chi_j$ for each active cutoff and Cauchy–Schwarz on the cross terms in the Laplacian. The estimate is valid on a fixed enlargement of the cube as well with the same index radius for a one-unit enlargement.

On $D=D_j$ put $f=(1-\rho)u$. Then $f\in H^1_0(D)$ by the boundary check in §1 and truncation. In particular
$$
             \|f\|_{L^2(B(X_*,1)\cap D)}\ge c_3/2 .
$$
It satisfies $(L_D-1)f=r$ in distributions with
$$
                    \|r\|_{L^1((i+[0,1]^3)\cap D)}\le C A_i .    \tag{S6}
$$
Here $r=2\nabla\rho\cdot\nabla u+(\Delta\rho)u$ in $D$, and is in $L^2$ for each fixed geometry. The gain of a full capacity instead of its square root is important. For a nonnegative smooth cutoff $\zeta$ equal to one on the cube and supported in the one-unit enlargement,
$$
 \int\zeta\rho|\nabla u|^2
        =\int\zeta\rho |u|^2+\tfrac12\int\Delta(\zeta\rho)|u|^2
        \le C A_i .
$$
This identity holds for the zero extension by the zero wall data of the physical solution on $G_j$. Cauchy–Schwarz with the last integral in (S3) proves (S6).

## 5. Locating the spectral mass

For $R\ge1$ use
$$
 \eta(X)=\exp(-\sqrt{1+|X-X_*|^2}/R),\quad
 B_R=\left(\sum_i e^{-2|i-X_*|/R} A_i^2\right)^{1/2},\quad
 T_R=\sum_i e^{-2|i-X_*|/R} A_i .
$$
For $R=\infty$ use $\eta=1$ and the unweighted sums. For finite $R$,
$$
 T_R\le C R\alpha,\qquad B_R\le C\min(\tau,\sqrt R\,\alpha),
$$
by the definition of $\alpha$, bounded overlap and $\sup_i A_i\le C\alpha$. Also $B_\infty\le C\tau$.

We use
$$
           \|(L_D+1)^{-1}(\eta r)\|_{2}\le C B_R .             \tag{S7}
$$
Indeed its absolute value is bounded by the convolution of $|\eta r|$ extended by zero with $Y(X)=e^{-|X|}/(4\pi|X|)$. Compare each real projection with the full-space positive solution by the positive-part test. The test lies in $H^1_0(D)$ by approximating the Dirichlet function by compactly supported functions before taking positive parts against the nonnegative comparison function. A countable dense set of projections suffices. From cube $i$ to cube $j$ the convolution maps $L^1$ to $L^2$ with norm at most $C e^{-|i-j|/2}$ by Minkowski and the local square integrability of $Y$. Sum by the discrete $\ell^1*\ell^2$ inequality and use (S6).

Set $X_R=\|\eta f\|_2\ge c_4>0$. For finite $R$ the energy identity tested with $\eta^2 f$ gives
$$
              \|\eta\nabla f\|_2\le C(X_R+\sqrt{T_R}).
$$
Here $|f|\le1$, so $\left|\int \eta^2\bar f r\right|\le C T_R$. The derivative bounds $|\nabla\eta|+|\Delta\eta|\le C\eta/R$ and (S7) imply
$$
 \|(L_D+1)^{-1}(L_D-1)(\eta f)\|_2
        \le C[B_R+R^{-1}(X_R+\sqrt{T_R})].
$$
For $R=\infty$ only $B_\infty$ appears. Use $R=\alpha^{-2/3}$, or use $R=\infty$ if $\tau$ is smaller than $\alpha^{2/3}$. The left side is then at most
$$
                     C\min(\tau,\alpha^{2/3}) X_R .
$$
The multiplier on an eigenvalue $\lambda$ is $(\lambda-1)/(\lambda+1)$. For small enough $\alpha$, at least half the squared mass of $\eta f$ must therefore lie within $C'\min(\tau,\alpha^{2/3})$ of one for a fixed large $C'$. This proves (S1) with the claimed cutoff. No eigenvalue labeling, choice of real phase, bound on the number of chambers or regularity constant is used.

## 6. Application to the hidden aperture

In the positive half of $H$, the wall away from the cut is the wall of $A$ and the selected field is $U_B$. Its reflection has the exchanged labels. They need not be equal in $H$, even at a match. The labeling rule holds. On any unit planar square, the area of $I$ is bounded by $C\alpha^2$: cover by finitely many nearby lattice balls and use the $\dot H^1(\mathbb R^3)\to L^4(\mathbb R^2)$ trace inequality on the capacity cutoffs. Directly, integrating $\partial_x|\phi|^4$ on a half-space and using Hölder and the three-dimensional Sobolev inequality gives $\int_{x=0}|\phi|^4\le C\|\nabla\phi\|_2^4$. Thus every unit cube meets the positive graph chamber in volume at most $C\alpha^2$, regardless of its height. This contradicts (S5) and $|u|\le1$ when $\alpha$ is small. More generally (S5) alone proves the asserted local-volume version. If the chambers can widen away from the aperture one must keep their actual spectral condition. For mirror geometry the two spectra agree by isometry. With $J$ symmetry one can use the even part only by choosing the cutoffs symmetric (average $\rho$ and its reflection, and center the weight at the pair of reflected points by adding its reflection). The estimates are unchanged since the lattice respects $J$.

For an example of the range of (S2), take a fixed large $L$, stretch the planar $z$ axis of a disk-annulus example to semilength $L$ and compress the $y$ semiaxis to $\delta$. Use negative graph depth at most $\delta$ between the two ellipses. One may impose the orthogonal outer angle by taking $f$ equal to signed planar distance in a sufficiently narrow collar, and glue to the negative profile away from the rim and to the positive exposed face on the other side. The positive hidden graph may have height $L$ on a smaller ellipse. Smooth positive outer continuations and folds as in window.md complete an interval body, invariant under $J$, with nondegenerate positive aperture area for each member. One may enlarge the outer footprint, exposed face and height there without changing the aperture or the common material. These choices preserve the component check of geometry.md with nested elliptical contours.

Indeed $S$ then lies within $2\delta$ of a line segment of length $2L$. Each nonzero $c_i$ is $O(1/\log(1/\delta))$ by using a radial logarithmic cutoff around the line from $3\delta$ to one, times a smooth length cutoff over a bounded interval. The longitudinal energy is $O(1/\log^2(1/\delta))$ by direct integration. Since only a bounded number of lattice sites enter per unit length, $\alpha\le C\log(2+L)/\log(1/\delta)$. Even $L\to\infty$ and $\delta=(2+L)^{-P}$ for a sufficiently large fixed $P$ are allowed. The entire positive $H$ can contain a planar rectangle of sides comparable with $L$ in $y=0$, so the parameter using $\bar H$ instead is bounded below by a constant times $\log L$ for large $L$ by the same planar trace inequality on the many unit patches. The aperture here need not fit inside any short-wavelength disk. This is a geometry illustrating the exclusion range and does not require that all its edge jets survive other tests.

## 7. Limitation

The cut estimate controls a region of small distributed capacity. At ordinary-sized overlap and opening, (S4) can have error comparable with the entire plane. Small capacity with arbitrary large chambers and the required concentrated modes is also left open. In particular the proof does not rule out a high pressure supported by an actual near resonance in an overhanging hidden part.
