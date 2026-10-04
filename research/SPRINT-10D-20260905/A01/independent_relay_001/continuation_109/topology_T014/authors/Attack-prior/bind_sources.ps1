$ErrorActionPreference = 'Stop'
$roleDir = 'results/c018_topology/T014/authors/Attack-prior'
$records = @()
$wantedOids = @('1c2a7b3f76f9db7ebae46a7612f3db2cd6011840','581590388b33f6ff83e74c2655da0d5f41d08e81')
foreach ($oid in $wantedOids) {
    $indexText = rg -F ('"blob_oid": "' + $oid + '"') inputs/c107/BLOB_INDEX.jsonl
    $entry = $indexText | ConvertFrom-Json
    if (@($entry).Count -ne 1) { throw 'Expected one exact blob index entry' }
    $item = Get-Item -LiteralPath $entry.staged_path
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $entry.staged_path).Hash.ToLowerInvariant()
    $records += [pscustomobject]@{path=$entry.staged_path;blob_oid=$oid;expected_sha256=$entry.sha256;actual_sha256=$actual;bytes=$item.Length;match=($actual -eq $entry.sha256 -and $item.Length -eq $entry.bytes);minimal_locatable_commits=$entry.minimal_locatable_commits;pre_C106_reachable=$entry.pre_C106_reachable}
}
$publicManifest = Get-Content -Raw -LiteralPath inputs/c109/public/MANIFEST.json | ConvertFrom-Json
foreach ($entry in $publicManifest) {
    foreach ($kind in @('pdf','text')) {
        $path = $entry.($kind+'_path')
        $item = Get-Item -LiteralPath $path
        $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant()
        $expected = $entry.($kind+'_sha256')
        $records += [pscustomobject]@{path=$path;expected_sha256=$expected;actual_sha256=$actual;bytes=$item.Length;match=($actual -eq $expected -and $item.Length -eq $entry.($kind+'_bytes'));local_only=$true;hash_check_is_not_read=$true}
    }
}
$draftPath = 'results/c018_topology/T014/lead/CRITICAL_COLLAR_DRAFT002.md'
$draftHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $draftPath).Hash.ToLowerInvariant()
$records += [pscustomobject]@{path=$draftPath;expected_sha256='ef5af4098813df358728ade3b1289fb6dc4437191f7cd6ee97acce94b733c692';actual_sha256=$draftHash;match=($draftHash -eq 'ef5af4098813df358728ade3b1289fb6dc4437191f7cd6ee97acce94b733c692');status='AUTHOR_RESEARCH'}
$json = ConvertTo-Json -InputObject $records -Depth 6
Set-Content -LiteralPath ($roleDir+'/SUPPLEMENTAL_BINDINGS.json') -Value $json -Encoding utf8
Set-Content -LiteralPath ($roleDir+'/BIND_SOURCES_RETURN.json') -Value $json -Encoding utf8
$json
if (@($records | Where-Object { -not $_.match }).Count -gt 0) { throw 'A source binding differs' }
