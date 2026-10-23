# Proof and unresolved nonlinear estimate

execution_backend: PHAROS. closuredeep R4. AUTHOR_UNVERIFIED.
This proof supports the partial proposition S.md. It does not assert
the missing hypothesis R_trace<infinity for the actual profile.

## 1. Actual Eulerian coefficients, rather than transported fields

Use the fixed ambient normal cutoff of ac6edaca56e3ddfa, or a smaller
fixed collar cutoff with the same wall trace. Write Phi_a=Id+aV,
where V=f nu on the entire reference wall and V is zero near a fixed
enclosing sphere S_R. For real |a| sufficiently small, this is an
ambient diffeomorphism. To see the global assertion, impose
|a| ||DV||_infinity<1/2. The inequality
|Phi_a(x)-Phi_a(y)|>=|x-y|/2 gives injectivity; the map is proper and a
local diffeomorphism, so its image is both open and closed in R^3.
It is therefore onto. Embeddedness, one-sidedness, connected material,
connected complete boundary and connected exterior are preserved.
Taking also |a| ||f||_infinity<(8/k-b_*)/2 ensures C_(b_*) is inside B_a.
Take a_geom smaller than these bounds and the native chart radius.

The carrying fixed-space proof is 9c6765dbbdd8695f, reproduced N22
proof sections 0-1: on the complete truncated exterior the pulled-back
total field solves an invertible form with the full outgoing sphere DtN.
On the fixed space V0={v in H^1(B_R\closure B):v|_(partial B)=0},
denote the corresponding operator by mathcal B_a:V0->V0*. Its form is

 <mathcal B_a v,w>=integral_(B_R\closure B)
       [A_a grad v dot grad conjugate(w)-k^2 J_a v conjugate(w)]
       -<T_R gamma_R v,gamma_R w>.

The coefficients are

 A_a=det(I+aDV)(I+aDV)^(-1)(I+aDV)^(-T),
 J_a=det(I+aDV),
 ell_p(v)=<partial_r p-T_R p,gamma_R v>.

The fixed load ell_p retains the original unit plane; it does not change
with a. On a complex disk the same rational formulas, using transpose
and determinant without conjugating a, are holomorphic bounded operator
coefficients. Choose a_ext>0 so

 sup_(|a|<2a_ext)||mathcal B_a-mathcal B_0||
                         < (2||mathcal B_0^(-1)||)^(-1).

The Neumann series gives a holomorphic H^1 solution on that fixed real
domain. This is a coefficient complexification, not a physical complex
obstacle. Its real restriction is the actual U_(B_a) pulled back by Phi_a,
by the complete exterior uniqueness in the cited native proof.

Every finite real parameter derivative is smooth up to the wall.
Indeed, differentiate the fixed weak equation finitely many times.
Each differentiated equation has the same invertible principal form and
smooth lower data from preceding derivatives. The fixed-chart elliptic
estimates from native 9c give all finite Sobolev orders inductively.
The difference-quotient remainder equations give convergence in those
orders, not merely formal differentiated equations. Sobolev embedding
then gives every finite smooth material derivative. Applying the finite
chain rule for Phi_a^(-1) gives every finite Eulerian coefficient u_n.

On each fixed exterior compact set this calculation is an actual
physical derivative. It solves (Delta+k^2)u_n=0 and, for n>=1, has the
outgoing sphere condition with zero incident derivative. On the complete
wall, differentiating

 U_(B_a)(Y(8/k+a f,theta,phi))=0

at order n gives, after division by n!,

 sum_(j=0)^n f^j/j! partial_r^j u_(n-j)|_(r=8/k)=0.

This is S1. The path is linear in physical r, so there are no missing
normal-transport terms in this particular Eulerian trace recurrence.
The individual material derivatives would have other terms; we do not
substitute them for u_n. On any fixed open set where V=0, the u_n are
the actual holomorphic Taylor coefficients of the fixed-space solution,
with a positive convergence radius a_ext. This observation will identify
a summed deep field, if one is eventually constructed.

## 2. Exact separated equation and coefficient domains

Dimensionless cylindrical coordinates are rho=k sqrt(x1^2+x2^2),
Y=kx3 and X=rho-32. For a single azimuthal component
u(rho,Y) exp(im phi), Helmholtz gives

 u_(rho rho)+rho^(-1)u_rho+u_(YY)+(1-m^2/rho^2)u=0.

Set v=sqrt(rho)u. Differentiation gives

 v_(XX)+v_(YY)+[1+(1/4-m^2)/(32+X)^2]v=0.             (2.1)

Thus the scalar gauge term 1/(4rho^2) and the real negative m^2/rho^2
term are both retained. Put X+iY=8 exp(alpha), X-iY=8 exp(beta).
The complexified equation is

 F_(alpha beta)+C_m(alpha,beta)F=0,
 C_m=64exp(alpha+beta)[1/4+(1-4m^2)/
                                  (4(64+8e^alpha+8e^beta)^2)].       (2.2)

On the real meridian alpha=t+i theta, beta=t-i theta and the wall is t=0.
On every E_c=D_c x (-D_c) from S.md,

 |64+8e^alpha+8e^beta|>36, |C_m|<=M_m,
 sqrt(M_m)<=sqrt(49(1+1/1296))+(7/18)|m|.              (2.3)

The physical gauge extends holomorphically: rho=(64+8e^alpha+8e^beta)/2
has real part >18 on these products. Its square root is the branch
positive on the physical slice. No chart crosses the physical rotation
axis. Outside the newly continued toroidal shell we keep the original
three-dimensional exterior solution, including that axis.

## 3. Exact external scalar continuation input and applicability

CAR72 is Oleg Carleton, Reflecting Solutions of High Order Elliptic
Differential Equations in Two Independent Variables Across Analytic Arcs,
UCSB dissertation, June 1972, NASA-CR-135667, NTRS 19730023750.
The used result is scalar Lemma 2.2, printed pp.51-60, with Definitions
0.1, 1.1 and 2.2 and the standing disjoint-reflection convention on p.33.
The exact primary PDF and extracted text are in the source ledger.
This is not an arXiv paper; the Matlas query did not locate it. The
NASA primary record and PDF provide the fallback source identification.

Here is its complete specialized statement used here. Let I be a bounded
open real interval, Omega=I+i(-l,0), K=I, and E=I+i(-l,l). Suppose
C(z,zeta) is holomorphic on E x E. If v is a C^2 solution of
v_(z zbar)+C(z,zbar)v=0 on Omega, is C^1 on Omega union K, and on K
has boundary trace h with h holomorphic on E, then v extends as a
solution across K to all E, and its complexification is a single-valued
holomorphic function on E x E. For complex v with a real physical
operator, apply the assertion separately to its real and imaginary
parts, then add.

To obtain this specialization from the printed main case of Lemma 2.2,
use its analytic reflection function G(z)=z and the first-order boundary
condition v_z+v_zeta-h'(z)=0 along K. Thus A0=B0=1, C0=0,
F0(z,zeta)=-h'(z), and both required first-derivative coefficients are
nowhere zero. The Dirichlet remark on p.60 gives the same conclusion,
but is not needed to infer it. Its arbitrary boundary derivative datum
is supplied by the actual trace, not by a selectable normal derivative.

The rectangles are simply connected rectifiable Jordan domains, adjacent
to their open straight arc in the source's Definition 0.1. Their open
reflected sides are disjoint; G is one-to-one with derivative one.
The term 'fundamental domain' means exactly holomorphy of all equation
coefficients on the FULL doubled product (Definition 1.1), not just near
the physical diagonal. Equation (2.3) checks this here, with l=L and
z=-i alpha=theta-it, zeta=i beta=theta+it. In these coordinates
the coefficient is C_m(iz,-i zeta). The zero first-order and forcing
coefficients are holomorphic. Smooth exterior Poisson solutions supply
the required C^2 interior and C^1 boundary regularity.

The full primary scalar proof was read. Its Theorem 1.2 represents the
solution using two analytic one-variable densities and the Riemann
kernel. Boundary differentiation produces the one-variable Volterra
equation (2.25); its resolvent (2.26) continues the first density, and
(2.27) gives the second without a false reality shortcut. Formula
(2.20) then gives the full doubled-product function. Chapter I's initial
product-complexification and global Riemann statements are attributed
there to Vekua, New Methods for Solving Elliptic Equations (1967),
Chapter I. That book was not independently read here. We cite Carleton's
stated primary lemma, with its dependencies disclosed, not an invented
Vekua theorem number. The special A=B=0 Riemann kernels needed for our
quantitative estimate are constructed internally below.

SAV10 is Tatiana Savina, On non-local reflection for elliptic equations
of the second order in R^2 (the Dirichlet condition), arXiv:1009.1262v1
(2010), Theorem 3.1, equations (3.2)-(3.3). The exact zero-first-order
LOCAL formula is restated in section 7 below. Its normalization and
domain hypotheses are the same as in accepted b0d83d237e1e7fff,
proof section 5. No global sentence of SAV10 or inaccessible Yu result
is used. CAR72 supplies the actual germ/full product; SAV10 identifies
the quantitative exterior-only reflection expression locally.

## 4. All finite actual coefficients have the same deep domain

The original field is axisymmetric by uniqueness and the symmetry of
the complete original problem, as proved in b0d83d237e1e7fff. Apply
CAR72 to its m=0 meridional reduction with zero boundary value. This
gives product holomorphy on every E_c. Its real continuation agrees
with the accepted W_0 on G_(b_*) by exterior agreement and uniqueness.
This use pays a product-holomorphy property; it does not silently infer
such a product from the accepted small Cartesian neighborhood alone.

Suppose the product statement holds for coefficients 0 through n-1.
At the complexified wall theta=-i alpha, beta=-alpha, their normal
derivatives in S1 are holomorphic for |Im theta|<L. Indeed
partial_r=(k/(8e^t))partial_t, with
partial_t=partial_alpha+partial_beta; all derivatives are taken at
t=0 inside the open product. The gauge and its reciprocal are
holomorphic there. The actual f is a finite trigonometric polynomial
in both variables, so all products in S1 are holomorphic on that same
poloidal strip. The sum is finite at each n.

The azimuthal support in S1 is at most jM+(n-j)M=nM. The exterior
Dirichlet Poisson operator for B commutes with rotations about d.
Projecting its unique solution into an azimuthal Fourier mode gives
the corresponding projected trace and no extra modes. Hence u_n has
support |m|<=nM. This projection is used to analyze the full field;
no physical mode or observation has been removed.

Apply CAR72 to each of these finitely many actual Poisson components,
with the analytic trace sqrt(32+8cos(theta))g_(n,m)(theta). It gives the
whole product continuation for each component. This closes the induction.
For every sigma<L, compactness of a closed poloidal period in that strip
makes H_n(sigma) finite, without giving any uniform estimate as n grows.

On overlapping angular rectangles, the product functions agree on the
physical exterior open slice. The complex-linear change from (alpha,beta)
to (t,theta) turns that slice into a real open rectangle in C^2;
successive one-variable identity theorems give equality on the connected
product intersection. Translating theta by 2pi gives the same equality
from exterior periodicity. Thus every physical coefficient is single-valued.
The real shell -L<t<0 joins the complete actual exterior. Since
8exp(-L)=32/7<237/50, it includes all G_(b_*). The overlap near t=0
is an actual matched solution, not a distributional zero extension.
Connectedness of G_(b_*) gives uniqueness from exterior agreement.

There is also a common positive Cartesian complex neighborhood of K_h
for all n. Choose finite smaller toroidal charts whose complex coordinate
images lie strictly in E_c and in a fixed small complex phi strip.
Their inverse coordinate maps and the nonvanishing gauge are fixed by
geometry. Each W_n has finitely many entire phi exponentials and the
same meridional product domains. Shrink the finite Cartesian polydiscs
to a common positive radius. On intersections, equality follows from
the real-open-box identity argument used in b0 proof section 9.
The resulting domain is independent of n; its function norms need not be.

## 5. A nonzero Dirichlet lifting with square-root potential cost

This section applies to one outgoing physical mode with trace
g(theta)exp(im phi), where g is bounded holomorphic on the fixed sigma
strip. Use D_c with |Re alpha|<sigma, retaining angular half-width 1/4.
Let

 h(alpha)=sqrt(32+8cos(-i alpha))g(-i alpha).

This is the exact scalar-gauged Dirichlet datum. It is bounded by
C ||g||_sigma with a geometric C. For x,y in D_c set

 K(x,y)=C_m(x,-y), H(x,y)=(h(x)+h(y))/2,
 (Ttriangle Z)(x,y)=integral_y^x ds integral_y^s dt K(s,t)Z(s,t).

Every integral uses straight complex segments; all points stay on the
segment joining y and x in the convex rectangle. Define

 Q=sum_(r=0)^infinity (-Ttriangle)^r H.                 (5.1)

For any bounded Z, induction on r gives

 |Ttriangle^r Z(x,y)|<=||Z|| M_m^r |x-y|^(2r)/(2r)!.  (5.2)

In the induction, parameterize s=y+u(x-y), t=y+v(x-y),
0<=v<=u<=1. The preceding power is |s-t|^(2r), and
integral_0^1 du integral_0^u (u-v)^(2r)dv
=1/[(2r+1)(2r+2)]. This proves (5.2), including the complex Jacobians.
The locally uniform series is jointly holomorphic, bounded by
C||g||_sigma exp(d_0 sqrt(M_m)). Differentiating the integral identity
Q=H-Ttriangle Q shows Q_xy=KQ; on the diagonal Q(x,x)=h(x) and
Q_x-Q_y=0. Consequently

 A^g(alpha,beta)=Q(alpha,-beta)

solves (2.2), has exactly the required Dirichlet trace, and has zero
t derivative at t=0. No physical conormal is imposed: A^g is solely
an auxiliary analytic lift. Its fixed-order derivatives on any strictly
smaller product have the Cauchy bounds from the same exponential.

Subtract A^g from the actual exterior scalar-gauged solution F.
The remainder F^0 has zero Dirichlet trace and the same reduced PDE.
CAR72 gives a genuine analytic germ across t=0. We will reflect this
remainder, then add A^g back. Reflecting F itself as if its trace were
zero would be false and is not done.

## 6. Both orderings survive on the actual radial reflection path

For the coefficient C_m construct the ordinary and reflected kernels
by the exact integral equations in b0 proof sections 2-3, replacing
C_0 by C_m. All global product existence and uniqueness proofs there
use only a finite coefficient bound; the same series prove them here
with M_m. We spell out the two relevant operators to fix endpoints:

 T_P Z(alpha,beta)=integral_(alpha_P)^alpha ds
                    integral_(beta_P)^beta dv C_m(s,v)Z(s,v),
 R_P=sum(-T_P)^r 1,

 T_(2,P) Z(alpha,beta)=integral_(-alpha)^beta dv
                    integral_(-beta_P)^alpha ds C_m(s,v)Z(s,v),
 V_(2,P)=sum(-T_(2,P))^r h_2, h_2(alpha)=R_P(alpha,-alpha).

For V_1 interchange alpha and beta and use fixed endpoint -alpha_P;
its diagonal datum is h_1(beta)=R_P(-beta,beta). The reflected equations
give the exact characteristic data V_2(-beta_P,beta)=1 and
V_1(alpha,-alpha_P)=1. Their one-ordered-variable global convergence,
joint holomorphy, uniqueness and overlap/deck compatibility are proved
by the identical estimates M_m^r d_0^r |alpha+beta_P|^r/r! and its
beta counterpart. These estimates establish existence, not the sharp
modal bound used below.

The ordinary rectangular bound is stronger:

 |T_P^r 1|<=M_m^r |alpha-alpha_P|^r |beta-beta_P|^r/(r!)^2.

Since 1/(r!)^2 <= 4^r/(2r)!, its sum is <=exp(2d_0 sqrt(M_m)).
The same bound holds for h_1,h_2 on the aligned segments considered next.

For an inward point t=-tau, tau>=0, and its exterior radial path, set

 P=(-tau+i theta,-tau-i theta),
 Z_lambda=(lambda tau+i theta,lambda tau-i theta), 0<=lambda<=1.

In V_2 put alpha_c=-beta_P=tau+i theta, x=alpha_c-alpha,
y=alpha_c+beta. Along the path, x=(1-lambda)tau and
y=(1+lambda)tau. More generally write these differences as nonnegative
real multiples of one common complex direction. After this change,
T_2, up to its sign and the complex Jacobian, integrates over

                    0<=u<=x<=v<=y.                  (6.1)

The new evaluation point is (u,v), which stays in this same triangular
ordering. If x,y denote lengths in the common direction, induction gives

 |T_2^r Z(x,y)|<=||Z|| M_m^r x^r y^r/(r!)^2.          (6.2)

For the inductive step integrate u^r from 0 to x and v^r from x to y.
The two factors are x^(r+1)/(r+1) and
(y^(r+1)-x^(r+1))/(r+1)<=y^(r+1)/(r+1). In particular the moving lower
endpoint does not reset the second variable backwards on this ordered
region. All integration points lie on the segment from -tau+i theta
to tau+i theta, and its negative for beta. The source is fixed during
the iteration. The proof for V_1 exchanges the roles of the two variables.

Thus, along the complete reflection path and the triangular sets used
in its first field derivatives,

 |V_j|<=exp(4d_0 sqrt(M_m)).                            (6.3)

This argument also holds for complex tau and theta close to their
physical values: the real affine parameters in (6.1) remain ordered
on their one common complex line. It does not allow four unrelated
complex source/field points and claims no sharp bound for them.

The field derivative required in SAV10 is also controlled. Directly
differentiating the fixed-endpoint equation gives

 (V_2)_beta=-integral_(alpha_c)^alpha C_m(s,beta)V_2(s,beta)ds,

 (V_2)_alpha=h_2'(alpha)
   -integral_(-alpha)^beta C_m(alpha,v)V_2(alpha,v)dv
   -integral_(alpha_c)^alpha C_m(s,-alpha)V_2(s,-alpha)ds.             (6.4)

The minus sign on the last term comes from the moving lower endpoint.
All these fields are still in the ordered triangles. Ordinary-kernel
differentiation bounds |h_2'| by 2M_m d_0 exp(2d_0 sqrt(M_m)).
Therefore each first field derivative, and the analogous V_1 derivatives,
is bounded by C M_m d_0 exp(4d_0 sqrt(M_m)). In particular this controls
D_theta^Z=i(partial_alpha-partial_beta) with P held fixed.
It is not confused with differentiating source and field together.

Choose T<T_1<sigma and then a positive epsilon depending only on
sigma-T_1 and the angular cover margins. For |tau| on a small complex
neighborhood of [0,T_1] and theta on a small complex neighborhood of a
covered real angular interval, all points just used remain in their
coefficient products. Equations (6.3)-(6.4) are bounds on holomorphic
functions of this pair (tau,theta), uniformly in lambda. Cauchy estimates
therefore bound EVERY fixed derivative in tau and theta by
C_j(1+M_m)exp(4d_0 sqrt(M_m)), with epsilon independent of m.
This avoids an unproved sharp four-variable Cauchy estimate.

## 7. Reflection with the actual exterior data and fixed-order estimates

The zero-first-order specialization of SAV10 Theorem 3.1 is as follows.
For a local solution w_tt+w_(theta theta)+c(t,theta)w=0, real-analytic
real c, with zero trace at t=0 and a matched germ, let R,V_1,V_2 solve
the adjoint Goursat/reflected problems above for C=c/4. Then locally

 w(P)=-w(Q)+(1/(2i)) integral_E^Q
    [(w V_t-V w_t)dtheta-(w V_theta-V w_theta)dt],
 V=V_1-V_2, Q=(-t_P,theta_P), E on t=0.                (7.1)

The c0 factor in Savina's equation (3.3) is one because both first-order
coefficients vanish. The mirror is a nonsingular noncharacteristic
straight analytic arc with Schwarz functions beta=-alpha. Equation
(2.2), CAR72's germ, and the exact constructed kernel data check every
local hypothesis. Apply to real and imaginary parts if necessary.

Use E=(0,theta) and the exterior radial segment to obtain for t<0

 w^-(t,theta)=-w(-t,theta)
 -1/(2i) integral_0^(-t)
 [w(r,theta)D_theta^Z V(P;Z_r)-V(P;Z_r)w_theta(r,theta)]dr.          (7.2)

For w=F^0, this is an exterior-only expression throughout -T_1<t<0.
The scalar kernels have already been constructed throughout the products.
The actual exterior data are smooth and real analytic through the wall,
with CAR72 giving the required local germ. Locally (7.1) identifies
(7.2) with that germ. On the whole strip its expression is real analytic:
parameterize r=-lambda t, use the common compact exterior analytic
neighborhood for this one fixed solution, and use joint kernel holomorphy.
The analytic residual of its PDE vanishes near t=0 and hence everywhere
on each connected strip. Alternatively CAR72's whole solution and
analytic uniqueness identify the two expressions. Adding A^g back
gives the continuation of the actual nonzero-Dirichlet Poisson field.

We now estimate it without assuming a uniform complex exterior
neighborhood as m varies. The complete fixed outgoing Poisson inverse
from native 9c and its fixed-chart elliptic estimates imply, for each j,

 ||E_B[g(theta)e^(im phi)]||_(C^j(exterior compact collar))
       <= C_j (1+|m|)^(r_j) ||g||_sigma.              (7.3)

Indeed choose a finite boundary Sobolev order sufficient for the
desired C^j norm, apply the bounded complete inverse after a trace
lift, and bootstrap on the fixed exterior collar. Derivatives of the
single azimuthal exponential cost powers of |m|; derivatives in theta
are bounded by Cauchy estimates on the fixed sigma strip. Geometry
and inverse constants are independent of the datum and m. This is an
estimate of the entire outgoing field; no evanescent-only surrogate
or truncated radiation condition occurs.

Differentiate (7.2) after r=-lambda t. Exterior w derivatives are bounded
by (7.3) plus the fixed-order product Cauchy bounds for A^g, at cost
exp(d_0 sqrt(M_m)). Kernel derivatives are bounded by section 6,
at cost (1+M_m)exp(4d_0 sqrt(M_m)). Integrals are over [0,1], whose
length is fixed; all factors in each finite Leibniz formula are included.
Thus every fixed t,theta derivative of the result is bounded by

 C_j(1+|m|)^(p_j) exp(8d_0 sqrt(M_m)) ||g||_sigma.     (7.4)

The constant 8 is deliberately generous: the preceding products use
at most 5d_0 in the exponent. Additional fixed powers of M_m are kept
as polynomial factors, not exponentiated. The t,theta atlas, inverse
gauge and Cartesian conversion on the compact shell have fixed finite
derivatives and denominators separated from zero. Differentiating in
phi adds only more powers of |m|. Equation (2.3) turns (7.4) into

 C_j(1+|m|)^(p_j) exp(Lambda |m|)||g||_sigma,
 Lambda=8d_0(7/18)=28d_0/9.                            (7.5)

The constant exp(8d_0 sqrt(49(1+1/1296))) is absorbed in C_j.
This proves the individual-mode assertion and, on summing the at most
2nM+1 modes in the l1 norm H_n, S2. There is no extra number-of-modes
factor required; retaining one would also only be polynomial in n.

## 8. What the summability condition would actually give

Assume only in this section that R_trace<infinity. Choose A>R_trace
and C_A with H_n<=C_A A^n for all n>=1. S2 gives absolute convergence
of sum a^n W_n in every fixed C^j norm on the complete fixed layer
when |a|A exp(Lambda M)<1. After any fixed l parameter derivatives,
the additional factor is at most n^l |a|^(n-l), so the series converges
uniformly on a smaller complex parameter disk. The finitely many terms
n<l or n=0 are handled separately. The domain and parameter disk do
not shrink when j or l is fixed later.

Outside B, the bounded fixed Poisson solver and the geometric bound
on H_n give convergence on every exterior compact set and on the
complete exterior-sphere trace. The full outgoing sphere representation
then supplies the exterior tail, including every far-field direction.
The layer and exterior series match term by term near partial B and
define one function on all G_(b_*), solving Helmholtz by C^2 convergence.

On an open exterior set beyond the deformation support, section 1
identifies the u_n with the Taylor coefficients of the actual solution
for |a|<a_ext. Thus the summed W_a equals actual U_(B_a) there.
For real |a|<a_geom the entire actual G_(B_a) is a connected subset of
G_(b_*). Analytic uniqueness propagates equality throughout that whole
actual exterior, not just an observation annulus or collar. Consequently
the outgoing scattered field and full FF4 are those of B_a. No affine
transport of W_0 has been substituted for U_(B_a).

The compact shell K_h contains a positive open neighborhood of the
whole housing, with a further fixed domain margin from b_*. The same
series gives every fixed mixed spatial/parameter bound there. Interior
constant-coefficient Helmholtz estimates on that larger real shell,
or its harmonic lift as in native 9c, give factorial spatial bounds
from the uniform C^0 bound. A finite cover then gives a common positive
Cartesian complex neighborhood as well. Parameter holomorphy there
follows by the compatible Cauchy coefficients and the uniform bounds.
This proves precisely the conditional assertion S4-S5.

This argument needs a geometric trace-growth bound, not bounds uniform
over all spatial derivative orders. It also needs no differentiated
physical thin-channel transfer theorem. It asserts no recurrence of H.

## 9. Two direct attempts at the remaining estimate, and their limits

The first attempt was to insert |m|<=nM into the prior global reflected
majorant exp(C M_m). It yields exp(C M^2 n^2), which cannot justify any
positive a radius. Sections 5-7 repair that particular obstruction:
the continuation operator is used once per coefficient and costs only
exp(Lambda nM). Failure of the old majorant is not a singularity claim.

The second attempt was to estimate S1 repeatedly by absolute Cauchy
bounds. Its exact remaining analytic-scale difficulty is visible as
follows. For 0<sigma_0<sigma_1<L, let A_l(sigma_1) be the sum of sup
norms of the scalar-gauged product extensions of W_l on a fixed finite
chart cover with |Re alpha|,|Re beta|<=sigma_1 and
|Im alpha-theta_c|,|Im beta+theta_c|<=3/16. Use the 32 centers
theta_c=c pi/16; every real angle lies within pi/32 of one center.
Define F(sigma_0)=sum_m||f_m||_(sigma_0).
The geometric margins permit a physical complex r disk of radius
(sigma_1-sigma_0)/(2k) around r=8/k, uniformly for theta in the
sigma_0 strip and in the smaller charts. The logarithm t=log(kr/8)
stays in the larger product. Product Cauchy estimates and the inverse
gauge therefore give

 H_n(sigma_0)
 <= C sum_(j=1)^n [2k F(sigma_0)/(sigma_1-sigma_0)]^j
                         A_(n-j)(sigma_1).            (9.1)

The j! in S1 is canceled by the derivative bound. Harmless fixed
chart/gauge constants may enlarge the displayed 2k to Ck; none depends
on n. We do not claim a sharper numerical prefactor. Inequality (9.1)
is an actual bound, but it asks for earlier coefficients on a LARGER
complex product. Neither S2's real-layer norm nor the actual exterior
H^1 Neumann inverse supplies these A_l uniformly. Spending a new strip
margin at every recursion level does not give the fixed sigma>T bound
S3. Even a finite bound at every level is not the geometric-in-n estimate.

The missing estimate can be written without any new geometric hypothesis:

 for THIS fixed actual f, prove H_n((T+L)/2)<=C A^n
 for all n, with C,A finite and independent of n.      (9.2)

Equivalently prove finiteness of S3, or replace it by another justified
nonlinear continuation mechanism. A promising stronger analytic-scale
DtN or parameter-dependent Cauchy argument would have to control the
whole normalized recurrence, including cancellations and the nonzero
shape data, with one retained poloidal strip. The exterior complex inverse
alone is insufficient because its norm is taken in the real physical
domain. CAR72 is scalar and does not make the nonlinear, infinitely
coupled azimuthal family parameter-holomorphic on this deep domain.
N56's common shallow collar gives a different width and cannot substitute.

No estimate proving (9.2) or refuting it for the actual f was obtained
in this bounded round. The requested full family remains unproved.

## 10. Countertest: finite jets plus a common shallow collar do not sum

This is a logical countertest, not a sound-soft torus counterexample.
Work on the flat periodic cylinder with coordinates t,theta and equation
(partial_t^2+partial_theta^2+1)v=0. Fix 0<delta<T and, for n>=2, let

 lambda_n=sqrt(n^4-1),
 v_n(t,theta)=exp[-lambda_n(t+delta)]cos(n^2 theta),
 v(a,t,theta)=sum_(n=2)^infinity a^n v_n(t,theta).      (10.1)

Every v_n is an entire solution in the two complex spatial variables.
For |a|<1 the series is holomorphic in a and real analytic jointly
in space on t>-delta: on a compact subset choose a positive margin
mu<t+delta and restrict |Im theta|<mu/4. Since lambda_n/n^2->1,
all derivatives are dominated by a polynomial in n times exp(-c n^2).
This includes one complete shallow collar around t=0 and every fixed
parameter/spatial order there. Add a third passive variable phi if
desired; the azimuthal support is exactly m=0 at every Taylor order.

At t=-T, theta=0, the n-th Taylor term has magnitude
|a|^n exp[(T-delta)lambda_n], which does not tend to zero for any a!=0.
Thus coefficientwise entire spatial continuation and a common shallow
parameter collar do not imply convergence of the deep Taylor series.
The trace at t=0 has strip norm of size
exp[(sigma-delta)n^2+o(n^2)] when sigma>delta, displaying exactly the
uncontrolled poloidal-strip growth missing from (9.2).

There is even no real-analytic spatial continuation through
(t,theta)=(-delta,0) for any fixed 0<a<1. All one-sided derivatives
there exist, since sum a^n lambda_n^j converges for every fixed j.
Writing c=-log a, choose n=j (j>=2). Then

 |partial_t^j v(a,-delta,0)|/j!
 >= a^j lambda_j^j/j!
 >= (a j/2)^j,

using lambda_j>=j^2/2 and j!<=j^j. Its j-th root tends to infinity.
All terms of each derivative have the same sign at theta=0, so there
is no cancellation in this lower bound. A real-analytic germ would
have derivative quotients bounded geometrically, a contradiction.

This example lacks the actual moving sound-soft boundary and the
special trace recurrence S1. It therefore refutes only an overly broad
inference from coefficientwise continuation and shallow holomorphy.
It proves neither divergence nor an interior singularity for U_(B_a).
The original requested nonlinear assertion remains open here.
