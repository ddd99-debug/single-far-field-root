# Exact spherical radiation boundary as a complete-inverse diagnostic

ADVICE_ONLY · sub67 · retrieved 2026-10-23 UTC.

**Primary source and exact reading.** NIST DLMF live equations [10.19.1–2](https://dlmf.nist.gov/10.19), [10.47.5](https://dlmf.nist.gov/10.47.E5), [10.50.1](https://dlmf.nist.gov/10.50.E1), and [10.51.2](https://dlmf.nist.gov/10.51.E2). These cover fixed-argument large-order Bessel asymptotics, the spherical Hankel definition, the spherical Wronskian and derivative recurrence. This is an online reference, not a newly downloaded paper. No claim to have checked every DLMF erratum or the proofs of its reference formulas.

**Concrete transfer idea — not a verified lemma.** On the already available sphere `R=45/k`, the outgoing Helmholtz DtN eigenvalue at spherical degree l is `t_l=k h_l^(1)'(kR)/h_l^(1)(kR)`. The cited identities give the candidate exact imaginary-part formula

`Im t_l = 1/[k R² |h_l^(1)(kR)|²]`.

For fixed `kR=45`, the large-order formulas therefore suggest a superfactorially small imaginary part and real part asymptotic to `-(l+1)/R`. An azimuth M sector includes all spherical degrees `l≥|M|`, not a single degree. Uniform weighted bounds for this entire tail have to be proved.

The meridional operator inside this sphere is

`-∂ρ² - ρ⁻¹∂ρ - ∂z² + M²/ρ² - k²`.

For large M, its positive centrifugal term, together with the negative real DtN eigenvalues, is a concrete route to coercivity of the COMPLETE truncated B and C problems. An inverse identity can then compare the outgoing inverse with the real-DtN comparison inverse. Actual source distributions, trace orders and all observation derivatives still need estimates. Exterior spherical extension must also retain the full FF4 term.

This approach addresses the inverse-amplification gap left by a free-kernel argument. It does not establish the real covariance's lower bound: coercivity is not positivity of a cross-kernel, and the comparison DtN condition is nonlocal. The decisive remaining estimate is the source-specific noncancellation of the full `M-4,M,M+4` contribution in the unchanged norm. No mathematical computation was run.
