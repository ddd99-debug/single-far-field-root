# Actual navigation/tool errors, distinct from mathematics

- e73eb4: a PowerShell table inventory displayed long DirectoryName columns and hid file names. It was navigation only, not a claimed source read. Reissued as explicit text rows.
- a8e5a6: Get-Content on guessed `results/c018_topology/T033/lead/D010_SEPARATED_ROTATION_BULB_STEP.md` returned PATH_NOT_FOUND, exit1. `rg --files` found the real `route_D/D010_SEPARATED_ROTATION_BULB_STEP.md`; the complete real file was then read.
- 807a6c: guessed `route_C/C006_FULL_CONNECTED_BULB_STEP.md` returned PATH_NOT_FOUND, exit1. Inventory found `route_C/C006_FINITE_CONNECTED_ACTUAL_RESPONSE.md`; the correct complete original and C009 were read in ea5bef.
- 1f8b82: attempted read of not-yet-created `DECISION_LOG.md` returned PATH_NOT_FOUND. That file was subsequently created with its actual first-convergence decision; no missing historical log was reconstructed or claimed present.
- D2 wait003 timed out with empty status, preserved as timeout. Later wait004 returned actual completed status after all queued steers, and normal_close001 returned that completed status. Timeout was not a math rejection or completed-status claim.

No approval-denied operation was retried. No numerical scattering or mathematical certificate was run by these navigation commands.
