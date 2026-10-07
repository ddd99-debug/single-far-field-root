# Independent review: physical screen and fixed-screen thickening appendix

RH_MODE = AUDIT_RH

History visibility: supplied exact mathematical packet only. Historical status labels and earlier verdicts are not premises. Model policy: inherited gpt-6-astra / ultra.

## Scoped conclusion

No critical error or substantive reasoning gap was detected in Sections 1–8 of the appendix headed “Complete candidate proof: physical exterior phase vortex.” This is a local mathematical audit supplied to the root verifier; it is not the final verdict on the whole submission. External citation retrieval is handled by the root verifier.

## Statement and hypotheses audited

For fixed k>0 and coefficient-one incident plane, a small two-window spherical Dirichlet screen has the asserted transmission limit at fixed nonresonant R. A subsequent radius/aperture choice near the first j_1 radial resonance creates a regular interior complex zero. For each fixed screen, the explicit smooth solid thickenings have connected exterior, and their exact scattering fields converge in every C^m norm on compact sets away from the screen. The local zero and its boundary winding therefore persist when thickness is chosen last.

The construction requires distinct nonantipodal centers, disjoint window closures, positive aperture radius, and sufficiently small thickening parameter. The pole comparison additionally chooses two phase-independent values of the physical closed-sphere normal derivative and uses a nonresonant radius before taking the aperture limit.

## Dependencies and applicability boundary

The proof uses the spherical Bessel/Hankel ODE, recurrences, Wronskian and fixed-argument asymptotics; exact Laplace Poisson/Kelvin identities; Lax–Milgram; compact H^1 embedding and Fredholm theory; trace continuity and one-dimensional Hardy; Rellich and unique continuation; interior elliptic estimates; winding and the real implicit function theorem. The delicate disk-space and screen-edge density steps are proved directly by contraction/mollification and logarithmic/normal cutoffs.

The fixed-screen convergence argument in Sections 6–7 does not use nonresonance of the interior ball. The earlier nonresonance choice is needed to construct the particular vortex field by an ordinary interior Poisson map. Once the main proof constructs its screen field by pole removal, the same Sections 6–7 convergence argument applies to that fixed screen, including R=R_*.

## Sequential checks

### Physical screen/fixed-screen thickening appendix §1

- The nonresonance assumption makes the interior Dirichlet map well-defined; outgoing Hankel denominators cannot vanish at real positive arguments by the Wronskian.
- Adjacent-order recurrences give the displayed difference b_l-(2l+1)/R, and fixed-argument asymptotics make its remainder L²-bounded.
- The Dirichlet-to-Neumann kernel coefficient 1/(2π), Kelvin relation, and symmetrization give exactly the claimed B_0 quadratic form. A degree-one test reproduces eigenvalue 3/R.
- All signs use increasing-r derivatives on both sides and the outward outgoing convention consistently.

### Physical screen/fixed-screen thickening appendix §2

- Matching common H^{1/2} trace across windows, zero traces on screen, and the weak normal equality construct a finite-energy solution in the connected complement.
- Outside-window annulus interactions in the positive Laplace form give ||h||²_2 ≤ Cεq_0.
- Combining the L²-bounded remainder and small-support inequality proves coercivity on the supported space, so Lax–Milgram applies.
- The smooth load has window L² norm O(ε); testing gives q_0=O(ε³), ||h||²_2=O(ε⁴).
- Variational Green identity, positive outgoing flux, Rellich, and continuation prove uniqueness; no disconnected interior component is present.

### Physical screen/fixed-screen thickening appendix §3

- Physical geodesic rescaling h=εH gives principal energy scale ε³ and L² scale ε⁴.
- Local metric comparability controls the supported H^{1/2} norm; tails are bounded by C||H||²_2/M because H is supported in the unit disk.
- Contraction followed by mollification proves equality of the supported full-space H^{1/2} disk space and closure of interior smooth functions, including the critical index.
- Relative kernel convergence, energy Cauchy–Schwarz, weak H^{1/2} convergence, and removable tails prove the limiting bilinear form is 2|D| with the stated constant.
- Cross-window bilinear terms have size O(ε⁶), far/local mass and bounded-operator remainder O(ε⁴), all negligible against ε³.
- Uniqueness identifies each weak limit; the integral moment converges. Smooth Poisson kernels and the O(ε³) L¹ bound give the full interior C^m transmission limit.

### Physical screen/fixed-screen thickening appendix §4

- At the first j_1 zero, simplicity follows from j_1'=j_0; centrifugal min–max excludes other l≥2 first zeros and j_0 is nonzero.
- The Wronskian gives the closed-sphere derivative with coefficient -i/(kR²). Rapidly decreasing Hankel reciprocals justify all smooth dependence claimed.
- If all Neumann data had one phase, the corresponding imaginary total field would have zero Cauchy data; zero extension and the harmonic lift imply continuation, contradicted by the coefficient-one incident plane along the specified ray.
- Continuity permits choosing the two phase-independent directions nonparallel.
- Isolating l=1 in the Poisson kernel leaves a uniformly smooth compact-interior remainder; the normalized limit F has independent real and imaginary transverse coefficients.
- The positive radial factor near the origin and the invertible transverse linear map give a regular zero and boundary winding +1 after orientation choice.

### Physical screen/fixed-screen thickening appendix §5

- Positive boundary minimum and transverse derivative singular-value bounds furnish a C¹ tolerance.
- R is selected nonresonant first and then fixed while ε is selected, so the fixed-R aperture estimate is not used through a pole.
- Both approximation errors fit the tolerance; the boundary degree gives an interior zero and C¹ control makes its transverse derivative rank two.
- The normalization is a fixed nonzero scalar applied to an already constructed physical field and therefore preserves its zeros and phase circulation.

### Physical screen/fixed-screen thickening appendix §6

- Disjoint caps imply F has exactly the asserted sign pattern and nonvanishing gradient on its zero level.
- q is smooth including its flat extension at zero, strictly increasing for positive arguments, and q(b)=1 has a unique solution.
- D_η contains the screen and lies in a vanishing tubular neighborhood. Its boundary gradient is radial away from r=R and angular/nonzero at F=-bη when r=R, so it is globally smooth and one-sided.
- Each angular ray meets D_η in one interval or no interval; exterior points can move radially to the inner or outer free regions, which connect through an aperture-center cone. The full complement is connected.
- Each V_η function has zero fixed-screen trace, establishing the weak-limit inclusion.
- Logarithmic transverse cutoffs have gradient energy O(1/|logδ|); bounded H¹ truncation therefore removes the edge curves at arbitrarily small H¹ cost.
- After edges are removed, the zero trace enables localized one-dimensional Hardy estimates on both sides. Normal strip cutoffs have H¹ error tending to zero.
- Compactness of the screen and a diagonal construction provide strong recovery approximants in V_η for every V_0 function.

### Physical screen/fixed-screen thickening appendix §7

- The finite Hankel polynomial, product with its conjugate, and third-order ODE give the displayed positive A_lj coefficients; the real and imaginary DtN formulas have the correct signs and scales.
- These formulas imply boundedness H^{1/2}→H^{-1/2}, Re<Tφ,φ>≤0, and the common exact Garding inequality.
- Restriction to each closed V_η or V_0 plus compact H¹→L² embedding is a Fredholm compact perturbation of a coercive form. Homogeneous uniqueness follows from positive outgoing flux and connected-complement continuation.
- Normalized unbounded solutions, weak inclusion, and strong recovery of tests would yield a zero limit; self-testing and Garding then contradict unit H¹ norm, proving uniform bounds.
- Recovery tests identify the weak limit with the unique screen field. Recovery of that field itself and the equation for e_η prove strong H¹ convergence.
- Fixed compact sets away from the screen eventually avoid D_η; common Helmholtz equations and interior elliptic estimates upgrade convergence to every C^m norm.
- The convergence proof itself imposes no ball-interior nonresonance; it applies at R=R_* once the pole-removed screen field is constructed.

### Physical screen/fixed-screen thickening appendix §8

- Choosing η after the fixed R and ε preserves the C¹ vortex tolerance, so the actual smooth obstacle has a regular exterior zero.
- The zero lies in a cavity connected to infinity, hence in the physical exterior, and the original coefficient-one incident plane is retained.
- Fixed scalar normalization leaves Im(conjugate(U)dU)/|U|² invariant; its period is 2π times the established winding.
- Rank two gives a local smooth zero curve by the real implicit function theorem. The appendix correctly makes no claim of another equal-data obstacle or an entire closed zero boundary.

## First unproved or false line

None found within the assigned appendix. This does not decide the main unbounded-dark-amplitude argument or the finite-jet classification, which are outside this review assignment.

## Reproducibility

Read the assigned appendix in textual order and compare each displayed formula with the checks above. Eight structured section records were appended to memory/20260908T160654Z_779bc5f31b7a/statement_checks.jsonl under reviewer screen_thickening_audit. No numerical, symbolic-computation, installation, formal-build, or historical-verdict premise was used. No frozen source or control state was edited.

