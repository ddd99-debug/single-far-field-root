$ErrorActionPreference = 'Stop'
$outDir = Join-Path (Get-Location) 'results/c018_topology/T036/authors/C'
$oids = @('d47d358929c3ba2d212e5f034baf9ee5293f8a50','af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977','94496158cc3b37a681796a2e54af38f1a2a32552','05df21c805bff63afbc98b46972a194b0f0a21ed','88b3182f810ea8396ae6c0a39e3c031e3820e2c8','00ca9a2ebb04444198323fabf5feddcfedab9b64','608ff02c69d79642f6cead593192805d0fa158e5','a2fc78519d74fbfade696186b20e9b9d1e6a9ed3','2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3','4173df8de8edbb183eadc957faa8c5c30aef32c3')
$pattern = '"blob_oid": "(' + ($oids -join '|') + ')"'
$rows = foreach ($line in (rg $pattern 'inputs/c107/BLOB_INDEX.jsonl')) {
  $e = $line | ConvertFrom-Json
  $item = Get-Item -LiteralPath $e.staged_path
  $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $e.staged_path).Hash.ToLowerInvariant()
  if ($hash -ne $e.sha256 -or $item.Length -ne $e.bytes) { throw "Input mismatch: $($e.staged_path)" }
  [ordered]@{ blob_oid=$e.blob_oid; staged_path=$e.staged_path; bytes=$item.Length; sha256=$hash; index_equal=$true; aliases=$e.aliases; read_scope='FULL'; scope_note='Full selected statement/proof text, including repeated carried appendices. Other files in the historical stage are not implied read. See C005 for exact uses.' }
}
if (@($rows).Count -ne $oids.Count) { throw 'Missing selected index row' }
$otherPaths = @('data/c018_topology/T036.md','data/c018_topology/T036.refs/TASK.md','data/c018_topology/T036.refs/MANIFEST.json','data/c018_topology/T036.refs/VERIFIED_INPUT_BINDING.json','data/c018_topology/T036.refs/SOURCE_BINDINGS.json','data/c018_topology/T036.refs/baseline_T035/RESULT.md','data/c018_topology/T036.refs/baseline_T035/topology_T035/review_packet002/STATEMENT.md','results/c018_topology/T036/ACTUAL_OBJECT_AND_SPACES.md','results/c018_topology/T036/lead/M001_SEAM_AND_AVAILABILITY.md','results/c018_topology/T036/lead/M002_ACTUAL_HANDOFF_AND_SOURCE_CORRECTION.md','results/c018_topology/T036/lead/M003_COMPLETE_SEPARATOR_PRIOR_TEST.md','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/query-memory/SKILL.md')
$current = foreach ($p in $otherPaths) {
  $item=Get-Item -LiteralPath $p
  [ordered]@{path=$p;bytes=$item.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant();read_scope='FULL'}
}
$s65=[IO.File]::ReadAllText((Join-Path (Get-Location) 'inputs/c107/corpus_text/af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977.txt'))
$s66=[IO.File]::ReadAllText((Join-Path (Get-Location) 'inputs/c107/corpus_text/05df21c805bff63afbc98b46972a194b0f0a21ed.txt'))
$marker='# Complete proof of S(A)-(B)'
$appendixEqual=$s66.Substring($s66.IndexOf($marker)).Trim().Equals($s65.Trim())
$p76=[IO.File]::ReadAllText((Join-Path (Get-Location) 'inputs/c107/corpus_text/00ca9a2ebb04444198323fabf5feddcfedab9b64.txt'))
$p77=[IO.File]::ReadAllText((Join-Path (Get-Location) 'inputs/c107/corpus_text/a2fc78519d74fbfade696186b20e9b9d1e6a9ed3.txt'))
$begin='# Complete carrying exposed-contact dependency'
$a76=$p76.Substring($p76.IndexOf($begin)); $a76=$a76.Substring(0,$a76.IndexOf('# Appendix II:')).Trim()
$a77=$p77.Substring($p77.IndexOf($begin)); $a77=$a77.Substring(0,$a77.IndexOf('# Appendix 2')).Trim()
$foundationEqual=$a76.Equals($a77)
$binding=Get-Content -Raw 'data/c018_topology/T036.refs/SOURCE_BINDINGS.json' | ConvertFrom-Json
$baselineChecks=foreach($s in $binding.required_baseline_sources){[ordered]@{path=$s.staged;sha256_equal=((Get-FileHash -Algorithm SHA256 -LiteralPath $s.staged).Hash.ToLowerInvariant() -eq $s.sha256);bytes_equal=((Get-Item -LiteralPath $s.staged).Length -eq $s.bytes)}}
$report=[ordered]@{at=[DateTime]::UtcNow.ToString('o');author='C';problem_id='c018_topology/T036';source_index_scope='Targeted C065/C066/C076/C077/C084 only, navigation index not proof';selected_originals=$rows;current_inputs=$current;duplicate_content_checks=[ordered]@{C066_appendix_C065_P_equal=$appendixEqual;C077_C033_appendix_C076_equal=$foundationEqual};baseline_binding_checks=$baselineChecks;not_read=@('Unselected historical originals and review verdicts','T035 full phase certificate proof','A or B current author reports','Public graph papers');external_retrieval='NOT_USED';memory_or_search_retries='NONE'}
$report | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outDir 'READ_SCOPE.json') -Encoding utf8
[ordered]@{selected_rows=@($rows).Count;all_index_hashes_equal=$true;duplicate_content_checks=$report.duplicate_content_checks;baseline_checks=$baselineChecks} | ConvertTo-Json -Depth 5
