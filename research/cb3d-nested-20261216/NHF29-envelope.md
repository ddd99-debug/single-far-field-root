# NHF29. A small logarithmic upper bound for the entire true scattered band

Work in the physical one-axial-puncture alternative and use NDT28-area, NDT28-phase with their fixed test $J$, $\Phi_n$, $D_n$, $K_n$, $g_n$. Fix $0<\delta\le1$ and write $x=\Phi_n(z)$, $v(t)=\max(1,|t|/n)$. For arbitrarily large levels satisfying both NDT28 conclusions there is a disk analytic $D=D_{n,\delta}$ with
\[
 |D|\le1,\qquad \int |1-D|^2\,\frac{d\theta}{2\pi}=o(D_n/\log n),
 \quad
 |D(z)e^{-n}G_\sigma(t,x)|\le C_\delta\exp\{\delta v(t)^8/16\}         \tag{1}
\]
whenever $|z|\ge C_0\ell_n$, $|t|\ge1/2$, on both actual signs and determinations. The constant $C_0$ is fixed so that $|x|\le1/8$ there. The estimate at the boundary uses almost every radial angle. Here $G_\sigma(t,x)=\sqrt{t-x}\,s_\sigma(t,x)$ is the weighted actual scattered wave. One sequence can be chosen for countably many $\delta$, including $1/l$ for positive integers $l$, and the simultaneous levels of N213 for any fixed countable list of ratios. Bounds are always for each fixed choice.

## 1. Restoring the angular tails in the distance estimate

Use all retained intervals, $b_p$, $b_p[A]$ and the threshold $P(n,j,l)$ of NDT28-area §2. Write $j$ for the dyadic deficit, $l\ge0$ for the first depth index and $p\ge0$ for subdivisions within its angular interval. Let $B_{j,l}$ denote the nonnegative truncated sum of that note and $T_{j,l}$ the omitted remainder
\[
 T_{j,l}=\sum_{p>P(n,j,l)}(b_p-b_p[2^{p/2}]).
\]
Put $w=j^{5/4}$, and define
\[
 R_0=n\left(\sum_{j,l} B_{j,l}^2/w^2\right)^{1/2},
 \qquad R_1=n\sum_{j,l} T_{j,l}/w,\qquad R=R_0+R_1 .
\]
The sums run over the same range $j\le n^{3/4}$ as there. With this choice $j^2/w^2=j^{-1/2}$ is still summable over dyadic $j$, even with a factor $1+\log j$. The proof of NDT28-area (9) including its small disk refinement gives
\[
       \int^{T}_{n_0} \frac{\mathbb E R_0^2}{nD_n}\,dn
                                            =o(\log\log T).
\]
The expectation is angular. We claim
\[
       \int^{\infty}_{n_0} \frac{\mathbb E R_1^{8/5}}{nD_n}\,dn<\infty .
\]
Indeed each individual summand of $R_1$, at indices $j,l,p$, has squared integral in this measure (including angle) at most $C2^{-l}j^{-1/2}$ by (7) there. Its support has measure at most $C 2^{-5p/12}$: the angular cost is at most $C2^{-p/2}$ by (5) there, and $p>P$ implies $\log n\le2^{p/12}$. Interpolate these bounds by Hölder and sum the $L^{8/5}$ norms. Consequently at selected levels
\[
           \mathbb E(R_0^2+R_1^{8/5})=o(D_n/\log n).                   \tag{2}
\]
The exceptional sets for the normalized inequality with any fixed positive threshold have $o(\log\log T)$ measure up to $T$ in $dn/(n\log n)$. This is the same selection as N213 §1, so intersection and diagonal choice are valid. The use of $5/4$ in place of $3/2$ only strengthens the original estimate on good angles.

At almost every angle, with no further deleted tail, a point of depth at most $1/2$ with $n-\log J(x)\le j$ has remaining radial **physical** length at most $R j^{5/4}/n$. This follows from the covering by retained intervals and the bound by the full untruncated sum therein. Empty portions are ignored.

## 2. The logarithmic bound with an eighth-power weight

At a terminal angle let $A=\int_{1/2}^1|\Phi_n'(r e^{i\theta})|^2dr$, with bounded angular mean. For each $v\ge1$ consider $|t|\le nv$, $|t|\ge1/2$. The propagation proof of NDT28-area §3 on this strip has homogeneous cost at most $C\exp(C\sqrt{nv|x-x'|})$ with an absolute constant for the fixed experiment. After multiplying by $e^{-n}$ and integrating the derivative in $t$, the short anchor has bounded modulus. The start and the earlier pieces (deficit exceeding the largest dyadic $j$ or radius below $1/2$) contribute at most
\[
          C(1+\sqrt A)\exp\{-c n^{3/4}+C\sqrt{nv}+C\log(nv)\}.
\]
Here $n/D_n\gg n^{3/4}$ and all physical endpoints are bounded. The short-test plane subtracted from the forcing has an even larger gap. After multiplying by $\exp(-\delta v^8/16)$ this contribution is uniformly at most $(1+\sqrt A)\exp(-c' n^{3/4})$ for sufficiently large $n$ depending on $\delta$, since maximizing $C\sqrt{nv}-c_\delta v^8$ costs $O_\delta(n^{8/15})$.

On the remaining dyadic portions use the full length bound from §1 both for endpoint distance and for integration of the forcing. Their sum costs at most
\[
      C vR\sum_{j\ {\rm dyadic}} j^{5/4}
                      \exp(-j/2+C\sqrt{vR}\,j^{5/8})
           \le C vR\exp(C(vR)^{4/3})
\]
by Young's inequality. The first dyadic term includes deficit between zero and one. The logarithm of this bound after the same weight is at most $C_\delta(1+R^{8/5})$, since maximizing $C(vR)^{4/3}-c_\delta v^8$ costs $O_\delta(R^{8/5})$.

Define the nonnegative upper envelope on $C_0\ell_n\le |z|<1$
\[
 u_n(z)=\log^+\left(
   \frac{e^{-n}}{C_\delta}
       \sup_{|t|\ge1/2,\ \sigma,\ {\rm marks}}
            |G_\sigma(t,x)|e^{-\delta v(t)^8/16}\right).
\]
For $R\le1$ the late terms and the short anchor are uniformly bounded after weighting, so by taking $C_\delta$ large their sum in the envelope argument is at most $1/2$. When $R>1$ the logarithmic contribution is bounded by $C'_\delta R^{8/5}\le C''_\delta(R_0^2+R_1^{8/5})$ there, splitting at $R_0=1/2$. The early contribution is absorbed by $\log(1+s)\le s$ and the bounded mean of $\sqrt A$. Hence the radial boundary envelope has
\[
                        \mathbb E u_n^*=o(D_n/\log n).               \tag{3}
\]

This envelope extends by zero to a nonnegative subharmonic function on the disk. In fact it vanishes near the inner circle by the compact starting bound of R2243 and the eighth-power weight. On compact annuli the weighted supremum is continuous and subharmonic after taking $\log^+$, by the same compact-end bound at infinity and analytic local determinations at finite $t$. At fixed $n$ its values on all outer radii have an integrable dominating function $C_{n,\delta}+\log(1+A)$ by the crude homogeneous bound and full radial length as in NMA26-price. Radial values converge almost surely by the nonzero physical terminal point and compact-end continuity. Thus $u_n$ is bounded by the Poisson integral of $u_n^*$. Take $D=\exp(-H)$ where $H$ is the analytic function having this Poisson integral as real part and real initial value. This proves the last bound of (1). The first two follow from nonnegativity and
\[
                 \int |1-D|^2\le2(1-D(0))\le2\mathbb E u_n^* .
\]
The function $D$ only bounds exceptional angles for the proof. It makes no change to the physical incident wave or either scattered profile.
