# M55 independent scope and interface audit

This is a bounded independent read of the combined M55 statement and the
new carrying portions of its complete proof. It is not the fresh native
verification of M55, and it does not report or anticipate that process's
verdict. The author of this audit previously contributed to the canonical
first-order construction and several earlier interface arguments. This is
therefore not a history-blind independent re-verification of all M48
dependencies. No numerical computation or verifier was rerun.

## 1. Bound input and conclusion

The exact observed input is preserved as `M55_statement.md` and
`M55_proof.md`. The first observation was at
2026-09-09T01:34:48.526180+00:00. Their respective SHA-256 values are

- `b8ee21956fc762ba10c4b775da7340ab6d3cb219ef2aa90baf9c91575f8b0735`;
- `f4df34a9f90046e6572aa07421ede8fbc265e5d42687a67a15d0cf1b404d6e28`.

One literal scope correction is required: C and D must explicitly require
a nonempty connected open shell and a nonempty outer obstacle. The original
admissible class must not silently be redefined to exclude the empty set.
If both obstacles are empty and the empty shell is allowed by the word
"connected", all entire incidences have the same zero scattered far field,
whereas the shell eigenspace is zero and the boundary Cauchy map is zero.
The asserted injection in C and injectivity in D are then false. The
combined statement does not explicitly close this case. The parent agreed
that this is an actual quantifier clarification to preserve, not an
assumption to insert into the already submitted bytes.

With the nonempty conditions made explicit, I found no other material
scope or interface gap in A--D. In particular, A really supplies the
single fixed neighborhood required by B; C has an existential deliberately
modified family, not a universal obstruction for every realization; and
D retains the exact coefficient-one plane condition, rather than a scalar
multiple, phase class, or unspecified entire incident.

`CONSOLIDATED_SCOPE_CORRECTION.md` gives one proposed correction and the
complete original-problem empty-obstacle argument. This audit does not
modify the submitted statement, proof, or any author source.

## 2. Reading coverage

The combined statement was read in full. The complete new proof blocks
were read, not only their statements or conclusions:

1. The canonical infinite-prefix construction and applicability proof,
   the initial 255 lines of the observed combined proof.
2. The complete included `BOREL_FLAT_FAMILY.md` block, including its
   approximation, diagonal cutoff, physical scattering and flatness lemmas.
3. The complete included `SPECTRAL_REPAIR_ATTACK.md` block, including the
   finite-dimensional incidence kernel and flat-dilation argument.
4. The complete included `CAUCHY_REALIZATION_BOUNDARY.md` block.
5. The complete included `PRIMARY_SOURCE_APPLICABILITY.md` block.

The remaining complete M48 packet is present and bound as input; this
audit did not repeat its entire mathematical and numerical review. The
necessary canonical M33, exact M47 and fixed-prefix M48 arguments had been
read during the immediately preceding local spectral review. Their full
texts are included in the combined input. Earlier verdict labels are not
substitutes for those arguments.

For the one primary shape-dependence interface, I also read the actual
private extracted primary text: geometry (1), its boundary-map definition,
Theorem 2.3 and proof, Lemmas 2.4--2.5, Propositions 3.1--3.4 and proofs,
Theorem 4.1 and proof, Remark 4.2, and the far-field construction of Theorem
4.5. No third-party full text is copied into this public review directory.

## 3. A: one actual family, rather than unrelated finite jets

The new recursion fixes the first, second and third coefficients before
continuing. At degree n the trace load is computed from the already fixed
prefix by the finite Taylor composition sum. The five real inner graph
controls cancel the real degree-one compatibility components; the sixth
real component is supplied by the annular flux identity. The radial
Cramer formulas determine the remaining regular and singular coefficients.
The specified degree-one regular coefficient is zero for every n >= 4.
Nothing in this rule depends on a terminal truncation order N. It therefore
defines one sequence, and avoids the invalid exchange of "for every N
there exists a prefix" with "there exists one consistent infinite prefix".

The source's load sign is consistent with

    F_(R,n) = -L_(R,n) - kappa_R Psi f_(R,n),

and its degree-one compatibility is

    P_1 F_(b,n) = [y_1(b)/y_1(a)] P_1 F_(a,n).

The flux relation uses b^2 kappa_b and a^2 kappa_a with the opposite
orientations of the two shell boundaries. The identity
y_1(b)/y_1(a) = a^2 kappa_a/(b^2 kappa_b) is the needed conversion.
The real quadratic correction contains no division by Psi, and thus does
not create a polar singularity at its zeros. The fixed canonical seeds
are not reselected by this continuation.

For each fixed order, the regular coefficients are geometrically bounded
and the outgoing coefficients have the double-factorial decay proved by
the carrying radial interpolation argument. The resulting incident is
globally entire, and each outgoing coefficient field is actual on every
positive-radius exterior. This is stronger than an arbitrary local
Helmholtz germ or arbitrary smooth shell eigenfunction. In particular,
all outgoing coefficients have the same domain X = {r > a/2}.

The diagonal Borel construction uses seminorms that include spatial
compact norms and the actual far field. For each fixed derivative order
q and seminorm index j, its cutoff estimates eventually apply to every
tail index n. The choice C_n M_n delta_n <= 2^(-n), with delta_n < 1,
then bounds all derivatives through n-1, since delta_n^(n-q) <= delta_n
for q <= n-1. This yields convergence in each fixed seminorm and the exact
jets. At a fixed nonzero parameter only finitely many cutoff terms remain.
Each approximated incident term is a finite harmonic Herglotz wave and
each outgoing term is an actual outgoing field. Thus neither radiation
nor pointwise Herglotz membership is inferred from an uncontrolled limit.

The density assertion is correctly restricted: the correction to
(1-t)U0+t p has a finite smooth density at t != 0. The whole incident has
the Dirac contribution t delta_d. Smoothness of the field curve in the
compact-open entire topology does not assert continuity, bounded order,
or smoothness of its density curve in distributions. No analytic Taylor
convergence or extension of this construction to t=1 is claimed.

For actual scattered fields, the approximate total field I+S has flat
whole-boundary residual r_R. The true correction is the outgoing
Dirichlet solution with datum -r_R. The two actual far fields therefore
differ by the two solution operators applied to these residuals; the
common S far field cancels. Smooth operator dependence and the complete
Leibniz rule establish all fixed parameter derivatives and observation
C^m seminorms. The statement allows the estimates' neighborhood and
constant to depend on q,m,L while retaining the SAME family and initial
interval. This is the correct quantifier.

## 4. The A-to-B fixed-neighborhood interface

This is a real substantive hypothesis of B and is satisfied, rather than
being supplied by an implicit germ shrinking with the Taylor order.
Set

    eta = min(a/8, (b-a)/8, 1/8),
    O = {a-2 eta < r < b+2 eta}.

Its closure is a compact subset of X. On a smaller single parameter
interval, sup|H_R| < eta, so the entire closed moving shell is contained
in O for every parameter. The functions I and S are jointly smooth on
this fixed O; they solve Helmholtz there, and I+S is based at U0. Its
two entire boundary traces are flat. These are exactly B's hypotheses.
There is no change from an order-dependent annulus to a fixed one.

## 5. B: flat spectral repair, moving field plane, and exact boundaries

After a smooth radial pullback and the square-root Jacobian correction,
the Dirichlet operator acts on a fixed domain. A small fixed contour
separates the three-dimensional eigencluster near 1. The resolvent
Neumann argument supplies smooth finite-parameter projections. Higher
Sobolev regularity follows from the elliptic resolvent powers used in
the full proof, so the final eigenfields are smooth up to both boundaries.

Subtracting a continuous smooth boundary lifting of the flat trace of U
gives Dirichlet-domain vectors whose Helmholtz defects are flat. The
inverse on the complementary spectral subspace shows that replacing
them by their cluster projections changes them only flatly in every
fixed Sobolev norm. Their real and imaginary parts remain independent.
Real Gram--Schmidt gives a smooth moving two-plane and a third cluster
vector. Consequently the first two columns of the 3-by-3 real symmetric
cluster matrix are flat in that moving frame.

The five controls are correctly matched to the five entries needed to
annihilate those columns, not to all six entries of the symmetric matrix.
The inner-boundary Hadamard sign is positive in the radial convention.
For a symmetric matrix M the displayed quadratic control satisfies

    integral_S2 h_M theta_i theta_j = (4 pi / 3) M_ij.

Its scalar normalization makes the required five-by-five derivative
invertible. The smooth finite-dimensional implicit-function theorem
therefore produces five flat scalar corrections. The corrected matrix
has zero first two columns and rows, hence eigenvalue 1 of real
multiplicity at least two. Reconstructing the complex vector using the
moving real two-plane preserves the full prescribed jet; it is not
enough to hold a fixed coordinate plane constant, and the proof does not
make that error.

The reconstructed vectors belong to the exact Dirichlet operator domain
on the corrected shell. Their zero traces are on both entire boundaries.
They are independent for every sufficiently small parameter. This proves
the stated local spectral conclusion, but does not produce their global
incident/outgoing extension. D correctly retains that extra requirement.

## 6. C: the finite-dimensional kernel and dilation quantifiers

Under the explicit nonempty geometry, restrict the common total field
from the inner obstacle's exterior to the shell. Equality of far fields
and Rellich imply that it has zero trace on the outer boundary as well
as the inner one. It is therefore a Dirichlet eigenfunction of the shell.

This restriction is injective on the space of entire incidences: if it
is zero in the nonempty open shell, unique continuation in the connected
inner exterior makes the total field zero there. Thus the incident is
the negative of an outgoing scattered field outside a large ball. An
entire outgoing Helmholtz field must be zero. One proof takes the
imaginary part of Green's identity on a large ball, uses the outgoing
far-field flux, applies Rellich, and then unique continuation. This
proves both finite dimensionality and the nonresonant zero-kernel claim.

For each selected t_n, the forbidden common dilation factors form the
countable set sqrt(lambda_j(t_n))/k, because a common dilation scales
every shell Dirichlet eigenvalue by c^(-2). Arbitrarily small nonzero
amplitudes can avoid this set. Disjoint bumps about t_n, with amplitudes
smaller than every required derivative scale, give one smooth positive
c(t)=1+flat. The displayed superfast bound makes every derivative flat,
not merely c(t)-1 itself. The incidence is left unchanged. Smooth actual
scattering dependence preserves the flat contrast of the modified family.
At each t_n its shell is nonresonant and hence no nonzero entire
incidence whatsoever can give exact equality.

The logical conclusion is

    for every such starting smooth family,
    there exists a deliberately flatly modified graph family,
    and there exists a sequence t_n -> 0,
    on which every nonzero entire incidence fails exact equality.

It is not "every realization fails", "all small t fail", or "the
specific eigenvalue-preserving repair in B fails". It disproves universal
incidence-only repair for arbitrary smooth graph realizations of the
same jet. It leaves graph corrections available. The nonzero condition
on a given incident family is not used to infer a uniform lower bound
for its norm; the nonresonance conclusion is about every nonzero
incident separately.

## 7. D: exact Cauchy interface and its sequence tests

Write nu for the normal pointing out of D_b. For an entire incident v,
solve the outer outgoing Dirichlet problem with data -v. Its total field
has zero trace and normal trace

    C_b v = partial_nu v - T_b(v|Gamma).

If q=C_b v, the outer total field and W have equal Dirichlet and normal
traces at Gamma. They glue to a distributional Helmholtz solution on the
exterior of D_a; the opposite interface normals cancel in Green's
formula. Elliptic regularity makes the glued field smooth. Its difference
from v is outgoing at infinity and its inner trace is zero, so exterior
Dirichlet uniqueness identifies the actual scattering solution. Necessity
uses the same traces in reverse. This proves the iff in the specified
incident class, not merely a necessary condition.

For nonempty D_b, C_b v=0 gives zero Cauchy data on a nonempty smooth
boundary patch. Boundary unique continuation, for example by extending
by zero and using interior unique continuation, makes the outer total
field zero. The entire-outgoing argument above gives v=0. This is exactly
where excluding the empty outer boundary is essential.

The singleton class for the original incident is {p_d}, not its span.
The condition is the exact equality q=C_b p_d with its fixed amplitude
and phase. A mere nonempty entire or Herglotz range, or an unspecified
rescaling of q, does not provide that equality.

The sphere normalization was independently checked. With real
orthonormal spherical harmonics and h_l=j_l+i y_l,

    j_l'(R)-j_l(R)h_l'(R)/h_l(R) = -i/[R^2 h_l(R)],
    c_lm = i R^2 h_l(R) q_lm.

There is no missing sign or factor 4 pi in this coefficient relation.
The Herglotz factor 4 pi i^l is a separate conversion between the
incident regular coefficients and its distribution density coefficients.
The fixed-radius asymptotics |h_l(R)| ~ (2l-1)!! R^(-l-1)
and (2l+1)!!=(2l+1)(2l-1)!! give the stated supergeometric q condition
for entire realization. The Herglotz condition is polynomial growth of
h_l(R)q_lm uniformly in m. Finite initial degrees impose no tail
obstruction and h_l(R) is nonzero for positive real R.

For q_l=eta^l in one normalized zonal harmonic, the exact local solution
is the sum of

    R^2 eta^l [j_l(R)y_l(r)-y_l(R)j_l(r)] Y_l(theta).

It has zero trace and outward derivative q at R. Its two radial parts
converge, with every fixed derivative on compact subannuli, precisely
in the asserted safe annulus eta R<r<R/eta. The q sequence is analytic
on the real sphere but is not supergeometric, so no entire incident can
realize it. For q_l=(2R)^l/(2l-1)!! the sequence is supergeometric while
h_l(R)q_l grows exponentially like a nonzero constant times 2^l.
This gives entire but non-Herglotz realization. These are Cauchy germs;
neither is asserted to vanish on a second inner boundary. They are not
physical obstacle pairs.

## 8. Primary theorem applicability and remaining boundary

The primary source is Dalla Riva, Luzzini and Musolino,
*Multi-parameter analysis of the obstacle scattering problem*,
[arXiv:2110.05393v2](https://arxiv.org/pdf/2110.05393v2).
Theorem 4.1 assumes a bounded connected C^(1,alpha) reference obstacle
with connected exterior, an injective boundary map with injective
differential, and a fixed observation set whose closure remains in the
exterior. It provides joint real analyticity in boundary map, wave
number and boundary data into C^2 of that fixed observation set.
These assumptions hold for the deformed balls and a fixed enclosing
annulus used in A and C. The combined-field inverse in Theorem 2.3
exists for every positive real k, including the interior Dirichlet
resonances used here. No nonresonance hypothesis on the obstacles was
silently imported.

Taking the derivative in the linear data variable gives operator-norm
smoothness. A fixed enclosing sphere and the smooth far-field Green
kernel upgrade the target to each observation C^m norm. Thus the
application does not assume an unproved all-order shape Taylor theorem
or rely on a formal outgoing expansion alone. The source is used for
this direct-solution dependence, not for B's spectral repair, the entire
Cauchy range, or the original uniqueness theorem.

The outcome, after the stated nonempty-scope correction, is an actual
smooth auxiliary family with flat data, a local exact spectral repair,
an obstruction to universal incidence-only repair for arbitrary flat
realizations, and an exact remaining global Cauchy condition. It is not
an exact physical pair with the fixed coefficient-one plane. The
membership of the particular repaired q in that singleton Cauchy range
remains unproved. The original Goal remains unresolved.

## 9. Actions and status

Only files in this new review directory were written. Exact input
snapshots and source hashes are retained. No author proof was changed,
no native process was queried or started, no numerical replay was
performed, and no Git, publication, Goal, account or B action occurred.
The separate M55 fresh run is not represented by this review.

The final manifest records the actual freeze time and mechanical source
binding checks. Those checks concern bytes and inclusion only, not a
mathematical verifier result.
