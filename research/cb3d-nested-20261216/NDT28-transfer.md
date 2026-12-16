# NDT28. Exact two-level reciprocity and forced crowding over high contacts

Use NMA26-reciprocal, NMA26-price and N209 with the same full symmetric joint union in the axial puncture alternative. Write
\[
 s_n=-\log\operatorname{cap} K_n,\quad
 f_n=\int \log^+|y|\,d\mu_n,\quad
 \alpha_n=\mu_n\{|y|>1\},\qquad
 L(n,m)=\int_{0<|y|\le1}g_m(y)\,d\mu_n(y).
\]
Then $s_n=D_n+O(1)$, $s_n=o(f_n)$, $\alpha_n\asymp f_n/\log n$, $s_n=o(\log n)$, and $g_n\le g_m$ for $n\le m$. We count all actual marks with projection multiplicity.

## 1. Reciprocity to the true angular contact law

For large $m\ge n$,
\[
 \int F_m\,d\omega_n=\int g_m\,d\mu_n
      =\int F_n\,d\omega_m=\int g_n\,d\mu_m,                        \tag{1}
\]
\[
 L(n,m)= f_m-f_n+s_n\alpha_m-s_m\alpha_n+O(n^{-c})                   \tag{2}
\]
for some $c>0$, uniformly. In particular (2) measures neighbors of the earlier threshold which are exterior to the later compactum, with no assumed lower bound on their individual weights.

For the proof, first use independent positive cutoffs $\delta,\varepsilon$ for the two Green functions. On the joint normalization the two positive parts have compact common support, by escape at infinity and exclusion of a neighborhood of each zero coordinate at positive cutoff. Green's identity with both positive parts, as in N207, gives
\[
 \int(g_m-\varepsilon)_+\,d\mu_{n,\delta}
     =\int(g_n-\delta)_+\,d\mu_{m,\varepsilon}.
\]
The expression is monotone in **each** decreasing cutoff by using the appropriate side, so the two iterated limits agree. At fixed $\varepsilon$ the integrand on the left vanishes near zero and grows only logarithmically at infinity. Vague convergence of the measures and the tail estimate from NMA26-reciprocal apply. Explicitly, for large $R$ the integral of the logarithmic growth on $|y|>R$ is bounded by $C_m f_n(\sqrt R)$ since $\log|y|\le2\log(|y|/\sqrt R)$ there, and the truncated means are bounded by the untruncated ones. Send $\delta$ to zero first and then $\varepsilon$ by monotone convergence. Reverse the roles for the other order. This proves (1) even without presuming any integrability of the number of labels near zero.

For the reverse low part $L(m,n)\le L(m,m)\le C m^{-c}$ by N209 up to radius $1/4$, and N187 on $1/4\le |y|\le1$, using $g_m\le s_m+C$ there. On $|y|>1$ one has uniformly
\[
                    g_n(y)=s_n+\log|y|+O(\ell_n/|y|).
\]
The integrated error against $\mu_m$ is $O(m^{-c})$ by NMA26-price up to $m^{1/4}$, and the $O(\log m)$ count bound in NPA27-product beyond that threshold. Interchange $m,n$ for the other side. This proves (2) and finiteness.

## 2. The later trace also fills every fixed positive fraction of the earlier contact law

For any **fixed sufficiently large** $n$, as $m\to\infty$,
\[
 \int\left|F_m(x)/f_m-1\right|d\omega_n(x)\longrightarrow0,\qquad
 \int\left|
 \frac1{f_m}\sum_{\substack{y\text{ joint over }x\\0<|y|\le1}}
                 g_m(y)-1\right|d\omega_n(x)\longrightarrow0.         \tag{3}
\]
In particular every earlier set of high contacts of positive harmonic measure must itself carry the full limiting relative weight. This is stronger than a lower bound for the mean over all earlier angles. The limits here are not asserted uniform when $m/n$ is bounded.

Indeed the circular mean of $F_m(x)/f_m$ at any fixed radius $r>0$ tends to 1, uniformly for radii in compact punctured intervals, by NMA26-reciprocal and the slope bound $\alpha_m=O(f_m/\log m)$ with N187 on the fixed compact band. The truncated nonnegative traces in the coordinate $1/x$ are subharmonic even at zero. Thus for any fixed annulus $A$ in the punctured plane the supremum on $A$ has upper limit at most 1 by Poisson comparison to sufficiently small fixed radii in $x$, sending those radii to zero after $m\to\infty$. The circular means now imply convergence to 1 in area $L^1$ on $A$.

This convergence also holds in $L^1(d\omega_n)$ on each smaller closed annulus $A'\Subset A$. To see this, subtract from $F_m/f_m$ the logarithmic potential
\[
                P_m(x)=\frac1{f_m}\int_A\log|x-y|\,d\mu_m(y).
\]
We must justify use of a harmonic difference without assuming that every pointwise limit of increasing subharmonic traces is its upper semicontinuous representative.

Take the continuous truncated functions $F_{m,\eta}$ instead, and the potentials above with $\mu_{m,\eta}$. Choose the radii of $A$ so its boundary is null for $\mu_m$ for the countably many $m$ under consideration (it suffices to prove convergence along every sequence). At fixed $m$, $\eta\downarrow0$, the potential mass thus converges by vague convergence. The absolute logarithmic kernel on $A'\times A$ has integral in $x$ bounded uniformly in $y$ against both area and $\omega_n$, the latter by the equilibrium identity
$\int\log|x-y|d\omega_n(x)=g_n(y)-s_n$
and bounded positive part. This identity holds everywhere by regularity of the full continuum at the boundary, or by the Green comparison of N183 there. Hence the truncated potentials cost at most $C_{A,n}\mu_{m,\eta}(A)/f_m$ in these two norms. Their harmonic differences from the truncated traces are controlled in supremum on $A'$ by the area $L^1$ on an intermediate annulus (using the same area kernel bound there). Apply this to the differences minus 1. Pass to the limit in area by monotone convergence for the traces, and at the tested angles by Fatou for the absolute error. By N187 the resulting mass term $\mu_m(A)/f_m$ tends to zero. This proves the claimed $\omega_n$ convergence on $A'$ without needing a pointwise identification of the untruncated representative.

Finally (1) and $L(m,n)=O(m^{-c})$ give
$\int F_m/f_m\,d\omega_n=1+o(1)$ at fixed $n$. Exhaust the support except for its null point at zero by these annuli and use nonnegativity to obtain the first claim in (3). The contribution above 1 on its left has mean $(f_n+s_m\alpha_n+O(1))/f_m\to0$, proving the second claim.

## 3. A many-label consequence for the actual high contacts

At every large $n$ chosen in NDT28-phase, let $E_n$ be the event there of a true high height in any fixed bank window having nonempty interior, with its unscaled estimates and other good-angle bounds. One may equally use any positive-measure subset of such contacts. By (3) one can select arbitrarily large $m=m(n)$ (also among the levels of NDT28-area) such that except on a subset of $E_n$ of relative measure $o(1)$,
\[
 \sum_{0<|y|\le1} g_m(y)=(1+o(1))f_m,\qquad
 \#\{y:0<|y|\le1,\ g_m(y)>0\}
                     \ge \frac{(1-o(1))f_m}{s_m+C}\to\infty .         \tag{4}
\]
The labels are joint over that same contact, not independently sampled. The count follows from $g_m\le s_m+C$ on the unit disk. In fact for fixed $n$ almost every contact has infinitely many low labels by a subsequence in (3) converging almost surely. By N209 the same selected earlier contacts may satisfy $\sum_{0<|y|\le1}g_n(y)\le n^{-c'}$ for some $c'>0$ after a relative loss $o(1)$ on the bank windows, since their probabilities are $\gg D_n/\log n$. All these conclusions count multiplicities; the multiplicity at each nonzero pair is finite.

The issue is the **location** of the labels in (4). Nothing in the comparison forces a positive fraction outside the earlier $K_n$, nor does it grant the later high event at any designated nearby vertex. Thus the lower bound cannot be combined directly with a synchronized phase equation at the earlier level. The Green identity itself is geometric; the bank events use the fixed physical unit plane through NDT28-phase. Mixed double walls are not excluded by the geometric identities.
