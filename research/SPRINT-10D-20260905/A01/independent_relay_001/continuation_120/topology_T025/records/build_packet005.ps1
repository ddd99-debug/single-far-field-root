$ErrorActionPreference='Stop'
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$old=Join-Path $base 'review_packet004'
$new=Join-Path $base 'review_packet005'
if(Test-Path -LiteralPath $new){throw 'packet005 already exists'}
New-Item -ItemType Directory -Path $new | Out-Null
$enc=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath $old -File -Filter '*.md' | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $new $_.Name)}
Copy-Item -LiteralPath (Join-Path $base 'lead/009_COMPLETE_AXIAL_SIGN_OBSTRUCTION.md') -Destination (Join-Path $new 'PROOF_D.md')
Copy-Item -LiteralPath (Join-Path $base 'lead/009_STATEMENT_D.md') -Destination (Join-Path $new 'STATEMENT_D.md')
Copy-Item -LiteralPath (Join-Path $base 'lead/009_DEPENDENCIES_D.md') -Destination (Join-Path $new 'DEPENDENCIES_D.md')
$p=Join-Path $new 'STATEMENT.md'
$txt=[IO.File]::ReadAllText($p)
$txt+=[Environment]::NewLine+@'
## D. Opposed exact forms on the complete physical axial eigenspace

The additional precise declaration is STATEMENT_D.md with full PROOF_D.md and DEPENDENCIES_D.md. It uses an even finite polynomial to exclude the COMPLETE physical axial eigenspace on the SAME actual B family, then derives unequal original-plane farfields of that pair. It neither asserts new geometric coverage beyond old continuity nor excludes general radial/CB/SC pairs. A, B and C mathematical proofs are unchanged.
'@
[IO.File]::WriteAllText($p,$txt,$enc)
$p=Join-Path $new 'DEPENDENCY_SCOPE.md'
$txt=[IO.File]::ReadAllText($p).Replace('all twelve mathematical .md files','all fifteen mathematical .md files')
$txt+=[Environment]::NewLine+@'
D is a new full axial-space consequence requiring the complete B-to-C-to-D chain. Its real differential operator and exact coefficient factorization, full complementary axial spectral gap, source symmetry and actual full Cauchy identification must be independently reconstructed. No earlier report covers this new declaration by inheritance. The distinction between the signed mechanism and already excluded geometric neighborhood is part of its scope.
'@
[IO.File]::WriteAllText($p,$txt,$enc)
$maps=@()
foreach($file in (Get-ChildItem -LiteralPath $new -Filter '*.md' -File | Sort-Object Name)){
 $op=Join-Path $old $file.Name
 $oh=$null
 if(Test-Path -LiteralPath $op){$oh=(Get-FileHash -LiteralPath $op).Hash.ToLower()}
 $maps+=[ordered]@{name=$file.Name;predecessor_sha256=$oh;sha256=(Get-FileHash -LiteralPath $file.FullName).Hash.ToLower()}
}
$rootNote=Join-Path $base 'records/ROOT_AUTHOR_MECHANISM009.md'
$src=[ordered]@{predecessor='review_packet004';predecessor_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $old 'BINDING.json')).Hash.ToLower();files=$maps;new_author_source=[ordered]@{path='records/ROOT_AUTHOR_MECHANISM009.md';sha256=(Get-FileHash -LiteralPath $rootNote).Hash.ToLower();role='Root author input independently reconstructed by lead';lead_proof='lead/009_COMPLETE_AXIAL_SIGN_OBSTRUCTION.md'};old_packets_unchanged=$true}
[IO.File]::WriteAllText((Join-Path $new 'SOURCE_BINDINGS.json'),($src|ConvertTo-Json -Depth 10),$enc)
$rows=@(Get-ChildItem -LiteralPath $new -File | Sort-Object Name | ForEach-Object {[ordered]@{name=$_.Name;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName).Hash.ToLower()}})
$bind=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T025';packet='review_packet005';objects=@('A coaxial prolate injectivity','B exact shell positive first-matrix','C selected B-field higher-flux exclusion','D complete axial-space signed physical pair exclusion on same family');files=$rows;mathematical_files_full_read_required='All fifteen .md files; full B-C-D chain, no prior verdict premise';peer_or_service_verdict_included=$false;service_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED';hashes_do_not_certify_correctness=$true}
[IO.File]::WriteAllText((Join-Path $new 'BINDING.json'),($bind|ConvertTo-Json -Depth 10),$enc)
[ordered]@{packet='review_packet005';binding_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'BINDING.json')).Hash.ToLower();files=$rows}|ConvertTo-Json -Depth 10

