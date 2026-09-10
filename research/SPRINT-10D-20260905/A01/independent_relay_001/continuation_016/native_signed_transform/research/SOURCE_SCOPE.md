# Source scope and retrieval

The original target in data/relay001/continuation_016_signed_transform.md
was read and independently assessed in native memory before opening any
matching reference contents. Only this workspace was inspected. All
downloaded material is inside this problem's matching reference directory.

The staged mathematical derivations actually used are
ACTUAL_SOURCE_PROOF.md, M02_COMPLETE_PROOF.md and TAIL_PROOF.md.
ACTUAL_SOURCE_METHOD.md and ACTUAL_SOURCE_RESUME.md were also read to
understand formulas and numerical limitations; historical verdicts were
not imported. The needed actual-input estimates are reconstructed in
PROOF.md Lemma 0. The exact head computations were rerun, including a new
low-y-denominator certificate. The copied numerical code is not used as
an infinite-tail premise.

Two theorem-search retrievals were made through search_arxiv_theorems.
The first requested exact Legendre/Hankel Fourier-Borel cancellation
criteria. Its five hits concerned Darboux boundary asymptotics,
Nikishin transforms, double Gegenbauer expansions, isolated meromorphic
poles and stable-algebra factorization. None supplies this actual
recurrence's analytic continuation or a cancellation bound. No theorem
from those papers was used or downloaded.

The second requested the exact triangular multiplier at l(l+1), its
type contraction and the Borel coefficient criterion. Its three hits
concerned Laguerre semigroups, double Gegenbauer expansions and finite
smoothness Legendre bounds. Their hypotheses and conclusions do not
give the exact source transform. The raw response is preserved in
logs/relay001/continuation_016_signed_transform/theorem_search_transform.json.
The new operator result was proved directly.

Web fallback inspected the primary formula sources
[NIST DLMF 18.5](https://dlmf.nist.gov/18.5) and
[NIST DLMF 10.49](https://dlmf.nist.gov/10.49).
HTML, extracted text, exact TeX and a download manifest are in
data/relay001/continuation_016_signed_transform.refs/retrieval/.

For explicit provenance, the contextual formulas checked were:

- paper_id=NIST-DLMF-Ch18, theorem_id=18.5.8, arXiv id=not applicable.
  For nonnegative integer n, the Jacobi polynomial has the finite sum
  P_n^(alpha,beta)(x)=2^-n sum_(l=0)^n binom(n+alpha,l)
  binom(n+beta,n-l)(x-1)^(n-l)(x+1)^l. The specialization alpha=beta=0
  gives the Legendre normalization P_n(1)=1 used here. The new rotated
  coefficient identity is derived directly from the polynomial recurrence
  or Rodrigues expansion in PROOF.md, not from an asymptotic theorem.
- paper_id=NIST-DLMF-Ch10, theorem_id=10.49.6, arXiv id=not applicable.
  For integer n>=0 and z!=0, h_n^(1)(z)=exp(iz) sum_(v=0)^n
  i^(v-n-1)(n+v)!/[2^v v!(n-v)! z^(v+1)]. This is the outgoing
  spherical h=j+i y, not a cylindrical function or incoming h^(2).
  The same finite identity is derived from the radial recurrence in the
  supplied dependency proof. No large-complex-degree uniformity is
  inferred from it.

These are normalization/background checks, not external black-box proof
dependencies. No primary paper result was imported, no useful paper was
left unread, and no unseen proof was cited as solving the signed sum.
The absence of a useful retrieval result is not evidence of falsity.
