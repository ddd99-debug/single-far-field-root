# C117 author C derivation 001 — actual off-zero flux defect

Status: candidate independent analytic estimate, not a new state, inverse, region, or accepted theorem. RH_MODE=RETHLAS_ONLY. SAME fixed-label family as ACTUAL_FAMILY_AND_SOURCE.md; all sources and controls below are those actually specified there. Requested Astra/ultra, backend UNKNOWN. No source law is prescribed.

## Exact hypothesis and objects

Work uncentered at k=1. Let the actual smooth strictly nested ball-like materials be A,B, with their complete connected exteriors, and let

    I=(1-t)q0+t p+c1 Q1+c2 Q2,
    U_A[I]=I+P_A[-I|A], R=U_A[I]|B,
    b_A=partial_nB U_A[I], U_B[I]=I+P_B[-I|B],
    b_B=partial_nB U_B[I], T_B=partial_nB P_B.

The entire B is in A-fluid. Both normals are material-outward. Only scattered terms are outgoing. P_B and its DtN retain the whole spectrum. No field is evaluated in B-solid, except the entire incidence I, which is defined there. Put v=1/10, zeta=u+iv, with fixed original lambda=(u,chi).

## Derivation and useful estimate

C112 section2 proves the actual common-exterior identity

    b_A=b_B+T_B R.                                      (1)

For smooth complex boundary f,g, exterior Green's bilinear identity applied to the two actual outgoing fields gives

    integral_B f T_B g dS = integral_B g T_B f dS.       (2)

This is complex bilinear reciprocity, with NO complex conjugation. On a large enclosing sphere the outgoing/outgoing Wronskian tends to zero: each field is O(r^-1), each derivative minus i times the field is O(r^-2), giving O(r^-1) after area integration. The full fixed-sphere outgoing expansion justifies the uniform bounds. The inner exterior orientation changes both terms by the same sign. No real-linear control extractor is being commuted with i.

Define the one actual outgoing test solution w_B=P_B[1] and psi_B=T_B1. Then

    integral_B (b_A-b_B)dS = integral_B R psi_B dS.     (3)

Thus the actual C112 flux guard beta_A=Im[bar(zeta)e^(-i chi) integral_B b_A dS] satisfies

    |beta_A-beta_B|
       <= |zeta| ||R||_(L2(dS)) ||psi_B||_(L2(dS)),     (4)
    beta_B=Im[bar(zeta)e^(-i chi) integral_B b_B dS].

This scalar estimate has no tangential derivative of R. It does NOT imply a pointwise or analytic-multiplier estimate for b_A-b_B, whose exact term T_B R remains. At a spherical B of radius b, psi_B=i-1/b exactly, so only the actual mean of R enters (3); at a deformed B all angular coefficients of psi_B and R remain.

Because I is entire and (Delta+1)I=0 in the entire bounded B, define

    Phi_B(J)=-integral_(solid B) J dx
             -integral_(boundary B) J psi_B dS.

The divergence theorem and (2) give the exact *actual-source* formula

    integral_B b_A dS = Phi_B(I)+integral_B R psi_B dS,
    Phi_B(I)=(1-t)Phi_B(q0)+t Phi_B(p)
                         +c1 Phi_B(Q1)+c2 Phi_B(Q2).  (5)

All four terms are responses of the SAME actual outer material B. q0,Qj are exactly the regular C095 fields. No arbitrary complex forcing or finite-mode approximation replaces them. In particular the c_j Phi_B(Qj) terms cannot be omitted on an augmented state. At an exact matched state R=0, (5) is still a nontrivial signed actual source pairing; its positivity/nonvanishing is not automatic.

## First nonautomatic substitution and coverage classification

One usable scalar guard would be a proven lower bound |beta_B|>=beta_* on the *candidate physical region*, together with

    |zeta| ||R||_L2 ||psi_B||_L2 < beta_*/2.            (6)

Then |beta_A|>=beta_*/2 there. The first nonautomatic substitution is a quantitatively paid bound for the signed actual-source quantity in (5) and psi_B on that candidate region. Mere continuity, an outer forward inverse, or the old seed beta value does not provide that bound outside its actual domain. This estimate reduces only one nonlinear scalar protection obligation; it is not the complete real solve.

C105 PartIII.1--7 already protects full normals, b_R reciprocal, paired flux, source columns, and the entire real augmented inverse on a fixed complex state neighborhood. PartII's explicit .001 complex-u seed strip is a seed-inverse domain, not an independently quantified nonlinear section domain. PartIII.7 constructs a possibly smaller common external domain; C111 shrinks again for paid real sign/root disks. Merely leaving tau_old, a sign disk, a feedback disk, or u=.09 is not a new region. Equations (3)--(6) are not claimed to enlarge any of those domains.

## Hostile substitution retained

For q0 and V(d)=p-q0+sum d_j Qj separately, their outer traces generally do not vanish even when F(xi,q0+tV)=0. The expression D_xi F(xi,V)[Z] includes the outer chart term T_B^chart.grad_B R_V, and the q0 Hessian along xi0+theta tZ retains all actual inner outgoing/normal, acceleration, tangential, area, and source terms. Only the derivative of the COMPLETE current zero field drops its total tangential trace. This warning is an active constraint, not an additional assumed estimate.

## Reproduction and current limitations

Reproduce (1) by exterior uniqueness, (2) by bilinear Green on the exterior annulus, (3)--(4) by substitution and Cauchy--Schwarz, and (5) by the divergence theorem for each of the actual entire sources. No numerical computation is used. FULL C112_OFF_ZERO_PDE.md and A002_COMPLETE_RESPONSE.md were read. C105 main proof PartsI--IV and VII were read; remaining source-read completion and byte bindings are recorded separately. This draft is not independent service acceptance. First open arrow for its use: independently pay the signed pairing/adjoint-test bounds (6) on a candidate region not already guaranteed by the whole old sufficient domains.
