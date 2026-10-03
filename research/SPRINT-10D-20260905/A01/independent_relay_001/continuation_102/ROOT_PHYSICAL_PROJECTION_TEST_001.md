# Root exploratory check: a real normal projection can have complex zeros

AUTHOR_RESEARCH only. This is a one-wall actual physical calibration, not a
constructed double-zero state, not a tail inverse obstruction on every finite
ellipse, and not an accepted theorem or a CB/SC conclusion.

Use the actual C095 radius a and q0(lambda), normalized k=1,d=e3. Fix real
lambda=(u,chi), v=1/10 and 0<t<1. The material A=B_a is a genuine SC/CB ball.
Use the complete incident g=(1-t)q0+t p, p=exp(ix3), no controls and z=0.
The actual total field is exactly the sum of its two complete physical responses:

 U_t=(1-t)U0+t U_p,
 U_p(r,mu)=sum_(l>=0)(2l+1)i^l
   [j_l(r)-j_l(a)H_l(r)/H_l(a)]P_l(mu), r>=a.

The fixed outer sphere is NOT a zero wall for t>0 and is not asserted to be one.
All fields used are in the actual exterior, including fluid-side wall traces.

Let q_t=partial_r U_t(a,mu), and use the old source projection
 R_lambda f=Re f-(u/v)Im f on real mu, extended by coefficient reflection.
Set J_t(mu)=R_lambda[e^(-i chi)q_t(mu)]. Its auxiliary part is the constant
(1-t)gamma. The Wronskian j_l H_l'-j_l' H_l=i/a^2 gives the EXACT full plane
normal coefficients

 (partial_r U_p(a))_l= -i(2l+1)i^l/[a^2 H_l(a)].                 (1)

At fixed positive a, H_l(a)=-i(2l-1)!!a^(-l-1)(1+O(1/l)), so (1) equals
 i^l kappa_l(1+O(1/l)), kappa_l=(2l+1)a^(l-1)/(2l-1)!!>0.
Thus above the auxiliary degrees 0 and3,

 (J_t)_l=t kappa_l [c_l+o(1)],
 c_l=Re(e^(-i chi)i^l)-(u/v)Im(e^(-i chi)i^l),
 (c_0,c_1,c_2,c_3)=(c_0,c_1,-c_0,-c_1),
 c_0^2+c_1^2=1+(u/v)^2>0.                                   (2)

For at least one parity r in {0,1}, c_r is nonzero, and the Legendre
coefficients (J_t)_(2j+r) alternate strictly in sign for all sufficiently
large j. The fixed positive t does not change this conclusion.

The radial coefficient bound in (1) gives |(J_t)_l|<=C B^l/l!, after
absorbing finitely many low degrees and harmless polynomial powers into B.
The Legendre recurrence gives |P_l(z)|<=(2|z|+2)^l. Hence J_t is an entire
function with |J_t(z)|<=C exp(C'|z|), real on the whole real axis.

Suppose J_t were zero-free on C. Integrating J_t'/J_t gives an entire logarithm
G with exp(G)=J_t. Then Re G<=C0+C1|z|. An elementary disk estimate bounds
|G-G(0)| on |z|<=R by C(1+R): for completeness, subtract Re G from its upper
bound on the radius2R disk, apply the Poisson kernel bound to this nonnegative
harmonic function on radiusR, and use the analytic disk estimate for a function
with bounded real part (obtainable by the fractional map of a half-plane to a
disk). Cauchy's derivative estimate at0 and R->infinity show G^(m)(0)=0 for
m>=2. Thus J_t=C exp(c z). Reality and nonvanishing on R imply C is nonzero
real and c is real.

But Rodrigues' formula and integration by parts give, for real c,

 (exp(c mu))_l=(2l+1)c^l/(2^(l+1) l!)
                 *integral_(-1)^1 exp(c mu)(1-mu^2)^l dmu.

If c!=0, coefficients in each fixed parity all have the same sign after
multiplication by C; if c=0, all positive degrees vanish. Both contradict (2).
Therefore J_t has at least one complex zero. Every such zero is in some finite
Bernstein ellipse because these ellipses exhaust C. This does NOT locate that
ellipse or imply a zero in the small fixed ellipse of C095's legitimate local
construction. For sufficiently small t, J_t still stays close to gamma on each
previously fixed permitted ellipse, as the old local proof states.

## Exact relevance and remaining gap

This is an actual full-response countertest to the inference that real-phase
independence or an entire source makes the particular old one-real-component
projection denominator globally nonzero at all angular widths. It can coexist
with a quantitative L2 two-phase lower bound. It does not defeat a controlled
fixed-width exact tail solver, prove degeneration on an actual double-zero
branch, or produce a new such branch. Those arrows remain unproved.

Old inputs used: the explicit auxiliary seed, full plane exterior series,
Wronskian and fixed-radius radial estimate (C095/C101). The added step is the
all-degree alternating-sign/entire-logarithm zero test. No floating or interval
computation, new source, missing wall or claim of literature-first novelty.
