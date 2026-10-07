# Fixed remote-node follow-through for the anchored star

P2 AUTHOR_RESEARCH; 2026-10-04. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE.
Requested gpt-6-astra/ultra, backend UNKNOWN. This is the bounded
follow-through requested by the lead/root, not a new geometry or a
worldwide novelty claim. Classification: OLD_COROLLARY / NEW_APPLICATION.
No independent reviewer or verifier submission is claimed.

## 1. Exact statement and hypotheses

Fix the finite proposal (ii) of P1/SHARED_MODEL_001.md. Its old materials
are D_1^0=A union C and D_2^0=B union C, with closure(A) inside B,
and C a fixed finite collection of disjoint smooth positive-radius torus
nodes disjoint from closure(B). Assume the actual coefficient-one-p
fields of these two old materials have equal complete far fields. This
is a hypothesis about a genuine old anchor, not adoption of a C095
verdict. Write U^0 for their common field on E_0, the connected exterior
of closure(B union C). The two old fields can differ on their other
fluid regions; there is no common field in either material's solid.

For each j fix one finite smooth embedded star K_j as in P1, with buried
ends, separated smooth curves, transverse node attachments and outward
rounded roots. Let D_j,epsilon contain D_j^0, and let all changes from
D_j^0 be confined to C epsilon neighborhoods of K_j and C epsilon
old-wall collars. Tube radii are fixed positive multiples of epsilon;
root rounding stays inside those neighborhoods. Both full boundaries
and both whole exteriors are connected. These are the positive-width
CB materials of genus equal to the number of torus nodes; no SC claim.

Allow independent smooth real ambient diffeomorphisms Psi_j,eta,
identity near one fixed enclosing sphere S_R, with

    ||Psi_j,eta-id||_C2 <= eta_j -> 0.

The actual final material is D_j=Psi_j,eta(D_j,epsilon_j), and its
actual field U_j is the unique original-p, whole-wall-zero solution on
its whole exterior. The all-mode sphere load remains exactly
(partial_r-Lambda_out)p. No input on a root cut is independently chosen.

Conclusion: there exist positive thresholds, depending on this complete
fixed finite anchor and these stars, such that the complete far fields
of D_1 and D_2 differ whenever both epsilon_j and eta_j are sufficiently
small. This includes K_1=K_2 wherever their exterior portions can coincide.
There is no uniformity in node count, distance R, length, separation,
curvature or a varying old anchor. No positive uniform far-field gap is
asserted: both far fields can converge to the same old far field.

## 2. Source-specific input already reconstructed

Section 4 of P_MECHANISM_DERIVATION.md proves, using the full outgoing
fixed-ball form, logarithmic curve cutoffs including node-root collars,
and a compactness proof of the restricted forward inverse, that

    ||U_j composed Psi_j,eta - U_j^0||_H1(B_R)
       <= C (|log epsilon_j|^(-1/2)+eta_j) =: C delta_j.       (2.1)

Fields in this formula are extended by zero only through their OWN
materials. A zero extension is an energy-space device, not a Helmholtz
solution in solid. C068's peripheral-tree result supplies the old
cutoff method; its separated-root hypotheses were not silently applied
to the present central and torus attachments. Equation (2.1) is a
forward estimate for the actual fixed source, not a geometry inverse.

## 3. A nonzero old normal on an accessible remote patch

Choose one torus node. Remove small fixed neighborhoods of the finitely
many attachments of both stars and choose a nonempty open patch Q of
its remaining smooth wall. Shrink a fixed normal collar of Q so that it
misses all other old walls and both curves. Its outward side is in E_0.

The normal derivative of U^0 cannot vanish identically on Q. Otherwise
both its Dirichlet and Neumann data vanish there. Extend by zero across
that patch. Green's formula, with both boundary terms zero, shows that
the extension satisfies the constant-coefficient Helmholtz equation
distributionally in a full small ball. Interior regularity and analytic
continuation make it zero there, then on connected E_0. This contradicts
U^0=p+outgoing at infinity, where p has coefficient one. This particular
zero-extension argument uses BOTH vanishing Cauchy data; it does not
extend an arbitrary exterior field through material.

Thus there is a point q in Q with partial_n U^0(q) nonzero. Fix a unit
complex alpha, a smaller patch and a fixed collar so that

    Re(alpha partial_r U^0) >= 3c > 0                       (3.1)

on its closed outward half-collar. Here r is the old outward normal
coordinate. All choices precede epsilon_j,eta_j -> 0. In particular the
collar has fixed positive clearance from every root and stem.

## 4. Actual C1 boundary upgrade with only C2 smallness

On this fixed old fluid collar O, the reference D_j,epsilon_j boundary
is exactly the old node wall. Set v_j=U_j composed Psi_j,eta and
w_j=v_j-U^0 on O. Both v_j and U^0 have zero trace on the same old wall.
The true homogeneous Helmholtz equation, pulled back by Psi, is

    div(A_j grad v_j)+k^2 J_j v_j=0,
    A_j=det(DPsi) DPsi^(-1) DPsi^(-T), J_j=det(DPsi).

In these physical old coordinates A_0=I,J_0=1, and C2 smallness gives
||A_j-I||_C1+||J_j-1||_C1 <= C eta_j. The A_j are real symmetric,
uniformly elliptic, with uniformly bounded Lipschitz norms. Therefore

    div(A_j grad w_j)+k^2 J_j w_j = F_j,
    F_j=div((I-A_j)grad U^0)+k^2(1-J_j)U^0,                 (4.1)
    ||F_j||_L4(O) <= C eta_j.

The last inequality expands the divergence: it uses first derivatives
of A_j and the bounded first and second derivatives of the fixed smooth
U^0. It is not an estimate of a divergence-form datum merely in W^-1,4.

For precision, the local elliptic estimate used here is the following
ordinary Dirichlet regularity fact. On a FIXED C1,1 wall patch in R^3,
let O' be a smaller half-neighborhood compactly contained in O away
from its artificial faces. If A is real uniformly elliptic with a
bounded W1,infinity norm, c is bounded, u is a weak H1 solution of
div(A grad u)+cu=F with zero trace on the wall, and F,u belong to Lp(O),
1<p<infinity, then u belongs to W2,p(O') and

    ||u||_W2,p(O') <= C (||F||_Lp(O)+||u||_Lp(O)).          (4.2)

The constant depends on p, the two fixed neighborhoods, wall C1,1
charts, ellipticity, the W1,infinity bound of A and the bound of c.
It does not depend on a global exterior inverse or distant thin roots.
Complex u is treated by its two real components. To recall the local
proof mechanism: flatten the fixed wall, write the Lipschitz divergence
operator in nondivergence form with bounded first-order coefficients,
freeze its leading matrix on small balls/half-balls, and absorb its
oscillation in the constant-coefficient Dirichlet W2,p estimate.
The latter is the half-space Laplacian estimate after a linear change
preserving the boundary, odd reflection, and the Lp boundedness of the
second-derivative Newton kernels. Cutoffs and
||grad u||_Lp <= tau||D2u||_Lp+C_tau||u||_Lp absorb first-order terms.
Localization on finitely many fixed charts yields (4.2). Weak H1
solutions are obtained by approximation, first the tangential
difference-quotient H2 estimate and then the same localized estimate;
no boundary condition is imposed at the artificial faces. These are
standard local elliptic/Sobolev foundations, stated here with all
uniformity hypotheses, not a new moving-obstacle regularity theorem.

Use p=4 (3<4<6), c=k^2 J_j. By (2.1) and the fixed-domain embedding
H1(O) into L6(O), ||w_j||_L4(O) <= C delta_j. All hypotheses of (4.2)
hold with constants independent of epsilon_j,eta_j. Hence

    ||w_j||_W2,4(O') <= C delta_j,
    ||v_j-U^0||_C1(O') <= C delta_j -> 0.                  (4.3)

The last implication uses the three-dimensional W2,4 embedding into
C1,alpha on a smaller closed half-chart (any 0<alpha<1/4 suffices).
Thus no uniform C3 or C4 bound on Psi is required for (4.3).

There is also a fully local-source version under the narrower uniform
smooth-profile hypothesis: require Psi -> id in C4 on this collar.
C073 section 2's reproduced tangential-difference-quotient proof gives
uniform H3 boundary bounds; compact embedding into C1 and (2.1) identify
the sole possible limit as U^0. This proves the same convergence for
that subclass without using the Lp regularity formulation (4.2).
Neither route asserts C1 convergence at a shrinking root or stem wall.

## 5. Graphs, access and valid fluid segments

For small eta_j the moved old node patch is a graph r=h_j(y) in the
fixed old normal chart, with h_j -> 0 in C2. A slightly smaller fixed
cylinder contains no other part of either material. Each material lies
below its own graph. The pullback (4.3), the chain rule, and Psi -> id
in C2 imply

    Re(alpha partial_r U_j) >= c > 0                     (5.1)

on a fixed-height actual fluid collar above its graph. One may identify
these collars using (y,s) -> X(y,h_j(y)+s). Its composition with Psi^-1
is a uniformly bounded chart of the old fluid collar tending to X(y,s).
To identify limits, apply these compositions to v_j-U^0, whose C1 norm
is already small, and to the single fixed smooth U^0. No translation
operator-norm continuity on the H1 unit ball is assumed.

The local common fluid above max(h_1,h_2) belongs to the UNBOUNDED
common exterior E. Indeed join every point in a smaller such cylinder
vertically to a fixed height above both graphs, then horizontally to
a fixed top point. In E_0 choose a compact path from that point to the
obstacle-free outer collar, avoiding the two finite curves. Such a
path exists: perturb a finite polygonal path within its open-fluid
clearance to avoid the finite one-dimensional smooth arcs in R^3.
The resulting compact path has positive distance from both old solids
and both curves. For sufficiently small parameters it still avoids
both actual materials; then continue to infinity. No point of this
path is obtained by evaluating a field in solid.

If h_1(y)<h_2(y), the entire segment between these graphs is in the
actual fluid of D_1 apart from its lower endpoint on its own zero wall.
There is no stem, second sheet or other wall in this cylinder. Its upper
endpoint is approached from the just-proved accessible common fluid.
The reverse inequality has the corresponding D_2 fluid segment.

## 6. Equal data would force identical connected materials

Suppose the complete complex far fields agree. Full outgoing harmonic
uniqueness and continuation give U_1=U_2 on E. If h_1<h_2 at some y,
U_1 is zero at the lower endpoint by its own boundary condition, and
at the upper endpoint by continuity from E and the whole zero trace
of U_2. But (5.1) gives

    Re(alpha[U_1(y,h_2)-U_1(y,h_1)])
       = integral_(h_1)^(h_2) Re(alpha partial_r U_1) dr
       >= c(h_2-h_1)>0,

a contradiction. Interchanging j excludes h_2<h_1. Thus the graphs
coincide on an open patch, with the same material side, exposed to E.

Apply exactly assertion 2 of C033 EXPOSED_COMPONENT_COMPLETE.md:
for two bounded smooth one-sided obstacles with connected own exteriors,
actual whole-wall-zero fields for the same coefficient-one p, and equal
complete far fields, any common exposed open boundary patch propagates
to entire common connected boundary components with equal orientation.
Its full finite-order/contact/propagation proof has been read. Both
boundaries here are connected by P1's finite star construction, so the
entire oriented boundaries agree and D_1=D_2. Regular bounded materials
with the same oriented boundary have the same membership on every
complementary component, starting from the exterior where both are absent.

This equality is impossible. The nonempty open set B minus closure(A)
contains a fixed closed ball Q_* avoiding C and K_1: finitely many curves
have empty interior. Shrink Q_* to have positive clearance from these
sets and from partial B. For small epsilon_1,eta_1 it is outside D_1;
for small eta_2 it lies inside Psi_2(B), hence inside D_2. This is a
geometric distinctness witness, not a solid-field evaluation.

## 7. Scope, provenance and first open arrow

This closes proposal (ii) inside the stated uniformly anchored small
node-change class, including coincident/shared centerlines. It is
stronger there than the earlier separated-stem and cylindrical tests.
It combines the C068 capacity/forward-stability method, the C073 fixed
wall-patch regularity mechanism, and the old C033 exposed-component
rigidity through the lead's NEAR_COMMON_WALL_SCREEN_001.md. It does not
provide a new inverse, degree, actual same-data pair or general CB/SC
uniqueness theorem. C096's proper-nesting plus existing-common-wall
obstruction and C106's named radial-web/torus tests are comparisons,
not premises of this proof.

First unproved arrow for the remaining shared-model correction route:
finite real node/root/whole-wall replacements outside this C2-small
anchored class -> distinct actual connected whole-exterior materials
with exactly equal full original-p far fields (or an exclusion covering
all such replacements). No such control or general exclusion is proved.
No further discovery is undertaken here. The earlier cylinder artifact
is preserved as unsubmitted author work and is not a dependency.

Reproduction: read P1's model, P2 section 4 with all-mode load, the exact
C068 req2b foundation, C073 section 2 and appended foundations, the full
C033 proof, and the lead screen; check (4.1)--(4.3), fixed-clearance access
and Q_* as above. There is no numeric scan, selected mode cutoff,
new floating computation, solver execution or formal verification.
