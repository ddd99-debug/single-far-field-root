# C008 — independent AUTHOR reconstruction and attack of M004

This is an independent mathematical reconstruction within an AUTHOR context, not one of the required fresh NONAUTHOR reviews. No peer or verifier acceptance is a premise. FULL M004 input: lead/004_WHOLE_SOURCE_SEPARATION_TEST.md. FULL old mathematical comparison: C084 R3 STATEMENT_v2 and PROOF_v2 at blobs2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3 and4173df8de8edbb183eadc957faa8c5c30aef32c3. Exact C097 E_STATEMENT/E_PROOF were also read FULL, as were the C033/G002/C088 sources already recorded.

## 1. Exact conditional object being checked

For the ACTUAL hypothetical distinct original-p CB same-data pair let V=W1-W2, S=supp(V) compact, and suppose the independently reconstructed A004 inclusion

    Gamma1 union Gamma2 subset S.                       (8.1)

M004 concludes S is connected without requiring the two original boundaries to intersect. This is explicitly NOT the assertion supp(LV)=Gamma1 union Gamma2. Original q_j are the full actual p normals with material-to-fluid orientation.

## 2. Clopen separation and distributional cutoff: paid

If S is disconnected, the definition gives nonempty disjoint relatively open-and-closed S_A,S_B with S=S_A union S_B. Since S is compact, both pieces are compact and their distance is positive. This is a separation of the entire support, not isolation of an arbitrary connected component whose distance from other components could be zero.

Choose chi in C_c^infinity(R3), equal1 on an open neighborhood of S_A and0 on an open neighborhood of S_B. Its derivatives vanish near the ENTIRE S. On a neighborhood of supp(grad chi) or supp(Delta chi), V is zero as an H^1 function and as a distribution. Therefore the exact H^1/distribution product identity

    L(chi V)=chi L V+2 grad chi.grad V+(Delta chi)V

reduces to L(chi V)=chi L V. There is no new interface source. V_A=chi V and V_B=(1-chi)V are compactly supported H^1 fields with supports S_A and S_B respectively. For example any point of S_A has a neighborhood where chi=1 and V is not the zero distribution, so V_A is nonzero. Compactness of V, not compactness of 1-chi, ensures V_B is compact.

## 3. Allocation of COMPLETE actual sources: paid

Each entire Gamma_j is connected and lies in S by(8.1), so it must lie wholly in one support part. If both walls lie in the same part, the other field piece has L V_piece=0 on all R3. Elliptic regularity makes it smooth and analytic; its zero exterior open set forces it identically zero. This contradicts its nonzero support part.

Hence the walls lie in different parts. Relabel so Gamma1 subset S_A and Gamma2 subset S_B. They are then automatically disjoint. Multiplying the ORIGINAL whole-source identity by chi gives exactly

    L V_A=+q1 delta_Gamma1,
    L V_B=-q2 delta_Gamma2.                             (8.2)

No pointwise support assumption about q1 delta1-q2 delta2 has been inserted. Coincident-wall density cancellations cannot be relevant in this branch, because two surfaces in disjoint support parts cannot intersect. Arbitrary handles, hidden cells and critical contacts elsewhere are not removed.

## 4. Whole-space layer comparison and sign: paid, with a notation clarification

Define the GLOBAL analytical layer field

    sigma1=-S1 q1,

where L Phi=-delta. Then L sigma1=+q1 delta_Gamma1. On G1, sigma1 is the ACTUAL scattered field s1 by the exact source representation. Inside D1 it equals -p; that is an analytical layer value, NOT a physical value of s1 in the material. M004's global use of the symbol s1 should be read as this sigma1 extension. The proof is sound with this distinction explicit.

The difference H=V_A-sigma1 belongs to H^1_loc(R3), is globally homogeneous Helmholtz by(8.2), and is outgoing outside a containing sphere because V_A is zero there and sigma1 is outgoing. Global elliptic regularity makes H smooth everywhere.

For an explicit ALL-MODE uniqueness proof, fix a sphere about the origin containing the compact sources. The spherical-harmonic coefficient of the entire regular H in each l,m is a_lm j_l(kr). The exterior outgoing coefficient is b_lm h_l^(1)(kr). Both value and radial derivative agree across the sphere. Since j_l=(h_l^(1)+h_l^(2))/2 and the two Hankel solutions have nonzero Wronskian, this matching gives a_lm=b_lm=0 in EVERY l,m. Completeness yields H=0. There is no angular cutoff or interior Dirichlet nonresonance hypothesis.

Thus sigma1=V_A is compactly supported. Its restriction s1 vanishes on a far exterior open set and solves homogeneous Helmholtz on connected G1, so s1=0 in all G1. Taking the actual boundary trace of U1=p+s1 gives p|Gamma1=0. This contradicts |p|=1. The source signs in M004 are therefore correct, and the actual-source step excludes this separated-support branch.

## 5. Author finding and exact limit

No unsupported line was found in M004's CONDITIONAL separation proof after distinguishing global sigma1 from physical s1. Assumption(8.1) must remain an explicit dependency; it is not proved by the cutoff itself. Given that assumption and whole-boundary connectedness, the argument proves connected S for boundary-disjoint as well as intersecting cases.

It does NOT prove connected interior(S), existence of a positive-width connecting region, a physical CB regrouping, a quantitative norm gap, or a contradiction for every connected defect. A disconnected open interior can have a connected closure, so connected closed support cannot be substituted for any of those stronger conclusions. C007's actual norm bound remains compatible with this connected nonzero support.

## 6. Targeted exact-prior comparison

**C084 R3 Lemma7.** Its FULL proof already chooses a smooth cutoff constant near a filled K_alpha and uses equality on E to eliminate ALL commutator terms, retaining complete original boundary-component sources and both hidden Cauchy data. Its Lemma4 already rules out a compact/entire outgoing physical single-obstacle scattering response by the nonzero unit plane. M004 uses the same signed source and outgoing-uniqueness mechanism, but cuts a clopen part of ACTUAL support S rather than a filled component K_alpha. The new required input is whole-wall inclusion(8.1), which forces each connected original surface into one side. This is a scoped support refinement of old mechanisms, not a new inverse-scattering method or a new uniqueness range.

**C084 connected-material corollary.** The exact theorem permits recombination of complete material components. Its empty-hybrid argument gives M002's K-connected conclusion for an actual pair with connected materials. K-connected does not by itself identify S or its interior, because common material and silent hidden fluid may lie in K\S. M004 supplies connected S under(8.1), so it should not be described as a literal restatement of the K conclusion; nor does that distinction establish world/library novelty or terminal progress.

**G002.** The complete physical eigendomain argument keeps all filled own-fluid pockets and proves nonzero actual fields there. It provides C002/C007's full kernel representation, but does not by itself assert that arbitrary source-support pieces can be selected as new lawful materials. M004 does not attempt such a selection and requires no artificial wall regularity.

**C088 R2.** Its full source realization and hidden-defect proof distinguish free compact sources from ACTUAL normals; hidden-only q vanishes on an exposed open patch and fails physical return. M004's step(8.2) is stronger in one different, explicit way: a separated support piece would carry an ENTIRE actual single-obstacle source, so its outgoing layer would make that complete scatterer non-scattering. This does not delete common background, unlike the rejected component optical-theorem shortcut in C088. Whole original surfaces, rather than selected wall pieces, are essential.

**C033 and exact C097 E.** C033 supplies the full finite-order/tangent-sheet machinery. C097 E_STATEMENT explicitly requires a common outward collar in the unbounded common component; E_PROOF uses a common-height region and both signs, with all fields in their own fluids. A004 can reuse that mechanism for a J where equality has FIRST been established from a silent neighborhood. This is a proof adaptation with an explicit new equality premise, not an application of E's printed statement to an arbitrary hidden patch. No hidden equality is inferred from same far field alone. No large reflected-curvature alias or its verdict is imported.

## 7. First paid and unpaid lines after this attack

FIRST PAID source step: a genuine clopen separation of compact S, together with(8.1), isolates one complete actual source; its correctly signed outgoing layer cannot be compact for the coefficient-one plane.

ONE FIRST UNPAID arrow: turn the remaining connected full-source compact defect into a contradiction or realize it for different lawful CB materials. No positivity, connected-interior, neck-width or topology-preserving reduction follows merely from connected S. Independent acceptance remains NOT_SUBMITTED, and C is an author because this reconstruction contributes to the proof discussion.

Reproduction: first check the clopen positive-distance separation; choose chi constant near ALL S; work with sigma1=-S1q1 globally and s1 only in G1; keep both spherical Cauchy data and every l,m; then apply the actual unit-plane wall trace. No executable or numerical claim is made.
