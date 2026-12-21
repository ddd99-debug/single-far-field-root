Run_id: 20261221T124951Z_168cd7b36d48. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the incident direction $e_z$ as above. Include the stated scaling to arbitrary frequency and direction. Prove PD1–PD6 including the sharp power one as a sufficient weight in (PD.2), the uniform finite-sum restriction at failure, and both analytic continuations. No optimality theorem or actual realization of a divergent sequence is asserted. No assumptions of a sheet continuation of the actual solution, uniform energy near varying domains or any rotational invariance are made.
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

. Proof:
# theorem thm:tangent_disk_pressure_density

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the incident direction $e_z$ as above. Include the stated scaling to arbitrary frequency and direction. Prove PD1–PD6 including the sharp power one as a sufficient weight in (PD.2), the uniform finite-sum restriction at failure, and both analytic continuations. No optimality theorem or actual realization of a divergent sequence is asserted. No assumptions of a sheet continuation of the actual solution, uniform energy near varying domains or any rotational invariance are made.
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


Use AGENTS.md to verify the above proof for the statement.