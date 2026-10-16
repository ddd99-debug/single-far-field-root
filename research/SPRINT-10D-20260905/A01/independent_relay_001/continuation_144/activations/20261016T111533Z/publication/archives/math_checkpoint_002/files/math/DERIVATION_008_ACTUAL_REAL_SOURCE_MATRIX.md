# Actual real-source compatibility and a strictly positive two-phase matrix

AUTHOR_RESEARCH. This is a different calculation from moving the post005 lens. It uses only the same actual two-wall field and its full sharp. No second physical illumination is prescribed. It does not establish T_QN or a successor representation.

## Statement and hypotheses

Assume an actual equal-data pair in the exact T_QN class, solely for deriving necessary conditions. Write q_E=q_{1,E}+i q_{2,E}, with REAL q_{j,E}, E=D,K, using the material-to-fluid normals. Let

    F_j(theta)=-1/(4 pi) integral_GammaE q_{j,E}(v) exp(-i kappa theta.v) dS_v,
    H_j(y)=integral_GammaE J_kappa((y-v)^2) q_{j,E}(v) dS_v.

The expressions are independent of E, as proved below. Define

    H=H_1+i H_2,  Hbar=H_1-i H_2,
    v_1=cos(kappa delta.y)+Hbar/2,
    v_2=sin(kappa delta.y)+i Hbar/2.                       (R1)

Here the bar in Hbar specifies the conjugated ORIGINAL density; it is not complex conjugation at a complex target. Then v_1,v_2 are proved entire Helmholtz waves bounded on real space, and

    Re V_E=v_1-S_+q_{1,E},
    Im V_E=v_2-S_+q_{2,E}                               (R2)

on real space, with V_E the actual zero-extended total field. Moreover the Hermitian matrix

    M_{jl}=integral_S2 F_l(theta) overline(F_j(theta)) dtheta

is REAL SYMMETRIC and strictly positive definite. Consequently no nonzero constant linear combination c_1 H_1+c_2 H_2 can vanish on the COMPLETE real Gamma_D. Equivalently, the same holds for c H+d Hbar.

These are actual source constraints. They do not claim that an arbitrary post005 correction belongs to this two-dimensional class or preserves Gamma_D on return.

## 1. Same shell, same real densities, same entire incident combinations

The actual full Green formulas, including the original plane compensation, give on all real space

    V_E=p-S_+q_E,
    overline(V_E)=p^- -S_-overline(q_E)
                =p^-+Hbar_E-S_+overline(q_E).           (R3)

The interior identities in (R3) are the REAL interior single-layer evaluations from002/004; they are not exterior branch identifications. The complete actual compact shell is V_D-V_K=e 1_(K\D). Its real and imaginary parts therefore satisfy

    L(Re e 1_(K\D))=q_{1,D} delta_GammaD-q_{1,K} delta_GammaK,
    L(Im e 1_(K\D))=q_{2,D} delta_GammaD-q_{2,K} delta_GammaK. (R4)

Testing these compact distributions against either a real-frequency plane wave or the entire homogeneous J kernel proves separately

    F_{j,D}=F_{j,K},  H_{j,D}=H_{j,K}.                  (R5)

There is no independent loading of either wall. Adding and subtracting (R3) gives exactly (R1)-(R2). In particular

    v_1+i v_2=p,  v_1-i v_2=p^-+Hbar.                  (R6)

Every H_j is entire by the power series for J and bounded on real space by its sphere integral with the smooth actual amplitude F_j. Thus the entire/bounded assertion for v_j has been paid BEFORE using007. The real fields in (R2) are not asserted to be entire, and v_j do not individually have zero wall traces. Ordinary interior resonances remain possible throughout.

## 2. Reality and exact wall pairing

Since q_{j,E} is real,

    F_j(-theta)=overline(F_j(theta)).                   (R7)

Changing theta to -theta in the Gram integral shows M_{jl} is real; Hermitian symmetry then makes it symmetric. Directly from

    J_kappa(y-v)=i kappa/(8 pi^2) integral_S2 exp(i kappa theta.(y-v)) dtheta

and the definition of F_j, keeping the complete original wall, one obtains

    integral_GammaE q_{j,E}(v) H_l(v) dS_v=2 i kappa M_{jl}. (R8)

Indeed H_l(y)=-i kappa/(2 pi) integral F_l(theta) exp(i kappa theta.y) dtheta and the remaining wall integral is -4 pi overline(F_j(theta)). All source densities in (R8) are the actual real components of q_E, not arbitrary test loadings.

## 3. Strict rank: the exact place where007 is consumed

Suppose first that a nonzero REAL vector t=(t_1,t_2) satisfies t_1 F_1+t_2 F_2=0. For each E the outgoing potential S_+(t_1 q_{1,E}+t_2 q_{2,E}) has zero full far field and therefore vanishes throughout the connected real exterior by the same Rellich/unique-continuation input already used for the actual fields in002. Set

    v_t=t_1 v_1+t_2 v_2,
    V_t=t_1 Re V_E+t_2 Im V_E.

Equation (R2) identifies v_t=V_t in G_K. The right side has zero trace on Gamma_K. The left side is, by section1, an ENTIRE Helmholtz wave BOUNDED on real R3. This is an actual member of precisely the class in packet007 A, so007 yields v_t=0. No broader entire-field theorem is invoked.

It follows that t_1 Re u_K+t_2 Im u_K=0 on G_K. Along x=r delta the physical radiation estimate from the fixed compact actual source gives

    0=t_1 cos(kappa r)+t_2 sin(kappa r)+O(1/r).          (R9)

A phase alpha with t_1 cos alpha+t_2 sin alpha=sqrt(t_1^2+t_2^2)>0 and the sequence r_n=(alpha+2 pi n)/kappa contradict (R9). Thus no nonzero real vector annihilates F_1,F_2.

If a COMPLEX vector annihilates them, (R7), conjugation and theta->-theta also give the conjugate vector as an annihilator. Its real and imaginary parts are real annihilators, so both are zero. Therefore F_1,F_2 are complex linearly independent. This proves strict positive definiteness of M.

The proof has not assumed simple spectrum, removed any interior eigenfunction, or converted a plane's angular delta into an L2 amplitude. The only bounded-entire rigidity call is the explicitly constructed v_t under the assumed null far-field combination.

## 4. Whole-wall sensitivity and a scalar equivalent

If W=c_1 H_1+c_2 H_2 vanishes on the complete Gamma_D, pairing against q_{1,D} and q_{2,D} and using (R8) gives M c=0. Strict positivity forces c=0. The invertible change of basis H=H_1+i H_2, Hbar=H_1-i H_2 gives the asserted version for H,Hbar. This is valid for arbitrary smooth D in the task; it uses the COMPLETE wall, not analytic continuation on an unproved analytic D.

Let F=F_1+i F_2 be the original actual far field and put

    A=integral_S2 |F(theta)|^2 dtheta,
    B=integral_S2 F(theta) F(-theta) dtheta.

By (R7), F_1=(F+overline(F(-theta)))/2 and F_2=(F-overline(F(-theta)))/(2i). Direct expansion gives

    M_11=(A+Re B)/2, M_22=(A-Re B)/2, M_12=Im B/2,
    det M=(A^2-|B|^2)/4>0.                             (R10)

Thus the antipodal phase-correlation inequality is STRICT for this actual reference scattering field. No uniform numerical lower bound is claimed as kappa,delta,D vary.

## 5. What this does and does not pay

This calculation excludes a slightly larger proposed return class than a fixed multiple of H alone: if an independently established return differs by c H+d Hbar AND preserves the complete actual D wall, its coefficients must both be zero. It supplies neither that return law nor preservation of the D trace. The unchanged physical plane appears explicitly in (R6) and in the contradiction (R9).

The common correction after005 still need not belong to span{H,Hbar}. In particular the singular C contribution left on the new face of DERIVATION_007 has not been placed in that class. Treating this rank result as that missing classification would be circular. No packet or fresh review is requested for this interface calculation.

First open arrow for this branch: show, from the same actual two-wall continuation, that its unpaid common correction has a return or pairing constrained by (R8), rather than assuming membership or zero-wall preservation. The overall first open arrow remains a paid successor carrying and controlling that correction.

## Dependencies and reproduction

Complete actual002 representation and its standard Rellich input; the same compact shell distribution from DERIVATION_001/003; complete004 source-period normalization; packet007 A, whose statement, FULL proof, complete dependency file and actual response have now been read. The new calculations are (R1)-(R10) and the precise conditional use of007. They can be reproduced by adding/subtracting (R3), applying L to the compact real shell components, and expanding the displayed finite sphere integrals. No floating computation, search theorem, auxiliary illumination, author verifier, or acceptance is used.
