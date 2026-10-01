# Building the manuscript

From manuscript/, run pdflatex -interaction=nonstopmode -halt-on-error main.tex repeatedly until references and the table of contents stabilize and the log no longer requests a rerun. A clean source-only build of this edition required three passes; two passes alone can leave stale contents-page numbers despite exit0. A compatible installed latexmk may manage these passes. Preserve the delivered PDF/receipt before rebuilding.

The source uses conservative standard LaTeX packages and requires no downloaded mathematical library. Do not install packages automatically as part of this packet. The actual portable BUILD_RECEIPT records successful passes, source/output hashes and warnings without machine-specific paths. Private records preserve incremental builds, the independent clean-build finding and exact commands/UTC/exit.

Certificate reproduction is separate and uses Python standard-library arithmetic; see reproducibility/README.md. A successful PDF build is a formatting check, not mathematical verification.
