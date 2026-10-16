$ErrorActionPreference='Stop'
$runRoot=(Get-Location).Path
$resultRoot=Join-Path $runRoot 'results/cb2d/CB2D-R001-20261016'
$parts=@(
 'math/B/BOUNDARY_JET_PROOF_001.md',
 'math/C/BOUNDARY_ORDER_AND_TRANSFER.md',
 'math/C/EXPOSED_GEOMETRY_DRAFT.md',
 'math/ROOT_ERRATA_001.md',
 'math/ROOT_TWO_PHASE_CONTACT_001.md',
 'math/C/ACTIVE_FILLED_CELLS.md',
 'math/C/STREAM_VORTEX_PROPOSITION.md',
 'math/A/PROOF_DRAFT_001.md',
 'math/A/ANGULAR_COMMUTATOR.md',
 'math/B/RADIAL_MONODROMY_BOUNDARY_001.md',
 'math/B/MONODROMY_SOURCE_PAIRING_001.md',
 'math/ROOT_FULL_SOURCE_RADIATION_001.md',
 'math/ROOT_TRANSVERSE_STRIP_COST_001.md'
)
$builder=[Text.StringBuilder]::new()
[void]$builder.AppendLine('# CB2D-R001-20261016 工作蓝图：CHECKPOINT')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('原题未证明。这是完整范围稿的按依赖顺序汇编，不是可提交整题验证的完整候选，不得重命名blueprint_verified.md。S1-S9独立审查状态见reviews/ROOT_ADJUDICATION.md；全部仅AUDIT_FINDING_ONLY。各冻结稿的时序用语保留，ROOT_ERRATA_001明确澄清，原始一般目标在全文最后逐字保留。完整物理假设以末尾原题为准，不加入解析壁、非共振或其他便利假设。标准源接口的二维归一化与完整依赖见DEPENDENCIES.md。')
$binding=@()
foreach($part in $parts) {
  $full=Join-Path $resultRoot $part
  [void]$builder.AppendLine('')
  [void]$builder.AppendLine('<!-- BEGIN COMPLETE SCOPED DOCUMENT: '+$part+' -->')
  [void]$builder.Append([IO.File]::ReadAllText($full))
  [void]$builder.AppendLine('')
  [void]$builder.AppendLine('<!-- END COMPLETE SCOPED DOCUMENT: '+$part+' -->')
  $binding += [pscustomobject]@{path=$part;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $full).Hash.ToLower()}
}
$original=[IO.File]::ReadAllText((Join-Path $runRoot 'data/cb2d/CB2D-R001-20261016.md'))
[void]$builder.AppendLine('')
[void]$builder.AppendLine('# theorem target:cb2d-full-original')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('## statement')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('<!-- ORIGINAL STATEMENT BYTES BEGIN -->')
[void]$builder.Append($original)
[void]$builder.AppendLine('<!-- ORIGINAL STATEMENT BYTES END -->')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('## proof')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('未完成。以上完整范围证明给必要几何、谱、流与完整源限制，并非一般唯一性的证明。唯一首个开放箭头：固定单位平面波的完整源条件 ⇒ 完整填充比较单元及严格嵌套环域不承载第二条实际零壁。原题状态UNRESOLVED；整题verify_proof_service未调用，RETHLAS_VERIFIED与HORIZON_LEAN_VERIFIED均未取得。')
[IO.File]::WriteAllText((Join-Path $resultRoot 'blueprint.md'),$builder.ToString(),[Text.UTF8Encoding]::new($false))
$binding | ConvertTo-Json -Depth 10 | Set-Content -Encoding utf8 (Join-Path $resultRoot 'BLUEPRINT_BINDING.json')
$readback=[IO.File]::ReadAllText((Join-Path $resultRoot 'blueprint.md'))
$start=$readback.IndexOf('<!-- ORIGINAL STATEMENT BYTES BEGIN -->')
$start=$readback.IndexOf("`n",$start)+1
$end=$readback.IndexOf('<!-- ORIGINAL STATEMENT BYTES END -->',$start)
$identical=[string]::Equals($readback.Substring($start,$end-$start),$original,[StringComparison]::Ordinal)
if(-not $identical){throw 'Original statement changed in assembly'}
[pscustomobject]@{scoped_documents=$parts.Count;main_statement_exact=$identical;full_target='UNRESOLVED';eligible_for_whole_problem_verifier=$false} | ConvertTo-Json
