# stage11a natural A07 continuation report

Report time: 2026-10-14T04:32:39Z. Execution backend: PHAROS.
Assignment: A07, complete the periodic last-primitive transfer and make
one actual C1/P=0 source comparison. This report and the new whole body
are written before the 04:38 UTC target. Fixed ALLSTOP is unchanged.
This is a natural bounded round return, not a Stage11 closure or an
authorization for another round.

## Status and deliverables

The proposed periodic transfer is complete at AUTHOR_UNVERIFIED scope.
The actual-source consumer was carried through to explicit signed
comparisons but does not exclude the remaining P=0 layer.
General N/X/CB/SC remain OPEN. No new fact_id is claimed.

Whole proof:
`stages/20261013T170103Z/authors/A/round07/WHOLE_PERIODIC_TRANSFER.md`

SHA256:
`bfa8ffd33af39ac437b480677329ed1ad7f2117ab23bd979355f00e6d3d78a91`

Concise complete result statement:
`stages/20261013T170103Z/authors/A/round07/STATEMENT.md`

SHA256:
`f7b05ab376f0db716b8611aab94280b8163f67a1eaa3fd53a06b01f1db626743`

New argument alone:
`stages/20261013T170103Z/authors/A/round07/NEW_TRANSFER_AND_SOURCE_CONSUMER.md`

The whole file reconstructs the full periodic setup, complete finite
rows, every old constant, the Green and pole arguments, the last
primitive, and the actual source consumer. It includes the entire T0
and the printed expanded coefficient appendix. It does not require the
reader to accept B's advice as a fact. Main owns review and publication.
All earlier round files were preserved.

Shared awareness finding: `afa96e483840aa29`, kind `proof_attempt`,
explicitly AUTHOR_UNVERIFIED. It includes the proof mechanism, actual
source formulas, exact unfinished comparison, and links to the body.

## Mathematical work completed

1. Read TASK and the full new B constant-part proof, its source-response
   proof, the exposed Main23 note, and the pertinent complete finite
   generators. Recalled shared findings with gm_search and searched the
   verified graph before the new source subgoal. Re-read the exact
   accepted statements ca96da6a801f83a9 and aa913544e84338bb. Neither was
   re-submitted; both remain used only at their accepted scopes.

2. Audited the normalization: B's D0+nV equals the entire h_n-normalized
   longitudinal operator; the multiplication maps, Q0--Q6, wall
   factorial polynomials, odd responses and all four final denominators
   agree. B's E3/h_n is A's normalized E3, with no extra h_n factor.
   Restored both periodic inverse basepoint corrections using the
   accepted constant-response law. Kept the real actual constants
   separate from the computational gauge.

3. Reconstructed the complete second-state expansion and equations
   A2K2=-g2-g3+4g4 and A2K1=-g1-g2+4g3-16g4. Proved periodicity of K1,K2
   from the rational state family and its zero lower periods. Checked
   the whole e3 identity using the printed finite coefficients, not a
   regenerated massive wall expansion. The full primitive includes
   Lambda K1+(I+8Lambda)K2 and every T0 term. Consequently
   rho3 e3=(w^3 Phi)' and integral rho3 e3=0. No local Laurent-inverse
   uniqueness, residue-in-s replacement, or kernel deletion is used.

4. Assembled the whole three-term period

       G(n)=C0+C9/((n+1)(n+7))+C1/((n+3)(n+5)).

   The actual independent real phases give distinct positive even
   origins n<m, with their actual old constants and last homogeneous
   constants retained. They require G(n)=G(m)=0. With
   lambda_j=(j+4)^2, D9=(lambda_n-9)(lambda_m-9), and
   D1=(lambda_n-1)(lambda_m-1), either all three coefficients vanish,
   or C1=-(D1/D9)C9, C0=8C9/D9 and
   1<-C1/C9<=49/33. Equality occurs only at n=2,m=4. The allowed ratio
   is the discrete all-even origin set. The all-zero branch remains
   explicit and open; this is not a degree-only exclusion.

5. Made one concrete C1/P=0 source attempt. At the parameter pole -3,
   the first residue section occurs at relative degree four. Its
   complete tag2 particular P=(Pc,Ps) is specified by a three-operator
   formula on the full regular V0,V1,V2. The full second-state pole is
   K=-2T2R2 with R2=Res_-3E2, and A2K=-2R2. The complete fifth-wall
   source in Res_-3E3 is -Ps S5+K D5, for S5=d1+d2,D5=d1-d2. All
   descendants remain in the explicitly specified remainder H3. Thus

       C1=-(2/3)integral rho3[H3-Ps S5+K D5]
         =(2/3)integral rho3[Ps S5+KB-H3-2IR2].

   Combining this with the accepted P=0 outer-pole equation gives,
   for every real constant c,

       (3/2)C1=integral rho2[(wPs-c Vstar)S5
                             +wKB-wH3-2wIR2-4cL5].

   The exact pole seed satisfies Ps=Ps0-(3/4)Vstar J. Therefore the
   new fifth-wall weight contains the actual nonconstant primitive
   wJ=IR, while the accepted scalar equation controls the Vstar
   weight. No actual identity has been proved to cancel the difference.

6. Kept and used the other P=0 scalar. The full g1 coefficient is
   S7+4(e f16-a f26)+g1low. Its zero period supplies the actual
   periodic primitive T7. The complete C9 comparison becomes

       C9=C9low-(3/2)integral rho3 Vstar D7
                    +12integral rho1 R T7+12integral rho3 J B6.

   This retains the signed seventh-wall difference D7 and the full
   primitive pairing. C0 retains all eighth/ninth sources, including
   integral rho3(f19-f29). These are algebraic coefficient extractions
   of the actual source, not assertions of free physical jet choices.

7. Retained the accepted original signed wall current and each entire
   complementary own wall. Their current remains -k^2Fgap minus the
   actual collar current and tends to -k^2Fgap<0. No hidden-fluid field
   identification or omitted remote current is used. The A06
   off-diagonal test is already dependent and was not repeated as new
   mathematical input.

## Checks and provenance

Two mathematical computation calls, both default-tier `pharos compute`:

* `computation/stage11a_round07_check_printed_primitive.py`:
  seven exact zero differences, including the entire printed
  e3-A3Phi, FI-A2SI and FC-SI Q-A3T; PASS. Result file:
  `computation/stage11a_round07_check_printed_primitive_result.json`,
  SHA256 `07fc41854b0899b1d4512c073b30ea90fd8ef143a87fc3c4f696e879ff952aa9`.
* `computation/stage11a_round07_source_weight_check.py`:
  six exact source-weight/pole-seed checks; PASS. Result file:
  `computation/stage11a_round07_source_weight_check_result.json`,
  SHA256 `6b0ef899e81f3df16de698e4142ff53fc8d82c6d0a76cf0b83ec691b668554c9`.

These are supplementary symbolic evidence. They are not verifier
verdicts and do not independently regenerate the massive expansion.
The previous A06 generation timeout remains disclosed as a previous
timeout; it was not rerun or relabeled as a pass. No computation is
left running. The actual CLI accepted both `pharos compute` calls;
`pharos --version` is unsupported, so no installation version number is
invented. This limitation is recorded in the output index.

Native submissions: ZERO. Helpers: ZERO. Git/Goal/model/account/deadline
changes: ZERO. New geometry, radius, roots, measurements, prescribed
physical sources or physical counterpairs: ZERO. An assembly-only
relative-path typo was corrected within new round07 files before the
whole body was produced; there was no mathematical audit failure.

## Route assessment and exact next debt

Worth continuing: **yes**, specifically as review of the whole transfer
followed by an actual weighted-source comparison. Repeating the high
coefficient expansion, a numerator-degree argument, formal source rank,
or the completed off-diagonal Green test is not the next step.

The first unpaid physical comparison is now explicit: exclude

    D9 C1+D1 C9=0, C0 D9-8C9=0

for the full actual source formulas above, including C0=C9=C1=0.
The fifth-wall mismatch (wPs-cVstar)S5 and the seventh-wall signed
difference/primitive pairing survive the two accepted P=0 scalar
relations. An additional relation from the actual field or complete
geometry is required. The original signed current has not yet been
linked to a sign or bound on these expressions. This round does not
claim that such a relation is impossible.

Recommended next action: main reviews the complete assembled proof
and finite identity before any promotion; if accepted, continue on the
explicit source mismatch or another genuinely independent actual-field
constraint. Do not use this unverified manuscript as a fact predecessor.
No new round or stage is started by this report.
