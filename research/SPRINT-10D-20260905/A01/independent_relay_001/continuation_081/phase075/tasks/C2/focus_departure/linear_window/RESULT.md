# Fixed repaired-direction linear window

Terminal verdict: **CHECKPOINT**. The original problem remains unresolved.

For the SAME repaired b segment from exact beta3, the one assigned parameter \(t=3/10\) passed:
\[
L_+(3/10)\le\frac{4638564679723}{1717986918400}<3<\pi.
\]
No parameter tuning occurred. Independent Fraction replay passed all8,004 endpoint signs.

Because \(b_+\ge0\) and \(b_-\le0\) pointwise, the actual plus solids grow and the minus solids shrink. Since all remain origin-radial, the directed origin-radial difference and its supremum are nondecreasing. Therefore the whole interval \(0\le t\le3/10\) has complete positive-defect eigenspace zero and cannot contain an exact same-data endpoint.

Separately, the exact A1 integer records verify \(\|A b\|>207/25\) and \(J'(0)>-19\). For the fixed beta3 first-order model,
\[
\|\Delta_0+tAb\|^2-J_0>
t[-19+(207/25)^2t]>0
\quad(t\ge3/10),
\]
because the bracket at3/10 is exactly9797/6250.

Thus every strictly contracting step predicted by this fixed first-order b model lies inside the screened initial interval. This excludes a first-order-contracting step on this ray that exits that interval. It **does not exclude nonlinear contraction beyond it, relinearized controls, or all b-path endpoints**.

PROOF.md gives the exact geometry, independent monotonicity argument, complete spectral implication and carefully scoped response combination. WIDTH_CERTIFICATE.json, REPLAY.json and raw logs preserve the computation; LINEAR_INPUT_DEPENDENCY.json freezes the exact A1 records and their source hash. C2 performed no response solve or independent PDE audit, and called no verifier. Frozen parent proofs and checksums are unchanged.

First open arrow: certified nonlinear remainder control beyond \(t=3/10\) sufficient to decide actual contraction.

