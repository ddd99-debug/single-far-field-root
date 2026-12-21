# theorem thm:third_true_carrier

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.

Use the entire proof of U, RA and MV in their respective chapters below with all their actual premises. In RA and wherever RI5 is used, RV later in the manuscript supersedes all former instructions on the scalar kernel slots. All increments must use these projections. Omit any optional extensions not needed for the theorems being proved. The common conventions in OM1–2 give the low jets referred to in RC as NS1–2. Prove the stated OM, OC, RC and LG for the true physical loss and same prescribed incident wave, and in addition prove the following theorem with all its conclusions. Verify the entire chain of estimates used for it. No general uniqueness or counterexample is asserted.

Only the radius-twelve case is claimed. Disregard the optional CI and CU large-index paragraphs and any claim limited to an entirely different auxiliary geometry. 
# The next physical carrier term and a third-order repair

## RD1. Experiment and scope

Use the MV2 initial rooms and the exterior of RG1. We retain the unit physical incident wave $e^{iz_{\rm phys}}$, reflection $M$, auxiliary symmetry $J$, arclength $\sigma=b\theta$, and the rotated real coordinates of RC1 for the physical pair. This is a continuation of RC and LG. Letters $x=r/\eta$, $y=\log x$, $\alpha=3\pi/2$ and the ray subscript $o$ have the meaning of OM and LG. Use $D>4$ fixed, $\eta=a^D$, and $t=\eta^{B_*}$ with a sufficiently large fixed $B_*$ for any prescribed finite list of small graph costs. The buried sign is the one for the graph $u=B(-r,\sigma)$ in RC. The exposed height is a real normal height directed from the room into the exterior.

**Theorem RD.** There are actual buried motions formed by the ordinary profiles and compensated oscillations of RC, with radial supports
$$
       |\log (r/\eta)|\le 2|\log\eta|^{2/3},
$$
and actual exposed heights $h$ in the MV4 neighborhood, such that
$$
  \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
             \Phi_{\rm new}(h)=o(t^2\eta^9),\qquad
   \|h\|_{C^k}\le C_k t\eta^{-k}                                \tag{RD.1}
$$
for every fixed $k$ in the last estimate. The quantities on the left use the physical recalculated envelope, both pressures, area and four-power impedance at each surface. The limiting profiles $F,R$ are the same nonzero ones as in LG2. They are retained with the finite positive tensor realizations below. Each mechanism alone still has the obstruction $c t^2\eta^7$ throughout the allowed outer height neighborhood. As in LG, by a diagonal selection one can make all graph changes tend to zero in every fixed smooth norm. The same proof gives (RC.4) with $N=12$ and $\|W\|_{\mathcal X}\le C t\eta$. No new incidence or remote data are introduced. We do not restore the original doublet after the motions.

There are two different issues at this order. The uncorrected LG tensor has a nonzero third-order transverse signal in the strip, even allowing a fresh ordinary velocity at the next power. But it can be removed by changing the angular diagonal at relative order $\eta$. The uniform physical inequality $|\eta x U|\le\sqrt{X D_1}$ is met **for the corrected, varying profiles**. RG still applies at the leading profile level if a single fixed positive radial coefficient is imposed. We first calculate and solve the strip equations, and then give the error bounds in the true outgoing problem.


Prove RD with its RF lower bound, and RF with the wider consequence in RF5. Check also the complete RG physical coefficient selection and moment positivity argument. In particular verify the third-order repair, the simultaneous actual positivity and error estimates, and the nonzero returning coefficient despite removal of the lower orders. The selection has no optional cap. Check all the dependencies required for these conclusions.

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

For these fixed envelopes **every** admissible buried wall fails the true equal-far-field test. Indeed equality would identify $Z$ on the exterior with the restriction of the true smooth-wall total field of $A$, by Rellich, reflection and exterior uniqueness. Smooth boundary regularity gives a Taylor expansion to order ten up to the seam, contradicting the logarithm.  This last observation is pointwise in the wall. The optional quantitative O7 is outside this theorem.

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


# Effect of an exterior annulus on the physical free coefficients

## P1. Statement

We retain the model, $W$, $H$, $c=c_2$ and the reflected, five-jet-fixed edge of Theorem O and the expansion theorem E. Put
$$
 L_0=1+b^{-2}(\partial_\theta^2+1/4),\qquad m=6,10,14,\ldots,\qquad
 \sigma=\sin(m\pi/4).
$$
The letter $m$ here is the degree of a free exterior amplitude. Thus $m+4$ is the order at which that amplitude participates in the next obstruction. Use the log-degree-zero center normalization of Theorem E even in the presence of earlier logarithms. All coefficients come from the outgoing solution with the prescribed incident wave.

Choose a real bump $\chi\in C^\infty_c(1,2)$ such that
$$
                   \int s^{-m}\chi(s)\,ds=0,\qquad
                   \int s^{2-m}\chi(s)\,ds=1.                    \tag{P.1}
$$
Two bumps in disjoint subintervals suffice by the strict increase of $s^2$. For a real smooth periodic $D(\theta)$ change the positive arm and its mirror by changing the positive argument part of $H$ to
$$
          H_\lambda(u,\theta)=H(u,\theta)+\lambda F_\delta(u,\theta),
       \qquad F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta).
                                                                    \tag{P.2}
$$
The buried arm is unchanged. For each fixed $\delta$ this motion is flat at the seam.

**Lemma P.** For $\delta\downarrow0$ and $\lambda$ in any fixed bounded interval, the lower free coefficients $c_l$, $l<m$, change by $o(1)$, and
$$
 \begin{split}
 c_m[H_\lambda]-c_m[H]
    &=\lambda\,{\cal D}_m(c,D)
       +{\bf1}_{m=6}\lambda^2 \kappa\,cD^2+o(1),\\
 {\cal D}_m(c,D)&=-\frac{8\sigma}{\pi}
        \left\{\frac{L_0(cD)}{4(m-1)}-\frac{D L_0 c}{12}\right\}.
 \end{split}                                                        \tag{P.3}
$$
Here $\kappa$ is real. Remainders are small in every fixed $C^j(S^1)$ and after one $\lambda$ derivative. The assertion also holds for a baseline varying with $\lambda,\delta$ in fixed smooth charts and tending to a fixed smooth baseline in every required finite norm, including its first two parameter derivatives. In this version the coefficients on the right are evaluated at the varying baseline and a derivative differentiates both the baseline and the annular motion. Only finitely many chart and parameter derivative bounds are needed for any given output norm.

The quadratic term is relevant at $m=6$ but makes no contribution to the projection by $\Im(\bar c\,\cdot)$. In particular
$$
 \Im(\bar c\,{\cal D}_m(c,D))
   =-\frac{4\sigma}{\pi(m-1)b^2}
        \bigg(\omega D'-\frac{m-4}{6}\omega'D\bigg),
                \qquad \omega=\Im(\bar c c').                      \tag{P.4}
$$
This identifies a transport coefficient different from that of a direct jet in the order $m+4$ trace.

## P2. Bounds for localized perturbations

First hold the baseline fixed. In its flattened collar coordinates $(U,A,\theta)$ of E, namely $u=U+H(A,\theta), a=A+H(U,\theta)$, implement (P.2) by
$$
        (u,a)\longmapsto
       \big(u+\lambda F_\delta(A,\theta)\beta(U/\delta),
             a+\lambda F_\delta(U,\theta)\beta(A/\delta)\big),
$$
where $\beta=1$ near zero, supported in $[0,1/2)$ on the nonnegative axis. The angular variable is unchanged. Denote the displacement per unit parameter by $V$. Its support lies at $c_0\delta<r<C_0\delta$ for fixed constants $0<c_0<C_0$ and $r^2=u^2+a^2$. The first derivatives are $O(\delta^{m-4})$, also with any fixed number of $\theta$ derivatives in these charts. The scaled derivatives $\delta\partial_U,\delta\partial_A$ preserve all these bounds. Use the weighted equation (E1) in this collar. One can realize it in the global weak problem by conjugating with the factor $\sqrt{\rho/b}$ near the seam, continued as a smooth positive multiplier equal to one away from the seam and near the enclosing sphere. The change in the weak problem is entirely local.

Pull the perturbed field back by this displacement. For a complex perturbation parameter $z$ in $|z|\le \epsilon\delta^{4-m}$, $\epsilon$ sufficiently small, the pulled-back operator is an analytic small perturbation of the baseline by the Jacobian formulas. For real parameters it is the exact exterior equation. As in O2, the truncated outgoing inverse is uniformly bounded and the incident datum on the enclosing sphere does not change. The unperturbed field and all its tangential derivatives have $H^1$ norm $O(\delta^2)$ on the perturbation shell by the leading degree in E. It follows that the difference of the pulled-back fields has $H^1$ norm $O(\delta^2)$ throughout the truncated domain on this parameter disk. The same holds after any fixed number of angular derivatives in a smaller fixed collar. In fact the right side of the difference equation is the changed form acting on the old field, supported on the shell, with angular derivatives bounded by $C_j\delta^2$ as divergence-form data. Apply angular difference quotients in the baseline chart as in (E10). The coefficient commutators are bounded uniformly in $\delta$ since only angular derivatives of first derivatives of the displacement occur, and the localized energy estimate closes by induction.

Let $Y_j^{\rm mat}$ be the coefficient of $z^j$ for $j\ge1$, with no extra factorial. Cauchy's estimates give
$$
        \|Y_j^{\rm mat}\|_{H^1}\le C(C'\delta^{m-4})^j\delta^2       \tag{P.5}
$$
and the corresponding estimates with finitely many angular derivatives in the collar. The same estimates hold in every fixed scaled $C^k$ on enlarged shells containing the motion and bounded away from the edge in scaled variables. To see this, on such shells scale both transverse variables by $\delta$ and retain $\theta$. Transverse gradient energy is invariant and the transverse $L^2$ bound follows from angular-section Poincaré in the wedge using the zero wall traces. The equation there has uniformly elliptic transverse principal part with bounded scaled derivatives. Tangential and mixed terms can be moved to the right as in (E11) using the already obtained angular bounds. The coefficients are uniformly smooth in the scaled variables, even on the parameter disk after taking $\epsilon$ small. The source for the pulled-back difference has the same scaled smooth bounds of order $\delta^2$ by E. The strip estimates of (E11), differentiation along the sides and solution for the normal second derivative give the stated bounds on smaller shells. The estimates are uniform up to their smooth faces. Cauchy's formula applies first in the energy topology and yields the stronger bounds by the local estimates or weak integration of the uniformly bounded derivatives.

The Eulerian first and second coefficients $Y_1,Y_2$ equal the material ones off the support and satisfy
$$
 \begin{split}
    Y_1&=Y_1^{\rm mat}-V\cdot\nabla W,\\
    Y_2&=Y_2^{\rm mat}-V\cdot\nabla Y_1-\tfrac12 V^{\mathsf T}\nabla^2 W V .
 \end{split}
$$
All derivatives here are in $(u,a)$ at fixed $\theta$. Thus (P.5) and the scaled shell bounds persist for $Y_1,Y_2$, by the scaled bounds on the original field. Each solves (E1) on the baseline domain in the collar. Differentiating the exact Dirichlet trace gives on the positive face
$$
 Y_1=-F_\delta W_a,\qquad
 Y_2=-F_\delta (Y_1)_a-\tfrac12 F_\delta^2 W_{aa},                   \tag{P.6}
$$
and the reflected formulas hold on the other face. In particular the coefficients of these Eulerian fields at the seam are identical to those of the material derivatives there. The equalities use deformation by the straight graph displacement (P.2), with no alteration of the incident field.

We record a direct consequence of the strip proof for extracting coefficients close to the edge. Suppose an even field $Y$ solves (E1) on $r<c_0\delta$, has zero wall traces there, and the energies of the requisite flattened angular derivatives are bounded in norm by $E_0$. For $l\le m$ the extracted free amplitudes satisfy
$$
             \|c_l[Y]\|_{C^k}\le C_k\delta^{-l}
                         (1+|\log\delta|)^N E_0                    \tag{P.7}
$$
for a finite $N$ depending on the extraction order. Indeed rescale $r=\delta R$. The rescaled graph $H(\delta s,\theta)/\delta$ is uniformly smooth in the required finite norms. The scaled equation has angular and potential operator $\delta^2 L(\delta T)$ where $T=t/\delta$. No inverse power of its angular coefficient is needed. The input to (E11) is provided directly by the assumed tangential energy, and the strip equation and all subsequent estimates in E use only transverse ellipticity and upper bounds for the other coefficients. The transformed scaled $L^2$ bound in the inner collar follows from the zero-trace Poincaré inequality in angular sections as above. Thus all scaled log coefficients through degree $m$ are bounded by $C_k E_0$. Undoing $\log r=\log\delta+\log R$ gives (P.7).

Apply (P.7) to (P.5), or to the Taylor remainder by summing the energy estimates on $|z|$ bounded. For $l\le m-4$ all changes are $O(\delta^2(1+|\log\delta|)^N)$. At $l=m$, terms from order two on are $O(\delta^{m-6}(1+|\log\delta|)^N)$ and from order three on $O(\delta^{2m-10}(1+|\log\delta|)^N)$. These estimates allow one derivative on bounded parameter intervals. It remains to calculate the linear term at all $m$ and the quadratic term at $m=6$.

## P3. A local singular test with an integrable residual

For any smooth periodic test $\psi(\theta)$ construct a local even function $K$ with zero face traces, supported in the collar, starting as
$$
 K=r^{-m}\psi\cos(m\varphi)+
 r^{2-m}\left(\frac{L_0\psi}{4(m-1)}\cos(m\varphi)
              -m h_3\psi\cos((m-2)\varphi)\right)
           +O_{\rm ann}(r^{3-m}(1+|\log r|)^N).                    \tag{P.8}
$$
Here $\varphi=\arg(t+ix)$ and $h_3=1/(4b^2)$. The residual $(\Delta_{t,x}+L(t))K$ is in $L^2$ in the collar. To construct $K$, use the angular recurrence (E13) from degree $-m$ through degree $2$. There is no degree $1-m$ correction since the faces have no quadratic wall term and the first lower-order operator is of relative degree two. The particular coefficient at $2-m$ follows from $(2-m)^2-m^2=-4(m-1)$. The leading wall error at that order is $\sigma m h_3\psi$ and $\cos((m-2)\pi/4)=\sigma$, giving the other term in (P.8). At higher orders the same polynomial-in-log recurrence works at negative resonant degrees by invertibility of $2l+\partial_{\log r}$ on polynomials for $l\ne0$. Degree zero has no Dirichlet angular kernel. Choose any fixed zero convention for free terms. Subtract the remaining equal traces on the two actual faces as a function of $(r,\theta)$ constant in $\varphi$. These traces are $O_{\rm ann}(r^3(1+|\log r|)^N)$ since the two faces can be parametrized by $r$. A smooth radial cutoff then gives the claimed test. Its residual is $O_{\rm ann}(r(1+|\log r|)^N)$ near zero. All these constructions are linear combinations of finitely many $\theta$ derivatives of $\psi$ with smooth coefficients away from the edge and the indicated bounds after fixed angular differentiations of the coefficients.

For $Y=Y_1,Y_2$ apply Green's identity on a collar cut at $r=\epsilon$, with volume $du\,da\,d\theta$ in (E1) and bilinear pairings. The conormal on the positive arm times the coordinate measure is $(H_u\partial_u-\partial_a+\rho^{-2}H_\theta\partial_\theta)\,du\,d\theta$. Since $K$ vanishes there, its conormal is $-(1+H_u^2+\rho^{-2}H_\theta^2)K_a$ in this measure. The two arms contribute equally. At the inner cylinder the constant term involving $c_m[Y]$ in the integral of $K\partial_\nu Y-Y\partial_\nu K$ is
$$
 -2m\int_{-\pi/4}^{\pi/4}\cos^2(m\varphi)\,d\varphi
             \int \psi c_m[Y]\,d\theta
                   =-\frac{m\pi}{2}\int\psi c_m[Y]\,d\theta .
$$
All other constant terms are finite differential pairings with free coefficients of strictly lower degrees. Indeed insert E through order $m$ and (P.8) with its finite continuation, expanding the angular endpoints at $r=\epsilon$. The only occurrence of $c_m[Y]$ uses the leading term of $K$ and the constant endpoints. Powers below zero or logarithms at exponent zero cancel in the integrated identity since the remaining integrals have limits. The contribution of all other constant terms tends to zero with $\delta$ by (P.7). The bulk residual paired with $Y$ tends to zero by (P.5). Therefore
$$
 \int\psi c_m[Y]\,d\theta=
        \frac4{m\pi}\int Y(u,H,\theta)K_a(u,H,\theta)
                     (1+H_u^2+\rho^{-2}H_\theta^2)\,du\,d\theta+o(1).
                                                                    \tag{P.9}
$$
Here the error is small in any fixed $C^j$ as a function paired against $\psi$. For the finite lower terms integrate derivatives of $\psi$ by parts on the circle and use (P.7) at higher angular orders. For the bulk residual first pull the integration back to the fixed quadrant, transfer the finite angular derivatives of $\psi$ there and use Cauchy–Schwarz, (P.5) and angular Sobolev embedding. This gives the bound directly in the indicated strong norms.

On the true positive wall,
$$
 \begin{split}
 K_a&=m\sigma u^{-m-1}
        \left(\psi+\frac{u^2L_0\psi}{4(m-1)}
              +O(u^3(1+|\log u|)^N)\right),\\
 W_a&=2cu-\tfrac16 u^3 L_0 c+O(u^4),\qquad W_{aa}=O(u^2).
 \end{split}                                                        \tag{P.10}
$$
Indeed the angular derivative of the last cosine in (P.8) vanishes on the straight face, and evaluation of the leading derivative at $a=H=O(u^3)$ instead of zero gives only relative order four because the leading harmonic is odd across the straight face. For $W$ the degree-three term vanishes and degree four is
$$
       -\tfrac1{12} L_0 c\,r^4\cos(2\varphi)+2c h_3 r^4\cos(4\varphi).
$$
The second term has zero normal derivative at the straight face. These formulas prove (P.10).

Substitute $Y_1$ from (P.6) into (P.9), noting the metric factor is $1+O(u^4)$. The order $\delta^{-2}$ term vanishes by the first moment in (P.1), there is no order $\delta^{-1}$, and the next term is
$$
    -\frac{8\sigma}{\pi}\int D\left(
                     \frac{c L_0\psi}{4(m-1)}
                    -\frac{\psi L_0 c}{12}\right)d\theta .
$$
Moving $L_0$ onto $cD$ gives the first linearly varying term of (P.3). The shell remainder in (P.10) contributes $O(\delta(1+|\log\delta|)^N)$ with any prescribed number of angular derivatives after the same integrations by parts.

## P4. The real quadratic correction

Let $m=6$. On compact meridian annuli in scaled variables $s=u/\delta,\ v=a/\delta$ the functions $\delta^{-4}Y_1$ converge, up to the moving sides and with every fixed number of derivatives in scaled charts, to
$$
                        c(\theta)D(\theta)\,{\cal U}(s,v) .
$$
The real function $\mathcal U$ is harmonic on the positive quadrant, has finite transverse Dirichlet energy, and traces $-2s\chi(s)$ and its reflection. In fact the estimates of P2 give local smooth compactness on the annuli containing the displacement. On any other fixed scaled annulus the same estimates follow from (P.5) and the scaled transverse equation on a larger annulus with zero traces, or with traces given by (P.6) using a smooth lifting. The transverse $L^2$ bound on annuli with nonzero trace follows by subtracting the displayed displacement term $V\cdot\nabla W$ from the zero-trace material coefficient. The coefficients of the meridian equation tend to those of the flat Laplacian, with the other terms suppressed by $\delta^2$. The boundary limit follows from (P.6) and (P.10). The total transverse gradient energy in the limit is finite by (P.5) and scaling, also at each $\theta$ by the angular estimates.

For existence of the finite-energy profile, lift the indicated compact traces in an annulus and solve for the zero-trace correction on the infinite strip in $\log\sqrt{s^2+v^2}$ and the polar angle. Dirichlet energy is invariant under these coordinates and angular Poincaré gives coercivity. Uniqueness of a finite-energy solution follows by the same argument for the difference, which lies in $H^1$ on the strip by Poincaré. This proves convergence of the entire scaled family. In particular on the moving positive wall
$$
      \delta^{-3}(Y_1)_a(\delta s,H(\delta s,\theta),\theta)
            =cD\,{\cal U}_v(s,0)+o(1)
$$
on the support of $\chi$. In (P.6) the $W_{aa}$ term is $O(\delta^8)$. Thus (P.9) for $Y_2$ gives precisely the additional term in (P.3) with
$$
             \kappa=-\frac{4\sigma}{\pi}
                         \int s^{-7}\chi(s){\cal U}_v(s,0)\,ds
                    \in\mathbb R.                                 \tag{P.11}
$$

Finally consider varying baselines as in P1. Label the baseline parameter separately by $\tau$ while taking the Taylor expansion in the annular amplitude $z$. Throughout P2–P4 the estimates at the indicated sizes, before passing to limits, hold also with up to two derivatives in $\tau$ in fixed flattened coordinates. For precision, the unperturbed family and its derivatives are bounded in energy by differentiating the truncated inverse in fixed charts. Estimates in E for the coefficients and scaled strip remainders can be differentiated with respect to smooth charts. One way to see the bounds is to extend the baseline graph in a small complex ball of the required finite mixed norm, use the accretive strip estimates and analytic substitutions in the proof of E, and apply Cauchy's estimates. The same reasoning applies to (P.7) using the rescaled collar. The small size on the perturbation shell persists for the unperturbed fields and their derivatives by the degree-two start in E. For (P.5) pull back simultaneously by the baseline chart and the shell motion above. Even on its complex amplitude disk, the changed form, minus the baseline form, and its baseline derivatives have bounded coefficients supported on a fixed scaled shell, since the motion was defined in the baseline coordinates. Differentiating the inverse difference equation therefore retains the $O(\delta^2)$ energy bound. With the angular difference quotients and scaled shell estimates already proved, this gives the same bounds for derivatives through order two in $\tau$. Equivalently all the bounds through (P.7) before taking real angular projections hold on a small complex baseline neighborhood. The shell cutoffs are functions of the fixed chart variables, and the chosen baseline inverse stays invertible there.

The Green identity (P.9) is only needed on real baselines. Its lower and bulk terms and (P.10) have the same derivative bounds by the explicit finite constructions and integration in the baseline charts. The sole compactness limit in P4 holds in $C^1$ of the real baseline parameter by the two-derivative bounds and uniqueness of the limiting profile. For example every subsequence admits a further subsequence converging on compact scaled annuli with one parameter derivative by the uniform estimates and Arzelà–Ascoli. Its values are fixed by the preceding uniqueness argument, hence so is its derivative. Take $\tau=\lambda$ in the real family after evaluating the Taylor expansion at $z=\lambda$. This proves the varying-baseline statement. Formula (P.4) follows from $\Im(\overline c\, c'')=\omega'$.



## D4. The two-ball background and reference center

Let $r_*$ be the unique root of $\sin r-r\cos r=0$ in $(\pi,3\pi/2)$. The Dirichlet ball of radius $r_*$ at frequency one has exactly one lower eigenvalue, then the degree-one angular triplet at one and a strict gap above it. Indeed the radial sector has eigenvalues $j^2\pi^2/r_*^2$, $j\ge1$. The degree-one regular radial function at frequency one is $(\sin r-r\cos r)/r^2$, positive before its first root $r_*$ by the derivative $r\sin r$ of its numerator. The higher angular sectors have strictly larger first eigenvalues by the positive increase of the angular potential $l(l+1)/r^2$ in the radial Rayleigh quotient. Each function in the triplet extends to an entire Helmholtz solution decaying at spatial infinity, for example by differentiating the translated regular radial solution $\sin r/r$.

Use the central construction O2. Instead of the three attachments of O3, take one ball centered at $(R,0,0)$ and its reflected partner at $(-R,0,0)$, initially of radius $r_*$. The background now consists of these two balls alone. Its jets $C+D_z z$ at zero have $\Im(\overline C D_z)\ne0$ for a choice $12<R<14$. Indeed the analytic translation argument in O3 applies on $R>10$ and the same limiting value at infinity is one. The two reflections $M,J$ still hold for this background. Thus O2 and the return estimate of O3 give (O.4)–(O.6) for this new construction, with the corresponding constants of the two-ball problem, at sufficiently small fixed $b$. Also choose $b$ small enough that the entire negative half of the central union has first Dirichlet eigenvalue greater than $2$, by containment in a ball of radius $O(b)$. All inequalities can be retained with strict room.


## R2. Shape derivative at the ball

At the ball of radius $r_*$ itself the unit-level triplet has an orthonormal basis with normal derivatives $a n_i$ for the three coordinate functions of the unit normal and a common real $a\ne0$. This follows from the regular radial degree-one solutions and the simple zero of the radial factor. The first splitting matrix at this ball for a real outward normal displacement $v(n)$, by the energy-minus-mass differentiation of O8, is
$$
             -r_*^2 a^2\left(\int_{S^2} v(n)n_i n_j\,dS\right)_{ij}.
$$
Only this formula at the undeformed ball is used in F2. The ball here has radius exactly $r_*$ before the separate connections and tunings in F2.

## R4. Uniform retuning argument for varying Dirichlet domains
We give the argument with a limiting interior domain $B_*$ and a doublet. Here the degenerating parts outside that domain are assumed to have volume tending to zero. In F2 below the central part instead has a fixed positive volume for each fixed $b$, so one uses the separated direct sum and the independent energy gap of that part as in O4, and the triplet replaces the doublet. The frame proof applies with the corresponding dimension and the indicated parity restriction on the matrix entries.

First omit the restoring deformations. Each fixed-index Dirichlet eigenvalue of $Q_\tau$ tends to the corresponding one of $B_*$. To verify the upper bound, use compactly supported approximations to the limiting eigenfunctions inside $B_*$. For the lower bound use bounded-energy zero extensions into $D$ and strong $L^2$ compactness. A weak limit vanishes almost everywhere outside $B_*$ since the layer and tube have volume tending to zero and the interior domain tends to $B_*$ off its boundary. Thus the limit belongs to $H^1_0(B_*)$, and the min-max lower bound follows. Interior tests give the actual limiting eigenvalue equations. Along subsequences, normalized eigenfunctions converge strongly also in the extended $H^1_0(D)$ norm since the gradient norms converge to those of the limits.

Choose three fixed smooth compactly supported deformations on a patch of the interior piece disjoint from the pole and the equator as in R2. They are given by a common small ambient diffeomorphism depending analytically on three real parameters near zero, with initial speeds the chosen independent speeds. Place a fixed small contour around one excluding every other limiting eigenvalue. For small $\tau$ the enclosed cluster has dimension two with a uniform gap to the other spectrum. We justify the uniform matrix correction at this possibly split starting cluster.

Use the energy norm on $H_0^1(Q_\tau)$, uniformly controlling the mass norm by inclusion in $D$. On the contour the inverse of the energy-minus-spectral-parameter-times-mass pencil is uniformly bounded from the dual to the energy space. Indeed expansion in the Dirichlet basis gives the bound by $\sup_j\lambda_j(Q_\tau)/|\lambda_j(Q_\tau)-z|$ there. The pullback variation of the two forms is uniformly small for small parameters, with uniformly bounded derivatives through order two, by the common diffeomorphism. Thus the contour inverse and the spectral projection obtained by integrating it against the mass operator have uniform bounds through two derivatives. Start with frames in the unperturbed clusters converging to an orthonormal basis of the limiting doublet. One may obtain these by projecting the two limiting basis functions in ambient $L^2(D)$ onto the extended cluster, then orthonormalizing. Convergence and conditioning follow from the preceding compactness for every orthonormal pair of modes. The resulting frames converge strongly in energy by the same argument. Project the frames into the transported cluster, and mass-orthonormalize by the positive inverse square root of their two-by-two Gram matrix. These operations have uniform derivative bounds in a common parameter neighborhood.

Let $M_\tau$ be the energy matrix minus identity in these frames. It tends to zero at the parameter origin. Its differential there converges to the three-control matrix of O8 on $B_*$. Indeed differentiating the two forms on the fixed initial frames passes to the limit by energy convergence. Terms from varying frames are paired with energy minus mass on a cluster whose two eigenvalues tend to one. They are bounded by a constant times the maximum distance of those eigenvalues to one since the frame derivatives are bounded. Hence they tend to zero. On the limiting domain the differential is exactly the negative matrix of integrated normal derivative products from O8, invertible by the choice of speeds. The uniform second derivative bound now gives a zero of $M_\tau$ at parameters tending to zero. Explicitly, subtract from the parameters the residual multiplied by the inverse derivative at the origin. On a sufficiently small fixed ball this is a contraction with factor below $1/2$ for all small $\tau$ and with center drift tending to zero. This fixes the entire cluster at one, with the strict neighboring gaps preserved.



# A prototype for the actual two-phase rim equation

## F1. Variables and the target

This and the following rim chapters have a different target from the logarithm test. Here the leading amplitudes on **both** sides of $\Sigma$ are those of the actual problems on the very same finite geometry. The outer problem uses the prescribed pure wave, and the interior one uses the genuine Dirichlet modes at one. We seek equality as functions on the entire edge, with no prespecified angular band. The coordinate conventions and signs below apply only to the rim chapters.

Use the one-seam geometry with $\rho=(y^2+z^2)^{1/2}$ and $z+iy=\rho e^{i\theta}$. In a central neighborhood of size $b$, scale all lengths by $1/b$. Write
$$
 X=x/b,\quad R_c=\rho/b,\quad T=R_c-1,\quad
           u=(T+X)/\sqrt2,\qquad a=(T-X)/\sqrt2 .
$$
The scaled wall is $a=h(u,\theta)$ with fluid $a>h$. The unscaled wall is $H(s,\theta)=b h(s/b,\theta)$. The five-jet of $H$ is fixed as in O1, so
$$
                  h(u,\theta)=u^3/4-\sqrt2\,u^4/192
                                  +b^2u^5/120+O(u^6).
$$
All geometries in these chapters are $J$-symmetric, so the chosen data are even in $\theta$. Use the real and imaginary parts of $Z$ as a real column. An invertible real matrix $T_b$ on this column will provide well-conditioned local coordinates for the two phases. In formulas identifying a real pair with a complex number, multiplication by $i$ is the real quarter turn of the pair. The change $T_b$ is used only for comparison. We do not change the incoming wave in the physical problem.

For the exterior let $(p,q)=(u,a)$ and $W_E=\sqrt{R_c}\,T_b(\Re Z,\Im Z)^{\mathsf T}$. For the chamber let $(p,q)=(-u,a)$ and $W_Q=\sqrt{R_c}\,(\Psi_0,\Psi_1)^{\mathsf T}$ with a chosen pair of real Dirichlet modes. The equations near the edge have the form
$$
 \left(\Delta_{p,q}+b^2+(1+T)^{-2}(\partial_\theta^2+1/4)\right)W=0,
 \qquad T=(q\pm p)/\sqrt2,                                      \tag{F.1}
$$
with plus for the exterior, minus for the chamber. Both cut out right angles between smooth walls, with zero value on them. Write their leading terms as $2c_E pq$ and $2c_Q pq$, respectively. The desired equation here is
$$
                             c_E=c_Q .                           \tag{F.2}
$$
The physical chamber pair for comparison in the original real coordinates is $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$. The minus sign compensates for $p=-u$ in the chamber. Thus (F.2) equates the two leading conormals in the **same** direction through $\Sigma$, in both original quadratures.

We shall use the following local consequences of the edge proof E. They also hold without transverse interchange symmetry. In the chamber use the flattened quadrant with the separate graphs of the two walls. The coefficient and tangential estimates (E9)–(E11) are unchanged with separate graphs. In (E12) use all the angular Dirichlet frequencies $2,4,6,\ldots$ on an interval of width $\pi/2$. Unequal face traces are lifted by linear interpolation in the angular variable instead of a constant lift. The polynomial-in-log inversion (E13) works at each of those frequencies by the same scalar inversion on its simple kernel. No symmetry across the bisector is used in these replacements. In particular the coefficients through degree four, their fixed angular derivatives and the finite remainder estimates are bounded by the local $H^1$ norm on a larger scaled tube for bounded graph norms. Analytic dependence on pulled-back forms follows exactly as in E. The degree-four calculation is given explicitly in the next chapter.

Throughout take a sufficiently high **fixed finite** collar norm, denoted by $\mathcal X$. It is the $C^K$ norm in $(u,\theta)$ including mixed derivatives of total order at most $K$, on even-in-$\theta$ perturbations $H_1$ compactly confined to a fixed smaller collar and with zero jets at $u=0$ through order $K$. All actual steps will use smooth perturbations flat at zero. One can take $K$ larger than all the finitely many derivative orders used for E through degree four, and for the local singular test below through degree two with ten angular derivatives of its coefficients. No increasing sequence of these norms is needed for the angular tail argument. We use nested fixed scaled collars, always well away from the axial neck. The exact quadrant pullback adding the two graph displacements in the two transverse coordinates, with cutoffs away from the corner as in O2, is a bounded extension into ambient charts. All pullbacks can be chosen equivariant under simultaneous rotations of the angular variable, geometry and data.

## F2. A small central receiver and one nearly spherical end

Use the rotational central pair of O2 and attach a single ball at $(R,0,0)$ along the $x$-axis by a straight thin round tube, with the reflected negative ball and tube as in D4. For now the radius of the spherical end is $r_*$ of D4 and the tube radius is $\eta$ in physical units. The positive-side attachment is on $A$ and the negative one on $B$. The chamber consists of the central crescent, the negative tube and the negative ball. In the $1/b$ scaling the central part has fixed shape up to the analytic $b^2$ dependence, with a connected meridian and a nonempty negative-axis segment inside it. The central radial functions are $\exp L_b(v)$ and $\exp L_b(-v)$ with strict ordering on the open hemisphere. These facts give the connected meridian and an axial segment between the two negative poles. The tube joins at the further pole of this segment. The end flares may use fixed scaled profiles as in O4 in $O(\eta)$ neighborhoods of the attachment points, smooth and rotational. In particular the straight tube length is $L_b^*+O(\eta)$ where $L_b^*>0$ is the distance along the axis between the unconnected pole points.

At fixed small $b$, let $\eta\downarrow0$. The complete cluster of the chamber at one in the limit is the three-dimensional first angular triplet of the negative ball. The central chamber has first eigenvalue greater than two. As in O4 and R4, Dirichlet zero extension, compactness and the min-max principle give convergence of the eigenvalues and strong energy convergence of projected frames to the limiting triplet. Hence there is one lower eigenvalue, a three-level cluster and a positive gap to the rest. These two gaps can be bounded below independently of small $b$ by taking $\eta$ sufficiently small depending on $b$. The perturbations below always respect the *whole* cluster.

Take four fixed smooth end deformations near the negative sphere on an annulus away from both its axial poles, with corresponding reflected displacement of the positive end. At the spherical limit the differential of energy minus mass on the triplet uses products of $n_x,n_z,n_y$ by the calculation in R2, in that order, even-even-odd under $J$. The four independent products for the allowed symmetric matrix entries are $n_x^2,n_z^2,n_y^2,n_xn_z$. Choose two rotational speeds on the end annulus to distinguish $n_x^2$ and $n_z^2+n_y^2$, a cosine first harmonic for $n_xn_z$, and a cosine second harmonic for $n_z^2-n_y^2$. They can be chosen with an invertible derivative: writing $n_z=\sqrt{1-n_x^2}\cos\theta$ and $n_y=\sqrt{1-n_x^2}\sin\theta$ proves this by ordinary angular integration and independence of $n_x^2$ and $1-n_x^2$ on any open latitude interval. Use ambient displacements in fixed charts of finite angular bandwidth in the rotating cylindrical frame.

First keep axial rotation symmetry and use just the two rotational speeds. On the cluster the rotationally invariant line and the rotating plane persist, by equivariance of the projection and its isomorphism with the limiting triplet. The two scalar eigenvalues can be returned exactly to one with parameters tending to zero, by the uniform contour and form argument of R4 on the two sectors. In detail the form inverse on an isolating contour and its first two derivatives are uniformly bounded using the Dirichlet basis and the fixed end charts. The projected mass-normalized frames converge in energy, and the differentiated energy-minus-mass matrices converge to the limiting shape matrix since the frame derivative terms are bounded by the shrinking distance of the cluster to one. Therefore the two-by-two derivative tends to the indicated invertible matrix. The uniform second derivative bound gives a zero by contraction in a small parameter ball as in R4. We call this the **base geometry** at $(b,\eta)$. Its four-control derivative for subsequent $J$-even changes is uniformly invertible, and its full Dirichlet spectrum at one is exactly a triplet.

## F3. Exterior normalization and a uniform local inverse

Choose $12<R<14$ as in D4 for the two-ball background, so the origin coefficients in $C+D_z z+O(|(x,y,z)|^2)$ satisfy $\Im(\overline C D_z)\ne0$. First remove the tubes. Take $T_b$ carrying the mean and the first cosine coefficient of the real pair of *scaled* central exterior amplitudes of this disconnected geometry to $(1,0)^{\mathsf T}$ and $(0,1)^{\mathsf T}$. By (O.4) this is well defined with
$$
                 \|T_b\|\le C'/b,\qquad\|T_b^{-1}\|\le C',
\qquad
                 c_E=1+i\cos\theta+O_{C^j}(b)                      \tag{F.3}
$$
in the pair notation for every fixed $j$. The entire transformed field in a bounded scaled central neighborhood has bounded $H^1$ norm there. Indeed the expansion behind (O.2)–(O.4) holds in this local energy norm before extraction. Its leading term is $C$ times a real static solution and the remaining field is $O(b)$. Since the mean of the untransformed coefficients is $A_0 C+O(b)$ with $A_0>0$, $T_b$ acts boundedly on $C$. This proves the assertion. The same estimate holds for small complex rotations of the incident data about the $x$-axis in the complexification of the real pair. The two-ball and central disconnected bodies are rotational, so the constant background value $C$ at the origin is unchanged by real rotations and hence by analytic continuation. The incident real pair on any fixed physical enclosing sphere is uniformly bounded under these complex rotations. In the shrinking central scale the linear and higher background terms cost $O(b)$ as before, uniformly by the same exterior inverse. No observation or physical comparison uses a changed incidence.

Here and below a local inverse takes a forcing on a fixed scaled central collar, acting on $H^1$ tests there with the required Dirichlet traces, to the solution restricted to a fixed scaled central collar. The weak input in physical energy units is $b$ times that scaled functional, since the gradient form scales by $b$. Collars can be nested arbitrarily within a fixed central region separated from the attachments. All estimates hold also for the conjugated equation (F.1), since the scaling multiplier $\sqrt{R_c}$ and its reciprocal have bounded derivatives there. Choose them equal to one outside a slightly larger central region where necessary.

For the disconnected exterior the local outgoing inverse, **before** application of $T_b$, is a real static local inverse acting separately on each quadrature plus $O(b)$ in the indicated dual-energy to energy norm. To verify this, first solve on the central obstacle alone at scaled frequency $b$ on a scaled enclosing sphere. O2 gives this estimate by the multiplier expansion and the analytic $b^2$ shape. The outgoing field generated by any such forcing has bounded Cauchy norms on that sphere, using a slightly larger empty annulus or the exact outgoing multiplier. Its trace on the remote balls is $O(b)$ in $H^{1/2}$ by the same representation and derivative bounds used for (O.4). The return field is $O(b)$ in the scaled central region by the fixed two-ball inverse and the central inverse, and subsequent returns are bounded by the convergent series. This proves the local operator estimate. Conjugating the two-component operator by $T_b$ leaves its real static part unchanged and keeps the norm of the remainder bounded. Thus the normalized local inverse is bounded uniformly for small $b$.

For fixed $b$ the localized untransformed inverse of the connected base converges in operator norm on these collars to the disconnected one as $\eta\downarrow0$. We detail the norm conclusion in addition to the weak convergence in O4. The truncated outgoing inverses are uniformly bounded at fixed $b$ by the same contradiction proof with zero extensions and the segment cutoff of O4: a normalized homogeneous limiting sequence with right sides tending to zero has zero weak limit and then zero norm by the common Gårding bound. For an arbitrary bounded sequence of local input functionals one can pass to a weakly convergent subsequence of them on the unchanged collar. On both geometries the solutions have the same weak limit, using the segment cutoff for test density, weak compactness and limit uniqueness. Their difference solves the homogeneous equation with zero wall traces on the common central tube because the local right sides are identical. Compactness in $L^2$ followed by a cutoff energy estimate gives strong local $H^1$ convergence of the difference on the smaller collar. This proves norm convergence by the sequential criterion.

It follows by taking $\eta$ small depending on $b$ that the normalized local inverse on the connected base is bounded by a common constant. The normalized base fields themselves retain the preceding local energy bounds and (F.3), including an $O(b)$ error, by the same convergence, E and the compact family of rotated incident data. Enlarge the fixed constants if necessary. For fixed $b$ all other inverse blocks between the two end control regions and the central collars in these units are bounded by a constant $C(b)$ independent of small $\eta$ by the truncated inverse bound. These latter constants need not be uniform in $b$.

## F4. Two different exponential rates in the neck

Let $j_0,j_1$ be the first positive zeros of $J_0,J_1$. We need
$$
                    j_1<2j_0 .
$$
For completeness $j_0>2$: for $0\le z\le2$ the series for $J_0$ with $v=z^2/4$ is bounded below by $1-v+v^2/4-v^3/36>0$. At $z=4$ the series for $2J_1(z)/z$ has the strictly negative upper bound $1-4/2+16/12-64/144+256/2880$ by the decreasing tail. Thus $j_1<4$. The usual ordering $j_0<j_1$ also follows by $J_0'=-J_1$ and $(zJ_0')'=-zJ_0$ before the first zero. Choose
$$
                  j_1/2<\alpha<j_0,\qquad j_1<\beta<2\alpha .      \tag{F.4}
$$
The constants below are uniform in sufficiently small $\eta$ for fixed $b$ unless stated otherwise.

Every unit $L^2$ Dirichlet mode at one on the base geometry has physical $H^1$ norm on the central part bounded by
$$
                        C(b)\exp(-\alpha L_b^*/\eta).              \tag{F.5}
$$

For the proof choose $\alpha'$ strictly between $\alpha$ and $j_0$. In the straight tube let $s$ increase from the sphere end toward the central part. Use a multiplier $\phi$ equal to $e^{\alpha's/\eta}$ times a cutoff rising from zero to one in the first $O(\eta)$, constant at its final value from the last straight section throughout the central part. It vanishes upstream. Testing the eigenmode $\psi$ against $\phi^2\psi$ gives
$$
      \int|\nabla(\phi\psi)|^2-\int|\phi\psi|^2
                                     =\int|\nabla\phi|^2|\psi|^2 .
$$
The support has volume $O(b^3+\eta^2)$, so the mass is bounded by $C(b^3+\eta^2)^{2/3}$ times the gradient energy by the whole-space Sobolev inequality after zero extension. Past the initial cutoff the right side costs at most $(\alpha'/j_0)^2$ times the gradient energy by the transverse disk Poincaré inequality. In the initial cutoff it costs at most a fixed constant times the original energy by the same inequality. The disk eigenvalue $j_0^2/\eta^2$ follows from the positive radial Dirichlet ground mode $J_0(j_0\rho/\eta)$. For small $b$ and then $\eta$ absorb these terms to obtain a bounded weighted energy, proving (F.5). The estimate continues to hold under small real changes confined to the central region and the far controls if the eigenvalue remains one and the straight tube stays fixed.

The converse estimate we need concerns just the two base even modes. Write them as $U_0(x,\rho)$ and $U_1(x,\rho)\cos\theta$, with unit three-dimensional $L^2$ norm. Select their signs as below. We claim their leading scaled coefficients in (F.1) are positive constants $a_0,a_1$, with the cosine factored out in the second case, satisfying
$$
             a_i\ge c(b)\exp(-\beta L_b^*/\eta),\qquad i=0,1.       \tag{F.6}
$$
After division by $a_i$, the scaled fields have uniformly bounded local $H^1$ norm on a fixed seam neighborhood, independently of small $b$ and sufficiently small $\eta$.

To see this, use the rotational variable $\rho$ in the meridian, and for order $i$ lift $U_i/\rho^i$ to the rotational domain with $2i+2$ transverse coordinates instead of two. In the interior it solves the ordinary Helmholtz equation in dimension $2i+3$ at wave number one, by the radial identity
$$
  (\partial_\rho^2+\rho^{-1}\partial_\rho-i^2/\rho^2)(\rho^i V)
       =\rho^i\big(\partial_\rho^2+(2i+1)\rho^{-1}\partial_\rho\big)V .
$$
At the axis smoothness of the original solution and its rotation character give the smooth even radial extension for the quotient. This follows also by taking Taylor expansions in the transverse Cartesian variables and using the order-one component or the invariant component at each degree. The same reasoning in smooth invariant charts applies at smooth boundary poles. The letter $i$ in this radial identity is an integer index.

Cut the negative sphere by a fixed plane perpendicular to the axis a small distance inside its pole facing the tube. On this section each lifted eigenmode is positive in the interior and vanishes with a strict inward derivative at the rim after the indicated sign choice. Indeed the limit modes are the first angular modes of the ball pointing along the axial coordinate and the transverse $z$ coordinate. Their radial factors are strictly positive inside and vanish simply on the ball. The axial component has a strict sign on the section and the transverse order-one factor after division by $\rho$ is positive there. On a neighborhood of the section the smooth convergence of the eigenmodes, including up to the unchanged smooth boundary or its small end adjustment, follows from energy convergence and local smooth elliptic estimates. It persists for the divided factor by the above smooth quotient, or by integrating its Cartesian derivative from the axis.

The portion downstream of this section has first Dirichlet eigenvalue greater than one also in the lifted dimensions. Its volume can be made as small as desired by choosing the cap shallow, $b$ small and then $\eta$ small. Use the whole-space Sobolev inequality in the respective dimension on the zero extension. Thus comparison by testing with the negative part and the strong minimum principle for nonnegative solutions give positivity of each lifted mode in the entire downstream portion.

Fix $0<\vartheta<1$ so close to one that $j_1/\vartheta<\beta$. On the transverse disk of radius $\vartheta\eta$ just inside the straight tube at the sphere end, each lifted mode is bounded below by $c(b)\eta^N$ for some finite $N$. Here and at the other end only polynomial losses are required. To justify the estimate, start at a fixed interior point between the cut and the pole where the limiting mode is strictly positive. Along the inward normal axis toward the pole, the unaltered smooth spherical cap contains balls of radius a fixed fraction of the remaining distance to the pole up to distance $C\eta$. The scaled flares between there and the straight tube come from one fixed bend in the smooth transverse charts. After scaling by $1/\eta$ they contain a connected chain of interior balls of radii bounded below leading to the smaller transverse disk, whose distance from the wall in scaled units is positive. The same holds on lifting. A chain with geometrically decreasing sizes thus uses at most $C(b)(1+|\log\eta|)$ overlapping balls with fixed relative overlap. Interior Harnack for positive Helmholtz solutions has a uniform factor on such bounded balls, for instance by lifting with $e^t$ in one extra coordinate to positive harmonic functions. This proves the polynomial bound, also uniformly on that smaller disk. At the other end the same argument in the smooth attachment chart of the central body for fixed $b$ costs only another polynomial factor to reach a fixed interior point of the scaled central meridian. A finite chain within that meridian then reaches an interior point of the seam collar.

For the intervening straight cylinder restrict to transverse radius $\vartheta\eta$. The positive transverse ground mode normalized to maximum one has eigenvalue $j_i^2/(\vartheta\eta)^2$ in the lifted transverse dimension $2i+2$ by radial separation. A lower comparison is that mode times the entrance lower bound times
$$
       \frac{\sinh(\kappa_i(\ell-s))}{\sinh(\kappa_i\ell)},\qquad
       \kappa_i=\sqrt{j_i^2/(\vartheta\eta)^2-1}.
$$
Here $s=0$ is the selected entrance and $\ell=L_b^*+O(\eta)$ is the interval to the selected exit section. Comparison holds by the transverse eigenvalue and the nonnegative true values on the side and exit. At distance $\eta$ before the exit the bound on the axis is at least $c(b)\eta^N\exp(-j_i L_b^*/(\vartheta\eta))$. The other-end chain above, and returning from the lift at positive scaled radius, still give a lower bound by $c(b)\exp(-\beta L_b^*/\eta)$ at the fixed interior point. The strict gap in the exponent absorbs all polynomial losses.

We give local details relating an interior value to the edge coefficient with uniform constants. In the scaled meridian collar, away from the axis, remove the angular factor and multiply by $\sqrt{R_c}$. The positive factor $w_i$ solves a two-dimensional equation $\Delta w_i+V_i w_i=0$ with uniformly bounded $V_i=b^2+(1/4-i^2)/R_c^2$. The two faces are $q=f(p),p=g(q)$ with $f,g=O(s^3)$ uniformly in a smooth chart. On a sufficiently small fixed sector the function
$$
                   (q-f(p))(p-g(q))(1+p+q)
$$
has strictly positive image under $\Delta+V_i$, since the Laplacian is $2(p+q)+O(p^2+q^2)$. On an outer circular arc of the sector, $w_i$ is bounded below by a uniform positive multiple of its value at a fixed interior reference point times the distance to the faces. For the middle part use interior Harnack on fixed compact sets. Near the endpoints use uniform interior tangent disks at the open faces away from the edge. On the smaller concentric disks use Harnack, and on the outer annulus compare with a fixed positive radial solution of $\Delta v-Cv=0$ taking one on the inner circle and zero on the outer one, where $C\ge\sup|V_i|$. The inequality $(\Delta-C)w_i\le0$ gives the claim along the inward normals by the strictly positive inward derivative of that comparison. Thus a uniform multiple of the displayed barrier times the reference value is below $w_i$ by the small-sector comparison principle as in O2. The leading coefficient is at least a fixed multiple of that reference value by evaluating on the bisector. This proves (F.6).

For the reverse bound on a smaller collar one may use the following elementary boundary estimate. Normalize the positive lifted mode by its reference value, working in the scaled lifted domain. Its equation has wave number $b$. Multiply by $e^{bt}$ in one more variable and work in a compact piece of the resulting local cylinder. The positive harmonic function vanishes on the two faces. The chart has a uniform exterior cone and is uniformly bi-Lipschitz to an orthant times a tangential chart. At a point of distance $d$ to these faces in a smaller patch its value is bounded by $C d^{-M}$ for fixed $C,M$ from interior Harnack along a chain of $O(1+|\log d|)$ balls. Such a chain is obtained by doubling the distance to the faces toward the interior in the orthant chart, then joining a fixed interior neighborhood. Use finitely many angular patches on the lifted circle or sphere.

On each ball centered at a face point, contained in the larger patch, zero extension is nonnegative subharmonic. Indeed the positive part above any small positive level extended by zero is locally subharmonic across the faces by continuity and zero trace, and increases to that extension as the positive level $\epsilon$ decreases to zero. The error is between zero and $\epsilon$ everywhere, hence convergence is uniform and passage to the limit in the sub-mean inequality gives the subharmonic extension. Continuity up to the edge for each fixed mode follows from the expansion, or from the zero boundary cone barrier. The mean-value inequality and the uniform exterior volume fraction therefore bound the maximum in a ball of one quarter the radius by a fixed factor less than one times the maximum in the original ball. Iterate a fixed number of times to obtain a factor below $1/3$. If at an interior point of distance $d$ the value were $M_0$ very large, this would supply a point within $C' d$ with value at least $2M_0$. Repetition would stay inside the larger patch because the successive distances sum to at most a constant times $\sum_{j\ge0}(2^jM_0)^{-1/M}$ by the Harnack bound. Unbounded growth on that compact patch is impossible. This gives a uniform bound on the smaller collar. Returning from the lift costs only bounded ratios since $R_c$ stays away from zero there. A cutoff energy estimate gives the local $H^1$ bound after division by the leading coefficient. This completes F4.

## F5. Exact retuning with a uniformly controlled normalized frame

Take three fixed real smooth $L^2$ tests $\ell_j$ supported well inside the negative ball, of the corresponding rotation types, with a uniformly invertible matrix of pairings against the base triplet. One can cut off the limiting triplet radially inside that ball. Write $\ell w=(\int\ell_j w)_j$ and $J_\ell a=\sum\ell_j a_j$. None of the collar or end control motions reaches this support. The following variational system uses the Dirichlet space on the current domain and $L$ denoting energy minus mass, pulled back to the base for variations:
$$
                      Lw-J_\ell t=F,\qquad \ell w=a .              \tag{F.7}
$$
It has a uniformly bounded inverse near the base from the dual energy norm and Euclidean norm into the energy norm and Euclidean norm, in physical units. At the base, testing against the triplet first determines $t$ by the pairing matrix. The orthogonal complement is uniformly invertible by the spectral gaps using the Dirichlet basis as in R4. Its solution and then the triplet component are bounded, the latter from $\ell w=a$. The energy norm uniformly controls the mass by containment in one fixed ball. Under the central perturbations in scaled coordinates and the four far controls $r\in\mathbb R^4$, the variations of the pulled-back forms are small in operator norm uniformly since the physical Lipschitz displacement is small. Thus (F.7) remains invertible, also for small complexified parameters, by the Neumann series. Use complex bilinear continuation for the symmetric forms.

Let $P_j$ solve (F.7) with $F=0$, $a$ the $j$th coordinate vector. Their matrix of coefficients $t$ is
$$
                         M_{ij}=L(P_i,P_j)
$$
by testing against them. It is symmetric, with two-by-two even block and one odd entry for $J$-even motions. Its vanishing gives precisely the full triple at one: (F.7) with $M=0$ gives three independent modes, and any further mode with zero test pairings would violate invertibility. No adjacent spectrum can enter the cluster for small changes by the uniform form bound and min-max, or by the common resolvent contour.

At zero the derivative in the four distant control parameters is uniformly invertible by F2 and the bounded basis change. At arbitrary nearby parameters
$$
                       \dot M_{ij}=\dot L(P_i,P_j)                 \tag{F.8}
$$
since $\ell\dot P_j=0$. For a central graph perturbation $H_1$ alone, the change from the base solution $P_j^0$ in the physical energy norm is bounded by
$$
             C(b)e^{-\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}
$$
by applying (F.7) to the form difference on $P_j^0$, supported centrally, and using (F.5). This argument works on the complex ball as well. Integrating (F.8) gives a bound $C(b)e^{-2\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}$ for the matrix with $r=0$. Uniform bounds on form derivatives and (F.7) give uniform second derivative bounds for $M$, so a small base neighborhood independent of $b,\eta$ suffices for the implicit correction. Equivalently use the contraction in $r$ from the four-by-four derivative at the origin. The resulting analytic retuning satisfies
$$
                  |r(H_1)|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                   \|H_1\|_{\mathcal X}.
                                                                    \tag{F.9}
$$
The bound is understood for small $b$ and then sufficiently small $\eta$ depending on $b$.

Use the even solutions of (F.7) on this restored geometry with the same fixed interior moments as those of the corresponding two base modes divided by $a_i$ from F4. Call this pair $\Psi(H_1)$. Its scaled local field has a uniformly bounded $H^1$ norm. To verify this despite the large global normalization, subtract the base pair in the pullback. The central form change on that pair costs at most $C\sqrt b\,\|H_1\|_{\mathcal X}$ in the physical dual energy norm by F4 and the gradient scaling. For the far part the global norm of a base member is at most $C(b)e^{\beta L_b^*/\eta}$ by (F.6). By (F.9) the far cost is at most
$$
             C(b)e^{-(2\alpha-\beta)L_b^*/\eta}
                                             \|H_1\|_{\mathcal X}.
$$
By (F.4) take $\eta$ sufficiently small that this is bounded by $\sqrt b\,\|H_1\|_{\mathcal X}$. Invert (F.7) and return to the central scaled collar. The factor in the local energy estimate is at most $C b^{-1/2}$, using the zero wall Poincaré bound on the fixed scaled collar, or the whole-space Sobolev inequality for Dirichlet extensions. This proves the claim uniformly, also for the complexified central graph.

We allow a further real invertible two-by-two matrix $B$ near identity acting on $\Psi(H_1)$, writing the resulting real pair as the two functions used in $W_Q$. This is a change of basis within the *true* chamber eigenspace. For the exterior at nonzero $H_1$ the central bounds of F3 also persist after (F.9). Here are details. On the base pulled-back geometry use two component fields normalized by $T_b$. The real local Dirichlet energy and mass variations commute with that constant matrix; the same is true of their complexification. In the central collar those variations have dual-energy norm bounded in scaled units by $C\|H_1\|_{\mathcal X}$ times the scaled local field norm. At the end the bound is $C|r|$ times the physical local norm. Use the base outgoing inverse on these two local form differences. Its central-to-central block is uniformly bounded by F3, and every other block has norm at most $C(b)$ as there. Eliminating the end block by its small self-interaction costs at most $C(b)|r|$ in the remaining central equation and source, with $C(b)$ allowed to increase. This is arbitrarily small by (F.9) for small $\eta$. The central self-interaction is absorbed in a common small graph ball. This proves a uniform central bound for the normalized true field and for the normalized local inverse on the changed geometry. It also bounds responses to distant smooth cap motions in the central collar by $C(b)$ times their size. The argument applies to the complexification of the real pair, using both outgoing and conjugate radiation as determined by the real system. Treating the real and imaginary normalized components as independent outgoing scalar waves would in general be incorrect.

We summarize the choices. There is a common radius $\epsilon_*>0$ and a prescribed fixed finite collar norm $\mathcal X$ such that for arbitrarily small $b>0$ and then sufficiently small $\eta>0$ the following hold.

* For $\|H_1\|_{\mathcal X}+\|B-\operatorname{Id}\|<\epsilon_*$ there are actual $J$-symmetric legal geometries with the indicated fixed interior-moment frame on a complete triple at one. Their central graph is changed by $H_1$ and the two ends by the four-control rule (F.9).
* The normalized scaled fields and free coefficients used in (F.2) have bounded local energy and bounded fixed finite angular norms of the coefficients, respectively. The coefficient maps are analytic on a common complex parameter ball, by E and the bounds above. The local inverse blocks needed for the exterior and for the chamber system (F.7) are uniformly bounded. For the chamber this last assertion follows directly by the two scaling factors $\sqrt b$ and $1/\sqrt b$ for local inputs and outputs.
* At zero perturbation $c_Q=1+i\cos\theta$, while $c_E=1+i\cos\theta+O(b)$ in every prescribed fixed finite angular norm as in (F.3). All later uses need just a fixed finite set of such orders. The small initial size can therefore be chosen *after* the uniform local constants.

## F6. A uniform tail for trigonometric wall inputs

Suppose $H_1$ is a trigonometric polynomial in $\theta$ of bandwidth at most $M\ge2$ for every $u$, still small in $\mathcal X$. Then $c_E,c_Q$ are bounded holomorphic functions on a strip
$$
                              |\Im\theta|<c_*/M                     \tag{F.10}
$$
with $c_*>0$ and a common bound after decreasing the admissible radius if needed. Importantly, no smallness in angular norms of unbounded order is assumed.

For real angular shifts $\zeta$ rotate the whole problem, including the incident pair, the frame test values and the end control patterns. Since the base is rotational and the pullbacks are equivariant, the resulting coefficient functions are the translates by $\zeta$ of the original ones. One need not retune on a translated graph. The selected far controls themselves rotate, with only angular orders zero through two, and obey the small estimate (F.9) also on a fixed complex strip after increasing its constant. The interior test vector for the even basis rotates by mixing its two first angular real directions and leaving the axial test fixed. For complex $\zeta$ these coefficients are still bounded multiples of the respective base normalizations $1/a_0,1/a_1$ on that strip. The two order-one base directions have identical estimates by rotation. The F5 proof of local bounds for (F.7) therefore applies with these prescribed rotated data. The base exterior bound with the rotated incident pair was verified in F3. The same two-block argument gives its local bound for the perturbed problem.

Indeed the rotated central graph on the complex strip $|\Im\zeta|\le c_*/M$ has norm at most $e^{c_*}\|H_1\|_{\mathcal X}$ by the trigonometric polynomial maximum bound applied to each derivative in the norm. This follows by multiplying the Laurent polynomial by the appropriate $M$th power on the interior or exterior of the unit disk. Hence both problems are analytic and uniformly bounded in these parameters as in F5. Extraction by E and evaluation at a real angle give the required holomorphic continuation in that angle, agreeing on real translations by the preceding covariance. Thus the Fourier coefficient tails are exponentially controlled at rate $c_*/M$. This supplies an estimate for the exact fields, without a finite-mode assumption on them.


# Paired annular controls for the true two-phase pressure

## G1. The first new row and its physical feedback

Use the normalized pair, the actual spectral retuning and the scaled coordinates of F. The graph perturbation is always made on the smooth wall of $A$ and reflected to obtain its mirror mate. We write $B$ for the adjustable matrix on the chamber basis as in F5.

Put
$$
       R=c_E-c_Q,\qquad c=(c_E+c_Q)/2,\qquad
                       L_0=b^2+1/4+\partial_\theta^2.
$$
Choose real $\chi_0,\chi_1\in C^\infty_c(1,2)$ with
$$
 \left(\int s^{-2}\chi_0,\ \int\chi_0\right)=(1,0),\qquad
 \left(\int s^{-2}\chi_1,\ \int\chi_1\right)=(0,1).
$$
Two separated radial bumps suffice. For real even functions $X_1,Y_1$ put
$$
    F(s,\theta)=\delta\chi_0(s/\delta)X_1(\theta)
                    +\delta^{-1}\chi_1(s/\delta)Y_1(\theta).
$$
Consider the following derivative in the **physical** scaled graph variable:
$$
              \dot h(-s,\theta)=F(s,\theta),\qquad
              \dot h(s,\theta)=-F(s,\theta),\qquad s>0 .            \tag{G.1}
$$
Thus the chamber is shrunk on *both* sides by the displacement $F$ in its respective graph coordinates, and the common exterior is expanded on both sides. In addition use the actual end correction derivative of F5, keeping the entire triple at one. Allow the real infinitesimal basis displacement $\dot B=i\mu B$, $\mu\in\mathbb R$, where $i$ has the real-pair meaning in F1.

**Lemma G.** In the uniform small neighborhood of F5,
$$
  \dot R=\frac{16}{\pi}
         \left[cX_1+\frac{L_0(cY_1)}4-\frac{Y_1 L_0 c}{12}\right]
                          -i\mu c_Q+\mathcal E .                    \tag{G.2}
$$
There are fixed finite constants $C_0,k_0$ independent of the small $b$ and subsequently small $\eta$ of F such that each Fourier coefficient of the error satisfies
$$
       |\widehat{\mathcal E}(l)|
            \le C_0(1+|l|)^{k_0}\delta^{1/2}
                                      (\|X_1\|_\infty+\|Y_1\|_\infty).
                                                                    \tag{G.3}
$$
All derivatives here act on true outgoing or true spectral solutions. In particular the unknown non-mirrored fourth harmonic of the actual chamber field will cancel between its two faces.

## G2. Bulk bound for a large derivative on a thin annulus

Write $M_0=\|X_1\|_\infty+\|Y_1\|_\infty$. We first take $\mu=0$. The Eulerian derivative of either pair, written in scaled coordinates and multiplied by $\sqrt{R_c}$, will be denoted by $Y$. It solves (F.1) on the unperturbed open collar. On the face represented by a graph $q=f(p,\theta)$ its data are
$$
               Y=\epsilon F\,W_q,\qquad
             \epsilon=+1\ \text{for }E,\quad -1\ \text{for }Q,     \tag{G.4}
$$
and on the other face use the $p$ derivative. These identities follow by differentiating the exact zero traces, using the straight graph displacements. The additional end corrections have disjoint support. The field derivatives exist by analyticity of the pulled-back states in F5 and ordinary interior regularity. At the seam the graph is unchanged on a smaller neighborhood for each fixed $\delta$, so the derivative of the extracted coefficients equals the extraction of the Eulerian derivative there. In the chamber the interior moment constraints on the derivative are zero by F5, with support away from every motion. The derivative is homogeneous in the full chamber since the complete cluster remains exactly at one. The exterior has no additional incident wave.

We claim on a fixed scaled subcollar
$$
                         \|Y\|_{L^2}\le C\delta^{1/2}M_0 .          \tag{G.5}
$$
First bound the end feedback. The unit-test chamber solutions $P_i$ of F5 after retuning have physical $H^1$ norm on the central region at most $C(b)e^{-\alpha L_b^*/\eta}$ by (F.5) and their bounded global mass. By E in its quadrant version their scaled normal derivatives near the seam are bounded by $C(b)e^{-\alpha L_b^*/\eta}s$ on either arm. Formula (F.8), applied on the open arms supporting the pulse, is the Hadamard integral of the two conormals times the normal speed, with a minus sign for outward speed as in O8. The identity on these smooth supports follows by the same differentiation, since the solutions have common eigenvalue one. The physical conversion factors can be absorbed into $C(b)$. The support length is $O(\delta)$, speed bounded by $C\delta^{-1}M_0$ in scaled units and both derivatives have a factor $s$. The inverse four-control derivative is uniformly bounded. Therefore
$$
                   |\dot r|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                    \delta^2 M_0.  \tag{G.6}
$$

This end motion contributes at most $C\delta^2M_0$ to (G.5). For the exterior, the response from the end is bounded by $C(b)|\dot r|$ by F3–F5 and smooth open-face estimates there. For the chamber the normalized global field has energy bounded by $C(b)e^{\beta L_b^*/\eta}$ by F4–F5, with corresponding open-face derivative bounds on the fixed smooth end control patches. Use a lifting of the differentiated boundary data there and (F.7) with zero prescribed interior moments. The resulting central bound is at most $C(b)e^{\beta L_b^*/\eta}|\dot r|$. The equations used to split the central and end data are the bordered equations (F.7), with the extra unknown $t$ allowed in each part. The sum has $t=0$ by the true differentiated equation. The positivity of $2\alpha-\beta$ in (F.4) permits the asserted bound by taking $\eta$ sufficiently small depending on $b$, with no dependence on $\delta$.

For the remaining central data, (G.4) has $L^2$ face norm at most $C\sqrt\delta M_0$ in scaled units by $W_q=O(s)$ and its companion on the other wall. To obtain (G.5) from this estimate use the adjoint of the local inverse. We detail the norm and regularity argument since the $H^1$ norm of the varied field need not have a small bound. Test the scaled field on the collar against any $L^2$ function of norm one with support there. The adjoint zero-wall solution for this test has $H^1$ norm bounded in a larger scaled collar by the transposed local inverse bound in F5. In scaled weak units this means that the test enters the physical form as $b$ times its local pairing, with the resulting physical Green identity divided by $b$. The same factor arises on the central boundary term by the gradient and surface scaling. In the chamber use the adjoint bordered inverse with zero interior moments. Its multipliers are supported on the fixed interior test region, outside the collar. In the exterior the real pair adjoint uses the transpose of the full truncated radiation form. The local inverse estimate applies by duality since the primal bound holds for arbitrary dual-energy data supported in the collar, including the larger collar. In particular the bound is for the transformed operator itself, with no further factor of $\|T_b\|$. The local differential operator on the collar is the same diagonal scalar operator on both components.

This adjoint solution has a uniform local $H^2$ bound up to the two faces. To recall the estimate, in the fixed scaled quadrant multiply by a cutoff inside the larger collar. An angular difference quotient energy test as in (E10) gives one angular derivative in $H^1$ for $L^2$ right sides. For the forcing term the backward quotient on the test is bounded by its angular derivative, so no derivative of the $L^2$ forcing is required. Coefficients of the flattened equation have bounded first derivatives. Thus mixed and pure angular terms may be placed on the right of a transverse Dirichlet equation in $L^2$. On a sufficiently small collar the transverse second-derivative matrix is uniformly close to identity since the angle is fixed and the graph slopes vanish at zero. The shifted flat negative Laplacian on the quadrant maps $L^2$ to zero-trace $H^2$ with a shift-independent Hessian bound by odd reflections on both axes and the Fourier multiplier. The gradient and mass bounds there are $O(\lambda^{-1/2})$ and $O(\lambda^{-1})$ at shift $\lambda$. Extend the coefficient error by cutoff, absorb the small Hessian perturbation and take the shift large for the bounded lower terms. Weak uniqueness of this shifted transverse equation identifies the constructed $H^2$ solution. Integrate the estimate in $\theta$, treating the added shifted multiple of the original field on the right. All constants are uniform in the fixed scaled charts. In particular the scaled conormals are bounded in $L^2$ on the supporting faces of (G.4).

Testing the solution with the adjoint now pairs its inhomogeneous Dirichlet data with these conormals. Formally this is Green's identity. Rigorously lift the central data in the collar, subtract that lifting and use the adjoint variational equation for the zero-trace remainder. The lifting avoids the interior moment tests and the truncation sphere, so the only remaining term is the stated boundary pairing. This proves (G.5) including the end bound.

## G3. The degree-two singular test and the cancellation

In either quadrant let $\varphi=\arg(p+iq)$, $r^2=p^2+q^2$. Both faces have the same cubic graph coefficient $h_*$. It is $1/4$ for the exterior, $-1/4$ for the chamber since the graphs in the latter case are $q=h(-p)$ and $p=-h(q)$. Abbreviate the corresponding leading coefficient by $c_*$ for this paragraph. The actual field has no cubic term and has expansion
$$
 W=c_* r^2\sin(2\varphi)
    +r^4\left(-\frac{L_0c_*}{12}\sin(2\varphi)
               -2h_*c_*\cos(4\varphi)+d_*\sin(4\varphi)\right)
                  +O_{\rm ann}(r^{4+1/2}).                       \tag{G.7}
$$
Indeed the leading term is $2c_*pq$, the walls have no quadratic error and degree three is nonresonant. At degree four the displayed particular solution cancels the leading lower operator, and the two trace errors are both $2h_*c_*$, cancelled by the cosine term. Thus there is no logarithm at this order. One may take the remainder through one further order, giving $O_{\rm ann}(r^5)$ since degree five is nonresonant. In the exterior $d_*=0$ by interchange symmetry, while no such assertion is needed for the chamber. The increasing-coordinate derivatives at the two faces are respectively
$$
     2c_* s+s^3(-L_0c_*/6+4d_*)+O(s^4),\qquad
     2c_* s+s^3(-L_0c_*/6-4d_*)+O(s^4).
                                                                    \tag{G.8}
$$

For a circle test $\psi$ use the singular function
$$
       K=r^{-2}\psi\sin(2\varphi)+
                 L_0\psi\,\sin(2\varphi)/4-2h_*\psi
                  +O_{\rm ann}(r(1+|\log r|)^k) .                  \tag{G.9}
$$
It has zero values on both actual faces and $L^2$ residual for the operator in (F.1). In fact the two terms of degree zero give the correction to the equation and the common trace error from degree $-2$. Continue through degree two with the angular recurrence of P3, now using the full quadrant Dirichlet spectrum and separate endpoint traces. At degree zero the angular operator has no kernel. At degree two use the polynomial-in-log solve if needed. Subtract the remaining exact traces by angular interpolation between the two actual angular endpoints at each $(r,\theta)$, and multiply by a fixed collar cutoff. The lift is $O_{\rm ann}(r^3(1+|\log r|)^k)$ and its residual is integrable in $L^2$. The residual norm and all required bounds of (G.9) are controlled by a uniform constant times a fixed finite $C^{k_0}$ norm of $\psi$, increasing the fixed collar norm in F1 if necessary.

Write $K_{\rm in}$ for the increasing-coordinate derivative on either arm at the point of face parameter $s$. We have
$$
 K_{\rm in}=2s^{-3}\psi+\tfrac12 s^{-1} L_0\psi
                          +O((1+|\log s|)^k\|\psi\|_{C^{k_0}}).
$$
The leading term is odd across each straight face, so evaluating its derivative on the cubic graph costs only relative order four. Each conormal has the graph factor $1+O(s^4)$ as in P3, with the appropriate sign from the outward normal.

In Green's formula on the punctured collar the inner cylinder constant for $K\partial_\nu Y-Y\partial_\nu K$ is $-\pi\int\psi\,\dot c_*$. Indeed the coefficient is $-4\int_0^{\pi/2}\sin^2(2\varphi)\,d\varphi=-\pi$. There are no lower amplitudes at this degree. Moving it to the other side and using (G.5), we obtain
$$
 \int\psi\,\dot c_*=
  \frac1\pi\sum_{\text{two faces}}\int
       Y|_{\rm face}\ K_{\rm in} (1+O(s^4))\,ds\,d\theta
       +O(\|\psi\|_{C^{k_0}}\delta^{1/2}M_0).
$$
Substitute (G.4) and (G.8). The $\pm4d_*$ terms cancel between the two faces due to the same signed graph motion in this quadrant. The moment $s^{-2}$ selects $X_1$ with coefficient $8\epsilon c_*/\pi$. The constant moment selects $Y_1$ with the pairing
$$
        \frac{8\epsilon}{\pi}\int
                Y_1\left(\frac{c_* L_0\psi}{4}
                                      -\frac{\psi L_0 c_*}{12}\right)d\theta .
$$
All higher terms cost at most $C\|\psi\|_{C^{k_0}}\delta(1+|\log\delta|)^k M_0$, absorbed into the displayed error. Integrate $L_0$ by parts and take the exterior derivative minus the chamber derivative, giving the factor $16/\pi$ and the average $c$. Finally the chamber basis motion contributes $-i\mu c_Q$. Testing against the Fourier characters proves (G.2)–(G.3).



# Exact whole-circle matching of the two real leading conormals

## W1. The theorem

**Theorem W.** In the model mirror problem there are genuine finite smooth one-seam pairs $A,MA$ with no hidden common fluid, with both individual exteriors connected, with $JA=A$ and with the fixed five-jet of O1, for which the following assertions hold on the **same** difference chamber and outer envelope.

1. The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5 .
$$
Its even part at one with respect to $J$ has dimension two.
2. The true exterior pressure under the sole unit wave $e^{iz}$ has leading coefficient $G(\theta)$ in $g=sG+O(s^2)$, with two independent directions. Here $s$ is distance on $\Sigma$ from the edge. There are two independent real functions $v_1^*,v_2^*$ from the genuine even part of that complete eigenspace such that
$$
       \partial_{\nu_Q}(v_1^*,v_2^*)^{\mathsf T}|_\Sigma
                              =s G(\theta)+O(s^2)
                  \quad\text{on the entire circle}.                \tag{W.1}
$$
The agreement is exact in every angular frequency at this order, including the constant mode. Neither pure-wave quadrature is replaced by freely chosen exterior data.
3. At the time of the leading-order alignment the graph displacements on the central wall may be taken flat at the seam, including on the buried side. The chamber and the true exterior are recomputed at all steps, including the distant end movements restoring the spectrum.

This statement concerns the first coefficient in the distance variable, not the entire face or infinitely many distance orders. The proof alone does not enforce $T_{10}=0$ or any analytic continuation criterion on the open exposed face. In particular it is distinct from the all-order *exterior-only* theorem. Here we use smooth controls compactly supported on successively smaller annuli. A positive-side analyticity requirement of an exact mirror solution would be a further issue for those controls.

## W2. Solving the principal two-function system with one real basis rotation

Use F and G. We seek $R=c_E-c_Q=0$. Take current even functions $c=(c_E+c_Q)/2$, $c_Q$ close to $1+i\cos\theta$ in $C^2$, as in F5 on a smaller fixed neighborhood. For the estimates first replace $c,c_Q,R$ by trigonometric polynomials $\widetilde c,\widetilde q,\widetilde R$ of bandwidth $N$ by Fourier truncation. We shall control the discarded tails below. The two approximating amplitudes are assumed close in $C^2$ to $1+i\cos\theta$. Write $\omega=\Im(\overline{\widetilde c}\,\widetilde c')$ so that $\omega/\sin\theta$ is strictly negative and bounded away from zero with smooth extension at the endpoints.

We solve the principal equation exactly for these truncated inputs:
$$
 \widetilde c X_1+\frac14 L_0(\widetilde c Y_1)
                 -\frac1{12} Y_1 L_0\widetilde c
              =-\frac{\pi}{16}(\widetilde R-i\mu\widetilde q).      \tag{W.2}
$$
Projecting by the imaginary part against $\overline{\widetilde c}$ gives
$$
      \omega Y_1'+\frac13\omega'Y_1=F,\qquad
 F=-\frac\pi8\left(\Im(\overline{\widetilde c}\,\widetilde R)
                               -\mu\Re(\overline{\widetilde c}\,\widetilde q)\right).
                                                                    \tag{W.3}
$$
On $0<\theta<\pi$ this is equivalent to
$$
          (|\omega|^{1/3}Y_1)'=\frac{F|\omega|^{1/3}}{\omega}.
$$
Thus take
$$
           \mu=
           \frac{\int_0^\pi \Im(\overline{\widetilde c}\,\widetilde R)
                                      |\omega|^{-2/3}\,d\theta}
                {\int_0^\pi \Re(\overline{\widetilde c}\,\widetilde q)
                                      |\omega|^{-2/3}\,d\theta}.
$$
The weight is integrable and the denominator is bounded below since the real product is strictly positive. Integrate from zero and divide by $|\omega|^{1/3}$. The choice of $\mu$ also permits integration from the right endpoint with the reversed sign, so there is a regular solution at both ends. Finally solve for the real $X_1$ by taking the real part of (W.2) against $\overline{\widetilde c}$ and dividing the resulting difference by $|\widetilde c|^2$.

We verify uniform regularity and bandwidth estimates for this solve. Use a complex strip $|\Im\theta|<a/N$ with fixed small $a>0$. Real products with conjugation on the real axis are continued by the polynomial $P^\#(\theta)=\overline{P(\bar\theta)}$. The uniform $C^2$ closeness of $\widetilde c,\widetilde q$ on the real circle persists with a bounded factor on the strip by the trigonometric maximum estimate in F6. In particular their products have the needed nonvanishing and $\omega/\sin\theta$ stays close to $-1$ there. Near either endpoint this last assertion follows by factoring the zero using the integral of the derivative on a straight segment. The zeros at the endpoints hold by evenness. The same analytic bounds give $\|\widetilde R\|_{\rm strip}\le C N E_0$ where $E_0=\|R\|_\infty$.

Near a zero use the signed angular coordinate $x$ centered there and write $\omega=xw(x)$. Then $w$ is even and uniformly close to a nonzero real constant on a fixed small real interval thickened to the strip. Put $W=|w|$ on the real interval, analytically extended with its fixed sign. The regular solution is
$$
       Y_1(x)=W(x)^{-1/3}
               \int_0^1 t^{-2/3}
                      \frac{F(tx)W(tx)^{1/3}}{w(tx)}\,dt .         \tag{W.4}
$$
This is holomorphic, even, and bounded by $C N E_0$. Away from the zeros ordinary integration in a zero-free strip gives the same bound using paths of bounded length and the already bounded endpoint values. The two solutions agree by the compatibility integral and uniqueness of analytic continuation. Thus $Y_1$ is a real even circle function with this strip bound, and the equation for $X_1$ by Cauchy estimates gives
$$
    |\mu|+\|X_1\|_{\rm strip/2}+\|Y_1\|_{\rm strip/2}
                                      \le C N^3 E_0.               \tag{W.5}
$$

## W3. A convergent sequence of actual deformations

Let $N_0$ be large and define integers
$$
         M_j=\lceil N_j(\log N_j)^2\rceil,\qquad
         N_{j+1}=\lceil N_j(\log N_j)^4\rceil .
$$
At step $j$ take $N=N_j$, $M=M_j$, $N'=N_{j+1}$. The accumulated central graph perturbation has angular bandwidth at most $M_{j-1}$ with initial bandwidth zero. While it and the basis displacement remain in a sufficiently small fixed neighborhood, F5–F6 show that the true current $c_E,c_Q$ are uniformly close to $1+i\cos\theta$ in $C^2$ and their tails beyond $N$ are bounded in $C^2$ by
$$
                             C e^{-c_1(\log N)^2}.                 \tag{W.6}
$$
Indeed for a holomorphic bounded function of strip width $\sigma$ the Fourier coefficients are bounded by $C e^{-|l|\sigma/2}$ by shifting the contour. Here $\sigma\ge c_*/M_{j-1}$ for $j>0$, and $N_j/M_{j-1}$ is bounded below by a fixed multiple of $(\log N_j)^2$. The polynomial losses in $N$ in summing the tail with two derivatives are absorbed by decreasing $c_1$. For the initial step use the fixed strip in F6. This proves the assumptions made for the truncated inputs in W2.

Solve (W.2), and truncate its resulting $X_1,Y_1$ at $M$ to get $X_1^\flat,Y_1^\flat$. By (W.5) their discarded tails through two angular derivatives are bounded by
$$
                           C e^{-c_2(\log N)^2}E_0 .               \tag{W.7}
$$
Each retained input has $C^k$ norm at most $C_k N^{2k+5}E_0$ for fixed $k$ by the mode count, enlarging $N_0$ if needed since $M\le N^2$. The choices of the truncations concern only the proposed motions. The actual PDE is never projected onto these modes.

Take $\delta=N^{-D_0}$ with a fixed integer $D_0>4k_0+40$ for the Fourier loss $k_0$ of (G.3). Add the displacement (G.1) built from the retained inputs, update $B$ by adding $i\mu B$, and use the **actual** four-control retuning at the new graph. The $\mathcal X$ norm of the central displacement plus the Euclidean norm of the basis change is bounded by
$$
                              C N^{L} E_0                          \tag{W.8}
$$
for a fixed $L$, for instance $L=D_0(K+1)+2K+6$ with the collar norm order $K$ of F1. In every other fixed $C^r$ norm the same bound holds with $K$ replaced by $r$ and a constant depending on $r$. Each pulse vanishes on an open seam neighborhood.

Let $E_{\rm new}$ be the supremum norm of the new *true* residual. We claim
$$
 E_{\rm new}
      \le C\left(e^{-c_3(\log N)^2}
                        +N^{-4} E_0+N^{2L} E_0^2\right),            \tag{W.9}
$$
with fixed $c_3>0$ and constants independent of the small prototype parameters. Assume the update has norm small enough to stay in a closed smaller neighborhood of F5. Taylor's formula with the uniform analytic bounds there supplies the quadratic remainder $C N^{2L} E_0^2$ in $C^2$, hence in the sum norm of Fourier coefficients by two integrations by parts. Apply (G.2)–(G.3) to the genuine linear term. In frequencies $|l|\le N'$, the sum of the weak errors in (G.3) is bounded by
$$
           C (1+N')^{k_0+1} N^{-D_0/2}N^5 E_0\le C N^{-4} E_0
$$
since $N'\le N^2$. Substituting the truncated amplitude data and the untruncated controls into the principal expression costs at most $C e^{-c_3(\log N)^2}$ on those frequencies in sum norm: use (W.6)–(W.7), the two derivatives in $L_0$, the retained polynomial bounds, and sum at most $2N'+1$ coefficients. The small neighborhood bounds $E_0$ by a constant. With these substitutions the new first-order residual cancels by (W.2), up to the old residual tail in (W.6). This estimates the low part of the updated residual. Its complement beyond $N'$ is estimated directly on the new solution by F6 with bandwidth $M$, giving (W.6) at the next scale. This proves (W.9).

Set $P=2L+8$. Choose $N_0$ sufficiently large in terms of the preceding **uniform** constants that (W.9) maps $E_0\le N^{-P}$ into $E_{\rm new}\le (N')^{-P}$. Indeed $N'/N$ is only a power of $\log N$ up to rounding, whereas the extra powers of $N$ on the right are strict and the exponential is smaller than any fixed power of $N^{-1}$. Also require the series of the bounds (W.8) with $E_0=N^{-P}$ to fit strictly into the chosen small neighborhood. Now choose the small $b$ and subsequently $\eta$ by F2–F5 so the initial mismatch from (F.3) is at most $N_0^{-P}$. These are **fixed positive** parameters from this point on. No limit of vanishing central scale or disconnected bodies is taken in the solution.

Induction proves these bounds at every step. Moreover for every $p\ge P$ the current residual is eventually bounded by $N^{-p}$. Starting from $P$, if the assertion holds for $p$, (W.9) gives it for $p+1$ after increasing the first index, since $(N')^{p+1}$ times the right side tends to zero. This proves the assertion for arbitrarily large integers $p$. Thus (W.8) at every fixed order gives summable changes in that norm. The central graph converges smoothly to a graph flat **relative to the starting one** at the seam. The finite far parameters converge by continuity of the same retuning map, and the basis stays invertible and converges by the total cost. The uniformly gapped cluster remains the complete triplet and all physical solution coefficients converge by F5. In particular the limit has $R=0$ pointwise on the entire circle. The angle between the two leading directions near $\theta=0,\pi$ stays nonzero by $C^2$ closeness of the normalized pair to $1+i\cos\theta$ and the invertibility of $T_b$.

The deformations preserve the single crossing, the tree attachment topology, absence of hidden fluid, positive asymmetric volume and both individual connected exteriors as in O4. They occur only on the chosen fixed scaled central collar and distant end patches, away from the very thin tube. The common smallness radius here is valid even as $\eta$ is initially chosen small: both kinds of patches have uniform clearance in their own units and do not meet the attachment neighborhoods, and the local crossing is protected by its fixed first jet. The opposite arms of $A$ join smoothly, and $J$ is preserved by the even inputs and the parity-preserving full retuning. By F1 the two physical comparison modes are the entries of $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$ after the solved basis change. Converting from the scaled distance to physical distance multiplies both leading coefficients by $b^{-2}$. This proves (W.1).

## W4. The next row

The sign conversion in F1 permits one additional direct check. In chamber coordinates $p=-u$, $q=a$ the necessary continued Taylor polynomial of the *normalized chamber pair* is $-W_E(-p,q)$. In (G.7) the cubic graph coefficient changes sign between the two quadrants and $\sin(2\varphi)$ changes sign under this reflection while $\cos(4\varphi)$ does not. Thus after (F.2) all degree-four terms in (G.7) already agree except the free chamber coefficient
$$
                              d_Q(\theta)=0 .                      \tag{W.10}
$$
This is the next required equation. It contributes at order three of the normal pressure, with no new arbitrary choice of a mode outside the complete triplet. The argument above cancels $d_Q$ in a derivative formula; it does **not** cancel its actual value in the field. No claim of full-face compatibility follows.


# Rotational starting geometry with its fourth chamber row already balanced

## B1. Purpose

In the scaled chamber coordinates of F1, $p=-u$, $q=a$, let $c_Q,d_Q$ denote the two coefficients in (G.7). We strengthen the *starting* geometry of F, before its subsequent paired deformations, so that
$$
                   c_Q=1+i\cos\theta,\qquad d_Q=0.                \tag{B.1}
$$
The outer estimate $c_E=1+i\cos\theta+O(b)$, the full rotational triplet at one and the uniform estimates of F will still hold. There are new fixed positive length ratios in this geometry. They are chosen before $b$ and the final axial tube radius $\eta$, with constants allowed to depend on the new fixed ratios.

The idea is to open a short annular passage in the central crescent. The region near the seam, on an additional scale $\varepsilon$, approaches a rounded quarter disk with access through a small arc at its bisector. Positivity of the two meridian factors from F4 makes the normalized corner data close to those of the Poisson kernel at that arc. Two fixed rotational deformations tune the fourth coefficient at the two different effective potentials. We give the details because a common scalar tuning of the two angular orders would not suffice.

## B2. An invertible two-by-two derivative on a quarter disk

Use planar coordinates $(P,Q)$, $P+iQ=\varrho e^{i\varphi}$, and the unit quarter disk
$$
                D_0=\{0<\varrho<1,\ 0<\varphi<\pi/2\}.
$$
The distinguished point $P_*$ is on the unit arc at $\varphi_*=\pi/4$. For a constant potential $\lambda$ close to zero let $K_\lambda$ be the Dirichlet Poisson kernel of $\Delta+\lambda$ for a unit boundary point mass at $P_*$. Near the vertex the solution has coefficients $c,d$ in
$$
       c\varrho^2\sin(2\varphi)
         +\varrho^4\left(-\lambda c\,\sin(2\varphi)/12+
                                             d\sin(4\varphi)\right)+\cdots.
$$
Here $c>0$ and $d=0$ by symmetry and separation. For a wall displacement at the arc away from $P_*$ write $\mathcal D=d/c$ for the changed ratio.

For a smooth outward normal speed $f$ supported on the interior of the arc away from $P_*$, the variation of $\mathcal D$ is
$$
          D_f\mathcal D(\lambda)
            =-a(\lambda)\int_0^{\pi/2}
                   f(\varphi)\,\sin(4\varphi)\,
                              \partial_\varrho K_\lambda(1,\varphi)\,d\varphi ,
                                                                    \tag{B.2}
$$
where $a(\lambda)$ is analytic and nonzero near zero. In fact the differentiated solution has Dirichlet data $-f\partial_\varrho K_\lambda$ and no variation of the point source, as is shown also by the cutoff construction in B3. For boundary data on the circular arc the fourth coefficient is obtained by projection onto $\sin(4\varphi)$ and multiplication by the leading coefficient of the regular radial order-four solution normalized to one at radius one. The latter factor equals one at $\lambda=0$. The denominator $c$ is nonzero and $d=0$, proving the formula.

The two densities for the value and first $\lambda$ derivative of (B.2) are independent even on the one side of the bisector. To check this, use the angular sine expansion for the Dirichlet data on the arc. For $l=2,4,\ldots$ the radial solution normalized at one has expansion at $\lambda=0$
$$
       \varrho^l\left[1+\lambda(1-\varrho^2)/(4(l+1))+O(\lambda^2)\right]
$$
by substitution in the radial equation. Hence at zero potential the two kernels $\partial_\varrho K_\lambda$ and $\partial_\lambda\partial_\varrho K_\lambda$ on the arc have sine series with respective coefficients
$$
              \frac4\pi \sin(l\varphi_*)\,l,\qquad
               -\frac4\pi\frac{\sin(l\varphi_*)}{2(l+1)} .
$$
These expressions hold distributionally by testing on smooth data supported inside the arc, or by radial limits and separation. Away from the pole they are ordinary smooth kernels by local boundary regularity. Their singularities at $\varphi_*$ are different. For clarity use the product-to-sum identity for the two sines and put $l=2j$. The leading part of the first series there is a nonzero multiple of $\sum_{j\ge1}j\cos(2j(\varphi-\varphi_*))$ in the Abel sense, equal away from zero to $-1/(4\sin^2(\varphi-\varphi_*))$ by the differentiated geometric series. The second has a nonzero logarithmic leading term since replacing $1/(2j+1)$ by $1/(2j)$ costs a bounded remainder and $\sum_{j\ge1}\cos(2jx)/j=-\log(2|\sin x|)$. The terms at $\varphi+\varphi_*$ stay bounded near $\varphi_*$. Thus the two kernels are independent on a punctured interval adjoining the bisector. The common factor $\sin(4\varphi)$ is nonzero there. The derivative of $a$ adds only a multiple of the first density.

Choose two fixed smooth arc speeds $f_1,f_2$ supported in this interval, away from its endpoints, for which these two rows are independent. Let $\xi=(\xi_1,\xi_2)$ denote the two small wall parameters on the arc. Then the map
$$
             \xi\longmapsto
          \big(\mathcal D(\xi,0),\ \partial_\lambda\mathcal D(\xi,0)\big)
                                                                    \tag{B.3}
$$
vanishes at zero and has invertible derivative there.

## B3. Kernel stability, rounding and two angular potentials

Here are the facts about kernels and changes of domain used below. All the planar domains have two right-angle arms at the origin, smooth near the distinguished point, and keep the same circular arc near that point. All are in a fixed bounded set. Consider a smooth real potential $V$ small in supremum norm so the Dirichlet energy minus potential is coercive by the enclosing-set Poincaré bound. Near an interior point $Y$ of the unchanged arc use a smooth localized version $K^0$ of
$$
                        \frac{1-|X|^2}{2\pi |X-Y|^2}
$$
in the unit disk, with the cutoff equal to one in a neighborhood of $Y$ and supported in the circular patch. The interior function $(-\Delta-V)K^0$ is in $L^p$ for $1<p<2$ since its only singular part there is $-V K^0$. It defines an $H^{-1}$ input by two-dimensional Sobolev embedding. Subtract its zero-boundary inverse from $K^0$ to obtain $K_V(\cdot,Y)$. For any compactly supported smooth interior test $f$, the zero-boundary solution $w_f$ of $(-\Delta-V)w_f=f$ satisfies
$$
                       \int K_V(\cdot,Y) f=-\partial_\nu w_f(Y).
$$
Indeed integrate the cutoff disk kernel against $-\Delta w_f$ using the disk Poisson identity applied to the product of $w_f$ and the cutoff. The cutoff commutator and potential terms are precisely the interior forcing subtracted above. This proves the representation and its normalization. Positivity follows by the weak maximum principle and the boundary point lemma for $w_f$ when $f\ge0$ is nonzero, and interior positivity by the strong maximum principle. In particular $c[K_V]>0$ in the vertex charts here by the corner barrier of F4.

These kernels depend continuously on $Y$ on a smaller fixed arc in $H^1$ near the vertex, since their displayed singular parts and interior forcings vary continuously in $L^p$ and they vanish away from their patch before applying the inverse. Varying the potential in smooth bounded families and varying the domains smoothly by charts equal to the identity near the pole gives the same continuity, including first potential derivatives and the first and mixed shape derivatives in the smooth controls of B2. This follows by differentiating the pulled-back coercive form and forcing. Near the corner the coefficients and their derivatives then converge by the local quadrant expansion of E as adapted in F1. For clarity, a differentiating parameter can first be complexified in a small chart neighborhood of a fixed smooth domain. The energy estimates on the inverse and the extraction bounds are uniform there, so Cauchy estimates give convergence also for derivatives under locally uniform convergence in the parameter. Equivalently the linear strip recurrence may be differentiated on the fixed chart. Here the coefficient $d$ is always taken with the free $\sin(4\varphi)$ convention of (G.7).

Round the two arc endpoints of the quarter disk symmetrically on successively smaller neighborhoods, inward, keeping the selected speeds and a neighborhood of the pole unchanged. A smooth bend in endpoint charts, tangent to the original curves at its two ends, suffices. The map (B.3) at the symmetric center still vanishes by the exchange of $P,Q$. Its derivative matrix converges to that of B2. To check convergence on these changing domains, use the localized kernel subtraction just described. For the subtracted zero-trace solve, extend by zero into the quarter disk. Energy bounds, compactness and testing on compact interiors give the unique limiting solve, and convergence of energies gives strong $H^1$. The same argument applies to the differentiated solves since shape changes are supported on fixed patches and potentials and their derivatives are bounded. For example use the fixed small control diffeomorphisms on the original planes and their pullbacks, with the shapes unaltered near the rounded corners. The differentiated forcing consists of derivatives of forms on already converging solutions, plus the differentiated kernel forcing, hence converges in the dual norm. The unchanged vertex then gives convergence of the extracted coefficients. Thus fix a symmetric rounding for which the derivative is still invertible. It can be chosen so that the two sides of the resulting meridian are graphs over $S=(P+Q)/\sqrt2$ off the pole. In the transverse coordinate $T'=(Q-P)/\sqrt2$ the original sides are the two signs of $\min(S,\sqrt{1-S^2})$. Round the bends of these graphs while preserving single-valuedness. The two controls avoid the pole and retain this property when small.

Now place this rounded domain with its controls at the local rim scale
$$
                   p=\varepsilon P,\qquad q=\varepsilon Q .
$$
Near the vertex make the two walls exactly $q=h(-p)$ and $p=-h(q)$ with the five-jet polynomial of F1 used as $h$ on both sides of zero. Use a fixed cutoff in the small variables $P,Q$ on the straight parts of the arms, with both changes $O(\varepsilon^2)$ in any fixed smooth norm. The resulting meridian still has the two graphs in $S$ just described. By (F.1), the two angular sectors $i=0,1$ in this cell use the potentials
$$
          V_i=\varepsilon^2\left(b^2+
                    \frac{1/4-i^2}{(1+\varepsilon T')^2}\right).
$$
In computing the corner ratios $\mathcal D_i$ of the two corresponding kernels at $P_*$ the degree-four basis includes the graph correction in (G.7) with its scaled coefficient. In particular the ratio for these scaled variables equals $\varepsilon^2$ times the ratio in $(p,q)$.

Uniformly for $\xi$ in a sufficiently small compact ball and $b$ in a bounded small interval, we have
$$
       \left(\mathcal D_0,\,
                   \frac{\mathcal D_0-\mathcal D_1}{\varepsilon^2}\right)
            \longrightarrow
       \left(\mathcal D(\xi,0),\,\partial_\lambda\mathcal D(\xi,0)\right)
                   \quad(\varepsilon\downarrow0)                 \tag{B.4}
$$
on the fixed rounded reference. Indeed both sectors have the same varied shape. Integrate the derivative of the coefficient ratio in the potential along the segment from $V_1$ to $V_0$ and use
$(V_0-V_1)/\varepsilon^2=(1+\varepsilon T')^{-2}\to1$.
The convergences and derivative continuities follow from the coercive inverse and the corner estimates above. In particular no division by a small error from changing the domain is used.

## B4. A positive real connecting passage and the physical tuning

In normalized coordinates $(S,T')$ open an arc of size $O(\ell)$ about $P_*=(1,0)$ on the outer boundary of the cell, leading to a straight narrow passage $|T'|<\ell$ in the increasing $S$ direction. Here $\ell>0$ is small, unrelated to the moment tests of F5. For example flatten the circular arc by translating $S$ by $1-\sqrt{1-(T')^2}$, attach a smooth outward quarter bend on scale $\ell$ at each side of the passage, and undo the translation. The bend enlarges the chamber outward. The original open cell lies inside the new chamber, and its boundary agrees with that of the chamber except on the opened arc. The two perturbed branches remain graphs over $S$: on the upper branch the flattened $S$ increases as $T'$ decreases through the bend, and undoing the translation only increases $S$ further as $T'$ approaches zero. On the straight part $T'$ is constant. The lower branch has the reflected property at the passage.

At $S$ between $2$ and $4$ join the two sides smoothly to the old rotational central crescent of F2, which in these coordinates already has upper and lower graphs $T'=\pm S+O(\varepsilon^2)$ on that interval. This can be done by a smooth cutoff between the two respective pairs of graphs, keeping strict ordering. The physical meridian radius there is $R_c=1+\varepsilon T'$ and $-X=\varepsilon S$. Thus the passage is annular around the $x$-axis. It does not introduce a boundary crossing or another fluid component. Indeed near the seam the upper graph is the exposed negative-side wall and the lower graph the buried one. Prescribe these graphs for negative $x$, and use their reflections for the corresponding positive-side walls. The two pieces of the single $A$-wall join by the chosen five-jet polynomial on a full smaller neighborhood. At each nonzero axial location in the modified region the two ordered radii are positive, with the same strict ordering as before. The modification is supported over a small axial interval in the old graph chart. It preserves the two solid cores, the connected meridian of the chamber, the topological ball property of the two materials and union, and the same visible seam. In particular the modification can be interpolated with the old radii while preserving ordering and the transverse first jet.

For each such positive-width assembly restore the exact rotational triplet by the two end controls of F2. The central change leaves all its arguments valid: the central piece is still contained in a ball of radius $O(b)$, the limiting triplet is on the same negative sphere, and the convergences follow by the same compactness proof. Use the small root of the contraction in F2, so the chosen parameters and the normalized real meridian modes depend continuously on $\xi$. The isolated one-dimensional radial sectors can be oriented by the same limiting signs. The lifted positivity in the entire downstream part used in F4 is unchanged, since the cap cut is fixed and the downstream volume still tends to zero with the small parameters. These statements hold uniformly for $\xi$ in the fixed small compact ball. For example any sequence failing the required convergence as $\eta\to0$ at fixed $b$ has a subsequence with $\xi$ converging, and the same limiting spherical mode and control argument then applies.

Restrict each positive meridian factor, conjugated by $\sqrt{R_c}$, to the original unopened cell. It solves $(\Delta+V_i)w=0$ there with zero traces except on the small opened arc, where the real boundary values are nonnegative and positive on an open subarc. Its corner ratio is a positive weighted average of the ratios of the kernels with poles on that arc. To justify the assertion, test with arbitrary smooth compactly supported interior functions. Integration against their zero-boundary inverse gives the representation as an integral of $K_{V_i}(\cdot,Y)$ times the trace in boundary measure by the identity of B3. The inverse is smooth near the arc, so this argument only uses a lifting there and zero traces elsewhere. On the vertex neighborhood the representation is also an energy-space integral by the uniform kernel bounds, and both corner coefficients pass through it by linearity and continuity. Divide by the positive leading coefficient. The weights are the product of the trace with the positive kernel leading coefficient. Consequently the true ratio differs from $\mathcal D_i$ for the centered pole by $o(1)$ as $\ell\downarrow0$, uniformly for the indicated parameters at fixed $\varepsilon$. This comparison needs no lower bound on the data escaping through the passage.

Fix the small parameter ball for (B.3) on the rounded reference so that subtracting the image times the inverse derivative at zero maps it into the concentric ball of half its radius. This is possible since the value at zero is zero and the derivative is invertible. The same map built with any sufficiently uniform approximation maps the closed original ball into itself, giving a zero by Brouwer's theorem. First fix $\varepsilon>0$ sufficiently small in (B.4), then $\ell>0$ sufficiently small for the normalized ratios of the actual modes to make the divided pair in (B.4) such an approximation. The factor $\varepsilon^{-2}$ is now just a fixed number. For each sufficiently small $b$ and then sufficiently small $\eta$ this gives a $\xi$ for which both actual fourth coefficients vanish. There is no need to differentiate the small passage transmission with respect to $\xi$.

For these fixed $\varepsilon,\ell$ all uniform arguments in F apply on the compact family of central shapes. In particular the scaled central domains are smooth away from the seam with fixed local charts and depend smoothly on $b^2$ with a uniform $O(b^2)$ change from their static shapes. The isolated static monopole and first angular response have strictly positive leading coefficients by the maximum principle and the sector barrier of O2, uniformly by compactness. Neither argument requires star-shapedness. The background at the origin from the remote pair alone has not changed. Take the normalizing $T_b$ of F for each such isolated shape, held fixed after its selection. The return estimate and normalized inverse proof of F3 are uniform in these parameters. The Harnack chain of F4 within the central piece may use constants depending on the fixed two small cell parameters but is uniform in the remaining compact family. The required central collar in F can be restricted to lie strictly inside the new polynomial vertex chart. The axial tube away from this chart and the four end controls are unchanged. Thus all estimates of F with fixed finite norms are available, with uniform constants chosen before $b,\eta$, and (B.1) holds exactly. This proves the balanced prototype.


# Matching the fourth chamber coefficient as well as the leading pair

## H1. Statement

**Theorem H.** The whole-circle matching in Theorem W can be arranged with the additional exact condition
$$
                              d_Q(\theta)=0
                       \quad\text{on the entire circle},           \tag{H.1}
$$
in the coordinates of (G.7). Consequently, on the same physical geometry the two real pressure components of the true exterior and the two corresponding Dirichlet conormals from the actual even part of the complete chamber triplet agree through order four in the normal distance to the seam on $\Sigma$. The order-six free field coefficients are not prescribed by this result.

We use the balanced prototype B and the uniform estimates of F, including the uniform angular strip for the extracted coefficients. The local expansion is needed through order six here, so increase the fixed finite $K$ of F once if necessary. All finite norms used in this chapter are fixed before the choices of $b$ and $\eta$. In particular the estimates are uniform even though the chosen normalized chamber modes can be large on the remote ball. We start at (B.1), before the iteration of W, and perform one joint iteration.

## H2. Two independent wall motions and their four moments

Use $s>0$ for the coordinate on each ray in the scaled charts, not physical arclength. In the chamber let the two increasing-coordinate face displacements be
$$
     F_I=P+T,\qquad F_\Sigma=P-T,\qquad
       \dot h(-s)=P+T,\qquad \dot h(s)=-P+T .
$$
Here $P,T$ are real even-in-$\theta$ functions supported at $\delta<s<2\delta$. Thus the exterior has the two identical graph displacements $-P+T$. We continue to use the same full triplet correction and basis increment $\dot B=i\mu B$ as in G.

Write $[F]_j=\int s^{-j}F(s,\theta)\,ds$. We prescribe the following moments:
$$
 \begin{array}{c|cccc}
           &4&2&1&0\\ \hline
     P&0&A&0&B_1\\
     T&X&Y&0&D
 \end{array}
 \qquad A=A_1+Y/2,\qquad B_1=B_2+D/2 .                            \tag{H.2}
$$
The profiles exist as actual smooth radial bumps. The functions $s^{-j}$ for $j=4,2,1,0$ are independent on $(1,2)$, and taking their Gram matrix against a positive interior bump gives smooth dual functions $\chi_j$ there. For a prescribed moment of index $j$ use $\delta^{j-1}\chi_j(s/\delta)$ times its amplitude. The largest radial size is $O(\delta^{-1})$ as in G. Thus (G.5) and (G.6) hold with $M_0$ replaced by the sum $M_*$ of the supremum norms of $A_1,B_2,X,Y,D$. We use separate subscripts to distinguish the angular control $B_1$ from the basis matrix $B$.

Set $d=d_Q$ and
$$
           \mathcal B(C_1,V)=L_0(C_1V)/4-V L_0 C_1/12 .
$$
The degree-two extraction of G3 now gives, modulo errors of the same form as (G.3),
$$
 \begin{split}
   \dot c_E&=\frac8\pi\{c_E(A-Y)+\mathcal B(c_E,B_1-D)\},\\
   \dot c_Q&=-\frac8\pi\{c_Q A+\mathcal B(c_Q,B_1)+2dD\}
                                                    +i\mu c_Q .
 \end{split}
$$
In fact the $d$ terms in (G.8) cancel for the $P$ displacement and add for the $T$ displacement. Consequently
$$
 \dot R=\frac{16}\pi\{c A_1+\mathcal B(c,B_2)\}-i\mu c_Q
       -\frac4\pi\{R Y+\mathcal B(R,D)\}+\frac{16}\pi dD
       +\mathcal E_2 .                                           \tag{H.3}
$$
The last two explicit terms contain current mismatches, to be estimated in the iteration. In particular the leading controls for $d$ do not interfere with the degree-two principal solve.

## H3. The fourth singular test

Use just the chamber for this section, with the letter $k$ denoting its common cubic graph coefficient $-1/4$ in scaled units. Its two quartic graph coefficients are opposite, and the quintic coefficients are equal. In (F.1) the term of degree one in the lower operator is antisymmetric under exchanging $p,q$ while the degree-two term is symmetric. Let $e$ denote the coefficient of $\sin(6\varphi)$ in the ordinary homogeneous degree-six polynomial in $W_Q$, in the angular harmonic decomposition on the unit circle. This is a local normalization, and $e$ is extracted from the true chamber field.

There is no logarithm through order six for **any** current chamber pair. To verify this, the data with leading coefficient $c_Q$ and $d=0$ are realized locally to that order by reflecting and negating the exterior polynomial recursion with arbitrary leading data $c_Q$. The two wall polynomials then agree with the chamber wall jets, by the smooth single graph through degree five, and the exterior sixth obstruction vanishes identically as proved in E and the trace calculation. This concerns polynomial solvability, not actual continuation. The additional mode $d r^4\sin(4\varphi)$ has no degree-five effect, and its degree-six contribution can be taken to be
$$
 r^6\left(-\frac{L_0d}{20}\sin(4\varphi)-4 k d\cos(6\varphi)\right).
                                                                    \tag{H.4}
$$
Indeed the radial divisor is $36-16=20$ and the two wall errors are $\pm4 k d$, cancelled by the displayed cosine. The order-six homogeneous freedom is the indicated $e$. Through degree six the contributions independent of $d$ are symmetric in $p,q$ at even degrees and antisymmetric at degree five. This follows directly from the equal cubic and quintic terms, opposite quartic terms, and the parity of the lower operator coefficients. The first free harmonic at six is symmetric too. There is no claim that the actual choice $e$ equals the choice required by the exterior.

For a periodic test $\psi$ take the singular function starting at degree $-4$:
$$
 \begin{split}
   K_{-4}&=r^{-4}\psi\sin(4\varphi),\qquad K_{-3}=0,\\
   K_{-2}&= r^{-2}\left(\frac{L_0\psi}{12}\sin(4\varphi)
                                      -4 k\psi\cos(2\varphi)\right).
 \end{split}                                                       \tag{H.5}
$$
The harmonic correction cancels the opposite order $-2$ traces from the leading term. No free multiple of $r^{-2}\sin(2\varphi)$ is included. Continue as in G3 and P3 to degree two, with zero actual face traces by lifting the remaining errors and then cutting off radially. At degree $-1$ and zero there is no Dirichlet angular kernel. There is no log through degree zero. Under $p,q$ interchange $K_{-4},K_{-2},K_0$ are antisymmetric and $K_{-1}$ symmetric by the same coefficient parities. At degree zero its part of highest angular differential order is exactly
$$
                    \frac{L_0^2\psi}{192}\sin(4\varphi) .           \tag{H.6}
$$
Indeed the source for this term is $-L_0^2\psi\sin(4\varphi)/12$ and the angular divisor is $-16$. The term itself vanishes on both straight rays. All other terms at degree zero, including the boundary correction, involve at most two angular derivatives of $\psi$ with real coefficients.

As in G3, the test has a residual bounded in $L^2$ by a fixed finite norm of $\psi$. The inner cylinder contributes the constant
$$
                          -2\pi\int\psi\,\dot d .
$$
To verify the absence of lower cross terms, take the shape derivative with the basis held fixed for now. Its degree-two and degree-four terms have the form (G.7) with differentiated amplitudes, since the annulus misses the seam for each fixed $\delta$. The leading product of $K_{-4}$ and the degree-two derivative integrates to zero on the straight angular interval by orthogonality. The shifts of the endpoints of order $r^2$ make a vanishing error after multiplication by $r^{-2}$, since both straight angular factors vanish there. At total degree zero the degree-two field term paired with $K_{-2}$ and the symmetric parts at degree four paired with $K_{-4}$ integrate to zero by opposite interchange parities. The only remaining term uses $\sin^2(4\varphi)$ with factor $-8$, giving the displayed constant.

## H4. Face products through the constant term

Form the face products $M_I,M_\Sigma$ of the increasing-coordinate derivatives of $W_Q$ and $K$, times the conormal factor $1+f_s^2+R_c^{-2} f_\theta^2$ for the appropriate graph $f$. Write
$$
                         M_2=\frac23(c_Q L_0\psi-\psi L_0c_Q).
$$
The face expansions are
$$
 \begin{split}
 M_I &=8c_Q\psi\,s^{-4}+(M_2+16d\psi)s^{-2}
                  +A_{-1}s^{-1}+H+J_d+O(s^{1/2}),\\
 M_\Sigma &=-8c_Q\psi\,s^{-4}+(-M_2+16d\psi)s^{-2}
                  +B_{-1}s^{-1}-H+J_d+O(s^{1/2}),\\
 J_d&=\frac43 d L_0\psi-\frac45\psi L_0d .
 \end{split}                                                       \tag{H.7}
$$
The errors use a fixed finite norm of $\psi$. The two terms of order $s^{-1}$ will not be used by (H.2). There is no order $s^{-3}$ since the cubic solution term and the relative first singular correction both vanish and the graph starts at cubic order.

Here $H$ is completely specified as the constant coefficient in $M_I$ using $d=0$ at fixed $c_Q,e$. For explicit computation take $W_Q$ through degree six by the recursive wall trace and equation with those coefficients, and $K$ through degree zero by (H.5) and the same singular recursion. Multiply their $q$ derivatives at $q=h(-p)$, $p=s$, by the metric factor and retain degree zero. To check (H.7), the two leading test derivatives on the first face are $4\psi s^{-5}$ and $(L_0\psi)s^{-3}/3$. They change sign on the second face. Combine with (G.8) and (H.4), using the fact that the derivative of the $\cos(6\varphi)$ term in (H.4) vanishes on both straight rays. This gives the displayed $s^{-4},s^{-2}$ and $J_d$ terms. Corrections from evaluating the derivative of the $d$ harmonic at the cubic graph have relative order four by oddness across the straight face, so do not enter $J_d$. The other degree-zero terms in the two products have opposite signs. Indeed through relative order four an odd change of graph or operator coefficient occurs first at relative order three and cannot pair with an order-one change. The remaining coefficients, including the leading order-four metric correction, preserve the even-degree interchange parities of H3. The angular term of $e$ is symmetric, so it too enters with opposite signs. The remainder bound follows from the degree-six field expansion with remainder of order $6+1/2$ and the singular expansion through zero with all subsequent terms bounded by $O_{\rm ann}(r^{1/2})$.

Define the differential expression $\mathcal H(D;c_Q,e)$ by
$$
                     \int\psi\,\mathcal H(D;c_Q,e)
                                    =\int D H .
$$
This is a finite differential expression obtained by integration by parts on the circle. We need its endpoint behavior. The part of $H$ containing four angular differentiations distributed over $c_Q,\psi$, keeping the indicated $L_0$ operators, is
$$
      \frac{c_Q L_0^2\psi}{24}
               -\frac{(L_0 c_Q)(L_0\psi)}{18}
               +\frac{\psi L_0^2 c_Q}{48}.                         \tag{H.8}
$$

In fact the first term comes from (H.6), the second from the product of the two order-two relative corrections, and the third from the particular degree-six field contribution $r^6 (L_0^2 c_Q)\sin(2\varphi)/(12\cdot32)$. Its radial divisor is $36-4=32$. These particular terms already vanish on the straight rays, so the trace adjustments cost at most two angular derivatives. The remaining degree-zero terms consist of $24e\psi$ and expressions using $c_Q,\psi$ with at most two total angular derivatives and real coefficients. This also follows from the recursion, since using a nonconstant term of the lower operator or a geometry correction consumes additional radial degree without adding angular order.

Let $\omega_Q=\Im(\bar c_Q c_Q')$. At $\theta_*=0,\pi$ and for even $D$ with $D(\theta_*)=0$, we have
$$
       \Im\big(\bar c_Q\,\mathcal H(D;c_Q,e)\big)(\theta_*)
                  =\frac7{36}\,\omega_Q'(\theta_*)D''(\theta_*).
                                                                    \tag{H.9}
$$
Indeed $D'=0$ and $c_Q'=0$ there by parity. In the lower part only a real multiple of $c_Q D''$ may survive, with zero transverse projection. In (H.8) integration by parts yields the terms
$$
       L_0^2(c_QD)/24-L_0(DL_0 c_Q)/18+D L_0^2c_Q/48 .
$$
The terms with $c_Q D^{(4)}$ or constant multiples of $c_QD''$ are again parallel. The coefficient of $c_Q''D''$ is $6/24-1/18=7/36$, proving (H.9). The term with the unknown actual $e$ does not enter that endpoint coefficient.

Use the Green formula with $K$, remembering that the chamber boundary derivative trace of a positive graph displacement is minus that displacement times the increasing-coordinate derivative. The $-2\pi$ normalization above and the two signed products in (H.7) give
$$
 \begin{split}
 \dot d={}&-\frac1\pi\left[
        8c_Q X+\frac23\{L_0(c_QY)-Y L_0c_Q\}
                       +\mathcal H(D;c_Q,e)\right]\\
 &-\frac1\pi\left[16d A+\frac43 L_0(dB_1)-\frac45 B_1 L_0d\right]
                              +i\mu d+\mathcal E_4 .               \tag{H.10}
 \end{split}
$$
The bulk error uses (G.5), the wall error uses the support and size in (H.2), and the order $s^{-1}$ terms have zero moments. Thus both $\mathcal E_2$ and $\mathcal E_4$ satisfy (G.3) with $M_*$ and possibly a larger fixed finite $k_0$. The last basis term in (H.10) has now been included.

## H5. Joint exact iteration

Take the same angular sequence of W3 with $N=N_j$, $M=M_j$, $N'=N_{j+1}$. Put
$$
                             E_*=\|R\|_\infty+\|d\|_\infty .
$$
Truncate all current coefficient data $c_E,c_Q,d,e$ at order $N$. Their tails satisfy (W.6) through every required fixed finite angular order by F6, increasing the fixed extraction order and decreasing the exponential constant if necessary. Use tildes for the truncated quantities. Products, conjugation and real or imaginary parts are continued to the complex angular strip as in W2.

First solve (W.2) for $A_1,B_2,\mu$ instead of $X_1,Y_1,\mu$, with exactly the same right side. This removes $\widetilde R$ in the first two principal terms of (H.3). Next solve
$$
        8\widetilde q X+\frac23\{L_0(\widetilde qY)-Y L_0\widetilde q\}
              +\mathcal H(D;\widetilde q,\widetilde e)
                        =\pi\widetilde d,\qquad
                          \widetilde q=\widetilde c_Q .             \tag{H.11}
$$
For $D$ take $\sin^2\theta(a_*+b_*\cos\theta)$. Its second derivatives at $0,\pi$ are $2(a_*+b_*)$ and $2(a_*-b_*)$, so by (H.9) choose $a_*,b_*$ to solve the two transverse endpoint equations exactly. The coefficients $\widetilde\omega_Q'(\theta_*)$ are bounded away from zero by $C^2$ closeness to $1+i\cos\theta$.

Now solve
$$
        \frac43\widetilde\omega_Q Y'
             =\Im\left(\overline{\widetilde q}
                        [\pi\widetilde d-\mathcal H(D;\widetilde q,\widetilde e)]\right).
$$
The right side vanishes at both endpoints and is even. The Wronskian has only these simple zeros and is odd. The quotient is regular, odd and periodic, hence has zero circle integral and a periodic even primitive. Use $Y(0)=0$. The real part against $\overline{\widetilde q}$ now gives $X$ by division by $8|\widetilde q|^2$. This supplies a real even solution of (H.11), including its endpoints.

All these solved controls are bounded by $C N^{L_0'}E_*$ on a strip of width $a'/N$ for fixed constants $a'>0,L_0'<\infty$. For the first two functions and the scalar this follows from (W.5). For the others all coefficients on the starting strip have at most polynomial bounds in $N$ by their finite bandwidth and the common bounds of F. The truncated $\widetilde d$ has strip bound $C N E_*$. Operations producing $\mathcal H$ are a fixed number of differentiations and products. Division by $\widetilde\omega_Q$ uses the same endpoint factorization as in W2; for the numerator vanishing at an endpoint, factoring out the endpoint variable costs at most a constant times $N$ on a smaller strip by Cauchy's estimate. Integration for $Y$ costs only a bounded length. Subsequent differentiations on smaller strips cost further fixed powers of $N$. This proves the bound and gives (W.7) with $E_*$ and the required finite derivatives for the truncation of all five functions at $M$.

Implement the truncated controls (H.2) with $\delta=N^{-D_0}$, the same basis update and the same actual end retuning as in W3. Their cost in the fixed graph norm and basis norm is at most $C N^L E_*$ for some fixed finite $L$ after fixing $D_0$. Their cost in any fixed $C^r$ norm is bounded by the analogous estimate with a possibly larger finite exponent depending on $r$. The finitely many powers in $N$ for the *angular amplitudes* are independent of $D_0$. Thus $D_0$ can be chosen first to make the sum of both (G.3) errors through frequency $N'$ at most $C N^{-4} E_*$. The terms involving $R,d$ explicitly in (H.3) and on the second line of (H.10) cost at most
$$
                       C N^{L'} E_*^2+C e^{-c_4(\log N)^2}
$$
in that finite sum for some fixed $L',c_4>0$. Indeed the truncated discrepancies with any required derivatives have bounds by fixed powers of $N$ times $E_*$, and the discarded tails are exponentially small in $(\log N)^2$. Each of these explicit terms multiplies a discrepancy or its derivative by a control or its derivative. The same tail estimates justify using the truncated coefficient data to solve the principal equations.

All remaining estimates of W3 now apply to the pair of discrepancies. Specifically the uniform analytic dependence of F provides the genuine quadratic Taylor remainder also for $d$ via E in the chamber. The rotated exact fields in F6 give the new tail beyond $N'$ on both components. Increasing $L$ if necessary gives
$$
           E_{\rm new}\le C\left(e^{-c_5(\log N)^2}
                         +N^{-4}E_*+N^{2L}E_*^2\right).
$$
As in W3 choose the initial $N_0$ and smallness threshold with the fixed uniform constants, then choose $b,\eta$ and the actual balanced reference of B. Its initial $E_*$ is $O(b)$ because (B.1) holds exactly. The iteration remains small, crosses every fixed polynomial decay rate in $N_j$, and converges with summable costs in every fixed smooth norm. Both discrepancies vanish in the same limit by continuity. The physical and full spectral assertions of W persist.

Finally at exact $R=d=0$ the two normalized polynomials related by $W_Q(p,q)=-W_E(-p,q)$ agree through degree four by (G.7). They also agree at degree five since the two boundary traces and differential equations are then the same through this order and there is no degree-five Dirichlet harmonic. Both have no logarithm through degree six by H3. Differentiating and returning to the common physical normal and geodesic distance shows agreement through order four in the two pressures, with remainder $O(s^5)$. This proves H. The next equation concerns the actual free $\sin(6\varphi)$ coefficient in the continued polynomial. Neither its equality nor the degree-ten exterior log equation is imposed by H.


## C2. A real transport equation with one scalar compatibility condition

Let $m=6,10,14,\ldots$, $n=m+4$, $\gamma=m/6$. We use even circle functions for the $J$-symmetric geometry. Put $\omega=\Im(\bar c c')$. This is odd under $\theta\mapsto-\theta$ and by (C.1) has just two zeros, simple at $0,\pi$. For even $F$ define
$$
 \ell_\omega(F)=\operatorname{FP}\int_0^\pi
                           \frac{F}{\omega|\omega|^\gamma}\,d\theta .
                                                                    \tag{C.2}
$$
The finite part subtracts the diverging powers at the two endpoints, using the ordinary distance to each endpoint. An integral value by this convention is equivalent to the constant term after separate cutoffs tend to zero. There are no logarithmic endpoint integrals because $\gamma=1+2j/3$ for $j\in\mathbb N_0$, and an integral $\gamma$ is always odd, while the Taylor indices of the smooth factors at the endpoints are even.

For integer $q>\gamma$ the equation
$$
                      \omega f'-\gamma\omega'f=F                   \tag{C.3}
$$
has an even $C^q$ solution exactly when $\ell_\omega(F)=0$, for $F\in C^q$ even and $\omega\in C^{q+1}$ odd as above. The solution is unique. Indeed on the open interval $(f/|\omega|^\gamma)'=F/(\omega|\omega|^\gamma)$. At the left endpoint $x=\theta$ write $|\omega|=x w(x)$ with $w>0$ even, and $B=F/(\operatorname{sign}(\omega)w^{1+\gamma})$. The unique branch with even regularity there is
$$
 f(x)=w(x)^\gamma\left[
          \sum_{0\le j<q,\ j\ {\rm even}}\frac{B_j x^j}{j-\gamma}
          +\int_0^1 t^{-1-\gamma}\big(B(tx)-P_{q-1}B(tx)\big)\,dt
                              \right] .                             \tag{C.4}
$$
Here $P_{q-1}B$ is the Taylor polynomial and $B_j$ its coefficients. After $l\le q$ derivatives the differentiated remainder is bounded by a constant times $\|B\|_{C^q} t^q x^{q-l}$ before multiplication by $t^{-1-\gamma}$. Thus the solution is bounded in $C^q$. The other homogeneous branch, a nonzero multiple of $|\omega|^\gamma$, has no even $C^q$ extension. At the right endpoint use $x=\pi-\theta$ and a reversed sign for $B$. Agreement of the two primitives is exactly (C.2) equal to zero.

These operations are real analytic in the stated norms locally, by the formulas, bounded division of odd functions by the endpoint variable with loss of one derivative, and smooth pointwise powers of positive functions. To define an analytic solution map for general right sides, choose a smooth nonnegative nonzero $\eta$ compactly supported in $(0,\pi)$, extended evenly to the circle. Apply (C.4) and the interior primitive to
$$
                F-\eta\,\ell_\omega(F)/\ell_\omega(\eta) .
$$
Denote the result by $\mathcal S_\omega F$. This map is consistent as $q$ increases, by uniqueness of the even solution for the corrected right side.

# Starting the sixth-degree comparison and the degree-ten exterior test

## J1. Normalizations and the small-frequency limit

Use the scaled variables of F, the fourth coefficient of G, and the harmonic coefficient of H3 at degree six. Write $e_E,e_Q$ for the coefficients of $r^6\sin(6\varphi)$ in the respective normalized fields, taking the other particular terms with no such harmonic. They are defined independently of whether the two amplitudes $c_E,c_Q$ agree. If $c_E=c_Q$ and $d_Q=0$, continuation of the ordinary polynomials at degree six requires $e_E=e_Q$. Indeed negating and reflecting as in W4 preserves the sign of this sine harmonic.

Let $T$ denote the degree-ten exterior obstruction, taking the coefficient in the **scaled** positive coordinate $u$ of F and using the normalized real pair. By real linearity $T=0$ is precisely the physical exterior test. Write $h_j$ for the coefficients in this scaled graph. In the present proof $h_6=0$ and we vary $h_7,h_9$, with $h_8$ immaterial. The trace calculation gives the direct variation
$$
      2c_E g+\Lambda(f;c_E),\qquad
      \Lambda(f;c_E)=L_0(c_E f)/18-f L_0c_E/6,
      \quad L_0=b^2+1/4+\partial_\theta^2,                         \tag{J.1}
$$
for $\Delta h_7=f,\Delta h_9=g$ at fixed actual free data. In terms of the two amplitudes $c_E,e_E$, $T$ is a linear differential expression in these data for fixed graph. In the trace calculation the scaled free center coefficient at degree six equals $-e_E$ plus a fixed differential expression in $c_E$ since $\sin(6\pi/4)=-1$. Its multiplier in $T$ is $-4b^2/105$ by (T3) after rescaling. In particular this multiplier vanishes at $b=0$.

At $b=0$ with **constant** $h_7=f_0,h_9=g_0$, one has
$$
            T=C_4\, c_E^{(4)}+C_2(f_0)c_E''+C_0(f_0,g_0)c_E ,
              \qquad C_4=1/(32\cdot405)\ne0.                     \tag{J.2}
$$
Here the value of $C_4$ is the coefficient in the trace formula with $32T$ and $H_j=(\sqrt2)^{j-1} h_j$ in model-scaled variables. Formula (J.1) shows the slope of $C_2$ in $f_0$ is $-1/9$ and that of $C_0$ in $g_0$ is $2$. Fix $f_0,g_0$ by $C_2=C_4$ and $C_0=0$. Then
$$
        T=C_4(\partial_\theta^4+\partial_\theta^2)c_E               \tag{J.3}
$$
at this static reference, annihilating $1+i\cos\theta$. We use (J.3) for a derivative at the reference, without setting the wave number to zero in the final exterior problem.

We record a refinement of F3 for a compact smooth rotational family of scaled central bodies, with the same end construction. On the isolated scaled central body at $b=0$ let $E_i$ be the ratio of the degree-six harmonic to the leading coefficient of the two positive meridian factors of the static constant and transverse dipole solutions of O2, $i=0,1$. The cosine factor is removed in order one. Then, with the same normalization by the disconnected mean and first cosine as in F3,
$$
         c_E=1+i\cos\theta+O(b),\qquad
         e_E=E_0+i E_1\cos\theta+O(b).                            \tag{J.4}
$$
The estimates are in every prescribed fixed finite angular norm, first on the disconnected configuration and then on the actual base for sufficiently small $\eta$ depending on $b$. Here the static body is taken at the limiting scaled shape at $b=0$. In the families used below the chart change is $O(b^2)$ in each fixed norm, including the small change in the quintic coefficient.

To prove the second formula, work in fixed charts at $b=0$, absorbing this $O(b^2)$ change by the local analytic estimates, and examine the entire outgoing response on the scaled central collar through first order before normalization. The physical incident from the remote two-ball background has the form $C+bD_z Z_*+O(b^2)$ there, $Z_*$ the scaled axial coordinate of incidence. By O3 the return contributes an $O(b)$ constant and an $O(b^2)$ variation. At fixed scaled shape the interior equation has no first derivative in $b$ at zero. The spherical radiation multiplier derivative at zero is supported on the constant spherical harmonic: in O2 the linear coefficient of $P_l$ for $l\ge1$ is $-i$, cancelling the derivative of the exponential factor. Thus the derivative of the constant-input solution has constant right side on that sphere in the truncated boundary condition and zero wall trace. It is a scalar multiple of the static constant-input field by uniqueness, since the static input constant has nonzero constant forcing there. Accordingly the total through order one is a scalar multiple $C+O(b)$ of the static monopole solution plus $bD_z$ times the static transverse dipole solution, with $O(b^2)$ remainder in local energy and the extracted fixed orders by E. This applies with bounded regular incident returns by the same linear estimates. Using the mean and first cosine to define $T_b$ and $\|T_b\|=O(1/b)$ gives (J.4). At fixed $b$ use the convergence on unchanged central collars in F3 to pass to the connected base within the stated error. This proof uses the whole pure-wave background, including its return.

## J2. A symmetric radial pulse inside the balanced prototype

Keep the meridian construction of B on the fixed small cell scale $\varepsilon$, with the two arc controls $\xi$ in their small compact ball. The meridian passage width $\ell$ will be taken small later. Inside a still smaller scaled collar of the vertex, use the rotational displacement
$$
 \Delta h(-s)=F(s),\qquad \Delta h(s)=-F(s),\qquad
 F(s)=\sigma^5\chi_6(s/\sigma)X+\sigma^3\chi_4(s/\sigma)Y,
                       \quad s>0 .                               \tag{J.5}
$$
Here $X,Y$ are real scalars in a fixed bounded set, and the two smooth profiles supported in $(1,2)$ are dual to $s^{-6},s^{-4}$ in that order. Thus $\int s^{-6}F=X$ and $\int s^{-4}F=Y$. Use $\sigma$ small compared to the fixed cell size. The chamber is shrunk equally in both transverse graph coordinates and the exterior expanded equally.

We compare two pairs of normalized scalar problems separately for $i=0,1$.

* The exterior factors are those defining $E_i$ in J1 in the isolated scaled static domain.
* The interior factors are the Poisson kernels on the **unopened** cell of B at $b=0$, at the centered pole, with their scaled potentials $(1/4-i^2)/R_c^2$ in $(p,q)$ units. All ratios in J2 use the $(p,q)$ units, so a fourth ratio computed in B3 variables is divided by $\varepsilon^2$ and a sixth ratio by $\varepsilon^4$.

In each case divide the original factor by its positive leading coefficient. In the newly perturbed solution divide again by its own new leading coefficient. In these conventions (J.5) has the following effects on the sixth ratios, with $L_i=1/4-i^2$:
$$
 \begin{split}
    \Delta E_i&= \frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1),\\
    \Delta e_{Q,i}^{\rm cell}
             &=-\frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1).
 \end{split}                                                       \tag{J.6}
$$
The constant $\kappa_*$ is real and the same in both lines and both orders. Each fourth ratio changes by $o(1)$. Both comparison problems here use the limiting shape at $b=0$, including its vanishing quintic coefficient.

To prove (J.6), first note that the unperturbed normalized local norms in a fixed vertex neighborhood are uniformly bounded, even as $\ell$ decreases. For the cell this follows from B3 at fixed $\varepsilon$ by compactness. For the exterior the static monopole and transverse dipole factors are positive by O2. One can use the proof in the final three paragraphs of F4 locally. For the dipole divide by the scaled cylindrical radius before lifting, which is harmless on this patch. The collar and a smaller reference point for this estimate can be chosen independently of the passage width, as can the local sector barrier giving the lower bound on the leading coefficient in terms of the reference value. Thus E bounds the needed coefficients, including $E_i$, uniformly. The cutoff near the vertex will be chosen inside the fixed polynomial arm portions before the deformations (J.5).

The inverse for a compactly supported perturbation of the exterior static problem has uniform local energy bounds as well. For the difference field use the whole-space Dirichlet integral and the closure of smooth compactly supported exterior functions, extending by zero for the Sobolev bound of the local $L^2$ norm. The form is coercive with this norm regardless of the outer shape, and the data from the graph variation are supported in the fixed patch. This works for each angular factor by rotational invariance. For the cell use the coercive inverse of B3 after subtracting the singular part supported away from the perturbation, with fixed nonzero kernel normalization. Hence the estimates (P.5)–(P.7) apply with $m=6$, $\delta=\sigma$ and with constants uniform in the parameters just discussed. For precision, the norm of the local graph derivative is $O(\sigma^2)$, so on the complex disk of radius $c\sigma^{-2}$ the pulled-back operator difference is small in the energy form norm, and the changed form on the unperturbed normalized field has dual norm $O(\sigma^2)$. The substitution and scaled regularity proof of P2 is unchanged, with the separate two quadrant walls in the cell. No angular estimates are needed beyond the fixed two sectors. The inner expansions through degree six are ordinary polynomials by H3. It follows that at field degree $l=2,4,6$ the Taylor coefficients of order $j\ge1$ in a scalar parameter multiplying (J.5) are bounded by
$$
                          C\sigma^{2-l}(C'\sigma^2)^j .
$$
In particular the new leading coefficient is $1+O(\sigma^2)$. At degree four it remains to show that the linear term tends to zero. Use (H.5) and its face formula, with $\psi=1$ after removing each fixed angular factor, using the corresponding scalar $L_i$. The leading singular densities are opposite, so cancel on the equally displaced faces. All remaining densities are $O(s^{-2})$ on the support, and their integrals against $F$ are $O(\sigma^2)$. The bulk term is $O(\sigma^4)$ by the Eulerian form of (P.5). The same proof applies with the exterior wall coefficient or one can use the exact symmetry there.

For $e$ use the singular test beginning
$$
   r^{-6}\sin(6\varphi)+
    r^{-4}\left(\frac{L_i}{20}\sin(6\varphi)-6k\cos(4\varphi)\right),
$$
where $k$ denotes the common cubic coefficient in the relevant quadrant. Continue by P3 with separate wall corrections, lifting and cutting off as in G3. Indeed the order $-4$ trace error of the first term is $6k$ on each ray, cancelled by the displayed cosine. Both leading derivatives are $6s^{-7}$. As in (P.9) the inner constant from $e$ is $-3\pi$ times its change. The other constants pair only lower changes, already $o(1)$. On multiplying the increasing-coordinate derivatives with the conormal graph factor on each arm, the leading density is $12s^{-6}$, followed by zero at $s^{-5}$ and by
$$
                          (3L_i/5-L_i\ \pm24d)s^{-4}
$$
at the next order by (G.8). The $d$ terms cancel. The remaining densities are $O(s^{-3}(1+|\log s|)^k)$ for some fixed power here. With the two opposite domain signs of (J.5), Green's formula gives exactly the two linear terms in (J.6), up to $o(1)$.

The only other nonvanishing term can be the quadratic one at degree six. As in P4, in the meridian scaled by $\sigma$ the first Eulerian variation divided by $\sigma^4$ converges on the annulus to $\pm Y$ times the unique finite-energy harmonic function on the quadrant with traces $-2s\chi_4(s)$ on both rays, the sign being that of the graph motion. The $X$ term is smaller by $\sigma^2$. For any sequence of parameters compactness on scaled annuli follows by the same energy and smooth estimates, with uniqueness by the logarithmic strip argument, so convergence is uniform. Formula (P.6) for the second coefficient now gives the same limiting scaled trace on both domains and in both orders, since the sign occurs twice. The term containing the second field derivative is smaller because the order-two field is $2pq$ and has zero second derivative in the displacement coordinate. Only the $6s^{-7}$ leading singular test derivative survives. This proves the common real multiple $\kappa_*Y^2$. Terms of order at least three vanish by the coefficient bound above, and division by the slightly altered leading coefficients changes the bounded resulting ratios by $o(1)$. This proves (J.6).

## J3. Simultaneous initial smallness, with exact triplet

Also add the rotational displacement
$$
              \zeta(u/\tau)(f_0u^7+g_0u^9)
$$
on both signs of the graph variable, with $\zeta$ smooth, supported on $(-1,1)$ and equal to one near zero. This gives the desired exact jets of J1. The change of all ratios through degree six is $o(1)$ for fixed $\sigma$ as $\tau\downarrow0$, uniformly on the same families. Indeed the graph change has $C^6$ norm $O(\tau)$ and the local chart and energy estimates used above, followed by E with $N=6$, give the claimed continuity. One can keep the annulus (J.5) outside this new collar. The comparison in the exterior remains uniform as $\ell$ decreases by the same local estimates and static coercivity. With $\sigma,\tau$ sufficiently small the displacements preserve the graph properties of B4. Their sizes divided by the distance to the seam and their first derivatives are uniformly small. Each is rotational. Retain the identical formulas at positive $b$, with the original polynomial through degree five from F1.

Here are the simultaneous parameter choices. Use the pair of divided fourth ratios in (B.4) for the **true** two chamber sectors. Use as the other pair the difference of the two **static** exterior ratios $E_i$ on the perturbed limiting shapes and the corresponding **actual** chamber ratios $e_{Q,i}$ in $(p,q)$ units. In all four entries the chamber sectors are on the triplet corrected by the two end controls, and the ratios are continuous in $(\xi,X,Y)$ by F2, F4 and B4. The static shaped exterior used in these entries need not include the corrected far ends. Their physical effect on the normalization has already been taken into account in (J.4).

Choose the compact ball of $\xi$ and then $\varepsilon>0$ as in B4, allowing strict margins for the self-map there. At fixed $\varepsilon$ the unperturbed centered kernel ratios and the unperturbed static exterior ratios are uniformly bounded by J2 independently of $\ell$. Put
$$
                    \mathcal L(X,Y)_i=\frac{16}{\pi}(X-L_iY/30).
$$
This map is invertible since $L_0-L_1=1$ in the scalar notation of J2. Choose the closed ball for $(X,Y)$ large enough that applying $\mathcal L^{-1}$ to the unperturbed ratio differences plus any error of size at most one lands strictly inside it. Next choose $\sigma$ and then $\tau$ small. By (J.6) and its fourth-order estimate, the pair of centered fourth data stays within the strict error margin of B4 and the static exterior minus centered kernel sixth difference differs from its unperturbed value plus $\mathcal L(X,Y)$ by less than $1/3$. Here the unperturbed values are evaluated at the same $\xi,\ell$, and the fixed powers of $\varepsilon$ in the fourth pair do not affect the choices.

Fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and finally $\eta>0$ sufficiently small depending on $b$. The actual chamber ratios approximate those of the comparison kernels uniformly on the two compact balls. Indeed on the unopened cell B4 expresses **both** ratios as weighted averages over the small arc, and B3 gives uniform continuity in the pole for the compact family with $\varepsilon,\sigma,\tau$ fixed. The change of the centered kernel ratios from $b=0$ is uniformly small by continuity in shape and potential. The physical inputs are positive on the passage by F4 with the small cap cut as before. Hence the two prescribed error margins hold with the true chamber ratios. Subtract from $(\xi,X,Y)$ the two actual residual pairs multiplied respectively by the inverse derivative of (B.3) and by $\mathcal L^{-1}$. This continuous map takes the product of closed balls into itself. A fixed point gives
$$
             d_Q=0,\qquad c_Q=1+i\cos\theta,\qquad
                          e_Q=E_0+iE_1\cos\theta .                \tag{J.7}
$$
The two sector amplitudes here are normalized afresh as in F4 before freezing the reference moments and choosing the initial identity basis.

All newly selected shape parameters other than $b,\eta$ lie in compact sets, with the three additional scales fixed strictly positive. Consequently all estimates of F hold uniformly in the same sense as in the last paragraph of B4. In particular for each prescribed finite set of angular orders we obtain on these starting configurations
$$
      \|c_E-c_Q\|+\|d_Q\|+\|e_E-e_Q\|+\|T\|=O(b) .                \tag{J.8}
$$
This uses (J.4), (J.7) and (J.3), with the remaining coefficients in the tenth trace bounded and smooth in $b^2$. The small-frequency comparison establishes a uniform starting estimate for actual **positive** $b$ with the original physical wave number one. The desired zeros of the four entries require a further nonrotational, physical iteration.


# Actual pressure alignment through degree six and simultaneous vanishing of the tenth exterior obstruction

## J4. Claim and the enlarged moment table

**Theorem J.** One can obtain the physical assertions of Theorem H on one and the same finite $J$-symmetric geometry, together with
$$
                  e_E=e_Q,\qquad T=0
                             \quad\text{on }S^1.                   \tag{J.9}
$$
Use the precise normalization in J1. The two physical conormals in each phase then agree through degree six in the distance to the seam, and the true exterior expansion has no logarithm through degree ten. The graph has the same five-jet as in F1, with possibly changed seventh and ninth jets. This statement does not impose the next free chamber harmonic, or the interior-face conditions needed for a zero of the Robin loss.

We give the proof as a single iteration starting with J3. In F1 take the norm order $K$ sufficiently large for the fixed extractions and formulas below. In the space $\mathcal X$ allow changes with zero jets through **six** instead of $K$, keeping the same $C^K$ norm. The graph pullbacks, smallness estimates and the rotated analytic bounds of F5–F6 hold without the extra vanishing conditions. Indeed their form estimates use only the small first derivatives and the fixed leading geometry. For coefficient estimates we use E in the quadrant formulation of F1 through degree eight, permitting logs, with a fixed finite number of angular derivatives. The trace formula J1 is then an analytic function of these data and two additional graph jets. The usual basis and end correction will be made for every graph change. Retain $h_6=0$ throughout, with all functions even in $\theta$.

Use $R=c_E-c_Q,\ d=d_Q,\ S=e_E-e_Q$ and the actual $T$ of J1. The symbol $T_{\rm a}$ below denotes the antisymmetric displacement called $T$ in H2. Introduce the enlarged table with $P,T_{\rm a}$ having exactly the displacement meanings in H2:
$$
 \begin{array}{c|rrrrrr}
              j&6&4&3&2&1&0\\ \hline
        [P]_j      &X_6&Y_6&0&A&0&B_1\\
        [T_{\rm a}]_j&0&X&0&Y&t_1\cos(3\theta)&D .
 \end{array}                                                       \tag{J.10}
$$
Here $A=A_1+Y/2,\ B_1=B_2+D/2$. In addition the moments against $\log s$ are set to zero. Smooth dual profiles on $(1,2)$ exist by linear independence of the listed powers and the logarithm. Use the construction in H2 and add a multiple of the log dual, scaled by $\delta^{-1}$, of amplitude $-(\log\delta)$ times the prescribed zeroth moment. This realizes the absolute log moment exactly on $(\delta,2\delta)$. The maximal size is now at most $C\delta^{-1}(1+|\log\delta|)M_*$, where $M_*$ is the sum of the amplitude supremum norms, including the scalar $|t_1|$.

In what follows a weak error means a quantity bounded on Fourier character $l$ by
$$
                   C (1+|l|)^k\delta^{1/3}M_*                    \tag{J.11}
$$
for some fixed finite $k$. It includes errors multiplied by fixed-order differential operators with uniformly bounded sufficiently smooth coefficients, by testing on the adjoint applied to the character. Estimates G2 and H4 apply with the additional logarithmic factor, absorbed into (J.11). In using the face expansions one may first take one extra radial degree if necessary, so all terms of positive degree with fixed log powers are $O(s^{1/2})$.

The individual $c$ equations preceding (H.3), (H.3) itself and (H.10) hold with weak errors also for (J.10). The additional index $6$ is absent from those products. Index $4$ for $P$ cancels by the opposite coefficients in (H.7). At index $1$ in (H.7) one has $A_{-1}=B_{-1}$. Indeed this uses only the degree-five field against the leading test, the degree-two field against the degree $-1$ test, and possible face evaluation corrections. Under exchange of the two arms the degree-five field is antisymmetric, the leading test antisymmetric, the degree-two field symmetric and the degree $-1$ test symmetric. The asymmetry of the weight at this order is already included in those recursions. The graph correction to an increasing-coordinate derivative of a leading harmonic starts at relative order four, and there is no relative first correction to pair with a second one. The conormal factor likewise starts changing at relative order four. Thus opposite displacements at index $1$ cancel from $d$. These facts justify the two earlier solves without assuming that $d$ is zero in the iteration.

## J5. The sixth extraction on both sides

We specify a finite linear expression for the individual changes of $e_E,e_Q$, modulo (J.11). This also specifies the terms of these responses used in the tenth exterior equation. In each quadrant take the singular function
$$
 K_6=r^{-6}\psi\sin(6\varphi)+r^{-4}
       \left((L_0\psi)\sin(6\varphi)/20-6k\psi\cos(4\varphi)\right)+\cdots ,
                                                                    \tag{J.12}
$$
where $k$ is the common cubic graph coefficient in this quadrant. Continue through degree two by the separate-trace recursion of G3, setting the free sine harmonic at each later resonance equal to zero, using the angular harmonic convention for trigonometric polynomials. More generally if a particular solution is not trigonometric, one can use zero orthogonal projection on the angular kernel after subtracting a fixed endpoint lift. Use the polynomial convention whenever trigonometric. In the applications through degree zero one may equivalently use the construction below. Subtract the exact residual face traces as in G3 and cut off. The $L^2$ residual estimate is uniform with finitely many derivatives of $\psi$.

There is no logarithm through degree zero in (J.12). The cubic graph gives the displayed $-4$ term and there is no $-5$ term. The only remaining possible resonance through zero is at $-2$. Its possible log is a multiple of $r^{-2}\log r\sin(2\varphi)$. Pair the test by Green's identity with a local field polynomial through degree six having arbitrary smooth leading datum $c$, constructed as in H3. Its equation error is $O(r^5)$ and its two traces are $O(r^7)$, so all bulk and side integrals have limits at the vertex. The only log at power zero in the inner cylinder pairing is then a nonzero constant times the integral of $c$ against this multiple. Hence the multiple vanishes identically.

For clarity one can make a fixed smooth linear choice at all these orders without any piecewise convention. The negative orders in the **exterior** are Laurent polynomials in $z=p+iq,\bar z$ with coefficients differential in $\theta$. To see this start with pure powers $z^{-6},\bar z^{-6}$ and invert monomials by raising both exponents by one and dividing by their product times four. Through relative degree five, each term starting from a pure negative power at a lower step keeps its negative exponent strictly negative after these operations. In fact a starting total degree $-a$ has at most $a-1$ degrees left to add, and all exponent increments are nonnegative. The argument includes pure negative harmonic corrections. The particular terms therefore exist, and are symmetric under $p,q$ interchange. The trace corrections use symmetric homogeneous harmonics of each degree with equal traces, except when the residual is already zero at a resonance. Choose no free sine at such a resonance. Through degree $-1$ the chamber test can be chosen by negating and reflecting this exterior Laurent polynomial in $p$. The wall jets on its two sides give the reflected equations through those degrees. This prescription gives (J.12) in the chamber and fixes the lower resonant choices smoothly. At degree zero and beyond use the linear angular solve with endpoint lifts and a fixed kernel convention. We use these choices below.

Here is the precise response algorithm. Set the basis speed to zero during the following Green pairing.

1. Form the face products of the increasing-coordinate derivatives of $W$ and $K_6$, times $1+f_s^2+R_c^{-2}f_\theta^2$ on the corresponding graph. Denote them by $M_i^E,M_i^Q$, with the two faces indexed by $i$. Use the field data through degree eight, test data through degree zero, and all current graph coefficients contributing through the constant product term. Retain every nonpositive power of $s$, including its logarithmic part. The possible field log at degree eight is at most first power by H3 and the next simple resonance. Thus these are only the moments listed in (J.10), including $\log s$. There is no $s^{-5}$ term.
2. For each quadrant sum the two integrated products against the following displacements with the indicated signs:
$$
     E:\ (P-T_{\rm a}, P-T_{\rm a}),\qquad
     Q:\ (-P-T_{\rm a},-P+T_{\rm a})\quad (I,\Sigma).
$$
Here the signs include the Dirichlet differentiation. Integrate by parts in $\theta$ to pair against $\psi$.
3. Add the constant term of the inner cylinder integral
$$
        \int\!\int (Y\,\partial_r K_6-K_6\,\partial_r Y)\,r\,d\varphi\,d\theta
$$
using the two actual angular endpoints expanded at small $r$. In this instruction $Y$ denotes the differentiated **field**, computed through degree six by (G.7) and H3, with differentiated $c,d$ taken from the individual H2 formulas and (H.10) at $\mu=0$, omitting weak errors. Set its free sixth harmonic to zero for this calculation. Only graph jets through degree five are needed in this instruction, since the most singular product has power $-4$. The $c,d$ data enter by finite differential expressions.
4. Divide the resulting function paired against $\psi$ by $3\pi$. Finally add $i\mu e_Q$ to the chamber response only.

Indeed the omitted inner harmonic contributes exactly $-3\pi\int\psi\,\dot e$. The lower changes used in step 3 differ from the actual ones by weak errors, giving weak errors again. The bulk is bounded by G2 and the residual estimate, and the omitted positive-power terms on the annulus contribute at most (J.11). All endpoint and trace expansions here use bounded finite derivatives by F1. This proves the algorithm on actual varied fields including end retuning, without an unknown matching term at the current sixth order.

In particular the additional moments $X_6,Y_6$ enter the derivative of $S$ by
$$
    \frac4{3\pi}\left(12c X_6+\frac35 L_0(cY_6)-Y_6 L_0c\right),
                    \qquad c=(c_E+c_Q)/2 .                       \tag{J.13}
$$
They do not affect the inner lower terms. The face calculation is exactly that of J2 with $c$ restored, taking $\psi$ arbitrary and averaging over the two quadrants with opposite domain signs. The $d$ terms cancel. Projecting the expression in parentheses against $\bar c$ by imaginary part gives
$$
          \frac65(\omega Y_6'-\omega'Y_6/3),\qquad
                          \omega=\Im(\bar c c').
$$
The range on real even functions therefore has one scalar condition, (C.2) with $\gamma=1/3$, by the proof of C2 verbatim for this nonintegral exponent. We next show that the $t_1$ direction supplies the missing scalar.

## J6. A scalar missed by the principal sixth transport

Compute at the reference data $b=0,\ c_E=c_Q=1+i\cos\theta,\ d=0$. These are reference *coefficients* of the linear response, to be used by continuity on the actual configurations. No restriction on $e_E,e_Q$ is needed for this calculation. The $s^{-1}$ product, at relative order five in J5, is independent of the sixth free field harmonic, since the relative first corrections are zero and the homogeneous sixth harmonic creates no degree-seven term. It uses only the graph through degree six, with $h_6=0$.

Denote the relative order five exterior density by $M_5^E$, common to its two faces. On $\Sigma$ the chamber density at this order is $M_5^E$ and on $I$ it is $-M_5^E$. Indeed we can use zero sixth free harmonic on both sides for this coefficient. Then the field polynomials through degree seven are negatives of one another after $p$ reflection, by H3 and the nonresonant seventh equation. The tests are so related through degree $-1$ by J5. On $\Sigma$ reflection leaves the face parameter unchanged. On $I$ it evaluates the exterior Laurent density at $-s$, changing the sign of the $s^{-1}$ coefficient. Thus the $t_1$ derivative of $S$ paired against $\psi$ is
$$
                       -\frac4{3\pi}\int\cos(3\theta) M_5^E .
                                                                    \tag{J.14}
$$
There is no inner lower change for this control by J4.

We give reproducible exact arithmetic for (J.14). Use $P=p/\sqrt2,\ Q=q/\sqrt2,\ z=P+iQ$, and in these coordinates start the regular field and singular test with respective coefficient one at degrees $2,-6$ for their positive angular sines. The scaled graph divided by $P$ is
$$
                          H=P^2/2-P^3/48+O(P^6)
$$
at this reference. For angular Fourier order $j$ the lower operator is $2(1/4-j^2)(1+P+Q)^{-2}$. For either starting degree $a=2,-6$, form each homogeneous term $V_n$ up to $a+5$ as follows.

* Invert the source
$$
       -\sum_{r=0}^{n-a-2}2(1/4-j^2)(-1)^r(r+1)
                                          (P+Q)^r V_{n-2-r}
$$
by replacing $z^d\bar z^e$ with $z^{d+1}\bar z^{e+1}/(4(d+1)(e+1))$. At these degrees the denominators are nonzero as in J5.
* Subtract the order $n$ trace coefficient of the partial sum at $Q=PH$ times
$$
               \frac{\Re z^n+\Re(i\bar z)^n}{1+\cos(n\pi/2)}
$$
when the denominator is nonzero. When it is zero the trace vanishes, and use zero additional harmonic.

For input order $j$ and test order $l$ write $a_{j,l}$ for the coefficient at relative order five of the resulting product of $Q$ derivatives on the graph times $1+((PH)')^2$. This convention removes a common factor $2^{-5/2}$ from the corresponding physical scaled coefficient. Indeed the two fields contribute factors $2$ and $2^{-3}$ from their respective leading homogeneous normalizations, the two derivatives another $2^{-1}$, and $P^{-1}=\sqrt2\,s^{-1}$. The recurrence yields
$$
                    a_{1,2}-a_{0,3}=14/15,\qquad
                    a_{1,4}-a_{0,3}=-472/15.                       \tag{J.15}
$$
The accompanying standard-library script [outer-rim-lattice.py](outer-rim-lattice.py) implements these finite sums with rational pairs for Gaussian rationals. To reproduce its trace operation by hand, use $z^d\bar z^e=P^{d+e}(1+iH)^d(1-iH)^e$ and retain the binomial factors only through $H^2$ at relative order five.

In the imaginary projection against $1-i\cos\theta$, omitting the common factors $-4/(3\pi)$ and $2^{-5/2}$, the result is
$$
     \tfrac12[(a_{1,2}-a_{0,3})\cos(2\theta)
                       +(a_{1,4}-a_{0,3})\cos(4\theta)] .
$$
Indeed the imaginary input is $\cos\theta$ and the real input one, with the test-side derivatives transferred onto the products. Here $\omega=-\sin\theta$. Let $\ell$ denote the functional (C.2) for $\gamma=1/3$. Applying it to the transport of $\cos(n\theta)$ for $n=1,3$ shows
$$
       \ell(\cos 2\theta)=2\ell(1),\qquad
       \ell(\cos4\theta)=\tfrac54\ell(\cos2\theta).
$$
In fact the transport gives $(n+\gamma)\cos((n-1)\theta)/2-(n-\gamma)\cos((n+1)\theta)/2$. Also $\ell(1)\ne0$ since $\ell(\sin^2\theta)$ is an ordinary nonzero integral. Thus the displayed projected density has period $-(192/5)\ell(1)\ne0$. The choice $\cos\theta$ in place of $\cos 3\theta$ would fail this test.

The nonzero scalar persists under small perturbations in sufficiently high fixed angular norms of the lower data and for small positive $b$. This follows directly from J5 and (C.4) with $\gamma=1/3$, which also gives continuity of the finite part by subtracting the constant terms of the integrand after factoring out the endpoint singularities. At general current data the $t_1$ response is computed by the full J5 prescription. In particular no rotational or artificial standing-wave hypothesis is made on that data.

## J7. Supplying the missing scalar of the tenth test uniformly

The eighth and higher true coefficients are not external knobs in computing $T$. A direct jet control will change $T$ via (J.1), and the annular controls via the actual changes of $c_E,e_E$. Write this latter derivative as
$$
                   T_{\rm a}'=T_c\dot c_E+T_e\dot e_E ,
$$
using the individual H2 and J5 formulas with weak errors suppressed. Here $T_c,T_e$ are exactly the linear operators specified in J1 for fixed current graph coefficients. The direct transverse variation is $(\omega_E f'-\omega_E'f)/9$, where $\omega_E=\Im(\bar c_E c_E')$. Thus (C.2) with exponent one leaves one scalar again. Using $T_e$ alone would lose uniformity since it vanishes as $b\to0$. We instead use a free direction of the earlier $D$ control.

Work at the same reference as J6 with
$$
 c=1+i u,\quad u=\cos\theta,\quad \omega=u'=-\sin\theta,\quad
            e_Q=E_0+i E_1 u
$$
for arbitrary bounded real $E_0,E_1$, and take $h_7=f_0,h_9=g_0$ as in J1. We calculate a homogeneous direction of the principal solves of W2, H5 and J5–J6. Choose $A_1=B_2=\mu=0$. First take an arbitrary real smooth $D$ compactly supported inside $(0,\pi)$ and extend evenly. It contributes nothing at the two endpoints in (H.9). Choose $Y(0)=0$ and $X,Y$ from (H.11) with zero right side. Thus
$$
  Y'=-\tfrac18D'''-\tfrac7{48}\cot\theta\,D''
                               +aD'+b_*\cot\theta\,D                \tag{J.16}
$$
with bounded real constants $a,b_*$. Indeed (H.8) gives
$$
 \Im(\bar c\,\mathcal H)=\omega D'''/6+(7/36)\omega'D''
                                +a_1\omega D'+a_2\omega'D .
$$
The first two terms follow by differentiating the three products following (H.9). Every remaining term has the indicated lower form: the other operators have constant real coefficients in this angular model and use even total angular derivative order at most two, except for the multiple $24e_QD$ whose transverse part is a constant times $uD$. Solving $(4/3)\omega Y'+\Im(\bar c\,\mathcal H)=0$ yields (J.16). Use $t_1,X_6,Y_6$ from J6 and (J.13) to restore the sixth response to zero. This last operation leaves the earlier $c_E$ response unchanged.

Now $\dot c_E=-4(cY+\mathcal B(c,D))/\pi$. Apart from the factor $-4/\pi$ this is the pair
$$
                   F+i(uF+\omega D'/2-uD/6),\qquad
                    F=Y+D''/4+D/24.
$$
At this reference the tenth response is $C_4 L\dot c_E$, $L=\partial_\theta^4+\partial_\theta^2$ by J1. Its transverse period up to a nonzero fixed factor is
$$
 \int_0^\pi\frac{[L,u]F+L(\omega D'/2-uD/6)}{\sin^2\theta}\,d\theta,
 \qquad [L,u]F=4\omega F'''+6\omega'F''-2\omega F'.                 \tag{J.17}
$$
This is an ordinary integral because $F$ is constant near either endpoint and $L$ kills both $u$ and constants.

We check nonvanishing by integration by parts against $D$. At $x=\theta\downarrow0$ the leading coefficient on $D$ in (J.17) is
$$
                         -\frac{1235}{3}x^{-6}+O(x^{-4}).
$$
Indeed the first term of (J.17), after transferring derivatives to leave $F'$, has coefficient $-20x^{-3}+O(x^{-1})$. The two most singular contributions use $F'=D'''/8-7\cot\theta\,D''/48+\cdots$, giving $-150+175/3$ at $x^{-6}$. The second term uses $L(\sin^{-2}\theta)=120x^{-6}+O(x^{-4})$ and $-xD'/2-D/6$ at leading order, giving $-300-20$. The lower terms are uniformly bounded at the stated order for bounded $E_0,E_1$, by the convergent endpoint Laurent expansions. There is no cancellation. Choose a fixed nonnegative nonzero $D$ supported in a sufficiently small interval just inside zero to make this scalar bounded away from zero uniformly on the compact range needed in J3.

For the iteration take instead a fixed even trigonometric polynomial $D_*$ with $D_*=D_*''=0$ at both endpoints, retaining this nonzero scalar. To obtain it approximate the even smooth quotient of the chosen compact function by $\sin^4\theta$ by its Fourier polynomials in a sufficiently high fixed norm and multiply back by $\sin^4\theta$. Continuity here follows by the endpoint quotient in H5, by (J.17) understood as finite part for general even smooth inputs, and by C2. All coefficients used in these steps are bounded in the required norms uniformly in the compact range of the parameters. Thus the same scalar pivot persists for nearby data, with $b>0$ small. More explicitly for such data solve the earlier homogeneous principal equations with $D=D_*$, including the sixth solve of J6. Form the actual principal $T_{\rm a}'$ and take (C.2) of $\Im(\bar c_E T_{\rm a}')$ at $\omega_E,\gamma=1$. This scalar depends continuously on the input data in fixed finite norms, since all operations are finite differentiations, endpoint quotients, integrations, the finite-part operations of C2, and divisions by quantities bounded away from zero. Its value at the reference is the nonzero test just proved. In particular the higher current coefficients in J5 may be arbitrary in bounded sets: their contribution to the tenth pivot is multiplied by $T_e=4b^2/105$. There are no growing $\log\delta$ coefficients in these solves by the last moment condition in J4.

## J8. The simultaneous physical iteration

Here we describe the exact order of one linear solve, the tail estimates and the actual common update. Choose data as in J3 and restrict to a common small graph and frame neighborhood as in F5. In addition to the uniform fixed finite bounds, require the closeness conditions of W2, H5 and J6–J7 for all the pivots. This can be done uniformly. The reference values $(E_0,E_1)$ range over a fixed compact set by J3. All needed closeness apart from the bounded higher coefficients follows at the start from J1–J3, including the jets $h_7,h_9$. All maps of these data have uniform derivative bounds by F5, E, and the finite graph-jet evaluations. Even if an enlarged fixed norm raises the constants, these choices precede the final choice of $b,\eta$.

Use W3's $N,M,N'$, and define
$$
        E_*=\|R\|_\infty+\|d\|_\infty+\|S\|_\infty+\|T\|_\infty .
$$
Truncate current true data at $N$, including the four discrepancies separately. All input coefficients through degree eight, the needed graph jets and the data of $T$ have discarded tails bounded by $C e^{-a(\log N)^2}$ in any of the required fixed finite norms. In fact F6 and the same E estimate extend to all these inputs, and the graph itself has bandwidth bounded by the previous $M$, with trigonometric end motions as there. At the initial rotational graph the incident wave is still the prescribed one, and F6 gives a fixed-width strip. Products used in computing $T$ require only a fixed number of derivatives; either retain these derivatives in the uniform strip estimates or shrink the strip by a fixed factor, at polynomial cost in its inverse width. In particular the pivots stay away from zero on the truncated real data for all large $N$. In the following solve all coefficient data and discrepancies mean these truncations. The solve itself operates on whole angular functions.

1. Use (W.2) for $A_1,B_2,\mu$ as in H5. In $\dot R$ omit terms involving the products of $R,d$ with controls, and in $\dot d$ omit the terms involving $d$ times controls, as in H5. Take
$$
               D=\sin^2\theta(a_*+b_*\cos\theta)+t_*D_* .
$$
Choose $a_*,b_*$ by H5 to solve both transverse endpoint conditions. The scalar $t_*$ is free by the endpoint vanishing of $D_*$ and (H.9). Solve for $X,Y$ by (H.11) with this $D$.
2. Compute the full J5 response to the controls so far. Determine $t_1$ by compatibility of $\dot S=-S$ after transverse projection of (J.13), using J6. Solve for $Y_6$ by (C.4) at $\gamma=1/3$, then $X_6$ by real projection. These variables leave the preceding two solves unchanged. The individual change $\dot e_E$ used next includes all contributions, even from the earlier controls.
3. Determine $t_*$ by imposing (C.2) with $\gamma=1$ on
$$
                   \Im(\bar c_E[-T-T_{\rm a}']) .
$$
All previous answers are affine in $t_*$ and the coefficient here is bounded away from zero by J7. Substitute this scalar into **all** earlier answers. Solve (J.1) with right side $-T-T_{\rm a}'$ by (C.4) with $\gamma=1$ on its transverse equation, then use the real part to determine $g$. In forming the two individual responses in $T_{\rm a}'$ retain the H2 and J5 expressions before taking any differences.
4. Use the annular motions (J.10) and add on the full signed graph
$$
                \zeta(u/\delta)(u^7 f(\theta)+u^9 g(\theta)),
                                                                    \tag{J.18}
$$
with the cutoff from J3. This last motion implements the direct jets exactly. Its other linear responses in $c_E,c_Q,d,e_E,e_Q$ are bounded in any requisite fixed angular norm $C^j$ by
$$
                   C\delta(\|f\|_{C^{j+18}}+\|g\|_{C^{j+18}}).
$$
Indeed the graph in (J.18) has that bound in the mixed $C^6_u C^{j+18}_\theta$ norm. The proof of F5 for the variation of the local fields and retuning uses only first graph derivatives, and E in the version for the low mixed norm applies to the derivatives of the pulled-back fields. More explicitly the analytic form and coefficient estimates hold on a common ball in that mixed norm with these six fixed jets, so Cauchy's estimate gives the derivative bound. Thus the contribution of (J.18) to $T$ through the lower responses, beyond its direct jet term, has the same small factor with a fixed extra angular loss.

Each angular control above has norm at most $C N^{L_1}E_*$ on a strip of width $a_1/N$, for fixed $L_1,a_1>0$. The finite-dimensional scalars have the same bound. Indeed W2 and H5 apply, and all smooth input data have polynomial bounds on the initial strip, the discrepancies bounded by $CN E_*$ there. For (C.2) and (C.4), factor the endpoint zero of the odd Wronskian as in W2. On each endpoint rectangle use the Taylor subtraction in (C.4), taking a fixed integer $q>\gamma$. The differentiated remainder estimate there also holds on complex segments in the rectangle and costs at most a fixed power of $N$ by Cauchy's estimates on slightly smaller rectangles. For the finite part integrate the subtracted expression over the real interval, including the explicit finite parts of the subtracted powers. Away from the endpoints the primitive uses bounded paths on a zero-free strip, with the same real-sign choice of powers of the Wronskian analytically continued as in W2. The pieces agree by the scalar compatibility. These estimates and a fixed number of products, differentiations and nonvanishing divisions prove the claimed strip bounds. The homogeneous coefficient for $t_*$ can be computed separately with unit scalar and zero discrepancies, with polynomial bounds and the uniform inverse bound already proved. The radial factor $\log\delta$ in realizing (J.10) enters none of the principal equations.

Truncate the **solved controls** at $M$, including $f,g$, with the corresponding tail estimate (W.7) through all fixed derivatives used. Take $\delta=N^{-D_0}$ and implement one actual graph update, one basis update as in W3 and one retuning by the full four-dimensional map of F5 on this total graph. Recompute the true exterior and interior data. The combined graph and frame cost in the working norm is bounded by $C N^L E_*$ for a finite $L$ after fixing $D_0$, since all radial derivatives cost fixed powers of $\delta^{-1}$ and the log costs at most one extra such power. In any other fixed smooth norm the analogous bound has an exponent depending on the norm.

We detail how the estimates close on this **single new geometry**. In the low frequencies $|l|\le N'$ all weak errors (J.11) sum to at most $C N^{-4}E_*$ for sufficiently large $D_0$. Indeed their exponent $k$ and all angular polynomial losses are fixed independently of $D_0$, and $N'\le N^2$. The same estimate applies to the indirect linear error from (J.18), including the finite derivatives used in $T_c$. Truncation of input data or of solved controls in the principal formulas costs $C e^{-a_2(\log N)^2}$ after decreasing $a_2$, since the formulas use only fixed finite derivatives and products once the controls have been solved. The discarded discrepancy products from H5 cost $CN^{L_2}E_*^2+C e^{-a_2(\log N)^2}$ by its proof. The uniform analytic estimates of F5 and E in the working norm bound the true nonlinear Taylor remainder by $C N^{2L}E_*^2$ in $C^2$ for all four residuals, increasing $L$ if needed. Beyond $N'$ use F6 on the actual new fields with angular bandwidth parameter $M$ for the graph, and on the new jets and their finite differential expressions. Summing the tails gives a further $C e^{-a_3(\log N)^2}$ as in W3. Hence
$$
          E_{\rm new}\le C(e^{-a_4(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2)
                                                                    \tag{J.19}
$$
with common constants for the starting family. In particular no uniform relative bound of the Fourier tails by their current discrepancy was needed.

Choose $N_0$ as in W3 with these constants, then choose $b,\eta$ and the starting member of J3 giving $E_*\le N_0^{-2L-8}$. The induction of W3 using (J.19) yields superpolynomial decay in the current $N$ and summable costs in every fixed smooth norm. All four discrepancies tend to zero on a common limiting graph. The sum can be made arbitrarily small in the working norm by increasing $N_0$ first. The actual triplet, exact normalization and physical hypotheses persist as in W3. The signed jets (J.18) and the smooth limit preserve the single smooth wall on both sides of zero.

The order-six and order-seven normalized chamber polynomials now agree with the negatives of the corresponding exterior polynomials after $p$ reflection. At degree six this uses $S=0$ and H3. At degree seven there is no angular kernel, the reflected equations and traces agree, and the lower data have already matched. Through degree seven there is no logarithm, and (J.9) also rules out the tenth-order exterior logarithm. Returning to physical units and differentiating in the common direction on $\Sigma$ gives agreement of the conormals through order six, with an $o(s^6)$ remainder. The first further free harmonic in the chamber occurs at degree eight. No equality of that coefficient or of the full pressures on the open face follows here. This proves Theorem J.


### Exact finite-sum check

```python
"""Exact Laurent check for the paired sixth-order transport.
Coordinates P=p/sqrt(2), Q=q/sqrt(2), z=P+iQ.
All values are fractions over the rational Gaussian field.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

def z(a=0,b=0): return F(a),F(b)
Z=z(); O=z(1); I=z(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def powi(e):return (O,I,z(-1),z(0,-1))[e%4]
def put(L,key,val):L[key]=add(L.get(key,Z),val)
def sumz(it):
    a=Z
    for t in it:a=add(a,t)
    return a
def genbin(e,n):
    if n<0:return 0
    t=1
    for j in range(n):t=t*(e-j)//(j+1)
    return t
def extend(A,B):return {k:A.get(k,F(0))+B.get(k,F(0)) for k in set(A)|set(B)}
def times(A,B,bound=5):
    H={}
    for k,x in A.items():
        for l,y in B.items():
            if k+l<=bound:H[k+l]=H.get(k+l,F(0))+x*y
    return H

# Five-jet in scaled variables at zero wave number.
h={2:F(1,2),3:F(-1,48)}
hprime={k:(k+1)*v for k,v in h.items()}
metric=extend({0:F(1)},times(hprime,hprime))
hpows=[{0:F(1)}]
for _ in range(3):hpows.append(times(hpows[-1],h))

@lru_cache(None)
def trace_monomial(a,b,j):
    if j<0:return Z
    assert j<=5
    return sumz(mul(powi(n),z(H.get(j,0)*sum(
         (-1)**(n-l)*genbin(a,l)*genbin(b,n-l) for l in range(n+1))))
        for n,H in enumerate(hpows))

def trace(A,n):
    v=sumz(mul(val,trace_monomial(a,b,n-a-b)) for (a,b),val in A.items() if n>=a+b)
    assert v[1]==0
    return v[0]

def diffQ(A):
    B={}
    for (a,b),v in A.items():
        if a:put(B,(a-1,b),mul(v,z(0,a)))
        if b:put(B,(a,b-1),mul(v,z(0,-b)))
    return B

@lru_cache(None)
def tl(j):
    if j==0:return {(0,0):O}
    B={}
    for (a,b),v in tl(j-1).items():
        put(B,(a+1,b),mul(v,z(F(1,2),F(-1,2))))
        put(B,(a,b+1),mul(v,z(F(1,2),F(1,2))))
    return B

def even_harmonic(n):
    if n%4==2:return {}
    # Re z^n + Re(i bar z)^n has equal traces on axes.
    a=add(O,powi(-n));b=add(O,powi(n))
    d=2 if n%4==0 else 1
    return {(n,0):mul(z(F(1,2*d)),a),(0,n):mul(z(F(1,2*d)),b)}

@lru_cache(None)
def derivative(k,n0):
    A={}
    m=abs(n0)
    A[n0]={(n0,0):z(0,F(-n0,2*m)),(0,n0):z(0,F(n0,2*m))}
    for n in range(n0+1,n0+6):
        T={}
        for j in range(n-n0-1):
            ell=2*(F(1,4)-k*k)*(-1)**j*(j+1)
            for (a,b),v in A[n-2-j].items():
                for (p,q),w in tl(j).items():
                    aa=a+p+1;bb=b+q+1
                    assert aa*bb!=0
                    put(T,(aa,bb),mul(mul(v,w),z(-ell/(4*aa*bb))))
        A[n]=T
        s=sum(trace(B,n) for B in A.values())
        if n%4==2:assert s==0,(k,n0,n,s)
        else:
            for key,v in even_harmonic(n).items():put(T,key,mul(v,z(-s)))
    return {j:sum(trace(diffQ(B),n0-1+j) for B in A.values()) for j in range(6)}

def density(k,l):
    return times(metric,times(derivative(k,2),derivative(l,-6)))

def projected(j,n):
    assert n%2==1
    return [density(1,l).get(j,0)-density(0,n).get(j,0) for l in [n-1,n+1]]

if __name__=='__main__':
    for k,l in [(0,1),(1,0),(1,2)]:print(k,l,density(k,l))
    for j in (2,3,5):
        for n in (1,3,5):
            a,b=projected(j,n)
            print('order',j,'frequency',n,'pair',a,b,'weighted',a+(F(n)+F(1,3))/(F(n)-F(1,3))*b)

```


# Finite rows of the actual two-sided pressure problem

## K1. Data and graded equations

This chapter and the next ones extend the rim construction through higher distance orders. We use the scaled geometry, coordinate $p+iq=r e^{i\varphi}$, frame, retuning and unit-wave normalization in F. In particular the real pair is written as a complex function in these coordinates. The chamber has the **full** corrected triplet at eigenvalue one throughout. The actual comparison pair in the original real coordinates is $-T_b^{-1}$ times the chosen even frame, as in F1. The $J$ symmetry, smooth graph through zero, fixed five-jet and $h_6=0$ are retained.

For even $l\ge2$ denote by $y_l$ the coefficient of the harmonic $r^l\sin(l\varphi)$ in the quadrant expansion of the field. At an ordinary homogeneous polynomial use its full trigonometric harmonic decomposition. To make this a fixed linear convention even when there are logarithms, use the degree-zero log coefficient at order $l$ and apply to it the linear functional dual to $\sin(l\varphi)$ in the Gram matrix of the independent trigonometric functions
$$
                 1,\ \cos(j\varphi),\ \sin(j\varphi),
                              \quad j=2,4,\ldots,l
$$
on $[0,\pi/2]$. This convention agrees on ordinary homogeneous polynomials. There is a simple sine kernel for the quadrant at each such degree, so prescribing $y_l$ defines the free coefficient. In the exterior $y_l^E$ vanishes for $l=0\bmod4$ by interchange symmetry. In particular $y_2=c$, $y_4^Q=d$, $y_6=e$ in each corresponding quadrant.

Put
$$
       R_l=y_l^E-y_l^Q\quad(l=2\bmod4),\qquad
       D_l=y_l^Q\quad(l=0\bmod4).
$$
For $l=6,10,\ldots$ include also the row $T_{l+4}$ at grade $l$. This is the polynomial trace obstruction (E4) in scaled $u$, using (F.1), actual free exterior data through $l$ in the just defined convention and current graph jets. For a provisional calculation when a lower obstruction is nonzero, omit the logarithmic addition in computing subsequent polynomials as in C3, always setting each free sine coefficient to the actual $y_j^E$. This defines smooth differential polynomials even at intermediate geometries. When the previous exterior rows vanish, these are the actual obstructions by E. At grades through six the four rows are just the four equations of J.

Write $\mathcal F_n$ for all rows through even grade $n$. If all these rows vanish, then in the two quadrants the actual weighted field polynomials through degree $n+1$ agree by
$$
                           W_Q(p,q)=-W_E(-p,q)                     \tag{K.1}
$$
at the level of these polynomials. Indeed there is no exterior log at these orders by the included trace equations and the fixed automatic low rows. The reflected exterior polynomials satisfy the chamber equations and traces degree by degree by the single smooth graph through the seam. The indicated negation and reflection preserve the $\sin(l\varphi)$ coefficient at even $l$, and these are exactly the chamber coefficients. Polynomial solvability rules out an additional logarithm at each resonance by the angular recurrence. The odd equations have no kernel. This proves (K.1) to the asserted finite order, without continuing an actual solution across the open face.

In this convention, with other inputs fixed, the coefficient of $y_l^E$ in $T_{l+4}$ is
$$
                 \beta_l=\frac{b^2l(l-2)(l+6)}{120(l+1)(l+3)}
                       \ne0\qquad(l=6,10,\ldots) .                 \tag{K.2}
$$
Indeed the center amplitude has the extra factor $\sin(l\pi/4)$ multiplying $y_l^E$ plus terms of lower order, and (T3) has the same sign factor. The scaling multiplies the physical coefficient by $b^4$. Higher direct jets $h_{l+1},h_{l+3}$ enter with the exact change
$$
       \Lambda_l(f;c_E)+2c_E g,\qquad
       \Lambda_l(f;c)=\frac{L_0(cf)}{2(l+3)}-\frac{fL_0c}{6},
                 \qquad L_0=b^2+1/4+\partial_\theta^2 .            \tag{K.3}
$$
This is the scaled (T6). Both assertions concern the actual test whenever lower tests vanish. For provisional calculations one can use the same polynomial identities by linearity, since the part affected by the last free harmonic or by those high jets has no lower obstruction of its own.

## K2. A finite system of real graph directions

Fix $n$ throughout this chapter. Work in the actual neighborhood of F5 as enlarged in J4, with graph fixed through order six. Use $s>0$ as in H2. The two independent functions $P,U$ represent the variations
$$
             \dot h(-s)=P+U,\qquad \dot h(s)=-P+U.
$$
Thus $U$ is the displacement called $T_{\rm a}$ in J4. Denote the prescribed moment values by $P_j,U_j$, using $j=0,\dots,n$. For the annular part require
$$
            \int s^{-j}(P,U)\,ds=(P_j,U_j),
       \qquad \int s^{-j}(\log s)^k(P,U)\,ds=0,\quad 1\le k\le k_n .
                                                                    \tag{K.4}
$$
Here $k_n$ is a fixed sufficiently large integer covering all products in the Green procedure below. All moment amplitudes are real, even in $\theta$. All use the same support $\delta<s<2\delta$.

We also implement signed graph-jet changes $v_j u^j$ on both sides of zero, $7\le j\le n+3$, equal to these polynomials near zero. For these controls require **zero** finite parts for all the moments in (K.4), including those at $k=0$. Unless explicitly noted the finite part means the constant term when the integral from a small positive cutoff to infinity is expanded in powers of the cutoff and its logarithm.

All these requirements are compatible. The functions $t^{-j}(\log t)^k$ for $0\le j\le n,\ 0\le k\le k_n$ are independent on $(1,2)$ by putting $x=\log t$ and using independence of the exponential polynomials. For example successively applying the factors $(\partial_x+j)^{k_n+1}$ except one proves this. Thus dual smooth compactly supported functions exist as in H2. After scaling $t=s/\delta$ the log powers transform by an invertible triangular matrix polynomial in $\log\delta$ with polynomial inverse. A single prescribed moment at index $j$ uses profiles of size $O(\delta^{j-1}(1+|\log\delta|)^C)$ times its amplitude. For a jet of degree $j$ start with $u^j\zeta(u/\delta)$ as in J3. Its finite moment at index $l$ is $\delta^{j+1-l}$ times a polynomial in $\log\delta$, by direct integration including $l=j+1$. Correct these moments by the same dual profiles. This uses size $O(\delta^j(1+|\log\delta|)^C)$ times the amplitude and leaves the jet unchanged. In both statements the estimates persist under every fixed number of scaled derivatives $\delta\partial_s$, and the profiles are angularly independent. The constants and fixed log powers can depend on $n$. These are genuine smooth motions, with both arms of $A$ joined at the original circle.

Allow also the basis direction $i\mu B$ and always include the actual four-parameter end correction of F5 for the total graph change. Write $\mathcal V$ for the finite list of angular amplitudes and the real scalar, $\|\mathcal V\|_j$ for the sum of their $C^j$ norms and absolute scalar value, and $\mathcal P_\delta\mathcal V$ for the graph motion. In uses where the scalar is held separate, take zero scalar in $\mathcal P_\delta$.

## K3. The physical derivative and its finite leading expression

For each fixed $n$ there is a finite linear differential expression $\mathcal A_n(\mathcal V)$ giving the derivative of $\mathcal F_n$ under these physical graph and basis directions, up to errors $\mathcal E$ satisfying
$$
          |\widehat{\mathcal E}(l)|\le
               C(1+|l|)^k\delta^{1/3}\|\mathcal V\|_0 .            \tag{K.5}
$$
The expression is independent of $\delta$. It uses the actual paired field data through degree $n+2$, a fixed finite number of graph jets, and a fixed finite number of angular derivatives. We detail its construction to include all effects of moving the jets. At first take $\mu=0$.

For either quadrant and even $m\le n$, take the singular test beginning with $r^{-m}\psi(\theta)\sin(m\varphi)$, for a smooth periodic $\psi$. Use the actual operator of (F.1) and graph, continue to degree two by the recurrence of P3 and G3 and lift the final separate face errors with an angular interpolation. Use fixed linear inversion conventions for the regular angular parts at resonances, setting the free sine to zero. For the first negative corrections one may use the Laurent convention of J5 whenever the displayed recursions below give such polynomials. Choose the conventions to commute with exchange of the two sides whenever there is symmetry, by taking the symmetric or antisymmetric component. In particular use exactly G3, H3 and J5 at the first three grades. The test, cut off in a fixed subcollar, has zero face traces and $L^2$ residual. All computations use only finite expansions. The resulting actual derivative is independent of the intermediate conventions.

Write $Y$ for the Eulerian field variation at fixed coordinates, including the end restoration. It has zero incoming data in the exterior. It obeys the homogeneous equation in the unchanged interior of each quadrant and its traces are obtained by differentiating the Dirichlet condition. In the singular Green pairing $K\partial_\nu Y-Y\partial_\nu K$, each arm therefore contributes the increasing-coordinate derivative product of $W$ with $K$, times the conormal graph factor of J5, integrated against the following signed velocities:
$$
             E:\ (P-U,P-U),\qquad
             Q:\ (-P-U,-P+U) \quad (I,\Sigma) .                    \tag{K.6}
$$
All motion, including the jet profiles, is included in these velocities. In the graph $q=f(p,\theta)$ the conormal factor is $1+f_s^2+R_c^{-2} f_\theta^2$, and likewise on the other graph. Retain the products through $s^0$ including all log powers. There is no power below $s^{-m}$ because the regular field starts at degree two. Use (K.4), including its finite-part prescription for the jets, for the resulting integrals with a cutoff in the arm variable $s$. For a jet there may be an additional constant for the actual cylinder cutoff $r=\epsilon$. **Include** the constant term of the integral from $s=s_i(\epsilon)$ to $s=\epsilon$ of each such product times its velocity jet, where $s_i$ solves
$$
                 s_i^2+f(s_i,\theta)^2=\epsilon^2 .
$$
This is a finite local expression by $s_i=\epsilon+O(\epsilon^5)$. For a jet of order $m-1$ or higher it vanishes even with log factors.

Add the constant of the inner cylinder integral as in J5, using the two actual angular endpoints expanded at fixed $r=\epsilon$. Use the expansion for $Y$ through degree $m$ by formally differentiating the expansion of the actual field in **fixed** $p,q$ coordinates. This includes the differentiated graph jets and the differentiated free data at lower orders. In computing this constant set $\dot y_m=0$. To justify the differentiated expansion, for each fixed positive $\delta$ first use the exact moving quadrant chart as in F1, with local analytic dependence of the pulled-back field and finite expansions by E. The derivative at fixed coordinates subtracts the chart velocity dotted with the field gradient. The velocity vanishes to order at least seven at the seam. Thus the differentiated remainder still suffices for the constant extraction, and the result on the angular functions of the expansion is precisely the formal derivative at fixed coordinates. Equivalently differentiate the composed finite expansion in the exact chart and cancel its derivative from the coordinate change. Removing the free $\dot y_m$ term omits exactly $-(m\pi/2)\int\psi\dot y_m$ in this pairing.

The rest of the cylinder pairing uses lower responses, computed inductively by the same rules. Divergent terms do not enter the resulting equality of constants. Indeed the exact Green identity holds at every positive cutoff and the bulk integral has a finite limit. Transfer all derivatives of $\psi$ by integration by parts and multiply the total retained constant by $2/(m\pi)$. This specifies the individual response of $y_m$ with the claimed error. Restore the basis velocity by adding $i\mu y_m^Q$ to each individual chamber response. Form differences and differentiate the formal exterior trace polynomials with the corresponding actual graph-jet labels. This is $\mathcal A_n$.

Here are the error bounds. The total arm speed has size bounded by $C\delta^{-1}(1+|\log\delta|)^C\|\mathcal V\|_0$, supported in $0\le s<2\delta$. Consequently G2 gives an $L^2$ bound for $Y$ on the local subcollar of size $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$. This use of G2 allows the jets to reach the edge. For each fixed $\delta$ the proof by approximation is direct: delete the velocity inside $s<\epsilon$ by a scaled cutoff, then let $\epsilon\downarrow0$. The speeds converge in $C^1$ since all new jets start at order seven. The retuning derivatives, pulled-back solutions in energy and Eulerian derivatives in $L^2$ converge by F5, so the same G2 bound holds. The constants of the cutoff-velocity estimates depend only on the velocity size, support and G2 geometry bounds. This proves the bound for the omitted bulk term. On the arms the discarded product is $O(s^{1/2})$ using E through order $m+2$ and the singular construction with its two further orders. Its integral costs at most $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$ times a fixed finite norm of $\psi$. The same weak bounds apply in the induction over the inner lower responses, by taking the finite differential adjoints on the test. Absorbing the fixed logarithms into the small power and using Fourier characters proves (K.5).

We note a strong version on a bounded smooth baseline for the restricted high-grade motions specified below, with a fixed finite loss for each chosen output index $j$:
$$
               \|\mathcal E\|_{C^j}\le C\delta^{1/3}
                                                \|\mathcal V\|_{K_j}. \tag{K.7}
$$
For the later use of (K.7) it suffices to consider indices of moments at least $m-5$ at a top grade $m\ge14$, jets of order at least $m-1$, and zero basis variation. In this version a simpler proof gives the strong bulk estimate. The largest profile and first derivatives in the physical scaled chart cost $C\delta^{m-7}(1+|\log\delta|)^C$ times the corresponding amplitude norm, and their fixed angular derivatives have the same bound with a finite angular loss. The proof of F5 applied to the derivative gives this bound in local energy for the material variation, as the differentiated form uses only first derivatives. Angular difference quotients on nested collars give it with any prescribed finite number of angular derivatives. Indeed the forcing is a form derivative on the baseline field, and the angular derivatives of both factors have these bounds in the coefficient and energy norms, respectively, by the same induction as (E10). Taking the Eulerian variation gives at least the same $L^2$ bounds. In the integrated bulk term pull back to the fixed quadrant and transfer all angular derivatives of the test to the residual coefficients and the varied field. The coefficients, with these derivatives, have the same $L^2$ estimates by the finite construction. Cauchy–Schwarz in transverse variables and Sobolev embedding in the angle give the required strong bounds. The arm remainders also have strong estimates by the differentiated E estimates and integration by parts as in P3. Induct through the lower responses to give (K.7) in this version. No general strong estimate for unbounded-speed variations is needed below.

## K4. Dependence on finite regularity bounds

The preceding estimates are uniform on the compact starting families in bounded fixed graph norms as in J8. We record an extension for one already fixed physical pair, with $b,\eta$ fixed and with a possibly large upper bound $D\ge2$ for the required high graph norms. Work inside a common small $C^2$ neighborhood in the central graph and frame, so the two physical solution inverses, the complete cluster retuning and the $H^2$ estimate in G2 stay bounded. The support stays inside the original fixed central collar. For each fixed truncation order and finite set of required angular derivatives one can use bounds polynomial in $D$ for the following:

* the field coefficients, the necessary finite derivatives of the trace polynomials, the analytic bounds for the nonlinear quadratic error, and the constants of the weak estimate (K.5),
* the strip bounds from F6 for all these coefficient data on trigonometric inputs, with the same inverse-bandwidth strip width up to a fixed constant.

For (K.5) in this statement take the support scale $\delta<c D^{-C}$ with suitable fixed $c,C>0$. We provide the details since constants depending arbitrarily on a thin annulus would not serve in the higher-order step.

Use first the true local energy estimates in F5. On the fixed scaled collar the quadrant coefficients have finite derivatives bounded by powers of $D$ by the graph substitutions, with the Jacobian bounded away from zero. In the estimates by angular difference quotients as in (E10), the constants are sums of products of those bounds, the fixed local coercivity constants and the norms for earlier angular derivatives on slightly larger collars. This is polynomial at each fixed finite order. Real solutions and their pulled-back complexified families near admissible graphs obey the same estimates. Shrink the transverse radius to $r_0=c D^{-C}$, taking for instance $C\ge2$ large enough. In the coordinates divided by $r_0$, the graph $f(r_0 s,\theta)/r_0$ is uniformly bounded in every required fixed derivative norm, since the zeroth and first graph jets are zero and all high derivatives were included in $D$. For zero and first radial derivatives use Taylor with two radial derivatives, also after tangential differentiation. The angular part of the differential operator is now suppressed by $r_0^2$. Use the scaled version of the E argument exactly as in (P.7), with angular energy estimates already supplied. Transverse gradient energy in two dimensions is scale invariant, and the scaled $L^2$ bound follows by Poincaré since the material fields have zero traces. The strip recurrence uses only upper bounds on the suppressed angular coefficients. It gives bounds by powers of $D$ on the scaled coefficients and remainders. Returning to the original units at finite orders costs powers of $1/r_0$ and $1+|\log r_0|$, also polynomial. This works for the separate quadrant walls and all required remainder derivatives. The coefficients through degree $n+2$ therefore have the asserted bounds. The singular tests on the same small radius have bounds polynomial in $D$ as well, by their finite recurrence, the exact lift and the scaled cutoff costs. Their bulk residual norms and the constants on the two arms obey the same rule. This proves the polynomial claim for (K.5).

For the nonlinear remainder, use the field and graph-jet estimates on a common small complex ball in the requisite high norm about the graph in question. The form inverses require small perturbations only in Lipschitz norm and the scaled regularity reasoning just given applies to the pulled-back expansions as in E. The analytic estimates on the ball are therefore polynomial, and Cauchy's estimate gives the same for the first two derivatives. Alternatively a radius bounded below by a fixed inverse power of $D$ suffices. For a graph of angular bandwidth $M$, the smallness in the low norm and the bound $D$ in the high norm both persist with fixed factors on the complex rotations in F6 by the polynomial maximum estimate. The high derivative argument applies to the rotated solutions there. This gives the asserted strip statement, in which smallness of the central perturbation in the fixed low norm suffices, independently of $D$. The end changes are treated exactly as in F6, with the moments rotated together with the physical solution data. The rotation identity need only be applied to coefficients evaluated at real angles in fixed charts and then analytically continued in the shift.


# Higher rows, transverse equations and their scalar compatibility tests

## L1. The relevant face coefficients

Use the finite physical leading expression $\mathcal A_n$ of K3. For solving the principal system only, make the replacement
$$
                     c_Q\ \mapsto\ c_E=c,\qquad d_Q\ \mapsto\ 0
                                                                    \tag{L.1}
$$
in its coefficient data, recomputing all polynomials from the free data. All other true free data can be retained. We call the resulting linear map the principal system. On a matched configuration it gives the same result. More generally the replacement costs a finite differential expression bounded by the low discrepancies and their derivatives times the controls and their derivatives, with polynomially bounded coefficients on bounded sets by K4. This is a quadratic error when applying the system to solve for corrections, as in H5. The use of (L.1) never changes the fields in an actual residual evaluation.

Fix even $m\ge 6$ and use the **positive** quadrant $(p,q)=(u,a)$ for the following calculation, even when considering a test of an order absent from the symmetric exterior. Use the regular exterior polynomial through degree seven and the singular test starting at degree $-m$. Both walls have the same graph in this quadrant. The test has exchange parity
$$
                              \tau_m=(-1)^{m/2+1}.
$$
Define $M_j(V)$ by pairing against $\psi$, using the coefficient of relative order $j$ in the product of increasing derivatives on $q=h(p)$ times the conormal graph factor, integrated against $V$ on the circle. The leading power of the product is $s^{-m}$, so the moment for $M_j$ is of index $m-j$. Here we use $j=0,2,3,5$, for which no logarithm enters. As in J5 the test may be constructed by homogeneous Laurent polynomials through relative degree three. At degree four a log is allowed. The relative fifth source uses only the coefficients up to relative order three by the equation and by the cubic start of the wall, hence it contains no log. At this odd correction order there is no angular resonance. When $m\ge8$ the Laurent inversion of J5 still applies at relative order five. A degree-four correction of the test cannot contribute to the relative fifth product because the first regular correction is zero, and shifting from a straight ray starts at relative degree two. For the same reason the regular sixth free harmonic has no effect on $M_5$. The case $m=6$ at order five was used in J6.

In the chamber take the formal negated $p$ reflection of these test coefficients through relative order three and for the order-five term. This choice obeys the chamber equations and traces at those orders. At relative order four use the chamber angular recursion with possible logarithms, preserving exchange parity $\tau_m$ in the chamber at that relative order. This is possible because the operator and graph corrections of even relative order through four are symmetric under exchange and those of odd relative order through three are antisymmetric. In particular the quartic wall coefficients are opposite. For the regular field use H3 and (L.1), with negated reflection through the relevant terms. It need not have the same sixth coefficient as the exterior, since the separate harmonic does not enter these four products.

Consequently the individual **face** contributions to $(m\pi/2)\dot y_m$ for $l=m-j$ are
$$
 \begin{split}
     E &: \quad 2M_j(P_l-U_l) \qquad (m=2\bmod4),\\
     Q &: \quad -(-1)^j M_j(P_l+U_l)-\tau_m M_j(P_l-U_l).
 \end{split}                                                       \tag{L.2}
$$
Indeed the product on $I$ is the positive quadrant product at $-s$ and the one on $\Sigma$ uses exchange parity, as in J6. In addition the relative-four product on the two chamber sides has ratio $\tau_m$, even including its possible log terms, since the regular polynomial through relative order four has the parity in H3 at $d=0$. The relative-one products vanish.

Two cylinder observations will be useful. When the only lower free changes occur at degree $m-2$, their contribution to the inner pairing at grade $m$ is zero. The leading degree $m-2$ harmonic has parity $-\tau_m$, and its degree $m$ particular term determined by the order-two relative correction has that same opposite parity. The order-two test correction has parity $\tau_m$, so the cross integrals at total degree zero vanish. Changing the angular endpoints by $O(r^2)$ in the product of the two straight Dirichlet harmonics costs $o(1)$ after multiplication by $r^{-2}$. This uses the zero free convention at the current grade, and holds also for a chamber in which the lower harmonic is not symmetric. Second, when $m=0\bmod4$, changing the single signed jet $h_{m-1}$ directly has no such inner contribution to $\dot y_m^Q$. Its two graph variations in the chamber are identical, so the induced degree-$m$ trace corrections to the leading regular term are symmetric. A symmetric cosine solves this trace change with zero free sine. It pairs to zero against the antisymmetric leading test. The arm cutoff correction in K3 also vanishes for this jet. Higher jets have no direct inner effect at grade $m$. Thus these observations cover all the inner terms of the new directions used in L3–L4 below, while general earlier controls acting on higher grades must still use K3 in full.

## L2. A universal third-derivative term

Put $\omega=\Im(\bar c c')$ and write $M_j^\perp(V)=\Im(\bar c M_j(V))$. The following identities hold, with $m$ implicit in $M_j$:
$$
 \begin{split}
  M_0(V)&=2m c V,\\
  M_2(V)&=\frac{m}{2(m-1)}L_0(cV)-\frac m6 V L_0c,\\
  M_3(V)&=-\sqrt2\,M_2(V)+\kappa_m cV,\\
  M_2^\perp(V)&=\frac m{m-1}
            (\omega V'-\gamma_m\omega' V),\qquad \gamma_m=(m-4)/6 .
 \end{split}                                                       \tag{L.3}
$$
The constant $\kappa_m$ is real, smooth in $b^2$. The needed part of $M_5$ for $m\ge8$ is
$$
 M_5^\perp(V)
     =2^{-5/2}a_m[4\omega V'''+(6+b_m/a_m)\omega' V'']
                              +\alpha V'+\beta V ,
 \qquad
 a_m=-\frac{m}{(m-3)(m-1)},\quad b_m=\frac{2m}{3(m-1)} .             \tag{L.4}
$$
Here $\alpha,\beta$ are smooth, $\alpha$ odd and $\beta$ even. All unshown terms are fixed by the finite product rule in K3. Crucially
$$
                      4\gamma_m+6+b_m/a_m=16/3.                   \tag{L.5}
$$

The first two formulas are the leading product and the order-two computation of P3 or J5, using the sine normalization. The projection uses $\Im(\bar c c'')=\omega'$. To verify the higher constants, temporarily write $P=p/\sqrt2$, $Q=q/\sqrt2$ as in J6, with $\varphi=\arg(P+iQ)$. In these coordinates give the two leading harmonics coefficient one and use $P$ as the face parameter. The coefficient at relative order $j$ so computed must be multiplied by $2^{-j/2}$, by homogeneity including the two derivatives. The lower angular operator is now $2b^2+2(1+P+Q)^{-2}(\partial_\theta^2+1/4)$. Denote a highest angular derivative pair by $D=\partial_\theta^2$ in this calculation only.

For the regular field the coefficients of $D$ in the increasing derivative at relative orders two and three are $-1/3$ and $2/3$. The first follows from (G.7), the second by solving the degree-five equation with highest angular source $8(P^2Q+PQ^2)$ and zero ray values, giving $2(P^4Q+PQ^4)/3$. For the singular test the corresponding coefficients are $m/(2(m-1))$ and $-m/(m-1)$. Here are the details including the next iteration of the same calculation. The order-two relative term for $D$ is the sine harmonic of angular frequency $m$ times radial power $2-m$ divided by $2(m-1)$. At relative order three, omit the common radial power and use the angular functions
$$
 \begin{split}
   B_+ &=\sin((m+1)\varphi)-\cos((m+1)\varphi),\\
   B_- &=\sin((m-1)\varphi)+\cos((m-1)\varphi),\\
   B_3 &=\cos((m-3)\varphi)-\sin((m-3)\varphi).
 \end{split}
$$
The coefficients are
$$
       -1/[4(m-1)],\qquad -1/[2(m-2)],\qquad m/[4(m-2)(m-1)] .
$$
Indeed the source is $4(\cos\varphi+\sin\varphi)\sin(m\varphi)$, the first two terms use the divisors $(m-3)^2-(m\pm1)^2$, and the last term kills the ray traces. Differentiating at zero gives the asserted order-three coefficient. This proves the third formula of (L.3), since the angular derivative terms at this order have the common ratio $-2$ before the $2^{-j/2}$ conversion. All remaining terms there are real scalar multiples of the product of undifferentiated data.

At relative order five the $D^2$ source is $-2$ times the just computed order-three term plus $4(\cos\varphi+\sin\varphi)$ times the order-two term. Thus the three coefficients after dividing by the new angular divisors are
$$
     E_+=-\frac1{8(m-2)(m-1)},\qquad
     E_-=-\frac{2m-3}{8(m-3)(m-2)(m-1)},\qquad
     E_3=\frac m{8(m-4)(m-2)(m-1)} .
$$
Add $(E_+-E_--E_3)(\cos((m-5)\varphi)+\sin((m-5)\varphi))$ for the two ray values. Differentiation at zero gives
$$
        2(m-2)E_++4E_--2(m-4)E_3=-m/[2(m-3)(m-1)].
$$
This is multiplied by the regular leading derivative coefficient two, giving $a_m$. The two order-two times order-three products give $b_m$. There are no wall corrections to the highest angular terms at these orders. Every geometry substitution costs at least two relative degrees and no angular differentiation, and the graph is rotational through the relevant jets. For example a fifth-order term with four angular derivatives already uses two operator insertions of relative orders two and three. A term using four derivatives on the regular factor alone supplies no derivative on the control $V$. Hence the terms of total angular order four in the adjoint product are $a_m(cV)^{(4)}+b_m(Vc'')''$ and a multiple of $V c^{(4)}$, before scaling. Of the lower terms the only ones with $V''$ are parallel to $c$. This proves (L.4) and (L.5).

## L3. Scalar tests for the higher equations

The functions $c$ are even, with $|c|$ and $|\omega/\sin\theta|$ bounded away from zero as in W2. For $\gamma>0$ write
$$
                 \mathcal L_\gamma V=\omega V'-\gamma\omega'V .
$$
If $\gamma$ is not an even integer, use the scalar functional $\ell_\gamma$ of (C.2), with this exponent. The proof of C2 applies verbatim. The even solution is unique if the scalar vanishes.

If $\gamma$ is a positive even integer there are instead two endpoint tests. In the notation of (C.4) require the coefficient of $x^\gamma$ in the even Taylor expansion of $B$ to vanish at each endpoint. Indeed the integral for the local primitive has a logarithm precisely from that coefficient. If it vanishes, the same (C.4) with this summand omitted gives a regular solution near each end for $q>\gamma$. One may add any multiple of $|\omega|^\gamma$ there. This homogeneous term is smooth and even in the present case. On $(0,\pi)$ choose the primitive with $V(\pi/2)=0$, matching the two regular endpoint solutions by addition of the appropriate homogeneous multiples. Reflection gives a regular even periodic solution. This fixes a linear bounded choice with the same finite derivative and strip estimates as in J8. One can also compute the two constants by matching at fixed interior points, where the homogeneous solutions are bounded away from zero.

Composition of these tests with $M_5^\perp(D)$ gives independent real scalar directions in $D$ for every $m\ge8$. In the nonresonant case of one scalar, integrate by parts on smooth functions supported compactly in $(0,\pi)$. With $x=\theta$ near zero and $\omega=w x+O(x^3)$, $w\ne0$, the resulting density is
$$
  2^{-5/2} a_m |w|^{-\gamma_m}
      (\gamma_m+1)(\gamma_m+2)
               (4\gamma_m+6+b_m/a_m)x^{-3-\gamma_m}
                             +O(x^{-1-\gamma_m}) .                \tag{L.6}
$$
The coefficient follows by transferring the derivatives in (L.4) to the weights. The lower terms have the lower order indicated since $\alpha$ is odd. This is nonzero by (L.5). In the resonant case the coefficient of the freely prescribed $x^{\gamma_m+2}$ term of even $D$ in the endpoint test is a nonzero factor times
$$
          (\gamma_m+2)(\gamma_m+1)(4\gamma_m+6+b_m/a_m).
$$
This follows by applying (L.4) to $x^{\gamma_m+2}$ near the endpoint. At the right endpoint the possible sign reversal does not affect nonvanishing. Values of those jets can be assigned independently at the two endpoints.

For $m=0\bmod4$, let $k=m-2$ and $\lambda=k/6$. We can impose **in addition**
$$
                          \ell_\lambda(M_2^{k,\perp}(D))=0,         \tag{L.7}
$$
where a superscript $k$ means use order $k$ instead of $m$ in (L.3). In fact $\lambda$ is not an even integer. On compactly supported $D$ the left side is
$$
      \frac{k}{k-1}(\lambda-\gamma_k)
              \int_0^\pi D\,\frac{\omega'}{\omega}|\omega|^{-\lambda}
                                                       \,d\theta  \tag{L.8}
$$
by integration by parts. Its nonzero leading singular power $x^{-1-\lambda}$ is different from (L.6). This proves independence for one scalar, and in the resonant case it is independent of the endpoint tests since a compact interior function changes neither of them. The resulting finite-dimensional choices can always be made in the space of real even trigonometric polynomials. Approximate the finitely many smooth functions giving an invertible matrix in high enough angular norms. All the tests are continuous in such fixed norms by the Taylor-subtraction argument of C2, including for nearby $\omega$. In particular the chosen matrices remain invertible on a neighborhood of any given admissible $c$. For a uniform family with $c$ sufficiently close to $1+i\cos\theta$ in the relevant finite norms the same choices work. The finite-part test at exponent $\lambda$ here has deliberately been imposed without multiplication by $b^2$.

## L4. Adding a grade divisible by four

Let $m=8,12,\ldots$, $k=m-2$, and suppose the principal equations through $k$, including $T_{m+2}$, have been solved for a desired infinitesimal correction. Compute their response on $D_m$ by K3 in full. We describe adjustments leaving those earlier answers unchanged and solving for any required extra response on $D_m$. In the formulas set all unlisted directions to zero, taking superposition with earlier directions if some indices coincide. Use
$$
 \begin{array}{c|rrrr}
          j&m-5&m-4&m-2&m\\ \hline
         P_j&D&D/\sqrt2&Y/2-\kappa_k D/(4k)&0\\
         U_j&0&0&Y&X .
 \end{array}                                                       \tag{L.9}
$$
Here $D$ satisfies (L.7). At grades below $m-4$ only the index $m-5$ could enter, but it exceeds the last such even field degree. The grade $m-4$ is unchanged by the missing relative first term and by cancellation of $P_{m-4}$ on its two sides. The exterior rows through the one involving $y_{m-6}^E$ do not change either. At $k$ the relative third, second and zeroth terms of (L.2)–(L.3) show
$$
       \dot R_k=0,\qquad
       \frac{k\pi}{2}\dot y_k^E=
                    -\sqrt2 M_2^k(D)+\kappa_k cD-2k cY .          \tag{L.10}
$$
Indeed the difference response multiplied by $k\pi/2$ is
$$
     2M_3^k(D)+4M_2^k(D/\sqrt2)
                  +4M_0^k(Y/2-\kappa_kD/(4k))-2M_0^k(Y)=0 .
$$
There is no inner change at this grade. Equation (L.7) is exactly the transverse condition for compensating $\beta_k\dot y_k^E$ in $T_{m+2}$ by (K.3) using jets $h_{m-1},h_{m+1}$. Indeed
$$
        \Im(\bar c\Lambda_k(f;c))=\mathcal L_{k/6}f/(k+3).
$$
Solve for $f$ by C2, and for the real $g$ by projection onto $c$ and division by $2|c|^2$. These two compensating jet changes are bounded by a fixed multiple of $b^2$ times the size of (L.10) with a finite angular loss. They preserve the earlier exterior rows.

At grade $m$ the cylinder observations of L1 show that neither the common lower free change at $k$ nor the jet compensation contributes to the current inner term. The relative-four product on the two chamber sides is antisymmetric, so $P_{m-4}$ cancels even at that order. The resulting extra response is
$$
                 \frac{m\pi}{2}\dot D_m
                      =2M_5(D)-2M_2(Y)-2M_0(X).                  \tag{L.11}
$$
For any desired right side choose $D$ by the one or two scalar tests of L3 to make the transverse equation solvable, imposing (L.7) simultaneously. Solve for $Y$ by L3 and (L.3), then for $X$ by real projection. Use these results also in (L.10) and the compensating jet equations. This supplies all new rows without an inverse power of $b$.

## L5. Adding a grade equal to two modulo four

Let $m=10,14,\ldots$. After solving the preceding grades take the additional directions
$$
 \begin{array}{c|rrrr}
          j&m-5&m-3&m-2&m\\ \hline
         P_j&0&V&Y&X\\
         U_j&D&0&0&0 .
 \end{array}                                                       \tag{L.12}
$$
All earlier rows are unchanged. At $m-4$ the only possible term has relative order one. At $m-2$ the term at relative order three cancels for $U_{m-5}$, the order one is absent, and $P_{m-2}$ cancels by antisymmetry. The earlier exterior rows use only data through $m-4$. By (L.2) the additional response is
$$
                  \frac{m\pi}{2}\dot R_m
                =4M_0(X)+4M_2(Y)+2M_3(V)-4M_5(D).                \tag{L.13}
$$
First take $V=0$ and solve for $D,Y,X$ by the $M_5$ tests in L3, the transport and real projection. On adding a free $V$, change $Y$ by $V/\sqrt2$ and $X$ by $-\kappa_m V/(4m)$. This leaves (L.13) unchanged and changes the individual exterior response by
$$
              \frac{m\pi}{2}\Delta\dot y_m^E
                              =-\sqrt2 M_2(V)+\kappa_m cV .        \tag{L.14}
$$
For fixed $b>0$, use (K.2) and (L.8) with $k=m$ to choose this $V$ as a scalar times a fixed polynomial supplying the compatibility of the desired $T_{m+4}$ response. Then take the two direct jet changes of (K.3), now at orders $m+1,m+3$, to obtain that response. The prescribed lower grades and (L.13) are unaffected. This solves the new grade. The direct use of (L.14) costs an inverse power of $b^2$. For the uniform small-$b$ starting theorem below only $m=10$ needs a different construction, supplied in the next chapter.

## L6. Quantitative use of the principal solve

At each fixed final grade $n$, use J8 for the rows through six under (L.1), then L4 or L5 for each successive grade. At every step all effects of the earlier controls on the new rows are computed by K3. The special tables only prescribe how to add the missing responses, and do not discard the earlier effects. These tables and their compensating jets give a linear right inverse of the principal system. All orders in this assertion are finite, and for now the constants may depend on $b>0$. It is sufficient that the low data lie in the pivot neighborhoods of J and that the transport tests chosen in L3 remain invertible.

The angular estimates used in J8 continue to hold. For input trigonometric polynomials of bandwidth $N$, bounded in low norms as required for the Wronskian and scalar pivots, with all other required fixed norms bounded by powers of $N$, the answer has norm at most $C N^L$ times the size of the prescribed trigonometric residuals on a strip of width $a/N$. This follows successively from J8, the real scalar inverses, the endpoint and primitive formulas of L3 and fixed finite differential operations. For clarity, finite-data factors in the latter may cost powers of $N$, while nonvanishing divisions by $|c|^2$ and the signed endpoint factors of $\omega$ use the uniform closeness in $C^2$ and the holomorphic trigonometric estimate of W2. High derivatives needed for finite-part tests cost only fixed powers by Cauchy estimates. The input residual size may be measured on the real axis, since extending a bandwidth $N$ residual costs a bounded factor on the indicated strip. Truncating functions individually rather than preserving products is justified exactly as in J8 by using the exact low derivatives of the truncated data and estimating the differences by tails. For the scalar tests depending on derivatives of $c$ of high but fixed order, we will keep closeness in that order to the chosen reference in each application. These estimates concern right inverses of the finite principal expressions. An actual solution with the physical fields also requires controlling (K.5), the true high frequencies and the nonlinear errors.


# Uniform small-frequency construction through grade twelve

## M1. The additional uniform scalar at grade ten

We prove that the solution method of J can be started with all grades through twelve, on the same true fields. By L6 there is one potentially nonuniform scalar here, the compatibility of $T_{14}$ at grade ten. We first give a uniform substitute for (L.14). The data for the pivot calculation are
$$
           b=0,\qquad c=1+i u,\quad u=\cos\theta,\quad \omega=u',
$$
with the constant seventh and ninth graph coefficients of J1 and zero eighth coefficient. The scaled notation of the trace calculation gives $H_7=119/2880,\ H_9=127/69120$ since $H_j=(\sqrt2)^{j-1}h_j$. At this reference the part of $128 T_{14}$ due to a change $V$ of the center coefficient at grade six, the earlier grade-two data held fixed, is
$$
                 \frac{64}{9009}V+\frac{244}{45045}V''
                                           -\frac4{1287}V^{(4)}.   \tag{M.1}
$$
Here is a finite recurrence for the constants, implemented with exact fractions in [outer-rim-fourteen.py](outer-rim-fourteen.py). Write $X=\partial_\theta^2$, $a_{rj}$ for the polynomial in $X+1/4$ multiplying $t^{r-j}x^j$ for the variation at center degree six. For total degrees $r=6,\ldots,14$ start the $j=0$ entry at zero and use
$$
  j(j-1)a_{rj}=-(r-j+2)(r-j+1)a_{r,j-2}
       -(X+1/4)\sum_{q=0}^{r-j}(-1)^q(q+1)a_{r-2-q,j-2}
$$
for positive even $j\le r$, with missing entries zero. Substitute $t=y+H(y),x=y-H(y)$ with $y=u_{\rm graph}/\sqrt2$ and the coefficients above together with $H_3=1/2,H_4=-1/48$, other required coefficients zero. At each $r<14$ subtract the resulting trace coefficient of order $r$ divided by $\Re(1+i)^r$ times the homogeneous harmonic $\Re(t+ix)^r$ when the denominator is nonzero. At the resonances use the center values one at six and zero at ten. Both intervening resonant traces vanish, and the degree fourteen result is (M.1). Higher wall jets above degree nine cannot contribute here. At $b=0$ there is no contribution from changing the actual tenth free amplitude by (K.2), and a change of $e_E$ alone at grade six changes this $V$ by its negative.

Take the homogeneous direction (L.9) at $m=8$, so $D$ must satisfy both
$$
            \ell_{2/3}(M_5^{8,\perp}(D))=0,\qquad
            \ell_1(M_2^{6,\perp}(D))=0 .                           \tag{M.2}
$$
Solve (L.11) with zero right side. The compensation of $T_{10}$ is zero at $b=0$ by (K.2); for small positive $b$ it is $O(b^2)$ for bounded data. The earlier changes in $c,d$ vanish. This direction leaves free the issue of the grade-ten **difference**, which can always be compensated by (L.12)–(L.13) with $V=0$ without changing the grade-six value or the lower jets. At $b=0$ that compensation has zero effect on $T_{14}$. The following calculation proves that the direction of (M.2) can change its transverse period.

Let $a=\sqrt2/20$. By (L.3)–(L.4), the $Y$ in (L.9) obeys
$$
      Y'-\tfrac23\cot\theta\,Y
          =-2a\left(D'''+\tfrac23\cot\theta\,D''+
                                                A D'+B D\right), \tag{M.3}
$$
where $A$ is smooth bounded and $B=O(1/x)$ at an endpoint of distance $x$, smooth in the interior with a smooth numerator divided by $\sin\theta$. The leading coefficient follows from $4\cdot2^{-5/2}a_8\cdot7/8=-2a$. By (L.10), apart from the common nonzero scalar $-12/(3\pi)$, the variation of $e_E$ is
$$
              F+i\big(uF+2a\omega D'-\tfrac23 a\omega'D\big),
                      \qquad F=Y+aD''+a_0D,                       \tag{M.4}
$$
where $a_0$ is a real constant.

For compactly supported $D$ satisfying (M.2) inside a short interval near $\theta=0$, the solution $Y$ in (M.3) is supported inside the same interval since the regular homogeneous solutions at the endpoints are zero. The transverse period at exponent $10/6$ is, up to a nonzero factor,
$$
   \int \sin^{-h}\theta\,\left\{
         [L,u]F+L(2a\omega D'-\tfrac23a\omega'D)\right\}d\theta ,
       \quad h=8/3,\quad L=\partial_\theta^4+\alpha\partial_\theta^2+\beta ,
                                                                    \tag{M.5}
$$
where the constants in $L$ come from making (M.1) monic. We show (M.5) does not vanish identically subject to (M.2).

Rescale $\theta=\xi t$ with $1<t<2$ and small $\xi>0$, and use $D(\theta)=d(t)$ with $d$ in a fixed finite-dimensional smooth compactly supported space. The rescaled two tests (M.2), after multiplication by $\xi^{11/3-1}$ and $\xi^{2-1}$, respectively, converge to nonzero multiples of the integrals of $d$ against $t^{-11/3},t^{-2}$ by (L.6), (L.8). For a family in their common kernel with $d$ converging to $d_0$, the functions $\xi^2 Y(\xi t)$ converge smoothly on this interval to the solution $Y_0$ with zero initial data of
$$
        Y_0'-\tfrac23 t^{-1}Y_0
                              =-2a\left(d_0'''+\tfrac23 t^{-1}d_0''\right).
$$
This follows directly from (M.3) and the scaled lower bounds there. The solutions vanish off a common compact subinterval. The rescaled period (M.5) multiplied by $\xi^{h+3}$ tends to
$$
            \frac{358}{27}\,a\,h(h+1)(h+2)(h+3)
                                  \int t^{-h-4}d_0(t)\,dt .        \tag{M.6}
$$
For verification, the principal commutator is $-4t\partial_t^3-6\partial_t^2$, whose adjoint on $t^{-h}$ gives $-(4h+2)h(h+1)t^{-h-2}$. Multiplying the $Y_0$ equation by $t^{-h-1}$ and integrating by parts yields
$$
 \int t^{-h-2}Y_0=-2a\frac{h+1+2/3}{h+1-2/3}(h+2)(h+3)
                                                    \int t^{-h-4}d_0 .
$$
Adding $a d_0''$ leaves the factor $-17a/9$ times $(h+2)(h+3)$ in this integral. The other term in (M.5) uses $\partial_t^4 t^{-h}$ against $-2at d_0'+(2/3)a d_0$. The remaining factor is therefore $(4h+2)17/9-2(h+3)+2/3=358/27$, proving (M.6).

The three functions $t^{-11/3},t^{-2},t^{-h-4}$ are independent on $(1,2)$. Choose three smooth compactly supported tests dual to them. Keep the third with coefficient one and adjust the first two to satisfy the two actual conditions (M.2) after rescaling. The two coefficients converge to zero, and (M.6) is nonzero in the limit. Fix such a positive $\xi$. Approximate these three angular inputs by even trigonometric polynomials after even extension, re-solving the two linear conditions with the same normalization. Continuity in fixed finite norms of the tests and of the solution in L3 keeps the desired last scalar nonzero. This gives a fixed finite-dimensional choice, adjustable at the nearby current $c$.

We have obtained a direction preserving all principal rows through eight which, after restoring $R_{10}$, supplies the scalar for $T_{14}$ uniformly near this reference. At nearby data, use (M.2) with current coefficients, perform all compensations including (K.3) at $k=6$ and the new $R_{10}$ response, then compute the resulting $T_{14}$ derivative by K3. The changes in the two low jets are $O(b^2)$, and changes in $y_{10}^E$ carry the factor $\beta_{10}$, again $O(b^2)$. All unused higher data may lie in a bounded set. Thus the pivot remains uniformly nonzero for sufficiently small positive $b$ with the low data sufficiently close. Choose the scalar in this direction and the direct eleventh and thirteenth jets for $T_{14}$, now without any inverse small-frequency loss. This is the only change needed to L6 through grade twelve.

## M2. More rotational controls at the initial finite scales

Use the comparison problems of J2 on the $b=0$ limiting shapes. Both centered kernel and static exterior factors are always divided by their own leading coefficient for each meridian order $i=0,1$. For the exterior take the constant and transverse dipole factors. The quantities $y_l$ are now ratios in each sector. The two values of the static scalar potential on the seam are $L_i=1/4-i^2$. The fixed small cell scale is as in B3.

Add a new rotational annulus at a still smaller scale $\sigma$ for each $m=8,10,12$, with real scalar controls $X,Y$ specific to the grade. For $m=8,12$ use
$$
       U_m=X,\quad U_{m-2}=Y,\quad P_{m-2}=Y/2,\quad P_m=0,
                                                                    \tag{M.7}
$$
and for $m=10$ use $P_m=X,\ P_{m-2}=Y,\ U_m=U_{m-2}=0$. Here use just dual profiles for $s^{-m},s^{2-m}$ as in J2, scaled as in H2. No other moment cancellation is needed. In particular the size of this graph change is $O(\sigma^{m-3})$ in the zeroth norm for bounded controls. The lower free data through grade $m-4$ change by $o(1)$ as $\sigma\downarrow0$. At grade $m-2$ the two individual changes are both $-4Y/\pi+o(1)$ for $m=8,12$, and the chamber change is $o(1)$ for $m=10$. The exterior vanishes at that latter grade. At the new grade put $a_m^*=(m-4)/(12(m-1))$. Then
$$
  \begin{split}
    \Delta D_{m,i}
       &=-\tfrac8\pi\big(X-a_m^*L_iY+d_iY\big)+o(1),
                                                    &&m=8,12,\\
    \Delta R_{m,i}
       &=\tfrac{16}\pi\big(X-a_m^*L_iY\big)+o(1),
                                                    &&m=10 .
 \end{split}                                                       \tag{M.8}
$$
Here $d_i$ is the prior fourth chamber ratio. These estimates are uniform for the compact previously chosen controls and scales, also as the width $\ell$ of the future passage decreases.

To justify (M.8), the proof of J2 applies on the new fixed vertex patch remaining after all previous changes, with the growth estimate for Taylor coefficients of degree $l$ in the graph amplitude of index $j\ge1$ now given by
$$
                  C\sigma^{2-l}(C'\sigma^{m-4})^j
                                      (1+|\log\sigma|)^k .
$$
This follows by the same energy inverse, with complex disk of radius $c\sigma^{4-m}$ and the scaled extraction (P.7) retaining possible logs. Subsequent normalized exterior ratios remain bounded before each new pulse. For each fixed set of earlier scales the local positivity and collar bounds of J2 or F4 apply on a smaller sector independently of $\ell$, and the fixed cell kernel estimates of B3 are unchanged. Terms of second order and higher at the new grade are $O(\sigma^{m-6}(1+|\log\sigma|)^k)=o(1)$. All lower changes through $m-4$ vanish by the same bounds. At $m-2$ only the leading test densities matter, giving the two changes just stated. At $m$ the cylinder cross pairing with those changes vanishes as in L1, and only the leading and relative-second densities matter. The remaining terms on the annulus cost $O(\sigma(1+|\log\sigma|)^k)$ and the bulk tends to zero by the energy estimate. Use (L.2)–(L.3) on each fixed sector with $c=1$ after angular separation. The scalar value of $M_2(Y)$ is $m(4-m)L_iY/(6(m-1))$. At $d_i\ne0$ the additional relative-second densities on the two chamber sides are $4m d_i$ and $-4m\tau_m d_i$ by (G.8). These cancel for the equal displacements at $m=10$ and give $-4m d_iY$ in the response multiplied by $m\pi/2$ for $m=8,12$. This proves (M.8) even before the lower controls are balanced. Renormalization by the slightly changed leading coefficients affects only the vanishing errors. The comparison involves real sectors only at this preliminary step and never replaces the incident wave.

To accommodate $T_{14}$ also add direct rotational jets of orders eleven and thirteen with a common small radial cutoff as in J3, after the annulus at $m=10$ and before the one at $m=12$. For bounded jet controls $f,g$, the effects on all ratios through degree ten tend to zero with the cutoff width. This follows from E in the $C_u^{10}$ version for extraction through degree ten, with fixed meridian sectors and the local energy estimates of J2. At frozen normalized input data the direct changes of the two static rows at fourteen are
$$
                             -\tfrac5{39}L_i f+2g
$$
by (K.3) with $l=10$. This matrix is invertible. On the actual static shaped exteriors one must include their change of the lower data as well, which is $o(1)$ by the preceding cutoff estimate. At $b=0$ the tenth exterior free value does not enter by (K.2).

We make precise the joint selection in the enlarged product of parameter balls. Preserve the divided fourth rows of B and the sixth comparison of J3. For grades eight and twelve use the centered comparison rows
$$
                         D_{m,i}+\tfrac8\pi\,d_iY_m
$$
with $d_i$ evaluated on the final shape, $Y_m$ the parameter at that grade. This operation eliminates the bounded $d_iY_m$ contamination of (M.8) and does not change the requested simultaneous zeros. Include the two comparison differences at grade ten and the two static test values at fourteen. At this point all comparisons are made on the static exterior and the centered kernels of the unopened cell. Use the following order of choices.

* First fix the control balls and scales through J3 except for $\ell,b,\eta$, retaining strict margins in the Brouwer self-map conditions there, with enough margin for further small errors. The static tenth test is identically zero in these two sectors by J1 and the seventh and ninth jets.
* For each of grades eight and ten in order, use the respective matrix in (M.8) after the fourth-row elimination. It is invertible since $a_m^*\ne0$ and $L_0\ne L_1$ in the scalar notation of this section. All earlier parameters lie in compact sets and the new unperturbed comparison rows are uniformly bounded. Thus choose a large ball for the new pair to contain the negatives of the inverse matrix times those unperturbed values plus a fixed bounded error, strictly inside. Then choose the new scale so small that (M.8) gives that margin and the previous rows keep their self-map margins. At grade eight the change of both sixth ratios is the same up to $o(1)$, so their difference remains within its margin.
* Use the direct pair for fourteen by the same ball and small-width choice. Now choose the last pair and annular scale at twelve. The grade-ten difference is unchanged up to $o(1)$, and the static test at fourteen changes by $o(1)$ because it is independent of the tenth free value. The lower margins persist. With only finitely many choices the allotted errors may always be taken less than half of the currently remaining margins at each choice.

All unperturbed bounds invoked in these choices are uniform before fixing $\ell$ by the argument after (M.8), using successively smaller unchanged sectors. The graph sectors preserve ordering because each change has arbitrarily small first derivative and vanishes at the vertex. Finally fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and then $\eta>0$ as in J3. Replace the centered kernel ratios in the equations by the **actual** normalized chamber coefficients on the corrected rotational triplet. Use the static isolated exterior on the limiting shape for the exterior comparison terms at this selection step only. All self-map conditions still hold. For the chamber replacement use the positive weighted averages of B4 at all the finitely many orders. This representation for the linear coefficient functionals at finite grades includes the cases with lower logs by the fixed convention of K1 and the local estimates of E. For the passage from $b=0$ to small positive $b$ in the centered kernels use continuity as in B3. Compactness holds with all extra scales now fixed. There is no estimate here dividing a small field by a lower bound at the exit of the narrow passage.

Subtract from each parameter pair its residual multiplied by the corresponding inverse matrix, using the original B4 map for the divided fourth pair. The product of the closed balls maps into itself by construction. Brouwer gives a simultaneous zero. Thus all three actual chamber coefficients at grades four, eight and twelve vanish, and both actual chamber coefficients at grades six and ten equal the corresponding normalized static exterior ratios. The normalized static test at fourteen vanishes for both angular orders. The normalized leading coefficient of the chamber is as in (B.1).

The physical exterior comparison of J1 applies without change through all these fixed finite orders. Indeed the same two-term local energy expansion, with the graph varying by $O(b^2)$, gives the expansion of each linear extracted coefficient by E and K1. The normalized errors are $O(b)$ after applying $T_b$, first on the disconnected rotational reference and then on the connected base by the convergence in F3. The formal test rows use only finite differential polynomials and the graph jets are those of the chosen limiting shape up to $O(b^2)$. Therefore the starting error $\|\mathcal F_{12}\|$ is $O(b)$ in every required fixed angular norm. The static values of $e_Q$ and the static comparison data for (M.1) lie in bounded sets as required. All constants are chosen before the final small $b,\eta$ by the compact-family argument of J3.

## M3. The actual grade-twelve limit

**Theorem M.** On one finite legal geometry satisfying the physical and full spectral properties of W1, with the same five-jet and $h_6=0$, one can achieve
$$
                             \mathcal F_{12}=0
                            \quad\text{on }S^1 .                  \tag{M.9}
$$
Thus both conormals of that physical chamber frame and of the true exterior agree through order twelve, and the exterior test rows through fourteen vanish.

Indeed use the single iteration of J8, now on all rows through grade twelve, starting with M2. All moment and direct-jet profiles can be replaced by K2. For the grade-six and lower solves the K3 expressions are exactly those in J4–J8. The extra zero moments against powers of logs cause no change in the principal answers there. In particular the direct jets of J8 are higher than six and their effects on the earlier free responses are zero in K3, since there is no finite part or cylinder term for them at those grades. The required near-reference hypotheses for all the new scalar matrices hold by M1–M2 and L3. The altered constants $E_0,E_1$ in J7 are still uniformly bounded, as required there. The full principal solve uses L6 with the substitution of M1 at grade ten. This solve is uniform for small $b,\eta$.

We give the recurrence explicitly so the estimates can also be used at later fixed grades. At bandwidth $N$ truncate the current actual data and residuals separately. Solve the principal system with right side minus the truncated residual, and truncate the solved controls at $M=\lceil N(\log N)^2\rceil$. Use all K2 profiles at $\delta=N^{-D_0}$ and the basis increment from the solved system. On the new graph retune the four end parameters by the actual map in F5. Let $N'=\lceil N(\log N)^4\rceil$ and let $E_*$ denote the sum of the supremum norms of the current true discrepancies. The cost in each fixed norm is at most $C N^L E_*$ with a finite exponent depending on that norm. The angular costs before radial implementation are bounded by fixed powers independent of $D_0$ by L6. The additional radial log powers of K2 enter only the costs and K3 errors, not the principal solve.

For $|l|\le N'$ the sum of errors from (K.5) is at most $C N^{-4}E_*$ by choosing $D_0$ large enough, since $N'\le N^2$. Replacement (L.1) costs at most $C N^{L'}E_*^2$ after truncating the data, as each discrepancy and its fixed derivatives have truncated norms bounded by powers of $N$ times $E_*$. All other substitutions by truncations have tails $C\exp[-c(\log N)^2]$ by L6, F6 and the proof of (W.6)–(W.7). The true nonlinear Taylor error is bounded in $C^2$ by $C N^{2L}E_*^2$ by F5 and K4, increasing $L$ if necessary. For $|l|>N'$ the new tail uses F6 on the true new fields at graph bandwidth $M$. We obtain (J.19) for this $E_*$ after enlarging $L$. The uniform constants allow the threshold choice of W3 **before** the final $b,\eta$ of M2. The same induction gives superpolynomial decay and summable costs in every fixed norm. The frame, graph and physical states converge with all the properties of W. Applying (K.1) and differentiating in the common physical normal gives the assertion on the pressure orders. This proves M.

We also record the following version of the iteration. Suppose $b,\eta$ and the finite final grade $n\ge12$ are now fixed. Assume a starting graph of angular bandwidth $M_{\rm in}$ and starting index $N_{\rm in}$ with
$$
       N_{\rm in}/\max(2,M_{\rm in})\ \ge c_0(\log N_{\rm in})^2 .
$$
Assume membership in the small low-norm neighborhood of K4, the low data in the fixed J, M1 and L3 pivot neighborhoods required through grade $n$, and bounds by a fixed power of $N_{\rm in}$ in all other finite working norms. Assume strict uniform room for the low and pivot conditions. All these assumptions may be made for a sequence $N_{\rm in}\to\infty$. If the initial $\|\mathcal F_n\|_\infty$ is smaller than every fixed power of $N_{\rm in}^{-1}$ along this sequence, the same iteration for large indices gives exact $\mathcal F_n=0$, with changes tending to zero in any prescribed finite norm.

To verify the last assertion, choose the finite working norm to contain the required extractions and the quantities controlling the pivot neighborhoods, and if desired any additional prescribed finite norm. K4 supplies polynomial bounds at the starting graph and on a working-norm ball of a fixed inverse-polynomial radius about it. For the pivot neighborhoods this follows by continuity with a polynomial derivative bound for the required finite data. The initial strip tails and the rotated high bounds have only polynomial prefactors by K4, absorbed in (W.6). L6 gives polynomial angular control costs, and the constants in (K.5) now cost fixed powers of $N_{\rm in}\le N$. Choose $D_0$ large enough for the support restriction in K4 as well as the $N^{-4}$ error. The same proof gives (J.19) with fixed larger exponents, all polynomial factors absorbed. Take the induction exponent as large as needed to fit the inverse-polynomial radius, using the assumed initial smallness. All updates remain in this ball. The resulting smooth change costs less than any prescribed fixed inverse power of $N_{\rm in}$ in the selected working norm, if the initial threshold is made correspondingly strict. This finite-grade version will be used after an intermediate angular correction to reach its initial smallness requirement.


# All seam orders for the same actual exterior and actual chamber modes

## N1. The conclusion and the need for two scales

**Theorem N.** There are finite smooth legal one-seam mirror pairs in the model problem with $JA=A$, no hidden common fluid, both individual exteriors connected, positive asymmetric volume, and all the following properties on the **same pair**.

* The chamber is connected, with $\lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5$. The even part under $J$ at one is two-dimensional.
* The exterior problem uses precisely the unit pure incident wave $e^{iz}$. Its two real pressure components have nonparallel leading directions on the circle, and its full corner expansion is log-free.
* There is a fixed real basis of that even chamber eigenspace whose two conormals agree with the two true exterior pressures **to every order along the entire circle**. In physical coordinates with $s$ distance to the seam on $\Sigma$ and $g=(\Re q,\Im q)$ in the direction from $Q$ into $E$, the difference
$$
                  \partial_{\nu_Q}(v_1^*,v_2^*)|_\Sigma-g
$$
is smooth up to the seam and vanishes there with all derivatives. In particular all equations $\mathcal F_n=0$ of K1 hold, with the same physical fields used in them.

This is a smooth seam result. It does **not** assert that the full conormal difference vanishes in the open face, or give $\Phi=0$. In particular the proof uses smooth cutoffs on both arms, and does not infer analyticity at the edge or on the entire positive arm. No assertion of far-field equality is part of the theorem.

We prove an extension step for each fixed even $m\ge14$. Start with the finite solution through $m-2$, using Theorem M first. From now on $b,\eta>0$ and the base in F5 are fixed. The angles and data in the earlier scalar tests lie strictly within their invertibility neighborhoods. At each further grade the new tests in L3 can be chosen at the current smooth data. We may choose new finite neighborhoods and constants at each fixed step. The aim is an exact solution through $m$ by a change arbitrarily small in $C^{m-7}$ of the graph and in any prescribed finite angular norms of the already needed low coefficients $c_E,c_Q,d,e_E,e_Q$ and the degree-eight field data. We require only changes of the existing low jets to be small. Higher new jet controls need not be small in higher norms.

There is a scale issue here. A high-grade pulse with moment $m-5$ has size of order $\epsilon^{m-6}$ at radius $\epsilon$, small enough for the low norms. Its high derivatives can be large powers of $\epsilon^{-1}$. Merely obtaining a small residual of order $\epsilon^{1/3}$ after such a pulse is insufficient to invoke the final paragraph of M3 on that graph. We first work with the background and the amplitudes of this pulse as **separate** variables. On a range of angular bandwidths the derivative at fixed background and pulse variables has a uniform limiting description. This produces a superpolynomially small residual at a bandwidth that is a positive power of $\epsilon^{-1}$. Only then do we use the finite physical iteration on the full altered graph.

## N2. The high pulse as a family of actual solutions

Write $B_0$ for the initial background, meaning the graph perturbation relative to F together with the chosen frame matrix. We use $\mathfrak b$ for a nearby background with these same kinds of variables. Evaluation of a background always includes the actual physical retuning by F5. Use a list $V$ of independent controls at grade $m$ only, as follows.

* For $m=0\bmod4$ take $D,Y,X$ in (L.9) and independent two jet labels at $m-1,m+1$. In this definition do not impose (L.7) or solve for compensating jets yet.
* For $m=2\bmod4$ take $D,V_{\rm a},Y,X$ in (L.12), with $V_{\rm a}$ denoting the entry called $V$ there, and independent jet labels at $m+1,m+3$.

Let $\mathcal V(V)$ denote the resulting moment and jet list with zero basis velocity. Put $P_\epsilon(V)=\mathcal P_\epsilon\mathcal V(V)$ using K2 at grade $m$. Use the following two maps into the complete finite list of rows:
$$
 \begin{split}
      \mathcal G_\epsilon(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b+P_\epsilon(V)),\\
      \mathcal G_0(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b)+\mathcal B_m(\mathfrak b)V,\qquad
       \mathcal B_m(\mathfrak b)V
                 =\mathcal A_m(\mathfrak b;\mathcal V(V)).
 \end{split}                                                       \tag{N.1}
$$
Here addition of a graph leaves the basis matrix fixed and uses the newly retuned geometry for all fields. The K3 expression in the second line uses the actual background data **before** (L.1).

We record two features of $\mathcal B_m$.

1. Its only rows that can change are those at grade $m$ and, if $m=0\bmod4$, those at grade $m-2$. To see this before (L.1), at $m-4$ there is at most a relative-first term and, in (L.9), a common leading displacement on the two sides of an antisymmetric chamber harmonic. Both give zero. Lower grades have no moment. In (L.12) at $m-2$ the common leading displacement cancels, the relative-first term vanishes, and the relative third product has equal signs on the two sides for this chamber order. Indeed the degree-five regular field is independent of $d$, just as in J4. That product cancels for $U_{m-5}$. There are no lower jet changes. In particular the exterior test at $m$ if present has unchanged inputs through $m-4$. For (L.9) the individual $y_{m-2}$ changes are retained without imposing that they agree.
2. This restricted expression depends on the background through field data of degrees at most seven and the fixed graph jets through six. Indeed only the first five relative orders of face products can be used in K3. The highest possible lower response in the inner pairing comes from $y_{m-2}$, and the only affected direct inner jet can be of order $m-1$, handled in L1. In the affected trace equations the last free coefficient enters with constant factor (K.2) and the new direct jets by (K.3). Thus differentiating $\mathcal B_m$ requires only the **individual** low responses through degree six, including the actual basis variation, since degree seven has no new free amplitude. The other inputs just listed are fixed. This dependence is by finite differential polynomials with fixed coefficients.

At $B_0$ the lower rows vanish exactly. Use L4 or L5 to choose smooth controls $V_0$ so
$$
                            \mathcal G_0(B_0,V_0)=0 .              \tag{N.2}
$$
No smallness of the size of the new row is needed. In the divisible-by-four case impose (L.7) and use the compensating direct jets, since the earlier exterior equation must be preserved. In the other case use a nonzero response from (L.14), permissible now that $b>0$ is fixed. The exact scalar equations use the full angular data, without Fourier truncation in (N.2).

## N3. Uniform estimates in the background and pulse variables

Choose any fixed finite angular output norm $C^j$, including at least two derivatives. Take a high enough finite $C^K$ background norm and angular $C^K$ pulse norm. On a fixed real ball about $(B_0,V_0)$ in those norms one has
$$
       \|\mathcal G_\epsilon-\mathcal G_0\|_{C^j}
                                      \le C\epsilon^{1/3}.         \tag{N.3}
$$
On a slightly smaller ball the first and second derivatives of the difference have bounds $C\epsilon^{1/6}$ in the induced operator norms. We prove these assertions, also justifying their use for additional fixed low-order field outputs.

The movements have size $O(\epsilon^{m-6}(1+|\log\epsilon|)^C)$ and first derivative size $O(\epsilon^{m-7}(1+|\log\epsilon|)^C)$ by K2. These estimates persist under fixed angular derivatives if controlled in the input norms. Use a complex parameter $z$ multiplying the graph motion, with
$$
             |z|\le c\epsilon^{7-m}(1+|\log\epsilon|)^{-C}
                                                                    \tag{N.4}
$$
for small $c$, increasing the fixed log exponent sufficiently. The pullback in the local sector can use the exact quadrant graph substitution for $r<c_1\epsilon$, cut off transversely inside $r<C_1\epsilon$ with graph displacement realized on the full support on each face. For example use the two separate graph displacements of the flattened coordinates, each multiplied by a cutoff of the other coordinate divided by $\epsilon$, equal to one on the required inner interval. The changes in the metric are small in the form norm on (N.4), and the scaled derivatives in the coordinates divided by $\epsilon$ are uniformly bounded to any prescribed finite orders within the chosen input bounds. Real parameters there represent the actual varied graph.

On this disk the central material field changes have energy norm $O(\epsilon^2)$ on a fixed collar, with the same bound after the fixed angular differentiations needed for extraction. To see the initial energy estimate use the actual F5 inverses. The changed local form is supported in $r<C_1'\epsilon$; each original field or original test-normalized mode has energy norm $O(\epsilon^2)$ there by its degree-two start. Applying the physical inverse to the changed form on these fields first gives an $O(\epsilon^2)$ change with the end parameters fixed. In the bordered equations this bounds the change of their finite matrix too. The uniformly invertible end correction therefore changes by $O(\epsilon^2)$ by the implicit map, and the energy estimate persists after that correction. More explicitly use the contraction in the end variables at the background, since the central form norm on (N.4) is small and the inverse and its derivatives are bounded in that norm. This argument allows constants depending on the fixed $b,\eta$ and the frame normalization. Angular difference quotients as in P2 now yield the same energy order on nested collars: angular derivatives of the coefficients stay bounded, and the differentiated forcing from the annulus on the original fields costs $O(\epsilon^2)$ as well. The moving material fields vanish on the flattened walls. Including the original fields, the total material energy on the inner tube is $O(\epsilon^2)$.

Scale this tube by $1/\epsilon$. The rescaled graphs are uniformly bounded in all the prescribed finite norms on (N.4), including at zero where the high jet changes are supported. The estimate of (P.7) applies to the total pulled-back field on the smaller tube by the supplied angular energies, rescaled wall charts and zero-trace Poincaré inequality. As in K4 only upper bounds of the scaled angular coefficients are needed. Therefore every individual free coefficient of degree $l\le m$ on (N.4) is bounded in the chosen angular norms by
$$
                         C\epsilon^{2-l}(1+|\log\epsilon|)^C .
$$
Here and below choose auxiliary angular norms as high as required by the trace polynomials in addition to the displayed output norm. Cauchy's formula in $z$ gives a bound for the part of order at least two at $z=1$ of
$$
                 C\epsilon^{2m-12-l}(1+|\log\epsilon|)^C
                         \le C\epsilon^{m-12}(1+|\log\epsilon|)^C .
$$
For $m\ge14$ this tends to zero with a strictly higher power than needed. At first order use (K.7), valid here by the restricted moment and jet indices. This proves the individual limiting affine formulas for the free coefficients with errors $O(\epsilon^{1/3})$. The jet labels are exactly the implemented ones by K2. When passing to $\mathcal F_m$ there is no product of two nonzero limiting changes. Indeed by N2 only $y_{m-2}$ and $y_m$ could have changed, and in the case $m=2\bmod4$ the former does not change. The one affected exterior row in each case uses just its last exterior amplitude changed, and the two high jets enter by (K.3) with unchanged leading coefficient. This proves (N.3). The same argument gives $O(\epsilon^{1/3})$ changes of the individual low coefficients through degree eight with any required fixed angular derivatives, since the corresponding principal changes vanish.

To pass to derivatives in both variables, on a fixed complex input ball in the chosen finite norms both maps have norm at most $C\epsilon^{-Q}$ in the angular output norm for some fixed finite $Q$. In fact the profiles at $z=1$ stay small in $C^2$, the F5 inverses are analytic there, and their requisite high norms grow by at most fixed powers of $\epsilon^{-1}$, so K4 applies. One can also use (N.4) and the inner scaling argument with complex nearby backgrounds. We give the interpolation detail to avoid differentiating a real finite-part limit. For a real unit direction in the two input spaces restrict the difference to a line on the smaller ball and Taylor expand through fixed order $L$ on that line, with complex Cauchy bound $C_L\epsilon^{-Q}$ for the remainder constant. Evaluate at $L+1$ fixed distinct multiples of $\epsilon^{1/12}$ and interpolate the polynomial. Take $L$ so large that $(L+1)/12-Q\ge1/3$. By (N.3) each coefficient of the polynomial in the rescaled line variable is $O(\epsilon^{1/3})$. Thus the first and second directional derivatives in the original variable cost at most $C\epsilon^{1/6}$. Polarization gives the full second derivative bound. This also gives uniform quadratic Taylor estimates for $\mathcal G_\epsilon$ on a fixed smaller ball. All derivative statements refer to the real variables for the physical problems.

For finite angular bandwidth $M$ in the two inputs the true output has the strip of F6 with bound $C\epsilon^{-Q'}$ for some fixed $Q'$. The graph is the sum of the background and the high pulse with the same bandwidth bound, and is uniformly small in the requisite low norm relative to the F5 reference. Its higher fixed norms are polynomial in $\epsilon^{-1}$, so the last assertion of K4 applies. The corresponding background-only data have common strip bounds independent of $\epsilon$ in the fixed finite norms used in the next solve. This follows from boundedness of the background in its high working norm.

## N4. The intermediate angular iteration

We now construct trigonometric backgrounds and pulse amplitudes with residual smaller than every fixed power at the required transition. Use the W3 scales $N,M,N'$ as in M3. Choose the starting index $N_0$ large and put
$$
                \epsilon=N_0^{-A},\qquad
                N_{\rm stop}=\epsilon^{-\sigma},
                                                                    \tag{N.5}
$$
with fixed $\sigma>0$ small and fixed $A$ large chosen in that order below. The intermediate iteration uses indices $N<N_{\rm stop}$ and the actual functional $\mathcal G_\epsilon$. The fixed high working norms of N3 are chosen large enough for all the finite formulas, strip bounds and the low pivot neighborhoods. Start by trigonometric truncation of the graph perturbation in $B_0$ and the controls $V_0$ at bandwidth $\lfloor\sqrt{N_0}\rfloor$. The whole graph perturbation is taken relative to the rotational F reference, so this preserves the six fixed graph jets. The graph and controls are smooth, hence the truncation errors in each fixed norm are less than any prescribed power of $N_0^{-1}$ for large $N_0$. By (N.2)–(N.3) the initial true error in supremum norm satisfies
$$
                   E_0\le C\epsilon^{1/3}+O_p(N_0^{-p})
                         \quad\text{for every fixed }p .          \tag{N.6}
$$

Here is the principal correction at a current background $\mathfrak b$ and pulse list $V$. Write $E_*$ for the sum of supremum norms of the actual residuals $\mathcal G_\epsilon$. Use Fourier truncation at $N$ of these residuals and of the current **background** finite data. The current pulse amplitudes themselves have bandwidth no larger than the previous $M$. Seek an increment to the background using all controls through grade $m-2$ and the corresponding basis increment, and an independent pulse-list increment $\Delta V$. Differentiate the second line of (N.1):
$$
        D\mathcal F_m(\mathfrak b)\Delta\mathfrak b
         +[D\mathcal B_m(\mathfrak b)\Delta\mathfrak b]V
         +\mathcal B_m(\mathfrak b)\Delta V .                      \tag{N.7}
$$
Use K3 in the first two terms for the background directions. In particular compute the **individual** responses through degree six to obtain the second term by the low-data dependence in N2. For these background directions use profiles at scale $\delta=N^{-D_0}$ with all K2 moment and log conditions imposed through $m$, putting any extra moment labels equal to zero. This allows K3 also at the new grade. The realization at scale $\epsilon$ is used only for the last term and the preexisting $V$ in (N.1). As in L1 use (L.1) in the coefficients of (N.7).

The following order gives a principal correction for minus the truncated residual.

1. Through grade ten solve for the background direction by the preceding finite solves. The second and third terms of (N.7) have no components here by N2, since $m\ge14$. All controls added later at grades $12,\ldots,m-2$ leave the individual variations through degree six unchanged: their minimal moment index is at least seven, their jets are higher and their basis increment is zero. Thus the low responses for the second term have been determined at this point.
2. Compute that second term for all remaining rows and subtract it from the target. Solve through grade $m-2$ by the earlier controls. The new pulse increment is to be chosen in the subspace preserving these lower responses, by L4 or L5.
3. Compute the remaining background contribution to the new grade using the full K3 prescriptions. Solve for $\Delta V$ by L4 or L5 for the remaining target. For $m=0\bmod4$ impose (L.7) and choose the two compensating jets **in this same increment**, even when the current list $V$ no longer satisfies the previous compatibility identities. This last term of (N.7) has the principal effect just proved in L4 or L5.

For the product in the middle term of (N.7) the current $V$ is bounded in the fixed high angular norm. When using (L.1) one substitutes the matched coefficients **after differentiation** of the actual expression, so no derivative of an independent discrepancy is discarded by that substitution. Thus the only replacement error is bounded by finite derivatives of $c_E-c_Q,d_Q$ for the background times the direction size and fixed coefficient bounds. The corresponding low rows of $\mathcal G_0$ are exactly those of the background. By (N.3) these low discrepancies have real supremum bounds $E_*+C\epsilon^{1/3}$, so their truncated derivatives cost at most a fixed power of $N$ times this quantity.

The corresponding solved angular amplitudes and pulse increments have norms bounded by $C N^{L_1}E_*$ on a strip of width $a_1/N$ by L6, since the extra differentiated low expression is a finite fixed calculation with the same input bounds. All this uses only bounded background data and the pulse amplitudes, so the exponent is independent of $A,\sigma,D_0$. Truncate the **solved** amplitudes at $M$. Update the background and the pulse list, and evaluate the true functional (N.1) on these new variables with the exact F5 retuning. This last operation uses the summed physical graph, not separate retunings for the two variations. The cost in the two working norms is at most $C N^L E_*$ for fixed $L$ after fixing $D_0$. This cost is independent of the negative powers of $\epsilon$ associated with high derivatives of the physical pulse because its unknown here is precisely the amplitude list.

There are fixed positive constants such that the next residual satisfies
$$
   E_{\rm new}\le C\left[
         e^{-c(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2
                                      +\epsilon^{1/6}N^{L'}E_*\right].
                                                                    \tag{N.8}
$$
For verification, the weak errors on the background in (N.7) are bounded as in K3, including finite adjoint derivatives on testing the second term. Choose $D_0$ before $L,L'$ sufficiently large that their sum through $N'$ costs at most $C N^{-4}E_*$. Effects of (L.1) just estimated enter the last two terms of (N.8). Substitution of the derivative of $\mathcal G_0$ for the true derivative of $\mathcal G_\epsilon$ costs at most $C\epsilon^{1/6}N^L E_*$ in $C^2$ by N3. The quadratic Taylor bound in these same variables also follows from N3. The tail errors are as in M3 by L6, including the initial truncations of the right sides for the principal solve. The current and newly evaluated true residuals have strip tails with prefactors bounded by $C\epsilon^{-Q'}$ by N3. These factors are at most $C N^{A Q'}$ and for each fixed $A$ are absorbed in $e^{-c(\log N)^2}$ for all sufficiently large $N_0$. The exponents $L,L'$ in the other terms are independent of $A$ and $\sigma$. This proves (N.8).

Choose $\sigma$ so small that $\sigma(L'+4)<1/6$. Then throughout the iterations at $N<N_{\rm stop}$ the last term inside the brackets of (N.8) is at most $N^{-4}E_*$. As in W3 choose the induction threshold $E_*\le N^{-P}$ with a fixed $P>2L+6$. Choose $A$ so large that $A\sigma>1$ and $A/3>P$. Then (N.6) puts the initial point under the threshold for large $N_0$, and (N.8) preserves it. The background and control updates in the two working norms are summably small and stay in the fixed N3 ball. Their total tends to zero as $N_0\to\infty$.

Stop at the first resulting index $N_*\ge N_{\rm stop}$. For every fixed $p$ the residual there is at most $N_*^{-p}$ for large enough $N_0$. Indeed the number of iteration steps tends to infinity: for any fixed number of steps the current $N$ has logarithm $(1+o(1))\log N_0$, whereas the stopping index needs logarithm at least $A\sigma\log N_0$. For a fixed $p\ge P$, one step of (N.8) under $E_*\le N^{-p}$ gives $E_{\rm new}\le(N')^{-p-1}$ for sufficiently large $N_0$ depending on $p$. Apply this finitely many times and then retain any desired strict power to the stopping index. This argument uses a family with $N_0$ increasing for the **single fixed grade**, and no uniform bound in grade is assumed.

## N5. Final correction at a fixed grade and passage to all grades

Now use the full physical graph at the stopping index, leaving the representation by separate variables. Its angular bandwidth is at most the preceding $M$, hence $N_*/\max(2,M)$ is at least a fixed positive multiple of $(\log N_*)^2$. All required finite graph norms are bounded by powers of $N_*$: the pulse radius satisfies $\epsilon^{-1}\le N_*^{1/\sigma}$, and all radial profile derivatives have polynomial costs by K2. For this statement it suffices to prescribe in advance every finite norm needed in the last paragraph of M3. Include its radial order among the norms of the background in N3 and the corresponding angular order in the control norm. In doing so there is no requirement that the powers in these polynomial bounds be independent of $\sigma$. The list of derivatives in the finite formulas is independent of the radial support scales. Only the exponent used to choose the smaller support in the final iteration depends on the resulting bound. Thus the choices of finite input orders precede $L,L',\sigma$ in N4.

The graph stays in the small $C^2$ neighborhood. In fact its difference from $B_0$ in the graph norm $C^{m-7}$ and the frame norm tends to zero. For the background this follows from N4 and the initial truncation, and for the pulse the costs in $C^{m-7}$ are $O(\epsilon(1+|\log\epsilon|)^C)$ by K2. Low field data through degree eight remain arbitrarily close in any prescribed finite angular norms by N3, taking the input norm sufficiently high at the start. The seventh and ninth graph coefficients are unchanged by the high pulse itself and the background changes have arbitrarily small cost in their required finite norms. Thus all low-data pivot conditions of J, M1 and L3 hold with uniform strict room. The new pivot conditions of L3 can be enforced by this same closeness of $c$, since they were selected at the smooth input $B_0$. The actual residual through grade $m$ on this graph is precisely the one estimated in N4, smaller than every fixed inverse power of $N_*$. The last paragraph of M3 therefore applies. It gives an exact smooth solution through grade $m$ with the additional change as small as desired in each required finite graph norm. The same holds for the low field data by the polynomial derivative estimates of K4, choosing the correction smaller than the requisite fixed inverse powers of $N_*$. This proves the extension step.

Start with M and repeat that step for even $m=14,16,\ldots$. At each step choose the changes summably small in $C^{m-7}$ and in frame norm, and summably small in the fixed low angular norms needed for J and M1. Retain the finitely many existing L3 tests in their open invertibility neighborhoods at each step, for example by geometric allocations of the remaining tolerance at the time each is first selected. The extension step allows any such finite list of tolerances. The graph changes involving new direct jets are always on the single signed variable of the $A$-wall and the first six jets are fixed. The resulting graph converges in $C^\infty$, with a small total low-norm displacement. The frame matrices remain invertible and converge, and the actual end parameters converge by continuity in F5. The physical connectivity, strict volume and smoothness properties of W persist by the same low-norm bounds on the prescribed supports. The full spectrum at one and its two even directions are preserved by the actual retuning. The background wave and the normalization $T_b$ used to compare the actual solutions have been fixed throughout.

For each fixed grade the physical field coefficients converge on this smooth sequence by F5 and E and each equation is zero from some stage onward. Hence all equations hold in the same limit. Applying K1 at each degree gives (K.1) to all orders. The full E estimates with differentiated remainders, and their separate-quadrant version in F1, now give ordinary smooth jets of the actual fields and equality of the two conormal jets as stated in N1. The leading real directions remain nonparallel by W and the small total change in $c$. No simultaneous limit in the scale $b$ or the tube radius is used. This proves Theorem N.

## N6. Remaining physical issue

The estimates solve each finite truncation and give an actual smooth limit with all Taylor coefficients matched. They give no uniform growth bound in the radial truncation order for the remainders that would force a smooth function flat at the seam to vanish on an open face patch. In particular the graph constructions use compactly supported profiles, and assigning high jets by progressively thinner motions may have large high-derivative costs. The literal equality
$$
                        \partial_{\nu_Q}(v_1^*,v_2^*)=g
                           \quad\text{on the open face }\Sigma
$$
does not follow. The construction neither proves a zero of the Robin loss nor removes the need to test the whole open face. A separate obstruction on any part of that face is compatible with every conclusion of this theorem.


### Accompanying order-fourteen exact code

```python
"""Static trace derivative at order fourteen with respect to central order six.
Rational arithmetic. J1 notation, t,x in scaled units, y=u/sqrt(2).
Use input exp(i*n*theta), so the angular coefficient is lambda=1/4-n^2.
We use polynomial coefficients in lambda and subtract trace by the even harmonic.
"""
from fractions import Fraction as F
from math import comb

N = 14
H = {3:F(1,2),4:F(-1,48),7:F(119,2880),9:F(127,69120)}
def monomial(m,j,l):
    # [y^l] (y+H)^(m-j) (y-H)^j, since t=y+H, x=y-H
    W={0:F(1)}
    for i in range(m):
        Z={}
        for r,v in W.items():
            Z[r+1]=Z.get(r+1,0)+v
            for k,a in H.items():
                if r+k<=l:Z[r+k]=Z.get(r+k,0)+v*a*(-1 if i<j else 1)
        W=Z
    return W.get(l,0)

def trace(base,end):
    # coeff[m,j,p] = [t^(m-j) x^j lambda^p] W
    coeff={}
    def val(m,j,p): return coeff.get((m,j,p),0)
    for m in range(base,end+1):
        for p in range(N+1):
            for j in range(2,m+1,2):
                s=(m-j+2)*(m-j+1)*val(m,j-2,p)
                for q in range(m-j+1):
                    s+=(-1)**q*(q+1)*val(m-2-q,j-2,p-1)
                if s: coeff[m,j,p]=F(-s,j*(j-1))
        T=[F(0)]*(N+1)
        for (a,j,p),v in coeff.items(): T[p]+=v*monomial(a,j,m)
        if m==end:return T
        w=sum(comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2))
        if not w: assert not any(T), (base,m,T)
        for p in range(N+1):
            c=-T[p]/w if w else F(int((m,p)==(base,0)))
            if c:
                for j in range(0,m+1,2):
                    coeff[m,j,p]=val(m,j,p)+c*comb(m,j)*(-1)**(j//2)

def symbolic(base,end):
    # convert lambda -> X + 1/4, X=partial_theta^2
    p=trace(base,end)
    return [sum(p[j]*comb(j,k)*F(1,4)**(j-k)
                   for j in range(k,N+1)) for k in range(N+1)]

if __name__=="__main__":
    a=symbolic(2,10)
    b=symbolic(6,14)
    assert a == [F(0),F(1,405),F(1,405)]+[F(0)]*(N-2)
    assert b == [F(64,9009),F(244,45045),F(-4,1287)]+[F(0)]*(N-2)
    print("32*T10, center 2:", *a[:3])
    print("128*T14, center 6:", *b[:3])

```


### Supplementary analytic chart and pulse estimates

## S2. Analytic reference wall and global deformation chart

Start with the positive open arm of the examples in O or its non-$J$ variant. Work with the full $A$-wall, whose two arms lie in $x>0$ and $x<0$ and meet $x=0$ just on the circle. The sixth coefficient can be a nonconstant trigonometric polynomial as after the $\cos\theta$ adjustment to the central rotational collar in O6. One can always arrange this by arbitrarily small preliminary smooth changes in any required finite norm and with the required parity, since the pressure inequalities and the spectral correction neighborhood are open. To break $J$ one can impose a strict asymmetry on a patch, also an open condition. The exposed positive arm is connected, as for the one-seam examples of O. Indeed deleting one separating circle from a connected closed surface gives two connected sides.

We first approximate by a real analytic reference surface $\mathcal S$ having the same edge jets through degree six. In a tube at the circle write $\rho=R(x,\theta)$. The coefficients in $x$ of $R^2$ through order five are constant and its coefficient of order six is a trigonometric polynomial. This follows by the invertible change from $u$ to $x=(u-H)/\sqrt2$ and $\rho=b+(u+H)/\sqrt2$. Write $Y=(y,z)$ and $n(\theta)=(\sin\theta,\cos\theta)$. Let $P_5^*(x)$ be the polynomial through degree five of $R^2$ and take a real polynomial $P_6^*(Y)$ whose values at $Y=b n(\theta)$ give the sixth coefficient. Near the wall consider
$$
 F_0=\rho^2-P_5^*(x)-x^6P_6^*(Y),\qquad F=F_0-x^7 B(X).
$$
One can choose $F$ to be a smooth defining function with correct sign, increasing toward the fluid. Indeed near the circle put
$$
 B(X)=\big(R^2-P_5^*(x)-x^6 P_6^*(R n(\theta))\big)/x^7 .
$$
The quotient is smooth and $\partial_\rho F>0$ there. Away from the circle extend $F$ smoothly as a defining function using a partition of unity with consistently oriented defining functions. The corresponding quotient $B$ is smooth since the rest of the wall stays off $x=0$ outside a smaller collar. Use a compactly supported smooth extension of $B$ from a smaller tubular neighborhood. In the $J$-even case perform this construction on the positive wall and a short negative collar with an even extension of its germ if needed. One may first use a smooth $J$-symmetric full reference wall before the independently chosen buried adjustments of O8. Alternatively retain the positive data and reflect-average the defining function where only the reference for the negative collar is needed. A fixed buried shape may be joined back by ordinary smooth interpolation at small displacement inside a negative collar. No symmetry of the final buried wall is needed here.

Approximate $B$ by normalized real Gaussian convolution
$$
 B_\eta(X)=(\pi\eta^2)^{-3/2}
       \int_{\mathbb R^3}\exp\big(-\textstyle\sum_i(X_i-Y_i')^2/\eta^2\big)
                       B(Y')\,dY' .
$$
This is entire and converges in every fixed finite real norm. The zeros of $F_0-x^7 B_\eta$ in a smaller tube give the desired reference surface by the implicit function theorem in normal coordinates. Only this embedded nearby copy is used. The terms through order six on it are unchanged. For an open reference arm this procedure is applied on a slightly larger surface with negative collar, and the normal comparison with the original wall gives the smooth joining just described. The seams coincide, since the defining equations on the plane near the circle are identical. Geometry, the strict pressure tests and any open spectral correction conditions persist by taking a sufficiently close approximation in a fixed finite norm, using E for the pressure tests. Subsequent global analytic motions will be made on this fixed reference arm.

A preselected cap where the initial wall admits a defining function analytic in a neighborhood disjoint from $x=0$ may be retained to high accuracy in a fixed smaller complex neighborhood. Take $F$ equal to that defining function there. Then $B$ is analytic there too. For complex $X$ close to a smaller compact cap, localize the real Gaussian integral to a box centered at $\Re X$ within that analytic neighborhood. Shift the box to imaginary part $\Im X$, one coordinate at a time. Each connecting side integral is exponentially small since the squared real side distance exceeds $|\Im X|^2$ by a fixed margin. The omitted real tail has the same bound. On the shifted box the kernel is the real Gaussian and the integral converges uniformly to $B(X)$ by continuity. A finite cover and the complex implicit function theorem give convergence of the cap graphs in fixed smaller complex charts. For a cap away from the axis of a translated spherical or slightly ellipsoidal end with center $(R_*,0,0)$, $R_*$ large, these neighborhoods may be chosen of fixed small size independently of $R_*$. Use the ordinary quadratic defining function on the cap in translated coordinates. The size of $\eta$ for a desired tolerance can depend on the whole fixed example.

### Coordinates on the reference arm

For each point with $x>0$ put
$$
 E_x=\exp(-1/\sqrt x),\qquad
 \rho_*=(y^2+z^2+E_x^2)^{1/2},\qquad
 v_*=(\rho_*-b+x)/\sqrt2,\qquad
 U_*=\tfrac12\big(v_*+\sqrt{v_*^2+E_x^2}\big).                \tag{S2}
$$
All roots are positive on real points. In particular $U_*>0$ even where the original meridian coordinate is negative, and the formulas are analytic at $Y=0$. Displace the reference point by the real scalar $P$ times the fixed vector
$$
                  \frac1{\sqrt2}(-1,Y/\rho_*).
$$
In the seam chart of $\mathcal S$, with parameter $u$ and graph $H_0(u,\theta)$, the new coordinates are exactly
$$
 u_{\rm new}=u+\ell(u,\theta)P,\qquad
 a_{\rm new}=H_0(u,\theta)+(1+\ell(u,\theta))P,\qquad
 \ell=\tfrac12(\rho/\rho_*-1).                               \tag{S3}
$$
The azimuth is unchanged in the collar. These formulas add all controls in the *same reference chart*. They do not successively reparametrize the wall.

There are fixed complex sectors as in (S1) with slightly larger margins on which $U_*=u+\text{flat}$, $\ell=\text{flat}$. More precisely both errors are bounded by $C\exp(-c_0/\sqrt{|u|})$, also after any fixed finite mixed derivatives upon decreasing $c_0$. Indeed $x=(u-H_0)/\sqrt2$ and $\rho=b+(u+H_0)/\sqrt2$ are analytic and $H_0=O(u^3)$ here. Use the branches close to the positive real values, expanding each square root around its nonzero leading term after factoring $u$ in the last one. Polynomial losses in $1/|u|$ are absorbed by the exponential bound. These estimates also hold on a fixed initial strip in $\theta$ for just the reference functions. Thus the **whole jet** of the actual wall as a graph in its physical coordinate is exactly that of $H_0+P$. The difference in graph parameters has zero jet. On the negative side of the seam use ordinary smooth extensions with these jets.

### Dependence of the physical coefficients

For the exterior pullback set $J_1=\ell P$, $J_2=H_0+(1+\ell)P$ in the collar and use
$$
               u=U+J_1(U,\theta)+J_2(A,\theta),\qquad
               a=A+J_1(A,\theta)+J_2(U,\theta) .              \tag{S4}
$$
This is the exact chart for the displaced faces, with identity derivative at the corner. On the rest of the fixed arm use smooth extensions of the vector displacements to a neighborhood and cutoffs in fixed coordinates. They can be joined to (S4) by a partition of unity on the domain since the specified boundary displacements agree on overlaps. The pullback is an analytic function of the reference displacement in the small Lipschitz neighborhood needed to invert the exterior equation. Specifically one can use fixed tubular extensions away from the seam, with undisturbed enclosing sphere, and the matrices and Jacobians in the weak equation depend analytically on the first derivatives. The unperturbed truncated exterior operator is invertible by the outgoing argument of O2. Small enough changes preserve this by its Neumann series.

The estimates for the physical $c_j$, $j\le m$, for $m\ge6$, in the proof of E hold with input $C_u^m C_\theta^{s+2m+6}$ in the collar and the additional ordinary $C^1$ bound on the rest of the arm, for output in $C^s$ on the circle. To check the slight chart change, $J_1$ has zero jets, and (S4) is identity plus $O(R^2)$ with all the derivative bounds used in (E9)–(E11). In the trace lift in the expansion proof one evaluates on $(u,a)=(U+J_1(U),J_2(U))$. Only jets through $m-1$ can contribute in orders through $m$ since the field begins in degree two. The unchanged Taylor calculation therefore applies, with the same order of the remainder and its first two scaled derivatives, also on complex parameter balls. The analytic extraction argument of E is unchanged. This avoids differentiating an inverse reparametrization of a varying merely smooth graph in a fixed finite norm.

## S3. Analytic extensions of a single prescribed jet

For positive real $s$ put
$$
        \zeta_*(s)=\exp\big(-\sqrt s\,\exp(-1/\sqrt s)\big).
$$
It continues to $|\arg s|<\pi/2+3\epsilon$ for a small fixed $\epsilon>0$ with principal roots. On closed smaller sectors
$$
 |\zeta_*(s)|\le C e^{-c_1\sqrt{|s|}},\qquad
 |\zeta_*(s)-1|\le C e^{-c_1/\sqrt{|s|}}\quad (|s|\le1).
$$
Indeed $\Re\sqrt s$ and $\Re(1/\sqrt s)$ have uniform positive lower bounds relative to their moduli there, and at infinity $\sqrt s\exp(-1/\sqrt s)=\sqrt s-1+O(|s|^{-1/2})$. The bounds persist under fixed scaled derivatives on still smaller sectors.

For an integer frequency $l$ set
$$
 T_l(X)=\big((z+i\,\operatorname{sgn}(l)y)/\rho_*\big)^{|l|},
 \quad T_0=1,\qquad
 \eta_l=\tau/(1+|l|)^B,\quad B\ge4 .
$$
Use an integer $B$ at least as large as needed in each step of C4. For a real function $v=\sum_l v_l e^{il\theta}$ define the positive-arm scalar field
$$
 \mathcal U_r^\tau v
     = U_*^r\sum_{l\in\mathbb Z}v_l T_l(X)
                            \zeta_*(U_*/\eta_l) .             \tag{S5}
$$
Take the cosine subclass when $J$-symmetry is imposed. At any fixed frequency this has exactly the seam Taylor term $u^r e^{il\theta}$, all remaining terms flat, by (S2)–(S3). On the negative collar use the ordinary smooth compact extension (C.9) with the same frequency scales and jets. There is no change to the smooth joining at the seam in the physical graph by (S3).

Here are the estimates, including the ones needed at finite angular regularity. On a sector as in (S1) the absolute value of one positive summand without $v_l$ is bounded by
$$
           C_r |u|^r \exp(-c_2\sqrt{|u|/\eta_l}) .            \tag{S6}
$$
In fact $T_l=e^{il\theta}(\rho/\rho_*)^{|l|}$ in this chart. The possible growth is at most
$\exp(|l|(c\sqrt{|u|}+C\exp(-c_0/\sqrt{|u|})))$,
absorbed by the damping factor upon decreasing the fixed sector radius and $c$. This can be done uniformly for $B\ge4$ and $0<\tau\le1$. For fixed $r$ we absorb $|U_*/u|^r$ into $C_r$. On any compact part of the open positive arm away from the seam, there are fixed complex charts with $U_*$ bounded away from zero in a small sector about the positive axis and $|T_l|\le C_0^{|l|}$. The damping there is at least $\exp(-c_3(1+|l|)^{B/2}/\sqrt\tau)$ up to the constants in the estimate. It controls this growth, also on the preselected translated cap in S2. There the fixed neighborhoods can be taken in translated coordinates since $x$ is large, $\rho$ bounded away from zero and $U_*$ large positive on the real cap. These estimates imply holomorphy and convergence on fixed smaller complex neighborhoods for each summand series. Supremum norms away from the seam tend to zero faster than any power of $\tau$ for amplitude bounded in $C^0$, with the integer $r$ and the geometry fixed.

On the real collar the $(i,q)$ mixed derivative of the summand without $v_l$ is bounded by
$$
                     C_{i,q,r}(1+|l|)^q\,\eta_l^{\,r-i}.       \tag{S7}
$$
For $u\ge\eta_l$ use Cauchy estimates with circle sizes $c'u$ in $u$ and $c'/(1+|l|)$ in $\theta$. On the latter disks, even where wider than (S1), the reference flat estimates remain valid by the fixed reference strip, and the pure Fourier factor is bounded. The damping controls the other factors as above. For $u<\eta_l$ first subtract $u^r e^{il\theta}$. The remainder on these disks is bounded by
$C_r u^r\exp(-c_4\sqrt{\eta_l/u})$.
Indeed the errors from $U_*/u$ and the power of $\rho/\rho_*$ are exponentially flat in $1/\sqrt u$ even after a polynomial factor of $1+|l|$, since here $1+|l|\le u^{-1/B}$. The remaining error uses $\zeta_*-1$. Cauchy estimates yield (S7), with the subtracted polynomial satisfying the same bound directly. Thus smooth inputs give smooth real graphs up to the seam by termwise differentiation. In the norms of C4 this proves exactly
$$
 \|\mathcal U_r^\tau v\|_{C_u^k C_\theta^{s+L}}
  \le C\tau^{r-k}\|v\|_{C^s},\qquad
         k<r,\quad B(r-k)>L+1,                               \tag{S8}
$$
with the extra $C^1$ away from the collar included for $k\ge1$. Conversely, for a previously fixed $\tau,B$ there is a finite loss independent of $s$ for every fixed $k,L$, namely input $C^{s+L+B\max(k-r,0)+2}$ suffices. These are the two extension bounds used in C4. For the complex seam norm, (S6) gives
$$
         \sup_{(S1)} |u|^{-2}|\mathcal U_r^\tau v|
                   \le C_r\tau^{r-2}\|v\|_{C^2}\qquad (r>2).
                                                                    \tag{S9}
$$
On previously fixed extensions this is continuous in $C^2$. The estimates are on the positive reference chart, before taking its physical graph parameter.

## S4. A rapidly decaying pulse in place of the compact annulus

Let $m=6,10,\ldots$. Use a real profile on $s>0$
$$
             \chi(s)=(a_0+a_2s^2)e^{-\sqrt s-1/\sqrt s}
$$
with the two moments of (P.1), integrated on $(0,\infty)$. They determine $a_0,a_2$ because the moment matrix is the positive definite Gram matrix of $1,s^2$ for the weight $s^{-m}e^{-\sqrt s-1/\sqrt s}$. The profile is holomorphic in the same sectors as $\zeta_*$ with rapid decay at both ends, including after fixed scaled differentiations.

For a real trigonometric polynomial $D(\theta)=\sum d_l e^{il\theta}$ take the positive reference scalar
$$
            P_\delta=\delta^{m-3}\chi(U_*/\delta)
                                           \sum_l d_l T_l .    \tag{S10}
$$
Use zero on the negative side. The pulse is flat at the seam. Its $C_u^k C_\theta^j$ norm is $O_j(\delta^{m-3-k})$ for fixed $k,j$. On (S1) the supremum of $|u|^{-2}|P_\delta|$ is $O(\delta^{m-5})$, and its complex bounds on the compact remainder decay faster than any power of $\delta$. Finitely many such columns with parameters on a bounded set are allowed.

**Pulse assertion.** With (S10) in the reference chart, the conclusion of Lemma P including (P.3) and (P.4) is unchanged. In (P.11) use the present $\chi$ on the half-line. This also holds for the varying baselines required for C4 and its nonsymmetric version.

We give the estimates for transferring P. For the current baseline use physical meridian variables and its flattened coordinates $(U,A)$ as in E. On its positive arm, the displacement per pulse amplitude has $u$ component flat and $a$ component equal to
$\delta^{m-3}\chi(u/\delta)D(\theta)$
up to a flat remainder. More precisely for every fixed integer $N$, on dyadic shells of radius $r$ near zero the error in either component, including the entire $u$ component, is at most
$$
 C_N\delta^{m-3} r^N
                     \min\{(r/\delta)^N,(\delta/r)^N\}          \tag{S11}
$$
in any required finite number of scaled meridian and unscaled angular derivatives. Indeed $U_*$, the original $u$ on the reference and the current physical $u$ differ by flat terms from (S2)–(S3), and $T_l-e^{il\theta}$ is flat for each of the finitely many modes. All arguments compared are positive and comparable. Use the mean-value formula in their logarithms together with rapid decay of the profile and its scaled derivatives. This proof uses only finitely many baseline bounds and persists under the indicated two parameter derivatives when the earlier chart varies. For the whole displacement rather than its error the bound is (S11) without the factor $r^N$.

In the flattened collar extend the positive-face displacement by multiplication by $\beta(A/U)$, where $\beta$ is smooth, one near zero and supported in $[0,1/2)$, using the face values at $u=U$. Add the reflected term. Outside a smaller collar join to a fixed smooth extension of the rapidly small displacements. This is the exact linear displacement of the faces at the baseline, including its tangential component. It is smooth and flat at the seam. Write
$$
     M_N(s)=\min(s^N,s^{-N}).
$$
The displacement $V$ is bounded on the shells by $C_N\delta^{m-3} M_N(r/\delta)$ and its first derivatives by $C_N\delta^{m-4}M_N(r/\delta)$, with all the fixed scaled derivative versions by increasing the initial $N$ as needed. All subsequent estimates can use any fixed $N$ in this decay factor. In particular each finite upper bound is uniform as $\delta\to0$ on the specified families.

### Energy and coefficient bounds

Use a complex amplitude $z_0$ in $|z_0|\le\epsilon_0\delta^{4-m}$ in the exterior pullback, as in P2. The principal changes remain small for the fixed outgoing inverse at small $\epsilon_0$. On a shell $r$ the changed form minus the baseline has coefficients, including their angular derivatives, bounded by $C_N M_N(r/\delta)$ in the collar, and the baseline field has $H^1$ size $O(r^2)$ there with the required angular derivatives by E. The sum of $r^2 M_N(r/\delta)$ over dyadic shells is $O(\delta^2)$ for $N>2$. Outside the collar the change is rapidly small. Thus the pulled-back field difference has global energy norm $O(\delta^2)$, also with fixed angular derivatives on a smaller collar by (E10) as in P2. The shell estimates are valid for every dyadic radius in this collar. In particular the difference is $O(\delta^2)$ on each such shell in fixed scaled $C^k$ norms. Indeed its zero-trace transverse $L^2$ bound on a scaled shell follows from the energy by angular-section Poincaré. The source in the scaled equation has size $O(r^2 M_N(r/\delta))$ in every needed scaled norm. The uniformly elliptic transverse estimates (E11) and their higher versions apply since all scaled coefficient derivatives are bounded and angular derivatives were estimated in energy. By Cauchy estimates, the material coefficient of order $j\ge1$ has energy and scaled shell bounds
$$
                       C(C'\delta^{m-4})^j\delta^2 .            \tag{S12}
$$
For the first two Eulerian coefficients these bounds persist by the explicit pullback correction of P2. For instance $V\cdot\nabla W$ is controlled on shell $r$ by $C_N\delta^{m-3}r M_N(r/\delta)$ in scaled norms, and the similar terms $V\cdot\nabla Y_1$ and $\nabla^2 W[V,V]$ have size bounded by $C\delta^{2m-6}$ with rapid decay in $r/\delta$ or its reciprocal. The scaled bounds sum for energy since the correction terms have that rapid decay.

There is one change to the proof of (P.7). The motion need not vanish anywhere on $0<r<c\delta$. Instead consider the **entire analytic pullback family** at transverse scale $\delta$ there. The scaled flattening differs from the scaled baseline flattening by $z_0 V/\delta$ with all scaled derivatives uniformly bounded, and this additional term is flat at zero. These statements follow from (S11) for the error and its bound without $r^N$ for the whole term. The scaled transverse Jacobian stays uniformly close to the identity for $\epsilon_0$ small. The tangential energies on the amplitude disk in this inner tube are $O(\delta^2)$ for the full pulled-back field, by the preceding bound and the same bound for the baseline. The proof of E applies in this scaled chart to the full family. In detail the scaled operator of (E1) has lower operator $\delta^2 L(\delta T)$ in physical scaled coordinates. The energy input with angular derivatives has already been obtained, and (E11) onward uses only transverse ellipticity and upper coefficient bounds. The extra smooth flattening term changes no physical wall or coordinate jet, and its uniform scaled bounds control all the remainders in (E14). The two face traces of the pulled-back total are exactly zero. Hence the extracted scaled coefficients are analytic on the disk with bounds $C\delta^2$. This argument also applies to the complex pullbacks since they have the same elliptic estimates after taking real parts.

Undo the radial scaling and $\log r=\log\delta+\log(r/\delta)$ and take the Cauchy coefficient at order $j$. For each free degree $l\le m$ we get the bound
$$
         C\delta^{2-l}(C'\delta^{m-4})^j (1+|\log\delta|)^{N_0}
                                                               \tag{S13}
$$
in each required finite angular norm. This gives all the small lower terms and all the Taylor tail estimates in P2. For the first two Eulerian coefficients, flatness of the displacement at the seam means that their edge series equal the differentiated physical ones for each fixed $\delta$. To see this, in the material expansion differentiate using the analytic parameter estimates of E. Every coordinate correction contains a factor of $V$ or its derivatives and is flat to arbitrary finite order by the bounds on the field derivatives on small annuli. There is therefore no extra term at any fixed order. At $l=m$ the terms of order at least two for $m>6$ are $O(\delta^{m-6}(1+|\log\delta|)^{N_0})$ on bounded parameter sets. The terms of order at least three for every $m$ are $O(\delta^{2m-10}(1+|\log\delta|)^{N_0})$ there.

### Linear and quadratic terms

The Green identity of P3 uses the Eulerian solutions, which still solve the baseline equation in the open collar. Their traces are obtained by differentiating the zero value at the displaced points of the fixed reference wall, namely
$$
 Y_1=-V\cdot\nabla W,\qquad
 Y_2=-V\cdot\nabla Y_1-\tfrac12\nabla^2 W[V,V].
$$
All gradients in this display are in the meridian variables. By (S11) these have the leading expressions of (P.6) with $F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta)$, up to terms negligible to every algebraic order of $\delta$ after integration against the finite singular test. In fact each error factor from (S11) affords an arbitrary power of $u$ times rapid decay in $u/\delta$ and its reciprocal. Differentiated fields have at worst fixed inverse powers of $u$ in any of the needed norms by (S12) and E. This proves the assertion by the change of variables $u=\delta s$. The singular test construction and the inner-cylinder constant term of P3 use just the unchanged edge jets and the expansions above. Lower and bulk errors tend to zero by (S12)–(S13). Hence (P.9) holds. Substituting (P.10) and using the two exact half-line moments gives the same linear term as in (P.3), since truncation at the outer collar radius costs $O(\delta^N)$ for every fixed $N$. The wall expansion errors are $O(\delta(1+|\log\delta|)^{N_1})$ by integrability against $|\chi(s)|$ with arbitrary fixed powers and log powers of $s$. Angular derivatives are handled by the same integrations by parts in the test as in P3.

At $m=6$ the scaled first coefficient $\delta^{-4}Y_1$ converges on every compact annular range to $c(\theta)D(\theta)\mathcal U(s,v)$ exactly as in P4. The uniform estimates needed there are (S12). The limiting real harmonic profile has finite energy and trace $-2s\chi(s)$ on one face and its reflection on the other. It exists and is unique by the strip argument of P4, since the trace and its logarithmic derivative decay rapidly at both ends, so the constant-in-angle lift has finite strip $H^1$ norm. For passage under the singular integral, (S12) gives
$$
            |(Y_1)_a|\le C\delta^4/u
$$
on the wall in the whole smaller collar, also in any fixed number of angular derivatives. The resulting term after $u=\delta s$ is dominated by $C s^{-8}|\chi(s)|$, integrable at both ends. The $W_{aa}$ term is $O(\delta^2)$ in that integral by (P.10). Thus the same real $\kappa$ formula (P.11) holds with this profile and the new $\chi$. In particular the quadratic term is a real multiple of $cD^2$ and has zero imaginary projection against $\bar c$.

The varying-baseline argument uses separate baseline and pulse parameters. For finite lists of previously fixed controls converging in the required smooth norms with two parameter derivatives, the shell estimates (S11)–(S13) hold also with those derivatives. In fact (S3) is linear in the controls and the inverse change to the baseline meridian parameter is uniformly smooth with the finitely many additional derivatives needed in (S11). Differentiation of the inverse change introduces only flat factors at the seam because the parameter change in $u$ is flat. Thus the differentiated form differences still have the shell weight. Differentiating the inverse equation as in P4 preserves the $O(\delta^2)$ energy bounds, and the parameter-differentiated chart estimates of E yield the same bounds after extraction. One may also use bounded complex variations of the scaled chart coefficients for the local estimates after taking these finite real derivatives. The Green formulas are used on real baselines, where the lower, bulk and rapidly small terms just estimated retain their bounds. Compactness on each scaled annulus with two parameter derivatives gives convergence with one derivative by uniqueness of the limit profile. The integrable bound $C s^{-8}|\chi(s)|$ persists for those derivatives. This proves (P.3)–(P.4) for (S10), including one derivative in the actual parameter. A fixed finite vector of amplitudes obeys the same proof on a complex polydisk after decreasing $\epsilon_0$, with quadratic term at $m=6$ obtained by using the combined trigonometric polynomial.

# Analytic positive arm in the two-sided all-order construction

## V1. Scope and reference charts

**Proposition V.** Theorem N can be achieved with the entire open positive arm real analytic and with no rotational open patch there. Its graph in the physical seam coordinate extends to a sector of the form (S1) of the analytic exterior chapter, with $|H|\le C|u|^2$ and hence satisfying the wall extension requirement of (NC1). Both conormal jets still agree to all orders on the same geometry. The strict end and neck regime of N is retained, so this change of regularity alone cannot overcome a remote obstruction on that geometry.

We detail the transfer, since two different wave problems, the chamber retuning and their angular tails must be preserved. Use S2–S4 of [edge-sector.md](../cr-edge-20261221/edge-sector.md) for the regularized analytic charts and the elementary flat and sector estimates there. We work **after** obtaining the smooth Theorem M at fixed positive $b,\eta$, using the small neighborhood and the final paragraph of M3. Constants may depend on this fixed pair. Use the scaled variables of F, with cylindrical radius $R_c$ and scaled axial coordinate $X$; thus the formulas of S use seam radius one. Rescaling back to physical units only changes constants.

The reference here is a rotational analytic approximation $\mathcal S$ of the original rotational F–M base wall, before its nonrotational perturbations. Approximate in every prescribed finite norm by the Gaussian construction of S2 preserving the first six jets. The defining function in the collar has fixed coefficients through six in the axial variable and a smooth remainder divided by $X^7$. All extensions can be rotational by averaging, and the Gaussian approximation commutes with rotations. The surface to use is the embedded copy in the original tube. We use small meridional displacements over this fixed surface, keeping $J$ and the seam. The four end patterns from F2 and their amplitudes will be treated separately.

On the positive arm use $E_X=\exp(-L/\sqrt X)$, $L\ge1$, in (S2), and its $R_*,U_*$ in place of $\rho_*,U_*$. Use the vector $\mathcal D=(-1,Y/R_*)/\sqrt2$ of (S3) in these coordinates, $Y=(y,z)/b$. Increasing the fixed $L$ gives arbitrarily good approximation to the ideal graph vector near the original compact central support, where the radius is bounded below. In the seam chart the displacement by a scalar $P$ changes $(u,a)$ by $(\ell P,(1+\ell)P)$ where $\ell=(R_c/R_*-1)/2$ is flat. On the negative side use the ordinary scalar displacement in the $a$ coordinate, supported inside the usual larger central collar, with all its Taylor coefficients in the signed $u$ coordinate identical to those of $P$. The positive and negative changes thus join smoothly. In the base approximation below one may also extend the vector smoothly to the negative side by using $E_{|X|}$ near the seam and a cutoff away from it. Only the jets must coincide.

The original end patterns can be chosen meridional, of the finite angular orders in F2, with compact support away from the poles in the positive arm of $A$. Choose analytic approximations of these vector patterns on that open arm, of the same angular orders, flat at the seam, and zero on the negative arm. They can be taken as a combination of the axial vector and the vector $(0,Y)$, with analytic scalar coefficients. To construct the coefficients start with the original smooth coefficients, vanishing near the poles and the seam. Divide by $E_X$ off zero and extend by zero. Approximate their smooth extensions by Gaussians and project to the required circular modes by rotation, then multiply back. All these operations preserve real analyticity on the open arm. The projection is the integral over a compact circle of entire functions evaluated at rotated points. Thus convergence is available in every prescribed fixed real norm. A further factor $(X-X_*)^2$ can be put in each final coefficient by first dividing by it on the support. Here $X_*$ is a fixed level in the straight tube away from the original end patches. The end controls then have zero value and first jet there. This will be used in V4.

For fixed parameters the bordered inverses, the four-control derivative and the local field bounds persist under these small changes. Indeed the displacements have smooth tubular extensions away from the seam, supported off the fixed interior moment tests and the enclosing sphere. Use exact quadrant pullbacks near the seam as in (S4), with separate parameterizations of the two rays in the chamber. To be explicit, in a quadrant for which the first varied wall is $(s+\xi_1(s),f_1(s))$ and the second $(f_2(s),s+\xi_2(s))$, the chart is
$$
    p=U+\xi_1(U)+f_2(V),\qquad q=V+\xi_2(V)+f_1(U) .
$$
Here $\xi_1,\xi_2$ are flat and angular parameters are understood. The maps preserve the azimuth and can be joined to the other displacement extensions in fixed charts as in S2. Their wall values coincide on overlaps. Pulling back the forms thus uses only first derivatives and obeys the F5 analytic inverse proof. In particular the retuned parameters now solve the exact same matrix equation at the new reference; small low-norm changes of data merely change its small root. The neighborhood is chosen around the old solution with room for all these perturbations. All uses of the E coefficient extraction apply to these parameterized walls by the last part of S2: the flat coordinate terms have zero jets, and in the differentiated expansion the finite polynomial substitutions are in the exact moving chart. On the chamber there are two separate trace lifts as in F1. This avoids any assumption of analytic dependence of inverse reparametrization of arbitrary smooth graphs in a finite norm. For real motions the graph jets of the physical wall in its own coordinate are precisely those of the reference plus the scalar jets. The end patterns have no jet there.

Rotation of the entire graph in F6 now means rotation of the scalar functions and the meridional end patterns over $\mathcal S$. All reference charts are equivariant. For real angular shifts this is exact covariance with the incident pair, interior tests and moment values rotated as in F6. On a complex strip of width $c/M$ for input angular bandwidth $M$, the input norms under rotation are bounded by $e^c$ times the real norms for rotation-invariant norms, up to fixed chart factors. One can take the suprema in the real norms also over all real rotations. Then apply the trigonometric maximum bound to the translated input in each chart derivative, including smooth charts at the poles. The continuation is a trigonometric polynomial in the shift. In the form inverse proof one requires small changes from each *real* rotated configuration in Lipschitz norm. These are $O(c)$ times the fixed low bound by the same polynomial estimate and Cauchy's estimate for the shift derivative. The rotated end amplitudes and patterns have bounded finite angular orders. No retuning on a complex-rotated $J$-even subspace is asserted. The pulled-back inverse with the prescribed rotations supplies the bounded continuation of the real field evaluations. Thus F6 and K4 still give their true Fourier tails, with polynomial costs in the high norms. In the quantitative K4 proof one can shrink the radius by a fixed inverse power of the high bounds in these charts as before.

## V2. Analytic realization of moment and jet tables

On $t>0$ use the weight $w(t)=\exp(-\sqrt t-1/\sqrt t)$ and the jet cutoff $\zeta_*(t)=\exp(-\sqrt t\exp(-1/\sqrt t))$ of S3. Replace each compact dual in K2 by a linear combination of
$$
                          w(t)t^{-j}(\log t)^k
$$
with $j,k$ from the same full finite list. The moment matrix is the positive definite weighted Gram matrix on $(0,\infty)$ by the same independence proof. Replace $\zeta$ by $\zeta_*$ for the positive jet profiles. They have the exact same Taylor jet and rapid decay at infinity. The finite-part computations in K2 extend to the half-line since the radial weight at infinity is exponentially decreasing and the cutoff at zero differs from one by a flat term. The dual corrections therefore have the same scaling and fixed log powers. On the positive side calculate the desired moments and labels of the signed $\dot h(s)=-P+U$ in K2 and impose these conditions by the half-line profiles, including the zero finite parts of the jet controls. On the negative side use the compact radial construction of K2 for the signed $\dot h(-s)=P+U$. The two moment prescriptions are independent once the signed jets are fixed.

Promote a positive profile $F(s)e^{il\theta}$ to the scalar over the entire positive reference arm
$$
                   F(U_*)T_l,\qquad
       T_l=\big((z+i\,\operatorname{sgn}(l)y)/(bR_*)\big)^{|l|},
                       \qquad T_0=1 .                             \tag{V.1}
$$
Use conjugate pairs to impose real even inputs. This is analytic even at the axis, and has the required seam jets. A jet profile of degree $j$ has real size $O(\delta^j(1+|\log\delta|)^C)$, and a profile for moment $j$ has size $O(\delta^{j-1}(1+|\log\delta|)^C)$. In the following estimates denote these powers before the log factor by $\delta^a$. Each fixed radial derivative costs $\delta^{-1}$ and angular or spatial differentiation of $T_l$ costs a fixed power of $1+|l|$ per derivative. These estimates hold with real graph norms on the positive collar and the rest of the reference surface, by the S3 estimates or directly by differentiation of the scaled profiles. Away from a fixed smaller seam collar there is an extra factor $C e^{-c/\sqrt\delta}$ after decreasing $c$, since $U_*$ has a positive minimum there. In particular real estimates in each fixed finite norm for a general smooth angular amplitude cost finitely many of its angular derivatives, by summing the Fourier coefficients with polynomial weights.

We give details on the physical graph speeds for K3. On the real collar the current coordinate of a reference point at $u$ is $s=u+\text{flat}$, using the current displacement and the end patterns. The derivative of its graph height at fixed $s$ equals $\dot a-h_s\dot u$ at the corresponding reference parameter. Thus the contribution of (V.1) is $F(s)e^{il\theta}$ plus a flat error, in the physical signed graph variable. For any fixed $J_0$ and finite derivatives in $s\partial_s,\partial_\theta$, the error on this collar is bounded by
$$
 C_{J_0}(1+|l|)^C\delta^a(1+|\log\delta|)^C
                          s^{J_0}(1+s/\delta)^{-J_0}.             \tag{V.2}
$$
Indeed $U_*,u,s$ have pairwise flat differences and are comparable, and the coefficient in the graph velocity is one plus a flat term. All differences have exponential flat bounds times finite background norms by the explicit chart and the end coefficients. On the real collar
$T_l=e^{il\theta}(R_c/R_*)^{|l|}$, and $|1-(R_c/R_*)^{|l|}|\le |l||1-R_c/R_*|$. The same polynomial losses suffice after the fixed differentiations. Use the mean-value formula on the logarithms of the comparable real arguments of the profiles and their rapid decay for $s>\delta$. This proves (V.2), including the polynomial jet part for $s<\delta$. The constants require only bounded finitely many derivatives of the current background. For large bounds $D$ the costs are polynomial in $D$ by the graph chain rules, since the coordinate derivative is bounded away from zero in the low neighborhood. On the negative arm the new direction may use the exact physical chart; flat reparametrization errors, if present, satisfy the same bound.

Consequently in K3 the additional error integrated against any fixed finite list of Laurent and log powers can be made $O(\delta^r)$ for every prescribed $r$ with a finite angular loss, by increasing $J_0$. Indeed split at $\delta$ and use (V.2) with $J_0$ larger than $r+n+3$ on both pieces. The extension of the model moments to the half-line adds only rapidly small tails at the outer cutoff. The absolute integrals of the discarded positive-order products stay $O(\delta^{1/2}(1+|\log\delta|)^C)$ times a finite angular norm by direct scaling of the profiles. The end change has size $O(\delta^2(1+|\log\delta|)^C)$ times that norm, by the Hadamard estimate (G.6) on this fixed geometry with the first derivative of the wall fields $O(s)$. The formula on these supports follows by the cutoff argument of K3, and the tails outside the collar cost arbitrary powers. The nonzero end pattern in the collar is itself flat, with every fixed angular derivative, so all its singular moment pairings are bounded times this same small end change. The $L^2$ face norm of the central differentiated trace costs $O(\delta^{1/2}(1+|\log\delta|)^C)$ as in G2 by the factor $s$ and profile scaling. Apply G2 in the collar, with the remaining smooth away-from-seam part controlled by the physical inverse. Thus (K.5) holds with a fixed finite angular loss on the controls. This costs only fixed powers of the angular bandwidth or strip-width inverse **before** selecting the radial exponent in M3. In K4 the same proof uses the shrinking test radius, with the error past it bounded by powers of $\delta/r_0$ and fixed polynomial factors; take the support scale sufficiently small as stipulated there. No growing log factor enters the principal equations.

## V3. The high pulse and complex convergence

The strong estimate (K.7) for the restricted high pulse follows from the same argument, differentiating (V.2) in angular charts as needed. In the high pulse of N3 the factors $\delta^a$ are now $\epsilon^a$ with $a\ge m-6$. The form derivative bound used for (K.7) needs only first spatial derivatives with a fixed angular loss. The jet terms continue to be genuine analytic labels of the graph.

Here are the changes needed on the complex disk (N.4). The estimates on radial profiles hold for angular amplitudes in the fixed high real-coordinate norms, also complexified, by absolute summation with polynomial losses in $1+|l|$. They do not require complex angular arguments. In a collar extend a face displacement in flattened coordinates with a cutoff in the other coordinate divided by $\epsilon$, identically one near zero, and symmetrically or separately on the other face. This gives the exact quadrant substitution on a smaller tube of radius $c\epsilon$ including the jet displacements. For $r\lesssim\epsilon$ the scaled derivative estimates in N3 are unchanged. On a dyadic shell $r\asymp 2^j\epsilon$ with $2^j$ large the displacement derivative bounds have an additional factor $C_N 2^{-Nj}$ for every fixed $N$ by the decay in the face parameter and the cutoff in the other coordinate. These bounds allow the scaled shell derivatives needed for the form estimates and tangential differentiation. Away from the collar use the fixed smooth extensions of exponentially small data. The energy norm of the original fields on such shells is $O((2^j\epsilon)^2)$ by the degree-two start, so summing with $N>3$ retains the $O(\epsilon^2)$ forcing estimate of N3. The changed end parameters in (N.4) are $O(\epsilon^2)$ by the same bordered inverse argument. Their small nonzero tails are flat at the seam, hence obey the uniform inner scaled bounds. All choices of physical extension for these energy estimates can be made in the same reference domain by keeping the given chart in the inner tube and using cutoffs elsewhere. The local extraction uses that exact inner chart. Thus the Cauchy and interpolation estimates in N3 hold including for real background variations in these fixed reference coordinates, with only fixed extra angular derivative requirements. This proves the real estimates of both iterations on the analytic profile family.

For convergence on the open positive arm choose sector and strip as in (S1) in the reference seam variable, slightly inside the margins of S2–S3. On the compact remainder choose finitely many small complex neighborhoods as in S3. The geometric parameters of these neighborhoods are fixed after the initial analytic approximation. On each update impose
$$
                             M\sqrt\delta\ll 1                     \tag{V.3}
$$
for the bandwidth $M$ of that update and its radial scale $\delta$. In M3 and the final correction of N5 choose $D_0>6$ in addition to all previous lower bounds. For the intermediate high pulse use $\delta=\epsilon$, choosing $\sigma<1/4$ in N4 in addition to the previous restriction. Then the largest bandwidth of the pulse list, even at the last update, is at most $\epsilon^{-\sigma}$ times a fixed power of $|\log\epsilon|$, so (V.3) holds.

For a mode in (V.1) on the seam sector the angular growth and the regularizing factor are bounded by
$$
                 \exp\left(C |l|\sqrt{|u|}\right)
$$
as in (S6). This is absorbed by the large-argument damping $\exp(-c\sqrt{|u|/\delta})$ of the scaled profile under (V.3). On the compact remainder the growth $C^{|l|}$ is likewise absorbed by $\exp(-c'/\sqrt\delta)$. In the sector with the norm $\sup|u|^{-2}|\,\cdot\,|$, the resulting bound per profile is
$$
                    C\delta^{a-2}(1+|\log\delta|)^C .              \tag{V.4}
$$
Indeed at small argument the weighted moment profiles decay faster than powers and the jet profiles have degree at least seven; powers of the log in the dual weights do not affect these properties. On the remainder the bound is exponentially small in $1/\sqrt\delta$ up to fixed powers. Use the sum of these complex bounds over the angular components, multiplying each by the corresponding absolute angular amplitude. Thus truncation by deleting angular modes is continuous for the resulting absolutely summable series. Smooth rotational charts also give real $C^K$ convergence of the angular truncations by integration by parts in the rotation variable, including at the poles.

The finite-grade iteration of M3 and the background increments of N4 have summable costs in this complex sum norm. For (V.4) the worst power is $\delta^{-3}$ and the number of modes grows polynomially in the current $N$. Include this fixed extra loss in choosing the induction exponent. At N4 the *total* high pulse is used only once in passing to N5. Its complex cost is $O(\epsilon^{m-8}(1+|\log\epsilon|)^C)$ since the pulse amplitudes have bounded $C^2$ norm and hence bounded sums of Fourier coefficients. This tends to zero. At each fixed new grade the initial background angular truncation in N4 converges in the same complex sum norm, since the preceding graph already has this absolute convergence. Its complex error need only tend to zero; the arbitrary inverse powers in (N.6) are required only on the real graphs. Thus each successive grade can be arranged to have arbitrarily small total complex change, with the tail of the infinite sequence summable there. The fixed end patterns with convergent parameters also have convergent complex changes on these charts.

The sum defines an analytic open positive arm in the stated reference coordinates. For the actual seam coordinate, the difference $s-u$ is a sum of the flat $\ell P$ and the end-pattern coordinate changes. It is exponentially flat in $1/\sqrt{|u|}$ on the sector by the explicit factors, with the first $u$ derivative so bounded on a smaller sector by Cauchy estimates. For $s$ inside a slightly narrower sector and angular strip, solve for $u$ on a disk of radius a small fixed fraction of $|s|$ by contraction, shrinking the seam radius. The angular strip can be reduced by a fixed factor so the disk remains in the original region. This gives a holomorphic inverse. The resulting graph has the required quadratic bound. In real parameters all graph jets remain the signed jets used in the physical solve.

## V4. Obtaining the initial finite-grade graph and excluding rotational patches

We detail the approximation order in using M3. Start from the exact smooth output of M including the two perturbed central graph arms and its four corrected end values. In this construction the central scalar displacements are confined to a small central chart and vanish to degree six. The end changes originally have disjoint support. Fix $L$ in V1 large enough once. In particular **do not** send the scale of the regularizing $E_X$ to zero with the accuracy of the Gaussian approximation. To represent the desired smooth positive central graph $h_{\rm tar}$ over the smooth rotational reference graph $h_0$, solve for the smooth scalar $P$ by
$$
            h_0(u)+(1+\ell(u))P(u,\theta)
                                =h_{\rm tar}(u+\ell(u)P(u,\theta),\theta).
$$
This has a unique small solution since the derivative of the left minus right in $P$ is close to one for small $\ell$, with bounded derivatives on the fixed patch. It is zero outside the support and flat relative to $h_{\rm tar}-h_0$ at zero. On the negative side use $h_{\rm tar}-h_0$ with the ordinary graph vector. These scalars join smoothly in the signed chart and vanish to order at least seven. This solves the small tangential discrepancy exactly before approximation, so finite accuracy needs no change of $L$.

Take a large starting index $N_{\rm in}$ in the last paragraph of M3. The analytic rotational reference and end patterns of V1 can approximate the originals to any inverse power accuracy in prescribed fixed finite real norms. For the scalar on the positive arm divide the just prescribed function by $X^7$ near the wall and extend the quotient smoothly across the seam and into ambient charts. Approximate by entire Gaussians, multiply back by $X^7$, and truncate in the rotation variable at bandwidth $\lfloor\sqrt{N_{\rm in}}\rfloor$. All real errors can be made smaller than any prescribed fixed inverse power of $N_{\rm in}$ in any prescribed fixed finite norm. Indeed use the smooth extensions from the original fixed surface and take the Gaussian width arbitrarily small, then restrict to the nearby rotational reference. The angular projections have uniformly bounded costs from a norm two angular derivatives higher by summing Fourier coefficients, while the tails of the original fixed smooth extensions beat all powers. This gives finite angular bandwidth in the real reference parameters without requiring a complex uniform approximation at the seam. Extend the approximating scalar into a small negative collar using the same ambient formula there, joining back to the target negative scalar by a fixed cutoff where both approximate the original signed scalar. For this take the ambient extension above to represent that signed scalar on both sides of the fixed collar. Truncate the negative scalar in the same manner. The physical graph jets match because the positive extra coordinate changes are flat. All low norms and the requisite fixed higher real norms of the surfaces and displacement charts stay bounded independently of $N_{\rm in}$. The analytic reference and end factors may be chosen with uniformly bounded fixed real norms **before** multiplying by the explicit flat factors, since the originals divided by these factors vanish near the seam for the end patterns. The seed scalar approximants have just the finite angular modes and are analytic on each compact positive chart.

At the tube level $X=X_*$ impose additionally a small nonzero witness for angular dependence. Add on the positive arm the real analytic scalar
$$
                      t E_X\, z/b,\qquad t=N_{\rm in}^{-P},
$$
zero on the negative arm, with $P$ an arbitrarily large fixed integer. This is even under $J$ and flat at the seam. At $\theta=\pi/2$ its value is zero and its angular derivative is $-t E_X R_c$. The reference is rotational and arbitrarily close in $C^2$ to a straight cylinder near this level. The vector $\mathcal D$ has strictly positive radial component there, so at fixed physical axial coordinate the resulting radial graph has an angular derivative bounded below in magnitude by $c t$ at that point. In detail the radial change at fixed axial coordinate is given by the radial component minus the local radius slope times the axial component of the displacement vector. The original slope is zero and on the approximants arbitrarily small. Both the seed approximation errors on the tube and their first derivatives are chosen $o(t)$ since the old central control was zero there. The end patterns have zero first jets at this reference latitude. Their values and derivatives cost $o(t)$ also after the small point shift, by the factor in V1 and their bounded second derivatives.

With the seed graph retuned and the actual fields recomputed, all starting residuals through twelve have size $O(t)$ by the fixed-neighborhood energy and extraction estimates and continuity of the exact end correction. All constants for the real iterations and rotation strips are uniform here: the reference families, scalar and end patterns have bounded required real norms, the fixed regularizing parameter $L$ gives uniform bounds for the elementary factors on the real surface away from the seam, and the inverses and low pivots are strictly inside their neighborhoods by the smooth M solution. In particular $\min U_*>0$ off a fixed collar uniformly for the real approximating family. This minimum is needed only on the compact part of the positive arm. For complex convergence one may fix the complex neighborhoods **after** choosing the sufficiently accurate analytic seed. Any finite number of initial modes and updates is analytic on sufficiently small neighborhoods, and the summability estimates of V3 apply to all later modes.

Now use the quantitative proof of M3 at grade twelve, taking $P$ above the fixed threshold for its iteration and all seed approximations more accurate than $t$. The proof requires only the chosen fixed inverse-power bound to run the iteration, as seen directly from (J.19). The additional finite angular losses of V2 are included when choosing the radial exponent. On the tube witness the sum of the direct positive profile changes in $C^1$ is $o(t)$ by their exponential real damping there, even allowing the polynomial control costs. The retuned end parameters remain bounded and the corresponding end patterns keep their zero first jets. Hence the witness persists. Keep this particular seed and analytic positive representation fixed for the extension steps. The complex sums now converge by V3 and the perturbations at subsequent grades can be taken summably small also in $C^1$ relative to the strict witness.

The smooth limit from N5 has a connected analytic open positive arm. If a rotation field were tangent on an open patch, analytic continuation would give tangency on that entire arm. As in S, writing a Euclidean infinitesimal motion as $(\alpha+w\cdot Y,\beta-Xw+K Y)$ with $K$ skew, tangency and its axial derivative at the seam use $R_c=1+X+O(X^3)$ and vanishing angular variation there. They give $\alpha=0,\ \beta=w$ and $-w\cdot n=w\cdot n$ for every unit $n$ in the transverse plane. Only rotation about the axis remains, excluded by the witness. The same property holds on the reflected arm. The physical and all-order conclusions of N5 therefore hold with the analytic and nonrotational properties stated in V1.


### Supplement for the collar transfer

## N1. Fixed problems, signs and the pressure residual

All volume norms in the exterior are taken in a fixed large truncation when needed. The following details also apply when there are finitely many separate smooth closed Dirichlet components in the room, as a temporary intermediate step.

We recall the boundary estimates used here and give their proofs below in G2. With $T$ the exterior outgoing Dirichlet to Neumann operator on the whole $\partial E$ in the direction into $E$, an outgoing field $W$ with trace $\tilde f$ (zero extension of $f$ to the other face) has
$$
 \|W\|_{L^2(E\cap B_R)}\le K_R\|f\|_2,\qquad
 \Re\langle\tilde f,T\tilde f\rangle
      \le -\|\nabla W\|_{L^2(E\cap B_R)}^2+K_R^2\|f\|_2^2.           \tag{N4}
$$
Initially $\tilde f\in H^{1/2}(\partial E)$. For the first estimate solve the zero-trace exterior outgoing problem with arbitrary $L^2$ volume source supported in the truncation. Green's bilinear identity and symmetry on the sphere give the estimate by the $L^2$ normal derivative bound from G2. The real part estimate is integration of the energy identity, since the real part of the outer sphere map is nonpositive. Local $H^2$ up to the right edge gives $q\in L^2$. The far-field map is bounded from the $L^2$ boundary norm to the uniform norm by (N4), interior estimates on a surrounding sphere and outgoing Green representation. The map for both faces together is injective in the $L^2$ extension. Indeed approximating solutions converge in local $L^2$ up to the boundary by the first estimate, and smoothly on compact interior sets. Green representation outside a sphere passes to the limit. Zero far field gives zero solution by Rellich and continuation. Pairing the approximants with compactly supported smooth tests vanishing on the boundary, whose normal derivative on either open face is an arbitrary compactly supported smooth function there, gives zero limiting data by Green's identity. This proves injectivity, including for merely $L^2$ data.

In the room use the Hermitian form
$$
   b(w,u)=\int(\nabla\bar w\cdot\nabla u-\bar w u).
$$
It acts on tests zero on the buried wall. The bounded Robin trace perturbation of this form is Fredholm of index zero by compact trace into $L^2$ and the coercive shift by twice the mass. Homogeneous solutions have zero trace on $\Sigma$ by the imaginary part and then zero normal derivative there, hence vanish by Cauchy uniqueness. This proves solvability. The same imaginary part gives $\Phi=\sum_j\langle t_j,Ht_j\rangle$. Every Dirichlet mode at one has a nontrivial normal trace on the open face unless it is zero, by the same Cauchy argument. If both $g_j$ are in the real trace space, combine the two real modes with those normal derivatives as real and imaginary parts, and join to $Z$ on $\Sigma$. Values and same-direction normal derivatives agree. This is an $H^1_{\rm loc}$ solution on the entire exterior of $A$ with zero wall trace and the original outgoing scattered field. The seam is on the physical boundary and no interior source is introduced. By uniqueness and reflection through $M$ the far fields agree. Conversely equality implies, by Rellich, equality of the two physical totals on $E$, where the common total has zero trace on both faces and is $Z$. Restriction to the room gives two real modes with the indicated pressures. This proves the assertion about $d$, independent of weight. It also proves the zero interpretation of $\Phi$ by uniqueness of the two auxiliary problems.



## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).


## Z1. Auxiliary ingredients for varying clusters in the internal ball setting

We record details of the argument used repeatedly below. On a fixed circle isolating the two levels the Dirichlet resolvent from the dual energy space to $H^1_0$ has a uniform bound from the spectral ratio $(1+\lambda)/|\lambda-z|$. Under the control diffeomorphisms, pulled-back mass and energy forms have uniform bounds for two derivatives, by their first-spatial-derivative formulas on fixed supports. Thus a common small parameter ball suffices by Neumann series. Contour projection with the mass operator transports the frames, with uniform derivatives through order two after mass orthonormalization by inverse square root. In the differential of the two-by-two restricted energy matrix minus identity, the frame terms are paired with energy minus mass on a cluster tending to one, hence tend to zero. The form derivatives converge by strong energy convergence, giving the invertible limiting Hadamard matrix of O8. Iterating subtraction of the residual multiplied by the inverse initial derivative is a contraction with norm below $1/2$ on a sufficiently small ball of fixed radius with center drift tending to zero. Thus there are zeros tending to the origin. 

The selected three directions persist by local smooth convergence. Make the wall flat on small disks near these points if necessary. Removing the tangent-plane error of a smooth graph on disks of radius $\delta$ by a cutoff costs $O(\delta^2)$ in height and $O(\delta)$ in first derivatives with bounded second derivatives. Retune by the same three controls away from those disks. The normal derivatives still converge uniformly there. Indeed the transported eigenfunctions have bounded local $H^2$ norms by uniform $C^{1,1}$ charts, hence bounded $C^{0,1/2}$ norms. In flattened divergence form the coefficients are uniformly Lipschitz. Boundary $C^{1,\gamma}$ estimates for any fixed $0<\gamma<1/2$ on smaller charts give precompact first derivatives, and the energy limit identifies them. Equivalently one may apply local Dirichlet $W^{2,4}$ estimates in these charts with bounded first order coefficients, using $H^2$ first to put gradients in $L^4$. Such estimates follow on small patches by freezing the continuous principal coefficients, using the constant half-space Dirichlet estimate and absorbing the small second-order perturbation. We can ensure flat disks around three centers $y_l$ with the stated strict cone property, spectral controls clear of all the disks, and the complete doublet restored. Freeze this smooth domain $\Omega$, its orthonormal real basis $u_1,u_2$ and the controls. Write
$$
       \beta=(\partial_\nu u_1,\partial_\nu u_2),\qquad
                         p_l=-\beta(y_l),\quad l=1,2,3.
$$
In particular $\Omega$ is a topological ball with connected smooth boundary.

## Z2. A fixed collar and boundary controllability

Inside $Q^0$ take a thin **fixed** layer $S$ covering the entire exposed face, extending to and retaining the original right-angle seam. The layer is separated from $\bar\Omega$. Use a smooth inward collar of $\bar\Sigma$, with transverse parameter $v\ge0$ and boundary starting at $v=0$. It can be chosen so that the fibers from the seam run along the original buried face. In the smooth quadrant chart take the exact coordinate fibers there and extend the transverse vector field by the inward normal away from the edge. The flow gives this collar by compactness, transversality and the local model.

Take $0<v<h$ and round the corner of the inner end with the old buried arm away from $v=0$, on scale $h$, retaining the whole layer through $h/2$. In the collar coordinates the bend can be chosen monotone as a section joining the vertical side and inner end with constant tangents near the ends. Thus fibers run through intervals. Choose $h$ small enough that the first Dirichlet level exceeds $3$, by integrating along fibers from the zero face. Make a small interior patch of the inner end flat by a local change away from all other boundaries, retaining the gap, product topology and coverage to depth $h/3$. Denote a smaller open flat patch by $U$. All this is at fixed positive distance from $\bar\Omega$ and the layer will not change in a neighborhood of the exposed face. The buried boundary of $S$ is a disk.

The region between $S$ and $\Omega$ inside $D$ is connected. For the layer alone this follows by detouring over its connected inner boundary inside $D$, since its ends reach $\partial D$ only along the rim of that inner disk. The same detour works around the separated interior ball. More explicitly, an interior path can be chosen transverse to the smooth inner boundary pieces it meets, away from the seam, and each excursion replaced by a path close to a compact arc on the connected face, on the desired side. Each of these detours can avoid the other body. The same argument lets us reserve a small patch and neighborhood at the spectral controls.

Define $T_S f$ to be the outward normal derivative on $\Sigma$ of the solution of $(\Delta+1)w=0$ in $S$ with Dirichlet values $f$ supported on $U$ and zero elsewhere. For **every nonempty open subdisk** $U'\Subset U$,
$$
       \overline{T_S(C^\infty_c(U';\mathbb R))}^{\,L^2(\Sigma)}
                                = L^2(\Sigma;\mathbb R).            \tag{Z3}
$$
The proof does not require continuation of the target through this layer. Approximate an orthogonal test $v\in L^2(\Sigma)$ by smooth compactly supported data on the open face. Solve the homogeneous Dirichlet extension problem from these approximants, with zero trace elsewhere.

The solutions converge in $L^2(S)$ by transposition against the Dirichlet volume inverse. This inverse maps $L^2$ to $H^2$ by the gap and the right-angle estimate G2, hence its normal trace is bounded in $L^2$. The convergence of the extensions is smooth up to compact subsets of $U$ by local homogeneous estimates (also by odd reflection there). By Green's identity the normal derivative of the limit is zero on $U'$, with zero Dirichlet values there. Cauchy uniqueness forces a zero limit on $S$. Green's identity with zero-value tests realizing arbitrary smooth compactly supported normal derivatives on the open face $\Sigma$ gives $v=0$. This proves (Z3).

This argument gives a real kernel $K_S(\cdot,z)$ of $T_S$ that is smooth in $z$ on $U$ with values in $L^2(\Sigma)$. Indeed the transposed map takes $L^2(\Sigma)$ to functions bounded with every derivative on compact subsets of $U$. Use Riesz representation of evaluation, with derivative estimates and Taylor remainders to verify norm smoothness. Throughout the argument the estimate at a right edge can be obtained by flattening a face by normal coordinates and reflecting its zero Dirichlet solution oddly across that face. Normal-tangential principal coefficients vanish there and the reflected coefficients are Lipschitz. Orthogonality makes the other face $C^{1,1}$ after reflection. The local Dirichlet $H^2$ estimate on this smoothness class follows by testing tangential difference quotients in flattened charts and solving for the remaining second derivative. Thus none of the remote-kernel arguments requires smoothness at the edge beyond the hypotheses.

## Z3. A one-patch version of the positive port construction

This and the next two sections rederive the needed small-window mechanism of R848 (R2476, Appendix IV) for the crossing geometry. In place of a preassigned continued collar trace use (Z3). At stage $j$ take a subdisk $U_j\Subset U$ of radius tending to zero. Choose a real pair $f$ supported smoothly in it with $\|T_S f-g\|_2<1/j$, acting componentwise. All magnitudes and derivatives of $f$ may depend on $j$. There are smooth positive weights $w_l$ on a compact disk in $U_j$ containing its support with $\sum_l p_l w_l=f$ there.

Use a fixed real right inverse of the two-by-three matrix of the $p_l$, adding a sufficiently large positive multiple of a strictly positive kernel vector. By quadrature and norm continuity, choose finitely many distinct pairs of sites $(Y_i,Z_i)$ on the three flat reservoir disks and on the receiving subdisk respectively, with all sites distinct on each side, and weights $b_i>0$ such that
$$
 \left\|g-\sum_i b_i[-\beta(Y_i)] K_S(\cdot,Z_i)\right\|_2<2/j .     \tag{Z4}
$$
Indeed at each quadrature node use three sites arbitrarily near that node with weights equal to its positive area weight times $w_l$. Place their partner sites arbitrarily near the corresponding $y_l$. For this finite step the large total mass is fixed before the displacements are chosen.

We specify a routing that will permit the entire family to have genus zero. There is a smooth embedded product of a closed two-disk with a closed interval, between a disk patch of $\partial\Omega$ containing the entry sites and a disk patch within the flat part of the inner wall of $S$ containing the receiving sites. Its interior is in the intervening region, away from the controls, plane and seam. To construct it, enclose the three small entry patches in a larger disk in the reservoir boundary disjoint from the control patch. Such a disk is obtained by joining the three patches by a simple tree on the sphere, avoiding the control disk, and taking a narrow smooth neighborhood. Push off the disk along a short normal collar, then shrink the parameter disk smoothly to a small one in this collar. More precisely in collar levels use embeddings of the parameter disk in the original disk that start at identity, then become contraction in a fixed disk parametrization. At the other end do the same. Join the two small ends along a smooth simple interior arc normal near both ends. This arc exists by connectedness and polygonal perturbation off the collar parts, which can be chosen short after the arc has been selected. A sufficiently thin normal tube along the arc and a smooth choice of disk frames join the ends. One can pass from the contracted charts to round disks by interpolation on still shorter collars, since rescaled very small disks are close in $C^1$ to their invertible linear charts and those can be joined to round ones with consistent orientation. This constructs the product, with normal straight end coordinates near the flat patches.

Arrange small parameter disks centered on a common diameter, in any chosen order, so that their ends at time zero and one are centered at the specified $Y_i,Z_i$. This is obtained by changing the product parametrization through a path of disk diffeomorphisms constant near both ends. To see this, move a finite configuration by interior bump flows, one point at a time on arcs missing all stationary points, via auxiliary locations if necessary. At each site a flow linear near the site can prescribe any positive-determinant correction of the frame by following a matrix path from identity. After that the required local change to make the end parametrization an exact isometry in the flat site chart is identity to first order there. A cutoff interpolation on sufficiently small disks gives a diffeomorphism isotopic to identity. The end patch outside the flat sites only needs a normal collar. Use one common small parameter radius $\eta$ and straight round ends in physical space. The resulting separate smooth tubes have fixed product charts prior to shrinking their sections.

Let $B_\eta$ denote $S$ with those tubes attached through the receiving disks, still closed at the reservoir ends. Corners away from the seam in this intermediate step need only be Lipschitz. Its first Dirichlet eigenvalue is greater than two for small $\eta$, by compactness. Indeed normalized zero extensions bounded in $H^1$ converge subsequentially strongly in $L^2$ in a fixed ball. Vanishing added volume implies a limit supported on $\bar S$, hence in $H^1_0(S)$ by the Lipschitz boundary. Use the Rayleigh bound. Let $K_{B,i}$ denote the conormal on $\Sigma$ for Dirichlet input a unit point at the flat sealed center $Y_i$. It is the value there of a kernel smooth in the input variable with values in $L^2(\Sigma)$. This follows for this Lipschitz body by the same transposition argument as in Z2 using **local** edge and smooth estimates near the closed face and the inlet. In detail the inverse of the volume problem is bounded into energy, and the local $H^2$ estimates applied with cutoffs bound its conormal near these observation sets. Data mollified at the inlet give smooth convergence off the input on smooth patches and convergence in energy away from it by a local cutoff and the weak equation. For the point distribution itself, subtract the singularity with a cutoff of the flat half-space Poisson kernel of $-\Delta+1$. In the interior where the cutoff equals one its residual for $-\Delta-1$ is twice this kernel up to sign. The kernel is $O(r^{-2})$, hence locally in $L^{6/5}$, and its mollifications in the boundary variables converge in that space. The remaining residual from cutoff derivatives converges smoothly. The Dirichlet volume inverse is bounded from $H^{-1}$ to energy, proving the asserted convergence away from the point. The nontrivial limit is nonnegative by the ground-state bound applied to negative parts for nonnegative approximants. The local singularity cannot be canceled by an energy correction since the Poisson singularity is not in $L^2$. Interior strong positivity follows.

Write $d_l$ for its nonnegative traces on the receiving mouths, $m_i=\sum_l\int d_l>0$. We have, at this fixed layout,
$$
                    K_{B,i}/m_i \to K_S(\cdot,Z_i)
                               \quad\text{in }L^2(\Sigma).          \tag{Z5}
$$
Here $m_i$ can be as small as the geometry requires. At a passive mouth $l\ne i$ balance the conormals of $S$ and the tube, testing against $d_l$. The passive tube form is nonnegative by transverse Poincaré with side trace zero, since the product is smoothly embedded with fixed metric bounds. On $S$ the diagonal form with input $d_l$ controls the whole $H^1$ norm squared of its extension by the same fiber bound from the zero face used in Z2 (take the layer that thin). Its lower bound is $c\eta^{-1}\|d_l\|_2^2$ by the $H^1$ trace into $L^4$ on the fixed layer and the disk area. Traces extended by zero off a mouth are legitimate, by localization of the trace on $S$. The other mouths give a cross term bounded in modulus by $C m_i\|d_l\|_1$ by smoothness of the off-diagonal kernels on separated flat patches, which follows by the local estimates just used. Hence $\int d_l\le C\eta^3 m_i$. The restriction to $S$ has exactly the mouth inputs. Norm continuity of its kernel and concentration of normalized mass now prove (Z5). Choose $\eta$ small enough for error below $1/j$ on replacing all $K_S$ in (Z4) by these normalized kernels, with the indicated weights. Also require added volume below $1/j$ and the further small section bound in Z5 below. Freeze $\eta$ and the resulting positive masses.

## Z4. Small windows with the cluster removed

At each entry open a round disk of radius $a_i=\epsilon r_i$ between reservoir and tube. For now the remainder of the common cut is a closed zero-thickness Dirichlet screen. The multipliers $r_i>0$ will be fixed at this layout before $\epsilon$ is sent to zero. Call the connected intermediate room $W$. Its Dirichlet spaces converge to the separated sum on $\Omega,B_\eta$. In fact bounded zero extensions have weak limits with zero trace on each screen away from its center, thus zero trace almost everywhere on the cut on either side. Elsewhere the zero-boundary condition passes by the unchanged local Lipschitz charts. Conversely smooth compactly supported functions in either summand supply recovery. This proves spectral and frame convergence by min-max and compactness as in Z1. For the non-Lipschitz screen itself use the closure definition of $H^1_0(W)$. Near a smooth rim curve the trace description is justified by deleting its neighborhood with logarithmic radial cutoffs with Dirichlet energy tending to zero, initially truncating the function to be bounded. Away from these curves it is just the two flat trace conditions on the cut, or ordinary Sobolev matching on the open disk. In particular traces of members on the windows belong to the spaces of $H^{1/2}$ functions zero extended from these disks, and arbitrary such traces may be tested by simultaneous lifts on both sides. Equivalently approximate the zero-extended disk functions by inward dilation and mollification.

The control argument of Z1 again restores the full doublet at one, with parameters tending to zero. Write $\Omega_t$ for this retuned reservoir. For a normalized eigenfunction $\phi$ from the converging frame let $a$ be the projection of $\phi|_{\Omega_t}$ on the **two-dimensional cluster of the isolated reservoir** $\Omega_t$ near one. With $\gamma$ the common window trace extended by zero, the exact interface equation is
$$
 (\Lambda_{\Omega_t}^{\perp}+\Lambda_{B_\eta})\gamma
                        =-\partial_\nu a\quad\text{on the windows}.  \tag{Z6}
$$
Both normals are outward from their own parts. The first operator returns the conormal of the extension orthogonal to the reservoir cluster with interior residual in that cluster. Such an extension is unique by the complementary Dirichlet gap. It is precisely $\phi-a$ on that side. The other operator is the usual nonresonant one. This derives (Z6) also when the isolated room is resonant.

On the flat entry patches this sum compressed to the windows is the direct sum of the compressed plane multipliers $2|D|$ plus a jointly $L^2$-bounded remainder uniform in $\epsilon,t$ for the fixed layout. To verify it, start with the negative-energy Poisson extension. In a half-space its Fourier solution is $e^{-v\sqrt{1+|\xi|^2}}\widehat\gamma$, with $v$ inward distance. It maps $L^2$ to $L^2$ on the volume and has boundary multiplier differing from $|D|$ by a bounded one. Cut off in protected flat charts, using smaller concentric patches for the data. Errors of localization are bounded into $L^2$ of the volume by off-diagonal smoothness, directly from the decaying Fourier formula by integration by parts, and the volume correction has $L^2$ conormals on all the window patches by the fixed local $H^2$ estimates. From this extension subtract the selected spectral projection on the reservoir side, then add the complementary volume inverse of $-\Delta-1$ applied to twice the projected-off extension. On the other side use the full inverse. These operations change the conormals by bounded $L^2$ operators by the gaps and the same local estimates. The change of $t$ is supported away from all entries.

The compression of $2|D|$ on the unit plane disk with zero extension has bounded inverse on $L^2$, by the fractional difference form integrated against points outside twice the disk. Put $c_*=\langle 1,(2|D|_{\rm disk})^{-1}1\rangle>0$. Scaling its inverse to radius $a_i$ costs $O(a_i)$ in $L^2$. Thus the bounded remainder in (Z6) is absorbed, and $\|\gamma\|_2=O(\epsilon^2)$ since the right hand side has norm $O(\epsilon)$. Rescale $\gamma(Y_i+a_i v)=a_i G_i(v)$. The remainder in the equation for $G_i$ is $O(\epsilon)$ in unit-disk $L^2$ because all $r_i$ are fixed and positive. The conormal of $a$ converges smoothly on the patches by the cluster convergence and local boundary estimates. Therefore for frame component $k$,
$$
 \epsilon^{-3}\int_{i}\gamma\to-c_*r_i^3\beta_k(Y_i),
                \qquad \|\gamma\|_1=O(\epsilon^3).
$$
The remote $L^2(\Sigma)$ kernel is smooth in the entry variable. Applying it on $B_\eta$ gives convergence of the pair of modal conormals divided by $\epsilon^3$ to $\sum_i c_*r_i^3[-\beta(Y_i)]K_{B,i}$. Set
$$
                    r_i^3=b_i/(c_*m_i).
$$
Now choose $\epsilon=\epsilon_j$ sufficiently small for an additional error below $1/j$, for strictly embedded windows well inside the entry disks, and for control parameters and energy frame errors relative to the original reservoir below $1/j$. We may require $\epsilon_j<1/j$. Put $\alpha_j=\epsilon_j^3$.

## Z5. Removing the screens and all the handles

We detail this step because keeping a growing number of handles would not yield the claimed fixed topology. All limits in this paragraph are taken with the finite layout, tubes and windows fixed. Use product coordinate $\tau$ from 0 at the reservoir to 1 at the layer, exactly physical distance near the entry disks. First decrease each entry radius to $a_i-\delta$ and keep that section on $0\le\tau\le\delta$, stepping out to the full tube radius $\eta$ thereafter. Take interiors at step edges, with the ordinary smaller open disk continuing through the interface. The result has positive material in place of every residual screen, with piecewise smooth Lipschitz walls. It is a subdomain of the screened room and contains every compact subset eventually. Dirichlet convergence follows by the closure definition and compact tests. Restore the two-by-two system at each stage by Z1. More precisely before retuning one uses these convergence arguments with the previous controls frozen, then applies small additional changes on the same remote patch. The differential stays uniformly invertible, since in the initial window limit it tends to the reservoir differential and all subsequent changes can be as small as desired in their effect on that matrix.

Next add a thin **fluid** strip in every section covering the line segment from the first center to the last. Use in the small section width $\kappa$, in the large section width $2\kappa$, much smaller than every disk radius. Thus in each region the joint section is one disk topologically, the closure of the smaller inside the larger. Indeed the sections along the diameter have positive transverse interval lengths between the two extremities and piecewise smooth upper and lower boundaries with only transverse corners. Round these two-dimensional corners outwards by arbitrarily little preserving compact inclusion. This changes the geometry only within the product. The new room is still Lipschitz. At a step or terminal there is a plane and a transverse side, with corners of the section already rounded. It consists topologically of two balls joined by **one** product handle along one disk at each end. The step merely joins two solid cylinders along one disk, with a surrounding annular shoulder. The union is a ball. This follows also by taking each gluing disk on the boundary sphere to a hemisphere by a boundary homeomorphism, extended radially into the ball. Its remaining buried boundary is a disk.

As $\kappa\downarrow0$, with vanishing rounding, the added volume tends to zero. A bounded weak limit of the zero extensions vanishes outside the previous Lipschitz room almost everywhere by strong $L^2$ compactness and vanishing extra volume. It therefore belongs to the old zero-trace space. Recovery uses compact interior tests. Thus the spectrum and frames converge again and the same controls retune. Finally smooth the remaining buried edges away from the fixed collar and the control patch. Here are details ensuring that this last operation is allowed. On each compact collection of such corners there is a smooth vector field strictly transverse into the domain throughout a neighborhood of the nonsmooth set. Use inward directions of graph charts, restricted to smaller neighborhoods where each has uniformly negative product with every limiting exterior normal. Patch by a partition of unity, preserving the strict inequalities. Short flow lines make the boundary a Lipschitz graph locally. Use finitely many local positive-inside Lipschitz defining graphs and their partition sum, whose cutoff derivative errors vanish at the wall. The field derivative is bounded below on a smaller tube. Convolution preserves a positive lower bound by uniform continuity of the field and bounded gradients. Blend into the smooth defining functions away from the corners by a fixed cutoff, with arbitrarily small derivative error there. The zero sets move along the short flow lines by uniformly vanishing distances, giving homeomorphic rooms. Compact interior tests and weak support give Dirichlet convergence as before. Retune once more.

During each of these convergence arguments the domains coincide near the closed exposed face. For converging frames the conormals there converge in $L^2$ by the local $H^2$ estimate of Z2 on differences, since both modes and their equations converge in energy and $L^2$ respectively. Thus take the errors in these conormals over all replacements below $\alpha_j/j$, the additional volume and energy frame errors below $1/j$ and the control changes small enough for convergence to the original reservoir geometry on its fixed patches. This proves (Z1) and the asserted uniform adjacent gaps. The resulting rooms contain every compact subset of $S$ and $\Omega$ eventually, have extra volume outside those two parts tending to zero, and agree with $Q^0$ in a common neighborhood of $\bar\Sigma$ relative to the envelope.

For clarity the material $A_j$ is the open part of $O$ left after removing the closed room. The interior of the room lies in $x<0$, and its closure touches the mirror plane only at the seam. The remaining wall is its buried disk joined to $M\Sigma$, smooth including the seam by the fixed collar. These disks make a connected embedded sphere. The material is its bounded side. Its only boundary is this sphere, the open remainder is nonempty, bounded and locally on the correct side, so separation gives the assertion. Its exterior consists of the room, the exterior of the envelope and the shared open interface, hence is connected. The reflected body is legal, fills the entire room and has the corresponding disjoint room on the other side. There is no hidden common fluid. The two room volumes have a fixed positive lower bound. This verifies the physical geometry and both genus assertions.

There is a cross section in the middle of the product through which any interior path from a fixed ball of $\Omega$ to a fixed ball of $S$ must pass. Before the final smoothing it has a neighborhood with straight product coordinates, and the corners of the sections can be rounded there in exactly the same way for a whole interval of times. Leave that part unchanged in the last smoothing. Every point on the section is within $C_j\eta$ of the boundary, by the transverse widths and the Lipschitz constant of the product map fixed before $\eta$. This conclusion holds also at the added web. At the choice of $\eta$ impose $C_j\eta<\exp(-3M_j-j)$.

Let a flow from a fixed bounded connected Lipschitz reference room have length $L$ in the specified norm. Its endpoint and inverse are $e^L$-Lipschitz by the differential inequality for distances. The preimages of the two ball centers have distance at least $c e^{-L}$ from the reference boundary. They can be joined in the reference room with clearance at least $c' e^{-L}$. In finitely many smaller boundary graph charts move inward along the graph vertical to a fixed positive depth, with clearance bounded below by a fixed multiple of the starting clearance up to that depth. Cover the remaining compact core by finitely many interior balls and connect their centers by finitely many fixed interior paths. The transported path has clearance at least $c'e^{-2L}$. Comparison with the section proves the claimed lower bound eventually for every such fixed reference, including any fixed earlier member.

## Z6. Physical fields, including the actual interior blowup

Let $d_j$ be the unweighted distance to the trace pair space, comparable to $\sqrt{\Psi_j}$. By (Z1), $d_j\to0$ and the two-by-two matrix pairing the conormals with the data, divided by $\alpha_j$, tends to the positive definite Gram matrix of the two data. Independence follows also by Cauchy uniqueness on an open patch for any real projection of $Z$ vanishing there with derivative, since a nonzero real projection of $e^{iz}$ cannot decay at infinity. Exact zero of either loss is excluded by N1 and the housing test.

In each case take $u$ to be one of the two Robin solutions or the restriction of the actual total $U_{A_j}$. Write $t=u|_\Sigma$ and let $w$ be $u$ with its $L^2(Q_j)$ projection onto the entire doublet removed. Then $t$ is orthogonal to both real conormals by testing the equation with the two modes, and $w$ has the same trace and still solves the interior equation. Write $G$ for $g_1,g_2$ or $q$ respectively. The outward derivative of $u$ is
$$
 G+L t,\qquad L t=-Ct\quad\text{or}\quad L t=T\tilde t|_\Sigma .
$$
The latter follows by subtracting the actual envelope total and using the outgoing exterior solution, not an approximation to the exterior condition. In particular for the physical choice the zero-extended trace is in $H^{1/2}(\partial E)$ and its norm is bounded uniformly by $C\|w\|_{H^1(Q_j)}$. Indeed use the fixed collar and the zero trace on the buried arm. In quadrant coordinates straighten the two arms of $\partial Q_j$ into the two halves of a plane by a bi-Lipschitz change, use the ordinary full trace, and identify the zero half with the other exterior face in the corresponding straightened coordinates. Away from the edge only the usual trace estimate is needed.

Orthogonality of $t$ kills the omitted conormal terms, giving
$$
  b(w,w)=\langle t,G+Lt\rangle,\qquad
  \|\nabla w\|_2^2\le\|w\|_2^2+d_j\|t\|_2+C\|t\|_2^2.              \tag{Z7}
$$
Here N1 supplies the outgoing sign. The imaginary part gives $\langle t,Ht\rangle\le d_j\|t\|_2$ for the Robin choice. For the physical choice it bounds the outgoing flux of $U_{A_j}-Z$ by $d_j\|t\|_2$. This flux equals the squared $L^2(S^2)$ norm of the far-field difference divided by $16\pi^2$, by the radiation law and Green's identity.

We claim $\|w\|_{H^1(Q_j)}\le C d_j$. Otherwise normalize by its energy-space norm on a violating subsequence, writing again $w,t$ for the normalized quantities. In (Z7) and the flux bounds replace $d_j$ by a number tending to zero. Extend by zero within the fixed housing, which is allowed across the buried zero wall. These extensions are bounded in $H^1(D)$ with strong subsequential convergence in $L^2(D)$ and strong convergence of the traces in $L^2(\Sigma)$ by the fixed layer. The housing has Lipschitz charts, including the sector cut at the rim. In either case the limiting trace is zero by coercivity or by N1 injectivity for the fixed exterior. The weak limit is supported on $\bar S\cup\bar\Omega$ by vanishing extra volume. It has zero trace on the housing boundary (also on the plane since each extension does). Thus the limit restricts to $H^1_0$ on each of these two separated Lipschitz domains. Interior testing there gives the Helmholtz equation since compact subsets eventually lie in the rooms. Orthogonality to the reservoir doublet passes by strong convergence of the frames. Hence the limit is zero on both components by their complete spectra. Equation (Z7) now contradicts the normalization. This proves the claim.

It gives the Robin bound for $\Phi_j$, the asserted physical trace estimate and by N1 and mirror symmetry of $Z$ both far-field estimates. Finally let $a_k$ denote the coefficients of the removed physical projection. For any fixed smooth real test on the open exposed face, use a fixed smooth lift supported in the common collar. The conormal of $w$ paired with this test is $O(d_j)$ by its equation and the energy estimate. The exterior correction paired with it is also $O(d_j)$ by the full zero-extended trace estimate and bounded exterior map. Consequently
$$
       \sum_{k=1}^2\alpha_j a_k
            \big\langle f,\alpha_j^{-1}\partial_\nu e_{k,j}\big\rangle
                         =\langle f,q\rangle+O_f(d_j).
$$
Choose two such tests giving an invertible limiting matrix by independence. This proves $\alpha_j(a_1,a_2)\to(1,i)$. The real projections of this limiting pair all have length one as phase varies. Orthogonality to the real basis gives the lower bound in (Z2). Positivity and convergence of both losses permit successive simultaneous halvings by subselection. This completes the proof.



# Application with the new reservoir and new template. U3 supplies the initial exact reservoir in place of the earlier Z1 choice. Use the port mechanics and convergence proof of Z on these new domains. No separate existence assertion about an old reference geometry of Z is needed.

# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.

## U2. A reference outer envelope and a local solution at the seam

Start with the rotational central geometry of F, including the balanced cell of B in its scaled meridian and the rotational controls of J and M2. Change the two large spherical ends to spheres of radius $R_b=12$ in physical units with centers $(\pm R,0,0)$, taking $R$ fixed sufficiently large. This notation for the radius is independent of the small seam radius $b$. Keep the axial attachments by thin straight round tubes as in F2. At this preliminary stage the room between the two reflected walls is just a geometric template. There is no spectral condition on that room. Call the template $Q^0$. Its negative remote end contains the entire open radius-twelve ball, with attachment at the pole facing the origin. Fix the small physical tube radius after choosing $b$. The positivity, ordering and one-seam topology arguments of B4 and F2 use only separation and the smooth tube attachments and hold with this change of radius. In particular $Q^0$ is a ball with the two disk faces as in Z1.

We need the exterior normalization and a **local** second field pair. For the exterior the background with the two remote balls alone has $\Im(\bar C D_z)\ne0$ at zero for large $R$. Indeed the isolated fixed-radius ball has bounded outgoing response and bounded derivatives of that response near the origin of size $O(1/R)$ for incoming data on the ball bounded in smooth norms, by the boundary representation. Translation along the axis leaves the incoming $e^{iz}$ unchanged. Between the two balls the same estimates in the fixed size charts are $O(1/R)$, so the returned incident series is convergent by the bounded fixed-ball Dirichlet inverse. Hence $C=1+O(1/R)$, $D_z=i+O(1/R)$. The F3 proof of the local $T_b$-normalized exterior bounds and (J.4) thus holds, also for the higher coefficients of M2. Neither uses a Dirichlet spectral condition inside a remote ball. The tube-removal limit for the exterior is the same O4 argument at fixed $b$.

For the second pair use a small neighborhood $G$ in the **unopened** cell of B3, containing the seam and the initial pieces of its two walls. More precisely use the full rotational unopened cell, a meridian domain away from the axis times the circle, with Dirichlet data supported on the outer arc of the cell near the pole of B3. This is a local model with the very same graph as the template near the vertex. In meridian variables for the weighted equation (F.1) take the two data to be a fixed smooth nonnegative arc bump of integral one and this same bump times $\cos\theta$, respectively. These are data for this local comparison only. They are not incident waves. For the two angular sectors the solution is a positive weighted average before normalization of the kernels of B3, with weights given by the bump and arc measure. Divide each sector by its own leading coefficient, which is strictly positive by B3. Then the coefficient ratios are weighted averages as in B4. In scaled units the Dirichlet inverse on this cell is coercive uniformly for small $b$ by its small diameter in the meridian variables, the bounded potential and the nonnegative angular energy. Small real or complex perturbations supported at the seam preserve this inverse. The data on the arc are unaffected by these perturbations.

Use the product selection of M2, now replacing the final true chamber sectors in that **preliminary** selection by these local positive solutions. We detail why the same choices are available. The static comparison ratios, shifted fourth rows, radial response matrices (M.8), the two direct jets for fourteen, and all strict self-map margins are exactly as in M2. The taper into the artificial passage of the geometric template affects the isolated exterior comparison terms as before. Choose its width $\ell>0$ small, then take the fixed arc bump supported on a sufficiently short subarc about the pole, contained in that opening. The kernel continuity of B3 on the compact parameter family makes the local ratios approximate the centered ones as closely as needed, uniformly also as small $b$ varies. This replaces the weighted-average step for the actual sectors in M2. Then choose $b$ small and the tube radius sufficiently small depending on it. Brouwer gives the same initial error $O(b)$ in every prescribed finite angular norm for $\mathcal F_{12}$ of the **actual exterior paired with this local model**. The exterior is normalized by the same $T_b$ as in F3 and that matrix is frozen after selection.

The finite and infinite iterations M3 and N2–N5 apply to this pair of fields. Here are the precise substitutions.

* For the second field keep its normalized arc inputs fixed and permit the same invertible real basis matrix $B$ as in F5. The inverse just described, with local chart pullbacks and zero changes of the arc inputs, provides the uniform local energy, derivative and analytic bounds of F5. Compactness of the selected preliminary shapes and the fixed smooth arc bump put the two normalizations in bounded sets. The support of the subsequent graph changes is in a smaller vertex chart, with both the template and the local model using the **same** signed graph there. There is no end restoration in either problem. The exterior inverse is that of F3. Rotation in F6 takes the local arc data to their rotations, which use only the constant and first angular orders.
* For the derivative tests the arc lies outside the collar, and the Eulerian variation is zero there. The bulk estimate of G2 uses the ordinary zero-Dirichlet adjoint on this bounded cell, with the same local $H^2$ estimate by the right angle. There is no bordered multiplier or end term. The finite graph-jet derivative formulas and all transport tests therefore apply without change. For the high-pulse estimate in N3 the form changes act only on the local fields on $r<C\epsilon$; the ordinary coercive inverse gives the required $O(\epsilon^2)$ energy change directly. All scaled estimates are in the same fixed coordinates as in those proofs.
* The initial constants through M3 are uniform before the final choices of $b$ and of the tube radius by the preceding inverse, the compact-family argument of M2 and F3. The $O(b)$ starting error is thus small enough for M3. For N5 they can depend on this fixed pair. Take all changes small enough to keep the template geometry, the pressure directions and the scalar tests through grade twelve strictly in their neighborhoods.

We obtain a fixed smooth envelope $O$, with true exterior $Z$, and a fixed local physical pair $w$ on the chamber side of the seam. Here $w$ is obtained from the solved local weighted pair by dividing by $\sqrt{R_c}$ and applying $-T_b^{-1}$. It is a real pair solving $(\Delta+1)w=0$, vanishing on the two sides in a neighborhood of the circle, smooth to both sides and the corner. Its actual conormal on the exposed side and the true pressure $g$ of $Z$ agree to every order around the whole circle by K1. The envelope still has the fixed rotational remote ends, since for this preliminary solution all updates are confined to the seam. **No global room solution** has yet been asserted for $w$. In particular no continuation across the artificial outer boundary of the cell will be used.

For later use keep the smooth signed wall control giving this template relative to the initial rotational reference. It is supported in the central chart and vanishes through degree six. All the low data through degree eight used in the J and M1 pivots can be kept arbitrarily near their finite-grade solution values by the smallness choices of N5. For each further fixed finite grade choose the L3 tests at this reference $c$. The same choices work on a neighborhood in the corresponding finite angular norms.

## U3. Reservoir with an isolated even doublet

In the negative large ball put a concentric interior ball of radius $r_*$ of F2, sufficiently far from its outer boundary. Its first excited triplet at one has an orthonormal basis proportional on angular directions to $n_x,n_z,n_y$, with equal radial factors. Its Hadamard differential for $J$-symmetric deformations is onto the four coordinates of a real symmetric even block and an odd scalar. In fact the four products $n_x^2,n_z^2,n_xn_z,n_y^2$ are linearly independent on every open patch: a homogeneous quadratic polynomial zero there would vanish on an open cone. Choose four smooth speeds on a patch and its mirror with independent matrices. Use a small patch near the direction $-e_x$, leaving room for the entries below. The projection and inverse argument of Z1 or the bordered system of F5 permits a small prescribed diagonal change of the odd eigenvalue to $1+\kappa$ while keeping the full even block equal to the identity, for some fixed sufficiently small $\kappa>0$. Indeed project to the isolated cluster and use a mass-orthonormal frame by the positive inverse square root of its mass matrix; at the equal cluster the differentiated form is the Hadamard form. The finite inverse function theorem now applies. Thus the isolated doublet at one is the complete eigenspace, with one lower level and a positive adjacent gap. Three independent even-block controls in the same patch are retained, with derivative still invertible for the doublet.

Use three direction points on the upper hemisphere $n_y>0$ with $(n_x,n_z)$ of equal nonzero length and successive azimuths separated by $2\pi/3$, avoiding the chosen control patch. For example use azimuths $0,\pm2\pi/3$ and the same $0<n_y<1/4$. Their negatives of the conormal pairs of the two even modes positively span $\mathbb R^2$ on the original sphere and do so after the small control by local elliptic regularity. Flatten three very small disks there and their $J$-reflections, restoring the even doublet with the three remote symmetric controls. The small-graph and local derivative convergence proof of Z1 applies verbatim to these finitely many disjoint disks. In particular a tangent-plane cutoff has bounded second derivatives uniformly, and the energy-converging modes have uniform local $W^{2,4}$ bounds on those $C^{1,1}$ charts, giving convergence of the conormals. Choose the disks small enough. Denote the resulting smooth fixed reservoir by $\Omega$, the two even orthonormal modes by $u_1,u_2$, and their conormal pair by $\beta$. The required cone points at the reflected sites are identical by parity.

All these controls can be fixed with compact supports on a patch away from the disk connecting the mouths in U5. The deformed domain stays in a small $C^1$ neighborhood of the sphere, wholly inside the negative large ball. The region $D=O\cap\{x<0\}$ has much more room than $\Omega$. For example it contains three disjoint $J$-symmetric balls of radius $\pi+1/4$ inside the radius-twelve end with centers in $y=0$. Their distinct positive ground modes extended by zero give $\lambda_3^+(D)<1$ by min-max. This strict inequality persists under the later small changes. In particular the small maximal-housing obstruction of the earlier three-lobe construction has been removed.

## U4. Simultaneous local-field and remote-pressure approximation

Take a fixed $J$-symmetric layer $S$ along the entire exposed face in $Q^0$ as in Z2, with the unchanged two signed arms in a smaller neighborhood of the seam. Use smooth collars with the exact quadrant product near the seam, inward normal fibers away from it, sufficiently thin that the first Dirichlet level exceeds three and the reservoir is at positive distance. The layer keeps the whole collar up to a fixed positive depth. In its inner face use two small flat receiving disks exchanged by $J$, over a spherical sector away from the tube attachment. We can flatten those patches by arbitrarily small $C^1$ changes. The sector may be taken centered on a radial direction in $y=0$ at a nonzero azimuth close to zero but off the attachment, with the two disks at nearby positive and negative $y$ values. Denote a smaller upper receiving disk by $U$. On some fixed full seam neighborhood $S$ agrees with the local model in U2.

Choose a radius $a>0$ as small as needed inside this last neighborhood, and use the local chart radius $r$ there. Put $V_a=\{r<a\}\cap S$ and let $K_a$ be the compact part of the open exposed face with $r\ge a/2$, including everything outside the chart. Use a full transverse polar radius in the flattened quadrant, which is smoothly equivalent to the previous one on each annulus. The open remainder $S\setminus\bar V_a$ is connected for small $a$. For instance any excursion of an interior path into the deleted sector can be detoured just outside it on the connected cylinder of angular sections, inside the fixed product neighborhood. The two receiving disks lie on the boundary of that remainder.

For a smooth real input $p$ compactly supported on the upper or lower receiving disk let $W_p$ solve the homogeneous Helmholtz equation on $S$ at one, with boundary values $p$ there and zero elsewhere. For integer $s\ge0$ consider its image in
$$
            L^2(V_a)\times C^s(K_a),\qquad
                  (W_p|_{V_a},\partial_\nu W_p|_{K_a}) .           \tag{U.3}
$$
Here $C^s$ includes all derivatives on the face through order $s$ in fixed charts. We claim that for **any** smooth $h$ on the exposed face agreeing with $\partial_\nu w$ in a neighborhood of $\bar V_a\cap\bar\Sigma$, the pair $(w|_{V_a},h|_{K_a})$ belongs to the closure of (U.3), componentwise. This requires no extension of $w$ beyond its local seam neighborhood. Moreover an even target can be approximated by even inputs, by averaging after the following proof.

Let $R_S$ be the zero-Dirichlet inverse of $L=-\Delta-1$ on $S$. If a bounded real functional $(b_0,\ell)\in L^2(V_a)\times C^s(K_a)^*$ kills (U.3) for every input on even a single nonempty open subdisk of $U$, define an interior distribution $v$ by
$$
           v(F)=\int_{V_a} b_0 R_S F+
                            \ell(\partial_\nu R_S F|_{K_a}) .       \tag{U.4}
$$
This formula is continuous in a sufficiently high finite $H^q(S)$ norm of $F$, by the global energy bound and local regularity at the smooth compact part $K_a$. In the interior $Lv=b_0{\bf1}_{V_a}$ by applying (U.4) to $F=L\varphi$ with compactly supported smooth $\varphi$. Near the receiving disk $v$ is a smooth homogeneous solution up to the wall with zero trace. Here is a direct justification suitable for a distributional second component. Approximate $\ell$ on smooth functions by smooth densities supported on a slightly larger compact portion of the open face. Such approximants are obtained by a partition of unity in face charts, representing each functional on the finite list of continuous derivatives by measures via Hahn–Banach and the continuous-function representation theorem, and mollifying the measures with derivatives transferred onto the smooth densities. They are uniformly bounded on $C^s$ on that larger portion and converge on smooth data. The corresponding $v$'s are $R_S(b_0{\bf1}_{V_a})$ plus homogeneous Dirichlet extensions of the **negatives** of the densities by Green's identity. They are uniformly bounded in $L^2$ on a fixed neighborhood of the receiving disk because (U.4) on $L^2$ tests supported there is bounded by the local derivative estimates of the volume inverse on the distant compact portion. Interior and boundary estimates now give smooth convergence on a smaller disk neighborhood by compactness and distributional uniqueness. The outward derivative there pairs against the input $p$ as the negative of the original annihilating functional by Green's identity. It is therefore zero on the chosen subdisk. Boundary and interior uniqueness give $v=0$ on $S\setminus\bar V_a$.

To conclude, build a smooth test $\Psi$ on the closed layer with zero values on its boundary, equal to the relevant component of $w$ on a neighborhood of $\bar V_a$ and with normal derivative $h$ on $K_a$. Require $F=L\Psi$ to vanish to a prescribed order larger than $q+2$ on the boundary. Indeed start with the local field times a cutoff equal to one on a neighborhood of $\bar V_a$ and supported in the local patch. Away from a smaller such neighborhood extend the required correction of the first normal derivative on the smooth face and adjust successive higher normal Taylor coefficients in a boundary tube, using the nonzero pure second normal coefficient of $L$. This cancels the successive jets of $F$. All corrections vanish where the initial cutoff is one and the first derivative already agrees. The other face can be treated separately with zero prescribed correction of its first derivative. The changes are away from the rim, and near the rim $\Psi=w$ already has the required properties. These operations require only a finite Taylor polynomial with a normal cutoff.

Now $F$ is zero on a neighborhood of $\bar V_a$ and can be approximated in $H^q$ by smooth compact interior functions supported outside $\bar V_a$. Indeed delete a progressively thinner boundary strip, using the high-order boundary vanishing and the fact that the corner is avoided. Since $v=0$ on the open remainder, (U.4) annihilates this $F$. But $R_S F=\Psi$, so the same functional annihilates $(w|_{V_a},h|_{K_a})$. This proves the closure claim by Hahn–Banach. For the real pair use it separately on each component.

Finally take a cutoff on the exposed face between $\partial_\nu w$ at $r<2a$ and the actual $g$ at $r>3a$, using the fixed scaled profile in $r/a$. This defines a smooth even $h$ as above. For each fixed $s$ it differs from $g$ in $C^s$ by a quantity tending to zero as $a\downarrow0$, since their difference was flat at the seam and differentiating the cutoff costs only fixed powers of $a^{-1}$. We will use the closure claim at a **fixed** such $a$ for each desired accuracy, then make the approximation arbitrarily accurate. In particular convergence in $L^2(V_a)$ gives energy convergence on a smaller full corner collar by a cutoff energy estimate applied to the homogeneous difference with zero wall traces. This controls the whole local field, not just its pressure on an arc.



# Passing the simultaneous approximation through the actual internal room

## U5. A symmetric connected passage

Use the fixed layer $S$, reservoir $\Omega$ and local/remote target of U4. The following application of Z3–Z5 uses the observation space
$$
                    \mathcal Y=L^2(V_a)\times C^s(K_a)
$$
in place of the single $L^2$ conormal norm. All geometry changes in this part are at positive distance from the closed exposed face. The openings of the close approximations can be extremely small and their number need not be bounded.

The map (U.3) has a continuous point kernel on a compact receiving subdisk with values in $\mathcal Y$, smooth in the source point. For the first component this follows from the kernel construction in Z3 or the Dirichlet volume inverse tested on $L^2(V_a)$ and the distant conormal evaluated on the source disk. For the second component use the same local estimates at the source and observation, or the half-space subtraction of Z3. More explicitly a flat-patch unit point datum is realized by subtracting the cutoff Poisson kernel of $-\Delta+1$ on a half-space and solving the equation for the remaining residual. Its volume singularity $O(r^{-2})$ belongs locally to $L^{6/5}$, so this uses the $H^{-1}$ to energy inverse. Approximations to the point datum converge in this construction in energy on the remote patch. Higher regularity on $K_a$ follows by the smooth local homogeneous boundary estimates there. Smoothness in the source variable in the indicated norm also follows by applying the local inverse estimates to (U.4) on arbitrary unit dual tests, then Taylor's formula for the conormal near the source. We use only norm continuity and integration against smooth inputs, for which the subtraction already suffices.

Represent an approximating pair of even boundary data by a positive combination of the three vectors $-\beta(y_l)$ of U3 on the upper disk and the reflected combination on the lower one. As in Z3 a fixed linear right inverse and a sufficiently large positive multiple of a strictly positive null vector give positive smooth weights on a compact disk containing the data. The three directions need only span the plane as a positive cone, which holds on the fixed reservoir. By finite quadrature choose sites $Y_i$ on its flattened disks, sites $Z_i$ on the receiving disk, and weights $b_i>0$, all mirrored by $J$, so that
$$
                     \sum_i b_i[-\beta(Y_i)]K_S(Z_i)              \tag{U.5}
$$
approximates the chosen target in $\mathcal Y^2$ with any prescribed small error. Each $K_S(Z_i)$ denotes the whole observation of the scalar point datum there. Distinct locations on both sides are possible by arbitrarily small movements after choosing the finite quadrature, since its total positive weight is finite. The reflected entries have the same coefficients because the two reservoir modes are even.

We verify that the tube routing and the single-handle web of Z3 and Z5 can be taken $J$-symmetric. On the reservoir take a $J$-invariant closed disk containing all potential entry sites away from the control region near $-e_x$. One can use a rounded rectangle in coordinates $(\varphi,n_y)$ with $\varphi$ the azimuth of $(n_x,n_z)$, $|\varphi|<\pi$ covering all three indicated azimuths and with $n_y$ in a symmetric interval strictly inside $(-1,1)$. Use the transported chart on the small smooth perturbation of that sphere. On the receiving side choose a $J$-invariant disk containing both receiving disks, with its center in the symmetry plane. Both larger disks have a diameter in the fixed plane and two exchanged halves. The reservoir disk may be centered at the same slightly displaced radial direction as the receiving one, by changing its parameterization along the diameter. The original surface near that direction in the plane is still spherical, away from the protected patches and the flattened disks.

Join the disks by a product as in Z3. In this case the middle arc can be the unobstructed radial interval from the reservoir to the inner collar, in $y=0$ away from the axial attachment. Begin with disjoint normal collars of the two disks. Shrink within the collars by reflection-invariant contractions in disk coordinates, centered on the selected direction. Join the very small ends by a thin tube around the radial interval with one frame vector in the $y$ direction. The terminal parameterizations in the shrinking collars can be made linear on the joining scale by the $C^1$ small interpolation to the differential in rescaled coordinates. The frame signs in the charts can be chosen consistently at the outset. These changes commute with the reflection. This gives an embedded product entirely inside the available interspace except at its ends, which are exactly normal near the flat site patches. The reflection on the parameter disk is reflection in a diameter.

Place the parameter sites on the **perpendicular** diameter in symmetric pairs. On the upper half disk apply the site-moving construction of Z3 in its interior, and on the lower half perform the mirror motions. The finite set can be moved by interior flows avoiding the other sites, with supports clear of the diameter fixed by $J$. The two disk maps at the ends can be interpolated through these isotopies, constant near the ends. The local disk coordinate changes to prescribe isometries on sufficiently small site patches can likewise be mirrored. Thus all the tubes of small common parameter radius $\eta_p$ have straight round ends in physical charts. The joining web in Z5 runs along the site diameter and can pass across its center. Reflection reverses this diameter and preserves the web. Section corner roundings can be chosen in mirrored pairs; the edge smoothing by transverse fields and convolution can use a $J$-invariant partition and symmetric kernel. The three remote tuning directions are disjoint from this product and all shape operations respect $J$.

## U6. Spectral and observation passage to actual smooth rooms

We spell out the dependencies of the transfer. Use $B_{\eta_p}$ equal to $S$ and the attached thin tubes closed at the reservoir ends as in Z3. With this layout fixed, for sufficiently small $\eta_p$ the Dirichlet level there is above two by the compactness and vanishing-volume proof of Z3. Its point-datum kernel $K_{B,i}$ at the entry center $Y_i$ has the two observation components of $\mathcal Y$. The normalization masses $m_i>0$ of (Z5) still satisfy
$$
                    K_{B,i}/m_i\ \longrightarrow\ K_S(Z_i)
                                       \quad\text{in }\mathcal Y .  \tag{U.6}
$$
Indeed that proof uses the normalized nonnegative traces at the receiving mouths. The source mouth has all but $O(\eta_p^3)$ of the normalized mass, with constants allowed to depend on this finite layout. Its restriction to $S$ is given by the point kernels integrated against these traces. Norm continuity into $\mathcal Y$ proves (U.6). The passive-mouth estimate uses only the fixed layer gap with the fiber bound, the positive small-tube form, the trace inequality on the fixed layer and separated-patch conormal estimates, so it is unaffected by the additional observation. In particular this argument does not assume a lower transmission rate. The masses of a mirrored pair agree.

Choose the window multipliers $r_i^3=b_i/(c_*m_i)$ as in Z4. After fixing the tube radius make the openings of radius $\epsilon r_i$ and retune the complete cluster by the three symmetric reservoir controls. The controls act on a genuinely isolated **even** doublet, with the odd gap already fixed in U3. The form, contour and derivative proof of Z1 works on that two-dimensional block, and convergence of the complete neighboring spectrum by the screened-domain argument of Z4 rules out any odd arrival. The full limiting one-eigenvalue space of the separated problem is the reservoir doublet since the other component starts above two. Thus at each step sufficiently small windows and the exact retuning give the full doublet with the indicated parities and adjacent gaps.

For clarity, the treatment of resonances here needs the exact complementary operator in (Z6). It splits off the projection of each room mode onto the **isolated reservoir cluster** near one, uses the extension orthogonal to that cluster on the reservoir, and uses the ordinary nonresonant extension on $B_{\eta_p}$. The flat entry multiplier for the sum is the compressed $2|D|$ plus the uniformly bounded $L^2$ remainder at fixed layout, so the limit of the mass on each window divided by $\epsilon^3$ is $-c_*r_i^3\beta(Y_i)$ as in Z4. The $L^1$ size of the common traces is $O(\epsilon^3)$. These statements concern the openings and the isolated cluster only; no target norm enters their proof. Integrating the remote kernel, now continuous in $\mathcal Y$, gives the corresponding observations divided by $\epsilon^3$ converging to the sum with these weights and $K_{B,i}$. Equations (U.5)–(U.6) therefore apply with normalization $\alpha=\epsilon^3$ for this stage. The orthonormal frame is the projection and mass normalization of the reference pair on the reservoir. If instead one uses the interior moment rule of F5 with the limiting reference moments, the two frames differ by a matrix tending to the identity. We will keep the initial orthonormal pair and use **their own** moments in the subsequent chart.

Remove the screens, add the thin web, and smooth the remaining edges as in Z5 with the symmetry of U5. Each modification can be made arbitrarily small in volume and in its effect on the complete spectral data and the observations at fixed previous parameters. Specifically the compact-interior and weak-support recovery arguments of Z5 give strong energy convergence of the frames after extension and restoration of the exact spectral constraints. In an unchanged collar of the exposed face the difference solves the homogeneous equation, so local estimates give convergence in $C^s(K_a)$ of the conormals, and also convergence in $L^2(V_a)$ of the fields. Take these errors as small as desired compared with the fixed chosen $\alpha$ before moving to the next stage. The short positive-thickness steps replacing the screens and the symmetric web yield the same topology as Z5: the whole product section is a disk after filling in a thin band on the diameter, joining the two balls along a single product of disks with an interval. The chamber is a ball with its remaining buried face a disk. All other boundaries are smooth, the collar is fixed, and $Q$ meets the plane only at the original seam. Removing the closed chamber from the open envelope leaves a connected material with the single smooth sphere wall made of the buried disk and the opposite exposed disk. The exterior joins the connected chamber to the exterior through the shared open interface as in Z5. This proves the physical topology including absence of a hidden common fluid.

The resulting conclusion for **fixed** $s,a,h$ and arbitrarily small tolerance is as follows. There are actual smooth rooms $Q$, with a complete orthonormal even pair $e=(e_1,e_2)$ at one and a number $\alpha>0$, for which
$$
                 \|(e/\alpha-w)|_{V_a}\|_{L^2}+
                       \|\partial_\nu(e/\alpha)-h\|_{C^s(K_a)}
                                       \quad\text{is arbitrarily small}. \tag{U.7}
$$
We may require $\alpha$ arbitrarily small and all spectral and geometric convergence properties above to any fixed accuracy. In particular the three-control derivative stays uniformly invertible, since the normalized frames converge to the fixed pair on the reservoir controls and the latter have independent derivatives. The unnormalized eigenfunctions have energy of order $O(\alpha)$ in a smaller full collar about the seam, by (U.7) and the cutoff energy estimate there, with constant independent of the particular thin geometry at this fixed $a$. We have **not** asserted that their normalized global energies are bounded.



# Exact seam correction while retaining the global pressure approximation

## U7. Uniform local variation bounds independent of the passages

Fix $s,a,h$ as in U4, and consider a family in (U.7) with errors tending to zero and $\alpha\downarrow0$. At this step uniformity means uniformity in the whole sequence of internal passages and weights at these fixed local and remote observation sets. We work on smaller fixed collars of the seam inside $V_a$, with the graph supports well within $r<a/4$. Use the common scaled coordinates of F1. For simplicity increasing $s$ or a fixed chart regularity index always means a new finite accuracy requirement before selecting a member.

On each initial exact chamber use the unnormalized orthonormal modes $e_i$, and fix two smooth interior tests supported well inside $\Omega$ giving a uniformly invertible pairing with that pair, by the energy convergence to $u_i$. The tests can be even, and are disjoint from all controls. The bordered problem of (F.7) now uses two tests and has a uniformly bounded inverse in energy units by the same complete-gap proof, since all rooms lie in a single bounded housing and the two neighboring gaps are uniform. For the physical frame use the fixed moments of $e_i$ on the corresponding initial chamber. The test-normalized solutions $P_i$ are related to it initially by uniformly bounded invertible matrices. In the chart at a varied graph the constant test moments are held fixed. We compare in the normalized units
$$
       W_E=\sqrt{R_c}\, T_b(\Re Z,\Im Z)^{\mathsf T},\qquad
       W_Q=\sqrt{R_c}\,B(-T_b)\,(e_1,e_2)^{\mathsf T}/\alpha ,
                                                                    \tag{U.8}
$$
where $B$ starts at identity and $e$ from now on denotes its continued frame before division. Thus the physical pair to be used at the end is $T_b^{-1} B T_b e/\alpha$. This leaves the physical exterior unchanged. All fixed $b$ factors, including both norms of the matrix, are harmless in the following estimates.

Use the three symmetric controls of U3 to preserve the complete doublet. They change only the buried surface in the negative half of the housing, with a reflected change for the other material. None affects the true exterior of the union. The symmetric two-by-two matrix of (F.8) has uniformly invertible derivative in those three variables by U6. A central chart perturbation $H$ in the indicated fixed supports satisfies, for the retuning parameter increment $\tau$,
$$
               |\tau(H)|\le C\alpha^2\|H\|_{C^1}.                  \tag{U.9}
$$
The estimate holds on a small fixed complexified chart ball too. Indeed the variation of the form is supported near the seam where the local energy of both unnormalized $P_i$ is $O(\alpha)$ by (U.7) and Caccioppoli. With the control variables frozen, the bordered inverse first gives an $O(\alpha\|H\|_{C^1})$ global energy change in those modes. Integrating (F.8) then gives an $O(\alpha^2\|H\|_{C^1})$ matrix change. Since the inverse, shape derivatives in the fixed charts and control derivative inverse are uniformly bounded, the contraction proof of F5 gives (U.9). The perturbed spectrum remains the complete isolated pair by the same form bounds. Parity is preserved.

For $\widetilde e=e/\alpha$ with fixed interior moments after this scaling, the change of the pulled-back frame in the global energy norm satisfies
$$
               \|\widetilde e(H)-\widetilde e(0)\|_{H^1}
                                     \le C\|H\|_{C^1}.             \tag{U.10}
$$
Indeed its central form forcing uses only the bounded local energy. Its remote forcing uses the global $O(1/\alpha)$ bound multiplied by (U.9). Inverting the bordered problem proves the estimate. This does not bound the global energy of $\widetilde e(0)$ independently of $\alpha$. The separate basis matrix is applied after the solve. The pressure change from a small basis increment is bounded in the remote observation norm by (U.7) and (U.10), since the initial normalized pressure is bounded there. For changes of the fixed-moment pair, (U.10) gives the same remote pressure control by local homogeneous estimates on the fixed unchanged collar of $K_a$. The chart extension of the near-seam motions may be supported away from $K_a$, and the remote controls are in the buried reservoir. For the exterior use the ordinary local estimates of F3 at fixed $b$, without any of these internal changes. Thus the true remote pressure discrepancies stay arbitrarily close to the original ones for sufficiently small changes of the central graph and basis.

All coefficient, conormal derivative and weak estimates of K used on this central collar are uniform in the room family of U6. These bounds permit arbitrarily narrow internal passages. For the unnormalized derivatives at an annular scale, the Hadamard pairing at the seam uses the two bounds $O(\alpha s')$ on the two unnormalized test conormals at distance $s'$ from it, by E and the local energy bounds. Hence the control derivative estimate in G2 gains $\alpha^2$ in place of its exponential factor, beating the $1/\alpha$ normalization, including the logarithmic factors of K2. The remaining G2 proof uses the local adjoint and $H^2$ bounds on the fixed scaled collar. The local inverse bounds follow from the bordered inverse just proved, and the exterior inverse is independent of the internal changes. For K4 the analytic estimates of the normalized pair come from (U.10) and the bounded baseline local energy on a slightly larger collar. All finite extraction and singular-test arguments are local there. This supplies the uniform constants at any fixed finite working order.

## U8. Angular tails without rotating any of the interior passages

A global rotation argument on the complicated room geometry would not give a uniform complex strip. Instead take the **actual** graph to be trigonometric of bandwidth at most $M$ just on a smaller signed collar. This is implemented in U9. Use the flattened coordinates $(U,V,\theta)$ of the corresponding local quadrant. For real $\zeta$ apply the change
$$
               (U,V,\theta)\longmapsto
                    (U,V,\theta+\zeta\chi(U,V)),
                                                                    \tag{U.11}
$$
with a fixed cutoff one near the edge and zero before the end of the trigonometric chart. It is the identity on the support of the interior tests, on the outer radiation sphere and near every port. It preserves the sides of the flattened quadrant. In the pullback variational system this is an actual reparametrization of the same problem. In the core the field and the graph in the local coefficient extraction are translated by $\zeta$ in $\theta$.

On $|\zeta|<c/M$ the transformed forms depend analytically on $\zeta$. Indeed the Jacobians of (U.11) are explicit, while the angular dependence in the original local charts enters through the trigonometric graphs and their derivatives, the smooth angular frame and rational functions of the chart Jacobians. Analytically continue the real formulas, including any bilinear metric factors. In the low norm the difference from the initial coefficients is $O(c)$ by the trigonometric maximum estimate followed by Cauchy's estimate in the shift variable. The Jacobians therefore stay nonsingular, and the bordered and radiation inverses are uniformly bounded. No complex reparametrization outside the indicated chart is needed. Since the form difference is local, on the normalized frame it uses only the bounded local energy in (U.10). This proves a uniform energy bound in the core for the pulled-back solutions on the complex disk. Field extraction there uses E on the shifted graph. All fixed higher graph norms remain bounded with fixed factors on the core by the same trigonometric estimate, and K4 gives polynomial coefficient bounds if the higher norms were polynomial. The transition annulus of (U.11) needs only the low forms estimate for this argument.

For each real angle evaluate the extracted coefficients at it in the transformed problem. On real $\zeta$ these are precisely the original coefficients at the shifted angle, by covariance on the core. The holomorphic disks agree on overlaps by this equality on real intervals. This proves the full strip and Fourier-tail assertions of F6 in this localized setting, with constants independent of the internal controls. In particular no symmetry of the holes under rotations about the axis has been used.

## U9. Correcting the actual fields

We show that at any fixed desired face order $s$ and tolerance $\delta>0$ one may attain the entire seam conclusion of U1 while $\|f_j\|_{C^s}<\delta$. Graph closeness to the smooth reference envelope in U2 and convergence in the elementary geometric and spectral assertions of U6 may be required to any finite tolerance. We use the following continuity observation. If on a fixed quadrant tube the real fields with homogeneous wall data converge in local energy after pullback, the graphs converge in sufficiently many fixed derivatives, and the actual expansions are ordinary polynomials through a fixed degree $n>s+2$, then the conormals converge in $C^s$ on a smaller closed tube up to the edge. Indeed E gives convergence of the coefficients and uniform remainder bounds with the required differentiated estimates, using the finite graph order required there. Near $r=0$ a derivative of total order $s+1$ costs at most $C r^{-s-1}$ in the annular estimates, so the remainder can be made uniformly small by cutting to a smaller radius. On the complementary compact smooth patches use the ordinary local estimates. This argument gives continuity also for a fixed finite family of paired local fields with a chosen signed graph and the two different quadrant orientations. It does not require the intermediate nonmatching fields of an iteration to have log-free high derivatives.

Choose $a$ sufficiently small in U4 so the reference pressure difference $\partial_\nu w-g$ in $r<3a$ and the cutoff change $h-g$ both have $C^s$ norm less than a sufficiently small fraction of $\delta$. The limits at this stage are on a **fixed** layer of positive thickness. Take a large finite even grade $n\ge12$, with $n>s+2$ and so large that $n-5$ exceeds the finite working graph orders needed for the preceding continuity observation, the requested finite closeness and the already selected low pivots. The reason for $n-5$ is that the next new grade $m=n+2$ in N5 has arbitrarily small cost in $C^{m-7}$. All high scalar pivots through this finite grade are selected at the fixed reference as in U2.

Choose increasingly accurate rooms from U6. In a smaller seam collar the normalized field in (U.8) at $B=\operatorname{Id}$ converges in local energy to the weighted pair of U2, by Caccioppoli on $V_a$. Since the graph is fixed there, all required extracted coefficients tend to the corresponding ones of that local solution by E. In particular the true initial $\mathcal F_n$ discrepancies tend to zero in every required fixed finite angular norm. The reference discrepancies of U2 are exactly zero, not errors in a formal local power series. Estimates U7 give uniformity in the chart variations around this sequence.

Take a large starting angular index $N_{\rm in}$. On a small fixed central collar replace the original signed graph by its angular truncation at $\lfloor\sqrt{N_{\rm in}}\rfloor$, using a fixed radial cutoff to join it to the original before $r=a/4$ in ambient charts. The real graph change has size smaller than every inverse power of $N_{\rm in}$ in each fixed finite norm, since it is the truncation of the fixed smooth reference graph in U2. It preserves the six fixed jets. Use the actual three-control retuning on this change. By U7 and the corresponding uniform coefficient bounds, it costs arbitrarily high inverse powers also in the current $\mathcal F_n$ residual. Choose the approximation (U.7) sufficiently accurate for each given $N_{\rm in}$ so that the combined initial error is within the prescribed finite power threshold of M3. Equivalently use a sequence with (U.7) decreasing faster than all inverse powers of the chosen starting indices.

Apply the finite-grade iteration in the last paragraph of M3 on the trigonometric subcollar, restricting all later controls to a yet smaller one. Estimates U7 replace F5 and U8 replaces F6. The trigonometric subcollar is common throughout the iteration, since the new moment and jet updates have finite angular bandwidth and compact radial supports. All required constants and subcollar choices were available independently of the narrow interconnections. The correction has arbitrarily small cost in the prescribed finite working norm and the frame. We obtain an actual smooth chamber and actual exterior with
$$
                              \mathcal F_n=0                       \tag{U.12}
$$
on the entire circle, without changing the illumination. In the limit of the increasing starting indices the resulting normalized pair still converges in local energy on $r<7a/8$ to the reference pair by (U.7), Caccioppoli and (U.10). The actual exterior fields converge to the reference exterior by continuity of its inverse. Their graphs converge in the required fixed derivatives. At the endpoint of each finite-grade solve the expansions are ordinary through $n+1$ by K1, so the continuity observation applies on $r\le3a/4$. The remote pressures on $K_a$ remain close to the prescribed $h$ and the initial true $g$ by U7. As $K_a$ overlaps the smaller local collar, the comparison is on the **entire face**. Thus by the choices in the first paragraph and sufficiently accurate approximation and correction, the endpoint error in $C^s$ is strictly less than $\delta$ with room to spare.

At this point fix one finite member and its positive clearance, chamber and spectrum. The simultaneous approximate conclusion is strict and can be kept by sufficiently small changes in fixed finite orders provided (U.12) is maintained at the next endpoints. We pass to the positive analytic and all-order version in U10. No uniform bound in the geometry of this next approximation is needed across different choices of $s,\delta$.

## U10. Positive analytic arm and all remaining orders

Use the transfer proof V1–V4 with the following changes.

* The reference needs to be rotational only on the positive arm and a short central continuation across the seam. In fact the positive geometry so far is the smooth rotational outer template of U2 with central graph changes supported in the seam chart, including the local correction of U9. Use the analytic approximation of its rotational starting surface as in V1. On the negative side join the approximation back to the given signed wall inside a short fixed collar. The old smooth scalar target represented as in V4 includes all preliminary graph changes there. The approximation of the negative scalar must agree to all orders at the seam; it can be cut off and joined to the original displacement inside this short collar since only their common jets are prescribed. The true internal reservoir and passage charts away from the collar require no approximation.
* The exact retuning uses **only** the three buried controls on $\Omega$. Their derivative is still invertible. They do not affect the exterior wall. At this fixed finite member, any new small global positive-arm movement and corresponding short negative collar movement can be pulled back by ordinary extensions in its tubular charts with fixed supports off the interior tests. The implicit inverse argument of F5 now has finite constants which may depend on this member, including its fixed positive $\alpha$. The resulting analytic estimates for the high pulse in N3 are still valid: V3 uses the core energy bound on the initial fields and the rapid real tail decay away from that core. The end correction now concerns only these buried supports. Weak derivative estimates for the true graph are unchanged by the exponentially small parts outside the collar as in V2.
* Use U8 instead of global rotations. In the fixed analytic reference parameterization the input scalar and the end-free meridional shifts on the central chart have the finite angular band of V. The coefficients of the actual flattened pullback for real angles are analytic substitutions of them and the rotational reference functions. Thus their complex shifts and derivatives in the **core** have the same estimates as in U8. The cutoff can lie entirely in the trigonometric part on both sides, avoiding the fixed negative-side interpolation to arbitrary smooth geometry. In N4 the smooth background truncation on the negative side can also be made with this fixed cutoff, always equal to one on a common smaller tube. To specify this unambiguously, represent changes over a fixed negative reference agreeing with the rotational one on that tube. Truncate the current smooth scalar there and join it back outside by the fixed cutoff each time. The errors are superpolynomially small in all required real norms. Keep the signed jets equal by using precisely the same angular truncation on the positive scalar. A fixed still smaller tube contains the supports of the negative profiles. On the whole positive arm use the absolutely convergent component series of V3. The spectral retuning on the remote buried support can remain unrotated.

Start V4 now at the finite grade $n$ of U9 instead of grade twelve, with bounded fixed norms as high as needed. The witness at the straight tube level in V4 uses only the positive wall and survives since no spectral control acts there. The initial analytic approximations approach the fixed smooth output of U9 to the necessary inverse-power accuracy, and the finite correction at this grade is small in all the selected finite norms by the last paragraph of M3. At its endpoints (U.12) holds, so pressure closeness persists by U9. Fix that representation and use N2–N5 for every further even grade, with the analytic profile estimates of V and the substitutions just given. The costs in the fixed norms for pressure and shape closeness can be made arbitrarily small, because the initial grade $n$ was chosen with $m-7$ sufficiently large from the next step on. The passage to the limit preserves all rows, the analytic open face and (NC1), the nonrotation witness, the doublet and the prescribed strict $C^s$ comparison. The true fields have been recomputed for the actual summed geometry after each change.

Taking $s=j$ and $\delta=1/j$ for successive $j$, require in addition convergence to the original smooth template of U2 in the face charts through order $j$. Require the further perturbations of the internal spectrum, frames and room volumes relative to U6 to tend to zero. This is possible first by the uniform estimates and small corrections of U9, then by the fixed-member smallness choices in this step. For the continued unnormalized frames the variation can be made small in energy by the same argument as (U.10) or by ordinary continuity after fixing the member. Geometric support and the end controls of U6 remain at positive distance from the fixed exposed layer near its outer boundary. The low-norm perturbations preserve a collar of common positive depth in appropriate nearby charts. The doublet conormals and the actual exterior pressures satisfy (U.1)–(U.2) by N5. We may and do arrange $\alpha_j\to0$ with
$$
    \alpha_j(v_{1j},v_{2j})\longrightarrow (u_1,u_2)
                      \quad\text{strongly in }H^1
                      \text{ after zero extension}.              \tag{U.13}
$$
Indeed the initial unnormalized orthonormal frames have this property in U6 and the chosen frame changes can tend to identity by the small correction bounds. For small spatial diffeomorphisms use strong continuity of changes of variables on a fixed limiting $H^1$ function by smooth approximation and the uniform operator bound of bi-Lipschitz maps. The sequence has the support convergence of Z5 to $\bar S\cup\bar\Omega$, with every compact subset of their interiors eventually included, after the small geometric corrections described above. One can impose this latter property directly by keeping each modification sufficiently small on a finite compact exhaustion at its step.

## U11. Robin, physical exterior and normalization

We supply the estimates for the varying envelopes in addition to the pressure comparison. Write $d_j=\|f_j\|_{L^2(\Sigma_j)}$. For each Robin solution subtract the corresponding resonant mode in (U.1). Its boundary input error is the corresponding component of $-f_j$ and the removed mode has zero value. The imaginary part of the energy identity in (1) thus gives
$$
                  \Phi_j\le c_0^{-1} d_j^2                         \tag{U.14}
$$
when the imaginary part of the impedance dominates $c_0\operatorname{Id}$. This also follows from the positivity formula for $V$ with the error as data.

For the actual physical field $U_{A_j}$ set $t=U_{A_j}|_{\Sigma_j}$ and subtract from its restriction to $Q_j$ its $L^2(Q_j)$ projection onto the full complexified doublet. Denote the remainder by $z_j$. Its trace is $t$, zero on the buried side. Green's identity gives orthogonality of $t$ to both real conormals in (U.1), including their full values before subtracting $g_j$. The exterior difference $U_{A_j}-Z_j$ is the outgoing solution with trace $\widetilde t$ equal to $t$ on $\Sigma_j$ and zero on the opposite face. The zero extension has $H^{1/2}$ norm bounded by $C\|z_j\|_{H^1(Q_j)}$ uniformly by the fixed collar and quadrant argument of Z6. Write $T_j$ for the outgoing Dirichlet to normal derivative map into the exterior, and $q_j$ for the complex pressure. Using the common direction of differentiation, the energy identity of Z6 gives
$$
 \begin{split}
 \|\nabla z_j\|_2^2&\le
       \|z_j\|_2^2+d_j\|t\|_2+C\|t\|_2^2,\\
       0\le\Im\langle\widetilde t,T_j\widetilde t\rangle
              &=\frac{\|F_{A_j}-F_{O_j}\|_{L^2(S^2)}^2}{16\pi^2}
                                                \le d_j\|t\|_2 .
 \end{split}                                                       \tag{U.15}
$$
The bracket is conjugate-linear in its first entry. The part with $q_j$ is bounded by $d_j\|t\|_2$ by orthogonality. For the real upper bound of the exterior map one can use the following uniform form proof. Pull back the truncated exterior problems to the fixed limit charts. The two corner faces are identified by the exact small quadrant changes extended to ambient maps and the other faces by tubular charts, with small Lipschitz norm of the displacement and no change near the truncation sphere. The bounded trace lifts and outgoing inverse thus stay uniform by the form perturbation argument. The exterior operators converge in $H^{1/2}\to H^{-1/2}$ norm in the pairing using the transported measure by the weak form. The map from bounded incoming boundary traces to truncated fields in $L^2$ is compact for the limit and the operators into this space converge by the same argument. In particular its norm on a trace $f$ is at most $\varepsilon\|f\|_{H^{1/2}}+C_\varepsilon\|f\|_{L^2}$ uniformly: otherwise normalize to unit $H^{1/2}$ norm and extract a weak limit with zero $L^2$ trace, contradicting compactness. Green's identity gives the real part of the exterior pairing bounded above by the mass minus gradient energy on the truncated exterior since the outer sphere operator has nonpositive real part. The trace estimate back from that energy controls the $H^{1/2}$ norm. Absorb the small term to obtain the uniform upper bound by $C\|f\|_{L^2}^2$ used in (U.15).

It follows as in Z6 that $\|z_j\|_{H^1(Q_j)}\le C d_j$. Here are the limit arguments explicitly. If the estimate failed normalize the violating subsequence to unit $H^1$ norm, replacing $d_j$ in (U.15) by a sequence tending to zero. Use zero extension in the housing $D_j=O_j\cap\{x<0\}$ across the buried zero face and identify these housings with the fixed limiting $D$. Such maps can be chosen close to identity in Lipschitz norm. Near the circular corner one can use a graph chart fixing the plane and changing the meridian radius by the small difference of the two graphs in the axial variable, with fixed cutoffs. Elsewhere use the tubular charts. These may be kept equal to the identity on compact interior subsets away from the changed boundary neighborhoods as needed, or one may use tests in the original coordinates. Compactness gives a weak energy limit with strong volume $L^2$ convergence and strong $L^2$ trace convergence. The boundary trace extended by zero to the opposite exterior face is bounded in $H^{1/2}$ in the exterior charts and has the same strong $L^2$ limit there. The latter follows also by identifying the faces by their own uniformly convergent smooth charts. The far-field maps converge in operator norm from $H^{1/2}$ traces, by the truncated inverse and the representation on an unchanged enclosing sphere. Thus the normalized flux bound implies zero limiting far field, hence zero limiting trace by Rellich and exterior uniqueness. The plane trace of the zero extension into the housing is already zero almost everywhere.

The limit is supported on $\bar S\cup\bar\Omega$ by the volume convergence. Its restrictions are in the zero-Dirichlet spaces of these separated Lipschitz sets by zero extension across the housing boundary. Compact interior testing gives the Helmholtz equation there. The layer has no eigenvalue at one, and (U.13) gives orthogonality to the **entire** reservoir doublet, hence the limit vanishes. The first inequality of (U.15) contradicts normalization. This proves the estimate. It also covers any subsequence with $d_j=0$ by the same argument or by the exact gluing result. Therefore the physical far fields tend to those of their respective envelopes, and the mirror differences tend to zero by symmetry. The convergence is in every fixed angular derivative norm by the trace bound and the fixed enclosing sphere representation.

Finally represent the removed projection of the physical field as $a_{1j}v_{1j}+a_{2j}v_{2j}$. Pair the conormal identity on two fixed smooth transported tests compactly in the open face, chosen with linearly independent pairings with the two limiting pressures. Such tests exist by the pure-wave independence in Z6. The conormal of $z_j$ on them is $O(d_j)$ by the homogeneous equation and fixed collar lifts; the exterior correction has the same estimate by the trace bound. The two columns of the resulting matrix converge to the two observations of the true pressure pair by (U.2), hence are invertible. Thus $(a_{1j},a_{2j})\to(1,i)$. Equation (U.13) and the estimate for $z_j$ give, uniformly over real phases,
$$
              \alpha_j\|\Re(e^{i\phi}U_{A_j})\|_{L^2(Q_j)}
                                     \longrightarrow1 .            \tag{U.16}
$$
This proves Theorem U. The divergence in (U.16) is compatible with (U.2) and (U.15); taking a limit of these chambers does not give an exact physical pair.

## U12. Scope of the improvement

The same actual pair at each step has log-free true exterior, exact complete pressure jets at the seam, analytic open arm, a complete even doublet at one and small open-face pressure error in an increasing number of actual derivatives. In particular no fixed open cap retains a pressure or far-field gap of the type at the isolated end of F2. The bounded positive collar and spectral gaps identify the remaining loss of compactness with a different part of the geometry. The separated reservoir and the layer in the limit communicate through passages of vanishing clearance. One must still obtain exact vanishing in (U.1) on a **single** legal member or prove that this is impossible. Neither the superimposed edge and pressure conditions nor the convergence of the physical far fields supplies that last step.


# A finite pressure slab inside a large sound-soft sphere

## SP1. Statement

Take the original unit wave number and coefficient-one incident plane $p(X)=e^{i d\cdot X}$, $d=e_z$. Let $U_R$ be the true total for the sound-soft sphere of radius $R$ centered at the origin. The letter $R$ in this chapter always denotes a **large physical radius**. The statement is local near a cap, and is used in CI for approximating satellite caps. No angular order is used as a separate incident wave.

Fix **any** $D\ge1$ and $P\ge1$. Let $\mathcal A$ be a nonempty open subset of the sphere of directions, with closure contained in
$$
                   -1/(2D)<d\cdot\omega<-1/(4D) .              \tag{SP1}
$$
For example take a small region with $\omega_x<-1/2$ and $\omega_y>1/3$, away from both the attachment and the axis of a negative satellite. For every sufficiently large $R$ there exists $\omega_R\in\mathcal A$ such that the actual total admits a Helmholtz continuation inward and
$$
  |U_R((R+s)\omega)|\ge c_D |s|
       \qquad(-D\le s\le0,\quad |\omega-\omega_R|\le P/R),       \tag{SP2}
$$
with $c_D>0$ independent of $R$. A translation of the sphere along the $x$ axis has exactly the translated field because the prescribed incoming plane is unchanged.

The point is that $D$ need not be small compared with the wavelength. The proof uses the exact outgoing radial factors, approximation of their action on the specified incident trace, and then a choice of patch on which the approximation is strong in physical coordinates.

## SP2. Exact normal transfer

Use the orthogonal decomposition by spherical harmonics on the **unit** sphere. Write $P_n$ for the projection at degree $n$, so the eigenvalue of $-\Delta_{S^2}$ is $L_n=n(n+1)$. For the scaled operator $A_R=-R^{-2}\Delta_{S^2}$ use the spectral numbers $a_n=L_n/R^2$. Put
$$
                  t(\omega)=d\cdot\omega,\qquad p_R=e^{iR t}.
$$
All $L^2$ norms on angular functions in this chapter use unit sphere measure.

On the $n$th degree the outgoing radial solution is proportional to $y_n(r)/r$ with
$$
 y_n''+(1-L_n/r^2)y_n=0,\qquad
 y_n=e^{ir}\sum_{m=0}^n c_m r^{-m},\quad
 c_0=1,\quad c_{m+1}=\frac{m(m+1)-L_n}{2i(m+1)}c_m .
$$
The recursion follows by substitution and terminates. The conjugate is the independent incoming solution, since $\Im(\bar y_n y_n')=1$ by the ODE and the limiting value at infinity. Thus there are no real positive zeros. For $S_n=|y_n|^2$ one has
$$
    S_n=\sum_{m=0}^n A_{nm}r^{-2m},\qquad
    A_{n0}=1,\qquad
    A_{nm}=\frac{2m-1}{2m}\big(L_n-(m-1)m\big)A_{n,m-1}.
$$
Indeed the odd powers cancel by the phases in the recursion, and the equation
$$
            S_n'''+4(1-L_n/r^2)S_n'+4L_n r^{-3}S_n=0
$$
gives the displayed coefficients. All are positive. The normal multiplier of an outgoing solution on the sphere, in the direction of increasing radius, is therefore
$$
 \begin{split}
 m_R(n)&=y_n'(R)/y_n(R)-1/R\\
       &=-\frac1R\left(1+\frac{\sum_m m A_{nm}R^{-2m}}
                                          {S_n(R)}\right)
                   +\frac{i}{S_n(R)}.                           \tag{SP3}
 \end{split}
$$
In particular $|m_R(n)|\le1+(n+1)/R$. For any fixed $0<\delta<1$, uniformly where $a_n\le1-\delta$,
$$
                  m_R(n)=i\sqrt{1-a_n}+o(1).                    \tag{SP4}
$$
For each fixed $m$, $A_{nm}R^{-2m}$ differs from $\binom{2m}{m}4^{-m}a_n^m$ by $o(1)$ uniformly in this range, setting an absent term to zero. This follows from the finite product, also when $n<m$ since $n$ is then bounded. The terms and their first moments in $m$ are dominated by the corresponding geometric bounds $(1-\delta)^m$ and $m(1-\delta)^m$. The series in the limit equals $(1-a_n)^{-1/2}$, proving (SP4).

Write $M_R$ for the angular multiplier $m_R(n)$. The true exterior Dirichlet trace of the scattered wave is $-p_R$. Projection of the actual equation in the exterior and the outgoing condition select precisely the factors in (SP3), so the physical conormal is
$$
                      q_R=i t p_R-M_Rp_R .                     \tag{SP5}
$$
For displacements $|s|\le D+4$ let $B_R(s,n)$ solve
$$
 B''+\frac{2}{R+s}B'+\left(1-\frac{L_n}{(R+s)^2}\right)B=0,
                      \quad B(0)=0,\quad B'(0)=1.
$$
For every fixed $K$, uniformly on $n\le K R$ and the indicated interval,
$$
 B_R(s,n)=B(s,a_n)+o(1),\qquad
          B(s,a)=\sum_{m=0}^\infty
                       \frac{(a-1)^m s^{2m+1}}{(2m+1)!}.        \tag{SP6}
$$
Indeed the first-order systems differ from those with $B''=(a_n-1)B$ by $O_{K,D}(1/R)$, so their integral equations and the exponential bound for a linear system give the assertion. For arbitrary $n$ the solution and its derivative have bound $C_D\exp(C_D n/R)$, using the pair $((1+n/R)B,B')$ whose matrix norm is $O(1+n/R)$.

There is an exact Helmholtz continuation, given on the annulus by
$$
               U_R((R+s)\omega)=
                       \sum_{n=0}^\infty B_R(s,n) P_n q_R .       \tag{SP7}
$$
Indeed for $n\ge K R$ with $K$ a sufficiently large constant,
$$
      \|P_n p_R\|_2+\|P_n(t p_R)\|_2
                        \le C\sum_{m\ge n-1} R^m/m! .
$$
Every polynomial of degree below $n$ on the sphere projects to zero there. The bound follows by the actual exponential series, and this tail beats any polynomial in $n$ times the stated growth of the radial functions, for large $R$. For fixed $R$ the decay as $n\to\infty$ is factorial up to exponential and polynomial factors. Differentiating radially by the ODE and using arbitrary spherical Sobolev powers proves smooth convergence on the annulus. Equality for $s\ge0$ follows by the two true Cauchy data. Analyticity of the Helmholtz solution gives the asserted continuation.

## SP3. Approximation for the actual incident trace

For $a(\omega)=1-t^2$ and any fixed polynomial $P$ we have
$$
       \|P(A_R)(h p_R)-P(a) h p_R\|_2\longrightarrow0,
                        \qquad h=1,\ t.                         \tag{SP8}
$$
Indeed conjugation of $A_R$ by $p_R$ gives multiplication by $|\nabla_{S^2}t|^2=a$ plus a first-order operator with coefficients $O(1/R)$ in every fixed smooth norm and $-R^{-2}\Delta_{S^2}$. The estimate follows by the finite product rule.

Fix $K>10$. For every continuous $P$ on $[0,(K+1)^2]$, (SP8) holds if the spectral multiplier is set to zero on degrees $n>K R$. Use uniform polynomial approximation and the tail bounds of SP2 for each polynomial. On compact families of continuous functions the convergence is uniform by a finite net. In particular the $L^2$ norm of the projection of $p_R$ onto $a_n\ge1-\delta$ is small in the limit as $\delta\downarrow0$. For this take a continuous cutoff equal to one for $a\ge1-\delta$, zero for $a\le1-2\delta$, with values between zero and one. Its limiting norm is bounded by the square root of the area where $|t|\le\sqrt{2\delta}$. The part above $K R$ is already negligible.

Apply this continuous multiplier assertion to $B(s,a)$ and $i\sqrt{(1-a)_+} B(s,a)$, with $s$ in the compact interval of SP2. Use (SP4) and (SP6) first on $a_n<1-\delta$ for the $M_Rp_R$ term and then the small norm just proved on the exceptional region, since the products are uniformly bounded through $K R$. For the other term of (SP5) use (SP6) directly. The high tail obeys the estimate of SP2. We obtain
$$
 \sup_{|s|\le D+4}
       \left\|U_R((R+s)\,\cdot)
                -i(t-|t|)B(s,1-t^2)\,p_R\right\|_2=o(1).         \tag{SP9}
$$
The main term on the illuminated set $t<0$ equals $2i\sin(ts)p_R$.

## SP4. A patch in physical units

Use as possible centers a smaller open region of positive area with closure inside $\mathcal A$. Integrate the squared error of (SP9) over the physical portions
$$
         |s|\le D+3,\qquad |\omega-\omega_0|\le(P+10)/R .
$$
Their average over the possible centers $\omega_0$ tends to zero. Indeed $(R+s)^2=O(R^2)$ in the volume element and each direction is used for centers in a set of measure $O_P(R^{-2})$, so (SP9) and Fubini apply. Choose a center $\omega_R$ achieving an error tending to zero.

Compare on this portion with the exact Helmholtz solution
$$
 V_R(X)=e^{id\cdot X}
      -e^{iR t_R}\exp(i(d-2 t_R\omega_R)\cdot(X-R\omega_R)),
                   \qquad t_R=d\cdot\omega_R .
$$
This is an estimate by a tangent-plane expression. Both wave vectors have unit length. At $X=(R+s)\omega$ the second exponent including the prefactor, after removing the factor $i$, is
$$
             Rt+st-2t_R\big((R+s)\omega_R\cdot\omega-R\big)
                              =Rt-st+O_{D,P}(R^{-1}),
$$
also with the first derivative of the error in $s$. This follows by $|\omega-\omega_R|=O_P(R^{-1})$. Thus $V_R=2i\sin(ts)p_R+O_{D,P}(R^{-1})$ with this derivative. The chosen portion has bounded volume, so the local $L^2$ norm of $U_R-V_R$ tends to zero. This difference solves the homogeneous Helmholtz equation on both sides of the sphere and across it. The harmonic lift times an extra exponential and the interior ball estimates give uniform convergence of its first derivatives to zero for $|s|\le D$, $|\omega-\omega_R|\le P/R$. Each point of this smaller portion has a unit ball inside the larger one for large $R$.

Since $U_R$ and the main term both vanish on the sphere,
$$
           |U_R((R+s)\omega)-2i\sin(ts)p_R(\omega)|
                                  \le o(1)|s|.
$$
By (SP1) and the strict margin on the centers, $|2\sin(ts)|\ge c |s|/D$, proving (SP2). The entire calculation of (SP8)–(SP9) used the specified unit plane. The tangent-plane expression was used only after the actual outgoing solution and its inward transfer were fixed.




## DT2. Uniform control at the exact spectral anchor

Use the physical Helmholtz equation as well as the auxiliary Robin problem. In both cases the field restricted to the room obeys, for $t$ its trace on the exposed face,
$$
            \partial_\nu u=G+Lt .
$$
For the two auxiliary solutions use $G=g_k$, $L=-C$. For the true total use $G=q$ and $L$ the actual outgoing exterior Dirichlet-to-normal map in the same direction, with zero extension of $t$ on the opposite face, restricted back to $\Sigma$. This identity follows by subtraction of $Z$ and the converse by transmission uniqueness, since the trace is continuous with zero opposite-arm data. The field outside the envelope is the sum of $Z$ and the corresponding outgoing correction. For its reflection the complete far field is reflected on the sphere, since $p=e^{iz}$.

Here $a=a_j$, $E_k$ are the unamplified modes of U and $N_k$ their conormals divided by $a$; $d_j$ denotes the $L^2$ distance of this pair of conormals from the true pressure pair. The following are the precise inputs to the proof. In either construction the rooms lie inside a fixed or smoothly identified bounded Lipschitz housing, with the buried part available for zero extension into that housing. They have the common exposed collar up to the seam in quadrant coordinates. Smooth face charts and ambient corner identifications converge. The limiting layer $S$ has no Dirichlet eigenvalue one and the separated internal reservoir $\Omega$ has exactly its two-dimensional eigenspace at one. The support and compact interior convergence are those of Z5 or U10, and $E_k$ converge after zero extension to a mass-orthonormal basis there. In particular the energy norms are bounded. The three reserved buried controls are supported in fixed open neighborhoods on the smooth reservoir wall away from the passages. Their symmetric energy-minus-mass splitting derivative in the $E$ basis has a uniformly bounded inverse. Indeed the forms can be differentiated on the fixed supported charts and their integrals converge by the strong frame convergence; the limiting differential is the one selected on the interior reservoir. No other eigenspaces are omitted.

Use $X=\{u\in H^1(Q):u|_I=0\}$. The trace in $H^{1/2}$ with zero extension onto the other exterior face is uniformly bounded by the energy norm, by the fixed collar and the quadrant trace argument. The traces are compact into $L^2$ in the face identifications. We have
$$
 \Re\langle t,Lt\rangle\le C\|t\|_2^2,\qquad
 \Im\langle t,Lt\rangle=
 \begin{cases}
        -\langle t,Ht\rangle &\text{(Robin)},\\
        \|\mathcal F\tilde t\|_2^2/(16\pi^2)&\text{(physical)} .
 \end{cases}                                                    \tag{DT.4}
$$
The pairing conjugates the first argument, $\tilde t$ denotes zero extension and $\mathcal F$ the outgoing boundary-data to far-field operator on the exterior. These are the exterior pairing estimates in Z6 or U11. The exterior form and far-field maps are uniformly bounded and converge on the identified energy trace spaces by the truncated inverse on the fixed or converging exterior. In particular weak trace convergence suffices for weak convergence of the corresponding far fields.

Let $X_0$ be the $L^2$ orthogonal complement in $X$ of $\operatorname{span}\{E_1,E_2\}$. Decompose
$$
                    u=z+a^{-1}\sum_k c_k E_k,\qquad z\in X_0 .
$$
Use the same scaling on test vectors $(w,b)$, with $b\in\mathbb C^2$. The exact pulled weak form at the anchor, linear in the solution and conjugate-linear in the test, is
$$
 \begin{split}
 \mathcal A_0[(z,c);(w,b)]={}&
    B(z,w)-\langle\gamma w,L\gamma z\rangle
       +\langle\gamma w,Nc\rangle +\langle Nb,\gamma z\rangle,\\
 \ell[(w,b)]={}&\langle\gamma w,G\rangle,\\
 B(z,w)={}&\int_Q(\nabla z\cdot\nabla\bar w-z\bar w),\qquad
                 Nc=\sum_k c_k N_k .
 \end{split}                                                    \tag{DT.5}
$$
Both signs of the mixed terms follow from Green's formula with the same normal. No orthogonality of $\gamma z$ is imposed before solving. The equation in $b$ at the anchor imposes precisely $N^*\gamma z=0$.

We claim that $\mathcal A_0$ and its inverse have bounded norms on $X_0\oplus\mathbb C^2$ and the corresponding anti-dual with **uniform** constants. Boundedness follows from the displayed expression. Invertibility member by member also follows directly by undoing the scaling: (DT.4), the compactness of the individual $L^2$ trace and bulk embeddings, and a coercive shift including these two terms give Fredholm index zero. In the homogeneous case the imaginary part and either coercivity or the exterior flux and Rellich give zero trace. The remaining homogeneous equation gives zero derivative too on an open patch and hence zero solution.

To prove uniformity suppose normalized $(z,c)$ of product norm one have residuals tending to zero in the anti-dual. The imaginary part of testing with themselves gives $t=\gamma z\to0$ in $L^2$ for the Robin case. In the physical case pass to the weak limit on the identified exterior trace space, also strong in $L^2$. By (DT.4) its outgoing far field vanishes, so the trace is zero by Rellich and exterior uniqueness. In either case extend $z$ by zero into the housing. Extract a weak energy and strong mass limit. This limit has zero trace on the housing and is supported on the two closed, separated limiting pieces by the support convergence, so it belongs to $H^1_0(S\cup\Omega)$. In particular any bounded-energy mass in the disappearing passages vanishes, by volume convergence and the strong mass compactness on the housing. To see the limiting interior equation, take any smooth compact test $\varphi$ in either piece, available unchanged in the rooms eventually. Write it as $w+\sum \beta_k E_k$, with the coefficients from mass projection. Then $w$ and $b=a\beta$ stay bounded in the indicated norms. The full test in (DT.5) has zero trace and its bulk pairing with the resonant part vanishes, so $B(z,\varphi)\to0$. Thus the limit solves Helmholtz in both pieces, and vanishes by the complete spectra and orthogonality to the limiting doublet. Test (DT.5) with $(z,c)$ again. The real part bound in (DT.4), vanishing mass and $L^2$ trace, and bounded $N,c$ give $z\to0$ in energy. Finally take lifts of two smooth compactly supported patch tests giving invertible pairings with the limiting true pressure vector, as supplied by real independence on an open patch. They have bounded energy. Use the same decomposition into $(w,b)$; their projected parts have zero trace so the $Nc$ term uses the actual lifted tests. The other terms tend to zero, implying $c\to0$. This contradiction proves uniformity.

At the anchor choose $c^0=(1,0),(0,1)$ for the respective Robin inputs and $c^0=(1,i)$ for the true physical input. Substitution of $(0,c^0)$ into (DT.5) has residual norm at most $C d_j$. Thus for these three problems
$$
                \|z(0)\|_{H^1}+|c(0)-c^0|\le C d_j.             \tag{DT.6}
$$
This argument does not assume a bound on the unscaled inverse of the complete chamber.





## AF2. A local field which can pay for motion

We specify the additional data to approximate in U4. The earlier local target near the seam cannot simply be used on a fixed collar as the accuracy increases: its pressure need agree with $g^0$ only in jets. Use instead two separate small planar disks on the **buried inner face of the layer**, together with their $J$ images. Choose them in the open spherical end far from the seam, the receiving disk, routing collar and all passages. For instance use sites far from the attachment and the small receiving region on the far hemisphere. The layer's inner surface can be flattened there as at the receiving sites by arbitrarily small $C^1$ changes before fixing $S$. Keep positive depth and first eigenvalue above three. Keep small disjoint neighborhoods of these disks on both sides free of all routing and later changes. The embedded web can be confined away from these neighborhoods: its contact disk on the layer is the one near the receiving sites, and its middle portion follows the separate radial segment of U5. All changes to make the exposed face analytic away from the rim can be supported in its own smaller collar. These choices leave the spectral tests and the independent reservoir controls intact.

For each of the four patches take a small half-ball $D_l$ of the layer based on the disk. In a slightly larger half-ball use signed distance $r$ **positive into the layer**. Prescribe the local real pair
$$
                   -M\sin(r)\,e_l,\qquad l=1,2,                 \tag{AF.3}
$$
with $e_l$ the two row coordinate vectors, the same prescription on the reflected copy and $M>0$ a large number. The desired outer conormal on the plane is $M e_l$. These homogeneous local fields are observations of interior modes only. They are never used as incident waves.

Include the $L^2$ observations on the four half-balls in (U.3) and (U.5), with targets (AF.3). We justify simultaneous density. The open remainder of the layer after deleting these closed half-balls and $\bar V_a$ is connected. The new balls lie in disjoint plane charts and paths can detour along slightly larger interior hemispheres. In (U.4) add the corresponding volume terms supported on these half-balls. Exactly as there the transposed solution vanishes near the receiving patch by the two zero Cauchy data and then on the open remainder. In the lifting used after (U.4), let the lift equal the prescribed solutions near the half-balls by cutoffs supported in their larger plane charts. They vanish at the flat boundaries and their supports miss the other lifts. The resulting right side vanishes on neighborhoods of the closed half-balls; near the other part of the plane where a cutoff is needed one can use a tangential cutoff extended constantly in the normal coordinate near the plane. If needed for the $H^q$ approximation, correct the finite jets of its right side there exactly as in U4 by adding multiples of successive normal powers starting at degree two. These terms can be supported off the closed half-balls since the cutoff is one in a larger neighborhood of each. Thus the same test proves annihilation of the augmented target. Average for parity. Point kernels converge in the added observations by the same argument as in U5–U6, since the half-balls are a fixed distance from the ports. In particular a point kernel there is the restriction of a smooth homogeneous solution up to a flat Dirichlet patch; uniform local estimates follow from its $L^2$ bounds on slightly larger patches and odd reflection. In Z4–Z5, every use of the observation on $V_a$ as a separated volume observation works unchanged on this finite union. Equivalently the observations use the same point kernels and finite quadrature into the product norm, followed by the same screen and handle limits. The window multipliers can be large. They are fixed for each finite layout before choosing how small the windows are.

Fix $M$ first at each stage. The small number $a$ in U4 and the required comparison accuracy are still selected as in U9. Refine the approximations so the normalized physical modes on the four half-balls approximate (AF.3) to any specified finite accuracy on smaller closed half-balls in any fixed smooth norms. Before the rim corrections this follows by the homogeneous equation, odd reflection and interior estimates. During U9 the estimates (U.9)–(U.10) apply since the seam observations and uniform gap satisfy the same requirements. In the new charts away from the controls, a change small in the scaled global energy norm is small in every prescribed local order. A separate basis change is multiplied here by at most $C_m M$ for fixed $M\ge1$; it can be chosen correspondingly small. The costs of the low-order initial corrections can be made as small as required by increasing the approximation accuracy, and the later high-order and analytic changes in U9–U10 have arbitrarily small costs in the selected finite orders. In U10 the member can first be fixed and each further comparison required in a neighborhood preserving the new local bounds. Thus we may diagonalize with $M=M_j\to\infty$ at will, and, in notation $a_j=\alpha_j$ of (U.13) (not the radius in U4), with $a_j M_j\to0$ as fast as desired. The choice of $a_j$ is made sufficiently small **after** selecting the finite layout for $M_j$. At the anchor let $E_j$ be the two actual modes in (U.13) before division by $a_j$, $v_j=E_j/a_j$ the frame used for its full pressure approximation. We have on the new smaller half-balls
$$
                       v_j/M_j\longrightarrow-\sin r\, e_l       \tag{AF.4}
$$
in every fixed smooth norm. These additional observations do not assume bounded normalized energies on the entire layer.



# Angular norm for the translated calculation

For integer $s\ge0$ write $A_d^s$ for the space of holomorphic periodic functions on $\Theta_d$ with derivatives through order $s$ continuous and bounded on its closure, real on the real circle when real functions are requested. Use the sum of the uniform norms. This is a Banach algebra. The complex conjugate on the real circle is extended by $f^\#(\theta)=\overline{f(\bar\theta)}$. Take the real Banach space version for real variables. 

## AS2. Constant angular translations of the two problems

Work at the passage from U9 to U10, after fixing one real finite member and the desired starting grade. Constants in the argument may depend on that member, including its physical inverses and frame normalization. Use a smaller signed collar with a buffer inside the one in U8, U10. The supports of the compact negative pulses are well inside it, and the arbitrary smooth joining of the negative wall to the rest of the geometry is outside the support of the translations. There is no translation of the ports or the chamber form constraints.

Write $A_\kappa^j$ for the closed-strip norm of B2, taking derivatives through order $j$. Use it also for the angular variable in the finite mixed graph norms, with the original radial variables real. Outside the translated charts keep the real graph norms. For each fixed $j$ the norm estimates below use a fixed finite number of input derivatives. All statements concern complexification of real pairs and real bilinear formulas. A conjugate appearing on the real circle is continued by $P^\#(\theta)=\overline{P(\bar\theta)}$.

Use the constant translation $\theta\mapsto\theta+\lambda$ in the core, with the radial cutoff of U8 on the fixed flattened charts. For real $\lambda$ this simply reparameterizes the true solutions. For $|\Im\lambda|\le\kappa$ and small real part the pulled-back forms and the solutions have their analytic continuations as in B2 and U8. Choose $\kappa>0$ sufficiently small for those energy inverses. Indeed the displacement changes under this translation are controlled in the form norm by $C|\lambda|$ times fixed low chart norms with one extra derivative. The cutoff terms have the same bound with a fixed collar constant. The inverse is open in this norm. The actual end retuning is computed in the original unshifted real charts. It stays unchanged in the translated systems under real reparameterization, hence under continuation. The same holds for the fixed moment values and the exterior forcing.

Consequently the coefficient estimates E, F1 and K4 hold with $A_\kappa^j$ in the core. In detail, apply the separate zero-side expansion in the exact quadrant chart with translated coefficients. Its transverse leading operator at zero is unchanged, since the translation is constant there. The complex forms are small perturbations in the energy norm, the angular difference quotient estimates are unchanged, and the finite recurrences are complex linear at the step of inversion. The expansion and differentiated remainder estimates hold uniformly on the closed translation rectangle. One can first work on strictly smaller strips with the same estimates, using continuity up to the boundary. For real $\lambda$ the results are the translates of the actual coefficient functions. Holomorphic uniqueness on overlapping angle disks therefore gives precisely their continuation with the claimed bounds. This is the argument of B2 with separate quadrant walls as in U8. The scaled proof of K4 gives the same polynomial dependence on high graph bounds $D$, since the scaled chart remains controlled on the full translation rectangle. A small complex ball of chart variations in these norms gives the quadratic Taylor estimates by the same Cauchy argument as in K4. The angular cutoff need not be analytic as a function of the radial coordinates. No radius of analyticity for a global motion of the reservoir is used.

## AS3. The singular tests on the strip

For the directions of K2, V2 on the fixed U geometry we have, in place of (K.5),
$$
 e^{\kappa|l|}|\widehat{\mathcal E}(l)|
       \le C(1+|l|)^k\delta^{1/3}
                         \|\mathcal V\|_{A_\kappa^{k'}}.            \tag{AS.1}
$$
Here $\mathcal V$ is the list of angular amplitudes and real scalar, $k,k'$ are fixed at the given grade, and $C$ may include polynomial costs in $D$ as in K4. For (K.7) we likewise have
$$
      \|\mathcal E\|_{A_\kappa^j}
                 \le C\delta^{1/3}\|\mathcal V\|_{A_\kappa^{K_j}}.
                                                                  \tag{AS.2}
$$
The principal expression is exactly the same differential expression as K3.

We detail why (AS.1) applies to the actual error, including the bulk term. Amplitude norms through sufficiently many derivatives give
$$
  \sum_m (1+|m|)^q e^{\kappa|m|}|v_m|
                       \le C_q\|v\|_{A_\kappa^{q+2}}
$$
by shifting to the two boundary lines. Thus V2 on the core has the same costs after translation. The real normal speed formula, expressed at the reference parameter $u$, is the variation in the second graph coordinate minus the ratio of the two current coordinate derivatives times the variation in the first. The denominator remains nonzero. In V1 the first coordinate differs from $u$ by flat terms, also for the translated coefficients, and the derivative is one plus flat terms. The model profile can always be kept at the **real reference** parameter $u$, pulling the Laurent and log factors and the Jacobian back to this parameter. Indeed on the physical side of the graph pairing one changes variables to $u$ before applying the moment identities. For a fixed power and log, replacing $s(u)$ by $u$, and $s'(u)$ by one, has a flat error times the corresponding powers and a fixed log bound. This follows from $s(u)/u-1$ being flat and from the power series for the logarithm about one. It is valid on the translated charts with the same finite derivative losses. For $U_*$ in the profile one uses only the unshifted rotational reference. This gives the error integrals of (V.2) and the same finite parts, since the change of lower integration cutoff by a flat amount has no constant term. On the negative side we use the ordinary graph coordinate. No compactly supported smooth dual is being evaluated at a complex radial argument.

The derivative at fixed physical coordinates, expressed on the translated chart, can be defined as the material derivative minus the chart velocity contracted with the physical gradient written in that chart. It obeys the pulled homogeneous equation, with the differentiated boundary data and moment conditions used in G2. For real translations these are ordinary coordinate identities. For complex translations all terms continue holomorphically in each fixed positive-scale problem. Equivalently one can first use smooth motions off the edge and then the cutoff limit of K3. The shifted traces have the $L^2$ bound
$$
        C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_{A_\kappa^{k'}}
$$
by the pressure factor $O(s)$ with $s$ comparable to the real parameter, and by the scaled profiles. The small end change is the physical one, with the bound of V2 and U7, and the remaining tails away from the core have the same rapid bounds. The derivative therefore has the same $L^2$ bulk estimate on the test collar. For clarity, the transposed bordered and radiation inverses in G2 stay bounded on the translation rectangle. The adjoint $H^2$ bound there follows by the same angular energy argument on nested collars. In the remaining two variables the highest transverse matrix differs from the identity by an arbitrarily small amount on a sufficiently small fixed core, uniformly after translation. For zero face traces one uses the quadrant Laplace estimate by odd reflection and absorbs this difference in the second derivative norm. One can justify the absorption first by solving the localized transverse equation with the small second derivative perturbation by a Neumann series in $H^2$ with a mass term. The lower derivatives and the mixed derivatives with the angle are already $L^2$ data by the energy estimates. On an arbitrarily small fixed core the mass can be taken large enough that the nondivergence perturbation, written in divergence form plus first derivatives, has weak uniqueness there after coefficient extension. For example cut off the perturbation outside the larger core, retaining its small supremum and bounded first derivatives, and use the full quadrant with that mass. This identifies the $H^2$ solution with the localized weak one. Derivative costs can be polynomial as in K4. The conormal trace estimate and duality now give the bulk estimate just as for real translations. Complexification does not change the trace or interior-test supports needed here.

To apply the singular Green computation, put the smooth outer cutoff of the test in the fixed flattened chart, one on a slightly smaller chart. The test can be constructed there by pulling the finite homogeneous expressions back and lifting the final trace errors by interpolation in the fixed quadrant. All the required polar factors in the homogeneous expressions extend after translation. The transverse coordinate pair differs from the flattened one by $O(r^2)$ or less with the scaled derivative estimates of E, so the radius, angle and log are given by their local analytic branches near each real direction, including the endpoints. Cutoff and interpolating factors in the fixed chart need no extension. This gives the same $L^2$ residual bound for the test. More explicitly, for real translations extract the constant of the inner cylinder integral in the original physical radius exactly as in K3. It is a finite differential expression in the translated jets and responses. The arm integrals after removal of their finite Laurent and log parts consist of the higher-order products against the velocities, the flat substitution errors above and the outer tail errors. The higher-order products have the same extra power as in K3 by the uniform E remainders. The cutoff, bulk and remaining integrals can all be expressed over the fixed reference chart, with the just proved uniform bounds. The resulting identity of constants and remainders extends by holomorphic uniqueness in the translation, since those remaining integrals are locally uniformly convergent or bounded $L^2$ pairings. This avoids an interpretation of a physical moving cylinder for nonreal angles. The changes in the lift of the test do not affect the constants, since the trace errors are removed beyond the retained degree.

It follows inductively as in K3 that for the error at a translated argument the pairing with a test $\psi(\theta)$ is bounded by $C\delta^{1/3}$ times the amplitude norm and a fixed finite derivative norm of $\psi$. Lower response errors enter after integration by parts against the finite translated coefficients. For the character $e^{-il\theta}$ on the two boundary lines this gives (AS.1). For the restricted high motions of (K.7), the strong bulk argument uses instead the small first derivative of the movement and its angular derivatives. All are bounded with the same powers on the translated chart. The strong argument of K3 therefore gives (AS.2).

## AS4. Finite and infinite seam grades

Here are the quantitative changes to the iteration. They use a single $\kappa$ at every grade on the fixed member.

* Replace each measured supremum error for the seam rows by the supremum in $A_\kappa^0$. At finite angular bandwidth $M$ the maximum estimate for a trigonometric polynomial still gives the factor $e^c$ on increasing the strip from $\kappa$ to $\kappa+c/M$. Apply it separately from each boundary line, and to each fixed derivative. The graph and translation estimates at this slightly larger width used for F6, K4 remain valid: the change from the boundary of the smaller strip costs $O(c)$ times a low norm by the derivative bound with one bandwidth factor. Take $c$ small for the physical inverses. Thus the Fourier tails in (W.6) have the same $C\exp(-c_1(\log N)^2)$ estimate **including** $e^{\kappa|l|}$ in the sum. The retained polynomials and all fixed derivatives cost powers of $N$ on width $\kappa+a/N$. The low pivot conditions concerning scalar functionals are real. The nonvanishing divisions use the low strip closeness to $1+i\cos\theta$ and the continued $\omega/\sin\theta$ condition of W2.
* In W2, J8 and L6 do the finite solves on this enlarged strip. The near-endpoint factors and the subtraction of Taylor coefficients for the regular primitive are bounded there by the same powers of $N$. Indeed the segments from a zero to a nearby point stay in the same strip, the regularized integrands after subtracting the finite Taylor polynomial use only finitely many derivatives, and the primitive formula extends exactly as in (W.4), L3 and B2. The subtracted terms use the original scalar compatibility or the endpoint tests, including the allowed homogeneous terms. On the rest of the strip one continues along bounded paths avoiding the zeros. Cauchy estimates use fractions of the **extra** width $a/N$. All scalar matrices and normalization choices are made on the real circle. This gives the same polynomial bound on width $\kappa+a'/N$ with $a'>0$, hence the truncation at $M=\lceil N(\log N)^2\rceil$ has the same superpolynomial tail on width $\kappa$ as (W.7). No differentiations require decreasing $\kappa$ itself.
* For the true error up to $N'=\lceil N(\log N)^4\rceil$, sum (AS.1) instead of (K.5). The finite angular losses are paid by powers of $N$ **before** choosing $D_0$ in $\delta=N^{-D_0}$. Thus choosing $D_0$ sufficiently large gives the same $C N^{-4}E_*$ linear term as M3. The quadratic estimate follows from AS2 and the finite formulas. Here and below $E_*$ uses the enlarged error norm. The high tails of the new graph use the preceding bandwidth estimate at $M$. This proves the M3 recurrence in the new norms, with the same freedom in fixed inverse-power thresholds. The V3 complex estimates are retained, since summing the absolute angular terms with $e^{\kappa |l|}$ leaves the same allowance for growth $e^{C|l|\sqrt{|u|}}$ in the regularization factors under $M\sqrt\delta\ll1$.

The initial choice at U10 need not assume that the smooth U9 output already has a strip. Choose its V4 finite Gaussian and angular approximations as there. All finite-grade threshold estimates just described can be made uniform for sufficiently small $\kappa$ as long as the prescribed finite input bounds and low margins hold. In particular the primitive and test estimates use only derivatives on the translated rectangles and the extra widths $a/N$, never $1/\kappa$. The core and cutoff are fixed. Take the initial real errors below the required inverse powers at $N_{\rm in}$ with strict margins and all required finite real norms bounded as in V4. Then choose $\kappa$ sufficiently small at this finite starting graph. The same finite bounds and errors hold up to a fixed safety factor on the closed strip by U8 and continuity. Also take $\kappa\sqrt{N_{\rm in}}\le 1$. This retains the finite starting bandwidth argument. The complex meridian sector for the Gaussian reference can be chosen after that approximation, however small its radius must be. The smallness of all later costs with a fixed finite number of derivatives preserves the initial low margins.

For the high-grade passage use N2–N5 in the closed-strip norms. The principal pulse list at the initial exact lower-grade graph is smooth with bounded derivatives of each fixed order on the closed strip by the same regular primitives. The high-pulse motion bounds in (N.4) hold there by the angular coefficient inequality of AS3 and V3, including the summable tails off the core. The real retuning parameters on the disk in (N.4) mean their analytic continuation from the physical parameters, with no translation of the test functionals. The translated systems have the same $O(\epsilon^2)$ material energy change on the core by the proof of N3, since the unperturbed local fields and angular derivatives on the translated charts start in degree two by AS2. The scaled coefficient estimate, Cauchy bound for the nonlinear part and the use of (AS.2) in place of (K.7) give (N.3) in $A_\kappa^j$. The derivative interpolation in N3 still applies: use the real ball in the new norms, the complex-ball polynomial bounds of AS2 and the same real finite differences followed by the complex Cauchy remainder estimates. In particular the second derivative and first derivative bounds of the difference still cost $C\epsilon^{1/6}$ on a smaller ball. No derivative of a singular finite-part limit is assumed.

The initial angular truncations of N4 now converge faster than every fixed power in the chosen finite **strip** norms, by integration by parts on the boundary lines using all fixed derivatives of the previous solution. The negative scalar is truncated only where the common collar is protected, and joined by a fixed cutoff outside the translated support as in U10. On the positive arm keep its global component representation. On the translated collar the high pulse has the polynomial costs before (N.5) with the same powers, since the finite angular lists have the closed-strip bounds. For the high pulse in the additional complex meridian charts the extra angular factor is still bounded by $\exp(C |l|\sqrt{|u|})$ after the strip weights, so (V.3) still suffices. The separated-variable correction (N.7), including the individual low responses, now uses (AS.1) on the strip. All polynomial exponents before the choice of background radial scale are finite and independent of that exponent, as in M3. Thus the N4 recurrence and the N5 final correction apply with the strip retained. At each next grade require all the same summable tolerances in the corresponding fixed strip norms, with successively increasing orders. In particular each fixed derivative is bounded up to the closed strip at every completed all-order solution.





## FA2. Freezing a real envelope and a local target

We explain how to fix the exterior before building the internal passages. Start with U2 including its smooth local target, before any of U3–U10 on actual resonant chambers. Use the two disk pairs of AF2 on the inner side of the thin layer. Keep slack in all depth, separation, chart, web and routing choices of U3–U6 and AF2, and in the lower bound on the layer's first Dirichlet level. In particular we may alter the exposed surface by a small smooth deformation supported in its own collar off the rim and an accompanying signed deformation in a smaller vertex chart. The inner disks and their neighborhoods, collecting and transmitting patches and all other interior objects off that collar can be held fixed. One may initially make these choices on the spherical template and transport the layer by this diffeomorphism. Its first level remains above three by form comparison. The cap balls needed for the fitting and control constructions have strict clearance inside the end. The geometric choices for the layer only require smoothness, depth and freedom to route the web. They do not require that the final exposed end be exactly spherical.

Apply the analytic transfer U10, V1–4 **to the local pair in U2**, not to a resonant chamber. Here and below a fixed finite-hand input to this transfer is available in as high an order as needed, since U2 already gives all orders and the low pivots. Use a sufficiently large initial grade to keep any preassigned finite list of smallness requirements, including proximity to the smooth spherical-ended reference in a high fixed order. We give the details of the changes of hypotheses for this use.

* As in U2, the unchanged artificial data of the local problem are supported away from its corner. Extend the chart change from a fixed small neighborhood of that corner in the local cell and cut it off to zero in a larger one, still away from its data. The actual template and this auxiliary cell need only have identical wall germs. Coercivity on the reference cell, smallness of the form changes and the estimates of U2 apply on real and complex perturbations. Keep the real basis freedom of U2 during this preliminary construction. No remote matrix retuning is needed. The new positive tails in V2 away from the common chart have all required inverse-power smallness on the real supports of this interpolation. For the high pulse the real tail is exponentially small on the fixed interpolation, so that the local energy estimate of N3 is the same as in U2. On the exterior use the actual entire positive arm. The pivots, the high tests and nonlinear passages are thus precisely those of U2 with the approximation and tails of V. The nonrotation witness of V4 is on the positive arm alone.
* Use AS2–4 for this application of V. The translated chart cutoffs lie strictly inside the common core, so that the inverse on the cell has the same estimates as AS2 by coercivity and local regularity, with the arc data unchanged. In AS3 the adjoint is the Dirichlet adjoint of U2, without constraints. The uniform strip at the beginning is chosen **after** the initial finite approximations as in AS4. The initial accuracy for the finite solve follows from the exact smooth solution of U2 through that grade and approximation as in V4. The later steps can then preserve a positive strip and all the low margins. On the positive wall we may work in the parametrized V1 charts: the shift in the meridian coordinate is flat, with all derivatives vanishing at the rim, including throughout the smaller angular strip. The negative wall there uses the ordinary graph. Consequently the angular calculations of AS2–3 are in precisely the charts available after freezing. Where a physical graph is desired the inversion on the positive side is also legitimate: in a smaller positive meridian sector the profile convergence of V3 with the angular weights of AS4 gives the same bounds as on the original sector, after reducing the angular width. The meridian shift is flat there by the regularization factor and Cauchy's formula on a smaller sector. In a disk of radius a small constant times the positive coordinate the inverse of identity plus this shift follows by contraction for sufficiently small coordinate. At the seam the shift has no jet. On the negative side no such inversion is necessary.
* For the optional index selection choose the remote radius first by CU2 and use the fixed analytic belt of CU3 during this transfer. The exterior estimates preceding that step in CU2 are exactly for the U2 smooth template. The belt estimates are for the positive V profiles and remain valid under the stronger angular bounds in AS4, which allow all the same inverse-power and summable tolerances. There are no chamber controls on that belt. The cap criterion CI4 then applies once and for all. No circle insertions of CU4 are called for.

Call the resulting physical local comparison pair $w$, with the final normalization and sign of U2. It solves the homogeneous equation in a neighborhood of the rim inside the fixed layer, with zero values on its two walls. Its conormal agrees to infinite order with the new *true* $g$ by K1. All uses of $c,\omega,y^E$ below refer to that new exterior with the same choice of exterior normalizing matrix as in this transfer. The simple zeros of $\omega$ are protected by the low margins and parity. This freezes $O,S,w$. There is still no global Dirichlet eigenfunction in the argument so far.



# Reentrant exterior chapters with their own local notation

# Two-sided physical trace control, both phases and the whole spectral cluster

Author calculation for CR, Sections III and VI. The status of CB stays OPEN. This file is independent of the shape derivative or a fractional-power expansion of the Robin problem. All constants below are estimates for the specified domains. No assertion of uniformity over unrestricted CB geometries is intended.

## G1. Setting and results

Work at \(k=1,d=e_z\). Use the exact incident field \(p=e^{iz}\). Let \(A\) be legal, \(B=MA\), where \(M\) changes just the sign of \(x\). Assume the one-room geometry of Section III of the CR prompt. More explicitly, the connected exterior \(G_A\) is partitioned into the connected open room \(Q=B\setminus\overline A\), the connected unbounded exterior \(E\) of the envelope \(O=\operatorname{int}\overline{A\cup B}\), and their open common face \(\Sigma\). The boundary of \(Q\) consists of \(\Sigma\), the buried face \(I\) and their common smooth closed edge \(\Gamma\). The boundary of \(E\) consists of \(\Sigma,M\Sigma,\Gamma\). The entire smooth wall of \(A\) consists of \(I,M\Sigma,\Gamma\). Both dihedra have interior angle \(\pi/2\) along \(\Gamma\). These subdomains are Lipschitz with smooth faces extending smoothly past the edge. In particular \(\overline\Sigma\cap\partial A=\Gamma\). The room is nonempty and lies in \(x<0\). The room volume alone gives \(|A\triangle B|>0\). All hypotheses on connectedness, smooth embedding and the partition are assumptions to check in any proposed construction.

Write \(L=-\Delta-1\), \(n\) for the normal on \(\Sigma\) pointing from \(Q\) to \(E\). Let \(U=U_A\) be the physical Dirichlet total, \(Z\) the outgoing Dirichlet total of \(O\) with the same incident field. Set
\[
 q=\partial_n Z,\qquad g_1=\Re q,\quad g_2=\Im q,\qquad
 f_A=U|_\Sigma,\qquad U_1=\Re U,\quad U_2=\Im U.
\]
The pressure is taken on the \(E\) side. The operator \(C=R+iH\) on \(L^2(\Sigma)\) is bounded, with \(R,H\) complexifications of real symmetric operators and \(H\ge c\,\mathrm{Id}\), \(c>0\).
Denote by \(v_j\) the solution of
\[
 Lv_j=0\ \text{in }Q,\quad v_j=0\ \text{on } I,\quad
 \partial_n v_j+C t_j=g_j,\quad t_j=v_j|_\Sigma.
\]
Let \(V_{ij}=\int_\Sigma g_i t_j\), \(\Phi=-\Im\operatorname{tr}V\),
\(w=v_1+i v_2,\ f=t_1+i t_2\).

For every fixed ball \(B_R\) containing \(\overline O\) in its interior there is a finite \(K\) such that
\[
 K^{-1}\sqrt{\Phi}\le \|f_A\|_{L^2(\Sigma)}
       \le K\|f\|_{L^2(\Sigma)}\le K^2\sqrt{\Phi},                      \tag{G1}
\]
\[
 \begin{split}
 &\|U-Z\|_{L^2(E\cap B_R)}+\|F_A-F_O\|_{L^\infty(S^2)}
       +\|F_A-F_B\|_{L^\infty(S^2)}+\|U-w\|_{L^2(Q)}
 \\
 &\hspace{12mm}+\sum_{j=1}^2\left(
       \|U_j-v_j\|_{L^2(Q)}+\|\Im v_j\|_{H^1(Q)}\right)
       \le K\sqrt\Phi .                                                \tag{G2}
 \end{split}
\]
Here \(R\) in \(B_R\) denotes a radius and \(F\) uses the coefficient of \(e^{ir}/(4\pi r)\). The quantitative control of both phases requires an estimate in addition to the bound for \(w\).

For the entire real Dirichlet spectral projection \(P_\delta\) of \(-\Delta_Q\) onto \([1-\delta,1+\delta]\), \(0<\delta\le1\), put \(e_j=P_\delta\Re v_j\). Then, with constants independent of \(\delta\),
\[
 \begin{split}
 \|L e_j\|_2&\le K\sqrt{\Phi},\\
 \|U_j-e_j\|_{L^2(Q)}+
 \sup_{\Psi\in H^2(Q),\,\Psi|_I=0,\,\|\Psi\|_{H^2}\le1}
 \left|\int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)\right|
     &\le K\delta^{-1}\sqrt{\Phi}.                                    \tag{G3}
 \end{split}
\]
Here \(\gamma\) means restriction to \(\Sigma\). We give consequences for physical lower bounds in G6 and G7.

## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).

## G3. Exact zero, including the physical normalization

Symmetry of the bilinear form \(a(u,\bar z)\) yields \(V=V^\top\). Its sesquilinear version gives
\[
 \Phi=\sum_{j=1}^2\int_\Sigma\bar t_j H t_j
 \quad\text{and}\quad
 c\sum\|t_j\|_2^2\le\Phi\le\|H\|\sum\|t_j\|_2^2.
\]
Neither real pressure can be omitted. If \(a_1g_1+a_2g_2\) vanished on any open face patch with real constants, \(a_1\Re Z+a_2\Im Z\) would have zero Cauchy data and hence vanish in \(E\). Its asymptotic on a ray with \(z\) increasing is \(a_1\cos z+a_2\sin z+O(|x|^{-1})\) where \(|x|\) here means Euclidean distance to the origin. This forces both constants to vanish.

Suppose \(\Phi=0\). Then both \(t_j=0\). Across \(\Sigma\), \(w\) and \(Z\) have zero value and the same derivative \(q\) in direction \(n\). Consequently their union gives an \(H^1_{\rm loc}\) function in \(G_A\) with finite \(H^1\) norm up to the physical wall on every bounded region. This follows from the weak first derivative formula on the Lipschitz pieces, whose interface terms cancel. The weak Helmholtz identity follows by the normal derivative cancellation for tests compactly supported in \(G_A\). The edge belongs to the boundary of \(G_A\) and the wall trace is zero on \(I\) and \(M\Sigma\), hence zero as a full Sobolev trace. Density of zero-trace tests also gives the weak equation up to the wall. There is no additional edge term. The field has the prescribed incident part and outgoing scattered part by its exterior restriction. It is \(U\) by uniqueness. Since \(M\) fixes the incident field and \(E\), uniqueness gives \(Z\circ M=Z\) and \(U_B=U\circ M\) in \(G_B\). Therefore \(F_A=F_B\) everywhere.

Conversely that far-field equality makes the two totals identical on \(E\) by outgoing uniqueness outside a ball and continuation. On \(\Sigma\) the trace vanishes by the \(B\)-wall and on \(M\Sigma\) by the \(A\)-wall, so this common field is \(Z\). The two real parts in the sense \(U_1,U_2\) above then solve the room problems with zero trace, by smoothness across the open interface and Green's identity on the room. Uniqueness proves \(\Phi=0\). In particular the impedance contributes nothing at an exact zero. No condition is imposed on any hidden component by this proof, which specifically assumes the one-room partition.

For \(P\) orthogonal with \(Pe_z=d\), \(D_{\rm phys}=k^{-1}P D\), the transformed total is \(U_D(kP^\top X)\). The incident coefficient is one, and the transformed far field is \(k^{-1}F_D(P^\top\omega)\) by the factor \(1/(4\pi k|X|)\). No half-turn is asserted.

## G4. Two jumps and the quantitative direction from Robin to physical traces

Define the piecewise field
\[
 W_Q=w-U,\qquad W_E=Z-U .
\]
It is zero on the corresponding physical faces \(I,M\Sigma\), and outgoing outside a ball. On \(\Sigma\) the jumps are exactly
\[
 W_Q-W_E=f,\qquad
 \partial_n W_Q-\partial_n W_E=-Cf.                                   \tag{G5}
\]
These formulas use \(C\) complex linear and the same direction of differentiation on both sides. We only use the piecewise field in this calculation. It need not belong to global \(H^1\).

Let \(Y\) solve \(LY=h\) with zero physical Dirichlet trace on \(\partial A\), outgoing in \(G_A\), for smooth volume forcing supported inside \(G_A\cap B_R\). Green's identity on the pieces gives
\[
 \int_{G_A}W h=-\int_\Sigma(YCf+f\partial_n Y).                         \tag{G6}
\]
Indeed the two Green integrands are \(Y\partial_N W-W\partial_N Y\) for the respective outward domain normals. The sphere term vanishes since both fields are outgoing. Local \(H^2\) up to \(\partial A\) bounds the trace and normal derivative of \(Y\) on \(\Sigma\) by \(K\|h\|_2\), using restriction of the \(H^2\) estimate to \(Q\). Density and duality bound \(\|W\|_{L^2(G_A\cap B_R)}\) by \(K\|f\|_2\).

For a pointwise far-field version use the adjoint test \(Y=U_A(\cdot;-\omega,1)\) with incident factor \(e^{-i\omega\cdot x}\). This is a mathematical test in a known domain, with no extra observation. The outgoing part has zero sphere pairing. For the incident factor the limit of
\(\int_{\partial B_D}(Y\partial_rW-W\partial_rY)\)
equals \(-F_W(\omega)=F_A(\omega)-F_O(\omega)\). Indeed exterior Green representation of an outgoing field gives the coefficient
\(\int_{\partial B_D}(W\partial_r e^{-i\omega\cdot x}-e^{-i\omega\cdot x}\partial_r W)\)
when the outgoing fundamental solution is \(e^{i|x-y|}/(4\pi|x-y|)\). Thus
\[
 F_A(\omega)-F_O(\omega)=\int_\Sigma (YCf+f\partial_nY).
\]
The local \(H^2\) bounds of these tests are uniform in \(\omega\) by the bounded smooth incident lifts. Reflection doubles the resulting upper bound at most when estimating \(F_A-F_B\).

To recover the two phases separately, note that \(\Im v_j\) solves the same room equation, has zero trace on \(I\), and has Robin datum
\[
 \partial_n\Im v_j+C\Im t_j=-H\overline{t_j}.
\]
This follows by taking the imaginary part of the equation with real \(g_j\). The room inverse bounds \(\|\Im v_j\|_{H^1}\le K\|t_j\|_2\). Combining this with the volume estimate for \(w-U\) proves (G2).

We next justify the interface \(L^2\) estimate all the way to the edge. For \(h\in C_c^\infty(\Sigma)\) use the outgoing \(Y\) in \(G_A\) solving \(LY=h\,\delta_\Sigma\) with zero Dirichlet trace. Its value is continuous across the open face and
\(\partial_nY_Q-\partial_nY_E=h\).
We claim
\[
 \|Y\|_{L^2(\Sigma)}+\|\partial_nY_Q\|_{L^2(\Sigma)}\le K\|h\|_2,        \tag{G7}
\]
with \(K\) independent of the distance of the support to \(\Gamma\).

To prove (G7), put \(G(x,y)=e^{i|x-y|}/(4\pi|x-y|)\), and first take the free layer \(S h=\int_\Sigma G(x,y)h(y)\,dS_y\). The density extends by zero smoothly on \(\partial B\). The potential has the stated jumps. In detail, its distributional equation follows from the fundamental solution. Locally subtract a continuous piecewise smooth function with the same derivative jump, such as \(-h(y)t_+\) times a cutoff in signed distance \(t\) into the plus side \(E\). The difference has \(L^2_{\rm loc}\) forcing and is locally \(H^2\) by interior elliptic regularity. This proves the jumps and piecewise \(H^2\) traces for the smooth densities used here. The trace on \(\Sigma\) is bounded on \(L^2\) by the weak singularity \(|x-y|^{-1}\). The one-sided derivative is bounded too. At a small normal offset \(\tau\) from a point \(x\in\partial B\) the derivative kernel is bounded in local charts by
\[
 K\left(1+|x-y|^{-1}+
          \frac{|\tau|}{(|x-y|^2+\tau^2)^{3/2}}\right),
\]
since \(|n(x)\cdot(x-y)|\le K|x-y|^2\). Both surface integrals of this majorant, in either variable, are uniformly bounded in \(\tau\). Schur's inequality and the one-sided trace limit give the bound.

The transverse layer \(S h|_{\partial A}\) has \(H^1(\partial A)\) norm at most \(K\|h\|_2\). To check this use edge coordinates \((s,\theta)\) on \(\Sigma\), \(s>0\), and \((y,\varphi)\) on \(\partial A\), with \(y\) signed. In nearby charts transversality makes the squared distance comparable to \(s^2+y^2+(\theta-\varphi)^2\), with bounded area densities. The kernel and its first derivatives are bounded by \(K\) times the reciprocal of that expression. Integrating in the edge variable gives a multiple of \(1/(s+|y|)\). The weights \(s^{-1/2}\) and \(|y|^{-1/2}\) satisfy the two Schur inequalities by scaling the integral of \(t^{-1/2}/(1+t)\) on \((0,\infty)\). This argument works in both directions, and the remaining separated pieces have bounded kernels. In particular it controls even derivatives transverse to the target face.

Correct \(S h\) by an outgoing homogeneous Dirichlet solution in \(G_A\) with boundary value \(-S h|_{\partial A}\). This correction has \(H^1\) trace and \(L^2\) normal derivative on \(\partial A\) with the same bound by (G4). Its exterior representation consists of single and double layers on the closed smooth surface \(\partial A\). The single layer, its first derivatives, and the undifferentiated double layer obey exactly the transverse bounds just proved. For a first derivative of the double layer, write \(N(y)\) for either choice of unit normal on \(\partial A\), and sum in \(k\):
\[
 \partial_{x_i}(N_k\partial_{y_k}G)
 =-(N_k\partial_{y_i}-N_i\partial_{y_k})\partial_{y_k}G
     -N_i\Delta_yG.
\]
The bracketed vector field is tangent to the closed source surface. Integrate it by parts there onto the \(H^1\) density and include its bounded surface divergence. The remaining term has \(\Delta_yG=-G\) since the open target face is disjoint from \(\partial A\). This reduces every kernel to the transverse estimates. The correction therefore proves (G7) for the sum \(Y\).

Use the two Green identities again, now with zero volume forcing on each open piece. The interface term gives
\[
 0=-\int_\Sigma\left(YCf+f\partial_nY_Q+W_E h\right),
 \qquad W_E|_\Sigma=-f_A.
\]
This identity is valid also at the level of weak normal traces by density of tests vanishing on the other physical face and the variational Robin equation. In particular the test \(Y_Q\) vanishes on \(I\). No trace of a derivative concentrated on an edge is added to the prescribed weak data. Hence \(\|f_A\|_2\le K\|f\|_2\) by (G7) and density. Finally \(\|f\|_2\le(2/c)^{1/2}\sqrt{\Phi}\).

## G5. Reverse estimate for the physical trace

Let \(\widetilde{f_A}\) be \(f_A\) extended by zero to \(M\Sigma\). This is the trace of \(U-Z\) on \(\partial E\), belongs to \(H^1(\partial E)\) by smoothness of \(U\) and zero physical wall trace at the edge, and
\[
 d=\partial_n(U-Z)|_\Sigma=(T_+\widetilde{f_A})|_\Sigma .
\]
Take \(d_1=\Re d,d_2=\Im d\), \(f_{A,1}=\Re f_A,f_{A,2}=\Im f_A\). The problem for \(U_j-v_j\) has zero data on \(I\) and Robin data \(d_j+C f_{A,j}\) on \(\Sigma\). For arbitrary \(h\in L^2(\Sigma)\), let \(z\) solve the same homogeneous room equation with Robin datum \(h\) and zero trace on \(I\). Then
\[
 \int_\Sigma h(f_{A,j}-t_j)=\int_\Sigma (\gamma z)(d_j+C f_{A,j}).
\]
To estimate the \(d_j\) term, use the two combinations of
\(T_+\widetilde{f_A}\) and \(T_-\overline{\widetilde{f_A}}\)
giving the real and imaginary parts. Move each operator by bilinear symmetry to the zero extension of \(\gamma z\). Its \(H^1(\partial E)\) norm is at most \(K\|h\|_2\) by G2. Thus (G4) bounds the right hand side by \(K\|h\|_2\|f_A\|_2\). This proves \(\sum_j\|t_j\|_2\le K\|f_A\|_2\), and finishes (G1).

Consequently fixed bounded coercive choices of the auxiliary impedance on the same geometry give comparable \(\sqrt\Phi\) by comparison through \(\|f_A\|_2\). This does not justify adding slopes across different objectives without the constants.

## G6. Full spectral band and pressure estimates

Use the Dirichlet Laplacian on the bounded room, with its real orthonormal eigenbasis by compactness and self-adjointness of the shifted form inverse. The domain is \(H^2(Q)\cap H^1_0(Q)\) by G2. For arbitrary \(h\in L^2(Q)\) let \(Y\) be the Dirichlet inverse of \(L\) on the complement of the band, with forcing \((1-P_\delta)h\). Then
\[
 \|Y\|_{H^2(Q)}\le K\delta^{-1}\|h\|_2 .
\]
Indeed its \(L^2\) norm is at most \(\delta^{-1}\|h\|_2\) by expansion, its gradient is bounded using the energy identity, and the Dirichlet estimate applies. Green's identity gives
\[
 \int_Q v_j(1-P_\delta)h=-\int_\Sigma t_j\,\partial_nY .
\]
The \(L^2\) trace bound for this derivative proves \(\|(1-P_\delta)v_j\|_2\le K\delta^{-1}\sqrt\Phi\). Taking \(Y=P_\delta h\) instead, the same Green identity with left side \(\int_Q v_j LP_\delta h\) and \(\|P_\delta h\|_{H^2}\le K\|h\|_2\) gives \(\|LP_\delta v_j\|_2\le K\sqrt\Phi\).

For a real \(\Psi\in H^2(Q)\) vanishing on \(I\), subtract the Green identities for \(\Re v_j\) and \(e_j\):
\[
 \int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)
   =\int_\Sigma(\gamma\Psi)\Re(Ct_j)+\int_\Sigma(\Re t_j)\partial_n\Psi
      +\int_Q(\Re v_j-e_j)L\Psi+\int_Q\Psi L e_j .
\]
This proves the pressure bound and its complexified version. Using (G2) for the real parts gives the other claims of (G3).

Here are two lower bounds. Take any finite collection of real tests \(\Psi_a\) as above. Define \(G_{aj}=\int_\Sigma(\gamma\Psi_a)g_j\) and \(D_\delta e=(\int_\Sigma(\gamma\Psi_a)\partial_n e)_a\) for real \(e\) in the band. Denote by \(P_D\) the orthogonal projection onto the range of \(D_\delta\) in the finite test space. If \(K\) is the bound in (G3), then
\[
 \sqrt\Phi\ \ge\
 \frac{\delta\|(\mathrm{Id}-P_D)G\|_{\rm F}}
      {\sqrt{2}K(\sum_a\|\Psi_a\|_{H^2}^2)^{1/2}} .                      \tag{G8}
\]
Here \(\|\cdot\|_{\rm F}\) is Frobenius norm and at least one test is nonzero. If the band rank is at most one, the numerator norm is at least the smaller singular value of a two-column \(G\) of full rank. Such tests always exist. The smooth real functions supported inside \(\Sigma\) separate \(g_1,g_2\) by G3, and lift by normal extension and cutoff to smooth tests avoiding \(I\). This yields a positive lower bound whenever the band rank is too small. For a fixed room the same method detects failure of exact conormal membership even at arbitrary multiplicity by taking a narrow band containing only the eigenvalue 1, or no eigenvalue. Indeed smooth tests can be chosen injective on the finite real span of \(g_1,g_2\) and all conormals in that band. The numerical value of (G8) requires actual estimates of its operator constants and spectral projections.

A different lower bound uses a fixed subregion \(D\Subset Q\). Define the smallest singular value
\[
 \mu=\min_{a_1^2+a_2^2=1}\|a_1U_1+a_2U_2\|_{L^2(D)}>0
\]
for nonempty open \(D\), by continuation to infinity. Subtracting \(e_j\) from \(U_j\) in (G3) shows that, if \(\sqrt\Phi<\delta\mu/(2\sqrt 2 K)\), the two \(e_j\) span a plane with smallest singular value at least \(\mu/2\) in the room norm. Every unit vector of this plane has \(L\)-image of norm at most \(2\sqrt2 K\sqrt\Phi/\mu\). Hence at least two Dirichlet eigenvalues, counted with multiplicity, lie within this distance of 1. Otherwise a vector of the plane orthogonal to that smaller spectral subspace contradicts its norm bound by eigenfunction expansion. This uses both real phases of the *same* incident wave.

## G7. Consequences for a controlled family

All estimates hold locally uniformly over compact smooth families of nondegenerate one-room configurations. Here this means compact in common smooth ambient coordinate charts carrying all faces and seams and preserving the stated hypotheses, with parameters \(C\) continuous in pulled-back \(L^2\) operator norm and \(c\) uniformly positive. Indeed local ellipticity, chart bounds, partitions, trace estimates, the crossing kernel comparisons and the normal sign bounds in G2 and G4 are uniform on sufficiently small chart neighborhoods. After pullback by smooth ambient changes fixed outside a ball, the volume and surface coefficients of the variational forms vary in operator norm. The bounded inverses at each configuration stay bounded nearby by the Neumann series. The same proof applies to \(U\) and its local derivatives via smooth Dirichlet regularity and the prescribed incident lifts. A finite cover suffices. Thus one can also choose a uniform positive lower bound for \(\mu\) by local interior balls and continuity. Bounds need not persist if charts collapse or invertibility constants diverge. In particular the estimates do not infer compact geometry from small error.

Here is a direct test of a physical exterior logarithm. Fix \(O\) and a smooth edge arc with smoothly varying transverse coordinates \((a,u)\) vanishing at the edge and a longitudinal parameter \(\theta\). Work in a closed angular interval strictly inside \(E\), writing \((a,u)=d(\cos\varphi,\sin\varphi)\). Set \(d=r s,\ 1<s<2\). On the arc and interval assume the following actual expansion in \(L^2(ds\,d\varphi\,d\theta)\) as \(r\downarrow0\):
\[
 Z=\sum_{j=0}^{l} (rs)^j B_j(\varphi,\theta)
      +(rs)^l A(\varphi,\theta)\log(rs)+o(r^l),
 \qquad \|A\|_2>0,                                                     \tag{G9}
\]
with integer \(l\ge0\). One can use both fields multiplied by the same smooth positive weight instead. Assume a common bound for the transverse derivatives of \(U\) up to order \(l+1\) on the radial segments to the edge. This holds on the compact families specified above. Let \(\Pi\) project in \(L^2(1,2;ds)\) off all powers \(1,s,\dots,s^l\). Then
\[
 \|\Pi Z\|=r^l\|\Pi(s^l\log s)\|_2\|A\|_2+o(r^l),\qquad
 \|\Pi U\|\le K_l r^{l+1}.
\]
The first coefficient is positive by independence from the polynomial span. The second bound follows by one-sided Taylor expansion along each ray, whose interior lies entirely in \(E\). Hence for all sufficiently small \(r>0\) the volume norm of \(Z-U\) on the patch is at least
\(\tfrac12 c_0 r^{l+1}\|\Pi(s^l\log s)\|_2\|A\|_2\),
where \(c_0^2r^2\) bounds its physical volume density below in these variables. Equation (G2) yields
\[
 \Phi\ \ge\ \frac{c_0^2}{4K^2}\,r^{2l+2}
              \|\Pi(s^l\log s)\|_2^2\,\|A\|_2^2 .                        \tag{G10}
\]
One fixed small radius works for the controlled family. For an individual wall the same argument gives exclusion with a radius allowed to depend on it. This distinguishes the obstruction to exact matching from a uniform positive infimum. The assertion is conditional on an actual expansion of the specified exterior solution. No nonzero coefficient for a particular envelope follows from formal incompatibility tests on arbitrary leading data alone.

Finally, (G1) detects a nonzero reflected-wall reading at an interior point of \(\Sigma\). If \(|f_A(P)|\ge a>0\) and its tangential derivative is bounded by \(J\) on a surface disk of intrinsic radius \(r_0>0\) about \(P\), then
\[
 \sqrt{\Phi}\ge \frac{a}{2K^2}
       |\operatorname{disk}_{\Sigma}(P,\min(r_0,a/(2J)))|^{1/2}
\]
with the evident interpretation at \(J=0\) and with \(K\ge1\) enlarged as in (G1). This test requires the stipulated interface. It does not transfer a reading from another room or another material.


## B3. Odd cancellation for the true exterior Dirichlet map

For a smooth wall datum \(f\) on \(\partial A\), let \(\mathscr P_A f\) be the trace on \(\Sigma\) of the outgoing exterior Helmholtz solution with that Dirichlet value. This is a complex-linear map. We claim
\[
 \|\mathscr P_A f\|_2\le K\|f\|_{L^2(\partial A)},\qquad
 \|\mathscr P_A f\|_2=o(1)\|f\|_{L^2(\partial A)}
                                                                         \tag{B5}
\]
where the second estimate applies to data supported in \(s\le R\) on the two geodesic arms and satisfying \(f(Y_+)=-f(Y_-)\) at equal \((s,\theta)\). The small factor is uniform in all such functions, including rapidly oscillating ones, as \(R\to0\).

For the first estimate use the outgoing Dirichlet adjoint test \(L_0 Y=h\delta_\Sigma\), \(L_0=-\Delta-1\), with smooth \(h\) of compact support in the open face. The transverse Schur argument of G4 gives
\[
                       \|\partial_N Y\|_{L^2(\partial A)}\le K\|h\|_2 .
\]
Indeed the free single layer on \(\Sigma\) has this normal derivative bound and its Dirichlet trace on \(\partial A\) has \(H^1\) norm \(O(\|h\|_2)\). Both follow by integrating the crossing kernel bounded by \(K/(s^2+v^2+|\theta-\varphi|^2)\) first in the edge variable, then using the Schur weights \(s^{-1/2},v^{-1/2}\) on the two positive distances. The smooth exterior correction has the same derivative bound by the Dirichlet-to-Neumann estimate (G4). The bilinear Green identity against the outgoing solution with trace \(f\) and density of these \(h\)'s prove the first claim.

Use the free outgoing kernel \(G_0(X,Y)=e^{i|X-Y|}/(4\pi |X-Y|)\) and the double layer
\[
             \mathscr D f(X)=\int_{\partial A}
                            \partial_{N(Y)}G_0(X,Y)f(Y)\,dS_Y .
\]
Its exterior trace is \(\frac12 f+K_A f\), where \(K_A\) is the ordinary boundary integral with the weakly singular kernel. To check the sign, for the Laplace kernel \(1/(4\pi |X-Y|)\) its double layer of density one vanishes outside by the divergence theorem. The boundary integral at a point is \(-1/2\) by applying the same theorem inside with a small ball about the point removed, since the removed spherical cap has asymptotically half the sphere area. For smooth \(f\), subtract its value at the limiting point in the singular integral. The remaining density vanishes linearly there and one can pass to the normal trace by splitting off a small disk, using the local normal-offset bound of G4. The Helmholtz-minus-Laplace derivative kernel is bounded and contributes no jump. This proves the formula. The boundary kernel is bounded by \(K/|X-Y|\), since the normal displacement of a second wall point from the tangent plane is quadratic. Thus for data supported in the shrinking strip,
\[
                           \|K_A f\|_2=o(1)\|f\|_2.
\]
Indeed the part with \(|X-Y|\le\delta\) has operator norm \(O(\delta)\) by Schur's inequality. The remaining bounded kernel costs at most \(K_\delta\sqrt R\,\|f\|_2\) by the strip area. By uniqueness
\[
                   \mathscr P_A f=2(\mathscr D f)|_\Sigma
                                           -2\mathscr P_A(K_A f).
\]
For smooth inputs the double layer has the usual piecewise \(H^1\) regularity used here. One direct justification is to lift its value jump \(f\) by a smooth extension on one side constant to first order along wall normals and zero on the other side. Its normal derivative jump is zero. Subtracting the lift cancels the distributional double-layer source since \(L_0 G_0=\delta\) and the source of \(\mathscr D f\) acts by \(\int f\partial_N\) on a test. The remaining volume source is locally \(L^2\), giving local \(H^2\) by interior elliptic regularity. Hence the trace identity also defines the needed Dirichlet correction in the usual Sobolev setting.

It remains to compare the two cross kernels. Use \(X=X(s,\theta)\) and \(Y=Y_\pm(v,\varphi)\), with both \(s,v>0\). Write \(D^2=s^2+v^2+(\theta-\varphi)^2\) in nearby arclength charts. The unit tangent of \(\Sigma\) into the face, orthogonal to \(\Gamma\), is \(N\) at the edge, since this face goes into \(G_A\). The two \(Y\) tangents are opposite and orthogonal to it. Taylor expansion of the smooth embeddings gives
\[
 |X-Y|^2=D^2+O(D^3),\qquad N(Y)\cdot(X-Y)=s+O(D^2).
\]
The two area densities for \(Y_\pm\) are \(1+O(v)\). Thus the two kernels including those densities each equal
\[
                        \frac{s}{4\pi D^3}+O(D^{-1}).
\]
The leading term cancels for the odd data, with no replacement of a measured surface density by an assumed constant. The difference kernel is square integrable in the two surface variables since \(D^{-2}\) is integrable in \(s,v,\theta-\varphi\) near zero. Its Hilbert-Schmidt norm with the source restricted to \(v\le R\) tends to zero by absolute continuity, uniformly by the common geometric majorant. Separated chart pairs have smooth bounded kernels. This and the estimate for \(K_A\) prove (B5).



# The true field of the intersection material controls the moving-envelope objective

This author proof for CR VI concerns the one-room mirror geometry of G1. It supplies a quantitative test when the exposed arm is released. One can keep the buried arm fixed and recompute the entire pressure objective for different exposed arms. Up to bounded factors this amounts to evaluating one actual incident-plus-outgoing field on the new test face. The intersection material used for that field is an auxiliary Lipschitz obstacle, with a \(3\pi/2\) exterior angle. The proof handles the missing edge regularity for the operator estimate.

## K1. Result

Work at \(k=1\), with \(M(x,y,z)=(-x,y,z)\) and unit incident field \(p=e^{iz}\). Use exactly the assumptions, domains and signs of G1 in the two-sided trace proof. Put
\[
         D=A\cap B,\qquad G_D=\mathbb R^3\setminus\overline D .
\]
Its boundary is \(I\cup MI\cup\Gamma\). Indeed away from the seam the partition and the definition of the buried face give precisely these two open boundary pieces, and the crossing has one quadrant of intersection at the seam. Locally the closure of the open intersection is the intersection of the closures, by transversality there and by the smooth sides elsewhere. The exterior consists of \(E,Q,MQ,\Sigma,M\Sigma\), with the two open faces joining the respective adjacent open pieces. In particular it is connected. The boundary is Lipschitz, with exterior angle \(3\pi/2\). We use its genuine sound-soft total \(Y\), defined using the exact same incident plane and the Sommerfeld condition. It satisfies \(Y\circ M=Y\) by uniqueness. No smoothness condition on this auxiliary material beyond those stated is needed.

Write \(X=L^2(\Sigma;\mathbb C)\). For \(h\) smooth and compactly supported on the open face, solve the **outgoing, zero-incident** problem on \(G_A\) with value \(h\circ M\) on \(M\Sigma\) and zero value on \(I\). Define \(P h\) as its trace on \(\Sigma\). The map extends boundedly to \(X\), and
\[
       \|P\|_{\rm ess}\le 1/\sqrt 2,\qquad
       \mathrm{Id}-P:X\longrightarrow X
                     \text{ has a bounded inverse}.                    \tag{K1}
\]
The physical trace \(\chi_c=U_A|_\Sigma\) satisfies
\[
        \chi_c=(\mathrm{Id}-P)Y|_\Sigma,\qquad
        K^{-1}\|Y|_\Sigma\|_2\le\sqrt\Phi
                          \le K\|Y|_\Sigma\|_2 .                         \tag{K2}
\]
The objective uses the current envelope total \(Z\), its true conormal, and both room problems of G1, including all Dirichlet resonances. The constants are uniform on compact smooth families with fixed positive margins as in G7, using a continuous bounded coercive impedance prescription after surface pullback. In particular a fixed choice \(C=i\,\mathrm{Id}\) is available. If the buried arm and its mirror are unchanged then the auxiliary obstacle \(D\) and its total \(Y\) are unchanged. Both inequalities hold for every such exposed-arm change retaining the hypotheses. In contrast the envelope \(O\), the surface \(\Sigma\), the operator \(P\), and the actual pressure used in \(\Phi\) generally change.

## K2. The one-sided transfer at the seam

Use the smooth physical wall of \(A\), its outward material normal \(N\), and the solution map \(\mathscr P_A\) of B3 from arbitrary wall values to the interior test trace. We recall the ingredients of B3. For a smooth wall value \(f\), the outgoing solution with this value has trace on \(\Sigma\)
\[
       \mathscr P_A f=2\mathscr D f|_\Sigma-2\mathscr P_A K_A f,
 \qquad
       \mathscr D f(X)=
         \int_{\partial A}\partial_{N(Y')}\!
         \left(\frac{e^{i|X-Y'|}}{4\pi |X-Y'|}\right)f(Y')\,dS_{Y'} .
\]
Here \(K_A\) is the double layer boundary integral, with trace from \(G_A\) equal to \(\frac12\mathrm{Id}+K_A\). Its kernel is bounded by a constant times reciprocal distance on the smooth two-dimensional wall. Cutting it off at distance \(\delta\) discards an operator of norm \(O(\delta)\) by Schur's inequality and leaves a Hilbert-Schmidt operator. Thus \(K_A\) is compact. B3 proves \(\mathscr P_A\) bounded on \(L^2\) by the transverse Schur bounds and the smooth-wall Dirichlet estimate of G4. Equivalently, pairing against an outgoing solution with surface density \(h\delta_\Sigma\) and zero wall trace, its normal derivative on the wall is bounded by \(K\|h\|_2\) by the free layer and smooth Dirichlet correction. This yields precisely the bounded extension by duality. We use these results with \(f|_{M\Sigma}=h\circ M,\ f|_I=0\). The map \(h\mapsto f\) is an isometry.

Write \(X(s,\theta)\in\Sigma\) in intrinsic distance from the seam and seam arclength, and \(Y'(v,\varphi)=MX(v,\varphi)\). At each seam point the two unit inward face directions are orthogonal, with the one into \(\Sigma\) equal to \(N\) of \(A\). The edge direction is orthogonal to both. In particular close to the diagonal on the seam, with \(z\) the signed short arclength difference and \(r=(s^2+v^2+z^2)^{1/2}\),
\[
  |X-Y'|^2=r^2+O(r^3),\qquad N(Y')\cdot(X-Y')=s+O(r^2).
\]
The arclength interval can be taken periodic. After unitary conversion to \(ds\,d\theta\) and \(dv\,d\varphi\) the area factors differ from one by \(O(r)\). The kernel of \(2\mathscr D\) on this collar therefore differs from
\[
                        \frac{s}{2\pi(s^2+v^2+z^2)^{3/2}}               \tag{K3}
\]
by \(O(1/r)\). This error has square integrable kernel since \((s,v,z)\) have three dimensions. Outside any such common collar and small arclength difference the two surfaces are separated except where the cutoff is already one near the seam diagonal. The remaining kernels there are square integrable. We may use a fixed cutoff between zero and one on (K3), identically one near that diagonal. Consequently \(P=P_0+P_1\), with \(P_1\) compact and \(P_0\) this cutoff kernel in the unitary collar coordinates.

Integrating in \(z\) on the entire real line bounds the integral of the nonnegative kernel by \(s/(\pi(s^2+v^2))\). With Schur weights \(s^{-1/2},v^{-1/2}\) the two constants are
\[
     \frac1\pi\int_0^\infty\frac{t^{-1/2}}{1+t^2}\,dt
        =\frac1\pi\int_0^\infty\frac{t^{1/2}}{1+t^2}\,dt
        =\frac1{\sqrt2}.
\]
For example substitution \(t=u^2\) in the first integral reduces it to the integral of \(2/(1+u^4)\) on the positive half-line, evaluated by the two real quadratic factors of \(1+u^4\). The second follows by inversion. Hence \(\|P_0\|\le1/\sqrt2\). In particular \(\mathrm{Id}-P\) has Fredholm index zero by factoring out the invertible \(\mathrm{Id}-P_0\) and using the Fredholm alternative for a compact operator. It remains essential to prove injectivity for the \(L^2\) extension.

## K3. The potential of an \(L^2\) fixed point

Suppose \(Ph=h\). Approximate \(h\) in \(L^2\) by \(h_j\) smooth with compact support on the face, and let \(W_j\) be the outgoing solutions on \(G_A\) defining \(P h_j\). They converge in \(L^2\) on every bounded part of this exterior, including up to its wall. In fact
\[
 \|W_j\|_{L^2(G_A\cap B_R)}\le K_R\|h_j\|_2.
\]
For smooth compactly supported volume tests \(a\), this follows by the bilinear Green formula against the zero-Dirichlet outgoing solution of \(L V=a\) on \(G_A\), \(L=-\Delta-1\), since \(\|\partial_N V\|_{L^2(\partial A)}\le K_R\|a\|_2\) by the smooth-boundary \(H^2\) estimate. The outgoing sphere pairing cancels. Apply the bound to differences. Write \(W\) for the limit. Interior regularity gives smooth convergence on compact interior sets. The exterior of a large sphere is still outgoing by continuity of the exterior representation from the sphere and local smooth convergence there. On the open buried wall \(I\) the limit is smooth up to the boundary with zero value by local homogeneous Dirichlet estimates, since all \(W_j\) have zero trace there. On the open interior test face \(\Sigma\) the value of \(W\) is \(h\) almost everywhere by interior convergence and \(P h_j\to h\) in \(L^2\).

The following small tube bound will be needed. If \(T_r\) is the part of \(G_A\) within distance \(r\) of \(\Gamma\), then
\[
                      \|W\|_{L^2(T_r)}\le K r^{1/2}\|h\|_2 .            \tag{K4}
\]
Indeed take volume tests \(a\) supported there. They have dual norm at most \(K r\|a\|_2\) on the truncated exterior \(H^1\) space with zero wall trace. In wall normal coordinates integrate each zero-trace test function in the normal direction using its first derivative, since the tube lies within distance \(r\) of the physical wall. Thus \(\|V\|_{H^1}\le K r\|a\|_2\) by the truncated zero-boundary inverse, and locally \(\|V\|_{H^2}\le K\|a\|_2\) at the wall. The elementary multiplicative trace estimate
\[
  \|\nabla V\|_{L^2(\partial A)}^2
     \le K\|V\|_{H^1}\|V\|_{H^2}
\]
with the right side on a fixed collar follows by integrating the derivative of a cutoff times \(|\nabla V|^2\) along wall normals. This gives (K4) by the same pairing and passage to the limit.

On \(E\) the field \(W\) is symmetric. To see this without assuming an \(H^1\) trace solution for \(h\), use the difference \(W_j-W_j\circ M\) there. Its traces are \(P h_j-h_j\) on \(\Sigma\) and the reflected negative on \(M\Sigma\). These tend to zero in \(L^2\). Pair against the zero-Dirichlet outgoing solution in \(E\) with arbitrary smooth compact interior volume test as right side. Its wall normal derivative is \(L^2\) by the right-angle \(H^2\) estimate of G2. The boundary pairing tends to zero and the outgoing sphere term vanishes. Thus \(W=W\circ M\) in \(E\). Define \(\mathcal W\) on \(G_D=G_A\cup G_B\) using \(W\) on \(G_A\) and \(W\circ M\) on \(G_B\). These definitions agree on the open overlap \(E\), so this is an outgoing homogeneous solution there and throughout \(G_D\). It has zero trace and smoothness up to each of \(I,MI\) away from \(\Gamma\). It obeys (K4) on the whole edge tube of \(G_D\), up to a fixed factor, by reflection. At this point ordinary energy uniqueness on \(G_D\) would require justification because \(\mathcal W\) has only a bulk estimate near the edge.

## K4. Decay of energy tests in the reentrant exterior

Let \(V\) now be the energy solution on \(G_D\) with zero boundary trace and compact smooth interior right side \(a\), outgoing at infinity. It exists by the Lipschitz exterior inverse. For any fixed \(\beta\) with \(1/2<\beta<2/3\) and sufficiently small \(r\) depending on the support of \(a\), it satisfies
\[
 \|\nabla V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
   +r^{-1}\|V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
                              \le K_a r^\beta .                        \tag{K5}
\]
We give the energy argument. Use simultaneous coordinates for the two smooth crossing walls, with transverse axes their signed distances and last coordinate the arclength of the nearest point on \(\Gamma\). At the seam the differential is orthogonal. These coordinates are smooth in a sufficiently small tube by the inverse function theorem with compactness. The exterior is a fixed sector of angle \(3\pi/2\) times the periodic edge, because both material wall equations give exact signed coordinate planes. In transverse polar coordinates \((t,\varphi)\) write \(\nabla_0=(\partial_t,t^{-1}\partial_\varphi,\partial_\theta)\). With \(w\) the pullback of \(V\), the transformed integrated gradient form has matrix \(A_0=\mathrm{Id}+O(t)\) in this frame, and the volume density for the lower order term is \(b_0=1+O(t)\), with product measure \(d\mu=t\,dt\,d\varphi\,d\theta\). Write
\[
                 J(r)=\int_{t<r} |\nabla_0 w|^2\,d\mu .
\]
The angular Dirichlet Poincaré inequality gives \(\|w(r,\cdot)\|_2\le(3/2)\|\partial_\varphi w(r,\cdot)\|_2\) on almost every section, by the interval length and the first sine eigenfunction. It gives \(\int_{t<r}|w|^2\,d\mu\le (9/4)r^2 J(r)\).

For almost every small \(r\) the homogeneous equation on this tube yields
\[
 \int_{t<r} ( \overline{\nabla_0 w}\cdot A_0\nabla_0 w-b_0|w|^2 )\,d\mu
       =\Re\int_{t=r}\overline w\,(A_0\nabla_0 w)_t\,r\,d\varphi\,d\theta .
\]
Use a cutoff approximating the characteristic function of \(t<r\) times \(w\) as weak test and apply differentiation of the section integrals. There is no removal at the edge, since \(V\) is the energy solution. The left side is at least \((1-Kr)J(r)\). At the section, the leading product is bounded by
\[
     \frac32 r\,\|r^{-1}\partial_\varphi w\|_2
                      \|\partial_t w\|_2\le \frac34 r J'(r)
\]
with section norms taken in \(r\,d\varphi\,d\theta\). The coefficient error is bounded by \(K r^2 J'(r)\) by the same Poincaré inequality. Consequently \(r J'(r)\ge 2\beta J(r)\) for sufficiently small radii. Monotonicity of \(r^{-2\beta}J(r)\) gives \(J(r)\le K_a r^{2\beta}\). Together with the interior tube Poincaré estimate and equivalence to the physical distance this proves (K5).

## K5. Removing the edge, invertibility and the true trace

Choose \(\eta_r\) smooth, zero within distance \(r\) of \(\Gamma\), equal to one beyond \(2r\), with derivatives through order two bounded by \(K r^{-j}\) at order \(j\). A cutoff of the radial distance in the smooth normal tube has these properties. In the Green identity on \(G_D\) pair \(\mathcal W\) against \(\eta_r V\). Both have zero values on the two open boundary pieces where the test is active, and the sphere term cancels by outgoing radiation. The cutoff avoids the only edge. Thus for sufficiently small \(r\)
\[
    \left|\int_{G_D}\mathcal W a\right|
       \le K\|\mathcal W\|_{L^2(T_{2r}^D)}
          \left(r^{-1}\|\nabla V\|_{L^2(T_{2r}^D)}
                       +r^{-2}\|V\|_{L^2(T_{2r}^D)}\right)
       \le K_a\|h\|_2 r^{\beta-1/2}
\]
where \(T_{2r}^D\) is the full tube in \(G_D\). Here only the commutator of \(L\) with the cutoff occurs. The last exponent is positive. Hence \(\mathcal W=0\) by arbitrary tests and \(h=0\) by its trace on the open \(\Sigma\). This proves (K1).

Now \(Y-U_A\) on \(G_A\) is outgoing with zero incident term and value zero on \(I\). On \(M\Sigma\) its trace is \((Y|_\Sigma)\circ M\) by symmetry. This is valid in the energy trace sense on the whole wall since the restriction of \(Y\) to \(G_A\) is locally \(H^1\) up to that wall. The \(L^2\) extension of the solution-trace map agrees with the energy solution on this datum. Indeed approximate the entire wall datum in \(H^{1/2}(\partial A)\) by smooth wall values, use continuity of the energy inverse and of the \(H^1\) trace on the interior test face by restriction to \(Q\), and use the \(L^2\) continuity of the full wall map \(\mathscr P_A\). The approximating wall values need not be supported on a single arm. We obtain \((Y-U_A)|_\Sigma=P(Y|_\Sigma)\), proving the identity in (K2). The two bounds follow from (K1) and (G1), using the actual \(Z,g,C\) of the configuration under test.

## K6. Uniformity on moving compact families

Here are details ensuring uniform invertibility in (K1). Use a convergent sequence of the smooth geometries with the stated margins. Identify the faces and walls by smooth maps with unitary area weights. Near the seam use geodesic face distances and a common edge coordinate \(\theta\) from a fixed reference. If its arclength density for the current geometry is \(c(\theta)\), the transformed leading kernel in (K3) becomes
\[
      \frac{c(\theta)s}
          {2\pi(s^2+v^2+c(\theta)^2 z^2)^{3/2}} .
\]
Indeed the two square-root area weights multiply to \(c(\theta)+O(r)\), and the arclength difference equals \(c(\theta)z+O(z^2)\). These identifications can be continued to the remaining faces by a smooth chart change in the ordinary collar. For example near a limiting geometry, a \(C^\infty\)-small discrepancy of two collar maps is interpolated to zero on a fixed intermediate collar using the exponential chart of the limiting face, with small \(C^1\) error and hence preserving invertibility. The wall identification uses the same signed geodesic distances on its two halves. In these coordinates the error kernel in K2 is uniformly \(O(1/r)\) and converges in Hilbert-Schmidt norm by dominated convergence. The leading kernels converge in operator norm since their difference is bounded by a constant times the sup difference of the arclength densities times (K3), with a uniform positive lower bound for the densities. The separated portions also converge in Hilbert-Schmidt norm.

The compact operators \(K_A\) in K2 converge in norm by the uniform \(O(\delta)\) estimate and convergence of the kernels off the diagonal. The maps \(\mathscr P_A\) are uniformly bounded by the transverse argument of B3. They converge strongly on smooth wall tests by continuity of the pulled-back smooth exterior solutions in \(H^1\) using the truncated form, followed by the trace on the transported room. Equivalently use smooth ambient identifications carrying the walls and test faces for this argument. Any change between convergent coordinate identifications acts strongly continuously on \(L^2\) by approximation with smooth functions. Thus the convergence holds on all fixed wall tests by uniform boundedness. Composition on the right by a fixed compact operator upgrades strong to norm convergence, by finite-rank approximation. This proves norm convergence of the compact correction \(\mathscr P_A K_A\) after the isometric extension from the positive arm. Altogether \(P\) converges in norm to the operator of the limit. The bounded inverse of \(\mathrm{Id}-P\) at that limit persists by the Neumann series. Subsequence compactness and G7 give the asserted uniform version of (K2).

## K7. Scope of the test

Holding the buried arm fixed, any vanishing limit of the actual pressure error on a controlled family forces the full exposed test face of the limit to lie in the two-phase zero set of **one** actual \(Y\). An open patch on which the modulus of \(Y\) has a positive lower bound over the swept patch gives a uniform obstruction whenever the swept areas are bounded below and the constants in (K2) are controlled. These statements apply to movements of the envelope and use its recomputed pressure in the objective. The upper bound in (K2) also certifies strict improvement if the new value norm relative to the old is below the reciprocal product of the comparison constants. It does not imply monotonic decrease from an arbitrary reduction of that norm. The auxiliary domain \(D\) has a reentrant corner and has only been used as an auxiliary scattering problem. No proposed change may replace either of the two required smooth physical materials by \(D\).


# A necessary condition on the buried arm alone, with infinite rank in every open patch

Author proof for CR VI. In the one-room mirror geometry one can let the envelope move without any prior restriction on the new exposed shape. The true field of the intersection material has a reentrant-edge coefficient which that release cannot change. At any buried arm, the coefficients have arbitrarily many independent real differentials under changes supported in an arbitrary prescribed open patch of the buried face. This yields an open dense exclusion of buried arms even against **all** smooth exposed continuations in the model. On a controlled family a nonzero coefficient also bounds the actual pressure objective from below. The exceptional buried arms remain candidates, with further conditions unproved.

## F1. Precise setup and assertions

Use the one-room mirror geometry of G1 in the two-sided trace proof, with true incident \(e^{iz}\), model frequency one and \(B=MA\), \(M(x,y,z)=(-x,y,z)\). Use \(D=A\cap B\), its exterior \(G_D\) and its actual Dirichlet total \(Y\) of K1 in the intersection proof. In particular \(\partial D=I\cup MI\cup\Gamma\), \(G_D=G_A\cup G_B\) is connected and has angle \(\alpha=3\pi/2\) at the smooth closed seam. The only condition on the exposed continuation of \(I\) is that the resulting materials retain the stated geometry, including their true smooth joining and all the physical conditions. The assignment of the two buried sides is fixed. Thus \(I,MI,\Gamma\) determine \(D\). For example this follows from the separation by the prescribed two faces and their interior sides, since every component of their complement meets one of those faces locally and the unbounded component is exterior.

Take local signed distances to the smooth extensions of the two crossing walls, together with the arclength \(\theta\) of the nearest point on \(\Gamma\). The distance pair has polar coordinates \((r,\varphi)\) oriented so the exterior occupies \(0<\varphi<\alpha\), the two open buried faces lying at its endpoints. These coordinates are smooth and orthonormal to first order at \(r=0\) in Cartesian transverse variables. They exist in one uniform tube by the orthogonal crossing and compactness. Take mirror-related extensions, so \(M\) sends \(\varphi\) to \(\alpha-\varphi\) and leaves \(r,\theta\) fixed. Angles \(\pi/2\) and \(\pi\) represent the two exposed faces when using the actual smooth physical walls as the extensions. Put
\[
             \nu=\pi/\alpha=2/3,\qquad t=-\log r .
\]
For any smooth complex test \(\psi(\theta)\), define \(a_\psi(Y)\) by the asymptotic formula
\[
      \int_\Gamma \psi(\theta)Y(t,\varphi,\theta)\,d\theta
           =a_\psi(Y)e^{-\nu t}\sin(\nu\varphi)
                   + e^{-\gamma t} R_\psi(t,\varphi),\qquad
      R_\psi\in H^1((T,\infty)\times(0,\alpha)),                        \tag{F1}
\]
where \(\nu<\gamma<1\) is arbitrary and \(T\) is fixed sufficiently large. The product is bilinear. The measure \(d\theta\) is arclength on \(\Gamma\). The angle brackets below, where used, likewise do not conjugate either factor.

The following statements hold.

* Formula (F1) exists, the coefficient is unique and independent of the smooth extensions, and its value is continuous under smooth geometry changes in the usual compact charts with smoothly transported tests. It depends on the true incident field and the buried geometry alone.
* Any equality of the two full complex far fields forces \(a_\psi(Y)=0\) for every \(\psi\). No priors on the exposed continuation are needed for this necessity. A nonzero coefficient excludes **every** such continuation. On compact smooth families with the margins of (K2), the true \(\sqrt\Phi\) has a quantitative lower bound in terms of this coefficient and the constants in the estimates below.
* Fix **any** nonempty open patch \(J\) relatively compact in \(I\). Under real outward material displacements \(h\in C_c^\infty(J;\mathbb R)\) and their reflections on \(MI\), and any \(N\) complex-linearly independent smooth edge functions \(\psi_1,\ldots,\psi_N\), the differential of \(h\mapsto (a_{\psi_j}(Y))_{j=1}^N\) has image spanning \(\mathbb C^N\) over \(\mathbb C\). In particular it has real rank at least \(N\). This is a first derivative of the true incident-plus-scattered solution. No added waves are present.
* The set of buried arms with some \(a_\psi(Y)\ne0\) is open and dense locally in the smooth geometry class, even if variations for density are confined to \(J\) and its mirror, with the seam and its full neighborhood unchanged. At every point where all coefficients vanish, for each \(N\) the exceptional set is locally contained in a real-analytic submanifold of real codimension \(N\) in a Banach chart of patch displacements specified below. Conversely the selected \(N\) independent real scalar conditions can be restored locally by genuine nonlinear patch controls. No simultaneous restoration of infinitely many coefficients is asserted.

## F2. A projected expansion without a full corner calculus

Let \(U\) be any local energy solution on the tube with zero trace on the two buried faces and \(L U=0\), \(L=-\Delta-1\). This includes \(Y\). In the frame \(\nabla_0=(\partial_r,r^{-1}\partial_\varphi,\partial_\theta)\) the pulled gradient form has coefficient \(A_0=\mathrm{Id}+O(r)\), and the mass form has coefficient \(b_0=1+O(r)\), with measure \(r\,dr\,d\varphi\,d\theta\). This follows by smooth change of the Cartesian variables with orthogonal differential on the edge. In the logarithmic cylinder write
\[
         D_0U=(-\partial_t U,\partial_\varphi U,r\partial_\theta U).
\]
Thus the weak equation has gradient form \(\int D_0 U\cdot A_0 D_0 v\) and mass form \(\int r^2 b_0 Uv\) in \(dt\,d\varphi\,d\theta\). In these measures \(D_0 U\) lies in \(L^2\), and so does \(U\) by Poincaré in the angle with zero endpoints. All such norms are bounded by the physical local \(H^1\) norm up to uniform chart constants.

Take \(v(t,\varphi,\theta)=w(t,\varphi)\psi(\theta)\) with compact \(t\) support in the cylinder and zero angular trace. For \(F(t,\varphi)=\int_\Gamma U\psi\,d\theta\) this yields
\[
 \int \nabla F\cdot\nabla w
    =\int (G\cdot\nabla w+H w),\qquad \nabla=(\partial_t,\partial_\varphi).
\]
Indeed the two main transverse terms come from \(\mathrm{Id}\) in \(A_0\). Every remaining coefficient of \(w_t,w_\varphi\) contains \(O(r) D_0U\), and the terms multiplying \(w\) use either \(r\psi'\) with \(A_0D_0U\) or \(r^2 b_0 U\psi\). Consequently
\[
         \|e^{\gamma t}G\|_2+\|e^{\gamma t}H\|_2
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}
                                    \quad(\gamma\le1,\ t\text{ large}). \tag{F2}
\]
Use a fixed smooth cutoff in \(t\), zero near the finite lower endpoint and one above a larger fixed \(T\). Extend the cutoff times \(F\) by zero to the full cylinder \(\mathbb R\times(0,\alpha)\). Its equation has the same weak form with adjusted \(G,H\) satisfying (F2), since the commutators contain only \(F,\nabla F,G\) on a fixed bounded strip. Denote this extended solution by \(F_0\). It belongs to \(H^1\) and has zero angular trace.

Solve the same equation with the requirement \(e^{\gamma t}F_\gamma\in H^1\) on the full cylinder, \(\nu<\gamma<1\), zero angular trace. After conjugation by \(e^{\gamma t}\) the operator has Fourier and angular sine multipliers
\[
                   (\xi+i\gamma)^2+(j\nu)^2,\qquad j=1,2,\ldots .
\]
None vanishes on the real \(\xi\) line, since a zero would require \(\xi=0\) and \(\gamma=j\nu\). Their moduli are bounded below by a positive constant times \(1+\xi^2+j^2\), by the real part at high frequencies and compactness for the remaining frequencies. The conjugated right side is bounded in the dual of the angular-zero \(H^1\) space by (F2), using differentiation of the weight. Fourier inversion and the sine basis therefore give the claimed solution and norm bound, by the \(1+\xi^2+(j\nu)^2\) energy weights and reciprocal dual weights.

The difference \(F_0-F_\gamma\) solves the homogeneous equation on the whole cylinder. Each sine coefficient is \(A_j e^{-j\nu t}+B_j e^{j\nu t}\) by the ordinary differential equation. At \(+\infty\) both solutions are square integrable, forcing \(B_j=0\). At \(-\infty\) the difference times \(e^{\gamma t}\) is square integrable, forcing \(A_j=0\) for \(j\nu\ge\gamma\). Thus only the first decaying term remains. Completeness gives (F1), with \(R_\psi=e^{\gamma t}F_\gamma\) for \(t>T\). Reading the coefficient on a fixed unit strip also gives
\[
          |a_\psi(U)|+\|R_\psi\|_{H^1}
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}.        \tag{F3}
\]
Uniqueness follows from \(\gamma>\nu\). It shows independence of the cutoff and of \(\gamma\) in the indicated range. This argument defines a bounded linear coefficient on the local solution space.

For extension independence keep the same edge parameter and assignment of faces. Two such distance coordinates have identical transverse linear parts and differ by \(O(r^2)\) in the Cartesian distance pair. In \((t,\varphi,\theta)\) the transition has \(\theta\) unchanged, with the other two coordinates differing by \(O(e^{-t})\) and the same bound for their first derivatives relative to the identity. It preserves the angular endpoints. On a strip \(T'<t<T'+1\), the \(L^2\) difference of the two pullbacks of \(U\) is bounded by \(K e^{-T'}\|U\|_{H^1(\text{physical tube})}\). Indeed use the line segment between the coordinate maps, whose intermediate Jacobians are bounded above and below for large \(T'\), then integrate the transverse cylinder derivatives of \(U\). The strip remains in a slightly enlarged strip and the angular interval throughout. This argument for Sobolev functions follows by smooth approximation on the enlarged strip. Since \(1>\gamma>\nu\), the first coefficient on the unit strips cannot change.

Under smooth geometry convergence identify the seam parameters transporting the tests, including their arclength densities. The edge coordinate maps give converging metric coefficients on fixed tubes, with the same \(O(r)\) bounds in current arclength. The actual \(Y\)'s converge after pullback in \(H^1\) on the truncated exteriors. This follows by change of variables in the bounded variational problem with the exact outgoing sphere form, identity changes near the sphere, and continuity of inversion. In particular the right sides of (F3) stay bounded and the projected functions converge on each fixed unit strip. One can read \(a_\psi\) from the scalar product with \(e^{-\nu t}\sin(\nu\varphi)\) on that strip divided by its squared norm, with error bounded by \(K e^{-(\gamma-\nu)T'}\) on the strip starting at \(T'\). First taking large \(T'\) and then passing to geometry limits proves the claimed continuity. This proof also works if only buried data vary in smooth charts with the angle and seam conditions, without choosing exposed continuations from a compact family.

## F3. Connection to the physical zero and the full Robin energy

At equality of the far fields \(U_A\) and \(U_A\circ M=U_B\) coincide on \(E\). They glue as actual solutions on \(G_A\cup G_B=G_D\) with zero Dirichlet value on the open buried faces. They are smooth up to their respective true walls and vanish at the seam points. In particular this glued function is locally \(H^1\) through the exterior tube, with bounded gradients on the two covering domains, satisfies the equation in the open exterior and has zero trace almost everywhere on its Lipschitz boundary. It has exactly the required incident and scattered parts at infinity. By exterior uniqueness it equals \(Y\). Hence \(Y=O(r)\) all the way through the reentrant exterior at the seam. This forces \(a_\psi(Y)=0\) by (F1). It uses only the one-room partition, with no identification through a hidden common component.

For a quantitative test use the actual wall extensions in the coordinates of F1. Let \(\varphi_*\) be either \(\pi/2\) or \(\pi\) giving \(\Sigma\), so \(\sin(\nu\varphi_*)=\sqrt3/2\). On the log strip \(u<t<u+1\) the line trace of \(R_\psi\) at \(\varphi_*\) is bounded in \(L^2(dt)\) by \(K_\psi\|Y\|_{H^1}\), by one-dimensional trace in angle and (F3). The area density on that part of \(\Sigma\) is comparable to \(e^{-u}dt\,d\theta\). By Cauchy-Schwarz in \(\theta\), the trace identity (F1) and (K2) therefore imply
\[
 \sqrt\Phi\ \ge\ c_\psi e^{-u/2}
      \left(c_* |a_\psi(Y)|e^{-\nu u}
                    -K_\psi\|Y\|_{H^1} e^{-\gamma u}\right)_+,
 \qquad c_*=\frac{\sqrt3}{2}\left(\int_0^1 e^{-2\nu t}\,dt\right)^{1/2}. \tag{F4}
\]
Here \(\psi\ne0\) and \(x_+=\max(x,0)\), with norms of \(Y\) local to a fixed edge tube. The constants and a sufficiently large lower bound for \(u\) are uniform in a compact smooth family as in K6, for a fixed transported test. Formula (F4) uses the true recomputed envelope pressure, area and current Robin solutions at each state by (K2). Choosing \(u\) large enough that the second term in parentheses is at most half the first gives a strictly positive bound whenever the coefficient is nonzero. A uniform coefficient margin gives a uniform bound on the specified family. In the absence of compact priors, only the individual exclusion above is claimed.

## F4. The singular test and a boundary formula

Let \(N\) denote the outward material unit normal of \(D\) on its open faces. The letter \(N\) used also for a positive integer in rank counts will be clear from context. Fix a cutoff \(\zeta(t)\) zero near the finite end of the tube and equal to one for large \(t\). Define
\[
       W_0=\zeta(t)e^{\nu t}\sin(\nu\varphi)\psi(\theta),
\]
extended by zero elsewhere. It lies in \(L^2\) since \(\nu<1\), and if \(\psi\ne0\) it does not lie in \(H^1\) near the seam by its transverse gradients. We construct \(W_\psi=W_0+W_1\), with \(W_1\) of local finite energy up to the boundary, zero Dirichlet value and outgoing at infinity, so that \(L W_\psi=0\) in the open exterior.

For this, \(LW_0\) initially tested on smooth compact interior functions has a bounded extension to the test energy space with zero wall trace on a large truncated exterior. In the weak gradient form subtract the transverse flat terms. Their action away from the cutoff transition is zero by the two-variable harmonic equation, with only bounded-strip terms left after integration by parts. The remaining coefficient error multiplies \(D_0 W_0\) by \(O(r)\), and \(r e^{\nu t}\) is square integrable in the cylinder. The flat longitudinal term uses \(r\partial_\theta W_0\) which has the same bound. The mass term has its \(r^2\) factor. These are all bounded functionals by angular Poincaré and the gradient estimate in F2. This defines the extension using local cutoffs at the finite tube end and density of interior tests at the Dirichlet wall. Solve \(L W_1=-L W_0\) with the zero wall and actual outgoing sphere form by the Lipschitz exterior inverse. Thus \(W_\psi\) is homogeneous in the open exterior, smooth up to each open face away from \(\Gamma\), and zero there, by ordinary boundary regularity off the edge. The construction is complex linear in \(\psi\) and \(W_\psi\circ M=W_\psi\), since reflection preserves the singular part, the equation and the inverse.

Let \(V\) be the energy solution outgoing with smooth Dirichlet value \(f\) supported on the open buried faces away from \(\Gamma\), zero incident and no volume source. Then
\[
                     \pi a_\psi(V)=
                 \int_{\partial D} f\,\partial_N W_\psi\,dS .          \tag{F5}
\]
To check the sign and constant, take a cutoff \(\eta(t-u)\) equal to one for \(t\le u\), zero for \(t\ge u+1\), extended as one off the tube. The divergence of \(V\nabla W_\psi-W_\psi\nabla V\) vanishes. Integrating against this cutoff, with cancellation of the outgoing sphere pairing, gives
\[
    -\int_{\partial D} f\,\partial_N W_\psi\,dS
       =\int_{G_D}\nabla\eta\cdot
                         (V\nabla W_\psi-W_\psi\nabla V).
\]
The negative sign comes from the fluid-outward boundary normal. The right hand side is over the moving strip only. The part with \(W_1\) tends to zero by Cauchy-Schwarz, since there \(V,W_1,D_0 V,D_0 W_1\) have vanishing \(L^2\) tails in the cylinder, using zero angular traces. For \(W_0\), replacing \(A_0\) by the identity incurs \(O(e^{-(1-\nu)u})\) times a bounded energy norm. In the flat part let \(F=\int_\Gamma V\psi\,d\theta\). The integral becomes
\[
     \int_{u}^{u+1}\!\int_0^\alpha
        \eta'(t-u)e^{\nu t}\sin(\nu\varphi)
                       (\nu F-\partial_t F)\,d\varphi\,dt .
\]
Insert (F1). The remainder tends to zero by the \(H^1\) bound and \(\gamma>\nu\). The leading term equals \(-2\nu(\alpha/2)a_\psi(V)=-\pi a_\psi(V)\) since \(\int\eta'=-1\). This proves (F5) with no use of an energy norm for the singular part.

## F5. Infinite rank in any buried patch and the local restoration statement

Move \(I\) in its material outward normal by a smooth real scalar \(h\) compactly supported on \(J\), and move \(MI\) by reflection. For a local Banach chart take \(C^m\) displacements on a fixed smaller compact patch with nonempty interior in \(J\), extended by zero as \(C^m\) functions on the wall, \(m\ge3\). Equivalently take the closed subspace of \(C^m\) on the wall with that support. We may choose the smaller patch before the rank argument. Extend the displacements linearly with a fixed smooth taper in a normal tube on each side and use the mirror on the other side. Choose the two tubes disjoint, separated from the seam, mirror plane and exposed faces. Small \(C^1\) norm gives a diffeomorphism equal to the identity near the edge and at infinity, preserving the partition, the joining of the full physical walls, the positive chamber and the connectivity properties. Restrict to smooth displacements whenever claiming legal CB geometries. The Banach chart also allows the finite-regularity perturbations as intermediate parameters of the implicit function theorem.

On the fixed truncated exterior the pulled weak coefficients are real analytic in this displacement, by the Jacobian, matrix inverse and determinant formulas, with a fixed incident functional at the outer sphere. The bounded inverse at the starting state persists with analytic dependence by the operator Neumann series. Near the seam the map is the identity, so (F3) makes each \(a_\psi(Y)\) a continuous linear observation on the fixed local solution space, and hence a real-analytic function of the displacement. More explicitly the Taylor series for the pulled field converges in the local \(H^1\) norm, each coefficient solving the homogeneous equation with zero side values in the unchanged tube. Termwise application of (F3) is legitimate.

For a smooth direction \(h\), the Eulerian derivative \(\dot Y\) is the outgoing zero-incident solution with value \(-h\partial_N Y\) on \(J\), its mirror on \(MJ\), and zero elsewhere. Indeed subtract the extension vector dotted with \(\nabla Y\) from the pulled derivative. The extension vanishes near every nonsmooth boundary point and is supported where \(Y\) is smooth up to the open wall. Differentiating the interior equation on compact subsets and the zero boundary value gives the asserted equation and trace. The exterior beyond the extension sees the derivative of the scattered part only. In the unchanged tube the Eulerian and pulled derivatives coincide. By (F5) and symmetry,
\[
         d a_\psi[h]=-\frac2\pi\int_J
                       h\,\partial_N Y\,\partial_N W_\psi\,dS .         \tag{F6}
\]
This uses the pure incident \(Y\) in the coefficient of the derivative and outgoing tests only for the bilinear pairing.

If a complex linear combination with coefficients \(c_j\) annihilates all the derivatives in (F6), put \(\psi=\sum c_j\psi_j\). Testing against all real smooth speeds on the smaller open patch implies \(\partial_N Y\,\partial_N W_\psi=0\) pointwise there. On some nonempty subpatch \(\partial_N Y\ne0\). Otherwise zero Dirichlet and Neumann data would force \(Y\) zero by extension by zero across the smooth patch and interior continuation, contradicting its incident plane at infinity. Thus \(W_\psi\) has zero Cauchy data on that subpatch. The same extension and continuation imply \(W_\psi=0\) in the connected exterior, which is impossible for \(\psi\ne0\) since its singular part is then outside \(H^1\) while \(W_1\) has finite local energy. Consequently \(\psi=0\) and all \(c_j=0\). This proves the complex span assertion without presuming the \(2N\) real components have full rank.

Write \(a=(a_{\psi_j})_{j=1}^N\). Choose real smooth speeds \(h_1,\ldots,h_N\) so the complex matrix \(B_0\) with columns \(d a[h_l]\) is invertible, using the proved span. The real observation
\[
                         b(h)=\Re\!\left(B_0^{-1} a(h)\right)
\]
has identity differential in these \(N\) directions at zero. If all coefficients vanish initially, \(b(0)=0\). Split the displacement space into their real span and the closed kernel of \(db(0)\). The analytic implicit function theorem gives the local codimension \(N\) zero manifold of \(b\). In particular each sufficiently small displacement in the kernel has a unique small correction in the chosen span restoring \(b=0\), with coefficients of quadratic order in the kernel displacement. Smooth input gives a smooth corrected wall because all correcting speeds are smooth and there are finitely many of them. The exceptional set lies in this manifold. At a point where all coefficients vanish a small nonzero move along a selected speed makes at least one coefficient nonzero by the derivative. At any point where a coefficient is already nonzero its nonvanishing persists by continuity. This proves the claimed open density, also in the smooth topology since a scalar multiple of any fixed smooth speed tends to zero in every smooth seminorm.

## F6. Interpretation for a moving strategy

A true terminal equality must meet these infinitely many necessary buried-arm conditions, independently of how far the positive arm is allowed to travel. Restoring any specified finite list of independent real observations in F5 does not restore the entire coefficient function, and vanishing of that function alone has not been shown sufficient for a second smooth zero wall. In particular the open dense exclusion is compatible with exceptional smooth paths. Formula (F4) places the obstruction in the actual recomputed pressure objective. Neither a dense family of failed paths nor the finite-dimensional restoration controls decide the full three-dimensional conjecture.




# Nonlinear removal of the entire first reentrant coefficient by a real buried wall

## RP1. What is removed

Use the one-room circular mirror setup of [flow-glue.md](flow-glue.md), the fixed envelope $O$ and the unit incident $e^{iz_{\rm phys}}$. Let $D=A\cap MA$ and let $Y$ be its actual total outgoing Dirichlet field. Its exterior is $G_A\cup G_{MA}$, connected, with angle $\alpha=3\pi/2$ around the crossing circle, and $Y$ is mirror even. These facts and the relation to the actual pressure problem are in K1 of [flow-core.md](flow-core.md). Let $\nu=\pi/\alpha=2/3$. A match forces the entire first singular coefficient $a(\sigma)$ of $Y$ at degree $\nu$ to vanish by F1–F3 of [flow-corner.md](flow-corner.md). We prove a converse control result for this one obstruction, with no projection left on the circle. Removing it is **not sufficient for a match**. This distinction matters since there are further fractional coefficients and the actual open-face equations.

Use $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$, $\sigma=b\theta$ arclength on the rim of radius $b$, and
$$
            u=(\rho-b-x)/\sqrt2,\qquad v=(\rho-b+x)/\sqrt2 .
$$
Here $v$ is solely a transverse coordinate. The buried wall of $A$ is $u=B(v,\sigma)$ for $v<0$, extended by its true exposed arm for $v>0$. Require $B=O(v^3)$, with no imposed rotational symmetry. We vary this graph by adding a real function $h(-v,\sigma)$ supported on $v<0$ in a fixed short collar, with zero jets at zero. Each finite step will be supported at positive distance from zero. We move the mirror buried wall by reflection. The exposed arms are fixed.

Use the conjugations $\widetilde Y=\sqrt{\rho/b}\,Y$, $\widetilde W_\psi=\sqrt{\rho/b}\,W_\psi$, with $W_\psi$ the singular outgoing test of F4, leading coefficient $\psi(\sigma)$ at degree $-\nu$. The choice of the singular representative after conjugation is made precise in RP2. We identify a complex scalar with a real pair and write
$$
    [z,w]=\Im(\bar z w),\qquad
         \mathcal L=1+1/(4b^2)+\partial_\sigma^2 .
$$
In addition to $a$, define complex functions $G,C$ from degrees $2,10/3$ of $\widetilde Y$. Their normalizations are given in (RP.2). Write $\mathcal B\psi$ for the regular coefficient at degree $\nu$ of $\widetilde W_\psi$.

Our fixed low-order tests on these data are the following.

1. $|G|$ is bounded away from zero. The real function $\omega=[G,G']$, prime denoting $\partial_\sigma$, has a nonempty set of zeros and all are simple.
2. On each component $J_i$ between consecutive zeros form the readings
$$
      \ell_i(f)=\int_{J_i}|\omega|^{-4/9} f\,d\sigma .
$$
Require the finite list of real functionals
$$
        k\longmapsto \ell_i\big([G,\mathcal B(G k)+C k]\big)
                      \quad(k\ \text{real smooth})                \tag{RP.1}
$$
to be linearly independent over $\mathbb R$. Equivalently a fixed finite set of real profiles $k_j$ gives a nonsingular square matrix. In RP4 we prove this condition automatically when $C=0$, using outgoing flux, even though the weights in the readings are singular. Thus the condition persists near such data and can also be imposed directly. In particular the second test holds at any actual match satisfying the first test.

**Full first-coefficient control.** Under these open tests, for a sufficiently small starting $\|a\|_2$ there are genuine smooth changes of the buried wall making $a$ identically zero on the whole circle. They can be confined to an arbitrarily chosen fixed collar. More precisely, fix a safe chart with strict margins in the tests, including fixed profiles in (RP.1), and sufficiently many finite bounds for the estimates below. The initial threshold may depend on these bounds, the chart and the margins. A finite number of orders suffices to prescribe these bounds. All fixed $C^m$ motion costs of the selected steps are summable, including ordinary transverse derivatives. By decreasing the threshold one can make the total motion as small as desired through any **prescribed finite** order, choosing the finite bounds accordingly. No prior compactness in every smooth norm of subsequent states is needed. The limit is a legal asymmetric one-room geometry with the same envelope. The only changes to the physical experiment are the actual graph changes. In particular no incoming field, edge data or auxiliary source is added to $Y$.

All statements are local with the specified margins. They do not exhibit a finite starting member under its own threshold or a nonzero lower bound on the size of that neighborhood independent of degenerating geometry. A further consequence at small actual pressure loss is given at the end. We give details of the regularity and the iteration since finite-list real submersion, by itself, would not imply this assertion.

## RP2. Expansions and their angular estimates

Use the wedge chart
$$
       u=X+B(V,\sigma),\qquad v=V+B(X,\sigma),\qquad
               X=r\sin\phi,\quad V=-r\cos\phi,\quad 0<\phi<\alpha .
$$
The chart is invertible in a uniform small tube. Its sides are the actual buried faces, $r=-v$ on $I$. Reflection sends $\phi$ to $\alpha-\phi$. In the physical transverse variables the conjugated equation is
$$
       \left(\Delta_{u,v}+1+\frac{1}{4\rho^2}
                     +\frac{b^2}{\rho^2}\partial_\sigma^2\right)
                                  \widetilde Y=0,
$$
and the same for $\widetilde W_\psi$. The potential and angular coefficient depend on $u,v$ alone. Write $N$ for the outward material normal on $\partial D$ and set $q=\partial_N\widetilde Y$, $q_\psi=\partial_N\widetilde W_\psi$ on $I$. Use the leading terms of the expansions
$$
 \begin{split}
   \widetilde Y
        &= a r^\nu\sin(\nu\phi)+G r^2\sin(2\phi)/2+\cdots
                       +(3/10)C r^{10/3}\sin(10\phi/3)+\cdots,\\
   \widetilde W_\psi
        &= \psi r^{-\nu}\sin(\nu\phi)
                    +(\mathcal B\psi) r^\nu\sin(\nu\phi)+\cdots .
 \end{split}                                                       \tag{RP.2}
$$
Any omitted terms before degree $10/3$ in the first line are forced corrections to the $a$ term. The degree $2$ and $10/3$ terms shown are homogeneous free terms. In particular these definitions make sense also at $a\ne0$.

Fix a small constant $\delta>0$, for example $1/12$. The estimates needed in the sequel are
$$
 \begin{split}
    q&= r\left(G+r^{4/3}C-\tfrac1{12}r^2\mathcal L G
                   +O(r^{2+\delta})\right)
                        + O\big(r^{\nu-1}\|a\|_{C^d}\big),\\
    q_\psi&=\nu r^{-\nu-1}
           \left(\psi+r^{4/3}\mathcal B\psi
                    -\tfrac34 r^2\mathcal L\psi
                    +O(r^{2+\delta}\|\psi\|_{C^d})\right).
 \end{split}                                                       \tag{RP.3}
$$
Here and below $d$ may be increased a fixed finite number of times. These pointwise bounds use only a fixed finite prior. They concern real spatial derivatives, with complex multiplication when fields occur in a bilinear formula.

We specify the estimates at higher angular orders. In a fixed smooth reference chart write $w(y,\sigma)$ for the current change of $B(-y,\sigma)$, $y>0$. Set
$$
       X_m(w)=\max_{i\le j_0,\,j\le m}
                      \|\partial_y^i\partial_\sigma^j w\|_\infty
$$
for a fixed sufficiently large $j_0$. Only boundedly many transverse derivatives are used to estimate any number of angular derivatives. The following form of the estimates will suffice. Let $R\ge1$, and suppose $X_j(w)\le A_j R^j$ at the needed orders and that the fixed finite low bounds hold. Then
$$
 \begin{split}
    \|a\|_{C^m}+\|G\|_{C^m}+\|C\|_{C^m}
                     &\le K_m R^{m+d},\\
    \|\mathcal B\psi\|_{C^m}
                     &\le K_m L R^{m+d}
           \quad\text{if }\|\psi\|_{C^j}\le L A'_j R^j .
 \end{split}                                                       \tag{RP.4}
$$
For the derivative of $a$ under actual graph changes $h$ there is the same estimate
$$
       \|da[h]\|_{C^m}\le K_m L R^{m+d}
                         \quad\text{if }X_j(h)\le L A'_j R^j .    \tag{RP.5}
$$
The constants use only the $A_j,A'_j$ through $m+d$ after increasing $d$, with the fixed low bounds always allowed. Derivatives of order one and two at a **fixed** angular output order have the ordinary finite norm bounds, in particular
$$
       \|d^2a[h,h]\|_{L^2}\le K X_d(h)^2 .                          \tag{RP.6}
$$
They are uniform on the chart with the stated low bounds. We give the proof in detail.

**Pullback and tangential differentiation.** Use the ordinary truncated outgoing exterior form on $G_D$ with a sphere outside the whole construction. Its zero-wall inverse is bounded by exterior uniqueness and Fredholm solvability as in F4. Use the wedge chart near the seam for the pullback and taper to the fixed exterior away from it. In detail on transverse Cartesian variables one can add $w(-V,\sigma)$ to $u$ for $V<0$ and $w(-X,\sigma)$ to $v$ for $X<0$, with the zero extensions on the other signs and a radial cutoff equal to one on a tube larger than the support on the rays. The change is smooth, mirror symmetric and small in $C^1$, hence invertible, fixes the outer truncation, and maps the actual boundaries as prescribed. We use this map for $D$. For the physical single material use its own smooth chart on the two arms with its own normal taper or the graph in $u,v$ near $I$. Smallness and flat joining keep the positives fixed, the original strict half-space signs near the rim by the nonzero first transverse slopes, and the safe margins away from the rim by compactness. One can equivalently taper the change in $u$ on this single material at distance proportional to $|v|$ from the ray using flatness at the joining point. The pulled coefficients of the outgoing form depend smoothly by matrix inversion and multiplication on the first derivatives of the map, so the inverse stays bounded and the first and second variations exist.

For $\widetilde W_\psi$ use a cutoff singular part $\chi(r)r^{-\nu}\sin(\nu\phi)\psi$ in this chart with $\chi=1$ near zero. Divide by $\sqrt{\rho/b}$ for the original field. The difference from the singular part of F4 is $H^1$ up to the edge and has zero side values. Indeed the coordinate change is identity to first order in the transverse variables, and the difference is $O(r^{1-\nu})$ with transverse derivative $O(r^{-\nu})$. Thus the outgoing test is the same by uniqueness. After conjugation the equation of the cutoff term has ordinary $L^2$ residual of norm at most $K\|\psi\|_{H^2}$. To see this, use flat transverse harmonicity, the $O(r^2)$ error in transverse second order coefficients from the chart, $O(r)$ in transverse first order, and bounded longitudinal terms. The mixed second order terms are $O(r^3)$ in Cartesian transverse coordinates. Thus the residual is $O(r^{-\nu})$ times the first two angular derivatives and the function itself, and the cutoff transition is smooth. Subtract this residual by the outgoing zero-wall inverse. This argument also applies differentiated in the graph or the angle with fixed extra orders for the vanishing (use Taylor division at zero). In the finite-energy weak formulation the residual is initially evaluated on interior tests and extended to the zero-wall energy space by density.

One can differentiate the pulled inverse solution in the angle in a smaller tube by the flow of a vector field equal to $\partial_\sigma$ there and cut off in $r$ before leaving the chart. It is tangent to both sides and zero at the outer sphere. Namely pull the same equation back by this flow on the fixed domain. The resulting inverse and right sides are differentiable in the energy formulation. The derivative of the solution in the smaller tube is the required distributional angular derivative. A coefficient differentiated $j$ times uses boundedly many fixed extra transverse orders and angular orders up to $j$ plus one for the first derivatives of $w$. We explain the growth bookkeeping to avoid a loss proportional to $j$ in the exponent. For $j\ge1$, the $j$ angular derivatives of the first spatial derivatives of $w$ cost $O_j(R^{j+1})$ by the displayed hypothesis. In products of many such derivatives one uses interpolation with the **fixed low bound**. The following interpolation gives the fixed total loss.

For an estimate through angular order $m$ choose $m'=m+d_1$ as the total angular order needed including the fixed number of additional steps below. Take a fixed block of transverse and angular derivatives of $w$ containing the derivatives in the maps, operator coefficients, angular flow, scaled estimates and Taylor divisions below. Let $d_2$ cover its angular order, and take $j_0$ larger than its transverse order. This block is bounded independently of $R$ by the low bounds. Through $m'$ more angular derivatives it is bounded by $K_{m'}R^{m'+d_2}$. By the elementary one-variable derivative interpolation on the circle its additional derivatives of orders $j\le m'$ cost $K_{m'}R_*^j$ with $R_*=R^{1+d_2/m'}$. For instance use a fixed finite-difference stencil of order $m'$ at step $R_*^{-1}$ times a small constant and the Taylor remainder. Thus all products with total additional angular order $j$ cost this same power. Smooth compositions and inversions with fixed margins obey the same bound by the chain rule. One occurrence of a block of $h$ or $\psi$ uses at most the extra factor $L R^{d_2}$. This also applies in the fixed cutoff regions. It follows by induction from the differentiated inverse equation that the local energy norms of the angular derivatives of the regular field and the energy correction to the singular field have these bounds through $m'$. For the derivative under $h$ differentiate the same pulled equation once in $h$ first. Only one such block occurs. These estimates leave at most a **fixed** additive exponent in (RP.4)–(RP.5).

**Finite expansion in transverse powers.** In the cylinder $t=-\log r$ multiply the conjugated equation by $r^2$. It becomes
$$
   (\partial_t^2+\partial_\phi^2)F
           =r^2\mathcal P(t,\phi,\sigma,\partial_t,\partial_\phi,
                                               \partial_\sigma)F , \tag{RP.7}
$$
where $F$ denotes either conjugated field and the operator on the right is of order at most two with bounded coefficients expandable to any needed fixed finite order in $r$. This follows from the Cartesian coefficient orders just used, including the smooth angular potential. The coefficients and remainders permit every fixed number of angular differentiations with the bookkeeping above. The side values are zero. For an energy field the cylinder norms of $F,\partial_t F,\partial_\phi F,r\partial_\sigma F$ are bounded in $L^2(dt\,d\phi\,d\sigma)$ by physical energy using the Dirichlet angular Poincaré inequality. This holds also for the regular remainder after the cutoff singular field, with the bounds just proved on the $\sigma$ derivatives.

Here is the finite induction justifying the expansions and the bounds on remainders used in (RP.3). On a half cylinder use the notation weight $\lambda$ for square integrability after multiplication by $e^{\lambda t}$, with the fixed number of derivatives under consideration. Cut off at a finite $t$ when inverting the flat left side. If an energy remainder has right hand side of strictly positive weight $\lambda$ avoiding the symmetric Dirichlet frequencies, it is the sum of the homogeneous modes below that weight and a remainder of weight $\lambda$. This assertion holds with $\sigma$ as parameter in $L^2$ and after differentiation in it. For the proof expand in Dirichlet sines, keeping the mirror-even modes of frequencies $(2j+1)\nu$, $j\ge0$. On the full line the inverse on weight $\lambda$ for each frequency $\mu$ has multiplier
$$
                ((i\xi-\lambda)^2-\mu^2)^{-1}
$$
on the weighted function. Its absolute value times $1+\xi^2+\mu^2$ is uniformly bounded for this fixed weight. The finite cutoff errors use only ordinary strip norms. The difference on the right half cylinder solves the homogeneous flat equation. The growing branch is excluded by energy, and only finitely many decaying branches have exponent below $\lambda$. On a later half cylinder the weighted norm through two derivatives of the faster branches is bounded by the unweighted norm on a preceding unit strip by integration of their exponentials. This also bounds the coefficients of the finitely many extracted modes. For a forcing term of an explicit power $r^p$ one first solves $(\partial_\phi^2+p^2)$ for its angular coefficient with zero side values, whenever $p$ is not a symmetric frequency. Here the only forced powers needed through degree $4$ for the regular field are $\nu+2,\nu+3,4$, and through relative order $2$ for the singular field only $2-\nu$. None is a symmetric frequency. Extra powers beyond the desired weight can be left in the weighted remainder.

For clarity the derivatives used in repeating this argument are available with fixed losses. At the initial weight zero the energy bounds give higher local strip norms of the energy fields by ordinary Dirichlet elliptic estimates on enlarged unit strips, viewing $\sigma$ derivatives on the right when needed. Indeed the transverse second order terms of (RP.7) may first be placed on the left, giving a uniformly elliptic two-dimensional equation with smooth bounded coefficients. The mixed terms use one transverse derivative of an angular derivative and the pure $\sigma$ terms use two angular derivatives. Local $H^2$ follows by the usual difference-quotient boundary estimate for the zero sides. Higher strip orders follow successively by this estimate and the equation, with each increase requiring only a fixed finite number of extra $\sigma$ derivatives and lower transverse orders of right side terms. When differentiating in $\sigma$, the same-order transverse terms with lower angular order are already bounded by induction on angular order. The inhomogeneous term from the singular part after subtraction starts at $r^{2-\nu}$ in (RP.7). Summing on overlapping strips proves the initial weight bounds. At a later weight obtained from the flat inverse the analogous higher strip estimates use the flat equation and right side already known at that weight from the preceding step. One may take finitely many extra starting derivatives and decrease the count at each step. The estimates commute with the pulled graph derivative, using the differentiated equation with known right sides containing one coefficient variation. All these operations respect the product bounds above. The number of steps, extra transverse orders and extra angular orders in this argument is fixed independently of $m$.

For $\widetilde Y$ start with a weight strictly between $\nu$ and $2$, say $3/2$. From (RP.7) the remainder after extracting the leading mode then produces a right side of weight $7/2$. Extract through that weight after subtracting the explicit degree $\nu+2$ forcing solution. The free exponents $2$ and $10/3$ are now included. The next weight $4+\delta$ is below $14/3$ and the right side through this weight adds just the degree $\nu+3$ and $4$ corrections. For $\widetilde W_\psi$ first subtract the cutoff singular term, then take weight $1$ to recover the regular coefficient at $\nu$. Subtracting the forced correction at $2-\nu$ gives a remainder of weight $2-\nu+\delta$. These weights avoid the stated frequencies. The coefficients and remainders are bounded as asserted by the estimates above, using strip Sobolev embedding with extra finite derivatives for the pointwise conormal bounds. The expansion algorithm also proves smooth dependence at the fixed orders in (RP.6). All inverses on the cylinder used here are for fixed coefficients and fixed weights, while the angular and graph derivatives of the input are controlled by the pulled estimates. This proves (RP.2), (RP.4)–(RP.6).

**Calculation of the conormals.** It is convenient to read off particular solutions in $u,v$ before flattening, denoting their polar variables by $\widehat r,\widehat\phi$ with the same orientations. The degree-two term is $-uvG$. Its degree-four correction is
$$
        \frac{uv(u^2+v^2)}{12}\mathcal L G
                     +B_3(u^4-6u^2v^2+v^4)G,\qquad B_3=[v^3]B .
$$
Indeed its Laplacian cancels the degree-two longitudinal term and its two traces cancel those of $-uvG$ through degree four. There is no free symmetric frequency at four. For the singular test the leading term in these coordinates is $\widehat r^{-\nu}\sin(\nu\widehat\phi)\psi$. Its correction at $2-\nu$ is
$$
       \widehat r^{2-\nu}
        \left(-\frac{\sin(\nu\widehat\phi)}{4(1-\nu)}\mathcal L\psi
                      +\nu B_3\cos((2-\nu)\widehat\phi)\psi\right).
$$
The Laplacian checks the first term, and the correction to the first side angle is $-B_3 r^2+O(r^3)$. Since $(2-\nu)\alpha=2\pi$, the second term cancels both side traces. It has zero angular derivative at both flat sides. These expressions composed with the flattening give exactly the forced terms by uniqueness at their orders. The free $10/3$ and regular $\nu$ modes here can equally use the unflattened angles to their first orders.

On $I$ the physical normal has leading term $\partial_u$ with relative correction $O(r^4)$ in that component, $O(r^2)$ in $\partial_v$, and $O(r^3)$ in $\partial_\sigma$. For the leading singular mode the angular shift affects its normal derivative only at relative order $O(r^4)$ because the flat derivative is a cosine and the radial contribution has the extra sine factor. Its $\partial_v$ derivative there is $O(r^{1-\nu})$ before the $O(r^2)$ normal factor. The harmonic corrections at degree four and $2-\nu$ have vanishing normal derivative on the limiting side. Evaluation at $u=B(-r,\sigma)$ gives (RP.3), with the $a$ term and its first two forced corrections included in the last error of the first line. The signs use the material normal pointing into the fluid.

## RP3. Bounds on the regular coefficient of the outgoing test

We will need the following estimates, including the off-diagonal bound. Complex conjugation of data is denoted by a bar.
$$
 \begin{split}
     \|\mathcal B\psi\|_2&\le K\|\psi\|_{H^2},\\
     \|1_J\mathcal B\psi\|_2&\le K_{J,J'}\|\psi\|_2
               \quad(\operatorname{supp}\psi\subset J',\
                            \operatorname{dist}(J,J')>0),\\
     \mathcal B^{\mathsf t}&=\mathcal B,\qquad
       \mathcal B_I=(\mathcal B-\overline{\mathcal B})/(2i)
                             \text{ is bounded on }L^2,\\
     \int_\Gamma \bar\psi\,\mathcal B_I\psi\,d\sigma
                     &=\frac1{16\pi^3}\|F_{W_\psi}\|_{L^2(S^2)}^2>0
                                \quad(0\ne\psi\in L^2).
 \end{split}                                                       \tag{RP.8}
$$
Here $\overline{\mathcal B}\psi=\overline{\mathcal B\bar\psi}$, the transpose is bilinear on smooth tests, and the last line includes the $L^2$ extension. We prove these estimates to justify use of angular densities which need not have one square-integrable derivative.

First
$$
                \|W_\psi\|_{L^2(G_D\cap B_R)}
                     +\|F_{W_\psi}\|_2\le K_R\|\psi\|_2             \tag{RP.9}
$$
for a fixed large ball $B_R$. Use a tangential Fourier multiplier given by a decaying integral so that no ordinary $\sigma$ derivative is charged to $\psi$. Define
$$
        f(t)=\Gamma(\nu)^{-1}\int_0^\infty
                         z^{\nu-1}\exp(-z-t^2/(4z))\,dz .
$$
Here $\Gamma(\nu)$ denotes the gamma integral. Then $f(0)=1$, and
$$
                t^2 f''+(1-2\nu)t f'-t^2 f=0 .
$$
This follows by differentiating and integrating the derivative of $z^{\nu-1}\exp(-z-t^2/(4z))$. For $0<t<1$, $|f(t)-1|+|tf'(t)|\le K t^{2\nu}$ by splitting at $z=t^2$ and using $0<\nu<1$. For $t\ge1$ the function and its fixed scaled derivatives decay exponentially by $z+t^2/(4z)\ge t$ and retaining part of the exponential to bound the powers in the integrals.

For Fourier components $\psi_n e^{in\sigma/b}$ take the cutoff field
$$
       S_\psi=\chi(r)r^{-\nu}\sin(\nu\phi)
           \sum_{n\in\mathbb Z}\psi_n e^{in\sigma/b} f(\lambda_n r),
                   \qquad \lambda_n=(1+n^2/b^2)^{1/2}.
$$
This is written after conjugation. Off the cutoff transition it solves the product equation with transverse Laplacian plus $\partial_\sigma^2-1$. The sum of its $L^2$ norm and that of $r\nabla S_\psi$ in physical volume is bounded by $K\|\psi\|_2$, by orthogonality and $\nu<1$. In the chart the principal divergence coefficients of the actual conjugated equation differ from the product ones by $O(r)$, and the potential is bounded. Indeed before flattening the conjugated equation is in divergence form with $\sigma$ coefficient independent of $\sigma$. After flattening one uses the ordinary volume Jacobian of the chart. This gives a residual of size $K\|\psi\|_2$ in the dual zero-wall energy norm, including the smooth cutoff terms. The outgoing correction has the corresponding energy and far-field bounds. For smooth $\psi$, the difference from the original singular part is of finite energy and has zero side traces by the estimate at small $t$. This proves (RP.9) and defines $W_\psi$ continuously for every $L^2$ input. The construction gives a homogeneous exterior solution away from the edge. If $\psi\ne0$ this solution cannot have zero far field. Indeed vanishing would force $W_\psi=0$ by Rellich and continuation. Then $S_\psi$ would have finite energy. A single nonzero Fourier coefficient contradicts this by its transverse angular energy at zero.

For smooth inputs Green's identity for two singular tests gives $\mathcal B^{\mathsf t}=\mathcal B$, and the flux identity gives
$$
                \pi\Im\int_\Gamma\bar\psi\,\mathcal B\psi
                              =\|F_{W_\psi}\|_2^2/(16\pi^2).
$$
To see the endpoint constants, cut the wedge at radius $r$. The two leading degrees $-\nu,\nu$ give the Wronskian factor $2\nu\int_0^\alpha\sin^2(\nu\phi)\,d\phi=\pi$. Equal degrees cancel in the bilinear Wronskian and the outgoing bilinear sphere term vanishes. The real flux uses $\Im(\overline W_\psi\partial_r W_\psi)$ in the increasing radial direction to equal the outgoing flux. The conjugation removes the cylindrical density and has no skew derivative term. Transverse coefficient errors are $O(r^2)$ after flattening and longitudinal mixed coefficients are $O(r^3)$, giving errors tending to zero even against the leading pair. The other terms from RP2 start at relative order two and $2-2\nu>0$. This verifies the identities, also consistent with (U6) of [flow-rank.md](flow-rank.md). Complex polarization and (RP.9) prove the $L^2$ bound and strict positivity for $\mathcal B_I$ in (RP.8).

For the first estimate of (RP.8), subtract the cutoff singular term of RP2 from $W_\psi$. The remainder is an outgoing energy solution with zero side traces and ordinary $L^2$ source of norm at most $K\|\psi\|_{H^2}$. Its first coefficient is $\mathcal B\psi$. Pair its equation with $W_\eta$ by Green's identity for smooth $\eta$. The edge term is $\pi\int\eta\,\mathcal B\psi$ by the same Wronskian, and the volume pairing is bounded by $K\|\eta\|_2\|\psi\|_{H^2}$ by (RP.9). This proves the estimate. For separated angular sets cut $W_\psi$ off near the edge in an angular neighborhood of $J$ avoiding $J'$, equal to one near $J$ and at small radii. For smooth $\psi$ supported in $J'$ this field has finite energy there since its leading singular term vanishes in that neighborhood. Caccioppoli with zero side traces and a slightly enlarged cutoff bounds its energy by $K\|\psi\|_2$ using (RP.9). The source of the cut field is just the commutator with the cutoff, bounded in $L^2$ by the same quantity since the angular cutoff is smooth in the ambient tube. The preceding Green pairing thus gives the off-diagonal estimate. This proves (RP.8).

## RP4. Why the angular critical points still permit two real controls

We first show that (RP.1) is automatic at $C=0$. Suppose a real linear combination annihilates all the $k$ and put
$$
             f=\sum_i d_i 1_{J_i}|\omega|^{-4/9}
$$
with these real coefficients. This is in $L^2$ since the zeros are simple. The assumption says
$$
          \Im \int \bar G f\,\mathcal B(Gk)=0
                                      \quad(k\text{ real smooth}). \tag{RP.10}
$$
If $f$ were smooth one could take $k=f$ in (RP.10) and use outgoing flux. We prove this limiting step despite the singularities.

Take $k=f_\epsilon$ obtained by smooth cutoffs setting $f$ to zero within angular distance $\epsilon$ of the zeros, unchanged beyond $2\epsilon$. Then $f_\epsilon\to f$ in $L^2$. The imaginary operator $\mathcal B_I$ is bounded on $L^2$ by RP3. For the real operator $\mathcal B_R=(\mathcal B+\overline{\mathcal B})/2$ we show
$$
                    \Im\int\bar G(f-f_\epsilon)
                                \mathcal B_R(G f_\epsilon)\to0 .   \tag{RP.11}
$$
Treat each zero separately in the first factor. The input away from that zero in the second factor costs $o(1)$ by the off-diagonal estimate. For the part near it multiply $G$ by a constant unit phase so $G$ at that zero is positive real. This leaves (RP.11) unchanged. In the local angular coordinate $t$ centered there write $G=A+iB_*$. The condition $\omega=0$ there implies $B_*=O(t^2)$. Include a fixed cutoff in the second factor. The local bounds are
$$
 \begin{split}
    \|A(f-f_\epsilon)\|_2 &\le C\epsilon^{1/18},&
    \|B_*(f-f_\epsilon)\|_2&\le C\epsilon^{2+1/18},\\
    \|A f_\epsilon\|_{H^2}&\le C\epsilon^{-2+1/18},&
    \|B_* f_\epsilon\|_{H^2}&\le C .
 \end{split}
$$
Indeed $f$ has derivatives of order $j$ bounded on the two punctured sides by $C_j |t|^{-4/9-j}$, and the cutoff derivatives have the corresponding inverse powers on their transition. For the last estimate the second derivative near zero is bounded by $C|t|^{-4/9}$ in absolute value. Using the first estimate of (RP.8), both real cross terms comprising the imaginary part in (RP.11) tend to zero. This proves (RP.11). The integral with $f_\epsilon$ in both factors for $\mathcal B_R$ is real by symmetry. Passing to the limit in (RP.10) gives
$$
                    \int \overline{G f}\,\mathcal B_I(G f)=0 .
$$
By (RP.8), $G f=0$ and therefore every $d_i=0$. This proves (RP.1) at $C=0$, including its assertion of finite smooth profile choices by ordinary finite-dimensional linear algebra.

At a physical match $Y$ agrees with the smooth physical $U_A$ up to this rim on the $A$ fluid side by K1 and F3. Its expansion there has no fractional powers through every finite order. Thus $a=C=0$ by (RP.2), comparing along fixed interior rays. At each matching geometry satisfying the first low-order test the second one is therefore automatic. The nonsingularity for fixed profiles is open since after changing variables to fixed intervals the weights have integrable, fixed singular order and continuous remaining factors, and the coefficients depend continuously on the finite chart norms by RP2.

We now solve the limiting linear equation which will be used on the full circle. For real functions $h_0,h_1,h_2$ put
$$
 \begin{split}
     T(h_0,h_1,h_2)={}&G h_0+\mathcal B(G h_1)+C h_1\\
             &-\tfrac1{12}(\mathcal L G) h_2
                         -\tfrac34\mathcal L(G h_2).
 \end{split}                                                       \tag{RP.12}
$$
For any prescribed smooth complex $F$ the equation $T(h_0,h_1,h_2)=F$ has a real smooth linear choice of solution. In fact choose $h_1$ in the span of the finitely many profiles of (RP.1) so that
$$
                    f=-\tfrac23[G,F-\mathcal B(Gh_1)-C h_1]
                                 \quad\text{has all }\ell_i(f)=0 .
$$
Taking the bracket with $G$ of the last two terms of (RP.12) gives
$$
        -\tfrac32\omega h_2'-\tfrac56\omega' h_2 .
$$
This uses $[G,G'']=\omega'$. It remains to solve
$$
                      \omega h_2'+\tfrac59\omega'h_2=f.           \tag{RP.13}
$$
On each interval use
$$
    h_2(\sigma)=|\omega(\sigma)|^{-5/9}
       \int_{\sigma_i}^{\sigma}\operatorname{sgn}\omega\,
                                      |\omega|^{-4/9}f\,d\sigma',
$$
where $\sigma_i$ is its left endpoint and the integrand is evaluated at $\sigma'$. The zero integral on the entire interval permits using the right endpoint instead. Near any zero in a coordinate $t$ with $\omega=t v_0(t)$, $v_0$ real nonzero, both sides give the single expression
$$
      h_2(t)= |v_0(t)|^{-5/9}\int_0^1
              \operatorname{sgn}(v_0(zt))\, z^{-4/9}
                          |v_0(zt)|^{-4/9} f(zt)\,dz .
$$
This is smooth, with the sign fixed by the nonzero $v_0$. Finally the remaining residual is parallel to $G$. Divide its scalar product with $G$ by $|G|^2$ for $h_0$. This proves the assertion, including all directions at the critical angular points.

Denote this solution map by $R_0 F$. On fixed finite orders it has the estimates
$$
        \|R_0 F\|_{C^m}\le K_m\|F\|_{C^{m+d}},
                                                                    \tag{RP.14}
$$
using sufficiently many fixed finite bounds on the geometry. For the growing-order argument use instead
$$
        \|R_0 F\|_{C^m}\le K_m L R^{m+d}
               \quad\text{if }\|F\|_{C^j}\le L A'_j R^j
                          \text{ and }X_j(w)\le A_j R^j .          \tag{RP.15}
$$
Here and below norms of triples mean sums and $d$ is enlarged by a fixed number as needed. Indeed the coefficients of $h_1$ cost at most $K\|F\|_\infty$ and its basis functions are fixed. Apply (RP.4) first to $G$, then to $\mathcal B(G k_j)$, allowing a fixed extra power at each operation. Derivatives of $v_0=\omega/t$ are bounded by derivatives of $\omega$ one order higher, using Taylor division. All smooth scalar compositions on bounded sets with denominators bounded away from zero have the indicated bounds. Explicitly, a coefficient bounded through order zero and with order $m$ bounded by $K_m R^{m+d'}$ costs at most $K'_m R^{j(1+d'/m)}$ at each $j\le m$ for $m\ge1$ by the interpolation used in RP2. Products of derivatives of total order at most $m$ in a composition thus cost at most $K''_m R^{m+d'}$. Products of a fixed number of such functions, or with the linear input, require at most a fixed additional exponent. In the integral formula through a zero the rescaling by $z$ costs at most one and the singular weight is integrable. Away from the zeros use (RP.13) or its integral directly. Compact margins between consecutive simple zeros are fixed. This proves both estimates with a derivative loss independent of $m$.

## RP5. The actual differential and three radial profiles

For $j\in\mathcal J=\{0,4/3,2\}$ choose smooth real compactly supported profiles $H_j$ on $(1,2)$ with
$$
           \int_1^2 t^{-\nu+i}H_j(t)\,dt=\delta_{ij}
                                      \quad(i,j\in\mathcal J) .
$$
They exist by inverting the Gram matrix of these independent real powers against a nonzero nonnegative interior bump. For a real angular triple $h=(h_0,h_1,h_2)$ index its entries in the increasing order of $\mathcal J$, writing $h_{[j]}$ for the corresponding entry. At scale $s$ define a **graph** increment
$$
        (\mathcal H_s h)(r,\sigma)=
            -\frac{\pi}{2\nu}
             \sum_{j\in\mathcal J}s^{\nu-1-j} H_j(r/s) h_{[j]}(\sigma).
                                                                    \tag{RP.16}
$$
In particular $X_m(\mathcal H_s h)\le K_m s^{-j_0-3}\|h\|_{C^m}$. No rapid oscillations are needed in the transverse direction inside this annulus. Let $T_s h=da[\mathcal H_s h]$ be the derivative at the current wall. Then (RP.12) gives its leading angular action, with a quantitative low norm estimate. There exist fixed $\gamma>0$ and finite $D_1$ and $d_1$ such that
$$
       \|(T_s-T)h\|_2
             \le K\big(s^\gamma+s^{-D_1}\|a\|_{C^{d_1}}^{3/4}\big)
                         \|h\|_{C^{d_1}}                          \tag{RP.17}
$$
for all small $s$ and $\|a\|_{C^{d_1}}\le1$, under fixed sufficiently high finite bounds. This smallness on $a$ will be checked during the construction. In addition, under the hypotheses on $w$ in (RP.4), if $\|h\|_{C^j}\le L A'_j R^j$ then
$$
                  \|T_s h\|_{C^m}
                     \le K_m s^{-D_1}L R^{m+d} .                  \tag{RP.18}
$$
This is just (RP.5) and (RP.16) with $D_1\ge j_0+3$. The transverse exponent is independent of the angular order.

We verify (RP.17). By (F6) the actual graph derivative paired bilinearly with a smooth complex $\psi$ is
$$
           \int_\Gamma \psi\,T_s h
                =-\frac2\pi\int(\mathcal H_s h) q\,q_\psi\,dr\,d\sigma.
                                                                    \tag{RP.19}
$$
Indeed the graph displacement along $\partial_u$ has normal projection $N\cdot\partial_u$ and $(N\cdot\partial_u)dS=(\rho/b)\,dr\,d\sigma$ on the buried graph. This density is exactly canceled by the two conjugated normal derivatives since both fields have zero side traces. The factor two uses symmetry of the true $Y$, the outgoing test and the reflected control. The leading coefficient in (RP.2) agrees with (F1) by the identity to first order of the coordinates, or by inserting the expansion there in the leading projected formula.

Substitute (RP.3) into (RP.19). The product after removal of $\nu r^{-\nu}$ has terms at degrees $0,4/3,2$ given by
$$
      G\psi,\qquad G\mathcal B\psi+C\psi,\qquad
                   -(\mathcal L G)\psi/12-3G\mathcal L\psi/4 .
$$
The moments in (RP.16) isolate these columns, and transpose symmetry of $\mathcal B,\mathcal L$ gives precisely (RP.12). Terms from the $O(r^{2+\delta})$ errors and products of two positive degrees not listed cost at most $K s^\delta\|\psi\|_{C^d}\|h\|_\infty$. The $a$ part costs at most $K s^{-4}\|a\|_{C^d}\|\psi\|_{C^d}\|h\|_\infty$, since the unscaled product is bounded by $K r^{-2}\|a\|_{C^d}\|\psi\|_{C^d}$ and the worst scaling in (RP.16) costs $s^{-7/3}$. This gives an $H^{-d-1}$ bound on the difference. By (RP.18) and (RP.4), for each fixed large $K_0$ one also has the $H^{K_0}$ bound
$$
                         K s^{-j_0-3}\|h\|_{C^{K_0+d}}
$$
under sufficiently many fixed finite bounds, taking $R=1$ in these estimates. Interpolate to $L^2$, with high norm exponent $(d+1)/(K_0+d+1)$ by ordinary Fourier Hölder. Choose $K_0$ so large that this exponent is less than $1/4$ and $\delta(1-\text{exponent})-(j_0+3)\text{exponent}>0$. This proves (RP.17) after increasing the fixed integers. No loss in (RP.17) or (RP.18) depends on how many angular frequencies are to be restored.

## RP6. An angular selection rule and arbitrary-order estimates on the same steps

We now show how to use (RP.17) without imposing a fixed angular cutoff on the output. In this part $N\ge2$ is a real frequency bound, distinct from the unit normal of RP2. Frequencies are the integers in $e^{in\sigma/b}$. The integers in each cutoff can be rounded down. Choose a large fixed positive integer $\kappa_*$ and set
$$
                           s=N^{-\kappa_*}.
$$
Fix a further large number $\Lambda$ and allow all triples $h$ of real trigonometric polynomials with angular frequencies $|n|\le N$ and
$$
                           \|h\|_\infty\le N^{-\Lambda}.           \tag{RP.20}
$$
Among these triples minimize
$$
               \|a(w+\mathcal H_s h)\|_2+\|h\|_\infty^2 .           \tag{RP.21}
$$
This is one real finite-dimensional compact selection on the true nonlinear experiment, taking a **full** output norm. The minimum exists by continuity. All trials fit in the chart with the prescribed low-order margins by (RP.16), the polynomial frequency bound and the choice of $\Lambda$ below. No minimization over a set of putative completions is involved.

We prove the following estimate. Assume the fixed low bounds, write $e=\|a(w)\|_2$, and suppose
$$
                     X_j(w)\le A_j N^{2j/3},\qquad
                              e\le N^{-\lambda}.                 \tag{RP.22}
$$
Each assertion at a fixed order will need only finitely many $A_j$. The constants $\kappa_*,\Lambda,\lambda,p$ will be fixed with $\lambda>2p+4$. For every fixed $L>0$ the same minimizer satisfies
$$
          \|a(w+\mathcal H_s h)\|_2+\|h\|_\infty^2
                     \le K_L\big(N^p e^2+N^{-L}\big) .            \tag{RP.23}
$$
This holds for sufficiently large $N$ using fixed bounds and constants depending on $L$. In particular the selection itself will not have to know which higher norms or $L$ will later be used.

**Angular estimates for one linear correction.** Say a quantity has bounds at exponent $\beta<1$ if for each required fixed $j$ its $C^j$ norm is at most $K_j N^{\beta j+P}$, with finite $P$ independent of $j$. We always take $2/3\le\beta<1$. For example $a(w)$ has these bounds at $2/3$ by (RP.4), (RP.22). For such a smooth $F$ and any fixed $m,L'$,
$$
                 \|F\|_{C^m}\le K_m N^{m+2}\|F\|_2
                                            +K_{L',m} N^{-L'} .   \tag{RP.24}
$$
Indeed the terms with $|n|\le N$ satisfy this by Cauchy–Schwarz. The tail is bounded by $K_j N^{m+1-j+\beta j+P}$ using $j>m+1$ integrations by parts and summation. Taking $j$ sufficiently large proves the estimate. For the same reason the tail beyond $N^{\beta'}$ is smaller than any prescribed fixed inverse power in any fixed $C^m$ when $\beta'>\beta$, since its bound is $K_j N^{\beta'(m+1-j)+\beta j+P}$.

At the fixed current state, given $F$ with such bounds choose
$$
                  h_F=\Pi_{\le N^{\beta'}} R_0 F ,
                         \qquad \beta<\beta'<1 ,
$$
where $\Pi$ is sharp Fourier truncation. By (RP.15) the untruncated choice has the same type of bounds at exponent $\beta$, using $R=N^\beta$, $L$ in that estimate of size $N^P$, and increasing the fixed excess exponent. Thus for fixed $L'$ its discarded tail is $O(N^{-L'})$ in all needed low orders. In particular, for one fixed $q_*>0$ independent of $\beta,\beta',P,L'$,
$$
 \begin{split}
     \|h_F\|_{C^{d_1}}&\le K N^{q_*}\|F\|_2+K_{L'}N^{-L'},\\
     \|F-T h_F\|_2&\le K_{L'}N^{-L'} .
 \end{split}                                                       \tag{RP.25}
$$
Use (RP.14), (RP.24) for the first estimate and (RP.8), (RP.12) for the second. Increase $q_*$ so that $\|a\|_{C^{d_1}}\le K N^{q_*}e+K_{L'}N^{-L'}$ as well. In these assertions only the tail constants and thresholds need depend on the number of fixed angular orders used. For $\lambda>q_*+1$ this verifies the smallness required in (RP.17).

Choose $\kappa_*$ with $\kappa_*\gamma>q_*+4$. Require
$$
             \tfrac34(\lambda-q_*)>\kappa_*D_1+q_*+4 .
$$
Then (RP.17), (RP.25) give
$$
              \|F-T_s h_F\|_2
                    \le N^{-1}\|F\|_2+K_{L'}N^{-L'}               \tag{RP.26}
$$
for all sufficiently large $N$. Here any intermediate inverse power used in the discarded tails or the bound on $a$ can be increased before fixing the final $L'$. All constants are uniform on the fixed bounds at these finite orders. The new residual $F-T_s h_F$ has bounds at exponent $\beta'$ with a fixed finite excess, by (RP.18). In detail, the frequency cutoff gives the input $C^j$ bound by $K_j N^{\beta' j+P'}$ with a fixed excess $P'$ from its sup norm and a possible extra mode count. Use $R=N^{\beta'}$ in (RP.18) and absorb $s^{-D_1}$ and the fixed derivative losses in the new excess. This step uses the fact that the support exponent of $s$ in that estimate does **not** grow with angular order.

**Using this correction repeatedly on one linearization.** To prove (RP.23) for fixed $L$, take an integer $L'>L+2$ and $m_*$ larger than $L'+1$. Pick
$$
             2/3=\beta_0<\beta_1<\cdots<\beta_{m_*}<1 .
$$
Start with $F_0=-a(w)$. At each substep use $\beta_i,\beta_{i+1}$ in (RP.26) and put $F_{i+1}=F_i-T_s h_{F_i}$. The geometry, scale and **same** linearization stay fixed. The preceding estimates apply at every substep by finite induction. They use finitely many required orders even if the exponents are close. Thus the sum $h^*=\sum_{i=0}^{m_*-1} h_{F_i}$ has frequencies at most $N$ and satisfies
$$
 \begin{split}
           \|a(w)+T_s h^*\|_2&\le K_{L'} N^{-L'},\\
           \|h^*\|_\infty&\le K_{L'}(N^{q_*}e+N^{-L'+q_*}) .
 \end{split}                                                       \tag{RP.27}
$$
The constants may grow with $L'$ but $q_*$ is fixed. We may take $L'$ as large as necessary.

Fix the finite set of **low** orders used for (RP.14), (RP.17), the test margins, the quadratic estimate (RP.6), and the chart safety. Call their maximum $m_0$, increasing it to cover $j_0,d$. Choose $\Lambda>\kappa_*(j_0+3)+m_0+5$ so that (RP.20) preserves these margins on each trial at sufficiently large $N$. Then require $\lambda>\Lambda+q_*+2$, and $L'$ sufficiently large to ensure (RP.20) for $h^*$ by (RP.27). The ordinary frequency estimate and (RP.16) give
$$
          X_d(\mathcal H_s h^*)\le K N^{\kappa_*(j_0+3)+d+1}
                                                    \|h^*\|_\infty.
$$
Increase $j_0$ if needed **before** these choices for the fixed radial norms used in (RP.6). By Taylor's formula for the actual nonlinear field coefficient, (RP.6) and (RP.27) give (RP.23) for the trial, and hence the minimizer. For instance take
$$
               p=2\big(\kappa_*(j_0+3)+d+q_*+2\big)
$$
and require $\lambda>2p+4$ in addition. In choosing $L'$ use this fixed exponent to absorb the remaining powers in the Taylor and trial costs. The higher derivatives used for the Fourier tails enter only via the growing bounds at exponent $2/3$ in (RP.22). Thus they do not require enlarging $\Lambda$ or $\lambda$ in response to $L'$.

## RP7. Infinite angular resolution and payment in all ordinary orders

Let $N_{j+1}=N_j^{3/2}$, $s_j=N_j^{-\kappa_*}$. Take $w_0=0$ in the reference chart. At step $j$ use the real minimizing triple in (RP.20)–(RP.21) with $w=w_j$ and $N=N_j$, and put
$$
                       w_{j+1}=w_j+\mathcal H_{s_j}h_j.
$$
No linear substep of RP6 changes a material. Each selected increment is implemented on the actual buried face with the current outgoing exterior problem recomputed. If $a$ becomes zero the iteration can stop. Take $N_0$ sufficiently large that the annuli are inside the chosen collar and all test and chart bounds hold initially with margin.

For each fixed $k$ the crude trial constraint, Fourier estimates and (RP.16) give
$$
        X_k(w_j)
             \le C_k\sum_{i<j} N_i^{\kappa_*(j_0+3)+k+1-\Lambda}
             \le A_k N_j^{2k/3} .                                \tag{RP.28}
$$
For the last inequality factor $N_{j-1}^k=N_j^{2k/3}$ out of the sum, leaving a summable negative power independent of $k$. The constants in this rough angular estimate are available for any smooth initial chart, using no improvement from the gains. Through the fixed low orders all changes and all trial segments are small by making $N_0$ sufficiently large. If particular low orders require more than $j_0$ ordinary transverse derivatives, take $\Lambda>\kappa_*(\max(j_0,m_0)+3)+m_0+5$ in the choices above, using the direct cost $C_k s^{-k-3}$ of those derivatives in (RP.16). These margins therefore persist by induction. Only finitely many orders are needed for this step.

Let $e_j=\|a(w_j)\|_2$. First use (RP.23) with one fixed $L>2\lambda+4$ to ensure $e_j\le N_j^{-\lambda}$ for all $j$. Indeed this holds at the start when $e_0\le N_0^{-\lambda}$, and (RP.28) verifies the other bounds of (RP.22) at each stage. Thus
$$
           e_{j+1}+\|h_j\|_\infty^2
                  \le K_L (N_j^{p-2\lambda}+N_j^{-L})
                  \le N_j^{-3\lambda/2}=N_{j+1}^{-\lambda}
$$
for $N_0$ sufficiently large by $\lambda>2p+4$. This only requires the finite starting bounds used in (RP.23) for that one $L$. The trial margins and the initial smallness threshold can be fixed using those bounds.

Now apply (RP.23) with **every fixed** $L$ on this same sequence. Its constants and sufficiently late starting indices can depend on $L$ since (RP.28) is already available and all states satisfy the low bounds and $e_j\le N_j^{-\lambda}$. If $e_j=O(N_j^{-q})$ for some $q\ge\lambda$, take $L>2q$ and obtain
$$
       e_{j+1}=O\big(N_{j+1}^{-(2q-p)/(3/2)}\big),\qquad
            \|h_j\|_\infty=O(N_j^{p/2-q}).
$$
The iteration of $q\mapsto(2q-p)/(3/2)$ tends to infinity since $q>2p$. Hence the selected $\|h_j\|_\infty$ decays faster than every fixed power of $N_j^{-1}$. No uniform decay constants in the order are needed. By (RP.16) and elementary differentiation of the angular polynomials,
$$
            \|\mathcal H_{s_j} h_j\|_{C^k}
                 \le C_k N_j^{\kappa_*(k+3)+k+1}\|h_j\|_\infty .        \tag{RP.29}
$$
These are now summable for every fixed $k$, including ordinary derivatives across the rim after zero extension. The same holds for the tapered ambient realizations, costing at most a further fixed power of $1/s_j$ at each order if used. The limit $w_\infty$ is smooth and has all derivatives zero at the rim. It is in the safe chart, so it preserves the joining, topology, nonempty room, positive asymmetry and all requirements on the two physical materials. The field coefficient is continuous there by RP2, hence $a(w_\infty)=0$ on the complete circle. This proves the asserted restoration.

For a cost with a prescribed finite order $k$ and $0<\epsilon<1$, one may first enlarge $\lambda$ so
$$
                       \kappa_*(k+3)+k+1+p/2<\epsilon\lambda .
$$
For small $e_0>0$ take $N_0=e_0^{-1/\lambda}$ with all required finite bounds fixed. The initial use of (RP.23) through $L>2\lambda+4$ gives $\|h_j\|_\infty\le C N_j^{p/2-\lambda}$. Summing (RP.29) gives
$$
                \sum_j\|\mathcal H_{s_j}h_j\|_{C^k}
                                  \le C_{k,\epsilon}e_0^{1-\epsilon}.
                                                                    \tag{RP.30}
$$
This is for one sequence chosen with these specified finite parameters. That sequence also has all the smooth sums just proved.

## RP8. What the physical pressure loss supplies

For compact smooth families with nondegenerate charts the starting loss $\tau=\sqrt\Phi$ of the original pressure experiment gives
$$
                    \|a\|_2+\|C\|_2
                           \le K_\epsilon\tau^{1-\epsilon}
                                  \qquad(0<\epsilon<1) .           \tag{RP.31}
$$
For this statement take the fixed impedance $i\,\mathrm{Id}$, or the coercive prescriptions in K1 with its stated uniformity. In fact $\|\gamma_\Sigma Y\|_2\le K\tau$ by (K2). We give the extraction since (RP.31) concerns the entire angular functions. For every fixed nonintegral weight avoiding the finite indicial exponents and their integer shifts, (RP.7) gives expansions to that weight with powers and finite log polynomials and bounds in the corresponding strip norms uniformly on the family. To continue the RP2 induction, raise the weight by less than two at each step, avoiding the countable exceptional exponents. Taylor expand the smooth coefficients through more than the finite required order. Each known power forcing with its polynomial in $\log r$ is inverted on the Dirichlet sines. On the complement of a possible resonant sine invert $\partial_\phi^2+p^2$ successively down the polynomial degrees. In the resonant component solve $Q''+2p Q'=P$ in polynomials, with the free constant extracted by the flat inverse argument, since $p>0$. All the strip estimates then use only finite orders for each fixed target weight, as in RP2. Use enough orders for the trace on the fixed ray $\phi=\pi/2$, which is exactly $\Sigma$ in our chart for the true extension. At the two specified degrees the coefficients there are $a\sin(\nu\pi/2)$ and $(3/10)C\sin(5\pi/3)$, with nonzero constants and no other terms at those degrees. The conjugation is included in taking this trace.

Take an annulus $t<r<2t$ and substitute $r=t x$. Its scaled $L^2(dx\,d\sigma)$ norm on the ray is at most $K\tau t^{-1/2}$. At any fixed large weight $P$ as above the remainder is $O(t^P)$ there by the strip bounds. Use duality on the finite list of distinct powers of $x$ times powers of $\log x$ on $(1,2)$. They are independent by the elementary exponential polynomial identity after taking $\log x$. At the two selected degrees there are no logs and the constants are nonzero, so
$$
          \|a\|_2+\|C\|_2
                   \le K_P t^{-10/3}(\tau t^{-1/2}+t^P).
$$
Take $t=\tau^\zeta$ with $0<\zeta<\epsilon/(10/3+1/2)$, then $P$ sufficiently large to prove (RP.31). Only finite prior orders depending on $\epsilon$ are used for this estimate.

Consequently, under the margins of RP1 and the finite bounds needed for (RP.30)–(RP.31), arbitrarily small actual losses permit this full first-coefficient restoration with total $C^k$ motion bounded by $K_{k,\epsilon}\tau^{1-\epsilon}$ for any prescribed fixed $k\ge1$ and $\epsilon>0$ after choosing the two losses of exponent smaller. On the fixed envelope the near-identity motion has a $C^1$ realization controlled by its graph $C^1$ norm, with the shrinking taper as in RP2 using vanishing at the rim. The pulled Robin forms on the same room differ in operator norm by at most a constant times that movement. Hence by the uniform inverse and the unchanged right side, the new $\sqrt\Phi$ is at most $K'_{k,\epsilon}\tau^{1-\epsilon}$. This is an upper bound and **does not imply monotone descent**.

On a compact smooth family approaching a true zero with the stated strict margins on $G$ and its direction critical points, (RP.1) follows at the limit by RP4 and then in a neighborhood by continuity. This gives the applicability of the test there. It cannot be used to infer the existence of such a family. The mechanism supplies a true correction of one entire singular coefficient under finite assumptions, beyond finitely many angular readings. Its proof uses the original field of the intersection with its own outgoing condition and real geometry throughout. It neither controls all remaining degrees nor proves a common zero surface. Status of the CB construction remains OPEN.


# A real buried-wall iteration eliminating every nonintegral reentrant exponent

## RH1. The result and its limits

Use RP1–RP2 of [flow-pole.md](flow-pole.md), with the same one-room circular geometry, $D=A\cap MA$, $Y$ the actual outgoing total of $D$, $N$ the normal pointing from the solid into the fluid, $u,v$ the transverse coordinates there, $\sigma=b\theta$ arclength and $u=B(v,\sigma)$ the wall of $A$. Keep the full exposed envelope $O$ fixed, including $B$ at $v>0$. We change only the buried graph at $v<0$, hence retain the same prescribed unit plane and the same true exterior pressure of $O$. The angular opening and the first indicial exponent of the exterior of $D$ are
$$
                            \alpha=3\pi/2,\qquad \nu=2/3 .
$$
Assume the indicated part of the five-jet from the problem,
$$
    B=B_3 v^3+B_4 v^4+B_5 v^5+O(v^6),\qquad
             B_3=1/(4b^2),\qquad B_5=1/(120b^2).                 \tag{RH.1}
$$
The specified $B_4=-\sqrt2/(192 b^3)$ is permitted. Only the two displayed numerical coefficients enter the first resonant defect.

Use the expansion of $\widetilde Y=\sqrt{\rho/b}\,Y$ in the wedge chart of RP2. Its free positive frequencies are $(2j+1)\nu$, $j\ge0$, by mirror evenness. At a resonance fix the forced polynomial in $\log r$ by setting the degree-zero logarithmic coefficient in the resonant sine equal to zero. Thus each such frequency has one unambiguous free angular coefficient. Write $a_\mu$ for the coefficient multiplying $r^\mu\sin(\mu\phi)$ at the **noninteger** frequencies
$$
           \mathcal M=\{(2j+1)\nu:j\ge0\}\setminus\mathbb N.
$$
In particular $a_\nu=a$ in RP2, $a_{10/3}=3C/10$. Keep the notation $G$ for the normalized quadratic coefficient, so the degree-two term is $G r^2\sin(2\phi)/2$. Put $\omega=[G,G']$ with the notation of RP1. Require
$$
     \min |G|>0,\qquad \omega\text{ has a nonempty set of zeros,
                          all simple}.                             \tag{RH.2}
$$
This is an open condition. It uses the **actual** field of the intersection, with no choice of a fitted phase or an incident superposition.

**Theorem.** There is a fixed finite threshold $m_0$ with the following properties.

* If $a_\mu=0$ for all $\mu\in\mathcal M$ through $m_0$, the buried graph can be changed by a smooth increment, flat at the rim and supported in any prescribed fixed rim collar, so that the new physical intersection field has $a_\mu=0$ for **all** $\mu\in\mathcal M$. The changes are sums of actual real smooth increments supported at positive distances from the rim, with summable costs in each ordinary $C^k$ norm. In any prescribed order allowed by the margins in RH7 their total size may be made arbitrarily small. The resulting physical materials retain legality, asymmetry and the fixed envelope.
* The initial equalities through $m_0$ can be replaced by sufficiently small norms $\|a_\mu\|_2$ through that same finite threshold under fixed geometric and sufficiently many finite regularity bounds with strict margins. For any prescribed finite motion order one can also increase $m_0$ before specifying these bounds. Small actual full pressure loss under the corresponding bounds gives these small norms, as shown in RH8.
* Conversely a true mirror match always requires all these equalities. They remove every nonintegral power, including its logarithmic terms, from the real edge expansion. This still leaves the integer logarithms and the actual open-face test. No smallness threshold for a specific finite anchor is verified here. In particular the theorem is **not** a construction of equal far fields.

The new point relative to RP is a diagonal control in scaled coefficients $s^\mu a_\mu$. Its third radial moment is a logarithmic coefficient six degrees above a singular adjoint branch. Its transport uses a different angular constant from the ordinary second moment. This avoids outgoing matrix hypotheses even for the first coefficient under (RH.1). The support cost of the three controls is bounded by a **fixed power** of $1/s$ independent of the number and order of the restored coefficients. The fixed power is needed for the infinite iteration in RH7. We give details, since a submersion argument for each finite list with unquantified constants would not suffice.

## RH2. Formal defect in the actual reentrant sector

We recall the finite expansion argument from RP2 and RP8. In the smooth wedge chart
$$
       u=X+B(V,\sigma),\quad v=V+B(X,\sigma),\quad
                    (X,V)=r(\sin\phi,-\cos\phi)
$$
the conjugated equation multiplied by $r^2$ has flat part $(r\partial_r)^2+\partial_\phi^2$ and the remaining terms have an $r^2$ factor with smooth scaled coefficients as in (RP.7). Thus shifts of exponents by the forced equations are positive integers at least two. With symmetric zero side data the frequencies of the angular Dirichlet problem are precisely $(2j+1)\nu$. Inverting on the angular complement and on the resonant polynomials as in RP8 gives finite expansions through any fixed nonexceptional weight. This applies also to singular starting terms of negative degree prescribed below, by constructing a finite formal sum with its side values zero in the flattened variables and then correcting by a finite energy solution. At each degree use the indicated convention on the free term. The exponents of any two free modes differ by an integer only if the difference is a multiple of four. This includes signed frequencies when using a negative branch first. Hence the first possible resonance after a signed frequency $p$ is $p+4$.

Use unflattened polar coordinates $\widehat r,\widehat\phi$ in $(u,v)$ in the same orientation and write
$$
          K=1/(4b^2)+\partial_\sigma^2,\qquad
          \mathcal L=1+K,\qquad
          t=(u+v)/\sqrt2=\widehat r(\sin\widehat\phi-\cos\widehat\phi)/\sqrt2.
$$
The equation is
$$
    \Delta_{u,v}\widetilde Y+
         \left(\mathcal L-\frac{2t}{b}K+\frac{3t^2}{b^2}K+\cdots\right)
                                      \widetilde Y=0.
$$
The dots are the Taylor terms of $1+(1+t/b)^{-2}K$. The first boundary angle is
$$
          \widehat\phi=-B_3\widehat r^2+B_4\widehat r^3
                                    -B_5\widehat r^4+O(\widehat r^5).
$$
Consider $p=2$ or $p=-\mu$, $\mu\in\mathcal M$, with starting term $\widehat r^p\sin(p\widehat\phi) f(\sigma)$. In particular $p\alpha$ is an odd multiple of $\pi$. At shift two the angular expression is
$$
   -\frac{\sin(p\widehat\phi)}{4(p+1)}\mathcal L f+
                              p B_3\cos((p+2)\widehat\phi)f .
$$
Indeed the Laplacian gives the negative constant potential times the leading term and the two displaced side traces are canceled. There is no shift one, and the shift three cannot affect the trace or the equation at shift four.

At shift four take a symmetric particular solution and compute the common side trace, including the trace of the lower orders. Terms with $\sin(p\widehat\phi)$ angular factor from the constant potential and the radial part of $t^2$ have particular solutions of zero trace by radial inversion. The two other contributions to the particular trace are
$$
   -\frac{p B_3}{4(p+3)}\mathcal L f,\qquad
          \left(\frac{1}{48(p+1)}-\frac{1}{16(p+3)}\right)
                                                  \frac3{b^2}K f.
$$
For the second term use $t^2/\widehat r^2=(1-\sin(2\widehat\phi))/2$ and the two cosines of frequencies $p-2,p+2$ in the product with $\sin(p\widehat\phi)$. Their denominators in the radial inversion are $12(p+1)$ and $4(p+3)$. The first term comes from the cosine of frequency $p+2$ at shift two. The two side displacements add
$$
                     -p B_5 f+\frac{p B_3}{4(p+1)}\mathcal L f .
$$
The total trace is therefore $\Delta_p f$, with
$$
      \Delta_p=p\left(-B_5+\frac{1}{8b^2(p+1)(p+3)}\right).        \tag{RH.3}
$$
Here the angular operator cancels because $B_3=1/(4b^2)$. None of the denominators vanishes. In particular $\Delta_2=0$, and $\Delta_{-\mu}\ne0$ at every noninteger frequency considered, since $(p+1)(p+3)=15$ only at $2,-6$.

To remove this trace use the logarithmic harmonic obtained by differentiating $\widehat r^\lambda\cos(\lambda(\widehat\phi-\alpha/2))$ at $\lambda=p+4$. Divide by the derivative of $\cos(\lambda\alpha/2)$ there to obtain unit trace at the two limiting sides after division by $\widehat r^\lambda$. Its log coefficient is $-2\sin((p+4)\widehat\phi)/\alpha$. Multiplying by $-\Delta_p f$ gives the required correction. The term at shift six proportional to $\log\widehat r$ is determined by the shift-two calculation applied to this new branch of degree $p+4$. Indeed there is no second resonance before shift eight, and the coefficient of one logarithm obeys the same equation at its top degree. There is no log at shift five. The normal derivative at shift two of the cosine trace correction is zero on the limiting rays. Evaluation at the moved ray and projection onto the normal give no relative order-two corrections for the leading sine, as in RP2. Also $\widehat r/r=1+O(r^4)$ on the wall. It follows for the normal derivative, normalized by the coefficient $p r^{p-1}$, that the three terms of relative degrees $0,2,6$ with logarithmic orders $0,0,1$ are
$$
          f,\qquad -\frac{\mathcal L f}{4(p+1)},\qquad
          -\beta_p\,\frac{\mathcal L f}{4(p+5)},\qquad
                     \beta_p=\frac{2(p+4)\Delta_p}{\alpha p}.      \tag{RH.4}
$$
The log term at relative degree four is $\beta_p f$. For $p=-\mu$ it is nonzero as a multiplier. These log coefficients are unaffected by adding free terms of degree $p+4$ and then solving for their particular terms. Such terms have no logarithms at their first two shifts. The identities also hold when moving back into the smooth wedge chart. Equivalently the calculation just performed uses the physical conormal along the graph parametrized by $r=-v$, which is what enters the control.

## RH3. Localized adjoint tests for a finite list

Fix any finite $m$ larger than $50$, writing $\mathcal M_m=\mathcal M\cap(0,m]$. Constants and numbers of angular derivatives may depend on this list. The distinction below is that powers of $1/s$ in the operation of the controls are independent of $m$.

At one step take the current geometry to have an **unchanged tube** $0<r<R$ relative to a fixed smooth reference for this list, with
$$
                       R=s^{2/3}/4,\qquad s\downarrow0 .
$$
The variations for this step are supported at $s<r<2s$. On the entire current chart assume the fixed low bounds specified below, including a bounded outgoing inverse, sufficiently many fixed angular derivatives in the chart and strict (RH.2). The unchanged tube permits arbitrarily high finite order expansions there using the reference bounds at the needed orders. Constants for such estimates may depend on that reference. This assumption on the tube will be satisfied at every step, including on one sequence of shrunk supports.

For $\mu\in\mathcal M_m$ and smooth complex $\psi$ form a singular outgoing test $W_{\mu,\psi}$ with leading conjugated term
$$
                          r^{-\mu}\sin(\mu\phi)\psi .
$$
The higher singular tests need not be locally integrable at the seam. We use them only on the open exterior, in boundary integrals away from the rim, and in Green's identity with a deleted edge tube. For any real smooth change $h$ inside the annulus the tests can be normalized to give
$$
         \mu\alpha\int_\Gamma\psi\, da_\mu[h]\,d\sigma
              =-2\int h(r,\sigma)\,q(r,\sigma)\,
                              q_{\mu,\psi}(r,\sigma)\,dr\,d\sigma ,
           \qquad q_{\mu,\psi}=\partial_N\widetilde W_{\mu,\psi}. \tag{RH.5}
$$
Here $q=\partial_N\widetilde Y$ as before. The shape derivative of the incident-plus-outgoing field is outgoing with zero incident and has boundary value minus the normal speed times $\partial_N Y$, as follows from the supported diffeomorphism and the Eulerian derivative in F5. The graph change and the conjugations cancel the area factors as in (RP.19).

To prove the normalization, start with the formal negative branch of RH2, leading angular factor $-\sin(p\phi)\psi$, $p=-\mu$. Include every forced term through a fixed large **positive** nonexceptional weight above $60$ and below $62$. Set all free coefficients after the leading term equal to zero for now. Cut off smoothly in $R/2<r<3R/4$ and solve away its residual by an outgoing finite energy correction with zero wall values. All terms in the formal construction have zero side values in the flattened chart. The uncut residual is an ordinary square integrable function through the rim by the chosen order. The cutoff transition creates a forcing of $L^2$ norm at most $C_m R^{-\mu-1}\|\psi\|_{C^{d_m}}$ with some finite $d_m$, since the volume there is $O(R^2)$ and every later term gains a positive power over the leading degree, absorbing all log factors. In the dual energy norm this costs only $C_m R^{-\mu}\|\psi\|_{C^{d_m}}$ by angular Poincaré in $\phi$ at radius comparable to $R$ for tests zero on the sides. Thus the outgoing correction has local energy at most that latter bound on a fixed large ball. The correction can be chosen mirror even by symmetry and uniqueness.

Apply Green's identity outside $r=\epsilon$ to the Eulerian derivative and this outgoing test. The outer pairing vanishes. The remaining radial Wronskian has a finite expansion through degree zero with possible logarithms, with remainder tending to zero for each fixed $s$. It equals the fixed boundary integral for every sufficiently small $\epsilon$. Therefore any negative-degree terms and all nonconstant log terms at degree zero cancel in that integrated expansion. Its constant term from $da_\mu$ is $\mu\alpha\int\psi\, da_\mu$, since the two leading exponents are $\mu,-\mu$ and $2\mu\int_0^\alpha\sin^2(\mu\phi)\,d\phi=\mu\alpha$. The sign is that of (F5), with $N$ pointing into the fluid. All other contributions at degree zero come from $da_{\mu'}$ with $\mu'<\mu$ and $\mu-\mu'$ a positive integer, hence a multiple of four. Indeed the coefficient shifts in the equation, the chart and the Wronskian are integers and all regular modes of the adjoint correction have strictly positive exponent. No integer coefficient of the derivative field can enter this constant term because $\mu$ is noninteger. The remaining contributions are finite angular differential pairings determined by the fixed reference jets. Integrate by parts on the circle to place derivatives on $\psi$ and use already normalized lower tests to subtract them. Increasing $\mu$ through the list gives (RH.5). This only adds branches starting at relative degrees $4,8,\ldots$ and their continuations, with fixed smooth angular differential coefficients. None alters the log term at shift four or six or the ordinary first two shifts in (RH.4). The bounds on the correction still cost $C_m R^{-\mu}$ with finitely more derivatives of $\psi$.

We specify the resulting estimates on the working annulus. In
$$
                        \frac{r^{\mu+1}}{\mu} q_{\mu,\psi}
$$
the formal terms are integer shifts of the leading branch, starting at $0,2,3,4,\ldots$, with coefficients linear differential expressions in $\psi$. The shifts $0,2$ and the shifts $4,6$ of logarithmic order one are precisely
$$
     \psi,\quad -\mathcal L\psi/(4(p+1)),\quad
                  \beta_p\psi,\quad -\beta_p\mathcal L\psi/(4(p+5)).
                                                                    \tag{RH.6}
$$
There is no earlier logarithm. The sign change between the leading $\sin(\mu\phi)$ and $\sin(p\phi)$ cancels in the normalization by $\mu$. Keep the integer shifts through $10$ in this formal part. All further terms of the formal sum, including the finite normal and coordinate Taylor remainders, contribute $O_m(s^{10+1/2}\|\psi\|_{C^{d_m}})$ after the normalization. The coefficient functions here and below can be bounded by increasing $d_m$ a fixed finite amount for this list.

The energy correction contributes regular powers of the form
$$
        r^{\mu+\lambda}\sum_j c_{\mu,\lambda,j}(\sigma)
                                          (\log(r/R))^j ,
       \qquad
       \|c_{\mu,\lambda,j}\|_\infty
                   \le C_m R^{-\mu-\lambda}\|\psi\|_{C^{d_m}},     \tag{RH.7}
$$
where $\lambda$ ranges over positive free frequencies and their forced shifts through a fixed nonexceptional weight $P$ between $40$ and $42$. The unnormalized field degree here is $\lambda$. The normal derivative lowers it by one and the display includes the normalizing power. The error after (RH.7) is at most
$$
                        C_m (s/R)^{\mu+P}\|\psi\|_{C^{d_m}} .
$$
To verify these estimates, angular differentiation of the pulled inverse by the cutoff angular flow in RP2 gives the same energy estimate $C_m R^{-\mu}\|\psi\|_{C^{d_m}}$ through the fixed number of angular derivatives for expansion to weight $P$. The $R$ cutoff has zero angular derivative. The differentiated source estimates therefore lose no power of $R$. In the inner tube put $r=R t$. The cylinder proof of RP2 starts on the fixed subinterval $0<t<1/3$ with uniform coefficients since the chart is the fixed smooth one there. The cylinder energy in the transverse variables has no scale factor, and longitudinal terms in (RP.7) have the additional $R^2$ factor. The uncut residual has larger positive weight than required after multiplication by $r^2$ and is controlled by the same bound. The finite expansion to $P$ in $t$ now gives (RH.7) with its stated error by the strip estimates and the normal formula. Every fixed derivative of the chart used **outside** the unchanged tube for these correction estimates is among a fixed number of angular derivatives of the first-order variational coefficients, independent of $m$. Dependence on $m$ in the derivatives of the formal singular source uses only the smooth reference inside the unchanged tube. In particular a single finite low bound on the evolving geometry suffices here for all $m$.

The regular modes in (RH.7) have no logs before shift four from their own starting frequencies. At exponent $\lambda=16/3$ there is no such regular log. Indeed a shift of four or more there would require a positive free exponent at most $4/3$ differing from $16/3$ by an integer. The only such small frequency is $2/3$, whose difference is not an integer. The same absence holds at $8/3$ and $4/3$. These observations will be used only with the leading integral part of $q$ and its integer shifts.

## RH4. Scaled moments and the diagonal angular inverse

Let
$$
        \mathbf a_s=(s^\mu a_\mu)_{\mu\in\mathcal M_m},
                          \qquad e=\|\mathbf a_s\|_2
$$
using the sum of component norms. We will work when $e\le s^L$ with a sufficiently large $L$ independent of $m$. Fix $L\ge50$ for now. On $s<r<2s$ the true conormal has an expansion
$$
             q/r=G-r^2\mathcal L G/12+
                      \sum_{j=3}^{10} r^j P_j(\log r,\sigma)
                                      +O(s^{10+1/2}).             \tag{RH.8}
$$
The coefficients are bounded by fixed low estimates independent of $s$. There is no logarithm through shift six since $\Delta_2=0$ and the next possible resonance from an integral free frequency is at degree ten. To check (RH.8), take the regular expansion of $Y$ through a nonexceptional weight above $13$ and below $14$. This only uses finitely many fixed bounds in the entire smooth chart by RP2. The terms generated by each nonintegral free coefficient $\lambda<14$ have coefficients bounded by a fixed finite number of angular derivatives of $a_\lambda$. But $\|a_\lambda\|_2\le s^{L-\lambda}$. By interpolation with sufficiently high fixed bounds at these finitely many angular orders we obtain a bound $C s^{(L-\lambda)/2}$ through the required orders. Even after multiplication by $r^{\lambda-2}$ and fixed log powers this is absorbed in the remainder of (RH.8). The shift-two coefficient is (RP.3) for the quadratic term. Thus the claim holds on the annulus with no assumption of a general smooth continuation of $Y$ across the buried wall.

Substitute (RH.6)–(RH.8) into the differential (RH.5). In the variable $r=s z$, $1<z<2$, the scaled differential paired with $\psi$ is
$$
     s^\mu\!\int_\Gamma\psi\,da_\mu[h]
        =-\frac2\alpha s\int z^{-\mu} h(sz,\sigma)\,
                   \frac{q}{r}\frac{r^{\mu+1}q_{\mu,\psi}}{\mu}
                                                    \,dz\,d\sigma. \tag{RH.9}
$$
In the product including $z^{-\mu}$ keep all powers from the displayed finite sums, in the form $z^d(\log(sz))^l$. In (RH.7) replace $\log(r/R)$ by $\log(sz)-\log R$ in doing so. Use the union of this finite list over **all** rows $\mu\in\mathcal M_m$, filling in every smaller log order down to zero at a retained exponent. For each $\lambda\in\mathcal M_m$ include the distinguished pairs of power and log order given by
$$
                  (-\lambda,0),\quad (2-\lambda,0),
                                      \quad (6-\lambda,1).         \tag{RH.10}
$$
These are distinct as pairs. In particular the overlap of $6-\lambda$ with $2-(\lambda-4)$ is separated by log order. For $i=0,2,6$ let $H_{\lambda i,s}(z)$ be a real smooth interior profile on $(1,2)$ whose integral against the indicated pair in (RH.10) is one and against all the other pairs in the union is zero. The list of fixed powers and powers of $\log z$ is linearly independent by the elementary exponential polynomial identity. Invert its Gram matrix against a fixed interior bump and then the triangular change $\log z\mapsto\log z+\log s$. Thus the profiles can be chosen as finite sums of fixed smooth compactly supported functions with coefficients polynomial in $\log s$, depending on $m$. For every fixed $k$ their $C^k$ norms are $O_{m,k}((1+|\log s|)^{C_m})$.

For real triples $h_\lambda=(h_{\lambda 0},h_{\lambda 2},h_{\lambda 6})$ on the circle write $\mathbf h=(h_\lambda)_\lambda$ and use the real graph increment
$$
          (\mathcal H_s\mathbf h)(r,\sigma)=
             -\frac\alpha2\sum_{\lambda,i}
                   s^{-1-i}H_{\lambda i,s}(r/s)\,h_{\lambda i}(\sigma).
                                                                    \tag{RH.11}
$$
In particular, without increasing the exponent with $m$,
$$
       \|\partial_r^k\partial_\sigma^j\mathcal H_s\mathbf h\|_\infty
                          \le C_{m,k}s^{-8-k}\|\mathbf h\|_{C^j} . \tag{RH.12}
$$
The extra inverse power absorbs fixed logarithms. Angular norms hereafter are taken on the whole circle.

Let $T_s\mathbf h=d\mathbf a_s[\mathcal H_s\mathbf h]$. There is a diagonal operator $T$ with row
$$
 \begin{split}
     T_\mu h_\mu&=G h_{\mu0}+D_{p}h_{\mu2}
                                 +\beta_p D_{p+4}h_{\mu6},
                        \qquad p=-\mu,\\
     D_p f&=-\tfrac1{12}(\mathcal L G)f
                                    -\frac{\mathcal L(G f)}{4(p+1)}
 \end{split}                                                       \tag{RH.13}
$$
such that for every smooth test list $\boldsymbol\psi$,
$$
     |\langle\boldsymbol\psi,(T_s-T)\mathbf h\rangle|
                \le C_m s\,\|\boldsymbol\psi\|_{C^{d_m}}
                                         \|\mathbf h\|_\infty .    \tag{RH.14}
$$
The pairing is bilinear. We check every source of terms in this estimate.

* In the formal part of the adjoint derivative all shifts from $-\mu$ are integers. A retained selected power $i-\lambda$ there therefore requires $\mu-\lambda$ a multiple of four. Its scaling from (RH.9)–(RH.11) is $s^{\mu-\lambda}$. When $\mu>\lambda$ this gains at least four powers, with coefficients bounded for the list. When $\mu<\lambda$ the only possible nonnegative shift is $i=6$, $\lambda-\mu=4$, giving shift two. It has no log and is killed by the selected log profile. On the diagonal at $i=6$ the coefficient of log order one consists of the shift-six log in (RH.6) times $G$ and the shift-four log times $-\mathcal L G/12$. The absence of any additional log at those orders in (RH.8) is essential. Together with the ordinary shifts zero and two, and angular transpose of $\mathcal L$, this gives exactly (RH.13).
* The regular correction (RH.7) times a term of (RH.8) has exponent $\lambda'+j$ after multiplication by $z^{-\mu}$, with $\lambda'$ a positive regular exponent and $j$ a nonnegative integer shift from (RH.8). The only positive ordinary power in (RH.10) is $4/3$. It cannot occur, since the regular frequencies begin at $2/3,2,10/3,\ldots$ with forced shifts integer and at least two, and no shift by $2/3$ is possible. The positive log powers in (RH.10) are $16/3,8/3,4/3$. None can have a log here. The first possible regular log starts at $2/3+4$ and its difference from $16/3$ is $2/3$, which no integer shift realizes. From a larger regular starting frequency the first log would have degree at least six. There is also no log from the ordinary field in (RH.8) at these shifts. All regular contributions therefore vanish in the selected pairings. This cancellation holds irrespective of the possibly large regular coefficients of the dual solution.
* On the annulus each normalized sum in (RH.7) is bounded by $C_m\|\psi\|_{C^{d_m}}$ by $s/R=4s^{1/3}$, with error at most $C_m s^{13}\|\psi\|_{C^{d_m}}$. The product with the other remainders thus costs at most $C_m s^{10+1/2}\|\psi\|_{C^{d_m}}$ before the control factors in (RH.9). Those factors cost at most $C_m s^{-7}\|\mathbf h\|_\infty$ by (RH.12) and the measure factor $s$. This proves (RH.14).

We next solve every row in (RH.13) simultaneously by a real smooth linear choice $\mathbf h=R_0\mathbf F$ for any prescribed smooth complex list $\mathbf F$. One has
$$
             [G,D_p f]=-\frac{1}{2(p+1)}
                      \left(\omega f'+\frac{p+4}{6}\omega'f\right).
                                                                    \tag{RH.15}
$$
The constants $(p+4)/6$ and $(p+8)/6$ differ. Since $\beta_p\ne0$, a constant invertible real change of $h_{\mu2},h_{\mu6}$ reduces the bracket equation with target $f=[G,F_\mu]$ to
$$
                              \omega U'+\omega' V=f .
$$
Here is a smooth linear solution on the circle. Take a fixed cutoff $\chi$ equal to one near every zero of $\omega$ and supported where $|\omega'|$ is bounded below, using smaller neighborhoods if necessary under the open margins. Put $U'=(1-\chi) f/\omega$ first. Subtract a fixed smooth bump of integral one supported where $|\omega'|$ is bounded below, times the integral of this first proposal, to give $U'$ mean zero. Integrate from a fixed origin. The difference $f-\omega U'$ is supported where $|\omega'|$ is bounded below and division there gives $V$. This uses exactly the nonempty simple-zero hypothesis. Undo the constant matrix, and choose $h_{\mu0}$ by dividing the remaining parallel scalar product by $|G|^2$. These formulas give (RP.14)–(RP.15) in the angular orders with a fixed finite loss, directly by differentiation, the fixed denominator margins, and the interpolation for compositions in RP4. In particular $\|T\mathbf h\|_2\le C_m\|\mathbf h\|_{C^2}$. There is no assumption about constant-rank finite truncations of a general pressure map.

## RH5. Angular estimates with changing transverse resolution

We record the estimates on the full derivative used to turn the radial moments into true finite moves. For this fixed list, all powers denoted by $d_m$ may be increased by a fixed finite amount depending on the list. In contrast the fixed radial order $j_0$ in the angular norms $X_k$ of RP2 and the power $D_*$ below are independent of the list. The reference is smooth. Prior changes $w$ are zero throughout $r<R$ on the rays and the same angular chart is used there. Suppose
$$
                  X_j(w)\le A_j Z^j,\qquad Z\ge1 .
$$
We will use only $Z\ge N^{2/3}$, where $N$ is now the angular cutoff frequency, with $s=N^{-B_0}$ for a large fixed exponent $B_0$ that can depend on the list. The fixed low chart bounds throughout this proof are through a sufficiently high $k_*$, independent of the list. They include the fixed radial and angular orders for RP2 at $G$, (RH.7) through $P$, (RH.8) and the subsequent estimates using **absolute** low bounds. Bounds of order depending on $m$ for the formal singular jets in RH3 concern the fixed reference. Take $j_0$ large enough for the growing angular estimates of $G$ from (RP.4), and $k_*\ge j_0$.

For fixed $k$ we have
$$
 \begin{split}
       \|\mathbf a_s\|_{C^k}&\le C_{m,k}s^{-1}Z^{k+d_m},\\
       \|T_s\mathbf h\|_{C^k}&\le C_{m,k}s^{-D_*} L' Z^{k+d_m}
             \quad\text{if }\|\mathbf h\|_{C^j}\le L'A'_j Z^j .
 \end{split}                                                       \tag{RH.16}
$$
Here the norm of $\mathbf a_s$ refers to its angular functions, including the weights $s^\mu$. For triples with angular frequencies $\le N$ and the small amplitudes specified below the second derivative on the segment satisfies
$$
    \left\|d^2\mathbf a_s[\mathcal H_s\mathbf h,\mathcal H_s\mathbf h]
                                                   \right\|_2
                          \le C_m s^{-D_*}\|\mathbf h\|_\infty^2 . \tag{RH.17}
$$
One can take $D_*=2j_0+30$ after choosing $B_0$ sufficiently large depending on the list. The constants may depend on the reference, the fixed chart margins and the finitely many bounds used at the indicated orders.

Here is the verification. The angular energy proof of RP2, before extracting coefficients, applies to the current pulled exterior fields. It uses the first derivatives of the domain change and their angular derivatives. Thus through angular order $j$ it costs at most $C_{m,j}Z^{j+d}$ for the field, with fixed extra $d$, and the same times $s^{-8-j_0}L'$ up to fixed extra angular orders for one variation, by (RH.12). For a second derivative at a fixed finite number of angular orders one can use the same pullback directly. The domain coefficient derivatives through angular order $j$ involve at most that order plus a fixed number of extra angular derivatives of $w$ and the directions. At a point of the segment, $\mathcal H_s\mathbf h$ with frequencies $\le N$ satisfies
$$
              X_j(\mathcal H_s\mathbf h)
                 \le C_{m,j}s^{-8-j_0}N^{j+1}\|\mathbf h\|_\infty .
$$
Thus if $\|\mathbf h\|_\infty\le s^\Lambda$ with $\Lambda>j_0+10$ and the fixed low orders small, one may use $Z=N$ throughout the segment for the high angular estimates so long as $Z=N^{2/3}$ was allowed at its start. The extra factor per direction is at most $s^{-8-j_0} N^{d}$ for a fixed $d$ in the angular estimate apart from the factor $N^j$ for total angular order $j$. This follows also by the product interpolation in RP2 with up to two direction factors. These estimates use the ordinary energy inverse and its first two derivatives. No negative singular test is needed for (RH.16)–(RH.17).

On the inner tube $r<s/2$ all these fields and their variations solve the same homogeneous equation with the original reference coefficients and zero Dirichlet sides. Extract the expansion in variables $r/s,\phi,\sigma$ as in RH3, now up to a weight above $m$. The finite number of extra angular orders can depend on $m$. The number of transverse orders needed **in this tube** can likewise depend on $m$, since the physical geometry is exactly the fixed reference there. Uniform starting strip estimates follow from the angular energy bounds just proved, using a slightly enlarged inner tube. For the conversion of the extracted coefficients to $s^\mu a_\mu$, observe that all logarithmic polynomials at a degree transform by $\log r=\log(r/s)+\log s$. The constant coefficients thus transform with at most a fixed polynomial in $\log s$ for the list. The other normalization factors are the fixed powers $s^\mu$ already included in $\mathbf a_s$. The same is true at both shape derivatives since the reference coordinates coincide on that tube throughout the motion. Absorb the logarithms by one inverse power of $s$. This proves (RH.16). For (RH.17) the cost before absorbing the angular powers is at most $C_m s^{-1-2(8+j_0)}N^{d_m}\|\mathbf h\|_\infty^2$ from the two directions and the fixed extraction orders. Take $B_0>d_m$ to absorb the last angular power. This proves (RH.17) with the claimed common $D_*$. The use of the unchanged inner tube in this argument is essential. Bounding the current unscaled transverse derivatives through order $m$ on the full moving chart would not give this common power.

We only need a strong version of (RH.14) on frequency-limited triples. For such a triple use (RH.16) at $Z=N$ with $L'=C N\|\mathbf h\|_\infty$ by the elementary Fourier bound, and the same type of estimate for (RH.13). At any fixed large $K$ the $H^K$ norm of the difference is at most $C_{m,K}s^{-D_*}N^{K+d_m+1}\|\mathbf h\|_\infty$. Its $H^{-d_m-1}$ bound is $C_m s\|\mathbf h\|_\infty$ by (RH.14) with $d_m$ large enough. Choose $K$ so the high norm interpolation exponent $(d_m+1)/(K+d_m+1)$ is less than $1/(2(D_*+2))$, then choose $B_0>K+d_m+1$. Interpolation yields
$$
                  \|(T_s-T)\mathbf h\|_2
                       \le C_m s^{1/2}\|\mathbf h\|_\infty .       \tag{RH.18}
$$
All growth assumptions here are through fixed finite orders for each list. In particular the choice of $K$ for this step only increases the required **angular** bounds of type $X_j(w)\le A_j Z^j$ and the finite reference bounds. It places no additional fixed low-order requirements on the evolving geometry.

## RH6. Solving the weighted equations on the same physical geometry

We detail the iteration, adapting the angular selection of RP6–RP7 to the weighted output. Increase $B_0$ further if required for the fixed low estimates below. Use
$$
      N_{j+1}=N_j^{3/2},\qquad s_j=N_j^{-B_0},\qquad
               R_j=s_j^{2/3}/4,\qquad j\ge0.
$$
At stage $j$ all previous increments are supported at $r\ge s_{j-1}=4R_j$ if $j>0$. Thus the unchanged tube in RH3 and RH5 is available. Initially the reference is the actual starting geometry for this list. The scales can be made small enough to fit any prescribed fixed collar.

Fix a power $\Lambda>2k_*+j_0+30$. Set $p_*=D_*+6$. Take $L$ so large that
$$
          L>\max(50,\Lambda+3,2p_*+4).                            \tag{RH.19}
$$
These choices are independent of $m$. At stage $j$ with current graph $w$, write $s=s_j$, $N=N_j$ and let $e=\|\mathbf a_s(w)\|_2$. Over real angular polynomial triples with frequencies $\le N$ and $\|\mathbf h\|_\infty\le s^\Lambda$, select a minimizer of
$$
           \|\mathbf a_s(w+\mathcal H_s\mathbf h)\|_2
                                             +\|\mathbf h\|_\infty^2.
                                                                    \tag{RH.20}
$$
This is a compact finite-dimensional selection using the actual new physical fields. It employs the full list of angular functions. Every trial is geometrically safe for $N_0$ sufficiently large. Indeed (RH.12) bounds the trial ordinary $C^k$ cost by
$$
                C_{m,k}s^{-8-k}N^{k+1}\|\mathbf h\|_\infty
                         \le C_{m,k}s^{-9-2k}\|\mathbf h\|_\infty. \tag{RH.21}
$$
Thus through $k_*$ the sum of the bounds is small by the choice of $\Lambda$ and large $N_0$. This preserves all required low-order and test margins, including (RH.2), by the finite-order continuity of the regular coefficients from RP2. Also the angular bound
$$
                         X_k(w)\le A_k N^{2k/3}                    \tag{RH.22}
$$
holds for every fixed $k$. Indeed the previous increments cost at most $C_{m,k}s_i^{-8-j_0}N_i^{k+1}s_i^\Lambda$ in this norm. Factor out $N_{j-1}^k=N^{2k/3}$ and sum the remaining fixed positive power of $s_i$. This gives (RH.22) without any gain estimates. Bounds on the fixed reference in higher orders are allowed to depend on the order. For a fixed finite verification only finitely many such bounds are used.

We prove that whenever $e\le s^L$, the value at the same minimizer of (RH.20) satisfies, for every fixed $P'>0$,
$$
                 \|\mathbf a_s(w+\mathcal H_s\mathbf h)\|_2
                         +\|\mathbf h\|_\infty^2
                           \le C_{m,P'}(s^{-p_*}e^2+s^{P'}).       \tag{RH.23}
$$
The threshold on $N$ for this estimate can depend on $P'$. The choice rule for the physical increments does not.

Use the argument for (RP.24)–(RP.27) with the following precise substitutions. Start with residual $\mathbf F=-\mathbf a_s(w)$ having bounds $\|\mathbf F\|_{C^k}\le C_{m,k} N^{2k/3+P_1}$ for a finite excess $P_1$ independent of $k$, by (RH.16), (RH.22). For a residual with such bounds at angular exponent $\beta<1$ instead of $2/3$, $2/3\le\beta$, choose the trial
$$
                   \mathbf h_{\mathbf F}
                                =\Pi_{\le N^{\beta'}}R_0\mathbf F ,
                                \qquad \beta<\beta'<1 .
$$
The inverse in RH4 preserves bounds of exponent $\beta$ up to a fixed increase in the excess by (RP.15) and the corresponding bounds on $G$. Its discarded Fourier tail therefore costs less than any fixed inverse power of $N$ in every fixed low norm by the estimate in RP6. For any fixed $P''$ one gets
$$
     \|\mathbf h_{\mathbf F}\|_\infty
                    \le C_m N^{q_*}\|\mathbf F\|_2+C_{m,P''}s^{P''},
     \qquad
     \|\mathbf F-T\mathbf h_{\mathbf F}\|_2\le C_{m,P''}s^{P''}.    \tag{RH.24}
$$
The first inequality follows from (RP.24) in the fixed input orders of the low inverse bound (RP.14), the second from the $C^2$ bound in RH4. The fixed $q_*$ need only cover the low differential orders. One may increase $B_0$ after these orders are fixed, so $N^{q_*}\le s^{-1/8}$. No exponent of $s$ in (RH.19) has to increase. By (RH.18),
$$
         \|\mathbf F-T_s\mathbf h_{\mathbf F}\|_2
                 \le s^{1/4}\|\mathbf F\|_2+C'_{m,P''}s^{P''}
$$
for large $N$. The resulting residual has bounds at exponent $\beta'$ with fixed finite excess by (RH.16) and the polynomial frequency bound on the trial. The power $s^{-D_*}=N^{B_0 D_*}$ adds only a fixed angular excess, irrespective of the derivative order.

For fixed $P''$ perform more than $4(P''+1)$ such linear corrections with strictly increasing exponents starting at $2/3$ and ending below one. As in RP6 these are on the **same** geometry, scale and differential, implementing no intermediate graph changes. The sum $\mathbf h^*$ has frequencies at most $N$ and
$$
 \begin{split}
          \|\mathbf a_s+T_s\mathbf h^*\|_2&\le C_{m,P''}s^{P''},\\
          \|\mathbf h^*\|_\infty&\le C_{m,P''}s^{-1/8}(e+s^{P''}).
 \end{split}
$$
Take $P''$ large compared with $P',L,D_*$. The trial thus satisfies the amplitude constraint by (RH.19). Taylor's formula and (RH.17) bound its nonlinear remainder by $C_m s^{-D_*}\|\mathbf h^*\|_\infty^2$. This proves (RH.23) for the trial and hence the actual minimizer. For each fixed $P'$ the preceding proof uses only a finite sequence of Fourier tail estimates, hence only finite orders of (RH.22), (RH.16) and the reference data.

Assume first that $e_0=\|\mathbf a_{s_0}\|_2\le s_0^L$. Fix a single $P'>2L+4$ for the initial induction. After the true move the new weights only decrease, since all $\mu$ are positive and $s_{j+1}<s_j$. Thus at each step started with $e_j\le s_j^L$,
$$
        e_{j+1}+\|\mathbf h_j\|_\infty^2
           \le C_{m,P'}(s_j^{2L-p_*}+s_j^{P'})
                                 \le s_j^{3L/2}=s_{j+1}^L
$$
for sufficiently small $s_0$ by (RH.19). This verifies the continued applicability through the whole run with only finitely many prescribed bounds. For later estimates (RH.23) holds for every fixed $P'$ on the same run at all sufficiently late indices. Consequently if $e_j=O(s_j^q)$ for some $q\ge L$, take $P'>2q$ and obtain
$$
             e_{j+1}=O\left(s_{j+1}^{(2q-p_*)/(3/2)}\right),
               \qquad \|\mathbf h_j\|_\infty=O(s_j^{q-p_*/2}) .
$$
The exponents increase without bound. This proves rapid decay of the selected amplitudes, and by (RH.21) every fixed ordinary motion cost is summable. Importantly $e_j$ decays faster than $s_j^m$, so **each unweighted** $a_\mu$ in the list tends to zero. The limit chart is smooth with flat increment at the rim. Each unweighted coefficient depends continuously there by the finite expansion argument at its own fixed order, so each is exactly zero. The conclusion does not use convergence of the weighted outputs alone.

For later use the initial induction also gives for each integer $k$ with positive displayed exponent
$$
     \sum_j \|\mathcal H_{s_j}\mathbf h_j\|_{C^k}
                      \le C_{m,L,k} s_0^{L-p_*/2-9-2k} .          \tag{RH.25}
$$
This follows from (RH.23) at the one initial $P'$ and (RH.21). The constants can depend on the fixed reference and the list. The exact restoration through $m$ has no restriction on orders in its absolute summability claim.

## RH7. Passing to the entire noninteger list

Choose once a base value $L_0$ satisfying (RH.19), large enough that (RH.25) through $k_*$ has positive exponent at $L_0$. Choose $m_0\in\mathcal M$ so large that $m_0>2L_0+50$. This is a finite threshold and the fixed number $k_*$ and exponents in (RH.19) are independent of it. If a motion budget is prescribed through an additional finite order $k_{\rm init}$, first take $L_0$ large enough for the same positive exponent through that order as well. For a given threshold this budget assertion applies to any such order with $L_0-p_*/2-9-2k_{\rm init}>0$.

If the starting finite list through $m_0$ is only small, use RH6 first at $m=m_0$, $L=L_0$. Choose $s_0$ sufficiently small for the required estimates and any initial budget through the indicated finite orders, then require
$$
                    \sum_{\mu\le m_0,\ \mu\in\mathcal M}
                               \|a_\mu\|_2\le s_0^{L_0}.
$$
This implies the weighted smallness. The constants determining this finite threshold can be chosen under the fixed low bounds, strict test margins and the finite **reference** bounds used for the initial induction in RH6. The subsequent rapid decay for that run uses the higher bounds on the smooth reference only after the induction has closed. If the starting finite list is already zero, this first step is omitted.

Proceed through $\mathcal M$ in increasing order past $m_0$. At the start of the list ending at $m$ take as reference the actual smooth limit from the preceding list. Every lower noninteger coefficient is **exactly zero**, so for this reference
$$
                           e_0=s_0^m\|a_m\|_2 .
$$
Now take $L=m/2$. For every sufficiently small $s_0$ the initial bound $e_0\le s_0^L$ holds automatically, even if the new coefficient is large. Choose the support exponent $B_0$ and all finite-order constants for this particular list at this reference as above. At each list take $s_0$ sufficiently small to meet all of its estimates and additionally to fit in the given collar and to spend at most $\epsilon 2^{-n}$ through order
$$
                    k_n=\left\lfloor
                          (L-p_*/2-10)/2\right\rfloor ,
$$
where $n=1,2,\ldots$ counts lists past $m_0$. This is possible by (RH.25). These orders include the initial low orders after increasing $m_0$ as stated and tend to infinity. Take $\epsilon$ small enough for the geometry and test margins with the initial correction included. There is no uniformity claim across the references. The choice is made at each one, using its own smooth geometry. The strict low tests persist by continuity from the original chart under the total low-order budget. At the end of each list RH6 gives the simultaneous vanishing through its terminal frequency, including every previously restored coefficient.

Every fixed $C^k$ cost sums over all these lists. There are finitely many earlier lists with $k_n<k$, each with summable $C^k$ cost by RH6, and all later lists satisfy the displayed summable budgets. Thus the sequence of successive exact list limits converges smoothly. This is a nested construction with an infinite limit at each list, justified by absolute ordinary derivative costs. It need not be interpreted as a finite number of sampled angular adjustments at a list. The final graph is smooth, supported in the chosen collar and flat at the seam. As in RP7, the chart margins preserve both physical boundaries, their joins, their connected exterior and interior conditions, and positive asymmetry. The envelope and the prescribed incidence have remained fixed. Coefficient continuity at each fixed degree proves that every $a_\mu$ with $\mu\in\mathcal M$ vanishes there. Since all forced shifts in (RP.7) are integers, integer terms cannot generate noninteger ones. By the recurrence this removes all noninteger powers and all logarithmic terms at those powers.

## RH8. Reading the finite entrance condition from physical pressure

At a true match the complex physical total of the intersection is the actual single-material total on the fluid side at the rim, by K1 and F3. It is smooth there up to the ordinary single wall. The interior-ray expansion must therefore have zero noninteger coefficients. This gives the necessity asserted in RH1 without any nondegeneracy assumption.

In the opposite direction keep the pressure experiment of G1 and (K2), for instance with fixed $i\,\mathrm{Id}$ on the actual exposed face. For each fixed list and fixed $\epsilon>0$, under sufficiently many finite reference bounds and nondegenerate chart margins one has
$$
        \sum_{\mu\in\mathcal M_m}\|a_\mu\|_2
                            \le C_{m,\epsilon}\tau^{1-\epsilon},
                           \qquad \tau=\sqrt\Phi\le1 .            \tag{RH.26}
$$
To see this, $\|\gamma_\Sigma Y\|_2\le K\tau$ by (K2) as used in RP8. Restrict the expansion to $\phi=\pi/2$, exactly the exposed face in the chart. For $\mu\in\mathcal M$ one has $\sin(\mu\pi/2)\ne0$. The degree-$\mu$ coefficient of log order zero on this ray is $a_\mu\sin(\mu\pi/2)$ plus terms determined by lower noninteger free coefficients by finite angular differential operations. There is no contribution from integer terms. On $t<r<2t$ use (RP.31)'s finite-power extraction with weight $P>m$ large and nonexceptional. Isolating the entire polynomial in $\log r$ at each degree $\mu\le m$ costs
$$
           C_P (1+|\log t|)^{C_P}t^{-m}
                                     (\tau t^{-1/2}+t^P)
$$
in $L^2_\sigma$. This includes the triangular change between $\log(r/t)$ and $\log r$. Taking $t=\tau^\zeta$ with sufficiently small $\zeta>0$ and then choosing $P$ sufficiently large gives $O(\tau^{1-\epsilon'})$ for any prescribed $\epsilon'>0$. The same holds through any prescribed fixed angular derivatives with a slightly larger loss of exponent, by interpolation with sufficiently high fixed bounds on the expansion coefficients. Starting at $\nu$, subtract the known lower contributions successively. For this **finite** triangular system choose enough angular orders at the start and a sufficiently small $\epsilon'$ to obtain (RH.26). This extends the two-degree reading of RP8.

Thus the finite entrance condition can follow from a small true pressure loss with the indicated quantitative margins. No sequence of changing geometries is asserted to retain those margins. Even on the resulting smooth graph the integer series may still contain logarithms and agreement on the entire physical open face is a separate requirement. In particular the argument proves neither a decrease of the full objective at every support scale nor a solution of the original uniqueness question. Status remains OPEN.


# Prescribing the entire reentrant Taylor series from the true exterior pressure

## RI1. Scope

This continues [flow-hierarchy.md](flow-hierarchy.md) (RH) on the same actual intersection exterior and smooth physical graph. Use (RH.1)–(RH.2), including $B_4=-\sqrt2/(192b^3)$ for definiteness. Write
$$
          \mathcal S=\{(2j+1)2/3:j\ge0\},
                  \qquad\mathcal S\cap\mathbb N=\{2,6,10,\ldots\}.
$$
Use the free coefficients $a_\mu$ of $\widetilde Y$ for **all** $\mu\in\mathcal S$, with the same log-polynomial normalization as in RH1. In particular $a_2=G/2$ in (RP.2). The prescribed sequence $a_\mu^*$ consists of arbitrary smooth complex functions for integer $\mu\in\mathcal S$ and zeros for noninteger $\mu$. No growth bound as $\mu\to\infty$ is assumed.

**Theorem.** With the fixed low margins of RH, a finite initial smallness condition on $\|a_\mu-a_\mu^*\|_2$ through a sufficiently large finite list permits a real smooth buried graph change realizing
$$
                            a_\mu=a_\mu^*\quad(\mu\in\mathcal S) .  \tag{RI.1}
$$
The same conclusion holds under initial exact agreement through that list. The graph change is flat at the entire rim, supported in an arbitrarily prescribed fixed collar, and has summable ordinary $C^k$ costs at every fixed order. Its total size through any prescribed finite order can be made as small as desired by choosing the list and smallness thresholds accordingly. As in RH7 the entrance thresholds require only finite bounds, now also on the finite initial target list. The methods do not give an initial threshold uniform under collapse of charts or inverse bounds.

In particular suppose the true exterior field $Z$ of the fixed envelope for the specified unit plane has its complete smooth edge expansion with **no logs**. Use its Taylor series as in RI6 for the target. Subject to the finite entrance condition this gives an actual intersection field $Y$ agreeing to **every order around the complete circle** with this prescribed exterior. Its Dirichlet trace on $\Sigma$ is flat at the circle. Its conormal agrees to every order there with the actual exterior pressure, with both phases and their correct normalization. This control imposes no angular cutoff on any final coefficient. It still leaves a possible nonzero flat discrepancy on the open face, and does not solve CB. We give the connection of the entrance condition to the true pressure loss and the precise remaining test in RI6.

The two low tests $p=-2,-6$ require a coupled correction. At $p=-2$ a radial source resonance adds a fourth-order angular operator. At $p=-6$ the shift-four logarithm is zero by (RH.3). We compute its shift-eight symbol and use two real interval tests to separate the two rows and remove their finite angular defects.

## RI2. The shift-eight logarithm at $p=-6$

Use the notation of RH2, first with the physical length changed to $\sqrt2 b$ and the angular variable $\theta=\sigma/b$. Thus use dimensionless polar variables $R=\widehat r/(\sqrt2 b)$ and $\phi=\widehat\phi$ **only in this calculation**, with transverse components $(R\sin\phi,-R\cos\phi)$. Put
$$
                  D=b^2,\qquad x=\partial_\theta^2+1/4,\qquad
                  g=\sin\phi-\cos\phi .
$$
In these units the potential after conjugation is $2(D+x/(1+R g)^2)$. The first side angle has expansion
$$
               \delta(R)=-R^2/2-R^3/48-D R^4/30+O(R^5) .
$$
Use the negative branch normalized so its leading normal derivative coefficient is one. In its regular part through shift seven write the field as
$$
                  R^{-6}\sum_{k=0}^7 R^k P_k(\phi)\psi ,
              \qquad P_0=\sin(6\phi)/6,\qquad P_1=0 .
$$
Any angular operators act on $\psi$. There is no log through these orders by (RH.3). At $k=4$ first omit the free harmonic of frequency two. A different choice can be kept separately as an added degree $-2$ branch. We will see why that choice disappears.

To find the terms of differential order at least five in the first log coefficient it suffices to keep the constant side coefficients through order four above and to use $x$ as an indeterminate. Indeed the step of adding a longitudinal operator costs at least two powers of $R$, and all side coefficients of shifts less than five are constants. A term involving a side coefficient of shift at least five can use at most one additional second order operator through shift eight, whether acting before or after that coefficient. All such terms have differential order at most two. The same power count shows that the remaining terms of orders exceeding four come from $x^3$ or $x^4$, with no independent fifth derivative. Work in the actual unflattened variables here, so the higher angular dependence of the graph occurs through side traces. The normal derivative for the first logarithm uses only the leading flat normal derivative, since no lower term has a logarithm.

Here is the finite calculation. For $k=2,\ldots,6,8$ use
$$
 \begin{split}
    F_k &= -2(D+x)P_{k-2}
            -2x\sum_{j=1}^{k-2} (-1)^j(j+1) g^j P_{k-2-j},\\
    T_k &=-[R^k]\sum_{l<k} R^l P_l(\delta(R)).
 \end{split}                                                       \tag{RI.2}
$$
The term with $l=7$ is unnecessary at $k=8$ since the angle starts at two. Through $k=6$ solve
$$
           (\partial_\phi^2+(k-6)^2)P_k=F_k,\qquad
                                     P_k(0)=P_k(\alpha)=T_k .
$$
For reproducibility, on a mode of frequency $n$ first divide its coefficient in $F_k$ by $(k-6)^2-n^2$. None of the modes needed here has zero denominator. Call this particular sum $V_k$. Add
$$
   (T_k-V_k(0))
        \{\cos(l\phi)+\tan(l\alpha/2)\sin(l\phi)\},\qquad l=|k-6|
$$
when $l\ne2$. This includes the constant correction at $l=0$. At $l=2$ the trace is already correct and we use $P_4=V_4$. These rules preserve reflection symmetry. Denote $\sin(n\phi),\cos(n\phi)$ by $s_n,c_n$. The entries needed for the two highest orders are
$$
\begin{array}{c|l}
 (k,j)&[x^j]P_k\\ \hline
 (2,0)&c_4/2+D s_6/60\\
 (2,1)&s_6/60\\
 (3,1)&(c_3+s_3)/80+(-c_5+s_5)/48+(c_7+s_7)/120\\
 (4,1)&c_4/24+(1/32+D/480)s_6+c_8/120\\
 (4,2)&s_6/960\\
 (5,2)&(-c_1+s_1)/960+(c_3+s_3)/320+(-c_5+s_5)/320+(c_7+s_7)/960\\
 (6,2)&1/640+s_2/80+(67/8640+D/5760)s_6+c_8/640\\
 (6,3)&s_6/17280 .
\end{array}
$$
For example $T_4$ at order $x$ comes from the order-two angle times $[x]P_2'(0)$ and equals $1/20$. This equals $[x]V_4(0)$ from the table. At the next two steps the homogeneous correction at frequency one and the constant correction at frequency zero are included. Substitution into (RI.2) gives
$$
 \begin{split}
   [x^4]F_8&=-s_6/8640,\qquad [x^4]T_8=0,\\
   [x^3]F_8&=1/960-s_2/24+c_4/320
                   -(83/2160+D/2160)s_6-c_8/96,\\
   [x^3]T_8&=1/5760 .
 \end{split}                                                       \tag{RI.3}
$$
In the last line only the leading side angle times $[x^3]P_6'(0)$ enters. These tables can be checked by ordinary trigonometric multiplication, using $g=\sin\phi-\cos\phi$ in (RI.2).

Let the log term at degree two be $R^2\log R\,A\sin(2\phi)$. Removing it from the equation leaves angular source $F_8-4A\sin(2\phi)$ and side values $T_8$. Integration against $\sin(2\phi)$ gives
$$
                     2\alpha A=\int_0^\alpha F_8\sin(2\phi)\,d\phi
                                                    -4T_8 .        \tag{RI.4}
$$
The integral against $1,c_4,c_8$ is $1,-1/3,-1/15$, respectively. Thus their combined contribution in (RI.3) is $1/1440=4[x^3]T_8$. The $s_6$ term is orthogonal. Consequently $[x^4]A=0$ and $[x^3]A=-1/96$. For the normalized normal derivative the factor is $2A$. Returning to the original units, $x=b^2\partial_\sigma^2+1/4$ and relative degree eight costs $(\sqrt2 b)^{-8}$. The coefficient of relative degree eight and log order one, in the normalized normal derivative of the $p=-6$ branch, is therefore
$$
                \mathcal C\psi
                =-\frac{1}{768 b^2}\partial_\sigma^6\psi
                                +\sum_{j=0}^4 c_j\partial_\sigma^j\psi ,
                         \qquad c_j\ \text{real smooth}.           \tag{RI.5}
$$
This form uses the stated convention of omitting the unflattened free $-2$ term. In this convention the normalized ordinary coefficient of relative degree four is a real differential operator of order at most four, by the same recurrence and taking the physical normal. Normal projection and angle evaluation use only the fixed low graph jets there. In RI3 we remove all dependence on the convention for the free $-2$ term.

## RI3. Separating the order-six row from order two

Fix a finite list $\mathcal S_m=\mathcal S\cap(0,m]$ with $m>50$. Use the unchanged tube of RH3 at $R=s^{2/3}/4$, restoring here all the chart notation of RH. The scaled vector is now
$$
                     \mathbf e_s=(s^\mu(a_\mu-a_\mu^*))_{\mu\in\mathcal S_m}.
$$
The near-state condition $\|\mathbf e_s\|_2\le s^L$ with $L\ge50$ implies exactly the previous smallness for every noninteger mode in the list, sufficient for (RH.8). Integral coefficients in (RH.8) are actual ones. They are controlled in the needed low norms, and need not equal their targets during a motion.

Use (RH.5) also for the integer frequencies. The proof is unchanged when all lower free modes are included. In the deleted-tube Green identity the constant terms at a row $\mu$ come from lower free frequencies differing by positive multiples of four, possibly now integer frequencies. The triangular subtractions for the normalized test use precisely those lower rows. Changing from the wedge to the unflattened convention in RI2 at a negative starting degree changes the freely added lower branches. For row six the only lower singular branch that can enter is degree $-2$. The tests can have a regular remainder as before. The negative branches with $p=-\mu\le-6$ integral give (RH.6) too, including $\beta_{-6}=0$. There is a separate radial resonance at $p=-2$ that must be kept. At shift two the trace correction there is a constant harmonic with zero normal derivative. At shift four the terms of the right side proportional to $\sin(p\widehat\phi)$ before radial inversion include
$$
     \left(\frac{\mathcal L^2}{4(p+1)}-\frac{3K}{2b^2}\right)\psi,
           \qquad K=1/(4b^2)+\partial_\sigma^2,\quad\mathcal L=1+K .
$$
These are exactly the contribution from the radial shift-two term and the radial part of the quadratic potential. At $p=-2$, $p+4=-p$, so the particular solution for this sine uses $\widehat r^2\log\widehat r$ divided by four, and has zero angular side values. The remaining cosine inversions and the side correction give exactly the trace $\Delta_{-2}$ and its normalized log term $\beta_{-2}$ by RH2. Thus the full shift-four logarithmic multiplier at $p=-2$ in the normalized normal derivative is
$$
       P=\beta_{-2}\mathrm{Id}-\mathcal L^2/16-3K/(8b^2),
             \qquad\beta_{-2}=2(2)\Delta_{-2}/(-2\alpha).          \tag{RI.6a}
$$
This is self-transpose. We will not divide by it. The older RI3 incorrectly used just the trace contribution here, and is withdrawn. The new proof solves both low rows together by real variations.

Use the union of radial powers and log orders in RH4 on the full list, with these selected entries. For every $\lambda$ other than two and six retain (RH.10). For $\lambda=2$ take
$$
                   (-2,0),\qquad (0,0),\qquad (2,1)
$$
and for $\lambda=6$ take $(-6,0),(-4,0)$. The selected pairs are distinct. Denote the three dual profiles for row two by $H_A,H_B,H_C$ in the displayed order, with the scaling and logarithm conventions of RH4. For real functions $w=(u,v,h)$ set
$$
        \mathcal J_s(w)=-\frac\alpha2\left(
                 s^{-1}H_A(r/s)u+s^{-3}H_B(r/s)v+s^{-5}H_C(r/s)h
                                     \right).                     \tag{RI.6b}
$$
The row-two principal response to this is
$$
                 T_2(w)=G u+D_{-2}v+P(G h),                      \tag{RI.6c}
$$
by (RH.13) and (RI.6a). Use two forms of this control. The row-two trial uses arbitrary $w$ and the expression (RI.6b). The row-six trial uses its own two ordinary profiles as in (RH.11), **plus**
$$
                 s^{-4}\mathcal J_s(w_0),\qquad T_2(w_0)=0 .      \tag{RI.6}
$$
Here $w_0$ will be a linear combination with real scalar coefficients of a fixed finite number of smooth kernel triples calculated on the current geometry in RI4. This removes the potentially large $s^{-4}$ effect of (RI.6) on row two exactly in the formal derivative. The differential of the fixed target itself is zero.

To compute the contribution of (RI.6) to row six, work in the unflattened negative branch of RI2. Write $Q_j$ for the operator on $\psi$ giving the ordinary shift-$j$ normalized normal derivative for this branch, $Q_{Y,j}$ for the ordinary shift-$j$ coefficient of the integral part of $q/r$, and $Q_{Y,8}^\ell$ for its shift-eight log coefficient of log order one. Use $Q_0=\mathrm{Id},Q_1=0$, $Q_{Y,0}=G,Q_{Y,1}=0$. With bilinear transposes define
$$
  A_j^{\mathsf t}\psi=\sum_{l=0}^j Q_{Y,j-l}Q_l\psi
                      \quad (j=4,6),\qquad
  C_*^{\mathsf t}\psi=G\mathcal C\psi+Q_{Y,8}^\ell\psi .          \tag{RI.7}
$$
These are exactly the selected products. There is no log before shift eight in either integral expansion used in this row because $\Delta_{-6}=\Delta_2=0$. The extra singular branch of degree $-2$ allowed in the row-six test normalization adds only an angular differential operator applied to $T_2(w_0)$ on the selected terms. Indeed it starts at relative shift four with arbitrary test coefficient, and the three picked pairs then read its ordinary shifts zero and two and its log shift four, including (RI.6a). Its contribution is zero by the kernel condition. Regular branches do not affect the selected terms as checked below.

Here are the high angular orders of (RI.7). Write $\partial=\partial_\sigma$ and $O_j$ for differential operators of order at most $j$ with smooth coefficients. Both $d_j$ below are real. We have
$$
 \begin{split}
 A_4^{\mathsf t}
      &=G\partial^4/640+(d_4 G-G''/240)\partial^2+O_1,\\
 A_6^{\mathsf t}
      &=G\partial^6/23040+(d_6 G-G''/7680)\partial^4+O_3,\\
 C_*^{\mathsf t}
      &=-G\partial^6/(768 b^2)+O_4 .                            \tag{RI.8}
 \end{split}
$$
In fact $Q_2=\mathcal L/20$, $Q_{Y,2}=-\mathcal L G/12$. The highest pieces of $Q_4,Q_6$ are $\partial^4/640,\partial^6/23040$ by the $s_6$ coefficients of $(4,2),(6,3)$ in RI2. The angular derivative of the sine gives a factor six, and the length factors in these two terms are $1/4,1/8$ after canceling the powers of $b$. The change of angle and normal from the straight rays cannot affect these highest coefficients since it costs positive shifts. There is no piece at orders three and five respectively. A longitudinal Laplacian costs at least two shifts, all wall coefficients through shift four are constant, and the possible angular part of the normal involving a differentiated graph only starts from the higher graph terms. Thus the next pieces at orders two and four are real coefficients. The remaining product $Q_{Y,3}Q_3$ in $A_6^{\mathsf t}$ has order at most two. This proves the first two lines. The last is (RI.5).

The principal operator replacing row six is therefore
$$
      T_6=G k_0+D_{-6}k_2+S(w_0),\qquad
                       S(u,v,h)=A_4u+A_6v+C_*h .                 \tag{RI.9}
$$
The unrestricted row-two trial acts on row six only with scale $s^4$. On every higher integral row $\mu$ the contributions from the low-row controls cost at most a constant times $s^{\mu-6}$ in weak norms. In this statement $w_0$ is measured by the sum of the magnitudes of its scalar parameters, with bounded profile norms in the required low orders as shown below. The other formal off-diagonal rules of RH4 hold, since the overlap of a shift-six log profile with a shift-two term has no log in the latter. There is no integer to noninteger formal mixing. The only positive ordinary power selected is still $4/3$. The new positive selected log power $2$ in (RI.6b) has no regular log contribution in the reentrant problem, since the first possible regular log starts at $2/3+4$. The other positive selected log powers are covered by RH4. Thus all regular correction cancellations in that proof persist. The maximum control cost with logarithms absorbed is $C_m s^{-10}$ before ordinary radial derivatives, so the remainders of RH4 now cost at most $C_m s^{10+1/2-9}$ times the same profile and test bounds. This gives (RH.14) for the full list with (RI.6c) and (RI.9).

## RI4. Angular inverse for the two low rows

We prove that the system (RI.6c), (RI.9) has a continuous real smooth right inverse with finite loss of angular derivatives, with exactly the bounds used in RH4. By (RH.15) the bracket with $G$ of $D_{-6}h$ is a nonzero constant multiple of
$$
                         \omega h'-\tfrac13\omega' h.             \tag{RI.10}
$$
For a real smooth right hand side $f$ consider (RI.10) equal to $f$. There is a unique smooth solution near each simple zero. Indeed in a coordinate $t$ about the zero let $\omega=t v(t)$, $v$ nonzero, and put $h=|v|^{1/3}g$. The equation becomes
$$
             t g'-g/3=F,\qquad F=\operatorname{sgn}(v)|v|^{-4/3} f .
$$
The smooth solution is
$$
             g(t)=-3F(0)+\int_0^1 z^{-4/3}\big(F(zt)-F(0)\big)\,dz .
$$
The integral converges by first-order subtraction and can be differentiated through all positive orders since the factor from one derivative restores integrability. The homogeneous power $|t|^{1/3}$ on either side precludes any additional smooth solution.

On a component $J$ between two zeros, the solutions from both ends agree if and only if
$$
                 \mathcal L_J f=
                      \operatorname{fp}\int_J|\omega|^{-4/3} f\,d\sigma=0 .
                                                                    \tag{RI.11}
$$
Here the finite part deletes distance $\epsilon$ at each endpoint and subtracts the sum of the two divergences $3\epsilon^{-1/3}|\omega'|^{-4/3} f$ evaluated at the respective endpoints. To prove the criterion integrate $(|\omega|^{-1/3}h)'=\operatorname{sgn}(\omega)|\omega|^{-4/3} f$ between the deleted endpoints. For the smooth solutions the endpoint expansions of $|\omega|^{-1/3}h$ have only the leading divergence and an $O(\epsilon^{2/3})$ remainder. The coefficients of those divergences agree with the formula by (RI.10) at the endpoints. A difference between the two solutions adds exactly a constant to $|\omega|^{-1/3}h$. This proves (RI.11) in both directions. The finite-part functionals are continuous on $C^1$, uniformly with the simple-zero margins and fixed low bounds on $\omega$, by first-order subtraction in each local coordinate.

We construct the low-row triples for both finite defects. By (RH.15),
$$
    [G,D_{-2}v]=\tfrac12\omega v'+\tfrac16\omega' v .
$$
There is exactly one scalar condition on each interval for this operator, given by pairing with $|\omega|^{-2/3}$. Indeed multiply the equation by $2\operatorname{sgn}(\omega)|\omega|^{-2/3}$ and integrate $(|\omega|^{1/3}v)'$. The unique smooth solution at each endpoint is obtained by taking zero integration constant there. Locally with $\omega=t b_0(t)$, write $v=|b_0|^{-1/3}z$. The equation becomes $t z'+z/3=F$ with $F$ a fixed smooth multiplier of the original right side, solved by $\int_0^1 x^{-2/3} F(xt)\,dx$. In particular if $h$ is supported strictly inside one interval and
$$
             \ell(h)=\int_J|\omega|^{-2/3}[G,P(G h)]\,d\sigma=0,    \tag{RI.12}
$$
then there is a unique kernel triple of (RI.6c) with this $h$. Its $v$ is supported between the first and last points of support of $h$ by the integral formula. Its $u$ there is
$$
                 u=-\Re\left(\frac{D_{-2}v+P(G h)}{G}\right).
$$
All three vanish off that compact subinterval.

We show on each interval that $\ell$ is a nonzero functional and that a compactly supported kernel triple has nonzero $\mathcal L_J[G,S(w_0)]$. This proves the missing surjectivity in both (RI.6c) and (RI.9). We give the endpoint calculation with scaled bumps, which also verifies the compatibility of the two real corrections.

Measure the coordinate $t$ from the left endpoint into $J$, put $\omega'(0)=d\ne0$, $x=t/\varepsilon$, $E_x=x\partial_x$, and first use $h=H(x)$ for fixed smooth $H$ compactly supported on $1<x<2$. The limit
$$
       \varepsilon^{5/3}\ell(h)\ \longrightarrow\
          -\frac{d\,|d|^{-2/3}}{16}
                    \int_1^2 x^{-2/3}(4E_x+6)H''\,dx
$$
follows from (RI.6a). Indeed $[G,\partial^4(G h)]$ has principal terms $4\omega h^{(3)}+6\omega'h''$, and the remainder is $O(\varepsilon^{-1})$. The displayed limit is a nonzero multiple of $\int x^{-8/3} H$, since $E_x$ paired with $x^{-2/3}$ has multiplier $-1/3$. In particular one can choose a fixed bump on the interval with $\ell\ne0$.

Choose now $H$ with $\int x^{-8/3}H=0$ and $\int x^{-22/3}H\ne0$, possible by independence of the two powers. Subtract from $H$ a multiple tending to zero of another fixed bump on $(1,2)$ with nonzero $x^{-8/3}$ moment so that the scaled $h_\varepsilon$ obeys $\ell(h_\varepsilon)=0$ exactly. Solve for the corresponding kernel triple by the preceding formulas. Its rescaled entries satisfy, in every fixed smooth norm on $[1,2]$,
$$
 \begin{split}
        \varepsilon^2 v(\varepsilon x)&\longrightarrow V(x),
           & (E_x+1/3)V&=(4E_x+6)H''/8,\\
        \varepsilon^4 u(\varepsilon x)&\longrightarrow U(x),
           & U&=H^{(4)}/16-V''/4 .
 \end{split}                                                       \tag{RI.13}
$$
All functions extend by zero outside a compact subinterval. The first convergence follows by the first-order equation after multiplication by $\varepsilon^2$ and division by $d/2$, with the solution starting at zero on the left. The second uses the highest derivative terms of $D_{-2}$ and $P$. All denominators in this limit are bounded away from zero in scaled variables.

The bracket of (RI.9) evaluated on just this kernel direction has the following limit as $\varepsilon\to0$.
$$
 \varepsilon^6 [G,S(u,v,h_\varepsilon)](\varepsilon x)
     \ \longrightarrow\
     d\left\{\frac{1}{160}(E_x+5/6)U''
                    +\frac{1}{3840}(E_x+2)V^{(4)}\right\}.         \tag{RI.14a}
$$
To verify it take transposes in (RI.8). For $A_4u$ the principal bracket terms are
$$
              (4\omega u^{(3)}+6\omega' u'')/640
                           -\omega'u''/240 .
$$
For $A_6v$ they are
$$
              (6\omega v^{(5)}+15\omega' v^{(4)})/23040
                           -\omega'v^{(4)}/7680 .
$$
These use $[G,G'']=\omega'$ and the leading real multiples of $G$ in (RI.8). All remaining terms are $O(\varepsilon^{-5})$ including $C_*h_\varepsilon$, whose sixth derivative coefficient is parallel to $G$. This proves (RI.14a).

Pair with $x^{-4/3}$ on $(1,2)$, using angular brackets below to denote this integral. The multiplier of $E_x$ becomes $1/3$. Differentiate the first equation for $V$ four times, so that $E_x$ is replaced by $E_x+4$ in that pairing. This gives
$$
          \langle V^{(4)}\rangle=\tfrac58\langle H^{(6)}\rangle .
$$
The pairing of (RI.14a), divided by $d$, thus equals
$$
 \frac7{960}\left(\langle U''\rangle+\frac1{12}\langle V^{(4)}\rangle\right)
       =-\frac7{960\cdot24}\langle H^{(6)}\rangle\ne0,              \tag{RI.14}
$$
since integrating by parts six times gives a nonzero multiple of $\int x^{-22/3}H$. In (RI.11) on this compact support there is no endpoint subtraction. Multiplication by $\varepsilon^{19/3}$ makes its applied value converge to (RI.14) times $d|d|^{-4/3}$, so a fixed sufficiently small $\varepsilon$ gives the required nonzero reading.

Fix these bumps once in each interval. In later use reproject the second test onto $\ker\ell$ by subtracting its current reading times the first bump divided by the first bump's current reading. Recompute $u,v$ by the same formulas. The compact support stays in the interval and the nonzero readings persist by continuity in finite norms. Thus for arbitrary row-two data first choose $h$ by a linear combination of the first bumps to give the required readings, then solve for $v$ and for the remaining parallel component by $u$. For row six choose the coefficients of the reprojected kernel triples $w_0$ to eliminate all (RI.11) readings, solve (RI.10) with the nonzero multiplier of (RH.15) for $k_2$, and use $k_0$ for the remaining parallel component. The full prescription is real and linear in the two desired outputs.

This construction has the same estimates as (RP.14)–(RP.15) with fixed extra angular orders. For the finite readings use their $C^1$ bounds and the fixed bump supports and nonzero margins. For the local integrals the undifferentiated expression needs at most one extra derivative, and derivatives of positive order use no more than a fixed loss. Away from the zeros use integration of the first-order equations with fixed margins. All coefficient products, divisions and derivatives are controlled by angular interpolation and Taylor division as in RP4. The coefficients of (RI.7) use finitely many low wall jets and regular coefficients of the field through degree ten. The latter obey the same estimates as $G,C$ in (RP.4) by the finite extension of (RP.7). In particular, under (RH.22) the additional kernel triples are bounded at every fixed low order used in (RH.14) and at growing orders $j$ by $C_j N^{2j/3+d}$ for a fixed $d$. Increase $j_0,k_*$ once for these bounds independently of the terminal frequency. For the direct angular operator $T$ the estimate $\|T\mathbf h\|_2\le C_m\|\mathbf h\|_{C^6}$ holds, with the scalar magnitudes counted in the input norm. The kernel triples are part of the linear map itself. Only their real scalar coefficients are free trial inputs there.

## RI5. Applying the same weighted nonlinear selection

We state the changes to the estimates RH5–RH7 explicitly. All additions to the proof have finite differential order independent of the terminal frequency $m$.

At each current graph freeze the finitely many kernel triples of RI4 during the entire step, including the angular comparison trials and the actual minimization. At the next step recompute them on the new geometry. Treat their scalar parameters as separate inputs on the same closed amplitude ball, with truncation acting as identity on them. The angular functions in the unrestricted slots are still trigonometric polynomials in the trials. This is a compact finite-dimensional choice. The kernel triples need no Fourier truncation. In the estimates of (RH.16), their growth $C_j N^{2j/3+d}$ with $Z\ge N^{2/3}$ costs just a fixed extra angular excess. In the crude polynomial trial estimate, take $B_0$ large enough that $N^d(1+|\log s|)^{C_m}\le s^{-1}$. Thus $s^{-9}$ in the largest profile yields the stated $s^{-10}$ cost also for the scalar slots with $j$ angular derivatives and the usual additional factor $N^j$. The derivative estimate (RH.18) only needs the frequency restriction in the free polynomial slots. Its proof applies by the weighted high angular estimates and the low weak bound for the actual profiles. The angular right inverse has the same finite-loss estimates for its scalar outputs, with no Fourier tail in these slots.

* Use $\mathbf e_s$ instead of $\mathbf a_s$. The first line of (RH.16) gains only a fixed target term from the finite list. For a finite verification at an indicated derivative order only the target bounds through that order are needed. The chart pullbacks for derivatives are unchanged. The shape derivative and all higher shape derivatives of the target itself are zero.
* Increase $j_0,k_*$ once for the finite field and coefficient estimates of RI4. By (RI.6) and the ordinary profiles the cost in (RH.12) is now $C_{m,k}s^{-10-k}$. Thus in the proof of (RH.16) use $s^{-10-j_0}$ instead of $s^{-8-j_0}$ per direction. In (RH.17) the cost before absorbing the angular factor is at most $C_m s^{-1-2(10+j_0)}N^{d_m}$. Use $D_*=2j_0+36$ throughout and take the same sufficiently large list-dependent $B_0$. The unchanged-tube argument and the order of choosing the interpolating $K$ and then $B_0$ in RH5 give (RH.18) with these constants. For $T$ use the six-derivative bound of RI4, costing only a fixed extra angular order.
* In the minimization (RH.20) use the new scaled mismatch and the profiles including (RI.6). The crude trial bound (RH.21) becomes $C_{m,k}s^{-11-2k}\|\mathbf h\|_\infty$. Take $\Lambda>2k_*+j_0+36$ in place of the earlier choice. This preserves all fixed low tests, and (RH.22) follows with $s_i^{-10-j_0}N_i^{k+1}s_i^\Lambda$ in its proof. The angular corrections (RH.24) are unchanged after increasing $q_*$ for the fixed derivative orders in RI4. The Fourier tail bound for $T$ uses six derivatives. Enlarge $B_0$ to preserve $N^{q_*}\le s^{-1/8}$. The common linearization, arbitrarily many fixed angular corrections and true nonlinear minimization therefore give (RH.23) with the new $p_*=D_*+6$ and $L$ as in (RH.19).
* The new weighted errors still obey $\|\mathbf e_{s_{j+1}}\|_2\le\|\mathbf e_{s_j}\|_2$ on each **same** updated material. Hence the initial induction, improvement to every power and summability in RH6 apply, with exponent $L-p_*/2-11-2k$ in (RH.25). For the finite initial list use $L_0$ sufficiently large and take $m_0>2L_0+50$. For each later frequency $m$ all earlier target values are attained exactly at the reference geometry, so $e_0=s_0^m\|a_m-a_m^*\|_2$. This is below $s_0^{m/2}$ for all sufficiently small $s_0$, irrespective of any growth of the prescribed series. Use $L=m/2$ and $k_n=\lfloor(L-p_*/2-12)/2\rfloor$ in RH7. The same choice of arbitrarily small budgets for these increasing orders proves absolute convergence of all the actual motions, including across the limits of the finite lists. The fixed low chart restrictions can be maintained by the sum of these budgets.

This proves (RI.1) with the costs stated in RI1. The limits are actual smooth walls with flat changes at the seam, keeping the geometry and incident wave of RH7. The proof selects legal graphs by their true coefficients. The singular test functions and the linear substeps used for comparison in (RH.23) never alter the physical incoming data.

## RI6. Using the Taylor data selected by the true plane

Let $Z$ be the Dirichlet exterior total of the actual envelope, incident $e^{iz_{\rm phys}}$ and scattered part outgoing. Use the same conjugation $\widetilde Z=\sqrt{\rho/b}Z$. Suppose its complete edge expansion has no logarithms. The polynomial recurrence of Theorem E then gives a symmetric formal Taylor solution in the transverse variables, with smooth angular coefficients. Equivalently, at each degree the lower-order polynomial forcing admits a homogeneous polynomial particular solution and the remaining harmonic terms are integer-frequency homogeneous polynomials. The two side traces and the no-log assumption select a polynomial satisfying the boundary conditions. This is a statement about jets, with no convergence of the formal series required.

Use those polynomials on the reentrant side in the RH chart. The coefficients of the differential equation have the same formal expansions there. The formal traces on the two buried rays are zero, since their boundary graphs use the same transverse Taylor series as the positive continuations on the entire circle. The coefficients are symmetric under reflection. The resulting series therefore obeys the recurrence in the reentrant angle. Define $a_\mu^*$ from its free terms in the RH normalization, setting every noninteger entry to zero. The formal solution with these free entries is unique by the recurrence. Consequently (RI.1) makes the actual $\widetilde Y$ have no logarithms and exactly these Taylor polynomials through every degree. In particular on $\Sigma$,
$$
       \gamma_\Sigma Y=O(r^j),\qquad
                \partial_n Y-\partial_n Z=O(r^j)
                   \quad\text{for every fixed }j,                 \tag{RI.15}
$$
including every fixed finite number of derivatives after taking enough terms. Here $n$ points from the room to $E$ for both normal derivatives. Division by the common smooth conjugating factor is legitimate, and the trace of $Z$ is zero. More generally the full smooth jets of $Y$ in the shared exterior agree with those of $Z$. These smooth estimates are meant up to the edge on the indicated sectors and follow from the differentiated finite expansions to arbitrarily high weights, not from analytic extension through it.

The finite entrance test can be estimated directly by the actual pressure error. In the notation of (G1)–(G2) and (K2) take the fixed impedance $i\,\mathrm{Id}$ on the fixed face, $\tau=\sqrt\Phi$. On a ball containing the envelope,
$$
                    \|Y-Z\|_{L^2(E\cap B_R)}\le K_R\tau .           \tag{RI.16}
$$
Indeed by (K2) the trace of $Y$ on $\Sigma$ has norm bounded by $K\tau$. Since $Y$ is mirror even, the outgoing field $Y-U_A$ on $G_A$ has boundary data of this size on $M\Sigma$ and zero on $I$. It has finite local energy and solves the homogeneous exterior equation. The ordinary outgoing smooth-wall estimate from $L^2$ boundary values to local $L^2$ gives the corresponding volume bound. For a direct verification, test against the outgoing solution with compact volume source in $G_A$ and zero wall value. Its normal derivative is bounded in $L^2(\partial A)$ by local $H^2$ and the inverse. The sphere pairing vanishes and the boundary pairing is bounded by $K_R\tau$ times the source norm. Use duality and then (G2) for $U_A-Z$.

For each fixed list, fixed angular order $k$ and $\epsilon>0$ one obtains under sufficiently high finite bounds
$$
          \sum_{\mu\in\mathcal S_m}
                 \|a_\mu-a_\mu^*\|_{C^k}
                              \le K_{m,k,\epsilon}\tau^{1-\epsilon}.
                                                                    \tag{RI.17}
$$
To check this, take the shared annulus $t<r<2t$ on a closed angular subinterval strictly inside $\pi/2<\phi<\pi$. The scaled $L^2$ norm with measure $d(r/t)\,d\phi\,d\sigma$ of the conjugated difference is at most $K_R\tau/t$ by (RI.16). Expand through a fixed large nonexceptional weight $P>m$. By the finite power-log duality of RH8 applied with values in $L^2(d\phi\,d\sigma)$, each degree through $m$ costs at most
$$
              C_P(1+|\log t|)^{C_P}t^{-m}(\tau/t+t^P)
$$
for the list of coefficients in the angular variables. First take $t=\tau^\zeta$ with $\zeta>0$ sufficiently small and then $P$ sufficiently large. This yields any fixed small loss of exponent in these bounds. Interpolate with sufficiently high fixed angular estimates to retain them with a slightly larger loss at the finitely many differentiated orders needed. At each free frequency subtract the already determined lower forced contributions and project onto the corresponding sine on the chosen fixed angular subinterval, where its squared norm is positive. This finite triangular extraction proves (RI.17). The bounds concern the specified exterior and fixed low priors, with additional finite reference bounds for the estimate. In particular a nonzero leading pair with Morse direction for the true exterior gives (RH.2) at sufficiently small error if it has the required nonempty critical set. The quadratic exterior coefficient in the normalization of (HA.8) multiplies $uv$ and thus equals $-G$ at formal equality.

For any prescribed ordinary motion order $k\ge1$ and $\epsilon>0$ one may choose the finite initial parameters so the total motion in that order costs at most $K_{k,\epsilon}\tau^{1-\epsilon}$ whenever the indicated smallness and margin bounds hold. Indeed choose $L_0$ large enough that $(p_*/2+11+2k)/L_0$ is smaller than a chosen fraction of $\epsilon$, then choose $m_0$ and use (RI.17) through that fixed list with a smaller exponent loss. Let $e_*=\sum_{\mu\in\mathcal S_{m_0}}\|a_\mu-a_\mu^*\|_2$. For $e_*>0$ take $s_0=e_*^{1/L_0}$ in the first list, so the starting weighted error is at most $s_0^{L_0}$. The changed (RH.25) gives the claimed cost there. If $e_*=0$ skip it. The subsequent list costs can be made arbitrarily small in the indicated order as in RI5. If $\tau=0$ the physical equivalence already gives the match without changes. The actual recomputed $\tau$ after the restoration for small positive starting loss is at most $K'_{k,\epsilon}\tau^{1-\epsilon}$ by the fixed-envelope Robin pullback estimate in RP8.

Neither the finite entrance threshold for one specific constructed anchor nor an infinite physical decrease of $\Phi$ has been proved. The unresolved implication here is from (RI.15) on this same smooth geometry to **vanishing on the entire open face**. If $\gamma_\Sigma Y$ vanishes there, (K2) and the physical gluing proof give the legal mirror match. Flatness at the circle alone supplies no such identity in this argument. Status remains OPEN.


# Full reentrant jet agreement on finite resonant rooms for a single exterior experiment

## RA1. Assertion and dependencies

Use the real envelope and local comparison of FA2 in the circular one-room construction. Here $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$, the plane is exactly $e^{iz}$, $k=1$, and $E$ is the exterior of the envelope $O$. Fix the entire experiment $O,Z,g$ as there, with $Z$ the actual outgoing total on $E$ and $g=g_1+i g_2$ its conormal from $Q$ into $E$ on $\Sigma$. The fixed choice can include the CU cap selection of FA2. We use the following notation.

* The actual smooth obstacles are $A$ and $MA$. The room $Q$ on the negative side has faces $I,\Sigma$ as in U. The exterior of $A$ consists of $E,Q,\Sigma$ together, and that of the auxiliary intersection $D=A\cap MA$ consists of $E,Q,MQ,\Sigma,M\Sigma$ together. Write $U_A,Y$ for their actual totals for the same unit plane. Both $Y$ and $Z$ are $M$-even. All constructions will also be $J$-even.
* Use the charts and coefficients of RP2, RH1, RI1 from [flow-pole.md](flow-pole.md), [flow-hierarchy.md](flow-hierarchy.md), [flow-integer-v2.md](flow-integer-v2.md). Keep $\alpha=3\pi/2$ for the reentrant angle and write $\delta>0$ for the small mass scaling called $\alpha$ in (U.7). Thus $\sigma=b\theta$ is arclength, $B$ the signed wall graph, $a_\mu$ the free coefficients of $\sqrt{\rho/b}\,Y$ at $\mu\in\mathcal S=\{(2j+1)2/3:j\ge0\}$. The targets $a_\mu^*$ are taken from $\sqrt{\rho/b}\,Z$ as in RI6, with all nonintegral entries zero.
* Keep the fixed four-power impedance of the Robin theorem (formula (5) in the prompt) with the prescribed sufficiently small positive coefficient and $H\ge\mathrm{Id}/2$ on the fixed face. Use the actual two Robin solves and their loss $\Phi$. The proof also works for any fixed bounded symmetric impedance of that theorem with $H\ge c\,\mathrm{Id}$.

**Theorem RA.** There are finite smooth physical rooms, in a sequence with the same $O,Z,g$ and with the topology, positive symmetric-difference lower bound and complete spectral placement
$$
                 \lambda_1<1=\lambda_2=\lambda_3<\lambda_4
$$
of U, with uniform neighboring gaps and a real $J$-even frame $v_1,v_2$ for the doublet. On **each** member the physical fields satisfy
$$
         a_\mu(Y)=a_\mu^* \quad\text{on the circle for every }\mu\in\mathcal S,
           \qquad j^\infty_\Gamma (Y-Z)|_{E}=0.                    \tag{RA.1}
$$
In particular all derivatives at the whole rim of the Dirichlet trace of $Y$ on $\Sigma$ vanish and its conormal has exactly the jet of $g$. Both real phases are included with the correct incoming normalization. In addition, along the sequence,
$$
\begin{split}
 \|\partial_n(v_1+i v_2)-g\|_{L^2(\Sigma)}
   +\sqrt\Phi+\|\gamma_\Sigma Y\|_{L^2}
   +\|\gamma_\Sigma U_A\|_{L^2}&\longrightarrow0,\\
 \|Y-Z\|_{H^1(E\cap B_R)}+\|U_A-Z\|_{H^1(E\cap B_R)}
   +\|F_A-F_{MA}\|_{C^t(\mathbb S^2)}&\longrightarrow0
\end{split}                                                         \tag{RA.2}
$$
for fixed large $R$ and every fixed $t$. The zero-extended $\delta v_i$ converge in energy to the independent reservoir modes of U. The changes used to obtain (RA.1) from the approximating rooms below can be arbitrarily small in any prescribed finite collection of ordinary graph norms, with summable costs at every fixed order. The final room has positive passage sizes. No limiting room is used for (RA.1).

In the optional CU selection the spectral exclusion of FA2 still applies. Thus even the conjunction of the full actual jet identity (RA.1) with this complete spectral placement need not make the open-face trace vanish. In this assertion the exact jets concern the physical intersection field. We claim only the indicated pressure approximation for the doublet. The chamber jet construction of FA1 is separate.

The proof uses the fixed local pair of FA2, the finite passage construction U3–U6, the spectral control of U7 and the reentrant control RP2, RH2–RH7, RI2–RI6. We verify the uniformity needed for the first entrance test of RI on these particular degenerating geometries. Fixed-member bounds for the outgoing inverse in the full energy norm would not suffice. We also check the extra linear term from keeping the entire doublet exactly at one.

## RA2. Initial rooms and the actual residual

FA2 supplies a fixed smooth local chamber pair $w$ solving the equation near $\Gamma$, with both side values zero there, whose conormal agrees with $(g_1,g_2)$ to all orders. Its signed wall jets and the exterior have the fixed five-jet of RH1 and RI1 and the smooth log-free Taylor solution of RI6. In the normalization for the formal extension of $Z$ put $G_*=2a_2^*$. The leading term multiplying $uv$ is $-G_*$ by the orientation in RP2. The strict margins from U2 and FA2 give
$$
        \min |G_*|>0,\qquad [G_*,G_*']\ \text{has nonempty simple zeros}.
$$
Indeed a constant invertible real change of the pair multiplies the bracket by its determinant and a constant positive rescaling of the angle derivative changes only its scale. The simple-zero and nonvanishing tests in those constructions are preserved in physical units.

Use the fixed layer $S$ and reservoir $\Omega$ of FA2. Let $a\downarrow0$ inside the local comparison neighborhood. Use $V_a,K_a$ of U4, in the quadrant chart of RP2 with the angular origin appropriate to $Q$. One may take this same radius throughout by the choice of charts in U4. A quantity called $O(a^\infty)$ below is $O_L(a^L)$ for each fixed $L$ along the chosen sequence. On the first exposed strip $r\le2a$ take the target pair to be $\partial_n w$ and beyond $r\ge3a$ take it to be $(g_1,g_2)$, interpolating by a smooth cutoff in $r/a$. The discrepancy from the latter pair is $O(a^\infty)$ in every fixed smooth norm by flatness. Now use (U.7) for each fixed $a$, with errors $O(a^\infty)$, e.g. below $\exp(-1/a)$ in its two observations. Require $\delta\to0$, recovery of the two reservoir modes in energy, the neighboring gaps, the independent remote derivative and the volume and compact-interior properties of U6. This is a diagonal choice among finite approximations, using only the fixed target at each given $a$ and the freedom to increase each accuracy before proceeding to the next $a$.

On the initial room let $e_i$ be the orthonormal doublet and $v_i=e_i/\delta$. Put $p_i=\partial_n v_i$ on $\Sigma$. We have
$$
    \sum_i\|v_i\|_{H^1(V_{3a/4})}\le C,\qquad
          d_a=\|g-p_1-i p_2\|_{L^2(\Sigma)}=O(a^\infty).            \tag{RA.3}
$$
Indeed the two differences from $w$ solve the homogeneous equation with zero side values in $V_a$. The cutoff energy estimate followed by the local $H^2$ estimate in the right-angle charts bounds their $H^1(V_{3a/4})$ norms and $L^2$ conormals there by a fixed power of $a^{-1}$ times their $L^2(V_a)$ norms. One can apply the fixed local Dirichlet $H^2$ estimate to a cutoff supported in $V_{7a/8}$ with commutator controlled by the previous energy estimate, as in YP2 of [flow-ports.md](flow-ports.md). The remaining face is covered by $K_a$. This proves (RA.3) without a uniform bound on the normalized modes in the reservoir.

## RA3. A uniform inverse in the scale of the observed modes

Work for now on the initial rooms. Use three variational problems, each at one.

1. Use the Dirichlet exterior of $D$ on the $M$-even subspace, with the exact outgoing condition at a fixed sphere. Write its energy form as the room form plus one half of the exterior form on $E$ with its sphere term. Traces match at $\Sigma$ and on the reflected interface, and the buried traces are zero.
2. Use the Dirichlet exterior of $A$ with the same sphere condition. Its form is the room form plus the full exterior form on $E$. The exterior value on $M\Sigma$ is zero and the value on $\Sigma$ is the room trace.
3. Use the room problem with the impedance term of that theorem and zero buried value.

For the first two problems all sources for the inverse have zero incident part. Take the forms linear in the field and antilinear in the test. Write $H_E$ for the exterior part of a field on the truncation, omitted for problem 3. In the room decompose the field as
$$
                   u=z+\sum_i c_i v_i,\qquad z\perp e_i
                         \quad\text{in } L^2(Q).
$$
Give the field space the norm
$$
       \|u\|_{\mathcal X}
          =\|z\|_{H^1(Q)}+|c|+\|H_E\|_{H^1(E\cap B_R)} .            \tag{RA.4}
$$
It is equivalent on each finite room to the energy norm. It controls the room $H^1$ norm in $V_{3a/4}$ uniformly by (RA.3), controls $\delta$ times that norm globally, and controls the $L^2$ trace on $\Sigma$ by the fixed layer estimate for $z$. Conversely the ordinary energy norm controls (RA.4) uniformly, since $c_i=\delta\int_Q u\bar e_i$ and $\|e_i\|_{H^1}=\sqrt 2$. Both occurrences of a doublet vector in the room energy form give zero when paired together. When one is paired with $z$ only the trace term with $p_i$ remains, by Green's identity. The forms are therefore bounded uniformly in (RA.4).

For forces $\mathcal F$ supported away from a fixed neighborhood of the truncating sphere we claim
$$
                  \|u\|_{\mathcal X}
                         \le C\|\mathcal F\|_{\mathcal X'}          \tag{RA.5}
$$
for solutions of each problem. The inverse exists on each finite member by the usual outgoing uniqueness and Fredholm property, or by the Robin theorem. The support convention only avoids an irrelevant inhomogeneous sphere neighborhood in the proof.

Assume to the contrary that the left side is one and the right side tends to zero along a subsequence. Let $f$ be the room trace on $\Sigma$, equal to the trace of $z$. Testing against each $v_i$, extended by zero to $E$ and with the mirror copy if applicable, gives
$$
                            \int_\Sigma f p_i=o(1).
$$
The two mixed terms in the room energy tested against $u$ thus tend to zero. In problems 1 and 2 the imaginary part of the energy identity forces the outgoing far field to tend to zero by the sphere flux, with the same positive factor $1/2$ or $1$ as for the exterior form. In problem 3 it forces $f\to0$ in $L^2(\Sigma)$ by the lower bound on the impedance.

For problems 1 and 2 take a weak limit in the fixed exterior energy space, with strong volume and trace $L^2$ convergence by compactness. Testing inside the exterior gives the homogeneous equation and the outgoing sphere condition in the limit. In fact the solutions are homogeneous near the sphere and extend outward by the outgoing condition. The exterior continuation is continuous from the sphere trace to local energy on fixed outer annuli by the spherical inverse. Thus the far field of the limit vanishes and Rellich and continuation give zero throughout $E$. The sphere values and derivatives converge strongly there by interior estimates on the extended annuli. In particular $f\to0$ also in these problems.

Extend $z$ by zero across the buried boundary into the fixed negative half housing. This is bounded in $H^1$ since that trace is zero and the layer reaches the exposed face. Its plane trace is zero, and its remaining outer trace tends to zero in $L^2$. As in U11 a subsequential weak limit with strong volume $L^2$ convergence is supported on $\bar S\cup\bar\Omega$ by the volume convergence and has restrictions in $H^1_0(S),H^1_0(\Omega)$ by zero extension across the housing boundary. Compact interior tests in these two sets give the homogeneous Helmholtz equation for that limit. Indeed they have bounded $\mathcal X$ norm, and the subtracted modes are homogeneous. The first Dirichlet level of $S$ exceeds three and orthogonality to the entire reservoir doublet passes to the limit by convergence of $e_i$. Hence the limit is zero. Taking real parts in the energy identity now gives vanishing of the gradient norms of $z$ and $H_E$ as well, since the mixed terms, volume masses, sphere terms and impedance work in the corresponding problems all tend to zero.

Finally take two fixed smooth trace tests compactly inside the open face with independent pairings with $g_1,g_2$. Such tests exist by pure-wave independence, or by the leading near-rim directions and (RA.3). Lift them in the unchanged layer and in $E$ as appropriate, with bounded energy. Testing gives $\sum_i c_i p_i\to0$ on these two tests since the other terms vanish. Their matrix tends to an invertible one by (RA.3), so $c\to0$. This contradicts normalization and proves (RA.5). The argument uses a scaled coordinate for **each** resonant state. It makes no assumption of bounded global normalized mass.

In problems 1 and 2 take as initial comparison the field given by $Z$ on $E$ and $v_1+i v_2$ on $Q$, also reflected on $MQ$ for problem 1. For problem 3 take $v_i$ for real load $g_i$. Each comparison has residual bounded by $C d_a$ in $\mathcal X'$, with only the real interface mismatch in problem 3 and the complex mismatch in problems 1 and 2. This follows by integration by parts with $n$ from $Q$ into $E$ and the zero traces of the comparisons. The comparison norms in $\mathcal X$ are bounded uniformly. Thus the actual solutions differ from these comparisons by $O(d_a)$ in (RA.4).

## RA4. The retuned chart and the weighted outgoing bound on it

Use a real $J$-even buried graph change $\xi$ at $0<r<a/16$, flat at $r=0$, with its reflected copy. Use the pullback of RP2 in wedge variables, adding $\xi(-V,\sigma)$ to $u$ and $\xi(-X,\sigma)$ to $v$ on the respective negative signs, multiplied by a cutoff equal to one for $r<a/8$ and zero for $r>a/4$. This map is identity in $E$ and on the exposed faces. It respects each sector and gives the same coordinates as RP2 on the changed short tube. Its $C^1$ change is bounded by $C\|\xi\|_{C^1}$ since the cutoff derivative is multiplied by a function vanishing at zero. Its higher derivative bounds at each fixed order cost at most fixed powers of $a^{-1}$ times ordinary graph norms. Use disjoint fixed remote controls in the buried reservoir as in U7. Let $\lambda(\xi)\in\mathbb R^3$ be the vector of these motions restoring the whole doublet. Then, writing $v_i(\xi)$ for the continued frame of fixed interior moments divided by $\delta$, we have in the pulled coordinates
$$
\begin{split}
          |\lambda(\xi)| &\le C\delta^2\|\xi\|_{C^1},\\
          \|v_i(\xi)-v_i(0)\|_{H^1(Q)}
                         &\le C\|\xi\|_{C^1}.                       \tag{RA.6}
\end{split}
$$
These estimates hold on a small fixed $C^1$ ball and for the corresponding multilinear derivatives with fixed-order constants, preserving the factor $\delta^2$ in the first line.

For clarity, apply the U7 bordered problem with fixed interior moments on $\Omega$. The neighboring spectral gaps and the nonsingular moment matrix give the uniform bordered inverse. The form change with $\lambda$ fixed at zero is supported where each initial column before division by $\delta$ has energy $O(\delta)$ by (RA.3). It costs $O(\delta\|\xi\|_{C^1})$ in global energy of the columns. The symmetric matrix in (F.8) therefore changes by $O(\delta^2\|\xi\|_{C^1})$ by integration of its derivative. Its three-control derivative is uniformly invertible. Small form perturbations in the disjoint charts have bounded derivatives by the energy inverse and geometric series, so the contraction in the three remote variables gives the first line. Their change costs $O(|\lambda|/\delta)$ in global energy after division, proving the second line. The same estimates hold in a small complex ball by matrix inversion and the same contraction, giving the derivative bounds on a smaller ball. In particular the entire retuning map is controlled in the high angular estimates below by the $C^1$ norm of its arguments, even when the chart varies with $a$. All other spectral gaps required in U7 stay open. The two modes remain even by the choice of moments and symmetry.

Measure the field in the fixed initial (RA.4) norm after pullback. A central form perturbation of each problem in RA3 has operator norm $O(\|\xi\|_{C^1})$ from $\mathcal X$ to $\mathcal X'$ by the local bound there. The remote form perturbation has norm $O(\delta^{-2}|\lambda|)$ using two global energies. Therefore (RA.5) persists by a geometric series, uniformly in the retuned chart, with all new form sources still supported away from the truncating sphere. Equivalently, apply (RA.5) on the initial domain with the change of form moved to the right, and absorb its norm on the left. For a **remote derivative alone** with parameter vector $\lambda'$ this gives, for the zero-incident change of a bounded field in (RA.4),
$$
                     C\delta^{-2}|\lambda'|                       \tag{RA.7}
$$
as a bound in the same norm. For the true solutions use the initial comparisons of RA3. Their pulled residuals are now $O(d_a+\|\xi\|_{C^1})$. Consequently (RA.2), apart from the first pressure term, holds with that bound on its left hand sides. This uses the fixed trace estimates, the bounded $H$ and the sphere representation in the common exterior for all angular far-field derivatives.

For the normalized doublet conormal the extra error is bounded by $C a^{-C_0}\|\xi\|_{C^2}$ if this is sufficiently small, with fixed constants independent of the passages. In detail, the frame difference has zero Dirichlet values in the pulled layer and global energy as in (RA.6). On the changed part of the layer the initial normalized field has $H^2$ norm at most a fixed power of $a^{-1}$ by (RA.3) and a cutoff estimate. The local right side for the difference in the changed equation is the divergence form perturbation applied to that initial field, of $L^2$ norm bounded by a fixed power of $a^{-1}$ times $\|\xi\|_{C^2}$. Use a cutoff of the difference equal to one near the whole exposed face in the fixed layer, supported away from the reservoir and the inner face except on $I$ near the seam. Its commutator is bounded by the difference energy. The fixed-layer $H^2$ estimate for this cutoff persists by absorption of the small $C^1$ coefficient change from the $C^2$ chart change. More explicitly the cutoff can be chosen zero near all other layer edges so that only the smooth and right-angle charts just used enter the estimate. The trace theorem bounds the conormal of the difference, and the additional transformed matrix on the initial field costs the same bound. This proves the asserted estimate including the change of conormal. The initial normalized size off this collar in the reservoir never enters it.

We record the dependence of the local expansions on this chart. In all estimates below a factor called polynomial in $a^{-1}$ means $C a^{-d}$ at each indicated finite collection of orders, with $d,C$ independent of the small mass $\delta$ and the passage geometry. The constants can change with the orders.

* Angular energy estimates for $Y$ follow exactly by the pulled flow of RP2 with its angular generator equal to $\partial_\sigma$ for $r<a/3$ and zero for $r>a/2$ in the reference chart. All differentiated forms are supported where (RA.4) controls the local energy, with at most polynomial factors in $a^{-1}$ from cutoff derivatives. The field in (RA.4) itself is bounded. The proof also applies to the regular outgoing corrections of RH3, for their local source with zero incoming data. In particular for $R_s=s^{2/3}/4<a/16$ the local dual energy cost of their cutoff forcing is at most $C_m R_s^{-\mu}\|\psi\|_{C^{d_m}}$ by side Poincaré and the local bound in (RA.4). Thus (RH.7) holds with polynomial constants, as does its remainder. Lower-branch normalizations use the same finite jets. For the room modes use the local homogeneous Dirichlet equation and (RA.3), (RA.6), or differentiate the bordered form after the same cutoff angular flow. In this last proof each differentiated source uses only the bounded local energy of the divided frame and previously bounded lower derivatives there. The interior moments do not change under the flow. The bordered inverse bounds the resulting derivatives without an inverse mass factor.
* The cylinder estimates of RP2 on the shorter initial tube have the same polynomial dependence. One can first put $r=a t$ and use fixed smaller $t$ intervals. The transverse energy is scale independent, side Poincaré bounds the zero-order cylinder norm, the extra longitudinal terms acquire $a^2$, and the coefficients have the same bounded Taylor expansions in $t$ with the indicated chart bounds. Returning to $r$ through a fixed weight costs only powers of $a^{-1}$ and logarithms. The fixed-length stripped expansions in $r/R_s$ for (RH.7) or $r/s$ for (RH.16) continue to have the scale factors given there. This argument applies also to derivatives in the angular variables, using the preceding energy estimates. When differentiating in $\xi$, (RA.5)–(RA.7) give the same estimates as RP2 for one and two variations with the prescribed graph norms. The form equations then have terms supported in both parts of the chart. Angular differentiation by the local flow hits no remote coefficients, and every parameter derivative of the retuning uses the factor $\delta^2$ to cancel the cost of (RA.7). Products involving a remote form and a field variation obey the same bound by (RA.4). These estimates preserve the angular interpolation of RP2, since at each fixed order the extra cutoff constants are independent of the angular frequency bound. In particular for growing angular order there is still a fixed additive loss in the growth exponent in (RH.16), with order-dependent polynomial constants.

## RA5. Why remote spectral retuning leaves the reentrant pivots intact

Take a step as in RH3–RH6, RI3–RI5 on the retuned chart, with profile scale $s$ and unchanged tube of radius $R_s=s^{2/3}/4$. A direct variation $h=\mathcal H_s\mathbf h$ without retuning has exactly the derivative computed by (RH.5), (RH.9), (RI.6). Here and below the profiles use the enlargement described momentarily. This direct variation is allowed inside the field derivative whether or not the doublet levels move. The extra term on the retuned manifold is the remote field derivative due to $\lambda'(\xi)[h]$. A mere estimate by $\delta^2\|h\|_{C^1}$ would be too large. We now show the cancellation for this term.

At the exact doublet, the derivative of its symmetric level matrix in the direct direction is, up to sign and a uniformly bounded change of basis, the matrix with entries
$$
     \delta^2\int h(r,\sigma)\,q_i(r,\sigma) q_j(r,\sigma)
                                                      \,dr\,d\sigma ,
    \qquad q_i=\partial_N\big(\sqrt{\rho/b}\,v_i(\xi)\big)|_I .     \tag{RA.8}
$$
Indeed the bordered columns are combinations of the exact eigenfunctions since the restored matrix is zero. The moment matrix and its inverse stay bounded. Differentiating the Dirichlet form as in (F.8) gives the boundary product with normal speed, by integration by parts on the supported smooth wall patch. The graph slope factors of the speed and area cancel, and the remaining area factor $\rho/b$ is precisely the product of the two conjugations. The sign of $N$ does not matter for this product. Multiplication by the inverse remote matrix derivative gives the same bound for the parameter derivative. The inverse remains bounded in the retuned chart.

In the right-angle quadrant the two functions in (RA.8) come from actual regular homogeneous solutions with zero sides. Their product on the ray has only integer powers with possible logs, starting at $r^2$. It has **no logs at $r^2$ or $r^4$**. To see this directly, the free chamber degrees are $2,4,6,\ldots$. At degree two the leading polynomial is a multiple of $uv$. There is no shift one. At degree four a particular solution of the constant potential and angular forcing is a multiple of $(u^2+v^2)uv$, with zero straight side traces. The two side errors from displacement of the leading term are equal multiples of $B_3 r^4$, and a multiple of $\Re(u+iv)^4$ cancels both. This uses exactly the same signed cubic coefficient on the two rays. Any remaining free term of degree four is ordinary. Passing to the flattened chart and differentiating the normal now proves the claim. For any fixed power, the finite expansion with bounded remainders follows by the same cylinder proof in the right-angle quadrant, using RA4. In particular retain all product powers through degree 17, with remainder $O(a^{-d}s^{17+1/2})$ on the working annulus. For this estimate take a sufficiently high fixed low bound on the chart, increasing the orders in RI5 once independently of the terminal list. It is enough to take the union of all possible finite log orders at these powers, omitting logs known to be absent.

Include these product pairs in the radial Gram list of RH4 and RI3. None is selected by a profile. Indeed among the selected ordinary powers, only $4/3$ is strictly positive. The selected positive powers with log order one are $16/3,8/3,4/3,2$. Only the last is integral and it has just been excluded for the product. The same cancellation holds for all profiles in (RI.6), with the scalar inputs of RI4 counted in the norm. The enlarged finite Gram inversion costs the same powers of $s$ as before, with possibly larger log polynomials. Thus
$$
   |\lambda'(\xi)[\mathcal H_s\mathbf h]|
         \le C_m\delta^2 a^{-d_m}s^{8}\|\mathbf h\|_\infty .       \tag{RA.9}
$$
Here the radial measure contributes $s$, the maximum cost of the profiles is $C_m s^{-10}$ after absorbing their logarithms, and the remainder has power $17+1/2$.

By (RA.7) the remote contribution to the field derivative has norm at most $C_m a^{-d_m}s^8\|\mathbf h\|_\infty$ in (RA.4). It is homogeneous near the rim, and the same estimate with order-dependent polynomial constants holds for the finitely many angular derivatives needed in the extraction of the list. Indeed the forcing is entirely remote and the differentiated cutoff-flow equations use that bound and the chart bounds of RA4. At growing angular orders on the finite iteration include the angular growth factors of (RH.22) in that estimate. Extract on the unchanged $r<s/2$ tube, or equivalently set $r=s t$ there and apply the strip argument of RH5. At fixed list and $L^2$ output this costs $C_m a^{-d_m}s^{-1}N^{d_m}$ including all log-polynomial changes of scale, where $N=s^{-1/B_0}$ is the angular cutoff of RH5. The weight $s^\mu$ is used on **each** output. Increase $B_0$ for this list to make $N^{d_m}\le s^{-1}$. The extra derivative is then bounded even in the strong $L^2$ norm by
$$
                          C_m a^{-d_m}s^6\|\mathbf h\|_\infty .
$$
For the weak estimate one may use this bound directly at all the current states satisfying (RH.22). Thus (RH.14) holds on the retuned charts, with the identical main operator and polynomial constants. For (RH.16)–(RH.17) use the ordinary chart estimates of RA4 without any moment gain, including the two-derivative bound on $\lambda$. The power $D_*=2j_0+36$ of RI5 still works after increasing $j_0$ for the fixed low expansions. This proves the required estimates also for the true nonlinear trial changes, whose spectral corrections are recomputed from the full matrix at each trial.

The free field data and the target are $J$-even. The diagonal main operator is equivariant for $\sigma\mapsto-\sigma$ by its formulas, or by the same reflection in the differential and resolved coefficients. For an even target use the average of the real angular right inverse in RH4 and RI4 with its reflected output. The average solves the same equation and has the same estimates. For the finite scalar slots of RI4 choose the two bumps on each pair of reflected intervals by reflection, or include both the original and reflected kernel triples. Reflection preserves (RI.6c) and its kernel. Averaging therefore stays in a fixed finite-dimensional scalar span. Use even Fourier cutoffs on the other inputs and minimize with these symmetry constraints throughout. There is no lost interval condition at an endpoint fixed by reflection.

## RA6. The entrance threshold is reached and all jets are realized

We first verify at the initial rooms that, for every fixed $m,k$,
$$
            \max_{\mu\in\mathcal S_m}
                  \|a_\mu-a_\mu^*\|_{C^k}=O(a^\infty).            \tag{RA.10}
$$
By RA3 the discrepancy $Y-Z$ has $L^2$ norm on the common truncated exterior bounded by $C d_a$. For fixed nonexceptional weight $P>m+1$ the two complete finite expansions have polynomial constants there by RA4 and the fixed smooth exterior. Use the annulus argument of RI6 on a shared closed subsector strictly inside $\pi/2<\phi<\pi$, at radius $t<a/16$. The $L^2(d\phi\,d\sigma)$ coefficient bounds for the differences through weight $m$ cost at most
$$
         C_P a^{-d_P}(1+|\log t|)^{d_P}t^{-m}(d_a/t+t^P).
$$
This follows by the finite power-log duals on $1<r/t<2$ with lower degrees included. The difference of the integer jets is measured against the formal polynomial continuation of $Z$, which uses precisely the same signed wall jets on this sector. For any specified power of $a$ first set $t=a^T$ with fixed $T$ large enough for the last term, then use (RA.3) at the required power. Interpolation with higher angular estimates, again at most polynomial in $a^{-1}$, gives any fixed derivative bounds with the same freedom in the power. Subtract the known forced lower terms successively and project the remaining sine coefficient on that subinterval as in RI6. This proves (RA.10).

It follows that the tests in (RH.2) hold with uniform margins on the initial rooms. The finitely many bump tests of RI4 can be chosen once, at the limiting coefficients determined by $Z$. Indeed their proof uses only the limiting finite formal jets, nonvanishing and the simple zeros, and the leading calculations (RI.12)–(RI.14). Every selected bump has support in the interior of its interval and its reading converges by (RA.10). Thus these tests, with the simple-zero neighborhoods, remain strict for all large initial indices. They remain strict also if the subsequent total motion is sufficiently small in a fixed high finite norm, with required smallness at worst a fixed power of $a$ by the fixed-order shape estimates in RA4.

Here is the choice of the initial iteration scales. Prescribe the desired ordinary motion order $k$, first taking it at least as large as the low orders of RA4–RA5 and RI5. Choose the low parameters of RI5 and (RH.19), in particular $L_0$ so large that $L_0-p_*/2-11-2k>0$, then $m_0>2L_0+50$. Apply the initial induction of RH6 for this list with the changes of RI5 and RA5. For this induction fix one $P'>2L_0+4$ in (RH.23). All required numerical estimates in that proof have polynomial constants in $a^{-1}$. We give the details governing this assertion.

1. The formal coefficients and the fixed radial Gram inverses use the initial common chart, independent of $a$ near the rim. The fields and the local inverse corrections through the required finite orders have the polynomial bounds of RA4. The tests and lower denominators in the angular inverse have uniform margins. The ordinary graph estimates are those of (RH.21)–(RH.22) with the two extra powers of RI5, since the moving reservoir vectors are estimated separately by (RA.6).
2. The interpolation in (RH.18), the Fourier tail estimates of (RH.24) and the finitely many linear corrections for this $P'$ involve finitely many products, sums, powers and fixed finite linear operators with the preceding bounds. Constants stay polynomial. The correction exponents are fixed in advance. In passing to the small contraction factor $s^{1/4}$ there is positive slack since the strong error uses $s^{1/2}$ and the low-frequency cost uses at most $s^{-1/8}$. The retuned contribution is covered by RA5. The nonlinear Taylor error has the same fixed power budget as in RI5, by RA4. Thus the requirements to absorb constants in the initial proof are finitely many inequalities of the type $C a^{-d}s^\epsilon\le c$ with $\epsilon>0$. This includes fitting the unchanged tube well inside the designated chart and preserving the finite margins. In the last induction inequality the slack is $2L_0-p_*-3L_0/2>0$.
3. Take $s_0=a^T$, $N_0=s_0^{-1/B_0}$, with $T$ fixed sufficiently large for these finitely many requirements. The induction and (RH.25), with exponent $L_0-p_*/2-11-2k$, allow the cost in $C^k$ to be below any prescribed fixed power of $a$ by increasing $T$ once more. At this fixed choice the initial mismatch is at most $s_0^{L_0}$ for all sufficiently small $a$ by (RA.10). The increasing scales $N_{j+1}=N_j^{3/2}$ preserve the absorption requirements. This uses no estimate on how small $\delta$ has become compared with $a$.

For clarity the minimization at each step is the actual nonlinear minimization (RH.20) with the weighted mismatches of RI3 and the full retuning. It uses compact finite-dimensional even controls. Its value satisfies the initial (RH.23) as just proved, and for each higher fixed $P'$ the same inequality eventually on the same run by the finite-order estimates for that member. RH6 therefore gives rapid decay in $s_j$ and absolute summability in every fixed ordinary graph norm. The remote controls have summable increments by (RA.6), and their charts are fixed and smooth. The entire initial list is restored exactly by the unweighted coefficient convergence of RH6.

Now hold this finite member fixed. For every further frequency use the new actual smooth chart as reference for that list. The old entries agree exactly so the first weighted error for the enlarged list is $s_0^m\|a_m-a_m^*\|_2$, below $s_0^{m/2}$ for sufficiently small $s_0$. Constants for the smooth reference may by now depend on the member and the list. The retuned manifold remains in the same small ball, its center for evaluating $\lambda$ still the original room. The derivative estimates and the vanishing moments of RA5 apply since all changes are flat at the rim and the short tube for each step is unchanged relative to the current list reference. Thus RI5 and RH7 apply with $L=m/2$, preserving the low margins and with arbitrarily small summable budgets through the increasing orders $\lfloor(L-p_*/2-12)/2\rfloor$. We may take $m_0$ sufficiently large to cover $k$ already in the first such budget. The limit is smooth, has the same signed wall jets and satisfies the exact full list (RA.1). The second assertion of that formula and the conormal statement follow by RI6. These are actual differentiated asymptotic expansions to every order.

Finally choose the initial motion budget smaller than $a^{C_0+2}$ in RA4, or any higher fixed power requested. Then (RA.2) follows from RA3–RA4. Geometry is preserved by the supported small diffeomorphisms on the fixed collars and remote controls, and the scaled energy limit follows from (RA.6). This proves Theorem RA. One can make the budget tend to zero in every fixed ordinary norm along a diagonal sequence by prescribing increasing $k$ before each choice of sufficiently small $a$.

The proof gives neither a uniform inverse for a limiting physical room nor equality of $Y$ and $Z$ on an open set. The remaining condition for a mirror match in this formulation is $\gamma_\Sigma Y=0$ on the whole open face, by K2 of [flow-core.md](flow-core.md). In the cap-excluded selection even the exact jet and small-loss properties here leave this trace nonzero on every member. Status of the general matching question remains OPEN.


# The entire exposed pressure can be kept away from zero off the circle

## PR1. Selection in U2 and FA2

Use the radius-twelve ends in U2, not the optional large-index modification. In the resulting FA2 experiment, before starting RA, we may require
$$
              |q(P)|\ge c\,d(P),\qquad
           d(P)=\min(1,\mathrm{dist}(P,\Gamma)),\quad P\in\bar\Sigma ,
                                                               \tag{PR.1}
$$
with some fixed $c>0$. The distance may equivalently be a smooth positive defining coordinate on the face, equal to arclength near the circle, continued to be positive away from it. The incident field is $e^{iz}$ throughout. The assertion concerns the genuine complex pressure, not the sign of a projection on the whole wall.

We first prove two properties of the isolated ball of radius $B=12$ centered on the $x$ axis. Its normal pressure never vanishes, and the real part of its total on either outward equatorial ray along the axis is strictly positive at all distances $r>B$ from its center, with strictly positive right derivative at the initial point. The integer verifications below are included in full at the end. The pressure subdivision adapts the radius-eight calculation in the FIX archive. The radius and the ray tests here have their own estimates.

## PR2. The sphere and the full infinite ray

Use polar cosine $\mu$ relative to the incident direction, the Legendre polynomials $P_n(1)=1$, and spherical Hankel functions $H_n=j_n+i y_n$ of the first kind. By spherical projection, the incident coefficients are $(2n+1)i^n j_n(r)$, and one subtracts $(2n+1)i^n j_n(B)H_n(r)/H_n(B)$ in each mode. This follows directly by projection of the incident exponential (or integrating the Rodrigues formula by parts), solving the radial ODE with outgoing condition and imposing the boundary value. Put $z_n(r)=r e^{-ir}H_n(r)$ and use $z_n=z_n(B)$ when the radius is omitted. The ODE with the normalization of the outgoing solution gives
$$
 z_n(r)=(-i)^{n+1}\sum_{m=0}^n i^m
   \frac{(n+m)!}{2^m m!(n-m)!r^m},\quad
 z_0=-i,\quad z_1=-1-i/B,\quad z_{n+1}=(2n+1)z_n/B-z_{n-1}.
$$
See SP2, where the constant phase is suppressed. The Wronskian $j_n H_n'-j_n'H_n=i/r^2$ follows at infinity and from the ODE. Differentiating the individual projections of the smooth solution gives its pressure
$$
             -i e^{-iB}\sum_{n\ge0} c_n P_n(\mu),\qquad
                  c_n=(2n+1)i^n/(Bz_n).
$$
At $N=48$ the exact inequalities in the code give $|z_N|>3|z_{N-1}|$ and $|c_N|<10^{-16}$. The recurrence preserves this growth and the ratio for the coefficients is less than $1/2$ thereafter. Since $|P_n|\le1$ by the addition theorem the omitted tail is below $10^{-16}$, also justifying identification from the projections. On $x=(1+\mu)/2$ the degree-$N$ Bernstein coefficients of $P_n(2x-1)$ are the numbers returned by elevation in the code. This follows from Rodrigues in the form
$\sum_p (-1)^{n-p}\binom np^2 x^p(1-x)^{n-p}$, multiplying by $(x+1-x)^{N-n}$. The midpoint averages in split are the two Bernstein lists on the half intervals by binomial expansion. All 24 leaves through depth seven have a real or imaginary component strictly beyond $1/256$ in one sign, by nonnegativity and partition of unity. This proves the first property.

For the second property the true total at $\mu=0$ equals
$$
  1+e^{ir}\sum_{n\ge0} b_n z_n(r)/r,\qquad
  b_n=-\tfrac12(2n+1)i^nP_n(0)\,(1+e^{-2iB}\bar z_n/z_n).
                                                               \tag{PR.2}
$$
The modulus of a scattered term for $r\ge B$ is bounded by
$ (B/r)(2n+1)|P_n(0)j_n(B)|$ by SP2. The same bound times $1+(n+1)/B$ works for the derivative by SP3, and times $1+n(n+1)/B^2+2(1+(n+1)/B)/B$ for the second derivative by the radial equation. The bounds for the tail, including both derivatives, sum to less than $10^{-20}$ by $|j_n(B)|\le B^n/(2n+1)!!$ (Rodrigues followed by absolute values), using the common larger factor $(2+(n+1)/B)^2$. For $n\ge49$ the ratio of successive majorants is
$$
       \frac{B}{2n+1}
       \left(1+\frac1{2B+n+1}\right)^2<1/2 .
$$
The finite absolute sum without derivative factors is bounded by $6B/r$ by Cauchy–Schwarz, since $\sum (2n+1)j_n(B)^2=1$ by Parseval and the truncated $\sum(2n+1)P_n(0)^2<36$ by the code. This settles $r\ge128$. For the finite sum the derivative and second derivative therefore have upper bounds $32$ and $116$ respectively.

Here are details of the rational sample evaluation, to avoid reliance on floating point or unstated cancellation. $D=10^{90}$, $L=8192$. The exponential divided into its two components is evaluated at $-2B$ and $1/L$ by the Taylor polynomial through 640 and scaled by $D$ with truncation. The normalized complex error is $<3/D$ by the Taylor integral bound in the code. A complex product in times incurs less than $2/D$ additional error after normalization. Thus for $j\le128 L$ binary powering gives error $<10^8/D$ in expi$(j)$ at $r=j/L$. Indeed the expanded binary tree has $j$ factors and at most $2j$ product roundings, and the error plus one is bounded by $(1+3/D)^{3j}$ for $j>0$.

The two columns v give the complex coefficients of the truncated scattered polynomial in $1/r$ before multiplication by $e^{ir}$, with the $1/r$ included. The integer recursion for its factorial factors is exact by the displayed formula for $z_n(r)$ (the coefficients are binomial coefficients times odd double factorials). The error from replacing $e^{-2iB}$ is bounded in the weighted absolute coefficient sum at $B$ by $3(N+1)^2\,10^{40}/D$, using the tested absolute sum for each polynomial. Truncating coefficients toward zero adds at most $2(N+2)/D$. The derivative polynomial is $i$ times that polynomial plus its ordinary radial derivative, so the same bound times $1+(N+1)/B$ suffices. The stored scaled polynomial divided by $D$ has weighted absolute coefficient sum below $10^{42}$, hence for the derivative below $6\cdot10^{42}$. In evaluation the reverse iteration multiplies by $1/r\le1/12$, with normalized error below $2/D$ per step, and the final product uses the exponential just bounded. The real sample errors, even with the infinite tails, are below $10^{-12}$. The check positive compares each central value reduced by this much against the Lipschitz bound times the half-width. Its derivative bound for the gradient test is $6(1+\lfloor N(N+1)/B^2\rfloor+2)+2=116$. It covers $[12,12+1/4]$ with 64 intervals of strict positivity of the derivative, and $[12+1/4,128]$ with 2885 intervals of strict positivity of the real total. The value at $B$ is exactly zero by the boundary condition. This finishes the ray test.

## PR3. Passage through the thin parts

Take the two sphere centers at $\pm R$ as in U2. With the two balls alone the conclusions persist, on the facing axis segment for the real part and on both spherical walls for the pressure, once $R$ is large. Indeed on the half segment nearer one ball the second ball contributes $O(1/R)$, and the scattered field of the nearer ball changes by $O(1/R)$ including first derivatives, by the convergent interaction estimate of U2 and smooth boundary estimates. The real derivative sign near the facing pole is strict, and away from that endpoint the isolated axial lower bound is uniform by PR2 and the limit at infinity. The same argument in the fixed ball charts controls both entire sphere pressures.

Fix this $R$. Enclose the open axis segment in one thin cylinder of radius $\kappa$ about the axis from one center to the other, ending **inside** the balls. Choose $\kappa$ small enough that the first Dirichlet eigenvalue of the cross-sectional disk exceeds one. The two-ball field has positive real part on the lateral boundary outside the balls up to the two contact circles, with strict normal derivative on the adjacent facing pole caps. This follows near the poles by the derivative sign, and elsewhere by compactness. The contacts themselves have zero value.

Now take the U2 central part small, the tubes sufficiently thin and carry out the U2 smooth graph operations. All new central surfaces lie inside the cylinder, and the sphere portions near and outside the contact circles do not change. The total field remains arbitrarily close to the two-ball solution in $C^1$ near the artificial lateral boundary up to these sphere portions, and on all remaining outside ball patches. Here one takes $b$ small then the tube size sufficiently small. For clarity, convergence in these distant charts uses only the O4 vanishing-capacity argument. The added portions lie within shrinking neighborhoods of the point and axis segments. Logarithmic cutoffs about a segment have energy tending to zero, by integration of the inverse radius squared against cylindrical volume, dividing by the squared logarithm of the radii ratio, and capping by spherical cutoffs at the ends. A point has vanishing capacity by ordinary radial cutoffs. The truncated exterior forms with exact sphere term thus have a uniform inverse for zero inner trace by zero extension and compactness. A normalized null sequence would converge weakly to a homogeneous solution outside the two balls, using test functions avoiding these sets, dense by the cutoffs. The traces on the balls vanish in the limit, since on every patch away from the poles they vanish eventually. Uniqueness, compact volume convergence and the sphere sign in the form give strong convergence to zero, a contradiction. The same limit argument applied to the fixed total-wave sphere datum gives convergence to the two-ball field. Local estimates on the unchanged charts give the asserted smooth convergence. This also applies to the low and high controls of U2 inside the shrinking central part.

Consequently the total has positive real part on that artificial side in the fluid, including arbitrarily near each contact circle by the preserved derivative. Within the cylinder the negative part of the real total is a zero-trace test. Its zero extension and the transverse Poincaré inequality force it to vanish. The central fluid portion is connected to the artificial side in each component, since the entire exterior is connected and the end disks are in the balls. Interior positivity and the boundary point lemma now give strictly positive real conormal on all open wall patches there. These uses are also consequences of superharmonicity of the nonnegative real solution. Outside the cylinder the complex conormal is nonzero by the sphere estimate. No sign is asserted there. In particular no cross section *through* a shrinking tube was treated as known positive data.

For this smooth template the leading coefficient at the circle is nonzero at every angle by U2. The expansion gives (PR.1) near the circle and compactness gives the rest. Finally make the FA2 transfer after these choices, with sufficiently small tolerances. Near the rim the leading positive margin and a uniform higher-order remainder persist by the finite corner estimates, and away from it the $C^1$ bound on the total persists by continuity on the fixed smooth charts. This proves (PR.1) for the open-face analytic, nonrotational selection. No lower bound independent of the initial small central and tube sizes is required after the exterior has been frozen.


## PR4. Complete certificate in ordinary Python 3

```python
"""Exact rational certificate for the radius-12 cap and its outward equatorial ray.
Part I adapts FIX/authors/body-check.py. Run in ordinary Python without -O.
"""
from fractions import Fraction as Q
from math import comb, factorial, prod
if not __debug__:
    raise RuntimeError("Run without -O")
B, N = 12, 48
x,y = Q(0),Q(1)
def rot(a,n):
    u,v=a
    for _ in range(n%4): u,v=-v,u
    return u,v
def sq(a): return sum(q*q for q in a)
def mul(a,b):
    u,v=a
    x,y=b
    return u*x-v*y,u*y+v*x
def scale(q,a): return tuple(q*x for x in a)
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def conj(a): return a[0],-a[1]
z=[(x,-y),(-y,-y/B)]
for n in range(1,N):
    z.append(plus(scale(Q(2*n+1,B),z[-1]),scale(-1,z[-2])))
assert sq(z[N])>9*sq(z[N-1])>0 and Q(2*N+1,B)-Q(1,3)>3
assert Q(2*N+3,3*(2*N+1))<Q(1,2)
c=[scale(Q(2*n+1,B)/sq(w),rot(conj(w),n)) for n,w in enumerate(z)]
tail=Q(1,10**16)
assert sq(c[N])<tail**2
def elevation(n,j):
    return Q(sum((-1)**(n-p)*comb(n,p)**2*comb(N-n,j-p)
                 for p in range(max(0,j-N+n),min(n,j)+1)),comb(N,j))
rows=[[sum(elevation(n,j)*c[n][d] for n in range(N+1))
       for j in range(N+1)] for d in range(2)]
def split(row):
    l,r=[],[]
    while row:
        l.append(row[0])
        r.append(row[-1])
        row=[(a+b)/2 for a,b in zip(row,row[1:])]
    return l,r[::-1]
cut=Q(1,256)
def certify(rows,depth=0):
    if any(min(r)>cut or max(r)<-cut for r in rows):return 1,depth
    assert depth<24
    a,b=split(rows[0])
    c,d=split(rows[1])
    p,i=certify([a,c],depth+1)
    q,j=certify([b,d],depth+1)
    return p+q,max(i,j)
print("Pressure",B,N,tail,cut,certify(rows),flush=True)
# Ray. All exponentials evaluated at integer multiples of 1/L, with
# Taylor polynomials of degree 640 or repeated interval-free powering.
M=640
D,L=10**90,8192
assert Q(128**(M+1),factorial(M+1))<Q(1,D)
def expq(u):
    t=Q(1)
    a=(t,0)
    for m in range(1,M+1):
        t=t*u/m
        a=plus(a,rot((t,0),m))
    return tuple(int(k*D) for k in a)
def times(a,b):return tuple(v//D for v in mul(a,b))
A=[expq(Q(1,L))]
for i in range(21): A.append(times(A[-1],A[-1]))
def expi(j):
    assert 0<=j<=128*L
    v=(D,0)
    for i,z0 in enumerate(A):
        if (j>>i)&1:v=times(v,z0)
    return v
e=tuple(Q(k,D) for k in expq(Q(-2*B)))
P=[Q(1),Q(0)]
for n in range(1,N):P.append(-n*P[-2]/(n+1))
assert sum((2*n+1)*P[n]**2 for n in range(N+1))<36
n=N+1
assert 2*(2*n+1)*(2+Q(n+1,B))**2*Q(B**n,prod(range(1,2*n+2,2)))<Q(1,10**20)
v=[(0,0)]*(N+2)
for n,w in enumerate(z):
    b=scale(-(2*n+1)*P[n]/2,rot(plus((1,0),scale(1/sq(w),mul(e,mul(conj(w),conj(w))))),n))
    t=1
    for m in range(n+1):
        v[m+1]=plus(v[m+1],scale(t,rot(b,m-n-1)))
        if m<n:t=t*(n-m)*(n+m+1)//(2*m+2)
    assert sum(Q(factorial(n+m),2**m*factorial(m)*factorial(n-m)*B**m) for m in range(n+1))<10**40
# D times coefficients rounded toward zero, and their formal derivative.
v=[tuple(int(k*D) for k in a) for a in v]
assert sum(Q(abs(x)+abs(y),B**j) for j,(x,y) in enumerate(v))<D*10**42
der=[plus(rot(u,1),scale(1-j,v[j-1]) if j else (0,0)) for j,u in enumerate(v+[(0,0)])]
def evaluate(j,co):
    # D times real part. Horner floor after each L/j multiplication.
    x=y=0
    for a,b in reversed(co): x,y=a+L*x//j,b+L*y//j
    return times(expi(j),(x,y))[0]
def positive(l,r,gradient=False):
    j=(l+r)//2
    assert 2*j==l+r
    val=evaluate(j,der if gradient else v)+(0 if gradient else D)
    lip=6*(1+N*(N+1)//B**2+2) + 2 if gradient else 32
    if (val-D//10**12)*L>lip*D*(j-l):return 1,r-l
    assert j-l>=2,(l,r,j,val)
    p,u=positive(l,j,gradient)
    q,w=positive(j,r,gradient)
    return p+q,min(u,w)
for i in range(B,128):
    if i==B:
        print('Derivative',positive(i*L,i*L+L//4,True))
        t=[positive(i*L+L//4,i*L+L//2),positive(i*L+L//2,(i+1)*L)]
    else:t.append(positive(i*L,(i+1)*L))
print('Real total',sum(n for n,_ in t),min(u for _,u in t),'step units 1/',L)
assert 6*B<128
print('All checks passed')
```

```text
Pressure 12 48 1/10000000000000000 1/256 (24, 7)
Derivative (64, 32)
Real total 2885 32 step units 1/ 8192
All checks passed
```

# Moving the whole exposed wall to a physical normal minimum

## MV1. Result

Use RA without the optional high-index cap. Make the selection PR. There is a choice of the RA sequence, denoted by the same small parameter $a\downarrow0$, with the following properties. In all the assertions below the real incoming plane has complex representation $e^{iz}$ with coefficient one. All conormals and pressure data refer to the actual exterior in question. Let $n$ be the reference normal from $Q$ through $\Sigma$ to $E$. Write $Y$ for the true physical total for the intersection $D$ of the two materials, with the reentrant edge as in RA. Use
$$
             y(P,t)=Y(P+t n(P)),\qquad P\in\Sigma .
$$
Say that a sequence on $\bar\Sigma$ is small to all orders in $a$ if it is $O(a^L)$ in every fixed $C^j$ norm for every fixed $L$. A small graph will be a normal graph in a fixed reference chart. On the other side use its mirror.

**Theorem MV.** On each sufficiently late finite member the physical normal minimum
$$
 \begin{split}
    \Re(\overline{y_t(P,\tau(P))}\,y(P,\tau(P)))&=0,\qquad
                 \partial_t^2|y(P,\tau(P))|^2>0,\\
    S(P)&=\frac{\Im(\overline{y_t(P,\tau(P))}\,y(P,\tau(P)))}
                       {|y_t(P,\tau(P))|}                         \tag{MV.1}
 \end{split}
$$
is defined uniquely in $|t|\le c\min(a^3,d(P))$, with a fixed $c>0$. The new face, with height $\tau$, is an entire open real analytic face. The height and the signed scalar $S$ are smooth on the closed face, flat at the rim, and small to all orders in $a$. They are even under $J$. No other phase or amplitude has been chosen at any point. Each of the true material pairs so obtained has the required smooth join, connectedness, volume difference bounded below and single-room geometry. The intersection $D$ is unchanged. The original exact doublet and RA jet agreement refer to the reference configuration. No such claim for the *new* chamber spectrum or for the actual new envelope pressure jets is needed.

In fact the following uniform comparison holds for **all** smooth flat real heights $u$ sufficiently small in $C^2$, with $\|u\|_{C^2}\le a^{K}$ for a fixed sufficiently large $K$, decreasing the common low-norm neighborhood if necessary. For each graph compute $\Phi(u)$ anew, including the true envelope solution at that graph, both components of its physical pressure and (5) on its actual surface, with one common sufficiently small $\epsilon>0$. Then
$$
        c_1\left(\|S\|_2^2+\|d(u-\tau)\|_2^2\right)
        \le \Phi(u)\le
        C_1\left(\|S\|_2^2+\|d(u-\tau)\|_2^2\right).              \tag{MV.2}
$$
Here $d$ denotes the weight of PR1, not differentiation. Norms on the right or inside parentheses are on the reference face. In particular the infimum in this neighborhood is comparable to $\|S\|_2^2$, and if it is zero then it is attained and the unique matching graph in this neighborhood is the one in (MV.1). It suffices that the scalar $S$ vanish on any nonempty open subset of this connected face. The comparison constants are independent of the passage degeneration in the selected sequence.

One may take actual discrete strictly decreasing steps, with $\Phi$ at least halved at each step, down to this graph if $\Phi(\tau)>0$, or arbitrarily far if $\Phi(\tau)=0$, as detailed below. The number of halvings obtained tends to infinity and the total displacement can tend to zero in each smooth norm. The starting configurations in this assertion vary. No vanishing of $S$ on an open set is asserted.

## MV2. A volume choice for the chambers

The following strengthening of the **initial approximation** in RA2 is important. Small $L^2$ pressure discrepancy alone will not be used to estimate a continuation.

Use the fixed $S$ of FA2 for the comparison layer in this section only (elsewhere in MV the letter $S$ denotes the scalar in (MV.1)). There exists a fixed smooth extension $Z^e$ of the actual exterior total through the exposed faces, on a neighborhood of their union with the rim. Indeed the log-free expansions give ordinary smoothness on the closed right quadrant, with all differentiated Taylor estimates in the seam charts. Extend in both flattened variables by the smooth half-space extension theorem, using a partition of unity and averaging under the two reflections. For a direct construction one can extend a single variable by its Taylor series with cutoffs on the other side, choosing successive supports sufficiently small for convergence in all lower derivatives on the compact patch, including all tangential derivatives. Applying this twice and using smaller overlapping patches gives the desired extension. All derivatives of $LZ^e$, $L=-\Delta-1$, vanish at the faces and the rim. The extension need not solve the equation off $E$.

In the layer near the seam use quadrant coordinates $(s,v)$, with $v$ inward from the exposed face and $s$ inward from the buried face, and $r=(s^2+v^2)^{1/2}$. Continue the inward collar variable $v$ away from the vertex as in U4. Make the following set $T_a$ in the layer. Take the union of a full collar $v<10a^3$ and $V_{4a}$. The collar coordinates near the vertex can be fixed first, with a smaller positive constant in the eventual two-sided estimates if necessary. This is a Lipschitz subset and its remaining open complement in the layer is connected and touches the receiving disks. For instance the inside boundary of the full collar runs along the product layer, and in the quadrant one merely removes an attached circular sector. In the collar coordinates the remaining fibers have a connected interval up to the inner layer boundary, with the lower endpoint the larger of the collar thickness and the sector height when the latter is defined. On the uniform product near the rim they can be joined at a fixed interior depth. This modification does not reach the receiving disks or any web.

Choose a smooth cutoff $\chi$ equal to one for $r<2a$, zero for $r>3a$, with fixed rescaled bounds. On $T_a$ use
$$
        W_a=\chi(w_1+iw_2)+(1-\chi)Z^e
$$
with the U2 local pair in the basis of RA2. The two fields have identical full Taylor jets at the circle. This follows by the conormal jet identity on the exposed arm, zero Dirichlet data there and the recursion in the normal variable in the actual PDE. Thus the cutoff errors are smaller than all powers of $a$ in every fixed order. The remaining defect in the thin collar is also that small by flatness of $LZ^e$ on the face. The boundary value of $W_a$ is zero on the part of $\partial S$ touched. Extend $LW_a$ from $T_a$ by zero to the rest of $S$, and apply the fixed zero-Dirichlet inverse of U4. The result $d_a^0$ is $O(a^\infty)$ in energy. Now $W_a-d_a^0$ is an exact weak homogeneous target throughout $T_a$ with zero values on its physical boundary pieces.

For fixed $a$ this target belongs, component by component, to the $L^2(T_a)$ closure of the controls of U4 from even a single receiving subdisk before averaging. Indeed for an annihilator $b_0$ the Dirichlet inverse of its zero extension has zero normal derivative on the control disk by Green's identity. It vanishes on the connected open remainder by Cauchy uniqueness. Its restriction is therefore in $H^1_0(T_a)$ and annihilates the weak equation of the target. More explicitly the target has an extension in $H^1_0(S)$ by extending the formula for $W_a$ with a cutoff within the larger layer, and using the same $d_a^0$. Testing the inverse against this extension gives exactly the annihilator pairing as zero. Apply real duality and symmetry averaging. This proof imposes no free pressure observation outside the collar.

U5–U6 with this volume observation give actual initial doublets divided by their small mass scale, approximating the target to arbitrary $L^2(T_a)$ accuracy. To check this substitution, the observation map of a point source at a receiving mouth into $L^2(T_a)$ is smooth in mouth position on each smaller disk, by the fixed inverse applied to volume tests and boundary estimates at that disk, positively separated from $T_a$. Thus Riemann sums, the independent conormal choices of the reservoir and the positive normalized receiving traces apply exactly as in U5–U6. For every fixed layout the same holds across each opened aperture from a test supported on $T_a$, by the energy convergence and local estimates at the separated mouth used for (U.7). There is no demand for constants uniform as $a$ shrinks in those approximation steps. At fixed $a$ choose the approximation error below $\exp(-1/a)$, and take a diagonal choice for the remaining geometric and spectral requirements of RA2.

This yields (RA.3). Here are the details. For $r\le a$ the field difference from $w_1+iw_2$ solves the homogeneous equation on the larger sector and has $L^2$ norm $O(a^\infty)$. Use the cutoff energy test and the right-angle $H^2$ estimate of G2, costing fixed powers of $a^{-1}$. Away from $r<a/2$, cover by face patches of radius comparable to $a^3$ and use the zero-Dirichlet estimate against $Z^e$ with flat defect, still at polynomial cost. This proves the pressure estimate on the full face. It proves also that the modal pair has uniformly bounded energy and at worst polynomial $H^2$ bounds on a smaller complete collar, since its value is close there to the fixed smooth fields. In particular away from the seam the possible large normalized modal mass begins **outside** the protected shrinking collar.

Use RA3–RA6 now with this choice. By the diagonal freedom in RA6 choose the restoring motion $O(a^\infty)$ in each fixed smooth norm. Explicitly, for any finite set of desired orders protect them by the high starting grade and take the initial smallness threshold a sufficiently large fixed power of $a$, allowed by (RA.10) and the polynomial inverse and estimate bounds for the fixed grades. Make this choice for the first $l$ orders with size at most $a^l$ on the $l$-th member, decreasing $a$ first as necessary at that member. Each choice still completes all higher grades. The field changes from (RA.6) and the outgoing estimates are $O(a^\infty)$ in the corresponding pulled energy difference or scaled norm. On the smaller complete collar the same $H^2$ bound for the restored modes follows anew from local zero-Dirichlet estimates. The two components of the pressure are approximated in $L^2$ to $O(a^\infty)$ also after the motion, by the local estimates applied to the pulled equation difference (coefficients small to all powers and old $H^2$ cost polynomial).

## MV3. The actual normal minimum

After restoration, in the part of the common two-sided collar $r\ge a/3$ at depth $\le c_0 a^3$, we have, in each fixed order,
$$
                     Y-Z^e=O(a^\infty).                           \tag{MV.3}
$$
Indeed the $L^2$ estimate on the larger region follows from RA3–RA4 and MV2, since the scaled modal coefficients stay bounded, their differences from $(1,i)$ are small to every power and the modes themselves are bounded locally. The chart motion is already zero there in the RA4 convention. The claim follows by *interior* estimates in balls of radius comparable to $a^3$ across the face for the actual single solution $Y$, as the extension defect in these balls is $O(a^\infty)$. Decrease $c_0$ for chart equivalences.

On the smaller-rim portion use the full fixed opening of the reentrant chart. The same $L^2$ comparison there holds up to $r<2a/3$, in pulled coordinates by the previous paragraph's argument with the pullback changes included. The smooth comparison field is composed with the same near-identity map. There are at most polynomial ordinary derivative bounds for $Y$ through each fixed order on a slightly smaller sector. In detail RA.1 and RI6 identify every coefficient with the restriction of the same Cartesian Taylor expansion there. Indeed RP through RI provide the expansion on the full reentrant sector, and the coefficient equations on angular intervals uniquely continue the agreement on the common subsector. There are no nonpolynomial terms left. For derivative order $j$ take a nonexceptional weight larger than $j+2$ in the differentiated RP2 expansion with the RA4 polynomial bounds, using only finitely many higher derivatives of the chart for that weight. The Taylor terms are bounded in Cartesian derivatives, the remainder costs at most $r^{-j}$ times its conormal bound on annuli, with the additional factors from the $a$ rescaling at worst polynomial. On the part of the sector outside the short RP tube the same polynomial bounds follow from local energy and smooth interior or wall estimates on balls at the $a$ scale. Equivalently one can use the sector estimates on $r<a/16$ and use (MV.3) by the ball argument starting already at $r=a/64$.

Divide into straightened quadrants and interpolate the $L^2$ estimates with these higher bounds. On a fixed rescaling of the transverse boxes there is only polynomial cost. For example an extension on a box by a finite reflected combination preserving a fixed number of derivatives, followed by ordinary Sobolev interpolation, suffices. Thus the difference in every fixed ordinary derivative order is $O(a^\infty)$ up to the vertex. All its jets there vanish exactly. Radial Taylor integration then gives for all fixed $j,N,L$
$$
             |\nabla^j(Y-Z^e)|\le C_{jNL}\,a^L r^N
                                                               \tag{MV.4}
$$
in this smaller sector, in physical coordinates as well. The flat change in chart preserves this statement. On the overlap or farther away one can include any fixed factor $d(P)^N$ in (MV.3) for points in the normal collar since $d(P)$ is bounded below there by a fixed multiple of $a$. In particular $y(P,0)$ and $y_t(P,0)-q(P)$ have these bounds on the entire face with $r$ replaced by $d(P)$.

By PR, $|y_t(P,0)|$ is bounded above and below by positive constants times $d(P)$. All higher ordinary derivatives are bounded uniformly in the indicated thin tube. Therefore for $|t|\le c\min(a^3,d(P))$, with sufficiently small fixed $c$, one has $|y_t|\asymp d$, $|y|\le o(1)d^2+C c d^2$ and
$$
 c_2 d^2\le
    \partial_t\Re(\overline{y_t} y)=|y_t|^2+\Re(\overline{y_{tt}}y)
               \le C_2 d^2 .                                      \tag{MV.5}
$$
The tube is inside $G_D$ since it is much narrower than the distance to the two buried faces near the seam and elsewhere inside the fixed comparison layer and its exterior continuation. The initial residual at zero is $O(a^L d^N)$ for arbitrary fixed $L,N$. The intermediate value theorem and (MV.5) give the unique root and the same estimates for its size. Implicit differentiation gives the estimates in every fixed order by induction. At each differentiation the main coefficient has inverse $O(d^{-2})$, while the terms independent of derivatives of $\tau$ have the bounds at zero plus $O(|\tau|)$, and the other terms contain a lower derivative of $\tau$. This proves the smooth flat assertion, also for $S$ since division by $|y_t|$ costs only powers of $d^{-1}$ in fixed derivatives. Analyticity on the open face follows from the real analytic reference face, interior real analyticity of $Y$ and (MV.5). Evenness follows from uniqueness. Pointwise the normal minimum is exactly $|S|^2$. Integrating (MV.5) twice gives
$$
         |y(P,u(P))|^2 \asymp |S(P)|^2+d(P)^2|u(P)-\tau(P)|^2.   \tag{MV.6}
$$

## MV4. Transport of all the physical problems

We now give the uniform estimates needed to pass from (MV.6) to (MV.2). Ordinary compact-family estimates for K2 are not sufficient when passages degenerate.

Use a smooth flat graph $u$ as in MV1. In a tube of thickness a small constant times $a^3$ around the whole exposed face, transport by $u(P)n(P)$ with a normal cutoff and a further smooth cutoff to $|t|<c d(P)$ to separate the two faces and stay away from the buried wall. Use a smooth equivalent defining coordinate for the latter cutoff and a reflected copy. The vector field of displacements extends smoothly by zero by flatness. Its $C^2$ norm is at most $C a^{-6}\|u\|_{C^2}$. In the extra cutoff this uses $|u|\le C d^2\|u\|_{C^2}$ and $|\nabla u|\le C d\|u\|_{C^2}$. The map is a diffeomorphism for large $K$. The two faces and both buried sides retain the signs, crossing angle and all join jets. The map does not change $D$, since its support avoids its interior and the two open buried sides. It preserves the topology of all material and fluid pieces, reflection and positive volume margin. In particular the new pressure must be computed on the changed exterior, while $Y$ and its physical normalization remain unchanged.

Transport $E$ with the same map, using the identity near the outer sphere. Solve the exact variational exterior equation with the original sphere datum of $e^{iz}$. In the pulled energy form the coefficients differ from the fixed ones by $O(a^{-6}\|u\|_{C^2})$ through first derivatives, and the inverse is bounded by a Neumann series. In a smaller exterior truncation the difference of the pulled totals is $O(a^{-6}\|u\|_{C^2})$ in $H^2$ by G2. For instance one can absorb the difference operator applied to the new field, bounded in $L^2$ by the stated perturbation size times its local $H^2$ norm. This norm is finite by the same estimate on the smooth right-dihedron geometry. The actual normal is transformed by the normalized inverse transpose differential, gradients by inverse transpose, surface area by the Jacobian times the length of the transformed reference normal. It follows that the pulled $g_j(u)$ have this same difference bound in $L^2$. Use the true arclength collar in (5), chosen by a common small cutoff inside the original face neighborhood. One can use the ordinary normal geodesics in the face when they give a common collar. The following convention ensures this throughout the stated $C^2$ ball.

In a sufficiently small fixed collar the Gaussian curvature, metric comparability and boundary geodesic curvature are bounded uniformly by the embedded $C^2$ bounds. The initial geodesic separation factor along boundary arclength is one and its first derivative is bounded. Jacobi's equation gives uniform positive separation factor and bounded differential until the chosen small distance. In the reference chart the direction differs by $O(s)$ from the initial one by the bounded Christoffel symbols. The Jacobi field is a multiple of the perpendicular parallel unit, also differing in components from its initial value by $O(s)$. Thus after flattening the rim, the collar maps differ in differential by a uniformly small amount from their value at $s=0$, giving one-to-one charts and, using the ordinary periodic coordinate on the rim, a common one-to-one collar. This also gives shortest distance there by the unit normal distance coordinate (curves leaving the larger collar already cost more). Alternatively use the local minimizing geodesic to the compact rim. Metric comparison gives the pulled distance divided by the old distance equal to $1+O(a^{-6}\|u\|_{C^2})$ uniformly where the cutoff is active. Hence the true factors $\chi(s)s^{\alpha_p}$ change by this order in $L^2$, with no singular absolute error at the seam. In the pulled formula include the surface density in every integral defining $S_p$, in the pressure pairings and in the energy. Thus $C(u)$ is bounded uniformly and is a small perturbation after pullback. Choose the fixed positive coefficient with slack in the bound ensuring $H\ge\mathrm{Id}/2$ on every graph (e.g. make $2\epsilon\sum_p\|a_p\|_2\|g_{i(p)}\|_2<1/2$ uniformly). This treatment uses (5) with the full new pressure on each graph.

Use the final RA room and its original two restored modes before this graph displacement, carried along by the map and denoted here by $v_i^u$. Retain the corresponding pulled scaled decomposition of RA3. These transported functions have zero traces, but need not be modes on the changed room. In the region of the change their initial $H^2$ cost is at worst a fixed power of $a^{-1}$ by MV2. Thus, increasing $K$ once,
$$
   \|L v_i^u\|_{L^2(Q(u))}=o(1),\qquad
       \|\partial_n v_i^u\|_{L^2(\Sigma(u))}\le C .               \tag{MV.7}
$$
For the second assertion the gradient on the old face is normal, with bounded $L^2$ trace, by MV2. In the room and combined forms the coefficient perturbation is small as a map $\mathcal X\to\mathcal X'$ since the modes cost at most polynomial energy on its support, and the controlled traces are those of the regular part in RA.4. The changed area and impedance obey the same bound. Consequently (RA.5) persists for the three problems. Here one uses the pulled inverse form on the real finite geometry, without projecting away any new eigenvalue. Precisely, (RA.5) controls responses to forces away from the sphere, and the difference terms also give forces of this type, so one can absorb them in that estimate. The RA4 estimates justify the same initial bound after restoration. We use in particular the following consequence. A surface force of $L^2$ norm one on the open interface, paired against traces and reflected when appropriate, produces a solution which after subtracting bounded multiples of $v_i^u$ in the room has uniformly bounded $H^1$ norm, including ordinary exterior energy up to the sphere in the physical problems. The residual in the bulk equation of this regular part is bounded in $L^2$ by (MV.7). Its interface conormal differs from that of the solution by bounded $L^2$ terms. These conclusions require no upper bound on the global energy of $v_i^u$.

## MV5. A uniform two-sided transfer on these degenerating rooms

For this proof only suppress the graph notation. Use $t=Y|_\Sigma$ on the new face, the newly solved Robin fields $z_j$ and $f_j=\gamma z_j$, $f=f_1+i f_2$. The geometry and bounds of MV4 are understood. We claim
$$
           \|t\|_2\le C\|f\|_2\le C'\sqrt{\Phi}
                    \le C''\|t\|_2 .                              \tag{MV.8}
$$
Here the first norm comparison concerns the *combined* field, while the third involves both separate complex traces in the energy. The middle one follows at once from coercivity.

For the upper bound on the energy repeat G5 with the reflected trace of $Y$ on the other face, not with a zero extension for that trace. More explicitly $Y-Z$ on $E$ is outgoing with trace $t$ and its reflection. Write $T_+$ for its exterior conormal operator using the derivative from $Q$ into $E$ and the reflected direction on the other side, $T_-$ for the incoming map. Both are bilinearly symmetric by Green, and are uniformly bounded from $H^1(\partial E)$ to $L^2(\partial E)$ by the Dirichlet estimate of G2 and MV4 (or by its multiplier proof with the common exterior charts). The real components of the conormal of $Y-Z$ are read by the sum and difference of $T_+$ on that full trace and $T_-$ on its conjugate. If $h$ is an arbitrary $L^2$ test, solve the room Robin problem with right hand side $h$. Its trace has $H^1$ norm after zero extension on the other face bounded by $C\|h\|_2$ uniformly. To see this subtract the two transported terms in MV4. The regular part has bounded energy, bounded volume force and bounded $L^2$ Neumann data on $\Sigma$, all multiplied by $\|h\|_2$. Use the mixed Rellich estimate of G2 localized in the **fixed** wall collar along the face, with multiplier pointing out of $\Sigma$ and into $Q$ on $I$ near the edge. Here and below a fixed collar extends to a small constant depth in the layer, not just to the depth of the approximation. Changes of that collar are uniformly small in $C^2$. The multiplier is zero before reaching the varying internal passages. It gives the tangential gradient bound and the zero extension property as in G2. For the extra volume force, the additional Rellich integral is bounded by the product of its $L^2$ norm and the energy norm. Equivalently approximate the regular part using $-\Delta+1$, smooth volume data and Neumann data compactly supported off the edge as in G2. The transported terms have zero trace.

The Robin datum of $Y_j-z_j$ on $\Sigma$ is the corresponding real component of that conormal plus $C t_j$, with $Y_1=\Re Y,Y_2=\Im Y,t_j=\gamma Y_j$. Move the Robin inverse by transpose against $h$, then move $T_\pm$ onto the zero extension of the test trace by the stated symmetry. This bounds $\|t_j-f_j\|_2$ by $C\|t\|_2$. This proves the last bound of (MV.8), including the uniform upper bound on the operator $H$.

For the other direction take $h$ smooth compactly supported on the open face, with norm one. In the exterior of $D$ solve the outgoing Dirichlet problem for $L$ with source $h\,\delta_\Sigma$ plus its reflection. Denote the solution by $W$. The direction $n$ out of $Q$ gives
$\partial_n W_Q-\partial_n W_E=h$ on the interface. The scaled estimate of MV4 applies, including the factor of one half on $E$ in the even formulation. We need
$$
       \|\gamma W\|_{2,\Sigma}+\|\partial_n W_Q\|_{2,\Sigma}\le C .
                                                               \tag{MV.9}
$$
The trace bound is immediate. For the second estimate subtract the transported pair with its actual solution coefficients on $Q$ and their reflected copies on $MQ$, leaving $W$ unchanged on $E$. Call the remainder $W_0$. It is continuous in the energy trace sense, has ordinary bounded local energy on the whole truncation, and has zero Dirichlet values on both buried sides. It has bounded $L^2$ volume force and bounded $L^2$ derivative jumps $h_0$ on the two cuts by (MV.7).

We detail the localized boundary argument. Use smaller and larger neighborhoods along the cuts with uniform charts. Near the edge they contain a fixed reentrant sector tube. Elsewhere near the face they need only reach a small fixed distance into the layer. A smooth cutoff supported in the larger neighborhood, one on the smaller, produces a compactly supported field $V$ equal to $W_0$ on the cuts with volume right hand side bounded in $L^2$, jumps still bounded and homogeneous Dirichlet trace on the physical boundary. Only fixed near-edge pieces of the two buried sides meet its support. We will show its normal derivatives on those pieces are bounded in $L^2$.

Take a free-space outgoing single layer $P$ of the two jump densities, with kernel $\exp(i|x-y|)/(4\pi|x-y|)$. Its energy on fixed balls is bounded by the density norms. For example localize the kernel and use the trace bound of a surface source in $H^{-1}$, noting that applying $-\Delta+1$ to the localized kernel gives the point mass plus an integrable kernel with bounded convolution on $H^{-1}$; the cutoff can be taken outside all relevant distances. On the buried pieces near the edge its value and all first derivatives have bounded $L^2$ norms by the transverse Schur estimate of G4. For each pair the squared distance is bounded below by a constant times $s^2+v^2+|\sigma-\sigma'|^2$ in the two inward radii and arclength difference. This includes opposite rays of a single smooth wall since $(s+v)^2\ge s^2+v^2$. The kernels of order at most two are bounded after arclength integration by $C/(s+v)$, with Schur weights $s^{-1/2},v^{-1/2}$. Separated portions are harmless.

Now $V-P$ solves the volume equation without interface forces, with bounded energy and $L^2$ force in the collar, and trace $-P$ on the reentrant sides. Apply the local Dirichlet Rellich multiplier pointing out of the fluid on **both** sides (toward the omitted quadrant along its bisector near the rim). For an $H^2$ field the boundary expression is, up to an overall sign,
$$
 (X\cdot N)(|\nabla_{\tan}w|^2-|\partial_N w|^2)
       -2\Re\big((X_{\tan}\cdot\nabla_{\tan} w)
                                  \overline{\partial_N w}\big).
$$
The volume terms cost bounded energy squared and the force times the energy norm. Use a nonnegative cutoff on the vector multiplier and absorb the mixed term on the physical wall. We justify passage to the edge here to avoid a regularity assumption for the reentrant angle. For each fixed member and smooth test $h$ away from the edge, the energy integral of $W$ over a tube of radius $r$ is $O_h(r^{2\beta})$ for $1/2<\beta<2/3$ by K4, or RP2 applied to its homogeneous edge problem. Constants in this vanishing argument need not be uniform. The subtractions, extended by zero across the cuts, have $O_h(r^{4/3})$ gradient energy by piecewise $H^2$ and the three-dimensional $L^6$ estimate for the gradients. The single layer here has bounded densities on each fixed member near the edge. Indeed the original $h$ vanishes there and the transported conormals are bounded there by the right-angle Dirichlet expansions, even if logarithms occur at degree two. A bounded surface density gives gradient bound $C_h(1+|\log\mathrm{dist}(x,\Sigma\cup M\Sigma)|)$ in the collar by absolute integration, with energy $O_h(r^2(1+|\log r|)^2)$ on the edge tube. For the latter estimate straighten the two transverse coordinates and integrate the squared logarithm of the distance to each full local sheet. Thus each energy in the tube is $o_h(r)$. The cutoff of the multiplier from zero to one between $r$ and $2r$ costs $o_h(1)$, and the usual smooth-patch Rellich identity applies away from the edge. In particular the cut sources have already canceled in $V-P$. Taking the limit and using the uniform larger-region bounds just proved gives the desired uniform $L^2$ estimate of the buried conormal of $V-P$ where $V$ is supported, hence of $V$.

Extend $V$ by zero into $D$. Applying $L$ gives the compact volume term, the two cut sources and the two buried normal sources, with the latter densities just estimated. No additional edge source occurs. For instance the possible remainder belongs to $H^{-1}$ and is supported on a smooth curve of zero $H^1$ capacity, so is zero by the logarithmic cutoffs of PR3. Represent the extended field by convolution with the outgoing kernel, by uniqueness in free space. The volume term has bounded local $H^2$ norm, the layers from other sheets have bounded normal derivative on $\Sigma$ by the same Schur calculation, and the self layer has normal limit equal to a half density up to sign plus an integral with kernel bounded by $C/|x-y|$. The last fact follows by subtracting the tangent plane at an interior point of a smooth face, using quadratic height error and the planar normal kernel with integral of magnitude $1/2$, or the single-layer jump formula. The integrable error is bounded on $L^2$ uniformly by Schur. For this calculation the densities are smooth locally on each open cut and the two-sided derivative limits are taken there. No derivative trace at a point of the circle is required. This proves (MV.9) after adding back the transported terms by (MV.7).

Finally use bilinear Green on all the pieces with $W$ against the piecewise field
$$
             z_1+i z_2-Y\ \text{on }Q,\qquad Z-Y\ \text{on } E,
$$
and the reflected field on $MQ$. The value jump is $f$ and the conormal jump is $-Cf$. Both fields are outgoing outside a ball without an incident part, and their buried values are zero. The equal contributions of the two cuts give
$$
             \int_\Sigma t h
                 =\int_\Sigma \big((\gamma W) C f
                                      + f\,\partial_n W_Q\big).
$$
This identity can use the weak conormals on the right-angle pieces, with the traces just estimated. In particular the test trace on the room vanishes on the buried side, as required for the Robin pairing. It follows by density and (MV.9) that $\|t\|_2\le C\|f\|_2$. This finishes (MV.8). Combining with (MV.6) and the area comparison proves (MV.2).

## MV6. Actual steps and the exact remaining test

Choose one nonzero smooth, real, even reference height $H_0$ flat at the edge, normalized by $\|d H_0\|_2=1$. It can be chosen analytic on the open face, e.g. a multiple of $\exp(-1/x^2)$ using $x<0$ there. Put $\sigma=\|S\|_2$. On the graphs $\tau+l H_0$ make discrete steps starting at $l_0=a^{K+1}$ and reducing $l$ by a fixed factor $0<\lambda<1$ with $2C_1\lambda^2\le c_1/2$. As long as the next length parameter is at least $\sigma$, (MV.2) gives a decrease by a factor of at least two in this same actual objective. When it would be smaller, jump straight to $\tau$ from a level $l$ at least $\sigma/\lambda$ and less than $\sigma/\lambda^2$, by skipping the last intermediate level if needed. The same estimate gives the required final halving. The starting parameter is larger than $\sigma/\lambda^2$ for all sufficiently late members by MV3. The number of steps tends to infinity since $\sigma=O(a^\infty)$. If $\sigma=0$ continue geometrically to zero. The sum of displacements in every fixed graph norm is at most $l_0\|H_0\|_{C^j}$, also controlling the reflected motion in the fixed wall charts. These are discrete steps with direct nonlinear bounds. No assertion of a derivative sign between them or of a decrease from the *reference* graph to $\tau$ is used. Neither (6) nor a frozen load is used on these steps.

The scalar on the selected minimum graph is real analytic on the connected open face. Its vanishing on any nonempty open patch forces $Y=0$ on the full graph by the identity theorem and (MV.1). It then gives the exact physical mirror match by restriction of $Y$ to the two exteriors, or by (MV.2) and G3. Conversely every matching graph in this neighborhood must have $u=\tau$ and $S=0$. The sequence and its estimates alone decide neither vanishing nor nonvanishing of this analytic function for the individual members.


# Projected real kernel slots in the reentrant iteration

This supplement replaces the instruction in RI5 of [flow-integer-v2.md](flow-integer-v2.md) to use the untruncated kernel triples in the actual graph increments. It also replaces that instruction wherever the scalar slots are used in RA, RZ, RX and RT. The objection in review-reentrant-02 is valid. A fixed number of scalar slots did not by itself give the angular-frequency bound needed for the crude estimates along the iteration. We keep the exact kernel in the **principal angular inverse**, and implement it in the **actual trial and update** by the following projection. All choices of radial moments and of level corrections remain unchanged.

## RV1. The physical inputs and the prior before any high angular estimate

At a step use $s=N^{-B_0}$ as in RH6. Choose an even real $C^\infty$ multiplier cutoff equal to one on $[-1/2,1/2]$ and zero outside $[-1,1]$, applied to the Fourier argument $n/N$ on the arclength circle. Write $\Pi_N$ for the resulting smoothing. It commutes with reflection and angular differentiation and has uniformly bounded norm on every $C^j$. Indeed its periodic kernel is the periodization of a dilate of a fixed rapidly decreasing inverse Fourier transform, so its $L^1$ norm is bounded. We also have, for $J>j+1$,
$$
             \|(1-\Pi_N)v\|_{C^j}\le C_{j,J}N^{j+1-J}\|v\|_{C^J}    \tag{RV.1}
$$
by integration by parts and summation over $|n|>N/2$.

At the current graph construct the finitely many exact smooth triples $w_{0,l}$ of RI4 with $T_2 w_{0,l}=0$. Their fixed low norms, including the sup norms, use only fixed low graph bounds. This follows from the fixed-order energy and coefficient estimates of RP2, RA4 and the formulas in RI4, with the tests kept away from the two interval endpoints. No growing-order bound is used to obtain these low estimates. In (RI.6) use
$$
               s^{-4}\mathcal J_s\!\left(\sum_l d_l\Pi_N w_{0,l}\right)
                                                                    \tag{RV.2}
$$
for every physical trial, with real scalar parameters $d_l$. The same rule is used in the true linearized direction for the angular comparisons. Use the same projected triples at all corrections on the one linearization and throughout the trial segment and minimization. At the next step recompute and project with that step's $N$. All other angular slots are polynomial inputs of frequency at most $N$. The extra triples may be projected after the even symmetrization on reflected intervals, since this is the same operation as projection before symmetrization.

Here is an independent proof of (RH.22) for these actual graphs. Count the magnitudes of all scalar parameters in the amplitude $b$ of the input, with $b\le s^\Lambda$. All angular functions entering the graph now have frequencies at most $N$ and sup norms at most $C b$ by the fixed low estimates just given. The angular derivative of order $j$ costs at most $C_j N^{j+1} b$ by the elementary polynomial estimate. The radial cost in all slots including (RV.2) is at most $C_k s^{-10-k}$ by the profiles of RI5. Hence the cost of a trial through ordinary order $k$ is $C_k s^{-11-2k}b$, and its contribution to the mixed norm $X_j$ of RP2 is bounded by
$$
                        C_j s^{-10-j_0} N^{j+1} b .             \tag{RV.3}
$$
Here $C_j$ uses the same **fixed low** prior for the angular functions for all $j$. The $j$ dependence of the estimate is from differentiating polynomials. The fixed low chart is protected by summation of the ordinary estimate up to $k_*$ and the amplitude bound using the $\Lambda$ of RI5. Thus for every sequence obeying the amplitude bound in that chart we can use (RV.3) at each preceding step $i$ and pull out $N_{i_{\rm last}}^j=N^{2j/3}$. The remaining sum of $s_i^{\Lambda-10-j_0}N_i$ is bounded independently of the step, since $N_{i+1}=N_i^{3/2}$. This proves
$$
                          X_j\le A_j N^{2j/3}                    \tag{RV.4}
$$
with $A_j$ independent of the step. It did not use any high angular norm of an unprojected triple. This argument applies within each new finite list with the corresponding smooth reference. In RZ include one parameter derivative in the fixed low prior and replace $b$ by its $C^1_T$ version. The smoothing acts at fixed $N$ throughout the family and commutes with that derivative. The fixed low velocities of the exact triples follow from the explicit differentiated interval formulas in RZ1. Therefore (RV.3)–(RV.4) also hold in both parameter orders. The crude trial estimate and the choice of low orders are independent of the later tail exponent $J$.

## RV2. Tail and real differential

Now apply RP2 and RI4 using (RV.4). For each exact triple we have
$$
       \|w_{0,l}\|_{C^j}\le C_j N^{2j/3+d}
$$
with some fixed excess $d$, also after a parameter derivative in RZ. Each required order on the right involves only finitely many $A_i$ from (RV.4). That prior has already been proved at **all** fixed orders without using this conclusion. The same bound holds for $\Pi_N w_{0,l}$ by the multiplier bound. Choose $B_0$ after the high interpolation order and other frequency margins as in RI5, and then choose $J>3(7+d+6B_0)$ in (RV.1). We obtain
$$
             \|(1-\Pi_N)w_{0,l}\|_{C^6}\le C_J s^6 .             \tag{RV.5}
$$
In particular the largest possible lower-row leakage, $s^{-4}T_2((\Pi_N-1)w_{0,l})$, costs at most $C_J s^2$ in $L^2$ by (RI.6c). The row-six term from (RI.9) changes by at most $C_J s^6$ since (RI.8) has order at most six. If the triangular normalization of the singular test adds a fixed angular operator to a lower-row response, use (RV.1) in any additionally required finite order, replacing $7$ in the choice of $J$ by that order plus one. Equivalently transfer those derivatives to the smooth dual test for the weak estimate. The remaining higher rows receive the same off-diagonal gains as in RI3, since their formal powers acquire at least $s^4$ and the projected sup bounds suffice in weak pairing. The regular-correction cancellations and the retuning cancellation in (RA.8) depend only on the radial moment powers and log orders, unchanged in (RV.2). The $O(s^8)$ in (RA.9) therefore holds with the scalar parameter norm included, using the fixed low sup bounds. The same estimates hold after one parameter derivative in RZ by the product rule and (RV.5) for the derivatives. This proves (RH.14) for the projected true derivative and the **unchanged exact** principal operator.

For the high estimates and the Taylor remainder the physical increments obey (RV.3) and the angular growth estimates of RV2. Thus the scaled tube proof of (RH.16)–(RH.17) with RI5, RA4–RA5 applies without a new power loss. In particular the bound on the $H^K$ norm of the true differential minus the exact principal operator is at most $C_K s^{-D_*}N^{K+d_M}$ times the input sup norm for a fixed excess $d_M$ at each finite list. The weak bound just proved is $C s$ in a fixed negative Sobolev order. The same interpolation as RH5 proves (RH.18), with $C s^{1/2}$ on the actual supported polynomial and scalar slots. This order of choices is consistent. The angular order $K$, then $B_0$, are determined by the crude estimates and the fixed differential orders. The later choice of $J$ increases the finite angular norms used in the weak bound but does not change its negative Sobolev order or the radial powers. The latter angular norms are available by (RV.4).

In (RH.24) the principal inverse still uses the exact triples, and Fourier truncation at the increasing intermediate exponents is applied to the free function slots only. Its output scalar coefficients are retained, with (RV.2) implemented in the true differential. Although this last projection always has bandwidth at most $N$, its high norms satisfy $C_j N^{2j/3+d}$ by RV2. Thus at a correction cutoff exponent $\beta'\ge2/3$ the residual has the high estimates at exponent $\beta'$ with finite excess as required in RH6, even with those projected slots present. The low difference is already covered by (RH.18). The proof of (RH.23) follows with the same power budget, using the true profiles in both the trial sum and the nonlinear minimization. In the deterministic parameter construction RZ2 the identical argument uses the $C^1_T$ bounds above and the prescribed accuracy schedule, requiring no parameter-dependent projection size. The physical minimization or update uses only (RV.2). Consequently the induction, improvement to every power, summability and unweighted convergence in RI5 and RZ2 hold on these actual sequences.

For RA6, every finite norm needed in this supplement costs at most a fixed power of $a^{-1}$ for the initial list, independently of $\delta$. Indeed (RV.3)–(RV.4) use only fixed low margins, and each use of (RV.5) at the now fixed $J$ requires finite orders of RA4, (RV.4) and the exact angular formulas in RI4. The absorption of constants at the starting scale is precisely as in RA6 with these extra finite inequalities. For later lists keep the current smooth reference fixed during the list, allowing list-dependent constants and taking the first scale sufficiently small as in RI5. The restrictions on the initial unchanged tube in RZ1 are unchanged. Nothing in the projection costs a further large radial derivative order on that tube. RX uses the same corrected-family costs and RT uses only those actual costs and true field estimates. Thus this projection repair applies to those conclusions as well.


# Separating an ordinary velocity and a transverse carrier without radial moments

## OM1. The actual lower bound

Use the finite MV2 initial chambers before reentrant restoration, with the same angular symmetry, full chamber doublet, physical radius and fixed exterior. The argument also works at the restored MV2 bases. Keep the four-power coefficient fixed as in MV. Use RP2 coordinates in physical units
$$
    u=(\rho-b-x_{\rm phys})/\sqrt2,\quad v=(\rho-b+x_{\rm phys})/\sqrt2,
           \quad \sigma=b\theta,\qquad
    u=X+B(V,\sigma),\quad v=V+B(X,\sigma),\qquad
      (X,V)=(r\sin\phi,-r\cos\phi).
$$
Here the upper-case pair gives the flattened meridian, $B$ the signed graph, and the physical reentrant sector has $0<\phi<\alpha=3\pi/2$. The reference exposed ray has $\phi=\pi/2$. For the actual intersection total use $\widetilde Y=\sqrt{\rho/b}\,Y$. The common quadratic term of the local comparison and exterior is $-G(\sigma)uv$. Set
$$
         \mathcal L=1+\frac1{4b^2}+\partial_\sigma^2,\qquad
               \omega=\Im(\bar G G').
$$
Primes denote arclength derivatives. The choices of U2 and FA2 give nonvanishing $G$ and a direction derivative with just two simple zeros, at the reflection axes. Indeed the two leading functions in the normalization approximate a nonzero constant and a nonzero multiple of $\cos\theta$ in fixed smooth norms, with symmetry preserved. A constant real nonsingular basis change multiplies their determinant by a nonzero constant.

Take $\eta=a^D$ with $D>4$ fixed sufficiently large, and $t=\eta^{B_*}$ with fixed sufficiently large exponent. Consider the following single-scale perturbations.

1. Allow a real graph motion $tL(r/\eta,\sigma)$ on the buried wall together with its mirror, with any fixed smooth real $L$ compactly supported in a fixed positive annulus. Put $F(x,\sigma)=-x L(x,\sigma)$. There are **no moment conditions**. No spectral restoration is required.
2. The proof also handles a simultaneous real motion whose physical first and slow second variations have the input specified in OM2. In that input the additional complex side value is $t\eta^3 B_c(x,\sigma)$, and $R=\Im(\bar G B_c)$ is its transverse part. For type 1 alone take $B_c=0$. An independent prescribed load would not be a physical perturbation.

**Theorem OM.** For any such fixed profiles with $(F,R)\ne(0,0)$ there is a constant $c>0$ such that on every sufficiently late chamber after the buried motion, for every smooth flat exposed height $h$ in the low norm neighborhood of MV4,
$$
                \Phi_{\rm new}(h)\ \ge\ c\, t^2\eta^7.            \tag{OM.1}
$$
The ball uses $\|h\|_{C^2}\le a^K$ with $K$ sufficiently large. The pressure, area and impedance are recomputed on each graph with the same true external wave. Only a compact subannulus in $r/\eta$ is needed to witness the obstruction. Its location and the constants need not be uniform over changing profiles. No jet condition on the perturbed field is assumed.

The Mellin symbol of the transverse effect of a real velocity vanishes on an arithmetic progression where the independent transverse boundary effect remains visible. Even simultaneous choice of an arbitrary fixed real profile depending on angle and radius cannot cancel a nonzero compact transverse effect. The progression is used only on a limiting meromorphic identity, not to read unbounded moments of a physical approximation.

## OM2. Input and localization

The changes are smooth, small by sufficiently high powers of $\eta$ in $C^2$, supported on the buried annulus with its mirror. They have extensions away from the observed ray and are small in the supported forms of MV4. The intersection is fixed after this while the exposed graph moves. Put $x=r/\eta$, $y=\log x$. The term to be observed is $t\eta V_\eta$ in the weighted field. It solves the homogeneous physical equation of the original reentrant exterior with outgoing condition and no incident part, with boundary values supported on the annulus on both edges and equal by reflection. In the weighted variable the values of $V_\eta$ are
$$
 G F+\eta^2\left(-\frac{x^2}{12}(\mathcal L G)F+B_c\right)
                              +o(\eta^2).                         \tag{OM.2}
$$
The error is in scaled $C^1$ norms, and the functions are smooth with common compact radial support in $0<x<\infty$. On compact annuli in a fixed interior subcone about $\phi=\pi/2$ require
$$
    \widetilde Y_{\rm new}=\widetilde Y+t\eta V_\eta+o(t\eta^3)
                                                               \tag{OM.3}
$$
in scaled $C^1$ including first derivatives in the scaled meridian. Value accuracy with a polynomial loss on the first derivative also suffices if $B_*$ absorbs it below.

Here is a check for the ordinary velocity. On the initial chambers the local energy approximation on $V_{3a/4}$ in RA3 and MV2 is better than every power of $a$. It compares with the smooth chamber pair on the chamber part and $Z$ on the exterior. Their Taylor jets agree and their values are zero on the cut. At radii comparable to $\eta$ the actual weighted total has the common Taylor expansion to every fixed order in scaled smooth norms. Use balls of radius comparable to $\eta$, with boundary estimates on the buried side and interior estimates across the cut. For the latter subtract the common Taylor polynomial through sufficiently high degree. Its differential error has the corresponding Taylor bound, and the $L^2$ error is bounded by the physical energy approximation and smooth Taylor remainders. Only fixed powers of $\eta^{-1}$ are lost. In particular the trace on the reference ray is smaller than all powers. This also follows from MV3 at a restored base.

The graph derivative on $I$ is minus the velocity times the coordinate derivative. We have
$$
       \partial_u \widetilde Y|_{v=-r,I}
              = rG-\tfrac1{12}r^3 \mathcal L G+O(r^4).            \tag{OM.4}
$$
Indeed in the physical meridian the quartic particular term is $(\mathcal L G)uv(u^2+v^2)/12$. The degree-four pure harmonic permitted by mirror evenness is proportional to $\Re(u+iv)^4$ and does not affect the cubic side derivative. The graph starts at degree three. The analogous normal derivative on the exposed ray from the room to $E$ is $-r G+r^3\mathcal L G/12+O(r^4)$ with the weighted convention. Thus differentiation gives (OM.2) including its sign.

Extend the velocity into the tube away from the observation subcone, with $C^j$ cost $O_j(\eta^{-j})$. In the pulled form of RA3 the derivative and second derivative costs are $O(\eta^{-1})$ and $O(\eta^{-2})$ since the scaled norm controls ordinary energy in this tube. The reference field is bounded in that norm by RA3. Thus the inverse persists and two derivatives have polynomial costs by differentiation. Subtracting the transported gradient gives the outgoing Eulerian derivative with the data just calculated. In the observed subcone the transport is zero. The error after linear approximation is $O(t^2\eta^{-C})$ in scaled $C^1$ by interior estimates, with a finite fixed power $C$. Taking $B_*$ large gives (OM.3). These estimates also verify the hypotheses about form perturbations in MV4. They do not require a uniform ordinary energy inverse in the degenerating reservoir.

## OM3. A limit removing the low reentrant powers only from the tests

Use $\mathcal D=\partial_y^2+\partial_\phi^2$. On $r<c a$ the weighted field satisfies
$$
 \int\left(|V_\eta|^2+|\partial_yV_\eta|^2+
       |\partial_\phi V_\eta|^2+r^2|\partial_\sigma V_\eta|^2\right)
                       \,dy\,d\phi\,d\sigma\le C.                 \tag{OM.5}
$$
Lift (OM.2) in a fixed scaled annulus next to the sides. Its energy is bounded. The equation for the difference has bounded scaled dual norm by the local control in RA3. Apply (RA.5), and for the first integrand use side Poincaré for the difference from the lift. The smooth cofactor and changes of variables have uniform bounds.

Consequently on bounded rectangles
$$
              V_\eta\rightharpoonup G P_F,\qquad
   \mathcal D P_F=0,\quad P_F|_{\phi=0,\alpha}=F .
$$
Convergence is weak in $L^2(d\sigma;H^1(dy\,d\phi))$, hence also for traces on $\phi=\pi/2$. Exhaustion gives the global finite strip norm of the limit. In the weak equation the angular term tends to zero by its factor $r^2$ and (OM.5), the meridian perturbation tends to zero and side data converge to $G F$. The homogeneous difference has zero side values and vanishes by the strip energy test. This identifies every subsequence.

Define the real field
$$
  T_\eta=\eta^{-2}\Im(\bar G V_\eta)+
                     \tfrac1{12}\omega' x^2 P_F .
$$
We assume no uniform bound for $T_\eta$. Its side values are $R+o(1)$ on the input annulus, zero elsewhere. The limiting source for $\mathcal D T_\eta$ against zero-side tests will be
$$
        f=x^2\left(\frac{\omega'}3(\partial_y-2)P_F
                                  -2\omega\partial_\sigma P_F\right).
                                                               \tag{OM.6}
$$
Indeed the weighted equation in physical coordinates is given by
$\Delta_{u,v}+1+1/(4\rho^2)+(b^2/\rho^2)\partial_\sigma^2$.
After flattening, in the equation multiplied by $r^2$, the leading transverse part is $\mathcal D$, the angular and scalar part is $r^2\mathcal L$, and the order-$r^2$ meridian perturbation has **real coefficients independent of $\sigma$**. In scaled Cartesian coordinates $(Z_1,Z_2)=(X,V)/\eta$ it is
$$
       -3\eta^2 x^2 B_3
       \left\{\partial_{Z_1}(x^2\partial_{Z_2})+
                    \partial_{Z_2}(x^2\partial_{Z_1})\right\},
$$
where $B_3$ is the physical cubic. This follows from the off-diagonal entries $B'(V),B'(X)$ of the chart differential with determinant $1+O(r^4)$. In strip divergence form the transverse matrix is identity plus $r^2$ times a bounded real matrix in $\phi$ plus $O(r^3)$. One may multiply by the determinant to use this form. Angular differentiation at fixed physical $(u,v)$ becomes $\partial_\sigma$ plus $O(r^5)(\partial_y,\partial_\phi)$ since angular variation of the graph starts at degree six. The potential and angular coefficient errors are $O(r^3)$ in the multiplied equation with bounded differentiated quotients at the needed orders.

Divide by $\eta^2$ and take the imaginary pairing. The order-two transverse perturbation vanishes in the limit because $\Im(\bar G G)=0$ and $P_F$ is real. The angular and scalar contribution with the negative sign is
$-x^2(\omega'P_F+2\omega\partial_\sigma P_F)$ after angular integration by parts. Adding the explicit correction gives (OM.6) by $\mathcal D(x^2 P_F)=4x^2(1+\partial_y)P_F$. These calculations need first derivatives in $y,\phi$ only. For the pure angular term integrate twice in $\sigma$. In mixed terms the extra positive powers of $r$ absorb the factor $1/r$ permitted in (OM.5).

To justify an observation of this limit, set
$$
   J(\xi)=\xi\prod_{j=1}^{18}(\xi^2-(2j/3)^2).
$$
For arbitrary smooth compactly supported $h_0(y,\sigma)$ take the finite-energy solution
$$
      \mathcal D\psi=J(-\partial_y)h_0\,\delta_{\pi/2}(\phi),
                    \qquad \psi|_{\phi=0,\alpha}=0.
$$
The strip inverse exists by side Poincaré. This test and its first derivatives including fixed $\sigma$ derivatives have exponential tails of rate at least 12 in $|y|$. Indeed sine expansion gives the convolution on the line with $-e^{-\mu_j |y|}/(2\mu_j)$, $\mu_j=2j/3$, times the sine evaluation. Outside the support the first eighteen terms vanish by the two moment identities in the test. The rest converge with all derivatives at positive distance from the support in $y$. On compact rectangles $\psi$ is piecewise smooth up to the observation line with the first derivative jump, by the ODE or local regularity.

Use a cutoff identically one below $c a/2$ in $r$, zero above $c a$, with bounded $y$ derivatives. Green's identity testing $T_\eta$ against this cut off $\psi$ gives
$$
 \lim_{\eta\to0}
   \int T_\eta(y,\pi/2,\sigma)J(-\partial_y)h_0\,dy\,d\sigma
       =\int f\psi+\int_{\phi=0,\alpha} R\partial_N\psi .          \tag{OM.7}
$$
Here $N$ is the outward strip normal. The upper cutoff commutator on the unperturbed strip operator costs
$O(\eta^{-2}(\eta/a)^{12})=o(1)$ by (OM.5), also for the explicit correction since $x^2\le C\eta^{-2}$ in the range. The lower cutoff can first be taken to $-\infty$ on each member by integrability. In the perturbed weak equation the divided terms have bounds by a constant times the $L^2$ norms in (OM.5) paired with $x^2$ times the test and its fixed derivatives, using at most one transverse derivative of the test. These are uniformly integrable on the tails by exponential decay. Terms with an additional $r$ tend to zero. Approximation in the weak form and the standard trace inequality across the interior ray justify the test with its derivative jump. On each fixed compact rectangle the weak convergence and (OM.6) give the asserted limit. Thus no pressure or energy behavior at infinity of an infinitely extended chamber has been presumed.

There is a convenient ordinary strip solution realizing the right hand side. Let $Z_*$ solve
$$
        \mathcal D Z_*=J(\partial_y) f,\qquad
        Z_*|_{\phi=0,\alpha}=J(\partial_y)R
$$
with finite strip energy. To check the source belongs to $L^2$, outside the support of the data expand $P_F$ in the decreasing exponentials on the two ends by the same sine basis. Multiplication by $x^2$ shifts exponents by 2. All nondecaying terms have shifted exponents on the grid killed by $J$, including zero from degree $j=3$ at $+\infty$. The remaining terms decay exponentially with their fixed derivatives. Thus the specified solution exists by lifting and the strip energy inverse. It is smooth and exponentially decaying with fixed derivatives at both ends, for example by the same convolution, allowing polynomial factors at resonance. Now restrict $h_0$ in (OM.7) to $J(-\partial_y)h_1$ with arbitrary smooth compactly supported $h_1$. Test the equation for $Z_*$ against the finite-energy solution with source $h_0\delta_{\pi/2}$. This test already has the 12-rate bound, so all integrations by parts transferring $J$ off $f$ onto this test have zero end terms. The new test after the transfer is exactly $\psi$ by commutation on the strip. Thus the right hand side in (OM.7) is $\int Z_*(y,\pi/2,\sigma)h_0\,dy\,d\sigma$ for these choices. In particular if it vanishes for every $h_1$, then $J(\partial_y)Z_*|_{\phi=\pi/2}=0$. This forces the trace to vanish by Fourier transformation since it is in $L^2$ and the multiplier has only finitely many zeros. The second application of the polynomial avoids using integration by parts against growing powers paired with low decaying modes.

## OM4. The separating computation

If $Z_*$ has zero trace on the observation ray we prove $F=0$ and $R=0$. Use the transform
$\widehat f(z)=\int e^{-zy}f(e^y)\,dy$, writing $f$ with radial argument for this formula. The symmetric harmonic strip extension of $F$ has transform $A_z(\phi)\widehat F(z)$ on $\Re z=0$, where
$$
             A_z(\phi)=\frac{\cos(z(\phi-\alpha/2))}
                                  {\cos(z\alpha/2)}.
$$
The bracket $J(\partial_y+2)P_F$ decays at both ends sufficiently fast to take its transform also at $\Re z=-2$. In fact the exponents shifted by 2 on the growing side of $x^2 P_F$ are killed as in OM3, and the first unkilled terms there have strict decay for this product. Its transform before multiplication by $x^2$ is $J(z+2)A_z\widehat F(z)$ by continuation from the imaginary line, with removable poles. Transform the equation for $Z_*$ at $z+2$ with $\Re z=-2$. The right hand side is therefore
$$
 \frac{J(z+2)}{3} A_z(\phi)
                   \big((z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F\big).
$$
Solve the angular equation with its actual two side values. Since the action of $\partial_\phi^2+(z+2)^2$ on $A_z$ is $4(z+1)A_z$, the trace of $Z_*$ at the observation ray has transform
$$
 J(z+2)\left[
 m(z)\big((z-2)\omega'\widehat F(z)-6\omega\partial_\sigma\widehat F(z)\big)
                 + A_{z+2}(\pi/2)\widehat R(z+2)\right],           \tag{OM.8}
$$
where
$$
       m(z)=\frac{A_z(\pi/2)-A_{z+2}(\pi/2)}{12(z+1)}
             =\frac{\sin(\pi z)}{6(z+1)\sin(3\pi z/2)} .
$$
Use nonexceptional values first. The compact inputs have entire transforms, so if the trace vanishes the bracket in (OM.8) is identically zero as a meromorphic function, for each angle. One may first test against angular functions and then use smoothness. The polynomial has canceled from this identity. No transform of an uncontrolled physical field at a negative real argument is used.

Now set $z=-5-2j$, $j\ge0$. At every one of these points $m(z)=0$ and $A_{z+2}(\pi/2)\ne0$. It follows that
$$
              \int_0^\infty x^{2+2j}R(x,\sigma)\,dx=0,
                        \qquad j\ge0.                           \tag{OM.9}
$$
The polynomials in $x^2$ are dense on any compact positive interval, by ordinary polynomial approximation after this one-to-one change. Therefore $R=0$. For the other term evaluate the resulting differential equation on $\Re z=0$ away from isolated exceptional points. On any interval on which $\omega\ne0$ one has
$$
        \widehat F(z,\sigma)=c(z)|\omega(\sigma)|^{(z-2)/6}.
$$
Its boundedness at a simple zero forces $c(z)=0$. Hence $F=0$ by continuity and Fourier uniqueness. This proves the separation.

## OM5. Back to the normal minimum and the actual Robin problem

If $(F,R)\ne(0,0)$ choose a fixed compact smooth test $h_1$ giving a nonzero right hand side in (OM.7) with $h_0=J(-\partial_y)h_1$. Work just on a slightly larger fixed compact $y$ interval. Here we may minimize the modulus of the **physical** changed intersection total in the reference normals up to distance $c\eta$. For this paragraph use $S_\eta$ for the signed minimum value with the orientation of (MV.1). The comparison and (OM.3) give
$$
  -\frac{|G|\, S_\eta}{t\eta^3}
       = \big(1+O(\eta)\big)
          \left(\eta^{-2}\Im(\bar G V_\eta)
                  -\frac{x^2}{12}\Im(\overline{\mathcal L G}\,V_\eta)\right)
                   +o(1)                                         \tag{OM.10}
$$
in the following precise sense. The first factor is smooth with its reciprocal uniformly $1+O(\eta)$ and the last error tends to zero in $L^2(dy\,d\sigma)$ on the interval. We do not pass a variable factor through a distributional limit of unbounded functions.

Indeed $V_\eta$ is at most polynomially large there through any fixed finite order by interior ball estimates and (OM.5). The old value at the reference point is smaller than all powers. Its normal derivative in the weighted variable is as in OM2. At a small fixed multiple of $\eta$ the old second normal derivative remains bounded by the scaled Taylor comparison. The true first variation changes these estimates by $O(t\eta^{-C})$ for a fixed power through the needed derivatives. Interior estimates also give this bound for second derivatives from (OM.3) in an interior subcone, shrinking the observation neighborhood. With $B_*$ large the convexity argument (MV.5) thus applies locally, with lower bound $c'\eta^2$, and locates the minimum a distance $O(t\eta^{-C'})$ from zero. In the signed projection the first-order change in the normal variable is parallel to the old derivative, so it contributes zero. All quadratic errors are $O(t^2\eta^{-C''})$ with fixed finite loss, negligible compared with $t\eta^3$. Equivalently take the imaginary pairing with the old physical unit normal derivative, using its smooth closeness to the new unit direction and the stated displacement bound. The weight is positive at real points. Multiplication of the derivative by the weight adds a multiple of the old value, smaller than all powers. Substituting (OM.4) on the exposed side gives (OM.10) with the old exact positive normalization left outside, since the next term after dividing by $r$ costs $O(\eta^3)$ and the trace of $V_\eta$ is bounded in $L^2$. No bound on the pointwise size of $\eta^{-2}\Im(\bar G V_\eta)$ independent of $\eta$ was assumed.

The second term in parentheses tends weakly to $\omega' x^2 P_F/12$ by OM3. The parentheses thus have a pairing bounded away from zero by (OM.7). By Cauchy–Schwarz and the uniform lower bound on the scalar normalization,
$$
                \|S_\eta\|_{L^2(dy\,d\sigma)}
                                      \ge c t\eta^3 .
$$
The physical measure is comparable to $\eta\,dy\,d\sigma$ on this interval. Every tested graph lies in the minimized range by choosing $K>D+1$. Its true intersection trace therefore has $L^2$ norm at least $c t\eta^{7/2}$. No control at the very edge by the new perturbed Taylor expansion is required.

For clarity the lower inequality from MV5 remains uniform after the additional buried changes. Carry the original modes through both maps, using disjoint supports for the changes near the tested annulus or composing the maps. The carrier and ordinary supports can be kept a fixed scaled distance from the exposed ray. Ordinary initial mode energy in these supports is bounded by MV2 and (RA.3), and their $H^2$ costs at most a power by the local DD estimates. Thus the form changes are small in the scaled norm and the transported modes satisfy (MV.7) again. The regular parts therefore have the same uniform ordinary estimates in the proof of (MV.9). The local $C^2$ bounds, collar widths in the fixed layer, right angle and the chart sign margins are unchanged up to uniform constants. At each fixed member near the exact edge the extra perturbation vanishes; the energy decay argument of MV5 still applies. The physical intersection trace is in the energy trace class there. The lower comparison in (MV.8) requires only that class, using its Green identity with $W$ and the two impedance fields. This proves (OM.1). In particular this observation is a lower bound for the **actual** recalculated objective, not the loss of a linearized trace.



# A real buried oscillation and its transverse datum for the actual intersection field

## RC1. Physical preparation and the claimed accuracy

Use the **initial finite members** of RA2 with the stronger comparison in MV2, before any reentrant restoration. In particular the true incoming plane is $e^{iz_{\rm phys}}$, the auxiliary intersection is $D=A\cap MA$, and the field $Y=Y_D$ in this chapter is the actual outgoing total for that plane. We move the buried wall and its mirror only. We do not retune the initial room spectrum or assert exact reentrant jets after this perturbation. All estimates below are for the true change of the field, with zero change of incident part.

Use the physical length variables of NS1,
$$
    u=(\rho-b-x_{\rm phys})/\sqrt2,\quad
    v=(\rho-b+x_{\rm phys})/\sqrt2,\quad
    \sigma=b\theta,\qquad
    r=-v>0,\quad u=f(r,\sigma)=B(-r,\sigma)
$$
on the buried graph, with fluid on the side $u>f$. Write $\widetilde Y=\sqrt{\rho/b}\,Y$ and identify its two real components in the fixed orthogonal coordinates given by a constant phase. Choose this phase so that $G_1>0$ on the entire circle, where $G$ is the corresponding leading pair from NS1. This choice is available on these particular members: the real linear normalization of F3, U2, FA2 gives the positive first component close to one after that normalization. Its first linear functional divided by its Euclidean length, with sign adjusted for the coordinate convention, gives the stated real projection. Use the orientation-preserving second projection. This changes no physical field. One can moreover use any such fixed phase on a selected arc if the controls are supported there.

Set $\eta=a^{D_0}$ with a fixed $D_0>1$ and $x=r/\eta$ in this chapter. On an enlargement of $1<x<2$ put
$$
 p=(p_1,p_2)=\partial_u\widetilde Y|_{u=f},\qquad
 \mu=p_2/p_1,\qquad \mu_0=G_2/G_1.
$$
All coefficients in the effective datum below use the **actual** $p$. In fixed scaled derivatives $\partial_x,\partial_\sigma$ we have
$$
 \begin{split}
 p&=rG-\tfrac1{12}r^3\mathcal L G+O(r^4),
               \qquad \mathcal L=1+1/(4b^2)+\partial_\sigma^2,\\
 \mu&=\mu_0+r^2\mu_2+O(r^3),\qquad
      \mu_2=-\tfrac1{12}\left(\mu_0''+2G_1'\mu_0'/G_1\right).
                                                               \tag{RC.1}
 \end{split}
$$
Indeed the volume comparison of MV2 holds on the larger vertex chart, and (RA.3)–(RA.5) give the physical field comparison there in energy up to $O(a^\infty)$. Ordinary homogeneous estimates on $c\eta$ balls at this wall, missing the other boundaries and the interface, give the comparison through any fixed order, losing only powers of $1/\eta$. The logarithm-free polynomial of NS2 has leading term $-Guv$, next particular term $(\mathcal L G)uv(u^2+v^2)/12$, with the side-correcting fourth cosine having no derivative on the straight ray. Its derivative displaced to the cubic graph adds only higher orders. This gives (RC.1), and in particular $p_1\ge c\eta$ on the working annulus. The comparison also bounds all the fixed field derivatives needed in its enlarged wall chart.

Let
$$
 g^{ij}=\operatorname{diag}(1,b^2/\rho^2),\quad
 v^i=g^{ij}f_j,\quad
 H=1+g^{ij} f_i f_j,\quad C=g^{ij}f_{ij},
 \qquad \rho=b+(u-r)/\sqrt2
$$
with the coefficients evaluated at the wall and indices in $(r,\sigma)$. Here $v^i$ denotes a tangential vector. Use ordinary coordinate gradient and divergence in $(r,\sigma)$.

Take a smooth real symmetric tensor with compact annular support
$$
              T=\begin{pmatrix} X(x,\sigma)&rU(x,\sigma)\\
                                  rU(x,\sigma)&D_1(x,\sigma)
                   \end{pmatrix},\quad 1<x<2.                   \tag{RC.2}
$$
Take $X,D_1$ nonnegative with smooth compactly supported square roots, and $U$ supported in a compact subset of their joint positivity region. Either diagonal entry may be identically zero when $U=0$. For $J$ symmetry use even diagonal root profiles and odd $U$. The entries and their square roots for the diagonal construction may be taken fixed in the scaled variables. A finite sum of squares on the diagonal is also allowed as explained below. Write
$$
       q=\eta^2 t,\qquad  \eta^{2B_0}\le t\le\eta^{B_0}.
$$

In addition allow the ordinary buried height
$$
            h_0=t L(x,\sigma)+q P(x,\sigma)
$$
with arbitrary fixed smooth real profiles compactly supported on $1<x<2$, even when $J$ symmetry is imposed. Either may be zero. No radial moments are required.

**Theorem RC.** For any prescribed finite error power $N>0$ and any prescribed finite order of small graph cost, choose a sufficiently large fixed $A_0$ and then $B_0$ sufficiently large. There are real smooth graph changes supported on this annulus with its mirror for which the following holds. In the original exterior of $D$ let $W$ be the outgoing solution of the homogeneous physical equation with **zero incident part** and with its weighted real pair of Dirichlet data on the two buried patches given by reflection of
$$
                \widetilde W|_I
                    = -h_0p + q\left(0,\frac1{H p_1}
                                  \operatorname{div}(p_1^2 T\nabla\mu)
                       \right),                                 \tag{RC.3}
$$
and zero elsewhere. Use the same orthogonal coordinates as above; the outgoing condition is imposed on the reconstructed complex field. There is a pullback of the changed physical exterior, identity off a pair of wall charts of transverse size $O(\eta)$ at distance $\ge c\eta$ from the exposed faces and the rim, such that
$$
          Y_{\rm new}^{\rm pull}-Y=W+W_{\rm loc}+E,\qquad
             \|E\|_{\mathcal X}=o(t\eta^N).                     \tag{RC.4}
$$
The norm is (RA.4) on the original finite member, allowing the displayed nonhomogeneous fields in the corresponding energy decomposition. The term $W_{\rm loc}$ is supported inside these same charts. In particular **off the charts** the physical difference from the single-response calculation (RC.3) has this error, including on $E$ of RA and across the exposed interface. The exponent $N$ can first be increased to absorb any prescribed finite losses from interior extraction on protected polynomial scales. We give the proof to retain the full transverse smallness after the genuine radiation inverse.

On the annulus the second entry of the **carrier term** in (RC.3), before adding $-h_0p$, is
$$
 \begin{split}
 t\eta^3 x G_1 \bigg[&
        (3+x\partial_x)(2\mu_2 X+\mu_0' U)
          +G_1^{-2}\partial_\sigma(G_1^2 D_1\mu_0')\bigg]
                                 +O(t\eta^4).                   \tag{RC.5}
 \end{split}
$$
This follows by (RC.1), $H=1+O(r^4)$ and the two coordinate derivatives of the divergence. In particular the sign of the differential term in (RC.3) is positive. The $O(t\eta^4)$ in (RC.5) is a lower-order part of the input and is **not** counted as the arbitrarily small error in (RC.4).

## RC2. Shape expansion with a uniform physical remainder

Use (RA.4)–(RA.5) on the initial rooms in the mirror-even space with the true outgoing sphere operator. The local energy on the enlarged chart is controlled uniformly by $\mathcal X$ since it lies in $V_{3a/4}$. The MV2 preparation also gives the corresponding bound on its shrinking exposed collar. Extend a graph change $h$ vertically by moving $u$ by $h(r,\sigma)\chi((u-f)/\eta)$ and reflecting. Here $\chi$ is one near zero and supported in a sufficiently short fixed interval. Write
$$
          d(h)=C(\|\nabla h\|_\infty+\eta^{-1}\|h\|_\infty).
$$
The chart change in first-order norm is bounded by $d(h)$; it misses the exposed faces and rim. There is no spectral retuning. The form perturbation from $\mathcal X$ to its dual is $O(d(h))$ by this local energy bound and supported off the sphere. The inverse and total solution on the reference truncation are analytic with uniform bounds in this norm for small complex perturbations by (RA.5) and the initial comparison there. All local conjugations are by a fixed smooth positive weight.

Use a sum $h=F+h_{\rm av}+h_0$, with $F$ the oscillation and $h_{\rm av}$ a mean correction. Retain the linear terms in all three and the pure quadratic coefficient of $F$ in the material solution. For $d_0=d(h_{\rm av})+d(h_0)$ Cauchy's estimate bounds the remainder in $\mathcal X$ by
$$
                C\{d(F)^3+d(F)d_0+d_0^2\}.                      \tag{RC.6}
$$
The Eulerian coefficients are the corresponding variations at fixed physical points. Their differences from the material coefficients consist of transport terms supported only on the chart extensions. For instance the second coefficient for $F$ differs by first transport of its first Eulerian response and half the second derivative of the initial field on the chart vector twice. This follows by the chain rule on the smooth wall patches, with ordinary smooth estimates for each fixed scale. Off these charts the coefficients are identical. Differentiating on interior tests gives homogeneous equations in the original fluid and zero incident part. These statements also apply to the weighted solutions with the weight evaluated at the actual physical point.

Write $V_1,V_2$ for the weighted Eulerian **coefficients** of the parameter and its square for $F$. On the buried wall,
$$
          V_1=-F p,\qquad
          V_2=-F\partial_u V_1-\tfrac12 F^2\partial_u^2\widetilde Y .
$$
The other linear terms have boundary values $-(h_{\rm av}+h_0)p$. The operator for the weighted fields is
$$
      \partial_u^2+\partial_r^2+1+(4\rho^2)^{-1}
                                         +(b^2/\rho^2)\partial_\sigma^2 .
$$
Its increasing inward conormal for the graph in $dr\,d\sigma$ measure is $\mathcal N=H\partial_u-v^i\partial_i$ with the last derivatives on the trace. Differentiating the zero trace twice and using the equation gives $H\partial_u^2\widetilde Y=C p+2v^i\partial_i p$. Therefore
$$
 H V_2=F\mathcal N(Fp)+F(v\cdot\nabla F)p-\tfrac12 C F^2p ,     \tag{RC.7}
$$
where $\mathcal N(Fp)$ is the actual conormal of the solution with sign opposite to $V_1$. Terms with $F^2 v\cdot\nabla p$ cancel. No free-field derivative relation has been imposed on the physical solution.

## RC3. Oscillatory extensions and actual inverse estimates

Take $\lambda b$ an integer nearest $b\eta^{-A_0}$, so $\lambda\asymp\eta^{-A_0}$. Use the covectors
$$
        \xi=(1,0),(0,1),(1,1),(1,-1)
$$
on $(r,\sigma)$ and, if needed, positive integer multiples of them, with no repetitions up to sign. Define
$$
 \ell(\xi)=\sqrt{H g^{ij}\xi_i\xi_j-(v\cdot\xi)^2},\qquad
 F=2\sqrt{q\lambda}\sum_j A_j(r/\eta,\sigma)
                      \cos(\lambda\xi_j\cdot(r,\sigma)).         \tag{RC.8}
$$
Choose the real smooth amplitudes with uniformly bounded fixed scaled derivatives on a compact subinterval of $(1,2)$ so that
$$
                    \sum_j A_j^2\ell_{\xi\xi}(\xi_j)=T.          \tag{RC.9}
$$
Indeed the Hessian in the covector has kernel the covector direction and is positive in the transverse direction. The two coordinate Hessians give independent diagonal entries. The other two Hessians have opposite nonzero mixed entries $h_\pm$ by their Euclidean limits. Take a small square bump positive throughout the support of $U$ and compactly supported where both diagonal entries are positive. Divide it by $|h_\pm|$ in the respective mixed weights and add $rU/(2h_\pm)$. The combined mixed entry is exactly $rU$ and the remaining diagonal entries are still positive where changed for small $\eta$. Fill them by the two coordinate waves. Smooth roots follow from strict margins on supports of adjustments and the given smooth roots elsewhere. For multiple diagonal squares one uses integer multiples of the coordinate covectors and rescales by their fixed Hessian factors, distributing the adjustment by a common smooth factor where the sum is positive. When $U=0$ only diagonal waves are needed. For reflection use symmetric cutoffs and the specified even roots, interchanging the two mixed carriers. 

We give the local series for the conormal of a boundary input $e^{i\lambda\xi\cdot(r,\sigma)}d$. Put $y=u-f$ and $z=\lambda y$. Use the extension
$$
 e^{i\lambda\xi\cdot(r,\sigma)}e^{-\beta z}
       \sum_{j=0}^J\lambda^{-j} U_j(z,r,\sigma),\qquad
                   \beta=(\ell(\xi)-i v\cdot\xi)/H .
$$
The leading normal polynomial after removing the tangential exponential is $H\partial_z^2-2i(v\cdot\xi)\partial_z-g^{ij}\xi_i\xi_j$. Conjugation by the decay gives $H\partial_z^2-2\ell(\xi)\partial_z$. Set $U_0=d$ and invert this last operator successively on polynomials, with value zero at zero for each correction. This is invertible by descending coefficients. The sources are polynomials by Taylor expansion of the normal coefficients at $y=0$ and differentiation of the decay. At frequency loss $j$ at most $j$ extra derivatives fall on the tangential amplitude. The conormal after removing the exponential is therefore
$$
   \sum_{j=0}^J\lambda^{1-j}N_j(\xi)d,\qquad
   N_0=-\ell,\quad
   N_1=i\ell_{\xi_i}\partial_i+\text{order zero},\quad
   N_2=\tfrac12\ell_{\xi_i\xi_k}\partial_i\partial_k
                                            +\text{lower orders}. \tag{RC.10}
$$
For the principal symbols substitute an additional tangential exponential of fixed covector $\zeta$ into $d$ and compare the highest degree in $\zeta$ with the construction for $\xi+\zeta/\lambda$ on a constant amplitude. Uniqueness of the polynomial recursion gives the Taylor coefficients of $-\ell(\xi+\zeta/\lambda)$ at these orders.

Cut off at a small fixed multiple of $\eta$ in $y$, remaining wholly in the stated charts. For amplitudes bounded in scaled derivatives by $C_j\eta^{-M}$, the resulting volume error through fixed derivative order $k$ is at most
$$
          C_{J,k}\lambda^{1-J+k}\eta^{-M-J-2-k}
$$
plus an exponentially small cutoff term with a fixed polynomial factor. Indeed the uncancelled terms start at $\lambda^{1-J}$, with at most $J+2$ tangential derivatives and an extra $k$ for the norm. Polynomial factors in $z$ multiplying the exponential are bounded by a constant times a smaller exponential, including in the Taylor remainders. This proves the bound also for the actual smooth metric, with coefficient derivatives bounded in the initial collars. Taking $A_0>1$ it can be made $O(\eta^{K})$ for any preassigned fixed $K$, by increasing $J$. The use of $d$ here includes the actual coordinate derivatives $p$ of (RC.1), for which the required finite bounds hold by MV2.

Reflect, remove the weight and extend by zero, keeping the exact boundary trace. The residual has the same smallness in $\mathcal X'$ because tests have uniformly bounded local energy on these patches. Thus the true solution differs in $\mathcal X$ by $O(\eta^{K})$ by (RA.5). Its conormal error through any prescribed finite number of derivatives on the enlarged annular patch has the same arbitrarily high fixed accuracy after increasing $K$ first. For this, use the zero boundary value of the error and the residual estimate just given on ordinary balls of radius comparable to $\eta$, wholly away from the other walls. Local scaled elliptic estimates cost fixed powers of $1/\eta$ only. This proves that replacing the local calculation by the radiating solution creates no hidden large-mode term. In particular the first oscillatory response itself can be subtracted as a field supported on the buried charts, up to the indicated arbitrary accuracy.

## RC4. Separation of the effective boundary value

Insert (RC.10) in (RC.7). Terms in products with nonzero covector have a phase from the finite set $\pm \xi_j\pm\xi_k$. Apply RC3 once more to their boundary values (after division by $H$), using these nonzero covectors and their product amplitudes. These amplitudes and every fixed scaled derivative have a fixed polynomial cost, since the powers for $j\ge3$ are decreasing after the scaled derivative losses. Thus the corresponding fields too can be localized to the buried patches up to arbitrary prescribed accuracy in $\mathcal X$. In using the first conormal expansion in these products, choose its accuracy large enough for multiplication by $F$ in one boundary derivative and for a simple boundary lift. One may first retain its finite series and estimate the difference in one differentiated boundary norm, and then extend the explicit terms. There is no need to extend the difference by another asymptotic series.

Terms with zero covector come only from the two opposite phases of the same carrier. In $F\mathcal N(Fp)$ they have factors
$$
            q\lambda^{2-j} A_l
                 \big[N_j(\xi_l)+N_j(-\xi_l)\big](A_l p).
$$
At $j=0$ these are scalar multiples of the pair. At $j=1$ the first derivatives cancel between the two phases. At $j=2$ the principal tensor after taking out $q$ is (RC.9). The differential expression at that order is $\operatorname{div}(T\nabla\,\cdot\,)$ plus a scalar multiplier. Here is the verification of the first-order part. Apply the bilinear Green identity to two local extensions with opposite phases and arbitrary fixed smooth amplitudes in an interior graph patch. The residual can be made smaller than any prescribed power of $1/\lambda$ for a fixed patch. Comparing the coefficient at each power gives that $N_j(\xi)$ and $N_j(-\xi)$ are formal transposes for $dr\,d\sigma$. This local identity holds for every smooth amplitude and so also at the scaled profiles used here. The sum sandwiched by the amplitudes is formally symmetric. Subtracting its divergence form with the same principal tensor leaves order at most one, and a formally symmetric scalar operator of order at most one is a multiplication. The coefficients in the opposite-phase sum are real by conjugation of the local equations. This argument is purely local and does not claim that the outgoing map is real.

Include the scalar contributions of the last two terms of (RC.7), and write the net multiplier through $j=2$ after taking out $q$ as $\mathcal C$. Equivalently take the zero-phase terms of (RC.7) with (RC.10) through $j=2$, applied to the scalar input $p=1$, and divide by $q$. The retained nonoscillatory quadratic **boundary value** is
$$
                   \frac{q}{H}
                      \{\mathcal C p+\operatorname{div}(T\nabla p)\}.
$$
The multiplier has cost $O(\lambda^2)$ in any fixed scaled derivatives for $A_0>2$. All the terms $j\ge3$ omitted **at zero phase** have boundary size at most $C q\lambda^{-1}\eta^{-2}$ in any prescribed fixed scaled derivative order. Indeed their terms cost $C q\lambda^{2-j}\eta^{1-j}$ by the tangential count and the $O(\eta)$ bounds on $p$ in those derivatives, with ratio $\lambda^{-1}\eta^{-1}$ at each further power. This estimate does not rely on any vanishing moment.

Choose the real mean graph change
$$
                  h_{\rm av}=
                  \frac{q}{H}\left[
                      \mathcal C+\frac{\operatorname{div}(T\nabla p_1)}{p_1}
                                    \right].                     \tag{RC.11}
$$
It is smooth with the required support, since $p_1\ge c\eta$ there. Adding its linear boundary value cancels the full first component, while the other component left by the differential term is precisely
$$
 \frac{q}{H}
 \big\{\operatorname{div}(T\nabla p_2)-
                 \mu\operatorname{div}(T\nabla p_1)\big\}
           =\frac{q}{H p_1}\operatorname{div}(p_1^2T\nabla\mu).
$$
This proves (RC.3) including the ordinary linear addition from $h_0$.


## RC5. Powers, admissibility and scope

A boundary value of size $e$ in scaled first derivatives, supported on the annulus, lifts on a chart of thickness comparable to $\eta$ with $H^1$ norm $O(e)$: the two transverse variables give volume $O(\eta^2)$, and the derivative costs at most $\eta^{-1}$. Its form residual is $O(e)$ in $\mathcal X'$ by the local energy control. Thus its true outgoing extension has $\mathcal X$ norm at most $Ce$ by (RA.5). This applies in particular to the omitted zero-phase terms with $e=C q\lambda^{-1}\eta^{-2}=O(t\eta^{A_0})$. All other local expansion errors can be made smaller than $\eta^{2B_0+N+1}$ after their fixed polynomial losses, as $J$ and the subsequent extension orders can be chosen after $A_0,B_0,N$. The lower end of the allowed $t$ range then suffices.

For instance fix $A_0>N+10$. The chart costs satisfy
$$
       d(F)\le C\sqrt t\,\eta^{1-3A_0/2},\qquad
       d_0\le C t\,\eta^{1-2A_0}.
$$
For the second bound use (RC.11) and the height $h_0$, with $A_0>2$. In (RC.6) the ratios to $t$ are consequently bounded by a constant times
$$
  \sqrt t\,\eta^{3-9A_0/2}
       +\sqrt t\,\eta^{2-7A_0/2}
       +t\eta^{2-4A_0}.
$$
Choosing $B_0> 12A_0+4N+20$ makes these $o(\eta^N)$. Increasing $B_0$ further allows any preassigned power of smallness of the graph in any preassigned finite order $k$: the carrier has cost at most $C_k\sqrt t\,\eta^{1-A_0(k+1/2)}$ in that order, and the mean and ordinary heights at most $C_k t(\eta^{2-2A_0-k}+\eta^{-k})$. The choice can be made uniform on the stated interval in $t$. In particular the two boundary charts remain embedded and strictly ordered, with a small displacement compared to $\eta$, unchanged near the seam. The support is disjoint from all internal passages. The reference material and individual exterior topology are preserved by the local graph diffeomorphisms, and the positive nonsymmetric volume lower bound persists.

Gather the localized oscillatory extensions and the chart transport terms of RC2 into $W_{\rm loc}$, expressed in the original unweighted variables. The remaining Eulerian solution is the real physical response (RC.3), plus the errors estimated above, and the material remainder satisfies (RC.6). This proves (RC.4). In particular on any part of the exposed observation region at a polynomial distance from these supports and from the physical walls, fixed derivatives of the error can be estimated by the interior equation and the same power allowances using the protected local energy norm. No interface is added at $\Sigma$. The term (RC.3) is an effective boundary response in the perturbation calculation, not an imposed physical source on the new material. Only the real heights (RC.8), (RC.11) and $h_0$ are implemented.


## OM6. Physical joint exclusion

Use RC on the MV2 **initial** finite members. Fix smooth compact profiles on $1<x<2$ for an ordinary component $tL$, its optional $t\eta^2 P$ correction and the tensor
$$
                  \begin{pmatrix}X&r U\\r U&D_1\end{pmatrix}
$$
of (RC.2) with the RC support and square-root conditions. Here $X,U,D_1$ denote tensor profiles, not meridian coordinates. Choose the constant phase for $G_1>0$ as in RC1. Use $\eta=a^D$, $D>4$, and the actual RC oscillations and mean subtraction with error power, say, $N=12$, enlarging the prescribed finite-order protection and $B_0$ if needed for MV4. Allow the whole range $\eta^{2B_0}\le t\le\eta^{B_0}$.

**Theorem OC.** If $L$ or either diagonal tensor entry is nonzero, (OM.1) holds for every sufficiently late member uniformly in this range, after **both** components of the motion. This includes ordinary velocities without oscillation, pure carriers with their real compensating mean, and both together, with no imposed measured mismatch or radial moment. If only $P$ is nonzero apply the ordinary result at height scale $t\eta^2$ instead. The conclusion is local in the allowed outer graph neighborhood and with fixed scaled profiles. The small positive bound is not a universal lower bound across these choices.

Indeed (RC.3) divided by $t\eta$ has exactly (OM.2) by (RC.1) and (RC.5). The isolated $P$ term adds a real multiple of $G$ in $B_c$ and disappears from $R$. In the notation of OM1 one has $G_1^2\mu_0'=\omega$ and $2 G_1^2\mu_2=-\omega'/6$, so the actual transverse input is
$$
        R=x\left[(3+x\partial_x)
                       \big(-\tfrac16\omega' X+\omega U\big)
                               +\partial_\sigma(\omega D_1)\right].
                                                               \tag{OM.11}
$$
The errors are controlled in scaled $C^1$ by RC1. Off the source supports, interior ball estimates on the remainder of (RC.4) give (OM.3) with room to spare. The physical chart bounds and simultaneous outgoing comparison are those in RC2–RC5. In particular no second wave was superposed. The proof of OM uses only the indicated physical outputs and works on any sequence in the range of $t$, giving uniformity by contradiction.

If (OM.9) holds, already the first of these moments at a simple zero of $\omega$ requires
$$
         0=\omega'\int_0^\infty x^3 (X/6+D_1)\,dx
$$
there. The full test does not require the tensor to touch either zero. Indeed (OM.9) gives $R\equiv0$. Multiply (OM.11) by $x$ and integrate in $x$. The radial divergence term vanishes exactly, giving $\partial_\sigma(\omega\int x^2D_1\,dx)=0$. The constant is zero at a zero of $\omega$. Nonnegativity forces $D_1=0$ first away from the zeros and then everywhere. Hence $U=0$ by the support condition. Compact radial support now forces $\omega' X=0$ by (OM.11). The real angular coefficient $\omega$ is analytic by FA2 and is not constant, so $\omega'$ is nonzero on a dense set. This proves $X=0$. OM4 then forces $L=0$. Thus even if the velocity and the oscillatory response are selected jointly to cancel many finite observations, no nontrivial fixed profiles of this form cancel the entire leading transverse signal.

All real mirror motions here are small supported diffeomorphisms of the actual smooth walls, including on the side where the envelope changes. At the seam the buried motions vanish in a neighborhood and the exposed graphs join flatly. Directed normals in (OM.4) and (RC.3) are coordinate derivatives for the specified height on the buried graph and derivatives from the room into the exterior at the observation. The conclusion is a test on finite, legal, one-room materials; it does not rule out other single-scale mechanisms, escaping profiles, multiscale compensation or other envelopes. Smoothness of a putative limiting material alone has not supplied a first nonzero fixed profile in this class.


# Crossing the fixed-profile obstruction with nonvanishing inputs at many scales

## LG1. Result

Use the actual MV2 initial sequence, the motions and conventions of OM and the realized carriers RC. We use the single prescribed wave $e^{iz_{\rm phys}}$, including in the true moving pressure experiment. Write $\eta=a^D$, $D>4$ as there. For fixed smooth profiles of compact support in $0<x<\infty$ the RC and OM arguments work on any fixed larger annulus, by the same proof with constants depending on the two radii. The changes in constants enter before the choice of sufficiently small $a$. No observation is added in the following statement.

**Theorem LG.** There are finite actual members with smooth real motions at a sequence of scales $\eta\downarrow0$, strengths $t>0$ tending to zero and exposed heights $h$ in the MV4 neighborhood, with
$$
    \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
       0<\Phi_{\rm new}(h)=o(t^2\eta^7).                          \tag{LG.1}
$$
Here the first loss is at the perturbed buried arm before changing the exposed face. The closed joins, connectedness and positive volume margin hold on all members. The changes can tend to zero in every fixed smooth norm. The height used to pass from the first to the second experiment has fixed-order costs
$$
                   \|h\|_{C^k}\le C_k t\eta^{-k}.
                                                               \tag{LG.2}
$$
Along the diagonal the rescaled ordinary input $F$ and the rescaled transverse input $R$ of (OM.11) both converge to **nonzero** profiles in every fixed derivative norm with every fixed power weight in $x$ at both ends. Moreover, if either mechanism is taken alone (including its own real compensation for the carrier), every exposed graph in that neighborhood has loss at least $c t^2\eta^7$ for a constant $c>0$ common to the sequence. Thus the gain in (LG.1) comes from actual interaction of two mechanisms. Neither mechanism has been scaled away in the limiting comparison. No uniform bound on the outer-to-inner radius ratio in the scaled inputs is imposed. The geometry together with $t,\eta$ can depend on the truncation order.

The proof first cancels the full transverse symbol, then realizes finite truncations. At no stage are the incoming plane or the coefficient in the impedance adjusted to improve the comparison. The result does not give a single geometry where the residual is zero.

## LG2. Exact transport cancellation on the logarithmic line

Use the Mellin transform of OM4 and write $y=\log x$. A rapidly decreasing profile here will mean smooth with **all** fixed derivatives decreasing faster than every power of $x$ and $1/x$ at infinity and zero respectively. Products by fixed powers, including powers lost in changing between $x$ and $y$ derivatives, preserve this class. We use the convention
$$
 \widehat H(z)=e^{z^2},\qquad
               H(e^y)=\frac1{2\sqrt\pi}e^{-y^2/4}.
$$
This letter denotes a profile, not the imaginary impedance. For the ordinary perturbation take
$$
  \widehat F(z,\sigma)=\omega^2(\sigma) f(z),\qquad
           f(z)=-\tfrac32\cos(3\pi z/4)\, e^{z^2}.
$$
Write $A_z=A_z(\pi/2)$ when the angular argument is omitted. Direct trigonometry gives the meromorphic identity
$$
       -\frac{m(z)}{A_{z+2}}
        =\frac{1+A_z}{6(z+1)},\qquad
       A_z=\frac1{2\cos(\pi z/2)-1}.
$$
Define
$$
       p(z)=\frac{(1+A_z) f(z)}{6(z+1)}
       =-\frac{\cos(\pi z/2)\cos(\pi z/4)}{2(z+1)}\,e^{z^2},
 \qquad V(z)=\frac{e^{z^2}+6p(z)}{z+4}.
$$
The zeros in the numerators remove the apparent poles at $-1,-4$ respectively. In particular $p(-4)=-e^{16}/6$. Every function so far after these removals has Gaussian decrease on each bounded vertical strip, allowing polynomial and exponential factors in $|\Im z|$. Inversion on the imaginary axis and shifting to arbitrary vertical lines thus give real rapidly decreasing profiles with those transforms, by conjugation symmetry and Fourier inversion.

The limiting diagonal and mixed entries in the conventions of (RC.2) are specified by
$$
       X=D_1=x\,\omega^2 H,\qquad
      \widehat{U/x}(z,\sigma)=\omega\omega'\,\frac{z-14}{6} V(z).
                                                               \tag{LG.3}
$$
In particular both diagonal entries are nonnegative. We do not assume unrestricted realization of the limiting tensor: the off-diagonal coefficient need not be bounded relative to the two diagonal entries at a zero of $\omega$. Finite positive realizations are supplied below.

For (OM.11), because $x^{-2}R$ has the factor $x^{-1}$ on the right, the radial derivative $3+x\partial_x$ becomes $z+4$ acting on the transforms of $X/x,U/x$. Substitution gives
$$
 \begin{split}
      \widehat R(z+2)
        &=\omega^2\omega'\left(-\frac{z+4}{6}e^{z^2}
            +(z+4)\frac{z-14}6 V(z)+3 e^{z^2}\right)\\
        &=(z-14)\omega^2\omega' p(z),\\
   (z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F
        &=(z-14)\omega^2\omega' f(z).
 \end{split}
$$
Consequently the **entire bracket of (OM.8)** is zero as a meromorphic identity. Both terms are nonzero functions. The negative odd evaluations still annihilate the full moment list (OM.9), which now does not force $R$ to vanish. This construction uses oscillation in the logarithmic radius, not a finite-mode pressure prescription.

## LG3. Finite truncations and the full strip solution

Write $P_F$ as in OM3. For a sequence indexed by $j$ truncate the scalar radial part of $F$ smoothly to $|y|<j+1$, equal to the original for $|y|<j$. Restore exactly the finitely many moments
$$
              \widehat F(\pm 2(2l+1)/3,\sigma)=0
     \quad\left(0\le l,\ 2(2l+1)/3\le 24+j\right) .                \tag{LG.4}
$$
They vanish in the original by the cosine. For this increasing list use a truncation radius $J_j\ge j$ in place of $j$ in the radial cutoff for $F$ only, determined after fixing the list. Restore the scalar part before multiplication by $\omega^2$. For each fixed list smooth compactly supported duals in $|y|<1$ exist because the distinct real exponentials are independent on every interval (use their weighted Gram matrix). For each fixed list the coefficients tend to zero with every exponential rate as $J_j$ increases. Take $J_j$ large enough for the correction and truncation error to be below $2^{-j}$ through all derivative and exponential weight orders up to $j$ (also including order 25). Thus $F_j$ converges in all the stated norms. Let $\chi_j$ be a smooth nonnegative cutoff equal to one on $|y|\le j+2$ with support in $|y|<j+3$ and bounded fixed derivatives. Use
$$
 X_j=D_{1,j}=x(\omega^2+j^{-2})H\chi_j^2
$$
and truncate $U$ in $|y|<j+1$, unchanged on $|y|\le j$. These data have the required even and odd parities, smooth diagonal square roots and strict margins on the support of the mixed terms for each fixed $j$. The square roots of $\omega^2+j^{-2}$ need not have uniform high derivatives, which is allowed here. By RC each truncation can be implemented for sufficiently small $\eta$ by a real carrier with its own real mean. Take the additional ordinary $P$ height of RC to be zero. Thus the profiles $B_{c,j}$ of OM2 have zero first component and $G_1 B_{c,j,2}=R_j$, the quantity from (OM.11). They converge with the same weighted bounds to $B_c=(0,R/G_1)$.

We specify an actual limiting observation without annihilating it by $J$. Use either both truncated profiles or their separate versions. Omit the subscript $j$ temporarily. In the infinite strip solve
$$
 \begin{split}
  \mathcal D P_F&=0,\qquad P_F|_{\rm sides}=F,\\
  \mathcal D Q&=-x^2\{\mathcal L(G P_F)+G\mathcal K P_F\},\\
  Q|_{\rm sides}&=-\tfrac1{12}x^2(\mathcal L G)F+B_c ,
 \end{split}                                                    \tag{LG.5}
$$
where $\mathcal K=-3 B_3\{\partial_{Z_1}(x^2\partial_{Z_2})+\partial_{Z_2}(x^2\partial_{Z_1})\}$ as in OM3. Here $Q$ is a complex profile, distinct from the room of the physical notation. In this proof subscript-free equations for the limit use the same definitions without truncation.

The unique finite-energy solutions satisfy
$$
         P_F=O(e^{-20|y|}),\qquad Q=O(e^{-2|y|/3})                \tag{LG.6}
$$
including each fixed set of derivatives in $y,\phi,\sigma$. They converge in these weighted bounds to the corresponding limits. For $P_F$ use the transform $A_z(\phi)\widehat F(z)$, shifting to $\Re z=\pm20$ by (LG.4). On fixed vertical strips the input transforms converge with all required polynomial weights in $\Im z$ by integration by parts and the exponential bounds for every fixed weight. At removable poles one can use small circles. The ratio of cosines and its derivatives in $\phi$ have polynomial bounds at large imaginary part uniformly on the closed strip of $\phi$. For $Q$ lift its smooth side data by linear interpolation in $\phi$. The lift and the remaining right hand side decay faster than $e^{-10|y|}$ with all fixed derivatives. The sine expansion for the zero-side problem gives the second estimate by convolution with $-e^{-\mu_l|y|}/(2\mu_l)$. For example the $L^2$ norm in $\phi$ is bounded by the convolution of $C e^{-2|y|/3}$ with the corresponding norm of the force by Parseval. This works also after fixed derivatives in $y,\sigma$ and for differences. The equation bounds two $\phi$ derivatives at a time, giving the full estimates by one-dimensional embedding and iteration. These arguments also give uniqueness by the strip energy test.

Define
$$
     T=\Im(\bar G Q)+\omega' x^2 P_F/12,\qquad T_o=T|_{\phi=\pi/2}.
$$
Its equation is (OM.6) with boundary values $R$. The transform of $T_o$ at $z+2$ for $\Re z=-2$ is exactly the bracket in (OM.8), **without the polynomial**, by the angular equation of OM4 and (LG.6). In (LG.5) the $\mathcal K$ term disappears in the imaginary pairing. By LG2 the limiting $T_o$ vanishes identically when both inputs are used. For each input alone its limiting $T_o$ is nonzero, since the corresponding term of the bracket is not identically zero. For either choice the convergence $T_{o,j}\to T_o$ holds in the full physical measure $dx\,d\sigma$ by (LG.6), since $dx=e^y dy$ and $2\cdot(2/3)>1$.

## LG4. Outgoing error on the whole face

Fix the truncation index $j$ for the moment. All estimates with a subscript $j$ take this limit first. Use the RC experiment, $N\ge12$, with $t=\eta^{B_*}$ at a sufficiently large fixed power for this index. Adapt the radial support constants of RC to the finite enlargement as in LG1. The following proof works unchanged with a single one of the inputs. On the full reference surface the physical difference in (RC.4) has the approximate value
$$
   (\rho/b)^{-1/2}t\eta\,\chi(r/a)
                      \big(GP_F+\eta^2 Q\big)_o                   \tag{LG.7}
$$
with error $o_j(t\eta^{7/2})$ in physical $L^2$. Here $\chi$ is a smooth cutoff equal to one for $r<c a/2$, zero outside $r<c a$, in a smaller tube than that of (OM.5). For subscript $o$ we always evaluate at $\phi=\pi/2$. The true initial total itself on this cut is $O(a^\infty)$ in the same norm by the initial energy comparison and its exterior trace. The local term of (RC.4) is absent throughout a fixed angular neighborhood of this ray. The trace error coming directly from the scaled norm in (RC.4) is bounded by the ordinary exterior trace estimate because the singular mode slots are zero on this face.

Here are details for $W$ in (RC.4). Make the approximation (LG.7) throughout the sector, not just on the ray. By (RC.1), (RC.5) the remaining side data have scaled first order bound $O_j(t\eta^4)$ including angular derivatives. They have a lift of energy $O_j(t\eta^4)$ next to the sides in fixed scaled annuli. This contributes at most that order to the energy dual by the uniform local estimate of RA. Work in the weighted variable, using smooth conjugation and the bounded Jacobian factor in tests. In the equation multiplied by $r^2$ the operator in the core is
$$
   \mathcal D+\eta^2 x^2(\mathcal L+\mathcal K)+\mathcal R .
$$
In cylindrical derivatives $\partial_y,\partial_\phi,\partial_\sigma$ through order two the term of degree two has coefficients $O(r^2)$ and the remainder has coefficients $O(r^3)$. Indeed the graph slopes at cubic order are $3B_3$ times the respective coordinate squares, with constant $B_3$. A transverse derivative costs $1/r$ and differentiation of those slopes costs one such power. Terms involving a derivative of $B$ in $\sigma$ have even higher order, and $b^2/\rho^2-1=O(r)$. This is the expansion in OM3.

Thus by (LG.5) the residual before differentiating the cutoff is bounded on $r<c a$ by
$$
 C_j t\big(\eta r^3 e^{-20|y|}+\eta^3 r^2 e^{-\nu|y|}\big),
                  \qquad \nu=2/3 .
$$
In the energy dual of (RA.5) we can take the $L^2(dy\,d\phi\,d\sigma)$ norm of this display. The multiplier $r^2$ cancels in the measure and the tests obey (OM.5) by side Poincaré. The two bounds are $O_j(t\eta^4)$ and $O_j(t\eta^3 a^2(\eta/a)^\nu)$ respectively. On the cutoff transition the extra cost is bounded by
$$
             C_j t\big(\eta(\eta/a)^{20}
                                 +\eta^3(\eta/a)^\nu\big)
                               =o_j(t\eta^{7/2})
$$
since $D>4$. All these calculations can be made off the vertex and passed to the limit by the displayed decay and the test energy estimate. The subtracted approximation has zero outgoing contribution outside the tube. Applying (RA.5) to the homogeneous-trace difference and taking the exterior trace proves the assertion.

## LG5. Removing the parallel response

Write
$$
    B_o=Q_o+x^2(\mathcal L G)P_{F,o}/12,\qquad
    \Pi B_o=G\,\Re(\bar G B_o)/|G|^2 .
$$
Then $\Im(\bar G B_o)=T_o$. Choose real cutoffs $\lambda_j(y)$ equal to one on $|y|\le j$, supported in $|y|<j+1$ with uniformly bounded fixed derivatives. Set
$$
 h=t\chi_*(r)\frac{P_{F,o}}x+
       t\eta^2\lambda_j(y)\frac{\Re(\bar G B_o)}{x |G|^2},          \tag{LG.8}
$$
a real normal height from the room into the exterior with its reflected copy. Here $\chi_*$ vanishes for $r\le\eta^2$, equals one for $2\eta^2\le r<c a/2$, and uses the same upper cutoff as (LG.7), with bounded derivatives in $\log r$. These are smooth changes flat at the join. They fit MV4 by choosing $B_*$ sufficiently large after fixing its neighborhood. The derivative of order $k$ of the first term is bounded by $C_k t\eta^{-k}$ for all sufficiently large $j$: shift to vertical lines of fixed real parts of absolute value greater than $k+2$, using (LG.4) for all sufficiently late $j$ and the uniform convergence argument of LG3. This absorbs powers at the lower cutoff too. The second term costs at most $C_{k,j}t\eta^{2-k}$, giving (LG.2) by taking $\eta$ small enough for the first $j$ orders.

Evaluate the new intersection total on this surface. This is precisely the same intersection solution as before applying (LG.8), since the motion changes the cut and leaves the intersection untouched. For $\eta^2\le r\le c a$ the old normal derivative in the weighted variable is
$$
         -rG+r^3\mathcal L G/12+O(r^4)+O(a^\infty).
$$
This follows by the polynomial comparison in OM2 with balls of radius comparable to $r$, and a sufficiently high fixed Taylor order. Losses on those balls are bounded by fixed powers of $\eta^{-1}$. The derivative of the physical change on this subcone is $O_j(t\eta^{-C})$ by (RC.4), the energy bound of (RA.5) for the lifted data of $W$ and interior estimates on those balls. The same reasoning bounds the second derivatives of the total by $O_j(\eta^{-C})$ throughout the short normal segments. Only a fixed finite exponent is needed, independent of the final large choice of $B_*$. Thus Taylor errors from the displacement and errors involving the change of derivative cost $O_j(t^2\eta^{-C'})$, negligible on increasing $B_*$. For the $O(r^4)$ term use (LG.6) with (LG.8) to obtain $O_j(t\eta^4)$ in $L^2(dx\,d\sigma)$. The uncovered part of $P_{F,o}$ at $x<2\eta$ is negligible even after multiplication by $\eta^{-2}$ by (LG.6).

Using the pulled area, with $dS/\eta\to dx\,d\sigma$ locally on the scaled chart since $\sigma$ is arclength, the resulting trace norms satisfy
$$
 \begin{split}
 \frac{\|Y_{\rm new}|_{\Sigma}\|_2}{t\eta^{3/2}}
         &\to \|G P_{F,o}\|_{L^2(dx\,d\sigma)},\\
 \frac{\|Y_{\rm new}|_{\Sigma_h}\|_2}{t\eta^{7/2}}
         &\to \|B_o-\lambda_j\Pi B_o\|_{L^2(dx\,d\sigma)} .
 \end{split}                                                     \tag{LG.9}
$$
Indeed the $-rG$ term cancels the leading trace, leaving precisely the displayed second-order coefficient. The chart factor and real conjugation tend uniformly to one on the shrinking tube. For tails use (LG.6), the global error in LG4 and dominated convergence. The actual loss on both surfaces satisfies (MV.8) uniformly as in OM5. In the upper inequality one may transfer the conormal by the same transpose on the energy trace, since the test after extension belongs to $H^1$ of the full boundary and the exterior conormal on these tests is bounded in $L^2$. This requires no smooth reentrant Taylor series of the altered total. Uniformity follows by making the chart and transported mode errors as small as needed for MV4–5, for each $j$ before taking the diagonal. This accounts for the changed exterior wave solution, conormal, area and impedance.

## LG6. Physical comparisons

With both inputs the second right hand norm in (LG.9) tends to zero as $j\to\infty$ by LG3, since $\Pi$ is a real orthogonal projection, the limiting transverse component vanishes, and the cutoff exhausts the line. The first right hand norm tends to a positive limit by the nonzero transform $A_z\widehat F$ on the observation ray. For either input alone fix a compact subinterval of $0<x<\infty$ witnessing the nonzero limiting $T_o$ of that input in $L^2$. For each fixed $j$, (LG.7) and (OM.10) on this interval give convergence of the locally minimized modulus divided by $t\eta^3$ in $L^2(dx\,d\sigma)$ to $|T_{o,j}|/|G|$. Indeed the error $o_j(t\eta^{7/2})$ in physical norm is $o_j(t\eta^3)$ in this scaled norm, while the terms parallel to $G$ disappear. The local derivative and Taylor control needed in OM5 holds as in LG5. Consequently for all sufficiently large $j$ and then small enough $a$, the lower bound for each separate input holds uniformly over the exposed height ball by the lower comparison (MV.8).

For each sufficiently large finite $j$ the combined inputs still have nonzero $F_j$ with compact radial support. By OM and RC, at sufficiently small $a$ the new loss is strictly positive throughout that ball. Choose $a$ from the initial sequence small enough for all the preceding estimates, errors tending to zero in (LG.9), and all graph changes tending to zero through the first $j$ orders by the RC choice of exponents. This diagonal selection proves LG. It neither takes a limit in an outgoing problem on a disconnected chamber nor supplies an unchanging initial geometry for infinitely many reductions. The two large losses removed in succession are the parallel term by (LG.8) and the leading transverse term by the noncompact-profile identity of LG2.


# The radial factor in the physical tensor bound

## RG1. A choice of the actual angular coefficient

Use RC and OM on the MV2 initial sequence, with PR and without the optional high-index end. We can and do require that on each open interval between consecutive zeros of
$$
          \omega(\sigma)=\Im(\bar G G'),\qquad \sigma=b\theta ,
$$
the function $|\omega|$ first increases strictly with positive derivative and then decreases strictly with negative derivative, with just one critical point. All the zeros of $\omega$ are simple. We check the simultaneous selection since two simple zeros alone would not imply the stated derivative signs.

In U2 use the two radius-twelve ends. First choose the separation large enough for U2 and PR3, and the product data and the local arc bump in U2. The normalized coefficient of F1, F3 before the seam corrections is as close to $(1,\cos\theta)$ as desired in $C^3_\theta$. Indeed (F.3) has error $O(b)$ in that norm for the disconnected exterior, by the background constant and linear terms with nonzero determinant in U2, and tube width is then taken sufficiently small at fixed $b$. The local inverse used after applying $T_b$ is uniformly bounded by F3 with this choice, as spelled out in U2. The $O(b)$ initial errors in the finite solve can thus be made small enough for any prescribed small tolerance on these three angular derivatives of the exterior coefficient. More explicitly in M3 the cost in any required finite low norm is at most $C N^L E_*$ at each step, with its sum as small as desired by taking the starting bandwidth large and the uniform W3 threshold before the final choice of $b$ and the tube radius, and the coefficient through these derivatives is continuous with uniform local bound under those changes by F1, F3 and the finite extraction E. For the following grades impose any summable list of additional tolerances on this finite set of derivatives by N5. PR3 uses the same ordering of small central scale followed by tube width and the same central corrections. For FA2 the exterior coefficient, in the now fixed normalization, can again be kept arbitrarily close by choosing the finite starting grade and approximation accuracy and protecting this finite list during the transfer. This uses the finite continuity in AS2 with the tolerance choices of AS4 and FA2, just as for preserving the strict PR margin.

The normalized coefficient is a **constant real nonsingular** transformation of the physical pair $G$ in RC1, including the nonzero scaling from the two length units and the sign in F1. Hence its determinant with its $\theta$ derivative is a nonzero constant times $\omega(b\theta)$. The normalized determinant is arbitrarily close to $-\sin\theta$ in $C^2_\theta$. Take disjoint fixed small neighborhoods of $0,\pi$ and of $\pi/2,3\pi/2$. Near the former the determinant has derivative of fixed nonzero sign and vanishes at the center by evenness of the pair. Near the latter its derivative has opposite signs at the ends and its second derivative has fixed nonzero sign. On the remaining closed arcs use the uniform nonvanishing margins of the sine and cosine. This proves the selection. The layer choice and all MV2 passage insertions leave this exterior, its incident plane and $G$ fixed. No physical lower bound uniform in $b$ is invoked.

## RG2. Exact profile obstruction

Use real smooth profiles $F,X,D_1,U$ on $0<x<\infty$ times the arclength circle, rapidly decreasing as in LG2, meaning with all their fixed $x,\sigma$ derivatives after multiplication by any fixed positive or negative power of $x$. The hypothesis includes compactly supported profiles. Define
$$
  R=x\left[(3+x\partial_x)(-\omega' X/6+\omega U)
                                  +\partial_\sigma(\omega D_1)\right].
                                                               \tag{RG.1}
$$
This is exactly (OM.11). The question here is cancellation of the limiting symbol (OM.8) on the full logarithmic line. As there, $\widehat H(z)=\int_0^\infty x^{-z}H(x)\,dx/x$. We retain the radial factor of the **physical** tensor from (RC.2).

**Theorem RG.** Suppose $X,D_1\ge0$ and for some single number $\delta>0$,
$$
                  |\delta x U|\le\sqrt{X D_1}
                      \quad\text{everywhere}.                   \tag{RG.2}
$$
Then the meromorphic identity
$$
 m(z)\left((z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F\right)
             + A_{z+2}(\pi/2)\widehat R(z+2)=0                    \tag{RG.3}
$$
forces $X=D_1=U=F=0$. Here $m,A$ are exactly those of OM4. In particular one cannot give the exact LG cancellation profiles a single positive admissible value of $\eta$ in the inequality $|rU|\le\sqrt{XD_1}$, $r=\eta x$. There is no uniform upper or lower cutoff in $x$ in the theorem. The conclusion also holds with the stronger requirement for small $x$ of a bounded ratio $|U|/\sqrt{X D_1}$ alone, imposed globally with $U=0$ on the vanishing set, as detailed below.

## RG3. Propagating all odd moments

Write $X_n,D_n^*,U_n$ for the moments $\int_0^\infty x^n H(x,\sigma)\,dx$ of $X,D_1,U$ respectively. The star distinguishes a moment from the profile. For $z=-5-2j$ with $j\ge0$, $m(z)=0$ and $A_{z+2}(\pi/2)=-1$. Consequently $\int x^{2+2j}R\,dx=0$. Integration by parts in (RG.1) gives
$$
       (\omega D_n^*)'=(n-2)\left(\omega U_n-\frac{\omega'}6 X_n\right),
             \qquad n=3,5,7,\ldots .                            \tag{RG.4}
$$
All the operations on each fixed moment are justified by rapid decrease. We make no assumption of determinacy of these moments on the whole half-line.

Move from either endpoint of one of the open intervals of RG1 to its unique interior maximum of $|\omega|$. Denote the distance traveled by $s$ and put $w(s)=|\omega|$. Thus $w(0)=0$, $w>0$ for $s>0$, and $\dot w>0$ up to but excluding the maximum. In (RG.4) expressed with $s,w$, the moment $U_n$ is multiplied by the orientation sign of this parametrization. By Cauchy–Schwarz and (RG.2),
$$
        |U_n|\le \delta^{-1}\sqrt{X_n D_{n-2}^*}.
$$
Writing $H_n=wD_n^*$, completion of a square gives
$$
     \dot H_n+\frac{n-2}{12}\dot w X_n
           \le \frac{3(n-2)}{\delta^2}\frac{w}{\dot w}\,H_{n-2}.
                                                               \tag{RG.5}
$$
Indeed the product term before completing the square is bounded by $w\sqrt{X_n D_{n-2}^*}/\delta$. This is the step in which a bound solely on $|rU|$ loses two powers of $x$.

Fix a closed segment $0\le s\le L$ short of the maximum. Write
$$
       M=\sup_{[0,L]} H_1,\qquad
       B(s)=\int_0^s \frac{3}{\delta^2}\frac{w(v)}{\dot w(v)}\,dv .
$$
The quantities are finite. All $H_n(0)=0$ and $H_n\ge0$. From (RG.5) and integration, for $k\ge1$,
$$
 H_{2k+1}(s)+\frac{2k-1}{12}\int_0^s\dot w X_{2k+1}\,dv
       \le M\,\frac{(2k-1)!!}{k!}B(s)^k
       \le M(2B(L))^k .                                         \tag{RG.6}
$$
For the induction insert the preceding upper bound for $H_{2k-1}$ alone, and integrate $B^{k-1}\dot B$ to get $B^k/k$. The last inequality follows factor by factor.

Both $D_1$ and $X$ now vanish whenever $0<s<L$ and $x>\sqrt{2B(L)}$. For $D_1$ use the first term of (RG.6) at each fixed such $s$. Positive mass on any compact subinterval of that radial range would give a strictly larger exponential base. For $X$ use the second term at $s=L$, since $\dot w>0$ on the segment and a positive value gives positive mass on a small rectangle. These arguments include $M=0$. Then $U$ also vanishes in the open region by (RG.2). Consequently $R(\cdot,\sigma)$ at every interior angle of the segment is supported in the same bounded radial interval down to zero, including after the angular derivative in (RG.1).

With the remaining possibility of support reaching zero, use the measure $x^2 R(x,\sigma)\,dx$ on $[0,\sqrt{2B(L)}]$. All its integrals against polynomials in $x^2$ vanish by (RG.4) or the preceding moments. Those polynomials are dense in the continuous functions by the one-to-one change $x\mapsto x^2$ on this closed interval. Hence $R$ vanishes for every positive $x$ at those angles. Let $L$ increase toward the maximum, and repeat from the other endpoint. RG1 and continuity give $R=0$ everywhere, even though the bounds $B(L)$ need not stay finite at the maxima.

## RG4. The remaining profiles and scope

Integrate (RG.1) multiplied by $x$ in $x$. The radial term integrates to zero, so
$$
                  \partial_\sigma(\omega D_2^*)=0 .
$$
The constant vanishes at the zeros of $\omega$. By nonnegativity and continuity $D_1=0$, and then $U=0$. The remaining term gives $(3+x\partial_x)(\omega' X)=0$. Rapid decrease and the dense nonzero set of $\omega'$ force $X=0$. If instead of (RG.2) one assumes $|U|\le C\sqrt{X D_1}$, one can go directly from (RG.4) at $n=3$ to
$$
          \dot H_3+\dot w X_3/12
                         \le 3 C^2(w/\dot w)H_3.
$$
The integrating factor on $[0,L]$ gives $H_3=X_3=0$ on the open segment. This also forces all three profiles zero by RG1 and continuity.

In either case (RG.3) implies on the imaginary line off isolated exceptional points that $\widehat F$ on any interval with $\omega\ne0$ is proportional to $|\omega|^{(z-2)/6}$. Its absolute value would diverge at an endpoint unless it vanished. Continuity and Fourier uniqueness therefore give $F=0$.

The meromorphic condition in this result comes from the leading projection, with the full radial line retained. For the rapidly decreasing LG inputs it is the strip cancellation test of LG3. For compact profiles the actual lower bound of OM applies as stated there. RG does not apply a negative radial moment to an approximate physical field. It excludes exact cancellation of the profile equation with even one positive admissible radial coefficient, by deriving radial bounds from the entire moment hierarchy. It does not imply a positive uniform defect as $\delta\downarrow0$. In LG the final $X,D_1$ vanish quadratically at the simple angular zeros whereas $U$ can vanish only linearly there for a suitable fixed $x$. Indeed $V$ of LG2 is nonzero, for instance $V(0)=-1/2$, and thus the scalar profile multiplying $\omega\omega'$ in $U$ is nonzero somewhere. The finite regularizations and the diagonal selection in LG do not have a common positive $\delta$. There is no contradiction with their small physical loss.


# Recovery of the hidden negative second degree by resonance

## RF1. Statement

Use the physical MV2 initial sequence with the fixed five-jet (RH.1), the same nonvanishing $G$, the one prescribed pure wave and the actual comparison (MV.8) on both moved graphs. Keep $D>4$, $\eta=a^D$ as in OM. Fix
$$
       1/D<\kappa<4/5,\qquad s=\eta^\kappa .
$$
Take $0<t\le\eta^{B_*}$ with sufficiently large fixed $B_*$. Require the initial comparison errors in the weighted values and first derivatives on the reference cut $s/2<r<3s$ to be $o(t\eta^{15})$. This holds for each fixed sufficiently large power $t=\eta^B$ at small enough $a$, or in a diagonal selection as in LG (take $a$ sufficiently small for each exponent).

Assume a real buried change in the mirror geometry with uniform MV4–5 bounds on the small new graphs. In the physical observation tube about $s\le r\le 2s$ and $\phi=\pi/2$, suppose the weighted change of the true intersection total is
$$
                  t\eta\,w+o(t\eta^{10}).                         \tag{RF.1}
$$
Here $w$ is an even weighted homogeneous Helmholtz solution on the old sector tube $r<c a$, with uniformly bounded norm as in (OM.5). The error in (RF.1) suffices in $L^2(d\log r\,d\phi\,d\sigma)$ on a slightly enlarged fixed subcone and enlarged scaled interval inside that tube. It solves the homogeneous weighted equation there. Require zero side values of $w$ for $r>\eta^{9/10}$. Nearer to the seam write its equal side values as $f_\eta(r,\sigma)$. They can vary with $\eta$. We will use
$$
 \begin{split}
   &\int r^4(1+|\log r|^{L}) |f_\eta|\,dr\,d\sigma=o(\eta^4)
       \qquad(L=0,1,\ldots),\\
  4\int r\,\Im(\bar G f_\eta)\,\zeta\,dr\,d\sigma
      &-\frac13\Im\int r^3 f_\eta \,\mathcal L(\bar G\zeta)\,dr\,d\sigma
             =\eta^4 \mathcal B(\zeta)+o(\eta^4),                 \tag{RF.2}
 \end{split}
$$
with a **nonzero** real functional $\mathcal B$ on smooth real angular tests. The integrals run over the side variable $r$ and the whole circle. This test uses the effective buried values alone. We impose no nonzero component on the observed cut, even in the limiting strip solution. In RC one takes $w=\widetilde W/(t\eta)$, without including the local near-wall terms. In general (RF.1) suffices on the indicated observation tube, and $w$ need not describe the change on any larger set.

**Theorem RF.** Under these hypotheses, for all sufficiently late members and all smooth exposed changes of the MV4 neighborhood, one has
$$
              \Phi_{\rm new}(h)\ge c\, t^2\eta^{10}s^5 .          \tag{RF.3}
$$
The power of the small outer graph ball is taken sufficiently large as in OM. The constant is uniform along the sequence for the stated bounds and a fixed test with nonzero value of $\mathcal B$. The result applies in particular to LG after the diagonal choices specified below. It is unaffected by adding bounded fixed profiles of ordinary height $t\eta^2 P$ in RC and permits higher corrections preserving (RF.1)–(RF.2). It requires no specified value of the $-2/3$ coefficient. Its use for LG concerns a scale on the **outside** of the ordinary and fast motions.

The projection in (RF.2) pairs with the regular degree-two branch. It measures a coefficient of degree $-2$ on the intervening annulus, without assuming a singularity at the actual vertex. The degree $-2$ itself is invisible on the cut. Its resonance four steps later forces a visible value which cannot be supplied by any growing regular degree-two wave entering from outside. We isolate this value by a bounded test on the intermediate scale.

## RF2. A two-ended expansion with weak angular control

Use $y=\log(r/s)$, $\alpha=3\pi/2$ and the flattened variables of RP2. The equation multiplied by $r^2$ has form
$$
 L_0+\sum_{m=2}^{N} r^m L_m+O(r^{N+1}),\qquad
                     L_0=\partial_y^2+\partial_\phi^2 .           \tag{RF.4}
$$
All operators have order at most two in $(y,\phi,\sigma)$ with smooth angular coefficients and uniform coefficient bounds for any fixed number of differentiated remainders. This follows by Taylor expansion of the chart as in RH2. The vanishing first shift uses the cubic graph and the conjugation. The old buried wall in this tube uses the smooth comparison graph of the initial member as in MV2. Only uniform fixed-order bounds and the common coefficients through order five are needed.

Fix $4/5<\lambda_1<\lambda_0<9/10$ and $1/D<\beta_0<\beta_1<\kappa$. Work first on $\eta^{\lambda_0}<r<\eta^{\beta_0}$ and shrink to the corresponding interval with indices $1$. There are no side data here. For every fixed $A>0$, we have on $s/2<r<3s$, up to $O(\eta^A)$,
$$
 w=\sum_p e^{p y}\left\{\sin(|p|\phi)c_p+
                       \sum_{m=2}^{N}r^m C_{pm}(y,\phi)c_p\right\},
 \qquad p=\pm 2(2j+1)/3,\quad j\ge0,                            \tag{RF.5}
$$
where the sum over $p$ is finite, and $N$ can be chosen sufficiently large in terms of $A,\beta_0$. The $C_{pm}$ are polynomials in $y$ with smooth coefficients in $\phi,\sigma$ acting by finite differential operators in $\sigma$. They are the homogeneous expansions in the actual chart with zero sides, with no extra free resonant sine at subsequent shifts. At resonance the logarithmic variable in this convention is $y$, not $\log r$. At the initial degree we use the positive sine also for negative $p$. We can take
$$
       \|c_p\|_{-L}\le C\min\{(s/\eta^{\lambda_1})^p,
                                     (s/\eta^{\beta_1})^p\}.       \tag{RF.6}
$$
The norms are negative Sobolev norms in $\sigma$ on the circle. $L$ may be as large as needed but finite. The expansion error is bounded in $H^1(dy\,d\phi;H^{-L}_\sigma)$, hence controls values on the observation ray in $L^2_y H^{-L}_\sigma$. This also suffices to integrate fluxes with a smooth radial weight.

To prove this, lift each free sine by inserting its series in (RF.4). At exponent $p+m$, the scalar angular operator on polynomials is $\partial_\phi^2+(\partial_y+p+m)^2$ with zero sides, acting on the polynomial part. Invert on the angular complement by degree descent. On a resonant sine integrate the polynomial equation with the constant of integration set to zero, since then $p+m\ne0$. Smoothness in $\phi$ up to the sides follows by the one-dimensional equation. This gives bounds for each fixed differential coefficient and the residual through order $N$, with losses of finitely many angular derivatives only.

Use a fixed number $J$ of equal shrinkages in the two exponents from index 0 to index 1, with $J\beta_0>A+1$. Take $N$ large enough that $N\beta_0>A+3$. Measure residual fields on each long strip in $H^1_{y,\phi}H^{-l}_\sigma$ with $l$ increased a fixed finite amount at each operation as necessary. Initially the norm is $O(1)$ by (OM.5). Suppose a field remaining after subtracting finite lifts has norm $O(\eta^b)$ on the current interval, $0\le b<A$. Its flat Laplacian has norm $O(\eta^{b+2\beta_0}+\eta^{A+2})$ in $H^{-1}_{y,\phi}H^{-l-2}_\sigma$. In fact the perturbation of the operator has coefficients $O(\eta^{2\beta_0})$ including first derivatives on this strip. One integration by parts on the zero-test boundary and the loss of two angular derivatives suffice. Each previous lift has residual $O(\eta^{A+2})$, since its leading exponent times its coefficient is bounded on this interval and any fixed logarithmic losses are absorbed. Solve away the flat Laplacian with zero data on all four sides. The solution has the same bound in the energy norm with the new angular index, by side Poincaré independent of length (or solve componentwise in a Hilbert basis).

The remaining harmonic field has energy $O(\eta^b)$ and zero side data in $\phi$. Expand in the symmetric sine basis. Each mode is a sum of its two exponentials. Their coefficients at their respective larger ends are bounded in the current negative norm, with sum of squared norms times $|p|$ at most $C\eta^{2b}$. Indeed the energy $|h'|^2+p^2|h|^2$ cancels the cross terms and integrates to these weights times $1-e^{-2|p|\text{length}}$. After the next shrinkage one may discard all $|p|$ above a fixed cutoff so large that the gained exponential decay on either end bounds the energy norm of the discard by $\eta^{A+1}$. The shrinkage is a fixed positive multiple of $|\log\eta|$. Replace each retained exponential by its full lift. The cost beyond the exponential in energy is $O(\eta^{b+\beta_0})$, even allowing any fixed powers of $|\log\eta|$, since corrections start with shift two. Their residuals meet the previous bound by the same end estimate. Thus on the smaller interval the remainder has gained at least $\beta_0$ in the exponent up to the target $A$. Iteration and addition of the retained coefficients give (RF.5) and (RF.6). There is no growing-order limit in this argument.

## RF3. The radial flux

Use $A>12$ in RF2, and increase $N$ if necessary. Build an approximate regular test $z$ by the same lift, starting with $r^2\sin(2\phi)\psi(\sigma)$, $\psi=\bar G\zeta$, using $\log r$ for its logarithms. It vanishes exactly on the sides, has residual $O(r^{N+3}(1+|\log r|^L))$ in the multiplied equation and is even. Use the weighted equation, self-transpose in $du\,dv\,d\sigma$ since $b^2/\rho^2$ is independent of $\sigma$ before flattening. In the physical transverse coordinates
$(u,v)=\widehat r(\sin\widehat\phi,-\cos\widehat\phi)$, the first two nonzero degrees are
$$
 \widehat r^2\sin(2\widehat\phi)\psi+
 \widehat r^4\left[-\sin(2\widehat\phi)\mathcal L\psi/12+
                              2B_3\cos(4\widehat\phi)\psi\right].
$$
This follows by substitution or RH2. The side conormal times parameter measure $dr\,d\sigma$ (so the area factor is included in the coefficient) is
$$
             -2r\psi+r^3\mathcal L\psi/6+O(r^4(1+|\log r|^L)).
$$
Indeed on the first side $v=-r$, $u=B(-r,\sigma)$, the principal derivative is $-\partial_u$, the tangent corrections have no terms through degree three since the slope is $O(r^2)$ and the other meridian derivative of the leading polynomial is $O(r^3)$. The other side follows by symmetry.

On a constant-$y$ surface write $\mathcal F(y)$ for the outward radial flux of $w\,\partial z-z\,\partial w$ integrated in $\phi,\sigma$, with coefficients and measure of the weighted equation. In these coordinates it is the integral of $w\partial_y z-z\partial_y w$ plus terms starting at $r^2$ with smooth Taylor coefficients multiplying the analogous first derivative products. Indeed the flattening has derivative $I+O(r^2)$ in the meridian, its $\sigma$ derivative is $O(r^3)$ or smaller, and the straight cylindrical measure cancels the inverse derivative factors. Use Green's formula from zero up to $y$, taking imaginary parts. It gives, on $0<y<\log 2$,
$$
                  \Im\mathcal F(y)=\eta^4\mathcal B(\zeta)
                                                +o(\eta^4).       \tag{RF.7}
$$
This holds also when integrated against any fixed smooth radial test. The side contribution moves to the other side with a minus sign and has the factor two of (RF.2). The residual pairs with $w$ at cost $O(s^{N+3}(1+|\log s|^L))$ by (OM.5), negligible by the choice of $N$. One may use smooth radial cutoffs in the weak formula, moving the derivative on $w$ onto the test where needed. The inner cutoff errors vanish by the positive degree of $z$ and (OM.5), with the actual side values of $w$ integrated against the displayed smooth conormal. This avoids a pointwise conormal assumption at the rim.

On this same interval insert (RF.5), Taylor expand the flux coefficients to order $N$ and use smooth tests to absorb every lost angular derivative. The terms in $\mathcal F$ are polynomials in $y$ times $e^{(p+2+m)y}$ with coefficients of size $O(s^{2+m}\|c_p\|_{-L}(1+|\log s|^L))$ for some fixed $L$ large enough, where $m\ge0$ is the total shift. The discarded remainders are $o(\eta^4)$. Extract the constant term with a smooth test supported inside $(0,\log 2)$, killing every other exponential polynomial including positive log powers at exponent zero. Such tests exist by the weighted Gram matrix, since exponentials times the indicated monomials for distinct exponent-degree pairs are independent, as is seen by applying the products of the other constant-coefficient annihilators. Exponents and log degrees can be fixed in advance independently of the geometry. To have exponent zero requires $p=-2,-6,-10,\ldots$. For $p\le-6$ the bound is
$$
                 O\big(\eta^{|p|\lambda_1}(1+|\log s|^L)\big)
                                      =o(\eta^4)
$$
by (RF.6). Only $p=-2,m=0$ remains. The Wronskian factor is $4$ and $\int_0^\alpha\sin^2(2\phi)d\phi=3\pi/4$. Hence
$$
       3\pi s^2 \left\langle \Im(\bar G c_{-2}),\zeta\right\rangle
                     =\eta^4\mathcal B(\zeta)+o(\eta^4).           \tag{RF.8}
$$
Here and throughout, angular products involving a weak coefficient are distributional tests with the smooth multiplier specified in the formula.

## RF4. Exact return coefficient at the physical observation

Compute the lift of $p=-2$ with starting term $\widehat r^{-2}\sin(2\widehat\phi)f$, where $f$ is an arbitrary angular coefficient. For (RF.5) multiply this lift by $s^2$ and put $f=c_{-2}$. Work in the physical meridian before straightening. The degree-zero term is
$$
                      2B_3 f+\sin(2\widehat\phi)\mathcal L f/4.
$$
The first summand cancels the displaced leading term on both buried sides, and the second solves the constant potential equation. They give zero in total with the displaced leading term also on the observed ray. The degree-one term is immaterial for the next computation because there is no shift one in the operator or displacement relative to a homogeneous degree.

For the degree-two term use
$\widehat r^2(k(\widehat\phi)+h\log(\widehat r/s)\sin(2\widehat\phi))$, suppressing $\sigma$. The free multiple of the resonant sine will have zero observation. The required side values are
$$
               k(0)=k(\alpha)=D_*=2B_5 f+B_3\mathcal L f/2 .
$$
Indeed the displaced terms through this order come from the fifth graph coefficient in the initial term and the cubic in the degree-zero term. On the observed ray the same displacement contributes $-D_*$: there $v=B(u,\sigma)$ and $u=r$, as opposed to $u=B(v,\sigma)$ and $v=-r$ on the first side. The odd cubic and fifth powers give the same signs. The quartic only enters the degree-one calculation. The physical and flattened radii on these graphs differ by a factor $1+O(r^4)$, which does not change these trace computations as the leading sine vanishes on the straight rays.

Write $\varphi=\widehat\phi$, $S=\sin(2\varphi)$, $P=3(\mathcal L-1)/(2b^2)$. Since $(u+v)^2=\widehat r^2(1-S)$, the angular equation is
$$
       k''+4k=-2B_3\mathcal L f
                   - S\mathcal L^2 f/4-(1-S)S P f-4hS .
$$
Integrate against $S$ on $[0,\pi/2]$ and $[0,3\pi/2]$. The left sides integrate to $2(k(\pi/2)+D_*)$ and $4D_*$. The terms in $S^2$ on the integrated right sides have ratio one to three. The integrals of $S,S^3$ on either interval are $1,2/3$ respectively. Subtracting a third of the long equation from the short one yields
$$
 \begin{split}
        k(\pi/2)-D_*
           &=\tfrac13\big(-8 B_5 f-4 B_3\mathcal L f
                                                       +2 P f/3\big)\\
           &=-\frac{16}{45 b^2} f.                               \tag{RF.9}
 \end{split}
$$
In particular **all angular derivatives have canceled**, and the log sine itself is zero at observation to this order. These calculations apply also to a distribution $f$ by duality. They give the shift-four coefficient in the flattened chart, independently of the choice of resonant normalization.

Let $d_*(r,\sigma)=-\partial_n\widetilde Z/r$ on the reference face, the weighted derivative taken from the actual exterior. It is smooth there up to the rim in the selected sequence, with $d_*=G+O(r^2)$ by OM2. Apply a second bounded test $l(y)$ to
$\Im(\overline{d_*}\,w_o)$ against $\zeta$, extracting exponent $2$ with log power zero from the product expansion on $0<y<\log 2$. The test is normalized to integrate $e^{2y}$ to one and to kill all other terms in the fixed finite list. Again take Taylor expansions through $N$ with errors negligible compared to $\eta^4 s^2$. The initial degree $2$ gives zero at the ray. To contribute otherwise requires $p=-2,-6,\ldots$. Every term with $p\le-6$ is $O(s^2\eta^{|p|\lambda_1})$ by (RF.6). For $p=-2$ the contributions at shifts zero and two of the observed field vanish, and $d_*$ has no term of degree one to multiply the shift-three term. Thus only (RF.9) remains. Combining with (RF.8) gives
$$
 \int l(y)\zeta(\sigma)\Im(\overline{d_*}w_o)\,dy\,d\sigma
   =-\frac{16}{135\pi b^2}\,\eta^4 s^2\mathcal B(\zeta)
                                                   +o(\eta^4s^2).
                                                                   \tag{RF.10}
$$
All tests here have bounded smooth norms for the fixed parameters of RF1. They do not require control of an analytic continuation in $\sigma$.

## RF5. Physical minimization and the two inputs of LG

The error in (RF.1) on the observation ray is $o(t\eta^{10})$ in $L^2(dy\,d\sigma)$, by Caccioppoli and the scaled trace estimate in the indicated interior subcone (use balls of radius comparable to $s$, costing $s^{-1}$ for unscaled derivatives). Fixed derivatives on a slightly smaller tube incur at most fixed polynomial losses by interior estimates. The field $w$ satisfies the same polynomial estimates by (OM.5). The initial comparison on the ray in RF1 uses $\widetilde Z=0$ and its actual derivative. In this tube the second derivatives of the old total have at most polynomial cost, also from the initial energy comparison. All these exponents can be fixed before $B_*$ is taken large.

Minimize the **weighted** modulus in the reference normal coordinate. On a small polynomial interval $|\xi|\le\eta^K$ with $K$ sufficiently large the new second derivative of half the squared modulus is bounded below by $c s^2$: the derivative at zero is $-r d_*+O(t\eta^{-C})$ and the value costs $O(t\eta^{-C})$, allowing a fixed power for the interior estimates. Use $B_*$ large after $K$. The minimum is interior at distance $O(t\eta^{-C'})$ from zero by the strict derivative bound. We include all tested graphs by making the MV4 ball sufficiently small in its fixed power of $a$. In the imaginary pairing with $\bar d_*$ the linear term from $-r d_*$ times the displacement is real. Thus the value at this minimum, denoted by $u_{\min}$, obeys
$$
       \Im(\bar d_* u_{\min})=
              t\eta\,\Im(\bar d_* w_o)+o(t\eta^5s^2)
                         \quad\text{in }L^2(dy\,d\sigma).
$$
Indeed the remaining Taylor cost is $O(t^2\eta^{-C''})$ for a fixed finite exponent, negligible by the last choice of $B_*$. Use (RF.10) with one witnessing $\zeta$ and Cauchy–Schwarz. The observed norm of $u_{\min}$ is at least $c t\eta^5s^2$. The conjugation is bounded above and below by positive constants and the physical area is comparable to $s\,dy\,d\sigma$ throughout this annulus, also on the graphs. Applying the lower bound of (MV.8) proves (RF.3).

In LG take (RC.4) with $N\ge12$, increasing it to absorb any needed losses. For each fixed truncation take $a$ small enough for the supports to lie below $\eta^{9/10}$. The errors in the scaled norm give (RF.1) by local energy control and the physical volume factor $s^2$. On this subcone the local carrier terms are absent. The bound (OM.5) is uniform for the diagonal: the lift of $f_\eta$ in a fixed strip of $\phi$ has energy controlled by its $H^1(d\log r\,d\sigma)$ norm with constants independent of the two annular endpoints. These norms are bounded by LG3 and (RC.1), (RC.5) after taking $\eta$ small enough at each fixed index. Apply the same uniform local control and (RA.5). The first requirement of (RF.2) holds by rapid decay and the same diagonal choice for the input errors, taking the first $j$ log powers at stage $j$.

In the second requirement, substitute (OM.2). Write $M_F=\int x^3F\,dx$ and $M_R=\int x R\,dx$ for the limiting profiles. The two terms with $\omega'$ cancel, by $\Im(\bar G\mathcal L G)=\omega'$ and $\Im(G\mathcal L(\bar G\zeta))=-\omega'\zeta-2\omega\zeta'$. Thus
$$
        \mathcal B(\zeta)
         =4\int M_R\zeta\,d\sigma+\tfrac23\int\omega M_F\zeta'\,d\sigma.
                                                                  \tag{RF.11}
$$
The extra ordinary height $t\eta^2 P$ contributes only parallel to $G$ at this order. The first two profile moments are continuous in the convergence of LG3. For the Gaussian construction $M_F=3 e^{16}\omega^2/2$ and $M_R=3 e^{16}\omega^2\omega'$ from (OM.11). Consequently $\mathcal B(\zeta)=9e^{16}\int\omega^2\omega'\zeta\,d\sigma$ is nonzero as a functional. This proves the claimed application.

There is a wider conclusion. If the two limiting profiles in (OM.8) have transforms entire by rapid decay, their bracket vanishes identically and (OM.11) holds with similarly decreasing smooth profiles, then evaluation at $z=-4$ gives
$$
       M_R=\tfrac23(\omega M_F)'=
                \left(\omega\int x^2D_1\,dx\right)' .
$$
Indeed $m(-4)=-1/27$, $A_{-2}=-1/3$ by removal of singularities on the observed ray. The last equality is radial integration by parts. Thus $\mathcal B(\zeta)=3\int M_R\zeta\,d\sigma$. For any nonnegative $D_1\not\equiv0$ this is nonzero, since $\omega$ has isolated simple zeros. Whenever the **physical** input estimates of RF1 and the same moment limits giving (RF.11) hold, these entire-symbol cancellations therefore still have the lower bound (RF.3). Degeneration of the limiting angular diagonal to zero and inner inputs extending beyond the tested annulus are two ways to leave the scope. Nothing here asserts that either way supplies a zero.


# The next physical carrier term and a third-order repair

## RD1. Experiment and scope

Use the MV2 initial rooms and the exterior of RG1. We retain the unit physical incident wave $e^{iz_{\rm phys}}$, reflection $M$, auxiliary symmetry $J$, arclength $\sigma=b\theta$, and the rotated real coordinates of RC1 for the physical pair. This is a continuation of RC and LG. Letters $x=r/\eta$, $y=\log x$, $\alpha=3\pi/2$ and the ray subscript $o$ have the meaning of OM and LG. Use $D>4$ fixed, $\eta=a^D$, and $t=\eta^{B_*}$ with a sufficiently large fixed $B_*$ for any prescribed finite list of small graph costs. The buried sign is the one for the graph $u=B(-r,\sigma)$ in RC. The exposed height is a real normal height directed from the room into the exterior.

**Theorem RD.** There are actual buried motions formed by the ordinary profiles and compensated oscillations of RC, with radial supports
$$
       |\log (r/\eta)|\le 2|\log\eta|^{2/3},
$$
and actual exposed heights $h$ in the MV4 neighborhood, such that
$$
  \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
             \Phi_{\rm new}(h)=o(t^2\eta^9),\qquad
   \|h\|_{C^k}\le C_k t\eta^{-k}                                \tag{RD.1}
$$
for every fixed $k$ in the last estimate. The quantities on the left use the physical recalculated envelope, both pressures, area and four-power impedance at each surface. The limiting profiles $F,R$ are the same nonzero ones as in LG2. They are retained with the finite positive tensor realizations below. Each mechanism alone still has the obstruction $c t^2\eta^7$ throughout the allowed outer height neighborhood. As in LG, by a diagonal selection one can make all graph changes tend to zero in every fixed smooth norm. The same proof gives (RC.4) with $N=12$ and $\|W\|_{\mathcal X}\le C t\eta$. No new incidence or remote data are introduced. We do not restore the original doublet after the motions.

There are two different issues at this order. The uncorrected LG tensor has a nonzero third-order transverse signal in the strip, even allowing a fresh ordinary velocity at the next power. But it can be removed by changing the angular diagonal at relative order $\eta$. The uniform physical inequality $|\eta x U|\le\sqrt{X D_1}$ is met **for the corrected, varying profiles**. RG still applies at the leading profile level if a single fixed positive radial coefficient is imposed. We first calculate and solve the strip equations, and then give the error bounds in the true outgoing problem.

## RD2. One more order at both walls

Use
$$
 \gamma=-\frac{\sqrt2}{b},\qquad
 \mathcal B=\frac{\gamma}{12}(\mathcal L-1)+5B_4 ,
$$
where $\mathcal L$ is as in RC1 and $B_j$ are the constant physical coefficients through order five of the signed wall $B$. In the wall comparison the next term in (RC.1), and the derivative on the opposite exposed side, are
$$
 \begin{split}
 p_I&= rG-r^3\mathcal L G/12+r^4\mathcal B G+O(r^5),\\
 p_\Sigma&=-rG+r^3\mathcal L G/12+r^4\mathcal B G+O(r^5).
 \end{split}                                                     \tag{RD.2}
$$
Here the buried derivative is $\partial_u$ of the weighted total, the exposed derivative the physical unit normal derivative of that weighted total. For the actual initial fields these estimates apply on the indicated polynomial annuli with errors $O(a^\infty)$ in addition, through fixed scaled and longitudinal derivatives. The comparison of MV2 and OM2 gives this by interior or smooth wall estimates, using one sufficiently high finite Taylor order for each required estimate. The costs on balls of radius comparable to $r$ are polynomial if $r$ is bounded below by a fixed power of $\eta$. In particular the comparison errors can be absorbed into the displayed remainders on all such annuli below.

To check the signs, the weighted equation in the physical meridian has lower part
$$
            \mathcal L+(u+v)\gamma(\mathcal L-1)+O(r^2)
$$
in its angular and scalar coefficients near the rim. The quadratic term is $-Guv$, the cubic term vanishes and the quartic particular term is as in OM2. The degree-five term is symmetric under interchange of $u,v$ by the common mirror-even Taylor expansion. Write it as
$$
 C_0(u^5+v^5)+C_1(u^4v+uv^4)+C_2(u^3v^2+u^2v^3).
$$
Substituting $u=B(v,\sigma)$ gives $C_0=B_4G$. The meridian Laplacian gives $20 C_0+2C_2=0$, $12 C_1+6 C_2=\gamma(\mathcal L-1)G$, hence $C_1=\mathcal B G$. The pure symmetric degree-four harmonic is proportional to $\Re(u+iv)^4$. Its side derivative shifted to the cubic graph costs $O(r^5)$. Changing the exposed coordinate derivative to the actual normal costs the same order by the zero trace and graph slope $O(r^2)$ in the comparison. The degree-four powers in the derivatives have **equal** signs. With $\omega=\Im(\bar G G')$, it follows that
$$
     \Im(\bar G\mathcal B G)=\gamma\omega'/12,\qquad
     \mu=\mu_0+r^2\mu_2+r^3\mu_3+O(r^4),\qquad
     G_1^2\mu_3=\gamma\omega'/12.                                \tag{RD.3}
$$

Write the profiles of LG2 as
$$
    F=\omega^2 f,\quad X=D_1=x\omega^2 H,\quad U=x\omega\omega' u_*,
 \quad
   \widehat f(z)=-\tfrac32\cos(3\pi z/4)e^{z^2},\quad
   \widehat H(z)=e^{z^2},\quad
   \widehat{u_*}(z)=(z-14)V(z)/6 ,
$$
with $V$ the entire function of LG2 and $H(e^y)=e^{-y^2/4}/(2\sqrt\pi)$. We seek a correction $D^{(1)}=x\omega^2 H\,d(x)$ to $D_1$ with multiplier $\eta$, while keeping $X,U$ unchanged through that power. Higher order corrections will be specified in RD6. The ordinary height is
$$
           t L+t\eta^2 P_2+t\eta^3 P_3,\qquad L=-F/x .
$$
Throughout the strip computations $P_2,P_3$ are real profiles. The superscript of $D^{(1)}$ denotes a correction, not a moment in RG.

Write $B_c=i R/G_1$ in the rotated coordinates as in LG3, with $R$ the LG profile (RG.1). Define
$$
     R_3=\frac{\gamma}{4}\omega' x^2(4+\partial_y)X
                            + x\partial_\sigma(\omega D^{(1)}).
                                                               \tag{RD.4}
$$
Then the data for the response (RC.3), divided by $t\eta$, through the new power are
$$
 GF+\eta^2\left[-x^2(\mathcal L G)F/12+B_c-xG P_2\right]
    +\eta^3\left[x^3(\mathcal B G)F+iR_3/G_1-xG P_3\right].        \tag{RD.5}
$$
Indeed in the carrier term the only new contribution from the original profiles comes from the radial derivative of $r^3\mu_3$ in (RD.3). It gives $3G_1^2\mu_3 x^2(4+\partial_y)X$ in the transverse determinant. The other radial terms start at least two orders later than the leading carrier effect, as $p_1/(rG_1)=1+O(r^2)$, $\mu_\sigma=\mu_0'+O(r^2)$, the mixed entry is $rU$, and the graph factor of RC1 is $1+O(r^4)$. The correction of the angular diagonal gives the second term of (RD.4). We justify the uniform use of this expansion in RD6–7.

## RD3. Two strip responses and an elementary transfer

Use the same flattened chart and $\mathcal D=\partial_y^2+\partial_\phi^2$ as in OM3. Through the third power the weighted operator multiplied by $r^2$ is
$$
 \mathcal D+\eta^2 x^2(\mathcal L+\mathcal K)
       +\eta^3 x^3\left[\gamma(\sin\phi-\cos\phi)(\mathcal L-1)
                            +\mathcal K_4\right]+O(r^4).          \tag{RD.6}
$$
Here $\mathcal K$ is the real order-two meridian operator of LG3. With $(Z_1,Z_2)=x(\sin\phi,-\cos\phi)$ the next meridian operator is
$$
  \mathcal K_4=-4B_4 x^{-1}
       \left\{\partial_{Z_1}((Z_1^3+Z_2^3)\partial_{Z_2})+
              \partial_{Z_2}((Z_1^3+Z_2^3)\partial_{Z_1})\right\}.
$$
Both operators have coefficients depending only on $\phi$ in cylindrical derivatives. Indeed the off-diagonal coefficient of the meridian matrix through this order is minus the sum of the two wall slopes, the diagonal and determinant errors start at degree four, and angular chart shifts involve derivatives of the signed graph starting at degree six. In the angular and scalar terms expand $(b/\rho)^2=1+\gamma(u+v)+O(r^2)$ with $u+v=r(\sin\phi-\cos\phi)+O(r^3)$. The remainder in (RD.6) has the indicated coefficient bounds through differential order two in $(y,\phi,\sigma)$, by the smooth chart and Taylor expansion. In particular no real meridian perturbation of degree one acts on a previous correction.

Take the finite strip energy responses $G P_F,\ Q,\ S$ with side values respectively the coefficients at $1,\eta^2,\eta^3$ of (RD.5), equal on the two sides, solving
$$
 \begin{split}
   \mathcal D P_F&=0,\qquad P_F|_{\rm sides}=F,\\
   \mathcal D Q&=-x^2(\mathcal L+\mathcal K)(G P_F),\\
   \mathcal D S&=-x^3\left[\gamma(\sin\phi-\cos\phi)(\mathcal L-1)
                            +\mathcal K_4\right](G P_F).
 \end{split}                                                    \tag{RD.7}
$$
Insertion of a normal height $t P_{F,o}/x$ adds the following terms to the observed pair at the two higher orders, by (RD.2):
$$
        C_2=Q_o+x^2(\mathcal L G)P_{F,o}/12,\qquad
        C_3=S_o+x^3(\mathcal B G)P_{F,o}.                         \tag{RD.8}
$$
All these calculations use the same physical arclength and the weighted pair. We will make $C_2=C_3=0$ on the entire logarithmic line, including the parallel components. This is a profile calculation. Passage to the actual fields is below.

Here are details of the transfer used repeatedly. Consider a real scalar strip problem $\mathcal D q=h$ with equal data $q=d_s$ on the two sides and smooth, bisector-even $h$. Real pairs are handled componentwise. The source and side data used below have entire radial transforms with estimates on vertical lines $w=p+i\tau$ of the following type for all fixed angular derivatives, including the $\phi$ derivatives of sources:
$$
 C(1+|w|)^M\exp\{(p-m)^2-\tau^2+C|\tau|\}.                       \tag{RD.9}
$$
The constants can change with the derivative order. We can allow a finite sum of such bounds, and take them on the lines $p=(2k+1)/3$, $k\in\mathbb Z$, provided on every bounded vertical strip there is corresponding Gaussian decay at large $|\tau|$. This grid keeps distance $1/3$ from the real numbers $2l/3$. All initial transforms have the full estimates. For instance
$$
    \widehat P_F(z,\phi)=-\tfrac32\omega^2
                       \cos(z(\phi-\alpha/2))e^{z^2}
$$
by the cosine in $\widehat f$ and the harmonic strip formula. The shifts by $x^m$ in (RD.7) give the values $m=2,3$. The functions of LG2 used in $R$, and $u_*$, satisfy (RD.9) before shifts with $m=0$ by their entire expressions with removable quotients. A real shift of finitely many units may equivalently be estimated directly from these expressions.

For an entire transform with these bounds, inversion by Fourier on a vertical line and shifting to a line at bounded distance from $m-y/2$ proves, in every fixed $y$ and angular derivative, a bound by
$$
           C(1+|y|)^M x^m e^{-y^2/4}.                            \tag{RD.10}
$$
Indeed the real exponent $p y+(p-m)^2$ is $my-y^2/4+(p-m+y/2)^2$. The horizontal integrations tend to zero for each finite shift. Conversely these inversions have the claimed transforms by Fourier uniqueness and analyticity. The inputs are thus smooth and rapidly decreasing. For data with a finite sum of the bounds use the sum or the weaker common estimate with an extra $e^{C|y|}$. Conjugation symmetry gives real inverses.

Existence and uniqueness for the strip follow by lifting the sides and using the side Poincaré inequality, as in LG3. Its transformed solution is meromorphic from the ODE $\partial_\phi^2+w^2$. To see the estimates, lift the equal sides by a constant in $\phi$, then invert the zero-side problem in the sine basis. The denominators are $w^2-(2l/3)^2$, $l\ge1$, with only simple possible poles. On the grid of (RD.9) both linear factors are separated from zero. At large $|\tau|$ the same holds on any bounded vertical strip. The resulting $L^2$ bounds in $\phi$ have only polynomial losses, and the ODE then bounds each subsequent derivative by induction and the one-dimensional embedding. This proves (RD.9) for the meromorphic solution on that grid, and Gaussian decay at large imaginary parts on bounded strips. Identification near the imaginary axis follows by Fourier transformation of the energy solution, or directly by inversion on that axis. Differentiation in $\sigma$ commutes with the strip problem for these data.

By symmetry only odd $l$ occur in pole residues. For the observed trace at $\pi/2$ the factors $\sin(l\pi/3)$ further remove all multiples of three. All remaining simple poles are canceled by the **entire** factor
$$
             A_w(\pi/2)^{-1}=2\cos(\pi w/2)-1 .                  \tag{RD.11}
$$
This follows also from the ratio of cosines in OM4. The product of (RD.11) with the observed transform is entire and still satisfies (RD.9) on the grid and the strip bounds. The same holds after adding any explicit observation with entire transform satisfying the same estimates. Thus a desired subtraction of such an observed response can be effected at strip level by adding equal side values with transform minus this product. The side-to-observation transfer for the harmonic strip is $A_w(\pi/2)$ on the imaginary axis. The realness and decay of the inverse side profiles follow by (RD.10). This argument concerns only the profiles of (RD.7), not division of a radiation trace by a formal symbol.

## RD4. A failure of the fixed tensor and its repair

For the moment set $P_2=P_3=0$. Write the real determinant as $[G,Z]=\Im(\bar G Z)$. In the radial transform this denotes the complex-linear extension of the **real** pairing of the two components. By LG2–3,
$$
                       [G,C_2]=0 .                               \tag{RD.12}
$$
For clarity the second entry in (RD.5) with the leading tensor is exactly the input of (LG.5). The Mellin bracket on the ray after projection is
$m(z)(z-14)\omega^2\omega'\widehat f(z)+A_{z+2}(\pi/2)\widehat R(z+2)$.
The formula $\widehat R(z+2)=(z-14)\omega^2\omega' p(z)$ of LG2 and $p=-m\widehat f/A_{z+2}$ give zero. The strip observations here are genuine finite-energy ones as in LG3.

First also put $d=0$. Let $P_f$ denote the harmonic extension of $f$, so $P_F=\omega^2 P_f$. Then $[G,S]=\omega^2\omega'\Psi$ where the real scalar response solves
$$
 \begin{split}
      \mathcal D\Psi&=-5\gamma x^3(\sin\phi-\cos\phi)P_f ,\\
      \Psi|_{\rm sides}
        &=\frac\gamma{12}x^3 f+
                         \frac\gamma4 x^2(4+\partial_y)(xH).
 \end{split}                                                     \tag{RD.13}
$$
Indeed $[G,(\mathcal L-1)(G P_F)]=\omega' P_F+2\omega\partial_\sigma P_F=5\omega^2\omega' P_f$, and the real meridian term pairs to zero. The sides follow from (RD.3)–(RD.5). Define
$$
                   C_*=\Psi_o+\gamma x^3 P_{f,o}/12 .
$$
The uncorrected third projection is $\omega^2\omega' C_*$. It is nonzero. To check it, evaluate the meromorphically continued strip calculation at $w=3$ for this third-order transform, so the transform of $P_f$ in the source is at zero and is the constant $\widehat f(0)$. The zero-side solution of $(\partial_\phi^2+9)q=\sin\phi-\cos\phi$ has zero observed value. In fact the particular term $(\sin\phi-\cos\phi)/8$ has equal side value $-1/8$, and adding $A_3(\phi)/8$ gives zero at $\pi/2$ since $A_3(\pi/2)=-1$. Thus the volume term contributes zero there. The $f$ side value cancels the explicit observation since $A_0(\pi/2)=1$, whereas the other side value gives
$$
                       \widehat C_*(3)=-5\gamma/4\ne0 .           \tag{RD.14}
$$
We used $\widehat H(0)=1$ and the shift to $w-2=1$ in the radial derivative. No divergent moment of a physical solution was taken. Even an extra ordinary profile at relative order $\eta$ would contribute at this transverse order with the multiplier $m(1)=0$ from OM4, for profiles admitting that meromorphic strip test. More explicitly its leading harmonic term is parallel to $G$, and two steps later its signed projection is the ordinary second-order formula with $z=w-2$. This assertion applies, for example, when that additional harmonic response has the rapid decay imposed on $P_F$ here.

For the repair set
$$
        \widehat{3x^2 H d}(w)=
                   -\big(2\cos(\pi w/2)-1\big)\widehat C_*(w).
                                                               \tag{RD.15}
$$
This determines a real $d$ since $H>0$. For $\Psi$ both the sides and the force have (RD.9) with $m=3$, as does the explicit summand of $C_*$. The transfer of RD3 therefore proves
$$
        |\partial_y^j d|\le C_j x(1+|y|)^{M_j}
                           \qquad (j=0,1,\ldots).                 \tag{RD.16}
$$
The new part of (RD.4) is $3\omega^2\omega' x^2 H d$. It adds to the third projected response a harmonic term with precisely this side value. By (RD.15), its observation cancels $\omega^2\omega' C_*$ identically. The calculation does not divide by $\omega$ or by its derivative at any angle.

## RD5. Real ordinary corrections and the hidden power

Now both $C_2,C_3$ are parallel to $G$ on the entire line. For each $j=2,3$ let $C_j^0$ be the corresponding expression after (RD.15) but before adding $P_2,P_3$. Set
$$
 \widehat{xP_j}(w,\sigma)=
       \big(2\cos(\pi w/2)-1\big)
              \left(\frac{\Re(\bar G C_j^0)}{|G|^2}\right)^{\!\wedge}
                      (w,\sigma) .                              \tag{RD.17}
$$
The real product inside the transform is formed on real $y,\sigma$. All sources and side terms used in the third equation retain (RD.9) with $m=3$, since the extra side has the entire transform in (RD.15) times a fixed smooth angular factor. The second equation has that estimate with $m=2$ by LG2. Thus (RD.17) gives real smooth profiles with (RD.10) for $xP_j$ with $m=j$, including fixed angular derivatives. The summands $-xG P_j$ in (RD.5) produce harmonic corrections, so (RD.8) now satisfies
$$
                          C_2=C_3=0 .                            \tag{RD.18}
$$
There is no physical choice of a complex pair of ordinary velocities. Each $P_j$ is a single real height and it acts in (RD.5) in the direction $-G$.

For any fixed $0<\nu<2$ the final strip solutions obey
$$
             Q,S=O(e^{-\nu |y|})                                 \tag{RD.19}
$$
with all fixed derivatives. Indeed in $|\Re w|<2$ the only possible poles of the symmetric solutions are at $w=\pm2/3$. Their residues are multiples of $\sin(2\phi/3)$, visible at $\pi/2$. They must vanish by (RD.18), since both explicit additions in (RD.8) are entire after radial transformation. The estimates of RD3 now allow shifting to any two nonexceptional lines in that strip with the desired decay. At $\pm2$ a hidden residue need not vanish. We do not continue (RD.19) past this power.

## RD6. Implementation by real oscillations

A positive tensor at each finite scale is essential. Define real auxiliary functions
$$
  a_0=\sqrt{xH}\,\omega,\qquad
  b_0=x^{3/2}\omega' u_*/\sqrt H ,
         \qquad a_0 b_0=x U .
$$
All their fixed derivatives in $y,\sigma$ have Gaussian bounds with at most a fixed exponential and polynomial cost in $|y|$, by (RD.9)–(RD.10) for $u_*$ and the explicit $H$. Use the following exact entries before cutoff:
$$
 \begin{split}
   X_\eta&=a_0^2+\eta^2(xH+b_0^2),\\
   D_{1,\eta}&=a_0^2+\eta a_0^2d+
                         \eta^2(xH+b_0^2+a_0^2d^2),\\
   T_{12,\eta}&=\eta a_0 b_0=rU .
 \end{split}                                                     \tag{RD.20}
$$
In particular the linear change of $D_1$ is exactly $D^{(1)}$. Set
$$
   a_*=\sqrt{xH}\sqrt{\omega^2+\eta^2},\qquad
   b_*=\frac{\omega b_0}{\sqrt{\omega^2+\eta^2}} .
$$
Represent the matrix as the sum of the rank-one matrices in the directions $(1,\pm1)$, each vector times its transpose, with respective multipliers $(a_*\pm\eta b_*)^2/4$, and two remaining diagonal matrices. The mixed waves contribute off-diagonal $\eta a_0 b_0$, and diagonal $(a_*^2+\eta^2 b_*^2)/2$ to both entries. The two remaining diagonal coefficients are strictly positive. The first is
$$
      \tfrac12 a_0^2+\tfrac12\eta^2 xH+
                              \eta^2(b_0^2-b_*^2/2)
$$
and in the second the first summand is replaced by
$a_0^2(1+2\eta d+2\eta^2d^2)/2$. Here $|b_*|\le |b_0|$ and $1+2v+2v^2\ge1/2$. This proves positivity with exact physical mixed entry even near the zeros of $\omega$. The coefficient $b_*$ is odd and $a_*$ even under $J$, so the mixed waves are interchanged and the diagonal roots are even.

Let $L_\eta=|\log\eta|^{2/3}$ and let $\chi_\eta(y)$ be a smooth even real cutoff, one on $|y|\le L_\eta$, zero on $|y|\ge 2L_\eta$, with uniformly bounded fixed derivatives. Multiply the wave amplitudes by $\chi_\eta$ and the ordinary heights by $\chi_\eta^2$. Each required rank-one wave is available from (RC.9). For the direction $(1,1)$ use covector $(1,-1)$ and conversely, and for the coordinate directions use the opposite coordinate covectors. Divide the indicated roots by the square root of the corresponding positive Hessian factor. Indeed the Hessian is symmetric and positive of rank one, killing precisely its covector by homogeneity. The factors and their inverses have bounded fixed physical derivatives in the small wall chart. For the mixed roots one uses the signed values $(a_*\pm\eta b_*)/2$. This explicit decomposition replaces the compact-subset assumption on the mixed support in RC1, which was only a sufficient condition for obtaining roots there. The new tensor is $\chi_\eta^2$ times (RD.20). Use the real compensating mean (RC.11) computed with these actual waves, this actual tensor and the actual $p_1$. All heights are real and even under $J$. Extend to the mirror wall by $M$.

We give details of the harmless polynomial losses in RC for this changing family, since a fixed-profile assertion alone would not imply this implementation. On the support $r=\eta^{1+o(1)}$, so $r>\eta^2$ and $r<\eta^{9/10}$ eventually. The kth physical tangential derivatives of the amplitudes are bounded by $C_k\eta^{-6(k+1)}$. Here and below such bounds hold for all sufficiently small $\eta$ at each fixed order. To verify the assertion, factor $\sqrt{xH}$ out of the roots. The ratios $b_0/\sqrt{xH}$, $d$ and all their fixed $y,\sigma$ derivatives cost at most $\eta^{-o(1)}$ by (RD.10),(RD.16). This costs no inverse Gaussian. Physical radial differentiation costs at most $\eta^{-1-o(1)}$ per derivative. For the angular quotient $\omega/\sqrt{\omega^2+\eta^2}$ the cost per derivative is at most $C_k\eta^{-1}$ by scaling the one-variable function. After division by $xH$ the remaining diagonal squares are at least $\eta^2/2$, and differentiating their roots through order $k$ costs at most an additional $\eta^{-2k}$ from the root, besides the differentiated inputs. These bounds, with slack, give the claim. Also $p_1\ge c r$ and the actual $p$ and $1/p_1$ obey the same crude derivative bounds, by (RD.2) on these polynomial annuli.

Use $\lambda b$ an integer nearest $b\eta^{-A}$ with $A=100$ and $q=t\eta^2$ as in RC. Take the chart thickness for material transport and the localized normal cutoff of RC3 a small fixed multiple of $\eta^2$. They miss the entire observation subcone about the exposed ray. We spell out why (RC.4) now holds with $N=12$.
* The WKB input $A_jp$ in (RC.10) with its $k$th derivatives costs at most $C_k\eta^{-6k-12}$, where $A_j$ is a wave amplitude. The uncanceled volume residual of order $J_*$ through fixed order $k$ therefore costs at most
$$
       C_{J_*,k}\lambda^{1-J_*+k}\eta^{-6(J_*+2+k)-12}
$$
apart from the cutoff term exponentially small in $\lambda\eta^2$. This uses the same tangential count as RC3, since the metric and wall of the initial member are unchanged. Further derivatives of the normal cutoff occur only in this exponential region. The RA3 inverse and local zero-value estimates on balls of radius comparable to $\eta^2$ thus give arbitrary fixed powers of accuracy by increasing $J_*$. Frequency prefactors are polynomial. For products at a nonzero covector the same construction applies once more. In fact each extra tangential derivative of a retained amplitude costs at most a factor $\eta^{-6}$ in the crude bounds, and each additional symbol term buys a factor $\lambda^{-1}\eta^{-6}$. The initial prefactor for such a product may cost a fixed power of $\eta^{-1}$ depending on $A$, immaterial to the second construction. As in RC4 one uses the conormal error from the first construction only in a first derivative bound for lifting, chosen arbitrarily small first.
* At zero covector a term of index $j\ge3$ costs at most $C_j q\lambda^{2-j}\eta^{-6(j+1)-18}$ including first derivatives. This follows directly from the two amplitudes and one $p$ in (RC.10), with at most $j+1$ tangential derivatives on them. A first derivative bound $e$ on boundary data here suffices for a lift of energy at most $C e\eta^{-2}$ by the same chart thickness. The sum through any fixed truncation therefore gives $o(t\eta^{12})$ after lifting and (RA.5). The retained part is exactly (RC.3), by the bilinear transpose calculation of RC4, with the new heights in place of $h_0$.
* In (RC.6) the costs now use $\eta^{-2}$ for the chart cutoff derivative. The oscillatory cost is bounded by $C\sqrt t\,\eta^{-2A}$, the remaining cost by $C t\eta^{-3A}$. In the second bound the leading multiplier carries $\lambda^2$ and the other terms of (RC.11) require at most three tangential derivatives and $1/p_1$, all within the spare $\eta^{-A}$. Thus $B_*>20A+40$ suffices for the remainder in (RC.6). Increase $B_*$ as needed for any required finite smooth graph costs. Each such norm of the heights is bounded by $\sqrt t$ times a fixed power of $1/\eta$ independent of $B_*$. Choose the WKB orders after $B_*$. All local inverse uses stay within the original $V_{3a/4}$ and the support conventions of (RA.5).

In addition, the actual effective data of $\widetilde W/(t\eta)$ differ from (RD.5) in the following controlled sense. Inside $|y|\le L_\eta$ the difference is $O(\eta^4)$ times a Gaussian bound of the form $C e^{-c y^2}$ with $c>0$ after reducing $c$, through first $y,\sigma$ derivatives. Indeed the entries (RD.20) are exact polynomial sums in $\eta$ with Gaussian coefficients by (RD.16), and the ordinary tails have the same type of bounds. Insert (RD.2)–(RD.3) in (RC.3), using $\partial_r=r^{-1}\partial_y$. All unused remainders cost at most the asserted order times a finite polynomial in $x,1/x,1+|y|$ before decreasing the Gaussian rate. Here the reciprocal pressure expansion uses $p_1/(rG_1)=1+O(r^2)$ with $G_1$ bounded below. The errors $O(a^\infty)$ of the initial comparison in these estimates can first be bounded by any required power of $r$ on the support. For $|y|>L_\eta$ both the data and the displayed profiles of (RD.5) are bounded through first derivatives by $C e^{-c y^2}$, including all cutoff derivatives. This tail is smaller than every power of $\eta$ in any fixed exponentially weighted integral. In particular no angular derivative of a singular individual root enters this last slow data estimate.

## RD7. A full-face error estimate

The effective data of $\widetilde W/(t\eta)$ are uniformly bounded in $H^1(dy\,d\sigma)$ by RD6. A lift into the tube by a fixed smooth angular function near each side has bounded physical energy. The two transverse derivatives in cylindrical coordinates have energy measure $dy\,d\phi\,d\sigma$ and the longitudinal part has the extra factor $r^2$. Vanishing off the small side-data region, the lift creates bounded form residual in $\mathcal X'$ by (RA.3)–(RA.4). Thus (RA.5) gives
$$
                      \|W\|_{\mathcal X}\le C t\eta .             \tag{RD.21}
$$

Choose $\nu<2$ in (RD.19) so close to two that
$$
                    \nu(1-1/D)>3/2 .
$$
Using a smooth upper cutoff $\chi(r/a)$ as in LG4, define the approximate weighted field throughout the sector by
$$
       t\eta\,\chi(r/a)\left(GP_F+\eta^2 Q+\eta^3 S\right) .      \tag{RD.22}
$$
Extend by zero outside its tube. We claim its difference from $\widetilde W$, after undoing the local weight for the norm, is $o(t\eta^{9/2})$ in $\mathcal X$. The mismatch of boundary data is $O(t\eta^5)$ through first derivatives in the $H^1(dy\,d\sigma)$ estimate just used, by RD6 and the rapid decay of the side profiles at the upper cutoff. Lift it as for (RD.21).

For the volume residual after multiplication by $r^2$ use (RD.6) and (RD.7). Before differentiating the cutoff a bound on $r<c a$ is
$$
              C t\left(\eta r^4 e^{-c' y^2}
                           +\eta^3 r^2 e^{-\nu |y|}\right).
$$
Indeed all terms through the two displayed corrections in (RD.6) acting on $G P_F$ have been matched, and the first perturbation acting on $Q,S$ is of coefficient size $O(r^2)$. Take the $L^2(dy\,d\phi\,d\sigma)$ norm to bound the scaled energy dual. The volume measure cancels the $r^2$ multiplier and the tests are controlled in the remaining measure by side Poincaré and (RA.3)–(RA.4). The two bounds are
$$
                   O(t\eta^5),\qquad
                   O\big(t\eta^3 a^2(\eta/a)^\nu\big)
$$
by integrating to $y=\log(ca/\eta)$ and using $\nu<2$. The cutoff commutator costs
$$
              O_L(t\eta(\eta/a)^L)
                 +O(t\eta^3(\eta/a)^\nu)=o(t\eta^{9/2})
$$
for sufficiently large $L$. At the vertex a lower cutoff may be sent to zero on each member by the decay of (RD.19), including the first derivatives, and side Poincaré for the tests. The outgoing condition is unchanged by (RD.22) off the tube. This proves the claim by (RA.5).

The local pieces in (RC.4) are absent on a fixed subcone of the observed ray. The same argument as in LG4, using the ordinary exterior trace estimate for the $\mathcal X$ error, therefore proves that the actual change on the full reference cut is given in weighted coordinates by (RD.22) with error $o(t\eta^{9/2})$ in physical $L^2$. Weights need only be used on the fixed chart and may be extended positively and smoothly by one away from it. The old reference value has error $O(a^\infty)$ by the initial comparison, hence negligible here for each fixed power in $t$.

## RD8. The exposed motion and the two separate tests

Use the smooth real height
$$
        h=t\,\chi(r/a)\chi_0(r/\eta^2)\frac{P_{F,o}}x             \tag{RD.23}
$$
on the chart and zero elsewhere, with $\chi_0$ zero below one and one above two. The rapid bounds on $P_F$ absorb all fixed powers of $x,1/x$ from derivatives and cutoffs, giving the last estimate of (RD.1). The new graph joins flatly, and its reflected copy uses the same prescription. Take $B_*$ large enough for MV4. This moves only the cut and the envelope, not the intersection whose total is being evaluated.

On $\eta^2\le r\le c a$ the comparison and (RD.2) apply for the old derivative with an additional error $O(a^\infty)$ if necessary. The scaled-norm errors, (RD.21) and (RC.4) give ordinary first derivatives of the physical change of cost $O(t\eta^{-C})$ on the short normal segments, by interior balls of radius comparable to $r$ inside the observation subcone. The same reasoning gives second derivatives of the total of cost $O(\eta^{-C})$, increasing $C$ if necessary. The near-wall terms do not meet these balls. Thus Taylor errors involving the change of derivative or a quadratic displacement cost at most $O(t^2\eta^{-C'})$ for some fixed finite $C'$ independent of $B_*$. This is negligible by increasing $B_*$. The $O(r^5)$ term of (RD.2) times the height costs $O(t\eta^5)$ in the scaled $L^2(dx\,d\sigma)$ norm. The uncovered part of $P_{F,o}$ at $x<2\eta$ is negligible to any fixed power by (RD.10).

Adding the displacement contribution to (RD.22) now cancels $G P_{F,o}$ and leaves exactly the two observed coefficients of (RD.8), both zero by (RD.18), with the common upper cutoff. The smooth weight tends uniformly to one in this shrinking tube and the area factors stay uniformly equivalent, with the unperturbed surface measure divided by $\eta$ tending locally to $dx\,d\sigma$. Hence
$$
 \frac{\|Y_{\rm new}|_\Sigma\|_2}{t\eta^{3/2}}
       \longrightarrow \|G P_{F,o}\|_{L^2(dx\,d\sigma)}>0,
            \qquad
       \|Y_{\rm new}|_{\Sigma_h}\|_2=o(t\eta^{9/2}).
$$
The first norm is positive by the nonzero Mellin transform of $P_{F,o}$. The pulled trace bounds use dominated convergence for the scaled profiles and the global error of RD7 for the remainder.

All graph displacements are supported off the passages with the smallness in any prescribed finite norm furnished in RD6 and (RD.23). Near the rim their sizes and slopes are smaller than required for the disjoint transports of the two wall pairs. In particular the buried supports are at distance $\ge c\eta^2$ from the exposed ray and the varied height there is $o(\eta^2)$. Use the actual maps of RC2 and MV4. The smooth material boundaries, topology, exterior connectedness and positive volume margin persist. For uniformity in the Robin estimates the original mode energies are bounded on the supports by MV2 and (RA.3). Their local $H^2$ costs on these supports are at most polynomial by MV2 and the right-angle estimates, or smooth wall estimates on polynomial balls in the buried annulus. The small $C^2$ and scaled form perturbations therefore preserve (MV.7) and the uniform inverse estimates exactly as in OM5 and LG5. The perturbed walls are unchanged sufficiently near the seam on each finite member. This is all that the local edge decay passage of MV5 needs there in addition to the uniform larger-region estimates. Consequently both bounds of (MV.8) apply uniformly, with the recalculated physical impedance and area, proving (RD.1).

For the separate tests use the ordinary height including its $P_2,P_3$ terms by itself, or the oscillations including their own mean by themselves. For the expansion through $Q$ only, use any $\nu_0<2/3$ with $\nu_0(1-1/D)>1/2$, allowed because $D>4$. No poles are crossed for this decay of the second profile. In RD7 the uncorrected third-order terms of the side data and volume equation now cost $O(t\eta^4)$ in the lift and dual estimates, and the cutoff costs $o(t\eta^{7/2})$ by $\nu_0$. This gives the two-term trace approximation at that accuracy. The isolated second transverse projections are just the nonzero ones in LG3, since the $P_2$ side contribution is parallel and a higher-order tensor correction does not enter. On a fixed compact interval of $0<x<\infty$ witnessing either nonzero projection, the signed minimum in the reference normal obeys (OM.10). Equivalently the derivative and Taylor bounds above allow minimizing in the normal variable up to distance $c\eta$ exactly as in OM5. Its modulus divided by $t\eta^3$ converges in scaled $L^2$ there to the absolute value of the corresponding second transverse projection divided by $|G|$, since the global error $o(t\eta^{7/2})$ has the requisite scaled accuracy. Thus the lower comparison in (MV.8) gives the asserted uniform $c t^2\eta^7$ for each separate input on every permitted exposed height.

## RD9. Verification of the effective-side tests of RF

This section checks the hypotheses (RF.1)–(RF.2) of the return calculation separately from the upper bound in (RD.1). Use $s=\eta^\kappa$ with $1/D<\kappa<4/5$. The supports of the buried changes lie below $\eta^{9/10}$ by RD6. In a fixed observation subcone at $r\asymp s$ take
$$
                  w=\widetilde W/(t\eta).
$$
It is an even homogeneous solution of the weighted equation on the original sector tube, with (OM.5) by (RD.21) and the lift and side Poincaré argument of RD7. In (RC.4) the local term is absent here and the norm error is $o(t\eta^{12})$. In the measure $d\log r\,d\phi\,d\sigma$ its $L^2$ cost is at most an additional factor $C/s$, by the ordinary local energy bound in (RA.4). It solves the homogeneous weighted equation in this tube. The old cut comparison has error $O(a^\infty)$ through first derivatives at these polynomial distances, so in particular $o(t\eta^{15})$ for each fixed $B_*$. This verifies (RF.1).

Write $f_\eta$ for the equal side values of $w$. Their expansion is (RD.5) with the error estimated in RD6. In particular the integral of $r^4(1+|\log r|^L)|f_\eta|$ in $dr\,d\sigma$ costs $O_L(\eta^5(1+|\log\eta|^L))$. For a smooth real angular test $\zeta$ the coefficient in the second test of (RF.2) is
$$
 \begin{split}
  \mathcal B_{\rm RF}(\zeta)
    &= 4\int x R\,\zeta\,dx\,d\sigma+
                     \frac23\int x^3\omega F\,\zeta'\,dx\,d\sigma\\
    &= 9 e^{16}\int \omega^2\omega'\,\zeta\,d\sigma .             \tag{RD.24}
 \end{split}
$$
Indeed $\Im(G\mathcal L(\bar G\zeta))=-\omega'\zeta-2\omega\zeta'$ and the first term there cancels the side contribution of $-x^2(\mathcal L G)F/12$ in (RD.5). The $P_2$ contribution is parallel. All higher terms are negligible by the weighted estimates of RD6. For the second equality integrate (RG.1) against $x$, giving $\int xR\,dx=3e^{16}\omega^2\omega'$ since $\widehat H(-4)=e^{16}$. Also $\int x^3 F\,dx=\omega^2\widehat f(-4)=3e^{16}\omega^2/2$. Integration by parts in $\sigma$ finishes (RD.24). This nonzero functional proves (RF.2). The constant phase used for the calculation cancels from both determinant expressions.

Thus the correction through (RD.18) keeps the RF input. Any lower conclusion from that test uses the RF argument, not just the two strip orders. The construction provides actual suppression through these orders, with no assertion of zero loss or of a common geometry on which arbitrarily many corrections can be made.
