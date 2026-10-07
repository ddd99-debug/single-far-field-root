# Physical sphere critical-circle test

Terminal verdict: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. History visibility: original problem and continuation
packet, selected current-physical-bridge source audit, and fresh lane work.
The intended model policy is Astra/ultra, inherited from the parent. No device-B
contact, control edit, installation, global verification, or formalization was
performed.

No exact physical sphere critical circle was found. The strongest exact
derivations and their complete proofs are in `EXACT_SERIES_AND_LIMIT.md`:

- The physical boundary derivative is
  `q=(-i/a^2) sum_(n>=0) (2n+1)i^n P_n(mu)/h_n^(1)(a)`.
- Positive-coefficient Hankel modulus identities give explicit infinite tails
  and first/second derivative bounds suitable for a future interval root test.
- If `0<a<=3/5`, then
  `|q| >= (5/sqrt(34)-75/104)/a > 0` at every angle.
- The full physical sphere field is a compact-`C^infinity` limit on punctured
  space of the same coefficient-one plane wave plus finite outgoing multipole
  sums. The limit vanishes on the sphere. Consequently, any independently
  proved finite-multipole prohibition on nodal surfaces needs an additional
  argument before passage to the full physical field. No finite-multipole
  rigidity theorem is asserted by this lane.

The fresh diagnostic computations were:

1. `scan.py`: 401,000 evaluations, radii `0.1:0.1:100`, and
   `mu=cos(j*pi/400)`, `j=0,...,400`. No grid-cell phase-winding candidate
   occurred. The smallest sampled `|g|`, where `g=a exp(ia)q`, was approximately
   `7.631812935426939e-4`, at `a=99.5`, `mu=0.9997224302180006`.
   This is not a zero-exclusion certificate on the sampled rectangle.
2. `highfreq.py`: 84,581 grid values at `a=100:5:1500` and pole-adapted
   `t=a theta=0:0.1:30`, plus 15 diagnostic Newton traces. Standard floating
   point became unreliable in the deep shadow. At `a=1500,t=8.8`, the float
   magnitude was `3.7912e-11`, while Arb plus the explicit full-series tail
   encloses the magnitude near `4.0136056896674987e-10`.
3. `certify_false_root.py`: a Newton trace at approximately
   `(a,mu)=(1199.9776067664136,0.9999981164471332)` reported a float residual
   `1.1625721906919997e-12`. Re-evaluation at the **exact same binary input
   rationals** with 10,176-bit Arb arithmetic through degree 2480 and tail
   less than `4.52e-449` gives

   ```text
   |g| = [1.35158665804143058518842114125e-9 +/- 2.11e-39].
   ```

   Zero is excluded at that point. The JSON also records the enclosure at
   the exact printed decimal coordinates. Neither enclosure excludes zeros
   in a neighborhood. A low floating-point residual is the concrete failed
   inference; no nearby exact root is claimed or disproved.

All numerical enclosures depend on the stated exact analytic tail theorem
and the installed Arb implementation. They are finite-point checks only.
The model-authored mathematics has not been checked by a native independent
proof verifier in this subtask.

## Reproduction

From the workspace root, execute these commands in order, using the existing
Python interpreter. Its flint package is already installed; numpy, scipy, and
mpmath are unavailable. No package changes are required.

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/main/continuation_001/sphere_test/scan.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/main/continuation_001/sphere_test/highfreq.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/main/continuation_001/sphere_test/certify_false_root.py
```

The scripts write diagnostic JSON files beside their sources. The actual run
outputs are `scan_raw.log`, `highfreq_raw.log`, and `false_root_raw.log`.
Elapsed-time fields vary on repetition. The float scans do not have rigorous
tail/error bounds attached; only the explicitly labeled Arb evaluations do.

An initial availability check returned `ModuleNotFoundError: No module named
'scipy'`; execution therefore used the standard library and installed flint.
During exact-binary replay, the initial helper could not parse a rational
string for its truncation-size estimate (`ValueError: could not convert string
to float: '5277557326841953/4398046511104'`). This was repaired using the
standard-library `Fraction` parser, and the replay then completed. These were
runtime/tooling issues, not mathematical evidence against a sphere zero.

## Sources and applicability

The native theorem search was called for sphere boundary nonvanishing and
for compact smooth convergence of its partial-wave expansion. It returned
unrelated scattering, wave-on-cones, and finite-element results. None was used
as a theorem. Exact identities were checked against the primary NIST DLMF
pages 10.49, 10.50, 10.54, and 10.60. Their complete applicable statements,
definitions, and exact identifiers are included in the derivation file.
The selected historical source audit was used only to identify the unfilled
physical bridge, never to infer mathematical impossibility.

## Scope and one first open arrow

The first open arrow is:

**Physical coefficient-one sphere constraints at `a>3/5` => no simultaneous
real/imaginary normal-derivative zero for `-1<mu<1`.**

This implication remains unproved and unrefuted. The original fixed-incidence
inverse problem for arbitrary smooth obstacles remains unresolved; this work
does not promote a route-local observation into either original alternative.
