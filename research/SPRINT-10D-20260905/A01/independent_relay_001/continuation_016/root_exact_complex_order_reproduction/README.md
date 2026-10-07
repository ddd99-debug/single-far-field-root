# Exact root reproduction

Root actually ran the two unchanged source files in a new isolated tree,
2026-09-10T16:18:51.383550Z to16:18:52.000506Z (tool24d0fa exit0).
RECEIPT.json records the full commands, source hashes, raw comparisons
and the explicitly separate analytic-proof scope. Both complete generated
JSON files are byte-identical to the native author outputs. Empty stderr
is retained. There was no mpmath retry or package installation.

For an independent repeat, create a NEW working directory containing
results/relay001/continuation_016_complex_order/ with the two exact .py
files here, plus an empty logs/relay001/continuation_016_complex_order/.
From that working directory run the installed Python with -Xutf8 -B:

    python -Xutf8 -B results/relay001/continuation_016_complex_order/certify_blocks.py 02
    python -Xutf8 -B results/relay001/continuation_016_complex_order/radial_interval_tests.py

The scripts write to that new tree's logs directory. Do not run them in
a frozen source tree. Compare the whole JSON outputs against the originals
here; a different Python version changes the explicitly recorded version
field and therefore its dependent whole-file hash.

REPRODUCE_SOURCE.py is the complete root orchestration source with its
actual workspace paths; it is an archival record, not a portable launcher
to execute from this publication directory. MANIFEST and CHECKSUMS were
sealed before this explanatory README; their original bytes are unchanged.
The encompassing final C016 publication checksum will bind this README.

These finite computations verify the interval arithmetic outputs. The
uniform complex-order theorem and infinite-tail inverse require their
complete analytical proofs and separate fresh verification.
