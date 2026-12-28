# Single-wave scattering in Lean

**Theorem 1.1 remains open in Lean.** The target [`SingleWave.MainStatement`](Scattering/SFF/Geometry.lean) asks for two distinct obstacles with the same complex far field for a prescribed plane wave. [`Solves` and `Physical`](Scattering/SFF/Waves.lean) specify the equations, boundary values, radiation condition and uniqueness of the observed pattern.

[Mathematical guide](Scattering/README.md) · [中文进度](Scattering/checks/STATUS.zh.md) · [Source and verification records (ZIP)](snapshots/SFF-Lean-20261228-1203Z.zip) · [SHA-256](snapshots/SFF-Lean-20261228-1203Z.sha256)

## Where to start

| Question | Result |
| --- | --- |
| How do the two walls move to first order? | [`linear_walls`](Scattering/SFF/LinearWalls.lean) constructs analytic velocities for both walls. [`both_derivatives`](Scattering/SFF/ReducedDerivative.lean) differentiates the two residuals after solving one real projection on each surface. |
| What can the rings scatter? | [`physical_rings`](Scattering/SFF/RingScattering.lean) proves existence and far-field uniqueness for a finite array of disjoint coaxial solid tori at unit wave number with axial incidence. [`all_orders`](Scattering/checks/SourceOrders.lean) treats axial point sources and their derivatives. |
| Can both boundary traces vanish? | [`resonant_family`](Scattering/checks/WallFamily.lean) gives an exact correction for one family of auxiliary inputs. The surfaces stay spherical in that family. [`all_corrections`](Scattering/checks/ArrayCorrections.lean) handles finite axial corrections and the boundary condition on the tori. |
| What still needs proof? | For a general small input we need a convergent correction on both central surfaces. The [leading illumination](Scattering/illumination/BeamAssembly.lean) must also be matched by the moving array. The [return estimate](Scattering/SFF/ActualReturn.lean) still depends on that array. |

## Reproduce the scattering results

Use Lean 4.33.1 and the [pinned mathlib revision](Scattering/lake-manifest.json). Run from the repository root.

~~~sh
cd formal/Scattering
python3 -B checks/check_bundle.py
lake build SFF
lake env lean Audit.lean
lake env leanchecker -v SFF
lake env leanchecker -v --fresh SFF
~~~

The Python command verifies file hashes and recorded results. The Lake commands build the 288 core modules and replay their proofs. See the [build log](Scattering/checks/independent.log), [axiom report](Scattering/checks/axioms.log) and [fresh replay](Scattering/checks/Fresh.log).

### Check the full statement

Run each command separately from `formal/Scattering`. The first checks the core project. The second adds five illumination modules. The third checks all of those together with nine modules on axial sources and wall corrections.

~~~sh
lake env lean checks/ReleaseCheck.lean
python3 -B illumination/replay.py
python3 -B checks/replay_combined.py
~~~

All three end with a nonzero exit and `OPEN` at the final theorem check. The [combined run](Scattering/checks/combined.log) examined 5,140 declarations, including generated ones. The [checker](Scattering/checks/InspectCombined.lean) allows only `propext`, `Classical.choice` and `Quot.sound`. It checks the target against an independent expansion and finds no unconditional proof. [ClosedGoal.lean](Scattering/checks/ClosedGoal.lean) is a negative test showing the remaining inputs to three proof routes.

The ZIP preserves the original pre-upload snapshot. Its paths and branch metadata describe that snapshot. In this checkout the supplementary files live under `Scattering/illumination` and `Scattering/checks`.

## Five arithmetic checks in Lean 4.29.1

The interval programs produce decimal bounds. [FiniteData.lean](FiniteData.lean) asks what follows from those numbers. For example, if the residual and preconditioner norms obey the computed bounds, does the resulting inverse bound stay below 7.9?

### Run the arithmetic checks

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

The five declarations date from 25 December 2026. The argument connecting these numbers to an infinite-dimensional inverse is in [Appendix A](../edition/appendices/infinite_inverse.tex). The [Lean proof of the inverse estimate](Scattering/SFF/TrueInverse.lean) is part of the newer project above.

<details>
<summary>Earlier formal work on other questions</summary>

The [discovery snapshot](https://github.com/ddd99-debug/single-far-field-root/commit/7a0e1423a4ee468bb715884724e70793f1a06f0c) treats exponential polynomials and flat gaps. The nonvanishing result assumes a nonzero frequency and a nonzero last coefficient. Extension from an open set requires that set to be nonempty. The flat-gap argument uses a homogeneous leading term, a small remainder and a tangent condition.

The older project pinned Lean 4.33.1 and mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. The earlier Windows recovery did not complete the toolchain download. Those files were inspected separately and are outside the five checks above.

</details>
