# N396. The entire singular part at a marked input comes from actual shorter returns

Use N392 in the genuine finite expanding alternative with nondegenerate one-sheet omitted continuum inside the signed material. Fix a typical marked input with its true ordinary opposite. Take any fixed forward word of low vertices through position $j$ on this input. Use angular log coordinates $u=w_0,w_i$ centered at the observed tips, with positive imaginary parts. There are a bounded nonnegative measurable function $h_j$ on a fixed small real interval $(-a,a)$ and a holomorphic function
\[
              J_j(u)=\frac1\pi\int_{-a}^a h_j(t)
                          \left(\frac1{t-u}-\frac1t\right)dt
\]
such that $w_j-J_j$ has **real angular jets of all orders** on the very deep truncated caps of N392. In particular the constant coefficient is zero. The integral at $1/t$ is absolute. More explicitly at $r=e^{-n}$ one has
\[
 \begin{split}
   &\int_{-r}^r h_j(t)dt\ \le r^{2-o(1)},\\
   &\frac{\Im w_j(ir)}r=
      c_j+\frac1\pi\int_{-a}^a\frac{h_j(t)}{t^2+r^2}\,dt+O(r),
                       \qquad c_j\in\mathbb R .                   \tag{1}
 \end{split}
\]
The coefficient $c_j$ need not be positive. The actual limiting ratio $s_j/s_0$ is infinite exactly when
\[
                  \int_{-a}^a\frac{h_j(t)}{t^2}\,dt=\infty .       \tag{2}
\]
When the ratio is finite it equals $c_j$ plus this integral divided by $\pi$.

The payment $h_j$ can be taken only from genuine measured earlier marked returns. It is the height at slot $j$ at a nearby terminal input, if the original mark persists in its buffer and the selected word first acquires an ordinary output at slot $l\le j$. Thus slot $l-1$ is **marked there**, the actual marked distance along the word is $l-1\ge m$, and further selected positions through $j$ are ordinary. All earlier low positions through $l-1$ still die at that input. If there is no such event, set $h_j=0$. In particular at the first possible failure $j=m+1$, the entire divergence would be due to ordinary returns of exactly distance $m$, with the actual surviving opposite as height, no descendants included. Here $m$ is the shortest positive directed marked return, not a pressure contact order.

## 1. Defining a single boundary function

Work with small fixed disjoint output neighborhoods for the full sibling lists at each input of this word, including the initial ordinary mark. They may first be chosen from countable coordinate bases about the observed limiting positions. At low vertices use small half-collars, at ordinary outputs use compact interior neighborhoods away from the pole. Require existence of the selected full lists with one member in each of these neighborhoods and with all prescribed low labels still in the small collar (they may now be interior). When a position is ordinary, later choices refer simply to the actual polynomial of all active roots there. Require the initial mark in its ordinary neighborhood. Use the height of the selected last member, and zero if the tests fail.

Here are details of the a.e. interpretation. For a projected exit with a dying parent the complete list is the boundary list of the monic coefficients on the annulus of N392. The limits hold on the projected Brownian paths by the bounded harmonic boundary law. When a child is dying too, this rule applies to its own list, by the ordinary projected null comparison on every finite continued diagram of N361. Equivalently, along a disk path on the final segment one can continue all selected simple labels, stopping a word when an ordinary member occurs. The events saying each tested list exists on a final segment with specified limiting neighborhoods, and the limiting heights, are invariant under shortening. They are measurable by the same countable tests as in N382 §1. There is at most one tuple passing the tests on such a path: at the root this follows from the complete separated list, then apply the same assertion at its chosen child, or evaluate the interior polynomial there if that child survives. This also gives the angle-only interpretation by the projected tail law of N361. There is no use of an angular inverse in the presence of a diffuse opposite list. Imposing this simultaneously on a countable choice of buffers permits selection at the observed germ. Restrict to a small fixed input interval and use zero elsewhere on the real line. A result of the tests with positive height has a first ordinary label as claimed, by expansion of heights. The simultaneous labels at the preceding dying vertices are genuine terminal edges. The initial mark persists, so ordinary uniqueness and minimality give $l-1\ge m$ as in N394. Null assertions can equally be imposed by requiring the genuine lifts in the tests.

## 2. Recovering the imaginary part

In the simultaneous trial of N392 start at first input hit of height $r$. Use the smaller input side $r^{.92}$. At a true death before this side and the exceptional stops, every limiting list is in its chosen buffers by N388 and the initial mark persists. All positions in the tree through the fixed depth have bounded heights up to the stops. Thus the terminal height at $j$ is precisely $h_j$ evaluated at the terminal input, including when an earlier low label survives. The exceptional probability is at most $\exp(-\exp(n^\gamma))$ for some $\gamma>0$. Use bounded buffer stops throughout, and complete the projected input in the upper half-plane to compare with Poisson extension, without requiring the lifted trial to continue.

Write $P h_j$ for the upper half-plane Poisson extension. On the N392 cap set
\[
                     H=\Im w_j-P h_j .
\]
It is bounded harmonic. On a bottom line at depth $2\epsilon_n$ as in N394 one has
\[
      \int_{-12r}^{12r}|H(t+2i\epsilon_n)|\,dt
                      \le \exp(-\exp(n^{\gamma'}))                  \tag{3}
\]
with a smaller exponent. Indeed run to that line in the N394 rectangle. The hit density on this segment is at least $c/(r n^8)$. Up to these hits the chart agrees with the actual continuation. One can discard earlier exceptional stops, paying their probability times a fixed constant. At each remaining hit compare the two conditional terminal expectations: the bounded stopped harmonic height in the continued trial, and $h_j$ at the exit of the completed projected input. The conditional absolute difference is at most a constant times the conditional probability of exceptional stops plus $C\epsilon_n r^{-.92}$ for reaching the input side. This side estimate uses the start on the segment. Integrate using the strong Markov property, absorbing all exceptional histories by their original probabilities. This proves (3) with absolute value, without taking a signed cancellation of bad lifts. The same estimate holds with any fixed enlargement of the segment.

## 3. Real jets and the singular integral

First use the unregularized Cauchy integral with kernel $1/(t-u)$ for $J_j$. Its imaginary part is $P h_j$. Apply the odd reflection and overlapping disk comparison of N394 §2 to (3). Positivity of $H$ is unnecessary there: the harmonic difference from the zero-base solution is dominated by the half-plane integral of the **absolute** bottom data. The real part of the integral at $ir$ is at worst $O(1+n)$, so the real constants for the holomorphic approximants anchored there have this same bound before comparison. The polynomial bound suffices for three circles. Specifically the reflected approximants at consecutive scales have errors $\le\exp(-\exp(n^b))$ on a disk of radius $r/10$ about $ir/2$ for a reduced exponent $b>0$. The difference has the same type of estimate on $|u|\le r/4$ by three circles. Cauchy and summation give bounded derivatives of every fixed order on smaller disks, including convergence of the constants. Exactly as in N394 §2 this gives real Taylor expansions through every fixed order with differentiated estimates on $|u|\le 4r$ above a bottom of the form $\exp(-\exp(n^{b'}))$, $0<b'<b$ sufficiently small. Use a fixed number of larger scales for constant enlargements. This proves the second estimate of (1) even before the harmless real subtraction in the integral.

At the actual first hit $u_n$ of height $r$, $|\Re u_n|\le C r n^4$, and $\Im w_j(u_n)\le r^{1-o(1)}$ by NPR47-07 along the finitely many steps. The Poisson kernel at $u_n$ on $[-r,r]$ is bounded below by $c/(r n^8)$, and the regular residual has imaginary part $O(r)$ there at $u_n$ by the same estimates at slightly larger scales. This proves the first bound of (1). Dyadic summation proves the absolute integrability of $h_j/|t|$ and gives $J_j(ir)\to0$ with the subtraction. Also $w_j(ir)\to0$ by N392. Thus the regular residual has constant term zero with the stated normalization.

At infinitely many first hits of a dyadic sequence of heights the horizontal error is at most the height, by N386 §1. At these nontangential points the Poisson kernel divided by the height is bounded above by $C/t^2$ and converges pointwise off zero to $1/(\pi t^2)$. Fatou or dominated convergence as appropriate, and the true existence of the price ratio limit on the observed path, prove (2) and the finite-ratio assertion. The same argument works after translating the log origin at the given angular tip.

This accounts for *all* the nonregular height at every fixed depth of the forward tree. In particular no hidden positive singular measure of the last projection can be used to explain a missing price here. It gives no bound yet on the inverse-square integral for actual shorter returns. The original two prescribed entries are needed in N386–392 and NPR47-07; a matching mixed illumination is not subject to those continuation estimates.
