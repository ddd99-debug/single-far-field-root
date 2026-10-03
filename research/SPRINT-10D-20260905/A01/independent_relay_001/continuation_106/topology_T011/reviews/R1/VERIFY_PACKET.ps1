param([string]$PacketRelative = 'results/c018_topology/T011/packet01')
$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$packet = [IO.Path]::GetFullPath((Join-Path $workspace $PacketRelative))
if (-not $packet.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Packet outside workspace' }
$binding = Get-Content -LiteralPath (Join-Path $packet 'BINDING.json') -Raw | ConvertFrom-Json
$rows = @($binding.files | ForEach-Object {
    $item = Get-Item -LiteralPath (Join-Path $packet $_.path)
    $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    [pscustomobject]@{path=$_.path; bytes=$item.Length; sha256=$hash; expected_sha256=$_.sha256; match=($hash -eq $_.sha256 -and $item.Length -eq $_.bytes)}
})
$bindingItem = Get-Item -LiteralPath (Join-Path $packet 'BINDING.json')
$rows += [pscustomobject]@{path='BINDING.json';bytes=$bindingItem.Length;sha256=(Get-FileHash -LiteralPath $bindingItem.FullName -Algorithm SHA256).Hash.ToLowerInvariant();expected_sha256=$null;match=$null}
$full = [IO.File]::ReadAllText((Join-Path $packet 'FULL_PROOF.md'))
$source = [IO.File]::ReadAllText((Join-Path $packet 'dependencies/torus_operator.tex'))
$embedded = [regex]::Match($full, '(?s)```tex\r?\n(.*?)\r?\n```').Groups[1].Value
[pscustomobject]@{
    checked_utc=[DateTime]::UtcNow.ToString('o')
    packet=$PacketRelative
    files=$rows
    all_listed_files_match=(@($rows | Where-Object {$_.match -eq $false}).Count -eq 0)
    embedded_source_equals_standalone_except_terminal_whitespace=($embedded.TrimEnd() -ceq $source.TrimEnd())
    proof_a_in_full=$full.Contains([IO.File]::ReadAllText((Join-Path $packet 'PROOF_A.md')).TrimEnd())
    proof_b_in_full=$full.Contains([IO.File]::ReadAllText((Join-Path $packet 'PROOF_B.md')).TrimEnd())
    statement_in_full=$full.Contains([IO.File]::ReadAllText((Join-Path $packet 'STATEMENT.md')).TrimEnd())
} | ConvertTo-Json -Depth 5