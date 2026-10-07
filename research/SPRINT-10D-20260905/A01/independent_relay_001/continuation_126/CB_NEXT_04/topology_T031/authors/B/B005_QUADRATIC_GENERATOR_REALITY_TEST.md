# B005 — an actual-source obstruction to the axial quadratic common-field generator

AUTHOR_RESEARCH. This tests a concrete nonmultiplicative all-mode tangent mechanism on A001 and J031. It does not assume a near-root or an inverse and does not assert an actual pair. No phase lift or absence of complex zeros is used.

## 1. Proposed complete generator

For an actual original-plane field U on its own exterior, take

    K=(partial_d^2+k^2)U.

This commutes with Helmholtz and annihilates p=exp(ik d.x); thus K=(partial_d^2+k^2)s is a complete outgoing field. For A001's hypothetical common U, it is one and the same field on the entire true G1, so its traces would automatically agree on the outer sphere. Unlike a free surface density, it retains all modes and the fixed incident wave.

The nonautomatic question is whether K can be the moving-layer derivative for REAL wall velocities on BOTH complete walls. M001 requires K=h_j q_j on Gamma_j, where q_j are actual normals. Merely commuting with Helmholtz does not pay this condition.

## 2. Full pointwise source-reality condition, without dividing at zeros

On one complete smooth wall let nu be material-to-fluid normal, q=partial_nu U, kappa=div_Gamma nu, alpha=d.nu, and tau=d-alpha nu=grad_Gamma(d.x). Define II(v,w)=v.(D_w nu). The full Dirichlet trace gives

    D^2U(nu,nu)=-kappa q,
    D^2U(nu,tau)=tau(q),
    D^2U(tau,tau)=II(tau,tau)q.

Therefore

    K|Gamma=[II(tau,tau)-kappa alpha^2]q+2 alpha tau(q).        (1)

The candidate real shape must satisfy the undivided equation

    h q=[II(tau,tau)-kappa alpha^2]q+2 alpha tau(q)             (2)

on the ENTIRE wall. In particular

    alpha Im(conjugate(q) tau(q))=0                          (3)

everywhere. At q=0, (2) additionally requires 2 alpha tau(q)=0 and smooth divisibility by q; (3) alone is not sufficient. All these zero-set constraints are retained. Where q!=0 and alpha!=0, (3) says tau(arg q)=0 locally, with no global choice of phase.

The Hessian identities are obtained by differentiating the full zero trace tangentially and using LU=0 at the wall. With the printed II convention a sphere has positive II, which fixes the sign in (1).

## 3. A genuine exclusion for this generator on the axial-symmetry subclass

Assume additionally that the lawful material is invariant under all rotations about an axis parallel to d. No smallness, simple spectrum, absence of resonance, normal nonvanishing or nonzero interior field is assumed. The actual coefficient-one incident p is invariant under these rotations. Rotating the full exterior solution and applying outgoing Dirichlet uniqueness proves that U, and hence q on the wall, are invariant under the rotations.

There exists an open wall patch with 0<|alpha|<1. Indeed at a global top and bottom of the bounded material in the d direction the outward normals are d and -d; continuity along the ENTIRE connected wall gives intermediate values, for example alpha=1/2, and an open neighborhood of them. Such a point is off the rotation axis, since a smooth rotation-invariant surface has axial normal at an axis point. The rotation vector J is then nonzero and tangent, while tau is nonzero and orthogonal to J; they span the tangent plane.

The actual q cannot vanish identically on that open patch, by B001's zero-Cauchy continuation argument. Shrink around a point q!=0 so q stays nonzero and alpha stays strictly between 0 and 1. Rotation invariance gives J(arg q)=0. If a real h satisfied (2), equation(3) would also give tau(arg q)=0. Since J,tau span the tangent plane, a local phase of q would be constant throughout this open patch. B001 forbids this for the actual single traveling-plane source. Contradiction.

Thus K=(partial_d^2+k^2)U is NOT the moving-layer derivative of any real smooth normal wall deformation of an axially symmetric material driven along its axis. For a hypothetical matched pair, this common quadratic generator fails whenever either complete material has that axial symmetry. The conclusion is about this explicit generator, not about existence or uniqueness of the obstacle pair.

This calculation uses whole-boundary connectedness to obtain a sloped patch joining the extreme normal directions; it does not make that condition a global CB uniqueness premise. A suitable connected outer component would already suffice for this step.

## 4. What survives outside the excluded subclass

For a general nonaxisymmetric material, equation(3) only constrains the actual phase along the tangential height direction tau. Rotation invariance is unavailable, so it does NOT force phase constancy on a two-dimensional patch. No generic-position, finite critical-set or phase-lift hypothesis is inserted. The exact unpaid constraints are the full real equations(2) for the two actual sources, their smooth behavior at zeros, and then a nonlinear finite deformation with every complete internal-p identity retained.

This is a tested nonautomatic actual-source restriction for a proposed all-mode correction. It supplies neither a legal off-diagonal tangent in the general case nor a finite matched geometry. No current/phase-lift theorem, spectral truncation, small residual, or old scalar resonator is used.

## 5. Evidence and reproduction

Dependencies: actual internal-p/jump closure from the current task; M001's precise real wall trace, read FULL; B001, whose short complete proof is supplied; ordinary outgoing Dirichlet uniqueness and smooth own-wall regularity. For uniqueness, the imaginary part of the exterior Green identity and Sommerfeld expansion force the outgoing far field to vanish; full spherical expansion and continuation then give zero. These assumptions hold for the complete lawful own exterior at every positive real k, independently of interior Dirichlet resonance.

Reproduce by expanding the Hessian at a zero wall, keeping q zeros undivided, and using actual rotational covariance. There are no numeric values, computed certificates or external-paper theorems. Correctness is author-derived and unreviewed; targeted novelty is UNKNOWN; physical state/range increment is NONE; original CB/SC terminal contribution is NONE.
