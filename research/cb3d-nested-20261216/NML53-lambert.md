# NML53-6. Uniform jets for different solutions of the Lambert differential equation

Fix $\lambda\in\mathbb C^*$ and a positive integer $m$. The vector field on $\mathbb C^{1+m}$ with coordinates $w,u_1,\ldots,u_m$ is
\[
      \mathcal D=\partial_w+\sum_{i=1}^m\frac{u_i}{u_i+\lambda}
                                                  \partial_{u_i}.
\]
Set
\[
 \Delta(u)=\prod_i u_i(u_i+\lambda)\prod_{i<j}(u_i-u_j).
\]
At any point with $\Delta\ne0$, its local analytic integral curve is Zariski dense. Moreover for every degree $d$ there exist a finite order $L$ and constants $c,C>0$ depending only on $m,d,\lambda$ such that for every polynomial $P$ of total degree at most $d$ with coefficient sup norm one,
\[
 \max_{0\le j\le L}|\mathcal D^j P(w,u)|
     \ge c\,\min(1,|\Delta(u)|)^C
                         (1+|w|+\max_i|u_i|)^{-C}.                 \tag{1}
\]
In particular the estimate holds even if two different solution values project to the same Lambert fiber, and uses no quantitative gap of their projected arguments.

## 1. Monodromy of the auxiliary equations

With $z=e^{w/\lambda}$ the solutions satisfy
\[
                    u_i e^{u_i/\lambda}= b_i z,\qquad b_i\ne0 .
\]
Consider first $g(v)=v e^v$. Off $0,-e^{-1}$ its local inverses continue along every piecewise smooth path in the target avoiding those two points. Indeed on a lift one has $dv=v\,d\zeta/((1+v)\zeta)$. On the compact path the reciprocal $1/\zeta$ is bounded and $v$ stays away from $-1$ by its image. Thus the derivative with respect to arclength is bounded, and the implicit inverse can be continued. This proves the path assertion and gives the usual homotopy lifting by analytic continuation on simply connected small disks. There are infinitely many sheets: for fixed nonzero regular $\zeta$, solve $v+\log v=\log\zeta+2\pi i k$ in a disk of radius $O(\log k)$ about the right side for large positive $k$ with the logarithm in the upper half-plane. The contraction gives solutions with unbounded moduli.

The action of the two elementary loops about $0,-e^{-1}$ on a regular fiber is transitive. Indeed the preimage of the complement is the plane with a discrete set removed, hence path connected. A path between any two preimages gives the required based loop by projection, and the two elementary loops generate the fundamental group. A loop about zero acts by a permutation $s$ with a fixed point, using the ordinary inverse at $v=0$. A loop about the other value acts by a single transposition $\tau$, since $v=-1$ is a simple critical point and the only one. For precision, along a radial segment to that value all lifts have finite limits. Outside a small disk about $-1$ this follows from the same derivative estimate as above. A lift entering that disk sufficiently near the terminal value cannot leave it, since its boundary has positive image distance from the critical value. The two critical lifts follow the local square root. Every other lift reaches a regular inverse and is fixed by that based loop, by shrinking the loop for that sheet. Thus there is no missing permutation at infinity.

By transitivity, $\tau$ necessarily joins a fixed point of $s$ to a member of a single infinite orbit of $s$ comprising all the other sheets. Indeed the two endpoints of the transposition can connect at most two $s$-orbits. Consequently $s^j\tau s^{-j}$ for $j\in\mathbb Z$ generate all permutations of finite support. All these conjugates have zero winding about the target zero.

Now return to the common parameter $z$. Group the indices with identical $b_i$. The critical base value for one group is $-\lambda/(e b_i)$, distinct for different groups. Base loops around this point, joined to the base by paths avoiding the other finitely many critical values, act as the transposition for that group and trivially for every other one. A common based loop around zero acts by the respective $s$'s. For each group use simple generators about the punctures of this finitely punctured plane in the usual nonintersecting system, so that after forgetting the other punctures the corresponding pair still generates. The conjugates above therefore give all finite-support permutations for that group alone and leave $w$ unchanged. If a starting value is itself on a regular determination over a critical fiber, first move the parameter slightly to a common regular fiber. Distinct initial $u_i$ in a group give different sheets there, by uniqueness of the analytic differential equation.

A polynomial identity in $w,u_1,\ldots,u_m$ on the initial germ persists under these continuations. On any nearby regular base fiber and at the unchanged $w$, it therefore holds at every ordered choice of distinct sheet values from each group, independently across groups. The set of these choices is Zariski dense in $\mathbb C^m$: in each coordinate infinitely many values remain available after avoiding any finite previously selected list. Induction using the one-variable root bound proves the assertion. Hence every coefficient as a polynomial in the $u_i$ vanishes at this $w$, and the same is true for an open set of $w$. The original polynomial is zero.

## 2. Quantitative form

Regard the coefficients $p$ of $P$ as additional variables. All the expressions $\mathcal D^jP$ are polynomials in $w,u,p$ after clearing powers of $\prod_i(u_i+\lambda)$. Denote these cleared polynomials by $E_j$. Their ideal is generated by finitely many of the $E_j$ by the polynomial basis theorem. By the preceding density, at any common zero either $\Delta=0$ or $p=0$: otherwise all derivatives of the restriction to the analytic integral curve would vanish at one point. The complex polynomial Nullstellensatz, applied to each coefficient $p_l$, now gives an identity
\[
                 (\Delta p_l)^{a_l}=\sum_{j\le L}Q_{lj} E_j
\]
with polynomial $Q_{lj}$ and finite positive exponents, taking a common $L$ over the finite list. Evaluate at a coefficient of modulus one. Each $Q_{lj}$ and each denominator multiplier in $E_j$ costs at most a fixed power of $1+|w|+\max_i|u_i|$. This gives (1).

This monodromy belongs to the explicit auxiliary Lambert equations. The true Helmholtz continuation is needed only on the real observed weak band in the application. In particular this proof does not continue a physical zero curve through a nonphysical branch value.
