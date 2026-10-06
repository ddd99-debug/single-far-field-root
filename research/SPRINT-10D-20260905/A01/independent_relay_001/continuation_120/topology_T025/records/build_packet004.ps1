$ErrorActionPreference='Stop'
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$old=Join-Path $base 'review_packet003'
$new=Join-Path $base 'review_packet004'
if(Test-Path -LiteralPath $new){throw 'packet004 already exists'}
New-Item -ItemType Directory -Path $new | Out-Null
$enc=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath $old -File -Filter '*.md' | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $new $_.Name)}
Copy-Item -LiteralPath (Join-Path $base 'lead/007_HIGHER_FLUX_SELECTED_FIELD.md') -Destination (Join-Path $new 'PROOF_C.md')
Copy-Item -LiteralPath (Join-Path $base 'lead/007_STATEMENT_C.md') -Destination (Join-Path $new 'STATEMENT_C.md')
Copy-Item -LiteralPath (Join-Path $base 'lead/007_DEPENDENCIES_C.md') -Destination (Join-Path $new 'DEPENDENCIES_C.md')
$p=Join-Path $new 'STATEMENT.md'
$txt=[IO.File]::ReadAllText($p)
$txt+=[Environment]::NewLine+@'
## C. Higher-flux physical incompatibility of B's selected field

The additional exact declaration is STATEMENT_C.md, with full PROOF_C.md and DEPENDENCIES_C.md. It excludes a nonzero scalar multiple of B's particular positive-first-matrix eigenfield normal from being the actual q_B[p], using a fixed finite higher plane-annihilator flux. It does not exclude all of E_1 or give a matched pair. B remains a true first-sign compatibility construction; its particular selected direction fails the stronger test. A is unchanged.
'@
[IO.File]::WriteAllText($p,$txt,$enc)
$p=Join-Path $new 'DEPENDENCY_SCOPE.md'
$txt=[IO.File]::ReadAllText($p).Replace('all nine mathematical .md files','all twelve mathematical .md files')
$txt+=[Environment]::NewLine+@'
C's new selected-field assertion and complete required B-to-C proof are in STATEMENT_C.md, PROOF_C.md and DEPENDENCIES_C.md. No earlier finding covers this added assertion. The old finite polynomial flux interface is credited separately from the actual signed profile and complete finite-order physical consequence. No prior reviewer report or service verdict is part of the mathematical object.
'@
[IO.File]::WriteAllText($p,$txt,$enc)
$maps=@()
foreach($file in (Get-ChildItem -LiteralPath $new -Filter '*.md' -File | Sort-Object Name)){
 $op=Join-Path $old $file.Name
 $oldHash=$null
 if(Test-Path -LiteralPath $op){$oldHash=(Get-FileHash -LiteralPath $op -Algorithm SHA256).Hash.ToLower()}
 $maps+=[ordered]@{name=$file.Name;predecessor_sha256=$oldHash;sha256=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower()}
}
$rootNote=Join-Path (Get-Location) 'inputs/c120/CURRENT_DISPATCH/ROOT_AUTHOR_MECHANISM007.md'
$alias=Join-Path $base 'records/ROOT_AUTHOR_MECHANISM007.md'
if(Test-Path -LiteralPath $alias){if((Get-FileHash -LiteralPath $alias).Hash -ne (Get-FileHash -LiteralPath $rootNote).Hash){throw 'root007 alias mismatch'}}else{Copy-Item -LiteralPath $rootNote -Destination $alias}
$src=[ordered]@{predecessor='review_packet003';predecessor_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $old 'BINDING.json')).Hash.ToLower();files=$maps;additional_author_source=[ordered]@{path='inputs/c120/CURRENT_DISPATCH/ROOT_AUTHOR_MECHANISM007.md';sha256=(Get-FileHash -LiteralPath $rootNote).Hash.ToLower();used_as='Author proposal independently reconstructed, not a verdict';lead_proof='lead/007_HIGHER_FLUX_SELECTED_FIELD.md'};old_frozen_packets_unchanged=$true}
[IO.File]::WriteAllText((Join-Path $new 'SOURCE_BINDINGS.json'),($src|ConvertTo-Json -Depth 10),$enc)
$rows=@(Get-ChildItem -LiteralPath $new -File | Sort-Object Name | ForEach-Object {[ordered]@{name=$_.Name;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName).Hash.ToLower()}})
$bind=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T025';packet='review_packet004';objects=@('A coaxial prolate injectivity','B exact shell positive first-matrix','C selected B-field higher-flux physical exclusion');files=$rows;mathematical_files_full_read_required='All twelve .md files; C requires complete B chain, not a prior verdict';peer_or_service_verdict_included=$false;service_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED';hashes_do_not_certify_correctness=$true}
[IO.File]::WriteAllText((Join-Path $new 'BINDING.json'),($bind|ConvertTo-Json -Depth 10),$enc)
[ordered]@{packet='review_packet004';binding_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'BINDING.json')).Hash.ToLower();files=$rows}|ConvertTo-Json -Depth 10

