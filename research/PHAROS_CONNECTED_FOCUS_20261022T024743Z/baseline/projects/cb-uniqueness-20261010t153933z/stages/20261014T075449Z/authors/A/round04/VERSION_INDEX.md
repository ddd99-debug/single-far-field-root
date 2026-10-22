# A04 complete-object versions

All versions are AUTHOR_UNVERIFIED. No native or independent review
has occurred. Earlier versions are preserved; no predecessor was edited.

- FIRST_PAIRED_FORMULA.md: first full H/J matrix and real/imaginary layer
  factorization, published as ec0b6c818ce47db0 at
  2026-10-14T11:17:14.660526+00:00, under seven minutes after the first
  clock read. SHA256 0871e130c2007e0f73dd22d8e29406aba9d1ca9959deb1bfa802c24df072fcf6.
- WHOLE_PAIRED_SPECTRAL_COMPARISON_v1.md: first continuous body including
  complete original source Appendix A, same-wall paired matrix, full
  cross-wall H/J split, and conservative spectral error T^5,T^7 giving
  0<eta<2/5. SHA256 3818c953e83546eb798f1da664ae43a70eaa088a289359ec4be73ac7539cf421.
- WHOLE_PAIRED_SPECTRAL_COMPARISON_v2.md: adds the full 24-column joint
  radiation matrix and the explicit positive-J payment of the remainder.
  Same conservative spectral window. Whole finding 2cb08ff1062abb47.
  SHA256 d0f9afd98048a33d1a063fab7a152a6f9593ac6a6b84074f07dd2263ac94b8f9.
- WHOLE_PAIRED_SPECTRAL_COMPARISON_v3.md: strengthens the source remainder
  by a midpoint parity calculation and integrated kernel bounds, giving
  T^2,T^4 errors, the full 0<eta<1 window and T=c_*/epsilon endpoint.
  Also makes 0<=vartheta<=1 explicit for the positive fixed-band split.
  SHA256 2798a47b3e303b830f50ebb84a27998542f5372d2e19cced52938832f588c5c2.
- WHOLE_PAIRED_SPECTRAL_COMPARISON_v4.md: adds explicit
  fixed-pair dependence of constants and smallness thresholds to v3.
  Full frozen finding 7651047f573d05c8 contains this version.
  SHA256 8f71eeae4524fbf27a06135c560152b9b21c421ec49026f45796481d15ae0e50.
- WHOLE_PAIRED_SPECTRAL_COMPARISON_v5.md: CURRENT full body. Restores
  exactly one final LF removed by later patch normalization, so the
  appended source interface is byte-for-byte identical through its final
  blank line. No mathematical content changes from v4. The current
  unsuffixed manuscript is an identical byte copy. SHA256
  9d74492a274d95de946e43c06338cea02562bc4a7484ace08a48659d469a6d05.

The v1-v2 bounds remain valid conservative statements; v3-v5 strengthen
the estimate instead of erasing an incorrect result. All share the exact
unchanged SOURCE_INTERFACE.md, SHA256
196028f1dadd751300bd26a595110fe8113aba9df99e523d7c9be6d338459719.

Preserved A03 versions, unchanged in their original round03 directory:

- v1 sign-array error: d8a797de84e38bfb7f07b0d85e95affa5f92b3c0d4a6fb88058d943eb7adf589.
- v2 missing conjugate-phase correction: 03b143ff8e9d3356b7d16dbe1251172991a92e92663218d073b366aa3bb32cc0.
- final/v3 complete comparison: 7118cd22fad4188fdaffffea714d56735588ae1cef231251fd6d2951fe3ba435.

SOURCE_READING_AND_DEPENDENCIES.md records exact current-round reads,
fact scopes, retrievals and the external background. OUTPUT_INDEX.json
and OUTPUT_SHA256SUMS bind the final report and all current versions.
The implementation-level failure synthesis is f775aa1c5588bf60.
