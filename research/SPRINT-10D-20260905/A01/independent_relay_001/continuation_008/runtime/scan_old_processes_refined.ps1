[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$TokensFile)
$ErrorActionPreference='Stop'
$tokens = (Get-Content -Raw -Encoding UTF8 -LiteralPath $TokensFile | ConvertFrom-Json).tokens
$all = @(Get-CimInstance Win32_Process)
$selfRow = $all | Where-Object ProcessId -eq $PID | Select-Object -First 1
$exclude = @($PID, $selfRow.ParentProcessId)
$matches = @()
foreach ($entry in $all) {
    if ($exclude -contains $entry.ProcessId -or [string]::IsNullOrEmpty($entry.CommandLine)) { continue }
    $found = @($tokens | Where-Object { if ($_ -eq "c007") { [regex]::IsMatch($entry.CommandLine,"(?i)(?<![A-Za-z0-9])c007(?![A-Za-z0-9])") } else { $entry.CommandLine.IndexOf($_,[StringComparison]::OrdinalIgnoreCase) -ge 0 } })
    if ($found.Count -gt 0) {
        $digest = [System.Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($entry.CommandLine))
        $matches += [ordered]@{pid=$entry.ProcessId;ppid=$entry.ParentProcessId;name=$entry.Name;executable=$entry.ExecutablePath;creation_date=$entry.CreationDate;matched_tokens=$found;command_line_sha256=([BitConverter]::ToString($digest).Replace('-','').ToLowerInvariant())}
    }
}
[ordered]@{utc=[DateTime]::UtcNow.ToString('o');method='Live Win32_Process CIM enumeration; command lines are matched but not published';processes_observed=$all.Count;processes_with_readable_commandline=@($all|Where-Object {-not [string]::IsNullOrEmpty($_.CommandLine)}).Count;excluded_self_and_parent_pids=$exclude;matches=$matches} | ConvertTo-Json -Depth 8
