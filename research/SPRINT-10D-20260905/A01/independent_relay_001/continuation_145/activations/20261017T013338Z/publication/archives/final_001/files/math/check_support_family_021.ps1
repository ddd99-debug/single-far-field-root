$ErrorActionPreference = 'Stop'
$outDir = Join-Path (Get-Location).Path 'results/c145'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$scale = [System.Numerics.BigInteger]100000000
$dnum = [System.Numerics.BigInteger]9200398
function Get-FNumerator([System.Numerics.BigInteger]$n,[System.Numerics.BigInteger]$d) {
 return ([System.Numerics.BigInteger]150000000*$n*$n*$n*$n +
 [System.Numerics.BigInteger]200000000*$n*$n*$n*$d +
 [System.Numerics.BigInteger]5940000*$n*$n*$d*$d +
 [System.Numerics.BigInteger]150000000*$n*$d*$d*$d -
 [System.Numerics.BigInteger]9200398*$d*$d*$d*$d)
}
$checks = [ordered]@{
 d_exact = ($dnum*50000000 -eq [System.Numerics.BigInteger]4600199*$scale)
 c2_exact = ([System.Numerics.BigInteger]5940000*5000 -eq [System.Numerics.BigInteger]297*$scale)
 d_bounds = (($dnum*100 -gt 9*$scale) -and ($dnum*10 -lt $scale))
 small_root_sign = ((Get-FNumerator 1 16) -gt 0)
 negative_root_left_sign = ((Get-FNumerator -2 1) -gt 0)
 negative_root_right_sign = ((Get-FNumerator -3 2) -lt 0)
 F_minus_one_negative = ((Get-FNumerator -1 1) -lt 0)
 remainder_numerator = ((3*16+400+25) -eq 473)
 remainder_bound = (473*100 -lt 51200)
 root_homotopy_margin = (11*16 -lt 3*100)
 positive_root_real_margin = (43*100 -gt 3025)
 A_norm_lower_bound = ((2500+2*2401)*25 -gt 16*10000)
 noncharacteristic_margin = ([System.Numerics.BigInteger]783*783*32*32 -gt [System.Numerics.BigInteger]27*27*640*640)
 other_roots_positive_real = ((-64-3+72) -eq 5)
 cube_strict_K_margin = ((3*5-16) -eq -1)
}
foreach ($key in $checks.Keys) { if (-not $checks[$key]) { throw ('Exact arithmetic check failed: '+$key) } }
$log = [ordered]@{
 utc = [DateTime]::UtcNow.ToString('o')
 arithmetic = 'BigInteger numerator cross-products only; no floating-point roots'
 checks = $checks
 polynomial_scale = $scale.ToString()
 evaluated_numerators = @{
  F_1_16 = (Get-FNumerator 1 16).ToString()
  F_minus_2 = (Get-FNumerator -2 1).ToString()
  F_minus_3_2 = (Get-FNumerator -3 2).ToString()
 }
 denominator_rule = 'polynomial_scale times denominator(x)^4'
 scope = 'displayed rational arithmetic only; analytic proof remains author research'
 T_QN_proved = $false
}
$json = $log | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText((Join-Path $outDir 'SUPPORT_FAMILY_021_EXACT_LOG.json'),$json,$utf8)
Write-Output $json
