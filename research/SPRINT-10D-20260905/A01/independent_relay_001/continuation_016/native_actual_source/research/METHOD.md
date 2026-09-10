# Method and failure record

Verdict: CHECKPOINT. The original coefficient-one obstacle problem is open
in this lane; so is the actual QTAIL condition. No new wall jet or incident
path was introduced.

## What changed mathematically

The old separate entire-growth approach cannot perform the wall
subtraction. This lane instead expands the exact source into its rotated
real and imaginary components and separates odd output degrees. In that
sector both conjugate cross terms remain, while the other two products
vanish by parity. An exact two-step index shift then aligns the radiation
part of one cross term with the other. The leading outer-wall terms cancel
term by term. The next term survives after the inner-wall multiplier is
included:

    M_l(m,n)=Q_l K(l,m,n)V_m(a)U_n(a)
          * {2[b/A_b-b^4/(a^3 A_a)]/m+O(m^-2+n^-1)},
    m+n=l+1, m,n -> infinity, m/n -> 0.

The bracket's coefficient is strictly positive. PROOF.md proves the
uniform estimate for the actual infinite M02 solution. This is a new
matched summand calculation, not a claim that the nonlinear mismatch has
the same asymptotic. Every lower-degree Legendre product is explicitly
present in PROOF.md (27).

The heuristic index m~l^(1/3) was also tested analytically: the ratio of
the actual unsigned top weights is b^2 n/(4m^3)(1+O(1/m+1/n)). This
proves the scale for local maximal terms. It does not prove a complex
saddle expansion for the alternating sum.

A second direct route gives the exact volume expression

    dgamma_l=integral_a^b r^2 z_l(r) S_l(r)dr.

Both z_l and the actual source S_l are specified explicitly in PROOF.md.
This is a method change for the same source: the subtraction is performed
by a Green identity before estimation. The kernel changes sign and there
is no positivity theorem for its integrand.

## Checks on the newly supplied observation

The scale identities gamma_a alpha=gamma_b and tau_a alpha^(1/3)=tau_b
are algebraically correct using the supplied definitions. The order/type
claim itself is not needed as an imported premise here. Products add
radial powers: on the top shell m+n=l+1,

    Q_m Q_n/Q_l=alpha^2(1+O(1/m+1/n)).

The factor alpha^2 matters in the surviving coefficient. Treating the
multiplier as exactly a rescaling with no amplitude factor would give the
wrong coefficient in PROOF.md (34).

Even the first polynomial orders of the unshifted cross terms are
misleading. At the outer radius, before shifting, their leading bracket
is proportional to 2-b^4 n^2/(8m^6). This vanishes on the unsigned saddle
relation m^3=b^2 n/4. After the exact shift, the constant terms cancel for
all large m,n, not only at the saddle, and the 1/m term is obtained with a
controlled error. Thus the shifted calculation is the useful object.

## Direct screening and concrete failures

P1, the signed coefficient route, now establishes its exact product
kernel, imaginary commutator tails, a uniform matched first surviving
summand, and the actual unsigned scale. It does not establish a lower
bound for the sum. Its first unsupported line would be replacing that
alternating sum by the unsigned saddle or by a single positive term.

Two exact inference tests explain why this is a substantive gap:

- P_2''P_n=3(P'_(n+1)-P'_(n-1))/(2n+1) has a negative lower-degree
  contribution just as large as the top contribution.
- For every x>0, sum_m(-1)^m(m^3+x)x^m/(m!)^3=0. All amplitudes are
  positive with a cubic maximal-term scale. Positivity plus that scale
  cannot exclude exact alternating cancellation.

These are tests of inferences. They are not alternative choices for the
actual nonlinear source or physical counterexamples.

P2, the volume route, reaches an exact bulk formula for the same mismatch.
It fails to supply a signed high-degree integral estimate. Neither the
reality of W=0 at the walls nor the scalar Green identity forces positivity
of its forcing. The endpoint signs z_l(a)<0<z_l(b) directly rule out a
positive-kernel shortcut.

The common obstruction is control after signed summation, not absence of
a nonzero first-field tail or an uncomputed finite matrix. A bound of
O(1/m) on summands cannot automatically become a relative bound on an
alternating sum. It may be much larger than that sum after cancellation.

## Necessary computation and its exact scope

The exact M02 integer-interval head certificate was rerun with the
permitted installed Python. It again proves inverse bound <13 and the
rational all-degree perturbation majorant <10^-100. The infinite inverse
argument is reconstructed in PROOF.md, not inferred from exit status.

The exact rational angular tests cover 880 triples and compare weighted
integrals with the Gaunt expansion and the leading-coefficient formula.
The separate algebra check compares direct rational complex polynomial
multiplication with the complete signed, shifted, all-shell formula.

The rounded diagnostics use the actual forced finite M02 solution, not
fabricated factorial sequences. Stable formulas (19)–(20) retain imaginary
radiation terms without obtaining them by subtracting nearly equal complex
commutators. Representative T/leading-term ratios are:

| degree | inner radius | outer radius |
|---:|---:|---:|
| 40 | 1.34617 | 1.32077 |
| 100 | 1.10315 | 1.09975 |
| 240 | 1.03840 | 1.03782 |
| 400 | 1.02231 | 1.02209 |

The actual reindexed matched amplitude divided by (33)'s leading expression
is about 1.003529 at l=401,m=36,n=366. At l=101,m=48,n=54 it is negative;
the latter is not in the m/n->0 regime and is retained rather than hidden.
The formulas claim an asymptotic regime, not correctness at every finite
index. These numbers are rounded diagnostic evidence only.

For a full polynomial product at N=100, the contribution from lower
Legendre shells divided by the full finite mismatch is about -0.28729,
-0.02610, -0.00843 and -0.01614 at degrees 21,41,61,81 respectively.
Thus they cannot simply be set to zero. The corresponding finite s_l
values, including their large magnitudes and sign changes, are not used
as evidence of a theorem about the infinite tail.

The Decimal precision is 400 or 500 digits, but the inherited elementary
series stop at relative 10^-225 and root iteration at 10^-210. More context
digits do not remove those input limitations. The exact certificate is a
separate integer computation. N450 and N452 top-shell diagnostics are not
full-source calculations. N100 full means all polynomial product terms
of its finite first field, not the original infinite source.

## Next method, screened to its actual limit

The next candidate is a signed generating-function or Borel analysis of
the already shifted amplitudes M_l(m,n), with the lower-shell kernel (15)
carried along. The exact top ratio and positive Lambda provide its
starting data. Direct screening identifies a precise requirement: bounds
for analytic transforms of the **exact** coefficient sequences, strong
enough to control the alternating sum and its remainders. An asymptotic
coefficient expansion alone does not yet give these bounds.

The volume identity offers the same open arrow expressed as an exact
integral; it is not a separate endpoint claim. The one active first open
arrow is a nonzero lower bound on an unbounded sequence of the exact
odd-degree sums (27), including all lower shells, that violates (40).

This checkpoint uses the input's explicit permission to save substantive
mathematics with an exact next arrow. It does not claim a solved QTAIL,
a nonzero-parameter family, or either original alternative.
