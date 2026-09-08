# Replaying the delivered evidence

The original mathematical input is STATEMENT.md. The final A additions are
SCOPED_STATEMENT.md and SCOPED_PROOF.md. NATIVE_VERIFICATION_HISTORY.json maps
each actual request to its unchanged raw native report and the successful MCP
return. Earlier requests remain separate. The final request contains all
selected frozen prerequisites plus the final A additions; a saved verdict is
not a substitute for a new reviewer reading that proof.

To replay finite arithmetic, copy the following sources into a new scratch
directory and execute the copies with an already installed Python interpreter:

```text
audit/replay/C7/certificate.py
audit/replay/C8/certificate.py
certificate_geometry.py
```

Each source writes a JSON file next to itself and prints its complete result.
Compare the new output with the accompanying frozen output and verify the
embedded source_sha256. Do not run the scripts in place in an immutable Git
freeze. The original interpreter was
C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe,
which reported Python3.12.14. No package installation is needed. Independent
replays after the runtime deviation are under runtime/existing_runtime_replay_002/.

These finite checks support exact identities and interval inequalities. The
infinite Schur tails, entire-function bounds, physical solution identification,
and convergence/divergence claims require the supplied analytic proofs.

For a fresh proof audit, submit the exact statement and proof strings from the
chosen request.json to the already installed native Rethlas verifier, requesting
gpt-6-astra/local ultra. Start a new Run_id and preserve the complete actual
response. The existing MCP timeout is3600 seconds; the service process timeout
is disabled. Do not duplicate a live request, restart a quiet job, install a
replacement runtime, or infer original scattering closure from a scoped pass.
The source inventory records the two exact Git freezes and the78 exported
paths; restore only an actual missing dependency at its recorded commit/hash.

RUN_MANIFEST.json hashes every other delivered artifact except itself and
CHECKSUMS.sha256. CHECKSUMS.sha256 covers all files except itself, including
the manifest. The original parent A01 manifest/checksums remain an immutable
pre-joint snapshot, with their original coverage. This subtree has its own
complete coverage. No current Lean build is implied by frozen B build evidence
or by the environment doctor; consult the explicit formalization boundary.
