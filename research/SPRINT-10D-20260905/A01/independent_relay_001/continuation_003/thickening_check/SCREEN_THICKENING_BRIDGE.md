# A complete screen-to-smooth-obstacle bridge

RH_MODE: AUDIT_RH. This is a scoped independent mathematical reconstruction for the phase author. No native verifier was called. The fixed original k>0, d in S^2, and coefficient-one incident plane wave p(x)=exp(ik d dot x) are retained.

## 1. Statement and exact hypotheses

Fix R>0 and two open geodesic disks on S_R whose closures are disjoint. Their angular centers are v_1,v_2 in S^2 and angular radii alpha_1,alpha_2 in (0,pi). Let Sigma be S_R with those two open disks removed. Thus Sigma is a compact smooth annulus with its two edge circles included. The complement R^3\Sigma is connected.

There are explicitly constructed bounded open obstacles D_eta, eta>0 sufficiently small, with C-infinity one-sided boundaries and connected exteriors, such that

    Sigma subset D_eta,
    closure(D_eta) subset {x:dist(x,Sigma)<=C eta},
                                                        (1.1)

and two open through-holes remain. For every fixed k,d, the physical sound-soft total fields U_eta for D_eta converge to the unique finite-energy Dirichlet screen total field U_0 in C^m on every compact subset of R^3\Sigma, for each finite m. All of these fields have exactly incident p and outgoing scattered parts.

In a fixed outer ball B_L containing the screen and all sufficiently small D_eta, the zero extensions of U_eta converge to U_0 strongly in H^1(B_L). The screen field here is a global H^1(B_L) function with trace zero on Sigma. This is also the usual two-sided finite-energy Dirichlet field on the screen complement.

Neither R nor the windows vary during eta tending to zero. No estimate uniform as the windows close, or as R approaches an interior eigenfrequency, is asserted.

## 2. An explicit smooth thickening with connected exterior

Put theta=x/|x|, r=|x|, and define on S^2

    f_i(theta)=cos(alpha_i)-theta dot v_i,
    F(theta)=f_1(theta)f_2(theta).

Disjointness of the closed disks implies that the two f_i are never simultaneously negative. Hence F>=0 precisely on the angular screen, and F<0 precisely in the two windows. Its tangential gradient is nonzero on the two rim circles F=0. By compactness there is a fixed neighborhood of those circles in which this gradient remains nonzero. Small negative level sets F=-s consist of one smooth circle inside each window; they remove only a collar from the original windows.

Define a smooth real function

    q(s)=0                         for s<=0,
    q(s)=s exp(-1/s)                for s>0.

It is C-infinity at zero, and q'(s)=exp(-1/s)(1+1/s)>0 for s>0. Let b be the unique root q(b)=1. Since q(1)<1<q(2), one has 1<b<2.

For a sufficiently small dimensionless eta>0, set

    D_eta={
      x!=0:
      (r-R)^2+(R eta)^2 q(-F(theta)/eta)^2 < (R eta)^2
    }.                                                   (2.1)

It lies in R(1-eta)<r<R(1+eta); choose eta<1/2. The origin is therefore irrelevant to the defining function's smoothness. The screen lies in D_eta because r=R and q(-F/eta)=0 on Sigma.

Let H_eta be the left side of (2.1) minus its right side. At H_eta=0, if r!=R its radial derivative 2(r-R) is nonzero. If r=R, then q(-F/eta)=1, so F=-b eta. At these points the tangential derivative is a nonzero scalar multiple of the tangential derivative of F. It is nonzero for all sufficiently small eta. Thus zero is a regular level of H_eta, and D_eta has a compact C-infinity one-sided boundary. In particular its closure is exactly the sublevel set H_eta<=0 in the fixed shell annulus.

Every point of D_eta has |r-R|<R eta and F(theta)>-b eta. If F(theta)>=0, its radial projection belongs to Sigma. If F(theta)<0, it lies in a window collar where

    dist_(S^2)(theta,{F=0}) <= C_1 |F(theta)| <= C_1 b eta.

This estimate follows in a compact regular-level collar from the nonzero gradient of F, or from its smooth product coordinates. Joining first radially and then along the sphere proves (1.1), after increasing C for the fixed R and window geometry. The same estimate holds for the closure.

For each direction theta write q_theta=q(-F(theta)/eta). If q_theta<1, the closed obstacle on that ray is exactly

    R-R eta sqrt(1-q_theta^2)
        <= r <=
    R+R eta sqrt(1-q_theta^2).                             (2.2)

If q_theta=1 it is the single point r=R, and if q_theta>1 it is empty. In particular, every exterior point can move radially either into the unobstructed central ball r<R(1-eta) or into the outer region r>R(1+eta). A fixed direction strictly inside either original window has F<0; for all small eta it satisfies F<-b eta, so that the entire corresponding open angular cone is unobstructed. The central ball connects to the outer region through either such cone. This proves that R^3\closure(D_eta) is path connected and that both open through-holes remain.

The angular set F>-b eta is an annulus with a small collar added along each rim; each removed set F<=-b eta is a closed disk strictly inside the corresponding original window. Formula (2.2) is its smooth rounded solid thickening. The proof of exterior connectivity does not rely on a solid-torus classification or on a general regular-neighborhood theorem.

## 3. The limiting energy space and the edge cutoff

Fix L>R with a positive margin around all sufficiently small D_eta. Use complex H^1(B_L), and define closed subspaces

    V_eta={v in H^1(B_L):v=0 almost everywhere on D_eta},
    V_0={v in H^1(B_L):trace_(S_R)(v)=0 almost everywhere on Sigma}.

The global trace on S_R is continuous from H^1(B_L) to H^(1/2)(S_R). The edge circles have surface measure zero and do not alter the almost-everywhere trace condition.

The essential density assertion is

    V_0 = closure in H^1(B_L) of smooth functions on closure(B_L)
          that vanish on a neighborhood of Sigma.          (3.1)

Here smoothness at the outer sphere is allowed with arbitrary trace: this is not an H^1_0(B_L) density statement.

### Edge capacity, with the actual error estimate

Let E be one smooth compact edge circle. In a sufficiently small tubular neighborhood its transverse distance rho has |grad rho|=1 almost everywhere, and the volume element is bounded by a constant times rho d rho d theta d s. For small delta in (0,1), let chi_delta be zero when rho<=delta^2, equal to

    log(rho/delta^2)/log(1/delta)

when delta^2<rho<delta, and one when rho>=delta. It is Lipschitz for fixed delta. Direct integration gives

    integral |grad chi_delta|^2 <= C/|log delta|,
    ||1-chi_delta||_L2^2 <= C delta^2.                      (3.2)

Thus E has zero H^1 capacity. The two circles have disjoint small tubes; multiplying their cutoffs gives the same estimates up to a fixed constant.

For an arbitrary complex v in V_0, first apply the radial truncation T_M(z)=z min(1,M/|z|), with T_M(0)=0. The bounded Lipschitz chain rule gives T_M(v) in H^1, the same zero trace, and T_M(v)->v in H^1 as M tends to infinity. For the gradient convergence, the derivative of T_M is the identity on |v|<M and is uniformly bounded elsewhere; the error is dominated by a constant times |grad v| on the shrinking sets |v|>=M.

With M fixed, multiply T_M(v) by the edge cutoffs. The only potentially dangerous gradient term obeys

    ||T_M(v) grad chi_delta||_L2^2
       <= M^2 integral |grad chi_delta|^2 ->0.

The remaining L^2 and gradient errors tend to zero by absolute continuity on the shrinking tubes and by pointwise convergence of chi_delta. Consequently functions in V_0 that vanish in an open neighborhood of both edges are dense in V_0.

The bounded truncation is essential to this elementary proof: (3.2) alone does not bound v grad chi_delta for a general unbounded H^1 function.

### Removing the rest of the screen by normal Hardy cutoffs

For a function already zero near the edges, cover the remaining compact portion of Sigma by finitely many smooth charts away from those edges, and use a partition of unity. In each chart, t is a signed normal coordinate, the screen is t=0, and the localized function has zero trace there.

The one-dimensional Hardy inequality on each side, integrated over tangential coordinates and transferred through the smooth chart, gives

    integral |v/t|^2 <= C integral (|grad v|^2+|v|^2)        (3.3)

for the localized function. The harmless L^2 term accommodates the cutoff and finite chart size.

Let a normal cutoff be zero for |t|<=h and one for |t|>=2h, with derivative bounded by C/h. The squared derivative error is bounded by

    C integral_(h<|t|<2h) |v/t|^2 ->0,                    (3.4)

because the integrand in (3.3) is integrable. All remaining H^1 errors are integrals of integrable functions over a shrinking strip. Finite localization therefore approximates v by H^1 functions zero on a neighborhood of the entire screen, including the edge neighborhoods retained in the preceding step.

Finally extend such functions across the smooth outer sphere and mollify on a scale smaller than their positive distance from Sigma. This gives (3.1). It introduces no condition at the outer sphere and preserves a smaller zero neighborhood of Sigma.

## 4. Mosco convergence: both directions

If v_eta in V_eta converges weakly in H^1(B_L), its limit lies in V_0. Indeed Sigma is contained in the open D_eta, so each v_eta has zero trace on Sigma. Thus V_eta is contained in the fixed weakly closed space V_0.

Conversely, let v be in V_0. By (3.1) choose v_n->v in H^1, where each v_n vanishes on a neighborhood of Sigma. By (1.1), for every fixed n it belongs to V_eta for all sufficiently small eta. Choose n=n(eta) tending to infinity slowly enough that v_n belongs to V_eta. Then v_eta:=v_n(eta) converges strongly to v in H^1.

This proves exactly the weak-liminf and strong-recovery properties required below. The obstacles need not form a nested family. Hausdorff shrinking alone would not imply these properties for an arbitrary screen; the density proof in section 3 is the missing substantive ingredient.

## 5. An exact outer-sphere DtN estimate

Let T be the outgoing Dirichlet-to-Neumann map on S_L, with normal in the increasing-r direction. On a degree-l spherical harmonic it has eigenvalue

    t_l=k h_l^(1)'(kL)/h_l^(1)(kL).                         (5.1)

This operator is bounded H^(1/2)(S_L)->H^(-1/2)(S_L). We give exact estimates sufficient for that assertion, coercivity modulo mass, and uniqueness, without a large-order remainder.

For real z>0 define

    Q_l(z)=sum_(j=0)^l A_lj z^(-2j),
    A_lj=(l+j)!/(l-j)! * (2j)!/[2^(2j)(j!)^2].

Then

    |h_l^(1)(z)|^2=z^(-2) Q_l(z),          A_lj>0.          (5.2)

For completeness, the elementary finite expression

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z
       * sum_(m=0)^l i^m (l+m)!/[m!(l-m)!(2z)^m]

shows that |z h_l^(1)(z)|^2 is an even polynomial in 1/z with constant term one and degree at most 2l. Its coefficients can be checked without a convolution calculation. The Riccati function w=z h_l^(1)(z) satisfies

    w''+(1-l(l+1)/z^2)w=0.

For Q=|w|^2, differentiation therefore gives

    Q'''+4(1-l(l+1)/z^2)Q'+4l(l+1)Q/z^3=0.

Comparing coefficients, beginning with A_l0=1, gives

    A_l,j+1
      =[(2j+1)(l-j)(l+j+1)/(2(j+1))] A_lj.

This recurrence yields exactly (5.2) and terminates at j=l.

Let z=kL. Taking the logarithmic derivative of (5.2) yields

    Re t_l=-(1/L)
      * [1+(sum_j j A_lj z^(-2j))/(sum_j A_lj z^(-2j))].

The weights are positive and 0<=j<=l, so

    -(l+1)/L <= Re t_l <= -1/L.                            (5.3)

The spherical Bessel Wronskian j_l y_l'-j_l' y_l=1/z^2 gives

    Im t_l=k/Q_l(kL),          0<Im t_l<=k.                (5.4)

Equations (5.3)--(5.4) give |t_l|<=C(1+l), proving the stated Sobolev boundedness by the spherical harmonic definitions of these spaces. They also give

    Re <T phi,phi> <= -(1/L)||phi||_L2(S_L)^2,             (5.5)
    Im <T phi,phi> >=0,

with equality in the second line only for phi=0. In the last assertion every individual harmonic coefficient must vanish; a uniform positive lower bound in l is not claimed.

These statements hold at every k>0. There is no restriction excluding Dirichlet eigenfrequencies of the outer ball.

## 6. A fixed variational formulation and uniqueness

For u,v in H^1(B_L), let

    a(u,v)=integral_(B_L)
             (grad u dot conjugate(grad v)-k^2 u conjugate(v))
             -<T gamma u,gamma v>,
    f(v)=<partial_r p-T(gamma p),gamma v>_(S_L),           (6.1)

where gamma is the trace on S_L and the pairing is linear in its first argument. The form is bounded and independent of eta. By (5.5),

    Re a(v,v)+(k^2+1)||v||_L2(B_L)^2 >= ||v||_H1(B_L)^2.  (6.2)

Thus the Gårding constant is completely independent of the obstacle geometry.

For V equal to V_eta or V_0, solve

    U in V,          a(U,v)=f(v) for every v in V.          (6.3)

The shifted form in (6.2) is coercive on each closed V. Its mass correction is compact, by the compact embedding H^1(B_L)->L^2(B_L), restricted to V. Therefore the associated operator is Fredholm of index zero. It remains to prove homogeneous uniqueness.

If w in V solves the homogeneous equation, testing with w and taking imaginary parts gives Im<T gamma w,gamma w>=0. Formula (5.4) gives gamma w=0. The weak equation also imposes its homogeneous outgoing boundary condition. Extend w by the outgoing exterior solution outside S_L, which is now identically zero. The weak equation, tested by restrictions of smooth functions supported away from the obstacle or screen, shows that the extension is a weak Helmholtz solution across S_L as well as elsewhere in its complement. There is no derivative jump across S_L.

This complement is connected, by section 2 for D_eta and through either window for Sigma. Analytic unique continuation from the exterior of B_L therefore makes w zero everywhere. For V_eta the zero extension already vanishes inside D_eta. For V_0 the screen has volume measure zero, so vanishing on its complement is vanishing in H^1(B_L). This proves uniqueness and hence existence in (6.3).

For D_eta, the variational solution is exactly the physical sound-soft solution after zero extension. Extend outside S_L by

    p + P_ext(gamma U-gamma p).

Equation (6.1) matches both the total trace and its normal derivative across S_L. It gives the Helmholtz equation throughout the exterior, the zero trace on every smooth obstacle boundary component, and an outgoing scattered part. Smooth boundary regularity gives the usual physical interpretation.

For Sigma, the same argument gives the finite-energy Dirichlet screen problem. A global H^1 field with zero trace on the screen is precisely a field with zero traces on both smooth faces: the two one-sided traces coincide, and zero jump allows H^1 gluing. Away from the edges this is the elementary smooth-interface gluing theorem. The capacity and density argument of section 3 removes the edge set without an additional condition.

If a screen field has instead already been constructed by an interior/exterior Poisson matching formula, it coincides with (6.3): its matching traces give global H^1 membership; its weak Helmholtz equation off Sigma gives (6.3) first for tests zero near Sigma, and (3.1) then gives it for all of V_0. Uniqueness finishes the identification.

## 7. Uniform bounds and strong convergence

Suppose the solutions U_eta of (6.3) were unbounded in H^1 along a sequence eta tending to zero. Normalize w_eta=U_eta/||U_eta||_H1. A subsequence converges weakly in H^1 and strongly in L^2 to w. Section 4 puts w in V_0.

For any v in V_0 choose a strong recovery sequence v_eta in V_eta. Then

    a(w_eta,v_eta)=f(v_eta)/||U_eta||_H1 ->0.

Boundedness of a permits passage to the limit, giving a(w,v)=0 for all v in V_0. Uniqueness gives w=0. But testing the normalized equation by w_eta and using (6.2) gives

    1 <= Re[f(w_eta)/||U_eta||_H1]
             +(k^2+1)||w_eta||_L2^2 ->0,

a contradiction. The solution norms are therefore uniformly bounded for all sufficiently small eta.

Every weak H^1 subsequential limit of U_eta lies in V_0 and, by the same recovery tests, solves its unique equation. Thus the whole family converges weakly in H^1 and strongly in L^2 to U_0.

Choose v_eta in V_eta converging strongly in H^1 to U_0, and put e_eta=U_eta-v_eta. Then e_eta belongs to V_eta, converges weakly in H^1 and strongly in L^2 to zero, and

    a(e_eta,e_eta)=f(e_eta)-a(v_eta,e_eta) ->0.

For the last term, write v_eta=U_0+(v_eta-U_0); the first part tends to zero by weak convergence of e_eta and the second by boundedness of a and strong convergence of v_eta. Gårding now gives e_eta->0 strongly in H^1, and hence

    U_eta -> U_0 strongly in H^1(B_L).                     (7.1)

No geometry-dependent inverse bound was presumed. The argument would fail if the limiting homogeneous screen problem were nonunique; the fixed open windows and connected complement are used precisely at that point.

## 8. Convergence off the screen and audit boundary

Let K be any compact subset of R^3\Sigma. Its distance from Sigma is positive. Enlarge the fixed outer sphere once, if necessary, to contain a neighborhood of K; all of the preceding arguments apply to that fixed sphere and the same physical fields. For small eta, (1.1) leaves this neighborhood free of obstacles. The difference U_eta-U_0 solves the homogeneous Helmholtz equation there.

Interior elliptic estimates of arbitrary order bound its H^s norm on a smaller neighborhood by its L^2 norm on a slightly larger one. Sobolev embedding and (7.1) therefore prove

    ||U_eta-U_0||_C^m(K) ->0

for every finite m. In particular this supplies the requested C^1 convergence. It is not a statement across Sigma.

No genuine gap was found in this scoped bridge after the explicit geometry and density steps are supplied. It does not prove the phase author's separate two-window asymptotics, resonant projection, or screen-vortex construction. It proves the implication from an already established finite-energy screen field with a stable local C^1 feature away from Sigma to persistence of that feature for sufficiently thin admissible smooth obstacles with the same incident wave.

There is no interchange of thickness, aperture, and resonance limits: the last two are fixed inputs throughout this proof. No physical equal-far-field obstacle pair or closed extra zero surface is produced.

## 9. Reproducibility and dependencies

All computations above are exact finite algebra or inequalities. No numerical code or empirical convergence test is used. The analytic foundations are the Sobolev trace and extension theorems on smooth domains, the bounded Lipschitz chain rule, the one-dimensional Hardy inequality, compact Rellich embedding, Lax--Milgram and the compact-perturbation Fredholm alternative, smooth-interface H^1 gluing, and interior analyticity/elliptic regularity for the constant-coefficient Helmholtz equation.

The specialized geometry, edge-capacity estimate, recovery sequence, DtN sign and size estimates, limiting uniqueness, uniform solution bound, and strong convergence have all been reconstructed explicitly above rather than imported as a black-box screen-thickening theorem.
