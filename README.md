![AI for Math · Different obstacles. Same far field. Only the amber centre changes between the two panels.](docs/cover.png)

<p align="center">
  <strong><a href="paper/main.pdf">Read the proof</a></strong> &nbsp; · &nbsp;
  <a href="docs/construction.md">Construction</a> &nbsp; · &nbsp;
  <a href="history/README.md">Timeline</a> &nbsp; · &nbsp;
  <a href="verification/README.md">Reproduce</a> &nbsp; · &nbsp;
  <a href="docs/zh.md">中文导览</a>
</p>

## Can one plane wave identify an obstacle?

The amber body $A$ on the left fits entirely inside $B$ on the right. The blue rings stay in place. For the pair constructed here, **the same incident plane wave produces exactly the same complex far field in every direction.**

The total pressure must vanish on a sound-soft boundary. We construct one field that vanishes on both candidate surfaces and on every ring. Replacing $A$ with $B$ fills the gap between the two surfaces with solid material. Everywhere outside $B$ and the rings, the field stays the same.

The rings make it possible to prescribe the incident wave in advance. They scatter part of it towards the centre, and the central body scatters some of it back. Changing the rings changes both waves. The [proof](docs/construction.md) determines the ring arrangement and the two central surfaces together.

In three dimensions, [Theorem 1.1](paper/sections/introduction.tex) gives such a pair for any prescribed wavenumber $k>0$ and direction $d\in S^2$, with incident wave $e^{ikd\cdot x}$ of unit amplitude. Both obstacles have real-analytic boundaries and connected exteriors. Each consists of several separate pieces. This construction leaves the connected case open.

<sub>The <a href="docs/geometry.svg">axial section</a> shows how the rings clear the central body. Ring count, dimensions and wave patterns are schematic. No simulated data are shown.</sub>

## From a spherical shell to a single incident wave

| Stage | What changed |
| :--- | :--- |
| **C031–C035** | Coupling spherical modes 0 and 3 gave two surfaces on which the pressure vanished under a specially chosen illumination. |
| **C064–C092** | Neither the small-amplitude limit nor the separated configurations gave exact agreement for a unit plane wave. |
| **C093** | A finite array of solid tori supplied the illumination. A degree argument solved for the field returning from the rings while eliminating both auxiliary controls. |
| **C094–C095** | Reviewers found that a derivative estimate was too strong. The [correction](paper/erratum.md) includes all terms in which derivatives fall on the input. |

The [research record](history/README.md) dates the completed draft, review and correction to **1 October 2026 UTC**. It supports independent completion before [Wu and Yang’s first submission](docs/comparison.md) on 23 December. The October work was private, so these dates do not establish publication priority. The PDF here is the 25 December reading edition.

[158-stage index](history/index.tsv) · [Dated evidence](history/evidence.json) · [Source changes](history/edits.tsv)

## How we used AI

I [set the construction problem](docs/contributions.md) and asked for a separate review once the draft was frozen. I treated connected obstacles as a separate problem. A lead Codex session coordinated 14 related sessions for drafting, review and editing. The [workflow record](docs/system.md) includes the request sent to Rethlas for verification and the response.

Two reports traced the same error to line 1364. The proof differentiated a product but still estimated the result using only the undifferentiated input. Of the [ten reports](docs/revision.md) in the record, eight concern that original draft and two concern the edited manuscript. None covers the minimal patch on its own.

During drafting, a file arrived with the expected hash but proved a different statement. We [traced the mix-up](docs/replay.md) and recovered 36 files from C035, including the argument the draft needed.

## Proof and reproduction

[Full proof · 47 pages](paper/main.pdf) · [Build from TeX](paper/README.md) · [Finite certificates](verification/README.md) · [Lean source](formal/FiniteData.lean)

Run these commands from the repository root with Python 3.12 and the standard library.

~~~sh
python -B verification/check.py
python -B -m replay case c093
python -B -m replay.audit
python -B -m replay.timeline
python -B -m unittest discover -s tests
~~~

The first command recomputes two interval certificates. [Lean 4.29.1](formal/README.md) checks five arithmetic consequences of the bounds. The analytic proof is in the manuscript. The full theorem still awaits formalization and external specialist review.
