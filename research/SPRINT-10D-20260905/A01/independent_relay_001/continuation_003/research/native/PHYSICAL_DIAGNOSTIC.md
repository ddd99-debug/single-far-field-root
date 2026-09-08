# Existing discrepancy mechanism as a hostile test of an operator model

Status: diagnostic author reconstruction, not a newly claimed phase/spectral result and not a separately submitted theorem. Dependencies include the already staged M8_pair_circulation_v1 discrepancy-domain construction and H¹_0 argument. Its scoped correct report is not being treated as final nonauthor certification. RH_MODE=RETHLAS_ONLY.

For two distinct admissible obstacles, choose a nonempty bounded component Ω of G_j\closure(G_∞), where G_∞ is the unbounded common exterior component. Such a component exists on at least one side: a genuine difference of smooth regular open obstacles contains an open set inside one obstacle and outside the other. The known discrepancy argument puts every common-data total field U_j into H¹_0(Ω), solving (Δ+k²)U_j=0 there. The domain is fixed by the pair, independently of incidence. The zero boundary and H¹_0 conclusion follow exactly as in the staged proof, using continuity and amplitude cutoffs when intersections are nonsmooth.

For clarity the same construction works for a distributional incident density T on S²: H[T](x)=T_η(e^{ikx·η}) is an entire Helmholtz solution, and scattering its smooth boundary data is well-defined. Smooth far-field kernels act on T. If (F_1-F_2)T=0, the outgoing scattered difference is zero in G_∞ by Rellich, so the restriction U_j|Ω is a Dirichlet eigenfunction.

The restriction map from common input densities T into this eigenspace is injective. If U_j|Ω=0, unique continuation on connected G_j gives U_j=0 there. Hence the entire incident H[T] is outgoing outside a ball, being the negative of the scattered field. Entire outgoing uniqueness gives H[T]=0. Injectivity of the Fourier transform of compactly supported distributions, applied to the pushforward of T on the sphere |ξ|=k, gives T=0.

The Dirichlet eigenspace on a bounded open Ω is finite-dimensional: the embedding H¹_0(Ω)→L²(Ω) is compact by zero extension to a containing ball and Rellich compactness there. Thus the common distributional input space is finite-dimensional. This is a useful existing-mechanism diagnostic, not the missing uniqueness proof.

It rejects obstacle realization of the rank-one-difference auxiliary pair in selfadjoint_operator/: that pair has an infinite-dimensional L² equality kernel. This motivated the stronger construction with zero L² equality kernel and exactly two distributional kernel dimensions. A two-dimensional distributional kernel with no nonzero L² vector is consistent with the necessary finite-dimensionality test; consistency is not physical realization.

First unproved physical implication: the full interior source-cancellation constraints, beyond these operator and finite-dimensionality properties, exclude the common coefficient-one plane-wave input for every distinct admissible pair. The original target retains precisely that unresolved issue.
