# Executed numerical exploration

All numbers below are binary64 diagnostics. No row is a sup norm, interval certificate, exact PDE root, actual far-field equality or a proof of failure for a geometry class.

|Run|Actual rings / azimuthal points|Old-wall sampled max|Target sampled max|Mass quadrature|
|---|---:|---:|---:|---:|
|run_a, initial search final|28 /64|0.0197780|1.35291|2583.60|
|run_a, fixed-geometry refit|40 /128|0.000941057|1.35304|2583.05|
|run_a, fixed-geometry refit|56 /192|0.0000141291|1.35304|2583.05|
|repair_b, final|44 /128|0.000181933|1.35155|2587.39|
|peak_c, final|44 /128|0.000129692|1.23034|801.762|
|peak_c, independent refit|64 /256|0.00000394188|1.23034|801.762|

repair_b also has a separate64-ring/256-point complete-theta-derivative diagnostic: sampled q=1.62079327e-5 and G1=1.24221805e-4, stable over128/256/512 midpoint quadrature. These are NOT the certified whole norms in S/P. The code explicitly names any feedback-budget substitution nonrigorous.

New solver calibration against a separately evaluated41-mode sphere series gives maximum differences7.67e-9,4.60e-11,1.08e-13 for20/28/40rings. It checks normalization and linear algebra for the NEW implementation, not an unchanged old certificate or a theorem.

The radial test scans r_inner+[1,9] at17directions and refines detected local minima. Its returned minima are often order0.3--0.7 on the illuminated/side directions and often at the lower radial cutoff in shadow directions. These are finite local searches, not proved lower bounds or a constructed wall.

The final refined finite projected gradient is about0.02459, so no constrained stationarity is established. All three searches ended at their stated bounded iteration caps (45,35,35). Those caps are not root criteria. The peak-weighted objective tested a concrete failure of mean-square fitting to control the largest trace; it did not produce a near-root.

The source representation, every current inner response, induced outer trace, geometry parameters, raw iteration logs and independent values are retained. No numerical optimization was submitted as a proof to the verifier. ERRATA records that inherited top-level ns=28 is a call-argument metadata bug for repaired runs; their source constructors actually used44.

The later common_ball_test.py actually fits44 inner rings plus24 common-ball rings in ONE coupled system on both entire sampled old boundaries. Seven finite configurations are retained in COMMON_BALL.json. Upstream radii1/2/4/6 give target maxima1.1463/0.9808/0.7472/0.5197 with shell masses645.1/443.9/184.0/77.7; downstream radii2/4 give1.2620/1.3481. These are not exact physical solutions or endpoint evidence. S2/P2's one-component star-shaped bound is not exported to this geometry.
