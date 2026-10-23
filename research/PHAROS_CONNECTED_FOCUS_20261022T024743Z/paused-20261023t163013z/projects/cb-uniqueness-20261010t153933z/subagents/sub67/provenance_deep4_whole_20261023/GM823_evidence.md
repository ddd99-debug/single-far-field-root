# closuredeep R4 complete partial-continuation packet

AUTHOR_UNVERIFIED. No fact_submit authorized or performed. Every finite actual Taylor coefficient and a sharp modal estimate are claimed; the common nonlinear family is conditional on the explicitly unproved trace-growth estimate.

<!-- BEGIN S.md -->
# Actual finite shape jets at depth, with a sharp modal summability criterion

execution_backend: PHAROS. Worker closuredeep, bounded continuation R4.
Status: AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.
This is a partial answer to TASK.md, not a common moving-field theorem.
All new steps below and in P.md belong to one author proposition.

## Fixed actual objects

Fix k>0 and a unit vector d before geometry, and choose an orthonormal
frame with e3=d. The incident field is p(x)=exp(ik x3), with coefficient
one. Write

 C_b={x:(sqrt(x1^2+x2^2)-32/k)^2+x3^2<b^2},
 B=C_(8/k),  G_b=R^3\closure(C_b),  b_*=237/(50k),
 b_h=19/(4k),  r_h=1/(400k).

The actual sound-soft total field is U_B=p+s_B. The normal points from
material into fluid, q_B=partial_nu U_B, and FF4 means
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2).
Native b0d83d237e1e7fff gives its actual continuation W_0 on G_(b_*).

Fix the ACTUAL real finite trigonometric polynomial f selected in
ac6edaca56e3ddfa, S5/proof section 4, without replacing or reselecting it.
Use the complete reference parametrization

 Y(r,theta,phi)=((32/k+r cos(theta))cos(phi),
                (32/k+r cos(theta))sin(phi),r sin(theta)).

For sufficiently small real a let B_a be the actual complete normal
graph with boundary Y(8/k+a f(theta,phi),theta,phi). Its complete exterior
G_(B_a)=R^3\closure(B_a) and its field U_(B_a) use the same original p.
All statements concern this
actual graph family. Let M be the largest absolute azimuthal index m
with a nonzero coefficient in f=sum f_m(theta)exp(im phi). It is finite
and at least one, since this actual nonzero f is odd under phi->phi+pi.
The poloidal Fourier coefficients of f are also finite.

Define normalized Eulerian shape coefficients on the original exterior by

 u_n(x)=(1/n!)partial_a^n U_(B_a)(x)|_(a=0), n>=0.

For each fixed exterior point the derivative is taken where that point
remains exterior for sufficiently small a; u_0=U_B. Coefficients n>=1
are outgoing. Put g_n=u_n|_(partial B), and g_0=0. Smooth traces and all
finite derivatives are meant; their construction is part of P.

Set

 L=log(7/4), T=log(400/237), sigma=(T+L)/2,
 d_0=2 sqrt(L^2+1/16),
 M_m=49[1+(1+4m^2)/1296], Lambda=28 d_0/9.

For a 2pi-periodic function h(theta) holomorphic on |Im theta|<L,
write ||h||_sigma=sup_(|Im theta|<=sigma, Re theta mod 2pi)|h(theta)|.
Decompose g_n=sum_(|m|<=nM) g_(n,m)(theta)exp(im phi), and define

 H_n(sigma)=sum_(|m|<=nM)||g_(n,m)||_sigma, n>=1.       (D1)

Finally K_h is the complete closed shell with dimensionless minor radius
between 1899/400 and 3201/400. It contains every point at distance <=r_h
from the complete housing boundary partial C_(b_h).

## Author proposition: coefficientwise continuation and its exact limit

1. Every finite normalized coefficient u_n exists and has exactly the
   actual boundary recurrence

 g_n(theta,phi)=-sum_(j=1)^n f(theta,phi)^j/j!
                 [partial_r^j u_(n-j)(Y(r,theta,phi))]_(r=8/k).  (S1)

   Here partial_r is the physical radial derivative along the fixed
   reference normal. In particular g_1=-f q_B, and
   g_2=-f partial_nu u_1-(f^2/2)partial_nu^2 U_B.
   The full nonzero boundary data are retained.

2. For every n, u_n has only azimuthal modes |m|<=nM. It has a unique
   single-valued real-analytic continuation W_n to all G_(b_*), equal
   to that actual coefficient on the entire original exterior.
   For every m the scalar-gauged meridional function has a holomorphic
   extension on every product

 D_c x (-D_c), D_c={alpha:|Re alpha|<L,
                              |Im alpha-theta_c|<1/4}.

   These extensions agree on overlaps and under the simultaneous
   poloidal deck translation. In particular each g_(n,m) is holomorphic
   on the SAME full strip |Im theta|<L; every H_n(sigma) is finite.
   The compact housing shell has one positive Cartesian complex
   neighborhood on which each finite W_n is holomorphic. The domain
   can be chosen independently of n, but no uniform-in-n norm is asserted.

3. There are constants C_j<infinity and nonnegative integers p_j, depending
   on k, the fixed torus and the displayed strict strip margins, but not
   on n or m, such that, for n>=1,

 ||W_n||_(C^j(K_h))
       <= C_j (1+nM)^(p_j) exp(Lambda nM) H_n(sigma).  (S2)

   The same assertion holds on the larger fixed real shell from minor
   radius b_* through a small exterior neighborhood of partial B.
   An individual outgoing mode with Dirichlet trace
   g_m(theta)exp(im phi), analytic on the sigma strip, obeys the bound
   C_j(1+|m|)^(p_j)exp(Lambda|m|)||g_m||_sigma.
   This estimates the genuine exterior Poisson solution and its deep
   continuation. It is not an estimate for a freely selected physical load.

   The mechanism is sharper than the earlier reflected-kernel global
   product bound. Along the actual radial reflection path, after a
   collinear change of variables, every nested integral has
   0<=u<=x<=v<=y. Both variables are ordered. The n-th iterate is
   bounded by M_m^n x^n y^n/(n!)^2. The resulting kernel bound is
   exponential in sqrt(M_m), hence in |m|. This statement is made on
   the aligned path and its jointly parametrized neighborhood, not as
   a new sharp bound on four arbitrarily independent complex variables.

4. Define the still-unknown actual trace growth

 R_trace=limsup_(n->infinity) H_n(sigma)^(1/n).          (S3)

   If R_trace<infinity, then there is a common a_*>0 for which

 W_a=sum_(n=0)^infinity a^n W_n                         (S4)

   converges on the whole fixed deep layer and on exterior compact sets,
   defines one Helmholtz continuation on all G_(b_*), equals U_(B_a)
   on its ENTIRE actual original exterior, and has uniformly finite
   every fixed mixed spatial/parameter derivative on a complete fixed
   neighborhood of partial C_(b_h), for |a|<=a_*.

   More explicitly, choose A>R_trace, then H_n<=C_A A^n after increasing
   C_A. One may take any positive

 a_* < min(a_geom, a_ext, exp(-Lambda M)/A)/2,          (S5)

   where a_geom is a graph-diffeomorphism and C_(b_*) containment radius,
   and a_ext is a complex-parameter inverse radius of the actual fixed
   outgoing problem, both constructed in P. For each fixed j and l,
   the remaining bound is a finite geometric-series moment
   sum n^(p_j+l) (a_* A exp(Lambda M))^n, with the finite low terms
   treated separately. The two radii in (S5) are independent of n.

## What this does and does not settle

The unconditioned conclusion is continuation of EVERY FINITE ACTUAL
SHAPE JET, with a sharp one-time modal continuation bound and a nonzero
Dirichlet lifting. It includes a genuine first-variation continuation
-E_B(f q_B), on the full deep domain. It is stronger than a shallow
collar statement but is not the requested common nonlinear family.
In particular H_1(sigma)<=Q_sigma F_sigma, where
Q_sigma=||q_B||_sigma and F_sigma=sum_m||f_m||_sigma are finite
constants of the actual fixed field and actual fixed polynomial.

R_trace<infinity on the fixed sigma>T strip has NOT been proved for
the actual f. Neither finiteness of each H_n, a common shallow CDN
collar, nor the modal support |m|<=nM supplies it. Section 10 of P gives
an exact Helmholtz countertest to that invalid general implication.
No singularity of the actual U_(B_a), no divergence of its actual
Taylor series, and no no-continuation theorem is claimed.

This result supplies no physical source renewal, phase/Gram/passive law,
route or cavity accessibility, price, repeated H, or exact CB pair.
The original fixed k,d, coefficient-one plane and complete FF4 remain
unchanged. It does not address R47's fixed-B continuation through K0/G_D.

Accepted predecessors: b0d83d237e1e7fff (fixed actual W_0 and geometry),
ac6edaca56e3ddfa (the actual f and graph family),
9c6765dbbdd8695f (the complete fixed inverse and physical shape calculus).
Essential external inputs, stated and checked in P: CAR72, Carleton's
scalar Lemma 2.2; SAV10, Savina's LOCAL Theorem 3.1. Their sources remain
literature, not new accepted facts. No N56 or helper advice is a predecessor.

<!-- END S.md -->

<!-- BEGIN P.md -->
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

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R4 result and disposition

execution_backend: PHAROS. AUTHOR_UNVERIFIED; no native submission.

The requested common deep W_a family has NOT been established. The
bounded round instead produces one substantial partial candidate:
EVERY finite actual normalized Eulerian shape coefficient for the
actual ac6edaca56e3ddfa profile continues single-valuedly to all
G_C_(237/(50k)), and the one-time modal continuation cost is exponential
in |m|, rather than m^2. This includes the actual first variation
-E_B(f q_B), with its nonzero trace fully handled.

The complete statement is S.md and the complete proof is P.md. The
proof uses three accepted native inputs at their stated scopes and
two precisely identified primary reflection results. All new steps
remain internal to this one author object. No helper or N56 author
argument is adopted as a predecessor.

The key new estimate is specific to the path actually evaluated.
With source P=(-tau+i theta,-tau-i theta), field
Z_lambda=(lambda tau+i theta,lambda tau-i theta), and fixed reflected
endpoint alpha_c=-beta_P, the nested reflected operator becomes a
triangular integration over 0<=u<=x<=v<=y. Both variables are ordered.
Its r-th iterate is bounded by M_m^r x^r y^r/(r!)^2, so its sum costs
exp(C sqrt(M_m)) with M_m=49[1+(1+4m^2)/1296]. First field derivatives
are obtained from the integral equations; only then are derivatives
of the aligned two-parameter expression estimated. No unjustified
sharp bound for four independent complex variables is claimed.

A separate triangular Cauchy lift retains the true nonzero Dirichlet
data. Subtracting it permits homogeneous reflection, and adding it
back recovers the actual Poisson coefficient. Carleton's full scalar
product continuation supports induction over every finite shape order;
the original scalar gauge and the -m^2/rho^2 term are both present.

The exact remaining estimate is

 H_n(sigma)=sum_(|m|<=nM) sup_(|Im theta|<=sigma)
                         |g_(n,m)(theta)| <= C A^n,
 sigma=(log(400/237)+log(7/4))/2,
 g_n=-sum_(j=1)^n f^j/j! partial_r^j u_(n-j)|_(r=8/k).

Here g_n and u_n are the actual coefficients, not arbitrary analytic
data. Finiteness of each H_n is proved in the candidate; a geometric
bound uniform in n is not. If it holds, the candidate supplies a
positive parameter radius below exp(-Lambda M)/A, Lambda=28d_0/9,
d_0=2sqrt(log(7/4)^2+1/16), intersected with the actual inverse and
graph radii. This yields the full desired common domain and every
fixed mixed derivative on one complete housing neighborhood.

The direct absolute-Cauchy recurrence still spends poloidal strip
width and does not prove that bound. The fixed real-domain exterior
inverse controls a different norm. The old exp(Cm^2) majorant is no
longer the identified obstacle for the actual reflection path, but
the nonlinear trace-growth problem remains.

P section 10 supplies an explicit constant-coefficient Helmholtz
countertest: common shallow joint holomorphy and coefficientwise
entire continuation, even with m=0, need not yield a common deep
family. It is NOT a counterexample to the actual torus family or its
sound-soft shape recurrence. Failure of a sufficient majorant is not
treated as a physical singularity or impossibility.

Route worth continuing: YES, narrowly at the normalized nonlinear
trace recurrence on a retained complex poloidal strip. A further
homogeneous reflection estimate or another shallow collar would not
pay this missing arrow. Recommend whole independent review of this
partial object and then a dedicated analytic-scale DtN/parameter
continuation argument, if main chooses to continue. No worker launch,
gate, or automatic successor is requested or performed here.

The housing remains b=19/(4k), with the fixed complete neighborhood
radius 1/(400k); no depth tends to zero with a. There is no new
physical source/routing/price, cavity-accessibility, renewal, H, or
exact original CB pair conclusion. R1/R2/R3 and accepted b0d remain
unchanged. The whole internal GM packet and natural report carry the
publication/readback receipts separately.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_DOMAIN_LEDGER.md -->
# Parameter and domain ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Fixed before | Definition, dependence and role |
|---|---|---|
| k,d,p | geometry | Original fixed k>0, unit d, coefficient-one plane exp(ik d dot x). |
| B | a,n | Original torus, major radius 32/k, minor radius 8/k. |
| f | this round | EXACT once-selected real finite Fourier profile from accepted ac6. No reselection. |
| M | a,n | Largest azimuthal Fourier index of f; finite, >=1. |
| L,T | every derivative order | L=log(7/4), T=log(400/237), T<L. |
| sigma | a,n,j | (T+L)/2. This is a fixed substantial complex poloidal strip. |
| b_* | a,n,j | 237/(50k). Every finite coefficient continues to all G_C_b*. |
| b_h,r_h | a,n,j | 19/(4k), 1/(400k). Complete housing neighborhood, not nodewise continuation. |
| K_h | a,n,j | Dimensionless minor radius in [1899/400,3201/400]; strictly inside the continued domain. |
| D_c,E_c | n,m | Lifted rectangles |Re alpha|<L, |Im alpha-theta_c|<1/4 and D_c x (-D_c). |
| M_m | mode m | 49[1+(1+4m^2)/1296], bounds the exact scalar-gauged mode potential. |
| d_0 | mode m | 2sqrt(L^2+1/16), fixed rectangle diameter. |
| Lambda | n,m | 8d_0(7/18)=28d_0/9; deliberately nonoptimal sharp-type exponent. |
| C_j,p_j | order j | Finite full fixed-Poisson/atlas/Cauchy constants and polynomial mode powers. No uniformity in j needed. |
| u_n,g_n | actual family | Normalized Eulerian derivatives and their actual complete-wall traces. g_n satisfies S1. |
| H_n(sigma) | coefficient n | Sum of whole fixed-strip sup norms of the true azimuthal trace coefficients. Finite for each n. |
| R_trace | all n | limsup H_n(sigma)^(1/n); finiteness is OPEN for actual f. |
| a_geom | n,j | Fixed ambient graph radius, inverse bound and C_b* containment, from f and reference geometry. |
| a_ext | n,j | Fixed small complex disk for the actual complete outgoing weak inverse, preserving the original load. |
| a_* | only conditionally | Any positive value below half min(a_geom,a_ext,exp(-Lambda M)/A), if H_n<=C_A A^n is proved. |

No parameter n here is a quadrature design index or a thin-channel
scale: n is Taylor order only. No physical h or design is selected,
changed, retuned, or sent to zero. No source or routing cost is inferred.

The conditional mixed-derivative majorant is a fixed geometric-series
moment, sum n^(p_j+l) q^n with q=a_*Aexp(Lambda M)<1. It is NOT an
unconditional bound on the actual nonlinear family. A smaller a pays
the finite azimuthal bandwidth M only AFTER R_trace is finite.

Product-domain scope: the finite-jet Carleton construction is global
on E_c; the SHARP exponential-in-|m| estimate is restricted to the
aligned reflection path, its ordered triangles, first field derivatives,
and a common complex neighborhood in the two aligned parameters.
The prior exp(Cm^2) arbitrary-product majorant is not falsely promoted.

Source dependence: g_1=-f q_B is the actual shape datum. Auxiliary
Dirichlet lifts are analytical devices, removed and restored exactly.
No auxiliary conormal, new incident field, affine field transport or
free physical source is substituted for the original solve.

<!-- END PARAMETER_DOMAIN_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author self-audit and precise open obligation

execution_backend: PHAROS. This is an author audit, not independent
verification or a fact-graph correctness verdict.

The complete S and P were re-read and the main transitions rederived.
The following checks govern the current partial statement.

1. The graph is the literal r=8/k+a f graph for the actual accepted f.
   Its normalized Eulerian coefficients have the j! trace recurrence;
   material derivatives are not substituted. The first datum is -f q_B.
2. The meridional potential is 1+(1/4-m^2)/rho^2. Both the gauge and
   m^2 terms survive the logarithmic transform. The complex coefficient
   denominator stays separated on the whole doubled product.
3. Carleton's scalar theorem, not its higher-order system result, is used.
   Fundamental domain means full product holomorphy. The source's
   adjacency, rectifiable Jordan geometry, disjoint sides, regular/C1
   solution, nonzero first-order boundary coefficients and data
   holomorphy are all checked. Complex solutions are split into real
   components to avoid a conjugation shortcut.
4. The full-product conclusion is used to continue each actual trace
   in the poloidal variable. It is not inferred from the weaker small
   Cartesian tube in b0. The scalar external theorem is not presented
   as a parameter-dependent theorem for the deformed three-dimensional
   body.
5. The nonzero Dirichlet lift obeys Q_xy=KQ and hence A_ab+C_m A=0.
   Its triangle has a (2r)! denominator. Its assigned zero normal
   derivative is auxiliary and never asserted to equal the physical one.
6. For the reflected kernel the common-line substitution is essential.
   The invariant order 0<=u<=x<=v<=y gives BOTH r! factors; for four
   arbitrary complex variables only the older one-order bound is used
   to prove existence. No impossible global sharp claim is hidden.
7. The first-field-derivative formula keeps the lower-endpoint term
   with its correct minus sign. D_theta^Z holds the source fixed.
   Higher aligned derivatives come from a genuine holomorphic pair
   (tau,theta), with an m-independent margin. This is different from
   an unsupported Cauchy bound in four independent variables.
8. Exterior C^j norms come from the full fixed outgoing inverse and
   Sobolev estimates, with polynomial m dependence. Multiplying by
   the reflection factors gives the declared exp(Lambda|m|), with a
   deliberately larger constant than the derivation requires.
9. Every coefficient retains the entire original exterior and the
   unchanged incident derivative/radiation convention. Chart overlap,
   poloidal deck translation, azimuthal periodicity, gauge reversal and
   original-axis treatment are explicit. The fixed complete housing
   neighborhood is independent of n and a.
10. The nonlinear construction is expressly CONDITIONAL on finite
    R_trace. Equality of a hypothetical sum to the actual U_(B_a) is
    checked on an exterior open set using the actual inverse, then on
    the whole connected actual exterior. It is not assumed from a
    transported old field or from a boundary formal series alone.
11. The direct absolute-Cauchy estimate spends strip width. No bound
    of the needed H_n(sigma) by C A^n was obtained. Finite H_n for all n
    is not substituted. The flat Helmholtz example directly tests the
    false general inference, while expressly lacking the physical
    sound-soft graph hypotheses.

The remaining obligation is mathematical, not an approval or resource
block: prove geometric growth of the ACTUAL normalized trace sequence
on one strip wider than T, or replace this series construction by a
different complete nonlinear continuation argument. No failure of the
actual family is established. No native gate is permitted in this round.

Small author correction made before publication: the auxiliary product
norm in P9 now fixes angular half-width 3/16 and the 32-center cover,
so the normal complex disk retains an explicit angular margin. S also
records H_1<=||q_B||_sigma sum||f_m||_sigma. There was no prior R4
publication to supersede, and frozen R1/R2/R3 were not altered.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READ_LEDGER.md -->
# R4 source, reading and scope ledger

execution_backend: PHAROS. Source retrieval is not correctness promotion.
All new mathematical conclusions in this packet remain AUTHOR_UNVERIFIED.

## Steering and preserved work

TASK.md, the whole PARALLEL12_COMMON contract, current OPERATOR opening,
current GUIDANCE opening and its Do not cite/superseded section were
read. The complete PROBLEM and pinned PHAROS_LONG_TERM_TASK were read;
truncated combined displays were restored in separate ranges. The
current assignment expressly reserves the sole next gate to stage11r2a
R32, permits no fact_submit here, and requires one bounded return.
No approval request or gate attempt was made.

Own local notes/events were recalled. Frozen R1/R2/R3 were preserved;
their three checksum manifests were checked successfully: 9, 17 and
45 entries respectively, including the R3 natural report and receipts.
The current accepted b0d result is not downgraded by historical AUTHOR
headers embedded in its native statement/proof.

## Accepted native carrying inputs, freshly retrieved with proof

| Fact | Actual substantive reading in this round | Exact use |
|---|---|---|
| b0d83d237e1e7fff | Entire returned statement and proof, local input lines 1-624. | Actual W0, fixed geometry/housing, scalar gauge, old kernel technique and local Savina normalization. Its theorem is NOT silently applied to moving B or all m. |
| ac6edaca56e3ddfa | Returned statement through the profile/normal graph/inverse/first-use definitions; exact proof section 4, input lines 571-627. Other source material was retrieved and searched, not freshly audited in full. | The ACTUAL once-selected nonzero real finite Fourier f, odd azimuthal symmetry, actual complete a f graph. No abstract substitute profile. |
| 9c6765dbbdd8695f | Returned statement/source context and reproduced N22 proof sections 0-1, input lines 299-463, including full outgoing weak inverse, trace lifts, elliptic estimates, actual load, pullback and Eulerian derivative. | Complete fixed exterior solver and physical shape calculus. Parameter holomorphy and finite higher derivative induction used here are derived in P1 from those formulas. No native deep parameter theorem is asserted. |

The exact returned objects are saved as inputs/native_<id>.json;
readable copies are inputs/<id>.md. SOURCE_BINDINGS.json records their
statement/proof/predecessor binding and source hashes. Fact searches
preceded the subgoal work and found no accepted moving deep-family
theorem at the needed scope. Relevant searches also returned the old
fixed-domain sources; those were not relabeled as new results.
The readable copies have one additional terminal LF beyond their
declared header/body framing; every native statement/proof character
and predecessor array otherwise binds exactly. The first strict
documentary check exposed this framing-only difference, which is
recorded explicitly rather than hidden by unrestricted trimming.

## Primary literature actually used

CAR72: Oleg Carleton, June 1972 dissertation, NASA-CR-135667,
NTRS 19730023750, [official primary record](https://ntrs.nasa.gov/citations/19730023750)
and [primary PDF](https://ntrs.nasa.gov/api/citations/19730023750/downloads/19730023750.pdf).
Existing project files:

 ../../literature/papers/NASA_19730023750_Reflection.pdf
 ../../literature/papers/NASA_19730023750_Reflection.txt

Fresh reading covered front matter and the relevant Chapter I through
the geometric definitions/conventions (extraction lines 1-1840), and
the complete scalar Lemma 2.2/proof/Dirichlet remark (2620-3172).
Overlapping reads restored the initially truncated Theorem 1.1 passage.
Printed pages 52 and 60 were additionally rendered from the exact local
PDF and visually inspected; the browser screenshot attempt returned
cache misses and was not counted as reading. The renderings are retained
in inputs/carleton_p52.png and carleton_p60.png. No PDF re-extraction
was performed. The theorem, definitions, product geometry and real/complex
solution issue are expanded in P3, before its applications.

The full scalar proof's use of Theorem 1.2 and Volterra equations
(2.25)-(2.27) was followed. The prior book input attributed to Vekua
was NOT independently obtained/read; this limitation is disclosed in
P3 and EXTERNAL_REFS. The higher-order system theorem and its distinct
characteristics are not used. NASA's primary record confirms June 1972.
No claim of a later edition, journal identity or an exhaustive absence
of corrigenda is made.

SAV10: Tatiana Savina, arXiv:1009.1262v1, 7 September 2010,
[primary version record](https://arxiv.org/abs/1009.1262).
The previously fully read exact v1 remains the input; fresh reading
here covered Theorem 3.1 and data (text lines 370-475), and all of the
accepted b0 proof's normalization/application. The earlier R2 ledger
records the full text/proof read through line 1058. That prior reading
is not falsely claimed repeated this round. The latest arXiv record
still shows v1. The new proof uses ONLY the local formula; the global
sentence after (4.38) and Yu are excluded.

The existing PDF/text hashes for CAR72 and SAV10 are freshly bound in
SOURCE_BINDINGS.json. The exact theorem metadata is EXTERNAL_REFS.json.
No external theorem has been submitted as a new fact.

## Method reports and author context, not predecessors

The following public reports were read, including their applicable
source/scope caveats. No other worker's private memory was accessed.

- sub65/GLOBAL_REFLECTION_PRIMARY_AUDIT.md and
  sub65/CARLETON_SCALAR_DEPENDENCY_ADVICE.md: complete; the latter was
  redisplayed separately to avoid a combined-output truncation.
- sub66/LATE_DOMAIN_METHOD_SYNTHESIS.md: complete public synthesis;
  its distinction between a shallow collar and all G_D was retained.
- sub67/PARAMETER_COLLAR_METHOD_ADVICE.md: substantive method and
  ledger read in restored ranges; it separates finite-J radius loss
  from one complex-parameter collar. Its papers are not imported here.
- activation/N56_P1_PARAMETER_APPLICATION_ADVICE.md: complete.
- Public N56 P.md, P1 lines 1-162, and complete
  activation/N56_CORRELATED_SOURCE_FINAL_WHOLE_ADVICE.md, with middle
  and final ranges restored separately. Only P1, not the whole N56
  proof, was freshly read. The complete reviewer report does not
  transfer that reviewer's primary or proof-reading credit.

CDN and Dolz-Henriquez are context in these reports, not essential
external inputs of R4. No shallow continuation width is used as a
certificate for the deep sigma/T domain.

## Retrieval record and exclusions

The query-memory workflow recalled whole GM entries 2f4cf93775acaf29
and 549c6d2f770ea983; searches located own R1/R2/R3 and the current
N56/R46/R47 limits. Search summaries were not treated as proofs.
R47 was seen only as a summary and its fixed-B/cavity thread was not
duplicated. No report gives correctness authority to this new packet.

The search-math-results workflow made narrow Matlas queries for
analytic boundary-perturbation continuation, nonzero Dirichlet
reflection, full-product complexification, and the exact Carleton
title/mechanism. Returned results were either local theorems, other
settings, or unrelated; none supplied the requested deep nonlinear
parameter estimate. The primary fallback was the exact NASA source
already identified by the method reports. A limited web search for
Rayleigh/analytic perturbation machinery and narrow correction terms
yielded no additional relied-on theorem. Numerical identifier noise
in one Savina correction search was discarded. No absence-of-literature
or impossibility inference is made.

The direct-proving workflow tried the complete coefficient-summation
route and then the analytic Cauchy recurrence. The construct-counterexamples
workflow tested the generic leap from finite jets/shallow holomorphy to
one deep family. Its exact flat Helmholtz construction is internal to
P10. No computation was needed; no mathematical script was run.

Only own round4 files, local logs and the contract's worker report were
written, plus internal GM findings. The fact graph, frozen files,
Goal, models/accounts, protected/2D work and other workers' private
memory were not changed. Documentary rendering/hashing is administrative,
not a pharos mathematical computation. No new actor or outward action.

<!-- END SOURCE_READ_LEDGER.md -->

<!-- BEGIN EXTERNAL_REFS.json -->
[
  {
    "key": "CAR72",
    "authors": ["Oleg Carleton"],
    "title": "Reflecting Solutions of High Order Elliptic Differential Equations in Two Independent Variables Across Analytic Arcs",
    "year": 1972,
    "paper_id": "NASA-CR-135667 / NTRS 19730023750",
    "theorem_id": "Lemma 2.2, printed pp.51-60",
    "arxiv": null,
    "url": "https://ntrs.nasa.gov/api/citations/19730023750/downloads/19730023750.pdf",
    "cited_for": "Scalar whole reflected-domain and full doubled-product continuation, applied to actual finite azimuthal shape coefficients with analytic nonzero Dirichlet trace through the tangential first-order condition.",
    "scope": "P3 gives the complete specialization and checks Definitions 0.1, 1.1, 2.2, p.33 convention and all solution/data hypotheses.",
    "grounding": "Matlas exact-title/mechanism query returned unrelated hits; exact NASA primary PDF and official record used as fallback. Vekua dependency is disclosed, not independently read."
  },
  {
    "key": "SAV10",
    "authors": ["Tatiana Savina"],
    "title": "On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)",
    "year": 2010,
    "paper_id": "arXiv:1009.1262v1",
    "arxiv": "1009.1262",
    "version": "v1, 7 September 2010",
    "theorem_id": "Theorem 3.1, equations (3.2)-(3.3)",
    "url": "https://arxiv.org/abs/1009.1262",
    "cited_for": "Only the local zero-first-order reflection formula, after an exact nonzero-Dirichlet lift is subtracted; global quantitative bounds are proved internally.",
    "scope": "P7 restates the full specialization; the gauge and nonconstant mode potential satisfy the local hypotheses.",
    "grounding": "Existing exact primary v1 and R2 full reading retained; current arXiv version record reread. No global Yu or Savina continuation sentence used."
  }
]

<!-- END EXTERNAL_REFS.json -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "worker": "closuredeep",
  "round": 4,
  "status": "AUTHOR_UNVERIFIED_PARTIAL_WITH_EXACT_NONLINEAR_OBSTRUCTION",
  "fact_submit_calls": 0,
  "new_fact_id": null,
  "requested_common_moving_family_proved": false,
  "candidate_unconditional_scope": [
    "Every finite actual normalized Eulerian shape coefficient has a single-valued deep continuation on all G_C_(237/(50k)).",
    "Actual first variation -E_B(f q_B) included, with nonzero Dirichlet data.",
    "Aligned-path reflected kernels and nonzero-data continuation cost exp(C|m|), with fixed-order bounds.",
    "Actual boundary recurrence and precise geometric-in-Taylor-order sufficient condition."
  ],
  "first_unproved_arrow": "H_n(sigma) finite for each n -> limsup_n H_n(sigma)^(1/n) finite at sigma=(T+L)/2>T, for the actual fixed f.",
  "negative_result_scope": "Flat Helmholtz countertest refutes only a generic inference from coefficientwise deep continuation plus a common shallow collar; not a physical torus counterexample.",
  "accepted_predecessors": ["b0d83d237e1e7fff", "ac6edaca56e3ddfa", "9c6765dbbdd8695f"],
  "author_predecessors": [],
  "route_worth_continuing": "yes",
  "recommended_next_step": "Whole review of this partial candidate, then a retained-strip analytic-scale estimate for the actual normalized trace recurrence. No automatic successor or gate.",
  "goal_changed": false,
  "models_or_accounts_changed": false,
  "mathematical_computation": false,
  "new_actors": false,
  "outward_publication": false,
  "frozen_rounds_changed": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  B0["FACT b0d83d237e1e7fff: actual fixed W0"] --> J["AUTHOR: actual finite Eulerian jets"]
  F["FACT ac6edaca56e3ddfa: exact actual f and graphs"] --> J
  INV["FACT 9c6765dbbdd8695f: full inverse and shape calculus"] --> J
  CAR["CAR72 Lemma 2.2: checked primary scalar theorem"] --> DP["AUTHOR: every finite jet on common deep domain"]
  J --> DP
  TRI["Internal triangular nonzero-data lift and two ordered reflected variables"] --> MOD["AUTHOR: exp(C abs(m)) fixed-order continuation bound"]
  SAV["SAV10 local formula only"] --> MOD
  DP --> MOD
  MOD --> SUM["CONDITIONAL: common actual nonlinear W_a"]
  GROW["OPEN: actual H_n(sigma) at most C A^n"] -. required .-> SUM
  INV --> SUM
  SUM -. does not establish .-> PHYS["Physical renewal, routes, price, recurrence, exact pair"]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN SOURCE_BINDINGS.json -->
{
  "status": "DOCUMENTARY_ONLY",
  "native": [
    {
      "fact_id": "b0d83d237e1e7fff",
      "predecessors": [
        "be009316fe50f7a8",
        "edce6d1507222d53"
      ],
      "statement_sha256": "1e1556e523a3503d4907258150341f5ffd048977c429256313187da05a2e74a5",
      "proof_sha256": "08484d19d7a8c5d5bc45beb575605729223db25821bfb3ce12c0b542e194e2a1",
      "native_strings_exact": true,
      "readable_extra_terminal_LF": 1,
      "raw_file": "round4/inputs/native_b0d83d237e1e7fff.json",
      "raw_sha256": "8c990c4c5b4fce7a02ce2399a226b5ee9330ef95f955215a52897d738a72f3a7"
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "predecessors": [
        "affc6ad13adab66d",
        "be009316fe50f7a8",
        "9c6765dbbdd8695f",
        "edce6d1507222d53",
        "9777c4cd61c4e2fd",
        "f0504a2b98a31670",
        "5b96de983e82c56b",
        "c9b870abbc056ca4",
        "536348d713ad1b11"
      ],
      "statement_sha256": "06ff63764bc2462712ab1e96b7eaee9044199902ba23bebb8b100a21ae5c13d6",
      "proof_sha256": "28833ee95e6c47bc682feb4ab2f646a9d8a8a7c641148310f462ba534d3a99a2",
      "native_strings_exact": true,
      "readable_extra_terminal_LF": 1,
      "raw_file": "round4/inputs/native_ac6edaca56e3ddfa.json",
      "raw_sha256": "135698a1b901f3010d46b62bd471a7f20b167387290598fbc8ba378c3510e434"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "predecessors": [
        "2c98210dc59fde04",
        "edce6d1507222d53",
        "e069ec44db95bf21"
      ],
      "statement_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
      "proof_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
      "native_strings_exact": true,
      "readable_extra_terminal_LF": 1,
      "raw_file": "round4/inputs/native_9c6765dbbdd8695f.json",
      "raw_sha256": "2b809c1756e985e76a151257e2d52e66a188c1015179d286dfe5afa68ca27141"
    }
  ],
  "sources": [
    {
      "path": "TASK.md",
      "bytes": 4848,
      "sha256": "20fa1de953758847b3d8793c28ef313ed4d50ee690c79ed2ce57668486e40d29"
    },
    {
      "path": "../../OPERATOR.md",
      "bytes": 40986,
      "sha256": "ddbd1045e4a4e3f0838ade252dbbe3b37b9853fb52ba29c5b1b4ed7bfd522eb8"
    },
    {
      "path": "../../PROBLEM.md",
      "bytes": 5179,
      "sha256": "5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb"
    },
    {
      "path": "../../expert_guidance/GUIDANCE.md",
      "bytes": 83830,
      "sha256": "0ba4ac2130f3b1fda3ace83922ecb89c72c80d8e3477c5e9737ab29a9c08d88f"
    },
    {
      "path": "../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL12_COMMON.md",
      "bytes": 3419,
      "sha256": "dff95a88a0e556d84da183f89d37c52e09feda9c885771b12bf98c10d8ad9ee8"
    },
    {
      "path": "../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md",
      "bytes": 21561,
      "sha256": "d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5"
    },
    {
      "path": "../../literature/papers/NASA_19730023750_Reflection.pdf",
      "bytes": 1432146,
      "sha256": "9303600a23ec836f8f190d03293a11fdcae47b5d53b6946d4054ab3457c041e1"
    },
    {
      "path": "../../literature/papers/NASA_19730023750_Reflection.txt",
      "bytes": 145540,
      "sha256": "d47097253fb879232d94f81cfa53616b9b319680d572bd61de0dd3ab84e9e523"
    },
    {
      "path": "../../literature/papers/1009.1262v1.pdf",
      "bytes": 448144,
      "sha256": "0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5"
    },
    {
      "path": "../../literature/papers/1009.1262v1.txt",
      "bytes": 63835,
      "sha256": "5bd94ecdf523e7b071a68fba161ea76c47f75ae710fee75293fdde3e75d551d3"
    },
    {
      "path": "../../subagents/sub65/GLOBAL_REFLECTION_PRIMARY_AUDIT.md",
      "bytes": 15368,
      "sha256": "5be48877a514f1b4e078c40d7ecb9301ab0a47dca473629fb4665ea6cacf64d9"
    },
    {
      "path": "../../subagents/sub65/CARLETON_SCALAR_DEPENDENCY_ADVICE.md",
      "bytes": 10197,
      "sha256": "e4abfb124901372eb5c556bd1e675b35b6f05fc35c71ca3e298c2ae6870067cd"
    },
    {
      "path": "../../subagents/sub66/LATE_DOMAIN_METHOD_SYNTHESIS.md",
      "bytes": 12764,
      "sha256": "afa36012fc3cbb8bd1529089b86922f25efd84b04ba0d43998ca5636255ab26a"
    },
    {
      "path": "../../subagents/sub67/PARAMETER_COLLAR_METHOD_ADVICE.md",
      "bytes": 17752,
      "sha256": "de38af4ad23988cbea6633f7f94e243e7abc8ac7905f1fd0f35b9670029c1d2e"
    },
    {
      "path": "../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/N56_P1_PARAMETER_APPLICATION_ADVICE.md",
      "bytes": 11967,
      "sha256": "9638282c2ed400dfcbd22e38ace19189b6ac85c36350714f618dd7d322c140f9"
    },
    {
      "path": "../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/N56_CORRELATED_SOURCE_FINAL_WHOLE_ADVICE.md",
      "bytes": 24287,
      "sha256": "31ca9fa26800592fc11dabecaa68d1dd617b0f00f62a28b0f90bca62c30b63de"
    },
    {
      "path": "../../workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/P.md",
      "bytes": 36102,
      "sha256": "2d31ae387987a2e1b6fee4dc00672f6fc0c1635fda25852cc760bb589d25a24d"
    }
  ]
}

<!-- END SOURCE_BINDINGS.json -->

