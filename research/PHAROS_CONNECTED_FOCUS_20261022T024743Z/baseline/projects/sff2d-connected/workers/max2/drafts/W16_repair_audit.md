# W16 v2 repair audit — complete theorem retained

UTC: 2026-10-21 18:12. Worker max2.
Status: complete repaired proof, UNVERIFIED pending native resubmission.

The first complete submission, source_id 7b162d272d9b388a, was rejected
in run 20261021T174945Z_e437cb2edcf2; verification finding
2fbfa66e0948c8be. It had zero critical errors and one gap: the recurrences,
old code and reported two terminal integers did not give a written
derivation of the evaluated Taylor sum. The positive parts were not
written as separate facts. The entire statement (A)--(E) is unchanged.

This repair follows the verifier's analytic-enclosure option. No claim
that the reported old enclosure was false is made. The old exact
procedure, analytic tail, displayed final integers and short interval
are retained, but its terminal integers are now explicitly provenance
rather than mathematical premises.

## New self-contained certificate

For each sign, construct a rational polynomial R_j of degree 160
in the Chebyshev basis. Every coefficient is explicitly given as an
integer divided by 10^30. Q and A from the original signed integral
are the same rational functions, with four complete low-degree integer
numerator arrays. The original signed amplitude is unchanged.

The residual S_j=D^10(A_j-R_j'-Q_j'R_j), D=1+z^2, is expressed by
all 180 exact Chebyshev coefficients per sign, with explicit common
denominators. A complete coefficient formula (21a), derived from
monomial/Chebyshev conversion, the product identity and derivative
identity, specifies each finite rational linear combination. The
highest two coefficient rows are expanded numerically in the proof.
No fitted-value accuracy or numerical linear-solve premise is used:
the listed rational polynomials are the objects of the proof.

The written block sums and total absolute coefficient sums give
|A_j-R_j'-Q_j'R_j|<10^-18 on [-1,1]. A real exponent bound Q_j<4
gives exp(Q_j)<81. Therefore the full signed integral differs from
the exact endpoint expression by <324*10^-18<10^-15.

All four rational endpoint values, their intermediate coefficient
sums, all 21 Taylor-term floor bounds for each of exp(2.002) and exp(2),
the positive Taylor-tail bound, and the final exact fractional margins
are included. This gives
-57300605/10^14<E<-57300595/10^14
and hence
-5730061/10^13<I<-5730059/10^13.
This directly implies the original negative enclosure (D).

The original analytic Taylor remainder is sharpened without changing
its cells or degree: retain M=128*3^16 from (17), which gives
|I-Taylor_sum|<=3^16/(7*2^63)<7/10^13. Together with the new direct
integral bound this derives the original short enclosure (20).
Thus both (D) and (20) now have written support independent of the
old terminal output assertions.

The actual-matrix transfer, same roots, fixed delta, all zero rows,
positive tensor and Bernstein arguments are unchanged. Both real
phases and complete actual original-plane sources remain included.
No new external result or predecessor was added.

## Reading, manual checks and computation scope

I read all 454 lines of the generated exact tables, all four short
polynomial arrays, all coefficient and endpoint tables, and the complete
new written argument. I checked the residual-denominator formula,
degree 179, the two highest residual rows, the Chebyshev coefficient
rules, sign of each endpoint interval substitution, real exponent bound,
integrated residual factor 324, positive-tail estimate, and the stronger
Cauchy-tail factor 3^16/(7*2^63). The coefficient tables and grouped
sums are explicit checkable rational identities in the proof, not
claims of independent manual recomputation of every large integer.

The native failure supplies a concrete reason for computation: a
different, shorter written certificate was needed. The old 256-cell
certificate was NOT replayed. Four bounded DEFAULT calls were made,
sequentially, all via pharos compute and all within computation/:

1. max2_W16_endpoint_probe.py: floating diagnostic to choose a degree.
   Excluded as mathematical evidence for the sign.
2. max2_W16_endpoint_certificate.py: degree 128 candidate; exact
   Fraction residual identities were evaluated after coefficient choice.
   Its residual already sufficed for (D), but not the tighter retained
   (20) using the prescribed tail.
3. max2_W16_endpoint_certificate_v2.py: degree 160; high precision is
   used only to choose rational coefficients, then exact Fraction
   arithmetic produces the complete residual tables.
4. max2_W16_serialize_residual_certificate.py: exact arithmetic only,
   writing coefficient blocks, endpoint sums, positive exponential
   Taylor intervals and exact positive margins.

All computations are evidence, not accepted truth. The verifier is
asked to check the displayed polynomial identities and rational
inequalities without executing code. No heavy tier, new actor, extra
external publication, or positive-only verification was used.

## Binding and changes

Full v2 adoption document SHA256:
b57f906cee6586df92093a3fb10d0236f759175ded75af95c4746dc5a6affd81.
Local v2 JSON before source_id SHA256:
1bffa3513d497ec10db60f225d187e994bc8cdd15efa649dc61fbbb742608de0.
Degree160 exact data SHA256:
2687f28c46a333a25d37f303aa1d1180de9b57ab2489af65c2dc11178aeb4a06.
Generated raw written tables SHA256:
f780b50c370c80bdbe33c25ec020cc94f702cc0070deb571cb24f01a1e507b67.

The table notation was changed before submission to avoid collisions
with the physical currents, obstacles and fields: qpoly/apoly,
calQ/calA, Lambda denominators, and named exponential bounds. Primes
on z-functions are explicitly z derivatives. The numbers are unchanged.

The frozen original source and v1 audit remain preserved. Their
statements that no computation had yet run refer to the initial
adoption stage and are superseded for this repair by this explicit
four-call ledger.

Route worth continuing: yes. Native acceptance of this one complete
theorem remains the immediate gate. After a verdict, read the whole
record and structured report, finish the complete timestamped round
report, explicitly RELEASE the sole turn and end naturally. All-weight
comparison and the original uniqueness theorem remain open.
