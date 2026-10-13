# Dependencies and source status

Execution backend: PHAROS. All new mathematics in DERIVATION.md is
AUTHOR_UNVERIFIED and has not been submitted. There is no new fact_id.

## Accepted carrying input

- **ccec61f8b1a236b2**, complete native statement and proof read. Used for
  original strict-N equal-data entrance, actual q/r, exterior Dirichlet
  uniqueness and full outgoing inner Green representation, with complete
  smooth-shell eigenspace regularity. No rank, density, or tangent-control
  conclusion is promoted into a fixed-pair exclusion.
- **9777c4cd61c4e2fd**, complete native statement and proof read. Used for
  scope and overlap checking. Its outer-wall analyticity and proper-support
  probe-radiation theorem are not premises of an incoming smoothing claim;
  the new derivation does not need their extra analytic machinery.

Both were initially read through the explicitly authorized
baseline/native JSON files because calls with an explicit project
argument returned tool errors. Current live fact_get calls with the
automatic worker binding subsequently succeeded. The entire canonical
result objects, including statement, proof and predecessors, compare
equal to the baseline after JSON key ordering. The stale AUTHOR/UNVERIFIED
headings preserved in the accepted 9777 S/P are not its native status.

## Author sources, not predecessors

- source15, exact germ criterion: complete read; AUTHOR_UNVERIFIED. The
  whole-shell and whole-D_plus endpoint are proved internally in Section 1.
- source16, resonant conormal/source range: complete read;
  AUTHOR_UNVERIFIED. Its warning about full conormals and equivalent Gram
  endpoints informs the audit; no Gram residual is asserted positive.
- source14, complete N37 phase-source proof: complete read;
  AUTHOR_UNVERIFIED. Its phase-circle separation is not the directional
  sphere incident residual and is not imported into Section 4.
- source11/source12: navigation and historical read-coverage summaries,
  both read completely. They are not correctness premises.
- Global-memory 8dc27445931c473b: full earlier proof-attempt evidence read,
  including the prior Hankel and one-wall smooth-density failures. Used
  to avoid claiming novelty, not as an accepted lemma.
- Search hits for d3f5f9ce49d040a2 and related source-cost facts were scope
  navigation only; their proofs were not reread or used as dependencies.

## Primary formula sources actually checked

NIST Digital Library of Mathematical Functions, version 1.2.8,
release 2026-09-15, read online during this round:

- [10.49.17--18](https://dlmf.nist.gov/10.49#E17): the exact positive
  finite expansion of j_l(t)^2+y_l(t)^2. Used only for real t>0 and
  integer l>=0, as written in (4.6); no large-argument replacement.
- [10.50.1](https://dlmf.nist.gov/10.50#E1): W(j_l,y_l)=t^(-2).
  Together with h_l=j_l+i y_l it gives W(j_l,h_l)=i t^(-2).
  Section 2 also checks the radial delta sign explicitly.
- [10.53.1](https://dlmf.nist.gov/10.53#E1): exact power series for j_l.
  The uniform factorial estimate used in Section 7 is derived from it.
- [10.60.1--2 and 10.60.7](https://dlmf.nist.gov/10.60): radial addition
  and plane-wave expansion. The real-harmonic normalization, ik constant,
  convergence regions and all-m sum are reconstructed in Sections 2 and 4.

Definitions, ranges, neighboring derivation notes and the current release
were read. DLMF 10.51, 10.52 and 10.19 were also consulted; the proof uses
exact finite/power-series formulas instead of their asymptotic variants.
The Matlas search for the spherical addition theorem returned three
noncarrying matches. None of those arXiv results was adopted. These NIST
entries have no arXiv identifier; a future authorized submission must
list them honestly as primary formula references, not manufacture an id.

The project's do-not-cite warning for withdrawn Liu arXiv:1610.03237v8
was checked. That paper, and its superseded v7 general-uniqueness claim,
were not used.

## New argument boundaries

All shell Green identities, coefficient formulas, the exact outgoing
kernel (3.5), complete complex pairing, ball source check, and the
inhomogeneous test are internal parts of ONE author derivation.
They are not separate accepted building blocks. No downstream verified
claim is made from them. The first unpaid implications are (4.7) and
the opposite bound specified after (8.4).
