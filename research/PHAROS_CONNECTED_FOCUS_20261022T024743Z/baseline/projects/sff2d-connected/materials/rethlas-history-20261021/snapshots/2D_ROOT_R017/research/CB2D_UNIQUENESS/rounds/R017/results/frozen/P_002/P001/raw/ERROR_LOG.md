# Preserved actual failures and classifications

## Initial input-location errors

The first read command successfully read cwd, AGENTS.md, the problem, and input/USER_REQUEST.md. It then attempted six required filenames at cwd root:

    TASK.md
    MATH_TARGETS.md
    SOURCE_MAP.json
    MANIFEST.json
    PROJECT_BINDING.json
    RUN_CLOCK.json

Each returned PowerShell Get-Content `Cannot find path ... because it does not exist.` The command exit code was 1. Classification: INPUT_LOCATION_ERROR, not missing mathematical evidence. `rg --files input data/cb2d .agents/skills` found their actual input/ locations. Those exact local files were then read. No files were edited by either read.

## Truncated tool output

Several multi-file read results were truncated at the tool output budget. Classification: OUTPUT_TRUNCATION, not complete proof reading. Relevant omitted portions were reread by bounded line ranges or individual files, notably R016 C001 section 7 onward, P002 sections 1--6, MAIN003 sections 1--3, and the complete R016 P001, REPORT and REVIEW_SCOPE. READ_LEDGER describes the composite actual scope rather than treating initial staging as reading.

## Paper download

Requested command:

    Invoke-WebRequest -Uri 'https://arxiv.org/pdf/1009.1262' -OutFile results/cb2d/CB2D-R001-20261016/P001/downloads/Savina_1009.1262.pdf

Actual returned error text:

    Invoke-WebRequest:
    Authentication failed, see inner exception.

Classification: NETWORK_AUTHENTICATION_FAILURE. The download directory was created, but no PDF file was present in the subsequent directory check. No paper text was extracted or read. A read-only executable lookup located pdftotext.exe; it was not run and no external filesystem content was inspected. No escalation or alternative download attempt was made. The paper is NONCARRYING; the reflection calculation is self-contained.

## Historical refusals deliberately preserved

The old memory/search-arxiv refusals were not retried. No memory-init, memory-append, memory-search, branch-update, or theorem-search call was made. No store was edited. No success is claimed for those services.

The R016 C003 fresh independent residual replay remains MISSING after the recorded R005 spawn EPERM before evaluator launch. P001 neither invoked it nor tried another launcher, role, privilege, or permission path. This is missing execution evidence, not mathematical refutation or acceptance.

No automatic approval-review rejection occurred in this stage. The network authentication error above is not relabeled as such a rejection.

## New scalar-check invocation: no execution evidence

The new, unrelated diagnostic scalar script was invoked once as

    python -B results/cb2d/CB2D-R001-20261016/P001/SCALAR_CHECK.py | Tee-Object -FilePath results/cb2d/CB2D-R001-20261016/P001/raw/SCALAR_CHECK.stdout.json

The tool returned empty output. A subsequent read-only check found no stdout file. The first command's exit status was not retained in the displayed tool record, so it is UNKNOWN. The follow-up existence check itself exited 0 and located a command named python.exe, but that does not establish interpreter execution or arithmetic success.

Classification: EXECUTION_EVIDENCE_MISSING / EMPTY_OUTPUT_NO_ARTIFACT. No arithmetic test is marked passed. No alternate launcher or interpreter was tried. SCALAR_CHECK.py is retained only as reproducibility source; the carrying inequalities are proved analytically in PERSONAL_DERIVATION.md. This new invocation is not a replay or workaround for the historical C003 EPERM failure.

## Draft edit failure

A combined apply_patch update failed because its expected standalone companion-check sentence was embedded in a longer paragraph. The tool reported `apply_patch verification failed: Failed to find expected lines`. A subsequent targeted patch matched the actual paragraph. Classification: EDIT_CONTEXT_MISMATCH; no mathematical computation or validation was performed by that edit.
