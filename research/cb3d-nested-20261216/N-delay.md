# N97. Angle loss under spatially varying release times

Keep N92's normalization, $z=d\cdot x$. For a nonzero smooth outer density $q$ (absorbing $dS_B$ into it in operator formulas) and a real continuous function $\sigma$ on the outer wall, let $E(t;\sigma,q)$ be the full outgoing pattern in the **actual Dirichlet background of A** of the source
\[
                          e^{i(t-k)\sigma}q
\]
at real auxiliary frequency $t$. The upper kernel convention is $e^{itr}/(4\pi r)$, also for negative $t$. The source at $k$ is unchanged. The projection $\Pi(t)$ is still onto the true scattered pattern from A under $e^{itz}$. Then

* On every nonempty real open interval $E(t;\sigma,q)$ has strictly positive power orthogonal to $\Pi(t)$, in the sense of the integral over the interval. This holds without a Lipschitz bound.
* For $q=\partial_{\nu_B}\phi$ from any shell mode, if $|\sigma(x)-\sigma(y)|\le|x-y|$ on the wall, then
\[
 \int_{\mathbb R}\frac{t^2\|E(t;\sigma,q)\|^2}{16\pi^3(t-k)^2}\,dt
           =2k^2\|\phi\|^2.
\]
For any fixed open interval the fractional loss orthogonal to the plane response **on that interval relative to this whole energy** has a strictly positive lower bound, uniform over all these delays and all nonzero modes in the complete eigenspace. The bound can depend on the geometry, the interval and $k$.

## Energy for arbitrary admissible release times

Extend $\sigma$ to all of space with the same Lipschitz bound, bounded and constant far away. One can prescribe zero outside a sufficiently large ball before using the infimum of the data plus distance. Let $f=e^{-ik\sigma}q$ and in $G_A$ set
\[
 v_s=e^{-is\sigma}(-\Delta_{G_A}-s^2)^{-1} e^{is\sigma} f,\qquad M(s)=s\langle f,v_s\rangle,\qquad \Im s>0,
\]
where the Laplacian uses the zero Dirichlet condition on A. In weak form the conjugated operator is
\[
 -\Delta+sD_\sigma-s^2 m,\quad
 m=1-|\nabla\sigma|^2,\quad
 D_\sigma v=-i\{\nabla\sigma\cdot\nabla v+\operatorname{div}(v\nabla\sigma)\}.
\]
The first-order form is Hermitian, so
\[
       \Im M(s)=(\Im s)\{\|\nabla v_s\|^2+|s|^2\|\sqrt m\,v_s\|^2\}.
\]
Real boundary values have imaginary part $t^2\|E(t;\sigma,q)\|^2/(16\pi^2)$ as in N92. The linear term in the Herglotz representation vanishes even in the null case. Indeed $\Im M(iY)/Y$ is bounded in absolute value by
\[
 \int_{\Gamma_B^2} \frac{|q(x)q(y)|}{4\pi |x-y|}
         e^{-Y(|x-y|-\sigma(x)+\sigma(y))}\,dS_x\,dS_y .
\]
The Dirichlet Yukawa kernel is bounded by its positive free kernel by the maximum principle. The exponential tends to zero for almost every pair. For almost every $y$ there is a tangential differential of $\sigma$. At any equality with $x\ne y$ the differential fixes the tangential projection of the unit chord from $y$ to $x$ by differentiating in $y$ at a minimum of the defect. There are at most two possible directions, hence a set of surface measure zero in $x$. The Newton bound is integrable.

At $k$, $v_k={\bf1}_\Omega e^{-ik\sigma}\phi$ and $M(k)=0$ by the specified shell trace. The limit in the norm formula is the energy of this function, including $k^2 m|v_k|^2$. For the convergence at infinity use the argument of N94 on an exterior tail: the free outgoing symbol vanishes at $k$ and is $O(\Im s)$ for $s=k+i\eta$. Here the phase outside a fixed ball is simply $e^{isr}$ up to a constant, so even the squared $L^2$ norm there tends to zero. The current cross term integrates to zero by testing the conserved current with $\sigma$. Thus the energy is $2k^2\|\phi\|^2$. Stieltjes inversion and passage to $k$ as in N92 give the formula.

## A proposed parallel response fixes the delay

The argument of N92, first at small real $t$, gives a necessary identity. Define
\[
 (\Delta+2it\partial_z)\eta_t=0\text{ in }\Omega,\qquad
 \eta_t|_A=0,\quad\eta_t|_B=1,\qquad g_t=\partial_{\nu_B}\eta_t .
\]
For a parallel response on an interval $g_t$ belongs to the line spanned by $e^{it(\sigma-z)}f$. Indeed apply analytic continuation on the real axis to the alternating product of the far coefficients as in N92, and apply the low-frequency subtraction. The same line relation holds for every $t=iY$, $Y>0$, by meromorphic continuation: the bounded shell equation conjugates to the ordinary Dirichlet resolvent with analytic boundary data, and has no pole there. The relation can equivalently be continued by taking the alternating product of the two smooth or continuous wall functions as a two-point identity.

At zero $g_0>0$ everywhere by the maximum principle and Hopf lemma. Hence $f$ is proportional to $g_0$, and $\psi=\sigma-z$ is smooth up to a constant by differentiating at zero, normalizing the identity at any one wall point. This is the computation N96. In particular
\[
                  g_{iY}(x)=a(Y)e^{-Y\psi(x)}g_0(x),\qquad a(Y)>0.       \tag{1}
\]
The sign follows from the real drift maximum principle.

## Incompatible behavior across the edge of the projection

We give the details since an unproved regularity of a projected edge here would change the conclusion. Write $P x=x-zd$ and $H_Y=1-\eta_{iY}$. It solves
\[
             (\Delta-2Y\partial_z)H_Y=0,\quad H_Y|_A=1,\quad H_Y|_B=0,
                     \quad 0<H_Y<1 .
\]
Call $x\in\Gamma_B$ downstream if the inward line from $x$ in direction $-d$ first meets A after a positive open segment entirely in the shell and both endpoint intersections are transverse. At such a point $\nu_B(x)\cdot d>0$. These points form an open subset. On this subset
\[
                    \lim_{Y\to\infty}Y^{-1} g_{iY}(x)=2\nu_B(x)\cdot d .      \tag{2}
\]
There is a related imaginary-frequency illumination argument in R1183. Here the boundary data are on the *inner* wall and the first exit at B matters.

First $H_Y\to1$ uniformly on compact subpatches of the open visible segments with positive clearance from their ends. Locally take a small vertical cylinder with bottom the transverse A graph and top at a height $z_+$ above the observation point but still below the first B exit. For a cylinder centered horizontally at the point $y_0$ in question with radius $R$, a supersolution for $1-H_Y$ is
\[
      |Px-y_0|^2/R^2+2(z-z_-)/(Y R^2)+e^{2Y(z-z_+)},
\]
where $z_-$ is below the whole bottom. The operator annihilates it and it dominates the data. The bounds are uniform on smaller neighborhoods by recentering with uniform margins.

Let $r$ be inward distance to B in a small inner collar about $x_0$ downstream, $c(x)=-\partial_z r$ there, and take $0<a_-<2c(x_0)<a_+$. In a small ball $|x-x_0|<R_0$ in the collar, $2c(x)$ stays strictly between $a_-$ and $a_+$. On the part $0<r<r_0$ use
\[
     B_+=(1+\epsilon)(1-e^{-a_+Yr})+D,\quad
     B_-=(1-\epsilon)(1-e^{-a_-Yr})-D,\qquad
     D=M(|x-x_0|^2-Cr).
\]
Take $0<\epsilon<1$. Choose $C$ large enough that the drift operator on $D$ is nonpositive for large $Y$, since $\Delta r-2Y\partial_z r\ge c_1 Y$ there. Choose $M$ with $M R_0^2>2$ and then $r_0$ small with $M C r_0<\epsilon/4$. The operator on $1-e^{-aYr}$ gives $aYe^{-aYr}(\Delta r+Y(2c-a))$. Thus $B_+$ is a supersolution and $B_-$ a subsolution. On the lateral sphere they bound $H_Y$ by construction, on B by the sign of $D$, and at $r=r_0$ by the preceding compact convergence. The whole collar can be taken above a patch of clear segments by transversality. Comparing their inward derivatives at $x_0$ and letting $a_\pm\to2c(x_0)$, $\epsilon\downarrow0$, proves (2).

Off the closed projection $P\bar A$ we have the contrasting estimate, for each fixed $x_0\in\Gamma_B$,
\[
 g_{iY}(x_0)\le C_{x_0}Y^4
         \exp\{-c_2 Y\,\operatorname{dist}(Px_0,P\bar A)^2\},              \tag{3}
\]
with $c_2>0$ independent of $x_0$. A supersolution for $H_Y$ is
\[
      C Y^3\int_A \exp\{-Y(|x-y|-z_x+z_y)\}\,dy/|x-y|.
\]
Here $z_x=d\cdot x$. It solves the drift equation in the shell, is positive, and dominates one on A for large $Y$ by integrating over a piece of the inner $Y^{-1}$ ball of volume at least a uniform multiple of $Y^{-3}$. The exponent cost is at least $|P(x-y)|^2/(2\,\operatorname{diam}\bar B)$. Use this on a radius $1/Y$ patch and take the scaled boundary gradient bound for the zero trace on B. After rescaling, the drift coefficients are bounded and the smooth wall graphs have uniform $C^2$ bounds. This gives (3), decreasing $c_2$ if needed.

Under (1) all downstream points have the same value of $\psi$, say $m$, by taking the ratio in (2). Moreover $\nu_B\cdot d$ is proportional there to $g_0$, with a common positive constant. Hence all such points have $\nu_B\cdot d$ bounded below by a fixed positive number. Equations (1)–(3) imply
\[
                  \psi(x)-m\ge c_2\operatorname{dist}(Px,P\bar A)^2
                \quad(Px\notin P\bar A).
\]

Choose a unit horizontal vector $e$ and $y_*\in P\bar A$ maximizing $e\cdot y$. Approach $y_*$ by projections through the open material A which are regular values for the projections of both walls. These exist by density and Sard's theorem. On each line from the highest A exit go up to the first B exit. This gives downstream points $x_j$. Along a subsequence $x_j\to x_*$ with $Px_*=y_*$, and $\nu_B(x_*)\cdot d>0$ by the lower bound. Thus the B wall is a smooth graph over its projection there. In that graph every positive-order jet of $\psi$ vanishes at $y_*$ since $\psi=m$ on open neighborhoods of the $Px_j$ on the graph. But on the same graph over $y_*+u e$ for small $u>0$, $\psi-m\ge c_2 u^2$, impossible. This proof does not assume any smoothness of the projected outline, or that all of B is a graph. It includes the axial torus case.

Finally normalize $\sigma$ by subtracting its value at a fixed point, which only changes the pattern by a scalar of modulus one. The admissible family for the energy identity is compact in the uniform topology, and the unit sphere of the shell eigenspace is compact. On a small closed interval of positive length avoiding zero and $k$ inside the proposed frequency interval the loss functional is continuous, and strictly positive by the first conclusion. This proves uniform strict loss.

The entire argument about directions also applies to mixed double walls with their own frozen pressure. An actual pure match has not been shown to make the auxiliary family parallel. No choice of scalar release times alone can make the angular loss arbitrarily small on a fixed band with this geometry.
