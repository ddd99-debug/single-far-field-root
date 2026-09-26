# Terminal follow-through: can covariance replace actual symmetry?

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. This is an exact tested limit of a proposed replacement for the symmetry hypothesis. It does not revise the frozen PROOF.md bytes or claim unrestricted uniqueness.

## Proposed extension and first failure

Starting with an arbitrary hypothetical original matched pair D_1,D_2 at the specified unit plane p_d, rigidly move or rotate the complete pair in many ways. The hoped-for extension is that the resulting matched fields supply many independent vectors in the ORIGINAL fixed defect eigenspace, even without a symmetry of the original obstacles.

That extension fails exactly at the pullback to the original defect. The physical covariance supplies only scalar multiples of the original actual field.

## Complete physical calculation

Let g(x)=Qx+b be any Euclidean isometry. Transform the COMPLETE obstacles, including the retained C and all common material. Transform the incident direction jointly to e=Qd. Let U_(gD_j,e) denote the actual unit-amplitude physical total field for the transformed obstacle and transformed incidence. The exact formula, proved in PROOF.md from the PDE, the whole-wall condition, the radiation condition and uniqueness, is

    U_(gD_j,e)(x)=exp(ik e dot b) U_(D_j,d)(g^-1 x).

Thus the actual transformed pair has matched far fields at e whenever the original pair matches at d. Its filled component and genuine individual defects are gK and gOmega_j.

The natural pullback into the ORIGINAL Omega_j is

    (g^*U_(gD_j,e))(x)=U_(gD_j,e)(gx)
                     =exp(ik e dot b) U_(D_j,d)(x).           (1)

All the transformed configurations, rotations, translations, phases and their finite linear combinations therefore pull back into the ONE complex line spanned by the original U_j. Adding conjugates gives exactly

    span_C{U_j|Omega_j, conjugate(U_j)|Omega_j}.               (2)

The span has dimension exactly two on every nonempty defect: an assumed relation continues through the true connected G_j, and the two distinct plane frequencies d and -d force both coefficients zero by the spatial-mean argument. Consequently this whole universal covariance family gives no bound beyond the inherited m_j>=2.

This is an exact calculation with full physical solutions, not an abstract angular countermodel or a finite-mode approximation. No data-preserving path is assumed; each transformed pair is an actual positive-distance isometric copy. Returning it to the original domain removes the apparent extra fields.

## Holding the laboratory direction fixed does not repair it

One might instead move the geometry while keeping the laboratory plane d fixed. The correct identity is now

    U_(gD_j,d)(gx)=exp(ik d dot b) U_(D_j,Q^T d)(x).          (3)

The right side contains the original obstacle response to Q^T d. Unless Q^T d=d, original matching at d does not supply equality of these fields or their far fields. Equation (3) therefore assumes the missing direction rather than deriving it.

This can be tested on any single actual nonempty obstacle. The false replacement of U_(D,Q^T d) by a scalar multiple of U_(D,d), for Q^T d distinct from d, contradicts the far-field asymptotics: it would make the distinct incident plane exponentials differ by O(1/r), and Lemma 1 of PROOF.md forces both nonzero unit coefficients to vanish. Thus the proposed field identification fails for every actual obstacle, not merely for a selected formal model.

For pure translations, Q=I, the lab incidence remains correct but (3) again gives only exp(ik d dot b)U_j. An apparent continuum of translated same-data pairs does not enlarge the fixed defect span.

## Exact physical diagnostic: original admissibility does not force a symmetry

Choose R>0, L>3R, and let D be the union of four closed-disjoint open balls whose centers and radii are

    (0,R), (L e1,R/2), (2L e2,R/3), (3L e3,R/4).

This is a bounded open admissible obstacle with real-analytic one-sided boundary and connected exterior. Every Euclidean symmetry of D preserves component radii. Since the four radii are different, it fixes each ball and hence each center. The four centers are affinely independent, so an affine isometry fixing all four is the identity. Thus this actual admissible obstacle has no nontrivial Euclidean symmetry.

The example is not claimed to be a matched pair. Its exact role is to refute the proposed automatic replacement “the allowed original geometry always supplies a useful finite symmetry orbit.” It also exhibits how retained components can destroy a symmetry of an active body. The original class places no contrary restriction on C.

## Why a genuine pair symmetry is different

If g permutes the two original COMPLETE obstacles, the transformed configuration is already the same unordered pair; no pullback to a different material configuration is needed to invoke its actual response at e=Qd. The covariance implication then proves matching at e on the original pair, giving the orbit used in PROOF.md. This is exactly the hypothesis absent in (1)-(3), not a notational distinction.

For a symmetry exchanging the obstacles, the direction orbit still gives the static rank bound on each genuine defect, but individual character projectors are not defined on one defect. For a symmetry fixing d, there is no new direction. For individually invariant cyclic geometry, the independent actual orbit supplies the two vectors in each sector proved in the frozen argument.

## Targeted historical credit and scope

After the independent C086 rank argument, I read the exact phase070 and phase071 statements and the phase071 P_CORE sections 1-4 for method provenance.

- phase070 proves sparse angular restriction/propagation for a specifically constrained locally rotational exposed contact class and then uses the original all-mode outgoing Cauchy forcing. Its hypotheses do not follow for arbitrary rough defects.
- phase071 already uses exact C3 character projectors of actual local fields. Specific whole-sheet symmetry and a circular-resonance relation kill the two nontrivial local characters; a checked finite-orbit access condition or a separate explicit common-aperture argument returns this to the original input.
- The present use of character decomposition is therefore not claimed as a new method. Its particular static assertion is that independent actual direction-orbit fields and their conjugates require dimension at least two in EVERY complete defect character sector. It assumes complete individual symmetry and no special contact collar or resonance identity.
- None of these scoped statements gives an automatic symmetry, a killed character, or extra measured incidence for an arbitrary original pair.

Exact narrow paths read:
results/c018_original/C018_NATIVE_LEAD_001/phase_070/SUBMITTED_STATEMENT.md
results/c018_original/C018_NATIVE_LEAD_001/phase_071/SUBMITTED_STATEMENT.md
results/c018_original/C018_NATIVE_LEAD_001/phase_071/P_CORE.md (sections 1-4)
A targeted text search also inspected relevant matches in phase070/P_CORE.md and phase071/DEPENDENCY_COVERAGE_TABLE.md. No earlier verdict was imported as a premise.

## First remaining original arrow and resulting decision

First open arrow: derive an additional independent actual response, or an independently justified restrictive property of the complete defect eigenspace, from the arbitrary original one-plane same-data hypothesis without a physical symmetry or another imposed geometry condition.

The tested universal coordinate-covariance replacement does not close it: its entire pulled-back span has exactly dimension two. The actual time-reversal construction independently returns only U and its conjugate and was already present in earlier work. A complete unrestricted proof or original counterpair is absent.

The justified decision is to retain the complete static rank/orbit/sector theorem as a scoped constraint and keep the arbitrary-pair original status UNRESOLVED. A next original attack must use a further relation of the actual two full Cauchy data sets; renaming coordinate copies as new directions cannot supply it.

