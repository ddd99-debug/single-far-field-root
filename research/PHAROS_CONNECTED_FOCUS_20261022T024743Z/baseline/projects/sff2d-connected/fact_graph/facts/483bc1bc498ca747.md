---
fact_id: 483bc1bc498ca747
problem_id: sff2d-connected
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "MHP2011Accepted", "authors": ["Andrea Moiola", "Ralf Hiptmair", "Ilaria Perugia"], "title": "Vekua theory for the Helmholtz operator", "year": 2011, "doi": "10.1007/s00033-011-0142-3", "cited_for": "Two-dimensional Vekua kernel convention and proof technique. The exact source statement and domain hypotheses are given in proof section 9. The boundary-vertex S_K Helmholtz-to-harmonic property is proved inside this unit, not inferred from the paper's interior-basepoint theorem. No Sobolev estimate or nonlinear inverse is invoked.", "grounding": "Targeted search_arxiv_theorems query returned three unrelated results, not an outage. Primary accepted PDF and complete Theorem 2.5 proof read directly. Public Springer DOI metadata checked; no arXiv identifier asserted.", "paper_id": "MHP2011Accepted", "pdf_sha256": "4d39f229159aaa950d19b8771f509971efa9aada0d72bc6c0f192c9cd7ddfca0", "theorem_id": "Definitions 2.3-2.4; Theorem 2.5(i)-(iii); Remark 2.7", "url": "https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf", "version": "Accepted Version; publisher typesetting not independently compared"}]
---

## statement
Fix a real number k>0, put a=k/sqrt(2), K=k^2/4, and write
z=x+iy for (x,y) in R^2. Let B_R={x^2+y^2<R^2}. On the sector

    S={z!=0: -9pi/16<arg z<17pi/16}

use exactly the indicated continuous argument to define z^(-1/2).
Set lambda=exp(i pi/8), c=cos(pi/8), b=sin(pi/8), and

    h(z)=exp(-lambda z^(-1/2)), H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(z,bar z)=sum_(m>=0) (-K)^m bar z^m H_m(z)/m!,
    q=Re W, u_epsilon=sin(ax)sin(ay)+epsilon q.          (1.1)

All primitive integrals follow the radial segment from 0 to z, with
endpoint value zero at 0. The fields are extended to the vertex by
their limits. The parameter epsilon is real.

The local wall notation is as follows. For sufficiently small R_0>0
and epsilon_*>0, Gamma_h,epsilon and Gamma_v,epsilon denote the two
complete zero walls of u_epsilon near the horizontal and vertical
axes, including both signs of each axis parameter and the vertex.
Write them as y=g_h,epsilon(x) and x=g_v,epsilon(y). Their existence
and the properties stated below are part of the proposition. For
0<R<R_0 and |epsilon|<epsilon_* set

    H_h,epsilon=B_R intersect {y>g_h,epsilon(x)},
    H_v,epsilon=B_R intersect {x>g_v,epsilon(y)}.

Take R_0 small enough that both closed fluid halves, apart from their
artificial outer circles, lie in S union {0}. At epsilon=0 these are
the whole upper and right half-disks. Their common open overlap is
retained. Smoothness on a closed fluid half means smoothness up to
its entire wall and vertex on every smaller truncation; no regularity
condition is imposed at the artificial outer circle. A compatible pair
agrees on its entire open overlap. It therefore defines one function
on the union, with common one-sided vertex jets.

Let v_0 be any real-valued real-analytic solution of
(Delta+k^2)v_0=0 on a neighborhood of 0, vanishing on both full
axes there and having exact vanishing order four. Shrink R within
that neighborhood when needed. Define

    L=(partial_x^3 partial_y v_0)(0)/(6a^2),
    R_h(t)=partial_y v_0(t,0)/(a sin(at)),
    R_v(t)=partial_x v_0(0,t)/(a sin(at)).                 (1.2)

The quotients have their removable analytic values at zero and their
holomorphic continuations near zero. In particular their values at
ir below use these continuations.

Here are definitions for the exact obstruction. For a real or complex
parameter eta, on a radial trace f define

    T_eta f(r)=f(r)+sum_(m>=1) (-eta)^m r^(2m)/[m!(m-1)!]
                         integral_0^1 (1-t)^(m-1)f(tr)dt,
    S_eta f(r)=f(r)+sum_(m>=1) eta^m r^(2m)/[m!(m-1)!]
                         integral_0^1 t^(m-1)(1-t)^(m-1)f(tr)dt.

On planar functions replace r^(2m) by (x^2+y^2)^m and f(tr)
by f(tx,ty). On holomorphic traces use the same radial integrals and
replace r by the complex argument. For an even analytic multiplier A
write A_i(r)=A(ir) and C_eta[A]=S_eta composed with multiplication
by A composed with T_eta. Put

    nu=exp(-3i pi/8)=b-ic,
    F_d(r)=exp(-d/sqrt(r)), r>0,
    G(r)=Re F_lambda(r)+Re F_nu(r)
        =exp(-c/sqrt(r))cos(b/sqrt(r))
           +exp(-b/sqrt(r))cos(c/sqrt(r)),
    D_h(r)={C_K[R_h]-C_(-K)[(R_v)_i]}G(r),
    D_v(r)={C_K[R_v]-C_(-K)[(R_h)_i]}G(r),
    r_n=(c/(2pi n))^2, n=1,2,... .

The simultaneous chart used to define a differentiable moving-domain
branch is

    X_epsilon(s,t)=(s+g_v,epsilon(t),t+g_h,epsilon(s)).

Write p=g_h,epsilon'(s), qv=g_v,epsilon'(t), mu=1-p qv, and
use indices i,j in {1,2} for the variables (s,t). The full metric,
its inverse and the pulled-back physical Helmholtz operator are

    g_ij=[[1+p^2,p+qv],[p+qv,1+qv^2]],
    g^ij=mu^(-2)[[1+qv^2,-p-qv],[-p-qv,1+p^2]],
    L_epsilon F=mu^(-1)sum_(i,j) partial_i(mu g^ij partial_j F)+k^2 F.

An admissibly C^1 branch v_epsilon means real-valued compatible smooth
solutions on the two complete moving closed fluid halves, defined for
epsilon in an interval about zero, with v_epsilon=0 on both full
moving walls and v_epsilon at epsilon=0 equal to v_0. It satisfies
(Delta+k^2)v_epsilon=0 on both fluid interiors. After composition
with X_epsilon, the branch is C^1 in the local C-infinity topology on
both reference closed halves and their overlap. Explicitly, all
spatial derivatives on each fixed smaller closed half vary
continuously differentiably in epsilon. No flatness of the
epsilon derivative or additional fixation of its mixed vertex jets
is required.

For the normalized example define B=k/2, C=sqrt(3)k/2 and

    v_0^*=6sqrt(3)[sin(Bx)sin(Cy)-sin(Cx)sin(By)].

Write u_0=sin(ax)sin(ay), f_0=v_0^*/u_0 with its analytic removable
extension, J(X,Y)=(-Y,X), and let T_0 be the analytic primitive
grad T_0=u_0^2 J grad f_0, T_0(0)=0. The quotient w_0=T_0/u_0^3
is also interpreted by analytic removal.

Proposition (complete two-wall first-variation obstruction).
The series in (1.1) defines the stated smooth vertex-flat perturbation
q and solves (Delta+k^2)q=0 on S near zero. The walls exist, are jointly
smooth in their parameter and epsilon, and are flat perturbations of
the entire two axes. The chart X_epsilon is a local diffeomorphism
mapping both complete axes and their upper/right fluid sides to the
specified walls and sides, and it retains their actual open overlap.
The displayed full metric and operator are exact.

For every reference v_0 described above, L is real and nonzero,
v_0=a^2 L xy(x^2-y^2)+O(|z|^6), and R_h,R_v are even real-analytic.
There exist real numbers M_h,M_v such that

    R_h(t)= L t^2+M_h t^4+O(t^6),
    R_v(t)=-L t^2+M_v t^4+O(t^6),
    M_h-M_v=k^2 L/15.

The last difference is independent of the free degree-six harmonic
coefficient of v_0. The exact defects defined above satisfy

    D_h(r)=(k^2L/15)r^4 G(r)
                         +O(r^(9/2)exp(-b/sqrt(r))),
    D_v(r)=-(k^2L/15)r^4 G(r)
                         +O(r^(9/2)exp(-b/sqrt(r))).

These bounds retain both complete Vekua series; their constants may
depend on k, v_0 and the chosen radius but not on r or n. Consequently

    D_h(r_n)/[r_n^4 exp(-b/sqrt(r_n))] -> k^2L/15 !=0,
    D_v(r_n)/[r_n^4 exp(-b/sqrt(r_n))] ->-k^2L/15 !=0.

The explicit reference v_0^* has L=3k^2/4 and w_0(0)=1, so the
limits for it are respectively k^4/20 and -k^4/20.

There is no real compatible pair v_1, smooth on both complete closed
reference fluid halves, with

    (Delta+k^2)v_1=0 on both interiors,
    v_1(t,0)=R_h(t)q(t,0),
    v_1(0,t)=R_v(t)q(0,t), -R<t<R.                       (1.3)

Here the traces are those of the corresponding complete closed
half-domains. A hypothetical v_1 would give one compatible harmonic
function H=S_K v_1 on these halves. Reflection on each complete
half-domain, using the other half's trace on the internal positive
axis through the open overlap, forces D_h(r)=D_v(r)=0 for all
sufficiently small r>0, contradicting the two limits.

In particular no admissibly C^1 branch through any such v_0 exists:
its Eulerian derivative has exactly the equation and all four
half-axis traces (1.3). The same implication holds for any weaker
notion of branch that supplies a compatible smooth Eulerian
derivative and permits differentiation of the stated physical PDE
and moving boundary conditions. The statement imposes no flatness
condition on that derivative.

This is a local obstruction for the specified scalar family and
analytic exact-order-four references. It asserts no nonexistence
for isolated nonzero epsilon, nondifferentiable families, other
reference orders, or a scattering configuration.

## proof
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
opposite pairs into two complete smooth walls. They are exactly the walls used in the statement.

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
restriction on the original unknown.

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
k^4/20 and -k^4/20. This proves the proposition, including both defect limits.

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

## 9. Exact external source and dependency scope

No accepted graph result is used as a predecessor. All mathematical
ingredients needed for this proposition, including the boundary-
basepoint mapping property, are proved within this unit.

The external technique source is A. Moiola, R. Hiptmair, I. Perugia,
Vekua theory for the Helmholtz operator, ZAMP 62 (2011), 779-807,
DOI 10.1007/s00033-011-0142-3; paper identifier MHP2011Accepted,
Definitions 2.3-2.4, Theorem 2.5(i)-(iii), and Remark 2.7.
The exact retained PDF is the Accepted Version, not independently
verified publisher typesetting:
https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf
PDF SHA256:
4d39f229159aaa950d19b8771f509971efa9aada0d72bc6c0f192c9cd7ddfca0.
Its extracted text SHA256 is
31131f18d3e745f6bc7656df693883771f722fc602c9a6991afe5623a76294fc.

The precise two-dimensional source statement is as follows. Let D be
a bounded open subset of R^2, star-shaped with respect to 0, containing
a ball centered at 0 of radius rho diam(D) for some 0<rho<=1/2.
For omega>0 set eta=omega^2/4. With V_1=T_eta and V_2=S_eta as
defined in this statement, V_1 V_2 f=V_2 V_1 f=f for every continuous
complex-valued f on D. V_1 maps harmonic functions to solutions of
(Delta+omega^2)u=0, and V_2 maps these Helmholtz solutions to harmonic
functions. These are Theorem 2.5(i)-(iii), specialized to dimension
two; Definitions 2.3-2.4 give the displayed kernels. Remark 2.7
relaxes the domain shape but does not by itself settle a boundary
basepoint with only one-sided smoothness. The full proof of all three
parts was read in the exact accepted manuscript. Section 4 above
proves directly the property used at the present boundary vertex;
no inverse identity, Sobolev bound, or nonlinear range assertion
is imported as a black box.

A targeted search_arxiv_theorems query returned unrelated results,
not an outage; no arXiv identifier is claimed. The public publisher
record confirms the DOI, year, volume and pages:
https://link.springer.com/article/10.1007/s00033-011-0142-3 .
A targeted public correction search found no correction. This
records that search, not an exhaustive absence claim. The project
do-not-cite list was checked. All source-dependent terminology,
kernel conventions and endpoint assumptions have been specified.

## intuition
A compatible smooth first variation would become one harmonic function under the boundary-vertex inverse Vekua transform. Reflection across each internal positive axis forces a relation between both external half-ray traces. The universal degree-four difference of the analytic reference quotients, k^2 L/15, survives against the slower negative-axis flat exponential and dominates the complete Vekua remainder. Free degree-six harmonic coefficients and arbitrary mixed vertex jets cannot cancel it.
