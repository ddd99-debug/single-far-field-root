# Proof and derivative audit for helper 001 v001

**AUTHOR_RESEARCH only.** The precise claims and exclusions are S1--S4 in `STATEMENT.md`. This proof is self-contained for those geometric claims. It does not invoke the web design as an accepted theorem, and it does not use any unexamined literature or an operator determinant.

## 1. Real geometry, original weight, and flow identities

The Hessian of the real polynomial P is diagonal with entries `12 y_j^2+2>0`. Thus K is bounded, strictly convex and centrally symmetric, and Gamma is a compact smooth real surface. Its gradient cannot vanish on Gamma: a real critical point has all coordinates zero and P(0)=-1. Since the original support point A lies in the interior of K, both `A+epsilon n` and `A-epsilon n`, with `n=(0,-t3,t2)`, lie in K for some positive epsilon. It follows that `|ell(A)|<max_Gamma |ell|=L`, and `L>0`. Hence the entire original denominator `L^2-ell0^2` is strictly positive. In particular `psi0>=1`.

The identities `VP=Vw=0` give `WP=Ww=0`. Also `ZP=0`. These are algebraic identities on complex three-space. Both fields are real on real points and tangent to Gamma there. Compactness of Gamma and elementary ODE continuation imply their real flows exist for every real time and are real diffeomorphisms of Gamma. The oddness of P's gradient and the evenness of psi give `W(-y)=-W(y)`, so the W-flow is odd on every compatible branch.

Since w is constant along a W orbit, ODE uniqueness gives, wherever the indicated flow branches exist,

\[
 F^W_\tau(X)=F^V_{\tau\psi(w(X))}(X).
\]

The complete spatial derivative is

\[
 D_XF^W_\tau(X)=
 \left.D_XF^V_s(X)\right|_{s=\tau\psi(w(X))}
 +\tau\psi'(w(X))V(F^W_\tau X)\otimes dw_X.
\]

The derivative in the first term fixes s. Nothing below drops this shear on a general leaf or tangent direction. On the central orbit `w=0`, the speed is exactly `psi0`; also `psi'(0)=0`. Our pure time and pure Z derivatives concern that orbit, so no omitted transverse weight derivative is hidden in them.

For reference, `div W=0`, but `div Z=-P_w`. Thus the volume-preserving simplification for W cannot be assigned to the composite. Locally where `1+x` is nonzero, the exact Z Jacobian is

\[
 \det D F^Z_\zeta(Y)
 =\exp\left(-\int_0^\zeta P_w(F^Z_sY)\,ds\right)
 =\frac{1+(F^Z_\zeta Y)_1}{1+Y_1}.
\]

Indeed the logarithmic derivative of the right-hand side is `Zx/(1+x)=-P_w`. The two central endpoint values `1+rho` and `1-rho` are positive, since `rho<1`; this local identity has no denominator difficulty at our event. It is not a whole-wall area estimate.

## 2. Original-coordinate polynomial on the central leaf

The computational basis `(e1,t,n)` is real orthonormal and leaves bilinear squares unchanged. In those coordinates the *original* quartic becomes exactly

\[
 P=x^4+x^2+c(v^4+w^4)+4\gamma v^3w+6ev^2w^2
       -4\gamma vw^3+v^2+w^2-1.
\]

To check the coefficients, `sum t_j^4=c`, `sum t_j^3 n_j=gamma`, `sum t_j^2 n_j^2=e`, and `sum t_j n_j^3=-gamma`. The unit-vector relation gives

\[
 e=1-c,\qquad \gamma^2=t_2^2t_3^2(t_2^2-t_3^2)^2
 =\frac{e(2c-1)}2.
\]

On `w=0` put

\[
 A(x)=P_x=4x^3+2x,\quad k(r)=2r-4cr^3,
 \quad p(r)=P_w(x,ir,0)=-4i\gamma r^3,
 \quad H(r)=P_{ww}(x,ir,0)=2-12er^2.
\]

Here `P_v(x,ir,0)=i k(r)`, and `P_xx=12x^2+2`. The letter A(x) in this paragraph is a scalar derivative, not the original support point A.

## 3. Finite central trajectory and first zero for this pair

Under V-time `iu`, the orbit from `(a,0,0)` has the form `(x,ir,0)` and satisfies the real system

\[
 \frac{dx}{du}=k(r)=2r-4cr^3,\qquad
 \frac{dr}{du}=A(x)=4x^3+2x.
\]

The equation P=0 gives `x^4+x^2+cr^4-r^2=1`. Solving for `x^2` and choosing the initial positive root gives precisely the two positive roots in S1. For `0<=r<=rho`, one has `c r^2<=c/sqrt(1+c)<1`, so the inner discriminant is `5+4r^2(1-cr^2)>=5`; both chosen roots remain real, positive and analytic on a neighborhood of this interval. The denominator A(x) has a positive minimum, hence `u(r)` is finite, strictly increasing, and analytically invertible along the interval. Differentiating P=0 verifies the displayed ODE, including any point where k changes sign. No positive-root reset is involved.

Let `g(z)=z^2+z` for nonnegative real z. Then

\[
 g(x(r)^2)-g(r^2)=1-(1+c)r^4.
\]

Since g is strictly increasing, `x(r)^2-r^2>0` for `r<rho`, and equals zero for the first time at `r=rho`. There `x=rho`. Oddness of W gives the other orbit as its negative. Thus `q0=4(x^2-r^2)` is positive before the displayed event and zero there. Differentiating with respect to u,

\[
 \frac{dq_0}{du}
 =8(xk-rA)
 =-32xr(x^2+cr^2).
\]

At x=r=rho, `(1+c)rho^4=1`, so this derivative is exactly -32. Since `u=psi0 s`, the W imaginary-time derivative is `-32 psi0`. The conjugate trajectory gives the symmetric event at s=-h.

The squared normal is computed directly in the original coordinates:

\[
\begin{aligned}
 \chi&=(4\rho^3+2\rho)^2
   -4\rho^2\sum_{j=2}^3t_j^2(1-2\rho^2t_j^2)^2\\
 &=16(1+c)\rho^4+16(1-c_6)\rho^6
 =16+16(1-c_6)\rho^6\ge16.
\end{aligned}
\]

Equality requires c6=1, equivalently a coordinate-axis direction. The image difference is `2(rho,i rho t2,i rho t3)`, whose Hermitian norm is `2 sqrt(2) rho>0`. Its bilinear square is zero. These are distinct assertions.

One diagonal direction can also be checked without confusing it with the event: the central real leaf tangent at `v_+` is `e_t`. Since `W(v_+)=psi0 A(a)e_t` and `DF W=W o F`,

\[
 DF^W_{ih}(v_+)e_t=\frac{(-ik(\rho),A(\rho),0)}{A(a)}.
\]

Its square is positive:

\[
 \frac{A(\rho)^2-k(\rho)^2}{A(a)^2}
 =\frac{16(1+eR)}{A(a)^2}>0.
\]

This verifies that this particular tangent is not null. It is not a certificate for every diagonal direction or every source point.

## 4. Why the autonomous event is an entire horizontal wall

Consider a piecewise C1 parameter path `tau(l)=alpha(l)+i beta(l)`, starting on the real axis, on which a common holomorphic W-flow continuation on Gamma exists with the usual compatible flow identities. Such identities follow by differentiating the ODE and analytic continuation from the real initial flow. In particular

\[
 D_XF^W_\tau(X)W(X)=W(F^W_\tau(X)).
\]

Use the actual real source points `X_pm(l)=F^W_{-alpha(l)}(v_pm)`. They exist, remain in Gamma and remain distinct. Define their continued images `G_pm(l)=F^W_{tau(l)}(X_pm(l))`. The chain rule gives

\[
 \frac{dG_\pm}{dl}
 =\tau'(l)W(G_\pm)-\alpha'(l)D_XF^W_\tau(X_\pm)W(X_\pm)
 =i\beta'(l)W(G_\pm).
\]

At the initial real parameter these images equal v_pm. Until the first `|beta|=h`, the explicit pure imaginary trajectories from section 3 solve exactly this same nonautonomous ODE, even when beta is not monotone. Uniqueness gives `G_pm(l)=F^W_{i beta(l)}(v_pm)`. At the first contact with either horizontal line their bilinear separation is zero. Thus a continuous all-source nonzero margin cannot survive the crossing. Earlier common-flow, diagonal, normal or other source-pair failures are not ruled out; if one occurs, it only stops this branch earlier.

The argument does not replace the path by an unjustified new flow sheet: it derives the reduction along the given compatible continuation. It also does not identify the wall with a discrete Fredholm pole.

## 5. Local holomorphic germ needed for the composite calculation

The two explicit central trajectories in section 3 are finite and bounded on the compact imaginary-time interval through h. Holomorphic polynomial ODE local existence, uniqueness and continuous dependence can be applied successively on a finite cover of each trajectory. This provides a holomorphic flow map for initial points in neighborhoods of v_pm and terminal times near ih on the continued branch used above. The explicit positive-root orbit fixes that branch. Applying local holomorphic ODE existence for Z at the two terminal points then supplies a common small zeta disk for those two neighborhoods. Consequently q(tau,zeta) in S2 is a genuine holomorphic function near `(ih,0)`.

This finite two-neighborhood construction is enough for the local source-pair calculation. It is deliberately not asserted to supply a common flow on all Gamma.

## 6. The first two Z derivatives, including the factor 1+x

Temporarily let `Y=(x,ir,0)`, let `B=B(Y)=(-p,0,A)`, and let `u=B_x=-p`. Because B is odd and DB is even,

\[
 Z(Y)=(1+x)B,\qquad Z(-Y)=-(1-x)B.
\]

For the image difference `Delta(zeta)=F^Z_zeta(Y)-F^Z_zeta(-Y)` we therefore have

\[
 \Delta(0)=2Y,\qquad \Delta'(0)=2B.
\]

The acceleration at Y is

\[
 DZ(Y)Z(Y)=(1+x)uB+(1+x)^2DB(Y)B.
\]

At -Y it is `(1-x)uB-(1-x)^2 DB(Y)B`. Hence

\[
 \Delta''(0)=2xuB+2(1+x^2)DB(Y)B.
\]

This is the step at which dropping `(1+x)` would give an incorrect second derivative. Since `DB(Y)B=(-HA,0,-P_xx p)`, one obtains

\[
 Y\cdot B=-xp,\qquad B^2=p^2+A^2,
 \qquad Y\cdot DB(Y)B=-xHA.
\]

Thus

\[
 q_\zeta=2\Delta\cdot\Delta'=-8xp=32i\gamma xr^3,
\]
\[
\begin{aligned}
 q_{\zeta\zeta}
 &=2(\Delta')^2+2\Delta\cdot\Delta''\\
 &=8\left[A^2+(1+x^2)p^2-(1+x^2)xHA\right].
\end{aligned}
\]

At the event x=r=rho, write R=rho^2 and use `p^2=-16 gamma^2 rho^6`, `A=2rho(1+2R)`, `H=2-12eR`. The coefficient of zeta squared is therefore

\[
\begin{aligned}
 K_2=\tfrac12q_{\zeta\zeta}
 &=4\left[-16\gamma^2(1+R)R^3+4R(1+2R)^2
       -2(1+R)R(1+2R)(2-12eR)\right]\\
 &=16R^2\left[(2R+1)(1+6e+6eR)-4\gamma^2R(1+R)\right].
\end{aligned}
\]

Substitute `gamma^2=e(1-2e)/2` to see directly that the bracket also equals

\[
 (2R+1)+e(1+R)\{6+(10+4e)R\}>0.
\]

Hence K2 is strictly positive for every original real unit t, including both cases where gamma vanishes.

## 7. The two mixed-time derivatives

Let `f=xr(x^2+cr^2)`. Along the pure imaginary V-time trajectory, `q_tau=32 i psi0 f`. At x=r=rho,

\[
 f=1,\quad
 k=2\rho(1-2cR),\quad A=2\rho(1+2R).
\]

The derivative with respect to u is

\[
\begin{aligned}
 f_u&=(kr+xA)(x^2+cr^2)+xr(2xk+2crA)\\
 &=4(1+c)R^2(1+eR)+4(1+c)R^2\\
 &=4(2+eR).
\end{aligned}
\]

Since `d/dtau=(psi0/i)d/du` on this trajectory,

\[
 q_\tau=32i\psi_0,\qquad
 q_{\tau\tau}=128\psi_0^2(2+eR).
\]

Similarly, from `q_zeta=32i gamma x r^3`,

\[
\begin{aligned}
 q_{\tau\zeta}
 &=32\gamma\psi_0(kr^3+3xr^2A)\\
 &=128\gamma\psi_0R^2[2+(3-c)R].
\end{aligned}
\]

These values and section 6 give exactly the Taylor formula S2, with the factor 1/2 on each pure second derivative and no such factor on the mixed derivative. The accompanying dependency-free symbolic script verifies these polynomial derivatives with exact integer arithmetic; it does not sample source points or times.

## 8. Solving the zero graph and simplifying its curvature

Since `q_tau(ih,0)=32i psi0 !=0`, the holomorphic implicit-function theorem gives a unique local holomorphic root `tau_*(zeta)`. Write

\[
 \tau_*(\zeta)-ih=-b_1\zeta+i b_2\zeta^2+O(\zeta^3).
\]

The linear coefficient gives `b1=gamma R^2/psi0`. On substituting `epsilon=-b1 zeta+i b2 zeta^2` into S2, the remaining quadratic coefficient other than `-32 psi0 b2` is

\[
\begin{aligned}
 \Lambda
 &=K_2+64\psi_0^2(2+eR)b_1^2
       -128\gamma\psi_0R^2[2+(3-c)R]b_1\\
 &=K_2-64\gamma^2R^4[2+(5-c)R].
\end{aligned}
\]

The second equality uses e=1-c. Hence `b2=Lambda/(32 psi0)`. For a fully checkable simplification, the polynomial identity before using `(1+c)R^2=1` is

\[
\begin{aligned}
 &K_2-64\gamma^2R^4[2+(5-c)R]\\
 &\quad-16R^2(2R+1)[1+6e(1+R)-12\gamma^2R^2]
 =64\gamma^2R^3[(1+c)R^2-1].
\end{aligned}
\]

The right-hand side vanishes. Using `2 gamma^2=e(2c-1)` then gives

\[
\begin{aligned}
 1+6e(1+R)-12\gamma^2R^2
 &=1+6e\left[1+R-\frac{2c-1}{1+c}\right]\\
 &=1+6e\left[R+\frac{2-c}{1+c}\right]>0.
\end{aligned}
\]

This proves the asserted positive Lambda and the exact root-graph expansion, without a numerical sign check.

For a coordinate-axis t, `c=1,e=gamma=0,R=1/sqrt(2)`, and the formulas reduce to

\[
 K_2=\Lambda=16R^2(2R+1),\qquad
 q_{\zeta\zeta}=32R^2(2R+1).
\]

For equal absolute components, `c=e=1/2,gamma=0,R=sqrt(2/3)` and

\[
 K_2=\Lambda=16R^2(2R+1)(4+3R).
\]

These are exact specializations of the general original-unit-vector calculation, not replacement choices for t.

## 9. Restoring actual source freedom: the local wall is not removed

Write `tau_*(zeta)=r(zeta)+i h(zeta)` with real-valued r and h. At a parameter `tau=a0+i h(zeta)` close to ih define real source points

\[
 X_\pm(\tau,\zeta)=F^W_{r(\zeta)-a_0}(v_\pm).
\]

They lie on Gamma because their flow time is real, and they are distinct because that real flow is a diffeomorphism. The compatible local W flow law gives

\[
 F^W_\tau(X_\pm)=F^W_{\tau_*(\zeta)}(v_\pm).
\]

Applying the same local Z-flow and the definition of tau_* proves the zero of the actual source-pair square. The initial pair is still antipodal because W is odd; the Z images generally are not antipodal because Z is not odd. The images remain distinct by continuity from their nonzero Hermitian separation at `(ih,0)`. Therefore this is still an off-diagonal null separation.

An independent real-variable rank check addresses the possibility of moving only one source. Define

\[
 H(s,\lambda;\zeta)=
 \left[F^Z_\zeta(F^W_{is}(F^W_\lambda v_+))
       -F^Z_\zeta(F^W_{is}v_-)\right]^2,
 \qquad s,\lambda\in\mathbb R.
\]

At `(s,lambda,zeta)=(h,0,0)`,

\[
 H_s=-32\psi_0,\qquad
 H_\lambda=4Y\cdot W(Y)=16i\psi_0.
\]

Indeed `Y dot W(Y)=i psi0(rA-xk)=4i psi0` at the event. The real Jacobian of `(Re H, Im H)` with respect to `(s,lambda)` is `diag(-32 psi0,16 psi0)`, whose determinant is `-512 psi0^2 !=0`. A real analytic implicit-function theorem therefore also yields, for every small complex zeta, a nearby real time and a true one-end source reparameterization with a kernel zero. This is an alternative persistence proof; its source subfamily need not define the same graph as the common-source reparameterization above. We do not claim a unique all-source-pair boundary.

The common-source graph used in S3 has height

\[
 h(u+iv)=h-b_1v+b_2(u^2-v^2)+O((u^2+v^2)^{3/2}),\qquad b_2>0.
\]

Consequently `h(epsilon)>h` for every sufficiently small nonzero real epsilon. Thus Z genuinely shifts the local obstruction upward along a real zeta perturbation. This does **not** say the former horizontal level remains uncrossable for every composite path. It says that a nearby kernel-zero graph persists, and in a product neighborhood its two sides cannot be joined without crossing that graph. A path could leave the neighborhood, or exploit a globally different deformation; no claim about those possibilities is proved here. Nor is the strip below the shifted graph proved admissible: unexamined source pairs or diagonal/normal/flow failures might already occupy it.

## 10. Roots, physical scope, and first missing arrow

On the central W pair before the event, q0 is positive and the distance root inherited from the real wall is `2 sqrt(x^2-r^2)>0`. The zero has nonzero tau derivative, so no nonvanishing holomorphic distance root extends across it. For the composite fixed-pair germ, the implicit function theorem also gives a local factorization

\[
 q(\tau,\zeta)=(\tau-\tau_*(\zeta))g(\tau,\zeta),
 \qquad g(ih,0)=32i\psi_0\ne0.
\]

A local square root must inherit its sign on a zero-free overlap; it cannot be replaced independently by a principal root on each side. At the real-source graph there is an actual q=0, so the all-pair nonzero margin in TASK A fails. The Helmholtz kernel has its usual inverse-distance singularity there for every fixed original kappa. No assertion is made that every possible distributional, compensated, or altered source-chain representation is thereby impossible.

Neither this geometric calculation nor the positivity of chi constructs the original physical q_K, the two separate Calderon residual identities, a complete spatial Helmholtz germ, or a comparison of histories. No physical field is redefined from free data. No actual arrived field is available here, so no new correction R_sigma is defined. The original kappa, incident direction, obstacles, hidden fluid, modes and resonances are untouched.

Finally, for the specified Z, `Zv=0` and `Zw=(1+x)P_x`. In a marked 017 patch with `(1+x)P_x !=0`, any small nonzero Z-time changes the ell coordinate, hence changes the marked target. Retaining the old target label without an actual path and germ comparison would be invalid.

The first missing arrow is the whole-wall finite composite path with strict source-pair/diagonal/root/area control and the matched original complete Cauchy germ to a useful predeclared target. The present proof is a finite geometric CHECKPOINT, and supplies neither an obstacle-pair exclusion nor new middle arrival.
