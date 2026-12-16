# NLP39-01. Uniform exterior short tests at a physical polar puncture

## Scope and coordinates

Suppose there is a true strictly nested pair with the prescribed unit incident plane and identical full complex far field. Assume $A$ meets the rotation axis. On this branch suppose that the genuine scattered germ from infinity continues as a single-valued real Helmholtz solution off one point $o$ of the axis, and that the original normalized fields have the continuation of R2243 on the marked radial cover. This is supplied, in particular, by NRS-8 and NRS-9 in the one-to-one polar case of NRS-7. The purpose here is to allow $o$ to be **on the real inner boundary**. We do not require that a unilateral $C^\infty$ continuation be removable.

Take the axis to be the $z$-axis with the prescribed direction $+e_z$, set $o=0$, and divide both fields by the same unit phase of the plane at $o$. The incident coefficient in these coordinates is exactly one. Write
\[
 x=z+i\rho,\quad y=z-i\rho,\qquad
 Z_\sigma(x,y)=\sqrt{x-y}\,U_\sigma(x,y),\quad \sigma=\pm .
\]
Here $\rho$ is signed radius. The two entries are the actual total and the analytic continuation of its real-space conjugate. In the notation of NRS-8 the translated variables are $a=i y,\ c=i x$. Keep both marks of $\sqrt{xy}$ and the transported sign of the weight. As in R2243 and N183 the unweighted entries are symmetric and holomorphic on this radial cover, including across $x=y\ne0$. Over the real fluid with $y=\bar x$ one determination is physical. The two physical boundary surfaces project to complete signed Jordan meridians as justified in NLP39-02. Denote the inner one by $\Gamma_A$ and its exterior by $E_A$ in the signed plane.

We claim that near a pole $0\in\Gamma_A$ the two true tests
\[
           J_\sigma(x)=\max_{1\le |t|\le2,\ {\rm both\ marks}}
                           |Z_\sigma(x,t)|
\]
are uniformly bounded on $\overline E_A\setminus\{0\}$. The same assertion holds with any fixed compact test annulus away from zero. For fixed $|x|\ge c>0$ in a bounded disk this already follows from compactness of the actual continuation. The issue is uniformity at the single omitted point.

## A real Cauchy triangle

The axis pole of the smooth embedded rotational boundary admits a smooth signed graph $z=\phi(\rho)$ near $0$, with $\phi(0)=\phi'(0)=0$. Indeed the invariant tangent plane is the plane normal to the axis. Fix a small $R>0$. For $s\in(0,R]$ put
\[
           x_s=\phi(s)+e\delta+i s,\qquad y_s=\overline{x_s},
\]
where $e=\pm1$ points into the fluid, $0<\delta<\delta_0$ and $\delta_0\le R/16$. All these real meridian points are in the exterior of $A$. Use the true joint spatial determination on the diagonal, and continue it over the triangle $r\le s\le t\le R$, with $r>0$ arbitrary. Both coordinates are nonzero and $|x_s-y_t|\ge s+t$. There is a single consistent determination there by lifting from the diagonal. Write $F(s,t)=Z_\sigma(x_s,y_t)$.

Exterior smooth Dirichlet regularity for the fixed $A$ bounds $U_\sigma$ and its first real derivatives up to the fluid wall, including the pole. On the real diagonal, the two complex partial derivatives of $U_\sigma$ are obtained by the fixed linear transformation from $\partial_z,\partial_\rho$. Hence
\[
                  |F(s,s)|\le C\sqrt{s},\qquad
                  |\partial_t F(t,t)|\le C/\sqrt t .
\]
The derivative in the second bound is the partial derivative with $s$ held fixed. The full axisymmetric equation,
$U_{zz}+U_{\rho\rho}+\rho^{-1}U_\rho+k^2U=0$,
gives
\[
      Z_{xy}=\left(-k^2/4+1/[4(x-y)^2]\right)Z.
\]
Consequently $F_{st}=K F$ with
\[
                 |K(s,t)|\le (1+C R^2)
                       \left(k^2/4+1/[4(s+t)^2]\right)
\]
since $|x_s'|,|y_t'|\le 1+C R^2$. Integrate the second partial derivative back from the diagonal at each $v$ to obtain
\[
 F(s,t)=F(s,s)+\int_s^t F_t(v,v)\,dv
                      -\int_s^t\int_s^v K(u,v)F(u,v)\,du\,dv .
\]
Let $M_r=\sup_{r\le s\le t\le R}|F(s,t)|/\sqrt t$. Each such norm is finite for fixed $\delta,r$. The singular part of the last integral is bounded by
\[
 \frac{1+C R^2}{4}M_r
       \int_s^t\sqrt v\int_0^v\frac{du}{(u+v)^2}\,dv
       \le \frac{1+C R^2}{4}\,M_r\sqrt t .
\]
The constant part costs at most $C k^2R^2 M_r\sqrt t$. Choosing $R$ small for this fixed geometry and frequency yields $M_r\le C+\tfrac12 M_r$ uniformly in $r,\delta$. In particular $Z_\sigma(x_s,y_R)$ is bounded for all $0<s<R$. The same proof with $-i s$ gives the lower half of the signed plane. It avoids smoothing or discarding the radial singular potential.

## The full short annulus and large profiles

For $0<s\le R/4$ we have $|x_s|\le R/3$ after reducing $R,\delta_0$. Keep $y_R$ as one starting coordinate. The other initial trace at $x_{R/4}$ is uniformly bounded for $y$ in $R/2\le |y|\le 3$ by compactness and the actual continuation, on both marks. Travel in $y$ from $y_R$ to any requested test coordinate in $1\le|t|\le2$ on bounded-length paths in this annulus, allowing an extra turn about zero. For the $x_s$ leg and this $y$ leg the mixed coefficient is uniformly bounded. The rectangular mixed equation has the two bounded traces just proved, on the compatible determinations by continuation from their corner. Its integral equation bounds the solution by a constant times
$\sum_{n\ge0} C^n/(n!)^2$ from the two ordered integrations. The added turn gives the other radial mark of $U_\sigma$ at the same endpoint, and the weight sign is immaterial for the bound. This proves the test assertion for all sufficiently small upper and lower half points of the indicated exterior. By continuity away from zero it covers the real axis and the boundary itself by approach. Choosing $R$ smaller in relation to any fixed annulus gives the additional assertion.

In particular for all sufficiently large levels **every original short compactum**, of one sign or both, including the filled compactum, lies in
\[
             \operatorname{int}(\Gamma_A)\ \cup\ \{0\}.              \tag{1}
\]
Indeed the defining superlevels away from zero lie strictly inside the inner Jordan domain, and every point of the exterior or of its boundary other than 0 can be joined to infinity without meeting them. This also holds if $0$ is strictly inside the inner meridian, directly by compactness. No such assertion is made for the artificial smooth upper comparisons in NLD38-3.

There is also a uniform entry estimate for the prices of NHD38-depth when initial points approach the pole on $\Gamma_A$. In the fixed small disk, integrate
\[
 \partial_x H_\sigma(t,x)=V(t,x)G_\sigma(t,x),\qquad
 G_\sigma(t,x)=G_\sigma(1,x)+\int_1^t H_\sigma(\tau,x)\,d\tau
\]
for the weighted **scattered** $G_\sigma$ and $H_\sigma=\partial_tG_\sigma$ of NHA37-reverse, with $|V|\le C$ on $|t|\ge1/4$. The traces $G_\sigma(1,x)$ on both marks are bounded by the preceding assertion and boundedness of the subtracted plane at the short test. Along $x_s$ in $s\le R/4$ the path length is bounded. The initial derivative at $x_{R/4}$ has log upper bound $C(1+\sqrt{|t|})+C\log(2+|t|)$ on this cone by the compact-parameter scattered expansion of R2243 and Cauchy estimates. Each Volterra iteration integrates one $x$ and one $t$, using a fixed compatible path to $t$ of length $O(1+|t|)$ in the cone. Thus its amplification is at most $\sum_{n\ge0}(C(1+|t|))^n/(n!)^2\le C'e^{C'\sqrt{1+|t|}}$. The compact initial derivative and the bounded affine forcing give the same log bound uniformly along the whole $x$ leg, hence on the inner meridian by taking $\delta\downarrow0$. This argument uses the scattering term since the growing plane would have log cost of order $|t|$ at a large complex $t$. In particular $P_M(X_0)=o(N)$ at all these starts, for both $M$ in NHD38-04. The early large-price ascent in that proof needs only this bound, not literal vanishing of the price at the start.

A possible isolated essential singularity inside the missing physical side has not been removed. The bounded short tests and the full real continuation on the punctured region are different conclusions. Neither short-test estimate alone would exclude an added mixed field.
