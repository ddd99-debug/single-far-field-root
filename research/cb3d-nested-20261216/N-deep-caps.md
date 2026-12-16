# N313. Estimates at very small physical distance and a forbidden exponential distance

Continue N311 in the finite active setting with $d=2$. We use the physical low position $a$, not the depth in the uniformizing disk. Write
\[
 b=-\log\mathrm{dist}(a,L_{\rm miss}),\qquad h=k/2>0,\qquad
 H_\sigma(t)=(Z_{\sigma h})_t(t,a),\quad \sigma=\pm1 .
\]
Fix $t_0$ large compared with the low region and containing the physical continuum in its radius. Set
\[
  {\cal N}_\eta^2=\sum_\sigma\int_{|t|>t_0}
                          |H_\sigma(t)|^2 e^{-2\eta |t|}\,dA(t).
\]
This uses the coherent exterior determination in $t$, single-valued because the cosine sign is canceled by the weight. In $a$ there can still be a common sign. The norm is finite for every $\eta>0$ at ordinary positions, by the compact-position growth of NNT42, or N309 for each radiation sign. Fix the following sequential conventions throughout this note:
\[
 S\to\infty,\quad \eta\to0,\quad |\log\eta|=o(S),\qquad
 b\ge K\log S,\qquad \log(2+{\cal N}_\eta)\le h S.
                                                                    \tag{1}
\]
Take a sufficiently large absolute $K$, e.g. $10^6$. Fixed band constants need not be uniform. The norm gives (1) of N311 for both entries, with $C_0=h$, since on $2t_0\le|t|\le C S$ interior means bound $H_\sigma$ and one can integrate from either genuine moving root, provided $|\Re q_j|\le S+o(S)$ initially and both moduli are between fixed positive multiples of $S$. We use those initial bounds here. The variable named $L$ in a line test below is not the missing continuum.

## 1. Price over an ordinary excursion

Use the ordinary law up to fixed enlarged radial and real barriers as in N311. In particular $c S\le |q_j|\le C S$ and $|\Re q_j|\le C S$ until stopping; enlarge the band before taking any limits. With probability tending to one,
\[
  |a(u)-a(0)|\le e^{-.99 b},\qquad
                       \langle a\rangle_u\le e^{-1.98 b}             \tag{2}
\]
throughout the excursion, with $b$ the initial value. This follows by the annular loop argument of N311 §1 from initial distance $e^{-b}$, first bounding displacement by $e^{-.995 b}$ and then clock by ordinary disk exit time. At a stopping time the same bound applies to its future conditional on the present ordinary position. Consequently the instantaneous depth $b(u)$ is at least $.99 b-o(1)$ on the event in (2). Any smaller fixed fractional loss can be used.

Fix $\epsilon_0>0$ small, for example $10^{-4}$. For each sign simultaneously and all times, define the maximum budget
\[
        A_\sigma(u)=\max\big(h(1+\epsilon_0)S,\ 
                     \sup_{w\le u,\ j}\sigma h\Re q_j(w)\big).
\]
With probability tending to one we have
\[
 \begin{split}
 \sup_{2t_0\le |t|\le (C+2) S}|H_\sigma(u,t)-H_\sigma(0,t)|
                         &\le \exp(A_\sigma(u)-.96 b),\\
 \log(2+{\cal N}_\eta(u))&\le \max_\sigma A_\sigma(u)+o(S).
 \end{split}                                                        \tag{3}
\]
These assertions allow an initial bound $h(1+\epsilon_0/2)S$ in (1). More generally the floor in $A_\sigma$ can exceed the divided initial log norm by any fixed positive margin in units $h S$.

Here are details of the estimates. Use a stopped test budget $P$ at an integer level above the floor up to $O(S)$, stopping at the corresponding first signed height or earlier radial or real limits. On the annulus $2t_0\le|t|\le (C+2)S$ stop also at derivative sup $e^P$ for the given sign. The initial derivative is below $e^P/2$ with exponentially large slack by the area norm. The primitive obtained from one root by (5) of N303 is bounded by $S^{3} e^P$ throughout the annulus for large $S$. Indeed its sine cost is $O(\sqrt S)$ in log and the test paths have length $O(S)$. Apply isometry and the maximal inequality to $dH_\sigma=V Z_{\sigma h}\,da$ on the two boundary circles with the clock cutoff (2). The test derivative of the stochastic integrand is $V_t Z_{\sigma h}+V H_\sigma$, so the same estimate controls arclength derivatives. The boundary first Sobolev bound and the maximum principle give the first estimate in (3), with slack for rounding and all $O(S)$ budgets: the squared stochastic bound is at most $C S^{12}\exp(2P-1.98b)$ before the final comparison. Thus the derivative stop is removed. One may take the boundary integrals by compact localization on the lift, using holomorphy in $t$.

For the global bound use the same argument in the weighted area Hilbert space after subtracting the initial derivative. The primitive estimate in that norm is
\[
 \|Z_{\sigma h}\|_\eta
   \le C(1+\eta^{-3})
           \big(\|H_\sigma\|_\eta+\sup_{|t|=2t_0}|Z_{\sigma h}(t)|\big).
\]
On the fixed inner annulus this follows by radial integration inward. Outside take radial integrals from $2t_0$ and use the one-dimensional convolution estimate with kernel $(1+r)^{1/2} e^{-\eta r}$ for the square-root area weights. At the finite test circle the primitive is already bounded as above. To cover even $\eta$ smaller than all inverse powers of $S$, use here the auxiliary hypothesis
\[
                            \eta\ge S^{-1}.                         \tag{4}
\]
This suffices for every subsequent use and is now part of (1). The stopped isometry at norm $e^P$, using (2) and the polynomial factors just obtained, excludes that stop with probability tending to one, by the initial slack. Allow a fixed number of units in log for rounding. This gives (3). Local analyticity in this Hilbert space follows from compact low positions and the exponential weight, by truncation or differentiation on a smaller low disk.

## 2. A signed test

At the first time **either** root reaches the signed real line $\sigma\Re q_j=L$, with $L/S$ in a fixed bounded interval strictly above $1+\epsilon_0$, the following holds outside events of probability tending to zero (for the corresponding barrier stop). For constants $c_1>0$ depending on the margin and $c_2>0$,
\[
 \begin{split}
  |\Re(q_1-q_2)|&\le C',\qquad |q_1-q_2|\ge c_2,\\
  \left|\frac{q_1-a}{q_2-a}\exp(2\sigma h(q_1-q_2))-1\right|
                     &\le C' S^{4}\exp(-\min(.95 b,c_1 S)).          \tag{5}
 \end{split}
\]
Indeed at the winning position the actual weighted odd value has magnitude comparable to $\sqrt S\, e^{h L}$. By (3) its entire derivative over the test annulus is $\le e^{h L-\min(.96b,2c_1 S)}$ up to a fixed factor, choosing $c_1$ small. The two values therefore differ by at most $O(S)$ times that bound. The other root must also have plane of comparable size by (5) of N303, so both are in the signed half-plane with real height $L-O(1)$. Divide the values and square to obtain (5). For the separation, on any small fixed disk about the first root the normalized scalar odd value is one up to $o(1)$. The signs of the half-sum are disjoint, and the actual scalar zero for the chosen determination is simple and unique there by comparison with $1-\exp(\sigma h(t-q_1))$. Two reduced roots cannot occur there. These estimates hold for the two genuine sign choices, not for arbitrary independent linear combinations.

## 3. A physical distance exponentially small in the height is impossible

Under (1),(4) there can be no sequence with $b\ge c_* S$ for a fixed $c_*>0$. First suppose the initial separations are bounded below. Stop at $\pm J S$ in real part of either root for fixed sufficiently large $J$, say $J=4$, subject to auxiliary radial bounds. The probability of each signed outcome can be bounded below by a positive constant close to $1/4$ for appropriately chosen radial bounds. Indeed, by N311 (5) the real displacements agree to $o_{\Pr}(S)$ until these stops (use a larger band if needed). Thus the sign probabilities are those of the first real coordinate at its lines up to arbitrarily small error. One may first use the lines $(J\pm\delta) S$ for that coordinate and then the gambler's inequality. The probability of a radial exit first is arbitrarily small by the same strip and annulus bounds as in N311.

For either signed expression inside absolute values in (5) use its log modulus, a subharmonic function on the ordered lift outside the fixed test circle containing $a$. It is bounded above by $4hJ S+O(1)$ on the stopped band. At its own successful exit it is $\le-c_3 S$ for $c_3$ depending on $c_*,h,J$ but independent of the fixed radial bounds for large $S$. At the opposite successful exit it is $O(1)$ since the real difference is bounded there. Taking the radial failure probability sufficiently small and using (3) gives an initial upper bound $-c_4 S$ for each log by subharmonic sampling. If necessary truncate below at $-C S$ first. But multiplying the two expressions **before subtraction of one** gives $(q_1-a)^2/(q_2-a)^2$. Both exponentially close to one would allow either a tiny difference or a tiny sum $q_1+q_2-2a$. To avoid the latter possibility use the unsquared formulas with the common determination ratio. Indeed on any connected ordinary lift use
\[
   F_\sigma=\frac{\sqrt{q_1-a}}{\sqrt{q_2-a}}
                   \exp(\sigma h(q_1-q_2))-\frac{\epsilon_2}{\epsilon_1}.
\]
The ratio of determination signs is common to both entries by NRS-8. The square roots and these signs are transported coherently as in (5) of N303. Their ratio ambiguity multiplies both terms by the same sign, so $\log|F_\sigma|$ is well defined on the normalized lift. In the high annuli $Z$ is single-valued in its test, and a change in the low sign is common. The estimates of (5) before squaring apply equally to $F_\sigma$. Repeat the sampling with these functions. Their joint exponential smallness forces the ratio $(q_1-a)/(q_2-a)$ exponentially close to one, contradicting the initial separation.

If the initial separation is not bounded below, first run to such a successful real line, which has positive probability. There (2),(3),(5) give an ordinary point with separation bounded below, depth $\ge .98 c_* S$, norm log at most $h J S+o(S)$, moduli bounded above and below by fixed multiples of $S$. Restart with scale $(J+1)S$ and the same $\eta$. The preceding contradiction applies. This proves the claim.

The proof of this note uses only the two-root setting, with both high positions on the compact scaled bands. In particular a sequence of such states must have $b=o(S)$. It does not yet show that a hypothetical match produces states with $b$ comparable to $S$.
