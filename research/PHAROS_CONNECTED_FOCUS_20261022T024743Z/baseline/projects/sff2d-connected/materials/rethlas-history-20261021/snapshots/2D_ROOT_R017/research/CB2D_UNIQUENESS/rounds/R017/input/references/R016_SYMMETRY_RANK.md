# A cheap original-plane symmetry rank filter

R016 coordinator author derivation, 2026-10-21 UTC. CHECKPOINT / AUTHOR_RESEARCH, not an independently accepted general branch. This is a symmetry application of the usual incoming-wave independence argument, not a claim of a new general uniqueness method. The original native main independently announced a C3 character obstruction before receiving this note. Its forthcoming exact proof has not been read or reviewed here.

## Statement and unchanged physical input

Suppose two distinct legal smooth materials are strictly nested, cl(D) inside Omega, and have equal COMPLETE original far fields at the fixed k,d and coefficient-one plane p. Let A=Omega minus cl(D), and K_R be its COMPLETE real zero-Dirichlet eigenspace at k^2. Let a finite group G of plane isometries preserve BOTH materials. Every construction below is obtained by composing their SAME actual total field with these isometries. It is not an added physical incidence, an independently solved extra scattering problem, or additional measured data.

Let W_inc be the real span of the functions Re(p composed with g), Im(p composed with g), g in G. Then

    dim_R K_R >= dim_R W_inc.                    (1)

More precisely K_R contains a G-invariant finite-dimensional subspace that maps equivariantly onto W_inc by its actual incoming plane part; hence the corresponding real representation multiplicities also cannot be smaller. A different exterior branch/hidden fluid is not identified by this assertion. The theorem stated here is for the displayed smooth strictly nested annulus.

For rotations of odd order N about a common center,

    dim_R K_R >= 2N.                             (2)

For rotations of even order N the unconditional incoming-rank bound is N, not 2N. Opposite plane directions then share their real cosine/sine span. One must not silently regard these as 2N independent real inputs or delete possible non-scattering finite combinations.

For reflection about the incident axis (through any center), p composed with the reflection equals p up to a fixed unit complex factor, removable by a common phase. Both actual real phases belong to the invariant sector, so its real dimension is at least two. With the axis through the origin this follows directly from exterior uniqueness and p invariance. Translating the axis parallel to d does not change p. A reflection that reverses d has a different representation and is not covered by this invariant-sector conclusion.

## Proof retaining all source and field components

Equal far fields give U_D=U_Omega on the unbounded common exterior by Rellich and continuation. Thus U_D restricted to A is homogeneous and zero on BOTH complete walls. Smooth positive separation gives membership in H1_0(A), with all normal zeros allowed. Since g preserves D and Omega, the composed fields U_D(gx) are defined on the SAME connected exterior G_D and restrict to full kernel fields on A. Their real/imaginary parts are real Helmholtz solutions there.

Consider any real linear relation among these restrictions that vanishes on A. Unique continuation in G_D extends the zero relation to the whole exterior. At infinity it says a real finite sum of the rotated ORIGINAL planes tends to zero, because each scattered component is O(|x|^-1/2). That finite plane sum must be identically zero. To check this without a generic-direction assertion, write it as sum_j c_j exp(i xi_j dot x) with all xi_j distinct. Its normalized squared L2 mean on B_R tends to sum_j |c_j|^2: the diagonal terms are constant and every off-diagonal disk mean tends to zero by direct polar integration, or integration along chords followed by a thin-boundary estimate. A function equal to O(|x|^-1/2) outside a fixed disk has normalized squared mean tending to zero. Hence all c_j vanish.

Consequently a zero relation of the kernel fields always has zero incoming plane part. The incoming-part assignment on their span is well-defined and onto W_inc, proving (1). It commutes with the group action. A real G-invariant inner product, obtained by averaging any positive one over this FINITE group, splits the kernel of this assignment. Thus W_inc embeds as a representation in the full eigenspace. This linear algebra does not assume the physical source space is freely controllable.

For a rotation group of order N, the orbit of nonzero d consists of N distinct directions. If N is odd its orbit and its negative are disjoint. The cosine and sine real parts of these N planes therefore generate 2N distinct complex Fourier atoms with the only conjugacy relation needed for real-valuedness, and are real-linearly independent. This proves (2). For even N opposite directions already lie in the orbit, so the same real incoming span has dimension N. Rotating about a nonzero center only multiplies each plane by a fixed unit phase, which changes the chosen real basis but not its span/rank.

For reflection fixing the incident direction, the SAME actual original field is invariant by exterior uniqueness, so Re U_D and Im U_D lie in the invariant real shell subspace. They are independent: otherwise one constant real linear combination would vanish on the open annulus, hence the connected exterior, leaving a nonzero sinusoid of kd dot x plus a decaying term at infinity. The preceding mean argument rules this out. This is exactly where the coefficient-one original plane supplies nonautomatic information; no assumption about a free boundary density is made.

## Application to current construction choices

An exactly isolated doublet retained on a C3-symmetric nested family cannot contain a same-data pair: (2) requires at least six real modes, whereas the complete kernel has two. The weaker complex rank-three contradiction is already sufficient. This excludes the whole symmetry-preserving family wherever its asserted COMPLETE doublet persists, not merely its first-order tangent or a finite truncation. Additional resonant modes, if encountered, must be counted and may invalidate the doublet premise.

Likewise a reflection-preserving one-even/one-odd doublet is excluded. The parity observation was already present in R015 C003 section 9; its use here is a cheap full-spectrum screen, not a renamed discovery. A mixed real perturbation such as cos(3 theta)+epsilon sin(4 theta) may remove these particular symmetries. Its removal is not positive evidence for a root, and a spectral IFT plus local source decrease remains only a local tool.

The first open arrow is a genuinely asymmetric original-source/geometry closure, or a symmetry-free contradiction for arbitrary complete kernels. The filter does not supply either. General N2/X2/X0/M, full U, exact B and a certified near-root remain unresolved.

Dependencies: original PROBLEM and complete two-dimensional Rellich/source setup; the actual nested Cauchy restriction proved in fully read R015 MAIN003; elementary finite plane independence and finite-group real linear algebra as proved above. No external theorem beyond these standard instantiated facts is imported. No new physical input, deleted resonance, or C3 assumption is added to the original universal target.
