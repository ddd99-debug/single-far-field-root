# R008: conditional completion of finite-coordinate sheet control

Written after the user-authorized same-clock resumption. This is an outer-coordinator mathematical note for the original native main to check. It is not a replacement main, an independent review, a new unconditional result, or retrospective acceptance of the withdrawn A001 argument.

## Exact conditional claim

Keep the same actual source, irreducible component, connected normalization S, and canonical holomorphic logarithm R. Suppose the following inputs have actually been proved for this S:

1. The full reference fields have bounded one-sided continuous traces on each finite source corner chart. Both phases and all regular source terms are retained.
2. There is no sequence on this S with bounded finite mixed coordinate limit and unbounded |R| (the exact finite-mixed conclusion of R005 M006).
3. There is no such sequence with finite corner limit at which H_z H_w is nonzero (the new A003/A004 regular-corner candidate, still requiring author completion and independent checking).
4. The entire common critical set Z = {H = H# = 0, H_z H_w = 0} is locally discrete, with the repeated-factor cases covered by the old full proof; normalization is proper over compact subsets of the interior analytic component.

Then for every finite M the function R is bounded on the subset of S where |z| + |w| <= M. The bound may depend on the actual source, S, M, and all reference choices. No coordinate projection is assumed proper or globally finite-sheeted.

## Proof of the conditional completion

Assume a sequence s_j on the stated subset has |R(s_j)| tending to infinity. After a subsequence its coordinate images tend to a finite P in the closure of G x G*. The compact physical obstacles keep both z-a0 and w-conjugate(a0) away from zero.

If P lies in the interior product, properness of the normalization over a compact interior neighbourhood gives a convergent subsequence in S. Continuity of R then contradicts its unbounded values. This use of properness is local to the analytic component's normalization, not a statement about either coordinate projection.

If exactly one coordinate of P lies on its original source wall, input 2 gives the contradiction. If P is a corner and H_z(P) H_w(P) is nonzero, use input 3.

Consider the remaining corner. On a sufficiently small full ambient ball B around P, the nonvanishing product (z-a0)(w-conjugate(a0)) has a holomorphic logarithm L0. On the part of S above B,

    R - L0 = 2 pi i n,
    U0 = V - H L0/(4 pi) = i n H/2,
    U0# = V# - H# L0/(4 pi) = i n H#/2.

Here n is constant along each connected path in that part; it is not a newly selectable integer. Boundedness of both full one-sided reference fields shows H(P)=H#(P)=0. Thus the remaining P belongs to Z.

By local discreteness, choose a smaller ball centred at P whose closure contains no other point of Z, whose boundary contains no point of Z, and whose closure does not contain the coordinate image of a fixed interior point s_* of S. Also keep L0 defined on a neighbourhood of this closed ball. For every sufficiently large j, connectedness of S supplies a continuous path from s_j to s_*. Stop it at its first exit from this ball and call the exit point t_j. The path before exit lies in S and over the ball, so its actual integer remains n_j. Since L0 is bounded on the ball and |R(s_j)| tends to infinity, |n_j| tends to infinity and hence |R(t_j)| tends to infinity.

The coordinate images of t_j have a subsequence converging to Q on the sphere and in the closure of the actual fluid product. The same full-reference identities imply H(Q)=H#(Q)=0. There are only three possibilities:

- Interior Q: local normalization properness gives bounded R, a contradiction.
- Finite mixed Q: input 2 gives a contradiction.
- Corner Q: the sphere avoids Z, so H_z(Q) H_w(Q) is nonzero, and input 3 gives a contradiction.

This exhausts the first-exit limit. Therefore no bounded-coordinate sequence with unbounded R exists. Notice that no continuation through a source face, no invented end point, and no finite global root labelling were used. All comparison points and path segments remain on the original S.

## Consequence and strict limit

Under all four inputs, any sequence on the original S, or its actual one-sided arrival traces, for which the logarithmic sheet height diverges must have an unbounded coordinate subsequence. For arrival traces, approximate each trace by actual points on S closely enough to preserve both its finite coordinate bound and a prescribed lower bound on |R|; this requires the exact one-sided continuity on the actual arrived branch. It does not replace the original arrival law.

Accordingly this lemma can relocate the support of the existing weighted-height defect away from finite coordinates, provided that the original compactification and limiting-measure argument is separately checked. It does not prove that the defect vanishes. Ordinary original-mu mass zero at coordinate infinity does not imply absence of a weighted defect concentrating there. The full-mu moment relations cannot be restricted to an analytic source subarc by deleting the complementary contribution.

No conclusion here excludes positive original-mu mixed arrival, proves M, or completes general N2, X2, or CB2D. In particular input 3 is still a substantive new author candidate. If its global first-exit interval or analytic-source comparison has a gap, this entire conditional completion remains conditional. The earlier A001 overreach remains withdrawn.

## Bearing sources to be checked by the native main

- R005/results/lanes/A/MIXED_FINITE_FIBERS_003.md: local discreteness of the entire critical set, including repeated factors.
- R005/results/lanes/B/M006_MIXED_HIGH_SHEET_COMPACTNESS.md: exact finite-mixed high-sheet exclusion and its same-S first-exit argument.
- R002/results/math/M_GLOBAL_LOG_LIFT_004.md: same connected normalization and exact two-phase logarithmic lift.
- R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md: one-sided regularity used here, without importing its physical-diagonal barrier at an off-diagonal point.
- R008 A003/A004 regular-corner candidate: to be frozen and independently checked before it can support an unconditional conclusion.

This note contains no independent acceptance of any of these sources. It isolates the finite-critical reduction so that its dependence on the new regular-corner candidate is explicit.
