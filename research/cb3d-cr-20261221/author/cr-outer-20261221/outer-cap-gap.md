# A cap test independent of seam logarithms, chamber parity and topology

## D1. A spectral inequality for the maximal half of the envelope

Let $O$ be a fixed regular union as in the one-seam mirror problem. Write $D=O\cap\{x<0\}$, so every allowed chamber $Q$ lies in $D$. Here $D$ is bounded, connected and Lipschitz. Let $\lambda_j$ and $\psi_j$ be its complete Dirichlet eigenvalues in increasing order with multiplicities and a real orthonormal eigenbasis. Assume there is a patch of the exposed face $\Sigma$ across which the **actual** exterior solution $Z$ has a Helmholtz extension $\widetilde Z$ into a connected inner collar $K\subset D$. More precisely assume $K=D\cap U$ for a small open neighborhood $U$ of the patch, with smooth wall there, the outer side connected through the patch to the inner side in $U$, and
$$
                   \widetilde Z\ne0\quad\text{in }K.
$$
We will verify all these assumptions for real nonrotational envelopes.

Set
$$
   S=\operatorname{span}_{\mathbb R}
             \{\Re\widetilde Z|_K,\Im\widetilde Z|_K\}
                   \subset L^2(K;\mathbb R).
$$
This space has dimension two. Otherwise a nonzero real combination vanishes in the extension, hence by continuation in the exterior. At infinity that would force a nonzero combination of $\cos z,\sin z$ to tend to zero, which fails even along lines with fixed $z$ and unbounded transverse coordinate. For $L\ge2$ with $\lambda_L<\lambda_{L+1}$ set
$$
 s_*=\min_{v\in\operatorname{span}(\psi_2,\ldots,\psi_L),\
                       \|v\|_{L^2(D)}=1}
                  \|(1-\Pi_S)v|_K\|_{L^2(K)} ,
$$
where projection is in the real Hilbert space on $K$. Thus $s_*^2$ is the smallest eigenvalue of the finite Gram matrix of the projected restrictions.

**Cap test.** If
$$
                \lambda_2+s_*^2\lambda_{L+1}>1+s_*^2,               \tag{D.1}
$$
then no allowed buried wall can give equality of the complete complex far fields for this envelope.

Indeed equality would identify $U_A$ with $Z$ on the exterior by Rellich and uniqueness. The patch of $\Sigma$ is interior to $G_A$. Hence $U_A$ agrees with $\widetilde Z$ just inside $K$ by continuation. Follow any path from such a point in $K$ to another point in $K$. A first contact with the closed material $\overline A$ would have $U_A=0$ there and hence $\widetilde Z=0$, impossible. Thus $K\subset Q$ and $U_A=\widetilde Z$ in $K$. The real and imaginary parts of $U_A$ on $Q$ are Dirichlet modes at one, by the true zero wall on $I$ and the zero trace on $\Sigma$, and are independent by their restrictions to $K$. Extend by zero into $D$. A real unit combination in $L^2(D)$ can be chosen perpendicular to $\psi_1$. Call it $w$. Then $w\in H^1_0(D)$ with Rayleigh quotient one and $w|_K\in S$.

More generally for any such $w$ perpendicular to $\psi_1$ and with restriction in $S$, decompose $w=v+z$ into its projection onto the indicated finite cluster and the orthogonal tail. We have
$$
           \|z\|_{L^2(D)}\ge\|(1-\Pi_S)z|_K\|_{L^2(K)}
                          \ge s_*\|v\|_{L^2(D)} .
$$
The full Rayleigh quotient of a nonzero $w$ is at least
$$
                      \frac{\lambda_2+s_*^2\lambda_{L+1}}{1+s_*^2}.
$$
This contradicts the required value by (D.1). The argument has no regularity or clearance assumption on the unknown buried wall beyond the original class. Only the asserted local extension is used.

## D2. A uniform loss bound under a single local inclusion

Here is a stronger quantitative implication of (D.1) under the prior $K\subset Q$. In this section the inclusion is imposed, since a nonmatching chamber need not satisfy it. No other uniform geometric controls on $I$ are used. Fix the same bounded impedance $C$ on the fixed exposed face, with imaginary part $\ge c_0\operatorname{Id}>0$. We show that $\Phi$ is bounded away from zero uniformly on this entire family and give a finite infeasibility test for a lower bound.

For the two complex auxiliary solutions $v_j$ with real inputs $g_j$, choose a real unit vector $a$ so that $\Re\sum a_j v_j$ is perpendicular to $\psi_1$ after zero extension to $D$. The extension through the buried face lies in $H^1(D)$ by the zero trace there, and its boundary trace vanishes outside $\Sigma$. Put
$$
 N^2=1+\|\Re\textstyle\sum a_j v_j\|_{L^2(D)}^2,\qquad
       w=\Re\sum a_j v_j/N,\qquad h=a/N,\qquad
       t=(\Phi/c_0)^{1/2},\qquad G^2=\sum\|g_j\|_{L^2(\Sigma)}^2 .
$$
Then $|h|^2+\|w\|_2^2=1$, $w\perp\psi_1$ and
$$
 \|\gamma w\|_{L^2(\partial D)}\le t,\qquad
 \|\nabla w\|_2^2\le\|w\|_2^2+t(G+\|C\|t).                         \tag{D.2}
$$
Indeed the full complex combined trace has norm at most $t$, so the real part of the flux is $h\cdot g$ plus an error bounded by $\|C\|t$ in $L^2$. Testing the real weak equation with $w$ gives (D.2). For every real $\varphi\in C_c^\infty(U)$ we have in addition
$$
 \left|\int_D w(\Delta+1)\varphi+
                      \int_\Sigma(h\cdot g)\varphi\right|
    \le t\,B_\varphi,\qquad
 B_\varphi=\|\partial_\nu\varphi\|_{L^2(\Sigma)}
                         +\|C\|\|\varphi\|_{L^2(\Sigma)}.          \tag{D.3}
$$
This follows by transferring derivatives onto $\varphi$ in the fixed cap neighborhood. The inclusion $K\subset Q$ ensures the test meets no buried wall.

Take the first $J_0$ real Neumann modes of $D$ in a fixed orthonormal eigenbasis, with eigenvalues $\mu_j$, and the first $J_0$ tests of a sequence from $C_c^\infty(U)$ dense in $H_0^2(U)$. Let
$$
       \epsilon=1/J_0,\qquad d=\epsilon(G+\|C\|\epsilon),\qquad
       r=(2/\mu_{J_0+1})^{1/2},
$$
taking $J_0$ large enough that $d\le1$ and $\mu_{J_0+1}>0$. Fix a trace constant $T$ for
$$
        \|\gamma z\|_{L^2(\partial D)}^2
                     \le T\|z\|_{L^2(D)}\|z\|_{H^1(D)} .
$$
For Lipschitz $D$ this inequality also follows by covering its boundary by finitely many graph pieces and integrating the derivative of cutoff times $|z|^2$ into each local transverse direction. Cauchy–Schwarz and the bounded graph surface densities give the stated form.

Consider the following finite system in a real function $y$ from the retained Neumann space and $h\in\mathbb R^2$:
$$
 \begin{split}
    1-r^2&\le\|y\|_2^2+|h|^2\le1,\qquad
               |\langle y,\psi_1\rangle|\le r,\\
    \|\nabla y\|_2^2&\le \|y\|_2^2+d+r^2,\qquad
       \|\gamma y\|_2\le\epsilon+(T\sqrt3\,r)^{1/2},\\
    \left|\int_D y(\Delta+1)\varphi+\int_\Sigma(h\cdot g)\varphi\right|
                &\le \epsilon B_\varphi+r\|(\Delta+1)\varphi\|_{L^2(D)}
                         \quad\text{for the retained tests}.
 \end{split}                                                        \tag{D.4}
$$
If $t\le\epsilon$, take $y$ the Neumann projection of $w$. By (D.2) and the full Neumann form expansion the tail has $L^2$ norm at most $r$ and $H^1$ norm at most $\sqrt3$. The trace estimate and (D.3) give every inequality in (D.4). Hence infeasibility certifies $\Phi>c_0/J_0^2$ on this family.

For all sufficiently large $J_0$ this finite system is infeasible. Otherwise a subsequence converges weakly in $H^1(D)$ and strongly in $L^2(D)$ to $y_*$, with $h\to h_*$. We obtain
$$
 y_*\in H_0^1(D),\quad y_*\perp\psi_1,\quad
 \|\nabla y_*\|_2^2\le\|y_*\|_2^2,\qquad
                    \|y_*\|_2^2+|h_*|^2=1 .
$$
The limiting test identity holds on all of $C_c^\infty(U)$ by the density and trace bounds. The same identity holds for $h_{*,1}\Re\widetilde Z+h_{*,2}\Im\widetilde Z$ restricted to $K$ by its known Cauchy data. The difference extended by zero to the outer part of $U$ therefore solves the homogeneous Helmholtz equation there distributionally on all of $U$. It vanishes by interior continuation. Thus $y_*|_K\in S$. The strict bound (D.1) forces $y_*=0$ and pressure independence forces $h_*=0$, a contradiction.

This gives finite tests in terms of the fixed maximal domain, its spectral data, the real pressure and the actual impedance. If using numerical enclosures, the retained inequalities, trace and tail bounds all need certification. For fixed infeasible $J_0$ strict infeasibility persists under sufficiently small coefficient errors by compactness of the bounded variable set. We claim no particular numerical value of $J_0$ here.

## D3. Verifying actual inward extension on a nonrotational cap

We give details of uniform local continuation used for an example below. Consider a sequence of smooth exterior patches tending to a spherical patch, each represented after rigid coordinates by a graph $x_3=g(y)$, $y\in\mathbb R^2$, with the fluid above it. Assume a common complex neighborhood and uniform bounds for the holomorphic graph functions, as holds for small triaxial ellipsoid perturbations on smaller patches. Suppose the true exterior solutions are locally uniformly bounded in $H^1$ and converge there weakly after flattening, with the limiting solution on the spherical patch. We claim there is a fixed smaller neighborhood in which all solutions have analytic extensions, converging in $C^1$ on an even smaller neighborhood.

Flatten by $t=x_3-g(y)$. Work on a fixed small half box with $t>0$ and homogeneous trace at $t=0$. The divergence form on zero-boundary test functions is coercive there by uniform ellipticity and the small-box Poincaré bound. A small translation in $y$, cut off before the artificial sides and top but constant on a smaller half box, preserves the flat bottom. Pull back the local equation by this map. Its coefficients depend analytically on the two translation parameters on a fixed complex polydisk, because the original coefficients are analytic in the translated variables and the cutoff is a fixed function of the untranslated coordinates. Dirichlet data on the artificial sides and top stay unchanged. The solution of this local problem is the translated true solution for real parameters. On the complex disk it is bounded in $H^1$ by solving the zero-trace difference equation, using the given unshifted solution as a lifting and the small perturbation of the coercive operator. Cauchy's estimates on a smaller box thus give for the flattened field $W_0$
$$
                  \|\partial_y^\alpha W_0\|_{H^1}
                         \le C A^{|\alpha|}|\alpha|!
$$
uniformly. Identification of derivatives follows first by distributional translation on the smaller box.

The equation solved for the second normal derivative is
$$
  (1+|\nabla g|^2)(W_0)_{tt}
      =2\nabla g\cdot\nabla_y(W_0)_t+(\Delta_y g)(W_0)_t
                                     -\Delta_y W_0-W_0 .
$$
After division, the coefficients are analytic in $y$ with uniform bounds on a common smaller neighborhood, since the denominator is bounded below on the real patch. They are independent of $t$. This yields
$$
       \|\partial_y^\alpha\partial_t^j W_0\|_{2}
                  \le C A^{|\alpha|+j}B^j (|\alpha|+j)!             \tag{D.5}
$$
by induction on $j$. Indeed in differentiating the divided equation the terms with $l$ tangential derivatives on a coefficient are bounded by its analytic constants $C_1 A_1^l l!$ times the binomial sum $\binom{|\alpha|}{l}$ and the corresponding lower-normal-order bound. With $N=|\alpha|+j$ use $\binom{|\alpha|}{l}l!(N-l)!\le N!$. Take $A\ge\max(1,2A_1)$ also covering the tangential estimate. The geometric sum in $l$ is bounded, and the missing factor of at least one $B$ absorbs the remaining constants. These derivatives are first obtained weakly by the same equation.

Applying $H^2$ embedding in three dimensions to derivatives in (D.5) gives a uniform supremum factorial bound after increasing the constants. Taylor's formula with this bound gives convergent analytic extensions across a fixed smaller patch, by the series at its boundary points. They agree on overlaps by uniqueness and solve the Helmholtz equation by analyticity. Uniform smaller-neighborhood bounds give convergence in $C^1$ by compactness and uniqueness from the weak exterior limit. Returning to the physical coordinates preserves this conclusion. In particular if the limiting derivative is nonzero at an interior point of the patch, after choosing one constant real phase its projection has strict sign there. This sign persists in a small common cap and under small graph changes for the appropriate transverse derivative. Integrating from the zero wall gives $\widetilde Z\ne0$ throughout the interior side of this small cap.

## D4. One fixed envelope with all physical logarithms absent and with (D.1)

Let $r_*$ be the unique root of $\sin r-r\cos r=0$ in $(\pi,3\pi/2)$. The Dirichlet ball of radius $r_*$ at frequency one has exactly one lower eigenvalue, then the degree-one angular triplet at one and a strict gap above it. Indeed the radial sector has eigenvalues $j^2\pi^2/r_*^2$, $j\ge1$. The degree-one regular radial function at frequency one is $(\sin r-r\cos r)/r^2$, positive before its first root $r_*$ by the derivative $r\sin r$ of its numerator. The higher angular sectors have strictly larger first eigenvalues by the positive increase of the angular potential $l(l+1)/r^2$ in the radial Rayleigh quotient. Each function in the triplet extends to an entire Helmholtz solution decaying at spatial infinity, for example by differentiating the translated regular radial solution $\sin r/r$.

Use the central construction O2. Instead of the three attachments of O3, take one ball centered at $(R,0,0)$ and its reflected partner at $(-R,0,0)$, initially of radius $r_*$. The background now consists of these two balls alone. Its jets $C+D_z z$ at zero have $\Im(\overline C D_z)\ne0$ for a choice $12<R<14$. Indeed the analytic translation argument in O3 applies on $R>10$ and the same limiting value at infinity is one. The two reflections $M,J$ still hold for this background. Thus O2 and the return estimate of O3 give (O.4)–(O.6) for this new construction, with the corresponding constants of the two-ball problem, at sufficiently small fixed $b$. Also choose $b$ small enough that the entire negative half of the central union has first Dirichlet eigenvalue greater than $2$, by containment in a ball of radius $O(b)$. All inequalities can be retained with strict room.

Consider a sequence with satellite radii $r_*+\xi$, $\xi\downarrow0$, attaching each by one tube on the $x$-axis as in O4 with radius tending to zero. Choose a small outward cap on the negative satellite away from attachment, with its counterpart under $M$. On an interior subcap the limiting disconnected-envelope exterior normal derivative is nonzero at some point: otherwise zero Cauchy data would contradict the fixed incident at infinity. Make the two caps small triaxial ellipsoid patches, using three distinct semiaxes differing from the current spherical radius by $o(\xi)$, with smooth blending outside a smaller cap about the selected point. The analytic graph bounds in D3 hold on a common patch. There is no rotational open subpatch there. An affine infinitesimal rotation tangent on such a patch would be tangent on the connected analytic ellipsoid, so its flow would preserve that ellipsoid. It would fix the center and commute with the diagonal quadratic form having three distinct eigenvalues, impossible for a nontrivial one-parameter rotation.

On the rest of the outer wall choose small smooth generic changes giving no rotational open patch by O6, fixing the chosen analytic caps and the seam jets, breaking $J$ away from both. Choose a small nonconstant sixth coefficient at the seam. The generic argument can use functions flat on the cap closures and seam, applying its rank tests off those closed sets. Arrange that every satellite still contains the concentric ball of radius $r_*+\xi/2$. This is possible since the attachment can be made outward of the original ball. In the transverse end chart of O4 the quarter bend replaces the plane from its circular opening to the cylinder on the tube side of that plane. All later satellite changes can cost less than the available clearance. No $J$ asymmetry is needed for the cap inequality itself.

By the vanishing-neck convergence of O4 the exterior edge data before the additional changes satisfy (C.1) in the symmetric construction for small $\xi$ and thin tubes. Choose the further changes at each fixed positive tube width sufficiently small that (A.1) and the two arc margins persist by E. This includes the triaxial perturbation, whose magnitude can be taken arbitrarily small. Apply Theorem A to make all actual exterior logarithms vanish, retaining the arc tests, the non-$J$ patch and the absence of rotational patches. Use a fixed smaller seam collar, with $C^2$ costs tending to zero as $\xi\to0$. Only the exterior assertion and local rotation tests of A are used here. We shall construct a *different* chamber for this envelope. In particular no chamber eigenvalue is being borrowed from the three-attachment example.

The changed envelopes still tend off the joining segments to the two limiting balls and the small central union. We can take all non-seam changes, including the tube perturbations, with sizes tending to zero, so each compact subset inside or outside the limiting bodies off the segments is eventually on the same side. The truncated $H^1$ convergence argument in O4 uses precisely this test-function property and zero extensions. It gives bounded energies and weak convergence to the unique disconnected-envelope solution. In the analytic cap charts, uniform graph convergence with derivatives gives the same local weak limit by change of variables. By D3, take a fixed small neighborhood $U$ of the selected cap point, for example a short transverse box, for which $K=D\cap U$ is a nonempty connected inner collar for each sufficiently late member. The true solutions extend across it, have no interior zeros there and converge in $C^1$ in smaller common coordinates to the continuation of the limiting solution. Shrink $U$ first as needed. The real and imaginary extensions restricted to the moving collars, set to zero in the rest of $U$, therefore converge in $L^2(U)$ to their limiting counterparts. Their real Gram matrices converge to a positive definite matrix by the independence argument of D1.

The Dirichlet spectrum of $D$ tends to that of the disjoint negative central half and the one negative ball of radius $r_*$. As in O4, use smooth compactly supported test families for the upper min-max bounds and normalized bounded-energy zero extensions into a common enclosing ball for the lower bounds. A limit vanishes almost everywhere off the limiting open components since the joining segment and walls have measure zero. The Lipschitz components are separated, so the limit belongs to the direct sum of their zero-trace spaces. Interior testing identifies each mode. In particular
$$
                  \lambda_2,\lambda_3,\lambda_4\to1,\qquad
                  \liminf\lambda_5>1.
$$
Normalized real combinations of modes two through four have subsequences converging strongly in $L^2$ to normalized members of the angular triplet on the negative ball, with zero central component.

For $L=4$, $s_*$ stays bounded away from zero. Otherwise the preceding compactness and Gram convergence, using restriction to $U$ with zero extension on the complement of each moving collar, would give a normalized triplet member equal to a real combination of the limiting extensions on the inner collar. The combination cannot be zero by continuation of the triplet member. Continue this equality through the cap into the connected exterior of the limiting bodies. The triplet member decays at infinity while the real combination contains a nonzero combination of the unit cosine and sine plus a decaying field. This is impossible. Thus (D.1) holds strictly for every sufficiently late *finite* member of our construction.

Fix one such envelope. It has a visible circular seam, the required five-jet, no local rotation patch, no $J$ symmetry, two independent leading pressure directions with the arc margin, and no logarithm at any exterior order. Each satellite contains a ball of radius strictly greater than $r_*$. The maximal negative domain has a cluster accommodating the two real phases by dimension alone: indeed it contains the larger ball, so its fourth eigenvalue is already strictly below one by comparison of the ball spectra. Nevertheless the physical cap inequality rules out **every** smooth buried completion. Under the sole additional prior $K\subset Q$, D2 gives a uniform positive lower bound for the Robin loss. The companion construction will show why some prior matters, even if the chamber is genuinely resonant in two independent directions.

The exclusion uses the pure incident at the cap independence and limiting continuation steps. It does not assert that this is the only obstruction in these smooth examples. In particular one should also check any analyticity required by continuation of the physical fields across open patches for a proposed exact match. No statement that arbitrary smooth changes satisfy such analyticity is needed here.
