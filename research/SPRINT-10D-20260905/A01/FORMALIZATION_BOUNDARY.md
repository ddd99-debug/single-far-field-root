# Formalization boundary

Status: DEFERRED_WITH_EXPLICIT_INTERFACES.

No Lean artifact, kernel-checked theorem, or full PDE formalization is claimed.
Native informal verification and kernel formalization are distinct gates.
The current full scoped proof passed the former in candidate_002 with zero
critical errors and gaps. This is not a kernel proof. The still-open
physical compatibility problem has priority over formalizing routine algebra.

The possible small algebraic kernel is the Gram/projection identity
A=T^(1/2)(I−P)T^(1/2), its positivity, and invertibility of Q(A) for
Q(s)=(exp(is)−1)/s with Q(0)=i on a positive contraction's spectrum.
Even a completed formal proof of this kernel would have the following
explicit analytic interfaces:

1. Sphere harmonics, convergence in every smooth-test seminorm, heat
   smoothing and injectivity on complex distributions.
2. Point evaluation and the heat-kernel Gram identity; finite point masses
   as distributions outside L².
3. Compact selfadjoint functional calculus, joint analytic-kernel extension,
   and distributional validity of the exponential-kernel series.

For the physical L1–L6 and IC results, additional interfaces are required:

1. The physical smooth exterior Dirichlet problem with exact coefficient-one
   incidence, outgoing asymptotics and exterior existence/uniqueness.
2. Distributional Helmholtz analyticity and unique continuation, including
   zero extension across a smooth patch with zero Cauchy data.
3. H¹₀ on arbitrary bounded open sets, the Sobolev chain rule, spectral
   compactness and first-eigenvalue simplicity on connected open sets.
4. The pointwise boundary proof for the actual mismatch chambers; it must
   not be replaced by the false H¹₀-to-every-boundary-point implication.
5. The global phase-lift criterion, the compact amplitude-cutoff test and
   the weighted-energy limiting argument.
6. Spherical Bessel Wronskians and exact all-degree incoming coefficients.

The original theorem has a further mathematical obligation, B1, which is
not an analytic library interface that may silently be assumed:

    For a genuine equal-data pair of admissible sound-soft obstacles with
    the specified plane wave, a nonempty mismatch chamber satisfying its
    exact geometric boundary and physical exterior continuation cannot exist.

B1 remains CONJECTURAL. Alternatively, an exact admissible pair realizing
the incoming vector and equal complex far fields would establish original B.
No such construction exists in this packet. None of the auxiliary angular
operators realizes an obstacle scattering map. A formal kernel pass, if
obtained later, could not close this physical gap or imply full PDE/Lean
completion of original A/B.
