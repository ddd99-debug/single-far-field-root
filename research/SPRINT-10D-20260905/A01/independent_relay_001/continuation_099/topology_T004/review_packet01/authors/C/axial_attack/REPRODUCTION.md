# Reproducing the bounded axial diagnostic

These runs are UNCERTIFIED_DIAGNOSTIC and do not prove a physical residual bound or collision. The exact selected geometry is independently excluded by C033; do not treat rerunning this arithmetic as an authorized continuation.

The calculations were executed in the existing functions.exec V8 runtime by evaluating the saved pure JavaScript source and calling mfsAxial. No package was installed. The arithmetic is deterministic apart from implementation-level floating-point differences. The saved source and result arrays are the primary computational artifacts.

Run configurations, all with R=4, a=1, c=0.5, tol=1e-11:

| Saved result | n | nq | shrink |
|---|---:|---:|---:|
| run_001_n32.json | 32 | 256 | 0.8 |
| run_002_n64.json | 64 | 512 | 0.8 |
| run_003_n96.json | 96 | 1024 | 0.92 |
| run_004_n144.json | 144 | 1024 | 0.96 |

In a JavaScript runtime load mfs_diagnostic.js, then call mfsAxial with the exact parameters. For example:
```javascript
mfsAxial({R:4,a:1,c:0.5,n:144,nq:1024,shrink:0.96,tol:1e-11});
```
Load parity_diagnostic.js and call parityDiagnostic(result) for its algebraic decomposition. The optional run_repro.js driver uses only existing Node built-ins, writes to stdout, and does not overwrite any saved result. Availability of Node was not probed and no installation is requested. Running the driver is a reader option, not work pending for this role.

Physical conventions: X=kx, p=exp(iZ), only the scattered ring fields outgoing. The Green kernel is exp(i distance)/(4pi distance). The saved far-field amplitude uses the coefficient of exp(ir)/(4pi r); under this convention it reports k times the physical far-field amplitude. For a convention using exp(ir)/r, divide the saved amplitude by 4pi. Source densities are least-squares coefficients fixed by the actual boundary equation, not adjustable physical loads.

Each saved result contains parameters, all interior ring locations, both coefficient arrays, fitted and held-out boundary error summaries, QR diagnostics, the 121 far-field sample rows, 41 exposed target-wall sample rows, and selected true hidden-fluid values. Individual fit/holdout wall values were not all serialized; their nodes and values are reproducible from the deterministic code. The earlier broad phrase "all sampled locations" should be read with this distinction.

The code uses 2n+2 fit points and 6n+3 disjoint holdout points. Source placement changes between some runs, so these are not a convergence/error estimator. QR diagonal ratio is not a condition number. No interval arithmetic, quadrature bound, meridional tail bound or PDE error amplification is provided. Stable far-field digits do not certify actual wall matching.

The last saved holdout maxima are approximately 0.06972888166796455 and 0.01461703956314778. Its sampled far-field difference rms is about 48.89882279 in the saved convention. The parity check tests algebra only. qr_arithmetic_check.json records a separate manufactured QR arithmetic check, not a scattering certificate.

Raw returned theorem/web search records that were saved are under ../logs/. The native tool transcript contains additional retrieval/probe calls; this directory is not claimed to be a complete export of that transcript. No reviewer or verifier was requested.

