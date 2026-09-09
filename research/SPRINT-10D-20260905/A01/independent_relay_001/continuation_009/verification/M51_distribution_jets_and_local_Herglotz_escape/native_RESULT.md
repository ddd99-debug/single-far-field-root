# Independent verification result

Run: `20260908T235125Z_4fa7530484c6`  
RH_MODE: `AUDIT_RH`  
Mathematical-role policy: inherited `gpt-6-astra / ultra`.  
Allowed history: the supplied statement and proof packet, primary literature, and this isolated verification workspace. Previous author or verifier verdicts are not premises.

Terminal verdict: **PROVED**, restricted to the five submitted items and the two supplied M47 polynomial incident paths. The required verification JSON uses `verdict: "correct"`.

## Statement and hypotheses

For fixed real k>0, real-sphere distribution extensions are exactly the tempered global smooth Helmholtz solutions. Any entire Helmholtz field admitting finite regular-wave approximation in the local smooth topology can be realized as half the second jet of a smooth local-field curve that is distribution-Herglotz at every parameter. If the jet is outside that class, a strong-distribution second derivative and a uniform finite-order bound for normalized correction densities are impossible. The supplied complex-direction exponential realizes this escape. At the exact auxiliary M47 dipole base, the supplied real graph coefficients and the constructed incident path yield actual full complex far-field difference O(epsilon^3) in each fixed observation C^m norm.

The approximation hypothesis in the general interpolation statement is retained. The M47 application uses precisely the supplied first-order field, real f_R, real g_R, first two positive j1 roots, and entire v2. Neither temperedness nor non-temperedness of that particular v2 is assumed.

## Ordered main-proof checks

1. **Fourier representation.** Finite distribution order gives the polynomial-exponential bound and holomorphy of E_k. The Fourier equation gT=0 first confines the support to |xi|=k. Since dg is nonzero there, the displayed collar division proves annihilation of all tests whose restriction vanishes. This excludes every normal derivative of a surface distribution. The continuous collar extension, Fourier inversion factor, and injectivity are correct.
2. **Finite waves.** The complex-linear Funk-Hecke formula has the correct plus-sign phase without conjugating the harmonic in the displayed integral. The solid-harmonic integral formula and full Bessel power series give normal convergence on each complex ball for geometric coefficients, including the origin. Fixed-order derivatives follow on a larger ball.
3. **Dyadic interpolation.** The denominator is positive and uniformly bounded below on a rescaled dyadic interval. Only finitely many indices are active away from zero. Their derivative bounds cost only fixed powers of |epsilon|^-1. The error 2^-n^2 beats every such power, simultaneously for each fixed parameter order, spatial order, and compact. Difference quotients give the claimed Frechet-smooth extension and flat remainder. Pointwise membership is checked also at epsilon=0.
4. **Distribution topology.** The exponential tests and their spatial derivatives form bounded subsets of C-infinity(S2), proving continuity from strong D'. A twice differentiable representing density curve would represent 2v. A common finite-order bound would instead give a weak-star subsequential limit in the dual of separable C^M(S2), again representing v. Both contradict the stated non-Herglotz hypothesis.
5. **Explicit escape.** The direction (sqrt(2),0,i) has bilinear square one. The exponential solves Helmholtz globally and has exponential growth along the negative z-axis, contradicting the polynomial growth already proved for tempered Helmholtz fields. Its Legendre terms are regular spherical harmonics by the Legendre differential equation, and their factorial decay supplies the required approximation with all derivatives.
6. **Scattering transfer.** This main-proof step was first recorded with its forward dependencies pending. The complete independent checks below close them. Flat incident differences have flat fixed-sphere Cauchy data; a uniformly bounded physical inverse and the smooth far-field kernel preserve their flatness.

## M47 dependency reconstruction

The exact first-order commutator reduction was checked by subtracting residual rows, including the zero and one rows recovered by the limiting residual. The finite inverse alone is insufficient; the omitted finite-to-tail entries and every infinite tail row are controlled by the supplied analytic estimates. Their Neumann bound proves the full operator inverse on ell-infinity. Its row estimate gives factorial angular decay for S, Y, BY, and X after increasing a geometric constant.

All three quadratic azimuthal sectors (-1,1,3) are retained. Products of the complete amplitudes have finite exponential type. Taylor approximation by restricted polynomials of degree below l proves the factorial harmonic bound for the full load, rather than merely for a truncation. The exact weighted flux makes delta_plus real. The polynomial h_a is real and gives the required 4/5 projection in the bar(Psi) channel, including both poles.

The positive Hankel-square polynomial proves strict transfer-phase signs for every angular degree. Only degree one resonates; degree zero is excluded by root spacing. The normalized J_l and U_l limits were independently reconstructed from the complete power series. For U, the omitted lower integration interval, the singular-series tail m>l, and the added integrated tail m>l are all bounded; none is discarded. The eventual [1/2,2] bounds give

`Delta_l >= (b/a)^l / [8 a (2l+1)]`.

Cramer's formulas then give geometric regular coefficients A and factorial-squared decay for B. The decomposition `(A+iB)j-iB h = A j+B y` has the correct sign. The regular sum converges normally throughout C3 and solves Helmholtz at the origin. The outgoing sum is identified with the spherical Poisson solution of its smooth trace; no nonuniform large-radius interchange is used.

## Actual physical fields and both polynomial paths

The exact fixed-sphere DtN multipliers have nonpositive real part and strictly positive imaginary part. The augmented form is coercive, the removed mass map is compact, and the kernel is zero. A Neumann series therefore gives one uniformly bounded smooth inverse on a small parameter interval. The rough-trace Poisson estimate permits gluing across the artificial sphere, so ordinary interior regularity applies there. Dirichlet regularity on the fixed inner collar gives the strong Taylor expansion.

The coefficient convention includes the factor f^2/2. The incident interpolation changes the real graph reconstruction to `g=h+f+f^2/R`. Outgoing Dirichlet uniqueness identifies the constructed first and second coefficients with the genuine physical derivatives separately for both obstacles.

For the quadratic incident path, the incident Taylor remainder is zero. For the endpoint-preserving cubic path, it is `-epsilon^3 v2`. The curved-right-hand-side supplement correctly retains that term in the outer boundary condition and exterior extension. Both paths therefore have genuine O(epsilon^3) scattered remainders in every fixed C^m observation norm.

For the dyadic incident change delta I, choose a fixed ball B containing the enclosing sphere S. The proof gives uniformly in sufficiently small epsilon

`||F_deltaI||_(X*) <= C ||delta I||_(C^1(B))`,

and hence

`||delta far field||_(C^m(S2)) <= C_m ||delta I||_(C^1(B))`.

The right side is flat to every power. This closes the actual scattering application without any density-norm bound. Smallness of epsilon preserves positive, smooth, strictly nested radial graphs.

## Computation and primary references

The exact supplied `certify_complex_dipole.py` was replayed at 768 bits with the prescribed installed interpreter, with assertions enabled. It returned PASS for both 64-by-64 blocks, the root enclosures, and all certificate constants. The raw source, output, and log are in `algebra/`. The full infinite inverse is justified by the written tail argument checked above, not by the finite PASS status.

Required arXiv theorem searches preceded primary web checks. [Kirsch's primary paper, printed pp. 83-87](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) matches the derivative boundary condition and fixed-domain convergence used here. The extension to varying incidence and smooth observation topology is proved in the supplied supplements. The real-positive-radius specialization of the [DLMF Hankel-square identity](https://dlmf.nist.gov/10.49.E18), [Wronskian](https://dlmf.nist.gov/10.50.E1), [derivative recurrence](https://dlmf.nist.gov/10.51.E2), and [complete power series](https://dlmf.nist.gov/10.53) matches the packet's formulas. The background [sphere-distribution extension paper](https://arxiv.org/pdf/2004.01508) was also checked; its Fourier sign differs by antipodal pushforward and it is not a premise of Claim A.

One initial representative-string comparison contained an auditor transcription error. Direct comparison with the submitted prompt resolved it. The initial failed comparison is preserved, and it is not a defect of the supplied certificate or mathematical proof.

## Scope limitations and first unsupported line

No critical error or genuine gap was found in the stated scope. There is no first unsupported line within the five-item theorem or either M47 polynomial-path result.

The supplied M39 text is used for its physical argument and supplements, not its unrelated paired-block sufficiency. The supplied M45 text is used for its complete normalized Bessel limits, not its unrelated reflected-sector or conditional Watson claims. These exclusions are the user's explicit dependency boundary.

This audit establishes neither exact data equality at a nonzero parameter nor graph admissibility up to parameter one. It does not claim that the M47 v2 is non-tempered. It does not promote the original fixed coefficient-one plane problem, whose status is unchanged. No control state, branch, Goal, frozen source, or other workspace was modified.

## Reproduction and records

From this verification workspace, use the existing interpreter only:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T235125Z_4fa7530484c6/algebra/certify_complex_dipole.py' --output 'results/20260908T235125Z_4fa7530484c6/algebra/certificate_replay_new.json'
```

Choose a fresh destination to preserve the recorded replay. `algebra/algebra_audit.json` and `physical/physical_audit.json` contain detailed independent statement checks. The run's memory channels retain main-proof checks, reference checks, resolutions, and the final report. `DEPENDENCY_GRAPH.mmd` records the complete carrying graph. `CHECKSUMS.sha256` covers stable output artifacts and the supplied prompt; it excludes the live harness log and the checksum file itself.
