# Exact-check execution provenance

The ordinary shell command 'python results/c156/scripts/exact_checks.py'
returned no stdout, and the expected log did not exist. Command discovery
identified python and python3 as WindowsApps aliases; no Python runtime
was found inside the workspace. No installation or configuration change
was attempted.

This was not a tool approval denial, and no approval boundary was bypassed.
The Python source is retained as an unexecuted reproduction source.
The executed version is scripts/exact_checks.js, using the already
available Node runtime and exact BigInt rational arithmetic.
Its actual output is logs/exact_checks.log.

Earlier documents mentioning the Python script describe its intended
algebra checks; they do not constitute evidence that it executed. Their
bytes have been preserved. This provenance note distinguishes the two.
