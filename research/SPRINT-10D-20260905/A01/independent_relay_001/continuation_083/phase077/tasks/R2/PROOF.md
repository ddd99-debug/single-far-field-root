# R2 complete scoped argument: boundary closure and attached separator test

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Author research, not service verification. The original alternatives remain unresolved.

## 1. Objects and exact dependency boundary

The original k>0, d, unit incident plane, all wall components, and connected individual exteriors are retained. For a HYPOTHETICAL original same-data pair write G_j=R3\closure(D_j), E for the unbounded component of G_1 intersect G_2, and H for a bounded connected component. U_j denotes the actual total on G_j. Only U_1=U_2 on E is inherited.

A candidate A below is bounded, open, one-sided C-infinity, with connected exterior G_A. Unless stated separately, it is not assumed to have the original far field. Thus the topology assertions cannot accidentally assume the desired PDE conclusion.

The complete staged C033_P.md was read. Its Section2 separation facts are reused: every connected boundary component of an admissible obstacle bounds exactly one connected component of its material; this boundary is connected, and different material-component closures are disjoint and positively separated. Its proof uses smooth Jordan separation and connectedness of the exterior; in particular it does NOT assume a component is a ball. There are finitely many components: connected components of a compact manifold are open, and their cover has a finite subcover. A connected smooth compact surface has a connected exterior tubular collar.

C033's exposed-contact theorem and the exact A4_PROOF_REPAIRED enlargement/collar theorem are reused, not re-proved. In particular A4 requires D_j subset A AND E subset G_A. The latter condition alone is not sufficient.

The old phase045/S(A), with COMPLETE proof in phase045/P Sections2--5, was read after the lead identified the duplicate. Exact statement used: if an embedded C-infinity hypersurface M lies in the zero set of a real-analytic function nonzero as a germ at each point, then M is real analytic, including critical zeros. That proof supplies analytic preparation, one-variable finite-root continuation, and a Baire/polynomial-estimate convergence argument. The classical result is not new here. Primary contextual source actually downloaded/extracted/read: J. Lebl, *Levi-flat hypersurfaces with real analytic boundary*, paper_id=Lebl-0710.3801, arXiv:0710.3801v3, Section2 Theorem2.1 and proofs of Theorems2.1--2.2/Lemmas2.4--2.6. Its stronger exact statement is: a C-infinity submanifold Y contained in a subanalytic S of the same dimension is real analytic. Neither Levi-flatness nor a regular-value hypothesis is imported into the present application; the old self-contained hypersurface proof is sufficient.

## 2. Floating complete boundary components cannot separate retained H-fluid

**Lemma.** Let H be any connected open subset of R3 and A be an admissible smooth obstacle as above. Suppose every connected component Sigma of boundary(A) meeting H is contained in H. If H intersect G_A is nonempty, it is path connected.

**Proof.** Take a,b in H intersect G_A. An open connected subset of Euclidean space is polygonally connected: the points reachable from a by finite polygonal paths in H form an open and relatively closed subset. Choose such a path to b. Its image is compact in H. Perturb it slightly, fixing endpoints, to a piecewise smooth path transverse to each of the finitely many compact smooth boundary components of A. Small perturbations stay in H. One can make the perturbation in finitely many boundary charts by the regular-value theorem, with corner points chosen off the walls. The inverse image of each wall is a compact discrete subset of a compact parameter interval, hence finite.

Every boundary crossed by this path meets H and therefore, by hypothesis and compactness, has a positive-distance tubular neighborhood inside H. The C033 component/separation facts provide, for each such boundary Sigma, a connected exterior collar Sigma times (0,epsilon), entirely in G_A. Choose the finitely many collars disjoint and avoid every other material component; positive separation permits this.

Whenever the path enters a material component and then exits, replace that entire excursion, including small exterior endpoint pieces, by a path in this component's connected exterior collar. The excursion endpoints belong to the SAME connected boundary component: C033 identifies that material component with its bounded solid and gives it one connected boundary. Each replacement stays in H intersect G_A and meets no other material component. There are only finitely many crossing intervals, so finitely many replacements give a path from a to b in H intersect G_A. QED.

The material bounded by Sigma need NOT itself be contained in H. It may surround holes outside H; only the full exterior collar is used. This avoids silently assuming H is simply connected or that Sigma bounds a ball in H.

**Corollary (intrinsic candidate attachment requirement).** If H intersect G_A has at least two components, then some COMPLETE connected component Sigma of boundary(A) meets both H and R3\H. Since Sigma is connected, it meets boundary(H). Consequently a smooth separator that actually separates two retained H-fluid regions must close outside H or attach to the original walls forming boundary(H). A compact floating wall system cannot do this while preserving a connected GLOBAL exterior.

This is intrinsic to every admissible candidate A and H; no PDE ansatz occurs. It is NOT a restriction that every original hypothetical pair must already violate, nor a reduction of every such pair to a separator construction.

## 3. Zero-face purity, and physical boundary labels

**Lemma (new application of old analytic-root fact).** Let U_1,U_2 be nontrivial complex Helmholtz fields on connected open H. Let S be a connected embedded C-infinity surface WITHOUT boundary as a submanifold of H; S need not be closed or compact in H. If at every point of S at least one U_j is zero, then S is real analytic and one fixed U_j vanishes on all of S.

**Proof.** Q=|U_1|^2 |U_2|^2 is real analytic on H. It is nonzero as a germ at every point: if Q vanished on a ball, the two closed zero sets would cover that ball; a finite closed cover has a member with interior (or use that each nontrivial analytic zero set has empty interior), making one field vanish on an open set and then on connected H. This is impossible. Apply phase045's exact hypersurface result to Q and S. The restrictions f_j=|U_j|^2 to connected analytic S are analytic and satisfy f_1 f_2=0. If f_1 is not identically zero, it is nonzero on a nonempty relatively open subset. There f_2=0, and analytic identity propagation on connected S makes f_2 identically zero. QED.

In particular every connected component of boundary(A) intersect H, regarded as an OPEN surface subset, has one zero-field label whenever its points are selected from the two original zero sets. Critical points of either field do not permit a smooth label switch. Both fields may vanish everywhere on the surface; that exception is retained. The lemma does not assert that their normal derivatives agree there.

For an ACTUAL field F on G_A, there is also a topological incidence map: each connected component S of boundary(A) intersect H is incident on its exterior side to only one connected component C of G_A intersect H. A sufficiently small exterior half-chart supplies C; overlapping half-charts agree, so this label is locally constant on connected S. If F=U_j on an open fluid set in C, continuation makes F=U_j on C. If U_1 differs from U_2 on H, two different branch labels cannot occur on the same C. This last continuation is an old tool; its implication for how the whole boundary must close is the relevant application.

These statements apply inside H, where both original fields genuinely exist on FULL neighborhoods. At boundary(H), one field may lose its domain. Analytic purity does NOT manufacture continuation through its old material.

## 4. An exact attached geometry that escapes the floating hypothesis

The remainder of this section is an AUXILIARY GEOMETRY test. The original same-data condition for these explicit shapes is NOT established or asserted.

Use rho^2=x^2+y^2, r^2=rho^2+z^2, b=4 sqrt(5), and the old A4 geometry

    D_-={(r^2-4)^2-bz-1<0},
    D_+={(r^2-4)^2+bz-1<0}.

The staged A4 Section7 already proves these are bounded one-sided smooth obstacles with connected individual exteriors. Reuse that proof. Their common exterior consists precisely of

    H={r^2<4-sqrt(1+b|z|)},
    E={r^2>4+sqrt(1+b|z|)}.

Indeed simultaneous strict positivity is (r^2-4)^2>1+b|z|. The inner set is connected: its horizontal cross-sections are disks rho^2<a(t), t=|z|, where a(t)=4-t^2-sqrt(1+bt) strictly decreases from3 to0 at one positive zeta. The outer set is connected along rays. For a fixed directional absolute z-coordinate mu, the function f(s)=s^2-4-sqrt(1+b mu s) is strictly convex, starts negative, and tends to infinity. Its positive set is one final ray interval. Thus all outer points connect to infinity. H and E are separated by the original material.

Define the NEW material candidate

    A={rho^2/5+9z^2<1}.

It is a bounded connected positive-volume real-analytic one-sided solid. Its gradient never vanishes on its boundary. Its exterior is connected: radial outward motion from any exterior point stays exterior and reaches a common large sphere. Its complete boundary is the single ellipsoid. This fixes all closure and smoothness requirements, without rounding a nodal set.

**Common-solid containment.** For a point in closure(D_-) intersect closure(D_+), t=|z| satisfies 0<=bt<=1 and

    rho^2 <= 4+sqrt(1-bt)-t^2.

Set s=sqrt(1-bt), so t^2=(1-s^2)^2/80. The exact identity

    1-s-44t^2
      =(1-s)[47/135+(11/20)(s-1/3)^2(s+5/3)] >=0

gives rho^2+45t^2<=5. Thus the closed common solid lies in closure(A), with strict containment away from its outer equatorial circle. The OPEN common solid lies in A. This preserves all old common material; the construction does not ask for an original field inside both solids.

**E preservation and non-diagonality.** Every point of closure(A) has r^2<=5, while E has r^2>5. Hence E subset G_A. The origin belongs to A but is in H, so A differs from both old obstacles. The points (0,0,2) and (0,0,-2) belong respectively to D_-\closure(A) and D_+\closure(A). Therefore neither D_- nor D_+ is contained in A. The old E-preserving ENLARGEMENT theorem has a false antecedent, precisely the containment, in this test.

**Exactly two retained H components.** At z=0, H has rho^2<3 and is swallowed by A. At z=1/2 the axis is in H and outside closure(A), as is its reflected point. For 0<t<1/3, a retained cross-section is the annulus

    5-45t^2 < rho^2 < a(t).

It is nonempty exactly when B(t)=44t^2-1-sqrt(1+bt)>0. B is strictly convex, B(0)=-2, B'(0)<0, and B(1/3)>17/9>0 because b<9. It has exactly one positive zero tau in (0,1/3). For tau<t<=1/3 the annuli (a punctured disk at the endpoint) connect continuously; for 1/3<t<zeta the sections are disks. Their union is path connected: use a continuous positive intermediate radius between the lower and upper bounds, then join within each annulus/disk. Reflection proves the lower union is connected. Thus H intersect G_A has exactly two components C_+, C_- distinguished by the sign of z.

The surface boundary(A) intersect H likewise has exactly two caps |z|>tau, ending at the top/bottom poles. Its complete boundary joins those caps through the band outside H. The cap attachment circles lie on boundary(H) at z=+/-tau. This explicitly meets the intrinsic attachment requirement of Section2. Global fluid goes around the ellipsoid, through E, and is connected.

## 5. Complete conditional PDE operation on that attached geometry

Now add an explicitly HYPOTHETICAL premise: these two specified D_-,D_+ have actual original U_-,U_+ with the same full far field. This premise is neither proved nor claimed consistent with all other historical exclusions. The following implication is nevertheless an exact test of the proposed operation.

For z>=0, closure(D_+) is contained in closure(D_-); its points lie in the closed common solid and hence closure(A). Thus G_A intersect {z>=0} is contained in G_+. Similarly G_A intersect {z<=0} is contained in G_-. Define

    F=U_+ on G_A intersect {z>0},
    F=U_- on G_A intersect {z<0}.

At any fluid point with z=0 one has rho^2>5, so a whole neighborhood belongs to E and U_+=U_-. The two definitions therefore glue on true OPEN overlaps, not across a value-only artificial seam. F solves (Delta+k^2)F=0 everywhere on G_A. Outside a large ball it is the common total field, so F has the exact original unit incident plane and outgoing scattered part, with the original full far field. Both C_+ and C_- survive; neither is incorrectly assigned equal original fields.

The complete candidate Dirichlet residual is now fixed, not unnamed:

    g(q)=U_+(q) on boundary(A), z>0;
    g(q)=U_-(q) on boundary(A), z<0;
    g(q)=0 on the equatorial circle z=0, rho^2=5.

Both traces are on true domains away from the equator. At the equator all jets of smooth own-wall extensions of U_+,U_- agree: approach from the open E where the fields agree. Thus g is C-infinity across that seam. The glued field has locally bounded derivatives up to each side; the matching jets supply the smooth boundary value (equivalently standard smooth Dirichlet regularity applies to its locally H1 solution).

If and only if g vanishes on the whole ellipsoid, F is the actual sound-soft solution for A, by exterior uniqueness. In that conditional case A is a THIRD distinct same-data member, with the origin as a difference witness. This does NOT construct a counterpair: the input same-data pair and the full identity g=0 remain unsupported for these explicit shapes. The operation does prove that attached positive-volume material plus old-material removal can pass complete geometry, true-domain PDE gluing, incidence, and radiation checks without fluid seam sources. It isolates the missing condition as a particular complete boundary response, not a missing smooth-wall construction.

If g=0, zero extension of F into A retains the complete source (partial_nu_A F)dS_boundary(A). The normal derivatives on its two hemispheres are inherited from U_+,U_- respectively; no Neumann equality across the material is imposed. Original sources in removed material are not kept as artificial fluid sources: the field there is the OTHER true field. No original source is simply deleted while keeping an inconsistent field.

## 6. Contact test and exact critical hostile model

At q on the equatorial circle choose Cartesian local directions X=outward radial, Y=tangent to the circle, Z=z. The two old tangent zero planes are X+Z=0 and X-Z=0; the ellipsoid tangent plane is X=0. Original outward-normal angle is pi/2; each old/ellipsoid angle is pi/4. All rational-angle necessities from C033 pass. The other cap attachment circles are not asserted to be exposed for either new pair.

If the common jet at q has degree2, its homogeneous polynomial is c(X^2-Z^2), c nonzero: a quadratic vanishing on both old planes must have these two linear factors. On the ellipsoid, X=O(Y^2+Z^2), so the leading trace is -c Z^2. Hence g cannot vanish. More generally degree3 is also impossible for a zero candidate: imposing all three zero planes forces divisibility by X(X^2-Z^2), whose Laplacian is 4X, so it is not a nonzero harmonic cubic. Thus a zero candidate requires common vanishing order at least4 at EVERY equatorial point.

It is false that finite order alone excludes the third plane. For alpha=k/sqrt(5), the EXACT entire real solution

    v(X,Y,Z)=sin(2alpha X)sin(alpha Z)
              -sin(alpha X)sin(2alpha Z)

satisfies (Delta+k^2)v=0 because both modes have squared frequency 5alpha^2. It vanishes on X=0, Z=0, X=Z and X=-Z, and has nonzero degree4 leading term -alpha^4 XZ(X^2-Z^2). That polynomial is harmonic. This is a LOCAL AUXILIARY STANDING WAVE, with no physical incidence or radiation assertion. It refutes a proposed finite-jet no-third-plane shortcut, but not an exclusion using complete global fields or curvature at later orders. This distinction prevents counting an already excluded explicit physical family as new evidence.

## 7. Attempts retained and precise open implication

1. Attempt to infer global disconnection from H disconnection: defeated by the exact ellipsoid and its connected exterior.
2. Attempt to apply the old collar theorem using E preservation alone: invalid because neither old obstacle is contained in A; exact difference witnesses above identify the missing hypothesis.
3. An earlier trial ellipsoid rho^2/4+16z^2<1 also splits H but exposes fluid inside the old COMMON solid near its equator. It cannot be filled everywhere by either old true field. This trial is rejected; enlarging its horizontal semiaxis and using rho^2/5+9z^2<1 repairs the domain-cover defect by the exact containment identity. No fabricated PDE field is attached to the failed trial.
4. Attempt to eliminate the repaired ellipsoid by a third tangent zero plane: quadratic and cubic jets obstruct it, but the exact degree4 Helmholtz example defeats the blanket extension.
5. Analytic zero-face purity does not cross boundary(H) automatically. There the full-neighborhood premise of the old analytic-root theorem can fail; phase045 contains an exact local countertest to that transfer.

The first open arrow toward a new ORIGINAL physical construction or obstruction is: determine whether an arbitrary hypothetical original pair admits, or intrinsically forbids, an ATTACHED complete candidate wall with the required whole physical Dirichlet response after old-material removal. The exact ellipsoid operation exhibits a legitimate geometry/PDE mechanism but no reduction of arbitrary pairs to its geometry. Its extra g=0 condition is a construction requirement, not a known consequence of the original pair premise.

## 8. Reproduction

Read the exact staged C033_P.md and A4_PROOF_REPAIRED.md scopes, and phase045/P Sections2--5. Run exact_test.py with the installed authorized interpreter. It checks the containment polynomial identity, the rational positivity certificate, degree2/3/4 contact polynomials, and exact mode frequencies. These are exact algebraic checks supporting the written proofs; they are not numerical scattering or a physical equality certificate. stdout and JSON are retained. No installation, verifier, model child, Git, Goal or service manipulation was used.

## Final scoped statement

For every admissible smooth candidate A and connected hidden common-fluid H, disconnecting H intersect G_A forces a complete connected candidate boundary component to meet both H and its complement. Under the additional zero-selection hypothesis, every connected smooth new face inside H is analytic and has one original field vanishing on all of it, even at critical zeros. These constraints are compatible with attached positive-volume geometry: the explicit repaired ellipsoid above has a complete smooth wall, preserves E and the old common solid, splits H into exactly two components, and has connected global exterior. For hypothetical same-data fields on the specified old geometry it admits the exact source-free conditional field F above, with a completely specified residual g. A nonzero quadratic or cubic common contact jet prevents g=0; finite-order contact alone does not. No original full-class theorem or exact physical counterpair follows.
