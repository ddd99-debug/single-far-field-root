$ErrorActionPreference='Stop'
$packet=Join-Path (Get-Location).Path 'results/c018_topology/T025/review_packet002'
if(Test-Path -LiteralPath (Join-Path $packet 'BINDING.json')){throw 'Already frozen'}
$files=Get-ChildItem -LiteralPath $packet -File | Sort-Object Name
$rows=foreach($f in $files){[ordered]@{name=$f.Name;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}}
$binding=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T025';packet='review_packet002';declared_objects=@('A: coaxial prolate original-plane injectivity','B: actual shell-sign compatibility, not physical plane matching');files=@($rows);mathematical_files_full_read_required='All nine .md files including ENDPOINT_DETAIL_A.md';prior_review_or_service_verdict_supplied=$false;service_permission='Known denial not retried';formalization='NOT_FORMALIZED';hashes_do_not_certify_correctness=$true}
[IO.File]::WriteAllText((Join-Path $packet 'BINDING.json'),($binding|ConvertTo-Json -Depth 7),[Text.UTF8Encoding]::new($false))
Write-Output ($rows|Select-Object name,bytes,sha256|ConvertTo-Json)
