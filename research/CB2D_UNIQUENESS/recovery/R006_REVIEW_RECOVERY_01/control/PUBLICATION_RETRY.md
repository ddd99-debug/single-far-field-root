# Publication retry — 2026-10-18

The first CHECKPOINT_01 commit returned code 128 with `Author identity unknown`; it did not create a commit or make a remote change. The exact return remains in runtime/CHECKPOINT_01_COMMIT_RETURN.json. Both Windows and WSL Git lacked a configured author identity.

The retry reused the per-command name and noreply email already used in the fixed R006 publication scripts and commit receipts. No global or repository Git configuration was changed. Existing staged paths were checked to contain only this recovery directory. The content manifest was rebound to the exact index bytes; its preparation snapshot was preserved separately.

The retry committed and pushed 4a9536b447b77c8067f84fad4568591031cbcd48 to the independent recovery branch. Remote byte readback is a separate receipt and is not inferred from push success.
