# NCY43-11. The opposite extreme for multiple direct poles

Keep $H_n,B_n$ of NCY43-10 and the same event of at least two pole labels above a single tilted low input. Then almost surely on that event
\[
                            B_n/e^n\longrightarrow0 .                \tag{1}
\]
Thus very small input depth need not be discarded as a bad inverse. When its negative logarithm is of the same order as the physical height one can test the two signs with the exponentials themselves. This argument is separate from NCY43-10.

## 1. Precision from the very small low clock

Fix $\eta>0$ and write $S=e^n$. On the contrary suppose $B_n\ge\eta S$ infinitely often. From $H_n$ consider the first unsigned race $\max_i|\Re q_i|=2S$, called $T_n$, and later the first unsigned race $\max_i|\Re q_i|=J S$, with $J>4$ fixed, called $U_n$. All labels here are the retained high labels of a common ordinary terminal chart, with $|q_i|>2T_0$ on the indicated final portion. We first restrict to a radial buffer $|q_i|\le C_0 S$ up to the race being tested, where $C_0>2J$ is fixed. All constants can be localized as before. The pole and low laws need not coincide. We first make almost-sure assertions on the common event.

At $H_n$ the two exterior derivative prices in the enlarged annulus $T_0<|q|<(C_0+3)S$ are at most $\exp((k/2)S+o(S))$ almost surely for all sufficiently large eligible $n$. Apply NCY43-05 up to the first low cutoff $t(x)=S^{-200}$. If that precedes $H_n$, use the stopped stochastic proof of NCY43-06 §3 with norm threshold $\exp((k/2)S+S^{1-\gamma/2})$, the corresponding initial norm bounded by NCY43-05 with $H=(k/2)S$. In the integrand the true root before $H_n$ gives at most $C\sqrt S\,e^{(k/2)S}$ as the signed primitive price. The square bound loses only a summable power of $S$ relative to the chosen threshold, using (4) there. A fixed annulus enlargement permits interior evaluation. Thus no randomness of a signed level or assertion of continuation on an inverse disk is needed here.

On the part $B_n\ge\eta S$, the Cayley estimate of NCY43-06 §3 gives remaining low martingale clock and drift variation each at most $\exp(-\eta S/3)$ eventually from $H_n$. This uses the actual near-monotonicity on the logarithmic scale in NCY43-10, or the first passage of $t=e^{-\eta S}$. Apply the same stopped estimate up to either of the unsigned races at level $L_*=2S$ or $J S$, using the larger signed budget $(k/2)L_*$ for both signs. Choosing a constant $c>0$ small in terms of $\eta,k$ gives, almost surely at all sufficiently large such contacts in the radial buffer,
\[
             \sup_{T_0\le |q|\le (C_0+1)S}|Z_{h,q}|
                    \le \exp((k/2)L_*-cS) ,\qquad h=\pm k/2.       \tag{2}
\]
For example use the Hilbert norm cutoff with $2c$ in place of $c$, $8c<\eta/3$ and $2c<k/4$. Polynomial factors from the norm and fixed buffers are harmless. The exponential square errors are summable. The initial, stopping and drift tests use the low law, whose path properties transfer by N297. Simultaneous estimates for countably many fixed choices of buffers and $J$ cause no problem.

Let $\sigma$ be the winning sign at either race. By (2), integration along exterior paths of length $O(S)$ shows that the values of $Z_{\sigma k/2}$ at the high roots differ by at most $O(e^{(k/2)L_*-cS/2})$. At the winning root the true primitive has modulus comparable to $\sqrt S e^{(k/2)L_*}$. All other roots therefore have signed real positions in $[L_*-O(1),L_*]$ by the plane and the $e^{O(\sqrt S)}$ sine bound. The roots are uniformly separated by a positive constant, by the small-distance ratio test of NCY43-09 using (2). At the contacts they are simple in the high variable. For a fixed pair $i\ne j$ put
\[
     F_\pm=(q_i-a)\exp\{\pm k(q_i-q_j)\}-(q_j-a).
\]
These are holomorphic on the actual labelled chart. Comparison of the two marked expressions for $Z$ and squaring gives
\[
                  |F_\sigma|\le e^{-c'S},\qquad
                  |F_{-\sigma}|\le C S                         \tag{3}
\]
for some fixed $c'>0$. At the earlier race at least one of the functions has modulus bounded **below** by a fixed positive constant: otherwise multiplying the two comparisons implies $(q_i-a)^2-(q_j-a)^2=o(S)$, whereas the modulus of the sum of the two factors $q_i-a,q_j-a$ is at least $c_1 S$ and the difference is bounded below. The bounds in (3) apply to every pair. The same $\sigma$ is forced for all labels.

## 2. Conditional control of the two races

We justify the use of ordinary harmonic comparison even though the assumed event itself is not an ordinary one. On the labelled lift use the reference transform
\[
                            G=\sum_{i=1}^l g(q_i).
\]
The common event law is absolutely continuous with respect to this law by N297 and linearity. The stopped path under $G$ has density $G_{\rm stop}/G_{\rm start}$ relative to ordinary path measure on compact prefixes, continued to interior stops by exhaustion. In particular at $H_n$, $G\ge n-O(1)$, and at any allowed position up to the specified radial buffer $G\le l(n+O_{C_0}(1))$. At each race with (3) and the common signed real location, $G=l(n+O_{C_0,J}(1))$.

We use the following elementary form of prediction. If a terminal law $\Lambda$ is finite and absolutely continuous with respect to the reference law, one can restrict to sets where its positive density is finite, and use exactly the events on which the limiting assertions under $\Lambda$ hold with all eventual cutoffs. More explicitly let $E$ be the set where the Radon–Nikodym derivative is positive, intersected with the desired event and its almost-sure assertions. The reference law restricted to $E$ and $\Lambda$ restricted there are equivalent. For an increasing union $E_b$ covering $E$ on which the assertions hold for all $n\ge b$, conditional expectations of $1_{E_b}$ at the successive interior times tending to lifetime converge to one on $E_b$ by martingale convergence. This follows as well along every subsequence of these times tending to lifetime, since the conditional process is a bounded martingale with the terminal indicator as limit. All defining path assertions are measurable in the increasing compact-prefix fields. In particular the conditional probability at $H_n$ of *all future observable conclusions on $E_b$* tends to one along paths in $E_b$. The property $B_n\ge\eta S$ is already known there. The argument applies also at $T_n$ on the paths where that contact is reached. Extend all stopped tests by a cemetery value if the chart terminates.

For any fixed tag the ordinary probability of reaching the radial buffer before the unsigned line pair, starting with $|q_i|\le S$ at $H_n$, tends uniformly to zero as $C_0\to\infty$. Starting with $|q_i|\le C_1 S$ at $T_n$ gives the same assertion for $U_n$ at fixed $C_1,J$. A quantitative bound $C\exp(-c_2(C_0-C_1)/J)$ follows by successive vertical displacements of order $J S$ in the strip $|\Re q|<J S$: at each step there is fixed positive probability of reaching the side first by Brownian scaling. An earlier killing does not contribute to the radial exit event. The union bound over tags and the upper density ratio for $G$ give the corresponding small bound under the reference law.

Consequently, on any positive-measure event with infinitely many eligible $H_n$, one can find arbitrarily large eligible initial races $T_n$ in a fixed buffer $C_1 S$ satisfying (3), separation and the lower bound in §1, **at which the conditional probability of all eventual tests remains arbitrarily high**. Here is a precise localization. Fix $C_1$ large so the reference radial loss from $H_n$ is below $1/10$. Next choose fixed $J\gg C_1$ and $C_0\gg J$ for the second race. Use $E_b$ as above with the estimates for those fixed buffers, on the event of infinitely many eligible indices. From any sufficiently confident eligible $H_n$ the conditional probability of $E_b$ is near one, hence the first contact before the radial cutoff has probability at least $4/5$ and satisfies the stated tests except on the complement of $E_b$. The conditional failure probability of $E_b$ at that contact can be made arbitrarily small at some such contact by the tower property, using the first contact stopped also at the cutoff or death. This is an existence argument on actual ordinary charts, not a claim of unconditional almost sure occurrence of every desired buffer.

## 3. Opposite signs at the earlier contact

Start ordinary motion at the selected $T_n$. Under $G$, with probability at least $1-\epsilon$, the second gate is reached in the $C_0 S$ buffer with (3) and the common signed real location. Here $\epsilon$ can be made as small as desired, first by the outer buffer and then by confidence at the selected contact. On these successful stops $G_{\rm stop}/G_{\rm start}=1+o(1)$. Hence ordinary probability is at least $1-2\epsilon$ there by change of measure. The successful tests may be enlarged to their observable parts at the second contact. This is the reason for first taking a race with all moduli comparable.

Each sign wins on an ordinary successful event of probability at least $1/4$ for large $J$ and small $\epsilon$. Indeed use any tagged real coordinate at $T_n$, append its ordinary Brownian continuation on earlier loss, and test its exit sign from $(-J S,J S)$. By the linear interval formula each sign has probability at least $(1-C_1/J)/2$. At a successful joint stop the tag is within $O(1)$ of the winning side, so the conditional probability of subsequently exiting on the opposite side is $O(1/(J S))$. This proves the claim.

Stop ordinary motion at the second race, or at exit of the permitted chart region or the radial buffer. Throughout this region
\[
                       \log|F_\pm|\le 2k J S +O_{C_0}(\log S).
\]
This bound is independent of the low depth. Subharmonic sampling of the two logarithms, truncated from below below $-2c'S$, now gives $\log |F_\pm(T_n)|\le -c'S/8$ for both signs by taking $\epsilon$ sufficiently small in terms of $c',J,k$. On successful exits of the corresponding sign use (3); on successful opposite exits use the $O(\log S)$ upper bound. The other exits cost at most the displayed global bound, also on exhaustion if the low input dies first. This contradicts the earlier lower bound. Thus infinitely many eligible indices have zero measure for every fixed $\eta>0$, proving (1).

The use of a fixed positive $\eta$ is material. If only $B_n/n\to\infty$ while $B_n/e^n\to0$, the exponential comparison may be much less accurate on the logarithmic scale than the worst cost of a failed continuation, and an unspecified probability tending to zero does not suffice.