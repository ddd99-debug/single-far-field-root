# Frozen whole candidate: round02 handoff

2026-10-14. Author stage11r2b. AUTHOR_UNVERIFIED. No native call authorized
or made. This is one new complete S/P copy; round01 is preserved exactly.

Main's MAIN05_ZERO_LOOP_ENERGY_BORDERLINE.md was fully read and checked
against the original A-variable row (6.4). Its correction is valid at the
author level. The energy is unchanged; its potential is
H+[(n+1)(n+3)-15]B, with H=15B+V-D'/2. The complete skew term integrates
to zero. The remaining pointwise constant row is (n+2)D'A/2=0 when B=H=0.

The only mathematical change from round01 is statement (f)/(1.17) and
proof Section 8.5: replace strict negativity of B somewhere by the weaker
condition that at least one of B,H,D' is not identically zero, retaining
epsilon C>0, epsilon B<=0 and epsilon H<=0 everywhere. The proof treats
H nonzero, H=0 with B nonzero, and B=H=0 with D' nonzero separately.
The precise unexcluded first-row borderline B=H=D'=0 is now stated.
All other formulas, source currents, flat-point arguments and scope
restrictions are unchanged. The statement's version label is updated.

This handoff adds no fact, no independent review verdict, no periodic
gauge hypothesis, and no claim for a proper zero arc. Full dependency
and source-reading records remain round01/SOURCE_READINGS.md and
round01/DEPENDENCIES.md. Strict candidate predecessors remain accepted
e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86. Checked finite
source 5c672a0e2a039ba2 is not imported beyond its raw algebra.

SHA256 of preserved round01 S/P:

    STATEMENT 1271a357e07b0d49066c3a33f8abf3f1d4df9946f209a1b308ea47376503acdd
    PROOF     631b0620cc9dbce926cd86dd15a80b889b656f905b3d3a1590fc92765cd7bd12

SHA256 of this frozen candidate:

    STATEMENT 34400cd4fb43dcffc3a50daedb9354b80dfbc62776abea20aeda6a9218a8174f
    PROOF     b6b158039444faef2287130066aec455ed0368a69064fa23158dca65b8dd3254
    WHOLE     494cd72a3a16239ad534437b6a0230efe5311274436e2a68d9308a72836bda98

WHOLE_ZERO_ARC.md is the byte concatenation of this STATEMENT.md and
PROOF.md, in that order. The endpoint research is a separate unaccepted
working manuscript at ../ENDPOINT_TRANSFER.md and is not part of this
frozen review candidate.
