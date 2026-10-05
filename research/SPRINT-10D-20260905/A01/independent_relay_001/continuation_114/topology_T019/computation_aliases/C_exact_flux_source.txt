$ErrorActionPreference = 'Stop'
$boundNumerator = [long]71 * 71 * 181
$reserveNumerator = [long]24 * 24 * 1600
if ($boundNumerator -ne 912421) { throw 'Unexpected exact numerator' }
if ($reserveNumerator -ne 921600) { throw 'Unexpected reserve numerator' }
if ($boundNumerator -ge $reserveNumerator) { throw 'Strict inequality failed' }
[pscustomobject]@{
    scope = 'Tiny exact rational comparison only; no scattering solve, scan, or certificate replay'
    denominator = 1000000
    seed_ratio_squared_strict_upper_numerator = $boundNumerator
    target_ratio_squared_numerator = $reserveNumerator
    strict_squared_gap_numerator = $reserveNumerator - $boundNumerator
    target_ratio = '24/25'
    reserve_fraction = '1/25'
    actual_anchor_transfer = 'UNKNOWN'
} | ConvertTo-Json
