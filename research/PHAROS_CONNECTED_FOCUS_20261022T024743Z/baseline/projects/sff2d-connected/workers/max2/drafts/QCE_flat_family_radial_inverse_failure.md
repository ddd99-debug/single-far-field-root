# The exact flat positive-frequency family: a curved-wall obstruction to the smooth double-radial inverse

Worker max2, project sff2d-connected. Continuation of the U3 second-phase
assignment, 2026-10-22 Asia/Shanghai.

**AUTHOR-LEVEL, UNVERIFIED. No fact_submit is authorized or made.**

## 1. Result and its limits

For the precise scalar family in TASK.md, the Fermi five-plus-five
dimensional radial lift tested here cannot construct the required second
phase in a space of smooth invariant functions. This failure persists after keeping
the entire curved-wall metric. It is a property of the range of this
particular inverse construction, not just a missing coefficient estimate.

Both positive half-walls of the scalar field have infinitely many simple
inflection points approaching the vertex. At a wall inflection the exact
equation for a compatible smooth candidate w forces

    w_nnn = -kappa'(s) w_s.                                  (1.1)

Here s is arclength, n is signed Euclidean normal distance, and kappa is
the signed curvature for that normal. A C3 radial lift in five normal
variables would require w_nnn=0. The vertex equation, however, gives

    grad w(0)=0,  w_xy(0)=0,
    w_xx(0)+w_yy(0)=(3k^2/5) w(0).                          (1.2)

For w(0)>0 and k>0, the two inflection sequences and (1.1)-(1.2) are
incompatible with such a lift. At least one normal radial lift fails C3
at infinitely many regular wall points approaching 0.

For the specific ansatz w=w0+omega requested in TASK, where w0 is the
normalized rotated analytic example and omega is flat at 0, the required
cubic normal derivatives can be calculated to leading order. They are
nonzero on BOTH positive half-walls. In a simultaneous wall chart that
uses Fermi coordinates near those half-walls, the residual of the even
base function has a nonzero linear normal term. Its radial lift contains
a nonzero multiple of |Y| and is not C1. An exact correction must contain
a nonzero |Y|^3 term in the lifted variables and is not C3.

This is the third allowed delivery in TASK: **a specific failed
construction, with the full operator retained.** It does not prove that
an ordinary smooth compatible w fails to exist. Odd normal derivatives
are allowed in the original physical problem. A singular inverse that
retains those derivatives and proves their matching is still possible in
principle. No independent second phase, QCE countermodel, general QCE
theorem, or original scattering counterexample is claimed.

## 2. Exact family, actual domains, and the statement tested

Fix k>0 and a=k/sqrt(2). Fix a nonzero real epsilon, as small as desired,
before shrinking the disk. Use precisely the branch

    S = {z!=0 : -9pi/16 < arg z < 17pi/16},
    Lambda=exp(i pi/8)=c+i b,
    c=cos(pi/8),  b=sin(pi/8)>0,
    h(z)=exp(-Lambda z^(-1/2)).                              (2.1)

This is the TASK branch of (exp(-i pi/4)z)^(-1/2). Put

    H0=h,
    Hm(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt,  m>=1,
    W(z,bar z)=sum_(m>=0) (-k^2/4)^m bar z^m Hm(z)/m!,
    q=Re W,
    u=u_epsilon=sin(ax)sin(ay)+epsilon q.                    (2.2)

The integral paths are radial, with the flat endpoint value at 0. The
series, all its derivatives, and its Helmholtz identity are justified
below; the operator and its positive k are not changed.

In a sufficiently small disk the zero set of u consists of exactly two
complete C-infinity walls, Gamma_h and Gamma_v, flat perturbations of the
horizontal and vertical axes. Choose H_h to be the upper side of
Gamma_h, and H_v to be the right side of Gamma_v. The actual domain is

    Omega=H_h union H_v,

with its actual common overlap H_h intersection H_v. Both entire walls,
including the half-arcs adjacent to the missing quadrant, are retained.

A compatible smooth w means a real smooth function on each entire
closed fluid half-domain whose restrictions agree on the actual overlap.
Their one-sided jets at 0 consequently agree. The question is whether
such a w can satisfy w(0)>0 and

    div(u^4 grad w)=3k^2 u^4 w.                              (2.3)

Choose a smooth simultaneous wall chart X(s,t), tangent to the identity
to every order at 0, with Gamma_h={t=0}, Gamma_v={s=0}, and overlap
{s>0,t>0}. The chart can be chosen to be the Euclidean Fermi chart in a
thin conic collar of each positive half-wall:

    X(s,t)=gamma_h(s)+t N_h(s)   near t=0, s>0,
    X(s,t)=gamma_v(t)+s N_v(t)   near s=0, t>0.              (2.4)

The wall parameters in (2.4) are arclength measured from 0; the normals
point respectively upward and rightward into the overlap. The two
collars are disjoint away from 0. To construct X, use these Fermi maps
in smaller angular collars, smoothly interpolate their displacements
from the identity in slightly larger disjoint collars, and keep the
identity between the collars. The displacements and all derivatives
are flat at 0. Derivatives of the angular cutoffs introduce only finite
powers of the radius, so the resulting map remains smooth and flat
relative to the identity. Its derivative is close to the identity on
a small disk. This gives a diffeomorphism. The same construction on the
negative half-arcs gives the complete wall chart if needed. This is a
geometric coordinate extension only; no Helmholtz solution is extended
into the missing physical quadrant.

For p,qv in R^5, put r=|p| and t=|qv|. The lift tested here is

    mathcal W(p,qv)=w(X(r,t)).                              (2.5)

The different letter qv distinguishes the second five-dimensional
variable from the scalar perturbation q in (2.2).

**Precise author proposition.** For the family (2.1)-(2.2), no compatible
smooth solution of (2.3) with w(0)>0 has a C3 lift (2.5) on any product
neighborhood B_R^5 x B_R^5. In fact the failure already occurs at
regular points of the axes of the lifted overlap, arbitrarily close
to 0. In the subclass w=w0+omega with omega flat at 0 and w0 normalized
as in Section 6, the cubic normal coefficient is explicitly nonzero
on both sequences of inflection points, as in (6.6).

This proposition restricts the stated Fermi double-radial construction.
It does not quantify over every possible singular change of variables,
every conjugated unknown, or every nonsmooth lifted function space.

## 3. Source estimates and oscillating wall curvature

### 3.1 The full Vekua series and all four walls

For theta in the sector (2.1), the argument of Lambda z^(-1/2) lies
between -13pi/32 and 13pi/32. Its real part is therefore bounded below
by c_* |z|^(-1/2), with c_*=cos(13pi/32)>0. On any smaller closed
sector containing the four axial directions, every derivative of h is
bounded by a finite power of |z|^(-1) times exp(-c_* |z|^(-1/2)).

Radial integration gives

    |Hm(z)| <= |z|^m exp(-c_* |z|^(-1/2))/m!.              (3.1)

The resulting double-factorial majorant proves convergence of W.
Differentiating any fixed number of times leaves a convergent majorant
times a fixed negative power of |z| and an exponentially flat factor.
One can see this either by differentiating the primitives, Hm'=H(m-1),
or by Cauchy estimates on disks of radius proportional to |z| inside a
slightly larger sector. Thus W is smooth and flat at 0 on the closed
fluid halves. Termwise differentiation yields

    partial_z partial_barz W=-(k^2/4)W,
    (Delta+k^2)u=0.                                       (3.2)

The leading term of u is a^2 xy. On each circle, division by its radius
squared reduces the zero equation near each axial direction to a
simple angular zero of (a^2/2)sin(2theta), plus its exact unperturbed
correction and a flat perturbation. The unperturbed zero remains exactly
axial. The angular implicit-function theorem therefore gives one
flatly displaced half-arc at each of the four directions. Outside their
small angular neighborhoods the leading angular function is bounded
away from zero. There are no additional zeros after shrinking. Opposite
half-arcs join with their axial jets to give the two complete walls.
The chosen fluid union lies in S and retains the exact common overlap.

The symmetry used later is exact, including every series term:

    h(i bar z)=overline(h(z)),
    Hm(i bar z)=i^m overline(Hm(z)),
    W(i bar z,-i z)=overline(W(z,bar z)).                    (3.3)

The first identity follows from Lambda exp(-i pi/4)=bar Lambda;
the primitive identity follows by the substitution t=i bar tau in the
radial integral. The powers (-i z)^m cancel i^m in the third identity.
Thus u(y,x)=u(x,y). The positive horizontal and vertical zero arcs
are reflections of one another in x=y.

The original scalar nonextension also remains exact. On the center ray
z=r exp(i pi/4), h=exp(-r^(-1/2)) is positive real, every
bar z^m Hm(z) is real, and (3.1) along this ray gives

    W=h(1+O(r^2)).

Hence q is nonzero. An analytic extension of u at 0 would have exactly
the Taylor series of sin(ax)sin(ay), and would force q to vanish.

### 3.2 Estimates on the positive horizontal axis

For 0<=j<=3, direct differentiation gives

    h^(j)(x)=(Lambda/2)^j x^(-3j/2) h(x)(1+O(sqrt(x)))

for j>=1; the case j=0 is exact. The error here is complex and bounded
in modulus by C sqrt(x). It follows by induction: differentiating the
exponential gives Lambda x^(-3/2)/2, whereas differentiating any
algebraic prefactor loses only x^(-1), a relative factor sqrt(x).

The contribution of the full series after its m=0 term satisfies

    |d^j/dx^j [W(x,x)-h(x)]|
       <= C_j x^(2-3j/2) exp(-c/sqrt(x)),  0<=j<=3.         (3.4)

To check (3.4), differentiate x^m Hm(x). If p derivatives fall on Hm
and p<=m, use |Hm^(p)|<=x^(m-p)exp(-c/sqrt(x))/(m-p)!.
If p>m, use Hm^(p)=h^(p-m). The remaining derivatives of x^m
give its exact falling factorial. For m>=1 every resulting term has
at least two additional powers of x relative to x^(-3j/2), and the
factorials in the original series give a convergent sum. The constants
depend on the fixed derivative order and k, not on x. The same argument
gives the required mixed derivative bounds in the exponentially thin
strip around the eventual zero graph.

Write the positive horizontal wall as (x,gamma(x)). Set

    B(x)=a sin(ax)=a^2 x(1+O(x^2)),
    E(x)=exp(-c/sqrt(x)).

The zero equation has the form

    B(x)gamma(x)+epsilon q(x,0)
       +O(x gamma(x)^3)
       +epsilon[q(x,gamma(x))-q(x,0)]=0.                   (3.5)

It follows, including derivatives through order three, that

    gamma(x)=-epsilon q(x,0)/B(x)+R(x),
    |R^(j)(x)|<=C_j x^(-M_j) E(x)^2, 0<=j<=3,             (3.6)

for some finite M_j. Here epsilon is fixed and its factors are absorbed
in C_j. A detailed way to obtain the same exponential rate is first to
use the flat implicit-function estimate to bound gamma by an algebraic
factor times exp(-c_0/sqrt(x)) for any fixed c_0<c. In that thin strip,
the change in Lambda z^(-1/2) from its axial value is
O(|gamma|x^(-3/2))=o(1). All exponential factors there are consequently
bounded by a constant times E(x). Equation (3.5) then improves the
bound to |gamma|<=C x^(-1)E(x). Differentiating (3.5) one, two, and
three times gives the corresponding derivative bounds, since its
gamma derivative equals B(x)(1+o(1)). Each nonlinear remainder in
(3.5) has either two exponentially flat factors or three gamma
factors. This proves (3.6), with some finite M_j. It avoids replacing
the actual graph by its first approximation inside the equation.

Combining (3.4)-(3.6) with the derivatives of B gives

    gamma''(x)=-epsilon/(4a^2) x^(-4) E(x)
        [cos(b/sqrt(x)-pi/4)+O(sqrt(x))],

    gamma'''(x)=-epsilon/(8a^2) x^(-11/2) E(x)
        [cos(b/sqrt(x)-3pi/8)+O(sqrt(x))].                 (3.7)

All lower derivatives of x^(-1), the complete positive-k series, the
analytic sine factors, and the nonlinear displacement are included in
the errors just bounded. In particular k has not been set to zero.

### 3.3 Infinitely many simple inflections

Take the upward unit normal to the horizontal wall and let s be its
increasing arclength. Its curvature and curvature derivative are

    kappa=gamma''/(1+gamma'^2)^(3/2),
    kappa_s=gamma'''/(1+gamma'^2)^2
       -3 gamma' (gamma'')^2/(1+gamma'^2)^3.                (3.8)

Because gamma' is flat, (3.7) gives the same displayed leading
expressions for kappa and kappa_s. Let

    theta(x)=b/sqrt(x)-pi/4,
    theta_n=pi/2+n pi.

Fix eta=pi/16. On the two endpoints theta=theta_n +/- eta,
cos(theta) has opposite signs with a fixed nonzero magnitude. The
error in (3.7) tends to zero, so kappa has a zero between them for
each sufficiently large n. Throughout this interval,
cos(theta-pi/8) has one sign and magnitude at least sin(pi/16).
The formula for kappa_s therefore shows that the zero is unique
there and simple. Write its x-coordinate as x_n and its arclength
as s_n. Then

    theta(x_n)=theta_n+O(sqrt(x_n)),
    x_n ~ b^2/(n pi+3pi/4)^2,
    s_n=x_n+an exponentially flat error,

    kappa_s(s_n)=-epsilon/(8a^2)(-1)^n b
         x_n^(-11/2) E(x_n)[1+O(sqrt(x_n))] !=0.           (3.9)

The exact reflection (3.3), with the rightward normal on the vertical
wall, gives a second sequence with identical scalar curvature data.
This proves the required inflections on both actual positive walls,
not on substituted straight lines.

## 4. Exact normal jets and the vertex constraint

Off the nodal set, (2.3) is equivalent to

    u(Delta w-3k^2 w)+4 grad u dot grad w=0.                (4.1)

Smoothness extends (4.1) across the actual nodal arcs. At every regular
wall point it gives w_n=0.

Consider either positive wall with the Fermi coordinates in (2.4).
Write its arclength as s and its normal variable as n for this
calculation. Let A(s)=u_n(s,0), which is nonzero away from 0. With
T'=kappa N and N'=-kappa T, the exact metric factor is
m=1-kappa(s)n, and the Euclidean Laplacian is

    Delta=partial_nn-(kappa/m)partial_n
          +m^(-2)partial_ss+(kappa' n/m^3)partial_s.        (4.2)

Since u(s,0)=0, the Helmholtz equation at the wall gives
u_nn(s,0)=kappa A. Consequently

    u=A n[1+(kappa/2)n+O(n^2)],
    u_n/u=1/n+kappa/2+O(n),
    u_s/u=A'/A+(kappa'/2)n+O(n^2).                         (4.3)

Let g(s)=w(s,0), B_w(s)=w_nn(s,0), C_w(s)=w_nnn(s,0).
The necessary w_n=0 gives

    w=g+(B_w/2)n^2+(C_w/6)n^3+O(n^4).

Insert this expansion and (4.2)-(4.3) into

    Delta w+4[(u_n/u)w_n+m^(-2)(u_s/u)w_s]-3k^2 w=0.

The constant and linear normal coefficients are respectively

    5B_w+g''+4(A'/A)g'-3k^2 g=0,                         (4.4)

    3C_w+kappa B_w+2kappa g''
       +(8kappa A'/A+3kappa')g'=0.                       (4.5)

For clarity, the coefficient 3kappa' in (4.5) includes one kappa'
from the last term of (4.2) and two kappa' from 4u_s/u. The normal
drift is 4/n+kappa+O(n), so its linear contribution is kappa B_w.
The factor m^(-2) supplies 2kappa g'' and 8kappa(A'/A)g'. The
potential contributes -3k^2g to (4.4) and no linear term because
w_n=0. Thus no curvature, amplitude, or potential term is omitted.

At a simple inflection, kappa=0 and kappa'!=0, so (4.5) becomes

    C_w=-kappa' g'.                                       (4.6)

Now use (4.1) at the vertex. Put beta=a^2 and w_*=w(0).
The first terms of u are beta xy plus terms of order at least four,
and the flat perturbation contributes no Taylor coefficient. The
linear polynomial in (4.1) is

    4beta[y w_x(0)+x w_y(0)].

It vanishes on an open cone, and hence both first derivatives vanish.
Writing h_ij=w_ij(0), the quadratic polynomial is

    beta{[5(h_xx+h_yy)-3k^2w_*]xy
                +4h_xy(x^2+y^2)}.

Its vanishing on an open cone proves (1.2). Only actual-domain Taylor
coefficients have been compared. No equation in the missing quadrant
has been assumed.

## 5. Failure of the complete-metric radial inverse

### 5.1 The full transformed operator

Set U(s,t)=u(X(s,t)), Z(s,t)=w(X(s,t)), and

    g_ij=partial_i X dot partial_j X,
    mu=sqrt(det(g_ij)),  (g^ij)=(g_ij)^(-1).

Complete wall division gives U=s t C(s,t), with C smooth and nonzero
near the vertex on the actual halves, and C(0)=a^2. Define
rho=mu C^4. The exact equation on the overlap is

    partial_i(s^4 t^4 rho g^ij partial_j Z)
       =3k^2 s^4 t^4 rho Z.                              (5.1)

Repeated indices in (5.1)-(5.2) are summed over 1,2, with s the first
coordinate and t the second. On s,t>0 its normalized operator is

    L_epsilon Z=g^ij partial_ij Z
      +[partial_i g^ij+g^ij partial_i log(rho)
                       +4g^1j/s+4g^2j/t] partial_j Z
      -3k^2 Z.                                           (5.2)

The cross-metric terms g^12, their derivatives and both singular
cross drifts are retained. They vanish in the Fermi collars because
those particular coordinates are orthogonal there, not because they
have been discarded from (5.1)-(5.2).

For example, in the horizontal Fermi collar, with A=u_t(s,0),
the full coefficients have the expansions

    g^11=1+2kappa t+O(t^2),  g^22=1,  g^12=0,
    rho=(A/s)^4[1+kappa t+O(t^2)].

Thus a radial substitution makes their linear normal terms proportional
to |qv|. They are not smooth radial coefficients at a curved wall.
At an inflection these particular linear values vanish, but their
tangential derivatives retain kappa'; Section 6 computes the resulting
nonzero source term. Keeping the metric therefore does not make the
perturbation smooth in the proposed lifted norm.

At epsilon=0 take X to be the identity. The operator is

    L_0=partial_ss+4a cot(as)partial_s
        +partial_tt+4a cot(at)partial_t-3k^2.              (5.3)

Under s=|p|, t=|qv| the singular 4/s and 4/t drifts become the
five-dimensional radial Laplacians. The remaining drift in p is

    4[a|p|cot(a|p|)-1] (p/|p|^2) dot grad_p,

and similarly in qv. The bracket divided by |p|^2 has an even analytic
power series at 0. Thus the base lifted operator has smooth coefficients
and is uniformly elliptic on a small product of five-dimensional balls.

The proposed inverse uses this base operator on the smooth ball

    mathcal B_R={(p,qv) in R^5 x R^5: |p|^2+|qv|^2<R^2},

with O(5)xO(5)-invariant C^(m,beta_H) functions, m>=3 and
0<beta_H<1. The norm is the sum of the supremum norms of all derivatives
through order m and the beta_H Holder seminorms of the order m
derivatives, measured in the ten Cartesian variables. The intended
correction belongs to the intersection of these spaces over m and has
every derivative zero at the joint origin. The subscript beta_H is a
Holder exponent, unrelated to beta=a^2 used in Section 4.

Let G0 denote the proposed zero-Dirichlet inverse of the lifted base
operator. With Z0 the even base in Section 6 and R_epsilon=L_epsilon Z0,
the actual fixed-point equation one would try is

    Omega=-G0[R_epsilon+(L_epsilon-L_0)Omega].             (5.4)

All operators and inputs in (5.4) are first pulled to the radial
variables; no cross coefficient of L_epsilon is removed. Choosing
the boundary value Z0 makes Omega zero at the outer sphere. More
general outer boundary data do not affect the failure below. Even
granting the full base inverse and its usual C^(m-2,beta_H) to
C^(m,beta_H) estimate, the exact target equation has no positive
solution in the proposed C3 range. Section 6 also identifies a
specific input in (5.4) that is outside its source space. No failure
of an outer boundary regularity theorem is needed for this conclusion.

### 5.2 A range obstruction, not just a regularity warning

Suppose (2.5) were C3. Fix a positive horizontal arclength s_0 and
p=s_0 e_1 in R^5. Along the line qv=t e_1, the lift is

    mathcal W(s_0 e_1,t e_1)=w(X(s_0,|t|)).

It is even in t. A C3 even function has third derivative zero at 0:
the right and left third derivatives are opposite. In the Fermi
collar this forces w_nnn(s_0,0)=0. The identical argument with the
two radial variables interchanged applies to the vertical wall.

Apply this at the inflections s_n of Section 3. Equation (4.6) and
kappa'(s_n)!=0 force g_h'(s_n)=0. Since the horizontal wall is a
flat perturbation of the x-axis and grad w(0)=0,

    g_h'(s)=h_xx s+o(s).

The sequence s_n decreases to zero, so h_xx=0. The reflected vertical
sequence similarly gives h_yy=0. Equation (1.2) would now give
3k^2w_*/5=0, contrary to k>0 and w_*>0. This proves the proposition.

In particular, no perturbation argument that solves (5.1) in the
smooth O(5)xO(5)-invariant lifted class can supply the required w.
The contradiction already arises inside the closure of the actual
overlap. Adding the rest of the two complete fluid half-domains
cannot repair it.

The hypothesis checks distinguish this obstruction from a general
parity prohibition. If epsilon=0, both walls are straight and the
analytic base in Section 6 has a smooth radial lift. If the positive-k
term were absent, the last identity in (1.2) would have zero right
side; a constant w would not be excluded by this argument. Finally,
one inflection sequence alone would force only one diagonal Hessian
entry to vanish. The contradiction uses the two actual wall sequences
and the nonzero positive-frequency trace in (1.2) together.

## 6. The requested analytic base and the exact failed forcing

### 6.1 Reconstructing the base from the specified analytic example

Choose lambda=k/2 and nu=sqrt(3)k/2, so lambda^2+nu^2=k^2
and nu>lambda>0. In the rotated coordinates

    X_old=(x+y)/sqrt(2),  Y_old=(x-y)/sqrt(2),

the first component from the earlier analytic example is

    cos(k X_old)-cos(k Y_old)=-2 sin(ax)sin(ay).

Thus its real rescaling is exactly u0=sin(ax)sin(ay), as required.
Define its second component before normalization by

    V=sin(lambda X_old)sin(nu Y_old)
         -sin(nu X_old)sin(lambda Y_old),
    D=lambda nu(nu^2-lambda^2)/6>0.

This solves the same Helmholtz equation, is odd separately in x,y,
is antisymmetric under x<->y, and has leading term

    V=D xy(x^2-y^2).

Set v0=(3a^4/(2D))V and f0=v0/u0. Division is analytic because
both numerator and denominator are odd in each variable and
u0/(xy) is analytic and nonzero. Then

    f0=(3a^2/2)(x^2-y^2)+O(|(x,y)|^4),
    div(u0^2 grad f0)=u0 Delta v0-v0 Delta u0=0.

Use J(x,y)=(-y,x). Define the analytic stream T by T(0)=0 and

    grad T=u0^2 J grad f0.

The last divergence identity is exactly the integrability condition.
The stream is constant on each axis and its gradient vanishes to
second order there. Integrating its normal derivative shows that T
is divisible by the cube of each coordinate. Hence

    w0=T/u0^3

is analytic. Its leading coefficient is 1, because
J grad f0=3 grad(a^2xy)+O(|(x,y)|^3). Differentiating T=u0^3w0
gives

    J grad f0=u0 grad w0+3w0 grad u0,
    div(u0^4 grad w0)=3k^2 u0^4w0.                         (6.1)

The symmetries above imply that w0 is even in each variable and
symmetric under x<->y. Formula (1.2), now applied to u0,w0, gives

    w0=1+(3k^2/20)(x^2+y^2)+O(|(x,y)|^4).                 (6.2)

It is positive on a sufficiently small disk.

### 6.2 Flat formal compatibility does not close the lifted equation

In physical coordinates the undivided defect of w0 is exactly

    P_epsilon(w0)
      =epsilon[q(Delta w0-3k^2w0)+4 grad q dot grad w0],
    P_epsilon(w)=u(Delta w-3k^2w)+4 grad u dot grad w.       (6.3)

This is flat at 0, with all derivatives. Thus the formal Taylor jets
of w0 pass every vertex test. Dividing (6.3) by u without controlling
the actual walls would introduce singular forcing and is not a valid
smooth perturbation estimate.

In the chart of Section 2, take the even base Z0(s,t)=w0(s,t).
The physical function Z0 composed with X^(-1) differs from the original
physical w0 by a flat function. Thus allowing a flat correction to Z0
is equivalent to the requested class w0+omega, up to a flat change
already accounted for; it does not alter the required Taylor jets.

Let R_epsilon=L_epsilon Z0, using the FULL operator (5.2).
At a horizontal inflection s=s_n, Z0_t=Z0_ttt=0 by evenness.
The coefficient computation in (4.4)-(4.5), applied to this residual,
gives the exact derivative

    partial_t R_epsilon(s_n,0)
       =3kappa'(s_n) partial_s w0(s_n,0) !=0.              (6.4)

The inequality holds for all sufficiently large n by (3.9) and (6.2).
In (6.4), curvature times B_w, curvature times g'', and curvature
times A'/A are zero because the point is an actual inflection. The
remaining 3kappa' term was retained in the full calculation. The
potential has zero first normal derivative here because Z0_t=0.

Consequently the radial lift of R_epsilon has a nonzero term

    3kappa'(s_n) partial_s w0(s_n,0) |qv|

at the axis point (s_n e_1,0). It is not C1 there. It therefore does
not belong to any C^(m-2,beta_H) source space with m>=3 used by the
usual smooth lifted Schauder inverse. For m=2 a lower regularity
inverse could admit the source, but its solution cannot be promoted
to C3: the range obstruction in Section 5 is exact.

For any hypothetical genuine solution w=w0+omega with omega flat,
the wall trace obeys

    g_h'(s)=(3k^2/10)s+O(s^3)+a flat function,

and the same holds vertically. Hence (4.6) forces

    w_nnn(s_n,0)=-(3k^2/10)s_n kappa'(s_n)[1+O(s_n^2)]
                  +kappa'(s_n) times a flat function.     (6.5)

Combining (3.9), s_n=x_n+flat, and a^2=k^2/2 gives the more explicit
necessary asymptotic on each positive wall,

    w_nnn(s_n,0)=(3epsilon b/40)(-1)^n
         x_n^(-9/2) exp(-c/sqrt(x_n))
         [1+O(sqrt(x_n))] !=0.                            (6.6)

The index n is the one defined by theta_n in Section 3, and the
normal/arclength orientations are those in Section 2. These forced
derivatives are themselves flat at the vertex. Their nonzero values
at regular wall points are nevertheless fatal for the even radial
range. Replacing them by zero would erase a term required by the
exact positive-k equation.

For example, restricting the lift to qv=t e_1 at such a point gives
a term w_nnn(s_n,0)|t|^3/6. Its third derivative has unequal
one-sided limits. This is the precise loss of C3, rather than a
generic statement that curved coefficients might be inconvenient.

## 7. The inverse-square diagnostic, with its branch retained

Set psi=u^2w off the walls. Since Delta u=-k^2u,
Delta log|u|=-k^2-|grad log|u||^2. Substitution of w=u^(-2)psi
into the normalized equation gives exactly

    Delta psi-[k^2+2|grad u|^2/u^2]psi=0.                  (7.1)

The required regular branch is not merely positivity of psi. It is

    psi/u^2=w smooth on both entire closed halves,
    with the same quotient on their actual overlap.        (7.2)

In a Fermi collar, (4.3) shows

    k^2+2|grad u|^2/u^2 = 2/n^2+2kappa/n+O(1).            (7.3)

The two leading normal powers solve r(r-1)=2 and are r=2,-1.
The branch (7.2) selects the r=2 behavior with its full subsequent
coefficients, including those forced in Section 4. Selecting a
positive regular solution separately in the nodal sectors does not
impose equality of their quotient traces or normal jets.

No theorem about Friedrichs solutions is invoked here, and no claim
that all such methods fail is made. This conjugation removes the
first-order drift away from the walls but keeps a singular wall
condition. In particular it does not justify dropping the forced
odd normal coefficients identified above.

## 8. Old/new ledger, consumer, and first unpaid arrow

OLD material retained at its exact scope:

- The fixed positive k, the exact scalar h/Hm/W construction, both
  complete walls, actual overlap, and the reversible cubic-stream
  interface from author finding 12c733b695ddc235.
- The precise failures in 1db11ec7221d4f73: ordinary positive-host
  target analyticity and weighted weak gluing. Neither was promoted
  to a general QCE obstruction.
- The analytic model in the earlier Section 5, here rotated and
  rescaled and re-derived only as needed for the requested w0.
- The complete original planar fixed-k/d scattering problem, which
  this local auxiliary calculation does not change.

NEW work in this manuscript:

- An exact curved-wall normal jet calculation, including curvature,
  tangential amplitude, metric, and the positive-k potential terms.
- Full-series estimates for the SPECIFIED flat perturbation giving
  infinitely many simple inflections on both actual positive walls.
- A C3 range obstruction to the full-metric Fermi double-radial
  inverse, even without fixing w's higher formal jets.
- The actual non-C1 lifted forcing and the nonzero cubic normal
  coefficient required of any w0+flat correction.
- The exact inverse-square conjugation with its singular quotient
  matching condition explicitly retained.

No accepted QCE predecessor was used as a brick. The necessary
source identities are proved within this single author-level unit.
The fact-graph searches found no applicable accepted local matching
result. The one targeted theorem search for radial smoothness returned
irrelevant symmetry statements; no external theorem or paper is cited
as a premise. The radial C3 test is proved directly by restricting to
a line. No mathematical computation or sub-agent was used.

Route assessment: **no** for the smooth invariant double-radial inverse;
**uncertain** for the existence of an ordinary smooth compatible w.

The first unpaid arrow is now concrete: construct an inverse for the
actual operator (5.1), or for (7.1), in a class allowing the forced
odd normal jets (4.5) and (6.6), while proving one common trace and all
normal matching on both complete walls. The flatness of those jets
at 0 does not eliminate their nonzero values on the regular axes.
This is not supplied by a C-infinity radial lift or by a sectorwise
regular singular solution.

If such an ordinary smooth positive w is eventually constructed, the
stream reconstruction grad f=-J(u grad w+3w grad u), v=uf still has
to be executed on the actual domain and all QCE hypotheses verified.
No part of that missing existence step is claimed here. The U consumer
is to exclude one concrete proposed route to a local QCE countermodel
and to identify the exact boundary jets a viable replacement must
retain. The original fixed-plane-wave uniqueness problem remains open.
