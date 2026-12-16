# NKT48-4. All bank profiles in the shrinking pure-coefficient translation space

Use $u,\mathcal W_\epsilon^0$ and the true material normals of NKT48-1,2. Put $s_B=1$, $s_A=-1$. If $w_\epsilon\in\mathcal W_\epsilon^0$ and $\|\nabla w_\epsilon\|\le1$, record the two complete physical collar gradients in the variables $x\in\Gamma_D$, $-1<t<1$:
\[
          Z_{\epsilon,D}(x,t)=\sqrt\epsilon\,\nabla w_\epsilon(x+\epsilon t n_D(x)).
\]
The possible weak limits are exactly
\[
 Z_D(x,t)=s_D q_D(x)n_D(x)\sum_{\ell=0}^\infty
                          b_\ell(n_D(x))P_\ell(t),                  \tag{1}
\]
where $P_\ell$ is the usual Legendre polynomial, each $b_\ell$ is the restriction to $S^2$ of a complex homogeneous polynomial of degree $\ell+1$, and
\[
             \sum_{\ell\ge0}\frac{2}{2\ell+1}
                  \sum_{D=A,B}\int_{\Gamma_D}
                       |q_D|^2|b_\ell(n_D)|^2\,dS\le1 .              \tag{2}
\]
The same polynomial at each order occurs on both banks. The series is in the two weighted $L^2$ spaces. Every listed limit can also be realized by **strong** collar convergence with total gradient cost converging to (2). Furthermore $b_0(n)=a\cdot n/2$ gives exactly the limiting volume profile $L_a u$ of NKT48-2. This includes all orders in the normal rescaled coordinate; it does not claim an expansion of the physical solutions to all orders in $\epsilon$.

## 1. All normal moments

By (2) of NKT48-1 the scaled moment polynomials
\[
             M_{\epsilon,j}(n)=
          \epsilon^{1/2-j}\int(n\cdot h)^j\,d\eta(h),\qquad j\ge1,
\]
are bounded for each fixed degree. For closed-span elements use their continuous extensions. Pass diagonally to limits $M_j$. Lower semicontinuity in the two collars bounds the total squared norm in (1) by one. Tangential components of $Z_{\epsilon,D}$ converge weakly to zero by integration by parts along the parallel surfaces. Indeed $\|w_\epsilon\|$ in each collar is $O(\epsilon)$ by integration from its zero face, so the $L^2(dS\,dt)$ norm of the pulled values is $O(\sqrt\epsilon)$. Smooth tangential test derivatives have uniformly bounded coefficients. Only the normal component remains.

For every fixed $j\ge1$ it satisfies
\[
          j\int_{-1}^1 t^{j-1} n_D\cdot Z_D(x,t)\,dt
                              =s_D q_D(x)M_j(n_D(x))               \tag{3}
\]
weakly on the wall. To prove (3), take a smooth compact test $\varphi$ equal to $\rho^j\psi(x)$ on its fixed small tubular neighborhood, with $\rho$ signed material-outward distance and $x$ normal base point. Take its support away from the other bank. The distribution
$(-\Delta-k^2)w_\epsilon=\eta*(Q_B-Q_A)$
paired bilinearly with this test gives
\[
    \epsilon^{j-1/2}\int_{\Gamma_D}s_D q_D\psi M_{\epsilon,j}(n_D)\,dS
                                  +o(\epsilon^{j-1/2}).
\]
No Taylor remainder multiplied by an uncontrolled total variation is allowed here. For a proof take the Fourier transform of $w_\epsilon$ and replace the multiplier $\hat\eta$ by its Taylor polynomial through degree $j$. Below $|\xi|=1/\epsilon$ the omitted multiplier is bounded by $C_j\epsilon^{j+1/2}|\xi|^{j+1}$ from NKT48-1. Above that threshold the original term paired against $(-\Delta-k^2)\varphi$ is negligible to arbitrary order by the uniform $H^1$ bound. The Taylor terms paired against this test are negligible there as well by the fixed polynomial bounds and rapid decay. The resulting distributional Taylor expansion through order $j$ is valid also by closure. Orders below $j$ vanish by the test's normal zero; the $j$th term is the displayed integral by differentiating $\varphi(x+h)$.

Now evaluate the same pairing by one integration by parts in space. The only collar contribution of leading order is the normal derivative against $j\rho^{j-1}\psi$. Its quotient by $\epsilon^{j-1/2}$ converges to the left side of (3) paired against $\psi$, with the tubular Jacobian tending to one. The remaining collar terms are lower by a factor $O(\epsilon)$ or better by the norm estimates. On the trimmed central shell the field solves Helmholtz, and its conormal paired against a transported smooth test on the moving face is $O(\sqrt\epsilon)$. Indeed the $L^2$ volume norm is $O(\sqrt\epsilon)$ by NKT48-2. Green's formula against a test with the given boundary value, vanishing normal derivative and uniform second derivative bounds gives this estimate. Such extensions are supplied by the normal charts and a fixed cutoff. Thus the central contribution, with $\varphi$ having boundary value $(\pm\epsilon)^j\psi$, is negligible. The nonshell sides vanish. This proves (3).

Inverting the triangular polynomial moments against $P_\ell$ gives (1), since the powers in $P_\ell(t)$ have degrees $\ell,\ell-2,\ldots$ and the lower homogeneous degrees can be raised by factors $n\cdot n=1$. Concretely, if $P_\ell(t)=\sum_i p_{\ell i}t^i$,
\[
                      b_\ell=\frac{2\ell+1}{2}
                                  \sum_i\frac{p_{\ell i}M_{i+1}}{i+1}.
\]
It is not necessary to divide by pressure at a vanishing point. Legendre completeness and Parseval give (2). Uniqueness of each polynomial on the sphere follows from the open-pressure normal patch used in NKT48-1.

## 2. Realizing independent polynomials by actual small translations

First use a fixed smooth function $\mu$ compactly supported in the open unit ball of displacement with integral zero. Let
\[
 d\eta_\epsilon(h)=\epsilon^{-1/2}\mu(h/\epsilon)\epsilon^{-3}\,dh
                        -\epsilon^{-1/2}\hat\mu(\epsilon k d)\,d\delta_0(h).
\]
It has $c=0$. The second coefficient is $O(\sqrt\epsilon)$ and costs $o(1)$ in gradient norm. For fixed $\mu$, direct translation of the bounded piecewise gradient and dominated convergence give strong collar limits
\[
                 Z_D=s_D q_D n_D\, K_\mu(n_D,t),\qquad
           K_\mu(n,t)=\int_{n\cdot v>t}\mu(v)\,dv.                  \tag{4}
\]
On $B$ the shell is on the negative side in the chosen normal coordinate. On $A$ it is on the positive side, which gives the minus sign by zero mass. In the trimmed shell the first term has gradient $O_\mu(\sqrt\epsilon)$ by the zero mass and the bounded second derivatives of $u$ there, and it vanishes beyond the collars. Hence the limiting total cost is just the collar norm.

To obtain a single polynomial $b_\ell$, write $m=\ell+1$, and let $P$ be a homogeneous polynomial of degree $m$ extending that polynomial. There is a finite radial probability measure $\lambda_m$ in the closed unit ball whose one-dimensional projection on any unit vector has density
$c_m(1-t^2)^{m-1}1_{|t|<1}$. For $m=1$ use probability area on the unit sphere; for $m\ge2$ use constant times $(1-|v|^2)^{m-2}$ on the ball, integrating on the plane slices. Take $\mu=P(\partial_v)\lambda_m$ temporarily as a distribution. The projected derivative is $P(n)$ times the $m$th derivative of this one-dimensional density. Thus its tail primitive in (4) equals
\[
        -c_m P(n)\,\partial_t^{m-1}[(1-t^2)^{m-1}1_{|t|<1}],
\]
a nonzero constant times $P(n)P_\ell(t)1_{|t|<1}$ by Rodrigues' formula, with no endpoint atoms in the primitive. Divide by that constant. Approximate the distribution by first shrinking its support by a factor tending to one and then convolving with a radial smooth approximate identity still inside the ball. The projected tail primitive undergoes the same dilation and one-dimensional smoothing. It converges strongly in $L^2(dt)$ uniformly in normal direction since the only dependence on the direction is through the bounded polynomial. The smooth approximants have zero mass.

Add finitely many such approximants and apply (4). Approximate the full series first by finite sums in (2) and use a diagonal choice of the actual smooth displacement densities as $\epsilon\to0$. Rescale by factors tending to one to impose the unit gradient bound if needed. All claimed costs and limits follow, and $j=1$ in (3) identifies the first volume profile. 

This is an exact description of all weak rescaled translation profiles at bounded physical gradient cost. In particular every independent finite set of polynomial bank profiles permitted by (1)–(2) is already possible for the actual mixed example R998 as well as for any prospective pure state. Leakage into oscillations invisible in a weak limit is not identified with vanishing physical gradient energy.
