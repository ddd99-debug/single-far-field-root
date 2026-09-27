# Source and method applicability audit

## Actual exposure

Read original `data/c018_original/C018_NATIVE_LEAD_001.md`, initialized the shared native memory id, then read `phase_081/COMMON_INPUT.md` and current C087 staged compact packet. The initial judgment was saved before inspecting any old proof module. Subsequently read phase080 `SUBMITTED_PROOF_REQ1.md`, sections 1–4, to understand the original rough-domain finite-dimensional consequence; it is not a carrying dependency of the final ball test. No other current author draft was read during selection. Parent identified overlap with an old angular-involution route; that route was abandoned and recorded, without reading that old draft.

The semantic child independently contacted D2 after deriving its cap/projection calculation. D2 supplied the public source path and the independently computed physical sign. The final result is therefore history-aware, not pristine blind. No current other-author manuscript is used as a proof premise.

## Public primary source

- Annalena Albicker and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems 36 (2020) 085014.
- DOI: 10.1088/1361-6420/ab98a3.
- Primary institutional copy: https://publikationen.bibliothek.kit.edu/1000123682/87679145
- `paper_id=Albicker-Griesmaier-2020-IP-085014`; arXiv id not identified.
- Downloaded PDF and extracted text stored in this D2 directory; no external file content inspected.

The source works with complete bounded Lipschitz obstacles in dimensions 2 or 3 and connected exterior, allowing multiple components and mixed boundary conditions. D2 specializes to a pure Dirichlet smooth ball and dimension 3. Its convention is u_s=e^(ikr)f/(4πr)+O(r^-2). Its Herglotz operator is the entire superposition with L² angular density, not the single Dirac input.

The full source theorem used for context (Theorem5.3) states: for bounded open Lipschitz B,D⊂R^n, n=2 or 3, with exterior of the pure Dirichlet D connected, B⊆D is characterized by Re F_D<=_fin -H_B*H_B. The relation <=_fin means that the difference has only finitely many eigenvalues of the wrong sign, equivalently a quadratic inequality on the orthogonal complement of a finite-dimensional angular space. D2 uses only **strictly separated containment** closure(B)⊂D, for which the compact propagation map in the proof is justified directly; no boundary-contact endpoint is needed.

Theorem4.1's full proof constructs localized **sequences of different L² Herglotz densities**, even after finitely many orthogonality conditions. It uses noninclusion of ranges of adjoint operators, not a statement that the original δ_d can be approximated after these conditions. This is why the proof does not by itself apply to the original data.

Theorem3.2's factorization and coercivity proof are cited by the paper to a monograph. D2 rederives the needed factorization and explains the relevant layer-potential coercivity/compactness argument in `PROOF.md` section2; the monograph was not falsely claimed read.

D2 makes two explicit changes: H_B is postcomposed with the continuous embedding into L²(∂B), and its quadratic is multiplied by the positive scalar k. The same strict-containment proof works because the resulting extra boundary term is still compact. These modifications are proved; they are not attributed verbatim to Theorem5.3.

## Retrieval record

Native theorem searches were performed for coincidence-kernel regularity, nested physical monotonicity, the original-plane projection issue, and the exact Hankel modulus identity. Results were mostly irrelevant and no returned theorem was used as a premise. The last exact result is preserved in `native_search_hankel_raw.json`; actual earlier queries/results remain in native memory/tool records, with source summaries appended to memory. Public fallback search raw results are `web_search_first.json` and `web_search_monotonicity.json`.

No literature claim settles the original problem. The sole used public primary proof provides a full-operator theorem with a finite exception; the new actual-ball computation tests a proposed input-preserving extension and finds it false.

## Actual tools

The permitted installed interpreter executed the rational certificate. `scipy`, `numpy`, `sympy`, and `mpmath` were unavailable; no package was installed. Existing Poppler `pdftotext` extracted the public source. No verifier request, model launch, child, Git/Goal action, service/config operation, or Device B operation was made.
