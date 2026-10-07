# Preserved diagnostic tail correction

The original CALIBRATION.json is preserved. Its floating sphere-response and shape-derivative calibration computations are unchanged, but the last scalar advertised as an analytic FF1 tail majorant used a slightly too small sequence ratio.

For T_n=(2n+1)r^(2n+1)/[(2n+1)!!(2n-1)!!] exp(r²/[2(2n+3)]), direct division yields T_(n+1)/T_n<=r²/(2n+1)². The former denominator(2n+1)(2n+3) omitted the ratio of the prefactors. This is repaired in current_response.py and CALIBRATION_REPAIRED.json. The original scalar is not used as a proved bound.

None of the endpoint whole-wall or angular norm certificates depends on this calibration number: their outgoing trial physical error is proved by the continuous wall defect and the exact multiplier. Those sources and exact interval results are unchanged. Calibration remains a floating diagnostic; the subsequent response certificates use exact integer interval arithmetic.
