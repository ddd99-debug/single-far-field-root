# C007 — direct attack on A003's actual complete complex-zero generator

AUTHOR_RESEARCH. FULL A003 read after it appeared. This replaces the provisional surface-source test with A's ACTUAL volume source. The independent analytic step is an exact full-tail source-cost condition and an attained physical counterexample to automatic source repair. Complex zeros, all angular modes and both real source functions remain.

## 1. Check the generator and identify its exact freedom

A003's normalization is k=1,d=e3,p=exp(iz). For t=|x-y|-(z-y3), direct differentiation gives partial_z t=-t/|x-y|, |grad t|²=2t/|x-y|, Delta t=2/|x-y|. Its entire Si_0 has derivative sin(t)/t, so

    partial_z Si_0=-sin(t)/|x-y|,
    Delta Si_0=2cos(t)/|x-y|.

The expressions extend at t=0 by the given convergent series. Thus A's D=partial_z+(i/2)Delta produces i exp(it)/|x-y|, and A003.3 is correct:

    U=p+Phi*sigma, sigma(y)=exp(iy3)[i h1(y)-h2(y)].       (7.1)

There is no omitted forward string, incoming term or physical free q. Differentiation is legal at every fixed positive distance from compact K.

The map is a REAL-linear bijection from the two real densities to arbitrary complex densities on K:

    h1=Im(exp(-iy3)sigma), h2=-Re(exp(-iy3)sigma),
    |sigma|²=h1²+h2².                                  (7.2)

Consequently the two real fourth-order potentials do not impose an extra source constraint on this full family; they are a faithful encoding of the complete compact complex volume-source family. This does not make sigma a physical load. Both whole-wall equations still have to be solved before normal-trace identification.

## 2. Exact ALL-mode minimum cost for the actual volume source

Restore k in the following calculation, centered at the same origin. Allow the larger L² source class supported in B_rho, containing A's smooth K-source class. Expand sigma(r theta)=sum_lm sigma_lm(r)Y_lm(theta), with ALL real harmonics. Its outgoing farfield has coefficients

    f_lm=(-i)^l int_0^rho j_l(kr)sigma_lm(r)r²dr.          (7.3)

Proof: the farfield is (4pi)^-1 int exp(-ik omega.y)sigma(y)dy; apply the exact complete plane-wave expansion and angular orthogonality. No radius/asymptotic interchange of infinite degrees is needed.

Put I_l(rho)=int_0^rho j_l(kr)²r²dr, strictly positive for EVERY degree, even at j_l(k rho)=0. Cauchy–Schwarz degree by degree and then Parseval give the NECESSARY full-tail budget

    sum_lm |f_lm|²/I_l(rho) <= ||sigma||²_L²(B_rho)
                               =||h1||²+||h2||².        (7.4)

This is sharp in the larger L² ball-source class. Given f, such a source exists exactly when the sum is finite; its minimum-norm coefficients are

    sigma_lm(r)=i^l f_lm j_l(kr)/I_l(rho).                (7.5)

Equations (7.3)-(7.5) prove the full assertion, including every phase. For A's smaller smooth compact K-source class, (7.4) is necessary, NOT by itself sufficient. In particular (7.5) is not a freely realized sound-soft normal or a license to change K.

The tail is factorial, not an unweighted farfield norm. The j_l power series with its decreasing correction ratio, integrated on [0,rho], gives

    I_l(rho)= rho³ (k rho)^(2l)
              /[(2l+3)((2l+1)!!)^2] * [1+O_(k rho)(1/l)]. (7.6)

The error bound is uniform over r in [0,rho]: the absolute sum after the leading term is at most exp((k rho)²/[2(2l+3)])-1=O(1/l). Squaring and integrating proves (7.6). This supplies the whole tail analytically, with all small degrees retained exactly. Interior-ball moments in C002 and volume-source costs here use the SAME positive radial integral for different, explicitly distinguished maps.

## 3. Substitute the actual two-wall Cauchy normal, not an arbitrary farfield

If A003's WHOLE equations hold, U is A's actual p-field and B's actual p-field on their own exteriors. Then v=U|Omega is a full shell eigenfield, q=partial_nuB v=q_B[p], and t=partial_nuA v is the actual A normal. The common scattered farfield equals -Sscript_B q's farfield. Define regular boundary moments

    n_lm(q)=int_partialB j_l(k|y|)Y_lm(y/|y|)q(y)dS_y.

The complete Fourier expansion yields f_lm=-(-i)^l n_lm(q). Therefore the SAME actual q must satisfy SIMULTANEOUSLY

    mu_lm(q)=-(i/k)p_lm, ALL l,m,                        (7.7)
    sum_lm |n_lm(q)|²/I_l(rho) <= ||h1||²+||h2||².        (7.8)

Here (7.7) is the singular outgoing-Hankel moment target from C002, while (7.8) is a regular-Bessel moment source-support/cost condition. They cannot be interchanged. The cost is evaluated on the q produced by the actual full field. It is not paid by selecting an independent coefficient sequence or by the existence of a resonant shell.

## 4. Nonradiating source freedom cannot repair the actual wall mismatch

For any real or complex psi in C_c^infinity(K interior), sigma_nr=-(Delta+k²)psi has Phi*sigma_nr=psi. Thus it changes U only inside K and changes NONE of the physical wall traces, farfield, singular moments of the actual boundary q, or complete shell field. This explicit infinite-dimensional source kernel survives A's two-real-potential encoding. It is not physical boundary-control freedom.

For a fixed legal A, complete outgoing repair again gives the exact identity

    U+P_A[-U|partialA]=U_A[p] on G_A.                    (7.9)

To keep that repair within A's source class, the corrected actual farfield f_A must obey (7.4), and then still meet the smaller smooth-K support condition. An outgoing Dirichlet inverse on A does not automatically provide a compactly supported source inverse inside K.

## 5. A CONCRETE attained failure of this very volume-source budget

Use C006's fixed original-plane material: rho=pi/(4k), c=pi e/(2k) with e perpendicular to d, and A=B_(pi/k)(c). It is strictly radial about zero and contains the whole closed source ball with positive clearance rho. C006 proves from the COMPLETE actual sphere response that its scattered field has a nonremovable singularity at c, outside B_rho, with a nonzero exact l=1 projection about c. The entire tail converges on every punctured compact set; no finite scattered model was substituted.

Every volume potential of an L² source supported in B_rho is analytic near c. If it had the actual farfield, outgoing uniqueness would equate it to the complete sphere field outside A, then analyticity on R³\(closed B_rho union {c}) would give equality near c. That contradicts the proved singularity. Thus the exact actual farfield of this LEGAL attained material satisfies

    sum_lm |(f_A)_lm|²/I_l(rho)=infinity.                (7.10)

This is now precisely A003's volume-source class, not merely the C004 single-layer class. It holds a fortiori for every smooth pair h1,h2 on every K inside this ball. All finite moments can be represented in the enlarged L² volume class by (7.5), yet their minimum squared source costs increase without bound to (7.10). Hence a finite moment construction has no automatic full-tail source limit, even for an actual original-plane response and a finite strictly legal geometry.

The example is a hostile test of generator completeness; A003 already correctly declares itself restricted, so it is NOT a refutation of A003 as written. It does not exclude another choice of source support, another material or a two-wall match. It gives the exact nonautomatic analytic input that any repair claim for this generator must pay.

## 6. Relation to nearest full prior proofs and exact remaining gap

FULL reads of C120 author C003/C004 confirm that whole-wall correction, the actual pair-trace graph and conditional source-cost warnings are OLD methods. That source was a continuous axial line; its single-wall density theorem used axial analyticity and its exact kernel was injective. The present full volume class keeps all m and has the explicit nonradiating kernel in section4. The exact singular-value weight (7.4) and attained support countertest (7.10) are direct present calculations, not inherited theorem labels or asserted new global mathematics.

C088 FINITE_CUTOFF_COST_ADDENDUM (OID 0209a5526451476d849fa394e0fd1c0259de64ae) and ORIGINAL_PLANE_RETURN_TEST (9993aa5dadb5d7a635d5417cca8fb639ecd5b31c): FULL reads. Their factorial cost concerns actual REAL wall velocities at an AUXILIARY radial seed; (7.10) concerns compact COMPLEX volume-source realization of an attained original-plane scatter. Neither theorem is transplanted into the other's norms or geometry. Their warning that finite exact moments do not imply a full physical limit is directly relevant. No worldwide/corpus novelty claim follows from this comparison.

The first researched gap for A003 is now precise: produce h1,h2 and BOTH whole radial walls with their fixed support clearance, such that the actual q simultaneously meets (7.7), the full source budget/support condition (7.8), and the two entire-wall equations. No such source/geometry or source-cost-controlled correcting sequence has been obtained. A003's real potentials and full kernel formula alone do not produce this missing state.

Reproduction: differentiate the Si_0 kernel; verify the real-linear bijection (7.2); project the exact farfield into EVERY real spherical mode; apply sharp radial Cauchy–Schwarz; use the explicitly proved singularity/continuation argument of C006. No floats, scans, inverse assumption, service request or final-auditor verdict is used.
