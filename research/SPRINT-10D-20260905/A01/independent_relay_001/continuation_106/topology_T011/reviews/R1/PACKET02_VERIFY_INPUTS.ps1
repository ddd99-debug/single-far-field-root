$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$p1 = Join-Path $workspace 'results/c018_topology/T011/packet01'
$p2 = Join-Path $workspace 'results/c018_topology/T011/packet02'
$binding = Get-Content -LiteralPath (Join-Path $p2 'BINDING.json') -Raw | ConvertFrom-Json
$files = @($binding.files | ForEach-Object {
  $f = Get-Item -LiteralPath (Join-Path $p2 $_.path)
  $hash = (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  [pscustomobject]@{path=$_.path;bytes=$f.Length;sha256=$hash;expected_sha256=$_.sha256;matches_binding=($hash -eq $_.sha256 -and $f.Length -eq $_.bytes)}
})
$bf = Get-Item -LiteralPath (Join-Path $p2 'BINDING.json')
$files += [pscustomobject]@{path='BINDING.json';bytes=$bf.Length;sha256=(Get-FileHash -LiteralPath $bf.FullName -Algorithm SHA256).Hash.ToLowerInvariant();expected_sha256=$null;matches_binding=$null}
$equivalence = @('PROOF_A.md','PROOF_B.md','dependencies/torus_operator.tex') | ForEach-Object {
  $left=[IO.File]::ReadAllBytes((Join-Path $p1 $_)); $right=[IO.File]::ReadAllBytes((Join-Path $p2 $_))
  $equal=($left.Length -eq $right.Length)
  if ($equal) { for ($i=0;$i -lt $left.Length;$i++) { if ($left[$i] -ne $right[$i]) { $equal=$false; break } } }
  [pscustomobject]@{path=$_;packet01_bytes=$left.Length;packet02_bytes=$right.Length;byte_equal=$equal;packet01_sha256=(Get-FileHash -LiteralPath (Join-Path $p1 $_) -Algorithm SHA256).Hash.ToLowerInvariant();packet02_sha256=(Get-FileHash -LiteralPath (Join-Path $p2 $_) -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$full=[IO.File]::ReadAllText((Join-Path $p2 'FULL_PROOF.md'))
$source=[IO.File]::ReadAllText((Join-Path $p2 'dependencies/torus_operator.tex'))
$embedded=[regex]::Match($full,'(?s)```tex\r?\n(.*?)\r?\n```').Groups[1].Value
$inclusion = @('STATEMENT.md','DEPENDENCY_SCOPE.md','PROOF_A.md','PROOF_B.md','PROOF_C.md') | ForEach-Object {
  [pscustomobject]@{path=$_;contained_in_full=$full.Contains([IO.File]::ReadAllText((Join-Path $p2 $_)).TrimEnd())}
}
$s1=[IO.File]::ReadAllText((Join-Path $p1 'STATEMENT.md'));$s2=[IO.File]::ReadAllText((Join-Path $p2 'STATEMENT.md'))
$partA1=[regex]::Match($s1,'(?s)## A\..*?(?=## B\.)').Value;$partA2=[regex]::Match($s2,'(?s)## A\..*?(?=## B\.)').Value
$partB1=[regex]::Match($s1,'(?s)## B\..*?(?=## Scope)').Value;$partB2=[regex]::Match($s2,'(?s)## B\..*?(?=## C\.)').Value
$reportPath=Join-Path $workspace 'results/c018_topology/T011/reviews/R1/FIRST_REPORT.md'
$reportHash=(Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$oldManifest=Join-Path $workspace 'results/c018_topology/T011/reviews/R1/CHECKSUMS.sha256'
$oldArtifacts = @(Get-Content -LiteralPath $oldManifest | ForEach-Object {
  $parts=$_ -split '  ',2
  $actual=(Get-FileHash -LiteralPath (Join-Path (Split-Path $oldManifest) $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  [pscustomobject]@{path=$parts[1];sha256=$actual;matches_packet01_closeout=($actual -eq $parts[0])}
})
[pscustomobject]@{
  checked_utc=[DateTime]::UtcNow.ToString('o');packet='packet02';files=$files
  source_and_proof_byte_equivalence=$equivalence
  complete_text_inclusion=$inclusion
  embedded_torus_source_equals_standalone_except_terminal_whitespace=($embedded.TrimEnd() -ceq $source.TrimEnd())
  part_a_statement_unchanged=($partA1 -ceq $partA2)
  part_b_statement_unchanged=($partB1 -ceq $partB2)
  statement_matches_assignment=($files[0].sha256 -eq '33c80298592b2b733a296db831a53b494d01a8dad3dde3a0647667f73d0d7d60')
  full_proof_matches_assignment=((Get-FileHash -LiteralPath (Join-Path $p2 'FULL_PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant() -eq '66fe4ae0b08686269e3e3ec97fd5b30260e601f55125352e06957c343e727291')
  packet01_first_report_sha256=$reportHash
  packet01_first_report_unchanged=($reportHash -eq '1e3046b9df567e494f33a8efde83f5a7a3d29fb90cf222421204656ccb8d24ac')
  packet01_review_artifacts=$oldArtifacts
} | ConvertTo-Json -Depth 7