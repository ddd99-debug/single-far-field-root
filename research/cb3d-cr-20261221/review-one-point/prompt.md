Run_id: 20261221T132239Z_2450f6a7fc1f. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 

Use the mirrored physical room at the circular crossing. With the true exterior field and the real Dirichlet modes, prove PD and the additional conditional terminal theorem OP. In OP, only the local positive extension specified in (OP.1) is needed from the disk assumptions, along with actual open-face analyticity. Check all estimates through the true conormal including the full spatial cone, constants under order-dependent rescaling, the angularly localized deformations and the final series. No construction of data satisfying the divergent series is asserted.
# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

. Proof:
# theorem thm:signed_wall_one_point

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 

Use the mirrored physical room at the circular crossing. With the true exterior field and the real Dirichlet modes, prove PD and the additional conditional terminal theorem OP. In OP, only the local positive extension specified in (OP.1) is needed from the disk assumptions, along with actual open-face analyticity. Check all estimates through the true conormal including the full spatial cone, constants under order-dependent rescaling, the angularly localized deformations and the final series. No construction of data satisfying the divergent series is asserted.
# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

## proof
# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

## PD2. Two real quadrants and a localized complex change

Use a small box $0<X<R,\ 0<Y<R,\ \theta\in\mathbb R/(2\pi\mathbb Z)$ and one of the two charts
$$
       u=X+H(\sigma Y,\theta),\qquad
       a=\sigma Y+H(X,\theta),\qquad
       \sigma=1\ (E),\quad -1\ (Q).
$$
These are true smooth real quadrant charts by the first jets. The fields have finite local energy and zero Dirichlet values on the two adjacent sides $X=0$ and $Y=0$. In $(u,a,\theta)$ the gradient matrix of the weak Helmholtz equation is $\operatorname{diag}(\rho,\rho,\rho^{-1})$ and the mass density is $\rho=b+(u+a)/\sqrt2$. Write $A(X,Y,\theta),m(X,Y,\theta)$ for their pullbacks by the real chart. For example with Jacobian $J$ the first matrix is
$\sigma\det J\, J^{-1}\operatorname{diag}(\rho,\rho,\rho^{-1}) J^{-t}$.
Use the algebraic extension in $X$, with no complex conjugation in the coefficients. Put $A_0=\operatorname{diag}(b,b,b^{-1})$.

Write $p=2$ in the general case and $p=3$ under the stronger graph estimate. Fix $t>0$ small. Let $\delta=\kappa t^{2/(p+1)}$, $\kappa>0$ a small fixed constant. Put
$$
  f(X,Y)=\delta\,\eta(X/t)\,\beta(Y/(L\delta)),
$$
where $\eta,\beta$ are real smooth cutoffs, between zero and one, $\eta=1$ near 1 with support in $(1/2,2)$ and $\beta=1$ near zero, supported for $Y/(L\delta)<1$. First choose $L$ large so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. In the box use
$$
      X\mapsto Z_\lambda=X+\lambda f(X,Y),\qquad
      |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1               \tag{PD.4}
$$
leaving $Y,\theta$ unchanged. For real parameters in this range we have a diffeomorphism of the box to itself, fixed on the two far sides and $X=0$, preserving $Y=0$. Choose $c_0$ small. On the support, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. Hence (PD.1) holds with room for disks of radius $c' t$ in both arguments about each such point with real $\theta$ for small $t$, choosing $\kappa$ sufficiently small also in the $p=3$ case. Cauchy estimates give
$$
 |\partial_z H|+|\partial_\theta H|
      \le C (t+\delta)^p/t,
 \quad
 \|A(Z_\lambda,Y,\theta)-A_0\|+|m(Z_\lambda,Y,\theta)-b|
      \le C\big((t+\delta)^p/t+L\delta\big).                       \tag{PD.5}
$$
The $Y$ arm is evaluated only on the real line. Its first derivatives are $O(Y)$ and its value is $O(Y^2)$. Derivatives of every fixed order in the three real coordinates of these coefficients grow at most polynomially in $1/t$ by the same estimates and ordinary smoothness of the $Y$ arm.

## PD3. Coercivity in the deformed variables

Apply the algebraic change with Jacobian
$$
       J_f=\begin{pmatrix}d&h&0\\0&1&0\\0&0&1\end{pmatrix},
       \qquad d=1+\lambda f_X,\quad h=\lambda f_Y .
$$
The new gradient matrix and mass are
$$
    A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},\qquad
    m_\lambda=d m(Z_\lambda,Y,\theta).
$$
One must check ellipticity even where $|d|\gg1$. For $\lambda=i\tau$ the real part of the principal matrix with $A$ replaced by $A_0$ is diagonal,
$$
      \operatorname{diag}\big(
       b(1-\tau^2 f_Y^2)/|d|^2,\ b,\ b^{-1}\big).
$$
This is also its Hermitian part since the matrix is symmetric. For $\lambda=\lambda_0+i\tau$ the real part from $A_0$ has first entry
$$
 b\,\frac{(1+(\lambda_0^2-\tau^2)f_Y^2)\Re d
                       +2\lambda_0\tau f_Y^2\Im d}{|d|^2},
$$
off-diagonal entry $-b\lambda_0 f_Y$, and other diagonal entries $b\Re d,b^{-1}\Re d$. Since $|\lambda_0|(1+|f_X|)\le C c_0$ for small $t$, it still dominates $c_b\operatorname{diag}(|d|^{-2},1,1)$ by taking $c_0$ small. The matrix error in these weights is bounded by
$$
 C |d| \|A-A_0\|
       \le C (1+\delta/t)((t+\delta)^p/t+L\delta),
$$
because $J_f^{-t}\operatorname{diag}(|d|,1,1)$ has bounded norm. The bound can be made arbitrarily small, first fixing $\kappa$ small and then $t$ small, since $\delta^{p+1}/t^2=\kappa^{p+1}$ and $\delta^2/t\le\kappa^2$ for $t<1$. The real part of the mass is bounded by the same calculation and bounded $\Re d$. Outside the support use the unchanged real coefficients. Choose the box size $R$ small so that the mass term is absorbed by the $Y$-derivative on zero-boundary tests using one-dimensional Poincaré. This proves coercivity on $H^1_0$ of the box with periodic angle, with inverse bound polynomial in $1/t$ in the ordinary energy norm. Smallness choices are compatible: the constants in the local estimates are bounded on a previously fixed chart, and shrinking $R$ only requires using smaller $t$ afterward.

## PD4. From the local inverse to the conormal

Take any one of the four real fields $Z_l,v_l$ in its own box. Use the actual field in the real chart as the fixed $H^1$ lift of the box boundary values. The coefficients in PD3 are holomorphic functions of $\lambda$ with values in the bounded coefficients on the real box, by the disk margins and the explicit formula. Solving for the difference with the lift on the zero-boundary space gives an $H^1$-valued holomorphic family $W_\lambda$ by local inverse series, of norm bounded by a polynomial in $1/t$. For real $\lambda$ in (PD.4) it is exactly the transformation of the actual field, by the weak change of variables and uniqueness. All far-side data stay unchanged and the other two data are zero. This local inversion has no spectral assumption on the full room.

Near $(t,0,\theta)$ the solutions are smooth up to the flat zero boundary $Y=0$. On half balls of radii comparable to $t$, separated from $X=0$, the bounds on all fixed derivatives are at most polynomial in $1/t$ uniformly on (PD.4). Indeed use tangential difference quotients in $X,\theta$ with nested cutoffs of derivative $O(1/t)$, testing the differentiated equation against the cutoff square times the differentiated unknown. The inverse ellipticity constant, coefficient norms through each fixed order and inverse cutoff margins are polynomially bounded by PD2–PD3. All gradient terms with differentiated coefficients use previously bounded derivatives, and a first differentiated $L^2$ norm is controlled by the preceding gradient norm. Absorption therefore costs only a fixed additional power at each finite step. The missing double $Y$ derivatives follow by solving the equation for $\partial_Y^2$ since $\Re (A_\lambda)_{YY}$ is uniformly positive, and higher ones by repeated differentiation in increasing normal order. Scaled Sobolev embedding gives the asserted bounds, also for fixed angular derivatives of the resulting conormal. The evaluations of these derivatives are holomorphic in $\lambda$: approximate them by tests in the half balls, using the uniform higher estimates for local uniform convergence.

At $(t,0,\theta)$ the real change has $f=\delta$ and $f_Y=0$, and $\partial_Yu=0$, $\partial_Ya=\sigma$ at the boundary in the original quadrant map. Thus
$$
        \sigma\partial_Y W_\lambda(t,0,\theta)
       =\partial_a W^{\rm phys}(t+\lambda\delta,
                          H(t+\lambda\delta,\theta),\theta)
$$
for real $\lambda$, writing $W^{\rm phys}$ for the corresponding field in $(u,a,\theta)$. Its derivative in direction $\nu$ is this expression times
$$
        \big(1+H_u^2+\rho^{-2}H_\theta^2\big)^{1/2}
$$
by the boundary condition, with positive sign since $E$ is on the side $a>H$. The factor extends on (PD.4) by (PD.5) with its branch near one. Thus the measured conormal extends to the rectangles
$|\Re z-t|<c_0 t$, $|\Im z|<\delta$. Every pair of overlapping rectangles intersects on the real line, so the functions agree by uniqueness. Their union covers (PD.3) with exponent $(p+1)/2$ for sufficiently large $D'$ and small $r'$. The polynomial bounds in $1/t$ imply polynomial bounds in $1/|z|$ there since $\Re z\ge D'|z|^{(p+1)/2}$. This proves the continuation. The angular parameter and all its real derivatives are retained.

## PD5. Zeros and the borderline weight

Put $\zeta(w)=w-w^{5/4}$ using the principal branch for $\Re w>0$. For all sufficiently small $w$ in this half-plane the image is inside (PD.3) for either exponent. Indeed in fixed narrow sectors next to the two imaginary rays the real part of $w^{5/4}$ is negative with magnitude at least $c|w|^{5/4}$, and in the remaining sector $\Re w\ge c|w|$. Moreover $|\zeta(w)|\asymp |w|$, and on the short positive interval $\zeta$ increases with derivative bounded above and below by positive constants. Take a small disk $|w-h|<h$, $h>0$, mapped into this region. A real meridian discrepancy gives a bounded holomorphic function there after composition with $\zeta$ and multiplication by $w^N$ with a sufficiently large fixed integer $N$. The same is true for every fixed finite collection of angular derivatives by increasing $N$.

If the resulting function is not identically zero, choose a center with nonzero value (decrease $h$ if needed). If its supremum is at most $M$ and center modulus is $m>0$, then all the positive zeros $u_i=\zeta(w_i)$ for $0<w_i<h/2$ satisfy
$$
       \sum_i m_i u_i\le
       \sum_i m_i w_i\le h\log(M/m).                            \tag{PD.6}
$$
In fact on the unit disk with coordinate $(w-h)/h$ divide by any finite collection of zero Blaschke factors, respecting multiplicities. By the maximum principle on circles approaching radius one, the quotient has the same upper bound. Evaluate at the center and use $-\log(1-w_i/h)\ge w_i/h$. Thus (PD.2) forces meridian identity. The two fields have real analytic conormals on the open analytic arm by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. In particular identity on the set of meridians in PD1 gives identity on the connected open face, first by angular analyticity for fixed small radii and then by continuation on the surface.

For uniformity in angle suppose one discrepancy is nonzero on the open face. It cannot be identically zero on the open collar by analyticity. Take one fixed small positive radius where its analytic angular function is nonzero as a function. Meridians of identity belong to its finite zero set. Near any such angle $\theta_0$ divide the discrepancy by $(\theta-\theta_0)^k$, where $k$ is the first angular derivative order for which the meridian function is not identically zero. This $k$ is finite by the chosen radius, and lower derivatives vanish also on the continuation by holomorphic identity. Taylor's integral formula in the real angle and PD4 give the same polynomial growth for the quotient with a possibly increased exponent. At the central angle this quotient has a nonzero meridian function. Hence after choosing $h$ with nonzero center evaluation, (PD.6) has a uniform bound on a neighborhood by continuity and the uniform upper bounds. Near every other angle apply the same argument with $k=0$. Take a finite cover and the smallest of the resulting positive collars. This proves the uniform necessary bound when one discrepancy is nonzero.

## PD6. Returning to the actual pure incident wave

When both pressure equalities hold on $\Sigma$, glue $v_1+i v_2$ on $Q$ to $Z$ on $E$. The traces are both zero and the same-direction normal derivatives agree. The combined function belongs locally to the energy space with zero physical trace on $I$ and $M\Sigma$. This follows from trace gluing on the smooth interface and integration of first derivatives on the two Lipschitz pieces, the edges being surface null. Compact interior tests in $G_A$ avoid the edge on $\partial A$, so Green's identity gives the homogeneous equation throughout $G_A$. The outgoing condition is that of $Z-e^{iz_{\rm phys}}$ outside a ball. Uniqueness gives the actual $U_A$. By reflection the analogous solution for $MA$ agrees with it on $E$ since $Z$ is mirror even by the same exterior uniqueness. Thus all observed complex amplitudes agree. The individual materials are legal by hypothesis and unequal because $Q$ is nonempty. For prescribed $k,d$ choose a rotation $P e_z=d$ and scale the bodies by $k^{-1}P$. The fields are evaluated at $kP^\top X$, preserving unit incident coefficient, with the FF4 amplitudes transformed to $k^{-1}F(P^\top\omega)$. The density hypothesis has not been realized here.


# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

## OP2. An estimate in the full spatial cone

Use quadrant charts $(X,Y,y)$ as in PD2 with arclength instead of angle,
$$
 u=X+H(\sigma Y,y),\qquad a=\sigma Y+H(X,y),
           \qquad \sigma=+1,-1 .
$$
The frames at the origin are orthonormal, and both near sides are Dirichlet. Write $r=|(X,Y,y)|$ and
$$
  \mathcal C=\{X,Y>0\},\qquad \|F\|_*^2=\int_{\mathcal C}|F|^2
                                      r^{-3}\,dX\,dY\,dy .
$$
This integrates against $d\log r$ and spherical area. For $n\ge1$, $p=n-1/2$ and $R$ vanishing on the two planes put
$$
 \mathcal E_n(R)=
 \|r^{-p}n^2 R\|_*+\|r^{-p}nr\nabla R\|_*+
                              \|r^{-p}r^2\nabla^2 R\|_* .
$$
Then
$$
        \mathcal E_n(R)\le C n\,\|r^{-p} r^2\Delta R\|_* .       \tag{OP.4}
$$
It suffices that $R$ be smooth on closed real annuli of the cone with finite left side. Reflect oddly in both planes. The zero trace gives matching first derivatives across each plane and hence weak second derivatives in $L^2$ on compact annuli, with no interface measures. In $s=\log r$, after conjugation by $e^{-ps}$, the multiplier of $r^2\Delta$ at Fourier variable $\xi$ and spherical degree $l$ is
$$
                       (p+i\xi-l)(p+i\xi+l+1).
$$
Its modulus dominates $c(n^2+\xi^2+l^2)/n$. The first factor is bounded below by $1/2$ and comparable in modulus to $n+|\xi|+l$ when $|\xi|+l>4n$. The second always dominates a constant times this sum. Plancherel and the spherical gradient and Hessian bounds give (OP.4). Integration by parts on the unit sphere gives the gradient norm squared with weight $l(l+1)$ and the integrated Hessian square bounded by the Laplacian square (the curvature term is the gradient square). Cartesian derivatives multiplied by the corresponding powers of $r$ are bounded by these derivatives and the first two $s$ derivatives including mixed ones, with $\partial_s$ shifted to $\partial_s+p$. One may truncate in $s$ and pass to the limit by finiteness of the left side. Only the comparison Laplacian was reflected.

## OP3. Field constants controlled by wall estimates through a prescribed order

Assume $B_N<\infty$ for all $N$. Use constants independent of $N,A=A_N$. Pass temporarily to variables $\xi'=A(X,Y,y)$, writing $r=|\xi'|$ in the scaled estimates. The strong equation of any of the four fields has the form
$$
     \Delta W=\mathcal D W
               =\sum_{|\gamma|\le2}a_\gamma\partial^\gamma W .    \tag{OP.5}
$$
The second-order coefficients on the right vanish at zero. Order-$j$ coefficients have the scaling factor $A^{j-2}$. They are rational expressions in the cylindrical coordinates and graph entries including derivatives through order two, with denominators separated from zero in a small chart. Multiply by a fixed radial cutoff on a small scaled ball equal to one near zero. Cut off the right-hand coefficients in the scaled unit ball, retaining them on the support of the field. Write $W$ also for the cut-off field. There is now an additional forcing $f$ supported on a fixed annulus and uniformly bounded using ordinary smooth estimates on the original field. Dirichlet traces are unchanged.

For $1\le k\le N$ the coefficient remainders of degree $k-1$ are bounded by
$$
                     C_0^k k!\, r^k                              \tag{OP.6}
$$
on the scaled unit ball. Their homogeneous terms of degree $k$ obey the same estimate by taking the real-ray limit. The estimates hold also for the non-cutoff coefficients on complex arguments $(AZ,AY,Ay)$ with $Z$ in the positive disk, $Y,y$ real, using the sum of absolute values for the radius, on a sufficiently small scaled chart.

Indeed (OP.2) gives this for the basic entries since $B_k\log(e+k)\le A$. Passing from real homogeneous terms to complex ones costs at most an exponential by polarization with factor $k^k/k!\le e^k$ and complexification. In a product take the first remainder times the bounded second input, and expand the second input against each first term of degree $i$ only through $k-1-i$. The sums of $i!(k-i)!$ are at most $3k!$. For a reciprocal with denominator $d$ bounded away from zero, convolution against the positive-degree coefficients of $d$ and division by $d(0)$ determine the formal coefficients. Induction gives bounds $C C_1^k k!$, taking $C_1$ large so that $\sum_{i\ge1}(C_0/C_1)^i$ is sufficiently small. Multiply the truncated reciprocal by $d$, apply the same remainder bounds, then divide by the actual $d$. There are only finitely many such operations. On the complex region the denominators stay separated by the low-order Taylor estimates. Fixed cutoffs leave the estimates valid by increasing $C_0$ on the fixed annulus.

Write $P_i$ for the scaled homogeneous Taylor terms of $W$ and put
$$
      R_n=W-\sum_{i<n}P_i,\qquad D_n=\mathcal E_n(R_n).
$$
They have zero traces and $P_0=P_1=0$. These norms are finite since the remainder starts at degree $n$ and grows only as degree $n-1$ at infinity. The first $D_1,D_2$ are bounded independently of $A$. We claim
$$
                    D_n\le K^n n!\qquad(1\le n\le N)             \tag{OP.7}
$$
for a fixed sufficiently large $K$. The terms not cut off at infinity in $R_n$ avoid having to pay for an unknown new term on a fixed outer annulus.

Let $P_i^*$ be the sum of spherical $L^2$ norms of Cartesian derivatives of $P_i$ through order two at radius one on the spherical quadrant. Since $P_i=R_i-R_{i+1}$, integration on $1/i<r<2/i$ gives
$$
                P_i^*\le C(\sqrt i D_i+i^{-1/2}D_{i+1}).          \tag{OP.8}
$$
Indeed divide the homogeneous quantities $r^j\partial^j P_i$ there by $r^i$. The two weight differences are $r^{-1/2}$ and $r^{1/2}$ and the log length is fixed. Hence $P_i^*\le C\sqrt i K^{i+1} i!$ for $2\le i<n$ under the induction through $n$.

For $2\le n<N$, taking the equation through degree $n-2$ and using the vanishing of the second-order coefficients of $\mathcal D$ at zero gives globally on the cone
$$
 \Delta R_{n+1}=f+\mathcal D R_n+
        \sum_{i=2}^{n-1}(\mathrm{Id}-T_{n-2})(\mathcal D P_i).    \tag{OP.9}
$$
In the right-hand norm of (OP.4) with index $n+1$ before the factor $C(n+1)$ the first two terms cost $C^n+C D_n$. Indeed multiplication by $r^2$ and the coefficient bounds gain at least one power on the fixed support. For a summand put $k=n+1-i\ge2$. For a derivative of order $j\le2$ the required coefficient remainder starts at degree $k+j-2\ge0$ (zero means just the coefficient). Thus on $r<1$ the term after multiplication by $r^2$ is bounded in spherical norm by $C_2^k k! P_i^* r^{n+1}$. On $r\ge1$ only the polynomial of degree at most $n$ remains after that multiplication, with bound $C_2^k k! P_i^* r^n$. Both norms after weighting are bounded by $C C_2^k k! P_i^*$ by integration of the half-power margins.

Divide the resulting estimate from (OP.4) by $K^{n+1}(n+1)!$. The first terms can be made uniformly small by choice of $K$. The sum is bounded by
$$
       C(n+1)\sum_{k=2}^{n-1}
              \frac{\sqrt{n+1-k}\ C_2^k K^{1-k}}{\binom{n+1}{k}} .
$$
Every binomial in this sum is at least $n(n+1)/2$, and the geometric tail starting at $k=2$ tends to zero uniformly as $K\to\infty$. This proves (OP.7).

For later use, the ordinary monomial coefficient norms of $P_i$ are at most $C_3^{i+1}i!$ for $i<N$. Indeed on a fixed small real cube in the cone inside the unit ball the $L^2$ norm is bounded by $C P_i^*$ by homogeneity. Expand in tensor Legendre polynomials on the cube. Their monomial coefficient sums after affine change grow at most exponentially in the degree by the three-term recurrence and normalization. The number of terms costs a polynomial. This proves the claim by (OP.8). On the scaled real cone inside a radius $\rho_0<1$, (OP.7) gives for $0\le j\le2$
$$
      \|\nabla^j R_N\|_{L^2(r<\rho_0)}
                 \le C K^N N!\rho_0^{N+1-j},\qquad N\ge2,        \tag{OP.10}
$$
by multiplying the squared weighted norm by at most $\rho_0^{2N+2-2j}$. In particular this estimate is uniform up to both planes simultaneously.

## OP4. Crossing the complex part of the cost estimate

Return to unscaled variables. We compare the true solution on the complex charts with
$$
              P(X,Y,y)=\sum_{i<N}P_i(A(X,Y,y)).
$$
Use an interval in $y$ about zero instead of the entire circle. With parameter $t>0$ small and $\delta=\kappa\sqrt t$, choose
$$
 f_t=\delta\,\eta(X/t)\,\beta(Y/(L\delta))\,\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\quad
           |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
The smooth cutoffs have absolute value at most one and equal one near $1,0,0$, with supports in $(1/2,2),[0,1),(-1,1)$ in their respective variables. Here $L$ is a large fixed number so $|\nabla_{Y,y} f_t|\le1/10$, and $\kappa,c_0$ are fixed small. Derivatives of each fixed order have polynomial bounds in $1/t$. The change is the identity on the far and lateral sides of a fixed small box. On its support $(Z_\lambda,Y,y)$ has size at most $C_L\delta$ with $\Re Z_\lambda\asymp t$ and satisfies (OP.1) with margins comparable with $t$ in both holomorphic variables. The estimates (OP.2) at fixed low orders give $|H_z|+|H_y|\le C_L\delta$ here, also for the other real graph.

The coercivity and holomorphic solution argument of PD3–4 holds on this box. To check the only extra term, write $h=\lambda\nabla_{Y,y} f_t$ and $d_1=1+\lambda (f_t)_X$. For the central identity matrix the new blocks are $(1+h^t h)/d_1,-h^t,-h,d_1\mathrm{Id}$. Weight the first variable by $|d_1|$. Since $\Re d_1=1+O(c_0)$ and $|\Re\lambda|\,|d_1|\le C c_0$, the real part dominates a fixed positive multiple of the identity in these weights. Indeed the weighted first entry is
$$
   (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
     2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1
$$
and the real mixed entries are $O(c_0)$. The actual matrix error in this comparison is bounded by $C_L |d_1|\delta\le C_L(\delta+\kappa^2)$. The real mass stays bounded, absorbed by Poincaré in $Y$. Thus the zero-boundary inverse costs a fixed power of $1/t$. The true deformed solution $W_\lambda$ with the real boundary lift has polynomial bounds in every fixed Sobolev order on a smaller half-ball about $(t,0,0)$ of radius comparable to $t$, as in PD4. In this application the equation for the solution correction has zero boundary conditions on all six sides. The real lift gives the same box boundary data under real changes, since there is zero trace on the two near walls. No spectral inverse on the whole chamber is needed.

The signed $Y$ derivative at $(t,0,y)$ for $y$ near zero is the physical $a$ derivative on the test surface for real $\lambda$, with sign $\sigma$ as in PD4. Its derivatives of each fixed order $l$ in $y$ at zero therefore give holomorphic continuations in $z=t+\lambda\delta$. Use the differences of these two signed derivatives for the exterior and chamber fields of each phase and call their continued $y$ derivatives at $y=0$ $D_l(z)$, suppressing the phase label. They differ from the corresponding derivatives of the conormal test only by the product rule with a common nonvanishing smooth factor on the real arm. As in PD4 they are well-defined on a common disk $\Re z>D_1|z|^2$ after increasing $D_1$ and have at most polynomial growth in $1/|z|$, allowed to depend on $l$. All real jets in the two variables vanish by the hypothesis on $f_l$ (there the subscript denotes phase).

We establish
$$
 |D_l(z)|\le C_l |z|^{-M_l}e^{-c_l N}
 \quad\text{if }\quad t=\Re z,\quad
   |\Im z|<\delta,\qquad \sqrt t\le c_*/(N A),\quad N\ge4 .      \tag{OP.11}
$$
In (OP.11) we restrict to the common disk just selected. Choose $c_*$ small, independent of $N$. For each real field $W$ on its quadrant use the comparison
$$
      W_\lambda^{\rm app}
             =W+P(Z_\lambda,Y,y)-P(X,Y,y).
$$
It has the required boundary values since every $P_i$ vanishes on both axes. Its residual for the deformed divergence-form operator is supported at $X\asymp t$, $Y,|y|\le C L\delta$. On this support (OP.10) with $\rho_0=C_L A\delta$ controls $W-P$ in real $H^2$ by $C t^{-M} e^{-c' N}$ after unscaling, since $A\delta\le C c_*/N$ and $A\le C t^{-1/2}$. Work inside the region where the scaled cutoff is one by reducing $c_*$. Here and below fixed constants and powers may change. Multiplication by the coefficients and their first derivatives and the derivatives involved in the operator costs at most a polynomial in $1/t$.

For the polynomial part, the deformed operator on $P(Z_\lambda,Y,y)$ is the original operator evaluated on $P$ at those arguments times $d_1$, by the algebraic change of variables. On the real chart the original operator is the strong equation times a smooth nonvanishing density with these same algebraic extensions. In scaled variables terms of the strong equation on the polynomial vanish through degree $N-3$. For a derivative of order $j$ acting on degree $i$ in this polynomial, retain the coefficient up to degree $N-3-i+j$, interpreted as no term for a negative upper index. By (OP.6) the remainder times that derivative is bounded by
$$
           C_4^{N+1} N!\,\rho_0^{N-2}
$$
on the complex support. Indeed the needed remainder starts at $k=\max(0,N-2-i+j)\le N$, $k+i\le N$, and $i-j+k\ge N-2$, with polynomial derivative factors absorbed in the exponential. Here $i\ge2$, terms differentiated to zero can be omitted and a zeroth remainder uses the bounded actual coefficient. The monomial norm estimate after (OP.10) in the sense of the preceding paragraph of OP3 gives the bound for each differentiated $P_i$. Thus the residual is exponentially small in $N$ up to a polynomial in $1/t$, after reducing $c_*$, including the scaling factor $A^2$. This and the preceding $H^2$ bound prove
$$
          \|W_\lambda-W_\lambda^{\rm app}\|_{H^1}
                              \le C t^{-M}e^{-c' N}              \tag{OP.12}
$$
by the zero-boundary inverse. The support and the boundary values were essential for this use of coercivity.

On the local half-balls both $W_\lambda-W_\lambda^{\rm app}$ and $W-P$ have polynomial bounds in $1/t$ in every **fixed** smooth norm. For $W_\lambda$ this was proved above, for $W$ it is ordinary fixed-order smoothness, and for $P$ it follows by summing $C_3^{i+1}i!\rho_0^i$ with fixed powers of $i$ and the scale factors from differentiation. One may enlarge $\rho_0$ by a fixed factor to make this estimate by Cauchy's formula, decreasing $c_*$ first. Interpolation with (OP.10) and (OP.12) gives the exponential bounds for the evaluated first derivatives and their fixed $l$ derivatives in $y$, with a smaller positive exponent and a polynomial in $1/t$. Explicitly rescale to a unit half-ball, interpolate $L^2$ with $H^m$, $m>l+4$, to reach $H^{l+3}$, and apply embedding. The replacement of $t^{-1}$ by a polynomial in $1/|z|$ follows from the disk. At the evaluation point the only remaining terms are the signed derivatives of $P(Z_\lambda,Y,y)$. Their differences cancel exactly before estimation, since the signed real $Y$-derivative Taylor polynomials agree by the assumed all-order conormal equality and common geometric factor, and $f_t$ is constant locally. This proves (OP.11).

## OP5. The series and the true equality

Suppose one $D_l$ is not identically zero. Multiply it by a power of $z$ sufficient both to bound it on a small tangent disk and to absorb $|z|^{-M_l}$ in (OP.11). Normalize its absolute value to be at most one. Choose $h>0$ sufficiently small with nonzero center value at $z=h$ and with the closed disk $|z-h|\le h$ except for zero inside the continuation. Choose it also with $\sqrt{2h}<\kappa$, ensuring $|\Im z|<\delta$ on its boundary away from zero, since $t=|z|^2/(2h)$. The boundary integral of minus the log modulus is finite. Indeed the submean inequality for the log modulus on smaller concentric circles bounds these nonnegative integrals from above, then Fatou's lemma applies. No boundary value at the single zero endpoint is needed.

For $N=2^j$ select arcs in the upper half of this boundary with
$$
       \frac{c_*\sqrt{2h}}{2NA_N}
       <|z|<
       \frac{c_*\sqrt{2h}}{NA_N}.
$$
They are pairwise disjoint since $A_N$ is nondecreasing. Each has length at least a fixed multiple of $1/(NA_N)$ for all sufficiently large $j$. By (OP.11) the integral there is at least $c_l'/A_N$. This contradicts (OP.3). Hence all $D_l$ vanish identically for both phases. Returning to conormals on the positive real face, the product rule gives vanishing of all angular derivatives at the fixed angle on an open interval of positive radii. The actual conormals are real analytic at every open point by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. Identity continues first on an open patch and then throughout the connected $\Sigma$. The physical gluing, actual boundary conditions, outgoing behavior and scaling are exactly those of PD6.

Finally convergence of the series with finite constants forces $\log j/B_{2^j}\to0$: use the tail from $\lceil\sqrt j\rceil$ through $j$ and monotonicity. Dyadic bracketing gives the stated necessary rate. Infinite terms in the running bound cause no ambiguity since the reciprocal is zero thereafter.

The proof needs a sequence of scales with the divergent total weight in (OP.3) on **one** geometry. Neither smoothness with no rate nor a construction changing with the order supplies this. There is no claim of necessity of (OP.3) for matching.


Use AGENTS.md to verify the above proof for the statement.