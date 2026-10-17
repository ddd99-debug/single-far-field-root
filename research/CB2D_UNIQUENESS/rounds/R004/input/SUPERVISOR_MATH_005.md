# A concrete normal-convergence bound for the candidate actual offset

This supplements SUPERVISOR_MATH_003 as an AUTHOR calculation to reconstruct, not an independent review or exclusion. It concerns only the original compact source q ds and original outgoing field. Keep the existing activation and cutoff.

Let |y| <= R_src on the original source and Q1=integral |q| ds. Jacobi-Anger applied inside the exact original F gives, for n=|m|,

    |F_m| <= Q1 (k R_src/2)^n / n! * exp(k^2 R_src^2/4).

This follows directly from the J_n power series and |J_n(t)| <= (|t|/2)^n exp(|t|^2/4)/n!; smooth F alone is not the needed assumption. All negative m are retained using integer parity. Choose R>R_src and the fixed large exterior z-deck z=R exp(it), w=R, 0<=t<=2pi, with r=R exp(it/2), theta=t/2. The entire pair of source logarithms is continued along this actual deck.

The integer-order Y_n series on that fixed half-circle has a finite singular-power part, a logarithmic J_n part, and a convergent regular series. Its finite part is bounded by C_R (n-1)! (2/(kR))^n because (n-j-1)!/(n-1)! <=1 and the remaining finite sum is bounded by exp(k^2 R^2/4). The logarithmic branch on 0<=arg r<=pi is bounded; the J_n and regular-series parts can be absorbed into the same large-n factorial bound, enlarging C_R to cover finitely many n. Thus for n>=1,

    |H_n^(1,2)(kr)| <= C_R (n-1)! (2/(kR))^n.

Multiplication by |F_m| gives C (R_src/R)^n/n. First derivatives only introduce polynomial n factors (or use adjacent-order recurrence), preserving uniform summability. The theta factors on this loop have modulus one. Hence the original outgoing series and its first derivatives converge normally on the chosen fixed deck; this pays the exchange of the gamma integral with modal truncation. Compact convergence of H and its derivatives on C^2 follows separately from its original Herglotz integral or entire J series. Evaluate constants at the fixed exterior base point before taking their entire extension to the origin. No physical field is continued through an arbitrary smooth material wall.

The formulas used here can be checked against primary DLMF 10.8 (integer Y_n series), 10.4 (negative integer order and H=J +/- iY), and 10.7 (fixed-order small-argument limit). The bound and its use are our derivation, not a theorem claimed verbatim from DLMF. The m=0 term is finite and handled separately. Please verify all constants/sign conventions in your own complete proof before accepting the proposed K formula.

Scope remains: an actual signed offset calculation is not an actual-source exclusion. If its value can vanish on a relevant common H/H# component, the same-S accessibility or full-source incompatibility step is still unpaid. Do not spend the round on invariance or re-expressing the same balance alone.
