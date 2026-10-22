# C140 domains, phases, and all ends

This is a map of the proof's domains, not a substitute for PROOF.md.

| Object | Domain | Evidence and boundary treatment |
|---|---|---|
| S_n | Entire complex eta plane | High-degree leakage and normally convergent Legendre sum, §1 |
| Outgoing amplitude xi exp(-iqxi)R_n^+ | |xi|>sqrt(8), including infinity | Convergent Hankel-polynomial transform, §2.1 |
| R_n^+, r_n | Omega=C\[-1,1] | Combined endpoint monodromy cancellation, §2.2 |
| Complete W and W^sharp | Omega x C | Explicit factorial tails (4.3), both coefficient reflections on the same domain |
| U_tilde_E | R^3\Sigma | Analytic focal-distance composition, including the exterior axis, §4.1 |
| Actual competitor equality | G_D\Sigma | Segment-removal connectivity and actual Rellich/continuation, §6 |
| Common-curve compact closure over bounded eta disk | Subset of C^2 | Local radial bound (4.7); added radial values lie in [-1,1] |

The two logarithmic endpoint monodromies are not separately zero.
Reduction of order has residues 1/[2S_n(1)^2] and -1/[2S_n(-1)^2].
Parity cancels the combined period. Each nontrivial outgoing mode is
independent of the real regular solution (its nonzero real-axis flux proves
this), so individual endpoint logarithms need not disappear. No conclusion
about a minimum singular set of the summed actual field is drawn.

The interior points of the chosen cut are finite added boundary ends of the
complex radial domain. They are not additional physical singularities by
definition. Full-sum convergence or a field trace on the cut is not assumed.
Only the coordinate bound |xi|<=1 is used at these ends.

At common zeros the exact same coefficients give

    exp(±iqxi(eta-1))=A_out, A_out^sharp respectively,

and hence the all-degree bound

    |xi|exp(|Im(qxi(eta-1))|)
        <=C_A exp(b_A(1+2|eta|))     for |xi|>=r.

For |xi|<r the phase itself is bounded directly. Thus radial infinity is
excluded over each bounded eta disk, before any compact maximum argument.
The subsequent tanh comparison yields a global radial bound, even as eta
tends to infinity.

For the tanh comparison over |eta-1|<=R, the finite segment cost is

    |F_R|<=pi q/(4L(R+2))<=1/R.

It is retained, not replaced by zero. At eta=1 the quotient is explicitly
removable with value pi q xi/[8L(R+2)]. Its possible ramification is irrelevant
because the strict squared-coordinate-norm term treats every nonconstant
local parametrization, including vertical branches.

For the fiber comparison, u=log max(1,sup|xi|) is nonnegative. A harmonic
majorant with nonnegative boundary values is nonnegative inside, and therefore
each finite segment end satisfies |xi exp(-H)|<=1. Empty fibers have u=0.
Maximizing sequences with u>0 attain their maximum strictly outside the
segment. These are the exact points where the floor is needed.

No field value, field removability, analytic closure of the curve at the
segment, proper projection, finite global branching or radial graph is used.
The real condition b>1 makes the constant envelope positive, allowing an
attained maximum and constant-xi propagation. C048 is used only after that.

Remaining scope: the actual input is the axial prolate coefficient-one plane.
Nonaxial incidence, triaxial ellipsoids and arbitrary pairs of nonprolate CB
obstacles are not covered. All reference semiaxes and all frequencies k>0
within the declared scope are retained.

