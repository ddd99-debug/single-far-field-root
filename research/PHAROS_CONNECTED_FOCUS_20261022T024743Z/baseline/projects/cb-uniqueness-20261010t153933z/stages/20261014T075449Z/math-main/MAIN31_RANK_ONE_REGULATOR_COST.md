# MAIN31 — anisotropic regulator cost at the actual finite-type rank-one arc

PHAROS. Personal AUTHOR_UNVERIFIED derivation, continuing MAIN30 and the existing N10 question. No new assignment or native submission. This is a proposed conditional local asymptotic, not a general N producer. The physical U and all canonical data remain unchanged. Computation below is written integration, not numerical or symbolic code.

## 1. Actual normal-form entrance and exact potential identity

Retain MAIN30's ACTUAL arc and its precise extra finite-type hypothesis. In smooth coordinates (s,x,y) with Euclidean metric equal to the orthonormal tube metric at x=y=0, write

  exp(-i alpha(s))U=A(s)x+i v(s,x,y),
  v=b(s)y^ell+x c(s,x,y)+y^(ell+1)d(s,y),
  A>0, b!=0, ell>=2, c(s,0,0)=0.

All coefficients are smooth and the real coordinate is exact. Such coordinates are a hypothesis/actual-coordinate obligation, not a freely prescribed physical field. Shrink the compact chart so all constants below are uniform in s. Let rho=|U|, J=Im(bar U grad U), mu=|J|²/rho², with zero values on zeros, and use the SAME regulator potential as84ae:

  V_e=mu/(rho²+e²)+e²|grad rho|²/(rho²+e²)²
                               +k²e²/(rho²+e²).

The exact algebraic simplification, off the zero set, is

  V_e=[|J|²+e²|grad U|²]/(rho²+e²)²+k²e²/(rho²+e²).       (31.1)

It follows from |grad U|²=|grad rho|²+|J|²/rho². The zero set here is the arc and has volume zero. A varying alpha contributes to the longitudinal component but not to rho, and its leading extra J_s is of order rho².

For the leading transverse expression U0=A x+i b y^ell, the x-direction term in (31.1) is exactly

  A²(b²y^(2ell)+e²)/(A²x²+b²y^(2ell)+e²)².              (31.2)

Its integral over the complete x line is

  pi A/[2 sqrt(b²y^(2ell)+e²)].                          (31.3)

Indeed scale x by sqrt(b²y^(2ell)+e²)/A and use integral_R(1+t²)^(-2)dt=pi/2, obtained by t=tan u. The y-direction term has integral

  pi ell² b² y^(2ell-2)/(2A sqrt(b²y^(2ell)+e²))
                          [1+e²/(b²y^(2ell)+e²)],       (31.4)

which is uniformly integrable near y=0 for every ell>=2. Thus it does not have the leading power in (31.3).

## 2. Full fixed-test leading cost and why actual errors are lower order

Let chi be a smooth compact tube cutoff, chi>=0, and w any bounded continuous fixed function on that tube. Define

  P_e^chi(w)=integral chi V_e |w|²,
  I_ell=integral_0^infinity (1+t^(2ell))^(-1/2)dt < infinity.

The proposed actual fixed-test limit is

  lim_(e->0) e^(1-1/ell) P_e^chi(w)
   =pi I_ell integral chi(s,0,0) A(s)|b(s)|^(-1/ell)
                                      |w(gamma(s))|² ds. (31.5)

Here is the direct asymptotic argument. Uniformly in a smaller chart,

  rho² is comparable to x²+y^(2ell),
  |J_x|<=C(|y|^ell+x²),
  |J_y|<=C(|x||y|^(ell-1)+x²),
  |J_s|<=C(x²+y^(2ell)).

For J_x the apparent x*c term cancels from x v_x-v; this cancellation is essential. For J_s use x independent of s in these coordinates and the smooth coefficients/phase. The metric inverse is the identity plus O(|x|+|y|), with bounded longitudinal entries. Consequently V_e is bounded by a constant times

  (y^(2ell)+e²)/(x²+y^(2ell)+e²)²
       +x² y^(2ell-2)/(x²+y^(2ell)+e²)²+1,              (31.6)

after harmless bounded terms are absorbed. The integral of the second term is uniformly bounded: integrating x bounds it by C |y|^(2ell-2)/sqrt(y^(2ell)+e²)<=C|y|^(ell-2). The final term is bounded in volume. After multiplying by e^(1-1/ell) both vanish. The k² term is bounded as well.

For the first term use the actual anisotropic scaling

  x=e X/A(s), y=(e/|b(s)|)^(1/ell)Y.

On compact (X,Y) sets the actual field, coordinate Jacobian, metric and derivatives converge to the leading quantities in (31.2). The rescaled first majorant is an integrable multiple of

  (1+Y^(2ell))/(X²+Y^(2ell)+1)².

Its X integral is pi/[2 sqrt(1+Y^(2ell))], integrable over Y because ell>1. This also makes the rescaled tails uniformly small. The bounded uniform continuity of w and chi then gives (31.5), with the same tail estimate, and integration over the compact s interval is justified by uniform bounds. The second term of (31.6) need not have an integrable rescaled majorant; its separate unscaled O(1) integral was already paid, so it is not put into an invalid dominated-convergence argument.

Formula (31.5) is for a FIXED test w. It gives no minimizing-coefficient bound for an e-dependent family in the entire E. In particular neither84ae's logarithmic normalization nor its trace-invisible limiting matrix can be reused here.

## 3. Higher fixed normal jets and the invisible-mode warning

The same leading x integral shows what happens for a fixed smooth function whose first nonzero restriction to x=0 is c_j(s)y^j. For 2j+1<ell the expected leading divergent term is

  pi I_(ell,j) e^((2j+1)/ell-1)
        integral chi A |b|^(-(2j+1)/ell)|c_j|² ds,
  I_(ell,j)=integral_0^infinity t^(2j)/sqrt(1+t^(2ell))dt. (31.7)

For 2j+1=ell it is instead

  [pi/ell]log(1/e) integral chi A |b|^(-1)|c_j|² ds.      (31.8)

These formulas follow by x integration and y=(e/|b|)^(1/ell)t; at equality the integrand is 1/t+O(t^(-1-2ell)). Remainders in a smooth fixed Taylor jet have smaller powers, and the term O(x) is handled by integration in x and is bounded at the stated leading scales. The off-diagonal mixed jet moments are obtained by the same calculation; odd j+k moments cancel between the two y signs at leading order. These are fixed-test statements, not an entire-E minimization theorem.

This matters concretely. Modes invisible to the curve value can have divergent y-jet costs. When ell>5 a quadratic invisible jet y² has a finite rescaled moment together with the constant jet and can correlate with it. Coefficients of size e^(-2/ell) bring that jet to the same leading rescaled size as a curve constant. Their cost away from the arc can be lower order than e^(1/ell-1). Thus a naive leading trace-only distance is not justified by (31.5). The complete finite-dimensional jet filtration and its Schur complement must be retained and bounded. This is not a construction of an eigenfunction with such a jet; it is a warning about a possible mode in the ENTIRE original E that the proof may not delete.

## 4. Conditional logarithmic response versus finite-energy claims

If the actual response analysis proves the MAIN30 odd-ell term
v-v_C=c_y y log r+O(r), then canceling v_C by a fixed smooth eigenfunction does not automatically remove its cost. In the leading x-integrated expression, the term contributes an integral proportional to

  integral_0^delta y² log²(y)/sqrt(b²y^(2ell)+e²)dy.

At ell=3 this is

  |b|^(-1) log³(1/e)/81+O(log²(1/e)),

so the fixed-test leading coefficient is pi A |c_y|²/(81|b|) on each s fiber. The interval y<e^(1/3) contributes only O(log²(1/e)); the cubic logarithm comes from integrating log² y/y between that scale and delta. For ell>3 there is an even stronger power-times-log² behavior before any e-dependent minimization. For ell=2 the corresponding fixed expression is locally finite.

These are conditional consequences of a sufficiently uniform ACTUAL response asymptotic. A weak collapsed source alone does not supply it. Moreover an e-dependent smooth mode with a linear y jet may alter the leading cubic-log coefficient, and higher jets matter at larger ell. Boundedness, coefficients, and the exact minimum remain unpaid. The full quotient-gradient form E_e also needs its own cutoff/domain comparison; (31.5)--(31.8) concern P_e and do not silently promote to E_e for arbitrary e-dependent functions.

## 5. Use in the existing investigation

This shows a concrete reason the previously uncovered rank-one stratum is not a cosmetic repetition of84ae. Its regulator hierarchy can differ from the rank-two logarithm and its invisible modes need new estimates. The canonical b moment still needs the actual whole p,e_a,phi_a and q/r identities. None of these local costs supplies an opposite global bound or proves existence of the arc. GeneralN/X/CB/SC remainOPEN. Existing N10 alone may reconstruct/repair this exposed advice as useful; no new assignment, helper or submission is made. Actual author receipt is not assumed from this publication.

