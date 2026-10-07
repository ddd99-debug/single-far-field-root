# M34 selected native evidence

This directory exports evidence from the completed native run
`20260908T190409Z_869843d98142`. Its actual combined verdict is `correct`,
with zero critical errors and zero gaps. The parent response SHA256 is
`31e6e422759207d3aabd288f7ceb60ca1da36ebd12664d92dc677271a210a71c`.
This export did not start or replay a verifier, certificate, or source-access
program. The controller owns the parent prompt, request, transport, and response
exports; none was modified here.

`EXPORT_BINDING.json` maps every exported native file to its source-relative
path, exact byte length, and SHA256. It contains 43 complete files (135,542
bytes) and two precisely delimited operational log excerpts (1,016 bytes).
The only generated explanatory files are this README and the binding. All
selected contents were read before export; complete reports were retained,
including both mathematical subaudits and their machine-readable checks.

The complete-file selection comprises seven main reports, thirteen first-order
audit/certificate files, four product/kernel/summation audit files, six exact
angular replay files, and thirteen source-access/fallback files. Short `.log`
files were renamed to `.txt` without changing bytes, including empty outputs.
The two excerpts carry source-log hashes, byte offsets, and original line
numbers. They are not represented as complete logs.

## Actual computations and source access

The native run executed the 768-bit Arb certificate using the existing Python
3.12.14 and python-flint 0.7.1 runtime, and the angular checks using exact
`Fraction` arithmetic; both exited zero. The full fresh Arb certificate is
18,399 bytes, SHA256
`ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.
The exact angular JSON SHA256 is
`4648cafe7c341a7c5ece95d6c5a29dfe9526d4dac3ca9a134bcc27e45281baed`.
These output files match the respective frozen author outputs byte for byte.
The replay metadata records the actual commands, runtimes, and output paths.

The native Python sources were extracted from named code fences in the native
prompt. They are preserved exactly as executed. The extracted certificate
source differs from the author's file in line endings and one additional
terminal newline; the angular source differs in one terminal newline.
Their normalized text and Python ASTs agree. The binding records the distinct
original hashes and this non-mutating comparison; it does not claim identical
source bytes. The extraction scripts and source-binding records preserve the
prompt provenance. Neither source was normalized during export.

The initial source-access script retrieved Kirsch's PDF but failed when no
existing Python PDF renderer was available. The preserved invocation and
traceback show exit 1 and `RuntimeError: Existing PDF renderer unavailable; no
installation attempted`. This run did not fail with `ModuleNotFoundError`.
The fallback used already-installed Poppler tools: `pdfinfo`, `pdftotext`, and
three `pdftoppm` invocations. All five exited zero, as recorded in
`primary_sources/access_log.json`. The PDF was 596,291 bytes, SHA256
`626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`.
The native reports record inspection of printed pages 82–88 and rendered
pages 83, 86, and 87. This export step did not repeat that source inspection.

`primary_sources/poppler_0_stdout.txt` retains original CP936 bytes, including
the Chinese timezone text. It is not UTF-8. Its SHA256 is
`a78e870aeb84d33ad0f2030ec3deba4407ddf4a8b2286b8fcaa11d3510484083`.
Read that file as CP936; do not alter its encoding to satisfy a text viewer.
Other selected text was read as UTF-8. Exact byte hashes govern integrity.

The second operational excerpt preserves a nonfatal final `after_agent` hook
warning (`legacy_notify`, Windows error 206). The native process continued to
its correct verdict and the parent transport completed with exit zero. This
notification-hook warning is not a mathematical critical error or gap.

## Mathematical scope and omissions

The accepted input is the complete supplied eight-point auxiliary theorem:
the first-order inverse and phase kernel; central outgoing range and necessary
growth condition; invariant second-order forcing; an artificial analytic
nonrange example; the auxiliary Herglotz family; actual coefficient tails;
and the exact product/carrier reduction with the all-index summation
supplement. The lane reports' scoped labels do not replace the combined
native verdict. Full statements, proofs, dependencies, and the parent response
remain in the enclosing verification directory.

No actual second-order obstruction or full-forcing noncancellation has been
proved. No nonlinear equal-data family, pure-plane endpoint continuation,
original uniqueness theorem, or admissible exact counterexample follows.
The original inverse-obstacle Goal remains open.

Excluded from this selection are the full PDF, extracted paper text, rendered
paper images, full private log and memory, broad raw reference lookup, and
report-construction utilities. The full native prompt is already exported by
the controller as the parent's `NATIVE_PROMPT.md`; broad recursive native
inventories are also omitted. Scripts retain their original absolute paths
as execution evidence and are not advertised as portable wrappers. No install,
Git mutation, publication, or B action occurred in this artifact export.
