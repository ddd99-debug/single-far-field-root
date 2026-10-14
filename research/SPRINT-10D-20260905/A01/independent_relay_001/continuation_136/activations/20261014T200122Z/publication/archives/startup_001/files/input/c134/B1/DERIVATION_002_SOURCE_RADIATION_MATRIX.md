# B1.002 — complete source-adapted radiation matrix

Author derivation, not independent acceptance. Assumptions and orientations are precisely those in FIRST_DERIVATION_001.md. The letter H below denotes only divΓν, never the single-layer potential. All integrals retain the entire physical wall or the entire sphere.

## Statement

For either actual object, put q=∂νU, u=|q|², J=Im(conjugate(q)∇Γq), and define the real symmetric surface matrix

    C_R = sym(ν⊗J) - k u sym(ν⊗d),
    sym(a⊗b)=(a⊗b+b⊗a)/2.

Then

    ∫Γ C_R dS = R(F)
               := k³/(16π²) ∫S² (ω-d)⊗(ω-d)|F(ω)|² dω.       (2.1)

R(F) is positive definite for every nonempty bounded lawful sound-soft material with this unit plane wave. The equal-data pair therefore has the SAME positive definite matrix on its two full walls. Its trace gives

    ∫Γ (d·ν)|q|² dS
       = -k²/(8π²) ∫S² (1-d·ω)|F(ω)|² dω < 0.                (2.2)

These are source-specific necessary conditions, not a uniqueness theorem. In particular (2.1) is an exact nonlocal consequence that can be carried into the exposed/hidden cell bookkeeping. Its local matrix need not be positive semidefinite.

## Proof of the full matrix, including mixed phases

Let the three-vector field W=(∇-ikd)U=(∇-ikd)s on the own exterior. Its components are outgoing and satisfy Helmholtz. Their boundary values and material-outward normal derivatives are

    f=νq,
    g=∇Γq-Hνq-ikdq.                                        (2.3)

This uses ∂ν∇U=∇Γq-Hνq, proved by differentiating U=0 tangentially and using ΔU=0-k²U at the wall. No tangential derivative of a freely prescribed datum is substituted for the actual q.

For components r,s, the mixed current

    K_rs = [conjugate(W_r)∇W_s - W_s∇conjugate(W_r)]/(2i)

has zero divergence. Integrate over Gj∩B_R, with inner normal -ν. On the sphere the outgoing expansion gives

    W_r(Rω)=exp(ikR) ik(ω_r-d_r)F(ω)/(4πR)+O(R^-2).

Using the differentiated outgoing expansion in the flux, the R→∞ limit is

    ∫Γ [conjugate(f_r)g_s-conjugate(g_r)f_s]/(2i) dS
      = k³/(16π²)∫S² (ω_r-d_r)(ω_s-d_s)|F|² dω.             (2.4)

The differentiated expansion follows from the exact exterior Helmholtz representation outside a ball; smooth compact wall data permit differentiating its kernel and its large-R expansion. This is an all-mode tail calculation, not a finite angular projection.

Inserting (2.3), the curvature terms cancel. The Hermitian density in (2.4) is

    C_H = C_R + [ν⊗∇Γu - ∇Γu⊗ν]/(4i).                     (2.5)

The imaginary antisymmetric term integrates to zero on a closed smooth wall. Indeed integration by parts gives

    ∫Γ (ν_r ∂Γ,s u - ν_s ∂Γ,r u)
      = -∫Γ u[∂Γ,s ν_r-∂Γ,r ν_s
              -H(ν_rν_s-ν_sν_r)] = 0,

because the extended second fundamental form is symmetric. Thus (2.4) yields (2.1), with no reality assumption on q.

For a nonzero complex vector a, a*R(F)a is a positive constant times

    ∫S² |a·(ω-d)|² |F(ω)|² dω.

The farfield is continuous. If F vanished identically, exterior Rellich uniqueness would give s=0, contradicting p=0 on the nonempty sound-soft wall. Thus F is nonzero on an open spherical set. A nonzero complex affine-linear function a·(ω-d) cannot vanish on a spherical open set: its real and imaginary affine planes would otherwise contain such a set, which forces both linear parts to be zero. Hence the displayed integral is strictly positive. This establishes positive definiteness without any quantitative lower bound uniform in geometry.

Finally tr C_R=ν·J-kuν·d=-kuν·d, and |ω-d|²=2(1-d·ω), yielding (2.2).

## Source and domain checks

The incident coefficient and direction have not changed. W is a mathematical derivative of the SAME actual field, not a newly measured illumination. Its radiation is determined by the original complete F. The only radiation uniqueness used above is exterior Rellich, already part of J-U001. The outgoing Dirichlet-to-Neumann relation in record 001 does not invert an interior spectral operator. Interior resonances, hidden common-fluid components and zero sets of q remain unrestricted.

## Smallest explicit local stress test

The proposed intermediate implication “the local density C_R is positive because its full-wall integral radiates positively” fails even for a smooth exact local zero-wall Helmholtz jet. Take coordinates with wall x3=0, fluid x3>0, ν=e3, d=e1, and U=sin(kx3). It solves Helmholtz and has zero trace and q=k. Thus J=0 and

    C_R=-k³ sym(e3⊗e1),

with eigenvalues k³/2, -k³/2, 0. This tests only the alleged local implication; U-exp(ikx1) is NOT an outgoing scattering field of a bounded obstacle. Therefore it is not a physical-pair construction or a refutation of CB uniqueness. Its precise effect is to rule out deriving the required cellwise sign from zero-wall jets and the PDE alone.

Even algebraically the local real density has the form sym(ν⊗b), b=J-ku d. Unless b is parallel to ν, it has one positive and one negative eigenvalue. Actual outgoing information can impose a global constraint, but cannot be replaced by an unproved pointwise sign.

## Attempted carrying implication and first gap

Subtracting the two entire-wall equations (2.1) gives zero, not a positive obstruction. A useful carrying argument must localize them to genuine exposed/hidden interfaces while retaining their actual correlated Cauchy data, and then prove a new restriction on the remaining matrix. No such restriction follows from (2.1) by subtraction. Record 003 performs the localization before assessing that gap.

Dependencies: J-U001, record 001, elementary surface differentiation, integration by parts and exterior Green/Rellich identities with assumptions stated above. No foreign accepted proof is imported. Reproduction is symbolic from (2.3)-(2.5); no numerical claims. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. N/X/CB/SC OPEN.
