$ErrorActionPreference = 'Stop'
$stageRel = 'results/cb2d/CB2D-R001-20261016/P002'
$priorRel = 'results/cb2d/CB2D-R001-20261016/P001'
$workspacePath = (Get-Location).Path
$stagePath = Join-Path $workspacePath $stageRel
$priorLedger = Get-Content -Raw -LiteralPath "$priorRel/READ_LEDGER.json" | ConvertFrom-Json
$records = @()
foreach ($r in $priorLedger.records) {
    $item = Get-Item -LiteralPath $r.path
    $digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $r.path).Hash.ToLowerInvariant()
    $records += [ordered]@{path=$r.path; bytes=$item.Length; sha256=$digest; read_epoch='P001 prior same-session read; reused scope, not a new P002 full read'; prior_read_scope=$r.read_scope; prior_sha256=$r.sha256; matches_prior_bytes=($digest -eq $r.sha256); role='prior context or foundational source; see P001 ledger for exact distinction'}
}
$newReads = @(
    @('AGENTS.md','FULL current overlay, before P002 reasoning'),
    @('input/TASK.md','FULL current task, before P002 reasoning'),
    @('data/cb2d/CB2D-R001-20261016.md','FULL current authoritative original statement'),
    @('input/MATH_TARGETS.md','FULL current targets and status distinctions'),
    @('input/SOURCE_MAP.json','FULL source scope metadata'),
    @('input/MANIFEST.json','PARTIAL current read, first 45 lines; full prior P001 read'),
    @('input/PROJECT_BINDING.json','FULL original activation and fixed-input binding'),
    @('input/RUN_CLOCK.json','FULL original clock; not reset'),
    @('input/EXACT_INPUTS.json','PARTIAL current first 25 lines; full prior P001 read'),
    @('input/inbox/SECOND_ATTACK_001/MAIN_001/PERSONAL_DERIVATION_001.md','FULL carrying proof, including section 5.3; initial truncated output repaired by overlapping ranges 1-220, 221-340, and 331-end'),
    @('input/inbox/SECOND_ATTACK_001/MAIN_001/RESULT.md','FULL author result and scope'),
    @('input/inbox/SECOND_ATTACK_001/MAIN_001/FROZEN_MANIFEST.json','FULL received freeze metadata; no outside source path followed'),
    @('input/inbox/SECOND_ATTACK_001/R_001/R001/PERSONAL_DERIVATION.md','FULL carrying proof, individually reread untruncated'),
    @('input/inbox/SECOND_ATTACK_001/R_001/R001/RESULT.md','FULL author result and execution limitations'),
    @('input/inbox/SECOND_ATTACK_001/R_001/FROZEN_MANIFEST.json','FULL received freeze metadata; no outside source path followed'),
    @('input/inbox/SECOND_ATTACK_001/PERSONAL_DERIVATION.md','FULL C001 derivation; no numerical scripts executed'),
    @('input/inbox/SECOND_ATTACK_001/NUMERICAL_EVIDENCE.md','FULL C001 evidence and unpaid continuum errors; no replay'),
    @('input/inbox/SECOND_ATTACK_001/R002_INTERFACE_CHECK.md','FULL all three interfaces; outer analyticity classified as reuse'),
    @('input/inbox/SECOND_ATTACK_001/COORDINATOR_FIXED_OUTER_DIAGNOSTIC_002.md','FULL nonphysical diagnostic; no second material realization inferred'),
    @('.agents/skills/direct-proving/SKILL.md','FULL local skill; fixed-file override used'),
    @('.agents/skills/construct-counterexamples/SKILL.md','FULL local skill; fixed-file override used'),
    @("$priorRel/MANIFEST.json",'FULL immutable P001 metadata'),
    @("$priorRel/READ_LEDGER.md",'FULL human read-scope record'),
    @("$priorRel/READ_LEDGER.json",'Administrative full JSON parsing; prior mathematical reading not automatically repeated'),
    @("$priorRel/CHECKSUMS.sha256",'FULL hash validation only; not re-reading all payload mathematics')
)
$expected = @{}
foreach ($pair in @(@('MAIN_001','input/inbox/SECOND_ATTACK_001/MAIN_001/FROZEN_MANIFEST.json'),@('R_001','input/inbox/SECOND_ATTACK_001/R_001/FROZEN_MANIFEST.json'))) {
    $receipt = Get-Content -Raw -LiteralPath $pair[1] | ConvertFrom-Json
    foreach ($entry in $receipt.files) { $expected["input/inbox/SECOND_ATTACK_001/$($pair[0])/$($entry.path)"]=$entry.sha256 }
}
foreach ($row in $newReads) {
    $p=$row[0]
    $item=Get-Item -LiteralPath $p
    $digest=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant()
    $exp=$expected[$p]
    $records += [ordered]@{path=$p; bytes=$item.Length; sha256=$digest; read_epoch='P002'; read_scope=$row[1]; expected_sha256=$exp; matches_received_manifest=$(if($null -ne $exp){$digest -eq $exp}else{$null}); acceptance='No mathematical acceptance from hash or read'}
}
$mismatch=@($records | Where-Object { $_.Contains('matches_received_manifest') -and $_.matches_received_manifest -eq $false }).Count
$ledger=[ordered]@{stage='P002'; generated_utc=[DateTime]::UtcNow.ToString('o'); authority='AUTHOR_RESEARCH'; records=$records; received_manifest_mismatches=$mismatch; note='C001 and interface files have captured hashes; no separate local expected-hash receipt for them was found or asserted. Staging is not reading. Prior records retain prior-epoch scope.'}
$ledger | ConvertTo-Json -Depth 12 | Set-Content -Encoding utf8 -LiteralPath "$stageRel/READ_LEDGER.json"
$priorChecks=@()
foreach($line in Get-Content -LiteralPath "$priorRel/CHECKSUMS.sha256") {
    if($line -match '^([0-9a-f]{64})  (.+)$') {
        $exp=$Matches[1]; $rel=$Matches[2]
        $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath "$priorRel/$rel").Hash.ToLowerInvariant()
        $priorChecks += [ordered]@{path=$rel; expected_sha256=$exp; actual_sha256=$actual; unchanged=($exp -eq $actual)}
    }
}
$priorStatus=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o'); checked_files=$priorChecks.Count; changed_files=@($priorChecks|Where-Object {-not $_.unchanged}).Count; manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath "$priorRel/MANIFEST.json").Hash.ToLowerInvariant(); files=$priorChecks}
$priorStatus | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 -LiteralPath "$stageRel/raw/P001_IMMUTABILITY_CHECK.json"
[ordered]@{read_records=$records.Count; received_manifest_mismatches=$mismatch; P001_checked_files=$priorChecks.Count; P001_changed_files=$priorStatus.changed_files; at_utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json | Set-Content -Encoding utf8 -LiteralPath "$stageRel/raw/BUILD_RECORDS.stdout.json"
Get-Content -LiteralPath "$stageRel/raw/BUILD_RECORDS.stdout.json"
if($mismatch -ne 0 -or $priorStatus.changed_files -ne 0){throw 'Input or P001 hash discrepancy; inspect before freezing.'}
