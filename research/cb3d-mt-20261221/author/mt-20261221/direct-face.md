# A uniform bound for every finite combination on the retained tails

Use the polynomial and node kernels in (D7)–(D9) with $l=\lambda>1$, and the uniform tests of (P20)–(P26) with their prescribed tail corrections. The measured region and projection are (H1)–(H2) with $\gamma=1$. All constants may depend on $l$ and auxiliary fixed weights. They do not depend on the finite combination, its number of directions or nodes, the target $|X|\le5$, or sufficiently small $\kappa>0$. We will choose starts depending on $\kappa$ and on the lists, **before** taking any combination or applying the physical return map. The frequency smallness bound must be independent of the starts.

Write $U=DQ$ for the auxiliary symmetric harmonic function and $U^\kappa=DQ^\kappa$ (neither denotes the physical total here). Put
$$
       d=\|w_l JQ^\kappa\|_2,\qquad
       S=\sup_{|\xi|\le5}|U(\xi)|.
$$
We prove directly
$$
                            S\le C d .                            \tag{D20}
$$

## 1. From measured data to the two shifted faces

The homogeneous terms at zero satisfy
$$
                   |U_n(\xi)|\le C S (R/3)^n.                     \tag{D21}
$$
Indeed $U$ is harmonic on the ball up to radius five since all poles have radius at least $100$. Orthogonality on its boundary gives a bound by $\sqrt{2n+1} S(R/5)^n$ by the spherical harmonic addition formula.

In a neighborhood of the face $a=-L$, $L=20$, choose a point $\xi$ with $|a+L|\le1$, $R=|\xi|$. On the radial segment $X=y\xi/R$, $2\le y\le R$, the measured norm gives
$$
           |U^\kappa(X)|\le C d e^{C\Phi_l(R)}.                    \tag{D22}
$$
To see this, $X_a\le-19y/R$. A ball of radius $1/(4R)$ about it stays in the measured set, with transverse radius and $-\cos\phi$ both bounded below by $c/R$. Its inverse weight is at most $\exp(C\Phi_l(R)+C\sqrt R)$ by (H1). On the open measured region $U^\kappa=D(JQ^\kappa)$ in distributions, since $D$ differentiates only in azimuth and kills exactly the five discarded modes there. To convert this distribution bound to a value, take the Kelvin transform $|Y|^{-1}Q^\kappa(Y/|Y|^2)$, which solves the constant coefficient Helmholtz equation away from the poles and zero by (D7), (H3) and radial recursion. Rotation derivatives commute with the transform. In the transformed neighborhood, test its $D$ derivative with a smooth radial averaging kernel of mass one supported in a ball of radius $c'/R^3$ about the transformed center. This average is the value times the average of $\sin(\kappa r)/(\kappa r)$ by the spherical mean equation, hence its factor is bounded away from zero for $0<\kappa\le1$ and small $c'$. Move $D$ onto the test kernel and undo inversion. Only fixed powers of $R$ are lost by derivatives, Jacobians and multipliers: the two radii of the centers are in $[2,R]$ and $[1/R,1/2]$. The discarded angular modes pair to zero. Cauchy–Schwarz with the measured norm gives (D22), absorbing the polynomial and $e^{C\sqrt R}$ costs. This argument needs no bound on the individual coefficients in the finite combination.

Set $S_1=\sup_{2\le y\le R}|U(y\xi/R)|$. Apply (D9) at the point $X$ with radial variable $y$. For $n<j$ the finite sum multiplied by $y^{-2j}$ is at most $C S$ by (D21). In the integral, when $vy\le2$, the Taylor remainder is bounded by $C S(vy)^j$ by summing (D21). When $vy\ge2$, the bound is $S_1+C S(vy)^j$, using the full value and the subtracted polynomial. Multiplication by $y^{-2j}$ gives at most $C(S+S_1)v^j$ on both parts. The remaining $v^{-1/2}$ is integrable. Thus (D22) and absolute summation give
$$
       S_1\le C d e^{C\Phi_l(R)} + C\kappa^2(S+S_1).
$$
Choose a fixed upper bound for $\kappa$ sufficiently small to absorb the last $S_1$ term. We have the estimate for $U$ in this strip, and by harmonic interior estimates also for its gradient on the middle face. Exchange gives the other face. In particular
$$
  |U|+|\nabla U|\le C(d+\kappa^2 S)\exp(C_1\Phi_l(R))
                     \qquad(a=-L\text{ or }u=-L).                \tag{D23}
$$
The constants are fixed prior to choosing the tail thresholds.

## 2. The singular Green formula

Use the corrected test $W$ for the target $X$ in the ball, keeping as many directions as needed for the finite combination. It has the poles (P20), is even, and obeys
$$
  q_i(W)=\rho_i^3\left[(\partial_x D W)(\rho_i e_i)
       +\int_0^1 L_{\rho_i}(v)v^{-3}
                         (\partial_x D W)((\rho_i/v)e_i)\,dv\right]=0
$$
for every included point. Its weighted face integral of $|W|+|\nabla W|$ with exponent $C_1\Phi_l$ is bounded uniformly. We need rapid decay of individual tests at infinity only for each finite sum.

Apply Green's formula for $U=DQ$ and $W$ in $\mathcal W$. The polynomial contributes no source. For each static kernel, $\Delta K^0_{\rho,e}=4\pi\rho^3\partial_x\delta_{\rho e}$, and $D$ commutes with the Laplacian and is formally skew for Lebesgue integration. Thus the source paired with $W$ for $D K^0$ is $4\pi\rho^3(\partial_x D W)(\rho e)$. These formulas may be applied by distributional differentiation near the point and ordinary integration by parts elsewhere. The pole sets are disjoint, so near each pole the other function is smooth. There is no additional term at the wedge edge, where all functions are smooth, or at infinity by rapid decay against each fixed polynomial or static kernel. The same calculation applies separately to all dilated kernels in (D7) before averaging. On the faces the distance to $\rho_i e_i/v$ is at least $c(R+\rho_i/v)$ since both normal components of $e_i$ are bounded below and the face coordinate is negative. Values and fixed derivatives of $D K^0_{\rho_i/v,e_i}$ there grow at most polynomially in $R$ uniformly in $v$. Thus the boundary integrals converge absolutely against $L_{\rho_i}(v)=O(v^{3/2})$. The source integrals converge by decay on the rays, and the evaluations on the target ball are uniformly bounded before multiplication by the fixed coefficients. This justifies integration in $v$ without Green's formula across a line singularity.

All node terms therefore cancel. The contribution from (P20) is $-4\pi U(X)$ by symmetry. Taking absolute values in the face integrals gives
$$
                   4\pi |U(X)|\le C'(d+\kappa^2 S).
$$
By the uniform choice of starts and weighted face bound, $C'$ does not depend on $\kappa$ or on the finite combination. Reducing the fixed upper bound on $\kappa$ and taking the supremum proves (D20). In particular no estimate growing with the number of earlier rows has been iterated here.
