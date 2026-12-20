# Author-side checks of the common-field limit in (334)–(337)

I checked [directed-limit.md](directed-limit.md) with its stated inputs from [tilted-integrated.md](tilted-integrated.md), denoted by D, and [directed.md](directed.md) §2. I found no fatal defect. This is a local author calculation and carries no review verdict. The direction threshold (304) is not needed.

## 1. Base point, submean and cutoffs

Write $\sigma_j=|x_j|$ for the original radius of the selected large-amplitude point. The proof of $N\le CS^3$ in directed §2 uses the maximizing score and the enlarged backward cap where $P(\omega)\ge1/2$. It does not require a lower bound $P(e)\ge\gamma$. Combining $H\ge\exp(cR^{.01}\log R)$ with the global $CS^3$ amplitude bound shows that $S$ dominates every fixed power of $R$. Thus $\sigma_j/S\to1$ by the displayed distance bound in the draft. On $|X|\le D$ the ratio of the translating weight to the actual weight lies between $\exp(\pm(D/R^2)^{.15})$ by subadditivity of $r^{.15}$. The rescaling factor itself is constant in space, so the distributional equations and their signs are unchanged.

The submean argument for $w_j$ and $Z_j$ is valid even on boxes meeting seams. For $v$ either zero extension, the lifted test satisfies
\[
       \Delta_{X,t}\big(e^{2t}|v|^2\big)
                 =2e^{2t}\big(|\nabla_X v|^2+|v|^2\big)\ge0
\]
in distributions. One can test the weak field equation by a smooth scalar test times $\bar v$, which annihilates the conormals on the zero traces. Equivalently the interior derivative of $|v|^2$ has zero trace on the open faces and the seam tubes give no term at each fixed geometry. This identity is for the squared modulus of the harmonic lift. Neither zero extension itself is asserted harmonic across a face. The local $H^1$ bounds follow by precisely the same testing with squared cutoffs.

For real $\chi\in C_c^\infty$ the identity for the room extension is
\[
 \int |\nabla(\chi w_j)|^2
        =\int(\chi^2+|\nabla\chi|^2)|w_j|^2 .
\]
Expansion and real parts of the weak equation tested by $\chi^2\bar w_j$ prove it in Cartesian coordinates, with no approximation involving $\sigma_j$. Weak lower semicontinuity on the left and local strong $L^2$ convergence on the right give (335) in the correct direction.

## 2. Vertical intervals and equality of energies

In the rotated translated frame the radial charts converge to the identity in $C^1$ on each bounded box, with displacement $O_D(\sigma_j^{-1})$. Interpolation on a slightly larger box gives
\[
 \|v_j\circ\Theta_j-v_j\|_{L^2(K)}
             \le C_K \sigma_j^{-1}\|\nabla v_j\|_{L^2(K')}.
\]
The interpolating maps have uniformly bounded inverse Jacobians since their perturbations of the identity have Lipschitz constants tending to zero on the enlarged box. This suffices for strong $L^2$ chart convergence before the limiting energy is known. Weak derivatives have the same weak limit by the local norm bounds.

Take a subsequence with summable squared $L^2$ errors on each integer box. Fubini then gives convergence on all the bounded integer vertical intervals for almost every transverse $y$. In the radial chart those vertical lines are genuine rays on every such box for large $j$. Essential support of diameter greater than $\pi$ in the limit would give two positive-mass bounded intervals separated by more than $\pi$ and hence the same two for all sufficiently large $j$. This contradicts the **single** interval of length at most $W_j\to\pi$. A one-dimensional $H^1_{\rm loc}$ representative which vanishes off a bounded interval has zero trace at both endpoints. Thus the vertical deficit for $\chi w_\infty$ is nonnegative on almost every line. Also $\int |w_\infty(y,z)|^2 dz\le\pi$ since the limiting modulus is at most one.

For any fixed cylinder over $|y|\le b$, choose the logarithmic cutoff of outer radius $B>b$ and then $T$ covering its vertical range. Dropping the vertical deficit gives for the transverse energy on this cylinder the bound
\[
           2\pi^2/\log(B/b)+C T^{-2}\|\phi_B\|_2^2 .
\]
Approximation of the fixed Lipschitz cutoff by smooth ones is valid with uniformly bounded local gradients. The order of limits is important. Send $T$ to infinity first with $B$ fixed, then $B$ to infinity. This proves the claimed transverse independence. For $w_\infty=f(z)$ a vertical cutoff constant on a neighborhood of its support cancels the transverse cutoff terms exactly in (335), leaving $\|f'\|_2^2\le\|f\|_2^2$. Interval Poincaré gives equality if $f$ is nonzero, forcing length $\pi$ and the complex first sine (336).

For either limit the original cutoff identity now holds with equality for every $\chi$. In the sine case this follows by testing the one-dimensional equation in the open slab and using zero endpoint values. Thus the norms of $\nabla(\chi w_j)$ converge to the norm of $\nabla(\chi w_\infty)$, yielding strong local $H^1$. Chart convergence in the same norm follows by splitting off $w_j-w_\infty$ using uniform metric bounds, then approximating $w_\infty$ by smooth functions. The strong convergence is proved before using the pressure-separating tests.

## 3. Upper and lower conormals

The two distribution equations give separate uniform local $H^{-1}$ bounds:
\[
   \beta_j=(\Delta+1)Z_j,\qquad
   \mu_{{\rm low},j}=-(\Delta+1)(w_j+Z_j).
\]
Variation on compact subsets off the two planes tends to zero for the upper measure. Indeed the positive Kato measure of each real component dominates its absolute upper conormal. Before taking any positive part of the test derivative this gives
\[
  \int \varphi\,d|\beta_{j,i}|
           \le\int |w_{j,i}|(\Delta+1)\varphi,\qquad \varphi\ge0 .
\]
The limit on the right is zero away from the planes even inside the slab, since $|w_{\infty,i}|=|A_i|\sin(z-a)$ there. If the component vanishes, its entire right side tends to zero. With $w_\infty=0$ this argument holds throughout space. Replacing $(\Delta+1)\varphi$ by its positive part prematurely would lose this conclusion.

In case (336), let $K$ be a box with top strictly below $b$. A fixed interval $I\Subset(a,b)$ strictly above $K$ has $\int_I|f|^2>0$. On fixed transverse disks the corresponding chart masses converge in $L^1_y$ to this positive constant. Outside an exceptional set of transverse area tending to zero, there is occupied room above the box on the same radial ray. Consequently the part of $K$ on this ray is in the union, even if it is below the lower wall. Hence $Z_\infty=0$ below $b$, and the upper measure cannot have a limiting term at $a$.

To check exclusion of lower conormal at the upper plane, a convenient choice is
\[
 g=g_0\Big/\int g_0(t)f(t)\,dt
\]
for a real nonnegative nonzero $g_0\in C_c^\infty(a,b)$. The normalization is generally complex. Let $d=b-\sup\operatorname{supp} g>0$. Strong $H^1$ chart convergence gives $m_j\to1$ in transverse $H^1$ on compact disks, by Cauchy–Schwarz in the fixed $t$ interval, also after a transverse derivative. For a fixed Cartesian test $\varphi$ supported within $|z-b|<d/4$, define
\[
 \varphi_j(X)=\varphi(X)\,
         m_j\big(\operatorname{pr}_y\Theta_j^{-1}(X)\big).
\]
On its compact support the inverse chart vertical coordinate is above $b-d/2$ for large $j$. Wherever $m_j(y)\ne0$, the lower endpoint on the corresponding ray lies strictly below $b-d$. Thus **the lower conormal pairing with $\varphi_j$ is exactly zero for each sufficiently large $j$**. At the other transverse points the test vanishes. The finite-geometry continuous tests have the required traces, by the locally Lipschitz zero extensions and smoothing. Moreover $\varphi_j-\varphi\to0$ in Cartesian $H^1$, since the $H^1$ norm of $m_j-1$ on a fixed disk controls its extension to a bounded chart box and the inverse chart derivatives are bounded. The uniform $H^{-1}$ bounds now allow this test substitution even without uniform bounds on areas or on the wall slopes.

The derivative jumps of $w_\infty$ are $A$ at $a$ and $A$ at $b$, so $-(\Delta+1)w_\infty=-A(\delta_a+\delta_b)$. Near $b$ the preceding test identifies the upper pressure with $-A\delta_b$. Together with the lower-plane and off-plane checks this gives $(\Delta+1)Z_\infty=-A\delta_b$ globally. The extension $-A\sin(z-b)\mathbf1_{z>b}$ has exactly this derivative jump. Its difference from $Z_\infty$ is globally homogeneous and zero in the open lower half-space, so (337) follows. There is no identification of two different pressures by weak convergence alone.

## 4. Which branch transfers the peak?

If a fixed fractional gap in (334) existed, the weighted maximum would be a room maximum, attained by compact support of $w$ at each geometry. The submean inequality at the origin gives a lower bound of one for the limit of the means of $e^{2t}|w_j|^2$ on each fixed lifted ball. Strong local $L^2$ passes this bound to $w_\infty$. Sending the radius to zero now uses continuity of (336) and gives $|w_\infty(0)|=1$. In particular $|A|=1$, $a=-\pi/2$, $b=\pi/2$. The upper field (337) has modulus one at $z=\pi$ and is arbitrarily close to one on a fixed positive-volume set. This contradicts the uniform fractional upper gap for the weighted common field by local $L^2$ convergence and the weight ratios. No pointwise convergence of the original sequence at the origin is needed.

If the room limit vanishes at a fixed-fraction total peak in the sense that $w_\infty\equiv0$, the Kato calculation gives an entire homogeneous common-field limit. The lifted submean rules out infinitely many such peaks coming from the rooms along this subsequence, and proves that the common-field limit is nonzero. For its analytic zero-set assertion, stratify a nontrivial real component by the multiindex of a least-order nonvanishing derivative at each zero. Each stratum lies in the regular zero set of a derivative of one lower order, so has volume zero by countable charts. On any compact box, $\int_{O_j}|Z_\infty|^2\le\|Z_j-Z_\infty\|_2^2$ with the box understood, which proves vanishing union volume after splitting at a small modulus threshold. For the slab branch above $b$ the same argument applies. Below $b$ the ray argument supplies coverage in volume. To transfer coverage back from the chart use a slightly enlarged box still below $b$ containing the inverse image of the given box for large $j$. Its exceptional volume controls the physical exceptional volume by the bounded Jacobian. A thin strip handles boxes crossing $b$.

Thus the two branches and peak transfer in (334)–(337) are consistent. The maximum conclusion uses the original weight at the same center and the same scale. A limiting standing wave or an entire local wave has no inherited global radiation assertion. These checks leave the original uniqueness question open.

## 5. Checks on the appended location and sign statements

For clarity take $n=\nabla P/|\nabla P|=(e_1-2e_3)/\sqrt5$ in the original normalized coordinates, so $P(x)=(\sqrt5/2)n\cdot x$. The factor $\sqrt5/2$ only changes numerical constants. The support direction in a moving frame is the rotated $n$.

For (339) a ball of radius $5\sqrt R$ about $x_j$ cuts a cap of area $O(R/s^2)$ in direction, with $r/s\to1$ and at most four radial units per occupied ray. Hence its occupied volume is $O(R)$ and D(13) applies with cost $O(R^{-1})$ per unit mass. In (340) the factor $r^{-2}$ in $m_D=\int\theta^2r^{-2}|u|^2$ cancels on substituting the equation for $\Delta_\omega u$. The radial integration by parts gives exactly the stated cutoff derivative loss. After division by $s^2$, $R^{-1}\le D^{-2}$ and the local modulus bound prove (340).

The fixed-fraction origin in the slab has $|f(0)|\ge\eta$, so strong local chart convergence supplies a uniform lower bound on a transverse unit-disk average for all the indicated $D$. The submean argument then gives positive mass on a transverse region of area comparable to $D^2$. The positive transverse score displacement has a lower bound proportional to $a_0 C_1D$ before the $O(D)$ losses and the $o(D)$ chart error. For $D<R^{.49}$ apply the **proof** of D(22) with the disk centers on the support of the spatially cut-off field. Their angular cutoff products stay on that support even if the partition disks are larger than the spatial ball. The disk cutoff cost $O(R^{-.98})$ is absorbed as before. Thus the indicated $R^{.004}$ iterations give ratio $O(R^{-.006})$ or better. The far disk within the connected annulus therefore has vanishing rescaled mass. The resulting annular Poincaré costs cannot be paid on an unbounded number of disjoint annuli under (339). All annuli and their vertical bands fit the physical ball there eventually since $C_1R^{.49}=o(\sqrt R)$ for fixed $C_1$.

In the near-normal case the recentering in the directed tail estimate preserves $s/S\to1$. The original winner is used for ineligibility, and the new height error $R^{.475}$ is negligible relative to $\gamma R^{.70}=R^{.60}$. The envelope about the new center is at most $1+H/\rho(x_j)$ by subadditivity. These checks support (338) using (316); the earlier transfer (334) did not require that additional input.

For (342) in the strictly higher-score case, the fixed-angle version of the signed kernel bound (F19) has the required orientation. In its damped representation the phase gradient in frequency is $X-Y-2t v$. For small $t$ relative to $|X-Y|$ the radial direction is nonstationary, while for larger $t$ the $n_j$-component is positive on the stated cone because $n_j\cdot v$ is strictly negative. On the complementary cone $n_j\cdot Y\ge c|Y|-C$ at bounded observations, giving a score excess $\gtrsim R^{.48}+|Y|$. The cutoff argument just described is valid again; the exponential in $(R^{.48}+|Y|)/R^{.47}$ dominates the local growth envelope and the unit-cover costs. Bounded source sets in the first cone have vanishing upper-pressure variation by the zero-room version of Kato. Thus the sign statement is a local Fourier support restriction under (341). No outgoing condition for the full limiting field has been inferred.
