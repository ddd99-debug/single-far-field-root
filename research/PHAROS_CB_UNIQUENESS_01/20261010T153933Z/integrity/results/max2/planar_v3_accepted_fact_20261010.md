---
fact_id: 9f9202935386ed39
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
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
exclusion; general X, CB, and SC uniqueness are not asserted.

## proof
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

## intuition
At the first rational resonance, matched transverse wall curvatures cancel the additional transport terms. The remaining periodic Sturm equation has at most one real phase and at most one allowable leading order under the printed geometric signs; the actual plane response forces a second independent phase with a higher order.
