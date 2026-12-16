# N75. Positive jet energies and a signed wall flux for arbitrary housing size

All derivatives in this note are physical three-dimensional derivatives. With an axial field, integrating over the actual meridian uses $2\pi\rho\,d\rho\,dz$, and a wall uses $2\pi\rho\,ds$. The auxiliary frequency below is used on quadratic expressions only.

Let $\mathcal L=1+\Delta/(2k^2)$ and $P_j$ be the Legendre polynomial with $P_j(1)=1$. For any smooth local solution of $(\Delta+k^2)u=0$, set
\[
   N_j(u)=P_j(\mathcal L)|u|^2 .
\]
Every $N_j$ is pointwise a sum of absolute squares. Choose homogeneous real spherical harmonics $Y_{jl}$ of degree $j$ orthonormal on the unit sphere. Then
\[
 N_j(u)=\frac{4\pi}{2j+1}\sum_{l=-j}^j |Y_{jl}(\nabla/(ik))u|^2 .
\]
Indeed in the product $u(x)\overline{u(y)}$ restrict to $x=y$ after differentiating. The operator $\mathcal L$ is the mixed symbol $(\nabla_x/(ik))\cdot(\nabla_y/(-ik))$ since each separate Laplacian acts as $-k^2$. Each of the two vector operators has square one there. Use the polynomial addition formula for spherical harmonics, valid modulo the two square relations. This formula follows by rotational invariance of the reproducing kernel, the zonal harmonic equation on the unit sphere and integration of its constant diagonal. Equivalently homogenize each term $t^{j-2l}$ by the $l$th powers of both squared lengths before substituting. In particular $N_1=|\nabla u|^2/k^2$. For a single plane all $N_j$ equal one.

For $m\ge1$, let $\lambda_m$ be the largest root of $P_m$, $\kappa^2=2k^2(1-\lambda_m)$, and define
\[
 B_m(u)=\sum_{0\le j<m}(2j+1) P_j(\lambda_m)N_j(u),
 \qquad C_m=2k^2mP_{m-1}(\lambda_m).
\]
All coefficients are positive by interlacing, and the three-term recurrence telescopes to
\[
       (\Delta+\kappa^2)B_m(u)=C_m N_m(u).
\]
Here $\kappa\to0$. For completeness, in normalized Legendre coordinates the real symmetric matrix of multiplication by $x$ compressed to degrees less than $m$ has characteristic polynomial a scalar multiple of $P_m$ by the same three-term recurrence. The strictly positive subdiagonal gives simple eigenvalues and strict interlacing by the recurrence on a common root. The Rayleigh quotient of $(1+x)^{m-1}$ tends to one, and the largest eigenvalue is less than one.

Take an arbitrary center $c$ and $R_0$ with $B\Subset\{|x-c|<R_0\}$. For every sufficiently large $m$ one has $\kappa R_0<1$. Let $g=\sin(\kappa R)/(\kappa R)$ with $R=|x-c|$. For an exterior field smooth up to a complete wall define
\[
 {\cal J}_{D,m}(u)=\int_{\Gamma_D}
       (B_m(u)\partial_{\nu_D} g-g\partial_{\nu_D} B_m(u))\,dS .
\]
For the actual total at a strict match, including either physical boundary seen from the fluid of $A$,
\[
 {\cal J}_{A,m}(U_A)-{\cal J}_{B,m}(U_B)
     =C_m\int_\Omega gN_m(U_A)>0 .
\]
The same identity holds with $U$ replaced by $s=U-p$. It follows by Green's formula and continuous matching through B. Strictness holds since the $m$th harmonic derivatives cannot vanish identically in an open set. For the total, their limits after demodulation at spatial infinity are the nonzero plane evaluations, by analytic continuation. For $s$ they have nonzero common squared far amplitude by nontransparency and the addition formula.

### Absolute single-wall lower bound for the true scattered field

Write $s=e^{ikR} f_c(\omega)/R+O(R^{-2})$, with $\|f_c\|_2=\|F\|_2/(4\pi)$. For either body in its own exterior the following holds:
\[
 \frac{{\cal J}_{D,m}(s)}{C_m}
 \ \ge\
 \int_{G_D\cap\{R<R_0\}}gN_m(s)
  +\frac{\|f_c\|_2^2}{\kappa}
      \left(\frac\pi2-\int_0^{\kappa R_0}\frac{\sin t}t\,dt\right)>0 .
\]
In fact $\mathcal M(R)=R^2\int_{\mathbb S^2} N_m(s)(c+R\omega)\,d\omega$ is decreasing in the weak sense, with limit $\|f_c\|_2^2$. Each of the finitely many harmonic derivatives is outgoing. For its spherical projections, the radial ODE and outgoing condition select multiples of the spherical outgoing Hankel functions $h_l^{(1)}$. In variable $t=kR$, the normalized squared modulus $D_l=t^2 |h_l^{(1)}(t)|^2$ is a polynomial in $t^{-2}$ with constant term one, by the elementary radial recurrence starting at $h_0^{(1)}=-i e^{it}/t$. The ODE for $th_l^{(1)}$ gives
\[
 D_l'''+4(1-l(l+1)/t^2)D_l'+4l(l+1)D_l/t^3=0.
\]
The successive coefficients obey $d_{j+1}=(2j+1)[l(l+1)-j(j+1)]d_j/(2(j+1))$ and are nonnegative. Use orthogonal projections on each sphere and the differentiated outgoing expansion to obtain the claim. The limit uses $\sum_l 4\pi |Y_{ml}(\omega)|^2/(2m+1)=1$.

At infinity the boundary expression for the scattered field vanishes since $B_m(s)=O(R^{-2})$, $\partial_R B_m(s)=O(R^{-3})$, and $g,g'=O(R^{-1})$. The remaining tail of the volume integral is $\int_{R_0}^\infty g(R)\mathcal M(R)dR$. The primitive from $R_0$ of $g$ is nonnegative: it increases to the first positive half-period, and all later minima occur at $2n\pi/\kappa$ with increasing values. At the first minimum, the omitted oscillatory tail after $2\pi$ is at most $1/\pi$ in absolute value by integration by parts, whereas $\int_0^{\kappa R_0}\sin(t)/t\,dt\le1$. Here $\int_0^\infty\sin(t)/t\,dt=\pi/2$ follows by inserting $e^{-\epsilon t}$, differentiating with respect to frequency and taking the Dirichlet limit. Integration by parts against the decreasing excess over the limiting amplitude proves the bound.

For a smooth mixed incoming and outgoing pair after subtracting just $p$, the radial average at infinity instead satisfies
\[
 \mathcal M(R)=\int_{\mathbb S^2}
  \left(|f_+|^2+|f_-|^2+2(-1)^m\Re(e^{2ikR}f_+\overline{f_-})\right)d\omega +O(1/R).
\]
Its Cesàro limit exceeds the normalized radial flux $k^{-1}\Im\int_{S_R}\bar s\,\partial_R s$ by $2\|f_-\|^2$. This equality of limiting quantities distinguishes exactly the pure case within the smooth-admixture class. No other branch is discarded in the shell positivity test.

### Limit of the comparison

The two wall fluxes are explicit higher-jet expressions. At an actual wall the Dirichlet and conormal data and tangential differentiation of the Helmholtz equation determine their finite jets. In particular the second normal derivative is minus the sum of curvatures times $q$ for the total, not zero. Beyond the lowest degrees neither the value nor the normal derivative of $B_m$ is fixed by the zero trace alone. The single-wall lower bounds and the strict difference on the shell have the same ordering. Neither gives a reverse comparison, and cancellation of the measured far tail between the two walls also cancels the separate advantage of the pure calibration.
