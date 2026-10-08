$ErrorActionPreference = 'Stop'
# Tiny integer/rational geometry checks only. No physical scattering solve.
$taskOut = $PSScriptRoot
$factorial = [System.Numerics.BigInteger]::One
$power = [System.Numerics.BigInteger]::One
$sum = [System.Numerics.BigInteger]::Zero
$terms = @()
for ($m = 0; $m -le 6; $m++) {
  if ($m -gt 0) { $factorial *= $m; $power *= 16 }
  $term = ($m + 1) * $factorial * $power
  $sum += $term
  $terms += [ordered]@{m=$m; term=$term.ToString()}
}
$seventh = [System.Numerics.BigInteger]5040 * [System.Numerics.BigInteger]::Pow(16,7)
$speedBound = 3*$sum + 42*$seventh
$accelerationBound = 53*$sum + 742*$seventh
function Assert-IntegerInequality($left,$right,$name) {
  if ($left -ge $right) { throw "Failed exact inequality: $name" }
  return [ordered]@{name=$name;left=$left.ToString();right=$right.ToString();relation='strictly_less'}
}
$checks = @(
  (Assert-IntegerInequality 21 32 'chart perturbation 21/128 < 1/4'),
  (Assert-IntegerInequality 149 162 'solved coordinate square 149/128 < (9/8)^2'),
  (Assert-IntegerInequality 2025 2736 'complex speed modulus square 2025/304 < 9'),
  (Assert-IntegerInequality 6561 8192 'coordinate fourth product (9/8)^4 < 2'),
  (Assert-IntegerInequality 105 106 'complex acceleration modulus < 105/2 < 53'),
  (Assert-IntegerInequality 121 128 '11/2 < 4 sqrt(2), squared after multiplication by 4')
)
$result = [ordered]@{
  arithmetic='System.Numerics.BigInteger only for computed constants; inequalities cross-multiplied integers';
  speed_norm_upper_bound=$speedBound.ToString();
  acceleration_norm_upper_bound=$accelerationBound.ToString();
  derivative_sum=$sum.ToString();
  seventh_derivative_factor=$seventh.ToString();
  derivative_sum_terms=$terms;
  rational_inequalities=$checks;
  graph_acceleration_range=@('-10/9','0');
  rigid_tau_interval=@('-1','1');
  local_base_normal_graph_tau_interval=@('-1/8','1/8');
  physical_field_computation='NONE';
  Theta_sign='UNDETERMINED';
  numerical_K4_bound='NOT_SUPPLIED: actual field coefficient and tail enclosures absent'
}
$json = $result | ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText((Join-Path $taskOut 'exact_geometry_check.return.json'),$json,[System.Text.UTF8Encoding]::new($false))
$json
