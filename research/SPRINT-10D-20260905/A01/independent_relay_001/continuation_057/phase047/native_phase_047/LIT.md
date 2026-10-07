# Actual primary-source retrieval and applicability

Native search_arxiv_theorems was called before web fallback for the new nontrivial branch. The preliminary nested-scattering/operator query returned medium, elastic and full-operator results, not a theorem for the original one plane. Its actual output is in the native tool transcript; this phase did not save a separate raw JSON copy of that first call. The subsequent exact time-reversal query and returned object are saved in search_native.json. No returned theorem was imported.

Actual web fallback and its result object are saved in search_web.json. The selected public primary source was downloaded and extracted inside this phase by retrieve.py; RETRIEVAL.json records exact URL, bytes, hash and extraction exit0. No environment or package was installed.

David Colton, Inverse Acoustic and Electromagnetic Scattering Theory, Inside Out: Inverse Problems, MSRI Publications47 (2003), pp.67-110. Author's chapter on the publisher/institute primary host: https://library.slmath.org/books/Book47/files/colton.pdf. COLTON.pdf and COLTON.txt are complete retrieved artifacts.

Read scope: original exterior Dirichlet equations(2-3), Green representation(2-5), fundamental solution(2-6), far-field convention(2-7); complete Theorem3.1 Rellich proof, Theorem3.2 kernel/range proof, Lemma3.3 optical identity proof, Theorem3.4 normality proof and S=I+ikF/(2pi) unitary conclusion; the complete all-incidence uniqueness proof3.5 was read to check its data boundary. The survey's regularization discussion encountered during text selection was not used as a proof premise.

Definitions checked: its Omega denotes S^2, its Herglotz kernel is in L2 with unnormalized area measure, and its scattered wave uses exp(ikr)/r. A single plane is a finite-measure atom and is not silently placed in that L2 domain. Our conjugation operation is the one on the COMPLETE total field, including the entire wave created by the incoming scattered part. It is not the far-field-only repeated-refocusing map F^*F. The proof here reconstructs that operation directly with both kernels Phi_+ and Phi_-, so no distributional extension of an L2 unitary theorem is imported.

Why this does not solve the original target: theorem3.5 uses equality for ALL incident directions to reach point-source equality. One given plane is insufficient for that proof step. No full Green kernel, extra illumination data or positive norm conclusion is imported. The entire proof closure in P includes the specialized Green/Rellich/measure facts actually needed.

The explicit auxiliary pair in section6 is an antecedent from phase010; its complete P was obtained during this phase for the limited reuse. All geometry, spectral ground-state and ambiguity-classification arguments needed for the present hostile test were reconstructed in the new P. The claim that the pair itself is new is explicitly disavowed. No phase020/024 inverse or phase046 numerical result is a carrying premise.
