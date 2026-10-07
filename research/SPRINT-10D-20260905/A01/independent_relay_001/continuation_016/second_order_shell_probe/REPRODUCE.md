# Reproduction

This is a frozen candidate packet. To reproduce without changing it, copy this directory to a new authorized directory. The new scripts resolve inputs and outputs relative to their own file path. They use only the Python standard library.

Installed interpreter actually used:

    C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe

From the copied directory, run:

    & 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B ./second_order_probe.py
    & 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B ./second_order_probe.py --precision 640 --ns 36
    & 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B ./audit_results.py

The first command runs N=16,24,32,36 at 480 digits and retains all first-order coefficients at precision minus 10 decimal digits, as well as every second-order degree l=2..80. The second command repeats N36 at 640 digits. The third command checks all reported fields, constructs fixed-degree convergence comparisons and conditional transfer budgets, and independently evaluates selected projections through a Legendre/Bessel representation.

`spectral_diagnostics.source.py` is the untouched original source snapshot and is not a reproduction entry point. `spectral_diagnostics_exposed.py` is imported by the new driver; only two return dictionary fields were added to expose all e_l,c_l. Its original main function is never invoked. `EXACT_RETURN_DIFF.patch` records the complete difference, and SOURCE_BINDING.json records original file hashes.

The JSON and stdout are rounded diagnostics, not interval certificates. Execution timings can vary. The three observed process exits were zero, with actual tool receipts in ACTUAL_RUN_RECEIPTS.json. No new failed process or code repair occurred in these runs; FAILURES_AND_GAPS.md records the mathematical failures/limitations that remain.
