$ErrorActionPreference = 'Stop'
$workspace = [IO.Path]::GetFullPath((Get-Location).Path)
$reviewRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T008/reviews/R1'))
$packetRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T008/submission02'))
if (-not $reviewRoot.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside assigned workspace' }
$freezePath = Join-Path $reviewRoot 'FREEZE.json'
$checksumsPath = Join-Path $reviewRoot 'CHECKSUMS.sha256'
if ((Test-Path -LiteralPath $freezePath) -or (Test-Path -LiteralPath $checksumsPath)) { throw 'First freeze already exists; refusing replacement' }
$bound = Get-Content -Raw -LiteralPath (Join-Path $reviewRoot 'SOURCE_BINDING.json') | ConvertFrom-Json
foreach ($entry in $bound) {
    $sourcePath = Join-Path $packetRoot $entry.name
    $copyPath = Join-Path (Join-Path $reviewRoot 'source_binding') $entry.name
    $current = (Get-FileHash -Algorithm SHA256 -LiteralPath $sourcePath).Hash.ToLowerInvariant()
    $copied = (Get-FileHash -Algorithm SHA256 -LiteralPath $copyPath).Hash.ToLowerInvariant()
    if ($current -ne $entry.sha256 -or $copied -ne $entry.sha256) { throw ('Source changed: ' + $entry.name) }
}
$artifactNames = @(
    'REPORT.md','EXPOSURE.md','REQUEST_RECORD.md','REQUEST_RECORD_ADDENDUM.md','DEPENDENCY_GRAPH.mmd',
    'REQUEST_FAILURE.json','REQUEST_FAILURE_02.json',
    'SOURCE_BINDING.json','TOOL_RETURNS.json','reproduce.ps1','finalize.ps1',
    'source_binding/STATEMENT.md','source_binding/PROOF.md','source_binding/DEPENDENCY_SCOPE.md',
    'source_binding/REVIEW_TASK.md','source_binding/BINDING.json',
    'source_binding/radial_exact_polynomials.mjs','source_binding/radial_exact_polynomials.output.txt',
    'reproduction_01/radial_exact_polynomials.mjs','reproduction_01/radial_exact_polynomials.output.txt',
    'reproduction_01/node.stdout.txt','reproduction_01/node.stderr.txt','reproduction_01/EXECUTION.json'
)
$artifacts = foreach ($name in $artifactNames) {
    $path = Join-Path $reviewRoot $name
    [ordered]@{ path=$name; bytes=(Get-Item -LiteralPath $path).Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant() }
}
$reportBinding = $artifacts | Where-Object { $_.path -eq 'REPORT.md' }
$freeze = [ordered]@{
    role='R1'; task='C103/c018_topology/T008'; packet='submission02';
    first_report=$true; created_utc=[DateTimeOffset]::UtcNow.ToString('o');
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; requested_fork_context=$false;
    launch_configuration_independently_attested=$false; backend='UNKNOWN';
    mathematical_assessment='See REPORT.md; scoped nonauthor informal assessment only';
    report_sha256=$reportBinding.sha256;
    statement_sha256='2d172f44e5246e40fd13858af6837379fc17746941f7cc7d6b8c8cc739df6e25';
    proof_sha256='393cca65e83c6cb23b5f5fdaf1920232c855b553edfdcff01addcc69d7085d5f';
    original_packet_rechecked_unchanged=$true; peer_reports_read=$false; verifier_invoked=$false;
    memory_read=$false; memory_written=$false; descendants_created=0;
    mathematical_replays=1; replay_exit_code=0; replay_source_and_output_hashes_matched=$true;
    owned_pending_background_requests=@(); hidden_global_queues='UNKNOWN';
    report_revisions_after_first_creation=0;
    artifacts=$artifacts
}
$encoding = [Text.UTF8Encoding]::new($false)
$newline = [string][char]10
$json = ($freeze | ConvertTo-Json -Depth 10) + $newline
[IO.File]::WriteAllText($freezePath, $json, $encoding)
$checksumLines = foreach ($artifact in $artifacts) { $artifact.sha256 + '  ' + $artifact.path }
$checksumLines += (Get-FileHash -Algorithm SHA256 -LiteralPath $freezePath).Hash.ToLowerInvariant() + '  FREEZE.json'
[IO.File]::WriteAllText($checksumsPath, ($checksumLines -join $newline) + $newline, $encoding)
$json
