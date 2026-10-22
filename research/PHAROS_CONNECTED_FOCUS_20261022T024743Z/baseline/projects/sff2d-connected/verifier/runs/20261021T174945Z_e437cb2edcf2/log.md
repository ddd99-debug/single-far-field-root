started_at_utc: 2026-10-21T17:49:45.447129+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15f95-5c38-7660-93d2-9c6b88d1b30e
--------
user
Run_id: 20261021T174945Z_e437cb2edcf2. Statement: Fix k>0 and a unit vector d in R^2, and let e be its counterclockwise
quarter-turn. Set epsilon=1/1000. For real theta write

    C=cos(theta), Y=sin(theta),
    n(theta)=-C d+Y e, t(theta)=Y d+C e,
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},
    I=[-pi/2,pi/2].

Here a prime denotes theta differentiation. Fix
0<delta<min(1/192,3epsilon/32), and let B_j be the bounded interiors of
these support curves. Choose once any sequence provided by
fact_id 459d8bd60c5aab79, at these fixed k,d,epsilon,delta. In its notation,
K=K_m>0 for integers m>=m_0, L=K/k, E_K=log(2+K)/K, and
C_*>0,m_0 are fixed constants. The root sequence satisfies
|K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)),
so K_m tends to infinity. The actual obstacles are

    A_+=Ls_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K| <= C_* E_K.

The rotation R_omega is counterclockwise. The selected sequence, including
all its roots and its value of delta, is fixed before every S below.
It has strict nesting and exact zero-weight matrix balance by that fact.

Let U_j=exp(ik d.x)+s_j be the independently solved sound-soft total
field in the complete exterior G_j=R^2\closure(A_j), satisfying
(Delta+k^2)U_j=0 there, with zero trace on the whole boundary and
s_j satisfying the outgoing two-dimensional Sommerfeld condition. The normal nu_j points from the obstacle
into its exterior. Define

    q_j=partial_(nu_j) U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
                   exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    D_K(sigma,a)=Pi_+(sigma,a)-Pi_-(sigma,a),
    J_j(sigma,a)=integral_I
                   exp(2sigma a.X_j)(a.n) C^2 rho_j dtheta,
    DeltaJ=J_+-J_-.

Here a is a unit vector, sigma,tau>=0, ds is positive arclength,
and matrix inequalities are inequalities of real quadratic forms.
The real identity matrix is I_2; ||.|| denotes its operator norm.
Define the continuous scalar function

    M_delta(sigma,a)=2 DeltaJ(sigma,a)/sigma, sigma>0,
    M_delta(0,a)=2 partial_sigma DeltaJ(0,a).

The following conclusions form one compact-weight diagnosis of this
fixed parameterized family.

1. For every finite S>0,

    sup_(0<=sigma<=S, |a|=1)
       ||D_K(sigma,a)/sigma-M_delta(sigma,a)I_2|| -> 0.       (A)

   At sigma=0 the quotient D_K(sigma,a)/sigma means
   partial_sigma D_K(0,a), its continuous extension. In particular,
   there exist c_S>0 and a threshold such that every sufficiently large
   selected K satisfies
   P_+(sigma/L,a)-P_-(sigma/L,a)>=c_S k^2 L sigma I_2
   simultaneously for 0<sigma<=S and every unit a, if and only if

    min_([0,S] x S^1) M_delta > 0.                          (B)

2. If the already fixed delta satisfies

    0<delta<=epsilon/40000,

   then (B) holds for every finite S. One may take

    c_S=(21 pi epsilon/25600) exp(-4S)                       (C)

   in the actual estimate

    P_+(sigma/L,a)-P_-(sigma/L,a)
          >=c_S k^2 L sigma I_2,
    0<sigma<=S, |a|=1,

   for all sufficiently large selected K. The choice of delta and of
   the sequence does not depend on S. The bound on delta is sufficient;
   it is not claimed to be sharp.

3. At the allowed fixed value delta=9/100000, put

    sigma_0=sqrt(226), a_0=(15d-e)/sqrt(226).

   The complete signed model satisfies the strict enclosure

    -574/10^9 < sigma_0 DeltaJ(sigma_0,a_0) < -572/10^9.      (D)

   Consequently, for every already chosen 459d sequence at this delta,
   and all sufficiently large selected K,

    P_+(sigma_0/L,a_0)-P_-(sigma_0/L,a_0)
               <=-(1/20000000) k^2 L I_2.                  (E)

   Thus the requested compact-weight assertion fails for S=16 for
   this allowed member of the same family, despite all four exact real
   zero-weight rows. This refutes an assertion covering every delta
   permitted by 459d; it does not refute the small-delta conclusion 2.

No sign classification is asserted for all the delta values between the
explicit sufficient range in 2 and the witness in 3. No assertion about
a single actual member at all positive weights, or the original
single-plane-wave uniqueness problem, follows from this result.
. Proof:
The direct predecessors are fact_id 459d8bd60c5aab79 and fact_id
0535d8ff0f63926f, including the fixed-body source estimates established
inside their accepted proofs. Fact_id 459d8bd60c5aab79 supplies the exact
sequence, its zero rows, its similarity bounds, and the uniform
demodulated-current estimates in its Sections B--C. Section 4 of
fact_id 0535d8ff0f63926f establishes compact-weight C1 transfer for fixed
reference bodies and compact similarities; its S-dependent choice of
bodies is not imported. The complete transfer is supplied again below
for the present fixed sequence. All new model, tensor and certificate
calculations are internal to this proof; no unverified finding is used
as a predecessor and no new external result is imported.

### 1. The complete actual current gives uniform C1 convergence

In laboratory normal angle put

    Y_(K,+)(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_(K,-)(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)=s_K rho_+(theta+phi_K),
    rho_(K,-)=rho_-(theta+psi_K).

Then Y_(K,j)'=rho_(K,j)t and the physical normal at LY_(K,j) is n.
The finite-jet convergence in native 459d gives Y_(K,j)->X_j and
rho_(K,j)->rho_j, uniformly with every fixed number of derivatives.

Define the actual demodulated envelope by

    q_j(LY_(K,j)(theta))/k
       =exp(iK d.Y_(K,j)(theta)) V_(K,j)(theta).             (1)

This is an identity in the original coefficient-one physical phase;
neither field is independently rephased. The fixed-body result in the
accepted proof of native 459d, Sections B--C, and exact similarity
covariance give

    V_(K,j)=V_0+O(K^(-1/3)),
    V_0(theta)=2i min(d.n(theta),0)=-2i C 1_I(theta),
    ||V_(K,j)||_infinity <=C,                               (2)

uniformly on the complete boundary for both bodies. On the fixed
reference bodies the relevant frequencies are K and s_K K and the
incident directions are the corresponding inverse rotations of d;
these lie in the compact parameter sets of the native estimates.
Thus (2) does not assume arbitrary shape-uniform high-frequency theory.
In particular it retains both glancing regions and the entire shadow.

For a real symmetric matrix B put

    chi(B)=B_11-B_22+2i B_12.

For Q(w)=(Re w,Im w)^T one has
tr(Q(w)Q(w)^T)=|w|^2 and chi(Q(w)Q(w)^T)=w^2. Therefore the exact trace
and anisotropy of Pi_j are

    tr Pi_j = integral exp(2sigma a.Y_(K,j))(a.n)
                         |V_(K,j)|^2 rho_(K,j) dtheta,
    chi(Pi_j) = integral exp(2sigma a.Y_(K,j))(a.n)
         exp(2iK d.Y_(K,j)) V_(K,j)^2 rho_(K,j) dtheta.     (3)

Both integrals are over the complete normal-angle circle. A sigma
derivative multiplies each integrand by 2a.Y_(K,j). On [0,S] x S^1
this factor, all weights, and their first theta derivatives are
uniformly bounded. Equation (2) gives O_S(K^(-1/3)) errors, also after
one sigma derivative, when |V_(K,j)|^2 is replaced by 4C^2 1_I and
V_(K,j)^2 by -4C^2 1_I. The estimate is absolute over the complete
wall and uses the signed a.n without changing its sign or removing it.

The resulting trace is 4J_(K,j), where J_(K,j) uses Y_(K,j),rho_(K,j)
instead of X_j,rho_j. It tends to 4J_j in C1 with respect to sigma,
uniformly in a, by the stated geometric convergence.

The remaining anisotropy is an oscillatory integral over I. Its phase
is 2K d.Y_(K,j), whose theta derivative is

    2K rho_(K,j) sin(theta).

The radii have fixed positive lower bounds. Remove a smooth interval
of width O(eta) around theta=0. The removed integral is O_S(eta),
including one sigma derivative. On its complement the phase derivative
has magnitude at least c_eta K. Integration by parts bounds the
remaining integral by C_(eta,S)/K. The amplitude and its first theta
derivative are uniformly bounded for fixed eta; the factor C^2 makes
the endpoint terms at +/-pi/2 vanish. Thus first K->infinity and then
eta->0 give uniform convergence to zero. The same proof applies to
the sigma derivative because its additional factor has bounded first
theta derivative. There is no shadow stationary-point term: the
replacement error on the shadow was already included in (2)--(3),
and the replaced leading amplitude is zero there.

The trace and chi determine a real symmetric matrix through

    B=(1/2) [[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

We have proved, uniformly on [0,S] x S^1,

    Pi_j ->2J_j I_2,
    partial_sigma Pi_j ->2 partial_sigma J_j I_2.          (4)

This proves actual two-phase control, not merely trace convergence.

For completeness the model zero row vanishes exactly. Differentiation
of the supports gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta).

The integrals of C^3,C^5,C^7,C^9 over I are respectively
4/3,16/15,32/35,256/315. They give integral_I C^3 f_h=0;
integral_I Y C^2 f_h=0 by parity. The longitudinal integral for f_p
vanishes by parity; its transverse integral is

    5(8/15)-28(16/105)-63(-8/315)=0.

Consequently DeltaJ(0,a)=0 for every a. The actual identity
D_K(0,a)=0 is the exact four-row balance in native 459d. Subtract
these two zero rows and use the fundamental theorem of calculus:

    D_K(sigma,a)/sigma - M_delta(sigma,a) I_2
      = integral_0^1 [partial_sigma D_K(u sigma,a)
                  -2 partial_sigma DeltaJ(u sigma,a)I_2] du.   (5)

The uniform convergence of the derivatives in (4) proves (A), including
sigma=0. If the minimum in (B) is positive, use half of it for c_S
once the error in (A) is smaller than that half. Conversely, a fixed
positive c_S in the actual inequalities passes to the limit in (A),
and continuity at zero gives M_delta>=c_S on the compact set. This
proves (B). A pointwise o(1) estimate at positive sigma alone would
not prove (5).

### 2. A fixed sufficiently small delta pays all compact intervals

The following calculation is internal to this proof. For a smooth support
deformation v with integral_I C^2 n(v+v'')dtheta=0, define

    f_v=v+v'',
    A_v(theta)=integral_(-pi/2)^theta C(u)^2 n(u) f_v(u) du,
    V_v=v n+v' t,
    T_v=C^2 sym(n V_v^T)-sym(A_v t^T),
    sym(B)=(B+B^T)/2.

The zero force variation means A_v vanishes at both endpoints. In the
moving orthonormal basis (n,t) the entries are

    (T_v)_nn=C^2 v,
    (T_v)_nt=(C^2 v'-A_v.n)/2,
    (T_v)_tt=-A_v.t.                                      (6)

For h the explicit primitives, with x,y denoting d,e components, are

    (A_h)_x=Y C^4(1-C^2)(63C^2+2)/8,
    (A_h)_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Differentiating using C'=-Y,Y'=C gives A_h'=C^2 n f_h, and the
endpoint values are zero. Substitution into (6) gives

    (T_h)_nn=C^2 h,
    (T_h)_nt=Y C^3(189C^4-341C^2+20)/120,
    (T_h)_tt=C^4(10+183C^2-135C^4)/120.                    (7)

Let D=diag(C,C^2) in this basis for theta in the interior of I.
The normalized matrix B_h=D^(-1)T_hD^(-1) extends continuously to
both endpoints. Its determinant is Q(C^2)/14400, where

    Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5
        =sum_(j=0)^5 binomial(5,j)b_j u^j(1-u)^(5-j),
    (b_0,...,b_5)=(800,8000,2769/10,108051/10,94632/5,18676).

The last equality is a polynomial identity obtained by expanding the
six displayed terms. All its coefficients in the Bernstein basis are
positive and that basis sums to one. Thus det B_h>=2769/144000.
Its first diagonal entry h is at least one, so B_h is positive definite.
Its trace is at most

    (1+89/24)+(10+183)/120=379/60<7.

For its two positive eigenvalues, the smaller is the determinant divided
by the larger; the larger is at most the trace. Consequently

    B_h >=(1/400)I_2.                                    (8)

For p, use p=(32/15)Y C^3(27C^2-20) and u=C^2. Exact primitives are

    (A_p)_x=-(32/5)C^5(8-40u+35u^2),
    (A_p)_y=-32Y^3 C^4(7u-2).

They vanish at both endpoints and differentiate to C^2 n f_p.
Define B_p=D^(-1)T_pD^(-1) on the interior of I, continuously extended
to the endpoints. Equation (6) gives its complete matrix:

    (B_p)_nn=p,
    (B_p)_nt=(32/15)C(21u^2-37u+15),
    (B_p)_tt=(32/5)Y C(5u-2).                             (9)

Here |p|<=16/3. The quadratic 21u^2-37u+15 has minimum -109/84
at u=37/42 and maximum 15 on [0,1], so its absolute value is at
most 15. Also |YC|<=1/2 and |5u-2|<=3. Thus the absolute row sums
of B_p are bounded by 16/3+32 and 48/5+32, both smaller than 42.
Symmetry implies ||B_p||<=42.

For v=epsilon h-delta p, linearity of (6), (8), and (9) shows that
when delta<=epsilon/40000,

    D^(-1)T_vD^(-1)
       >=(epsilon/400-42delta)I_2
       >=(epsilon/800)I_2.                               (10)

Interpolate supports by H_r=H_-+r v, 0<=r<=1, and set
X_r=H_r n+H_r't, rho_r=H_r+H_r''. The crude bounds
|f_h|<=931/4 and |f_p|<=96 give rho_r>=3/4. The bounds
|h|<5, |h'|<27, |p|<6, |p'|<22, together with the allowed
epsilon,delta, give |X_r|<2. These inequalities hold by convex
combination for the whole interpolation.

Define J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.
Differentiate J_r with respect to r. The derivative of its radius
contribution is (a.n)C^2 f_v=a.A_v'. Integrating that contribution
by parts has zero endpoint terms, and X_r'=rho_r t. The complete
identity is

    DeltaJ(sigma,a)/sigma
       =2 integral_0^1 integral_I
          exp(2sigma a.X_r)rho_r a^T T_v a dtheta dr.       (11)

It extends to sigma=0 through its right side. No positive or negative
signed-pressure term has been dropped. Direct expansion and parity give

    integral_I [C^2(a.n)^2+C^4(a.t)^2] dtheta
       =(7pi/16)|a|^2.                                   (12)

Indeed the d coefficient is 2 integral C^4-integral C^6,
the e coefficient is integral C^2-integral C^4+integral C^6,
and the cross term is odd. The three even integrals are
pi/2,3pi/8,5pi/16. Using (10)--(12), rho_r>=3/4 and
exp(2sigma a.X_r)>=exp(-4S), gives

    DeltaJ(sigma,a)/sigma
       >=(21pi epsilon/25600) exp(-4S),
       0<=sigma<=S, |a|=1.                               (13)

Apply (A) with an error smaller than half of the lower bound on
M_delta=2DeltaJ/sigma. The resulting actual inequality has exactly
the c_S in (C). This proves conclusion 2 on the same selected sequence.

### 3. A negative complete signed model inside the stated delta range

Now fix delta=9/100000. This is strictly between zero and
3epsilon/32=3/32000 and is smaller than 1/192. We do not move it
as S or K changes. Put b=15d-e=sigma_0 a_0. Then

    sigma_0 DeltaJ(sigma_0,a_0)
       =integral_I (b.n)C^2
          [exp(2b.X_+)rho_+-exp(2b.X_-)rho_-] dtheta.      (14)

This is the full signed integral, including both illumination endpoints.
The factor b.n=-15C-Y changes sign on the illuminated arc. Keeping
that change of sign is essential to the witness.

The following is an exact rational-arithmetic enclosure of (14) with
an analytic error bound, rather than numerical sampling. It is stated
in enough detail to check the finite calculation without a scattering
solver, a numerical derivative, or a quadrature library.

Use z=tan(theta/2), so -1<=z<=1 and

    C(z)=(1-z^2)/(1+z^2), Y(z)=2z/(1+z^2),
    dtheta=2 dz/(1+z^2).

Use the following rational polynomials, with u=C^2:

    h=1+(89/24)u^2-(81/40)u^3,
    h'=-Y[(89/6)C^3-(243/20)C^5],
    p=(32/15)YC^3(27u-20),
    p'=(32/15)u(162u^2-215u+60),
    f_h=1+(89/2)u-(931/8)u^2+(567/8)u^3,
    f_p=-32YC(8-56u+63u^2).

Set H_+=1+h/1000, H_-=1+9p/100000 and use the corresponding
H_j', rho_+=1+f_h/1000, rho_-=1+9f_p/100000. In d,e coordinates set

    x_j=-H_j C+H_j'Y, y_j=H_jY+H_j'C,
    calQ_j(z)=2(15x_j-y_j),
    calA_j(z)=(-15C-Y) C^2 rho_j 2/(1+z^2),
    calF_j(z)=calA_j(z) exp(calQ_j(z)).                    (15)

These are auxiliary scalar functions for the integral certificate;
calQ_j is an exponent, not a physical boundary current.
Then (14)=integral_(-1)^1(calF_+-calF_-) dz.

#### Analytic truncation bound

For every real m in [-1,1], consider |z-m|<=1/32. Writing w=z-m,

    |1+z^2| >=(1+m^2)(1-1/32-1/1024)
               =(991/1024)(1+m^2).

The derivatives with respect to z are dC/dz=-4z/(1+z^2)^2 and
dY/dz=2(1-z^2)/(1+z^2)^2; their absolute values are below 5 on the disk.
Consequently |C|,|Y|<=37/32<6/5 there. Substitution into the
six polynomials in (15) gives

    |h|<15, |h'|<68, |p|<261, |p'|<2168,
    |f_h|<519, |f_p|<10105.                              (16)

These bounds use the triangle inequality term by term; for example
|p'| is at most
(32/15)(36/25)[162(36/25)^2+215(36/25)+60]<2168.

At real m, -30C(m)-2Y(m)<=2. Its real part on the disk is at most
2+(30+2)5/32=7. The outer support correction changes this exponent
by less than (192/5)(15+68)/1000<4. The inner correction changes
it by less than (192/5)(9/100000)(261+2168)<9. Thus

    Re calQ_j(z)<16.

Both radii in (15) have modulus less than 2 by (16), and

    |calA_j| <=(96/5)(36/25)2(2048/991)<128.

It follows from exp(1)<3 that each calF_j is analytic on this disk and

    |calF_j|<128*3^16<2^34.                               (17)

Divide [-1,1] into 256 equal cells. Their midpoints are
m_l=(2l+1-256)/256, 0<=l<256, and their half-width is h_0=1/256.
Let T_(j,l) be the Taylor polynomial of calF_j at m_l of degree 24.
By Cauchy's coefficient estimate, (17), and h_0/(1/32)=1/8,

    |calF_j(z)-T_(j,l)(z)|
       <=2^34 (1/8)^25/(1-1/8)

on that real cell. Integrating over all cells and both signs gives

    | integral_(-1)^1(calF_+-calF_-)
        -sum_l integral_cell(T_(+,l)-T_(-,l)) |
       <=(32/7)2^(-41)<2^(-38)<1/10^11.                  (18)

#### The finite Taylor calculation

The entire integer procedure is reproduced in the appendix. The
following recurrences specify its mathematical content.

At a midpoint m use the local variable s=z-m. For the coefficients
v_n of (1+(m+s)^2)^(-1), set

    v_0=1/(1+m^2),
    v_n=-(2m v_(n-1)+v_(n-2))/(1+m^2), n>=1,
    v_(-1)=0.

Then C=2v-1, Y=2(m+s)v. Polynomial convolution gives the coefficients
A_n and q_n of calA_j and calQ_j in (15) through degree 24. For the
coefficients e_n of exp(calQ_j(m+s)-q_0), use

    e_0=1,
    e_n=(1/n)sum_(r=1)^n r q_r e_(n-r), 1<=n<=24.

Put g_n=sum_(r=0)^n A_r e_(n-r). The integral of the Taylor polynomial
is exactly

    exp(q_0) sum_(0<=n<=24, n even)
                    2g_n/[(n+1)256^(n+1)].               (19)

Every arithmetic operation in the appendix rounds outwards to the
dyadic grid with denominator 2^256. Integer addition, subtraction,
multiplication and division specify these intervals exactly. To enclose
exp(q_0), compute the degree-32 Taylor polynomial at q_0/128 and
add the interval [-2^(-150),2^(-150)], then square seven times.
At the real midpoint the base exponent has absolute value at most 32,
and (16) bounds either support correction by less than 9. Thus
|q_0|<41<64. The code also checks that its enclosing interval lies
inside (-64,64). For |x|<=1/2 the exponential Taylor
remainder is at most 2(1/2)^33/33!<2^(-150), since 33!>2^122.
Thus the exponential enclosure and every subsequent interval operation
are rigorous. Positivity of all denominators used is explicit in the
recurrences. The program includes no floating-point arithmetic.

The resulting total interval for the sum in (19), outer minus inner,
has the following integer endpoints over the common denominator 2^256:

    lower = -66349562655016870159960659572863081332231284136172755280932823897101325,
    upper = -66349562655016870159960659572863081332213695407632539520557432057933790.

Multiplication by 10^12 and comparison with integer multiples of 2^256
give the simpler enclosure

    -573007/10^12 <= sum_l integral_cell(T_(+,l)-T_(-,l))
                              <= -573005/10^12.           (20)

The recurrences, outward-rounding rules, rational parameters, truncation
degree, cell count, and endpoint integers specify the finite check
itself. Its role is to enclose one integral, not to infer a universal
sign from sampled values. Combining (18) and (20) yields (D).

### 4. Actual-source consequence and precise scope

At this fixed sigma_0,a_0, equation (4) yields

    D_K(sigma_0,a_0) -> 2 DeltaJ(sigma_0,a_0) I_2.

Since sqrt(226)<16, (D) gives

    2 DeltaJ(sigma_0,a_0)<-2(572/10^9)/16<-1/20000000.

The inequality is strict, so operator-norm convergence gives (E) for
all sufficiently large selected K. This includes both real phases:
the entire anisotropy tends to zero, and the limiting scalar is
strictly negative. The rotations, scales, zero rows, complete actual
currents, and root sequence are exactly those of native 459d. In
particular no altered physical phase, artificial density, omitted
shadow term, or root selection depending on S is involved.

For S=16, sigma_0 lies in (0,S); the negative definite matrix (E)
precludes the requested positive lower bound. This is an obstruction
to the assertion under its full allowed delta range, not a failure of
the C1 transfer. For the sufficiently small fixed delta range of
conclusion 2, the same transfer proves the desired lower bound.

The original inverse-scattering uniqueness problem, comparison over all
weights, and comparisons outside compact sigma intervals remain
unresolved by this theorem. The intermediate delta range is also not
classified here. Both the sufficient positive range and the negative
witness concern delta fixed before the sequence and before every S.

## Appendix: complete exact-arithmetic procedure for (20)

The complete exact-arithmetic procedure follows. Its original execution
was through pharos compute in the default tier; this adoption does not
repeat that computation. The proof of its analytic tail is (16)--(18);
that tail is not a numerical estimate. The final integer comparisons
in the code are the checks reported in (20).

```python
"""Exact dyadic Taylor certificate for one signed model integral.

All arithmetic is integer arithmetic with outward rounding.  No floating
point values, quadrature nodes, numerical derivatives, or external packages
are used.  The analytic Taylor-tail bound is proved in the accompanying text.
"""
from dataclasses import dataclass

BITS = 256
UNIT = 1 << BITS
DEG = 24
CELLS = 256

def ceildiv(a,b):
    return -((-a)//b)

@dataclass(frozen=True)
class IV:
    lo: int
    hi: int

    @staticmethod
    def q(p,q=1):
        assert q > 0
        return IV((p*UNIT)//q,ceildiv(p*UNIT,q))

    def __add__(self,other):
        return IV(self.lo+other.lo,self.hi+other.hi)

    def __neg__(self):
        return IV(-self.hi,-self.lo)

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        p=(self.lo*other.lo,self.lo*other.hi,
           self.hi*other.lo,self.hi*other.hi)
        return IV(min(p)//UNIT,ceildiv(max(p),UNIT))

    def __truediv__(self,other):
        assert other.lo>0
        p=((self.lo,other.lo),(self.lo,other.hi),
           (self.hi,other.lo),(self.hi,other.hi))
        return IV(min(a*UNIT//b for a,b in p),
                  max(ceildiv(a*UNIT,b) for a,b in p))

ZERO=IV.q(0)
ONE=IV.q(1)
def const(q):
    return [q]+[ZERO]*DEG

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def sub(a,b):
    return add(a,neg(b))

def scale(a,p,q=1):
    c=IV.q(p,q)
    return [c*x for x in a]

def mul(a,b):
    return [sum((a[j]*b[n-j] for j in range(n+1)),ZERO)
            for n in range(DEG+1)]

def exp_scalar(x):
    # |x| < 64; hence |x/128| < 1/2.
    assert x.lo > -64*UNIT and x.hi < 64*UNIT
    z=x/IV.q(128)
    term=ONE
    total=ONE
    for j in range(1,33):
        term=term*z/IV.q(j)
        total=total+term
    err=1 << (BITS-150)
    total=IV(total.lo-err,total.hi+err)
    assert total.lo>0
    for _ in range(7):
        total=total*total
    return total

def exp_jet(q):
    out=[ONE]
    for n in range(1,DEG+1):
        v=sum((IV.q(j)*q[j]*out[n-j] for j in range(1,n+1)),ZERO)
        out.append(v/IV.q(n))
    return out

def local_jets(m):
    d0=ONE+m*m
    d1=IV.q(2)*m
    inv=[ONE/d0]
    for n in range(1,DEG+1):
        t=d1*inv[n-1]
        if n>=2:
            t=t+inv[n-2]
        inv.append((-t)/d0)
    c=sub(scale(inv,2),const(ONE))
    z=const(m)
    z[1]=ONE
    y=scale(mul(z,inv),2)
    u=mul(c,c); u2=mul(u,u); u3=mul(u2,u)
    c3=mul(c,u); c5=mul(c,u2)
    h=add(const(ONE),sub(scale(u2,89,24),scale(u3,81,40)))
    hp=neg(mul(y,sub(scale(c3,89,6),scale(c5,243,20))))
    p=scale(mul(mul(y,c3),sub(scale(u,27),const(IV.q(20)))),32,15)
    pp=scale(mul(u,add(sub(scale(u2,162),scale(u,215)),const(IV.q(60)))),32,15)
    fh=add(add(const(ONE),scale(u,89,2)),sub(scale(u3,567,8),scale(u2,931,8)))
    fp=scale(mul(mul(y,c),add(sub(const(IV.q(8)),scale(u,56)),scale(u2,63))),-32)
    return inv,c,y,u,h,hp,p,pp,fh,fp

def local_integral(jets,outer):
    inv,c,y,u,h,hp,p,pp,fh,fp=jets
    if outer:
        H=add(const(ONE),scale(h,1,1000))
        Hp=scale(hp,1,1000)
        rho=add(const(ONE),scale(fh,1,1000))
    else:
        H=add(const(ONE),scale(p,9,100000))
        Hp=scale(pp,9,100000)
        rho=add(const(ONE),scale(fp,9,100000))
    x=add(neg(mul(H,c)),mul(Hp,y))
    yy=add(mul(H,y),mul(Hp,c))
    q=scale(sub(scale(x,15),yy),2)
    amp=mul(mul(sub(scale(c,-15),y),u),mul(rho,scale(inv,2)))
    fj=mul(amp,exp_jet(q))
    integ=ZERO
    for n in range(0,DEG+1,2):
        integ=integ+fj[n]*IV.q(2,(n+1)*CELLS**(n+1))
    return exp_scalar(q[0])*integ

total=ZERO
for j in range(CELLS):
    midpoint=IV.q(2*j+1-CELLS,CELLS)
    jets=local_jets(midpoint)
    total=total+local_integral(jets,True)-local_integral(jets,False)

# A short rational enclosure of the polynomial integrals, prior to the
# analytic tail. The printed assertions are part of the written certificate.
lower=IV.q(-573007,10**12)
upper=IV.q(-573005,10**12)
assert total.lo >= lower.hi
assert total.hi <= upper.lo
print('EXACT_INTEGER_CERTIFICATE_PASS')
print('Taylor_polynomial_sum in [-573007/10^12, -573005/10^12]')
print('sum_lower_numerator=',total.lo)
print('sum_upper_numerator=',total.hi)
print('common_denominator=2^256')
print('analytic_total_tail < 2^-38 < 1/10^11')
print('complete_signed_integral in (-574/10^9, -572/10^9)')
```


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T174945Z_e437cb2edcf2/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts, and review the proof without executing its computation. I’ll write the verdict to the specified JSON path.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../fact_graph/facts/459d8bd60c5aab79.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)

### B. The exact external current input and its scope

Only two fixed planar bodies are used. For a fixed smooth strictly
convex body B with everywhere positive curvature, let (q_B(κ,α,x))
be the actual outgoing Dirichlet total-field normal derivative for
the coefficient-one plane wave (e^{i\kappa\alpha\cdot x}), and put

    V_B(κ,α,x)=κ^(-1) exp(-iκα·x) q_B(κ,α,x).

The source result used is Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), in its incidence-direction-explicit form; the
published source is *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*,
Numer. Math. 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
Theorem 2.1 and Corollary 2.1. Its global planar extension and illuminated
normalization are read in Domínguez--Graham--Smyshlyaev, *A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering*, Numer. Math. 106 (2007), 471--510, DOI
10.1007/s00211-007-0071-4, Theorem 5.1, Corollary 5.3, and the full proof
on pp.493--498, in particular (5.13)--(5.15).

The complete portion used, in the preceding normalization, is the following
conservative form of the planar expansion. For nonnegative integers P,Q,m,
and κ>=1,

    V_B = Σ_(p=0)^P Σ_(q=0)^Q
        κ^(-1/3-2p/3-q) b_pq(α,x) Ψ^(p)(κ^(1/3)Z(α,x))
        + R_PQ,
    |∂_s^m R_PQ| <= C_PQm (1+κ)^[-μ_PQ+m/3],
    μ_PQ=min{2(P+1)/3,Q+1}.                              (11)

Here s is arclength on the fixed B. Constants are uniform in α and x;
the coefficients are smooth on this compact parameter set. This is the
normalized remainder in DGS07 Corollary 5.3 (5.7)--(5.8). ER06 Theorem
2.1 retains α explicitly in b_pq, Z and the current remainder, with
constants independent of α. Its stronger printed remainder is not needed
here. ER09 Theorem 2.1, Corollary 2.1 and Remark 2.1 give a published
symbol formulation consistent with the weaker bound (11).

The planar global extension in DGS07 is a matching construction, not
an extra shape theorem. On the illuminated overlap it imposes (5.15),
beginning with d_0=a_0 b_00 Z and d_0=2iα·ν, and then uses smooth
cutoffs. On a fixed body the overlaps can be chosen in normal angle
relative to α. They stay a fixed distance from glancing, so Z stays
bounded away from zero there; compactness of α in S^1 bounds the
smooth coefficients and the divisions in that matching construction.
In deep shadow any smooth continuation of the coefficients is allowed,
since the exact current and the Airy terms have arbitrary algebraic
decay on compact shadow subsets. These are the incidence-uniform
fixed-body estimates stated by ER06, read with the published planar
extension and the positive-curvature assumption of ER09.

The function Z has simple
zeros at the two glancing points, is positive on α·ν<0 and negative
on α·ν>0. The entire function Ψ has a differentiable asymptotic
expansion (a_0 z+a_1z^{-2}+a_2z^{-5}+\cdots) at positive infinity,
with (a_0\ne0), and decays faster than any power with its derivatives
at negative infinity. The exact leading illuminated coefficient is
2iα·ν. Thus (a_0b_{00}Z=2i\alpha\cdot\nu) on the illuminated
side. On fixed compact illuminated subsets the expansion is a classical
inverse-κ expansion with all fixed arclength derivatives, starting with
2iα·ν. On fixed compact shadow subsets it is smaller than every
power of κ, again with all fixed arclength derivatives.

The preprint discusses a simple integral equation away from its interior
resonances. That is not a physical hypothesis here: ER09 pp.277--278
defines the actual exterior field and provides the combined-field
equation (2.6); the asymptotic source comes from the exterior Dirichlet
construction. The outward normal, incident coefficient and dimension
therefore agree with those in the statement for every positive κ.

No assertion of uniformity over changing shapes is imported. Rotations
and scales are reduced exactly to α and κ on B_+ or B_-.
No exponentially relative shadow remainder, source-distance limit or
shape derivative of a remainder is used.

### C. Integrated force error is smaller than the uniform current error

Let (V_0=2i\min(\alpha\cdot\nu,0)), and let (r(x)) be arclength
distance to the nearer glancing point on the fixed body. The simple
zeros of Z and its smooth dependence on α imply, in fixed glancing
charts, (|Z|\asymp r) uniformly in α. Off these charts both distances
are bounded below. The positive-end expansion of Ψ and its negative
decay give, for real z,

    |Ψ(z)-a_0 max(z,0)| <= C(1+|z|)^(-2).

Take P=1,Q=0 in the already normalized formula (11). It reads

    V_B=κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
         +κ^(-1)b_10 Ψ'(κ^(1/3)Z)+R_10,
    |∂_s^m R_10|<=C_m κ^(-1+m/3).

The p=1 term is O(κ^(-1)) because Ψ' is bounded on the real axis;
the retained remainder is also O(κ^(-1)). No O(κ^(-4/3)) remainder
is needed. Subtracting the leading illuminated term a_0b_00 Z and
using the displayed bound on Ψ gives

    |V_B-V_0| <= C[κ^(-1)
          + κ^(-1/3)(1+κ^(1/3)r)^(-2)].                 (12)

This also follows from DGS07 by retaining its p=1 term; it does not
mistake that paper's coarser P=Q=0 remainder for an O(κ^(-1)) bound.

On either side of glancing (|V_0|\le Cr). With (R=V_B-V_0),

    ||V_B|^2-|V_0|^2| <= 2|V_0||R|+|R|^2.

The κ^(-1) contribution integrates to O(κ^(-1)). The only logarithmic
term is bounded by a constant times

    κ^(-1/3) ∫_0^c r(1+κ^(1/3)r)^(-2) dr
      =κ^(-1) ∫_0^(cκ^(1/3)) u(1+u)^(-2) du
      <= C log(2+κ)/κ.

The square term integrates to O(κ^(-1)), since

    κ^(-2/3) ∫_0^c(1+κ^(1/3)r)^(-4)dr <= Cκ^(-1).

It follows that

    ∫_(∂B) ||V_B|^2-4 min(α·ν,0)^2| ds
       <= C log(2+κ)/κ.                                (13)

In particular multiplication by either bounded component of ν preserves
this error. These are trace-pressure errors; they contain no discarded
real-phase oscillatory term, because tr(QQ^T)=|q|^2 exactly.

### D. Complex backscatter, including its phase and remainder

The same expansion gives

    ||V_B||_∞+||∂_s V_B||_∞ <= C,
    ||∂_s^2 V_B||_∞ <= Cκ^(1/3).                      (14)

For example twice differentiating κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
gives terms bounded by C, C, and Cκ^(1/3), using
|Ψ(z)|<=C(1+|z|), |Ψ'(z)|<=C and |Ψ''(z)|<=C.
The p=1 term and R_10 have smaller second-derivative bounds. The
zero and first derivatives are bounded by C. Smooth bounded changes
between arclength and normal angle preserve these estimates.

Let F_B(v;α,κ) denote the far field at observation direction v for the
actual total field on B at frequency κ and incident direction α.
The outgoing kernel is Φ_κ(y,x)=(i/4)H_0^(1)(κ|y-x|).
Its large-|y| expansion is

    Φ_κ(rv,x)=c_κ r^(-1/2) exp(iκr) exp(-iκv·x)+O(r^(-3/2)).

Green's formula for the exterior total field, with zero boundary trace
and the material-to-fluid normal, gives the scattered field
minus the single-layer potential of q_B. Thus the exact
two-dimensional far-field representation, in the convention
(F=\lim_{r\to\infty}\sqrt r e^{-i\kappa r}s(r\theta)), is

    F_B(-α;α,κ)
      =-c_κ κ ∫_(∂B) exp(2iκα·x)V_B ds,
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

## intuition
The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

exec
/bin/bash -lc 'cat ../fact_graph/facts/0535d8ff0f63926f.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0535d8ff0f63926f
problem_id: sff2d-connected
author: max
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2006, "cited_for": "Full boundary-current expansion with alpha explicitly retained in b_pq(alpha,x), Z(alpha,x), R_PQ(K,alpha,x), with constants C_PQ_gamma. This supplies direction-uniform bounds on each of two fixed positive-curvature planar obstacles; no shape-family uniformity is used.", "local_path": "workers/max/downloads/ecevit-reitich-2006.pdf", "paper_id": "MPI-MiS-preprint-137-2006", "sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "theorem_id": "Theorem 2.1; equation (2.12)", "url": "https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "cited_for": "Published physical-source definition, all-positive-wavenumber interpretation independent of invertibility of simple integral equation, global corrected Kirchhoff expansion, and leading illuminated coefficient 2i alpha dot nu. Only the single-obstacle m=0 case is used.", "local_path": "workers/max/downloads/ecevit-reitich-2009.pdf", "paper_id": "doi:10.1007/s00211-009-0249-z", "sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "theorem_id": "Theorem 2.1, Corollary 2.1, Theorem 3.3 equation (3.43); sections 2.1-2.2", "url": "https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "cited_for": "Read planar global extension proof and symbol definitions; verifies total-field normal derivative, positive-curvature hypotheses, piecewise illuminated/shadow coefficient, and first arclength-derivative bound. Backscatter magnitude is derived in the present proof from the full source rather than cited separately.", "local_path": "workers/max/downloads/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "doi:10.1007/s00211-007-0071-4", "sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "theorem_id": "Section 5, Theorem 5.1, Corollary 5.3 and proof, Theorem 5.4; equations (5.1)-(5.16)", "url": "https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf"}]
---

## statement
Fix k>0, a unit vector d in R^2, and a real number S>0. For a nonempty bounded
connected open obstacle j with C-infinity one-sided embedded connected complete
boundary and connected complete exterior G_j=R^2\closure(j), let
U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: it solves
(Delta+k^2)U_j=0 in G_j, has zero boundary value on the entire boundary, and
s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition.
Every obstacle uses the same original k,d and incident coefficient one. Let
nu_j point from j into G_j, put q_j=partial_nu_j U_j and
Q_j=(Re q_j,Im q_j)^T, and define the real symmetric matrix

P_j(tau,a)=integral_boundary(j) exp(2tau a.x)(a.nu_j)Q_jQ_j^T ds

for tau>=0 and unit a in R^2. Write A>=B for symmetric matrices when
b^T(A-B)b>=0 for all real vectors b, and let I_2 be the 2 by 2 identity matrix.

There exist constants L_0>0 and c>0 such that for every real L>=L_0 there are
C-infinity strictly convex obstacles D_L,Omega_L with everywhere positive
curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,a)=P_D_L(0,a) for every unit a,

and, simultaneously for every unit a and every 0<tau<=S/L,

P_Omega_L(tau,a)-P_D_L(tau,a) >= c k^2 L^2 tau I_2.       (T)

In particular all positive-weight pressure tests in this entire rescaled
interval are strictly positive in every real phase, and every first
pressure-moment matrix

K_L(a)=integral_boundary(Omega_L) (a.x)(a.nu_Omega_L)Q_Omega_L Q_Omega_L^T ds
       -integral_boundary(D_L) (a.x)(a.nu_D_L)Q_D_L Q_D_L^T ds

is positive definite. No equality or inequality of the complete far fields
is asserted. The constants, reference bodies and resulting families may depend
on S. The conclusion does not cover tau>S/L, or a parameter S that grows with L.

## proof
The only native predecessor used is fact_id f6548348a72fbee7, specifically its
exact equivalence between zero-weight matrix equality and equality of complex
backscatter and of the two real radiation-momentum components. All new
geometric and high-frequency arguments are supplied here. The construction
method of fact 20f9e688b3a33c06 is background, not an extra assumed lemma.

First take d=e_1=(1,0). A fixed spatial rotation at the end covers every d.

### 1. A force-preserving convex deformation with strictly positive model pressure

For theta in R put

n(theta)=(-cos(theta),sin(theta)), t(theta)=(sin(theta),cos(theta)),
h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
f(theta)=h(theta)+h''(theta),
epsilon=1/1000.

Here primes mean theta derivatives; t is a unit tangent, not a weight. Write
C=cos(theta), Y=sin(theta) in the polynomial calculations in this section.
Direct differentiation gives

f=1+(89/2)C^2-(931/8)C^4+(567/8)C^6
 =(1-C^2)(1+(91/2)C^2-(567/8)C^4).                        (G1)

For 0<=r<=epsilon define a support function H_r=1+r h and a curve

X_r=H_r n+H_r' t=n+r(h n+h' t),
rho_r=H_r+H_r''=1+r f.

The parameter r describes the deformation. Since
h=1+C^4(89/24-(81/40)C^2)>=1,
and |f|<=1+89/2+931/8+567/8=931/4, one has
rho_r>=1-931/4000>0. Also X_r'=rho_r t. Both H_r and rho_r are smooth and
pi-periodic. For a fixed theta_0,

d/dtheta [n(theta_0).(X_r(theta)-X_r(theta_0))]
 =-rho_r(theta) sin(theta-theta_0).

The support difference strictly decreases for theta_0<theta<theta_0+pi and
then strictly increases to zero at theta_0+2pi. Thus every tangent is a strict
supporting line. The curve is a closed embedded strictly convex curve with
outward normal n and radius of curvature rho_r. Denote its bounded interior by
B_r. Its support function is H_r, so it contains the closed unit disk when
r>0, with support gap at least r. In particular B_epsilon contains the disk
of radius 1+epsilon. It is symmetric about both coordinate axes.

Use I=[-pi/2,pi/2], which parametrizes the illuminated boundary n.e_1<0.
The geometric force components and front radius are

g_r=integral_I rho_r C^3 dtheta=4/3,
ell_r=integral_I rho_r Y C^2 dtheta=0,
rho_r(0)=1,
W_r=integral_I rho_r C dtheta=2(1+r).                     (G2)

For the first equality, the integrals of C^3,C^5,C^7,C^9 over I are
4/3,16/15,32/35,256/315. Substitution in (G1) gives integral_I f C^3=0.
The second equality is oddness. The third follows from f(0)=0. For the last,
the same substitution uses integral_I C=2 and gives integral_I f C=2.

For real sigma and unit a define the scalar geometric pressure

J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.

We prove the stronger model statement

J_epsilon(sigma,a)-J_0(sigma,a)>0 for every sigma>0 and unit a.  (G3)

This statement concerns the explicitly defined model integrals; it is not
being substituted for an actual scattering source.

Define a vector A(theta)=(A_x,A_y) on I by

A_x=Y C^4(1-C^2)(63C^2+2)/8,
A_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Using C'=-Y, Y'=C and Y^2=1-C^2, differentiating these polynomials gives
A_x'=-C^3 f and A_y'=Y C^2 f. Hence A'=C^2 n f, and A vanishes at both
endpoints of I. Put v=h n+h' t and define the symmetric spatial matrix

T(theta)=C^2 sym(n v^T)-sym(A t^T), sym(M)=(M+M^T)/2.

In the orthonormal basis (n,t), its three independent entries are

T_nn=C^2 h,
T_nt=Y C^3(189C^4-341C^2+20)/120,
T_tt=C^4(10+183C^2-135C^4)/120.                           (G4)

For example A.n=Y(A_y-C A_x/Y), A.t=Y A_x+C A_y, and
T_nt=(C^2 h'-A.n)/2, which give the displayed formulas by substitution;
the formula for A_x contains Y as a factor so no division at Y=0 is needed.
Their determinant is

det T=C^6 Q(C^2)/14400,
Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5.

An exact positivity certificate on 0<=u<=1 is the Bernstein expansion

Q(u)=sum_(j=0)^5 binomial(5,j) b_j u^j(1-u)^(5-j),
(b_0,b_1,b_2,b_3,b_4,b_5)
 =(800,8000,2769/10,108051/10,94632/5,18676).              (G5)

Expanding the six terms produces the displayed coefficients of Q. Each b_j
is positive, the six Bernstein basis functions are nonnegative and sum to
one. Thus Q>0 on [0,1]. Since h>=1, (G4)-(G5) show that T is positive
definite for -pi/2<theta<pi/2 and vanishes at the two endpoints.

For a real vector lambda let
F_r(lambda)=integral_I exp(lambda.X_r) rho_r C^2 n dtheta.
Differentiate in r, contract with lambda, use A'=C^2 n f, and integrate the
A' term by parts. The endpoint terms vanish, and X_r'=rho_r t. The result is

partial_r [lambda.F_r(lambda)]
 =integral_I exp(lambda.X_r) rho_r
       [(lambda.n)C^2(lambda.v)-(lambda.A)(lambda.t)]dtheta
 =integral_I exp(lambda.X_r) rho_r lambda^T T lambda dtheta. (G6)

Every integrand in the last line is positive in the interior when lambda is
nonzero. Taking lambda=2sigma a, integrating r from 0 to epsilon, and using
lambda.F_r(lambda)=2sigma J_r(sigma,a) gives

[J_epsilon(sigma,a)-J_0(sigma,a)]/sigma
 =2 integral_0^epsilon integral_I
       exp(2sigma a.X_r) rho_r a^T T a dtheta dr.          (G7)

This holds for sigma!=0 and extends continuously to sigma=0 by its right
side. That right side is strictly positive for every real sigma and every
unit a. In particular, for the given S>0 its minimum over
0<=sigma<=S and |a|=1 is a number m_S>0. Compactness applies because the
integrands are continuous on the compact integration and parameter sets.

### 2. Two fixed reference bodies and a nondegenerate balance map

Set B_+=B_epsilon. For a small number delta>0 define a second radius function

rho_-(theta)=1+delta[sin(2theta)-(7/2)sin(4theta)].

It is positive when (9/2)delta<1. Define its centered curve by

X_-(0)=-(1/2) integral_0^pi rho_-(theta)t(theta)dtheta,
X_-(theta)=X_-(0)+integral_0^theta rho_-(u)t(u)du,

and call its bounded interior B_-. Pi-periodicity gives
X_-(theta+pi)=-X_-(theta). The supporting-line derivative used for B_r
shows that B_- is smooth and strictly convex with radius rho_- and outward
normal n. The initial-point difference from the unit circle is at most
(9pi/4)delta<9delta. The integrated difference over [0,pi] is at most
(9pi/2)delta<18delta. Central symmetry therefore gives

sup_theta |X_-(theta)-n(theta)|<27delta.                  (G8)

Its geometric observables satisfy

g_-=4/3, ell_-=0, W_-=2, rho_-(0)=1, rho_-'(0)=-12delta. (G9)

For g and W the perturbations are odd on I. For ell use the exact integrals
integral_I sin(theta)cos(theta)^2 sin(2theta)dtheta=8/15 and
integral_I sin(theta)cos(theta)^2 sin(4theta)dtheta=16/105;
their combination with coefficient -7/2 is zero.

Let J_-(sigma,a) be the same geometric pressure integral as J_r, using
X_-,rho_-. At sigma=0, J_-(0,a)=J_0(0,a) because their two force components
coincide. The quotient

[J_-(sigma,a)-J_0(sigma,a)]/sigma
 =integral_0^1 partial_sigma[J_-(u sigma,a)-J_0(u sigma,a)]du

extends to sigma=0. The positions and radii converge uniformly as delta->0,
so its right side tends to zero uniformly over 0<=sigma<=S and |a|=1.
Choose and fix delta>0 so small that (9/2)delta<1,
27delta<epsilon/4, and the absolute value of this quotient is at most m_S/2.
The two reference bodies are now fixed, and (G7) gives

[J_+(sigma,a)-J_-(sigma,a)]/sigma >= m_S/2                (G10)

on the whole compact parameter set, with its continuous value at sigma=0.
Also closure(B_-) lies in the disk of radius 1+epsilon/4, while B_+ contains
the disk of radius 1+epsilon.

For a counterclockwise rotation R_phi the radius in laboratory angle theta
is rho(theta+phi). If g(phi),ell(phi),W(phi) denote its three integrals,
integration by parts, with zero endpoint terms, gives

g'(phi)=3ell(phi), ell'(phi)=2W(phi)-3g(phi).              (G11)

Together (G2),(G9),(G11) will make the exact physical balance possible.

### 3. Analytic input and its required uniformity

Let B be a fixed bounded C-infinity strictly convex planar obstacle whose
curvature is everywhere positive. For wavenumber K>0 and incident direction
alpha in S^1, let q_B(K,alpha,x) be the actual total-field normal derivative for
incident wave exp(iK alpha.x), and put

V_B(K,alpha,x)=K^(-1)exp(-iK alpha.x)q_B(K,alpha,x).

The high-frequency input needed is the following parameter-uniform version of
the corrected Kirchhoff expansion, in arclength s on boundary(B):

(H1) V_B=2i min(alpha.nu,0)+O(K^(-1/3)) uniformly in (alpha,x).

(H2) V_B and partial_s V_B are uniformly bounded for K>=1.

(H3) On alpha.nu<=-eta, for each fixed eta>0, V_B=2i alpha.nu+O(K^(-1))
with all fixed numbers of s derivatives, uniformly in alpha. On
alpha.nu>=eta it is O(K^(-N)) with all fixed numbers of s derivatives for every
N>0, uniformly in alpha.

Here is the precise external input and the derivation of (H1)-(H3). Use the
parameter-explicit statement of Ecevit-Reitich, 'Analysis of multiple scattering
iterations for high-frequency scattering problems. I: The two-dimensional case',
MPI preprint 137/2006, Theorem 2.1, equation (2.12), pp.4-5 [ER06]. Its published
version is Numer. Math. 114 (2009), 271-354, DOI 10.1007/s00211-009-0249-z [ER09].
The corresponding published statements are Theorem 2.1 and Corollary 2.1,
pp.280-282; the physical source and incident wave are defined by (2.3),(2.5),
(2.7). The planar global extension is proved in full in
Dominguez-Graham-Smyshlyaev, 'A hybrid numerical-asymptotic boundary integral
method for high-frequency acoustic scattering', Numer. Math. 106 (2007),
471-510, DOI 10.1007/s00211-007-0071-4, Section 5, Theorem 5.1 and Corollary 5.3,
pp.493-498 [DGS07]. These source sections and the DGS proof have been read.

In our notation the complete portion of ER06 Theorem 2.1 used is: for each
fixed smooth convex obstacle B and integers P,Q>=0, there are smooth functions
b_pq(alpha,x), a smooth real function Z(alpha,x), and a universal smooth
function Psi such that, for K>=1, alpha in S^1 and x on boundary(B),

K V_B(K,alpha,x)
 =sum_(p=0)^P sum_(q=0)^Q
       K^(2/3-2p/3-q)b_pq(alpha,x)Psi^(p)(K^(1/3)Z(alpha,x))
       +R_PQ(K,alpha,x),                                  (1.1)

|partial_s^m R_PQ(K,alpha,x)|
 <=C_PQm (1+K)^(-min(2P/3,Q+1/3)+m/3), m=0,1,2,... .       (1.2)

The constants do not depend on K, alpha or x. Z is positive on the illuminated
set alpha.nu<0, negative on the shadow set alpha.nu>0, and vanishes precisely
to first order on alpha.nu=0. Psi is entire, has an expansion
Psi(t)~sum_(j>=0)c_j t^(1-3j) as t tends to +infinity with c_0 nonzero, and
is rapidly decreasing with all derivatives as t tends to -infinity. The
positive-end expansion may be differentiated term by term. The statement is
written in ER06 with all three arguments (K,alpha,x) and constants C_P,Q,gamma;
we use this explicit parameter form, not an inference of uniformity from
pointwise convergence. The required positive curvature is imposed on our
bodies. ER09 Theorem 2.1 and DGS07 Theorem 5.1 impose this condition explicitly.

For clarity on what is contained in the cited result: the asymptotic expansion
is an expansion in the symbol class S^mu_(2/3,1/3). This means that each
arclength derivative raises the allowed K power by 1/3, each K derivative
lowers it by 2/3, and truncating the expansion at arbitrarily high order gives
a remainder of arbitrarily low order. Near tangency its coefficients come from
the Airy/Fock integral and the diffractive exterior Dirichlet-to-Neumann
parametrix. DGS07 Corollary 5.3 extends this expansion over the entire planar
boundary: match the classical illuminated expansion with the Airy expansion on
their overlap by a smooth partition of unity, then use rapid decay in the deep
shadow. In that proof (5.13)-(5.15) the leading illuminated coefficient is
exactly 2i alpha.nu. Equivalently ER09 Theorem 3.3, (3.43), proves
V_B=2i alpha.nu+O(K^(-1)) on compact illuminated subsets. Both formulations
describe the total-field normal derivative, with outward obstacle normal and
incident coefficient one, so there is no conversion of a layer density or an
incident amplitude here.

From the expansion of Psi, the functions Psi(t)-c_0 max(t,0) and Psi'(t)
are bounded on the entire real line. Set P=Q=0 in (1.1). Its remainder divided
by K is O(K^(-1)), uniformly, and its first arclength derivative is
O(K^(-2/3)). The leading term after division by K is
K^(-1/3)b_00 Psi(K^(1/3)Z). Its limit on the illuminated set is c_0 b_00 Z.
The leading illuminated coefficient just identified therefore gives the exact
identity c_0 b_00 Z=2i alpha.nu there. This identity, the sign of Z, and the
bounded difference of Psi from its piecewise linear leading term prove (H1).
Differentiating the leading term once in s gives

K^(-1/3)(partial_s b_00)Psi(K^(1/3)Z)
       +b_00 Psi'(K^(1/3)Z)partial_s Z,

which is uniformly bounded because b_00,Z and their derivatives are smooth
on the compact parameter set S^1 times boundary(B). This proves (H2).
For (H3), on alpha.nu<=-eta the continuous positive Z has a positive minimum;
expand Psi and its derivatives there to arbitrary order in (1.1), and choose
P,Q sufficiently large in (1.2). The result is a classical expansion in
integer inverse powers of K starting with 2i alpha.nu, with uniform
arclength-derivative remainders. On alpha.nu>=eta, Z has a negative maximum,
and rapid decay of Psi and arbitrary remainder order give the shadow estimate.

ER06 used a nonresonant integral equation in its exposition. This does not
restrict the physical assertion being imported: ER09 pp.277-278 defines the
source by the exterior PDE, supplies the combined-field equation (2.6), and
explicitly states that the asymptotic derivations do not depend on invertibility
of the simple integral equation. The expansion comes from the exterior
Dirichlet-to-Neumann construction, as explained in the DGS proof, and is valid
for the physical source at all positive real K. There is consequently no
nonresonance restriction in (H1)-(H3).

The underlying Melrose-Taylor result is 'Near peak scattering and the corrected
Kirchhoff approximation for a convex obstacle', Advances in Math. 55 (1985),
242-315, DOI 10.1016/0001-8708(85)90093-3, Theorem 9.27. Its original PDF could
not be retrieved. We import the explicitly stated planar forms and the global
extension proof in ER06/ER09/DGS07 above, not an uninspected original statement.
Taylor's author notes 'Diffraction Effects in the Scattering of Waves', Section
5, give a supporting oscillatory Neumann-operator derivation with the direction
variable retained; their displayed ambient dimension is three and that display
is not used as a planar theorem.

### 4. Uniform pressure limits, including one weight derivative

For a fixed reference body B, scales s in a compact positive interval and
rotations R, exact scaling gives

q_(LsRB)(LsRx)=k V_B(kLs,R^(-1)e_1,x)
                         exp(ikLs(R^(-1)e_1).x).

Define J_(sRB)(sigma,a) by the integral over its illuminated boundary of
exp(2sigma a.y)(a.nu)(e_1.nu)^2. The high-frequency estimates in Section 3
give, uniformly in all these parameters, |a|=1 and 0<=sigma<=S,

P_(LsRB)(sigma/L,a)/(k^2 L) -> 2 J_(sRB)(sigma,a) I_2.     (H4)

The convergence also holds after one sigma derivative. To justify both
claims explicitly, the error in V_B from its leading illuminated value is
uniformly O((kLs)^(-1/3)), and V_B is uniformly bounded. Each quadratic
product of real and imaginary parts therefore differs uniformly by o(1)
from the product for 2i min(alpha.nu,0)exp(i kLs alpha.x). The latter
product is 2 min(alpha.nu,0)^2 I_2 plus a matrix whose entries are real or
imaginary parts of this squared coefficient times exp(2ikLs alpha.x).
For the oscillatory part, remove arclength neighborhoods of fixed small
normal-angle width about the front and back stationary points. Their
contribution is bounded by a constant times this width, uniformly in the
parameters. On the complement the phase derivative is bounded away from
zero, and integration by parts makes the remaining integral O(1/L).
The illuminated coefficient is C^1 and piecewise smooth, with both it and
its first derivative zero at each illumination endpoint, so that splitting
there introduces no boundary term. Compactness and positive curvature make
the bounds uniform in alpha. Taking L to infinity and then the removed
width to zero proves (H4). A sigma derivative inserts the bounded factor
2a.y in every integral. Its first arclength derivative is also uniformly
bounded on this compact parameter set, so the same argument proves the
asserted uniform derivative convergence.

In the far-field normalization
F_B(theta;alpha,K)=lim_(r->infinity) sqrt(r)exp(-iKr)s_B(r theta), the full
outgoing single-layer representation is

F_B(-alpha;alpha,K)=-c_K K integral_boundary(B)
                  exp(2iK alpha.x)V_B(K,alpha,x)ds,
c_K=exp(i pi/4)/sqrt(8pi K).

The front stationary point x_f is unique and its phase alpha.x has second
arclength derivative 1/rho_f, where rho_f is its radius of curvature. On a
cutoff about this point, (H3) and one-dimensional stationary phase give

integral exp(2iK alpha.x)V_B ds
 =-2i exp(2iK alpha.x_f+i pi/4)sqrt(pi rho_f/K)+o(K^(-1/2)).

The back stationary point contributes O(K^(-N)) for every N by (H3). On the
rest, one integration by parts and (H2) give O(K^(-1)). Smooth positive
curvature and the direction-uniform estimates permit all cutoffs and bounds
to be chosen uniformly in alpha. Thus

|F_B(-alpha;alpha,K)|^2 ->rho_f(alpha)/2.                 (H5)

Scaling and rotation give
F_(LsRB)(theta;e_1,k)=sqrt(Ls)F_B(R^(-1)theta;R^(-1)e_1,kLs).

### 5. Exact physical zero rows

For z=(s,phi,psi) near z_0=(1,0,0), use the two actual obstacles
Ls R_phi B_+ and L R_psi B_-. Define a real three-component map G_L by

G_L,1=-tr[P_(LsR_phiB_+)(0,e_1)-P_(LR_psiB_-)(0,e_1)]/(4k^2 L),
G_L,2= tr[P_(LsR_phiB_+)(0,e_2)-P_(LR_psiB_-)(0,e_2)]/(4k^2 L),
G_L,3=2[|F_(LsR_phiB_+)(-e_1)|^2-|F_(LR_psiB_-)(-e_1)|^2]/L.

By (H4)-(H5) these maps converge uniformly on a fixed compact parameter
neighborhood to

G(s,phi,psi)=(s g_+(phi)-g_-(psi),
             s ell_+(phi)-ell_-(psi),
             s rho_+(phi)-rho_-(psi)).

The maps G_L are continuous. One can see the required continuity entirely
on the two fixed boundaries after scaling and rotation. For fixed positive
frequency K the combined potential D_K-iK S_K gives the boundary operator
(1/2)I+K_K-iK S_K on a smooth-boundary trace space. Here S_K is the
single-layer operator, D_K the double-layer potential, and K_K its boundary
operator for (i/4)H_0^(1)(K|x-y|). This operator is Fredholm of index zero.
If its homogeneous Dirichlet equation holds, exterior outgoing uniqueness
makes the exterior field zero. The jump relations give a homogeneous
interior impedance condition; its imaginary Green identity makes its
boundary trace zero. Its normal trace then vanishes, and Cauchy uniqueness
gives zero interior field. The potential jump is the density, so the density
is zero. Consequently the boundary operator is invertible at every real
K>0, including interior Dirichlet resonances. Its kernels and the incident
trace depend continuously on K and incidence direction as operators on the
fixed trace spaces. Continuity of inversion and of the layer trace maps
therefore gives continuity of the actual q,F and G_L.

The geometric identities give G(z_0)=0 and

DG(z_0)=[[4/3,0,0],[0,4epsilon,0],[1,0,12delta]],
det DG(z_0)=64epsilon delta>0.                           (H6)

By the finite-dimensional inverse function theorem take a local inverse
Phi of G, defined on a closed ball |w|<=r_0 centered at zero, with Phi(0)=z_0.
The continuous map w -> w-G_L(Phi(w)) has supremum norm tending to zero
uniformly on that ball. For sufficiently large L it maps the ball to itself.
Brouwer's fixed-point theorem supplies a fixed point w_L. Then
G_L(Phi(w_L))=0 and |w_L| tends to zero. Write
(s_L,phi_L,psi_L)=Phi(w_L); these parameters tend to (1,0,0).

The exact two trace pressures and the exact squared backscatter moduli now
coincide. By (H5) the common backscatter modulus is nonzero for large L.
If B is translated by v e_1, substitution in the forward problem gives

U_(B+ve_1)(x)=exp(ikv)U_B(x-ve_1),
q_(B+ve_1)(x+ve_1)=exp(ikv)q_B(x),
F_(B+ve_1)(theta)=exp(ikv(1-theta.e_1))F_B(theta).

Choose v_L in [-pi/(2k),pi/(2k)] so that translation of the outer obstacle
aligns the two complex backscatter values. Moduli of far fields, and hence
the radiation-momentum vectors, are unchanged. Define

D_L=L R_psi_L B_-,
Omega_L=Ls_L R_phi_L B_++v_L e_1.

The disk containments after (G10), s_L->1 and boundedness of v_L prove
closure(D_L) is contained in Omega_L for all sufficiently large L.
They have positive curvature, connected boundaries and connected exteriors.
Fact f6548348a72fbee7 applies to the exact force traces and the exact complex
backscatter. It yields P_Omega_L(0,a)=P_D_L(0,a) for every unit a, in the
original common coefficient-one phase convention.

### 6. Positivity down to arbitrarily small positive weights

Let
A_L(sigma,a)=[P_Omega_L(sigma/L,a)-P_D_L(sigma/L,a)]/(k^2 L).
By (H4), the convergence of the three parameters, and the uniform weight
derivative convergence, before translation this expression and its sigma
derivative converge uniformly on [0,S] times S^1 to

2[J_+(sigma,a)-J_-(sigma,a)] I_2.

Translation of the outer obstacle multiplies its pressure by
exp(2sigma v_L(a.e_1)/L) and conjugates its real phase matrix by the
orthogonal rotation induced by exp(ikv_L). The exponential multiplier tends
uniformly to one and its sigma derivative tends uniformly to zero. The
leading matrix and its sigma derivative in (H4) are scalar multiples of I_2,
so conjugation preserves these limits even if v_L does not converge.
Thus the claimed C^1 convergence in sigma holds also for A_L.

Both A_L(0,a) and the limiting difference at sigma=0 are exactly zero. The
fundamental theorem of calculus consequently gives the stronger uniform
quotient convergence

A_L(sigma,a)/sigma
 =integral_0^1 partial_sigma A_L(u sigma,a)du
 -> 2[J_+(sigma,a)-J_-(sigma,a)]/sigma I_2,                (H7)

including the continuous values at sigma=0. By (G10) the smaller eigenvalue
of the limiting matrix is at least m_S. Increase L_0 so that the operator
norm error in (H7) is less than m_S/2 for every L>=L_0. Then
A_L(sigma,a)>= (m_S/2)sigma I_2 for 0<sigma<=S and every a.
Setting sigma=L tau gives (T) with c=m_S/2.

The defining boundary integrals are differentiable at tau=0 on compact smooth
walls, with derivative 2K_L(a). Taking the limit of (T)/(2tau) gives
K_L(a)>=(c/2)k^2 L^2 I_2, proving its strict positive definiteness.

Finally rotate both obstacles by a fixed orthogonal rotation taking e_1 to d.
The incident coefficient stays one, and all directions a are carried
bijectively to all directions. This proves the statement for general d.

### Scope

The all-weight model identity (G7) is an internal construction tool. Only
uniform convergence on each fixed compact sigma interval was proved for the
physical fields. Neither the pointwise positivity of T nor that compact
convergence justifies sending S to infinity with L. No equality of full far
fields has been imposed or sought. This theorem supplies exact actual-source
zero rows with positive first moments and a continuum of positive finite
weights, but does not settle the universal pressure-separation question.

Exploratory symbolic computation suggested the matrix factorization in (G4).
The proof relies on the displayed polynomial identities and the exact
Bernstein certificate (G5), not on a floating quadrature or a rerun of code.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "sed -n '370,620p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.

exec
/bin/bash -lc 'cat ../fact_graph/facts/0535d8ff0f63926f.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0535d8ff0f63926f
problem_id: sff2d-connected
author: max
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2006, "cited_for": "Full boundary-current expansion with alpha explicitly retained in b_pq(alpha,x), Z(alpha,x), R_PQ(K,alpha,x), with constants C_PQ_gamma. This supplies direction-uniform bounds on each of two fixed positive-curvature planar obstacles; no shape-family uniformity is used.", "local_path": "workers/max/downloads/ecevit-reitich-2006.pdf", "paper_id": "MPI-MiS-preprint-137-2006", "sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "theorem_id": "Theorem 2.1; equation (2.12)", "url": "https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "cited_for": "Published physical-source definition, all-positive-wavenumber interpretation independent of invertibility of simple integral equation, global corrected Kirchhoff expansion, and leading illuminated coefficient 2i alpha dot nu. Only the single-obstacle m=0 case is used.", "local_path": "workers/max/downloads/ecevit-reitich-2009.pdf", "paper_id": "doi:10.1007/s00211-009-0249-z", "sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "theorem_id": "Theorem 2.1, Corollary 2.1, Theorem 3.3 equation (3.43); sections 2.1-2.2", "url": "https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "cited_for": "Read planar global extension proof and symbol definitions; verifies total-field normal derivative, positive-curvature hypotheses, piecewise illuminated/shadow coefficient, and first arclength-derivative bound. Backscatter magnitude is derived in the present proof from the full source rather than cited separately.", "local_path": "workers/max/downloads/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "doi:10.1007/s00211-007-0071-4", "sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "theorem_id": "Section 5, Theorem 5.1, Corollary 5.3 and proof, Theorem 5.4; equations (5.1)-(5.16)", "url": "https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf"}]
---

## statement
Fix k>0, a unit vector d in R^2, and a real number S>0. For a nonempty bounded
connected open obstacle j with C-infinity one-sided embedded connected complete
boundary and connected complete exterior G_j=R^2\closure(j), let
U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: it solves
(Delta+k^2)U_j=0 in G_j, has zero boundary value on the entire boundary, and
s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition.
Every obstacle uses the same original k,d and incident coefficient one. Let
nu_j point from j into G_j, put q_j=partial_nu_j U_j and
Q_j=(Re q_j,Im q_j)^T, and define the real symmetric matrix

P_j(tau,a)=integral_boundary(j) exp(2tau a.x)(a.nu_j)Q_jQ_j^T ds

for tau>=0 and unit a in R^2. Write A>=B for symmetric matrices when
b^T(A-B)b>=0 for all real vectors b, and let I_2 be the 2 by 2 identity matrix.

There exist constants L_0>0 and c>0 such that for every real L>=L_0 there are
C-infinity strictly convex obstacles D_L,Omega_L with everywhere positive
curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,a)=P_D_L(0,a) for every unit a,

and, simultaneously for every unit a and every 0<tau<=S/L,

P_Omega_L(tau,a)-P_D_L(tau,a) >= c k^2 L^2 tau I_2.       (T)

In particular all positive-weight pressure tests in this entire rescaled
interval are strictly positive in every real phase, and every first
pressure-moment matrix

K_L(a)=integral_boundary(Omega_L) (a.x)(a.nu_Omega_L)Q_Omega_L Q_Omega_L^T ds
       -integral_boundary(D_L) (a.x)(a.nu_D_L)Q_D_L Q_D_L^T ds

is positive definite. No equality or inequality of the complete far fields
is asserted. The constants, reference bodies and resulting families may depend
on S. The conclusion does not cover tau>S/L, or a parameter S that grows with L.

## proof
The only native predecessor used is fact_id f6548348a72fbee7, specifically its
exact equivalence between zero-weight matrix equality and equality of complex
backscatter and of the two real radiation-momentum components. All new
geometric and high-frequency arguments are supplied here. The construction
method of fact 20f9e688b3a33c06 is background, not an extra assumed lemma.

First take d=e_1=(1,0). A fixed spatial rotation at the end covers every d.

### 1. A force-preserving convex deformation with strictly positive model pressure

For theta in R put

n(theta)=(-cos(theta),sin(theta)), t(theta)=(sin(theta),cos(theta)),
h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
f(theta)=h(theta)+h''(theta),
epsilon=1/1000.

Here primes mean theta derivatives; t is a unit tangent, not a weight. Write
C=cos(theta), Y=sin(theta) in the polynomial calculations in this section.
Direct differentiation gives

f=1+(89/2)C^2-(931/8)C^4+(567/8)C^6
 =(1-C^2)(1+(91/2)C^2-(567/8)C^4).                        (G1)

For 0<=r<=epsilon define a support function H_r=1+r h and a curve

X_r=H_r n+H_r' t=n+r(h n+h' t),
rho_r=H_r+H_r''=1+r f.

The parameter r describes the deformation. Since
h=1+C^4(89/24-(81/40)C^2)>=1,
and |f|<=1+89/2+931/8+567/8=931/4, one has
rho_r>=1-931/4000>0. Also X_r'=rho_r t. Both H_r and rho_r are smooth and
pi-periodic. For a fixed theta_0,

d/dtheta [n(theta_0).(X_r(theta)-X_r(theta_0))]
 =-rho_r(theta) sin(theta-theta_0).

The support difference strictly decreases for theta_0<theta<theta_0+pi and
then strictly increases to zero at theta_0+2pi. Thus every tangent is a strict
supporting line. The curve is a closed embedded strictly convex curve with
outward normal n and radius of curvature rho_r. Denote its bounded interior by
B_r. Its support function is H_r, so it contains the closed unit disk when
r>0, with support gap at least r. In particular B_epsilon contains the disk
of radius 1+epsilon. It is symmetric about both coordinate axes.

Use I=[-pi/2,pi/2], which parametrizes the illuminated boundary n.e_1<0.
The geometric force components and front radius are

g_r=integral_I rho_r C^3 dtheta=4/3,
ell_r=integral_I rho_r Y C^2 dtheta=0,
rho_r(0)=1,
W_r=integral_I rho_r C dtheta=2(1+r).                     (G2)

For the first equality, the integrals of C^3,C^5,C^7,C^9 over I are
4/3,16/15,32/35,256/315. Substitution in (G1) gives integral_I f C^3=0.
The second equality is oddness. The third follows from f(0)=0. For the last,
the same substitution uses integral_I C=2 and gives integral_I f C=2.

For real sigma and unit a define the scalar geometric pressure

J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.

We prove the stronger model statement

J_epsilon(sigma,a)-J_0(sigma,a)>0 for every sigma>0 and unit a.  (G3)

This statement concerns the explicitly defined model integrals; it is not
being substituted for an actual scattering source.

Define a vector A(theta)=(A_x,A_y) on I by

A_x=Y C^4(1-C^2)(63C^2+2)/8,
A_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Using C'=-Y, Y'=C and Y^2=1-C^2, differentiating these polynomials gives
A_x'=-C^3 f and A_y'=Y C^2 f. Hence A'=C^2 n f, and A vanishes at both
endpoints of I. Put v=h n+h' t and define the symmetric spatial matrix

T(theta)=C^2 sym(n v^T)-sym(A t^T), sym(M)=(M+M^T)/2.

In the orthonormal basis (n,t), its three independent entries are

T_nn=C^2 h,
T_nt=Y C^3(189C^4-341C^2+20)/120,
T_tt=C^4(10+183C^2-135C^4)/120.                           (G4)

For example A.n=Y(A_y-C A_x/Y), A.t=Y A_x+C A_y, and
T_nt=(C^2 h'-A.n)/2, which give the displayed formulas by substitution;
the formula for A_x contains Y as a factor so no division at Y=0 is needed.
Their determinant is

det T=C^6 Q(C^2)/14400,
Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5.

An exact positivity certificate on 0<=u<=1 is the Bernstein expansion

Q(u)=sum_(j=0)^5 binomial(5,j) b_j u^j(1-u)^(5-j),
(b_0,b_1,b_2,b_3,b_4,b_5)
 =(800,8000,2769/10,108051/10,94632/5,18676).              (G5)

Expanding the six terms produces the displayed coefficients of Q. Each b_j
is positive, the six Bernstein basis functions are nonnegative and sum to
one. Thus Q>0 on [0,1]. Since h>=1, (G4)-(G5) show that T is positive
definite for -pi/2<theta<pi/2 and vanishes at the two endpoints.

For a real vector lambda let
F_r(lambda)=integral_I exp(lambda.X_r) rho_r C^2 n dtheta.
Differentiate in r, contract with lambda, use A'=C^2 n f, and integrate the
A' term by parts. The endpoint terms vanish, and X_r'=rho_r t. The result is

partial_r [lambda.F_r(lambda)]
 =integral_I exp(lambda.X_r) rho_r
       [(lambda.n)C^2(lambda.v)-(lambda.A)(lambda.t)]dtheta
 =integral_I exp(lambda.X_r) rho_r lambda^T T lambda dtheta. (G6)

Every integrand in the last line is positive in the interior when lambda is
nonzero. Taking lambda=2sigma a, integrating r from 0 to epsilon, and using
lambda.F_r(lambda)=2sigma J_r(sigma,a) gives

[J_epsilon(sigma,a)-J_0(sigma,a)]/sigma
 =2 integral_0^epsilon integral_I
       exp(2sigma a.X_r) rho_r a^T T a dtheta dr.          (G7)

This holds for sigma!=0 and extends continuously to sigma=0 by its right
side. That right side is strictly positive for every real sigma and every
unit a. In particular, for the given S>0 its minimum over
0<=sigma<=S and |a|=1 is a number m_S>0. Compactness applies because the
integrands are continuous on the compact integration and parameter sets.

### 2. Two fixed reference bodies and a nondegenerate balance map

Set B_+=B_epsilon. For a small number delta>0 define a second radius function

rho_-(theta)=1+delta[sin(2theta)-(7/2)sin(4theta)].

It is positive when (9/2)delta<1. Define its centered curve by

X_-(0)=-(1/2) integral_0^pi rho_-(theta)t(theta)dtheta,
X_-(theta)=X_-(0)+integral_0^theta rho_-(u)t(u)du,

and call its bounded interior B_-. Pi-periodicity gives
X_-(theta+pi)=-X_-(theta). The supporting-line derivative used for B_r
shows that B_- is smooth and strictly convex with radius rho_- and outward
normal n. The initial-point difference from the unit circle is at most
(9pi/4)delta<9delta. The integrated difference over [0,pi] is at most
(9pi/2)delta<18delta. Central symmetry therefore gives

sup_theta |X_-(theta)-n(theta)|<27delta.                  (G8)

Its geometric observables satisfy

g_-=4/3, ell_-=0, W_-=2, rho_-(0)=1, rho_-'(0)=-12delta. (G9)

For g and W the perturbations are odd on I. For ell use the exact integrals
integral_I sin(theta)cos(theta)^2 sin(2theta)dtheta=8/15 and
integral_I sin(theta)cos(theta)^2 sin(4theta)dtheta=16/105;
their combination with coefficient -7/2 is zero.

Let J_-(sigma,a) be the same geometric pressure integral as J_r, using
X_-,rho_-. At sigma=0, J_-(0,a)=J_0(0,a) because their two force components
coincide. The quotient

[J_-(sigma,a)-J_0(sigma,a)]/sigma
 =integral_0^1 partial_sigma[J_-(u sigma,a)-J_0(u sigma,a)]du

extends to sigma=0. The positions and radii converge uniformly as delta->0,
so its right side tends to zero uniformly over 0<=sigma<=S and |a|=1.
Choose and fix delta>0 so small that (9/2)delta<1,
27delta<epsilon/4, and the absolute value of this quotient is at most m_S/2.
The two reference bodies are now fixed, and (G7) gives

[J_+(sigma,a)-J_-(sigma,a)]/sigma >= m_S/2                (G10)

on the whole compact parameter set, with its continuous value at sigma=0.
Also closure(B_-) lies in the disk of radius 1+epsilon/4, while B_+ contains
the disk of radius 1+epsilon.

For a counterclockwise rotation R_phi the radius in laboratory angle theta
is rho(theta+phi). If g(phi),ell(phi),W(phi) denote its three integrals,
integration by parts, with zero endpoint terms, gives

g'(phi)=3ell(phi), ell'(phi)=2W(phi)-3g(phi).              (G11)

Together (G2),(G9),(G11) will make the exact physical balance possible.

### 3. Analytic input and its required uniformity

Let B be a fixed bounded C-infinity strictly convex planar obstacle whose
curvature is everywhere positive. For wavenumber K>0 and incident direction
alpha in S^1, let q_B(K,alpha,x) be the actual total-field normal derivative for
incident wave exp(iK alpha.x), and put

V_B(K,alpha,x)=K^(-1)exp(-iK alpha.x)q_B(K,alpha,x).

The high-frequency input needed is the following parameter-uniform version of
the corrected Kirchhoff expansion, in arclength s on boundary(B):

(H1) V_B=2i min(alpha.nu,0)+O(K^(-1/3)) uniformly in (alpha,x).

(H2) V_B and partial_s V_B are uniformly bounded for K>=1.

(H3) On alpha.nu<=-eta, for each fixed eta>0, V_B=2i alpha.nu+O(K^(-1))
with all fixed numbers of s derivatives, uniformly in alpha. On
alpha.nu>=eta it is O(K^(-N)) with all fixed numbers of s derivatives for every
N>0, uniformly in alpha.

Here is the precise external input and the derivation of (H1)-(H3). Use the
parameter-explicit statement of Ecevit-Reitich, 'Analysis of multiple scattering
iterations for high-frequency scattering problems. I: The two-dimensional case',
MPI preprint 137/2006, Theorem 2.1, equation (2.12), pp.4-5 [ER06]. Its published
version is Numer. Math. 114 (2009), 271-354, DOI 10.1007/s00211-009-0249-z [ER09].
The corresponding published statements are Theorem 2.1 and Corollary 2.1,
pp.280-282; the physical source and incident wave are defined by (2.3),(2.5),
(2.7). The planar global extension is proved in full in
Dominguez-Graham-Smyshlyaev, 'A hybrid numerical-asymptotic boundary integral
method for high-frequency acoustic scattering', Numer. Math. 106 (2007),
471-510, DOI 10.1007/s00211-007-0071-4, Section 5, Theorem 5.1 and Corollary 5.3,
pp.493-498 [DGS07]. These source sections and the DGS proof have been read.

In our notation the complete portion of ER06 Theorem 2.1 used is: for each
fixed smooth convex obstacle B and integers P,Q>=0, there are smooth functions
b_pq(alpha,x), a smooth real function Z(alpha,x), and a universal smooth
function Psi such that, for K>=1, alpha in S^1 and x on boundary(B),

K V_B(K,alpha,x)
 =sum_(p=0)^P sum_(q=0)^Q
       K^(2/3-2p/3-q)b_pq(alpha,x)Psi^(p)(K^(1/3)Z(alpha,x))
       +R_PQ(K,alpha,x),                                  (1.1)

|partial_s^m R_PQ(K,alpha,x)|
 <=C_PQm (1+K)^(-min(2P/3,Q+1/3)+m/3), m=0,1,2,... .       (1.2)

The constants do not depend on K, alpha or x. Z is positive on the illuminated
set alpha.nu<0, negative on the shadow set alpha.nu>0, and vanishes precisely
to first order on alpha.nu=0. Psi is entire, has an expansion
Psi(t)~sum_(j>=0)c_j t^(1-3j) as t tends to +infinity with c_0 nonzero, and
is rapidly decreasing with all derivatives as t tends to -infinity. The
positive-end expansion may be differentiated term by term. The statement is
written in ER06 with all three arguments (K,alpha,x) and constants C_P,Q,gamma;
we use this explicit parameter form, not an inference of uniformity from
pointwise convergence. The required positive curvature is imposed on our
bodies. ER09 Theorem 2.1 and DGS07 Theorem 5.1 impose this condition explicitly.

For clarity on what is contained in the cited result: the asymptotic expansion
is an expansion in the symbol class S^mu_(2/3,1/3). This means that each
arclength derivative raises the allowed K power by 1/3, each K derivative
lowers it by 2/3, and truncating the expansion at arbitrarily high order gives
a remainder of arbitrarily low order. Near tangency its coefficients come from
the Airy/Fock integral and the diffractive exterior Dirichlet-to-Neumann
parametrix. DGS07 Corollary 5.3 extends this expansion over the entire planar
boundary: match the classical illuminated expansion with the Airy expansion on
their overlap by a smooth partition of unity, then use rapid decay in the deep
shadow. In that proof (5.13)-(5.15) the leading illuminated coefficient is
exactly 2i alpha.nu. Equivalently ER09 Theorem 3.3, (3.43), proves
V_B=2i alpha.nu+O(K^(-1)) on compact illuminated subsets. Both formulations
describe the total-field normal derivative, with outward obstacle normal and
incident coefficient one, so there is no conversion of a layer density or an
incident amplitude here.

From the expansion of Psi, the functions Psi(t)-c_0 max(t,0) and Psi'(t)
are bounded on the entire real line. Set P=Q=0 in (1.1). Its remainder divided
by K is O(K^(-1)), uniformly, and its first arclength derivative is
O(K^(-2/3)). The leading term after division by K is
K^(-1/3)b_00 Psi(K^(1/3)Z). Its limit on the illuminated set is c_0 b_00 Z.
The leading illuminated coefficient just identified therefore gives the exact
identity c_0 b_00 Z=2i alpha.nu there. This identity, the sign of Z, and the
bounded difference of Psi from its piecewise linear leading term prove (H1).
Differentiating the leading term once in s gives

K^(-1/3)(partial_s b_00)Psi(K^(1/3)Z)
       +b_00 Psi'(K^(1/3)Z)partial_s Z,

which is uniformly bounded because b_00,Z and their derivatives are smooth
on the compact parameter set S^1 times boundary(B). This proves (H2).
For (H3), on alpha.nu<=-eta the continuous positive Z has a positive minimum;
expand Psi and its derivatives there to arbitrary order in (1.1), and choose
P,Q sufficiently large in (1.2). The result is a classical expansion in
integer inverse powers of K starting with 2i alpha.nu, with uniform
arclength-derivative remainders. On alpha.nu>=eta, Z has a negative maximum,
and rapid decay of Psi and arbitrary remainder order give the shadow estimate.

ER06 used a nonresonant integral equation in its exposition. This does not
restrict the physical assertion being imported: ER09 pp.277-278 defines the
source by the exterior PDE, supplies the combined-field equation (2.6), and
explicitly states that the asymptotic derivations do not depend on invertibility
of the simple integral equation. The expansion comes from the exterior
Dirichlet-to-Neumann construction, as explained in the DGS proof, and is valid
for the physical source at all positive real K. There is consequently no
nonresonance restriction in (H1)-(H3).

The underlying Melrose-Taylor result is 'Near peak scattering and the corrected
Kirchhoff approximation for a convex obstacle', Advances in Math. 55 (1985),
242-315, DOI 10.1016/0001-8708(85)90093-3, Theorem 9.27. Its original PDF could
not be retrieved. We import the explicitly stated planar forms and the global
extension proof in ER06/ER09/DGS07 above, not an uninspected original statement.
Taylor's author notes 'Diffraction Effects in the Scattering of Waves', Section
5, give a supporting oscillatory Neumann-operator derivation with the direction
variable retained; their displayed ambient dimension is three and that display
is not used as a planar theorem.

### 4. Uniform pressure limits, including one weight derivative

For a fixed reference body B, scales s in a compact positive interval and
rotations R, exact scaling gives

q_(LsRB)(LsRx)=k V_B(kLs,R^(-1)e_1,x)
                         exp(ikLs(R^(-1)e_1).x).

Define J_(sRB)(sigma,a) by the integral over its illuminated boundary of
exp(2sigma a.y)(a.nu)(e_1.nu)^2. The high-frequency estimates in Section 3
give, uniformly in all these parameters, |a|=1 and 0<=sigma<=S,

P_(LsRB)(sigma/L,a)/(k^2 L) -> 2 J_(sRB)(sigma,a) I_2.     (H4)

The convergence also holds after one sigma derivative. To justify both
claims explicitly, the error in V_B from its leading illuminated value is
uniformly O((kLs)^(-1/3)), and V_B is uniformly bounded. Each quadratic
product of real and imaginary parts therefore differs uniformly by o(1)
from the product for 2i min(alpha.nu,0)exp(i kLs alpha.x). The latter
product is 2 min(alpha.nu,0)^2 I_2 plus a matrix whose entries are real or
imaginary parts of this squared coefficient times exp(2ikLs alpha.x).
For the oscillatory part, remove arclength neighborhoods of fixed small
normal-angle width about the front and back stationary points. Their
contribution is bounded by a constant times this width, uniformly in the
parameters. On the complement the phase derivative is bounded away from
zero, and integration by parts makes the remaining integral O(1/L).
The illuminated coefficient is C^1 and piecewise smooth, with both it and
its first derivative zero at each illumination endpoint, so that splitting
there introduces no boundary term. Compactness and positive curvature make
the bounds uniform in alpha. Taking L to infinity and then the removed
width to zero proves (H4). A sigma derivative inserts the bounded factor
2a.y in every integral. Its first arclength derivative is also uniformly
bounded on this compact parameter set, so the same argument proves the
asserted uniform derivative convergence.

In the far-field normalization
F_B(theta;alpha,K)=lim_(r->infinity) sqrt(r)exp(-iKr)s_B(r theta), the full
outgoing single-layer representation is

F_B(-alpha;alpha,K)=-c_K K integral_boundary(B)
                  exp(2iK alpha.x)V_B(K,alpha,x)ds,
c_K=exp(i pi/4)/sqrt(8pi K).

The front stationary point x_f is unique and its phase alpha.x has second
arclength derivative 1/rho_f, where rho_f is its radius of curvature. On a
cutoff about this point, (H3) and one-dimensional stationary phase give

integral exp(2iK alpha.x)V_B ds
 =-2i exp(2iK alpha.x_f+i pi/4)sqrt(pi rho_f/K)+o(K^(-1/2)).

The back stationary point contributes O(K^(-N)) for every N by (H3). On the
rest, one integration by parts and (H2) give O(K^(-1)). Smooth positive
curvature and the direction-uniform estimates permit all cutoffs and bounds
to be chosen uniformly in alpha. Thus

|F_B(-alpha;alpha,K)|^2 ->rho_f(alpha)/2.                 (H5)

Scaling and rotation give
F_(LsRB)(theta;e_1,k)=sqrt(Ls)F_B(R^(-1)theta;R^(-1)e_1,kLs).

### 5. Exact physical zero rows

For z=(s,phi,psi) near z_0=(1,0,0), use the two actual obstacles
Ls R_phi B_+ and L R_psi B_-. Define a real three-component map G_L by

G_L,1=-tr[P_(LsR_phiB_+)(0,e_1)-P_(LR_psiB_-)(0,e_1)]/(4k^2 L),
G_L,2= tr[P_(LsR_phiB_+)(0,e_2)-P_(LR_psiB_-)(0,e_2)]/(4k^2 L),
G_L,3=2[|F_(LsR_phiB_+)(-e_1)|^2-|F_(LR_psiB_-)(-e_1)|^2]/L.

By (H4)-(H5) these maps converge uniformly on a fixed compact parameter
neighborhood to

G(s,phi,psi)=(s g_+(phi)-g_-(psi),
             s ell_+(phi)-ell_-(psi),
             s rho_+(phi)-rho_-(psi)).

The maps G_L are continuous. One can see the required continuity entirely
on the two fixed boundaries after scaling and rotation. For fixed positive
frequency K the combined potential D_K-iK S_K gives the boundary operator
(1/2)I+K_K-iK S_K on a smooth-boundary trace space. Here S_K is the
single-layer operator, D_K the double-layer potential, and K_K its boundary
operator for (i/4)H_0^(1)(K|x-y|). This operator is Fredholm of index zero.
If its homogeneous Dirichlet equation holds, exterior outgoing uniqueness
makes the exterior field zero. The jump relations give a homogeneous
interior impedance condition; its imaginary Green identity makes its
boundary trace zero. Its normal trace then vanishes, and Cauchy uniqueness
gives zero interior field. The potential jump is the density, so the density
is zero. Consequently the boundary operator is invertible at every real
K>0, including interior Dirichlet resonances. Its kernels and the incident
trace depend continuously on K and incidence direction as operators on the
fixed trace spaces. Continuity of inversion and of the layer trace maps
therefore gives continuity of the actual q,F and G_L.

The geometric identities give G(z_0)=0 and

DG(z_0)=[[4/3,0,0],[0,4epsilon,0],[1,0,12delta]],
det DG(z_0)=64epsilon delta>0.                           (H6)

By the finite-dimensional inverse function theorem take a local inverse
Phi of G, defined on a closed ball |w|<=r_0 centered at zero, with Phi(0)=z_0.
The continuous map w -> w-G_L(Phi(w)) has supremum norm tending to zero
uniformly on that ball. For sufficiently large L it maps the ball to itself.
Brouwer's fixed-point theorem supplies a fixed point w_L. Then
G_L(Phi(w_L))=0 and |w_L| tends to zero. Write
(s_L,phi_L,psi_L)=Phi(w_L); these parameters tend to (1,0,0).

The exact two trace pressures and the exact squared backscatter moduli now
coincide. By (H5) the common backscatter modulus is nonzero for large L.
If B is translated by v e_1, substitution in the forward problem gives

U_(B+ve_1)(x)=exp(ikv)U_B(x-ve_1),
q_(B+ve_1)(x+ve_1)=exp(ikv)q_B(x),
F_(B+ve_1)(theta)=exp(ikv(1-theta.e_1))F_B(theta).

Choose v_L in [-pi/(2k),pi/(2k)] so that translation of the outer obstacle
aligns the two complex backscatter values. Moduli of far fields, and hence
the radiation-momentum vectors, are unchanged. Define

D_L=L R_psi_L B_-,
Omega_L=Ls_L R_phi_L B_++v_L e_1.

The disk containments after (G10), s_L->1 and boundedness of v_L prove
closure(D_L) is contained in Omega_L for all sufficiently large L.
They have positive curvature, connected boundaries and connected exteriors.
Fact f6548348a72fbee7 applies to the exact force traces and the exact complex
backscatter. It yields P_Omega_L(0,a)=P_D_L(0,a) for every unit a, in the
original common coefficient-one phase convention.

### 6. Positivity down to arbitrarily small positive weights

Let
A_L(sigma,a)=[P_Omega_L(sigma/L,a)-P_D_L(sigma/L,a)]/(k^2 L).
By (H4), the convergence of the three parameters, and the uniform weight
derivative convergence, before translation this expression and its sigma
derivative converge uniformly on [0,S] times S^1 to

2[J_+(sigma,a)-J_-(sigma,a)] I_2.

Translation of the outer obstacle multiplies its pressure by
exp(2sigma v_L(a.e_1)/L) and conjugates its real phase matrix by the
orthogonal rotation induced by exp(ikv_L). The exponential multiplier tends
uniformly to one and its sigma derivative tends uniformly to zero. The
leading matrix and its sigma derivative in (H4) are scalar multiples of I_2,
so conjugation preserves these limits even if v_L does not converge.
Thus the claimed C^1 convergence in sigma holds also for A_L.

Both A_L(0,a) and the limiting difference at sigma=0 are exactly zero. The
fundamental theorem of calculus consequently gives the stronger uniform
quotient convergence

A_L(sigma,a)/sigma
 =integral_0^1 partial_sigma A_L(u sigma,a)du
 -> 2[J_+(sigma,a)-J_-(sigma,a)]/sigma I_2,                (H7)

including the continuous values at sigma=0. By (G10) the smaller eigenvalue
of the limiting matrix is at least m_S. Increase L_0 so that the operator
norm error in (H7) is less than m_S/2 for every L>=L_0. Then
A_L(sigma,a)>= (m_S/2)sigma I_2 for 0<sigma<=S and every a.
Setting sigma=L tau gives (T) with c=m_S/2.

The defining boundary integrals are differentiable at tau=0 on compact smooth
walls, with derivative 2K_L(a). Taking the limit of (T)/(2tau) gives
K_L(a)>=(c/2)k^2 L^2 I_2, proving its strict positive definiteness.

Finally rotate both obstacles by a fixed orthogonal rotation taking e_1 to d.
The incident coefficient stays one, and all directions a are carried
bijectively to all directions. This proves the statement for general d.

### Scope

The all-weight model identity (G7) is an internal construction tool. Only
uniform convergence on each fixed compact sigma interval was proved for the
physical fields. Neither the pointwise positivity of T nor that compact
convergence justifies sending S to infinity with L. No equality of full far
fields has been imposed or sought. This theorem supplies exact actual-source
zero rows with positive first moments and a continuum of positive finite
weights, but does not settle the universal pressure-separation question.

Exploratory symbolic computation suggested the matrix factorization in (G4).
The proof relies on the displayed polynomial identities and the exact
Bernstein certificate (G5), not on a floating quadrature or a rerun of code.

codex
The cited facts supply the fixed sequence, exact balance, and current estimates used in Section 1. The transfer argument appears consistent with their scope. I’m now checking the tensor bounds and whether the written certificate establishes the negative integral enclosure without running the code.

codex
The tensor identities and constants in Section 2 check out, including the stated small-delta threshold. I’m checking the analytic error bound in Section 3 separately from its reported integer calculation; the latter is the key remaining issue for the negative witness.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

codex
The analytic truncation bound and interval recurrences appear sound. The proof then asserts the final integer endpoints without deriving them in the written argument. Under the verifier’s text-only rule, that leaves the negative enclosure—and consequently conclusion 3—unverified. I’m completing the reference checks before writing the report.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Ecevit Reitich Theorem 2.1 smooth strictly convex planar obstacle positive curvature total-field normal derivative exp(-ik alpha.x) Airy expansion uniform incidence b_pq(alpha,x) Z(alpha,x) remainder ...
web search: 
web search: 'Theorem 2.1'
web search: 
web search: 'Corollary'
web search: 
web search: 
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
codex
The reference checks are complete. I found one gap: equation (20) relies on a reported computation that the written proof does not establish. I’ll record a “wrong” verdict for the full proof, with the gap confined to conclusion 3; I found no errors in the arguments for conclusions 1 and 2.

exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T174945Z_e437cb2edcf2' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
exec
/bin/bash -lc "cat > /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T174945Z_e437cb2edcf2/verification.json <<'VERIFICATION_JSON'
{
  \"verification_report\": {
    \"summary\": \"The proof was checked sequentially, and both cited facts were read. No self-containment defect or inherited unproven conditional premise was found. The current normalization and expansion are consistent with [Ecevit-Reitich, Theorem 2.1](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf) and [Dominguez-Graham-Smyshlyaev, Corollary 5.3](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). No error was found in the uniform C1 transfer, the exact-zero-row argument proving conclusion 1, or the tensor identities and quantitative bounds proving conclusion 2. Section 3 correctly bounds the analytic Taylor truncation error, but its evaluated Taylor-sum enclosure (20) remains an unsupported computational assertion under the required text-only verification standard. Consequently conclusion 3 is not established, and the full proof must be rejected. This does not establish that its claimed numerical enclosure is false.\",
    \"critical_errors\": [],
    \"gaps\": [
      {
        \"location\": \"Section 3, 'The finite Taylor calculation', the asserted integer endpoints and equation (20); Appendix; downstream conclusion 3\",
        \"issue\": \"The passage from the recurrences and formula (19) to the displayed integer endpoints over 2"'^256 is not reconstructed as a complete written calculation. The interval operations and exponential remainder describe a valid enclosure procedure, but the proof does not derive bounds showing that the sum of its 512 local contributions lies in [-573007/10''^12, -573005/10''^12]. The appendix'"'s final assertions test this claim; their presence does not prove that the computed values satisfy it. Reported prior execution and the two terminal integers do not discharge this missing verification, and no signed fact is cited for the enclosure. AGENTS.md prohibits executing the calculation to fill this gap. Bound (18) controls the difference between the integral and the Taylor sum, but does not establish the value or sign of that sum. Thus (D), and consequently (E) and the claimed failure at S=16, remain conditional on the unverified finite calculation. The inference from (D) to (E) is otherwise valid.\"
      }
    ]
  },
  \"verdict\": \"wrong\",
  \"repair_hints\": \"Supply a complete written rational-inequality certificate deriving (20) from the stated recurrences, with intermediate bounds sufficient to check the aggregate enclosure and rounding errors without executing code, or cite a specific accepted fact_id establishing the required enclosure for these exact parameters. An analytic enclosure proving (D) would also repair the gap. Alternatively, submit conclusions 1 and 2 separately and omit conclusion 3 until its quantitative integral enclosure has been established.\"
}
VERIFICATION_JSON" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
codex
{
  "verification_report": {
    "summary": "The proof was checked sequentially, and both cited facts were read. No self-containment defect or inherited unproven conditional premise was found. The current normalization and expansion are consistent with [Ecevit-Reitich, Theorem 2.1](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf) and [Dominguez-Graham-Smyshlyaev, Corollary 5.3](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). No error was found in the uniform C1 transfer, the exact-zero-row argument proving conclusion 1, or the tensor identities and quantitative bounds proving conclusion 2. Section 3 correctly bounds the analytic Taylor truncation error, but its evaluated Taylor-sum enclosure (20) remains an unsupported computational assertion under the required text-only verification standard. Consequently conclusion 3 is not established, and the full proof must be rejected. This does not establish that its claimed numerical enclosure is false.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Section 3, 'The finite Taylor calculation', the asserted integer endpoints and equation (20); Appendix; downstream conclusion 3",
        "issue": "The passage from the recurrences and formula (19) to the displayed integer endpoints over 2^256 is not reconstructed as a complete written calculation. The interval operations and exponential remainder describe a valid enclosure procedure, but the proof does not derive bounds showing that the sum of its 512 local contributions lies in [-573007/10^12, -573005/10^12]. The appendix's final assertions test this claim; their presence does not prove that the computed values satisfy it. Reported prior execution and the two terminal integers do not discharge this missing verification, and no signed fact is cited for the enclosure. AGENTS.md prohibits executing the calculation to fill this gap. Bound (18) controls the difference between the integral and the Taylor sum, but does not establish the value or sign of that sum. Thus (D), and consequently (E) and the claimed failure at S=16, remain conditional on the unverified finite calculation. The inference from (D) to (E) is otherwise valid."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Supply a complete written rational-inequality certificate deriving (20) from the stated recurrences, with intermediate bounds sufficient to check the aggregate enclosure and rounding errors without executing code, or cite a specific accepted fact_id establishing the required enclosure for these exact parameters. An analytic enclosure proving (D) would also repair the gap. Alternatively, submit conclusions 1 and 2 separately and omit conclusion 3 until its quantitative integral enclosure has been established."
}
tokens used
112,683
{
  "verification_report": {
    "summary": "The proof was checked sequentially, and both cited facts were read. No self-containment defect or inherited unproven conditional premise was found. The current normalization and expansion are consistent with [Ecevit-Reitich, Theorem 2.1](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf) and [Dominguez-Graham-Smyshlyaev, Corollary 5.3](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). No error was found in the uniform C1 transfer, the exact-zero-row argument proving conclusion 1, or the tensor identities and quantitative bounds proving conclusion 2. Section 3 correctly bounds the analytic Taylor truncation error, but its evaluated Taylor-sum enclosure (20) remains an unsupported computational assertion under the required text-only verification standard. Consequently conclusion 3 is not established, and the full proof must be rejected. This does not establish that its claimed numerical enclosure is false.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Section 3, 'The finite Taylor calculation', the asserted integer endpoints and equation (20); Appendix; downstream conclusion 3",
        "issue": "The passage from the recurrences and formula (19) to the displayed integer endpoints over 2^256 is not reconstructed as a complete written calculation. The interval operations and exponential remainder describe a valid enclosure procedure, but the proof does not derive bounds showing that the sum of its 512 local contributions lies in [-573007/10^12, -573005/10^12]. The appendix's final assertions test this claim; their presence does not prove that the computed values satisfy it. Reported prior execution and the two terminal integers do not discharge this missing verification, and no signed fact is cited for the enclosure. AGENTS.md prohibits executing the calculation to fill this gap. Bound (18) controls the difference between the integral and the Taylor sum, but does not establish the value or sign of that sum. Thus (D), and consequently (E) and the claimed failure at S=16, remain conditional on the unverified finite calculation. The inference from (D) to (E) is otherwise valid."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Supply a complete written rational-inequality certificate deriving (20) from the stated recurrences, with intermediate bounds sufficient to check the aggregate enclosure and rounding errors without executing code, or cite a specific accepted fact_id establishing the required enclosure for these exact parameters. An analytic enclosure proving (D) would also repair the gap. Alternatively, submit conclusions 1 and 2 separately and omit conclusion 3 until its quantitative integral enclosure has been established."
}
