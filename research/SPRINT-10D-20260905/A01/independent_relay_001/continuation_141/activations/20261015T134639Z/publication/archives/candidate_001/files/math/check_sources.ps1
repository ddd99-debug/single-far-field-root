$ErrorActionPreference = 'Stop'
$c141Root = (Get-Location).Path
$c141Refs = Join-Path $c141Root 'data/c141.refs'
$c141Out = Join-Path $c141Root 'results/c141'
$c141Utf8 = New-Object System.Text.UTF8Encoding($false)

function Get-C141Measure([string]$Path) {
    $bytes = [System.IO.File]::ReadAllBytes($Path)
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    $sha1 = [System.Security.Cryptography.SHA1]::Create()
    try {
        $head = [System.Text.Encoding]::ASCII.GetBytes('blob ' + $bytes.Length + [char]0)
        $blob = New-Object byte[] ($head.Length + $bytes.Length)
        [System.Buffer]::BlockCopy($head, 0, $blob, 0, $head.Length)
        [System.Buffer]::BlockCopy($bytes, 0, $blob, $head.Length, $bytes.Length)
        return [ordered]@{
            bytes = $bytes.Length
            sha256 = [System.BitConverter]::ToString($sha256.ComputeHash($bytes)).Replace('-', '').ToLowerInvariant()
            git_blob_sha1 = [System.BitConverter]::ToString($sha1.ComputeHash($blob)).Replace('-', '').ToLowerInvariant()
        }
    } finally {
        $sha256.Dispose()
        $sha1.Dispose()
    }
}

$binding = [System.IO.File]::ReadAllText((Join-Path $c141Refs 'SOURCE_BINDINGS.json')) | ConvertFrom-Json
$checks = foreach ($entry in $binding.sources) {
    $measured = Get-C141Measure (Join-Path $c141Refs $entry.local_name)
    [ordered]@{
        local_name = $entry.local_name
        ref = $entry.ref
        path = $entry.path
        declared_bytes = $entry.bytes
        declared_sha256 = $entry.sha256
        declared_git_blob_sha1 = $entry.git_blob_sha1
        measured = $measured
        matches = ($measured.bytes -eq $entry.bytes -and $measured.sha256 -eq $entry.sha256 -and $measured.git_blob_sha1 -eq $entry.git_blob_sha1)
    }
}
$req = [System.IO.File]::ReadAllText((Join-Path $c141Refs 'C048_req1.json')) | ConvertFrom-Json
$exact = [ordered]@{
    statement_matches = ($req.statement -ceq [System.IO.File]::ReadAllText((Join-Path $c141Refs 'C048_S.md')))
    proof_matches = ($req.proof -ceq [System.IO.File]::ReadAllText((Join-Path $c141Refs 'C048_P.md')))
}
$notes = foreach ($item in (Get-ChildItem -LiteralPath $c141Refs -Filter 'COORDINATOR_*' -File | Sort-Object Name)) {
    [ordered]@{ local_name = $item.Name; status = 'AUTHOR_RESEARCH_NOT_ACCEPTED'; measured = (Get-C141Measure $item.FullName) }
}
$allMatch = @($checks | Where-Object { -not $_.matches }).Count -eq 0
$result = [ordered]@{
    claim = 'Local bytes match supplied fixed bindings; no fresh remote authentication claimed.'
    all_match = $allMatch
    sources = @($checks)
    C048_request_1 = $exact
    coordinator_notes = @($notes)
    input = [ordered]@{ local_name = 'data/c141.md'; measured = (Get-C141Measure (Join-Path $c141Root 'data/c141.md')) }
}
[System.IO.File]::WriteAllText((Join-Path $c141Out 'SOURCE_CHECK.json'), ($result | ConvertTo-Json -Depth 20) + "`n", $c141Utf8)
$summary = [ordered]@{ all_match = $allMatch; count = @($checks).Count; C048_request_1 = $exact; coordinator_notes = @($notes).Count }
$summary | ConvertTo-Json -Depth 5
if (-not $allMatch -or -not $exact.statement_matches -or -not $exact.proof_matches) { exit 1 }
