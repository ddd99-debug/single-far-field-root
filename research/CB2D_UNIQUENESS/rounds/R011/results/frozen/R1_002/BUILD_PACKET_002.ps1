$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/R011_R1'))
$utf8 = [Text.UTF8Encoding]::new($false)

function Write-NewText([string]$RelativePath, [string]$Text) {
    $target = [IO.Path]::GetFullPath((Join-Path $outputRoot $RelativePath))
    if (-not $target.StartsWith($outputRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Output escapes the authorized review directory.'
    }
    $stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
    try {
        $bytes = $utf8.GetBytes($Text.TrimEnd() + "`n")
        $stream.Write($bytes, 0, $bytes.Length)
        $stream.Flush($true)
    } finally { $stream.Dispose() }
}

function Get-Metadata([string]$RelativePath) {
    $target = [IO.Path]::GetFullPath((Join-Path $workspace $RelativePath))
    if (-not $target.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Input escapes the workspace.'
    }
    $file = Get-Item -LiteralPath $target
    return [ordered]@{
        path = $RelativePath.Replace('\', '/')
        bytes = $file.Length
        sha256 = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
        total_lines = [IO.File]::ReadAllLines($target).Length
    }
}

$at = [DateTime]::UtcNow.ToString('o')
if ([DateTime]::UtcNow -ge [DateTime]::Parse('2026-10-19T17:25:34Z').ToUniversalTime()) {
    throw 'Hard end reached; stop packet work.'
}
$frozenRoot = 'input/frozen/A_001/'
$manifest = Get-Content -Raw -LiteralPath ($frozenRoot + 'FROZEN_MANIFEST.json') | ConvertFrom-Json
$exact = Get-Content -Raw -LiteralPath 'input/EXACT_INPUTS.json' | ConvertFrom-Json
$frozenRecords = @()
foreach ($entry in $manifest.files) {
    $meta = Get-Metadata ($frozenRoot + $entry.path)
    $meta.expected_sha256 = $entry.sha256
    $meta.expected_bytes = $entry.bytes
    $meta.match = ($meta.sha256 -eq $entry.sha256 -and $meta.bytes -eq $entry.bytes)
    if (-not $meta.match) { throw ('Frozen mismatch: ' + $entry.path) }
    $frozenRecords += $meta
}
if ($frozenRecords.Count -ne 15) { throw 'Frozen payload count mismatch.' }
$listed = @($manifest.files.path)
$frozenAbsolute = [IO.Path]::GetFullPath((Join-Path $workspace $frozenRoot)).TrimEnd('\','/')
$extra = @(Get-ChildItem -LiteralPath $frozenAbsolute -File -Recurse | ForEach-Object {
    $_.FullName.Substring($frozenAbsolute.Length + 1).Replace('\','/')
} | Where-Object { $_ -ne 'FROZEN_MANIFEST.json' -and $_ -notin $listed })
if ($extra.Count -ne 0) { throw 'Unlisted frozen payload.' }
$referenceRecords = @()
foreach ($entry in $exact.files) {
    $meta = Get-Metadata ('data/cb2d/CB2D-R001-20261016.refs/' + $entry.reference_path)
    $meta.expected_sha256 = $entry.sha256
    $meta.expected_bytes = $entry.bytes
    $meta.match = ($meta.sha256 -eq $entry.sha256 -and $meta.bytes -eq $entry.bytes)
    if (-not $meta.match) { throw ('Reference mismatch: ' + $entry.reference_path) }
    $referenceRecords += $meta
}
if ($referenceRecords.Count -ne 13) { throw 'Reference count mismatch.' }
$manifestMeta = Get-Metadata ($frozenRoot + 'FROZEN_MANIFEST.json')
$problemMeta = Get-Metadata 'data/cb2d/CB2D-R001-20261016.md'
$nextMeta = Get-Metadata 'input/NEXT_TASK.md'
if ($problemMeta.sha256 -ne '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876') { throw 'Original problem binding mismatch.' }
if ($nextMeta.sha256 -ne 'c7ed155682fa9eaa7e188bace50c7701421ee9fd716d8c110fe7c4fb104af65e') { throw 'Operative human instruction binding mismatch.' }
$proofHash = 'f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131'

$fullReads = [ordered]@{
    'AGENTS.md' = 'Local contract; current bounded human contract controls generic workflow conflicts.'
    'data/cb2d/CB2D-R001-20261016.md' = 'Original complete problem and fixed physical quantifiers.'
    'input/NEXT_TASK.md' = 'Complete operative human request; not a replacement activation.'
    'input/PROJECT_BINDING.json' = 'Same problem, activation, T0 and hard end.'
    'input/INPUT_BINDING.json' = 'Operative request and attachment authority/hashes.'
    'input/FAILURE_AND_PERSISTENCE_LIMITS.md' = 'Inherited denial/absence account and current bounded persistence limits.'
    'input/EXACT_INPUTS.json' = 'Exact supplied references and scoped-review boundary; fully reread after initial truncated combined display.'
    'input/ADOPTED_SCOPE.md' = 'Human-request precedence and no old-window reset.'
    'input/RUN_CLOCK.json' = 'Existing clock identity and hard deadline.'
    'input/frozen/A_001/FROZEN_MANIFEST.json' = 'Binding frozen inventory, read before payload hashing.'
    'input/frozen/A_001/PERSONAL_DERIVATION_001.md' = 'Original author argument read first in two untruncated chunks, lines 1-260 and 261-442; sections 5-7 reconstructed, section 4 screened only.'
    'input/frozen/A_001/AUTHOR_CHECK_001.md' = 'Author checks are scope/context only, not independent proof acceptance.'
    'input/frozen/A_001/CASE_COVERAGE_001.md' = 'Original claimed coverage and exclusions.'
    'input/frozen/A_001/RESULT.md' = 'Original declared checkpoint and limits.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md' = 'Bearing finite-order proof, reconstructed from its weighted identities and harmonic lift.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md' = 'Bearing tangent/common-arc/exposed finite graph proof; historical missing-BO wording checked against actual supplied proof.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md' = 'Bearing complete-cell geometry, trace and physical two-phase proofs.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md' = 'Actual historical corrections; no authority inferred from acceptance labels.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_TWO_PHASE_CONTACT_001.md' = 'Read to disambiguate the old local two-phase/gcd result; gcd strengthening not used in scoped chain.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md' = 'Full text read; original source/optical normalization screened. Radiation-Gram theorem not independently accepted or used for packing.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/PLANAR_STARTING_IDENTITIES.md' = 'Full text read; normalization/source warnings and stream interface screened.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/STREAM_VORTEX_PROPOSITION.md' = 'Full text read for section 4 dependency screening; no new phase-energy or vortex acceptance.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/DEPENDENCIES.md' = 'Index only; labels not used as mathematical evidence.'
    'data/cb2d/CB2D-R001-20261016.refs/R001/reviews/ROOT_ADJUDICATION.md' = 'Historical scope/correction index only; old nonauthor verdicts not substituted for reconstruction.'
}
$readEntries = @()
foreach ($path in $fullReads.Keys) {
    $meta = Get-Metadata $path
    $meta.content_read_status = 'full_content_observed'
    $meta.observed_line_ranges = @(@(1, $meta.total_lines))
    $meta.role_in_review = $fullReads[$path]
    $readEntries += $meta
}
$hashOnly = @()
foreach ($meta in @($frozenRecords) + @($referenceRecords)) {
    if (-not $fullReads.Contains($meta.path)) {
        $hashOnly += [ordered]@{
            path = $meta.path; bytes = $meta.bytes; sha256 = $meta.sha256
            content_read_status = 'hash_only_not_semantically_read'; match = $meta.match
            used_as_proof = $false
        }
    }
}
$ledger = [ordered]@{
    stage = 'R1_002'; problem_id = 'cb2d/CB2D-R001-20261016'
    created_at_utc = $at; first_clock_read_utc = '2026-10-19T12:00:45Z'
    first_frozen_check_utc = '2026-10-19T12:01:02.5145934Z'
    timestamp_note = 'Creation/hash capture times are exact; individual semantic read times were not instrumented and are not invented.'
    original_author_read_before_independent_reconstruction = $true
    frozen_manifest_sha256 = $manifestMeta.sha256; actual_author_proof_sha256 = $proofHash
    full_content_read_count = $readEntries.Count; full_content_reads = $readEntries
    hash_only_count = $hashOnly.Count; hash_only_files = $hashOnly
    all_frozen_payloads_match = $true; frozen_payload_count = 15; unlisted_frozen_payloads = $extra
    all_exact_references_match = $true; exact_reference_count = 13
    not_read_or_used = @('input/ATTACHED_TASK.original.md: proposal only; authority read through INPUT_BINDING', 'Original C033 source: absent; complete supplied C finite-order proof used', 'R010 carrying reports cited by author: not supplied in this R1 exact packet and not relied upon', 'Old raw refusal logs: not supplied; exact rejection language not reconstructed', 'Runtime model/Goal/config files: not inspected')
    historical_denials = 'R008 missing memory append and R009 memory/search refusals preserved as file-recovered account. No retry, replay, alternate channel, direct memory write or invented success.'
    source_of_denial_account = 'input/FAILURE_AND_PERSISTENCE_LIMITS.md'
    external_searches = 0; memory_calls = 0; verifier_calls = 0; nested_models = 0
    limitations = 'Read status is not a claim of acceptance. Script payloads, old B proof, and old pde/physics first reports are hash-only.'
    operational_errors = @('Initial raw hash record has an empty reference section because true was used instead of PowerShell $true; see separately preserved correction.', 'A read-only metadata command had a parser error before execution; no file written.')
}
Write-NewText 'READ_LEDGER_002.json' ($ledger | ConvertTo-Json -Depth 12)

$hypotheses = @(
    'Original k>0 and d in S1 fixed before obstacle choice; p=exp(ik d.x) with coefficient exactly one.'
    'Each D_j nonempty bounded connected open, with complete connected compact embedded one-sided C-infinity boundary and connected own exterior; hence original smooth Jordan interior.'
    'Actual U_j=p+s_j solves Helmholtz in own exterior, has zero trace on every original wall, and only s_j is outgoing.'
    'Equality of full complex far fields for every observation direction in the original two-dimensional normalization; no sampled or truncated substitute.'
    'Pair distinct and nonnested. X0 means exactly G1 intersect G2=E, with E the unbounded common-fluid component.'
    'Original definitions K=R2 minus E, Omega=int K, X=Gamma1 intersect Gamma2 intersect boundary E, Q_j=Omega minus closure D_j.'
    'Finite transverse exposed graph, single Lipschitz Jordan envelope, and complete Lipschitz Jordan cells are derived from the supplied R001 finite-order and geometry proofs, not added assumptions.'
    'No finite total intersection/contact-set assumption; arbitrary buried contacts and coincident pieces remain. No analytic-wall, convexity, smallness or fixed-angle restriction.'
    'Actual real/imaginary phases independent by own-exterior UCP and fixed original plane-wave asymptotics.'
    'All original source densities, normal zeros, cell resonances and ambient equality kernels retained.'
    'General packing lemma: bounded connected Lipschitz ambient T; disjoint bounded Lipschitz cells; one nonempty omitted open ball. All are verified in three applications.'
    'No smoothness or connected-interior assumption on the material intersection. Only one overlap ball is needed.'
    'Classical foundations stated explicitly in RECONSTRUCTION_002 section 1: smooth boundary regularity, interior UCP/analyticity, 2D Rellich, Jordan separation, Sobolev trace/density/compactness, Dirichlet spectral form expansion, minimum principle, Plancherel and Bessel.'
    'Area exclusion is conditional on violating the derived threshold; the target is not restricted to small or nonresonant obstacles.'
    'Radial application keeps k,d fixed and uses R>0, 0<delta<pi/2, integer m>tan(delta); it makes no physical equal-data existence assertion.'
)
$scope = [ordered]@{
    stage = 'R1_002'; created_at_utc = $at; terminal_verdict = 'CHECKPOINT'
    scoped_assessment = 'No unsupported implication found in the scoped original count/spectral/area argument and stated geometric application.'
    RH_MODE = 'RETHLAS_ONLY'; requested_model = 'gpt-6-astra'; requested_effort = 'ultra'; backend_weights = 'UNKNOWN'
    activation_id = 'CB2D-R011-20261019T112534Z-f3360c5e'
    T0_utc = '2026-10-19T11:25:34Z'; HARD_END_utc = '2026-10-19T17:25:34Z'
    frozen_author_proof = $frozenRoot + 'PERSONAL_DERIVATION_001.md'; author_sha256 = $proofHash
    original_argument_read_first = $true; author_workspace_modified = $false
    allowed_history = 'Original full problem, explicit human instructions, local binding/limits, supplied R001 references and frozen A001; no other current author report supplied.'
    primary_coverage = @('A001 section 5 / Lemma 5.1 / lines 235-251', 'A001 section 6 / Lemmas 6.1-6.2 and Theorem 6.3 / lines 253-324', 'A001 section 7 / area and radial family / lines 326-412')
    reconstructed_dependencies = @('Original physical two-phase independence', 'R001 C weighted-frequency finite-order proof and harmonic lift', 'Exposed tangent/common-arc exclusion, finite graph and Jordan envelope', 'Complete cell topology, Lipschitz traces and weak eigenproblem', 'X0 cross-material inclusion, cross-color disjointness and overlap ball', 'Zero extensions, entire spectral trial spaces and equality-kernel UCP', 'Connected-cell ground eigenvalue simplicity', 'Spatial Fourier/Bessel bound and original physical k,d use')
    dependency_screening_only = @('A001 section 4 phase-energy diagnostics', 'A001 section 3 source bookkeeping and original optical normalization', 'R001 radiation/stream material not carrying the count/spectrum')
    reviewed_hypotheses = $hypotheses
    complete_X0_candidate_present = $false; counts_as_full_X0_reconstruction = $false
    not_covered = @('Complete X0 exclusion', 'General X2', 'N2', 'M', 'Original uniqueness theorem', 'All A001 section 4 identities or square energy', 'Global literature novelty', 'New general pointwise source inequality', 'Whole-problem verifier acceptance', 'Lean/formal certification')
    repairs_required = @(); added_mathematical_hypotheses = @()
    reviewer_elaborations = @('Explicit intermediate weighted-Rellich rearrangement', 'Exposure-status clarification and arbitrary-m crosscut induction', 'Two spatial evaluation values proving real-phase independence', 'Explicit ambient spectral form expansion', 'Tangent and positive-part integrals for radial family')
    reviewer_elaborations_independently_reviewed = $false
    first_scoped_unsupported_line = $null
    reason_no_scoped_gap_found = 'Original proof steps and supplied bearing dependencies reconstruct with the stated hypotheses; no repair/new assumption required.'
    first_open_arrow = 'Exclude the full original unit-plane Cauchy/source realization for every legal distinct nonnested X0 pair satisfying all surviving graph and spectral necessary conditions.'
    old_vs_present = 'Two-phase/finite-cell/source prerequisites are old; exact complete-wall crosscut count is the present explicit graph deduction; strict spectral enlargement and Fourier area bounds are standard consequences applied here. No global novelty claimed.'
    whole_verifier_called = $false; formalization_run = $false; new_goal_created = $false; control_modified = $false
    stage_end_is_round_end = $false
}
Write-NewText 'REVIEW_SCOPE_002.json' ($scope | ConvertTo-Json -Depth 12)

$hashRows = @('| Frozen path | Bytes | Actual SHA256 (matched manifest) |', '|---|---:|---|')
foreach ($entry in $manifest.files) { $hashRows += ('| `' + $entry.path + '` | ' + $entry.bytes + ' | `' + $entry.sha256 + '` |') }
$refRows = @('| Supplied reference | Actual SHA256 | Content coverage |', '|---|---|---|')
foreach ($entry in $referenceRecords) {
    $relative = $entry.path.Substring('data/cb2d/CB2D-R001-20261016.refs/'.Length)
    $coverage = if ($fullReads.Contains($entry.path)) { 'Full text read; use limited by read ledger' } else { 'Hash only; not a proof dependency' }
    $refRows += ('| `' + $relative + '` | `' + $entry.sha256 + '` | ' + $coverage + ' |')
}
$hypothesisRows = @()
for ($i=0; $i -lt $hypotheses.Count; $i++) { $hypothesisRows += (([string]($i+1)) + '. ' + $hypotheses[$i]) }
$firstAt = [DateTime]::UtcNow.ToString('o')
$firstReport = @'
# R1_002 immutable first report

Terminal verdict: **CHECKPOINT**.

Actual report creation time (UTC): **@@TIME@@**. The report is created using `FileMode.CreateNew` and subsequently marked read-only. It is never overwritten. Any later correction must be a separately named file.

The fresh nonauthor reconstruction found **no scoped gap in the original frozen sections 5–7**, including their actual original-problem dependencies and the nonorthogonal geometric application. No repair or added mathematical hypothesis was required. The finding is limited to a conditional necessary-condition/exclusion chain; complete X0 and the original uniqueness problem remain open.

## Identity and fixed object

Problem `cb2d/CB2D-R001-20261016`; activation `CB2D-R011-20261019T112534Z-f3360c5e`; T0 `2026-10-19T11:25:34Z`; HARD_END `2026-10-19T17:25:34Z`. Fresh nonauthor R1_002, not original main or author A/B/C. RH_MODE=RETHLAS_ONLY. Requested `gpt-6-astra/ultra`; backend weights UNKNOWN. No nested role or whole-problem verifier was used. Existing identities and clock were retained.

The first clock read in this context was 2026-10-19T12:00:45Z. Every listed frozen payload was checked before the original proof was read, at 2026-10-19T12:01:02.5145934Z. All 15 matched SHA256 and byte size, and no unlisted payload existed. All 13 supplied reference files also match EXACT_INPUTS; content reads and byte checks are distinguished below and in the JSON ledger.

Actual author proof: `input/frozen/A_001/PERSONAL_DERIVATION_001.md`, 32152 bytes, SHA256 **`f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131`**.

Frozen manifest SHA256: `2f602f72e31a0d87ae42f72a6a7d4d27e8f1086f7f74f1fbbdcd0f12d4b2598d`.

Original full problem SHA256: `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.

Operative NEXT_TASK SHA256: `c7ed155682fa9eaa7e188bace50c7701421ee9fd716d8c110fe7c4fb104af65e`.

@@HASH_TABLE@@

## Exact scope and reviewed hypotheses

Primary coverage is A001 lines 235–412: Lemma 5.1, Lemmas 6.1–6.2, Theorem 6.3, area corollaries, and the radial geometric application. Geometry/source prerequisites in section 3 and the supplied actual R001 bearing proofs were read and reconstructed to the extent needed. Section 4 receives dependency screening only. Reading a file does not promote all its contents.

@@HYPOTHESES@@

## Findings on the original argument

For a hypothetical legal distinct nonnested same-unit-plane/full-far-field pair satisfying X0, write the exposed crossing count as |X|=2m. Each complete Q_j has exactly m connected Lipschitz Jordan cells. The original proof cuts one entire original wall at its exposed vertices; the m nonexposed intervals are disjoint proper crosscuts of the Jordan envelope. They create m+1 regions, one being the original connected material. Buried contacts or coincident portions of the other wall do not create additional cuts. This is valid for arbitrary m; no numerical examples establish the count.

X0 separately gives Q1 contained in D2, Q2 contained in D1, and disjoint open cells of the two colors. A positive overlap sector at one exposed transverse vertex supplies a missing open ball. No regularity or connected-interior property of the whole material intersection is assumed.

Every complete cell carries the two actual independent real phases at eigenvalue k^2. The independence follows directly from own-exterior UCP and the same original plane wave at spatial points td+Re, e perpendicular to d. First-eigenvalue simplicity on each connected Lipschitz cell gives at least one strictly lower mode, hence N_le(C;k^2)>=3. This simplicity proof is present in the original argument and was checked; it is not a simple-spectrum hypothesis.

The whole cell spectral spaces at or below k^2 extend by zero into H_0^1 of each ambient domain. If there were too few ambient modes strictly below k^2, an orthogonal nonzero trial function would lie in the whole ambient equality eigenspace. It vanishes on the omitted open ball, so UCP forces it to vanish everywhere, a contradiction. No equality kernel or interface source is deleted. The result is exactly

    N_<(D_j;k^2) >= 3m,
    N_<(Omega;k^2) >= 6m.

The unitary planar Fourier factor is (2*pi)^(-1), the Bessel cap is |T|/(4*pi^2), and the comparison-disk moment is 2*pi*n^2/|T|. Since the selected ambient eigenvalues are strictly below k^2, this yields the strict conditions

    k^2 |D_j| > 6*pi*m,
    k^2 |D1 union D2| > 12*pi*m.

The replacement of Omega area by union area uses X0 and the zero planar area of the original smooth boundaries. The stated radial family has exactly 2m exposed crossings, common-fluid angle pi-delta, connected common fluid, and union area R^2*(pi+2*t/m+pi*t^2/(4*m^2)), t=tan(delta). Thus the claimed nonorthogonal application and its fixed-kR large-m conclusion hold as geometric exclusions, not physical matching constructions.

The finite-order proof actually used was the supplied R001 C weighted harmonic-frequency proof with the three-dimensional harmonic lift of the planar Helmholtz phase. Its identities, shifted-center sign, dyadic estimate and transfer were reconstructed, followed by tangent/common-arc exclusion, exposed finite graph, complete cells and their weak traces. No historical acceptance label or unprovided historical proof replaces these steps. The alternative B proof and the old pde/physics first reports were not used.

No unsupported implication was found inside this precisely scoped original chain. In particular, it does not require analytic walls, perturbations preserving data, a smooth intersection obstacle, source deletion, nonresonance, orthogonality, or an extra physical illumination.

## Repairs, reviewer additions, and limits

No repair or new assumption is proposed. RECONSTRUCTION_002 explicitly expands the original weighted-Rellich rearrangement, exposure-status/crosscut induction, physical two-phase test, ambient spectral expansion and radial integrals. These are reviewer-written details, not independently reviewed merely by virtue of this role. The original argument was read first and is not silently replaced by a repaired theorem.

Old/reused: two-phase physical independence, finite exposed geometry, complete-cell spectral prerequisites, and original source interfaces. Present explicit deduction: exact complete-wall crossing count and its use in the packing argument. Standard consequences: strict variational enlargement by UCP and the Fourier area estimate. No global historical or literature novelty and no new general pointwise source inequality is claimed.

The original source remains nonzero and the actual k,d remain fixed. Section 4's new phase-energy calculations and square-cell energy are not accepted by this report; only their lack of a hidden dependency in the count/spectrum was screened. No other concurrent author report was supplied.

This is **not** one of the two full-X0/general-branch reconstructions: no complete-X0 candidate exists in the reviewed object. There is no whole-problem verifier or formal certification claim. General X2, N2, M and original CB2D are not proved.

Exactly one first open arrow toward the primary target remains:

> Exclude the full original unit-plane Cauchy/source realization for every legal distinct nonnested X0 pair satisfying all surviving graph and spectral necessary conditions.

The inequalities only exclude configurations that violate them. They do not force a violation or produce a general uniqueness argument. This stage stops with the scoped finding; it does not terminate the round.

## Reference integrity and reproducibility

@@REFERENCE_TABLE@@

Reproduce the mathematical checks from RECONSTRUCTION_002 and its cited local line ranges. READ_LEDGER_002 separates full content reads from hash-only checks, and REVIEW_SCOPE_002 records exact coverage. All mathematical evidence here is analytic, with no floating-point certificate, consensus argument, or computational scattering experiment.

Artifact provenance: the first raw hash persistence command recorded the 15 frozen matches correctly but failed to construct reference entries because of a PowerShell boolean typo; its empty reference section is superseded only by the separately named raw/HASH_CHECK_002_CORRECTION.json. A later metadata command failed at parsing and wrote nothing. Both errors are preserved in REVIEW_WORKLOG_002; neither is a mathematical verification or an inherited memory refusal. The final packet builder repeats all 15 frozen and 13 reference comparisons with explicit cardinality checks.

Only results/R011_R1 is written. The old memory/search refusal and absence account is preserved from FAILURE_AND_PERSISTENCE_LIMITS.md; raw old refusal reasons were not supplied and are not invented. There was no memory/search retry, direct memory storage write, nested model, outside-workspace read, Git/control/Goal/service/config operation, auxiliary illumination, physical matching search, or whole verifier call.
'@
$firstReport = $firstReport.Replace('@@TIME@@', $firstAt).Replace('@@HASH_TABLE@@', ($hashRows -join "`n")).Replace('@@REFERENCE_TABLE@@', ($refRows -join "`n")).Replace('@@HYPOTHESES@@', ($hypothesisRows -join "`n"))
Write-NewText 'FIRST_REPORT_002.md' $firstReport
$firstPath = Join-Path $outputRoot 'FIRST_REPORT_002.md'
[IO.File]::SetAttributes($firstPath, ([IO.File]::GetAttributes($firstPath) -bor [IO.FileAttributes]::ReadOnly))
$firstHash = (Get-FileHash -LiteralPath $firstPath -Algorithm SHA256).Hash.ToLowerInvariant()

$result = @'
# R1_002 result

**CHECKPOINT** — no scoped gap found in the frozen A001 sections 5–7 after independent reconstruction of the original argument and its supplied bearing dependencies.

For a hypothetical legal distinct nonnested same-unit-plane/full-far-field X0 pair with |X|=2m, each Q_j has exactly m complete Jordan cells; N_<(D_j;k^2)>=3m and N_<(Omega;k^2)>=6m. Consequently k^2|D_j|>6*pi*m and k^2|D1 union D2|>12*pi*m. These exclude only configurations violating the conditions. The nonorthogonal geometric application was also checked.

All allowed buried contacts/coincident pieces, normal zeros and equality kernels remain. No repair or added hypothesis was needed. Reviewer elaborations are identified in RECONSTRUCTION_002 and have not themselves undergone a further independent review. Section 4 was screened only for dependencies. No global novelty or new general pointwise source inequality is claimed.

The actual author proof hash is f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131. FIRST_REPORT_002 was exclusively created and marked read-only. Exact inventories, reviewed hypotheses and coverage are in that report, READ_LEDGER_002.json and REVIEW_SCOPE_002.json.

First open arrow: exclude the full original unit-plane Cauchy/source realization for every legal distinct nonnested X0 pair satisfying the surviving graph and spectral necessary conditions.

Complete X0, general X2/N2/M and original uniqueness remain open. This is not a full-X0 reconstruction or a whole-problem/formal verification. This scoped stage ends; the round does not.
'@
Write-NewText 'RESULT.md' $result
$delta = [ordered]@{
    created_at_utc = [DateTime]::UtcNow.ToString('o'); stage = 'R1_002'; terminal_verdict = 'CHECKPOINT'
    proposal_only_no_control_edits = $true; canonical_claims_promoted = @()
    reviewed_frozen_author_sha256 = $proofHash; first_report_sha256 = $firstHash
    scoped_finding = 'No scoped gap found in A001 sections 5-7 with reconstructed actual original-problem dependencies; no repair or new assumption.'
    complete_X0_proved = $false; original_problem_proved = $false; full_X0_reconstruction_credit = 0
    first_open_arrow = $scope.first_open_arrow
    reviewer_added_details_independently_reviewed = $false
    activation_id = $scope.activation_id; T0_utc = $scope.T0_utc; HARD_END_utc = $scope.HARD_END_utc
    identifiers_reset = $false; stage_ended = $true; round_ended = $false
    memory_search_denials_unchanged = $true; whole_verifier_called = $false; formalization_run = $false
}
Write-NewText 'STATE_DELTA.json' ($delta | ConvertTo-Json -Depth 8)
$graph = @'
flowchart TD
    P[Original fixed k,d and coefficient-one plane wave; legal smooth Jordan materials]
    E[Equal full far fields imply equality only on E]
    I[Physical two real phases independent on every own-fluid open set]
    BO[Supplied R001 weighted finite-order proof and harmonic lift]
    G[Exposed tangency/common-arc exclusion; finite transverse X; Jordan envelope]
    C[Complete connected Lipschitz Jordan cells; zero traces and weak eigenproblem]
    N[Whole-wall crosscuts: exactly m cells of each color when X has 2m points]
    X0[X0: common fluid equals E]
    B[Cells lie in opposite materials; colors disjoint; omitted overlap ball]
    S[Cell ground eigenvalue simple; full N_le at least 3 per cell]
    V[Full zero-extended spectral spaces; ambient equality kernel ruled out by UCP]
    Q[Strict counts: N_lt D_j at least 3m; N_lt Omega at least 6m]
    F[Unitary planar Fourier and Bessel second-moment estimate]
    A[Strict material and union area necessary conditions]
    R[Nonorthogonal radial geometry violating a bound is excluded]
    O[OPEN: exclude surviving full original-source X0 realization]
    D[Section 4 phase-energy diagnostics: dependency screening only]
    P --> E
    P --> I
    I --> BO
    BO --> G
    E --> G
    G --> C
    G --> N
    I --> C
    G --> B
    X0 --> B
    C --> S
    C --> V
    B --> V
    S --> Q
    V --> Q
    N --> Q
    Q --> A
    F --> A
    X0 --> A
    A --> R
    Q -. necessary conditions do not close .-> O
    A -. no forced violation .-> O
    D -. not a premise of Q .-> O
'@
Write-NewText 'DEPENDENCY_GRAPH.mmd' $graph
$log = [ordered]@{
    completed_at_utc = [DateTime]::UtcNow.ToString('o'); frozen_payloads_checked = 15; exact_references_checked = 13
    all_hashes_and_sizes_match = $true; unlisted_frozen_payloads = 0
    full_content_read_entries = $readEntries.Count; hash_only_entries = $hashOnly.Count
    first_report_created_at_utc = $firstAt; first_report_creation_mode = 'FileMode.CreateNew'
    first_report_read_only = (([IO.File]::GetAttributes($firstPath) -band [IO.FileAttributes]::ReadOnly) -ne 0)
    first_report_sha256 = $firstHash
    no_math_computation_performed_by_script = $true
}
Write-NewText 'raw/PACKET_BUILD_002.json' ($log | ConvertTo-Json -Depth 6)
$log | ConvertTo-Json -Depth 6
