# Actual native normalization and heading behavior

Accepted fact: 56c5c4b65c66dea4.
The fresh fact_get(with_proof=true) returns statement length 6548 and proof
length 39541 characters. The exact submitted author files have lengths
6549 and 39542. In both cases the difference is exactly removal of one
final LF. No leading whitespace, mathematical text, header, hypothesis,
appendix, or predecessor is changed.

The actual graph file contains both complete texts, with native
"## statement" and "## proof" wrapper headings. It retains the original
AUTHOR_UNVERIFIED and no-submission author-era prose. Those historical
labels have not been edited. The later accepted=true return, full correct
verification report, and actual graph entry establish the current status.

The three predecessor IDs match the submitted ordered list exactly.
external_refs remains []. No N result has been added as a predecessor.
The whole terminal verification JSON was read. The full 351638-byte,
6086-line log was copied verbatim and its checksum and cmp confirmed;
this is not a claim to have reread every repeated input/source/transcript
line in that log.
