# Integrity check note

An initial filename-only immediate-parent check did not recognize round02's nested `GOAL20_ROUND01_original.zip`. The check was corrected to compare the full ZIP member SHA-256 rather than its basename. All18 immediate parent edges now match the corresponding original archive bytes. No parent was missing and no archive was modified to force a match. This was an integrity-script assumption, not a mathematical claim.
