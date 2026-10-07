# Independent analysis review: retained seven endpoints

Reviewer: C089 ANALYSIS, nonauthor. RH_MODE=RETHLAS_ONLY. This extends the original five-endpoint review only to the exact newly inspected packet. It is not a verifier-service verdict or original-problem resolution.

## Frozen statement and evidence

`A2/RETAINED_STATEMENT.md`: e533c044320761494606037b110edcab0f86f18a0cef4040d362016d3e80a2f1.

`A2/RETAINED_PROOF.md`: 95f71c1fe5eb68df14fb085847ac4658918226489c261a234a059d9f4f6cf934.

Minimal fixture: 14448d6dd383893105ab00a394ef8e3861d220a983d090efcf4e98bd2d57911e.

The complete old proof is embedded verbatim. I read the new proof and independently checked its embedded programs, exact coefficients, output bindings and all seven geometries. `RETAINED_BINDING_REVIEW.json` records the exact comparisons, 1272 decimal-token checks, and all six material costs. The 54 extra decimal tokens over the author's 1218 carrying entries are duplicate beta entries, not additional mathematical inputs.

## Continuous and numerical reconstruction

For the new degree-96 fields the whole wall uses P512 outward interval jets on 512 cells, including both poles and complete analytic remainders. No sampled solver inverse enters the proof. With s=sqrt(r²+(1-mu²)r_mu²), the exact surface density r*s<128 gives q²<=256*pi*sum(2*delta*v_b²). The tangential metric density r/s*(1-mu²)<=1-mu² gives G²<=2*pi*sum[2*delta*(1-mu0²-delta²/3)*d_b²]. These estimates retain the full physical surface integral.

The complete outgoing Green/DtN estimate yields far-field error <(8448/7)(G+q), since 8*sqrt(4*pi*A)<384*pi<8448/7. The complete point estimate <328(G+q) follows independently from sqrt(A)<41. P512 changes arithmetic precision; it does not change the PDE or replace a missing tail estimate. The preserved P256 degree-96 majorant is valid but too loose because the reciprocal Hankel bound is below its dyadic quantum.

Independent exact all-angle integration on all three retained new fixture cases matches the author's mathematical records. `RETAINED_AGGREGATION_REVIEW.json` independently reconstructs every physical error and all six strict decreases using rational endpoints, including mixed P256/P512 output scales. The last three physical intervals, in units 1/k, are enclosed by

- (181.5350482876707, 181.5424011892993);
- (180.1716756749889, 180.26301620623502);
- (178.605750689216, 178.71421013154153).

These displayed decimal approximations are summaries; the JSON rational endpoints carry the strict claims. The exact total material cost is 8454811863307847/2000000000000000/k. Both final axial exit differences exceed pi/k.

I additionally executed the complete final-endpoint whole-wall certificate on both walls. Every mathematical record is identical to the author output; only the local case number and fixture filename differ. `RETAINED_RERUN_REVIEW.json` records the comparison. Earlier original endpoint wall replays remain recorded in the first A2 review.

## First unsupported implication and scope

No unsupported implication was found in this frozen seven-endpoint claim. It proves six successive endpoint decreases, not monotonicity along each segment, a uniform continuation theorem, a root, or failure of every spectral exclusion at the two new endpoints. The exact physical fields on old and new walls are separately solved; no old physical field is evaluated through its solid. Geometry/reach and complete-domain assumptions are independently covered by the PHYSICS reviewer.

The first unproved original-target arrow remains a useful controlled continuation to a distinct exact equal-data pair, or a complete all-class uniqueness proof. Finite endpoint improvement does not supply either.

## Reproduction

Run `check_retained_binding.py`, then the copied `independent_retained/RETAINED_reproduce_norms.py`, `check_retained_aggregation.py`, the copied whole-wall program with argument 2, and `check_retained_rerun.py`. Exact source, stdout, stderr and JSON are retained under this review directory. Use the installed authorized interpreter and Windows extended-length script paths.
