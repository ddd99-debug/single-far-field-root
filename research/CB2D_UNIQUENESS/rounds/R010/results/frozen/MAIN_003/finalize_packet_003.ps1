$ErrorActionPreference = 'Stop'
$roundRoot = (Get-Location).Path
$outDir = Join-Path $roundRoot 'results/R010_MAIN'
$stamp = [DateTimeOffset]::UtcNow.ToString('o')
$utf8 = [System.Text.UTF8Encoding]::new($false)
function Write-NewJson([string]$name, $value) {
  $dest = Join-Path $outDir $name
  $stream = [System.IO.File]::Open($dest,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
  try { $bytes = $utf8.GetBytes(($value | ConvertTo-Json -Depth 30) + "`n"); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Hash-Info([string]$rel) {
  $full = Join-Path $roundRoot $rel
  $resolved = [System.IO.Path]::GetFullPath($full)
  if(-not $resolved.StartsWith($roundRoot + [System.IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){ throw 'Path escaped cwd' }
  $f=Get-Item -LiteralPath $resolved
  return [ordered]@{path=$rel;sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant();bytes=$f.Length}
}
$records=[System.Collections.Generic.List[object]]::new()
function Add-Read([string]$path,[string]$scope,[string]$range,[string]$use) {
  $h=Hash-Info $path
  $records.Add([ordered]@{path=$h.path;sha256=$h.sha256;bytes=$h.bytes;scope=$scope;reading_range=$range;dependency_use=$use})
}
$full = @(
 'AGENTS.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/TASK.md',
 'input/FAILURE_AND_PERSISTENCE_LIMITS.md','data/cb2d/CB2D-R001-20261016.md',
 'input/inbox/B_002/FROZEN_MANIFEST.json','input/inbox/C_002/FROZEN_MANIFEST.json',
 'input/inbox/R1_002/FROZEN_MANIFEST.json',
 'input/inbox/B_002/PERSONAL_DERIVATION_002.md','input/inbox/B_002/RESULT_002.md','input/inbox/B_002/READ_LEDGER_002.json',
 'input/inbox/C_002/PERSONAL_DERIVATION_002.md','input/inbox/C_002/RESULT_002.md','input/inbox/C_002/READ_LEDGER_002.json','input/inbox/C_002/INPUT_BINDING_002.json',
 'input/inbox/R1_002/FIRST_REPORT_002.md','input/inbox/R1_002/RECONSTRUCTION_002.md',
 'input/inbox/R1_002/REVIEW_SCOPE_002.json','input/inbox/R1_002/FIRST_REPORT_FREEZE_002.json',
 'input/inbox/R1_002/READ_LEDGER_002.json','input/inbox/R1_002/RESULT.md',
 'input/followup_sources/CURVED_LOCAL_WEB_CHALLENGE_002.md','results/R010_MAIN/PERSONAL_CONFLUENCE_002.md'
)
foreach($p in $full){
 $use='Current input / full proof or metadata read; metadata never substitutes for proof'
 if($p -like '*READ_LEDGER*'){$use='Full author/reviewer reading declaration read for provenance; their reading is not inherited'}
 if($p -like '*FROZEN_MANIFEST*'){$use='Full byte-binding metadata; source path not accessed; content reading recorded separately'}
 Add-Read $p 'FULL_THIS_STAGE' 'all' $use
}
$old = Get-Content -LiteralPath (Join-Path $outDir 'READ_LEDGER_002.json') -Raw | ConvertFrom-Json
$reuse = @(
 'input/inbox/A_001/PERSONAL_DERIVATION_001.md',
 'results/R010_MAIN/PERSONAL_DERIVATION_001.md','results/R010_MAIN/SCOPE_ADDENDUM_001.md',
 'input/inbox/B_001/PERSONAL_DERIVATION_001.md','input/inbox/C_001/PERSONAL_DERIVATION_001.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/B/BOUNDARY_JET_PROOF_001.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_TWO_PHASE_CONTACT_001.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/PLANAR_STARTING_IDENTITIES.md',
 'data/cb2d/CB2D-R001-20261016.refs/R001/reviews/ROOT_ADJUDICATION.md',
 'input/followup_sources/SOURCE_PHASE_DEDUP_001.md',
 'input/followup_sources/R009_B001/PERSONAL_DERIVATION_001.md',
 '.agents/skills/direct-proving/SKILL.md','.agents/skills/identify-key-failures/SKILL.md'
)
foreach($p in $reuse){
 $previous=@($old.records | Where-Object {$_.path -eq $p})
 if($previous.Count -ne 1){throw "Missing exact prior read record: $p"}
 $h=Hash-Info $p
 if($h.sha256 -ne $previous[0].sha256){throw "Changed reused proof: $p"}
 $range='Prior full reading reused; no new full reread claimed'
 if($p -eq 'input/inbox/A_001/PERSONAL_DERIVATION_001.md'){$range='Prior full reading reused; this stage lines 196-315 reread, including all section 9'}
 $records.Add([ordered]@{path=$p;sha256=$h.sha256;bytes=$h.bytes;scope='REUSED_PRIOR_FULL_READ_HASH_MATCH';reading_range=$range;dependency_use=$previous[0].dependency_use;prior_evidence='results/R010_MAIN/READ_LEDGER_002.json with its MAIN001 links';prior_scope=$previous[0].scope})
}
$bindings=[System.Collections.Generic.List[object]]::new()
foreach($lane in @('B_002','C_002','R1_002')){
 $mp="input/inbox/$lane/FROZEN_MANIFEST.json"
 $mf=Get-Content -LiteralPath (Join-Path $roundRoot $mp) -Raw | ConvertFrom-Json
 foreach($f in $mf.files){
  $p="input/inbox/$lane/" + $f.path.Replace('\','/')
  $h=Hash-Info $p
  $ok=($h.sha256 -eq $f.sha256 -and $h.bytes -eq $f.bytes)
  if(-not $ok){throw "Frozen mismatch $p"}
  $bindings.Add([ordered]@{path=$p;expected_sha256=$f.sha256;actual_sha256=$h.sha256;expected_bytes=$f.bytes;actual_bytes=$h.bytes;match=$ok;proof_read_claim='Only entries in records have semantic reading claims'})
 }
}
$first=Hash-Info 'input/inbox/R1_002/FIRST_REPORT_002.md'
if($first.sha256 -ne 'fd2eb334c20c0b8210ff364e3a886181f97e73db23b3fa63077efe933f917e75'){throw 'R1 requested first-report hash mismatch'}
$oldChecks=[System.Collections.Generic.List[object]]::new()
foreach($ck in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')){
 foreach($line in Get-Content -LiteralPath (Join-Path $outDir $ck)){
  if($line -match '^([a-f0-9]{64})\s+(.+)$'){
   $expected=$Matches[1];$rel=$Matches[2];$h=Hash-Info ('results/R010_MAIN/'+$rel)
   if($expected -ne $h.sha256){throw "Old output changed $rel"}
   $oldChecks.Add([ordered]@{path=$h.path;sha256=$h.sha256;match=$true;prior_manifest=$ck})
  }
 }
}
Write-NewJson 'READ_LEDGER_003.json' ([ordered]@{
 stage='R010_MAIN003';recorded_utc=$stamp;main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R010-20261019T074408Z-a723e674';cwd=$roundRoot;
 records=$records;hash_is_not_reading=$true;no_outside_paths_accessed=$true;
 truncation_repairs=@('Combined display of MAIN002 with metadata truncated part of the opening. The first 70 lines were then displayed separately; remaining complete mathematical sections were visible. No unresolved proof-read truncation.','A requested skip beyond its line count displayed nothing and is not counted; subsequent displays covered lines 196-315, including entire section 9.');
 metadata_query_only=@('results/R010_MAIN/READ_LEDGER_002.json: old records selected for exact hash reuse, not newly reread history','Ancillary files in three frozen manifests not listed in records: hash and byte verification only');
 not_read_or_promoted=@('No new R005 C nineteen-dependency reread','R1 replay scripts/logs not replayed by main; manifest hash only','No hidden payload, external workspace, absent prior receipt or external literature proof imported');
 source_scope='New MAIN003 equations author research. R1 covers only exact A001 S chain. Historical reviewer reading not inherited.'
})
Write-NewJson 'STATE_DELTA_003.json' ([ordered]@{
 recorded_utc=$stamp;round='CB2D-R010';stage='MAIN003';problem_id='cb2d/CB2D-R001-20261016';main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';activation='CB2D-R010-20261019T074408Z-a723e674';RH_MODE='RETHLAS_ONLY';requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN';T0='2026-10-19T07:44:08Z';HARD_END='2026-10-19T13:44:08Z';clock_reset=$false;
 verdict='CHECKPOINT';decision='Recommend bounded mathematical freeze of tested routes; coordinator alone performs control/publication';T=0;S=1;I=0;
 accepted_S=[ordered]@{statement='Full original X2 configurations with an E-exposed orthogonal crossing violating the specified Cartesian graph constraints cannot have the same original far field';status='AUDIT_FINDING_ONLY';author_sha256='d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1';first_report_sha256=$first.sha256;nonauthor_reports=1;whole_branch_review=$false};
 new_D=@('Amplitude measure paired with full annular residual is automatic; quadratic test retains full volume term','Amplitude test against conditional intersection patch retains original hidden-wall source pairing and all product/source terms');
 new_equation_status='AUTHOR_RESEARCH_NOT_INDEPENDENTLY_REVIEWED';M='UNPROVED';general_N2='UNPROVED';general_X2='UNPROVED';original_CB2D='UNPROVED';
 first_open_arrow='Original fixed plane and complete two-wall pointwise source/Cauchy realization exclude the nonzero full X2 cell system still satisfying accepted local conditions, retaining hidden internal-wall traces and complete edge Cauchy debt';
 original_sources_quantifiers_unchanged=$true;R005_C_scope_unchanged=$true;R007_R008_scopes_unchanged=$true;whole_blueprint_exists=$false;RETHLAS_VERIFIED=$false;HORIZON_LEAN_VERIFIED=$false;memory_or_search_attempts=0;memory_success_claimed=$false;new_roles_started=0;Goal_Git_services_permissions_mutated=$false;old_outputs_modified=$false;
 accepted_boundary='No general graph exclusion, no author or reviewer additions promoted beyond exact scope, no second whole-chain report fabricated';
 frozen_binding_count=$bindings.Count;frozen_bindings=$bindings;old_output_integrity=$oldChecks
})
$names=@('PERSONAL_CONFLUENCE_003.md','SCOPED_ADJUDICATION_003.md','KEY_FORMULA_003.md','CASE_COVERAGE_003.md','DECISION_003.md','RESULT_003.md','DEPENDENCIES_003.md','DEPENDENCY_GRAPH_003.mmd','READ_LEDGER_003.json','STATE_DELTA_003.json','finalize_packet_003.ps1')
$ckLines=foreach($n in $names){$h=Hash-Info ('results/R010_MAIN/'+$n);$h.sha256+'  '+$n}
$stream=[System.IO.File]::Open((Join-Path $outDir 'CHECKSUMS_003.sha256'),[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
try{$b=$utf8.GetBytes(($ckLines -join "`n")+"`n");$stream.Write($b,0,$b.Length)}finally{$stream.Dispose()}
[ordered]@{created_utc=$stamp;read_records=$records.Count;bound_items=$bindings.Count;old_unchanged=$oldChecks.Count;new_checksum_items=$names.Count;first_report_match=$true} | ConvertTo-Json
