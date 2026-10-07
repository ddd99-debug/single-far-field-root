$ErrorActionPreference='Stop'
$old='results/c018_topology/T030/candidate001'
$new='results/c018_topology/T030/candidate002'
$nl=[Environment]::NewLine
if(Test-Path -LiteralPath $new){throw 'Refuse existing candidate002'}
New-Item -ItemType Directory -Path $new | Out-Null
Get-ChildItem -LiteralPath $old -File | Where-Object {$_.Name -ne 'FROZEN_BINDING.json'} | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $new $_.Name)}
Copy-Item -LiteralPath (Join-Path $old 'dependencies') -Destination $new -Recurse
Copy-Item -LiteralPath (Join-Path $old 'priors') -Destination $new -Recurse
$s=Get-Content -LiteralPath (Join-Path $new 'STATEMENT.md') -Raw
$clause='4. Let L=Delta+k^2. If a REAL chi in C_c^infinity(R3) satisfies L(chi V)=chi L V as distributions, then chi is one real constant b on S and chi V=bV. This concerns exact scalar localization with no additional volume commutator, not arbitrary physical geometry changes.'
$s=$s.Replace('## Exact scope',$clause+$nl+$nl+'## Exact scope')
$s=$s.Replace('Only conclusions1-3','Only conclusions1-4')
[IO.File]::WriteAllText((Join-Path (Get-Location).Path (Join-Path $new 'STATEMENT.md')),$s,[Text.UTF8Encoding]::new($false))
$p=Get-Content -LiteralPath (Join-Path $new 'PROOF.md') -Raw
$insert=Get-Content -LiteralPath 'results/c018_topology/T030/evidence/CANDIDATE002_PROOF_INSERT.md' -Raw
$p=$p.Replace('## 8. What the proof does not supply',$insert+$nl+'## 9. What the proof does not supply')
[IO.File]::WriteAllText((Join-Path (Get-Location).Path (Join-Path $new 'PROOF.md')),$p,[Text.UTF8Encoding]::new($false))
$d=Get-Content -LiteralPath (Join-Path $new 'DEPENDENCIES.md') -Raw
$d=$d.Replace('conclusions1-3','conclusions1-4')
$d += $nl+'The real scalar-localization clause additionally uses the fully printed Sobolev product identity div(|V|^2 grad chi)=Re(conjugate(V) C_chi), real weighted energy, and the same actual single-source comparison. This is a scoped application, not a new proof method or quantitative correction bound.'+$nl
[IO.File]::WriteAllText((Join-Path (Get-Location).Path (Join-Path $new 'DEPENDENCIES.md')),$d,[Text.UTF8Encoding]::new($false))
Get-ChildItem -LiteralPath $new -File | Select-Object Name,Length | ConvertTo-Json

