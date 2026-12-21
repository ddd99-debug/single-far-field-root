# Hyperbolic meridian segments and the true limiting rays

## AG1. Purpose and notation

This chapter supplies the characteristic continuation used in AQ. In particular it addresses a difficulty with applying FB to an arm that is only *approximately* rotational. A fixed exponential rate of decay in the angular modes need not be available. A general bound by $\exp(C |n| r)$ for the characteristic kernel then does not justify the common-root identity at the limiting complex arguments. Here we prove that on the required products the true field continues with only polynomial costs in the angular mode $n$.

Use the confocal coordinates $(s,t)$ of (K1), and
$$
            \xi=s+it,\qquad \eta=s-it .
$$
An independent pair $(\alpha,\beta)$ in these variables has associated real meridian points
$$
              Q:\ \xi=\alpha,\qquad P:\ \xi=\bar\beta .
$$
The metric used below is the pullback of $(d\rho^2+dx^2)/\rho^2$ on the physical meridian with cylinder radius $\rho$ and axial coordinate $x$. It has the expression
$$
       g(s,t)(ds^2+dt^2),\qquad
       g(s,t)=(1+s)^{-2}+(1+t)^{-2}                             \tag{AG1}
$$
by (K1) and (K4).

Let $D$ be a simply connected meridian open sector of complete real fluid circles in this chart. The weighted total $Y=\sqrt{\rho/b}\,Z$ is smooth with common jets at the corner and bounded derivatives of every fixed order, including the angular derivatives. In a physical match this follows from gluing as in K1. Its Fourier coefficients $Y_n$ solve (FB1). For each $n$ separately the formula (FB2) continues $Y_n$ to $D\times\bar D$. The argument uses the scalar equation, the path independence and the two end differentiations in FB2. There is no summation over $n$ yet.

## AG2. An estimate along a real geodesic

**Geodesic estimate.** If the short geodesic segment of (AG1) from $P$ to $Q$ is in $D$, then
$$
   |Y_n(\alpha,\beta)|
     \le C(1+|n|)^C
       \sup_{PQ}\big(|Y_n|+|\nabla_{s,t}Y_n|\big),               \tag{AG2}
$$
where the right side uses the **real** meridian. Uniform constants work near the origin. Each prescribed finite set of derivatives in the two complex coordinates has the same type of bound using sufficiently many real derivatives and a possibly higher polynomial. The estimates hold also by limits on the sides when the segments are obtained by interior approximation.

Here are the details. A local disk coordinate $p+iq$ puts the physical hyperbolic metric into
$$
             4(dp^2+dq^2)/(1-p^2-q^2)^2
$$
and makes the geodesic segment a real interval. For example write the physical half-plane using the holomorphic choice of $\rho\pm ix$ on the $(s,t)$ plane and use $(w-w_P)/(w+\bar w_P)$ followed by a rotation sending the image of $Q$ to the positive real axis. Direct differentiation gives the metric displayed above. The real diameter is a geodesic, as is clear by reflection or the geodesic equation. All maps and their inverses are analytic with uniform bounds on fixed small complex neighborhoods of the relevant compact charts, including all rotations. Endpoints coinciding are treated directly by the real-slice estimates.

In these coordinates the meridian equation is
$$
 Y_{n,pp}+Y_{n,qq}
      +\left(V(p,q)+\frac{4(1/4-n^2)}{(1-p^2-q^2)^2}\right)Y_n=0 ,
$$
where the factor $V$ multiplying the physical wave number squared is analytic and uniformly bounded independently of $n$. This follows by the conformal scaling of the original meridian equation. In the transformed independent characteristic variables the evaluation at $(\alpha,\beta)$ has both arguments real, equal to the two ends of the interval, because the first undergoes the holomorphic change and the second its conjugate-coefficient change. Thus we evaluate at $q=i\tau$ and $p$ real, where $p-\tau,p+\tau$ are the two ends in some order. The same continuation exists throughout the intervening characteristic diamond up to this time. Both characteristic arguments throughout it are on the real interval in the new coordinate. In particular the two original arguments belong to $D,\bar D$ as required by (FB2).

Set $B(\tau,p)=Y_n(p,i\tau)$ in these coordinates. Then
$$
 B_{\tau\tau}-B_{pp}+(1+n^2 a)B=d B,\quad
 a=\frac4{(1-p^2+\tau^2)^2},\quad d=1+V(p,i\tau)+a/4.             \tag{AG3}
$$
The initial values are $Y_n$ and $iY_{n,q}$ on the real interval. The coefficient $a$ is positive real and uniformly bounded above and below, and its derivatives and $d$ are bounded. We may reverse time. Integrate
$$
        |B_\tau|^2+|B_p|^2+(1+n^2 a)|B|^2
$$
over the real initial interval shortened at both ends at speed one. The derivative of the integral is at most a constant times the integral by (AG3). Indeed the boundary terms are nonpositive by $2|B_pB_\tau|\le |B_p|^2+|B_\tau|^2$, and the interior terms are $2\Re(d B\bar B_\tau)+n^2 a_\tau |B|^2$. This controls the energy by the initial one with a uniform constant. Use the one-dimensional d'Alembert formula with forcing $(d-1-n^2 a)B$. Its integral over the diamond is bounded by a polynomial in $1+|n|$ times the initial data supremum by Cauchy–Schwarz and this energy bound. This proves (AG2) even for arbitrarily short intervals. For derivatives differentiate (AG3) first in $p$. Each added forcing consists of lower derivatives with coefficients of at most quadratic growth in $n$. The same energy estimate with the forcing norm squared added to its right side, followed by the same formula, proves the claim by induction. Apply the argument also to time derivatives, using (AG3) for their initial values and differentiating in increasing total order. The complex characteristic derivatives are linear combinations of these derivatives with uniformly controlled changes of coordinate.

Thus on open sets of pairs with such segments the full sum is holomorphic in both characteristic coordinates for every real $\theta$, with locally uniform estimates after any fixed number of angular differentiations. Indeed the smooth real estimates allow arbitrary polynomial decay by integration by parts. The segment condition is used geometrically on real points before continuation.

## AG3. The inward bow of the geodesics

Suppose
$$
 D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\},
                   \qquad r=|\xi|,                              \tag{AG4}
$$
where $\delta$ is smooth and flat at zero. Take $\beta=r e^{i\phi}$ with
$$
       0\le\phi\le\pi/2-\max(0,\delta(r)),\qquad
                           |\alpha-\beta|<r^4 .                  \tag{AG5}
$$
Then the short geodesic from $P$ to $Q$ is in $D$ for small $r$, with a possible endpoint on the side at the limiting value of $\phi$. The reflected assertion with $\alpha$ fixed near the lower limiting ray and $\beta$ varying follows by conjugation and interchange of the two arguments.

To verify this, the segment remains at distance $O(r)$ from the vertex, and differs from its straight chord by $O(r^2)$ with the same estimate for derivatives in a unit interval parameter. This follows by the coordinate formula in AG2, parametrizing the real diameter by its affine coordinate and using bounded second derivatives of the inverse. Away from $\phi=\pi/2$ the chord has $s\ge c r$, so it lies well inside. Work from now on at $\phi$ sufficiently close to $\pi/2$. Write $u=t(P)<0<v=t(Q)$, with $-u,v$ comparable to $r$. The geodesic is a graph $s=S(t)$ with $S'=O(r)$ by the chord estimate, since its chord slope is $O(r^3)$. For $l=\frac12\log g$ the graph equation is
$$
             S''=(1+(S')^2)(l_s-l_t S').
$$
It follows by differentiation of the length functional $\int e^l\sqrt{1+(S')^2}\,dt$. Since $l_s(0,0)=-1/2$, we obtain $S''\le -1/4$ for small radii. In particular
$$
             S(t)\ge s(P)-C r^3(t-u)+(t-u)(v-t)/8 .              \tag{AG6}
$$
For $u\le t\le0$ the lower side of (AG4) is a smooth flat graph $s=L(t)$ with $s(P)\ge L(u)$ and $|L'|=o(r)$ on this interval. Inequality (AG6) gives $S>L$ except possibly at $P$. On $0\le t\le v/2$, $S\ge c r^2$ by (AG6) and $s(P)\ge0$. On $v/2\le t\le v$ the positive $t$ is comparable to $r$, and the other side of (AG4) is not reached since any negative $s$ here has modulus at most $C r^4$. This proves the assertion. In particular, even at $\phi$ tending to $\pi/2$ the transverse disk $|\alpha-\beta|<r^4$ in the **other** characteristic argument is available. A straight chord alone would not supply this disk.

## AG4. Expansion and the exposed identity

On the pairs (AG5) the full Taylor expansion through every finite degree, including its fixed differentiated estimates, holds for the continued field. We give a useful justification with polynomial costs. For an assigned degree $m$ take the polynomial of the real meridian jets of $Y_n$ through degree $m$. Its coefficients decay faster than any inverse power of $1+|n|$. On the real segment the remainder through $k$ derivatives is $O(r^{m+1-k})$ with the same type of rapid decay by the common smooth estimates. The polynomial residual in the meridian equation vanishes through degree $m-2$ and so is $O(r^{m-1})$ throughout the small complex chart of size $O(r)$, also with rapid decay, by analyticity of the equation coefficients and the polynomial dependence on $n$. After the coordinate change in AG2 this residual times the conformal factor is an additional forcing in (AG3). The same energy and d'Alembert estimates give at worst a polynomial factor in $n$ for the forcing and the initial remainders, without a negative power of the interval length. Fixed derivatives consume at most a fixed number of powers of $r$ by the differentiated version, including the initial values obtained from the forced equation. Taking $m$ sufficiently large therefore gives any stated finite expansion order, with the higher polynomial terms then estimated directly. This proves the assertion after summation.

Suppose both formal axes are zero for the field, and let $\pi(s)$ denote its formal pressure $Y_t(s,0)$ as in FB1. Suppose also the actual positive arm, with zero Taylor series of its transverse displacement, is a common zero of the two real components. On an open angular arc where some component has leading nonzero pressure $s^{j-1}C(\theta)$, uniformly nonzero after shrinking the arc, suppose as in FB3 that its leading field polynomial there is a nonzero multiple of $(\xi^j-\eta^j)/(2i)$. The actual continued values at the upper limiting point of (AG5) then satisfy the collinearity test
$$
   |\det(p_*(\beta),Y(\beta,\beta,\theta))|
                   \le C_M r^M |Y(\beta,\beta,\theta)|           \tag{AG7}
$$
for any fixed $M$ and a sufficiently long truncation $p_*$ of $\pi$. This includes boundary values by limits.

Indeed, for each such $\beta$ the chosen component has a simple root in $\alpha$ differing from $\beta$ by $O_m(r^m)$ for every fixed $m$. At the center the value is flat by the diagonal formal trace. Its derivative in $\alpha$ has size at least $c r^{j-1}$ and the second derivative is $O(r^{j-2})$ on (AG5), by the expansion just proved. Rouché's theorem on circles of radius $r^m$ with $m\ge5$ gives the claim with uniqueness in the disk of radius $r^4$. This root continues holomorphically with $\beta$ in the open sector swept by (AG5) and a small extension about the initial positive ray, using the same geodesic criterion there. The actual positive common arm supplies an arc of roots in that starting region for each real $\theta$. Thus the second component vanishes on the same graph by the identity theorem, and by continuity at the endpoint. Integrating $Y_\xi$ from this root to $\xi=\beta$ gives (AG7) since $2iY_\xi$ on the diagonal has the formal series $\pi(\beta)$ and a component of the integrated average has size at least $c' r^{j-1}$. At the lower end use $-2iY_\eta$ instead. No complex angular strip and no analyticity of the physical negative wall are used.

This geodesic argument proves the true endpoint test before any radial construction, weight or angular cutoff. It does not assert analyticity across an arbitrary wall.
