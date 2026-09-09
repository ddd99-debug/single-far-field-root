# Complete single-atom derivation and counterattacks

RH_MODE=RETHLAS_ONLY. Requested inherited gpt-6-astra / ultra, effective
backend UNVERIFIED. This bounded supporting proof is not a fresh native
verification or an original-endpoint certificate. The root owns both.

The complete current input and its staged complete STATEMENT.md and
PROOF.md were read before reasoning. No staged LG or earlier lane verdict
is a premise. The proof below is independent polynomial and Green-identity
analysis. All new files stay in this helper directory and append-only
memory uses problem_id=relay001/continuation_013_graph_trace.

## 1. Polynomial propagation from a single atom

Let Delta_T=partial_x^2+partial_y^2 and

    L_k=Delta_T+partial_z^2+2ik partial_z, k>0.

For each finite-dimensional space E_n of transverse polynomials of degree
at most n, Delta_T is nilpotent. Therefore the binomial expression

    A=sqrt(k^2+Delta_T)-k
      =sum_(j>=1) binom(1/2,j) k^(1-2j) Delta_T^j      (1)

terminates on E_n. It has real coefficients, lowers transverse degree by
at least two, commutes with Delta_T, and satisfies
A^2+2kA=Delta_T. The identities hold exactly because a formal power-series
identity may be reduced modulo a nilpotent operator. In particular k+A
is invertible on E_n, with a terminating geometric-series inverse.

### Lemma 1

Every polynomial solution of L_k P=0 is

    P(x,y,z)=exp(izA)Q(x,y), Q=P(x,y,0).               (2)

Both exponentials needed here terminate, and the z^m coefficient of P
has transverse degree at most deg(Q)-2m. Conversely (2) solves L_k P=0
for every transverse polynomial Q.

### Proof

Choose n large enough to contain all transverse coefficients of P, and
set T(z)=exp(-izA)P(z); this is a polynomial in z with coefficients in E_n.
Conjugating the equation gives

    T''+2i(k+A)T'=0.                                  (3)

The constant term in the conjugated operator vanishes because
Delta_T-A^2-2kA=0. If T had positive z degree M, the highest coefficient
of (3), at degree M-1, would be 2i(k+A)M T_M=0.
Invertibility of k+A implies T_M=0, a contradiction. Thus T is constant,
and evaluating at z=0 proves (2). The converse follows by the same
calculation. Since each application of A lowers degree by at least two,
the stated coefficient bound follows. Also deg(P)=deg(Q): the leading
transverse term occurs already at z=0, while every term containing z
has total degree no greater than deg(Q)-m.

This class is precisely the point-supported transverse-frequency class
at xi=0 in the upper-hemisphere chart. Any polynomial Q is the Fourier
transform of a finite linear combination of derivatives of delta_0;
the propagation factor exp(iz p(xi)) with
p(xi)=sqrt(k^2-|xi|^2) becomes exp(ikz)exp(izA) on its polynomial Fourier
transform. This can equally be checked term by term, using
Delta_T exp(i y dot xi)=-|xi|^2 exp(i y dot xi).
The carrier's normal frequency is k>0 throughout. No downward branch
exp(-ikz) is hidden in (2); the polynomial requirement killed it in (3).

## 2. A general affine-in-z obstruction

### Lemma 2

Suppose L_k P=0 near zero and P is affine in z. It cannot vanish on a
real C2 graph z=f(x,y) with f(0)=0, grad f(0)=0 and P_z(0)!=0.
There is no degree assumption in x,y.

### Proof

Differentiate P(x,y,f(x,y))=0. At the critical point,
P_x=P_y=0 and

    Delta_T P=-(Delta_T f)P_z.

Since P_zz=0, the PDE at this point gives
(2ik-Delta_T f)P_z=0. Its first factor cannot be zero, because f is real
and k>0. This contradicts P_z!=0. By Lemma 1 it already excludes every
polynomial amplitude of total degree at most three.

The general second-order identity, without the affine assumption, is

    P_zz/P_z=Delta_T f-2ik.                           (4)

This explicitly identifies why simply repeating the affine argument at
higher degree fails: the imaginary part of P_zz/P_z may cancel -2k.

## 3. Extracting a real polynomial graph factor at a regular point

### Lemma 3

If a complex polynomial P vanishes on a real analytic graph near zero,
and P_z(0)!=0, there is an irreducible polynomial F with real coefficients
and a complex polynomial Q such that

    P=FQ, F(0)=0, F_z(0)!=0, Q(0)!=0.                 (5)

The graph germ is the zero germ of F. This does not assert that the graph
function itself is polynomial.

### Proof

Factor P into irreducible complex polynomial factors. At zero exactly
one factor vanishes, it has multiplicity one, and it has nonzero z
derivative; otherwise the product rule would give P_z(0)=0. Denote this
factor by F. Its unique holomorphic implicit graph agrees with the given
real analytic graph. Reflection of the coefficients gives F#, which
vanishes on the same real graph because that graph is real. Analytic
continuation in the two graph variables makes the two complex graph
germs identical.

For clarity the algebraic consequence requires no global entire-factor
theorem. Regard F and F# as polynomials in z over C(x,y). Their resultant
vanishes on an open set of (x,y), since they share the implicit root there,
so the resultant is the zero polynomial. They have a common factor over
C(x,y); clearing denominators and Gauss' lemma produce a common
polynomial factor. Neither has a factor depending only on x,y, since F
is irreducible and F_z(0)!=0. Irreducibility therefore implies F#=cF
for a nonzero constant c. Applying # twice gives |c|=1. Multiplying F by
an appropriate constant phase makes its coefficients real. This changes
Q by the inverse phase and proves (5).

This is an ordinary polynomial UFD/resultant argument. It is available
here because P is polynomial. It is not the unjustified extension of
a local holomorphic factor to an entire factor of controlled growth
disallowed in the full staged problem.

## 4. Complete obstruction through total degree four

### Proposition 4

Let P be a polynomial of total degree at most four satisfying L_k P=0.
There is no regular real analytic critical graph zero as in Lemma 2.

### Proof

By Lemma 1 the z degree is at most two; the affine case is excluded.
In the remaining case

    P=a z^2+C(x,y)z+D(x,y),
    a!=0 constant, deg C<=2, deg D<=4.                (6)

Use Lemma 3. A real irreducible factor F carrying the graph has positive
z degree. If its z degree were two, Q would be independent of z, and
comparison of the z^2 coefficients in P=FQ would make both Q and that
coefficient of F constants. Thus P would be a constant multiple of a
real polynomial. The real and imaginary parts of L_k P=0 would then
give P_z=0, a contradiction.

Consequently F and Q both have z degree one. Their leading coefficients
in C[x,y] have product a!=0, so both are nonzero constants. After scaling,

    P/a=(z-f(x,y))(z+b(x,y)),                         (7)

where f is a real polynomial and b is complex. The implicit graph equals
f, so f(0)=0 and grad f(0)=0. Comparison with (6) gives
deg(b-f)<=2 and deg(fb)<=4. If deg f>2, b has the same leading term as f,
and deg(fb)=2 deg f>4, impossible. Thus f has degree at most two. A
transverse real rotation diagonalizes its real quadratic form:

    f=A x^2+B y^2, A,B real.                         (8)

Allow A or B, or both, to be zero. The following elimination covers all
these cases; it does not presume definite curvature.

Substitute (7) into the PDE and compare coefficients of z and z^0:

    Delta_T b=Delta_T f-4ik,
    -Delta_T(fb)+2+2ik(b-f)=0.                       (9)

Only the homogeneous quadratic part b_2 enters the quadratic terms of
the second equation. Set

    S=A+B, D=A-B, r2=x^2+y^2, s2=x^2-y^2,
    f=(S/2)r2+(D/2)s2,
    b_2=u r2+v s2+w xy, u,v,w complex.

The first equation in (9) gives u=S/2-ik. Direct differentiation gives

    Delta_T(f r2)=8S r2+6D s2,
    Delta_T(f s2)=4D r2+6S s2,
    Delta_T(f xy)=6S xy.

The quadratic part of (9) is (2ik-Delta_T(f times ·))b_2=2ik f. Its
two relevant equations are

    (2ik-8S)u-4D v=ikS,
    -6D u+(2ik-6S)v=ikD.                             (10)

The xy equation is harmless; no value of w can alter (10). Substituting
u yields

    Dv=k^2/2-S^2+2ikS,
    (2ik-6S)v=D(3S-5ik).

Eliminate v by multiplying the second equation by D, not by dividing
by D. Thus zero D is also covered. Taking real and imaginary parts gives

    E1:=S(6S^2-7k^2-3D^2)=0,
    E2:=k^2-14S^2+5D^2=0.                            (11)

The exact identity 5E1+3S E2=-4S(3S^2+8k^2) implies S=0 because S is
real and k>0. Then E2=k^2+5D^2 cannot vanish. This contradiction proves
the proposition for every real quadratic graph, including saddles and
degenerate Hessians, and hence for every original graph germ permitted
by degree four. No finite coefficient scan is the proof.

## 5. Arbitrary amplitude degree and definite polynomial graphs

### Lemma 5: a weighted leading equation

Let f be real polynomial of degree d>=2, with leading homogeneous part
f_d. If P(x,y,f(x,y))=0 on a nonempty real open set, polynomial division
by the monic polynomial z-f gives

    P=(z-f)Q.                                       (12)

Indeed the remainder is P(x,y,f(x,y)), a polynomial vanishing on an open
set, and hence identically zero. Give x,y weight one and z weight d.
If P_N is the highest nonzero weighted homogeneous part of P, then

    P_N=(z-f_d)Q_(N-d).                              (13)

The leading product cannot cancel since the polynomial ring is an
integral domain. If L_k P=0, comparison of the terms of weight N-2 gives

    Delta_T P_N=0,                    d>2;
    Delta_T P_N+2ik partial_z P_N=0,  d=2.            (14)

For d>2, the z derivative lowers weight by d>2 and the second z
derivative by 2d>2. For d=2 the first z derivative contributes at exactly
weight N-2 and the second still does not. Lower weighted pieces of P
cannot contribute at this highest weight. These are exact leading
equations, not a paraxial approximation to the physical PDE.

### Proposition 6

Assume f_d is positive definite or negative definite on R2 minus zero.
Then no nonzero polynomial P solving L_k P=0 has the trace in Lemma 5.
No bound on deg P, no critical-point assumption, and no regular-zero
assumption are needed.

### Proof

Let s=1 or -1 be the sign of f_d, so q=s f_d>0 away from zero. The
domain E={q<1} is bounded, contains zero, and has smooth boundary. To
check these properties, homogeneity and compactness of the unit circle
give q(y)>=c|y|^d with c>0. Euler's identity y dot grad q=dq makes
grad q nonzero at q=1. In particular ordinary Green identities apply.

Set H(y)=P_N(y,s). Equation (13) makes H zero on partial E, because
f_d=s there. If d>2, (14) makes H harmonic. Multiplying its equation
by conjugate(H), integrating, and using H=0 on the boundary gives
int_E |grad H|^2=0. Thus H=0 throughout E, and being polynomial it is
identically zero.

If d=2, weighted Euler's identity gives

    y dot grad H+2s P_N,z(y,s)=N H.

Equation (14) becomes

    Delta_T H+iks(N H-y dot grad H)=0.               (15)

Multiply by conjugate(H), integrate over E, and take the imaginary part.
The Laplace contribution is the real number -int_E |grad H|^2. Also

    Re int_E conjugate(H) y dot grad H
      = (1/2)int_E y dot grad |H|^2
      =-int_E |H|^2,

since the transverse dimension is two and H vanishes on the boundary.
Thus the imaginary part of (15) is exactly

    ks(N+1)int_E |H|^2=0.                           (16)

Because k>0 and N>=0, H is zero. The sign s causes no problem.

Finally H identically zero forces P_N identically zero, not merely a
zero slice. Weighted homogeneity states
P_N(lambda y,lambda^d z)=lambda^N P_N(y,z) for lambda>0. For every
z of sign s choose lambda=|z|^(1/d), so
P_N(y,z)=lambda^N H(y/lambda)=0. This is an open real set, so the
polynomial P_N is zero everywhere, contrary to its definition. The
contradiction proves the proposition.

The strict definiteness of f_d is a substantive hypothesis. For a saddle
or a general algebraic graph, the level-set domain used above need not
be bounded. Omitting that point would invalidate (16)'s boundary argument.

## 6. Every polynomial cylindrical graph

### Proposition 7

Let f(x,y)=g(x) for a real polynomial g of degree d>=2. If a polynomial
P solves L_k P=0 and P(x,y,g(x))=0 on a real open set, then P=0.
The same statement holds after transverse rotations and translations.

### Proof

Assume P is nonzero and let M be its highest degree in y. Its coefficient
A(x,z) at y^M is nonzero. The coefficient of y^M in the PDE is

    A_xx+A_zz+2ik A_z=0,

because no higher y coefficients can contribute through partial_y^2.
The zero trace is a polynomial identity, so A(x,g(x))=0.
Apply the weighted argument of Lemma 5 in one transverse dimension.
For d>2, its highest weighted part A_N satisfies A_N,xx=0 and is divisible
by z-a x^d, where a!=0 is the leading coefficient of g. The first
condition makes its degree in x at most one, while the second makes that
degree at least d, a contradiction in the polynomial ring R[z][x]
(or C[z][x]).

For d=2 the leading term a x^2 is definite in one dimension. The preceding
Green proof applies to the bounded interval {|a|x^2<1}; in (16) the factor
N+1 is replaced by N+1/2. It is again nonzero. This proves the result.
Transverse rotations and translations preserve Delta_T and partial_z.
A constant horizontal graph is injective directly from (2), since its
propagator is invertible. The only affine graph with a critical point
is such a constant graph.

## 7. Actual counterattacks and their exact scope

### A. The first possible quadratic factor

The exact candidate class (7) was tested symbolically with an arbitrary
real Hessian, not merely a radial paraboloid. Equations (9)-(11) show its
failure at the precise contradictory equality k^2+5D^2=0. This closes
the entire total-degree-four case. The tempting local ratio in (4) can
be satisfied at one point, but the full polynomial coefficient equations
cannot be satisfied by this class.

### B. Fixed higher-degree divisors outside the definite theorem

At k=1 `check_polynomial.py` forms every monomial quotient Q of total
degree at most six for each of the four fixed real divisors

    F1=z-x^2+y^2,
    F2=z-x^2,
    F3=(1+x)z-x^2-y^2,
    F4=z-x^3-y^3.

All have a real analytic graph germ with f(0)=0 and grad f(0)=0, and
F_z(0)=1. F3 gives the nonpolynomial rational graph
f=(x^2+y^2)/(1+x) near zero. F1 has indefinite quadratic leading form;
F4 has an odd-degree indefinite leading form. Thus three tests target
classes not covered by Proposition 6 or Proposition 7.

For a real monomial quotient M, write L_1(FM)=a+i b with real rational
coefficient vectors a,b. The real matrix on complex quotient coefficients
is the block matrix [[a,-b],[b,a]]. Each test has 84 complex quotient
monomials, hence 168 real columns. The exact FLINT rational ranks are

    F1: 232 rows, rank 168;
    F2: 210 rows, rank 168;
    F3: 236 rows, rank 168;
    F4: 310 rows, rank 168.

Thus no nonzero quotient in that finite space produces a Helmholtz
amplitude divisible by the tested F. These are exact finite-dimensional
exclusions, including quotients with Q(0)=0. For F1,F3,F4 the first
unsupported extension would be to arbitrary quotient degree. Nothing in
the rank computation proves that extension. F2 is independently covered
for every degree by Proposition 7.

### C. The simplest multi-atom alternative

Two distinct upward atoms cannot give a regular horizontal-tangent graph.
Write W=c1 exp(i[xi1 dot y+p1 z])+c2 exp(i[xi2 dot y+p2 z]), with
p_j=sqrt(k^2-|xi_j|^2)>0. At a zero at the origin c2=-c1. A critical graph
trace gives partial_y W(0)=i c1(xi1-xi2)=0. Unless both coefficients vanish,
xi1=xi2, and the positive branch then gives p1=p2. The whole wave is zero.
This is an exact first-jet obstruction for two atoms. It does not apply
to more atoms or their derivatives; the staged finite-jet construction
already shows why a finite-prefix argument cannot be extended casually.

## 8. Reproducibility, source applicability, and missing tools

`check_polynomial.py` uses exact Python Fraction arithmetic for a sparse
polynomial ring over Gaussian rationals, plus the already installed FLINT
fmpq matrix rank routine. Its 200 exact polynomial identity checks include
all transverse monomial data of degree at most ten in (2), the coefficient
degree bound, the two formal quartic elimination identities, and weighted
Euler/leading-PDE identities for weights d=2,4,6. The four ranks are kept
separate in `EXACT_POLYNOMIAL_CHECKS.json`.

An initial probe found that SymPy is not installed. No package was installed
or runtime changed. The derivation was implemented using exact arithmetic
already available. `ENVIRONMENT_PROBE.stdout.txt` retains that limitation.

Native theorem search and early public primary web search found related
Fischer-decomposition work, including arXiv:2209.03134, but supplied no
direct theorem for this complex drift polynomial problem. Only search
metadata and the abstract were consulted; that paper's proof was not
read or imported. Its harmonic Dirichlet setting is different from
L_k. The weighted leading argument here is proved in full, and does not
depend on an asserted Fischer decomposition or a support-factor theorem.
No absence of a search result is treated as a mathematical obstruction.

The foundational facts used above are finite polynomial unique
factorization/resultants, the analytic implicit/identity theorem, ordinary
polynomial division, and Green's identity on the explicitly bounded
smooth sets E. Each is applied with its hypotheses checked in the proof.
No nonlocal trace inverse, global Paley-Wiener factorization, or unproved
boundary regularity theorem is invoked.

## 9. Combined scoped theorem and exact remaining arrow

### Statement

For every fixed k>0 and every polynomial P satisfying L_k P=0, statements
1-4 of this helper's complete STATEMENT.md hold. In particular no amplitude
of total degree at most four has a regular real analytic graph zero with
horizontal tangent. For arbitrary amplitude degree, no nonzero such field
vanishes on a polynomial graph with definite leading homogeneous part, or
on a polynomial cylindrical graph. The exact finite divisor tests have
the bounded scopes stated in Section 7.

### Proof

Lemma 1 proves the polynomial representation, Lemma 2 proves the affine
case, Lemma 3 supplies the real polynomial factor needed for Proposition 4,
and its complete coefficient elimination excludes degree four.
Lemma 5 and the bounded-domain identities prove Proposition 6 for all
amplitude degrees. Proposition 7 covers cylindrical polynomial graphs.
The exact matrix construction proves precisely the four stated finite
counterattack exclusions.

### Scope and first open implication

The first open implication for this helper's larger single-atom question
is: every higher-degree real irreducible polynomial factor F of a solution
of L_k P=0, carrying a regular real critical graph germ, must force P=0.
The proved graph classes do not exhaust such factors; the rational and
indefinite examples illustrate the remaining geometry. No arbitrary-degree
claim follows from their finite ranks.

Even resolving that single-atom implication would not prove LG for general
compactly supported finite-order distributions. These entire auxiliary
waves are also not automatically physical exterior total fields with the
prescribed coefficient-one plane incident field. No complete bounded zero
wall or distinct admissible physical equal-far-field pair is constructed.
No uniqueness assertion for all original admissible obstacles is proved.
Root verification and original-target adjudication are outside this helper.
