# B scoped diagnostic statement

Evidence status: AUTHOR_RESEARCH, pending exact independent review. Terminal verdict for the author lane: CHECKPOINT. This is not the original CB/SC target theorem and is not proposed as P1 or P2.

Fix the original k>0 and d in S² and the coefficient-one plane p_d(x)=exp(ik d·x). Choose O orthogonal with Oe3=d, write x=Oy/k, and choose any finite c>0. In y coordinates define, for each finite s>1,

    D_s = { (y1²+y2²)/(c²(s²-1)) + y3²/(c²s²) < 1 }.

The physical material is k^-1 O D_s. Every whole material is an analytic ball-like connected domain with connected whole boundary and connected whole exterior. For 1<s<t their closures are strictly nested and their boundaries are disjoint.

The actual coefficient-one plane response of D_s has the complete separated representation derived in PROOF.md. It retains every angular degree, the actual incoming source amplitudes, outgoing radial response, physical area and conormal factors. All nonaxisymmetric incident coefficients are exactly zero by rotational covariance and exterior uniqueness, not by averaging an unknown field.

For fixed c, two distinct D_s,D_t cannot have the same full complex far-field pattern for this original plane. Equivalently, the actual U_s[p] cannot vanish on any second full confocal wall xi=t>s. The exclusion holds for all finite c,s,t in this range, including all interior or comparison-shell resonances. It does not assume a simple three-dimensional shell eigenvalue. Its source-specific reason is that the actual plane has a nonzero incoming amplitude in every separated axial degree, while sufficiently high degrees admit no nonzero radial solution with two zero endpoints in [s,t].

Separately, for any whole smooth bounded connected device D with connected exterior, let S_D[f] denote its actual outgoing Dirichlet correction with trace -f on ALL of its wall. If w is already outgoing and solves Helmholtz on the entire actual exterior G_D, then

    S_D[w]=-w on G_D,
    p+w+S_D[p+w]=p+S_D[p].

Thus replacing a remote-only response by the response of the whole device eliminates that outgoing control exactly; it does not supply a small feedback factor on that space.

Scope: the first assertion is only for aligned confocal prolate spheroids with the same focal parameter and center. The second assertion is a feedback diagnostic, not a uniqueness theorem for arbitrary D. Neither proves CB/SC uniqueness, constructs a same-data pair, treats nonconfocal spheroids, or handles the lead/A Gaussian annular-web geometry. No worldwide novelty claim is made.

First open arrow: derive a source-dependent full coupled-mode estimate for a concrete nonseparable connected device that can decide physical return beyond this confocal test. No such estimate is supplied here.
