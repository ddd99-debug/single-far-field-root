# Directed certificate reproduction

Run: python run_reproduction.py from this directory, or python reproducibility/run_reproduction.py from the packet root. No third-party Python package is used. Preserve supplied outputs before rerunning.

original_certificates/seed_interval_original.py is the preserved historical export of the first Python code fence, with exactly one final blank-line LF omitted. The exact literal fence payload is additionally preserved as original_certificates/seed_interval_fence_exact.py (SHA256 27bc9d7ea4da6f6a0e3cc6189e95f6127541c1af5731647703ca1e95d272434f). FENCE_EXTRACTION_BINDING.json states the exact one-LF relation. No script arithmetic changed. The historical export SHA256 is cc32f77b473431b75868e8c4114987ca4dacb73036a9e234fd16981b3cf58d93. reproduction_001/seed_interval.py changes only the import of os and a platform guard around the extended Windows path prefix; PORTABLE_HARNESS.diff is the complete change. All precision, arithmetic, matrix, loads and bounds remain unchanged.

original_certificates/radial_original.py and reproduction_001/radial_replay.py are identical supplied isolated radial source bytes, hash894579bf59e3528fd32f40cdc89b3d32526379c1a4b5c96c4305fca558d7254c. The older wrapper that reads an earlier phase path is not executed.

REPLAY_RECEIPT.json records the actual successful runs. READBACK.json records all-field equality with supplied outputs. The source's scope strings are preserved unchanged: these are linear/radial certificates, not independently sufficient proof of the final nonlinear pair. The manuscript supplies every infinite-tail and physical obligation.

Other C094 diagnostics, separate matrix implementation, calibration scripts and floating diagnostics: NOT_RERUN in C095. Their prior evidence is preserved in the private source archive; no new execution is implied. The independent source had prior author-code exposure, so it is not described as assembly-first blind.
