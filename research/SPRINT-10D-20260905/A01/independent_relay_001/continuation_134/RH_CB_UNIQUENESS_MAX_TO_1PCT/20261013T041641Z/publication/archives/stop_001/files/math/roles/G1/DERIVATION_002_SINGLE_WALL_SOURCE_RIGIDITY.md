# G1: exact single-wall source rigidity and its two-wall limitation

AUTHOR hostile reconstruction, same complete actual object and metadata as
DERIVATION_001. FRESH_NOT_SUBMITTED; not a cold audit or formal proof.

## Statement

Let D be one bounded connected smooth material with connected exterior G
and entire smooth wall Gamma, nu pointing into G. Let
Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), L=Delta+k^2, and
S_Gamma lambda=int_Gamma Phi(x,y)lambda(y)dS_y for lambda in L2(Gamma).
Define its FULL radiation transform

    R_Gamma lambda(theta)=int_Gamma exp(-ik theta.y)lambda(y)dS_y,
    theta in S^2.

Then:

(a) ker R_Gamma is exactly the set of complete interior Dirichlet
conormals partial_nu v, where Lv=0 in D and v|Gamma=0. The full interior
eigenspace is retained, with arbitrary multiplicity.

(b) If lambda is in ker R_Gamma and lambda=0 on a nonempty relatively
open patch of Gamma, then lambda=0 everywhere (as an L2 density).
Thus every nonzero nonradiating single-wall density has full topological
support Gamma, even at an interior resonance.

(c) For an ACTUAL coefficient-one plane-wave source q on this wall,
R_Gamma q is not identically zero. Therefore no nonzero constant multiple
of the entire actual source q is nonradiating.

Part (b) does NOT say that every density with full support radiates.
The full resonance kernel in (a) is precisely why that converse fails.

## Dependencies and proof

Use the outgoing Rellich uniqueness and source conventions supplied in
COMMON_ACTUAL_OBJECT_001, Green's identity, continuity and normal jump of
the Helmholtz single layer on a smooth wall, and constant-coefficient
interior unique continuation. No contact theorem, intersection regularity,
spectral simplicity, star shape, genus or phase lift enters this proof.

For (a), let R_Gamma lambda=0. The outgoing S_Gamma lambda has zero full
farfield, hence vanishes on connected G. Its continuous trace is zero.
Its restriction v to D solves Lv=0 with zero boundary trace, and elliptic
regularity makes this an ordinary smooth interior Dirichlet eigenfield.
The normal jump, in the same material-outward orientation, is

    partial_nu^+ S_Gamma lambda-partial_nu^- S_Gamma lambda=-lambda.

The exterior derivative is zero, so partial_nu v=lambda. Conversely, for
any such complete eigenfield v, its compact zero extension satisfies

    L(v_ext)=-(partial_nu v) delta_Gamma.

S_Gamma(partial_nu v) satisfies the same distributional equation. Their
difference is an entire homogeneous outgoing field and is zero. Thus the
potential is v in D and zero in G, proving vanishing of its full radiation
transform. This is the complete kernel, not a selected mode expansion.

For (b), part (a) gives a Dirichlet eigenfield v whose normal derivative
vanishes on the indicated open patch. Extend v by zero into the exterior
across a smaller patch. Both value and normal jumps vanish, so the result
is locally a distributional Helmholtz solution and zero on the exterior
half-ball. Interior regularity and unique continuation kill v near the
patch, then throughout connected D. The whole conormal lambda is zero.
This argument works for complex v without identifying its two real phases.

For (c), the ACTUAL complete source has S_Gamma q=p in D and -s in G,
and F=-R_Gamma q in FF4 normalization. If R_Gamma q=0, outgoing Rellich
gives s=0 throughout G, hence U=p. Its zero entire wall trace would give
exp(ik d.x)=0 on Gamma, impossible. No density is freely chosen here.

## Precisely useful component-source consequence

Grant, CONDITIONALLY, E1's geometric conclusion that the filled components
C_{j,a} have Lipschitz boundaries made of own-wall faces A_{j,a} and
opponent exposed faces B_{j,a}, meeting along the stated finite transverse
edges. This is the exact C044-dependent interface, not independently
accepted by G1. Their zero extensions w_{j,a} have

    Lw_{j,a}=mu_{j,a},
    mu_{j,a}=q_j dS|A_{j,a}-q_(3-j) dS|B_{j,a}.

The signs follow from outward normal -nu_j on A and +nu_(3-j) on B,
and Lw=-partial_n U delta_boundary for a compact Dirichlet extension.
Every such complete source, and every finite complex linear combination
of them, is nonradiating: pair Lw with the full family exp(-ik theta.x).

It follows that any proposed cancellation of component sources which
leaves a density lambda on ONE ORIGINAL wall only has the following
constraint: if lambda vanishes on any nonempty open patch of that wall,
then it vanishes entirely. If the claimed residual is c q_j on the whole
wall, it can vanish radiatively only when c=0. These tests retain both
original actual sources before taking the indicated exact cancellation.
They are statements about a computed residual, not permission to delete
the second wall or an uncomputed hidden contribution.

This gives a precise obstruction to a partial single-wall source circuit.
It does not say that the two-wall component sources themselves vanish:
they generally live on TWO surfaces, and the connected-interior argument
used in (b) no longer supplies a route across both source layers.

## Why every filled component must have an own-wall face (conditional)

Here is a small global structural consequence using the same conditional
geometry. Each nonempty C has a nonempty exposed B face by the direct
entrance proof. If it had no open own-wall A face, it could not meet its
own wall at all: every buried own-wall chart supplies an A half-face,
and every allowed transverse boundary chart supplies an A quadrant face.
Thus cl(C) is disjoint from Gamma_j. Its entire boundary then lies on
Gamma_(3-j), locally as an exposed smooth B face. Hence boundary(C) is a
nonempty open AND closed subset of connected Gamma_(3-j), so it is the
whole other wall. The component source would be -q_(3-j) on that whole
wall, which is impossible by (c). Therefore an open A face exists too.
Its q_j and the entrance q_(3-j) each have real rank two on every open
subpatch by DERIVATION_001. No new CB uniqueness coverage is claimed.

The topological steps here are conditional on exactly the local charts
printed above; without the exposed-contact result, tangential contacts
cannot simply be treated as those charts. E2 owns that dependency audit.

## First unpaid global implication

To turn this source rigidity into uniqueness one must actually construct
from the original two-wall component system a nonzero one-wall residual
of the forbidden kind, while proving cancellation of EVERY other source,
including common buried patches and hidden-fluid contributions. Graph
connectedness alone constructs no such residual. The component Green
relations merely certify that their already compact full sources have
zero radiation; repeating them does not produce the required residual.

In particular a difference of sources at a buried coincident patch is
q_1-q_2 as a distributional density, with each q using its own normal.
Opposite normals do not license setting these densities equal or removing
the patch. Equality in E supplies no such buried relation.

## Reproducibility and limitations

Check the single-layer jump sign, the compact interior-extension sign,
and the FF4 identity F=-R q. Then check that any claimed component sum is
supported on one whole original wall before invoking (b). L2 masks are
allowed, but an open zero patch must be demonstrated, not guessed from
an edge or a surface-null set. Handles do not affect connected D and G.
All interior resonances occur in (a), and the full S^2 radiation is used.
There is no numerical approximation, physical counterexample, search,
source perturbation, or verifier request.

Terminal verdict: CHECKPOINT.
