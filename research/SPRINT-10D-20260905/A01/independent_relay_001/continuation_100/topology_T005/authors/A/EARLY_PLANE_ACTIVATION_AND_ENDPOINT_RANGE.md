# Early full-plane activation: actual estimates and their limit

AUTHOR_RESEARCH supplement to GLOBAL_RETURN_OR_OBSTRUCTION.md. It addresses the lead's request to distinguish avoiding a constant-phase hypothesis from proving control. No terminal theorem or general range result is claimed.

## 1. A fully defined bypass input

Let q_res(v) be the exact two-mode incident field whose total field on the round shell is φ0+(u+iv)φ3P3 (fix a common phase χ, or remove it consistently). Let p_perp=p−j0+7i j3P3, so p_perp contains ALL other plane modes. Consider

    g(v,τ)=q_res(v)+τ p_perp, τ real.

At τ=0 the round walls are exact. At τ≠0 their actual residual is τ f, where f is the complete plane mismatch, because degrees 0,3 have zero mismatch. Thus keeping the round geometry is not a solution when τ≠0. An early-plane bypass must solve the complete zero-wall equation on deformed walls.

For a concrete endpoint-defined competitor, traverse a polygonal input path in the two source variables: first increase τ from 0 to a fixed τ0>0 while retaining the original resonant source; then interpolate that source to p03 while keeping τ=τ0; finally raise τ to 1. This is the entire input

    q0+s τ0 p_perp                 (0≤s≤1),
    (2−s)q0+(s−1)p03+τ0 p_perp    (1≤s≤2),
    p03+[τ0+(s−2)(1−τ0)]p_perp    (2≤s≤3).

The final source is exactly p. Actual walls, real controls and their endpoint vanishing remain to be solved. Only the initial point is supplied as an exact state. No numerical path or near-root is inferred.

## 2. Exact all-mode forward normal factors at the round inner material

Let U_perp be the actual total field for incidence p_perp and inner ball B_a. Its trace on r=a is zero and its outer trace is f. Write a_perp=∂rU_perp(a), b_perp=∂rU_perp(b). Before removing degrees 0,3, the complete plane coefficients in the P_l basis are

    (a_p)_l=−(2l+1)i^(l+1)/(a²H_l(a)),
    (b_p)_l=(2l+1)i^l[j_l'(b)−H_l'(b)j_l(a)/H_l(a)]. (2.1)

The first identity uses j_l'H_l−j_l H_l'=−i/a². The second differentiates the actual field j_l(r)−j_l(a)H_l(r)/H_l(a). Subtract the degree 0,3 contributions to obtain a_perp,b_perp. These are the derivatives of the INNER obstacle's field at the outer trial wall, not the outer ball's own density.

The all-l Hankel bounds in the main proof and derivative recurrences show that these coefficients are bounded by polynomial factors times C^l/(2l−1)!!. Hence they are entire angular functions and bounded multipliers on every fixed A_τ^{1/4}. One explicit multiplier bound for a P_j series m=Σm_jP_j is

    ||multiplication by m||_{A_τ^{1/4}→A_τ^{1/4}}
       ≤ Σ_{j≥0}|m_j|(2j+1)(j+1)^(1/4)e^{τj}.       (2.2)

Every sum used here converges; none is truncated. Denote the resulting finite bounds at inner and outer widths by A_perp and B_perp. The same derivation applies to the finite resonant coefficients for any bounded interpolation along the above path.

## 3. What turning on τ actually changes

At the round inner geometry the actual normals are exactly

    c_a(v,τ)=c_a(v,0)+τ a_perp,
    c_b(v,τ)=c_b(v,0)+τ b_perp.

Use the full scalar real map

    A_(v,τ)h=γ^(-1) Im[c_b(v,τ)^# E(c_a(v,τ)h)].

It is meaningful also when the outer residual is nonzero; it is the perpendicular part of the actual normal shape derivative. With R_E=QK_b, C_a=|γ|(1+|u+iv|μ_σ), C_b=|α|+|β(u+iv)|μ_T, direct expansion gives

    ||A_(v,τ)−A_(v,0)||_{X→Y}
       ≤ C_1|τ|+C_2τ²,
    C_1=R_E(B_perp C_a+C_b A_perp)/|γ|,
    C_2=R_E B_perp A_perp/|γ|.                      (3.1)

This is an actual full-response operator estimate, not an inverse estimate. Combining the normalized high harmonics from the main proof with (3.1), ANY centered finite-control augmented inverse, if it exists at this round forward state, has

    inverse norm ≥
      1/[Γ1|v|+Γ2v²+C_1|τ|+C_2τ²].                (3.2)

No small residual is called exact: the round τ≠0 states used in (3.1) are not double-zero states. They are used to identify a true forward perturbation and the cost of its possible inverse.

## 4. Transfer of the lower-cost test to actual nearby exact states

The preceding conclusion can be stated on an actual exact deformed state if one exists near a common-phase round seed. Let δ_g=||Φ−bw||_{12,H}+|Q−Qbar|. Use one fixed geometry annulus with positive slack for a compact modulus interval; choose a common positive input width σ and output width T_Q=σ+log(1/Q). Normalize the output by Q^(−N). This is the exact isometry A_(T_Q)^{1/4}→A_σ^{1/4}, not a scalar v-rescaling.

The OLD FORWARD estimates, independently of the failed real inverse, give for uniformly bounded entire inputs in this neighborhood

    ||hat A_(Φ,Q,v,τ)−hat A_(sphere,Qbar,0,0)||_{X→X}
       ≤ C_g δ_g+Γ1|v|+Γ2v²+C_1|τ|+C_2τ²,        (4.1)

after enlarging the constants on a fixed compact source set. Here hat A=Q^(−N)P_{≥1}γ^(-1)Im[c_b^# E_(Φ,Q)(c_a·)].

To see the exact domain justification, factor E_(Φ,Q)=M1^(−1/2)Q^N K_(Φ,Q)Q^(1/2)MQ^(1/2) as in C095. Its normalized difference is Lipschitz in δ_g by the Green/Robin Neumann construction and the uniformly nonzero finite Hankel denominators. All input multipliers act on σ and output multipliers on T_Q; conjugation by Q^(−N) transports the latter bounds without comparing Q^l to Qbar^l in an unnormalized norm. The corrected r=0,4 rotation/Leibniz estimates and one radial derivative give Lipschitz normal multipliers at orders 1/4+3 from the actual forward solution. This uses only bounded source evaluation on the fixed complex compact and the FORWARD inverse, not the real-wall inverse or division by b_R. The finite radius/geometry margins provide a finite C_g. Thus the product telescoping identity yields (4.1). It is restricted to precisely this small fixed forward-analytic chart; it is not a global estimate.

At the reference common-phase point the normalized operator is compact by the main proof. The same centered high-mode argument therefore bounds any isomorphism inverse on an actual exact state from below by the reciprocal of the right side of (4.1). In particular trying to bypass the crossing with both τ and geometry displacement tending to zero cannot preserve a uniformly bounded inverse. This is a necessary cost estimate; it neither rules out a singular bypass nor supplies any upper cost, existence or boundary-winding control. A fixed positive τ0 can remove this particular lower-bound divergence, but the estimate gives NO upper inverse at τ0.

## 5. Endpoint slope and the remaining actual compatibility

For an ACTUAL exact p pair Φ*, linearity at fixed geometry gives

    M_(Φ*) p=Z(Φ*,p)=0,
    M_(Φ*)(p−q0)=−M_(Φ*)q0.                        (5.1)

This is a useful precise reduction of the endpoint affine-slope forcing. It is the actual full response to a finite incident source. It is not a finite angular residual on deformed walls. The endpoint is not supplied by this identity.

The lead's proposed third source R=(∂3−i)q0 has a different response M_(Φ*)R. No identity derived here puts −M_(Φ*)q0 into the range of the centered true real map augmented by Q1,Q2,R. No Fredholm property, closed range, sole translation kernel or one-dimensional cokernel is assumed. Merely subtracting a translational pole from an inverse does not prove boundedness of the remainder, and making its third coefficient εz does not prove εz→0 without an estimate.

The constant-phase countertest demonstrates an actual independent all-mode loss even after finite centering; it does not show that this loss occurs at a hypothetical original-p endpoint. Early nonresonant activation avoids the exact constant-phase hypothesis but, with present evidence, yields only (3.1) and the LOWER inverse-cost tests (3.2)–(4.1). There is no upper control estimate closing the alternative path or the endpoint compatibility in (5.1).

## Scope and first unsupported implication

The false shortcut is “turn on a small plane tail before phase crossing, so the corrected real inverse is uniformly controlled.” Equations (3.2)–(4.1) show why arbitrarily small activation and small geometry cannot establish that shortcut. The first unproved implication is that a finite positive activation along an actual exact deformation has a controlled complete centered inverse that realizes the endpoint slope (5.1). No numerical substitute was attempted.
