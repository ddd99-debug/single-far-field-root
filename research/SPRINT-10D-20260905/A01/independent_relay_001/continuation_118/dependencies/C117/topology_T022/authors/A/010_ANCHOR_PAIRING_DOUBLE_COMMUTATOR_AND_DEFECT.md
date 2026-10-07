# A010 — actual-anchor finite pairing, double commutator, and full defect

This completes the bounded follow-through requested after lead005. It uses the actual S_b, including its actual c_b and complete I_b. Lead005 was read in full. Its author reconstruction is input, not acceptance. A009 concerns the full geometric endpoint response; this record supplies the precisely scoped low-pairing estimate and the defect it leaves.

## 1. The finite C111 trial on the actual complete high space

Use A002's REAL projector with phase-normalized current normal btilde=e^-i chi b:

    R z=Re z-(u/v)Im z,   S z=Im z/v,
    beta_R=R btilde, beta_I=S btilde, theta_b=beta_I/beta_R,
    J_b z=S z-theta_b R z,
    g_b(F)=c0 J_b(e^-i chi F), c0=v alpha/gamma.

The reciprocal of beta_R is paid on the whole old complex ellipse. It is not replaced by the spherical constant alpha. Let

    T_b=N_b P_ge3 A_b, L_b=(A_b)_(1,2),
    v_b(F)=N_b P_ge3 g_b(F), q_b(F)=(g_b(F)_1,g_b(F)_2),
    C_b(F)=L_b T_b^-1 v_b(F)-q_b(F),
    K_b=[C_b(M_b Q_1),C_b(M_b Q_2)].                       (1)

Here A_b h=c0 J_b E_b(e^-i chi a h), and N_b divides physical row n+3 by the actual D_n(Q_b,u). All operators act on the complete real analytic Hilbert space X_sigma, whose squared coefficient norm in unnormalized Legendre coordinates is

    sum_n exp(2 sigma n)(n+1)^(-1/2)|h_n|^2.

The C105 Hilbert inverse is used. The C111 ell-infinity inverse bound8 is NOT transferred to this changed analytic operator.

Let psi_r, r=1,2, be the actual C111 finite trial, supported on n=0,...,31. It remains a lawful functional in (1). At the seed, these rows use the same fixed head denominators as C111's Dstar: the only difference between its Dstar and C105's D(u) is in tail rows outside this support. Thus

    e_r,0=L_r,0-psi_r T_0

is exactly the old finite defect, supported through column40. At S_b define the FULL row

    e_r,b=L_r,b-psi_r T_b
         =e_r,0+(L_r,b-L_r,0)-psi_r(T_b-T_0).                (2)

It generally has infinitely many nonzero columns. The exact identity is

    C_b(F)_r=psi_r v_b(F)-g_b(F)_r+e_r,b T_b^-1 v_b(F).      (3)

For any actual full-space trial z, one can instead put eta=v_b(F)-T_b z and write

    C_b(F)_r=L_r,b z-g_b(F)_r+psi_r eta+e_r,b T_b^-1 eta.    (4)

No infinite return, low row, or control high column has been discarded.

## 2. Explicit physical multiplier represented by the finite part

Let omega be the old transported angular coordinate, and let J_B^area(omega)=dS_B/dOmega be the ACTUAL surface density. For the unnormalized Legendre coefficients, define

    W_r,b(omega)=sum_(n=0)^31 [(2n+7)/(4pi)]
                  [psi_r,n/D_n(Q_b,u)] P_(n+3)(omega_3)
                   -[(2r+1)/(4pi)]P_r(omega_3),
    kappa_b=(1+u theta_b)/v-i theta_b,
    w_r,B=c0 W_r,b kappa_b exp(-i chi)/J_B^area.             (5)

Since J_b z=Im(kappa_b z), direct coefficient integration gives

    psi_r v_b(F)-g_b(F)_r
       =Im integral_B w_r,B F dS_B.                        (6)

This is an actual finite-trial pairing, not a representation of the full extractor. The row normalizer, projector, phase and area in (5) all move with S_b. Although W_r,b is a polynomial in the reference coordinate, w_r,B generally is not. In particular its area and beta_R reciprocal must not be dropped.

For an inner propagated term, define the PARTICULAR smooth function

    w_r,A=E_b^tr w_r,B,
    integral_B w_r,B E_b z dS_B=integral_A w_r,A z dS_A.     (7)

The transpose is complex BILINEAR with the two actual surface measures; no conjugate transpose is used. Separation and the old actual forward bounds make (7) legitimate in fixed smaller smooth/analytic spaces. The function w_r,A generally has infinitely many angular coefficients. It is not the seed diagonal transfer of a finite polynomial at S_b.

## 3. Actual quadratic source substitution

For this paragraph h,k are the actual t-normal speeds at S_b, rather than A009's radial endpoint displacement. Put

    f_b=p-q0+c'_b.Q,
    W=U'_b,  W|A=-a h, W|B=-b k,
    partial_n_i W=N_i f_b-Lambda_i(a_i h_i).

Thus f_b, a,b, both own-exterior DtNs, and the inner-normal outgoing response are all actual. From the COMPLETE second wall equation, after removing only its real shape-range acceleration/curvature terms, A005 gives c''_b/2=-K_b^-1 C_b(Tred_b), with

    Tred_b=k N_B f_b-E_b(h N_A f_b)
       -k[Lambda_B^re,b]k-i k Lambda_B^im(bk)
       +E_b(h[Lambda_A^re,a]h+i h Lambda_A^im(ah)).           (8)

This use of a current normal-graph chart does not remove the C112 terms of an off-zero interpolation. See A009 section5 for the complete list.

Outgoing reciprocity proves that Lambda_i is bilinearly symmetric with actual dS_i: apply Green's identity to two outgoing solutions and let the enclosing sphere tend to infinity; their outgoing Wronskian contribution tends to zero. Taking real and imaginary parts on real inputs proves the same symmetry for Lambda_i^re and Lambda_i^im, extended complex linearly. Hence, for the ACTUAL multipliers (5)-(7),

    integral_i w_i h_i[Lambda_i^re,a_i]h_i dS_i
       =(1/2) integral_i h_i[w_i,[Lambda_i^re,a_i]]h_i dS_i. (9)

All functions here are smooth with the paid positive-width margin; the products lie in the DtN domain. This is the user's bilinear identity used on its justified actual pairing.

Inserting (8) into (6), its finite part is exactly the imaginary part of

    integral_B w_B k N_B f_b - integral_A w_A h N_A f_b
      -(1/2)integral_B k[w_B,[Lambda_B^re,b]]k
      +(1/2)integral_A h[w_A,[Lambda_A^re,a]]h
      -i integral_B w_B k Lambda_B^im(bk)
      +i integral_A w_A h Lambda_A^im(ah),                 (10)

where every integral uses its actual dS. Both source normal terms and the full imaginary outgoing response remain.

A useful caution: although the COMPLETE extractor kills L_b(h,k), the finite trial (6) need not. In particular replacing f_b by [p+(c_b+(1-t)c'_b).Q]/(1-t) inside (10) deletes the I_b term and adds L_b(h,k)/(1-t) to Tred_b. Its finite pairing is generally nonzero. It cancels only after the corresponding change of the last term of (3) is retained. A005's full-extractor source cancellation must NOT be assigned to the finite trial alone.

## 4. A genuinely completed actual-anchor pairing estimate

One can pay a limited estimate WITHOUT asserting that the deformed double commutator is uniformly order minus one.

Identify each current wall with its seed sphere of radius R_i. Let j_i=dS_i/dS_i,0 and hat h_i=j_i^(1/2)h_i. Conjugate the physical real DtN by this density isometry:

    hat Lambda_i,b^re=j_i^(1/2) Lambda_i,b^re j_i^(-1/2).

It is symmetric in the fixed measure dS_i,0. Multipliers a_i,w_i commute with j_i^(1/2). The C105 actual conormal and density estimates, with fixed spare widths, give

    ||hat Lambda_i,b^re-Lambda_i,0^re||_(H^(1/2)->H^(-1/2))
         <=C_i epsilon_b.                                (11)

Here epsilon_b is the WHOLE C105 strong geometry/modulus/paired-source distance, not C3 radial displacement alone. Actual normals, both w_i of (5)-(7), and their multiplier operators on H^(1/2) differ from their seed versions by at most C_i,r epsilon_b on the fixed old neighborhood. This follows from the same old forward/normal bounds and local holomorphy, with the projector reciprocal, variable normalizer, transpose transfer and density INCLUDED. These constants are old finite constants, not newly evaluated numbers. The selected old iteration gives epsilon_b<=C_sec t_b after its already specified shrinkings.

Expand [w_b,[hat Lambda_b,a_b]] minus [w_0,[Lambda_0,a_0]] one factor at a time. Bounded multiplication on H^(1/2) and its dual, together with (11), proves a bound C_i,r epsilon_b from H^(1/2) to H^(-1/2). Thus

    |(1/2)integral_i h_i[w_i,[Lambda_i^re,a_i]]h_i dS_i|
      <= C_i,r,seed ||h_i||_L2(dS_i)^2
          +C_i,r epsilon_b ||hat h_i||_H^(1/2)(dS_i,0)^2.   (12)

The first constant in (12) is explicit as an all-degree spherical bound, not a substitution of the seed velocity for the actual velocity. To see this, write

    Lambda_R,0^re=-(N+1)/R+K_R,
    B_R=sup_l |Re(H'_l(R)/H_l(R))+(l+1)/R|=||K_R||,
    a_i,0=a_i,constant+a_i,3 P3.

B_R is finite by the old all-degree radial series. In the orthonormal Legendre basis multiplication by P3 has only shifts -3,-1,1,3. Each shift has norm at most1 since its matrix coefficients have modulus at most ||P3||_infinity=1. Therefore

    ||[N,P3]||<=3+1+1+3=8,
    ||[Lambda_R,0^re,a_i,0]||_L2
       <=|a_i,3|(8/R+2B_R).

The elementary inequality ||[w,C]||<=2||w||_infinity||C|| now yields the permissible choice

    C_i,r,seed=||w_i,0||_infinity |a_i,3|(8/R_i+2B_R).       (13)

At the seed a_A,3=e^(i chi)gamma zeta and a_B,3=e^(i chi)beta zeta. The outer seed w is the finite trial times its seed projector, and the inner seed w is its exact diagonal E_0^tr transfer. All degrees in Lambda_0 and K_R are retained. No numerical value for (13) has been asserted.

Equations(12)-(13) are a completed OLD-LOCAL actual-anchor estimate: the actual h_i remains on the right, and the deformed remainder retains its H^(1/2) norm and epsilon_b coefficient. Those norms are paid on the old positive-width section. It would be unsupported to erase the second term, claim an evaluated small constant at this particular t_b, or promote (12) to a larger domain. A no-input-derivative estimate for the deformed remainder would require an additional argument not contained in the old order-one conormal signature.

The source and imaginary terms in (10) can likewise be bounded at the actual anchor, for example by

    |integral_i w_i h_i N_i f_b|
        <=||w_i||_infinity ||h_i||_L2 ||N_i f_b||_L2,
    |integral_i w_i h_i Lambda_i^im(a_i h_i)|
        <=C_i ||w_i||_mult ||a_i||_mult ||h_i||_H^(1/2)^2.  (14)

The actual source bound in (14) includes ||N_i(p-q0)|| and each |c'_b,j| ||N_i Q_j||. Using the complete f_b is necessary. These estimates are finite old-local bounds, not evaluated signed or relative estimates for the desired continuation.

## 5. The EXACT remaining infinite defect and both paid Q columns

Let M_H,b be the actual complete high inverse bound from C105. On the SAME X_sigma, U1 proves

    ||e_r,b||_(X_sigma^*)
       <=||e_r,0||_(X_sigma^*)+C epsilon_b(1+||psi_r||_(X_sigma^*))
       =:E_r,b.                                          (15)

For the finite seed row the norm is explicitly

    ||e_r,0||_(X_sigma^*)^2
       =sum_(n=0)^40 exp(-2sigma n)(n+1)^(1/2)|e_r,0,n|^2.

The analogous sum through31 gives the finite psi norm. Equation(15), not a zero tail beyond40, is the paid actual-anchor defect bound. C111's plane-column error constants do not bound (3) on the new quadratic load.

Combining (3) and (10)-(15) gives the valid old-local bound

    |C_b(Tred_b)_r|
      <=|actual finite pairing(10)|+E_r,b M_H,b ||v_b(Tred_b)||,
    |c''_b|/2<=||K_b^-1|| |C_b(Tred_b)|.                   (16)

Exactly the same defect must be applied to EACH control source:

    K_b,rj=psi_r v_b(M_b Q_j)-g_b(M_b Q_j)_r
                  +e_r,b T_b^-1 v_b(M_b Q_j), j=1,2.      (17)

At S_b the high vectors in (17) are generally nonzero. U1 bounds them by C epsilon_b relative to their zero seed high vectors and also bounds both low-column changes. U11/its actual Schur recovery pays invertibility within the WHOLE old neighborhood. No seed K=-Id is substituted at the anchor, and no uncomputed Neumann margin beyond that domain is asserted.

For the endpoint response one may apply (3)-(4),(15),(17) to A009's physically compatible R_red/t_b^2. Its complete INNER normal response is

    h_A=T_b^-1[v_b(R_red/t_b^2)
                   -sum_j k_j v_b(M_b Q_j)],

and the outer normal is recovered with the actual beta_R and E_b, followed by both means/modulus and actual center. Even a very small low pairing does not bound this inner high vector. This is why (12) is useful only as a component estimate and does not finish the full X_* task.

## 6. Nonlinear obligations, failure boundary, and exact scope

No term of C112 is waived: the actual I_t normal/area variation, the inner outgoing response, the off-zero T_B R term, all tangential pullback and normal-graph conversion terms, the c-dependent mixed source and center derivatives, the quotient barycenter, actual weighted flux, and the fixed accumulated width/geometry budgets remain obligations. The physical residual class is source-minus-real-tangent; it is not an arbitrary two-column trace space.

The first open arrow is a useful COMPLETE actual response/defect estimate for R_red and both Q columns, strong enough for the normalized geometry/nonlinear update on a domain not already paid by the whole old C105 complex/forward/section construction. Equations(12),(15),(16) are paid only there. The remaining exact term is e_r,b T_b^-1 v_b, or e_r,b T_b^-1 eta for a full-space trial; it has not been replaced by a finite-column quantity.

No new actual coverage, endpoint control, or impossibility conclusion follows. The double-commutator argument does not refute the desired estimate; it identifies which complete term it does not estimate. The old seed lower-cost diagnostic A004 remains only a short diagnostic with C095/C104 ancestry.

Reproduction: use C111 proof section2's exact finite trial; A002's current projector/normalizer; direct Legendre coefficient integration for(5)-(7); the own-exterior normal substitution for(8); bilinear reciprocity and the actual density isometry for(9)-(12); the complete radial asymptotic and four P3 bands for(13); and C105 U1/U11 on its actual Hilbert space for(15)-(17). Used mathematical sources were read at the scopes in READ_SCOPE and the refinement addendum. No source certificate was re-executed, no numerical scattering or interval sweep was run, and no service or descendant was requested.

Terminal verdict for this refinement: CHECKPOINT.
