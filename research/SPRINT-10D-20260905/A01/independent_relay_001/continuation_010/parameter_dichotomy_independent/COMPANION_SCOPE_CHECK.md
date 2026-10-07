# Independent companion check: parameter dichotomy and mixed jets

The complete observed manuscript
`.runtime/next_global_attack/CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md`
was read. The bounded complementary check concerns sections 5 and 6;
it does not supply an independent verdict on every scattering statement
in the rest of that manuscript. The observed bytes are separately bound
and preserved in this review directory because the author is still
revising the manuscript. OBSERVED_COMPANION.md is the intermediate
author-repaired version observed after the issue below was sent;
OBSERVED_COMPANION_BEFORE_FINITE_JET_GATE.md preserves the author's
separately saved earlier version. These are observations, not a claim
that the author's final manuscript is frozen.

## Positive-measure argument

No gap was found in section 5. A measurable positive-measure real set
may have empty interior and need not be closed. The countable exceptional
set removal gives one fixed measurable positive-measure set with uniform
root decay; inner regularity then gives its compact positive-measure
subset. Harmonic measure on the diameter of the upper half-disc is
strictly positive at interior points for a positive-length subset, even
when that subset has no interval. Its minimum on any interior compact
is positive. The subharmonic Poisson majorant therefore tends uniformly
to minus infinity on a small interior disc. Zeros of the vector norm
can be handled by the stated logarithmic regularization and a limit in
the regularizing parameter for each fixed coefficient degree.

Three circles propagates that local uniform conclusion. For a precise
closed/open implementation on the whole connected parameter domain,
see section 5 of this independent PROOF.md. That proof uses scalar
component estimates and finite maxima, so it also independently confirms
that no angular multiplicity factor or dimension-uniform constant is
missing. Euclidean and maximum degree norms differ by at most the square
root of their finite multiplicity; for the original 2l+1 indices this
factor has l-th root tending to one.

## Mixed-radius conclusion and one necessary explicit assumption

Assume all C_n(T) in the companion's (6.1) are finite, for every finite
n and every T>0. The power-series root test in each weighted coefficient
seminorm then proves the stated common-entire-radius equivalence. If
good real parameters have positive measure, section 5 gives uniform
supergeometric coefficient bounds on every compact parameter circle
of radius r'<delta. Cauchy's coefficient estimate yields

    C_n(T) <= C_(T,r') (r')^(-n).

Thus R(T)>=r' for every r'<delta, and R(T)>=delta. Conversely any
positive inf_T R(T), together with the assumed finiteness of ALL
C_n(T), first gives a jointly entire family on a smaller nonzero
parameter disc. Its positive-length real interval triggers the
dichotomy, so the whole original disc is good. Hence the common radius
is zero or at least delta. There is no assertion at the boundary of the
open parameter disc.

The all-C_n(T)-finite assumption must be explicit in the unqualified
mixed-radius equivalence. It does not follow from an arbitrary analytic
local annular family, and a limsup over n ignores a bad finite initial
coefficient. The canonical all-entire formal jets can supply this
assumption; that is a separate input, not a consequence of merely local
parameter analyticity.

Here is an exact countertest when this assumption is omitted. Choose
0<a<b<A, a fixed annulus a<|x|<b, the identity deformation, and

    U_t(x)=exp(i|x-A e_z|)/(4 pi |x-A e_z|)

independently of t. It is a smooth Helmholtz field on a neighborhood
of the closed annulus and depends analytically on every complex
parameter disc in every local C^m norm. It is regular in the ball
|x|<A, so its standing expansion has beta=0 and its inferred outgoing
coefficient d=-i beta is zero. The standing regular germ cannot have
globally entire continuation: along the z-axis it equals

    exp(i(A-z))/(4 pi (A-z))

for real z<A near zero. Any entire continuation on C3 would restrict
to an entire function of z agreeing with this meromorphic function;
one-variable analytic uniqueness contradicts its genuine pole at z=A.
Equivalently, the stated normalized spherical entire criterion must
fail, so C_0(T)=infinity for at least one T. All n>=1 parameter Taylor
coefficients vanish and therefore C_n(T)=0 for n>=1. The displayed
limsup defining R(T) nevertheless gives infinity for every T.

Thus this example refutes an unrestricted local-family version of the
mixed-radius equivalence, but not the positive-measure coefficient
lemma or its canonical application with entire jets. The required
repair is to say, before the equivalence: “Assume C_n(T)<infinity for
every n and T, as supplied by the canonical all-entire jets.” Another
valid convention would declare the radius zero when any initial
weighted coefficient is infinite. The explicit assumption is simpler.

This issue was sent directly to the author and root before freezing
the independent review. The intermediate repaired snapshot now states
the finiteness assumption for every n>=0 and every T>0 before the
equivalence, and repeats the assumption before the common-radius
dichotomy. That repair addresses this issue. No author source was
modified here. No native
verification, numerical replay or global original-Goal result is
claimed by this companion check.

## Final author version readback

The author subsequently froze proof
1d291c94e511042bf7c7d6f1af699cc9049528e702fb39bd8d8dd5f65fff2316
and statement
95e97d9364cfe833bab9dc64f205acdeb6586f9981450b987fcf41acdc294aa2.
Their exact copies are FINAL_COMPANION_PROOF.md and
FINAL_COMPANION_STATEMENT.md. The complete final statement and the
complete proof diff from the intermediate repaired snapshot were read.
The only further proof changes make the section 7 analytic all-jet
gauge and each finite entire-jet bound explicit application assumptions.
Statement item 5 now includes all n>=0 and all T>0 finiteness; item 6
repeats that condition in the conditional application. No remaining
issue was found in the reviewed parameter-propagation/mixed-radius
scope. This final readback does not enlarge the scope of this review
to an independent validation of all earlier scattering sections.
