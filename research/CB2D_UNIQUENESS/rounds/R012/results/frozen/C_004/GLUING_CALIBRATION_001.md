# R012 C001 — short calibration of exposed-interface gluing

RH_MODE=RETHLAS_ONLY. Author/challenger C; not a final independent auditor.
Activation CB2D-R012-20261019T132542Z-e359a6e3. Original k,d and coefficient-one
p are fixed. This is a standard conditional implication, not a new exclusion.

## Statement and exact geometry hypotheses

Let the original smooth Jordan materials D_j have connected exteriors G_j.
Assume their filled envelope Omega is a bounded Lipschitz Jordan domain,
D_j subset Omega, E=R^2\cl(Omega), and, for each color separately,
Q_j=Omega\cl(D_j) has finitely many bounded Lipschitz components C. Assume:

1. Except for finitely many endpoints, each boundary of C is partitioned into
   smooth open arcs A_C on the envelope and B_C on the own wall Gamma_j.
   A_C lies inside the open G_j. B_C and every endpoint lie on Gamma_j.
2. Every part of the envelope boundary lying in G_j is one of these A_C
   interfaces. Locally its two sides are E and precisely one color-j cell.
   Envelope arcs not of this type lie on Gamma_j.
3. On A_C, n_C=nu_*; on B_C, n_C=-nu_j. These are geometric orientations,
   not an identification of two actual densities at buried contacts.

These are the per-color geometric properties used in R001
C/ACTIVE_FILLED_CELLS, Sections 3–6. Its underlying exposed-finite-geometry
argument is conditional on the boundary finite-order input in
C/EXPOSED_GEOMETRY_DRAFT. The supplied packet does not contain the full
BOUNDARY_ORDER_AND_TRANSFER proof, so this note does not independently
re-establish that upstream input from an acceptance label. The implication
below is proved under the displayed geometry, without adding it to the
original target as an unnoticed restriction.

Let U_*=p+s_* be the actual sound-soft exterior solution for Omega, with
U_* locally H^1 up to its Lipschitz boundary, zero full Dirichlet trace,
s_* outgoing, and q_*=partial_{nu_*}U_* in the weak conormal sense.
Keep the entire complex kernel

    E_k(C)={phi in H^1_0(C;C): (Delta+k^2)phi=0 weakly in C}.

If, for every C of both colors, phi_C in E_k(C) satisfies

    partial_{n_C}phi_C=q_* on all of A_C,

as open-arc distributions, then the two original far fields equal the
envelope far field. Conversely, an original same-data pair with the displayed
geometry supplies phi_C=U_j|C and this full-arc equality.

## Proof: weak cancellation and full original boundary

Put L=Delta+k^2. Zero extension e_C of phi_C belongs to H^1(R^2). Zero
extension W_* of U_* belongs to H^1_loc(R^2). For smooth tests, weak Green
identities with the stated normals give

    L W_*=q_* delta_{partial Omega},
    L e_C=-(partial_{n_C}phi_C) delta_{partial C}.

The second formula follows directly from
<Le_C,psi>=-int_C grad(phi_C).grad(psi)+k^2 int_C phi_C psi.
These are conormal pairings with full Sobolev traces; multiplication of an
arbitrary H^(-1/2) distribution by a discontinuous arc indicator is not used.

For one color define

    Wtilde_j=W_*+sum_{C component of Q_j} e_C.

This finite sum is H^1_loc. For any psi in C_c^infty(G_j), its compact support
has positive distance from Gamma_j. In particular it avoids every endpoint
and every B_C. Cover its intersections with partial Omega by smooth arc
patches and use a partition of unity. On each such patch the only source is

    (q_*-partial_{n_C}phi_C) on A_C,

which vanishes by hypothesis. All remaining patches lie in E or cell
interiors, where L Wtilde_j=0. Thus L Wtilde_j=0 in the entire open G_j.
No endpoint source has been discarded inside the test domain: the endpoints
are outside that domain. This proof does not need a cornerwise classical
normal derivative.

Wtilde_j is zero a.e. on D_j. Its global H^1_loc regularity and the smooth
original wall imply that its trace from G_j is zero on **all** Gamma_j,
including nonexposed and buried portions. On E it equals U_*, so
Wtilde_j-p is outgoing and has precisely s_* at infinity. Exterior Dirichlet
uniqueness identifies Wtilde_j|G_j with the original physical U_j. For
clarity, that uniqueness uses the imaginary Green identity for the outgoing
difference, zero radiated flux, two-dimensional Rellich, and UCP in connected
G_j; it has no interior nonresonance assumption.

Consequently q_j is now its actual full normal trace. On B_C it is
-partial_{n_C}phi_C; on the own exposed envelope arcs it is q_*. This recovers
the original own-wall density, rather than selecting a free load. In
particular the original material-interior identity S_j q_j=p follows from
the identified physical solution and its full source representation.

For necessity, equal far fields give U_j=U_* on E by Rellich and continuation.
The restriction to a cell has zero trace on B_C by the original wall
condition and on A_C by the trace from E. Hence it is in H^1_0(C). Since
A_C is internal to G_j, weak flux continuity across it gives the required
conormal equality, with n_C=nu_*.

## Restriction injectivity

For a connected bounded Lipschitz C with a nonempty smooth open boundary arc
gamma, the map phi -> partial_n phi|gamma on E_k(C) is injective. To prove
this, suppose both the Dirichlet and conormal traces of phi vanish there.
Choose a ball meeting only a compact subarc of gamma. Extend phi by zero
to the other side. Zero Dirichlet trace gives H^1 regularity, and zero
conormal trace makes the extension a weak homogeneous Helmholtz solution
in the ball. Interior UCP (equivalently interior analyticity here) kills it
because it vanishes on an open half-neighborhood. UCP in connected C then
gives phi=0 throughout C.

Thus restriction to all A_C is injective whenever A_C contains such an arc.
For the nonnested Jordan cells in the stated finite boundary decomposition,
A_C cannot be empty: otherwise the Jordan boundary of C is contained in
the single Jordan curve Gamma_j, hence equals it, whose bounded interior
is D_j, contradicting C subset G_j. Disconnected domains, an empty A_C,
or a set containing no open boundary arc would not justify this argument.
Finite dimensionality of E_k(C) follows from compact H^1_0-to-L^2 embedding
and the Dirichlet spectral theorem on a bounded Lipschitz domain. Neither
fact supplies a uniform inverse bound or excludes the actual q_* from its
restricted normal range. No normal derivative was divided out.

## Hidden contacts, X0, and general X2

The proof is per color and does not use Q_1 intersect Q_2=empty. A hidden
other-wall curve lying inside Q_j is an ordinary interior curve of the
cell's Helmholtz solution; no zero condition is imposed on it. A buried
contact on the own Gamma_j is outside G_j. Oppositely oriented coincident
arcs keep their two source labels; they are never canceled across colors.

Accordingly the same conditional implication works for general X2 if the
same per-color geometric hypotheses hold, as R001's complete-cell statement
claims. It does **not** imply U_1=U_2 in hidden common fluid. X0 permits that
separate physical gluing, but is unnecessary for this per-color sufficiency.
No smoothness or legality is asserted for the material intersection. N2 is
not silently substituted for a Jordan cell; an actual annular component
admits the same weak proof when its corresponding boundary partition holds.

## Scope, first unpaid implication, and reproduction

No gap was found in the standard implication under the explicit geometry.
Its first unpaid **exclusion** step is to prove that the actual q_* of the
original fixed p cannot belong simultaneously to all the two-color normal
ranges. Injectivity and forward uniqueness do not establish this.

Reproduce by checking the two distributional signs on compact smooth-arc
tests, the distance of each test support from Gamma_j, the global zero
trace, and then the local zero-extension UCP argument. This is an author
calibration, with no numerical claim, independent acceptance, or whole-proof
verification.
