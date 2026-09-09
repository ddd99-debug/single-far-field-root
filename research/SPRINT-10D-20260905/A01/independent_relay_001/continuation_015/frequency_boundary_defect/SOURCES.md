# Sources, standard facts, and byte provenance

This packet is a normalization of the exact auxiliary calculations in the already frozen private source review `.runtime/c015_complex_k_source/RESULT.md`. Its proofs are reproduced completely in PROOF.md. A reviewer need not obtain the referenced scattering paper or execute any numerical code to check T1--T4.

## Mathematical dependencies actually used

1. **Power series calculus.** A complex power series with infinite radius of convergence is entire, admits termwise differentiation on compact sets, and composition with a polynomial preserves entire dependence. The needed radius-of-convergence estimate and the complete Laplacian coefficient calculation appear in PROOF.md §1. The sine/sinh/cosh identities and all mass/flux integrals are computed in §2.
2. **Sobolev Hilbert space foundations.** H_0¹ is the closure of compactly supported smooth functions in H¹, hence a Hilbert space with the H¹ inner product and a dense subspace of L². The boundedness of a(f,g) on H¹×H¹ and of the L² pairing follows from Cauchy--Schwarz. The ball eigenfunction's H_0¹ membership is proved by explicit cutoffs in §2. No theorem equating a pointwise rough-boundary condition to H_0¹ membership is used.
3. **Riesz representation on a Hilbert space.** Every bounded conjugate-linear functional of the test variable ψ has a unique representation b(v,ψ) when b is the Hilbert inner product, linear in v. This is applied only to b=a+(·,·) on H_0¹(B) and ψ↦(f,ψ). PROOF.md §3 then derives surjectivity of A+I, selfadjointness, the nonreal resolvent bound, and the eigenvector lower bound. No spectral enumeration or scattering resolvent theorem is needed.
4. **Elementary adjoint facts.** For a densely defined operator T, Ran(T)⊥=Ker(T*); adjoints are closed. These identities, Cauchy--Schwarz, and completeness are the operator facts used in §3. No compactness theorem or Weyl law is needed.
5. **Trace and Green identity on a smooth bounded domain.** The trace map H¹(O)→H^{1/2}(∂O) is bounded. For u∈H²(O), the normal trace belongs to H^{1/2}(∂O), and integration by parts in the form
   \(\int_O\nabla h\cdot\nabla\bar u+\int_Oh\Delta\bar u
     =\int_{\partial O}\gamma h\,\overline{\partial_\nu u}\)
   holds for h∈H¹(O). This is the standard smooth-boundary Green identity extended by Sobolev density and continuous traces; its exact instantiated use and all subsequent substitutions are in §5. H² regularity of u is explicitly assumed there. No unstated elliptic regularity theorem on a cusp or arbitrary open set is invoked.
6. **Bounded linear maps preserve strong derivatives.** This is used for testing the weak equation and for the trace derivative; the difference-quotient calculation is written in §4. Banach-valued polynomial analyticity in T4 follows directly by the exact difference quotient in §6.

These are standard foundational facts, stated here at the level actually used. This preparation made no external service calls to retrieve further material and no fresh model/native/Lean calls. In particular it does not claim independent formalization of these foundations.

## Frozen predecessor binding

The predecessor is unchanged. Its MANIFEST has 22 file rows, and its CHECKSUMS has 23 rows including that MANIFEST; all 23 checksums were independently rechecked when preparing this normalization (actual tool `aca570`, exit 0). This was a byte check, not a mathematical rerun.

| Predecessor file | Bytes | SHA256 |
|---|---:|---|
| RESULT.md | 11240 | `c56c489eabc808172e3f1b3ff1e5bb81fc2bd5bcc7ced39ac1977d68f9e0640a` |
| SOURCE_AUDIT.md | 3365 | `8b5a1bc016b7c064d4236c472709d05bf6837186606fc59007f4c783b553767d` |
| RESUME.md | 1513 | `4f839d2bf86ec37ec2063ac2a1773d5e5b03150ffd28c5cbb69336685a8da363` |
| MANIFEST.json | 3851 | `9218b43fca7ea5697696c8d7c97f6b3265420cc76615e7b57f83da5bd4763faf` |
| CHECKSUMS.sha256 | 2015 | `c32362ce839d2db1b29c63f12ddd39008b9e30367e993d5b0091af54f988e4ea` |
| BALL_LIMIT_CHECK.json | 12972 | `49ea43e5b5d66f475bcb6a67cf9663d05abb1e6e5d1c0e15277fd018925cf795` |

`SOURCE_BINDING.json` additionally binds every predecessor checksum row and the predecessor checksum file itself. None of the original PDF, original downloaded HTML, old prose, or numerical files has been rewritten or copied into this candidate as if newly produced.

The predecessor's 15-point floating arithmetic check was actually executed earlier, but it is not a dependency of this proof and was not rerun for this packet. Equations and limits here are proved analytically for all indicated parameters.

## Literature boundary retained

The earlier source review lawfully obtained and read the complete author preprint [arXiv:2507.04242v1](https://arxiv.org/abs/2507.04242v1), dated 2025-07-06. Its unchanged 693461-byte PDF has SHA256 `0e3dafee59c546c0b7d70dee7edd5b5573034abb6dd44704908275d1c7515403`. The [AIMS DOI record](https://www.aimsciences.org/article/doi/10.3934/ipi.2026004) identifies the later journal article as Inverse Problems and Imaging 24 (2026), 34--52, with an October 2025 revision. The journal final full text was not obtained: the HTML entry returned an access restriction and the public citation PDF endpoint returned zero bytes. This normalization neither rereads nor represents the final journal version as read.

The source-review discussion of the preprint's pure-imaginary-frequency proof step, its plane-wave wording, and its point-source geometry is outside the current theorem. This packet does not prove or reject the paper's whole Theorem 2.6, nor independently audit Labreuche's older paper. T1--T4 stand on their displayed calculations and the standard facts above.

## Scope and execution provenance

All new writes are confined to `.runtime/c015_complex_k_normalized/`. No changes to the frozen source package, public relay files, Git, original Goal, B, PR/Issue, environment, or model configuration are made. The root will decide whether and how to submit a complete fresh verification request; there is no verifier handle or verdict produced by this preparer. Visible model configuration remains inherited Astra/ultra; effective backend identity is UNVERIFIED.
