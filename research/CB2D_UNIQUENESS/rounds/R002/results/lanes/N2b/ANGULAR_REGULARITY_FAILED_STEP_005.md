# N2b: why finite compatibility dimension does not regularize the incident point mass

RH_MODE=RETHLAS_ONLY. This is an exact stress test of an intermediate
functional implication considered after the mixed-end calculation stalled.
It is not an obstacle construction, an auxiliary-illumination project, or
a new source-specific exclusion. No claim about a physical far-field
operator is made.

## Proposed step

A possible different route would place the original coefficient-one
incident angular point mass in a finite-dimensional compatibility space
associated with an annular Dirichlet eigenspace. The tempting next step is
to conclude that the angular point mass cannot belong to that space because
the relevant operator has a smooth or analytic kernel.

That next step is false without an additional actual-source regularity
theorem. Even positivity, self-adjointness, an analytic kernel, and the usual
simultaneous antipodal symmetry do not prove it.

## Exact stress test

Work only in the abstract distribution space on the circle, with coordinate
theta modulo 2pi. Fix alpha and put f(theta)=sin(theta-alpha). Define

    E exp(in theta)=exp(-n^2)exp(in theta),
    K=M_f E M_f,

where M_f means multiplication by f. The Fourier series of E has a real,
even, entire periodic convolution kernel. Therefore K has a real analytic
kernel

    K(theta,beta)=f(theta) h(theta-beta) f(beta).

On L2 the operator K is positive and self-adjoint, since

    <g,Kg>=sum_n exp(-n^2) |(f g)_n|^2 >=0

with the harmless Fourier normalization chosen consistently. Its kernel is
symmetric and satisfies

    K(theta+pi,beta+pi)=K(theta,beta),
    K(theta,beta)=K(beta+pi,theta+pi).

Nevertheless its kernel on distributions is exactly

    ker_{D'} K = span{delta_alpha, delta_{alpha+pi}}.       (1)

To prove (1), let Kg=0. The function v=E(fg) is analytic, because the Fourier
coefficients of fg have polynomial growth whereas exp(-n^2) decays faster
than every exponential. The equation f v=0 shows v=0 on the open complement
of the two zeros of f, hence v=0 everywhere. Each Fourier multiplier of E
is nonzero, so fg=0 as a distribution. A distribution killed by a smooth
function with these two simple zeros is a linear combination of their
point masses: locally divide f by the coordinate at the zero, and use
x delta^{(j)}=-j delta^{(j-1)}. Conversely both displayed point masses are
annihilated by f and hence by K. This proves (1).

In particular the distributional kernel is finite dimensional and contains
the exact angular type of a single plane wave. Its L2 kernel is zero.
Regularity of the integral kernel and finite-dimensionality of its nullspace
cannot bridge this distinction.

## First unsupported line and relation to the global task

The missing source-specific line would be a theorem that the actual nested
obstacle compatibility kernel, when defined on distributions, contains only
smooth angular densities. The construction above neither proves nor
disproves that stronger statement. It shows why it cannot be inferred from
the annular eigenspace dimension and the regularity/symmetries of a far-field
kernel alone. Proving the stronger statement would itself be a substantial
new actual-source result; no derivation of it was obtained here.

This is therefore a recorded failed step, not an executable new input for
the current logarithm-cover endpoint route. It does not replace the original
plane wave, use a surrogate theorem as the target, or claim a physical
counterexample. The first open arrow for the N2b endpoint work remains the
mixed/off-diagonal source compatibility obstruction stated in RESULT.md.

## Retrieval, dependencies and reproducibility

The native search for nested obstacles, annular eigenspaces and incident
distribution regularity is preserved without alteration in
logs/native_search_005.json. It supplied no applicable theorem; no returned
paper result is imported. Reproduce the calculation by taking Fourier
coefficients of E and using the simple zeros of f. No numerical calculation
or whole-problem verifier was used.

Terminal verdict: CHECKPOINT
