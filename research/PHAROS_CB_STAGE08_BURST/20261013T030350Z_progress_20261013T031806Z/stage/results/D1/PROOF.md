# D1 — complete relative-layer adjoint test (live candidate)

Status: exploratory helper derivation; no native submission and no accepted new fact. Geometry is the original arbitrary smooth CB pair at fixed k>0, d, coefficient-one p=exp(ik d.x), under hypothetical equal full far fields. Normals point from material into its own exterior. Every original wall and hidden common-fluid branch is retained.

## First actual formula — saved before further development

Let L=Delta+k^2, W_j=1_{G_j}U_j, V=W_1-W_2, and

    mu=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}=LV.

The equal-data hypothesis makes V compactly supported. With Phi_k(x)=exp(ik|x|)/(4 pi |x|), L Phi_k=-delta, define the nonhomogeneous adjoint test

    psi_f=Phi_k*f,       L psi_f=-f.

For any compactly supported L2 forcing f, distributional Green elimination gives the bilinear identity

    integral_{Gamma_1} q_1 psi_f - integral_{Gamma_2} q_2 psi_f
       = <LV,psi_f> = <V,L psi_f> = -integral V f.       (D1.1)

All pairings are bilinear, without implicit complex conjugation; a cutoff equal to one near supp(V) justifies pairing the compact distribution with psi_f. For the actual-field forcing f=conjugate(V), this is

    integral_{Gamma_1} q_1 psi_{conjugate(V)}
      -integral_{Gamma_2} q_2 psi_{conjugate(V)} = -||V||_L2^2. (D1.2)

This is a concrete test and a real elimination formula. It DOES NOT annihilate matching states: its residual is exactly the unknown compact-field mass. For any homogeneous test h with Lh=0 near supp(V), instead <mu,h>=0. Thus homogeneous tests recover only the old nonradiation identity. An assertion that (D1.2)'s left side vanishes would already require a new argument; it is not supplied by complete far-field matching.

Next task: incorporate the complete individual filled-field equations W_j=p-S_j q_j, including all interior values, and determine whether their dual rows can cancel (D1.2)'s actual-field residual while retaining a nonzero coefficient of p. The first unpaid arrow is a source-sensitive annihilation of that residual, not its sign.

## 2. The actual nonhomogeneous test with BOTH complete Dirichlet corrections

Let P_j a denote the unique outgoing homogeneous solution in the original G_j with complete Dirichlet trace a. This inverse is the exterior Dirichlet inverse, not the possibly singular interior single-layer trace inverse. Put f=conjugate(V), psi=Phi_k*f, a_j=psi|Gamma_j, and

    z_j=psi-P_j a_j in G_j.

Then

    Lz_j=-f|G_j,       z_j|Gamma_j=0,       z_j outgoing.      (D1.3)

The source f is the actual compact filled difference; its restriction to each own exterior retains every corresponding hidden component. Bilinear Green identity with the actual original U_j gives

    F_{z_j}(-d)=integral_{G_j} U_j f.                         (D1.4)

Here F denotes the FF4 coefficient. The normalization is exact: the outer bilinear flux of p=e^{ik d.x} against an outgoing z is -F_z(-d); the outgoing/outgoing flux against s_j tends to zero. No auxiliary incident data are measured or assumed.

On the common unbounded exterior E, f=0 and

    z_1-z_2=P_2 a_2-P_1 a_1.

Consequently (D1.4) eliminates the complete forcing and yields

    F_{P_2 a_2-P_1 a_1}(-d)
      = integral (W_1-W_2) conjugate(V)
      = ||V||_L2^2.                                         (D1.5)

For completeness, the exact boundary mixed-reciprocity formula is

    F_{P_j a_j}(-d)=integral_{Gamma_j} a_j q_j,               (D1.6)

so (D1.5) agrees, including sign, with (D1.2). The correction that enforces zero values on both complete original walls therefore has exactly the positive mass as its far-field difference at -d. It does not erase that mass.

If H is the union of all bounded common-fluid components, M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2, then

    ||V||^2 = integral_{M_1}|U_1|^2
             +integral_{M_2}|U_2|^2
             +integral_H |U_1-U_2|^2.                       (D1.7)

Walls have volume measure zero. Every hidden component is included; neither U_1=U_2 in H nor any boundary regularity for H is assumed.

Thus the first exact unpaid condition in this explicit construction is

    F_{P_2 a_2-P_1 a_1}(-d)=0, with a_j=(Phi_k*conjugate(V))|Gamma_j.

The measured equality F_{D_1}(.;d)=F_{D_2}(.;d) is the equality of P_1(-p|Gamma1) and P_2(-p|Gamma2) at infinity. It does not supply this equality for a_j. No all-data equality or Green-kernel equality may be imported.

## 3. Keeping the plane: the two complete volume-layer rows

Write S_j q=Phi_k*(q delta_Gammaj). Choose any bounded nonempty open O compactly contained in E. The exact matching system for full-wall densities q_j is

    S_1q_1=p throughout D_1,
    S_2q_2=p throughout D_2,
    S_1q_1-S_2q_2=0 throughout O.                            (D1.8)

This is equivalent to the original scattering matching problem for the fixed geometry: the first two conditions and the normal jumps identify q_j as the actual physical density; the third extends by analyticity through E and gives the same full far field. The whole interiors, rather than only their boundary trace equations, keep all interior resonances.

For smooth compactly supported volume tests f_j in D_j and g in O, bilinear kernel symmetry and Fubini give

    integral_Gamma1 q_1 R(f_1+g)
      +integral_Gamma2 q_2 R(f_2-g)
        = integral p(f_1+f_2),      Rf=Phi_k*f.              (D1.9)

Hence a sought explicit separating triple must satisfy

    R(f_1+g)|Gamma1=0,
    R(f_2-g)|Gamma2=0,
    integral p(f_1+f_2) != 0.                                (D1.10)

This is a concrete full-layer test system, not a claimed existence theorem. For f_j=L eta_j with eta_j compactly supported in D_j and g=0, Rf_j=-eta_j gives the first two equations, but integral p(f_1+f_2)=0 because Lp=0. These immediate compact-potential annihilators therefore fail to separate the actual plane.
