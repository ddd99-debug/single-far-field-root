# NST35-4. Pointwise low trace and the conditional probability of a true high

Assume the same single axial puncture alternative, and assume there are no simultaneous stars of unbounded size as in NST35-2. Retain all actual projected marks and the fixed two-sign compacta. We give the following additional restriction on this branch. Write $q$ for an arbitrary large level, $v_q=\log q$, $s_q=-\log\operatorname{cap}K_q$, $f_q=f_q(1)$, $\alpha_q=\mu_q\{|y|>1\}$. The harmonic function
\[
               h_q(b)=\Pr_b\{\text{some marked } |y|>1
                                      \text{ at first }K_q\text{ contact}\}
\]
has its true fixed-experiment meaning. Take any $\delta_q\in(0,1)$ with $\log(1/\delta_q)=o(v_q)$. There are fixed $c_*,C>0$ and $R_0>4$ such that for all sufficiently large $q$, uniformly in
\[
       g_q(b)\ge\delta_q,\qquad  R_0\le R\le \exp(c_* f_q),
\]
one has the **pointwise** bound
\[
           \sum_{\substack{y\ {\rm over}\ b\\ |y|<R}} g_q(y)
                          \le C\,\frac{s_q+\log R}{\alpha_q}.          \tag{1}
\]
In particular the left side is $o(v_q)$ whenever $\log R=o(f_q)$. This is a bound on the entire low fiber, allowing any number of labels of arbitrarily small positive Green weight.

There is an exceptional set in the exterior of $K_q$ whose probability of being visited before $K_q$ by Brownian motion from the uniform unit circle is $O(q^{-c})$ for some $c>0$. For $|b|\le1/8$, $g_q(b)\ge\delta_q$ off this set, the following implications hold apart from a polar set:
\[
 \begin{split}
    h_q(b)
        &=\frac{1}{v_q}\sum_{\substack{y\ {\rm over}\ b\\|y|\ge R}}g_q(y)
                         +o(1) && \text{if }\log R=o(f_q),           \tag{2}\\
    h_q(b)\ge\gamma&\quad\Longrightarrow\quad
          \exists\,y\ {\rm over}\ b,\quad |y|\ge \exp(c_\gamma f_q)
                      &&(0<\gamma<1\text{ fixed}).                    \tag{3}
 \end{split}
\]
Here $c_\gamma>0$ is independent of the level. The error in (2) is uniform in the sequential sense. The sum concerns the actual marks now, not their later continuations. Since $f_q=o(v_q)$ in this alternative, these conclusions do not require one height comparable to $q$.

## 1. Strengthening the terminal bound

In NST35-3 §2 the expectation in (4) is in fact power-small. More generally for any fixed $0<\epsilon<1$ the outer estimate of NMA26-price §1 gives
\[
                      f_q(q^{1+\epsilon})=O(q^{-c_\epsilon}).        \tag{4}
\]
To see this use radius $A=q^{1+\epsilon}$ there; the logarithmic homogeneous cost $C\sqrt A=o(q)$ still leaves the same exponential margin on $|\Im y|\ge4q/k$. The complementary belt has relative length $O(q^{-\epsilon})$ and the Poisson comparison gives $3 f_q(A/2)=O(v_q)$ on it. This proves (4). Use $g_q(y)=s_q+\log|y|+O(\ell_q)$ for $|y|>1$ and the excess-count bound of NFA28-gap, with $\epsilon=1/2$, and use N209 and the gap on the low part. This proves
\[
           \int(F_q-4v_q)_+\,d\omega_q=O(q^{-c_0})                    \tag{5}
\]
for some $c_0>0$, with $F_q$ as in NMA26-reciprocal. Furthermore by using an arbitrarily small **fixed** $\epsilon$ in (4) and the gap below $q^{1-\epsilon}$ one obtains
\[
 \left|\frac{\mathcal P_q[F_q](b)}{v_q}-h_q(b)\right|=o(1)
                          \qquad (g_q(b)\ge\delta_q).                \tag{6}
\]
Here $\mathcal P_q$ means the disk Poisson extension of the actual terminal trace. In detail all exceptional angular integrals cost at most a power-small quantity times $C/\delta_q$, since the starting Poisson density has this upper bound. On a retained high, the weight divided by $v_q$ is between $1-\epsilon-o(1)$ and $1+\epsilon+o(1)$, with the integrated tail excess charged by (4). Take the upper limit first and then send $\epsilon$ to zero. The power-small low cost is from N209 on $|y|<1/4$ and NFA28-gap on $[1/4,1]$.

## 2. Pointwise launch

Choose $n$ usable with $L=n-16n^{3/4}\ge q$ as in the end of NST35-3. Then $g_j\ge g_q$ for $L\le j\le n$, $s_j\sim s_q$ and $\alpha_n\ge c\alpha_q$. Begin the common motion at $b$ and choose a finite sublist of the marks in (1) exterior to $K_q$. The sum of its $g_L$ values dominates that of its $g_q$ values, by Green monotonicity. For now take ordinary starting points away from exceptional projections of the normalization. At the end the bound passes to any $b$ by continuity of the finite local clusters with multiplicities using strict cutoffs and by replacing $\delta_q$ with $\delta_q/2$ for the approximations.

Follow NST35-3, starting each individual success test only when the corresponding mark first arrives at the circle $|y|=R$. At these arrivals the center lies in $|b|<1/4$ if $R_0$ is sufficiently large. The initial Green sum $I$ for this finite list at level $L$ obeys $I\le4\log n+O(n^{-c_1})$ by (5) and the sampling argument of (5) of NST35-3. All estimates there at the final center contact are changed only by the density factor $C/\delta_q=n^{o(1)}$. The terminal loss from nonarriving labels is still power-small because $R\le n^{1/4}$ on decreasing $c_*$, by $f_q=O(\log q)$, and the whole intermediate band is subject to NFA28-gap. The cutoff martingale loss is now power-small by (5). Thus the retained count satisfies
\[
 \mathbb E N\ \ge\ \frac{c I-O(n^{-c_2})}{s_q+\log R},\qquad
 \mathbb E N^2\ \le\ \frac{C\log n}{s_q+\log R}\,\mathbb E N.         \tag{7}
\]
Here the price at arrival is always $s_L+\log R+O(\ell_L)$.

At an arrival the starting radius for the high test is allowed to vary. The disk start for the new $y$ motion is uniformly close to zero, so every contact-law comparison of NST35-1 for it holds. The price of encountering modulus $n^{1/100}/2$ on either projection before the earlier contact of a comparison is at most
\[
                  C(s_q+\log R)/\log n\le o(\alpha_n)+C'c_*\alpha_n.
\]
Take $c_*$ sufficiently small once for all that this price is less than a fixed quarter of the lower high success probability, and the initial modulus is under the cutoff. The cost for separation is still $o(\alpha_n)$ even for this range of $R$. Indeed the positive logarithm of the distance at the stopped point has mean at most $C+2s_L+\log R+O(1)$ by the two nonnegative harmonic tests, but its **initial** logarithm is at least $\log R-C$. Their difference costs $O(1+s_L)$, so the separation price is $O((1+s_L)/(\eta_n\log n))$ as before. Take $\eta_n\to0$ with
\[
           \eta_n\gg \frac{s_n}{f_n},\qquad
           \eta_n\gg\frac{\log(1/\delta_q)+\log\log n}{\log n}.
\]
The single center angular exception now costs $O((n^{-c}+n^{-4\eta_n})/\delta_q)$, still smaller than every inverse power of $\log n$. The conditional $y$ good-cell estimates are unchanged. In particular the entire argument for the expected number of successes works if $I\ge1$, by (7). If $I<1$ there is nothing to prove. All real common points and prices in NST35-3 §§3–4 are preserved. Thus an unbounded sequence of $\alpha_q I/(s_q+\log R)$ would give unbounded simultaneous stars. This proves (1) by first taking arbitrary finite lists. The constant can be fixed over the stated sequential regime: a failure along any sequence with $\log(1/\delta_q)=o(v_q)$ would allow the same choices and yield the same contradiction. No terminal disk density comparison from an individual random arrival of the center has been made.

## 3. The Green difference inside the exterior disk

Let $z=\Phi_q^{-1}(b)$, $z_y=\Phi_q^{-1}(y)$, and
\[
          G(z,w)=-\log\left|\frac{z-w}{1-\bar w z}\right|.
\]
We use the exact potential identity, apart from polar exceptions,
\[
 \mathcal P_q[F_q](b)-F_q(b)
        = \int_{\mathbb C\setminus K_q} G(z,z_y)\,d\mu_q(y).          \tag{8}
\]
Here are details about possible defects in this formula. Each truncated trace $F_{q,\epsilon}$ from NMA26-reciprocal is continuous subharmonic on the exterior including infinity, with zero near infinity. It is bounded above by $\mathcal P_q[F_q]$, either by N213 §2 applied to finite sublists or by lifting the exterior path from ordinary $b$ and passing to limits by continuity. Their increasing supremum agrees except on a polar set with its upper semicontinuous regularization, a subharmonic function on the disk. For this standard increasing-limit fact one may also use the polar exceptional set for the lower envelope of decreasing nonnegative superharmonic functions. The majorization is locally uniform. At $z=0$ the regularized value is zero: the mean of $F_q$ on physical circles tending to infinity is $f_q(A)\to0$ by NMA26-reciprocal, and the truncated functions each vanish near infinity. More explicitly, in the coordinate $1/b$ the regularized subharmonic value equals the decreasing limit of circular means, with almost every such mean unchanged by regularization. The value at infinity is therefore the indicated zero independent of the disk coordinate.

The distributional Laplacian divided by $2\pi$ is precisely the pushed measure in (8) by NMA26-reciprocal. There is no additional mass at $z=0$ since the regularized value is finite there. Thus the nonnegative superharmonic difference on the left of (8) is its Green potential plus a nonnegative harmonic term, by Green representation on disks of increasing radii. At the disk origin that potential is exactly $\int g_q(y)\,d\mu_q(y)=\int F_q\,d\omega_q$ by the definition of the full marked angular law. This is also the value of the left hand side. The nonnegative harmonic remainder vanishes at zero and therefore vanishes everywhere. This proves (8).

For $|b|\le1/8$ the part $|y|\ge1/4$ of the right side is $O((1+s_q)\alpha_q)+O(q^{-c})$. Indeed $\Phi_q(z)=d_q/z+O(\ell_q)$ on the disk by the uniform exterior expansion. At $|y|\ge1/4$ one has $|z_y|\le(4+o(1))d_q$, while for $|b|\le1/8$, $|z|\ge(8-o(1))d_q$. Thus the kernel is at most $s_q+C$ and the claim follows from the gap and count estimates. The remaining integral $W(z)$, restricted to $|y|<1/4$, is nonnegative superharmonic with $W(0)=O(q^{-c})$ by N209. Also its mean from uniform physical starts on $|b|=1$ is $W(0)$, since this potential is harmonic for $|b|>1/4$ including infinity. The probability of visiting $\{W>1\}$ before terminal contact from these starts is at most this mean, by nonnegative superharmonic optional sampling, or by the maximal inequality after localization. This is the exceptional set claimed above.

Equations (6), (8), the bounds just proved and (1) now give (2). More generally the contribution from $|y|<R$ after division by $v_q$ is at most $C'(s_q+\log R)/f_q$. As $s_q=o(f_q)$, choose $R=\exp(c_\gamma f_q)$ with $0<c_\gamma\le c_*$ sufficiently small. A positive conditional probability $\ge\gamma$ then forces a nonempty remaining sum for all large levels, proving (3).

The conditional probability is not known to reach a fixed positive value at a specified depth outside the described exceptions. Even (3) gives a subpower threshold in $q$ under (2) of NST35-3. In particular it does not produce a second height of order $q$, nor either of the analytic charts of N203 and N221.