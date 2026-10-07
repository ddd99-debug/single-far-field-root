# HNS source scope audit

Private supporting research only. No native verifier was started. No claim is made that the original unrestricted one-plane-wave obstacle problem is solved.

## Decisive source finding and version boundary

The publicly readable author-uploaded text is explicitly dated February 18, 2008. In its Definition 2.1, the decisive phrase is: **“non-analytic at every point in ∂D.”** Its preceding definition calls a hypersurface analytic at p when, locally at p, it equals the zero set of one real analytic function; it does not state a nonvanishing-gradient condition. Section 1, Results 1.A assumes a Lipschitz boundary with this property for Dirichlet reconstruction from one incident wave. Theorem 2.2 and Corollary 2.3 analyze the critical nodal set and dense regular analytic part; Corollary 2.4 excludes analytic extension through such a boundary. [Author-uploaded 2008 text](https://www.researchgate.net/publication/257340973_Analytic_extension_and_reconstruction_of_obstacles_from_few_measurements_for_elliptic_second_order_operators), printed pp. 1–5; definition p. 4, corollaries p. 5.

The publisher identifies the journal article as *Mathematische Annalen* 355 (2013), 401–427, DOI 10.1007/s00208-012-0786-0, first published online February 4, 2012. Its abstract supports a Dirichlet single-measurement result for a non-analytic hypersurface, but its full text is subscription content. **This audit has not read the final journal definition, exact theorem number, or complete proof.** The journal abstract and 2008 body have different general Neumann measurement statements. Therefore the author-uploaded body cannot be represented as the journal final. [Publisher](https://link.springer.com/article/10.1007/s00208-012-0786-0).

## Downstream shorthand requiring qualification

The PDF served at the requested version URL of Blåsten, Päivärinta and Sadique, *A single far-field uniquely determines the shape of a scattering screen*, says on printed p. 3 that HNS allows a Lipschitz boundary which is **“not an analytic manifold.”** Reference [19] cites the 2013 journal article. This is an introductory description, not the HNS theorem statement. By itself that wording does not distinguish absence of analyticity everywhere from failure at only some points. It must not replace the precise primary hypothesis. [Requested screen-paper version](https://arxiv.org/pdf/2006.06546v1).

## What can and cannot be concluded

The source-backed conclusion about the fully read version is a restricted-boundary-class result. It is not a license to assert uniqueness for an arbitrary smooth obstacle merely because its boundary is not globally analytic. Nor does the 2008 statement explicitly quantify an unrestricted second candidate. The safe mathematical interpretation used here compares candidates satisfying the non-analytic boundary condition. The exact final-journal scope remains an explicit source gap.

The independent smooth Helmholtz argument in LOCAL_LEMMA.md makes the quantifier issue concrete without relying on a journal theorem: a candidate whose boundary has no nonempty analytic patch cannot have a boundary piece exposed in an equal-data competitor's exterior. It follows that any equal-data competitor contains that candidate. If both boundaries have no analytic patch, applying this in both directions proves equality. If only the first boundary has this property, proper containment remains unexcluded by this argument. This is a limitation of the argument, not a construction of an equal-data pair or a claim that such a pair exists.

For general Lipschitz obstacles, this package does not promote the independent smooth proof to a complete replacement of the source's stratification argument. It also does not certify the 2008 reconstruction indicator implementation. The source reconstruction sections were inspected for their scope: the approximation theorem tests exterior sampling points, and the boundary detection step uses failure of analytic extension. They do not supply a justification here for deleting the boundary-class restriction on an arbitrary competing obstacle.

## Recommended exact wording for downstream reports

“HNS proves a single-measurement result under a non-analytic boundary hypothesis. In the fully inspected 2008 author version, non-analytic means non-analytic at every boundary point (Definition 2.1). This is stronger than merely not globally analytic. We use the independently proved smooth exposed-patch argument only within its stated scope; the complete 2013 journal theorem and any one-obstacle-versus-unrestricted-competitor strengthening have not been verified from the final text.”

## Reading and access record

- Read in full: the author-uploaded text's Section 1 setup and Results 1.A; Section 2.1 definition; Section 2.2 Theorem 2.2 proof and Corollary 2.3 proof, including analytic stratification, the noncharacteristic Cauchy argument and invariance of domain; Corollary 2.4. Read the relevant reconstruction setup, Theorem 2.9, Lemma 2.10 and Theorem 2.11 for the exterior-sampling/analytic-extension interface. This is the 2008 text, not a full read of the entire journal article.
- Read: publisher metadata and complete abstract; the page explicitly marks subscription preview. No login, purchase, or access restriction workaround was attempted.
- Read: the screen-paper introduction paragraph at printed p. 3 and reference [19] at printed p. 16. Its web extraction gives inconsistent cover date information relative to the v1 URL, so this audit identifies the requested served URL rather than certifying a particular archival byte version.
- Ordinary request to the exact RICAM report URL ended with RemoteDisconnected; RETRIEVAL.json preserves that outcome. Web requests to public RICAM host variants also returned tool errors and were not retried through another method. No institutional PDF was acquired or hashed.
- Focused public searches did not yield a readable final-journal author manuscript. The search was bounded rather than replacing missing final-source evidence with secondary claims.
