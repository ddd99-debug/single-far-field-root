# Costabel–Dauge 1993: finite-order edge expansion versus seed realization

Native source helper sub15, 2026-10-11. **UNVERIFIED literature advice.**

**Source/version.** Martin Costabel and Monique Dauge, *General edge
asymptotics of solutions of second-order elliptic boundary value problems I*,
*Proceedings of the Royal Society of Edinburgh A* 123 (1993), 109–155,
DOI [10.1017/S0308210500021272](https://doi.org/10.1017/S0308210500021272).
Read the [original authors' posted manuscript](https://dauge.pages.math.cnrs.fr/publis/CoDa_GenI.pdf),
downloaded via the legacy Rennes URL which redirects there. It has 52 PDF
pages with its own pagination; locations below are **manuscript pages**, not
journal pages. The [publisher record](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/general-edge-asymptotics-of-solutions-of-secondorder-elliptic-boundary-value-problems-i/54DBE17840E777FA41DEB8CE7F8D4FB2)
and the [author's publication list](https://dauge.pages.math.cnrs.fr/CV/PublisMD.html)
identify the 1993 publication. The PDF metadata's 2007 creation timestamp
is not an article revision date. No version number or dated revision is
printed in the inspected manuscript; no typeset-byte equivalence is claimed.

**Carrying statement.** Theorem 6.1, p.42 (geometric versions 1.1/1.3,
pp.5–8): for analytic second-order elliptic \(B\) satisfying hypothesis
4.2, an existing \(u\in\dot H^1(I'\times\Gamma_{\rho'})\),
\(Bu\in H^{s-1}\), \(s>0\), has, for each \(\varepsilon_0>0\) and
edge point, a local finite expansion

\[
 u=w+\sum_p(c_p*\Phi)(y,r)\varphi_p(y,\vartheta)
       S[\mu_{p1}(y),\ldots,\mu_{pJ_p}(y);r],
 \qquad w\in V_0^{s+1-\varepsilon_0}.
\]

The exponents are \(k\nu+\ell\) below \(s\), \(\varphi_p\) are analytic,
and \(c_p\in H^{s-\max_j\Re\mu_{pj}-\varepsilon_0}(I)\).
The local \(\dot H^1\) convention means zero trace on the two wedge
faces only (§2.b, p.12). Hypothesis 4.2 is a weighted estimate away from
the indicial thresholds; remark 4.3 supplies it for strongly elliptic
operators. Analytic curved faces and curved edges are allowed (§1.a–b).

**Proof mechanism.** Freeze the transverse principal operator, invert its
Mellin pencil and extract residues (§4). Group crossing poles using divided
differences (§5). Proposition 5.1 constructs a finite correction to a
singular right-hand side, leaving a controlled higher-order remainder.
Lemma 6.2 iterates these corrections; the proof of theorem 6.1, pp.45–46,
decreases both the edge interval and transverse radius at successive steps.

**Applicability — helper inference.** This is more geometrically general
than the 2011 straight-edge estimate, and its scalar strong ellipticity
fits the local physical Helmholtz operator. Its input is nevertheless an
actual solution, and the coefficients in its decomposition are extracted
from that solution. Neither theorem 6.1 nor proposition 5.1 provides
exact homogeneous solutions with a prescribed complete sequence of
canonical X kernel coordinates and uniform exponential bounds in the
initial degree. A finite correction modulo a remainder is not such a
solution. Taking the regularity threshold \(s\) to infinity in this proof
does not produce a fixed positive neighborhood or estimates uniform in
\(s\) or the leading exponent. The introduction, p.3, itself separates
analytic-space estimates as another question.

**Reading ledger.** Read introduction and §1.a–e through theorem 1.3 and
remarks 1.4–1.5, pp.1–8; local space convention §2.b, p.12; §4 setup,
hypothesis 4.2, proposition 4.4 and proof, proposition 4.5 and its Mellin
residue mechanism, pp.24–30 (not every subsequent coefficient estimate);
proposition 5.1, lemma 5.3 and their complete printed proofs, pp.37–40;
theorem 6.1, lemma 6.2, their complete proofs and theorem 6.5, pp.42–46.
Earlier auxiliary weighted-space lemmas, the full coefficient-estimate
chain, coordinate-change §7 and appendix §8 were not fully read.

**Part II.** Its original publisher/author locations were located; it was
not downloaded or proof-read. No precise convergence claim requiring it
was found in the inspected Part I. Part I directs to II for general
boundary conditions and bundle refinements, not a theorem which has been
checked here to realize arbitrary compatible formal seeds. No absence
claim about all of Part II is made.

**Files / status.** One PDF and one text extraction are saved under
`literature/papers/Costabel_Dauge_1993_General_edge_I.*`; stage report
contains hashes. No arXiv identifier is claimed. No withdrawn Liu source
is used. No fact submission, new review or worker assignment was made.
