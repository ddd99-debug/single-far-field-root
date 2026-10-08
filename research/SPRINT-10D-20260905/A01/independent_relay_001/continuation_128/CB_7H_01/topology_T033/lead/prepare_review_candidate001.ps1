$ErrorActionPreference = 'Stop'
$taskRoot = Join-Path (Get-Location) 'results/c018_topology/T033'
$packetRoot = Join-Path $taskRoot 'review_candidate001'
if (Test-Path -LiteralPath $packetRoot) { throw 'Packet already exists; do not overwrite.' }
New-Item -ItemType Directory -Path $packetRoot | Out-Null
$utf8 = [System.Text.UTF8Encoding]::new($false)
function Read-Part([string]$name,[string]$start,[string]$end) {
  $path = Join-Path $taskRoot ('route_D/second_author/' + $name)
  $body = [IO.File]::ReadAllText($path)
  $a=$body.IndexOf($start); $b=$body.IndexOf($end,$a)
  if ($a -lt 0 -or $b -le $a) { throw ('Missing section markers: '+$name) }
  return $body.Substring($a,$b-$a).Trim()
}
$part1=Read-Part 'D2_001_FULL_ARRAY_COERCIVITY.md' '## 1.' '## 9.'
$part2=Read-Part 'D2_003_BOUND_CHECKS_AND_SOURCE_PROFILE.md' '## 1.' '## 2.'
$part3=Read-Part 'D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md' '## 1.' '## 5.'
$part4=Read-Part 'D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md' '## 6.' '## 7.'
$part5=Read-Part 'D2_007_UNIFORM_RADIUS_MODE_SOURCE_SUPPRESSION.md' '## 1.' '## 8.'
$header=@'
# Complete candidate proof: finite commensurate arrays and their actual-source radius mode

This is a submitted-to-native-review candidate, not a review verdict. The exact statement is STATEMENT.md. The proof below supplies the full finite trace-space operator, its physical identification, full radiation bound, actual original-plane source trial, and the uniform radius-mode conclusion. Old/new source densities are not free physical controls. All statements are for disconnected finite additions; no whole-CB endpoint is claimed.

The original module numbering is retained for reproducible cross-references. In this packet, D2_001 means PartI, D2_003 section1 means PartII, D2_004 means PartsIII–IV, and D2_007 means PartV. References to D2_002's elementary finite-N bounded output in PartIII require only its displayed smooth-kernel formula (1.1): for a fixed finite N every observation kernel is smooth on the compact sphere product, so X-to-L2 boundedness follows directly by duality. No result of D2_002, D2_005, D2_006, or a prior verdict is required. PartIV's complete reciprocity/source expansion supplies the remainder used in PartV. The shared cap in PartV strengthens the initial PartI cap to a<=1/4; this is a lawful fixed choice, not a radius adjustment during the limit.

Existence of a fixed-background outgoing Dirichlet solution and bounded separated traces is reconstructed in PartI section6. The classical Fredholm, elliptic regularity, Green jump, Rellich, and unique-continuation ingredients are separately identified in DEPENDENCIES.md for the reviewers to check; no many-obstacle or real-control inverse is imported.

'@
$proof=$header+"`n# Part I — complete finite operator`n`n"+$part1+"`n`n# Part II — exact compact remainder constant`n`n"+$part2+"`n`n# Part III — complete imaginary operator and radiation`n`n"+$part3+"`n`n# Part IV — exact paired source transfer`n`n"+$part4+"`n`n# Part V — uniform original-plane source response`n`n"+$part5+"`n"
[IO.File]::WriteAllText((Join-Path $packetRoot 'PROOF.md'),$proof,$utf8)
$sources=@('D2_001_FULL_ARRAY_COERCIVITY.md','D2_003_BOUND_CHECKS_AND_SOURCE_PROFILE.md','D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md','D2_007_UNIFORM_RADIUS_MODE_SOURCE_SUPPRESSION.md')
$binding=foreach($name in $sources){$p=Join-Path $taskRoot ('route_D/second_author/'+$name);[pscustomobject]@{path=$p;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $p).Length}}
[IO.File]::WriteAllText((Join-Path $packetRoot 'AUTHOR_SOURCE_BINDING.json'),($binding|ConvertTo-Json -Depth 6),$utf8)
[pscustomobject]@{packet=$packetRoot;proof_bytes=([IO.FileInfo](Join-Path $packetRoot 'PROOF.md')).Length;proof_sha256=(Get-FileHash -LiteralPath (Join-Path $packetRoot 'PROOF.md') -Algorithm SHA256).Hash.ToLower()}|ConvertTo-Json
