# Circular third-angle phase obstruction: candidate v1

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. There is no accepted fact_id for this result.
The current TASK reserves submissions to a main-assigned turn; this file
does not itself request or confer a turn.

The complete statement is in circular_third_angle_statement_v1.md. All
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
to its own smooth boundary. At a transverse point of C, two local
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

The circle has gamma''=-e/R, e'=gamma'/R, and b'=0. Thus

    X_s=h gamma', X_x=e, X_y=b, h=1+x/R,

and the metric is diag(h^2,1,1). For |x|<R/2 one has h>0. Directly from
the metric divergence formula,

    Delta u = u_xx+u_yy+(1/(Rh))u_x+h^-2 u_ss.

Set w=h^(1/2)u, so u=h^(-1/2)w. Differentiation gives

    u_xx+(1/(Rh))u_x
       =h^(-1/2)[w_xx+(1/(4R^2h^2))w].

Since h is independent of s and y, the exact equation for w is

    Delta_xy w + h^-2(w_ss+q_0 w)+k^2 w=0,
    q_0=1/(4R^2).                                      (1)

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

    Delta_xy W_(m+2)=-[a''+(q_0+k^2)a]H_m.

As Delta_xy(r^2H_m)=4(m+1)H_m, where r^2=x^2+y^2,

    W_(m+2)=-[a''+(q_0+k^2)a]r^2H_m/[4(m+1)].         (3)

Its two tangent-ray values vanish. There is no further harmonic
correction, because sin((m+2)alpha) is also nonzero. These are the only
two nonresonant intermediate degrees needed below.

## 3. The first resonant equation at degree m+3

The expansion h^-2=1-2x/R+O(r^2), equations (1)--(2), and the vanishing
of all lower sections give

    Delta_xy W_(m+3)=(2/R)B(s)xH_m,
    B(s)=a''(s)+q_0 a(s).                            (4)

In particular k^2 does not occur in (4): its possible degree-m+1 term
is k^2 W_(m+1)=0. Nor can W_(m+2) enter the right side at degree m+1,
because every remaining term of (1) preserves or raises normal degree.

The polynomial identity 2xH_m=H_(m+1)+r^2H_(m-1) gives the following
explicit particular solution of (4):

    Q=(B/R)[r^2 H_(m+1)/(4(m+2))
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

The harmonic freedom after (5) is A(s)C_(m+3)+D(s)H_(m+3). Since
sin((m+3)alpha)=0 and cos((m+3)alpha)=eta sigma, the two wall values
can be attained only if

    b_2-eta sigma b_1=Q(l_2)-eta sigma Q(l_1).         (7)

Here Q(l_1)=0. Moreover,

    H_(m+1)(l_2)=sigma sin alpha,
    H_(m-1)(l_2)=-sigma sin alpha,

so (5) yields

    Q(l_2)=B sigma sin(alpha) m/[8R(m+1)(m+2)].       (8)

The left side of (7) is -m sigma Lambda a/24. Equating with (8), and
using m>0 and sin alpha>0, proves

    a''+[q_0+c_m Lambda(s)]a=0,
    c_m=R(m+1)(m+2)/(3 sin alpha).                   (9)

This derivation holds for every possible m in 3,6,9,..., not just a
finite selection of orders. It also holds for any real phase projection
using its own least degree. It is a necessary condition on actual jets;
it is not asserted to be sufficient for realizing those jets by a field.

## 4. Periodicity, ordering, and the physical phase contradiction

Assume Lambda<=0. First consider, for a fixed m, any nonzero real
L-periodic solution a of (9). Its potential V_m=q_0+c_m Lambda obeys
V_m<=q_0=1/(4R^2). We show that a has no zero.

If a and a' vanished together, uniqueness for the scalar ODE would give
a=0. Hence every zero of a is simple. The zeros cannot accumulate on
the compact circle, as an accumulation would force both a and a' to
vanish. Because each simple zero changes the sign, a nonzero periodic
solution having any zeros has at least two. Among its consecutive
nodal intervals choose one of length ell<=L/2=pi R. Integration of
(9) on this interval, with its two endpoint values zero, gives

    integral |a'|^2=integral V_m a^2
                      <=(1/(4R^2)) integral a^2.    (10)

The elementary interval Dirichlet inequality gives
integral |a'|^2 >= (pi^2/ell^2) integral a^2
>= (1/R^2) integral a^2, contradicting (10). For completeness, the
interval inequality follows by putting a(t)=sin(pi t/ell)b(t) on
(0,ell) and integrating the identity

    integral [a'^2-(pi/ell)^2 a^2]
       = integral sin^2(pi t/ell)b'^2 >=0.

For a smooth function with zero endpoint values, b has finite endpoint
limits; the boundary term vanishes. Approximation gives the same
inequality for H_0^1 functions. Thus a is everywhere of one sign.

The real periodic kernel of (9) has dimension at most one. Otherwise,
take two independent periodic solutions and a nonzero linear combination
that vanishes at one point. That combination would contradict the
nonvanishing result just proved. A complex periodic solution is
therefore a complex constant times a real everywhere-positive solution,
whenever the kernel is nonzero.

There can be at most one permitted leading degree m. If Lambda is
identically zero, (9) has only the solutions
A cos(s/(2R))+B sin(s/(2R)); none except zero is 2pi R-periodic.
If Lambda is not identically zero, suppose two different orders m<n
admit periodic solutions. Normalize their real generators a_m,a_n to
be positive. Subtracting their equations after cross-multiplication,
and integrating the derivative of their Wronskian over the full period,
gives

    0=(c_n-c_m) integral_0^L Lambda(s)a_m(s)a_n(s) ds.

But c_n>c_m, and the integral is strictly negative. Indeed, Lambda is
continuous, nonpositive, and negative on a nonempty open interval.
This is a contradiction.

Apply these conclusions to the common jet of the physical field. If
Lambda is identically zero, its leading coefficient is already
impossible. Otherwise choose the unique possible m. Its complex leading
coefficient is a complex constant times the positive real generator.
Choose a constant real theta so exp(-i theta)a is real and nonzero.
Then v_j=Im(exp(-i theta)U_j) has all normal Taylor sections through
degree m equal to zero. Section 1 proves that v_j is a nonzero real
Helmholtz solution in its own connected exterior. By finite boundary
order it has a least nonzero normal degree n>m on C. Repeating the exact
derivation (1)--(9) for its common jet yields a nonzero periodic solution
at degree n, contrary to uniqueness of the permitted degree. The
assumption F_1=F_2 is therefore false.

No eigenspace has been assumed simple. The one-dimensional object proved
here is the periodic kernel of the necessary geometric jet equation,
followed by its leading-order filtration, not a material or hidden-fluid
Dirichlet eigenspace.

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
circle and wall-jet geometry in the statement. No global rotational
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
