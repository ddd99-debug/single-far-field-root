# Reproduction and verification scope

Run the existing Python interpreter with -B on VERIFY_ARCHIVE.py. It reads only the archive and checks SHA256 inventories, every copied source hash, exact request strings and snapshots, actual exposed text/structured/wrapper equality, dispatch observations, and complete embedded dependencies. This is an integrity check, not a new mathematical verifier.

Mathematical review inputs are phase069/SUBMITTED_STATEMENT.md and SUBMITTED_PROOF.md, then SUBMITTED_STATEMENT_REQ2.md and SUBMITTED_PROOF_REQ2.md. Proof2 carries the complete earlier statement and proof. Complete actual exposed returns and bindings are alongside them and in root_checks. No private verifier transcript is included; request proof strings are not echoed by the returned API.

phase069/REPRO.md documents native exact arithmetic scripts, preserved versions and preparation errors. These checks are bounded sanity diagnostics only; the accepted proofs do not infer all orders from finitely many computed cases. Do not rerun model services automatically merely to reproduce the archive.

No Lean theorem was compiled. Existing Horizon doctor encountered unchanged Windows script execution policy; the environment was not altered. This is operational, not mathematical rejection. Sources are listed in phase069/SOURCES.md without priority claims. Raw retrieval and full third-party text are excluded.
