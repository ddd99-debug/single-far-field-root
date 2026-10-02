# Actual outer-sphere matching and how the finite design tests enter it

Lead derivation. This formula is supporting preparation; its mathematical consequence is emptiness only for the explicitly proved subclasses later attached to it. It supplies no general root or general uniqueness.

## Actual geometry and trace class

Let D1,D2 be the smooth bounded materials under comparison, with connected own exteriors. Choose a fixed sphere Σ_R containing their closures strictly in its interior. The sphere contains every material wall of both devices; no material crosses it. Put Ω_j=B_R\overline(D_j), W_j=∂D_j, V_j={u∈H¹(Ω_j):Tr_Wj u=0}, and X=H^(1/2)(Σ_R). The trace V_j→X is onto: an ordinary sphere collar lift, supported away from W_j, suffices. Its kernel is H₀¹(Ω_j). There is no indicator restriction or edged port here. Connectedness of Ω_j follows from connectedness of the full own exterior: paths that leave B_R can be replaced in the empty material-free spherical collar.

Use a_j(u,w)=∫Ωj(∇u·∇bar(w)−k²u bar(w)) and any bounded collar lift R_j:X→V_j. Define the complete Cauchy relation

    C_j={(v,η): ∃u∈V_j, Tr_Σ u=v,
      a_j(u,z)=0 for all z∈H₀¹(Ω_j),
      <η,φ>=a_j(u,R_jφ) for all φ∈X}.

The conormal is outward from Ω_j, hence +∂r on Σ_R. Changes of lift differ by a zero-boundary test and do not affect it. Let H_j be the entire Dirichlet nullspace at k² and N_j its outer-sphere conormal. Coercive shift plus compact H₀¹→L² embedding gives the Fredholm alternative. Thus

    dom C_j={v: <N_j h,v>=0 for every h∈H_j},
    C_j(v)=Λ_j^reg v+N_j H_j.

Here Λ_j^reg is formed from the unique solution L²-orthogonal to H_j; all multiplicities are retained. N_j is injective because zero Cauchy data on an open part of the artificial sphere permits a local zero extension and constant-coefficient continuation in connected Ω_j. Even though the modes have zero outer trace, their conormals are real unknowns and cannot be erased. No uniform inverse over a family is asserted by this relation.

## The original unit-plane forcing has all degrees

In a complete orthonormal spherical harmonic basis Y_lm and with h_l=h_l^(1), the true outgoing map is

    Λ_R^out Y_lm=k h_l'(kR)/h_l(kR) Y_lm.

There is no positive-real zero of h_l: its real and imaginary parts j_l,y_l have Wronskian j_l y_l'−j_l' y_l=1/z². The radial ODE implies this Wronskian has the form constant/z² and the small-z leading terms give constant1. For the total field the outgoing condition is affine:

    ∂r U=Λ_R^out v+b_p,
    b_p=(∂r−Λ_R^out)p|Σ_R,
    p_lm(R)=4π i^l j_l(kR) conjugate(Y_lm(d)).

The last expansion follows from rotating the Legendre expansion of exp(ikr cosθ) and the spherical harmonic addition formula. Differentiating at fixed k,d and using the Wronskian gives the exact coefficients

    (b_p)_lm = −4π i^(l+1) conjugate(Y_lm(d)) / [k R² h_l(kR)].

For each l, ∑_m|Y_lm(d)|²=(2l+1)/(4π), so the degree-l load is nonzero for every l≥0. It is not a freely chosen finite vector. In an axial coordinate system only m=0 occurs for p, but every degree l is still present; a nonsymmetric material can couple these to other m. The load is always that of the same coefficient-one plane, not that of a new incident phase or two experiments.

## Full gluing equivalence

The exact full-data matching system is

    ∃v∈X: (v,Λ_R^out v+b_p)∈C_1∩C_2.                 (M)

Equivalently there are v and h_j∈H_j such that

    v∈dom C_1∩dom C_2,
    Λ_j^reg v+N_jh_j−Λ_R^out v=b_p, j=1,2.            (MK)

If (M) holds, select its two interior witnesses. Outside Σ_R set U=p+z, where z is the unique outgoing free exterior-sphere field with trace v−p. Its radial derivative is Λ_R^out v+b_p. On each Ω_j it therefore matches both the value and radial conormal of the witness. Ordinary H¹ gluing gives a field in the whole actual G_j, and the opposite interface contributions cancel in the weak equation. Every W_j stays a physical zero wall. Both exterior fields are identical p+z, so the entire complex far fields agree. Exterior sound-soft uniqueness identifies each glued field with its actual U_Dj. The usual proof of that uniqueness uses the imaginary flux identity, all outgoing spherical harmonics and connected continuation; it does not exclude any bounded-domain Dirichlet resonance.

Conversely, equal full far fields imply identical total fields outside Σ_R by all-mode Rellich. Their common total trace v and common normal derivative supply (M); restricting their own actual fields gives both interior witnesses and all nullspace components. This argument never evaluates one field in its opponent's material and never demands connected common fluid. It remains valid if G1∩G2 has hidden bounded components because each Ω_j retains its entire own fluid.

Consequently, any valid physical exclusion for a named pair or subclass proves that (M) and (MK) are empty for that class, including every resonance and angular order. It is not enough to make a finite compression empty or merely exhibit a spectral crossing. Conversely a genuine full root would give an exact physical pair without an additional numerical-coordinate or formalization requirement.

## How the C097 tests go beyond this formula

E excludes an exposed shared open wall by real two-wall Taylor estimates and smooth boundary continuation, but is a supplied auxiliary check. Author A is testing a finite strictly nested confocal family using an actual incoming high-order channel, and then testing actual real wall controls about that family. Author B is testing an entire angular residue sector of a finite rotationally symmetric shell with oblique original incidence. Author C is testing accessible transverse crossing angles for a concrete nonnested sphere and ellipsoid. Until their complete proofs return and are independently checked, these are candidate applications, not assumed empty intersections. No class-wide conclusion follows from this file alone.
