# Exact dependency and search record

The selected sphere theorem is self-contained at the level of standard sound-soft direct solvability and separation of variables. PROOF.md supplies the exact special-function formulas, their normalizations, the all-l tail proof, rational computation and geometric argument. No old theorem verdict is used.

Primary formula sources, actually opened in their surrounding sections and downloaded under sources/:

- NIST DLMF 10.60.7, complete unit-plane expansion in Legendre polynomials and spherical j_l. Definitions: l is a nonnegative integer, t is physical radius times the fixed k, mu is cosine to d. Used only with real t,mu.
- NIST DLMF 10.50.1, Wronskian j_l y_l'-j_l' y_l=t^-2; its proof note (ODE plus normalization) was read and reproduced for h_l.
- NIST DLMF 10.49.1,10.49.6, exact finite outgoing Hankel polynomial; not an asymptotic truncation.
- NIST DLMF 10.49.17-18, exact finite positive modulus polynomial. Its surrounding derivation via the half-integer formula and DLMF10.18.17 was read. PROOF.md independently proves the needed identity by a product ODE, so no unjustified asymptotic-to-exact step remains.

paper_id=NIST_DLMF; theorem_ids are the equation numbers above; arXiv_id=not applicable. Formulas are restated fully with hypotheses in PROOF.md. No newly retrieved paper theorem is imported. Native theorem searches were actually executed for phase, sphere amplitude, frequency, seams and separated scattering; complete raw responses are saved in search_*.json. The search outputs were mostly irrelevant or weaker, and no title match was treated as applicability.

The OPTIONAL background extension uses the complete fixed-obstacle foundation F in staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md, Module0b (read completely for the extension). Required content: invertibility of the fixed positive-frequency outgoing Dirichlet variational operator, fixed-domain local regularity, and the whole outgoing Green representation. BACKGROUND_EXTENSION.md spells out the nonzero-trace lifting and uniform separated-kernel estimates. No rough-defect, phase-counting, derivative-kernel or added-ball repair theorem is used.

Targeted native memory deduplication, not proof dependencies: C082 A3 frequency transversality; phase013/C081 C4 global phase lift; phase016/061 rational seams; C081 B2 phase-cut/stress tests. Their mathematical content is not claimed as new and is not required to prove the sphere countertest.

The original, COMMON_INPUT and current staged attachment were read in full. No current C086 author draft was read. All new files are restricted to this R1 directory and all native records append to the existing shared problem memory.
