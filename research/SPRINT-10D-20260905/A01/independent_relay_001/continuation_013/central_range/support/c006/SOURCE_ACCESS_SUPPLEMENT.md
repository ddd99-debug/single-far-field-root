# Successful direct access to the Kirsch primary source

Supplement recorded on 2026-09-08 UTC. The frozen manuscripts,
SOURCE_AUDIT.md and their original checksums are preserved.

The previously cited ETH URL redirects to:
[Kirsch's complete primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
Opening that final URL directly also succeeds with the web tool.

An actual urllib.request retrieval, using the existing bundled Python,
returned HTTP 200 and a 596291-byte PDF with 17 pages. Its SHA256 is

    626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34

The completed UTF-8 extraction at 2026-09-08T18:43:22.953073+00:00
has process exit code zero. All printed pages 82–88 were then read
from that extraction; page hashes and exact zero-based PDF indices
are in SOURCE_ACCESS_UTF8_20260908.json. The PDF and extracted
full text were kept in memory and were not saved to the public
research directory. No local full-PDF copy is asserted.

The original access attempt had already retrieved and hashed the
same PDF successfully, but printing its later page text under
Windows GBK raised UnicodeEncodeError and the process exited one.
Its access metadata remains in SOURCE_ACCESS_20260908.json.
The separate UTF-8 run preserves this distinction; it does not
rewrite the earlier metadata as a successful complete printout.
The final check_kirsch_access.py accepts a fresh output filename
and must be run with Python -X utf8 on this host.

Printed page 83, PDF index 3, was additionally rendered directly
from the in-memory PDF with the already installed pypdfium2
library and visually inspected. Formula (2.5) explicitly has the
homogeneous exterior Helmholtz equation, boundary trace
u′=−(A·ν)∂νu_0, and outgoing radiation condition. The statement
assumes a C² boundary and a real C² deformation field. The proof
explicitly treats dimension three. No screenshot file or full
publisher page has been added to this public packet.

A first attempt at this memory rendering found that fitz was
not installed and exited one. No installation was attempted;
the existing pypdfium2 renderer succeeded. This rendering
failure has no bearing on the source formula or certificate.

Printed pp. 84–87 give the fixed-sphere exterior DtN variational
formulation, compact perturbation and invertibility, the
identity deformation outside its support, H¹ convergence of
the material difference quotient, and the Eulerian correction.
Printed p. 87 establishes the complete Dirichlet trace and
outgoing field. Printed p. 88 adds convergence on compact
exterior sets. FAR_FIELD_TOPOLOGY_ADDENDUM.md supplies the
explicit smooth far-field norm deduction needed here.

The fixed-incident theorem is used through its actual linear
variational proof for the smooth Herglotz base and the linear
incident perturbation. It does not state or prove a nonlinear
equal-data continuation. No extra assumptions from Kirsch's
later inverse-map discussion or Lemma 2.2 are used.
