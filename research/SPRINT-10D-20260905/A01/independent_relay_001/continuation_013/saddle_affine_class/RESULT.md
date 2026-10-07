# Scoped saddle result, ready for complete fresh checking

The quotient restriction has a complete, nonzero one-dimensional kernel. In physical orthonormal coordinates X=(y1+y2)/sqrt(2), Y=(y1-y2)/sqrt(2), every entire Helmholtz wave with W_YY=0 and zero trace on an open patch of z=2XY is

    W=c(z-2XY) sum_{n>=0} (-k^2(X^2+z^2)/4)^n/[n!(n+1)!].

Its angular spectrum is explicitly a first-order intrinsic distribution on the complete great circle omega_Y=0, including both axial poles. For c!=0 it is not a finite measure. The intrinsic multiplication equation omega_Y^2 g=0 is equivalent to W_YY=0; it is stronger than mere great-circle support. Consequently the exact trace kernel within this otherwise arbitrary D' class is classified, and its intersection with every strict positive z cap is zero.

The derivation confirms the initially uncertain sign: p A_z-2z A_p=0. It reduces to rotation invariance and one convergent ODE, without extending the definite-graph elliptic argument to the saddle. The explicit complex-axis lower bound |W(0,0,it)|>=|c|t conflicts with strict-cap exponential decay for every finite distributional order.

All real regular and singular zeros are classified. An additional general line-section argument proves that no nonzero entire function with W_YY=0 can vanish on the entire boundary of any nonempty bounded open set, even without smoothness or connectedness. Thus none of the constructed saddle/cylinder zero pieces forms a complete bounded wall.

The exact standard-library computation ran once and exited 0 on 2026-09-09 at 11:35:29 UTC. It checked 45 finite truncations against their explicit nonzero Helmholtz residuals, 270 polynomial identities, 8775 angular Taylor coefficients, 273 disk moment coefficients and five tests of the next coupled-system coefficient formula. Its 1895-byte stdout is byte-identical to CHECKS.json; stderr is empty. The infinite-order theorem is proved analytically in PROOF.md, not inferred from these finite checks.

Status: complete scoped author candidate for root-owned full fresh M82 verification. No native verifier, helper, extra agent, public export, Git, Device B or Goal operation was invoked. There were no actual failed executions or mathematical proof attempts in this small derivation; limitations and the initially uncertain sign are recorded without fabricating a failure.

Unresolved: arbitrary strict-cap saddle-trace distributions without omega_Y^2 g=0; arbitrary normal order for distributions supported on that great circle; general LG; the original coefficient-one fixed-plane physical inverse problem. The full-saddle example fails strict-cap support and is not a physical obstacle counterexample. A concrete next bounded problem is the affine-in-Y quotient system for omega_Y^3 g=0, given explicitly in PROOF.md Section 9, with no claimed solution.
