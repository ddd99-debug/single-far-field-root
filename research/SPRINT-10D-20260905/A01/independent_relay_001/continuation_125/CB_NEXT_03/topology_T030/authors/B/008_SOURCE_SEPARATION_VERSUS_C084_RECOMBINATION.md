# B008 — construction consequence of M004, with the complete C084 proof checked

AUTHOR_RESEARCH. This is the requested independent author test of M004's usefulness and of source partitioning. It is not a nonauthor review or an acceptance. No new geometry, arbitrary-source example, or constructed same-data pair is asserted.

## Full sources actually read

- M004: results/c018_topology/T030/lead/004_WHOLE_SOURCE_SEPARATION_TEST.md.
- C084 R3 STATEMENT_v2: inputs/c107/corpus_text/2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3.txt, FULL.
- C084 R3 PROOF_v2: inputs/c107/corpus_text/4173df8de8edbb183eadc957faa8c5c30aef32c3.txt, FULL, including ALL seven lemmas and the nonempty-hybrid argument.
- A004 and the complete C033 finite-order/contact proof were already FULL read.

These source texts and their actual read requests are recorded under records/018_*. Historical verdicts and route commands are not premises.

## 1. Does C084 rely on disconnected actual support?

Its localization primitive is a separated connected component K_alpha of the FILLED comparison union K=R3\E. It does NOT start by decomposing support(V). The enclosures B_alpha have whole boundary in E, and their cutoffs eta_alpha change only where V=0 on E. Consequently the complete proof obtains

    w_alpha=eta_alpha(W2-W1),
    Lw_alpha=q2 delta_(Gamma2 intersect K_alpha)
                -q1 delta_(Gamma1 intersect K_alpha),
    support(w_alpha) subset K_alpha.               (B8.1)

It never cuts a hidden common-fluid component, partial material wall or partial Cauchy pair inside a K_alpha. All unchanged physical background is kept. Its Lemmas4 and6 use open overlaps in E, with BOTH values and all derivatives equal, not mere nodal contact.

If two or more K_alpha are active, then the resulting nonzero w_alpha DO have spatially separated supports, since the distinct compact K_alpha have positive distance. That disconnection is a CONSEQUENCE of its already-proved geometric localization, not an extra hypothesis used to invent independent devices inside one K_alpha.

For an inactive alpha, w_alpha=0 as well: choosing index2 only on that alpha changes no material, so exterior direct uniqueness makes the recombined W_sigma equal W1; the complete identity W_sigma=W1+w_alpha then gives zero. Thus the actual support splits precisely over nonzero active K components, though C084 does not claim its support is connected WITHIN one component.

## 2. In the current connected-material class, the old localization is already exhausted

Each connected original material closure lies wholly in one K_alpha. If the two original closures occupied different K components, choose the EMPTY local configuration from the opposite obstacle on each component. Every K component contains an original material closure, so this selection would produce an empty hybrid. C084 Lemma4 proves that impossible for a nonempty original pair with the original coefficient-one p: it would make the complete common scattered field zero, hence U_j=p on the original whole wall, where |p|=1.

Therefore connected original materials already lie together in one connected K. The C084 automatic choices in this class are just the two endpoints D1 and D2. There is no unused multiple-active-block recombination for M004 to remove, and no CB-preserving internal split authorized by the old proof.

This corollary uses MATERIAL connectedness and exact p. It does not need ENTIRE BOUNDARY connectedness. It is the OLD conclusion in M002, independently reconstructed here from the full C084 proof rather than from M002's verdict.

## 3. What M004 adds, and what it does not

Connected K is not the same assertion as connected S=support(V): K also contains common material and potentially silent hidden regions. M004, assuming A004's whole-wall inclusion, rules out a separation of the actual S EVEN INSIDE one K. This is a stricter qualitative description of a hypothetical CB defect than C084's filled-component conclusion alone.

However, it does not provide a new C084 localization obstruction, because C084 never attempted such an internal cut. It also gives no positive neck width, no connected interior, no lower bound for V or q, and no source-specific obstruction to the whole-pocket matching system. A construction with a nonzero response on arbitrarily thin or weak connecting regions satisfies connected support. No estimate here rules it out.

The precise excluded construction claim is: 'the exact actual compact difference is the sum of two nonzero parts with disjoint compact supports at positive distance, while all CB hypotheses and complete original-p matching hold.' An approximate localization claim, or a support joined only through contact/seam sets, is different and is NOT excluded by M004.

## 4. Whole sources, not isolated device sources

The key M004 separation logic is valid only because each ENTIRE connected Gamma_j lies in one side of a clopen separation of S. If the two whole walls fall on opposite sides, one compact piece would satisfy

    L V_A=q1 delta_Gamma1.

Its outgoing realization is the global mathematical single-layer potential s_tilde1=-S1q1. On G1 this is the ACTUAL scattered field s1. Inside D1 it equals -p, because W1=p-S1q1=0 there. It is not a physical continuation of s1 through solid.

The difference V_A-s_tilde1 is an entire homogeneous outgoing solution, hence zero by the full regular/outgoing spherical expansion. Compactness then makes the actual s1 vanish in an exterior open set; continuation in connected G1 makes it zero everywhere there, contradicting the whole original wall and |p|=1. This uses every original source component and the fixed incident amplitude.

For a multipart original obstacle, a density restricted to ONE material component is generally NOT that component's free-p response. It includes scattering from all other retained components. C084's localized right-hand side in B8.1 also contains BOTH original local source configurations. Applying the preceding single-whole-source contradiction to one such fragment would delete the rest of the actual source system. The complete old proof explicitly avoids that deletion.

## 5. Handles and knotted material do not create a source partition

A connected Gamma_j of any genus has connected image in S. A clopen separation of compact S still puts the whole surface on one side. No disk spanning a handle and no simply connectedness is used. C084 permits artificial B_alpha with handles and with disconnected boundary; what matters is their WHOLE boundary lying in E and the first-exit argument in the true original G_j.

A proposed cut across a handle or a narrow material connector is not an old C084 operation. If it cuts an original wall, it partitions an actual normal source, generally introduces a new physical boundary, and needs both value and normal matching plus new forward fields. If its transition lies only in a source-free region but V is not zero there, the product formula is

    L(chi V)=chi LV + 2 grad chi.grad V + (Delta chi)V.

Absence of LV in the transition region does NOT remove those last two terms. M004/C084 remove them because the transition lies in an OPEN ZERO region of V. There is no permission to turn the remaining terms into new loads.

## 6. Common same-side and opposite-side patches

These cases explain why M004 correctly uses support(V), not an unproved identification with support(LV).

SAME material side on a common open patch P: V is zero in the common material and is U1-U2 in the common fluid half-neighborhood. The source there is (q1-q2) delta_P. If q1-q2 vanished identically on P, the value and normal data of U1-U2 would both be zero. Local Cauchy uniqueness gives a silent ambient neighborhood for V. A004's reconstructed common-patch propagation in that ACTUAL equality component then forces D1=D2 in the CB class. Thus for a distinct actual CB pair the same-side common patch cannot be a silent open source patch. No equality on a different hidden component is inferred.

OPPOSITE material sides on a common open patch P: locally the two solids occupy opposite half-neighborhoods. There is no common fluid there. On the G1 side, V=U1; on the G2 side, V=-U2. Both are actual nontrivial fields on their respective own exteriors, so V has support on BOTH sides arbitrarily close to P. Its value trace is zero. With a fixed normal directed into G1, its normal jump is q1-q2. If those actual densities happened to agree on this patch, the source difference would vanish there and V could be homogeneous across it while remaining nonzero. This is a conditional local compatibility statement, not an existence claim for such a matched pair.

Thus source cancellation can leave a support bridge. Partitioning support(LV), or drawing a separator through such a source-free bridge, is not the supported cutoff argument. Opposite-side patches are forbidden when exposed to E by the old C033 contact theorem, but a buried opposite-side patch is not exposed and that theorem cannot be transplanted there.

For a transverse or higher-order contact set, connected CLOSED support can join even where the value and possibly several jets vanish. Neither a zero value nor a lower-dimensional join supplies an open ambient gap. These joins are allowed by both M004 and C084.

## 7. Usefulness assessment and first open arrow

No contradiction with the complete C084 proof is found in this independent author reconstruction. C084 already removes multiple filled clusters in the connected-material class. M004 additionally prohibits a spatial separation of the actual defect within its one filled cluster, contingent on the whole-wall inclusion proof. It does not yield a new physical completion, a useful source sign, a quantitative connector cost, or an exclusion of full-size complete aperture matching.

B006–B007 show why: any actually completed no-shared-wall matching system already has all-wall non-silence, and its full hidden energy pairings satisfy the standard identities without an added sign. The entire source still must be solved; connected support does not perform that solve.

First open arrow is unchanged: a nonautomatic constraint on, or a realization of, the two full original-p resonant completions. Whole-source separation narrows a literal independent-device description but supplies no evidenced construction step or new all-CB range. Corpus/world novelty and independent acceptance remain unclaimed.

Reproduce C084 Lemmas2–4 and7, including the nonempty-hybrid argument; then use the clopen support separation and the complete mathematical layer extension with its correct inside value -p. Check the common-patch source jump separately from support. No field is evaluated physically through solid, no source or wall is omitted, and no arbitrary-source counterexample to the actual statement is used.
