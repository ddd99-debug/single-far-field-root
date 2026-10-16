$ErrorActionPreference = 'Stop'
$c144Packet = Join-Path (Get-Location) 'results/c144/review_001'
$c144Ready = Join-Path $c144Packet 'REVIEW_READY.json'
if (Test-Path -LiteralPath $c144Ready) { throw 'review_001 is already frozen; do not overwrite' }
$c144Original = 'results/c144/DERIVATION_017_REVERSE_NULL_SOURCE_GERMS.md'
$c144OriginalHash = (Get-FileHash -LiteralPath $c144Original -Algorithm SHA256).Hash.ToLowerInvariant()
if ($c144OriginalHash -ne '9904608e5915340c6b090d303b17d1b1f9e65f3d2d8d063a48b908867fd3e296') { throw 'Original017 bytes changed' }
$c144Names = @('C143_STATEMENT_PACKET_002.md','C143_PROOF_PACKET_002.md','C143_DEPENDENCIES_PACKET_002.md','C143_STATEMENT_PACKET_005.md','C143_PROOF_PACKET_005.md','C143_DEPENDENCIES_PACKET_005.md','C048_P.md','C143_ACCEPTANCE_PACKET_002.json','C143_review_002_ACTUAL_RESPONSE.json','C143_ACCEPTANCE_PACKET_005.json','C143_review_005_ACTUAL_RESPONSE.json')
$c144Bindings = (Get-Content -LiteralPath 'data/c144.refs/SOURCE_BINDINGS.json' -Raw | ConvertFrom-Json).sources
$c144Deps = Join-Path $c144Packet 'dependencies'
New-Item -ItemType Directory -Path $c144Deps -ErrorAction Stop | Out-Null
$c144Selected = @()
foreach ($c144Name in $c144Names) {
    $c144Source = Join-Path 'data/c144.refs' $c144Name
    $c144Entry = @($c144Bindings | Where-Object { $_.local_name -eq $c144Name })
    if ($c144Entry.Count -ne 1) { throw "Missing or duplicate source binding: $c144Name" }
    $c144Hash = (Get-FileHash -LiteralPath $c144Source -Algorithm SHA256).Hash.ToLowerInvariant()
    $c144Bytes = (Get-Item -LiteralPath $c144Source).Length
    if ($c144Hash -ne $c144Entry[0].sha256 -or $c144Bytes -ne $c144Entry[0].bytes) { throw "Source binding mismatch: $c144Name" }
    $c144Target = Join-Path $c144Deps $c144Name
    if (Test-Path -LiteralPath $c144Target) { throw "Refusing overwrite: $c144Target" }
    Copy-Item -LiteralPath $c144Source -Destination $c144Target
    $c144Selected += [ordered]@{ packet_path="dependencies/$c144Name"; original_binding=$c144Entry[0]; actual_sha256=$c144Hash; actual_bytes=$c144Bytes }
}
$c144Utf8 = New-Object System.Text.UTF8Encoding($false)
$c144DepsJson = [ordered]@{ activation='C144_20261016T111533Z'; sources=$c144Selected; historical017_sha256=$c144OriginalHash } | ConvertTo-Json -Depth 12
[IO.File]::WriteAllText((Join-Path $c144Packet 'DEPENDENCY_BINDINGS.json'), $c144DepsJson+[Environment]::NewLine, $c144Utf8)
$c144Files = @(Get-ChildItem -LiteralPath $c144Packet -File -Recurse | Sort-Object FullName | ForEach-Object {
    $c144Rel = $_.FullName.Substring($c144Packet.Length+1).Replace('\','/')
    [ordered]@{ path=$c144Rel; bytes=$_.Length; sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() }
})
$c144Manifest = [ordered]@{
    activation='C144_20261016T111533Z'; packet='review_001'; created_utc=[DateTime]::UtcNow.ToString('o'); verdict='CHECKPOINT'; status='AUTHOR_RESEARCH_REVIEW_READY'; RH_MODE='RETHLAS_ONLY'; theorem='T_RN_transverse'; statement='STATEMENT_PACKET_001.md'; proof='PROOF_PACKET_001.md'; dependencies='DEPENDENCIES_PACKET_001.md'; files=$c144Files; T_QN='UNRESOLVED'; native_review_requested_by_author=$false; native_review_result=$null; publisher='outer coordinator only'; frozen_original017_sha256=$c144OriginalHash; first_open_arrow='Complete actual relative Green transition with original plane charge and all compensating faces to a genuinely new forward target region.'; exclusions=@('critical-height contact nu_D(a).n=0','h=0 endpoint','automatic enlargement of the actual005 ball','forward-chain successor','finite-endpoint estimate','T_QN proof','independent acceptance')
}
[IO.File]::WriteAllText($c144Ready, ($c144Manifest | ConvertTo-Json -Depth 14)+[Environment]::NewLine, $c144Utf8)
$c144Checks = @(Get-ChildItem -LiteralPath $c144Packet -File -Recurse | Sort-Object FullName | ForEach-Object {
    $c144Rel = $_.FullName.Substring($c144Packet.Length+1).Replace('\','/')
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$c144Rel
})
[IO.File]::WriteAllText((Join-Path $c144Packet 'CHECKSUMS.sha256'), ($c144Checks -join [Environment]::NewLine)+[Environment]::NewLine, $c144Utf8)
[ordered]@{ packet='results/c144/review_001'; files=$c144Files.Count; manifest_sha256=(Get-FileHash -LiteralPath $c144Ready -Algorithm SHA256).Hash.ToLowerInvariant(); original017_unchanged=$true; submitted=$false } | ConvertTo-Json
