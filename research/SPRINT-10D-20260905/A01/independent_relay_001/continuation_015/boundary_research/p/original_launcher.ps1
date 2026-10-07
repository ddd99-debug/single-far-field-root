$ErrorActionPreference = 'Stop'
$c015Root = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$c015Dir = Join-Path $c015Root 'logs/relay001/continuation_015_boundary'
if (Test-Path -LiteralPath $c015Dir) { throw 'Existing one-shot log directory: preserve; do not duplicate uncertain launch.' }
New-Item -ItemType Directory -Path $c015Dir | Out-Null
$c015Log = Join-Path $c015Dir 'native.log'
$c015Final = Join-Path $c015Dir 'final.md'
$c015Status = Join-Path $c015Dir 'run_status.json'
$c015State = @{ state='running'; model='gpt-6-astra'; effort='ultra'; fresh_session=$true; problem_id='relay001/continuation_015_boundary'; started_at_utc=(Get-Date).ToUniversalTime().ToString('o') }
function Save-C015State { [System.IO.File]::WriteAllText($c015Status, ($c015State | ConvertTo-Json), [System.Text.UTF8Encoding]::new($false)) }
Save-C015State
Write-Output ($c015State | ConvertTo-Json -Compress)
Set-Location -LiteralPath $c015Root
$c015Exit = 1
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $c015Root `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $c015Final `
      'Use native AGENTS.md and solve the exact original problem in data/relay001/continuation_015_boundary.md. Use problem_id=relay001/continuation_015_boundary and reference_dir=data/relay001/continuation_015_boundary.refs if it exists. First read the full current input, initialize native memory and save your own preliminary judgment before selected old proofs. Follow the exact current output/freeze boundaries. Actually pursue an original physical fixed-plane proof or counterexample mechanism, using the full current staged input and choosing a substantive original-target method distinct from the concluded C015 phase/source/distributional reductions and the bounded local-fiber geometry investigation assigned outside your session. Choose your method independently and perform real research; a local lemma is not the original endpoint.' `
      2>&1 | Out-File -LiteralPath $c015Log -Encoding utf8
    $c015Exit = $LASTEXITCODE
}
catch { $_ | Out-File -LiteralPath $c015Log -Append -Encoding utf8; $c015Exit = 1 }
finally {
    $c015State.state='terminal'
    $c015State.exit_code=$c015Exit
    $c015State.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-C015State
}
Write-Output ($c015State | ConvertTo-Json -Compress)
exit $c015Exit
