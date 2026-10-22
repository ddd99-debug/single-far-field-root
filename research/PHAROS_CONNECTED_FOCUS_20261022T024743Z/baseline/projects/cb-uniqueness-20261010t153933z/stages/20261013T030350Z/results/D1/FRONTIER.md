# D1 frontier — first saved 03:15:18 UTC; whole body saved 03:25:10 UTC

**Scope/status.** Fixed original unit plane and arbitrary complete smooth CB pair; all hidden fields retained. Section 9 gives the requested concentrated N calculation with the entire shell eigenspace. Candidate helper advice only, no native submission or claimed uniqueness.

**Actual forced test.** With mu=LV=q_1 delta_Gamma1-q_2 delta_Gamma2 and Rf=Phi_k*f,

    psi=R(conjugate(V)),
    <mu,psi>=-||V||^2,
    F_{P_2(psi|Gamma2)-P_1(psi|Gamma1)}(-d)=||V||^2.    (F1)

P_j is the complete own-exterior outgoing Dirichlet inverse. Thus zero-wall corrections restore the entire positive mass at the original-plane reciprocal direction. Homogeneous corrections cannot change <mu,psi>.

**Actual complete dual-row construction.** For compact L2 g set exterior pieces K_1(g|G1), -K_2(g|G2), where LK_j=-g and the complete wall value is zero. Lift each normal trace to an interior H2 function b_j with zero value; §5 supplies an explicit collar Poisson formula. Put

    f_1=-Lb_1-g|D1,    f_2=-Lb_2+g|D2.
    R(f_1+g)|Gamma1=0, R(f_2-g)|Gamma2=0.
    integral p(f_1+f_2)=integral gV.                   (F2)

Every pair of volume tests with these zero rows has this same plane pairing. If g is supported in E, matching implies the right side is zero. If g=conjugate(V), the plane pairing is ||V||² but the complete interior relative row contributes -||V||². This is an explicitly constructed test with its exact unpaid compensation, not a separating annihilator.

**N actual source-selected mixed term.** For u=U_-|Omega, any e in the FULL shell eigenspace, psi_e=R(1_Omega conjugate(e)), A_e=integral_Omega p conjugate(e), B_e=integral_Omega u conjugate(e),

    integral_Gamma+ q_+ psi_e=A_e,
    integral_Gamma- q_- psi_e=A_e-B_e.                 (F3)

In particular the outer-minus-inner pairing for e=u is M=||u||²>0. Their respective original-plane far-field values are exactly A_u and A_u-M; the difference M is fully paid. For an entire real orthonormal shell basis e_l, these differences are every coefficient c_l of u and sum |c_l|²=M. Projecting g off the entire shell eigenspace also kills the plane pairing in (F2).

**First unpaid arrow.** Independently force the correction far-field in (F1) to vanish for these ACTUAL induced traces, or otherwise remove the -integral gV row without removing its equal plane term. Original matching specifies only the responses to -p on the two walls; it does not give this new trace-pair equality. The requested universal source separator remains unconstructed. General N/X/CB/SC remain OPEN.

**Proof record.** One principal body PROOF.md §§1–9, with all signs, full Cauchy jumps, Sobolev domain, explicit row construction, lift independence, family exhaustion and N specialization. A1/A2 frontiers were read after concentration; no sibling result is used as a premise. No descendants, fact_submit or computation.

03:30 source-kernel extension (PROOF §10): with sigma=(1,-1), the FULL original-source sine quadratic is exactly -8 pi k ||V||²; the cosine quadratic is zero. It follows from Xi_k=i exp(ik|x-y|)/(8 pi k), LXi_k=-Phi_k, and Xi_k*conjugate(mu)=-psi. This is a concrete surface-source expression for the paid nonzero mass, not a new CB-specific restriction. Author checkpoint/self-audit: REVIEW.md.
