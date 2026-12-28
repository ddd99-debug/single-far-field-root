# Single-wave scattering in Lean 4

**Theorem 1.1 is open in Lean.** The [manuscript](https://github.com/ddd99-debug/single-far-field-root/tree/46f6765f2564d9e35ea77f3f41f4abbcfcaff7a8/paper) asks for two distinct obstacles with the same far field for one prescribed unit plane wave. The obstacles share a finite family of disjoint solid tori. One central component lies strictly inside the other. Each obstacle has a connected exterior.

The exact target is [`SingleWave.MainStatement`](SFF/Geometry.lean). [`Solves`](SFF/Waves.lean) includes the Helmholtz equation on the obstacle's own exterior, the zero total trace, uniform Sommerfeld radiation and the far-field expansion. `Physical` requires existence and uniqueness of the measured pattern.

~~~lean
SingleWave.from_construction : SingleWave.Construction → SingleWave.MainStatement
~~~

This implication uses a proved [flux identity](SFF/GreenProof.lean) and a proved [continuation theorem](SFF/Continuation.lean). The missing input is an instance of [`Construction`](SFF/Target.lean) for the nonlinear physical problem.

## The linear result

[`Seed.linear_walls`](SFF/LinearWalls.lean) gives a parameter $0.08 < u < 0.09$, a real phase and two entire angular velocities, real on the real axis. The inner velocity satisfies every row of the linearized equation. The outer trace identity holds on the whole angular interval. [`Seed.augmented_equivalence`](SFF/RealControls.lean) provides a continuous linear isomorphism on the weighted coefficient space at each positive width with both real controls.

| Step | Result |
| --- | --- |
| [Resonance](SFF/Resonance.lean) and [seed](SFF/Seed.lean) | Exactly degrees 0 and 3 resonate at the two radii. The seed has two zero surfaces with nonvanishing radial derivatives. |
| [Tail](SFF/TailStep.lean) and [shifted operator](SFF/TrueInverse.lean) | For every $u\in[0.08,0.09]$, all divisors are nonzero and the inverse on bounded sequences has norm at most 7.9. The 32 head rows use 41 input columns. The tail estimate includes both directions of the band. |
| [Error propagation](SFF/Deviation.lean), [actual columns](SFF/TrialProof.lean) and [signs](SFF/Signs.lean) | The true compatibility determinant exceeds 52,000 at $2/25$ and is below −40,000 at $9/100$. A maximum principle propagates the error of four trial columns. [Continuity](SFF/MatrixFamily.lean) gives a zero in the open interval. |
| [Hilbert space](SFF/Isomorphism.lean) and [change of width](SFF/WidthChange.lean) | A cutoff estimate transfers the bounded inverse to squared weights $e^{2\sigma n}/\sqrt{n+1}$. Removing the row divisors gains $\log(1/\bar q)$ in analytic width. |
| [Inner](SFF/Velocity.lean) and [outer](SFF/Outer.lean) velocities | The inner coefficients have factorial decay. Taking a real combination of the trace coefficients eliminates the outer polynomial denominator. [Legendre summation](SFF/LegendreReadout.lean) handles the low rows explicitly. |

The sign proof uses coarser intervals than the historical certificate. [`Inputs.lean`](SFF/Inputs.lean) retains the separate arithmetic implications for the published decimals. The actual signs follow from kernel-checked integer interval operations, the infinite series and tail estimates. Python generates trial data. Lean checks those data with `decide +kernel`.

## From linearization to scattering

* [Continuation](SFF/Continuation.lean) handles the product of a finite-dimensional ball and the annulus. [Projected roots](SFF/Joint.lean) and [compactness](SFF/Return.lean) then give a full simultaneous root for data satisfying the stated estimates.
* [Iteration](SFF/Iteration.lean) derives continuity and a quadratic remainder for the controls from one-step estimates. [Assembly](SFF/Endpoint.lean) joins the fields at a simultaneous root. [Scaling](SFF/Rescale.lean) handles arbitrary positive wave number and direction. [Flux](SFF/Flux.lean) identifies the far-field pattern for every solution.

### Recovering the field from an imaginary sphere

For a regular axisymmetric solution of the [spherical equation](SFF/RadialProjection.lean) with holomorphic radial variable on $|z|<6L$, [unique_expansion](SFF/RealReadout.lean) computes the scaled coefficients from the trace at $z=4iL$ and recovers the field on the full real ball of radius $L$, including the origin. The proof uses [differentiation and integration by parts](SFF/AngularEquation.lean), [regular radial solutions](SFF/RadialSolve.lean), [Legendre orthogonality](SFF/ZonalNorm.lean) and [uniqueness of continuous functions from their moments](SFF/AngularUnique.lean). [Continuity of the coefficients](SFF/AngularRecovery.lean) and [weighted tail bounds](SFF/Projection.lean) give the compact return used in the construction.

### Finite arrays

* At $k=1$, $h=1/512$, the [disk series](SFF/DiskSeries.lean) includes the finite singular sum, logarithm and full digamma series. The [zero-order quotient](SFF/DiskCoefficient.lean) has modulus at least $1/96$. The summed nonzero orders have modulus strictly below $1/96$ for every angle. Hence the specified Fourier expression for the leading coefficient is nonzero for every interior angle.
* The [derivative](SFF/DiskDerivative.lean) and [multiplier bound](SFF/DiskMultiplier.lean) give a unique solution of the mode equations on absolutely summable data at coupling 1. The continuous-function result [Symbol.invertible](SFF/DiskFredholm.lean) requires compactness of the integral part and its multiplier identity.
* [Phase selection](SFF/BeamPlan.lean) and [geometry](SFF/BeamGeometry.lean) give separated tori at all sufficiently large finite scales for a fixed nonempty finite angle list. Each distance has a distinct leading factor and bounded offset. The leading coefficients are exact. [Analyticity](SFF/TubeWall.lean) and [connectedness](SFF/Admissibility.lean) hold under the stated shape conditions.
* For [finite products](SFF/DiskArray.lean) the [Neumann series](SFF/ManyBodyInverse.lean) treats all interactions under the stated operator perturbation bound. [Layer.exterior](SFF/Layer.lean) derives the boundary condition from the jump formula. [Realization.device](SFF/Realization.lean) transfers the pre-inversion estimates to the two local fields and the coefficient return.

### Scattering by solid tori

[physical_rings](SFF/RingScattering.lean) proves existence of a radiating solution and uniqueness of the observed pattern for every finite, separated array of coaxial solid tori at unit wave number with axial incidence. There is no central component in this result.

~~~lean
∀ C : SingleWave.Body, SingleWave.Rings SingleWave.axis C →
  ∃ f, SingleWave.Physical 1 SingleWave.axis C f
~~~

The proof starts with the [three-dimensional kernel](SFF/CombinedKernel.lean) and the [surface parametrization](SFF/TorusBoundary.lean). The integral part of the full [boundary matrix](SFF/MatrixKernel.lean) is compact. The [exterior jump](SFF/TorusJump.lean) contributes half the density. The resulting [outgoing field](SFF/ArrayWave.lean) has the required Helmholtz, trace, radiation and far-field properties.

The key question is which traces occur. The space of [attainable traces](SFF/Attainable.lean) contains the range of the combined-field equation. [Duality](SFF/DualFar.lean) puts the incident trace in that space without assuming invertibility of the boundary matrix. [Axial sources](SFF/AxisSources.lean) and their derivatives yield the seed and control loads. A [bounded linear selection](SFF/StableResponse.lean) works on every compact subset of the exterior. The [same solver](SFF/BoundedArray.lean) handles linear combinations of the specified loads and continuous limits under uniform approximation on the boundary.

### The two central surfaces

[Two spheres](SFF/DoubleSphere.lean) give exact zero traces under the auxiliary illumination. For a small perturbation in the scaled coefficient space, [iteration](SFF/ProjectedRoot.lean) solves one real projection of the complex boundary condition on both walls. The error in each height is at most $2^{-n}/4$ after $n$ steps, uniformly in direction. The [surfaces](SFF/GraphDevice.lean) are analytic and meet the geometric requirements. The outgoing seed is held fixed in this iteration.

[The trace formula](SFF/FreeTrace.lean) identifies the remaining scalar function on each surface. The joint map into two spaces of continuous functions has a [Fréchet derivative at zero](SFF/ReducedDerivative.lean) with a [uniform quadratic remainder](SFF/ResidualTaylor.lean). For a prescribed plane wave, the [actual superposition](SFF/CoupledResidual.lean) solves the exterior equations and cancels the total field on the tori. The [two remaining complex traces](SFF/TwoObstacles.lean) include the error between the physical illumination and the auxiliary load.

### What remains

* The central construction must also vary the outgoing field and solve both full traces with the same controls. The convergence above does not supply [Newton.Iterates](SFF/Iteration.lean) for that problem.
* The [secondary load](SFF/LoadDecay.lean) from the seed and bounded controls is at most $A/R$ on every ring in the moving array. For the [returned field](SFF/ActualReturn.lean) the bound is $M(R,z)A/R$. The constant $M$ depends on the array. Its growth, the primary illumination error, continuous dependence on the moving geometry and bounds on the complex ball remain open. The fixed-array theorem alone does not supply [Realization](SFF/Realization.lean).

[SingleWave.from_finite](SFF/FiniteDevice.lean) and [Deform.at_zero](SFF/TwoObstacles.lean) both require additional inputs. Neither gives a closed proof of Theorem 1.1.

## Reproduce

Use the [pinned Lean toolchain](lean-toolchain) and [Lake manifest](lake-manifest.json) in this directory. The older arithmetic project in the parent directory has its own Lean version.

~~~sh
lake build SFF
lake env lean Audit.lean
lake env leanchecker -v SFF
lake env leanchecker -v --fresh SFF
python3 -B boxes.py
python3 -B start32.py
python3 -B finite.py
python3 -B endpoints.py
~~~

[Audit.lean](Audit.lean) prints the key types and checks every declaration in the imported SFF modules. It rejects unsafe declarations, project axioms and dependencies beyond `propext`, `Classical.choice` and `Quot.sound`. It also reports the number of declarations with the literal target type. The decisive test for closure is a kernel-checked proof term of type `SingleWave.MainStatement` with no remaining inputs.
