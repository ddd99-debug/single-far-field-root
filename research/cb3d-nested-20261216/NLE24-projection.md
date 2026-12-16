# NLE24. The shifted projection, its two residues, and the finite set of exceptional shifts at the pure end

Use N176a, including its corrected sign on the outer semicircle. Work with the actual sound-soft problem on the physical meridian with coordinates $(\rho,z)$. Use the branch through the lower axis and the remote semicircle of N78. On cut surfaces the formulas apply separately on both banks. In a nested match the outer branch is the same for both bodies. There is no hypothesis of simple pressure, absence of zeros, or trivial periods.

Put
\[
 p=e^{ikz},\quad w=U/p,\quad s=w-1,\quad K=k\rho^2,\quad
 M=-iC,\quad N=M-K,\quad B=M-Kw ,
\]
where
\[
 dC=\rho(w_z+2ik w)d\rho-\rho w_\rho dz.
\]
With real scalar products on $\mathbb C$, let $dS=w\cdot dM-\frac12 |w|^2 dK$ and normalize $S=0$ on the lower axis. Define
\[
 S_1=S-\Re M+K/2,\qquad V=S-w\cdot M+\tfrac12 K|w|^2.
\]
The $S$ period is zero by extension of the conserved current by zero through a physical Dirichlet wall. In contrast the $M$ jump need not vanish. The outer axis value is $M_\uparrow=-iP$ where $P$ is the forward period in N78; the lower value is zero. Intermediate components must retain their own constants.

## 1. A projected real stream and its positive residues

Take real $\lambda$ and constant $m\in\mathbb C$. Write
\[
 h=K-\lambda,\quad D=h^2-\rho^2,\quad
 Y=B+\lambda w-m=M-hw-m,\quad V_m=V-\lambda |w|^2/2+m\cdot w .
\]
On $\rho>0,D\ne0$ put
\[
 H=V_m-\frac{h|Y|^2}{2D},\qquad A=\frac{\rho|Y|^2}{D},\qquad
 c_\lambda=k+\frac{K+\lambda}{D}.
\]
At $Y\ne0$ there is a phase-gradient identity with no choice of a phase lift,
\[
 \frac{\nabla H}{A}
   =\left(\frac{\Im(\bar Y Y_z)}{|Y|^2},
                    -\frac{\Im(\bar Y Y_\rho)}{|Y|^2}\right)
                                      +c_\lambda e_\rho.          \tag{1}
\]
Indeed with $X=D_{(\rho,z)}w$ and $Z=D_{(\rho,z)}Y$ representing real derivative matrices, N176a gives
\[
 Z=\rho\operatorname{cof}X-hX,\quad
 X=-\frac{hZ+\rho\operatorname{cof}Z}{D},\qquad dV_m=-Y\cdot dw.
\]
The cofactor is the matrix of cofactors, with no transpose. Differentiate $H$, cancel the $Z^tY$ terms, and use
$-\frac{D}{2\rho}\partial_\rho(h/D)=c_\lambda$. Equivalently on every regular interval in $\rho$ the physical $Y$ solves
\[
           \mathrm{div}\big((\rho/D)\nabla Y\big)
                       +2i c_\lambda(\rho/D)\partial_z Y=0.         \tag{2}
\]
For this, take the row divergences of $\operatorname{cof}X=-(\rho Z+h\operatorname{cof} Z)/D$ and use $(\operatorname{cof}Z)e_\rho=-iY_z$ in complex notation. No condition at a zero of $D$ follows by dividing through it.

The special choice $m=\lambda$ gives
\[
 Y_\lambda=N-hs,\qquad
 R_\lambda=H-\lambda/2
    = S_1+\frac{W_+}{\lambda-K-\rho}
              +\frac{W_-}{\lambda-K+\rho},\qquad
 W_\pm=\frac{|N\pm\rho s|^2}{4}.                                    \tag{3}
\]
Indeed $V_\lambda-\lambda/2=S_1-\Re(\bar s N)+h|s|^2/2$. Collect terms after subtracting $h|N-hs|^2/(2D)$. Both residues are nonnegative. In particular $R_\lambda$ decreases on each pole-free real interval at each physical point unless $N=s=0$. At fixed point its continuation in the upper half-plane has nonpositive imaginary part.

Every physical wall has $S=S_{\rm wall}$ constant. At that wall $Y_\lambda=M-\lambda$ and
\[
 W_\pm=\frac{|M-(K\pm\rho)|^2}{4},\qquad
 R_\lambda=S_{\rm wall}-\frac\lambda2-\frac{h|M-\lambda|^2}{2D},
 \qquad
 \partial_\nu Y_\lambda=-h\bar p q,\quad
 \partial_\tau Y_\lambda=-i\rho\bar p q ,                            \tag{4}
\]
where $\tau=(\nu_z,-\nu_\rho)$ for the material-outward normal. These are independent of whether the wall meets the axis. At any fluid-axis interval $M=M_*$ and $S=S_*$ are constant. For $\lambda\ne0$ the continuous value of $R_\lambda$ there is
\[
                    S_*-\Re M_*+|M_*|^2/(2\lambda).
\]
In particular treating an upper branch as a second lower branch loses a term. A jump $M\mapsto M+P_0$ replaces $N,Y$ by $N+P_0,Y+P_0$ and $S_1$ by $S_1-\Re P_0$. The two bank values of (3) must therefore be kept.

## 2. Signed interior charges versus both pressure traces

Differentiating (1) away from zeros gives
\[
 \mathrm{div}(\nabla H/A)=c_\lambda'
   =\frac{2\rho}{D^2}\big(4k\lambda^2+\lambda-k(K+\lambda)^2\big).
\]
For $\lambda_*=-1/(4k)$ one has $D=(K-1/(4k))^2$, and
$c'_{\lambda_*}<0$ on both sides of $\rho_*=1/(2k)$. There is no local minimum of $H$ at a regular point there with $Y\ne0$, since at such a stationary point $\Delta H=A c'_{\lambda_*}<0$. This statement does not cross the singular cylinder. For $\lambda<\lambda_*$ the denominator is regular at all positive radii, but the derivative need not be negative everywhere.

More generally on any compact piece $E$ with positive radius and $D\ne0$, with boundary avoiding zeros of $Y$ and with only isolated interior zeros, one has for smooth real $\varphi$
\[
\begin{split}
 \int_{\partial E}\varphi(H)\frac{\partial_n H}{A}
  ={}&\int_E\left(\varphi'(H)\frac{|\nabla H|^2}{A}
                  +c_\lambda' \varphi(H)\right)d\rho dz\\
   &+2\pi\sum_{x\in E:\,Y(x)=0}
           \operatorname{ind}_x(Y)\,
           \varphi\left(S(x)-\frac{h(x)}2|w(x)|^2\right).           \tag{5}
\end{split}
\]
The index is the degree on a small counterclockwise circle. Indeed (1) integrated round the circle, using its outer normal, gives $2\pi\operatorname{ind}_x(Y)+o(1)$. Since $\nabla H=O(|Y|)$ locally by (1), the weighted energy is locally bounded. To justify replacing $\varphi(H)$ by the central value in the phase integral at a possibly degenerate isolated zero, use the following observation. On circles of radius $\epsilon$ about that point the total variation of $\arg Y$ is uniformly bounded. Pick a real component of $Y$ with a nonzero Taylor coefficient and also the real analytic angular derivative numerator $\Im(\bar Y\,\partial_\theta Y)$, using $\partial_\theta=-z'\partial_\rho+\rho'\partial_z$ relative to the center. Each nonzero analytic germ, after removing the first radial power on a circle, tends holomorphically on a thin complex strip in $\theta$ to a nonzero trigonometric polynomial. Contour zero counts on finitely many small disks at its real zeros and a uniform lower bound elsewhere bound the number of real zeros. If the angular numerator vanishes identically, the phase is constant. Between successive zeros of the chosen component and numerator the phase is monotone in an interval of length at most $\pi$. This proves the asserted bound. The value of $H$ at $Y=0$ follows by substitution of $m=M-hw$. Excision and the divergence theorem prove (5).

At $m=\lambda$, on either wall the integrand with material-outward normal without its test factor is
\[
          \frac{\partial_\nu H}{A}
                   =-\partial_\tau\arg(M-\lambda)+c_\lambda\nu_\rho .
                                                                    \tag{6}
\]
In the shell the outer wall contributes (6), the inner wall its negative. If a piece reaches a cut, the formula is applied on each side. For a piece approaching an axis or a real zero of $D$ one first keeps the truncating faces. A nonisolated zero of $Y$ requires keeping an excision boundary as well. No rejection of these cases is inferred.

## 3. The complete pure endpoint of the two residues

Let $r^2=\rho^2+z^2$, $\mu=z/r$, and $T$ have the corrected sign of N176a. With both actual spherical coefficients admitted in the comparison,
\[
 T(\mu)=-k\int_{-1}^{\mu}(|a_+(v)|^2-|a_-(v)|^2)\,dv .
\]
For the pure experiment $a_-=0$. On compact interior angular intervals
\[
      R_\lambda\to T(\mu),\qquad
      W_\pm\longrightarrow-\frac{1+\mu}{2k}T'(\mu).                \tag{7}
\]
These relations taken jointly detect absence of an additional smooth incident component. Indeed put $E_\pm=\exp(ikr(\pm1-\mu))$. By N78,
\[
 \rho s=\sqrt{1-\mu^2}\,(E_+a_++E_-a_-)+O(r^{-1}),\qquad
 N=-i\left((1+\mu)E_+a_++(\mu-1)E_-a_-+2a_-(-1)\right)+O(r^{-1}).
\]
The two residues are bounded, so for each fixed $\lambda$ the first limit alone holds also for mixed data. For the pure case the two leading contributions to either residue are in phase quadrature, giving (7). For general smooth comparison data the exact radial Cesàro defect for each fixed $-1<\mu<1$ is
\[
 \lim_{R\to\infty}\frac1R\int_R^{2R}
      \left(W_++W_-+\frac{1+\mu}{k}T'(\mu)\right)\,dr
                 =2|a_-(\mu)|^2+2|a_-(-1)|^2 .                      \tag{8}
\]
This follows by squaring the two displayed asymptotics, adding, and averaging each nonconstant exponential. Hence a true additional smooth incidence cannot obey both equalities of (7) at every interior angle. The test is on the physical branch, with no change in the plane coefficient.

## 4. Only finitely many exceptional real shifts for remote zeros in the pure problem

For the pure branch there is a finite set $\Lambda\subset\mathbb R$ such that each fixed $\lambda\notin\Lambda$ has $Y_\lambda\ne0$ on the entire sufficiently remote closed half-meridian, including the two poles. The required radius may depend on $\lambda$. This concerns the calibrated projection $m=\lambda$. It neither rules out interior vortices nor asserts such a result for arbitrary translations of the pressure curves.

We first verify exact analyticity of the two outgoing symbols at inverse radius zero, in particular the one for the integrated primitive. With $t=1/r$ and $E=\exp(ik(r-z))$ there are functions holomorphic on a complex neighborhood of $\{0\}\times[-1,1]$ such that
\[
       s=Et f(t,\mu),\quad N=E g(t,\mu),\quad
       f(0,\mu)=a_+(\mu),\quad g(0,\mu)=-i(1+\mu)a_+(\mu).           \tag{9}
\]
Here is a proof which avoids interchanging an indefinite asymptotic series with angular integration. The outgoing amplitude $a_+(\mu)$ is entire in $\mu$ with growth at most $C\exp(C'|\mu|)$. In the standard compact-sphere Green representation its kernel in the observation direction $(\sqrt{1-\mu^2},0,\mu)$ is a plane exponential times a polynomial of degree at most one in this direction. Rotation through $\pi$ around the axis makes the expression even in the square root, so it is entire also at both branch points. The growth bound follows from the compact real source sphere. In the series $a_+=\sum a_j\mu^j$, Cauchy with radius proportional to $j$ gives $|a_j|j!\le C_1 C_2^j$.

For a variable axial source coordinate $b$ set
\[
 R_b=(r^2-2zb+b^2)^{1/2},\qquad
 s_b=e^{ik(R_b-z)}/R_b,\qquad c_b=(R_b+z-b)s_b.
\]
For any fixed large complex disk in $b$ choose the branch for which $R_b/r$ tends to one at $t=0$. Then $s_b/(Et)$ and $c_b/E$ are holomorphic jointly in that disk and a fixed small complex neighborhood in $(t,\mu)$, because $R_b-r$ is holomorphic there. Differentiation gives
\[
    (c_b)_\rho=\rho((s_b)_z+2ik s_b),\qquad
    (c_b)_z=-\rho(s_b)_\rho ,
\]
and $c_b$ is zero on the remote lower axis. Take the sum of the $j$-th derivatives in $b$ at zero, with coefficients $a_j/(-ik)^j$. Choosing the disk radius larger than $C_2/k$, Cauchy's estimate gives locally uniform absolute convergence of both symbol series. The resulting demodulated wave is outgoing after multiplication by $p$, and has prescribed far coefficient $a_+$ since $(s_b/(Et))|_{t=0}=e^{-ik b\mu}$. Exterior Rellich uniqueness identifies it with $s$. The derivative identities and common lower-axis normalization identify the second series with $c=C-iK$. Since $N=-ic$, this proves (9), with the exact lower constant. No expansion about an actual source point inside a possibly nonspherical body is used.

At a remote zero of $Y_\lambda$ the real analytic equation
\[
       F(t,\mu)=\Im(\overline{f(t,\mu)}\,g(t,\mu))=0                \tag{10}
\]
must hold. This is a single equation independent of $\lambda$. Its restriction $F(0,\mu)=-(1+\mu)|a_+(\mu)|^2$ is not identically zero, since otherwise the total plane would vanish on the sound-soft obstacle by Rellich uniqueness. There are only finitely many possible limiting real angles, counting the endpoints. Near each root the real solutions of (10) with $0<t\ll1$ lie on finitely many arcs $\mu=\mu_j(\tau)$ holomorphic in a root parameter $\tau=t^{1/d}$.

For completeness complexify the real analytic function $F$ locally. Take a small complex $\mu$-circle isolating one of the zeros at $t=0$, with no zero on the circle for sufficiently small $t$. The power sums of all enclosed $\mu$-roots with multiplicity are holomorphic functions of $t$, by integrating $\mu^n F_\mu/F$ there. Newton's formulas give a monic polynomial with holomorphic coefficients and these same roots. Divide by its common factor with its derivative over the field of meromorphic germs in $t$ to obtain its square-free part. Its discriminant has no zeros for sufficiently small nonzero $t$, by meromorphicity, and finitely many roots continue by finite permutations on the punctured disk. A finite root substitution removes that monodromy. The roots are bounded in the chosen circle, hence extend across zero. Taking real branches on positive $\tau$ and restricting to $[-1,1]$ now requires only finitely many arcs; a branch having infinitely many real values accumulating at zero is real there by the real analytic identity theorem. The same argument handles the two endpoints.

No such real arc can have both $f=g=0$ identically. Away from the axis it would give $s=N=0$ and a nonzero common tangent in the kernels of $Ds$ and $\rho\operatorname{cof}Ds$, since $DN=\rho\operatorname{cof}Ds+s\,dK$. This forces $Ds=0$, as the kernels have trivial intersection for any nonzero real $2\times 2$ matrix. Cauchy uniqueness of the analytic Helmholtz solution $p s$ on a regular arc then gives zero scattering. On an axial interval even $s=0$ alone would imply zero scattering by the regular axis power recursion in $\rho^2$. The arcs have nonzero physical tangent at positive parameters where needed because $r=1/t$ is strictly varying. If only $f$ vanishes identically then $g$ excludes remote joint zeros of $f,g$.

On each remaining arc $f$ is nonzero for sufficiently small positive $\tau$. The equation $Y_\lambda=0$ now requires
\[
           \lambda=k(1-\mu^2)/t^2-\frac{g(t,\mu)}{t f(t,\mu)} .
\]
This is a meromorphic germ in $\tau$. If it is not identically equal to the fixed real $\lambda$, the equality fails for all sufficiently small positive $\tau$. Only the finitely many constant real germs are exceptional. This proves the assertion. In particular for any fixed nonexceptional shift outside that finite set the excision of remote zeros in (5) is unnecessary, although the axis and nearby interior zeros still require the stated care.

## 5. Why a wall winding alone does not close the comparison

At a wall point with nonzero pressure and positive radius, $Z=\rho\operatorname{cof}X-hX$ has
$\det Z=-\rho h|q|^2$ there. In particular for $\lambda<\lambda_*$ the projection is a local orientation-reversing diffeomorphism right at the wall. The folding of the $w$-projection does not justify loss of such a wall contribution. Conversely at any physical point with $\det X>0$ one has
\[
                  \det Z=(h^2+\rho^2)\det X-\rho h|X|^2>0
\]
for all sufficiently negative $\lambda$ at that point. Such points occur on a remote cone of the true pure field by N176a. With the freely translated $m=M-hw$ the point is a positive-index zero of $Y$ and a strict minimum of $H$ there: the quadratic Hessian from (1) is $(\rho/D)(\det Z)I$. This countertest is for translations and does not produce a zero for the calibrated $m=\lambda$.

The two wall integrals in (5) thus involve their own complete pressure traces, signed interior zero charges, and the bulk terms. The remote zero result for $m=\lambda$ gives no sign of the calibrated charges on the intervening compact set, and the singular circle at the special shift cannot be discarded. In particular (7)–(8) do not contradict the two prescribed wall laws (4) by themselves. The real nested problem remains open.

## 6. Both index signs actually occur at the calibrated shift in legal pure exteriors

The translation in the last paragraph of §5 is unnecessary for the following stronger countertest. Fix $k>0$ and **any prescribed real** $\lambda$, including $\lambda_*$. There exist smooth connected axial obstacles meeting the axis, with connected full boundary and own exterior, for which $Y_\lambda$ of the true coefficient-one pure experiment has a simple positive-index zero. There also exist such obstacles with a simple negative-index zero. The observation point may be taken outside an arbitrarily large fixed sphere, with the body depending on the requested point scale. At the positive zero the real function $R_\lambda$ has a strict local minimum, even for the shift with $c'_\lambda<0$ on the surrounding region. The construction is of single bodies and does not furnish a matched pair.

### 6.1. Pick a simple zero in the small-body limit

Place two centers on the axis at $z_1=-L/2$, $z_2=L/2$ with $L=2\pi/k$. Write
\[
 R_j=(\rho^2+(z-z_j)^2)^{1/2},\quad x_j=R_j+z-z_j,\qquad
 Q_j=(h+i x_j)\frac{\exp(ik(R_j-z+z_j))}{R_j}.
\]
The small-body limit of the shifted projection, divided by the small parameter, will be $a_1Q_1+a_2 Q_2$ with arbitrary fixed positive constants $a_j$. The factor $h+i x_j$ comes from the exact companion in (9), including its radial contribution.

On any compact interior angular interval at sufficiently large $r$ choose the argument continuously with $\arg(h+i x_j)$ small. Set
\[
 L_0=\log\left|\frac{a_2Q_2}{a_1 Q_1}\right|,\qquad
 \Theta=\arg\frac{h+i x_2}{h+i x_1}+k(R_2-R_1+L).
\]
The large-radius expansions analytic in $1/r$ on the interval give
\[
      L_0=\log(a_2/a_1)+\mu L/r+O(r^{-2}),\qquad
      \Theta=kL(1-\mu)+O(r^{-1}).
\]
Indeed $R_j=r-\mu z_j+O(r^{-1})$, $x_j=(r-z_j)(1+\mu)+O(r^{-1})$ and $h=k r^2(1-\mu^2)-\lambda$. All errors can be differentiated, gaining a power of $1/r$ for each radial derivative. Choose a large fixed $r$ and solve $\Theta=\pi$ near $\mu=1/2$ or $\Theta=3\pi$ near $\mu=-1/2$. This is possible by $\Theta_\mu=-kL+O(1/r)$. Now fix a positive ratio $a_2/a_1$ giving $L_0=0$ there. The sum vanishes, and
\[
         \det D_{(r,\mu)}(L_0,\Theta)
                         =\frac{k\mu L^2}{r^2}+O(r^{-3}).
\]
The real Jacobian sign of the complex sum is the same, since its linearization at the cancellation is multiplication of $dL_0+i\,d\Theta$ by a nonzero complex number. Also $\det D_{(\rho,z)}(r,\mu)=\sqrt{1-\mu^2}/r>0$. Thus either sign is attained by choosing the indicated angle and the corresponding positive weights. Take a small closed disk about the chosen point on which $D>0$, the sum is nonzero on the boundary, and its Jacobian is bounded away from zero of the chosen sign.

### 6.2. Two finite balls with the original plane

First use the disjoint balls of radii $\epsilon a_j$ about those centers. For compact sets away from the centers their scattered wave satisfies
\[
 U-p=-\epsilon\sum_{j=1}^2 a_j e^{ikz_j}\frac{e^{ikR_j}}{R_j}
                   +O(\epsilon^2)
\]
with any fixed finite number of spatial derivatives. Here is a direct justification. Represent each outgoing contribution by the solution with its own Dirichlet data $f_j$ on that ball, pulled back to the unit sphere. In spherical harmonics of degree $n$ the radial multiplier for radius $R$ is $h_n^{(1)}(kR)/h_n^{(1)}(k\epsilon a_j)$. For $R$ in any compact interval bounded away from zero this has modulus bounded by $C(\epsilon a_j/R)^{n+1}$, uniformly in $n$. In the explicit outgoing formula
\[
 h_n^{(1)}(x)=(-i)^{n+1}\frac{e^{ix}}x
       \sum_{m=0}^n \frac{(n+m)!}{2^m m!(n-m)!}(i/x)^m
\]
the coefficient of degree $n-b$ divided by the top coefficient is
$2^b n!(2n-b)!/((n-b)!\,b!\,(2n)!)\le1/b!$. After extracting that top term the upper bound is $e^{|x|}$, and at small positive $x$ the lower bound is $1-(e^x-1)>1/2$. This proves the multiplier estimate. The sum of squared absolute harmonics at a point of degree $n$ is $(2n+1)/(4\pi)$ by rotation invariance and normalization. Cauchy–Schwarz gives an $O(\epsilon)$ map from $L^2$ data to values on the compact set, with the nonconstant modes alone $O(\epsilon^2)$. Derivative estimates follow on smaller compact sets by the fixed Helmholtz equation.

The equations $f_j=-p|_{\partial B_j}-v_{\ell}|_{\partial B_j}$ for the other outgoing contribution $v_\ell$ now have cross norms $O(\epsilon)$ in the two unit-sphere spaces. The geometric series solves them and gives $f_j=-e^{ikz_j}+O(\epsilon)$ in $L^2$. The degree-zero multiplier is exactly $\epsilon a_j e^{ik(R-\epsilon a_j)}/R$. This proves the asymptotic, using uniqueness of the outgoing exterior solution. The companion $N$ has the corresponding expansion by integrating its prescribed derivatives from the lower axis on a fixed remote annulus. The point-source calculation of §4 therefore gives
\[
                Y_\lambda/\epsilon\longrightarrow a_1Q_1+a_2 Q_2
\]
in $C^1$ on the chosen disk. The nonzero winding of the boundary and the Jacobian sign persist for all sufficiently small fixed $\epsilon$.

### 6.3. A legal connected obstacle

For that fixed $\epsilon$, join the balls by a smooth axial connector contained, outside the two balls, in the cylindrical tube $\rho\le2\eta$ between the centers. The resulting body contains both open balls. One explicit construction uses $\rho^2<f(z)$ between the two outer poles. On the two outer halves take the spherical functions $f_j(z)=(\epsilon a_j)^2-(z-z_j)^2$. Between centers take a smooth maximum of $f_1,f_2,\eta^2$ which equals the ordinary maximum when the top term leads by at least $\eta^2/2$, lies above the maximum, and exceeds it by at most $\eta^2/2$. Convolve the convex maximum in its three arguments with an even nonnegative mollifier of sufficiently small support for this purpose. This agrees near each center with the correct spherical function. It gives a smooth embedded rotational sphere with strictly positive radius between the outer poles, a connected open body, and connected exterior. The only added region is within the asserted tube. There is no uniform curvature assumption.

We give details of convergence to the disjoint-ball solution to ensure that the simple zero gives an exact test at a positive connector radius. On a fixed large ball containing all bodies strictly inside let $\mathcal T$ be the outgoing Dirichlet-to-Neumann operator of its sphere of radius $R$. The total field, extended by zero in the sound-soft material, satisfies
\[
 \int_{B_R}\big(\nabla U\cdot\nabla\bar v-k^2 U\bar v\big)
        -\langle\mathcal T U,v\rangle_{\partial B_R}
            =\langle\partial_n p-\mathcal T p,v\rangle_{\partial B_R}
\]
for every $H^1(B_R)$ test vanishing in that material.

For clarity the sphere operator is bounded from $H^{1/2}$ to $H^{-1/2}$ and has nonpositive real quadratic form. Indeed its multipliers are $k h_n^{(1)\prime}(kR)/h_n^{(1)}(kR)$. The positive function $P(x)=|x h_n^{(1)}(x)|^2$ is a polynomial $\sum_{j=0}^n b_j x^{-2j}$ by the formula above. With $N_0=n(n+1)$ the radial equation gives
$P'''+4(1-N_0/x^2)P'+4N_0 P/x^3=0$, whence
$b_0=1$ and $b_{j+1}=(2j+1)(N_0-j(j+1))b_j/(2(j+1))$. Thus $P\ge1$, and the real part of the logarithmic derivative of $h_n^{(1)}$ is in $[-(n+1)/x,-1/x]$. The imaginary part is $1/P$ by the Wronskian and normalization at infinity. This proves the stated operator properties by the spherical harmonic norms.

If the $H^1$ norms along $\eta\downarrow0$ were unbounded, normalize to one and take a weakly convergent subsequence, strongly in $L^2$. The limit vanishes in the two balls. Test first with functions vanishing also in a neighborhood of the intervening line segment. They approximate all tests for the two-ball problem. In fact one can first truncate a test to be bounded, then use a radial cutoff zero up to $2\eta$ and one above $\sqrt\eta$, linear in $\log \rho$ in between. Its squared gradient integral over the fixed ball is $O(1/|\log\eta|)$ and dominated convergence handles the other terms. This even removes the entire axial segment of the large ball at vanishing cost. The weak limit consequently solves the homogeneous two-ball exterior problem with the outgoing sphere condition. Uniqueness makes the limit zero. Taking real parts with the normalized field as its own test and using $\Re\langle\mathcal T v,v\rangle\le0$ now contradicts norm one. Thus the norms are bounded, and the same weak limit argument without normalization gives the true two-ball solution. Interior estimates on compact sets away from the two balls and connector give smooth convergence, including on a fixed remote annulus containing the observation disk (take $R$ large enough). Integrating along that annulus from the common lower axis also gives $C^1$ convergence of $Y_\lambda$.

The nonzero winding on the observation circle and the strictly signed Jacobian throughout the disk therefore persist for a sufficiently small **positive** $\eta$. The actual pure projection of this legal body has the claimed simple zero. At that zero the Hessian computed in §5 is definite with the claimed sign. This countertest disproves any general sign exclusion or unqualified minimum principle for the calibrated projection even when its remote residues have exactly the pure form. It does not disprove uniqueness for a strict pair.

### 6.4. The physically fixed residual itself

The same construction also gives either sign of a simple zero for $s=w-1$ in legal pure exteriors. Omit the factor $h+i x_j$ from each $Q_j$. Both displayed leading expansions of $L_0$ and $\Theta$ remain true with the same differentiable errors. Choose the observation angle and the positive weights for this new sum, and use the same small-ball and tube estimates, now for the demodulated scattered part divided by $-\epsilon$. Thus the stationary-point Hessian $\rho\det Dw\,I$ for $S_1$ from N176a attains both definite signs at genuine residual zeros. This last pair of single-body examples need not be the same examples as for any specific finite shift.
