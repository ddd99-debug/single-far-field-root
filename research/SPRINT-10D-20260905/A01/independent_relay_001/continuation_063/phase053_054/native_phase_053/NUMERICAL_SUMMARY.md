# Executed phase053 numerical tests

All values are finite floating diagnostics, not exact PDE, trace or geometry certificates.

|Run|Iterations|Inner sample max|Common sample max|Target sample max|Mass quadrature|
|---|---:|---:|---:|---:|---:|
|joint_a|12|0.00019944925|1.1631484e-05|0.71362147|174.23254|
|tangent_b|8|0.0002474435|9.068843e-06|0.6608797|173.31583|
|tangent_c|10|0.00038743183|0.00018217457|0.70984487|170.51279|

Independent fixed-geometry refits at the final tangent_c parameters:

|Inner/common rings; azimuthal points|Inner sample max|Common sample max|Target sample max|Perpendicular radial-correction RMS|
|---|---:|---:|---:|---:|
|48/32; 128|0.000102571965|4.32404758e-05|0.709844891|0.332362956|
|64/44; 256|8.39077552e-06|4.15395267e-07|0.709844894|0.332362956|

The final release test contains 8 evaluation rows at 7 distinct parameter vectors; the two lambda1 caps coincide because the full step is already below both caps. The best sampled target maximum is 0.706922569. These tests show further finite descent directions, not a controlled near-root or stationarity. No failure of the entire family is claimed.

The final refined pointwise real radial correction has maximum magnitude about27.35 and a minimum proposed inner gap about-23.72; it is not an admissible wall. Its perpendicular complex component remains about0.332 in the stated angular sample RMS. Target-only shifted-azimuth comparisons are at floating roundoff for the tested shifts. Neither is a whole-boundary norm or an angular-tail certificate.

The old enclosing-sphere sufficient bound in the independent report is negative; the actual axial-repair search uses its separately recorded positive axial bound. This is not contact. Coarse mass/volume constraints and refined quadratures are deliberately distinguished. The numerical source representation, whole physical scattering solution and all-mode real-wall inverse remain different objects.
