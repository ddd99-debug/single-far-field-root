# B002 — full physical completion through the hidden cell, and an exact rejection

AUTHOR_RESEARCH. This calculation follows M001 but does not try to transport a zero collar along the wall. It gives an exact alternative completion test on the B001 geometry and actually evaluates its first spectral obstruction. The interface is standard, and the resulting exclusion is an OLD size mechanism; neither is presented as the requested new general CB result.

## 1. Domains that retain the hidden fluid

Use the exact D_+,D_-,E,H from B001. Fill the bounded complement of the common unbounded exterior:

    K={r<R+a sqrt(c+|t|)},     E=R3\closure K.

K is a bounded star-shaped Lipschitz open material with a piecewise analytic outer boundary. It is an auxiliary filled-union domain, not a replacement for either original smooth obstacle. Its corner is retained. For j in {+,-}, put

    Omega_j=K intersect G_j,
    Sigma_j=interior relative to boundary K of (boundary K intersect G_j).

Omega_- includes the WHOLE H, the north discrepancy cell A_{+-}, and the intervening original Gamma_+ interface lying in G_-; Sigma_-=X_+. Omega_+ includes H and A_{-+}, with Sigma_+=X_-. These are actual connected bounded subdomains of the respective physical exteriors, not isolated discrepancy cells with an invented zero condition on their hidden interfaces. They are Lipschitz. Across an inner sheet Gamma_+ contained in G_-, U_- is an ordinary smooth field on both sides; that sheet is not a boundary of Omega_-.

Let nu_K point from K into E. Along Sigma_j it equals the outward normal n_{Omega_j}. On the own wall in boundary Omega_j, n_{Omega_j}=-nu_j. These orientations will not be interchanged.

## 2. The actual fixed-p exterior datum

Let U_K=p+s_K be the unique exterior Dirichlet response on E for the ORIGINAL p=exp(ik d.x), with zero trace on the whole boundary K and outgoing s_K. This auxiliary forward field uses the full exterior problem. Write

    q_K=partial_nuK U_K
       =partial_nuK p-Lambda_E(p|boundary K).

On a fixed enclosing sphere it obeys exactly

    (partial_r-Lambda_out)U_K=(partial_r-Lambda_out)p,

with the full outgoing DtN and all spherical modes. No coefficient of p or component of q_K is adjustable.

Use the complete real Dirichlet kernel

    E_j={phi in H1_0(Omega_j;R):
         integral grad phi.grad v = k^2 integral phi v
         for every v in H1_0(Omega_j;R)}.

It contains EVERY eigenfunction at k^2, and is allowed to be zero or multiple. Write its complexification E_j^C. No nonresonant inverse is assumed.

For seam-safe spaces define X_j to be the trace space on Sigma_j of H1(Omega_j) functions whose trace vanishes on boundary Omega_j minus Sigma_j, with the quotient H1 norm. This is the aperture H^{1/2}_{00}-type space. Its dual X_j' carries complete weak fluxes, including the correct edge compatibility. For phi in E_j^C, define

    <T_j phi, gamma_Sigma_j w>
       = integral_Omega_j (grad phi.grad conjugate(w)-k^2 phi conjugate(w))

for such w. The definition is independent of the lift because phi is a weak Dirichlet eigenfunction. It is the n_{Omega_j} normal derivative restricted to the aperture. q_K|Sigma_j is restricted through the corresponding zero extension of aperture tests on boundary K. This avoids treating unpaired edge traces as independent controls.

## 3. Exact constructive alternative to hidden equality

For this fixed geometry the two original smooth obstacles are an actual same-p same-data pair IF AND ONLY IF

    q_K|Sigma_+ belongs to T_+(E_+^C),
    q_K|Sigma_- belongs to T_-(E_-^C).                (B2.1)

The two inclusions retain the same actual q_K; they are not two independently chosen source problems.

Necessity: if the original pair matches, its common field on E vanishes on every open face of boundary K and, in the trace sense, on the whole boundary. Exterior uniqueness identifies it with U_K. The restriction phi_j=U_j|Omega_j has zero trace on the original own-wall part. On Sigma_j, exposed equality with the opponent zero wall gives zero trace too. Hence phi_j lies in E_j^C. Since Sigma_j is a true interior surface of G_j, physical normal continuity gives T_j phi_j=q_K|Sigma_j in X_j'. Hidden H is part of Omega_j throughout this argument.

Sufficiency: choose phi_j satisfying (B2.1). Define a field on its ENTIRE G_j by U_K on E and phi_j on Omega_j. Both Dirichlet traces on Sigma_j are zero, so the function is H1 locally. Its weak Helmholtz sources across Sigma_j vanish: the outgoing normal of Omega_j is nu_K, while the normal of E at that aperture is -nu_K, and the complete fluxes match. Testing against arbitrary H1 functions zero on the own wall gives the global homogeneous equation; the trace-space formulation retains the edge limit and inserts no edge source. Its own boundary is zero on the exposed portion by U_K and on the remaining whole wall by phi_j. Only its scattered part is outgoing, and the incident part is exactly p. Exterior uniqueness on G_j therefore identifies this glued field with the actual U_j[p]. The two fields agree on E, hence their full complex far fields agree.

There is deliberately NO equation phi_+|H=phi_-|H in (B2.1). The construction uses two different physical solutions on H, one for each obstacle. Adding hidden equality would add an unproved condition, not finish a necessary gluing step. This supplies a precise alternative target if wall propagation fails: realize both complete eigen-Cauchy inclusions with the same actual incident response. It supplies no existence proof or arbitrary loading freedom.

## 4. Where the first nonautomatic computation lies

The nonautomatic task is to show that the actual fixed-p aperture normals do or do not lie in the two ENTIRE eigen-trace ranges. Knowing k^2 is an eigenvalue, counting geometric parameters, choosing separate eigenfunctions, or writing the source equation does not decide it.

On any nonempty open smooth aperture patch, q_K cannot be identically zero: Dirichlet zero plus Neumann zero would imply U_K=0 on an interior open set by the boundary Cauchy argument, then on E, contradicting p+s_K with s_K=O(1/r). This is open-patch nonvanishing, not a pointwise lower bound.

In fact Re q_K and Im q_K are independent as real aperture distributions. Otherwise some nontrivial real combination of Re U_K and Im U_K has zero Cauchy data on that patch, vanishes on E, and contradicts the nonconstant real phase of the coefficient-one plane at infinity. Thus each realized aperture range must contain two independent real data. That familiar multiplicity requirement is retained but is not a new obstruction or an assumed simplicity theorem.

## 5. An actual exact computation rejects the chosen B001 geometry

For B001, a=1/k and

    Omega_j subset K subset B_L,
    L=(sqrt(3)-1/2+sqrt(5)/2)/k < 5/(2k).

The last strict bound uses sqrt(3)<7/4 and sqrt(5)<5/2. For any w in H1_0(Omega_j), extend by zero to B_L. The exact radial one-dimensional Poincare estimate gives

    integral |grad w|^2 >= (pi^2/L^2) integral |w|^2
                        > (36/25) k^2 integral |w|^2.

For completeness: for smooth compactly supported w, fix a ray and let h(r)=r w(r omega). The endpoint values of h vanish, integration by parts gives integral_0^L r^2 |partial_r w|^2=integral_0^L |h'|^2, and the Dirichlet interval inequality bounds this below by (pi/L)^2 integral_0^L |h|^2. Integrate in omega, retain the nonnegative angular gradient energy, and pass to H1_0 by density. The displayed strict numerical constant uses only pi>3 and L<5/(2k), not a floating computation or a modal truncation.

It follows E_+=E_-={0}. But q_K is not identically zero on either aperture. Therefore (B2.1) FAILS. The chosen explicit lawful SC geometry cannot be a matched original-plane pair for ANY direction d at this k.

This is an OLD comparison-domain size exclusion, now checked on the correct domains INCLUDING hidden H. It prevents B001's topology example from being misreported as a physical counterexample. It is not evidence that the general propagation arrow holds, and not a new CB range. No rescaling scan or replacement seed is launched after this rejection.

## 6. Scope and dependencies

Dependencies: exact geometry in B001; weak Green formula, zero-trace H1 gluing and actual exterior uniqueness; the elementary radial estimate just proved; full local Cauchy/physical nontriviality arguments printed in the FULL-read C033 predecessor. The forward uniqueness needed here follows by the full outgoing flux/Rellich argument followed by interior unique continuation. K is only a Lipschitz auxiliary exterior; neither original wall is replaced by it in the final pair criterion.

This is author-level analytical evidence. No new pair, complete new real wall, near-root, nonlinear correction or all-CB obstruction is attained. The general first open arrow remains a source-specific obstruction or realization of the two original-wall completions; the exact hidden-cell table is only preparation.

Reproduce sections 1–3 by the full weak gluing calculation with the stated normals and aperture trace spaces. Reproduce section 5 using the containment and radial identity. All physical domains, whole zero walls, source normalization, hidden common fluid and complete eigenspaces are retained.
