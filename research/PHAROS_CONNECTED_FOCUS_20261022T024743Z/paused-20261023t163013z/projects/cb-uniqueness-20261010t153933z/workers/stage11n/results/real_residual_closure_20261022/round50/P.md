# N50 proof — actual real adjoint, Gevrey testing, and target price

AUTHOR_UNVERIFIED. This proof is one candidate. Its accepted inputs are
0344a2af43a272ae (actual positive-scale seed and exposed chart),
3079f11ab880c409 (complete physical inverse/adjoint/flux identities),
and aa9b6ba2ea9d515f (local Gevrey calculus, complete kernels and actual
q-coordinate transport). Their historical AUTHOR headers are not
their current native status. No N49, R2B31, N48, R36 or R37 assertion
is used as a predecessor. All new quantitative steps are internal.

## 1. Fixed data, kernel budgets and a bounded representation of X*

We first construct the fixed constants, independently of the target.

Take the full weak exterior inverse of D truncated at radius 56/k,
with the exact outgoing sphere DtN; denote its norm by K_D. Its
incoming conjugate has the same norm. Include the actual trace norms,
a complete trace lift, the weak-form norm, and the coefficient-one
plane load norm L_p in the data. Accepted3079 §1 constructs the
incoming source solver from this full inverse. In particular a
surface load on S_1 in H^(-1/2) has an H¹ solution on the truncated
exterior with bound C_tr K_D times its norm. This inverse includes
all physical wall components and all resonant amplification. It is
not a zero-moment complement inverse.

There is a bounded map
  O_1:H^(1/2)(S_1) -> X,  a -> Obs(E_{ball48/k}^+ a),
with norm C_obs. To obtain its bound, use the complete separated
Dirichlet Poisson kernel from S_1 to closure(A), differentiate at
most twice in the receiver, and use the full Green representation
for FF4 on a surrounding sphere, with two angular derivatives.
All source/receiver distances are fixed and positive. These estimates
use the actual complete exterior inverse of the fixed sphere. To check
that its image lies in the specified X, approximate each S_1 trace by
its finite spherical-harmonic sums. Their outgoing spherical solutions
are defined for every nonzero radius, hence outside 44/k, and converge
in X by the same bounded observation map. This is a proof of space
membership; it removes no mode from the final field or far field.
They do not recover any inner trace from X.

For each real lambda in X*, let Lambda=||lambda||_X*. The real
functional lambda O_1 has a unique complex density psi_lambda in
H^(-1/2)(S_1), with
  lambda(O_1 a)=Re <a,bar psi_lambda>,
  ||psi_lambda||_H^(-1/2)<=C_obs Lambda.                 (P1)
The real dual equals the usual complex Sobolev dual under this
pairing; rotating a test makes its complex pairing real.

Let v_lambda be the COMPLETE incoming solution
  (Delta+k²)v_lambda=-psi_lambda delta_S1,
  v_lambda|Gamma_D=0.
Its value jump is zero and its same-normal derivative jump is
-psi_lambda. Accepted3079's construction, or its corrected incoming
single layer, gives
  ||v_lambda||_H¹(B56/k\closure(D))<=C_v Lambda.          (P2)
Here C_v=C_tr K_D C_obs with the fixed weak-norm comparison included.
The actual U_D has a finite bound C_U, for example K_D L_p with
the plane lifting factors retained. Neither v_lambda nor U_D is
replaced by a truncated mode model.

Set a_D=partial_nu v_lambda on Gamma_D. Green's identity, using
v_lambda incoming and the forward field outgoing, gives
  <Obs E_D^+g,lambda>_R
       =Re integral_Gamma_D g bar(a_D).                 (P3)
The conjugate of v_lambda is outgoing, so the BILINEAR Wronskian
at infinity vanishes. The source jump in (P1) gives the observation
pairing. This argument works for all complex traces in the
mathematical representation; it does not allow a complex physical
shape control. Approximation of psi_lambda in H^(-1/2) justifies
the same identity for weak dual densities.

Here is the required all-order SOURCE regularity with the full
fixed X included. It is derived from accepted R18 P.1–P.7 at base
f=0, not from its output-order assertion. Choose a complex observer
tube around a real collar of the sphere of radius 51/k containing
closure(A), with a fixed positive enlargement, and a small fixed
complex neighborhood of the ENTIRE real angular sphere. These
compacts remain separated from every point of Gamma_D; the same
free-kernel square-root branch is available. They are only used to
bound kernels. X itself is not changed.

R18 P.6 constructs, for every receiver o in that complete tube,
  G_D(o,y)=Phi_k(y-o)-E_D^+[Phi_k(.-o)|Gamma_D](y),
  P_D(o,y)=partial_nu_y G_D(o,y).                       (P4)
The complete trace of the free kernel has a finite H^(1/2) bound.
The full Dirichlet inverse pays its correction. R18 P.2–P.3 applied
on the protected analytic patch give
  |D_z^alpha partial_o^beta P_D(o,X_0(z))|
       <=A_P B_P^|alpha|(|alpha|!)^s beta! eta_o^-|beta|.
The solution amplitude A_P retains K_D; the growth constant B_P
does not depend on the observer load's amplitude. The FF4 kernel is
the ACTUAL conormal for the test plane exp(-ik zeta·x). Its full
load bound and its two angular derivatives are given by R18
P.6(61)–(63), in the FF4 normalization without an extra 4pi.
Those test planes represent a kernel; the physical source stays p.

Integrating receiver derivatives through order two over A and
angular derivatives through order two over the full S² yields an
X-valued source estimate. The positive observer margins pay all
these derivatives without consuming the source width. Transport
through the ACTUAL inverse q chart and area density uses R18 P.7;
the real inverse, determinant, positive square root and reciprocal
are all included. In particular some tau>0 and C_G<infinity give,
for every lambda,
  |a_D composed x|_(s,tau)
  +|A_lambda|_(s,tau)+|b_lambda|_(s,tau)
  +|mu A_lambda|_(s,tau)+|mu b_lambda|_(s,tau)
       <= C_G Lambda,                                  (P5)
where
  A_lambda(w)=Re(q_D bar a_D)(x(w)),
  b_lambda(w)=(1/4)Im(a_D/q_D)(x(w)).                    (P6)
Only a larger protected annulus is used for the reciprocal.
No division occurs at the actual q zero. The actual mu and q chart
also have finite norms at tau and mu>=mu_min>0 on K.

For completeness, the dual differentiation in this step is legitimate.
Let mathcal K_D(y)=Obs P_D(.,y). Complexify lambda by
lambda_C(z)=lambda(z)-i lambda(iz), of norm at most 2Lambda.
Then a_D(y)=overline{lambda_C(mathcal K_D(y))}, by (P3).
Every source derivative may be taken in X before applying lambda_C.
The estimates from (P4) therefore imply (P5) with constants linear
in Lambda, even though an arbitrary lambda need not have a simple
pointwise receiver density.

The same construction for B supplies its full a_B and the exact
full restricted adjoint
  <L(f_D,f_B,rhat),lambda>_R
   =integral_Gamma_D f_D Re(q_D bar a_D)
    -integral_Gamma_B f_B Re(q_B bar a_B)
    +integral_K mu rhat b_lambda.                       (P7)
The phase density is a functional modulo constants under the actual
mu mean, not under flat area. Formula (P7) retains the true outer
conormal. The witness subspace puts f_B=0; it does not redefine L.

All constants in (P1)–(P5) are fixed before Z and eta. Their recipe
uses the native R18 finite local coefficient/recursion constants
and its FULL starting solution norm. No unknown control price is
among these input constants.

## 2. A cutoff at a prescribed radius and exact balance

Choose rectangles Q_0 compactly contained in Q_1 compactly contained
in the interior of K, in real w coordinates. They avoid w=0.
There is a fixed real chi>=0, supported in Q_1 and equal to one on
Q_0, with finite Gevrey-s norm at EVERY fixed radius.

Here is a construction so this is not a width assumption. Choose an
integer p with sigma=1+1/p<s. The function b(t)=exp(-t^(-p)) for
t>0, zero for t<=0, has
  |b^(n)(t)|<=C_0 C_1^n(n!)^sigma
on every bounded interval. For t>0 choose a complex disk of radius
c_p t contained in a sector on which Re z^(-p)>=c'_p t^(-p).
Cauchy's bound is
  n!(c_p t)^(-n) exp(-c'_p t^(-p)).
Maximizing t^(-n)exp(-c'_p t^(-p)) gives a constant^n n^(n/p);
n^n<=e^n n! times a fixed exponential enlargement follows by
integrating log x from 1 to n. This proves the displayed estimate.
All right derivatives tend to zero as t decreases to zero.

Products of shifted b's give nonnegative supported interval bumps.
Integrate and normalize them to form step functions; their product
in two coordinates supplies chi, equal to one on Q_0. Finite sums,
products and these fixed affine changes preserve a bound
C_0 C_1^n(n!)^sigma, as follows directly from Leibniz. Hence
  D_r:=|chi|_(s,r)
       <=C_0 sum_(n>=0)(n+1)(C_1 r)^n/(n!)^(s-sigma)<infinity (P8)
for every fixed r. D_r is retained as an explicit convergent
constant, not assumed independent of r or the support margins.

Let I_chi=integral mu chi>0 and set
  c_lambda=I_chi^(-1) integral mu chi b_lambda.           (P9)
This is real and |c_lambda|<=C_G Lambda. It is a SINGLE constant.
For any real a, chi(a-I_chi^(-1) integral mu chi a) has exactly
zero mu mean. No approximate balancing or coordinate-area replacement
occurs in this proof.

Write
  t_lambda=||K_V*lambda||_V*.
We seek a quantitative bound for the conormal
  a_D-4i c_lambda q_D
on x(Q_0). This is the only local Cauchy mismatch used below.

## 3. Direct local estimate when the declared radius fits

Assume rho<=tau. The real tests
  fhat=chi A_lambda,
  rhat=chi(b_lambda-c_lambda)
belong respectively to G and G_0. Multiplication in the summed
Gevrey norm has norm at most one: for alpha=beta+gamma the
weighted Leibniz coefficient is bounded by
binom(|alpha|,|beta|)^(1-s)<=1. Thus (P5), (P8), (P9) give
  |fhat|_(s,rho)+|rhat|_(s,rho)<=C_test Lambda.            (P10)

Testing the two slots separately in (P7) yields
  integral mu chi A_lambda² <= C_test Lambda t_lambda,
  integral mu chi(b_lambda-c_lambda)²
       <= C_test Lambda t_lambda.                      (P11)
The second identity uses EXACT balance: its cross term
c_lambda integral mu chi(b_lambda-c_lambda) vanishes.
On Q_0, chi=1 and mu>=mu_min. Since
  a_D/q_D=A_lambda/|q_D|²+4i b_lambda,
(P11) and the positive annular q minimum prove
  ||a_D-4i c_lambda q_D||_L²(x(Q_0))
       <= C_0 Lambda^(1/2)t_lambda^(1/2).               (P12)
No complex shape test has been used. Both tests are allowed real
controls, dependent on the dual functional, as a dual supremum permits.

This is the favorable width case. It is invalid to use (P10)
automatically at a radius larger than the available source radius.
The next step pays that mismatch instead of shrinking rho.

## 4. Local estimate at an arbitrary prescribed positive radius

Take R_w so Q_1 lies strictly inside the square
Q=(-pi R_w,pi R_w)^2. All Fourier series in this section are on
this fixed coordinate square with smooth zero extension; they are
not a truncation of the physical far field.

For n in Z² write e_n(w)=exp(-i n·w/R_w) and
  m_n=I_chi^(-1) integral mu chi e_n,   |m_n|<=1.
The real and imaginary parts of chi e_n are ordinary tests. The
real and imaginary parts of
  chi(e_n-m_n)
are exactly balanced profile tests. From the summed norm and the
scalar product inequality,
  |e_n|_(s,rho)
   <=sum_(m>=0)(rho |n|_1/R_w)^m/(m!)^s
   <=exp{s(rho |n|_1/R_w)^(1/s)}
   <=exp{a_0 |n|^(1/s)}, a_0=s(2rho/R_w)^(1/s).          (P13)
The middle bound follows from
sum a_m^s<=(sum a_m)^s for nonnegative a_m and s>=1,
with a_m=(rho |n|_1/R_w)^(m/s)/m!.
Taking real and imaginary parts costs at most a factor two.

Let
  F_1=mu chi A_lambda,
  F_2=mu chi(b_lambda-c_lambda)
on Q, periodically extended by zero. Applying the above tests and
(P7) gives for every complete Fourier coefficient
  |hat F_i(n)|<=C_low t_lambda exp(a_0 |n|^(1/s)), i=1,2. (P14)
For i=2 the equality
integral mu chi(e_n-m_n)b_lambda
 =integral mu chi e_n(b_lambda-c_lambda)
is exact. C_low includes D_rho and the fixed Fourier normalization.

By (P5), the scalar product inequality and (P8),
  |F_1|_(s,tau)+|F_2|_(s,tau)<=C_high Lambda.             (P15)
Boundary terms vanish in every integration by parts. For a nonzero
n choose a coordinate with |n_j|>=|n|/sqrt(2). At derivative order m,
  |hat F_i(n)|
    <=C_high Lambda (m!)^s (R_w/(tau |n_j|))^m.
Use m!<=m^m and take
m=floor((tau |n|/(2sqrt(2)R_w))^(1/s)).
When this number is at least two, each quotient is at most 2^(-m)
and m is at least half the unrounded number. Enlarging the constant
for the remaining finitely many modes proves
  |hat F_i(n)|<=C_tail Lambda exp(-b |n|^(1/s)),
  b=(log 2)/2 (tau/(2sqrt(2)R_w))^(1/s)>0.             (P16)

For an integer N>=1, Parseval, (P14) below N and (P16) above N give
  ||F_i||_L²(Q)
   <=C{t_lambda (N+1) exp(a_0 N^(1/s))
                         +Lambda exp(-(b/2)N^(1/s))}.  (P17)
For the tail, use
sum_(|n|>N)exp(-2b|n|^(1/s))
 <=exp(-bN^(1/s)) sum_n exp(-b|n|^(1/s)).
The latter sum converges and is included in C.
The number of low modes has square root at most C(N+1).

The polynomial N+1 is at most C_s exp(N^(1/s)).
Put a=a_0+1, b'=b/2 and theta=b'/(a+b').
For 0<t_lambda<Lambda exp(-(a+b')), choose N so N^(1/s) differs
by at most one from log(Lambda/t_lambda)/(a+b'). In (P17) this
gives
  ||F_i||_L²(Q)<=C Lambda^(1-theta)t_lambda^theta.        (P18)
If t_lambda is larger, (P15) gives the same estimate after a fixed
constant enlargement. If t_lambda=0, (P14) makes every Fourier
coefficient zero. If Lambda=0, the adjoint is zero. These cases
need no division by a vanishing norm.

On Q_0, divide only by the fixed positive mu and by the annular
q minimum in the identity preceding (P12). This proves in all cases
  d_lambda:=||a_D-4i c_lambda q_D||_L²(x(Q_0))
       <=C_0 Lambda^(1-theta)t_lambda^theta,
  d_lambda<=C_0' Lambda.                               (P19)
At rho<=tau one may instead use theta=1/2 from §3.
The constants D_rho,D_tau,mu_min,q_min and the complete C_G remain
in C_0. The given radius rho has not changed.

## 5. From this actual surface source to a small fluid ball

Set y=v_lambda-4i c_lambda U_D on the source-free region
G_D intersect {|x|<48/k}. It has ZERO trace on the entire Gamma_D,
normal derivative a_D-4i c_lambda q_D, and
  ||y||_H¹(G_D intersect B48/k)<=C_A Lambda.             (P20)
P2 and the actual full U_D norm pay C_A. The field is not assumed
incoming beyond the observation source, and no propagation across
S_1 will be used.

Choose one Euclidean ball Q_b centered on x(Q_0) whose closed
wall intersection lies in that patch, misses every other local wall
sheet and S_1, and has radius R_b with k R_b<1/4. Its material and
fluid portions both contain balls with compact closure. Every choice
uses the current embedding and patch margins before lambda or Z.

Extend y by zero through the wall into the material portion of Q_b.
Since its Dirichlet trace is zero, the extension tilde y is H¹ and
  (Delta+k²)tilde y
       =(a_D-4i c_lambda q_D) delta_(Gamma_D intersect Q_b). (P21)
To check the sign, test the distributional Laplacian on the fluid
side. Its outward normal on the wall is -nu_D; zero Dirichlet data
leave the term +partial_nu_D y times the test trace.

The right side has H^(-1)(Q_b) norm at most C_trace d_lambda.
The trace of an H¹ test on the fixed smooth wall cap is bounded
in L²; this is a finite geometry constant. The Dirichlet form on
this SMALL AUXILIARY BALL is coercive: extend by zero to its
containing cube and use the one-dimensional Dirichlet Poincare
inequality. The choice kR_b<1/4 makes the k² term less than half
the gradient energy. Thus there is z in H_0¹(Q_b) with the same
source and
  ||z||_H¹(Q_b)<=C_src d_lambda.                         (P22)
This auxiliary solve imposes no nonresonance on the physical shell,
D, B, or the cavity modes.

The field h=tilde y-z is homogeneous Helmholtz on the entire Q_b.
Its H¹ norm is at most C Lambda by (P19),(P20), and on a fixed
material-side subball it equals -z, of L² norm at most C d_lambda.
This provides a genuine small open set through the curved wall.

## 6. Finite harmonic ball chains, with all exponents and domains

If u solves (Delta+k²)u=0 in a real open set, then
H(x,t)=exp(kt)u(x) is complex harmonic in four real dimensions.
For a harmonic field in a four-ball, homogeneous harmonic expansion
and orthogonality of degrees give
  ||H||_L²(B_r^4)²=sum_(l>=0) A_l r^(2l+4), A_l>=0.
Cauchy–Schwarz on this sum yields exactly
  ||H||_L²(B_2r^4)
     <=||H||_L²(B_r^4)^(1/2)||H||_L²(B_4r^4)^(1/2).     (P23)
One may first take slightly smaller radii and then pass to the
limit. Complex coefficients are permitted because these are
Hermitian squared norms.

For a finite chain of centers at t=0, each at distance at most r
from the previous one, require every closed radius-4r four-ball
to remain in the harmonicity region. The next radius-r ball lies
in the preceding radius-2r ball. If all larger-ball norms are at
most A Lambda and the first small-ball norm is at most D d,
then after N enlargements
  ||H||_L²(last B_r^4)
       <=C_N Lambda^(1-2^(-N)) d^(2^(-N)).              (P24)
The constants can be recorded recursively:
D_(n+1)=C_n (A_n D_n)^(1/2), with the actual large-ball bound A_n
and fixed radius comparison C_n. All N are finite geometry choices.

An upper bound for the lift's four-ball norm follows by integrating
in t. Conversely its radius-r four-ball norm controls u on the
concentric three-ball of radius r/2: integrate over |t|<r/2 and
|x-x_0|<r/2, which is inside that four-ball. These comparisons
cost fixed powers of r and exp(kr), not new smallness exponents.

First use (P24) for h inside Q_b, from the material-side subball
to a fixed fluid-side subball. Add back z using (P22) and
d_lambda<=C Lambda. This gives a local fluid smallness estimate
with exponent 2^(-N_0) in d_lambda.

The open region G_D intersect B48/k is connected. Indeed, any point
can be joined to infinity inside the connected open G_D. Stop its
path at the first hit of a sphere of radius between 44/k and 48/k;
the preceding path stays in the truncated region. The annulus
outside 44/k is wholly fluid and connects all such endpoints.
No material is crossed and no hidden fluid component is suppressed.

Fix V'={46.8/k<|x|<47.2/k} and a smaller collar
V={46.9/k<|x|<47.1/k}. Both lie inside this source-free region and
inside A+. Cover closure(V') by finitely many fluid balls, join
their centers to the local small fluid ball by paths in this open
region, and choose a positive common radius less than every path's
clearance, the local starting radius and the source separation.
Subdivide the paths into jumps of at most that radius. If the first
cover no longer covers V' at this smaller radius, take finite nets
in its balls and attach straight subchains inside slightly larger
fluid balls. This produces an actual finite covering and chains
whose radius-4r four-balls all remain in the source-free region
times a fixed t interval.

Let J>=1 count the largest total number of enlargements, including
the material crossing, any dimension comparison requiring a smaller
starting ball, and the final cover enlargement. Repeated (P24) and
a fixed interior Caccioppoli estimate on V compactly contained in V'
give
  ||v_lambda-4i c_lambda U_D||_H¹(V)
       <=C_prop Lambda^(1-2^(-J)) d_lambda^(2^(-J)).
With (P19), this is
  ||v_lambda-4i c_lambda U_D||_H¹(V)
       <=C_P Lambda^(1-beta)t_lambda^beta,
  beta=theta 2^(-J).                                    (P25)
Shorter chains are weakened to this exponent using d_lambda<=C Lambda.

Every source, branch and topology condition needed here is paid by
the complete physical exterior and the declared finite chains.
The constants may be poor near thin passages. Their finiteness is
not a claim of favorable h or design dependence.

## 7. Pair the full target on the paid larger domain

For Z in S, outgoing uniqueness outside S_1 gives
  Obs Z=O_1(Z|S_1).
Consequently lambda(Z)=Re <Z|S_1,bar psi_lambda>.
Apply bilinear Green's identity to Z and bar v_lambda outside S_0,
split across S_1, and take the outer radius to infinity.
Both fields there are outgoing; their bilinear Wronskian at
infinity vanishes. The source jump is exactly -bar psi_lambda.
The result, including orientations, is
  <Z|S_1,bar psi_lambda>
    =integral_S0 {Z partial_n bar v_lambda
                               -(partial_n Z)bar v_lambda}. (P26)
This is first an identity for smooth psi and then for all
H^(-1/2) densities by (P1),(P2). It retains the complete FF4
through the definition of O_1 and psi, rather than discarding it
as an unrelated observation component.

Write v_lambda=y+4i c_lambda U_D on S_0. Since
Re(-i z)=Im z, the exact REAL formula is
  lambda(Z)
   =Re integral_S0 {Z partial_n bar y-(partial_n Z)bar y}
                        +4c_lambda ell_D(Z).            (P27)
The sign here agrees with the A36 convention ell_D(R)=+radiation.
We remove this last term only because ell_D(Z)=0. The constant
c_lambda need not be zero.

Trace from H²(A+) controls the target Cauchy traces on S_0.
For a homogeneous y, its H¹ norm on V controls its H^(1/2) trace
and H^(-1/2) normal trace, by a fixed collar lift and Green's
identity. Thus (P25)–(P27) give the actual dual estimate
  |lambda(Z)|<=C_D M Lambda^(1-beta)t_lambda^beta.         (P28)
No inward continuation from X was used. Z was assumed only on
{|x|>46/k}, and the pairing surface lies there with positive margins.

## 8. Real convex duality gives a control in the actual Gevrey ball

Let E>0, epsilon=eta E/2, and nu=1/beta-1.
For every x>=0,
  C_D M x^beta <= epsilon+B x,
  B=(C_D M)^(1/beta)epsilon^(-nu).                       (P29)
To verify this without an asymptotic assertion, split at
x_0=(epsilon/(C_D M))^(1/beta). Below it the first term is at most
epsilon. Above it, x^(beta-1)<=x_0^(beta-1), giving the B x bound.
Apply this to x=t_lambda/Lambda when Lambda>0; the zero case is
immediate. Equation (P28) implies
  |lambda(Z)|<=epsilon||lambda||+B||K_V*lambda||.         (P30)

The closed V ball of radius B has compact image in X. In fact its
derivative bounds at every fixed order are uniform, all functions
are supported in one compact K, and a diagonal Ascoli argument
gives convergence in C∞ of both components along a subsequence.
The limit has support in K, retains the EXACT mu mean, and has
norm at most B by lower semicontinuity of each finite partial sum
of the summed norm, followed by monotone convergence. The complete
separated forward operator is continuous in C¹, hence into X.
This proves compactness of the image, not merely precompactness.
It also proves the asserted completeness of G.

The set
  K_V{v:||v||_V<=B}+{w in X:||w||_X<=epsilon}
is closed, convex and symmetric. Its support function at lambda is
B||K_V*lambda||+epsilon||lambda||. If Z were outside, real
Hahn–Banach separation would contradict (P30).
Therefore an actual v=(fhat,rhat) in this ball satisfies
  ||K_V v-Z||_X<=epsilon<eta E.
It is already C∞ and in the SAME radius-rho profile space.
This proves S4 with
  C_*=2^nu C_D^(1/beta).                                (P31)

For all fixed ell, the finite chain rule in the fixed physical
charts gives constants C_(ell,n), 0<=n<=ell, depending on the actual
q-coordinate map and metric, with
  ||f_D||_C^ell+||r||_C^ell
   <=[sum_(n=0..ell) C_(ell,n)(n!)^s rho^(-n)] ||v||_V.  (P32)
These constants are finite sums of products of derivatives of the
coordinate maps through order ell, with their actual Jacobian
bounds. For the displacement vector, also multiply by the actual
normal and use the finite Leibniz sum through ell. Integration
of (P32) on the fixed support gives C_emb,j for U_phys.
Thus S2 and S5 follow for ONE selected smooth control.
This does not assert that its norm is inside a nonlinear graph ball.

There is also a quantitative local Gevrey cost for the ordinary part,
which is needed by the reentry lane. On any fixed reference analytic
chart X_ref covering the protected support, choose a fixed Gevrey
cutoff chi_ref, one on its support inverse image and supported inside
the injective q neighborhood. The construction of §2 supplies such
a cutoff at any fixed radius. On its support let
Q_ref=(Re q_D,Im q_D) composed X_ref have the derivative pair
(H_Q,C_Q): ||D^n Q_ref||<=H_Q C_Q^n(n!)^s, in l1 component norms.
R18 P.4 and P.7 supply this actual pair. Put
  D_comp=2C_Q(1+2H_Q/rho),
  r_ord=min(1/(2D_comp),r_cut)>0,
  C_ord=8|chi_ref|_(s,r_ord),                           (P32a)
where r_cut is any predeclared positive cutoff width within the
reference chart margin. R18's proven real composition majorant,
P.1(17), applied to the scalar pair (B_f,1/rho) gives
(2B_f,D_comp) for fhat composed Q_ref. It is independent of B_f
in its growth constant. The summed two-coordinate norm at r_ord
is at most 8B_f. Multiplication by chi_ref gives (S2a), with the
entire zero extension retained. The cutoff makes this equal to the
actual ordinary height even outside the smaller q image. This is
same-order local regularity with a paid positive width, not a free
reset from finite C^j smallness. If the reference chart is the actual
q chart, this composition can of course be the identity.

A continuous real lambda on X also gives the full lower-price test
  P_eta^phys(Z)>=
 [lambda(Z)-eta E||lambda||]/||L*lambda||_Uphys*
whenever its numerator is positive and denominator nonzero;
a zero denominator and positive numerator forbid that accuracy.
This is the exact full adjoint (P7). The upper witness did not
turn the allowed full-wall space into a permanently supported
iteration class.

If E=0, Z vanishes on the open annulus, hence throughout its
connected outgoing exterior by continuation, and M=0. The zero
control proves the stated zero-price case. Conversely M=0 implies
E=0. No formula divides by either on this branch.

## 9. Rebuild the quadratic projection for the actual original source

Here all symbols are those of S8. Complete exterior uniqueness gives
  U_D-U_B=E_B^+T, Q=q_B+Lambda_B^+T, F_B T=-F_R.
Polarizing the COMPLETE FF4 flux identity of accepted3079 §7 gives
  J_B=gamma F_B*F_B.
The incoming/outgoing adjoint convention is the one fixed there.
Consequently
  lambda_D=i q_B-2J_B T.                                (P33)

No wall-trace smallness is needed. With chi_B=i q_B,
  |Re integral chi_B bar(lambda_D)-m_B|
   <=2gamma||F_B chi_B||_L² ||F_B T||_L²<=C_d e.          (P34)
The far-field term of X contains this L² norm. The actual q_B is
not identically zero, since zero full Cauchy data for U_B would
contradict its coefficient-one incident plane. Hence m_B>0;
F_B chi_B is also nonzero by outgoing uniqueness. All constants
in S8 are finite and positive for the fixed outer B.

Accepted3079 gives, on Sigma,
  ell_D(R)=gamma||F_R||_L²².
To identify this with S3, use the exact identity
  Re integral_Sigma Z bar(lambda_D)
    =Im integral_Sigma {Z partial_N bar U_D
                                  -bar U_D partial_N Z}. (P35)
It follows from the full incoming/outgoing DtN adjoint and outgoing
representation of Z outside B. The imaginary Green Wronskian is
conserved between Sigma and S_0, where both fields solve Helmholtz.
Only actual exterior fluid is used. Thus the same ell_D occurs
in the price theorem.

For e<=e_bar, (P34) gives d_D>=m_B/2 and
  0<=alpha<=2gamma e²/m_B.
By the exact scalar identity,
  ell_D(-R+alpha Z_0)=0.
Its X and Y+ errors from -R are at most C_Xe² and C_+e²,
respectively. This proves S9, including E between 7e/8 and 9e/8.
For e=0, set alpha=0 and Z=0, with zero controls.

The particular Z is defined in G_B, hence throughout {|x|>46/k}.
It therefore meets the larger-domain condition without continuing
the old U_B through a new material. Apply §8 with eta=1/8 and the
ACTUAL M. The inequalities in S10 follow:
  ||R+K_Vv||_X<=C_Xe²+(1/8)E<=17e/64.
The auxiliary Z_0 only defines a projected target. It is not a
second physical incidence, a material preprocessing operation,
or a cost silently removed from the original residual.

A finite positive-h seed with scalar eligibility is available from
accepted0344: its old complete complex collar controls an H^(1/2)
trace on the fixed B by Cauchy estimates; the fixed B Poisson map
then controls X and Y+. That forward comparison has a constant
depending only on B,k and the original fixed collars, before design.
Choose the accepted seed accuracy below the resulting e_bar bound
and then one of its permitted positive h values. This selects a
candidate for this price theorem, not a candidate known to satisfy H.
Every q, field, operator and source in the theorem is then physical.

## 10. What this estimate still does not pay

The coefficient in S10 is not uniformly controlled over the designs.
It includes the full K_D, actual local chart bounds and support widths,
the finite continuation paths, and the true source ratio L_R.
A fixed-state estimate linear in e times those factors is not a
joint small-residual theorem when all the factors change with e.

For the one selected v, put B_f=|fhat|_(s,rho),
B_r=|rhat|_(s,rho), so B_f+B_r<=B. R18, with its unit profile ball,
would have physical phase amplitude epsilon=B_r for a full response,
and tolerance at most a fixed multiple of e/B_r. Its carrier
frequency and all three error terms must be checked at that value.
Ordinary graph and phase composition use their current q, actual
area transport, full DtN compensator and mixed Taylor terms.
All of these are outside the linear argument.

The proof has supplied no simultaneous design/h satisfying these
requirements, no complete geometry migration, and no first reentry.
The supported witness is legitimate for a finite approximation but
does not supply an exact endpoint with stationary housing. Near-ball
endpoint exclusions are therefore not contradicted.

The estimate is a mathematically explicit PRICE INPUT in the norm
the phase implementation consumes. It remains author-level and
incomplete for H. No native fact or exact counterpair is claimed.
