# A04 to A05 transparent change log

A04 is preserved byte for byte. A04_ORIGINAL_SHA256SUMS.txt records every
original round04 file. A05 writes only new files under round05.
The original FROZEN_OBJECT.json remains the source object, with hash
e0ece1010932ce3a96c53d1a856843f5d174379d5fb6eea825ac57c42fb77bbd.

1. SOURCE_CURRENT_TEST.md retains Fgap=k/(16pi^2) times the sphere integral.
   Its three old uses of -k Fgap, namely (S1), the first equation of (S5),
   and the subsequent limit, are now -k^2 Fgap. A correction paragraph
   derives this factor from accepted edce6d1507222d53 proof (5.5).
   PROOF.md Section 7 has the same fourth textual correction.
   The statement now explicitly contains this complete companion conclusion.
2. Every coefficient [n^j] is explicitly a Laurent coefficient at parameter
   infinity, equivalently a nonnegative coefficient of the polynomial part.
   This is specified in the statement, proof Section 3 and certificate header.
   The residue at n=-1 remains a different, explicitly defined operation.
3. The statement expands the original own-fluid/FF4/exposure hypotheses,
   defines the full B,R,Vaux,Vstar,D0 scalars within the statement, gives the
   calculation gauge explicitly, and states the full source companion rather
   than pointing outside the whole object. No geometric assumption is added.
4. In PROOF.md Section 3, "Their difference" is corrected to "Their sum" for
   the already displayed wall-plus-bulk coefficient e4.
5. Headers identify the corrected A05 object and native-pending status. The
   whole proof embeds all corrected sources and this exact dependency ledger.
   The full pole appendix is unchanged, as are ALL algebraic coefficient
   expressions in the high-coefficient certificate. Only its notation header
   changes. The rational reflection, two constants, pole formula, and actual
   nonzero-P consumer are mathematically unchanged from A04.

The original whole statement/proof and payload are retained. Unified diffs
in A04_TO_A05_STATEMENT.diff, A04_TO_A05_PROOF.diff,
A04_TO_A05_SOURCE_CURRENT.diff, A04_TO_A05_CERTIFICATE.diff, and
A04_TO_A05_WHOLE_PROOF.diff reconcile the exact mathematical bytes.

Checker advice read before this correction: EARLY_CHECK,
REFLECTION_RECONSTRUCTION, HIGH_COEFFICIENT_RECONSTRUCTION,
CONSUMER_RECONSTRUCTION, POLE_AND_SOURCE_RECONSTRUCTION,
SOURCE_NORMALIZATION_CORRECTION. Those files reconstruct the whole carrying
mechanism and isolate the correction above. The actual final checker report
has not yet appeared at the time of this log; no final audit is claimed.
Any later checker report/readback is recorded separately and cannot change
a frozen payload silently.
