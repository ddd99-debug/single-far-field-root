# Independent hostile audit: finite real point jets

Contract: A_INDEPENDENT_RELAY_V1_20260908. A only.

## Finding and exact input

No substantive mathematical error or bearing proof gap was found in all
twelve sections of FINITE_REAL_POINT_JETS_NO_SURFACE.md, frozen SHA-256
d0ecc62d305cef8cf219f4b120fc75665b980d2b1bf7c96dbdbb462f8b7fdbeb.
Mandatory mathematical repairs: zero.

The initially assigned hash e1416a... had already changed when this audit
first read the source. The difference was immediately reported to the
controller, who confirmed d0ecc62... as the formal freeze. This audit is
bound solely to that actual frozen input. A byte-identical snapshot is
saved alongside this report; the author source was not modified.

This is an independent mathematical audit, not a native verifier
verdict. The predecessor monopole proof and its verdict were not used as
premises. The argument below rechecks the common analytic, field, and
synchronization steps, in addition to the multipole-specific extensions.
No recursive agent, native request, publication action, environment
installation or B action occurred in this audit.

The conclusion concerns finite exact real point jets and the specified
explicit Laurent-amplitude class. It does not establish the original
single-far-field uniqueness goal, nor does it justify passage to an
infinite source expansion or a limit of finite sums.

## 1. Statement, normalization and auxiliary class

The theorem quantifies over k>0, unit d, finitely many distinct real
centers, arbitrary finite Cartesian derivative orders, and arbitrary
complex coefficient arrays. Zero arrays and nonzero arrays with zero
exterior contribution are allowed and explicitly treated. The incident
coefficient stays exactly one. Translation differentiations with
respect to the source center produce the sign (-1)^|alpha| and can be
absorbed in the arbitrary coefficients; the Green normalization factor
1/(4 pi) can likewise be absorbed.

The theorem rules out embedded C1 two-dimensional zero patches away
from the centers. Every nonempty smooth boundary disjoint from those
centers contains such a patch, so the stated boundary consequence is
valid without any extra topology or convexity assumptions.

The auxiliary amplitudes are fixed elements of
C[x-a_j,r_j,r_j^{-1}], evaluated on the positive real-distance branch,
and decay uniformly as O(|x|^{-1}). Their coefficients are constants.
These expressions are analytic and Nash on all of the complement of
their own center. The explicit algebraic representation is stronger
than arbitrary Nashness, and is used exactly where the slice-field
argument requires it. The separate wide lemma only assumes a Nash
surface and does not silently extend the full smooth theorem.

No Helmholtz assumption is used for that auxiliary class. This is a
legitimate strengthening of the model lemma, not a replacement of a
physical hypothesis by an unproved consequence.

## 2. Actual Ax statement and background algebraic facts

The invoked result is the proved one-variable formal statement (SF):
for Q-linearly independent f_1,...,f_m in t C[[t]],

    trdeg_C C(f_1,...,f_m,exp(f_1),...,exp(f_m)) >= m+1.

Every application subtracts the constant terms. This exact inequality
and Q-independence, rather than a numerical Schanuel conjecture or
several-variable Ax statement, are sufficient.

The Ax-authored primary source was directly checked during this
auditor's immediately preceding source audit, including visual
inspection of printed page 483. That check is reused here; it is not a
claim to have freshly read the inaccessible full Annals article.
The statement is printed as (SF), and Ax immediately identifies it as
a consequence of his following theorem.

Primary source: James Ax, "Transcendence and differential algebraic
geometry", ICM Nice 1970, volume 1, pp. 483--485:
[original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).
The archived three-page extract SHA-256 is
ff8c3abb1e4e416677f409b9aa7cb5b783c01047253a4b10b7b5b6f38141d2b3,
and the inspected page-483 image SHA-256 is
59b3bace8351cbb263c3ffbbf82c92e2bcfe630454553c30dca042b55b655a6c.

Composition and restriction of analytic semialgebraic functions by a
Nash chart preserve these properties. Local complexifications are
holomorphic algebraic germs. The proof only needs these elementary
Nash facts in its finishing and polynomial-extraction steps; direct
Laurent membership handles the possibly non-Nash slice chart.

## 3. All-order Green recurrence, decay, and zero contributions

Set xi=x-a, r=|xi| and omega=xi/r. The differential identities in (3.3)
are valid for every r>0. If

    d^alpha(e^{ikr}/r)
      = e^{ikr} sum_{p=0}^{|alpha|} r^{-1-p} P_{alpha,p}(omega),

then differentiating one summand has two contributions. Differentiating
the exponential leaves the radial index unchanged and contributes
ik omega_l P_{alpha,m}. Differentiating the radial-angular part with
p=m-1 gives

    d_l[r^{-m} P(omega)]
       = r^{-m-1}[T_l P - m omega_l P].

This is precisely recurrence (3.4), with the radial coefficient -m;
the base case and out-of-range-zero convention cover m=0 and the final
index. T_l sends polynomials to polynomials. Induction therefore
establishes (3.1) for every finite multiindex, not only the computed
orders. At m=0 the recurrence immediately gives
P_{alpha,0}=(ik)^|alpha| omega^alpha.

Substituting omega=xi/r makes each term a finite Laurent polynomial in
xi and r. It is analytic away from a. Each of the finitely many angular
polynomials is bounded on S2, giving uniform O(r^{-1}) decay; fixed
translation gives r comparable with |x| at infinity. Finite sums
preserve these properties even when their leading terms cancel.

I checked the first derivative and Hessian explicitly. The stated
Hessian has respectively the radial coefficients
-k^2 omega_l omega_m,
ik(delta_lm-3 omega_l omega_m), and
3 omega_l omega_m-delta_lm. Taking the trace leaves -k^2/r.
The stated Helmholtz identity and commutation of Cartesian derivatives
follow away from the center.

The outgoing assertion is also justified: the fixed-center expansions
of r_j, 1/r_j and omega_j in 1/R are differentiable in R uniformly in
direction. Substitution in the finite exact formula gives
e^{ikR}(R^{-1} f(theta)+O(R^{-2})) with its differentiated remainder.
Thus (d_R-ik)u^s=O(R^{-2}). This assertion is not used as an additional
premise of the no-zero-surface argument.

A nonzero coefficient array can indeed represent the zero exterior
function, for example through (Delta+k^2)G. Combining contributions at
each center and deleting an identically zero actual amplitude preserves
the exact function away from the original centers. The retained formula
even extends analytically through deleted centers; the sought patch
already avoids the original center set. If no centers remain, the
incident exponential is nonzero, settling N=0.

### Exact supplementary replay

The author's script was copied into this audit directory before
execution because it writes an output file beside itself. Only the copy
was run, using the existing Python executable
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe.
No package installation or environment change was needed.

I inspected the complete script. It uses sparse polynomials with
integer coefficients in three angular variables and L=ik. Its reduction
of omega_3^2 to 1-omega_1^2-omega_2^2 is an exact reduction modulo the
sphere relation. The assertions check the first two formulas, trace,
leading terms and agreement of alternative derivative paths through
total order four (35 multiindices). The script contains no numeric
sampling and no replacement of the all-order induction by computation.

All assertions passed. Replay output is byte-identical to the copied
author output:

    script SHA-256:
    d73f11c5754b75fe7588c67b41b665fdd1e547ef8ae6dfb800821152d51271dc
    author and replay output SHA-256:
    4b3a892b33a775e2bd5001331c897a78419df6796a3b918437eb1dca2e0fd83a

This is only an algebraic consistency check of that finite scope.

## 4. Analytic and polynomial regularization

A nonzero analytic function on a connected open domain has finite
vanishing order at every point. The set of these finite positive orders
on a nonempty zero surface has an attained minimum m. Every derivative
of order below m vanishes at every surface point. At a point realizing
m, remove one differentiation from a nonzero order-m derivative.
The resulting g vanishes on the whole surface and has nonzero gradient
at that point.

The analytic implicit function theorem supplies a regular analytic
level surface. The given C1 surface has the same tangent dimension and
lies in it, so the inclusion has invertible tangent derivative and is
locally open by the C1 inverse function theorem. This supplies a
genuine analytic zero subpatch even if the original Re U and Im U
gradients both vanish everywhere on the original surface.

When the starting function is polynomial, so is g, giving a regular
polynomial level and a Nash subpatch. No nonsingularity of the original
polynomial zero set is assumed.

For a nonzero real analytic Nash function B, its minimal polynomial
over R(x) has nonzero constant coefficient: otherwise irreducibility
would force the polynomial T and hence B=0 as an algebraic element.
Clearing denominators yields a relation with a nonzero polynomial
constant coefficient. The cleared relation holds on a nonempty open
set and extends across denominator zeros to the connected domain by
analytic identity. Consequently every zero of the actual branch B
lies in that nonzero polynomial zero set.

These arguments treat arbitrary singular polynomial constraints
without assuming a regular point exists on the originally supplied
constraint.

## 5. Algebraic-exponential independence on a Nash patch

The generic-line restriction is justified by finitely many proper
algebraic exclusions of complex directions. For each nonzero
coefficient and each nonconstant phase difference, a nonzero leading
Taylor polynomial ensures that its restriction stays nonzero or
nonconstant. For a chosen polynomial equation of an algebraic germ,
at least one nonzero coefficient likewise survives on a generic line,
so the restricted polynomial equation is still nonzero. This prevents
the specialization problem of retaining only an identically zero
equation on the line.

The resulting one-variable algebraic germs can be placed on a common
connected compact nonsingular algebraic curve. They are meromorphic
there. Choose a relation with the fewest nonzero exponential terms and
normalize one term to 1. Differentiation gives a relation with fewer
terms unless all differentiated coefficients vanish. Thus each
remaining nonzero meromorphic b and nonconstant phase difference g
satisfies db/b=-dg.

A meromorphic logarithmic derivative has at most simple poles. A
nonconstant meromorphic g on a compact curve has a pole of some order
m>=1, where dg has order m+1. This contradicts the differential
identity. Working with a meromorphic coordinate is harmless: the
identity is initially local and extends as a meromorphic differential
identity over the connected curve.

The resulting independence is by classes modulo additive constants,
which is exactly the grouping used later. It does not incorrectly
declare independence of exponentials whose phase differences are
constant.

## 6. Incident-phase paraboloids and all geometric degeneracies

For a real center a=(b,a_parallel) in coordinates parallel and
perpendicular to the unit d, the equation r-z=beta is equivalent to
r-(z-a_parallel)=gamma with gamma=beta+a_parallel.
The triangle inequality gives gamma>=0. At gamma=0 the zero set is
the forward axis ray, including its endpoint if the center were
allowed. It cannot contain a two-dimensional patch. Thus any such
patch requires gamma>0.

Squaring then gives exactly

    z=a_parallel+(|y-b|^2-gamma^2)/(2 gamma).

On this graph r's proposed value is
(|y-b|^2+gamma^2)/(2 gamma)>0. Therefore squaring introduces no
extraneous branch. The graph is connected over all R2, unbounded,
real analytic, and misses its own center.

Two such paraboloids containing the same embedded two-dimensional
patch agree on an open planar projection of that patch. Equality of
their quadratic graph polynomials successively gives equal gamma,
equal transverse center b, and equal longitudinal center a_parallel.
They therefore belong to the same real center.

This covers arbitrary distinct-center geometry; no axial,
noncollinear, generic-position or pairwise-rank hypothesis is hidden.
In particular, an incident-phase class can contain at most one
retained source on any two-dimensional patch.

## 7. Wide Nash finishing lemma and continuation

On a Nash chart all phases and amplitude restrictions are algebraic
analytic germs. Terms with identically zero restricted amplitudes may
be removed. Algebraic-exponential independence forces the coefficient
of the incident phase class to vanish. Because its incident coefficient
is 1, this class must contain a source. Section 6 says it contains
exactly one distinct center.

For that center, r_j-z=beta_j and
A_j=-exp(-ik beta_j), a fixed nonzero number. The chart is locally open
in the entire connected incident-phase paraboloid. The amplitude A_j
is real analytic at every point of that paraboloid since the
paraboloid misses a_j. Analytic identity therefore extends the constant
amplitude to the whole paraboloid.

This continuation does not continue the total field through other
centers. It continues only A_j, whose stated domain excludes its own
center alone. Thus intersection of the paraboloid with another center
does not interrupt the argument. Its unbounded part contradicts the
uniform decay of this same A_j.

Both own-center-only analyticity and decay have been stated, proved for
finite Green jets, and used explicitly. Omitting either would invalidate
this finishing proof; the current input omits neither.

## 8. Nonvanishing-amplitude reduction and N=1

On the complement of finitely many retained centers, Re U is
nontrivial: along a ray t e with e perpendicular to unit d, the incident
plane is exactly 1 and the finite source sum tends to zero. The ray
avoids every center for sufficiently large t. The domain is connected.
Section 4 therefore gives an analytic zero chart from any proposed C1
zero surface.

If a retained amplitude vanished identically on that chart,
|A_j|^2 would be a globally nonzero real Nash function vanishing on it.
The polynomial constraint and regularization of Section 4 would
produce a Nash subpatch of the same zero surface, contradicting the
already independently proved Section 7. This is not circular: that
lemma assumes a Nash patch and needs no full analytic-to-Nash slicing
argument.

Thus every restricted amplitude is nonzero as an analytic function.
A finite product of nonzero analytic functions on a connected chart
is nonzero. Selecting a point off its zero set and shrinking the chart
makes every amplitude pointwise nonzero, as required for division by
A_j and v_j later.

For N=1, |U=0| gives |A_1|^2=1. The real Nash function
|A_1|^2-1 is nonzero globally because it tends to -1 at infinity.
The same extraction and Section 7 give a contradiction. No phase
Jacobian argument or slice-field count is applied outside its N>=2
range. Together with N=0, this closes every small-N case.

## 9. Explicit slice field, formal conjugation and degree count

The fixed intervals I=B=(-a/4,a/4) and Lambda=(-1,1) put every
(s,lambda s+b) inside O=(-a,a)^2; the second coordinate even has
absolute value below a/2. Every slice is regular, since its first
graph coordinate is s. The original physical coordinate z=d.x is
retained after the orthonormal graph parametrization.

For each fixed pair of real parameters, K0=C(s,F_slice) has
transcendence degree at most 2, with no assumption that F_slice is
algebraic. All three physical coordinates and z belong to it.
Each positive r_j satisfies its actual quadratic distance equation,
so adjoining the finitely many distances is algebraic.

The amplitude membership in K is direct: substitute coordinates and
nonzero distances into its fixed Laurent expression. Conjugating
constant coefficients yields A_j^# in the same K and agrees with
the real-slice complex conjugate. Thus b_j=A_j A_j^# belongs to K.
No ambient algebraic equation is being specialized and then assumed
nonzero. This is the decisive reason the present slice proof is
restricted to the explicit amplitude class.

On the real slice v_j=A_j exp(ik(r_j-z)) is nonzero and
its complex conjugate is exactly b_j/v_j. Both zero equations
continue as holomorphic germs using this formal expression.
No conjugation of the complex parameter, or Hermitian rather than
bilinear complexified distance square, is used.

Eliminating v_N and clearing denominators gives the stated polynomial.
Its degree-N homogeneous part is
-(sum_{j<N} T_j) product_{j<N} T_j.
Every b term has degree at most N-1. The coefficient -1 of
T_1^2 T_2 ... T_{N-1} survives every spatial-slice specialization,
including N=2 where that monomial is T_1^2.
The N-1 generators therefore have at least one nonzero polynomial
relation over K, giving relative transcendence degree <=N-2 and total
degree <=N. No claim that the polynomial defines a finite fiber is
needed or made.

All h_j lie in K, and exp(h_j)=v_j/A_j lies in the enlarged field.
If the N centered series h_j-h_j(0) were Q-independent, Ax SF would
give degree >=N+1, contradiction. Hence each fixed slice has a nonzero
rational vector whose h-combination is constant as a germ. The
directional derivative identity continues along the same real
connected interval I. A uniform complex radius in the two slice
parameters is not required.

## 10. Fresh check of both synchronization arguments

For fixed lambda, define B_q with the derivative identity required for
every s in the common I. The preceding analytic continuation gives
the countable covering B=union B_q. Some B_q is uncountable. A
countable compact exhaustion of the open interval B puts uncountably
many of its points in a single compact interval lying strictly inside
B, so this same set has an interior accumulation point.

For each fixed s, the expression as a function of b is analytic on B
and zero on that same B_q. The real-analytic one-variable identity
theorem makes it identically zero. This holds for every s; no
uncountable intersection of separately chosen sets is being taken.
The determinant-one map (s,b) -> (s,lambda s+b) has open image inside
the same chart O. Connected analytic continuation extends the
directional identity to all of O.

For every lambda in the uncountable common interval there is now a
nonzero rational q whose identity holds on the entire same O.
Countably many rational vectors imply that one vector works for two
distinct slopes. Subtraction yields both partial derivatives zero
on O, hence a constant H_q.

The order of these steps matters: globalization to O occurs before
the second pigeonhole argument. The current proof respects this
order. It also synchronizes derivatives, not unspecified additive
slice constants. Dividing the resulting identity by ik produces a
real constant because every real-chart r_j-z and q_j is real.
No generic phase rank, several-variable Ax result, or unproved
uniform choice of q is used.

## 11. Nontrivial distance relation and Nash contradiction

The synchronized B(x)=sum q_j|x-a_j|-(sum q_j)d.x-B0 is real
analytic and Nash on the connected complement of the retained
centers. It cannot be identically zero there. Pick a nonzero q_j
and a small ball about its center containing no other center.
If the relation were identically zero, q_j|x-a_j| would equal a
real analytic function extending across that center. Continuity
extends the equality to the center, where the norm is not
differentiable. The other distance terms are analytic there,
so they cannot cancel this cusp.

The argument requires exactly distinct real centers, and covers
all such geometries. Neither complex centers nor coincident
uncombined centers are included.

Apply the Section 4 minimal-polynomial constant-coefficient
argument to this actual nonzero analytic branch. The resulting
nonzero spatial polynomial vanishes on the entire graph.
The minimum-order polynomial regularization gives a nonempty
Nash subpatch of the actual total-field zero surface. Section 7
then gives the contradiction. This completes the N>=2 case,
with N=0,1 already handled.

## 12. Dependency, computation and scope assessment

The proof contains all mathematical steps of its multipole extension.
The predecessor monopole proof is acknowledged as provenance, not
substituted for any new step or treated as an axiom through its verdict.
The precise external bearing theorem is Ax SF; the all-order Green
calculation, polynomial constraint arguments, synchronization and
Nash finishing are supplied in this manuscript.

The finite order-four program check has been independently replayed
and its exact scope is honestly stated. It does not certify the
analytic theorem, establish an infinite-order computation, or replace
the induction. No floating-point numerical premise enters the proof.

The wide Nash finishing lemma does not give a full smooth-surface
theorem for arbitrary Nash amplitudes: that larger class is not
claimed in the main slicing argument. The own-center analytic domain
and uniform decay requirements are explicit. A compact whole
Dirichlet boundary would give a forbidden patch only when the field
has one of the stated exact finite representations away from its
centers. Arbitrary physical scattered fields need not have such
representations.

No mandatory correction was identified. This scoped result does not
provide an original-class uniqueness proof or an exact physical
same-far-field counterexample. The original Goal remains unresolved.
