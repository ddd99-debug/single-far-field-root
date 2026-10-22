# Real shape source audit — native advice, not a fact

Author: native sub14. Execution backend: PHAROS. Written 2026-10-11, during the bounded launch beginning approximately 07:26:50 UTC. Native home: `subagents/sub14/`; actual stdout log: `subagents/sub14/logs/20261011T152650.log` (filename uses local time). No helper, fact_submit, verifier, mathematical computation, account/model change, Git action, or outward message. Zero fresh-final-review credit.

This launch has a 360-second cap, tighter than the unchanged stage reserve 2026-10-11T14:18:05.888300Z and stop 2026-10-11T14:21:05.888300Z. No next round or stage is launched.

## Answer to main

Neither inspected source supplies a theorem eliminating the real phase-locking annihilator of the **two original matched walls**. Kirsch supplies the appropriate single-obstacle derivative foundation. The other paper supplies conditional single-obstacle linearized reconstruction statements, with topology, spectrum, and scalar-field qualifications that cannot be silently transferred. Its two-by-two system is shape plus flux for ONE obstacle, not two nested matched responses.

The first unpaid transfer is from vanishing of a full complex far-field/adjoint datum for one obstacle to the much weaker real boundary phase condition for the actual cross-wall map. No inspected argument pays this transfer, even after quotienting the main note's translation kernel and constant annihilator. The original fixed unit plane and all critical zeros remain.

## Sources, versions, and actual reading

All downloaded files are in `stages/20261011T061631Z/literature/real_shape_audit/`.

* Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems **9** (1993), 81–96, DOI [10.1088/0266-5611/9/1/005](https://doi.org/10.1088/0266-5611/9/1/005). Read the [ETH-hosted publisher scan](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), including its IOP download cover. Saved as `Kirsch1993.pdf` and `.txt`. Actually read §2, printed pp. 82–88: domain definition, Theorem 2.1, its proof, the following remarks and Lemma 2.2 with proof. Also read the introduction and beginning of §3 only. Crucial printed pages 83 and 88 were rendered and visually inspected, saved as `Kirsch1993_p83.png` and `Kirsch1993_p88.png`. No claim to have read §4.
* Olha Ivanyshyn, Rainer Kress, Pedro Serranho, *Huygens' principle and iterative methods in inverse obstacle scattering*, Advances in Computational Mathematics **33** (2010), 413–429, DOI [10.1007/s10444-009-9135-6](https://doi.org/10.1007/s10444-009-9135-6). Read and saved the [Springer version of record](https://link.springer.com/content/pdf/10.1007/s10444-009-9135-6.pdf), `IvanyshynKressSerranho2010_springer.pdf` and `.txt`, online publication 22 July 2009. Actually read pp. 414–425: setup, §§2–3 in full, Theorems 3.1–3.3 and their proofs, Corollary 3.4, Remark 3.5, convergence caveats, and §4 through Remark 4.1. Visually checked pp. 419 and 422 (`IKS_p419.png`, `IKS_p422.png`). Numerical examples were not audited. The open-access notice on p. 428 permits noncommercial reproduction with attribution to these authors and source.
* The requested [Leiria institutional PDF endpoint](https://iconline.ipleiria.pt/server/api/core/bitstreams/a68ab344-4dbd-494d-8488-49e1281b4887/content) was unavailable to this launch: HTTPS curl returned SSL_ERROR_SYSCALL, HTTP fallback returned 502, and browser fetch timed out. This was recovered by the publisher download; the paper itself was available. A UAb repository record naming `iva-kre-ser-corrected.pdf` was located but that manuscript was not downloaded/read or compared. No separate corrigendum was inspected; no claim is made about that manuscript's differences.

SHA256: Kirsch PDF `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`; IKS publisher PDF `5e3e3e74bc12ab68934d46f7b660d799d2c9fa2d4652b650b8e5176686dcec60`.

## Kirsch: precise usable scope

Theorem 2.1, p. 83, concerns a bounded connected obstacle with C² boundary in dimension 2 or 3, fixed k and incident plane, and **real** vector perturbation a in C²(Γ;R^N). The derivative is the far field of the outgoing solution with trace

`u' = -(a·ν) ∂νu⁰`.

Its pp. 83–87 proof uses an artificial enclosing boundary, exact exterior DtN, and pullback to a fixed domain. It requires no interior nonresonance or finite-zero assumption. The artificial sphere is not an obstacle topology assumption. Page 88(a) gives convergence on exterior compact sets.

Lemma 2.2, p. 88, prints a finite-zero restriction on **a·ν**, not on ∂νu⁰. The scan confirms this; it is not an extraction substitution. Its proof uses Rellich and absence of an open patch where ∂νu⁰ vanishes, obtaining a·ν=0. It does not prove arbitrary vector-field injectivity, since tangential directions are invisible. For normal smooth speeds this is the familiar single-obstacle kernel argument. No dense-range theorem appears here.

Project check: smooth legal CB walls satisfy this derivative regularity, without deleting critical zeros. The theorem justifies the individual outgoing derivative; its conclusion is not injectivity or density of the matching map A_N.

## IKS: distinguish all relevant operators

Here `p` denotes the paper's **boundary parametrization**, not the project's incident plane. Its `q` denotes a boundary update, not the project's normal derivative. Let `S_p=A(p,·)` denote its single-layer boundary map and let `B_p q=A'_∞(p,ψ;q)` denote the derivative with the flux density held fixed.

| Location | Published content and indispensable scope |
|---|---|
| §2, p. 417 | An injective smooth global parametrization of the boundary by S^(m−1), m=2,3. Geometric variable in C²(S^(m−1);R^m), density and output explicitly complex L². This is not the entire general CB class with handles. |
| §3.1, pp. 418–419 | Inverting S_p assumes k² is not a Dirichlet eigenvalue in the obstacle. The normal update is q=zν∘p, equation (3.2). |
| Theorem 3.1, pp. 419–420 | The fixed-flux operator B_p on normal L² updates is stated injective with dense range, under an additional Neumann nonresonance condition. The preceding Dirichlet condition is needed for the displayed S_p inverse. Injectivity proof: exterior Rellich, double-layer jumps, interior Neumann uniqueness, then ψz=0. Density proof: an adjoint Herglotz field has zero Neumann data, and interior Neumann uniqueness forces it to vanish. |
| Theorem 3.2, p. 420, equation (3.5) | Holding ψ fixed keeps only the first term of the full derivative of the physical boundary-to-far-field map. Therefore Theorem 3.1 must not be relabeled as a theorem for the full physical derivative. |
| Theorem 3.3, pp. 421–422 | At the physical density, with Dirichlet nonresonance, eliminating the density correction χ from the linearized data and field equations gives the usual physical Newton equation. Both equations belong to one obstacle. |
| Corollary 3.4, p. 422 | At the exact solution, the simultaneous shape/flux linearization is stated injective with dense range when k² is neither a Dirichlet nor a Neumann eigenvalue in D. It invokes earlier derivative results [3,25]; there is no separate proof of a real two-wall range theorem. |
| §4, p. 424, equations (4.2)–(4.3) | Density-to-far-field injectivity/density is cited under Dirichlet nonresonance; this varies a complex density. Normal update injectivity at the exact boundary is also asserted. Neither statement is a two-wall control theorem. |

### Scalar field and zeros: what the proof actually supplies

The paper starts with real geometric parametrizations. In Theorem 3.1 the abbreviated notation `L²_normal` and the scalar z are not explicitly tagged R or C. However, the displayed adjoint equation at the bottom of p. 419 is a **complex equation**, involving the conjugate of ψ; the p. 420 proof uses it to obtain full zero Neumann data for a Herglotz wave. This is the complex-linear annihilator argument. The text does not supply the separate real-annihilator argument needed when only real normal controls are allowed. Do not silently promote this to a real-control density theorem. This is a limitation of the inspected proof's applicability, not a claimed refutation of every possible real-density statement.

No finite-zero assumption on ψ appears in Theorem 3.1. Its proof states that ψ cannot vanish on an open patch and also asserts continuity of z by a jump/Fredholm argument. For the project's smooth h, continuity is already present, but neither observation gives a nowhere-zero derivative, bounded reciprocal, or smooth divisibility of a general datum by that derivative. For any proposed use on arbitrary L² controls, the claimed regularity step for z at zeros of ψ must itself be checked: regularity of a product ψz cannot simply be substituted for regularity of z. That referenced argument was not independently reconstructed here.

The p. 423 discussion explicitly identifies nonvanishing normal derivative as a restrictive assumption in a separate convergence analysis. It must not be imported into the present fixed-source setting. Suggested combined-potential modifications on that page are further references, not a proved removal here of every spectrum/topology/real-control restriction.

## The first unpaid transfer to the original two-wall map

Main's `math-main/MAIN_04_REAL_CONTROL_KERNEL.md` and `control/N_ROUND6_TASK.md` retain

`A_N h = Im(conj(r) v_h|Γ_+)`, with `h` real, `v_h|Γ_- = -h q_-`, and `v_h` outgoing.

The useful foundation is only that Kirsch identifies this individual physical derivative. The following transfers are unpaid:

1. **Measurement change.** A_N h=0 is not zero far field of v_h. It permits a nonzero outer trace aligned in complex phase with r. Rellich's zero-far-field step in the cited injectivity proofs therefore cannot start.
2. **Real adjoint change.** The current annihilator equation is `Im(q_- ∂νW_z)=0` on Γ_-, with `L W_z=-z conj(r) δ_(Γ_+)` on the whole inner exterior. This is not full vanishing Neumann data for an entire Herglotz solution. Turning a real phase identity into full Cauchy vanishing is exactly the missing arrow. The opposite-wall source cannot be discarded when applying continuation or radiation arguments.
3. **Critical-zero change.** Where r vanishes, A_N h=0 is silent about v_h. Full matching still demands `v_h|Γ_+ + h_+ r=0` for a **real smooth** h_+. Even away from the zero set, pointwise phase alignment does not prove smooth extension of the quotient through that set. None of the inspected theorems supplies it.
4. **Kernel/cokernel check.** Main's unverified derivation retains `A_N(b·ν_-)=0` for common translations and `A_N^t 1=0`. These are consistency constraints, not facts created by this audit. A full injectivity/full-real-L² density import would contradict those retained identities. A potential quotient statement would need a new proof, including the source and zero-set restrictions.
5. **Consumer gap.** Even a proved quotient rank statement or perturbation that breaks equality would describe control near a hypothetical matched pair. It would not exclude that original isolated pair or construct a fixed-data path. Neither paper supplies such a path.

Thus the immediate useful citation is Kirsch Theorem 2.1 for the derivative. IKS contributes warnings about which linearization is being used and the exact locations of conditional range claims. This audit obtains no new separator or general CB uniqueness implication.

## Overlap and evidence status

Read PROBLEM.md, AGENTS.md, OPERATOR.md, current expert_guidance/GUIDANCE.md, LIVE_STAGE.json, N_ROUND6_TASK.md, and MAIN_04_REAL_CONTROL_KERNEL.md including the constant adjoint mode. Applied the prior-work skill narrowly, subordinate to the explicit no-helper and no-broad-survey instructions.

Executed fact_search and gm_search before any novelty language. Explicit project-name MCP calls initially errored; the pinned-project retry succeeded. Queries included `Kirsch shape derivative`, `shape derivative`, `Ivanyshyn Kirsch dense range finite zeros`, and `Kirsch Huygens boundary derivative dense range`. Read the full GM entry `282bb7f5ff7f505a` (native sub12 transfer advice). Fact search returned `2abf707933a28273` and other scoped existing facts, not an inspected ready-made theorem for this real A_N range. No proof from those search hits is used as a dependency here, and no global novelty claim is made.

This report and any GM entry derived from it are attributed source advice only. All project mathematical claims remain subject to the existing verifier gate.

Published one attributed advice record through the official `pharos mcp-call gm_add` recovery interface: GM id `f8021d4e541e1e67`, kind `direction`, `verifiable=false`, successful `isError=false` receipt at approximately 07:31:24 UTC. The gateway author is not a claim of mathematical authorship; the payload identifies native sub14. Report completed within this launch's 360-second cap.
