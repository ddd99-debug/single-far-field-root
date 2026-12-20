# Mixed edge. First nonzero transverse term

This proves the local expansion used in [mirror-mouth.md](mirror-mouth.md) and [mirror-mouth-probe.md](mirror-mouth-probe.md). It requires no analyticity of the rim. Let $U$ be the nontrivial mixed field in (N2).

## 1. Local regularity

Use arclength $s$ on an open arc of $\partial D$ and signed inward distance $y$ in the transverse plane. In these coordinates the tangential metric factor is $J=1-\kappa(s)y>0$ in a small tube, with signed curvature $\kappa$. The transverse normal section in $(x,y)$ is the sector
$$
 \mathcal C=\{x=r\cos\theta,\ y=r\sin\theta,\ r>0,\ 0<\theta<\omega\},
                 \qquad \omega=3\pi/2.
$$
At $\theta=0$ the vertical side is Dirichlet. At $\theta=\omega$ the exterior plane is Neumann. The local equation is
$$
 L U=0,\qquad
 L=\partial_x^2+\partial_y^2+c\partial_y+a\partial_s^2+b\partial_s+k^2,
 \qquad c=J_y/J,\quad a=J^{-2},\quad b=-J_s/J^3 .
                                                               \tag{NE1}
$$
Equivalently the divergence coefficients in $(x,y,s)$ are $J,J,J^{-1}$ with potential $k^2 J$.

On smaller tubes every $\partial_s^m U$ lies in $H^1$. Here is a useful proof also applicable to an equation with source whose $s$ derivatives of all orders are in $L^2$. The boundary conditions are unchanged by translation in $s$. Difference quotient in $s$ gives the same coercive principal part up to a coefficient translation. Its right side consists of a translated coefficient quotient times the known gradient in divergence form, bounded lower-order terms and a source quotient. Test with the conjugate quotient times a squared cutoff supported inside the coordinate patch, with no cutoff required on either physical face. The quotient is bounded in $L^2$ by the available $s$ derivative. The cross term from the cutoff and the coefficient term each cost at most a small fraction of the squared cutoff gradient norm of the quotient plus bounded lower norms by Cauchy. Thus its local $H^1$ norm is bounded independently of the step. Passing to the limit and iterating gives the assertion. At each iteration the differentiated lower equations have only derivatives of smooth coefficients times known lower gradients and functions. The smaller tube may be fixed in advance, using finitely many nested intermediate tubes for each requested derivative order. The same proof applies to the joined $V=U_x$ with both faces Dirichlet, since it belongs to $H^1$ and solves the homogeneous equation.

It follows that $U_{xx},U_{xy}$ and all their $s$ derivatives lie locally in $L^2$ up to the edge. Equation (NE1) now supplies $U_{yy}$ with the same bounds. In particular $U$ belongs locally to $H^2$ through the sector up to its faces. In transverse sections the $H^2$ Sobolev embedding into $C^{0,\alpha}$ for $\alpha<1$ holds on a fixed truncated sector, by the Lipschitz extension theorem. Using one more $s$ derivative gives a uniform bound on a smaller arc. The corner value is zero by the Dirichlet trace. In particular $|U|\le C r^{1/2}$. This last property excludes the lowest mixed degree $1/3$.

## 2. Extraction of the first degree

The angular eigenfunctions are $\sin(\lambda_m\theta)$ with
$$
                 \lambda_m=(2m+1)/3,\qquad m=0,1,\ldots .
$$
They form the ordinary Dirichlet–Neumann interval basis. On a smaller arc put $\tau=-\log r$. For all sufficiently large $\tau$, the transverse energy and the angular Poincaré inequality put $U$ and all $s$ derivatives in $L^2_s H^1_{\tau,\theta}$ on the half-strip. In particular the unweighted $L^2$ norm in these variables follows from the $\theta$ derivative. The equation becomes
$$
 (\partial_\tau^2+\partial_\theta^2)U
      = e^{-\tau}P_1 U+ e^{-2\tau} P_2 U.                         \tag{NE2}
$$
Here $P_1$ has bounded coefficients on first derivatives in $\tau,\theta$ and $P_2$ acts in $s$ up to order two with bounded coefficients. Their fixed $s$ derivatives are bounded. The boundary conditions are the constant angular conditions above.

Call a weight $d\ge0$ available if multiplying by $e^{d\tau}$ gives these $L^2_s H^1_{\tau,\theta}$ bounds with all fixed $s$ derivatives. Initially zero is available. For any $d<\sigma<d+1$ off the list of degrees, multiply $U$ by a smooth cutoff in $\tau$ equal to one near $+\infty$ and zero on a left half-line, and write the equation for the cut function on the whole strip. Its right side $F$ satisfies $e^{\sigma\tau}F\in L^2$ with all $s$ derivatives by (NE2) and the compact cutoff errors.

For detail, solve $(\partial_\tau^2+\partial_\theta^2)U_\sigma=F$ in the new weight by Fourier transform in $\tau$ and the angular basis. The multiplier for $e^{\sigma\tau}U_\sigma$ is the inverse of
$$
                     (i\xi-\sigma)^2-\lambda_m^2 .
$$
The inverse multiplier is bounded in modulus by $C_\sigma/(1+\xi^2+\lambda_m^2)$ because $\sigma$ misses the degrees. Thus $e^{\sigma\tau}U_\sigma$ lies in $L^2_s H^2_{\tau,\theta}$ with all fixed $s$ derivatives. The difference of the cut function and $U_\sigma$ solves the homogeneous flat equation. Mode by mode the growing exponential is forbidden at $+\infty$ by the unweighted bound, and the decaying exponential $e^{-\lambda_m\tau}$ is forbidden at $-\infty$ unless $\lambda_m<\sigma$ by the new weight there. The remaining finite coefficients are smooth in $s$, by extraction on a fixed finite interval and the bounds on all tangential derivatives.

If all these coefficients vanish identically on the arc, $\sigma$ is available and the argument can be repeated, for example in increments of $1/\sqrt{2}$ starting at zero. Otherwise choose the least degree $\lambda$ with coefficient not identically zero there. Taking a new exponent $d_1$ strictly between this degree and the next larger degree or the current weight, whichever is smaller, gives
$$
 U(s,r,\theta)=C_0(s)r^\lambda\sin(\lambda\theta)+U_{\rm rem},
 \qquad e^{d_1\tau}U_{\rm rem}\in L^2_s H^2_{\tau,\theta},
 \qquad d_1>\lambda .                                            \tag{NE3}
$$
The same weighted bound holds with all fixed $s$ derivatives. The degree $1/3$ cannot occur by the uniform $r^{1/2}$ bound in §1, since its angular projection then decays faster than $e^{-\tau/3}$. Thus $\lambda\ge1$. A smaller arc can be chosen where $C_0$ never vanishes.

## 3. Why the extraction terminates

Suppose instead that every weight is available. Center the coordinates at a point of the open arc with $s=0$, introduce a new real coordinate $z$, and set $\widetilde U=e^{kz}U$. The equation on a small ball in the cone $\mathcal C\times\mathbb R^2$ is
$$
              \operatorname{div}(\mathcal A\nabla\widetilde U)=0,
              \qquad \mathcal A=\operatorname{diag}(J,J,J^{-1},J).
$$
It has the same homogeneous mixed conditions. The diagonal matrix is smooth, $\mathcal A(0)=I$, and uniformly positive. We give the frequency estimate to avoid imposing any additional continuation assumption at the edge.

Let $X=(x,y,s,z)$, $n=4$, and denote by $S_R,B_R$ the spherical and ball portions in the cone. Put
$$
 \mu(X)=\frac{\mathcal A X\cdot X}{|X|^2},\qquad
 \mathcal Z(X)=\mathcal A X/\mu(X),\qquad
 H(R)=\int_{S_R}\mu|\widetilde U|^2,\qquad
 D(R)=\int_{B_R}\mathcal A\nabla\widetilde U\cdot\nabla\overline{\widetilde U}.
$$
We have $\mu=1+O(R)$, $\nabla\mu=O(1)$, $\mathcal Z=X+O(R^2)$ and $\nabla\mathcal Z=I+O(R)$, with the estimates for $|X|\le R$. The vector $\mathcal Z$ is tangent to each planar face. With $\nu=X/R$ and $q=\mathcal A\nabla\widetilde U\cdot\nu$, the energy identity gives $D=\Re\int_{S_R}\overline{\widetilde U}q$. In particular $H$ is positive. A zero would force zero energy inside the ball by the mixed problem with zero spherical values, and the Dirichlet face would give zero field, contradicting interior uniqueness. The same reasoning gives $D>0$.

For almost every small $R$,
$$
 \begin{aligned}
 H'(R)&=(n-1)H/R+2D+O(H),\\
 D'(R)&=(n-2)D/R+2\int_{S_R}|q|^2/\mu+O(D).
 \end{aligned}                                                    \tag{NE4}
$$
For the first formula differentiate the spherical integral. The tangential vector $\mathcal A\nu-\mu\nu$ has size $O(R)$, bounded surface divergence and zero conormal component on the faces. A tangential integration by parts therefore converts the radial derivative term to $2D+O(H)$. For the second formula integrate the divergence of
$$
 \mathcal Z\,(\mathcal A\nabla\widetilde U\cdot\nabla\overline{\widetilde U})
  -2\Re\{(\mathcal Z\cdot\nabla\overline{\widetilde U})
                                \mathcal A\nabla\widetilde U\}.
$$
Its divergence is $(n-2)$ times the energy density plus an error bounded by $CR|\nabla\widetilde U|^2$, by differentiating and cancelling the two Hessian terms. The face fluxes vanish by tangency and the respective boundary conditions. On $S_R$ the radial component of $\mathcal Z$ is $R$ and $\mathcal Z\cdot\nabla\widetilde U=Rq/\mu$. This proves (NE4). The identities use only local $H^2$ from §1 and the Lipschitz domains, so the divergence fields have integrable first derivatives and the integrations are justified by Sobolev traces. One can take sphere restrictions at almost every radius.

Cauchy's inequality $D^2\le H\int_{S_R}|q|^2/\mu$ in (NE4) gives
$$
        \mathcal N'(R)\ge -C\mathcal N(R),
                    \qquad \mathcal N=R D/H.
$$
Thus $\mathcal N$ is bounded above toward zero by its value at a fixed radius times a bounded exponential. Integrating the first equation of (NE4) gives $H(R)\ge cR^M$ for some finite $M$. This forces a polynomial lower bound on the squared volume norm. Availability of every weight would give decay faster than any power, by $dx\,dy=e^{-2\tau}d\tau d\theta$ and the bounded lift on the small ball. This contradiction proves termination and (NE3).
