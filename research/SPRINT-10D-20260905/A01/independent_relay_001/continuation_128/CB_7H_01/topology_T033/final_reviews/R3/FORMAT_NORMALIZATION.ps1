$ErrorActionPreference='Stop'
$review=$PSScriptRoot
$inputPath=Join-Path $review 'INITIAL_REPORT.md'
$outputPath=Join-Path $review 'INITIAL_REPORT_READABLE.md'
$notePath=Join-Path $review 'FORMAT_NOTE.json'
if((Test-Path -LiteralPath $outputPath) -or (Test-Path -LiteralPath $notePath)){throw 'Append-only: format output exists'}
$original=[IO.File]::ReadAllText($inputPath)
$display=$false
$segmentsChanged=0
$fixedLines=foreach($line in ($original -split "`n",0,'SimpleMatch')){
    if($line.Trim() -eq '\['){$display=$true; $line; continue}
    if($line.Trim() -eq '\]'){$display=$false; $line; continue}
    if($display){$line;continue}
    $depth=0; $start=-1
    $segments=[Collections.Generic.List[object]]::new()
    for($i=0;$i -lt $line.Length;$i++){
        if($line[$i] -eq '('){if($depth -eq 0){$start=$i};$depth++}
        elseif($line[$i] -eq ')' -and $depth -gt 0){
            $depth--
            if($depth -eq 0){
                $openEsc=($start -gt 0 -and $line[$start-1] -eq '\')
                $closeEsc=($i -gt 0 -and $line[$i-1] -eq '\')
                $innerEnd=if($closeEsc){$i-1}else{$i}
                $inner=$line.Substring($start+1,$innerEnd-$start-1)
                if($openEsc -or $closeEsc -or $inner -match '\\[A-Za-z]|[_^=<>]'){
                    $from=if($openEsc){$start-1}else{$start}
                    $segments.Add([pscustomobject]@{from=$from;to=$i;text=('\('+$inner+'\)')})
                }
            }
        }
    }
    $rendered=$line
    for($j=$segments.Count-1;$j -ge 0;$j--){$s=$segments[$j];$old=$rendered.Substring($s.from,$s.to-$s.from+1);if($old -ne $s.text){$segmentsChanged++};$rendered=$rendered.Substring(0,$s.from)+$s.text+$rendered.Substring($s.to+1)}
    $rendered
}
$formatted=$fixedLines -join "`n"
$canonicalOriginal=$original.Replace('\(','(').Replace('\)',')')
$canonicalFormatted=$formatted.Replace('\(','(').Replace('\)',')')
if($canonicalOriginal -cne $canonicalFormatted){throw 'Formatting modified non-delimiter content'}
[IO.File]::WriteAllText($outputPath,$formatted,[Text.UTF8Encoding]::new($false))
$note=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');original='INITIAL_REPORT.md';readable_copy='INITIAL_REPORT_READABLE.md';issue='Inline math delimiter backslashes were inconsistently serialized in the original reviewer-authored report. The mathematical text and all findings were unaffected.';resolution='Original preserved unchanged. New readable copy normalizes only inline parenthesis delimiters.';semantic_check='After removing inline delimiter backslashes, both texts are exactly equal';segments_normalized=$segmentsChanged;packet_changed=$false;new_carrying_proof=$false;mathematical_rejection=$false;tool_or_computation_failure=$false;original_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $inputPath).Hash.ToLower();readable_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $outputPath).Hash.ToLower()}
[IO.File]::WriteAllText($notePath,($note|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
$note|ConvertTo-Json -Depth 5