# B002: actual-source shell substitution, not a new theorem

AUTHOR_RESEARCH, standard exact diagnostic. This is saved during active work, not a stopping output.

## Same physical object and normals

Write D_A compactly contained in D_B for the proposed smooth connected materials with connected complete boundaries and own exteriors. Omega=D_B minus cl(D_A) is the complete connected shell. The normals nu_A,nu_B point out of their materials; the shell normal is nu_B on B and -nu_A on A. The incident p=exp(ik d.x) is fixed with coefficient one.

The outer field is its actual physical response U_B=p+s_B on G_B, not an extension assigned in solid. Let Lambda_B^ext be the actual outgoing exterior Dirichlet-to-Neumann map with derivative nu_B. The determined Cauchy normal is exactly

    q_B = partial_nu_B p - Lambda_B^ext(p|B).                 (B1)

No incidence parameter or free density occurs on the right.

## Retain the complete shell kernel

Let E=ker(-Delta_Omega^D-k^2), over the reals. If E=0 there is no nonzero return. Otherwise take ANY complete real L2-orthonormal basis phi_1,...,phi_m of E, including the whole multiplicity. This is an exact eigenspace at k^2, not a spherical-mode truncation. Put beta_j=partial_nu_B phi_j|B and

    G_ij = int_B beta_i beta_j,
    b_i  = int_B beta_i [partial_nu_B p-Lambda_B^ext(p|B)].

G is real positive definite: a zero quadratic form would give a shell eigenfunction whose value and normal vanish on all B. Local zero-extension and uniqueness for Helmholtz, then connectedness, force that eigenfunction to vanish; independence of the basis gives all coefficients zero.

The only possible returned shell field has coefficients c=G^{-1}b. Its exact unexplained residual is

    R_B = partial_nu_B p-Lambda_B^ext(p|B)
          - sum_j beta_j (G^{-1}b)_j.                       (B2)

This retains BOTH real source phases and all exterior/angular modes in Lambda_B^ext. It does not identify E with one eigenfunction or remove vortices.

## Exact equivalence and first physical gap

If a genuine complete zero-wall continuation exists then its eigenexpansion belongs to E_C, and equality of the actual outer Cauchy normal forces R_B=0. Conversely R_B=0 supplies v=sum_j c_j phi_j on the complete shell. Its value0 and normal q_B match U_B across B. Green's formula across B has no interface distribution. The glued field on G_A solves Helmholtz, has zero trace on all A, and has original p plus the SAME outgoing s_B at infinity. Exterior uniqueness identifies it as U_A. This is a strict-nesting statement only; it does not identify separate hidden-fluid branches in a nonnested pair.

The first unproved arrow is a useful actual-source constraint on R_B: prove that (B1) cannot lie in this complete physical shell trace space for the proposed geometry, or generate geometry for which it does. Neither finite multiplicity, positivity of G, time reversal, nor a necessary flux identity pays this arrow. No bound for R_B, root, near-root or new excluded geometry is asserted.

## Current continuation beyond the diagnostic

I tested whether actual far-field time reversal makes the finite-dimensional test contradictory. The complete prior C003 source at inputs/c107/corpus_text/36449cc5e36eda8c05205bc6678f8b334c9e86be.txt has now been read FULL. It proves precisely the two-cycle limitation and even supplies abstract reciprocal unitary analytic operator countertests without obstacle realization. Thus that amplification is rejected, not advertised as a new source condition.

The same targeted index has frequency/dilation transversality hits in C007/C082. Those are INDEX_ONLY at present and are not invoked. I am not replacing the current source-realization problem by that already signposted derivative route.

No numerical computation, public retrieval, service call or independent verification was used for this diagnostic. Reproduction is direct exterior linearity, finite-dimensional projection of the entire eigenspace, and distributional Cauchy gluing. These standard steps are not submitted as a carrying result.
