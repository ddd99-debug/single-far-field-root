# Reader edition

[Open the complete 47-page PDF](main.pdf) · [Root source](main.tex) · [Erratum](erratum.md) · [References](bibliography.tex)

The manuscript can be built without this repository's history. Copy this directory into an empty working directory and run the following command three times inside it.

~~~sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
~~~

Use an installed TeX Live distribution with the packages declared in the [preamble](main.tex). No bibliography program or external figures are required. The local check used TeX Live 2023. Compare the final two passes for stable auxiliary, outline and contents files. The original three-pass build and this edition both left five underfull horizontal boxes. All fonts were embedded in the reader build.

The twelve source files descend from the v003 review package. The front matter dates this edition to 25 December 2026. Appendix E now gives the safe replay command and Appendix F refers to the accompanying history. The theorem, formulas and mathematical arguments are unchanged. A fresh PDF may differ in timestamps and trailer identifiers. The [historical hashes](../history/README.md) identify the original files separately.

The [editorial register](../history/editions.tsv) lists the historical v003 source, the first local reader copy and this edition. The last step corrects five cross-reference labels. [Changed spans](../history/edits.tsv) use one-based inclusive lines and include the line terminators in each digest. To check the reader files, run `python -B -m replay.audit` at the repository root.
