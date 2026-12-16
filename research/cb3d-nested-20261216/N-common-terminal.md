# N254. Common later stop and unscaled low competition

Use the actual one-axial-puncture setting and the notation of N245. Write $L_N$ for the near contribution **multiplied by $N$**, with the absolute finite start law from the true meridians. Under those hypotheses,
\[
             \sum_{J/2\le j\le J} L_{2^j}=o(J) .                       \tag{1}
\]
This argument uses NLD38-1 through 5 with two modifications detailed below. The first sums the small-distance admissions themselves against a single actual terminal logarithm. The second removes the logarithmic loss in the angular entropy estimate at small admissions. Both are needed, since $D_T=1+\log(1/\ell_T)$ may grow almost as fast as $\log T$. We use natural logarithms except in dyadic indices.

## 1. Common motion and admissions

Let $T=2^{J+3}$ and $N=2^j$, $J/2\le j\le J$. Run a single marked Brownian motion from the prescribed positive law to the first combined hit of sign $+$ or $-$ at threshold $T$ by either coordinate, time $S_*$. The distant tests in this common safety stop may use $\tfrac12\log T$. At earlier levels in each block the tests always use the shift $\tfrac12\log N$. All first combined decisions of either coordinate in the lower square occur for at least one coordinate by $S_*$. Complete individual marginal decisions thereafter. This is legitimate by the strip argument in N243. The marginal law of each mismatch up to the first decision and the remaining conditional probability agree with those used to define $L_N$.

Work with one orientation, writing $X=x$ for the first short hit of sign $i$ at $u$, $Y=y$ for the other coordinate and $v$ for the opposite level. Let $D=|x-y|$. Use NLD38-5 §1 with the **actual** short test $f$ of this sign, extended as in NLD38-2. Near the high levels the extension does not alter the test. With $L$ the fixed large constant of NLD38-5 we may require
\[
 0<D<N^{-\beta},\qquad \sup_{t\le \theta_u} f(Y_t)< u-3L,\qquad
 {\rm dist}(x,\{f\ge u+L\}\cup\{0\})\le 2D,                         \tag{2}
\]
where $\theta_u$ is the first $X$ hit of this short threshold. These reductions cost $o(1)$ per block, uniformly here. Indeed the stopped log estimate of NLD38-1 applied up to $S_*$ bounds the probability of entering this tube by $C D_T/(\beta\log N)=o(1)$. The single path switch charge is $O_L(1)$ times this probability, using the straight segment in the raised test domain when the last inequality fails. A distant line is too far to be relevant for the distance. Also delete $D<\exp(-N^{6/5})$ with integrated cost $O(N^{-1/5}D_T)$. The log estimate uses both coordinates up to their common stop, the positive part dominated by $C+g_T(X)+g_T(Y)$ with $g_T$ the Green function of the common **original** short compactum, and the integrable initial negative log. It also gives
\[
                 \mathbf E\log^- |X_{S_*}-Y_{S_*}|
                                  \le C(1+D_T) .                     \tag{3}
\]
Use localization and Fatou as in NLD38-1. No logarithm of a coordinate with an independently assigned terminal angle occurs here.

Use one list of bands $e^{-B}\le D\le e^{-B/2}$, with $B$ doubling starting at $B_{\min}=\beta J\log 2$. Include bands meeting (2) up to the retained cutoff in each block, thus $B\le 2N^{6/5}$ in that block. Define the actual compact continuum
\[
                 C_T=\{f\ge T\}\cup\{0\}.
\]
Connectivity is as in NLD38-1. Its diameter is $\ge e^{-o(J)}$ by the single sign reflection and outer radius bound.

Fix a sufficiently large constant $C_1$ independent of $J$. For $B\le C_1 J$ admit at the first time $|X-Y|\le e^{-B/2}$ by $S_*$. For $B>C_1 J$ require at the same time also
\[
                   {\rm dist}(X,C_T)\le e^{-B/3}.                    \tag{4}
\]
Let $\tau_B$ be this first admission, infinite on failure, and $p_B$ its mass. Every hit under study in that band is admitted by the hit. To verify (4), the $X$ path up to $\theta_u$ is a connected set from a fixed exterior start to $x$ on which $f\le u$. By (2) either zero is within $2D$ or there is a point $z$ within $3D$ of $x$ with $(f(z)-u)_+\ge L$. If $C_T$ misses the disk about $x$ of radius $e^{-B/3}$, the nonnegative subharmonic function $(f-u)_+$ is bounded there by $T$ and is zero on the indicated crossing path. From $z$ a Brownian path leaving the disk before meeting this connected set has probability $\le C(D e^{B/3})^\gamma$ for absolute $\gamma>0$, by the fixed winding-loop bound on successive annuli. Stopping the subharmonic function gives
\[
                       L\le C T e^{-\gamma B/6},
\]
impossible for the chosen $C_1$. This proves the admission assertion.

We claim
\[
                            \sum_B B p_B=o(J).                       \tag{5}
\]
There are only boundedly many bands below $C_1 J$, which obey $B p_B\le C(1+D_T)$ by the stopped logarithm. On each larger admission both coordinates are within $2e^{-B/3}$ of the same point of $C_T$. Conditionally, either coordinate leaving a ball of radius $e^{-B/6}$ about that point before $S_*$ costs at most $C e^{-cB}$ by the same annular loop bound against $C_T$. The nearest point can be selected measurably or the loops can be centered at the admission position of $X$. The diameter bound ensures $C_T$ crosses the annuli. Each marginal is ordinary Brownian motion up to its stopping clock, and hitting this continuum would itself stop the motion at the latest. Thus except for that cost, $\log^- |X_{S_*}-Y_{S_*}|\ge B/7$ for large $J$. The sum of the doubling $B$ up to any fixed bound is at most twice that bound. Now (3) proves (5). We need no independence across the bands. In particular (5) would not follow from applying the original admission estimate separately to every band.

## 2. A smaller entropy penalty

Use a single comparison $F$ for the chosen sign and all these levels as in NLD38-3, with the compact approximation in the inverted plane out to $\exp(T^3)$. Delete the safety visits inside the reciprocal radius through $S_*$ as there. Their probability is $O(D_T/T^3)$, negligible even after multiplication by the sum of the block sizes. This fixes all the comparison domains for the entire interval of levels. Regular levels and finite translates or integrated pairs of such levels suffice throughout. All lower bounds of order $N/D_0$ for the swept density and the barrier remain true using $D_0=C(1+D_T)$. Use NLD38-checks for the conventions on angular choices.

Fix a band $B$ and put
\[
       H=e^{C_* B},\qquad A_0=\lfloor B^{2/3}\rfloor,\qquad
       \eta=1/A_0 .
\]
The clipping $m_q=\min(H,1+\lambda_q)$ is the same at every comparison level $q$ for this band. With $p_B$ as above, let $\nu_q$ be the density in NLD38-3 (3) for $\tau_B$, using the same actual motion up to $S_*$ followed by marginal planar completion. Define this for either projection separately. In particular $0\le\nu_q\le C_0$, $\int\nu_q\le p_B$, and $E\nu_s\le\nu_q$ for $s<q$. Here $E$ means conditional expectation at the later angle on the **uniform angular chain**, as in that note. Write $U=\log(m_s/m_q)$, so $E e^U\le1$, and put
\[
              R_*=\eta^{-1}(1-E e^{\eta U})\ge0.
\]
In particular, uniformly for $0<\eta\le1/2$,
\[
 R_*\ge E\!\left[e^U-1-\frac{e^{\eta U}-1}{\eta}\right]
 \ge c E\!\left[
  {\bf1}_{U<0}\min(U^2,|U|,\eta^{-1})+
  {\bf1}_{U\ge0}\min(U^2,1)\right].                                  \tag{6}
\]
For $U\ge0$ use the second derivative of the bracket. For $U=-t<0$ it equals $\int_0^t(e^{-\eta v}-e^{-v})\,dv$, bounded below by $ct^2$ up to 1, growing at a fixed lower rate from 1 to $\eta^{-1}$, then nondecreasing. These estimates also give $E(1-e^U)_+\le C\sqrt{R_*}$.

Define the reverse potential and its angular integral by
\[
 {\cal F}_q=\nu_q\log m_q+2\eta^{-1}\nu_q(1-\log(\nu_q/C_0)),
 \qquad I(q)=\int {\cal F}_q\,d\omega_q .
\]
Use zero at zero density. Then
\[
 {\cal F}_q-E{\cal F}_s\ge \nu_q R_*+
                 \eta^{-1}\nu_q E(r\log r-r+1),\qquad
          r=\nu_s/\nu_q .                                           \tag{7}
\]
Indeed when $\nu_q>0$ apply $r\eta U\le e^{\eta U}-1+r\log r-r+1$ and use $(\nu_q-E\nu_s)\log m_q\ge0$. The entropy difference dominates $\nu_q E(r\log r-r+1)$ as in NLD38-3. At zero density the earlier conditional mass is zero. Consequently the **total** available reverse drift over all selected blocks is bounded by
\[
      0\le I(q)\le
      {\cal B}_B=C\{B p_B+B^{2/3}p_B\log(e C_0/p_B)\}.              \tag{8}
\]
This is bounded by $C' B p_B+C'B e^{-cB^{1/3}}$ by splitting at $p_B=e^{-B^{1/3}}$. In particular $\sum_B {\cal B}_B=o(J)$ by (5). Constants may depend on the fixed clipping coefficient $C_*$.

Here are the precise changes to NLD38-3.

* The sharp active-depth argument (7)–(9) of that note needs only $E(1-e^U)_+\le C\sqrt{R_*}$, now supplied by (6). For any fixed deficit $A$, exclusion of $R_*>\delta$ on admitted angles at $q$ has integrated width at most $C_\delta A{\cal B}_B$ by telescoping (7) for $s=q-A$. These costs apply over the entire range of $q$ being used. The forward-motion condition excluding $\log(m_s/m_q)>\delta$ on previously admitted paths has the same bound by the $U>0$ term in (6) and the $r$ entropy in (7), using $r\le2$ or $r\le C(r\log r-r+1)$. Thus the stopping version of (11) in NLD38-3 holds with total costs $C{\cal B}_B$, including integration over any fixed bounded range of translates. Its Hadamard and Markov argument is unchanged.
* Use the coarse angular shadow (8) in NLD38-2 **only for integer deficits $1\le A\le A_0$**. If it fails for $s=q-A$, (5) of that note gives $U\le-b A$ with conditional probability bounded below, by the choice of $C_b$ there. By (6), $R_*\ge c_b A$, because $A\le\eta^{-1}$. Apply the reverse skip argument to the full unit grid of levels for this band, shifted by a common fractional part. Cover failed levels by jumping back by a witnessing $A$ when examining a failed angle in decreasing order. The expected weight of all $A$ covered slots in the densities $\nu$ is at most $A\nu_q$ from the admission inequality. The drift in (7) pays that much up to a constant. All other steps have nonnegative expected drift. Summing and integrating the grid translate gives $C_b'{\cal B}_B$ for the entire interval, without charging separately for each block or each deficit. For measurability one may test the larger event $R_*\ge c_b A$. For each band one can simply begin with the first dyadic block for which $B\le2N^{6/5}$, going back an extra $A_0$ at its lower end. Indeed $A_0\le C N^{4/5}<N/2$ throughout that range.

These arguments refer to ordinary marginal laws after an admission, with no conditioning on a subsequent mismatch. The stopping version uses the first actual short hit of $X$ at $u$ before $S_*$ and $q=u+L$, just as in NLD38-5 §2. The required history (2) and $\tau_B\le\theta_u$ are known then. For either projection the corresponding future comparisons are on the same chosen sign. Its earlier comparison levels $u+1$ and $u-3L+1$, respectively, are not yet reached by the smooth tests, using the compact approximation. We may adopt the bounds on the whole range of $u$ while ignoring $v$, since these admission and marginal tests do not require it. The pair may be killed separately in each square to require the original first decision. Integration in $dv/N$ costs at most one.

## 3. Kernel threshold and summation

We verify that the lower coarse cutoff suffices. Keep $L$, the fixed aperture and sharp tolerances, the power $P$, and then the fixed large tail parameter (denoted by $T$ in NLD38-5, unrelated to our common stop) in the order specified there. The first two lower bounds of (4) there hold as just shown, with the same clipping alternative. For $t$ the logarithmic radial depth the first line of (5) there is unchanged, because only a fixed finite list of deficits enters it. In the second line use instead
\[
        e^{F(\xi)-u}\le
           C_P e^L(1+m_i t)^{-P}+e^{L+1-A_0}.                        \tag{9}
\]
If $q-F(\xi)\le A_0-1$ this follows by rounding the deficit up to a positive integer and using the coarse shadow with sufficiently small fixed $b$, precisely as in NLD38-5. Otherwise use the last term. The additional angular deletion for a capped leg still costs at most $C N e^{4B}/H$ in each block by the area bound of that note and the bounded **unconditional** density. Since $B\ge\beta J\log2$ one can take $C_*$ sufficiently large that the sum over the whole family of bands and blocks is $o(1)$.

On the regular initial portions where the speed estimate of NLD38-4 (1) is used, their integrated kernel cost is bounded on the ordinary short segment. In the capped alternative with a longer initial piece, it is $O(e^{-2B}/D)$ as in NLD38-5. Beyond these segments the total metric length is $O(B+D_0+1)=O(B)$ uniformly. The new exponential remainder in (9), after integration, is bounded by
\[
        C(1+B)\exp\{L+1-A_0+C\sqrt B\log(eB)\}=o(1)
\]
by NLD38-4 (3). For depths beyond the fixed small collar the previous suppression $\exp(L-cN/D_0)$ also beats this kernel bound since $B\le2N^{6/5}$ and $D_0=o(J)$. The initial corner likewise remains negligible. Thus the sharp integral $C'/L$ and the power tail in NLD38-5 §3 remain unchanged. Its §4 anchor comparison applies verbatim. In particular the true first anchor has modulus at least $(1-Ce^{-c'L}-o(1))e^u$, the other anchor has modulus at most $e^{u-3L}$, and the two true leg integrals together can be kept below $e^u/2$. This contradicts the Riemann identity at the true joint zero. The choice of $\delta=L^{-2}$ in the sharp bound is important here. We have used the full regular-singular kernel in the long metric range.

All remaining probabilities are therefore bounded, after integration with $du\,dv/N$ and summation over the indicated blocks, by $C\sum_B{\cal B}_B+o(J)=o(J)$. There are only four orientations, proving (1).

## 4. Consequence subject to the high proof

Assuming the estimates and common selection of NHD38-01 through 05, this gives a contradiction in the **one-puncture alternative** of N245. Indeed (1) gives convergence $L_{2^j}\to0$ on a set of ordinary density one in $j$, by summing dyadic ranges and selecting slowly decreasing error thresholds. Its complement also has vanishing logarithmic density in $j$ by partial summation. It is therefore compatible with the common logarithmic selections of NHD38-depth and NHD38-returns. There $H_{2^j}\to0$. N245 (2) is impossible on the intersection. This use of N245 needs the actual two enclosing meridians and the true pure plane in both radiation determinations. No substitution of a mixed incident field is justified at the high gates.

The conclusion still depends on the full low and high proofs cited above and on their original analytic continuation hypotheses. No deduction that general axial nesting supplies that continuation is included. This is an exploratory proof, pending checking of the entire chain. It is not a determination of the general nested question.
