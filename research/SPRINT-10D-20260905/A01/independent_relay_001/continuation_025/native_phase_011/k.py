from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
text=r"""# Further actual-domain tradeoff test (post-req2 author derivation)

This test is outside both submitted requests. It uses the complete positive weighted-moment estimate in Z.md, currently under fresh verification, as a proposed premise. It does not assert a maximal holomorphic domain or an actual outgoing singularity.

Try trading a larger radial modulus for additional azimuthal width. Suppose a modulus L>1 lies strictly in the proved moment annulus. For any Lambda with |Lambda|>=L choose lambda_0 with |lambda_0|=L and the same argument as Lambda. Since |m|<=l,
 (sum_m |Lambda^m Z_lm|^2)^(1/2) <= (|Lambda|/L)^l (sum_m |lambda_0^m Z_lm|^2)^(1/2).
Thus the ACTUAL outgoing series still converges normally at r R_Lambda theta whenever |r|>a_* |Lambda|/L. This uses full moments, not replacement source data. A similar reciprocal estimate covers the other end of the annulus. No new arbitrary-load inverse is used in this elementary extrapolation.

For tau=|t|(L+L^-1)<epsilon the largest permitted L is asymptotic to epsilon/|t|. An actual affine crossing with Lambda=w_cross(t)/t and radius tending to r_cross therefore could be reached by this sufficient cone bound only if
 epsilon >= a_* |w_cross(0)|/|r_cross(0)|,
with strict inequality for a strict limiting margin. The exact directed computation cone.py/JSON gives the SQUARES of these two thresholds in
 (0.0000096249846515470,0.0000096249846515500),
 (0.0000662977704936600,0.0000662977704936630).
In particular both required thresholds exceed 0.001. The complete characteristic theorem limits any WHOLE-annulus finite-complement Sobolev inverse threshold to at most 0.000448064642896 asymptotically. Hence even this natural radial/azimuthal tradeoff cannot carry the inverse-based source certificate to either known affine crossing. This tests a changed field domain and not merely a straight angular path.

Nothing here proves that the actual moments cease to extend at the displayed sufficient bounds, or that a more general several-complex-variable envelope cannot be larger. The remaining unknown is the ACTUAL special source beyond the inverse domain. Globally entire incidence at nonzero parameter and the exact coefficient-one plane endpoint remain open. The exponential-gap construction is not refuted by this test, which uses the affine crossing radii only.
"""
(p/'CONE.md').write_bytes(text.encode())
print('saved actual radial/azimuthal tradeoff test')
