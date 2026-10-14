# Exact accepted-source and analytic-hypothesis audit

Native Pharos helper sub49. Advice only. This audits the sources actually used by round04; it does not promote source readings or this report into accepted facts.

## Accepted inputs and byte bindings

Three with-proof native getters and one overlap search failed once each in this helper session. No call was repeated. The fallback was the explicitly authorized current-stage baseline/native records and ENTRY_FACT_BINDINGS, checked against the actual unchanged graph files. The parsed native statement and proof hashes also match the baseline's recorded hashes. Raw failures are in RETRIEVAL_FAILURES.json.

| ID | Carrying scope checked | Actual graph SHA256 |
|---|---|---|
| a47c11bc04d476f2 | Assertion 5; proof §§9.1--9.3: compact Lipschitz amplitude, full positive distribution, integrable a, both walls, every regular sheet and no exceptional amplitude measure. Proof §0.3: whole Dirichlet spectrum and energy completeness. | `dd585bebd88eba2ed7e2dd36d94a4a0451bf63e5f20aec331d227f070e38413a` |
| ccec61f8b1a236b2 | Own-fluid matching and smoothness; outgoing inverse and Green symmetry; weak traces/lifts; fluid analyticity and continuation; nonconstant conormal phase and dense nonzero conormals. | `7ff83610e7c6e6e85a3cb51e9d59bac98b8f31a3a2f8129d3d01859753ecbd84` |
| 2abf707933a28273 | Analytic addendum A--B: supporting outgoing, trace, lift and regularity infrastructure. Its main single-layer operator and finite-codimension conclusions are not used. | `b301304a70d34d31f63097850e86c98e9d32a23e50a8f33eabb2f2ced17c13ba` |

All three refer to fixed k>0 and d, the unit plane, complete smooth original walls, strict nesting, and connected own exteriors. No assumed absence of interior resonance is present. The direct-input proof of full amplitude measure is read, rather than replacing it with a regular-node approximation. The a47 proof's geometric ancestor is used there only for interior nodal geometry; its wall-critical estimate is direct. This review does not claim a fresh verification of that entire ancestor cone.

The actual graph had 39 fact files at the inventory read. The preserved opening baseline has 37. The successor B facts are unrelated to this theorem, and neither is used as a predecessor.

## Primary analytic sources personally inspected

The existing project copy of [Chandler-Wilde, Graham, Langdon and Spence (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf), DOI 10.1017/S0962492912000037, was inspected through its existing text extraction at the exact ranges below. The repository PDF browser request failed, so no fresh remote-byte authentication is claimed. The local formatted repository copy and extraction have the author-recorded hashes:

- PDF: `bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32`.
- Text: `d58b630a3207385f4d410eb1a54a3f120129f0f87747b531ec128b1ca7d7d1c8`.

The inspected paper results are: Appendix A.2's domain definitions; A.4's H1 trace/right inverse and anti-duality; (A.27)--(A.29)'s weak normal with an L2 Laplacian; Theorem 2.10 and Corollary 2.28's exterior Dirichlet solvability; Theorem 2.27's combined-potential invertibility; Theorem 2.15 at s=0; exterior representation (2.48); Theorem 2.31's DtN map; Lemmas 2.5--2.8 and (2.23)--(2.24)'s radiation and layer far fields. These are the stated hypotheses and the proofs actually printed there; referenced textbook proofs were not separately read.

| Original location | Application in this candidate and hypothesis check |
|---|---|
| Appendix A.2, pp.273--274; A.4, p.279 | The shell has two disjoint smooth compact boundary components. Finite smooth charts give the bounded extension and trace/lift used here. “Domain” connectedness is checked explicitly in proof §0. No Sobolev extension is treated as a PDE continuation. |
| (A.27)--(A.29), pp.280--281 | The stated source theorem applies to the homogeneous correction and exterior field, but its L2-Laplacian hypothesis is not available for v_a on the shell. Proof §4 constructs v_a's normal from the specified all-H1 F_a instead. The known printed H2/W2^1 inconsistency is not used. |
| Theorem 2.10, p.106; 2.27, p.126; Corollary 2.28, p.127 | Both original own exteriors are connected Lipschitz exteriors; data lie in H^{1/2}; k is positive. Combined potential with nonzero real coupling avoids a forbidden real single-layer inverse. |
| Theorem 2.15, pp.110--111; 2.21/(2.48), p.117; 2.31, p.129 | Weak conormals belong to H^{-1/2}; cutoff layers have local H1 regularity. The present Lambda_out is the exterior DtN, not 2ab's single-layer Lambda. The inhomogeneous volume response is first constructed internally, rather than inserted into a homogeneous representation theorem. |
| Lemmas 2.5--2.8, pp.105--106; (2.23)--(2.24), pp.109--110 | The outer response is homogeneous and outgoing on connected G_+. Zero far field and zero Dirichlet trace are valid uniqueness criteria there. At dimension three, conversion to FF4 removes the source paper's 1/(4 pi) far-field coefficient. The inner source sign is checked separately in proof §11. |

I also opened [Hunter, Notes on Partial Differential Equations, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) in the browser. Personally inspected passages include Theorem 2.10 and Corollary 2.11 with their displayed proofs, pp.24--25; §3.11 and Theorem 3.49, pp.75--76; §4.10 and Theorem 4.25 with its proof, pp.108--109; equations (4.34)--(4.35), p.110; and §4.12/Theorems 4.30--4.31, pp.114--116, including the boundary flattening and displayed tangential/normal derivative proof. A direct PDF download failed with TLS SSL_ERROR_SYSCALL. No local Hunter PDF or binary hash is claimed.

For this application the operator is -Delta, with identity coefficients and zero potential, on a bounded smooth shell. Positivity follows from its Dirichlet energy; the general source theorem alone allows eigenvalues bounded below. All multiplicities are retained. Energy completeness and the H^-1 dual expansion are checked in the accepted a47 proof and the new proof, rather than asserted from an L2-only resolvent statement. Boundary bootstrap is used for homogeneous eigenfunctions or smooth-data corrections after localization and subtraction of a lift. It is not applied to declare the rough response C1. Harmonic analyticity transfers to Helmholtz through e^{kt}u(x) in four dimensions, and continuation always takes place on a connected fluid set.

## New internal arguments not supplied by these sources

The following are not silently imported from a paper: conditional phase minimization and its positive gap; the positive-measure all-H1 trace; the actual source's s^2 variation bound consumer and logarithmic modulus; the scalar primitive regulator measure; uniform forms and H1 density; full-E minimization with invisible coefficients; complete Gram pseudoinverse; the current/control equivalence and the source-return calibration. They have been checked as parts of the single current proof.

The shell spectrum does not pay a physical source sign. Trace/lift theory does not identify an arbitrary H^-1(Omega) extension with the literal F_a. Smoothness of the original field does not imply smoothness of f_a. Interior nodal geometry does not itself give a wall-critical limit. The proof respects all four distinctions.

## Actual reading ranges and limitations

CWGLS text lines read: 1--105, 710--860, 955--1055, 1280--1360, 1690--1818, 1855--1930, 8960--9045, 9210--9370. The initially truncated A.2 part was reread in a separate bounded output. The complete 217-page paper was not read, nor was that necessary for these interfaces. Its local PDF was hashed; the personally read artifact was the existing text extraction.

Hunter was read at the targeted original PDF passages above through the browser; acquisition of all PDF metadata is not claimed as reading all 242 PDF pages. No third-party summary, analytic-wall substitute, regular-divisor source theorem, layer inverse at a forbidden resonance, or new physical measurement supplies an input.

Targeted overlap search was restricted to the actual accepted graph after the failed native search. No accepted duplicate of the complete theorem was located. This is not a literature-novelty certification.
