# A004 — source-specific center shear and the whole signed block

## 1. Complete two-real-row main part

Use the exact A002 uncentered definitions, a_l=a0+ell aP, b_l=b0+ell bP, gR=Re fP_mu and gI=Im fP_mu. Before deleting any row, the two infinite real blocks are

    Im B_ell = [-Im E M_a_l+ell M_gI D_A]h_A
               +[M_Im(b_l)-ell M_gI D_B]h_B+Im(C_*eta),

    P_ge1 Re B_ell =P_ge1{[-Re E M_a_l+ell M_gR D_A]h_A
               +[M_Re(b_l)-ell M_gR D_B]h_B+Re(C_*eta)}.   (S1)

Append dc/t0, apply the exact old N only as a bounded output identification, and retain A002 means, gauge and center conversion. Formula (S1) contains the two complete signed wall columns and all four source columns on X->Yraw. It does not assume a pointwise normal sign or eliminate h_B. The degree0 imaginary row, degree1/2 real rows and every high degree remain. There is no Pi_N truncation in (S1).

The imaginary outer block is K_B=M_Bell-ell M_gI D_B, Bell=Im b_l. If Bell^-1 is a bounded multiplier, then

    K_B=M_Bell(I-ell M_(gI/Bell)D_B).

For A=ell M_(gI/Bell), B=D_B, invertibility of I-AB is equivalent to that of I-BA, with (I-AB)^-1=I+A(I-BA)^-1 B and the reversed identity. This is the precise bounded equivalence to the eliminated O_ell in C113, on the named spaces. It applies ONLY after the actual Bell reciprocal premise. If that premise fails, (S1) still exists. Even failure of the outer-block inverse does not decide invertibility of the coupled full system; its h_A and finite source columns are still present.

Keeping h_B therefore provides a genuinely unsimplified complete main operator, but not a newly proved sign or lower bound. Its actual kernel and cokernel away from the anchor are not determined by the old Schur chart. No Fredholm index, normality, compactness or finite-rank reduction is asserted.

## 2. A usable exact alignment of the center feedback with the real phase column

A002 (A17)–(A18) retains the full off-zero physical recentering term. On the fixed slice,

    Delta_center B=-i ell fP ell_c(h_A).

The actual real phase column is exactly C_chi,*=-i t0 fP. Therefore the center term is in this EXISTING source column with the exact real coefficient ell ell_c(h_A)/t0:

    B_ell^c(x)=B_ell(S_ell x),
    S_ell(h_A,h_B,c,u,eta_chi)
       =(h_A,h_B,c,u,eta_chi+(ell/t0)ell_c(h_A)).         (S2)

No source is added: (S2) is a change of the complete real input coordinates. The inverse subtracts the same scalar. The geometry speeds are unchanged in this shear before physical centering, and the two lower rows dc/t0 are unchanged. With the Hilbert product norm,

    ||S_ell||, ||S_ell^-1|| <=1+|ell| C_center/t0,          (S3)

where C_center is the actual norm of ell_c on A_sigma^p0. It includes the real volume and boundary density. This coefficient can be large; the t0 factor is not reset. Converting back to the physical phase derivative gives the exact added rate

    Delta(dchi)=(ell/t)ell_c(h_A)
                =[(t-t0)/((1-t0)t)] s,
    s=ell_c(H_A).

This alignment follows from the fixed original plane (partial3-i)p=0 and the actual diagnostic phase derivative, not a free phase choice. It is useful because the center feedback cannot create or remove a kernel by itself in this completed real source system: after the SAME fixed output frame identification, kernels correspond under S_ell^-1 and ranges/cokernels coincide. The inherited physical cost (S3) remains. This does not imply the uncentered system itself is invertible.

## 3. Projection/frame qualification that must not be omitted

If the actual anchor barycenter in the uncentered chart is z*, the centered trace derivative is e^(-iz*)B_ell^c. A FIXED centered P0 therefore gives

    J_centered=(P0 e^(-iz*) B_ell S_ell,dc/t0).

Its exact shear comparison is with J_unc,sameframe=(P0 e^(-iz*) B_ell,dc/t0), not automatically with (P0 B_ell,dc/t0). Multiplication by a unit complex scalar before dropping a real constant is not a row automorphism on arbitrary Yraw: the missing one-dimensional direction rotates. At a full zero the projections are boundedly equivalent on the physical flux hyperplane exactly when their respective weighted constant coefficients are nonzero. On the rotated convention that coefficient is

    Omega0^center=integral_B Im(e^(-iz*) b0)dS.             (S4)

If one formulates the whole problem directly in the fixed centered anchor frame, use the actual translated sources m_z*,h_z*,r_j,z* and corresponding normals from the start; the formulas above hold there with no omitted phase. The old inverse can then be reused only with its matching actual-domain/projection hypotheses. Neither the root seed estimate in the uncentered phase nor the assertion |e^(-iz*)|=1 by itself proves a nonzero value of (S4).

Thus the correct full statement is a bounded shear equivalence at one fixed output frame, plus a separately checked projection chart if a different frame is selected. The shear itself has no reciprocal-normal premise and remains valid if Bell vanishes. It does not require changing the attained anchor, theta labels, source center or physical p.

## 4. Hostile actual-direction test of a tempting flux simplification

At fixed geometry the real phase direction has delta Fbar=-i t fP and delta bbar=-i t bP. Green pairing with the whole zero-anchor field gives integral conjugate(fP)b0 dS=0 (both inner traces and anchor outer trace are zero). The two OFF-ZERO terms in the flux derivative are therefore

    Im integral conjugate(delta Fbar)bbar dS
           =t beta ell Re integral conjugate(fP)bP dS,
    Im integral conjugate(Fbar)delta bbar dS
           =-t beta ell Re integral conjugate(fP)bP dS.    (S5)

They cancel. The real pairing is the actual shell energy integral of P*; it is not a positive norm and its sign/nonvanishing is not determined here. Dropping the second term would impose its vanishing for this actual direction when ell!=0. That is an additional unproved assertion. This test neither asserts a counterexample at the fixed state nor silently assumes the pairing nonzero. It pinpoints exactly the missing implication in the proposed deletion, with all fields tied to the same physical object. Moving-area terms are zero in this special fixed-geometry test only; they remain in general variations.

## Dependencies and scope

Complete proof: A002 physical derivative, actual phase column, center identities; ordinary bounded two-factor algebra for the explicitly displayed operators. Kernel and cokernel claims in section2 are exact consequences of the explicit invertible shear, not Fredholm assumptions. The scalar functional C_center is finite in the actual old chart but no favorable numerical value is claimed. The first open joint-bound arrow in A002 is unchanged. The old VP nonvanishing claim stays WITHDRAWN/UNKNOWN.

## Append-only cost interpretation addendum

Read 006_PHYSICAL_CENTER_COST_ADDENDUM.md before using S3 in a physical estimate. S3 remains a correct identified-coordinate bound, but composing in the actual order D_t^-1 S_ell^(+/-1) cancels its apparent physical 1/t0 factor and gives <=2+2||ell_c|| on the prescribed t interval. The full output/frame qualification above remains; no J_ell inverse follows. A007 records the unchanged cyclic defect and the specific C004 Taylor/wording scope repairs found in the requested author comparison.
