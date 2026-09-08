# Exact existing runtime invocation

The certificate was run with the existing Rethlas generation virtual environment, not the bundled general-purpose Python:

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_004\multi_window_attack\triangle_axis_certificate.py'
```

No PYTHONPATH was set for that invocation. A direct read-only environment check reports `PYTHONPATH=None`. The imported module is at `C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Lib\site-packages\flint\__init__.py`. Actual versions: Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0. The script records these versions in its output JSON.

The completed run exited with code zero and asserted `nonzero_coefficient_certified=true`. It did not install or upgrade anything. The absence of flint in a different bundled Python does not indicate an error in this invocation.

The frozen script writes its JSON beside its own filename. To independently rerun without touching the frozen certificate, first copy the script into the reviewer's already authorized new output directory, then invoke the same Python executable on that copy. Compare the resulting enclosures and true/false scope fields; do not overwrite the original proof or saved JSON. No working-directory or PYTHONPATH adjustment is required.

This document is added after the candidate freeze. It changes no frozen mathematical input, script, or saved certificate.
