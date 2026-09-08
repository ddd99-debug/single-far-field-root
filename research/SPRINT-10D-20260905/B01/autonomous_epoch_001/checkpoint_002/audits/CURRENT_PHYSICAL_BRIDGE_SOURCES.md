# Current physical bridge sources — bounded primary-source audit

Date: 2026-09-08. Scope: the zero set of the normal derivative of the physical total field for one incident plane wave, sound-soft scattering in three dimensions. This is a literature audit, not a proof, a native verifier verdict, or a claim that no suitable theorem exists.

The existing SOURCE_CARDS.md was checked first at:
/home/mathlab/rh-native-b/tasks/fixed-incidence-20260907T220853Z/generation/results/fixed-incidence-20260907T220853Z/autonomous_epoch_001/sources/SOURCE_CARDS.md

Outcome: no directly applicable theorem guaranteeing everywhere nonvanishing or excluding closed boundary critical curves was established by this bounded search. Three primary items were retained.

## 1. Serranho (2007): directly physical, but nonvanishing is an assumption

Pedro Serranho, A hybrid method for inverse scattering for sound-soft obstacles in R3, Inverse Problems and Imaging 1(4), 691–712.
Publisher/DOI: https://www.aimsciences.org/article/doi/10.3934/ipi.2007.1.691
Author manuscript: https://repositorioaberto.uab.pt/bitstream/10400.2/1935/4/paper3D.pdf
Repository record: https://repositorioaberto.uab.pt/entities/publication/48f1e644-25cd-4714-848b-2817fefd6452

Exact anchors below use the 21-page author manuscript, not final journal pagination. Section 4, p.7 assumes star-shaped geometry and continuation to nearby comparison surfaces. On p.8, (4.6) assumes the total field's radial derivative is nonzero on each nearby surface gamma in a closed neighborhood U; (4.7) supplies a uniform bound at least 4 epsilon. Remark 5 gives a spherical-wave series for a sound-soft sphere, incidence d=(0,0,-1), and reports plots for several ka. It discusses low-frequency/near-sphere plausibility, not a certified frequency interval. Page 13 explicitly acknowledges that (4.6) still needs a rigorous proof.

Scope gap: neither a theorem for all smooth obstacles nor an all-frequency sphere nonvanishing certificate; it does not exclude closed critical curves. The stated incidence direction is a coordinate choice for the sphere, not a special nonvanishing theorem. Full PDF refetch intermittently timed out; the repository's indexed primary passages for pp.7, 8, and 13 were read directly. No secondary source was substituted.

## 2. Kenig–Zhao (2021 preprint / 2022 publication): codimension-two size and rectifiability

Carlos Kenig and Zihui Zhao, Boundary unique continuation on C1-Dini domains and the size of the singular set.
Primary manuscript: https://arxiv.org/pdf/2102.07281
Record: https://arxiv.org/abs/2102.07281
Journal DOI: https://doi.org/10.1007/s00205-022-01771-7

Theorem 1.1, p.2, and Definition 2.4, p.6: a nontrivial real harmonic function on a connected C1-Dini domain, zero on the boundary patch; local graphical geometry in B_(5R); controlled Dini modulus (theta(8R)<1/72 and integral_0^(16R) theta(s)/s ds <=1); modified frequency N_0(4R)<=Lambda. The theorem bounds the (d-2)-dimensional upper Minkowski content of the singular set locally and proves (d-2)-rectifiability. Constants depend on the stated geometry and frequency data. It does not give a bound uniform over arbitrary obstacles, frequencies, and directions. Page 3 explicitly discusses harmonic lifting of Dirichlet eigenfunctions.

Applicability inference: a real Helmholtz component w can be lifted to exp(k t)w in four dimensions. A closed critical curve in the original three-dimensional boundary becomes a two-dimensional curve-times-interval set; that is compatible with the theorem's four-dimensional codimension-two conclusion. Smooth geometry satisfies the local Dini regularity, but the frequency and scale hypotheses must still be respected. No radiation or single-plane-wave structure appears in the theorem.

## 3. Tolsa (2020 preprint / 2023 volume): positive surface-measure exclusion

Xavier Tolsa, Unique continuation at the boundary for harmonic functions in C1 domains and Lipschitz domains with small constant, Communications on Pure and Applied Mathematics 76(2), 305–336.
Primary manuscript: https://arxiv.org/pdf/2004.10721
Record: https://arxiv.org/abs/2004.10721
Journal DOI: https://doi.org/10.1002/cpa.22025

Theorem 1.1, preprint p.2: Omega is Lipschitz; Sigma=B intersect boundary(Omega) is a graph with slope at most a sufficiently small dimension-dependent constant; u is harmonic in Omega and continuous on its closure, with u=0 on Sigma. If the normal derivative vanishes on a subset of Sigma with positive surface measure, then u is identically zero. C1 boundaries fall within the local small-slope consequence. This is a real harmonic theorem, with no sphere, frequency, incident direction, or radiation hypothesis.

Applicability inference: the same four-dimensional harmonic lift rules out a positive-area boundary zero set for a nontrivial real Helmholtz component. A closed curve on a three-dimensional obstacle boundary has zero surface area, so this result does not rule it out. Common zeros of both real and imaginary normal derivatives require an additional implication that is absent here.

## Exact remaining gap

For U=u_inc+u_sc with U=0 on the physical boundary, the target is a restriction on the common zero set of the real and imaginary parts of partial_nu U. Local unique continuation, finite order, and codimension-two bounds do not supply exclusion of closed one-dimensional common zero components. The three sources do not connect the global single-plane-wave/radiation constraints to such an exclusion. They also do not provide a certified sphere result covering all positive ka. This is an unfilled implication in the reviewed literature, not evidence that the sought theorem is false.

No native author files or candidates were changed; no model, service, or device-A operation was started. This note is controller-side only.