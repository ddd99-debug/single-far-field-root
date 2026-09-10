# Failures and mechanical observations

No mathematical diagnostic failed and no mathematical claim was repaired
during this lane. The first exact_checks.py run was actual 77ddd4 exit0.

The initial directory/hash PowerShell call f85341 exited 0, but combining
a directory object and hash objects in its default table formatting
displayed only the directory heading. It did not provide usable visible
hash values. The final sealing script therefore computes, asserts, and
writes the source hashes directly as structured JSON from actual bytes.
No source was modified to address this display issue.

All substantive drafts and the initial preliminary note remain present.
The readback identified no change to make; this is author-side review,
not a fresh verifier verdict.

