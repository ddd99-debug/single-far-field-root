# Reproduction

Use only the allowed installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No third-party package is required by the actual standard-library scripts.

Run in this task directory, or provide its full relative script path:
1. torus_scan_stdlib.py
2. torus_refine.py
3. torus_deep.py
4. torus_candidate.py
5. torus_final_refine.py
6. torus_qzeros.py torus_candidate
7. torus_qzeros.py fine80

The first torus_scan.py requires unavailable NumPy and failed; it is preserved only as a rejected attempt. Do not install packages to rerun it.

The generated *_source.py files preserve the exact source-depth and coefficient-output replacements made by the drivers. The numerical results are ordinary floating point, not interval arithmetic and not certified error bounds. Full coefficient lists are in torus_candidate.json, fine80.json and depth30.json. All source points are inside the stated solid torus by the radial-fiber construction.

To compare the final source-depth runs, take the maximum absolute difference of the1025 complex samples stored under robust_loop.samples in fine80.json and depth30.json. This reproduces depth_comparison.json but is not an actual-field error estimate.

Runtime observed here: finest80x24 solve182.0 seconds, independent64x20 depth-.3 solve51.0 seconds. These are actual observed run times, not guarantees for another machine.

No verifier was called; no verification artifact has been invented.
