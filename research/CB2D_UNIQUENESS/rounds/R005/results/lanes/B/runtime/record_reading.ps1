$taskRoot = (Get-Location).Path
$laneRoot = Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/lanes/B'
$refRoot = 'data/cb2d/CB2D-R001-20261016.refs'
$readPaths = @(
 'AGENTS.md',
 'runtime/ACTIVATION_BINDING.json',
 'data/cb2d/CB2D-R001-20261016.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/query-memory/SKILL.md',
 '.agents/skills/search-math-results/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 "$refRoot/R005/TASK.md",
 "$refRoot/R005/MATHEMATICAL_TARGETS.md",
 "$refRoot/R005/HUMAN_REQUEST.md",
 "$refRoot/R004/results/DEPENDENCIES.md",
 "$refRoot/R004/results/reviews/ROOT_ADJUDICATION.md",
 "$refRoot/R004/results/reviews/source_affine/frozen/M001_v2.md",
 "$refRoot/R004/results/reviews/source_affine/frozen/M002_v2.md",
 "$refRoot/R004/results/reviews/source_affine/R1/FIRST_REPORT.md",
 "$refRoot/R004/results/reviews/source_affine/R2/FIRST_REPORT.md",
 "$refRoot/R004/results/lanes/R004_A_SOURCE_CONSTANT/SIGNED_FORM_001.md",
 "$refRoot/R003/results/math/M_ANGULAR_ARRIVALS_001.md",
 "$refRoot/R003/results/reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md",
 "$refRoot/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md",
 "$refRoot/R003/results/reviews/final_source_scope/frozen/M_ISOLATED_SOURCE_BARRIER_007.md",
 "$refRoot/R003/results/reviews/final_source_scope/R2/FIRST_REPORT.md",
 "$refRoot/R003/results/reviews/final_source_scope/R3/FIRST_REPORT.md",
 "$refRoot/R003/results/math/M_ACTION_DECK_COCYCLE_002.md",
 "$refRoot/R003/results/lanes/B/SOURCE_ACTION_002.md",
 "$refRoot/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
 "$refRoot/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md",
 "$refRoot/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
 "$refRoot/R002/results/lanes/I/INTERFACE_CHECK.md",
 "$refRoot/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md"
)
foreach ($readPath in $readPaths) {
 $taskFile = Get-Item -LiteralPath $readPath
 $lineCount = (Get-Content -LiteralPath $readPath).Count
 $readRecord = [ordered]@{ recorded_at_utc=[DateTime]::UtcNow.ToString('o'); round='R005'; lane='B'; path=$readPath; bytes=$taskFile.Length; sha256=(Get-FileHash -LiteralPath $readPath -Algorithm SHA256).Hash.ToLower(); range="1-$lineCount"; scope='Full visible body read in current author context; aggregate truncations repaired by split rereads'; evidence_level='AUTHOR_RESEARCH'; note='Timestamp records this ledger entry, not a fabricated earlier read time.' }
 Add-Content -LiteralPath (Join-Path $laneRoot 'runtime/READING_LEDGER.jsonl') -Value ($readRecord | ConvertTo-Json -Compress) -Encoding utf8
}
