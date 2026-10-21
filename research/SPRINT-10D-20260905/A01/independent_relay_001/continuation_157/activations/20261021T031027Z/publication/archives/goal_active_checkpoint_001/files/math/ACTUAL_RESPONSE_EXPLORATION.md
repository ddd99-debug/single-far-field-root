# Actual original-parameter response exploration

Every numerical result in this document is explicitly a floating diagnostic,
unless identified as an exact input or exact arithmetic certificate. No sampled
maximum is used as a continuous residual bound. All computations used the
designated bundled Python and existing numpy; the WindowsApps alias was not used.

## Frozen physical target and observation

The geometry is always K={sum(x_j^4+x_j^2)<1}, incidence coefficient one,
d=e1. The original box is rho in[19/25,77/100], k in[16,65/4]. Initial fits
were at rho0=153/200,k0=129/8,kappa0=19737/1600. An exploratory six-axis
comparison selected and froze x0=r_*e2 before the continuous certification.
This is a point of the original outer boundary; its scaled evaluation is
U_K(x0/rho;kappa,e1). The observation was never moved for later fits.

## Centre fits

explore_mfs.py and its raw JSON/NPZ outputs preserve the actual finite fits.
Sources are inside K; every candidate is an exact outgoing finite-source
Helmholtz field once its stored coefficients and positions are interpreted
as exact dyadics. Fitting does not prove that its boundary residual is small.

| source count; source radial factor | sampled boundary max | sampled tangential max | coefficient l1 |
|---|---:|---:|---:|
|400; .65|.0488901|.886349|about7087|
|900; .65|.00245805|.0727133|about52389|
|1600; .65|.000193896|.00757812|about440965|
|1600; .75|.000237523|.00905710|about1296.5|
|2500; .75|.0000118853|.000539778|about1635.5067|

The last field was frozen. Its exact input export is
FINITE_FIELD_EXACT_INPUT_001.json, with float.hex positions and coefficients,
bitwise NPZ roundtrip binding, and Fraction-certified interior sources.
The separate exact finite-point certificate002 proves Re u_h(x0/rho0)>.9.
It does not certify the physical field without its continuous boundary error.

## Frequency-family attempts on the original interval

The interval is always kappa in[304/25,1001/80]. The six predetermined
checking frequencies are 304/25,19597/1600,19737/1600,9869/800,
19879/1600,1001/80. Each diagnostic checks the full field and all three
components of its physical tangential gradient at8000 fixed quartic points.
These points are diagnostics only, not an assumed exhaustive surface.

1. frequency_polynomial_diagnostic_001.py fixed the old constant component
   and fitted central Taylor cancellation through degree3. Component l1
   budgets were about[1635.5,1490.5,5168.7,18245.4]. Endpoint boundary
   residuals were about78 and tangent119. This representation failed.
2. frequency_chebyshev_diagnostic_002.py independently fitted four fixed
   Chebyshev frequencies using the original2500 sources. Component budgets
   were about[1718.4,2235.4,727.1,2443.4]; off-node boundary residual about1.3,
   tangent1.96. Smooth point output did not pay its boundary error.
3. frequency_augmented_diagnostic_003.py added exactly64 predetermined
   half-scale interior monopoles, as specifically authorized. With rcond1e-13,
   near-dependent dictionary directions produced coefficient budget about
   1.73million and off-node boundary residual about.845. This failed.
4. frequency_augmented_diagnostic_004.py kept the identical2564 sources and
   used the single authorized rcond1e-9 comparison. Four frequency fits gave
   component budgets[1552.269633,201.602283,28.027169,11.721745], total1793.62.
   Off-node boundary max .00527311 and tangent .00845491 improved materially.
5. frequency_augmented_diagnostic_005.py used the same exact2564 sources,
   same rcond1e-9 and six fixed Chebyshev frequencies, with degree5. Its
   component budgets are[1552.395380,201.734327,37.552558,13.904337,
   10.631015,3.309207], total1819.526824. Off-node boundary max .000256491825,
   tangent .000678632339. It passes the budget<2500 and tangent<.002 gates,
   but FAILS the frozen boundary<.0001 diagnostic gate. No further degree
   escalation is authorized or undertaken.

All candidates and raw logs are retained, including exact float.hex exports.
The discarded finite SVD directions are only approximation construction;
no finite pseudoinverse norm enters the physical proof and no physical
mode or resonance is discarded. These failures concern finite approximation
representations. They are not physical counterexamples or target obstructions.
Later sharper method constants do not retroactively change the diagnostic
gate result. Any full certificate would still need its own complete surface,
parameter, arithmetic and observation error bounds.

## Continuous anchor evaluation and refusal record

The first83 stripes of certify_surface_002.py are preserved byte-for-byte.
The ProcessPool attempt failed at Windows process-pipe creation with WinError5;
the coordinator cancelled the unsandboxed retry request20. The refusal and
stderr excerpt are preserved in PERMISSION_REFUSAL_003.json and
PROCESSPOOL_FAILURE_003.txt. No parallel result was used.

After explicit resumption and separate serial authorization,
resume_surface_serial_004.py continued the unchanged evaluator in ONE serial
process. It must finish and validate all384 distinct stripes. Original failed
and superseded code/logs remain intact. No threads, process pool, alternate
host, sandbox change or permission retry is used for this continuation.

Current certificate status: NONE until the complete surface log is assembled
and its exact combiner succeeds. Weighted quadrature and sharper full Green
kernel estimates are method improvements, not substitutes for that step.

## Subsequent fixed-family authorisation and actual preparation

The coordinator subsequently identified the original1e-4 value gate as a
provisional gate for the superseded loose norm budget, and explicitly
authorised an executable full-box certificate for THIS SAME J5 family using
the new weighted and kernel estimates. The original gate failure above is
preserved; no further degree/source/geometry search was performed.

The new Lambda24 checker, analytic Q8 tails and actual real-matrix arithmetic
audit have executed. One entire18432-node stripe took31.33seconds. The changed
family has its OWN actual8192-node whole-rectangle finite-point evaluation;
the corrected point certificate002 proves Re u_h>4/5. It does not reuse the
anchor point return. The full J5 physical margin still requires all192
spatial stripes and the exact combiner. The serial continuation is queued
behind actual completion and positive assembly of the unchanged anchor.
