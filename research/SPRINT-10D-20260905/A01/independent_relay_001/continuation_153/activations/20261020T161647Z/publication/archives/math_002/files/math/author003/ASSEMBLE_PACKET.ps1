$ErrorActionPreference = 'Stop'
$packetBase = (Get-Location).Path
$packetOut = Join-Path $packetBase 'results/c153/author003'
$packetRuntime = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/runtime'
$packetUtf8 = [System.Text.UTF8Encoding]::new($false)

# The runtime paths below are the exact primary files explicitly authorized
# by the user. No external configuration, memory, or other workspace is read.
[System.IO.Directory]::CreateDirectory((Join-Path $packetOut 'sources')) | Out-Null
[System.IO.Directory]::CreateDirectory((Join-Path $packetOut 'carrying')) | Out-Null
foreach ($packetImage in @('majda_pnas1377.png','majda_definition_read_zoom.png','majda_formula_read_zoom.png')) {
    Copy-Item -LiteralPath (Join-Path $packetRuntime $packetImage) -Destination (Join-Path $packetOut ('sources/' + $packetImage))
}
Copy-Item -LiteralPath (Join-Path $packetRuntime 'PRIMARY_PAGE_READ.json') -Destination (Join-Path $packetOut 'sources/PRIMARY_PAGE_READ.json')
Copy-Item -LiteralPath 'data/c153.refs/root_proof.md' -Destination (Join-Path $packetOut 'carrying/C152_FULL_PROOF.md')
Copy-Item -LiteralPath 'data/c153.md' -Destination (Join-Path $packetOut 'ORIGINAL_TASK.md')

$packetOldHash = (Get-FileHash -LiteralPath 'data/c153.refs/root_proof.md' -Algorithm SHA256).Hash.ToLowerInvariant()
if ($packetOldHash -ne '2c1acceb5fdaa41a34aaaa642877630c1bff295c0bc27defc4e96158a8b8f8aa') {
    throw 'C152 carrying bytes differ from the frozen input.'
}
$packetImageHash = (Get-FileHash -LiteralPath (Join-Path $packetOut 'sources/majda_pnas1377.png') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($packetImageHash -ne '6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5') {
    throw 'Original PNAS scan bytes differ from the supplied primary binding.'
}

$packetStatement = [System.IO.File]::ReadAllText((Join-Path $packetOut 'STATEMENT.md'))
$packetSource = [System.IO.File]::ReadAllText((Join-Path $packetOut 'SOURCE_INPUT_GATE.md'))
$packetDependencies = [System.IO.File]::ReadAllText((Join-Path $packetOut 'DEPENDENCIES.md'))
$packetOld = [System.IO.File]::ReadAllText((Join-Path $packetOut 'carrying/C152_FULL_PROOF.md'))
$packetNew = [System.IO.File]::ReadAllText((Join-Path $packetOut 'DERIVATIONS.md'))
$packetOriginal = [System.IO.File]::ReadAllText((Join-Path $packetOut 'ORIGINAL_TASK.md'))

$packetProof = @(
    '# Complete proof field for independent review of C153 author003'
    ''
    'AUTHOR_RESEARCH. Review exactly the four claims in the separately frozen STATEMENT. No C153 acceptance is asserted. All new source hypotheses and old carrying proof bodies are included below. Archived C152 status language remains unchanged inside its clearly delimited body and does not describe the present candidate.'
    ''
    '# BEGIN FULL SOURCE THEOREM, DEFINITIONS AND PHYSICAL INSTANTIATION'
    $packetSource
    '# END FULL SOURCE THEOREM'
    ''
    '# BEGIN EXACT DEPENDENCY BOUNDARY'
    $packetDependencies
    '# END DEPENDENCY BOUNDARY'
    ''
    '# BEGIN UNALTERED C152 COMPLETE CARRYING BODY'
    $packetOld
    '# END UNALTERED C152 COMPLETE CARRYING BODY'
    ''
    '# BEGIN FULL C153 DERIVATION'
    $packetNew
    '# END FULL C153 DERIVATION'
    ''
    '# Final scoped theorem'
    ''
    '## statement'
    $packetStatement
    ''
    '## proof'
    'The source theorem and convention map prove claim 1. Derivations sections 1–4 prove claim 2 using only pointwise o(1) errors and the full C152 dependencies. Section 5 proves claim 3 for the entire eigenspace by the actual shell/exterior Green identities and the independently established noncollision. Section 6 proves claim 4 using the carried C152 compact-band finiteness and the new high-frequency bound. This is a candidate for nonauthor review, not a verification verdict.'
) -join "`n"
[System.IO.File]::WriteAllText((Join-Path $packetOut 'PROOF.md'), $packetProof, $packetUtf8)

$packetBlueprint = @(
    $packetProof
    ''
    '# Final original input target: complete verbatim task and authorized qualitative exit'
    ''
    '## statement'
    $packetOriginal
    ''
    '## proof'
    'The complete original input above expressly permits the pointwise-o(1) qualitative exit. The precise four-claim candidate is STATEMENT.md, proved in the full field above. No GO-L2 estimate, quantitative gap, computed threshold, independent acceptance, or global T_QN/CB conclusion is asserted. This working blueprint preserves the entire original input text rather than silently replacing its optional quantitative target. It has not been independently verified; the coordinator owns that later gate.'
) -join "`n"
[System.IO.File]::WriteAllText((Join-Path $packetOut 'blueprint.md'), $packetBlueprint, $packetUtf8)

$packetFields = [ordered]@{statement=$packetStatement; proof=$packetProof}
[System.IO.File]::WriteAllText((Join-Path $packetOut 'NATIVE_READY_FIELDS.json'), ($packetFields | ConvertTo-Json -Depth 5), $packetUtf8)

$packetBindings = foreach ($packetPath in @(
    'data/c153.md',
    'data/c153.refs/root_proof.md',
    'data/c153.refs/evidence_statement.md',
    'data/c153.refs/evidence_acceptance.json',
    'data/c153.refs/evidence_native.json',
    'data/c153.refs/evidence_response.json',
    'data/c153.refs/root_high_frequency.md',
    'data/c153.refs/root_isolated_attack.md',
    'data/c153.refs/root_operator_test.md',
    'data/c153.refs/root_coordinator_high_frequency.md',
    'data/c153.refs/root_coordinator008.md',
    'data/c153.refs/root_charter.md',
    'data/c153.refs/external/petkov_stoyanov_book47.pdf'
)) {
    $packetItem = Get-Item -LiteralPath $packetPath
    [ordered]@{path=$packetPath;bytes=$packetItem.Length;sha256=(Get-FileHash -LiteralPath $packetPath -Algorithm SHA256).Hash.ToLowerInvariant()}
}
[System.IO.File]::WriteAllText((Join-Path $packetOut 'INPUT_BINDINGS.json'), ($packetBindings | ConvertTo-Json -Depth 5), $packetUtf8)

# Verify actual prepared fields, exact inline bodies, and unchanged local copies.
$packetParsed = Get-Content -LiteralPath (Join-Path $packetOut 'NATIVE_READY_FIELDS.json') -Raw | ConvertFrom-Json
$packetChecks = [ordered]@{
    statement_field_exact=($packetParsed.statement -ceq $packetStatement)
    proof_field_exact=($packetParsed.proof -ceq $packetProof)
    source_body_inline=$packetParsed.proof.Contains($packetSource)
    full_C152_body_inline=$packetParsed.proof.Contains($packetOld)
    new_derivation_inline=$packetParsed.proof.Contains($packetNew)
    original_input_exact_in_blueprint=$packetBlueprint.Contains("## statement`n" + $packetOriginal)
    C152_copy_byte_exact=((Get-FileHash -LiteralPath (Join-Path $packetOut 'carrying/C152_FULL_PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant() -eq $packetOldHash)
    original_PNAS_scan_hash_match=($packetImageHash -eq '6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5')
    verifier_invoked=$false
    kind='serialization and source-binding checks only; not mathematical verification'
    at_utc=[DateTime]::UtcNow.ToString('o')
}
foreach ($packetKey in @('statement_field_exact','proof_field_exact','source_body_inline','full_C152_body_inline','new_derivation_inline','original_input_exact_in_blueprint','C152_copy_byte_exact','original_PNAS_scan_hash_match')) {
    if (-not $packetChecks[$packetKey]) { throw "Packet binding check failed: $packetKey" }
}
[System.IO.File]::WriteAllText((Join-Path $packetOut 'ASSEMBLY_CHECKS.json'), ($packetChecks | ConvertTo-Json -Depth 5), $packetUtf8)
$packetChecks | ConvertTo-Json -Depth 5
