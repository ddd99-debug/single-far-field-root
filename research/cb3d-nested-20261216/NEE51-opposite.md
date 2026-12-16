# NEE51-7. Opposite angular windows and an obstruction to using one edge alone

Use N424–426 at $p=14/3$. Here is a normal-pair countertest for the remaining angularly separated regime. It has two opposite physical accesses coming from **one actual univalent disk chart**, as well as an expanding angular holomorphic map. The test realizes the limiting mixed equation, holomorphic two-entry size bound (use proportional entries if desired), record and zero on one edge. It does not realize the physical walls, the whole successor correspondence, or the radiating pair.

## 1. The model

Take $0<d<1$ and a fixed $\Lambda>1$ close to one. For $\Re z,\Re w>0$ put
\[
  r=\frac{z}{z+d w},\quad r_*=\frac1{1+d\Lambda},\qquad
  H(t)={}_2F_1(\tfrac12,\tfrac12;p+1;t).
\]
The arguments $r$ and $1-r$ avoid the real cuts $[1,\infty)$, since $z/w$ cannot be negative real. Continue from $(0,1)$ on the slit plane. Define
\[
 B=-\Lambda^p\frac{H(1-r_*)}{H(r_*)},\qquad
 Z(z,w)=\frac{z^{-p}H(1-r)+B w^{-p}H(r)}{H(1)} .                    \tag{1}
\]
Here $H(1)>1$ is finite by the convergent positive series or Euler integral and $p>0$. Thus for $1<\Lambda<H(1)^{1/p}$ and sufficiently small fixed $d>0$, $|B|<1$.

The exact identities are
\[
  Z_{zw}=-\frac d{4(z+d w)^2}\,Z,\qquad Z(z,\Lambda z)=0.
\]
Indeed for $z^{-p}V(r)$ the equation reduces to
\[
          r(1-r)V''+(1-p-2r)V'-\tfrac14 V=0 ,
\]
which holds for $V(r)=H(1-r)$. Exchange the two scaled arguments for the other term. The traces toward the two real infinities are $F(z)=z^{-p}$ and $G(w)=B w^{-p}$. The first attains the upper record at $z=1$ and both satisfy the anchor bounds at slope $p$. One has
\[
                 |Z(z,w)|\le C((\Re z)^{-p}+(\Re w)^{-p}) .
\]
For completeness, $H$ is bounded on the slit plane. Up to its fixed normalization the Euler formula is the integral on $s\in(0,1)$ of
$s^{-1/2}(1-s)^{p-1/2}(1-st)^{-1/2}$.
At modulus $T=|t|$ bound the last modulus by $|1-sT|^{-1/2}$. For $T\le1$ the upper integral is finite at $T=1$. For $T\ge1$ use $u=sT$ and drop $(1-s)^{p-1/2}$, giving a bound $C T^{-1/2}(1+\log T)$ by the integrability at $0,1$ and the $u^{-1}$ tail. The Euler formula itself follows by expanding at zero and integrating termwise with the beta integral, followed by analytic continuation.

## 2. Same physical chart

Write $a=i\tau$, $0<\tau<1$, and take
\[
 m(X)=\frac{X+a}{1+\bar a X},\quad J(X)=X+1/X,\qquad
        \psi(X)=\frac1{J(m(X))-J(a)} .
\]
This is a meromorphic univalent exterior chart of a circular arc, with its simple pole at zero and the symmetry $X\mapsto-\bar X$. Indeed $J$ is univalent on the punctured disk with exterior image the complement of $[-2,2]$, and the Möbius operations are invertible. The pair $-i,i$ maps to the same regular physical arc point. The inward first derivatives in the exponential coordinates $X=-i e^{-t z},Y=i e^{-t w}$ are opposite with ratio of their magnitudes
\[
                   d=((1-\tau)/(1+\tau))^2 .
\]
These fill $(0,1)$. The normalized physical charts after translation and common rescaling are $z,-d w$. Consequently the weighted inverse-square coefficient on this pair tends precisely to the displayed one; the smooth frequency term vanishes at this scale. For a single expanding angular choice use
\[
              Y=-X\exp[-(\Lambda-1)(1-iX)].
\]
Near the rim this has $-\log|Y|\ge(1+(\Lambda-1)/2)t_X$ from $1-\Re(iX)\ge 1-|X|$, and the scaled map between the two windows above tends to $w=\Lambda z$.

Thus a blanket contraction deduced only from two disjoint physical charts, their cross-potential, an expanding dilation and one zero edge would be false. Proportional copies of (1) do not replace independent genuine wave columns. The next observation shows where a second edge imposes a different constraint.

## 3. Exclusion of fixed reciprocal angular dilations

In the genuine setting let $\alpha,\beta$ be distinct fixed angles, and take the N424 scales $r_j,U_j$. Suppose the two windows
\[
           X=\alpha e^{-r_j z},\qquad Y=\beta e^{-r_j w}
\]
have nonzero limiting remote profile $F$ on the first window for a selected entry. Use $H_0=\{\Re z>1\}$. Suppose actual active choices in the first-to-second window scale to $w=\Lambda z$ and in the reverse direction to $z=\Lambda' w$, where both constants are greater than one. Here availability in the limit at every fixed coordinate in $H_0$ suffices. These hypotheses are inconsistent.

Normalize $Z(X,Y)/U_j$ and choose the actual determinations on simply connected product exhaustions. N424 (2) gives local normality and a limiting holomorphic $Z_*(z,w)$ with bound $C((\Re z)^{-p}+(\Re w)^{-p})$ on $H_0^2$, since the original angular separation stays positive. In particular the same constant applies across the scaled diagonal for these **different** windows. The limit is nonzero. Indeed if it were identically zero, apply N426 §1's comparison with the second variable real and tending to $+\infty$, always taking the physical scaling limit first. For the first terminal anchor the limiting modulus is $|F(z)|$; on every fixed backward interval the first window remains in the same angular coordinates with real part $(\Re z)e^\tau$. The first kernel integral is bounded by $.17(\Re z)^{-p} \sup_{H_0}(\Re u)^p |F(u)|$ from N420, using the uniform exponent-4 tails as in N426. The second anchor and integral are $O(w^{-p})$, and the corner vanishes. Taking the supremum gives the same contradiction to $F\ne0$. The argument uses only the separated two-window case of N420.

N426 (5) gives the limiting equation
\[
                  (Z_*)_{zw}=B(z,w)\,Z_*,\qquad
                   |B|\le (16\Re z\,\Re w)^{-1}.
\]
Indeed the disk diagonal term vanishes at this angular separation. The physical $h^2$ term vanishes by the actual small physical derivatives, and the factor $1/4$ stays on the residual in (5). Extract a common subsequence for the bounded holomorphic coefficients. Each limiting edge is a Dirichlet zero by the bounded value at a true low pair and $U_j\to\infty$. On a real strip use $z=e^{v-u}$, $w=e^{v+u}$. Its boundaries are $u=-(\log\Lambda')/2$ and $u=(\log\Lambda)/2$. Then
\[
                 Z_{vv}-Z_{uu}=4zw B Z,\qquad |4zw B|\le1/4 .
\]
The energy $\int(|Z_v|^2+|Z_u|^2+|Z|^2)\,du$ has derivative bounded in modulus by $5/4$ times itself. The boundary terms vanish because $Z_v=0$ at both boundaries. Cauchy estimates on fixed relative enlargements and the displayed decay of $Z_*$ give energy $O(e^{-2pv})$ for large $v$. Comparison backwards forces zero, just as in N426, and holomorphic identity on the product contradicts the nonzero limit. No actual regular diagonal was put between these two windows. Both edges were essential.
