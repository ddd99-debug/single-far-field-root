# R31 documentary correction before final handoff

The first unverified whole publication was GM 2905679c1c2c3d3e.
During the final dimensional read, its COST_DICTIONARY composed-map
row was found to use L^(1-j) for a whole physical Cj norm. That factor
is correct only for the jth derivative. The correct maximum norm
factor is max_(0≤i≤j) L^(1-i) B_i. The inverse norm uses the analogous
maximum with I_i. P §1 now states this conversion explicitly.

The scaled input norm, theorem hypotheses, low-order thresholds,
dimensionless recursions and endpoint conclusion are unchanged. This
is the same author candidate with corrected dimensional bookkeeping,
not a second conditional variant or a verifier repair. The first GM
record is preserved as PRE_CORRECTION_GM_RECORD.json; the corrected
WHOLE and GM_RECORD/GM_BINDING are authoritative for this R31 handoff.
No record is an accepted fact and no native gate was used.
