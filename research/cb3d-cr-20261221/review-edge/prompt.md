Run_id: 20261221T103016Z_a7bf45d33cfb. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.

Prove Theorem E on the actual field, including its uniformity and parameter assertions, the fifth-order wall calculation and full degree-ten obstruction (T1)–(T8), the elementary starting-geometry assertions for (T9), and Theorem L on a genuine exterior logarithm. Thus under (E7) the first possible logarithm occurs at degree ten. Derive its coefficient from the true lower data and the quantitative lower bound (L1)–(L2), also at later first obstructions. Do not assume any of those coefficients are nonzero in (T9). Comparisons to historical labels such as PC and HT serve only as cross references and are not part of this theorem. No general CB decision is asserted.
. Proof:
# theorem thm:true_exterior_edge_pressure

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.

Prove Theorem E on the actual field, including its uniformity and parameter assertions, the fifth-order wall calculation and full degree-ten obstruction (T1)–(T8), the elementary starting-geometry assertions for (T9), and Theorem L on a genuine exterior logarithm. Thus under (E7) the first possible logarithm occurs at degree ten. Derive its coefficient from the true lower data and the quantitative lower bound (L1)–(L2), also at later first obstructions. Do not assume any of those coefficients are nonzero in (T9). Comparisons to historical labels such as PC and HT serve only as cross references and are not part of this theorem. No general CB decision is asserted.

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

For the specified choice $b^2=(4j_1^2-j_0^2)/3$, the following strict enclosures use rational arithmetic in **edge-poles.py**, with output **edge-poles.txt**.
$$
\begin{aligned}
 2.40482555&<j_0<2.40482556,\qquad
 3.83170597<j_1<3.83170598,\\
 4.20097990&<b<4.20097993,\\
 7.04028048&<R(e_x)-R(-e_x)<7.04028052.
\end{aligned}
$$
Here $j_n$ denotes the first positive zero of $J_n$. To verify that the brackets identify the first zeros put $s=x^2/4$, $F_n(s)=\sum_{k\ge0}(-s)^k/(k!(k+n)!)$. Then $J_n(x)=(x/2)^n F_n(s)$ and $F_n'=-F_{n+1}$. On $[0,4]$,
$$
 F_2(s)\ \ge\ \frac12-\frac{s}{6}+\frac{s^2}{48}-\frac{s^3}{720}>0
$$
by the alternating tail and monotonicity of the lower polynomial. Thus $F_1$ is strictly decreasing there and $F_0$ is strictly decreasing up to the first zero of $F_1$. The adjacent partial sums ending at powers $19,18$ certify both endpoint sign changes. At the poles the two exponents in (T9) have opposite signs and absolute values below one. The positive exponential is bounded below by its series through order 24 and above by adding twice the term of order 25. Use reciprocals for a negative exponent. This yields the enclosure above. The scripts use only Python standard libraries, with no floating point input.

Consequently the maximum dimensionless radial difference $W_{\max}$ is greater than $\pi$. We also obtain
$$
 1<(1-\pi^2/W_{\max}^2)^{-1}<1.24888006
$$
using $\pi<22/7$ and only the polar lower bound. The HT, review-tilt, §10 restrictions (42)–(43) require the latter inverse gap to be sufficiently large, without giving a threshold that could be applied here. No missing contradiction follows from those asymptotic bounds at this trial. This checks the radial starting conditions only. Neither the actual exterior coefficients in (T5) nor the multiplicity at the physical frequency for (T9) are specified by the trial or inherited from any other material.


# A positive Robin mismatch forced by a real exterior logarithm

## Theorem L

Use model frequency one and the one unit plane wave $p=e^{iz}$. Let $A$ be a legal smooth material, $B=MA$, with exactly the one-seam geometry of the question. The unbounded exterior of the union is $E$, there is no hidden common fluid, the chamber $Q=B\setminus\overline A$ is connected, and $G_A$ is obtained by joining $E$ and $Q$ across the open face $\Sigma$. The remaining walls are $I$ and $M\Sigma$, which join smoothly along the circle to make $\partial A$. Assume the hypotheses and five-jet (E7) of Theorem E. In particular $\nu$ is directed from $Q$ into $E$ at $\Sigma$. Let $q=\partial_\nu Z$ for the true outgoing experiment on this exterior. Let $C=R+iH$ be as in the question, $H\ge c_*\,\mathrm{Id}$, $\|C\|\le C_*$. Use any $H^1$ weak solutions $v_j$ of (1) and set
$$
 \Phi=\sum_{j=1}^2\int_\Sigma\overline{\gamma v_j}\,H\gamma v_j\,dS,
 \qquad \delta=\|T_{10}\|_{L^2(S^1,d\theta)} .
$$
Here $\gamma$ is the face trace and $T_{10}$ is evaluated on $Z$ by (E4) or (T4). The first expression equals $-\Im\operatorname{tr} V$ by testing each equation with the solution, taking imaginary parts and using the real $g_j$. For each integer $N\ge10$ there are positive constants such that, for $0<\eta\le\eta_0$,
$$
 \sqrt\Phi\ \ge\ a_N\eta^{21/2}
            \big(\delta-b_N\eta^{N-19/2}\big).                \tag{L1}
$$
In particular another constant gives
$$
 \sqrt\Phi\ \ge\
 c_N\min\{\delta,\delta^{\,1+21/(2N-19)}\}.                   \tag{L2}
$$
More generally, if the first possible logarithm is at $m=2\bmod4$, $m\ge10$, with all lower obstructions zero, replace $10$ by $m$, $\delta$ by $\|T_m\|_2$, $21/2$ by $m+1/2$, $N-19/2$ by $N+1/2-m$, and $21/(2N-19)$ by $(2m+1)/(2N+1-2m)$ for $N\ge m$.

For a fixed exterior and fixed $C_*,c_*$ the constants are uniform under the following priors on the buried walls.

* The smooth materials $A$ lie inside a fixed ball with a fixed margin. They possess uniform embedded boundary charts of positive size with controlled derivatives and inverse coordinate bounds through $N+4$. Include a common normal collar radius, uniform constants for extending $H^1$ out of $G_A$ in the ball, and a bounded number of charts. The extension constants also follow by reflection in such charts.
* The truncated Dirichlet radiation inverse on $G_A$ has a common bound in the $H^{-1}$ to $H^1$ sense specified below, on a fixed enclosing sphere. This bound exists in particular for a compact smooth family of legal $A$ in such charts.

For the fixed exterior, (L1) uses only a finite collection of its local graph bounds, the local $H^1$ norm of $Z$, the fixed face trace constants and $b$ bounded above and away from zero. Thus uniform versions hold with those additional controls also when the exterior varies. No inverse of a chamber Dirichlet problem or estimate on its eigenvalue gaps occurs. A nonzero $\delta$ excludes equality for each legal completion even without uniform priors. A common strictly positive lower bound over a family uses the stated controls and a uniform positive lower bound for $\delta$.

## Proof

### The smooth-material source estimate

Here is a construction and proof of the radiation inverse used in this argument. Enclose the geometry strictly in $B_R$, writing $R$ for the radius only in this construction. Write $D=G_A\cap B_R$, $S_R=\partial B_R$, and
$$
 \mathcal H=\{w\in H^1(D)\mid w|_{\partial A}=0\}.
$$
Use the $H^1$ norm and the antidual $\mathcal H^*$ for sources. At $S_R$ the exact outgoing Dirichlet-to-Neumann operator $\mathcal T$ has multiplier
$$
 \lambda_\ell=h_\ell^{(1)\prime}(R)/h_\ell^{(1)}(R)
$$
on the spherical harmonics of degree $\ell$. This follows by separation of variables and selection of the outgoing radial solution.

For completeness let $v(r)=r h_\ell^{(1)}(r)$, $L=\ell(\ell+1)$. It solves $v''+(1-L/r^2)v=0$ and is $e^{ir}$ times a polynomial in $1/r$ of degree $\ell$ with leading constant of modulus one. Indeed, substituting $e^{ir}\sum a_j r^{-j}$ gives $2i(j+1)a_{j+1}=(j(j+1)-L)a_j$, which terminates. Thus $P=|v|^2$ has only even powers of $1/r$ and satisfies
$$
 P'''+4(1-L/r^2)P'+4L r^{-3}P=0 .
$$
Its coefficients $P=\sum_{j=0}^\ell p_j r^{-2j}$ have $p_0=1$ and
$$
 p_j=\frac{(2j-1)(L-j(j-1))}{2j}\,p_{j-1}>0
 \quad (1\le j\le\ell).
$$
The constant $\Im(\bar v v')$ is one by evaluation at infinity. Hence
$$
 -(\ell+1)/R\le\Re\lambda_\ell\le-1/R,\qquad
 0<\Im\lambda_\ell=1/P(R)\le1.
$$
In particular $\mathcal T$ maps $H^{1/2}$ boundedly to $H^{-1/2}$, by the spherical harmonic norm characterization. It is symmetric for the bilinear pairing by use of a real orthonormal harmonic basis.

The form
$$
 a(w,\chi)=\int_D(\nabla w\cdot\nabla\bar\chi-w\bar\chi)
                -\int_{S_R}(\mathcal T w)\bar\chi
$$
is bounded on $\mathcal H$. Adding twice the volume mass makes it coercive. The mass term is compact as a map into $\mathcal H^*$ by Rellich compactness. In the kernel the imaginary part forces every spherical boundary coefficient to vanish. The weak normal derivative then vanishes there too. Extending by zero across the sphere gives a Helmholtz solution through the sphere, identically zero by interior uniqueness and connectedness. Here $D$ is connected because $G_A$ is connected and the annulus around the sphere contains no obstacle, so paths may be rerouted there. Lax–Milgram and the compact Fredholm alternative now give the inverse and its finite norm $M_A$. In a compact family described above, close walls are related by $C^1$-small global changes of variables equal to the identity near $S_R$. For instance one can extend normal graphs by a cutoff in normal coordinates. Pulling back the form changes its coefficients continuously in operator norm. A finite cover and the local Neumann series give a common $M_A$.

For $f\in L^2(D)$ supported well inside $B_R$, take $\psi$ with
$$
 a(\psi,\chi)=-\int_D f\bar\chi .
$$
Thus $(\Delta+1)\psi=f$, $\psi=0$ on $\partial A$ and $\partial_r\psi=\mathcal T\psi$ on the enclosing sphere. We only use this boundary relation. The estimates are
$$
 \|\psi\|_{H^1(D)}\le M_A\|f\|_{\mathcal H^*},\qquad
 \|\psi\|_{H^2(D')}\le C(\|f\|_2+\|\psi\|_{H^1(D)}),           \tag{L3}
$$
where $D'=G_A\cap B_{R'}$ for a fixed $R'<R$ still enclosing the geometry with a margin. The second estimate is local up to the smooth Dirichlet wall. In a flattened half-ball use a tangential difference quotient of $\psi$ with a smaller cutoff, testing the equation by the negative backward quotient of that cutoff-squared times the quotient. The source pairs against a function of $L^2$ norm controlled by the localized quotient gradient plus the old $H^1$ norm. The differentiated matrix is bounded by the chart $C^2$ bound. Cauchy's inequality and ellipticity absorb the gradient term, yielding all second derivatives with a tangential index. Solve the equation for the pure normal derivative using the strictly positive normal coefficient. Interior charts use the same proof in all directions. Summing the local estimates gives (L3).

We also need a local smooth Taylor bound on $U_A$. Its truncated form has right side $\int_{S_R}(\partial_r p-\mathcal T p)\bar\chi$, fixed by the incident plane wave. Thus its $H^1$ norm is bounded by a constant times $M_A$. For the homogeneous equation the same local regularity proof iterates. At each step apply tangential derivatives of the next order with a cutoff, still with zero boundary trace, and commute coefficients. In nondivergence form each commutator after $j$ tangential derivatives uses derivatives of the solution of order at most $j+1$ and chart derivatives of order at most $j+2$. The $H^2$ estimate bounds the derivatives of total order $j+2$ having at most two normal factors. Differentiating the equation and solving for the remaining derivatives in increasing number of normal factors supplies the rest. This gives local $H^{N+3}$ and hence $C^{N+1}$ bounds up to the wall in three dimensions with the indicated priors. Multiplication by $\sqrt{\rho/b}$ in the fixed edge collar preserves those bounds. One-sided Taylor estimates follow either in the charts or by local extension. In a flattened chart extension through order $N+1$ can be performed by a finite linear combination of reflections at distinct positive scales with coefficients matching the derivatives of orders $0,\ldots,N+1$ by a Vandermonde system.

### Transposition from the jump

For small $\eta>0$ let $\mathcal A_\eta$ be the full tube of transverse annular sectors
$$
      \eta<r<2\eta,\qquad |\varphi|<\pi/8,\qquad \theta\in S^1 .
$$
This lies in $E$ for $\eta\le\eta_0$ by the opening and the uniform collar. Its distance to $\partial A$ is at most $2\eta$ by comparison with the circle. For $f$ supported in this tube, normal integration from the zero Dirichlet trace gives
$$
 \|\chi\|_{L^2(\mathcal A_\eta)}\le C\eta\|\chi\|_{H^1(D)}
 \quad(\chi\in\mathcal H),
 \qquad \|f\|_{\mathcal H^*}\le C\eta\|f\|_2 .
$$
Indeed integrate the squared normal derivative along normal segments in the full $2\eta$ collar and use the bounded normal Jacobians. Therefore (L3) gives $\|\psi\|_{H^1}\le C\eta\|f\|_2$ and $\|\psi\|_{H^2(D')}\le C\|f\|_2$. We have
$$
 \|\psi\|_{L^2(\Sigma)}+\|\partial_\nu\psi\|_{L^2(\Sigma)}
                        \le C\sqrt\eta\|f\|_2 .               \tag{L4}
$$
For this, extend $\psi$ and each first derivative as separate $H^1$ functions from $D'$ to a neighborhood of $\Sigma$, by cutoff and ordinary reflection in the smooth boundary charts, with bounded $L^2$ and $H^1$ extension norms. Use
$\|w\|_{L^2(\Sigma)}^2\le C\|w\|_2\|w\|_{H^1}$
there. This follows by integrating the derivative of the squared modulus with a cutoff along normals to local smooth extensions of $\Sigma$, with Cauchy's inequality. Restriction back to the face including arbitrarily near the edge costs no extra constant. Applying it to the gradient gives the square-root gain.

Set $v=v_1+i v_2$ and consider the piecewise difference
$$
 D_E=U_A-Z\ \text{in } E,\qquad D_Q=U_A-v\ \text{in } Q .
$$
Its value jump from the $E$ side to the $Q$ side is $-\gamma v$ and its same-direction normal derivative jump is $q-\partial_\nu v=C\gamma v$. For smooth compactly supported $f$ in $\mathcal A_\eta$, bilinear Green identities yield
$$
 \int_{\mathcal A_\eta} D_E f
   =-\int_\Sigma \big(\gamma v\,\partial_\nu\psi
                           +\psi\, C\gamma v\big)\,dS .        \tag{L5}
$$
In detail, for a homogeneous piece $D_i$ the integrand on its boundary is $D_i\partial_{\nu_i}\psi-\psi\partial_{\nu_i}D_i$ with $\nu_i$ its exterior normal. At $S_R$ the outgoing relation holds for $D_E$ because both totals have exactly the same incidence. The two sphere terms therefore cancel by bilinear symmetry of $\mathcal T$. The ordinary wall terms vanish on $I$ and $M\Sigma$. For $v$ in $Q$ use its weak equation with the conjugate of $\psi$ as test, permitted since $\psi$ vanishes on $I$. Integration by parts on $\psi$ uses its $H^2$ regularity. This avoids any normal trace requirement for $v$ on $I$ or at the seam. In $E$ one can excise $r<\epsilon$ and let $\epsilon\downarrow0$. The new face has area $O(\epsilon)$ and $Z,\nabla Z$ are bounded there by (E2), while $\psi$ and $U_A$ are smooth up to the seam for these tests. There is no line contribution. At $\Sigma$ the exterior normals are $\nu$ for $Q$ and $-\nu$ for $E$, which gives exactly (L5).

Because $\|\gamma v\|_2\le (2\Phi/c_*)^{1/2}$, (L4)–(L5) and density of the tests show
$$
  \|U_A-Z\|_{L^2(\mathcal A_\eta)}\le C_{\rm tr}\sqrt{\eta\Phi}.
                                                               \tag{L6}
$$
Here $C_{\rm tr}$ uses (L3), the chart and trace bounds and the factor $(1+C_*)\sqrt{2/c_*}$. In particular no differentiability of $C\gamma v$ was used.

### A radial projection on the same annulus

Put $\xi=t+ix=\eta s_0 e^{i\varphi}$, $1<s_0<2$. First take $m=10$. At each fixed $\theta,\varphi$ project in $L^2((1,2),s_0\,ds_0)$ onto the orthogonal complement of the span of
$$
 s_0^j\ (0\le j\le N),\qquad
 s_0^j(\log s_0)^l\ (10<j\le N,\ 1\le l\le N).
$$
The powers of logs in (E2) never exceed $N$ through order $N$. At each recursion step boundary substitution and the PDE preserve or reduce the maximal preceding log degree, and solving the projected resonant equation adds at most one. Denote the norm of the projection of $s_0^{10}\log s_0$ by $\Lambda_N$. This is strictly positive. Under $w=\log s_0$, the functions are $e^{jw}$ times polynomials in $w$, linearly independent in the indicated powers. To isolate an exponent, apply powers of $\partial_w-j'$ killing all the others. On the selected polynomial each factor becomes differentiation plus a nonzero constant and is invertible. The number $\Lambda_N$ can also be obtained from the finite Gram matrix.

Use this norm-one projection on
$$
 \sqrt{\rho/b}\,(U_A-Z)=\sqrt{\rho/b}\,U_A-W .
$$
It kills the entire transverse Taylor polynomial through order $N$ of the first term and all the displayed expansion of $W$ through $N$ except the $s_0^{10}\log s_0$ part. In particular the factor $\log\eta$ and the term $-\varphi\sin(10\varphi)$ disappear. The surviving norm in $s_0\,ds_0\,d\varphi\,d\theta$ is
$$
 \eta^{10}P_N\delta,\qquad
 P_N=\frac4\pi\Lambda_N
      \|\cos(10\varphi)\|_{L^2(-\pi/8,\pi/8)}>0.
$$
All remainder terms in this norm are bounded by $B_N\eta^{N+1/2}$ from the smooth Taylor estimate and (E2). The physical volume form is $\rho\,\eta^2 s_0\,ds_0\,d\varphi\,d\theta$. Thus
$$
 \|U_A-Z\|_{L^2(\mathcal A_\eta)}
 \ \ge\ \sqrt b\,\eta
       (P_N\eta^{10}\delta-B_N\eta^{N+1/2}).                  \tag{L7}
$$
Equations (L6) and (L7) give (L1) with $a_N=\sqrt b\,P_N/C_{\rm tr}$ and $b_N=B_N/P_N$, increasing $b_N$ if necessary to make it positive. For $\delta>0$ choose
$$
 \eta=\min\{\eta_0,(\delta/(2b_N))^{1/(N-19/2)}\}.
$$
This yields (L2) and the case $\delta=0$ is immediate. With all lower resonances compatible, exactly the same projection with $m$ in place of ten proves the stated generalization since $|\sin(m\pi/4)|=1$.

The constants are not asserted to remain bounded as $N$ increases. In particular, taking $N\to\infty$ in the finite-prior result would not prove a linear bound in $\delta$. For fixed $N$ the estimates give a quantitative obstruction to any sequence with $\Phi\to0$ on a bad exterior that keeps all the listed bounds. This includes sequences crossing chamber resonances of arbitrary multiplicity.


## Reproducible finite algebra

### edge-ten.py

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

### edge-poles.py

```python
"""Rational bounds on the input b and the polar gap. No numerical Bessel implementation."""
from fractions import Fraction as F
from math import factorial

def J(n,x):
    s=x*x/4
    vals=[(-s)**k/(factorial(k)*factorial(k+n)) for k in range(20)]
    assert 0<s<4
    return sum(vals),sum(vals[:-1])
def expplus(x):
    assert 0<x<1
    val=sum(x**k/factorial(k) for k in range(25))
    return val,val+2*x**25/factorial(25)
def show(name,L,U,d=8):
    m=10**d
    print(name,F(L*m//1,m),F((U*m//1)+1,m))
    print("  decimals",int(L*m)//m,".",str(int(L*m)%m).zfill(d), '..',int(U*m+1)//m,".",str(int(U*m+1)%m).zfill(d))
def p(B,sg):
    return F(1,2)*sg+(F(1)+F(95,24)+sg*(1+F(11,6)+B/15+F(1189,120)))/65
assert F(1,2)-F(4,6)+F(4**2,48)-F(4**3,720)>0
j0=F(240482555,10**8),F(240482556,10**8)
j1=F(383170597,10**8),F(383170598,10**8)
for k,(a,b) in enumerate((j0,j1)):
    assert J(k,a)[0]>0>J(k,b)[1]
L,U=(4*j1[0]**2-j0[1]**2)/3,(4*j1[1]**2-j0[0]**2)/3
show("b^2",L,U)
from math import isqrt
s=10**9
l,u=F(isqrt(int(s*s*L)),s),F(isqrt(int(s*s*U))+1,s)
assert 4<l<u
show("b",l,u)
delta=l*(expplus(p(L,1))[0]-1/expplus(-p(L,-1))[0])
Delta=u*(expplus(p(U,1))[1]-1/expplus(-p(U,-1))[1])
show("pole gap",delta,Delta)
assert delta>7
show("HT R",F(1),1/(1-(F(22,7)/delta)**2))

```


Use AGENTS.md to verify the above proof for the statement.