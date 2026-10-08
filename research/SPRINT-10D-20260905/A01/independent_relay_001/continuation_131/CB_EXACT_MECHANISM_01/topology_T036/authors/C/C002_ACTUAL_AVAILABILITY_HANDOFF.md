# C002 — actual availability boundary, including the bounded odd-copy exception

AUTHOR derivation on J036/v1. This is a scoped mechanism analysis, not a matched pair or final review. Read M001 in full. Ordinary seam statements are reused. Backend UNKNOWN; requested Astra/ultra.

## 1. One copy remains available on a neighborhood

Let J be a relatively open smooth patch of partial D contained in G_(S D), and let a small ball B around a point of J be contained in G_2 intersect G_(S D). On the D-exterior half B_e write V_e=c U+(1-c)U_S. On the D-interior half B_i only U_S is available; under row sum one V_i=U_S. Use the SAME normal nu pointing out of D, and alpha=partial_nu U|J, the actual source density. Weak value/normal matching gives exactly

    c gamma_J U_S = 0,
    c (alpha - partial_nu U_S|J) = 0.                 (H1)

For c nonzero this requires BOTH gamma U_S=0 and partial_nu U_S=alpha. It cannot be met by freely choosing alpha. Conversely, if these two identities hold, the piecewise field U on B_e and U_S on B_i is H1 and weak Helmholtz in B; all interface terms cancel. Harmonic lifting exp(kt)V(x), weak harmonic regularity and analyticity then make it a genuine analytic continuation of U through J. Thus (H1) is equivalent to that actual-copy analytic continuation in this local geometry, not merely a trace checklist. Continuation gives U=U_S throughout the adjacent connected component of G_D intersect G_(S D), but NOT automatically its unbounded component.

Normal derivative is not allowed to vanish identically on any nonempty open old-wall patch: together with U=0, zero extension across that patch would be weak Helmholtz and analytic, zero on one open half, hence zero in the connected own exterior, contradicting p+s at infinity. No pointwise nonvanishing is claimed.

At regular points alpha!=0, a successful H1 handoff forces J to be a real-analytic nodal sheet of U_S: choose a constant phase lambda with grad Re(lambda U_S) nonzero, and apply the analytic implicit function theorem to this real part. J lies in its regular zero surface, hence coincides with a local open part of it. Points where alpha=0 require separate finite-order analysis; no regularity is silently imposed there.

## 2. Complementary material halves: an actual signed planar continuation

There is a DIFFERENT local availability geometry excluded by the literal open-cover formulation in FIRST_NONAUTOMATIC.md. Suppose J lies in the reflection plane P, and in a ball B the original material occupies x1<0, its reflected material x1>0. Both fields are unavailable exactly on J as interior evaluations, but their traces exist there. The target can in principle have B entirely fluid.

For x1>0 put V=U(x), for x1<0 put V=a U(Sx), with S(x1,x')=(-x1,x'). Both values on J are zero. With normal e1 the left normal derivative is -a alpha and the right derivative is alpha, where alpha=partial_1 U|J. Full matching requires

    (1+a) alpha = 0 on J.                           (H2)

Since alpha is not identically zero on an open patch, a=-1 is NECESSARY and SUFFICIENT. For a=1 (the pure-copy row-sum-one choice), the residual is 2 alpha delta_J. For a=-1, the zero-extended exterior source +alpha delta_J is canceled by the filled side source -alpha delta_J. The odd reflection is H1 and weak Helmholtz, hence analytic in B. This is a complete local continuation of the actual field through a planar old wall, with actual Cauchy data; no auxiliary normal load is specified.

This ordinary odd-reflection principle is REUSE, not a new theorem. Its relevance is that coefficient rows summing to one are sufficient but not necessary in BOUNDED cells. If a globally closed piecewise V equals U outside a ball, then s_2=V-p is globally homogeneous in G_2 and outgoing at infinity; local coefficient -1 does not independently create another illumination. Cancellation must be checked on the TOTAL field at every seam, including the other boundaries of that bounded cell. If the reflected half is unbounded, -U_S has incoming -p there, so the same device fails the specified exterior row. Nothing here excuses that failure.

## 3. Precise remaining obstruction

A finite odd-reflected cell has an exit boundary in addition to its planar entry patch. At every exit where the original U is also available, continuing as U requires BOTH traces of U+U_S to vanish there. On a connected overlap that reaches infinity this would imply U+U_S=0 at infinity, impossible because it has incoming 2p and scattered remainder O(1/r). In a hidden overlap component that argument is unavailable; complete Cauchy equality still has to be proved from the actual field. Alternatively an exit may become a new physical wall, but then the whole completed wall must be a smooth common zero surface of the resulting total field, with a lawful connected material/exterior. The local reflection supplies neither exit geometry nor that wall.

Moreover a local material removal D_2 subset D retaining any open part of the original boundary is excluded by the complete C033 exposed-component proof carried in C076/C077: G_D is the unbounded common exterior, a retained old patch is exposed, and with both full boundaries connected the common patch propagates to both complete boundaries, so D_2=D. Thus a compact local notch cannot be completed to a distinct CB pair by leaving the rest of the wall unchanged. This statement is conditional on a lawful actual same-data pair; it does not exclude hidden surgery that changes the complete exposed boundary, strictly nested disjoint walls, or arbitrary CB geometry.

Exactly one first open arrow: construct or exclude an ACTUAL hidden-component exit of the signed planar continuation, with both exit Cauchy traces supplied by the fixed-plane orbit fields, that permits a complete different smooth CB wall. No exit data are free controls.

## 4. Correction to the preliminary coverage sentence

FIRST_NONAUTOMATIC.md's literal assertion G_2 subset G_D union G_(S D) was too strong on artificial seams. The valid cellwise statement is that this union contains every cell interior carrying a nonzero field. Finite smooth/Lipschitz seams may contain points at which both copies are available only as one-sided traces, as section2 demonstrates. No open region where both copies are solid can be target fluid: in particular D intersect (S D) is contained in closure(D_2). The stronger closure(D) intersect closure(S D) inclusion requires an additional exclusion of complementary-wall seams; it is not used.

This correction is append-only. It does not affect the complete seam distribution formula or (H1).
