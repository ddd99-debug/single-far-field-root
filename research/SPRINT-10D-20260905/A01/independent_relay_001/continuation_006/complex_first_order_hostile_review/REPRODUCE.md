# Independent replay instructions and actual results

All author files remain untouched. Both replays use copied scripts and outputs inside this review directory. No environment was installed or upgraded.

## Runtime

The finite certificate used this existing executable:

`C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe`

Actual version: Python 3.12.14, python-flint 0.7.1. The program sets Arb/Acb precision to 768 bits. No extra PYTHONPATH is needed for this executable.

The independent source fetch used a different existing bundled executable with pypdf:

`C:\Users\dell\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`

This second runtime is not asserted to contain flint and was not used for the ball certificate.

## Frozen certificate replay

Run the following in PowerShell from this review directory:

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' '.\certify_complex_dipole_frozen.py' --output '.\complex_dipole_certificate_frozen_replay.json'
```

This exact frozen program was actually run using the full absolute script and output paths. It exited 0 and printed status PASS, root enclosures, precision 768, both finite inverse norm bound 1000, the exact tail bound `30*130*H_128 < 10^-200`, and the strict Neumann product bound. It explicitly printed `nonlinear_equal_data_family: NOT_ESTABLISHED`.

The replay file's SHA256 is `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`, exactly equal to the author certificate. The earlier copied source was also actually run successfully; it produced the same bytes. Its full diff against the frozen script is preserved in `CERTIFIER_REVISION.diff`. Changes are solely the argparse import/output option and destination handling.

## Extra independent binding checks

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' '.\check_replay_binding.py'
```

This script was actually run and recorded `REPLAY_CHECK.json`. It checks all 128 printed inverse row bounds with Arb, the exact rational widths of both root brackets, and equality of the author and replay bytes. Both widths are exactly `1/(1000*2^320)` and hence smaller than `10^-99`.

## Primary source access replay

```powershell
& 'C:\Users\dell\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 '.\source_recheck.py'
```

This command was actually run successfully. It follows the official institutional PDF redirect, hashes the bytes in memory, reads selected pages with pypdf, and records `SOURCE_ACCESS_METADATA.json`. Network content can change; the recorded source SHA256, byte count and final URL identify what was read during this audit. It does not write a full PDF.

## Interpretation

PASS from these scripts means the stated finite arithmetic and binding checks succeeded. The complete infinite tail, angular identities, first-order physical realization, pole regularity and smooth far-field topology are proved in the mathematical packet and independently reviewed in `AUDIT.md`. Neither this program nor this review establishes a nonlinear original-plane-wave equal-data pair or full uniqueness.
