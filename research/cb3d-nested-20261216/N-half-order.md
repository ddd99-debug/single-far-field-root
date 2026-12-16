# N307. A global square-root bound and recession on the moving test line

Assume N303, using the two surviving opposite marks of N305. Fix the initial $s,D$. Let $C_*>10$ be large fixed and use the decaying sign only. For $j=1,2$ write $G_j,H_j$ for the weighted scattered field and its test derivative at the mark with the true root $q_j$. On any of the indicated test strips extending up to $C_*(s+R)$ and on the same selected lifts through time $T$, $s\le R\le T$, one can require simultaneously
\[
 \log(2+|H_j(u,t)|+|G_j(u,t)|)\le C_s\sqrt R
       \quad(0\le u\le R,\quad c_0s\le |t|\le C_*(s+R)).              \tag{1}
\]
The constants may depend on the fixed angular width. In particular this is a square-root bound even though the total physical variation estimated over $[0,R]$ by Cauchy–Schwarz grows as $\sqrt{\log R}$. On good sequences of bands $[c R, C R]$ with fixed $0<c<C$, $C R\le T$ and
\[
                   \int_{cR}^{CR}|a_P(u)|\,du=o(1),                \tag{2}
\]
only $o(\sqrt R)$ needs to be paid in log for propagation on a connected thin tube around the appropriate line segment of the moving roots. More precisely for any $c<r_1<r_2<C$ let $\tau=1+i v$ as in N305 and
\[
  K_R=\{t:\mathrm{dist}(t,\tau [r_1R,r_2R])\le \delta R\},
                      \qquad 0<\delta<r_1/2 .
\]
Then
\[
 \begin{split}
 &\log(2+\max_{u\in [r_1R,r_2R],\ t\in K_R}|H_j(u,t)|)\\
 &\hspace{20mm}\le\log(2+\max_{t\in K_R}|H_j(u_0,t)|)+o(\sqrt R)      \tag{3}
 \end{split}
\]
for any $u_0$ in this time interval. Hence the actual entire $E_0$ of N305 satisfies for both $j$
\[
 \log (2+\max_{u\in [r_1R,r_2R]} |E_0(q_{3-j}(u),a(u))|)
       \le\log(2+\max_{t\in K_R}|H_j(u_0,t)|)+o(\sqrt R).             \tag{4}
\]
The two bounds concern different marks on the **same** strip. They need no constancy of the two labels on the entire characteristic surface.

## Proof of the initial-history estimate

By N305 (1) we have for each fixed test
\[
   H_j(u,t)=H_j(0,t)+\int_0^u V(t,a(w))G_j(w,t)\,d\widetilde a(w)+E(u,t),
      \qquad \widetilde a(u)=a(0)+\int_0^u (1+i v)a_P\,dw ,
\]
with uniform stochastic error at most $e^{-T^2}$. Use the corresponding simultaneous selection on slightly larger test strips. $\sup|a-\widetilde a|\le e^{-T^2}$ and all unweighted test suprema on the strip are bounded by $\exp(O_s(T\sqrt{\log T}))$ by the last unweighted Gronwall estimate in N303 §3 and the entire plane and sine bound. Thus replacing $a$ in $V$ by $\widetilde a$ and replacing the derivative $H_j$ under a primitive integral by $\widetilde H_j=H_j-E$ costs at most $\exp(-T^2/2)$ per unit variation, increasing $T$ if necessary. Only coefficients are evaluated at the approximating position.

Fix one large exterior test $t_0$ of size comparable with $s$ accessible on the strip, and put $F(u)=\max_j |G_j(u,t_0)|$. Use
\[
       G_j(u,t)=G_j(u,t_0)+\int_{t_0}^t H_j(u,\xi)\,d\xi
\]
on the test cover. The homogeneous linear evolution for $\widetilde H_j$ is driven by $d\widetilde a$ with generator
\[
       L_b f(t)= V(t,b)\int_{t_0}^t f(\xi)\,d\xi .
\]
Its transfer between any two times at test radius at most $C_*(s+R)$ has sup bound $C_s\exp(C_s\sqrt R)$ on that strip. Indeed it is the ordinary analytic fundamental solution in the scalar coefficient variable $b$ on a simply connected bounded disk containing every $\widetilde a$ and separated from all tests. It depends only on the endpoints, and the straight $b$ segment suffices. For the $n$th iterated term one has two ordered simplices, along that segment and along a test path of length $O_s(R)$ in the strip from $t_0$ (using initial subpaths in the iterated test integrals). This gives $(C_s R)^n/(n!)^2$. This bound concerns only the linear propagator. The actual singular trace is not extended along that segment.

Variation of constants, the fixed initial estimate (4) in N303 and $\int_0^R |a_P|=O_s(\sqrt{\log(2+R)})$ give
\[
  \log(2+\sup |H_j(r,\cdot)|)\le C_s\sqrt R+
                     \log(2+\sup_{0\le u\le r} F(u)),\quad r\le R,   \tag{5}
\]
where all previous $t_0$ values occur in the forcing. To bound $F$ use (5) only up to time $R/2$. On $[R/2,R]$ use the moving norm of N305 with $\theta=R^{-1/2}$, anchoring instead at the exponentially small true root value of $G_j$. In detail the primitive sup in this weight is at most $C_s(1+\theta^{-1}\|\widetilde H_j\|_\theta)$ up to the negligible error from $E$, by the bounded offsets and a shortest-path integration from the moving center. Motion of the center costs $\exp(2\theta(u-r))$. The resulting log Gronwall cost, including undoing the weight, is bounded by
\[
          C_s\left(\theta R+\theta^{-1}\int_{R/2}^R |a_P|\right)
               \le C'_s\sqrt R
\]
by N303 (2). A last primitive reaches $t_0$. Therefore $\log(2+\sup_{[0,R]}F)$ is bounded by its value at $R/2$ plus $C_s\sqrt R$. Iterate until the initial bounded time interval, whose bound follows by ordinary Gronwall at fixed $s$ as above. Summing the geometric series, then applying (5) and the primitive formula proves (1). No iteration of a $\sqrt R$ cost at a fixed test radius over a logarithmically growing number of bands is used.

## Proof of (3) and (4)

All moving centers and both roots lie in the convex tube $K_R$ for large $R$ on the indicated time interval since their offsets are $O_s(1)$. For (3) start at $u_0$ and propagate in either direction, now using the ordinary Euclidean moving weight with $\theta=\delta_R/\sqrt R$, where $\delta_R\downarrow0$ is sufficiently slow that $\int_{cR}^{CR}|a_P|=o(\delta_R)$. The preceding log cost on this tube is $o(\sqrt R)$; the noise terms remain negligible. This gives (3), including at both endpoints. Finally
\[
  \sqrt{q_{3-j}-a}\, E_0(q_{3-j},a)
      = \int_{q_j}^{q_{3-j}} H_j(u,t)\,dt+O(e^{-c'R}).
\]
Indeed the scattered terms at the roots on their respective true determinations are exponentially small and their unweighted two-mark sum is $E_0$. The segment has bounded length. This proves (4). There are bands satisfying (2) by (2) of N303 on many disjoint multiplicative intervals.

A contradiction from (4) would require a strictly smaller true local growth for one marked history than for the entire correction somewhere on these actual paths. The fixed-source estimates at ordinary low positions do not immediately imply such an inequality at varying low positions approaching $L$.
