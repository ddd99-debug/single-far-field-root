# Building the manuscript

From manuscript/, run pdflatex -interaction=nonstopmode -halt-on-error main.tex twice (or use a compatible installed latexmk). The source uses conservative standard LaTeX packages and requires no downloaded mathematical library. Do not install packages automatically as part of this packet.

The delivered PDF is listed only if a recorded build exited successfully. The private build log retains exact executable/version/UTC/exit and every failed attempt; the portable build receipt records the corresponding source/output hashes and warnings without machine-specific paths. Rebuilding creates new bytes and should preserve the supplied PDF and receipt for comparison.

Certificate reproduction is separate and uses Python standard-library arithmetic; see reproducibility/README.md. A successful PDF build is a formatting check, not mathematical verification.
