# NCY43-16. Interior real motion forces a strictly negative fluctuation

Retain NCY43-14–15. Almost surely on the multiple-pole event $E$, eventually at every start with $I_j=0$,
\[
                         \Pr_j\{Z_j\le -c\}\ge c'                    \tag{1}
\]
for fixed positive constants. The role of the interior probe is that a large derivative at that point has one of the two signs. Both signs can be tested from the interior with probabilities bounded below. The proof uses the projection of the tagged pole for ordinary interval probabilities and uses **all** symmetric moment tests to avoid division by a branching determinant in the subharmonic comparison.

For clarity take the case where the current real record is the upper one, with tagged interval $[-V,U]$, width $W$ and running depth $b$. The other orientation is obtained by exchanging the labels of the sides. Let $A_-= -V-\theta W$ be the scheduled next lower target. Draw an independent $\theta'$ with the same law for the extra upper target $A_+=U+\theta'W$. These are the tiny randomized extensions of NCY43-14, of order $e^{-4L}W$. Let $P$ be the first hit in the tagged real coordinate of a level uniformly chosen between fractions $0.45,0.55$ of $[-V,U]$. It must be passed before the scheduled lower line. We shall also test the prior upper extension to $U+\alpha W$ where $\alpha=1/200$ is fixed. For large $L$, $\theta'<\alpha$.

## 1. From the starting contact to the interior

In ordinary Brownian motion the probability of hitting $P$ before $U+\alpha W$ is at least $\alpha/(0.55+\alpha)$. The past width was attained at the starting point, so no new condition on the past minimum is needed. Apply the cutoffs of NCY43-15. Their total predicted loss up to this test is $o(1)$ in either law. For the radial and lower tag cuts this follows from the explicit interval estimates there; for other labels and killing use the eventual absence up to the scheduled lower contact. One may stop additionally at depth $1.1 b$. If this happens before $P$ and before $U+\alpha W$, count it as a first success for this paragraph. On the event of reaching $P$ instead, the differential lower bound
\[
                         \max(u_+,u_-)\ge 0.99 b                    \tag{2}
\]
holds except for a loss with prediction $o(1)$ in either law. Indeed the starting condition $I_j=0$ includes separation, the probe lies before the scheduled contact, and the estimates of §3 of NCY43-14 apply up to the indicated cutoffs. The inverse estimate at this independent uniform probe and the no-discriminant-loss test were proved there for these paths. The possible failures of (2) on these observed ranges are eventually absent on $E$, giving summable predictions in the tagged law. In ordinary law add the $O(\log n/n)$ change-of-measure loss up to the cutoff.

## 2. From the interior to either signed line

After reaching this favorable probe continue until the first of $A_\pm$, or depth $1.1 b$, or the other cutoffs. Count an earlier depth hit in §1 as already completed. The two targets are absolute levels fixed by the initial record and the independent random numbers, not redefined after a return. In freely continued ordinary Brownian motion each of the two targets would be first with conditional probability at least $0.4$ from the probe. This assertion is valid with the random numbers revealed. On reaching a target before increased depth, the corresponding signed $u$ is at most $e^{-2L}b$, up to adverse randomizations and eventually absent failures of (7) of NCY43-14. For the upper target there is one detail: it could have already been reached before the interior probe, since only the wider upper line $U+\alpha W$ was used in §1. We deal with this detail by using a **fresh upper level beyond the attained maximum at the probe**, as follows.

Let $U_P$ be the earlier real maximum up to $P$, on the paths from §1 still in the strip. Replace $A_+$ in this second test by
\[
                           U_P+\theta' W .
\]
This choice uses a fresh randomization, independent of the path to $P$. It adds at most $2e^{-4L}W$ above $U+\alpha W$; take the wider final cap $U+2\alpha W$. The ordinary chance of either side from $P$ is still at least $0.4$. The lower target is unchanged and was not previously hit. For the upper target all requirements of the signed estimate are unchanged: the previous record is now $U_P$, the test extends it by at least $e^{-4L}W$, and the lower start within that advance is after $P$. Conditional on the full path and all earlier levels including the probe, the bad real-level choice costs at most $e^{-2L}$ by the same monotone truncation estimate. In the inverse derivative estimate the range of the real level still has length $e^{-4L}W$, so the same proof applies. In fact only the signed **upper** bound is needed at these two contacts. On any subevent reaching this upper target first, it is before the scheduled lower target, hence all previous radial and clock controls apply. One can include the violation indicator for this additional test among the eventually absent tests in NCY43-14. This justifies the extra test without assigning the signed estimate to a second visit of an old level.

Choose at the probe a sign satisfying (2). The observable $u_h$ of this sign is bounded above by $1.1 b+O(n)$ at all stopped positions. In ordinary law apply subharmonic sampling from the probe, with fresh upper level fixed if already drawn, then average. If the favorable probe has ordinary probability $p$, let $p_d$ be the probability of a depth hit in this second part before either signed line, and $p_{\rm loss}$ the unconditional probability of any lost predictions, adverse choices or other cutoffs in this part. The latter is $o(1)$ from the initial contact, except for the depth test itself. To justify this unconditional usage, for adverse choices (6) applies in the tagged law conditional at the initial contact (the upper test first conditions on the path and on the earlier draws). The cutoff comparison of NCY43-15 transfers the bound for a failure **observed at a line** to the ordinary law, with additive $o(1)$. Thus no assertion of a small conditional failure probability at every particular probe point is required.

Complete the ordinary real Brownian coordinate after earlier stops. The probability of a successful hit of the *chosen* sign is at least $0.4p-p_d-p_{\rm loss}$. Sampling therefore gives
\[
       0.99 b\,p\le (1.1 b+O(n))(0.6p+p_d+p_{\rm loss})
                                      +e^{-2L} b\,p .
\]
Consequently $p_d\ge 0.25p-o(1)$. Adding the possible earlier depth success in §1, a proportion bounded below by a fixed positive constant has reached depth $1.1 b$ without crossing either the scheduled opposite target or $U+2\alpha W$. Every argument used here is on a bounded stopped domain with the high moduli buffered, a finite log-depth cap and the earlier chart cutoffs. Compact exhaustion and completion of the ordinary real coordinate justify the interval estimates independently of any global analytic path selection.

## 3. Freezing the width gain

At the attained depth, the current tagged real part lies between $A_-$ and $U+2\alpha W$. The ordinary conditional probability of reaching $A_-$ before $U+4\alpha W$ is therefore at least $2\alpha/(1+4\alpha+\theta)$. The future ordinary tests can be stopped at the earlier cutoffs, but not at the previous depth cutoff, which has now served its purpose. The loss from earlier chart termination, other labels or tag cutoffs is $o(1)$ in the original ordinary probabilities by NCY43-15. This is again an integrated estimate from the switch start. Thus with conditional probability uniformly bounded below from that start, also after changing back to the tagged law, the switch is completed with
\[
                Y_j\ge\log 1.1,\qquad X_j\le \log(1+4\alpha+\theta).
\]
On $Y_j<L$ the next missing-indicator probability is $o(1)$ by §3 of NCY43-15. On $Y_j\ge L$ the truncation still pays for either value of that indicator for large $L$. This proves (1), for example with $c=0.04$. The small probability constant depends on the specified interior and outer test fractions, not on a quantitative prediction rate for the original terminal event.

The proof uses the ability to add a fresh real **record** on the old side after an interior excursion. Counting returns to a fixed line instead, without the preceding pressure budget, would not give the small upper differential there.