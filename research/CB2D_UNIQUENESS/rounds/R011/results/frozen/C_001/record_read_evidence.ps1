$ErrorActionPreference = 'Stop'
$workspaceRoot = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R011\native\C'
$outputRoot = Join-Path $workspaceRoot 'results\R011_C'
$rawRoot = Join-Path $outputRoot 'raw'
New-Item -ItemType Directory -Path $rawRoot -Force | Out-Null

# These are actual ranges displayed in the current conversation before this
# script was written. Rehashing below verifies bytes; it is not a second claim
# of mathematical reading or any native-memory receipt.
$specifications = @(
    @('data/cb2d/CB2D-R001-20261016.md',60,'6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876','authoritative complete problem','1-60'),
    @('input/NEXT_TASK.md',66,'c7ed155682fa9eaa7e188bace50c7701421ee9fd716d8c110fe7c4fb104af65e','operative actual human request','1-66'),
    @('input/PROJECT_BINDING.json',14,'e74bc5fe60b56e8dbc2924bd7695f79a06a0116e3aeedd5a3ed22c872623cad0','activation and target binding','1-14'),
    @('input/EXACT_INPUTS.json',190,'debab348eb3f93aa2f29526d61a2564bfd61450c70d96a97cdcd08f8684c3c17','fixed input byte manifest; not proof acceptance','1-190'),
    @('input/FAILURE_AND_PERSISTENCE_LIMITS.md',8,'3c8f52eddcee9883a783fbaadf5dd6f24604ba9f333e97342ac72d7aec37eb5b','current denials, absences and frozen routes','1-8'),
    @('data/cb2d/CB2D-R001-20261016.refs/R010/REPORT.md',97,'cf4da277a90fc7a7aa6c4fae91c5430d534426a836be5711590170d59bf0767c','required first R010 status read; not a replacement for proofs','1-97'),
    @('data/cb2d/CB2D-R001-20261016.refs/R010/PROOF_INVENTORY.md',24,'05edac2182d8a8422e825c786941ff34e70c74e1d0bb20c156dd0c08f101466e','required first R010 inventory read','1-24'),
    @('data/cb2d/CB2D-R001-20261016.refs/R010/REVIEW_SCOPE.md',15,'5e20055032a2686b23ea5ba253998e065b99172709d2bbfbf94a9cf59dbd8f87','required first R010 review-scope read','1-15'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md',63,'3c5faa7b9bbd3caf842b11610380d0834542e8f251dfc01f0f515cce789a6b32','local skill; current human file-only limits override memory tools','1-63'),
    @('.agents/skills/construct-counterexamples/SKILL.md',80,'d2ee4da4d4b9fcc66133e661f58eee8ab37da4df93d61eafa38abd80b13141d2','local skill for intermediate-claim pressure tests, not physical search','1-80'),
    @('data/cb2d/CB2D-R001-20261016.refs/R010/results/frozen/C_002/PERSONAL_DERIVATION_002.md',315,'418cc25cbda0cd6a0e2bf52b92921c952d07b7853bee9fec140f7ea45623fbe2','full required C002 proof before use; author calculation only','1-300,301-315'),
    @('data/cb2d/CB2D-R001-20261016.refs/R010/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md',343,'cc1729284779ce0641e0b34ed10acd06aefb3fa0e8148119a318d80a37e38562','full required MAIN003 proof before use; author calculation only','1-343'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/PLANAR_STARTING_IDENTITIES.md',86,'fbc8eba4cf3eb993674a318fc64495afcabe4a912c2b5ca305bf7d6966ff18ad','complete planar normalization and domain cautions','1-86'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md',120,'a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990','complete cell geometry and actual-field boundary proof; dependencies read separately','1-120'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_TWO_PHASE_CONTACT_001.md',54,'6f54443c03600591c54ce05f1ec1fb2bdf3e2662127ea2383c3f5a2e9eb27d7b','complete phase-contact background; gcd is not used for capacity test','1-54'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md',10,'f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5','complete errata and historical BO clarification','1-10'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md',96,'42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a','complete actual source and flux proof; required flux rederived in C001','1-96'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/B/BOUNDARY_JET_PROOF_001.md',151,'920a90a48c2643287085ea7c3b9582de48992db12105e5215df07db0bb1c46af','complete self-contained finite-order proof supplies geometry BO dependency','1-151'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md',97,'408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3','complete exposed geometry proof; BO paid using fully read B proof, not old labels','1-97')
)

$exactInputs = Get-Content -LiteralPath (Join-Path $workspaceRoot 'input/EXACT_INPUTS.json') -Raw | ConvertFrom-Json
$entries = @()
$sequence = 0
foreach ($spec in $specifications) {
    $sequence++
    $relative = [string]$spec[0]
    $absolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if (-not $absolute.StartsWith($workspaceRoot + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw "Input leaves workspace: $relative"
    }
    $actualHash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualLines = [IO.File]::ReadAllLines($absolute).Length
    $actualBytes = (Get-Item -LiteralPath $absolute).Length
    if ($actualHash -ne $spec[2] -or $actualLines -ne $spec[1]) {
        throw "Original reading evidence changed: $relative"
    }
    $referencePrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
    $manifestEntry = $null
    if ($relative.StartsWith($referencePrefix)) {
        $referencePath = $relative.Substring($referencePrefix.Length)
        $manifestEntry = @($exactInputs.files | Where-Object { $_.reference_path -eq $referencePath })
        if ($manifestEntry.Count -ne 1) { throw "Missing or duplicate manifest binding: $relative" }
        $manifestEntry = $manifestEntry[0]
        if ($actualHash -ne $manifestEntry.sha256 -or $actualBytes -ne $manifestEntry.bytes) {
            throw "Fixed byte manifest mismatch: $relative"
        }
    }
    $ranges = @()
    foreach ($rangeText in ([string]$spec[4]).Split(',')) {
        $ends = $rangeText.Split('-')
        $ranges += [ordered]@{first_line=[int]$ends[0]; last_line=[int]$ends[1]}
    }
    $entry = [ordered]@{
        reading_order=$sequence
        path=$relative
        sha256_at_initial_display=[string]$spec[2]
        sha256_at_metadata_recheck=$actualHash
        bytes=$actualBytes
        line_count=$actualLines
        actual_displayed_read_ranges=$ranges
        complete_text_read=$true
        reading_evidence='Line-numbered exec_command outputs in this active conversation; no truncated ranges counted'
        use=[string]$spec[3]
        byte_recheck_matches_initial_display=$true
        fixed_exact_inputs_binding_present=($null -ne $manifestEntry)
        fixed_exact_inputs_bytes_and_hash_match=if($null -ne $manifestEntry){$true}else{$null}
        fixed_commit=if($null -ne $manifestEntry){$manifestEntry.fixed_commit}else{$null}
        proof_acceptance_inferred_from_hash=$false
    }
    $entries += $entry
}

$ledger = [ordered]@{
    schema='R011_C_visible_read_ledger_v1'
    problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R011-20261019T112534Z-f3360c5e'
    recorded_utc=[DateTime]::UtcNow.ToString('o')
    scope='Reads and byte recheck within the own native C workspace only'
    interpretation='Displayed ranges record actual reading; metadata recheck is byte verification only. Neither is independent proof verification.'
    per_read_timestamps='Not individually captured; no synthetic timestamps assigned. Reading order and displayed ranges retained.'
    required_first_R010_order=@('REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md')
    files=$entries
    explicitly_not_read_or_relied_on=@(
        'R010 A001 section 9 original proof and R1 reconstruction: only their review status was read in REPORT/INVENTORY/REVIEW_SCOPE; not used as a mathematical dependency.',
        'R010 B002 complete proof: not used; no continuation theorem imported from its summary.',
        'Any history file not listed here: no reading or independent acceptance claimed.',
        'External global skills, parent directories, home configuration, and remote repository: not read.'
    )
    persistence='ordinary visible output files only; no native-memory success claimed'
    previous_denials_and_missing_receipts='preserved; memory/search tools not called or replayed'
    nested_models=0
    independent_review_of_new_derivation=$false
}
$ledger | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_001.json') -Encoding utf8

$delta = Get-Content -LiteralPath (Join-Path $outputRoot 'STATE_DELTA_001.json') -Raw | ConvertFrom-Json
$delta | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outputRoot 'STATE_DELTA.json') -Encoding utf8

$validation = [ordered]@{
    checked_utc=[DateTime]::UtcNow.ToString('o')
    entries=$entries.Count
    all_initial_display_hashes_and_line_counts_match=$true
    all_available_exact_input_bindings_match=$true
    ledger_json_parse=(($ledger | ConvertTo-Json -Depth 12 | ConvertFrom-Json).schema -eq 'R011_C_visible_read_ledger_v1')
    delta_terminal_verdict=$delta.terminal_verdict
    canonical_state_changed=$false
    mathematical_validation='No numerical mathematical claim. This is file evidence validation, not independent proof review.'
}
$validation | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $rawRoot 'READ_EVIDENCE_CHECK_001.json') -Encoding utf8
$validation | ConvertTo-Json -Depth 5
