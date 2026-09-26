# C086 independent physics review: R1 actual sphere phase certificate

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE nonauthor review. Required model/reasoning gpt-6-astra/ultra; effective backend identity UNVERIFIED. I authored neither this sphere result nor its certificate. I read the complete frozen statement, complete proof and complete executable source, reconstructed their arguments independently, and executed a byte-identical source copy inside my owned directory. No author verdict or another review was a premise. No verifier was called.

## Binding and exact audited scope

- tasks/R1/STATEMENT.md: SHA-256 `d012ecbe6199de876371ee1916fff06f1ba4ad4417ef697d9c364d1deab1d794`.
- tasks/R1/PROOF.md: `29d2ba8884969203dfd3f6855fdc515ad2e0b87e013c8690d9ec12a559e38404`.
- tasks/R1/exact_phase_certificate.py, identical to owned R1_exact_phase_certificate.py: `a6b43132a059810dfd3d4b56a7789f8447ca872c8411c240cd68ff80b2f403ad`.
- Independently produced owned exact_phase_certificate.json: `012954438b0ce97c16417bb587e4bb2f32ace70bc37fe8432ea406558250eac8`. This matches the author's actual recorded JSON byte for byte.

The selected scope is the FOUR numbered assertions for the actual single sound-soft ball B_(3/k)(0), at the original fixed k,d and unit plane amplitude, plus the stated limitations and the explicit phase-change audit. The optional BACKGROUND_EXTENSION paragraph appearing in the frozen statement was expressly excluded from this assignment. I did not read or certify that separate extension. A submission claiming this entire statement verbatim, including that optional assertion, must separately carry and review its complete proof or remove that paragraph from its selected scope.

## Physical field, normalization and actual density

The sphere's symmetry reduces the actual plane problem to Legendre channels without replacing its incidence. Projection of exp(it mu) onto P_l yields i^l(2l+1)j_l(t). Each outgoing scattered coefficient is fixed by the WHOLE sphere Dirichlet condition as -j_l(3)/h_l(3). The use of h_l=j_l+i y_l is outgoing with the stated exp(ikr)/r normalization.

I checked the Wronskian sign independently: j_l h_l'-j_l' h_l=i/t², so differentiating the actual total radial coefficient gives j_l'-j_l h_l'/h_l=-i/(t²h_l). The physical material-to-fluid normal derivative is k times the t derivative. Thus the author's q/k and z=q/(kp) have exactly the sign, scale and unit incident amplitude in equations (3)-(4). For l=0 this gives the elementary positive factor exp(-ia)/a, a useful independent sign check. No trial layer density or original interior nonresonance assumption enters.

Taking coefficients of the existing smooth actual trace before reconstructing its series is legitimate. The full factorial estimate below guarantees a uniformly convergent reconstruction and avoids assuming termwise differentiation of a merely formal scattered series. The physical ball is nonempty, bounded and analytic with connected exterior, for every original k>0. Its radius 3/k is an actual chosen obstacle, not an unproved scaling of measured data.

## Full analytic tail, independently reconstructed

For v=t h_l and Q=1-l(l+1)/t², differentiation gives M'''+4QM'+2Q'M=0 for M=|v|². The explicit finite outgoing Hankel polynomial makes M an even polynomial in t^-1 with constant coefficient one; products of odd total degree cancel under conjugation. Equating t^(-2m-3) gives

    c_(m+1)=(2m+1)[l(l+1)-m(m+1)]c_m/[2(m+1)].

This verifies the author's all-l recurrence and its positive terminating coefficients. Its last coefficient is ((2l-1)!!)^2, so 1/|h_l(a)|<=a^(l+1)/(2l-1)!! for EVERY degree. The finite checks in the script are supplementary; they are not the proof of that all-degree statement.

The Legendre integral formula yields |P_l(mu)|<=1 on the full real interval. Combining these two facts gives t_l=(2l+1)3^(l-1)/(2l-1)!! as a uniform term bound. The ratio 3(2l+3)/(2l+1)^2 is strictly decreasing for l>=0 and below 1/2 at l=25. Hence the entire tail after degree24 is bounded by 2*51*3^24/49!!. The exact value in the output is

    3188646/6468079124487757542390625 < 10^-17.

This controls all omitted angular degrees uniformly, not just three sampled latitudes. It remains valid after multiplying by the unit-modulus plane demodulation. No asymptotic expansion was promoted to an exact modulus identity.

## Executed exact arithmetic and its limits

I ran the permitted installed Python with `-X utf8` on the owned byte-identical copy. Exit code was 0, with every exact assertion passing. R1_CERTIFICATE_EXECUTION.log retains the actual output, and the source plus resulting exact rational JSON are retained. No installation, substitute runtime or author-file mutation occurred.

Every arithmetic value entering an assertion is a Python Fraction or integer. The Gaussian division checks a strictly positive denominator. The Hankel recurrence calculates r_l=exp(-ia)h_l(a), so the final multiplier is correctly exp[-ia(1+mu)], rather than just the incident demodulation exp(-ia mu). The order80 real-variable exponential Taylor remainder is bounded in complex modulus by |t|^81/81!; multiplying by |Re S|+|Im S| and adding the analytic tail bounds each coordinate. The strict rational box assertions therefore enclose the actual infinite-series values, not only the rational finite head.

The three cyclic determinant intervals printed by the executable coincide with the fractions in the proof. All lower endpoints are strictly greater than 1/20. The script also checks each vertex norm is less than3. None of these conclusions rests on displayed decimal rounding or the earlier floating diagnostic.

## Convex geometry, positive weight and the exterior sign

The three positive cyclic determinants give positive barycentric coefficients for zero and a positive signed triangle area, hence strict interior containment. Every edge length is less than6. Consequently each supporting line is at distance greater than1/120 from zero. Since zero is inside all three oriented half-planes, the whole closed disk of radius1/120 is strictly inside the triangle. This proves the EVERY-alpha sign assertion, including a phase selected separately for the obstacle; finding one negative real part alone would not have sufficed.

The positive smooth weight argument is valid on the entire wall. Normalized nonnegative bumps in three disjoint small caps give averaged values retaining strict determinant signs. Their positive cancelling combination can be perturbed in two real coefficients to absorb an epsilon times the integral over the complete wall. The relevant two averaged vectors are independent. For sufficiently small positive epsilon every bump coefficient stays positive and the resulting weight is at least epsilon everywhere. Its exact complex integral is zero. No point mass is substituted for the smooth multiplier.

For F=p^-1 U, differentiation gives Delta F+2ik d·grad F=0. The certified mu=1 box has Re(q/p)<0. Since F vanishes on the sphere, its exterior normal derivative there is q/p, with no extra term from differentiating p^-1 because U=0. Smooth one-sided Taylor expansion yields negative Re F at actual exterior points, although Re F tends uniformly to1 at infinity. Thus assertion4 is a genuine physical failure of the proposed scalar maximum-principle premise.

I also checked the variable-phase equation: writing F=exp(i theta)V produces drift 2i(kd+grad theta) and potential i Delta theta-2k d·grad theta-|grad theta|². These terms are all present with correct signs. Their presence identifies the missing control in that proposed repair; the author correctly does not claim that every possible variable-phase method has been disproved.

## Provenance, gaps and original terminal effect

These radial functions, separation of variables and modulus identities are classical. I checked the primary DLMF plane expansion 10.60.7, Wronskian 10.50.1 and modulus coefficients 10.49.17-18 in their displayed definitions and surrounding derivation notes. Raw retrievals are preserved. Their normalizations agree with the independently reconstructed formulas above. The phase certificate is exact arithmetic attached to those explicit analytic bounds; it is not a new scattering existence theorem or a numerical approximation promoted by consensus.

No error or unsupported implication was found in the FOUR selected assertions and their supplied full proof. No mathematical repair is requested for that exact scope. The optional extension remains outside this review, not presumed true or false.

The first FALSE line of the attacked mechanism is the claimed universal half-plane coherence of q/p for a physical unit plane. The sphere is an exact admissible countertest to that premise, including its obstacle-dependent constant-phase version. The first OPEN original arrow is a JOINT constraint from equality of the two complete physical data sets that avoids such an individual-density sign assumption. The reviewed result does not itself impose a new restriction on a hypothetical equal-data pair, establish uniqueness or construct a distinct equal-data pair. It does not delete a retained C from a hypothetical configuration.

Recommendation: the four-assertion packet with its exact certificate and analytic tail can proceed to the separately authorized independent-verifier gate. This is a nonauthor audit recommendation, not an actual service return.

Terminal verdict: CHECKPOINT
