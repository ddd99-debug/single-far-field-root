# NEX56-04. Uniform exclusion of an incoming pressure loss above exponent 0.389

Assume the one-sheet finite expanding alternative and the two physical, coefficient-one signs with NLS45-09, NHQ46-02. Put
\[
     a_*=\frac18+\frac18\sqrt{\pi\sqrt2}<0.389 .
\]
At the pressure peaks of NHQ46-02 with $\alpha>a_*$, every low active child satisfies
\[
   1<\lambda\le t_Y/t_X\le C,
\]
and the incoming normalized anchor in the **winning signed entry** of the parent is nonzero as a holomorphic function in the child's angular half-plane, on every convergent subsequence. This includes multiple and ramified outputs. A zero of the normalized anchor precisely at the central point is not excluded. No univalence of an active child map is asserted.

## 1. The actual limiting pair under pressure loss

Take an offending low child, either $t'_j/t_j\to\infty$ or $t'_j/t_j$ bounded with the child's normalized incoming anchor identically zero. Use the notation of NEX56-02. The input and child windows must have diverging disk hyperbolic separation. In the latter case, bounded separation would simply reparametrize the nonzero input anchor on a half-plane chart. Write $Y_j=\eta_j e^{-t'_j}$, $|\eta_j|=1$, and
\[
           y_j(v)=\psi(\eta_j e^{-t'_j v}),\qquad \Re v>0 .
\]
By NEX56-02 §3 and univalent distortion on compact sets, a subsequence of $(y_j(v)-x_j(1))/a_j$ tends to a nonconstant univalent function $\omega(v)$ on the half-plane. Its image and that of $\chi$ are disjoint. Indeed any common interior value would belong to both approximating images on fixed compact subwindows by local convergence and nonzero derivatives, contradicting the disk univalence of $\psi$ on the two separated windows. The parent direction is allowed to depend on $j$.

Pass to the normalized weighted cosine on the two independent angular variables, with coherent determinations on compact exhaustions. It has a holomorphic limit $Z(z,v)$ on the product of right half-planes. The same proof as NEX56-02 (1), or the direct N357 estimates before passing to the limit, gives
\[
             |Z(e^r,v)|\le C e^{-\alpha r}
           \qquad (r\ge0,\ \Re v>0),                                \tag{1}
\]
with $C$ independent of $v$. More explicitly, for each fixed $v$ the contribution of the second incoming leg vanishes. For unbounded depth ratio use the radial gap, and otherwise the unbounded angular separation and the hypothesis of zero normalized limit on the second window. For $z$ in a compact subset replace $r$ by $\log\Re z$, allowing a fixed factor if this is negative, as in NHQ46-02 (2). This proves local normality. Once (1) of NEX56-02 is applied at fixed $v$, the first contribution in modulus is exactly $|T_{\chi-\omega(v)}F(r)|$, with uniform operator bound independent of the omitted position by NEX56-01. The same inversion shows $Z\not\equiv0$ even on the restricted ray times the second half-plane. The genuine mixed equation gives
\[
     \partial_r\partial_v Z(e^r,v)=K(r,v)Z(e^r,v),\qquad
     K(r,v)=
     \frac{e^r\chi'(e^r)\omega'(v)}{4(\chi(e^r)-\omega(v))^2}.         \tag{2}
\]
The fixed-frequency term vanishes under the two shrinking input-chart derivatives. The $1/4$ in (2) is precisely the three-dimensional weight coefficient.

There is a nonempty holomorphic finite multiset $\mathcal V(z)$ of points in $\Re v>0$ at which $Z(z,\cdot)$ vanishes, defined for all $\Re z>0$. To see this, group the actual output germs at $X_j(1)$ by bounded disk hyperbolic distance after subselection. Under the finite-product Schwarz estimate in NHQ46-02 the group containing $Y_j$ remains in a compact part of its angular $v$ chart over each fixed compact connected parameter window about 1, separated from the other groups. The estimate holds in both directions by interchanging initial and final parameters. Thus the group's monic polynomial in $v$ has holomorphic coefficients and a locally convergent subsequence on the full half-plane. Its roots stay interior, with the asserted vanishing in the limit by the bounded prescribed plane and entire sine at true low roots. Reduce the monic polynomial if necessary by taking distinct roots over the meromorphic function field. Away from the discrete discriminant and coefficient singularities the resulting coefficients are symmetric functions of distinct interior positions, hence locally bounded at the deleted points and extend there. At an isolated collision the order of vanishing of $Z(z,\cdot)$ is at least the limiting multiplicity by convergence from regular parameters, with the identically zero function permitted in an individual fiber. In what follows use this reduced multiset.

## 2. The area price and the moving divisor

For each $r\ge0$ the area bound
\[
               \int_{\Re v>0}|K(r,v)|^2\,\frac{dA(v)}{\pi}
                                  \le\frac1{64}                     \tag{3}
\]
follows from disjoint univalence. In fact the map $(\chi(z)-\chi(e^r))^{-1}$ in the disk coordinate $\zeta=(z-e^r)/(z+e^r)$ is univalent meromorphic with its pole coefficient $1/(2e^r\chi'(e^r))$. The complement of its image has area at most $\pi$ times the squared modulus of this coefficient. This follows by integrating the area inside the image of $|\zeta|=\rho$ and letting $\rho\uparrow1$, as in N420. The reciprocal chart $(\omega(v)-\chi(e^r))^{-1}$ has image in that complement. Apply the area bound to its derivative and include the factor $e^r\chi'(e^r)/4$.

Use the modulus of the finite Blaschke product
\[
       B_r(v)=\prod_{\lambda\in\mathcal V(e^r)}
                              \frac{v-\lambda}{v+\bar\lambda},
       \qquad D_r(v)=P(|B_r(v)|).
\]
Here $P$ is as in NEX56-03, with no reference to the pressure maximum. For fixed $v$ the modulus is that of a holomorphic half-plane-to-disk function of $z=e^r$, obtained by replacing each factor by $(\lambda-v)/(\lambda+\bar v)$ with $\lambda\in\mathcal V(z)$. The product is holomorphic by symmetry even at collision points. Schwarz–Pick and the hyperbolic length of the positive ray give
\[
                    D_s(v)\le D_r(v)+s-r,\qquad s\ge r.             \tag{4}
\]
In particular there is no loss depending on the number of sheets or a derivative of an inverse label.

## 3. Contraction

Fix $0<\gamma<\min(1/2,\alpha)$ and let
\[
   M=\sup_{r\ge0,\ \Re v>0}
              e^{\alpha r-\gamma D_r(v)} |Z(e^r,v)|\in(0,\infty)
\]
by §1. The $v$ derivative at time infinity vanishes locally uniformly by (1) and Cauchy. Integrating (2) from $r$ to infinity and using (4), (3) and the triangle inequality in $L^2$ yields
\[
  \left(\int_{\Re v>0}|\partial_v Z(e^r,v)|^2
                           e^{-2\gamma D_r(v)}\,\frac{dA(v)}{\pi}\right)^{1/2}
                 \le \frac{M e^{-\alpha r}}{8(\alpha-\gamma)} .      \tag{5}
\]
For the unweighted integral use (1), (3) in exactly the same way, which proves its finiteness. The order of vanishing on the divisor is valid by §1. Apply NEX56-03 to $Z(e^r,\cdot)$, obtaining
\[
             M\le \frac{\sqrt{\pi/\sin(2\pi\gamma)}}
                              {8(\alpha-\gamma)} M .
\]
At $\gamma=1/8$ this is impossible when $\alpha>a_*$. This proves the assertion.

The result goes beyond the large-slope single-edge comparison in one respect: a full normalized pressure loss is excluded even for small slopes above $a_*$ and with an arbitrary finite critical-value pattern, and the estimate does not have an exponentially growing price in the number of sheets. It still permits NEE51-7 type nonzero two-sided transfers. At or below $a_*$ this particular norm estimate need not be a contraction. The true unit incident wave is used in the antecedents supplying the two-sided peaks and bounded low identities. A free extra transverse field of the R998 type cannot be inserted in their sublinear high-variable estimates. The bare limiting differential identity (2) by itself would not distinguish such input.
