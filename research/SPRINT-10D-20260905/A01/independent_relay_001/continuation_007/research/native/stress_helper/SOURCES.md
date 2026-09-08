# Source and exposure record

Inputs read in full: `data/relay001/original.md`, `data/relay001/main.md`, `data/relay001/continuation_007.md`.

Allowed prior mathematical proof read in full: `results/relay001/main/continuation_006/circulation_v1/blueprint.md`; also `CURVED_CELL_EXTENSION_TEST.md`. The c006 circulation facts motivated a stronger countertest, but their previous verifier verdict was not used as a proof premise. Other native-memory hits were contextual only.

Local skills read: `.agents/skills/obtain-immediate-conclusions/SKILL.md`, `search-math-results/SKILL.md`, `construct-counterexamples/SKILL.md`.

Native theorem-search queries:

1. “For scattering of a scalar plane wave by a sound-soft bounded obstacle, the integral of the Helmholtz stress tensor gives a strictly positive longitudinal radiation force equal to the transport cross section; bounded nodal regions have zero stress resultant.” No directly carrying theorem was returned. arXiv:1708.08415 Lemma2.5 concerns radial outgoing real boundary flux and was not imported.
2. “A sound-soft scattering field formed from adjacent spherical harmonics with a common azimuthal factor has two analytic closed nodal surfaces, a circulating annular nodal domain, and nonzero equal radiation force on the two nodal obstacles.” Results included arXiv:1801.04037 Corollary2.6, arXiv:1311.3839 Theorem6, arXiv:1604.02624 TheoremK.3 and arXiv:2310.02089 Remark3.1. None supplied the needed construction or carried a proof step.

Web fallback queries concerned acoustic radiation force, scalar plane-wave transport cross section, and Helmholtz Dirichlet stress. Useful primary source:

P. A. Martin, *Quadratic quantities in acoustics: Scattering cross-section and radiation force*, Wave Motion 86 (2019), 63–78. paper_id = DOI:10.1016/j.wavemoti.2018.12.009; arXiv id = none identified; theorem_id = none imported. Primary author-hosted PDF: https://inside.mines.edu/~pamartin/ref-paps/R144_WMw.pdf. Saved as `Martin_2019.pdf`, with installed Poppler extraction `Martin_2019.txt`.

Read applicable definitions and derivations in §§2.2 and3.2, the force/far-field discussion §§4.4,5.1–5.2, and their surrounding normalization. The source's S_ij is the physical stress with a negative positive-constant multiple relative to T_ij in the helper proof. Its scattered far field is normalized as f/(ik), while ours uses F directly as coefficient of exp(ikr)/r. No formula was copied across conventions unchecked. The source warns that plane/outgoing cross terms require care; the helper used an exact Green pairing to avoid an uncontrolled far-field substitution. Every carrying identity and the construction are derived in the new proof files; no source theorem is a black-box premise.

Additional exposure authorized by parent after development: the complete `scale_identity_v1/statement.md` and `blueprint.md` in continuation_007. The review is in `PARENT_SCALE_IDENTITY_REVIEW.md`. This is explicitly separate from the helper's earlier independent stress construction.
