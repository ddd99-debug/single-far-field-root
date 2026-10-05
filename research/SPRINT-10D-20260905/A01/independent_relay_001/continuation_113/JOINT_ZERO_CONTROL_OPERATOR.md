# C113 complete joint zero-control operator — author synthesis001

Status: reconstructed author equations and quantitative tests; NO full joint certificate, NO new exact state. The shared object is U002 in ACTUAL_TUBE_AND_SOURCE.md. The OLD C111 anchor remains S(tau/4). All equations are first uncentered; the one true barycenter translation is applied afterward.

## Actual raw map and legal original-t row identification

Let m=-iH0(a)j0, h=-iH3(a)j3P3, Q_j=e^(i chi)zeta r_j, zeta=u+iv, v=1/10. The physical incident is
I=(1-t)e^(i chi)(m+zeta h)+tp+e^(i chi)zeta sum c_j r_j,
and U=I+P_A[-I|A], with the whole outgoing scattered part. The phase-normalized trace is
F=M_G Jsrc, Jsrc=(1-t)(m+zeta h)+t e^(-i chi)p+zeta sum c_j r_j.
M_G is the actual complete inner-soft response followed by the actual B trace.

The joint nonlinear object is still (full wall equations,c/t), with original t. In every fixed-t anchor comparison now use the legal output identification
R_t=diag(I_upper,(t/t0)I_2).
Thus its lower residual and derivative are c/t0 and dc/t0, while its zero set remains c=0. If varying t, differentiate R_t as well. A006 proves why the unrescaled test cannot be strict on the included t=t0/2 slice; that coordinate defect is repaired, not counted as physical obstruction.

At fixed geometry the full source columns of the raw diagnostic are
L_u=(1-t)M h+sum c_j M r_j,
L_chi=-it e^(-i chi)M p,
L_cj=zeta M r_j.
They include c_j DQ_j and the -iF phase derivative before cancellation. All responses have their actual infinite tails.

## Exact transport-inclusive physical derivative

Use material-outward normals and phase-normal data a=e^-i chi partial_nA U, b=e^-i chi partial_nB U. For current normal velocities H_A,H_B and explicit source/control load L,
DF=-E(a H_A)+b H_B+L-F_mu w,
w=D_B H_B-D_A H_A.

Here ell_B=sqrt(J_1), ell_A=sqrt(J_Q), and in even angular Fourier coordinates
D_B=sin(theta) Hper C_D M_(1/ell_B),
D_A=sin(theta) Hper S_D M_(1/(Q ell_A)),
C_D(n)=(1+Q^(2n))/(1-Q^(2n)),
S_D(n)=2Q^n/(1-Q^(2n)), n>=1.
Both vanish at n=0; the means are NOT discarded:
Qdot=Q(A0-B0), f0=B0,
with A_n,B_n the coefficients of H_A/(Q ell_A), H_B/ell_B. This is the exact full Laurent realization. The inner tangential contribution is zero because the whole inner trace is zero; the outer contribution is the displayed -F_mu w and is generally nonzero.

The complete Legendre/Chebyshev norm derivation in A007(59)-(61) gives, at the actual positive input/output widths sigma and H,
||D_B||<=dB, ||D_A||<=dA,
with explicit convergent constants and exact inner Q^n gain. These are same-width order-zero maps when the actual geometric multipliers are paid. They are not smoothing remainders.

Freeze the current physical row operation R f=Re f-(u/v)Im f, S f=Im f/v, J_b=S-(Sb/bR)R. It is applied AFTER differentiating F. It is not the derivative of the moving nonlinear coordinate J_b F.

Put r_mu=R F_mu, j_mu=J_b F_mu and add the actual inhomogeneous F to L when solving a correction. The exact R equation yields
H_B=H_B^0+(r_mu/bR)w,
H_B^0=bR^-1[R E(a H_A)-R L],
O w=[D_B M_(bR^-1)R E M_a-D_A]H_A-D_B M_(bR^-1)R L,
O=I-D_B M_(r_mu/bR).

If kappa=dB||M_(r_mu/bR)||<1, O^-1 is paid by its geometric series. If this is not proved, its kernel/cokernel must remain; it is not set to identity. The remaining J equation is exactly A007(66), with ALL physical low/high rows and all four finite control/parameter coordinates. The weighted physical constant is recovered only after a full actual re-solve and its nonzero flux test.

The norm estimate A007(67) retains the entire feedback:
||Delta L_transport|| <= N0 |c_proj| J0 G/(1-kappa)
                         {dB B0 r(E0 A0+C_L)+dA},
G=||M_(F_mu)||, r=1+|u|/v, c_proj=v alpha/gamma.
Every factor refers to its declared complete norm. No smallness of G on full U002 has been proved. The changed ordered principal in A007(70), including the Legendre/Chebyshev factor R_(H,sigma), must accompany the nonzero residual. Keeping only the zero-state principal would omit a real operator term.

## Weighted constant, center and physical domains

For the actual response, Im integral_B conjugate(F)b dS=0. A frozen-row solve that leaves zeta_old c_* has, AFTER the new physical re-solve,
F_new=zeta_old c_*+Remainder,
beta_test=integral_Bnew Im(conjugate(zeta_old)b_new)dS.
Only a paid beta_test!=0 controls c_* by ||b_new||_L1||Remainder||_C0/|beta_test|. Replacing zeta_old by zeta_new without its difference is invalid. All true area and normal changes stay in beta_test.

The center is the actual inner volume barycenter, not an extra load. Its rate uses integral_(centered A) x3 H_A/Vol(A), both walls translate together, and the incident gains s(partial3-i)I once. The off-zero tangential transport and diagnostic phase are retained. A field is evaluated only in its own exterior or in the true shell fluid.

Both materials in U002 are complete smooth radial ball-like solids, with entire connected boundary and connected exterior, hence lawful SC and CB subclasses. This lawfulness does not provide equality of responses. The exterior sphere condition remains the complete inhomogeneous incident condition in every l,m; only the scattered field is outgoing.

## New upper estimates versus the still-unpaid lower certificate

Lead004/004a derive an actual symbolic conormal difference from the full rotated variational problem, with correct r=0,4 orders. B004 provides a separate farther-fluid capped-Green comparison; its annulus fits but quantitative far-foliation/ordinary-forward constants and large amplification remain. A005/A007 give a complete positive test on the actual frozen-geometry phase slice, using old anchor data. None establishes a favorable full-U jointly scaled lower bound or a new state.

The two remaining certificate routes retain all finite feedback:
1. a paid ordered principal plus one-sided OUTPUT remainder, right-normalized with every finite row/control/gauge and Pi_N E Q_N;
2. the row-identified actual old joint inverse plus an independently bounded full upper-block difference.
No input-tail rate, O(N^-2) return, missing low row, or two-by-two replacement is used. In both cases actual favorable inequalities are still unproved. The signed same-source follow-through is being completed before the final decision.

This document is the full linearization used for the synthesis. Consequently its EXACT nonlinear remainder does NOT add the already-included T_B.grad F once more. The normal/source-only variant is recorded separately in OFF_ZERO_CLOSURE_AND_LEDGER.md.

## Final appended adjudication after A008 and C007

The earlier sentence saying the signed follow-through is being completed is superseded by the returned A008. Its fixed-geometry t-family identification D_t=diag(beta I_h,I_dc,beta I_du,(t/t0)I_dchi) has inverse norm at most two on the entire proposed t slice. Its equations (86)-(88) retain the signed paired-normal defect, source feedback and full transport. The favorable uniform inequalities (89)-(90) remain unproved, including at lambda=1; no protected region is inferred. FINITE_FEEDBACK_CERTIFICATE.md records this completed test and its exact boundary.

C007 is the final exact scheme qualification: the full A007 solve uses remainder S1/S3 and coefficient S6, with no extra linear transport term. C005 remains unchanged and its R3 is explicitly normal/source-only. Lead004 must be read with 004a and 004b. All current new derivations remain author research; zero nonauthor review and zero service mathematical verdict apply to them.
