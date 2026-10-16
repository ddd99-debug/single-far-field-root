$ErrorActionPreference = 'Stop'

function Multiply-Polynomial([long[]]$left, [long[]]$right) {
    $answer = New-Object long[] ($left.Length + $right.Length - 1)
    for ($i = 0; $i -lt $left.Length; $i++) {
        for ($j = 0; $j -lt $right.Length; $j++) {
            $answer[$i + $j] += $left[$i] * $right[$j]
        }
    }
    return ,$answer
}

function Choose([int]$n, [int]$j) {
    if ($j -lt 0 -or $j -gt $n) { return [long]0 }
    [long]$value = 1
    for ($i = 1; $i -le $j; $i++) {
        $value = [long](($value * ($n - $i + 1)) / $i)
    }
    return $value
}

$factor = Multiply-Polynomial ([long[]](1,1)) ([long[]](1,-4,4))
$factor[0] += 3
$expected = [long[]](4,-3,0,4)
for ($i=0; $i -lt 4; $i++) {
    if ($factor[$i] -ne $expected[$i]) { throw 'Characteristic identity failed' }
}

$recurrenceRows = @()
for ($m=0; $m -le 8; $m++) {
    for ($j=0; $j -le $m; $j++) {
        $chooseMJ = Choose $m $j
        $choosePrevious = Choose ($m-1) $j
        $chiLeft = 2*$chooseMJ + $m*$choosePrevious
        $chiRight = ($m-$j+2)*$chooseMJ
        $cLeft = $chooseMJ + $m*$choosePrevious
        $cRight = ($m-$j+1)*$chooseMJ
        if ($chiLeft -ne $chiRight -or $cLeft -ne $cRight) {
            throw 'Leibniz recurrence coefficient failed'
        }
        $recurrenceRows += [ordered]@{m=$m; j=$j; chi=$chiRight; c=$cRight}
    }
}

if (7*64-81 -ne 367) { throw 'Loop tube gap failed' }
$report = [ordered]@{
    scope='Small exact integer identity checks, not analytic continuation or uniqueness verification'
    characteristic_polynomial_in_t=$factor
    characteristic_identity_pass=$true
    leibniz_coefficient_rows=$recurrenceRows
    loop_gap_numerator_over_64=367
    source_continuation_proved_by_computation=$false
    uniqueness_proved=$false
    native_review_performed=$false
}
$json = $report | ConvertTo-Json -Depth 5
$outputPath = Join-Path $PSScriptRoot 'EXACT_IDENTITY_CHECK.json'
[System.IO.File]::WriteAllText($outputPath, $json + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))
$json
