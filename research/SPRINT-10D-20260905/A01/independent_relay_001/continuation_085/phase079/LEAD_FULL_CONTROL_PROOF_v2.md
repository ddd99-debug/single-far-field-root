# Complete proof: actual full direction and common-wall cost

This proves exactly LEAD_FULL_CONTROL_STATEMENT_v2.md. It is author research until independently checked. Complete R1 and R2 proofs and the exact C084 fixed-domain and comparison foundations are carrying dependencies in the assembled submission; no prior verdict is used as a premise.

## 1. The true rough defect and its complete eigenspace

C084 Part II supplies the stated hypothetical reduced pair and separation of C from K_*. For at least one j, Ω=int(K_*)∩G_j is nonempty: distinct smooth regular-open material configurations have a strict open difference, contained in such an Ω. The actual U_j restricts to H¹_0(Ω) and solves homogeneous Helmholtz there. This is not an assertion about the compact source-bearing difference on an artificial enclosure.

We recall the complete local reason, also proved in R1 Lemma 1. Suppose V_1,V_2 have zero trace on their complete A_1,A_2 walls, agree on E, and have only finitely many identical point sources in E, away from K_*. On a neighborhood of K_* they are genuine smooth Helmholtz fields in their own exteriors. A boundary point of Ω is either on its own A_j wall, or is in G_j∩∂K_*. In the latter case it lies on the other A wall and in closure(E). Approaching through E transfers that other zero trace to V_j. Thus the WHOLE boundary value of V_j|Ω is zero, including all hidden branches and caps; no partition of wall intersections is used.

Zero extension through its OWN smooth zero walls gives a locally Lipschitz extension near K_*. Consequently |V_j(x)|≤L dist(x,∂Ω) inside Ω for a finite local L. Cut off at boundary distance ε, with cutoff gradient at most 2/ε. The H¹ error tends to zero: both error-gradient terms are bounded on the shrinking interior boundary layer, whose measure tends to zero. Mollifying the cutoff inside Ω proves membership in H¹_0(Ω), without regularity of ∂Ω. Testing the PDE against compact tests, then using density, proves membership in E_k(Ω).

The complete eigenspace has finite complex dimension m and is the complexification of its real eigenspace. Indeed zero extension embeds H¹_0(Ω) in H¹_0 of a fixed cube. The Fourier tail estimate gives compact embedding into L². An infinite orthonormal eigenfamily would have uniformly bounded H¹ norm because ||∇v||²=k²||v||², contradicting compactness. These old rough-domain facts are reused, not counted as the new result.

## 2. Each repairable center consumes two modes in addition to the plane

Take N distinct points z_l∈Z_X. By definition U(z_l)≠0, and choose real h_l∈X with A h_l=b(z_l). On G_j minus the selected points define

    V_{j,l}=w_j[h_l]+4π U(z_l)G_j(·,z_l).

The sign is fixed by

    V_{2,l}^∞−V_{1,l}^∞
       = A h_l+4πU(z_l)(G_2^∞−G_1^∞)=b(z_l)−b(z_l)=0.

Both fields have the same singular source −4πU(z_l)δ_{z_l}. Their difference has a removable singularity there and is homogeneous on E. Rellich and continuation therefore give V_{1,l}=V_{2,l} on E. Their whole A_j traces are zero. Section 1 gives v_l=V_{j,l}|Ω∈E_k(Ω).

The v_l are complex-linearly independent. A zero linear combination on Ω continues on connected G_j minus these finitely many points. Removing finitely many points from a connected open set in R³ preserves path connectedness, by detouring through small interior spheres. At z_l the coefficient of 1/|x−z_l| in this combination is c_l U(z_l). The boundary-driven w_j are regular there; the other Green poles are elsewhere. Thus every c_l=0.

In fact the following 2N+2 elements are complex-linearly independent:

    v_1,...,v_N, conjugate(v_1),...,conjugate(v_N),
    U_j|Ω, conjugate(U_j)|Ω.

To prove this, continue a putative relation to the same punctured G_j. At infinity all V_{j,l} are outgoing O(1/r), their conjugates are incoming O(1/r), and U_j=p+O(1/r). The plane coefficients α,β consequently satisfy

    α exp(ik x·d)+β exp(−ik x·d)=O(1/|x|).

Put x=t d+R e, with |e|=1 and e perpendicular to d. For each fixed real t, let R tend to infinity. Then α exp(ikt)+β exp(−ikt)=0 for all t, so α=β=0.

The remaining relation equates an outgoing combination to an incoming one. A field which is both outgoing and incoming has zero far field: apply both Sommerfeld conditions, or compare its outgoing and incoming expansions along two radial subsequences with exp(2ikr)=1 and −1. Rellich then gives zero outside a sphere, and continuation gives zero on the punctured exterior. The separate nonzero pole coefficients force all coefficients in each combination to vanish. This proves independence, and hence

    2N+2 ≤ m.

If Z_X contained more than floor((m−2)/2) points, selecting a finite subset of that size would contradict this inequality. Part A follows. Complex combinations here are only an independence argument among PDE solutions; every selected h_l was a real control. The proof also works for C empty, when X={0}. It makes no statement about centers where U(z)=0.

## 3. A genuine Banach-space normal chart

The H⁵ space in the statement is intentional: a weak limit of smooth normalized controls need not be smooth. The range exclusion has just been proved on this full real Hilbert space, not only on C∞ controls.

A fixed tubular neighborhood of the smooth compact ∂C gives a bounded linear extension h↦V_h into compactly supported C^{2,α} vector fields, for any fixed 0<α<1. Use V_h=hν on ∂C, extend constantly in the normal coordinate, and multiply by a fixed collar cutoff. Surface Sobolev embedding H⁵⊂C^{2,α} bounds this extension. Its support can be chosen disjoint from K_*, a fixed ball about z, and a surrounding sphere Σ. Put T_h=Id+V_h.

For ||h||_X sufficiently small, ||DV_h||∞<1/2. The estimate |T_h(x)−T_h(y)|≥|x−y|/2 gives injectivity, while x=y−V_h(x) has a unique solution by contraction, giving surjectivity. The inverse function theorem gives a global diffeomorphism of the corresponding regularity. For smooth h this is C∞, and it carries both entire original obstacles to A_j∪C_h. Connected exterior, all old components, and separation are preserved. T_h is identity near K_*, so the original strict material-difference ball remains unchanged. We have not inferred C∞ regularity from a merely H⁵ limiting control.

For completeness, the actual field map has a quadratic remainder in this Banach norm. Pull each total field back to X_j=B_R\closure(D_j), with T_h identity near Σ=∂B_R. On functions with zero trace on every original inner wall its exact form is

    B_j(h)(v,φ)
      =∫_{X_j}[J_h DT_h^{-1}DT_h^{-T}∇v·∇conjugate(φ)
                   −k²J_h v conjugate(φ)]
        −⟨Λ_out γv,γφ⟩,
    J_h=det DT_h.

The right side is exactly ⟨(∂r−Λ_out)p,γφ⟩, independent of h. All spherical modes of Λ_out remain. The full fixed-domain proof in R1 Lemma 3 and the appended C084 foundation establishes invertibility at h=0 by a coercive form plus compact perturbation, outgoing uniqueness and the exact spherical DtN. It permits all smooth original components; it assumes no interior nonresonance.

The coefficient maps above are analytic in h as bounded L∞ coefficient maps when ||DV_h||∞<1/2. The operator inverse near B_j(0) follows from the norm-convergent series for I+B_j(0)^{-1}(B_j(h)−B_j(0)). Its first and second derivatives have finite uniform bounds on a smaller Banach ball. The solution is therefore C² in h into H¹(X_j). The far-field map of the outer trace is bounded linear into Y, so

    F(h,0)=A h+O_Y(||h||_X²).

Differentiating the constant-coefficient PDE in the true interior and the pulled-back whole Dirichlet trace identifies the Eulerian derivative as w_j[h]: it is outgoing, has trace −h q on C, and zero on every A_j. The full derivation is supplied in R1 Lemma 3. No target-wall derivative or fictitious matched target replaces it.

## 4. Uniform actual ball solve on the changed backgrounds

The same fixed-domain inverse, applied to the original plane and to the smooth boundary data defining the Green correction, gives C² dependence on h of U_{j,h}, H_{j,h}=G_{j,h}−Φ, and G_{j,h}^∞. On fixed compact source and observation sets around z, which T_h leaves unchanged, interior elliptic estimates give uniform bounds for the spatial derivatives needed below. No boundary trace inside a solid is evaluated.

For a new sphere z+aS² the exact scaled single-layer operator is

    V_{j,h,a}=V_0+a[ik/(4π)+H_{j,h}(z,z)]P+O_{L²→H¹}(a²),

where Pσ=∫_{S²}σ and V_0 has all spherical-harmonic eigenvalues 1/(2l+1). The complete proof of this estimate and its actual inverse is R2 Sections 4–6: the residual kernel and its first tangential derivative are uniformly O(a²), and V_0:L²→H¹ is an isomorphism. The inverse is a convergent full-operator Neumann series, not a finite modal solve. The preceding shape bounds make all these constants uniform over the small H⁵ ball.

The exact new-wall equation therefore gives, in the complete far-field space,

    f_j(h,a)=f_j(h,0)
       −4πa U_{j,h}(z)G_{j,h}^∞(·,z)+O_Y(a²).

The original walls remain exactly zero because the Green function belongs to the COMPLETE changed D_j(h). The new sphere is exactly zero by its full equation. Exterior uniqueness identifies the resulting field with the actual same-plane response. The sphere and a slightly larger collar remain in the true common fluid. Removing this ball preserves exterior connectivity: replace the segment between a path's first and last intersections with the collar sphere by an arc on that sphere. Smoothness, finite support, positive separation and differentness are preserved for every sufficiently small finite a.

Lipschitz dependence in h gives

    −4π[U_{2,h}(z)G_{2,h}^∞−U_{1,h}(z)G_{1,h}^∞]
       = b(z)+O_Y(||h||_X).

Combining with Section 3 proves the claimed joint estimate with a finite K:

    ||F(h,a)−A h−a b(z)||_Y
       ≤K[||h||_X²+a||h||_X+a²].

The local radii are chosen below the fixed collar/diffeomorphism radius, the two actual inverse-series radii, and the ball-clearance/inverse radius. They are positive quantities determined by the complete backgrounds; no uniform class-wide control is asserted.

## 5. Compactness gives a strictly positive cost-dependent residual

The linear map A:X→Y is compact. Multiplication by the smooth actual q is bounded, the embedding H⁵(∂C)→H^{1/2}(∂C) is compact, and the fixed exterior Dirichlet solution-to-far-field map is bounded on that trace space. These facts apply to each complete obstacle and then to their difference. The fixed solution continuity follows from the same variational inverse and a bounded boundary lifting. The compact surface embedding follows in finitely many smooth charts from the Fourier tail estimate. No compact operator is inverted.

The closed ball B_M⊂X is weakly compact. A maps it to a strongly compact, hence closed, subset of Y: from any sequence choose a weakly convergent subsequence h_n⇀h∈B_M; compact linearity gives Ah_n→Ah. Since z∉Z_X, −b(z) is not in the real range of A and therefore not in A(B_M). Thus δ_M>0.

For ||h||_X≤Ma put g=h/a. Then g∈B_M, and the actual joint estimate yields

    ||F(h,a)||_Y
      ≥a||b(z)+Ag||_Y−Ka²(M²+M+1)
      ≥aδ_M−Ka²(M²+M+1).

The stated radius restrictions make this at least aδ_M/2. If exact repairs h_n→0 existed while ||h_n||_X/a_n failed to tend to infinity, a subsequence would satisfy a finite bound M and violate this inequality. This proves Part C.

Finally U is analytic and not zero on an open set of E, since U=p+O(1/r) at infinity. Every nonempty open O⊂E therefore contains a nonnodal point outside the finite Z_X. This proves the asserted availability of a test center.

## 6. Executed hostile limits and exact original boundary

Removing the condition U(z)≠0 would be false: at every nodal center b(z)=0, so zero control is a linear repair. Restricting the algebraic range only to smooth controls would not justify the weak-limit cost argument; the full H⁵ range is used. Both issues are explicitly repaired in the statement.

No conclusion is drawn about corrections with ||h||/a→∞, for example a possible sqrt(a)-scale direction in a nonlinear kernel. No result for active-wall variation is imported from the common-wall proof. The nonlinear lower bound concerns the actual complete response, but only near the fixed hypothetical base and with the stated cost bound. It does not construct a first ambiguity or contradict an isolated one. The original problem does not assume stability under changing C; that unchanged-background gap remains.
