# B008: exact two-response correlation of A015's lawful half-step

AUTHOR_RESEARCH. FULL read of A/015_LAWFUL_REAL_TRIAL_AND_COMPLETE_DEFECT.md and C/010_BOUNDED_JOINT_SOURCE_FOLLOWTHROUGH.md. Same actual A,B,p as B006. Earlier files remain unchanged. This is a joint follow-through on A's explicit real trial, not another radius/current/source mechanism.

## 1. Keep the two correction targets distinct

B006 section5 analyzes the mixed term in a proposed trace correction dot F=-F+e. Its section6 separately tests a full far-field secant dot r=-r. These are DIFFERENT off-zero targets by(B11); neither is silently substituted for the other. The word 'stronger' introducing B006 section6 denotes the desired physical far-field target, not a proved implication between the two equations. The favorable inward-constant sign in section5 does not make the separate full-secant compatibility in section6 automatic.

## 2. Actual radiation operators on both complete walls

Let G_A be the full A-Dirichlet-to-far-field map and G_B=G. The complete actual preimages satisfy

    v=V_B|A,  r=-G_A v=G_B F.

Let J_A=Im Lambda_A^out and J_B=Im Lambda_B^out, as selfadjoint operators with the ACTUAL surface inner products. Polarization of outgoing Green flux gives

    J_A=k G_A*G_A,  J_B=k G_B*G_B.

They are not the imaginary parts of the total fields, and no source is independently chosen. Every term below is determined by U_A,V_B and their own full exterior response maps.

For ANY actual real normal speeds h_A,h_B,

    dot r=-G_A(a h_A)+G_B(b h_B),
    (1/2) d/dt ||r||^2
      =(1/k)[ int_A h_A Gamma_A + int_B h_B Gamma_B ],    (B23)
    Gamma_A=Re[(J_A v)conjugate(a)],
    Gamma_B=Re[(J_B F)conjugate(b)].

This identity already includes the complete moving-B term because it uses the PHYSICAL far-field derivative. It is independently consistent with B006(B12)-(B13), which write that derivative through the moving trace.

## 3. Substitute the actual A015 controls

Keep A015's fixed denominators D_A=|a|^2+k^2, D_B=|b|^2+k^2 and its full source quantities alpha_A=Re(conjugate(a)v), alpha_B=Re(conjugate(b)F). Its actual half-step is

    h_A=-alpha_A/(2D_A), h_B=-alpha_B/(2D_B).

Therefore its EXACT full residual derivative is

    (1/2) d/dt ||r||^2
       =-T/(2k),
    T=int_A alpha_A Gamma_A/D_A
        +int_B alpha_B Gamma_B/D_B.                    (B24)

Equivalently, for A015's complete e=(r_B-E r_A)/2,

    Re<r,G_B e>=||r||^2-T/(2k).                         (B25)

Thus this specified trial has strict infinitesimal full far-field descent EXACTLY when T>0. It is not enough that its pointwise wall preimages decrease in modulus. This is a full-source condition on BOTH actual responses, with all angular modes and all nonlocal transfer retained.

## 4. Attempted source estimate, and the remaining difference

The OLD optical source conditions control

    int_A Im(conjugate(a)v)
      =int_B Im(conjugate(b)F)=k||r||^2.

Those are neither Gamma_A nor Gamma_B. In(B24), the nonlocal J_A and J_B occur BEFORE multiplication by the actual normal responses and the real projection. Positivity of J_A,J_B supplies <J_A v,v>>=0 and <J_B F,F>>=0; it does not by itself control either of the differently projected correlations in T.

The direct absolute-value estimate is

    |int_A alpha_A Gamma_A/D_A|
      <= ||alpha_A/sqrt(D_A)||_2 ||Gamma_A/sqrt(D_A)||_2,

and likewise on B. It loses the needed sign. No estimate has been found comparing the actual transverse/nonlocal correlation to the retained longitudinal part so as to give T>0. No abstract positive-matrix counterexample or freely assigned density is claimed to describe this physical state; the value/sign of the ACTUAL T remains unknown.

## 5. Check a source-coherent change of trial rather than assume the sign

For comparison only, the radiation-weighted real directions

    h_A^rad=-Gamma_A/(2k D_A),
    h_B^rad=-Gamma_B/(2k D_B)

are determined by the same actual fields and are smooth even at normal zeros. The extra k makes their units agree with A015's velocities. Substitution into(B23) gives the exact nonincrease

    (1/2) d/dt ||r||^2
      =-[ int_A Gamma_A^2/D_A+int_B Gamma_B^2/D_B ]/(2k^2). (B26)

This is the ordinary physical shape-gradient direction, not a new inverse or a realization mechanism. It does NOT establish a strict or quantitative gain at the unspecified actual A: one must prove that the displayed numerator is nonzero (and quantitatively useful), and pay the strong geometric and nonlinear costs. We have not shown that both Gamma functions cannot vanish at a nonmatch. No abstract stationary pair is asserted physical either. Replacing an unproved T sign by this standard descent formula therefore does not complete the task.

## 6. First unsupported arrow after this bounded attempt

For the ACTUAL A015 half-step, prove T>0 with a useful strong bound on the full defect and geometry, or pay a concretely better real trial on these same actual fields. B24-B25 isolate its exact two-response nonlocal correlation; the supplied source identities do not bound it. The radiation-weighted variant has only the conditional strictness/geometry statement in B26. There is no new protected state, non-diagonal contraction, finite step or matched pair.

Reproduction uses the exact actual-source relations r=-G_Av=G_BF and the polarized outgoing flux for each own complete wall. All calculations are symbolic. No numerical field, radius change, density optimization, source scan, service call or verifier submission occurred. Standard shape-gradient and optical identities are explicitly not proposed as standalone carrying output.
