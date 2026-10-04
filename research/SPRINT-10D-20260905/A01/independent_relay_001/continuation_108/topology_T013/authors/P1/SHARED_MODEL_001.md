# P1/P2 shared model 001 — C095 anchor with actual material stems

Author P1, initial independent specification, 2026-10-04. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra / ultra; execution backend UNKNOWN. Same Goal reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, predecessor T012. This is a research model, not an existence or acceptance claim. Please retain this object for P2's feedback derivation; revisions will be additive.

## Exact old anchor and evidence scope

Use C095 commit d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5, manifest-bound `inputs/c108/C095/manuscript/sections/central.tex`, `physical_realization.tex`, `parameter_order.tex`, and `appendices/infinite_inverse.tex`. The normalized presentation uses k=1,d=e3; physical coordinates are x=k^{-1}Oy. No physical variation of k,d or the coefficient-one p is allowed.

At an old candidate root (whose entire proof is not being reaccepted here), A=A(g,lambda) is strictly inside B=B(g,lambda), g=q_lambda+v, q_lambda=(1-t)q0(lambda)+t p, c=0, w is outgoing on the entire exterior of A, and U^0=p+w+S_C[p+w]. C is the fixed finite disjoint union of positive-radius physical tori from C095. Its circles are

gamma_l(phi)=(R_l sin(beta_l) cos(phi), R_l sin(beta_l) sin(phi), -R_l cos(beta_l)),

and its meridian disk radius h_l>0. R_l is finite, after count, h_l and phase multiplicities have been fixed. Original materials A union C and B union C are disconnected. The old zero identities apply to their complete walls, not to any stem wall.

## One concrete finite connected design class

Write H_1=A,H_2=B. For each j, connect H_j to each of the N old torus nodes by N embedded smooth arcs e_{jl}; the abstract graph is the star tree, and every edge has positive radius epsilon_{jl}. Each arc starts at an interior point within a small normal collar of H_j at azimuth theta_l and ends inside a small collar of C_l at azimuth theta_l. The theta_l are distinct in (0,2pi). No additional graph vertices or unattached end caps are implicit.

Here is a finite coordinate prescription rather than a graph alone. In the half-plane phi=theta_l use cylindrical coordinates (r,z). Start with an interior point just behind the central boundary's equatorial point, followed by its outward normal segment. End with an inward normal segment through the innermost torus meridian point (R_l sin beta_l-h_l,-R_l cos beta_l), extending into its disk. Between them use a finite polygon (r_{jl,s},z_{jl,s}) with r>0, avoiding the central half-disk and every other torus meridian disk. Such a polygon can be taken in the unbounded complement of the finite disjoint disks, with finitely many detours around their closed delta-neighborhoods. Its exact vertices are finite real geometric unknowns, constrained by strict distance inequalities. Round each corner inside a disjoint ball of radius delta_{jl,s}, smaller than one tenth of its distance to all forbidden disks, by a fixed C-infinity regular arc tangent to the incident segments. Require r>=r_min>0 away from the embedded central endpoints. Distinct azimuth half-planes then have disjoint compact arc interiors; choose epsilon_{jl} less than one tenth of the minimum inter-arc distance, curve reach, forbidden-node distance and r_min. These are positive finite quantities, not limits or fitted near-roots.

Form the union of H_j, the C_l, and the epsilon_{jl} tubular neighborhoods of these arcs. Both tubular endpoint hemispheres lie strictly inside their intended solid node and are not exposed walls. At each transverse node/tube join, replace the two intersecting boundary sheets by one fixed smooth outward rounding in a collar strictly smaller than the local separation budget. Equivalently round the quadrant in simultaneous signed-distance coordinates, agreeing exactly with each old sheet outside the collar. The resulting material D_j has: central wall outside root disks; node walls outside root disks; cylinder sidewalls; and every joining collar. There are no physical seams at a later analytical cut. The rounded collars themselves are zero walls. If an endpoint is not buried, its entire cap must instead be included as a physical zero wall; such endpoints are excluded in this model.

The material is a regular neighborhood of a central ball vertex, N solid-torus nodes and the attaching tree. No linking or knotting is needed in the azimuth prescription. The exterior is connected and the complete boundary is connected; its genus is N. This is CB, not SC. Attaching disks along a tree joins boundary components but does not remove the N torus handles. No calculation uses the field of one device inside the other device's solid.

Finite geometric unknowns are the old lambda and old finite torus phase distances, the arc vertices, corner radii, positive tube radii and collar profiles' finite scales. All further allowed wall corrections are real functions on complete physical boundaries; these are infinite-dimensional unknowns, not a finite-mode substitute.

## Only two proposals to compare

(i) Retain the central SECTION and the old common C node walls outside the collars, adding the above stems. This proposal pays the shared exposed C patch and must meet the extra new-wall zeros. It has no permission to omit roots/collars. A strict old C patch on connected analytic-compatible boundaries can trigger C033 under its exact hypotheses; P1 will not spend the role reproving that result. More basically the whole old input neighborhood is no longer free of added material, and a finite azimuthal stem is nonaxisymmetric. Neither the X_L input nor the invariant-sector torus inverse automatically survives.

(ii) Use the same star-centerline construction, but include the whole central root regions as part of a new local physical domain. Individually perturb each remote node and every other exposed old wall for each j. A permitted simple node reference change is a distinct nonzero whole torus translation plus a sufficiently small real normal function; impose explicitly that the two devices share no open exposed wall patch. Translation alone is not asserted sufficient for matching. All nonaxisymmetric modes are retained. Old C095 is an anchor at zero connection only, not a theorem for this new domain.

## Two actual coefficient-one-plane problems

For j=1,2 and G_j=R^3 minus closure(D_j), solve

(Delta+1)U_j=0 on all of G_j, U_j=0 on all of partial D_j, U_j=p+s_j, s_j outgoing, p=e^{ix3}.

All central, tube-side, root, torus, rounding and any exposed cap walls carry this same zero trace. Hidden but connected fluid remains in G_j. The target is the full complex far-field identity s_1^infty=s_2^infty, with distinct D_j; it is not equality of two approximate local illuminations.

## Genuine fluid-only analytical interfaces

Choose one finite radius L0 beyond both central walls and all central collars, below the minimum remote-node distance, transversely crossing only the straight portions of stems (modify the finite polygons to ensure transversality). Let Omega_j=B_{L0} minus closure(D_j). Its artificial interface is

Sigma_j=partial B_{L0} intersect G_j,

the sphere with material cross-section disks removed. Its edges terminate on tube sidewalls; these are fluid/zero-wall junctions of the domain split, not new physical sources. The complementary physical domain is G_j minus closure(B_{L0}). A stem cross-section disk is material, never a port. U_j and its conormal match across every point of Sigma_j with opposite outward normals. A convenient full trace formulation uses H^{1/2}_{00}(Sigma_j) and its dual, or the complete Cauchy relation if an interior Dirichlet resonance occurs; do not silently invert at resonance. P2 should fix the precise endpoint trace convention.

The two Sigma_j generally differ. For comparing external fields without evaluating inside solids, use a common sphere S_* enclosing both entire finite materials. Full total-field Cauchy data there satisfy (partial_r-Lambda_out)U_j=(partial_r-Lambda_out)p. Equality of complete outgoing Dirichlet data on S_* is equivalent to equality of complete far fields. No artificial incident field on Sigma_j is independently selectable.

## First nonautomatic issues for P1 and P2

P1: derive an actual original-p root/new-wall response (or a precise failure) on this local domain with all modes and real shape controls; justify any replacement of C095's whole-ball axisymmetric analytic SECTION. For a connector from A to a remote node, the initial positive-length segment necessarily lies in the old real central neighborhood. This geometric entry alone does not prove replacement models impossible.

P2: jointly determine both local Cauchy pairs and both remote responses from the same original p on the whole exteriors, including stem/node interactions, and retain complete S_* matching. The old estimate S_C[w]=O(R^{-1}) on a fixed complex ball cannot be quoted for a stem starting near a central wall. Please return the first genuinely new control or exact incompatibility beyond the complete domain-decomposition relation.

Selection is deliberately pending P2's input. No inverse, field-smallness estimate, degree inheritance or actual root has been assumed.
