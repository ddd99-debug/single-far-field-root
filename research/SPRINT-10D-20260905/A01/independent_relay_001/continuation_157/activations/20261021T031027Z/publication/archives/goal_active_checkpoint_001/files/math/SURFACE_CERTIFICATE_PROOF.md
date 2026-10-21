# Whole-surface certificate for the frozen finite-source field

Status: author derivation; computation in progress; independent review NONE.
This document gives the error proof used by `certify_surface_002.py`.
It does not infer a continuous norm from a sampled maximum.

## 1. Exact finite input and the function being bounded

Let Sigma be the boundary of K={sum_j(x_j^4+x_j^2)<1}. Every source z_j and
complex coefficient c_j is the exact binary rational encoded by float.hex in
`FINITE_FIELD_EXACT_INPUT_001.json`. Define, for real kappa>0,

    u_h(y;kappa)=exp(i kappa y_1)
                +sum_(j=1)^2500 c_j exp(i kappa |y-z_j|)/(4 pi |y-z_j|).

The centre frequency is the exact rational kappa0=19737/1600. Floating
least-squares generation of these coefficients has no role in their proof:
they now define a particular exact finite function. Its PDE and radiation
condition are exact away from the sources. The exact rational checks prove

    z_j in alpha K, alpha=750001/1000000,
    sum |c_j| < 1640, sum(|Re c_j|+|Im c_j|)<2320.

For the first bound, evaluate the quartic at z_j/alpha using Fraction. For
the second, bound each square root of (Re c_j)^2+(Im c_j)^2 by the upper
endpoint of an integer-square-root dyadic bracket. All source positions
and coefficients, including tiny ones, are retained.

Write a_*=r_* and R=Rmax, with a_*^2=(sqrt(5)-1)/2 and
R^2=(sqrt(21)-3)/2. Elementary squared comparisons give

    .785<a_*<.787, .89>R, and R^2>.79.

Convexity and B_(a_*) contained in K imply
alpha K+(1-alpha)B_(a_*) contained in K. Hence every source has distance
at least (1-alpha)a_*>.196 from Sigma. This is a uniform, continuous
separation, proved before numerical evaluation.

## 2. Six exact faces, normals and physical measure

On the face where a selected coordinate has greatest absolute value and
sign epsilon, use a permutation of

    y(u,v)=s(u,v)(epsilon,u,v),  -1<=u,v<=1,
    a=1+u^4+v^4, b=1+u^2+v^2,
    s^2=2/(b+sqrt(b^2+4a)).

These are exact parametrizations of the original quartic. Six faces cover
Sigma; overlaps are seams of surface measure zero. The maps and their
derivatives extend smoothly across their closed parameter squares. The
physical normal is (4y_j^3+2y_j)_j normalized to unit length. If J is the
3-by-2 matrix (y_u,y_v), the surface element is sqrt(det(J^T J)) du dv
and the physical tangential gradient is J(J^T J)^(-1)(g_u,g_v)^T.
No unweighted spherical density or polygonal replacement is used.

For a real tangent vector h=(h1,h2), projection perpendicular to
(epsilon,u,v) gives

    |J h| >= s |h|/sqrt(b).

Since a<=3,b<=3, s^2>=2/(3+sqrt(21))=R^2/3. Thus the smallest singular
value of J is at least R/3, and

    |grad_Sigma g| <= (3/R) sqrt(|g_u|^2+|g_v|^2)
                   < (17/5) sqrt(|g_u|^2+|g_v|^2).          (2.1)

The physical area is bounded without a surface-area monotonicity theorem.
By the divergence theorem and y.nu>=a_*,

    a_* area(Sigma) <= integral_Sigma y.nu dS
                   =3 volume(K)<=4 pi R^3.

Using pi<22/7, a_*>.785 and R<.89 gives sqrt(area(Sigma))<17/5.
Consequently uniform bounds C0,Cu,Cv on a face's value and parameter
derivatives, valid on all six faces, imply

    ||g||_L2 <= (17/5) C0,
    ||grad_Sigma g||_L2 <= (17/5)^2 sqrt(Cu^2+Cv^2).       (2.2)

This pays the physical Jacobian and metric by analytic inequalities;
there is no quadrature or omitted geometric error.

## 3. Complex extension in one coordinate only

All estimates in this section vary ONE of u,v in a complex disc, holding
the other coordinate real in [-1,1]. They do not assert the same constants
on a simultaneous two-variable polydisc.

Fix real u0,v0 and s0=s(u0,v0). Put A=a0 s0^4 and B=b0 s0^2=1-A.
Cauchy-Schwarz gives 1/3<=a0/b0^2<=1, and solving
A/(1-A)^2=a0/b0^2 gives

    1/5 < A < 191/500.

For |u-u0|<=tau=1/20, v=v0, the perturbations satisfy

    |a-a0|s0^4 <= da=tau+(3/2)tau^2+(4/3)tau^3+tau^4,
    |b-b0|s0^2 <= db=tau+tau^2.                           (3.1)

Indeed s0^2<=1/(1+u0^2). For t=|u0|<=1, use
t^3/(1+t^2)^2<=1/4, t^2/(1+t^2)^2<=1/4,
t/(1+t^2)^2<=1/3, and 2t/(1+t^2)<=1, in the binomial
expansions. The same argument applies with u and v interchanged.

On |zeta|=7/100, write s=s0(1+zeta). The unperturbed polynomial
a0 s^4+b0 s^2-1 has absolute value at least

    (12/5)t-(1+5 Amax)t^2-4 Amax t^3-Amax t^4,
    t=7/100, Amax=191/500.

Its coefficient perturbation is at most
da(1+t)^4+db(1+t)^2. Exact rational subtraction is strictly positive
(more than .022). The unperturbed polynomial has exactly one zero in
this disc: its roots other than s0 are -s0 and the two purely imaginary
roots of a0 s^4+b0 s^2-1. Rouche's theorem therefore gives exactly one
simple root in this disc for every allowed complex parameter. This root
is a holomorphic continuation of the real positive root, with

    |s/s0-1|<.07,
    |y(u,v0)-y(u0,v0)| < .07*.89+1.07*.787*.05 < .105.     (3.2)

Uniqueness patches the local branches, including at face edges. The
strict inequalities allow slightly larger neighborhoods of the closed
discs, as required by the contour formula below.

To bound either parameter derivative at these slice points, use

    F_s=4as^3+2bs=(2/s)(1+as^4),
    s_u=-(4u^3s^4+2us^2)/F_s,
    s_v=-(4v^3s^4+2vs^2)/F_s.

The change in as^4 from A has modulus at most
Amax((1.07)^4-1)+da(1.07)^4. Exact rational arithmetic gives
1+1/5 minus this upper bound greater than 1. Thus |F_s|>2/.843,
|s|<.843, |s_u|,|s_v|<1.63, and

    |y_u|, |y_v| < 1.63*1.77+.843 <4.                   (3.3)

The derivative in the real-held coordinate is legitimate by the local
implicit function theorem; it is evaluated at points of the one-variable
complex slice. This does not require a two-variable .05 polydisc bound.

## 4. Complex source distances and analytic suprema

For a fixed source z, let d=y0-z be real, D=|d|>=.196, and write
y-y0=e=a+ib, |e|<epsilon=.105. For Q=(d+e).(d+e),

    Re Q=|d+a|^2-|b|^2
        >=D^2-2D|a|+2|a|^2-epsilon^2
        =2(|a|-D/2)^2+D^2/2-epsilon^2
        >=D^2/2-epsilon^2 > .09^2.                     (4.1)

The branch r=sqrt(Q) with positive real part is therefore holomorphic,
|r|>.09. Also |d+e|/|r| <=(D+epsilon)/sqrt(D^2/2-epsilon^2)<3.4.
The last expression decreases for D>=.196, so it suffices to check the
endpoint by squaring rational quantities. Finally |Im r|<=|Im y|<=epsilon:
if r=A+iB, compare A^2-B^2=|Re(y-z)|^2-|Im y|^2 and
AB=Re(y-z).Im y, or square and use Cauchy-Schwarz.

For 0<kappa<13, exp(kappa epsilon)<4; this is checked by a positive
Taylor series with geometric remainder. The frozen field and each of its
two chart derivatives obey, on every permitted slice,

    |g| <=4+1640*4/(4 pi*.09) < M0=7000,
    |g_u|,|g_v| <=13*4*4
       +1640*[4/(4 pi)]*(13/.09+1/.09^2)*(4*3.4)
       < M1=2100000.                                  (4.2)

Here r_u=(y-z).y_u/r, so |r_u|<4*3.4; similarly for v.
The exact checks replace 4pi below by 12, so no decimal approximation
to pi is needed for these analytic suprema.

## 5. Every point between the evaluation nodes is covered

Partition each face coordinate into 64 equal intervals, each of halfwidth
h=1/64. In each interval use n=16 Gauss-Chebyshev nodes, namely the
affine images of cos((2j+1)pi/(2n)), 0<=j<n. Denote the one-dimensional
interpolation operator by I. Its Lebesgue constant is less than 3.

For completeness, the latter bound is certified without a special
Lebesgue-constant theorem. Discrete cosine orthogonality gives

    l_j(t)=[1+2 sum_(k=1)^15 T_k(t)cos(k theta_j)]/16.

The elementary identity T'_k=k U_(k-1) and the geometric sum expression
for sin(k theta)/sin(theta) give |T'_k|<=k^2. Therefore
sum_j |l'_j|<=2 sum_(k=1)^15 k^2=2480. On the 10001-point uniform
mesh, the computed maximum of sum |l_j| is enclosed above by its exact
stored binary rational plus 1/10000. Every point is within 1/10000 of
a mesh node. Hence its supremum is below

    computed_mesh_max + 1/10000 + 2480/10000 <3.

`check_lebesgue_elementary_003.py` verifies this inequality in Fraction
arithmetic, including an explicit rounding bound for the cosine-polynomial
evaluation, including an explicit per-operation absolute underflow term.
Versions 001 and 002 are retained; 002 passed its assertions but exceeded
Python's decimal serialization limit, so 003 writes the large rational
in hexadecimal without changing any system setting.
The stronger Markov-based number in the running log is not
needed for this argument.

If f is holomorphic on the disc |z-c|<=tau, bounded by M there, the
interpolation contour formula on |z-c|=tau gives, for |x-c|<=h,

    |f(x)-If(x)|
       <= [2tau/(tau-h)] M [h/(2(tau-h))]^n.             (5.1)

Indeed the monic nodal polynomial is h^n 2^(1-n) T_n((z-c)/h);
on the real interval its modulus is at most h^n 2^(1-n), and on the
circle its product form has modulus at least (tau-h)^n. Bound also
|z-x|>=tau-h and use the contour length 2pi tau.

For tensor interpolation use the exact identity

    f-I_u I_v f=(f-I_u f)+I_u(f-I_v f).

The first error uses u complex, v real. In the second, u is one of the
real nodes, and v is complex. Thus only the one-coordinate slice bounds
already proved are used. The error is at most (1+3) times (5.1).
As h/(2(tau-h))=5/22, the whole-square error constants are exactly

    E0=4*(32/11)*7000*(5/22)^16,
    E1=4*(32/11)*2100000*(5/22)^16.                    (5.2)

If m0,mu,mv are upper bounds for the moduli at ALL 6*1024^2 nodes, then

    C0=9 m0+E0, Cu=9 mu+E1, Cv=9 mv+E1               (5.3)

are bounds everywhere on all six closed faces. This is the paid
continuous remainder; no infinite complement or inter-node region is
discarded.

## 6. Exact meaning of the machine computation

`certify_surface_002.py` uses explicit real binary64 additions,
subtractions, multiplications, divisions, and square roots. Integer
powers in the chart were replaced by explicit multiplications. Kernel
and derivative real and imaginary components are computed separately;
there is no reliance on complex division implementation. The numerical
premise is IEEE-754 round-to-nearest basic arithmetic and correctly
rounded square root. Arbitrary addition order in a reduction is covered
by a sequential worst-case gamma bound. Overflow is impossible from the
displayed bounded operands. Gradual underflow is included explicitly:
each rounded basic operation obeys |fl(z)-z|<=2^-53 |z|+2^-1074.
The second term is added to EVERY operation's error recurrence, including
square root, and then rounded UP in the 100-bit dyadic radius. Thus no
normal-operation assumption or neglect of a subnormal error is needed.

No numpy exp, sin, cos or generic power accuracy contract is assumed.
For |t|<=64, set m=rint(t/P), where P is the exact dyadic
float.hex `0x1.921fb54442d18p+0`. A Machin arctangent series certificate
proves |P-pi/2|<2^-52. Subtract mP and evaluate degree-17 sine and
degree-16 cosine Taylor polynomials by Horner arithmetic, then permute
their signs by m mod 4. The reduced argument is bounded by .787.
The alternating remainder, coefficient rounding and all arithmetic
give absolute sine/cosine error <2^-40. The chosen m need only be an
integer with the displayed reduced-argument bound; a delicate nearest-
integer correctness assertion is unnecessary.

The rounded node/affine-chart inputs differ from the exact Chebyshev
nodes by less than 2^-44. `audit_ieee_002.py` propagates ranges and
absolute errors using only Fraction arithmetic. For a multiplication,
the propagated input error is M_a e_b+M_b e_a+e_a e_b, followed by the
IEEE rounding term. For a quotient with denominator range [l,h], l>e_b,
it is (e_a+M_a e_b/l)/(l-e_b), followed by rounding. For square root
it is e/(sqrt(l)+sqrt(l-e)), followed by rounding. Square roots in this
audit are enclosed by integer-square-root rational brackets. Error
radii are rounded UP to 100-bit dyadics; this is conservative. The audit
evaluates the actual weighted-first graph separately for all 2500 exact
coefficient pairs: wr=vr*Re(c)-vi*Im(c), wi=vr*Im(c)+vi*Re(c), then
fr=(-wr/r-wi*kappa)/r and fi=(wr*kappa-wi/r)/r, then the chart dot product.
It does not identify this graph with an unweighted kernel graph. For each
of the four real output sums let M_j,e_j bound the exact term magnitude
and its computed error. With N=2500, arbitrary binary addition order is
covered by sum(e_j)+gamma_N sum(M_j+e_j)+N*2^-1074/(1-N*2^-53),
where gamma_N=N*2^-53/(1-N*2^-53). Every path in a binary addition tree
has depth at most N; this proves the displayed positive path-sum bound.
Final incident-field additions and the real-imaginary l1 sum are then
audited as their own rounded operations. The original 001 audit and its
output are preserved as superseded evidence, not silently overwritten.

For tighter true-real ranges, the chart satisfies |y_u|,|y_v|<=s<.787.
Indeed, writing x=u^2,z=v^2, b x<=2a because
2a-bx=2+x^2-x-xz+2z^2>=3/4. Put
c=(2u^2s^2+1)/(2as^2+b); then s_u=-suc and bc<=2, so
|y_u|^2=s^2[1+u^2c(bc-2)]<=s^2. The v argument is identical.
This real estimate does not replace the complex derivative bound 4.

The exact error audit bounds the computed value's complex l1 error by
less than 1.577e-7 and each parameter derivative's l1 error by less than
3.628e-5. These include the explicit absolute underflow allowance. The
original deliberately larger allowance is 1/10000 for
each of the three outputs. Every stored maximum is an exact binary
rational when interpreted via float.hex. Thus in (5.3) use

    m_j=exact stored maximum of (|Re computed f_j|+|Im computed f_j|)
        +1/10000.

The separate tighter combiner `combine_anchor_certificate_002.py` uses
1/5000000 for the value and 1/25000 for each derivative, checking the exact
rational audit002 errors against these bounds before use. These are new
allowances on the SAME computed node values, not new evaluations. The
original 1/10000 budget and the unexecuted first combiner source remain
preserved. The latter was prepared with 1/1000000 for the value; no result
from that unexecuted source is asserted.

The real-imaginary l1 norm dominates complex modulus. The finite source
definition uses exact kappa0, whereas the evaluator uses its binary64
rounding; the latter difference is included in the error audit.

## 7. Status and reproduction

The analytic and arithmetic lemmas above are author derivations awaiting
independent review. The final continuous numerical bound requires the
complete `SURFACE_ENCLOSURE_004.json`, the full 384-stripe merged log, exact
input and executable sources. Partial progress logs do not certify the
surface. Execute the scripts with the user-designated bundled Python;
no additional packages beyond the existing numpy are required.

The first83 stripes are preserved in `SURFACE_RUN_002.jsonl` (SHA-256
019c2c22e44d3cd0dba12afe3bf8463f7974b2e41f4a804d7dbfd50bd9448eb9).
After the separately recorded ProcessPool permission refusal, the user
explicitly authorized a SERIAL continuation. `resume_surface_serial_004.py`
imports the UNCHANGED `face_chart`, `sincos` and `evaluate_batch` from
`certify_surface_002.py`. It writes only remaining stripes to
`SURFACE_SERIAL_RUN_004.jsonl`. The final sorted `SURFACE_RUN_004.jsonl`
must contain every (axis,sign,stripe) in {0,1,2} x {-1,1} x {0,...,63}
exactly once. Earlier cumulative face maxima bound their individual
stripes and hence remain valid; new stripes carry their own maxima.
The merger and combiner check the raw log hashes, source input hash and
unchanged evaluation-code hash. No result from the refused parallel
operation is used; it produced zero stripe records.

First still-unpaid step in this document: completion of all six faces
and combination of their maxima with (5.2), (5.3), and (2.2).
