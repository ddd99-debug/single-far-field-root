# Primary-source grounding and exact scope

The native theorem-search results are preserved as native_phase_search.json and native_shape_search.json. The initial phase and inverse-Cauchy searches mostly returned unrelated nonlocal, Maxwell or standard Rellich statements; none is used as a proof premise. The shape search returned two-dimensional phaseless/layered or rough-surface statements. Their extra settings were not silently transferred to the present three-dimensional complex-data problem.

Useful contextual primary source:

- paper_id: Kirsch1993.
- Author/title: A. Kirsch, *The domain derivative and two applications in inverse scattering theory*.
- Journal/identifier: Inverse Problems 9 (1993), 81-96; DOI 10.1088/0266-5611/9/1/005; no arXiv id.
- theorem_id: Theorem 2.1.
- Primary author-hosted academic copy: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
- Local complete paper and extracted text: downloads/KIR93.pdf and downloads/KIR93.txt.

Full relevant theorem, in present notation: for a C^2 admissible boundary Gamma of the paper's bounded connected obstacle in R^N, N=2 or 3, a real C^2 vector displacement a, fixed k>0 and fixed incident plane, the domain derivative of the complex far-field map exists and equals the far field of the outgoing Helmholtz solution with Dirichlet datum -(a dot nu) partial_nu U. Section 2 defines the domain derivative through Gamma_epsilon={x+epsilon a(x)} and measures the far-field limit uniformly on the observation sphere. Its complete variational proof, definitions, succeeding remarks and Lemma 2.2 were read.

Applicability: this is background for the derivative characterization, not an imported theorem covering disconnected obstacles, rough defects or the new dimension bound. PROOF_v1 Lemma 3 reconstructs the fixed-sphere variational pullback and its C^2 extension for every physical component. The paper proves no uniqueness of the original nonlinear inverse map; its own post-Lemma-2.2 remark separates the linearized and nonlinear problems. None of its numerical results is used.

All mathematical carrying claims beyond elementary functional analysis are proved in PROOF_v1 or supplied in full by the exact staged C084 foundations read by this author. No world-novelty claim is made for shape differentiation, Rellich, rough H_0^1 cutoff arguments or standard eigenspace compactness.
