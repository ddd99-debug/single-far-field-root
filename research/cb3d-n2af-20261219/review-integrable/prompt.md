Run_id: 20261219T050056Z_7d73dc37fce3. Statement: In three dimensions at $k=1$ take smooth bounded connected open materials $\bar A_n\subset B_n$ with connected exteriors, compact connected embedded one-sided complete walls, both rotational about the z-axis, contained in a fixed ball. Assume their Dirichlet totals for the sole plane $p_{\rm in}=e^{iz}$ with outgoing corrections have the same full complex far field within each pair. In a fixed open cylinder $0\le\rho<r_0,\ a<z<b$ assume $\bar B_n$ lies there only in $\rho\le\epsilon_n\to0$ and has a meridian crossing from a to b at positive radii $\le\epsilon_n$ staying in the closed height interval. Assume the common exterior totals converge smoothly locally on the punctured cylinder to a nonzero solution U. Use the signed flux implication below as an explicit input. Then on **no** nonempty open subinterval can U be locally $L^p$ across the axis in three-dimensional volume for any $p>5/2$. In particular its local representation there as the Helmholtz single layer of a locally finite complex axial measure plus a regular solution is impossible. No condition on shell multiplicities or real rank is needed.. Proof:
# Lemma 1. Trace estimates and the distribution on the axis

## statement
Use $k=1$ in scaled coordinates. Let U be an axial complex Helmholtz solution on the punctured cylinder $0<\rho<r_0,\ a<z<b$. Assume $U$ belongs locally **across** the axis to $L^p$ in three-dimensional volume, $5/2<p<\infty$. On every compact interior interval I and for sufficiently small r,
\[
 \sup_I|U(r,z)|\le C r^{-3/p},\qquad
 \int_I(|U(r,z)|+r|U_\rho(r,z)|)\,dz\le C r^{-2/p}.                 \tag{I1}
\]
For the locally integrable extension there is a distribution $\mu$ on $(a,b)$ with
\[
 (\Delta_3+1)U=\delta_{x_\perp=0}\otimes\mu,\qquad
 2\pi\lim_{r\downarrow0}\int\psi(z) r(J U_\rho-J' U)(r,z)\,dz
                 =\langle\mu,\psi\rangle,                           \tag{I2}
\]
where $J=J_0$ is the regular cylindrical Bessel solution with $J(0)=1$ and $\psi\in C_c^\infty(a,b)$. Pairings with tests are bilinear.

## proof
The interior estimate in a ball of radius $r/4$ centered at $(r,0,z)$ controls the field and r times its gradient in the half ball by $C r^{-3/p}$ times the ball norm, since the rescaled equation has bounded zeroth order coefficient. Cover I by intervals of length at most $r/8$ centered at regularly spaced points, using $O(1/r)$ balls with bounded overlap in a fixed compact subcylinder. Integrating and summing by discrete Hölder supplies the factor $r (1/r)^{1-1/p}$, proving (I1).

The distribution on the left of (I2) is axial and supported on the axis. Average each test over transverse rotations, then subtract its axis value times a fixed radial cutoff equal to one near zero. The remainder is $O(\rho^2)$ with first derivatives $O(\rho)$ and bounded second derivatives. Multiply it by a radial cutoff equal to one near the axis and supported in $\rho<2s$ with derivatives bounded by $C s^{-j}$ through order two. This does not change its pairing with the supported distribution. After applying $\Delta_3+1$ to this product the result is bounded uniformly and supported in the shrinking tube. Local $L^1$ of U makes the pairing tend to zero. Thus only the axial value matters and applying the distribution to axial tests with the fixed cutoff defines $\mu$, with no measure assumption.

Now use $\phi=\chi(\rho)J(\rho)\psi(z)$ with compact support and $\chi=1$ near zero. In the integral of $U(\Delta_3+1)\phi$ the part with $\rho<r$ tends to zero. On the remainder Green's formula has inner normal $-e_\rho$, so $U\partial_\nu\phi-\phi\partial_\nu U= (JU_\rho-J'U)\psi$ there. Angular integration supplies $2\pi r$. This proves (I2).

# Lemma 2. One fixed flux and a finite list of tests

## statement
Let U be as in Lemma 1 and nonzero on the connected punctured cylinder (not identically zero). Use
\[
 h_0(\rho)=J(\rho)\int_\rho^\eta\frac{ds}{sJ(s)^2},\qquad
 h_1=h_0+J
\]
near zero, with fixed small $\eta>0$. Extend each as a positive radial function away from zero, constant at large radius, with $h\ge c_h>0$ and $0\le(\Delta_3+1)h\le C_h$ for $\rho>0$. Given any fixed positive integer N, there are a compact interval $I\Subset(a,b)$, a sequence $r_j\downarrow0$, a single such h, a fixed unit c and N fixed nonnegative smooth compactly supported tests in the interior of I with pairwise separated supports, such that for some $\delta>0$
\[
 \int\psi_i\lambda(r_j,z)dz\ge 2\delta,\quad
 \lambda(r,z)=r(h\partial_\rho v-h'v)(r,z),\quad v=\Re(cU).
\]
Writing $L=1+\log(1/r)$, $M=1+\sup_I|v/h|$, $P=1+\int_I|\lambda|$ at r, the estimates
\[
 M\le C(1+r^{-3/p}/L),\qquad P\le C(1+L r^{-2/p})
\]
hold. For $3/p<\tau<2-2/p$ and $T=r^{-\tau}$,
\[
             M/T\to0,\quad PT r^2 L^2\to0,\quad
             (P+M)/(TL)\to0 .                                     \tag{I3}
\]

## proof
The radial equation follows by reduction of order and $J=1+O(\rho^2)$, $J'=O(\rho)$ give $h=\log(1/\rho)+O(1)$, $\rho h'\to-1$. To flatten on a small annulus of strict decrease, compose with a smooth convex regularization of the maximum of the identity and a positive constant between the two endpoint values. For example convolve the scalar maximum with a small even nonnegative mollifier. It is constant below and identical above the transition, and $\chi(u)-u\chi'(u)\ge0$ on the positive transition by convexity and the upper endpoint. Thus $(\Delta_3+1)\chi(h)=\chi''(h)|\nabla h|^2+\chi(h)-h\chi'(h)\ge0$. Continue by the constant. The equality $h_1-h_0=J$ is needed only near zero.

If $\mu$ is zero on any open subinterval, U extends there by interior elliptic regularity as a real-analytic complex Helmholtz solution. The power series $\sum a_j(z)\rho^{2j}$ has $4(j+1)^2a_{j+1}=-(\partial_z^2+1)a_j$. Vanishing on an entire open axis interval would force local and then global vanishing. Take a smaller closed interval with a strictly positive real projection on the axis. The corresponding flux for $h_0$ tends uniformly to this projection by the asymptotics. Any N positive-mass separated bumps there work. This is the regular case of R2470.

Otherwise fix an interior compact interval I of positive length. In each of $8N$ disjoint open intervals with disjoint closures inside its interior choose a nonnegative smooth bump with nonzero $\mu$ pairing. This is possible since nonnegative tests span the real test space locally by adding a sufficiently large plateau, and real tests span the complex space over $\mathbb C$. For each bump the difference of the two **complex** flux integrals for $h_1,h_0$ tends to $\langle\mu,\psi\rangle/(2\pi)$ by (I2). For all small r it has magnitude bounded below uniformly on this finite list. Therefore at least one of the two individual integrals has magnitude at least half that bound. One of $c=1,-1,i,-i$ makes its real projection at least that magnitude divided by $\sqrt2$. There are eight joint choices, so N tests work for one choice. On a subsequence of radii fix both the choice and the sublist, preserving a positive margin. This reasoning does not take limits of either individual flux integral in the singular case.

The bounds on M and P follow from (I1) and the radial asymptotics. The interval for $\tau$ is nonempty exactly when $p>5/2$. Positive powers $r^{\tau-3/p}$, $r^{2-2/p-\tau}$ and $r^{\tau-2/p}$ beat the fixed logarithms in (I3). For example $p=8/3$ allows $\tau=19/16$. The open-interval argument alone gives no endpoint assertion.

# Theorem. Excluding integrable singular limits and arbitrary finite measure sources

## statement
In three dimensions at $k=1$ take smooth bounded connected open materials $\bar A_n\subset B_n$ with connected exteriors, compact connected embedded one-sided complete walls, both rotational about the z-axis, contained in a fixed ball. Assume their Dirichlet totals for the sole plane $p_{\rm in}=e^{iz}$ with outgoing corrections have the same full complex far field within each pair. In a fixed open cylinder $0\le\rho<r_0,\ a<z<b$ assume $\bar B_n$ lies there only in $\rho\le\epsilon_n\to0$ and has a meridian crossing from a to b at positive radii $\le\epsilon_n$ staying in the closed height interval. Assume the common exterior totals converge smoothly locally on the punctured cylinder to a nonzero solution U. Use the signed flux implication below as an explicit input. Then on **no** nonempty open subinterval can U be locally $L^p$ across the axis in three-dimensional volume for any $p>5/2$. In particular its local representation there as the Helmholtz single layer of a locally finite complex axial measure plus a regular solution is impossible. No condition on shell multiplicities or real rank is needed.

## proof
We specify the input in full to separate the analytic limit argument from the first-return proof. For a fixed enclosing sphere with uniformly bounded totals, each fixed admissible h of Lemma 2 and any fixed compact height interval I, the signed flux theorem (F3) gives the following implication. There is a finite required number of tests depending only on the enclosing ball and h, independent of the length of I. For segments at $\rho=r\downarrow0$ in $G_B$ and positive-radius crossings in $\bar B$ to their left over I, conditions (I3) for real projections of the actual inner total and a uniform positive lower bound for the integrals of its flux against that many fixed separated nonnegative interior tests preclude a match sequence. In the notation of that theorem the number can be taken to be
\[
 H_0(m-1)+1,\quad m=\lfloor8V_S\rfloor+4,\quad
 H_0=\max(1,\lfloor V_S(1+2C_h/c_h)^{3/2}\rfloor),\quad V_S=4\pi S^3/3.
\]
The outer sphere estimate is the frozen R2467 part 1, using a sphere strictly enclosing both housing and cylinder.

If the claimed local integrability holds, restrict to a smaller cylinder with that property and apply Lemmas 1 and 2, taking the larger of the two required numbers. For $p=\infty$ first lower to a finite exponent. For each fixed selected $r_j$ choose $n_j>n_{j-1}$ large enough that $\epsilon_{n_j}<r_j$ and on the entire corresponding compact segment the total and first derivatives approximate the limiting data. Require both flux and quotient errors uniformly below $1/j$ there, possible because for this fixed radius the coefficients are finite. Thus M and P increase by at most $O(1/j)$ and the chosen test integrals are eventually at least $\delta$. Use $T=r_j^{-\tau}$. No limit is taken on uncontrolled moving segments. The crossing gives the required crossing on any shorter interval by taking the first hit of its upper end and the last preceding hit of its lower end. The free segment is in the own connected exterior of B and the totals agree there by Rellich and continuation. This contradicts the indicated flux implication.

For a measure source, after localization to a slightly larger compact piece the kernel $e^{i|x-y|}/(4\pi|x-y|)$ has uniformly bounded local three-dimensional $L^p$ norms for $1\le p<3$, by radial integration. Minkowski's inequality for the total variation measure gives the same finiteness for the layer, including signed, atomic and singular continuous measures. If the representation is given as a distributional source on the axis for an extension of U, subtract the appropriately signed localized fundamental solution potential (the kernel has negative unit source). The difference has zero distributional Helmholtz source in a smaller neighborhood and is regular by elliptic regularity. This justifies the regular remainder in that formulation. Taking $5/2<p<3$ yields the contradiction. No measure property of the general distribution in Lemma 1 is inferred.


Use AGENTS.md to verify the above proof for the statement.