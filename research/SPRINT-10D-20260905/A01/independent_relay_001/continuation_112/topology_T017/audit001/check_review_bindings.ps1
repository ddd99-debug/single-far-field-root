$ErrorActionPreference='Stop'
$audit=(Resolve-Path -LiteralPath 'results/c018_topology/T017/audit001').Path
$out=Join-Path $audit 'REVIEW_BINDING_INTEGRITY.json'
if (Test-Path -LiteralPath $out) { throw 'Refusing to overwrite review integrity receipt' }
$expectedIds=@('A1','A2','A3','A4','A5','B1','B2','B3','B4','B5','C1','C2','C3','C4')
$rows=@(); $claims=@(); $sourceRows=@()
foreach ($role in @('R1','R2')) {
 $dir=Join-Path $audit ('reviewers/'+$role)
 $bind=Get-Content -LiteralPath (Join-Path $dir 'FIRST_REPORT_BINDING.json') -Raw | ConvertFrom-Json
 $entries=if ($role -eq 'R1') { $bind.artifacts } else { $bind.files }
 foreach ($row in $entries) {
   $actual=(Get-FileHash -LiteralPath (Join-Path $dir $row.path) -Algorithm SHA256).Hash.ToLowerInvariant()
   $rows+=[pscustomobject]@{role=$role;path=$row.path;sha256=$actual;matches=($actual -eq $row.sha256)}
 }
 $bindingHash=(Get-FileHash -LiteralPath (Join-Path $dir 'FIRST_REPORT_BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant()
 $sidecar=(Get-Content -LiteralPath (Join-Path $dir 'FIRST_REPORT_BINDING.sha256') -Raw).Trim()
 if ($sidecar -notmatch ('(?i)'+$bindingHash)) { throw "First-report binding sidecar mismatch: $role" }
 $review=Get-Content -LiteralPath (Join-Path $dir 'CLAIM_ADJUDICATIONS.json') -Raw | ConvertFrom-Json
 $ids=@($review.claims | ForEach-Object { $_.id } | Sort-Object)
 if (($ids -join ',') -ne (($expectedIds | Sort-Object) -join ',')) { throw "Claim ID mismatch: $role" }
 foreach ($claim in $review.claims) {
   $verdict=if ($role -eq 'R1') { $claim.verdict } else { $claim.adjudication }
   $claims+=[pscustomobject]@{role=$role;id=$claim.id;verdict=$verdict}
 }
 $read=Get-Content -LiteralPath (Join-Path $dir 'READ_BINDINGS.json') -Raw | ConvertFrom-Json
 $sourceRecords=if ($role -eq 'R1') { $read.records } else { @($read.primary_packet_files)+@($read.sources) }
 foreach ($source in $sourceRecords) {
   $actual=(Get-FileHash -LiteralPath $source.path -Algorithm SHA256).Hash.ToLowerInvariant()
   $sourceRows+=[pscustomobject]@{role=$role;path=$source.path;sha256=$actual;matches=($actual -eq $source.sha256)}
 }
 $close=Get-Content -LiteralPath (Join-Path $audit ($role+'_CLOSE_ACTUAL.json')) -Raw | ConvertFrom-Json
 if (-not ($close.actual_return.previous_status.PSObject.Properties.Name -contains 'completed')) { throw "No completed close return: $role" }
}
$bad=@(@($rows)+@($sourceRows) | Where-Object { -not $_.matches })
$receipt=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Binding/count metadata; no service verdict';first_report_artifact_checks=$rows.Count;source_checks=$sourceRows.Count;mismatches=$bad.Count;claim_dispositions=$claims;report_artifacts=$rows;source_rows=$sourceRows;actual_completed_closes=2}
[IO.File]::WriteAllText($out,($receipt | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
if ($bad.Count) { throw 'Review binding mismatch' }
Write-Output "Review artifacts checked $($rows.Count), source bindings checked $($sourceRows.Count), mismatches0;14 IDs per review;2 actual completed closes."
