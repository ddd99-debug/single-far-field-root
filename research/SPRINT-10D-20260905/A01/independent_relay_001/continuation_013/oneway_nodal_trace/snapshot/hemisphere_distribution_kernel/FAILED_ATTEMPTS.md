# Attempt and failure ledger

## Main strict-hemisphere question

Status: unresolved at arbitrary Dirichlet multiplicity. Neither the results below nor unsuccessful retrieval are a theorem resolving it.

### F1. One-dimensional eigenspace / fixed real phase

The proof is valid and is reproduced in PROOF.md section 6. It is a reusable necessary condition, not a new general result. At multiplicity greater than one, real and imaginary parts can be distinct eigenfunctions. The inference from common zero boundary to global constant phase was not proved and must not be assumed.

### F2. Positive directional spectrum gives positive restricted momentum

The premise is false for unrestricted bounded spatial sets. The exact two-atom field in PROOF.md section 7 has spectrum with omega_3>=1/2 and strictly negative current on a ball. A translation gives a positive-measure version. The ball does not have whole zero boundary for that field. Accordingly this refutes a proposed intermediate positivity step, not the assigned hemisphere hypothesis itself.

For an actual Dirichlet eigenspace the compressed momentum is zero by the commutator/Green calculation. Spatial restriction replaces the full-space Fourier inner product by the kernel integral_Omega exp(i k(omega-eta) dot x) dx. This Gram kernel is not diagonal and does not commute with multiplication by omega dot v. No positivity after that change of inner product has been obtained.

### F3. Directional imaginary translation

Strict-hemisphere support gives exponential decay of W_g(x+i t v) as t -> +infinity, up to polynomial factors depending on distributional order. But a zero boundary in real space is not a zero boundary for the imaginary-translated field. Green identities on the original domain therefore do not acquire usable translated Dirichlet data. No contradiction was derived.

### F4. Common entire factor or Laurent-polynomial route

The author considered whether W and conjugate(W) sharing a compact real zero hypersurface forces a common real entire factor whose Fourier support has sufficient span. The parent independently suggested a common-lattice finite-frequency specialization: W becomes a Laurent polynomial, then test common self-reciprocal factors, frequency cancellation and Newton polytopes under the spherical-frequency condition.

Neither the requisite global factorization statement nor the spectral support control of the factor was proved here. Passing from arbitrary real frequencies/distributions to a common lattice would be another unproved restriction. Consequently there is no finite-atomic impossibility claim from this route. The hypothesis that a compact zero component forces a suitable full-dimensional Fourier factor is not recorded as a fact.

### F5. Equatorial support implies translation invariance

This is true for measures but false for general distributions. A distribution supported on a hypersurface can contain derivatives normal to that hypersurface. Differentiating exp(i k x dot omega(s,phi)) at s=0 produces z dependence. PROOF.md sections 1-5 give an exact whole-boundary counterexample, strengthened to an actual obstacle-pair difference kernel with no nonzero measures. This is the main substantive condition test of this lane.

### F6. Approximating a real radial wave from a strict hemisphere

Approximation in C^1 by complex waves would not preserve a codimension-one real zero surface: two real equations are required. The closed-hemisphere construction avoids this by exact antipodal reality. Moving its angular support to a positive latitude destroys that reality; merely modulating the field exp(i beta z) also introduces 2i beta partial_z W in the Helmholtz equation. These changes do not give a strict-hemisphere example.

### F7. Entire wave substituted for the physical exterior total field

Not permissible. PROOF.md section 8 shows directly that an entire extension of a coefficient-one physical total field agreeing on its exterior would imply zero scattering and then a nonvanishing plane wave on a sound-soft boundary. The difference-region eigenfunction cannot simply be assigned the incident spectrum delta_d.

## Precise first unresolved implication

For a nonempty bounded smooth Omega with arbitrary multiplicity,

    W_g|partial Omega=0 and supp(g) subset {omega dot v>=a>0}
    => g=0.

The exact counterexamples in this packet violate or omit a hypothesis of this arrow and are labelled accordingly. Even resolving this arrow would leave the separate physical extension obstacle described above.
