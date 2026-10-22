# Primary-source and reading record for the whole N37 repair

Reader: stage11a, round 39, 2026-10-22 UTC. Execution backend: PHAROS.
This is a source record, not a correctness verdict. No gate was invoked.

## Frozen object and actual rejection

The actual terminal JSON in the preceding N37_WHOLE_PHYSICAL_RESPONSE_GATE
packet was read completely, including its repair hints. The actual verdict is
wrong / 1 critical / 0 listed gaps, run20261022T051406Z_210ac2666700. Its
P5 defect is the unsourced calculus and unproved uniform oscillatory remainder
in N37 section 6/(6.4), repeated in the C127 appendix. The terminal report
explicitly distinguishes a rejected proof from a refuted conclusion.

The complete original N37 proof was read in bounded sections, including the
annular construction, supported divergence lift, finite tensor decomposition,
full fixed-load problem, compensation, both signs, nonlinear error and cost.
The complete C127 candidate002 proof and dependency list were read directly
from their preserved source copies. No original artifact or verdict was
edited. S.md is byte-identical to original N37 S. SOURCE_BINDING.json records
the exact original and revised hashes; PROOF.diff is the complete textual diff.

The current TASK was read first. The current operational direction and the
Do not cite / superseded section of expert_guidance/GUIDANCE.md were read.
Indexed gm_search recalled the original author object, the actual rejection,
and the main synthesis. fact_search preceded the new derivation. Native
710f3a7e2925744b and c9b870abbc056ca4 statements were retrieved; their uses
remain exactly the actual finite-body/transverse-zero input and the endpoint
countertest. Native 9c6765dbbdd8695f's proof was inspected for its precise
Taylor source and layer construction. It is NOT a new predecessor. The
revised proof supplies its own specialized construction and cites the primary
source. No A36/A37 or uniform moving-base candidate is a premise.

## Primary sources actually read

1. Gerd Grubb, *Distributions and Operators*, chapter 7 author PDF
   [dist7n.pdf](https://web.math.ku.dk/~grubb/dist7n.pdf), printed pp.163–194.
   Current author download was compared with the existing project copy
   Grubb_Distributions_Operators_ch7_author_2008.pdf and is byte-identical.
   The book's publication year is 2009; the old local filename is not used
   to infer a revision date. Exact version is identified by the hash below.
   Definitions 7.1–7.2 were read, Theorem 7.5 and its full Fourier/Sobolev
   proof were read, Theorem 7.13 and its complete proof were read, and
   Theorem 7.18 plus Corollary 7.19 and their proofs were read. Printed p.178
   was additionally rendered and inspected: the overlined D denotes +i∂,
   while unbarred D in the composition formula is -i∂. This avoids the
   ambiguous plain-text extraction. Only scalar (1,0), classical, properly
   localized versions are used. The partition/parametrix globalization is
   written in P §6a, and the actual finite seminorm bound is derived in
   §§6c–6d rather than inferred from a qualitative source statement.

2. Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf),
   112 PDF pages, downloaded 2026-10-22. The URL's 2018 path is not a
   claim about the revision date; this PDF includes later bibliography.
   §2.2, equations (2.2.1)–(2.2.14), printed pp.12–13, was read in full,
   together with its definitions of the fundamental solution, regions,
   normals and layer traces. Only (2.2.1)–(2.2.9) is used for the local
   construction. Taylor uses a kernel for Δ rather than our -δ fundamental
   solution, and a bounded interior DtN. P §6b computes our positive
   single-layer symbol, exterior +1/2 double-layer trace, negative DtN
   principal symbol, Helmholtz corrections, complete exterior correction,
   and smoothing incoming/outgoing difference. No Markov, positivity,
   fractal, or interior invertibility conclusion is imported.

3. Michael Taylor, *Short Course on Pseudodifferential Operators*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf).
   Current download is byte-identical to the project's file named
   Taylor_Short_Course_Pseudodifferential_Operators_20220620.pdf. Read
   Chapter I §1 definitions and kernel estimates, §2 composition and
   commutators, §3 the L2/Sobolev statements used here, §4 the parametrix
   construction, and §8 the complete coordinate-invariance discussion.
   The carrying uses are the smooth-chart/cotangent rule (8.1)–(8.2)
   and off-diagonal smoothness (1.21)–(1.24). Grubb supplies the numbered
   composition/parametrix results and the longer proofs. No rough-symbol,
   rough-boundary or noncompact bounded-geometry result is used.

4. Lawrence C. Evans and Maciej Zworski, *Lectures on Semiclassical
   Analysis*, version 0.2, [MIT-hosted author notes](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf),
   231 PDF pages. Read Theorem 3.15 and proof (printed p.41), Theorem 4.8
   and proof (pp.53–54), and the §4.2 definition that its symbols are in
   Schwartz space. Also read the adjacent special bilinear-phase formula
   3.16. These are checked leads from the repair hints, not adopted inputs.
   3.15 concerns a compact amplitude and an isolated nondegenerate critical
   point; 4.8 starts with Schwartz symbols. They do not by themselves
   construct the exterior DtN or give our required finite-family bound.
   The actual N37 phases are all linear in one q chart; P §6d proves the
   Fourier-shift remainder directly, avoiding any unverified passage to a
   different symbol class or h-dependent amplitude family.

The sources above are all official author-hosted primary texts. The theorem
search tool was queried for the smooth-boundary Helmholtz DtN statement.
It returned Laplace/interior statements (including arXiv:1406.0934,
Theorem 3.2), not the complete outgoing construction needed here. None of
those search hits is a carrying citation and no unexamined arXiv theorem
was adopted. Targeted primary retrieval was used thereafter. No broad
library reproving, public upload, private-draft external query, or new actor
was used. The search-math-results and direct-proving procedures were applied
to this bounded repair; all intermediate calculations stay inside one proof.

## Exact source versions

Files are in this worker's downloads/n37-calculus/. Grubb and Taylor short
course text files were reused from the shared project copies after exact
PDF matching; the other two PDFs were extracted once in this round.

| File | SHA256 |
|---|---|
| Grubb_ch7_current.pdf | f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8 |
| Grubb_ch7_current.txt | a3c86b4ac07003d91faabd1328362f67e971c18a82c6c8108df4bcca338a1649 |
| Taylor_DtN_20261022.pdf | 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144 |
| Taylor_DtN_20261022.txt | 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72 |
| Taylor_ShortCourse_current.pdf | 2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475 |
| Taylor_ShortCourse_current.txt | 88622d0335cd45a1d6b96ec80a9fd58fab9ab3c156c90f08839e50b45c0defab |
| Evans_Zworski_v02.pdf | 7267b3f19915ee537a63b3fba59bbb8b7e95a9aab5d6f4f6b191b5d7c18af6fb |
| Evans_Zworski_v02.txt | 37c6d1435a27d8f0040c9cc4a32914b325c112373e07841f64cac26aee299e13 |

The old frozen source S/P and rejected terminal JSON are copied into sources/
for access and hash comparison. They remain historical artifacts. No review
body from another worker was counted as a new personal read, and no previous
no-gap opinion is treated as acceptance of this repair.
