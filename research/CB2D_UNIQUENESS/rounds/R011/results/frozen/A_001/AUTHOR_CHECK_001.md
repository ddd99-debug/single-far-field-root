# Author checks and limits

This is a same-author check, not an independent reconstruction or a proof-service report.

The whole-wall count was checked against the actual definitions: the removed arcs are the nonexposed intervals of one fixed original wall, not fragments of the other wall. Buried contacts do not alter those arcs. There are \(m+1\) complementary regions, one of which is the connected original material, leaving \(m\) cells.

The strict spectral inequality was checked in the resonant case. A trial function orthogonal to all ambient eigenfunctions strictly below \(k^2\) is forced into the full ambient equality eigenspace. It vanishes on the retained open overlap ball, so UCP kills this equality case. No kernel is removed in advance. Each cell contributes at least three modes because its actual equality eigenspace has dimension at least two and its ground eigenspace is simple.

The X0 use was checked separately: it puts each cell in the other original material and makes opposite-color cells disjoint. These statements can fail when hidden common fluid is present, so the packing theorem is not transferred to general X2.

The phase-energy signs were checked from
\[
\operatorname{div}(JA_\varepsilon)=-\operatorname{curl}A_\varepsilon,
\qquad \nabla\Psi=Jj.
\]
The supplied square field has negative winding and a negative stream minimum, giving the positive value \(2\pi(-1)(-4/3)=8\pi/3\). No assertion about the distributional limit of the regularized curl for arbitrary actual zeros is needed.

The source sign was checked using \(L\Phi=-\delta\), \(Z=p-S\Sigma\), and \(F(d)=-\langle\Sigma,\bar p\rangle\). It remains negative in the optical imaginary pairing. This source has not been discarded, and no opposite-normal source cancellation was assumed on a buried coincident arc.

The area constant was checked with the unitary two-dimensional Fourier normalization: the Bessel cap is \(|T|/(4\pi^2)\), the comparison disk radius satisfies \(R^2=4\pi n/|T|\), and the minimum second moment is \(2\pi n^2/|T|\). The strict inequality comes from using ambient eigenvalues strictly below \(k^2\).

The radial test family was checked only geometrically. The derivative at a crossing is \(R\tan\delta\) up to sign, so the tangent angle is \(\delta\). The positive-part sine integrals are \(2\) and \(\pi/2\), yielding the union area in the derivation. No scattering computation was run.

No scoped result here is independently accepted. The complete-X0 open arrow remains the surviving full original-source realization, as stated in RESULT.md.

Operational corrections: an initial attempt to run the read-ledger helper failed because of PowerShell array-expression grouping; it wrote no ledger. The grouping was corrected, and the successful build reported 20 complete-read entries and 11 reference-manifest matches. A separate tool-script parse error executed no filesystem operation. Neither event was a memory/search denial or mathematical verification.
