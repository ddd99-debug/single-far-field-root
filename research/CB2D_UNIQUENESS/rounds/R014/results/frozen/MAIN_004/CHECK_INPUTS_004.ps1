$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out=Join-Path $root 'results/R014_MAIN'
$checks=[System.Collections.Generic.List[object]]::new()
foreach($lane in @('C_003','P_003','R_003')){
  $base=Join-Path $root "input/inbox/$lane"
  $manifest=Get-Content (Join-Path $base 'FROZEN_MANIFEST.json') -Raw | ConvertFrom-Json
  foreach($entry in $manifest.files){
    if([System.IO.Path]::IsPathRooted($entry.path)){throw 'Absolute manifest file entry forbidden'}
    $p=[System.IO.Path]::GetFullPath((Join-Path $base $entry.path))
    if(-not $p.StartsWith($base+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Manifest entry escapes local packet'}
    $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant()
    $bytes=(Get-Item -LiteralPath $p).Length
    $ok=($actual-eq$entry.sha256)-and($bytes-eq$entry.bytes)
    $checks.Add([ordered]@{path="input/inbox/$lane/$($entry.path)";sha256=$actual;bytes=$bytes;matches_manifest=$ok})
    if(-not $ok){throw "Frozen mismatch: $lane/$($entry.path)"}
  }
}
$old=[System.Collections.Generic.List[object]]::new()
foreach($stage in @('001','002','003')){
  foreach($line in Get-Content (Join-Path $out "CHECKSUMS_$stage.sha256")){
    if($line -match '^([0-9a-fA-F]{64})\s+(.+)$'){
      $expected=$Matches[1].ToLowerInvariant()
      $name=$Matches[2].Trim()
      $p=Join-Path $out $name
      $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant()
      $ok=$hash-eq$expected
      $old.Add([ordered]@{path="results/R014_MAIN/$name";sha256=$hash;matches_previous_manifest=$ok})
      if(-not $ok){throw "Old output mismatch: $name"}
    }
  }
}
$full=@(
'input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md',
'input/inbox/C_003/RESULT_003.md','input/inbox/C_003/READ_LEDGER_003.md',
'input/inbox/C_003/FROZEN_MANIFEST.json','input/inbox/C_003/interval_certificate_003.cjs',
'input/inbox/C_003/dual_exact_003.json','input/inbox/C_003/interval_run_003.log',
'input/inbox/P_003/C002_RECONSTRUCTION_003.md','input/inbox/P_003/FIRST_REPORT_003.md',
'input/inbox/P_003/PHYSICAL_UNITS_CORRECTION_003.md','input/inbox/P_003/RESULT_003.md',
'input/inbox/P_003/READ_LEDGER_003.md','input/inbox/P_003/FROZEN_MANIFEST.json',
'input/inbox/P_003/CORRECTION_BINDING_003.json','input/inbox/P_003/FIRST_REPORT_FREEZE_003.json',
'input/inbox/R_003/TARGETED_CHALLENGE_003.md','input/inbox/R_003/FIRST_REPORT_003.md',
'input/inbox/R_003/RESULT_003.md','input/inbox/R_003/READ_LEDGER_003.md',
'input/inbox/R_003/FROZEN_MANIFEST.json','input/inbox/R_003/FIRST_REPORT_BINDING_003.json',
'input/inbox/R_003/FREEZE_003.json',
'input/coordinator/COORDINATOR_FULL_SOURCE_SYMBOL_010.md',
'input/coordinator/COORDINATOR_SYMBOL_CERTIFICATE_012.md',
'input/coordinator/certificate_scripts/certify_symbol_012.py',
'input/coordinator/certificate_scripts/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json',
'input/coordinator/coordinator_probe_010/ACTUAL_SOURCE_SYMBOL.json',
'data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md',
'input/MATHEMATICAL_TARGETS.md','input/TASK.md','input/PROJECT_BINDING.json',
'input/RUN_CLOCK.json','.agents/skills/direct-proving/SKILL.md'
)
$reused=@(
'AGENTS.md','data/cb2d/CB2D-R001-20261016.md',
'results/R014_MAIN/PERSONAL_DERIVATION_001.md',
'results/R014_MAIN/PERSONAL_CONFLUENCE_002.md',
'results/R014_MAIN/PERSONAL_CONFLUENCE_003.md',
'results/R014_MAIN/EXACT_SOURCE_CURVATURE_003.cjs',
'results/R014_MAIN/EXACT_SOURCE_CURVATURE_003.json',
'input/inbox/C_003/PERSONAL_CONSTRUCTION_002.md',
'input/inbox/R_003/CROSS_CHALLENGE_002.md'
)
$reads=[System.Collections.Generic.List[object]]::new()
foreach($p in $full+$reused){
  $scope=if($full-contains$p){'FULL_TEXT_THIS_STAGE'}else{'REUSE_PRIOR_FULL_READ_IDENTITY_CHECK_ONLY'}
  $reads.Add([ordered]@{path=$p;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root $p)).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath (Join-Path $root $p)).Length;reading_scope=$scope})
}
$cp='input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json'
$cert=Get-Content (Join-Path $root $cp) -Raw | ConvertFrom-Json
$reads.Add([ordered]@{path=$cp;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root $cp)).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath (Join-Path $root $cp)).Length;reading_scope='SELECTED_FIELDS';fields='started/completed UTC, code hash, arithmetic model, both mesh attempts, winding, scope; not full coefficient/interval array reading'})
$codehash=(Get-FileHash -Algorithm SHA256 'input/coordinator/certificate_scripts/certify_symbol_012.py').Hash.ToLowerInvariant()
if($codehash-ne$cert.code_sha256){throw 'Contour code binding mismatch'}
$orig=(Get-FileHash -Algorithm SHA256 'input/inbox/C_003/interval_certificate_003.json').Hash.ToLowerInvariant()
$rerun=(Get-FileHash -Algorithm SHA256 'results/R014_MAIN/C003_INTERVAL_RECHECK_004.json').Hash.ToLowerInvariant()
if($orig-ne$rerun){throw 'Interval rerun differs'}
$r=[ordered]@{
  at_utc=(Get-Date -AsUTC).ToString('o')
  workspace=$root
  all_packet_entries_match=$true
  packet_entries=$checks
  all_old_output_entries_match=$true
  old_output_entries=$old
  actual_read_scopes=$reads
  coordinator_code_hash_matches=$true
  c003_author_rerun=[ordered]@{arithmetic_unchanged=$true;output_sha256=$rerun;byte_identical_to_supplied_output=$true;provider_verification=$false}
  no_external_provenance_paths_followed=$true
}
$text=$r|ConvertTo-Json -Depth 8
$bytes=[System.Text.UTF8Encoding]::new($false).GetBytes($text+"`n")
$stream=[System.IO.File]::Open((Join-Path $out 'INPUT_CHECKS_004.json'),[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
[ordered]@{at_utc=$r.at_utc;packet_entries=$checks.Count;old_entries=$old.Count;reads=$reads.Count;all_passed=$true;rerun_sha256=$rerun}|ConvertTo-Json
