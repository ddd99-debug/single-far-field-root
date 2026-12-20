# A one-sided obstruction beyond all jets on the actual mixed rim

HM author proof. We use the real three-dimensional Helmholtz equation, and construct a finite singular expansion afresh for each tested row. An exact singular solution at a pole of an unknown global operator is unnecessary. The logarithms at the intermediate resonances have to be kept. The estimate is local. The rest of the outer cap and the entire hidden chamber may be changed.

## 1. Statement

Let the visible circle have radius $a>0$ in the plane $x=0$, with $u=(y,z)=r(\sin\phi,\cos\phi)$. Take an original body with this open local own-fluid chart near the whole circle. Use coordinates
$$
 c=\sqrt a,\quad \xi=\sqrt{|X|-x}-c,\quad \upsilon=\sqrt{|X|+x}-c,
 \quad
 x=((c+\upsilon)^2-(c+\xi)^2)/2,\quad r=(c+\xi)(c+\upsilon).
$$
Locally the wall is $\xi=h(\upsilon,\phi)$ and the own fluid has $\xi>h$. Assume $h$ is smooth through zero and flat there in $\upsilon$. The exterior plane just outside the circle lies in the unbounded common fluid of the body and its reflection across $x=0$. Nothing else is prescribed about the shape on the $\upsilon>0$ side. Write
$$
        h(-s,\phi)=-d(s,\phi),\qquad s>0 .
$$
Suppose for some scalar function $D(s)\ge0$ positive arbitrarily near zero and continuous for $s>0$,
$$
                c_0D(s)\le d(s,\phi)\le C_0D(s)
                 \quad(0<s<s_*),\qquad c_0>0.                   \tag{M1}
$$
Thus the lower mixed fluid contains the model sector. This is a departure of one sign, with no needed lower bound on its rate. All estimates allow $D$ and $d$ to be smaller than every power. No analyticity at the seam is assumed.

**Conclusion.** No nonzero smooth own solution of $(\Delta+k^2)U=0$ near this rim, Dirichlet on the wall, can have $U_x=0$ on the indicated exterior plane and a nonzero finite jet somewhere along the circle. In particular the actual plane experiment cannot be an equal-data mirror pair. It is enough that the candidate physical field obey the assumptions on one real quadrature with a finite jet. This uses no upper or lower restriction on $k>0$.

For that last inference use the finite boundary order property of a nonzero smooth Dirichlet solution, or the elementary local frequency argument in §5 below. For tangent incidence the actual incident wave is even, and a match makes the true total even in the unbounded common component by covariance, Rellich and continuation. Its plane derivative is therefore zero there. The field is nonzero in every fluid neighborhood by connectedness and the prescribed illumination at infinity. We neither use nor conclude equality in a hidden component.

## 2. The actual equation and what smoothness gives

Set $w=r^{1/2}U$, taking a nonzero real quadrature. Write $w_m$ for the coefficient against any fixed real sine or cosine of order $m$, including the constant. In the common model sector
$$
 \xi=\rho\cos(\pi/4-\theta),\quad
 \upsilon=\rho\sin(\pi/4-\theta),\qquad
 0<\theta<\omega=3\pi/4,\quad 0<\rho<r_0 ,
$$
we have $\xi>0$, $\upsilon<\xi$, and $x<0$. Near $\theta=0$ with $\upsilon\ge0$ we have $\xi\ge\upsilon>h(\upsilon,\phi)$ by flatness. The rest lies inside by (M1). The coordinate map is conformal on each meridian with squared factor $(c+\xi)^2+(c+\upsilon)^2$. Since conjugation by $\sqrt r$ removes the radial first derivative, exactly
$$
 (\Delta_{\xi,\upsilon}+V) w_m=0,\qquad
 V=k^2((c+\xi)^2+(c+\upsilon)^2)
    +(1/4-m^2)((c+\xi)^{-2}+(c+\upsilon)^{-2}).
 \tag{M2}
$$
The Neumann condition becomes $\partial_\theta w_m=0$ at $\theta=0$. At $\theta=\omega$ the value is the projection of $w(0,-\rho,\phi)$, not an independently imposed boundary datum. It is flat by the actual wall condition. Smoothness gives expansions at the origin in nonnegative **integer** powers of $\rho$, to any fixed order with differentiated remainders, uniformly in this closed sector.

Take the minimum transverse order $l$ with some nonzero coefficient on the circle. It is finite if any full jet is nonzero, since derivatives along the circle of identically vanishing coefficients vanish too. The homogeneous part of degree $l$ at each $\phi$ is harmonic in $(\xi,\upsilon)$ by the equation before projection. Its trace vanishes at $\xi=0$ by flatness. Its $\xi$ derivative at $(0,-1)$ is a smooth function $A(\phi)$ not identically zero, since zero Cauchy data would kill the polynomial. Thus
$$
 w(0,-s,\phi)=d(s,\phi)s^{l-1}\big[A(\phi)+O(s)\big]
 \tag{M3}
$$
uniformly by integration from the actual wall and smooth Taylor estimates. This also holds when the displacement vanishes. In fact the Neumann condition forces $l=2\bmod 4$, but the proof does not need its precise value. Choose a fixed real trigonometric polynomial $P$ approximating $A$ sufficiently well in uniform norm that
$$
 \int_0^{2\pi} P(\phi) w(0,-s,\phi)\,d\phi
                   \ \ge c_1 D(s)s^{l-1}
$$
for all small $s$. The main lower bound comes from $c_0\int A^2$ and the error from $C_0\|P-A\|_\infty\int|A|$ and (M3). Each separate retained coefficient is bounded in absolute value by $C D(s)s^{l-1}$.

## 3. Uniform singular tests

Fix one of the finitely many orders in $P$. Let $\lambda=4n+2/3$, $N=4n$, $n\ge1$. We construct
$$
 v=\rho^{-\lambda}\sum_{j=0}^N \rho^j P_j(\theta,\log\rho),
 \qquad P_0=\cos(\lambda\theta),
$$
where each polynomial in its second variable satisfies Neumann at zero and Dirichlet at $\omega$ in its angle. In particular $\sin(\lambda\omega)=(-1)^n$. There are constants $B,C$ independent of $n$, and $0<\varepsilon<1/3$, such that on a fixed small sector
$$
 \begin{split}
 |(\Delta+V)v|&\le C B^{N+1}\rho^{-5/3-\varepsilon},\\
 \partial_\theta v(\omega)&=\rho^{-\lambda}
          \big[-\lambda\sin(\lambda\omega)+O(\rho^{2-\varepsilon})\big].
 \end{split}                                                     \tag{M4}
$$
At a fixed positive small radius $r_0$, $v$ and its first derivatives are at most $C(r_0)^{N+1}$.

To prove this write $V=\sum_{i\ge0}\rho^i V_i(\theta)$ with $\|V_i\|_\infty\le C^{i+1}$ by (M2). With $t=\log\rho$ and $p_j=-\lambda+j$ solve
$$
 [\partial_\theta^2+(p_j+\partial_t)^2]P_j=
          -\sum_{i+q=j-2}V_i P_q,\qquad j\ge1,                 \tag{M5}
$$
taking $P_1=0$. Use the norm $\sum_a H^a\|f_a\|_\infty$ for $\sum_a f_a(\theta)t^a/a!$ with $H$ a fixed large number. Differentiation costs at most $1/H$, integration from zero costs $H$.

The inverse of $\partial_\theta^2+z^2$ with these endpoints has Green kernel
$$
 -\frac{\cos(z\theta_<)\sin(z(\omega-\theta_>))}
              {z\cos(z\omega)} .
$$
Here the subscripts indicate lesser and greater arguments. Its derivative jump is one. Its poles are simple at $z=(4q+2)/3$, $q\in\mathbb Z$. Every $p_j$ lies either at a pole or at least $1/3$ from all poles. On the circles $|z-p_j|=1/6$ the operator and its first angular derivative are uniformly bounded from continuous inputs to sup norm, by the kernel formula, since $|p_j|\ge2/3$. Its Laurent coefficients there consequently satisfy $\|R_a\|_{C^0\to C^1}\le C6^{a}$ for $a\ge0$, $\|R_{-1}\|\le C$. A right inverse on polynomials is
$$
 R_{-1}\int_0^t+\sum_{a\ge0} R_a\partial_t^a .
$$
This follows by multiplying the Laurent identity on the left by the differential polynomial in (M5). Only $\partial_t\int_0^t=1$ is needed. The sum terminates on each polynomial. Thus for fixed $H>6$ this right inverse, including the first angular derivative, costs a constant independent of $j,n$. The coefficients are twice differentiable by the equation or the kernel. Resonant solutions are taken with the indicated integration constant, introducing logarithms but no independent integer powers.

Use $H$ so large that $\varepsilon=1/H<1/3$. The geometric convolution in (M5) now gives
$$
       \|P_j\|_H+\|\partial_\theta P_j\|_H\le C B^j
               \qquad (1\le j\le N).
$$
Indeed $\|P_0\|_H=1$ without its derivative and the forcing uses no angular derivatives. Take $B$ large enough to absorb $\sum_{i\ge0} C^{i+1}B^{-2-i}$ times the inverse bound. Evaluation costs at most $\exp(|\log\rho|/H)=\rho^{-\varepsilon}$ for $\rho<1$. Choose $r_0$ small enough that the geometric majorants converge. The uncancelled terms begin at power $-\lambda-2+N+1=-5/3$, which proves (M4). The radial derivative uses just one $t$ derivative and the power factor. All estimates hold simultaneously for the fixed finite list.

## 4. The rows of the actual field

Integrate Green's identity for $w_m$ and $v$ on $\delta<\rho<r_0$, $0<\theta<\omega$. The volume term is bounded by $C^{N+1}$ by (M4), since its exponent is greater than $-2$. The outer circle has the same bound. At $\theta=0$ the boundary term is zero, and at $\theta=\omega$ it is, up to overall sign,
$$
             \int_\delta^{r_0} w_m(0,-s)
                           \partial_\theta v(s,\omega)\,\frac{ds}{s}.
$$
For each fixed $n$ this converges by flatness. Thus the inner arc term has a finite limit. Its expansion is a finite sum of powers $\delta^{j+b-\lambda}$ times polynomials in $\log\delta$, plus $o(1)$ by taking the Taylor expansion of $w_m$ past degree $\lambda+2$. Here $j,b$ are nonnegative integers. There is **no constant exponent**, even at any intermediate resonance. Existence of the limit kills all grouped negative powers and the limit is zero. This argument requires no bound on the Taylor constants as $n$ increases.

Take the linear combination with the coefficients of $P$, orient by $-\sin(\lambda\omega)$, and reduce the fixed $r_0$ to absorb the error in (M4) via (M3). Then
$$
        \lambda\int_0^{r_0}D(s)s^{l-1-\lambda}\frac{ds}{s}
                        \le C_*^{N+1}.                           \tag{M6}
$$
This is impossible. A fixed positive-mass interval below $\min(r_0,1/(2C_*))$ gives faster growth. No saddle point approximation and no interchange of an unbounded-order expansion with the small-arc limit has been used.

## 5. Finite order at a smooth physical wall

For completeness take a nonzero real quadrature $u$ in the actual fluid. In one extra Euclidean variable $t$ the function $e^{kt}u$ is harmonic and still Dirichlet on the product wall. Flatten by normal coordinates based on smooth wall coordinates orthonormal at the point and retain $t$. The pulled back equation is divergence form with real symmetric coefficient $A=|\det D\Psi|D\Psi^{-1}D\Psi^{-\top}$, equal to the identity at zero and with no normal-tangential terms by the normal parametrization. Extend the function oddly and the coefficient evenly through the flat wall. The extension $v$ solves the equation weakly by reflecting test functions, is piecewise smooth with continuous first derivatives, and $A$ is Lipschitz, uniformly positive definite on a small ball.

Here are the frequency estimates for this setting in dimension $d=4$. Write $r=|X|$, $\nu=X/r$, $\mu=\nu\cdot A\nu=1+O(r)$, $Z=AX/\mu=X+O(r^2)$ with $DZ=I+O(r)$ almost everywhere, and
$$
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v
      =\int_{\partial B_r} v\,b,\qquad b=\nu\cdot A\nabla v .
$$
$H,D>0$ for small radii by the energy identity, oddness and nontriviality on every half-ball. Direct differentiation gives
$$
 H'=\big((d-1)/r+O(1)\big)H+2D .
$$
Indeed $\mu$ has bounded derivatives away from the center and the tangential vector $A\nu-\mu\nu$ has size $O(r)$ and bounded spherical divergence in physical units. Integrate its product with $\nabla(v^2)$ by parts on the sphere. Next apply the divergence theorem to
$$
 Z(\nabla v\cdot A\nabla v)-2(Z\cdot\nabla v)A\nabla v .
$$
The Hessian terms cancel and the divergence is $(d-2)\nabla v\cdot A\nabla v+O(r)|\nabla v|^2$ by the coefficient bounds and the equation. There is no interface measure since the two traces agree. As $Z\cdot\nu=r$ and $Z\cdot\nabla v=rb/\mu$, this gives
$$
 D'=((d-2)/r+O(1))D+2\int_{\partial B_r} b^2/\mu .
$$
Cauchy–Schwarz now gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ has a finite upper bound near zero and the $H'$ equation gives $H(r)\ge c r^C$ there. Vanishing of every original jet would contradict this. This proves the finite-order property without assumptions on curvature sign, analyticity of the wall or spectral simplicity.

## 6. Both signs of departure, even on the same circle

The following extension also covers a narrowing sector. Suppose
$$
        d(s,\phi)=D(s)(B(\phi)+o(1))                               \tag{M7}
$$
uniformly, where $D\ge0$ is continuous, positive arbitrarily near zero, and $B$ is continuous with nonzero set dense in the circle. The equation includes $d=0$ on any zero slices of $D$. There is no sign condition on $B$. For example, any nonzero real trigonometric polynomial works. Then the conclusion of §1 still holds. The field for this assertion must be smooth to its actual wall. In particular no smoothness for an arbitrary mixed solution is assumed.

Use the **intersection** of the true lower sector and the model sector. Set $s=-\upsilon$ near the negative bounding ray and write
$$
 b(s,\phi)=\max(0,-d(s,\phi)).
$$
The side of the intersection is $\xi=b(s,\phi)$ for small $s$, the other side being the Neumann diagonal. The graph $b$ is Lipschitz with all its first derivatives a.e. bounded by every power of $s$. On the actual part $d<0$ we have $w=0$, with
$$
 w_\xi(b,-s,\phi)=s^{l-1}(A(\phi)+O(s)).
$$
On $d\ge0$ the side is that of the model and (M3) holds. All estimates use the full field before taking angular coefficients.

Choose a real trigonometric polynomial $P=\sum_m a_m e_m$, where $e_m$ denote real harmonics, so that $\int P A B>0$. This is possible since $A B$ is continuous and nonzero somewhere. Apply Green's identity with the full test $v=\sum_m a_m e_m v_m$ from §3. The divergence operator in the three variables is
$$
 \mathcal L=\partial_\xi^2+\partial_\upsilon^2+q\partial_\phi^2
       +k^2((c+\xi)^2+(c+\upsilon)^2)+q/4,\quad
 q=(c+\xi)^{-2}+(c+\upsilon)^{-2}.
$$
Its angular divergence is exactly $q\partial_\phi^2$ and its volume measure here is $d\xi\,d\upsilon\,d\phi$. Use the outward flux $w\,\nabla v-v\,\nabla w$ with matrix $\operatorname{diag}(1,1,q)$. The volume and outer terms again cost at most $C^{N+1}$. The inner arc is shortened by an angular length smaller than every power of its radius. For each fixed $n$ its expansion is unchanged through all constant and negative powers by the uniform polynomial bounds on the test and smooth Taylor remainders on the true part. One may integrate the Taylor polynomials over the entire model arc. Thus its limit is zero as before.

Take $s_0$ fixed small enough that the whole intersection side over $0<s\le s_0$ is below the outer truncation. The rest is absorbed in the outer bound. Denote by $J_n(s,\phi)$ the side flux density with respect to $ds\,d\phi$. On $d\ge0$ it is $w\,\partial_\theta v/s$. On $d<0$ it is
$$
       v\,w_\xi(1+b_s^2+q b_\phi^2).
$$
This follows by differentiating the zero trace along the graph and using the area normal $(-1,-b_s,b_\phi)$ in $(\xi,\upsilon,\phi)$. On the set $b=0$, its derivatives vanish a.e. there. On $d<0$ the test is evaluated at
$$
 \rho=s(1+b^2/s^2)^{1/2},\qquad
 \theta=\omega-\arctan(b/s).
$$
The leading term there is $\rho^{-\lambda}\sin(\lambda\omega)\sin(\lambda\arctan(b/s))P(\phi)$. The other terms have an extra factor $O((b/s)\rho^{2-\varepsilon})$ relative to $\rho^{-\lambda}$ by the uniform derivative bound and vanishing at the model side. Consequently, uniformly,
$$
 |J_n|\le C\lambda s^{l-2-\lambda}D(s).
$$
On any interval where $\sup_\phi \lambda|d|/s=o(1)$, with its outer endpoint tending to zero, both side formulas give
$$
 -\sin(\lambda\omega)\int J_n(s,\phi)\,d\phi
     =\lambda s^{l-2-\lambda}D(s)
        \left[\int P A B+o(1)\right].                           \tag{M8}
$$
In particular the two signs do not introduce two independently selectable real velocities.

We now prove that this good interval carries more mass than all the possible oscillation outside it. This does not need a lower bound on $D$. Put $t=-\log s$, $t_0=-\log s_0$, $g(t,\phi)=e^t d(e^{-t},\phi)$, and
$$
 m(t)=\sup_{\tau\ge t,\,\phi}|g(\tau,\phi)|.
$$
The function $g$ is smooth with bounded derivatives of every fixed order on this half cylinder. It tends uniformly to zero, $m$ is continuous, positive and decreases to zero. Choose $T=T_n$ with $m(T)=\lambda^{-2}$. Then $T\to\infty$ and (M8) holds throughout $t\ge T$. There is a point $(t_*,\phi_*)$, $t_*\ge T$, attaining that supremum. On $t\ge T$ we have $|\partial_t g|\le C\lambda^{-3/2}$. Indeed use the forward four-point difference of spacing $\lambda^{-1/2}$ exact for cubic polynomials. Its size is $O(\lambda^{1/2}\lambda^{-2})$ and its error is bounded by a constant times $\lambda^{-3/2}$ using the fourth derivative.

Thus $|g(t,\phi_*)|\ge\lambda^{-2}/2$ throughout $t_*+[a_1,2a_1]\lambda^{-1/2}$ for some fixed small $a_1>0$. By (M7) the quantity $e^t D(e^{-t})$ has the same lower bound up to a constant there and is bounded on the full half-line. Since
$$
 s^{l-2-\lambda}D(s)|ds|=
        e^{(\lambda-l)t}\, e^t D(e^{-t})\,dt ,
$$
the good portion of the oriented integral is at least
$$
 c\lambda^{-3/2}e^{(\lambda-l)(T+a_1/\sqrt\lambda)} .
$$
The entire portion on $t_0\le t<T$ costs at most $C e^{(\lambda-l)T}$ by the absolute bound. The first lower bound dominates this cost and every $C^{N+1}$. This contradicts Green's identity and proves the extension.

## 7. Application to the actual nonrotating trial

For (G) the signed parameter $s_{\rm old}=1/4-\sqrt{1-r^2/b^2}$ on the lower sheet is $-\gamma s+O(s^2)$ at $\xi=0,\upsilon=-s$, with $\gamma=4ac/b^2>0$. The signed difference $x-(r^2-a^2)/(2a)$ has $\xi$ derivative $-2c$ at the circle. The departure of the real graph from the parabola at that parameter is
$$
 b\tau\left[2s_{\rm old}^2L+
       \epsilon\,s_{\rm old}(1/2-s_{\rm old}+2s_{\rm old}L)
                        Y^2 Z_0 L\right].
$$
The mean value theorem for the implicit graph (its transverse derivative tends uniformly to $-2c$) gives (M7) with
$$
 D(s)=s L(-\gamma s),\qquad
 B(\phi)=-\frac{b\tau\epsilon\gamma}{4c}(a/b)^3
                       \sin^2\phi\,\cos\phi .
$$
Indeed the change of order $s^2$ in the argument of $L$ changes its ratio by $1+O(s^{2/3})$. Here $\epsilon\ne0$. The sign changes around the rim. Retaining **only this lower collar**, one can throw away the back pole, the whole upper cap, the original graphs away from the collar, even axial graph structure and the symmetry $J$, subject to the stated own chart and visibility. None of their legal replacements can give a match. If $\epsilon=0$, (M1) instead applies with $D=s^2 L(-\gamma s)$. The excluded collar has exactly compatible formal jets of every order. In contrast to the straight-edge model of HT spectrum-inner §6 this uses the actual radial weight, the variable potential, the moving smooth wall, and no postulated mixed singular expansion of the unknown field. Sign oscillation in the *radial* variable without (M1) or (M7) is a separate issue.

