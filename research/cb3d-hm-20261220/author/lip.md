# The disk source cannot return through a single sufficiently regular point of the hidden lip

HM author argument. This tests a potential synthesis by a genuine aperture source. The source appears only after a proved or specified continuation of the negative field. No source is inserted in the physical fluid.

## 1. Statement

Let $M(x,u)=(-x,u)$, $p=\exp(ikd'\cdot u)$ with $|d'|=1$. Let $I$ be the bounded connected hidden planar opening with smooth connected boundary $\gamma$. The plane outside $\bar I$ is connected. Assume the genuine smooth wall of $A$ at the inner lip is $x=f(u)$ with $f>0$ inside, $f<0$ just outside, $f=0$ and $\nabla f\ne0$ at the lip. The actual fluid is below this graph, and the open disk itself is in that fluid. The word disk here permits noncircular boundary. A far part of the plane is in the unbounded common exterior.

Consider the following continuation hypothesis for the **actual** $U_A$. There exists a solution $W$ throughout $x<0$, equal to $U_A$ at its negative end, in the negative fluid collar of the graph near the lip, and just below $I$, and extending through every exterior plane point $u\notin\bar I$. Near the lip its local energy up to the plane is finite. The conditions are met at a match in the geometry of mirror-lens.md under its estimates, by the annular continuation there. More generally the local argument to (L3) only needs the neighborhoods described in §2. Arbitrary overlapping CB obstacles need not supply such a $W$.

For a match the aperture derivative $h=\partial_x U_A(0,u)$ is a nonzero real-analytic function on $I$ (complex-valued), smooth and flat along the entire lip. In fact, extended by zero, it is a compactly supported smooth density and
$$
          W(X)= p(X)+2\int_I \frac{e^{ik|X-(0,u)|}}{4\pi|X-(0,u)|}
                                        h(u)\,du,\qquad x<0 .        \tag{L1}
$$
The angle $\alpha=\arctan|\nabla f|$ must be constant along the lip and
$$
             \alpha=(2j+1)\pi/(2l),\qquad
             0<\alpha<\pi/2,\qquad l\in\mathbb N .                \tag{L2}
$$
Here $l$ can be taken to be a minimum transverse field order on any open arc. This is a **hidden** angle law under the continuation hypothesis. The exposed angle result R549 alone does not give it.

Put $\sigma=2\alpha/\pi$. At **no one point** of the lip can the graph of the true complete wall in tangent coordinates $y_n=H(Y)$ obey
$$
 |H(Y)-T_{N-1}H(Y)|\le
       C^{N+1}\Big(N!\,(\log(e+N))^N\Big)^\sigma |Y|^N
 \quad\text{for all } N\ge1\text{ on one fixed disk}.             \tag{L3}
$$
Here $T_{N-1}$ takes Taylor polynomials at that point, and $y_n$ points into the fluid. In particular this rules out any such return with even one point of Gevrey regularity of order $1+\sigma$ on a neighborhood. The logarithm and the one-point remainder statement allow weaker regularity. Neither the result nor its proof assumes that $h$ has an analytic extension from the disk through its boundary.

## 2. Getting a flat *physical* jump

Suppose the far fields agree. Far out the reflected differences vanish by covariance, Rellich and continuation. The derivative $W_x(0,u)$ vanishes there, hence throughout $u\notin\bar I$ by the assumed extension. Use even reflection there to obtain a solution on the complement of the closed disk. It has finite energy on bounded sets including the slit (even reflection of the lower function).

Fix a point $P$ of $\gamma$ and take Taylor polynomials $T_N$ of the actual smooth $U_A$ there. The jets of $W$ sampled at the **exterior** plane give the same polynomials to any prescribed precision. To justify this, let $e$ be the exterior unit normal to the planar opening at $P$, and use scale $r$ about $P$. Choose a small real ball with positive radius fixed in these scaled units, strictly in the negative fluid, for example in the direction $-e_x$. On this ball the scaled true solution differs from $T_N(P+r\,\cdot)$ by $O_N(r^{N+1})$. Replace the polynomial by a local analytic Helmholtz function with the same jet through degree $N$ at $P$. For example use the Taylor polynomials of the value and normal derivative as planar Cauchy data and solve recursively with $\partial_x^2=-\Delta_u-k^2$. This converges, since on the finite-dimensional polynomial space it is a matrix ordinary differential equation, and the equation for the actual jets gives agreement to the stated order.

Join the first ball through a fixed chain of scaled negative balls to one centered at $P+r(0,e)$ missing the slit and using the reflected continuation. One can keep the scaled radii bounded below, by smoothness of the lip and by crossing the plane only at the last ball. On this chain the scaled field and the analytic comparison solution have local $L^2$ norms $O_N(r^{-3/2})$ by local energy. Propagation by the three-ball inequality gives an interior estimate for their difference on the last smaller ball of order
$$
               O_N(r^{\delta(N+1)-(1-\delta)3/2})
$$
for some $\delta>0$ independent of $r,N$. Indeed lift by $e^{krt}$ in a fourth scaled variable to use the harmonic inequality (monotonicity of logarithmic slopes follows by the orthogonal homogeneous expansion on each ball). Interior estimates give the same power for every fixed scaled derivative, losing the derivative order as a power of $r$ for physical derivatives. No bound on the dependence of the constants on $N$ is used.

Since all odd $x$ derivatives of the reflected solution vanish on the exterior plane, taking $N$ sufficiently large for each derivative and passing to the limit gives zero for **every** derivative of $U_A$ at $P$ containing an odd number of $x$ derivatives. The actual $h$ on $I$ is consequently smooth and flat at $\gamma$. This argument needs only a connected open continuation of the Neumann plane up to that exterior lip arc, scale-proportional connecting balls and a polynomial local norm bound in the chain. There is no implication that the two true fields in $H$ coincide.

Globally the lower solution has weak plane derivative equal to this same $h$ extended by zero. It agrees away from $\gamma$, and a distribution in $H^{-1/2}_{\rm loc}$ supported on this smooth curve in the plane must vanish. Indeed use cutoffs in three-space equal to one within distance $\epsilon^2$, zero beyond $\epsilon$, and linear in log distance between, with smoothing if needed. Their $H^1$ norms tend to zero by the tube measure and the logarithmic gradient integral. Multiplying by a fixed smooth test and taking plane traces proves the assertion by duality. Reflection thus creates exactly $-2h\,dS_I$ as Helmholtz residual. The reflected tail is outgoing after subtracting $p$ by evenness of $p$ and the true tail. Entire outgoing uniqueness proves (L1). If $h$ vanishes on any open part of $I$ it vanishes throughout by interior analyticity, and (L1) gives $W=p$ below. Then $U_A=p$ by continuation on its connected own fluid, impossible on its wall.

Take the least transverse order $l$ occurring along an open lip arc, using normal coordinates $x$ and signed planar distance positive out of $I$. Such an order exists by the finite-order argument of rim-moments.md, §5, since identically zero transverse coefficients have all tangential derivatives zero. The degree $l$ polynomial at a point where it is nonzero is harmonic in these two variables, because the lower transverse coefficients vanish on the arc, and is even in $x$. In angle from the positive distance ray it is therefore a nonzero multiple of $\rho^l\cos(l\theta)$. Dirichlet at the true tangent line gives (L2) wherever this coefficient is nonzero. In particular on some subarc the angle is constant. The points lying on a constant-angle subarc are dense by this argument applied to every open arc. Smoothness makes the angle derivative zero everywhere. Connectedness gives the assertion on the full lip.

## 3. Exponential approximation at one point

We include details of the change of scale from the analytic-cap proof of HT/author/spectrum-germ.md §§2–4. Its initial argument used a perpendicular ray. The slanted exponent below is exactly the exponent in the extension (G10) in §7 of that same HT source. Here we use the derivative rather than a wall value, with its formal zero trace obtained on a hidden disk by §2 above. We give a direct Green representation proof of the sector step. No novelty is claimed for the tilt exponent.

Assume (L3) at $P=0$, and put
$$
 n_j=2^j,\qquad r_j=\delta(n_j\log(e+n_j))^{-\sigma},
 \qquad H_j=T_{n_j-1}H .
$$
Then for fixed sufficiently small $\delta$, $|H-H_j|\le C e^{-cn_j}$ on the real disk of radius $r_j$, and $|H_j(Y)|\le C|Y|^2$ in the complex disk of radius $4r_j$. Indeed (L3) bounds each degree $m$ on the unit real sphere by the coefficient bound there, by taking limits on rays. Complexification of homogeneous polynomials by polarization costs at most $2^m m^m/m!$. After division by $|Y|^2$ the sum over $m\ge2$ is bounded by a geometric series times a polynomial using $m\le n_j$. The ratios of consecutive radii stay in a compact subinterval of $(0,1)$.

There are local Helmholtz functions $v_j$ holomorphic and bounded on $|X|<a r_j$ in complex space for fixed $a>0$, such that
$$
 |v_j-U_A|\le C e^{-c n_j}\quad
    (X\text{ real in the common fluid and comparison side}),\qquad
 \|v_{j+1}-v_j\|_{|X|<a' r_j}\le C e^{-c' n_j}.                   \tag{L4}
$$
Here the comparison side is $y_n>H_j(Y)$. To see this solve on $B_{r_j}\cap\{y_n>H_j(Y)\}$ with Dirichlet data the smooth true extension minus its value on the comparison graph at the same $Y$. The graph value and the residual of the extension on this set are both $O(e^{-c n_j})$ by smoothness and the graph estimate. Dirichlet coercivity and comparison with a multiple of $e^{-c n_j}(2-|X|^2/r_j^2)$ give the first bound. The extension may be taken smooth to any fixed high order here. In scaled coordinates the flattened height $H_j(r_jY)/r_j$ is holomorphic of norm $O(r_j)$ on $|Y|<4$. The uniform factorial estimate (G4)–(G5) of HT/author/spectrum-germ.md applies verbatim. In that calculation the needed inputs are only this fixed holomorphic bound, small principal perturbation after scaling, zero flat trace, bounded scaled solution and bounded $kr_j$. It uses the $H^2$ estimate of the odd zero-trace extension for purely tangential differentiations followed by solving for pairs of normal derivatives. Thus the ball of holomorphy and its bound are fixed in scaled units. On a real box strictly on the fluid side and inside the common analytic balls the consecutive differences are exponentially small. Tensor Chebyshev extrapolation gives the second bound on a smaller complex ball. More explicitly on a box of linear size $\lambda r_j$ centered a distance $2\lambda r_j$ inward the polynomial growth to the complex ball of radius $\lambda r_j$ costs at most $C_0^{m+1}$ at order $m$, by the Chebyshev coefficient formula on the box and the recurrence on a fixed complex target. Taylor tails cost $C(C_1\lambda)^{m+1}$ on both sets. Choose $\lambda$ small and then $m$ a small positive multiple of $n_j$.

For every fixed order the coefficients of $v_j$ converge to the true jet at 0. Indeed (L4) and Cauchy estimates are summable for every fixed derivative on nested balls and give uniform bounds on each derivative there. The error from its limiting coefficient at the center is $O_m(e^{-c'n_j/2})$ at fixed degree $m$. Compare the finite Taylor formulas at $r_j X$ for real $X$ in a fixed strictly interior box, successively in increasing degree, using the first part of (L4). This identifies the limiting polynomials. Now restrict $\partial_x v_j$ to the original complex mirror plane (different from the tangent plane of the wall). Every limiting coefficient on it vanishes by §2. On a fixed smaller disk of radius $a''r_j$ this implies
$$
                    |\partial_x v_j|\le C e^{-c''n_j}.             \tag{L5}
$$
For $m\le c_0 n_j$ bound the degree $m$ homogeneous term along complex lines by summing the consecutive coefficient differences, at most
$$
      C\sum_{\ell\ge j} e^{-c'n_\ell} r_\ell^{-1}
                         (r_j/(2r_\ell))^m
$$
on that disk by Cauchy after shrinking $a''$. This remains exponentially small for sufficiently small $c_0$ because $\log(r_j/r_\ell)\le C(\ell-j)$ and $n_\ell=2^{\ell-j}n_j$. Higher degrees cost an exponentially small tail by the bounded holomorphic extension on its own scale. The same bound holds for every fixed number of further derivatives along that plane at the cost of another fixed shrink.

## 4. The full slanted sector

Let $v=(0,-e)$ be the inward unit planar direction at the lip. Relative to the actual wall tangent coordinates its inward normal component is $\sin\alpha$ and its tangential projection has norm $\cos\alpha$. For every fixed planar differential monomial $D$ we continue the function $D\partial_x U_A(zv)$ of one complex variable into
$$
 0<|z|<r_*,\qquad
        (\Re z)\sin\alpha-|\Im z|\cos\alpha>D_0 |z|^2              \tag{L6}
$$
and prove
$$
                |D\partial_x U_A(zv)|
                      \le C_D\exp[-c_D |z|^{-1/\sigma}/
                                                 \log(1/|z|)] .   \tag{L7}
$$
Only fixed-order losses are allowed. In particular a fixed loss in the angular opening would be problematic.

Here is a direct three-dimensional continuation by the ordinary Green formula. Choose the largest $j$ with $|z|\le a_3 r_j$ where $a_3$ is small, so $r_j\asymp |z|$ and $n_j\asymp |z|^{-1/\sigma}/\log(1/|z|)$. In a ball of radius $6|z|$ intersected with the half-space $y_n>C_*|z|^2$, both true and comparison fields exist, with exponentially small difference by (L4). Choose $C_*$ larger by at least two than the uniform height bound divided by $|z|^2$ on the ball of radius $7|z|$, and $D_0>C_*+1$. Interior estimates thus give exponentially small Dirichlet and Neumann data of the difference on the boundary of the truncated ball, with losses at worst fixed powers of $|z|^{-1}$. Extend by Green representation at the evaluation points $(\Re z)v+i\tau v$ for $|\tau|\le|\Im z|$.

For the kernel centered at a boundary point $Y$ put $P=(\Re z)v-Y$, $Q=\tau v$. Its squared complex distance is
$$
                 (P+iQ)^2=|P|^2-|Q|^2+2iP\cdot Q .
$$
On the spherical part the real part exceeds $c|z|^2$. On the flat part $P_n>|Q_T|+|z|^2$, where $T$ denotes tangential projection relative to $y_n$. If $P\cdot Q=0$ then $P_n\le |P|\cos\alpha$ for $\tau\ne0$, excluding the nonpositive real axis. Moreover the modulus is bounded below by $c_\alpha |z|^4$. For $|\tau|<|z|^2/2$ this follows from $|P|>|z|^2$. Otherwise either $|P\cdot Q|\ge |z|^4/8$ or the component of $P$ along $v$ is at most $|z|^2/4$. In the latter case $P_n\le |P|\cos\alpha+|z|^2/4$, again giving the bound. Thus the square root from positive real distances is admissible and all fixed kernel derivatives cost only powers of $|z|^{-1}$.

The representation therefore gives a holomorphic continuation of the true germ along these straight imaginary segments. It is consistent on overlaps since each small change of endpoint allows the same integration region, and continuations along a fixed segment agree by their common real germ. The corresponding continuation of $v_j$ agrees with its bounded extension. Apply the kernel estimate to the difference, then use (L5) for the comparison term. This proves (L7).

Finally take $\Re w>R$ and use
$$
                 z=(w+B w^{1-\sigma})^{-\sigma}
$$
with branches from positive reals. For fixed sufficiently large $B$ and then large $R$ this maps into (L6). Indeed $\Re w^{1-\sigma}\ge\sin(\pi\sigma/2)|w|^{1-\sigma}$. The argument of the sum stays at least $c_\sigma B |w|^{-\sigma}$ from the edges of the right half-plane. Thus $\alpha-|\arg z|\ge c'_\sigma B |w|^{-\sigma}$, which suffices since $|z|\asymp |w|^{-\sigma}$. By (L7) the composition is bounded by $C_D\exp[-c'_D |w|/\log |w|]$. It vanishes identically. Indeed otherwise take a real point of nonvanishing and map the unit disk by a translated, positively dilated Cayley map to that half-plane taking zero to that point. For the bounded composition Jensen's inequality bounds the circular means of minus the log modulus above uniformly. After adding a constant to make this nonnegative, Fatou's lemma contradicts the nonintegral lower bound $c/(|\theta|\log(1/|\theta|))$ at the point mapping to infinity.

In particular all planar derivatives of $h$ vanish along the inward ray for small positive distances. One may use the same segment for every order by real analyticity on the ray inside $I$. Hence $h=0$ on an open subdisk, contradicting §2. This completes the single-point test.

Only this conditional test uses the one-point remainder bound. The geometric crossing angle can be arbitrarily small in the hypothesis, and the required exponent then becomes correspondingly more stringent. No conclusion about an arbitrary smooth return follows from flatness alone.
