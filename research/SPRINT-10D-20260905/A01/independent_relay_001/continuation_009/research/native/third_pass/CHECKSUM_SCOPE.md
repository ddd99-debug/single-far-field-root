# Static checksum scope

CHECKSUMS.sha256 uses workspace-relative paths and includes all static files in the four current-pass result/memory/log/reference roots after the last native memory append. It includes prior draft versions, raw available research logs, downloaded primary sources and the frozen-input comparison. It excludes itself and the controller-owned live files `logs/relay001/continuation_009_third_pass/native.log` and `logs/relay001/continuation_009_third_pass/run_status.json`. Those two files may change after this worker exits.

Run this script with `check-manifest` to verify the static bytes. Run with `assemble` only before a new current-pass freeze; it rewrites current assembly/check files but never the baseline or preceding passes.
