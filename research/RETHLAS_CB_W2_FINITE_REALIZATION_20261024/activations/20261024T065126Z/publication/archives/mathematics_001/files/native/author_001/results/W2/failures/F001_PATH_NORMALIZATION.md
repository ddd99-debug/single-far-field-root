# Preserved failed intermediate estimate

This is an author-side rejected attempted estimate, not a claim that the input target made this assertion.

At fixed N with W_N nonzero, an attempted bound

    ||O(rho(u))+u^2 tau K|| <= C u^2 tau/N,  0<=u<=1,

cannot follow from the Taylor expansion. Its derivative at u=0 is t W_N, whereas the right side has zero first derivative. Dividing the leading error by u^2 tau gives N||W_N||/(u t), which diverges as u tends to zero. N37's nonvanishing argument supplies W_N nonzero for all sufficiently large N. This is a precise failure, independently of how small that nonzero leakage is.

The source failure is preserved before the repaired proof is written. The valid replacement will bound absolute change using ||E(u)||<=tau C_err/N, with no division by u or u^2 and no monotonicity claim. The state, controls, frequency exponents and endpoint target are unchanged.
