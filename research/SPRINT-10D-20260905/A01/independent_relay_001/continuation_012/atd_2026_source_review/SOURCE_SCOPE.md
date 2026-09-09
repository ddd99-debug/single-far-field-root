# Source anchors and limits of reuse

## Actual primary access

Huaian Diao, Hongyu Liu and Longyue Tao, *Stably Determining a generalised Impedance Obstacle from a Single Far-Field Pattern*, arXiv:2604.12835v1, submitted 14 April 2026.

- [Versioned primary PDF](https://arxiv.org/pdf/2604.12835v1).
- [Primary HTML](https://arxiv.org/html/2604.12835v1).
- [Primary metadata](https://arxiv.org/abs/2604.12835).

The PDF was actually downloaded and its full text extracted. Printed page numbers agree with physical PDF page numbers, 1--61. Selected full pages were rendered and visually inspected; these private assets and the PDF/text hashes are in FREEZE_MANIFEST.json. The HTML was also opened, but the original PDF controls ambiguous signs, primes, absolute values and normal conventions.

This is the observed v1 preprint, not a separately checked journal publication. No inference is made from third-party indexing dates.

## Precise reading coverage

The following complete relevant blocks were read, not merely their abstracts:

| Block | Printed pages | Role in this bounded check |
|---|---:|---|
| Theorems 2.1--2.3 and surrounding definitions/remarks | 9--13 | Exact claimed quantitative and qualitative scopes |
| Geometry assumptions and Definition 3.1 | 14--15 | Finite polygonal/polyhedral faces, scale/angle and accessibility assumptions |
| Proposition 3.2 and its expansion proof; CGO definitions | 17--21 | Taylor/spherical normalization and phase convention |
| Section 4 | 21--27 | Actual propagation argument and cited rather than reproduced inputs |
| Entire Section 6 | 37--48 | All displayed three-dimensional ATD identities, upper/lower extraction and theorem-closing computation |
| Relevant Section 7 proof chain, including Propositions 7.1--7.2, Lemma 7.2 and final closure | 48--54 | Recursive extraction and imported exclusion mechanism |
| Entire Appendix B | 57--59 | All classical identities and the stated Dirichlet extraction scheme |
| Relevant bibliography entries | 60--61 | Identification of the primary exclusion source |

Not independently reaudited: the entire two-dimensional Section 5, Appendix A's full direct-problem/Mosco framework, all literature cited for geometric accessibility or regularity, and every other regime of the paper. Thus this is not a full validation or rejection of the paper's main theorem.

Original PDF pages visually checked and saved here: 38--39, 46--47 and 58. Page 39 explicitly fixes the normal outward from P_h. Page 46 contains (6.37)--(6.40). Page 47 shows the absolute values in (6.41). Page 58 confirms that the second anchored term in (B.2) contains partial_nu(u'), with a prime.

## Exact limitations in the primary text

Theorem 2.1 concerns the specified polygonal/polyhedral admissible class. Its coefficient-weighted estimate is not an arbitrary-smooth-obstacle theorem. The detailed three-dimensional calculation imposes u'(y0) nonzero: pages 38--39 explicitly leave the arbitrary-vanishing-order analysis unexpanded. This matters in a Dirichlet equal-field application, where the comparison field vanishes on the anchored face.

Appendix B supplies the printed Dirichlet model identities and a recursive prescription, rather than a full separate all-order three-dimensional Dirichlet calculation. Sections 7.1 and 7.2 identify nonvanishing with an exclusion mechanism. The present local tests show why that chain cannot be imported here as an unchecked coefficient black box.

This is a limitation of what has been established and read for this proposed use. It is not a declaration that no corrected proof of a stated polyhedral result can exist.

## The primary Dirichlet exclusion dependency

Hongyu Liu and Jun Zou, *Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers*, Inverse Problems 22 (2006), 515--524, DOI 10.1088/0266-5611/22/2/008.

- [Author-hosted published PDF](https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf).
- [Author publication listing](https://www.math.cuhk.edu.hk/~zou/publication.html).

The author-hosted PDF was actually downloaded, fully extracted, and the complete relevant Section 2 path/reflection argument and Section 3 Dirichlet proof were read. Definition 2, Lemmas 4--5 and Theorem 2 are on printed pages 522--523. The supporting reflection construction is on pages 520--522; the analytic continuation and closed-set arguments are on pages 518--519. Printed pages 522--523 were rendered and visually inspected. Printed 522 is physical PDF page 8.

The paper defines a Dirichlet hyperplane as a connected open component of an affine plane with the obstacle removed, rather than an entire affine plane contained in the exterior. It extends a zero trace within that component by analyticity. Such components are bounded for a plane-plus-outgoing field. Reflection across the plane preserves the Helmholtz equation; reflected flat boundary cells then provide new planar zero pieces along an exterior path. The construction either escapes the bounded zero set or leads to limiting zero Cauchy data. Exact flatness is essential to that transport.

The 2026 Definition 2.1 instead literally specifies an entire affine hyperplane contained in the exterior. Those objects are already ruled out by plane-wave behavior at infinity for any bounded obstacle. A bounded zero patch is not automatically such an entire hyperplane. This terminology difference must be resolved in any imported global argument.

No claim is made about the complete sound-hard regime. In particular the 2006 sound-hard theorem uses multiple independent incident directions; only its Dirichlet theorem is needed here.

## What this packet establishes independently

PROOF.md proves finite local cone identities, a local coefficient countertest, a corrected Dirichlet identity, and explicit curvature terms without relying on a verdict for either paper. Its local fields have not been realized as physical fixed-plane fields of a bounded obstacle. This physical-range condition is explicitly left unproved.

The original arbitrary-C-infinity obstacle problem therefore receives a precise set of portable local formulas and unproved interfaces, not a new global uniqueness result or counterexample. There was no contact with the external authors and no publication of allegations.
