# B08 exact whole-copy correction

The immutable input is B06 version v02: STATEMENT SHA-256 9b8f6f47d04173003d7821c6958837cca4ae78059a698990321dc06237def1bb; PROOF 03ee277684c700945fe93571d966162fb7c184afd26fac78c30871c69a758a02; WHOLE 0d21fb101d4e330eef644a8afad9943ba172ade3e3d2b0b1057f3deb206d6fea (57,067 bytes). Exact originals and the B06 source ledger are in input_snapshot/. The complete independent reconstruction, report, GAPS, source audit, exposure ledger and RESULT are in independent_snapshot/ without revision.

STATEMENT.diff and PROOF.diff give every changed line. The only mathematical correction is G1: choose eta>0 with C nowhere zero on [-eta,0], fix I=(-eta,0), and only then define the least section n and impose independence on that same interval. The proof explicitly applies d7d67e80115d22f9 at this exact scope and cites 2c98210dc59fde04 only for finite order of the whole physical phase. It makes no inference of restricted independence from a longer singular-C arc. The other changes are round/submission-status metadata.

All formulas S1–S14, every proof section and the full Appendix A are retained. In particular n>=6 and w0!=0 are derived, not added as hypotheses. The all-degree finite rows, cosine correction, lower derivatives, accumulating components, forced regular adjoints, actual tails, both source moment pairs, four wall pairs, two-sided singular scales, complete limiting profiles, forced quadrupole, all successor terms, strict convexity and complete complementary/annular cancellation are unchanged. No endpoint or uniqueness exclusion was added.

The separate B07_SCOPE_CLARIFICATION.md identifies the same issue in preserved B07; no B07 calculation enters the submission. B04, A04, B07, main calculations and the independent helper are not proof premises.

Current frozen hashes before native submission: STATEMENT 8c0bd245a0cc53c7379e305cb87b2134a7f485342abba68dedc8b93a33c9096e; PROOF f6f7bfba392d69145747f149c03266f2aa3bbe542b78c2178f33258fb39d3478; WHOLE 603f6916450140e85b5bdb3da957a13a6178249a3c7fa9cde511b0bed829111e. WHOLE equals the exact concatenation of the two submitted text files, with their final LF bytes retained before native normalization.

