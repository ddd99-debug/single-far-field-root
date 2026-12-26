# Five arithmetic checks in Lean

The interval programs produce decimal bounds. [FiniteData.lean](FiniteData.lean) asks what follows from those numbers. For example, if the residual and preconditioner norms obey the computed bounds, does the resulting inverse bound stay below 7.9?

## Run the checks

Use Python 3.12 and Lean 4.29.1 with its bundled Std library. Run the following from the repository root.

~~~sh
python -B verification/check.py
python -B formal/bind.py
cd formal
lean -j1 FiniteData.lean
~~~

[The Python translator](bind.py) reads the decimal strings as exact rationals, clears positive denominators and compares the regenerated statements with the Lean file. Lean checks the resulting integer inequalities. The interval programs and the translation run outside the Lean kernel.

| Declaration | What it proves |
| --- | --- |
| `inverseData` | For the reported bounds $q,p$, we have $q<0.288140$, $p<5.623$, $q<1$ and $p/(1-q)<7.9$. |
| `residualScale` | The cross-multiplied estimate holds for any smaller nonnegative bounds expressed in millionths. |
| `zero`, `left`, `right` | At each of the three parameter values the determinant endpoints are ordered and lie inside the integer bounds in [Proposition E.1](../edition/main.pdf#page=44). |

The [axiom output](axioms.txt) lists no dependencies for the four closed numerical statements. The general lemma on natural numbers uses `propext` and `Quot.sound`. There are no admitted goals or custom axioms.

The five declarations date from 25 December 2026. The argument connecting these numbers to an infinite-dimensional inverse is in [Appendix A](../edition/appendices/infinite_inverse.tex). The full scattering theorem remains unformalized.

<details>
<summary>Earlier formal work on other questions</summary>

The [discovery snapshot](https://github.com/ddd99-debug/single-far-field-root/commit/7a0e1423a4ee468bb715884724e70793f1a06f0c) treats exponential polynomials and flat gaps. The nonvanishing result assumes a nonzero frequency and a nonzero last coefficient. Extension from an open set requires that set to be nonempty. The flat-gap argument uses a homogeneous leading term, a small remainder and a tangent condition.

The older project pinned Lean 4.33.1 and mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. The earlier Windows recovery did not complete the toolchain download. Those files were inspected separately and are outside the five checks above.

</details>
