# NOC35-05. High-side control of every low label can coexist with the failed record inference

This is a variant of the nonphysical projection test NOC35-04. It singles out which half of the complementary low-label input is still needed by an occupation proof. Keep its fixed marked divisor, both geometric walls, and $w=1/x$, $v=1/y$, $Y=c^2w e^{-w}$. Change only the second term of the artificial log test (1) to
\[
                   \exp\big(\exp((\Re w)_+)\big).
\]
It too is convex in $\Re w$, thus a supremum of holomorphic log moduli from its real tangent lines. With $L=\log n$ the right barrier now has real coordinate $r=\log L$. The radius is $1/r$ and $f_n\sim r$. Both the conditional record law and the comparison at every fixed pair of positive factors from NOC35-01 still hold with the large-side normalization specified below. Indeed the proof of (4) of NOC35-04 uses the lower bound on $b_L$ only in absorbing the $O(e^{-cL})$ probability and the $O(\log L)$ offset of the *left* line relative to $L+b_L$. Thus it holds without change for $b_L=r$ and $(1-\epsilon)r$. On the latter strip the second term divided by $n$ is $\le\exp(L^{1-\epsilon}-L)=o(1)$. For the right-side count, discard contacts with $|w|\ge L^2$ by the old strip tail and Jensen estimate. In the rest of the right side $|h|=L/|w|$ need not be large, so further discard $|w|\ge\sqrt L$ if a small value is needed. The chance of reaching $\sqrt L$ before the right barrier is only $O(r/\sqrt L)$, which by itself would be too large for this purpose. The following smaller test resolves the count question differently.

On $|w|\le L^2$ at a right contact the potential unwanted roots with $|y|\ge1$ correspond to $|v|\le1$. Here the first term $e^{(w+v)/2}$ has size comparable to $\sqrt L$ and the other term in the bracket is $O(L^{2b})=o(\sqrt L)$. The squared divisor equation then requires $|w|\ge c_1 L$. Therefore extra right contacts of this kind are **not** excluded by the previous count estimates: their chance can be of order $r/L$. In this variant keep the true high count **above $n^\epsilon$** for any fixed $0<\epsilon<1$, denoted by $\alpha_n^{(\epsilon)},\beta_n^{(\epsilon)}$, in place of the count above one. The preceding equation with $|v|\le n^{-\epsilon}$ forces $|w|\ge c_1 n^\epsilon L$, eliminating them with negligible expectation by the same Jensen and tail bounds. Hence rigorously
\[
           \alpha_n^{(\epsilon)}\sim\beta_n^{(\epsilon)}\sim r/L .
\]
The conditional high-record law is normalized by this quantity, or equivalently by the probability of a first true height $\gamma n$ before the common barrier for fixed $\gamma<1$. The right-side contribution to $f_n$ is $o(r)$: the squared equation at $v=0$ has log modulus $\log L$ and on $|v|\le2$ its log modulus is at most $\log L+C+\log(1+|w|/L)$. Jensen gives log weight $O(1+\log(1+|w|/L))$. The furthest excursion of $w$ before the right line satisfies $\Pr\{\sup|w|\ge tL\}\le C r/(t L)$ for $t\ge1$ by the half-disk harmonic exit estimate from distance $r$ to the diameter, or by integrating its Poisson kernel after reflection. This log tail is integrable. The left side pays $r(1+o(1))$ as in NOC35-04. This variant makes no statement of an equivalent count above one.

At every $Y$-side contact with $|w|\le L^2$, one has $\Re w\le-L+O(\log L)$ and $|w|\ge L/2$. **Every other marked root is inside the artificial compactum.** Indeed these roots have $|y|<1$ by the large-root limit. If $\Re v\le r$ then in the squared equation
\[
 Q(w,v)^2=c^2 wv,\qquad
 Q=e^{(w+v)/2}+\lambda(e^{bw}-1)^2(e^{bv}-1)^2
\]
the left side has modulus at most $C L^{4b}=o(L)$, whereas the right side has modulus at least $c^2 L/2$. Thus $\Re v>r$ and this neighbor has zero Green weight. The omitted tail $|w|>L^2$ has exponentially small probability as before.

On the complementary side a violation remains on a set of probability bounded below. At right contacts with $|\Im w|\le r$, put
\[
       v_0=-(1-4b)w+2\log\lambda+2\pi i(2j+1)
\]
with $j$ chosen so $|\Im v_0|\le2\pi$. For $v=v_0+u$ on a small fixed $u$ disk the equation $Q(w,v)-c\sqrt{wv}=0$, divided by $\lambda e^{2bw}$, tends uniformly to $1-e^{u/2}=0$. Here $\Re v_0\to-\infty$, and the square-root term has modulus $O(r e^{-2br})$. The branch is available on the disk. Rouché gives a root $v=v_0+o(1)$ with $|v|/r\to 1-4b$. It supplies the corresponding radial mark. Since the $w$ disk of radius $r$ is in the unfilled exterior, Green comparison in that disk with pole at zero yields
\[
                    g_n(1/v)\ge \log(r/|v|)
                            \longrightarrow -\log(1-4b)>0
\]
in the sense of a lower limit. The unrestricted right-line first hit has $|\Im w|\le r$ with probability $1/2$ by the Cauchy law. The competing $Y$-side probability is $o(1)$. This proves the failure of the full low-neighbor conclusion despite its validity on essentially the entire occupied large side. It also explains why controlling only the physically visible high trajectories does not resolve the missing estimate on blank histories.
