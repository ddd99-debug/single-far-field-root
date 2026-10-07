# Complete actual-vector trial outcome

Status: AUTHOR_RESEARCH / CHECKPOINT. No new carrying theorem, state, protected range or original-p pair is claimed. All calculations concern the actual old positive anchor specified in ACTUAL_OBJECT_AND_SPACES.md. This document combines explicit attempts; full derivations and rejected substitutions remain in lead/001–005 and authors/A,B,C.

## Stable actual source before any trial

With V=p-q0+d_b.Q, Dcal=(U-U0)/t_b, and Zvec_i=(rho_i/t_b)omega,

    Dcal=U_A[V]-P_A[(U0|A)/t_b],
    Rhat_i=r_i/t_b^2=Zvec_i.grad Dcal+J_i/t_b^2,
    F=R*/t_b^2=-Rhat_B+E Rhat_A.

Equivalently, H_i=h_i/t_b,Tbar_i=T_i/t_b,uhat_i=U0|i/t_b give

    Rhat_i=H_i N_i V-H_i Lambda_i uhat_i
                         -Tbar_i.grad uhat_i+J_i/t_b^2.

Only explicit U0 is evaluated across radial segments; its singularity remains inside A. Dcal and every unknown field stay on their own whole fluid exteriors. This expression retains the full original plane, both actual d_b.Q terms, every outgoing-imaginary DtN component and the nonzero tangential split-source traces. It avoids separately estimating large t_b^-2 source terms.

On the old paid strong charts it gives the already known bound

    ||F|| <= C_R[Z_A^2+Z_B^2+Z_A Z_B+(Z_A+Z_B)||V||_input].

This is C117's old-domain endpoint estimate, independently reconstructed here, not a C118 enlarged domain.

## Trial comparisons

1. Pointwise real-phase division of each G_i/t_b^2 leaves the whole defect e^(i chi)zeta(E eta_A-eta_B). Even granting an extra inner reciprocal, its canceled vector is only the pointwise real projection of Rhat_i. The missing coupled second phase remains. See lead001.
2. The explicit vhat_i=H_i/(1-t_b),khat=0 has canceled vector -Dgeom, where Dgeom_i=H_i Lambda_i^re H_i+Tbar_i.grad H_i. Its complete defect is F-L Dgeom. The true source identity removes the displayed (1-t_b)^-1 factor, but the direct old F bound already lacked it. Actual correlation may help; no smaller full defect was proved. See owner002 and lead003.
3. An exact full seed REDUCED inverse applied to the CURRENT endpoint load, with CURRENT outer recovery, yields an explicit all-mode trial. Its O(eps_b) error is lawful on old coordinates; summing that error reproduces exactly the old Neumann majorant. See A002/A003 and lead004.
4. A more discriminating seed-high/current-control trial, below, handles BOTH current Q directions and the two current low rows exactly. Its full wall error is still a high-mode defect requiring a useful estimate.
5. Retaining the implicit r transport as a Robin-type equation does not justify a same-space small-t Neumann series for an order-one DtN. No actual Robin inverse or sign/complex-width bound was established. See lead005. This is not a noninvertibility theorem.

## Most concrete complete reduced trial

Use g(R)=c0 J(e^(-i chi)R), current normalized high map T, current low map Llow, current two Q high columns VQ and low matrix qQ. The full plus-control reduced equation is

    [T VQ; Llow qQ](h,k)=(v_F,q_F)=Red_S(F).

Let T0 be the exact old seed high inverse domain, on the correctly identified Hilbert coordinates; no seed physical inverse acts on arbitrary current residuals. Set

    Khat=Llow T0^-1 VQ-qQ,
    khat=Khat^-1(Llow T0^-1 v_F-q_F),
    hhat=T0^-1(v_F-VQ khat),
    jhat=b_R^-1 Rcoord(e^(-i chi)[E(a hhat)-F+Gamma khat]).

The full trial for the rbar equation is (W+(hhat,jhat),khat), so its canceled target vector is (hhat,jhat,khat) BEFORE any norm. Current outer recovery is generally infinite, even for a polynomial inner candidate.

The auxiliary Khat inverse is separately paid, not assumed from K invertibility: in the old full product norm, with M0=||Acal0^-1||, D=||Acal_S-Acal0||,theta=M0 D<1/2 and m0=||T0^-1||, B003 proves

    ||Khat+Id||<=theta+m0 D^2<3/4.

This is explicitly an old-margin conditional application. It gives ||Khat^-1||<4 in that norm; changing the norm requires its conversion. It is not a new geometry inverse.

Every current low row vanishes, but the entire high defect remains:

    eta_F=(T0-T)T0^-1[v_F-VQ Khat^-1(Llow T0^-1 v_F-q_F)].

Let H_Q eta=sum D_n(Q,u)eta_n P_(n+3), and mu_S(f)=int_B b_R f dS/int_B b_R dS. Then the WHOLE physical defect is

    e_F=e^(i chi)zeta/c0 [H_Q eta_F-mu_S(H_Q eta_F)].

The high tail contributes to the current weighted constant. Exact low recovery does not delete it. The full Q feedback matrix is K=Llow T^-1 VQ-qQ, and the exact response error satisfies

    dk=K^-1 Llow T^-1 eta_F,
    dh=T^-1(eta_F-VQ dk),
    dj=b_R^-1 Rcoord(e^(-i chi)[E(a dh)+Gamma dk]).

All modes, both Q columns and actual area are present. These formulas are author derivations; there is no independent proof-service acceptance.

## Why the actual source has not acquired the exact-Q calibration

For F=Gamma z with real z, the trial gives hhat=jhat=0,khat=z and eta_F=0. The actual target F is not known to lie in, or quantitatively near, that span. Its source terms contain

    E(H_A N_A Q_j)-H_B N_B Q_j
        =-D_H Gamma_j+H_B Lambda_B Gamma_j

for a normal-graph derivative, with extra tangential pullback terms in other charts. These are whole response derivatives and separate-Q nonzero traces. The full zero of I does not zero them. This is the precise source substitution that prevents exact-Q treatment from becoming a bound for F.

## Available bound and first open arrow

The available bound for eta_F is the generic old operator-difference bound applied to its entire correlated bracket. The complete trial cost still requires its actual strong meridian sum and the response-error recovery. The first open arrow is a quantitatively useful bound for THIS correlated all-tail defect together with the canceled strong trial cost, sufficient to satisfy the full nonlinear/geometry budget. It has not been proved or refuted.

The complete current computations establish lawful trials and scope corrections, not a strict physical mechanism obstruction, a new inverse, or general CB/SC uniqueness.
