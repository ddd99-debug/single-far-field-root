# Independent ANALYSIS review: actual nonnested relative spectrum

RH_MODE=RETHLAS_ONLY. NONAUTHOR_ANALYSIS. HISTORY_AWARE_NEW_CONTEXT. The complete candidate was independently reconstructed; no author script, model consensus, or prior review verdict is its proof. No verifier, descendant, model launch, control edit, or author edit was performed.

## Exact binding

Candidate: phase_081/lead/NONNESTED_RELATIVE_SPECTRUM_TEST.md.

SHA-256: f3e4e4813cb4036df58a67fda5d31c10d263894fe076b1f9a1d70a037c64aa6e.

Physical foundation dependency: phase_081/tasks/D2/RELATIVE_PROOF_V2.md, Appendix A.

SHA-256: 5a4e7462cfc1304b61c586e3ff16d14aa4e4659288fbe8c03183b5192d00f590.

The candidate was hashed before reading and frozen as NONNESTED_RELATIVE_SPECTRUM_FROZEN.md. Appendix A was previously read and independently reconstructed in full; its exact hash was rechecked in this review. Its arguments, not its earlier scoped verdict, are reused.

## Exact statement and scope

For every fixed original k>0 and unit incident direction d, choose any unit e perpendicular to d. Set D_1=B_(2/k)(−4e/k) and D_2=B_(2/k)(4e/k). These are actual separated sound-soft balls, not a single obstacle made by taking their union. The individual and common exteriors are connected. Keep the coefficient-one original incident plane.

Use the complete angular far-field operators with s_j=e^(ikr)F_jg/(4πr)+O(r^-2), c=k/(8π²), S_j=I+icF_j, T=S_1*S_2, K=S_1*(F_2−F_1), and C=(K+K*)/2. Let J be pullback by the reflection swapping the balls and fixing d. The assertions are:

- T is unitary with T−I compact and smooth-kernel; J T J=T*.
- C is compact self-adjoint and J C J=−C.
- C has infinitely many positive and infinitely many negative eigenvalues, counting multiplicity. No finite-rank self-adjoint correction makes either C or −C nonnegative.
- At the original input δ_d, the finite smooth-kernel value <Cδ_d,δ_d> is exactly zero.
- The full plane far fields satisfy f_2(θ)=e^(−8iθ·e)f_1(θ) and are unequal. The relative imaginary value is (c/2)||f_2−f_1||²>0.

There is no uniform high-frequency estimate, no angular truncation, no same-data claim, and no assertion that spectral identities constitute additional measured data. This is a counterexample to unrestricted finite-exception positivity of this particular relative real form, not an original inverse-scattering counterpair.

## Dependency reconstruction

Appendix A provides the exterior Dirichlet solution for every fixed positive real k, local smoothness for smooth incident data, continuous response to angular L² data, outgoing far fields, connected-exterior Rellich and continuation, smooth angular kernels, and unitary S_j with exactly this constant c. No interior nonresonance assumption is present. The remaining dependencies are the compact normal/self-adjoint spectral theorem, elementary finite-dimensional linear algebra, and compact H¹_0→L² embedding on the ball.

For g∈L²(S²), its Herglotz field is smooth and analytic on bounded sets: every spatial derivative of the exponential kernel is uniformly bounded there, and L²⊂L¹ on the finite-area sphere. Consequently the physical arguments below genuinely apply to the entire operator domain, not only a dense finite-channel subset.

## Reflection and sign audit: candidate lines8–10

For the orthogonal reflection R, changing variables ω↦Rω gives H(Jg)(x)=Hg(Rx). The reflected physical solution U_1^g(Rx) solves the second full Dirichlet problem with incident density Jg. Radiation and full boundary data are preserved; uniqueness therefore gives F_2 J=J F_1 and S_2=J S_1 J.

The normalizations yield

    T=I+icK,
    C=(T−T*)/(2ic).

This is the imaginary part of T divided by c, not the real part of T. That sign is essential and is correct in the candidate. Since J is complex-linear, unitary, and involutive,

    J T J = S_2* S_1 = T*,
    J C J = −C.

K and C have smooth kernels because F_j do and S_1*=I−icF_1*. All constants and adjoint orders survive the independent reconstruction.

## Actual finite coincidence kernel: candidate line13

Let V=ker(F_2−F_1) on angular L². Equal far fields give s_1=s_2, hence U_1=U_2, on the connected common exterior. The balls are separated by positive distance. Thus U_1 is a genuine homogeneous Helmholtz solution on a neighborhood of the whole closed second ball, and its boundary trace there is zero. No continuation into its own solid has been attempted.

The linear map

    L: V → E(D_2,k²),  Lg=U_1^g|D_2

is therefore well-defined into the complete Dirichlet eigenspace. If Lg=0, the field vanishes on an open subset of connected G_1 and hence throughout G_1. Then Hg=−s_1 outside a containing ball, so the entire Herglotz field itself obeys the outgoing condition there.

An entire outgoing Helmholtz field vanishes: its global interior Green flux has zero imaginary part, so its outgoing far-field L² norm is zero; spherical Rellich followed by continuation gives zero everywhere. No claim is made that an arbitrary nonzero incident Herglotz field is outgoing.

Finally Herglotz injectivity follows from the complete spherical harmonic identity

    (Hg)_(l,m)(r) = 4π i^l j_l(kr) g_(l,m)

with the compatible orthonormal harmonic convention. For each l, j_l is not identically zero as a function of r. If Hg is identically zero, every g_(l,m) is zero. Thus L is injective.

On E, ||φ||²_H¹=(1+k²)||φ||²_L². Compact H¹_0(D_2)→L²(D_2) then implies dim E<∞. Consequently dim V<∞. This argument is valid without calculating whether the chosen ball is resonant. It uses every angular mode and actual physical fields. There is no Runge-density premise, arbitrary H¹ lift, or finite-dimensional surrogate.

Since L²(S²) is infinite-dimensional, an operator with finite-dimensional kernel cannot have finite rank. Therefore ΔF and T−I=icS_1*ΔF have infinite rank.

## Compact normal spectral audit: candidate lines15–17

N=T−I is compact and normal, since

    N*N = 2I−T−T* = NN*.

Its nonzero spectral subspaces have finite multiplicity and span the orthogonal complement of ker N. On a T-eigenvector with eigenvalue τ, |τ|=1 and C acts by Im(τ)/c. Thus a nonzero N-eigenvalue can be invisible to C only when τ=−1; τ=+1 is exactly N=0.

Compactness gives finite multiplicity to N-eigenvalue −2, so the τ=−1 subspace is finite-dimensional. If C had finite rank, only finitely many orthogonal directions with τ not in {−1,+1} could remain. Together with the finite −1 subspace, this would make N finite rank, contradicting the actual physical infinite-rank conclusion. This eliminates the potential hidden exception in the argument.

Therefore C has infinite rank. Reflection maps the λ-eigenspace isometrically onto the −λ-eigenspace. A compact self-adjoint operator has finite multiplicity at every nonzero eigenvalue. Infinite rank plus this pairing proves infinitely many positive and negative eigenvalues.

For any finite-rank self-adjoint correction R_0, take a negative spectral span of C of dimension larger than rank R_0. It contains a nonzero vector in ker R_0; its corrected quadratic value remains strictly negative. The same reasoning applies to −C using C's positive spectral span. In fact arbitrarily large negative spans survive any such correction. The conclusion is about finite-rank corrections, not arbitrary compact corrections.

## Original-plane passage and residual: candidate lines20–24

Because Rd=d, a smooth zonal probability cap around d is J-invariant. For such a cap g_ε,

    <Cg_ε,g_ε>=<J C Jg_ε,g_ε>=−<Cg_ε,g_ε>=0.

The smooth kernel has a well-defined double distributional pairing, so the unit-mass cap limit gives <Cδ_d,δ_d>=0. No norm bound on g_ε in L² is used; its diverging L² norm is irrelevant here.

The translation from D_1 to D_2 is a=8e/k. For a coefficient-one plane, the exact full far-field covariance is

    f_(D_1+a)(θ;d)=e^(ik(d−θ)·a) f_(D_1)(θ;d).

Since d·e=0, this is exactly the displayed e^(−8iθ·e) factor. There is no omitted incident-phase multiplier.

The first far field is not identically zero: otherwise its outgoing scattered field is zero by Rellich, contradicting the nonzero boundary data −e^(ikd·x). Continuity already suffices to find an open patch on which f_1 is nonzero. The phase-equals-one set e^(−8iθ·e)=1 has no open spherical patch. Thus (e^(−8iθ·e)−1)f_1 is a nonzero continuous function, hence has positive L² norm. Analyticity is available from Appendix A but is stronger than needed.

Expanding T*T=I gives

    Im K = (c/2)K*K = (c/2)ΔF*ΔF,

where the second equality uses unitarity of S_1. Both sides are smooth-kernel operators. Pairing their diagonal at d gives exactly

    Im<Kδ_d,δ_d>=(c/2)||f_2−f_1||²>0.

The plane has zero relative real energy but does not annihilate K or ΔF. This is fully consistent with passivity/unitarity and is not evidence for equal full data.

## First unsupported line, rejected overreach, and novelty scope

No unsupported mathematical implication was found in the exact candidate with Appendix A as its explicitly bound dependency. No actual rejection of a candidate line is recorded.

The rejected bridge is precise: arbitrary comparison geometry cannot inherit a sign-definite relative real form after only finitely many angular exceptions. These actual nonnested balls exhibit infinitely many exceptions in both orientations. This does not rule out a different functional, an infinite compact correction, a nonlinear argument, or a mechanism conditional on exact same-data geometry. The original zero-real-energy witness is particularly limited: the imaginary identity explicitly detects its nonzero residual.

The diagnostic is new work within this packet because it realizes the signed-spectrum obstruction and the zero-real-energy witness in complete actual obstacle responses at the unchanged original plane. This review does not certify literature novelty or claim that reflection covariance, ball spectra, Herglotz injectivity, or compact spectral theory are new.

Exactly one remaining original arrow is named: obtain a constraint from the complete complex response that excludes a distinct admissible pair with ΔFδ_d=0. The present pair fails that equality by a proved nonzero residual.

## Grounding, reproduction, and status

An actual native theorem search and public web search were performed and saved under this review prefix. They did not retrieve a directly carrying theorem. Their off-topic operator/Maxwell/transmission material was not imported. The already read primary PDE source and the fully reconstructed Appendix A are the previously disclosed background; this review adds no unverified external mathematical premise.

No new numerical computation is needed. Reproduce by checking the input hashes, the reflected exterior boundary problem, the injective map V→E, the compact-normal τ=−1 exception, and the smooth-cap/translation calculations above. All are exact. The full frozen candidate and dependency hashes are preserved; no author script is treated as independent evidence.

The original inverse-scattering problem remains UNRESOLVED.

