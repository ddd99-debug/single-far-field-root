# Keeping all the old moments and all earlier probes

## 1. Exact normal kernels and their harmonic representatives

Continue the conventions of (D1). Fix $1<l_0\le l\le l_*$, with $l_0,l_*$ fixed, and take $0<\kappa\le1$ sufficiently small for (H4) at $l_0$. All the radii below are at least $100$, with polar directions $e=e_\theta$ on the specified arc. A point is denoted $i=(\rho_i,e_i)$, distinct points having distinct locations. Write
$$
 \begin{split}
 K_i^\kappa(\xi)&=
 \left.\partial_{Z_x}\frac{\cos(\kappa|Z-\xi/R^2|)}
                             {R|Z-\xi/R^2|}\right|_{Z=e_i/\rho_i},\\
 K_{\rho,e}^0(\xi)&=\frac{\rho^3 \xi_x}{|\xi-\rho e|^3},\\
 Q_i(\xi)&=K_i^0(\xi)+\int_0^1 L_{\rho_i}(v)K^0_{\rho_i/v,e_i}(\xi)\,dv,
 \quad
 L_\rho(v)=\sum_{j\ge1}
       \frac{(-\kappa^2/(4\rho^2))^j}{j!(j-1)!}\,
               v^{3/2}(1-v)^{j-1}.                              \tag{D7}
 \end{split}
$$
Here $R=|\xi|$, $\xi_x=(\xi_u-\xi_a)/\sqrt2$. The harmonic kernel follows by direct differentiation at zero frequency and the inversion formula for distance. All kernels change sign under $M$. The harmonic representative $Q_i$ is well defined off the ray from $\rho_i e_i$ to infinity in direction $e_i$, by local uniform convergence with derivatives. On $\mathcal A$, $|Z-\xi/R^2|\ge c(\rho_i^{-1}+R^{-1})$ at the indicated evaluation, by positive angular separation from every measured direction. Hence $|K_i^\kappa|\le C(1+R)$ and its measured norm is bounded independently of the node.

For a finite high-mode antisymmetric harmonic test polynomial $P$ as in (H3), take real $b_i$ on a finite node list. Set
$$
 Q=P+\sum b_iQ_i,\qquad Q^\kappa=\mathcal H_\kappa P+\sum b_i K_i^\kappa,
 \qquad D=\Omega(\Omega^2+1)(\Omega^2+4),\quad
 \Omega=a\partial_u-u\partial_a .
$$
Then, with $Q_n$ the harmonic homogeneous Taylor terms of $Q$ at zero,
$$
         Q^\kappa(\xi)=\sum_n S_n(\kappa/R)Q_n(\xi)
                 \qquad(0<R<20).                                 \tag{D8}
$$
Here are details of this transfer. In the variables $Z,\xi/R^2$ the smaller radius on the stated range is the radius of $Z$. In the expansion of $\cos(\kappa |Z-Y|)/|Z-Y|$ in unit-sphere harmonics of degree $n$, the Newton term is multiplied by
$$
       T_n(\kappa|Z|)S_n(\kappa|Y|),\qquad
       T_n(y)=\sum_{j\ge0}\frac{(-y^2/4)^j}{j!(n+3/2)_j},
$$
where the subscript denotes the rising factorial. Indeed projection in the two angles couples only equal degrees by the spherical harmonic addition formula. The radial equation in the smaller radius has only its regular branch, with the stated factor by coefficient recursion. Its leading coefficient as a function of the larger radius satisfies the other radial equation. Expansion of the cosine in powers of distance shows only powers $-1-n+2j$ there, by taking the homogeneous degree $n$ in the smaller vector. Its leading singular term is the Newton one. The regular branch beginning at $n$ has the opposite parity of powers and cannot enter. The singular series is (H3) by the radial equation. All projections and differentiations here can be done at a strict ratio below $1/4$, by convergent Taylor expansion in the smaller vector or the geometric decay of the Newton angular coefficients with bounded radial multipliers for fixed radii. Differentiation at $Z=e_i/\rho_i$ in $x$ is tangential. For the Newton kernel the result after division by $R$ is $K_i^0$, so its Taylor components in $\xi$ acquire exactly these two factors. The beta integral for $(n+3/2)_j^{-1}$ and $K^0_{\rho,e}(v\xi)=vK^0_{\rho/v,e}(\xi)$ give the $v^{3/2}$ in (D7), proving (D8).

Under $D$, the identity (D8) holds termwise by angular invariance of radial multipliers. Write $U=DQ$, $U_n=DQ_n$ and $U^\kappa=DQ^\kappa$. On each ray in $a<0$ we can continue (D8) for $U^\kappa$ to all $R>0$ in the following form:
$$
 U^\kappa=U+
 \sum_{j\ge1}\frac{(\kappa^2/2)^j R^{-2j}}{j!}
 \left[
 \sum_{n<j}\frac{U_n}{\prod_{h=0}^{j-1}(2n-1-2h)}
 +\frac{2^{-j}}{(j-1)!}\int_0^1
        v^{-j-1/2}(1-v)^{j-1}
          (U(v\xi)-\sum_{n<j}U_n(v\xi))\,dv\right].               \tag{D9}
$$
This is (H15) on the small ball. On any compact radial subinterval take a complex neighborhood small enough for the full dilation segment to avoid all the rays of (D7). The Taylor remainder in the integral is bounded by $C^{j+1}v^j$ there, using convergent Taylor expansion near zero, and elsewhere a geometric bound on the subtracted terms and boundedness of $U$. This gives locally normal convergence, justifying continuation. Evaluation at $u<0$ follows also by exchange. No convergence of the homogeneous expansion at a radius beyond a pole is required.

## 2. Prior estimate uniform in the polynomial order and all new poles

Let $\mathcal O$ be a fixed finite list of earlier points. Let $\mathcal B$ be a new finite list, arbitrary except for the above restrictions. Use
$$
      d=\|w_l J Q^\kappa\|_2,\qquad B_1=\sum_{i\in\mathcal B}|b_i|.
$$
We first show
$$
       \sum_{i\in\mathcal O}|b_i|+\|w_{l_0}J\mathcal H_\kappa P\|_2
                    \le C_{\mathcal O}(d+B_1).                    \tag{D10}
$$
It suffices to show the bound for old nodes only in the weaker measured norm with $l_0$, since $w_{l_0}\le w_l$ and each new kernel has uniformly bounded measured norm. If the coefficient bound fails, normalize the old coefficients to have sum of moduli one, take a convergent subsequence of them and a sequence of polynomials for which the projected difference tends to zero. The corresponding projected polynomial terms are Cauchy. By (H5) the polynomials converge to an entire harmonic function locally with all derivatives. Their images by $\mathcal H_\kappa$ converge locally away from zero, with derivatives, to a real analytic function there. Indeed on each real ball use (H5) on a concentric ball four times larger and (W6) or the homogeneous spherical expansion for geometric coefficient decay. The factors $S_n(\kappa/R)$ are uniformly bounded on compact annuli, and the limits satisfy $(\Delta+\kappa^2/R^4)H=0$ by the radial equation (or Kelvin inversion). Interior estimates give convergence with derivatives and analyticity, also by Kelvin inversion back to the constant coefficient equation.

Applying $D$ kills the five discarded modes on the open measured set, hence in distributions there the limiting differentiated polynomial image cancels the limiting differentiated kernels. All solve the same elliptic equation off zero and the finitely many poles. Unique continuation on that connected region would remove the singularity of the sum at every old pole. But near $\xi=\rho e$, $K^\kappa$ has leading singularity $\rho^3\xi_x/|\xi-\rho e|^3$ with derivatives of the correction two powers less singular. This follows by differentiating the distance formula and expanding the cosine at zero. The top part of $D$ there is $(\rho\cos\theta)^5\partial_x^5$, giving a nonzero leading term on the line through the pole parallel to $x$. The other kernels are analytic there. Each coefficient must vanish, impossible. The triangle inequality gives the polynomial bound in (D10).

## 3. The differentiated harmonic tests on the two faces

For some $0<\sigma\le1$ independent of the polynomial and of the nodes, write
$$
       T=d^\sigma (d+B_1)^{1-\sigma}.
$$
We prove that throughout either shifted face $a=-2$ or $u=-2$,
$$
         |U|+|\nabla U|
             \le C_{\mathcal O,l}\, T \exp(C_l\Phi_l(R)).          \tag{D11}
$$
The coefficients in the exponent will not depend on any new group. For zero data use the limiting inequalities or analytic uniqueness.

On a fixed annulus $2<R<15$, $|U^\kappa|\le C_{\mathcal O}(d+B_1)$ by (D10), (H5) and local derivative bounds just used; here the new poles are uniformly far and their undifferentiated kernels and derivatives have uniform bounds. In a small fixed ball centered at $(-5,0,0)$ the bound improves to $C d$. Indeed $U^\kappa$ is $D$ applied to $JQ^\kappa$ on the open measured set, and $JQ^\kappa$ has local $L^2$ bound by the measured norm divided by the local minimum weight. One way to pass from this distributional bound to the value uses inversion: for $Y=\xi/R^2$, the function $|Y|^{-1} Q^\kappa(Y/|Y|^2)$ solves Helmholtz locally. $D$ commutes with this transform. Take a smooth radial averaging kernel of small radius supported in the transformed neighborhood to evaluate its $D$ derivative. Divide by the nonzero average of $\sin(\kappa r)/(\kappa r)$ against that kernel (by spherical means, or the radial ODE). Integrate the five angular derivatives by parts; the omitted modes give zero. All constants here are fixed. This method also works on a ball of polynomially small radius at large $R$, with at most polynomial losses from inversion, rescaling, differentiation and the Jacobian.

Carry the improved bound from the small fixed ball to the full sphere $R=10$ by a finite chain in the annulus, using the inversion, harmonic lift and ball inequality of (D3) at fixed radii. This yields $C_{\mathcal O}T$ throughout that sphere for an absolute positive exponent $\sigma$. Orthogonality of homogeneous degrees in (D8), commutation with $D$ and $|S_n(\kappa/10)|\ge1/2$ (by H3) imply
$$
          |U_n(\xi)|\le C_{\mathcal O} T (R/5)^n,                 \tag{D12}
$$
by the spherical harmonic $L^2$ to supremum bound $\sqrt{(2n+1)/(4\pi)}$ and homogeneity. In particular the region through $R=3$ is controlled directly for the harmonic representative.

Fix now a target $\xi$ with $-9/4\le a\le-7/4$, $R\ge3$, and consider $X=y\xi/R$, $2\le y\le R$. Then $X_a\le-7/(2R)$. On a ball of radius $1/(4R)$ about $X$, both transverse radius and $-\cos\phi$ are bounded below by $c/R$: the ratio at the center is at least $7/(4R)$, and at all points one may divide the lower bound $7y/(4R)-1/(4R)$ by $y+1/(4R)$. The radial variable is bounded above by $R+1$ and bounded away from one. The preceding negative norm argument now gives
$$
            |U^\kappa(X)|\le C_l d \exp(C_l\Phi_l(R)).
$$
Indeed a ball of radius $c/R^3$ in the inverted variable suffices, and the polynomial losses and $e^{C\sqrt R}$ from the angular weights fit this bound.

In (D9) on this segment, put $S=\sup_{2\le y\le R}|U(y\xi/R)|$. The finite sum with $n<j$ multiplied by $y^{-2j}$ costs at most $C_{\mathcal O}T$ by (D12). When $vy<2$, the subtracted remainder is at most $C_{\mathcal O}T(vy)^j$ by (D12); when $vy\ge2$, it is at most $S+C_{\mathcal O}T(vy)^j$. Integrating with the indicated kernel times $y^{-2j}$ thus costs at most $C(C_{\mathcal O} T+S)$ because $y^{-2j}(vy)^j\le v^j$ and $y^{-2j}\le v^j$ in the second range. Consequently
$$
       S\le C_l d e^{C_l\Phi_l(R)}
              +C\kappa^2 (C_{\mathcal O}T+S).
$$
Reduce the absolute upper bound on $\kappa$ once to absorb the last term in $S$, independently of $\mathcal O$ and $l$. Use $d\le T$. This proves the value estimate in a neighborhood of the face, and the harmonic interior gradient bound gives (D11). Exchange gives the other face since $DQ$ is symmetric.

## 4. Pairing and actual distance

Let $W_*$ be any harmonic test on a neighborhood of the closed shifted wedge $a,u\ge-2$ with it and its first derivatives bounded by $C e^{-c\Phi_{\mu+1}(R)}$ for some $\mu+1<l$. We use tests with all fixed derivatives also rapidly decreasing and interior decay $C e^{-c\Phi_\mu(R)}$ along the rays, as in (Y3). Green's formula against $U=DQ$ gives
$$
 \begin{split}
   \left|\sum_i b_i q_i(W_*)\right|
       &\le C_{\mathcal O,l} T\,\mathcal L_l(W_*),\\
   \mathcal L_l(W_*)&=\int_{\partial\{a,u>-2\}}
          (|W_*|+|\nabla W_*|)e^{C_l\Phi_l(R)}\,dS,\\
   q_i(W_*)&=\rho_i^3\left[F(\rho_i,e_i)
                +\int_0^1 L_{\rho_i}(v)v^{-3}F(\rho_i/v,e_i)\,dv\right],
       \qquad F(\rho,e)=(\partial_x D W_*)(\rho e).
 \end{split}                                                       \tag{D13}
$$
Indeed $\Delta K^0_i=4\pi\rho_i^3\partial_x\delta_{\rho_i e_i}$ in distributions. $D$ commutes with $\Delta$ and is skew for Lebesgue integration, so the source contribution for $D K_i^0$ is $4\pi\rho_i^3\partial_x DW_*(\rho_i e_i)$. One may cut off near the point to apply this distributional identity and integrate the smooth remainder by parts on the faces. The polynomial contributes zero and there is no term at infinity by rapid decay. Apply this argument separately to each kernel before averaging over $v$. On either face the distance to any pole on these rays is at least $c(R+\rho_i/v)$, since the corresponding coordinate is $-2$ and the ray component is uniformly positive. Thus the boundary integrals against the differentiated kernels are absolutely integrable in $v$, by polynomial bounds in $R$ uniform in $\rho_i/v$ and $L_{\rho_i}(v)=O(v^{3/2})$. The source integral converges by interior decay. This proves (D13) with (D11) and avoids treating a singular ray as a classical solution across its support.

Suppose now that the full matrix of $q_i$ on as many tests as points is invertible and that
$$
   \sum_{i\in\mathcal B}|b_i|\le e^{C\Phi_\mu(\rho)}\,
                   C_{\mathcal O,l} T                            \tag{D14}
$$
follows from (D13) with those tests, where the new points have radii comparable to $\rho$. Then
$$
           \sum_{i\in\mathcal B}|b_i|
                         \le e^{C'\Phi_\mu(\rho)}\,d               \tag{D15}
$$
for sufficiently large $\rho$ (all old data already fixed). Indeed if $B_1>d$, divide by $B_1^{1-\sigma}$ and use $\sigma>0$. The case $B_1\le d$ needs no estimate. This explains why the fractional annulus exponent is affordable.

For arbitrary real new row data $y_i$, define a linear functional on the measured projected span by assigning $\sum_{\mathcal B} b_i y_i$ to $JQ^\kappa$. This is unambiguous by (D15), and bounded by $e^{C'\Phi_\mu(\rho)}\max|y_i|$ times its measured norm. Riesz on the closure gives a density $f_1$ in (D1) of norm
$$
               \|f_1\|_{[l]}\le
                 e^{C'\Phi_\mu(\rho)}\max_{i\in\mathcal B}|y_i|,   \tag{D16}
$$
linear in the data, annihilating **every** old endpoint and polynomial row, with $\partial_x{\cal V}_{f_1}(e_i/\rho_i)=y_i$ for each new endpoint. Thus the incremental inverse cost is a distance bound in the presence of all the previous conditions. It is measured in the auxiliary control norm in (D1). The passage to real wall changes is through the full nonlinear return, not an identification of that norm with a normal speed norm.
