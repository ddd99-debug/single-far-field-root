# B07 scope clarification corresponding to B06 audit G1

This separate notice concerns the preserved author-unverified B07 version v02. It is not part of the B08 native statement, proof, or submission. No B07 file has been changed and no native acceptance of B07 is claimed.

B07 STATEMENT.md lines 35–46 names I=(-eta,0), assumes C(0)!=0, defines the least normal section n on I, and assumes independence of Re A and Im A there. Its invocation of d7d67e80115d22f9 has the same literal interval issue identified as G1 in independent/B_source_01/GAPS.md. That accepted theorem uses a terminal zero-twist interval on which C is nowhere zero, with n and independence defined on that interval.

The corrected scope for any future B07 use is: choose eta>0 sufficiently small that C is nowhere zero on [-eta,0], fix I=(-eta,0), and only then define n and impose independence of Re A and Im A on this I. B07 PROOF Section 1 must invoke d7d67 only on this fixed regular interval. Independence on a larger arc containing zeros of C does not imply this hypothesis. Whole physical-phase finite order supplies no continuation theorem for a selected coefficient through a singular C point.

No propagation across a zero of C, extra physical restriction beyond this precise regular-endpoint hypothesis, or general uniqueness conclusion is claimed. B07's distinct whole own-response and original-source matrix calculation remains author-unverified. B08 reviews only the complete B06-derived object with G1 corrected.

