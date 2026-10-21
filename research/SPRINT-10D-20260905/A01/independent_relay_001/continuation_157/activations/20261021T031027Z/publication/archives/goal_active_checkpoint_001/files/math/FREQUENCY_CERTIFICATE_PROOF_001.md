# Continuous certificate for the fixed degree-five source family

Author proof, independent review NONE. The complete full-surface evaluation
is still required. This proof applies to the exact input
FREQUENCY_FIELD_EXACT_INPUT_005.json; earlier polynomial candidates are not
substituted into it. The physical foundation, full exterior multiplier
identity and both Green terms are PHYSICAL_PREPARATION.md. Exact chart
geometry and one-coordinate complex neighborhoods are in
SURFACE_CERTIFICATE_PROOF.md. The sharper physical L2 estimates are in
WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md. These are carrying proof bodies,
not merely tags or summaries.

## 1. Frozen exact family and unchanged experiment

Let kappa0=19737/1600, h=177/1000, zeta=(kappa-kappa0)/h. For every real
kappa in[304/25,1001/80], |zeta|<1. With the exact dyadic coefficients
a_sj and exact dyadic interior points z_s from the input, define

    u_h(y;kappa)=exp(i*kappa*y1)
       +sum_s [sum_(j=0)^5 a_sj*zeta^j] Phi_kappa(y-z_s).

There are2564 sources: the original2500 plus64 fixed half-scale points.
check_frequency_analytic_001.py recomputes every source inclusion in
alpha K, alpha=750001/1000000, and every coefficient norm using Fraction
and integer-square-root upper brackets. It proves

    A=sum_sj |a_sj| <1820.

The finite least-squares construction and rcond1e-9 do not enter any
physical inverse estimate. The original geometry, coefficient-one incident
plane wave, direction e1 and frozen observation x0=r_*e2 are unchanged.
For every real frequency the field satisfies the exact exterior PDE and
radiation condition. Only its boundary residual is approximated below.

## 2. Finite residual polynomial and exact exponential tail

Set Q=8, r_s=|y-z_s|, and

    B_sq=Phi_kappa0(y-z_s)*(i*h*r_s)^q/q!,
    I_q=exp(i*kappa0*y1)*(i*h*y1)^q/q!,
    H_l=1_(0<=l<=Q) I_l +sum_(j+q=l,0<=j<=5,0<=q<=Q) sum_s a_sj B_sq.

The polynomial sum_(l=0)^13 H_l zeta^l is not declared to be a PDE field.
It is a finite expression used to bound the boundary residual of the EXACT
PDE field u_h above. For t>=0, the exponential-series remainder after Q
is at most e^t t^(Q+1)/(Q+1)!, denoted L_Q(t). This follows termwise from
(Q+1+r)! >=(Q+1)!r!. Its derivative remainder is bounded by L_(Q-1).

On the real surface, source distance D=.196<r_s<L=1.56, |y1|<R=.89 and
|y_u|,|y_v|<smax=.787. Therefore the uniform value and individual chart
derivative tails are bounded by

    V=L_Q(hR)+A/(12D)*L_Q(hL),
    W=smax[kappa0*L_Q(hR)+h*L_(Q-1)(hR)
       +A/(12D)*((kappa0+1/D)*L_Q(hL)+h*L_(Q-1)(hL))].

This uses 4pi>12. Positive Taylor sums with a geometric remainder give
exact rational upper bounds for every exponential in these formulas.
The executed analytic checker obtains V<2.622e-8,W<4.788e-7; the actual
rationals, not those rounded displays, are used in the final combiner.

The evaluated derivative coefficient is exactly

    partial_u B_sq=B_sq*[i*kappa0+(q-1)/r_s]*((y-z_s).y_u)/r_s.

For the incident coefficient it is
partial_u I_q=i*kappa0*y1_u I_q+i*h*y1_u I_(q-1), with I_(-1)=0.
The v formula is identical. Thus the full derivative tail is paid; it is
not obtained by differentiating a numerical interpolation error.

## 3. Chebyshev conversion before absolute bounds

For n>=0, expand zeta^n as a sum of T_m(zeta), with m=n,n-2,...>=0.
For m>0 the weight is 2^(1-n) binom(n,(n-m)/2); for m=0 it is
2^(-n) binom(n,n/2). These identities follow by expanding
cos(theta)^n=(exp(i theta)+exp(-i theta))^n/2^n and pairing conjugate terms.
All weights are nonnegative dyadics and each row sums to one. At n<=13
they are represented exactly in binary64; the checker asserts both facts.

The evaluator first forms all H_l, then applies this conversion matrix.
Only AFTER conversion does it sum real-imaginary absolute values of the
resulting Chebyshev coefficients. This bounds the polynomial uniformly
for |zeta|<=1, retaining its computed cancellations. It is not the sum of
the moduli of the power coefficients. The conversion has l1 operator norm
one, so it does not enlarge analytic coefficient majorants.

## 4. Whole-surface interpolation, including the infinite complement

The existing quartic chart proof supplies one complex coordinate slice
radius tau=1/20, with the other coordinate real: |y-y_real|<.105,
|r_s|>.09, |Im r_s|<.105, |r_s|<1.665, |y1|<.995,
|y_u|,|y_v|<4 and |partial_u r_s|,|partial_v r_s|<13.6.
No simultaneous two-coordinate polydisc is assumed.

Sum the absolute coefficient majorants BEFORE using the positive conversion
matrix. Since exp(h*.995)<6/5 and exp(h*1.665)<27/20, their slice bounds are

    sum_l |H_l| <=4*(6/5)+A*4/(12*.09)*(27/20)<M0=9200,
    sum_l |partial_u H_l|
      <=4*4*(kappa0+h)*(6/5)
        +A*4/(12*.09)*13.6*(kappa0+1/.09+h)*(27/20)
      <M1=3000000.

The v bound is the same. Termwise differentiating the finite q-sum proves
these bounds; the factor involving q is summed using
sum_(q>=1) q t^q/q!=t exp(t). These are l1-vector analytic bounds and also
hold after Chebyshev conversion.

Use32 equal patches per chart coordinate, halfwidth hp=1/32, with24
Gauss-Chebyshev nodes each. The monic nodal polynomial is proportional
to T_24(z/hp). On the circle |z|=tau write z/hp=(w+w^-1)/2, |w|>1.
Then |w|>=lambda=tau/hp+sqrt((tau/hp)^2-1)>71/25 and

    |T_24(z/hp)| >=(lambda^24-lambda^-24)/2.

The contour remainder is consequently at most
2*tau*M/[(tau-hp)(lambda^24-lambda^-24)]. This argument also applies to
a finite l1-vector: sum the component contour estimates under the integral.

check_lebesgue24_001.py proves Lambda24<16/5. Discrete cosine orthogonality
gives l_j(x)=[1+2 sum_(k=1)^23 T_k(x)cos(k theta_j)]/24. Hence
sum_j|l'_j|<=2 sum_(k=1)^23 k^2=8648. The65537 dyadic mesh has nearest
distance1/65536. Explicit recurrence and dot-product error bounds, including
absolute underflow, give error<1/10000. The actual mesh maximum plus this
allowance plus8648/65536 is3.117869 or less, strictly below16/5.
Integer reduction of k(2j+1) modulo96 is performed before multiplying by
pi; all trigonometric arguments remain within the frozen Taylor routine's
proved domain. No generic numpy cosine accuracy is presumed.

Tensor telescoping uses one complex slice at a time and multiplies the
one-dimensional error by1+16/5. Define the exact rational bounds

    E_i=(1+16/5)*2*tau*M_i/
          [(tau-hp)((71/25)^24-(71/25)^(-24))], i=0,1.

The checker gives E0<2.719e-6,E1<.000886603. All inter-node regions and
frequency tails are covered. The total node count is6*(32*24)^2=3538944.

## 5. Arithmetic graph and complete coverage

frequency_surface_evaluator_001.py reuses the frozen real chart and
range-reduced Taylor sine/cosine. It evaluates one central kernel, its
powers through q8 and their exact derivative formula; real matrix products
sum against the six coefficient components. It then accumulates the power
coefficients, converts to Chebyshev coefficients, and computes the l1 sums.

audit_frequency_surface_001.py propagates Fraction error balls through this
ACTUAL graph. The chart-node allowance is2^-44; for24 nodes on halfwidth1/32
the sine/cosine error2^-40 is divided by32, with remaining affine arithmetic
below the allowance. Each real dot product of N=2564 terms has error bounded
by propagated input errors plus gamma_(2N) times the positive absolute term
sum and2N*2^-1074/(1-2N*u). Here u=2^-53. This covers arbitrary association
of binary64 products/additions and fused operations; its absolute operation
count includes N products and at most N-1 additions. Subsequent subtraction,
coefficient accumulation, conversion and l1 summation are separate audited
operations. The exact dyadic conversion is not treated as cost-free floating
summation. All arithmetic premises are the explicit IEEE basic-operation and
sqrt premises of the anchor audit, with gradual underflow and no overflow.

The executed audit bounds the global nodal l1 error by2.337e-7 for values
and4.980e-5 for either derivative. The final combiner uses conservative
allowances1e-6 and1e-4 respectively, checking the exact audit rationals.
The original benchmark covered one entire stripe, all72 batches. Its input
and evaluator hashes, complete batch indices and final exact maxima must
match before that stripe can be reused. The serial full driver must supply
every remaining stripe. All192 distinct (axis,sign,stripe) with stripe0..31
are mandatory. Nothing is inferred from a partial run.

If m0,mu,mv are the global Chebyshev-coefficient l1 maxima INCLUDING their
arithmetic allowances, the weighted-node proof gives, uniformly in kappa,

    G <=6.1*m0+3.4*(E0+V),
    T <=3.4*[6.1*sqrt(mu^2+mv^2)+3.4*sqrt(2)*(E1+W)].

This is an actual continuous physical H1 bound for the boundary of the
exact PDE field. It retains all physical modes and resonances.

## 6. Changed-family point certificate on the entire rectangle

This section does not reuse the anchor point enclosure. For real rho in
[.76,.77], kappa in[12.16,12.5125], the observation-source distance is
greater than.4 and less than1.704. The incident field at x0/rho is exactly1.
For a one-complex-rho slice radius.05, holding kappa real,
|z-z_real|<.787*.05/(.76*.71)<.073. Completing the square as in the surface
proof gives Re((z-source).(z-source))>.4^2/2-.073^2>.27^2.
The positive-real square root is holomorphic, |r|>.27, |Im r|<.073.
Since exp(13*.073)<3, the field modulus is below
1+2500*3/(12*.27)<2500.

For one complex kappa slice radius.05, holding rho real, |zeta|<1.3.
The total coefficient magnitude is below2500*1.3^5<9300, while
exp(.05*1.704)<1.1. The field modulus is below
1+9300*1.1/(12*.4)<2500. Thus the common slice bound10000 is safe.
The exact checker verifies all these inequalities on the actual family.

Interpolate rho over its single interval, halfwidth1/200, and kappa over32
intervals, each halfwidth141/25600, using16 nodes per coordinate. The
existing Lambda16<3 and the crude contour product bound give uniform error

    EP=E(141/25600)+3*E(1/200)<1e-13,
    E(h)=2*tau/(tau-h)*10000*[h/(2*(tau-h))]^16.

The actual exact upper is about1.593e-15. The real part is the real part of
the complex interpolant, so its error is no larger; no holomorphicity of
the real-part function is asserted. Compute its tensor DCT coefficients
c_mn=(a_m a_n/16^2) sum_ij f_ij cos(m theta_i)cos(n theta_j), where a0=1
and am=2 for m>0. Its range is bounded below by c00 minus the sum of all
other absolute coefficients. The l1 amplification of a uniform node error
is at most(1+2*15)^2=961.

audit_frequency_point_003.py covers the actual real Horner coefficients,
real weighted kernel and reduction, and supplies node error<1e-7. In the
weighted sum there are two products and one subtraction per source and
N-1 reduction additions. The corrected absolute count is4N+10, while the
relative path bound gamma_(2N+3) remains ample. Earlier audits001/002 and
certificate001 are retained as superseded. The DCT arithmetic bound is
separate: with computed node modulus<2, each exact transform entry has
modulus<=1/8 and error<2^-41. Two length16 dot-product bounds, all256
coefficient errors and the final absolute sum give total error<1e-7.

certify_frequency_point_001.py actually evaluated all8192 nodes and saved
every patch's DCT coefficients as float.hex. recombine_frequency_point_002.py
checks all32 patches and bindings and applies the CORRECTED audit003 to
the same stored data. FREQUENCY_POINT_CERTIFICATE_002.json gives

    Re u_h(x0/rho;kappa) >4/5

throughout the entire rectangle; its computed rigorous lower is greater
than.8807. This is a finite-approximant statement only, pending final review.

## 7. Final physical implication, conditional on completed data

The original parameter box maps into the rectangle by kappa=rho*k.
Once every surface stripe has been supplied and the displayed G,T bounds
assembled, the exact physical error obeys

    |u_h(x0/rho;kappa)-U_K(x0/rho;kappa,e1)| <(35/2)G+(5/4)T.

Thus the EXACT computed inequality
eta=4/5-(35/2)G-(5/4)T>0 would prove Re U_(rho K)(x0;k,e1)>eta uniformly
on the full original box, with the single frozen observation family{x0}.
Full far-field inequality then follows from the physical equivalence.
This last inequality is NOT assumed. Until the complete full-surface run
and exact combiner succeed, it is the first open arrow for this family.
