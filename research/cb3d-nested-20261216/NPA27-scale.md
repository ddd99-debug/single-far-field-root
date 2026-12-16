# NPA27. A radius bound for the whole low fiber at the physical contact scale

Assume the same single-puncture alternative, N201 and the product estimate of NPA27-product. Use N183 or NMA26-price for the short physical tests $J,K_n$, always with $1\le |T|\le R_n$, $2\le R_n\le C n^{1/100}$, level $e^n$. Write $\ell=\max_{K_n}|b|$, $g=g_{K_n}$. We use $\ell\to0$ and $\ell^{-1}=n^{o(1)}$ as in N183. No real physical deformation is made.

## A bound outside the projected compactum

Let $M(r)$ have its meaning in N119, the maximum first height on $|1/b|=r$. For every fixed $P>1$, with $\delta>0$ sufficiently small and fixed,
\[
       |a|\le C n(2\ell/|b|)^P
            \quad\text{if}\quad 2\ell\le |b|\le\delta.              \tag{1}
\]
We work with a fixed union having the unbounded-slope property in N119, for instance the full reflected union there. The estimate does not require $1/(2\ell)$ to be a normal radius.

Indeed at $r=1/(3\ell/2)$ the fixed-test computation in N183 with $T=1$ implies $L(r)\le n+o(n)$ for the null maximum of N119, since $J\le e^n$ on that circle. The disk coefficient bound $|a_j C_j|\le \exp(L(r))r^{-j}$ in the notation of that note gives, for $|b|\ge 2\ell$, $|t|\ge 2\ell$ and $|b|\le\delta$,
\[
   \log^+ |s_\sigma(t,b)|
             \le n+o(n)+C\sqrt{|t|}+C\log(1/\ell).                  \tag{2}
\]
In fact one can use the elementary degreewise expansion of N119: the angular polynomial in $b^{-1},t^{-1}$ has positive absolute coefficients $C_j C_{m-j}$ summing to $1$ at degree $m$, while $1/C_m=O(\sqrt{m+1})$. Thus the coefficient losses are absorbed by the geometric factor $(3/4)^m$. The radial multiplier has modulus at most $\exp(2k\sqrt{|tb|})$, with prefactor $|tb|^{-1/2}$. This proves (2) for both radial marks. The same proof works for $7\ell/4\le|b|\le\delta$, changing the ratio to $6/7$. At a root in that annular region the plane of the growing sign therefore gives $|\Im a|\le C(n+1+\sqrt{|a|})$, also trivially for $|a|<2\ell$.

Put $S=M(1/(2\ell))$. By convexity with unbounded slope of $\log M(e^v)$, $M(1/(3\ell))=o(S)$. Start from a root attaining $S$ and run the common projection in $7\ell/4<|b|<3\ell$, up to the earlier exit or displacement $S/2$ of the height. If $S/n$ were unbounded, along a subsequence $S/n\to\infty$ the strip just proved has width $o(S)$ before these stops. The N191 strip estimate makes the displacement probability $o(1)$. But the unrestricted outer-circle probability is a fixed positive constant by the log annulus formula, and on that circle displacement must already have occurred. The usual compact normalization justifies this motion and near-regular starts. Hence $S=O(n)$, and slope at least $P$ on $\log(1/\delta)\le v\le\log(1/(2\ell))$ proves (1).

## Arbitrary projected points with a bounded moving-cone price

Use $q=64\ell$, $T_q$ as in NPA27-product, with inner test radius $q/2$ and the same N196 parameters $K,L$. For large $n$ this price is defined on $|b|<q/4$ by the fixed-radius definition (the smaller disk $\delta_q$ used for optional stopping in that note is not required for the definition). We claim the following deterministic result. For any fixed $c,C>0$, if
\[
  0<|b_0|\le\ell,\qquad |a_0|\ge c n,\qquad T_q(b_0)\le C n,          \tag{3}
\]
then every other marked label over $b_0$ satisfies
\[
                              |y|\le C'\ell .                        \tag{4}
\]
No access through an exterior path, first contact or typical angle is assumed in (3).

For $|b|=2\ell$, (2) and Cauchy on disks of radius $\min(1,|t|/4)$ for $|t|\ge q/2$ give $T_q\le C_0 n$ with a fixed $C_0$. The same holds on an open collar by continuity if $C_0$ is enlarged strictly. Take
\[
 \mathcal T=\begin{cases}
     \max(T_q,C_0 n),&0<|b|\le2\ell,\\
     C_0 n,&2\ell<|b|<\delta.
             \end{cases}
\]
Use an arbitrary other label together with $a_0$, with sorted sizes $m,M$. Suppose initially $m>q$; otherwise (4) is immediate. Stop at
\[
       m=64\max(\ell,|b|),\quad M=\sqrt{n\ell},\quad |b|=\delta,
                    \quad\text{or}\quad M=U                         \tag{5}
\]
for a sufficiently large upper cutoff $U$. The $\delta$ stop cannot occur by the fixed compact height bound for large $n$.

The key point is that $\log\mathcal T$ has a uniform local Lipschitz constant on the open projection of this band despite the moving small radius. For $|b|\le2\ell$ and $T=T_q\ge C_0 n$, one has $m\le T$ for large $n$ by the floor or N201. Moreover
\[
              m/T \le C(1/M+1/n).                                   \tag{6}
\]
Indeed if $m>R_0$, use (1) of NPA27-product with $\lambda\le T$, and if $m\le R_0$ use the floor $C_0 n$. Anchor on the true smaller root. At a test point of modulus $r\ge q/2$ on the plateau, the primitive bound of N196 improves by retaining the actual lengths to
\[
        |G_\sigma(t,b)|e^{-w_T(r)}\le C(1+m+r).
\]
This uses $m>q$ and a path first to radius $q$ and then around and to $r$. The exponentially small plane at the anchor in this normalization is absorbed by $1$. Since $|b|\le 2\ell$, $|V|\le C(1+r^{-2})$. Hence the active-test bound for the derivative of $\log T$ there is at most
\[
      C\frac{(1+r^{-2})(1+m+r)}{T}
        \le C\big(1+(1/M+1/n)\ell^{-2}+1/(n\ell)\big)=O(1)
\]
using (5), (6) and $\ell^{-1}=n^{o(1)}$. Beyond the plateau the N196 bound is uniform without change, since $r\ge LT$ and $|V|$ is bounded there. Local Lipschitz continuity follows as in that note, including at the clip. Outside $2\ell$ the clipped value is constant. This proves the assertion on the open projection without a bound on any branch derivative.

Inside $2\ell$ both roots satisfy the strip estimate of NPA27-product with $T=\mathcal T$ by the smaller anchor. Outside, (1) suffices. Thus (2) of that note holds up to (5), with $S=\max(M_0,\mathcal T(b_0))=O_{c,C}(M_0)$ by (3). On either nontruncated terminal event,
\[
         mM\le C\ell\,\max(n,\sup M).
\]
Indeed this is immediate at the small $M$ stop, also at the first stop with $|b|\le 2\ell$, and follows from (1) when the first stop occurs farther out. Use the same optional stopping of the sum of the two logarithms. On the upper truncation event the sum is at most $2\log U$, whose contribution tends to zero by the strip tail. Sending $U\to\infty$ at fixed $n$ gives $\log(m_0 M_0)\le\log(\ell M_0)+O_{c,C}(1)$. This proves (4) including possible multiplicities.

## A simultaneous exterior bound at the accessible contacts

The following sharper observation at good contact angles only requires the fixed small-cutoff version of NPA27-product. Suppose $b\ne0$ is a radial boundary value in N183 with that note's good arc estimates at the $b$ end, and a true height of modulus at least $c n$ is present. Assume all other labels at the same projected point have modulus $<1$. Then *all* those labels satisfy
\[
                       g(y)\le C n^{-1/160},\qquad
                 |y|\le (1+O(n^{-1/160}))\ell .                     \tag{7}
\]
This uses no good-angle assertion for any other label and no simultaneous access to the other endpoints. To verify it suppose some label has $g(y)>2H$, $H=n^{-1/160}$. Its inverse conformal parameter then has radius $\le1-H$ for large $n$. Use the rectangle of N183 from the two test circles of radius $R_n$ to $b,y$, with the same bends in opposite senses. One may take $R_n=n^{1/100}$ as there, or $R_n=2$, since $|y|<1$. The entire $y$ arc is an early arc. Thus on the first rectangle with the $b$ approach truncated at $1-h$, $h=n^{-1/2}$, the proof of (5)–(6) in N183 gives $|Z_\sigma|\le 3\exp(n-n^{2/5}+C(R_n+\log n)^2)$ for either sign and every compatible mark. For the rest of the rectangle the parameter separation and lower Koebe bound at the $y$ parameter give $|x-y'|\ge c'\ell H^6$ for the two running coordinates $x,y'$. Specifically the $y'$ parameter has disk radius $s\le1-H$, the separation is at least a constant times $s(1-s)$, and the quarter-disk derivative estimate in N183 applies there. For $s<1/2$ the small-radius bound is stronger. No terminal angle or length control is needed at $y$.

Only the last arc of $b$ uses the good angle, with length $\le C\ell h^{1/4}$. Thus N183 (7) gives $o(1)$ for the absolute double integral of $V$ over the rest. The anchor at $b$ for a maximizing sign is $(1+o(1))e^n$ in modulus at the chosen fixed entry of the other test circle, on either mark, by the terminal transport over that circle in N183. The $y$ anchor, and initial corner, are $o(e^n)$ by the early bound. The mixed equation first bounds the whole rectangle by $4e^n$ and then gives modulus $(1+o(1))e^n$ at the endpoint, a contradiction. Thus $g(y)\le2H$ for every other label outside the compactum. The modulus bound follows by comparison with the Green function $\log^+(|y|/\ell)$ for the enclosing disk, also for labels inside the compactum.

For NSH26-visible first contacts with the indicated high label these hypotheses hold after deleting $O(1/n)$ from NPA27-product, and $O(H^{1/2})$ from the $b$-angle estimate in N183. This still leaves the stated positive multiple of $1/\log n$ probability. For the fixed short test and radial measure in NMA26 the same conclusion applies on the event of a high label after an absolute loss $O(H^{1/2}+n^{-1})$, by (7) in NPA27-product and the angular area estimate there and in N183. These are estimates on actual sets of contacts and on the full marked fiber. They do not imply that any such tiny neighbor lies outside $K_n$ or shares the high label's terminal accessibility. This is precisely the limitation for a further use of the two-end sign comparison.
