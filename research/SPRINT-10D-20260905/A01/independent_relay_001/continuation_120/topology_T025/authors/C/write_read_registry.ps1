$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$authorDirectory = Join-Path $workspaceRoot 'results/c018_topology/T025/authors/C'
$resolvedAuthorDirectory = (Resolve-Path -LiteralPath $authorDirectory).Path
if (-not $resolvedAuthorDirectory.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Author output escaped workspace' }
$registryPath = Join-Path $authorDirectory 'READ_SCOPE.json'
$checksumPath = Join-Path $authorDirectory 'CHECKSUMS.sha256'
if ((Test-Path -LiteralPath $registryPath) -or (Test-Path -LiteralPath $checksumPath)) { throw 'Append-only closeout already exists; create a new numbered record instead' }
$declarations = @'
FULL|data/c018_topology/T025/refs/USER_TASK.md|Mandatory initial task
FULL|data/c018_topology/T025/refs/USER_AUTHORIZATION.md|Mandatory initial authorization
FULL|BOUNDARY_C120.json|Actual root boundary; read after inventory resolved absent guessed refs path
FULL|results/c018_topology/T025/STATIC_OBJECT_AND_ORIGINAL_SOURCE.md|Mandatory initial frozen object
FULL|results/c018_topology/T025/INPUT_BOUNDARY.json|Author input boundary
FULL|results/c018_topology/T025/prompt_lineage/spawn_C_args.json|Own dispatch
FULL|inputs/c120/C119/RESULT.md|Mandatory recovery; separate full reread repaired truncation
FULL|inputs/c120/C119/RESUME.md|Mandatory recovery
FULL|inputs/c120/C119/RESUME_POST_ARCHIVE004.md|Mandatory recovery
FULL|inputs/c120/C119/PAUSE_HANDOFF.md|Mandatory recovery
FULL|inputs/c120/C119/ROOT_READ_SCOPE.md|Mandatory recovery
FULL|inputs/c120/C119/ROOT_MATHEMATICAL_ADJUDICATION.md|Mandatory recovery
FULL|inputs/c120/C119/ROUTE_SELF_REVIEW.md|Mandatory recovery
FULL|inputs/c120/C119/VERIFICATION_DISPOSITION.md|Mandatory recovery
FULL|inputs/c120/C119/FINAL_STAGE_READBACK.json|Mandatory recovery
FULL|inputs/c108/C107/CORPUS_INDEX_USAGE.md|Index usage before targeted prior reads
INDEX_ONLY|INPUT_MANIFEST_C120.json|Initial lines1-60 and targeted parsed inventory; not full semantic source reading
INDEX_ONLY|inputs/c107/CLAIM_INDEX.jsonl|First5 metadata records and targeted parsed heading/path hits; final compact query saved separately
FULL|.agents/skills/obtain-immediate-conclusions/SKILL.md|Read and announced application; restricted generic tool routes not followed
FULL|.agents/skills/construct-counterexamples/SKILL.md|Read local guidance
FULL|inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt|C081 B4 complete phase proof
FULL|inputs/c107/corpus_text/410a80c53423ad8ed4c5d318f5c8fcfefba83ac3.txt|C086 complete phase foundations copy
FULL|inputs/c107/corpus_text/0056ca470586723a45b06af3b1dc438a5540ef4b.txt|C082 A2 complete source/selection proof; full separate reread repaired truncation
FULL|inputs/c107/corpus_text/04c026ac667826a159310815eaaf315be91cbc00.txt|C087 C1 separated two-source follow-through
FULL|inputs/c107/corpus_text/a364dd23b0f69128647225abf94ff32e373fe698.txt|C087 C1 complete finite one-complex-center argument
PARTIAL|inputs/c107/corpus_text/03bfbbb3ce337d9d22383d7923861b88cddf6cf5.txt|C087 C2 RESULT combined display truncated; exact visible line range not retained; unused as theorem premise
FULL|inputs/c107/corpus_text/9993aa5dadb5d7a635d5417cca8fb639ecd5b31c.txt|C088 original-plane return test
FULL|inputs/c107/corpus_text/0209a5526451476d849fa394e0fd1c0259de64ae.txt|C088 finite-cutoff real-velocity cost
FULL|inputs/c107/corpus_text/e9c0b2fd1be6d1b2c0768b2f8f71868cc9978a7c.txt|C093 actual remote torus realization
FULL|inputs/c107/corpus_text/512b7686b7ad8e1a17b7c1e01131024a7b1ae0cc.txt|C104 B complete joint feedback/source test
FULL|inputs/c107/corpus_text/75408d656489bdda399191c11ee3d22dc0f05a3c.txt|C104 B optimized legal-source test
FULL|inputs/c107/corpus_text/a90a9f75b28ed5885d6fd9f1f14f28493d673a7d.txt|C085 R3 complete physical Green/rank proof
FULL|inputs/c107/corpus_text/d8f1be2585dbfb473eaaccebdb572f655985c3f3.txt|C097 complete prolate/control proof; later selected heading reread
FULL|inputs/c107/corpus_text/100ef7f05d20d71c9e32342dba13141531f5f0e6.txt|C097 complete prolate/control statement
FULL|inputs/c107/corpus_text/875c39e01fc981675139f32d7f035aac80a9a53f.txt|C106 complete confocal calibration and whole-device source cancellation proof
FULL|inputs/c107/corpus_text/a67709ea6dd48cb410fc778f45ce17dc8460e049.txt|C106 precise confocal/source-cancellation statement
FULL|inputs/c108/C095/manuscript/sections/physical_realization.tex|Actual physical return section; dependencies not all reaudited
PARTIAL|inputs/c108/C095/manuscript/appendices/analytic_foundations.tex|Lines290-395 only; variational and rotation subsection; near-sphere scope preserved
FULL|inputs/c108/priors/C096/p004_STATEMENT.md|Scope read; complete proof not read or imported
FULL|inputs/c108/priors/C096/p000_DEPENDENCY_SCOPE.md|Scope read only
FULL|inputs/c108/priors/C096/p003_ROUTE_SELF_REVIEW.md|Scope read only
FULL|inputs/c108/priors/C104/p005_STATEMENT.md|Local auxiliary branch scope read
FULL|inputs/c108/C105/STATEMENT.md|Local analytic branch scope read
FULL|inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_DISCOVERY001.md|Current AUTHOR scope input
FULL|inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_REVIEW002.md|Current AUTHOR scope input
FULL|results/c018_topology/T025/records/002_FARFIELD_CONVENTION.md|Normalization clarification
FULL|results/c018_topology/T025/authors/A/001_CHOSEN_STRUCTURE.md|Continuous axial-source mechanism
FULL|results/c018_topology/T025/authors/A/002_FULL_TAIL_AND_CAP_HIERARCHY.md|Full tail and finite cap hierarchy
FULL|results/c018_topology/T025/authors/A/003_EXACT_FULL_FIELD_FINITE_JETS_AND_VORTEX.md|Actual finite Gram family
FULL|results/c018_topology/T025/authors/A/004_GLOBAL_PROLATE_LINE_SOURCE_REALIZATION.md|Full source realization; reread during hostile scrutiny
FULL|results/c018_topology/T025/authors/A/005_GLOBAL_SUPPORT_TEST_AND_GRAM_COST_FAILURE.md|Actual support/global Gram countertest
FULL|results/c018_topology/T025/authors/A/006_DEPENDENCY_AND_NORMALIZATION_CHECK.md|Normalization/dependency author reconstruction
FULL|results/c018_topology/T025/authors/B/001_ACTUAL_RADIATION_MATRIX.md|Full radiation matrix
FULL|results/c018_topology/T025/authors/B/002_CURRENT_INERTIA_AND_SHELL_TEST.md|Current tensor and shell test
FULL|results/c018_topology/T025/authors/B/003_AXIAL_SOURCE_MOMENT_OBSTRUCTION.md|Source-specific moments/sign sectors
FULL|results/c018_topology/T025/authors/B/005_ACTUAL_SHELL_POSITIVE_SIGN_COUNTERTEST.md|AUTHOR shell-sign countertest only; old spectral seed not reconstructed by C
FULL|results/c018_topology/T025/lead/001_SOURCE_REVERSAL_AND_PHASE_TEST.md|Current source reversal and weaker phase test
FULL|results/c018_topology/T025/lead/002_PREDECESSOR_AND_PHASE_CORRECTION.md|Actual inventory name; stronger prior phase correction
FULL|results/c018_topology/T025/lead/003_COMPLETE_WALL_SOURCE_RANGE_TEST.md|Complete source range graph
FULL|results/c018_topology/T025/lead/004_GLOBAL_SOURCE_COST_AND_SIGN_ADJUDICATION.md|Lead reconstruction of source-cost criterion and sign scope
FULL|results/c018_topology/T025/lead/005_ONE_WALL_REALIZATION_AND_REMAINING_FREEDOM.md|Lead complete one-wall source reconstruction and remaining freedom
'@
$sourceRecords = @()
foreach ($declaration in ($declarations -split '\r?\n')) {
    if ([string]::IsNullOrWhiteSpace($declaration)) { continue }
    $fields = $declaration -split '\|',3
    $sourcePath = Join-Path $workspaceRoot $fields[1]
    $resolvedSource = (Resolve-Path -LiteralPath $sourcePath).Path
    if (-not $resolvedSource.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read escaped workspace' }
    $sourceFile = Get-Item -LiteralPath $resolvedSource
    $sourceRecords += [ordered]@{path=$fields[1]; semantic_scope=$fields[0]; exposure_note=$fields[2]; current_bytes=$sourceFile.Length; current_sha256=(Get-FileHash -LiteralPath $resolvedSource -Algorithm SHA256).Hash.ToLowerInvariant(); line_count=@(Get-Content -LiteralPath $resolvedSource).Count}
}
$indexHits = & rg -i 'prolate|spheroid|focal|line.source|source.support|mother.body' (Join-Path $workspaceRoot 'inputs/c107/CLAIM_INDEX.jsonl')
if ($LASTEXITCODE -gt 1) { throw 'Targeted index query failed' }
$indexRecords = @($indexHits | ForEach-Object { $entry=$_ | ConvertFrom-Json; [ordered]@{blob=$entry.blob_oid; path=$entry.path; line_start=$entry.line_start; line_end=$entry.line_end; heading=$entry.heading; status='INDEX_METADATA_ONLY_NOT_BODY_READ'} | ConvertTo-Json -Compress })
$indexRecords | Set-Content -LiteralPath (Join-Path $authorDirectory 'INDEX_SELECTION.jsonl') -Encoding UTF8
$registry = [ordered]@{
    stage='C120'; problem_id='c018_topology/T025'; role='AUTHOR_C'; RH_MODE='RETHLAS_ONLY';
    registry_utc=[DateTime]::UtcNow.ToString('o');
    binding_scope='Hashes are closeout current bytes; earlier read timestamps or immutable bindings are not invented';
    source_records=$sourceRecords;
    prompt_exposure=@('All visible bounded-C dispatch and follow-through messages','User-supplied AGENTS instructions and environment','Final request for hostile A004/A005 scrutiny and proposed log majorant');
    other_index_only=@('C083 blob 0df0496e3dd6db81508cb7034dfcbf2e49403fe0','C084 source/selection modules','Other manifest and final targeted index hits whose bodies are not individually FULL/PARTIAL above');
    inventory_only=@('Other A/B closeout files','B004/B006/B007','Root integrated draft files','Other prompt_lineage files apart from own spawn_C_args');
    read_failures=@('Absent guessed refs/BOUNDARY_C120.json resolved to root BOUNDARY_C120.json','Absent guessed lead002 filename resolved by actual inventory','Initial C119 RESULT and C082 displays truncated; repaired by separate FULL reads','C087 C2 RESULT remains PARTIAL','Final raw index display truncated; rerun as compact selected metadata');
    no_external_search=$true; no_denied_tool_retry=$true; no_full_corpus_rebuild=$true; novelty_from_misses=$false
}
$registry | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $registryPath -Encoding UTF8
$fullCount = @($sourceRecords | Where-Object { $_.semantic_scope -eq 'FULL' }).Count
$partialCount = @($sourceRecords | Where-Object { $_.semantic_scope -eq 'PARTIAL' }).Count
$metadataCount = @($sourceRecords | Where-Object { $_.semantic_scope -eq 'INDEX_ONLY' }).Count
$integrityLines = @('Metadata/integrity utility only; no mathematical computation.',"UTC=$([DateTime]::UtcNow.ToString('o'))","FULL=$fullCount PARTIAL=$partialCount INDEX_ONLY=$metadataCount","Targeted_index_records=$($indexRecords.Count)",'All declared source paths resolved within workspace. All writes confined to authors/C.','Hashes record current bytes, not retrospective read-time bindings.','CHECKSUMS.sha256 excludes itself; its entries include this log and the generating script.')
$integrityLines | Set-Content -LiteralPath (Join-Path $authorDirectory 'INTEGRITY_LOG.txt') -Encoding UTF8
$outputFiles = @(Get-ChildItem -LiteralPath $authorDirectory -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$checksumLines = @($outputFiles | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name })
$checksumLines | Set-Content -LiteralPath $checksumPath -Encoding UTF8
[pscustomobject]@{full=$fullCount; partial=$partialCount; index_only=$metadataCount; index_hits=$indexRecords.Count; checksummed_outputs=$outputFiles.Count; directory=$authorDirectory} | ConvertTo-Json -Compress
