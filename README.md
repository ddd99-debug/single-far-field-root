![AI for Math · Inverse scattering. Two different central bodies A and B share one array of solid tori C and give the same far field.](docs/cover.png)

<p align="center">
  <strong><a href="paper/main.pdf">Read the proof</a></strong> &nbsp; · &nbsp;
  <a href="docs/construction.md">Construction</a> &nbsp; · &nbsp;
  <a href="history/README.md">Timeline</a> &nbsp; · &nbsp;
  <a href="verification/README.md">Reproduce</a> &nbsp; · &nbsp;
  <a href="docs/zh.md">中文导览</a>
</p>

## Can one plane wave identify an obstacle?

**Two different sound-soft obstacles can produce exactly the same complex far field in every observation direction.** In three dimensions this holds for any wavenumber $k>0$ and direction $d$ fixed in advance, with a single unit-amplitude incident wave $e^{ikd\cdot x}$.

In the illustration, replace the small central body $A$ with a larger one $B$ and keep the blue rings $C$ fixed. The rings redirect the wave towards the centre. The centre scatters back towards the rings. The [key step](docs/construction.md) is to solve both parts of this feedback loop at a finite distance so that one outgoing field works for either central wall.

[Theorem 1.1](paper/sections/introduction.tex) gives real-analytic boundaries and connected exteriors. Each obstacle has several material components. **The connected-material problem remains open here.**

<sub>The cover is schematic. Ring positions and wave ribbons illustrate the argument. No simulated field data are shown.</sub>

## From a resonant shell to a counterexample

| Stage | What changed |
| :--- | :--- |
| **C031–C035** | Coupling spherical modes 0 and 3 led to two analytic walls that share a response under an auxiliary illumination. |
| **C064–C092** | Small-amplitude limits and separated configurations fell short of exact matching for a unit plane wave. |
| **C093** | An array of interacting solid tori supplied the illumination. A joint degree argument closed the feedback loop. |
| **C094–C095** | An adversarial reading found a derivative estimate that was too strong. The [correction](paper/erratum.md) accounts for derivatives landing on the input. |

The [research record](history/README.md) supports independent completion of the corrected manuscript on **1 October 2026 UTC**, before [Wu and Yang’s first submission](docs/comparison.md) on 23 December. The PDF here is the 25 December reading edition. These dates document private work and revision, without establishing publication priority.

[158-stage index](history/index.tsv) · [Dated evidence](history/evidence.json) · [Source changes](history/edits.tsv)

## AI for Math in practice

**My role.** I defined the construction task and authorized a separate adversarial review of the frozen draft. I kept the connected case on its own track. For this edition I chose to show the failed approaches alongside the proof and to distinguish reproducible calculations from formal results. [Decisions and attribution](docs/contributions.md)

A lead Codex session coordinated 14 supporting contexts across construction, review and editing. The [workflow record](docs/system.md) traces one Rethlas verification request and its return. Two incidents show why the workflow tracks both claims and versions.

- **Check the claim.** A file passed its hash check but answered the wrong question. The team recovered 36 inputs from an earlier stage. [Replay the mismatch](docs/replay.md)
- **Check the version.** Of ten review records, eight concern the submission and two concern the edited manuscript. None directly covers the minimal patch. [Inspect the revision](docs/revision.md)

## Proof and reproduction

[Full proof · 47 pages](paper/main.pdf) · [Build from TeX](paper/README.md) · [Finite certificates](verification/README.md) · [Lean source](formal/FiniteData.lean)

Run from the repository root with Python 3.12 and the standard library.

~~~sh
python -B -m replay case c093
python -B -m replay.audit
python -B -m replay.timeline
python -B verification/check.py
python -B -m unittest discover -s tests
~~~

The interval programs recompute two finite certificates. [Lean 4.29.1](formal/README.md) checks five arithmetic consequences of those bounds. The analytic argument is in the manuscript. Full formalization and external specialist review remain open.
