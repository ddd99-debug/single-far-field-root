# Main05 — audit of the two further denominator cancellations

Main read author/RATIONAL_CANCELLATIONS.md in full at13:09UTC. Exposed AUTHOR_UNVERIFIED audit. This sharpens the SAME second-row object; it does not open n+8 or claim any negative physical origin.

## 1. Both fifth-section wall derivatives

Let d=n+5, m=n+q and let p=G5_q/[(d-m)(d+m)]. Since sin(5pi/2)=1, the complete first-ray sine derivative has multiplier m-d sin(qpi/2) on each particular sine coefficient, and the second-ray transverse derivative has d-m sin(qpi/2) on each particular cosine coefficient. For q=-3,-1,1,3 the sine signs are +1,-1,+1,-1. Direct division gives

| q | first-ray sine factor | second-ray cosine factor |
|---|---|---|
| -3 | -1/[2(n+1)] | +1/[2(n+1)] |
| -1 | +1/6 | +1/6 |
| 1 | -1/[2(n+3)] | +1/[2(n+3)] |
| 3 | +1/2 | +1/2 |

The remaining terms are -(n+5)U2_5 and +(n+5)U1_5. The second sign comes from the direction -partial_X, so it is not copied from wall1. In particular the entire n+4 inverse factor in the highest q3 particular cancels before either wall contribution enters E_n. The complete combination is a*D1+e*D2, including both U_i5 loads. Therefore the pointwise denominator can indeed be reduced to

    d_star=(n+1)(n+2)(n+3)(n+5).

The crude growth bound then gives degree<=9 for d_star[J7+B2_n]. No computed low-order sample is used here.

## 2. What the n=-2 residue argument must mean

Negative n has NO physical-origin interpretation. The finite coefficient arrays, their binomial formulas, and h_n=exp[-(n+1)psi]*sqrt(|tau0|/|tau|) have a parameter continuation. One takes the Laurent residue of those explicit formulas, retaining signed harmonics, then combines the resulting physical polynomials at the integer parameter n=-2. This is not an inference that a boundary identity holding at discrete even n extends to every real n with unchanged ray signs. The residue ray equations themselves use the actual even integer -2 and its correct signs.

Main checked the listed cancellations:

* V2's possible pole is only Z_n times H_(n+2), whose residue polynomial at n=-2 is H0=0. Its other sector has only n+1 denominator.
* V3's q1 particular has frequency -1 and degree1; its residue is canceled by the q3 harmonic coefficients because cos(-theta)=cos(theta) and sin(-theta)=-sin(theta). The Z response contains the factor n+2 and is regular.
* V4's q-2 sector is regular. The q0 residue has degree2 and frequency-2; the q2 sine residue is H0 and zero. A q2 cosine pole cannot survive: its source from Q0(Z_n H_(n+2)) contains the factor n+2 in the cosine part, canceling the simple Z pole. The q4 harmonic completes the axes conditions. Thus the whole V4 residue is a degree2 harmonic polynomial vanishing on both axes, necessarily chi(s)H2. Periodicity of chi follows from all coefficient functions/primitives on D0.
* The unique V5 residue is the degree3 forced response -2chi[a C3+e H3]. Hence the final degree4 raw residue is exactly L2 chi.

No higher negative-degree regular section is asserted polynomial; it is its zero residue that matters. All poles are simple by the previously paid denominator table, so regular parameter corrections to ray signs cannot add a pole.

The denominator of the RAW normalized period at n=-2 is c_(2,1)h2, which is nonzero. The scalar relating Theta to the integrated E_n/n specializes to n(n+5)/(n+4)=-3, also nonzero. Therefore the period residue is an exact periodic derivative and vanishes. This supports

    d_odd(n)= (n+1)(n+3)(n+5),
    deg{d_odd(n)[J7+B2_n]}<=8.

The final written proof must include the q2-cosine factor observation and the distinction between Laurent-residue algebra and negative physical modes. The conservative d/degree10 result remains independently sufficient for the finite H2; acceptance should not depend on an abbreviated version of this optional refinement.

## 3. Consumer normalization if the sharper version is adopted

Use nine even nodes2,...,18 to recover the degree<=8 polynomial. The dominance proof in Main04 is identical with d_odd replacing d and d_odd(2)=3*5*7=105 replacing2520. Coefficient lists and the resulting C must be recomputed for this denominator; one must not combine the old C with105. Both sufficient criteria are valid if their own complete polynomial is used. Neither asserts a sign of the raw source load without its finite coefficient check.
