# Infinite physical correction by weighted Kelvin moments

The actual wave is $e^{iz}$, $K=1$, $\eta=1$. At $P=(0,0,b)$ use orthonormal coordinates $a=(t-x)/\sqrt2$, $Y=(u,s)=((t+x)/\sqrt2,y)$, $t=z-b$. The wall will agree to infinite order with $a=0$ at this one point. No planar open piece will be frozen. Fix $\lambda>1$ and put
$$
 \Phi(R)=\int_0^R\frac{dv}{[\log(e+v)]^\lambda}.
$$
It is increasing, concave, subadditive and comparable to $R/\log^\lambda(e+R)$ by splitting at $\sqrt R$. Our target for the wall in these coordinates is
$$
              |H(Y)|\le C\exp[-c\Phi(1/|Y|)].                     \tag{K0}
$$
Constants may depend on $\lambda$. The estimates below are uniform over degrees and numbers of tests. They concern actual displaced walls and the true exterior radiation problem.

## 1. A polynomial space with uniform estimates

Fix an even integer $B\ge8$. For $\xi=(\xi_1,\xi_2)\in\mathbb R^2$, $R=|\xi|$, use
$$
 \Psi(R)=\Phi(\sqrt{1+R^2}),\qquad
 W^2=\xi_1^4 R^{B-3}e^{-2\Psi(R)},\qquad
 \|p\|_{\mathcal H}=\|Wp\|_{L^2(\mathbb R^2)} .
$$
In this section $p$ denotes a real polynomial. Take the real Hilbert completion. Write $v=(1+R)^{(B-3)/2}(1+|\xi_1|)^2e^{-\Psi(R)}$. We have
$$
 \|p\|_{\mathcal H}\asymp\|p\|_+:=\|vp\|_2,\qquad
 |p(\xi+i\theta)|\le C_M v(\xi)^{-1}\|p\|_{\mathcal H},
                        \quad |\theta|\le M .                    \tag{K1}
$$
Every element is represented by an entire function, and each fixed derivative satisfies such an inequality as well.

Take $1<\lambda'<\lambda$. On the frequency line take the infinite convolution of normalized interval indicators centered at zero with half lengths $a_n=c/(n\log^{\lambda'}(e+n))$, $n\ge1$. This probability measure exists by taking independent summands and using the summable absolute bound. Convolve it with the indicator of a sufficiently large centered interval so the result equals one near zero. For Fourier phase $-iy\xi$ its inverse transform is an entire sinc product times a constant. Each factor on complex argument $z$ is bounded by $e^{a_n|\Im z|}\min(1,(a_n|z|)^{-1})$ by the integral and sine formulas. At least $c_1|z|/\log^{\lambda'}(e+|z|)$ initial factors have $a_n|z|\ge2$ at large radius. Thus on bounded horizontal strips the transform is bounded by $C_M\exp[-c_2 |z|/\log^{\lambda'}(e+|z|)]$, and the cutoff is smooth by inversion. Use a product for two coordinates and call the resulting inverse transform $K_0$, with normalization $\int K_0=1$. Since the cutoff equals one near zero, all nonconstant monomial moments vanish. Hence $p=K_0*p$ for every polynomial, also by continuation in the complex arguments.

The ratio of $v$ at points a distance $s$ apart in either order is bounded by $C(1+s)^{(B+1)/2}e^{\Phi(s)}$, using subadditivity and the 1-Lipschitz inner radius in $\Psi$. This cost is absorbed by the faster kernel decay. Weighted Cauchy–Schwarz gives the pointwise bound of (K1) with $\|p\|_+$ initially. On the real plane the convolution gives $v|p|\le K_1*(v|p|)$ for a fixed nonnegative bounded rapidly decreasing kernel. By Cauchy–Schwarz with this kernel and integration, the mass of $v^2 |p|^2$ on the strip $|\xi_1|<\delta$ is at most $C\delta\|p\|_+^2$, since every translate of the strip has $K_1$ mass at most $C'\delta$. Outside that strip $v\le C_\delta W$. Taking a fixed small $\delta$ proves the norm equivalence, the reverse direction being immediate. Passage to the completion and differentiation follow by local normal convergence and Cauchy estimates. The entire representative agrees with the weighted $L^2$ limit almost everywhere and thus identifies the element. In particular the homogeneous pieces $p_j$ of a unit vector satisfy $\sup_{|\xi|\le 1}|p_j(\xi)|\le C_A A^{-j}$ on the complex unit ball for each fixed $A>1$.

## 2. The exact singular probes

Let $r$ be a small positive scale. Put $d_X=\sqrt{a^2+|Y|^2}$. For $p_{n-1}$ homogeneous of degree $n-1$, $n\ge1$, take the odd-in-$a$ homogeneous harmonic polynomial of degree $n$ with $\partial_a D_n(0,Y)=p_{n-1}(Y)$:
$$
 D_n(a,Y)=\sum_{j\ge0}\frac{(-1)^j a^{2j+1}\Delta_Y^j p_{n-1}(Y)}{(2j+1)!}.
$$
This finite sum gives a bound on the unit sphere by $C^n$ times the coefficient norm of $p_{n-1}$, directly or by Cauchy on a fixed polydisk. Use the real singular solution
$$
 H_{n,r}=r^n d_X^{-2n-1}D_n(a,Y) S_n(d_X),\qquad
 S_n(z)=\sum_{j\ge0}
 \frac{z^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)}.              \tag{K2}
$$
The radial ODE for $d_X^{-n-1}S_n(d_X)$ in degree $n$ gives at order $2j$ the multiplier $-2j(2n+1-2j)$, proving the formula. The absolute majorant is $\exp(|z|^2/2)$ since the odd factors have magnitude at least one. Use $H_{p,r}=\sum H_{n,r}$ for each finite test $p=\sum p_{n-1}$ only. No pole is inserted into the physical wave.

On $a=0$ use $\xi=rY/|Y|^2$, $R=r/|Y|$. Then
$$
 H_{p,r}(0,Y)=0,\qquad
 \partial_a H_{p,r}(0,Y)=r^{-2}R^3
          \sum_{k\ge0} p_k(\xi) S_{k+1}(r/R).                    \tag{K3}
$$
On $R\ge r^{1-\beta}$ for fixed $0<\beta<1$ write the sum as $p(\xi)+E_r p(\xi)$. The following is a norm estimate with characteristic functions of this range understood:
$$
              \|E_r p\|_+\le C r^{2\beta}\|p\|_{\mathcal H}.        \tag{K4}
$$
Indeed assume unit norm. For $R\le2$ use (K1), the bounds on the homogeneous pieces, and the absolutely convergent (K2) to get $C(r/R)^2$. For $R\ge2$ fix $j\ge1$ in (K2), put $k=n-1$, and first sum over $k\ge j$. The reciprocal product of odd factors equals
$$
          \frac{2^{-j}}{(j-1)!}\int_0^1 t^{k+1/2-j}(1-t)^{j-1}\,dt
$$
by integration by parts. Inside the integral use $p(t\xi)-\sum_{k<j}p_k(t\xi)$. For $0\le t\le1/R$ its magnitude is at most $C(tR)^j$ by the coefficient bounds. On $t\ge 1/R$ the removed polynomial sum is at most $C^jR^j t^j$. The separately omitted $k<j$ terms of the original sum have corresponding bound $C^jR^j$ before the radial factor. On $1/R\le t\le1/2$ use $|p(t\xi)|\le C e^{\Psi(R/2)}$ and $t^{-j}\le R^j$. On $1/2\le t\le1$, $v(t\xi)^{-1}\le C v(\xi)^{-1}$, so this part costs at most $C2^j v(\xi)^{-1}$. Multiplication by $(r/R)^{2j}/(2^j j!)$ and summation give
$$
 |E_rp(\xi)|\le C r^2\big(R^{-2}v(\xi)^{-1}+R^{-1}e^{\Psi(R/2)}\big).
$$
The latter term times $v$ is square integrable at infinity since $\Psi(R)-\Psi(R/2)\ge c R/\log^\lambda(e+R)$. This proves (K4).

The argument for $R\ge2$ remains valid with extra constants to the power $j$ for complex arguments at distance $\le c_0$ from real $\xi$, by (K1), using the bilinear square for the radial denominator. At smaller $R$ one uses neighborhoods of size $c_0 R$ and $r/R\le2r^\beta$, with harmless fixed enlargements of the range. For $0<|Y|\le r^\beta$ put
$$
 \delta_Y=c_0 r/[R(1+R)],\qquad V(\xi)=v(\xi)^{-1}.
$$
On a complex tangential ball about $Y$ of radius a fixed multiple of $\delta_Y$, (K3) is bounded by $C r^{-2}R^3 V(\xi)$ for unit norm. The inversion varies by $O(\min(R,1))$ there. By oddness and the Helmholtz equation the coefficient of $a^{2j+1}$ in the series in $a$ is $(-1)^j(\Delta_Y+1)^j\partial_a H_{p,r}(0,Y)/(2j+1)!$. Cauchy estimates on a smaller tangential disk give, reducing $c_0$ once, for $|a|\le\delta_Y$,
$$
 |H_{p,r}(a,Y)-a\partial_a H_{p,r}(0,Y)|
       \le C r^{-2}R^3 V(\xi)|a|^2/\delta_Y.                       \tag{K5}
$$
The derivative of the difference in $a$ costs at most $C r^{-2}R^3 V(\xi)|a|/\delta_Y$. This series agrees with the actual finite test by analytic uniqueness. On any real shell $s_0\le d_X\le2s_0$ with $s_0$ small and $r/s_0$ small, (K2) gives
$$
 \|H_{p,r}\|_\infty+s_0\|\nabla H_{p,r}\|_\infty\le C r/s_0^2.      \tag{K6}
$$
Indeed use the coefficient bounds and differentiate by Cauchy on fixed relative balls avoiding the complex null cone. If $p$ has zero terms below degree $d$ the same bound has the extra factor $(Cr/s_0)^d$ for fixed $d$.

## 3. Which actual physical rows?

Suppose a wall graph is flat at zero. Every jet of a real total there is formally odd in $a$ by the zero trace and equation. Each finite jet resolves into regular spherical solutions with harmonic leading polynomials odd in $a$, truncated at the desired order. To see this, subtract the regular solution of the lowest harmonic degree repeatedly. The first nonzero term of each difference is harmonic and the radial Frobenius series with leading power $d_X^n$ has no resonance at higher even increments. Define
$$
 \mathcal B_{p,r}(U)=\lim_{\epsilon\downarrow0}
 \int_{|X-P|=\epsilon,\ X\in G_A}
 (H_{p,r}\partial_R\Re U-\Re U\,\partial_R H_{p,r})\,dS ,
$$
where $\partial_R$ points away from $P$. In computing the limit one may replace the domain of integration by the tangent hemisphere and the solution by a sufficiently long Taylor polynomial, since the test has only a finite pole and the wall is flat. Harmonics of different orders are orthogonal on the hemisphere by odd extension. The contribution at degree $n$ is $r^n(2n+1)$ times the hemisphere inner product of $D_n$ and the leading polynomial of the degree-$n$ regular solution, by the radial Wronskian.

At each $n$ allow $p_{n-1}$ to range over normal derivatives of all the corresponding odd harmonics orthogonal to the subspace invariant under interchange of $a,u$. The normal derivative map is an isomorphism by the harmonic formula. At $n=1,2$ include the **entire** space to retain the real leading term $au$. Our target is
$$
             \mathcal B_{p,r}(U_A)=\mathcal B_{p,r}(U_{\rm lead})   \tag{K7}
$$
for all such test polynomials. Here the right side evaluates the regular solution of degree two with leading polynomial $au$. It only specifies the first two homogeneous degrees and gives zero in all tested higher rows. No compatible higher harmonic coefficient is prescribed. The equations imply symmetry of the real field jet under $M$ and therefore exactly the desired real parity rows with the low normalization. Let $\mathcal P$ be the closed subspace of $\mathcal H$ generated by these tests. It contains all real polynomials of degree at most one, denoted by $\mathcal P_0$. Write $\mathcal P=\mathcal P_0\oplus\mathcal P_1$ orthogonally for the weighted inner product, not by degree.

## 4. Finite regular family and geometric coordinates

Use the central material of receiver.md with the three spectral controls **prior to the plates**. Its parametrization on the sphere with coordinates $(v,w,z_0)$ equals $b(v,w,z_0)/(1-v)$ near the seam $v=0$. We now change its circle to a smooth seam tangent to a line to all orders at just the marked point. Its first-order coordinates at the north pole are $Y^\circ=(\sqrt2 b v,bw)$. For a small $\tau>0$ put $d(z_0)=e^{-\tau/(1-z_0)}$, $f(1)=1$, $f'=d$, and take
$$
 A_*=\sqrt{z_0^2+w^2d^2+v^2d},\qquad
 X_*=b\big(v,\ w+v w d/A_*,\ f(z_0)+v z_0/A_*\big).               \tag{K8}
$$
Extend $d$ by zero at one. These functions are smooth on the sphere and analytic off its north pole. At $v=0$ the planar curve $(w,f(z_0))$ has nonzero tangent $(z_0,-w d)$, and its in-plane transverse velocity under $\partial_v$ before scaling by $b$ is the perpendicular unit vector $(w d,z_0)/A_*$. The $x$ velocity before scaling is one. This proves orthogonality of the mirror crossing. Near the north pole $X_*$ differs from the affine parametrization $P+(0,Y^\circ)$ in the $(a,Y)$ frame by terms bounded with every fixed number of derivatives by $C_j e^{-c_j/|Y^\circ|^2}$.

In a small collar $|v|<\epsilon$ interpolate from the old surface to $X_*$ by a smooth cutoff equal to one on its middle half. At $\tau=0$ use $d=1$, $f(z_0)=z_0$; this interpolation costs $O(\epsilon)$ in $C^1$ by first-order agreement on the seam. For $\tau\downarrow0$ one has $C^1$ convergence on the fixed collar. Indeed with $\rho_0=\sqrt{v^2+w^2}$ near the pole, $d,\rho_0\nabla d$ are bounded uniformly, and derivatives of $vwd,w^2d^2+v^2d$ cost $O(\rho_0)$ there, as does $\nabla f(z_0)$. Elsewhere convergence is smooth. The perturbed central pair is therefore still embedded and ordered, with connected common exterior and connected room by transverse stability. For precision, one may identify the two nearby domains by near-identity maps: in a collar of the rim take the two original defining heights and the angular coordinate along the rim as coordinates. Sending those heights to the corresponding new ones with the same angular coordinate identifies both sheets by a $C^1$-small map by the inverse function theorem and $C^1$ proximity of the graph defining functions. Off a smaller collar the faces are separated. Extend the correspondence there by a single graph map, interpolating its tangential reparametrization and normal coordinate displacement with the collar map in flattened boundary coordinates. The resulting $C^1$-small change suffices for the pulled-back energy forms and the original three parameter derivatives supported away from the collar. Thus the double level and controls persist by finite recalibration. The tangent at $P$ is unchanged, and the rays have a common cone. Fix $D$ for a new schedule in that chart.

Use the finite illumination and positive-width construction with this receiver. Choose a large fixed integer $m$ for the height exponent below and then $d_0\ge3m+20$. Initially prescribe the real pressure through degree $d_0$ so that the field satisfies (K7) through $n=d_0+1$ by the ordinary flat Cauchy recurrence. Compatible entries through that finite order can be chosen arbitrarily. As auxiliary targets take the three imaginary pressure entries of (R1), the spectral defect matrix and any fixed finite prefix of minus readings as independently variable over a small closed ball about their desired values, with zero target meaning imaginary pressure value zero and first term $u$, complete double level at one and zero prefix readings. Keep the independent reflected wall test with modulus above $1/2$ by a strict margin. The initial real pressure leading term is always $u$. No new plate is needed during the infinite correction.

Here the smooth finite family agrees with $X_*$ in a collar of the seam in the transported sphere coordinates. Approximate its difference from $X_*$ divided by $v^2d(z_0)$, extended by zero in that collar, by finite spherical polynomials with smooth control coefficients. Multiply back and add $X_*$. After arbitrary finite smooth accuracy including first parameter derivatives, recalibrate all the finite rows at this regular perturbation. Denote the result by $X_0$. It is analytic except possibly at $P$, with the same seam and right angle. The local difference from the affine chart has Gaussian flat bounds with each fixed number of derivatives.

For a real displacement parameter $p\in\mathcal P$ in the unit ball put
$$
 \xi^\circ=\frac{rY^\circ}{|Y^\circ|^2+d(z_0)},\qquad
 \mathcal D_p(\xi)=\xi_1^3 R^B e^{-2\Psi(R)}p(\xi),\qquad
 X_p=X_0+r^m\mathcal D_p(\xi^\circ)e_a.                           \tag{K9}
$$
Use zero displacement at the pole. This formula is analytic everywhere else, including the south pole where $d>0$. In particular $B$ is even and $\Psi$ uses the smoothed radius. It is flat at the north pole, and the cube keeps the seam and its first jet fixed. There is no requirement of a frozen open flat patch.

Here and below the fixed integer $m$ is chosen greater than $J+10$ where $J$ is a fixed finite differentiation order sufficient for the following local Lipschitz bound on the actual total $U_p$ pulled back to the reference exterior (bounded part) and pressure $q_p$ pulled back to the surface:
$$
 \|\Delta U\|_{C^3}+\|\Delta q\|_{C^2}
       \le C r^{m-J}\|p-p'\|_{\mathcal H}.
$$
Here $\Delta$ denotes a difference of two parameter values. Such a fixed $J$ is sufficient by the variational and boundary estimates in edge-exact.md, using collars of fixed width and smooth fixed-order norms. It is chosen before $m$ and does not depend on the finite Taylor order. To check the geometric size, near the pole $|\partial^j\xi^\circ|\le C_j r|Y^\circ|^{-1-j}$. At large $R$ any fixed polynomial losses in differentiating $\mathcal D$ are absorbed by the remaining exponential after (K1), and at small $R$ it has a zero of order at least $B+3$. Thus the physical $C^j$ displacement norm is at most $C_j r^{m-j}$, and away from the pole it is at most $C_j r^{m+B+3}$. The physical surface $L^1$ norm is at most $C r^{m+2}$ by rescaling $Y^\circ/r$ and integrating the tail of power $-(B+3)$. The same estimates for differences carry a factor $\|p-p'\|_{\mathcal H}$. Hence (K0) holds for each fixed $r$, with the actual tangential projection independent of $p$, since $\Phi(cR)\ge\min(c,1)\Phi(R)$ for fixed $c>0$. All these estimates apply uniformly on the finite parameter box. Embedding, topology, visibility, positive volume margin, the isolated spectral chart and the strict reflected wall test persist for small $r$.

## 5. Normalized physical moment map

For finite test polynomials $q$ from §3 set
$$
 \langle q,\mathcal T_r(p)\rangle=
       -r^{-m-1}\big[\mathcal B_{q,r}(U_p)-
                          \mathcal B_{q,r}(U_{\rm lead})\big].      \tag{K10}
$$
We prove three estimates, with all $o(1)$ uniform as $r\downarrow0$ on the finite parameter box:

* $\mathcal T_r(0)$ has norm $o(1)$ on $\mathcal P$.
* Restricted to $\mathcal P_0$ tests, the map $\mathcal T_r(p)-( \,\cdot\,,p)_{\mathcal H}$ has Lipschitz constant $o(1)$ on the full unit ball.
* On the subset satisfying exactly the three $\mathcal P_0$ equations this last estimate holds for all tests with the full dual norm. We will not need any bound in that norm for off-constraint inputs.

Take $S=r^\beta$ with small fixed $\beta>0$ and a smooth radial cutoff $\chi$ about $P$ equal to one up to $S/2$ and zero beyond $S$, with order-$j$ derivative cost $C_j S^{-j}$. On the fluid minus a vanishing ball, the divergence theorem, zero wall data and the inward radial normal to the hole give
$$
 \mathcal B_{q,r}(U_p)=
   -\int_{\partial A_p}\chi H_{q,r}\Re q_p\,dS_X
   -\int_{G_{A_p}}\nabla\chi\cdot
       (H_{q,r}\nabla\Re U_p-\Re U_p\nabla H_{q,r})\,dX .           \tag{K11}
$$
For each finite test the first integral is convergent by flatness. On the physical wall the fluid outward normal is minus the material normal. Indeed the integral of the divergence of $\chi(H\nabla\Re U-\Re U\nabla H)$ over this domain equals the shell integral without the minus sign, while its boundary integral is minus the wall integral minus $\mathcal B$.

The change in the second integral between inputs $p,p'$ is bounded by
$$
 C r^{m+2}S^{-C_1}\|q\|_{\mathcal H}\|p-p'\|_{\mathcal H}.          \tag{K12}
$$
Indeed on the straight segment of parameters split the geometric velocity by a smooth cutoff supported below $S/4$ and one up to $S/8$. Suppress the parameter distance. The complementary velocity is $O_j(r^{m+B+3} S^{-C'_j})$ in each required fixed norm since $\xi^\circ=O(r/S)$ there, with the same type of estimate on extending by collar maps of thickness a small constant times $S$. Its contribution follows from fixed-order pullback estimates. The inner motion has surface $L^1$ norm $O(r^{m+2})$ and its extension can vanish near the cutoff shell. Its effect on the shell field in $C^1$ is at most $C r^{m+2}S^{-C_2}$ by the shape derivative with Green kernel at separation at least $S/4$. In detail, the boundary datum is minus the normal velocity times the pressure. The normal derivative in the source of the Dirichlet Green kernel, with at most one observation derivative, costs at most a fixed power of $1/S$ there by the separated estimates of edge-exact.md. These estimates require only fixed smooth bounds, also up to the wall in the observation variable. Differentiation of the pulled-back integral, (K6) with its fixed-order differentiated form on the shell and integration along the segment give (K12).

At $p=0$ the first integral in (K11) is smaller than every power of $r$ for unit tests: (K3)–(K5) give this by the Gaussian bound on the height on $|Y|\le S$, absorbing powers and $e^{\Psi(r/|Y|)}$. For the full defect split $q$ into homogeneous pieces through degree $d_0$ and the tail. The projection is bounded by (K1) for fixed $d_0$, and the low defect is exactly zero by finite calibration. The tail has zero target and contributes to the shell at most $C r S^{-C_4}(Cr/S)^{d_0+1}$ by (K6). Take $\beta$ sufficiently small for both this bound and (K12) to become $o(1)$ after division by $r^{m+1}$, using $d_0\ge3m+20$.

Evaluate the first integral in coordinates $Y=Y^\circ+E_T(Y^\circ)$, independent of $p$, with height
$$
 a_p(Y)=E_a(Y)+r^m\mathcal D_p(\xi^\circ(Y)).
$$
Here all $E$ terms are Gaussian flat. On $0<|Y|\le S$ replacing $\xi^\circ$ in the height by $\xi=rY/|Y|^2$ costs smaller than any power of $r$ after integration, also for Lipschitz differences. Indeed the coordinate difference is bounded by a polynomial in $r^{-1},|Y|^{-1}$ times $e^{-c/|Y|^2}$, and the same is true of its effect on the displacement by (K1) with enlarged polynomial and decreased $c$. The derivative in the parameter has the same bound for this error. One can thus use (K5) with $|a_p|<\delta_Y/2$ by the estimates on the height. For clarity the pressure, area and cutoff are still evaluated on the actual wall. The error in replacing $H_{q,r}$ by its linear term in $a$ for unit $p,q$, normalized as in (K10), is bounded by
$$
 C r^{m-2}\int_{\mathbb R^2}(1+R)|\xi_1|^6R^{2B}
        e^{-4\Psi(R)}V(\xi)^3\,d\xi
$$
plus smaller than any power. Use (K5), $dY=r^2 R^{-4}d\xi$ and $|\mathcal D_p|\le C|\xi_1|^3 R^B e^{-2\Psi}V$. The integral is finite. The derivative estimate in (K5) gives the same Lipschitz bound, since the other factors are bounded and Lipschitz with bounded constant, including $\chi$ by $O(r^m/S)$ for its differences.

Write $Q_p(Y)=\Re q_p(Y)\sqrt{1+|\nabla a_p(Y)|^2}$. Thus up to errors with Lipschitz constant $o(1)$ the change from zero parameter in (K10) is
$$
 \int_{R\ge r/S}\chi(a_p(Y),Y)\,\xi_1^3R^{B-1}e^{-2\Psi(R)}
       p(\xi)[q(\xi)+E_r q(\xi)]\,\frac{Q_p(Y)}r\,d\xi .            \tag{K13}
$$

On the exact low constraint, $Q_p=Y_1+O(|Y|^2)$ and $|Q_p-Q_{p'}|\le C r^{m-J}|Y|^2\|p-p'\|_{\mathcal H}$ by $C^2$ Taylor expansion. Replace $Q_p/r$ by $\xi_1/R^2$ with Lipschitz cost $O(r)$, using
$$
 r|\xi_1|^3 R^{B-3}e^{-2\Psi}\le C r v^2
$$
and Cauchy–Schwarz with (K1),(K4). Replace $\chi$ by one and fill the missing domain in the main term, using (K1) on $R\le3r/S$ and the Lipschitz bound for $\chi$. Drop $E_r q$ at cost $O(r^{2\beta})$ by (K4). This leaves exactly $\int W^2 p q$. When testing just by $q\in\mathcal P_0$, allow general $p$ and use instead $Q_p-Y_1=O(|Y|^2)+O(r^{m-J}\|p\|_{\mathcal H})$, separating $Q_0-Y_1$ and $Q_p-Q_0$ with the latter Lipschitz. This costs an extra $O(r^{m-J-1})$ since $q+E_r q$ now grows at most linearly on the range and (K1) for $p$ leaves exponential decay. No unbounded multiplier on the high test space was used. This proves all three estimates, extending bounded functionals from the finite tests by density.

## 6. Solving the nonlinear system

Use Riesz identification. For $p_1\in\mathcal P_1$ with norm at most $1/3$ solve the low equations in the closed ball of radius $1/3$ of $\mathcal P_0$. Subtract the low output at $p_0+p_1$ from $p_0$. By the low estimate this is a contraction into the ball, since the linear part of the output is $p_0$ by orthogonality and the initial low error is zero. Thus $p_0(0)=0$ and $p_0(p_1)$ has Lipschitz constant $o(1)$ by subtraction of the fixed point equations. On this precise chart subtract the high output from $p_1$. The high estimate and the norm $o(1)$ at zero make this again a contraction into the ball. Its fixed point solves (K7) simultaneously for every degree.

The result depends continuously in norm on the initial auxiliary parameters. For fixed $p_1$ the low solution is continuous by uniform contraction and ordinary finite-jet continuity. On this low graph use (K13) and retain the cancellation $Q_p-Y_1=O(|Y|^2)$, continuous with that weight by $C^2$ continuity. Together with (K1)–(K4) this gives dual norm continuity for the main term. The Gaussian and (K5) remainder estimates have uniformly integrable majorants with tails tending to zero uniformly over unit tests. On compact punctured annuli the tests and their needed derivatives are uniformly bounded by (K3)–(K5) and Cauchy estimates. On the cutoff shell use (K6) for fixed $r$, and at the initial parameter $p=0$ use the same finite low subtraction. Thus the full high output on this graph is continuous in norm. The uniform contraction gives the asserted continuous dependence.

Finally fix $r$ sufficiently small. On the auxiliary ball the actual spectral matrix, prefix and imaginary pressure targets change by a continuous error of size less than half its radius by the uniform small physical displacement. Brouwer applied to the negative error gives a simultaneous zero. The resulting one finite material satisfies the real rows (9), true pressure with first jet $(1+i)u$, the full isolated double level, the chosen finite prefix and (K0). The independent reflected test still has modulus above $1/2$. Thus these exact equations do not give (1).

## 7. The endpoint on this formal class

There is a direct failure at $\lambda=1$ in (K0) on these geometries. More generally suppose that a legal wall is tangent to $a=0$ to infinite order at $P$, with fluid on the $a>0$ side, and
$$
 |H(Y)|\le C\exp[-c/(|Y|\log(e+|Y|^{-1}))].                         \tag{K14}
$$
Suppose the real total has zero jet on the inward-to-fluid normal ray, meaning that its restriction to this ray has zero Taylor series at the foot. Then the actual real total is identically zero on the initial open normal interval. This suffices for a contradiction if that ray runs to infinity in the fluid and the real part of the prescribed plane does not tend to zero along it. For the present family the direction is $e_a=(-e_x+e_z)/\sqrt2$. Before modifying the radial receiver it is free since the radius on $x<0$ is less than $b$ and the ray has radius greater than $b$ off the foot. The strict local slope, compact clearance on every fixed intermediate interval and absence of added material in $x<0$ away from the receiver preserve this property for all sufficiently small changes above. There is no issue at infinity since the bodies stay bounded. The jet vanishing follows already from (9): the real field is zero formally on the plane $a=0$ and is invariant under swapping $a,u$ to all orders, hence vanishes formally on $u=0$. The incident real part is $\cos(b+t/\sqrt2)$ along the ray at distance $t$, so decay there is impossible.

Here is a proof of the assertion, with the logarithmic endpoint included. Use the real Helmholtz solution $V=\Re U_A$ in the fluid, extended by zero. Near $P$ the distributional source $(\Delta+1)V$ is the real pressure times surface area. Subtract the reflection of this zero extension in the plane $a=0$. Along the positive normal the resulting difference equals $V$ near zero. In a smaller ball it is a real analytic homogeneous Helmholtz term plus a difference of free potentials (up to sign) with the same bounded density and source points $(H(Y),Y)$ and $(-H(Y),Y)$ over a small disk. Indeed use the real fundamental solution $\cos|X|/(4\pi|X|)$ on the disk and subtract off the sources there. The remaining distribution solves the homogeneous equation locally, hence is analytic. The density includes the smooth graph Jacobian. No linearization of the displaced sources has been made.

Along the complex normal $t=1/(D_1+w)$, $\Re w>0$, with $D_1$ sufficiently large, the potentials have a holomorphic branch. To see this put $s=|Y|$, write the source's first coordinate as $a'$ between the two heights and consider
$$
       Q=(t-a')^2+s^2=(t-a'-is)(t-a'+is).
$$
If $s\le 2|t|$, then $|a'|\le C_1s^2$ and $\Re t>D_1|t|^2$ give $\Re(t-a')\ge c_1|t|^2$. Each factor has modulus at least $c_1|t|^2$. If $s>2|t|$, then $|\Im t|<s/2$ and each factor has modulus at least $s/2$. In both cases $Q$ avoids the cut $(-\infty,0]$. These bounds control the kernel and its first $a'$ derivative by $C |t|^{-M}$ for a fixed $M$ on shrinking the disk. Thus the difference of kernels is bounded by $C|H(Y)|\,|t|^{-M}$.

For each $s>0$ the Taylor coefficients in $t$ of that difference at zero obey
$C |H(Y)| s^{-M}(C_2/s)^j$
by Cauchy on $|t|=s/3$ (increase $M$ if necessary). After truncation just before degree $k$, the remainder on the curved half-plane above has bound
$$
     C |H(Y)|\, |t|^{-M} s^{-M}
             (C_3 |t|/s)^k,\qquad k\ge1 .
$$
For $|t|<s/6$ this is geometric summation, and elsewhere it follows by the direct bound and summing the finite Taylor terms with $C_3$ enlarged. All coefficients are integrable by (K14). For a fixed $k$ one can truncate an additional $M+2$ terms to identify the integrated coefficients uniquely with the one-sided expansion on the real line. The analytic remainder from the local representation has an ordinary geometric Taylor bound. Thus if the full ray jet vanishes, integrating the remainder gives
$$
 |V_{\rm ray}(t)|\le C^{k+1}|t|^{k-M}
                        [k\log(e+k)]^k.                         \tag{K15}
$$
For the estimate, set $x=1/s$, $y=x/\log(e+x)$ so $x\le C y\log(e+y)$ for large $x$. The supremum of $x^{k+M}e^{-c y}$ is bounded by $C^{k+1}[k\log(e+k)]^k$. Indeed for $y\le k$ use the bound at $k$ without the exponential, and for $y=k t'$, $t'\ge1$, use $\log(e+k t')\le t'\log(e+k)$ and boundedness of $(t')^{2(1+M)}e^{-ct'}$. Fixed polynomial factors in $k$ are absorbed in $C^k$.

Optimizing (K15) with $k=\lfloor c_2/(|t|\log(1/|t|))\rfloor$ for small $c_2$ gives
$$
             |V_{\rm ray}(t)|\le C'\exp[-c'/(|t|\log(1/|t|))].
$$
The composed function is bounded holomorphic in the right half-plane. A nonzero such function cannot satisfy this bound there. For example map the unit disk by $w=w_0(1+z)/(1-z)$ for a positive point $w_0$ with nonzero value. Jensen's inequality bounds the mean of the negative logarithm of its modulus (after normalizing to unit supremum) on concentric circles. On arcs as the radius tends to one the displayed lower bounds on that negative logarithm have limit at least $c''/(|\theta|\log(1/|\theta|))$ near $\theta=0$, whose integral diverges. Fatou gives a contradiction. This proves the ray assertion. It gives a sharp logarithmic divide for the specified one-point interpolation problem with planar jet and unobstructed normal, **not** for arbitrary formal walls at a transverse intersection.
