$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$refPrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$catalog = Get-Content -Raw -LiteralPath (Join-Path $root 'input/REFERENCE_CATALOG.json') | ConvertFrom-Json
$expected = @{}
foreach ($item in $catalog.files) { $expected[$item.file.Replace('\','/')] = $item.sha256.ToLowerInvariant() }
$reads = @'
[
  {
    "path": "AGENTS.md",
    "scope": "FULL",
    "dependency_use": "Workspace, native-memory and role contract"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.md",
    "scope": "FULL",
    "dependency_use": "Original fixed problem"
  },
  {
    "path": "input/TASK.md",
    "scope": "FULL",
    "dependency_use": "Role 5A and scope"
  },
  {
    "path": "input/MATH_START.md",
    "scope": "FULL",
    "dependency_use": "Proposal only; erratum not imported"
  },
  {
    "path": "input/RUN_CLOCK.json",
    "scope": "FULL",
    "dependency_use": "Unique clock"
  },
  {
    "path": "input/PROJECT_BINDING.json",
    "scope": "FULL",
    "dependency_use": "Problem and activation binding"
  },
  {
    "path": "input/REFERENCE_CATALOG.json",
    "scope": "FULL (machine-parsed metadata)",
    "dependency_use": "Machine-parsed catalog metadata; locate and hash originals"
  },
  {
    "path": ".agents/skills/obtain-immediate-conclusions/SKILL.md",
    "scope": "FULL",
    "dependency_use": "Reasoning workflow"
  },
  {
    "path": ".agents/skills/search-math-results/SKILL.md",
    "scope": "FULL",
    "dependency_use": "Retrieval workflow; no theorem import"
  },
  {
    "path": ".agents/skills/construct-counterexamples/SKILL.md",
    "scope": "FULL",
    "dependency_use": "Abstract nonphysical mechanism test"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md",
    "scope": "FULL",
    "dependency_use": "Preserve forcing; avoid homogeneous uniqueness"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/A/GLOBAL_SOURCE_GREEN_CORRELATION_002.md",
    "scope": "FULL",
    "dependency_use": "Preserve bulk terms and optical cancellation"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md",
    "scope": "FULL",
    "dependency_use": "Actual branch/oval limits; no compact filling"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md",
    "scope": "FULL",
    "dependency_use": "Keep periods/end data; original fixed-end formula takes precedence"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md",
    "scope": "FULL",
    "dependency_use": "Analytic outer wall including critical zeros; complete resonant kernel"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "scope": "FULL",
    "dependency_use": "Full E/J/log fields, domains and entire deck changes"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "scope": "FULL",
    "dependency_use": "Unchanged fixed endpoint; complete jumps and phases"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
    "scope": "FULL",
    "dependency_use": "Actual same-S canonical log and determinant"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md",
    "scope": "FULL",
    "dependency_use": "Regular graph and global detector"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md",
    "scope": "FULL",
    "dependency_use": "Full C body; inherited audit scope, not a new full-chain audit"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md",
    "scope": "FULL",
    "dependency_use": "C dependency interface"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md",
    "scope": "FULL",
    "dependency_use": "C only: positive original-mu mixed mass"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md",
    "scope": "FULL",
    "dependency_use": "Same-source/S/mu localization"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R004/results/math/M_CURVED_REFLECTION_DEFECT_003.md",
    "scope": "FULL",
    "dependency_use": "Targeted novelty/domain comparison; no point-reflection substitution"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R005/results/math/M_FULL_REFLECTION_DEFECT_009.md",
    "scope": "FULL",
    "dependency_use": "Targeted comparison with earlier local Volterra reflection defect"
  },
  {
    "path": "data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/C/CURVED_OVAL_REFLECTION_REMAINDER_012.md",
    "scope": "FULL",
    "dependency_use": "Earlier B/phi/path continuation debt; graph extension now pays local field/Cauchy extension"
  }
]
'@ | ConvertFrom-Json
$entries = foreach ($item in $reads) {
    $target = [IO.Path]::GetFullPath((Join-Path $root $item.path))
    if (-not $target.StartsWith($root + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
    $digest = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    $wanted = $null
    if ($item.path.StartsWith($refPrefix)) { $wanted = $expected[$item.path.Substring($refPrefix.Length)] }
    if ($wanted -and $wanted -ne $digest) { throw "Catalog mismatch: $($item.path)" }
    [ordered]@{ path=$item.path; sha256=$digest; scope=$item.scope; dependency_use=$item.dependency_use; catalog_sha256=$wanted; catalog_match=$(if ($wanted) {$true} else {$null}) }
}
$ledger = [ordered]@{ role='R007_A'; RH_MODE='RETHLAS_ONLY'; problem_id='cb2d/CB2D-R001-20261016'; history_visibility='History-aware; task packet and bearing catalog originals'; proof_read_scope='Listed full bodies read in this session. C is inherited at its audited scope; all historical C dependencies were not independently re-audited.'; source_erratum='Not used; original fixed-end N2b used'; entries=@($entries) }
$ledger | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'READ_LEDGER.json') -Encoding utf8
[ordered]@{read_entries=@($entries).Count; catalog_bound_entries=@($entries | Where-Object {$_.catalog_match -eq $true}).Count; mismatches=0} | ConvertTo-Json
