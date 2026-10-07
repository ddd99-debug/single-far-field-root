# Actual cumulative-cost test after the finite-family exclusion

AUTHOR_RESEARCH outside req2; no inherited blanket acceptance. The full submitted req2 C, if accepted, gives an actual joint C1 neighborhood with a positive complete far-field floor. The following dependent calculation tests what that means for iteration, rather than treating the local result as an original endpoint.

Let the two initial obstacles be a member of the finite analytic family and D2. For each obstacle separately, compose finitely many real smooth ambient steps Phi_m=(I+h_m) composed with ... composed with (I+h_1), every step identity in the same outer collar. Let t_j=||Dh_j||_infty. The exact product rule gives

||D Phi_m-I||_infty <= product_(j=1)^m(1+t_j)-1 <= exp(sum_j t_j)-1.

Proof: if L_m is the left-hand norm, D Phi_(m+1)=[I+Dh_(m+1)(Phi_m)]D Phi_m, hence L_(m+1)<=t_(m+1)+(1+t_(m+1))L_m, L_0=0. Iterating gives the product bound. It keeps the moving argument of each actual step; the backgrounds are not frozen.

Consequently, if for BOTH obstacle paths the accumulated costs obey sum_j t_j<=log(1+t0), the actual cumulative maps satisfy the hypothesis of req2 C and their complete data remain at least delta0/2 apart. Repeating arbitrarily many cheaper steps inside this accumulated budget cannot eliminate the actual residual. At least one path must spend more than this positive cost merely to leave the excluded neighborhood. This is not a claim that paying that cost supplies a correcting direction or an exact match.

The tested finite family itself is compact in every fixed smooth norm on a closed parameter interval, has fixed finite support and topology, and has an exact positive physical residual floor if req2 is accepted. Thus unrestricted repetition within THAT family also cannot attain zero, independently of how its parameters are traversed. The joint response bound accounts for departures into all stipulated smooth C1-small ambient directions, using both actual outgoing fields and both whole old walls.

What fails downstream is an implication from escape cost to reachability. Outside the stated neighborhood neither a residual-contracting path nor its total cost has been established. A bound on sum ||Dh_j|| alone does not give C-infinity convergence, a positive reach bound, a legal open exterior at an arbitrary infinite endpoint, or exact full matching. No such endpoint is inferred. The calculations concern actual finite compositions, and introduce no new components or effective-medium limits.

This is an executed cost test, not another verifier request or a fourth construction mechanism. Its purpose is to delimit the terminal meaning of the actual full-response neighborhood; it is not the main independently accepted claim and must be rechecked explicitly if used as a future carrying premise.
