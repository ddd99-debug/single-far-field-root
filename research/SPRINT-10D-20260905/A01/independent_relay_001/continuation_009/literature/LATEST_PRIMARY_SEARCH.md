# Additional primary-source search during continuation 009

Root performed actual public web searches during the third native pass on
2026-09-09 UTC, using the queries:

- site:arxiv.org single incident plane wave smooth obstacle uniqueness Schiffer 2025 2026
- site:arxiv.org Schiffer conjecture single far field sound soft three dimensional smooth obstacle
- site:arxiv.org inverse obstacle scattering uniqueness one plane wave C infinity boundary 2025
- site:arxiv.org multiplicity Dirichlet eigenvalue isospectral perturbation Schiffer obstacle

The search returned old claims and results with changed PDE, measurement or
geometry. This is not an exhaustive literature census, and absence of a new
matching result is not a theorem about the original problem.

The 2024 Ramm claim was read directly in its complete three-page publisher
PDF, printed pp.264-266:
[Inverse obstacle scattering with non-overdetermined data](https://www.technoskypub.com/wp-content/uploads/2024/09/5-P5-DOI-V7N3-Inverse-obstacle-scattering-1.pdf),
[DOI 10.62072/acm.2024.070305](https://doi.org/10.62072/acm.2024.070305).
The initial publisher HTML open timed out; the PDF open succeeded and exposed
all three pages. A targeted repository search also located the earlier relay's
source record; no new novelty is claimed for this recheck.

The paper assumes a connected boundary. Its first unresolved inference is
from the fixed-direction Green-function asymptotic (2.2), together with the
zero difference of the corresponding plane-wave fields, to exact equality of
Green functions at finite source locations (2.4). The asymptotic alone leaves
a directional remainder; it does not eliminate that remainder.

An elementary diagnostic makes this distinction explicit. For a nonzero real
vector a perpendicular to alpha, put

    H(y)=a dot grad_y [exp(ik|y|)/(4pi|y|)]
        =exp(ikr)(ikr-1)(a dot y)/(4pi r^3), r=|y|.

This is nonzero and outgoing, and solves Helmholtz away from zero. Along
y=-tau alpha+nu with bounded nu it is O(tau^-2), since a dot y=a dot nu is
bounded. Thus a vanishing leading coefficient on this family of asymptotic
rays does not imply a zero outgoing field. This countertest is not asserted
to be a difference of two physical obstacle Green functions. The missing
physical implication in the paper is not supplied by this diagnostic.

No assertion about the original conjecture is accepted from the paper's
abstract. This bounded primary recheck neither replaces original research
nor modifies any previously frozen review. The active mathematical work is
the actual third-pass construction and the explicitly scoped new proofs.
