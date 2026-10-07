# Source and retained-proof audit

The current input and seven supplied reference files are listed, with full comparison, in COMPARISON.md. They are user-provided context, not a substitute for their arguments or for independent review. The new proof does not use a pending verifier verdict.

## P. A. Martin (2019)

Quadratic quantities in acoustics: Scattering cross-section and radiation force, Wave Motion 86, 63-78. paper_id=Martin2019_WaveMotion86_63_78; theorem_id=equations (15), (16), Section 3.2, and equation (56) for normalization; arXiv id=none identified.

[DOI](https://doi.org/10.1016/j.wavemoti.2018.12.009); [author-hosted primary PDF](https://inside.mines.edu/~pamartin/ref-paps/R144_WMw.pdf).

The bounded helper downloaded this primary source inside the new refs root and read the relevant full derivations in Sections 2.2, 3.1-3.2 and 5-5.3. Its source-access log is retained. The lead read the helper's complete nine-section independent proof and complete source audit.

The relevant source statement is that for a Helmholtz velocity potential in a homogeneous lossless fluid, the steady stress is -rho_0 c^2/(2k^2) times the tensor T used here and has zero divergence in source-free regions. Its far-field convention is e^(ikr)f_M/(ikr), so f_M=ik f in this packet. Physical force is a fixed positive multiple of the normalized force defined here. This is context and a normalization check: the helper proves the stress, optical and full momentum identities directly. The source gives no sign for each separate sound-soft component and no inverse-obstacle uniqueness theorem.

## Carvalho, Kim and McCullough (WAVES 2022)

Asymptotic analysis for sound-hard acoustic scattering by two closely-situated spheres. paper_id=Carvalho-Kim-McCullough-WAVES2022; theorem_id=none used; arXiv id=none identified for this two-page contribution.

[Primary PDF](https://par.nsf.gov/servlets/purl/10357845).

Downloaded, extracted with the existing pdftotext, and both complete pages read, including equations (1)-(7). This is a diagnostic comparison: it imposes Neumann sound-hard data, uses radii comparable to wavelength and a near-contact limit, and discusses finite Galerkin approximations. It does not prove the exact Dirichlet equilibrium constructed here. The change of boundary condition changes the small-sphere leading term, and the near-contact singular coupling differs from our compactly separated centers. No equation from its asymptotic truncation is used as a premise.

## Pedro Serranho (2007)

A Hybrid Method for Inverse Obstacle Scattering Problems, Göttingen dissertation. paper_id=Serranho-2007-dissertation; theorem_id=Theorems 2.9-2.13 and Remark 2.14; arXiv id=none identified.

[Primary dissertation](https://d-nb.info/988952734/34).

The previously downloaded primary PDF and extraction were copied into the new refs root without changing the earlier bytes. The local definitions, exact statements and proofs present on printed pp.21-25 were read again. The source explicitly refers outward for the jump and mapping proofs; this packet does not claim those referred proofs were read. The exact classical local layer and exterior uniqueness statements imported are listed in PROOF.md. Its connected-boundary setting suffices for the final spherical background; the complete componentwise Fredholm argument is reproduced for the wider Green lemma.

## Selective retained exact method

The complete M66_PROOF.md in data/relay001/continuation_012.refs/after_initial_judgment was reread when the small-ball operator became relevant, after the complete new targeted comparison. A byte-identical reference copy is placed under the new refs root's selected_retained directory. Its Green construction, exact unit-sphere operator and scaled-field expansion are reproduced in PROOF.md, with compact-center uniformity checked explicitly. Its pointwise current theorem is not the present force theorem and is not assumed. No M66 status is a premise.

## Retrieval limits

Native search_arxiv_theorems was called for the force identity and for the small Dirichlet sphere force/equilibrium mechanism. The parent focused query returned unrelated dielectric, magnetic Schroedinger, Navier-Stokes and Maxwell results. Those results are retained as raw JSON but not used. Public searches also surfaced sound-hard and externally standing-wave acoustic binding; the complete two-page primary comparison above was sufficient to expose the boundary-condition and approximation mismatch. No unsupported inference of originality, truth or falsity is drawn from retrieval success or failure.
