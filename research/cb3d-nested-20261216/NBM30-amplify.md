# NBM30. Amplification with one actual unit phase and common strip exit from zero

Use NBM30-common and $\mathcal E$ as there, adding to the starting requirements the N219 terminal data at $\rho_m$, in particular $D_m^*=\{|Y(\rho_m)|\le1\}$, the two near-maximal short tests and depths, and (1) there on the size of the event. The superscript distinguishes this event from the deterministic $D_m$ of N183. Set $v=\log m$. Take any
\[
               m v^{20}\le M\le 2m v^{20}
\]
for which N217 holds. Such choices exist by its dyadic deletion estimate. No N215 comparison at ratio $M/n$ is needed.

Conditioned on $\mathcal E$, with probability tending to one, the four-coordinate continuation reaches $\rho_M$ with $|A|,|C|>M^{1/2}$ all along. Moreover,
\[
 \sup_{\rho_m\le t\le\rho_M}\frac{|A(t)-C(t)|}M
       \ \longrightarrow0,\qquad
 \frac{[\Delta]_{\rho_M}-[\Delta]_{\rho_m}}{M^2}
       \ \longrightarrow0,\qquad \Delta=A-C,                         \tag{1}
\]
in conditional probability. Both normalized terminal values converge jointly to the **diagonal** strip exit law $(W,W)$ for $W\sim\omega_0^S$, $S=\{|\Im W|<2/k\}$. Conditional expectations of any fixed bounded continuous test of the terminal pair given the initial stopped history converge to the indicated constant in $L^1$ under that event.

On simultaneous selections with NDT28-area and NDT28-phase at $M$ and $\alpha_M=O(\alpha_m)$, the true unscaled phase is available at the $C$ end. At the joint stop put $x'=X_{\rho_M}$, $y'=Y_{\rho_M}$, $C'=C(\rho_M)$, $A'=A(\rho_M)$, and let $C_\sigma(b)=\sqrt{1-b}\,s_\sigma(1,b)$ be the short scattered anchor with the conventions of NDT28-phase. For the common sign $-\sigma\Im C'>0$,
\[
 \begin{split}
     \frac k2|\Im C'| &= M-\tfrac12\log|C'|+o_P(1),\\
 (C'-y')e^{\sigma ik(C'+y')-2M}
       &=e^{-2M} C_\sigma(y')^2+o_P(1)
         =-e^{-2M} C_\sigma(x')^2+o_P(1).                            \tag{2}
 \end{split}
\]
Here and in (1) errors are in the conditional law of $\mathcal E$. Thus the coefficient-one plane enters at the full unit phase, at one of the two actual ends. In particular the residual defect at the other end can be written, with the known branch-independent squares,
\[
 e^{-2M}\!\left((A'-x')e^{\sigma ik(A'+x')}-C_\sigma(x')^2\right).
\]
We have not shown that this has magnitude $o_P(1)$.

## 1. The larger scale and the separation

The initial bounds can be improved to
\[
                     |A|,|C|\le m v^{10}
\]
at $\rho_m$ with conditional probability tending to one. Indeed by the short tests the two individual $m$ projections are already in their final intervals. In §2 of N217 the whole-list band displacement bound actually holds on every connected time subinterval of band membership, by its stochastic-integral maximal inequality. Thus either of the two initially chosen high labels remains within $m^{0.94}$ of its initial value on its separate continuation to its own $m$ contact, outside power-small deletions. Its initial distance to the edges of that band is larger than this allowance. The unweighted terminal count beyond $m v^{10}/2$ is $O(v^{-9})$. To see this, use the same terminal reciprocal estimate as in §2 of N217 at radius $m v^{10}/4$: outside the belt $|\Im a|\le 4m/k$ the growing plane and the scattered propagation give an exponentially small Green trace since $\sqrt m v^5=o(m)$. The belt has angular fraction $O(v^{-10})$ and the Poisson bound there is $O(f_m)=O(v)$. Apply the circular mean formula with $1/\log 2$. The marginal comparisons of NBM30-common cost at most $O(v)$ for the $X$ law up to power errors and a constant for $Y$. Conditioning on $\mathcal E$ costs at most $O(v^2)$. Hence the tail is negligible.

Use also
\[
                       (-\log|x-y|)_+=o_P(v).                       \tag{3}
\]
Indeed in N215 (7) one may replace $1/2000$ by any fixed positive number, because the expected negative part controlled there is $o(\alpha)$. The loss of the factor $(\alpha/v)^{-1}$ under conditioning leaves $o(1)$ for each fixed choice. As $D_m=o(v)$, this proves (3).

At the new level $M$ the elemental comparison
\[
        Q=s_M+\log|Y-X|-g_M(X)-g_M(Y)\le s_M+\log(2\ell_M)=O(1)
\]
is subharmonic on the actual edge until the first new contact. Initially $g_M(X),g_M(Y)\le s_M+O(1)=o(v)$, and (3) makes the initial negative part $o_P(v)$. For example, on the initial histories where it is at most $\eta v$, apply the nonnegative supermartingale maximum estimate to $C-Q$ for a uniform upper bound $C$ of $Q$, using localization through its logarithmic pole. The chance of a drop by a fixed positive fraction of $v$ is at most $O(\eta)+o(1)$. Letting $\eta$ decrease proves
\[
   \inf_{\rho_m\le t\le\rho_M}|X(t)-Y(t)|\ge \ell_M M^{-1/2000}
\]
with probability tending to one. The same inference applies to any fixed positive exponent. Only the true initial separation bound was imported from N215.

## 2. Projection clocks and exit law

Repeat §1 of NBM30-common at level $M$ under the same marginal probability costs. For each outer height stop at the lines
\[
                    |\Im D|=(2/k)M+M^{0.6},
\]
the lower circle $M^{1/2}$, the outer circle $M^{1.03}$ or its own middle contact. The lines are excluded by the actual pathwise bound (3) there. The outer circle costs exponentially small probability by the strip estimate. The positive Green barrier of that strip has size $O(1+\log(M/m))=O(\log v)$ initially since $|D|\ge c m$. It is at least $\frac12\log M-O(1)$ on the lower circle. Hence both labels survive through their respective contacts with probability tending to one. The argument uses the enlarged lines only as stopped-path tests.

By R2243 the two middle vertices now stay small. The common low-edge propagation applies at $\rho_M$ as in NBM30-common, with the just-proved separation replacing N215 at the moving ratio. The good cell and radial path estimates are marginal power exclusions from the initial laws, hence unaffected by the stated conditioning. The two final-interval projections of N217 again give the two terminal banks with the same sign. The normalized imaginary difference of the extra-stopped path is uniformly bounded with terminal second moment tending to zero. The martingale argument of NBM30-common gives bracket and displacement control. Since the initial values satisfy $(|A|+|C|)/M=o_P(1)$, this proves (1).

For the exit distribution, each normalized projected height starts at $o_P(1)$, moves as an ordinary planar Brownian motion in its own clock, and apart from the exceptional stops reaches the actual joint stop at distance $o(1)$ from a bank, still inside the enlarged lines. Couple it to its exit of these enlarged strips by continuing independently from that point. By the half-plane exit kernel the probability of moving by more than a fixed $\epsilon$ before the nearest line is $O_\epsilon(\delta)$ if the remaining distance is at most $\delta$ in scaled coordinates. Equivalently use the harmonic measure of the semicircle of radius $\epsilon/2$ in a half disk centered at the nearest line point. This also bounds displacement before the first of the two lines. The earlier cutoffs have negligible probability. The augmented terminal datum is ordinary strip exit with known starting value, whose conditional law tends to $\omega^S_0$ by scaling and the disk Poisson kernel under $\tanh(\pi k W/8)$. Consequently the actual terminal datum has the same limit in the stated conditional test sense. Use tightness, uniform approximation on compacts and (1) to pass to the diagonal pair.

## 3. A restart that keeps the old loss factor

The earlier event $D_m^*$ matters for the following statement. Continue the **projected** $Y$ path from $\rho_m$ through its own $m$ contact to its $M$ contact, completing the marginal after the ultimate joint stop if necessary. Write $\zeta^Y_M$ for its terminal conformal angle. Even with a growing ratio $M/m$, we have
\[
  \left\|\mathbb P_*(D_m^*,\,\zeta^Y_M\in\cdot)
           -\mathbb P_*(D_m^*)\,d\theta/(2\pi)\right\|_{\rm TV}
                          \le C m^{-c_1}.                           \tag{4}
\]
Indeed the original event is measurable at $\rho_m$, before this projection's $m$ contact or at it. Formula (6) of N215 gives this law at its $m$ contact. The Markov kernel from that contact to the $M$ contact preserves the uniform angular laws by first hitting the larger compactum from the original rotational start. Total variation contracts under that kernel. The auxiliary completion in N215 can use this actual future projected path since its marginal conditional law is the same. No new choice of the old high is made.

Consequently an angular failure set of measure $o(\alpha_M)$ at $M$ costs $o(\alpha/v)$ intersected with $D_m^*$ if $\alpha_M=O(\alpha)$, and is negligible under $\mathcal E$. This includes the good high contacts of NDT28-phase and the path estimates needed close to the last contact. To make the latter precise, use the martingale maximal argument for the deleted terminal angles **from $\rho_m$ onward**, multiplying by the indicator of $D_m^*$ at that time and using (4). At $\rho_M$ the surviving label over $Y$ is known to be high at its individual contact; the opposite sign is suppressed by N217 and the large anchor is propagated along the actual low edge. Repeating the final short-test martingale and Rouché comparison in N215 §4 identifies this very label within $o_P(1)$ of the terminal value, since it continues in the high band throughout the final segment and the terminal label is unique. This gives (2).

The level hypotheses for this last assertion can be imposed during the joint selection, **before** a lower bound (1) of NBM30-common for $\mathcal E$ is sought. For example set $M=m(\log m)^{20}$ exactly. In the variable $v$ its logarithm is $v+20\log v$. This substitution preserves zero logarithmic density of the bad sets used in N213's selections because its derivative tends to 1 and the ratio to $v$ tends to 1. Also $\log f_{e^v}$ is increasing and $O(\log v)$ for large $v$. Its increment over this shift tends to zero outside sets of finite $dv/v$ measure for each positive error threshold. On $[V,2V]$ the unweighted integral of the increment is at most $C(\log V)^2$ by monotonicity and translation by $20\log(2V)$. Divide by $V$ and sum over dyadic $V$. Thus one can impose $f_M/f_m\to1$, whence $\alpha_M/\alpha_m\to1$. This selection need not be available on a given arbitrary sparse subsequence of overlap events, so it was explicitly included in the assertion.

For $X$ the analogous uniform restart on the lost event has not been established. An angular bad set of measure $\delta_M$ could cost as much as $O(v\delta_M/\alpha_m^2)$ after both reweightings by the available $X$ marginal comparison. The NDT28 measure estimate alone is too large for this step. More importantly, even two separate $o(1)$ high-anchor errors would leave the first radial logarithm in N203 unresolved without additional transport.
