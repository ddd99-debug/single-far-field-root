# C140 real failure, limitation and repair records

These records preserve weak or incorrect steps rather than silently replacing
them. They are author diagnostics, not independent verifier reports.

1. **Unscaled radial propagation is too weak.** The state (r,r') has matrix
   entries of order lambda_n=O(n^2). Its immediate Gronwall bound exp(C_K n^2)
   does not combine with the proved C^n/n! coefficient estimate to give
   compact convergence. This is a limitation of that estimate, not evidence
   that the actual radial solution has such growth. Repair: use
   (r,P r'/sqrt(1+lambda_n)), whose matrix is O_K(n), §3.2.
   First unsupported line of the discarded version: summability of
   exp(C_K n^2)C^n/n!.

2. **Compact continuation alone does not give phase growth.** Arbitrary
   compact-dependent constants may grow too quickly with |eta| or |xi|.
   The coordinator's P1-only note correctly leaves this unpaid.
   Repair: high-degree leakage gives the global M^n exp(aM) angular bound;
   the convergent outgoing transform gives holomorphy at radial infinity;
   compact-circle propagation plus the maximum principle gives (3.5).
   Together these yield (4.4). First unsupported line of the weaker route:
   inferring a uniform linear phase bound from compact convergence alone.

3. **A basic complex boundary-integral estimate was insufficient.**
   The immediately available distance expansion requires |xi| larger than
   a constant times |eta|. In the complementary region it bounds
   |xi(eta-1)| only quadratically in |eta|. This does not close the tanh
   comparison. The representation itself has not been refuted.
   The selected full-mode route does not use this weak estimate.

4. **Separate endpoint monodromy does not vanish.**
   Formula (2.4) has nonzero residues. A claim of separate zero monodromy
   around +1 or -1 would be false for an independent radial solution.
   Repair: prove cancellation only for loops in C\[-1,1], which enclose
   both endpoints with the same winding. No summed-field singularity
   classification is inferred from the modes.

5. **Assigning zero to finite segment ends is invalid.**
   At xi=1 and eta=1 the comparator is
   pi q/[8L(R+2)], not zero. Repair: retain its explicit cost (5.3), and
   use the floor log max(1,sup|xi|) in the envelope. Neither the field nor
   the coordinate is given an artificial zero value.

6. **An elementary numerical rational bound in the first written draft
   was incorrect.** The draft said 2-cosh(1/2)>7/8. The inequality is false.
   It was used only to justify |tanh w|<=2|w| on |w|<=1/2. Repair before
   freezing: replace 7/8 by 4/5; together with
   sinh(1/2)/(1/2)<11/10 this proves the same desired estimate.
   The original rejected inequality is retained here. No verifier saw or
   accepted that pre-freeze line.

7. **C048 is not a one-wall tail theorem.**
   Its high modes vanish only after two entire confocal zero surfaces.
   Repair: all C140 tails are proved independently; C048(A) enters only
   after §5 proves a constant radial coordinate and an entire second
   angular-wall identity.

8. **Tool failures are separate.** Native memory initialization and theorem
   search each returned the actual refusal recorded in TOOL_AND_RUN_RECORD.
   Neither was retried or bypassed. One file patch had a malformed line;
   a corrected file patch saved successfully. None is a mathematical verdict.

No actual independent C140 review has been returned to this author at freeze.
There is no fabricated rejected review, repair request or accepted proof.
The Wronskian-denominator suggestion was read but is unused; its proposed
quantitative endpoint estimates are neither asserted nor refuted here.

