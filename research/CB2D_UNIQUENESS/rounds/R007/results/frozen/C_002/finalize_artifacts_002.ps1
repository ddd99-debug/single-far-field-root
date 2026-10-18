$ErrorActionPreference = 'Stop'
$workspaceRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$outputRoot = (Resolve-Path -LiteralPath $PSScriptRoot).Path
$referencePrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
function Resolve-Inside([string]$relative) {
    $target = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if (-not $target.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    return $target
}
function Digest([string]$relative) {
    return (Get-FileHash -LiteralPath (Resolve-Inside $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$catalog=Get-Content -Raw -LiteralPath (Resolve-Inside 'input/REFERENCE_CATALOG.json') | ConvertFrom-Json
$catalogMap=@{}
foreach($item in $catalog.files){$catalogMap[$item.file.Replace('\','/')]=$item.sha256.ToLowerInvariant()}
$entries=[System.Collections.Generic.List[object]]::new()
function Add-Read([string]$path,[string]$scope,[string]$mode,[string]$use,[string]$expected='') {
    $hash=Digest $path
    if($expected -and $hash -ne $expected){throw "Read hash changed: $path"}
    $catalogHash=$null
    if($path.StartsWith($referencePrefix)){
        $catalogHash=$catalogMap[$path.Substring($referencePrefix.Length)]
        if(-not $catalogHash){throw "Missing reference catalog binding: $path"}
        if($catalogHash -ne $hash){throw "Catalog mismatch: $path"}
    }
    $entries.Add([ordered]@{path=$path;sha256=$hash;scope=$scope;read_mode=$mode;dependency_use=$use;catalog_sha256=$catalogHash;catalog_match=$(if($catalogHash){$true}else{$null})})
}
$prior=Get-Content -Raw -LiteralPath (Resolve-Inside 'results/R007_C/READ_LEDGER.json') | ConvertFrom-Json
$activeReuse=@{
 'data/cb2d/CB2D-R001-20261016.md'='Original full fixed target, hypotheses, normalization; original complete scope retained.'
 'input/TASK.md'='Original authorized R007 task remains binding, subject to user stage-002 steering.'
 'input/MATH_START.md'='Exact full-source Z/T equation domain contrasted with analytic-data Volterra; no changed source.'
 'input/PROJECT_BINDING.json'='Same problem and R007 activation.'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'='Complete fixed-cut full E/Ec/J/log sources, both q phases, lower endpoint and sheet derivatives; whole physical source map.'
 'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md'='Actual regular collar, nonzero detector derivative and same arriving integer; no new audit of full C entrance chain.'
 'data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md'='Actual primitive open-path endpoints and log periods, only prior local scope.'
 'data/cb2d/CB2D-R001-20261016.refs/R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md'='Same source/S/original-mu entrance inherited; not an independent review of all C dependencies.'
 '.agents/skills/query-memory/SKILL.md'='Same-session local skill reused for targeted prior-work search.'
 '.agents/skills/search-math-results/SKILL.md'='Same-session local retrieval skill; no external theorem imported.'
 '.agents/skills/obtain-immediate-conclusions/SKILL.md'='Same-session local derivation/persistence skill.'
}
foreach($item in $prior.entries) {
    $mode='HASH_VERIFIED_SAME_SESSION_REUSE'
    $use='Continuity/hash check only this stage; not an active new mathematical premise. Prior actual read scope retained.'
    if($activeReuse.ContainsKey($item.path)){$use=$activeReuse[$item.path]}
    if($item.path -eq 'AGENTS.md'){$mode='FULL_REREAD_STAGE_002';$use='Current workspace and memory contract; user stage instructions prevail.'}
    if($item.path -eq 'input/RUN_CLOCK.json'){$mode='FULL_REREAD_STAGE_002';$use='Unique unchanged HARD_END; no extension.'}
    if($item.path -eq 'input/REFERENCE_CATALOG.json'){$mode='MACHINE_PARSE_AND_BEARING_ENTRY_READ_STAGE_002';$use='Expected original hashes and targeted paths; catalog is not proof evidence.'}
    Add-Read $item.path $item.scope $mode $use $item.sha256
}
Add-Read 'results/R007_C/READ_LEDGER.json' 'FULL' 'FULL_READ_STAGE_002' 'Prior read scopes and hashes; provenance only.'
$packetCount=0
foreach($packet in @('A_001','B_001','MAIN_001')) {
    $packetBase='input/inbox/'+$packet
    $manifest=Get-Content -Raw -LiteralPath (Resolve-Inside ($packetBase+'/FROZEN_MANIFEST.json')) | ConvertFrom-Json
    $bound=@{}
    foreach($item in $manifest.files){$bound[$item.path]=$item.sha256}
    foreach($file in (Get-ChildItem -LiteralPath (Resolve-Inside $packetBase) -File)) {
        $rel=$packetBase+'/'+$file.Name
        $use='Frozen packet metadata/script read only; no author script executed and no mathematical claim imported from its ledger.'
        if($file.Name -eq 'A001_FULL_SOURCES_AND_CONTINUATION.md'){$use='Complete frozen review object: sources, two-term jumps, Goursat/Volterra, contact equivalence and local nonphysical example.'}
        if($file.Name -eq 'B001_ACTUAL_MIXED_SYSTEM.md'){$use='Complete frozen review object: exact mixed source system, rank/residual including d=0, fat-Cantor test, periods.'}
        if($file.Name -eq 'PERSONAL_DERIVATION_001.md'){$use='Complete frozen review object: natural-boundary construction and conditional source contact proof.'}
        Add-Read $rel 'FULL' 'FULL_READ_STAGE_002_BEFORE_REPORT_FREEZE' $use $bound[$file.Name]
        if($bound.ContainsKey($file.Name)){$packetCount++}
    }
}
Add-Read ($referencePrefix+'R002/results/lanes/I/INTERFACE_CHECK.md') 'FULL' 'FULL_READ_STAGE_002' 'Signed-radius critical-zero proof fully reconstructed; original annular resonance retained.'
Add-Read ($referencePrefix+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md') 'FULL' 'FULL_READ_STAGE_002' 'Complete source domains, E/J/log kernels, reflected actual phases and entire deck corrections.'
Add-Read ($referencePrefix+'R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md') 'FULL' 'FULL_READ_STAGE_002' 'Original full source/farfield normalization only; strict Gram theorem not used to infer uniqueness.'
$ledger=[ordered]@{
 role='R007_C';stage='002';problem_id='cb2d/CB2D-R001-20261016';RH_MODE='RETHLAS_ONLY';
 history_visibility='Frozen A_001 B_001 MAIN_001; no author response or R1 report read; targeted bearing originals only';
 entries=@($entries);
 memory_read_scope='Native memory_search records used for prior-work screening; complete query returns preserved in SEARCH_LOG_002.json. Unsupplied old FIXED_SOURCE_GLOBAL_CALCULATION proof not imported.';
 external_theorem_use='NONE; retrieved theorem statements were inapplicable and no external paper proof was imported.';
 first_stage_C_proofs='Not independently certified by C; unchanged.'
}
$ledger | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_002.json') -Encoding utf8
$reportHash=Digest 'results/R007_C/CHALLENGE_FIRST_REPORT_002.md'
if($reportHash -ne '722e3e8252e6ad553004127e1a1addd11fcb67a48450f7421e58c152975f85cb'){throw 'Frozen challenge report changed'}
$reportHashFile=Get-Content -Raw -LiteralPath (Resolve-Inside 'results/R007_C/CHALLENGE_FIRST_REPORT_002.sha256')
if(-not $reportHashFile.StartsWith($reportHash)){throw 'Challenge hash sidecar mismatch'}
$unchangedFirst=0
foreach($line in (Get-Content -LiteralPath (Resolve-Inside 'results/R007_C/CHECKSUMS.sha256'))) {
    if(-not $line.Trim()){continue}
    $parts=$line -split '\s+',2
    $rel='results/R007_C/'+$parts[1]
    if((Digest $rel) -ne $parts[0]){throw "First-stage artifact changed: $rel"}
    $unchangedFirst++
}
$state=Get-Content -Raw -LiteralPath (Resolve-Inside 'results/R007_C/STATE_DELTA_002.json') | ConvertFrom-Json
if($state.terminal_verdict -ne 'CHECKPOINT' -or $state.problem_id -ne 'cb2d/CB2D-R001-20261016'){throw 'State identity mismatch'}
$clock=Get-Content -Raw -LiteralPath (Resolve-Inside 'input/RUN_CLOCK.json') | ConvertFrom-Json
$qa=[ordered]@{
 utc=[datetime]::UtcNow.ToString('o');role='R007_C';stage='002';
 read_entries=$entries.Count;catalog_bound_entries=@($entries | Where-Object {$_.catalog_match -eq $true}).Count;
 frozen_packet_manifest_matches=$packetCount;unchanged_prior_readings=$prior.entries.Count;
 unchanged_first_stage_artifacts=$unchangedFirst;frozen_challenge_sha256=$reportHash;
 json_parse='PASS';source_hashes='PASS';mathematical_verification='NONE: independent scoped challenge plus separate C-authored direct calculation; no whole-target verification';
 first_open_arrow=$state.first_open_arrow
}
$qa | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $outputRoot 'QA_LOG_002.json') -Encoding utf8
$names=@('CHALLENGE_FIRST_REPORT_002.md','CHALLENGE_FIRST_REPORT_002.sha256','C002_ACTUAL_SOURCE_ATTACK.md','RESULT_002.md','STATE_DELTA_002.json','DEPENDENCY_GRAPH_002.mmd','READ_LEDGER_002.json','SEARCH_LOG_002.json','QA_LOG_002.json','finalize_artifacts_002.ps1')
$lines=foreach($name in $names){$hash=Digest ('results/R007_C/'+$name);"$hash  $name"}
$lines | Set-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS_002.sha256') -Encoding ascii
$qa | ConvertTo-Json -Depth 6

