# 007 — completed actual-anchor finite signed test, including both control returns

Author B, same fixed-label augmented family. This completes the current test requested by the lead after reading B005/B006. It is an algebraic/estimate audit on the attained anchor S_b(lambda), not an attained new family. The exact actual operators and real response are those of B001–002. A005 is author input whose complete-zero-state reduction is checked below. Lead005 was described by the user but has not been read or used as a proof premise.

## 1. Hypotheses, domains, and the normalization that must precede the test

Fix lambda on the boundary of the paid disk, S=S_b(lambda), and n=n_b(lambda). The full real inverse, actual surfaces, phase, normal factors, positive analytic widths, mean/constant/center recovery and both Q columns are retained. No separate q0 or V trace is zeroed. All identities below also hold at other attained exact states where the SAME complete response is paid. They do not attain those states.

For a compatible complex wall load R, extend the definitions of B001 from M f to R:

    e(R)=c0 J(e^(-i chi)R), v(R)=N_Q P_ge3 e(R),
    h_R=T^-1 v(R), g(R)=P_12 e(R), C(R)=L h_R-g(R).

Take two finite trial rows Psi in the current normalized high coordinates. Set

    D=L-Psi T, Chat(R)=Psi v(R)-g(R),
    H_Q=[h_(M Q1),h_(M Q2)],
    Khat=[Chat(M Q1),Chat(M Q2)].

Then, EXACTLY,

    C(R)=Chat(R)+D h_R,
    K=Khat+D H_Q.                                           (A1)

The fixed paid full inverse gives K, not automatically Khat. Without any extra invertibility assumption put w=K^(-T)n. The unconditional finite-trial identity is

    n dot Pi(R)=w dot Chat(R)+w^T D h_R.                     (A2)

Both actual Q high-return columns already enter this w. Dropping D H_Q when forming w would change the extractor before the commutator test even starts.

For a certificate based on Khat, invertibility of that matrix must instead be paid. One sufficient quantitative test is

    B=||Khat^-1||, theta=||Khat^-1 D H_Q||<1.

With xhat=Khat^-1 Chat(R), direct substitution in (A1) gives

    Pi(R)-xhat=K^-1 D(h_R-H_Q xhat),
    |n dot(Pi(R)-xhat)|
       <= B/(1-theta) ||D|| ||h_R-H_Q xhat||.                (A3)

The signed row norm may improve this displayed product bound if it is actually enclosed. A3 explicitly retains both Q columns and their correlation with the actual load. Equivalently, B002 gives the exact defect against the complete augmented shape response. In particular its q0 version is Chat(q0)-t D H_A,t. None of these remainders is deleted here.

The C111 trial has its original rational u dependence and certified real interval only. At a deformed S_b its finite coefficients are lawful wherever defined, but D has infinitely many columns. Neither its seed support40 nor its seed source-specific error constants are a bound for this deformed D. Full K invertibility does not alone prove theta<1. No quantitative theta or Khat inverse enclosure at the full paid disk boundary has been obtained in this test.

## 2. The actual finite profiles, including area and propagation

For either w in A2 or the separately paid w_hat=Khat^(-T)n, define the finite scalar coefficient actions

    a_0=0, (a_1,a_2)=-w,
    a_l=(w^T Psi)_(l-3)/D_(l-3)(Q,u), l>=3.

Only finitely many are nonzero. In the reference unit-sphere measure dOmega, their density is

    sigma_ref=sum_l (2l+1)/(4 pi) a_l P_l.

If dS_B=j_B dOmega, sigma_B=sigma_ref/j_B. Write the PHYSICAL outer normal as beta=e^(i chi)b, where b is the phase-removed normal of B001 and b_R is its real zeta-coordinate. The finite functional F_w(R)=w dot Chat(R) has the exact real densities

    f_B,R= -alpha sigma_B Im(beta)/(gamma b_R),
    f_B,I=  alpha sigma_B Re(beta)/(gamma b_R),
    F_w(R)=integral_B [f_B,R Re R+f_B,I Im R] dS_B.          (A4)

This follows from c0 J(e^(-i chi)R)=alpha Im(conj(beta)R)/(gamma b_R). The normalization, complex phase and actual area are not optional factors. These finite profiles are smooth on the actual wall, under the paid smooth reciprocal and chart hypotheses. This makes them lawful in the bilinear identity; it supplies no quantitative bound for their derivatives.

Let E=E_R+i E_I on real data, with transposes taken using ACTUAL dS_A,dS_B. For inner loads define

    f_A,R=E_R' f_B,R+E_I' f_B,I,
    f_A,I=-E_I' f_B,R+E_R' f_B,I.                          (A5)

Then F_w(E Z)=integral_A [f_A,R Re Z+f_A,I Im Z] dS_A. The two separated walls make this finite smooth trial transfer legitimate. A5 is not a transpose in unweighted reference coefficients. Neither f_A nor f_B represents the full analytic-dual extractor unless its complete defect is also retained. B006's missing full-dual smoothness estimate is not assumed.

## 3. Source-specific substitution in the complete second wall equation

Here let a and beta denote the PHYSICAL inner and outer normals, h,k the actual real t-normal speeds, and Lambda_i the actual own-exterior outgoing DtN. Decompose its action on real data into Lambda_i^re+i Lambda_i^im. Define N_i f=partial_n f-Lambda_i Tr_i f. The actual derivative source is

    f=p-q0+sum_j c'_j Q_j,
    P_t=p+sum_j [c_j+(1-t)c'_j]Q_j.

At a COMPLETE zero state the Eulerian derivative W has wall traces -a h,-beta k. Hence partial_n W=N_i f-Lambda_i(a_i h_i). Insert this into the full second normal-graph wall equation. Its curvature, graph acceleration, and the terms a_i h_i Lambda_i^re h_i are real shape-range loads. Applying the FULL extractor removes them. Also f=(P_t-I)/(1-t), and N_A I=a,N_B I=beta hold at this complete zero state. The resulting compatible reduced trace G satisfies

    c''/2=-Pi(G),
    G=[k N_B P_t-E(h N_A P_t)]/(1-t)
       -k[Lambda_B^re,beta]k+E(h[Lambda_A^re,a]h)
       -i k Lambda_B^im(beta k)+E(i h Lambda_A^im(a h)).    (A6)

This reconstructs A005(1)–(2). It retains c,c', both Q responses and all current normals. The denominator is a local t<1 identity, not a terminal estimate.

There is an important finite-trial qualification to this reduction. For a genuine real shape-range load R_shape=-E(a eta_A)+beta eta_B, B001 gives

    h_(R_shape)=-eta_A, Chat(R_shape)=D eta_A,
    Chat(R_shape)+D h_(R_shape)=0.                        (A7)

Thus a finite trial ALONE does not annihilate the acceleration or the removed a_i h_i Lambda_i^re h_i terms. Applying A2 to the REDUCED G is legitimate because it retains D h_G. Removing a shape term from the physical trace and then dropping that defect loses exactly A7's compensating term. This is an actual-state failure mechanism of the proposed bound, not an abstract matrix example.

## 4. Lawful double commutator and every remaining term

Use the profiles of A4–A5. For sigma=R,I let a_sigma,beta_sigma be the real components of the physical normals, and put C_i,sigma=[Lambda_i^re,a_i,sigma]. Actual outgoing Green reciprocity makes Lambda_i^re bilinear symmetric in its own dS_i; therefore C_i,sigma is skew. The REAL commutator part of F_w(G) is exactly

    J_re= (1/2) sum_sigma {
       integral_A h [f_A,sigma,C_A,sigma]h dS_A
       -integral_B k [f_B,sigma,C_B,sigma]k dS_B }.        (A8)

All profiles in A8 are lawful finite-trial profiles. The remaining imaginary-DtN part is explicitly

    J_im=integral_B {f_B,R k Lambda_B^im(beta_I k)
                         -f_B,I k Lambda_B^im(beta_R k)} dS_B
          +integral_A {-f_A,R h Lambda_A^im(a_I h)
                         +f_A,I h Lambda_A^im(a_R h)} dS_A. (A9)

There is also the complete forced pairing

    J_src=1/(1-t) sum_sigma {
       integral_B f_B,sigma k (N_B P_t)_sigma dS_B
       -integral_A f_A,sigma h (N_A P_t)_sigma dS_A }.     (A10)

Consequently the unconditional exact anchor formula is

    n dot c''/2=-(J_src+J_re+J_im)-w^T D h_G.             (A11)

The Khat variant uses its different normalized profiles and A3's entire correction. No imaginary-DtN or forced term has been folded into an assumed positive Hermitian energy. B002's actual Q normalization test already excludes replacing this extractor by the available shell flux.

## 5. Does the commutator materially improve the bound after feedback?

The answer from the read data is: no demonstrated improvement. This is a failure to close the proposed estimate, not a proof that its actual value cannot be favorable.

More precisely, if X_i is a paid real Hilbert trace space in which multiplication by a particular f and C=[Lambda^re,a_sigma]:X_i->X_i' are bounded, the direct bilinear estimate is

    |integral f h C h|<=||M_f|| ||C|| ||h||_X^2.

In the same spaces the double commutator is represented by M_f' C-C M_f, so the available triangle estimate is

    (1/2)||M_f' C-C M_f||<=||M_f|| ||C||.                (A12)

Thus applying the existing separate operator bounds to A8 recovers the direct bound, with no saved constant. A sharper cancellation estimate could improve A12, but it must be proved for the ACTUAL f in A4–A5 and the actual DtN. No numerical or signed bound for that operator is in the read C111 data. C105 U2 provides the actual r=0,4 derivative-loss estimates; it does not supply this particular normalized double-commutator constant. Width loss or additional regularity must be paid when choosing X_i. No unproved L2/no-loss estimate is used here.

Even a separately improved J_re estimate would leave A9, A10 and the actual defect in A11, or the full theta and correlation budget in A3. In particular the field/source normalization in P_t and the profile normalization K^-T both retain both Q columns. They cannot be held at their spherical values during this comparison. A7 shows why a saved derivative in the reduced physical formula does not automatically save it in a finite-trial error estimate.

C111's N>108 and F'<0 enclose its first plane/u-derivative sources on its stated real interval. They enclose none of the signed J_src+J_re+J_im in A11, none of the changed D, and neither current Q-column correction in A1. C111's especially small N-row defect is a different row, as B004 explains. C105's compact-domain analytic bounds prove finite OLD_LOCAL drift bounds. They do not furnish a evaluated strict improvement over those bounds, nor an extension outside its whole complex/forward/source/section neighborhood.

## 6. Positive-anchor boundary margin: keep the initial drift

Only at t=0 does d_t(0)=c''(0)/2. At the actual positive anchor, c=t d gives instead (t^2 d_t)'=t c''. For a fixed label and n_b, integration along an ATTAINED segment gives exactly

    n_b dot d(t)=|d_b|+t_b(1-t_b/t) n_b dot d_t(t_b)
                       +integral_(t_b)^t (1-s/t) n_b dot c''(s) ds. (A13)

The initial derivative is the actual old pairing Pi_(S_b)(q0)/t_b^2. A8 at S_b alone does not bound the integral in A13 or remove this initial term. The seed-to-anchor version likewise requires a paid uniform bound on all intervening states. A signed source-specific enclosure for A11, its remainder and A13 has not been obtained. The already paid OLD bound |d_t|<=B_t still gives |d_b|-B_t(t-t_b)>=5rho-B_t(t-t_b); this remains an old corollary.

## 7. Final failure, first open arrow, and reproduction

The finite double commutator is lawful. Applying the available norm estimates does not improve the direct estimate, and no signed or smaller absolute bound after BOTH control-column feedback has been established. No actual scalar certificate was executed. No new state, zero-control state, protected range, or removal of the entire auxiliary incidence follows.

First open arrow: a useful evaluated signed/negative-integral bound for the actual paid-disk pairing, with its complete current dual/control-column defect and positive-state remainder. All proposed extensions remain conditional on attainment and comparison to the WHOLE C105 sufficient domain. Missing evidence is not general impossibility.

Reproduce A1–A3 by multiplying the complete high/low equations; A4 by the real formula for J and Legendre orthogonality in dOmega; A5 by the real two-component transpose of E; A6 by the COMPLETE zero-field second variation and actual-source identity; A7 by substitution of an actual real shape load; A8 by bilinear symmetry in actual area; A9–A10 by expanding the same actual complex fields; A12 by transposition and the triangle inequality; A13 by twice integrating c=t d. None uses an external theorem as an uninspected black box or assumes Hermitian positivity. No separate nonzero q0/V pullback term is discarded.

Terminal verdict for this bounded test: CHECKPOINT.
