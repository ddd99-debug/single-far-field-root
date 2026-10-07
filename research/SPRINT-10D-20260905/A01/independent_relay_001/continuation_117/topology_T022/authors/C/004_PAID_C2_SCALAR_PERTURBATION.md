# C117 author C derivation 004 — source-resolved C2 scalar perturbation

Purpose: complete the perturbation implication in 002 on its actual old FORWARD geometry domain, using only source-independent forward estimates whose full proof was read. This is an explicit estimate, not a new two-wall state or complete real inverse, and not the main-stage carrying theorem. Ordinary Green/shape identities are credited REUSE.

## Defined spaces and old forward dependency

Let X:S2->R3 be an actual embedding in the OLD sufficiently small C2 ball about X0=b omega, eta=||X-X0||_C2<=eta_f. The cutoff maps in C095 an:variational give actual exterior diffeomorphisms, identity on an enclosing sphere, and full outgoing inverses with all DtN modes. The source-independent, area-weighted conormal satisfies

    Lambda_X=j_X T_B,
    ||Lambda_X-Lambda_0||_(H1/2->H-1/2)<=C_Lambda eta. (P1)

This is exactly the old signature; no undifferentiated higher-order gain is assumed. Use fixed reference S2 Sobolev norms and bilinear dual pairing. Let n1=||1||_H1/2, N0=||Lambda_0 1||_H-1/2. All pairings below contain j_X through Lambda_X and are in reference area. They are not physical unweighted L2 assertions.

Let K be one fixed real compact containing the old geometry ball and its interior interpolation maps. The actual q0,p,Qj are entire, hence have finite C2(K) norms. Their X_L bounds in 002 give finite bounds on K and a fixed larger complex compact when 3 sup_K|x|<L with the required source margin. No incidence amplitude smallness is required in the forward linear problem (P1).

## Exact actual-source functional

For J any one of these actual entire sources, or their actual real-control combination, denote J_X=J composed with X. Bilinear reciprocity and the divergence theorem give

    Phi_X(J)=integral_(boundary B)partial_n U_B[J]dS
            =-integral_(solid B)J dx - <Lambda_X1,J_X>. (P2)

For the actual inner-solved residual R=Tr_B U_A[I] and its pullback R_X,

    integral_B partial_n U_A[I]dS=Phi_X(I)+<Lambda_X1,R_X>. (P3)

Only entire J is integrated inside solid B. All scattered-field evaluations occur on their own exterior or its boundary. The constant test 1 is a boundary datum for an actual outgoing test field; it is not an extra incident control.

## Explicit finite constants and proof of perturbation

For this fixed small embedding ball there are finite geometric constants C_V,C_T,C_D satisfying

    |integral_B J-integral_ball_b J|<=C_V eta ||J||_C1(K),
    ||J_X||_H1/2<=C_T ||J||_C1(K),
    ||J_X-J_X0||_H1/2<=C_D eta ||J||_C2(K).            (P4)

These estimates need no unknown field. Extend X-X0 into the ball by a fixed smooth radial cutoff vanishing near the origin. For eta_f small its C1 norm is small, so the extension Theta is an interior diffeomorphism. Change variables in the volume integral: J(Theta)det DTheta-J has the stated C1 bound. For traces the mean-value formula bounds J_X-J_X0 and its first tangential derivative by eta times C2(K). The fixed compact S2 C1->H1/2 bound proves P4. All constants are determined by the chosen cutoff, radius and fixed norm conversions.

Subtract (P2) at X and X0 in the exact order

    Phi_X(J)-Phi_0(J)
     =-(volume difference)
       -<(Lambda_X-Lambda_0)1,J_X>
       -<Lambda_0 1,J_X-J_X0>.

P1 and P4 prove

    |Phi_X(J)-Phi_0(J)|<=C_Phi eta ||J||_C2(K),
    C_Phi=C_V+C_Lambda n1 C_T+N0 C_D.                 (P5)

This is a paid functional inequality on the OLD forward chart, with defined finite constants. It has no arbitrary-source real inverse assumption. It does not give a numerical value of C_Lambda or claim a larger forward chart. Since

    ||Lambda_X1||_H-1/2<=N0+C_Lambda eta n1=:N_X,

the exact full-source/residual bound is

    beta_A >= beta_round
      -|zeta| C_Phi eta M_I
      -|zeta| N_X ||R_X||_H1/2,
    M_I=(1-t)||q0||_C2(K)+t||p||_C2(K)
                          +sum |c_j| ||Qj||_C2(K).   (P6)

Every source term, including each deformed Q response, is retained. On 0<=t<=1/2 the exact margin beta_round>17181/71000 from 002 applies. For any given bound |c|_1<=C_c put M_*=N_q+N_p+C_c max(N_Q1,N_Q2), using these exact-source C2 norms. Thus

    |zeta|[C_Phi eta M_*+N_X||R_X||_H1/2]<17181/142000 (P7)

is a sufficient scalar flux protection condition beta_A>17181/142000. It is uniform in phase and in the specified real u interval, within the stipulated forward ball. The complete plane norm is used; its angular tail is not deleted. Setting a *bound* C_c does not prescribe c(t); proving the actual family satisfies it remains necessary.

P6 also supplies the exact missing response when the old forward geometry ball is exceeded: replace C_Lambda eta in its proof by the actual norm of (Lambda_X-Lambda_0)1 and separately pay the source trace/volume deformation. Even this one-column conormal bound has not been established on a genuinely larger geometry set. It is weaker than the whole operator perturbation required for the real inverse.

## Anchor, center and nonlinear consequences

At the actual t_b anchor, eta_b=O(t_b), c_b=t_b d_b and R=0, with OLD constants. If the chosen old t_b is not explicitly shown to satisfy P7, use the independently paid old flux guard there; do not shrink or redefine t_b merely to make this optional new majorant fit. P7 is a sufficient test, not a necessary condition and not a reason to reject the old anchor.

On a hypothetical later exact matched path, R=0 but eta and c must obey the first term of P7. At a Newton intermediate state, the residual term remains. Its analytic residual must be embedded into the displayed H1/2 norm with its paid positive width; it cannot be replaced by an arbitrary two-column error. All source/geometry mixed terms are represented in P2--P6's exact source compositions and actual conormal.

The inequality is uncentered. Synchronized translation of both walls and field/source multiplies the complex integrated flux by exp(-iz); the transported weight restores the same scalar, or an extra phase term is required if retaining the old weight. The true inner barycenter and both Laurent means/modulus retain their separate budgets; no new source freedom is created.

Even P7 through t=1/2 would pay only one scalar. It does not establish b_R^-1 on the complex ellipse, full high inverse, two-row/control Schur nondegeneracy, shell matching, the true source-specific drift or off-zero quadratic convergence. A source-independent forward inverse on its old C2 ball is not the real two-wall inverse at order-one illumination. The large source/tail geometry-response issue identified by A and the signed two-row pairing in B remain separate.

## Coverage and first open arrow

Classification: OLD_FORWARD_APPLICATION plus explicit ACTUAL_SOURCE_SCALAR_CALIBRATION. No new-state/zero-control/complete-protection coverage increment is proved. No set is declared outside the whole C105 complex/forward/section sufficient domains solely from a time or real-u threshold. This estimate can be used as one guard if A/B/lead construct the necessary complete family, but cannot serve as the stage's principal result by itself.

First open arrow: an independently paid COMPLETE current-field real response and nonlinear geometry/source bound beyond the whole old sufficient coverage that keeps P7 and all other guards valid. No general impossibility is inferred. Reproduction is the exact conormal estimate (P1), volume/trace mean-value estimates (P4), and full actual-source linearity; no numerical continuation or service request occurs.
