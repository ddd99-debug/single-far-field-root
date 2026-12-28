![AI for Math · Different obstacles. Same far field. The central body changes while the rings stay fixed.](docs/cover.png)

<p align="center">
  <strong><a href="edition/main.pdf">Paper&nbsp;(PDF)</a></strong> ·
  <a href="docs/construction.md">Construction</a> ·
  <a href="docs/case.md">AI&nbsp;case&nbsp;study</a> ·
  <a href="verification/README.md">Reproduce</a> ·
  <a href="docs/zh.md">中文导览</a>
</p>

## Can one plane wave identify an obstacle?

Fix any one plane wave in advance. In three dimensions we can construct [two different sound-soft obstacles](edition/main.pdf#page=3) that produce **exactly the same complex far field**. Measuring both amplitude and phase in every direction still leaves the two indistinguishable.

In the drawing, the amber body on the left fits inside the one on the right. The blue rings stay fixed. With the smaller body in place, the total pressure vanishes on its surface and on a second surface enclosing it. Filling the gap gives the larger body and leaves the field outside it and the rings unchanged.

This gives a negative answer to the single-wave uniqueness question for obstacles that may consist of several pieces. Both exteriors are connected and both boundaries are real analytic. Requiring the material itself to be connected leaves a different problem open.

[Why the rings work](docs/construction.md) · [Relation to Schiffer’s problem and to Wu & Yang](docs/comparison.md) · [Axial section](docs/geometry.svg)

<sub>The ring count, dimensions and wave patterns are schematic.</sub>

## Why I asked for another review

I’m [ddd99-debug](https://github.com/ddd99-debug). I asked Codex to pursue two possibilities in parallel. Could exact agreement force the obstacles to coincide? Could we build a pair that disproved uniqueness? I gave priority to the first question. The second produced the manuscript.

Two model readers and a separate verification service had reported no gaps. I wanted to know whether the estimates proved in one part of the paper met the assumptions of the next. I kept the draft fixed and asked five model readers to reconstruct the argument section by section. Two caught the same error. **The estimate on line 1364 omitted derivatives of the input.**

[Read the case study](docs/case.md) · [Research contributions](docs/contributions.md) · [Code and workflow](docs/system.md)

## How the construction emerged

| Stage | What we learned |
| --- | --- |
| C031–C035 | Coupling spherical harmonics of degrees 0 and 3 produced two zero surfaces. We still had to choose a special illuminating field. |
| C088–C092 | Small residuals and local variations left a gap between that illumination and a prescribed plane wave. |
| C093 | A finite array of solid tori supplied the local field. A degree argument accounted for the wave scattered back to the rings and removed two auxiliary controls. |
| C094–C095 | The [corrected estimate](paper/erratum.md) keeps the derivatives of the input. The later argument already used the corresponding stronger input norm. |

The [dated records](history/README.md) place the independent draft and correction on **1 October 2026 UTC**, before [Wu and Yang’s first submission](docs/comparison.md) on 23 December. The October work was private. These dates do not establish publication priority.

## Reproduce the finite calculations

From the repository root, with Python 3.12 and the standard library, run

~~~sh
python -B verification/check.py
~~~

The program recomputes two interval certificates. Look for determinant signs `+ + −` and radial signs `+ + − − −`. The [five arithmetic checks](formal/FiniteData.lean) use those bounds.

## What Lean proves

The [Lean project](formal/README.md) proves the linearized two-wall result and, for a fixed array of rings under axial incidence, existence of a scattered field and uniqueness of its far-field pattern. **Theorem 1.1 remains open in Lean.** The missing step is to make the total field vanish on both central surfaces with the illumination produced by the same array. The manuscript still awaits external specialist review.

[Build the paper](paper/README.md) · [Replay a mistaken input](docs/replay.md) · [Trace the correction](docs/revision.md) · [Browse the research timeline](history/README.md)
