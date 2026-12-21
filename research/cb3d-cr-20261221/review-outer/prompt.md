Run_id: 20261221T103134Z_385aa7912e94. Statement: Prove existence of a single finite pair in the following geometry, using the given plane and no extra incident field in the physical experiment. The materials may be taken **real analytic**, topological balls, with no open surface-of-revolution patch about any line. They have the five-jet (E7) at the transverse circular seam, and the exposed face breaks $J(x,y,z)=(x,-y,z)$. Simultaneously,

* the full chamber Dirichlet spectrum has $\lambda_1<\lambda_2=\lambda_3=1<\lambda_4$,
* the leading real pressure vectors of the true exterior on two arcs have the positive two-direction margin in (O.6), and the real $2\times2$ pairing matrix of the two true pressure quadratures with the normal derivatives on $\Sigma$ of a basis of the complete eigenspace at one is nonsingular,
* the true exterior has no obstruction through order nine but its degree-ten logarithm is nonzero. There is no smooth completion by any other buried wall of the **same envelope** in this single-chamber geometry producing equal complete complex far fields. Prove also the uniform positive lower bound for the auxiliary Robin loss under the explicit priors in O7.

All assertions refer to exact existence. No numerical choice or sign is assumed for the motivating radial trial (T9). The analytic example is the last refinement in O9. The intermediate $J$-symmetric example has a parity obstruction, removed in O8. Positive estimates involving the auxiliary equations can be stated for their $H^1$ solutions. The letter $P$ in (O.11) denotes the pairing matrix. In the pressure and logarithm calculations the indicated model exterior problem is solved on the nonsmooth envelope. The question is an exclusion test for these envelopes, with no assertion of general CB uniqueness.

In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Put $\Phi=-\Im\operatorname{tr} V$. The complete scattered far field is the coefficient of $e^{ir}/(4\pi r)$.. Proof:
# theorem thm:analytic_outer_obstruction

## statement
Prove existence of a single finite pair in the following geometry, using the given plane and no extra incident field in the physical experiment. The materials may be taken **real analytic**, topological balls, with no open surface-of-revolution patch about any line. They have the five-jet (E7) at the transverse circular seam, and the exposed face breaks $J(x,y,z)=(x,-y,z)$. Simultaneously,

* the full chamber Dirichlet spectrum has $\lambda_1<\lambda_2=\lambda_3=1<\lambda_4$,
* the leading real pressure vectors of the true exterior on two arcs have the positive two-direction margin in (O.6), and the real $2\times2$ pairing matrix of the two true pressure quadratures with the normal derivatives on $\Sigma$ of a basis of the complete eigenspace at one is nonsingular,
* the true exterior has no obstruction through order nine but its degree-ten logarithm is nonzero. There is no smooth completion by any other buried wall of the **same envelope** in this single-chamber geometry producing equal complete complex far fields. Prove also the uniform positive lower bound for the auxiliary Robin loss under the explicit priors in O7.

All assertions refer to exact existence. No numerical choice or sign is assumed for the motivating radial trial (T9). The analytic example is the last refinement in O9. The intermediate $J$-symmetric example has a parity obstruction, removed in O8. Positive estimates involving the auxiliary equations can be stated for their $H^1$ solutions. The letter $P$ in (O.11) denotes the pairing matrix. In the pressure and logarithm calculations the indicated model exterior problem is solved on the nonsmooth envelope. The question is an exclusion test for these envelopes, with no assertion of general CB uniqueness.

In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Put $\Phi=-\Im\operatorname{tr} V$. The complete scattered far field is the coefficient of $e^{ir}/(4\pi r)$.

## proof
# True exterior edge coefficients in the reflected circular geometry

All assertions here concern a single local geometry in the model units $k=1$, $d=e_z$. The exterior of the auxiliary union is denoted by $E$. Its boundary is Dirichlet. Its physical total field $Z$ has incident $e^{iz}$ and outgoing scattered part. The reflection $M$ changes $x$ to $-x$ and preserves $E$ and the incidence. Uniqueness gives $Z\circ M=Z$. Only this symmetry, the field equation, $H^1$ locally up to the boundary and the two Dirichlet traces enter the local expansion. Its free coefficients must be read from the specified physical $Z$.

## Theorem E

Use $z+iy=\rho e^{i\theta}$, $b>0$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Near the entire circle $u=a=0$ suppose
$$
 E=\{a>h(u,\theta),\ u>h(a,\theta)\},
 \qquad h(0,\theta)=h_u(0,\theta)=0.
$$
The two faces are obtained by taking equality in one inequality at a time. Only nonnegative arguments of $h$ on the faces are needed. Use any smooth extension across argument zero when writing the inequalities. Let $h$ be smooth. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad \xi=t+ix=r e^{i\varphi},\qquad
 L(t)=1+(b+t)^{-2}(\partial_\theta^2+1/4).
$$
Use the branch about the positive real axis. The positive-$x$ face is $\xi=e^{i\pi/4}(u-ih(u,\theta))$. On the negative face $\Sigma$ use the reflected expression. In these coordinates
$$
 (\partial_t^2+\partial_x^2+L(t))W=0.                         \tag{E1}
$$
Indeed $\partial_\rho^2+\rho^{-1}\partial_\rho$ conjugates to $\partial_t^2+1/(4\rho^2)$. This retains both circular curvature and all azimuthal modes.

For each integer $N\ge 1$ the actual field admits a finite expansion
$$
 W=\sum_{m=2}^N r^m P_m(\varphi,\theta,\log r)
       +O_{\rm ann}(r^{N+1/2}).                              \tag{E2}
$$
Here $P_m$ is even in $\varphi$, smooth in both angles up to and a little beyond the two limiting sides, polynomial in its last variable and complex valued. The remainder estimate holds for every fixed finite number of applications of $r\partial_r,\partial_\varphi,\partial_\theta$, on the true closed sector at positive radii, uniformly around the circle. The only possible new free amplitudes are one complex smooth periodic function at each
$$
 m=2,6,10,\ldots.
$$
Given all lower orders, the freedom at $m$ adds $c_m(\theta) r^m\cos(m\varphi)$ locally. Fix the other terms at such $m$ by setting their coefficient at $\varphi=0$, log degree zero, equal to zero. This is a normalization of local particular solutions. The physical choice of $c_m$ is unique.

Until the first nonzero obstruction all terms can be taken as ordinary homogeneous polynomials in $(t,x)$. The following algorithm includes the order of the first obstruction. Write $D_l$ for the known polynomial at degree $l$, with $D_0=D_1=0$. Set $L_j=[t^j]L(t)$. Form the unique even polynomial $D_m^*$ of degree $m$, zero at $x=0$, satisfying
$$
 \Delta_{t,x}D_m^*=-\sum_{j+l=m-2}t^j L_j D_l .              \tag{E3}
$$
Use the accumulated trace
$$
 T_m=[u^m]\left(D_m^*+\sum_{l<m}D_l\right)
       \bigg|_{(t,x)=((u+h)/\sqrt2,(u-h)/\sqrt2)}.           \tag{E4}
$$
For $\cos(m\pi/4)\ne0$ set $D_m=D_m^*-(T_m/\cos(m\pi/4))\Re(\xi^m)$. Here $\Re$ acts on the indicated monomial alone. For $m=2\bmod 4$ set $D_m=D_m^*+c_m\Re(\xi^m)$ and include the additional term
$$
 \frac{4T_m}{\pi\sin(m\pi/4)}
 r^m\{\log r\cos(m\varphi)-\varphi\sin(m\varphi)\}.          \tag{E5}
$$
If $T_m=0$, continue the polynomial algorithm. Otherwise higher terms use the logarithmic recurrence below. In particular, through the first such $m$,
$$
 c_m(\theta)=\lim_{t\downarrow0}t^{-m}
 \left(W(0,t,\theta)-\sum_{l<m}D_l(t,0,\theta)
 -\frac{4T_m}{\pi\sin(m\pi/4)}t^m\log t\right).              \tag{E6}
$$
The arguments on $W$ here are $(x,t,\theta)$. Changing the length inside the logarithm affects only the convention for the regular coefficient at and after that order.

Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.

## Uniform estimates and dependence

All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with (E7). The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients are $b^2c_2,b^6 c_6$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

More generally, for $N\ge6$, graph bounds in $C_u^N C_\theta^{j+2N+6}$ (all the indicated mixed derivatives) give the same conclusions for every extracted coefficient through order $N$. This includes the log degree zero free coefficients even in the presence of lower logarithms. The graph jets beyond order one need not be fixed for this estimate. The analytic dependence requires the $H^1$ pullback in the actual collar chart used below. The remainder estimate at this regularity is in scaled transverse $H^2$ with $H^{j+1}$ angular regularity.

## Proof of the expansion

### Flattening and strip estimates

Set
$$
 u=U+h(A,\theta),\qquad a=A+h(U,\theta),\qquad U,A>0.
$$
This map is a diffeomorphism in a uniform collar. Its transverse Jacobian is the identity plus $O(R)$, $R=(U^2+A^2)^{1/2}$. For example the difference $a-h(u,\theta)$ is $A+O(A^2)$, and the other difference is $U+O(U^2)$. Reflection swaps $U,A$. Set
$$
 ((U+A)+i(U-A))/\sqrt2=R e^{i\psi},\qquad
 w=-\log R,\qquad |\psi|<\pi/4.
$$
Write $\widetilde W$ for the pullback. In these variables the PDE takes the form
$$
 (\partial_w^2+\partial_\psi^2)\widetilde W
       ={\cal E}\widetilde W .                              \tag{E9}
$$
The operator on the right has order at most two in $w,\psi,\theta$, with coefficients $O(e^{-w})$. To see this, multiply the flattened nondivergence equation by $R^2$. Transverse second derivative errors have coefficients $O(R)$ before scaling, mixed and pure $\theta$ coefficients are bounded, and first derivative coefficients are bounded. Each transverse derivative costs $R^{-1}$ in passing to $w,\psi$, while $R^2\Delta_{U,A}=\partial_w^2+\partial_\psi^2$. The coefficient bounds hold also after any fixed number of scaled derivatives in the smooth setting and for $\partial_\theta^l$, $l\le j+2N+4$, in the finite version. A pulled back inhomogeneity in (E1) is multiplied by $R^2$.

Here are details of the initial regularity estimates used in (E9).

1. In the Cartesian variables $U,A,\theta$, use the divergence form obtained by changing variables in (E1) in its weak form. Its principal matrix is uniformly positive, the Jacobian and its inverse are bounded, and all lower terms are bounded. Interior cutoffs can meet both faces because the Dirichlet data are zero. For nested smaller collars one obtains
$$
 \|\partial_\theta^l\widetilde W\|_{H^1}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}.   \tag{E10}
$$
Indeed apply one periodic difference quotient to the equation for the derivative of order $l-1$. The coefficient differences in commutators through order $l$ are bounded, multiplying gradients or values of lower derivatives. For terms already containing a coefficient derivative, a new quotient on the field uses at most order $l-1$ in $H^1$. Test by the new quotient times a squared radial cutoff, conjugating the quotient. Ellipticity and Cauchy's inequality absorb half the localized gradient energy. The remaining $L^2$ norm of that quotient is bounded by the previous $H^1$ norm. Taking weak limits gives (E10), including the zero traces. This uses at most $l+1$ angular derivatives of $h$ and proves (E10) through $l=j+2N+5$ in the finite version. The same estimate holds on small complex parameter balls by taking real parts, since accretivity persists there.

2. The transverse energy in (E10) becomes the integral of the squared $w,\psi$ derivatives in $dw\,d\psi\,d\theta$. Poincaré in $\psi$ supplies the unweighted $L^2$ norm of the field. We use $H^d_\perp H^l_\theta$ on strips of length one in $w$, with $d$ derivatives in $(w,\psi)$, $l$ in $\theta$, and mixed derivatives included. On each strip far enough down the collar,
$$
 \|\widetilde W\|_{H^2_\perp H^l_\theta}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}
       \qquad(0\le l\le j+2N+3) .                           \tag{E11}
$$
For clarity, isolate the divergence operator in the two transverse variables on a strip enlarged by a fixed amount. It is uniformly elliptic with bounded Lipschitz coefficients. Mixed terms, pure angular terms and first order terms are in $L^2$ by step 1 after expanding derivatives. One can obtain the divergence form directly on each strip by writing transverse second derivatives of (E9) in divergence form and transferring first derivatives to the right. For almost every $\theta$ the transverse Dirichlet equation then holds weakly. A local estimate on the strip follows by taking a $w$ difference quotient and testing with the negative backward quotient of the cutoff-squared times that quotient. The source pairs with an $L^2$ function bounded by a constant times the localized gradient of the quotient plus the old $H^1$ norm. The matrix commutator is bounded by its Lipschitz constant times this same expression times the old gradient norm. Absorption bounds $\partial_w\nabla_\perp\widetilde W$, and the equation with nonzero $\partial_\psi^2$ coefficient supplies the last second derivative. Integrate in $\theta$. For $l>0$ repeat on the differentiated equation by induction in $l$, using the just established transverse second derivatives at lower orders in all commutators. At most $l+2$ angular derivatives from step 1 are used. In the smooth case the argument gives all higher transverse derivatives as well. Specifically, differentiate tangentially in $w$, use the same estimate with differentiated source, and solve for derivatives with two or more $\psi$ factors successively from the equation. For the mixed terms it suffices to have lower transverse order with additional angular derivatives, known by induction for every angular order. Use nested strips of fixed enlarged width at each finite step.

These proofs also give the usual constant-coefficient strip estimate used below, with a bound in $H^2_\perp H^l_\theta$ by the $L^2_\perp H^l_\theta$ norms of the solution and source on a larger strip, for zero face traces. In this case a cutoff energy test first controls the transverse $H^1$ norm. All angular derivatives commute. The proof by differentiation works for higher transverse regularity with corresponding source bounds.

### Extraction on the straight strip

Let $v$ be even, zero on the two faces, with finite unweighted strip energy and $L^2$ norm on a half-strip $w>w_0$. Suppose
$$
 (\partial_w^2+\partial_\psi^2)v=F,\qquad
 \|F\|_{L^2_\perp H^l_\theta([w,w+1])}=O(e^{-\delta w})
$$
for $\delta>0$ different from all $\nu=2+4p$, $p=0,1,\ldots$. Then after moving $w_0$ in a fixed amount,
$$
 v=\sum_{\nu<\delta} e^{-\nu w}d_\nu(\theta)\cos(\nu\psi)
                       +O(e^{-\delta w})                     \tag{E12}
$$
in $H^2_\perp H^l_\theta$ on unit strips. We assume the angular regularity through $l$ in the energy bound as obtained above. The coefficient norms are controlled by the source bound and the energy near $w_0$.

Indeed the normalized cosines are the even Dirichlet basis. For frequency $\nu$ take the particular solution
$$
 -\frac1{2\nu}\int_{w_0}^\infty
      e^{-\nu|w-\lambda|} F_\nu(\lambda,\theta)\,d\lambda.
$$
The complementary growing solution is excluded by square integrability. For $\nu<\delta$, extract the multiple of $e^{-\nu w}$ obtained by integrating $e^{\nu\lambda}F_\nu$ all the way to infinity in the past part. Both remaining tails are $O(e^{-\delta w})$ by Cauchy on unit intervals and a convergent geometric sum. For the frequencies above $\delta$ use the operator norm bound $C e^{-\nu_*|w-\lambda|}$ on their joint convolution kernel with $\nu_*=\min\{\nu>\delta\}$. This gives the same remainder bound at once in $L^2_\psi H^l_\theta$. The decaying homogeneous terms have coefficients controlled at an initial section by the $H^1$ strip bound and the particular solution there. The high homogeneous terms therefore decay at least as fast as $e^{-\nu_* w}$ up to an initial shift. Apply the preceding constant-coefficient estimate to the remainder. Higher regularity follows with analogous source bounds. This argument is linear and continuous in the indicated norms.

### Physical rather than flattened coefficients

Write $q_0=\log r$ for the formal log variable in this paragraph. Assume degrees below $m$ have been found. Compute the uncancelled coefficient $F_{m-2}(\varphi,\theta,q_0)$ of degree $m-2$ in the left side of (E1), and the coefficient $G_m(\theta,\log u)$ of degree $m$ in the positive face trace, using all known terms. Reflection gives the same trace coefficient on the other face. We need a polynomial in $q_0$ satisfying
$$
 \{(\partial_{q_0}+m)^2+\partial_\varphi^2\}P_m=-F_{m-2},
 \qquad P_m(\pm\pi/4,\theta,q_0)=-G_m(\theta,q_0).
                                                               \tag{E13}
$$
Indeed on that graph $r/u=1+O(u^2)$ and $\varphi-\pi/4=O(u)$. Subtract the constant-in-$\varphi$ lift of the boundary values. On the orthogonal complement of the possible Dirichlet kernel, start with the highest log coefficient and invert $\partial_\varphi^2+m^2$ with zero boundary values and even symmetry, then proceed downwards. When a kernel is present, the projected equation is instead $(2m\partial_{q_0}+\partial_{q_0}^2)p=f$ on polynomials. For $m>0$ this is surjective with the constant free, as follows by integrating once and triangular inversion of $2m+\partial_{q_0}$. The solutions extend smoothly a little past both endpoints by the ordinary differential equation. In fact their angular factors are analytic in $\varphi$ on a common neighborhood for any fixed finite truncation by induction in (E13). They are finite sums of fixed analytic angular factors times functions of $\theta$ and powers of $q_0$. Choose the free constant initially by the zero center convention above.

If the lower terms are polynomials in $(t,x)$, (E3) is solved by determining successively the $x^2,x^4,\ldots$ coefficients, so the polynomial exists uniquely. The missing even harmonic is a multiple of $\Re(\xi^m)$, with trace coefficient $\cos(m\pi/4)$. The expression inside (E5) including $r^m$ is harmonic by differentiation of $r^\lambda\cos(\lambda\varphi)$ in $\lambda$ at $\lambda=m$. Its trace coefficient is $-(\pi/4)\sin(m\pi/4)$ at the resonant degree. This proves the stated formulas for the particular terms and their signs.

It remains to prove that this construction actually expands $\widetilde W$. For $m=0$ apply (E12) with $\delta=1/2$ to (E9) using (E11). There is no term to extract and the remainder is $O(R^{1/2})$. For $m=1$ the same argument gives $O(R^{3/2})$. Suppose after order $m-1$ the remainder is $O(R^{m-1/2})$ in the strip norms. Subtract the pulled back particular solution $r^mP_m$ in (E13) as well. Call the resulting remainder $v_*$. It still has this last bound. The scaled equation (E9) for $v_*$ has right side
$$
 {\cal E}v_*+O(R^{m+1}(1+|\log R|)^K)
             =O(R^{m+1/2})                                  \tag{E14}
$$
in the source norms, for a finite $K$. The first equality follows by cancellation of the physical equation through degree $m-2$ before pulling back and multiplying by $R^2$. The two traces of $v_*$ coincide and are $O(R^{m+1}(1+|\log R|)^K)$ with their scaled derivatives. Subtract this exact trace extended constantly in $\psi$. The lifted function and its two transverse derivatives have the latter bound, so the new zero-trace equation still has source $O(R^{m+1/2})$.

Apply (E12) at $\delta=m+1/2$. No terms with $\nu<m$ can occur, by the old remainder bound. For $\nu=m$ the extracted term is
$$
 d_m R^m\cos(m\psi)=d_m r^m\cos(m\varphi)+O(R^{m+1}).
$$
Thus we obtain exactly the allowed free term, including its true physical normalization. The lift and this replacement error enter the remainder. This proves the induction. In the smooth setting one can use arbitrary finite orders of strip estimates in this induction, since the indicated smooth source bounds follow from the preceding remainder estimates with two more derivatives. Sobolev embedding on fixed-width strips and the uniform changes of variables yield (E2) in the stated pointwise sense.

For the finite version keep $H^2_\perp H^{l_m}_\theta$ after step $m$, with $l_m=j+2N+1-2m$. The loss of two angular derivatives in (E14) is covered by the preceding bound, starting from (E11). In (E13) the source uses physical terms of degrees at most $m-2$, with two angular derivatives. The trace uses terms through $m-1$, without angular derivatives. Hence the particular solution still has at least $l_m+2$ angular derivatives before (E14). The trace remainders use at most the Taylor polynomial of $h$ through degree $N-1$. Indeed the first nonzero field degree is at least two. Replacing $h$ by that polynomial in the face trace creates an error $O(R^{N+1}(1+|\log R|)^K)$ since the wall derivative of each field term starts at degree at least one up to log factors. The same bound holds under up to two applications of $R\partial_R$, by Taylor's estimate for $h$ and its first two derivatives. This proves all claimed finite bounds. For the center limits, the $H^2_\perp$ bound gives transverse point evaluation on a strip into the indicated angular Sobolev space.

For analytic families, complexify locally in the parameter. The equation in the fixed chart, its zero traces and reflection continue as identities from the real family. The estimates above persist on a sufficiently small ball with uniform coefficient bounds and accretivity. For complex graphs the substitutions for $r/R$, $\log(r/R)$ and $\varphi-\psi$ are interpreted by the local analytic formulas near $1,0,0$ respectively, with the square root of the sum of squares in the complexified real coordinates. The harmonic polynomial convention uses $(\xi^m+(t-ix)^m)/2$. The analytic angular extensions just proved make all finite substitutions valid on a sufficiently small collar. The residual identities persist there, or follow directly by the same chain rules. Thus the extracted coefficients are locally bounded in the stated norms also for complex parameters.

Here is one explicit analytic extraction argument. After the lower degrees and the particular term have been subtracted, project the pullback onto $\cos(m\psi)$ at resonant $m$, multiply by $e^{mw}$ and average over a unit strip going to infinity, dividing by the squared angular basis norm. The averages converge to $d_m$ uniformly on the parameter ball with error $O(e^{-w/2})$ in $H^{l_m}_\theta$. For each fixed strip they are holomorphic into $L^2_\theta$ by the $H^1$ family hypothesis and induction. Their limit is holomorphic into $L^2_\theta$ and locally bounded into $H^{l_m}_\theta$. This gives holomorphy into the latter space too. Indeed apply the one-variable Cauchy estimates along every parameter line to finite Fourier projections, in the stronger norm, then pass to the supremum of the projections. The Taylor coefficients have the same bounds in the stronger norm and are continuous homogeneous polynomials by polarization. The series converges there on each smaller ball. This proves the assertion.

### Pressure and the zero test

On $\Sigma$, one has $\varphi=-\pi/4+O(r)$ and the unit normal into $E$ is the positive angular unit vector up to $O(r)$. In the geodesic collar $r=s+O(s^2)$ and the physical azimuth differs smoothly from its initial value by $O(s)$. Normal differentiation of the factor between $W$ and $Z$ contributes zero times the Dirichlet trace. At leading degree $W=c_2(t^2-x^2)=2c_2ua$ up to higher orders. In (E5) at $m=10$, the normal angular derivative of $\cos(10\varphi)$ has factor $-10\sin(-10\pi/4)=10$ before division by $r$. This proves (E8), including the sign, with the differentiated remainder controlled by (E2).

For equal far fields, Rellich uniqueness gives equality of the two physical totals on the connected exterior $E$ of the union. The restrictions there have zero Dirichlet trace on both open faces and belong locally to $H^1$ up to the edge. By exterior Dirichlet uniqueness they agree there with $Z$. The total for $A$ is smooth up to the complete smooth wall of $A$ by Dirichlet boundary regularity. Its normal derivative along the smooth face $\Sigma$ therefore has a one-sided smooth extension to the edge. This contradicts (E8) at any point with $T_{10}\ne0$, by Taylor's theorem through degree nine in $s$. No continuation of the solution through an entire difference room is used.


# The prescribed five-jet, the actual tenth obstruction and higher triangular terms

Use the coordinates and normalizations of Theorem E. This chapter also gives the elementary geometric checks for the radial trial in part four of the stage question. It keeps the trial separate from any modified exterior.

## Local construction

Take the analytic even comparison field $T/\sqrt b$ independent of $\theta$ with the prescribed Cauchy data (MT, rooms-04, PC11). The local analytic equation is solved by Cauchy–Kowalevski at the noncharacteristic plane $x=0$. Only a finite polynomial calculation is needed here. If $D_n=\sum_j p_{n,j}t^{n-j}x^j$, the recurrence at even $j\ge2$ is
$$
 p_{n,j}=-\frac{(n-j+2)(n-j+1)p_{n,j-2}
             +\sum_{k=0}^{n-j}L_k p_{n-2-k,j-2}}
                     {j(j-1)}.                               \tag{T1}
$$
All odd $j$ are zero and missing lower terms count as zero. For the Cauchy data use
$$
 p_{2,0}=1/2,\qquad p_{4,0}=1/(4b^2)-(1+1/(4b^2))/24
$$
and all others zero. The leading term is $ua$. Substitute $a=u\eta$ and divide by $u^2$. The resulting analytic equation has derivative one in $\eta$ at $(0,0)$ and therefore defines the analytic sheet through the $u$ axis. At trace degree $n$ its new coefficient $h_{n-1}$ has multiplier one from $ua$. For the trace through degree six the successive residuals are
$$
 h_2,\quad h_3-1/(4b^2),\quad h_4+\sqrt2/(192b^3),\quad
 h_5-1/(120b^2),                                              \tag{T2}
$$
each evaluated after setting the earlier residuals to zero. One direct check is to insert
$$
 H_3=1/2,\quad H_4=-1/48,\quad H_5=B_0/30,\qquad
 B_0=b^2,\quad y_0=u/(\sqrt2 b),\quad
 H=h/(\sqrt2 b)=\sum H_i y_0^i.
$$
Then $t/b=y_0+H$, $x/b=y_0-H$. For the comparison field divided by $b^2$ the scaled center coefficients required by the traces at orders $3,4,5$ are $0,1/4-(B_0+1/4)/24,0$ with center coefficient $1/2$ at order two. With these values the order six trace vanishes. This follows by (T1) and is reproduced in the last checks of the script **edge-ten.py**. The triangular multiplier one proves (T2) and determines the five-jet without making any assignment to the actual sixth center coefficient.

## The physical recurrence

From now on take the actual exterior $W=\sqrt{\rho/b}Z$ and write $c=c_2$, $d_6=c_6$. All lower obstructions can be tested without dividing by $c$. Under (E7), at resonant degree $m=2\bmod4$ suppose the lower resonances have been made compatible. Vary the free center coefficient $c_m$ by a smooth complex $C$ at fixed graph, keeping all preceding data fixed. For $n=m+4$ one has the exact variation
$$
 \Delta T_n=
 \sigma\,\frac{m(m-2)(m+6)}{120 b^2(m+1)(m+3)}\,C,
 \qquad \sigma=\sin(m\pi/4).                                  \tag{T3}
$$
These are changes of the local algebraic recurrence. The physical free coefficients themselves are determined by the radiation problem. Equation (T3) describes how that true choice enters the obstruction.

To verify (T3), abbreviate $Y=\partial_\theta^2+1/4$, $L_0=1+b^{-2}Y$, $L_1=-2b^{-3}Y$, $L_2=3b^{-4}Y$. The changes at degrees $m$ and $m+1$ are $C r^m\cos(m\varphi)$ and zero. At degree $m+2$ the change is
$$
 r^{m+2}\left[
       -\frac{L_0 C}{4(m+1)}\cos(m\varphi)
                 +m h_3 C\cos((m+2)\varphi)\right].
$$
Indeed the trace correction of the first harmonic at this degree is $\sigma m h_3 C$, while $\cos((m+2)\pi/4)=-\sigma$. The degree $m+3$ change will have no effect at $m+4$ because $h_2=0$. At degree $m+4$ invert the Laplacian against $-L_0$ times the displayed degree $m+2$ term and $-L_2 t^2$ times the degree $m$ term. For a source at angular frequency $j$ the inverse denominator is $(m+4)^2-j^2$. Only frequencies $m+2,m-2$ contribute to the trace. In $t^2 r^m\cos(m\varphi)$ they have coefficients $1/4,1/4$. The two denominators are $4(m+3)$ and $12(m+1)$, with cosine trace factors $-\sigma,\sigma$. The trace changes from degrees $m,m+2$ are $\sigma m h_5 C$ and $-\sigma m h_3 L_0 C/(4(m+1))$. The sum is
$$
 \sigma m \left[
 h_5 C-\frac{h_3 L_0 C}{2(m+1)(m+3)}
                 +\frac{L_2 C}{24(m+1)(m+3)}\right],
$$
giving (T3) by cancellation of $Y$. In particular $T_2=T_6=0$ for arbitrary $c$ since at $m=2$ the operator vanishes and the lower equations are linear homogeneous. For $m\ge6$ the operator is an invertible scalar. This agrees with PC2 and PC12 of MT, rooms-04. In that notation $\alpha=0$, $d=h_3=1/(4b^2)$, $E=0$, $\mu=h_5=d/30$ and $\lambda_m=(m+1)(m+3)$. The trace multiplier here equals the PC12 multiplier $2b^2d(\lambda_m/15-1)$ times $\sigma m/(4b^2\lambda_m)$. We have computed it directly in the physical harmonic and center convention of (E3)–(E6). Thus at every subsequent resonance it is the **preceding** physical free coefficient that has to take a specified value. Formal solvability from PC12 gives no such equality for the outgoing field.

## Complete formula at degree ten

Use dimensionless functions
$$
 A_0=b^2 c,\qquad L=b^6 d_6,\qquad H_j=(\sqrt2 b)^{j-1}h_j.
$$
For compactness in the next display only put $A=A_0$, $B=B_0$, $K=H_7-2H_6$. Primes are $\theta$ derivatives. We obtain
$$
\begin{aligned}
 32 b^{10} T_{10}
  ={}&A\left(-\frac{143}{51840}+\frac{2881}{15120}B
              -\frac{407}{14175}B^2+\frac{2}{567}B^3\right)\\
    &+A''\left(\frac1{48}-\frac{158}{945}B+\frac4{567}B^2\right)
           +A''''\left(\frac1{405}+\frac2{567}B\right)\\
    &+ A\left(4H_9+\frac{H_6}{18}-\frac{1+4B}{9}H_7\right)
       +\frac{2 A K''+4 A' K'-4 A''K}{9}
       -\frac{128}{105} B L .                                \tag{T4}
\end{aligned}
$$
In particular the coefficient on $d_6$ in $T_{10}$ is $-4/(105 b^2)$. Denote by $T_{10}^{(0)}$ the expression at $d_6=0$ with the actual $c$. The order-ten compatibility equation is
$$
             d_6=\frac{105 b^2}{4}\ T_{10}^{(0)}.              \tag{T5}
$$
It holds exactly when the logarithm at that degree vanishes. The true logarithm coefficient is $4T_{10}/\pi$ in $W$, including its phase. For $\sqrt\rho\, Z$ every field coefficient is multiplied by $\sqrt b$.

To reproduce the full algebra of (T4), work in $t/b,x/b$. In (T1) replace $L_k$ by $(-1)^k(k+1)Y+\mathbf1_{k=0}B_0$. Start at each degree with center coefficient zero. The provisional trace at degree $n$ is exactly
$$
 \sum_{\ell\le n,\ j\ {\rm even}}p_{\ell,j}
        [y_0^n](y_0+H)^{\ell-j}(y_0-H)^j .
$$
Only $H_i$ through $i=n-1$ can occur. The trace divisor for a new center harmonic is $\sum_{j\ {\rm even}}\binom nj (-1)^{j/2}$, since its value is taken at $(1,1)$. If this is nonzero take the negative provisional trace divided by that divisor, otherwise retain $A_0$ at degree two and $L$ at degree six. For the degree-ten provisional trace divide by $(\sqrt2 b)^{10}=32b^{10}$. These finite sums are an alternative exact expression for (T4). The script **edge-ten.py** evaluates them over rational polynomial coefficients including the angular product rule. Its output **edge-ten.txt** gives all the center values and the unscaled trace before division. The center printed at degree ten is the provisional zero and carries no physical assignment.

## Direct graph term and the effect of recalculating the exterior

For $n=10,14,\ldots$ with all previous resonances compatible fix the previous free coefficients and change just
$$
 \Delta h_{n-4}=s_0,\qquad\Delta h_{n-3}=f,\qquad
 \Delta h_{n-2}=e_0,\qquad\Delta h_{n-1}=g.
$$
These high coefficients cannot disturb a lower resonance at fixed free data. Then
$$
\begin{aligned}
 \Delta T_n={}&2cg+\frac{L_0(cf)}{2(n-1)}-\frac{f L_0 c}{6}\\
 &+(2n-16)h_4 c s_0+
 \frac1{\sqrt2}\left[\frac{L_1(c s_0)}{2(n-1)}
                         -\frac{s_0 L_1 c}{6}\right].         \tag{T6}
\end{aligned}
$$
To prove this, $D_2=2cua$, $D_3=0$, and
$$
 D_4/r^4=-\frac{L_0 c}{12}\cos(2\varphi)+2h_3 c\cos(4\varphi).
$$
Its $a$ derivative at $a=0$ is $-u^3L_0 c/6$. Similarly (E3) with source $-t L_1 D_2$ gives
$$
 D_5/r^5=-\frac{L_1 c}{32}\cos(3\varphi)
          -\frac{L_1 c}{48}\cos\varphi
          +(2\sqrt2 h_4 c+L_1 c/96)\cos(5\varphi).
$$
Its $a$ derivative there is $u^4(-10h_4 c-L_1 c/(6\sqrt2))$. For $D_4$, the correction to this derivative from moving to the old face has order at least five in $u$. These are all direct contributions together with $2cg$, since the new powers are at least $n-4$ and products of two such changes start above $n$.

Write $\tau=\sin(n\pi/4)$. The earliest changes to the field polynomials are
$$
 \Delta D_{n-3}=-2\sqrt2\tau c s_0\,\Re(\xi^{n-3}),\qquad
 \Delta D_{n-2}=-2\tau c f\,\Re(\xi^{n-2}).
$$
Indeed the harmonic divisors are $\tau/\sqrt2$ and $\tau$. The trace change of the former at degree $n$ is $2(n-3)h_4 c s_0$ by its angular derivative. The latter contributes zero there since $\sin((n-2)\pi/4)=0$. Degree $n-1$ cannot contribute by $h_2=0$, in particular $e_0$ is absent. For the degree $n$ equation the new source is
$$
             -L_0\Delta D_{n-2}-t L_1\Delta D_{n-3}.
$$
Only its angular frequency $n-2$ contributes to the trace, as $\cos((n-4)\pi/4)=0$. The factor from inversion and tracing is $\tau/(4(n-1))$. Adding these changes gives (T6).

In particular, writing $\omega=\Im(\bar c c')$, $\widehat f=f-\sqrt2 s_0/b$ and taking real wall coefficients gives
$$
 \Im(\bar c\,\Delta T_n)=
 \frac{\omega\widehat f'-(n-4)\omega'\widehat f/6}{(n-1)b^2}. \tag{T7}
$$
No extra real phase is available from the direct $s_0$ term. The transverse equation (T7) degenerates at zeros of the Wronskian. This calculation alone gives no surjectivity there.

For actual changes of the exterior use the full chain rule. At fixed $b$ and fixed (E7), let $\mathcal B_h c=T_{10}^{(0)}$ in (T4). Along a differentiable family with differentiable fixed-chart physical pullback, the linearized value is
$$
 \dot T_{10}=(\dot{\mathcal B}_h)c
       +\mathcal B_h\dot c-\frac4{105b^2}\dot d_6.             \tag{T8}
$$
Here $(\dot{\mathcal B}_h)c$ is precisely (T6) at $n=10$ for the wall velocities, while $\dot c,\dot d_6$ are derivatives of the actual exterior center values. For analytic pullbacks this follows directly from Theorem E. For $C^1$ pullbacks with smooth spatial control the same estimates apply to differences and their first derivatives by the linear strip construction. More explicitly one may apply the analytic argument to the local solution map taking both the graph and outer cutoff data as inputs. On a sufficiently thin fixed flattened collar with zero traces on its sides and ends, the local divergence form is coercive by transverse Poincaré. Multiply the pulled back field by a fixed radial cutoff equal to one near the edge and vanishing before the outer end. The commutator with the differential operator is a bounded analytic map of the graph and an $H^1$ input into $H^{-1}$ supported away from the edge, using the weak divergence form. Inversion by a local Neumann series gives an analytic $H^1$ family agreeing near the edge with the original field at the prescribed inputs. Theorem E thus applies on the smaller collar. Take the input even and with both face traces zero, which is preserved by the fixed chart. Composition with a $C^1$ family proves the claim. The same argument gives a uniform local Lipschitz estimate on bounded small neighborhoods. In particular, a far-cap displacement leaves only the last two terms of (T8). Ignoring those terms for a fixed actual displacement would give only a partial derivative.

## The finite radial trial

On the profile above write $r_0=R_0/b$. Then
$$
 r_0^2=1+2y_0+2H+2y_0^2+2H^2,\qquad
 v=(y_0-H)/r_0 .
$$
To check the conversion put $w=r_0^2-1$ and use $\log r_0=\frac12\sum_{j=1}^5(-1)^{j+1}w^j/j$ and $r_0^{-1}=\sum_{j=0}^5\binom{-1/2}{j}w^j$ modulo $y_0^6$. Subtract the current residual coefficient at degree $j$ times $v^j$, successively for $j=1,\ldots,5$, since $v=y_0+O(y_0^2)$. The coefficients, also obtained by **edge-ten.py**, give
$$
 P_5(v)=v+v^2+\frac{11}{6}v^3+\frac{95}{24}v^4+
                   \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Consider the material interior to the radial graph
$$
 R(\omega)=b\exp\left(\frac{P_5(v)}{1+(2v)^6}
                +\frac{v^7}{2}+v^6 f(\omega)\right),
 \quad f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10,
 \qquad v=\omega_x.                                         \tag{T9}
$$
It is positive and real analytic on the sphere, including the poles. The first five coefficients are unchanged. The map between its logarithm and the wall graph has an invertible linear change at the seam by $v=y_0+O(y_0^2)$ and the nonzero radial component of the normal. Thus the actual graph satisfies (E7). The degree-six angular part is nonconstant since $f$ is nonconstant at $v=0$, and its multiplier at fixed $u$ is nonzero. For instance at the seam radial displacement $\delta R$ at fixed direction changes $a$ by $\delta R/\sqrt2$, with no adjustment from the leading slope $h_u(0)=0$.

The reflection $M$ preserves $f$. The odd part of the displayed exponent is strictly positive for $v>0$, so $R(\omega)>R(M\omega)$ on that hemisphere. Both bodies are smooth embedded radial balls with connected one-sided full walls and connected exteriors. The room between the two radii in $v<0$ has positive volume and is connected, being parametrized by the open hemisphere times the open interval. It has exactly the two smooth faces of the question and the circle seam. The common fluid above the larger radius is connected. The two walls have orthogonal normal directions there by (E7).

No open patch of this analytic trial can be rotational about any line. If a rotation generator is tangent on an open patch of the wall, its scalar product with the analytic normal vanishes everywhere by analytic continuation. In coordinates $(x,Y)$ with $Y=(y,z)$ the generator is of the form
$$
   (\alpha+w\cdot Y,\ \beta-xw+K_0Y),\qquad K_0^\top=-K_0 .
$$
The wall in a collar is $\rho=b+x+O(x^3)$, with angular dependence only from order six. At $x=0$ tangency gives $\beta\cdot n=\alpha+b w\cdot n$ for every planar unit vector $n$, hence $\alpha=0$, $\beta=b w$. Differentiate the tangency condition in $x$ at fixed angle. This gives $-w\cdot n=w\cdot n$ since $\rho_{xx}=0$ there and the angular derivative term is $O(x^6)$. Thus $w=0$. The remaining planar rotation would require angular independence, already contradicted at order six. This proves the claim for both reflected walls and both open exterior faces.



# A real outer pressure test with the complete chamber doublet

## O1. Scope

Use model units $k=1$, $p=e^{iz}$ and the involutions $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$. The edge variables are
$$
 z+iy=\rho e^{i\theta},\quad t=\rho-b,\quad
 u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2 .
$$
The material $A$ is on the side $a<H(u,\theta)$, $B=MA$. We use precisely the five-jet
$$
 H_5^{\rm fix}=\frac{u^3}{4b^2}-\frac{\sqrt2\,u^4}{192 b^3}+\frac{u^5}{120b^2}.
$$
Here and below $h_i=[u^i]H$ are ordinary power coefficients. The common unbounded fluid has a right angle, bounded locally by the positive arm and its reflection. Its total field is $Z$ with unit incident coefficient. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad c=[t^2]W(0,t,\theta),\qquad d_6=[t^6]W(0,t,\theta),
 \qquad \omega=\Im(\overline c\,c').
$$
We use the *actual* exterior coefficients. Primes on circle functions indicate $\partial_\theta$. We use the edge expansion chapter for the existence and estimates of these coefficients, for the automatic compatibility in degree six and for the degree-ten obstruction $T_{10}$. In particular the leading term is $2cau$, and a change of $h_9$ alone by $g$ at fixed $c,d_6$ changes $T_{10}$ by $2cg$. The equation with a nonzero $T_{10}$ has a nonremovable logarithm in degree ten. The estimates used below are continuous control of $c,d_6$ through any fixed angular order from the local pulled-back field in $H^1$ and the graph through six radial derivatives and sufficiently many angular derivatives. A scaled version at wave number zero follows from the identical estimates with the bounded zeroth-order coefficient $b^2$ in the scaled equation. We specify the pullbacks below.

**Theorem O.** There exist finite, $J$-symmetric, smooth one-seam pairs as above with the following properties simultaneously.

* Each material is a topological ball with embedded connected smooth boundary and connected exterior. The chamber $Q=B\setminus\overline A$ is connected in $x<0$, with just the two specified faces. The common fluid is connected. The symmetric difference has positive volume.
* The full Dirichlet eigenvalue at $1$ on $Q$ has multiplicity exactly two. There is one lower eigenvalue. This property can be retuned under sufficiently small $J$-symmetric deformations by changing the buried face alone.
* $c$ is nowhere zero and $\omega/\sin\theta$ extends smoothly without zeros. In particular the two real phases of the leading pressure are independent on two edge arcs, with a quantitative bound below.
* $h_6$ is nonconstant and $T_{10}\not\equiv0$. One can require no open patch of either outer face to be a surface of revolution about any line.

For these fixed envelopes **every** admissible buried wall fails the true equal-far-field test. Indeed equality would identify $Z$ on the exterior with the restriction of the true smooth-wall total field of $A$, by Rellich, reflection and exterior uniqueness. Smooth boundary regularity gives a Taylor expansion to order ten up to the seam, contradicting the logarithm. In the Robin formulation of this stage the loss is strictly positive for every such wall. This last observation is pointwise in the wall. A uniform version under a geometric prior is given in O7.

## O2. Small center, fixed incident wave

In terms of $v$ equal to the $x$-component of a unit direction, take the central $A$-body with radius
$$
 b\exp L_b(v),\qquad L_b(v)=v+\chi(v)(P_5(v)-v),
$$
where $\chi$ is even, smooth, equal to one near zero, between zero and one, and supported in $|v|<1/4$. Here
$$
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
        \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Substitution of $v=x/\sqrt{x^2+\rho^2}$ gives the fixed jet above as verified in the edge computation. The odd difference is strictly positive for $v>0$. Reflect this body in $x=0$, taking the regular union as central envelope. After scaling by $1/b$, its shape is an analytic family in $b^2$ near zero. The dimensionless coordinates in this section are $(X,Y,Z_*)=(x,y,z)/b$, $\rho_*=\rho/b$, $T=t/b$, $a_*=a/b$, $u_*=u/b$. The center's rotation symmetry is used only to prove a nondegeneracy estimate. It is removed at the seam in O6.

Here are details of the low-frequency argument. On a fixed enclosing sphere of radius $L$ in scaled units the exact exterior outgoing Dirichlet-to-Neumann multiplier on degree $l$ is
$$
 N_{b,l}=-(l+1)/L+ib+b P_l'(bL)/P_l(bL),\qquad
 P_l(w)=\sum_{j=0}^l\frac{(2l-j)!\,l!}{(2l)!\,j!\,(l-j)!}(-2iw)^j .
$$
This follows by substitution of $r^{-l-1}e^{ibr}P_l(br)$ into the radial equation. Each coefficient has magnitude at most $1/j!$. Thus the family is analytic uniformly near zero after subtracting $N_0$, including between the $H^{1/2}$ and $H^{-1/2}$ trace spaces. At zero, the negative boundary term $-N_0$ and the gradient energy give coercivity. At each fixed positive frequency the same truncation gives an invertible Dirichlet scattering problem on a bounded Lipschitz exterior with connected fluid. For clarity, $P_l(w)\to e^{-iw}$ locally uniformly with derivatives, and $P_l$ has no positive real zero by the nonzero flux of its radial outgoing solution. Hence $N_b-N_0$ is bounded in $L^2$, a compact perturbation in the variational form by compactness of the trace. The homogeneous problem vanishes by the exterior radiation identity, Rellich and continuation. This reasoning also applies to a finite number of disjoint components.

In a seam neighborhood pull back by
$$
 (U,D,\theta)\longmapsto (u_*,a_*,\theta)
 =(U+H_*(D,\theta),D+H_*(U,\theta),\theta),
 \quad H_*(s,\theta)=H(bs,\theta)/b
$$
on the quadrant. Use the relative map from the old to the new collar and interpolate away from the edge in smooth face charts, keeping the enclosing sphere fixed. More explicitly the prescribed displacement on each open face away from this collar can be given by a transverse graph, with parametrization chosen to agree on the overlap by blending the tangential reparametrizations in a face coordinate. Extend by a tubular cutoff, using the collar map on the smaller collar. For radial families analytic in $b^2$ the central seam graph is analytic jointly near the seam, and one may use radial maps on the remaining surface, interpolating the two face parametrizations within the overlap where both are analytic in surface variables. These maps are small in Lipschitz norm relative to the identity. For isolated jet perturbations supported in a smaller collar the quadrant displacement already cuts off in its own argument. Multiply each displacement by a second cutoff in the transverse argument, identically one over the entire relevant strip on the face. Then no tangential interpolation is needed. The pulled-back energy forms depend analytically in operator norm under analytic Lipschitz displacements by the Jacobian formula. Invertibility persists by the Neumann series. The incident data enter on the sphere by $\partial_r p_*-N_b p_*$. The same construction gives continuity under smooth convergence of graphs and local parametrizations.

Let $A_0,B_1$ be the quadratic edge coefficients of $\sqrt{\rho_*}$ times the static total fields with respective harmonic incidents $1,Z_*$ on the limiting central envelope, factoring out $\cos\theta$ in the second case. Scattered parts decay. We claim
$$
                         A_0>0,\qquad B_1>0.                       \tag{O.1}
$$
The constant-incident solution is positive by the maximum principle. The dipole-incident solution is odd in $Z_*$ and positive on the exterior with $Z_*>0$. To check the latter at infinity, its decaying correction is $O(1/r)$ with derivative $O(1/r^2)$ by the exterior harmonic representation. For $Z_*\le r/2$ integrate the derivative from the plane $Z_*=0$ to bound the correction by $O(Z_*/r^2)$. For $Z_*>r/2$ its value bound suffices. Apply the maximum principle. Rotation invariance about $X$ separates exactly the zero and first cosine modes. After multiplication by $\sqrt{\rho_*}$ the two positive meridian functions solve
$$
 {\cal L}_m w=\left(\Delta_{a_*,u_*}+(1/4-m^2)/\rho_*^2\right)w=0,
 \quad m=0,1.
$$
Write $h$ for the limiting positive graph and suppress stars on $a,u$. In the small angular sector the function
$$
                 (a-h(u))(u-h(a))(1+a+u)
$$
is positive inside, zero on the arms, and has $\mathcal L_m$ strictly positive, since its Laplacian is $2(a+u)+O(a^2+u^2)$ and $h=O(u^3)$. A small positive multiple is dominated by $w$ on the outer circular arc, including near its endpoints by the ordinary boundary point lemma on the open arms. Comparison holds on this small sector by testing with the negative part and using the Dirichlet Poincaré bound on the containing disk. Evaluation on the bisector proves (O.1).

Consequently, if the regular physical incident field near zero is even under both $M,J$ and has Taylor data $C+D z+O(|(x,y,z)|^2)$, the scaled edge coefficient for this isolated center has expansion
$$
             b^2c=A_0 C+b(K C+B_1D\cos\theta)+O_{C^j}(b^2)          \tag{O.2}
$$
for every fixed $j$. Here $K$ is a constant accounting for the first derivative of the radial radiation problem on constant data. Indeed on the scaled sphere the regular field and its derivatives have the two displayed orders, with the sphere forcing expanded by the multiplier formula. The shape and interior equation have no first variation at zero. The only angular first harmonic in the first derivative comes from the incident linear term. The edge estimates give the expansion in $C^j$ by applying them to difference quotients, or by analytic dependence. For the latter argument with fixed physical background, the regular incident solution is analytic in a ball about zero. The construction of this background and the correction due to scattering back to it follow next.

## O3. Three attachments and two pressure directions

Choose three directions
$$
 e_\ell=(1/2,(\sqrt3/2)\sin(2\pi\ell/3),(\sqrt3/2)\cos(2\pi\ell/3)),
 \qquad 0\le\ell<3 .
$$
First take all six balls of radius $\pi$ with centers $R e_\ell,R M e_\ell$, without necks or center. At $R>9$ they are disjoint and strictly on their respective sides. For this six-ball problem alone the true total field near the origin is
$$
                   C(R)+D(R) z+O(|(x,y,z)|^2)
$$
by $M,J$ symmetry. Both coefficients are real analytic in $R$ by local translations of the obstacles, cut off before the origin and a truncating sphere, and the invertible exterior equation of O2. Interior derivative evaluation is continuous by elliptic regularity. As $R\to\infty$, $(C,D)\to(1,i)$. To see this, solve for the six scattered components using isolated outgoing solution operators from Dirichlet $H^{1/2}$ traces. The off-diagonal trace operators are $O(1/R)$ by Green representation on translating spheres of fixed radius, including one spatial derivative, while each individual incident trace is bounded. A Neumann series and the same representation at the origin prove the limit. Hence choose a finite $10<R<12$ with
$$
                     \mu=A_0 B_1\Im(\overline C D)\ne0 .              \tag{O.3}
$$
This specifies an existence construction, for instance taking the first successful rational in any enumeration with a certified strict test. No numerical lower bound for this choice of $R$ is assumed.

Now insert the central envelope. In scaled coordinates the incoming field there is the six-ball background plus a regular return of size $O(b)$ in fixed physical $C^j$ norms near zero. Here is a direct estimate. On scaled incident Dirichlet and derivative data on the fixed sphere at $L$, use the product $H^{1/2}\times H^{-1/2}$ norm. For regular Helmholtz data the isolated scattered field's Cauchy traces there are bounded by a uniform constant times this norm, by O2. Their outgoing representation at fixed physical distance has kernel $b\,e^{i|X_{\rm ph}-bY|}/(4\pi|X_{\rm ph}-bY|)$ in scaled sphere variables $Y$, and its scaled normal derivative. All required derivatives on the remote balls are $O(b)$. Solving the six-ball return problem therefore sends these data to regular solutions of size $O(b)$ on a fixed physical neighborhood, with all fixed derivatives controlled. Restriction back to the scaled sphere is bounded. Sum the resulting norm-convergent series. Superposition solves the exact scattered problem by its traces, so no independent extra incidents have been introduced. The return contributes $O(b)$ constant data and $O(b^2)$ variation at the scaled center, hence
$$
 \widehat c:=b^2 c=A_0 C+b(K_b+B_1D\cos\theta)+O_{C^j}(b^2),
                    \qquad |K_b|=O(1).                              \tag{O.4}
$$
In particular $\Im(\overline{\widehat c}\,\widehat c')/\sin\theta=-b\mu+O(b^2)$ uniformly. For the division at the two endpoints use evenness under $J$, which forces the numerator to vanish there, and take $j\ge2$ in (O.4).

Use the two arcs $\cos\theta>3/4$ and $\cos\varphi<-3/4$. Choose $b>0$ sufficiently small. By (O.4) and (O.3) we may allow a further sufficiently small $J$-even $C^2$ perturbation of $\widehat c$ and still have
$$
 \begin{split}
  &A_0|C|/2<|\widehat c|<2 A_0|C|,\qquad
  |\Im(\overline{\widehat c}\,\widehat c')/\sin\theta|>b|\mu|/2,\\
  &|\Im(\overline{\widehat c(\theta)}\widehat c(\varphi))|>b|\mu|
          \quad\hbox{on the two arcs}.
 \end{split}                                                        \tag{O.5}
$$
These strict inequalities can also be imposed on the closed arcs. The leading pressure vector on the exposed $\Sigma$ is $G=2(\Re c,\Im c)^{\mathsf T}$, since the exterior direction on that arm is increasing $u$ to leading order, and arclength from the seam agrees with $a$ to first order. For the two-column matrix $[G(\theta),G(\varphi)]$, the determinant divided in absolute value by the Frobenius norm gives
$$
                  \sigma_{\min}\ \ge\ \frac{|\mu|}{\sqrt2\, b A_0 |C|}.
                                                                    \tag{O.6}
$$
This bound involves the actual finite background of (O.3) and the two static coefficients of (O.1). It does not import a prescribed edge phase from a different obstacle.

## O4. Connecting the materials and tuning the full spectrum

Fix the small $b>0$ just chosen. Vary the common satellite radius $s$ over a sufficiently small closed interval containing $\pi$ in its interior. By continuity we retain (O.5) with room on that interval. Join each positive-side ball to the central $A$ by a tube of radius $\eta$ along its ray, with smooth flares of size $O(\eta)$ at both ends. Reflect to obtain $B$. This surgery is equivariant under the dihedral group generated by the $2\pi/3$ rotation about $x$ and $J$. For specificity, the ray is transverse at both attachment points. In small end charts flatten the original boundary as a graph over the plane perpendicular to the ray, translating along the ray by its graph height minus the axial value. This leaves transverse distances unchanged. Join the plane to the cylinder by a scaled smooth quarter bend, with planar and cylindrical ends, and undo the flattening. One obtains such a bend by integrating a unit tangent whose turning angle increases smoothly from zero to $\pi/2$, constant near the two ends, and translating to set the final radius and initial height. The charts and all attachments for fixed small $\eta$ may vary smoothly in $s$. All changes from the disconnected bodies lie in an $O(\eta)$ neighborhood of the joining segments. Attachments are disjoint and away from the seam and the opposite material. In particular the new parts of the positive body lie strictly on the side where it was already the larger one, away from $\overline B$.

Before attachment each central body and the regular union are radial balls. Their positive and negative radial inequalities are strict away from the unique equatorial seam. The central chamber fibers as a nonempty radial interval over the open negative hemisphere. The attachments join balls along a tree on each side, by boundary disks, giving three-dimensional balls for the two materials and the regular union, and adding three connected lobes to the central chamber. In particular the complement of each closed material and that of the closed union are connected by separation for an embedded sphere. There is only one chamber on the negative side and no hidden common fluid. Positive asymmetric volume follows already from an interior ball in one lobe. These properties persist for all sufficiently small smooth changes below. Near the seam this uses the fixed transverse first jet and small $C^1$ graph changes, away from it disjoint compact pieces have positive clearance. Equivalently, the collar maps for both crossing graphs and ordinary smooth tubular charts away from the seam yield a small ambient diffeomorphism carrying all the regions.

As $\eta\downarrow0$, the exterior coefficients converge in each fixed $C^j$ to the disconnected values for $s$ in the selected interval. Here are details to handle the vanishing necks. Truncate on a common enclosing sphere and extend zero through the obstacles into the ball. The exact variational forms satisfy a common Gårding estimate on these zero-trace subspaces by O2 and the compact trace on the fixed ball. Any bounded sequence, with $s\to s_*$, has a weak $H^1$ limit vanishing in the limiting obstacles, and is strongly precompact in $L^2$ and in $L^2$ on the enclosing sphere. Tests smooth up to the enclosing sphere, vanishing near all limiting obstacles and joining segments, pass to the limit. These are dense among tests vanishing on the limiting obstacles. Indeed the Lipschitz walls give the usual zero-trace density away from the obstacles, while a segment can be cut out with a logarithmic cutoff in its distance between radii $\tau^2,\tau$. Its squared gradient integral is $O(1/|\log\tau|)$ by cylindrical integration and the two end caps. If the norms were unbounded, divide the solutions by their norms to obtain a homogeneous limiting solution, zero by uniqueness, contradicting the Gårding estimate. For the actual bounded sequence uniqueness then identifies the limit. In a fixed seam collar with unchanged graph, testing the homogeneous difference with a cutoff times its conjugate upgrades local $L^2$ convergence to local $H^1$ convergence. The edge estimates now apply. This subsequence proof gives uniformity in $s$ and ensures (O.5) for small positive $\eta$.

On the chamber the Dirichlet spectrum tends to the direct sum of the central chamber spectrum and three isolated ball spectra. Indeed compactly supported smooth approximations to finitely many limiting modes give the upper min-max bound, and bounded-energy normalized families extended by zero into a fixed ball have strongly convergent $L^2$ subsequences vanishing off the limiting components almost everywhere. Their limits belong to the zero-trace spaces by Lipschitz regularity. The lower bound follows by applying weak lower semicontinuity to linear combinations. The same argument with interior test functions identifies individual limits as eigenfunctions. These arguments also hold along $s\to s_*$.

The central chamber lies in a ball of radius $O(b)$, so its lowest eigenvalue is arbitrarily high for small $b$. The first single-ball eigenvalue is $\pi^2/s^2$, simple by positivity, with a fixed gap to the second on our small interval. Thus the first three chamber eigenvalues form the entire cluster near $1$. For small $\eta$ the projection of their span onto the three isolated ball ground states, in a common ambient $L^2$ space, is an isomorphism. Failure along a subsequence would produce a normalized limit in the three-dimensional ground space orthogonal to that space. The projection intertwines the dihedral action, so the cluster is the permutation representation. The positive simple first eigenfunction spans the invariant line because $Q$ is connected. Its orthogonal complement in the cluster carries the irreducible real plane representation, on which the symmetric chamber operator is scalar. Hence $\lambda_2=\lambda_3$ exactly. The two endpoint values of the common eigenvalue straddle $1$, by the uniform small-neck limit. Varying $s$ is continuous by the variational principle on smoothly deformed domains, so fix a positive $\eta$ and an interior $s$ giving $\lambda_2=\lambda_3=1$.

## O5. Maintaining the whole doublet by buried corrections

At the selected geometry the doublet splits into one even and one odd line under $J$, with real normalized eigenfunctions $\psi_+,\psi_-$. Under small $J$-equivariant changes of the full geometry each restricted eigenvalue stays simple and is differentiable in a Lipschitz pullback near the identity. Indeed the pulled-back Dirichlet and mass forms vary analytically in a $W^{1,\infty}$ neighborhood, the resolvent is obtained by inversion of the form pencil away from the spectrum, and integration on an isolating contour gives a differentiable one-dimensional eigenprojection in each parity space.

For a real $J$-even speed $h$ compactly supported on the open buried face, with positive direction outward from $Q$, differentiation gives
$$
        D\lambda_\pm[h]=-\int_I h\,(\partial_{\nu_Q}\psi_\pm)^2 .
                                                                    \tag{O.7}
$$
For example, the Eulerian derivative has boundary data $-h\partial_{\nu_Q}\psi_\pm$ and the differentiated equation has right side $D\lambda_\pm\,\psi_\pm$ for the operator $-\Delta-\lambda_\pm$. Testing against $\psi_\pm$ gives (O.7). The displacement is zero near the edge, so the nonzero derivative trace has a lifting in smooth boundary charts, and the remaining zero-trace test uses the weak equation. No edge normal trace is used in (O.7).

On any open buried patch the two squared derivatives are independent. Otherwise on some open subset one derivative is a constant real multiple of the other, or one vanishes identically. This follows by taking the ratio where a denominator is nonzero and using continuity. Zero Cauchy data there force the corresponding eigenfunction combination to vanish, by extension by zero and interior continuation. This contradicts independence. The squares are $J$-even, so two symmetrized test speeds give an invertible two-by-two derivative matrix. Fix those speeds in buried charts disjoint from the seam. The implicit function theorem gives small buried adjustments restoring *both* eigenvalues exactly to $1$ for small $J$-symmetric changes. The cluster gap to every other mode persists. Since the adjustments are supported strictly inside $B$, with their reflected copies strictly inside $A$, they do not change the outer field. All modifications below can be made in this one neighborhood. The clearance and spectral gaps are fixed before decreasing their sizes.

## O6. Moving the obstruction and removing rotation patches

First change $h_6$ by a small nonzero multiple of $\cos\theta$, supported in the seam collar by a smooth cutoff equal to one on both sides of $u=0$ near zero. This retains (O.5) and the spectral correction neighborhood. Then add
$$
              \lambda u^9\chi_0(u/\delta)
$$
to $H$, with a smooth even cutoff $\chi_0=1$ near zero, supported in $(-1,1)$. These are deformations of one smooth $A$-wall, reflected to get $B$, and thus also of the real exterior. Let $T^0,c^0$ be the actual values before this last deformation. Uniformly for $0\le\lambda\le1$ we have
$$
       T_{10}(\lambda,\delta)=T^0+2\lambda c^0+o_{C^0}(1),
       \qquad
       \partial_\lambda T_{10}(\lambda,\delta)=2c^0+o_{C^0}(1)
                      \quad(\delta\downarrow0).                    \tag{O.8}
$$

Indeed the graph displacement and its parameter derivative are $O(\delta^3)$ in $C_u^6 C_\theta^m$ for every fixed $m$. The pulled-back exterior solution and its parameter derivative differ from the base and zero by $O(\delta^3)$ in $H^1$ by O2. Apply the edge estimates to $c,d_6$ through the angular orders in the degree-ten formula. The only remaining direct term is $2\lambda c$ by the trace recursion. More generally, for any differentiable exterior change preserving the five-jet, the derivative of $T_{10}$ is the differential of that trace polynomial in $(h_6,\ldots,h_9,c,d_6)$ evaluated on the real graph changes and the two actual coefficient derivatives. The latter come from the differentiated pulled-back problem. In the fluid interior the Eulerian derivative of $Z$ is outgoing, has no varying incident term, and has Dirichlet data $-V\cdot\nabla Z$ on both open faces for displacement $V$, by differentiating the zero trace. This proves (O.8) without treating either free edge coefficient as independent of the shape.

Because $c^0$ is nowhere zero, either $\lambda=0$ or $\lambda=1$ gives a nonzero obstruction, with a positive margin at a chosen point. Fix such a choice and a small finite $\delta$. This argument detects a true exterior logarithm through the direct action of a wall jet together with a bound on its physical feedback. It does not assert that the original trial graph in the question has that logarithm.

To remove all rotational open patches without an analyticity assumption, use arbitrarily small $J$-symmetric smooth normal graphs on the positive outer arm $M\Sigma$ flat to infinite order at its boundary. Extend by zero to the rest of the $A$-wall and reflect to make $B$. The space of such scalar graphs on the closed face is a closed Fréchet subspace of smooth functions. On each member of a countable basis of open subpatches of the positive arm, chosen away from $y=0$ and with closures disjoint from their $J$-images, require that at some six points the rows
$$
                (\mathbf n,\ \mathbf X\times\mathbf n)
$$
span $\mathbb R^6$, where $\mathbf X$ and $\mathbf n$ are the perturbed positions and unit normals. This is an open dense requirement in a sufficiently small open neighborhood of zero in the graph space. Here are details of density. At any small starting graph and any such open patch, the collection of possible rows, varying the point and the graph one-jet by arbitrarily small amounts locally, spans the full space. Otherwise the affine field $v+\Omega\times \mathbf X$ of some nonzero pair would be orthogonal to an open set of normals at every such $\mathbf X$, since variations of the slope sweep an open set. The positions sweep a three-dimensional open set by varying the point and graph height. An affine field zero there is identically zero. Select six independent rows with distinct base points by openness. At those points the determinant is a nontrivial real analytic function of the six one-jets using the graph formula for normals. It can therefore be made nonzero by arbitrarily small changes of the six jets, implemented by fixed smooth bumps and their reflections. They can be as small as needed in any prescribed finite family of seminorms.

Baire's theorem gives graphs meeting every requirement. Any rotational open patch would admit a nonzero infinitesimal rotation tangent everywhere on one of these subpatches, impossible by the six rows. The same holds by reflection on the other outer arm. Work in an open neighborhood preserving the strict nonzero test, (O.5) and the spectral correction neighborhood. The first two follow by O2 and the edge estimate. Finish with the buried retuning of O5, which leaves the exterior unchanged. This proves Theorem O.

## O7. A lower bound with a priori constants

Here is one quantitative version that does not require uniform bounds for the auxiliary Robin solutions in higher norms. Fix an envelope with nonzero $T_{10}$ and a bounded impedance $C_{\rm R}$ of the stage with imaginary part $\ge c_{\rm R}\operatorname{Id}>0$. Use the outward-from-$Q$ derivative on $\Sigma$. Let $v=v_1+i v_2$, where the auxiliary Robin solves use the two real pressure components, and put $e=\gamma v$. Then
$$
 \|e\|_2\le (2\Phi/c_{\rm R})^{1/2},\qquad
           \partial_\nu v-q=-C_{\rm R}e .
$$
Glue $v$ on $Q$ and $Z$ on the common exterior, with no assertion of continuity. Subtract $U_A$ on both pieces. The difference is outgoing at infinity and vanishes on the true $A$-wall piecewise. Take a compactly supported $L^2$ right side $f$ in a fixed bounded exterior collar $D_0\subset E$ near the seam, and let $w$ solve $(\Delta+1)w=f$ in $G_A$ with zero wall data and outgoing radiation. Define an a priori constant $K_*$ by
$$
   \|\gamma_\Sigma w\|_2+\|\partial_\nu w\|_{L^2(\Sigma)}
                      \le K_*\|f\|_{L^2(D_0)} .
$$
For a fixed wall this is finite by the exterior resolvent, local $H^2$ regularity up to the smooth $A$-wall, extension and trace on the fixed smooth face. The bilinear Green identity gives
$$
 \int_{D_0}(Z-U_A) f
    =\int_\Sigma \big(e\,\partial_\nu w+(C_{\rm R}e)w\big).
$$
At infinity the outgoing terms cancel. In the chamber the weak Robin equation applies to $w|_Q$ since it vanishes on $I$. In the exterior the normal derivative of $Z$ is the classical face derivative by the edge expansion, with vanishing small-tube term at the seam. For $U_A$ the internal contributions cancel by smoothness, and all remaining true-wall terms are zero. Thus no assumption of $H^1$ continuity across $\Sigma$ has entered. It follows by duality that
$$
 \|Z-U_A\|_{L^2(D_0)}
 \le K_*(1+\|C_{\rm R}\|)(2\Phi/c_{\rm R})^{1/2}.                   \tag{O.9}
$$

Choose a closed nontrivial arc $L_0$ on which $T_{10}$ has no zeros and an open disk $D$ compactly contained in $1<|\zeta|<2$, $|\arg\zeta|<\pi/4$, where the complex meridian coordinate is $t+ix$. Write $P^\perp$ for the $L^2(D)$ projection off all bivariate polynomials of degree $\le10$. Set
$$
 \chi_D=\big\|P^\perp\Re(\zeta^{10}\log\zeta)\big\|_{L^2(D)}>0,
 \qquad
 D_*=(4/\pi)\chi_D\|T_{10}\|_{L^2(L_0)} .
$$
The positivity follows by eleven differentiations of the analytic function on the disk, or by its nonconstant tenth derivative. For $t+ix=\tau\zeta$, $\theta\in L_0$, project the rescaled $W$ by $P^\perp$ in the disk variables. All ordinary Taylor terms and the term $\tau^{10}\log\tau\,\Re(\zeta^{10})$ times its coefficient are killed. The surviving degree-ten logarithmic angular function has norm $D_*\tau^{10}$ in $L^2(D\times L_0)$. Indeed it is the real part of the analytic logarithmic expression multiplied *afterwards* by the complex obstruction coefficient. The remaining terms are $o(\tau^{10})$ by the edge expansion. In this calculation the ordinary terms through degree ten are polynomials in the physical meridian coordinates, as in the trace recursion.

Assume given bounds $M_*,\alpha>0$ for the order-ten Taylor error of $\sqrt{\rho/b}\,U_A$ in these variables on this disk and arc, in the form $M_*\tau^{10+\alpha}$ in the same norm. Take a common $\tau>0$ small enough that the scaled disk is in $D_0$, the fixed exterior remainder has norm $\le D_*\tau^{10}/4$, and $M_*\tau^\alpha\le D_*/4$. Returning to physical volume multiplies the norm for these weighted fields by $\sqrt b\,\tau$. Thus (O.9) gives
$$
       \Phi\ \ge\ \frac{c_{\rm R}\, b\,D_*^2\,\tau^{22}}
                      {8 K_*^2(1+\|C_{\rm R}\|)^2} .                \tag{O.10}
$$
The constants concern the exact outgoing smooth-wall problem and the fixed envelope, with no near-resonance assumption on the chamber.

For example, one may take small bounded $C^{13}$ perturbations of the buried wall on a fixed compact patch by normal graphs, keeping the exterior and the rest of the wall unchanged. The pullbacks are compact in $C^{12}$ up to closure and remain admissible as finite-regularity walls, using the positive clearance and a sufficiently small graph bound. A common bound for the truncated inverse follows by norm continuity of the energy forms and invertibility on that closure. In the smaller unchanged seam neighborhood, ordinary up-to-boundary regularity for the homogeneous true field gives uniform Taylor bounds. For the forced equation, uniform local $H^2$ estimates up to the wall and extension bounds follow from the common smooth charts, already controlled in $C^2$ for this purpose. This gives common $K_*,M_*,\alpha$ and hence a uniform positive lower bound for the entire smooth family. The formula is conditional on bounds for these constants. No certified numerical values, nor a common lower bound over unrestricted buried walls, are claimed.

## O8. Removing chamber parity and making the actual pressure projection invertible

There is an independent obstruction at the $J$-symmetric example of Theorem O. The two real pressure components are even under $J$, while the doublet has just one even direction. Equality of the mirror far fields would yield two independent even real chamber modes, by restriction of the true solution and its symmetry. Thus that particular pair was already excluded by parity. The following refinement avoids that rank defect while retaining the *same* exterior and the nonzero logarithm.

**Refinement.** After arbitrarily small buried changes dropping the requirement $JA=A$, one can keep the full isolated doublet at one and arrange
$$
        \det P\ne0,\qquad
        P_{ij}=\int_\Sigma g_i\,\partial_{\nu_Q}\psi_j,\quad
        g_1=\Re q,\quad g_2=\Im q,                                \tag{O.11}
$$
for a real orthonormal basis of the doublet. This remains possible after sufficiently small general smooth outer changes, with the entire two-by-two symmetric cluster matrix restored by buried corrections. In particular the pressure test can exclude a mirror pair passing the complete cluster dimension and projection-rank checks. Mirror reflection alone then gives no half-turn assertion.

First, for an unrestricted small geometric change use the rank-two spectral projection to transport a real basis and orthonormalize in the changed mass form. The energy matrix minus the identity in this basis is a smooth function of the shape, and its differential at the tuned pair on compact buried speeds is
$$
        -\left(\int_I f p_i p_j\right)_{ij},\qquad
                       p_j=\partial_{\nu_Q}\psi_j|_I .
$$
Indeed differentiate energy minus mass on any fixed linear combination of the transported basis. Terms from the changing basis vectors with zero trace cancel at the common eigenvalue. On the support of the speed, the Eulerian derivative has trace $-f\partial_{\nu_Q}\psi$, giving twice the negative of the boundary energy term, while differentiating the domain contributes that term once positively. This proves the formula by polarization. On any open patch the three products $p_1^2,p_1p_2,p_2^2$ are independent. A relation would give a finite set of possible ratios on a patch where a denominator is nonzero, contradicting zero-Cauchy uniqueness there. Hence three compact buried controls give an isomorphism onto the symmetric matrices. The implicit function theorem restores the full matrix under all small deformations. Every compact speed annihilating the three products is tangent to an exact preserving curve with the correcting controls of order two. In the even subproblem use the two diagonal controls of O5.

We record two points on the buried surface at the tuned dihedral geometry of O4. On the central buried collar take a fixed circle at $u<0$ close to but separated from the seam. The odd mode $\psi_-$ is a first Dirichlet eigenfunction in the half chamber $Q\cap\{y>0\}$. Indeed the odd subspace is identified with that half-chamber problem by reflection, and the ground state of $Q$ is even. The half chamber is connected by the central radial intervals, the positive-$y$ lobe and the cut half of the in-plane lobe with their tubes. The negative-$y$ lobe and its tube stay on the opposite side. Thus $\psi_-$ has one sign there, and $p_-$ is nonzero by the boundary point lemma on the open semicircle. Its rotational image under the dihedral group enjoys the corresponding nonvanishing off its own mirror plane. At $\theta=0,\pi$ on the buried circle one has $p_-=0$ but the rotated odd derivative is nonzero. Since the rotation acts in the doublet, $p_+$ is nonzero there. Also
$$
           \sum_{\ell=0}^2 p_+(\theta+2\pi\ell/3)=0
$$
on this circle by the absence of an invariant vector of the cyclic action on the doublet. Thus $p_+$ takes both signs, and by evenness it has opposite signs at two interior points of the upper semicircle. Between them $p_-$ is bounded away from zero.

These strict tests persist through the sufficiently small changes of O5–O6. The positive-arm, edge and retuning changes can be supported away from this buried circle. For retuning choose controls in another patch. The modes converge in the energy space under small $C^1$ deformations by their spectral projections, and in $C^1$ on a neighborhood of the test circle by local smooth boundary estimates since the wall there is unchanged. Hence we retain points where $p_-=0$, $p_+\ne0$ by parity and points where $p_+=0$, $p_-\ne0$ by the intermediate value theorem. This argument requires no axial symmetry after the perturbations.

Here and below the face pairings also have the weak meaning given by lifting Dirichlet data. They agree with the displayed integrals. Indeed the chamber Dirichlet eigenfunctions have local $H^2$ regularity up to the edge. One direct verification uses the flattened right angle, tangential difference quotients in the seam variable as in the exterior expansion, and the transverse Dirichlet estimate in a quadrant. With a transverse cutoff the flat estimate follows by odd reflection across both axes. The leading transverse coefficient error is arbitrarily small in a sufficiently small collar. For a weak solution one can justify absorption by adding a large positive constant to the negative transverse Laplacian and inverting on the quadrant at each fixed seam angle. The inverse maps $L^2$ into $H^2\cap H^1_0$ with a uniform Hessian estimate by the reflected Fourier multiplier and with gradient bound $O(\lambda^{-1/2})$ at shift $\lambda$. The transverse coefficient perturbation, cut off outside the collar, is then a contraction in the shifted equation. Derivatives of coefficients are bounded and all mixed and tangential terms are in $L^2$ by the difference quotient estimates. Weak uniqueness for the shifted transverse operator identifies the constructed strong solution. The same estimate on a fixed collar gives continuity for smooth parameter changes. The $g_i$ vanish linearly at the seam with bounded first derivatives by the exterior expansion, so their zero extensions onto $I$ belong to the Dirichlet trace space.

Suppose a nonzero combination $h$ of the $g_i$ annihilates the whole doublet in (O.11). By the Dirichlet Fredholm alternative there exists a real $Y$ satisfying
$$
      (\Delta+1)Y=0,\qquad Y|_I=0,\qquad Y|_\Sigma=h .
$$
Indeed lift these data and test the resulting zero-trace forcing against the doublet. Its compatibility conditions are precisely the two pairings with $h$. One may choose $Y$ even in the even geometry. For a normalized doublet vector $\psi$ transported along a preserving curve of buried speed $f$, the derivative of the corresponding pairing is
$$
             \frac{d}{d\tau}\bigg|_0
               \int_\Sigma h\,\partial_{\nu_Q}\psi(\tau)
              =-\int_I f\,p_\psi\,p_Y,\qquad
                  p_Y=\partial_{\nu_Q}Y|_I .                      \tag{O.12}
$$
The Eulerian derivative solves the homogeneous equation, has trace $-f p_\psi$ on $I$ and zero on $\Sigma$. Apply Green's identity with $Y$. One can differentiate the pairing by a lifting supported away from the compact control supports, hence the formula needs no variation of an edge normal trace. Adding a doublet vector to $Y$ has no effect along a preserving speed.

If the even column of $P$ vanishes, use $h=g_1$ and $\psi=\psi_+$, keeping $J$ for this step. Both columns then vanish by parity, and $h$ is nonzero by (O.5). If every even preserving speed gave zero in (O.12), the linear functional on even speeds would factor through the two diagonal constraints. All products in this relation are even, so
$$
                        p_+p_Y=A p_+^2+B p_-^2
$$
pointwise on the open buried wall. At a zero of $p_+$ with $p_-\ne0$ we get $B=0$. Consequently $Y-A\psi_+$ has zero Cauchy data on an open patch and vanishes in $Q$, contradicting $h\ne0$. Thus an arbitrarily small preserving even change gives a nonzero even column. The point on the mirror plane with $p_-=0$, $p_+\ne0$ persists by parity and smooth dependence near that point.

The odd column still vanishes. Take $h$ from the nontrivial left kernel and now let $\psi=\psi_-$, admitting all compact buried speeds preserving the full symmetric matrix to first order. The same argument would give
$$
                  p_-p_Y=A p_+^2+B p_+p_-+D p_-^2
$$
if the derivative vanished for all these speeds. The point with $p_-=0$, $p_+\ne0$ forces $A=0$. On a patch with $p_-\ne0$ this gives the Cauchy data of $B\psi_++D\psi_-$ for $Y$, again impossible. Some actual preserving curve therefore has nonzero derivative of the odd column against the left kernel. At the rank-one matrix with nonzero even column this is a nonzero determinant derivative up to a fixed nonzero scalar. Taking a sufficiently small nonzero step proves (O.11). Independence of the real data used in this argument follows from (O.5).

Small further general smooth changes preserve the open determinant condition after full retuning by continuity of the cluster and pressure. One may also see continuity of (O.11) under $C^1$ pullback convergence of the chamber if the zero-extended pressures converge in the pulled-back $H^{1/2}$ trace norm. Use a fixed bounded trace lifting and the weak eigenfunction identity to evaluate the pairing. This completes the refinement. In particular (O.11) precludes exclusion solely by a rank argument, while the degree-ten test still excludes the entire fixed-envelope family.


## O9. Actual analytic walls with a full projection, and a stronger exclusion

One can require the complete material in the refinement (O.11) to be real analytic, retaining the five-jet exactly, keeping two independent pressure arcs, breaking $J$ already on the exposed face, and retaining a strict tenth-order obstruction for the **recomputed** exterior. In particular no nonanalytic exposed patch is needed in this exclusion. The exclusion by the fixed exterior coefficient still applies to every smooth buried competitor completing that envelope, of arbitrary matching multiplicity.

Start with the smooth non-parity refinement. First break the exterior $J$ symmetry if necessary by an arbitrarily small term $u^6\sin\theta$ times a scalar and a fixed seam cutoff, applied on both sides of zero and then reflected for the other material. Keep the sixth coefficient nonconstant. Make the compensating three-control change on the buried side as in O8. The full projection determinant, two independent pressure arcs and nonzero obstruction are open conditions by the estimates just proved. Use strict margins for these properties throughout. No later step uses $J$ or the simple zeros of $\omega$.

Here is a relative analytic approximation with spectral correction. In a fixed ball containing the whole construction with clearance, choose a smooth defining function $F$ for $A$, negative inside, nonzero off its boundary, with nonvanishing boundary gradient. Use the local form
$$
 F(x,y,z)=\rho^2-D(x,\theta)^2
$$
near the crossing circle, where $\rho=D(x,\theta)$ is the true graph of the complete $A$-wall there. Indeed $x=(u-H(u,\theta))/\sqrt2$ is invertible locally with a positive derivative, and the exterior is the side of larger $\rho$. One can patch this choice to a defining function constructed from signed distance and constant end plateaus by a smooth cutoff since the signs and gradient orientations agree. The Taylor polynomial $P(x)$ of $D(x,\theta)^2$ through order five is angle independent, by the unchanged five-jet. Put $F_0=\rho^2-P(x)$ and $l=\rho^2-b^2$. On the entire closed ball
$$
 F-F_0=x^6 H_1+l^6 H_2
$$
for smooth functions $H_1,H_2$. This holds by Taylor division by $x^6$ in the crossing tube, and by writing $1=(x^{12}+l^{12})/(x^{12}+l^{12})$ off the circle and combining by a partition of unity. All functions can be taken on a slightly larger ball.

Let $V_1,V_2,V_3$ be smooth perturbations of the defining function realizing three independent compact buried controls at the initial wall as in O8. For instance prescribe the boundary value $-\nabla F\cdot Y_i$ for a chosen displacement $Y_i$ and extend locally. They vanish around the seam and have the same decomposition as $F-F_0$. Approximate all the multipliers of $x^6,l^6$ in this finite list by polynomials converging in every fixed smooth norm on the ball. To see this, extend the multipliers smoothly with compact support and first convolve with a narrow Gaussian. The regularizations converge with all fixed derivatives and are entire by the Gaussian integral on a compact support. Truncate their Taylor series on a larger complex ball and take a diagonal sequence. This gives polynomials $F_j,V_{ij}$ approximating $F,V_i$, with $F_j$ incorporating $F_0$ exactly. Use the three-parameter polynomial
$$
 F_j+\sum_{i=1}^3 t_i V_{ij}.
$$

For large $j$ and small parameters the complete zero wall is embedded, connected and one-sided. In the normal collar of the initial smooth wall it is a single graph by uniform monotonicity and the implicit function theorem. Outside this collar the sign is preserved on the compact remainder, including near the enclosing sphere. Only the negative set inside the ball is used. The graph and its first parameter derivatives converge in every fixed smooth norm to those for $F+\sum t_i V_i$, uniformly for small parameters. Near the circle all perturbations from $F_0$ vanish to order six in the transverse variables. The circle remains on the surface, and the full required five-jet follows by implicit differentiation. The reflected crossing remains transverse. All legality and chamber properties persist by the smooth crossing charts in O4, including absence of any additional common-fluid component. The spectral matrix map in O8 converges in $C^1$ in the three parameters to the initial one, by the smooth graph description, simultaneous collar pullbacks and the resolvent argument there. More explicitly, the collar charts can use the two crossing defining functions as coordinates transverse to the circle, with the edge coordinate unchanged. Away from the circle compatible maps are obtained by following the graph family in a parameter from old to new, solving the simultaneous normal velocity equations in the crossing tube and the single normal equations on single-face patches, then patching the velocities by a partition of unity. The flows preserve the surfaces by their normal velocities, and the coefficient bounds and their parameter derivatives converge. The derivative of the limiting matrix map at zero is invertible by choice of the controls. Multiplying by its inverse and subtracting from the identity gives contractions on a small fixed parameter ball for large $j$, with displacement of zero tending to zero. Thus one has parameters $t_j\to0$ restoring the entire doublet. In this approximation the controls need not be confined to the buried face, and the exterior is solved anew. All strict margins persist by convergence, including (O.11), by the actual pressure continuity and the full cluster estimates. Fix a single sufficiently large finite $j$.

The resulting wall is real analytic by the analytic implicit function theorem. A rotation tangent on an open patch would be tangent everywhere. As for (T9), the seam graph has $\rho=b+x+O(x^3)$ and the sixth-order angular term is nonconstant. The generator calculation there excludes any such patch. Noninvariance under $J$ follows from the sixth jet. Since $T_{10}$ is nonzero, equality is impossible even if we subsequently discard the entire chosen buried face and use another admissible smooth one at fixed exterior. The pressure determinant of the displayed starting pair addresses the **full** tuned two-dimensional space and does not assert equality of the pressure functions with its conormals.


## Reproducible finite algebra

```python
"""Exact wall response at frozen c2,c6. Only fractions and commuting symbols.
x,t are divided by b. y=u/(sqrt(2)*b), H=h/(sqrt(2)*b), B=b^2.
A=b^2 c2 and L=b^6 c6 denote the incident-to-edge coefficients in these units.
Subscripts j on H are Taylor degrees. A number of apostrophes denotes derivatives in theta.
"""
from fractions import Fraction as F
from math import comb

class P(dict):
    def __init__(self,data=0):
        if isinstance(data,str): data={(data,):1}
        elif not isinstance(data,dict): data={():F(data)}
        super().__init__({m:F(c) for m,c in data.items() if c})
    def __add__(self,other):
        v=self.copy()
        for m,c in P(other).items():v[m]=v.get(m,0)+c
        return P(v)
    __radd__=__add__
    def __neg__(self):return P({m:-c for m,c in self.items()})
    def __sub__(self,other):return self+(-P(other))
    def __rsub__(self,other):return P(other)+(-self)
    def __mul__(self,other):
        v={}
        w=P(other)
        for m,c in self.items():
            for n,d in w.items():
                a=tuple(sorted(m+n))
                v[a]=v.get(a,0)+c*d
        return P(v)
    __rmul__=__mul__
    def __truediv__(self,d):return self*F(1,d)
    def drv(self):
        v=P()
        for m,c in self.items():
            for i,g in enumerate(m):
                if g=='B':continue
                v+=P({tuple(sorted(m[:i]+(g+"'",)+m[i+1:])):c})
        return v
    def __str__(self):
        return ' + '.join(str(c)+'*'+'*'.join(m) for m,c in sorted(self.items())) or '0'

A,B,L,H6,H7,H8,H9=map(P,'A B L H6 H7 H8 H9'.split())
H={3:P(F(1,2)),4:P(-F(1,48)),5:B/30,6:H6,7:H7,8:H8,9:H9}
def op(p,k):
    return (-1)**k*(k+1)*(p.drv().drv()+p/4)+(B*p if k==0 else 0)

def mono(n,j,degree):
    # coefficient of y^degree in t^{n-j}x^j, t=y+H, x=y-H
    q={0:P(1)}
    for i in range(n):
        p=q.copy()
        for r,s in q.items():
            for l,c in H.items():
                k=r+l-1
                if k<=degree-n:p[k]=p.get(k,P())+(-1 if i<j else 1)*s*c
        q=p
    return q.get(degree-n,P())

def solve(N,input2,input6):
    coeff={}
    traces={}
    for n in range(2,N+1):
        # Here j is x degree
        coeff[n,0]=P()
        for j in range(2,n+1,2):
            s=coeff[n,j-2]*(n-j+2)*(n-j+1)
            for k in range(n-j+1):s+=op(coeff.get((n-2-k,j-2),P()),k)
            coeff[n,j]=-s/(j*(j-1))
        trail=sum((v*mono(l,j,n) for (l,j),v in coeff.items()),P())
        traces[n]=trail
        w=sum(comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2))
        if w: c=-trail/w
        else: c={2:input2,6:input6}.get(n,P())
        for j in range(0,n+1,2):coeff[n,j]+=c*comb(n,j)*(-1)**(j//2)
    return coeff,traces

def log_series(deg):
    # log(1+(2y+2H+2y^2+2H^2))/2 and sum a_j ((y-H)/R)^j
    def mul(f,g):
        return [sum((f[i]*g[k-i] for i in range(k+1)),P()) for k in range(deg+1)]
    def unit():return [P(1)]+[P()]*deg
    x=[P(int(k==1))-H.get(k,P()) for k in range(deg+1)]
    t=[P(int(k==1))+H.get(k,P()) for k in range(deg+1)]
    w=[2*s+q+r for s,q,r in zip(t,mul(t,t),mul(x,x))]
    log=[P()]*(deg+1)
    d=unit()
    v=unit()
    c=F(1)
    for j in range(1,deg+1):
        d=mul(d,w)
        c*=F(1-2*j,2*j)
        v=[q+c*r for q,r in zip(v,d)]
        log=[q+F((-1)**(j+1),2*j)*r for q,r in zip(log,d)]
    v=mul(x,v)
    g=unit()
    a=[]
    for j in range(1,deg+1):
        g=mul(g,v)
        assert g[j]==P(1)
        a.append(log[j])
        log=[q-a[-1]*r for q,r in zip(log,g)]
    assert not any(log)
    return a
if __name__=='__main__':
    coeff,trace=solve(10,A,L)
    for j in range(2,11):
        print('center',j,coeff[j,0])
        if j%4==2:print('trace',j,trace[j])
    print('P5')
    a=log_series(5)
    for j,p in enumerate(a,1):print(j,p)
    coeff,trace=solve(6,P(F(1,2)),P())
    assert not trace[6]
    assert coeff[4,0]==P(F(1,4))-(B+F(1,4))/24
    assert not coeff[3,0] and not coeff[5,0] and not coeff[6,0]
    assert a==[P(1),P(1),P(F(11,6)),P(F(95,24)),B/15+F(1189,120)]

```


Use AGENTS.md to verify the above proof for the statement.