# Method, substantive changes and failed tests

CHECKPOINT. No new incident path, wall jet, target object, or physical
normalization was introduced. The work concerns the actual first-field
source supplied in the matching references.

## Exact transform rather than a factorial surrogate

The rotation S_l(w)=i^(-l)P_l(iw) makes all polynomial coefficients
nonnegative. The exact coefficient conversion is

    [w^n] sum_l Z_l S_l
       =L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!.

Applying this to U,V,D,T keeps all lower Legendre shells. Combining
conjugate products before estimating gives PROOF.md (12). Low Taylor
coefficients include contributions from arbitrarily high original
degrees; they are not set to zero.

The angular differential operator
(1+w^2)d^2/dw^2+4w d/dw+2 has eigenvalues l(l+1) on S_l'. Its
triangular monomial matrix gives the exact radial multiplier through
divided differences. The uniform bound (18) justifies both infinite
reorderings and supplies the type contraction. Even the multiplier
alpha^(l+1) maps w^2 to alpha^4 w^2+(alpha^4-alpha^2)/5, disproving
literal dilation as an exact model.

The full mismatch is then (21), or the single signed sum (26) with
exact infinite matched amplitudes (25). Theorem 5 controls all radial
indices whose radiation index lies beyond n+2; their entire contribution
has order at most 1/3. This is an infinite inequality and is only used
to reduce the positive exponential-type test. The contribution remains
in the full exact transform and in all positive-QTAIL requirements.

Proposition 6 takes the supplied top-shell amplitude further: all
internal Legendre shells and all radial multiplier corrections are now
included in the matched amplitude, with a uniform j>=1 bound. Its
sign convention is the negative of the prior H convention. The
coefficient is still Lambda=2(b/A_b-b^4/(a^3 A_a))>0.

## Direct screening

The full-transform route proves exact identities, convergence, an
infinite small-order remainder bound, and a complete matched-summand
asymptotic. It does not prove the remaining signed-sum lower bound.

The Borel route proves a precise necessary analytic property of QTAIL:
the Borel transform of the mismatch must be holomorphic on the punctured
plane. The exact transform is initially defined outside |zeta|>b, but
analytic continuation or a surviving nonzero singularity has not been
established. Matching exponential scales is not a singularity proof.

These routes meet at the single first open arrow PROOF.md (35). A
candidate next method would analytically continue the exact degree
recurrence into a sector, prove zero-free bounds for its Hankel quotient
denominators, and control the head-dependent homogeneous contribution.
That is a suggested attack on (35), not an assumed lemma or a new
independent endpoint. No such continuation is presently justified.

## Counterexample to an invalid inference

Ordinary coefficient expansions, even to all inverse powers, do not
control signed transforms in general. For n>=1, the positive sequence
(1+(-1)^n exp(-sqrt(n)))/n! has the same complete inverse-power
asymptotics as 1/n!. At negative real arguments its extra positive
sum grows at least exp(x-sqrt(x)-O(log x)), whereas exp(-x) decays.
The proof is a single n=floor(x) term and an elementary factorial
estimate. This auxiliary example tests an inference only. It never
replaces any actual U,V,D,T coefficient.

## Computations and their limits

All code used the permitted installed Python and its standard library.
The copied source files were preserved in archive/ and their only
changes, the destination lane names, were asserted before execution in
prepare_sources.py. No old output was overwritten.

Exact computations:

- certify_blocks.py 02: integer-interval M02 head inverse <13, nonzero
  d_0 through d_131, and the exact rational tail perturbation inequality.
- radial_head_check.py: integer-interval y_l(a)!=0 for 1<=l<=128;
  the unsampled tail nonvanishing has a separate analytic proof.
- transform_checks.py: 57 rational monomial multiplier checks, direct
  complex-product versus rotated odd-product identity, and the failure
  of exact dilation.
- reduction_checks.py: nine exact even-degree checks of complete
  central-plus-overflow reindexing, and 83 internal angular-coefficient
  checks. Arbitrary rational vectors test identities, not solvability.

Rounded actual-source computations:

| first-field N | Decimal precision | commutator cutoff B |
|---:|---:|---:|
| 180 | 400 | 220 |
| 300 | 500 | 340 |
| 500 | 600 | 540 |

The commutator includes additional plane-forcing degrees beyond the
finite first field. Each finite polynomial product includes every lower
shell; it is still not the infinite source. The elementary series stop
at 1e-225 and the root iteration at 1e-210. Increasing Decimal precision
does not improve these inherited input stops. No interval claim is
attached to these tables.

At w=20, N=180 gives approximately +1.30424e84, whereas N=300 and
N=500 give approximately -6.00306e82. The relative change N=180 to
N=300 is about 22.73; N=300 to N=500 changes about 2.65e-21.
The smaller-cutoff sign failure is retained in its original JSON/stdout.

For the normalized Borel coefficients |n!k_n|^(1/n), the N=500 diagnostic
gives 10.05767, 9.72061, 9.20772 and 8.73773 at n=128,160,240,400.
These finite values do not prove a positive limsup, let alone its value.
No asymptotic fit is used as a premise.

The new matched-transform check, with N=500 and radial j=0..20, gives
amplitude/leading-expression about 1.03163 at n=400,m=24; the j>=1
correction/leading-expression is about -0.05783. The analytic all-j
bound is in PROOF.md (34). The finite j diagnostic does not certify it.

## Scope of failure and status

Missing lower-bound evidence is not a false mathematical claim. No
counterexample to the actual QTAIL statement was constructed. Neither
the original uniqueness alternative nor an exact physical pair was
obtained. The task's explicit checkpoint provision is used; the native
full-proof verification gate has not been passed or represented as passed.
