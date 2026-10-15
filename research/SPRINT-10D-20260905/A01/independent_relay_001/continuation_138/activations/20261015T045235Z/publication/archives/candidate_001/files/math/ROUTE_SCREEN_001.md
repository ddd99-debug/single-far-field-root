# First exact route screen

Status: AUTHOR_RESEARCH. The target remains T_sph, with no geometric or spectral strengthening of its hypotheses. The local `propose-subgoal-decomposition-plans` and `direct-proving` procedures are used; native memory initialization was denied, so these records are public research files rather than claimed MCP memory entries.

## P1: A nonzero pairing from the modal phases

1. Write V=sum C_l R_l P_l with real R_l and exact C_l.
2. Find a pairing forced to vanish by any complete common zero wall.
3. Prove its value for this full field is nonzero using all phase correlations and tails.

Step 1 is derived in RADIAL_PHASE_DERIVATION_001. The ordinary flux candidate for Step 2 fails at Step 3: its exact value is zero on every sphere. Using an angular or translation derivative instead introduces inner-wall conormal terms that do not vanish merely because V=0. Dropping them is false. The route remains open only for a different, explicitly justified pairing.

## P2: A common analytic-factor obstruction

1. On a regular portion of a common real/imaginary zero wall, use a nonzero real linear combination of the two gradients to obtain an analytic local defining function.
2. Divide both real solutions by that defining function and extract the differential compatibility equations.
3. Use the specified full C_l to show no such defining function can continue to an enclosing wall strictly within r<a.

Step 1 holds locally where q!=0: at least one real component has nonzero normal derivative and the real-analytic implicit-function theorem applies. The wall agrees locally with that component's regular level hypersurface. Step 2 gives, writing f=H F and g=H G,

    F Delta H+2 grad H dot grad F+H(Delta F+k^2 F)=0,
    G Delta H+2 grad H dot grad G+H(Delta G+k^2 G)=0,

and therefore on H=0,

    grad H dot (F grad G-G grad F)=0.

This is compatibility, not a contradiction. Cauchy data on an analytic wall may have spatially varying complex normal phase. The first open step is Step 3. Critical q-zero points cannot be deleted from a global closure argument.

## P3: Complete meridian-curve obstruction

1. Use entire-wall axisymmetry.
2. Represent the orbit-space zero wall as its full meridian set, allowing overhangs and axis endpoints.
3. Prove that the real/imaginary common-zero set of the specified weighted PDE cannot carry that enclosing set.

Step 1 is proved in GEOMETRIC_REDUCTION_001. For Step 2 no radial graph is assumed. On rho>0, any regular meridian arc lies in f=g=0 and has tangent annihilating both gradients; hence its two-dimensional Jacobian vanishes there. At rho=0 the original Cartesian smoothness supplies the even-rho compatibility, and the 1/rho term must be retained. Step 3 is open. Transversality is not available as an assumption and isolated complex zeros do not refute T_sph.

## Countertests and decisions

The constant-phase radial Helmholtz field in RADIAL_PHASE_DERIVATION_001 refutes any geometry/PDE/zero-current-only closure argument. It does not address the exact all-mode plane field. A further test will retain two independent real axisymmetric solutions and common spherical walls, to check whether nonconstant phase alone can repair the failed argument.

No helper or verifier is launched by this screen. The coordinator owns the independent submission. A candidate packet will be frozen only when its complete carrying statement and proof are mature.
