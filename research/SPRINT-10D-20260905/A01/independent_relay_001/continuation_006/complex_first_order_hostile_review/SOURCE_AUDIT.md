# Primary-source and runtime evidence

This file records actual access and the precise role of each external dependency. The independent mathematical review is in `AUDIT.md`. The source checks do not substitute for its derivations.

## Kirsch shape differentiability

A. Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81–96. Primary institutional copy:

https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf

The initial legacy URL `https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf` failed through the browser tool on this reviewer's first attempts. The final institutional URL subsequently opened successfully as a 17-page PDF. Printed pages 82–88 were read from the parsed primary PDF, including Theorem 2.1 on printed page 83 and the fixed-domain proof on pages 83–87. A PDF screenshot attempt was unavailable; no visual screenshot inspection is claimed.

An additional independent direct fetch with the already installed bundled Python, `urllib.request`, and `pypdf` succeeded. It requested the legacy URL and followed its redirect to the final URL above. It downloaded 596291 bytes in memory, SHA256 `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`, with 17 pages. The command exited zero. Printed pages 83 and 87 were independently re-extracted and read. `SOURCE_ACCESS_METADATA.json` and `source_recheck.py` preserve this actual access record; the full PDF was not saved.

The dependency used is differentiability under smooth boundary perturbation, the H1 material-derivative proof on a fixed domain, the Eulerian conversion, and the sound-soft derivative boundary value involving the normal speed and normal derivative. The primary statement gives uniform far-field differentiability. The complete reviewed topology addendum, using fixed-sphere traces and the outgoing DtN map, separately proves convergence in each C^m observation-angle seminorm. We do not attribute that stronger wording to the source theorem itself.

## Spherical special functions

Primary NIST DLMF pages actually opened and inspected:

* https://dlmf.nist.gov/10.49 — equations 10.49.17 and 10.49.18 give the exact spherical-Hankel modulus-square polynomial and its positive coefficients. The page also supplies the elementary initial spherical j/y formulas and finite outgoing-Hankel expression.
* https://dlmf.nist.gov/10.51 — equations 10.51.1 and 10.51.2 give the order recurrence and derivative relations.

The all-large-order estimates in the candidate are derived from the positive polynomial, including a term-ratio majorant proved for every index. They are not an unsupported appeal to a large-order asymptotic with an unspecified remainder. The integral bound for j_l is checked by integrating the standard exact integral representation and its beta integral. The angular conversion identity is separately derived from the Legendre differential equation and elementary recurrences.

## Certified ball inverse

Primary software documentation opened and inspected:

* https://flintlib.org/doc/acb_mat.html — `acb_mat_inv` guarantees an enclosure of the exact inverse on success and verified invertibility; approximate inverse methods are separately named and not used here.
* https://python-flint.readthedocs.io/en/latest/acb_mat.html — the standard `inv` method performs a checked inverse and fails if it cannot verify the matrix. The candidate does not request an approximate inverse.

The executed installed package is python-flint 0.7.1, not the current documentation website's release number. The runtime version is recorded explicitly in `REPLAY_CHECK.json`. The mathematical code uses the ordinary Acb matrix inverse and checks full interval row sums strictly below the threshold. This review does not claim a new formal verification of FLINT itself; directed ball arithmetic is the declared computational trust boundary.

## Standard PDE dependencies and exact scope

The fixed smooth sphere exterior Dirichlet problem has a unique outgoing solution; equality of its full far field implies equality outside by Rellich. The trace theorem, the bounded sphere exterior DtN map, the fixed-sphere far-field Green formula, and unique continuation are used in their usual smooth-boundary Helmholtz forms. Here they do not involve arbitrary common-exterior connectivity assumptions: the first-order construction and outgoing comparison occur outside actual spheres, or their smooth small shape paths. The real control uses an entire incident solution and therefore has identically zero scattered field directly.

No prior verifier verdict is treated as a mathematical premise. No external source is used to infer a nonlinear continuation from the first-order theorem.
