# NRP30. Joint bank law on a simultaneous occurrence, conditional on its horizontal offset

Take the event $A$ and the individual replacement events $R_Z$ of NRP30-tests. Denote their union on $A$ by $R'$. Write $J=R'\cap\{\zeta\in E_m\}$, where $E_m$ is the set of $Y$ contact angles carrying a height above 1. When the new high there is unique, denote it by $C_m(\zeta)$. This is the high of the **completed** $Y$ contact in N215. As before $Z_m$ is the unique replacing high of the full $X$ contact. Assign arbitrary bounded disk observables at any undefined points in this note; high-count exceptions have power-small probability. Put
\[
      V=B(Z_m/m),\qquad W=B(C_m(\zeta)/m),\qquad
        B(t)=\tanh(\pi t/(4a_0)),\quad a_0=2/k
\]
with the same bounded cutoff as in NRP30-tests when necessary. We use the law $\mathbb P_*$, $v=\log m$, $\alpha=\alpha_m$ throughout.

One may further restrict $J$ by any earlier-history-measurable choice of a **sublist** of the previous low marks containing the winner. Write $\mathcal J'$ for that restriction (including $J$ itself). Then for each fixed $p,q\ge1$
\[
                    |\mathbb E_*\mathbf1_{\mathcal J'} V^p W^q|
                                     \le C_{p,q}m^{-c_{p,q}} .      \tag{1}
\]
If along some sequence $\Pr_*(\mathcal J')\ge c\alpha/v$, the actual middle pair has a true high over **both** endpoints at the joint stop on all but relative probability $o(1)$. The scaled bank values there agree to $o_{\Pr}(1)$ with the completed ones. In each weak conditional limit on such a sequence, $V,W$ are circle-valued, and $W$ has no atoms at $\pm1$. When $V\ne\pm1$ the two variables correspond to the **same** bank. Write $C$ for the inverse strip coordinate of $W$, and $d$ for the real part of the difference of the inverse strip coordinates of $V$ and $W$. This offset is regarded as extended real, with $\pm\infty$ corresponding to $V=\pm1$. Given finite $d$, for almost every such $d$ the conditional angular law of $W$ is
\[
                 \left(1+2\Re\frac{c(d)}{W+b}\right)d\lambda(W),
                     \qquad b=B(d)\in(-1,1),                         \tag{2}
\]
where $d\lambda$ is circular probability and
\[
        \left(\Re c(d)+\tfrac b2\right)^2+
                 \frac{(\Im c(d))^2}{1-b^2}\le\tfrac14.              \tag{3}
\]
At either infinite offset of positive probability the conditional law of $W$ is uniform. This conclusion allows the displacement on the scale $m$ to have an arbitrary horizontal sign, and does not imply that it vanishes.

## 1. An angular high test can be used as a bounded analytic multiplier

For each fixed $q\ge1$ define $U_q(\zeta)$ to be $B(C_m(\zeta)/m)^q$ at angles with exactly one high, using the bounded strip cutoff, and zero elsewhere. There is an analytic disk function $H_q$ of norm at most a constant depending only on the fixed test parameters such that
\[
                         \|U_q-H_q\|_{L^1(\lambda)}
                                           =O_q(m^{-c_q}).          \tag{4}
\]
For the proof, use a smooth low cutoff and the large rectangular cutoff in NRP30-tests. The trace of the resulting bounded height test on the later disk has angular integral against every bounded analytic multiplier of norm at most one bounded by $O(m^{-c})$. In detail the trace vanishes near the disk center. In the Green formula of N211 the compact cutoff contributes derivatives $O(m^{-q})$, the absolute weighted height-clock mass on the compact band is $O(f_m)$, and the large cutoff bands cost exponentially little in these clocks by §1 of NRP30-tests. The cross term is bounded by Cauchy–Schwarz and (4) of NHF29-frequency, with the multiplier derivative charged with the count of all active labels. Passage to the angular limit uses NPA27-product and the integrated count bound, as in NHF29-frequency. Removal of cutoffs and extra highs costs a power by NFA28-gap and NRP30-tests §1. Thus by the same Hardy duality as in NRP30-law (2), some $F\in zH^1$ satisfies $\|F-U_q\|_1\le e_m$ with $e_m=O(m^{-c})$.

Take a constant $C$ strictly larger than $\|U_q\|_\infty$, uniformly bounded in $m$. Multiply $F$ by the analytic outer factor with boundary modulus $\min(1,C/|F|)$ and positive initial value. The mean of its negative log modulus is $\le e_m/C$. Thus it differs from 1 by $O(\sqrt{e_m})$ in $L^2$, by the same calculation as NHF29-envelope. The product is bounded by $C$ throughout the disk by the Hardy Poisson inequality. Subtract the bounded $U_q$ first when estimating the product error in $L^1$. This proves (4).

Now apply NRP30-tests with no negative powers and with $H_q$ as test, allowing the earlier sublist selection. Replacing this analytic function by $U_q$ in that identity costs a power, by the conditional angular law of N215 (6), since each outcome has at most one winning mark and belongs to $D$. This proves (1). The proof even gives the summed absolute conditional mean bound of NRP30-tests for a fixed $q$ and the stated multiplier.

## 2. The physical common sign and an angular limit

The total mass of $J$ is $O(\alpha/v)$ by N215. On a restriction as in the statement, $W$ has limiting law dominated by a constant times circular probability. Indeed the joint law of the completed angle and $D$ is flat up to a power error by N215. Its cutoff to $E_m$ therefore charges the later high-count law by at most a constant times $\alpha^{-1}$ after conditioning. Use NDT28-phase and NHJ27-lines. In particular no masses at the strip ends occur for $W$. The power estimates of N217 place both completed highs on their scaled banks to $o(1)$ in imaginary coordinate, even under this conditioning, with no assumed tightness in the real coordinate of the replacing height.

By the recovery in N215 §§3–4 and N219 §2, delete $o(\alpha/v)$ in total to have both ends present on the actual edge at the joint stop with the same sign of imaginary part. For specificity exhaust the good bank windows for the new label $C_m$ and use the $o(\alpha)$-count cost with the additional $D$-factor of N215 (6). The old-label return issue is absent since $R'$ requires it to be low at the full $X$ contact. The recovered $C$ differs by $o(1)$ from $C_m$ on that selection. The label over $X$ differs by at most $m^{0.94}$ from $Z_m$ by N217 because the synchronized initial point is already past the final short threshold. The projections are kept distinct as in N215. The corresponding disk variables therefore have the same limiting law as the completed ones. This transfer was used only in the limit; (1) itself concerned the original completed angles.

Take any weak conditional limit on the two compact circles, using the nearest phase for disk values off the circle at finite $m$ if desired. By (1), all mixed analytic moments with both powers strictly positive vanish. Hence the integral of the product of any two continuous disk-algebra functions vanishing at zero is zero, by radial approximation by polynomials. Off the end points the inverse strip function is $B^{-1}(w)=4a_0\operatorname{arctanh}(w)/\pi$ and the two imaginary parts agree, as just proved.

## 3. Disintegration at the offset

On finite offsets $V=(W+b)/(1+bW)$ with $b=B(d)$ real, by addition of hyperbolic tangents. We first localize the mixed identity on these offsets, taking account of possible loss at either end. For any real $\xi$, choose the two disk-algebra factors
\[
  f(V)= V^p \exp(i\xi B^{-1}(V)-\epsilon B^{-1}(V)^2),\qquad
  g(W)= W^q \exp(-i\xi B^{-1}(W)-\epsilon B^{-1}(W)^2)
\]
with $\epsilon>0$. They extend continuously by zero at the two endpoints since the strip has bounded imaginary part, and vanish at the origin for $p,q\ge1$. On finite offsets the oscillatory product is $e^{i\xi d}$ by the common sign. Send $\epsilon\downarrow0$ by bounded convergence to get
\[
            \int_{\{d\text{ finite}\}}e^{i\xi d} V^pW^q=0.
\]
Fourier uniqueness gives all the mixed moment identities conditional on finite $d$, simultaneously outside a null set by countability. Subtracting these from the full mixed moments, the two remaining endpoints $V=\pm1$ have vanishing moments in $W$ of every positive order separately by using even and odd $p$. That proves uniformity in the infinite cases.

For finite $d$ put $M_j=\mathbb E(W^j\mid d)$. Multiplying $VW^j$ by $1+bW$ and using the positive mixed powers gives
\[
                 M_{j+1}+b M_j=0\qquad(j\ge1).
\]
Thus $M_j=c(d)(-b)^{j-1}$ with $c(d)=M_1$. Expanding a convergent geometric series on the circle gives (2) by uniqueness of the real measure from all its moments. Its numerator over $|W+b|^2$ is
$1+b^2+2b\Re c+2\Re((b+c)\bar W)$.
Nonnegativity is equivalent to (3), by minimizing over the circle and then squaring (the left side before squaring is positive on that ellipse). The imaginary part of $c$ need not vanish: conjugate reflection of an ensemble does not force a reflection symmetry after arbitrary earlier-history restrictions.

These kernels do not yield an immediate inconsistency. For any real $d$, take $C$ to have the strip exit law from zero and the other coordinate to be $C+d$. The formula with $c=0$ holds, and the mixed moments vanish since $(w+b)/(1+bw)$ is analytic in the disk and the second factor has zero constant term. This is a conditional-law countertest only. It is not a physical high-branch continuation across the two thresholds, which is the essential missing condition.
