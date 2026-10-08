# 004. Keep the whole original-plane source in the cut-current attack

Continuation of the existing S5 phase-period attack, following M's instruction after reading 001. This is an exact source formulation used to test a implication, not a new terminal result. No free shell eigenfunction or free layer density is claimed physically realized.

## Conventions and the actual input

Use L=Delta+k^2 and the outgoing fundamental solution

    Phi_k(x,y)=exp(ik|x-y|)/(4 pi |x-y|),  L_x Phi_k=-delta_y.

For each actual obstacle D and actual material-outward normal q_D^p, define the MATHEMATICAL single layer

    v_D(x)=S_D q_D^p(x)=integral_(partial D) Phi_k(x,y) q_D^p(y) dS_y.

It is defined on both sides of the material wall, is continuous across it, and has distributional source L v_D=-q_D^p delta_(partial D). These mathematical layers may be evaluated inside a material; the unknown physical fields may not. The layers' sources are retained throughout.

Let V_D be U_D on its own exterior and zero on closure(D). The zero trace makes V_D an H^1_loc function. Integration by parts, with n_D directed from material into fluid, gives

    L V_D=q_D^p delta_(partial D).

There is no double-layer term, because the trace of U_D is zero. Since V_D-p is outgoing at infinity, subtraction of the outgoing single layer and uniqueness gives the exact global distribution identity

    V_D=p-S_D q_D^p.                                      (4.1)

In particular,

    S_D q_D^p=p everywhere in D.                           (4.2)

This is an entire-interior identity, not merely a trace equation for S_D at a possible interior resonance. For the original far-field convention s=exp(ikr)F/(4 pi r)+O(r^-2),

    F_D(theta)=-integral_(partial D) exp(-ik theta dot y) q_D^p(y) dS_y.

The sign and 4 pi conventions are thus fixed.

## Exact pair specialization

For the hypothetical pair, set w=V_A-V_B. Field equality outside B makes w equal u in Omega and zero off closure(Omega). Then

    w=S_B q_B^p-S_A q_A^p,
    L w=q_A^p delta_(partial A)-q_B^p delta_(partial B),
    S_B q_B^p=p throughout B,
    S_A q_A^p=p throughout A.                              (4.3)

All of these equations hold for the SAME actual pair and the SAME coefficient-one p. Their simultaneous force must be retained. A compactly supported eigenfield difference or its nonradiating layer source is not enough on its own.

## Check the nonautomatic source condition by a converse

Here is a precise way to identify, rather than silently erase, the extra condition. Fix the same legal A,B,k. Suppose a smooth complex Dirichlet eigenfield u on the entire shell is being tested, with q_A=partial_(n_A)u and q_B=partial_(n_B)u. Do not select its coefficients freely as physical data. The zero extension has, by the same distribution calculation,

    w=S_B q_B-S_A q_A.

If in addition the exact identity S_B q_B=p holds throughout B, then S_A q_A=p throughout A since w=0 there. The two fields p-S_A q_A and p-S_B q_B on their OWN exteriors solve Helmholtz, have zero whole walls by continuity, and have outgoing scattered parts. Exterior uniqueness identifies them as the actual physical fields. Their difference is w, so their full far fields agree. The normal derivative jump of S_D is -q_D; because its interior value is p, the exterior normal of p-S_D q_D is exactly q_D.

Conversely any physical equal-data pair has this source identity by (4.1). Therefore for a tested full shell field this additional whole-interior single-layer condition is exactly sufficient as well as necessary to restore the original source. This is a representation criterion, not a proof that a tested field satisfies it and not a construction of such a field. It retains the complete shell kernel and every angular mode. It is not counted as an advance over standard potential theory.

## Actual cut flux, before any attempted simplification

Let C be an oriented smooth cut across the shell, with its boundary on the two zero walls; C is an integration surface, not an additional wall. With n_C its chosen normal, the actual flux is

    F_C = Im integral_C conjugate(u) partial_(n_C)u
        = Im integral_C conjugate(p-v_A) partial_(n_C)(p-v_A).  (4.4)

Using v_B=p in the shell gives, equivalently, the same expression with u=v_B-v_A. Expanding (4.4) keeps all three terms:

    F_C = k integral_C d dot n_C
          + Im integral_C conjugate(v_A) partial_(n_C)v_A
          - Im integral_C [conjugate(p) partial_(n_C)v_A
                            + conjugate(v_A) partial_(n_C)p]. (4.5)

The second term and the full interference term are actual source-dependent quantities. The Dirichlet condition on the boundary curves of C does not set either integral to zero. No source sign, smallness estimate, or positivity of a cross-return kernel has been assumed.

For an explicit source-only expression, put eta=q_B^p on partial B and eta=-q_A^p on partial A, so u=S eta in the shell. Trim C a distance epsilon from its boundary curves and call the remaining surface C_epsilon. It is a positive distance from both source walls. Define

    K_(C_epsilon)(y,z)
       = integral_(C_epsilon) conjugate(Phi_k(x,y))
                                  partial_(n_C,x)Phi_k(x,z) dS_x.

Then exactly

    F_C = lim_(epsilon down to 0)
          Im double_integral conjugate(eta(y))
                    K_(C_epsilon)(y,z) eta(z) dS_y dS_z.      (4.6)

For each epsilon Fubini is harmless; the limit is taken after composition, and exists because the actual u is smooth up to the walls. No unproved interchange at a source-wall singularity is needed. The imaginary part of the open-cut kernel in (4.6) has no sign supplied by the outgoing radiation condition. Radiation positivity is a different statement about an enclosing far sphere, not this open surface.

## Source bookkeeping for currents

The actual extended physical current is J_D=Im(conjugate(V_D) grad V_D), zero in D and equal to the physical current in its own exterior. Its divergence is zero distributionally because its trace factor V_D is zero on the layer source. The difference is

    J_A-J_B = Im(conjugate(w) grad w),                        (4.7)

since at every fluid point either V_B=0 or w=0. Thus this difference is compactly supported and divergence-free. This is a consequence of an assumed physical pair, not a physical realization theorem for arbitrary compact currents.

The layer currents themselves must not be treated as source-free: using v_D=p on its wall,

    div Im(conjugate(v_D) grad v_D)
             = -Im(conjugate(p) q_D^p) delta_(partial D).

In the physical current the interference terms cancel this surface divergence. Dropping these terms would manufacture precisely the unjustified source-to-flux simplification being tested.

## First nonautomatic substitution

The desired new input would have to infer a restriction on (4.4)-(4.6) from the full source equation (4.2) AND the two-wall matching. Neither the compact-current identity (4.7) nor the nonradiating difference (4.3) does that. The next file tests the exact cut-energy balance without making this substitution.

## Dependencies and reproduction

Everything is derived from the physical PDE and the displayed outgoing fundamental solution. Standard exterior uniqueness/regularity are the same classical dependencies already exposed in M8. No external paper theorem is used. To reproduce: calculate the distributional Laplacian of the zero extension, verify the source signs and far-field normalization, and substitute the SAME q_A^p,q_B^p into (4.4). There is no numerical or finite-mode evidence.
