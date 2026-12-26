# Reading and building the paper

[Current PDF](../edition/main.pdf) · [Current TeX](../edition/main.tex) · [Construction](../docs/construction.md) · [Correction](erratum.md)

The 26 December reading edition opens with Schiffer’s problem and a comparison with Wu and Yang. It identifies the project lead by GitHub handle and describes the role of the models. Theorem 1.1 begins on page 3. Proposition 3.5 on page 9 shows how a single scattered field solves both exterior problems.

## Build from source

Copy [the edition directory](../edition/) to a clean working directory. Inside the copy, run this command three times with TeX Live.

~~~sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
~~~

The [preamble](../edition/main.tex) lists the packages. The [bibliography](../edition/bibliography.tex) is part of the source. No separate bibliography run or external figures are needed. The checked build used TeX Live 2023.

## Earlier texts

| Date in 2026 | What to open |
| --- | --- |
| 1 October UTC | [Original draft](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md), [minimal correction](../examples/line-1364.diff.txt) and [October manuscript record](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5940523434) |
| 25 December | [PDF](main.pdf) and [TeX](main.tex) in this directory. These are the files used by the offline history checks. |
| 26 December | [Revised text](../edition/), including an expanded introduction and changes to the English exposition. The displayed and inline mathematics carry over from the previous reading edition. |

The same build command works in a copy of this directory for the 25 December edition. A rebuild may produce a different file hash because PDF timestamps and identifiers can change. The [version guide](../docs/revision.md) explains which files the offline commands compare.
