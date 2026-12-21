# A constant relative discrepancy forced by a true mirror wall

Author strengthening of **edge-plane-relative.md**. This proof uses **balance.md**, §§1–4, and the elementary cylinder multiplier of **signed.md**, §2. We include the new weighted estimates, since the ordinary unweighted interior trace can lose powers of the order. The result requires the genuine second zero wall and a simple transverse pressure slope.

## 1. Statement and geometry

Use orthonormal coordinates $(a,u,s)$ centered at $P$. The material is legal in the original three-dimensional problem, with the actual unit incident plane, fixed positive $k$ and a true outgoing scattered field. Write $V=\Re(\eta U_A)$ for one fixed phase, $|\eta|=1$. Suppose the actual fluid is locally $a>H(u,s)$ with smooth $H$ of zero Taylor jet at $P$, and
$$
      V_{au}(P)\ne0,\qquad
      V(a,H(a,s),s)=0\quad\text{for }a>\gamma(s),                \tag{U1}
$$
locally, with $\gamma(s)=H(\gamma(s),s)$. The smooth fixed point exists by the implicit function theorem. The indicated second sheet lies in the first fluid because $a-H(H(a,s),s)$ is strictly increasing locally and vanishes at $\gamma(s)$. Condition (U1) holds for the hypothesized mirror match across $M(a,u,s)=(u,a,s)$ at an exposed crossing with this pressure slope: approach the reflected wall from the actual unbounded common fluid. It implies the zero formal trace on $u=0$ by the chain rule at the limiting point. We do not deduce (U1) merely from a formal zero trace.

**Claim.** For every $0<\delta<1$ and every neighborhood of $P$ there is some $Y=(u,s)$ in it, $u>0$, with
$$
                    |H(u,s)-H(-u,s)|>\delta |H(u,s)|.           \tag{U2}
$$
In particular the relative discrepancy cannot be uniformly smaller than one with a fixed positive margin. No division on the zero set of $H$ is used. This is a relative condition. It does not imply a positive absolute displacement or a full uniqueness result.

Use the notation
$$
 \begin{gathered}
    H_e=\tfrac12(H(u,s)+H(-u,s)),\quad D=H-H_e,\quad
    W=V(a,u,s)+V(a,-u,s),\quad w=-W/2,\\
    V(a,u,s)=(a-H(u,s))Q(a,u,s),\quad
    q(u,s)=V_a(H(u,s),u,s),\quad
    q_o(u,s)=\tfrac12(q(u,s)-q(-u,s)),\qquad L=Dq_o .
 \end{gathered}
$$
Reverse the phase sign if needed so $Q_u(P)=q_u(P)>0$. The formal oddness of $V$ in $u$ follows by Helmholtz recursion from its formal zero trace, so $W$ is flat at $P$. The physical input from (B3) of **balance.md** is
$$
          \sum_{j\ge1}B_j^{-1/j}<\infty,\qquad
          B_j=\int_{0<r<r_*} r^{-j}|L(Y)|\,\frac{dr}{r}\,d\omega,
                          \qquad r=|Y|.                           \tag{U3}
$$
Here $d\omega$ denotes the angular measure in the tangent plane. In particular these are the original pressure and wall data. The use of (U3) only at the last step will be indicated.

## 2. A smooth midpoint with its actual small source

For this proof only, take any smooth extension of $V$ to a small box, and define $Q$ by the integral of $V_a$ along the $a$ direction. Use the domain $a>H_e(u,s)$ for the comparison. The part of this domain below one of the actual comparison walls has thickness at most $|D|$; the equation there is **not** assigned to be homogeneous. With $F=(\Delta+k^2)w$ we have
$$
   |F(a,u,s)|\le C_p |D(Y)|^p,\qquad
   F=0\ \text{when } a\ge H_e(Y)+|D(Y)|.                         \tag{U4}
$$
Indeed the residual of each individual smooth extension has all derivatives zero on its own wall by smoothness from the fluid side. Taylor's theorem from that wall proves (U4) for each fixed $p$. On the midpoint graph
$$
         g(Y)=w(H_e(Y),u,s)= L(Y)+O(D(Y)^2),\qquad g(0,s)=0,     \tag{U5}
$$
by expanding $Q$ from the two actual walls. In particular the equatorial trace vanishes at both ends of each semicircle. Only the known small source in (U4) will enter estimates below.

For the local integrals used here take
$$
 I_L(Y)=\int_{|Y'-Y|<4r^4}|L(Y')|\,dY',\qquad
 I_W(Y)=\int_{\substack{|X'-X|<4r^4\\ a'>H_e(Y')}}|w(X')|\,dX',
                  \qquad X=(H_e(Y),u,s).
$$
They are flat in $r$ by smooth flatness. The polynomial interpolation of (B8) of **balance.md** gives $|D(Y)|\le C I_L(Y)^{2/3}$, using only the pressure, not a particular comparison graph. Here $q_o/u$ is even bounded away from zero after shrinking. Since also $|D|\le C|u|$, (U5) yields for any fixed $M_0>0$
$$
       |g-L|\le C_{M_0}|u|^{1/4} r^{M_0} I_L .                   \tag{U6}
$$
Indeed $|D|^2\le C |u|^{1/4} I_L^{7/6}$. The fractional factor makes this estimate integrable even with the squared trace measure $du\,ds/(r|u|)$.

Assume for contradiction that $|2D|\le\delta |H(u,s)|$ for all small $u>0,s$. Put $a_0(s)=H(0,s)$. Given any $\varepsilon>0$, take a large fixed $C_0$ and reduce the box. When $u>C_0|a_0(s)|$, the following estimate holds with $w$ at an actual point of the comparison fluid:
$$
                 |L(Y)|\le \tfrac\delta2(1+\varepsilon)
                                             |w(u,0,s)|.          \tag{U7}
$$
Indeed $|a_0-\gamma|\le o(1)|\gamma|$ by the small slope of $H$. Thus $u>\gamma$ and $u>a_0$, so $Q(u,H(u,s),s)=0$ by (U1). Now
$$
       w(u,0,s)=-(u-a_0)Q(u,0,s)
                =(u-a_0)H(u,s)\big(Q_u(P)+o(1)\big),
       \qquad q_o(Y)=u\big(Q_u(P)+o(1)\big),
$$
which proves (U7).

On $0<u\le C_0|a_0(s)|$ we instead have
$$
               |L(Y)|\le C_{M_0}|u|^{1/4} r^{M_0} I_W(Y).        \tag{U8}
$$
To check this, $Q(\gamma,\gamma,s)=0$ by continuity. Hence $|a_0|\le C|Q(a_0,0,s)|=C|w_a(a_0,0,s)|$ by $Q_u(P)>0$, the estimate on $a_0-\gamma$ and the factorization of $V$. The derivative is bounded by $C I_W(Y)^{2/3}$ by Taylor interpolation in an interior cone of the midpoint domain. In detail, the centers differ by $O(u)$, flat in $s$. Take a cone of radius $\rho<r^4$ at $(a_0,0,s)$, expand the smooth extension to order eleven and use the $L^1$ bound of the polynomial coefficients after scaling. This gives $C(\rho^{-4} I_W+\rho^{11})$; use $\rho=I_W^{1/15}$ if positive or take the limit if zero. Finally $|L|\le C u^2$ by the two odd factors, so $|L|\le C |u|^{1/4} I_W^{7/6}$ on this strip, proving (U8).

## 3. Lossless transfer on the unperturbed half-cylinder

Let $\theta\in S^2_+$ with $\theta_b>0$, and use polar angle $\vartheta$ from the $s$-axis, $\phi$ in the $(u,b)$ plane, so
$$
   (\theta_b,\theta_u,\theta_s)=(\sin\vartheta\sin\phi,
                   \sin\vartheta\cos\phi,\cos\vartheta),\qquad
                  0<\vartheta,\phi<\pi .
$$
Write $d_\theta=\sin\vartheta$ and $z=\operatorname{atanh}(\cos\vartheta)$, so $|dz|=d\vartheta/d_\theta$. Let $t\in\mathbb R$, $n$ a positive integer and $\tau=n-1/2$. For the free conjugated operator
$$
        P_\tau^0=(\partial_t-\tau)^2-(\partial_t-\tau)+\Delta_{S^2}
$$
take its homogeneous solution $Z_0$ with the same Dirichlet values $G(t,\vartheta)$ on both edges $\phi=0,\pi$. We require smooth data on the whole equator, even in $\theta_u$, vanishing at the two poles and decaying with all derivatives in $t$. The solution is the ordinary square-integrable one, obtained by smooth lifting and the zero Dirichlet inverse of **signed.md**, §2. We claim
$$
             \|Z_0(t,\vartheta,\pi/2)\|_{L^2(dt\,dz)}
                              \le 2\|G\|_{L^2(dt\,dz)} .          \tag{U9}
$$
The right side uses **one** edge only.

After Fourier transformation in $t$ the angular equation is $\Delta_{S^2}+\zeta^2-1/4$ with $\zeta=n+i\xi$ or its conjugate according to convention. It suffices to take $\xi\ge0$, since conjugation preserves the norms. Multiplying by $d_\theta^2=\operatorname{sech}^2 z$ gives
$$
     (-\partial_\phi^2+T(\zeta))\widehat Z_0=0,\qquad
     T(\zeta)=-\partial_z^2-(\zeta^2-1/4)\operatorname{sech}^2 z
                        \quad\text{on }L^2(\mathbb R,dz).
$$
For fixed transform parameter the angular solution is smooth on the closed hemisphere by the smooth Dirichlet problem, since $n-1/2$ misses the Dirichlet degrees. It vanishes at both poles. In strip coordinates it and the needed derivatives are therefore square integrable at both ends. Integrating against the sine functions of $\phi$ gives at $\phi=\pi/2$ the limit, on $\widehat G$, of the operators
$$
  S_N(\zeta)=\frac4\pi\sum_{\substack{1\le p\le N\\p\ {\rm odd}}}
                     (-1)^{(p-1)/2}p (T(\zeta)+p^2)^{-1}.        \tag{U10}
$$
Indeed the endpoint terms from the two equal boundary values add for odd $p$ and cancel for even $p$. The sine expansion converges in $L^2(dz)$ at this interior point: subtract the constant-in-$\phi$ lifting of the boundary values, use the ordinary scalar sine expansion for the lifting and the $H^1_0$ expansion for the difference with values in $L^2(dz)$.

We prove the bound by analytic continuation of the **finite sums** in the first quadrant. Split $L^2(dz)$ into the two parities under $z\mapsto-z$, labeled $e=0,1$ for even and odd. On the real axis $\zeta\ge0$ the operator is self-adjoint. If $\lambda=\zeta-1/2>0$, the negative eigenvalues are $-(\lambda-j)^2$ with $j=0,1,\ldots,\ j<\lambda$ and parity $j\bmod 2$. To verify this let $A_\lambda=\partial_z+\lambda\tanh z$. The operator with parameter $\lambda$ equals $A_\lambda^*A_\lambda-\lambda^2$ and $A_\lambda A_\lambda^*-\lambda^2$ is the same potential with parameter $\lambda-1$. The ground state $\operatorname{sech}^\lambda z$ is even; all other negative eigenfunctions descend by $A_\lambda$ with parity reversed and conversely ascend by its adjoint. Iteration reaches parameter in $[-1,0]$ where the potential is nonnegative. The negative spectrum is discrete because multiplication by this decaying potential is compact from $H^2$ to $L^2$ by local compactness and a small tail. For $\lambda\in[-1/2,0]$ or purely imaginary $\zeta$ the operator is nonnegative.

For $\Re\zeta,\Im\zeta>0$ each inverse in (U10) is analytic. One direct verification writes $B_p=-\partial_z^2+p^2$ and sandwiches
$$
      \big(I-(\zeta^2-1/4)
       B_p^{-1/2}\operatorname{sech}^2 z\, B_p^{-1/2}\big)^{-1}
$$
between two copies of $B_p^{-1/2}$. The middle compact nonnegative operator inside the scalar perturbation has only positive nonzero eigenvalues. Real poles are simple in the resolvent parameter and arise exactly where $\lambda=j+p$. On parity $e$ every such pole is canceled by
$$
                    m_e(\zeta)=1+\exp(i\pi(\zeta-1/2-e)).
$$
In the closed first quadrant the product of each fixed resolvent and $m_e$ has at most polynomial growth. Indeed the scalar rational factors have form $(\rho_0^2-1/4)/(\rho_0^2-\zeta^2)$ with $\rho_0=j+p+1/2$. If $\rho_0>2(1+|\zeta|)$ the bound is immediate. Otherwise use $|\rho_0+\zeta|\ge\rho_0$ and $|m_e(\zeta)|\le C\min(1,|\rho_0-\zeta|)$. This justifies using the quadrant maximum principle for every finite sum after pole removal.

Here are bounds on the two rays of the quadrant. For each nonnegative spectral value $x$, the alternating scalar sum in (U10) is uniformly bounded by unimodality of $p/(p^2+x)$. For a negative value $x=-a^2$ with $a=\lambda-j>0$, split at $p=a$. Each side has monotone absolute values toward the pole and is bounded by a constant times the inverse distance of $a$ from the positive odd integers. The multiplier $|m_e|=2|\cos(\pi a/2)|$ cancels this bound for parity $e$. Consequently $m_e S_N$ is uniformly bounded on both rays, independently of $N$. Moreover, except at the discrete poles, its strong limit there has norm at most **two**. In fact the scalar limiting multiplier before $m_e$ is
$$
     1/\cosh(\pi\sqrt{x}/2)\quad(x\ge0),\qquad
     1/\cos(\pi a/2)\quad(x=-a^2),
$$
as seen by solving the elementary interval equation with both endpoint values one and evaluating its sine series at the middle. On each ray the conclusion follows by the spectral theorem and the preceding bounds.

For fixed vectors of one parity apply the scalar maximum principle to the matrix element of $m_e S_N$. Polynomial growth is enough: divide first by $(1+\epsilon\zeta)^b$ with sufficiently large fixed $b$, use quarter-disks and let $\epsilon$ decrease to zero. Thus these analytic scalar functions are bounded in the quadrant by a constant independent of $N$ times the product of the vector norms. Map the quadrant to the upper half-plane by squaring. Each bounded function is the Poisson extension of its boundary values, separately for its real and imaginary parts, or equivalently by the disk Poisson formula and bounded convergence. Dominated convergence of those boundary values now shows the limiting interior matrix elements are bounded by **two** times the product of the vector norms. At $\zeta=n+i\xi$ one has $|m_e(\zeta)|=(1+e^{-2\pi\xi})^{1/2}\ge1$. By (U10) the limit on the given data is the required midpoint value; the same bound holds on the real axis away from poles. Orthogonality of the two parities and Plancherel in $t$ prove (U9).

## 4. Transporting the weighted estimate to the true coordinates

Straighten the midpoint graph in coordinates that are orthonormal at **each** point of its intersection with $u=0$. Parametrize the curve $(a_0(s),0,s)$ by arclength $\ell$ from zero, writing it as $\Gamma(\ell)$. Let $\nu(\ell)$ be its smooth unit normal in the $(a,s)$ plane with positive $a$ component. Use coordinates
$$
       X=\Gamma(\ell)+y e_u+(b+f_0(y,\ell))\nu(\ell)
$$
where $f_0$ is the graph of $H_e$ in these normal coordinates. It exists by the implicit function theorem, is smooth, even in $y$ and flat at the origin. It satisfies $f_0(0,\ell)=\partial_y f_0(0,\ell)=0$. Here $y=u$ exactly. The comparison domain is $b>0$, the map has identity jet at the origin in the ordered coordinates and its differential at $b=y=0$ is orthogonal. Use $(b,y,\ell)=e^{-t}\theta$ with the polar conventions of §3. The variable $r$ for physical boundary radii still means $|(u,s)|$.

In these coordinates the scaled conjugated operator has the form
$$
              P_\tau^0+k^2 e^{-2t}+\mathcal E_\tau .
$$
In a smooth frame on the hemisphere the second-order matrix of $\mathcal E_\tau$ has size at most $C_{M_0} e^{-M_0 t} d_\theta$ for every $M_0>0$. Its derivatives through any fixed order, and the other coefficients with their fixed derivatives, are bounded by $C_{M_0}(1+n)^2 e^{-M_0 t}$. These statements follow by the smooth coordinate change for the Euclidean Laplacian as in (S2) of **signed.md**: all deviations are flat in distance to the origin, and the principal Cartesian matrix is the identity on $b=y=0$ by orthogonality. The mean value theorem then gives the extra factor $\sqrt{b^2+y^2}=e^{-t}d_\theta$ in the Cartesian principal deviation; taking out the scalar radius in the scaled operator preserves the angular factor. Only the principal coefficient itself, not its derivatives, requires this factor.

Take $T=\log n$, and cut the coefficient perturbations and potential to zero for $t\le T-1$ and keep them unchanged for $t\ge T$. Let $Z$ be the field $w$ in these coordinates multiplied by $e^{\tau t}\chi$, with the usual smooth cutoff $\chi=0$ for $t\le T$, $\chi=1$ for $t\ge T+1$. Let $G$ be its boundary value on $\phi=0$; the other edge is identical. Write
$$
           P_\tau^0 Z=f-\mathcal E_\tau Z-k^2 e^{-2t} Z ,
$$
understanding the cutoff on the potential. Thus $f$ consists of the cutoff commutator and $e^{\tau t}\chi e^{-2t} F$ with $F$ from (U4). We will use
$$
 \begin{split}
   \|Z\|_2&\le C(n\|G\|_*+n^{-1}\|f\|_2),\\
   \|Z|_{\phi=\pi/2}\|_*
       &\le(2+o(1))\|G\|_*+C n\|f\|_2,                          \tag{U11}
 \end{split}
$$
where $*$ is the $L^2(dt\,dz)$ norm, on one edge or on the meridian as indicated, and ordinary $2$ is product measure on the half-cylinder. In fact we use the sharper bound $\|Z\|_2\le C(\|G\|_*+n^{-1}\|f\|_2)$ from the adjoint Rellich estimate below.

The ordinary zero Dirichlet inverse of $P_\tau^0$ and its adjoint satisfy
$$
    n\|v\|_2+n\|\partial_t v\|_2+\|\nabla v\|_2+n^{-1}\|v\|_{H^2}
                                         \le C\|\text{source}\|_2 .
$$
These follow directly from (S3) and the modulus bound $|i\xi+\tau-l|\,|i\xi+\tau+l+1|\ge c n(1+|\xi|)$, by the odd extension in the hemisphere. They persist for the cut-off perturbations by the small inverse argument there. For the actual adjoint solution with right side $J$ it follows that
$\|(\Delta_{\mathcal C}+\tau^2+\tau)v\|_2\le C\|J\|_2$, since the drift is $(2\tau+1)\partial_t v$ and all other errors obey the displayed estimates. Pair this expression with the derivative of $v$ along a smooth vector field equal to the exterior unit normal on the boundary and bounded with its derivatives. Taking twice the real part and integrating by parts gives the squared boundary normal derivative up to terms bounded by $C(\|\nabla v\|_2^2+n^2\|v\|_2^2)$: the norm-square derivatives come from differentiating the gradient square and the value square once, using the zero trace. Thus the conormal is bounded by $C\|J\|_2$. Duality gives the sharper ordinary bound just stated, since unweighted edge measure is dominated by $dt\,dz$. This is the first part of (T4) of **edge-plane-relative.md** in the present coordinates.

Let $Y=Z-Z_0$, with $Z_0$ the free solution of §3 with the same trace. The following elementary weight estimate will be useful:
$$
              \|v/d_\theta\|_2\le C\|\nabla v\|_2
                                      \qquad(v|_{\partial}=0).
$$
At each $\vartheta$ this is the Dirichlet inequality in $\phi$, with the spherical angular coefficient $d_\theta^{-2}$. We prove, for every $J_0>0$,
$$
          \|Y/d_\theta\|_2
           \le C(\|f\|_2+n^{-2}\|Z\|_2)
                 + C_{J_0} n^{-J_0}(\|Z\|_2+\|G\|_*).            \tag{U12}
$$
Test $Y$ against $J/d_\theta$ where $J$ is smooth compactly supported in the interior. Solve the **free** adjoint with this right side and zero boundary, obtaining $v$. By the preceding weight estimate and the ordinary inverse gradient bound, duality gives $\|v\|_2\le C\|J\|_2$. The real energy identity of the adjoint (the time drift has zero real part) now gives $\|\nabla v\|_2\le C n\|J\|_2$, using $|\langle J/d_\theta,v\rangle|\le C\|J\|_2\|\nabla v\|_2$. For the next derivative multiply $v$ separately by $\theta_b,\theta_u$, the two smooth functions whose squared sum is $d_\theta^2$. The ordinary free $H^2$ estimate applies to both products because the right sides are bounded by $C n\|J\|_2$ by the commutator and the original weighted source. Thus
$$
       \|d_\theta\nabla^2 v\|_2+
            \|d_\theta\,\partial_\nu v\|_{2,\partial\mathcal C}
                                             \le C n^2\|J\|_2 .
$$
Integrate $\langle \mathcal E_\tau Z,v\rangle$ by parts twice. The factor $d_\theta$ is available on every second derivative of $v$ and on its conormal term paired with $G$; the other terms use only $v,\nabla v$ and the flat coefficient bounds. The potential costs $C n^{-2}\|Z\|_2\|J\|_2$ because $Z$ is cut off for $t\le T$. This proves (U12) by duality. The calculations use ordinary smooth solutions for each fixed test, and the bounds are independent of its distance from the boundary.

It remains to control the trace of $Y$ on $\phi=\pi/2$. On the cone $\pi/4<\phi<3\pi/4$ one has
$$
  \|\nabla Y\|_{2,\mathrm{cone}}
     \le C\left(n\|Y/d_\theta\|_2+\|f\|_2+n^{-2}\|Z\|_2\right)
                  + C_{J_0} n^{-J_0}(\|Z\|_2+\|G\|_*).           \tag{U13}
$$
Here are details at the possible polar singularities. Use angular cutoffs equal to one on this cone and supported in a slightly larger cone away from $\phi=0,\pi$. Their gradients cost $C/d_\theta$. In a still larger such cone,
$$
                \|d_\theta\nabla Z\|_2
                       \le C(n\|Z\|_2+\|f\|_2)
$$
with the norm restricted to the desired larger cone on the left. Test the perturbed equation against $\bar Z$ times $d_\theta^2$ and the square of a cone cutoff: the gradient of the combined linear cutoff $d_\theta$ times that cone cutoff is bounded, and the first- and zeroth-order coefficients cost $O(n)$ and $O(n^2)$. Uniform ellipticity and Cauchy–Schwarz give the inequality. Now test the free equation for $Y$ with $\bar Y$ times the square of the first cutoff. The cutoff gradient is paid by $\|Y/d_\theta\|_2$. For the second-order perturbation on $Z$ integrate by parts once; the principal coefficient has the needed $d_\theta$. Any resulting first-order term on $Z$ without $d_\theta$ can be paired with $\bar Y$ using $\|Y/d_\theta\|_2$ and the bound on $d_\theta\nabla Z$. All such terms have arbitrary polynomial decay in $n$. These estimates and absorption of the gradient square give (U13). If needed cut away $d_\theta<\epsilon$ with a transition on $[\epsilon,2\epsilon]$ before testing; the same gradient bounds hold and the limit follows from the finite norms above.

On the meridian the squared $*$ norm of $Y$ is bounded by
$$
       C\big(\|Y/d_\theta\|_2^2+\|\nabla Y\|_{2,\mathrm{cone}}^2\big)
$$
by the one-dimensional trace in $\phi$ on $[\pi/4,3\pi/4]$ and $|dz|=d\vartheta/d_\theta$. Using (U12), (U13), the sharper ordinary bound on $Z$ and (U9) proves (U11). The small coefficient error multiplying $\|G\|_*$ follows since $n\cdot n^{-2}=o(1)$.

## 5. The two physical traces in the same weighted norm

Write $\Lambda=e^{\tau t}\chi L$ pulled back to the boundary $\phi=0$ using its physical coordinates $(u,s)$, $u>0$. Denote $A_n=C_1^n n^n$, allowing the fixed base $C_1$ to increase finitely many times. We claim that for each fixed $J_0>0$,
$$
 \begin{split}
    \|G-\Lambda\|_*+\|f\|_2
       &\le A_n+C_{J_0} n^{-J_0}(\|\Lambda\|_*+\|Z\|_2),\\
    \|\Lambda\|_*
       &\le A_n+\tfrac\delta2(1+\varepsilon)^2
                         \|Z|_{\phi=\pi/2}\|_*
                         +C_{J_0}n^{-J_0}\|Z\|_2 .
 \end{split}                                                      \tag{U14}
$$
We spell out the coordinate and axis estimates. On $T\le t\le T+3$ all cutoff terms and ordinary bounded volume terms cost at most $A_n$. For boundary terms the factor $|u|^{1/4}$ in (U6), or the direct $O(u^2)$ vanishing of $L,g$ at fixed radius on the equator, suffices against the singular angular weight. The pullback boundary measure is exactly
$$
          dt\,|dz|=\frac{du\,d\ell}{r_b\,u},\qquad
                              r_b=(u^2+\ell^2)^{1/2},
$$
where $\ell$ is the boundary chart coordinate; $r_b$ differs from the physical $r=|(u,s)|$ by $O_N(r^N)$ for every $N$. The coordinate Jacobian tends to one. On the meridian the corresponding formula is $db\,d\ell/(r_m b)$, $r_m=(b^2+\ell^2)^{1/2}$.

For $t\ge T+3$ all the physical points in the integrals $I_L,I_W$ in §2 have log radii within $C e^{-3t}$ of $t$, by smoothness and flatness of the coordinate changes. For $I_L$ we use evenness of $L$ to count both edges. Then $\chi=1$ at those points and the exponential weights have bounded ratio. The physical measures of the local integrations are bounded by $C e^{-2t}$ times the unweighted equator measure or $C e^{-3t}$ times the cylinder measure, respectively. Hence
$$
             e^{\tau t}(I_L+I_W)
                         \le C e^{-2t}(\|\Lambda\|_*+\|Z\|_2)
$$
by Cauchy–Schwarz on bounded slabs. For (U4) the same comparison of radii holds throughout the thin source region since $a-H_e=O(|D|)$ is flat. Taking $p\ge2$ there, $|D|^p\le C I_L^{4/3}\le C_{M_0}r^{M_0} I_L$ for every $M_0$. Integrate this bound for the source and use (U6) for the trace difference. In (U6) and (U8) the remaining squared factor $|u|^{1/2}$ is integrable in the weighted angular measure, with a uniform bound, since $u=e^{-t}\sin\vartheta$ on the edge. This gives all the small errors asserted in (U14).

For the remaining term (U7), send the boundary coordinates $Y=(u,s)$ to the real point $(a,u',s')=(u,0,s)$, whose meridian coordinates will be written $(b',0,\ell')$. The map from $(u,s)$ to $(b',\ell')$ is injective with Jacobian tending to one, by the normal chart in the plane $u'=0$. The radius differs from the initial radius by $O_N(r^N)$ for every $N$, and
$$
               b'=(u-a_0(s))(1+o(1)).
$$
For the last equality the signed distance to the central curve vanishes at $a=a_0(s)$, with $a$-derivative tending to one uniformly on the segment to $a=u$. Thus on the retained region $u>C_0|a_0|$ this point is in the comparison domain and the ratio $b'/u$ is between $1-O(1/C_0)-o(1)$ and $1+O(1/C_0)+o(1)$. The ratio of volume elements in the two respective weighted trace norms is consequently as close to one as desired by the choice of $C_0$ and the small local radius. The exponential weights also have ratio tending to one uniformly on $t\ge T+3$, since $n\le e^t$ and the log-radius shift is flat. This gives the extra factor $1+\varepsilon$ on the norm in the second line of (U14). Only the one edge is counted. This proves (U14).

Choose $\varepsilon$ so that $\delta(1+\varepsilon)^2<1$. Use (U11) in (U14) with $J_0$ sufficiently large. The first inequality and ordinary bound for $Z$ give $\|G\|_*\le(1+o(1))\|\Lambda\|_*+O(A_n)$ and $n\|f\|_2\le o(1)\|\Lambda\|_*+O(n A_n)$. The second inequality now gives
$$
          \|\Lambda\|_*\le
                \big(\delta(1+\varepsilon)^2+o(1)\big)
                                  \|\Lambda\|_*+O(n A_n).
$$
Absorb to obtain $\|\Lambda\|_*\le C_2^n n^n$. Finally $B_{n-1}\le C_3^n n^n$ by evenness and Cauchy–Schwarz on $t\ge T+1$, integrating $\Lambda$ against $e^{-t/2}$ with the ordinary angular measure dominated by the weighted measure. The physical and chart radius weights have bounded ratios there. The omitted portion costs at most $C^n n^n$ since its physical radii are bounded below by $c/n$ and $L$ is integrable in $dr/r\,d\omega$. This contradicts (U3), proving (U2).

The midpoint source was controlled on a smooth extension only through its true wall flat residual, not by imposing a supplementary Helmholtz solution in a buried chamber. The proof needs the physically accessible zero sheet in (U1) and the incoming-wave obstruction inside (U3). It leaves open cases of comparable or dominant relative discrepancy, including oscillatory sign changes.
