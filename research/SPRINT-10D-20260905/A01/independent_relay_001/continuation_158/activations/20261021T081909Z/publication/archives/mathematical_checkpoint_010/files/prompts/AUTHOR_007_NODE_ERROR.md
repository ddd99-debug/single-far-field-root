# Same-author actual error refinement 007

The large derivative roundoff allowance is strongly driven by the chosen2^-42 chart-node input error. I derived a bound for the SAME P16/n40 actual node graph in data/c158.refs/coordinator/NODE_ERROR_SHARPENING_008.md: including theta construction, inherited sincos error, affine centre, scaling and addition, input error<2^-44+2^-51. This is not a proposal to rerun or alter surface nodes. If useful, check the two Fraction comparisons and actual graph, then freeze a new audit using this tighter input error and retain audit001 unchanged. It should lower the derivative allowance substantially without an unaudited cancellation assumption.

Only use it if the complete derivation and exact code identity match. Continue point and surface certificate integration; A158 scope unchanged.
