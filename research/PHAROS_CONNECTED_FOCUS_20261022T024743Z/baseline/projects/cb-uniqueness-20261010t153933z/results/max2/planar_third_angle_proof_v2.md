# Planar third-angle phase obstruction: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. There is no accepted fact_id for this result.
The current TASK reserves submissions to a main-assigned turn; this file
does not itself request or confer a turn.

The complete statement is in planar_third_angle_statement_v2.md. All
notations below are those of that statement. This proof does not use the
unverified orthogonal-loop candidate or rational-recurrence draft as a
predecessor. Its local polynomial calculation and its phase-rank argument
are written independently here.

## 1. The actual common jets and their finite order

Suppose, toward contradiction, that F_1=F_2. The outgoing difference of
the two scattered fields has zero far field. In the exterior of a ball,
expand it in spherical harmonics. Its radial coefficients are multiples
of the outgoing spherical Hankel functions. Their leading outgoing
coefficients are precisely the spherical-harmonic coefficients of the far
field, so they all vanish. Thus U_1=U_2 outside that ball. Interior unique
continuation propagates equality through the connected open set E. One
way to see the latter property here is to lift a Helmholtz solution u to
the harmonic function exp(kt)u in one higher dimension; harmonic functions
are real analytic and an analytic solution vanishing on an open set
vanishes throughout a connected domain.

Local smooth Dirichlet regularity gives C-infinity regularity of U_j up
to its own smooth boundary. In its exact local form used here, a weak
H^1 solution of a uniformly elliptic smooth-coefficient equation with
smooth forcing and smooth Dirichlet trace is smooth up to the interior
of a smooth boundary patch. Flattening the patch preserves ellipticity;
tangential difference quotients with localized zero-trace tests give
successive tangential Sobolev derivatives, and the equation, whose pure
normal coefficient is nonzero, solves for successive second normal
derivatives. Applying these estimates on successively smaller charts
and using Sobolev embedding gives every continuous derivative. For the
Helmholtz equation the forcing can be written as -k^2 U_j, so the same
estimates bootstrap its Sobolev order. Only own-wall regularity is used.
At a transverse point of C, two local
defining functions straighten the two walls simultaneously. The local
common-fluid quadrant is connected. Exposure means it meets E, hence the
entire sufficiently small common-fluid quadrant is in E. All derivatives
of U_1 and U_2 agree in that quadrant and have continuous one-sided limits
on C. The resulting full jets therefore agree along C. Both original
zero-wall identities hold for these jets. Smooth extensions through a
wall may be used to name Taylor coefficients, but no such extension is
being required to solve a PDE through material.

We will use the following boundary finite-order statement, proved in
Section 5: a nonzero real solution of the Helmholtz equation in a smooth
one-sided domain, smooth to and zero on its boundary, cannot have its
whole Taylor jet zero at a boundary point. The statement is used for real
projections of U_j. Every nontrivial real phase projection of U_j is
nonzero on its connected own exterior. Indeed, for every constant real
theta,

    Im(exp(-i theta)U_j(rd))=sin(kr-theta)+O(r^-1),

which cannot vanish identically for large r. Interior continuation then
prevents its vanishing on any nonempty interior open subset. A general
nontrivial real linear combination of Re U_j and Im U_j is a nonzero
constant multiple of such a projection. This is the one place where the
actual incident plane and its coefficient-one normalization are used to
obtain phase independence; no extra illumination is introduced.

Consequently, for the common jet or for any such nonzero real projection,
there is a least normal Taylor degree that is not identically zero as a
section on C. Otherwise every normal Taylor section and all its
s-derivatives would vanish, making the full jet zero at every point of C,
contrary to the finite-order statement. This conclusion does not assume
that the initial pointwise normal order is constant.

## 2. An exact conjugated tube equation

Put t=gamma'. Since the curve is planar and K>0, the orthonormal frame
satisfies t'=-K e, e'=K t, b'=0. Hence

    X_s=h t, X_x=e, X_y=b, h=1+K(s)x.

The compact curve has an embedded tube of sufficiently small radius,
and we restrict it so h>0. Its metric is diag(h^2,1,1). The metric
divergence formula gives

    Delta u=u_xx+u_yy+(K/h)u_x+h^-1 partial_s(h^-1 u_s).

Set w=h^(1/2)u, so u=h^(-1/2)w. Differentiating the normal terms and
then the longitudinal term gives the exact conjugated equation

    Delta_xy w+h^-2 w_ss-2 h_s h^-3 w_s
       +[k^2+K^2/(4h^2)+(5/4)h_s^2 h^-4
                             -(1/2)h_ss h^-3]w=0.     (1)

For example, the normal terms give
u_xx+(K/h)u_x=h^(-1/2)[w_xx+K^2w/(4h^2)].
For the longitudinal term, differentiating
h^-1 partial_s(h^-1/2 w)=h^-3/2 w_s-(1/2)h^-5/2 h_s w
gives the coefficients in (1) after multiplication by h^-1/2.

This equation is used on the actual one-sided domains and, by taking
boundary derivative limits, on their common formal jets. Multiplication
by h^(1/2) preserves zero-wall traces and preserves whether the entire
jet is zero. No Taylor series convergence is needed.

Let W_n(s,x,y) be the degree-n homogeneous normal Taylor section of w.
If m is the least n for which W_n is not identically zero, the lowest
equation is Delta_xy W_m=0. Its traces on the tangent rays with angles
0 and alpha vanish. Write

    H_n(x,y)=Im(x+iy)^n, C_n(x,y)=Re(x+iy)^n.

A homogeneous harmonic polynomial of positive degree m is a linear
combination of C_m,H_m. The first trace kills C_m, while the second gives
sin(m alpha)=0 for every s where the remaining coefficient is nonzero.
Because alpha is pi/3 or 2pi/3, m is a positive multiple of 3. Degree
zero also vanishes. Hence

    W_m=a(s)H_m,

where a is smooth, periodic, and not identically zero. The next equation
is Delta_xy W_(m+1)=0. The wall graphs start at normal degree four, so
the degree m+1 traces are zero. Since sin((m+1)alpha) is nonzero,

    W_(m+1)=0.                                        (2)

At degree m, equation (1) gives

    Delta_xy W_(m+2)=-[a''+(K^2/4+k^2)a]H_m.

As Delta_xy(r^2H_m)=4(m+1)H_m, where r^2=x^2+y^2,

    W_(m+2)=-[a''+(K^2/4+k^2)a]r^2H_m/[4(m+1)].      (3)

Its two tangent-ray values vanish. There is no further harmonic
correction, because sin((m+2)alpha) is also nonzero. These are the only
two nonresonant intermediate degrees needed below.

## 3. The first resonant equation at degree m+3

The expansions h^-2=1-2Kx+O(r^2), h_s=K'x, h_ss=K''x,
equations (1)--(2), and the vanishing of all lower sections give

    Delta_xy W_(m+3)=2 B(s)xH_m,
    B(s)=K a''+K'a'+(K^3+K'')a/4.                   (4)

Explicitly, the degree-one correction to the longitudinal second
derivative is -2Kx a''H_m, to the first derivative is -2K'x a'H_m,
and to the multiplication coefficient is -(K^3+K'')x aH_m/2.
Moving their sum to the right gives (4). The h_s^2 term has normal
degree two and therefore does not enter this equation.

In particular k^2 does not occur in (4): its possible degree-m+1 term
is k^2 W_(m+1)=0. Nor can W_(m+2) enter the right side at degree m+1,
because every remaining term of (1) preserves or raises normal degree.

The polynomial identity 2xH_m=H_(m+1)+r^2H_(m-1) gives the following
explicit particular solution of (4):

    P=B[r^2 H_(m+1)/(4(m+2))
                   +r^4 H_(m-1)/(8(m+1))].          (5)

Indeed, Delta_xy(r^2 H_(m+1))=4(m+2)H_(m+1), and
Delta_xy(r^4 H_(m-1))=8(m+1)r^2H_(m-1).

Put l_1=(1,0), l_2=(cos alpha,sin alpha),
eta_1=(0,1), eta_2=(-sin alpha,cos alpha), and
sigma=cos(m alpha), which is either 1 or -1. The fourth wall jets have
the expansions

    f_j(s,rho)=lambda_j(s)rho^4/24+O(rho^5).

At total degree m+3 in the zero-wall substitution the only correction
to W_(m+3)(l_j) is the first derivative of W_m in direction eta_j.
That derivative at l_1 equals ma, and at l_2 it equals m sigma a.
Thus the two required tangent-ray values are

    b_1=W_(m+3)(l_1)=-m lambda_1 a/24,
    b_2=W_(m+3)(l_2)=-m sigma lambda_2 a/24.          (6)

There are no quadratic substitution terms at this degree: shifting by
f_j=O(rho^4) raises a homogeneous degree by at least three, and shifting
twice raises it by at least six. The shift of (3) first enters degree
m+5. All s-dependence of lambda_j is allowed and no derivative of it
has been discarded; zero-wall substitution involves fixed-s values.

The harmonic freedom after (5) is B_1(s)C_(m+3)+B_2(s)H_(m+3). Since
sin((m+3)alpha)=0 and cos((m+3)alpha)=eta sigma, the two wall values
can be attained only if

    b_2-eta sigma b_1=P(l_2)-eta sigma P(l_1).         (7)

Here P(l_1)=0. Moreover,

    H_(m+1)(l_2)=sigma sin alpha,
    H_(m-1)(l_2)=-sigma sin alpha,

so (5) yields

    P(l_2)=B sigma sin(alpha) m/[8(m+1)(m+2)].        (8)

The left side of (7) is -m sigma Lambda a/24. Equating with (8), and
using m>0 and sin alpha>0, proves

    (K a')'+(K^3+K'')a/4+c_m Lambda(s)a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).                    (9)

Finally put A=K^(1/2)a. Expanding (K a')' for a=K^-1/2 A and
dividing by K^1/2 changes (9) into

    A''+[Q+c_m Lambda/K]A=0,
    Q=[K^2-(log K)'']/4.                            (10)

The term from (K a')' is
A''-[K''/(2K)-K'^2/(4K^2)]A; adding (K^3+K'')a/4 gives
exactly the displayed Q. These transformations are real, smooth, and
periodic because K is everywhere positive.

This derivation holds for every possible m in 3,6,9,..., not just a
finite selection of orders. It also holds for any real phase projection
using its own least degree. It is a necessary condition on actual jets;
it is not asserted to be sufficient for realizing those jets by a field.

## 4. Periodicity, ordering, and the physical phase contradiction

Assume Lambda<=0 and Q<(2 pi/L)^2. Put mu=(2 pi/L)^2. For a fixed m,
consider any nonzero real L-periodic solution A of (10). Its potential
V_m=Q+c_m Lambda/K obeys V_m<=Q<mu. We first show that A has no zero.

If A and A' vanished together, uniqueness for the scalar ODE would give
A=0. Thus every zero is simple. The zeros cannot accumulate on the
compact parameter circle, since an accumulation would force both A
and A' to vanish. Because each simple zero changes sign, a nonzero
periodic solution having any zeros has at least two. Among its
consecutive nodal intervals choose one of length ell<=L/2. Integration
of (10) on this interval, whose endpoint values are zero, gives

    integral |A'|^2=integral V_m A^2<mu integral A^2.  (11)

The strict inequality follows also from compactness: max Q<mu. The
interval Dirichlet inequality instead gives

    integral |A'|^2 >= (pi^2/ell^2) integral A^2
                     >=mu integral A^2,

a contradiction. To prove the interval inequality here, write
A(t)=sin(pi t/ell)v(t) on (0,ell) and integrate the identity

    integral [A'^2-(pi/ell)^2 A^2]
       =integral sin^2(pi t/ell)v'^2 >=0.

For a smooth A with zero endpoint values the quotient v has finite
smooth endpoint extensions, and the boundary term vanishes. The
solution under discussion is smooth, so no limiting issue arises.
It follows that A is everywhere of one sign.

The real periodic kernel at any fixed m has dimension at most one.
Otherwise, a nonzero real linear combination of two independent
periodic solutions could be chosen to vanish at one specified point,
contradicting nonvanishing. A nonzero complex periodic solution is
therefore a complex constant times a positive real generator.

There is at most one m with a nonzero periodic kernel. If Lambda is
identically zero, a hypothetical nonzero periodic solution would have
a positive real generator A. Dividing A''+QA=0 by A and integrating
over the period gives

    integral Q=-integral ((log A)')^2<=0.

But periodicity of K gives integral Q=(1/4)integral K^2>0, a
contradiction. Thus in this case there is no permitted m.

If Lambda is not identically zero, suppose two different positive
multiples m<n of three admit nonzero periodic solutions, and normalize
their real generators A_m,A_n to be positive. Their Wronskian satisfies

    (A_m' A_n-A_m A_n')'
        =(c_n-c_m)(Lambda/K)A_m A_n.

Integrating over the full period yields

    0=(c_n-c_m) integral_0^L (Lambda/K)A_m A_n ds.

The right side is strictly negative: c_n>c_m, K>0, both generators
are positive, and the continuous nonpositive Lambda is negative on a
nonempty open interval. This contradiction proves the claim.

Return to the common jet of the physical field. If Lambda is
identically zero, its nonzero leading coefficient is already
impossible. Otherwise its only possible leading order is the unique
permitted m. Its coefficient a=K^-1/2 A is a complex constant times
a positive real function. Choose a constant real theta so
exp(-i theta)a is real and nonzero. Then
v_j=Im(exp(-i theta)U_j) has all normal Taylor sections through degree
m equal to zero. Multiplication by the real positive h^1/2 does not
change that assertion. Section 1 proves that v_j is a nonzero real
Helmholtz solution in its connected own exterior. By the boundary
finite-order statement it has a least nonzero normal degree n>m as a
section on C. Repeating (1)--(10) for its common jet gives a nonzero
periodic solution at n, contrary to the uniqueness of the permitted
degree. This proves F_1 and F_2 cannot be identical.

No material or hidden-fluid eigenspace was assumed simple. The real
dimension bound was proved for the necessary periodic jet equation
and its leading-order filtration. Every possible leading degree was
included. A single real local field is not asserted to be impossible
whenever Lambda is strictly negative; the contradiction uses the
actual two independent phase components.

For a circle of radius R, K=1/R, Q=1/(4R^2), and L=2 pi R. The bound
Q<(2 pi/L)^2 becomes 1/(4R^2)<1/R^2 and is automatic. Dividing (9) by
K gives the circular equation printed in the statement.

## 5. Self-contained finite boundary-order module

This section proves the boundary fact needed in Section 1. It reproduces
the substance of the historical R007/R033 mechanism as an internal proof
obligation; those source identifiers are not cited as accepted facts.

Start with a real harmonic function v in the smooth graph domain
Omega={z_n>f(z')} near zero, smooth up to and zero on its graph, with
f(0)=Df(0)=0 and |D^2 f|<=M. Assume v is nonzero on every interior open
set. For an interior center y and radius t put Z=z-y and w=t^2-|Z|^2,
and integrate over Omega intersect B_t(y). Set

    H_y(t)=integral v^2 w,
    I_y(t)=integral |grad v|^2 w^2,
    J_y(t)=integral (Z dot grad v)^2 w.

Integration of div(v grad(v)w^2), with the zero trace on the graph and
zero weight on the sphere, gives I_y=4 integral v(Z dot grad v)w.
Integration of div(Z v^2 w), followed by differentiating H_y, gives

    H_y'=(n+2)H_y/t+I_y/(2t).

The identity
div(|grad v|^2 Z-2(Z dot grad v)grad v)=(n-2)|grad v|^2,
integrated against w^2, gives

    t I_y'=(n+2)I_y+8J_y+B_y,
    B_y=integral_(boundary Omega intersect B_t(y))
                         (Z dot nu)|grad v|^2w^2,

where nu is the outward normal of Omega. To check the boundary sign,
the unweighted vector on the left has normal value
-(Z dot nu)|grad v|^2 at the graph. Cauchy--Schwarz gives
I_y^2<=16H_y J_y. Therefore N_y=I_y/H_y has nonnegative derivative
whenever Z dot nu>=0, and log H_y is convex as a function of log t.
The calculations hold first for regular radii and then in integrated
form by absolute continuity of the weighted integrals.

Choose A>M+1. Given small r>0, put a=Ar^2 and y=a e_n. For graph points
z in B_r(0),

    (z-y) dot nu
      =[z' dot Df(z')-f(z')+a]/sqrt(1+|Df(z')|^2)>=0,

using |z' dot Df-f|<=M|z'|^2/2. Thus the stated log convexity holds for
all radii t<=r-a. Define

    G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|z|^2).

The pointwise comparison of positive weights
(t^2-|z-y|^2)_+ <= ((t+a)^2-|z|^2)_+
and its reverse-center version give, at
t_1=r/4-a, t_2=r/2+a, t_3=r-a,

    H_y(t_1)<=G(r/4), H_y(t_2)>=G(r/2), H_y(t_3)<=G(r).

Consequently log convexity implies

    log[G(r/2)/G(r/4)]
      <= L(Ar) log[G(r)/G(r/2)],
    L(e)=log[(1/2+e)/(1/4-e)] / log[(1-e)/(1/2+e)]
      <=1+C e

for all sufficiently small e>=0 and a fixed finite C. On the dyadic
sequence r_j=2^-j r_0, the successive log ratios are bounded by their
initial value times product_j(1+C A r_j), which is finite. It follows
that G(r)>=c r^M_0 for some c>0 and finite M_0 at all small r.
The extension from dyadic radii uses monotonicity of G. An infinite
Taylor-order zero would instead give G(r)<=C_N r^(2N+n+2) for every
positive integer N, a contradiction.

For a real Helmholtz solution u in dimension three, v(z,t)=exp(kt)u(z)
is harmonic on the product graph domain in dimension four. The boundary
graph is independent of the extra coordinate and retains its Hessian
bound. The argument just proved applies in a small product neighborhood.
A zero full jet of u would give a zero full jet of v. Interior
nonvanishing follows from analytic continuation, so a nonzero u cannot
have an infinite-order boundary zero. This completes the needed module.

## 6. Coverage and first open arrow

The conclusion concerns original obstacles possessing the exact local
planar-curve and wall-jet geometry in the statement. The explicit
curvature bound is automatic for a circle and persists under sufficiently
small smooth perturbations of a circle. No global rotational
symmetry is required. The fourth coefficients may vary with s, and all
fifth and higher wall coefficients are unrestricted. The walls need not
be planar or analytic; nonzero fourth jets already permit curved wall
patches. Their full actual continuation away from this tube, all other
intersection loops, all hidden fluid components, and all resonant
multiplicities are retained.

The connected-material and whole-boundary-connected parts of CB are
not used to infer the local hypotheses. The statement applies to the
larger class explicitly printed, and hence to the qualifying original
CB subclass. The angle assumption is rational, in precisely a case
not excluded by leading harmonic-angle compatibility. The additional
fourth-jet and circular hypotheses are not a simple-spectrum or
nonresonance condition.

The result is source-sensitive in a specific limited sense: a single
real local Helmholtz field might survive the necessary equation for
one m; the prescribed plane requires two real independent phase
components and is thereby excluded. No general Cauchy transport
operator or finite-dimensional space of all germs has been assumed.
The finite phase restriction was proved from the scalar equation and
finite-order uniqueness, not posited.

The first open arrow is removal of these special local geometric and
sign hypotheses, or an alternative source-sensitive restriction that
handles arbitrary rational-angle exposed loops while preserving the
whole original pair. Neither general X nor the CB/SC target follows
from this candidate. World novelty is UNKNOWN.
