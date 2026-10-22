# Independent review of the specified angular-energy exclusion

NONAUTHOR; RH_MODE=RETHLAS_ONLY. Reviewed the complete lead-authored ANGULAR_ENERGY_OBSTRUCTION.md, SHA256 31924e2b92613f2a953f25abc3e0dc9bce1b87c29e9d0621ad48ea3e79960f9d, and escape_angular_certificate.py, SHA256 3d13a99ac25e69af85bab39377a98149c12e74b9203dac4ecf7f32ebb88d58fb. No proof repair was authored by this reviewer.

## Exact claim and hypotheses

For the explicitly listed analytic radial pair, Omega=D_plus minus closure(D_minus) has Dirichlet energy strictly greater than (1001/1000) times mass for every nonzero complex H01 test function. The fixed original-unit-plane far fields of this specified pair therefore differ. Both directed axial defect widths exceed pi, so this certificate is stronger here than the maximum-width sufficient test. It is a static exclusion for one actual pair, not an all-class uniqueness or a control-attainability theorem.

## Independent energy derivation

For compactly supported v in Omega, w=rv satisfies r^2|v_r|^2=|w_r|^2+|w|^2/r^2-(|w|^2)'/r. Integration on a ray with zero endpoint traces cancels the last two terms. Angular derivatives commute with multiplication by r at fixed r. Thus the full energy is exactly the integral of |w_r|^2+r^-2|grad_S w|^2. The radial Dirichlet Poincare inequality contributes pi^2/L(omega)^2 times the ray mass.

Because r<49/5, the NONNEGATIVE angular energy is bounded below by (25/2401)|grad_S w|^2 before applying any signed potential identity. Expanding a=phi(a/phi) and integrating its mixed derivative gives the displayed ground-state identity. For phi=exp(2eta), Delta_S eta=-2eta and |grad_S eta|^2=1-eta^2 give -Delta_S phi/phi=4eta^2+4eta-4. The resulting negative potential on part of the sphere causes no sign reversal because the coefficient comparison has already been made on the nonnegative energy. Applying the sphere identity to the smooth zero extension at each r and then integrating is valid; no moving endpoint derivative is discarded.

The retained finite cell bounds have a strictly positive common margin above 1001/1000. Density therefore extends that uniform inequality to H01(Omega), independently of boundary seam regularity. No spectral discretization or finite-mode equality is involved.

## Whole physical domain and contradiction

The complete coefficient box and origin-normal dot product imply each origin ray has exactly one outward crossing; the common exterior is connected. The positive-radius fixed exclusive ball ensures Omega is nonempty. Equal full far fields imply equality of the total fields in the common exterior by the complete outgoing expansion and analytic continuation.

U_minus is evaluated only in its true exterior. On the boundary of Omega it vanishes either by its own sound-soft wall or by equality from the common exterior with the plus zero wall. Its smooth own-wall zero extension, after a large cutoff, is globally Lipschitz. The Lipschitz bound gives |U_minus(x)|<=C dist(x,Omega-complement). A cutoff of a layer of width epsilon has gradient O(1/epsilon), canceled by this distance bound. Both the cutoff error and its gradient are supported in a layer whose interior measure tends to zero. Interior mollification then gives membership in H01(Omega), with no finite-piece or Lipschitz-seam assumption. Testing the actual Helmholtz equation contradicts the energy lower bound, and continuation contradicts the original unit plane at infinity.

## Exact computational reconstruction

The interval routines round all sums/products/quotients/square roots outward. The real geometric intersections used for distances, local cosine and Bernstein radius are valid bounds. For every angular cell, each retained lower radius has a strictly negative whole-cell F interval and each upper radius a strictly positive one. Uniqueness of the true ray crossing makes these signs sufficient; the searches need no monotonicity of interval overestimation. The width upper bound uses plus-upper minus minus-lower. The quadratic angular minimum includes its vertex -1/2. The alternating Machin lower bound has the correct parity and sign.

The unchanged code and exact geometry were copied to independent_angular and executed with the installed interpreter. All mathematical fields, all 13 root brackets and all rational lower bounds agree; only timing differs. check_angular_packet.py independently verifies exact interval coverage, geometry binding, the displayed width/angle/spectral arithmetic and every strict inequality. Raw logs and output are retained. Native grounding retrieval returned only inapplicable fractional, magnetic or Steklov results; none is a premise (ANGULAR_NATIVE_SEARCH_RAW.json). The elementary identities above are reconstructed directly.

## Finding and first open arrow

No false or unsupported implication was found in this exact scoped packet. This independent analysis review is not a fresh verifier-service result or root claim promotion. The original first open arrow remains a complete actual correction to a distinct admissible zero endpoint, or an impossibility proof for the entire original class. Passing or failing this particular sufficient spectral test does not settle that arrow.
