# B003 — what the complete geometry does and does not obstruct

AUTHOR_RESEARCH. This is a scope test tied to the SAME B001 original-boundary cells. It is not a source-only repair or a global-field construction.

## An exact overlap cycle

For B001 the common material is

    O={u^2+|t|<c}.

Since |t|<c<1, azimuth is a global S1 coordinate on O. In the (u,t) variables, u^2+|t|<c is a bounded convex disk. Thus O is a solid torus with a piecewise smooth boundary, although EACH original material is a smooth 3-ball. Its core is the equatorial circle r=R,t=0.

The common hidden fluid is the inside component of the filled union. In the joint true-fluid domain G_+ union G_-=R3\closure O, a loop can travel from E to H through the north cap in G_-, then from H to E through the south cap in G_+. It links the above core once. More explicitly, at a fixed azimuth take

    u=(3/4) cos(theta),  t=(3/4) sin(theta),  0<=theta<=2pi.

The radius R+au stays positive, and u^2+|t|>=9/16>c, so this loop avoids O. Near theta=0 it lies in E; near theta=pi in H; near theta=pi/2 it lies in A_{+-}; near theta=3pi/2 it lies in A_{-+}. Its meridional disk crosses the core once. The linking number cannot change under a contraction disjoint from that core, hence this loop is noncontractible in the joint true fluid.

Whole-boundary connectedness, and even ball topology for each original material, therefore do not supply a simply connected joint continuation domain. This is stronger than merely drawing a disconnected overlap; it identifies the explicit cycle through the legal discrepancy paths.

## The precise continuation failure

U_- is an actual solution along the north path E-to-H. U_+ is an actual solution along the south path E-to-H. Exposed equality identifies their germs in E. It does not identify the two transported germs in H unless one proves a common continuation on the necessary overlap. There is no single field already assigned to the full loop.

Two different shortcuts fail:

1. Monodromy uniqueness cannot be invoked from individual exterior connectedness or whole-wall connectedness. The displayed joint domain has a noncontractible loop, and, more fundamentally, a global continuation through it has not been established.
2. Merely asking that the joint domain be simply connected would still require legal analytic continuation along every path before applying a monodromy theorem. Smooth boundary jets or mathematical zero extension do not establish such continuation through material.

No multivalued auxiliary Helmholtz field is substituted for either actual U_j. A free layer or Huygens-cut field could test a weakened PDE-only assertion, but would leave the whole original Dirichlet walls unpaid. Such a source-only construction is not pursued as a CB mechanism.

## What the original source actually requires next

B002 retains the exact physical completion obligation: the two bounded true-fluid domains Omega_j, each including H, must admit whole Dirichlet eigenfields whose complete aperture normals equal the SAME actual q_K[p]. Each completed field would then be the original forward solution, without imposing equality in H. This is a constructive alternative formulation, not its solution.

For the explicit B001 dimensions the full kernels are zero by the proved size estimate, so the original source cannot complete the pair. That actual rejection is separate from the topology-only failure and from the possible hidden-angle contradiction conditional on hidden equality.

First unsupported arrow for the general task: whole-boundary topology plus the one actual p would need to force an additional source-specific relation between these legal completions (or construct both of them). Neither the exposed finite jets nor the loop topology supplies that relation. No claim of truth or falsehood of the general arrow follows.

Dependencies and reproduction: the explicit coordinates and ball topology from B001; the direct meridional linking calculation above; full source/kernel criterion and exact rejection from B002. No external paper result, numerical computation, new source, perturbation, field-through-solid continuation, or whole-corpus novelty premise is used.
