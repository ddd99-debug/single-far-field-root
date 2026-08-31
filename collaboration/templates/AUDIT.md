# Independent audit record

## Byte gate

List every reviewed byte range, commit, checksum, and unauthorized path change.

## Statement and hypothesis gate

Restate the exact claim, hypotheses, and quantifiers. Do not silently repair them.

## Dependency gate

Reconstruct each imported dependency and identify missing assumptions or sources.

## Scope gate

Check that no route-local, conditional, or numerical result is promoted beyond its stated scope.

## Proof or computation gate

Reproduce proofs, calculations, certificates, and executable steps where applicable.

## First false or unsupported line

State the first such line precisely, or state that none was found within the audited scope.

## Missing evidence versus false claim

Record missing evidence as missing evidence. Do not label a mathematical claim false merely because standard-tool evidence is absent.

## Final verdict

Use one repository verdict: `PROVED`, `REFUTED`, `CERTIFIED_NUMERIC`, `CHECKPOINT`, `INPUT_INVALID`, or `AUDIT_FAILED`.
