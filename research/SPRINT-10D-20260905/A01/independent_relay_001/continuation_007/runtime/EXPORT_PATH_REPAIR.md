# Actual export failure and path repair

After all mathematical requests terminated, the expanded c007 exporter attempted to copy the M40 verifier replay execution metadata to:

    verification/M40_completed_channels_and_endpoint_contrast/native_details/replay/actual_N_interval_evaluation_v3/actual_N_interval_evaluation_v3.execution.json

Python raised FileNotFoundError in shutil.copyfile although the parent creation had been requested. The absolute Windows path exceeded the ordinary path-length boundary. The exporter stopped; it did not report a completed inventory or publication success for that attempt. No mathematical source, request, response or certificate was changed, and no environment/registry/Git configuration was changed to mask it.

The M40 public replay subdirectory is now explicitly shortened from replay/<long-name> to r/<alias>: n=actual_N_interval_evaluation_v3, c=certify_complex_dipole, a=exact_angular_checks, e=exact_coefficient_checks_stdlib. Filenames and bytes are unchanged; own stdout/stderr LOG exports retain the additional TXT suffix. EXPORT_INVENTORY.json records every original full private path, shorter public path and exact SHA256. The corrected exporter completed with all nine actual fresh runs and 322 selected exports. The independently enumerated actual Git inventory remains a separate publication gate.

Earlier export-preflight reviews bind their precise then-current exporter hashes. Later changes only extend explicitly selected M39/M40/M41 evidence and apply these M40 path aliases. The reviewed universal UTF-8 gate and exclusion of full-paper extracts remain in force. The index/HEAD validator source itself has not changed since its independent UTF-8 repair review.
