$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$expectedSuffix = '\continuation_151\activations\20261020T080540Z\native\generation'
if (-not $workspaceRoot.EndsWith($expectedSuffix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Unexpected workspace.'
}
$utf8 = [Text.UTF8Encoding]::new($false)
function LocalPath([string]$relative) {
    $absolute = [IO.Path]::GetFullPath([IO.Path]::Combine($workspaceRoot,$relative))
    if (-not $absolute.StartsWith($workspaceRoot.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)) {
        throw 'Path outside workspace.'
    }
    return $absolute
}
function SaveText([string]$relative,[string]$body) {
    $absolute = LocalPath $relative
    if (Test-Path -LiteralPath $absolute) { throw "Refusing to overwrite frozen output: $relative" }
    [IO.File]::WriteAllText($absolute,$body,$utf8)
}
function Digest([string]$relative) {
    return (Get-FileHash -LiteralPath (LocalPath $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$packet = 'results/c151/review_001'
if (Test-Path -LiteralPath (LocalPath "$packet/REVIEW_READY")) {
    throw 'Already frozen; no files were changed.'
}
$map = Get-Content -LiteralPath (LocalPath 'data/c151.refs/FIXED_SOURCE_MAP.json') -Raw | ConvertFrom-Json
$bindings = @()
foreach ($sourceId in @('SRC_003','SRC_004')) {
    $entry = $map | Where-Object { $_.id -eq $sourceId }
    $actual = Digest $entry.local
    if ($actual -ne $entry.sha256) { throw "Source mismatch: $sourceId" }
    $destination = "$packet/DEPENDENCY_$sourceId.txt"
    if (Test-Path -LiteralPath (LocalPath $destination)) { throw 'Dependency copy already exists.' }
    Copy-Item -LiteralPath (LocalPath $entry.local) -Destination (LocalPath $destination)
    if ((Digest $destination) -ne $entry.sha256) { throw 'Copy mismatch.' }
    $bindings += [ordered]@{
        id=$sourceId
        immutable_commit=$entry.ref
        immutable_path=$entry.remote_path
        source_path=$entry.local
        packet_full_body=$destination
        sha256=$actual
        full_text_supplied=$true
        original_bytes_preserved=$true
        author_read='Complete mathematical text reconstructed; see READ_SCOPE.json'
    }
}
$seed = [IO.File]::ReadAllText((LocalPath 'data/c151.refs/SRC_003'))
$carry = [IO.File]::ReadAllText((LocalPath 'data/c151.refs/SRC_004'))
if (-not $carry.Contains($seed)) { throw 'Full inline dependency missing.' }

$dependencies = [ordered]@{
    review_id='c151/review_001'
    policy='Only the recalled initial physical/field/geometry assertions are consumed; no new claim inherits an old return.'
    dependencies=@(
        [ordered]@{
            id='OLD_PHYSICAL_AND_SOURCE_CLOSURE'
            source='SRC_003'
            complete_text='DEPENDENCY_SRC_003.txt'
            also_fully_embedded_in='DEPENDENCY_SRC_004.txt lines138-2421'
            used_scopes=@(
                'Original smooth-D physical two-phase fields, gamma, full plane compensation and analytic physical fluid germs',
                'Original complete source closure and compatible leaf/Goursat/Hartogs inputs used by the full soft-shell theorem'
            )
            source_ranges=@(@(331,459),@(816,1277),@(1280,1994),@(1997,2284))
            excludes='No C151 new-domain continuation imported'
        },
        [ordered]@{
            id='OLD_COMPLETE_INITIAL_GRAPH_AND_N'
            source='SRC_004'
            complete_text='DEPENDENCY_SRC_004.txt'
            used_scopes=@(
                'Full eta, root and physical wall calibration; complete F_tau(W) field atlas and positive old source buffer',
                'Complete paid N endpoint connections, all mu and exact initial residual disk',
                'B/O fixed boundary and full original class/plane compensation'
            )
            source_ranges=@(@(2488,2552),@(2743,2976),@(3604,3867))
            excludes='B/O is not applied to the full-I inner disk; only the original short complete-class interval is inherited'
        }
    )
    standard_steps_proved_in_packet=@(
        'Green sign and real shell jump',
        'Small-sphere flux on a complex spacelike graph',
        'Holomorphic open matching and finite initial cover',
        'Rank-one inverse and nonnull conormal bounds',
        'Hermitian tangent inverse and local compact source motion'
    )
    coordinator_notes_are_premises=$false
    external_analytic_domain_theorem_used=$false
}
SaveText "$packet/DEPENDENCIES.json" ($dependencies | ConvertTo-Json -Depth 12)
$bindingDocument = [ordered]@{
    review_id='c151/review_001'
    frozen_utc=[DateTime]::UtcNow.ToString('o')
    bindings=$bindings
    exact_inline_correspondence=[ordered]@{
        source='SRC_003 lines1-2284'
        destination='SRC_004 lines138-2421'
        exact_complete_text_containment=$true
        all_inline_ancestors_supplied=$true
    }
}
SaveText "$packet/DEPENDENCY_BINDINGS.json" ($bindingDocument | ConvertTo-Json -Depth 12)

$statement = [IO.File]::ReadAllText((LocalPath "$packet/STATEMENT.md"))
$proof = [IO.File]::ReadAllText((LocalPath "$packet/PROOF.md"))
$request = [ordered]@{
    problem_id='c151'
    review_id='review_001'
    activation='C151_20261020T080540Z'
    request_status='PREPARED_NOT_SUBMITTED_BY_AUTHOR'
    submission_owner='COORDINATOR'
    requested_model='gpt-6-astra'
    requested_reasoning='ultra'
    requested_service_tier='priority'
    backend_attestation='UNKNOWN'
    scope='Actual initial complete-period atlas, exact real-rim jump, corrected full soft-map conormal bounds and local source-motion estimates ONLY'
    instructions='Independently reconstruct the frozen restricted statement and proof from the supplied full dependency text. Identify the first false or unsupported line if any. Do not infer original C151 completion from correctness. Do not import coordinator proposals as accepted theorems.'
    statement=$statement
    statement_sha256=(Digest "$packet/STATEMENT.md")
    proof=$proof
    proof_sha256=(Digest "$packet/PROOF.md")
    dependencies=$dependencies
    dependency_bindings=$bindingDocument
    dependency_bodies=@(
        [ordered]@{
            source='SRC_004'
            sha256=(Digest 'data/c151.refs/SRC_004')
            text=$carry
            includes='The full SRC_003 proof and all used inline ancestors are included exactly at lines138-2421. Exact original SRC_003 bytes are also supplied separately in the packet.'
        }
    )
    exclusions=@(
        'No new actual field domain outside the complete old atlas',
        'No full future source-cycle family or full-I inner-disk continuation',
        'No enlargement of the original complete-Xi interval',
        'No useful same-Q middle, T_QN or general CB',
        'No replacement or cancellation of the original nonzero -U_sigma^G compensation',
        'No formal proof or inherited verification of new claims'
    )
    first_unpaid_proposition='Finite compatible continuation of the actual initial exterior-period atlas over all K_in^tr in paid actual-field charts, or a new instantiated analytic-domain theorem, with both phases, all mu, open matches, all jumps and positive margins.'
}
SaveText "$packet/REQUEST.json" ($request | ConvertTo-Json -Depth 20)

$fileNames = @('STATEMENT.md','PROOF.md','DEPENDENCIES.json','DEPENDENCY_BINDINGS.json',
    'REQUEST.json','DEPENDENCY_SRC_003.txt','DEPENDENCY_SRC_004.txt')
$manifest = [ordered]@{
    review_id='c151/review_001'
    frozen_utc=[DateTime]::UtcNow.ToString('o')
    files=@($fileNames | ForEach-Object {
        [ordered]@{path=$_;sha256=(Digest "$packet/$_");bytes=(Get-Item -LiteralPath (LocalPath "$packet/$_")).Length}
    })
    mathematical_status='AUTHOR_RESEARCH_AWAITING_FRESH_REVIEW'
    author_submission_count=0
}
SaveText "$packet/PACKET_SHA256.json" ($manifest | ConvertTo-Json -Depth 10)
$ready = @"
READY_FOR_COORDINATOR_SUBMISSION
review_id=c151/review_001
status=FROZEN_AUTHOR_RESEARCH
request_sha256=$(Digest "$packet/REQUEST.json")
manifest_sha256=$(Digest "$packet/PACKET_SHA256.json")
author_submitted=false
fresh_independent_return_required=true
original_goal_complete=false
"@
SaveText "$packet/REVIEW_READY" ($ready + "`n")
$parsed = Get-Content -LiteralPath (LocalPath "$packet/REQUEST.json") -Raw | ConvertFrom-Json
if ($parsed.statement -cne $statement -or $parsed.proof -cne $proof) { throw 'Request text round trip failed.' }
if ($parsed.dependency_bodies[0].text -cne $carry) { throw 'Full dependency body round trip failed.' }
[ordered]@{
    status='FROZEN_READY_NOT_SUBMITTED'
    review_id='c151/review_001'
    request_sha256=(Digest "$packet/REQUEST.json")
    packet_manifest_sha256=(Digest "$packet/PACKET_SHA256.json")
    complete_dependency_body_round_trip=$true
    immutable_byte_copies_match=$true
} | ConvertTo-Json
