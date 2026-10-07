# Exact carrying dependency boundary

The field is the displayed complete coefficient-one plane response for the centered sound-soft sphere with kR=40. All j/y/Hankel conventions, identities, tail estimates, interval arithmetic and endpoint bounds are stated and derived in PROOF.md. Primary formula extracts: NIST DLMF10.53.1,10.49.6,10.49.17--18 (paper_id DLMF-Ch10; arXiv not applicable); URLs https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.49. The modulus identity and source-plane expansion are also reconstructed in Section6A.

The physical corollary uses exact exterior Dirichlet uniqueness, Rellich's zero-far-field lemma and analytic unique continuation for constant-coefficient Helmholtz on a connected exterior. Their assumptions and role are explicitly stated in Section6A. No stability from a small residual is used. The geometric boundary contradiction itself uses only the initial exit from a ray and no topology theorem.

The numerical component is exact outward rational fixed-point arithmetic, not sampled floating output. Certificate code, every mathematical log row, source formulas and exact coverage reconstruction are included. Full mathematical certificate SHA256 d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145, bytes1101447; concatenate the two .txt parts without inserting any byte. This is executable computer-assisted evidence, not proof-assistant formalization.

No C033/C096 shared-wall result, C095 realization/inverse/degree, old verdict, axis pole criterion, simple eigenvalue assumption, finite physical truncation, arbitrary load or altered plane is a carrying dependency. No statement about arbitrary CB/SC pairs is proved.
