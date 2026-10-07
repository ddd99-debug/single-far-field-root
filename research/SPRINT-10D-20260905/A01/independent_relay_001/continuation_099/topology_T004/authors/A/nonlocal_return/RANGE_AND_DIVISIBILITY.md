# Source-specific real reachability after one-phase elimination

This exact characterization separates two gates which a nonlocal construction must actually satisfy. It proves no inverse or general attainability, and it is not based on compactness of separated-wall propagation.

## Fixed current actual pair

Let closure(D_-) be compactly contained in D_+, with smooth boundaries and connected physical exteriors. Fix the original k,d,p, solve the actual U_-=p+s_-, and set

    q_-=partial_nu- U_- on Gamma_-,
    F=U_- on Gamma_+,
    q=partial_nu+ U_- on Gamma_+.

For a smooth complex z on Gamma_+, let P_+z be the UNIQUE outgoing exterior Dirichlet solution in G_+. Define C to be the set of those z for which P_+z extends as the SAME smooth Helmholtz solution through the entire physical shell to all of G_-, smoothly up to Gamma_-. This is source-specific outgoing continuation; it is a condition to prove, not a consequence of analytic z. When it exists the continuation is unique by connected unique continuation. Write Bz for its inner trace.

Define the real smooth ideal

    I_R(q_-)={q_- h : h in C-infinity(Gamma_-;R)}.

No division at q_-=0 is built into this definition. The precise real inner-wall trace range is

    Range_R K = { z in C : Bz in I_R(q_-) },
    K h=Tr_Gamma+ P_-[-h q_-].                         (A-R1)

The harmless minus sign does not change I_R. To prove necessity, continue the actual w_h=P_-[-h q_-] itself. For sufficiency, if Bz=-h q_- with h real smooth, outgoing uniqueness on G_- identifies the continued field with w_h. This retains all angular modes, every old boundary component and the actual original field.

The realizing real control is unique: q_- is nonzero on a dense subset of every wall. Otherwise an open patch has both U_-=0 and q_-=0; zero extension and Helmholtz unique continuation contradict the fixed incident plane. Thus q_-h determines h by continuity.

## Why pointwise phase tests are not enough at zeros

Where q_- is nonzero, membership is equivalent to Bz/q_- being real. At its zeros, Bz=0 is necessary but not sufficient for smooth divisibility: the quotient must extend as a SINGLE real C-infinity function with all required jets. For example, in an abstract local scalar chart, q(t)=t^2 and b(t)=t pass reality and zero-value tests but b/q=1/t is not smooth. This example concerns the algebraic test only; it is not asserted to be an actual physical conormal. The full ideal membership avoids that error.

## The exact range after an actually established one-phase branch

Suppose a particular actual pair and fixed smooth unit multiplier mu have already achieved Re(mu F)=0 and a=Re(mu q)>=kappa>0 on the whole wall. These are explicit prerequisites, not claims about the numerical family. Put b=Im(mu q). For an inner response trace z, eliminating the first phase with the real normal velocity

    h_+=-Re(mu z)/a

leaves

    Pi z=Im(mu z)-(b/a)Re(mu z).

Consequently the complete reachable linear second-phase set at THIS proven branch is

    { Pi z : z in C and Bz in I_R(q_-) }.               (A-R2)

Equations(A-R1)--(A-R2) are necessary and sufficient descriptions, not a claimed solution for an arbitrary or actual target. For a proposed trace z the exact cost is the norm of the unique smooth real quotient h_-=-Bz/q_- (interpreted through the ideal at zeros), together with the displayed h_+. For instance ||h_+||_infinity<=||z||_infinity/kappa. Higher norms retain derivatives of1/a. No norm bound for the inner quotient, no same-space right inverse and no finite nonlinear endpoint are inferred.

If a is not uniformly positive or q=0, this elimination is unavailable; use the two real equations z+q h_+=target directly. No real equation is dropped at q=0.

## A nonlocal candidate that passes continuation but fails real divisibility

Choose any actual smooth axisymmetric radial body about d and a unit e perpendicular to d. The exact outgoing field w=partial_e^2 U_- is already defined throughout G_-, because partial_e^2 p=0. Its outer trace therefore passes the continuation gate in(A-R1), with every mode included. PROOF.md proves that w|Gamma_- does NOT belong to I_R(q_-). This is a source-specific failed return, not a generic smoothing argument. It supplies a concrete test of the second gate even when the first gate is perfectly satisfied.

The finite two-translation average tested in PROOF.md is the nonlinear version of this outgoing direction. Its optical deficit supplies an independent obstruction to ANY exact material endpoint and an explicit positive repair cost. General joint real-wall schemes which change that prescribed averaged far field remain outside the exclusion.
