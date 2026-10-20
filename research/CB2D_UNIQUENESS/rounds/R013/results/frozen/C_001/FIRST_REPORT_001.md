# R013 C_001 — first report to coordinator

**CHECKPOINT. First-stage diagnostics completed; R013 remains open.**

The full mathematical record is [THEOREM_INSTANTIATION_AND_CHALLENGE_001.md](THEOREM_INSTANTIATION_AND_CHALLENGE_001.md). I have not read A/B first drafts, prescribed a repair to them, or performed a final full-branch audit.

## Bearing external theorem instantiated

The supplied Hovsepyan–Vogelius preprint bytes match both requested hashes. I read all of §2, §3.1, and the full proofs in §§5–6, plus the §3.5 corner statement/setup. Journal-version identity is not asserted.

Theorem 3.1's actual leading coefficient is
\[
k^2(q-1)\sqrt{-2\pi/g''(t_0)}\,u^{\rm in}(x(t_0))x'_2(t_0).
\]
The factor \(q-1\) comes from the PDE in Lemma 5.1, not merely a stated hypothesis. For the same operator, I additionally computed \(f=g'R\) and the exact cancellation of Theorem 3.4's second coefficient. The whole closed-boundary integral is already zero by Green's identity. In particular \(p\bar p=1\) gives positive area while the corresponding boundary integral is zero.

The actual obstacle interface is
\[
V=W_1-W_2,\qquad
LV=\mu=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.
\]
Under same data \(V\) is compactly supported, including any hidden-fluid difference. Thus
\[
\langle\mu,\phi_1\rangle=0,\quad L\phi_1=0;
\qquad
\langle\mu,\phi_q\rangle=k^2(1-q)\int V\phi_q,
\quad(\Delta+k^2q)\phi_q=0.
\]
The off-shell wall term remains. It is not a zero volume moment. No finite intersection/cell geometry, analytic wall, nonvanishing normal trace, or deleted resonance kernel is assumed.

## Abstract inference tested constructively

On the angular circle let \(H\) have Fourier multipliers \(e^{-n^2}\), and let
\[
w(\theta)=\sin(\theta-\alpha),\qquad B=M_wHM_w.
\]
Its jointly entire kernel is \(w(\theta)h(\theta-\omega)w(\omega)\). It is positive, self-adjoint, compact and injective on \(L^2\), yet
\[
\ker_{\mathcal D'}B
=\operatorname{span}\{\delta_\alpha,\delta_{\alpha+\pi}\}.
\]
The proof explicitly determines every distribution in the kernel. The kernel also has transpose symmetry and the angular antipodal reciprocity pattern.

Moreover \(S_1=e^{iB}\), \(S_2=e^{2iB}\) are unitary; \(A=S_1-S_2\) has an analytic smoothing kernel and the same distribution nullspace. Its \(L^2\) nullspace is zero. A simpler nonsymmetric example in the full report has distribution kernel exactly \(\operatorname{span}\{\delta_\alpha\}\).

These are abstract operator counterexamples, not actual scattering counterexamples. They show that the listed operator properties cannot supply the missing angular regularity. An additional property proved from the actual two-obstacle boundary/source problem is required; neither spatial analyticity of \(H_g\) nor finite-dimensionality alone gives it.

## Stage boundary and next cross-check

New actual configurations excluded: **0**. Full CB2D/N2/X2/X0/M remain unproved; old scoped conclusions remain unchanged. No whole verifier or nonauthor final audit was invoked.

Exactly one first open arrow: **the complete actual two-obstacle constraints for distinct original materials imply an additional constraint excluding the atomic original input \(\delta_d\) from their common-data kernel.**

Keep the exact source calculations and any new independently derived obstacle property. Drop only the explicitly refuted shortcuts. Whether a frozen author's mechanism provides such new information is not assessed until the coordinator supplies that draft. Stage completion is not a round-level stop or route decision.
