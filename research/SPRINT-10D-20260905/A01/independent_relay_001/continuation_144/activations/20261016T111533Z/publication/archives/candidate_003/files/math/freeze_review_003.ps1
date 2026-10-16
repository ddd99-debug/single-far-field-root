$ErrorActionPreference = 'Stop'
$taskRoot3 = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$packetRoot3 = Join-Path $PSScriptRoot 'review_003'
$readyPath3 = Join-Path $packetRoot3 'REVIEW_READY.json'
if (Test-Path -LiteralPath $readyPath3) { throw 'review_003 already frozen; refusing overwrite' }
& (Join-Path $PSScriptRoot 'verify_c144_frozen.ps1')
$priorAudit3 = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'FINAL_BYTE_AUDIT.json') -Raw | ConvertFrom-Json
if ($priorAudit3.mismatch_count -ne 0) { throw 'Prior frozen byte check failed' }
$utf8Encoding3 = [Text.UTF8Encoding]::new($false)
$bindings3 = [System.Collections.Generic.List[object]]::new()
function Copy-Bound003([string]$sourcePath3,[string]$packetPath3,[string]$role3) {
    $sourceResolved3 = (Resolve-Path -LiteralPath $sourcePath3).Path
    if (-not $sourceResolved3.StartsWith($taskRoot3 + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside authorized workspace' }
    $destination3 = Join-Path $packetRoot3 $packetPath3
    if (Test-Path -LiteralPath $destination3) { throw "Refusing overwrite: $packetPath3" }
    $parent3 = Split-Path -Parent $destination3
    if (-not (Test-Path -LiteralPath $parent3)) { New-Item -ItemType Directory -Path $parent3 | Out-Null }
    Copy-Item -LiteralPath $sourceResolved3 -Destination $destination3
    $sourceHash3 = (Get-FileHash -LiteralPath $sourceResolved3 -Algorithm SHA256).Hash.ToLowerInvariant()
    $copyHash3 = (Get-FileHash -LiteralPath $destination3 -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($sourceHash3 -ne $copyHash3) { throw "Copy mismatch: $packetPath3" }
    $bindings3.Add([ordered]@{
        packet_path=$packetPath3.Replace('\','/')
        workspace_source=$sourceResolved3.Substring($taskRoot3.Length+1).Replace('\','/')
        role=$role3
        bytes=(Get-Item -LiteralPath $sourceResolved3).Length
        sha256=$sourceHash3
    })
}
$priorRoot3 = Join-Path $PSScriptRoot 'review_002'
foreach ($file3 in (Get-ChildItem -LiteralPath $priorRoot3 -Recurse -File | Sort-Object FullName)) {
    $relative3 = $file3.FullName.Substring($priorRoot3.Length+1).Replace('\','/')
    Copy-Bound003 $file3.FullName ('dependencies/C144002/'+$relative3) 'complete accepted predecessor packet, its carrying dependencies and actual review provenance; scopes unchanged'
}
Copy-Bound003 (Join-Path $PSScriptRoot 'ACCEPTANCE_PACKET_002.json') 'dependencies/C144002/ACCEPTANCE_PACKET_002.json' 'coordinator-owned scoped native acceptance'
foreach ($authorFile3 in @('DERIVATION_020_COMPLETE_CAUCHY_CYCLE.md','DERIVATION_024_ACTUAL_CONE_TRACE_AND_CURTAIN.md','DERIVATION_028_ADAPTIVE_CYCLE_SOURCE_NORM.md')) {
    Copy-Bound003 (Join-Path $PSScriptRoot $authorFile3) ('author_inputs/'+$authorFile3) 'original author calculation; exact used portions fully assembled in proof003; no independent verdict inherited'
}
$bindingObject3 = [ordered]@{
    activation='C144_20261016T111533Z'
    packet='review_003'
    prior_review002_manifest_sha256='f8e3156b7f5e83f63e9932c880c23e6a878edab93e6c108e0bda2c0f0481b30b'
    original_historical_commits_paths_hashes='retained in the complete nested DEPENDENCY_BINDINGS.json files'
    sources=$bindings3
}
[IO.File]::WriteAllText((Join-Path $packetRoot3 'DEPENDENCY_BINDINGS.json'),($bindingObject3 | ConvertTo-Json -Depth 12)+[Environment]::NewLine,$utf8Encoding3)
$packetFiles3 = @(Get-ChildItem -LiteralPath $packetRoot3 -File -Recurse | Sort-Object FullName | ForEach-Object {
    [ordered]@{path=$_.FullName.Substring($packetRoot3.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$manifest3 = [ordered]@{
    activation='C144_20261016T111533Z';packet='review_003';created_utc=[DateTime]::UtcNow.ToString('o')
    verdict='CHECKPOINT';status='AUTHOR_RESEARCH_REVIEW_READY';RH_MODE='RETHLAS_ONLY';HISTORY_VISIBILITY='V2_FULL_HISTORY'
    theorem='T_actual_cycle_bound';statement='STATEMENT_PACKET_003.md';proof='PROOF_PACKET_003.md';dependencies='DEPENDENCIES_PACKET_003.md'
    files=$packetFiles3;T_QN='UNRESOLVED';native_review_requested_by_author=$false;native_review_result=$null
    review_owner='outer coordinator only';publication_owner='outer coordinator only';frozen001_002_unchanged=$true
    task_norm='integral ((1+kappa)|f|+|grad f|) dA_H'
    scope='Uniform actual SUPPORT and SOURCE norm for complete matched local two-disk/rim cycles and fixed outer compensation, despite shrinking source radii.'
    exclusions=@('target arrival','new forward target','uniform holomorphic base radius','h=0 or T0=0 germ','arbitrary period classification','complete forward transfer','fixed far-core representation','strict endpoint budget','T_QN')
    first_open_arrow='Complete same-field relative Green transfer to a genuinely new forward target, with every source face, derivative layer, root cut, period and original plane charge paid.'
}
[IO.File]::WriteAllText($readyPath3,($manifest3 | ConvertTo-Json -Depth 14)+[Environment]::NewLine,$utf8Encoding3)
$checksums3 = @(Get-ChildItem -LiteralPath $packetRoot3 -Recurse -File | Sort-Object FullName | ForEach-Object {
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.FullName.Substring($packetRoot3.Length+1).Replace('\','/')
})
[IO.File]::WriteAllText((Join-Path $packetRoot3 'CHECKSUMS.sha256'),($checksums3 -join [Environment]::NewLine)+[Environment]::NewLine,$utf8Encoding3)
$frozenMismatch3 = @($packetFiles3 | Where-Object { (Get-FileHash -LiteralPath (Join-Path $packetRoot3 $_.path) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $_.sha256 })
if ($frozenMismatch3.Count -gt 0) { throw 'New packet byte mismatch' }
[ordered]@{
    packet='results/c144/review_003';files=$packetFiles3.Count;manifest_sha256=(Get-FileHash -LiteralPath $readyPath3 -Algorithm SHA256).Hash.ToLowerInvariant()
    statement_sha256=(Get-FileHash -LiteralPath (Join-Path $packetRoot3 'STATEMENT_PACKET_003.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    proof_sha256=(Get-FileHash -LiteralPath (Join-Path $packetRoot3 'PROOF_PACKET_003.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    dependencies_sha256=(Get-FileHash -LiteralPath (Join-Path $packetRoot3 'DEPENDENCIES_PACKET_003.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    mismatch_count=$frozenMismatch3.Count;author_submitted=$false;native_verdict=$null
} | ConvertTo-Json
