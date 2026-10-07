# Substantive continuation 003 attempts

RH_MODE = RETHLAS_ONLY. All arguments below retain the prescribed k,d and coefficient-one plane wave. Earlier results and staged source-audit files are context, not automatic mathematical premises. The full original alternative remains unresolved. This file records attempts and their failure points; it is not an accepted global proof.

## Attempt 1: recover the physical energy sign from the actual layer operator

The prior finite-Morse-index route needed a nonpositive form on differences of physical zero extensions. The earlier abstract Hermitian countertest had a volume Helmholtz residual, leaving open the possibility that the exact PDE/radiation structure itself enforces the sign. I therefore replaced that toy with actual outgoing Helmholtz layers on two fixed smooth concentric spheres, with no volume sources.

Let a=3π/(4k), b=2a. Continuous compact fields solving Helmholtz in B_a and the annulus are exact layers with derivative-jump densities. Their real layer form is q(v). An explicit radial field has q=-8πka², while all angular degrees ℓ≥5 yield an infinite-dimensional positive subspace. The same radiation identity Im Q=k||F||² holds, and every full two-sphere field is nonradiating. Splitting each source between the spheres gives nonzero identical scattered far fields for the two complete ball exteriors. An explicit complex scaling enforces the scalar optical theorem with the original plane wave.

This defeats the proposed implication from exact radiation plus boundary-supported Helmholtz sources to nonpositive real energy. It does not defeat a sign restricted to physical zero extensions. Direct reconstruction shows that the physical density is -∂_νU and must cancel p throughout its obstacle interior. The source equation on the boundary alone admits an interior eigenfunction gauge at resonance. The complete significant result and its fresh verification inputs are in layer_sign_v1/.

First failed implication: Im Q=k||F||² and zero far field imply Re Q≤0. The displayed exact high angular modes have Re Q>0.

## Attempt 1b: repair the two-sphere construction by arbitrary mode superposition

Here is the actual further physical test, rather than an assumption that a scalar failure persists. Use the fields v_0 and v_ℓ of layer_sign_v1, whose inner traces are 1 and Y_ℓ, respectively. Let v be any finite combination, or any combination converging in H¹(B_b), and split its layer sources as w_1-w_2=v. To make both total fields physical for the balls would require

p+w_1=0 in B_a, and p+w_2=0 in B_b.

Subtracting on B_a forces v=0 there and hence its trace on ∂B_a is zero. The trace theorem and orthogonality of the constant and the distinct Y_ℓ imply that every coefficient in this family is zero. For an H¹-convergent series, apply the continuous trace map and take each spherical-harmonic coefficient; the same conclusion holds. The split sources and both scattered fields are then zero, and p cannot be canceled. Thus no finite or H¹-convergent modal recombination of this constructed family repairs the physical pair. This is a complete failure test for this family, not an exclusion of arbitrary source densities or obstacles. It is saved as an author derivation, not included in the already frozen native verification request.

First failed implication: nonradiating compact difference with adjustable infinitely many angular modes can be chosen to satisfy the two whole-interior cancellations within this family. Their independent inner traces force the zero combination.

## Attempt 2: bootstrap one measured column by self-adjoint scattering

The independent helper used the full reciprocal-unitary scattering identities, not merely their scalar optical theorem. Writing α=k/(2π), a=Fδ_d, Jf(θ)=overline(f(-θ)), the exactly known additional incidence is δ_-d-iαJa. Its physical total field is overline(U_d). The valid inversion/reciprocity operation is the involution JS, so its specified direct-input closure is exactly the two-dimensional distributional span of those incidences and contains no nonzero L² density. It does not isolate the opposite plane wave or the smooth Herglotz density Ja.

An explicit symmetric unitary matrix construction, embedded into an analytic spherical-harmonic tail, gives auxiliary reciprocal, normal, injective, dense-range compact operators with the same nonzero d-column and different opposite columns. All ten exact matrix checks passed. Full candidate and actual search/source audit are in selfadjoint_operator/.

First failed implication: applying S again to a known output is justified by unitary inversion. Inversion gives S* of that output; it does not give its S image. The known operation returns to the original input.

## Attempt 2b: test the operator model against the physical spectral obstruction

The first operator model has a rank-one difference and an infinite-dimensional common-input space. The already known bounded-discrepancy eigenfunction method provides a diagnostic that this cannot represent a distinct physical obstacle pair. The diagnostic is reconstructed in PHYSICAL_DIAGNOSTIC.md, expressly as reuse of an existing spectral mechanism rather than a new phase/spectral result.

Instead of stopping at the insufficient model, I proposed a stronger Cayley construction. Let A_1 be a strictly negative injective analytic compact operator diagonal in spherical harmonics. Let f=(I-iA_1)^(-1)δ_d. The J-real smooth polynomial subspace annihilating f is dense in real L² despite imposing two real distributional conditions. An orthonormal polynomial basis of this subspace, with sufficiently fast positive weights and an overall minus sign, defines a negative injective analytic compact B with distributional kernel span{f,Jf}. Put A_2=A_1+B and S_j=(I+iA_j)(I-iA_j)^(-1).

The resolvent identity then makes F_2-F_1 injective on L² while annihilating δ_d, with a precisely two-dimensional distributional kernel. Both real far-field forms are strictly negative and both optical operator identities hold. The opposite columns differ. This construction is being independently developed in selfadjoint_operator_strong_v1/. Its current evidence status must be read from its actual verification report; this attempt record does not predeclare a pass.

The remaining issue is actual sound-soft realization. Analyticity, reciprocity, unitarity, a negative real operator form, and a finite-dimensional common distributional input space do not themselves encode whole-interior cancellation on two smooth physical obstacles. No abstract operator here is assigned an obstacle without solving that constraint.

## Attempt 3: obtain regularity of the physical common-input kernel

A possible way past the abstract model would be to prove that any distribution in the common-input kernel of two distinct physical obstacles must be an L² density. This would exclude δ_d, but it is stronger than the original claim. I tested the stronger implication directly on actual obstacles.

The complete countertest in physical_atomic_v1/ chooses a finite cosine sum with rational unit directions and positive rational weights. It approximates sin(r)/r in C¹ on the ball of radius four with explicit error less than 1/100. On the shell 5π/6≤r≤7π/6, exact signs and a radial derivative bound below -27/242+1/100 produce a real-analytic radial zero surface. Rational directions give an exact spatial period, so a sufficiently distant translate of the enclosed obstacle has the same entire incident field and exactly zero physical scattered field. The incident density is a finite positive atomic measure, hence is not in L².

This tests the full boundary condition on genuine smooth obstacles rather than assigning a physical interpretation to an abstract kernel. It still uses a finite standing-wave sum, explicitly different from the original prescribed plane wave. Its complete native request and actual report are preserved in that directory. General input-kernel regularization is therefore not an acceptable replacement for the original single-input problem; the exact evidence status is the native report, not this attempt narrative.

## Attempt 4: enforce the full complex self-energy condition in the source sign test

The first sphere construction matched radiation and the scalar optical theorem but did not enforce the additional physical identity Q=-4π overline(F(d)) for both individual sources. I treated that omission as a concrete limitation and repaired it instead of claiming the weaker example had disposed of the physical sign route.

The exact repair uses a=1/(2k), b=1/k and the radial compact mode v with positive energy 2πcot(1/2)/k. Split it into outgoing inner/outer layers A,B with the same monopole far field cos(1/2)/k. Put a second copy at c=(4π/k)e, e perpendicular to d, and choose w_1=A_0+B_c and w_2=B_0+A_c on the two swapped inner/outer ball unions. The isometry x↦c-x exchanges the full source densities, so Q_1=Q_2 as complex numbers. The common far field has F(d)=2cos(1/2)/k and norm squared 8πcos²(1/2)/k². Scaling by λ=-4π overline(F(d))/Q enforces both full complex physical scalar identities exactly. The compact difference energy is |λ|²4πcot(1/2)/k>0.

The attempted physical realization then fails at a precise point: both complete boundary conditions would force interior cancellation on every small ball by the Dirichlet Poincaré inequality. The two totals would be zero at the origin, although their difference there is λ/(2sin(1/2))≠0. Thus at least one full boundary condition fails. The stronger source-form countertest is complete in layer_sign_strong_v1/, with a separate independent reconstruction and a fresh native request. Its actual report determines verification status.
