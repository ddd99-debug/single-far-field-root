Run_id: 20261221T110234Z_72b583be862b. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Use far field normalization by $e^{ir}/(4\pi r)$ and $\Phi=-\Im\,\mathrm{tr}\,V$. 

Prove the following single-envelope theorem. One can fix a finite mirror envelope without $J$-symmetry, $J(x,y,z)=(x,-y,z)$, with the specified (E7) jet, neither face having a rotational patch, with independent leading pressure directions on two arcs and **all** logarithms absent in the actual exterior expansion along the entire circle. It passes $\lambda_4(D)<1$ for its negative half $D$. Nevertheless (D.1) holds and excludes **every** legal matching buried face of this envelope. With one fixed cap inclusion as in D2 there is a uniform strictly positive lower bound for the loss. For the very same envelope, without that inclusion, there are legal completions of positive limiting difference volume with the exact isolated second and third chamber eigenvalues at one, uniformly gapped, and invertible full pressure projections exponentially small in norm, for which the actual auxiliary loss is strictly positive and tends to zero as in (R.1)–(R.2). This is neither an exact counterexample nor a general uniqueness assertion.

Verify also the asymmetric full-circle calibration (A) used for this existence result. The earlier three-lobe doublet construction in the proof is separate from the final one-envelope example. No general analytic continuation is assumed. Material, spectrum, pressure and physical wave are to be checked from the included arguments.. Proof:
# theorem thm:fixed_cap_and_resonant_collapse

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Use far field normalization by $e^{ir}/(4\pi r)$ and $\Phi=-\Im\,\mathrm{tr}\,V$. 

Prove the following single-envelope theorem. One can fix a finite mirror envelope without $J$-symmetry, $J(x,y,z)=(x,-y,z)$, with the specified (E7) jet, neither face having a rotational patch, with independent leading pressure directions on two arcs and **all** logarithms absent in the actual exterior expansion along the entire circle. It passes $\lambda_4(D)<1$ for its negative half $D$. Nevertheless (D.1) holds and excludes **every** legal matching buried face of this envelope. With one fixed cap inclusion as in D2 there is a uniform strictly positive lower bound for the loss. For the very same envelope, without that inclusion, there are legal completions of positive limiting difference volume with the exact isolated second and third chamber eigenvalues at one, uniformly gapped, and invertible full pressure projections exponentially small in norm, for which the actual auxiliary loss is strictly positive and tends to zero as in (R.1)–(R.2). This is neither an exact counterexample nor a general uniqueness assertion.

Verify also the asymmetric full-circle calibration (A) used for this existence result. The earlier three-lobe doublet construction in the proof is separate from the final one-envelope example. No general analytic continuation is assumed. Material, spectrum, pressure and physical wave are to be checked from the included arguments.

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


# Simultaneous removal of the exterior logarithms on the whole circle

## C1. What is being solved

Throughout this chapter a wall change means a change of the actual material and of the reflected material. We always solve the physical exterior problem again. We use the actual edge expansion E, the trace identities (T3), (T6), (T7), and Lemma P on annular changes. The circle radius $b$, the incident coefficient, frequency and direction, and the five-jet of $H$ are fixed.

**Theorem C.** Let the positive arm of a smooth one-seam pair have the fixed five-jet of O1, let the outer envelope be $J$-symmetric, and suppose its true free coefficient $c=c_2$ satisfies
$$
  \min |c|>0,\qquad
       \min\big|\Im(\bar c c')/\sin\theta\big|>0                   \tag{C.1}
$$
with the smooth extension at the endpoints. There exist arbitrarily small $C^2$ changes, in a prescribed seam collar and preserving that five-jet, making the *actual* exterior field have no logarithms of any order along the entire seam. The two sides of the changed $A$-wall join smoothly. The sixth wall jet is unchanged. The changes of $c$ can be made arbitrarily small in any prescribed finite angular norm. For each $n=10,14,\ldots$ one can instead arrange that degree $n$ is the first genuine logarithmic degree.

In particular, starting from the construction of Theorem O, one can arrange all the following simultaneously in the all-order statement, or at each indicated first logarithmic degree.

* The new pair is legal, has just the one visible crossing circle, no hidden common fluid, positive asymmetric volume and a connected difference chamber.
* The outer envelope has no rotational open patch, and the real leading pressure directions retain (O.5)–(O.6).
* The complete Dirichlet spectrum at one on the chamber is precisely a doublet, with the two real pressure projections forming an invertible matrix (O.11). Only the outer envelope need remain $J$-symmetric when imposing this last condition. The buried adjustments do not affect the exterior.

Absence of all exterior logarithms gives smooth one-sided exterior jets by E. This theorem imposes neither full Cauchy matching on the exposed face nor the vanishing of the Robin loss. In particular no extension across the whole face is inferred from the edge jets.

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

## C3. The missing scalar is supplied by an actual annulus

At a step $m$ write $T$ for the formal order $n=m+4$ polynomial obstruction using the actual free coefficients through $c_m$ and the specified wall jets, before adding two direct changes
$$
                    \Delta h_{m+1}=f,\qquad \Delta h_{m+3}=g .
$$
In taking the direct changes, keep the physical coefficients at their values for the *changed* shape. In other words, use the same coefficient list to evaluate both polynomials. For intermediate data where earlier rows may not vanish, one may simply define the polynomial by the ordinary recursion omitting logarithmic additions at all lower resonant degrees. Whenever the lower rows vanish this is the actual obstruction by E. The high-jet trace identity (T6) is algebraic in this polynomial, or follows by subtracting the recursions at fixed lower degrees. The order $n$ row is
$$
             T+\Lambda_m(f)+2cg=0,\qquad
             \Lambda_m(f)=\frac{L_0(cf)}{2(m+3)}-\frac{f L_0c}{6}.
                                                                    \tag{C.5}
$$
By (T7), for data held fixed the row is equivalent to the following three real equations, two of them function-valued,
$$
 \begin{split}
        &\ell_\omega(F)=0,\qquad
                    F=-(m+3)b^2\Im(\bar c T),\\
        &f=\mathcal S_\omega F,\qquad
        g=-\frac{\Re\{\bar c(T+\Lambda_m(\mathcal S_\omega F))\}}
                       {2|c|^2}. 
 \end{split}                                                        \tag{C.6}
$$
This recovers both real phases. In (C.6) the data will themselves depend on the unknowns through the full exterior problem and through the recorrection of earlier rows.

Take the annulus (P.2) with a real $D$ compactly supported in $(0,\pi)$ and extended evenly. Assume for the moment that any correction of earlier rows amounts to a smooth baseline converging to the starting shape as $\delta\downarrow0$, also with two derivatives in the bounded amplitude parameter $\lambda$. We justify that assumption below. Set the two high-jet displacements to zero in the physical shape for the moment. By (T3) the coefficient multiplying $c_m$ in $T$ is the nonzero real constant
$$
              \beta_m=\sigma\frac{m(m-2)(m+6)}{120b^2(m+1)(m+3)}.
$$
The lower physical coefficients and all wall jets through $m+3$ converge to their starting values by Lemma P and the baseline assumption. Equations (P.3)–(P.4) give, with subscript $0$ for the starting data,
$$
 \ell_\omega(F)=\ell_{\omega_0}(F_0)+
      \lambda\frac{4\sigma(m+3)\beta_m}{\pi(m-1)}\,
        \ell_{\omega_0}\left(\omega_0 D'
                          -\frac{m-4}{6}\omega_0'D\right)+o(1)      \tag{C.7}
$$
in $C^1$ of the bounded amplitude parameter. In particular at $m=6$ the quadratic term of (P.3) drops out of this projection. The coefficient in the last functional equals
$$
   \ell_{\omega_0}\left(\omega_0D'-\frac{m-4}{6}\omega_0'D\right)
       =\frac23\int_0^\pi D\frac{\omega_0'}{\omega_0}
                                      |\omega_0|^{-\gamma}\,d\theta,
                                                                    \tag{C.8}
$$
by ordinary integration by parts on the compact support. Choose $D$ of one sign supported where $\omega_0'/\omega_0$ has a strict sign, possible near a simple endpoint. We have obtained a nonzero scalar slope. Take a finite interval centered at the root of the limiting affine function. For sufficiently small positive $\delta$ the exact scalar equation has an interior simple root. No uniform bound on these intervals as $m$ increases is needed.

## C4. Extensions of real jets and the finite correction chart

Here we prove the recorrection assertion required above and show that (C.6) holds with the two direct changes physically implemented. Work on a fixed small collar of the *whole* $A$-wall in the graph coordinate $u$, using functions supported inside it. For $k,s$ nonnegative integers use the mixed norm $C_u^k C_\theta^s$ of all derivatives through the indicated orders. The even symmetry in $\theta$ is imposed on every perturbation. To implement a degree $r$ jet $v(\theta)=\sum_{l\ge0}v_l\cos(l\theta)$ put
$$
        \mathcal E_r^\tau v
            =u^r\sum_{l\ge0} v_l\cos(l\theta)
                     \zeta((1+l)^B u/\tau),                       \tag{C.9}
$$
where $\zeta$ is smooth even, one near zero and supported in $(-1,1)$. Here $B$ is a positive integer fixed at the given step and $\tau>0$ is small. For smooth input the result is smooth, with just the one nonzero Taylor coefficient $v$ in degree $r$. This follows by uniform termwise differentiation of every finite order, since the Fourier coefficients decay faster than any polynomial. This definition implements both sides of the seam and has no separate junction error.

The general estimate needed below is
$$
 \|\mathcal E_r^\tau v\|_{C_u^k C_\theta^{s+L}}
        \le C\,\tau^{r-k}\|v\|_{C^s}
       \quad(k<r,\ B(r-k)>L+1,\ 0<\tau<1).                        \tag{C.10}
$$
Each term with $i\le k$ radial derivatives uses the factor $\big(\tau/(1+l)^B\big)^{r-i}$, and $|v_l|\le C_s(1+l)^{-s}\|v\|_{C^s}$. This proves (C.10). Conversely for a previously fixed extension with $B,\tau$ fixed, any output norm $C_u^k C_\theta^{s+L}$ is bounded from $C^{s+L'}$ with a fixed loss $L'$ independent of $s$. One can take $L'=L+B\max(k-r,0)+2$. These two estimates permit later steps to use higher radial derivatives of earlier charts without a loss increasing with the angular index.

We give the precise induction assertion. At the end of step $m$ the actual smooth graph $H^{[m]}$ has all rows through $m+4$ zero. There is a correction map $R_m(X)$, $R_m(0)=0$, consisting of a finite list of amplitudes for previously chosen annuli and functions for previously chosen extensions (C.9), including those of this step. We also use $R_m$ to denote their combined graph displacement. For every sufficiently small smooth extra displacement $X$ with zero jets through $m+3$,
$$
                        H^{[m]}+X+R_m(X)                          \tag{C.11}
$$
again solves the rows through $m+4$. The size required of $X$ is smallness in a fixed finite norm only. For each $s\ge s_m$, the map to the coefficient list (circle functions in $C^s$ and finitely many scalars) is locally real analytic on inputs of finite $C_u^m C_\theta^{s+L_m}$ norm inside a fixed neighborhood of zero in the *base* norm $C_u^m C_\theta^{s_m+L_m}$. The integers $s_m,L_m$ are fixed during the step. Larger angular norms need not be small. The formulas for different $s$ agree.

For this assertion allow Banach inputs $X$ with zero jets through $m$ only. In the equations used to define the correction, direct changes of higher Taylor coefficients of $X$ are labeled zero, whether or not those coefficients exist. This defines analytic auxiliary maps without making any Taylor claim for low-regularity inputs. The input $X$ is always included in the *physical graph* used to extract $c_l$, $l\le m$, for which $C_u^m$ and enough angular derivatives suffice by E. Direct jets of the controlled extensions are likewise recorded by their indicated labels. For a smooth $X$ with zero jets through $m+3$, all labels agree with the true jets after the solution is shown smooth. Only this latter case is used to assert the physical conclusion (C.11).

### Induction step

At $m=6$ there is no older chart or previous nonautomatic row. Otherwise set $p=m-4$ and take the old chart at $H^{[p]}$, writing $R_p$ for its combined correction. At the first step write $H^{[p]}$ for the given starting graph and $R_p=0$. Put
$$
 \begin{split}
      Y&=X+\lambda F_\delta+\mathcal E_{m+1}^\tau f+
                                       \mathcal E_{m+3}^\tau g,\\
      H_{\rm real}&=H^{[p]}+Y+R_p(Y). 
 \end{split}                                                        \tag{C.12}
$$
The two extensions use a new $B$ chosen below. When $\tau=0$ in the auxiliary formulas the extensions are the zero operators into $C_u^m$, and their direct jet labels in (C.5) remain $f,g$. For $\tau>0$ they are actual two-sided wall motions.

First set $X=0,\tau=0$. If $p\ge6$ then $\|\lambda F_\delta\|_{C_u^p C_\theta^s}=O_s(\delta)$ for every fixed $s$ on bounded $\lambda$ intervals, also under two amplitude differentiations. The correction $R_p(\lambda F_\delta)$ converges to zero in every required finite mixed norm, with the same parameter differentiability, by the old chart and the fixed-extension bounds after (C.10). This proves precisely the baseline assumption of C3, since
$$
          H_{\rm real}=(H^{[p]}+R_p(\lambda F_\delta))+\lambda F_\delta .
$$
The earlier equations hold for this real geometry before the provisional new jet labels are used. A change of direct jets of degrees $m+1,m+3$ cannot affect the earlier polynomial rows at fixed physical coefficients.

Consequently choose a finite small $\delta$ and a simple root $\lambda_*$ in (C.7). At this fixed $\delta$ use (C.6) to obtain smooth $f_*,g_*$. All inputs other than the direct labels in (C.6) at $\tau=0$ are independent of $f,g$. We next justify in detail the regularity of the full system with nonzero $\tau$.

At the input $Y$ in (C.12) form the actual coefficients through $m$ from $H_{\rm real}$, and use the old control list for the lower direct jets of $T$. Include the starting jets unchanged at the new controlled degrees when computing $T$, since the new direct terms are separately included by (C.5). Old extensions have their single nonzero jet at lower degrees, and annuli have zero jets. The map from $Y$ to this data, followed by the right sides in (C.6) including the scalar functional, sends
$$
          C_u^m C_\theta^{s+L_m}\longrightarrow
                      C^{s+1}\times C^{s+1}\times\mathbb R          \tag{C.13}
$$
locally analytically for $s\ge s_m$ sufficiently large and a finite loss $L_m$ independent of $s$. In this assertion $Y$ is regarded as a graph input, with no direct labels at the new degrees and zero jets through $m$. Here are the bounds behind (C.13).

1. Use $q=s+3>\gamma$ in the transport solve of C2. It suffices to control $T$ in $C^{s+3}$ and $c$ in $C^{s+5}$. Indeed this gives $\omega$ in $C^{s+4}=C^{q+1}$ and covers the derivative lost in division by the endpoint variable in C2. Hence $\mathcal S_\omega F$ is controlled in $C^{s+3}$, and computing the new $g$ uses two derivatives of $\mathcal S_\omega F$. The polynomial recurrence through $n$ uses a finite number of angular derivatives of the free coefficients and wall jets, bounded for instance by $2n$ as each recursion uses at most two additional derivatives. Thus $C^{s+4+2n}$ on these data suffices.
2. By E the true extracted amplitudes need $C_u^m C_\theta^{s+4+2n+2m+6}$ on the graph, with the exterior field pulled back in the prescribed collar. The pullback is analytic by the exact exterior formulation of O2. On this fixed collar one may always use its displayed quadrant map in model units, since all perturbations are supported inside a smaller collar. The pullback outside uses transverse cutoffs as there.
3. For the old list, use the fixed-extension bounds after (C.10) with $k=m$ and the induction assertion for $R_p$. This uses at most a fixed further loss depending on $m$ and the old extensions, independent of $s$. Increase $L_m$ by this amount and by $L_p$ if needed. Increase $s_m$ to cover the earlier base indices. These estimates hold locally at every input at which the old base chart is defined, the graph stays close in the base norms required for the pullbacks, and (C.1) holds. Smoothness at higher orders uses the same physical inverse and only boundedness of each higher norm locally. The base neighborhood can be taken common to all higher indices.

In particular (C.13) holds in a neighborhood of the chosen input $Y=\lambda_*F_\delta$. The old chart's smallness condition is met in its lower-radial-order norm by choosing $\delta$ small. The $C_u^m$ norm of this finite annulus may be large. The actual exterior pullback requires smallness only in a Lipschitz displacement from the previously admissible structure, which follows here from $\delta^{m-4}\to0$ and the older corrections. The higher bounds in E are local finite bounds at this graph, without any uniformity as $\delta\to0$.

Choose $B>L_m+2$ in both new extensions so that (C.10) holds into the input space of (C.13). Take $X$ in $C_u^m C_\theta^{s_m+L_m}$ with the stated zero jets. Use the residuals $f$ minus its right side in (C.6), $g$ minus its right side there, and the scalar $\ell_\omega(F)$, on
$$
                       C^{s_m}_{\rm even}\times C^{s_m}_{\rm even}
                                                  \times\mathbb R .
$$
At $X=0,\tau=0$ the derivative in $(f,g,\lambda)$ is triangular, with identity on the two function components and a nonzero scalar derivative after them. The maps are analytic in the graph inputs and the unknowns. In this application one can regard the two extension operators themselves as bounded linear operator parameters with initial value zero. By (C.10) their norms into the required graph space tend to zero as $\tau\downarrow0$. The Banach implicit function theorem thus gives a solution near $(f_*,g_*,\lambda_*)$ for all sufficiently small $\tau>0$, analytic for $X$ in a base neighborhood of zero. No derivative of the cutoff as a function of $\tau$ at zero is needed.

Fix such a positive $\tau$. Formula (C.13) improves the angular regularity of each of $f,g$ by one derivative whenever $X$ has the stated higher regularity. Indeed if the unknowns are locally analytic in $C^s$ for inputs of finite $C_u^m C_\theta^{s+L_m}$ norm in the base neighborhood, use (C.10), (C.12), (C.13) and their actual equalities in (C.6) to get the same local analyticity in $C^{s+1}$ on inputs of the next regularity. The scalar has already been solved in the base norm. Induction gives every finite index on this same base neighborhood. All old coefficients inherit the required regularity by (C.12). Thus smooth $X$ gives smooth controls. For convergence as the extension operators go to zero at $X=0$, the same argument gives convergence in any fixed finite index at fixed $\delta$, by induction using (C.10) at that index. This avoids a smallness requirement for infinitely many operator norms simultaneously.

At $X=0$ set $H^{[m]}=H_{\rm real}$ in (C.12) with these solved controls. At other inputs subtract from the whole control list its value at zero, including the old corrections evaluated at the respective $Y$. This defines $R_m(X)$ in (C.11) with the asserted analytic bounds. If $X$ is smooth with zero jets through $m+3$, then $Y$ is smooth and has zero jets through the previous threshold $p+3=m-1$. Thus the old equations hold for $H_{\rm real}$ by the old chart. All labels at the present step are now true, so E and (C.5)–(C.6) give the actual new equation. This proves the induction assertion.

## C5. Smooth limit with the actual physical equations

At step $m$ the change $H^{[m]}-H^{[p]}$ can be made arbitrarily small in $C^{m-4}$, or in $C_u^{m-4} C_\theta^j$ for any fixed finite $j$. First, the bare annulus in (C.12) at $\tau=0$ has this bound of order $O_j(\delta)$, and the earlier corrections converge in every fixed smooth norm. The actual new $c$ approaches the old one in every prescribed finite angular norm by Lemma P. Then at the chosen finite $\delta$ let $\tau$ be small. The new extensions and the further changes of old corrections are small in the indicated norms by (C.10), the bootstrap just proved and the old chart. The new $c$ is close to the value at $\tau=0$ by E. There is no need to keep the cost small in the norm of the very highest new jet.

Carry this out for $m=6+4j$, $j=0,1,\ldots$, with summable bounds for $C^{m-4}$ changes and summable $C^2$ changes of $c$, imposing any desired additional finite angular order on $c$. Use sufficiently small totals for the geometry and (C.1). Smallness of $c$ in $C^2$ controls the endpoint ratios in (C.1) by evenness. Each individual graph remains smooth, and the graphs converge in $C^\infty$ since the controlled orders tend to infinity. They have the same five-jet and sixth coefficient. The positive-sided annuli and two-sided extensions in this process are changes of a single smooth wall and their limit is smooth across the seam. At every fixed degree the pulled-back outgoing fields converge locally in energy by continuity of the exterior inverse, and the free amplitudes converge in the required angular orders by E. Every finite row is exactly zero from its step on, hence also zero in the limit. The expansion E then gives ordinary Taylor polynomials of all orders and differentiated remainders, in particular smoothness up to the seam on the exterior side. This proves the first assertion in C1.

To arrange a specified first logarithmic degree $n=m+4$, first solve through degree $m$. At $m=6$ use the given automatic degree-six compatibility. Use the old chart with the extra displacement
$$
                X=\lambda u^{m+3}\zeta(u/\epsilon).
$$
It is small in $C_u^m C_\theta^j$ for every fixed $j$ and bounded $\lambda$, with size $O(\epsilon^3)$. The old correction if present tends to zero in every required fixed smooth norm. Thus $c_l$ through $m$ converge to the previous actual values while the only direct new jet is $\Delta h_{m+3}=\lambda$. By (C.5) we obtain
$$
                          T_n=T_n^{\rm old}+2\lambda c^{\rm old}+o(1).
$$
One of $\lambda=0,1$ gives an actual nonzero row for small finite $\epsilon$, while all earlier ones still vanish. This proves the additional finite-order assertion, with a real obstruction that excludes every smooth completion of the chosen exterior.

## C6. Keeping the geometric and spectral tests

Start at the $J$-symmetric Theorem O geometry with sufficient room in (O.5), with the two buried derivative tests of O8, and with an unaltered neighborhood of their test circle. All changes above can be made inside a smaller seam collar, leaving these buried neighborhoods untouched. Require small total $C^2$ cost and the indicated small $C^2$ cost for the free coefficient $c$. Then topology, clearance, (O.5)–(O.6), and the fixed full cluster neighborhood of O5 persist. At the end first restore the doublet in the even and odd sectors by buried changes as in O5. The derivative tests of O8 persist by local regularity away from the changes and energy convergence of the spectral projections. With the newly computed exterior pressure use O8 to restore the invertible projection by changing the buried side and dropping $J$ there. These operations leave all exterior compatibility equations untouched. There is no assertion of a uniform gap along an unbounded family with varying initial neck size or collar scale.

For completeness, the absence of any open rotational patch can also be preserved. Unlike finite-order strict tests, this need not follow merely from a small perturbation. We give the additional argument.

### Small effect of localized one-jet changes after correction

Fix one of the finite charts (C.11) at a smooth input in its base neighborhood. Consider a fixed open patch of the positive arm compactly contained away from the seam, also allowing its $J$-image. In that patch take a graph direction $X_\epsilon$ with prescribed bounded one-jets at finitely many distinct points, each component supported on a patch of diameter $O(\epsilon)$ around its point and its reflection. We take each as its affine jet times a rescaled cutoff, so its size is $O(1)$ and first derivatives are $O(\epsilon^{-1})$. At each fixed finite chart the derivative of its correcting coefficient list in this direction tends to zero in every fixed finite angular norm.

Here are details. First, for any fixed smooth current geometry the direct shape derivative of each true free coefficient in this direction is small in every fixed angular norm. Implement the graph motion by a three-dimensional displacement $V_\epsilon$ supported over the indicated patch in a tube of depth $O(\epsilon)$, in the graph direction, extended by an additional scaled transverse cutoff. Use the reflected displacements on the other patches. Its $H^1$ norm is $O(\epsilon^{1/2})$. Differentiate the pulled-back truncated problem with the incident wave unchanged. The derivative of the form applied to the base solution has dual norm $O(\epsilon^{1/2})$, since it involves only $V_\epsilon$, its first derivatives, and bounded field values and gradients on the fixed smooth patches. Hence the material derivative has that energy bound. It is a homogeneous field in an unchanged smaller seam tube, so E gives the stated derivative estimates there. This argument uses a convenient extension to estimate a derivative that is intrinsic to the graph, with the pullback equal to the identity in the smaller seam tube.

Next argue inductively through the charts. At fixed new unknowns in (C.12) the variation of $Y$ is $X_\epsilon$. The older correction has small derivative in every required norm by induction, evaluated at the smooth input $Y$. Hence all lower labels have small derivatives and all changes of the actual graph other than the direct localized direction are small in any fixed mixed norm by the fixed-extension bounds. The preceding energy estimate handles the direct change of the exterior coefficients. Thus the derivative of the residual in (C.6) at fixed new unknowns tends to zero in the base norm and in each required higher angular norm. The inverse derivative in the base implicit system is bounded at the fixed smooth input, shrinking the base neighborhood if necessary. So the solved controls have small derivatives there. The gain in (C.13), applied to the derivative in the unknowns at this fixed input, then gives smallness at every higher angular index by induction, using the already small inhomogeneous derivative at fixed unknowns. The total older correction now has the same property by the chain rule. This proves the assertion, also after re-centering a finite chart at a nearby smooth input. No bounded inverse on the full space of remote-to-face responses is used.

It follows that in any such subpatch away from $y=0$ we may attain the six independent rows $(\mathbf n,\mathbf X\times\mathbf n)$ of O6 after exact recorrection. Choose six points with a nontrivial determinant as a function of their graph one-jets, by the open-position and open-normal argument in O6. Take the eighteen localized jet directions, reflected at $J$, for value and two tangential derivatives at these points. The derivative from their amplitudes to the resulting corrected one-jets tends to the identity as $\epsilon\downarrow0$, by the preceding assertion. Fix a sufficiently small positive $\epsilon$. The ordinary inverse function theorem shows that the corrected jets fill an open neighborhood. The determinant is analytic in the pointwise jets and is not identically zero there, so one can make it nonzero by an arbitrarily small such change. Each such input has zero direct jets at the seam. No degeneration of actual geometric norms in this existence statement is needed since the amplitudes may be taken arbitrarily small after $\epsilon$ is fixed.

Use a countable basis of patches in the positive open collar off $y=0$, with closures away from the seam, taking one patch and its reflected partner at a time. At step $m$ of the infinite construction, after solving its equations, enforce the rank on the next patch using its chart. Re-center the chart at this new smooth graph by replacing $R_m(X)$ by $R_m(X_*+X)-R_m(X_*)$ for the accepted input $X_*$. This keeps the induction assertion since $X_*$ is supported off the seam. The extra change can be as small as needed in the finite norms of that step. Impose on future $C^1$ changes a summable tail smaller than the persistence radius of the finitely many tests already obtained. For example for each new test reserve a positive tolerance for its determinant via $C^1$ continuity and allot the later steps successive geometric fractions of that tolerance. At each finite step only finitely many upper bounds are imposed. The smooth limit then meets all tests. At a fixed first logarithmic degree one can instead apply Baire's theorem in the finite chart for the previous rows to smooth extra inputs supported in the collar and flat at the seam, keeping the strict nonzero test in an open neighborhood. The same jet argument gives openness and density for each patch. If there is no previous chart use the direct jet variations. Outside the modified collar the original exterior already has no rotational open patch by O6. This completes Theorem C.




# The external calibration without reflection in the axial plane

## A1. Statement

Use the same geometry and five-jet as in Theorem C. The reflection $M$ interchanging the two materials is retained, as is its symmetry of the true exterior field. We now remove the extra assumption of $J$-symmetry, where $J(x,y,z)=(x,-y,z)$.

**Theorem A.** The assertions in C1 about removal of all exterior logarithms or prescription of the first logarithmic degree hold without $J$-symmetry when
$$
      \min |c|>0,\qquad \omega=\Im(\bar c c')\ \text{has exactly two
                              zeros, both simple}.                 \tag{A.1}
$$
An outer envelope not preserved by $J$ can thus be used in the finite geometric construction, with no rotational open patch, with two independent leading pressure directions on the two arcs and with (O.11) for the full isolated doublet. Under (A.1) the ratio involving $\sin\theta$ in (O.5) is no longer required or asserted. The lower bound for the arc matrix in (O.6) still holds in the concrete construction with sufficiently small perturbations. All wall and amplitude controls are real, and the fields are always those for $e^{iz}$.

Here are the changes to the proof in C2–C6. In particular we address the moving singular endpoints of the transport equation, the additional compatibility conditions, and rank restoration in the absence of a parity decomposition.

## A2. The transport equation on a full circle

Let $m=6,10,14,\ldots$, $\gamma=m/6$, and denote the two simple zeros by $\alpha,\beta$ in cyclic order, using nearby lifts on a real interval. The quantities $T,F,\Lambda_m$ in C3 use precisely the same formulas. We solve
$$
                  \omega f'-\gamma\omega' f=F
$$
on the circle with no parity requirement. The functions are real. Fix an integer $q>\gamma+1$.

**Nonintegral $\gamma$.** On each complementary arc there is a single scalar condition
$$
                 \operatorname{FP}\int_{\text{arc}}
                         \frac{F}{\omega|\omega|^\gamma}=0.          \tag{A.2}
$$
Here a finite part uses distance to the respective endpoint and drops all diverging powers. At a zero write $x$ for signed angle relative to the zero and $\omega=xw(x)$ with $w(0)\ne0$. Set
$$
          f=|w|^\gamma v,\qquad B=F/(w|w|^\gamma).
$$
Then $xv'-\gamma v=B$. The unique regular branch is
$$
 v(x)=\sum_{0\le j<q}\frac{B_j x^j}{j-\gamma}
       +\int_0^1 t^{-1-\gamma}
                  (B(tx)-P_{q-1}B(tx))\,dt .                       \tag{A.3}
$$
It is $C^q$ on the whole signed neighborhood by the estimate in C2. Neither side admits a further $C^q$ homogeneous term. Matching the two regular endpoint primitives on an arc is precisely (A.2), since $f/|\omega|^\gamma$ has derivative equal to the integrand and its regular endpoint expansion has no constant term. Thus the two conditions suffice globally and the solution is unique.

**Integral $\gamma=k_0$.** This is always an odd positive integer. At the two zeros now use
$$
      f=w^{k_0}v,\qquad B=F/w^{k_0+1}.
$$
The local conditions are
$$
         B_{k_0}(\alpha)=0,\qquad B_{k_0}(\beta)=0                 \tag{A.4}
$$
where the notation denotes the coefficient of $x^{k_0}$ in the respective signed-coordinate expansion. Indeed these are the resonant coefficients of $xv'-k_0v$. When they vanish the formula (A.3) with the resonant summand omitted gives a local solution on the signed neighborhood. Its only additional $C^q$ freedom is the same constant times $x^{k_0}$ on both sides, since the derivative of order $k_0$ must agree. The remaining periodic condition is
$$
            \operatorname{FP}\oint\frac{F}{\omega^{k_0+1}}=0.        \tag{A.5}
$$
To see this, divide each local solution by $\omega^{k_0}$, getting a primitive with a finite principal part in the signed variable and a common free constant. Away from the zeros integrate its derivative $F/\omega^{k_0+1}$. Transport around one cycle adds precisely the sum of the two finite-part integrals to the free constant. This proves both necessity and sufficiency. The kernel is spanned by $\omega^{k_0}$ and we fix the solution by requiring $f=0$ at one preselected regular point away from both zeros. The choice imposes no extra equation on the data.

For using these formulas off the compatibility set, in (A.2) subtract two fixed smooth bumps supported in the respective arc interiors, times the two ratios of residual integrals to the corresponding nonzero bump integrals. In the integral case first subtract two smooth local functions supported near their respective zeros with unit $B_{k_0}$ coefficients there, times the two residuals in (A.4). One may use $x^{k_0}w(0)^{k_0+1}$ times a fixed translated cutoff equal to one near zero. Evaluate (A.5) on this corrected right side and subtract one fixed interior bump times the corresponding integral ratio. Its denominator is nonzero by a one-sign choice of bump. Denote the two or three residuals in these procedures by $\mathcal L_\omega(F)$ and the solution for the adjusted right side by $\mathcal S_\omega F$. These maps are linear in $F$ for fixed $\omega$. With this choice, the three lines of (C.6), using the vector equation $\mathcal L_\omega(F)=0$ for the first line, are sufficient for the physical polynomial equation (C.5), and necessary with the chosen normalization in the integral case.

**Dependence on moving zeros.** For $\omega,F\in C^{q+6}$ in a neighborhood satisfying (A.1), these maps are $C^2$ into the scalar list and $C^q$, respectively. Here are details to avoid treating variable evaluation as analytic in a fixed finite norm. The two simple roots depend $C^2$ on $\omega$ by the scalar implicit function theorem. Use fixed-size disjoint signed-coordinate neighborhoods of the roots, with a fixed smaller size for the local formulas. Translation by a variable amount is $C^2$ from $C^{q+6}$ to $C^{q+4}$ jointly with that amount, by differentiating the translate twice and using uniform continuity of the derivatives. Division of the translated $\omega$ by $x$ loses one further derivative by the integral formula for a difference quotient. Thus $w$, $B$ and the local data have $C^2$ dependence into $C^{q+3}$, and the local power and coefficient operations are smooth with $w$ bounded away from zero. Formula (A.3) can be used with the Taylor degree increased to $q+1$, giving $C^2$ dependence of the primitive solutions into $C^{q+2}$. Its value agrees with the formula of degree $q-1$ whenever both are defined, since integrating the additional monomials recovers the corresponding summands. In the integral case the local solution with the resonant coefficient fixed to zero also has this property. Finite parts can equivalently be evaluated by subtracting these Taylor terms inside the fixed neighborhoods and integrating an integrable remainder, adding the explicit elementary finite parts. Away from the zeros ordinary primitives and their constants are computed at the fixed offsets and at regular points. The compatibility projection above uses translated smooth test functions, scalar multiplication and division by nonzero scalars. Finally translate the local solutions back using the reserved two derivatives and glue over overlapping regular regions where the corrected primitives agree. This proves the claimed $C^2$ dependence with a fixed loss independent of $q$.

## A3. Vector control by the true annular changes

Use the single radial profile in (P.2) with $\lambda D$ replaced by
$$
                     D_\lambda=\sum_{j=1}^{d_*}\lambda_j D_j
$$
where $d_*=2$ in the nonintegral case and $3$ otherwise. Lemma P applies on bounded boxes with one derivative in the parameters. Indeed the support, chart and scaled estimates in P2 hold on a complex polydisk of radius $\epsilon\delta^{4-m}$ in each variable after reducing $\epsilon$ by a fixed factor. The linear part adds and the real quadratic term for $m=6$ is $\kappa cD_\lambda^2$ by polarization. The compactness and derivative estimates of P4 apply to each parameter and to mixed derivatives through order two. No $J$-evenness of $D$ was used in P.

Consequently the analogue of (C.7) has limiting affine map with matrix columns
$$
      \frac{4\sigma(m+3)\beta_m}{\pi(m-1)}
         \,\mathcal L_{\omega_0}
            \left(\omega_0 D_j'-(\gamma-2/3)\omega_0'D_j\right).     \tag{A.6}
$$
Here $\omega_0$ belongs to the geometry at the beginning of this step. The functionals themselves depend on $\omega$, but $\omega\to\omega_0$ with a parameter derivative in every required fixed angular norm, by P. Use the dependence just proved.

For nonintegral $\gamma$, take one one-sign compactly supported $D_j$ on each of the two open arcs where $\omega_0'/\omega_0$ has a strict sign. The integral calculation (C.8) is unchanged on each such interval, so the matrix is diagonal and invertible. For integral $\gamma=k_0$, take $D_j=x^{k_0}$ near each of the two respective zeros with disjoint cutoffs. Writing $\omega_0=xw(x)$ shows
$$
       \omega_0 D_j'-(k_0-2/3)\omega_0'D_j
              =\tfrac23 w(0)x^{k_0}+O(x^{k_0+1})
$$
there. Thus the first two scalar rows have independent nonzero diagonal entries on these two columns. Use a third $D_j$ supported on a regular interval with $\omega_0'/\omega_0$ of strict sign. It leaves the first two rows zero, and (A.5) gives by integration by parts
$$
        \frac23\int D_j\,\frac{\omega_0'}{\omega_0}
                                             \omega_0^{-k_0}\ne0
$$
for a one-sign choice. Hence the three-column matrix is invertible.

Take a bounded open box about the finite affine root. The exact residual map with $\tau=0$ tends to this invertible affine map in $C^1$ on a closed smaller box containing the root in its interior. Multiplying the residual by the inverse limiting matrix and subtracting from the identity gives a contraction on a small closed ball about the root for sufficiently small $\delta$, with derivative norm less than $1/2$ and center drift less than half its radius. This gives an actual root with invertible derivative.

Use the proof of C4–C5 with the following finite modifications.

1. Use both sines and cosines in the extension (C.9), with the same frequency cutoff. Its bounds hold by applying them separately to the two Fourier series of coefficients.
2. In the chart assertion require local $C^2$ dependence instead of analyticity at each angular index. In (C.13) use $q=s+3$ as there and supply $F,\omega\in C^{q+6}$ by increasing the loss $L_m$ by at least six derivatives at this step before accounting for the older chart. This is a fixed further loss independent of $s$. Composition with the old $C^2$ chart is valid by the fixed-extension estimate, since the older index can be raised by any required finite amount. Take $B>L_m+2$ as in C4. The old correction applied at the vector annulus converges to zero in every needed fixed norm with two parameter derivatives since the annulus is $O(\delta)$ in the old input norm. Thus the varying-baseline hypothesis of P still holds.
3. The base implicit derivative now has the finite invertible block from (A.6) perturbed by $o(1)$, in addition to the two identity function blocks. The $C^2$ implicit function theorem on the base spaces, with the extensions as operator parameters, applies exactly as in C4. The higher-index bootstrap uses the right sides of (C.6) and (C.13), now as $C^2$ maps into a space with one more angular derivative. Composition of these maps preserves two parameter derivatives at each finite stage. The chart remains valid on smooth inputs with the prescribed vanishing jets, since the lifted data and labels agree exactly there.
4. Small $C^2$ changes of $c$ preserve the two simple zeros and nonvanishing by $C^1$ continuity of $\omega$ and compactness off the two neighborhoods. Hence the summable construction in C5 and the prescribed first nonzero row both apply. In the localized one-jet argument of C6 omit the reflected $J$-images. Smallness of that derivative used only the bounded implicit inverse, differentiability of the chart, and the regularity gain. It consequently persists here.

This proves the exterior assertion of Theorem A. The singular zeros were allowed to move at every step.

## A4. An actual non-$J$ envelope with the complete spectral tests

Take the dihedral geometry O4. We first strengthen the buried derivative property used in O8. On the fixed buried collar circle there, the real vector
$$
                   p(\theta)=(p_+(\theta),p_-(\theta))^{\mathsf T}
$$
never vanishes and winds once, with either orientation, about zero. Indeed $p_-$ has a strict sign on the open upper semicircle and the opposite sign on the lower one. At $0,\pi$ the rotated odd eigenfunction has nonzero derivatives of opposite signs by the half-chamber argument in O8: those two points lie in opposite rotated half chambers, and the outward derivative of the respective positive or negative ground branch has opposite signs there. The rotated function is a fixed linear combination of the two basis functions, so $p_+$ at these two points has opposite signs. The two open half-plane paths of $p$ join opposite rays of the horizontal axis, giving degree $1$ or $-1$ after normalization. In particular for **every** real unit doublet vector $\psi$ there is a point of this circle at which $p_\psi=0$ but the derivative of its orthogonal partner is nonzero.

This property persists after sufficiently small $C^1$ pullback changes with the wall near the fixed buried circle unchanged and the cluster restored to one. Indeed take the nearby real basis by spectral projection and orthonormalization. The boundary derivatives converge uniformly on the circle by local regularity of the unchanged homogeneous equation and convergence in energy. Nonvanishing and degree persist. This argument is independent of $J$ at the changed geometry.

Use the small positive-arm changes of O6, or simply a small smooth perturbation away from the seam that breaks $J$, together with a small nonconstant sixth jet. Impose a strict $J$ asymmetry on a patch outside the collar to be used in the calibration. The smallness condition (A.1) and the lower bounds on the two arcs persist by O3 and continuity in E. Generic small changes as in O6 without imposing $J$ give no rotational open patches while preserving these strict conditions. The graph changes for Theorem A are confined to the prescribed smaller collar, so the $J$ asymmetry remains. Apply C6 with the modifications in A3 for the rotation tests in that collar. Choose total geometric $C^2$ cost small, and keep the free coefficient close in $C^2$. The three-control full matrix argument of O8 restores the doublet at one after the exterior calibration, with all fixed buried tests maintained. Here the full matrix is required even for the first restoration, because the parity subspaces need no longer exist.

If the actual matrix $P$ in (O.11) were zero, take any real unit doublet vector $\psi$ and $h=g_1$. If it has rank one, take $\psi$ from the right kernel and $h$ from the left kernel. In each case $h$ is a nonzero function by pressure independence. Use the compatible field $Y$ of O8 with trace $h$. If every preserving derivative in (O.12) were zero, then with $\xi$ denoting the doublet partner one would have
$$
               p_\psi p_Y=A p_\psi^2+B p_\psi p_\xi+D p_\xi^2
$$
on the buried face. The degree test above implies $D=0$. Boundary Cauchy uniqueness then gives $Y=A\psi+B\xi$ on the chamber, impossible since $h\ne0$. Thus in the zero-matrix case some preserving variation first makes it nonzero. In the rank-one case the derivative along some preserving curve has nonzero left-kernel versus right-kernel entry, so the determinant has nonzero derivative. These steps can be taken arbitrarily small along smooth compactly supported speeds, so the winding property persists if a second step is needed. Restoration and both rank changes use only buried controls. This proves the spectral and geometric assertions with $JO\ne O$ for the regular union $O$.

The argument constructs mirror candidates beyond a $J$-parity exclusion. Invertibility of two pressure projections and smooth exterior edge jets still do not prescribe equality of the entire two pressure functions with the two-mode normal trace space.


### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. We prove below that $g=sG(\theta)+O(s^{2-1/16})$ with smooth coefficients and differentiated estimates. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.



# A cap test independent of seam logarithms, chamber parity and topology

## D1. A spectral inequality for the maximal half of the envelope

Let $O$ be a fixed regular union as in the one-seam mirror problem. Write $D=O\cap\{x<0\}$, so every allowed chamber $Q$ lies in $D$. Here $D$ is bounded, connected and Lipschitz. Let $\lambda_j$ and $\psi_j$ be its complete Dirichlet eigenvalues in increasing order with multiplicities and a real orthonormal eigenbasis. Assume there is a patch of the exposed face $\Sigma$ across which the **actual** exterior solution $Z$ has a Helmholtz extension $\widetilde Z$ into a connected inner collar $K\subset D$. More precisely assume $K=D\cap U$ for a small open neighborhood $U$ of the patch, with smooth wall there, the outer side connected through the patch to the inner side in $U$, and
$$
                   \widetilde Z\ne0\quad\text{in }K.
$$
We will verify all these assumptions for real nonrotational envelopes.

Set
$$
   S=\operatorname{span}_{\mathbb R}
             \{\Re\widetilde Z|_K,\Im\widetilde Z|_K\}
                   \subset L^2(K;\mathbb R).
$$
This space has dimension two. Otherwise a nonzero real combination vanishes in the extension, hence by continuation in the exterior. At infinity that would force a nonzero combination of $\cos z,\sin z$ to tend to zero, which fails even along lines with fixed $z$ and unbounded transverse coordinate. For $L\ge2$ with $\lambda_L<\lambda_{L+1}$ set
$$
 s_*=\min_{v\in\operatorname{span}(\psi_2,\ldots,\psi_L),\
                       \|v\|_{L^2(D)}=1}
                  \|(1-\Pi_S)v|_K\|_{L^2(K)} ,
$$
where projection is in the real Hilbert space on $K$. Thus $s_*^2$ is the smallest eigenvalue of the finite Gram matrix of the projected restrictions.

**Cap test.** If
$$
                \lambda_2+s_*^2\lambda_{L+1}>1+s_*^2,               \tag{D.1}
$$
then no allowed buried wall can give equality of the complete complex far fields for this envelope.

Indeed equality would identify $U_A$ with $Z$ on the exterior by Rellich and uniqueness. The patch of $\Sigma$ is interior to $G_A$. Hence $U_A$ agrees with $\widetilde Z$ just inside $K$ by continuation. Follow any path from such a point in $K$ to another point in $K$. A first contact with the closed material $\overline A$ would have $U_A=0$ there and hence $\widetilde Z=0$, impossible. Thus $K\subset Q$ and $U_A=\widetilde Z$ in $K$. The real and imaginary parts of $U_A$ on $Q$ are Dirichlet modes at one, by the true zero wall on $I$ and the zero trace on $\Sigma$, and are independent by their restrictions to $K$. Extend by zero into $D$. A real unit combination in $L^2(D)$ can be chosen perpendicular to $\psi_1$. Call it $w$. Then $w\in H^1_0(D)$ with Rayleigh quotient one and $w|_K\in S$.

More generally for any such $w$ perpendicular to $\psi_1$ and with restriction in $S$, decompose $w=v+z$ into its projection onto the indicated finite cluster and the orthogonal tail. We have
$$
           \|z\|_{L^2(D)}\ge\|(1-\Pi_S)z|_K\|_{L^2(K)}
                          \ge s_*\|v\|_{L^2(D)} .
$$
The full Rayleigh quotient of a nonzero $w$ is at least
$$
                      \frac{\lambda_2+s_*^2\lambda_{L+1}}{1+s_*^2}.
$$
This contradicts the required value by (D.1). The argument has no regularity or clearance assumption on the unknown buried wall beyond the original class. Only the asserted local extension is used.

## D2. A uniform loss bound under a single local inclusion

Here is a stronger quantitative implication of (D.1) under the prior $K\subset Q$. In this section the inclusion is imposed, since a nonmatching chamber need not satisfy it. No other uniform geometric controls on $I$ are used. Fix the same bounded impedance $C$ on the fixed exposed face, with imaginary part $\ge c_0\operatorname{Id}>0$. We show that $\Phi$ is bounded away from zero uniformly on this entire family and give a finite infeasibility test for a lower bound.

For the two complex auxiliary solutions $v_j$ with real inputs $g_j$, choose a real unit vector $a$ so that $\Re\sum a_j v_j$ is perpendicular to $\psi_1$ after zero extension to $D$. The extension through the buried face lies in $H^1(D)$ by the zero trace there, and its boundary trace vanishes outside $\Sigma$. Put
$$
 N^2=1+\|\Re\textstyle\sum a_j v_j\|_{L^2(D)}^2,\qquad
       w=\Re\sum a_j v_j/N,\qquad h=a/N,\qquad
       t=(\Phi/c_0)^{1/2},\qquad G^2=\sum\|g_j\|_{L^2(\Sigma)}^2 .
$$
Then $|h|^2+\|w\|_2^2=1$, $w\perp\psi_1$ and
$$
 \|\gamma w\|_{L^2(\partial D)}\le t,\qquad
 \|\nabla w\|_2^2\le\|w\|_2^2+t(G+\|C\|t).                         \tag{D.2}
$$
Indeed the full complex combined trace has norm at most $t$, so the real part of the flux is $h\cdot g$ plus an error bounded by $\|C\|t$ in $L^2$. Testing the real weak equation with $w$ gives (D.2). For every real $\varphi\in C_c^\infty(U)$ we have in addition
$$
 \left|\int_D w(\Delta+1)\varphi+
                      \int_\Sigma(h\cdot g)\varphi\right|
    \le t\,B_\varphi,\qquad
 B_\varphi=\|\partial_\nu\varphi\|_{L^2(\Sigma)}
                         +\|C\|\|\varphi\|_{L^2(\Sigma)}.          \tag{D.3}
$$
This follows by transferring derivatives onto $\varphi$ in the fixed cap neighborhood. The inclusion $K\subset Q$ ensures the test meets no buried wall.

Take the first $J_0$ real Neumann modes of $D$ in a fixed orthonormal eigenbasis, with eigenvalues $\mu_j$, and the first $J_0$ tests of a sequence from $C_c^\infty(U)$ dense in $H_0^2(U)$. Let
$$
       \epsilon=1/J_0,\qquad d=\epsilon(G+\|C\|\epsilon),\qquad
       r=(2/\mu_{J_0+1})^{1/2},
$$
taking $J_0$ large enough that $d\le1$ and $\mu_{J_0+1}>0$. Fix a trace constant $T$ for
$$
        \|\gamma z\|_{L^2(\partial D)}^2
                     \le T\|z\|_{L^2(D)}\|z\|_{H^1(D)} .
$$
For Lipschitz $D$ this inequality also follows by covering its boundary by finitely many graph pieces and integrating the derivative of cutoff times $|z|^2$ into each local transverse direction. Cauchy–Schwarz and the bounded graph surface densities give the stated form.

Consider the following finite system in a real function $y$ from the retained Neumann space and $h\in\mathbb R^2$:
$$
 \begin{split}
    1-r^2&\le\|y\|_2^2+|h|^2\le1,\qquad
               |\langle y,\psi_1\rangle|\le r,\\
    \|\nabla y\|_2^2&\le \|y\|_2^2+d+r^2,\qquad
       \|\gamma y\|_2\le\epsilon+(T\sqrt3\,r)^{1/2},\\
    \left|\int_D y(\Delta+1)\varphi+\int_\Sigma(h\cdot g)\varphi\right|
                &\le \epsilon B_\varphi+r\|(\Delta+1)\varphi\|_{L^2(D)}
                         \quad\text{for the retained tests}.
 \end{split}                                                        \tag{D.4}
$$
If $t\le\epsilon$, take $y$ the Neumann projection of $w$. By (D.2) and the full Neumann form expansion the tail has $L^2$ norm at most $r$ and $H^1$ norm at most $\sqrt3$. The trace estimate and (D.3) give every inequality in (D.4). Hence infeasibility certifies $\Phi>c_0/J_0^2$ on this family.

For all sufficiently large $J_0$ this finite system is infeasible. Otherwise a subsequence converges weakly in $H^1(D)$ and strongly in $L^2(D)$ to $y_*$, with $h\to h_*$. We obtain
$$
 y_*\in H_0^1(D),\quad y_*\perp\psi_1,\quad
 \|\nabla y_*\|_2^2\le\|y_*\|_2^2,\qquad
                    \|y_*\|_2^2+|h_*|^2=1 .
$$
The limiting test identity holds on all of $C_c^\infty(U)$ by the density and trace bounds. The same identity holds for $h_{*,1}\Re\widetilde Z+h_{*,2}\Im\widetilde Z$ restricted to $K$ by its known Cauchy data. The difference extended by zero to the outer part of $U$ therefore solves the homogeneous Helmholtz equation there distributionally on all of $U$. It vanishes by interior continuation. Thus $y_*|_K\in S$. The strict bound (D.1) forces $y_*=0$ and pressure independence forces $h_*=0$, a contradiction.

This gives finite tests in terms of the fixed maximal domain, its spectral data, the real pressure and the actual impedance. If using numerical enclosures, the retained inequalities, trace and tail bounds all need certification. For fixed infeasible $J_0$ strict infeasibility persists under sufficiently small coefficient errors by compactness of the bounded variable set. We claim no particular numerical value of $J_0$ here.

## D3. Verifying actual inward extension on a nonrotational cap

We give details of uniform local continuation used for an example below. Consider a sequence of smooth exterior patches tending to a spherical patch, each represented after rigid coordinates by a graph $x_3=g(y)$, $y\in\mathbb R^2$, with the fluid above it. Assume a common complex neighborhood and uniform bounds for the holomorphic graph functions, as holds for small triaxial ellipsoid perturbations on smaller patches. Suppose the true exterior solutions are locally uniformly bounded in $H^1$ and converge there weakly after flattening, with the limiting solution on the spherical patch. We claim there is a fixed smaller neighborhood in which all solutions have analytic extensions, converging in $C^1$ on an even smaller neighborhood.

Flatten by $t=x_3-g(y)$. Work on a fixed small half box with $t>0$ and homogeneous trace at $t=0$. The divergence form on zero-boundary test functions is coercive there by uniform ellipticity and the small-box Poincaré bound. A small translation in $y$, cut off before the artificial sides and top but constant on a smaller half box, preserves the flat bottom. Pull back the local equation by this map. Its coefficients depend analytically on the two translation parameters on a fixed complex polydisk, because the original coefficients are analytic in the translated variables and the cutoff is a fixed function of the untranslated coordinates. Dirichlet data on the artificial sides and top stay unchanged. The solution of this local problem is the translated true solution for real parameters. On the complex disk it is bounded in $H^1$ by solving the zero-trace difference equation, using the given unshifted solution as a lifting and the small perturbation of the coercive operator. Cauchy's estimates on a smaller box thus give for the flattened field $W_0$
$$
                  \|\partial_y^\alpha W_0\|_{H^1}
                         \le C A^{|\alpha|}|\alpha|!
$$
uniformly. Identification of derivatives follows first by distributional translation on the smaller box.

The equation solved for the second normal derivative is
$$
  (1+|\nabla g|^2)(W_0)_{tt}
      =2\nabla g\cdot\nabla_y(W_0)_t+(\Delta_y g)(W_0)_t
                                     -\Delta_y W_0-W_0 .
$$
After division, the coefficients are analytic in $y$ with uniform bounds on a common smaller neighborhood, since the denominator is bounded below on the real patch. They are independent of $t$. This yields
$$
       \|\partial_y^\alpha\partial_t^j W_0\|_{2}
                  \le C A^{|\alpha|+j}B^j (|\alpha|+j)!             \tag{D.5}
$$
by induction on $j$. Indeed in differentiating the divided equation the terms with $l$ tangential derivatives on a coefficient are bounded by its analytic constants $C_1 A_1^l l!$ times the binomial sum $\binom{|\alpha|}{l}$ and the corresponding lower-normal-order bound. With $N=|\alpha|+j$ use $\binom{|\alpha|}{l}l!(N-l)!\le N!$. Take $A\ge\max(1,2A_1)$ also covering the tangential estimate. The geometric sum in $l$ is bounded, and the missing factor of at least one $B$ absorbs the remaining constants. These derivatives are first obtained weakly by the same equation.

Applying $H^2$ embedding in three dimensions to derivatives in (D.5) gives a uniform supremum factorial bound after increasing the constants. Taylor's formula with this bound gives convergent analytic extensions across a fixed smaller patch, by the series at its boundary points. They agree on overlaps by uniqueness and solve the Helmholtz equation by analyticity. Uniform smaller-neighborhood bounds give convergence in $C^1$ by compactness and uniqueness from the weak exterior limit. Returning to the physical coordinates preserves this conclusion. In particular if the limiting derivative is nonzero at an interior point of the patch, after choosing one constant real phase its projection has strict sign there. This sign persists in a small common cap and under small graph changes for the appropriate transverse derivative. Integrating from the zero wall gives $\widetilde Z\ne0$ throughout the interior side of this small cap.

## D4. One fixed envelope with all physical logarithms absent and with (D.1)

Let $r_*$ be the unique root of $\sin r-r\cos r=0$ in $(\pi,3\pi/2)$. The Dirichlet ball of radius $r_*$ at frequency one has exactly one lower eigenvalue, then the degree-one angular triplet at one and a strict gap above it. Indeed the radial sector has eigenvalues $j^2\pi^2/r_*^2$, $j\ge1$. The degree-one regular radial function at frequency one is $(\sin r-r\cos r)/r^2$, positive before its first root $r_*$ by the derivative $r\sin r$ of its numerator. The higher angular sectors have strictly larger first eigenvalues by the positive increase of the angular potential $l(l+1)/r^2$ in the radial Rayleigh quotient. Each function in the triplet extends to an entire Helmholtz solution decaying at spatial infinity, for example by differentiating the translated regular radial solution $\sin r/r$.

Use the central construction O2. Instead of the three attachments of O3, take one ball centered at $(R,0,0)$ and its reflected partner at $(-R,0,0)$, initially of radius $r_*$. The background now consists of these two balls alone. Its jets $C+D_z z$ at zero have $\Im(\overline C D_z)\ne0$ for a choice $12<R<14$. Indeed the analytic translation argument in O3 applies on $R>10$ and the same limiting value at infinity is one. The two reflections $M,J$ still hold for this background. Thus O2 and the return estimate of O3 give (O.4)–(O.6) for this new construction, with the corresponding constants of the two-ball problem, at sufficiently small fixed $b$. Also choose $b$ small enough that the entire negative half of the central union has first Dirichlet eigenvalue greater than $2$, by containment in a ball of radius $O(b)$. All inequalities can be retained with strict room.

Consider a sequence with satellite radii $r_*+\xi$, $\xi\downarrow0$, attaching each by one tube on the $x$-axis as in O4 with radius tending to zero. Choose a small outward cap on the negative satellite away from attachment, with its counterpart under $M$. On an interior subcap the limiting disconnected-envelope exterior normal derivative is nonzero at some point: otherwise zero Cauchy data would contradict the fixed incident at infinity. Make the two caps small triaxial ellipsoid patches, using three distinct semiaxes differing from the current spherical radius by $o(\xi)$, with smooth blending outside a smaller cap about the selected point. The analytic graph bounds in D3 hold on a common patch. There is no rotational open subpatch there. An affine infinitesimal rotation tangent on such a patch would be tangent on the connected analytic ellipsoid, so its flow would preserve that ellipsoid. It would fix the center and commute with the diagonal quadratic form having three distinct eigenvalues, impossible for a nontrivial one-parameter rotation.

On the rest of the outer wall choose small smooth generic changes giving no rotational open patch by O6, fixing the chosen analytic caps and the seam jets, breaking $J$ away from both. Choose a small nonconstant sixth coefficient at the seam. The generic argument can use functions flat on the cap closures and seam, applying its rank tests off those closed sets. Arrange that every satellite still contains the concentric ball of radius $r_*+\xi/2$. This is possible since the attachment can be made outward of the original ball. In the transverse end chart of O4 the quarter bend replaces the plane from its circular opening to the cylinder on the tube side of that plane. All later satellite changes can cost less than the available clearance. No $J$ asymmetry is needed for the cap inequality itself.

By the vanishing-neck convergence of O4 the exterior edge data before the additional changes satisfy (C.1) in the symmetric construction for small $\xi$ and thin tubes. Choose the further changes at each fixed positive tube width sufficiently small that (A.1) and the two arc margins persist by E. This includes the triaxial perturbation, whose magnitude can be taken arbitrarily small. Apply Theorem A to make all actual exterior logarithms vanish, retaining the arc tests, the non-$J$ patch and the absence of rotational patches. Use a fixed smaller seam collar, with $C^2$ costs tending to zero as $\xi\to0$. Only the exterior assertion and local rotation tests of A are used here. We shall construct a *different* chamber for this envelope. In particular no chamber eigenvalue is being borrowed from the three-attachment example.

The changed envelopes still tend off the joining segments to the two limiting balls and the small central union. We can take all non-seam changes, including the tube perturbations, with sizes tending to zero, so each compact subset inside or outside the limiting bodies off the segments is eventually on the same side. The truncated $H^1$ convergence argument in O4 uses precisely this test-function property and zero extensions. It gives bounded energies and weak convergence to the unique disconnected-envelope solution. In the analytic cap charts, uniform graph convergence with derivatives gives the same local weak limit by change of variables. By D3, take a fixed small neighborhood $U$ of the selected cap point, for example a short transverse box, for which $K=D\cap U$ is a nonempty connected inner collar for each sufficiently late member. The true solutions extend across it, have no interior zeros there and converge in $C^1$ in smaller common coordinates to the continuation of the limiting solution. Shrink $U$ first as needed. The real and imaginary extensions restricted to the moving collars, set to zero in the rest of $U$, therefore converge in $L^2(U)$ to their limiting counterparts. Their real Gram matrices converge to a positive definite matrix by the independence argument of D1.

The Dirichlet spectrum of $D$ tends to that of the disjoint negative central half and the one negative ball of radius $r_*$. As in O4, use smooth compactly supported test families for the upper min-max bounds and normalized bounded-energy zero extensions into a common enclosing ball for the lower bounds. A limit vanishes almost everywhere off the limiting open components since the joining segment and walls have measure zero. The Lipschitz components are separated, so the limit belongs to the direct sum of their zero-trace spaces. Interior testing identifies each mode. In particular
$$
                  \lambda_2,\lambda_3,\lambda_4\to1,\qquad
                  \liminf\lambda_5>1.
$$
Normalized real combinations of modes two through four have subsequences converging strongly in $L^2$ to normalized members of the angular triplet on the negative ball, with zero central component.

For $L=4$, $s_*$ stays bounded away from zero. Otherwise the preceding compactness and Gram convergence, using restriction to $U$ with zero extension on the complement of each moving collar, would give a normalized triplet member equal to a real combination of the limiting extensions on the inner collar. The combination cannot be zero by continuation of the triplet member. Continue this equality through the cap into the connected exterior of the limiting bodies. The triplet member decays at infinity while the real combination contains a nonzero combination of the unit cosine and sine plus a decaying field. This is impossible. Thus (D.1) holds strictly for every sufficiently late *finite* member of our construction.

Fix one such envelope. It has a visible circular seam, the required five-jet, no local rotation patch, no $J$ symmetry, two independent leading pressure directions with the arc margin, and no logarithm at any exterior order. Each satellite contains a ball of radius strictly greater than $r_*$. The maximal negative domain has a cluster accommodating the two real phases by dimension alone: indeed it contains the larger ball, so its fourth eigenvalue is already strictly below one by comparison of the ball spectra. Nevertheless the physical cap inequality rules out **every** smooth buried completion. Under the sole additional prior $K\subset Q$, D2 gives a uniform positive lower bound for the Robin loss. The companion construction will show why some prior matters, even if the chamber is genuinely resonant in two independent directions.

The exclusion uses the pure incident at the cap independence and limiting continuation steps. It does not assert that this is the only obstruction in these smooth examples. In particular one should also check any analyticity required by continuation of the physical fields across open patches for a proposed exact match. No statement that arbitrary smooth changes satisfy such analyticity is needed here.


# Almost zero loss with an exact full doublet and a positive asymmetric volume

## R1. One envelope throughout

Use the single finite envelope selected in D4. Keep it, its true pressure, the exposed face and the impedance fixed. Thus $Z$ is always the same total field for the prescribed unit incident wave. The outer faces have no rotational patch, the envelope need not have the extra $J$ symmetry, the two leading pressure directions are independent on two arcs, and all the actual exterior logarithms are absent. The strict physical cap test (D.1) excludes equality for every allowed buried completion of this envelope.

**Theorem R.** For every sufficiently small $\tau>0$ there is a legitimate smooth completion by a buried wall, with connected chamber $Q_\tau$, for which the following hold simultaneously.

* The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1(Q_\tau)<1=\lambda_2(Q_\tau)
                         =\lambda_3(Q_\tau)<\lambda_4(Q_\tau)
$$
with gaps to the neighboring eigenvalues bounded below independently of $\tau$.
* For the projection matrix $P$ of (O.11) on this actual doublet and for constants independent of $\tau$,
$$
                  \det P\ne0,\qquad \|P\|\le C_1 e^{-c_1/\tau}.
                                                                    \tag{R.1}
$$
* The materials stay bounded in a fixed set and
$$
       |A_\tau\mathbin{\triangle}B_\tau|\longrightarrow 2|B_*|>0,
                 \qquad 0<\Phi(Q_\tau)\le C_2\tau^2 ,               \tag{R.2}
$$
where $B_*$ is a fixed interior domain specified below. In particular these near-zero losses coexist with exact multiplicity, invertible projections and a uniform positive volume difference.

The constructions at different $\tau$ need not follow one smooth path. There is no legal zero limit. In fact the infimum of the loss is zero on this family while every admissible completion of its fixed envelope has strictly positive loss. The constants in (R.1) refer to normalized chamber eigenfunctions, with no uniform positive lower bound for the projection asserted.

## R2. A separated interior domain with a doublet

The negative lobe contains a concentric ball of radius strictly larger than $r_*$ of D4. In that lobe, with origin now at its center for this paragraph, take a small radial deformation of the ball of radius $r_*$,
$$
                        r=r_*(1-\delta n_z^2),\qquad n\in S^2 .
$$
At $\delta=0$ the triplet at one has an orthonormal basis with normal derivatives $a n_i$ for the three respective coordinates and a common real $a\ne0$. This follows from the regular radial degree-one solutions and the simple zero of the radial factor. The first splitting matrix, by the same energy-minus-mass differentiation as O8, is a positive factor times
$$
             \left(\int_{S^2} n_z^2 n_i n_j\,dS\right)_{ij}.
$$
It is diagonal with entries $4\pi/15,4\pi/15,4\pi/5$. The radial shape retains all rotations about the $z$-axis through the center. Its rank-three spectral subspace near one is isomorphic to the original rotation representation by projection in the radial pullback. The invariant line and rotating plane remain separate and the symmetric restricted operator is scalar on the plane. Hence for small positive $\delta$ there is an exact lower doublet separated from the third branch. Rescale the deformed domain about its center by the square root of the doublet eigenvalue to place that doublet exactly at one. Fix $\delta$ sufficiently small that the resulting domain $B_*$ is strictly inside the lobe, with positive distance to the entire exterior and plane $x=0$. Its first eigenvalue is strictly below one and its fourth strictly above.

The pair of doublet normal derivatives winds once up to orientation on the equator of $\partial B_*$. At the round ball the corresponding pair is $(a n_x,a n_y)$ there. Projection onto the near triplet and restriction to the rotating representation, followed by smooth normalization, gives a basis close to the original one. Energy convergence and local smooth elliptic estimates in fixed boundary charts give convergence of the normal derivatives. This preserves nonvanishing and the degree. In what follows keep a pole neighborhood free for a tubular attachment and keep another open patch away from both equator and pole for the three restoring controls. They can be chosen on that patch by independence of the three normal derivative products, as proved in O8.

## R3. The geometry of the buried completion

In the fixed envelope the closed exposed face $\overline\Sigma$ is an embedded smooth disk, with the seam as its boundary, including the attached outer lobe. The entire envelope is a topological ball by the tree attachments of O4 and the small subsequent changes. In the smooth two-sided graph used in the exterior construction, continue the graph $H$ on the negative argument side as already specified. Flatten near the seam by
$$
       u=U+H(A',\theta),\qquad a=A'+H(U,\theta).
$$
Set $v=-U$, $s=A'$. Locally $D$ is $v>0,\ s>-v$ since $x<0$ means $U<A'$ and $B$ is on the side $U<0$. The face $\Sigma$ is $v=0,\ s>0$. The initial part of the buried wall is to be $s=0,\ v>0$, giving precisely $a=H(u,\theta)$ across the seam. These coordinates are independent of the forthcoming width parameter.

Use an inward collar of $\overline\Sigma$ with transverse parameter $v$, equal to the displayed one near the seam. It exists by joining the transverse inward vector field of this chart to the inward normal away from the seam and taking its flow, extending the displayed field in its own chart to retain the exact coordinates on a smaller seam tube. Compactness, transversality and the explicit seam model give a common small width with uniformly bounded metric and inverse. Take the open layer of width $\tau$ in this collar. At the seam its section is $s>0,\ 0<v<\tau$. Round the corner at $(s,v)=(0,\tau)$ inward on scale $\tau$, preserving $s=0$ up to $v=\tau/2$ and $v=\tau$ for $s\ge\tau$ in this chart. For example join the two straight portions by a smooth quarter bend, tangent with constant tangent near the ends, as in O4. The bend may be chosen monotone in both coordinates with the resulting layer of thickness between $\tau/2$ and $\tau$ over every $s>0$. The original right angle at $s=v=0$ remains unchanged.

Join this layer to $B_*$ by one tube of radius $\tau$ from the positive $z$ pole of $B_*$. The facing outer wall is a small smooth perturbation of the spherical wall, away from its original attachment along the $x$-axis. Thus the axial segment exits transversely and has a positive length independent of $\tau$ before entering the layer. Near this point the inward collar direction may be taken along the segment. At the two ends use the transverse graph flattening and the smooth outward flare of O4. The connection changes the inner boundary of the layer only over a disk of diameter $O(\tau)$ on $\Sigma$, and leaves a straight round subcylinder of length bounded below independently of $\tau$. The full layer of width $\tau/2$ is unchanged. This gives an open connected chamber contained in $D$ with boundary consisting of the exposed face and one other open face $I_\tau$ meeting solely at the edge. The added interior piece is a ball connected by one tube to the layer. The buried face is a disk, since an interior disk in the original inner surface is replaced by a tube capped by a punctured sphere.

Define
$$
                   A_\tau=O\setminus\overline{Q_\tau},
                            \qquad B_\tau=M A_\tau .
$$
The chamber closure meets the plane $x=0$ only at the seam, and $Q_\tau$ lies strictly on the negative side. Thus $B_\tau$ contains the entire negative half of $O$ and $B_\tau\setminus\overline{A_\tau}=Q_\tau$. The regular union is $O$, and the common fluid is exactly its connected exterior. The complete boundary of $A_\tau$ is the closed disk $M\overline\Sigma$ joined to the closed buried disk. The layer removes all of the opposite exposed face from that boundary except the seam. The two disks join as one smooth embedded wall because the unchanged graph at $v$ near zero is precisely the prescribed smooth negative continuation. This embedded sphere bounds a connected inside and connected outside. The open bounded material with this full one-sided boundary is its inside, so both materials and their own exteriors are connected. The symmetric difference has volume $2|Q_\tau|$, tending to $2|B_*|$. The small restoring deformations below are supported on the buried interior piece away from the tube and tend smoothly to zero. Thus they preserve every geometric assertion and the volume limit.

## R4. The entire resonant cluster and its pressure projections

First omit the restoring deformations. Each fixed-index Dirichlet eigenvalue of $Q_\tau$ tends to the corresponding one of $B_*$. To verify the upper bound, use compactly supported approximations to the limiting eigenfunctions inside $B_*$. For the lower bound use bounded-energy zero extensions into $D$ and strong $L^2$ compactness. A weak limit vanishes almost everywhere outside $B_*$ since the layer and tube have volume tending to zero and the interior domain tends to $B_*$ off its boundary. Thus the limit belongs to $H^1_0(B_*)$, and the min-max lower bound follows. Interior tests give the actual limiting eigenvalue equations. Along subsequences, normalized eigenfunctions converge strongly also in the extended $H^1_0(D)$ norm since the gradient norms converge to those of the limits.

Choose three fixed smooth compactly supported deformations on a patch of the interior piece disjoint from the pole and the equator as in R2. They are given by a common small ambient diffeomorphism depending analytically on three real parameters near zero, with initial speeds the chosen independent speeds. Place a fixed small contour around one excluding every other limiting eigenvalue. For small $\tau$ the enclosed cluster has dimension two with a uniform gap to the other spectrum. We justify the uniform matrix correction at this possibly split starting cluster.

Use the energy norm on $H_0^1(Q_\tau)$, uniformly controlling the mass norm by inclusion in $D$. On the contour the inverse of the energy-minus-spectral-parameter-times-mass pencil is uniformly bounded from the dual to the energy space. Indeed expansion in the Dirichlet basis gives the bound by $\sup_j\lambda_j(Q_\tau)/|\lambda_j(Q_\tau)-z|$ there. The pullback variation of the two forms is uniformly small for small parameters, with uniformly bounded derivatives through order two, by the common diffeomorphism. Thus the contour inverse and the spectral projection obtained by integrating it against the mass operator have uniform bounds through two derivatives. Start with frames in the unperturbed clusters converging to an orthonormal basis of the limiting doublet. One may obtain these by projecting the two limiting basis functions in ambient $L^2(D)$ onto the extended cluster, then orthonormalizing. Convergence and conditioning follow from the preceding compactness for every orthonormal pair of modes. The resulting frames converge strongly in energy by the same argument. Project the frames into the transported cluster, and mass-orthonormalize by the positive inverse square root of their two-by-two Gram matrix. These operations have uniform derivative bounds in a common parameter neighborhood.

Let $M_\tau$ be the energy matrix minus identity in these frames. It tends to zero at the parameter origin. Its differential there converges to the three-control matrix of O8 on $B_*$. Indeed differentiating the two forms on the fixed initial frames passes to the limit by energy convergence. Terms from varying frames are paired with energy minus mass on a cluster whose two eigenvalues tend to one. They are bounded by a constant times the maximum distance of those eigenvalues to one since the frame derivatives are bounded. Hence they tend to zero. On the limiting domain the differential is exactly the negative matrix of integrated normal derivative products from O8, invertible by the choice of speeds. The uniform second derivative bound now gives a zero of $M_\tau$ at parameters tending to zero. Explicitly, subtract from the parameters the residual multiplied by the inverse derivative at the origin. On a sufficiently small fixed ball this is a contraction with factor below $1/2$ for all small $\tau$ and with center drift tending to zero. This fixes the entire cluster at one, with the strict neighboring gaps preserved.

After this restoration the equatorial pair of normal derivatives retains nonvanishing and the degree of R2 by local smooth convergence on an unchanged patch and energy convergence of the restored subspace. This convergence follows also directly by repeating the compactness argument on the changed domains. Apply the argument of A4 to the actual $g_1,g_2$ of our fixed envelope. It only needs compact speeds in a band of the interior piece around the equator together with the three restoring controls. Indeed the pointwise product relation in the no-derivative alternative holds throughout that band by testing there and in the control patch, and every direction has a zero there with the partner derivative nonzero. Boundary Cauchy uniqueness gives the same contradiction. Thus one or two arbitrarily small further matrix-preserving movements give $\det P\ne0$ if needed. They can be taken to tend to zero in every fixed smooth norm as $\tau\downarrow0$, for example by imposing a bound tending to zero up to the integer order $\lfloor 1/\tau\rfloor$ at each $\tau$. All these changes avoid the straight part of the tube and the whole layer. They are done independently at each $\tau$ and do not require a uniform lower bound for the rank-restoring derivative.

## R5. Small projection entries despite invertibility

Let $\psi$ be any real unit doublet mode after all corrections. Its gradient energy is one. In the middle straight part of the tube write $E(s)$ for the Dirichlet energy downstream of section $s$, toward the layer, including the entire layer. Take a cutoff $\eta$ zero on the interior-piece side of that section and one downstream from $s+h$, with derivative bounded by $C/h$ on the intervening subcylinder. Since the tube is the only connection, this defines a cutoff throughout $Q_\tau$. Testing by $\eta^2\psi$ gives
$$
           \int |\nabla(\eta\psi)|^2-\int|\eta\psi|^2
                               =\int|\nabla\eta|^2|\psi|^2 .
$$
The support of $\eta\psi$ has volume $O(\tau)$. Extend by zero to $\mathbb R^3$. The Sobolev inequality bounds the mass term by $C\tau^{2/3}$ times the gradient term, so it is absorbed for small $\tau$. On the subcylinder transverse Dirichlet Poincaré bounds the mass by $C\tau^2$ times the energy. Consequently
$$
                   E(s+h)\le C\frac{\tau^2}{h^2}E(s).
$$
Taking $h=L_0\tau$ with sufficiently large fixed $L_0$ gives a factor at most $1/2$. Iterating on a straight interval of fixed positive length gives energy $O(e^{-c/\tau})$ throughout the layer.

For either actual pressure component $g_i$ use a lifting $G_i$ equal in the layer coordinates to $g_i$ at $v=0$ times a smooth cutoff in $v/\tau$ supported at $v<\tau/3$ and equal to one near zero. Take it zero elsewhere. It has zero trace on the buried wall by the unchanged width and $g_i|_\Gamma=0$. The fixed true pressure is smooth up to the seam by E and the removal of its logarithms. Hence $\|G_i\|_{H^1}\le C\tau^{-1/2}$. The weak normal trace formula gives
$$
       \left|\int_\Sigma g_i\,\partial_{\nu_Q}\psi\right|
          =\left|\int_{Q_\tau}(\nabla G_i\cdot\nabla\psi-G_i\psi)\right|
          \le C e^{-c'/\tau}
$$
for some $c'>0$ by the same cutoff energy and mass bounds. This is (R.1). It puts no lower bound on the angle between normalized derivative traces and the space of pressure data.

## R6. The actual Robin loss

For any $w\in H^1(Q_\tau)$ with zero trace on $I_\tau$ one has the uniform estimate
$$
          \|\gamma w\|_{L^2(\Sigma)}
                         \le C\sqrt\tau\,\|w\|_{H^1(Q_\tau)} .        \tag{R.3}
$$
Indeed outside the projected mouth of area $O(\tau^2)$ the collar fibers reach the zero wall at a transverse distance at most $C\tau$ in the fixed coordinates. Integrate the one-dimensional zero-endpoint estimate along the fibers using the bounded Jacobians. At the mouth extend by zero across $I_\tau$ in the fixed $D$. This extension is in $H^1(D)$ with the same norm by trace gluing. The fixed-domain trace bound into $L^4(\partial D)$ and Hölder on the mouth give the remaining $C\sqrt\tau$ norm bound. For example the fixed $L^4$ bound follows by integrating the transverse derivative of cutoff times $|w|^4$ in Lipschitz graph charts, using $H^1(D)\to L^6(D)$ and Cauchy–Schwarz, then density.

For a true auxiliary Robin solution $v$ of this stage with one input $g_i$, remove its complex $L^2(Q_\tau)$ projection $e$ onto the exact Dirichlet doublet and put $w=v-e$. Then $\gamma w=\gamma v$, $w$ solves the homogeneous equation in the interior and $w$ is orthogonal to the full doublet in the chamber mass norm. The energy identity
$$
  \left|\int |\nabla w|^2-\int |w|^2\right|
            \le (\|g_i\|_2+\|C\|\|\gamma w\|_2)\|\gamma w\|_2      \tag{R.4}
$$
still holds. In fact testing the original equation with any doublet mode gives zero for the energy-minus-mass pairing because the mode has zero trace. By Hermitian symmetry the opposite pairing vanishes as well, and the projection itself has energy equal to its mass. Thus the energy difference of $w$ equals that of $v$. This avoids applying the same Robin equation to $w$ after removing its resonant component.

We claim $\|w\|_{H^1}\le C\sqrt\tau$. Otherwise choose a sequence with this ratio unbounded and normalize $w$ by its $H^1$ norm. Extend by zero into $D$. By (R.3)–(R.4) the normalized energy minus mass tends to zero. Passing to a subsequence gives weak $H^1$ and strong $L^2$ convergence in $D$. The limit vanishes almost everywhere outside $\overline{B_*}$ by the shrinking layer and tube. It belongs to $H^1_0(B_*)$ because $B_*$ is smooth and separated from $\partial D$. Interior tests on compact subsets of $B_*$ give the Helmholtz equation there. Orthogonality to the restored doublet passes to the full limiting eigenspace by the convergence in R4. Thus the limit is zero. Strong mass convergence and vanishing energy difference contradict the unit $H^1$ normalization. This proves the claim. Consequently $\|\gamma v\|_2=O(\tau)$ for both solutions. The exact loss identity with fixed bounded imaginary part gives $\Phi=O(\tau^2)$. Its strict positivity follows from D1 and the physical Robin equivalence.

In this example $K$ in D1 cannot remain inside $Q_\tau$ as $\tau\downarrow0$. Its fixed interior thickness at the exposed surface is lost. For any interior point of the exposed face away from the aperture and seam there is a distinct buried point at distance $O(\tau)$, so no uniform separated smooth wall chart at that location survives in the limit. The limiting chamber interior of positive volume is disconnected from the exposed face. There is no contradiction with D2. This proves Theorem R.

If desired, one can select a sequence of these legitimate completions with strictly decreasing losses, each no larger than half the preceding one, by taking $\tau$ successively smaller in (R.2). This selection supplies neither a path of compact buried speeds nor a summable sequence of deformations in a chart with a legal limit. The example isolates the loss of exposed-to-buried clearance even under strict spectral and volume tests.


Use AGENTS.md to verify the above proof for the statement.