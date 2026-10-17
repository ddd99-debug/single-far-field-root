# Native tool failures

2026-10-16, first lane initialization: `python runtime/record_io.py read ...`
returned exit code 1 and an empty output. No successful reading-ledger write
is inferred from this return. The same operation is reimplemented with
native PowerShell, without installing software or changing configuration.
