# Replaying GOAL20B round16: modal_forcing_response_v001

## Exact inputs and scope

Python 3.11 or later; the two acceptance/regression programs use the standard library only. All direct numerical inputs and used proof texts are actual byte copies in `inputs/`, bound by `INPUT_FILES.json`. No old ZIP, hash-only input placeholder, network call, credential, library installation, density fit, old root/node evaluation, or old matrix inverse is needed.

The missing round15 export is NOT an input. `INPUT_GAP.json` records the limited actual observations; this version does not manufacture or overwrite that historical package. The required modal argument is newly stated in RESULT and its scalar inequalities are executed here. Parent PDE statements retain their author-premise status.

## One finite foreground command

From this version directory, select a fresh output directory:

```sh
python code/replay.py --out /tmp/goal20b16-modal-response
```

The wrapper executes exactly these two terminating stages, captures stdout/stderr and actual exit codes, and stops on failure:

```sh
python code/certify_modal_response.py --out /tmp/goal20b16-modal-response/acceptance
python code/verify_identities.py --out /tmp/goal20b16-modal-response/identities
```

Use the wrapper OR the separate commands, not both into an already populated tree. Replace `/tmp/...` with a fresh writable directory on the local platform. Nonempty stage directories are refused.

## Expected displays

Exact fractions in the JSON are authoritative, not these display strings.

```text
AUXILIARY_FULL_TRACE_INVERSE 5.8254301842968012600328334194935943457923701243229
ACTUAL_W_COEFFICIENT_NORM 1.8194606668023888912234200161450280823541116355613E-17
ROOT_GAP_COMPLETE_L2 2.9358086174045821215869262683458779943230616224022E-15
ROOT_SOURCE_HIGH_COLUMN 0.000074088175978093458240134683987536695420268585475448
ROOT_COMPLETE_REMAINDER 0.00028135153454636784890201383779256776211062840542335
FULL_PHYSICAL_PRIMAL 0.0057965560433941578861843780083427970201399716063942
ORIGINAL_HIGH_INVERSE_NORM8 4.8596323994867332870605015431930277782537581661429
HIGH_CORRECTION_NORM8 0.0030455773090391409935849649753596416727887605822931
HIGH_RHS_CORRECTION_NORM8 1.0405132354676359174930354019756787068840016167226E-11
ABSOLUTE_AMPLITUDE_FEEDBACK 3.2442907120935663315993028325502595200050250032810E-9
STRICT_GATES 48
FULL_PHASE_FEEDBACK_NOT_CERTIFIED
EXACT_FINITE_CHECKS 133 PASS
```

## Retained evidence and limits

`run1/acceptance/modal_response_certificate.json` has every computed finite radial diagonal bound, the complete n>=256 tail, whole low/high angular inverse constants, whole root forcing terms, original component inverse matrix, and all final bounds. `run1/identities/identity_checks.json` lists the actual finite regressions. General infinite-dimensional proofs are in RESULT, not inferred from test counts.

Both final programs actually completed twice. `REPLAY.json` identifies all six equal JSON/stdout/stderr pairs and both sets of captured exits. The complete first numeric outputs and both sets of logs are exported; duplicate second numeric copies are omitted, not their data. Execution metadata contains actual different output directories and is not claimed byte-identical.

Development outputs are explicitly non-acceptances. The growth-factor preliminary output must not be used: parent K0/K1 require F^5, as verified against the supplied original parent checker. An optional float64 shell diagnostic was used only to choose the next target; it does not certify a physical or infinite feedback norm and is not part of the replay command.

The original high norm remains max(||y||2/8,||x||2). Ac=1.002 is ONLY the representation of W, not a replacement of the original high D. No physical point, source, width of the unknown geometry, or zero status is changed. Full phase feedback, complete Schur/DF, nonlinear closure and pure-plane-wave terminal remain unresolved.

## Export

The ZIP uses WEB_GIT_PAYLOAD_V1. Only the already authorized local publisher handles writes. No publishing program is created or supplied. EXPORT_READY/PUBLISH_PENDING is not an actual GitHub commit or readback.
