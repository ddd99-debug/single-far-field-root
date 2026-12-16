# NDT44-07. Summable depth cost on the full finite nonlattice transition

In the actual finite chain setting of NCY43-18 and NDT44-04, let $W$ be the running real width of either endpoint pole, including zero, and $b_m$ the running negative log depth at the *last* low slot. On the nonlattice event,
\[
                 \int^\infty \frac{b_m(W)}{W}\,d\log W<\infty
                       \qquad\text{almost surely}.                 \tag{1}
\]
For the convention at a flat interval of running width, use first passage of the width under consideration. This strengthens the little-oh conclusion of NCY43-18 §3. It needs no rate for the confidence in a terminal event, no comparison between the low depths, and no meromorphic velocity bound. The reason a summable test is available is that at genuine chart losses with *both* high moduli small the signed exponential itself is inexpensive.

## 1. Consecutive races

Work on the common positive part of the pole transforms as in N297 and NCY43-11. Set $S_j=M^j$, with fixed $M\ge16$, and let $T_j$ be first passage of
\[
                        \max(|\Re A|,|\Re C|)=S_j .
\]
Choose ordinary restarts with fixed charts for the two high roots (above a fixed large outer radius), low arguments in separated successive physical disks, and buffered opposite tests. A terminal chart loss is allowed, including earlier death. The following are almost sure on the common nonlattice event for all sufficiently late $j$. Write $B_j=b_m(T_j)$.

* Both moduli up to $T_j$ are at most $S_j^{1+o(1)}$ by the strip estimate separately on each pole transform. Also $B_j/\log S_j\to\infty$, by N321 applied at the high passage and the log-height ratio one of NCY43-08, and $B_j/S_j\to0$ by NCY43-18. For the latter use its width version: the two endpoint prefix real bounds follow as in NDT44-02 §1 with the finite low memories transferred through all the intervening slots as in NCY43-18 §1. One may also run NCY43-18 directly with the joint real maximum as width, since both tag real parts on this prefix are bounded by $S_j$ by definition.
* Write $h=k/2$, $\tau=(-1)^{m-1}$, and
\[
         F_\pm=(A-a)\exp\{\pm k(A+a-C-c)\}-\tau(C-c).
\]
At $T_{j+1}$ the winning sign $\sigma$ is shared, with each signed real position in $[S_{j+1}-K\log S_{j+1},S_{j+1}]$, and
\[
       \log |F_\sigma|\le -c_* B_j,\qquad
       \log |F_{-\sigma}|\le K\log S_{j+1}.                          \tag{2}
\]
Here and below fix the constants by countable localization, taking $c_*>0$ sufficiently small. On the nonlattice event and a fixed positive separation from the lattice, $|F_{-\sigma}|$ is also bounded below by a fixed positive number eventually. Indeed if both $F$ values tended to zero on a subsequence, multiplication gives $(A-a)^2-(C-c)^2=o(|C-c|)+o(1)$. The two moduli are comparable then, and $A-a=-(C-c)+o(1)$ is impossible by the real positions. Thus $A-a=C-c+o(1)$ and $e^{2k(a-c)}=\tau+o(1)$, contrary to the separation.

For clarity about (2), use the argument of NCY43-18 §1 with variable exponential accuracy $c_*B_j$ instead of $c_*S_j$. Up to $T_j$ the signed anchor, exterior derivative and low memory prices on the enlarged test annulus of outer radius $3 S_{j+1}^{1+\varepsilon}$ have logs at most $hS_j+o(S_j)$, with a sufficiently small fixed $\varepsilon>0$. This is the two separate low cutoffs of NDT44-02 §1: up to each own cutoff at a sufficiently large fixed multiple of $\log S_j$, the input's high moduli are $S_j^{o(1)}$ by N321, and after it apply the stopped exterior estimate with budget $h S_j$, using the true pole over that same low input. All low memories have that cost by the bounded linear propagation along a finite chain. The remaining drift and square root of clock of every low argument from $T_j$ are eventually at most $e^{-B_j/2}$ by expansion and the common-law localizations of NCY43-18. Up to $T_{j+1}$ use budget $h S_{j+1}$ and caps $e^{hS_{j+1}-B_j/8}$ for the derivative and memory prices. Initial costs fit these caps with exponential margin because $B_j=o(S_j)$. The stopped square estimates of NCY43-18 §1 give error probabilities bounded by a fixed polynomial in $S_{j+1}$ times $e^{-c B_j}$, since the true pole expression of either sign costs only a polynomial times $e^{h S_{j+1}}$ in the stated annulus. For an explicit summation restrict first to $K_0\log S_j\le B_j\le\epsilon_0 S_j$, with $K_0$ sufficiently large and $\epsilon_0$ sufficiently small, and round $B_j$ down to integers. These bounds eventually hold and the errors are summable even allowing a further polynomial factor. The sine logarithms $O(S_{j+1}^{(1+\varepsilon)/2})$ and all polynomial factors are absorbed as in NCY43-18. Transfer to the fixed anchors, along the actual chain and back to the high tests gives (2). This uses both true plane terms and the actual weighted signs, not a test with auxiliary data. There is no individual derivative estimate over a ramified intermediate low slot.

## 2. Conditional losses on disjoint passage intervals

Use as reference the $G$ transform with $G=g(A)+g(C)$, as in NCY43-11. Stop the trial beginning at $T_j$ upon reaching $T_{j+1}$, on chart loss, or upon reaching either radial upper bound $S_{j+1}^{1+\varepsilon}$. The observable success event consists of reaching that next passage before the other cutoffs with the two real positions and both upper bounds in (2). Let $\delta_j$ be the conditional probability under this transform at $T_j$ of failure of the trial.

On the nonlattice event under consideration,
\[
                           \sum_j\delta_j<\infty .                   \tag{3}
\]
Indeed each fixed choice of eventual chart and constants can be handled separately. The trial failure indicator is measurable at the next passage (or earlier loss), and is eventually zero there by §1. Use a cemetery value and make each trial identically successful if it cannot start, ignoring the finitely many such indices on surviving tails. The conditional Borel–Cantelli implication gives (3) on the event, since the trials occupy successive disjoint intervals. Explicitly the partial sums of failure indicators minus their conditional probabilities have martingale differences of conditional second moment at most $\delta_j$. Dividing the differences by $1+\sum_{i\le j}\delta_i$ makes the sum square convergent by comparison with $\int_0^\infty(1+x)^{-2}dx$. On divergence of the denominators, summation by parts forces infinitely many failures. All statements transfer to the common tilted part by domination. The argument uses no summability of prediction errors for the *whole* terminal event itself.

## 3. Ordinary sampling

Take $\varepsilon<1/10$. Starting at a late successful first passage $T_j$ on the selected event, the reference density at ordinary stopped endpoints is $G_{\rm stop}/G_{\rm start}$. At an earlier lifetime in the trial this assertion holds by compact exhaustion: $G$ is bounded up to the given radial cutoff, and the bounded stopped physical projections have finite limits almost surely. The high level $G_{\rm start}$ is between $2\log S_j-O(1)$ and $2(1+\varepsilon)\log S_j+O(1)$ by §1. Thus the density on all trial stops is at most $1+\varepsilon+o(1)$. The ordinary success probability is at least $(1-\delta_j)/(1+\varepsilon+o(1))>0.85$ for large $j$. On failures with at least one high modulus above $S_{j+1}^{1/2}$ the density is bounded below by a fixed positive constant, so their ordinary probability is at most $K'\delta_j$. On all *other* failures
\[
                         \log^+ |F_\pm|\le K' S_{j+1}^{1/2}.        \tag{4}
\]
This last estimate applies however small the stopped density is. At arbitrary stops the corresponding upper bound is $K' S_{j+1}$, since the real parts are bounded by the next real race and the moduli by the radial cutoff.

In ordinary law each sign wins on a successful event of probability at least $1/4$ eventually. Indeed $\Re A$ is a bounded stopped martingale on this trial. Its initial modulus is at most $S_j$, and its terminal signed value on each successful sign agrees with $\pm S_{j+1}$ within $O(\log S_{j+1})$. The failure contributes at most $0.15S_{j+1}$ in absolute expectation. This and $M\ge16$ give the stated bound on both probabilities.

Choose the sign $\sigma'$ opposite to the winner at $T_j$, so $\log|F_{\sigma'}(T_j)|$ is bounded below. Ordinary subharmonic sampling with (2),(4) gives
\[
           -K''\le -\tfrac14 c_* B_j
             +K''\big(\log S_{j+1}+S_{j+1}\delta_j+S_{j+1}^{1/2}\big).
\]
One may first truncate the log below and let the truncation tend to infinity; all upper bounds are finite. Thus $\sum B_j/S_j<\infty$ by (3) and the geometric scales. For the joint real maximum (1) follows by monotonicity between successive passages. At each late passage the real widths of both tags separately are also between $S_j-O(\log S_j)$ and $2S_j$, again by §1. These bounds and monotonicity at consecutive passages prove (1) for either individual real width as well.

This conclusion still permits $b_m$ to grow much faster than every power of $\log W$, for instance like $W/(\log W)^2$. It does not by itself rule out a diffuse reverse transition.