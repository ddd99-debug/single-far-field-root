# C086 independent physics review: exact rank, one-active symmetry and cyclic sectors

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE nonauthor review. Required model/reasoning gpt-6-astra/ultra; effective backend identity UNVERIFIED. I authored none of R4's rank, symmetry or character proofs. The full frozen file was read and reconstructed independently. No old accepted verdict, author agreement or another review substitutes for the proof checked here. No verifier was called.

## Exact binding and crucial scope

Reviewed tasks/R4/PROOF.md SHA-256 `c2c8863263aba0b68cc7a62c63efafd1551dc9900ff007867f1a15aa50c24c0d`. This file contains its complete statement, hypotheses, proof and limitations.

The single-obstacle RANK theorem is general for a nonempty admissible D. The pair COUNT and symmetry/SECTOR conclusions in THIS VERSION use Section1's pair that is ALREADY one-active, with the full retained background and genuine defects. The symmetry must act on those SAME complete obstacles. This review does NOT infer that performing the C084 reduction on an arbitrary symmetric pair preserves its symmetry. No such equivariance is proved. Consequently a statement for all symmetric original pairs cannot be obtained from this v1 merely by citing the reduction. A later direct whole-filled-union formulation will require its own exact proof and review.

The carrying file staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md has SHA-256 `7b29df9d480b0ab4736fe3cb0275c6b8a517ab0ea8d4c5a18a5d62150c1f027a`, equal to the complete previously read assembly. For this audit I reread its complete Module0a reduction proof, B4 F1-F4 physical regularity/Rellich foundations, and complete Module1 rough-defect lemma. Their mathematical statements and arguments, not their verdicts, carry the conclusions below.

## Physical and rough-domain dependencies

Every U_e is the actual solution for the unit plane in its own COMPLETE connected exterior. Finite linear combinations and conjugates solve the same homogeneous Helmholtz equation there; only the scattered combinations are outgoing or incoming. Smoothness up to an original physical wall, zero extension across that OWN wall and continuation in a connected actual exterior have the required hypotheses.

The one-active geometry gives E=R³ minus (K union closure C). Each boundary point of Omega_j either is an own physical wall point or lies on the outer filled boundary in the other wall and is approached from E. The latter field is zero by equality on E and the other actual zero trace. This covers the whole rough boundary without equating fields in hidden fluid. The own-wall Lipschitz extension yields |U|<=L dist(.,boundary Omega_j). Distance cutoffs and interior mollification establish H0¹ directly; no smooth artificial boundary or trace theorem on that boundary is assumed. Zero extension to a containing cube and compact embedding prove finite dimension of the complete eigenspace. The real coefficients imply closure under conjugation, with complex dimension m equal to the dimension of its real-valued real form.

The same reasoning applies separately to any new direction for which ACTUAL equality has been established, because K and the physical walls have not changed. An auxiliary eigenfunction is not counted as an actual incident response. No source-bearing compact difference is treated as homogeneous.

## Exact relation kernel and its converse

For a putative complex linear relation sum a_e U_e+sum b_e conjugate(U_e)=0 on a nonempty open O, analytic continuation is legitimate throughout G_D. At infinity the incident part is a finite sum of distinct plane frequencies with O(1/r) remainder. Spatial means of its squared modulus isolate the squared coefficients: off-diagonal oscillatory means vanish, and the decaying mean tends to zero. Thus the only possible nonzero coefficients occur on I=S intersect(-S), with b_e=-a_-e.

The remaining outgoing part and incoming part must vanish separately. Their leading radial phases exp(ikr) and exp(-ikr) are separated by the two explicit sequences of radii, and Rellich then kills each part in the connected exterior. This step imposes no radiation condition on a total field. Their zero scattered part forces the entire polynomial P_a to vanish on EVERY wall, hence a belongs to N_D(I).

I checked the converse, including its conjugations. If P_a has zero whole-wall trace then its actual scattered solution is zero by linearity and direct uniqueness. The entire polynomial conjugate(P_a) has coefficients conjugate(a_-e) on the same antipodally invariant I and also has zero whole-wall trace. Conjugating its zero scattered field gives sum a_-e conjugate(s_e)=0. Therefore b_e=-a_-e reconstructs the required total-field relation. The coefficient map is complex-linear and injective in a, so its relation space has dimension exactly r_D(I), proving 2N-r rather than just an inequality. There is no hidden real/complex factor of two.

The nullity correction is not silently set to zero for arbitrary direction sets. If I is empty it vanishes by definition. If I lies in an affine direction plane, the next argument kills it. The R2 example cited in Section8.1 is explicitly a noncarrying diagnostic; this report does not inherit an audit of that separate artifact. RANK and every subsequent inference were checked without using that example.

## Whole-wall affine-direction argument

For t·e=beta over the finite direction support, the entire incident polynomial satisfies P(x+s t)=exp(ik beta s)P(x). If it is nonzero, analyticity and finite-plane independence give a point inside the nonempty open D with P nonzero. The first positive exit along this real line occurs at a boundary point because D is bounded. Its value remains nonzero by the exact translation law, contradicting the complete zero-wall trace. The argument applies to disconnected D, requires no convexity, and does not evaluate an actual exterior total field in its solid: it uses an entire polynomial that is defined there.

It follows that the physical scattered columns for such a support are independent, and r_D(I)=0 whenever I is contained in an affine plane. In particular S contained in such a plane is sufficient. This is stronger than merely noticing that a single plane never vanishes on a real wall, and every physical component of C is included in the zero-wall test.

## Static count on the unchanged pair

For actual equality of all columns indexed by S, the nullspace of their far-field linear combination equals N_(Dj)(I), by Rellich and the whole boundary condition. Thus the two nullspaces coincide. Applying the exact single-obstacle rank to any nonempty open part of Omega_j, then using the full rough-domain inclusion, gives m_j>=2N-r. Continuation takes place in G_j, not through a solid or through an arbitrarily connected defect.

For S={d}, this returns only two independent directions U_d and conjugate(U_d). For S={d,-d}, the antipodal support is affine-planar, so simultaneous actual matching implies m_j>=4. Accordingly a matched original pair with m<=3 must fail matching for the opposite incident direction. This is a conditional distinguishability statement, not access to a second measurement in the original inverse problem.

## Exact physical covariance and symmetry return

For g(x)=Qx+b, I substituted the incident field into

    U_(gD)(x;Qd)=exp(ik(Qd)·b) U_D(g^-1x;d).

The incident multiplier cancels exp[-ik(Qd)·b] exactly, leaving coefficient ONE. The entire transformed wall is zero and the scattered field remains outgoing. Expanding |x-b| gives the far-field multiplier exp[ik(Qd-theta)·b] and observation argument Q^T theta. Orthogonal orientation-reversing maps cause no sign change to the Laplacian or radiation condition.

If g preserves or exchanges the complete pair, the same nonzero phase multiplies both full far fields, so the ORIGINAL equality at d implies actual equality at Qd without an added data assumption. If only the active material were symmetric while C were not, this reasoning would fail; the theorem correctly requires complete-pair symmetry.

A finite isometry group fixes an averaged orbit point. It permutes all filled components and preserves the property of being differing. For the ALREADY one-active pair, this makes its unique active K invariant. A pair-exchanging element may exchange defects, so it supplies the orbit count but not an action on either fixed eigenspace. The reflection/inversion example yields four modes only when Qd differs from d; a fixed-direction reflection yields no additional direction. The translated-ball hostile test has the correct opposite translation phases and correctly demonstrates that a label-exchanging geometry does not itself imply matching data.

## Cyclic sectors with individually invariant complete obstacles

For a common order-N rotation through o with d off the axis, the orbit has N distinct directions in an affine direction plane. RANK therefore gives independence of all 2N physical total fields and their conjugates. Individual invariance of BOTH complete obstacles and invariance of the unique K make each true Omega_j invariant. Pullback by the rotation preserves H0¹ by its defining smooth compactly supported approximation and preserves the weak Laplacian, regardless of rough boundary.

The centered factor exp(-ik d_l·o) is necessary and correctly included. Inserting the affine rotation covariance gives W_l(y)=exp(-ik d·o)U_d(o+R^-l y). Thus T W_l=W_(l+1). The Fourier sum with coefficient omega^(-q l) has eigenvalue omega^q, while conjugate(V_-q) has the SAME eigenvalue. The Fourier transformation is invertible separately on the original and conjugate blocks, so these two vectors remain independent in EACH complete character sector. This proves dim_C E_(j,q)>=2, not merely a total dimension bound. No action on an individually noninvariant defect is asserted.

## Errors, provenance, first unsupported arrow and review boundary

No mathematical gap was found in RANK, COMMON, COUNT, ORBIT or SECTOR under the exact v1 hypotheses above. The finite-dimensional, Rellich and symmetry techniques are classical in character; no priority or global novelty conclusion is part of this audit. The complete physical relation-kernel identity is justified by the supplied argument, not by a general slogan about spectral multiplicity.

The first unsupported extension would be: 'apply C084 reduction to an arbitrary symmetric original pair and retain the same symmetry on the resulting one-active pair.' That implication is NOT carried by the reviewed reduction and is NOT authorized by this report. Within v1 the needed one-active pair and its symmetry are explicit hypotheses, so no repair is needed for that exact theorem. A version treating unrecombined full filled components would be new scope requiring independent examination.

The first OPEN original arrow is to obtain extra actual matching directions or a restrictive spectral-sector property for an arbitrary unchanged pair without an assumed complete-geometry symmetry. The original problem supplies neither. The result directly excludes the stated symmetric, spectrally deficient one-active configurations at unchanged geometry; it does not resolve the unrestricted original alternative or construct a counterpair. Neither the auxiliary incidence diagnostic nor the R1 sphere sign test supplies that missing implication.

Recommendation: v1 can proceed only with its exact one-active scope and complete carrying dependencies. No later broadened version inherits this report automatically. This nonauthor recommendation is not a verifier service return.

Terminal verdict: CHECKPOINT
