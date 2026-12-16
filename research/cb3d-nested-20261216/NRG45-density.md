# NRG45-3. Compact pair contacts have zero upper density in logarithmic depth

Use NUC44-1 naturality and ordinary two-loss exclusion, for example with $L\Subset K^\circ$. On a straight access $a=a_*+v r$ assume

* the weighted anchor $F$ is bounded holomorphic on a fixed small open sector about the final access, and
* at each sufficiently late point of the access there is **one** actual root in a fixed compact ordinary test, with arbitrary switching.

These hypotheses hold in the cleared finite active collar with a persistent compact member by N327 §1. The proof itself permits arbitrary low ties or unbounded ambient degree. For a compact ordinary $Q$ mark an integer $m$ when there is an actual compact pair in $Q$ somewhere at depth $u=-\log r\in[m,m+1]$. Count genuine reduced germs, with normalized local multiplicities at collisions. Then for the marked set $\mathcal M$,
\[
           \lim_{N\to\infty}\ \sup_{M\ge M_0}
               \frac{\#(\mathcal M\cap [M,M+N))}{N}=0 .             \tag{1}
\]
The fixed lower cutoff $M_0$ only removes the initial part. This is a uniform upper density statement, not just an assertion that a pair cannot occupy the full ray.

## 1. A compact pair produces a nearby separated rational value

Enlarge $Q$ to an ordinary compact $Q'$ with $Q$ in its interior. For all sufficiently late pair contacts there is some $|u'-u|<1$ with a genuine pair in $Q'$ satisfying
\[
                            |j(t_i)-j(t_j)|\ge \epsilon              \tag{2}
\]
for a fixed $\epsilon>0$. Otherwise take a sequence violating this for $\epsilon\downarrow0$ and scale by the radii of the centers. There are compact holomorphic limits for the full low sector. By NUC44-2 with $d\asymp r$ the scaled trace limit is nonconstant. Take the limiting monic charts near the contacts as in NUC44-4 §1; the two genuine germs remain distinct as germs even at a collision, since local scalar inversion prevents identical coalescence over a nonconstant profile. The compact pair yields two limiting branches staying over the interior of $Q'$ locally, unramified on ordinary subcharts. On the positive interval nearby one can choose a regular pair with different $j$ values by N323 §2: identical $j$ would imply the forbidden nontrivial constant deck difference on a complex germ. Monic convergence gives the required actual pair at this displaced logarithmic depth, a contradiction.

It suffices to prove (1) for the set $\mathcal M'$ of bins having a contact (2) in $Q'$. Indeed each late bin of $\mathcal M$ is within at most two bins of such a bin.

## 2. No shifted limit of the separated contact pattern can recur indefinitely to the right

Consider a sequence of integer shifts $m_\ell\to\infty$ and a pointwise binary limit of $1_{\mathcal M'}(m_\ell+\cdot)$ on $\mathbb Z$. If the limit has any ones, scale at $r=e^{-m_\ell}$ and take the compact limits of NRG45-1. The limiting trace is nonconstant, since even one of those ones gives a subsequence of actual compact pairs at scale ratios in a fixed compact subinterval of $(0,\infty)$; use NUC44-2 at those centers and shift by a convergent bounded factor. By diagonal extraction take common monic limits on all ordinary test charts as in NUC44-4 §1. The limiting actual curves have a local reference projection at each positive $w$, since a compact position was available there at every scale. Every one in the shifted limiting binary pattern gives two distinct limiting positions in $Q'$ with separation at least $\epsilon$ at a positive parameter in the corresponding compact interval. These assertions use only compact extraction at each of countably many designated intervals.

On a generic reference chart the limiting fiber is finite by NRG45-1. For use of that conclusion, one can take a base avoiding the countably many projected singular and ramification values of the locally finite limiting analytic set, the zeros of $G'$ and of $P$, and the determinant exceptional set of NRG45-1 §3. Nonaffinity holds by a single nonconstant limiting inverse. Transport from ordinary positive charts to that base along finite chains of local references as in NUC44-4 §2. Thus the constants
\[
 C_{ij}=\det(U,K_i-K_j-(j_i-j_j)G)
\]
take only finitely many values, and among pairs with $C_{ij}=0$ there are only finitely many constants $(j_i-j_j)/w$. Here $j_i=j(t_i(w))$. This uses the explicit two-inverse formula for $j$ and naturality in NUC44-4, not a compactness assumption on the entire transport history. The base and chain can be chosen in a connected open neighborhood of the positive ray; no global reference label is required.

If there were ones arbitrarily far to the right, the corresponding $w$ would tend to zero. Perturb these values very slightly to ordinary charts keeping separation at least $\epsilon/2$ and both arguments in a slightly enlarged compact by continuity on the local normalizations. There $|U|\lesssim w$, and $K_i,j_i,G$ are uniformly bounded. Finiteness forces $C_{ij}=0$ for all sufficiently small such $w$, hence $|j_i-j_j|=O(w)$, a contradiction. Therefore every shifted limit has at most finitely many ones on its nonnegative half.

## 3. The density statement

For completeness, extend the binary sequence by zeros below the initial cutoff. If the separated-contact bins had positive upper density as in (1), take windows of integers with lengths tending to infinity and a positive lower bound on their fractions of ones. Their translating starting points can be taken tending to infinity by discarding a prefix of vanishing relative length. On $\{0,1\}^{\mathbb Z}$ take any weak limit of the uniform empirical measures on all shifts whose centers run over a window. Compactness gives such a probability; it is shift invariant by the vanishing endpoint errors and is supported on limits of shifts tending to infinity. The probability of a one at zero is positive. But §2 shows the forward mean of this single coordinate is zero at every point of the support. Integrating and using bounded convergence contradicts invariance. This proves (1).

The argument does not turn zero density into finitely many contacts. Isolated pairs at increasingly separated logarithmic depths would pass this test. Nor is a sector bound deduced from data on a thin ray with only one transient compact root without neighboring control.
