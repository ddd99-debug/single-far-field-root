# C002 — full-source interpolation diagnostic for A's continuous axial ansatz

AUTHOR_RESEARCH. Independent derivation after FULL exposure to A001, B001 and lead001. This is an analytic test of the current construction variables, not a physical obstacle pair, not arbitrary actual q_B, and not a D1 exclusion. All directions and the full outgoing source remain. No floating computation, optimization or source discretization is used.

## Statement and scope

Normalize k=1,d=e3 exactly as the shared task. Fix L>0 and finitely many distinct real axis nodes c_j outside [-L,L]. At each node prescribe ANY finite jet of the total axis field U(0,z). Fix also any η with Im η>0. Then there exists a genuinely complex h in C_c^∞(-L,L) such that

    U(ρ,z)=exp(iz)+∫[-L,L] h(t) exp(i sqrt(ρ²+(z-t)²))
                                  /sqrt(ρ²+(z-t)²) dt

has exactly the prescribed jets at every c_j, and its COMPLETE outgoing far field

    f(μ)=∫[-L,L] h(t)exp(-it μ)dt,  -1<=μ<=1,

satisfies BOTH f(1)=η and

    ∫S² |f(θ3)|² dθ = 4π Im f(1).                    (2.1)

Thus all finite regular-pole/curvature tests of the current line-source construction can coexist with the exact full optical identity. The strict positive radiation matrix in B001 is automatic for this nonzero analytic f as well. These facts are necessary screens only; h is not declared to be a physical response. No whole wall, no exact cap neighborhood, no shell eigenfunction, and no topology endpoint is claimed.

The nonautomatic ingredient is dense joint interpolation of a COMPLETE angular L² function and exterior-axis jets, including an endpoint angular value that is not continuous in the angular L² norm. The proof retains that endpoint separately.

## 1. Axis formulas and invertible jet conversion

For real z>L define

    F_+(z)=∫ h(t)e^(-it)/(z-t)dt,  U(0,z)=e^(iz)[1+F_+(z)].

For real z<-L define

    F_-(z)=∫ h(t)e^(it)/(z-t)dt,  U(0,z)=e^(iz)-e^(-iz)F_-(z).

These formulas use the POSITIVE real distance |z-t| on each side; the south sign is essential. Prescribing derivatives of U up to order n at a node is an invertible triangular prescription of F_σ and its derivatives there. Its diagonal factors are nonzero exponentials. Consequently the desired jet constraints are arbitrary complex values of finitely many linear functionals

    L_(j,n)h = ∫ h(t)e^(-i σ_j t)/(c_j-t)^(n+1) dt,
    σ_j=+1 for c_j>L, σ_j=-1 for c_j<-L.

Factor (-1)^n n! converts them to the derivatives. Each is bounded on L²(-L,L) since the nodes lie strictly outside the closed segment. Their kernels have distinct poles; all derivative orders at one node have the same nonvanishing exponential factor.

## 2. Complete joint density, with no angular cutoff

Let T:L²(-L,L) -> L²(-1,1) be (Th)(μ)=∫h(t)e^(-itμ)dt and E h=(Th)(1). Let L collect the finitely many axis functionals. The map

    h -> (Th, Eh, Lh)                               (2.2)

has dense range in L²(-1,1) × C × C^N, even when h is restricted to C_c^∞(-L,L).

Proof. A continuous complex linear functional annihilating the range is represented, with conjugations absorbed into coefficients, by g∈L²(-1,1), a∈C and coefficients b_(j,n). Testing every smooth compactly supported h gives on (-L,L)

    ∫[-1,1] g(μ)e^(-itμ)dμ + a e^(-it)
       + Σ b_(j,n)e^(-iσ_j t)/(c_j-t)^(n+1) = 0.     (2.3)

The first two terms are entire functions of the complex variable t, by uniform power-series convergence on each compact set. The last sum is meromorphic with poles only at the distinct c_j. The analytic identity theorem extends (2.3) to the connected punctured plane. The highest Laurent coefficient at each c_j forces its highest-order b to vanish; descending the orders eliminates every b. No cancellation between different poles is possible. It remains

    ∫g(μ)e^(-itμ)dμ + a e^(-it)=0 for every complex t.

Differentiation at t=0 makes every polynomial moment of the finite complex measure g(μ)dμ+aδ_1 vanish. Polynomials are uniformly dense in continuous functions on [-1,1], so the measure is zero. The point mass is singular to Lebesgue measure; hence a=0 and g=0. The Hilbert-space orthogonal-complement characterization of dense range proves the claim. Density of C_c^∞ in the source L² space supplies the same result for smooth sources. The argument uses no theorem about scattering kernels.

In particular the finite map (E,L) is onto. Choose fixed smooth sources ψ_j whose finite images are a basis. For any prescribed finite target y and any prescribed angular f0∈L²(-1,1), (2.2) gives smooth sources h_n with Th_n->f0 and (E,L)h_n->y. Correct their finite defects using those fixed ψ_j. The correction tends to zero in source L², hence also in angular L². Therefore

    {Th : h∈C_c^∞, (E,L)h=y}

is dense in the WHOLE angular L² space. This is an exact finite-affine-fiber statement, not approximate finite constraints.

## 3. Exact optical identity within the fixed jet fiber

Set E h=η with Im η>0 and the desired Lh values. By Section 2 choose a smooth h0 in that exact fiber with

    ||Th0||²_L²(-1,1) < 2 Im η.

The kernel of the finite map (E,L) on C_c^∞ is infinite-dimensional, so choose nonzero v in it. T is injective: Th=0 on (-1,1) implies its entire Fourier transform is identically zero; all source polynomial moments vanish, hence h=0. Thus Tv≠0.

For REAL λ, hλ=h0+λv stays in the exact jet/endpoint fiber, and

    ||Thλ||² = ||Th0||² + 2λ Re〈Th0,Tv〉 + λ²||Tv||²

is continuous and tends to infinity. The intermediate value theorem gives finite λ with ||Thλ||²=2 Im η. Axial symmetry supplies dθ=2πdμ in the full spherical integral, giving exactly (2.1). The construction uses the continuous density, never freely selected actual shell coefficients or angular truncation.

Since η≠0, f is a nonzero entire function of μ. The full outgoing radiation matrix

    ∫S² (θ-d)(θ-d)^T |f(θ3)|² dθ

is strictly positive definite: f is nonzero on a sphere patch and a nonzero linear form in θ-d cannot vanish on that patch. This satisfies the FAR-FIELD side of B001's condition. Without actual zero walls it does not justify substituting any invented q into B001's boundary formula.

## 4. Application to all four pole tests, not to complete walls

Choose arbitrary distinct pole locations c_B^-<c_A^-<-L<L<c_A^+<c_B^+. At each pole choose a local REAL spherical-cap germ with arbitrary fixed positive radius, with its own center and phase; no north/south reflection is imposed. A local exact Helmholtz field vanishing on that sphere is

    V_j(x)=γ_j R_j sin(r_j-R_j)/r_j,

where r_j is distance from that local center, R_j>0, γ_j≠0. The germ is considered only near its pole, where r_j>0, not at its center. Its axis zero is regular. For any fixed N prescribe U's axis derivatives through order 2N+1 to equal those of V_j at each of the four nodes. Section 3 realizes all these prescriptions plus the exact optical identity with one h.

To see what this buys, an analytic axisymmetric Helmholtz field has the convergent near-axis expansion

    U(ρ,z)=Σ[n>=0] (-1)^n ρ^(2n)/(4^n(n!)²)
                         (∂z²+1)^n U(0,z).

Indeed substituting Σa_n(z)ρ^(2n) in ∂ρρU+ρ^-1∂ρU+∂zzU+U=0 gives 4(n+1)²a_(n+1)=-(∂z²+1)a_n; analyticity supplies convergence locally. Along each real cap z=c_j+O(ρ²), the matching axis jets imply

    U|cap = O(ρ^(2N+2)).

This is a genuine arbitrarily high FINITE-order whole-complex pole calibration. It is NOT zero on an open cap. The constants, source norm and analytic radii are not uniform in N. The auxiliary local V_j are jet templates only, not physical fields in another obstacle's solid or a fabricated matched state.

## 5. Full source validity and explicit infinite-tail control

For each produced h, the compact real source segment is the ONLY singular support. Away from it, differentiating the integral is justified on every compact set by positive distance; U solves Helmholtz there and is analytic. The scattered part is outgoing with full f above by expanding the separated-distance kernel uniformly for |t|<=L. If the segment lies strictly inside any eventual A, the field is legitimate on its whole own exterior. This does not prove a zero boundary exists.

One explicit complete value-tail estimate is available on any real compact set with r_min<=|x|<=r_max and r_min>L. Pick L<R<r_min. For complex source coordinate t with |t|<=R, the roots of r²-2z t+t² have modulus r, so the branch of sqrt equal to r at t=0 is analytic there. Its modulus is at least r-R and at most r+R. Consequently

    |K_x(t)| <= M_R := exp(r_max+R)/(r_min-R),
    K_x(t)=exp(i sqrt(r²-2zt+t²))/sqrt(r²-2zt+t²).

Cauchy's coefficient estimate for K_x(t)=Σκ_n(x)t^n gives, uniformly on that compact,

    |w(x)-Σ[n=0..N] κ_n(x)∫h(t)t^n dt|
      <= sqrt(2L)||h||_2 M_R (L/R)^(N+1)/(1-L/R).   (2.4)

Every omitted source Taylor order is included; the full integral is never replaced by this finite sum in the theorem. On smaller source-free spatial neighborhoods the same argument after spatial differentiation gives convergence with derivatives. This tail pays the ACTUAL source norm, not a presumed uniform bound.

## 6. First unproved arrow and concrete norm failure

The dense-fiber argument does NOT yield an exact whole-wall state by taking N->∞. Even with fixed finite nonzero endpoint η, any sequence satisfying E h_n=η and ||Th_n||_2->0 must have ||h_n||_2->∞. If a bounded subsequence existed, weak compactness in source L² and boundedness of T,E would give Th=0 and Eh=η. Injectivity forces h=0, contradiction. Hence the analytic tail bound (2.4) cannot be made uniform by ignoring source norms.

This is an exact warning against a particular limit passage, not a claim that every optical-matching sequence blows up or that no bounded sequence can match whole walls. The FIRST OPEN ARROW for this construction is a full complex two-wall solve with a source norm/analytic compactness bound strong enough to pass all remaining jets and global closures. Finite cap jets, exact energy, or the positive radiation matrix do not provide it.

## Dependencies and reproducibility

Complete proof above: complex analytic identity theorem, polynomial approximation on a compact real interval, elementary Hilbert-space duality/weak compactness, Fourier injectivity as proved by moments, axisymmetric PDE recurrence, and Cauchy's coefficient estimate. No imported specialized paper theorem, computational scattering, numerical certificate, external model call or verifier verdict is a premise. Reproduce by checking Sections 1–3 independently and the south-axis sign before using the finite-jet interpretation. This is an author analytic diagnostic, awaiting lead comparison, not independent acceptance or novelty certification.
