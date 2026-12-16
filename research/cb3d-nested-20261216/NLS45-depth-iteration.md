# NLS45-05. Every downstream pole depth exceeds all powers of log height

Assume the actual finite expanding alternative of N297, N299, N321 and NCY43-17, with nonzero tilted charge. Take **any** nonlattice finite forward transition between pole-bearing low inputs on that law. At its last vertex with running negative log depth $d$ and either pole width $W$, necessarily
\[
              \frac{d}{(\log W)^p}\longrightarrow\infty
                         \quad\text{for every finite }p>0.           \tag{1}
\]
The convergence is along the actual terminal paths, without a prescribed family of high disks, trace regularity, or a finite inverse multiplicity assumption. This and the summability of NDT44-07 hold together. The proof uses an additive version of the linear differential gain and arbitrarily many successive pole-bearing inputs. It does not claim that any single such chain has bounded length.

## 1. An additive increase with positive conditional probability

First take the situation of NLS45-04, including its initial depth bound $b\le W^{K_0}$ and the independent gate schedule. We show that almost surely on the indicated part the differences
\[
                        b_{j+1}^*-b_j^*\ge\epsilon d_j^*             \tag{2}
\]
occur at a proportion bounded below on every sufficiently late block $N/2\le j\le N$. Constants may depend on the finite list and chart.

Use the $g(A)$ reference law and the actual common event dominated by it as in N297. Enlarge by the independent levels. Use countable ordinary restarts and fixed rational choices of all buffers in the list, including a separation of the chosen angular tuple as in NCY43-19. On the terminal nonlattice event the list and wider charts persist eventually. Fix constants for (1) of NLS45-04 and for the radial cutoffs $S_{j+1}^{1+\eta}$ with fixed small $\eta>0$. From late $T_j$ run an ordinary test up to $T_{j+1}$, chart loss, or the radial cutoff on any of the finitely many tags. Keep the high gaps to all other labels, annular and angle buffers of NCY43-19 on every retained path on this test. There is no actual loss in these restrictions eventually on the selected terminal event. Up to all these stops the general upper bound for each signed trace in the initial projection is
\[
                              u_\pm\le b+K' n,\qquad n=j\log M ,     \tag{3}
\]
by (3) of NCY43-19, using only the first-coordinate normalization, cluster buffers and the height bounds. Use fixed inner and outer buffers for this stopped upper estimate. The additive term does not involve the first depth. Holomorphic trace through intermediate ramification is needed here.

Consider the trial **without** the depth cutoff for now. With conditional probability tending to one under the reference law, the next contact is reached within the prescribed region and has the winning upper bound of NLS45-04. This prediction on the selected event is in the sense of NCY43-11 §2: restrict to terminal paths with positive likelihood and a deterministic late index for all these eventual statements; the conditional probability of this restricted event tends to one there. The future upper bound at the contact, using $d_j^*$ already known, is observable. At any successful next stop the density relative to ordinary motion is at most $1+\eta+o(1)$ by the height ratios at the real lines and the upper radial bound. Thus on late selected starts the ordinary probability of a completed contact with the upper estimate exceeds $0.85$ for small $\eta$. These facts remain true with the independent future level revealed in advance; equivalently work with the product path space and all levels in the initial sigma field. The corresponding ordinary law is still ordinary Brownian motion. The ordinary chance of the completed contact with winning sign $-\sigma_j$ and the stated upper estimate is at least $1/4$, by sampling the bounded real martingale $\Re A$ between $\pm L_{j+1}$, since $L_j/L_{j+1}\le2/M$.

Now impose also the first depth cutoff at $b=b_j^*+\epsilon d_j^*$ with $\epsilon=\alpha/16$, decreasing $\epsilon$ if needed. Here $\alpha$ is the first saving in (1) of NLS45-04. Let $q_j$ be its conditional ordinary probability before or at the other stops. If $q_j<1/8$, a set of conditional ordinary probability at least $1/8$ still attains the indicated opposite winning contact before the cutoff, with
\[
             u_{-\sigma_j}\le b_j^*+\epsilon d_j^*-\alpha d_j^* .
\]
All remaining stops are bounded by $b_j^*+\epsilon d_j^*+K'n$ in (3). The subharmonic upper test, starting at $u_{-\sigma_j}\ge b_j^*-K n$, gives
\[
                  -K n\le \epsilon d_j^*+K'n-\alpha d_j^*/8 ,
\]
impossible since $d_j^*/n\to\infty$. The sampling may use compact exhaustion, with the wider buffers for the uniform bound. The depth cutoff keeps the first projection in the interior at finite trials, and proper finite lists continue until a stated buffer is reached. Thus $q_j\ge1/8$ at all sufficiently late selected starts.

The chance in ordinary law to reach $|A|\le S_{j+1}^{1/2}$ from $T_j$ before the real race is $O(1/n)$ by the strip-to-disk logarithm estimate in NLS45-01 §2, valid with the bounded random factors in the levels. At every other depth cutoff the likelihood $g(A)_{\rm stop}/g(A)_{\rm start}$ is bounded below by a fixed positive constant, by the upper modulus at the start. This yields a fixed positive conditional probability of the observed cutoff under the reference law along all sufficiently late selected starts.

The cutoff indicators are observed on successive disjoint intervals, using cemetery values for terminated paths. The martingale differences from their reference predictions have sum $o(N)$ by the bounded martingale difference law. On the terminal event all the other stops except the scheduled contact are eventually absent in the original trials, so a cutoff implies (2). Subtraction of the sums at $N$ and $\lfloor N/2\rfloor$ proves the proportion assertion. This uses no numerical rate for the original prediction errors.

## 2. Transmitting an exponent backwards through the low chain

If $d/(\log W)^p\to\infty$ on that event for a fixed $p\ge1$, then (2) and monotonicity imply
\[
                      b/(\log W)^{p+1}\to\infty .                   \tag{4}
\]
Indeed on $N/2\le j\le N$ all $d_j^*$ exceed an arbitrarily large constant times $N^p$ eventually, and a positive proportion of the increments cost $\epsilon d_j^*$. The scheduled widths satisfy $\log W(T_j)=j\log M+O(1)$, so monotonicity fills the intervals. This conclusion is about the original paths without the independent levels, by the product-law argument. The logarithms of the two running pole widths are asymptotically equivalent: the running log moduli of both have ratio one by the actual height comparison, and for either pole the strip estimate puts the log of its running modulus between $\log W-O(1)$ and $(1+o(1))\log W$. Equivalently use the signed real contacts and the prefix bounds. All comparisons therefore persist when changing the tag at a shared vertex.

## 3. No fixed upper power downstream

Fix first a pole-bearing vertex $v$ with a nonlattice pole-bearing predecessor. NDT44-07 gives $b_v=o(W_v)$, so the initial bound required in NLS45-04 holds there. There are directed pole-bearing successors arbitrarily far ahead, by N299's argument: every low vertex has a low successor since there is at most one pole and the degree is at least two, and every low successor has a finite route to a pole. The angles on this directed chain are distinct by N295. For each current pole-bearing vertex only finitely many later vertices can differ from its physical position by a lattice element: $L$ is bounded and there are at most two typical angular representatives per such physical position by N297. Therefore, starting at $v$, one can take an arbitrarily long finite chain of pole-bearing vertices, each successive displacement nonlattice, keeping **all** intermediate low steps.

Every starting vertex of a transition just chosen has the required upper bound from its own preceding nonlattice transition, not from a hypothesis about the unknown first ancestor. At the last vertex the base estimate $b_{\rm last}/\log W_{\rm last}\to\infty$ follows from N321. Repeatedly apply (4) going backwards. The finite chains and observed choices use countably many words, with the simultaneous terminal-event transfer of N297. Infinite analytic continuation of a whole infinite tuple is not asserted. Intersecting the countably many almost-sure statements and taking arbitrary finite lengths proves (1).

In particular the necessary conditional loss at genuine ordinary high return or low termination of NDT44-08 grows faster than every log power on these tilted starts. The same holds for the forced imaginary displacements on the subsequence in NLS45-01. This strengthens the scale separation substantially; it still allows for instance neighboring powers of the physical width with exponents decreasing along an infinite chain. A contradiction to the summability in NDT44-07 has not been inferred.