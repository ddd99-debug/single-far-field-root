# Actual high-origin clusters: a finite-jet route to testing short-arc observability

Main stage05 derivation,2026-10-12. **UNVERIFIED, with one explicitly unpaid finite-degree lemma FD.** This is not a new physical construction, an all-degree analytic bound, or an assumption of infinitely many ACTUAL origins. It refines the current X24 actual-hull question; no new assignment or submission.

## 1. Why this question is different from another S norm expansion

X24's complete initial draft proves that a nonzero actual analytic kernel element has a forced sideband outside the old S_b. One sideband does not defeat observability: uniformly bounded finite clusters can have short-arc lower bounds. To test the strategy, one should ask for arbitrarily LONG actual frequency clusters. Finite Taylor jets suffice for that question; convergence of each isolated formal canonical column is not required. The order of quantifiers below is crucial: first fix a finite cluster length J, then take an ACTUAL existing large origin q. No joint bound in J and q is asserted.

Work in the fixed exact NONROTATING model and fixed analytic domain of X24. Write c=r/3, beta=sqrt(b), and retain the real-x strict slope mu'(x)>=c+delta above n. Let K be the actual analytic full-wall kernel and M its common physical trace hull. Let A_n be the full existing resonant-degree set in accepted c3b, not assumed infinite. For each h in K, accepted c3b gives its unique coefficientwise FORMAL canonical decomposition, with seed coefficients d_(q,+),d_(q,-). This is legitimate as finite-jet algebra even when the individual infinite columns have no analytic realization.

Define B_K={q in A_n: at least one of these two coefficients is nonzero for SOME actual h in K}. The probe below is conditional on B_K being unbounded. This is NOT supplied by formal product parametrization or by existence of a single physical field.

## 2. Exact isolation of a finite head from every other actual origin

Fix a finite head length L and frequency window W. Suppose q in B_K is separated from every earlier allowed origin q' by D_q, with delta D_q>cL+W, and every later allowed origin is >q+L. For p in[q,q+L], accepted c3b places the entire contribution from any earlier origin q' in

    |ell| <= mu(q')+c(p-q')
          <= mu(q)-delta(q-q')+c(p-q)
          < mu(q)-W.                                      (2.1)

Thus NO older origin, regardless of its actual amplitude or correlation, contributes to a Fourier coefficient with ||ell|-mu(q)|<=W in that finite head. Later origins have not begun. For mu(q)>cL+W the two signs of this q also cannot cross into each other's windows. This is an exact zero support assertion, not a smallness estimate or omission of old state. All old coefficients remain in the full field; the designated projection separates them.

The separation hypotheses hold for all sufficiently large allowed q for each fixed L,W, whenever A_n is unbounded. C076's elementary arithmetic argument proves growing tail gaps in the corresponding m=mu(q): if 1/sqrt(b) is irrational, a bounded integer m-gap would force a fixed nonzero integer q-gap to converge to an irrational multiple; if rational, the quadratic equation factors into a fixed nonzero integer product and gives only finitely many pairs (the b=1 parity case has none). Since mu' is bounded above on[n,infinity), growing m-gaps give growing q-gaps. This step concerns possible origins only; it does not prove B_K unbounded.

X24 section4 places ALL actual transverse coefficient functions in M by meridian analyticity. MAIN01, if correct, places their |ell| projections in M. The same coefficient span is obtained for the original physical field, its theta-independent multiplier, and its theta-independent first-wall coordinate change. Therefore every nonzero projected finite coefficient isolated by(2.1) gives an ACTUAL block vector in M, even if its canonical infinite column diverges.

## 3. The one finite-degree input that needs checking (FD)

Let h_(q,sigma) be the FORMAL normalized first-wall axis column, with leading exp(i sigma mu(q)theta)xi^q, and write

    h_(q,sigma)/(exp(i sigma mu(q)theta)xi^q)
        = exp(q f_(q,sigma)(theta,xi)), f_1=f_2=0.

FD: for every FIXED excess degree s, every Fourier coefficient of [xi^s]f remains bounded as q ranges over existing origins and q->infinity. No rate in s is required.

Old stage04 MAIN11_COEFFICIENTWISE_LARGE_ORIGIN_LIMIT.md proposed FD by t=1/q compactification of the FULL two-branch log equations and both full walls. It explicitly left the delayed nonlinear triangular step to be checked. The later accepted d293 off-zero diagonal/first-surviving-row argument now appears to supply that missing bookkeeping, including s=3, but the composition MUST be checked, not asserted from the old author's expectation. General-a branches, both nonresonant rows and all finite-q terms must remain. This is a finite coefficient induction with denominators1+i t and the nonzero fixed-s cone symbol at t=0. It does not give a common complex t-neighborhood or any analytic radius in degree.

If FD cannot be proved at the actual first-wall axis coordinate, the cluster inference below is conditional and must stop there. One cannot replace it by an unproved resonant-log norm or by fixed-gap row growth.

## 4. The inward edge has a nonzero large-q cubic log coefficient

This calculation uses accepted9186 assertion(6), which retains the full finite-q k term. Take its first carrier mu=sigma m and the INWARD wall frequency Q=-sigma r, where m=mu(q). For g_Q=epsilon/2, the shifted coefficient of B divided by the carrier is

    (epsilon/2)*2q(q+4)/(kappa eta zeta(q+3))
      *[2mr-r^2+4b(q+2)-4(k/kappa)^2/(q+1)]
      /[6b(q+3)+2mr-r^2].                                (4.1)

Divide by q and send q->infinity along existing origins. Since m/q->beta,

    a_* = epsilon/(kappa eta zeta)*(r+2beta)/(r+3beta) !=0. (4.2)

The theta-independent first-wall axis change contributes only the carrier at this gap. Hence (4.2) is the limit of the offset -sigma r coefficient of f_3 in the ORIGINAL first-wall axis. The inward edge is used deliberately: its numerator has no possible beta=r/2 leading cancellation. Reflection theta->-theta is a symmetry of the full cosine geometry and normalized formal recursion, so the two signs have matching mirrored coefficients.

Assuming FD, fix j>=0. In the coefficient of xi^(3j) of exp(qf), the largest possible number of positive-degree factors is j, because f_1=f_2=0. The q^j term is f_3^j/j!. Every other term has at most j-1 factors, with bounded fixed-degree coefficients by FD. The most inward offset -sigma jr in f_3^j can only be obtained by taking its inward edge j times, because f_3 has offsets in[-r,r]. Therefore

    [xi^(3j) exp(-i sigma jr theta)] exp(qf_(q,sigma))
        = q^j a_*^j/j! + o(q^j).                         (4.3)

For each fixed J, all these coefficients j=0,...,J are nonzero at every sufficiently large actual existing q. This diagonal use of a fixed-degree limit is legitimate for finite clusters; it says NOTHING about fixed-radius column convergence as J grows.

## 5. Conditional unbounded actual seeds would defeat the finite-sum lower bound

Assume FD, MAIN01's block statement, and B_K unbounded. Fix J, use L=3J and W=Jr in section2, and choose an actual q in B_K sufficiently large for isolation and(4.3). Choose an actual h in K with nonzero q seed pair(d_+,d_-). Later seeds and every older seed are retained, but their projections in this finite window are exactly zero by(2.1).

Project the actual axis coefficient at q+3j onto the block |ell|=m-jr. Divide by the nonzero canonical coefficient in(4.3). Reflection symmetry means the result in M is exactly

    v_j(theta)=d_+ exp(i(m-jr)theta)+d_- exp(-i(m-jr)theta),
    j=0,...,J,                                          (5.1)

with the SAME d_+,d_- across j. A constant normalization of the formal H_q convention can be absorbed into the d's; it must be checked against the accepted axis convention. Normalize |d_+|^2+|d_-|^2=1. Taking m>Jr keeps all positive and negative frequencies distinct. Thus the finite combination

    v=sum_(j=0)^J (-1)^j binom(J,j) v_j
     =d_+ e^(im theta)(1-e^(-ir theta))^J
       +d_- e^(-im theta)(1-e^(ir theta))^J              (5.2)

belongs to M and has full squared norm2pi sum_j binom(J,j)^2. On a fixed sufficiently short symmetric arc I about0 with |1-e^(ir theta)|<=a<1, its absolute value is <=sqrt(2)a^J. Its restricted norm is <=sqrt(2|I|)a^J. The ratio of restricted to full norm tends to0 as J->infinity. Hence a common lower bound on this I is impossible. This is a finite SUM of actual coefficient/block limits in the common trace hull, so a bound on all finite actual trace sums would also fail by density.

The conclusion would be: in the exact nonrotating model, observability of the actual common hull forces B_K to be bounded. Then the canonical coefficient map injects K into finitely many seed coordinates, so the actual analytic kernel itself is finite dimensional. This does NOT make its meridian trace hull finite dimensional or prove a physical contradiction. Nor does it prove actual K has unbounded seeds. It separates a real necessary condition from the incorrect step that inserts every formal mode into the actual kernel.

## 6. Exact scope and next decision

The potential gain is a conditional obstruction to the FULL short-arc strategy, stronger than one forced sideband or an obstruction only to compact perturbations of old S_b. Its new burden is FD's finite-degree induction plus the exact mirrored axis coefficient convention; the actual-unbounded-seed premise remains explicitly conditional. Even a complete proof would not close general X or justify old all-degree S work automatically. If the actual kernel has bounded seed support, a different actual relation/source consumer remains required. No new physical roots, origins or parameter family are chosen.

This note uses complete accepted9186/c3b finite-jet algebra and the whole d293 off-zero machinery only at their precise scopes. MAIN11 and MAIN01 remain author advice pending check. No computation, native fact submission or new helper was used. X24 may scrutinize this within its existing actual-hull task and original07:30 report aim; no duplicate assignment, added submission, deadline reset or new stage is requested.
