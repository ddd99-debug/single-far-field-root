# Source-specific compact-axis exclusion: K=40

For the fixed complete original-plane sound-soft sphere continuation in T003,
both dimensionless axis functions F_+(t),F_-(t) are nonzero at every real

    5 <= t < 40.

The object is a bounded all-mode numerical exclusion, subject to independent
code/proof review. It is not a whole-ray theorem and does not decide the seed.

The exact covering is:

1. Closed cells [j/20,(j+1)/20], j=100,...,798. The699 cells cover[5,799/20].
2. The quotient G_sigma(t)=F_sigma(t)/(t-40), analytically extended at40,
   is nonzero on[799/20,40]. Hence F_sigma is nonzero on[799/20,40).

Every cell passes on BOTH axes in `certificate_scan01.jsonl`.
The quotient test passes on BOTH axes in `outer_collar_certificate01.json`.
Numerical decisions use exact BigInt integers and outward-rounded intervals
with180 decimal places. The partial sums retain701 orders l=0,...,700;
the infinite tail l>=701 is bounded by DERIVATIONS.md(11). A degree64 local
Taylor polynomial plus the complex-disk Cauchy bound(18) covers whole cells.
There is no angular truncation of the asserted field.

On the quotient collar the recorded lower component bounds exceed

    |G_+(t)| > 0.0015502,
    |G_-(t)| > 1.5197.

The exact first derivative values at40 are enclosed in the raw integer
intervals in that file after adding the stated derivative tail, less than
4.501e-162. The displayed `Q` intervals alone concern the retained partial
sum; the tail is included in the nonvanishing decision and must also be
included if using them as enclosures of the full Q.

## Hypotheses and consequences

k>0 and d are fixed, incident coefficient is1, R=40/k, the mathematical
continuation is only identified with the original ball's physical field for
r>R. No assumption on an inner candidate's radial graph or simple roots is
used. If an allowed inner zero wall encloses0, all its intersections with
the two axial rays must lie at radii strictly below5/k. This does not bound
its off-axis radius or force it to be star-shaped.

## Dependencies and scope

The full exact derivation and rounding argument is in DERIVATIONS.md. Needed
identities are the integer spherical Hankel formula, its positive squared
modulus identity, the spherical Bessel series and positive-weight integral,
and Cauchy's coefficient estimate. Every source coefficient is the actual
fixed a_l=j_l(40)/h_l(40). No old author/reviewer/verifier verdict is a premise.

The general odd-order/phase criterion is not needed inside the excluded
interval: nonvanishing already excludes all zero orders. It remains needed
for any roots eventually found in the unexcluded interval(0,5).

First open arrow: exclude or correctly resolve every wall-compatible axis
zero on at least one ray for0<t<5, with a valid summed t->0 argument.

## Reproduction

From this workspace, with default environment or AXIS_DIGITS=180,
AXIS_N=700, AXIS_J=64:

    node results/c018_topology/T003/authors/A/certificate_scan.cjs 100 799
    node results/c018_topology/T003/authors/A/outer_collar_certificate.cjs

The scan must return count=[699,699], failed=[], finished=true. The collar
must return ok=true for both axes. No external package or install is needed.
An independent reviewer must audit the bounds and arithmetic, not merely
run the executables or accept the summary booleans.

No verifier submission, formalization, global target decision or archive
operation has been performed by this author.
