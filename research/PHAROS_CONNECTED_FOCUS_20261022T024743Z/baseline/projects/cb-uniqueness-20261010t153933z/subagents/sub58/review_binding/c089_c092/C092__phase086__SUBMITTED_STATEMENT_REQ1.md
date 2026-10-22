# C092 A1 V2: transverse instability for distant longitudinally separated seeds with acute forward overlap

Complete author candidate extending the preserved V1 STATEMENT.md/PROOF.md. No A1 independent verification claim. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested gpt-6-astra/ultra; effective backend UNKNOWN. Original complete alternative remains UNRESOLVED.

Fix the original k>0, d∈S² and coefficient-one incident plane p(x)=exp(ikx·d). Let D_1,D_2 be ANY two fixed nonempty original-admissible obstacles: bounded open sets with C∞ one-sided boundary and connected own exteriors. Material and boundary components may be multiple. Let f_1,f_2 be their complete complex far fields, each normalized by exp(ikr)f_j(θ)/(4πr). Impose the explicit physical forward-overlap condition

    c_0=Re[f_1(d)conjugate(f_2(d))]>0.                      (F)

No symmetry, convexity, size, spectral, congruence, nonzero-backscatter or nonvanishing-wall-trace assumption is imposed. (F) is not asserted automatic for arbitrary seeds.

For a∈R³ define the actual complete same-plane objective

    E(a)=1/2 ||f_(D_1)-f_(D_2+a)||²_L²(S²).

There are finite constants C≥0 and T>0 depending only on these fixed seeds,k,d such that for all t≥T and every real unit e perpendicular to d,

    |∂_e²E(t d)-[∂_dE(t d)]/(2t)+2πc_0/t²|≤C/t³.         (1)

The derivatives move only the SECOND obstacle by the indicated real translation, keeping D_1 and the original plane fixed. At any such t with ∂_dE(t d)=0,

    ∂_e²E(t d)≤-πc_0/t²<0                                (2)

for every transverse unit e. The threshold can be chosen so that the two complete obstacles have disjoint closures with positive distance, are distinct, and their exact complete residual R=f_(D_1)-f_(D_2+t d) is nonzero. No inverse uniqueness hypothesis is used for this nonzero-residual assertion.

For this actual pair define U_j=p+s_j in its OWN complete exterior, q_j=∂ν_jU_j, and let Z_j be the unique complete sound-soft total field with incidence

    I_R(x)=∫S²exp(-ikθ·x)conjugate(R(θ))dθ,

zero on ALL own walls and Z_j-I_R outgoing; write ζ_j=∂ν_j Z_j. If the true whole-wall stationarity conditions Re(q_jζ_j)=0 hold on both entire walls, then every real paired whole-wall direction

    h_1=0,       h_2(x)=e·ν_2(x),  e⊥d, |e|=1,

has negative FULL current-normal-graph objective Hessian with bound (2). Both sufficiently small nonzero signs along each such finite smooth graph direction strictly decrease the actual objective while preserving original admissibility and geometric separation. Hence no pair in this explicit large-longitudinal-separation class can be simultaneously whole-wall stationary and semistable in every real paired shape direction. Even without whole-wall stationarity, E has no translation-local minimum at t d for t≥T.

The seed class (F) is nonempty and includes NONCONGRUENT seeds: for every fixed nonempty admissible D, all sufficiently small positive constant outward normal graphs D_ε over its entire wall satisfy Re[f_D(d)conjugate(f_(D_ε)(d))]>0 and have different volume from D. Thus they are not congruent by any Euclidean motion. Both final obstacles (D,D_ε+t d) remain far separated; this is not a near-diagonal family of comparison pairs.

## Dependencies and limits

PROOF_V2.md contains the complete proof. It uses only the exact C090 own-exterior forward/shape foundation at its stated scope, with direct proofs of translation, optical normalization, complex latitude endpoint identities, all remainders, nonzero residual, pointwise forward continuity and graph/path transfer. No unavailable external theorem is imported. V1 is the special case D_1=D_2, for which (F) follows from the optical theorem.

The condition (F) is a real restriction for arbitrary seeds. The theorem supplies no uniform threshold over all shapes, no guarantee at nonlongitudinal separations, no full-wall stationary example, no P theorem, no original counterpair or uniqueness proof, and no reduction of general geometry to this class. It is a scoped physical S exclusion. The entire residual, all shape-Hessian terms, incoming adjoint component, own-wall components and q zeros are retained.

First open arrow: derive physically signed instability or a P exclusion for arbitrary actual non-diagonal geometry outside this acute-forward-overlap large-longitudinal-separation class while keeping the original unit plane and complete residual-generated fields.
