# A006: bounded final test of the old smallness budget on the unchanged predictor

This responds to the same-role final steering. It preserves A001-A005. The tested inference is whether the actual old delta^-40 initial smallness and delta^-15 cumulative geometry estimates ALREADY imply a paid complex predictor tube reaching some t>tau_old. No new branch, source, state, numerical value, certificate run, model, or service call is introduced.

## 1. Exact old sources and the quantities they actually fix

Read in full at the used scopes:

- C095 analytic_foundations.tex, an:iteration: initial mismatch at the round seed, delta_n, full recurrence, the explicit A_* and summability; an:variational: fixed-domain complete outgoing inverse and conormal; an:source: complex rotation of the same actual field and its entire coefficient bound.
- C105 PROOF.md Part III.7, U17-U18: ONE fixed complex t disk and u/chi domain, uniform summability, a further reduction so the sums and initial source difference remain strictly inside half the eps0 neighborhood; Part IV.1 and IV.3: actual normal/area conversions, correct fixed-width complex-center domains, full tails and pole disks; Part V: physical recovery; Part IX.3: G=G_seed+t W_G.
- C111 packet001 PROOF sections 5-9: frozen old root graph, t0=tau_old/4, real finite Jacobian bound and the exact derivative inequality. Its chosen tau_old is not replaced by another smaller value here.

Use T for C105's original COMMON complex t radius, and U for its fixed complex lambda neighborhood. They are not automatically tau_old. The C111 interval is contained in that old section, so tau_old<=T (strict endpoint clearances can be kept by using an interior T if supplied). Put E0=sup_(|t|<T,lambda in U)e0. Let C_R be the enlarged old residual constant and C_xi the old constant for the complete uncentered geometry product E_Hinfty x C (Phi,Q). Keep their ratio rather than assuming they are numerically equal. Set

    A_*=C_R delta0^-40 2^80, theta=A_* E0<1/2,
    delta_n=delta0 2^(-n-1),
    e_n<=A_*^-1 2^(-40n) theta^(2^n),
    ||Delta xi_n||<=C_xi delta_n^-15 e_n.          (6.1)

If the old proof used one enlarged C for both inequalities, C_xi/C_R<=1 is available at THAT convention. The calculation below does not need this identification. No constant is re-enlarged to modify the frozen T or tau_old.

## 2. The genuine delta^25 geometry surplus

Summing the complete uncentered geometry increments at the RETAINED width H_infty gives

    B_xi := C_xi delta0^-15 2^15 A_*^-1
                         sum_(n>=0) 2^(-25n) theta^(2^n)
           >= sup ||xi(t,lambda)-xi_seed||.

For 0<=theta<1/2, 2^n>=n+1 implies theta^(2^n)<=theta^(n+1), so the explicit majorant is

    B_xi <= (C_xi/C_R) delta0^25 2^-65
                           theta/(1-2^-25 theta)
          < (C_xi/C_R) delta0^25 2^-66/(1-2^-26).  (6.2)

This is the legitimate spare power and its full dyadic constant. It applies to the complete selected geometries on the common external domain, not merely one iterate. The additional U17-U18 smallness choice also compares the corresponding geometry/control/source majorants with eps0/2. These comparisons are independent requirements of the old construction; (6.2) does not prove an arbitrary chosen eps0 is larger than its right-hand side.

The estimate is not differentiated term by term without justification. U17-U18 prove a uniformly convergent holomorphic map on the COMMON domain, so Banach Cauchy integrals legitimately give its derivatives there. This is precisely stronger than analytic individual iterates.

## 3. The actual derivative and the missing directional parameter clearance

Let xi(t,lambda)=xi_seed+t W(t,lambda) in the SAME uncentered Phi,Q chart. From the bound B_xi and holomorphic division, the maximum principle on t circles gives

    ||W(t,lambda)||<=B_xi/T.                       (6.3)

Take lambda0=lambda(t0), v_lambda=lambda'(t0). If v_lambda!=0, define d_lambda to be a strictly interior radius for the complex line

    lambda0+z v_lambda/|v_lambda|, |z|<=d_lambda,

contained in U. If the parameter domain is a product, its original u/chi strip clearances give such a radius after the actual directional conversion. This is a COMPLEX parameter clearance, not the radius of a merely real ball. If v_lambda=0, all terms containing |v_lambda|/d_lambda below are set to zero.

Cauchy's formula at the anchor gives the genuine estimates

    ||W_t(t0,lambda0)||<=B_xi/[T(T-t0)],
    ||D_lambda W(t0,lambda0)v_lambda||
                       <=B_xi |v_lambda|/(T d_lambda).   (6.4)

The total derivative is W+t0 W_t+t0 D_lambda W v_lambda. Consequently, on the complex PREDICTOR disk |s|<=r,

    ||xi_*+s v_xi-xi_seed||
      <= (B_xi/T)[t0+r+r t0/(T-t0)
                                  +r t0 |v_lambda|/d_lambda]
      =: B_pred(r).                                  (6.5)

This pays exactly the t0 W'(t0) term asked about. The derivative is the derivative along the actual zero-control graph, not the partial t derivative at fixed lambda. It is in the unchanged fixed geometry norm and includes Q; translating to both embeddings uses the actual finite chart from A003-A005.

At r=3t0, use 4t0=tau_old<=T and kappa=t0|v_lambda|/d_lambda to obtain

    B_pred(3t0)<=B_xi(5/4+3kappa/4).               (6.6)

If the old common geometry/rotation/normal/width neighborhood contains the ball ||xi-xi_seed||<epsilon_geo at the chosen retained width, a sufficient strictly-paid boundary test is therefore

    (B_xi/T)[4t0+3t0^2/(T-t0)
                           +3t0^2 |v_lambda|/d_lambda]
                                            <epsilon_geo. (6.7)

Strict (6.7), together with the corresponding strict source/chart/modulus margins, gives some r>3t0 by continuity of this explicit bound. It is not enough to substitute B_xi alone for its left side. If (6.7) is paid in the complete OLD variational neighborhood, that neighborhood's already proved complex forward inverse can replace the extra CFIE guard in A004, as shown in section 5 below.

## 4. What C111's real transversality does and does not pay

Write r_lambda for C111's radius r, to avoid confusion with the predictor disk r. Its proof has M=1/10 and

    M B_t tau_old<=r_lambda/4,
    |lambda'(t)|<=B_t/5,
    |lambda(t)-lambda_seed|<=r_lambda/2.

Thus, exactly,

    t0 |v_lambda|<=r_lambda/8,
    kappa<=r_lambda/(8 d_lambda).                 (6.8)

This is useful but not an evaluated comparison with d_lambda. C111 says to take Euclidean parameter balls inside the old common domain, proves real graph bounds there, and obtains complex analyticity by an analytic implicit function theorem or a contraction on a *smaller complex ball*. It does not bind the radius of that smaller complex ball or the C105 strip clearance to the frozen real r_lambda by an explicit lower ratio. C105 chooses a sufficiently small common complex u neighborhood and phase strip, but gives no numeric radius for the deformed common neighborhood. The positive existence of d_lambda alone does not imply, for example, d_lambda>=r_lambda or d_lambda>r_lambda/8.

For orientation, if an exact frozen source established the stronger complex-ball inclusion B_C(lambda_seed,2r_lambda) subset U, then d_lambda>=3r_lambda/2 could be used at this anchor, giving kappa<=1/12. The bound at r=4t0 would then be

    B_pred(4t0)<=B_xi(19/12+kappa)<=5B_xi/3.       (6.9)

Combined with a genuine common geometry/source majorant <eps0/2 and its SAME complete-neighborhood norm, this would leave an explicit fraction of eps0. That is a potentially useful positive comparison; it is conditional on the quoted complex inclusion and all the same-domain margins. It is not inferred from real balls, and no new 2r_lambda complex ball is selected here. The frozen sources read do not explicitly supply that inclusion/radius binding, so (6.9) is not reported as an attained tube.

Even granting the most generous interpretation that the frozen real radius already has this complex inclusion, the conclusion is forward/domain protection inside the previously proved small-state neighborhood. It does not prove the whole real source-core correction or a zero-control state outside the old root graph. Moreover if the resulting absolute times t0+r remain below the original C105 sufficient T, this is only another use of the OLD sufficient SECTION domain, not an enlarged one. The texts do not fix the ratio T/tau_old, so an allowance past tau_old cannot be advertised as exceeding T either.

The exact non-implication found by this test is: the scalar convergence condition A_*E0<1/2 and the cumulative delta^25 bound, even with a positive common analytic neighborhood, do not by themselves quantify the *directional derivative* term B_xi t0|v_lambda|/(T d_lambda) or its comparison with the frozen admissible geometry radius. This is a statement about the written quantitative premises; it is not a proof that the ACTUAL derivative is large or that (6.7) fails. Additional actual derivative/domain information could pay it.

## 5. Remove the separate CFIE radius by using the already paid variational inverse

This is the promised completion of the source-tail argument without a new CFIE hypothesis. Suppose the proposed predictor and its rotated radial graphs have been placed in the precise old COMPLEX variational neighborhood by (6.7) or a sharper true estimate, with the fixed angular margins of A004-A005. For each inner radial graph and rotation, use C095 an:variational on a fixed annulus from the spherical inner reference to a fixed enclosing sphere, with the COMPLETE outgoing DtN on that sphere. This proof is unchanged when the positive reference radius b in its notation is replaced by the fixed positive inner radius a: the same spherical radial ODE, compact perturbation and outgoing uniqueness establish the reference inverse, and the neighborhood/constant must be the actual one used. It is not inferred from real uniqueness for complex graphs.

Let L_var bound that already paid pulled variational inverse. A bounded trace lift, the actual coefficient bounds and the equation give

    ||w||_H1<=C_lift(1+L_var C_form)||f_A||_H1/2,
    ||Lambda_A(-f_A)||_H^-1/2<=C_con ||f_A||_H1/2. (6.10)

Lambda_A is the conormal in REFERENCE measure, equal on the real slice to j_A partial_nu w. It includes the actual area. The source value and gradient on the rotated wall are bounded from the ENTIRE source on a ball with one extra unit of complex clearance; use A005 Rsrc+1 in (4.8), so Cauchy bounds first source derivatives. Bounded C1 embeddings then give ||f_A||_H1/2<=C_src-tr Msrc. All constants in (6.10) come from the fixed actual forward neighborhood and trace extension, not a new shape inverse.

For large real |x|, the actual scattered field has the complete boundary Green representation

    w(x)=integral_A [w(y) partial_nu_y G(x,y)
                                     -G(x,y) partial_nu w(y)]dS_y.

The normal is material-outward; this sign follows because the exterior annulus has inner outward normal -nu. The incident is not asserted outgoing. Let psi_lm(y)=j_l(|y|) conjugate_coeff(Y_lm(y/|y|)); the bar conjugates fixed polynomial coefficients only. The exact outgoing coefficient is

    c_lm=i[ integral_S2 (-f_A) N_A.grad psi_lm dOmega
                         -<Lambda_A(-f_A),psi_lm composed with X_A> ].
                                                               (6.11)

All fields in this equation are the actual inner response. No opposing-solid evaluation or invented boundary density is used. For a complex radial graph X_A=rho(omega)omega with rho bounded above by A0<A and away from zero, the entire j_l series and its differentiated series give

    |j_l(rho)|<=C A0^l/(2l+1)!!,
    |j_l'(rho)|<=C(l+1) A0^l/(2l+1)!!.

Constants absorb the fixed positive lower radius and complex compact. The real-reference addition identities sum |Y_lm|^2=(2l+1)/(4pi) and |grad_S Y_lm|^2=l(l+1)(2l+1)/(4pi). Differentiating psi_lm composed with rho therefore bounds the summed H1 norms and the summed L2 normal-gradient norms by C(l+1)^3 A^l/(2l+1)!!. H1 dominates H1/2; pairing its full dual with (6.10) in (6.11) proves

    ||c_l(beta)||_2<=C_G Msrc(l+1)^3 A^l/(2l+1)!!. (6.12)

This deliberately enlarged power follows from one spatial derivative of a full degree-l vector, not from truncating high degrees. Real rotation covariance and its holomorphic continuation, followed by the same Laplace-integral lower bound, give the actual unrotated coefficient estimate

    |c_l|<=C'_G Msrc(l+1)^4
                              (A exp(-eta))^l/(2l+1)!!. (6.13)

Thus A004(4.9)-(4.12), with Csrc replaced by C'_G, and the improved Q3 estimate A005(5.6) follow from the ALREADY PAID variational inverse wherever its full domain is indeed preserved. Both poles were supplied by A004(4.3), the actual outer radial/angular factors by A005(5.1)-(5.5), the normals/areas by (6.11), and the full tail by (6.13). This removes the separate CFIE condition as an artificial additional demand. It does NOT put an unproved new predictor geometry inside the old variational neighborhood.

## 6. Final finite test and remaining arrow

The bounded final attempt has now used the exact old recurrence, summed its complete geometry cost, recovered the common-parameter derivative cost, tested the t0 W' term, and completed the full-source norm proof with either the CFIE route or the original variational route. No actual quantitative binding of B_xi,T,d_lambda,epsilon_geo and the rotated angular margins has been supplied that proves (6.7) for the unchanged anchor and then certifies a radius beyond the OLD sufficient domain. The apparent delta^25 factor is real; the inference that it automatically pays all parameter/radius comparisons is unsupported.

First open arrow: establish (6.7) in the actual fixed rotated-forward neighborhood, with r>3t0 and the same full source/width/material guards, from the frozen old constants and derivatives. This is now a concrete inequality involving the true predictor, not a supplied analytic output bound. If it is paid later, the resulting strong full Q3 bound is A004(4.11)-(4.12) with (6.13), then A005(5.6); its useful SIGNED real-core return and nonlinear correction remain separate obligations.

No state or interval increment is reported. No assertion of CB/SC nonexistence, impossibility of continuation, or falsehood of the actual guard is made. This is the accurate mechanism boundary of this author attack.
