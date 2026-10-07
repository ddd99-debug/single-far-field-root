# C007 — actual norm bound after whole-wall non-silence; why positivity does not close the target

AUTHOR_RESEARCH. Bounded follow-through requested by M in the SAME C author context, requested gpt-6-astra/max; no descendants or reviewer role. FULL new input: authors/A/004_WHOLE_BOUNDARY_NON_SILENCE_AND_CONNECTED_DEFECT.md. All objects are the SAME hypothetical lawful distinct original-p same-data pair of T030. B001 is recorded by M as OLD-size excluded and is not used as a candidate or test root here.

## 1. Exact spaces, hypotheses and source

Let E,K,Q_j and their COMPLETE finite-dimensional Dirichlet eigenspaces E_j be exactly as in C002. Every hidden common-fluid component is retained in Q_1 intersect Q_2. Let J_j:E_j->L^2(R^3) be zero extension; J_j is an isometry in L^2 and maps into H^1(R^3). Define

    A=J_1^* J_2:E_2->E_1,
    rho=||A||_(L2->L2).

If either eigenspace is zero use rho=0. No eigenspace dimension is assumed and no external angular modes are truncated. The source remains the exact full original-plane normal

    q_j[p]=partial_nu_j p-Lambda_j(p|Gamma_j)
          =B_j^{-1}b_j[p]

from C003. For each nonempty Q_j component choose the legal smooth exposed foreign port from C002, and let r_j=q_l[p]|P_j, l=3-j, in the direct sum of its L^2 port spaces. G_j is the COMPLETE observation Gram matrix, with least and greatest eigenvalues mu_j>0 and L_j<infinity. The constants depend on the fixed complete geometry, frequency, and ports; none is uniformly bounded by assertion.

## 2. First paid nonautomatic line: the two zero-extension eigenspaces intersect only at zero

Claim:

    J_1 E_1 intersect J_2 E_2={0}.                       (7.1)

Suppose J_1 phi_1=J_2 phi_2. In every component Q_{1,alpha}, C002 provides an exposed foreign port on Gamma2 with E outside and a nonempty D2 intersect G1 collar inside. On that interior collar J_2 phi_2=0, since Q2 is disjoint from closure D2. Hence phi_1=0 on a nonempty open subset of each Q_{1,alpha}. It solves homogeneous Helmholtz in that entire connected component, including all internal opponent-wall crossings, so interior unique continuation gives phi_1=0 in each component. Thus phi_1=0 and then phi_2=0.

This proof uses only legal Q_j domains. It does not set V=0 in hidden fluid, continue any physical field through its own material, remove a resonant mode, or assume a smooth artificial boundary. It rules out a COMMON pocket eigenfield supported only in hidden fluid as a vector in BOTH homogeneous Q_j eigenspaces; a hidden-only source field from C088 need not belong to these spaces, because its derivative jump lies on an internal opponent wall of Q_j.

Finite-dimensionality now upgrades(7.1) to

    rho<1.                                             (7.2)

Indeed if rho=1, compactness of the finite-dimensional unit sphere gives phi_2 of unit norm with ||J_1^*J_2 phi_2||=1. Orthogonal projection onto J_1 E_1 then preserves the full norm of J_2 phi_2, forcing J_2 phi_2 in J_1 E_1, contrary to(7.1). This is strict positivity for a fixed pair of spaces, not a quantitative uniform spectral gap.

## 3. Actual source norm inequality

For arbitrary phi_j in E_j, Cauchy--Schwarz for A and 2ab<=a^2+b^2 give

    ||J_1 phi_1-J_2 phi_2||^2_L2(R3)
     >=(1-rho)(||phi_1||^2_L2(Q1)+||phi_2||^2_L2(Q2)).  (7.3)

This keeps the hidden overlap exactly: the cross term is the integral of phi_1 conjugate(phi_2) over ALL hidden common fluid, because Q1 intersect Q2 is precisely that fluid. It is not dropped or replaced by a diagonal approximation.

For the ACTUAL same-data pair, phi_j=U_j|Q_j and V=J_1 phi_1-J_2 phi_2 by C002. The observation relation r_j=O_j phi_j is exact, with the same actual normal on every selected port. Since ||O_j phi_j||^2<=L_j||phi_j||^2, (7.3) yields

    ||V||^2_L2(R3)
       >=(1-rho)[ ||q_2[p]||^2_L2(P1)/L_1
                  +||q_1[p]||^2_L2(P2)/L_2 ].          (7.4)

Omit an empty Q_j term. C002 also gives the full upper bound

    ||V||_H1(R3)
       <=sqrt((1+k^2)/mu_1)||q_2[p]||_L2(P1)
         +sqrt((1+k^2)/mu_2)||q_1[p]||_L2(P2).          (7.5)

No least-squares substitute is used: source-range membership must hold exactly before these coefficients are the actual fields. No real correction or shape inverse follows from these inequalities.

When the pair is distinct, at least one Q_j is nonempty. Every nonempty selected port has an actual normal that cannot be identically zero there, by A004 Lemma3 (also reconstructed in C003/C006). Thus its L^2 norm is strictly positive. The right side of(7.4) is positive. This is a paid source-correlated lower bound for a hypothetical ACTUAL compact defect, with all coefficients fixed by p and both full pocket kernels retained.

## 4. Why the positivity only organizes nonzero source data

The source-specific substitution in(7.4) supplies a nonzero right side, not a zero one. Full far-field equality makes V compactly supported; it does not make its L^2 norm zero. Therefore(7.4) is entirely compatible with the starting same-data hypothesis. A004 says all original walls lie in support(V), and under its extra intersection hypothesis the support is connected. That also requires nonzero V, so the norm bound reinforces the permitted behavior rather than contradicting it.

The Hilbert-space inequality(7.3) holds for every coefficient vector in the complete pocket spaces, before actual-source selection. A004 contributes that the ACTUAL vector has no silent wall neighborhood. It does not turn (7.3) into a coercive Helmholtz-energy identity or into an estimate by the zero far field. A lower bound on 1-rho, a lower bound on a local observation of each nonzero actual vector, or a new boundary-connectedness relation cannot be supplied merely by calling the support connected.

For precision, a neighborhood N of the ENTIRE union of original walls gives an injective observation of the finite-dimensional compact-pocket space: a field zero near all its possible source walls would solve homogeneous Helmholtz globally and be compactly supported, hence vanish. A finite-dimensional inverse bound for that combined observation is consequently standard. A single wall neighborhood can have a nontrivial kernel for trial vectors supported in other pockets. A004 places the actual vector outside each such silent kernel but gives no quantified distance to those kernels. This explains exactly what qualitative non-silence pays and what it does not.

In particular, the stronger bound ||V||<=C||V_infinity|| on this actual two-obstacle class is NOT obtained. Whether such an injective far-field bound holds in the needed sense is part of the original uniqueness problem. Free nonradiating sources can reject it on larger trial spaces, but do not refute it for the actual-p CB subclass. No free-source counterexample is misidentified here.

## 5. Independent classification of A004 against FULL exact priors

**C033.** The full local predecessor read by C is inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md, including the signed finite-boundary-order proof and LemmasA–E. A004 Lemma1 is the same tangent-second-zero-sheet mechanism. C033's clopen propagation is stated for E. A004 carefully supplies equality on an arbitrary common-fluid component J from an assumed silent neighborhood, and then repeats the SAME local positive-gap proof inside that J. No hidden equality is inferred from E. This is a valid scoped extension of the old proof template, not a newly established general hidden-continuation theorem.

**C088 R2.** FULL PROOF.md and HIDDEN_DEFECT.md were read via exact C107 staged blobs5be43f584a38bdfa6849d9447d4a3fdb64c8b926 and34a1404d3718e6f549957c3d6a0c516bc88afe4a. The former retains all original-wall sources and hidden fluid in the annihilator; the latter proves hidden-only dual sources vanish on an exposed open patch and cannot equal the complete actual q[p]. A004 uses the same ACTUAL source non-silence fact. Its additional whole-wall support conclusion also needs the C033 common-patch propagation and entire-boundary connectedness to deal with cancellation on coincident walls. It is not merely the unsupported assertion that no nonradiating sources exist.

**G002.** FULL eigendomain-chain source119e8db77a33b36e2a0c502eb77cd9e3459f26a7 uses the same filled own-fluid domains that C002 joins. Its actual nontriviality and H^1_0 argument are the old basis of the complete pocket analysis. It does not state A004's full source-wall support conclusion. The positivity in(7.3) is standard finite-dimensional angle separation applied to these complete spaces, with the legal port proof(7.1) making its hypothesis explicit.

**A004 conclusion itself.** The reduction from a silent ball to a common patch keeps source jumps, orientations, actual exterior nontriviality and equality in one legal J. Its connected-support corollary is then a standard support/unique-continuation argument once the connected union of walls is contained in support(V). No unsupported implication found in those exact scoped steps on this author reconstruction. This is an AUTHOR assessment, not independent acceptance; novelty outside the targeted FULL priors is UNKNOWN.

No C087 positivity theorem or finite-exception claim is imported. Its statement-only read does not license extending any relative energy sign to these geometries. This proof uses ordinary positive L^2 norms, not a scattering-relative form.

## 6. First paid and first unpaid lines

FIRST PAID global line: complete legal pocket spaces have no common nonzero zero extension, so rho<1 and the ACTUAL full-source inequality(7.4) holds. It retains every hidden overlap and every resonant direction.

ONE FIRST UNPAID line: derive a new actual-source/entire-boundary relation that makes this strictly positive compact-defect configuration impossible, or construct one satisfying all remaining original-p Cauchy/source relations. Neither A004 non-silence nor(7.4) supplies that relation. This bounded follow-through has reached that precise mechanism boundary; it does not prove CB/SC, furnish a new pair, or inherit a review verdict.

Reproduction: use the same K and Q_j, prove the exposed-port property before claiming(7.1), keep the entire eigenspaces, form the actual hidden-overlap operator, check the projection equality case, and substitute actual q[p] only after full source-range membership. No float calculation, finite harmonic test, shape perturbation, Green/Fourier elimination, external service, verifier or formalization was performed.
