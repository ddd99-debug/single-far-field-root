# Whole-boundary composition fails in the proposed global entire angular spaces

Complete bounded function-space countertest, `/root/azimuthal_audit`, 2026-09-08 UTC. This does not assert nonexistence of an exact solution manifold. It identifies a failure of an open product-domain formulation of the nonlinear boundary map, using the actual canonical first velocities and an arbitrarily small genuine outgoing monopole. No native verdict is a premise.

## 1. Exact setup and conclusions

Normalize k=1. Let a<b be the first two positive zeros of j_1 and let the complete canonical first-order field and velocities be those constructed in `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`. Put

    Psi(theta)=theta_x+i theta_y,
    Psi_minus(theta)=theta_x-i theta_y,
    U_0(x)=j_1(r)Psi(x/r),
    kappa_R=j_1'(R), R=a,b.

The origin value of U_0 is its entire continuation. The complex angular quadric is

    Q={theta in C^3: theta_x^2+theta_y^2+theta_z^2=1}.

The squares are complex bilinear, not Hermitian. On Q, Psi and Psi_minus are independent holomorphic coordinate functions; Psi_minus is the complex conjugate of Psi only on the real sphere. The canonical real first velocity has the complete holomorphic extension

    f_R(theta)=-[Psi K_R(theta_z)+Psi_minus K_R#(theta_z)]/kappa_R,    (1.1)
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t),
    T_a,l=1, T_b,l=h_l(b)/h_l(a),
    K_R#(t)=overline(K_R(overline(t))).

The nonzero real kappa_R and complete coefficients Y_l are those of the supplied first-order proof. That proof establishes convergence with every derivative, the entire functions K_R, and the real analytic real velocities on S^2. Section 2 below proves K_R is not identically zero; this is not an additional assumption.

Let h_0(r)=-i exp(ir)/r, the outgoing spherical monopole at k=1. For an entire Helmholtz field v on C^3 and a nonzero complex scalar lambda consider the genuine whole-boundary residual on the real radial graph

    r=R+epsilon f_R(theta),
    B_R(epsilon,lambda;v)(theta)
      =v((R+epsilon f_R(theta))theta)+lambda h_0(R+epsilon f_R(theta)). (1.2)

For sufficiently small real epsilon this is a well-defined smooth trace on a positive real radial graph. It is a trial boundary residual, not an assertion that this trial field satisfies sound-soft boundary conditions.

The conclusions proved here are:

(a) For each R=a,b, every sufficiently small nonzero real epsilon, every lambda!=0, and every entire v, the trace (1.2) has no holomorphic extension to all Q. This includes v=U_0 and arbitrarily small lambda. Therefore a nonlinear whole-boundary map on an open product neighborhood containing these shape and outgoing directions cannot take values in a space of globally holomorphic angular functions. In particular it cannot take values in a fixed A1 class or the union of finite exponential types.

(b) Exponential radius coordinates

    rho_R,epsilon(theta)=R exp(epsilon f_R(theta)/R)                 (1.3)

remove the radius zeros globally on Q and have the same actual first velocity. The monopole trace h_0(rho_R,epsilon) is then holomorphic on all Q. For every fixed nonzero real epsilon, however, it lies in no class with a bound

    |F(theta)|<=C exp(A(1+||theta||)^p), C,A<infinity, 0<p<infinity.   (1.4)

Thus log-radius coordinates do not close the nonlinear map in any fixed finite-order/type angular class. This is a separate growth conclusion, not a claim that all holomorphic Fréchet formulations fail.

(c) Even in the elementary zonal additive direction f(theta)=theta_z, the full monopole trace has a parameter Taylor series of zero radius in every fixed weighted entire Banach space

    X_(A,p)={F entire on C: ||F||_(A,p)=sup_t |F(t)|exp(-A|t|^p)<infinity},
    A>0, 0<p<infinity.                                               (1.5)

Every coefficient in that series is nevertheless an entire polynomial. This is an exact quantitative failure of a proposed fixed-type convergence estimate, rather than an inference from a large finite coefficient table.

## 2. The actual canonical K_R is nonzero and has finite exponential type

We first make explicit why a full A1 spherical-harmonic target is a subspace of O(Q), including all azimuthal orders. Let Y_lm be orthonormal on the real unit sphere and extend it to Q by its homogeneous harmonic polynomial. The complexified addition formula gives

    sum_(m=-l)^l |Y_lm(theta)|^2
      =(2l+1)P_l(||theta||^2)/(4pi), theta in Q.                    (2.0)

One may obtain this formula by extending the usual polynomial addition identity from each real sphere variable to Q and its conjugate; its two sides are restrictions of polynomials in the two variables. Equality on the real sphere is uniqueness on a totally real local chart, followed by polynomial continuation. Equivalently the ordinary solid-harmonic addition polynomial identity gives it directly after theta.theta=1 and bar(theta).bar(theta)=1. Here ||theta||^2=sum |theta_j|^2>=1, since |theta.theta|=1. For u>=1, the elementary Legendre integral

    P_l(u)=(1/pi)integral_0^pi [u+sqrt(u^2-1)cos(v)]^l dv

implies P_l(u)<=(2u)^l. The integral identity itself follows by summing its geometric generating series near zero: the integral of `[1-s(u+sqrt(u^2-1)cos v)]^(-1)` is `(1-2us+s^2)^(-1/2)`, the Legendre generating function.

If the full coefficients obey `|c_lm|<=C A^l/l!`, Cauchy--Schwarz in m and (2.0) bound their degree-l sum by

    C'(2l+1)(sqrt(2)A||theta||)^l/l!.

Summation is locally uniform on every compact subset of Q and has a finite exponential-type bound, after absorbing the linear factor. Each summand is holomorphic. Therefore the entire angular series lies in O(Q), and local Cauchy estimates give normal convergence of all derivatives. The same conclusion holds for an A1 bound stated on the degree-l coefficient l2 norm. Thus the A1 implication in conclusion (a) applies to the complete spherical expansion, not just a selected azimuthal truncation.

First K_R is not identically zero. If it were, multiplication by `(1-t^2)exp(2i phi)` would give an identically zero smooth spherical function. Orthogonality of the complete m=2 harmonics, justified by the proven absolute smooth convergence, forces T_R,l Y_l=0 for every l>=2. All T_R,l are nonzero by the outgoing Hankel identity, so Y_l=0 at every degree.

The original complete first-order boundary system, including its two low rows, would then force

    j_l(b)-overline(tau_l)j_l(a)=0 for every l,
    tau_l=h_l(b)/h_l(a).                                           (2.1)

This is impossible already at every sufficiently large l. To prove it without a finite sampling argument, let E_l=(2l+1)!! and xi=a/b<1. The elementary beta integral in the full first-order proof gives

    |j_l(a)|<=a^l/E_l,
    j_l(b)>=b^l/E_l [1-b^2/(2(2l+3))].                              (2.2)

For the lower bound use cos(bs)>=1-b^2s^2/2 in its real integral and

    integral_-1^1 s^2(1-s^2)^l ds / integral_-1^1 (1-s^2)^l ds
      =1/(2l+3).

The bracket in (2.2) is at least 1/2 for all sufficiently large l. The complete positive Hankel-square bound gives

    |tau_l|<=xi^(l+1)exp(b^2/(l+1)).

Consequently

    |tau_l j_l(a)|/j_l(b)
      <=2xi^(2l+1)exp(b^2/(l+1)) ->0.                               (2.3)

This contradicts (2.1). The argument applies to both R=a and R=b, so neither K_R is zero.

For completeness the canonical f_R itself belongs to a finite exponential-type angular class. The actual infinite first-order row estimate is

    |S_l|<=C16^l/(2l-3)!!+30l H_(l-2)^*||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Since the infinite solution S is bounded by the complete finite-inverse plus analytic-tail proof, this implies `|S_l|<=C A^l/l!` after increasing constants. It also implies that bound for Y_l=S_l-S_(l+2). The transfer T_R,l costs only a geometric factor. The finite coefficient formula for P_l and its fixed derivatives then yields

    |K_R(t)|<=C exp(B(1+|t|)),
    |f_R(theta)|<=C' exp(B'(1+||theta||)).                            (2.4)

All polynomial factors are absorbed in a larger finite B'. Thus the countertest uses the actual first velocity lying in the proposed finite-type input class, not an unrelated nonanalytic shape direction.

## 3. An explicit complex curve and unavoidable radius zeros

Fix either R. Because K_R is nonzero entire, there exists a real t_0 in (-1,1) such that K=K_R(t_0)!=0. A rational such t_0 may be chosen by density: otherwise the entire function would vanish identically. Set s_0^2=1-t_0^2>0. Since t_0 is real, K_R#(t_0)=bar(K).

For z in C* define

    theta_x(z)=[z+s_0^2/z]/2,
    theta_y(z)=[z-s_0^2/z]/(2i),
    theta_z(z)=t_0.                                                 (3.1)

This is a holomorphic map from C* into Q. Direct substitution gives

    theta_x(z)^2+theta_y(z)^2=s_0^2,
    Psi(theta(z))=z, Psi_minus(theta(z))=s_0^2/z.

Its image is an unbounded complex curve in Q. Its circle |z|=s_0 is exactly the real latitude at t_0. Along the whole complex curve,

    f_R(theta(z))=-[Kz+s_0^2 bar(K)/z]/kappa_R,
    rho(z)=R-epsilon[Kz+s_0^2 bar(K)/z]/kappa_R.                    (3.2)

For every epsilon!=0, the equation rho(z)=0 is the quadratic

    K z^2-(R kappa_R/epsilon)z+s_0^2 bar(K)=0.                    (3.3)

Both the leading and constant coefficients are nonzero. The fundamental theorem of algebra therefore gives two roots with multiplicity, and every root belongs to C*. No root at infinity or at z=0 is being used as a purported pole in the domain. Explicitly the roots are

    z_+/-=[R kappa_R/epsilon +/- sqrt((R kappa_R/epsilon)^2
                                  -4s_0^2|K|^2)]/(2K).          (3.4)

A double root is allowed; the pole argument below uses its actual multiplicity. For sufficiently small real epsilon the discriminant is nonzero, but that strengthening is unnecessary.

Choose a small real interval with `|epsilon| ||f_R||_(C0(S^2))<R/2`. The real radius is then positive everywhere and the graph is a genuine real analytic surface. At the same time (3.3) still has its complex zeros, none of which lies on the real latitude circle because the radius there is positive. The phenomenon persists under arbitrarily small real shape perturbations.

## 4. Genuine poles, uniqueness of extension, and the open product-domain failure

Let z_0 be a root of (3.3), of multiplicity m>=1. Since rho is nonconstant holomorphic near z_0,

    rho(z)=c(z-z_0)^m+O((z-z_0)^(m+1)), c!=0.

The exact outgoing function has Laurent expansion

    h_0(w)=-i/w+1+O(w).

Thus lambda h_0(rho(z)) has a pole of order m, with nonzero leading coefficient `-i lambda/c`. On the other hand the vector rho(z)theta(z) is holomorphic at z_0 and equals the origin there. For every globally entire incident v, `v(rho(z)theta(z))` is holomorphic at z_0. It cannot cancel this pole. In particular the entire base U_0 cannot cancel it.

It remains to verify that this complex pole really prevents an entire extension of the prescribed real trace; one must not merely display an irrelevant branch. Suppose an extension G in O(Q) existed. Then G(theta(z)) would be holomorphic on C*. On |z|=s_0 it equals exactly the real trace (1.2), hence the displayed meromorphic expression in (3.2). Both are holomorphic in a neighborhood of this circle, since rho is positive there. The one-variable identity theorem implies equality on C* minus the finite zero set of rho; that domain is connected. The equality contradicts the pole at z_0, where G(theta(z)) is holomorphic. No ambiguity of an outgoing square-root branch is involved: the branch along the real graph is the positive radius and its explicit analytic continuation is rho(z).

The monopole lambda h_0 is a genuine outgoing Helmholtz field on every real region r>0, smooth on r>=a and on a fixed inward collar. It has just one nonzero spherical mode. It belongs to every ordinary outgoing A2 coefficient space and tends to zero in such a space as lambda tends to zero. Its use is therefore legitimate even if the proposed outgoing space is much smaller than all smooth outgoing fields.

This proves (a) precisely as a failure of a nonlinear map on an **open product neighborhood**. Any such neighborhood containing the continuous shape direction epsilon f_R and the outgoing direction lambda h_0 contains nonzero sufficiently small values of both parameters. Taking the incident field to be U_0 already produces a boundary residual outside O(Q). Consequently the map cannot be assigned a Banach-space right inverse in that proposed domain/codomain formulation; the underlying nonlinear map is not defined there with the claimed values.

This does not show that a constrained or correlated set of exact solutions is empty. Exact solutions may enforce cancellation among many field components, or use a different shape parametrization and boundary-function scale. A right inverse in finite complex collars is also a different question. The countertest does not establish failure of every analytic-scale or Fréchet method and does not rule out a convergent exact solution manifold.

## 5. Exponential radius removes poles but breaks every finite-order bound

Use (1.3), with the actual same first velocity. It is nonzero and holomorphic everywhere on Q, and is real positive on S^2 for every real epsilon. The monopole composition h_0(rho_R,epsilon) is therefore holomorphic on Q.

On the explicit curve (3.1), write

    f_R(theta(z))=A z+B/z,
    A=-K/kappa_R!=0, B=-s_0^2 bar(K)/kappa_R!=0.

Fix real epsilon!=0. For x tending to positive infinity, set

    c_x=(R/epsilon)(x-i pi/2).

Solve `A z_x+B/z_x=c_x` using the root with

    z_x=c_x/A+O(1/x).

This root exists for all sufficiently large x by the quadratic formula, choosing its square root asymptotic to c_x. It belongs to C*, has |z_x| comparable to x, and gives `||theta(z_x)||<=C(1+x)` from (3.1). At these exact points,

    rho_R,epsilon(theta(z_x))=R exp(x-i pi/2)=-iR exp(x),
    |h_0(rho_R,epsilon(theta(z_x)))|
       =R^(-1)exp(R exp(x)-x).                                     (5.1)

For every finite A_0,p,C_0 with p>0, the logarithm of (5.1) eventually exceeds `log C_0+A_0(1+||theta(z_x)||)^p`. This proves the failure of (1.4) at every finite order and type. It uses the full composition, not a bound on individual Taylor coefficients.

If a proposed formulation uses log-radius coordinates, the canonical input `epsilon f_R/R` belongs to a finite-exponential-type class of order one by (2.4), hence to the union of finite-order classes. Its monopole boundary output does not belong to that union. No claim is made that the canonical input has order strictly less than one. For fixed shape the full residual is linear in the field. If both the U_0 trace and the U_0+lambda h_0 trace were in the union, their difference would be also; (5.1) rules this out. Thus changing to nonvanishing radius coordinates does not repair a finite-order target on an open product neighborhood containing this canonical input direction.

This conclusion is only about finite-order targets. It does not contradict the holomorphy just proved in O(Q), and it does not by itself preclude an all-growth holomorphic Fréchet scale.

## 6. An exact zero-radius Taylor countertest in fixed entire Banach norms

Here an elementary zonal direction gives a particularly transparent norm calculation. Take any fixed R>0 and the real smooth additive radius `R+epsilon t`, t=theta_z. For |epsilon|<R this is a positive real graph. Its monopole trace is

    h_0(R+epsilon t)=sum_(n>=0) a_n epsilon^n t^n,
    a_n=-i exp(iR)(-1)^n R^(-n-1) sum_(j=0)^n (-iR)^j/j!.          (6.1)

This expansion follows by multiplying the exact exponential and geometric series for |epsilon t|<R. The finite sum tends to exp(-iR), of modulus one. Hence for all sufficiently large n,

    |a_n|>=(1/2)R^(-n-1).                                         (6.2)

For the explicit norm (1.5), direct optimization of r^n exp(-A r^p) gives

    ||t^n||_(A,p)=(n/(A p e))^(n/p), n>=1.                       (6.3)

Therefore

    ||a_n t^n||_(A,p)^(1/n)
       >=(1/R)(2R)^(-1/n)(n/(A p e))^(1/p) ->infinity.            (6.4)

Every coefficient is an entire polynomial and belongs to X_(A,p). Nevertheless the series has zero radius of convergence in that Banach space, for every fixed finite p and A. In particular there is no analytic Banach-valued boundary-composition germ with these Taylor coefficients. The conclusion also follows from the actual pole at `t=-R/epsilon`, but (6.4) pinpoints the exact failure of a uniform type estimate despite arbitrarily many finite jets.

For a path tending to the base field one may multiply the outgoing monopole by lambda=epsilon. This only shifts the coefficient index and leaves the zero-radius conclusion unchanged. These are genuine Helmholtz outgoing trial fields, not the harmonic function 1/r with the wrong wavenumber.

## 7. Research and dependency boundary

The canonical conclusions (a),(b) use the complete supplied first-order construction, its actual bounded infinite inverse and coefficient formulas, and the elementary beta/Hankel estimates already proved there. Section 2 supplies the previously unstated fact K_R!=0. The geometric curve, polynomial radius zeros, genuine Laurent pole, one-variable extension contradiction, exponential-radius growth and Banach coefficient estimate are derived completely here. No general shell eigenfunction is presumed to extend to a globally entire illumination.

The result diagnoses two concrete proposed function-space bridges. Additive global entire angular graph coordinates fail because a legitimate outgoing direction produces complex poles; nonvanishing exponential coordinates avoid those zeros but leave every fixed finite-order/type angular class. An all-growth holomorphic formulation with a suitable nonlinear right inverse is not disproved. This countertest does not construct or exclude an exact equal-data obstacle pair, does not continue the auxiliary family to epsilon=1, and does not resolve the original single-plane Goal.
