Run_id: 20260908T173221Z_3ff9ba35b1d0. Statement: Let k>0, d in S^2, N a nonnegative integer, a_1,...,a_N distinct points
of R^3, and c_1,...,c_N nonzero complex constants. On
Omega=R^3\{a_1,...,a_N}, put

    r_j(x)=|x-a_j|, z(x)=d dot x,
    U(x)=exp(ikz(x))+sum_{j=1}^N c_j exp(ikr_j(x))/r_j(x).

**Theorem.** U has no nonempty embedded C^1 two-dimensional zero patch
in Omega. Consequently it cannot vanish on the whole boundary of a
nonempty bounded smooth obstacle whose boundary avoids the centers.

The theorem permits every finite N, every distinct real-center geometry,
every nonzero complex coefficient, and the prescribed fixed k,d and
coefficient-one incident plane. It concerns exact monopoles, not limits
of source approximations, higher multipoles, complex source centers,
continuous densities, or arbitrary physical scattered fields. Thus it is
not an unrestricted obstacle uniqueness theorem or a physical counterexample.

The proof uses only the one-variable formal theorem of Ax stated below.
It does not use a multivariable Ax theorem, a generic phase Jacobian,
finite algebraic fibers, rank equations, or phase-transport equivalences.
The passage from separate planar slices to one fixed rational phase
relation on the whole surface is proved explicitly in Section 6.

Check all eleven sections of the complete proof. There is no axial, collinearity, size, convexity, phase-Jacobian or coefficient-realness hypothesis. This is an exact finite real monopole theorem, not an assertion about arbitrary physical scattered fields. Only the stated one-variable Ax SF theorem is used; no unverified multidifferential theorem is invoked.. Proof:
# Arbitrary finite real monopoles: complete no-zero-surface candidate

Contract A_INDEPENDENT_RELAY_V1_20260908, device A. Root-authored new
candidate, continuation005. This is a complete mathematical proof submitted
for independent examination, not a verifier verdict. The original inverse
obstacle Goal remains unresolved.

## 1. Statement and scope

Let k>0, d in S^2, N a nonnegative integer, a_1,...,a_N distinct points
of R^3, and c_1,...,c_N nonzero complex constants. On
Omega=R^3\{a_1,...,a_N}, put

    r_j(x)=|x-a_j|, z(x)=d dot x,
    U(x)=exp(ikz(x))+sum_{j=1}^N c_j exp(ikr_j(x))/r_j(x).

**Theorem.** U has no nonempty embedded C^1 two-dimensional zero patch
in Omega. Consequently it cannot vanish on the whole boundary of a
nonempty bounded smooth obstacle whose boundary avoids the centers.

The theorem permits every finite N, every distinct real-center geometry,
every nonzero complex coefficient, and the prescribed fixed k,d and
coefficient-one incident plane. It concerns exact monopoles, not limits
of source approximations, higher multipoles, complex source centers,
continuous densities, or arbitrary physical scattered fields. Thus it is
not an unrestricted obstacle uniqueness theorem or a physical counterexample.

The proof uses only the one-variable formal theorem of Ax stated below.
It does not use a multivariable Ax theorem, a generic phase Jacobian,
finite algebraic fibers, rank equations, or phase-transport equivalences.
The passage from separate planar slices to one fixed rational phase
relation on the whole surface is proved explicitly in Section 6.

## 2. Exact external theorem and elementary analytic conventions

We use Ax's proved statement (SF): if f_1,...,f_m belong to
t C[[t]] and are linearly independent over Q, then

    trdeg_C C(f_1,...,f_m,exp(f_1),...,exp(f_m)) >= m+1.       (2.1)

This is printed on page483 of James Ax, *Transcendence and differential
algebraic geometry*, ICM Nice1970, volume1, pp483-485. The original
page has been read and visually checked; its inequality is >=m+1.
The original scan is [IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf),
zero-based PDF pages520-522. Private source-page hashes and the exact
access boundary are recorded in the neighboring source-audit records.
The one-variable theorem is a proved result, not Schanuel's conjecture.
We subtract constant terms before every application.

A real analytic function on a connected open set is determined by its
restriction to any nonempty open subset. Its restriction to a real
analytic parameter curve has a holomorphic germ. The field of meromorphic
germs of one complex variable is used only as an ambient field for (2.1).
We will also use finite algebraic extensions, elementary transcendence
degree bounds, the analytic and C^1 inverse function theorems, and the
compact nonsingular model of an algebraic function field in one variable.
The needed algebraic-exponential argument is proved in Section 9.

## 3. Extract a regular analytic zero surface at singular zeros

Suppose S is an embedded C^1 two-dimensional patch with U=0. The set
Omega is connected. The real analytic function f=Re U is not identically
zero on Omega: choose a unit e perpendicular to d, and let x=t e,
t->+infinity. Then z=0 and the finite outgoing source sum is O(1/t),
so f(x)->1. Every point of Omega therefore has finite vanishing order
for f. An infinite order would make its analytic germ zero and hence
make f identically zero on connected Omega.

Take the least vanishing order m of f at points of S, and a point
attaining it. Since f=0 on S, m>=1. All partial derivatives of f of
order less than m vanish on S. Choose a nonzero derivative of order m
at the selected point and remove one differentiation. The resulting
analytic function g satisfies g=0 on S and grad g !=0 at that point.

The equation g=0 is a regular analytic surface nearby. The inclusion
of S into it has a rank-two differential: both tangent spaces have
dimension two and the original inclusion into R^3 is an immersion.
The C^1 inverse function theorem therefore makes S locally open in
that analytic surface. It follows that U vanishes on a nonempty
regular analytic surface patch, even if grad Re U and grad Im U both
vanished on the original S.

Choose orthonormal affine coordinates (y_1,y_2,y_3) in R^3 so a smaller
such patch is a graph

    x=X(u,v)=x_0+u e_1+v e_2+F(u,v)e_3,
    (u,v) in O=(-a,a)^2,                                  (3.1)

where F is real analytic, a>0, and the graph is disjoint from all centers.
Translation of F's base value is absorbed in x_0. The coordinate
vectors e_1,e_2,e_3 are orthonormal and fixed; they need not align with d.
We henceforth use this connected graph patch. Set

    h_j(u,v)=ik(r_j(X(u,v))-z(X(u,v))).                      (3.2)

These are complex-valued real analytic functions on O.

## 4. The two independent algebraic zero equations

For an actual real point on the graph put

    v_j=c_j exp(h_j)/r_j,       b_j=|c_j|^2/r_j^2>0.

All v_j are nonzero. Dividing U=0 by its incident plane and conjugating
the resulting exact zero equation gives

    sum v_j=-1,             sum b_j/v_j=-1.                 (4.1)

The second equation is written using the rational formal conjugate
b_j/v_j. On real points it equals conjugation. Upon complexifying a
slice, (4.1) continues holomorphically in that form; no conjugation
of a complex slice parameter is used.

For N>=2 eliminate v_N=-1-sum_{j<N}v_j. For independent indeterminates
T_1,...,T_{N-1} over a field containing the nonzero b_j, set

    T_N=-1-sum_{j<N}T_j,
    P(T)=T_N product_{j<N}T_j
         +b_N product_{j<N}T_j
         +sum_{j<N} b_j T_N product_{i<N,i!=j}T_i.           (4.2)

Multiplication of the second equation (4.1) by product v_j gives
P(v_1,...,v_{N-1})=0. Crucially this polynomial is nonzero over every
such coefficient field: its homogeneous part of degree N is

    -(sum_{j<N}T_j) product_{j<N}T_j,                       (4.3)

which has a coefficient -1. All b-dependent terms have degree at most
N-1. Thus specialization along any actual curve cannot destroy this
polynomial relation. No coprimality or nonzero Jacobian is needed.

If K is any field containing the restricted spatial coordinates and
all r_j, it follows that

    trdeg_K K(v_1,...,v_N) <= N-2.                          (4.4)

Indeed v_N lies in the field of the other N-1 phases, and those N-1
elements satisfy the nonzero polynomial (4.2). The statement also
covers N=2: a single phase is algebraic. We treat N=0,1 separately
in Section 10.

## 5. Every fixed planar slice has a rational phase relation

Choose common open intervals I=(-a/4,a/4), B=(-a/4,a/4), and
Lambda=(-1,1). For every s in I, b in B, lambda in Lambda, the point
(s,lambda s+b) lies in O. Fix real lambda and b. The graph curve

    s -> X(s,lambda s+b),             s in I,               (5.1)

is regular, since its y_1 coordinate is s. It lies in the fixed affine
plane y_2=lambda y_1+b. In the field of meromorphic germs at s=0,
let

    K_0=C(s,F(s,lambda s+b)),
    K=K_0(r_1(s),...,r_N(s)).                              (5.2)

Every original spatial coordinate of X(s,lambda s+b), and z, lies
in K_0. The constants lambda,b,x_0,e_l lie in C. Each r_j is algebraic
over K_0 because its square is the squared distance polynomial in the
spatial coordinates. Consequently

    trdeg_C K <=2.

The coefficients b_j lie in K. Equations (4.1)-(4.4), initially true
for real s, are identities of their holomorphic germs. Therefore

    trdeg_C K(v_1,...,v_N) <=2+(N-2)=N.                    (5.3)

The h_j=ik(r_j-z) lie in K and exp(h_j)=r_j v_j/c_j lie in
K(v_1,...,v_N). Subtract h_j(0). Constants and their nonzero
exponentials do not change the transcendence degree. If all N series
h_j(s)-h_j(0) were Q-linearly independent, Ax (2.1) would make the
field they and their exponentials generate have transcendence degree
at least N+1, contradicting (5.3). Hence for this fixed lambda,b
there exists q in Q^N\{0} with

    d/ds sum_j q_j h_j(s,lambda s+b)=0.                    (5.4)

Initially (5.4) holds as a germ at zero. The analytic identity theorem
extends it to the whole connected interval I. The vector q may depend
on both lambda and b. The next section addresses that dependence;
it is not silently discarded.

## 6. Synchronize the countably many relations on all slices

We prove that there is one nonzero rational vector q such that
H_q=sum_j q_j h_j is constant on all of O.

First fix lambda in Lambda. For each q in the countable set
Q^N\{0}, define

    B_q={b in B: (partial_u+lambda partial_v)H_q
                    (s,lambda s+b)=0 for every s in I}.

Equation (5.4) says that the union of these countably many B_q is B.
Since B is uncountable, at least one B_q is uncountable. Such a subset
has an accumulation point inside B: exhaust B by countably many compact
subintervals lying in B; one intersects the set uncountably and has
an accumulation point in that compact subinterval.

For each fixed s in I the function

    b -> (partial_u+lambda partial_v)H_q(s,lambda s+b)

is real analytic on B and zero on that same set B_q. The one-variable
identity theorem therefore makes it zero on all of B. This is true
for every s in I. The map (s,b)->(s,lambda s+b) has determinant one,
so its image is a nonempty open subset of O. The real analytic
function (partial_u+lambda partial_v)H_q consequently vanishes on
all of connected O.

We have proved that, for each lambda in an uncountable interval, some
nonzero rational q satisfies

    (partial_u+lambda partial_v)H_q=0 on O.                (6.1)

There are only countably many possible q. Thus one fixed nonzero q
satisfies (6.1) for two distinct slopes lambda_1,lambda_2 (indeed for
uncountably many). Subtracting their two identities gives
partial_v H_q=0, and then partial_u H_q=0. Since O is connected,
H_q is constant. On real points h_j/ik is real and q is rational,
so for a real constant B_0,

    sum_j q_j(r_j(X(u,v))-z(X(u,v)))=B_0 on O.             (6.2)

This argument uses neither a multivariable version of Ax nor a choice
of locally varying neighborhoods. The common rectangles I,B and slope
interval Lambda were fixed before any one-variable application.

## 7. The resulting spatial relation is genuinely nontrivial

On connected Omega define the real analytic algebraic function

    A(x)=sum_j q_j |x-a_j|-(sum_j q_j)d dot x-B_0.          (7.1)

It vanishes on our graph. It is not identically zero on Omega.
To see this, choose j with q_j!=0 and a ball about a_j containing no
other center. If A were identically zero, then on its punctured ball
q_j|x-a_j| would equal a real analytic function extending through a_j:
all other distance functions are analytic there. By continuity the
equality would hold at a_j as well. This is impossible because
q_j|x-a_j| is not differentiable at a_j. The use of distinct real
centers is essential at this step.

We next turn (7.1) into a nonzero polynomial constraint without assuming
that its zero set is already regular. The function A is algebraic over
R(x_1,x_2,x_3). Its irreducible minimal polynomial over that field has
nonzero constant coefficient; otherwise irreducibility would force
A=0 as an element of the analytic function field. Clearing coefficient
denominators gives a relation

    P_m(x) A(x)^m+...+P_1(x) A(x)+P_0(x)=0,

where all P_l are real polynomials and P_0 is a nonzero polynomial.
The identity initially holds where the rational coefficients were
defined, and extends to all of Omega by the analytic identity theorem
after clearing denominators. At every zero of A it gives P_0(x)=0.
Thus our whole surface patch lies in a nonzero real polynomial zero set.

## 8. A polynomial constraint supplies a Nash surface patch

Let a nonzero real polynomial P vanish on an embedded C^1 surface
patch S in R^3. Each point has a finite polynomial vanishing order.
Take its minimum m on S and a point attaining it. Every derivative
of order less than m vanishes on S. As in Section 3, choose a derivative
Q of order m-1 with Q=0 on S and grad Q!=0 at the selected point.

The regular polynomial level Q=0 is locally an analytic algebraic graph:
the polynomial implicit function theorem gives its analytic graph,
whose dependent coordinate satisfies the nonzero polynomial equation Q.
Such a graph is called Nash. The C^1 inverse function theorem makes
S locally open in this regular two-dimensional graph. Hence S contains
a nonempty Nash two-dimensional patch. This proves the assertion even
when the original polynomial P is singular along all of S.

Applying this argument to P_0 from Section 7 gives a Nash zero patch
for the actual U. We now exclude exactly such patches.

## 9. Complete algebraic-exponential exclusion on a Nash surface

We first prove the required independence fact. For finitely many
holomorphic algebraic functions h_l on a local algebraic parameter
domain, exponentials whose phases belong to distinct classes modulo
additive constants are linearly independent over the holomorphic
algebraic functions.

If a relation existed on a two-variable domain, restrict to a generic
complex affine line through a suitable interior point. This line can
be chosen so that every nonzero coefficient remains nonzero and every
nonconstant difference of phases remains nonconstant: for each such
analytic germ take its first nonzero homogeneous Taylor term and avoid
the proper algebraic set of directions where that term vanishes.
Choose the point away from any poles. Also avoid the finitely many
directions that would make every coefficient of a chosen polynomial
relation for an algebraic germ vanish identically on the line. Thus all
restricted functions remain algebraic one-variable germs, and the
phase distinctions and proposed relation are preserved.

Place these finitely many one-variable algebraic germs on a common
compact nonsingular algebraic covering curve. There they are meromorphic.
Choose a relation with the fewest nonzero terms and divide by one term
to write

    1+sum_{l<m} a_l exp(g_l)=0,

where all a_l are nonzero meromorphic algebraic coefficients and each
g_l is nonconstant, with distinct phase classes. Differentiate with
respect to a nonconstant meromorphic coordinate. A resulting nonzero
relation has fewer terms, contrary to minimality. Thus every resulting
coefficient must vanish and

    da_l/a_l=-dg_l.

A logarithmic derivative of a meromorphic function has only simple
poles. A nonconstant meromorphic function on a compact curve has a pole,
and its differential has a pole of order at least two at that pole.
The displayed identity is therefore impossible for nonconstant g_l.
This proves the independence fact. All differentiations can be made
on a local coordinate where the relation holds; the resulting
meromorphic differential identity then holds on the connected curve.

On a Nash patch all coordinates x_l, z=d dot x and positive distances
r_j are algebraic analytic functions of two local real parameters,
and complexify to holomorphic algebraic germs. Group the actual identity

    exp(ikz)+sum_j (c_j/r_j) exp(ikr_j)=0

by constant phase differences. Independence forces the coefficient sum
of each group to vanish. The incident group must contain at least one
source, because its coefficient is one. For its nonempty set of indices
J there are real constants beta_j with

    r_j-z=beta_j (j in J),
    1+sum_{j in J} c_j exp(ik beta_j)/(z+beta_j)=0.          (9.1)

The rational function

    R(t)=1+sum_{j in J}c_j exp(ik beta_j)/(t+beta_j)

is not identically zero, since it tends to one at infinity. Its poles
do not occur at actual points of the patch, since z+beta_j=r_j>0.
If z were nonconstant on a connected smaller real patch, its range
would contain an interval; (9.1) would give infinitely many zeros of
this nonzero rational function. Hence z is constant on the patch.
At least one r_j=z+beta_j is then constant too. The patch is contained
in the intersection of a plane orthogonal to the nonzero vector d
and a sphere centered at a_j. That intersection is empty, a point,
or a circle, and cannot contain an embedded two-dimensional patch.

This contradiction excludes every Nash zero surface and completes
the proof for N>=2 using Sections 3-8.

## 10. The cases N=0,1 and final boundary of the result

If N=0, U is a nonzero exponential everywhere. If N=1 and U=0 on
a patch, taking absolute values gives r_1=|c_1|. The zero equation
then makes exp(ikz) a fixed nonzero constant. By continuity z is
constant on a connected small patch. Again it lies in a plane-sphere
intersection, a contradiction. Thus all nonnegative finite N are covered.

A nonempty smooth obstacle boundary contains local embedded C^1
two-dimensional patches. If it avoids all centers, the theorem prevents
this finite-source field from satisfying zero Dirichlet data on the
entire boundary. A center may be inside an obstacle, but cannot belong
to a boundary on which the displayed field is assumed regular.

Every scattering representation uses a potentially infinite expansion
or a continuous boundary source. No compactness, density, or limiting
argument has been supplied that transfers this exact finite-source
obstruction to those fields. The original fixed-plane single-far-field
uniqueness alternative remains unresolved.

## 11. Research provenance and verification boundary

The preceding three-axis candidate used a cubic/resultant and rank
equations. After it was frozen and submitted, two A-side derivations
independently noticed that the zero and conjugate-zero equations alone
already give transcendence degree at most N on an axial meridian curve.
The finite axial extension is separately preserved without a duplicate
native request. Root then developed the affine planar slicing and
countable synchronization argument above to remove all center-geometry
restrictions. An alternative idea using a two-derivation Ax theorem and
a generic gradient determinant was abandoned before use; its precise
external theorem was not needed. No prior verdict is a proof premise.

This complete text, including the external theorem's exact statement,
the algebraic relation's specialization bound, all slicing quantifiers,
singular surface extraction and Nash finishing, requires a fresh
independent verification. No arithmetic code execution is offered as
a substitute for those arguments.


# Fresh complete verification boundary

This is a fresh self-contained root-authored candidate. Verify the exact statement and every dependency: C1-to-analytic zero-surface extraction even at singular zeros; the nonzero degree-N polynomial under every curve specialization; trdeg bounds and formal conjugation; one-variable Ax on each fixed affine planar slice; the full quantifiers of common parameter rectangles and the two countable/uncountable synchronization steps; ambient nontriviality by distance cusps at distinct real centers; nonzero minimal-polynomial constant term; polynomial-derivative extraction of a Nash surface; and complete algebraic-exponential independence/grouping. The main potential proof risk is fixing one rational vector across slices: do not infer that from a generic assertion without checking Section6. No previous verifier result, Ax multiderv theorem, numerical certificate or finite-source approximation limit is a premise. The original physical Goal remains unresolved.


Use AGENTS.md to verify the above proof for the statement.