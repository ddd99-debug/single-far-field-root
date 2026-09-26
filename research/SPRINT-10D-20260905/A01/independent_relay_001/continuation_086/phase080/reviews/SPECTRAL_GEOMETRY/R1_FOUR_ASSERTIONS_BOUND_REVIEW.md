# Exact-bound independent review of R1's four selected assertions

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. Role SPECTRAL_GEOMETRY_NONAUTHOR, history-aware separate reviewer. Requested model gpt-6-astra/ultra; effective backend identity UNVERIFIED. Original target UNRESOLVED.

## Exact frozen inputs and selected scope

Full STATEMENT.md read at SHA256
d012ecbe6199de876371ee1916fff06f1ba4ad4417ef697d9c364d1deab1d794.
Full PROOF.md read at SHA256
29d2ba8884969203dfd3f6855fdc515ad2e0b87e013c8690d9ec12a559e38404.
Both are under phase_080/tasks/R1.

Selected scope is exactly assertions 1–4 for the actual ball of radius 3/k and the original coefficient-one traveling plane: strict three-point disk containment, every constant-phase sign failure, a strictly positive smooth whole-boundary cancellation weight, and a negative demodulated real field at some exterior points. The optional BACKGROUND_EXTENSION.md is NOT covered by this review, despite its mention in the supplied statement. Its assertion must stay outside the selected candidate until independently checked.

No unsupported implication was found within these four assertions. The proof is an exact computation plus an analytic all-mode tail bound, not a floating numerical observation.

## Independent physical normalization and analytic-tail audit

The sphere is an admissible nonempty bounded smooth obstacle with connected exterior for every original k>0. Scaling the chosen radius to 3/k does not change k or d. Its only incident field is the original exp(ik x dot d), with coefficient one. The complete expansion coefficients i^l(2l+1)j_l(t)P_l(mu) use that normalization.

For the radial solution j_l(t)-j_l(a)h_l(t)/h_l(a), differentiation at a gives
j_l'(a)-j_l(a)h_l'(a)/h_l(a)=-i/[a^2 h_l(a)].
Thus the physical material-to-fluid derivative is exactly the proof's q, and demodulation produces exp(-ia(1+mu)) in the finite Gaussian-rational head after h_l(a)=exp(ia)r_l. I independently checked the Wronskian sign and the factor k. The field is obtained from the direct problem, not a chosen boundary density. One can take the actual smooth field's Legendre coefficients before reconstructing, so no unproved differentiation of a truncated series is used.

The finite h_l expression has phase i^(m-l-1); its initial l=0,1 terms and three-term recurrence agree. For v=t h_l and Q=1-l(l+1)/t^2, direct differentiation gives
M'''+4QM'+2Q'M=0, M=|v|^2.
At degree t^(-2m-3), the coefficient equation is
-8(m+1)c_(m+1)+4(2m+1)[l(l+1)-m(m+1)]c_m=0,
which gives the stated positive coefficient formula, including termination at m=l. The odd reciprocal powers cancel by conjugation of the finite h_l formula. Its top coefficient is ((2l-1)!!)^2. This proves the all-l reciprocal bound; it is not extrapolated from the first 25 modes.

Using |P_l|<=1, the density summand is bounded by
t_l=(2l+1)3^(l-1)/(2l-1)!!.
Its ratio 3(2l+3)/(2l+1)^2 is decreasing for nonnegative l, and is below one-half at l=25. The omitted sum after l=24 is therefore bounded by twice the l=25 term. This is the entire uniform infinite tail, with no missing angular degeneracy: axial symmetry means the actual plane and field have one Legendre coefficient at each l, with the factor 2l+1 already present.

Taylor's integral remainder for exp(-it) on the real line has modulus at most |t|^81/81!. Multiplying by |Re S|+|Im S| bounds each coordinate error and adding the uniform field tail is valid. No exponential growth factor is needed because the derivatives along the real line have modulus one.

## Actual independent execution and exact bindings

Read the complete exact_phase_certificate.py and its saved JSON. Copied the source without alteration into this reviewer's owned directory as R1_exact_phase_certificate.py, so re-execution would not mutate author files.

Author source and reviewer copy both have SHA256:
a6b43132a059810dfd3d4b56a7789f8447ca872c8411c240cd68ff80b2f403ad.

Executed the copy with the permitted installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe.
Actual stdout is R1_certificate_actual_stdout.txt. It reports ALL EXACT ASSERTIONS PASSED. Both author and independently regenerated exact_phase_certificate.json have SHA256:
012954438b0ce97c16417bb587e4bb2f32ace70bc37fe8432ea406558250eac8.

The code uses exact Fraction arithmetic for every asserted bound. I checked the Gaussian division, powers of i including negative indices, Hankel recurrence, Legendre recurrence, exponential truncation, coordinate error, interval products/determinants, and strict norm bound. The code additionally checks the positive modulus identity at all retained modes; the proof, not that finite check, establishes it for all omitted modes.

## Convex geometry and strict smooth weight

All three cyclic oriented determinants are greater than 1/20. Their positive barycentric identity places zero in the strict interior of a nondegenerate triangle. Each vertex has norm less than 3, so each edge length is less than 6. The distance from zero to each entire edge line is therefore strictly greater than 1/120. Because zero is in all three interior half-planes, this proves strict inclusion of the CLOSED radius-1/120 disk in the triangle, not merely in its affine span.

Every unit real functional therefore has values strictly above 1/120 and below -1/120 among the vertices. Multiplying by the unchanged positive k proves assertion 2 for every phase, including a phase selected after seeing the obstacle.

The smooth-weight construction is valid at both poles as well as the intermediate latitude. Smooth small caps with nonnegative unit-integral bumps yield averaged values close to the three exact values. Positivity of cyclic determinants is open, so zero stays strictly inside their triangle. Positive coefficients lambda_i give cancellation. Since w_1,w_2 are independent over R, the two-real-dimensional correction equation cancels the contribution of the positive constant epsilon on the COMPLETE sphere. Its coefficients are O(epsilon), leaving all adjusted bump coefficients positive when epsilon is small. The resulting b is smooth and bounded below by epsilon everywhere; it is not a sum of delta masses and does not omit any boundary portion. Multiplication by k converts the normalized identity to exactly integral b q/p=0.

## Demodulated sign and scope

For F=p^-1 U, direct differentiation gives Delta F+2ik d dot grad F=0. The two real equations remain coupled. On the physical wall, partial_nu F=q/p because U=0. The certified negative real part at mu=1 therefore gives negative Re F at sufficiently close exterior points by the actual one-sided smooth Taylor expansion. At infinity |p|=1 and s=O(1/r), so F=1+O(1/r) uniformly. These facts establish assertion 4 without a maximum-principle premise.

The variable-phase identity in the proof has the correct signs:
Delta V+2i(kd+grad theta) dot grad V+
[i Delta theta-2k d dot grad theta-|grad theta|^2]V=0
for V=exp(-i theta)F. It diagnoses the missing scalar comparison structure; it does not prove that all conceivable phase-dependent methods fail.

This is one actual original-plane obstacle and a counterexample to an INDIVIDUAL phase-half-plane or positive-multiplier premise. It is neither a same-data pair nor a new restriction deduced from equal data. C=empty is lawful for that universal individual-obstacle countertest and cannot be used to delete C from a hypothetical pair. No hidden-fluid identification or extension through material is made.

First open original arrow: derive a genuinely joint restriction on the two actual densities from equal full forced Cauchy data without assuming an individual coherent phase or positive-multiplier noncancellation.

## Reproduction

Recompute the exact input/source hashes, run the reviewer copy of the certificate, compare the regenerated JSON hash, and check the analytic all-mode bounds and convex/smooth-weight arguments above. No verifier service or model test was called by this reviewer. No global novelty claim is made. Terminal verdict: CHECKPOINT.

