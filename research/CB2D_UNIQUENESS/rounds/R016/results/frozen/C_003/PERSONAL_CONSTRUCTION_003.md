# C003: a bounded original-source certificate attempt

Status: **CHECKPOINT — author-complete bounded source-event certificate;
independent reconstruction pending.**
This is the same C author, RH_MODE=RETHLAS_ONLY, TERMINAL_DUAL_TRACK.
The immutable round is 2026-10-21 01:27:25--07:27:25 UTC. This stage began
at 02:56:22 UTC. C001 and C002 are frozen. In particular the C002 proof hash is
`5d1d3771a1828c53f48a61b3091df4309b9c9f2fa2c60c09ad9a712b86532c4b`.
No independent acceptance of C002 or C003 is asserted.

## 1. Exact object, task, and separation of claims

Put b=j_(1,2), the second positive zero of J_1, and

    R_t(theta)=b-t cos(4 theta),
    x_t(theta)=R_t(theta)(cos theta,sin theta),
    Omega_t={r<R_t(theta)}.

Here the normalized k=1 and d=(1,0) mean x'=k Q^T x, with Q e_1=d.
Returning to original coordinates uses x=Q x'/k and preserves the
coefficient-one incident wave p(x')=exp(i x'_1). A source zero is unchanged
by the nonzero derivative scaling k. This does not vary physical k or d.

Throughout this report t is in I=[t0-.001,t0+.001], where
t0=1.603939303, and theta is in [.306698093-.0001,.306698093+.0001]
when a source event is tested. All these decimals denote exact rationals.

The source q_t is the ACTUAL exterior normal derivative of the total field
for the material Omega_t and this one incident plane wave. Its defining
equation, with material normal pointing into fluid, is

    A_t q_t = partial_nu p-i p,
    A_t = (1/2)I+K'_t-i V_t,
    Phi(x,y)=(i/4)H_0^(1)(|x-y|).

Both phases are retained as one complex equation. The speed
s_t=(R_t^2+(R_t')^2)^(1/2) multiplies every integration in the source variable.
The normal is (R e_r-R' e_theta)/s. No inner source or representation
coefficient is varied to control q_t.

The specified comparison matrix is EXACTLY

    J=[[-.0043806, .0148852], [.0052681, -.0896631]].

The primary desired conclusion is

    sup_rectangle |(Re q_t,Im q_t)-J(t-t0,theta-theta0)|_infinity <2e-7.   (T)

This would be a pointwise escape event only. C002's exact inner radius A(t)
is defined variationally, not by its failed finite-shell scalar root. Its
existence and geometry proof remain an author dependency being reconstructed
elsewhere. No NN-complement isolation or rank-two conclusion is supplied here.
The eta=.05 diagnostic is not spectrally locked. No matched pair, near-root,
or small complete physical response is asserted.

## 2. A continuum estimate that is available on this geometry

### Statement and dependencies

For any smooth complex density v on Gamma_t, define

    Bstar v = alpha ((1/2)I+K')v + x dot grad_Gamma(Vv)
              +(1/2-i|x|)Vv,       alpha=x dot nu.

Then

    Re integral_Gamma (Bstar v) conjugate(v) ds
          >= (1/2) min_Gamma(alpha) ||v||_L2(ds)^2.                  (2.1)

This is the smooth, two-dimensional specialization of Theorem 4.4 in
E. A. Spence, S. N. Chandler-Wilde, I. G. Graham, V. P. Smyshlyaev,
*A New Frequency-Uniform Coercive Boundary Integral Equation for Acoustic
Scattering*, CPAM 64 (2011), 1384--1415, DOI 10.1002/cpa.20378.
Primary author text: <https://people.bath.ac.uk/eas25/scom.pdf>.
Paper identifier SCWGS11; theorem_id 4.4, using Lemmas 2.4--2.5 and
equations (4.8)--(4.14); no arXiv identifier is asserted.

The paper's assumptions are a positive Lipschitz radial graph in dimension
two or three, with the outgoing Helmholtz fundamental solution, and k>0.
Its conclusion is coercivity of THIS star-combined operator, with constant
(1/2) ess inf x dot nu. It is not coercivity of A_t. Here the radial function
is analytic and strictly positive, the bounded material and connected
exterior are explicit, and k=1. The definitions, statement, proof, boundary
limit at infinity, and smooth-case qualification were read. Raw web returns
are retained. Both attempted local PDF downloads failed; no downloaded PDF
or uninspected theorem is claimed.

### Reconstruction for the densities used here

Set u=S v. It solves (Delta+1)u=0 on either side, is continuous across Gamma,
and has continuous tangential gradient. The normal jumps are

    partial_nu^- u=(1/2+K')v,
    partial_nu^+ u=(-1/2+K')v.

For r=|x|, M u=u_r-i u+u/(2r), direct differentiation gives

    div(2 Re(r conjugate(Mu) grad u)+(|u|^2-|grad u|^2)x)
       = |u_r-i u|^2+|grad u|^2-|u_r|^2.

Integrate in the material and the exterior truncated by a large circle.
At the origin one can remove a small circle and let its radius tend to zero;
u is smooth there and the flux tends to zero. At infinity the outgoing
expansion gives an O(1/r) integrated flux, hence zero in the limit.
Subtracting the two wall fluxes and using the jump formulas gives

    2 Re integral_Gamma
       [alpha K'v+x dot grad_Gamma(Vv)+(1/2-i r)Vv] conjugate(v) ds
       = integral_R2 (|u_r-i u|^2+|grad u|^2-|u_r|^2) dx >=0.

Adding (1/2) integral alpha |v|^2 proves (2.1). Smoothness suffices for this
argument. It is applied to v=q_t-qapp_t, which is smooth. Thus no unproved
claim that a small discrete residual controls a continuum inverse is used.

### Numerical constants paid by geometry

Uniformly on I, conservative rational bounds are

    5.41<R_t<8.63, |R_t'|<6.42, s_t<10.8,
    ||x_t''||<47.2, length(Gamma_t)<68,
    alpha=R_t^2/s_t>2.70.

The stronger lower radius 5.41064 follows directly from the exact b bracket.
In particular the coercivity constant is >1.35. These constants are checked
by fixed-point BigInt interval arithmetic in finite_enclosures_003.js.
They are geometric inequalities, not fitted numerical inverse norms.

## 3. From three continuum residuals to C0 source error

For any smooth approximation qapp define the FULL residuals

    rV=V qapp-p,
    rA=A qapp-(partial_nu p-i p),
    rD=partial_theta rV.

Since Vq=p and ((1/2)+K')q=partial_nu p,

    Bstar(qapp-q)
       =alpha rA+c rD+[1/2+i(alpha-R)]rV,
    c=R R'/(R^2+(R')^2),  |c|<=1/2.                              (3.1)

There is no missing pullback weight in (3.1):
x dot grad_Gamma=(R R'/s^2) partial_theta. Notice also alpha<=R, so
|1/2+i(alpha-R)|<=9.13 and alpha<8.63.

Let delta_A,delta_V,delta_D bound the complex moduli of these residuals
uniformly in t and over the ENTIRE outer wall. By (2.1),

    ||qapp-q||_L2(ds)
      <=sqrt(68)/1.35 (8.63 delta_A+9.13 delta_V+.5 delta_D).        (3.2)

To promote this to C0, a kernel estimate is needed. It is supplied next;
the promotion is not an assertion that arbitrary L2 errors are pointwise small.

### Full kernel estimate

For the shortest angular separation |h|<=pi, the chord satisfies

    r=|x(theta)-x(theta-h)| >=(2 R_min/pi)|h|>3.44|h|.

Orthogonality of x'(theta) and nu(theta), followed by Taylor's integral
remainder, gives

    |(x(theta)-x(theta-h)) dot nu(theta)|/r^2
           <=47.2 pi^2/(8*5.41^2)<2.                              (3.3)

For 0<r<=1, the convergent integer-order Bessel series give

    |Phi(r)|<=1+log^-(r),     r|H_1^(1)(r)|<2.

For clarity, one elementary estimate is |J_0|<=exp(1/4),
|J_1|<=r exp(1/4)/2, and
sum H_j (r^2/4)^j/(j!)^2 <=(r^2/4)exp(r^2/4).
For Y_1 use H_j+H_(j+1)+2 gamma<=2j+3 and
r^2|log r|<=1/(2e). These yield r|Y_1|<1.72 and r|J_1|<.65,
whose Euclidean combination is <2. They also give the displayed Phi bound.

For r>=1 let w=sqrt(r)H_n^(1)(r). Then
w''+Q_n w=0, Q_n=1-(n^2-1/4)/r^2.
For n=0 the energy E=|w'|^2+Q_0|w|^2 decreases. For n=1, E/Q_1
decreases since (E/Q_1)'=-Q_1'|w'|^2/Q_1^2. At r=1 the exact
series calculation in finite_enclosures_003.js gives |H_0|<1,|H_1|<1.
Using H_0'=-H_1 and H_1'=H_0-H_1 gives

    |H_0(r)|<=sqrt(3.5/r),    |H_1(r)|<=sqrt(10/r).

Consequently |Phi|<.5 and |K'(x,y)|<.8 when r>=1. For r<=1,
(3.3) gives |K'(x,y)|<1. Everywhere,

    |K'(x,y)-i Phi(x,y)| <=2+log^-(|x-y|).

The arclength measure is included in the next estimate:

    sup_x integral_Gamma |K'(x,y)-i Phi(x,y)|^2 ds_y
        <=10.8 [8 pi+12/3.44]<324.                                (3.4)

Indeed integral_0^1 log(1/u)du=1 and integral_0^1 log^2(1/u)du=2.
This bounds the ENTIRE kernel, including its logarithmic diagonal.

Apply the original equation A(qapp-q)=rA and Cauchy--Schwarz using (3.4).
Since 36 sqrt(68)/1.35<220, the resulting explicit estimate is

    ||qapp-q||_C0 <=1901 delta_A+2009 delta_V+110 delta_D.             (3.5)

This bound is independent of any finite inverse and remains valid at all
interior Dirichlet resonances of Omega_t. It does not assert that the shell
kernel has a prescribed dimension.

## 4. The finite approximant and a paid rectangle remainder

source_seed_N256_T7_003.json defines qapp EXACTLY: every stored twofold
coefficient denotes the exact sum of its two binary64 dyadic numbers, and

    qapp(t,theta)=sum_(l=0)^6 sum_(n=-128)^128
                   c_(l,n) T_l((t-t0)/.001) exp(i n theta).         (4.1)

The Nyquist mode is split between +/-128. Seed solves use the original
second-kind equation and actual normals/speeds. Their accuracy is not a
premise: (4.1) is a finite, independently defined smooth density whose
continuum residual is tested a posteriori. The seed is not a replacement
physical source or a finite-output surrogate.

finite_enclosures_003.js uses directed integer arithmetic with 224 fractional
bits. It converts every coefficient word to its exact dyadic value, expands
T_l into powers of z=(t-t0)/.001, and expands exp(i n(theta-theta0)) through
degree four. The exponential remainder is bounded by

    sum_(l,n) (|Re c_(l,n)|+|Im c_(l,n)|)
           (|n|*1e-4)^5 exp(|n|*1e-4)/5!.

The center phase exp(i n theta0) is enclosed by range-reduced Taylor series
with exact interval pi. After subtracting the exact rational J coefficients,
absolute coefficient sums on |z|<=1, |theta-theta0|<=1e-4 give

    |Re qapp - (J Delta)_1| <1.725e-8,
    |Im qapp - (J Delta)_2| <1.920e-8.                              (4.2)

The exact endpoints, component contributions, and series tail are in
finite_enclosures_output_003.json. This is a uniform finite-function bound,
not a nine-point interpolation inference. The same computation gives

    sum |c_(l,n)|_1 <5.816,
    sum |c_(l,n)|_1 64^l exp(.14|n|)<19.262.                        (4.3)

Here |.|_1 denotes the sum of absolute real and imaginary parts. Thus qapp
is bounded by 20 on the product of the theta strip |Im theta|<=.14 and
the z Bernstein ellipse with parameter 64.

## 5. Full logarithmic split and analytic complement

Let L(h)=log(4 sin^2(h/2)). Its mean is zero and its nonzero Fourier
coefficients are -1/|n|. In the angular source coordinate, write

    V(theta,s)=aV(theta,s)L(theta-s)+bV(theta,s),
    K'(theta,s)=aK(theta,s)L(theta-s)+bK(theta,s),

where the kernels here INCLUDE the source speed s_t(s), and

    aV=-J_0(r) s_t(s)/(4 pi),
    aK=J_1(r) ((x-y) dot nu_x) s_t(s)/(4 pi r).

In particular the principal term of -iV has the complete multiplier
-i/(2|n|), with multiplication by the ACTUAL source speed. It is not discarded
outside the finite block. The quadrature evaluates the exact convolution
against the trigonometric interpolant and bounds the unretained complement.

### No hidden diagonal singularity in the remainder

Put w=exp(i theta), v=exp(i s), Z(theta)=R_t(theta)exp(i theta), and

    D(theta,s)=(Z(theta)-Z(s))/(w-v)
      =b-(t/2)sum_(j=0)^4 w^(4-j)v^j
          +(t/2)sum_(j=0)^2 w^(-1-j)v^(-3+j).

If Dsharp is the expression with w,v replaced by w^-1,v^-1, then

    W=D Dsharp=r^2/[4 sin^2((theta-s)/2)].                          (5.1)

On real theta,s at t0, |D|>=b-t0>5.4116. On the two angle strips of
width .14 and the parameter ellipse |t-t0|<=.001(64+1/64)/2<.03201,

    |D-D_real,t0|<=4 t0(exp(.56)-1)+4*.03201 exp(.56),
    .35<|D|,|Dsharp|<19.                                          (5.2)

Also Re D_real,t0>=b-4t0>0. The perturbation is smaller than its modulus,
so analytic logarithms are obtained by this explicit homotopy. One can take
|log W|<10. The analytic speed sqrt(W(theta,theta)) has modulus between
.35 and 19. The complex Euclidean norm of x is <9.1, hence |sqrt(r^2)|<19;
the complex normal has norm <61.

For S(z)=sum_(j>=1)(-1)^j H_j(z/4)^j/(j!)^2, the regular single-layer term is

    bV/s_t(s)=-J_0(r)log W/(4 pi)
              +(log 2-gamma)J_0(r)/(2 pi)+S(r^2)/(2 pi)+i J_0(r)/4.

This is analytic even when theta=s. For K' use

    bK/s_t(s)=-d/(2 pi r^2)
       +d[(log W/(4 pi)-log 2/(2 pi))J_1(r)/r
             -SS_1(r)/(4 pi r)-i J_1(r)/(4r)],

where d=(x-y) dot nu_x and
SS_1(r)=sum_(j>=0)(-1)^j(H_j+H_(j+1)-2gamma)(r/2)^(2j+1)/(j!(j+1)!).
The apparent d/r^2 is analytic. Subtract the first divided difference tangent
term before dividing by (w-v)^2; it vanishes when dotted with nu_x.
The finite Laurent polynomials above bound its second divided difference
by 100. Using (5.2), |wv|<exp(.28), and |nu|<61 gives |d/r^2|<1e5.

The absolutely convergent series then give, throughout this complex product,

    |J_0|<2e8, |J_1/r|<1e8, |S|<2e9, |SS_1/r|<3e9,
    |aV|<4e8, |bV|<2e10, |aK|<2e11, |bK|<1e14.

Together with (4.3), these give the deliberately loose common bound M=1e18
for each residual and each split integrand needed below. For the residual
as a function of complex theta, shift the source integration contour WITH
theta, writing s=theta+u with real u. The only nonsmooth factor is then the
fixed integrable L(u); the rest is analytic. This justifies the output strip
bound without treating log(sin) as a uniformly smooth sampled function.

### Explicit tail allowances

The N-point even product rule uses

    W_N(h)=-(4 pi/N)sum_(m=1)^(N/2-1) cos(mh)/m
                  -(4 pi/N^2)cos(Nh/2).

This integrates L times the degree N/2 trigonometric interpolant exactly.
For a periodic analytic function bounded by M in a strip of width sigma,
the Fourier coefficients are <=M exp(-sigma |n|). Summing the interpolation
aliases gives a sup error <=4M exp(-sigma N/2)/(1-exp(-sigma)). Since
integral |L|<16, the logarithmic quadrature error is at most 16 times this
quantity. The smooth trapezoidal error is <=4 pi M/(exp(sigma N)-1).
Thus for sigma=.14,N=1280 the full quadrature allowance is <1e-18 per
residual component (and its modulus, with the conservative common M).

Use 1280 theta points and 24 Chebyshev-root parameter points. Let Itheta,It
be the corresponding interpolation operators. Elementary Dirichlet-kernel
and Chebyshev Lagrange bounds give ||Itheta||<=18, ||It||<=10. Splitting
the nearest interval and summing reciprocal distances gives the larger
bounds 2+2 H_640 and 2+2 H_24, respectively. Their exact rational values
are <16.079 and <9.552; the Chebyshev rule is the even subspace of the
shifted 48-point trigonometric rule. Bernstein's inequality gives
||partial_theta Itheta||<=640*18. For a direct proof, a trigonometric
polynomial of degree m satisfies the Riesz differentiation formula with
sample points theta+(2j-1)pi/(2m) and signed coefficients
(-1)^(j+1)/(4m sin^2((2j-1)pi/(4m))), j=1,...,2m.
Verification on exp(i n theta), |n|<=m, proves the formula; the sum of
absolute coefficients is m, giving the claimed derivative bound.

The direct output theta-tail bound and its derivative are obtained by summing
4M sum_(n>=640) exp(-.14 n) and 4M sum_(n>=640)n exp(-.14 n).
For t, the Chebyshev coefficient bound is 2M 64^-l; interpolation aliases
give error <=4M 64^-24/(1-1/64). Its contribution to the theta derivative is
at most 640*18 times this last bound. These are complete infinite tails.

## 6. Arithmetic audit boundary

The double-double calculation is not interval arithmetic by itself. All
reported numerical agreement is discovery until the following audit is paid.

exact_constants_003.js uses directed BigInt fixed-point arithmetic to enclose
pi by Machin's formula, log 2 by its atanh series, gamma by Euler--Maclaurin
at N=1024, and b by 180 sign bisections within the inherited second-root
bracket. For gamma the error is bounded by the absolute last retained
Bernoulli term using the periodic-Bernoulli integral remainder; the script
does not need the sharper alternating-remainder property. The twofold
constant errors are <4e-33 for pi, <1e-33 for log 2 and gamma, and <1e-30 for b.
The incorrect first typed narrow decimal b bracket failed its sign test;
the failed source and raw return are preserved and it is not a dependency.

The evaluator uses only basic binary64 arithmetic, one Newton-corrected
square root, and explicitly truncated log/trigonometric/Bessel series.
The local twofold-operation premise is stated in round_majorants_003.js:
for normalized twofold inputs, local add/multiply/divide error is bounded
by 256*2^-106 times the positive operation magnitude. Under round-to-nearest
IEEE arithmetic and absence of overflow/underflow this follows by expanding
TwoSum and Dekker's product; the bound is deliberately larger than needed.

The rational special-function recurrence pays its cumulative arithmetic
under that premise. It gives errors <1.1e-21 for J_0,J_1 and <2.9e-20 for
Y_0,Y_1, before input perturbation. The 80-term Bessel tails are <1e-80.
The log routine's reduced atanh argument has modulus <=1/3+2u, its 64-term tail
is <1e-60, and its allowed arithmetic error is 1e-26. The trigonometric
argument has modulus <3.142 after reduction; the 32-term remainder is <1e-58.

ARITHMETIC_DERIVATION_003.md completes the full-program forward-error
derivation, including geometry, close pairs, source FFT, summation, parameter
node representation and post-transform errors. full_round_budget_003.js
returns a sample error <1.24e-16, conservatively enlarged to 1e-14.
The geometry audit checks all 39,290,880 off-diagonal pairs, and the separate
angle audit checks every indexed angular difference and transform argument.
No unverified accuracy premise on host sqrt or log2 remains: their actual
outputs are checked against binary64 inequalities. The round-to-nearest
basic-arithmetic model is explicit in that note. These are AUTHOR
proof/computation claims, not independent acceptance.

Quadrature plus the conservative arithmetic sample allowance is <1.0001e-14.
The interpolation error allowances are then <=180*1.0001e-14 in function
value and <=640*180*1.0001e-14 in the theta derivative, plus the analytic
tails above. Equation (3.5) is the final continuum conversion, followed by
(4.2). The completed residual computation and exact final budget are given
below. All interval endpoints in the JSON are rational fixed-point bounds;
displayed decimal values are summaries of upper budgets, not lower bounds
on the actual numerical error.

## 7. Actual enclosure and its exact event consequence

The 24-parameter, 1280-angle bounded run completed. Exact directed sums of
the real/imaginary absolute coefficient values give the following rounded
UPPER bounds for the residual interpolants:

| Quantity | Bound |
|---|---:|
| V residual coefficient sum | 7.949e-14 |
| A residual coefficient sum | 1.370e-12 |
| theta derivative of V residual coefficient sum | 1.016e-11 |
| largest single-row coefficient sum, for the transform bootstrap | 1.370e-12 |

After adding the proved arithmetic, quadrature, interpolation and transform
allowances, the exact integer checker gives

    delta_V <1.881e-12,
    delta_A <3.171e-12,
    delta_D <1.164e-9,
    ||q-qapp||_C0 <1.378e-7.

The last inequality uses the unrounded rational endpoints in (3.5), not
the rounded values just displayed. Combining with the exact finite-function
remainder yields the primary requested enclosure:

    sup_rectangle |Re q-(J Delta)_1| <1.551e-7 <2e-7,
    sup_rectangle |Im q-(J Delta)_2| <1.570e-7 <2e-7.                (7.1)

The full rational expressions and checks are in final_enclosure_output_003.json.
The finite source equation was not declared exact: (7.1) follows only after
the continuum inverse, complete kernel, omitted-mode, parameter and
arithmetic estimates above. This is a scoped author numerical proof under
the explicitly stated arithmetic model, not independent acceptance.

The actual q_t depends continuously on (t,theta). One way to
see the needed parameter continuity is continuity of the star-combined
operator with its uniform coercivity bound, followed by the original
second-kind equation and (3.4) for C0 continuity. The exact rational inverse
of J has determinant .00031436145374 and row sums <333 and <31.
Using the unrounded endpoints in (7.1), the errors after applying J^-1
are <.00005220 in t and <.000004818 in theta. Thus J^-1(Re q,Im q) has the sign of
t-t0 on the two t faces and the sign of theta-theta0 on the two theta faces.
The rectangular degree/Poincare--Miranda argument gives an actual zero of
both real phases in the specified rectangle. No uniqueness of that zero
is needed. The determinant of J is positive, so the degree in this
parameter-location rectangle is +1. Reflection gives the partner point:
the material and p=exp(i x_1) are invariant under y to -y, hence uniqueness
of the exterior direct problem gives q_t(-theta)=q_t(theta). The reflected
rectangle has degree -1 because reflection reverses its parameter-location
orientation. This is not a global winding-jump conclusion. In particular
the symmetric pair can cancel, and separating its events under a finite
asymmetric, spectrally compensated perturbation is still unpaid.

Combining such an outer source event with C002's AUTHOR variational inner
radius would place it on a shell carrying the selected exact ND/DN pair.
That combination still needs the separate reconstruction of C002, and does
not isolate the whole NN complement. Symmetry breaking, finite real inner
compensation, complete source matching, both physical phases, and a legal
smooth endpoint remain unpaid. If a spectrum is only approximately locked,
the body/lift term f and off-root transport remain. At exact full projection
e_aug=-e_red; coefficients at fixed geometry cannot change the physical
far field. The large C002 full physical responses remain large diagnostics.

## 8. Reproducibility and current disposition

All paths are within this results directory. Run the scripts with the existing
Node executable; no installation or service is involved:

    node exact_constants_003.js
    node source_certificate_attempt_003.js seed 256 7
    node finite_enclosures_003.js
    node round_majorants_003.js
    node source_certificate_attempt_003.js residual 1280 24

The raw logs retain the execution order and failures. The exact-coefficient
definition (4.1) does not depend on rerunning a floating solve identically:
the supplied seed JSON, identified by checksum, is the object checked.
No frozen C001/C002 script with top-level writes was imported.

The arithmetic checker and package validation are also reproducible with

    node arithmetic_range_audit_003.js
    node arithmetic_angle_audit_003.js
    node full_round_budget_003.js
    node analytic_budget_003.js
    node final_enclosure_003.js
    node package_build_003.js

The single stage verdict is CHECKPOINT. U and B remain unresolved; no
certified near-root or complete general N2/X2/X0/M result is supplied. The
finite advance is the actual original-source point event (7.1), with the
selected resonant inner-wall interpretation conditional on the carried C002
author proof. First unpaid mathematical arrow: complete NN exclusion on an
event-containing box, or reconstruction of an additional crossing, before
using the selected doublet as the full kernel. This is assigned to MAIN003,
not duplicated here. After it remain a paid finite asymmetric continuation,
real inner compensation, complete source matching, and the whole physical
and geometry correction budget. Independent reconstruction of C002/C003 is
an acceptance gate; no author claim bypasses it. Stage completion is not
round completion.
