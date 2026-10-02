# Sources, exact dependencies, and reproducibility

Only files inside the current generation workspace were read. This author read the entire data/c018_topology/T001.md, the entire data/c018_topology/T001.refs/USER_TASK.md, and the root INPUT_MANIFEST.json. The first attempted manifest path under T001.refs did not exist; the actual root manifest was then located and read. No other author's or reviewer's mathematics was read. No frozen construction lemma was needed, and no historical verdict was imported.

## Primary mathematical sources actually used

### 1. Hatcher, Algebraic Topology

- paper_id: Hatcher_AT (textbook, Cambridge University Press, 2002); arXiv id: not applicable.
- Source: https://pi.math.cornell.edu/~hatcher/AT/AT.pdf
- Local files: downloads/hatcher_AT.pdf and downloads/hatcher_AT.txt.
- Read: Theorem 1.20 and proof, pp.43–46; Mayer–Vietoris sequence and chain proof, pp.149–150; Theorem 3.43 and its proof, p.254, for the duality convention underlying the boundary-sphere lemma.
- Exact hypotheses and needed conclusions: see PROOF.md §1. The two-set van Kampen use has a contractible overlap. The MV use is an open collar cover of S³, not a nonexcisive cover by closed pieces.
- Definition expansion: fundamental groups use a point in the contractible overlap; a free product introduces no relations beyond each factor when the overlap group is trivial. Singular homology coefficients are Z. Orientability is inherited from the ambient orientation.
- Applicability: compact smooth closures admit collars and deformation retracts used in the cover. No wild boundary or nonmanifold endpoint is allowed.

### 2. Hatcher, Notes on Basic 3-Manifold Topology

- paper_id: Hatcher_3M; theorem_id: Theorem 1.1 and the supporting Lemmas 1.2–1.3; arXiv id: not applicable.
- Source: https://pi.math.cornell.edu/~hatcher/3M/3M.pdf
- Local files: downloads/hatcher_3M.pdf and downloads/hatcher_3M.txt.
- Read: explicit C∞ category declaration and complete proof on pp.1–3.
- Complete used statement: a smoothly embedded S² in R³ bounds an embedded smooth 3-ball.
- Context check: this is the smooth embedded sphere theorem. Its proof uses Morse height, disk surgery and reversal by ball attachments. It is not the false wild-sphere extension.
- Scope: identifies the actual SC class after its boundary is shown to be a sphere. It is not an acoustic uniqueness result.

### 3. Souza, Hohlenwerger, de Mattos, Araújo dos Santos

- Title: Characterizations of trivial maps in 3-dimensional real Milnor fibers.
- paper_id: arXiv:1110.5961v1; arXiv id: 1110.5961; theorem_id: Lemma 2.3.
- Source: https://arxiv.org/pdf/1110.5961
- Local files: downloads/1110.5961.pdf and downloads/1110.5961.txt.
- Read: context at the start of §2, complete Lemma 2.3 and proof, and adjacent Lemma 2.4 to distinguish what is and is not being used.
- Complete used statement: for a compact connected orientable 3-manifold M, H₁(M;Z)=0 implies that every connected component of its boundary is a 2-sphere.
- Definition/context check: Lemma 2.3 is a general compact-manifold lemma; no Milnor-fiber hypothesis enters it. The proof is the cohomology exact sequence plus duality and the surface classification; these steps are reproduced in PROOF.md §1.
- Not used: Lemma 2.4's abstract 3-manifold ball equivalence/Poincaré-theorem route. Our object is already embedded in R³, so Hatcher's smooth embedded-sphere theorem gives the needed ball directly.
- Limitation: H₁=0 alone is not treated as a π₁ certificate. π₁=0 is the original SC hypothesis; ball and handle π₁ statements use actual diffeomorphisms or van Kampen.

### 4. Garofalo and Lin (1986)

- Title: Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation.
- Journal: Indiana University Mathematics Journal 35(2),245–268.
- paper_id: DOI:10.1512/iumj.1986.35.35015; theorem_id: Theorem 1.2(i), hypotheses (1.1)–(1.3); arXiv id: not applicable.
- Primary article PDF mirror: https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf
- Publisher bibliographic page: https://iumj.org/article/3224/
- Local files: downloads/garofalo_lin_1986.pdf and downloads/garofalo_lin_1986.txt.
- Read: assumptions and theorem, pp.245–246; complete frequency proof in §2, pp.250–255; doubling and strong-continuation proof in §3, pp.256–257. The scanned theorem and assumptions pages were also rendered and visually inspected because text extraction was imperfect.
- Complete used statement and full applicability check: PROOF.md §6. The actual reflected coefficient is real symmetric, uniformly elliptic and Lipschitz; the harmonic lift gives dimension four and removes the potential. Complex fields are split into real and imaginary components.
- Proof mechanism checked: the adjusted frequency has an exponential-factor monotonicity estimate; integrating its height identity produces a fixed local doubling bound. Iteration contradicts infinite-order L² decay unless the solution is zero. No positivity or sign condition on the solution is used.
- Not used: an unexamined theorem for a bounded potential, any fractional analogue, or boundary continuation on rough cusp domains.

## Search and download history

Installed search_arxiv_theorems was called for the topology inclusion, tree-handle calculation, nested obstacle uniqueness/background, boundary vanishing, Lipschitz elliptic SUCP, and closure of simply connected domains. Raw search responses are in logs/. Most returned papers were irrelevant and were not used. The useful 1110.5961 theorem was downloaded and its proof read. The SUCP search also located a restatement in arXiv:1102.1673; that restatement was not used as the proof source. The actual original GL86 article was obtained instead.

Public queries used general mathematical terminology. No private source, unpublished proof text, original candidate equations, credentials or model prompts were uploaded to a public service.

The MFO Colton–Kress URL failed in the web tool and supplied no dependency. The iumj.org publisher page failed once in the web tool and once in Invoke-WebRequest because of an expired certificate; no certificate setting was changed. A publicly accessible university mirror supplied the full original paper. The arXiv and Cornell downloads succeeded. The pdftoppm rendering of GL86 reported “No display font for 'Symbol'” but produced readable scanned-page PNGs; the theorem and assumptions were inspected visually.

## Reproduction

1. Read STATEMENT.md and PROOF.md in order. The main scoped theorem is last, after its supporting lemmas.
2. Verify the four source PDFs against CHECKSUMS.sha256. The download copies and extracted text are preserved.
3. To reproduce text extraction, run `pdftotext -layout INPUT.pdf OUTPUT.txt` for each PDF, with output inside this author directory.
4. To reproduce the source-page render, run `pdftoppm -f 3 -l 3 -scale-to 1600 -png -singlefile downloads/garofalo_lin_1986.pdf downloads/GL86_theorem_page` from this author directory; page 2 is the assumptions page.
5. Check the topology example in ATTACKS.md by the displayed ellipsoid map and explicit radial inequalities. No numerical scattering experiment is involved.
6. Check the physical proof in the order: all-mode Rellich; existence of a shared-to-distinct transition; normal graph and Taylor estimate; tangent-ball/density lemma; full-jet recursion; harmonic lift and weak reflection; GL86; contradiction to unit incident amplitude and outgoing decay.

No source installation, external-directory read, nested model, numerical scattering search, service modification, Git/GitHub operation, Goal transition, or Lean invocation was performed. No verification-service claim is made.

## Frozen file hashes

These are SHA256 file hashes, not Git blobs or commits. The exact hash of this SOURCES.md is stored in FREEZE.json and CHECKSUMS.sha256 to avoid self-reference.

| Frozen file | SHA256 |
|---|---|
| STATEMENT.md | d2b10ea4a9f874297d70c80e2328fe5733363b5e78024af28a4b4023c18a58d6 |
| PROOF.md | a724e438de1c129512cb333f6cc772424d7d10909a2b9d6b69fbff830eb90137 |
| ATTACKS.md | cbc7f430c6c89ce1be859d70dc426ed9dfc7a27465987776196ab55eac4b40b3 |
| downloads/hatcher_AT.pdf | bebb3032bf9021b956da3bd070eb6c67dc662cf849be9cdf6679f677560e5618 |
| downloads/hatcher_3M.pdf | f3781c43b4ed981f98fab36761d5eefe92bb53cc1a7100a0146954f9af5a029b |
| downloads/1110.5961.pdf | 7771395997df039fb824c78f9ff927eb0361f007e94dce7e3f4316ec369ce17f |
| downloads/garofalo_lin_1986.pdf | b191456ca0b690e8d2dd3121b05c4ee26eea1af0ebeb99d591ebff8254aada74 |

Pre-freeze material and encountered failures are indexed in DRAFT_HISTORY.md. No source proof, failed inference, or download warning is silently converted into acceptance. The edge-port empty-intersection bridge belongs to the lead and is not proved or independently reviewed in this author packet.
