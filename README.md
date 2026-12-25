# Two obstacles, one far field

[Full proof · 47 pages](paper/main.pdf) · [Construction](docs/construction.md) · [Research timeline](history/README.md) · [AI-assisted workflow](docs/contributions.md) · [中文导览](docs/zh.md)

Can a single plane wave distinguish two sound-soft obstacles? In three dimensions, **two different obstacles can produce exactly the same complex far field in every observation direction** when the material may be disconnected.

Fix the wavenumber $k>0$ and direction $d\in S^2$ first. For the unit incident wave $e^{ikd\cdot x}$, [Theorem 1.1](paper/sections/introduction.tex) constructs $D_1=A\cup C$ and $D_2=B\cup C$ with real-analytic boundaries. Both exteriors are connected. The central body $A$ fits strictly inside $B$. The same finite array $C$ of disjoint solid tori surrounds each alternative. **The case of connected material with connected boundary remains open here.**

![Two experiments swap the central body while keeping the ring array in place. Arrows show two-way scattering. Ring count and geometry are schematic.](docs/geometry.svg)

The rings redirect the incident wave towards the centre. The centre scatters back towards the rings. [The proof](docs/construction.md) first builds two walls that can share one outgoing response, then solves for that response and the illumination together at finite separation. Every ring has positive thickness. The construction proves existence without computing the final coordinates.

## Reproduce the review

A reader found a derivative estimate that was too strong. [The correction](paper/erratum.md) moves part of the differentiation onto the input. Which reviews still describe the revised text?

Run these commands at the repository root with Python 3.12. They use only the standard library.

~~~sh
python -B -m replay case c093
python -B -m replay.audit
python -B -m replay.timeline
python -B -m unittest discover -s tests
~~~

The [case](docs/replay.md) starts with a second kind of error. A file matched its hash but answered the wrong question. The [version audit](docs/revision.md) applies checks to the actual patch and sorts ten records by the text each reader saw. Eight concern the submission, none directly cover the minimal patch, and two concern the edited manuscript. The [timeline check](history/README.md) connects the digests in this tree to those versions.

## What can I verify?

| Result | Evidence and scope |
| --- | --- |
| Mathematical proof | [Paper and TeX](paper/README.md) with [the corrected estimate](paper/appendices/analytic_foundations.tex#L615). The argument includes the infinite-dimensional inverse and the physical feedback step. External specialist review remains open. |
| Finite computations | Run `python -B verification/check.py` to recompute the [interval bounds](verification/README.md) and compare both outputs byte for byte. |
| Lean 4.29.1 | [Five arithmetic checks](formal/README.md) on the finite data. The analytic argument and the full theorem have no Lean formalization. |
| Research process | [Owner decisions, agent roles and code](docs/contributions.md) trace one construction, a separate adversarial review and a revision. The replay runs offline. |

The private October record supports independent development before the first submission of [Wu and Yang](docs/comparison.md) on 23 December 2026. The [chronology](history/README.md) separates source dates, the December reading edition and public disclosure.
