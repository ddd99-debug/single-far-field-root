# Rethlas Verification Task

TASK_ID = `{{ROUND_ID}}`
ROLE = `EXECUTABLE_CONSTRUCTOR_AND_VERIFIER`

## Candidate claims to test

List atomic claims. Do not send an entire manuscript as one task.

## Required checks

For each claim specify one or more of:

- symbolic identity check;
- high-precision exploratory computation;
- interval enclosure;
- exact arithmetic certificate;
- exhaustive finite search;
- formal proof skeleton/build;
- dependency and hypothesis audit.

## Separation rule

Candidate generation and verification must produce separate raw outputs.

## Required outputs

- `RESULT.md`
- `STATE_DELTA.json`
- source code
- exact command transcript
- raw stdout/stderr
- `CHECKSUMS.sha256`

## Promotion restriction

Rethlas may certify an atomic claim. It may not promote the project-level theorem.
