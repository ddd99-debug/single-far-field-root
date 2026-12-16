# NHA39-3. Starts and simultaneous block estimates for the true single-sign prices

Throughout this note the physical single-puncture alternative of R2243, N119 and N183 is assumed. Let \(N=2^j\), let \(q\) range uniformly over \([N,2N]\), and use one physical sign \(\sigma\) at a time. The first short test is \(J_\sigma\) of N243 on \(1\le|t|\le2\) on both radial marks. Write \(a_\sigma=\log^+ J_\sigma\) with the cutoff of N243, and \(K_q=K_q^\sigma\), \(g_q,\Phi_q\) for its filled compactum, positive exterior Green function and exterior parameter in the unit disk normalized at infinity. Let \(\ell_q,d_q\) be the physical radius and logarithmic capacity. By the maximum principle and the fixed test from N183 these are full continua, \(d_q\asymp\ell_q\), and \(D_q=1+\log(1/\ell_q)=o(\log q)\). Reflection gives equal values for the two signs. The unbounded-slope input in N119 and the actual continuation in R2243 are needed for this conclusion. No finite-power lower bound for the radius is being assumed in a different alternative.

## Starts

The results below apply to any of the following positive laws, of bounded total mass.

1. An arbitrary single genuine marked start or a law with both projections in a fixed compact punctured annulus. The projections on the relevant component must be nonconstant. Critical starts give Brownian projections by time change as well.
2. The absolute outer and swept inner start laws in NLP39-02, including the case when the one puncture is the inner pole. A single prescribed other real-axis pole, distinct from the puncture, is also permitted as in case 1. No Brownian start at the puncture itself is made or needed.

The precise requirements here are uniformly bounded initial projected positions, both short prices and the two conical entry prices \(o(N)\), and marginal domination for nonnegative path uses by fixed compact exterior starts up to the corresponding gate, allowing the initial addition of a planar prefix. These conditions suffice separately on both projections.

For completeness in case 2, on the true meridian \(x_s=\phi(s)+e\delta+is,\ y_s=\bar x_s\) of NLP39-01, with \(e\delta\) measured into the exterior, \(Z=\sqrt{x_s-y_t}\,U_\sigma(x_s,y_t)\) satisfies
\[
       |Z_{st}|\le (1+C R^2)(k^2/4+1/[4(s+t)^2])|Z|
       \quad(0<s\le t\le R).
\]
This uses the mixed equation and \(\phi'(s)=O(s)\). The diagonal data and first partial derivatives cost \(C\sqrt{s}\) and \(C/\sqrt{s}\) by the true exterior regularity. Twice integrating from the diagonal gives a uniform bound on \(\sup|Z|/\sqrt t\), first on \(s\ge s_0>0\) and then as \(s_0\downarrow0\). Indeed \(\int_0^t\sqrt v\int_0^v(u+v)^{-2}du\,dv=\sqrt t\), giving a factor \((1+C R^2)/4\) in that norm, plus \(O(k^2R^2)\) from the regular term. Use \(R\) fixed sufficiently small. Transmit the bounded trace at \(t=R\) around the fixed short annulus with one extra turn by integrating the mixed equation on the product of the near \(x\)-arc and a bounded-length \(y\)-path at radius \(\ge R/2\), as in NLP39-01. The two integrations have bounded kernel and the two factorials from their natural orders. Thus \(J_\sigma\) is uniformly bounded on the exterior at the pole, also on the lower half, by boundary limits and the argument for \(\delta>0\). Every high original short compactum is contained in the inner solid meridian with this possible boundary point. The same bounded trace on the finite real meridian arc used as forcing in the \(H\)-equation below gives \(P_M\le C\sqrt M+C\log N=o(N)\) initially, uniformly even on the swept part approaching the omitted pole.

To dominate a marginal from the inner starts, prepend in that coordinate the planar path from the outer meridian stopped on hitting the inner meridian, with the nonnegative dominating sweep law. Conditional on the starting point of the genuine joint path, the projected future up to any earlier stop can be continued as ordinary Brownian motion; compose them using the ordinary stopped path law. The prefix is not asserted to be on the joint normalization. The prefix avoids every actual \(K_v\) at the high levels under consideration, apart from a polar event. This gives the full angular density bound for hits of \(K_v\) or for completion from any earlier stopping time. It gives the bound \(C g_v\) for the occupation density in a sufficiently small fixed disk by marginal completion to \(K_v\). For a compact start separated from that disk, this latter bound follows by first hitting a fixed intervening circle with bounded density. The Green density from its uniform law in the disk is a constant times \(g_v\), by the circular mean outside the disk of the kernel with pole at the point being tested. The same argument dominates histories of nonnegative maxima and the projected alternating hit counts of NHA39-4. Any first visit to a small Green depth can be taken to be time zero when appropriate. Only the true unprefixed motions are used in joint comparisons, the safety strip and the two-clock estimates. The sweep never charges the puncture. In particular no lower bound on the initial nonzero axis separation is necessary for this **high** branch.

## Radial estimates and selection

Put \(D=D_{2N}\),
\[
 \Delta_j=\log(d_{N/2}/d_{2N}),\qquad
 \Gamma=\max(N^{-1},C_*\sqrt{\Delta_j}),\qquad
 p_*=21/20.
\]
Use both cones and prices \(P_M\) of NHA39-1, without restriction to \(W\) and with a fixed cutoff to zero outside the small parameter disk. For any \(\epsilon>0\) sufficiently small compared with some fixed \(\alpha>0\), we may choose arbitrarily late dyadic blocks with
\[
 \begin{split}
 &\Gamma=o(e^{\epsilon D}/\sqrt j),\qquad
             \Gamma(1+\log(j/D))=o(1),\\
 &\langle B_q\rangle=o(e^{-\alpha D}/j),\qquad
             A_j=o(e^{-\alpha D}/j).                                 \tag{1}
 \end{split}
\]
Here the brackets mean \(dq/N\), \(B_q\) is the boundary \(p_*\)-moment of the nonnegative harmonic majorant \(U_q\) below, and \(A_j\) is the area sum (both signs and cones) of
\[
        \{N/2\le P_M\le3N,\ g_{2N}\ge e^{-N}\}.
\]
The same selection includes the radial moment bound below on the adjacent lower block, and the small-\(L_N\) conclusion of N254 if its hypotheses are met.

First, the telescoping sum of the boundedly overlapping \(\Delta_j\) up to \(J\) is \(o(J)\) since \(D_{2^{J+1}}=o(J)\). Write \(F_j=1+\log(1/d_{2^{j+1}})\), so \(\Delta_j=F_j-F_{j-2}\) and \(F_j=D+O(1)\). For fixed positive \(\epsilon\),
\[
  \sum e^{-2\epsilon D}\Delta_j<\infty,\qquad
  \sum_{j\le J}(1+\log(j/D))^2\Delta_j=o(J).
\]
The first follows by comparing a decreasing exponential at each upper endpoint with its integral. For the second use \((1+\log(CJ/t))^2\) at the upper endpoint instead and integrate from 0 to \(o(J)\), counting each increment at most twice. Finite exceptions contribute \(O((1+\log J)^2)\). Thus \(j e^{-2\epsilon D}\Gamma^2\) is summable in the weight \(1/j\), and \(\Gamma^2(1+\log(j/D))^2\) has vanishing ordinary mean and hence vanishing weighted mean.

For the boundary moment we detail the exponential-weight issue of NHD38-depth. Along a radial ray of \(\Phi_q\), set \(h=q-\log J_\sigma(\Phi_q)\) near the boundary and \(A(\theta)=\int_{1/2}^1|\Phi_q'|^2 dr\); its angular mean is bounded by univalence. The superharmonic deficit is \(\ge c q(1-|z|)/D_q\) in this annulus by Green interpolation. Use the retained boxes of NDT28-area §§1–2 at dyadic deficits \(m\le q^{3/4}\), first depth \(v=2^{-l}C D_q m/q\), and subdivisions \(u=2^{-a}v\). The proof of (4) there uses the Poisson lower bound at earlier radial depths and the positive superharmonic mean on finitely overlapping disks at comparable depths. Thus for the retained interval \(I\), subdivided averages \(h_J\) on depth-\(u\) boxes obey
\[
             \sum_{J\subset I}h_J |J|\le C m |I|,
             \qquad h_J\le C m2^a .
\]
Write \(b_a=u\sup|\Phi_q'|\) on each box, extended by zero off the retained intervals, and truncate to \(b_a[B]\) where \(h_J\le C m 2^a/B\). For any fixed \(0<c<2\) the bound
\[
 \int e^{cD_q}\frac q{D_q}\int b_a[B]^2\,dm_\theta\,dq
                      \le C_c 2^{-l}m^2/B                            \tag{2}
\]
holds over all large \(q\) in this range. By distortion at least half of a retained box gives the squared area bound after enforcing \(0\le q-\log J_\sigma(b)\le C' m 2^a/B\). The angle factor is \(O(u)\). The physical image lies at \(|b|\le C\ell_q\), so \(e^{cD_q}\le C|b|^{-c}\). At each \(b\) the eligible \(q\) values cost length at most \(C' m2^a/B\), since the test is fixed across levels. This proves (2) by integration. If the lower cutoff on \(q\) tends to infinity, the factor \(C_c\) can be replaced by a quantity tending to zero because this physical disk shrinks.

For \(a'<a\), split \(b_a\) at \(B=2^{(a-a')/2}\). Cauchy–Schwarz in (2) gains \(B^{-1/2}\) on the retained part. The omitted subintervals inside each coarser cell at \(a'\) have relative measure at most \(C2^{-(a-a')/2}\) by the sum of \(h_J\) above. Since \(b_{a'}\) is constant there, another Cauchy–Schwarz gives the same gain. Now take the first \(P=\lceil12(\log_2\log q+l+\log_2 m+1)\rceil\) subdivisions and beyond them retain \(b_a[2^{a/2}]\). Call the resulting sum \(B_{ml}\) and the omitted tail \(T_{ml}\), defining \(R_0=q(\sum_{m,l}B_{ml}^2/m^{5/2})^{1/2}\), \(R_1=q\sum_{m,l}T_{ml}/m^{5/4}\). The retained tail has summable squared-norm square roots by (2). The first terms have squared cost \(O(2^{-l}m^2(1+P))\) up to any fixed upper level, taking its \(P\) value and using the cross-term gain. The small-disk improvement and summation in dyadic \(m\) give \(\int^{L}e^{cD_q}\mathbf E_\theta R_0^2\,dq/(qD_q)=o(\log\log L)\). Each omitted summand of \(R_1\) has squared integral in this weighted measure bounded by \(C2^{-l}m^{-1/2}\). Its support in the unweighted \(dq/(qD_q)\) times angle has mass at most \(C2^{-5a/12}\), by \(a>P\) and the angular estimate \(C2^{-a/2}\). Hölder between these bounds and summation in the \(8/5\) norm give
\[
 \int^L e^{(4c/5)D_q}\,\mathbf E_\theta(R_0^2+R_1^{8/5})\,
                                      \frac{dq}{qD_q}=o(\log\log L).   \tag{3}
\]
The ray length from any eligible point of deficit \(\le m\) to the endpoint is bounded by \((R_0+R_1)m^{5/4}/q\) a.e. This uses the full untruncated sum. In all these area estimates \(m_\theta\) denotes normalized angle measure, not a label count.

For clarity, the propagation producing the boundary majorant uses the exact mixed equation in NHA39-1 and a compatible anchor at \(t=1\), with \(G(1,b)\) bounded by \(J_\sigma(b)+C\). Writing \(G(t,b)=G(1,b)+\int_1^t H\), the homogeneous propagator in \(b\) over physical endpoints \(b_0,b_1\) has norm at most \(C\exp(C\sqrt{L|b_1-b_0|})\) on the two-turn strip \(1/4\le |t|\le L\). This follows by ordered integrations in \(b,t\) giving \(\sum (C L |b_1-b_0|)^m/(m!)^2\), using the straight segment for the holomorphic homogeneous coefficients, and paths from 1 in the logarithmic \(t\)-strip of length \(O(L)\). The forcing is still integrated along the actual physical path. The entrance at disk radius \(C_0\ell_q\) lies in a fixed punctured annulus, with initial log bound \(O(\sqrt L+\log L)\) from R2243. The radial segment until radius \(1/2\) has bounded length and deficit at least \(c q/D_q\). Thus, for \(v\ge1\), over \(1/4\le |t|\le Nv\), \(Ne^{-q}|H|\) has early contribution bounded by
\[
 C(1+\sqrt A)\exp(-c q^{3/4}+C\sqrt{Nv}+C\log(Nv))
\]
from that segment and all remaining deficits above the last dyadic cutoff. For the remaining portions write \(R=R_0+R_1\); the length bound applies to both the total included path length and displacement from each point to the terminal point. The new contribution is bounded by
\[
 C R\sum_{m}m^{5/4}\exp(-m/2+C\sqrt{vR}\,m^{5/8})
                         \le C R\exp(C(vR)^{4/3}).
\]
Define \(V_N=\log^+\sup_{|t|\ge1/4,\,\rm turns} (N |H(t,b)|e^{-\max(1,|t|/N)^{16}})\). After damping the positive boundary excess \((V_N-q-C)_+\) has \(p_*\)-moment \(B_q\le C\mathbf E_\theta(R_0^2+R_1^{8/5})+O(e^{-c'q^{3/4}})\). Indeed \(16p_*/11<8/5\) and the early term is absorbed using \(\mathbf E_\theta A\le C\). Its Poisson extension \(U_q\) bounds the same positive excess in the small disk exterior to \(K_q\). To justify comparison extend by zero across the fixed small physical circle, where the compact bound is \(O(N^{16/31}+\log N)\). For fixed \(q\) the radial supremum is dominated by \(C_q+C\log(1+A)\) by integrating along the full ray with bounded forcing. Hence Poisson comparison follows by radial domination. In particular \(\mathbf E\sup U_q^{p_*}\le C B_q\) with the starts above.

Equation (3) implies
\[
 \sum_{j\le J}\frac{1}{j}
       j e^{\alpha D}
       \left\langle B_q+\mathbf E_\theta(R_0^2+R_1^{8/5})\right\rangle
                                                        =o(\log J)
\]
for small \(\alpha>0\). Here \(D\le C D_q\) by convexity of the radial maximum of \(\log J_\sigma\) in \(-\log|b|\) and concavity of its inverse past any sufficiently large level; this follows by the annulus maximum principle for the subharmonic log maximum over the turns. Absorb the factor \(D_q\) in the exponential weight. The same vanishing weighted mean holds on the adjacent lower block with \(dq/N\) and a decreased exponent.

For the area quantity \(A_j\), a parameter with \(g_{2N}\ge e^{-N}\) is reached by a radial exterior path of length \(O(1+N)\) with this sign's short pressure at most \(e^{2N}\). The terminal length before that Green level follows by the derivative bound \(C/(1-|z|)\) on \(1/2\le|z|<1\) from boundedness, and the earlier length by the expansion and distortion near the pole. Propagate to any later cone \(M'\) to get \(P_{M'}\le 2N+C\sqrt{N'j'}+C\log(N'+N)\), less than \(N'/2\) for \(N'\ge8N\) large. Thus the contributing physical sets overlap boundedly in \(j\). Propagation from the fixed surrounding physical circle on a straight radius to a point with \(P_M\ge N/2\) requires \(J_\sigma\ge e^{N/3}\) somewhere on that segment. Hence \(|b|\le\ell_{N/3}\) there. As above \(e^{\alpha D}\le C|b|^{-c}\) for small \(\alpha\), so \(\sum e^{\alpha D}A_j<\infty\) by physical area integration. This proves the desired weighted mean for \(j e^{\alpha D}A_j\).

Combining, all nonnegative normalized errors in (1) (squared when appropriate) have mean tending to zero for the weights \(1/j\). N254 gives \(\sum_{J/2\le j\le J} L_{2^j}=o(J)\); on first summing dyadic \(J\)-intervals, this gives \(\sum_{j\le J} L_{2^j}/j=o(\log J)\). Thus simultaneous sequences with every error, including \(L_N\), tending to zero exist by weighted averaging. Adjacent-block shifts for the radial estimates are permitted by the same calculation. This selection does not require any assertion about the unscaled low defect at **every** index, or about whole dyadic blocks of \(q\) already being favorable pointwise.

## Consequences used below

Take one of these simultaneous sequences. From the normalized conformal inclusion \((\Phi_{2N})^{-1}\circ\Phi_{N/2}\), Schwarz–Pick applied after removing its zero at 0 gives \(|F(z)-z|\le2\Delta_j/(1-|z|)\) since \(F'(0)=e^{-\Delta_j}\). Rouché on \(|z|=1-\Gamma/4\) then gives \(g_q\le g_{2N}\le\Gamma\) on \(K_{N/2}\) after increasing \(C_*\). At \(g_q=2\Gamma\), inward radial propagation costs at most \(N/2+C\sqrt{Nj}+C\log N\) because the path stays outside \(K_{N/2}\) and its length is \(O(1+\log N)\). The same bound holds outside that Green level in the small disk. At the terminal boundary the normalized cone norm gives \(P_M\le q+C(1+(M/N)^{16}+\log j)+U_q^*\), where \(U_q^*\) is the boundary excess. Comparing on the annulus \(0<g_q<2\Gamma\) gives
\[
   P_M\le q+C L_M+U_q-cNg_q/\Gamma,\qquad
                         L_M=1+(M/N)^{16}+\log j .                   \tag{4}
\]
Use subharmonicity of the log norm and the same radial domination as before; the small spatial cutoff is identically one in this annulus. On \(g_q\ge2\Gamma\) the price is \(<3N/4\).

At a single-sign threshold \(v\in[N/2,2N]\), each label \(1<|Y|<N^{1/3}\) above a contact requires \(R_0+R_1\ge cN^{2/3}\), apart from radial angles with \(A>N^8\), of measure \(O(N^{-8})\). Indeed for \(S=\max(2,|Y|)\le c v/(1+R_0+R_1)\), propagate the same estimates on the cone of test radius \(4S+8\). After integrating in the test height over length \(O(S)\) the late terms cost
\[
    C(SR/v)\sum_m m^{5/4}\exp(-m/2+C\sqrt{SR/v}\,m^{5/8})<1/4
\]
relative to \(e^v\), by fixing \(c\) small. The early terms are exponentially small on the retained angles. The pure plane at the genuine label and at the short test contributes \(O(\sqrt{S} e^{C S-v})=o(1)\). This contradicts the maximizing short value at that angle, using the path on both turns. Consequently, for any deterministic shift \(0\le b\le N^{7/10}\), \(v=q-b\), the mean angle measure of these intermediate contacts is \(O(N^{-8})+o(N^{-16/15})\), by (3) and the adjacent-block selection. The estimate is uniform in such shifts and concerns all labels at the angle.

Finally let \(S\) be the safety-stop motion of N245 with other threshold at most \(2N\), and \(p(Y)=-\sigma k\Im Y/2+\tfrac12\log N\). The previous majorant gives
\[
          \left\langle{\bf E}\sup_{t\le S}(p(Y_t)-q)_+^{p_*}
                                                     \right\rangle=o(1).
\]
In fact a positive excess requires \(|Y|\ge cN\), and hence \(X\) is small by R2243. The actual plane at the label gives \(|G(Y,X)|\ge c'e^{p(Y)}\). Integrating \(H\) from the compatible short anchor costs at most \(C W e^{q+C+CW^{16}+U_q}\) for \(W=1+\sup|Y|/N\), and the short anchor is at most \(e^q+C\). The safety strip gives a uniform exponential tail for \(W\), and the probability of reaching this fraction of \(N\) before the \(2N\) short gate is \(O(D/j)=o(1)\) by Green sampling from bounded starts. Use the \(p_*\)-moment of \(\sup U_q\). This proves the assertion, including the full horizontal tail and any smaller earlier stops. This argument uses only averaging in the threshold of the indicated sign.

The analytic assumptions in this note are those of the indicated physical one-puncture alternative and original fixed pure waves; no extension of a mixed wave satisfying the same large-height anchor is asserted.