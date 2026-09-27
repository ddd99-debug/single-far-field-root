# Paused nonnested auxiliary return attempt

AUTHOR-ONLY ATTEMPT. Terminal verdict: CHECKPOINT. Root paused this extension on2026-09-27 after selecting the all-N/static radial proof and separate nonlinear/resonant follow-through. Nothing in this file is a new theorem target or a verified nonnested return result. Its purpose is to preserve the actual reasoning and its uncompleted physical realization.

## Source and proposed actual baseline

The carried phase080 ROOT_TWO_PHASE_TORUS_DIAGNOSTIC.md and ROOT_TWO_PHASE_NONZERO_BACKGROUND_EXTENSION.md provide the exact real meridian factor

    F_eps(rho,z)=-J1(2k rho/3)cos(sqrt(5)k z/3)+eps J1(k rho),
    W=exp(i phi) F_eps,
    Y(theta)=theta_1+i theta_2,

and the meridian perturbation F_eps-eta(rho/r)y1(kr). Here cylindrical J1 and spherical y1 are different functions. Their complete existing proof constructs a regular solid torus and a small common star-shaped component C_R enclosing the origin, at finite positive parameters, with eta=c k²R³ and c=k(1/3-eps/2)>0. Those old constructions are not counted as a new contribution.

The proposed real baseline was

    U_real=Re W-eta y1(kr) Re Y.

Taking the real part of an outgoing solution is NOT an outgoing scattered decomposition. The correct exact repair is

    I_real=Re W-i eta j1(kr) Re Y,
    s_real=i eta h1^(1)(kr) Re Y,
    U_real=I_real+s_real,

since i h1-i j1=-y1. I_real is an entire Helmholtz field; s_real is genuinely outgoing and nonzero. Its only pole is at the origin, inside the retained common material. U_real is real-valued, so its actual normal derivative is real on every actual wall, including where that derivative vanishes. No source was to be inserted in fluid.

The candidate nonnested obstacles were

    D1=C_R union T0,   D2=C_R union T1,

where T0 and T1 should be two disjoint toroidal whole zero walls of the SAME meridian factor, starting from periodic z-translates of the unperturbed torus. The period is 2pi divided by sqrt(5)k/3. On each chosen compact translated meridian wall, the central multipole perturbation is small for small eta; an implicit-function argument should persist both. However a complete simultaneous finite-parameter global geometry proof, including both translated walls and connected complement of their union with C_R, was NOT written or independently audited in this extension. The existing phase080 proof explicitly proves the one-torus nested pair; it must not be silently cited as already proving this two-torus pair.

## Proposed axial-mode physical return test

For a C1 real deformation family preserving exact full far-field equality, with incident derivative containing a nonzero original plane along the common symmetry axis, the common first field derivative v would have boundary traces -h q on each original wall, up to the already specified incident derivative. At the proposed real baseline q is real and h is real, so Im v would have zero traces on the two active toroidal walls. The m=0 axial Fourier projection would retain the plane component and remove the m=±1 auxiliary incident component.

Because the proposed reference D1 and D2 are surfaces of revolution, their reference exteriors are invariant under axial rotation. The hoped-for argument is that the m=0 component of Im v is a Dirichlet eigenfunction on the actual torus T1 lying in D1-fluid. If k² is absent from that actual m=0 spectrum, it vanishes there, continues on the full relevant fluid component, and would contradict the nondecaying imaginary plane component plus outgoing O(1/r). This is a first-order return obstruction only, not a static original-pair exclusion.

The tentative spectral calculation was as follows. If the actual meridian disk Q_eta is contained in the rectangle

    5/k < rho < 11/k,   |z-z_center| < 3/k,

the m=0 cylindrical Dirichlet operator, conjugated by sqrt(rho), is -Delta_2-1/(4rho²). Domain monotonicity and the exact second rectangle eigenvalue would give

    lambda_2(m=0,Q_eta) >= 5pi²k²/36-k²/100 > 31k²/25 > k².

If its positive m=1 meridian factor is a genuine first eigenfunction at k², the m=0 first Rayleigh quotient is strictly lower, because passing from m=1 to m=0 removes the positive potential1/rho². Thus lambda_1(m=0)<k²<lambda_2(m=0), excluding an m=0 resonance. The rational strict lower bound was checked in the existing exact_high_e_checks output as a candidate calculation; that computation did NOT certify the required actual meridian containment or the two-torus physical geometry.

## Exact unfinished dependency and scope

The first unchecked arrow is the COMPLETE simultaneous physical realization of D1=C_R union T0 and D2=C_R union T1 at one finite positive parameter choice, with both actual whole toroidal walls and the common component retained, the stated rectangle containment on an actual reference torus, and connected actual fluid regions required for derivative continuation. Without that completed geometry the later m=0 physical return implication is not a theorem. Even after it, a full moving-boundary derivative proof for this disconnected-material pair would need to be written; the connected-obstacle statement of Kirsch alone must not be overextended.

The exact incident/outgoing splitting above repairs a specific physical error that would result from simply taking Re of the original scattered field. It does not complete the nonnested construction or prove an original-plane pair. Root has paused this branch; no further derivation, source search, reviewer dispatch or theorem submission is authorized by this file. Main R4 results remain only the immutable radial all-N and finite-dimensional static proofs.
