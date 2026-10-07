# Actual derivations, rejected implications, and preserved implementation issue

## Complete two-real Cauchy data

Dimensionless outer radial derivative is exactly

    q_l=-(2l+1)i^(l+1)/(1600 h_l^(1)(40)).

If an inner wall existed, u=Re U and v=Im U would both be real Dirichlet
eigenfunctions with eigenvalue 1 on its actual shell to t=40. They are
independent on every open fluid region: any real relation Au+Bv=0
continues to the exterior, where A cos(z)+B sin(z)+O(1/r) cannot vanish
for all large points unless A=B=0. The two Cauchy traces are therefore
source-dependent, not two adjustable phase controls.

First unsupported inference in the spectral approach: two independent
real shell eigenfunctions do not contradict a general nonspherical
Dirichlet shell. Their eigenvalue need not be simple. No new multiplicity
bound for arbitrary E was obtained, so this is not used as an exclusion.

## Analytic common factor / ratio

The literature search returned unrelated Robin/all-boundary-data and
Steklov results. The useful background was Logunov–Malinnikova,
arXiv:1402.2888v2, downloaded as downloads/1402_2888.pdf and extracted
to .txt. Theorem 2.6 assumes a real-analytic u and harmonic v on the
same open domain with Z(v) contained in Z(u), then u=vf with f analytic.
Theorem 2.7 adds harmonicity of u and gives a maximum/minimum principle
for f on relatively compact subdomains. Its proof uses all nodal-domain
boundary zeros, not merely one closed common boundary.

First unsupported inference: a hypothetical common zero wall does not
give that inclusion of complete nodal sets. Harmonic lifting of the
Helmholtz solutions changes neither this missing hypothesis nor their
independence. The actual outer t=40 wall is itself a source-specific
countertest to the claim that one shared compact wall forces constant
phase. Thus generic common-factor reasoning did not close the target.

## Equatorial signed-tail mechanism

Exact cancellation of i^(2n) and P_(2n)(0) produces positive angular
weights. Every high even radial term is then negative in the real part.
Initial decimal fixed-point diagnostics were positive evidence for a
sign conjecture, not certificates. The N240 t=5 run in particular does
not validate its omitted tail. All diagnostic files remain labeled
DIAGNOSTIC_NOT_CERTIFICATE. No apparent near-root or phase fit was used.

The finite upper sum through l=40 was sampled first and then certified
by exact intervals and endpoint inequalities. The proof retains the
infinite tail by sign, not by an unproved truncation error estimate.

## Whole-cell enclosure repair

V1 used floor((L+H)/2) and floor((H-L)/2) as center/radius. For an odd
integer width this can omit the high endpoint by one scaled unit. The
root identified this implementation issue. It is preserved in
evidence/equator_certificate_v1.cjs and raw/equator_certificate_v1.jsonl.
No independent acceptance had attached to that run.

V2 asserted exact parity of every midpoint and radius; its independent
execution passed, as did its complete coverage check. That code/output
also remain unchanged. V3 uses radius=max(C-L,H-C), so whole-cell
coverage holds even for odd widths. V3 was run from scratch and its
output, including both endpoint inequalities, is the carrying evidence.
The final checker separately verifies each recorded center/radius
containment and the ordered union of all 1,221 cells. Exact edit scripts
and every version SHA256 are in evidence/REPAIR_DIFF.json.

There was no verifier rejection or acceptance. The midpoint observation
is an implementation enclosure finding, distinct from a rejection of
the equatorial mathematical mechanism. Source and output changes do
not inherit any earlier evidence status.

## Remaining arrow

The author candidate includes a complete mathematical argument and
reproducible exact certificate. The remaining arrow is the independent
nonauthor reconstruction of the frozen statement, analytic proof and
actual certificate code/output on the same byte binding. No author-side
program success is reported as completing that external gate.
