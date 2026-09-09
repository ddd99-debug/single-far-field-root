# Execution and authoring record

The initial web PDF fetch failed with a timeout. The subsequent
Invoke-WebRequest download succeeded; pdftotext, pdfinfo and the
three-page pdftoppm render all exited 0. Each rendered page was read.

One pre-freeze apply_patch refinement was rejected atomically because
an unnecessary final context hunk did not match the text. No file was
written by that rejected call. The next patch omitted that hunk and
applied the intended distribution-domain clarification and two prose
cleanups. This was an authoring-tool failure, not a mathematical
experiment, native review failure or revision of a frozen source.

No mathematical numerical experiment was run. The later binding script
only records file sizes/hashes and the exact source/access scope.
