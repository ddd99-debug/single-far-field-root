# Recomputing the shell calculation

The construction starts with a spherical shell that resonates in degrees 0 and 3. We need to rule out other resonances and invert a system that couples these modes to the rest. Two short programs compute the finite bounds used in [Appendix A](../edition/main.pdf#page=11).

From the repository root, use CPython 3.12 with the standard library.

~~~sh
python -B verification/check.py
~~~

The [runner](check.py) copies the two programs into a temporary directory, runs each with assertions enabled and compares the results with the saved JSON files. The checked Windows build used Python 3.12.14. A change in line endings is reported separately.

| Output | Expected result | Where it enters the proof |
| --- | --- | --- |
| [Seed computation](programs/seed_interval.py) · [data](expected/CERT.json) | Determinant signs `+ + −` at $0,0.08,0.09$. The residual bound is below $0.288140$. | [Proposition E.1](../edition/main.pdf#page=44) and the inverse bound in [Proposition A.6](../edition/main.pdf#page=15) |
| [Radial computation](programs/radial_replay.py) · [data](expected/radial_replay.json) | Signs `+ + − − −` at degrees $1,2,4,5,6$, with $b^2<49$. | For degrees at least 7 the energy estimate excludes all remaining resonances. |

## How the enclosures work

The programs use 100-digit decimal arithmetic with rounding towards the lower and upper endpoints. Square roots are enclosed by neighbouring decimal values. An alternating series with 200 terms gives rational endpoints for the arctangents in Machin’s formula.

The trigonometric series use a remainder bound of $8^{402}/402!$ on the radial interval. A geometric majorant bounds the rest of the regular spherical series. The irregular values follow from a three-term recurrence.

For the matrix calculation a midpoint inverse supplies a candidate preconditioner. Directed products then bound the residual throughout the parameter interval, including the columns that couple to higher modes. [Lemma A.5](../edition/main.pdf#page=14) supplies the analytic estimate for the remaining rows.

## Which parts still require mathematical reading?

The [five arithmetic lemmas](../formal/FiniteData.lean) check implications of the reported numbers. The [scattering project](../formal/README.md) covers the linearized equations and parts of the three-dimensional construction. To follow the steps still open in Lean, start with these three passages.

- [Lemma B.11](../edition/main.pdf#page=25) differentiates the boundary operator and its input. The [erratum](../paper/erratum.md) explains the regularity needed here.
- [Appendix C](../edition/main.pdf#page=33) treats scattering among all the tori. The programs above do not compute the final arrangement of the rings.
- [Proposition D.4](../edition/main.pdf#page=43) obtains a joint zero. [Proposition 3.5](../edition/main.pdf#page=9) checks the boundary conditions for the original plane wave.

<details>
<summary>Program versions and reference files</summary>

The original seed block contained 9,249 bytes. Its export omitted one final LF. The portable version adds a guard on the Windows output path. The radial program is unchanged. [Appendix E](../edition/appendices/certificate.tex) lists the input hashes. Run the wrapper above to keep output away from the sources.

| Reference output | SHA-256 on the Windows build |
| --- | --- |
| `CERT.json` | `0dbadaf54a48a6a4a174cf1b17858734b97ad4ef00f11a09c8b02b6c4db5393d` |
| `radial_replay.json` | `a54dfa7d97715c4a62e2e0e62ecb190178b20873d8f828cb039dbdfa7d2799c5` |

</details>

[Proof guide](../docs/construction.md) · [Review history](../docs/revision.md) · [Home](../README.md)
