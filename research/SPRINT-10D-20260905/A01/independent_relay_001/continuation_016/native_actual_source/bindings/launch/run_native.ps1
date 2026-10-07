$ErrorActionPreference = 'Stop'
$c016Root = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$c016Dir = Join-Path $c016Root 'logs/relay001/continuation_016_actual_source'
if (Test-Path -LiteralPath $c016Dir) { throw 'Existing one-shot log directory: preserve; do not duplicate uncertain launch.' }
New-Item -ItemType Directory -Path $c016Dir | Out-Null
$c016Log = Join-Path $c016Dir 'native.log'
$c016Final = Join-Path $c016Dir 'final.md'
$c016Status = Join-Path $c016Dir 'run_status.json'
$c016State = @{ state='running'; model='gpt-6-astra'; effort='ultra'; fresh_session=$true; problem_id='relay001/continuation_016_actual_source'; started_at_utc=(Get-Date).ToUniversalTime().ToString('o') }
function Save-C016State { [System.IO.File]::WriteAllText($c016Status, ($c016State | ConvertTo-Json), [System.Text.UTF8Encoding]::new($false)) }
Save-C016State
Write-Output ($c016State | ConvertTo-Json -Compress)
Set-Location -LiteralPath $c016Root
$c016Exit = 1
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $c016Root `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $c016Final `
      'Use native AGENTS.md and the full current task in data/relay001/continuation_016_actual_source.md, problem_id=relay001/continuation_016_actual_source and its matching reference_dir. Follow the staged original-problem-first reading requirement and exact output boundaries. Attack the actual infinite nonlinear tail or make a substantive endpoint-directed method change as specified in this input. Perform substantive mathematics and necessary computation; neither a finite truncation nor a local result is the original endpoint.' `
      2>&1 | Out-File -LiteralPath $c016Log -Encoding utf8
    $c016Exit = $LASTEXITCODE
}
catch { $_ | Out-File -LiteralPath $c016Log -Append -Encoding utf8; $c016Exit = 1 }
finally {
    $c016State.state='terminal'
    $c016State.exit_code=$c016Exit
    $c016State.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-C016State
}
Write-Output ($c016State | ConvertTo-Json -Compress)
exit $c016Exit
