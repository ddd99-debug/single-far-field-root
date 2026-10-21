# Execution record

The first source `DISK_OVERSHOOT_UNROUNDED_INITIAL_001.js` was executed in the tool's JavaScript V8 context. Exact rational interval denominators grew excessively. The running tool cell 13 returned no certificate and was terminated. This is an incomplete computation, not a failed mathematical predicate or a successful certificate.

The revised `DISK_OVERSHOOT_CERTIFICATE_001.js` adds exact outward rounding to a rational grid of denominator 10^24 after interval arithmetic. No floating-point values enter its certificate predicates. Its completed return, if produced, is recorded separately in `DISK_OVERSHOOT_RAW_001.json`.

An earlier command `python -c "import scipy; print(scipy.__version__)"` returned exit code 1 with empty output. Its cause is UNKNOWN. No Python computation or dependency success is claimed; there was no escalation or retry of that command.

The preceding exploratory V8 calculation used floating-point Bessel series to inspect actual single-disk boundary derivatives at radii 0.5, 1, 2, 3, 4, 5, 7, 10. It suggested a negative derivative at radius 2, forward point. That exploration is not the certificate. No pair geometry or far field was fitted.
