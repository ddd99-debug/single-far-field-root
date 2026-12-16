# NOC35-02. The first height compactum in the exterior Green metric and the actual inverse counts

Use the setting, true incidence, tests and compacta of NOC35-01. Let
\[
 \beta_n=\Pr_\infty\{\text{there exists }|a|>1
                                  \text{ at first }K_n\text{ contact}\}.
\]
Thus $\beta_n=\alpha_n+O(n^{-c})$ by NFA28-gap. Put $g_n=g_{K_n}$ with zero extension on the compactum and $S=\{|\Im v|<2/k\}$. Write $G_S(v,0)=-\log|\tanh(\pi v/(4a_0))|$ in that strip, $a_0=2/k$, with zero extension on its complement. Throughout this note $n$ may run over **all sufficiently large levels**, except in the last count application which invokes the NIB29-inverse limit law.

## 1. A conditional estimate from any genuine large root

Fix any compact $Q\subset\mathbb C^*$. At every marked $(x,a)$ with $v=a/n\in Q$ and $g_n(x)\ge n^{-2}$,
\[
 \Pr_x\{\text{no mark of modulus }>1\text{ at }K_n\}
       \le \frac{G_S(v,0)+o_Q(1)}{\log n}.                             \tag{1}
\]
The little-oh in this bound is uniform. The estimate uses one chosen marked continuation and is an upper bound even when a different mark takes over. It does not assert an actual survival failure when the chosen mark returns to a low height.

Here are the starting and path bounds. All such $x$ tend uniformly to zero by R2243. Parameterize the exterior by $x=\Phi_n(z)$. At the starting point the two scattered profiles on both determinations obey
\[
       \log^+(|G_\sigma(t,x)|+|H_\sigma(t,x)|)
             \le n+C\sqrt{|t|}+C\log(e n|t|),\qquad |t|\ge1/4.       \tag{2}
\]
This is the radial argument of NIB29-inverse §1. Begin the path at $|z|=C_*\ell_n$ for a sufficiently large fixed $C_*$ so that all subsequent $x$ are in a small disk inside $1/100$ by N183, and the initial circle remains in a compact punctured annulus. The starting $x$ for (1) is on this side of that circle for all large $n$ by escape. The path length up to $|z|\le\exp(-n^{-2})$ is $O(1+\ell_n\log n)$ by the exterior distortion estimates. The log of the short test is bounded by $n$ throughout. Apply the double ordered propagator and integration from the short anchor as in NOC35-01 §1, on enlarged strips away from this small $x$ disk. This proves (2).

The same bound with enlarged constants holds with probability at least $1-O(n^{-2})$ along the motion from $x$ until $K_n$ whenever its current coordinate is in the small parameter disk. Indeed the stochastic frame estimate in NOC35-01 §1 now has the extra initial term (2) and only the level $n$ is needed. The expected occupation time used there is still $O(D_n)$ uniformly. For example stop the planar motion on $K_n$ or on exit of the unit disk, returning after such an exit to $|x|=1/3$ to restart. On each visit from this latter circle the probability of first hitting $K_n$ is at least $c/D_n$: optional stopping of $g_n$ gives this from the uniform positive difference between its minimum on the unit circle and its maximum on $|x|=1/3$. That difference tends to $\log 3$ by the exterior expansion. Mean duration of the disk portion is uniformly bounded by the unrestricted disk exit time, and the return portions give no occupation of the small disk. The geometric sum including the initial start gives the required bound. For a start on a compact radial entry circle the same reasoning applies. All these arguments concern the prescribed solution, without a general growth assumption on the unknown puncture.

Follow the chosen $a$ up to terminal contact, $|a|=1$ or $|a|=n^{3/2}$, whichever comes first. The lifting and planar time change hold by the same compact localization as N135. If the projection starts at a critical value, start the motion on the normalization and time change its nonconstant projection, as in N173. The law in the $x$ clock is ordinary Brownian. The actual cancellation against the growing plane and (2) show, except for the $O(n^{-2})$ probability above,
\[
                         |\Im(a/n)|<a_0+C_1 n^{-1/4}
\]
throughout this stopped path for a sufficiently large fixed $C_1$ with slack. When the low coordinate is outside the small disk the varying height is bounded by a fixed constant by R2243, which gives the same inequality. At the initial point this strip bound follows deterministically.

Write $b_n=a_0+C_1n^{-1/4}$ and $S_n=\{|\Im v|<b_n\}$. The probability of reaching $|a|=n^{3/2}$ before leaving this strip in normalized height is $O_Q(\exp(-c\sqrt n))$, by the harmonic barrier $\cosh(\pi\Re v/(4b_n))\cos(\pi\Im v/(4b_n))$ and the minimum of its positive cosine on the strip. The probability of hitting $|v|=1/n$ there before leaving is at most
\[
                 G_{S_n}(v,0)/(\log n-O(1)).
\]
Use the nonnegative strip Green function up to the small circle and the boundary, localizing on finite vertical sides and then exhausting. Its minimum on the small circle is $\log n+O(1)$ uniformly. A terminal blank requires one of these exits or the deleted exceptional path, since otherwise the chosen mark is present and larger than one. The extended Green functions of the strips converge uniformly on $Q$. This proves (1).

## 2. Actual angular density and the height compactum

The terminal high contact angles form a measurable set of normalized length $\beta_n$ in the disk parameter. At $z=\Phi_n^{-1}(x)$ the probability of that set under harmonic measure is bounded above by that of the centered arc of the same measure, by monotonicity of the Poisson kernel in angular separation. Its complement has probability at least
\[
       \frac2\pi\arctan\left(\tanh(g_n(x)/2)\cot(\pi\beta_n/2)\right).
\]
Here one integrates the Poisson kernel on the centered arc using the tangent half-angle substitution. Combining with (1) gives for $0<\beta_n<1$
\[
 \tanh(g_n(x)/2)
       \le \tan(\pi\beta_n/2)\,
                \tan\!\left(\frac{\pi(G_S(v,0)+o_Q(1))}{2\log n}\right).
                                                                         \tag{3}
\]
For $g_n(x)<n^{-2}$ keep that separate trivial bound. In particular on any levels $\beta_n\le1-\delta$ with fixed $\delta>0$,
\[
           g_n(x)\le
            \frac{\pi\tan(\pi\beta_n/2)}{\log n}
                       \big(G_S(a/n,0)+o_{Q,\delta}(1)\big).           \tag{4}
\]
The trivial $n^{-2}$ bound is absorbed since $\beta_n\log n\to\infty$. The main improvement over the unconditional $D_n/\log n$ bound of NIB29-inverse occurs precisely when a nonvanishing blank probability is being considered.

For any fixed $\gamma>0$ on these same levels this proves a deterministic inclusion of the **entire filled height compactum**:
\[
                    B_{\gamma n}\subset
        \left\{g_n\le C_{\delta,\gamma}\beta_n/\log n\right\}.          \tag{5}
\]
Indeed at each nonzero boundary point of $B_{\gamma n}$ there is an attaining height with $|a|=\gamma n$. At zero the Green value is zero, so the maximum principle inside the bounded compactum with $g_n$ extended subharmonically gives (5). No assumption that a maximizing branch is simple is needed.

There is a two-compactum capacity estimate. Let $D$ be the filled union of $B_{\gamma n}$ and $K_n$, and let $\operatorname{cap}$ refer to logarithmic capacity. Then
\[
 0\le\log\frac{\operatorname{cap}D}{\operatorname{cap}K_n}
                  \le C_{\delta,\gamma}\frac{\beta_n^2}{\log n}.       \tag{6}
\]
In fact the expression equals the harmonic-measure integral of $g_n$ over $\partial D$, by applying the mean property from infinity to $g_n-g_D$ and using the expansions at infinity. Its nonzero contribution requires reaching the height boundary no later than $K_n$. The upper bound argument in NOC35-01 §2 uses no selection of levels or upper restriction on $\gamma$ and gives probability at most $f_n/\log(\gamma n)=O(\beta_n)$. Apply (5). This estimate only compares the **union** with $K_n$, and does not compare $K_n$ from above by the smaller height compactum.

## 3. Consequence for the number of inverse marks

Now take levels on which the inverse limit of NIB29-inverse holds and $\beta_n\le1-\delta$. Work in a local square-root chart in $Y=a/n$ on a compact subdomain $Q\Subset S\setminus\{0\}$. Choose any continuous nonnegative inverse angle test bounded by one, including a choice of one radial mark in that chart. Denote its limiting angular expectation including the radial weight by $p$, as in NIB29-inverse. Let $N_n(Y)$ count inverse marked points over $nY$ in the exterior of $K_n$ where the test is positive, allowing infinity. Then in area measure on $Q$,
\[
 N_n(Y)\ \ge\
 \left(p-o_{\Pr}(1)\right)
                       \frac{\alpha_n\log n}{\pi\tan(\pi\beta_n/2)} .   \tag{7}
\]
The error interpretation is convergence to zero in area measure of the positive deficit after division by the displayed scale. Indeed the sum of the tested Green weights divided by $\alpha_n$ converges in local area $L^1$ to $pG_S(Y,0)$ by that inverse result. Divide by the pointwise maximum (4), using the strictly positive minimum of the strip Green function on $Q$. In particular the bound is of order at least $\log n$ for each of the two radial determinations on almost all of the tested area, with $p=1/2$ for each. It is a count of inverse low coordinates over a fixed scaled first height, not a statement of two high marks over a single low coordinate. If $\beta_n\to0$, the coefficient for a test of limiting weight $p$ becomes $2p/\pi^2$. The earlier unrestricted individual-weight bound alone gives a scale of order $f_n/D_n$, which can grow much more slowly.

The conditional estimate (1) is for the two true plane exponents and the full marked incidence. With additional incident components the strip estimate at intermediate points has not been justified. The new constraints leave open the possibility of many inverse points at extremely small Green depths near a sparse set of occupied contact angles.
