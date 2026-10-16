$ErrorActionPreference = 'Stop'
$c144Packet2 = Join-Path (Get-Location) 'results/c144/review_002'
$c144Ready2 = Join-Path $c144Packet2 'REVIEW_READY.json'
if (Test-Path -LiteralPath $c144Ready2) { throw 'review_002 is already frozen; refusing overwrite' }
$c144OldPacket = Join-Path (Get-Location) 'results/c144/review_001'
$c144OldReady = Join-Path $c144OldPacket 'REVIEW_READY.json'
if ((Get-FileHash -LiteralPath $c144OldReady -Algorithm SHA256).Hash.ToLowerInvariant() -ne 'e4a62d8c4399bf4ddca41737e6187dd69433b7941a26eab083029b3ac7f5d0be') { throw 'Frozen001 manifest changed' }
$c144OldManifest = Get-Content -LiteralPath $c144OldReady -Raw | ConvertFrom-Json
foreach ($c144OldFile in $c144OldManifest.files) {
    $c144OldPath = Join-Path $c144OldPacket $c144OldFile.path
    if ((Get-FileHash -LiteralPath $c144OldPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $c144OldFile.sha256) { throw "Frozen001 mismatch: $c144OldPath" }
}
$c144Utf8 = New-Object System.Text.UTF8Encoding($false)
$c144Sources2 = @()
function Copy-C144BoundFile([string]$Source,[string]$Relative,[string]$Role) {
    $c144Destination = Join-Path $c144Packet2 $Relative
    if (Test-Path -LiteralPath $c144Destination) { throw "Refusing overwrite: $c144Destination" }
    $c144Parent = Split-Path -Parent $c144Destination
    if (!(Test-Path -LiteralPath $c144Parent)) { New-Item -ItemType Directory -Path $c144Parent | Out-Null }
    Copy-Item -LiteralPath $Source -Destination $c144Destination
    [ordered]@{ packet_path=$Relative; workspace_source=$Source; role=$Role; sha256=(Get-FileHash -LiteralPath $Source -Algorithm SHA256).Hash.ToLowerInvariant(); bytes=(Get-Item -LiteralPath $Source).Length }
}
$c144Historical = Get-Content -LiteralPath 'results/c144/review_001/DEPENDENCY_BINDINGS.json' -Raw | ConvertFrom-Json
foreach ($c144HistoricalSource in $c144Historical.sources) {
    $c144SourcePath = Join-Path 'data/c144.refs' $c144HistoricalSource.original_binding.local_name
    if ((Get-FileHash -LiteralPath $c144SourcePath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $c144HistoricalSource.actual_sha256) { throw "Historical source mismatch: $c144SourcePath" }
    $c144Bound = Copy-C144BoundFile $c144SourcePath $c144HistoricalSource.packet_path 'carrying historical text or explicitly labeled return'
    $c144Bound.original_binding = $c144HistoricalSource.original_binding
    $c144Sources2 += $c144Bound
}
$c144PreviousNames = @('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md','DEPENDENCY_BINDINGS.json','REVIEW_READY.json','NATIVE_VERIFICATION.json','REQUEST.json','REQUEST_BINDING.json','NATIVE_RETURN_BINDING.json','OWNED_PROCESS_FINISHED.json')
foreach ($c144Name in $c144PreviousNames) {
    $c144Sources2 += Copy-C144BoundFile (Join-Path 'results/c144/review_001' $c144Name) ('dependencies/C144001/'+$c144Name) 'complete scoped predecessor proof or review provenance; no widening of verdict'
}
$c144Sources2 += Copy-C144BoundFile 'results/c144/ACCEPTANCE_PACKET_001.json' 'dependencies/C144001/ACCEPTANCE_PACKET_001.json' 'coordinator-owned scoped acceptance record'
$c144AuthorNames = @('DERIVATION_022_TILTED_EMPTY_DISK_FRONT.md','DERIVATION_023_SAME_Q_CLOSED_SOURCE_CONE.md')
foreach ($c144Name in $c144AuthorNames) {
    $c144Sources2 += Copy-C144BoundFile (Join-Path 'results/c144' $c144Name) ('author_inputs/'+$c144Name) 'new author proof reproduced completely in PROOF_PACKET_002.md'
}
foreach ($c144Number in @('011','012','013')) {
    $c144Name = 'COORDINATOR_MATH_NOTE_'+$c144Number+'.md'
    $c144Sources2 += Copy-C144BoundFile (Join-Path 'data/c144.refs' $c144Name) ('diagnostics/'+$c144Name) 'NONCARRYING unaccepted diagnostic; independently calculated in proof'
}
$c144ProofPath = Join-Path $c144Packet2 'PROOF_PACKET_002.md'
if (Test-Path -LiteralPath $c144ProofPath) { throw 'Refusing to overwrite proof002' }
$c144ProofText = "# Complete proof of T_Q_closed_cone`n`nAUTHOR_RESEARCH; no verdict is asserted for this packet. The exact independent statement is STATEMENT_PACKET_002.md. Part I proves the actual all-contact geometry; Part II supplies the full original-root/field match and complete closed-cone continuation. Both complete new calculations follow verbatim, so no claim in a coordinator note is an imported premise. The complete reverse-strip proof reused in Part II is supplied under dependencies/C144001/.`n`n## Part I: actual same-Q geometry`n`n"
$c144ProofText += Get-Content -LiteralPath 'results/c144/DERIVATION_022_TILTED_EMPTY_DISK_FRONT.md' -Raw
$c144ProofText += "`n`n## Part II: actual matching and full source data`n`n"
$c144ProofText += Get-Content -LiteralPath 'results/c144/DERIVATION_023_SAME_Q_CLOSED_SOURCE_CONE.md' -Raw
$c144ProofText += "`n`n## Scoped theorem conclusion`n`nPart I supplies the selected apex and every simultaneous transverse contact. Part II proves original-root and full-field matching, checks the real coordinate factors, adapts all used reverse-strip estimates with their changed inputs, pays every point of the closed positive-height cone, and glues its full germs with finite paid bounds. Together these prove precisely the candidate statement T_Q_closed_cone. They do not prove the subsequent forward relative Green transition, a terminal estimate, or T_QN. Independent disposition belongs to the outer coordinator; the same activation continues after this freeze.`n"
[IO.File]::WriteAllText($c144ProofPath,$c144ProofText,$c144Utf8)
$c144Bindings2 = [ordered]@{ activation='C144_20261016T111533Z'; packet='review_002'; prior_manifest_sha256='e4a62d8c4399bf4ddca41737e6187dd69433b7941a26eab083029b3ac7f5d0be'; sources=$c144Sources2 }
[IO.File]::WriteAllText((Join-Path $c144Packet2 'DEPENDENCY_BINDINGS.json'),($c144Bindings2 | ConvertTo-Json -Depth 14)+[Environment]::NewLine,$c144Utf8)
$c144Files2 = @(Get-ChildItem -LiteralPath $c144Packet2 -File -Recurse | Sort-Object FullName | ForEach-Object {
    [ordered]@{ path=$_.FullName.Substring($c144Packet2.Length+1).Replace('\','/'); bytes=$_.Length; sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() }
})
$c144Manifest2 = [ordered]@{
    activation='C144_20261016T111533Z'; packet='review_002'; created_utc=[DateTime]::UtcNow.ToString('o'); verdict='CHECKPOINT'; status='AUTHOR_RESEARCH_REVIEW_READY'; RH_MODE='RETHLAS_ONLY'; theorem='T_Q_closed_cone'; statement='STATEMENT_PACKET_002.md'; proof='PROOF_PACKET_002.md'; dependencies='DEPENDENCIES_PACKET_002.md'; files=$c144Files2; T_QN='UNRESOLVED'; native_review_requested_by_author=$false; native_review_result=$null; publisher='outer coordinator only'; frozen_review001_unchanged=$true; first_open_arrow='Complete actual forward relative Green transport paying new source footprint and all plane/cap/rim/period terms, or a strict terminal two-phase budget.'; exclusions=@('h=0 or T0=0 endpoint','uniform apex or T0 family bounds','automatic enlargement of every005 output ball or collar','complete forward Green chain','new forward escape target','far-core arrival','strict endpoint budget','new competitor exclusion','T_QN','new independent acceptance')
}
[IO.File]::WriteAllText($c144Ready2,($c144Manifest2 | ConvertTo-Json -Depth 16)+[Environment]::NewLine,$c144Utf8)
$c144Checks2 = @(Get-ChildItem -LiteralPath $c144Packet2 -File -Recurse | Sort-Object FullName | ForEach-Object {
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.FullName.Substring($c144Packet2.Length+1).Replace('\','/')
})
[IO.File]::WriteAllText((Join-Path $c144Packet2 'CHECKSUMS.sha256'),($c144Checks2 -join [Environment]::NewLine)+[Environment]::NewLine,$c144Utf8)
[ordered]@{packet='results/c144/review_002';files=$c144Files2.Count;manifest_sha256=(Get-FileHash -LiteralPath $c144Ready2 -Algorithm SHA256).Hash.ToLowerInvariant();submitted=$false;prior_frozen_files_unchanged=$true} | ConvertTo-Json
