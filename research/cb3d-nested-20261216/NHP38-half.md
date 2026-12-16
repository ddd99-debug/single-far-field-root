# NHP38-1. An instantaneous high-bank estimate above half order

Use the actual one-axis-puncture setting of N245, NHA37-reverse and NHA37-forward. This is not a consequence of the distributional strip law. The argument needs the derivative-price and history bounds for the original unit plane. Put \(N=2^l\) and use either independent uniform levels \(u_+,u_-\in[N,2N]\), a common uniform level, or any coupling with these two uniform marginals. The start is from a fixed compact set of ordinary marked points, for example the two real ovals with the positive law of N245. A bounded total mass is allowed. All the occupation bounds of NHA37 use only a fixed compact positive distance of the starts from zero, by the Green comparison in NHA37-clocks §2. Write \(\langle\mathbf E\rangle\) for expectation also averaged in the levels. Let
\[
        p_j(y)=-jk\,\Im y/2+\tfrac12\log N ,
        \qquad j=+1,-1.
\]
Use the genuine pair until the N245 stop \(S\), first of the four short hits or of the safety lines \(p_j=3N\). At a short hit write \(x\) for the contacting coordinate, \(j\) for its sign and \(y\) for the other coordinate. Let \(H\) denote a short hit with \(|y|>1\). Then on arbitrarily large dyadic blocks,
\[
          \boxed{\quad
          \big\langle\mathbf E\,{\bf1}_H
                    |u_j-p_j(y)|^{\,0.503}\big\rangle=o(1).
                 \quad}                                               \tag{1}
\]
The height here is the **instantaneous terminal position**, with no credit for earlier peaks. In particular, for fixed \(\epsilon>0\),
\[
   \big\langle\Pr\{H,\ |u_j-p_j(y)|>\epsilon N\}\big\rangle
                                      =o(N^{-0.503}).                  \tag{2}
\]
This does not give N245's unscaled first absolute moment. The estimate can be used with independently completed individual paths because it is a statement up to the common short stop. It is also valid without the safety stop, with the same convention of omitting the case of no short hit, as justified in §4.

## 1. A small improvement to the forward record exponent

We need the full account of preceding low records in NHA37-forward. For a free level \(q\) and either specified sign, let \(\theta_q\) be the first short hit of that sign by \(X\). Let \(T_0^*\) be N243's first cutoff at level \(2N\) for any of the four short or four distant decisions, with these same definitions of \(p_j\). Put
\[
 b_q=\left(q-\max\left\{N,\sup_{s\le\theta_q}p_j(Y_s),
              \sup_{s\le\theta_q:\,|Y_s|<1/4}a_j(X_s)\right\}\right)_+
\]
on \(\theta_q\le T_0^*\) and zero otherwise. We claim that for \(p=1.02\)
\[
                   \frac1N\int_N^{2N}\mathbf E b_q^p\,dq=o(1).       \tag{3}
\]

Here are the changes to NHA37-forward §§1–2, using its actual displacement argument NHA37-displacement. Denote its shortage index by \(s\) to distinguish it from a time. These indices are dyadic from a sufficiently large fixed \(s_0\) to \(N\). With cone cutoff \(C_0 N V\) and \(V=\log(es)\) for \(s<(\log N)^{40}\), \(V=\log N\) otherwise, use exactly the brackets \(A_{q,s},B'_{q,s}\) there. The fixed lower radius in the cone is decreased for the credit \(1/4\) as specified at the end of that proof. The strengthened area estimate is
\[
 \frac1N\int_N^{2N}\sum_s w_s\,\frac{N^2}{s^2}\,
                         \mathbf E A_{q,s}\,dq=o(1),\qquad
 w_s=\begin{cases}
   s^{p-1}V^2,&s<(\log N)^{40},\\
   1,&s\ge(\log N)^{40}.
 \end{cases}                                                        \tag{4}
\]
Indeed the sum of the smaller-range weights is at most \(C(\log N)^{0.8}(1+\log\log N)^3=o(\log N)\); the whole sum is \(O(\log N)\). The pointwise \(q\)-interval at a fixed physical base for each profile is still at most \(3s\), the stripped Green factor is at most \(C D_{2N}s/N\), and \(g_q^j<e^{-N}\) costs exponentially little. The dyadic-block overlap is unchanged because the cone radii and physical layers have not changed. Explicitly, as in NHA37-forward §1, propagation on a retained radial path into any of the later cones bounds its later logarithmic price by \(2N+C\sqrt{N'\log N'}+C\log(N'+N)\), below \(2N'/3\) when \(N'\ge8N\) is large. On the union at \(N\) one has \(D_{2N}\le C(1+\log(1/|b|))\) by the radial comparison of NHA37-clocks. Thus summation over \(N=2^l\) with weights \(1/l\) has finite cost, and the block selection giving (4) can include the earlier envelope estimates. This change of weights does not require regularity of the level surfaces.

For precision, in the proof of NHA37-forward the two retained probability bounds at shortage \(s\), before averaging, are respectively
\[
 C\,\frac{N^2 V^2}{s^3}\mathbf E A_{q,s}
      + C\,\frac{s}{N^2V^2}\mathbf E B'_{q,s},\qquad
 C\,\frac{N^2(\log N)^{20}}{s^2\min(s,\sqrt N)^2}
                         \mathbf E A_{q,s}+O(N^{-6}).
\]
They use the actual small-anchor credit on both states. The second bound only needs its first term up to \(s\le C\sqrt N(\log N)^{11}\), since above this the required displacement of NHA37-displacement exceeds the diameter of the small disk. Multiply by \(s^p\). The first smaller-range term is exactly covered by (4); its other term costs \(O((\log N)^{130}/N)\) by the integrated \(Y\)-clock estimate there. For the large range,
\[
             \frac{s^p(\log N)^{20}}{\min(s,\sqrt N)^2}\le C
\]
through the required cutoff, since \(40(2-p)>20\) and \(p<2\). This gives (4)'s bound for that part too. The discarded events with \(U_q>s\) cost \(o(1)\) in the weighted sum by NHA37-reverse (3) with exponent \(21/20>p\). The horizontal and other deleted tails are \(O(s^{-10})\) in the small range or \(O(N^{-6})\) in the large one, summable after multiplication by \(s^p\) and then \(s_0\to\infty\). The bounded positive-shortage event tends to zero as in NHA37-forward, by the finite-cone derivative estimate and the probability of reaching a fixed fraction of \(N\). This proves (3). Use the same selection for both signs and both projections.

## 2. Two estimates for the return from an earlier credit

The overshoot estimate of N245 §1 in fact gives, on the chosen blocks,
\[
 \left\langle\mathbf E\left[
        \max_{P=X,Y;\,j=\pm1}\sup_{t\le S}(p_j(P_t)-u_j)_+
                              \right]^p\right\rangle=o(1).           \tag{5}
\]
The maximum is a random variable inside the expectation. Indeed N245 bounds a positive overshoot by \(C+C W^{16}+\sup U_{u_j}\), with \(W=1+\sup_{t\le S}(|X_t|+|Y_t|)/N\). The strip of the safety cutoff gives an exponential tail for \(W\), and either coordinate reaching modulus \(cN\) has probability \(O(D_{2N}/\log N)=o(1)\) by N183, since it has not yet reached its own \(K_{2N}\). Use also NHA37-reverse (3) with exponent \(21/20\). The argument only uses the uniform marginal of the indicated threshold. We write \(\mathcal O\) for the maximum in (5).

The cutoff \(T_0^*\) may precede \(S\). For \(1\le h\le N/4\), the averaged cost in mass of \(T_0^*<S\) is at most \(2h/N+o(1)h^{-p}\). In fact a previous short level \(2N\) is impossible. A previous distant \(2N\) either has its own \(u_j>2N-h\), or \(\mathcal O\ge h\), so (5) applies. We can therefore use the earlier cutoff in (3) and in the clock argument below, without pretending that every short contact preceded it.

For a fixed orientation, the projection \(Y\) has expected real bracket in \(|Y|\le1\) up to \(T_0^*\) bounded by \(C\log(eN)\). Indeed in its planar clock it can be killed on exiting the enclosing horizontal strip \(|\Im Y|<C N\). Its occupation Green kernel on the unit disk is bounded by \(C(1+\log N+\log^+(1/|Y-Y_0|))\) for the fixed compact starting range. This follows by the strip map \(\tanh(cY/N)\) and the disk Green kernel. Integration gives the claim. Put \(\tau_a=\theta_a\wedge T_0^*\) in this paragraph. Since these stopping times are nondecreasing,
\[
 \frac1N\int_{N+2h}^{2N}\mathbf E
        \int_{\tau_{q-2h}}^{\tau_q}{\bf1}_{|Y|\le1}\,d[Y]
                         \,dq\le C h\log(eN)/N .                    \tag{6}
\]
This follows by writing the expectation as a difference of the nondecreasing bracket means at the endpoints and translating the integral. It is not a conditional bound at the last low visit. If a path travels inside this window from \(|Y|<1/4\) to \(|Y|>1\), the stochastic integral of \({\bf1}_{|Y|\le1}dY\) has two values in the window differing by at least \(1/2\), using the first subsequent crossing of \(3/4\). This assertion follows on the open disk excursions by continuity and rational-time approximation. The maximal inequality on the whole stopped window bounds its integrated probability by a constant times (6), including both real components. No adapted choice of the previous low visit is required.

## 3. A tail at each deficit

Fix \(T\ge T_1\) dyadic through \(C_*N\), where \(C_*\) is fixed large enough for the safety strip, and put \(h=T^{0.495}\). Then \(2h<T\) and \(h<N/4\) for \(T_1,N\) large. We estimate \(H\) with \(q-p_j(y)>T\), where \(q=u_j\) and \(X\) is the contacting coordinate of the specified sign.

The ranges \(q<N+2h\) and \(T_0^*<S\), and the event \(b_q>h\) where it is applicable, together cost
\[
                  O(h/N)+o(1)h^{-p}
\]
by (3), (5) and the uniform marginal of \(q\). On the retained paths \(S=\theta_q\le T_0^*\) and \(q>N+2h\) up to null endpoints. Either a previous low visit had short value at least \(q-2h\), or \(p_j(Y)\) has reached \(q-h\) by \(S\). Indeed the credit \(N\) cannot suffice, and a supremum of low short records at least \(q-h\) supplies an actual visit above \(q-2h\). In the first case, (6) applies because at contact \(|y|>1\).

For the second case stop \(p_j(Y)\) at its first attainment of \(q-h\) by \(S\) and again at \(S\). Let \(A\) be the event of the former attainment. This bounded stopped martingale gives the exact identity
\[
     \mathbf E\,{\bf1}_{A}(q-p_j(Y_S))_+
        = h\Pr(A)+\mathbf E\,{\bf1}_{A}(p_j(Y_S)-q)_+ .
\]
Use the full event \(A\) before restricting to the desired contact order. Averaging and applying (5), the probability of the indicated deficit is bounded by \(C h/T+o(1)/T\). This avoids a charge for a possibly long motion after the peak. Altogether, summing the four orientations, the averaged tail is at most
\[
             C\frac{T^{0.495}\log(eN)}{N}
             + o(1)T^{-0.5049}
             + C T^{-0.505} + o(1)T^{-1}.                           \tag{7}
\]
The bounded-deficit event on \(H\) has mass \(o(1)\): the angular low-to-high exclusion N245 §4 or the finite-band part of NHA37-01 excludes \(1<|y|<c N\) up to averaged mass \(o(1)\), and the probability of reaching \(cN\) tends to zero as above. Equivalently at a bounded deficit one already has \(|y|\ge cN\).

Multiply (7) by \(T^{0.503}\) and sum over the dyadic range. The first term costs \(O(N^{-0.002}\log(eN))\). The other three terms have convergent tails as \(T_1\to\infty\). The opposite excess is controlled by (5). This proves (1), including arbitrary coupling of levels with the indicated marginals.

## 4. Removing the safety cutoff and reading the square root

By (5), the probability of a safety stop is \(o(N^{-p})\). For the actual motion continued to the short stop alone, the maxima of \(|X|+|Y|\) have moments of each fixed order \(a\) bounded by \(C_a N^a\). Indeed the history bound and strip argument NLG37-3 (2) apply unchanged with the upper short bound \(e^{2N}\) on either sign. They give \(C\exp\{-cR/(N+\sqrt R)\}+C e^{-c\sqrt R}\) for the tail at \(R\ge C_*N\) after increasing \(C_*\). This also proves almost sure finiteness and permits removal by compact exhaustion, as in N183. Hölder with exponent four on the additional term of degree \(0.503\) on the cutoff event gives \(O(N^{0.503})o(N^{-3p/4})=o(1)\), proving (1) for this stop as well.

There is a useful linearization consequence. Set \(h_j(q)=-j(2q-\log N)/k\), and \(y^\flat=\Re y+i h_j(q)\). For either continuous determination of the terminal square root, one may choose the nearer sign of \(\sqrt{y^\flat}\). Then
\[
 \min_{\pm} |\sqrt y\mp\sqrt{y^\flat}|\le |y-y^\flat|^{1/2}.
\]
This follows by multiplying the two distances. Consequently, on \(H\), the root error tends to zero in the averaged \(L^{1.006}\) norm. The sign of the root need not be fixed globally for this bound. It also implies vanishing of the error after multiplication by any family uniformly bounded in averaged \(L^r\) with \(r\ge1.006/0.006\), by Hölder. Critical \(H^1\) angular multipliers need a different estimate. A rare deficit of order \(N\) with probability \(1/N\) is still compatible with (1) and can contribute to the unscaled first moment in N245. Neither an exclusion of such deficits nor a conclusion on \(L_n\) follows here.
