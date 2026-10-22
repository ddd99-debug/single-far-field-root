# Complete real-axis nonvanishing of the Dirichlet Fock normal function

Author candidate by max4, 2026-10-22. **UNVERIFIED: no fact_submit authorized
or called.** This is one unit: the exact canonical function, both entire real
half-axes, and its conditional complete-source complement consumer.

The new step is a compensated positive Airy heat-trace representation of the
illuminated amplitude. It eliminates the finite illuminated interval left in
`literature/notes/actual_glancing_source_nonvanishing_probe.md`. That advisory
report supplies motivation, not a predecessor. Its whole shadow argument is
proved independently below. All intermediate calculations stay inside this unit.

## 1. Complete statement and normalization

Let Ai be the entire Airy solution of Ai''(z)=z Ai(z), normalized by
Ai(t)~t^(-1/4)exp(-2t^(3/2)/3)/(2sqrt(pi)) as real t tends to +infinity.
Let 0<a_1<a_2<... enumerate its negative zeros as Ai(-a_n)=0. Define

    omega=exp(i*pi/3), gamma=-i*omega=exp(-i*pi/6),
    D_n=Ai'(-a_n), b_n=1/|D_n|,
    nu_0=-Ai'(0)/Ai(0)=3^(1/3)Gamma(2/3)/Gamma(1/3)>0,
    beta_0=sqrt(6/7),
    c_star=1-(beta_0/2)(1+2/sqrt(3))>0,
    C_star=1+beta_0(1/sqrt(3)-1/2).

Here Gamma in the formula for nu_0 is Euler's gamma function. A different,
explicitly defined curvature-action function Gamma_B is used in part C below.
Use the Fourier pair

    fhat(q)=(1/(2pi)) integral_R exp(-iqx)f(x)dx,
    f(x)=integral_R exp(iqx)fhat(q)dq.

For real x and y>=0 define the outgoing canonical total field by

    G_0(x,y)=exp(-ix^3/3+i*omega*x*y)
       -integral_R exp(iqx)Ai(q)Ai(y+omega^2*q)/Ai(omega^2*q)dq,
    F(x)=omega^(-1) partial_y G_0(x,0).                         (1)

The Fourier integral at the wall and its normal derivative have their tempered
oscillatory meaning. Equivalently they are the limits with a Gaussian Fourier
regularizer. For y>0 the scattered integral converges absolutely; the wall
trace is obtained as y decreases to zero. Section 2 proves that the *combined*
normal derivative has an absolutely convergent outgoing contour representation.
No separate incident/scattered contour deformation is part of definition (1).

Fix 0<theta<pi/6 and let C_theta travel from exp(i(pi-theta))*infinity to zero,
then from zero to positive real infinity. Define

    Psi(tau)=exp(-i*tau^3/3)
              integral_(C_theta) exp(-iq*tau)/Ai(omega^2*q)dq,
    H(z)=(1/(2pi*i)) integral_(upward iR) exp(z*zeta)/Ai(zeta)d zeta.
                                                                    (2)

Both define entire functions. The orientation of iR is from -i infinity to
+i infinity. The exact dictionaries are

    F(x)=(-i*omega/(2pi))exp(-ix^3/3)Psi(-x)
        =omega^(-1)H(gamma*x).                                 (3)

Thus the entire extension of F is fixed without a scalar ambiguity.

**A. Illuminated half-axis, with a stronger sector representation.** For t>0 put

    Theta(t)=sum_(n>=1) exp(-a_n*t),
    Q(s,t)=s^2*t+s*t^2+t^3/3.

For every complex s the following compensated integral converges and is entire:

    exp(s^3/3)H(-s)
      =s+nu_0+integral_0^infinity Theta(t)[1-exp(-Q(s,t))]dt.     (4)

The two terms in the bracket are never integrated separately. On
|arg s|<=pi/4, including s=0, it follows that

    Re[exp(s^3/3)H(-s)] >= nu_0+Re s.

In particular, for every real x<=0,

    Re[omega*exp(ix^3/3)F(x)] >= nu_0+(sqrt(3)/2)|x|,
    |F(x)| >= c_minus(1+|x|),
    c_minus=min(nu_0,sqrt(3)/2)>0.                             (5)

There is a finite constant C_minus such that |F(x)|<=C_minus(1+|x|) there.
The illuminated matching asymptotic is

    F(x)=exp(-ix^3/3)[2ix+O(|x|^(-2))], x -> -infinity.        (6)

No numerical root search or finite-interval enclosure is needed for (5).

**B. Entire shadow half-axis, including its endpoint.** For every real x>=0,

    Re[omega*exp(gamma*a_1*x)F(x)] >= c_star*b_1,
    c_star*b_1*exp(-sqrt(3)*a_1*x/2) <= |F(x)|
       <= C_star*b_1*exp(-sqrt(3)*a_1*x/2).                    (7)

In particular F has no real zeros. More generally, the real-part bound in
(7) holds for exp(a_1*z)H(z) on |arg z|<=pi/6, including z=0.

**C. Precise conditional actual-source consumer.** Fix the original k>0 and
unit vector d in R^2, and let e be its counterclockwise quarter-turn. Fix
0<eta<1/8 and define

    n(phi)=cos(phi)d+sin(phi)e, T(phi)=-sin(phi)d+cos(phi)e,
    h(phi)=1+eta*sin(3phi), rho(phi)=h+h''=1-8eta*sin(3phi),
    X(phi)=h(phi)n(phi)+h'(phi)T(phi).

Let B be the bounded interior of this analytic strictly convex Jordan curve,
and D_K=(K/k)B for real K>0. Let U_K solve the sound-soft scattering problem
on the complete exterior of B with incident exp(iK*d.X), coefficient exactly
one: (Delta+K^2)U_K=0, U_K=0 on the complete boundary, and
U_K-exp(iK*d.X) satisfies the outgoing two-dimensional Sommerfeld condition.
Let nu_B be the
material-to-fluid unit normal and w_K=K^(-1)partial_(nu_B)U_K on the whole wall.
The physical current for D_K and the original fixed k,d satisfies

    q_(D_K)((K/k)X)=k*w_K(X).                                 (8)

Write N=K^(1/3), epsilon=N^(-1), kappa=1/rho. At each of the two tangencies
g_1,g_2 orient arclength u into shadow, so X_g'(0)=d; set
kappa_g(u)=kappa(X_g(u)). Put

    c_g=(2kappa_g(0))^(1/3), sigma=u/epsilon,
    x=c_g^2*sigma/2, y=c_g*t/epsilon^2,
    E_g(u)=exp(iK[d.g+u]).

The complex collar point is X_g(u)+omega*t*nu_B. Its normalized physical
normal derivative is omega^(-1)K^(-1)partial_t, and the leading local current is

    w_(g,0)(u)=epsilon*c_g*E_g(u)*F(c_g^2*sigma/2).             (9)

Let

    lambda=sqrt(3)*a_1/2^(4/3),
    Gamma_g(X)=lambda integral_(path g to X) kappa^(2/3)du,
    A_sh=lambda integral_(entire shadow arc) kappa^(2/3)du,
    Gamma_B=min(Gamma_1,Gamma_2) on shadow, Gamma_B=0 on illumination.

Then Gamma_1+Gamma_2=A_sh. Choose a fixed closed shadow subarc J, contained
strictly inside shadow and containing the unique action tie in its interior.
Let w_M be the one complete finite approximation of fact_id f5e1683a4b201c5b,
with its original carriers, all recursively determined finite coefficients,
bottom lifts, normal cutoffs, illuminated and shadow seams, terminal cutoffs,
and periodic full-source comparison. Choose its finite orders in the order
specified in that fact, with the finite reserves used in section 7 below.

Assume, in addition to the accepted hypotheses of that fact, the *actual*
weighted pointwise comparison

    E_M(K)=||exp(N*Gamma_B)(w_K-w_M)||_(L infinity of entire wall)
             =o(epsilon).                                   (10)

If K is restricted to any family of scale intervals, the little-o is required
uniformly on that same family. Then for some c>0 and all sufficiently large K,

    inf_(X in boundary B outside interior J)
         exp(N*Gamma_B(X))*|w_K(X)| >= c*epsilon.              (11)

The same physical margin is multiplied by k in (8). In particular, both full
glancing neighborhoods, on both sides of each tangency, have no actual zeros
under (10). No source zero, degree, winding jump, or conclusion about the
original inverse-scattering problem is asserted on J by this theorem.

Part C uses native facts f5e1683a4b201c5b and 209e370a8eed8fc1 at their exact
accepted scopes. Their L2 estimates do not establish (10). The independently
audited U2 author candidate e92562aa3feda679 is not a predecessor here.

## 2. Combine the normal terms first; then rotate the reciprocal integral

Put A(q)=Ai(q), B(q)=Ai(omega^2*q), f(x)=exp(-ix^3/3). Since omega^6=1,
A and B satisfy the same equation v''=qv. The Airy initial values give

    A(0)A'(0)=-1/(2pi*sqrt(3)),
    A'B-AB'=A(0)A'(0)(1-omega^2)=i*omega/(2pi).               (12)

The initial values used here are Ai(0)=1/(3^(2/3)Gamma(2/3)) and
Ai'(0)=-1/(3^(1/3)Gamma(1/3)); Euler's reflection formula supplies their
product. These are the standard initial values, not a choice of incident phase.
The standard Airy Fourier identity with the convention above is

    integral_R exp(iqx)Ai(q)dq=f(x).

Distributional integration by parts gives ix*f=-integral exp(iqx)A'(q)dq.
Since omega^(-1)=-omega^2, the other normal term in (1) is
+integral exp(iqx)A(q)B'(q)/B(q)dq. Consequently their sum is exactly

    F(x)=(-i*omega/(2pi)) integral_R exp(iqx)/B(q)dq.           (13)

The outgoing distribution on the right equals its contour deformation to
C_theta. Indeed B has poles in its reciprocal only at q=omega*a_n, all on
arg q=pi/3. Rotating the negative end to arg q=pi-theta crosses none.
The Airy sector expansion makes the reciprocal decrease as
C|q|^(1/4)exp(-c|q|^(3/2)) on the rotated negative end and on the positive end.
The real negative-end integral is oscillatory with amplitude O(|q|^(1/4))
and phase derivative comparable to |q|^(1/2); its integrated endpoint is
O(|q|^(-1/4)). More explicitly, multiply the combined integrand by
exp(-h*q^2), h>0, and rotate. Since theta<pi/6, Re(q^2)>=|q|^2/2 on
the connecting sector, so this regularizer decays there. The connecting
arcs vanish, and dominated convergence on C_theta permits h to decrease
to zero. Its original real-line limit is the outgoing Fourier distribution.
Polynomial derivatives are interpreted distributionally
before the convergent contour is used. This proves the first equality in (3).

Under zeta=omega^2*q the contour starts with argument -pi/3-theta and ends
with argument 2pi/3. Rotating these ends respectively to -pi/2 and pi/2
crosses no negative real Airy zero. Both connecting sectors have uniform
reciprocal Airy decay. The Jacobian and phase are

    (-i*omega/(2pi))*omega^(-2)=omega^(-1)/(2pi*i),
    i*omega^(-2)=gamma.

This proves the second equality in (3), with the upward orientation in (2).
Along zeta=iv,

    |1/Ai(iv)| <= C(1+|v|)^(1/4)exp(-c|v|^(3/2)).

Thus H and every derivative are uniformly absolutely convergent on compact
z-sets, and H is entire. The same holds for the C_theta integral and Psi.
This argument never deforms the two original normal contributions separately.

## 3. Airy Dirichlet spectral data and an integrable boundary trace

For clarity write L=-partial_y^2+y for the positive self-adjoint Dirichlet
operator on L2(0,infinity), with domain

    {v in H2(0,infinity): v(0)=0 and yv in L2}.

Its quadratic form is integral(|v'|^2+y|v|^2)dy. Form-bounded sequences have
uniformly small L2 tails, because the tail beyond R is at most R^(-1) times
the form. Rellich compactness on finite intervals then gives compact resolvent.
An L2 solution of Lv=a v is a multiple of Ai(y-a); the other Airy solution
grows. Hence its complete simple eigenvalue list is precisely a_n, and

    phi_n(y)=Ai(y-a_n)/D_n,
    ||phi_n||_2=1, phi_n(0)=0, phi_n'(0)=1.                   (14)

The norm follows by integrating the derivative of
Ai'(y-a_n)^2-(y-a_n)Ai(y-a_n)^2, which equals -Ai(y-a_n)^2.

Several bounds needed for convergence can be established without root tables.
Put f_*(t)=Ai(-t), t>=0, and

    E(t)=f_*'(t)^2+t*f_*(t)^2, E'(t)=f_*(t)^2.               (15)

At t=a_n, E(a_n)=D_n^2. Thus |D_n| strictly increases and D_1>0, with
D_n=(-1)^(n-1)|D_n|. If 0<=y<=a_n, (15) gives
|Ai'(y-a_n)|<=|D_n|. If y>=a_n, Ai'(y-a_n) is negative with decreasing
absolute value, so its absolute value is at most |Ai'(0)|<=|D_n|. Therefore

    sup_(y>=0)|phi_n'(y)|<=1.                                (16)

For the eigenvalue count, on any interval between consecutive zeros lying
in [0,A], normalize the solution to have derivative 1 at its left zero and
to be positive until its right zero. Duhamel comparison with Y''+AY=0
shows that the next zero cannot occur before pi/sqrt(A): the sine kernel
and (A-t)Y are nonnegative up to that distance, and the free sine is positive
strictly before it. Applying this to the n-1 gaps before a_n gives

    a_n >= [pi(n-1)]^(2/3), n>=2.                            (17)

Let rho_0(y)=Ai(y)/Ai(0), which belongs to L2 and has rho_0(0)=1. It is not
in the Dirichlet domain. Green integration, with its endpoint retained, gives

    a_n <phi_n,rho_0>=phi_n'(0)rho_0(0)=1.

The inner product is the ordinary real integral in this calculation. Consequently
for Re v>0,

    e^(-vL)rho_0=sum_n e^(-a_n*v)phi_n/a_n,
    B_0(v):=partial_y(e^(-vL)rho_0)(0)
           =sum_n e^(-a_n*v)/a_n,
    -B_0'(v)=Theta(v):=sum_n e^(-a_n*v).                      (18)

The derivative series converges uniformly in y on every Re v>=r>0 by (16).
From (17), comparison with the elementary integrals after u=n^(2/3) gives,
for 0<t<=1,

    B_0(t)<=C t^(-1/2), Theta(t)<=C t^(-3/2).                 (19)

For t>=1 both are at most C exp(-a_1*t/2). These estimates hold with |v|
in place of t on any fixed closed subsector of Re v>0, after changing C.
Also |partial_y(e^(-vL)rho_0)(y)|<=B_0(Re v) for every y>=0.
All these are complete sums. In particular B_0's singularity at zero is
integrable, although Theta's is not.

## 4. Exact causal lift, normal derivative, and rotation of time

We next identify the full scattered field, rather than assuming a new selector.
For real x define the L2-valued function

    S(x,.)=-f(x)rho_0
           +integral_0^infinity e^(-gamma*t*L)f'(x-t)rho_0 dt.
                                                                    (20)

The integral converges in L2: f' grows only quadratically and the semigroup
decays exponentially. Its wall derivative also converges, uniformly on compact
x-sets and locally uniformly in y>=0, by (16)-(19). Its integral term has
zero wall trace. This last assertion also follows from (16): subtracting the
wall value of each eigenfunction bounds it by y*B_0(Re(gamma*t)), integrable
in t after multiplication by f'(x-t).

Take its Fourier transform as an L2-valued tempered distribution. The transform
of the integral is iq*(gamma*L+iq)^(-1)rho_0 times Ai(q). Therefore

    Shat(q,.)=-Ai(q)[rho_0-iq*(gamma*L+iq)^(-1)rho_0].         (21)

The bracket has wall value 1 and satisfies

    (L+omega^2*q)v=0,

because iq/gamma=omega^2*q, L rho_0=0 as a differential expression, and
the resolvent term has zero Dirichlet trace. Its normally decaying solution is
Ai(y+omega^2*q)/Ai(omega^2*q). The denominator cannot vanish for real q.
Equation (21) is exactly the scattered term of (1). This proves (20) for the
specified original field and also checks the time-selector normalization in
fact_id f5e1683a4b201c5b, clause C1, after sigma=2x at c_g=1.

Let p(z)=exp(z^3/3). Since f(x)=p(gamma*x), differentiating the complete
field at the wall using (20) yields, with z=gamma*x,

    H(z)=-z*p(z)+nu_0*p(z)
         +integral_(gamma R+) B_0(v)p'(z-v)dv.                (22)

The change of variable is v=gamma*t. The factor gamma from f' cancels
its Jacobian. Equality to H follows independently from (3). Thus there is
neither an omitted 2pi factor nor a leftover gamma multiplying the integral.

Now let x=-r, r>=0, and s=gamma*r=-z. Rotate v from gamma R+ to R+ inside
the sector -pi/6<=arg v<=0. On this sector, s+v has argument in the same
interval. Hence Re((s+v)^3)>=0 and

    |p'(-s-v)|=|(s+v)^2 exp(-(s+v)^3/3)| <= (r+|v|)^2.

The large closing arc therefore contributes at most
C R(r+R)^2 exp(-cR), tending to zero. On the small closing arc the bound
B_0(v)=O(|v|^(-1/2)) makes the integral O(delta^(1/2)(r+delta)^2).
There are no poles inside this time sector. We have proved

    H(-s)=(s+nu_0)exp(-s^3/3)
          +integral_0^infinity B_0(t)p'(-s-t)dt              (23)

on the entire illuminated ray, including r=0. This is a rotation of an
integrable boundary-trace kernel after the exact field has been identified.
It is not a continuation of the divergent shadow residue series.

Integrate by parts only after forming

    Q_0(t)=p(-s-t)-p(-s), Q_0'(t)=-p'(-s-t).

Near zero, B_0(t)Q_0(t)=O(t^(1/2)); at infinity the product tends to zero.
Since B_0'=-Theta, the integral in (23) equals

    integral_0^infinity Theta(t)[p(-s)-p(-s-t)]dt.

After division by exp(-s^3/3), this is (4). Its right-hand side is entire:
on compact s-sets the compensated bracket is O(t) near zero, and for large
t the cubic term dominates every quadratic and linear term uniformly. The
identity theorem extends the equality from the illuminated ray to all s.

If |arg s|<=pi/4, then

    Re Q(s,t)=(Re s^2)t+(Re s)t^2+t^3/3 >= t^3/3,
    Re[1-exp(-Q(s,t))]
       =1-exp(-Re Q(s,t))*cos(Im Q(s,t)) >= 1-exp(-t^3/3)>0.

Since Theta(t)>0, (4) proves A's real-part bound. For s=-gamma*x with
x<=0, s^3=i*x^3 and Re s=(sqrt(3)/2)|x|. Multiplication by omega and the
cubic phase in (3) gives exactly (5). The strict positivity of nu_0 is an
initial-value fact, not a numerical approximation.

An upper growth bound also follows directly. On the illuminated ray Re Q>=0,
so |1-exp(-Q)|<=min(|Q|,2). For r=|s|>=1, split the integral at t=r^(-2)
and use Theta(t)<=C t^(-3/2). On the small interval use
|Q|<=r^2*t+r*t^2+t^3/3; the resulting integral is at most C r. On the
remaining interval use the bound 2, again giving at most C r. Compact r
are handled by the convergent integral. This proves the upper bound in A.

## 5. Illuminated matching with a controlled remainder

This step is needed for the complete-source seam, not for nonvanishing.
For Re lambda>0 the same Dirichlet resolvent calculation, now with
rho_0-lambda*(L+lambda)^(-1)rho_0, gives

    -Ai'(lambda)/Ai(lambda)
       =nu_0+lambda sum_n 1/[a_n(a_n+lambda)]
       =nu_0+integral_0^infinity Theta(t)(1-exp(-lambda*t))dt. (24)

All sums in (24) are absolutely convergent by (17). Set s=gamma*r, r>=1,
so Re s^2=r^2/2, and subtract (24) with lambda=s^2 from (4). This gives

    exp(s^3/3)H(-s)=s-Ai'(s^2)/Ai(s^2)+I(s),
    I(s)=integral_0^infinity Theta(t)exp(-s^2*t)
                           [1-exp(-s*t^2-t^3/3)]dt.

Since Re(s*t^2+t^3/3)>=0, (19) implies the actual bound

    |I(s)| <= C integral_0^infinity
            t^(-3/2) exp(-r^2*t/2)(r*t^2+t^3/3)dt
            <= C_1*r^(-2)+C_2*r^(-5).                       (25)

The standard sector expansions of Ai and Ai' at arg(s^2)=-pi/3 give
-Ai'(s^2)/Ai(s^2)=s+O(r^(-2)), with a bounded remainder for all sufficiently
large r. They apply strictly inside their |arg z|<=pi-delta range. Together
with (25), this proves (6), with an actual remainder estimate, rather than
formal term matching. If an explicit finite threshold is wanted it can be
specified from these sector-error constants; no such threshold is needed
to cover a missing interval because (5) already holds everywhere.

## 6. All shadow residues, the derivative ratio, and Abel summation

For Re z>0 close the upward imaginary-axis integral in (2) to the left.
Here are estimates for the whole closure. Choose R_j tending to infinity by

    (2/3)R_j^(3/2)+pi/4=pi/2+j*pi,

and use the rectangle with real coordinates -R_j and 0 and imaginary
coordinates -R_j and R_j. On its horizontal sides, the principal argument
of zeta is in [pi/2,3pi/4] or its negative. The Airy sector expansion gives

    |1/Ai(zeta)| <= C R_j^(1/4)exp(-c R_j^(3/2)).

This dominates the factor exp(z*zeta) uniformly for z in any compact set.
On the left side write zeta=-R_j+iv and w=R_j-iv. The oscillatory Airy
expansion, uniform on |arg w|<=pi/4, has the form

    Ai(-w)=pi^(-1/2)w^(-1/4)
       [sin(Phi(w))+O(R_j^(-3/2)exp(|Im Phi(w)|))],
    Phi(w)=(2/3)w^(3/2)+pi/4.                                (26)

For |v|<=R_j^(-1/2), Re Phi(w) differs from pi/2+j*pi by O(R_j^(-3/2));
its imaginary part is bounded. Thus the sine has a uniform positive modulus.
For R_j^(-1/2)<=|v|<=R_j,

    |Im Phi(R_j-iv)|>=sqrt(R_j)|v|,

as follows by differentiating in v and using Re sqrt(R_j-iv)>=sqrt(R_j).
The inequality |sin(a+ib)|>=|sinh b| now dominates the error in (26).
Both regions give, for some fixed c,C>0,

    |1/Ai(-R_j+iv)| <= C R_j^(1/4)exp(-c sqrt(R_j)|v|).        (27)

In particular the left line contains no pole for all sufficiently large j.
If z stays in a compact subset of Re z>0, its whole left-edge integral has
absolute value at most

    C R_j^(1/4)exp(-R_j Re z)
      integral_(-R_j)^(R_j)exp[-(c sqrt(R_j)-|Im z|)|v|]dv
      <= C_z R_j^(-1/4)exp(-R_j Re z),

which tends to zero. The top and bottom integrals are bounded by a polynomial
times exp(-c R_j^(3/2)+C_z R_j), also tending to zero. Residue orientation
is positive. Every enclosed simple pole contributes exp(-a_n*z)/D_n, so

    H(z)=sum_(n>=1)exp(-a_n*z)/D_n, Re z>0.                  (28)

Absolute locally uniform convergence follows from (17) and b_n<=b_1. This
also checks the exact shadow launch: F(x)=omega^(-1)sum exp(i*omega*a_n*x)/D_n
for x>0. The residues involve D_n, not D_n squared.

We now prove the required quantitative two-root ratio without a table.
With f_* as in (15), put xi=2t^(3/2)/3 and v(xi)=t^(1/4)f_*(t). Direct
differentiation yields

    v''+(1+5/(36xi^2))v=0.

Define a continuous Pruefer angle by v=R sin(theta_0), v'=R cos(theta_0).
Near zero v is a positive constant times xi^(1/6), hence theta_0 tends to
zero (indeed theta_0~6xi). Its derivative satisfies

    theta_0'=1+[5/(36xi^2)]sin(theta_0)^2.

It exceeds 1 away from the discrete zeros. The second zero has angle 2pi,
so its xi coordinate is strictly less than 2pi. Therefore

    a_2^(3/2)<3pi.                                         (29)

The same reasoning for the nth zero gives a_n^(3/2)<3pi*n/2. In particular
sum_n 1/a_n diverges, so Tonelli's theorem shows that Theta is not integrable
at zero. The compensation in (4) is essential, rather than just convenient.

Normalize f_* on [a_1,a_2] so Y(a_1)=0, Y'(a_1)=1, Y>0 inside. With
b=a_2, its Duhamel equation is

    Y(a_1+tau)=sin(sqrt(b)*tau)/sqrt(b)
       +integral_0^tau sin(sqrt(b)*(tau-r))/sqrt(b)
                       *(b-a_1-r)*Y(a_1+r)dr.

If a_2-a_1<pi/sqrt(b), evaluation at its first zero contradicts positivity
of the first term and nonnegativity of the integral. Thus the gap is at
least pi/sqrt(b), and on that initial subinterval
Y(a_1+tau)>=sin(sqrt(b)*tau)/sqrt(b). Integrating (15) then gives

    D_2^2/D_1^2-1=integral_(a_1)^(a_2)Y(t)^2dt
       >=pi/(2a_2^(3/2))>1/6,
    b_2/b_1<sqrt(6/7).                                     (30)

Define the right-continuous partial sum

    A_0(u)=sum_(a_n-a_1<=u)1/D_n, u>=0.

The signs alternate starting positive, and magnitudes decrease strictly by
(15). Thus b_1-b_2<=A_0(u)<=b_1 for every u>=0. Termwise integration in
Re z>0, justified by the absolute series, gives

    exp(a_1*z)H(z)=z integral_0^infinity exp(-z*u)A_0(u)du.

For m=b_1-b_2/2 this yields the disk estimate

    |exp(a_1*z)H(z)-m| <= (b_2/2)*|z|/Re z.                 (31)

On |arg z|<=pi/6 the real part is at least
b_1-(b_2/2)(1+2/sqrt(3)), which is at least c_star*b_1 by (30).
The modulus is at most b_1+(1/sqrt(3)-1/2)b_2<=C_star*b_1.
The positive constant is checked exactly:

    [(beta_0/2)(1+2/sqrt(3))]^2=1/2+2sqrt(3)/7<1,

because 48<49. Continuity of the entire H supplies z=0. Substituting
gamma*x proves (7). No limit of (28) with Re z<0 was used anywhere.

## 7. Transfer to the complete actual complement, under the stated C0 premise

For the fixed body in C, rho>0, so the displayed support curve is an embedded
strictly convex analytic boundary, with connected bounded interior and connected
exterior. Scaling preserves all original geometric requirements. Rescaling the
physical Helmholtz equation and its material-to-fluid normal gives (8).

The exact field definitions, fixed-order estimates, and complete periodic
residual used next are those of fact_id f5e1683a4b201c5b, clauses C1-C11,
G1-G4 and proof sections 2-7 and 9. Their weighted inverse is
fact_id 209e370a8eed8fc1. We retain one such approximation throughout.
Write c(u)=(2kappa(u))^(1/3). The change of variables in (9) changes its first
canonical field into (1), since c_g^3=2kappa_g(0). Also
K^(-1)partial_t=epsilon*partial_(t/epsilon^2), so its physical derivative is
exactly epsilon*c_g*omega^(-1)partial_y. This proves (9), including its
phase and scalar normalization.

The minimum action weight agrees locally with the branch issuing from that
tangency. With d_(1,g)=sqrt(3)*a_1*c_g^2/4,

    N*Gamma_B=d_(1,g)*sigma+O(epsilon*sigma^2)

on the logarithmic shadow part. Hence the exponential in (7) agrees with
the actual weight up to 1+o(1), uniformly for sigma<=2D log K.

The finite-order choices are important. First fix the desired bulk accuracy
and a reserve T. Choose D using the positive first-to-second Airy spectral gap.
Choose the local and transport order J_0 large enough to absorb the finite
K^(C_D) action cost on 0<=sigma<=3D log K. Then fix one polynomial exponent
P covering every retained local wall coefficient and the needed Taylor
remainders. Reduce delta so 0<delta<1/8 and delta*P<1. Set
rho_K=epsilon^(1-delta), and then choose the reflected GO order and normal
cutoff constants as in the accepted fact. No order is changed after K grows.

On the illuminated local interval -5epsilon^(-delta)<=sigma<=0, every
retained higher coefficient has the bound C(1+|sigma|)^P. Thus its current
relative to epsilon*(1+|sigma|), the lower bound supplied by (5) and (9),
is at most C epsilon^(1-delta*P), tending to zero. The finite Taylor
remainder of the exact incident field is covered by the same reserve.
The bottom lift has zero wall normal derivative. In particular the entire
illuminated glancing core, including every former finite unresolved interval,
has current modulus at least c epsilon*(1+|sigma|).

On the compact part of the shadow glancing core, (7) and local smoothness
make all higher current terms o(epsilon) after weighting. For sigma>=2,
the accepted full coefficient decomposition is

    G_(g,j)=exp(-gamma*a_1*c_g^2*sigma/2)W_(g,j)(sigma,y_old)+R_(g,j),

where W_(g,j) is polynomial in sigma and the full complement R_(g,j) has
a strictly faster exponential rate, with every fixed normal derivative and
moment required here. The one-dimensional trace inequality applied to its
normal derivatives gives the same wall derivative bound. Thus on the whole
0<=sigma<=2D log K the weighted higher currents are bounded by
o(epsilon), in fact C epsilon^2(1+log K)^P plus the paid Taylor remainder.
Combining with (7) gives weighted margin c epsilon on this entire shadow core.
This uses the whole leading F, not its first pole near sigma=0.

Both seams require comparison of complex values. On the illuminated seam
u is comparable to -rho_K, and sigma tends to -infinity. Formula (6) gives

    epsilon*c_g*E_g*F(c_g^2*sigma/2)
      =2i*kappa_g(0)*u*E_g*exp(-ix^3/3)*(1+o(1)).

Geometry gives d.nu_B=kappa_g(0)u+O(u^2), and
K[d.X_g(u)-d.g-u]=-x^3/3+O(epsilon*sigma^4).
The final error tends to zero since delta<1/8. Therefore this is the same
complex leading value 2i(d.nu_B)exp(iK*d.X) as the full reflected GO field.
Its GO correction relative to that value is O((K|d.nu_B|^3)^(-1))
=O(K^(-delta)) on the seam, and its remaining finite terms are smaller.
Every cutoff mixture consequently keeps a margin c*rho_K there. Farther
inside illumination the same GO expression has margin c|d.nu_B|,
which is at least c*rho_K where it meets the local fields.

On the shadow seam D log K<=sigma<=2D log K, the accepted matching of
the finite polynomial profiles retains the exact launch. At leading order,

    partial_(y_old) a_(g,0)(u,0)
       =c(u)^(3/2)/(D_1*sqrt(c_g)),

which tends to c_g/D_1 at the tangency. The frozen/exact phase difference
is O(epsilon*sigma^2), the coefficient difference is O(epsilon*sigma), and
the full spectral complement relative to the first mode is
O((1+sigma)^P exp(-(d_(2,g)-d_(1,g))*sigma)). These all tend to zero on
the seam. Every higher finite coefficient and matched Taylor remainder has
already been retained and is smaller by the fixed-order reserves. Thus both
fields are the same nonzero complex branch times 1+o(1), and their cutoff
mixture preserves the weighted margin c epsilon. This argument includes
the full normal complement needed for the matching statement.

Finally consider the remaining shadow complement of J. The difference
|Gamma_1-Gamma_2| has a positive minimum Delta_J there: its derivative
along either consistently oriented shadow arc has magnitude
2lambda*kappa^(2/3), so there is exactly one tie, in the interior of J.
Each finite branch is exactly of the form

    z_g=epsilon*B_g(X,N)*exp(-N*Gamma_g(X))
        *exp(iK[d.g+u_g]+i*mu*N*S_g),
    S_g=integral_(path g to X) kappa^(2/3)du,
    mu=a_1/2^(4/3),
    B_g=sum_(j=0)^(J_0)epsilon^j*b_(g,j),
    b_(g,0)=omega^(-1)c(u_g)^(3/2)/(D_1*sqrt(c_g)).            (32)

The leading coefficient has a positive modulus minimum on the complete fixed
arc, and the higher coefficients are uniformly bounded there. The longer
branch has modulus relative to the shorter at most C exp(-N*Delta_J),
so the complete sum has weighted modulus at least c epsilon. The shorter
branch's terminal cutoff equals one; any suppressed long branch has a fixed
action gap. At an action tie both branches would be retained, but that point
is in J and no lower bound is inferred there. This preserves their original
relative phases throughout the argument.

These regions and their seams cover the whole wall outside interior J.
They prove the analogue of (11) for the complete finite w_M. Subtracting
(10) proves (11) for the actual w_K, uniformly on the same scale ranges.

The precise actual comparison retained from the accepted facts is

    e_K=U_c-V_M=zeta_b*(s_c-S_M) in D_(b_K),
    P_K e_K=[P_K,zeta_b](s_c-S_M)-zeta_b P_K S_M,
    ||exp(N Gamma_B)P_K e_K||_2<=C_M K^(-M),
    b_K=c_b*A_0*log K/N.                                    (33)

Here s_c is the complete continued scattered layer for the original plane,
D_(b_K) has periodic tangential coordinate and zero traces at both normal
ends. With ell denoting a global wall arclength coordinate, the exact operator is

    A(ell,t)=1+omega*kappa(ell)*t,
    P_K=-omega^(-2)A^(-1)partial_t(A partial_t)
         -A^(-1)partial_ell(A^(-1)partial_ell)-K^2,

the operator of fact_id 209e370a8eed8fc1. The cutoffs and U_c,V_M in (33)
are exactly those defined in fact_id f5e1683a4b201c5b, clause G2.
No complete lap or return is omitted from (33). That fact yields the weighted
L2 normal error with its K^(A_0*Gamma_*)/log K loss. It does not yield (10)
by a pointwise inference. Establishing (10) or importing a separately accepted
result that implies it remains the first unpaid actual-source arrow.

At the two tangencies the local direction into shadow is opposite relative
to a fixed global wall orientation. Any later degree calculation must keep
this distinction. For the displayed asymmetric support body, kappa'_g=0
at both tangencies because rho_phi=-24eta*cos(3phi) vanishes at phi=+/-pi/2.
Neither assertion is needed for (5)-(11), and no transverse unfolding or
simple-zero assertion has been inserted in their place.

## 8. Stress tests, sources, and exact status

The main vulnerable transitions have been checked within the proof:

- The lift rho_0 has nonzero boundary value and is never placed in the
  Dirichlet operator domain; the boundary term is exactly 1/a_n.
- The normal derivative uses the uniform estimate |phi_n'|<=1, so the
  small-time trace singularity is t^(-1/2), which is integrable.
- Rotation is performed on B_0(v)p'(-s-v), after identifying the original
  field. The sign of Re((s+v)^3) is checked on the entire intervening sector.
- Integration by parts uses a compensated difference. Splitting (4) into
  separate integrals of Theta would be invalid because its integral diverges.
- The sector inequality uses both Re s>=0 and Re s^2>=0. It is not asserted
  on arbitrary rays, and real PF-infinity positivity is never rotated.
  For a concrete test of the wider claim, s=2i and t=1/2 give
  Re[1-exp(-Q)]=1-exp(47/24)cos(1/2)<0: cos(1/2)>=7/8 and
  exp(47/24)>=71/24. Thus the positive-half-plane-only argument would fail.
- The full shadow series is used only on Re z>0. Its complete tail remains
  inside the Abel disk; endpoint continuity supplies zero.
- The two actual seams compare complex fields with their original carriers.
  An L2 residual, a sum of moduli, or the nonvanishing of each branch would
  not by itself justify the final pointwise assertion.

External analytic inputs are limited to the following primary Airy formulas.
For every fixed delta>0, on |arg z|<=pi-delta the normalized Ai and Ai'
have their usual leading exponential expansions with relative O(|z|^(-3/2))
errors. On |arg w|<=pi/4 the oscillatory expansion of Ai(-w) is (26), with
its uniform exponentially weighted error. Ai is entire, all its zeros are
negative real, and their simplicity also follows from ODE uniqueness. The
initial values and Fourier identity are those stated in section 2. These
are [DLMF 9.2](https://dlmf.nist.gov/9.2),
[DLMF 9.7.5, 9.7.6, 9.7.9](https://dlmf.nist.gov/9.7), and
[DLMF 9.9(i)](https://dlmf.nist.gov/9.9), with principal branches. The proof
uses no floating Airy root table. NIST's sign convention lists the negative
zeros themselves; this unit denotes their positive moduli by a_n.

The outgoing Fourier convention and contour are checked against Victor
Dominguez, Ivan G. Graham and Valery P. Smyshlyaev, *A hybrid numerical-
asymptotic boundary integral method for high-frequency acoustic scattering*,
Numerische Mathematik 106 (2007), 471-510, DOI
[10.1007/s00211-007-0071-4](https://doi.org/10.1007/s00211-007-0071-4),
Theorem 5.1, equation (5.3), Remark 5.2 and Figure 2. Its full source is
`literature/papers/dominguez-graham-smyshlyaev-2007.pdf` and corresponding
text. The exact dictionary in (3) is derived here, not taken from an unspecified
coefficient in that paper's asymptotic statement.

David P. Hewett, *Tangent ray diffraction and the Pekeris caret function*,
[arXiv:1404.6370v2](https://arxiv.org/abs/1404.6370v2), 2015-01-22,
sections 2.1, 2.3 and Appendix B, supplies independent normalization and
forked-contour checks. The caret integral with 1/Ai^2 is not our normal function.
The only Airy identities used from its notation are consistent with the
explicit formulas above, including its Appendix B equation (44).

Fadoua Balabdaoui and Jon A. Wellner, *Chernoff's density is log-concave*,
[arXiv:1203.0828v2](https://arxiv.org/abs/1203.0828v2), 2014-02-05,
(1.4), Proposition 2.2 and its proof, and section 3 were read as a positivity
lead. Their real PF-infinity result is not used as a premise. Piet Groeneboom,
Steven Lalley and Nico Temme, *Chernoff's distribution and differential equations
of parabolic and Airy type*, [arXiv:1305.6053v2](https://arxiv.org/abs/1305.6053v2),
2013-12-17, Theorem 1.1 and sections 1-2 through Lemma 2.2, were read for the
first-passage/Airy semigroup mechanism. No probabilistic theorem is needed in
(4): its causal lift, spectral expansion and contour rotation are proved here.
Current arXiv version pages were checked; v2 is the latest listed for all three.
The theorem-search queries did not return a directly applicable theorem;
this is a limitation of retrieval, not a nonexistence claim.

The only native predecessors of part C are the exact scopes identified above.
The canonical proof is self-contained apart from the enumerated primary Airy
formulas and elementary spectral theory. No author finding is used as a fact.
The complete result still requires independent review and native verification.

This closes the canonical finite-interval gap at AUTHOR level. It does not
establish the actual pointwise premise (10), the U2 degree on J, endpoint
full-wall nonvanishing, or a winding jump. R016/R017's complete isolated
rank-two kernel and both nonzero full-source hypotheses therefore remain at
their original scope. The C093-C095 complete-original-source architecture
motivates retaining (33); no three-dimensional formula or modified incident
p+h construction is imported. This is auxiliary U3 progress, not an original
counterexample or a proof of general fixed-plane uniqueness.
