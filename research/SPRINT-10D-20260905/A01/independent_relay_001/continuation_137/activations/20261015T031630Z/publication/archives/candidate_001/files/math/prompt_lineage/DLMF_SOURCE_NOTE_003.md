# Primary formula check and actual access boundary

NIST DLMF HTML pages https://dlmf.nist.gov/10.49 and https://dlmf.nist.gov/10.50 were read using the web reader on 2026-10-15. Exact formulas 10.49.6, 10.49.17–18 and 10.50.1 agree with the identities in ROOT_DTN_CHECK_002.md. Their full scopes are integer n>=0 and nonzero z; using a squared complex modulus requires real positive z. The source page gives its own derivation links. These standard identities are not a new C137 contribution.

The web reader cannot parse application/x-tex. A subsequent direct HTTP attempt to four exposed TeX URLs returned HTTP403. No permissions changed, no retry or alternate transport is attempted after that denial. No successful downloaded TeX corpus is claimed. The already read mathematical identities may be checked directly from the radial equation and finite outgoing formula in the proof; do not cite nonexistent local .tex files.

Read identities: a_j(n+1/2)=(n+j)!/[2^j j!(n-j)!]; h_n^(1)(z)=exp(iz) sum_{j=0}^n i^(j-n-1) a_j(n+1/2) z^(-j-1). Further, j_n(z)^2+y_n(z)^2=sum_{j=0}^n [(2j)!(n+j)!/(2^(2j)(j!)^2(n-j)!)] z^(-2j-2), and W{j_n,y_n}=z^-2. These are exact untruncated identities; all n are retained in DtN.

Broad discovery search also returned unrelated or unexamined uniqueness claims. No such claim, abstract or search snippet is a mathematical premise or evidence of global novelty.
