$ErrorActionPreference='Stop'
$checks=[ordered]@{
 leakage_exponent=(-7-9+15 -eq -1)
 nonlinear_exponent=(-21+5+15 -eq -1)
 quartic_exponent=(-28+8+15 -eq -5)
 cubic_C1_exponent=(-18+15 -eq -3)
 graph_C6_carrier=(-7+6 -eq -1)
 graph_C6_compensator=(-14+9 -eq -5)
 graph_C6_ordinary=(-15 -lt -1)
 K_upper_numerator=(128+64+3 -eq 195)
 K_lower_numerator=(128-64-3 -eq 61)
 endpoint_upper=(64-3-1 -eq 60)
 endpoint_lower=(195+1 -eq 196)
 endpoint_positive=(128-49 -eq 79)
 path_budget=(49 -lt 64)
 reach_fraction=(225*32 -eq 25*288)
 r_zero_error=(128 -eq 2*64)
}
foreach($key in $checks.Keys){if(!$checks[$key]){throw "FAILED: $key"}}
[ordered]@{scope='Exact integer exponent/rational checks only; not mathematical proof verification';checks=$checks;passed=$checks.Count;model_roles_launched=0} | ConvertTo-Json -Depth 4
