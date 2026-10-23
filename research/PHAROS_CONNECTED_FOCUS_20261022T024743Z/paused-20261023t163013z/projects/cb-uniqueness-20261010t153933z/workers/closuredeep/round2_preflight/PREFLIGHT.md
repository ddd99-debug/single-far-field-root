# Entire deep-continuation consumer preflight

execution_backend: PHAROS. Worker closuredeep, round 2.
AUTHOR audit only. No native verdict is supplied by this document.

This audit covers the complete proposition in S.md, including the actual
three-dimensional field W on all G_(237/(50k)), its agreement with the
original field and old continuation, both reflected four-variable kernel
families, and the common bounds around every whole housing. Nothing has
been reduced to a kernel-only consumer. The original round-one packet and
GM 07808d3d706fe2aa remain frozen and unverified.

## 1. Physical inputs and source binding

The native input be009316fe50f7a8 fixes B with major radius 32/k and minor
radius 8/k, the original unit plane exp(ik x_3), the actual U_B, and one
matched inward analytic collar. Its original delta is
min(epsilon_B/4,1/(2k)); b_initial=8/k-delta is not a new selectable
parameter. Its W_old is defined on all G_(b_initial). The present proof
uses only these native assertions, not its later cavity or approximation
construction. Its original AUTHOR label survives inside the stored native
statement; native fact_get and the graph node, not that historical label,
identify its accepted status. The fresh verification search also returns
GM 774d3af0cf998d8c, verdict correct, fact_id be009316fe50f7a8.

The one-obstacle part of native edce6d1507222d53 supplies the actual
outgoing Dirichlet uniqueness, smoothness to the whole wall, interior
analyticity, source identity, and material-to-fluid normal convention.
Its proof section 0 and statement assertions 1-4 were reread. No
equal-data-pair or special two-wall hypothesis from its later assertions
is used. In particular q_B is the actual normal derivative and satisfies
q_B=partial_nu p-Lambda_B(p|boundary B); it is never chosen freely.

The actual problem is invariant under rotations about d. Rotating both
the point and the actual field preserves the plane, complete boundary
trace, Helmholtz equation and radiation. Outgoing uniqueness therefore
gives axisymmetry of the complete field. This is an equality, without
averaging or dropping modes. The meridian construction is used only at
rho>0. The rotation axis stays in the original exterior throughout.

## 2. Exact transformed operator

With dimensionless rho=k sqrt(x_1^2+x_2^2), Y=k x_3 and
v=sqrt(rho)u, differentiation gives

    u_rhorho+rho^(-1)u_rho
       =rho^(-1/2)v_rhorho+(1/4)rho^(-5/2)v.

Thus v_XX+v_YY+[1+1/(4(32+X)^2)]v=0, X=rho-32.
Passing to zeta=X+iY, eta=X-iY introduces the factor 1/4 in
the potential. Substituting zeta=8e^a, eta=8e^b multiplies it by
64e^(a+b), giving exactly the c_hat printed in S.md. There are no
first-order terms. On a=t+i theta, b=t-i theta the real equation is
F_tt+F_thetatheta+4c_hat F=0, with the real analytic real coefficient
64e^(2t)[1+1/(4(32+8e^t cos(theta))^2)]. The gauge contribution
and conformal factor both remain in the proof and in its estimates.

## 3. Coefficient domain and ordinary kernel

On |Re a|,|Re b|<L=log(7/4), both |8e^a| and |8e^b| are less
than 14. Hence |64+8e^a+8e^b|>36, and
|c_hat|<=49(1+1/1296)=M. This supplies the bounded coefficient
needed by the iteration, but is not by itself a continuation theorem.

For a fixed center theta_c the convex rectangle D_c and its negative
contain all ordinary endpoints a_P,a and b_P,b. Every iterated segment
stays in the same product. Repeatedly parameterizing the a segment
from a_P and the b segment from b_P gives two independent integrals
of sigma^n, and therefore

    |T_P^n f| <= ||f|| M^n |a-a_P|^n |b-b_P|^n/(n!)^2.

The global majorant A^n/(n!)^2 sums to at most exp(A), with
A=M d_0^2 and d_0=2 sqrt(L^2+1/16). The Neumann series solves
R=1-T_PR. Differentiation recovers R_ab+c_hat R=0 and both
characteristic data 1. Conversely, integrating that PDE with those
data recovers the integral equation.

For uniqueness among arbitrary holomorphic solutions one cannot take
an unproved finite norm on the entire open chart. The consumer now
explicitly takes D' compactly inside D_c containing a_P,-b_P,a,-b.
On its compact product the difference is bounded, the integration
operators preserve the product, and E=(-T_P)^nE tends to zero by
the displayed estimate. No boundary boundedness hypothesis is added.

## 4. Both reflected kernels and the genuinely ordered variable

Let a_ref=-b_P and b_ref=-a_P. The required diagonal functions are
h_2(P;a)=R_P(a,-a) and h_1(P;b)=R_P(-b,b); their corner values are
1 by the correct ordinary characteristic datum. Both are bounded by
exp(A) and jointly holomorphic with the source.

For V_2 the integral operator is

    T_2 f(a,b)=integral_(-a)^b d tau
                       integral_(a_ref)^a ds c_hat(s,tau)f(s,tau).

At every iteration a_ref is fixed, whereas the tau lower endpoint
becomes -s at the inner evaluation. The proof does not order the tau
integrals. Their lengths are bounded by d_0. If the induction bound
has |s-a_ref|^n/n!, parameterizing s=a_ref+sigma(a-a_ref)
gives sigma^n and one factor 1/(n+1). Thus

    |T_2^n f(a,b)| <= ||f|| (M d_0)^n |a-a_ref|^n/n!.

This induction is uniform in tau, which is exactly why the moving
endpoint causes no additional factor. The series for V_2 starting at
h_2 converges and has norm at most exp(2A), without M d_0^2<1.
For V_1 interchange the ordered role, not the coefficient: its fixed
endpoint is b_ref, its moving a endpoint is -b, and its bound is
||f||(M d_0)^n |b-b_ref|^n/n!. This constructs both families even
without symmetry of the coefficient.

At b=-a the V_2 integral vanishes and gives the diagonal R datum;
at a=a_ref it vanishes and gives the characteristic datum 1. First
differentiating in b yields

    V_2,b(a,b)=-integral_(a_ref)^a c_hat(s,b)V_2(s,b)ds.

Only then differentiating in a gives the PDE. Conversely the PDE and
constant value on a=a_ref give this derivative identity, and integration
from b=-a gives the integral equation. For V_1 the safe order is first
a and then b. Its diagonal and b=b_ref data are exactly S2. Compact
D' uniqueness works for these operators because a_ref,b_ref and every
negated moving endpoint stay in D' x (-D'). Thus no unproved local
Cauchy-Goursat uniqueness is used to identify the families.

All four source/field variables enter holomorphically in each finite
iteration: after parameterizing every segment on [0,1], all endpoints
are holomorphic and stay in the coefficient domain on compact sets.
The uniform majorants give normal convergence. Four-variable Cauchy
estimates therefore give S4, including source derivatives. There is
no assumption that only field-variable derivatives are required.

## 5. Source theorem and exact local application

The only essential external theorem is the local content of Tatiana
Savina, arXiv:1009.1262v1 (2010), Theorem 3.1, equations 3.2-3.3.
The saved primary text was reread continuously through lines 1-1058:
the definitions 2.6-2.8, theorem, and full section 4 are included.
The primary arXiv record was checked again and lists v1 only. The
current Matlas exact-title/mechanism search returned unrelated theorems;
none is used. The exact saved primary bytes and record are bound in
the source ledger. The article's later title-page date is not treated
as a distinct version.

The paper's adjoint characteristic equation is
R_zw-(AR)_z-(BR)_w+CR=0. Here A=B=0 and C=c_hat, so it equals
the operator already solved internally. The reflecting algebraic line
t=0 has Schwarz functions S(z)=-z and inverse S_tilde(w)=-w,
with nonzero derivatives. The first reflected characteristic is
S_tilde(w)=z_P, namely w=-z_P; the second is S(z)=w_P, namely
z=-w_P. Their exponential characteristic data and the coefficient
c_0 are all exactly 1. The common diagonal datum is R_P.

The full local formula in P section 5 follows by setting the two
first-order real coefficients to zero. Its integral has V=V_1-V_2
and FIELD derivatives, holding the source P fixed. The real theorem
applies separately to real and imaginary parts of the actual field
because the real coefficient is real valued. The actual native collar
supplies a genuine local solution on both sides, with zero Dirichlet
datum. No assertion that an arbitrary exterior germ extends globally
is imported from the article.

The integral cannot be dropped merely because the line is straight.
The round-one hand test f''+lambda t f=0 has
f(-x)+f(x)=-lambda x^4/6+O(x^7). Substituting its first kernel
iterates into the retained integral produces precisely the same leading
term. This is a sign check, not a proof or a new accepted predecessor.
The proof uses the actual theorem with the full integral.

## 6. Actual exterior evaluation before the PDE identity

For real -L<t<0 set P=(t+i theta,t-i theta),
Z_r=(r+i theta,r-i theta), and D_theta^Z=i(partial_a-partial_b).
The proposed field is

    f^-(t,theta)=-f(-t,theta)
      -(1/(2i)) integral_0^(-t)
         [f(r,theta)D_theta^Z V(P;Z_r)
                       -V(P;Z_r)f_theta(r,theta)]dr.

All f and f_theta arguments satisfy 0<=r<=-t<L, in the known
complete exterior or the matched boundary germ. The source arguments
of the kernels may be at negative t; their existence there is already
paid by the internal global product-chart construction. No negative-t
value of the unknown field enters this definition.

Substituting r=-lambda t, 0<=lambda<=1, fixes the integration
interval. A small complex polydisc about each real (t,theta) keeps
all f arguments inside a holomorphic neighborhood of the compact
exterior segment and all four kernel arguments inside their chart.
The integrand is uniformly bounded and holomorphic, so the integral
defines a real analytic function on the entire connected negative
rectangle. This step comes before any PDE propagation.

Near t=0 the local Savina formula identifies this expression with
the already matched native germ. Its real analytic PDE residual is
zero there. The identity theorem on the connected rectangle therefore
sets that residual to zero everywhere. This continues the residual
of an explicitly constructed analytic function, not the existence
of an unknown solution. It applies to both complex components.

## 7. Uniform analytic margins and cost scope

T=log(400/237)<L because 1600<1659. The 32 smaller intervals
of radius 1/8 centered at m*pi/16 cover the full angular circle,
since pi/32<1/8. Their containing rectangles have radius 1/4.
For -T<=t<=0 all real source/evaluation coordinates are at least
min(L-T,1/8)=8nu from their boundary. The chosen epsilon is at most
nu, epsilon_e/4 and (T_1-T)/4. A complex perturbation in t and
theta changes a or b by at most 2epsilon, leaving at least 6nu.
Every exterior path point stays within the epsilon_e/2 neighborhood
where f is bounded by B_e and |f_theta|<=2B_e/epsilon_e.

Since |V|<=K_0=2exp(2A), each of its two field derivatives is
bounded by K_0/nu on the smaller chart, giving
|D_theta^ZV|<=K_1=2K_0/nu. Also |t|<T_1. The integral bound is
exactly H=B_e[1+(T_1/2)(K_1+2K_0/epsilon_e)]. The two-variable
Cauchy estimate yields every displayed derivative in P section 7,
including endpoint and source dependence. These constants are finite
fixed-field quantities. Neither a numerical lower bound for epsilon_e
nor a useful physical control price is asserted.

## 8. Overlap, deck, rotation, old collar, and complete domain

If angular rectangles overlap, their intersection is convex. All
endpoints, negated diagonal points and every iterate for P,Z in that
intersection remain there, so the three defining series agree term by
term. Under simultaneous shifts a,a_P by 2pi i and b,b_P by -2pi i,
the coefficient and translated integration problems coincide. This
is the physical deck action; no independent source or field winding
identification is assumed. The actual exterior f is periodic. Hence
the integral expression agrees on every overlap and after a full
angular turn. It yields one periodic solution, not unrelated germs.

In the new layer s=sqrt((rho-32)^2+Y^2)<8 one has rho>24.
Division by sqrt(rho), using log(s/8) and the periodic meridian angle,
is analytic and single-valued. Reversing the gauge and coordinate
identities gives the physical Helmholtz equation. Rotation about d
introduces no singular coordinate in this layer. At the original wall
use the paid analytic collar, including s=8, to join to U_B on all
of G_(8/k). All axis points retain the original exterior solution.

The resulting domain contains all s>32/7 and therefore all
G_(237/(50k)). The full native W_old domain is contained in this
one; equality on the exterior/collar and connected analytic identity
give equality on all G_(b_initial). The complement of each stated
solid torus is connected by the meridian half-plane path construction
used in native be009 section 1. Thus uniqueness holds on the entire
requested G_(237/(50k)). The complete q_B, incident plane, outgoing
scattered field and full FF4 are unchanged.

## 9. Every whole housing and one common complex neighborhood

The dimensionless s(x) is k times distance to the fixed core circle,
and so is k-Lipschitz. A point within 1/(400k) of a whole wall
with 19/(4k)<=b<=b_initial has
1899/400<=s(x)<=3201/400. The lower endpoint exceeds
237/50=1896/400, and the shell is bounded. Thus all these full
wall neighborhoods lie in the same compact K_h strictly inside the
constructed physical domain, not in a collection of b-dependent sets.

Cartesian derivatives on K_h are bounded at each fixed order. A finite
atlas suffices because s is bounded away from zero and rho is bounded
away from the rotation axis. The factors k from returning to physical
coordinates stay in the constants. These constants are chosen once
for the original field, before b varies.

The consumer makes the common complex-neighborhood gluing explicit
using real-centered polydiscs in one fixed Cartesian coordinate system.
Any nonempty intersection contains a real open box, on which both
extensions equal the same W. Identity gives agreement on its connected
complex intersection. A finite union contains K_h with positive
distance to its complement, and a smaller closed tube is compact in
that union. This pays both single-valuedness and a finite sup norm.

## 10. Outcome and pending conditions

The author rederivation has found no unresolved mathematical gap in
the entire proposition. The added proof sentences clarify compact-domain
uniqueness, coverage of the original wall, and complex gluing; they
change no conclusion, domain, parameter, constant or dependency.

This is not an independent correctness verdict. At the first check,
the requested final DEEP_CONTINUATION_WHOLE_ADVICE.md and exact
DEEP_GATE_RELEASE.json were absent at the activation paths. The
sub65 final advice, its exact final bindings, and any valid release
must still be read before declaring whole preflight clear or submitting.
No elapsed time, helper opinion, or queue state supplies that release.

Even after acceptance this is an analytic-domain theorem for one
fixed original field. Common physical fluid, source phase/Gram margins,
rows, passive loads, routes, physical shape costs, an operational input
class, H and an exact distinct equal-data pair remain separate. No
dependency on the conditional R46 deep-source candidate is introduced.
