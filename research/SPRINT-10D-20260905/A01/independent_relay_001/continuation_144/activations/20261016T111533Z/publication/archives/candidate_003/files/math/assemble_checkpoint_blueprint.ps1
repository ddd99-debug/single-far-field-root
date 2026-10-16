$ErrorActionPreference = 'Stop'
$draftRoot = $PSScriptRoot
$taskRootDraft = (Resolve-Path -LiteralPath (Join-Path $draftRoot '../..')).Path
$draftPath = Join-Path $draftRoot 'blueprint.md'
if (Test-Path -LiteralPath $draftPath) { throw 'Checkpoint blueprint already exists; use a new version rather than overwrite' }
$draftText = @'
# C144 working proof map — incomplete main target

Terminal verdict: CHECKPOINT. This is not a verified proof of T_QN. The two accepted scoped statements below are reproduced verbatim from their immutable submissions; their old submission-time status lines are historical. Their actual current acceptance is established only by the separate coordinator acceptance records and complete native returns.003 is a frozen final candidate pending independent review. No blueprint_verified.md is authorized by these results.

The complete proofs and used dependencies are retained in the linked immutable packets. This working map does not replace them with a verdict label. Source/kernel labels, both phases, complete Green layers and original plane compensation are unchanged.

'@
foreach ($draftSuffix in @('001','002','003')) {
    $draftPacket = 'review_' + $draftSuffix
    $draftStatus = if ($draftSuffix -eq '003') { 'Frozen pending independent review' } else { 'Independently accepted in the exact scoped statement' }
    $draftText += "`n`n# Supporting object $draftSuffix — $draftStatus`n`n"
    $draftText += Get-Content -LiteralPath (Join-Path $draftRoot ($draftPacket+'/STATEMENT_PACKET_'+$draftSuffix+'.md')) -Raw
    $draftText += "`n`n## Complete proof and dependency evidence for object $draftSuffix`n`n"
    $draftText += "[Full proof]($draftPacket/PROOF_PACKET_$draftSuffix.md), [complete dependencies]($draftPacket/DEPENDENCIES_PACKET_$draftSuffix.md), [frozen manifest]($draftPacket/REVIEW_READY.json).`n"
    if ($draftSuffix -ne '003') {
        $draftText += "[Actual native return]($draftPacket/NATIVE_VERIFICATION.json), [coordinator scoped acceptance](ACCEPTANCE_PACKET_$draftSuffix.json).`n"
    } else {
        $draftText += "No native verdict is asserted for003 at this working-checkpoint assembly. It does not prove target arrival or T_QN.`n"
    }
}
$originalTask = Get-Content -LiteralPath (Join-Path $taskRootDraft 'data/c144.md') -Raw
$targetStart = $originalTask.IndexOf('## 1. ')
$targetEnd = $originalTask.IndexOf('## 2. ')
if ($targetStart -lt 0 -or $targetEnd -le $targetStart) { throw 'Cannot locate original complete target section' }
$originalTargetSection = $originalTask.Substring($targetStart,$targetEnd-$targetStart).TrimEnd()
$draftText += "`n`n# Main target T_QN — unresolved`n`n## statement`n`n"
$draftText += $originalTargetSection
$draftText += @'


## proof status

No complete proof is supplied. The exact first unpaid arrow is: from the accepted same-Q closed source cone and the bounded complete local cycles to a complete SAME-FIELD relative Green transfer reaching a genuinely new forward target, with the original plane charge and every new source face, derivative layer, root cut and period paid.

The strict endpoint budget and main exclusion remain unproved. ROUTE_ASSESSMENT_029.md records the concrete limits of the attempted implementations without refuting T_QN or classifying all periods. RESULT.md and STATE_DELTA.json retain the accepted-versus-pending-versus-author distinction. This draft must not be renamed as a verified main proof.
'@
[IO.File]::WriteAllText($draftPath,$draftText,[Text.UTF8Encoding]::new($false))
[ordered]@{path='results/c144/blueprint.md';main_proof_complete=$false;original_target_section_copied_verbatim=$true} | ConvertTo-Json -Compress
