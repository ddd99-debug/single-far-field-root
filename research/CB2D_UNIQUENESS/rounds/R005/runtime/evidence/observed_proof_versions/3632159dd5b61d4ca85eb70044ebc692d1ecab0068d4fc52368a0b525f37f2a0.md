# R005 B M008: actual time reversal, singular angular classes, and the failed differential closure

Status: AUTHOR_RESEARCH. This continues the actual operator entrance M007 after the first regularity failure. No new physical illumination or material is constructed. All distributions below are mathematical arguments of the fixed linear physical maps; the bearing input remains the prescribed unit delta_d.

## 1. Hypotheses and dependencies

Use exactly M007's strictly nested legal two-wall setting, all-k full annular eigenspace E, actual source q, layer convention Phi=(i/4)H0^(1), and exact physical incoming kernel K. Define F_g(omega)=-integral_Gamma exp(-ik omega dot y) q_g(y) ds. This is the normalization of the fully read R001 ROOT_FULL_SOURCE_RADIATION_001.md. The circle is equipped with ordinary angular measure dtheta when a smooth function is identified with a distribution.

The fixed complete bodies I/ATOMIC_SOURCE_EXTENSION_001, N2b/ANGULAR_REGULARITY_FAILED_STEP_005, and A/PHYSICAL_REGULARITY_BOUNDARY_002 were acquired and read, not inferred from their status or summary. In particular blanket angular regularity is false even for the actual nested two-wall kernel. This paper does not reuse that construction as an original-problem counterexample.

## 2. Deriving the actual incoming transformation from the full layer

Let C be the antilinear antipodal conjugation on distributions, characterized by P_(Cg)=overline(P_g). For a density f this is (Cf)(omega)=overline(f(-omega)). Put beta=1/(4pi). For real x,y,

    Phi(x,y)-overline(Phi(x,y))=(i/2)J0(k|x-y|),
    J0(k|x-y|)=(1/(2pi))integral_S1 exp(ik omega dot x)exp(-ik omega dot y)dtheta.

If U_g=P_g-S q_g, define

    Tg=Cg-i beta (C F_g)dtheta.                             (2.1)

The incident field determined by this distribution is

    P_(Tg)=overline(P_g)+(S-overline(S))overline(q_g).

Consequently

    P_(Tg)-S overline(q_g)=overline(U_g).                    (2.2)

The field on the right has zero physical wall value. The scattered part on the left is an outgoing single layer. Exterior uniqueness therefore proves, for the actual source map,

    U_(Tg)=overline(U_g),  q_(Tg)=overline(q_g),
    F_(Tg)=C F_g,  T^2 g=g.                                (2.3)

The last equality follows by applying (2.2) twice and using injectivity of the incident/source map, proved in M007 with every signed mode. This does not invoke a distributional spectral theorem or discard resonant modes. Equivalently T=C S_ang where S_ang g=g+i beta F_g dtheta; this notation records the exact normalization and is not used to assume a new operator property.

For g in the relative kernel K, its far field is the same for the two walls. Formula (2.1) then gives the SAME incoming distribution whether calculated from the inner or the outer wall. Equation (2.2) vanishes on both walls. Thus T preserves K and corresponds, under K isomorphic to E_H, exactly to phi maps to overline(phi).

## 3. The sole atom forces two classes, not infinitely many

For the original g=delta_d,

    T delta_d=delta_(-d)-i beta overline(F_delta_d(-omega))dtheta.       (3.1)

The correction is smooth and retains the full nonzero actual far field. No replacement by the antipodal atom alone is legitimate. The two distributions delta_d and T delta_d are linearly independent: their singular supports are the distinct points d and -d, and a smooth term cannot cancel either atom. Hence the actual annular eigenspace has dimension at least two if the original same-data nesting exists. This is a reconstruction of the known independent-two-phase obstruction, not a new exclusion.

More precisely K_infinity=K intersect C-infinity(S1) is T invariant. On the finite-dimensional quotient K/K_infinity, T is induced by C. If delta_d belongs to K, the quotient contains its two independent antipodal atom classes. The antilinear operation is an involution, so iteration yields only this finite orbit. There is no inference to arbitrarily many independent inputs.

The full-body parent author construction math/M_UNITARY_ATOM_STRESS_006.md passes this particular stress test. Its K has kernel span{1,delta_alpha,delta_(alpha+pi)}, and its common nonzero column is delta_alpha+(i-1)1. The prescribed atom and its time reverse remain in that three-dimensional space. I checked its distributional kernel calculation, analytic exponential extension, spectral factorization on the smoothed vector Kg, and normalization of P0 delta. They do not rely on an actual obstacle realization. Thus the calculation refutes only an inference from the listed unitary/analytic/reciprocal algebra. No physical conclusion is imported from it.

## 4. Precisely isolating the plane by differential annihilators

Take t=d dot x and y=d_perp dot x. Write D_d=ik-partial_t. If a Helmholtz solution P in a connected open set satisfies D_d P=0, then P=e^(ikt)h(y) and the Helmholtz equation gives h''=0. Thus

    ker(D_d on Sol_k)={e^(ikt)(a+b y)}.                    (4.1)

The one annihilator does NOT isolate the unit plane. On the incident distribution side its multiplier is ik(1-d dot omega), with a double zero at omega=d. Its distributional kernel is span{delta_d, angular derivative of delta_d}. This matches (4.1), including its linear transverse factor.

Adding partial_y P=0 forces b=0. An amplitude condition at one point then selects exactly p=e^(ikt). Therefore the original range test can also be stated as the existence of phi in E such that

    D_d(Acal phi)=0,  partial_y(Acal phi)=0,
    (Acal phi)(x_*)=exp(ik d dot x_*).                    (4.2)

These are exact linear conditions on the entire physical inner branch, and use the original direction and coefficient. They have not been shown inconsistent with the full two-wall Cauchy relation.

## 5. Why the annihilators do not create an annular invariant space

Let phi be the actual restriction of U to A. Since phi=0 on each wall, its tangential derivative is zero there. With each material normal nu and q=partial_nu phi,

    (D_d phi)|Gamma=-(d dot nu)q,
    (partial_y phi)|Gamma=(d_perp dot nu)q.               (5.1)

Neither is generally zero. Indeed q cannot vanish on an open wall arc, by smooth-wall Cauchy uniqueness for the nonzero Helmholtz field. A closed Jordan curve cannot have d dot nu identically zero, since that would make its tangent direction everywhere parallel to d. On an arc where d dot nu is nonzero, the first trace in (5.1) cannot vanish identically. Thus D_d phi is NOT in E for the original nonzero field. Likewise partial_y phi is not in E. This is a concrete failed closure line, not merely an absent estimate.

For a planar rotation field K_o=J(x-o) dot grad, the boundary trace is (J(x-o) dot nu)q. This may vanish in a rotationally symmetric special case, but there is no invariant action for every legal wall. The presence of translation derivatives cannot be replaced by this exceptional symmetry.

Because D_d p=0, D_d U=D_d s is outgoing. Its boundary values are exactly the first term of (5.1), and its full far field is ik(1-d dot omega)F. For the outgoing rotational probe K_o s, one must ALSO retain the incident subtraction: its wall trace is (J(x-o) dot nu)q-K_o p, whereas K_o U has trace (J(x-o) dot nu)q and is not in general outgoing. The rotational probe's far field is the corresponding angular derivative with the center phase retained. The positive source Gram form reconstructed in ROOT_FULL_SOURCE_RADIATION_001 is therefore a form on outgoing source fields with generally NONZERO wall traces. It is not a positive form on E whose kernel contains phi. Mapping it to E by deleting those traces would discard the actual source q and is the first invalid line in that attempted coercivity argument.

## 6. Actual-source regularity test and exact remaining range arrow

M007 gives, with all interior and annular resonances retained,

    K=B_R^(-1)(C_R(E_R)),
    (B_R g)_m=-2i i^m <exp(ik omega dot o)g,exp(-im beta_angle)>
                  /(pi R H_m^(1)(kR)),  m in Z.

The physical two-wall constraints enter through E_R and C_R. The smoothness of C_R phi does not bound the Hankel-multiplied sequence. Equation (2.1) additionally controls its conjugate antipodal singular class, but preserves rather than removes the two atomic classes associated with the independent real phases. Equations (4.2) isolate the exact source; (5.1) explains why a differential invariant-subspace proof fails.

The single first unproved arrow remains:

    the ACTUAL two-wall Cauchy range C_R(E_R) does not contain the
    entire sequence b_m=-2i exp(ik d dot o)i^m exp(-im alpha)
                              /(pi R H_m^(1)(kR)), for all m in Z.

The zero-mode normalization is included. No claim of angular regularity, phase incompatibility, or exclusion of this sequence has been proved. The stronger blanket regularity formulation is false, while this particular single-atom disjointness remains undecided by the derived operator constraints.

## Reproduction and scope

Check Phi-overline(Phi), the exact J0 angular integral, (2.2), the involution using exterior uniqueness, the singular-support argument, the double-zero distribution calculation, and each physical boundary trace (5.1). Every step is symbolic. No finite chart count, asymptotic mode truncation, numerical residual, optimization, altered physical source, whole-problem verifier, or nonauthor audit is used. All new statements are author research.

Terminal verdict for the assigned original-source exclusion: CHECKPOINT.
