# N337. Tangent selection at a lacunary annulus end

Let $F$ be a holomorphic pair on its open circular annulus of Laurent convergence about the unit circle. At the outer end suppose the strictly positive terms have infinite support at integers $m$ with eventual ratios $\ge q>1$. Use $R$ for the outer radius, possibly infinite. Use the same test with $1/z$ at an inner end. Write $[v]$ for the complex line through $v\ne0$.

We prove two facts.

* For a rough end as defined below there is a fixed line $L$ such that **every** continuous approach to this end along which $[F']$ has a limit at regular points has that same limiting line $L$.
* At a finite end which is not rough, $F$ is continuous. On no open angular neighborhood of an end point, on its annulus side, can $F$ be confined to a regular nonlinear holomorphic curve germ. Here we assume that $F$ itself has no affine relation.

These are statements about the pair, not about asymptotic values of a scalar function.

## 1. A common sequence of testing circles

For finite $R$ put $z=R e^{-w}$ and $d_m=R^m c_m$ where $c_m$ is the Laurent vector coefficient. For $R=\infty$ put $z=e^{-w}$ and $d_m=c_m$. Write $D(w)=F(z)$. Call the end rough if infinite or if $\sup_m m^{1/2}|d_m|=\infty$.

More generally take an integer $l\ge1$ with $\sup_m m^{l-1/2}|d_m|=\infty$ in the finite case. In the infinite case use $l=1$. For $\sigma\downarrow0$ (or $\sigma\to-\infty$ at infinity), choose $n$ maximizing
\[
                M=m^{l-1/2}|d_m|e^{-m\sigma}.
\]
The maximum is attained, tends to infinity and $n\to\infty$, using infinite support also at the infinite end. Pass to a subsequence with $d_n/|d_n|\to e$. Define $w_n=\sigma+1/n+i\theta_n$, with arbitrary real angles. In $\Re\zeta>-1$ the normalized derivatives
\[
             \frac{D^{(l)}(w_n+\zeta/n)}{\sqrt n M}                   \tag{1}
\]
are locally bounded (on every compact for large $n$). Their positive part consists of exponentials $e^{-v\zeta}$, $v=m/n$, with coefficient norms bounded by $\sqrt v e^{-v}$. The bounds are summable uniformly at both ends by the gaps, also with the factor $e^{-v\Re\zeta}$ on compacts. The nonpositive part is negligible. After subselection the frequencies and coefficients at each fixed index offset converge in the extended frequency interval; the ends contribute no atoms. The frequency $1$ has a nonzero limit coefficient parallel to $e$, since only $m=n$ is present near it. It is uniquely recoverable by averaging against $e^{i\Im\zeta}$ on the imaginary axis by absolute convergence. In particular the limit is nonzero and confinement to a line forces $e$ into that line.

For the rough case use $l=1$. Along any approach as in the first assertion, take each crossing of $\Re w=\sigma+1/n$ on a final approach, choosing $\theta_n$ there. Follow the curve up to distance $1/(3n)$ from that crossing, which it must attain. The approach is to the end in modulus; there is no assumption on the limiting angle. In the scaled closed disk a subsequence of the paths has a limit set containing points at every distance from zero up to $1/3$, by selecting points at countably many distances and diagonal extraction. The determinant of (1) against a vector on the assumed limiting line tends to zero at all these points by local boundedness, including zeros of $D'$. The identity theorem and (1) force $[e]$ to be that line. This proves the first claim using the **same** subsequence fixed before choosing any paths.

## 2. A continuous end with polynomial-size records

Outside the rough case the coefficients are absolutely summable at the end by the gaps. If some $l$ as above exists, take the least one. Then $\sum m^{l-1}|d_m|<\infty$ since $m^{l-3/2}|d_m|$ is bounded. If a smooth graph with regular defining function $G$ contains $F$ near an arc, differentiate $G(D)=0$ a total of $l$ times. All terms except $G'(D)D^{(l)}$ are bounded there on smaller arcs. Apply (1) at any fixed angle of such an arc. The limit belongs to the tangent at the boundary value by continuity, so the tangent everywhere on the arc is the fixed line $[e]$. The boundary values cannot be constant on any open subarc: a continuous holomorphic function zero there is zero by reflection in the straight log chart. Hence by the identity theorem on the graph it is an affine line near a subarc. This contradicts the assumption.

## 3. A smooth finite end

It remains to handle $B_m=-\log |d_m|$ with $B_m/\log m\to\infty$ and $\liminf B_m/m=0$. Use $u=-w$, including a free imaginary translation, and denote the resulting series by $H(u)$. Select fixed $b=3$ and $C>0$ so large that $C-(C+b)/q>5$. Choose infinitely many descending records $n$ of
\[
                         (B_m-C\log m)/m
\]
past a fixed index on which these numbers are positive. Along them $B_n/n\to0$. Select again $d_n/|d_n|\to e$ before choosing angles.

Split $H=H_{<}+T$ at $n$, including the nonpositive powers in $H_{<}$. On every small closed angular interval the truncated functions $H_{<}$ and their first derivatives are uniformly bounded up to
\[
                      \delta_n=(B_n+b\log n)/n
\]
on the outside, and down to a fixed small distance inside. Indeed for previous sufficiently large $m\le n/q$,
\[
 B_m-\delta_n m\ \ge\ C\log m-(C+b)(m/n)\log n\ \ge\ 4\log m
\]
eventually, since $m/\log m$ is increasing for $m$ large. Their values at $u=0$ converge to $H(0)$.

Suppose $G(H)=0$ in a neighborhood from inside, $G$ holomorphic with nonzero gradient at the boundary value. Choose a small fixed $\tau>0$ so the disk about $-\tau$ of radius $\tau+\delta_n$ has $H_{<}$ in a compact subdisk or ball of the chart of $G$ for all large $n$, by the uniform bounds. On the inner side near the center,
\[
   0=G(H_{<})+G'(H_{<})d_n^* e^{nu}
             +G'(H_{<})(T-d_n^* e^{nu})+O(T^2),                     \tag{2}
\]
where $d_n^*$ includes the angular phase, and the last error is a holomorphic Taylor remainder. Apply $e^{\tau n} n^{-p}\partial_u^p$ at $-\tau$, with $p=\lfloor n(\tau+\delta_n)\rfloor$. Cauchy on the full disk and Stirling bound the first term by
\[
  O(\sqrt n\,\exp(-n\delta_n))=o(|d_n|).
\]
On a disk of radius $\tau-a$, for fixed sufficiently small $0<a<\tau$, the third and last terms are bounded by $O(e^{-\min(q,2)na})$ before the test. After it the exponential cost per $n$ tends to $\tau\log(\tau/(\tau-a))=a+O(a^2)$, so these terms are exponentially small compared with $|d_n|$ as well.

For the second term divided by $|d_n|$ the result differs by $o(1)$ from $G'(H(0))d_n^*/|d_n|$. To see this, use the Cauchy circle of radius $p/n$ about $-\tau$. Its rightmost point tends to zero. After normalization the kernel for a factor times $e^{nu}$ has integral one and absolute density bounded by $C_1\sqrt p\exp(p(\cos\theta-1))$, by Stirling. It localizes the uniformly Lipschitz factor $G'(H_{<})$ at that rightmost point. Thus (2) implies $G'(H(0))e=0$, the scalar phase being irrelevant. Repeat at every angular center in a smaller subarc. As in §2 this forces an affine relation. This proves the second claim.

The testing circles in §1 do not require that a continuous path through them has controlled length or bounded winding. The graph exclusion in §§2–3 uses a common graph on a neighborhood, not just proximity to a curve along isolated points.
