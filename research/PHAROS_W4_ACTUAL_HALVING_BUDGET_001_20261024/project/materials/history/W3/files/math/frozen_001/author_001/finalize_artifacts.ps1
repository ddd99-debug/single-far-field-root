param()
$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$taskOut = Join-Path $taskRoot 'results/W3'
$utf8 = New-Object System.Text.UTF8Encoding($false)
function LocalPath([string]$rel) {
  $p = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
  if (-not $p.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $rel" }
  return $p
}
function WriteJson([string]$rel, $obj) {
  [IO.File]::WriteAllText((LocalPath $rel), ($obj | ConvertTo-Json -Depth 18), $utf8)
}
$reads = New-Object 'System.Collections.Generic.List[object]'
function RecordRead([string]$rel,[string]$label,[string]$ranges,[string]$status,[string]$scope,[string]$expected='') {
  $p=LocalPath $rel
  $sha=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($expected -and $sha -ne $expected) { throw "Source hash mismatch: $rel" }
  $count=[IO.File]::ReadAllLines($p).Count
  $covered=New-Object 'System.Collections.Generic.HashSet[int]'
  $intervals=New-Object 'System.Collections.Generic.List[object]'
  if ($ranges -eq 'FULL') { $ranges="1-$count" }
  if ($ranges) {
    foreach($r in $ranges.Split(',')) {
      $parts=$r.Split('-'); $lo=[int]$parts[0]; $hi=[int]$parts[1]
      if($lo -lt 1 -or $hi -gt $count -or $hi -lt $lo){throw "Invalid read range: $rel $r"}
      $intervals.Add(@($lo,$hi))
      for($j=$lo;$j -le $hi;$j++){[void]$covered.Add($j)}
    }
  }
  $unread=New-Object 'System.Collections.Generic.List[object]'
  $j=1
  while($j -le $count) {
    if($covered.Contains($j)){$j++;continue}
    $lo=$j
    while($j -le $count -and -not $covered.Contains($j)){$j++}
    $unread.Add(@($lo,($j-1)))
  }
  $reads.Add([ordered]@{path=$rel;label=$label;sha256=$sha;bytes=(Get-Item -LiteralPath $p).Length;line_count=$count;personal_status=$status;personal_read_ranges=@($intervals.ToArray());not_claimed_personally_read_ranges=@($unread.ToArray());scope=$scope;locked_sha256_matched=([bool]$expected)})
}
RecordRead 'data/W3.md' 'Authoritative exact W3 statement' 'FULL' 'FULL' 'Entire statement read first, then reread in bounded chunks; exact bytes copied to final target section.'
$w2idx=Get-Content -Raw -LiteralPath (LocalPath 'input/public_corpus/W2_BOUND_SOURCE_INDEX.json') | ConvertFrom-Json
foreach($it in $w2idx) {
  RecordRead ('input/public_corpus/'+$it.logical) $it.logical 'FULL' 'FULL' 'Required W2 file; full bounded untruncated personal reading. Historical review and registration remain scoped.' $it.sha256
}
$w1=@(
  @('0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321','md','W1 PROOF'),
  @('7e41057a63577af3c57dea6535245451b5c24d73876a9212470f61f72cd1e816','md','W1 STATEMENT'),
  @('014467a928863bd931dd66434feceb635269a4b413270d58974801e5696b97c7','md','W1 PARAMETER_WINDOW'),
  @('e06ff0c9afbeacf7751c623a01c0814899adb1682b11ae4d3a333b79a083d231','md','W1 CORRECTIONS'),
  @('eeb75c76e89aa0ca354ee9fa5c77c2e2afd033bf203f1464fe2e968a11ff5ad1','json','W1 DEPENDENCIES')
)
foreach($row in $w1){RecordRead ('input/public_corpus/'+$row[0]+'.'+$row[1]) $row[2] 'FULL' 'FULL' 'Full personal read; proof sections 4-10 are carrying. Initial source history remains inherited.' $row[0]}
$core=@(
  @('68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe','91c17995419db195 / repaired N37','1-1129','Entire statement and integrated repaired proof through section9; appended provenance/C127 material1130-end not personally read.'),
  @('60dc6b4f8b541df1bbcec49e0e7361939f241eea665c3a860cd29c7deac93206','a29d2dae13ff679c','415-788,899-958','Optical proof2, annihilator3, quantitative4-8; complete inverse/kernel, scope and cost table. Other sections not claimed read.'),
  @('20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c','ac6edaca56e3ddfa','105-273,633-901','Full eligibility statement/scope, forward variations, geometry and inner tests used. Other sections not claimed read.'),
  @('564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4','affc6ad13adab66d','904-1197','Actual charts and complete cost ledger sections7-8 used; full initial source design not reconstructed.'),
  @('80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736','9c6765dbbdd8695f','302-547,997-1478','Incorporated I.0-2 complete inverse/shape/kernels; all PartII C6/H4 regularity. Other material not claimed read.')
)
foreach($row in $core){RecordRead ('input/public_corpus/'+$row[0]+'.md') $row[1] $row[2] 'PARTIAL_EXACT_RANGES' $row[3] $row[0]}
RecordRead 'input/public_corpus/W2_BOUND_SOURCE_INDEX.json' 'W2 staged source index' 'FULL' 'FULL' 'All nine required path/hash mappings inspected; only workspace paths opened.'
RecordRead 'input/public_corpus/BOUND_SOURCE_INDEX.json' 'W1 staged source index' '' 'METADATA_AND_PARTIAL_TEXT' 'W1 mappings inspected, all path/hash fields projected; early combined raw output truncated. No full personal raw-text claim. Referenced outside-workspace local paths were not opened.'
RecordRead 'input/public_corpus/ADDITIONAL_CORE_INDEX.json' 'Historical core index' '' 'METADATA_AND_PARTIAL_TEXT' 'Needed fact ids, representative paths, hashes, dimensions and byte lengths inspected; no full raw-text reading claim.'
RecordRead '.codex/config.toml' 'Workspace generation configuration' 'FULL' 'FULL' 'Model gpt-6-astra, ultra; multi-agent disabled. External executable path mentioned in config was not read.'
foreach($s in @('obtain-immediate-conclusions','direct-proving','construct-counterexamples')) { RecordRead ('.agents/skills/'+$s+'/SKILL.md') ('local skill '+$s) 'FULL' 'FULL' 'Applied subject to explicit finite orchestration overrides: no search models, recursive models or verification calls.' }
RecordRead 'AGENTS.md' 'Generation contract' '' 'USER_TEXT_FULL_LOCAL_OUTPUT_PARTIAL' 'Full instructions supplied in the user prompt; initial combined local file output truncated. No full local-disk reading claim.'
$reading=[ordered]@{
  problem_id='W3';author='author_001';method='Personal source text reads used bounded untruncated chunks for all carrying ranges. Programmatic hashing or JSON projection is not counted as full personal reading.';
  no_reads_outside_workspace=$true;historical_unread_cursors_preserved=$true;
  limitations=@('No independent reconstruction of the initial six-root/source witness','No original external paper PDF was newly read','The global rh-workflow skill was outside the allowed workspace and was not opened','Early truncated inventory/AGENTS/index outputs are not counted as complete reads');
  entries=@($reads.ToArray())
}
WriteJson 'results/W3/PERSONAL_READING.json' $reading
$bound=Get-Content -Raw -LiteralPath (LocalPath 'input/public_corpus/BOUND_SOURCE_INDEX.json') | ConvertFrom-Json
$additional=Get-Content -Raw -LiteralPath (LocalPath 'input/public_corpus/ADDITIONAL_CORE_INDEX.json') | ConvertFrom-Json
$depSources=New-Object 'System.Collections.Generic.List[object]'
foreach($it in $w2idx) {
  $depSources.Add([ordered]@{id=$it.logical;local_path=('input/public_corpus/'+$it.logical);sha256=$it.sha256;repository_path=$it.path;ref=$it.ref;role='W2 exact endpoint, finite realization, scope or historical evidence boundary';personal_reading='FULL; see PERSONAL_READING.json';not_a_new_W3_verdict=$true})
}
foreach($row in $w1) {
  $b=@($bound | Where-Object {$_.sha256 -eq $row[0]})[0]
  if(-not $b){throw 'Missing W1 source-index binding'}
  $depSources.Add([ordered]@{id=$row[2];local_path=('input/public_corpus/'+$row[0]+'.'+$row[1]);sha256=$row[0];repository_path=$b.path;ref=$b.ref;role='Frozen W1 statement, controls, prices and initial-source boundary';personal_reading='FULL';initial_source_witness_independently_revalidated=$false})
}
$uses=@(
  'Complete outgoing Lambda decomposition, positive cone construction, physical divergence realization, separated carriers, C8 finite-test response and arbitrary finite-order leakage; reconstructed at actual D in PROOF4-5.',
  'Optical compatibility, physical H4 dual tests, zero-mean density, source-free propagation and finite-radius pairing; reconstructed in PROOF2-3 and new observation geometry10.',
  'Five actual eligibility predicates, complete shape variations, reach/channel/chart and inner-test interfaces; used for fixed environment and actual paths.',
  'Actual q inverse charts, positivity/parameter margins and forward cost ledger. Initial tuned source design remains explicitly inherited, not independently validated here.',
  'Complete full-radius weak inverse, outgoing kernels, local Dirichlet regularity, conormal Lipschitz and differentiated graph formulas; used at actual endpoint.'
)
for($i=0;$i -lt $core.Count;$i++) {
  $row=$core[$i];$c=@($additional | Where-Object {$_.sha256 -eq $row[0]})[0]
  if(-not $c){throw 'Missing historical source-index binding'}
  $depSources.Add([ordered]@{id=$c.fact_id;local_path=('input/public_corpus/'+$row[0]+'.md');sha256=$row[0];repository_path=$c.representative;ref='4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f';role=$uses[$i];personal_reading='PARTIAL; exact ranges in PERSONAL_READING.json';read_ranges=$row[2];historical_label_used_as_proof=$false})
}
$deps=[ordered]@{
  problem_id='W3';RH_MODE='RETHLAS_ONLY';status='AUTHOR_PARTIAL_FOR_INDEPENDENT_REVIEW';
  authority='data/W3.md plus explicit user finite-job overrides';
  repository='ddd99-debug/single-far-field-root';W2_mathematics_commit='7c793d3864012fd50b6eaceb048862e33ebc72d8';W2_terminal_commit='6db849de6a0735417abfafca3e16f70d9d44684e';
  frozen_inputs=@('Actual D_W2,new','B and V,W_B,m_B','Original k,d and coefficient-one plane','Original W1 finite n, positive h, source design and six-root history','X and Y+, complete FF4, material normal and physical area');
  source_witness_scope='Historical initial existence witness remains an inherited dependency. This author did not independently reconstruct all six roots, source design, or every historical file. W1/W2 public correct review is preserved with its original scope and is not a new W3 review.';
  historical_native_registration='BLOCKED, preserved without retry or bypass';
  sources=@($depSources.ToArray());
  inherited_external_analytic_inputs=@(
    [ordered]@{paper_id='Grubb-dist7n';theorem_ids=@('7.5','7.13(1),(3)','7.18(1)','7.19(1)');arxiv_id=$null;interface='Localized smooth classical scalar pseudodifferential calculus: Sobolev mapping, finite composition remainder, elliptic parametrix, chart invariance and smooth off-diagonal kernels; full used formulation in PROOF0';personal_original_paper_read=$false;boundary='Inherited through the read repaired N37 proof, not newly revalidated'},
    [ordered]@{paper_id='Taylor-psidolect';theorem_ids=@('I.8 (8.1)-(8.2)','I.1 (1.21)-(1.24)');arxiv_id=$null;interface='Smooth scalar symbol calculus and coordinate/principal-symbol transformation used by repaired N37';personal_original_paper_read=$false;boundary='Inherited through repaired N37'},
    [ordered]@{paper_id='Taylor-dton';theorem_ids=@('2.2 (2.2.1)-(2.2.9)');arxiv_id=$null;interface='Local smooth Laplace layer construction only; full exterior Helmholtz signs and smoothing correction are derived in repaired N37';personal_original_paper_read=$false;boundary='No resonant single-layer inverse is imported'}
  );
  new_external_papers=@();new_verification_calls=0;subagents=0;model_backed_search_calls=0;horizon_calls=0;formalization=$null;
  author_result_entry=[ordered]@{positive_step='Actual W2 entry established in author derivation relative to scoped inputs';safe_smooth_trajectory='Actual W2 entry established; no zero-residual conclusion';strong_observation_control='Actual finite quantities and positive-step entry established; new L2 price retained';halving_block='Actual entry UNPROVED; no paid finite starting prefix'};
  first_open_inequality='PROOF(8.4): finite actual paid prefix with sum tau >= (32/15) log2, or a proved replacement half block within remaining safety';
  no_global_CB_promotion=$true;independent_review='Not run in this author job; root handles separate public review/publication';native_verdict=$null
}
WriteJson 'results/W3/DEPENDENCIES.json' $deps
$taskBytes=[IO.File]::ReadAllBytes((LocalPath 'data/W3.md'))
$proofText=[IO.File]::ReadAllText((LocalPath 'results/W3/PROOF.md'))
$head=$utf8.GetBytes("# W3 finite author blueprint`n`nStatus: UNRESOLVED. Author partial candidate; no independent or native verification claimed.`n`n"+$proofText+"`n`n# theorem thm:W3_original_target`n`nStatus: UNRESOLVED`n`n## statement`n`n")
$tail=$utf8.GetBytes("`n`n## proof`n`nThe full A-D target is not proved. The author partial theorems above establish actual renewal, finite homogeneous realization, a safe smooth descending trajectory without zero-residual conclusion, and paid stronger-observation control. The first unproved inequality is PROOF (8.4): a finite actual prefix with sufficient total advance inside the same remaining ambient budget, or a proved replacement half block. Actual halving entry and a finite starting prefix remain unproved. No claim resolves CB. See ENTRY_AND_CUMULATIVE_BUDGET.md for exact scope and DEPENDENCIES.json for the inherited initial witness.`n")
$assembled=New-Object byte[] ($head.Length+$taskBytes.Length+$tail.Length)
[Array]::Copy($head,0,$assembled,0,$head.Length)
[Array]::Copy($taskBytes,0,$assembled,$head.Length,$taskBytes.Length)
[Array]::Copy($tail,0,$assembled,$head.Length+$taskBytes.Length,$tail.Length)
[IO.File]::WriteAllBytes((LocalPath 'results/W3/blueprint.md'),$assembled)
$readback=[IO.File]::ReadAllBytes((LocalPath 'results/W3/blueprint.md'))
for($i=0;$i -lt $taskBytes.Length;$i++){if($taskBytes[$i] -ne $readback[$head.Length+$i]){throw 'Original target byte-copy failed'}}
$required=@('STATEMENT.md','PROOF.md','STATE_PRICE_TABLE.md','PARAMETER_WINDOW.md','ENTRY_AND_CUMULATIVE_BUDGET.md','FAILED_PATHS.md','DEPENDENCIES.json','PERSONAL_READING.json','RESULT.md','blueprint.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd')
foreach($f in $required){if(-not (Test-Path -LiteralPath (Join-Path $taskOut $f))){throw "Missing artifact $f"}}
foreach($f in @('DEPENDENCIES.json','PERSONAL_READING.json','STATE_DELTA.json')) {[void](Get-Content -Raw -LiteralPath (Join-Path $taskOut $f) | ConvertFrom-Json)}
if(Test-Path -LiteralPath (Join-Path $taskOut 'blueprint_verified.md')){throw 'Unexpected verified blueprint'}
$num=[System.Numerics.BigInteger]::Pow([System.Numerics.BigInteger]113,6)
$den=[System.Numerics.BigInteger]::Pow([System.Numerics.BigInteger]128,6)
if(2*$num -ge $den){throw 'Six-step exact rational check failed'}
$log=@(
  'W3 author artifact checks; these are not mathematical proof verification.',
  ('Source locked-hash comparisons passed: '+(@($reads | Where-Object {$_.locked_sha256_matched}).Count)),
  ('Required artifact presence passed: '+$required.Count),
  'JSON parse/readback passed: DEPENDENCIES, PERSONAL_READING, STATE_DELTA.',
  ('Original full data/W3.md embedded byte-identically at blueprint byte offset '+$head.Length+', length '+$taskBytes.Length+'.'),
  ('Original task SHA256: '+(Get-FileHash -LiteralPath (LocalPath 'data/W3.md') -Algorithm SHA256).Hash.ToLowerInvariant()),
  ('Exact rational check: 2*113^6 = '+(2*$num).ToString()+' < 128^6 = '+$den.ToString()+'.'),
  'No blueprint_verified.md exists in results/W3.',
  'No PDE/scattering, optimization, scan, numerical certificate, model reviewer or native verifier was run.',
  'Resource accounting: no external model role, subagent, search model, verification or Horizon call. No new background service or job-owned persistent process. Token/quota metering is not exposed and no consumption figure is fabricated.',
  'Hashes below will cover all current result files and local memory after final memory persistence; CHECKSUMS.sha256 excludes itself.'
)
[IO.File]::WriteAllLines((LocalPath 'results/W3/ARTIFACT_CHECKS.log'),$log,$utf8)
$log
