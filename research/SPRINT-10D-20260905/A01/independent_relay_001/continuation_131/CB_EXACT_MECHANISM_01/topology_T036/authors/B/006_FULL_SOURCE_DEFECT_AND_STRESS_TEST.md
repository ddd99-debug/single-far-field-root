# B006 — exact full-source defect and scope stress test

## Complete source identity

For an actual sound-soft material A let W_A equal its total field in its OWN exterior and zero in its own material. This is a mathematical H1_loc extension, not a physical continuation through solid. With q_A the outward-material normal and L=Delta+k²,

    L W_A=q_A delta_GammaA.

Indeed the exterior inner-boundary normal is minus the material normal. Green's formula against a compact smooth test gives the printed positive sign. The mathematical field W_A−p is outgoing outside a ball. With Phi(x,y)=exp(ik|x−y|)/(4pi|x−y|), L Phi=−delta, its global source representation is W_A−p=−Phi*(q_A delta_GammaA). Subtracting the right side leaves an entire homogeneous outgoing field, which is zero: in every spherical harmonic the entire regular radial mode is j_l, the outgoing radial mode is h_l^(1), and their Wronskian is nonzero at every positive radius. All l,m are included. Thus

    F_A(theta)=−integral_GammaA q_A(y) exp(−ik theta.y) dS_y

in the specified FF4 convention. These q_A are the actual original-plane normal traces, not controls.

For a finite piecewise candidate V, orient each regular seam n from minus cell to plus cell. If its complete target physical wall has zero value, the mathematical zero extension obeys

    L W_T = q_T delta_GammaT + R,
    <R,phi> = sum_seams integral ([partial_n V]phi − [V]partial_n phi).

The edge qualifications and vanishing tube flux are exactly those in B004. There is no suppressed line source in that regular setting. If V is source-free, R=0; if only nodal values are matched, R retains the actual normal jumps.

Since the exterior row is U_D, W_T−W_D is compactly supported. For EVERY theta in S² its complete source has zero Fourier restriction at k theta:

    0 = integral_GammaT q_T exp(−ik theta.y)
        − integral_GammaD q_D exp(−ik theta.y)
        + sum_seams integral ([partial_n V]+ik(theta.n)[V]) exp(−ik theta.y).

This is an exact distributional identity, not a finite-angular test. The value-jump term has the displayed PLUS ik sign because partial_n exp(−ik theta.y)=−ik(theta.n)exp(−ik theta.y). Allowing R to repair full output changes the physical problem by adding interface sources; it is not a transplant.

## Reflection and whole-source output

For an affine reflection Sx=Qx+b preserving p, Q^T d=d and exp(ik d.b)=1. A genuine plane parallel to d in fact has d.b=0. The actual reflected normal is q_SD(y)=q_D(Sy), with reflected material normal. Changing variables in the full source integral yields

    F_SD(theta)=exp(−ik theta.b) F_D(Qtheta).

There is no phase when the reflection plane goes through the origin. B005 does not require a guessed symmetry of F: its cut case derives F_SD=F_D from the actual available field and the nondecaying original plane term.

## Stress tests of B005 — limitations, not fabricated counterexamples

1. Disconnected target/donor boundary: the old common-patch proof propagates only a complete shared connected component. It no longer forces equality of entire materials. B005 keeps the full CB connected-boundary hypothesis.
2. Target outside K: at an exposed donor point the target may now contain a full ambient neighborhood; the retained-versus-crossed dichotomy fails. No actual counterpair is asserted. The hypothesis is essential to the present proof.
3. Three or more donors: an inward cut cell may contain several other available fields. Continuation yields U0=sum_j c_j U_j and full F0=sum_j c_j F_j, with sum_j c_j=1 at infinity. It need not identify U0 with an individual donor. No arbitrary matrix example substitutes for actual fields.
4. Variable coefficients: the local open-cell step V=gamma U1 with constant gamma fails. A variable multiplier introduces 2 grad(gamma).grad(U1)+(Delta gamma)U1 unless separately paid. B005 does not cover such a new mechanism.
5. Missing full seam traces: the source R above survives. Matching the exterior formula while retaining R is not a lawful sound-soft obstacle.
6. Hidden proportionality by itself: B005 never propagates it to infinity. The ratio at infinity is obtained at an EXPOSED donor cut, a different location forced by the target envelope and connected-boundary alternative.

No genuine counterexample to B005 was obtained. That absence is not its proof; the proof is B005 sections1–4. The stress tests specify exactly where unsupported extensions would begin.
