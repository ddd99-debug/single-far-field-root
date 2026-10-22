# Complete first variation of the exact positive-k two-wall flat family

Worker max2, project sff2d-connected. AUTHOR PROOF, UNVERIFIED.
No fact_submit is authorized or made in this assignment.

## 1. Statement and scope

Fix k>0, a=k/sqrt(2), K=k^2/4, and write z=x+iy. On the sector

    S={z!=0: -9pi/16<arg z<17pi/16}

use the indicated continuous argument and set

    lambda=exp(i pi/8), c=cos(pi/8), b=sin(pi/8),
    h(z)=exp(-lambda z^(-1/2)),
    H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(z,bar z)=sum_(m>=0) (-K)^m bar z^m H_m(z)/m!,
    q=Re W, u_epsilon=sin(ax)sin(ay)+epsilon q.             (1.1)

All primitive integrals are radial with endpoint value zero at 0.
The parameter epsilon is not set to zero in the family; zero is its
analytic reference point for the derivative under investigation.

In a sufficiently small disk B_R, let Gamma_h,epsilon and
Gamma_v,epsilon be the two complete zero walls of u_epsilon that are
flat perturbations of the horizontal and vertical axes. Let H_h,epsilon
be the upper fluid side and H_v,epsilon the right fluid side. The actual
domain is their union, with their actual open overlap retained. At zero,

    H_h,0=B_R intersect {y>0}, H_v,0=B_R intersect {x>0}.

Smoothness on a closed half-domain always means local smoothness up to
its straight/curved wall, including the vertex; the artificial outer
circle can be shrunk. A compatible pair agrees on the entire open
overlap. In particular, its one-sided jets agree at 0.

Let v_0 be ANY real-analytic solution of (Delta+k^2)v_0=0 near 0,
vanishing on both full axes, whose exact order at 0 is four. Define the
analytic even axis quotients

    R_h(t)=partial_y v_0(t,0)/(a sin(at)),
    R_v(t)=partial_x v_0(0,t)/(a sin(at)),                  (1.2)

with their removable values at t=0. There is a nonzero real L such that

    v_0=a^2 L xy(x^2-y^2)+O(|z|^6).

**Author proposition.** There is no real compatible pair v_1, smooth on
both complete closed reference fluid halves, satisfying

    (Delta+k^2)v_1=0,
    v_1(t,0)=R_h(t)q(t,0),
    v_1(0,t)=R_v(t)q(0,t),   -R<t<R.                     (1.3)

No flatness assumption on v_1 is needed. Thus there is no C^1 family of
compatible smooth second phases v_epsilon, through this v_0, solving
the same physical Helmholtz equation and vanishing on both complete
moving zero walls of the fixed family (1.1). Here C^1 is understood in
the local C-infinity topology after the explicit pullback in Section 3;
the argument also applies whenever its derivative has the regularity
in (1.3).

The obstruction is a necessary trace identity on a complete fluid
half-domain. It does not assert that independent phases cannot exist
at isolated nonzero epsilon, or on branches without such a derivative.
It does not prove QCE, disprove QCE, construct a scattering counterexample,
or solve original single-plane-wave uniqueness. The conclusion remains
AUTHOR, pending an individually authorized native verification.

## 2. Exact scalar family and normalized reference

### 2.1 The full scalar field and all four wall halves

On S, the argument of lambda z^(-1/2) belongs to
(-13pi/32,13pi/32). Therefore its real part is at least
cos(13pi/32)|z|^(-1/2)>0. On closed subsectors containing all four axis
directions, every fixed derivative of h is bounded by a negative power
of |z| times this decaying exponential. The radial primitive bound is

    |H_m(z)| <= |z|^m exp(-c_*|z|^(-1/2))/m!,
    c_*=cos(13pi/32).

The resulting double-factorial majorant gives local uniform convergence
of W and every fixed derivative, with flat endpoint jets. Differentiating
H_m'=H_(m-1) termwise gives

    partial_z partial_barz W=-K W,
    (Delta+k^2)q=0.                                      (2.1)

The leading homogeneous term of u_epsilon is a^2xy, uniformly for
epsilon in a fixed small interval. On the part of a small circle lying
in S its four angular zeros are simple perturbations of the four axial
directions. The
angular implicit function theorem gives exactly four half-arcs; away
from their angular neighborhoods the leading term stays nonzero after
division by the radius squared. Their flat displacements join in
opposite pairs into two complete smooth walls. These are the walls in
the assignment, not newly selected curves.

Write the walls as y=g_h,epsilon(x) and x=g_v,epsilon(y). Their parameter
derivatives, and all spatial derivatives, extend flatly at 0. Indeed,
away from 0 the implicit denominator is a^2t times a function tending
uniformly to one; parameter or spatial differentiation only introduces
finite inverse powers of t multiplying exponentially flat functions.
This also proves joint smoothness in epsilon and the axis parameter
after extending the graphs by zero at the vertex.

The reflection identity h(i bar z)=overline(h(z)) and radial integration
give q(y,x)=q(x,y) exactly. In particular g_h,epsilon=g_v,epsilon on
their respective axis parameters. Put

    F_d(r)=exp(-d/sqrt(r)) for r>0,
    nu=lambda exp(-i pi/2)=exp(-3i pi/8)=b-ic.

The exact axial identities, including every term of W, will be

    q(r,0)=q(0,r)=T_K Re F_lambda(r),
    q(-r,0)=q(0,-r)=T_K Re F_nu(r),                       (2.2)

where T_K is defined in Section 4. Thus the negative halves are retained
with their slower envelope exp(-b/sqrt(r)); they are not replaced by
reflections of the positive trace in the real axis.

### 2.2 An explicit independent reference with w_0(0)=1

Choose B=k/2 and C=sqrt(3)k/2 and set

    v_0=6sqrt(3)[sin(Bx)sin(Cy)-sin(Cx)sin(By)].           (2.3)

Since B^2+C^2=k^2, each summand solves the same Helmholtz equation.
It vanishes on both full axes. Its quadratic terms cancel, and

    L=3k^2/4=3a^2/2,
    v_0=a^2 L xy(x^2-y^2)+O(|z|^6).

It is independent of u_0, whose exact order is two. Its horizontal
quotient is

    R_h(t)=6sqrt(3)[C sin(Bt)-B sin(Ct)]/[a sin(at)],
    R_v(t)=-R_h(t),
    R_h(t)=L t^2+(k^4/40)t^4+O(t^6).                    (2.4)

Here is the cubic-stream sign check, without importing an unverified
normalization. The quotient f_0=v_0/u_0 is analytic and even in x and y;
both numerator and denominator divide by xy, and the remaining
denominator is a nonzero analytic unit. The equations imply
div(u_0^2 grad f_0)=0. With J(X,Y)=(-Y,X), define the analytic stream

    grad T_0=u_0^2 J grad f_0, T_0(0)=0.

Its defining vector field has zero curl. Since f_0 is even in each
variable, partial_x T_0=-u_0^2 partial_y f_0 is divisible by x^2y^3;
T_0 is zero on x=0 and hence divisible by x^3y^3. Consequently
w_0=T_0/u_0^3 is analytic. From f_0=L(x^2-y^2)+O(|z|^4),

    T_0=(2La^4/3)x^3y^3+O(|z|^8),
    w_0(0)=2L/(3a^2)=1.                                 (2.5)

Thus the chosen reference has the required positive sign. The proof
below covers this reference and all analytic order-four references.

### 2.3 The universal coefficient difference

Analyticity, the Helmholtz equation and zero trace on an axis imply odd
reflection across that axis: the sum with its reflection has both zero
Cauchy data there, and all its Taylor coefficients vanish by the PDE.
Thus v_0 is odd in x and in y. Its degree-four term is the harmonic
polynomial a^2Lxy(x^2-y^2), L!=0. The next degree is six. Since

    Delta[|z|^2 H_4]=20 H_4

for a homogeneous harmonic polynomial H_4 of degree four, the complete
degree-six term is

    -(k^2/20)|z|^2 a^2Lxy(x^2-y^2)
      +D xy(3x^4-10x^2y^2+3y^4),                        (2.6)

for some real D. The displayed polynomial multiplying D is the entire
odd-in-both-variables degree-six harmonic freedom. Expanding (1.2),
using a sin(at)=a^2t[1-k^2t^2/12+O(t^4)], gives

    R_h(t)= L t^2+M_h t^4+O(t^6),
    R_v(t)=-L t^2+M_v t^4+O(t^6),
    M_h= k^2L/30+3D/a^2,
    M_v=-k^2L/30+3D/a^2,
    M_h-M_v=k^2L/15 !=0.                                (2.7)

The free sixth-order harmonic coefficient cancels in the difference.
This is why the obstruction has the stated scope over every order-four
analytic reference, not just the separated example (2.3).

## 3. Wall motion, Eulerian derivative and complete pullback

Choose the normal into the upper fluid half to be upward on the
horizontal axis and the normal into the right fluid half to be
rightward on the vertical axis. These choices apply on both positive
and negative halves; they point into the common overlap on the positive
halves, while the negative halves remain one-sided external boundaries.
At epsilon=0 the graph velocities are

    zeta_h(t)=partial_epsilon g_h,epsilon(t)|_0
             =-q(t,0)/(a sin(at)),
    zeta_v(t)=partial_epsilon g_v,epsilon(t)|_0
             =-q(0,t)/(a sin(at)).                       (3.1)

They extend as flat smooth functions at 0. The denominator changes
sign on each negative half-axis; (3.1) keeps that sign. Reversing a
normal changes both the normal velocity and the normal derivative and
does not change the following boundary condition.

Differentiating v_epsilon(t,g_h,epsilon(t))=0 and its vertical analogue
at every t!=0 gives exactly

    v_1(t,0)=-zeta_h(t)partial_y v_0(t,0)=R_h(t)q(t,0),
    v_1(0,t)=-zeta_v(t)partial_x v_0(0,t)=R_v(t)q(0,t).

All these traces and all their tangential derivatives tend to zero at
0. Every fixed interior point of the reference fluid union lies in the
moving union for all sufficiently small epsilon, so differentiating
the constant-coefficient physical PDE gives (Delta+k^2)v_1=0 there.

An exact simultaneous fixed-domain chart is

    X_epsilon(s,t)=(s+g_v,epsilon(t), t+g_h,epsilon(s)).    (3.2)

It maps both axes to the actual complete walls, is tangent to the
identity to every order at 0, and is a diffeomorphism after shrinking.
The upper/right half-domains and their overlap map to the prescribed
sides, as follows from the positive derivative of the corresponding
signed defining function at the axis. Any outer truncation can be
shrunk once so that every map is defined on the same halves.

For p=g_h,epsilon'(s), qv=g_v,epsilon'(t), its metric and density are

    g_ij = [[1+p^2, p+qv], [p+qv, 1+qv^2]],
    mu=1-p qv>0,
    g^ij=mu^(-2)[[1+qv^2,-p-qv],[-p-qv,1+p^2]].

The full pulled-back Helmholtz operator is

    L_epsilon F=mu^(-1)partial_i(mu g^ij partial_j F)+k^2F.

No mixed coefficient is omitted. Its first derivative, with
xi=(zeta_v(t),zeta_h(s)), is

    L'_0 F=-2(zeta_h'(s)+zeta_v'(t))F_st
             -zeta_v''(t)F_s-zeta_h''(s)F_t.             (3.3)

More generally this derivative is
-2(partial_i xi_j)F_ij-(Delta xi_j)F_j; the variation of the volume
density cancels the other first-order terms. Here div xi=0.

If V_1=partial_epsilon(v_epsilon composed with X_epsilon)|_0, then

    V_1=v_1+xi dot grad v_0,
    (Delta+k^2)V_1=2(zeta_h'+zeta_v')v_0,st
                     +zeta_v''v_0,s+zeta_h''v_0,t,
    V_1=0 on BOTH complete axes.                         (3.4)

Subtracting xi dot grad v_0 recovers exactly (1.3). Thus the
obstruction below concerns the entire differentiated moving-wall
problem and is not an artifact of neglecting a mixed coordinate term.

The natural class in (1.3) permits nonzero vertex jets. Write
A_ij=partial_x^i partial_y^j v_1(0), with the common one-sided values.
The flat axis traces give A_i0=A_0j=0, and the PDE gives
A_i,j+2=-A_i+2,j-k^2 A_ij. Iterating from either axis forces every
coefficient with an even index to vanish. The remaining odd-odd mixed
jets, starting with A_11, are not forced to vanish by these recursions.
Thus the formal jets are odd in both variables, but need not be flat.
If one additionally fixes ALL reference
jets of v_epsilon under the C^1 pullback, differentiation forces every
jet of v_1 to vanish, since X_epsilon-Id is flat. Fixing only order and
the leading normalization does not have this consequence. No such
extra normalization is used in the nonexistence proof.

## 4. Exact harmonic reduction, valid with the vertex on the boundary

For a real or complex parameter eta define radial operators, acting
on a ray parameter r, by the complete convergent series

    T_eta f(r)=f(r)+sum_(m>=1) (-eta)^m r^(2m)/[m!(m-1)!]
                         integral_0^1 (1-t)^(m-1) f(tr)dt,

    S_eta f(r)=f(r)+sum_(m>=1) eta^m r^(2m)/[m!(m-1)!]
                         integral_0^1 t^(m-1)(1-t)^(m-1)f(tr)dt.
                                                               (4.1)

For functions of (x,y), replace r^(2m) by (x^2+y^2)^m and f(tr) by
f(tx,ty). These are radial integrations along actual domain segments;
they neither extend a field to the missing quadrant nor replace the
physical Euclidean operator by a higher-dimensional radial one.

The operators are the two-dimensional Vekua transform and its inverse.
The particular property needed here is proved directly next, so that
an interior-basepoint hypothesis is not smuggled into the present
boundary-vertex application. We do not need to assume a full-disk
analytic extension of v_1 or to invoke the inverse identity as a
black box.

Let E=x partial_x+y partial_y and, for j>=1, define

    (E+j)^(-1)f(x,y)=integral_0^1 t^(j-1)f(tx,ty)dt.

The identity (E+j)(E+j)^(-1)f=f follows by integrating
partial_t[t^j f(tx,ty)], with zero lower endpoint. Put B_0=I and

    B_m(E)=1/[m!(E+m)(E+m+1)...(E+2m-1)], m>=1.

Repeated integration, or induction integrating the beta kernel, gives

    B_m(E)f=1/[m!(m-1)!]
                  integral_0^1 t^(m-1)(1-t)^(m-1)f(tx,ty)dt.

It follows directly that

    Delta B_m(E)f=B_m(E+2)Delta f,
    (m+1)(E+m+1)B_(m+1)(E)=B_m(E+2).                     (4.2)

For clarity, the second identity for m>=1 follows by integrating
the derivative of t^(m+1)(1-t)^m f(tx,ty): its endpoint terms vanish,
and (E+m+1) acting on that beta integral leaves
m integral_0^1 t^(m+1)(1-t)^(m-1)f(tx,ty)dt. The factorials give
exactly B_m(E+2). For m=0 the same operation has its endpoint value
f(x,y), giving (E+1)B_1=I. The first identity follows by differentiating
f(tx,ty) twice and retaining its factor t^2.

For a C-infinity function on a closed reference half-domain these
integrals and the series can be differentiated any fixed number of
times, by factorial majorants. The half-domain's radial segments lie
in its closure; the endpoint smoothness justifies all endpoint terms.
In two dimensions the product rule gives

    Delta[r^(2m)F]=r^(2m)Delta F
                       +4m r^(2m-2)(E+m)F.

If (Delta+4K)v=0, the Laplacian of S_K v is therefore

    sum_(m>=0) -4K^(m+1)r^(2m)B_m(E+2)v
      +sum_(m>=1)4mK^m r^(2m-2)(E+m)B_m(E)v=0,           (4.3)

by shifting the second sum and using (4.2). Hence

    H=S_K v_1 is harmonic on each half-domain.            (4.4)

Compatibility on the overlap is preserved: the whole radial segment
of a point in the overlap is in that overlap. The two harmonic
restrictions therefore give one H on the reference three-sector union.

Finally the radial formula for the primitives in (1.1) is

    H_m(z)=z^m/(m-1)! integral_0^1(1-t)^(m-1)h(tz)dt.

Multiplying by bar z^m proves q=T_K Re h, including the entire series.
This proves (2.2) without replacing W by its leading exponential.

## 5. Exact complete-half-domain compatibility identities

For an even real-analytic function R with R(t)=O(t^2), define

    C_eta[R]=S_eta composed with multiplication by R
                      composed with T_eta,
    R_i(r)=R(ir),
    G(r)=Re F_lambda(r)+Re F_nu(r)
        =exp(-c/sqrt(r))cos(b/sqrt(r))
             +exp(-b/sqrt(r))cos(c/sqrt(r)).              (5.1)

For eta real, C_eta[R] is real on real inputs; R_i is real because
R has only even powers with real coefficients. The necessary conditions
for (1.3) are the following EXACT identities for every sufficiently
small r>0:

    [C_K[R_h]-C_(-K)[(R_v)_i]]G(r)=0,                    (5.2)
    [C_K[R_v]-C_(-K)[(R_h)_i]]G(r)=0.                    (5.3)

Here is a proof that retains the interior axes and both negative
boundary halves. In the whole upper half-disk the function

    E_h(x,y)=H(x,y)+H(-x,y)

is harmonic and even in x. On the INTERNAL positive vertical axis,

    E_h(0,y)=2P_v(y), partial_x E_h(0,y)=0,
    P_v(y)=C_K[R_v]Re F_lambda(y), y>0.

The equality of this internal trace with the vertical wall data follows
from compatibility with the entire right half-domain on the open
overlap and continuity up to its wall. It would not be justified by a
solution on a single quadrant alone.

The real analytic function P_v has a specified holomorphic continuation
to the right half-disk, namely

    p_v(z)=1/2 C_K[R_v](F_lambda+F_bar(lambda))(z),          (5.4)

where r^(2m) in (4.1) is replaced by z^(2m), all integrals remain
radial, and the square root is continuous from the positive real axis.
For |arg z|<=pi/2 the real part of each exponent coefficient is at
least b|z|^(-1/2); thus the series and integrals are holomorphic in
the open half-disk and continuous at its imaginary boundary away
from 0. The values p_v(y) are real for y>0.

The harmonic function 2Re p_v(y+ix) has the same value and zero
x-normal derivative on x=0 as E_h. Local harmonic Cauchy uniqueness
can be checked by the recurrence partial_xx=-partial_yy, which
determines all x-Taylor coefficients from these two traces. Harmonic
functions are real analytic at these interior points, so the two
functions agree locally and then throughout the connected upper
half-disk. Taking y down to 0 gives

    H(r,0)+H(-r,0)=2Re p_v(ir).                           (5.5)

The left side of (5.5), using BOTH horizontal half-axes, is exactly
C_K[R_h]G(r). Rotation of every term in (4.1) gives

    (T_K f)(ir)=T_(-K)[f(i .)](r),
    (S_K f)(ir)=S_(-K)[f(i .)](r).

Also F_lambda(ir)=F_bar(lambda)(r) and
F_bar(lambda)(ir)=F_nu(r). Since (R_v)_i is real on positive r,
the right side of (5.5) is C_(-K)[(R_v)_i]G(r). This proves (5.2),
including all integral and branch terms.

For completeness, repeat the argument in the whole right half-disk
with E_v(x,y)=H(x,y)+H(x,-y). Its INTERNAL horizontal trace comes
from the upper-half solution on the common overlap. Taking x down
to 0 uses BOTH vertical half-axes and gives (5.3). Thus the second
negative boundary is also explicitly retained. Both tests apply to the
same H; there are no independent sectorwise choices of its values.

The argument does not set any normal derivative of v_1 to zero.
Only the reflected sum E_h (respectively E_v) has zero transverse
derivative, by its definition. This is an identity for a general
solution in the complete half-domain, not the radial evenness
restriction excluded in the previous U3 construction.

## 6. Uniform estimates for every retained flat term

Let d be any of lambda, bar(lambda), nu, bar(nu), so Re d>=b>0.
For 0<t<=1,

    t^(-1/2)-1 >=(1-t)/2,
    |F_d(tr)| <= exp(-Re d/sqrt(r))
                    exp[-b(1-t)/(2sqrt(r))].             (6.1)

Writing E_d(r)=exp(-Re d/sqrt(r)), direct integration gives

    integral_0^1 (1-t)^(m-1)|F_d(tr)|dt
       <=(m-1)!(2sqrt(r)/b)^m E_d(r).                    (6.2)

The same bound holds with the additional factor t^(m-1). Summing
the ENTIRE series in (4.1) therefore gives, for fixed eta=K or -K,

    |(T_eta-I)F_d(r)|+|(S_eta-I)F_d(r)|
           <=2[exp(2|eta|r^(5/2)/b)-1]E_d(r)
           <=C r^(5/2)E_d(r).                           (6.3)

In particular |T_eta F_d(tr)|<=C E_d(tr), uniformly in 0<t<=1
after fixing a small R. If R_*(r) is any of R_h, R_v or their i-rotates,
then |R_*(tr)|<=C r^2 for 0<t<=1. Applying (6.2) to the outer S
series and multiplying the T error by R_*(r) yields

    C_eta[R_*]F_d(r)
          =R_*(r)F_d(r)+O(r^(9/2)E_d(r)).                (6.4)

The constants depend on the fixed reference, k and R, not on r or m.
The estimate is an absolute envelope estimate and does not divide
by an oscillating real part. Thus it remains valid at every zero of
a cosine and is safe to use on the sequence below. No formal
asymptotic replacement of W or truncation of its tail is being made.

## 7. Nonzero defect and proof of the proposition

By (2.7), the difference of the multiplying functions in (5.2) is

    R_h(r)-R_v(ir)=(M_h-M_v)r^4+O(r^6)
                 =(k^2L/15)r^4+O(r^6).                 (7.1)

The quadratic terms cancel, including their orientation sign. Using
(6.4) on both exponentials in G, the exact defect D_h in (5.2) obeys

    D_h(r)=(k^2L/15)r^4 G(r)
                      +O(r^(9/2)exp(-b/sqrt(r))).        (7.2)

The O(r^6) multiplier remainder is absorbed into the displayed error
on a small interval. Define

    r_n=(c/(2pi n))^2, n=1,2,... .

Then cos(c/sqrt(r_n))=1 and

    G(r_n)/exp(-b/sqrt(r_n))
         =1+O(exp(-(c-b)/sqrt(r_n))) ->1.

It follows that

    D_h(r_n)/[r_n^4 exp(-b/sqrt(r_n))] -> k^2L/15 !=0.   (7.3)

This contradicts the exact necessary identity (5.2). Likewise (5.3)
has defect D_v satisfying

    D_v(r_n)/[r_n^4 exp(-b/sqrt(r_n))] ->-k^2L/15.        (7.4)

For the normalized reference (2.3), these limits are respectively
k^4/20 and -k^4/20. This proves the author proposition.

The new actual term is the universal fourth-order difference in the
two boundary quotient multipliers, generated by the positive-k
degree-six Helmholtz recursion. The negative-half trace has the
slower flat exponential, so this term cannot be canceled by the
complete Vekua correction, which is O(r^(9/2)) at that envelope.
Every finite Taylor jet of the boundary data is zero, but the
nonzero sequence (7.3) survives: Taylor/Borel matching would miss it.

## 8. Stress tests and limitations

1. At quadratic order the condition passes: R_h~Lr^2 and R_v~-Lr^2
   have R_v(ir)~Lr^2. The obstruction first occurs at the specifically
   computed fourth-order multiplier term, not at the leading harmonic
   model. For k=0 that forced coefficient vanishes. No claim for the
   zero-frequency case is imported into k>0.

2. The free harmonic degree-six coefficient D cancels in M_h-M_v.
   Selecting a different pair B,C in the proposed separated family,
   or any other analytic order-four phase, cannot tune this defect
   away. Higher analytic coefficients enter only O(r^6).

3. Adding ANY Helmholtz solution that vanishes on the full axes to a
   hypothetical v_1 does not change either defect: the proof uses only
   the required traces and the complete-half-domain PDE. Arbitrary
   allowed mixed vertex jets therefore cannot repair the defect.

4. Individual sector solutions are not treated as matched solutions.
   The reflected sums need one smooth solution on the whole upper
   half-domain and one on the whole right half-domain, with the
   prescribed internal trace supplied by the common overlap.

5. The S operator uses the Euclidean radius and actual radial
   integration segments. Its intermediate -K in (5.2) is the algebraic
   effect of complex rotation of the one-variable trace formula. The
   physical equation always has the original positive k^2. Neither a
   negative physical frequency nor a modified wall has been selected.

6. There is no smooth first variation, so a nonlinear inverse that
   is C^1 at this reference and produces the requested phases cannot
   have the claimed range. This rules out such a differentiable
   perturbative construction, not all possible nonlinear existence
   mechanisms. A non-differentiable or isolated solution is outside
   the theorem; no implication to QCE or original uniqueness follows.

## 9. Sources, evidence level and first unpaid arrow

The retained author inputs are the exact scalar construction and
full-domain distinction in GM 12c733b695ddc235, and the prior Fermi
range obstruction in GM 61adcfbfe2a364b1. The present proof repeats
the short scalar estimates and reference computations it needs within
this unit; neither author finding is used as an accepted predecessor.
The old Fermi obstruction is motivation only and is not used in the
new contradiction. The complete Moutard advice report
literature/notes/moutard_regular_branch_matching_audit.md was read;
its single-wall interface does not supply or enter this proof.

The source coverage entries R001 (full domains/hidden fluid), R010
(actual corner jets), and R013 (actual germ scope) were retained.
They motivate scope checks, not unregistered proof premises. Searches
of the native graph found no applicable local trace-transmutation
compatibility fact. No accepted graph fact is a direct predecessor
of this self-contained AUTHOR calculation.

External technique source: A. Moiola, R. Hiptmair, I. Perugia,
*Vekua theory for the Helmholtz operator*, ZAMP 62 (2011), 779-807,
DOI 10.1007/s00033-011-0142-3, published final version,
Definitions 2.3-2.4 and Theorem 2.5(i)-(iii). The theorem states that
its explicitly defined operators V_1,V_2 are inverse on continuous
functions in its star-shaped domain, V_1 sends harmonic functions to
solutions of (Delta+omega^2)u=0, and V_2 sends those solutions to
harmonic functions. Its full proof and Remark 2.7 were read, including
the radial endpoint calculation. Our vertex is a boundary point, so
Section 4 supplies the needed extension directly with its endpoint
regularity, instead of invoking the paper's interior-origin statement.
No source result is used as an unexamined black box.

Primary final PDF:
https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf
Local exact PDF/text: downloads/Moiola_Hiptmair_Perugia_2011_Vekua.*.
The initial Matlas query returned unrelated results, not a service
error. Public primary-source search then found this final paper.
The DOI/final version was checked against ETH's institutional record
and the author's publication list. A targeted correction search found
no correction; this is a record of that search, not a claim of exhaustive
absence. No arXiv identifier was found or invented for this paper.

Progress grade: complete substantive AUTHOR obstruction to the full
linearized two-wall problem, with explicit universal coefficient,
whole-series estimate, and every required domain/trace retained.
Native correctness status remains UNVERIFIED. No fact_submit, helper,
mathematical computation, external message or changed physical input
was used.

Route worth continuing: NO for a C^1 perturbative second-phase branch
through any analytic order-four reference for this exact u_epsilon;
UNCERTAIN for isolated/nondifferentiable nonzero-epsilon phases and
for the general QCE problem.

First unpaid arrow: independent review and any individually authorized
native gate for this complete proposition. Beyond that, any attempt
to infer a nonlinear QCE conclusion must supply compactness and
parameter control strong enough to force such a differentiable
reference branch, or use an argument that does not require it.

Recommended next mathematical question: does the exact nonlinear
two-wall phase problem force a controlled differentiable limit after
normalizing an order-four phase, or can it develop a singular dependence
on epsilon that evades this linearized range obstruction? This question
is stated as future work, not silently included in the result.
