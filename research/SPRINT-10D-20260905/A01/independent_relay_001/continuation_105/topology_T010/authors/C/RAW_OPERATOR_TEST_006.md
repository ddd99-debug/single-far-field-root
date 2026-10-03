# AUTHOR C — explicit fixed-space raw operator and its complexification

AUTHOR_RESEARCH. Targeted response to the lead's request to scrutinize HOSTILE_REGULARITY_CHECK_002. This expands its Steps1–4 and separates denominator control from the old whole inverse. No seed-root or nonlinear-advance claim is added.

## 1. The two analytic copies and arbitrary Banach directions

Use a real-centered geometry state (Phi_c,Q_c), current width H, T_c=H-2delta and sigma=T_c-log(1/Q_c)>0. The geometry input norm is the old twelve-derivative sup norm on A_H. A complex direction is an arbitrary element of the complexification of the REAL symmetric Laurent-coefficient space, not merely a finite Laurent polynomial. The same complexified Phi and Q are used in both copies because reflection fixes the original real geometry coefficients. For complex-valued incident data regarded as a REAL Banach space, use a doubled complexification (q_plus,q_minus), with real slice q_minus=q_plus#. Both copies have a bounded X_L norm. This permits arbitrary input Banach directions as well as the actual finite parameter family.

Let E_plus be outgoing and E_minus the incoming companion, with kernels exp(+-iR)/(4pi R). The latter is obtained by conjugating FIXED coefficients on the real slice, then holomorphically continuing. It is not obtained by conjugating Phi,Q or a moving complex evaluation point. Set

    zeta_plus=u+iv, zeta_minus=u-iv,
    a_plus=e^(-i chi) partial_nu U_plus,
    a_minus=e^(i chi) partial_nu U_minus,
    b_plus=e^(-i chi) partial_nu U_plus|B,
    b_minus=e^(i chi) partial_nu U_minus|B.

The entire incident and the actual inner Dirichlet problem occur in each copy. The complex normal, area and square-root factors use their analytic branches near the positive real seed factors. Arbitrary small complex geometry directions preserve the branches by the same C2 perturbation bounds; they need not describe physical obstacles.

Define bounded holomorphic multipliers

    b_R=(zeta_plus b_minus-zeta_minus b_plus)/(2iv),
    b_I=(b_plus-b_minus)/(2iv).

For a pair F_plus,F_minus the complexified projections are

    R F=(zeta_plus F_minus-zeta_minus F_plus)/(2iv),
    S F=(F_plus-F_minus)/(2iv),
    J_b F=(b_minus F_plus-b_plus F_minus)/(2iv b_R).   (R1)

The last formula follows by expanding S-(b_I/b_R)R. It makes the reflection algebra explicit. The denominator 2iv is fixed; b_R uses its full ellipse/multiplier inverse. There is no reciprocal of b_plus or b_minus individually.

The raw shape operator is therefore the SINGLE complex-linear map of the complexified real speed h,

    A h=c0/(2iv) [ (b_minus/b_R) E_plus(a_plus h)
                         -(b_plus/b_R) E_minus(a_minus h)]. (R2)

It acts on one h, not two independent wall velocities. At real states/speeds this restricts exactly to the old real operator. Equations(R1)-(R2) show that R/S and formal reflection do not themselves create a second physical control or an antilinear dependence on the complex state.

## 2. Output multiplication conjugated by the ACTUAL Q

Put D=Re log(1/Q). If |log Q-log Q_c|<c1 delta, the varying target width T_Q=sigma+D is within c1 delta of T_c. All coefficient functions needed below are controlled there by the old corrected p+3 normal/multiplier estimate, since H-T_Q has a positive delta margin.

For any analytic multiplier a at width T_Q define, first on finite coefficient vectors,

    T_Q[a]=Q^(-N) M_a Q^N.                          (R3)

Its matrix entry (l,m) is a_(l,m) Q^(m-l). With the exact Hilbert weights,

    ||Q^N f||_(sigma+D,p)=||f||_(sigma,p),
    ||Q^(-N)g||_(sigma,p)=||g||_(sigma+D,p),

because |Q|=exp(-D); the complex phase only multiplies each coefficient by a unit-modulus scalar. Consequently

    ||T_Q[a]||_(A_sigma^p -> A_sigma^p)
       <=||M_a||_(A_(sigma+D)^p -> A_(sigma+D)^p).    (R4)

This is an exact norm inequality. Q^(-N) is NOT asserted bounded on an unshifted space. Nor does a bound at sigma for a imply (R4): its full target-width multiplier bound is essential. When Q varies the physical target width varies, but the conjugated operator's domain AND range remain the ONE fixed A_sigma^p.

The same identity applies to b_plus/b_R, b_minus/b_R, and M_1^(-1/2). For either propagation sign, the old normalized Green operator is

    K_plus/minus=Q^(-N) M_1^(1/2) E_plus/minus
                                      Q^(-1/2) M_Q^(-1/2).

Thus, in the written order,

    Q^(-N) E_plus/minus(a_plus/minus h)
      =T_Q[M_1^(-1/2)] K_plus/minus
                          Q^(1/2) M_Q^(1/2) M_(a_plus/minus) h. (R5)

All right-side factors are bounded on A_sigma^p. The final inner factors require their inner-width bounds; the first factor requires the target-width bound. Substituting (R5) in (R2), with the further T_Q[b_-/b_R] and T_Q[b_+/b_R] factors, displays a bounded fixed-space raw operator with every order retained. There is no commutation of K with any multiplier.

## 3. Why these are norm-holomorphic, including nonfinite geometry directions

The old Green construction parameterizes the complex radial segment by s(x)=(1-x)log Q, with x in [0,1]; its conjugation is Q^(-x N). In ordered x,x' the decay estimates use Re(s(x)-s(x')), and the conjugated equation is on fixed C([0,1],A_sigma^p). Its kernel's ordering in x is independent of the state. The potential, reference conormal and source/gauge coefficients are holomorphic along EVERY small complex Banach direction of Phi and the doubled input: they are compositions, derivatives up to the fixed required order, analytic square-root/matrix inverses, and the weak-kernel variational inverse of the original proof. The uniform twelve-derivative bound plus the reserved spatial margin controls these operations for arbitrary norm-bounded directions, not only polynomials. The incoming kernels satisfy the same estimates with conjugated fixed constants.

For (R3), a finite matrix entry is holomorphic along each such direction, and (R4) is a uniform bound on the entire c delta state ball. To see that weak coefficient holomorphy suffices here, apply the scalar Cauchy formula to each matrix coefficient, then to pairings with finite vectors. Uniform boundedness permits extension to all Hilbert vectors. The Cauchy coefficients define bounded operators with norm <=M r^-n on any line-disk of radius r. Their norm-convergent power series agrees with every matrix entry, hence with the operator. This gives norm holomorphy on lines; locally bounded line-holomorphy yields the Banach Fréchet expansion by the Cauchy coefficient/polarization argument. The same argument works for K through the fixed-space integral equation and its uniformly convergent Neumann series. Thus mere finite-entry holomorphy is not being used without the essential uniform operator bound.

The resulting raw normalized operator has a bound M independent of delta on a c delta ball, BEFORE any inverse of the real wall system is invoked. The delta scale accounts for changing Q and for terminal coefficient evaluations; the p=1/4 and p+4 normal estimates use only the already corrected r=0,4 spatial orders. Parameter derivatives may be taken by Cauchy without claiming extra spatial derivatives on the original endpoint.

## 4. The row denominators are a separate, explicit issue

For n<32 the original denominator is D_n(u)=A_(n+3,n)(0), independent of u. Its nonzero finite values are EXACT old certificate premises. There is no search for their complex-u zeros, and no new lower bound is inferred from a verdict.

For n>=32, parity removes the quadratic term from row n+3,column n. Exactly

    D_n(u)=M_(n+3,n) {v(alpha er_(n+3)-beta er_n)
                         +u(alpha ei_(n+3)+beta ei_n)}.       (R6)

Here er/ei are fixed real seed Hankel-ratio parts. They are not recomputed at complex u. The real high-degree er_n>0, alpha<0, beta>0 and the complete old tail bounds give, for complex |u|<=.1 as well as real u,

    |D_n(u)|>=v beta er_n M_(n+3,n)
       [1-(|u|/v) rho(1+(|alpha|/beta) qplus^3)]
      >=v beta er_n M_(n+3,n)(1-1.001 rho)>0,        (R7)

with rho=10^-18. This is the reverse triangle inequality; it does not use an order relation for complex u. Using er_n>=.2 Qbar^(n+1), M_(n+3,n)>=5/16 gives a uniform bound on Qbar^(n+1)/D_n(u). Thus the complete diagonal of these ratios is bounded and holomorphic on a fixed neighborhood of the real interval. The same scalar Cauchy argument supplies its operator holomorphy. This denominator neighborhood is independent of the one later needed for the WHOLE inverse.

At changed complex Q,

    D_n(Q,u)=(Q/Qbar)^(n+1)D_n(u).

Its only extra scalar zero would be Q=0, outside the chosen modulus neighborhood. To avoid an exponential unboundedness error, write a high row using v=Q^(-N)F:

    F_(n+3)/D_n(Q,u)
      =Q² [Qbar^(n+1)/D_n(u)] v_(n+3).              (R8)

The coefficient shift by three is bounded in the fixed A_sigma space, with uniform polynomial/exponential finite-shift factors on compact sigma intervals. Equation(R8) is the exact fixed-space normalized high map. Its low rows1,2 are retained separately as bounded finite coordinate functionals. This proves bounded holomorphy of the raw whole augmented operator, not its invertibility.

## 5. Actual source/control columns and their derivatives

For the doubled phase-reduced incident variation f_plus/minus, form

    F_plus/minus=f_plus/minus|B-E_plus/minus f_plus/minus|A,
    e(f)=c0 (b_minus F_plus-b_plus F_minus)/(2iv b_R). (R9)

Trace composition of arbitrary X_L inputs is bounded holomorphic into the required spaces because the entire physical embeddings remain inside the stipulated larger input compact. Equation(R4) and the exact normalized propagation control the high part. For the two actual control columns use their entire fields Q_j, not frozen P_j. Their plus/minus coefficients are

    Q_j,plus=e^(i chi) gamma (u+iv)/(alpha v Delta_j) J_j,
    Q_j,minus=e^(-i chi) gamma (u-iv)/(alpha v bar(Delta_j)) J_j,

where J_j=j_j(r)P_j and Delta_j is a FIXED nonzero seed number. The reflected radial basis has real power-series coefficients. At complex u,chi these are still bounded holomorphic finite entire fields. Their u derivatives are obtained by differentiating the displayed linear u numerator (no inverse of zeta is needed), and their chi derivatives multiply by +i and -i respectively. The physical family q_plus=(1-t)q0,plus+t p_plus+sum c_j Q_j,plus and its reflected companion have all their t,u,chi,c derivatives through these explicit formulas. Mixed source/control terms are therefore part of the raw map and its Cauchy derivatives.

At real parameters only the plus fields are physically incident, and the coefficients c_j and rates remain REAL. At the seed, substituting the two mismatch columns and b_plus/minus=alpha+beta(u+-iv)P3 into (R9) gives e(Q_j)=P_j exactly; at deformation their complete high response must be solved anew.

## 6. Where invertibility enters, and width consistency

Let Lc be the actual REAL complete normalized augmented operator at the real center, at the reduced sigma just chosen. Its uniform inverse norm Mc is an EXPLICIT old-premise invocation of an:real-inverse, with the seed complete Hilbert inverse/certificate behind it. It is not deduced from (R7), a nonsingular Q-control block, or raw boundedness.

From Sections1–5, on a c delta complex state ball the raw normalized L has norm <=M. Cauchy on line-disks gives

    ||L(S+v)-Lc||<=C M ||v||/delta

for ||v||<=c delta/4. Choose a smaller state ball c' delta with Mc C M c'<1/2. Then

    L(S+v)^-1=[I+Lc^-1(L(S+v)-Lc)]^-1 Lc^-1

is a norm-convergent Neumann series, uniformly bounded by 2Mc. This proof remains valid for arbitrary Banach directions because the raw map bounds did. The high-only inverse can be treated separately by the SAME argument if its own complete real-center inverse has been supplied; augmented invertibility alone does not imply shape-high invertibility away from the seed. On the old local neighborhood, the high-only real inverse follows by its separate perturbation from the seed high inverse, as in C102 L2.

Finally compare widths ONLY at the real center. The original wider-space correction belongs to the reduced space and solves the same infinite coefficient equations, with the same actual G_j, same D_n(Q,u), same physical forcing, and same real control coordinates. The reduced complete augmented inverse is injective, so its answer equals that restriction. Outer real recovery and the prescribed Laurent gauge are unique as well. Complex extensions need not agree on a fictitious common large parameter disk; this real identification suffices to show that interpolation differentiates the originally selected real sequence.

## 7. Outcome and limits

No obstruction was found in the requested R/S, output-conjugation or formal-reflection tests once (R1)–(R9), both incoming/outgoing copies, and the true shifted denominator are retained. The old whole real inverse is a distinct prerequisite; denominator nonvanishing does not upgrade it. The detailed operator decomposition supports the polynomial-radius finite-step argument as AUTHOR_RESEARCH under the complete original premises. Independent reconstruction remains required, especially of the old normalized propagation/multiplier estimates.

This establishes no actual zero-control branch, no simple determinant root, no larger protected region, and no original-plane endpoint. The physical budget remains conditional on the actual branch. No new numerical calculation or old certificate replay was performed.
