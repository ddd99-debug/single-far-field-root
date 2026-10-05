# C116 author C — exact endpoint source redundancy and initial disk check

AUTHOR_RESEARCH; no independent review or verification. Immutable first derivation, 2026-10-05. RH_MODE=RETHLAS_ONLY; history-aware targeted originals. Requested model/effort gpt-6-astra/ultra; actual backend UNKNOWN. Same problem c018_topology/T021 and same lead 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. This is neither a new lead nor a whole-target result.

## Fixed object and dependencies

Use the uncentered physical family in ACTUAL_AUGMENTED_SEED_FAMILY.md, with v=1/10, zeta=u+iv and the fixed entire templates m,h,r1,r2. C095 infinite_inverse, `an:control-definition` and its proof, give nonzero r1,r2 of distinct angular degrees 1 and 2. The actual incidence is

    I=(1-t)e^(i chi)(m+zeta h)+t p+e^(i chi)zeta(c1 r1+c2 r2).

All coefficients c are real. No changing geometry is replaced by the seed. The whole-wall equation is Z(Phi,I)=Tr_B[I+P_A(-I|A)]=0 on the actual outer wall in A-fluid. The inner wall is zero by this complete physical solver. Only the scattered part is outgoing.

## 1. Endpoint equality, not a parameter-count heuristic

Set R(u)=sqrt(u^2+v^2)>0 and theta=chi+arg(u+iv), using its smooth real branch on the stipulated positive-u interval. Set a=R(u)c, a real two-vector. At t=1,

    I=p+e^(i theta)(a1 r1+a2 r2).                     (1)

For ANY u' in the allowed interval define

    chi'=chi+arg(u+iv)-arg(u'+iv),
    c'=R(u)c/R(u').                                  (2)

Equation (2) preserves I as an entire function EXACTLY. Keeping Phi unchanged therefore preserves the actual full field, both whole zeros, all area/normal factors, both means and poles, and the topology whenever the starting state is legal. This is a physical solution-set symmetry conditional only on the existence of the starting endpoint state. It is not a construction of one.

Differentiate (2) at u'=u. Its source-null direction is

    du=1, dchi=v/(u^2+v^2), dc=-u c/(u^2+v^2).       (3)

The complete source differential has rank 3 over R when c!=0, and rank 2 when c=0. Proof: in the (u,theta,a) variables u is absent, and at a!=0 the two real variations of a and the imaginary variation i a dtheta are independent. At a=0 the latter is zero. Independence of the two templates follows from their distinct nonzero Legendre degrees. At t<1 the map from (u,chi,c1,c2) to the entire source has rank 4: the degree-0 coefficient forces dchi=0, degree 3 then forces du=0, and degrees 1,2 force dc=0. This is about the source map, not the rank of a real-wall inverse.

For (3) at a general t, including all c-dependent derivatives, exact cancellation of the entire control part gives

    dI=(1-t)e^(i chi)[i v m+u zeta h]/(u^2+v^2).      (4)

The residual derivative with the walls FIXED is M_Phi dI. Thus source-coordinate degeneration is O(1-t) in any fixed source norm. No estimate on an inverse, or on its geometric response, follows. In particular the source-null vector in (3) has zero wall speed; it must not be described as a nonzero physical shape kernel.

The source in (1) equals p iff a1=a2=0, hence iff c=0. There is no nonzero-c cancellation between the two unchanged templates. True simultaneous centering is an invertible translation and phase multiplication of the entire source and preserves this conclusion.

## 2. Initial local disk: old degree -1

Read C111 PROOF section 5 as the actual argument. It supplies, on one radius-r parameter ball about each seed root, B_*=D_lambda d(0,lambda_seed), det B_*=F'(u*)<0, ||B_*^-1||_2<1/10, and ||D_lambda d-B_*||_2<=5. The whole C105 section has c_sec=t d, with all whole-wall and actual-field variables retained. The two phase roots change both columns of B_* in sign, so have the same negative determinant.

At t_b=tau_old/4, let lambda_b be either actual root graph and choose the stated disk of radius rho wholly inside that ball. For Delta=lambda-lambda_b, integrate D_lambda d on its segment:

    d(t_b,lambda)=B_av Delta,
    ||B_av-B_*||_2<=5,
    ||B_av^-1||_2<=1/5.

Consequently |c_b(lambda)|>=5 t_b |Delta|, and m_b>=5 t_b rho>0. All D_lambda d on the disk lie in the invertible preconditioned ball around B_*, with determinant sign negative. Thus c_b has exactly one disk zero and degree -1 in the ordered (u,chi) coordinates and ordered real controls. The t_b^2 determinant factor is positive. This is an OLD C111 local consequence, not new range or a rerun numerical certificate. The exact historical finite seed bounds remain scoped dependencies; no new executable certificate was run.

## 3. What rank collapse does NOT establish

If a differentiable complete endpoint section Phi(lambda),c(lambda) has c(lambda*)=0, its full derivative is

    L_Phi D_lambda Phi+Gamma_Phi D_lambda c=0,        (5)
    L(H_A,H_B)=-E(a H_A)+b H_B,
    Gamma_j=M_Phi Q_j.

The direct lambda-source derivative vanishes at t=1,c=0. Equation (5) retains BOTH changing walls. It does not say D_lambda c=0: the changing geometry can balance the control response. An assertion of that kind would require an actual independent range/injectivity condition. If D_lambda c is invertible, (5) instead proves Gamma(R^2) is contained in the actual real shape range, by explicitly taking D_lambda Phi(D_lambda c)^-1. This is a necessary physical condition for a simple terminal control zero, not a proved endpoint property.

Likewise rank loss alone does not invalidate a nonzero terminal Brouwer degree. The coordinate change chi->theta is orientation preserving and c->R(u)c has positive determinant. A boundary-avoiding degree survives these coordinate changes. A terminal zero may be nonsimple and still have nonzero index. No implication to CB/SC impossibility is asserted.

## 4. Failed shortcuts recorded

* Reject: "two real controls span the complete real physical range." The source map calculation supplies no such range statement.
* Reject: "lambda disappears at c=0, hence every selected c(lambda) is locally constant." This drops L D_lambda Phi in (5).
* Reject: "a vanishing differential determinant destroys degree." Nonlinear isolated zeros can retain index; endpoint degree needs its own complete boundary proof.
* Reject as new input: replaying the old simple root or shrinking its disk. Section 2 supplies preparation only.

## First open arrow and reproduction

First open arrow: obtain a source-specific physical solvability/drift estimate for this complete family beyond the whole old section coverage, with geometric and analytic margins paid. The endpoint algebra above neither supplies that estimate nor obstructs every possible continuation.

To reproduce: substitute (2) into the exact entire incident formula; differentiate using d arg(u+iv)/du=-v/(u^2+v^2); separate the nonzero Legendre degrees 0,1,2,3; differentiate the actual complete zero-wall identity for (5). For the old disk, apply the explicitly stated C111 section-5 operator-norm estimates along the segment. No floating point, collocation, scan, optimization or verifier call is involved.
