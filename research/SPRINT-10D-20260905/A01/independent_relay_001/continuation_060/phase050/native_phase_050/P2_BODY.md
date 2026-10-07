# Complete standalone proof of the specified trial rejection

## Exact input convention and dependencies

The appended complete JSON lists two arrays of25 complex coefficients and two arrays of7 real coefficients for each record. A string such as `-2.31e-5` means that rational number exactly. It does not mean an unknown interval around a floating result. The arrays DEFINE the two trials; the optimizer which suggested them is not needed to reconstruct or prove this statement. Likewise the selected rational angular points are part of the definition of the test, not a conjectured location of a maximum.

The appended script uses only Python standard-library integer arithmetic, fractions, factorials and JSON/text I/O. No transcendental library evaluation enters the certificate. Everything required to run it is reproduced below. The displayed interval output was actually produced by that program. There is no carrying external inverse theorem, no imported verdict and no hidden parent file. Elementary differentiation, the divergence theorem, and the definitions of the elementary exponential/trigonometric functions are used with their explicit remainder estimates below.

## Lemma 1: the intended geometry

For each finite real polynomial f,g the function sigma(t)=1/(1+e^-t) is real analytic for real t and strictly between0 and1. Composing it with P_n(mu) gives a real-analytic function on S2, since mu=omega3 is a globally analytic coordinate function on the sphere (no singular division is used at the poles). The stated strict bounds on R_a,R_b and their gap follow directly.

Define D_R={0} union {r omega:0<r<R(omega)}. Since min R>5, this is open also at0. It is bounded and star shaped, with smooth compact boundary r=R(omega). Near that boundary F(x)=|x|-R(x/|x|) is analytic and its radial derivative is1, so its differential is nonzero. F<0 is precisely the solid side locally; hence the boundary is one-sided and analytic. The exterior is connected: move radially from any exterior point to a sphere of radius greater than max R and then along that sphere. The boundary radii are separated by more than4/5, so the solids are distinct; in fact, closure(D_a) is contained in D_b. The solid closures overlap. Only a construction subclass is being examined; this is not an asserted reduction of arbitrary original obstacles.

## Lemma 2: the complete field and radiation

One may define h_0(r)=-i e^(ir)/r, h_1(r)=-e^(ir)(1+i/r)/r and
h_(l+1)=(2l+1)h_l/r-h_(l-1).
These are the outgoing spherical Hankel functions in the convention used throughout. The first two solve r2 h''+2r h'+[r2-l(l+1)]h=0 for l=0,1. Differentiating the recurrence gives, by induction,
h_l'=l h_l/r-h_(l+1).
For clarity, when this is known at l and l-1, differentiate h_(l+1)=(2l+1)h_l/r-h_(l-1), substitute those derivative identities and replace h_(l-1) by (2l+1)h_l/r-h_(l+1). The result is h_(l+1)'=h_l-(l+2)h_(l+1)/r, which equals (l+1)h_(l+1)/r-h_(l+2) by the next recurrence. Another differentiation of h_l'=l h_l/r-h_(l+1), followed by that same identity and recurrence, gives the radial ODE for every l.

The real polynomials P_0=1,P_1=mu and (l+1)P_(l+1)=(2l+1)mu P_l-l P_(l-1) obey
((1-mu2)P_l')'+l(l+1)P_l=0.
This identity can be checked directly from Rodrigues' formula P_l=(2^l l!)^-1 d^l/dmu^l (mu2-1)^l, which also yields the displayed recurrence and normalization. Consequently separation in spherical coordinates gives (Delta+1)[h_l(r)P_l(mu)]=0. The plane exp(i r mu)=exp(i x3) solves the same equation exactly.

Induction in the h recurrence writes each h_l as e^(ir)/r times a finite polynomial in1/r with leading constant (-i)^(l+1). Hence h_l=O(r^-1) and h_l'-i h_l=O(r^-2), uniformly in angle after multiplication by fixed P_l. A finite sum is therefore outgoing with the usual Sommerfeld condition. Its angular dependence has no artificial truncation of the INCIDENT plane: exp(i x3) remains exact. The source singularity0 lies inside both trial solids.

All h_l(3), l=0,...,24, are nonzero. This is also certified directly, without importing a Bessel zero theorem: in each complex division the appended program encloses Re(h_l(3))^2+Im(h_l(3))^2 in a strictly positive interval and asserts that its lower endpoint is positive. The induction establishing the validity of these intervals is given next. Thus every normalization in the stated field is well-defined.

## Lemma 3: exact arithmetic enclosures

Put Q=2^256. An interval (a,b) in the script means [a/Q,b/Q], with integer a<=b. Exact rational conversion floors the lower endpoint and ceilings the upper endpoint. Addition/subtraction and sign reversal are exact outward operations. Multiplication takes the minimum/maximum of the four integer products and divides by Q with outward rounding. Reciprocal of an interval not containing0 reverses its endpoints and divides Q2 by them with the same floor/ceiling rules; the formula works on either side of0. All division is multiplication by this enclosed reciprocal. These rules prove inclusion by induction through the entire code. Complex multiplication/division is expressed in these real interval operations; a complex denominator is divided using its strictly positive squared modulus, explicitly checked before division. An interval product of a quantity with itself may overestimate its square, but this cannot invalidate inclusion, and the positivity assertion actually succeeds in every required case.

Trigonometry: all calls have |x|<=20, checked by the enclosing interval endpoints. The script sums101 sine terms, through degree201, and101 cosine terms, through degree200, by their exact Taylor recurrences. Real derivatives of sine/cosine have absolute value at most1, so Taylor's theorem bounds the remainders respectively by20^202/202! and20^201/201!. Their ceilings in units of1/Q are added to both sides of the interval result. This is a bound for the complete transcendental functions, not a finite trigonometric replacement.

Exponential: for0<=x<=101, exp_pos sums terms n=0,...,500, each by its exact positive recurrence. Beginning at n=501, subsequent term ratios are bounded by x/502<1. Therefore the entire omitted positive tail is at most term_501/(1-x/502). The interval implementation includes that upper bound and retains the finite sum as a lower bound. For negative x, use e^x=1/e^-x. If the input interval straddles0, monotonicity gives an enclosure from the positive calculation at the largest absolute endpoint and its reciprocal.

For the logistic function, arguments certified >=100 give 1-2^-100<sigma(x)<1, and arguments <=-100 give 0<sigma(x)<2^-100. This follows from e>2 and 1/(1+e^x)<e^-x. The code rounds these intervals outward. In the remaining case it uses the just-proved exponential enclosure in1/(1+e^-x); the interval magnitude is checked to be at most101. Thus the intended UNCLIPPED logistic graph is enclosed even for extremely large coefficients. The binary64 clipping used in exploratory optimization is absent here.

Legendre values at the rational test point are computed by the exact rational recurrence. Exact coefficient strings are converted to outward intervals, and the finite polynomial f,g are evaluated with those exact P_l values. The resulting radial intervals enclose the exact graph point. The h recurrence with enclosed sine and cosine encloses every h_l there and at3. Complex interval arithmetic then encloses the entire specified U, retaining all25 terms and the exact plane through the trigonometric enclosure of r mu.

No infinite outgoing tail is claimed: the proposed fields in this statement are DEFINED by25 outgoing terms. The entire incoming plane and the transcendental functions do have complete Taylor/exponential remainders, as just proved. No finite optimizer or sampled quadrature is part of this arithmetic argument.

## Lemma 4: interpretation of the actual output

For pa2 the code evaluates mu=-1891/2048 on the outer wall and returns outward decimal intervals
r in[8.479497452721,8.479497452722],
Re U in[0.012272686039,0.012272686040],
Im U in[-1.695385182027,-1.695385182026].

For pb3 at mu=-1913/2048 it returns
r in[11.114025671049,11.114025671050],
Re U in[-1.023076110280,-1.023076110279],
Im U in[1.571659915063,1.571659915064].

The complete integer endpoints, not just these displays, are supplied below. Display conversion floors the lower endpoint times10^12 and ceilings the upper endpoint times10^12, then formats those integers without rounding. Hence these decimal displays are outward too. They imply every strict coarser inequality in the statement. The script additionally asserts that at least one component has absolute value strictly greater than1/2. In particular neither whole outer trace is zero. Continuity makes the corresponding trace nonzero on a relatively open outer-wall patch.

## Lemma 5: retained surface distributions

For a trial wall with exterior G, U is smooth through a neighborhood of the wall and homogeneous in G. For a compactly supported smooth test function phi, integration by parts in G (an outer sphere beyond its support adds nothing) gives

< (Delta+1)(1_G U),phi > = integral_G U(Delta+1)phi
= integral_(partial D) [phi partial_n U-U partial_n phi].

The exterior domain's outward normal on the obstacle is -n. By the definition of distributional divergence this is exactly
(partial_n U)delta_(partial D)+div(U n delta_(partial D)).

On an open patch where U is nonzero the second distribution cannot be discarded. Choose a test function with zero value on the wall and an arbitrary prescribed smooth compactly supported normal derivative there; the first distribution pairs to0 and the second pairs to the nonzero functional -integral U partial_n phi. Such tests exist in a tubular coordinate patch. This argument retains the complex signs and does not declare a moment condition to remove a source.

## Conclusion and first unsupported physical implication

Lemmas1--5 prove exactly(A)--(C). They reject the two specific finite-field/common-wall proposals, with unchanged coefficient-one incidence. They do not identify either finite field with the actual Dirichlet solution of an old wall whose trace is nonzero. In particular they do not prove that the actual two Dirichlet far fields of the proposed geometries differ: that would require their actual solutions. Another infinite response on those geometries, or another geometry, is not excluded.

The first unsupported physical implication in the exploratory construction is the passage from optimized finite trace equations to an actual common outgoing field with both complete zero traces. In these two trials even the specified finite outer trace fails by the explicit inequalities, so no infinite-correction theorem is applied or asserted. This exact rejection is a construction audit only; it closes no original general uniqueness gap. No final original-problem audit or formalization is claimed.

## Reproduction

Place the complete appended JSON as candidate_inputs.json and the complete appended Python as exact_trace.py in one directory. Execute with an installed Python3 interpreter. It writes exact_trace.json and prints the same object. Only standard-library exact integer operations are required. Compare every mathematical field of the actual appended output. The preceding optimizer is unnecessary and is expressly outside this verification candidate.
