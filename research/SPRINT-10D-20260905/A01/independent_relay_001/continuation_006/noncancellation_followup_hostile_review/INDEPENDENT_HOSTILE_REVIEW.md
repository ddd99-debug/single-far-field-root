# Independent review of the submitted exact factorial decomposition

Reviewer: finite_span_attack, Astra/ultra. Date: 2026-09-09.
Finding: no substantive mathematical gap found in the complete six-point
statement and submitted proof identified below. This is an independent
mathematical review, not a native-verifier result. No native check or
numerical certificate was rerun by this reviewer.

The conclusion is the stated linear decomposition, its nonzero radial
radiation remainder, the exact retained quadratic identities, and the
smaller output-transfer error. It is not noncancellation of the actual
second-order defect N and not a solution of the original fixed-plane
inverse-obstacle problem.

## 1. Immutable statement, proof and complete dependencies

The audit is bound to the actual submitted versions:

- `TRIPLE_FACTORIAL_DECOMPOSITION.submitted.md`, SHA-256
  `c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f`.
- `M35_EXACT_RADIATION_DECOMPOSITION.submitted.md`, SHA-256
  `c0d6ca07f94e7cf477c5738ee966558bf591040f5d476022269ca58297f45a56`.

Both are byte-exact snapshots. Their normalized text was additionally
matched to the actual M35 request: the main proof is its exact proof
prefix, and the statement equals its statement field. The main proof
was read in full before a temporary wording-only revision, and its
restored original hash was checked before snapshotting. The separate
wording version at SHA `700c9d7845c0e0314e61f80944092bcf638261f4422fc6cfc95bd22066aa81aa`
was not substituted into this review or into the submitted statement.

Complete carrying texts inspected, rather than earlier verdicts:

1. `shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`,
   SHA `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
   This supplies the exact infinite H, all e_j nonzero, its bounded
   inverse, and the complete physical first-order boundary identities.
   Its finite certificate code and full actual replay certificate were
   inspected as complete artifacts during the preceding M33 artifact
   task, including both exact root records and all 128 row bounds.
   Their SHA values are respectively
   `43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`
   and `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.
   No finite PASS label replaces the written infinite-tail proof.
2. `shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md`,
   SHA `ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3`.
   Its complete derivation of the actual Y tail was read and rechecked.
3. `product_asymptotic_hostile_review/UNIFORM_SUMMATION_SUPPLEMENT.md`,
   SHA `cbae90b1844b52f2ae3ad47eb1ccfa77e67bd738de7fa22099d0933a559eaab0`.
   The all-index Legendre imaginary-ray estimates used in the submitted
   Section 6 were read in full and independently derived below.
4. `second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md`,
   SHA `a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65`.
   This defines the positive derivative-Legendre basis, exact actual
   central load and N, and the necessary order-1/2 growth condition.

The review checks the new proof and all relevant complete dependencies
listed here. It does not infer their validity from M33, M34 or M35
verdicts, and does not claim a new audit of unrelated extra statements
that also occur in the larger appended verification packet.

## 2. Factorial classes, weighted tails and entire-function conversion

For A_s defined by |u_l|<=C A^l/(l!)^s, every closure claim in submitted
Section 2 is correct. A fixed index shift changes the factorial bound
only by a polynomial in l, which can be absorbed into a larger geometric
factor. The same argument covers polynomial multipliers. Division by
a geometric lower bound changes that geometric factor only.

For an unrestricted tail, (l+m)!>=l!m! gives

    sum_{m>=0} A^(l+m)/((l+m)!)^s
       <=A^l/(l!)^s sum_{m>=0} A^m/(m!)^s.

The parity tail is smaller than this absolute majorant. Weighted tails
are handled by first absorbing the fixed polynomial weight into an
exponential. Consequently the real operator B, including its factors
j(j-1) and 2(2j+1), preserves A_s. No missing factorial loss occurs
in its infinite upper triangular part.

Coefficientwise products do add exponents: A_s times A_t is contained
in A_(s+t). Ordinary products of angular functions do not have that
property. The submitted proof explicitly makes this distinction and
retains the relevant cross terms in Section 7; the principal possible
overextension is therefore avoided.

The Legendre recurrence bounds the absolute coefficient sum of P_l
by 3^l. Any fixed derivative contributes only a polynomial in l.
Thus an A_s series in P_l, P_l' or P_l'' is entire with the stated
bound exp(C(1+|t|)^(1/s)). The series majorant is valid because

    sum x^l/(l!)^s <= exp(s x^(1/s)),  x>=0,

as follows from (sl)!/(l!)^s<=s^(sl). This is an all-index estimate,
not a truncation-dependent entire continuation.

Conversely, exponential type implies A_1 coefficients in the P_l'
basis. One can make the submitted argument explicit as follows:
Cauchy at radius n/B bounds Taylor coefficients by C(eB/n)^n,
which is at most C(eB)^n/n! since n!<=n^n. The Taylor tail starting
at degree l-1 consequently has a factorial bound up to the harmless
fixed shift. Orthogonality of P_l' against lower polynomials in
weight 1-t^2 removes the preceding Taylor polynomial. Its norm
2l(l+1)/(2l+1) and its supremum introduce at most polynomial factors.
This proves the stated coefficient class without an unproved claim
about multiplication of spectral sequences.

## 3. Real y-ratio denominators and finite exceptions

The proof needs only sufficiently large indices, not the assertion
that every low y_l(a) is nonzero. The explicit low-index definitions
therefore address the relevant finite exceptions.

For 0<R<=b, the submitted bounds imply

    |j_l(R)|/|h_l(R)|
       <=b^(2l+1)/[(2l-1)!!(2l+1)!!] ->0 uniformly.

For large l, y_l cannot vanish anywhere in this interval because
|h_l|^2=j_l^2+y_l^2. Its small-positive-R sign is negative, obtained
also from the leading term of the spherical recurrence. Hence
y_l(R)<0 throughout that interval for all sufficiently large l.

The positive Hankel bounds sandwich its magnitude between the leading
(2l-1)!!R^(-l-1) and that quantity times 1+O(1/l); the negligible
j_l/h_l ratio does not change this relative estimate. Therefore

    y_l(R)=-(2l-1)!!R^(-l-1)(1+O(1/l)),
    nu_l=xi^(l+1)(1+O(1/l)).

In particular the leading terms of e_j^0=nu_j-nu_(j-2) and
e_j=tau_j-conj(tau_(j-2)) are

    xi^(j-1)(xi^2-1)(1+O(1/j)).

Since xi<1 is fixed, this gives the required geometric lower bounds
for every sufficiently large j. It works for every sufficiently large
choice of L, as the statement says, with constants depending on the
fixed radii. No computable or geometry-uniform threshold is claimed.

The large-index reciprocal bounds 1/h_l,1/y_l in A_1 follow directly
from those estimates and (2l-1)!!>=l!. Finitely many lower values may
be separately defined, so there is no division through an unchecked
low-degree zero. The actual e_j at those low degrees belong to the
complete first-order dependency and were separately established there.

The exact error identities were checked with their signs:

    rho_l=tau_l-nu_l=(j_l(b)-nu_l j_l(a))/h_l(a),
    Re rho_l=(j_l(b)-nu_lj_l(a))j_l(a)/|h_l(a)|^2.

The numerator is real and A_1. Thus rho is A_2 and its real part is
A_4, not merely A_2. Finite initial definitions preserve both statements.

## 4. Bootstrap from the actual infinite inverse

The new A_3 conclusion uses the exact equation HS=q, with S already
bounded by the complete first-order construction. It does not replace
that construction with a formally solved asymptotic equation.

The actual forcing is A_1, since its Bessel numerator is A_1 and its
denominator has the geometric lower bound just checked. Each of the
three row coefficients of H-I is A_2. Consequently the exact row
identity first gives S-q in A_2 from boundedness of S, hence S in A_1.
Using that information in the same row identity gives S-q in A_3:
each term is the coefficientwise product of an A_2 coefficient with
a fixed shift of an A_1 sequence. Missing low rows have zero terms
as in the original operator; no infinite row summation is introduced.

For the comparison forcing, r-r^0 is A_3 and

    1/e_j-1/e_j^0=(e_j^0-e_j)/(e_je_j^0)

is A_2. The numerator difference divided by e_j is A_3; the original
comparison numerator in A_1 times this reciprocal difference is also
A_3. Thus q-S^0 is A_3 at all sufficiently large indices, and at all
indices after the finite definitions are included. This proves
S-S^0 and Y-Y^0 in A_3 by fixed shifts. Finally

    alpha_b-alpha_b^0=tau(Y-Y^0)+rho Y^0

is A_3. All claimed first-order field remainders follow.

The finite convention S_j^0=0 below L does not invalidate the phase
parity. Even the potentially nonzero edge values Y_(L-2)^0=-S_L^0
and Y_(L-1)^0=-S_(L+1)^0 are (-i)^j times real numbers, because the
two-index shift changes that phase by -1. The real nu multipliers
preserve it. This verifies both K^0#(t)=K^0(-t) and the stated
order-1/3 bound for K#(t)-K(-t). Neither identity bounds K(-iT)
by itself, as the statement expressly cautions.

## 5. Radial derivatives, source residual and actual quadratic terms

The displayed P_R is the actual azimuth-zero radial derivative:
the complete first-order boundary trace supplies B conj(alpha_R),
and the plane residual is exactly

    g_R,l=-i(2l+1)i^l/[R^2 h_l(R)]

by j_l h_l'-j_l' h_l=i/R^2. No field or phase boundary is silently
imposed on the comparison sequence.

The exact derivative identities are

    lambda-mu=-1/[R^2 y_l h_l],
    J_l=1/[R^2|h_l|^2],
    g_l-g_l^0=(2l+1)i^l j_l/[R^2 y_lh_l].

They follow directly from the same real Wronskian, and give A_2,
A_2 and A_3 respectively. The derivative recurrence and the fixed
positive radii give |lambda_l|+|mu_l|<=C(l+1). Combining these
facts with closure of B proves every stated linear A_3 remainder,
including the individual J-smoothed factors. It does not prove
the same growth order for products of those factors with K.

The twelve terms in equation (24) are the complete expansion of
Q(K^0+E,L^0+F,P^0+H)-Q(K^0,L^0,P^0), including the conjugated
three-term expansions and their signs. No term is absent. The
comparison functions all have F#(t)=F(-t), since their multipliers
are real and their coefficients have the indicated phase parity.
As 1-t^2 is even, the antisymmetric expression Q is then odd.

The arbitrary finite comparison definitions can contribute angular
polynomials. Such a polynomial times an exponential carrier need
not have low growth order. Those effects remain inside the exact
E,F,H and therefore inside (24) and (27). The submitted formulas
already retain them; the later wording-only version is not needed
to repair a mathematical omission here.

## 6. Nonzero radiation remainder: coefficient and phase audit

The actual Y asymptotic used by Section 6 follows from the complete
tail equation, not from finite coefficient data. In detail, the
ratio r_j/r_(j-2) is O(1/j^2), and division of r_(j-2) by e_j gives

    q_j=C(-i)^j beta^j/(2j-3)!! (1+O(1/j)),
    C=xi/[2b^2(1-xi^2)]>0.

The original bound |S_j-q_j|<=30j H^*_(j-2)||S||_infinity,
divided by this nonzero leading magnitude, is a fixed geometric
factor times a polynomial divided by a growing double factorial.
It is negligible compared with 1/j. Taking Y_j=S_j-S_(j+2)
therefore gives the displayed actual Y asymptotic in both parities.

Together with the real-ratio estimates,

    rho_l=i a(ab)^l/[(2l-1)!!(2l+1)!!](1+O(1/l)),

this yields exactly

    rho_lY_l=i aC(-i)^l b^(3l)/
      [(2l-3)!!(2l-1)!!(2l+1)!!](1+O(1/l)).          (6.1)

The radius factor is b^(3l), since (ab)beta=b^3. In particular
the coefficient is nonzero at every sufficiently large degree.
Uniqueness of the m=2 spherical harmonic expansion after multiplying
by (1-t^2)exp(2i phi) proves R_rad nonpolynomial; the rapid convergence
justifies that orthogonal projection. A cancellation among derivative
Legendre basis polynomials cannot turn these nonzero high coefficients
into a polynomial.

At iT the exact finite coefficient formula gives

    P_l''(iT)=i^(l-2)l(l-1)c_l T^(l-2) E_l(T),
    c_l=(2l)!/[2^l(l!)^2],
    1<=E_l(T)<=exp(l/(2T^2)),  T>=1.                  (6.2)

All lower coefficients have the same phase: the alternating Legendre
sign is canceled by i^(-2p). The ratio of the p-th lower differentiated
term to its predecessor is exactly

    (l-2p)(l-2p-1)/[2p(2l-2p+1)T^2]
       <=l/(2pT^2).

Summing the resulting exponential majorant proves (6.2) for every
degree, including arbitrarily large l relative to T. The phases in
(6.1) and (6.2) multiply to -i for both parities. This is the exact
positivity mechanism used in the logarithmic lower bound.

## 7. Full-tail proof of the constant 3b/4^(1/3)

Here is a direct check of the factorial prefactor without concealing
an index shift in double-factorial notation. Set D_l=(2l-1)!! and
E_l^*=(2l+1)!!. The positive coefficient from (6.1)–(6.2), apart
from aC, b^(3l) and T^(l-2), is

    w_l=l(l-1)c_l/[D_(l-1)D_l E_l^*].

Since c_l/D_l=1/l!, this can be written exactly as

    w_l=4^(-l)/(l!)^3 times r_l,
    r_l=l(l-1)(2l-1)/(2l+1)
           times 16^l/binom(2l,l)^2.                  (7.1)

The elementary bounds 4^l/(2l+1)<=binom(2l,l)<=4^l give, for l>=2,

    (3/10)l^2 <= r_l <= 9l^4.                         (7.2)

Thus the positive sum is, up to fixed constants,

    T^(-2) sum_{l>=2} r_l x^l/(l!)^3 E_l(T),
    x=b^3T/4.                                       (7.3)

A single term l=floor(x^(1/3)), together with the elementary
integral bounds log(l!)=l log l-l+O(log(l+1)), gives the lower
logarithmic bound 3x^(1/3)-O(log(x+1)); E_l>=1 helps it.
For the upper bound, bound the polynomial factor by C_epsilon
exp(epsilon l), apply the factorial exponential majorant, and use
(6.2) to replace x by x exp(1/(2T^2)). After division by T^(1/3),
that last replacement has zero limiting effect. Letting epsilon
decrease to zero gives the matching constant.

The O(1/l) errors in (6.1) are allowed to be complex. Fix a large
index beyond which their moduli are at most 1/2. After rotation
by i, the real part of that entire tail is at least half of the
positive sum (7.3). Every discarded initial term is a polynomial
in T and is negligible against the lower exponential bound. The
same positive majorant controls the absolute upper bound. Hence
R_rad(iT) is nonzero for every sufficiently large T, and

    lim_{T->infinity} T^(-1/3)log|R_rad(iT)|
       =3(b^3/4)^(1/3)=3b/4^(1/3).

This proves the asserted actual radiation-remainder limit over the
full tail, not merely along a subsequence or inside a saddle window.
It gives no lower bound for N, a different exact function.

## 8. A_5 output-transfer correction and derivative-basis indices

Every factor K,L,P in the actual Q has A_1 coefficients in its
displayed basis; polynomial multipliers and the radial O(l+1)
factors do not change that class. Hence these factors and their
finite products have exponential type. The converse derivative-
Legendre estimate from Section 2 gives q_R,l in A_1.

The only multiplication used to deduce the A_5 error is now truly
coefficientwise:

    (Re tau_l-nu_l)q_a,l in A_4 times A_1 = A_5.

Therefore N-N_nu has the stated global order-1/5 upper bound.
Since that bound is smaller than exp(C sqrt(1+|t|)), adding or
subtracting it proves the exact equivalence of the two order-1/2
upper-bound conditions. This is an equivalence of existence of
global constants, not an equivalence of sharp types or indicators.

The expansion starts with l=1 because P_0'=0 and P_1'=1. Removing
that l=1 term removes a constant polynomial. Equation (27) correctly
allows this finite polynomial when using the full V_1 expression.
The multiplier nu acts after expanding the complete product in the
output basis. The submitted proof does not replace it by a product
of separately transferred factors.

## 9. Taylor coefficients and punctured-plane Borel transform

For E=sum u_lP_l'' with u in A_3, its t^n coefficient receives
contributions only from l>=n+2 of matching parity. Bounding by
the larger tail l>=n, as the submitted proof does, is legitimate
for an upper estimate. The absolute coefficient bound l^2 3^l
for P_l'' and A_3 tail closure give

    |e_n|<=C A_1^n/(n!)^3.

There is consequently no lost factorial or reversed shift in the
Taylor-coefficient claim. The Borel coefficients n!e_n are A_2,
so their Laurent series converges locally uniformly for every
zeta!=0 and is bounded by

    C|zeta|^(-1)exp(C'/sqrt(|zeta|)).

On any fixed positively oriented circle, both this series and
the exponential series converge absolutely and uniformly. The
residue of exp(zeta t)n!e_n zeta^(-n-1) is e_n t^n.
Termwise integration therefore proves the stated inversion for
every r>0 and every complex t. There are no other finite Borel
singularities because the Laurent series is holomorphic on the
whole punctured plane.

For R_rad, a removable singularity or pole at zero would leave
only finitely many negative Laurent coefficients; hence all
sufficiently high e_n would be zero and R_rad would be a polynomial.
The independently checked nonpolynomiality excludes this. Thus
the isolated singularity at zero is essential. This argument is
about the small linear remainder only and does not supply a Borel
endpoint germ for the standing term or its quadratic products.

## 10. Scope and review conclusion

All six submitted conclusions are supported by the written proof
and the complete dependencies listed above. The actual HS=q equation,
fixed-index changes, weighted parity tails, finite y-ratio exceptions,
derivative basis and uniform Legendre tail are handled consistently.
The claimed logarithmic lower bound is for the explicit R_rad only.
The proof retains every mixed radiation/standing quadratic term and
does not claim those terms satisfy an A_3 field bound.

Minor cross-reference wording in the original Section 8 and the
introductory section locator do not create an ambiguous mathematical
definition: the exact displayed Q and carrier formulas are supplied.
“Sufficiently large L” already permits L>=4; the finite conventions
and equations (24), (27) already retain low-index polynomial effects.
The separate wording-only revision therefore need not be used as a
repair premise of this audit.

No real mathematical gap or counterexample to the six-point statement
was found. The precise remaining mathematical question is still the
noncancellation or growth of the completed N_nu in (27), including
all cross terms and its output multiplier. It is not answered by
R_rad being nonzero, by its order-1/3 limit, or by the A_5 replacement
error. No actual second-order nonrange theorem, nonlinear equal-data
family, plane endpoint, original same-data pair or unrestricted
uniqueness result is inferred.

This review changed no submitted or frozen source. Only the two
snapshots, this audit and its manifest were written in the authorized
review directory. No native verifier, recursive worker, installation,
publication, paid API or B action was performed.
