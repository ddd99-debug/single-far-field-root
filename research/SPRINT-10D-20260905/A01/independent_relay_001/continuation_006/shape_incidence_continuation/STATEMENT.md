# Shape/incidence continuation at nested spherical Herglotz bases

Complete author candidate for independent verification. This packet concerns
the linearized physical sound-soft scattering problem, with real boundary
velocities and an entire incident-field perturbation. The original fixed
coefficient-one plane-wave uniqueness problem remains unresolved.

The packet contains two complementary results.

1. For the radial j_0 incident field and two concentric balls of dimensionless
   radii a and a+nπ, n a positive integer, their exact base scattered far
   fields coincide. No real smooth shape derivatives can preserve equality
   of the full far-field derivatives along the incidence direction
   exp(ix·d)−j_0(|x|). The proof keeps all angular degrees; outside the finite
   annular resonance set, the required outgoing far field has two nonzero
   antipodal Dirac singularities. The same obstruction holds for the
   constant-phase real-angular bases specified in the full statement.
   The radial manuscript also gives an exact local standing-wave control,
   which uses a real cosine incident field and is not a single plane wave.

2. At the genuinely complex base
   U_0=j_1(|x|)(θ_x+iθ_y), take the unique j_1 zeros
   a∈(4.493,4.494) and b∈(7.725,7.726).
   There are globally real analytic, real-valued normal velocities on
   both spheres such that the physical far-field derivatives agree along
   the exact incident interpolation (1−ε)U_0+εexp(ix_z).
   The construction solves the full infinite angular system. Its finite
   Arb inverse certificate is joined to an explicit infinite-tail
   Neumann estimate and supergeometric coefficient bounds. The boundary
   formula W=2Ψ Re(ΨK) establishes the complete polar compatibility.

For prescribed k>0 and incident direction d, scaling and rotation give
the corresponding statements with physical radii divided by k.
All obstacles are actual smooth bounded star-shaped balls, with connected
exteriors, for sufficiently small deformation parameters.

The second result is exact solvability of the first-order problem:
the two nonlinear far fields differ by o(ε). It establishes neither
exact equality for nonzero ε nor continuation to the endpoint ε=1.
No nonlinear pair for the original single-plane problem is asserted.

The complete proofs are RADIAL_FIRST_ORDER_OBSTRUCTION.md and
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. The latter uses only the finite
checks in certify_complex_dipole.py and the actual output
complex_dipole_certificate.json, together with its written analytic
tail proof. REPRODUCE.md identifies the existing runtimes and exact
replay. SOURCE_AUDIT.md identifies the primary sources and the limits
of the borrowed statements. The exploratory NumPy artifacts are
retained as research history, not as mathematical premises.

No native verifier, package installation or publication was performed
by this author. Root may submit the complete candidate and dependencies
for a fresh independent verification.
