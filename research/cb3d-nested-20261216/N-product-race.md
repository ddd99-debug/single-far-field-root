# N351. A product bound without initial comparability in the degree-two collar

Assume the actual one-sheet no-low-tie alternative in degree two as in N321. Let $a$ denote the physical low position and $q_1,q_2$ its two actual active roots. Use the subtracted weighted cosine $Z_\sigma(t,a)$ of N311, $H_\sigma=(Z_\sigma)_t$, $h=k/2>0$. Fix $r_0$ large, outside all low test material, and define
\[
       \mathcal P_R(a)=
          \max_\sigma\sup_{|t|\ge r_0}
                      e^{-R^{-1/3}|t|}|H_\sigma(t,a)|.
\]
The exterior determination of the weighted cosine is single valued in $t$ by NRS-8. As in N313, one may enlarge $t_0$ there, keeping it fixed, and use $r_0$ at or below that threshold. For every fixed $C_0$ there is a constant $C$ such that, for all sufficiently large $R$ and all ordinary starts satisfying
\[
           \max |q_i|\le R,\qquad
           \log(2+\mathcal P_R(a))\le C_0 R ,
\]
one has
\[
                          |q_1 q_2|\le C R .                         \tag{1}
\]
All constants may depend on the true configuration. In particular the conclusion is stronger than a bound on the smaller root by $R^{1/2+o(1)}$. It will be important to retain the constant in the estimate.

## 1. A signed estimate with a small absolute probability of failure

We give details of a variant of N317 and N311. Use a scale $S$ equal to $R$ or to $R(\log R)^4$, and let $\theta$ be $R^{-1/3}$ or $2R^{-1/3}$ respectively. Suppose at the start $|q_i|\le S$, both exceed a large fixed $r_1>4r_0$, and $\sup_{|t|\ge r_0,\sigma}e^{-\theta|t|}|H_\sigma|\le e^{C_*S}$ with $C_*$ fixed. Run ordinary Brownian motion on the normalized pair. Stop at the first of
\[
       |q_i|=r_1,\qquad |\Re q_i|=J S,\qquad |q_i|=S(\log S)^2,
\]
where $J>2$ is a fixed number with $hJ>C_*+2$. Choose $r_1$ so a single root this large keeps $a$ strictly inside the outer collar on which the finite correspondence and its expansion hold, with room for small relative physical disks. This follows from the compact-fiber bound of NNT42. There is no premature termination a.s. by N311 §1: both opposite slots remain ordinary in these fixed, for each $S$, compact annuli, and two ordinary losses on a common low motion are excluded. Critical values can be avoided, and each real high part at the stop is bounded. Ordered labels can be used for all stopping rules.

Except on an event of probability $o(1/\log S)$ the following bound holds throughout the motion for both signed entries:
\[
 \log(2+|Z_\sigma(q_i,a)|)
 \ \le\ \max\{C_*S,\sup_{\rm past}\min_j\sigma h\Re q_j\}
                     +o(S),                                        \tag{2}
\]
and for all $|t|\ge r_0$,
\[
 \log(2+|H_\sigma(t,a)|)
 \ \le\ \theta |t|+\max\{C_*S,\sup_{\rm past}\min_j\sigma h\Re q_j\}
                     +o(S).                                        \tag{3}
\]
The deterministic error allowances in (2),(3) can be taken $O(S^{.9})$ after fixing the constants. We verify these estimates in two parts.

### 1a. While the physical log depth is at most $K\log S$

Use $K$ fixed sufficiently large below. As in N317 §2 the expected number of completed relative physical disks up to this depth cutoff and the above stops is $O_K(1+\log S)$. To recall the estimate, the occupation of each distance band $r<\operatorname{dist}(a,L)<2r$ before killing is $O(r^2)$ in expectation: at each visit there is a fixed chance of hitting the continuum before leaving a disk of radius a large fixed multiple of $r$, and the expected time in the latter before leaving is $O(r^2)$. Restart at returns to the band. Summing over dyadic bands and applying stopped squared displacement on the successive relative disks gives the count. Thus $(\log S)^5$ disks suffice except with probability $o(1/\log S)$. Include the last partial disk.

On each buffered disk the symmetric physical coefficients are bounded by a fixed power of $S$. Indeed the positive sum of the two disk heights is harmonic and $O(\log S)$ at the center, so use Harnack and the simple pole of the physical inverse. Use **both** physical tags $Q_1,Q_2$ in the path compression of N317 §2. Approximate their sum and product by Taylor polynomials of degree $O(\log S)$ in the normalized low variable, to precision $S^{-200}$. The compact semialgebraic comparison set in six real variables uses the normalized disk, the two modulus cutoffs (weak inequalities), bounds on the errors in sum and product by $S^{-190}$, and
\[
                      \min_j \sigma h\Re Q_j\le H
\]
with $H$ the running maximum needed on the particular segment or prefix. Work with each sign separately. The last inequality is a union of two half-space tests. In the scaled high variables $Q_i/(S(\log S)^2)$ the set is in a fixed box. The true segment connects its endpoints there. The fixed-dimensional decomposition argument of N317 gives a replacement of length at most a fixed power of $\log S$ there. At every point each tag is within $S^{-80}$ of a true root by substitution into the monic equation. The true root used at a point does not need to be continuous in the replacement parameter.

Take the current derivative sup norm with weight $\exp(-\theta\,d(p,t))$ where $d$ is intrinsic Euclidean distance in $|t|\ge r_0$ and $p$ is one chosen approximate tag. Distances here exceed straight distances by at most a fixed constant. At a true nearby tag the value of $Z_\sigma$ is prescribed by the actual zero equation. Its log modulus from above costs at most
\[
            \max(0,\sigma h\Re p)+O(\sqrt S\log S+\log S)
\]
by the two genuine planes and the entire sine estimate. Connect to $p$ by a short segment, and integrate $H_\sigma$ along a shortest path from $p$ to any test point. The weighted sup of $Z_\sigma$ is bounded by this prescribed value bound in modulus plus $(2/\theta)$ times the weighted derivative norm, by integrating the exponential along the path. Thus the mixed derivative $dH_\sigma=V Z_\sigma\,da$ costs $O(1/\theta)$ in the homogeneous part. The moving weight costs $\theta$ times the tag travel in log. No Laurent primitive at the origin has been used.

Select the tag with smaller signed height until either tag has moved $S^{3/4}$, then choose afresh. There are at most $S^{1/4}$ times a polylogarithmic factor such changes over all replacement segments. The selected signed height exceeds $H$ by at most $2hS^{3/4}$, and each jump of the norm costs $O(\theta S(\log S)^2)$ in log. This last product of jump count and single cost is $O(S^{11/12}(\log S)^{O(1)})$, which still gives $o(S)$. To obtain the stated $.9$ power instead, use displacement $S^{4/5}$ throughout the selection and height error rule, giving $O(S^{13/15}(\log S)^{O(1)})$ for the total jump cost. Initial recentering and the final conversion to (2) or (3) cost $O(\theta S(\log S)^2)$. The physical travel costs $O(\theta^{-1}(\log S)^{O(1)})$, and continuous tag travel costs $O(\theta S(\log S)^{O(1)})$. Gronwall gives (2),(3) for each prefix, using the same count cutoff for all prefixes. These arguments apply along ordinary continuation in each relative low disk, without tracking monodromy of the ordered roots along the replacement.

### 1b. After the first attainment of depth $K\log S$

If already deeper, start this part immediately. Except for probability $O(S^{-cK})$ with an absolute $c>0$, the remaining displacement and physical clock are bounded by $S^{-K/2}$ and $S^{-K/2}$ respectively, by the continuum crossing and disk time estimates. Take $K$ arbitrarily large but fixed. We detail a uniform test bound which avoids taking a supremum of uncountably many martingales.

Fix one test $t_*$ of modulus $2r_0$, write $P_*(a)=Z_\sigma(t_*,a)$ and let $I$ denote integration in $t$ from $t_*$, first around the fixed circle then radially. Use functions on $[r_0,\infty)\times[0,2\pi]$ allowing an angular seam there, with norm $\sup e^{-\theta |t|}|H(t)|$. Then $\|I\|\le C(1+1/\theta)$ in this norm by direct integration. Along the true trajectory
\[
        dH=V(a,\cdot) I H\,da+V(a,\cdot)P_*\,da .
\]
The bounded-operator homogeneous fundamental solution $U(a)$ with value identity at the starting point $a_0$ of this part is analytic with $U,U^{-1}$ bounded and first derivatives $O(1/\theta)$ on $|a-a_0|<2S^{-K/2}$. This follows by the Picard series since $V$ and its low derivatives are uniformly bounded there. These operator identities can be used first with finite outer test cutoffs larger than all tags and then with increasing cutoffs, with identical bounds. In the formula for $U^{-1}H$ integrate by parts using the one scalar primitive $P_0=\int_{a_0}^a P_*\,da$. Namely, with $J(a)=U^{-1}(a)V(a,\cdot)$, the increment is
\[
   J(a)P_0(a)-\int_{a_0}^a J'(v)P_0(v)\,dv .
\]
For a direct uniform bound expand $J(a)=\sum_{l\ge0}J_l(a-a_0)^l$ on a disk of radius $c_0\theta$; $\|J_l\|\le C(c_0\theta)^{-l}$. The increment is equivalently $\sum_l J_l\int(a-a_0)^lP_*\,da$. These are actual analytic stochastic integrals with no Itô drift. This series version is used for the bound, rather than a pathlength estimate on the integral by parts.

Use integer budgets $m$ between $\lfloor C_* S\rfloor$ and $\lceil (C_*+hJ+2)S\rceil$, taking $C_*>0$. Stop when the signed running minimum test $\sup_{\rm past}\min_j\sigma h\Re q_j$ exceeds $m$, and use the clock and displacement cutoffs above. Consider only budgets whose initial derivative norm at $a_0$ is bounded by $E_m=\exp(m+C_2 S^{.9})$ by §1a, with fixed $C_2$ enlarged for the initial hypothesis. Stop also at derivative norm $4E_m$. For each such test, integrating from the lower signed tag to the anchor gives
\[
           |P_*|\le \exp(m+O(\sqrt S\log S+\log S))
                    + C S(\log S)^2 e^{\theta S(\log S)^2+O(1)}
                                               \|H\| .
\]
The exponential multiplying the norm would be unsuitable with a mere power clock cutoff. We implement this last step on the **unweighted** compact test region $r_0\le|t|\le T=3 S(\log S)^2$ first. The operator norm of $I$ there is $O(T)$; the analytic radius in the series for $J$ can be taken $c_0/T$. Increase the initial cost $C_2 S^{.9}$ to absorb $\theta T$. In that unweighted norm the last factor is simply $C T\|H\|$, so $|P_*|\le C T E_m$ up to the norm cutoff. On the clock and displacement cutoffs, the scalar integrals in the series have expected squared maximal modulus at most
\[
                   C (T E_m)^2 S^{-K/2} S^{-l K}.
\]
Summing the square roots with coefficient bounds $C(T/c_0)^l$ shows that the norm of the increment exceeds $E_m/2$ with probability $O(T^2 S^{-K/2})$. As $U=1+o(1)$ the norm cutoff is not reached on the other paths. Use conditional estimates at $a_0$ and sum over the budgets and signs. This proves (2) directly by using the pointwise smaller signed tag for the primitive estimate at each time.

Now the same bound $|P_*|\le C T E_m$ obtained from the compact region holds until its cutoffs, independently of the exterior test radius. Apply the series estimate once more, this time in the weighted norm on the full exterior, with the **same scalar integrals**, and the original $O(1/\theta)$ operator bound. Thus (3) follows on the same successful controls, with constants enlarged. The budget endpoints may be rounded up by one more unit. All clock exceptions and the summed exceptional probabilities are $o(1/\log S)$, uniformly with the fixed constants. This proves §1.

## 2. A simultaneous high position would give the forbidden pair

Take the first scale $S=R$ and fixed $C_* \ge \max(C_0,1)$. On a good trajectory of §1 that reaches a signed line first, the winning entry has log modulus $h J R+O(\log R)$ there, since the sine bound is sublinear. Equation (2) therefore supplies a position **on that trajectory** where both moduli exceed $cR$ for a fixed $c>0$. The moduli are at most $R(\log R)^2$ and (3) holds at that position. We show that no sequence of such ordinary positions is possible. A tiny perturbation maintaining the strict bounds is harmless.

Indeed from those positions take the second scale $S=R(\log R)^4$ and the second weight in §1, with fixed initial allowance $C_*$ large enough. The initial moduli are $o(S)$ but their logs divided by $\log S$ tend to one. Use a new fixed $J$ as required. The probability of the lower cutoff first is $o(1)$ by the two marginal planar annulus log formulas between $r_1$ and the outer cutoff, and that of the upper cutoff first is $o(1)$ by the strip exit bound in each high clock. The latter bound follows for instance by a fixed probability of hitting either real line before an imaginary displacement $4JS$ from any point of the strip, repeated at new levels.

At a good signed-line stop both real parts are on the same side and within $o_{\Pr}(S)$ of that line, exactly as in N311 §3. Namely (2) supplies an earlier simultaneous approach to within $\epsilon S$ for any fixed $\epsilon>0$; the probability either real coordinate then falls away by $\sqrt\epsilon S$ before the line stop is at most $2\sqrt\epsilon$ by ordinary gambler's ruin. Use both signs. Hence $\Re(q_1-q_2)/S$ has terminal second moment $o(1)$ by boundedness at the stops. The imaginary **increments** have the same variance by conformality, and the initial imaginary difference is $o(S)$. Thus the gap at the line is $o_{\Pr}(S)$. With probability bounded below both final moduli are in $[c'S,C'S]$ for fixed constants by the same strip estimate. Moreover (3) gives
\[
                       \log(2+\mathcal N_{S^{-1/4}})\le C'' S ,
\]
since $2R^{-1/3}=o(S^{-1/4})$ and the residual exponential is integrable with polynomial cost. Selecting ordinary positions contradicts N321 (1). This proves the claimed impossibility.

## 3. Product sampling

It follows that at the first scale the probability of a line stop first is $o(1/\log R)$ along any putative violating sequence with both initial moduli $>r_1$. The outer cutoff first has probability $O(\exp(-c(\log R)^2))$ by the strip test. Until the stopping time $\log|q_1q_2|$ is a bounded martingale. At a lower stop it is bounded by
\[
             \log R+\log r_1+\log^+\big(\max_i |q_i|/R\big).
\]
The last term has uniformly bounded expectation by the strip estimate, since the initial moduli are at most $R$. At all other stops the total upper cost is $O(\log R)$ times their probability. Optional sampling gives $\log|q_1q_2|\le\log R+O(1)$ at the original point. If a modulus is initially at most $r_1$, the conclusion is immediate. This proves (1).

The estimate is in terms of the *actual* derivative price at the low argument and requires degree two in N321 and in the moderate-depth compression. It says nothing on its own about how large the price may be. The two signed exterior comparisons and single-valued weighted cosine are essential.
