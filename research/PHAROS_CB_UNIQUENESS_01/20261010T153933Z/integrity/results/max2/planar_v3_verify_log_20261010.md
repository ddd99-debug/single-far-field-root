started_at_utc: 2026-10-10T17:09:01.978723+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a126ca-1c28-7b73-b0af-4f56080945d1
--------
user
Run_id: 20261010T170901Z_0aa686154c6e. Statement: Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve C lying in a plane. Let gamma:R/(L Z)->C be an
arclength parametrization, where L>0 is its length. Assume its curvature
K(s)=|gamma''(s)| is strictly positive everywhere. Put
e(s)=-gamma''(s)/K(s), choose a constant unit normal b to its plane, and
use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Define the real smooth periodic function

    Q(s)=[K(s)^2-(log K(s))'']/4,

where primes denote arclength derivatives. Assume the explicit bound

    Q(s)<(2 pi/L)^2 for every s.

Assume that in this tube the two original walls have exact normal-fiber
graph descriptions, with smooth L-periodic real functions f_1,f_2:

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3, and

    f_j(s,0)=partial_rho f_j(s,0)=0, j=1,2, and every s.

Put eta=cos(3 alpha), c(s)=partial_rho^2 f_1(s,0), and assume the
matched second-jet condition partial_rho^2 f_2(s,0)=eta c(s).
Define beta_j(s)=partial_rho^3 f_j(s,0),
lambda_j(s)=partial_rho^4 f_j(s,0), and

    Lambda(s)=lambda_2(s)-eta lambda_1(s)
                        -2 sqrt(3)c(s)[beta_1(s)+beta_2(s)].

The functions c, beta_1, and beta_2 need not vanish or be constant.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

The exact necessary leading-jet equation under hypothetical far-field
equality is as follows; this equation requires neither the displayed
curvature bound nor the sign assumption on Lambda. Multiply the common
one-sided boundary jets of U_1,U_2 by h^(1/2), where h=1+K(s)x. Let
W_r(s,x,y) be the resulting degree-r homogeneous normal Taylor section,
and let m be the least r for which W_r is not identically zero on C.
Then m is a positive multiple of 3 and W_m=a(s) Im(x+iy)^m for a
nonzero smooth complex L-periodic function a satisfying

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).

Equivalently A=K^(1/2)a satisfies

    A''+[Q+c_m Lambda/K]A=0.

Every nonzero real phase projection of the physical field obeys the same
rule with its own least degree. Under the curvature and sign bounds,
the real periodic kernel at each m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This is incompatible
with the two independent real phase components of the prescribed plane
response.

For a circle of radius R>0, K=1/R and L=2 pi R, so the curvature bound
holds automatically. Its leading equation reduces to

    a''+[1/(4R^2)+R(m+1)(m+2)Lambda/(3 sin alpha)]a=0.

All walls and hidden fluid components remain those of the original pair.
No equality in a hidden common-fluid component, extension of the physical
PDE through material, analytic boundary, material nonresonance, simple
spectrum, global symmetry, or finite hidden-interface geometry is assumed.
Planarity, positive curvature, the curvature bound, and the wall-jet
conditions are additional local hypotheses. The result is a subclass
exclusion; general X, CB, and SC uniqueness are not asserted.. Proof:
# Planar third-angle phase obstruction: candidate v3

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. There is no accepted fact_id for this result.
The current TASK reserves submissions to a main-assigned turn; this file
does not itself request or confer a turn.

The complete statement is in planar_third_angle_statement_v3.md. All
notations below are those of that statement. This proof does not use the
unverified orthogonal-loop candidate or rational-recurrence draft as a
predecessor. Its local polynomial calculation and its phase-rank argument
are written independently here.

## 1. The actual common jets and their finite order

The external source keys CWGLS2012, HunterPDE2 and HunterPDE4 refer to
the complete standard statements and checked hypotheses in the appended
PDE source addendum. They supply outgoing uniqueness, harmonic
analyticity/continuation, and own-wall elliptic regularity, respectively.
All new compatibility and finite-order calculations are written here.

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

where a is smooth, periodic, and not identically zero. Write
zeta=sin alpha=sqrt(3)/2 and eta=cos(3 alpha), so cos alpha=-eta/2.
Put

    l_1=(1,0), l_2=(cos alpha,sin alpha),
    n_1=(0,1), n_2=(-sin alpha,cos alpha),
    sigma=cos(m alpha) in {1,-1}.

The wall expansions are

    f_1=c rho^2/2+beta_1 rho^3/6+lambda_1 rho^4/24+O(rho^5),
    f_2=eta c rho^2/2+beta_2 rho^3/6+lambda_2 rho^4/24+O(rho^5).

All coefficients may depend smoothly and periodically on s.

The next equation is Delta_xy W_(m+1)=0. The degree m+1 boundary
values are -mc a/2 and -m sigma eta c a/2. Since
sin((m+1)alpha) is nonzero, they determine the harmonic polynomial

    W_(m+1)=a S,
    S=(mc/2)[-C_(m+1)-eta sqrt(3) H_(m+1)].           (2)

In particular S(l_2)=eta sigma S(l_1). This exact identity, also
valid after every s-derivative, is the relevant consequence of the
matched second-wall-jet condition.

At degree m, (1) gives

    Delta_xy W_(m+2)=-J H_m,
    J=a''+(K^2/4+k^2)a.

The general solution compatible with the walls at degree m+2 is

    W_(m+2)=-J r^2 H_m/[4(m+1)]+a T,                 (3)

where r^2=x^2+y^2 and T is the unique harmonic homogeneous polynomial
of degree m+2 with

    T(l_1)=t_1, T(l_2)=sigma t_2,
    t_1=-m beta_1/6+eta sqrt(3)m(m+1)c^2/4,
    t_2=-m beta_2/6-eta sqrt(3)m(m+1)c^2/4.           (4)

Here is the boundary calculation for (4). The normal derivatives
of S at the two rays are

    partial_(n_1) S(l_1)=-eta sqrt(3)m(m+1)c/2,
    partial_(n_2) S(l_2)=sigma sqrt(3)m(m+1)c/2.

The degree m+2 wall equation subtracts m beta_j a/6, with the
factor sigma at the second ray, and also subtracts half the second
wall coefficient times a partial_(n_j)S(l_j).
The second normal derivative of H_m is zero on either zero ray,
so no quadratic substitution of W_m contributes. The particular
term r^2 H_m vanishes at both rays. Since sin((m+2)alpha) is nonzero,
these data uniquely determine T. Explicitly,

    T=t_1 C_(m+2)+J_1 H_(m+2),
    J_1=(t_2-t_1 cos(2alpha))/sin(2alpha).
    
We will also use

    J_2=(t_2 cos(2alpha)-t_1)/sin(2alpha),
    partial_(n_1) T(l_1)=(m+2)J_1,
    partial_(n_2) T(l_2)=(m+2)sigma J_2,
    J_2-J_1=eta sqrt(3)(t_1+t_2),
    t_1+t_2=-m(beta_1+beta_2)/6.                     (5)

These identities follow by substituting cos(2alpha)=-1/2 and
sin(2alpha)=-eta sqrt(3)/2 in the two displayed definitions.

## 3. The first resonant equation at degree m+3

Put

    B=K a''+K'a'+(K^3+K'')a/4, V=K^2/4+k^2.

Expanding h^-2=1-2Kx+O(r^2), h_s=K'x, h_ss=K''x in (1), the
degree m+1 equation is exactly

    Delta_xy W_(m+3)=2B xH_m-(a S)''-V a S.          (6)

The degree-one correction to the longitudinal second derivative
is -2Kx a''H_m, to the first derivative is -2K'x a'H_m, and to
the multiplication coefficient is -(K^3+K'')x aH_m/2.
Their negatives give 2B xH_m. The h_s^2 term has normal degree
two and cannot contribute. No term involving W_(m+2) contributes
to the right side at degree m+1, since all terms other than
Delta_xy preserve or raise normal degree.

A particular solution of (6) is

    P=B[r^2 H_(m+1)/(4(m+2))+r^4 H_(m-1)/(8(m+1))]
           -r^2[(a S)''+V a S]/[4(m+2)].            (7)

To check it, use
2xH_m=H_(m+1)+r^2H_(m-1),
Delta_xy(r^2H_(m+1))=4(m+2)H_(m+1), and
Delta_xy(r^4H_(m-1))=8(m+1)r^2H_(m-1).
The polynomial (aS)''+VaS is harmonic and homogeneous of degree
m+1, so the last term also has the required Laplacian.

The last term in (7) has zero ray-value difference
P(l_2)-eta sigma P(l_1), because S(l_2)=eta sigma S(l_1)
and this identity survives the s-derivatives. The remaining terms
therefore give

    P(l_2)-eta sigma P(l_1)
        =B sigma zeta m/[8(m+1)(m+2)].               (8)

Indeed H_(m+1)(l_2)=sigma zeta, H_(m-1)(l_2)=-sigma zeta,
and both are zero at l_1.

We now compute the same ray-value difference forced by the walls.
Write c_1=c and c_2=eta c, and put sigma_1=1, sigma_2=sigma.
The full degree m+3 zero-wall substitution gives the required
values b_j=W_(m+3)(l_j):

    b_j= -lambda_j a m sigma_j/24
         -(beta_j/6)a partial_(n_j)S(l_j)
         -(c_j/2)partial_(n_j)W_(m+2)(l_j)
         -(c_j^2/8)a partial_(n_j)^2 S(l_j)
         -(c_j^3/48)a partial_(n_j)^3 H_m(l_j).       (9)

This list includes every possible term at this degree. A first
shift of W_m uses the fourth wall coefficient. Its second shift
could use c_j beta_j, but partial_(n_j)^2 H_m(l_j)=0.
Its third shift uses c_j^3. A first shift of W_(m+1) uses beta_j
and its second uses c_j^2; a first shift of W_(m+2) uses c_j.
All further shifts have larger normal degree. Taylor coefficients
1/2!, 1/3! give precisely the denominators in (9).

Divide b_2-eta sigma b_1 by sigma. The radial term in (3) contributes
zero to this difference, since its normal derivative at l_j equals
-J m sigma_j/[4(m+1)] and c_2=eta c_1. The sum of the two last
terms of (9) contributes zero as well: harmonicity gives

    partial_(n_j)^2 S(l_j)=m^2(m+1)sigma_j c_j/2,
    partial_(n_j)^3 H_m(l_j)=-m(m-1)(m-2)sigma_j,

so their normalized coefficients are a common factor times c_j^3,
and c_2^3-eta c_1^3=0.

The first term of (9) contributes
-m(lambda_2-eta lambda_1)a/24. The term with beta_j contributes

    -sqrt(3)m(m+1)c(beta_1+beta_2)a/12.

By (5), the harmonic T part of the c_j term contributes

    -(m+2)eta c(J_2-J_1)a/2
       =sqrt(3)m(m+2)c(beta_1+beta_2)a/12.

Combining all contributions proves

    b_2-eta sigma b_1=-m sigma Lambda a/24,
    Lambda=lambda_2-eta lambda_1
                         -2sqrt(3)c(beta_1+beta_2). (10)

At degree m+3, harmonic corrections have the form
B_1(s)C_(m+3)+B_2(s)H_(m+3). Since
sin((m+3)alpha)=0 and cos((m+3)alpha)=eta sigma,
they can attain both required values only if
b_2-eta sigma b_1=P(l_2)-eta sigma P(l_1).
Equating (8) and (10), and using m>0 and zeta>0, yields

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).                    (11)

Thus the k^2 terms and the variable second-jet derivatives cancel
from this necessary resonance through a specific ray-value identity;
they were not omitted from the PDE or from the wall expansions.

Finally put A=K^(1/2)a. Expanding (K a')' for a=K^-1/2 A and
dividing by K^1/2 changes (11) into

    A''+[Q+c_m Lambda/K]A=0,
    Q=[K^2-(log K)'']/4.                            (12)

The term from (K a')' is
A''-[K''/(2K)-K'^2/(4K^2)]A; adding (K^3+K'')a/4 gives
exactly Q. The transformation is real, smooth and periodic because
K>0.

This calculation holds for every possible m=3,6,9,... and for
every nonzero real phase projection with its own least degree.
It is only a necessary condition for actual one-sided jets, not
a sufficiency or reconstruction theorem for arbitrary amplitudes.

## 4. Periodicity, ordering, and the physical phase contradiction

Assume Lambda<=0 and Q<(2 pi/L)^2. Put mu=(2 pi/L)^2. For a fixed m,
consider any nonzero real L-periodic solution A of (12). Its potential
V_m=Q+c_m Lambda/K obeys V_m<=Q<mu. We first show that A has no zero.

If A and A' vanished together, uniqueness for the scalar ODE would give
A=0. Thus every zero is simple. The zeros cannot accumulate on the
compact parameter circle, since an accumulation would force both A
and A' to vanish. Because each simple zero changes sign, a nonzero
periodic solution having any zeros has at least two. Among its
consecutive nodal intervals choose one of length ell<=L/2. Integration
of (12) on this interval, whose endpoint values are zero, gives

    integral |A'|^2=integral V_m A^2<mu integral A^2.  (13)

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
section on C. Repeating (1)--(12) for its common jet gives a nonzero
periodic solution at n, contrary to the uniqueness of the permitted
degree. This proves F_1 and F_2 cannot be identical.

No material or hidden-fluid eigenspace was assumed simple. The real
dimension bound was proved for the necessary periodic jet equation
and its leading-order filtration. Every possible leading degree was
included. A single real local field is not asserted to be impossible
whenever Lambda is strictly negative; the contradiction uses the
actual two independent phase components.

For a circle of radius R, K=1/R, Q=1/(4R^2), and L=2 pi R. The bound
Q<(2 pi/L)^2 becomes 1/(4R^2)<1/R^2 and is automatic. Dividing (11) by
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
symmetry is required. The matched second coefficients and the third and
fourth coefficients may vary with s, and all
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
planar-curvature and matched-wall-jet hypotheses are not a simple-spectrum or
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

# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json.
codex
I’ll use the sequential verification, reference-checking, and report-synthesis skills in that order, then write the verdict to the requested JSON path. All mathematical checks will use text-only reasoning.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 本阶段持久指导

用户明确执行 materials/task_packet/TASK.md。必须先完整读取该文件及 RESEARCH_REVIEW.md、SOURCE_MAP.json；这些具体指令优先于默认无期限探索/反例搜索/自动补满 helper 的建议。

2026-10-10T15:43:52Z 主会话再次明确收到 “Read AGENTS.md and begin.”，现已开始本项目既定阶段，不重置 T0。

- UNIQUENESS_ONLY：固定单位平面波、原完整 CB 对、全部相位/源/壁/隐藏流体/共振重数。一般 CB 与 SC 未解决，不能用特殊几何替换。
- 只用本项目材料；材料不足时写 ops 的补充请求到 OPS_REQUEST.md，含基线原路径。不要扫描其他项目/归档/host 私有目录。完整已载入清单在 materials/INDEX.md。
- 两位作者 max、max2 分别推进 N/X，正式任务由 main 依据执行包第 6 节派发；ops 不代替 main 分配数学。至多 main + 两位作者 + 一次 verifier，合计 4 个 Pharos 模型任务。main 活跃期间开 helper/reviewer 前先核验空槽。
- 同一时刻至多一个 fact_submit。main 明确分配提交时段；其他作者保存候选排队。提交者等待 verifier 时仍占作者槽。没有 Pharos permit API。把此约定写入每份 TASK。
- 模型按已配置 gpt-6-astra 运行：main ultra，两位作者 max，verifier/helper 继承 max。只报告配置名，不声称知道未验证的后台身份。
- T0=2026-10-10T15:39:33+00:00；作者探索截止=2026-10-11T00:39:33+00:00；硬截止=2026-10-11T03:39:33+00:00；停止开新长轮时间=2026-10-10T23:39:33+00:00。使用真实 clock，恢复不重置。约 30 分钟控制节拍、4 小时宏观审查。无最低耗时；有证据表明无有价值下一箭头可提前进入收尾。
- 在真实 create_goal 中建立本项目唯一 Goal；不建立第二项目 Goal。阶段终点是用户预先暂停指令：用真实 update_goal paused，读回状态；主目标未解决时不标 complete。不得自动续开 epoch。
- 旧引理按真正承重需要作实际 fact_submit；accepted=true、非空真实 fact_id、无 write_error，再 fact_get(with_proof=true) 回读；保存 submit 响应 verify_log、trace 和递归前件。来源/报告/意见不自动成为 fact。
- 冻结实际承重候选后，两位新会话非作者分别重建，互不先读另一份 verdict 或作者有利评语。必须保留新命题准确范围与第一未证箭头。内部 text acceptance、独立审查、形式化、专家终审分开登记。
- 最终在项目 delivery/ 保存 TASK 第 9 节的完整产物（RESULT、STATEMENT、PROOF、STATE_DELTA、DEPENDENCY_GRAPH、INPUT_SNAPSHOT、ENVIRONMENT、ROUTES、报告、审查与 checkpoint）。一般 CB/SC 未闭合用 CHECKPOINT / UNRESOLVED，未形式化写 NOT_FORMALIZED；不得伪造 fact_id 或专家审核。
- 当成果与审查收尾完成，保存 FINAL_READY.json（实际结果与文件路径），暂停本轮 Goal。ops 会执行完整停止、Git 归档、推送新分支和远端逐文件回读。main 不自行操作 Git 远端，不自行访问归档 worktree，不覆盖 protected control/canonical/C064/原分叉/PR91。

## human-closed

2026-10-10T16:32Z ops enforcement: native /root/standard_source_audit must be cancelled with the actual cancellation tool and the exception recorded. Its notes, if any, are advice only. All replacement helpers use pharos sub with project actor/log ownership and a real four-model-cap check; native built-in helpers are outside the required OS actor accounting. This changes operations, not the mathematics.

2026-10-10T16:35Z ops follow-up: save actual targeted agent-list/status readback including descendants and the start/interrupt exception. The interrupted helper cannot be either required fresh final reviewer. Do not inspect or stop unrelated external conversations; all continuing helper work uses project-owned pharos sub.

2026-10-10T16:39Z ops full audit: record BOTH built-in exceptions, /root/material_audit (spawn 15:44:23Z, completed in the real 16:33:05Z list readback) and /root/standard_source_audit (interrupted). Both are advice/source work only and neither counts toward either fresh final review. Do not recreate either with built-ins. Ops will archive sanitized control-event evidence.

2026-10-10T16:22Z ops evidence instruction: fact 4438cebb4584682f has an acceptance/binding check but empty external_refs. Its frozen review/dependency packet must add exact standard statements, primary-source locations and hypothesis checks for the joint spectral theorem, Radon–Nikodym theorem and polynomial density (TASK §8.2). Do not alter the accepted fact silently. Ops inspection is not an independent mathematical verdict, novelty judgment or CB coverage result.

原固定族、二阶匹配、新半径/模态/供体、环面/材料管改造、近根与目标反例构造全部 human-closed（TASK 第 0 节）。候选引理的最小逻辑反检验只能服务证明审查。

## Papers the expert named

用户未在聊天中指定新论文。执行包提到的文献仅为线索；实际承重引用要读取指定版本全文并核对量词。已有历史材料不阻碍开始新数学工作，不要重验全部 133 轮作为先决条件。

## Do not cite / superseded

T038 review_packet001 的半径绑定已被 packet002 修正；不能用旧版本支持原固定族结论。历史 workflow/CHATBOX_HANDOFF 只作为旧状态，不能恢复旧任务或改变本轮 UNIQUENESS_ONLY。

文献版本核对（main，2026-10-10）：Genqian Liu arXiv:1610.03237 当前 v8 已撤回，作者注明主定理证明有缺口。旧 v7 不能作为一般唯一性的前件，仅供审查错误机制。当前页面保存在 literature/papers/1610.03237v8-withdrawal.html。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "rg -n -C 2 '\"(X|CB|SC|FF4)\"|one-sided|complete boundary' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The exposed intersection gives a valid route to common boundary jets: the connected local common-fluid sector lies in \(E\), where the fields agree. I’m now checking the tube equation and each wall substitution leading to the claimed ODE.
codex
The tube equation and wall substitutions through degree \(m+2\) check out. The matched second derivatives give the cancellation used at the next degree. I’m checking that resonant compatibility equation and the periodic-kernel argument next.
codex
The calculation gives the stated coefficient \(c_m=(m+1)(m+2)/(3\sin\alpha)\), and the periodic ODE argument checks out. The phase contradiction still depends on the finite boundary-order lemma in Section 5; I’m checking its integral identities and dyadic estimate now.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

codex
The finite boundary-order argument checks out, including the boundary-flux sign and the polynomial lower bound. I found no mathematical error in the written derivation. I’m now verifying the cited PDE theorems against their primary sources, starting with the required arXiv theorem searches.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Chandler-Wilde Graham Langdon Spence 2012 Lemma 2.5 outgoing C2 Helmholtz solution uniform far-field expansion exp(ikr) u_infinity/r O(r^-2) ...
web search: 
web search: Hunter Corollary 2.11 harmonic functions connected open set derivatives every order one point equal throughout ...
web search: 
web search: 'Theorem 4.28'
web search: 
web search: 
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The primary sources confirm the cited PDE results. Hunter’s Theorem 4.28 is the interior estimate and 4.31 is the boundary estimate, consistent with their use here. I’m completing the scope and prohibition checks before writing the report.
web search: 
web search: Hunter Theorem 4.28 uniformly elliptic divergence form aij C^(k+1) f Hk weak u H1 H^(k+2) every compactly contained subdomain estimate L2 u
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..45135cd935455bc58cb58074d54ae6e1ffc12e01
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..45135cd935455bc58cb58074d54ae6e1ffc12e01
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..45135cd935455bc58cb58074d54ae6e1ffc12e01
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..45135cd935455bc58cb58074d54ae6e1ffc12e01
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
131,465
{
  "verification_report": {
    "summary": "The proof is correct for the stated subclass. All sections were checked sequentially by text-only reasoning. Section 1 obtains equality only in E, uses transversality and exposure to identify the two smooth one-sided boundary jets, and establishes independence of the real phase projections from the prescribed plane-wave asymptotic. Sections 2–3 correctly derive the conjugated tube operator, the harmonic sections through degree m+2, and every wall-substitution contribution at degree m+3. The matched second jets cancel the longitudinal derivatives of the next section and the radial particular solution; the remaining compatibility condition has exactly the stated Lambda and coefficient c_m. The substitution A=K^(1/2)a gives the stated Q. These calculations require neither the curvature bound nor the sign of Lambda. Section 4 correctly excludes zeros of a nontrivial real periodic solution using a nodal interval of length at most L/2. This proves the one-dimensional kernel bound. The positive integral of Q excludes Lambda identically zero, and the integrated Wronskian excludes two distinct admissible degrees when Lambda is nonpositive and nonzero. Cancelling the complex phase of the leading coefficient then forces a nontrivial real physical component to have a higher admissible degree, yielding the contradiction. Section 5 supplies the needed finite boundary-order result: the weighted identities have the correct boundary sign, the shifted centers ensure its nonnegativity, and the weight comparisons and dyadic iteration give a polynomial lower bound incompatible with a zero full Taylor jet. The harmonic lift correctly transfers this result to Helmholtz solutions. The circular specialization and the stated restriction of scope follow. Required arXiv theorem searches did not identify the exact cited sources; primary-source web checks confirmed outgoing asymptotics and Rellich uniqueness in [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), harmonic analyticity and continuation in [Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and interior and boundary regularity in [Hunter, Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball application, harmonic lifts, and smooth truncated-domain regularity bootstrap, respectively. No hidden-component equality, continuation through material, spectral simplicity, unproved predecessor, or hard-prohibition violation is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
