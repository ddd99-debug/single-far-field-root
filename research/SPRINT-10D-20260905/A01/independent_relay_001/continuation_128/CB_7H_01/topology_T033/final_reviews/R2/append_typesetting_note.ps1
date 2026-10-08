$ErrorActionPreference='Stop'
$reportPath=Join-Path $PSScriptRoot 'INITIAL_REPORT.md'
$logPath=Join-Path $PSScriptRoot 'OUTPUT_FORMAT_NOTE_001.json'
if(Test-Path -LiteralPath $logPath){throw 'Append-only format-note record already exists.'}
$beforeBytes=[IO.File]::ReadAllBytes($reportPath)
$beforeHash=(Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$note=@'

## Append-only typesetting clarification before the initial freeze

The first common-foundations paragraph (line 22 of the original report prefix) contains an accidental U+0005 character immediately before the letters `nu`. Read that symbol as the material-outward unit normal **nu**, explicitly defined again immediately below. The original prefix is preserved to respect the append-only requirement. Several inline TeX expressions appear inside ordinary parentheses, with a few TeX command backslashes missing: `operatorname{Re}` means real part, `partial` means the indicated partial derivative, and named Greek symbols retain their stated meanings. The layer jump is **exterior normal derivative minus interior normal derivative equals minus the positive-layer density mu**; the subtracted layer in the actual total field has the opposite jump. In the reciprocal formula, `U(., -theta)` denotes the testing total field with incident direction minus theta; the dummy-point punctuation does not add an argument. These are typesetting clarifications only. No mathematical conclusion, input byte, hypothesis, scope, or assessment has changed. The saved output-format record binds the preserved original prefix and this appended clarification.
'@
[IO.File]::AppendAllText($reportPath,$note,[Text.UTF8Encoding]::new($false))
$afterBytes=[IO.File]::ReadAllBytes($reportPath)
$prefixUnchanged=$true
for($i=0;$i -lt $beforeBytes.Length;$i++){if($beforeBytes[$i] -ne $afterBytes[$i]){$prefixUnchanged=$false;break}}
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');classification='R2 output typesetting only; not candidate error or service failure';original_prefix_bytes=$beforeBytes.Length;original_prefix_sha256=$beforeHash;original_prefix_preserved=$prefixUnchanged;appended_note=$note;report_sha256_after_append=(Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant();input_packet_modified=$false;mathematical_assessment_changed=$false}
$json=$record|ConvertTo-Json -Depth 6
$stream=[IO.File]::Open($logPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try{$data=[Text.UTF8Encoding]::new($false).GetBytes($json);$stream.Write($data,0,$data.Length)}finally{$stream.Dispose()}
$json
if(-not $prefixUnchanged){exit 2}
