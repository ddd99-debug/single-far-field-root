# N2b: fixed-plane growth at the source boundary and failed global closure

RH_MODE=RETHLAS_ONLY. This follows the exact four-branch construction in
CHARACTERISTIC_BOUNDARY_JUMPS_001.md. The estimate extends I's separated
coordinate growth to a finite characteristic source boundary; it does not
create an infinity end or control arbitrary logarithmic winding.

## Statement

Keep the original actual q and coefficient-one p. Fix a compact source-boundary
arc not containing the source cut a_* and a small closed two-sided collar K
around it. In each local source-log chart, allow z in K on either its interior
or exterior side, including one-sided values on Gamma. For w in G* of
sufficiently large modulus and logarithmic index n relative to a fixed
large-w branch, the mixed or exterior source-integral fields satisfy

    |U^{sigma e}(z,w)-p(z,w)|
       <= C (1+|w|)^N [1+log(2+|w|)+|n|] exp(C sqrt(1+|w|)),           (1)

for sigma=i,e. The same estimate holds for the reflected phase after
subtracting p^#=p^(-1), with the same actual q conjugated. Every arc term
A_t[q] in the boundary jump has the same square-root exponential bound
without the logarithmic factor.

The constants are uniform up to the finite z source boundary. No source
separation dist(z,Gamma)>0 is required here. The source-cut chart and its
winding index are retained.

## Proof

For z in K, t_s=(z-gamma(s))(w-conjugate(gamma(s))) has modulus at most
C_K(1+|w|). The entire series obey

    |J(t)| <= sum_{j>=0}(k^2|t|/4)^j/(j!)^2
            <= exp(k sqrt(|t|)).

One elementary proof of the second inequality compares the j-th summand
with the 2j-th term of exp(k sqrt(|t|)), using
(2j)!/(j!)^2 <= 4^j. The harmonic-number correction in E is bounded by a
fixed polynomial times the same exponential: use H_j<=j+1 and differentiate
the majorant series. Thus

    |E(t)| <= C(1+|t|)^N exp(k sqrt(|t|)).               (2)

For large w on the selected branch,

    ell_w(s;w)=log w+2pi i n+O(1/|w|),

uniformly in s. For the z source logarithm,

    sup_{z in K, one-sided branch} integral_0^T |ell_z(s;z)|ds < infinity. (3)

To check (3), away from the closest source arc everything is smooth and
uniformly bounded. In a regular smooth source coordinate near that arc,
the real singularity is log|z-gamma(s)|; its absolute integral over a small
interval is uniformly bounded, by comparison with the integral of
1+|log sqrt((s-s0)^2+rho^2)| for a signed normal distance rho.
The continuously chosen argument is uniformly bounded in this local chart.
The remaining compact source part has a uniform argument bound. The initial
log(z-a_*) is bounded because the collar avoids a_*.

Insert (2)-(3) and the bound on ell_w into the EXACT four-branch source
formula. q is bounded and Gamma has finite length. This gives (1).
Integrating over a subarc can only reduce the corresponding absolute-value
majorant, giving the asserted arc estimate. Conjugating E and q does not
change these majorants. The symmetric z-large statement follows by
interchanging the two characteristic variables.

## Consequence at two-phase boundary zeros

Put lambda=(ik/2)exp(-i alpha), mu=(ik/2)exp(i alpha). At a common zero
on a controlled sheet,

    p=exp(lambda z+mu w), p^#=exp(-lambda z-mu w).

Using (1) for both phases yields

    |Re(lambda z+mu w)|
       <= C sqrt(1+|w|)+N log(2+|w|)
                       +log(1+|n|+log(2+|w|))+C.                      (4)

For bounded n, this is the square-root-width restriction around the
characteristic anti-Stokes line, now valid even as z tends to its source
boundary. It does not contradict every possible path to infinity.
For unbounded n, the explicitly displayed logarithmic-index cost remains.
A global holomorphic logarithm on the normalized component does not bound n.

## Why the attempted closure stops

There were three concrete attempts after deriving the jumps.

1. **Use the nonzero total source pairing to make every arc correlation
   nonzero.** The exact determinant jump is
   (i/2)(A_q C_conjq-A_conjq C_q), an alternating cross-arc expression.
   At a mixed point its kernel is not Hermitian. The real involution gives
   the conjugate equation on a different mixed face, not a positive square.
   There is no proved sign. This is a missing implication, not a claim that
   the original source-specific assertion is false.

2. **Set the mixed field to zero using the interior identity.** The identity
   is U^{ii}=0. At z=b in Gamma and w in G*, the exact relation is
   U^{ee}=U^{ie}-(i/2)A_t[q]. U^{ie} is a different source-integral branch.
   Its boundary values on the other source face have the nonzero correction
   (i/2)A_u[q]. Its large-w behavior is p plus the sublinear exponential
   source term in (1). Deleting U^{ie} therefore deletes the term that still
   contains the complete coefficient-one incident plane. This proposed
   identity is false.

3. **Force a forbidden infinity end after excluding regular diagonal
   points.** REGULAR_DIAGONAL_EXCLUSION_002.md excludes the physical sheet
   where q is nonzero, and all arriving sheets where qH is nonzero.
   The actual nonzero source pairing provides a nonempty such arc. But
   the continued outer component can still have mixed finite boundary ends
   disjoint from this arc. The M006 annulus model exhibits this geometric
   possibility without purporting to satisfy the original physical source.
   Estimate (4) only restricts any infinity approach that has independently
   been established; it does not force an approach.

The exact source identity and the unit input were kept throughout. The
remaining problem is not an omitted local jump or a free density. It is the
global compatibility of the two mixed-branch equalities along the actual
normalized component.

## First open arrow

    The original fixed-source outer-wall component cannot satisfy the full
    two-phase mixed-source boundary equalities at all its remaining ends,
    or it must have another end incompatible with the actual logarithmic lift.

No physical counterexample was constructed or optimized. No additional
illumination or finite-mode substitute was used. The full signed physical
circle source sequence, all resonant modes and the original coefficient-one
normalization remain part of the conditional N2 hypotheses.

## Reproducibility

The only estimates are the displayed entire-series majorants and the local
one-dimensional logarithmic integral. Native retrieval for this claim is in
logs/native_search_003.json; its returned Lipschitz-product, Loewner and
harmonic-measure results are not imported. All needed source identities were
read from I and rederived in the first N2b file. There is no numerical claim.

Terminal verdict: CHECKPOINT

