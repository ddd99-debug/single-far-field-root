# Finite degree-one feasibility with a fixed protected four-mode family

## Statement
Fix k>0, d in S² and the coefficient-one incident plane p(x)=exp(ik d.x). Use FF4: the actual scattered field is s(x)=exp(ik|x|)F(x/|x|)/(4pi|x|)+O(|x|^-2). Let Pi_1 retain EVERY spherical harmonic with degree0 or1, including both real and imaginary parts.

There is a finite integer n_* such that for every integer n>=n_*, the following construction is valid. Set a=n*pi, b=a+pi. Put lambda_0=0, lambda_1=pi/2, lambda_2=pi, lambda_3=3pi/2, j_0=0; for i=1,2,3 choose a nearest integer to the positive root of j(j+1)=2a lambda_i, with either fixed deterministic convention at ties. Set

 f_z(omega)=sum_{i=0}^3 (-1)^(j_i+1) z_i P_{j_i}(d.omega), z in R^4,
 D_z={r omega:0<=r<(a+f_z(omega))/k}, B_b={|x|<b/k}.

The notation at r=0 includes a neighborhood of the origin. For at least one real z_* with |z_*|_1<=4/a, the TWO actual whole-exterior sound-soft solutions with the SAME original p satisfy

 Pi_1(F_{D_z*}-F_{B_b})=0 EXACTLY.

For each such n FIXED ONCE, the family K_four(a)={(D_z,B_b):|z|_1<=4/a} is a nonempty C-infinity compact family of lawful material pairs, independent of the matching equation. Every material, whole boundary and own exterior is connected; both materials are ball-like and simply connected. The inner material is strictly inside B_b, with radial gap>=pi/(2k), uniformly positive reach, bounded support b/k, all-order smooth bounds, and Hausdorff difference>=pi/(2k). A fixed ball of radius pi/(8k) centered at (a+pi/2)d/k lies in B_b outside every closure(D_z) with positive margins, once n_* is enlarged as in the proof.

The proof includes a source-specific uniform real four-column inverse for the SCALED degree0/1 output, a complete quadratic cancellation, full higher Taylor fields, a bilateral comparison collar and a whole-wall error repaired by the CURRENT physical outgoing problem. It does not truncate the incident field or the PDE.

## Exact limitations
This is finite data matching ONLY. It asserts no small complete farfield norm, no second complete zero wall for U_{D_z*}, no equality of complete data, no feasibility of Pi_N for N>=2 in this same K_four(a), and no common protected family while a or the selected degrees change. The entire incident wave is the original p throughout; there are no auxiliary incidences. This chosen nested axial ball-like construction class is not a reduction of arbitrary CB or SC. CB and SC terminal questions remain unresolved.

No numerical scan or decimal geometry is needed: n_* is finite by explicitly bounded series, finite recursions and finite-matrix estimates in the proof. Its enormous admissible value is not presented as an efficient construction.

