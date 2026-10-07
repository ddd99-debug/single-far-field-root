# External-reference checks: N, J, A

Root queried the designated arXiv theorem-search tool first for these four groups, using the supplied cited statements; it reported no matching theorem. This worker then used native web fallback, first with the stated theorem descriptions and then with targeted primary-source queries. The retrieved source responses are preserved in reference_web_raw.json. The conclusions below certify citation identity/scope only, not the target physical theorem.

## N9: Escapil-Inchauspe and Jerez-Hanckes, arXiv:2011.10344

Primary source: https://arxiv.org/pdf/2011.10344 (Theorems 3 and 4, PDF page 6; definitions in Sections 2.2--2.5).

The source concerns bounded C^{r,1} obstacles in dimensions two or three and exterior Helmholtz scattering with Dirichlet, Neumann, impedance, or transmission conditions. Its Theorem 3 concerns the material field and Cauchy traces pulled back by the deformation; Theorem 4 concerns shape derivatives, with extensions where domains differ. The stated regularity indices depend on boundary regularity, incident-data Sobolev regularity, and deformation regularity. These are ordinary Sobolev differentiability/stability assertions, not exponentially weighted angular propagation estimates. N9 accurately identifies them as background and supplies its own actual derivative argument. No mismatched theorem application detected.

## N9: Berti, Maspero and Ventura, arXiv:2201.04675

Primary source: https://arxiv.org/pdf/2201.04675 (domain/equations (1.1)--(1.3), spaces (1.4), Theorem 1.2).

The domain lies below a periodic graph in T^d times R and extends to infinite depth. The governing extension equation is Laplace's equation, with the stated condition at negative infinity. The analytic spaces use exponentially weighted Fourier coefficients on the torus. Theorem 1.2 gives analytic dependence of the Dirichlet-Neumann operator from H^{sigma,s} to H^{sigma,s-1}, under the displayed Sobolev-index and graph-smallness assumptions. It does not address outgoing spherical Helmholtz scattering. N9 expressly excludes that substitution; the reference and exclusion are accurate.

## J5: Berti, ICTP, 23 October 2006

Primary source: https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf (Section 1.2, Theorem 1.2.1 on PDF page 6; Remark 1.2.2 on PDF page 10).

The theorem assumes nested Banach scales, an exact base zero, scale-preserving nonlinear mappings on a uniform neighborhood, a uniform quadratic Taylor bound, and right inverses throughout that neighborhood with a polynomial loss in the width difference. A sufficiently small residual produces a zero on the reduced width. Remark 1.2.2 permits a width loss in the Taylor bound and an approximate right inverse with defect bounded by the residual times the datum, also with polynomial width loss. J's description matches. Its actual physical estimates and convergence are proved separately rather than inferred from this reference.

## A5: Mawhin, 1997

Primary metadata: https://apcz.umk.pl/TMNA/article/view/TMNA.1997.008

Readable primary full text: https://apcz.umk.pl/TMNA/article/view/TMNA.1997.008/11668

Theorem 1 (journal page 181) concerns a completely continuous fixed-point family on a bounded open subset of a Banach-space cylinder, absence of boundary fixed points, and nonzero initial degree. It yields a compact connected solution subset spanning the parameter interval; the text explicitly removes the initially stated finiteness assumption on the initial solutions. Theorem 2 (page 183) instead assumes a bounded initial solution set and nonzero initial degree, with a continuous real functional proper on the full solution set and avoiding two values bracketing its initial values. It yields endpoint continuation. Proper means inverse images of compact sets are compact. A5's summaries and its refusal to assume these global physical hypotheses agree with the source.

The alternate tmna.ncu.pl PDF URL produced later native-web internal errors, and publisher screenshots timed out. The publisher's full text nevertheless returned the complete relevant theorem text and definitions. These retrieval failures are not treated as evidence that a reference is absent.

## Findings

No incorrect citation or scope substitution was detected in these four groups. These are technique/background references or expressly excluded analogies; the audited supplied argument does not invoke them as unverified black-box physical/global premises.

