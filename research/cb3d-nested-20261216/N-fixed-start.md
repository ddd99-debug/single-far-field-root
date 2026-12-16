# N142. From an arbitrary fixed opposite point to the whole-fiber gap

This note continues the unresolved physical single-puncture alternative of R2243 and NRS-9. It eliminates the horizontal-start assumption of N140 and allows the lower height cutoff to shrink almost to the scale of the shrinking target. No local finiteness of the projection at either puncture is used. The assertion concerns a common family of **projected first-hit distributions** and all joint roots over each sampled point, including what is obtained from the actual real walls.

Use \(a=z+i\rho,\ b=z-i\rho\) in one of the two orders. In the notation of R2243 and N119, \(X=1/b,\ Y=1/a\) and the original radius is a determination of \(\sqrt{ab}\). Below \(t\) is a variable first height in place of \(a\). Write \(A\) for the null series and \(L(r)=\log\max(e,\max_{|X|=r}|A(X)|)\). It is assumed we are in the unresolved growth case, so \(L(r)/r^p\to\infty\) for every fixed \(p>0\), by N119 and NEG-01. Fix
\[
                   0<h_0<h_1<1,\qquad K>2h_1/k,\qquad 0<e<1/2 .
\]
The parameter \(e\) denotes a fractional margin in this note. There are radii \(r\to\infty\), \(\ell=1/r,\ s=L(r)\), and nested compact targets \(B_{s,n}\) containing 0 with
\[
  \ell\le\max_{B_{s,n}}|b|\le(1+e/4)\ell,\qquad
                         h_0s\le n\le h_1s.
\]
Use integer \(n\), uniformly and independently selected in this range. Each target contains a continuum from 0 to modulus \(\ell\). Run planar Brownian motion in \(b\) from **any fixed \(b_*\ne0\)** to its first hit of \(B_{s,n}\). Denote the hit by \(b'\). With probability tending to one the following conclusion holds up to errors tending to zero in probability. There is one sign \(\sigma\) at that hit such that, simultaneously for every joint first height \(a\) there with
\[
                            (1+e)\ell<|a|<K s ,
\]
one has
\[
 \begin{split}
  -\sigma k\Im(a+b')/2+\tfrac12\log|a-b'| &=n+o_{\Pr}(1),\\
  \frac{\sqrt{a_1-b'}}{\sqrt{a_2-b'}}
       \exp\!\left(\sigma ik(a_1-a_2)/2\right)&=1+o_{\Pr}(1)             \tag{1}
 \end{split}
\]
for any two such points with their respective radial determinations. In particular there is a whole gap from \((1+e)\ell\) to \((2h_0/k-o(1))s\) with no joint point in it. The square roots in the ratio are transported on the two-turn cone from the same \(b'\). One may let \(e\downarrow0\) along a diagonal subsequence. This result gives no assertion that there are two roots, or any roots, on the high side of the gap. It allows roots with both coordinates small.

## 1. Choice of scales and the functions defining the targets

Choose \(\lambda=(1+e/8)^{-1}\). There are arbitrarily large radii with \(L(\lambda r)=o(L(r))\) along a sequence. Otherwise a fixed lower ratio would give a polynomial upper bound by iteration. In particular \(r=s^{o(1)}\) on the chosen sequence.

For the two physical scattered fields write \(S_\sigma(t,b)\) for their unweighted values. On the double cone
\[
                 \mathcal A=\{(1+e)\ell<|t|<Ks\}
\]
these are analytic even at \(t=b\) on both determinations by the convergent series of R2243. Put
\[
 G_\sigma=\sqrt{t-b}\,S_\sigma,\quad
 H_\sigma=\partial_tG_\sigma,\quad
 W_\sigma=(t-b)\partial_t S_\sigma+S_\sigma/2 .
\]
Thus \(W_\sigma=\sqrt{t-b}\,H_\sigma\) where a branch is fixed. Only \(W_\sigma\) and \(|G_\sigma|\) are used to define the levels. Divide the radial range into successive intervals with ratios between 2 and 4, for example use dyadic intervals and merge the last short one into the preceding interval. Write \(\mathcal A_q\) for each resulting double annulus with inner radius \(q\), and \(\|f\|_q=(q^{-2}\int_{\mathcal A_q}|f|^4dA)^{1/4}\). Set
\[
 J(b)=\max_\sigma\left[\sup_{\mathcal A}|G_\sigma|+
                              \sum_q\sqrt q\,\|W_\sigma\|_q\right].
\]
It is continuous subharmonic in the punctured disk \(0<|b|<\delta=\ell^{3/4}\). This follows by the holomorphic norm inequality and the subharmonicity of \(|t-b|^{1/2}|S_\sigma|\) including its zero at \(t=b\), using continuity and compactness on the closed annuli. The supremum can include the boundary by continuity. Monodromy in \(b\) permutes the cone determinations, preserving the entire expression.

We claim
\[
 \sup_{(1+e/4)\ell\le |b|\le\delta}J(b)\le\exp(o(s)),
          \qquad
                 \max_{|b|=\ell}J(b)\ge\exp(s-o(s)).                 \tag{2}
\]
For the upper bound, \(X=1/b\) and \(Y=1/t\) both have modulus at most \(r/(1+e/4)\), even allowing sufficiently small fixed relative changes of \(t\). In R2243 (N2) in the two reciprocal variables the homogeneous polynomial in degree \(m\) has the form
\[
 c_m\sum_{j=0}^m(C_j C_{m-j}/C_m)X^{m-j}Y^j,\qquad
              C_j=4^{-j}\binom{2j}j ,
\]
with reflected coefficients for the other sign. Cauchy at \(\lambda r\) and the fixed ratio gap absorb all polynomial factors in \(m\). The radial multiplier has bound \(\exp(2k\sqrt{|tb|})=\exp(o(s))\); division by the radius and all the norm weights cost at most powers of \(s\). Use Cauchy on fixed relative circles in \(t\) for the first derivative. This proves the upper bound. For the lower bound take \(b=1/X\) with \(|A(X)|=\exp s\) and any fixed \(t\) of modulus 10. The sum of the polynomial and radial multipliers in (N5) gives \(A(X)(1+o(1))\) for the first sign. For example, use the disk multiplier argument of N119 with cutoff \(\lfloor s/(4\log r)\rfloor\), \(|k\sqrt{tb}|^2=O(1/r)\) and \(|b/t|=O(1/r)\). Lower degrees cost \(\exp(s/3)\), and the high-degree multiplier converges in disk norm to 1. Removing the radial factor and inserting the weight gives (2).

Define \(B_{s,j}=\{0\}\cup\{0<|b|\le\delta:J(b)\ge e^j\}\) for \(\lfloor h_0s/3\rfloor\le j\le\lfloor h_1s\rfloor\), where \(e^j=\exp(j)\) in the level notation. The use of \(\exp(j)\) is independent of the margin \(e\). By (2) these are compact and supported inside \((1+e/4)\ell\). The superlevel argument at the end of N139 connects a point of the maximum on \(|b|=\ell\) to 0 in every one of them, as no corresponding slightly smaller superlevel can reach the outer rim. This proves the claimed geometric properties.

## 2. Localizing the final part of the first hit

Start at \(b_*\), and run until meeting \(B_{s,j_0}\), \(j_0=\lfloor h_0s/3\rfloor\). This time is almost surely finite by planar recurrence (the target contains interior points), and the point 0 is avoided. There is no assumption on the earlier size of the field as seen in distant parts of the \(b\)-plane.

Restart here by the strong Markov property, using the subsequent sublevel domains of \(J\) in \(|b|<\delta\) and the same planar motion. With probability \(1-o(1)\), the motion meets the last target before reaching \(\delta\). Indeed the last target contains a continuum from 0 to radius \(\ell\). From any point inside \(3\ell/2\) there is a fixed positive chance of hitting it before leaving \(4\ell\). Use a prescribed winding loop in the annulus with radii \(\ell/4,\ell/2\) as in N139, starting by reaching such a loop tube, with uniform positive probability by scaling and compactness of starting positions. After reaching \(4\ell\), the probability of reaching \(\delta\) before returning to \(3\ell/2\) tends to zero by the annular logarithm. Sum the geometric bound over attempts. This proves the assertion, also when the motion meets the last target earlier. Thus with this negligible exception the subsequent first exits are exactly the first hits in the statement.

Put \(m_*=\lfloor\log s\rfloor\) and \(l_m=\ell^{1/2}\exp(m/2)/s\). Simultaneously for \(0\le m\le m_*\), except on a set of probability \(o(1)\), the time from exit \(n-m-1\) to exit \(n-m\) is at most \(l_m^2\). In fact N139, averaged over \(n\) for each shift and using the whole list from \(j_0+1\) to \(\lfloor h_1s\rfloor\), gives a sum of error bounds at most
\[
 C\sum_{m\le m_*}
 \left[(\ell^{1/4}\exp(-m/2))^\gamma+
                              (1+\log s)/s\right]=o(1).
\]
The restart at level \(j_0\) lies strictly inside the first of the subsequent domains. Moreover \(\sum_{m\le m_*}l_m^2=O(\ell/s)=o(\ell^2)\). From the first of these late stopping positions the Brownian maximum estimate over this total time shows that, with probability \(1-o(1)\), throughout these intervals
\[
                           |b|<(1+e/2)\ell .                           \tag{3}
\]
Here the relevant first position is at level \(n-m_*-1\); condition on \(n\) when applying the strong Markov property. This avoids assuming (3) for the full initial motion.

## 3. Uniform amplitude on all annuli

On the path in (3), the square root of \(t-b\) is single valued on the two-turn cone after fixing the common sign, with \(|t-b|\asymp_e q\) on \(\mathcal A_q\). We have on this whole cone
\[
  dH_\sigma(t,b)=V(t,b)G_\sigma(t,b)\,db,\qquad
  V=-k^2/4+1/(4(t-b)^2).
\]
There is no restriction on winding of \(b\). On the interval to level \(j=n-m\) stop additionally at time \(l_m^2\) or failure of (3), using zero increment if already outside the bound. Then the expected fourth norm of the stopped increment obeys
\[
 {\bf E}\|\Delta H_\sigma\|_q
                       \le C_e(1+q^{-2})\exp(j)l_m .
\]
This follows by the scalar fourth moment inequality as in N140, since \(|G_\sigma|\le\exp(j)\) before the level is reached. The filtration includes \(n\). Sum with weight \(q\) over the annuli. The geometric cost is
\[
                   C_e\sum_q(q+q^{-1})\le C_{e,K}(s+1/\ell).
\]
Hence the expected sum over the stopped late intervals, divided by \(\exp(n)\), is \(O_{e,K}(\ell^{1/2})\). The initial value at level \(n-m_*-1\) has \(\sum q\|H_\sigma\|_q\le C_e\exp(n-m_*-1)\) when (3) holds, by the definition using \(W_\sigma\). Thus Markov's inequality and the high-probability simultaneous bounds give at the hit
\[
                     \sum_q q\|H_\sigma\|_q=o_{\Pr}(\exp n).
\]
The oscillation estimate (3) of N140, rescaled on each annulus of ratio between 2 and 4 and summed by continuity across their common circles, makes the oscillation of either \(G_\sigma\) on the full cone \(o_{\Pr}(\exp n)\). The derivative part in \(J\) is also \(o_{\Pr}(\exp n)\), so one sign has modulus \(\exp(n)(1+o_{\Pr}(1))\) uniformly, and its values have pairwise ratio \(1+o_{\Pr}(1)\). Substitution at every actual joint point proves (1), since the other term is exactly the weighted unit plane in the corresponding determination. Logarithms of the weights are \(O_e(\log s)\), proving the gap claim.

## What is still unresolved

A planar Brownian path from a fixed true arc can be used here. Indeed the joint curve projects with almost surely continuing lifts along any finite part of this planar path avoiding the polar exceptional values: on a compact range of nonzero \(b\) the first height is bounded by R2243, its time-changed motion avoids a limit at zero almost surely, and compact normalization gives continuation. The first hit has finite time for each fixed target. The first height at such a hit need not be within the annulus in (1). Neither this argument nor (1) equates different lifts or treats approach to zero on both coordinates as a regular crossing. A general mixed incidence alters both the angular growth and the exact amplitude used at the joint points.
