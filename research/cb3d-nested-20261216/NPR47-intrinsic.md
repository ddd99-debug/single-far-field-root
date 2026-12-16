# NPR47-03. An intrinsic angular derivative envelope and the logarithmic cost of a true pressure pivot

Use the N371 finite collar. On almost every projected common-future path to a terminal angle consider a physical vertex $c=\psi(Y)$ with depth $S=-\log |Y|$, $N=\log(1/S)$. Write
\[
        D(N)=\sqrt{N\log\log(N+10)},\qquad
        E_\epsilon(N)=D(N)\log^{1+\epsilon}(N+10),\quad \epsilon>0.
\]
Suppose $c$ lies on a finite diagram joining two distinct marks, all of whose current low depths are $\le C S$ along the common terminal segment. These can be two marked prefixes of a common terminal vertex, with repetitions allowed as in N371. No shortest-path or no-earlier-loss hypothesis is imposed. Then the actual two-entry remote anchor $G$ at this projection obeys
\[
                             |G'(c)|\le \exp(C' D(N))                \tag{1}
\]
at every sufficiently late time on the path, where the prime is the intrinsic physical derivative. In particular this holds whenever there is a zero-reverse-price incoming directed joint path from a mark. Indeed the infinite inverse list of N371 applies for any given finite length of such paths, using the zero-price terminal test before the fresh-trial step there. Two of their initial marked germs differ by the bounded forward degree. By expansion all their depths are bounded by $S$.

Let $B$ be any nonzero scalar holomorphic germ on the actual finite simultaneous continuation, of the form
\[
              B=b+\ell G'(c)                                       \tag{2}
\]
where $b$ and the row $\ell$ are regular analytic state evaluations converging to finite limits. They may use all actual low and mark data. Then almost surely
\[
                      |B|\ge\exp(-C_\epsilon E_\epsilon(N))          \tag{3}
\]
at **all** late times. As usual use only countable actual choices of expressions and ordinary restarts. In contrast to a regular terminal pivot in N161, $B$ need not have a limit at all.

## 1. Estimates intrinsically at the projected point

Apply N347 on the marked diagram. The remaining clock of the input $G$ is at most a fixed multiple of the sum of the remaining physical clocks of all low vertices in that diagram. By (2) of NPR47-02 and eventual monotonicity of the small-depth majorant this is at most $S^2\exp(CD(N))$. Therefore the actual path satisfies
\[
       \sup_{\text{remaining path}}|G-G_{\rm current}|
                                 \le S\exp(C_1 D(N))                \tag{4}
\]
by Brownian time change and the modulus of continuity on bounded clock intervals, absorbing polynomial factors in $N$. The estimates are imposed simultaneously on the actual countable finite continuations. No surviving auxiliary lift on a deterministic test disk has been asserted.

We use the following fact solely for ordinary projected disk Brownian motion. On any path satisfying (4) on its final segment for an intrinsic holomorphic function $g(Y)$ on a fixed angular cap, its derivative satisfies $|g'(Y)|\le\exp(C_2D(N))$ along that segment, almost surely. To verify it, take countably many fixed constants $C_1$ and deterministic rational start times beyond which (4) holds while the path remains in the cap. If a large derivative greater than $\exp(C_2D(N))$ is present, with $C_2>C_1$, the Cauchy estimate on the concentric disk of radius $S/16$ forces a point with $|g-g(Y)|>2S\exp(C_1D(N))$ inside that disk, for all sufficiently small $S$. A component of this strict superlevel must reach the boundary of the disk of radius $S/4$ by the maximum principle. The chance from the center to hit that superlevel before leaving the disk is bounded below independently of $S$, by the usual planar annular crossing estimate as in N345. The test disks lie strictly inside the unit disk and the prescribed cap on all sufficiently late defects.

Here is a way to formalize the use of this chance with the pathwise premise. Let $A$ be the event of (4) with the fixed constant for the whole indicated final portion, requiring the cap after the prescribed start. The conditional probability martingale of $A$ tends to one on $A$ as the projected clock tends to disk exit (the Brownian filtration is continuous and the stopped path determines $A$). At every rational time on the event of a large derivative as above, this conditional probability is at most $1-c_0$ by the crossing estimate and the ordinary future Markov property. Continuity detects any strict violations on late intervals by rational times, a contradiction. Apply this separately to the components and a countable cap basis. This is a null-set implication for the reference disk law invariant under shortening. Therefore by N361 it holds on all projected paths in question even when the lift would have died earlier on a new trial. Use $g(Y)=G(\psi(Y))$. The derivative lower bound $|\psi'(Y)|\ge e^{-C D(N)}$ from the argument for (2) of NPR47-02 proves (1).

## 2. A one-sided logarithmic maximum estimate

On an actual ordinary simultaneous continuation a nonzero $B$ in (2) is holomorphic even when the underlying coordinate ratios ramify: $G'$ is a derivative of a single-variable ordinary function, pulled back without division by a moving derivative. Its zeros on a nonidentical branch are polar. Thus $\log|B|$ is a real continuous local martingale along the actual motion, up to the chart stops. Its positive part is bounded on the eventual segment by $C D(N)$ by (1). The claimed lower bound is a pathwise almost-sure implication of this positive bound and does not require a terminal regular pivot.

For details restart on ordinary charts at rational times after which the upper envelope holds with a fixed constant. Localize the starting value in a fixed bounded interval. For the dyadic $N$ range $2^j\le N\le 2^{j+1}$ stop first at $N=2^{j+2}$ or a chart/lifetime stop, and consider hitting the lower value $-C' D(2^{j+2})(j+1)^{1+\epsilon}$ before an upper value $2C D(2^{j+2})$. The probability of this is at most $C''/(j+1)^{1+\epsilon}$ by bounded two-level stopping of the real local martingale; localize before all lifetimes and take increasing unions if needed. On the designated tail the upper stop cannot occur. Moreover a visit to the dyadic range after the first hit of $2^{j+2}$ is impossible eventually by the remaining disk displacement bound in N365 (1), or by the corresponding first-hit argument in NPR47-02. Summability proves (3) at all late times. Apply the countable chart and null transfer convention of N361 and NBS46-5. Here the martingale is taken on the actual finite normalized germ at ordinary restarts. It is not analytically extended past any true loss.

## 3. A clock consequence

Suppose a finite set of earlier physical low positions $a_j$ has depths at most $C r$ for $r\le S$ and that the actual differential identity
\[
                       B\,dc=\sum b_j\,da_j                          \tag{5}
\]
holds with bounded coefficients. Then
\[
          \log(S/r)\ \le\ C_\epsilon E_\epsilon(N)                   \tag{6}
\]
at every sufficiently late time. To see this use the interval from the current time until the $Y$ depth leaves $(S/2,2S)$. In the $Y$ disk clock its duration is at least $S^2$ divided by a fixed power of $N$ eventually, by the Brownian modulus applied to a necessary displacement comparable to $S$. Hence its $c$ clock is at least $S^2e^{-C D(N)}$ by the derivative lower bound throughout. The squared norm in (5) integrated over this interval and (2) of NPR47-02 now give
\[
   S^2 e^{-C_\epsilon E_\epsilon(N)}
          \le \int |B|^2\,d\langle c\rangle
          \le C r^2 e^{C D(\log(1/r))}.
\]
The right side uses the **entire remaining clocks** from the start of the interval, without assuming that $r$ is monotone. The bracket convention can use the sum of the two real brackets for a complex coordinate. Writing $h=\log(S/r)$, the inequality implies $h\le C_\epsilon E_\epsilon(N)+C D(N+h)$, whence first $h=o(N)$ and then (6) by sublinearity. All estimates concern the actual path, so they permit genuine earlier deaths on other trials.
