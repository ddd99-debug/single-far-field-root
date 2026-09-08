# Preserving the frozen repair diff

The first staged-byte validator checked the exact staged file contents,
then its Git whitespace check rejected line 82 of
three_center_first_jet_repair/V1_TO_V2.diff as a new blank line at EOF.
The overall validator exited 1 because git diff --cached --check exited 2.
This was a publication-format check, not a mathematical verifier result.

The frozen diff was not edited. Its final blank line carries a diff
context space, so the initial format detector's consecutive-newline
test did not recognize it. The private detector was corrected to allow
horizontal whitespace on that final blank line. It adds the observed
file-specific blank-at-eof exception in the relay's .gitattributes.
The exact diff bytes remain bound by the author and publication hashes.

The checksum inventory and staged validation are rerun after this
correction. Their eventual observed result is recorded separately in
the final publication receipt; this note does not predetermine it.
