# NLT43-3. Actual angular graphs on cones and expanding measured terminal charts

Keep the hypotheses and notation of NLT43-1, in particular finite total tie mass without any bound on how low the ties occur. At almost every joint terminal incidence with both prices positive we have the following statement, using its angle pair $\xi,\eta\in\partial\mathbb D$ and $b=\lim s_y/s_x>0$.

For every fixed finite aperture $K>0$ the incidence is represented by an actual holomorphic graph $y=T_\xi(x)$ on a sufficiently small open Stolz cone
\[
        0<s_x<t_\xi,\qquad |\arg(x/\xi)|<K s_x .
\]
The graph belongs to the original reduced zero curve. On the cone it satisfies uniformly
\[
 T_\xi(x)\to\eta,\quad s_y/s_x\to b,\quad
 \frac{d\log T_\xi(x)}{d\log x}\to b,\qquad
      \log\frac{T_\xi(x)}{\eta}
                  = b\log(x/\xi)+o(s_x).                            \tag{1}
\]
There are positive thresholds $\epsilon_\xi,t_\xi$ such that for a cone point at most one root has $|y-\eta|<\epsilon_\xi$ and $|s_y/s_x-b|<\epsilon_\xi$.

Consequently the measured incidences with both prices positive are covered up to null sets by countably many angular charts between measurable subsets, on which the terminal map is the restriction of an increasing $C^1$ local diffeomorphism with derivative $b$. In the forward direction of the ultimately active slot these derivatives are strictly above one, almost everywhere. Each chart may have a fixed positive expansion gap after partition. The $C^1$ extensions on gaps need not themselves be joint incidences. This is weaker than the proper annular incidence of N281 in cardinality and stronger than a measurable rerooting in its local differentiability. It makes no assertion that the physical coordinate map through $\psi(\xi)$ is analytic there.

## 1. Deterministic angular bounds for the sheet budget

Use the angular disintegration $\kappa_\xi$ and countably many tests of NLT43-1. The following strengthening of its (5),(6) is convenient. For any finite positive disk measure $\gamma$, for length-a.e. $\xi$ the normalised averages
\[
 \frac1{s_x}\operatorname{avg}_{|\log(z/x)|<r s_x}
                 G_{\mathbb D}\gamma(z)
       \longrightarrow \frac{d\,{\rm sweep}(\gamma)}{d\theta}(\xi)       \tag{2}
\]
hold as $x$ tends to $\xi$ in any fixed finite aperture, for each fixed $0<r<1$; the averaging measure is area in logarithmic coordinates. Similarly $\gamma\{|\log(z/x)|<s_x/2\}=o(s_x)$.

Here are details of the uniformity. For $w$ in the disk put $d_w=1-|w|$. Outside $|w-x|<C s_x$ with a sufficiently large absolute $C$, the average of the kernel divided by $s_x$ is at most $C_K d_w/|\xi-w|^2$ by the explicit disk Green function. In the remaining part use
\[
  G_{\mathbb D}(z,w)=\frac1{4\pi}
       \log\left(1+\frac{(1-|z|^2)(1-|w|^2)}{|z-w|^2}\right).
\]
For $d_w\ge c_r s_x$, the logarithmic singularity has uniformly bounded mean on the averaging disk for fixed $r$, since the disk is comparable after scaling by $s_x$ and the area density changes by a bounded factor. The normalized bound there is again $C_{K,r}d_w/|\xi-w|^2$. For $d_w<c_r s_x$ choose $c_r$ small so the separation from the averaging disk is at least a fixed multiple of $s_x$. The logarithm bound by its argument minus one gives the same result. The majorant is integrable in $w$ for length-a.e. $\xi$ by the Poisson formula and Fubini. For fixed $w$ the limit is the ordinary Poisson density since $s_z$ has exact average $s_x$. Dominated convergence proves (2), also for signed measures by decomposition. The disk-mass estimate follows by the same integrable majorant restricted to $|w-x|\le C s_x$, $d_w\asymp s_x$. These arguments work simultaneously at a good $\xi$ for any fixed radii and apertures, including countably many measures.

Fix such a good $\xi$ and a listed atom $\eta$ with $b$ positive finite, from NLT43-1 §2. For any sequence of actual points $(x_n,y_n)$ with $x_n$ tending to $\xi$ inside a fixed cone, $y_n\to\eta$, $s_{y_n}/s_{x_n}\to b$, the derivative limit and the fixed-relative-neighborhood graph statement of NLT43-1 §§3–5 remain true. The following points verify the passage to these sequences, which need not be sampled along paths.

* The budget (8) there for the $X$ projection follows solely from (2) above on the $x$ side, using the same $w_{I,e}$ and (3) of NLT43-1. Use the estimates at each fixed small scaling radius $r$ and then choose $r\downarrow0$ slowly. To be explicit, take $r_j=1/j$ and at step $j$ take the centers so late that (2) is accurate to $1/j$ at the finitely many needed radii $A r_j$ for the first $j$ rational $A$ with $A r_j\le1/2$, and for the first $j$ test measures. Diagonal exhaustion gives the asserted bound on all fixed bounded boxes. The estimate for $dA_Y$ in NLT43-1 (8) is not needed in the graph proof.
* The energy estimate (9) there depends only on the $x$-projected finite energy measure of §4 and this same $X$ area. It follows from the disk-mass estimate above, choosing centers still later relative to $r_j$. No nontangential assumption at $\eta$ is necessary.
* Thus the product-measure, monotonicity and degree argument in NLT43-1 §5 applies to every such sequence after suitable subselection. If the derivative conclusion or the availability of some fixed radius for all late centers failed, one could take the bad centers arbitrarily late for each prescribed shrinking radius and apply precisely this argument. In particular one radius and positive thresholds work uniformly when $x$ is sufficiently near $\xi$ in that cone and $|y-\eta|,|s_y/s_x-b|$ sufficiently small. Otherwise for each $r_j$ take a violating point with these deviations below $1/j$ and with $x$ arbitrarily far down the cone.

For clarity the same budget also implies uniqueness over a fixed base point in that regime. Suppose there are two distinct roots along a sequence at the same $x_n$ satisfying the two limiting conditions. Choose centers late relative to $r_j$ as above for both. In their two scaled charts the unramified graphs cover the $X$ disk $|X|<1$ and have $W=Y-bX$ uniformly tending to zero. They are distinct over that disk counted as analytic germs, since they differ at its center. The $y$ positions of both graphs tend uniformly to $\eta$ and $s_y/s_x\to b$ there. Therefore the single cutoff budget (7) of NLT43-1, averaged over $|X|<1/2$ with the *same* $\kappa_\xi$ and tests, bounds their total degree by one in the limit, a contradiction. This argument covers two different center sheets even if their angular displacements relative to one another are much larger than $s_{x_n}$. Multiplicity at a coalescence is already ruled out by the local graph result. The sequence formulation gives the asserted fixed uniqueness thresholds.

## 2. Existence over a whole cone

The positive-price lists of NLT43-1 are deterministic at a.e. input angle. Under disk Brownian law conditioned to exit at a good $\xi$, almost every path therefore has a final lift with the designated endpoint and ratio. This uses disintegration of ordinary disk Brownian law, with conditional law the Poisson-kernel transform: the conditional law on a stopped compact interior piece has density $P(X_{\rm stop},\xi)/P(0,\xi)$ by the strong Markov property. One may use the continuous versions for the transform at each $\xi$ and then the full-measure set where path disintegration holds. No individual prescribed path is required to have positive probability.

Take any sequence $x_n$ tending to $\xi$ in the fixed cone. For each fixed small $\rho>0$, conditioned disk Brownian motion hits $|\log(z/x_n)|<\rho s_{x_n}$ with probability bounded below by $c_{K,\rho}>0$ independent of $n$ sufficiently large. Indeed ordinary motion from zero reaches a circle $|z-x_n|=c\rho s_{x_n}$, lying in that disk, with probability $\gtrsim_\rho s_{x_n}$ by optional stopping the disk Green function with pole $x_n$ at that circle or the disk exit. Its initial value is $s_{x_n}/(2\pi)$ and its boundary maximum on the small circle is bounded by a constant depending on $\rho$. The Poisson-transform density there is $\gtrsim_{K,\rho}1/s_{x_n}$. These visits must be on the final path segment as $n\to\infty$ on any individual path with infinitely many such hits, by compactness of each earlier closed time segment.

Use an aperture larger by a fixed buffer for the preceding local estimates. If no actual pair with the required endpoint and ratio accuracy were available over infinitely many of the small disks, a positive-probability limsup of the hitting events would contradict the almost sure final lift and its limits. Thus for every fixed small $\rho$ and every fixed accuracy, all sufficiently late disks contain suitable centers. By a diagonal choice we obtain actual $(x_n',y_n')$ with $|\log(x_n'/x_n)|=o(s_{x_n})$, $y_n'\to\eta$, and $s_{y_n'}/s_{x_n'}\to b$.

The uniform fixed-relative-neighborhood graph about these centers reaches $x_n$. On that graph $\log(y/y_n')$ is bounded by a constant times $s_{x_n}$ throughout a fixed relative disk and vanishes at the center. Cauchy therefore shows its value at $x_n$ is $o(s_{x_n})$. This supplies a root at the prescribed point with the same limiting conditions. Since the sequence was arbitrary, existence holds uniformly throughout the late cone at every fixed accuracy. Take accuracy strictly smaller than the uniqueness thresholds. These roots are simple and continue holomorphically on a small neighborhood of each point, agreeing on overlaps by uniqueness. This yields the claimed graph with derivative convergence on the whole cone. Integrate that derivative in the convex logarithmic cone along segments to the vertex, using the limiting value $\eta$, to obtain the last formula of (1).

## 3. Measured angular differentiation

Choose an aperture, for example $K=4$, and take a measurable listing of the atoms and ratios by the finite threshold lists of NLT43-1. Work on angular subintervals with ordinary argument branches for both endpoints. Partition up to null sets into countably many compact subsets on which the output angle and $b$ vary continuously, $b$ is bounded above and away from zero, the uniqueness thresholds and depths in the cone have common positive lower bounds, and the limits in (1) are uniform over each of these subsets. Here one uses Lusin and Egorov on the angular variable. For measurability one can test the thresholded graph properties on a countable atlas of analytic curve disks and countable dense angular and depth parameters in each open cone. Equivalently use Borel witnesses for existing violating ordinary roots or two roots on compact subboxes, with strict inequalities exhausted first. Near a good incidence the selected root is isolated by the thresholds, so the graph and derivative there are given by a measurable selection among countably many local inverse charts. Countable exhaustion and removal of null exceptional angles suffice.

Take two nearby input angles $\theta_1,\theta_2$ in one such piece. The point $x=\exp(-|\theta_1-\theta_2|+i(\theta_1+\theta_2)/2)$ lies in both cones. By uniformity and continuity the two candidate outputs there satisfy the same uniqueness test and must coincide. Subtract their expansions (1) at that point. Writing the output angle as $\Theta$ yields
\[
 \Theta(\theta_2)-\Theta(\theta_1)
       =b(\theta_1)(\theta_2-\theta_1)+o(|\theta_2-\theta_1|)
\]
uniformly on the compact piece. This is the one-dimensional Whitney $C^1$ condition with positive derivative. One may shrink to finitely or countably many pieces of small diameter and interpolate on complementary gaps with cubic Hermite polynomials matching the endpoint values and derivatives. On short gaps their derivatives differ uniformly little from the endpoint derivatives by the displayed estimate and continuity, and one extends linearly at the outer endpoints. Taking small enough pieces gives an increasing $C^1$ local diffeomorphism. On active inputs the slope is above one a.e. by NLT43-1, so a countable partition away from one yields strict expansion on these chart extensions after further shrinking.

Only the data on the measured subsets have been obtained from the field. In particular one cannot iterate the arbitrary $C^1$ interpolations outside these subsets as physical transfers, or use them to infer the absence of hyperbolic returns on open angular intervals. Also this result does not count ordinary stops or outputs of zero opposite price, and does not require a global degree bound.
