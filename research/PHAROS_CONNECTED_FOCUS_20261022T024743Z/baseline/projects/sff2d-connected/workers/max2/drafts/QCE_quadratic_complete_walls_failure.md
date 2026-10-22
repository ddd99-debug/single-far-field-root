# QCE: complete quadratic nodal division and the positive-frequency stream obstruction

Worker max2, project sff2d-connected, continuation round of 2026-10-22
(Asia/Shanghai). Author-level proof attempt and precise mechanism diagnosis.
**UNVERIFIED. No fact_submit was authorized or made.**

## 1. Outcome and exact scope

The proposed quadratic mechanism passes its first test: the two COMPLETE
walls exhaust the local zero set of the quadratic real component, including
the boundary half-arcs next to the missing material sector. Division of the
second phase by the first is legitimate on both entire closed half-domains,
with the same quotient on their actual overlap. This statement uses the
complete walls, rather than just their exposed halves.

The resulting quotient equation does not provide a new independent boundary
law. Its current stream nevertheless has an additional exact structure:
it divides by u cubed. For second-phase order four, the resulting smooth
quotient is nonzero at the vertex and can be chosen positive. This gives a
reversible weighted equation, but its required smooth matching cannot be
replaced by positive weak solvability.

The natural positive-Helmholtz-host stream coordinates give a sharper obstruction:
for positive wave number, their transformed conductivity coefficient cannot
be C1 at the quadratic branch value, for ANY positive Helmholtz host. This
already occurs for explicit full-neighborhood analytic solutions satisfying
every QCE hypothesis. Thus the hoped-for ordinary analytic-coefficient
bootstrap in those stream coordinates is unavailable.

This does NOT disprove QCE. No exact positive-frequency countermodel with two
independent phases was obtained, and no proof of QCE was obtained. The
remaining obligation is an estimate for the complete coupled field/wall
problem, or for its actual inverse branches, that fills the missing sector.
No such estimate follows from the division and coordinate identities below.

The exact auxiliary question remains the following. Fix k>0. In a disk B
centered at 0, let Gamma_1 and Gamma_2 be embedded C-infinity complete arcs
through 0, transverse there. Each bounds a chosen fluid half-neighborhood
H_j. Their union Omega=H_1 union H_2 has three sectors at 0. Let complex U_j
solve (Delta+k^2)U_j=0 on H_j, be smooth up to their whole local boundary,
vanish on ALL of Gamma_j, and agree on H_1 intersection H_2. Write their
common field as U=u+i v after one constant phase rotation. Assume u has
nonzero quadratic leading homogeneous harmonic term, v has first nonzero
finite term of order n>2, the real functions u,v are independent, and every
nonzero real linear combination has finite order. Does this SAME U have a
full-neighborhood analytic extension solving the SAME Helmholtz equation?

All conclusions in this manuscript concern this local question. None
constructs obstacles with equal far fields or proves original uniqueness.

## 2. Complete wall division, without deleting any nodal branch

Choose smooth defining functions s,t for the two complete arcs, with
H_1={s>0}, H_2={t>0}. Transversality makes (s,t) a smooth coordinate chart.
Shrink to the inverse image of a square Q=(-epsilon,epsilon)^2. The actual
domain is

    Q_1={s>0},  Q_2={t>0},  Q_1 union Q_2.

The missing quadrant is {s<0,t<0}. These are only coordinates for the
division argument; the Euclidean Helmholtz operator is not replaced by a
constant-coefficient operator in s,t.

Let w be either real component. Denote its restrictions in these coordinates
by w_1,w_2. On the whole closed half-square s>=0, w_1 vanishes at s=0.
It also vanishes at t=0: for s>0 this follows by taking t down to 0 in the
ACTUAL overlap w_1=w_2, using the complete Dirichlet trace of w_2; at s=0
it follows by continuity. Consequently, for s>=0,

    w_1(s,t)=s a_1(s,t),
    a_1(s,t)=integral_0^1 partial_s w_1(lambda s,t) d lambda.

For s>0, a_1(s,0)=0, and continuity gives this also at s=0. A second
one-variable integral gives

    a_1(s,t)=t A_1(s,t),
    A_1(s,t)=integral_0^1 partial_t a_1(s,lambda t) d lambda.

Every integration path stays in the same closed half-square. Thus A_1 is
smooth on that entire closed half-square, including its t<0 part.
On t>=0, divide w_2 first by t and then by s to obtain w_2=st A_2.
On s,t>0 both quotients equal w/(st). Therefore A_1=A_2 there, and their
one-sided jets at 0 agree. No extension satisfying a PDE in the missing
quadrant has been used.

Apply this twice, obtaining

    u=st A,             v=st B.                              (2.1)

Here A,B mean the compatible functions on the two entire closed
half-squares, not arbitrary values in the missing quadrant.

The quadratic leading term of u vanishes on both tangent lines. Since it
is nonzero harmonic quadratic, these lines are perpendicular and its
expression in the linear parts of s,t is c st with c nonzero. Hence
A(0)=c is nonzero. Shrinking the square once, |A| has a positive lower
bound on BOTH closed half-squares.

It follows that the complete nearby zero set of u on the actual closed
three-sector domain is exactly

    {s=0} union {t=0}.                                      (2.2)

This includes the two exposed interior half-arcs, the two boundary
half-arcs, and the vertex. There is no additional u-nodal branch to remove.
The full inclusion Z(u) subset Z(v) therefore holds in the actual open
domain, with the corresponding trace inclusion on its boundary.

Define

    f=B/A.                                                  (2.3)

This is one smooth quotient on each entire closed half-domain, agrees on
the actual overlap, and equals v/u off the walls. Its first nonzero
homogeneous term has degree n-2. Indeed, the product of its leading term
with the nonzero degree-two term of u is the leading term of v; a
nonzero polynomial cannot disappear on multiplying by that quadratic.

In orthonormal Euclidean coordinates with the tangent lines as axes,
the leading harmonic term of v is a nonzero multiple of Im(x+i y)^n.
Vanishing also on the y-axis gives sin(n pi/2)=0, so n is even and n>=4.
Its quotient by the degree-two term is a polynomial of degree n-2.
In particular f(0)=0 and grad f(0)=0.

This proves the proposed full-zero-inclusion/division step at author
level. The use of the complete walls is explicit in the second division
on each whole half-square.

## 3. What the quotient equation actually supplies

Return to Euclidean coordinates. Subtract f times the u equation from
the equation for v=u f. On the actual domain,

    u Delta f + 2 grad u dot grad f = 0,
    div(u^2 grad f)=0.                                      (3.1)

Both identities hold smoothly through the exposed interior zero arcs,
and have one-sided limits at the boundary arcs. Away from 0 the gradient
of u on each wall is nonzero, by (2.1) and A nonzero. Thus

    partial_nu f=0 on each complete wall away from 0.         (3.2)

At the vertex (3.1) has vanishing leading coefficients; it gives no
nondegenerate pointwise boundary equation there.

Conversely, if u solves the original Helmholtz equation, f is smooth in
the stated half-domain sense, and div(u^2 grad f)=0, then on {u!=0} one
can divide by u and recover the first identity in (3.1). Continuity
extends it across all actual zero arcs, and the product rule proves
(Delta+k^2)(u f)=0. Thus the quotient formulation preserves the original
coupled problem. It does not add a third boundary law.

There is also no zero-energy conclusion. On a nodal sector truncated by
a small outer curve, integration by parts gives

    integral u^2 |grad f|^2
      = integral_outer u^2 f partial_nu f.                  (3.3)

The wall terms vanish, but the outer term is unspecified. Since u has
order 2 and f order n-2, both sides at radius r can have order r^(2n).
Their tending to zero as r tends to zero does not force either to be
zero at a fixed positive radius.

The local free-wall mode also survives the change of variables. At a
regular wall point, freeze the principal coefficients in tangent/normal
coordinates (s,rho). Write q=partial_nu u and c=f on the wall, so
partial_nu v=c q. If eta is a wall displacement, the linearized zero
traces are

    h+q eta=0,           g+c q eta=0.                       (3.4)

At nonzero tangential frequency xi the principal decaying perturbations
h=-q eta_0 exp(i xi s-|xi|rho),
g=-c q eta_0 exp(i xi s-|xi|rho)
leave eta_0 free. The leading quotient variation (g-f h)/u cancels.
The quotient Neumann condition is obtained by differentiating the
identity that already follows from the two PDEs and their zero traces.
It is not an additional independent equation for eta.

This principal calculation diagnoses this local system only. It does
not construct a perturbation satisfying both entire walls and the full
corner overlap. A future estimate might use those global-in-angle
constraints; they have not been paid by the principal calculation.

### The current stream divides by the CUBE of u

There is a further reduction that uses the complete walls. Let J denote
one of the two quarter-turns of a real vector, with its orientation fixed
throughout this construction. Since div(u^2 grad f)=0 and
the actual small three-sector domain is simply connected, define a real
stream T by

    grad T=J(u^2 grad f),          T tends to 0 at 0.         (3.5)

The normalization is legitimate: the gradient has order n+1, and paths
joining nearby points in the domain can be chosen of length O(r).
The derivative formula gives smooth one-sided extensions and common
jets on the two whole closed half-domains.

On EACH complete zero wall, grad T=0, so T is constant along each
half-arc. Its limit at 0 makes all four constants zero. Moreover,
the first derivatives of grad T vanish on each wall, because every
term in a derivative of u^2 J grad f still contains a factor u.
Thus T and all its derivatives of order at most two vanish there.
Three successive one-variable divisions along s=0 on the first
closed half-square give a factor s^3. On t=0 with s>0 the quotient
still vanishes to order three, and continuity supplies the same
jets at s=0; three divisions in t give

    T=s^3 t^3 C,       w:=T/u^3=C/A^3.                     (3.6)

The other half-square is treated in the opposite order, and the
quotients agree on the actual overlap. Hence w is smooth on both
entire closed half-domains. This is not merely a quotient away
from the nodal set.

The leading current is

    P_2 grad P_n-P_n grad P_2,

where P_2,P_n are the leading terms of u,v. It is nonzero: otherwise
P_n/P_2 would be constant on an open cone, contradicting n>2.
Thus T has order n+2 and w has order n-4.

Differentiating T=u^3 w in (3.5), canceling u^2 off the zero set and
then using smoothness gives

    J grad f=u grad w+3w grad u.                            (3.7)

Taking divergence and using Delta u=-k^2 u yields

    u(Delta w-3k^2 w)+4 grad u dot grad w=0,
    div(u^4 grad w)=3k^2 u^4 w.                             (3.8)

At every regular point on either complete wall it also gives
partial_nu w=0. If n=4, w(0) is nonzero; choosing the orientation
of J once makes w strictly positive on the small actual domain,
without changing either physical component u or v.
This positivity is a real extra structural description of the
order-four case, not a full-neighborhood Helmholtz host.

The reduction is reversible in that case. Given a quadratic u on the
same actual domain and a smooth compatible w with w(0)>0 satisfying
(3.8), put A_vec=u grad w+3w grad u. The first equation in (3.8)
says div A_vec=0. Therefore a single function f exists with

    grad f=-J A_vec,                 f tends to 0 at 0.

It is smooth in the same whole-half-domain sense. Its leading
gradient is -3w(0)J grad P_2, so its leading term is a nonzero
quadratic harmonic conjugate of P_2. Furthermore,

    u^2 grad f=-J grad(u^3 w),

which proves div(u^2 grad f)=0. Setting v=u f gives an exact
Helmholtz solution with both complete zero walls, order four,
the actual overlap, and independent real phases. Thus in the n=4
case (3.8), WITH its smooth matching, is an equivalent formulation
of the missing second phase.

This is the second direct attempt, beyond ordinary ratio estimates.
The positivity of w does not by itself give its smooth matching
across the exposed nodal arcs, much less analytic continuation.
Section 5 below gives a positive-frequency exact test showing why
positive weighted weak solutions are insufficient. Conversely, for
the nonanalytic scalar field in Section 6.2, producing such a
smooth compatible positive w would construct a genuine n=4 QCE
countermodel. That existence step has not been established.

### The exact limits of the ratio literature

Logunov and Malinnikova, On ratios of harmonic functions,
arXiv:1402.2888v2, Theorem 2.6, assumes an analytic numerator and a
nontrivial harmonic denominator on an OPEN domain, with inclusion of
their entire zero sets there. The proof first divides formal series and
then uses the analytic coefficient bounds in Lemma 2.4 to prove
convergence. Those coefficient bounds belong to the original functions
at an interior point; the proof does not manufacture them at a boundary
point from arbitrary C-infinity jets.

The auxiliary lifts exp(k tau)u(x), exp(k tau)v(x) are harmonic in the
three-dimensional domain Omega times an interval. The inclusion from
(2.2) permits interior division there. The vertex still lies on the
boundary of that domain. The lift does not fill the missing sector.

The equality-of-zero-sets requirement in the later paper is not, in this
quadratic case, the decisive remaining issue: for any fixed sufficiently
small real epsilon, u and u+epsilon v have EXACTLY the same actual zero
set, because 1+epsilon f stays positive. Their quotient is 1+epsilon f.
Nevertheless, Theorem 1.2 of Ratios of harmonic functions with the same
zero set, arXiv:1506.08041v3, gives estimates on compact subsets of an
existing full ball. Its proof uses interior Cauchy bounds and a finite
cover of a compact interior half-ball. Balls inside Omega that approach
0 have radii tending to zero. This gives no uniform analytic radius at 0.

A targeted theorem search also returned Dong--Jeon--Vita,
arXiv:2311.06846. The current v3 calls the relevant result Theorem 1.6,
not the earlier Corollary 1.8 label returned by the search index.
It assumes the singular nodal set is empty. Its proof uses
(x',u(x)) with |partial_n u| bounded below, then estimates a single
normal weight x_n^2. Our vertex is singular; in simultaneous wall
coordinates the weight is s^2 t^2 A^2. The two-zero intersection is not
removed by that theorem. Theorem 1.5 also assumes a nonzero normal
derivative of the positive denominator on a fixed smooth boundary.

These are applicability audits, not imported facts used to prove QCE.

## 4. Exact positive-host stream coordinates

Let psi be ANY positive real Helmholtz solution in a full neighborhood of
0, normalized by psi(0)=1. Such a host is available, for example
psi(x,y)=cos(kx) after shrinking the neighborhood. Set

    sigma=psi^2,       a=u/psi,       b=v/psi.

A direct product calculation gives

    div(sigma grad a)=0,       div(sigma grad b)=0.           (4.1)

The small actual three-sector domain is simply connected: in the wall
chart it is the union of two overlapping half-squares. Hence the closed
one-form associated to (4.1) has a stream function S with

    S_x=-sigma a_y,            S_y=sigma a_x.                (4.2)

Normalize S to tend to 0 at the vertex. This limit exists: grad a=O(r),
and any two nearby points can be joined within the three-sector domain
by a path of length O(r). The same derivative identities give smooth
one-sided extensions on both closed half-domains and common jets.

Let Phi=(a,S), or F=a+i S. Its quadratic leading terms are harmonic
conjugates because sigma(0)=1. Thus, in complex Euclidean notation,

    F(z)=C z^2+O(|z|^3),        C!=0.                       (4.3)

The Hessian of a at 0 is invertible. Therefore grad a has size comparable
to |x| in the actual domain, and

    det D Phi=sigma |grad a|^2>0                           (4.4)

away from the vertex. These are valid local coordinates on every
sufficiently small regular chart, not a claim of a single inverse over
their entire image.

In complex notation the exact equation is

    F_barz = ((1-sigma)/(1+sigma)) conjugate(F_z).            (4.5)

It is a real-linear Beltrami equation, not holomorphicity. In particular,
holomorphic powers of F do not automatically solve the same equation.

For any inverse chart X of Phi, write t=a and s=S. The pushforward of
the conductivity matrix sigma I is

    sigma D Phi (D Phi)^T / det D Phi
       = diag(1,sigma^2).

Consequently B=b composed with X satisfies the EXACT equation

    B_tt + partial_s(M partial_s B)=0,
    M(t,s)=psi(X(t,s))^4.                                  (4.6)

For the quotient f=v/u=b/a, written q=f composed with X, this becomes

    partial_t(t^2 q_t)+partial_s(t^2 M q_s)=0.              (4.7)

These formulas retain the transformed coefficient. A substitution of
M=1 would change the problem.

The positive function w in (3.8) solves a different weighted equation
on the actual three-sector domain. It is not a positive solution of
the original Helmholtz equation on a full disk. The obstruction
below therefore does not by itself reject every possible use of w.

The charts also retain their inverse branches. If two charts are
restrictions of the same physical inverse, they agree on their genuine
overlap. Distinct physical points with the same value of F are different
inverse branches. The original agreement U_1=U_2 identifies the SAME
physical point in H_1 intersection H_2; it does not identify U(x) and
U(x') merely because F(x)=F(x'). No equality of M or B between such
different branches has been established. Coverage of a target disk by
the image of the three-sector domain would not itself supply that
equality or a missing physical inverse branch.

### A universal obstruction at positive frequency

There is NO C1 function M_0 in a full neighborhood of (0,0) such that

    psi(x)^4 = M_0(Phi(x))                                 (4.8)

for all actual x near 0. This assertion concerns the coefficient in
these specified stream coordinates; it does not assert that all
possible coordinate methods fail.

Proof. Since Phi(x)=O(|x|^2) and M_0 is C1, (4.8) implies
psi(x)^4=M_0(0)+O(|x|^2). Because actual x include an open cone,
comparison of the linear Taylor terms forces grad psi(0)=0; also
M_0(0)=1. Let P_2,Q_2 be the leading terms of a,S. Differentiability
of M_0 then gives on that cone

    psi(x)^4
      =1+M_{0,t}(0) P_2(x)+M_{0,s}(0) Q_2(x)+o(|x|^2).

The quadratic terms on the right are harmonic. Equality on an open
cone identifies the quadratic polynomials, so it would imply
Delta(psi^4)(0)=0. But the original host equation and grad psi(0)=0
give

    Delta(psi^4)(0)
      =4 psi(0)^3 Delta psi(0)+12 psi(0)^2 |grad psi(0)|^2
      =-4 k^2 !=0.                                        (4.9)

This contradiction proves the assertion. An analytic diffeomorphism
of the target cannot turn this coefficient matrix into a C1 matrix:
pulling a C1 matrix back using its smooth Jacobian would make
diag(1,M) C1 and give an M_0 in (4.8). A singular change of variables
or a change whose Jacobian itself has limited regularity is not
excluded by this argument.

Thus even assuming single-valued descent of the coefficient would not
make it smooth at the branch value. A specialized singular equation or
a further ramified construction would still require a new proof,
including its domains and inverse branches.

## 5. Exact positive-k test satisfying ALL QCE hypotheses

Choose positive lambda,mu with lambda^2+mu^2=k^2 and lambda!=mu. On a
full small disk set

    u=cos(kx)-cos(ky),
    v=sin(lambda x)sin(mu y)-sin(mu x)sin(lambda y).          (5.1)

Each term solves the same Helmholtz equation. Both functions vanish on
the complete lines y=x and y=-x. In a sufficiently small disk the
complete zero set of u is precisely those lines. Choose

    H_1={y>x},       H_2={y>-x}

within the disk. Their intersection is the upper sector and their union
consists of three sectors. Restrictions of U=u+i v agree on the actual
overlap and have zero trace on each entire boundary line.

Their leading terms are

    u_2=-(k^2/2)(x^2-y^2),
    v_4=[lambda mu (mu^2-lambda^2)/6] xy(x^2-y^2).           (5.2)

Both coefficients are nonzero. Thus u,v are independent and every
nonzero real linear projection has order 2 or 4. The example satisfies
all QCE hypotheses and already has the requested analytic extension.
It is a test of the PROPOSED METHOD, not a counterexample to QCE.

Take psi=cos(kx). The stream formulas are explicit:

    a=1-cos(ky)/cos(kx),       S=-sin(kx)sin(ky).            (5.3)

They satisfy (4.2) by differentiating. On the positive y-axis, which
lies in the actual domain, S=0, a=1-cos(ky)>0 and psi^4=1.
On the positive x-axis, also in the actual domain, S=0,
a=1-sec(kx)<0 and psi^4=(1-a)^(-4). Hence any descended coefficient
would have the exact restrictions

    M(t,0)=1                  for t>0,
    M(t,0)=(1-t)^(-4)         for t<0.                     (5.4)

Its one-sided t derivatives at 0 are respectively 0 and 4.
This exhibits the obstruction (4.9) without any asymptotic computation.
The original fields and walls are analytic, while the natural target
coefficient is not C1.

The same example prevents interpreting (3.1)-(3.2) as a proportionality
or zero-energy statement: v/u is a nonconstant smooth quotient of
order 2. For small fixed epsilon, u and u+epsilon v even have the same
complete local real zero set and a positive nonconstant ratio.

### Positive weak solvability does not supply the cubic quotient

Apply (3.5)-(3.8) to the analytic pair (5.1). The construction works
on its FULL disk, and gives a smooth w_0 nonzero at 0. Choose the
stream orientation and shrink so w_0>0. It solves

    div(u^4 grad w_0)=3k^2 u^4 w_0.

Choose four different positive constants c_j on the four nodal
sectors of u, and define w=c_j w_0 separately on those sectors.
This is a positive solution of the SAME equation in the weighted
weak sense, while it has jumps across the nodal lines.

Here is the precise weak justification. Away from the vertex,
u^4 vanishes to fourth order at a nodal line. The one-sided flux
u^4 partial_nu(c_j w_0) tends to zero, so integration by parts
in each sector has no interface contribution. The volume equation
therefore holds against every compactly supported smooth test
function with the piecewise classical gradient.
In the completion of smooth functions for the norm squared
integral u^4(w^2+|grad w|^2), these jumps are admissible.
Replace a step across a line by a smooth transition
in a strip of width epsilon. Its normal derivative is O(1/epsilon)
and

    integral_{|rho|<epsilon} rho^4 epsilon^(-2) d rho
       =O(epsilon^3).

After the orthogonal change aligning the two lines, the additional
factor from the other line is bounded, and intersecting transition
strips cause no larger contribution. The weighted L2 errors also
tend to zero. Thus smooth approximations converge in the weighted
norm to this piecewise function.

Restricting it to the actual three-sector domain gives the same
failure of smooth matching across its two exposed interior arcs.
This is an exact positive-k diagnostic, not a QCE countermodel.
It shows that a variational positive solution or a one-sided
weighted estimate cannot replace the compatible C-infinity w
required by the reversible construction (3.7)-(3.8). The matching
obligation is substantive even with analytic original coefficients.

## 6. Sharp flat diagnostics and their failed hypotheses

The following constructions test which part of the desired mechanism
must do the work. Neither is a counterexample to QCE.

### 6.1 Two complete walls and two independent phases at k=0

Fix 0<delta<pi/4 and consider the sector with arguments

    -pi/2-delta < arg z < pi+delta.

Its opening is 3pi/2+2delta<2pi. With this branch of the argument choose
0<alpha<pi/(3pi/2+2delta), and put

    h(z)=exp(-(exp(-i pi/4)z)^(-alpha)),
    g(z)=z^2+h(z).                                         (6.1)

The real part of the exponent's positive power is bounded below by
c |z|^(-alpha), with c>0, on any fixed slightly smaller closed sector
still containing all four axial directions. All derivatives of h are
flat at 0 there.

Set u=Im g and v=Im(g^2). They are real harmonic functions, with
leading terms Im z^2 and Im z^4, and

    v=2(Re g)u.                                            (6.2)

For small r, r^(-2)u(r exp(i theta)) equals sin(2theta) plus a remainder
flat in r, with all angular and radial derivatives. At each of the
four axial directions the theta derivative of sin(2theta) is nonzero.
The smooth implicit function theorem gives exactly one zero half-arc
near each direction. Away from those four small angular neighborhoods,
sin(2theta) is bounded away from zero, so there are no other zero arcs.
The displacements from the axes are flat. Pairing opposite half-arcs
therefore produces two complete embedded C-infinity arcs through 0,
with common axial jets and transverse intersection.

Take the upper fluid side of the perturbed horizontal arc and the
right fluid side of the perturbed vertical arc. Their union lies in
the stated sector after shrinking the disk, and consists of three
sectors. The restrictions of the SAME field U=u+i v agree on their
actual overlap. Both complete walls have zero trace for both phases,
by (6.2). Every nonzero real linear projection has finite order 2 or 4.

There is no full-neighborhood analytic extension of u. Such an
extension would have Taylor series Im z^2 and therefore equal that
polynomial near 0. It would force Im h=0 on an open part of the
sector, impossible for the nonconstant holomorphic function h.

This is an exact countermodel to the ZERO-FREQUENCY analogue with
complete walls and independent phases. Its failed QCE hypothesis is
k>0. In particular the domain/zero-set/ratio geometry alone does not
give the desired continuation.

There is no free positive-k promotion by a common host. If a positive
Helmholtz host psi is multiplied into both harmonic components, then

    (Delta+k^2)(psi u)=2 grad psi dot grad u,
    (Delta+k^2)(psi v)=2 grad psi dot grad v.                (6.3)

On an open set where Im g!=0 and g'!=0, grad u and grad v are
independent: differentiate v=2(Re g)u and use the Cauchy--Riemann
relations. Vanishing of both defects in (6.3) would force grad psi=0
on that open set, contradicting positive psi and (Delta+k^2)psi=0.

Likewise, composing a positive-k solution W with a holomorphic change
of coordinate Phi gives

    (Delta+k^2)(W composed with Phi)
       =k^2(1-|Phi'|^2)(W composed with Phi).

Where W is nonzero, retaining the original operator would require
|Phi'|=1 on an open set; holomorphicity then makes Phi an affine
Euclidean isometry. A nonanalytic flat conformal deformation cannot
be inserted while discarding this potential defect.

### 6.2 Positive k and complete walls, but only one real phase

Here there is an exact scalar nonextension with BOTH complete walls.
Use h from (6.1) and define holomorphic iterated primitives

    H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1) h(t) dt, m>=1,

with radial paths and the flat endpoint value. They satisfy H_m'=H_{m-1}.
Define

    W(z,bar z)=sum_{m>=0} (-k^2/4)^m bar z^m H_m(z)/m!.     (6.4)

On the closed smaller sector,

    |H_m(z)| <= |z|^m exp(-c |z|^(-alpha))/m!.

This proves convergence of the series. For each fixed number of
derivatives, Cauchy estimates for H_m on a disk of radius proportional
to |z| inside the larger sector, together with differentiation of the
powers of bar z, give a convergent majorant times a fixed negative
power of |z| times exp(-c' |z|^(-alpha)). Thus W and all derivatives
are flat at 0. Termwise differentiation gives

    partial_z partial_barz W=-(k^2/4) W.

On the center ray z=r exp(i pi/4), h is positive real and
bar z^m H_m(z) is real. The same bound gives
W=h+O(r^2 h) on this ray. Therefore Re W is not identically zero.

Let

    a_0(x,y)=sin(kx/sqrt(2))sin(ky/sqrt(2)),
    a=a_0+Re W.                                            (6.5)

This is an exact real Helmholtz solution in the sector. Its leading
term is (k^2/2)xy, and its Taylor series is that of a_0. The angular
implicit-function argument of 6.1 again produces FOUR actual zero
half-arcs with flat deviations from the axes. Pair them into two
complete smooth transverse walls and take the same upper/right
fluid halves. The SAME scalar a solves the original equation on
both halves, has their complete zero traces and actual overlap,
and is smooth up to both entire boundaries.

It has no analytic extension: any such extension would have the
Taylor series of a_0, forcing Re W=0, contradicted on the center ray.

However U=a, or any constant complex multiple of a, has dependent
real phases and a nonzero real projection that vanishes identically.
It therefore fails the independent-phase assumptions of QCE.
Choosing a second arbitrary flat Helmholtz field would not preserve
the same complete zero walls. That unpaid compatibility is exactly
why this scalar construction is not a QCE countermodel.

Unlike an arbitrary flat sector field, (6.5) really supplies both
complete zero walls. Its limitation is expressly the second phase.

## 7. What the quadratic gradient coordinates do and do not add

The prior helper already supplied the legal gradient/Legendre
coordinate for quadratic u, so it is not claimed as new here.
If a compatible smooth extension is chosen only to construct
y=grad u(x), its nondegenerate Hessian makes this a local
diffeomorphism. The inverse coordinate retains the missing sector:
a diffeomorphism does not convert a proper three-sector domain into
a full physical neighborhood.

On the actual image, the Legendre function V(y)=x dot y-u(x)
satisfies

    Delta_y V+k^2(y dot grad V-V) det(D^2 V)=0.

Writing G=D^2 V, J=|det G|, the second phase pulled back as
W_2(y)=v(grad V(y)) satisfies

    div_y(J G^(-1) G^(-T) grad_y W_2)+k^2 J W_2=0.

The walls remain y dot grad V-V=0 and W_2=0 on the two actual
coordinate images. A smooth extension chosen to make the coordinate
invertible is not an extension satisfying these equations in the
missing image sector. Division from Section 2 adds a smooth quotient
on the known domain; it does not create that missing solution.

Combining this unbranched coordinate with the stream coordinate
cannot omit either the latter's coefficient (4.6) or its inverse
branch transitions. The contradiction (4.9) is a specific failure
of an ordinary analytic-coefficient argument in the stream target,
not a prohibition on every specialized coupled-coordinate method.

## 8. Exact old/new ledger and the first unpaid arrow

OLD inputs retained at their actual scope:

* The fixed original 2D problem, complete connected obstacle class,
  fixed k,d, coefficient-one plane wave and full complex far field.
* The actual three-sector interface, common jets, two real phases and
  complete walls, as stated in TASK.md.
* The helper's valid quadratic gradient coordinate and its unresolved
  moving-wall boundary mode; the split between jet convergence and
  flat moving-wall uniqueness. These are earlier advice, not newly
  accepted facts or premises for declaring QCE proved.
* The interior domain and zero-set hypotheses in the ratio papers.
* The accepted source/cover entrance 62d3bf00a06845a8 and zero singular
  log-loss 45afb76ace565c1e remain available at their existing scopes;
  neither is invoked as a premise of the new local derivations here.

NEW author-level work:

* Direct division on each COMPLETE half-domain, giving all of (2.1)-
  (2.3) and excluding every hidden quadratic u-nodal branch.
* The exact quotient equivalence, complete Neumann trace and the
  reason these give no additional independent wall equation.
* Cubic division of the current stream, its reversible weighted
  equation (3.8), and positivity for n=4. An exact positive weak
  solution with jumps demonstrates the unpaid matching condition.
* The full positive-host pushforward and its branch bookkeeping,
  followed by the universal no-C1 coefficient obstruction (4.8)-(4.9).
* The all-hypotheses positive-k analytic model (5.1) with the exact
  coefficient derivative jump 0 versus 4.
* Exact flat diagnostics retaining both complete walls: the harmonic
  two-phase model and the positive-k scalar model, with their precise
  failed QCE hypotheses and their operator defects exposed.

No mathematical computation was needed or run. The arguments are
written calculations, not numerical evidence. No new actor, verifier
request, external message, model/account change, or Goal operation
was made. The task's reserved verifier slot was respected.

The first unpaid arrow is now explicit:

    the SAME u solving (Delta+k^2)u=0,
    its two complete transverse zero walls,
    and one smooth higher-order nonconstant f with div(u^2 grad f)=0
    on the SAME two overlapping whole half-domains
       ==>
    a full-neighborhood analytic Helmholtz extension,
    or an estimate fixing the actual walls/inverse branches.

Zero inclusion and smooth division are paid only at author level.
The displayed remaining arrow is not paid. Interior analytic ratio
estimates, the automatically inherited Neumann condition, a target
image that covers a disk, and the existing gradient coordinate do
not pay it. The natural stream target even has the unavoidable
positive-frequency coefficient obstruction above.

Route assessment: UNCERTAIN for QCE itself; NO for the tested shortcut
from complete nodal division to ordinary analytic stream coefficients.
Recommended next step is main's assessment of this whole bounded
failure certificate. A further allocation would need a concrete
coupled singular estimate using both phases and both complete walls,
or an exact construction paying the second-phase compatibility in
6.2, equivalently a positive smooth compatible w from (3.8) in its
order-four case. Merely adding more interior quotient regularity or renaming the
coordinate system would repeat the unpaid arrow.

Even a future proof of QCE would only pay the quadratic crossing
continuation interface. It would not show that every actual crossing
is quadratic, exclude curved analytic common-zero germs, handle all
hidden fluid cells or global monodromy, or establish original
single-plane-wave uniqueness. Those original consumers remain open.

## 9. Source and reading record

Read this round:

* TASK.md; ../../PROBLEM.md; ../../expert_guidance/GUIDANCE.md.
* Recent own local notes/events; targeted gm_search and fact_search.
  No verified QCE or nodal-division fact was found. Two superficially
  matching native statements were read and were unrelated.
* The full 313-line degenerate_corner_regularity_source_audit.md,
  including a follow-up read of the previously truncated passage.
* actual_corner_three_sector_continuation.md Sections 1-3 and the
  beginning of its flat-sector diagnostic; the present flat proofs
  are supplied in full rather than treating that advice as a fact.
* crossing_common_germ_rigidity_audit.md in full.
* The two project notes on 1402.2888 and 1506.08041.
* Logunov--Malinnikova 1402.2888v2, Section 2 in full:
  formal division, Lemma 2.4, its coefficient-majorant proof,
  Theorems 2.6-2.7 and their proofs.
* Logunov--Malinnikova 1506.08041v3, Theorems 1.1-1.2,
  Lemma 1.3, and the full Section 6.1 proof of Theorem 1.2.
* Dong--Jeon--Vita 2311.06846v3, definitions of the regular/singular
  nodal sets, Theorems 1.4-1.6, and the proofs reducing 1.5/1.6
  to normal-weight estimates and the nondegenerate hodograph.
  The underlying full DMO estimate was not reproved or imported.

Current arXiv versions were checked: 1402.2888v2, 1506.08041v3,
2311.06846v3. A targeted correction/corrigendum search found no
relevant separate correction in these results; this is not a claim
that no correction exists. The Matlas hit's outdated label
Corollary 1.8 was corrected to Theorem 1.6 from the actual v3.

Primary public references:

* [Logunov--Malinnikova, On ratios of harmonic functions, 2015;
  arXiv v2](https://arxiv.org/abs/1402.2888v2).
* [Logunov--Malinnikova, Ratios of harmonic functions with the same
  zero set, 2016; arXiv v3](https://arxiv.org/abs/1506.08041v3).
* [Dong--Jeon--Vita, Schauder type estimates for degenerate or singular
  elliptic equations with DMO coefficients, 2024; arXiv v3](https://arxiv.org/abs/2311.06846v3).

The first two primary texts were read from the shared literature
store. The third was downloaded once and extracted once into this
worker's downloads/2311.06846v3.pdf and .txt. File operations and
public literature retrieval were not mathematical computation.

This is the natural complete boundary of the assigned probe.
QCE and the original target remain unproved, and no claim here has
been promoted into the fact graph.
