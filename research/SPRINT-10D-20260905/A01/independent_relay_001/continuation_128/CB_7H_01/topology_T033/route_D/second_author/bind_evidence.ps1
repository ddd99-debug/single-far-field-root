$ErrorActionPreference = 'Stop'
$d2Workspace = (Get-Location).Path
$d2Output = Join-Path $d2Workspace 'results/c018_topology/T033/route_D/second_author'
$d2Expected = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation\results\c018_topology\T033\route_D\second_author'
if ([IO.Path]::GetFullPath($d2Output) -ne $d2Expected) { throw 'Unexpected output directory; no writes performed.' }
$d2Utf8 = [Text.UTF8Encoding]::new($false)
function Write-D2NewFile([string]$Name,[string]$Text) {
    $d2Target = [IO.Path]::GetFullPath((Join-Path $d2Output $Name))
    if (-not $d2Target.StartsWith($d2Expected + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Output escapes author directory.' }
    if (Test-Path -LiteralPath $d2Target) { throw "Refusing to overwrite existing evidence: $Name" }
    [IO.File]::WriteAllText($d2Target,$Text,$d2Utf8)
}
$d2SourceSpec = @(
  @('results/c018_topology/T033/input_binding/TASK.md','FULL','Task authority; complete first tool output.'),
  @('results/c018_topology/T033/OBJECT_AND_SCOPE.md','FULL','Actual object; recovered correct path after missing input_binding path.'),
  @('results/c018_topology/T033/route_D/D003_FULL_DETACHED_BALL_RESPONSE.md','FULL','Current complete forward tool; author source, no acceptance imported.'),
  @('results/c018_topology/T033/route_D/D005_FINITE_ENSEMBLE_AND_CAP_COST.md','FULL','Current finite-packet comparison; no cone result imported.'),
  @('results/c018_topology/T033/route_D/D006_CORRELATED_BACKWARD_PAIR_RESPONSE.md','FULL_WITH_ERRATUM','Read original; angular overstatement excluded via erratum.'),
  @('results/c018_topology/T033/route_D/D006_ERRATUM001_ANGULAR_REMAINDER.md','FULL','Mandatory correction; only L2/C0 uniform remote angular scope.'),
  @('results/c018_topology/T033/route_D/D007_ANGULAR_AVERAGING_AND_FULL_ARRAY_GAP.md','FULL','User-requested weighted extension and source qualification.'),
  @('inputs/c108/C107/CORPUS_INDEX_USAGE.md','FULL','Index navigation rules only.'),
  @('inputs/c107/BLOB_INDEX.jsonl','TARGETED_INDEX_ONLY','Regex-selected C068/C069/known phase065 aliases; not corpus proof audit.'),
  @('inputs/c107/corpus_text/74b8e8a91a81c3a94fc51f5c763df4ea27345143.txt','FULL','C068 phase062/P_CORE; targeted original core, not appended dependency audit.'),
  @('inputs/c107/corpus_text/8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9.txt','FULL_AFTER_TAIL_READ','C069 phase063/P_CORE; initial 158-token output truncation closed by final 24-line read.'),
  @('inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt','FULL_CHUNKED','phase065/P_CORE: first 120 lines then remaining lines; appended proof/certificates not audited.'),
  @('inputs/c108/priors/C068/p002_SUBMITTED_PROOF_REQ2.md','PARTIAL_TRUNCATED_NOT_USED','Exploratory broad command returned truncated combined output; no dependency acceptance or full-read claim.'),
  @('inputs/c108/priors/C069/p002_SUBMITTED_PROOF_REQ2.md','PARTIAL_TRUNCATED_NOT_USED','Exploratory broad command returned truncated combined output; not used as proof premise.'),
  @('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL','Local skill; latest task overrides memory/search retry instructions.'),
  @('.agents/skills/construct-counterexamples/SKILL.md','FULL','Local skill; actual isolated-response stress test.'),
  @('.agents/skills/direct-proving/SKILL.md','FULL_NOT_SEPARATELY_APPLIED','Read at author self-check; direct derivation was already saved. No new skill-driven tool requests.')
)
$d2Records = foreach ($d2Item in $d2SourceSpec) {
    $d2Path = Join-Path $d2Workspace $d2Item[0]
    $d2Info = Get-Item -LiteralPath $d2Path
    [ordered]@{
       path=$d2Item[0]; read_scope=$d2Item[1]; note=$d2Item[2];
       bytes=$d2Info.Length; sha256=(Get-FileHash -LiteralPath $d2Path -Algorithm SHA256).Hash.ToLowerInvariant();
       binding_time_utc=[DateTime]::UtcNow.ToString('o');
       binding_note='Hash captured at closeout, not claimed as a pre-read timestamp. Sources remain at their original local paths.'
    }
}
Write-D2NewFile 'SOURCE_READS.json' (ConvertTo-Json -InputObject @($d2Records) -Depth 6)
$d2OidList=@('74b8e8a91a81c3a94fc51f5c763df4ea27345143','8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9','34ce50ebb626a991ad2b9a11275a435b719d0817')
$d2ExactIndexLines=@(Get-Content -LiteralPath (Join-Path $d2Workspace 'inputs/c107/BLOB_INDEX.jsonl') | Where-Object { $d2Line=$_; @($d2OidList | Where-Object { $d2Line.Contains('"blob_oid": "'+$_+'"') }).Count -gt 0 })
if ($d2ExactIndexLines.Count -ne 3) { throw 'Expected exactly three selected original-core index records.' }
Write-D2NewFile 'PRIOR_INDEX_RECORDS.jsonl' (($d2ExactIndexLines -join "`n")+"`n")
$d2Events=@(
  [ordered]@{channel='events';event='missing_path';observed_error="Cannot find path 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation\results\c018_topology\T033\input_binding\OBJECT_AND_SCOPE.md' because it does not exist.";resolution='rg --files located results/c018_topology/T033/OBJECT_AND_SCOPE.md; read completely. No missing dependency remains.'},
  [ordered]@{channel='events';event='output_truncation';detail='Initial broad path regex also matched hash filenames; listing output truncated. A combined exploratory C068/C069/phase065 read was truncated. Those first two submitted-proof files are not claimed fully read; three relevant original P_CORE files were then selected via C107 and read with bounded outputs.'},
  [ordered]@{channel='big_decisions';event='respect_current_task';detail='No denied memory/search/fresh retries, no public candidate query, no Goal/Git/config/account/service/DB/model tests, no descendants. Local append-only artifact records replace superseded generic MCP-memory workflow.'},
  [ordered]@{channel='immediate_conclusions';statement='Reciprocity makes the Hermitian leading kernel the real cosine difference kernel. Parametrization y_i=x_i-b_i xi fixes the requested plus sign.';is_fragile=$false;scope='full surface operator'},
  [ordered]@{channel='proof_steps';statement='Separate first kernel derivatives yield the complete H^-1/2 to H^1/2 estimate; off-diagonal remainder sums as n^-2.';artifact='D2_001_FULL_ARRAY_COERCIVITY.md sections 2-3'},
  [ordered]@{channel='proof_steps';statement='Abel Fourier identity proves every finite Toeplitz form has lower bound -2 log 2; weighted cosine/sine pairing retains all density harmonics.';artifact='D2_001_FULL_ARRAY_COERCIVITY.md section 4'},
  [ordered]@{channel='proof_steps';statement='Both actual fixed Green returns cost C_j sum b_i/r_i^2; coercivity gives a full inverse without beta log N smallness.';artifact='D2_001_FULL_ARRAY_COERCIVITY.md sections 5-8'},
  [ordered]@{channel='branch_states';branch='weighted_array';state='author_derivation_complete';detail='Natural sqrt-radius extension passes, including b_i=m r_i/N for fixed 0<m<beta_* and sufficiently large finite N.'},
  [ordered]@{channel='counterexamples';target='Exact isolated one-sphere responses remain a uniformly accurate approximate solution when many balls are assembled.';status='refuted_in_equal_radius_large_N_regime';evidence='D2_002 section 5: relative actual boundary residual grows at least with beta log N.'},
  [ordered]@{channel='failed_paths';statement='Uniform inverse does not identify charges with isolated derivative weights or imply count-uniform complete output.';first_unpaid_arrow='Source-specific full original-plane pair contraction with complete error.'},
  [ordered]@{channel='events';event='erratum_applied';detail='D006 strong angular claim not inherited. Corrected L2/C0 remainder retained; high angular norms pay (1+r)^m.'},
  [ordered]@{channel='events';event='reported_public_predecessor';detail='User reported Challa-Sini arXiv1308.3228 abstract metadata. This leaf did not read the paper proof or public request records and imports no result or novelty claim.'},
  [ordered]@{channel='verification_reports';status='AUTHOR_SELF_CHECK_ONLY';independent_review='NOT_RUN';fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED'},
  [ordered]@{channel='events';event='normal_return_boundary';stop_reason='RESEARCH_BOUNDARY';leaf_completion_ends_stage=$false;self_close=$false}
)
Write-D2NewFile 'EVENTS.jsonl' (($d2Events | ForEach-Object { ConvertTo-Json -InputObject $_ -Depth 5 -Compress }) -join "`n")
[ordered]@{source_records=$d2Records.Count;exact_index_records=$d2ExactIndexLines.Count;events=$d2Events.Count;all_writes_under=$d2Output;utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json -Compress
