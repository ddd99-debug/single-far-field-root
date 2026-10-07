# C003 — complete two-boundary system, resonances, masks and fixed plane

AUTHOR_RESEARCH. Spelling of this filename is retained as created. This reconstructs the exact algebra and spaces needed to test the global arrow; it is not a new physical realization. Fixed k>0, fixed d, coefficient-one p, and the SAME hypothetical original pair as M001/C001/C002 throughout.

## 1. Whole smooth original surfaces and the actual-source selector

Let X_j=H^{-1/2}(Gamma_j;C), Y_j=H^{1/2}(Gamma_j;C). With L Phi=-delta, let S_j:X_j->H^1_loc(R^3) be the outgoing single layer, T_ij=gamma_i S_j:X_j->Y_i. The traces exist even for intersecting surfaces because S_j is globally H^1 on every fixed bounded neighborhood. There is no need to restrict a rough source to a patch to define T_ij.

With nu_j from material to fluid, the OWN-surface normal limits are

    partial_nu_j^- S_j q=(+1/2+K'_j)q,
    partial_nu_j^+ S_j q=(-1/2+K'_j)q,

where minus is material and plus fluid. Their difference is -q. Fix an arbitrary real eta>0 as a proof parameter, not an illumination/control. The complete actual source is equivalently selected by

    B_j q_j=b_j[p],
    B_j=(1/2+K'_j)-i eta T_jj : X_j -> X_j,
    b_j[p]=partial_nu_j p-i eta p|Gamma_j,                 (3.1)

where Y_j is continuously embedded into X_j. On a smooth compact surface K'_j and T_jj are compact on X_j, so B_j is Fredholm of index zero. Its kernel is zero: if B_j q=0, the interior field S_j q satisfies homogeneous Helmholtz and (partial_nu-i eta)S_j q=0. Imaginary Green identity gives eta||gamma S_j q||^2_L2=0. Both Cauchy traces vanish; local zero extension and unique continuation give the interior field zero. Its exterior outgoing field has zero Dirichlet trace and is therefore zero; the jump gives q=0. Hence B_j has a bounded inverse for this fixed geometry.

For b_j[p], the same argument applied to S_j q-p inside D_j gives S_j q=p throughout its own material. Then p-S_j q is the full actual exterior total field by outgoing exterior Dirichlet uniqueness. The jump shows its actual normal is q. Thus

    q_j=B_j^{-1}b_j[p]
       =partial_nu_j p-Lambda_j(p|Gamma_j).               (3.2)

These are exact normal-density selectors for fixed geometry. They are NOT real shape inverses and do not provide a correction direction. No uniform inverse bound across changing geometries is asserted. Existence of the actual forward solution is also sufficient for the particular right side, so the Fredholm statement is not being used to manufacture a new physical field.

## 2. The complete interior resonance defect of a one-trace equation

The weaker equation T_jj q=p|Gamma_j alone has the entire nullspace

    ker T_jj={partial_nu_j phi:phi in E(D_j,k^2)},
    E(D_j,k^2)={phi in H^1_0(D_j):L phi=0}.               (3.3)

Indeed, if T_jj q=0, outgoing exterior uniqueness makes S_j q zero outside D_j; its interior restriction is in E(D_j,k^2), and the derivative jump yields q=partial_nu phi. Conversely the zero extension of phi has source -partial_nu phi delta_Gamma_j, so it is S_j(partial_nu phi) by outgoing uniqueness. The normal map is injective by zero-Cauchy continuation. Its dimension is the COMPLETE Dirichlet multiplicity, never assumed one or two.

If q solves T_jj q=p trace, S_j q-p can contain an arbitrary interior Dirichlet mode. Therefore p-S_j q need not be zero in its OWN solid. This is why the one-trace equation alone does not encode the actual zero extension. Equation(3.1) removes this ambiguity without excluding resonance.

## 3. Full two-surface system and compactness

For the selected actual sources, define

    W_j=p-S_j q_j,
    V=-S_1 q_1+S_2 q_2,
    L V=q_1 delta_Gamma1-q_2 delta_Gamma2,
    h_1=-p|Gamma1+T_12 q_2,
    h_2= p|Gamma2-T_21 q_1.                              (3.4)

Here W_j is the own-material zero extension, not physical continuation. At every original boundary the full value trace belongs to Y_j. The local normal jump of V on Gamma1 is +q1 and on Gamma2 is -q2, interpreted globally when walls meet. Same far field is equivalent to V=0 outside a containing sphere, with BOTH its exterior value and normal data zero. This criterion together with(3.1) is an exact current algebraic equivalence, not an additional exclusion.

For a containing sphere Sigma_R retain the complete outgoing condition for each TOTAL field:

    (partial_r-Lambda_out)W_j=(partial_r-Lambda_out)p.

In an orthonormal spherical-harmonic basis, Lambda_out has all eigenvalues

    lambda_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,...,

acting on every m=-l,...,l, from H^{1/2}(Sigma_R) to H^{-1/2}(Sigma_R). There is no real positive zero of h_l^(1) because j_l and y_l have nonzero Wronskian. In angular coordinates the incoming forcing has coefficients

    4 pi i^l k [j_l'(kR)-h_l^(1)'(kR)j_l(kR)/h_l^(1)(kR)]
                 conjugate(Y_lm(d))
     =-4 pi i^(l+1)/(k R^2 h_l^(1)(kR)) conjugate(Y_lm(d)). (3.5)

The Wronskian used is j_l y_l'-j_l' y_l=1/z^2. In the difference V this forcing cancels, leaving its full homogeneous outgoing DtN relation. Consequently zero outer Dirichlet trace implies zero exterior field only WITH that retained outgoing relation and exterior PDE; it is not a replacement of the total-field Cauchy/source requirement by arbitrary Dirichlet data. No angular mode is discarded. The infinitely supported source in(3.5) does not by itself contradict a finite COMPLETE pocket eigenspace: nonspherical geometry couples all outer harmonics.

## 4. Exact cell relation in the explicitly finite Lipschitz subclass

ONLY in the stated finite transverse/Lipschitz diagnostic subclass, partition a containing ball into the comparison cells, the common material, and the exterior portion. Let Z denote the H^1_0(ball) fields that vanish in E and common material. Define the skeleton trace space T to be the IMAGE of Z under the simultaneous cell boundary trace, equipped with the quotient norm inf||z||_H1 over all lifts. This definition enforces all gluing and edge compatibility. T is a Hilbert quotient of Z by its closed zero-trace kernel; it is not asserted to be the full unweighted product of patch H^{1/2} spaces.

For each nonzero bounded Lipschitz cell C, let E_C be its ENTIRE Dirichlet eigenspace at k^2, with real orthonormal basis phi_Ca. A full boundary value g_C in H^{1/2}(partial C) is compatible precisely when

    <partial_n_C phi_Ca,g_C>=0 for EVERY a.              (3.6)

The conormal is the weak H^{-1/2}(partial C) conormal, defined by Green's identity; no H^2 regularity at an edge is assumed. Solve the compatible Dirichlet problem by a lift plus the inverse of -Delta-k^2 on the full orthogonal complement of E_C. Let v_C(g_C) be the unique solution orthogonal to E_C and D_Cg_C its weak outward conormal. The COMPLETE Cauchy relation is

    V_C=v_C(g_C)+sum_a c_Ca phi_Ca,
    t_C=D_C g_C+sum_a c_Ca partial_n_C phi_Ca.           (3.7)

All coefficients survive; the complementary inverse involves the entire remaining spectrum. Neither one chosen resonance nor a finite nonresonant truncation suffices.

For any global w in H^1_0(ball), the source matching is the single functional identity

    sum_C <t_C,gamma_C w>
      =-<q_1,gamma_1 w>+<q_2,gamma_2 w>.                (3.8)

This sign is important: cell OUTWARD normals sum to minus the fluid-minus-material jump. Integrating L V=q1 delta1-q2 delta2 gives a(V,w)=-<q1,gamma1w>+<q2,gamma2w>, whereas each homogeneous cell contributes a_C(V,w)=<t_C,gamma_Cw>. Formula(3.8) contains every wall, including sources where both sides carry nonzero V. It is meaningful in the assembled trace dual; it does not require arbitrary restriction/extension of H^{-1/2} face loads.

Equations(3.6)-(3.8), gluing, zeros in E/common material, and(3.1) give the full physical system. Choosing independent c_Ca or independent q on each cell violates it in general. In particular a hidden fluid cell does NOT have zero Dirichlet data just because its surrounding walls are original walls: V|Gamma1=-U2 and V|Gamma2=U1 there.

## 5. Edge/mask obstruction proved directly

For a smooth open patch P of a smooth closed two-dimensional surface Gamma with smooth edge, define

    H00^{1/2}(P)={f in H^{1/2}(P): extension_by_zero(f) in H^{1/2}(Gamma)}.

A local flattening and the Slobodeckij norm show the additional requirement

    integral_P |f(x)|^2/dist_Gamma(x,partial P) dx < infinity. (3.9)

Indeed the squared global fractional seminorm of the zero extension is the inside-inside seminorm plus twice integral_P |f(x)|^2 integral_(Gamma\P)|x-y|^{-3}dy dx. In an edge chart the inner integral is comparable to 1/dist(x,edge), with finite harmless contributions away from the edge. This proves the criterion locally, and a finite chart partition gives the whole-patch version.

Taking f=1 near an edge is a direct counterexample to unrestricted zero extension. Equivalently, in local coordinates (s,t), the cross-edge part for chi_(s>0) contains a positive multiple of

    integral_0^epsilon integral_0^epsilon (s+r)^(-2) ds dr=infinity.

Thus multiplication by a sharp cell mask is not bounded on H^{1/2}. By duality it cannot be a bounded multiplier on the whole H^{-1/2} space either. This is a functional-space counterexample, NOT an actual matched obstacle.

For the ACTUAL q_j, smoothness on the entire original wall permits L^2 restriction and zero extension of its face pieces. That special fact cannot be transferred to arbitrary trial conormals. Actual h_j are already global traces of H^1 V, so their own edge compatibility is automatic; an assigned patch trace must prove it. The source identity(3.8) is the safe global formulation. No edge distribution or source is silently thrown away.

The public paper arXiv:1607.01994 was found as background for these distinctions. The attempted direct body downloads failed; no unexamined theorem from that paper is used here. Equation(3.9) and the multiplier failure are proved above. This distinction is also consistent with the FULL C088 R2 hidden-defect proof, which only splits its specially proved L^2 density and explicitly refuses to mask general H^{-1/2} loads.

## 6. Current equivalence versus a new physical restriction

The standard layer/Calderon equations select actual q and reconstruct the compact defect but give no contradiction. C002 gives a more global determination of hidden data by exposed normals through full own-fluid pockets; it uses no whole-boundary connectedness. The cell formulation above is needed to reject illegal independent loading and false kernel dimension assumptions, not to claim a new terminal mechanism.

The first unsupported source arrow remains: actual q_j[p], correlated by their complete own-exterior problems and the entire connected boundaries, cannot realize the joint nonzero pocket/hidden system. A Gram projection, a one-trace inverse, a radiation sign, or an edge-compatible tuple does not establish that assertion. It is neither proved false by a free density nor proved true by correct interface algebra.

Reproduction: derive jumps in section1 with L Phi=-delta; check the kernel using interior/exterior uniqueness; keep every term of the spherical Wronskian; define cell conormals by the weak identity before any face split; verify the cross-edge integral. No executable computation or numeric certificate is claimed.
