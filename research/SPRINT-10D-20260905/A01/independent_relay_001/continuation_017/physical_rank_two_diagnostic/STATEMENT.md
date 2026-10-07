# The minimum two-dimensional physical resonance: what time reversal actually implies

Status: AUTHOR mathematical diagnostic, NOT_FRESH_VERIFIED. Original fixed-plane obstacle problem: UNRESOLVED. No obstacle counterpair or general exclusion is claimed. This author is independent of the supplied C017 drafts but is not pristine blind: earlier research exposure and the root's proposed direction preceded this work. Configuration requested Astra/ultra; backend identity is UNVERIFIED.

Fix the original k>0 and d in S². Obstacles are bounded open C∞ sets with connected individual exteriors; neither obstacles nor their boundaries need be connected. Incidence remains the coefficient-one exp(ik d·x), and far fields are full complex functions, normalized as e^(ikr)F(ω)/r. Set a=k/(2π).

Suppose two distinct such obstacles have the same far field f for this incidence. Let E be the unbounded common exterior, and choose any nonempty connected component C of G_j\closure(E). Impose, ONLY FOR THIS TEST, that the real weak H¹₀(C) eigenspace at k² has dimension exactly two. C need not be Lipschitz.

For angular distributions g, write F_j g for the corresponding physical far field, Rg(ω)=conjugate(g(-ω)), and K=ker(F_1-F_2) on D′(S²). The following conditional conclusions have complete proofs here:

1. Restriction g↦U_{j,g}|C injects K into the complexified eigenspace. Consequently
   K=span_C{δ_d,h},  h=δ_{-d}+h_s,  h_s=-ia Rf.
   The smooth term h_s is nonzero. This is an equality for the entire distributional common-incidence kernel, not just for the initially generated orbit.
2. K has no nonzero smooth or L² element. In particular h_s∉K and δ_{-d}∉K. If the same pair also had equal far fields for the antipodal incidence, every nonempty mismatch component would instead have real multiplicity at least three. No antipodal measurement is available in the original problem.
3. Physical time reversal is the antilinear involution τg=R(I+iaF_1)g on K. Its fixed real basis consists of incidences producing Re U_j and Im U_j. Their paired atomic parts can combine to the single atom δ_d; invariance of K does not make δ_d individually fixed.
4. With physical surface densities q_j=∂ν_j U_j, the extra source equations
   S_j conjugate(q_j)=exp(-ik d·x)-ia H(Rf) inside D_j
   follow exactly from S_j q_j=exp(ik d·x) inside D_j. They are not an independent third reproduction constraint. All common incidences and source-density pairs, under the dimension-two hypothesis, are linear combinations of the original and these conjugate pairs.

A single exact operator countermodel then tests the proposed inference from angular scattering axioms. For any k,d there exist distinct unitary S_1,S_2 on L²(S²), with I plus jointly real-analytic smoothing kernels, physical reciprocity R S_j R=S_j*, and F_j=(S_j-I)/(ia), such that:

- each F_j is injective even on D′, so every individual plane has nonzero output;
- F_1δ_d=F_2δ_d≠0;
- ker_D′(F_1-F_2)=span_C{δ_d,R S_1δ_d}, exactly two-dimensional, and has no nonzero L² element;
- the usual normality/optical operator identity holds.

This is an angular operator countermodel, NOT an obstacle realization or a Helmholtz source-sheet construction. It proves that these specified angular axioms and dimension two alone do not produce the desired contradiction. Actual simultaneous interior reproduction on two admissible supports remains a further, unproved geometric/PDE condition. Nothing here excludes such a physical rank-two counterpair, proves it exists, or reduces the unrestricted problem to multiplicity two.

The first attempted mathematical inference that fails is the separation of h=δ_{-d}+h_s into two independently common incidences. Under the very rank-two hypothesis being tested, BOTH summands lie outside K. The initial filename search also failed to locate the already-public phase-1 file; its successful subsequent full reading is separately recorded in provenance.
