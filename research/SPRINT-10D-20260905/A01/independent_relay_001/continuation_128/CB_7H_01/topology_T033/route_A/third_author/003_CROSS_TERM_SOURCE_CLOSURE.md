# A3 final bounded check: actual source substitution in every cross term

AUTHOR_RESEARCH. This follows M's request after reading 002. No verdict is
inherited, no new role is opened, and the original T0/deadline is unchanged.
The two null directions in 002 are NOT claimed as a new rigidity result.
This check uses precisely integral a_j p_j=-<F,F_j> and retains both actual
source returns. It produces a compact complete Hessian formula but no sign.

## 1. Fixed notation and hypotheses

Use the same actual strict-nested J033-N pair, coefficient-one p and full
operators of 002. In this section both q_j are nowhere zero, solely so the
specified real velocities are smooth. No condition on phase critical points
is imposed. Assume actual stationarity for all real normal velocities;
a nonzero stationary pair is not asserted to exist. Write

    epsilon_A=+1, epsilon_B=-1, N=||F||^2,
    m_j=q_j/bar(q_j), r_j=m_j bar(p_j), v_j=p_j/q_j,
    h_j(alpha)=Re(exp(i alpha)v_j),
    G=-T_A r_A+T_B r_B, delta=||G||^2-N.

All sums below include epsilon_j and true surface area. Reuse the EXACT
stationarity consequence <F,G>=-N, so delta>=0. Let

    X_j=<F,F_j>,
    I=sum_j epsilon_j integral beta_j(d.nu_j)                 (real),
    Psi=sum_j epsilon_j integral beta_j(d.nu_j)bar(r_j)p_j,
    B=sum_j epsilon_j integral beta_j bar(r_j)Lambda_jr_j.

Since |p_j|=|r_j|=1, no amplitude factor is missing in I. C0,Cplus,Cminus
have exactly the definitions in 002 equation (4.2). The actual source and
original-plane equations give

    integral a_jp_j=-X_j,
    beta_j bar(q_j)=-i a_j, beta_j q_j=i bar(a_j),
    Lambda_jp_j=ik(d.nu_j)p_j-q_j.                         (1.1)

## 2. Explicit simplification beyond the mean term

The cross coefficient whose DtN acts on the original plane is completely
reducible using (1.1):

    Cplus=sum_j epsilon_j integral beta_j bar(r_j)
                          [ik(d.nu_j)p_j-q_j]
         =ik Psi-i sum_j epsilon_j X_j
         =i(k Psi-N).                                      (2.1)

Indeed bar(r_j)q_j=bar(q_j)p_j, so the subtracted integral is
integral beta_j bar(q_j)p_j=i X_j. This is the actual same-source pairing,
not a freely chosen cross term. The other source pairing is

    integral beta_j bar(p_j)q_j=-i bar(X_j).

The mean term from 002 is therefore checked simultaneously:

    Im C0=N+k I+Im B.                                      (2.2)

Set

    t_j=(Lambda_j+ik M_(d.nu_j))r_j,
    A_R=sum_j epsilon_j integral beta_j bar(r_j)t_j,
    Z_R=sum_j epsilon_j integral beta_j bar(p_j)t_j.          (2.3)

These are complete outgoing normal traces plus the displayed transport
term; r_j is still the actual phase-reflected original-plane trace. They
are NOT an independently selected incidence or replacement source. Exactly,

    A_R=B+ik I,   Z_R=Cminus+ik bar(Psi).                    (2.4)

Insert (2.1)-(2.4) into the FULL Hessian of 002, including its radiation
covariance. The result is the compact identity

    H(h(alpha))=delta/4-(1/2)Im[A_R+exp(-2i alpha)Z_R].       (2.5)

In particular the minimum within this concrete real direction family is

    min_alpha H(h(alpha))=delta/4-(Im A_R+|Z_R|)/2.           (2.6)

This is an exact analytic minimization of a prescribed physical family,
not a numerical scan or an arbitrary matrix. A strict inequality

    Im A_R+|Z_R|>delta/2                                   (2.7)

would produce a finite lawful descent, with the fixed-pair Taylor theorem
paying the small graph. No such inequality has been obtained.

For a direct cross-coefficient check, (2.1) gives

    Hc=-(k Re Psi+Im Cminus)/2=-Im Z_R/2,
    Hs=(k Im Psi+Re Cminus)/2= Re Z_R/2.

Thus the explicit -N/2 in Hc cancels with the source part of Cplus. It does
not become a strictly negative contribution that can be retained after
discarding Cminus. The cancellation is precisely why evaluating the actual
source identity in the cross term is necessary.

## 3. Conjugation and outgoing imaginary part checked separately

No real-DtN shortcut is used in (2.5). Conjugate the original-plane equation
and keep Lambda_j-bar(Lambda_j)=2iK_j. This gives

    Lambda_j bar(p_j)=-ik(d.nu_j)bar(p_j)-bar(q_j)
                                      +2iK_j bar(p_j),
    t_j=-q_j+[Lambda_j,M_mj]bar(p_j)+2i m_j K_jbar(p_j)
       =-q_j+[L_j,M_mj]bar(p_j)
                    +i(K_j M_mj+M_mj K_j)bar(p_j).          (3.1)

All commutators and all imaginary radiation terms are complete. Define the
last two terms to be e_j, so t_j=-q_j+e_j. The source pairings (1.1) give

    A_R=-iN+sum_j epsilon_j integral beta_j bar(r_j)e_j,
    Z_R= iN+sum_j epsilon_j integral beta_j bar(p_j)e_j.       (3.2)

Substitution into (2.5) returns the exact radiation term
delta/4+N sin^2(alpha), plus the two weighted e_j pairings. Thus (3.1)
neither deletes the reflected DtN nor provides a new negative sign. It
exposes the phase-multiplier commutator and the full outgoing radiation
which would have to be estimated on these actual traces.

There is an independent adjoint check. With E=Cminus-bar(Cplus),

    E=sum_j epsilon_j <p_j,
       ([M_beta_j,L_j]+i(M_beta_jK_j+K_jM_beta_j))r_j>,
    Z_R=iN+E.                                              (3.3)

This agrees with 002 equation (5.3) and the just-derived (2.1). K positivity
does not order the variable weighted terms in (3.1) or (3.3). No K-isometry,
contraction, omission of the imaginary part, or beta sign has been assumed.

## 4. Both cross-wall sources applied to the remaining quantities

To test whether the compact remainder can be removed by the second source
identity, use Qa_B=a_A and Q=P^t, followed by a_B=K_Bbar(f)/c. From
beta_j bar(r_j)=-i a_j v_j and beta_j bar(p_j)=-i a_j bar(v_j), obtain

    A_R=-(i/c)<f,K_B [P(v_A t_A)-v_B t_B]>,
    Z_R=-(i/c)<f,K_B [P(bar(v_A)t_A)-bar(v_B)t_B]>.            (4.1)

This is a full SAME-source cross-wall substitution of BOTH residual terms,
not a sum of unrelated local energies. The other actual source identity
Qq_B=q_A and its conjugate defect are still exactly the ones used in 002
to establish D*q_B=D*K_Bf=0 and <F,G>=-N. They give no license to replace
P(v_A t_A) by v_B P(t_A), or P(t_A) by t_B. Multiplication by the variable
p_j/q_j and the reflected complete DtN do not intertwine with P by any
identity proved here. These traces are not a common entire incident source.

Equations (4.1) therefore leave the same weighted reflected outgoing DtN
and its full cross-wall continuation. We have not proved their required
bound (2.7), any kernel rigidity, or physical attainability of cancellation.
The precise closure boundary is a missing sign for these actual two
pairings, not a claim that a generic signed matrix can imitate them.

## 5. Surviving cases and final scope

Zero-free normals with critical phases remain fully covered by the formulas
above and are NOT excluded. For arbitrary degenerate normal zeros, retain
002 section 7's fixed-positive-denominator real velocities and the original
undivided Hessian. Then v_j^eta is not p_j, so the substitution
Lambda_j p_j=ik(d.nu_j)p_j-q_j cannot silently be reused as an equation for
v_j^eta. Extra cutoff commutators and full outgoing terms remain. There is
no uniform eta-limit or measure-zero-zero-set assumption. This final check
does not extend a zero-free sign theorem to those cases: no such sign theorem
was proved in the first place.

M's report about DOI 10.1007/s10444-009-9135-6 is recorded as received
context only. A3 did not retrieve that paper and imports no theorem, density
argument or sign from it. No public search, new service or model request
was made for this follow-through.

The one first open arrow remains the one in RESULT: obtain a negative
complete real Hessian direction from the actual two-source data for every
nonzero stationary pair in the surviving cases. Within this specific
family the exact unpaid inequality is (2.7), with A_R,Z_R given by (2.3)
and equivalently (4.1). No complete carrying theorem or pair is available.

Reproduce this final check by expanding Cplus using (1.1), then substituting
(2.1)-(2.4) into 002 (4.3). Verify (3.1) by the outgoing/incoming DtN
difference, and verify (4.1) by the bilinear transpose and actual source
transfer. The alpha=0 and alpha=pi/2 values independently reproduce the two
diagonal entries of the prior complete Hessian. No numerical verification
or independent acceptance is asserted.

Terminal verdict: CHECKPOINT. Independent review/proof service NOT_SUBMITTED.
The bounded implication check is finished; native lifecycle is left to M.
