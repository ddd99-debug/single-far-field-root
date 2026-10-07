# Complete hostile audit of the three-axial-monopole theorem

Contract A_INDEPENDENT_RELAY_V1_20260908; A; configured Astra/ultra.
This is a separate author-side mathematical audit, not a native verdict.

**Finding:** no substantive mathematical error or bearing proof gap was
found in the complete twelve-section proof at the exact scope stated.
Mandatory mathematical corrections: none. The original inverse-obstacle
Goal remains unresolved.

The audited theorem excludes embedded C1 two-dimensional zero patches
for one coefficient-one plane wave plus exactly three distinct real
outgoing monopole centers on an axis parallel to its unit direction.
The amplitudes may be arbitrary nonzero complex constants, the distinct
heights are unrestricted, and k is any fixed positive number. This audit
does not extend that conclusion to arbitrary source configurations,
infinite expansions, or the original full physical class.

## Frozen input and actual review

The lead-controlled author proof was hashed, copied before review, and
checked unchanged during copying. The copy is AUTHOR_PROOF_SNAPSHOT.md.
Its SHA-256 is

    b85e3b7ab47bb9e268f068dd1383e99e4477c643cf1d27d9e3d7d27f6b558615.

SNAPSHOT_BINDING.json records the exact source and observation. The
entire copy and certificate source were read. The prior root read and
other verifier statuses were not used as mathematical premises.

The certificate was run only after copying its program into this audit
directory, because it writes its output next to the program. The replay
exited zero and reproduced the author's output byte for byte. The
independent checks below go beyond that coefficient replay.

## 1. Coordinates, normalization and basic phase equations

Since the three centers lie on a line parallel to the unit d, they have
the asserted common perpendicular component and distinct real heights:
a_j=a_perp+A_j d, with a_perp perpendicular to d. No assumption that
the axis passes through the origin is made. The coordinate
z=d.x retains the original incident wave exp(ikz), without a phase or
coefficient adjustment. For rho>0 all distances are positive and analytic:

    r_j^2=rho^2+(z-A_j)^2.

The field is independent of azimuth. Every nonempty C1 surface patch
has an off-axis point, since the axis has dimension one.

For actual real points, b_j/v_j is exactly conjugate(v_j), because
b_j=abs(c_j)^2/r_j^2 and v_j is the source-to-plane ratio. With
unit-modulus p, the prescribed G_rho and G_z equal U_rho/p and U_z/p
without using U=0. Their tilded expressions are their conjugates on
the real locus. Thus the two zero equations and the rank residual are
correct. After complexifying an arc, the rational expressions b_j/v_j
replace conjugation; no antiholomorphic parameter is introduced.

## 2. Lowest-order extraction really covers singular surface zeros

Off the axis the cylindrical projection has a one-dimensional kernel.
A two-dimensional surface tangent space contains a direction outside
that kernel. A C1 curve in that direction has a locally regular
embedded projected arc after shrinking; a nonzero coordinate derivative
gives local injectivity by the one-dimensional inverse function theorem.

On the connected meridian domain, f=Re U is not identically zero:
at z=0 its value tends to one as rho tends to infinity. All its
vanishing orders are therefore finite. Its orders on the projected
zero arc are positive integers, so they have an attained minimum m.
Every derivative of order less than m vanishes along that arc. At a
point of order m, choose a nonzero derivative D^alpha f and one index
j with alpha_j>0. Then

    g=D^(alpha-e_j) f

vanishes along the arc and has a nonzero j-th derivative at the chosen
point. This explicitly supplies the regular analytic level curve.
The contained regular C1 arc is locally open in it, so an analytic
subarc still consists of zeros of U. Even if the initial parameter
interval were presented with an endpoint, one can move into its
interior where the same nonzero gradient persists and take an open
subarc.

This argument neither assumes that the original surface is analytic
nor assumes that the real differential of U has rank one. Once the
regular analytic meridian zero arc has been found, its nonzero tangent
annihilates the two real component differentials; their rank in the
two meridian variables is at most one. Thus every equation (3.6)
holds even in the rank-zero case.

## 3. The cubic and all projective boundary points

Eliminating v3=-1-X-Y and clearing the nonzero torus denominators gives

    F=XYZ+b1 YZ+b2 XZ+b3 XY,

with exactly the coefficients in (5.3). The projective equation

    C=V1 V2 V3-S(b1 V2 V3+b2 V1 V3+b3 V1 V2),
    S=V1+V2+V3,

corresponds to v_j=-V_j/S on S!=0.

On the torus chart, the constrained gradient vanishes only if
b_j/v_j^2 has a common nonzero value tau. With positive real square
roots of b_j and a complex square root of tau, each v_j has the
displayed signed form. The two sum equations then imply

    (sum_j s_j sqrt(b_j))^2=1.

This is impossible when the sum of the positive square roots is less
than one. The calculation also excludes a zero signed sum, which
would force the nonzero square root of tau to vanish.

On a coordinate side, the equation is the displayed product
-b1(V2+V3)V2V3=0, or its cyclic counterpart. On S=0 only the same
three points [0:1:-1] and permutations occur. Thus the omitted locus
consists of exactly the three coordinate vertices and those three
points at infinity. There is no additional boundary chart left over.

At the representatives the gradients are respectively

    (0,-b3,-b2),  (b1-1,b1,b1).

They are nonzero for all positive b_j, including b1=1 in the second
formula. Cyclic permutations cover every remaining point. The smooth
projective cubic is irreducible over C: any two distinct positive-degree
projective plane components intersect, where a product equation has
zero gradient; a repeated component is also singular. Its affine
polynomial F is therefore irreducible as well.

## 4. Fixed physical parameters in the large-radius test

The argument fixes the actual beta_j, A_j and k and varies only rho at
the fixed height z=A2. It does not replace the three b_j by independently
chosen small parameters. With s=1/rho they are analytic in s squared
and of order s squared.

For any fixed real T not equal to 0 or -1, the s=0 equation in Z has
derivative -T(1+T) at Z=0. Substituting Z=-b3 into F gives a residual
of order s to the fourth, and the derivative remains nonzero. Hence
the real implicit branch satisfies

    v1=T, v3=-b3+O(s^4), v2=-1-T+b3+O(s^4).

All v_j are nonzero for small positive s, and the corresponding w_j
are bounded with w1,w2=O(s^2), w3=-1+O(s^2). Positivity of beta3
ensures the leading v3 is nonzero; all amplitudes are assumed nonzero.

The expansions of m and n follow directly from
rho/r_j=1+O(s^2) and 1/r_j=s+O(s^3). Keeping both incident terms,
independent multiplication gives

    mathcal R = k^2 s(S_v-S_w)-2ik s+O(s^2).

For T=1 the leading S_v-S_w is real. Thus the real part of
mathcal R/(2i) is -ks+O(s^2), which is nonzero for sufficiently small
positive s. In particular, symmetric heights, for which the leading
imaginary bracket may cancel, do not remove this real obstruction.
No uniform estimate in T near its forbidden values is needed.

At the same sufficiently large rho the sum of sqrt(b_j) is less than
one. This supplies, for every fixed admissible set of physical
parameters, a smooth irreducible phase cubic on which the rank residual
is not identically zero.

## 5. H is polynomial and its relevant leading degree survives

Starting with G_rho tilde(G_z)-tilde(G_rho)G_z gives the two negative
incident terms in (7.1) and the coefficient

    b_l(m_j^+ n_l^- - n_j^+ m_l^-)

for v_j XYZ/v_l. After clearing denominators these are genuine
polynomials. The separate X and Y degrees are at most three, even
though the first term can have total degree four.

The coefficient of Y cubed can contain X only through that first
term. Indeed XYZ has Y-squared coefficient -X, while the linear
sum of m_j^+ v_j has Y coefficient m2^+-m3^+. Their contribution is

    ik X(m2^+-m3^+).

The remaining terms have total degree at most three, so their
Y-cubed coefficients are independent of X. At z=A2,
r2=rho and r3>rho because A3 differs from A2. Their imaginary
m^+ parts, k rho/r_j, differ, so this coefficient is nonzero.
Thus H has true Y degree three at the chosen sample; F has true
Y degree two.

The constructed torus point has XYZ nonzero and mathcal R nonzero,
so H is nonzero there while F vanishes. Irreducibility of F implies
that F does not divide H. Gauss's lemma then gives coprimality over
C(X): F has positive Y degree and is primitive as an irreducible
element of C[X,Y]. A denominator in C(X) cannot introduce a common
factor that was absent in the polynomial ring.

## 6. Resultant: specialization and degree drops are safe

The displayed 5-by-5 Sylvester matrix is correct for degree bounds
two and three. At the large-radius sample those are the true degrees,
and coprimality makes its determinant a nonzero element of C(X),
therefore a nonzero polynomial in X. This does not assert that the
determinant is nonzero at the particular value X=1; only its polynomial
nontriviality is needed.

There is a direct check of the universal Bezout assertion. If S denotes
the displayed matrix, then

    S (Y^4,Y^3,Y^2,Y,1)^T = (Y^2 F,Y F,F,Y H,H)^T.

Multiply by the adjugate and take the last coordinate. Its left side
is det(S), and its right side is A F+B H with polynomial A,B. This
proves the Bezout identity without dividing by any leading coefficient.
It survives every coefficient specialization and every degree drop.
In particular a common finite root makes the determinant vanish, even
where the generic coprimality equivalence is unavailable.

Each determinant term uses three F entries of X degree at most two
and two H entries of X degree at most three, giving the stated upper
degree bound twelve. No omitted higher coefficient is needed in D.

## 7. D is one proper global Nash constraint

All coefficient formulas use the positive real distances on rho>0
and their nonzero powers as denominators. Consequently they are
globally analytic complex Nash functions on the connected meridian
domain. Their real and imaginary parts are real Nash functions;
constant conjugates cause no parameter conjugation.

The sum of the coefficient absolute-value squares is positive at
the sample where the resultant is a nonzero polynomial. Also b1<1
there. Thus the displayed D is not identically zero. At any real
point with D nonzero, b1 differs from one and at least one actual
resultant coefficient is nonzero. This is a single global constraint,
not an assumption that a generic zero-dimensional phase fiber persists
on every actual curve.

## 8. The exceptional-set algebraic arc alternative

A nonzero Nash function has a minimal polynomial over R(rho,z) with
nonzero constant coefficient; otherwise irreducibility would force the
function itself to be zero. Clearing denominators gives a nonzero
polynomial constant term P0. The cleared analytic identity holds
globally by connected analytic continuation. Thus every zero of the
Nash function is a zero of P0, including points at which the initially
used rational coefficient denominators vanished.

If a nonzero real polynomial vanishes along the regular analytic arc,
one of its finitely many irreducible factors vanishes identically
there. This follows from the integral-domain property for analytic
functions on a connected parameter interval. The real irreducible
factor is reduced after complexification in characteristic zero.
Its plane-curve singularities are finite: use a nonzero partial
derivative on each irreducible component and the finite intersections
of distinct components. The regular nonconstant arc cannot consist
of finitely many points.

At a nonsingular real point, the polynomial implicit function theorem
gives an analytic algebraic graph. The original arc is locally open
in it, yielding a Nash subarc that still consists of actual zeros.
Thus the alternative D identically zero along the analytic arc is
fully treated; no generic phase-Jacobian hypothesis has returned.

## 9. Specialization to the actual analytic curve

If D is not identically zero on the arc, a subarc can be chosen with
D nonzero throughout. For its meromorphic-germ field, K=C(rho(t),z(t))
has transcendence degree at most two. A field generated by two
one-variable analytic germs need not have transcendence degree one;
the proof correctly keeps the bound two. Adjoining the three square
roots gives an algebraic extension K'.

Every coefficient of F,H,R belongs to K'. At the selected base point
some a_nu is nonzero, so it remains a nonzero germ and the polynomial
R over K' is not zero. The actual phases are nonzero holomorphic
germs. Their real zero/rank identities complexify using the rational
formal conjugates. The universal Bezout identity gives R(v1)=0 and
hence algebraicity of v1 over K'.

After substituting v1, F cannot become the zero polynomial in Y.
If its leading coefficient vanishes as a germ, v1=-b1, and the
constant coefficient is b1 b2(1-b1), a nonzero germ. Otherwise the
leading coefficient already is nonzero. Thus v2 is algebraic over
K'(v1), and v3=-1-v1-v2 is algebraic too.

This proves the claimed finite-fiber algebraicity along this actual
curve. It handles both coefficient specialization and possible leading
degree loss explicitly, and does not infer actual-curve behavior from
one generic spatial fiber.

## 10. Ax: exact source, field inequality and signed-product nontriviality

The remote tool could not fetch the complete 47 MB ICM volume because
of its response-size limit. I therefore read the existing archived
three-page extract and visually inspected the original printed page
483 rendered from that volume. The image confirms statement (SF):
for Q-linearly independent f_j in t C[[t]], the transcendence degree
over C of C(f_j,exp f_j) is at least m+1. The text identifies this
formal statement as a consequence of the following theorem.
This is the proved formal result, not numerical Schanuel.
[Ax, original ICM proceedings, pp. 483–485](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The archived source hashes checked in this audit are:

    Extract PDF: ff8c3abb1e4e416677f409b9aa7cb5b783c01047253a4b10b7b5b6f38141d2b3
    Printed-page image: 59b3bace8351cbb263c3ffbbf82c92e2bcfe630454553c30dca042b55b655a6c

No claim to reading the complete Annals article is made.

By Section 9, h_j=ik(r_j-z) and their exponentials all lie in an
algebraic extension of K', whose transcendence degree is at most two.
Subtracting constant terms and rescaling exponentials by the resulting
nonzero constants does not change this bound. If the three centered
series were Q-independent, Ax would give at least four, a contradiction.
The resulting rational relation has a real constant B after dividing
by ik and evaluating on the real arc.

The signed product in (10.5) is invariant under each independent
root sign change. Its expanded root variables therefore have only
even powers, so substitution of the squared distances gives a genuine
real polynomial. The weighted degree gives the stated bound eight,
regardless of zero entries of q or repeated factors.

To check that it is not the zero polynomial, suppose one signed factor
were an ambient analytic identity. The large-rho expansion at every
fixed real z first gives sum(q_tilde)=0, then Qz+B=0 for every z, and
then sum(q_tilde_j (z-A_j)^2)=0. The resulting three moment equations
are precisely the Vandermonde system for distinct A_j and force every
q_tilde_j to vanish. This contradicts nonzero q. Every signed factor
is a nonzero analytic function on the connected meridian domain;
their finite product is nonzero there. Thus it is a nonzero ambient
polynomial vanishing on the actual arc, so the algebraic-arc argument
of Section 8 applies.

Both alternatives really lead to a Nash meridian zero subarc.

## 11. Algebraic-exponential finishing step

The minimal-relation proof works on a common compact algebraic
covering carrying all finitely many phases and coefficients. Normalize
one nonzero term to 1. Differentiation with respect to a nonconstant
meromorphic coordinate keeps all derivative coefficients meromorphic.
If any derivative coefficient is nonzero, the resulting relation uses
strictly fewer original phase classes, contrary to minimality.

Thus db_j/b_j=-dg_j for every remaining phase difference. These are
global meromorphic differential identities by continuation. A logarithmic
derivative has at most simple poles; a nonconstant meromorphic g_j on
a compact curve has a pole whose differential has order at least two.
Consequently all differences would be constant, contradicting their
distinct phase classes. The single-term case is impossible immediately.
This validates the needed exponential independence.

The actual Nash-arc identity therefore cancels separately within each
constant-difference phase class. The incident coefficient is one, so
its class must include a source. For that nonempty set of sources,
r_j-z is constant and the displayed rational function of z vanishes.
That rational function tends to one at infinity, so it is not zero
identically. Its denominators do not vanish on the real arc because
r_j>0 there.

If z varied, its continuous real range would contain an interval of
zeros of this nonzero rational function. Thus z is constant, and at
least one r_j is constant. The identity
r_j squared=rho squared+(z-A_j) squared with rho>0 makes rho constant.
This contradicts the regular nonconstant meridian arc. It is stronger
than merely obtaining a curve in physical space: axial symmetry has
reduced the relevant curve to the two meridian coordinates.

## 12. Exact computation, scope and optional simplification comment

The sparse polynomial code uses Fraction coefficients, nonnegative
integer exponent tuples, exact addition/multiplication/differentiation,
and explicit substitution. Its checks cover the cubic, both projective
gradients, separate degree bounds, the X Y-cubed coefficient, the
vertical constant coefficient and the leading rank numerator.
The degree-twelve report follows from the checked coefficient degree
bounds and the displayed determinant rows.

The byte-identical copied program ran with the existing Python
interpreter, exited zero, and reproduced POLYNOMIAL_CHECK_OUTPUT.txt
byte for byte. CERTIFICATE_BINDING.json records the script and output
hashes. These computations certify the listed identities only; the
analytic and transcendence arguments were reviewed separately above.

During this audit I noticed a possible shorter route for this same
three-center statement: after the two sum equations, F(v1,v2)=0 is
already a universally nonzero polynomial over K', since its highest
degree coefficients include -1. Thus the phase field has transcendence
degree at most one over K', and at most three over C. This weaker
upper bound is already inconsistent with Ax's lower bound four.
It appears to bypass the rank/resultant part of the argument. This
comment is not substituted for the audited frozen proof, and no
extended theorem is claimed in this audit; a separate author is
developing that simplification under the controller's coordination.

The actual proof audited here uses all its supplied twelve sections
and closes its own singular-phase branches correctly. It does not
import the earlier M26 unqualified phase-transport equivalence.
Arbitrary source geometries, infinite expansions, and original obstacle
uniqueness remain outside its conclusion.

No native call, recursive worker, installation, publication, or B action
was performed. The original author proof and certificate bytes were
preserved. This is an author-side independent review with prior team
participation disclosed, not a project-final nonauthor certification.
