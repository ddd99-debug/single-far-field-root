## 3. Both glancing points, trace, and the original complex square

At the upper point use theta=pi/2+u/N; at the lower use
theta=-pi/2-u/N. In both coordinates u>0 is shadow. Fact459d gives,
uniformly on each fixed u interval and |z|<=Z,

    N d.Y_j=r_j u+o(1), e.Y_j=+r_j+o(1) at the top,
    N d.Y_j=r_j u+o(1), e.Y_j=-r_j+o(1) at the bottom,
    N(a.n)=u+z/t+o(1) at the top,
    N(a.n)=u-z/t+o(1) at the bottom,
    ds_Y=(r_j+o(1))du/N.                                 (17)

In particular N times the glancing longitudinal displacement is O(NE^2)
and tends to zero. This is where the same459d balancing is essential.
An arbitrary O(E) longitudinal displacement would not suffice for every
other scale considered in the project.

The trace integrand of N^4 Pi therefore tends at the two ends to

    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.
                                                                  (18)

All normal factors retain their signs. In the real matrix encoding the
complex square is

    chi(Pi_j)=integral exp(2tN a.Y_j)(a.n)
                         exp(2iK d.Y_j)V_j^2 ds_Y.        (19)

On a compact u interval the phase derivative in (19) is
2K rho_(K,j)cos(u/N)/N, up to the orientation already fixed, and has
absolute value >=cN^2. The scaled amplitude and its first u derivative
are bounded by (10). Integration by parts with a smooth cutoff therefore
gives O(N^(-2)). A nonsmooth interval follows by smooth approximation,
since the trace absolute value bounds the complex-square absolute value.
No glancing phase was rotated away. The upper and lower oscillations are
handled separately; no cancellation between them is assumed.

Substitution y=-b_r u in (18) gives

    integral exp(2tr u)|A_r(u)|^2 du=(4/b_r^3)J(p)=8J(p)/r,
    integral u exp(2tr u)|A_r(u)|^2 du=(2/b_r^4)J'(p).

Thus (18) integrates to 2H_r(t,z). Vanishing of (19) and the exact
identity

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]]

give the scalar matrix in (2), once the complete tails have been paid.

## 4. Complete tails and the precise conditional transfer

Fix I=[t_0,T] as in A. On the illuminated side put v=-u/N>=0.
Near either endpoint,

    exp(2tN a.Y)<=C_Z exp(-c t_0 N v),
    |a.n|<=C_Z(v+N^(-1)), |V|<=C(v+N^(-1)+K^(-1)).

After multiplication by N^4 the illuminated integrals outside
|u|<=R have a common bound tending to zero as R->infinity. For example
a constant times integral_R^infinity (1+v)^3 exp(-c t_0 v)dv
works after the scaled change of variable. The compact illuminated
remainder is O(N^4 exp(-cN)). These estimates bound trace and chi.
The small shadow portion where a.n<0 is contained in |u|<=C_Z/t_0.
It is controlled by the same local expansion.

Condition(T) now controls the rest of both shadow arcs absolutely.
First take K->infinity on fixed scaled intervals by Section3, then
R->infinity. The Fock tail is integrable uniformly for t<=T<t_c(r_+)
by (11). This proves (2).

For necessity, take R>C_Z/t_0, with the constant enlarged to account
for the bounded radii. On the shadow portion ell>R/N one has a.n>0
for all sufficiently large K. Its absolute trace tail is its signed
trace tail. Subtract the compact glancing contributions and the
illuminated contributions from the asserted complete trace limit.
The first converge by Section3 and the illuminated tails vanish as just
proved. The remaining limiting nonnegative trace tail is exactly the
tail of the integrable function (18). It tends uniformly to zero as
R->infinity. This proves(T), including uniformity.

To prove that(W_gamma) suffices, choose T<gamma and
T<t_c(r_+). On shadow, the arclength inequality from its nearer
tangency and459d's glancing positions give

    exp(2tN a.Y)<=C_Z exp(2TN ell).                        (20)

For ell>DlogK/N the complete actual tail is bounded, after multiplication
by N^4 and using |a.n|<=1, by

    C_Z K^(mu+4/3-2(gamma-T)D).                           (21)

Choose D once so that the exponent is <-2. On the remaining logarithmic
strip use a sufficiently long finite expansion(10). Its additive
remainder in the weighted squared-current norm is made o(N^(-4))
by choosing M after D; cross errors are bounded by Cauchy--Schwarz.
The leading term has the limiting profile(15). Each higher term has an
extra negative power of K times a fixed polynomial in logK. The geometric
errors are bounded by a constant times

    (logK)^B [N^(-1)+E+NE^2],                             (22)

after multiplication by N^4 and integration; B is fixed by the chosen
truncation. On shadow, the strict inequality T<t_c(r_+) leaves an
integrable exponential margin. On illumination the strict t_0>0 does
the same. A source remainder of arbitrarily high algebraic order can
therefore be selected to dominate every fixed weight loss on this
logarithmic strip. Phase integration by parts costs at most another
fixed polynomial in logK divided by N^2. Equations(21)--(22) tend to
zero. This gives a quantitative error modulus on every compact I.

This proof uses the exact hypothesis(W_gamma), not the unverified proof
of that hypothesis in W11. AcceptedW10 a857c2f17dbf9392 supplies a
sub-Airy band but does not imply(W_gamma) or(T) for any fixed t>0.

## 5. A complete actual-current barrier at the first pole

Let j be fixed and put r=r_j, b=b_r, tc=t_c(r). On the entire negative
signed set {a.n<0}, (16) and the illuminated estimates of Section4 give

    ||N^4 integral_(a.n<0) exp(2tN a.Y)(a.n)
                         Q(w)Q(w)^T ds_Y||<=C_(t,Z).     (23)

Indeed the negative signed set consists of illumination and a shadow
strip of width O_Z(N^(-1)); the latter is handled by (15). The bound is
uniform for bounded z and for t in any compact subset of (0,infinity).
Every other part of the full boundary matrix is positive semidefinite.

The simple first Airy pole and (11) give, as u->+infinity,

    |A_r(u)|^2=(1/(b^2 Ai'(-a_1)^2))
                     exp(-2beta b u)(1+O(exp(-eta b u))). (24)

On any strip u_0<=u<=DlogK with D fixed, Section2 transfers this as a
relative asymptotic for the ACTUAL squared current N^2|V|^2. The entire
finite expansion and its algebraic remainder are retained in making this
comparison. Geometric errors in the exponent and in the pole argument are
O((logK)^C/N+E(logK)^C+NE^2)=o(1). In particular the O(E) radius
change of the actual wall does not shift the logarithmic threshold.

At t=tc use a smooth cutoff in u which is one on
[2u_0,(D/2)logK], zero below u_0 and above DlogK, and lies in [0,1].
For large u_0 all signed normal factors on it are positive uniformly in
|z|<=Z. The spatial exponential and the decay in(24) cancel. Its scaled
trace is bounded below by c_Z integral_(2u_0)^((D/2)logK)u du,
and hence by c'_Z(logK)^2.

For its complex square, keep the entire canonical Psi in the amplitude
and the original 2K d.Y as the phase. The phase has first derivative
>=cN^2. Equation(11) bounds the weighted canonical amplitude and its
derivative by fixed polynomials in logK, including the cubic oscillation.
Integration by parts
shows chi=o((logK)^2). Relative source errors give the same bound without
differentiating any unproved remainder. Matrix reconstruction makes the
cutoff matrix >=c''_Z(logK)^2 I_2. Adding all positive portions and
subtracting(23) proves(3).

For t>tc use a fixed smooth nonzero nonnegative cutoff translated to
the interval [DlogK-1,DlogK]. The scaled trace on this interval is at
least

    c_Z logK exp(2r(t-tc)DlogK)
             =c_Z logK K^(2r(t-tc)D).                    (25)

The ratios of its weighted amplitude and derivative to this lower bound
have at most polynomial logarithmic growth. The original phase derivative
is again >=cN^2, so chi/trace=o(1). Relative source errors also tend to
zero. Given A_*, choose D so that 2r(t-tc)D>A_*+1, then choose the
finite expansion order M for this D. Subtraction of(23) gives(4).
The choice of a higher M for a fixed D does not change the physical
source, sequence or problem.

Finally, if(W_gamma) held with gamma>tc and exponent mu, the same
unit-width logarithmic strip would contribute at least

    c N^(-3) exp(2r(gamma-tc)DlogK)
      =c K^(-1+2r(gamma-tc)D)                            (26)

to its nonnegative left side. Choose D with
-1+2r(gamma-tc)D>mu. This contradicts(W_gamma). Thus its maximal
possible exponential rate is at most tc, even with arbitrary polynomial
loss. This is a local necessary ceiling; it is not a theorem attaining
that rate or excluding an earlier nonlocal action obstruction.

## 6. Fourier norm and the Airy covariance identity

Since all zeros of A are alpha_n=a_n exp(i pi/3), the horizontal line
Im zeta=p meets none for 0<p<beta. On this line A(zeta)^(-1) is
square integrable. At the negative end its modulus is a polynomial times
exp(-p sqrt(|x|)); at the positive end it decreases like
exp(-2x^(3/2)/3). These follow from the outgoing Airy asymptotics and
hold with derivatives on compact p subintervals.

Contour deformation in DGS(5.3), followed by Fourier Parseval, gives

    exp(-pu) exp(iu^3/3)Psi(u)
       =integral_R exp(-ixu)/A(x+ip) dx,
    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.

Since |a_0|=4pi this is(5). The cubic has modulus one on the real
u-axis, so it cannot be discarded before checking that fact. Decay at
both ends justifies the contour limits and Parseval by first truncating
and then using the weighted L2 limits.

For the differential identity write m(x,p)=A'(x+ip)/A(x+ip)=a+ib,
H(x,p)=|A(x+ip)|^(-2), and use brackets for expectation under the
probability density H/integral H. All following integrations by parts
have zero boundary terms by the preceding decay. Analyticity gives

    H_x=-2aH, H_p=2bH,
    J'/J=2<b>, J''/J=4<|m|^2>, <a>=0.                    (27)

For the second formula, if g=1/A, then
partial_p^2 integral|g|^2=4 integral|g'|^2; integrate the x derivative
twice and use holomorphicity. The Riccati equation m'=x+ip-m^2 gives
b_x=p-2ab. Integrating b_x H by parts also gives 2 integral abH.
Therefore

    <ab>=p/4.

Cauchy--Schwarz and the arithmetic-geometric mean yield

    <a^2>+<(b-<b>)^2> >=2|<a(b-<b>)>|=p/2.

Together with(27) this proves (logJ)''>=2p. It also proves J''>0.
No statistical or positivity assumption on a Fourier inverse was used.

Let q=pJ'/J and s=p^2J''/J. The identity implies

    s>=q^2+2p^3.                                        (28)

Two sufficient sign criteria follow without numerics:
if -12<=q<0 then C(p,w)>0 for every w; and if q>=1/2 the same holds.
For the first, use w tanh(2w)<=|w| and q<0, complete the square in |w|,
and obtain C/J>=2s-q-25q^2/12>=4p^3-q-q^2/12>0.
For the second use C/J>=2s-q>=2q^2-q, with strictness from(28).
If q>=0 and p>(1/32)^(1/3), (28) also gives
C/J>=2q^2-q+4p^3>=-1/8+4p^3>0.
These criteria do not establish that the remaining parameter regions
are empty for the actual Airy norm. That is an exact remaining sign gap.

## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof

From(11), f(u)=u^2+O(u^(-1)) as u->+infinity, and its negative tail
is exponentially decreasing. Splitting at u=1 and differentiating the
absolutely convergent Laplace integral gives as p->0+,

    J(p)=1/(4p^3)+O(log(2+1/p)),
    J'(p)=-3/(4p^4)+O(p^(-1)),
    J''(p)=3/p^5+O(p^(-2)).                              (29)

For example the first error is bounded by C integral_1^infinity
exp(-2pu)du/u plus a bounded compact/shadow part; the differentiated
errors follow by inserting u and u^2. Equations(1),(7),(29) give(9).
The elementary geometric derivative from accepted a857c2f17dbf9392 is

    partial_r F_r(z)=r^(-4)[(9/4+r^2z^2)cosh(2rz)
                                      -(5/2)rz sinh(2rz)]
                     >=11/(16r^4).

On 1<=r<=2 this has a fixed positive lower bound. Choose t_s(Z) so
the error in the differentiated relation(9) is smaller than half that
bound. This proves(8), with a threshold chosen by a radius-derivative
comparison independent of epsilon. It also quantitatively recovers the
small-t GO limit and the already claimed small-t band where its separate
actual-source hypothesis is available.

The residue of 1/A at alpha_1 is 1/A'(alpha_1), whose modulus is
1/|Ai'(-a_1)|. Thus, with c_1=1/(4 Ai'(-a_1)^2)>0,

    f(u)=c_1 exp(2beta u)(1+O(exp(eta u))), u->-infinity,
    J(p)=c_1/[2(beta-p)]+O(1),
    J'(p)=c_1/[2(beta-p)^2]+O(1),
    J''(p)=c_1/(beta-p)^3+O(1).                           (30)

The O(1) terms and their displayed derivatives are bounded up to beta
from below, because the next outgoing pole leaves a strict exponential
gap and the illuminated part still has a fixed positive Laplace weight.
In particular J diverges at beta, and its defining integral diverges
for p>=beta. Equations(1),(30) show

    H_r(t,z)=2c_1 cosh(2rz)/[b_r(beta-p)^2]
                      +4c_1 z sinh(2rz)/[t(beta-p)]+O_Z(1).

As t->t_c(r_+) from below, p_(r_+)->beta while
p_1->beta/(1+epsilon)^(2/3)<beta. The inner profile is bounded on
that limit, and the outer leading term is uniformly positive. This
proves the stated canonical sign near the outer first-pole threshold.

The whole middle interval remains a separate sign question. Convexity
of J, a first-pole singularity, and positivity of f do not suffice by
themselves. For example set p_0=beta/2 and take a positive Laplace measure
with a very large atom at u=20/p_0, in addition to any fixed background
with u^2 illuminated growth and exp(2beta u) negative tail. At p=p_0 its normalized moments
approach q=-40,s=1600 as the atom mass grows. At w=16,

    C/J -> 6312-6400 tanh(32)<0.

The inequality follows from tanh(32)>1-2exp(-64)>6312/6400.
A smooth bump in place of the atom gives the same strict sign by
continuity. This is only a counterexample to a generic positive-Laplace
inference. It is not the Fock function, an actual source, or a physical
counterexample. Specific Airy information beyond unsigned positivity is
needed for the unproved middle sign.

## 8. The exact first formal action threshold of these reference bodies

This section is a geometric calculation for the specified first-mode
action. It does not assert a sharp actual-current formula. Set
lambda=beta/2^(1/3). For a shadow path starting at either tangency and
parametrized by its positive shadow angle v in [0,pi], let rho(v) be the
reference radius and define

    X_d(v)=integral_0^v rho(u)cos(u)du,
    S(v)=integral_0^v rho(u)^(1/3)du,
    A_t(v)=t X_d(v)-lambda S(v).                         (31)

For these reference bodies X_d is exactly d.X, since its tangency
value is zero. S=int rho^(-2/3)ds is the first-mode action along that
oriented path. At v=pi the other tangency has X_d=0. Both paths to
every shadow point are covered by v in [0,pi].

For the outer body write R=1+epsilon. On 0<=v<=pi/2 its radius is

    rho_+(v)=R+epsilon sin(v)^2
        [89/2-(931/8)sin(v)^2+(567/8)sin(v)^4]
             <=R+(89/2)epsilon sin(v)^2.

The inequality holds because the sum of the last two terms in the
bracket is nonpositive for sin(v)^2 in [0,1]. Since
(89/2)epsilon/R<3/4 and (1-x)^(-3/4)>=1+3x/4 for 0<=x<1,

    rho_+(v)^(2/3)cos(v)<=R^(2/3),                       (32)

strictly for 0<v<pi/2. For v>=pi/2 the inequality
rho^(1/3)>=R^(-2/3)rho cos(v) holds simply because its right side is
nonpositive. Integrating proves lambda S(v)>=t_c(R)X_d(v),
strictly at every v>0 with X_d(v)>0.

For the inner body, on either path rho_-(0)=1. From
rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)] one has
|partial_v rho_-|<=500delta. Hence for 0<=v<=pi/2,
rho_-(v)<=1+500delta v. The inequalities log(1+x)<=x for x>=0
and log cos(v)<=-v^2/2 give

    log[rho_-(v)^(2/3)cos(v)]
       <=(1000delta/3)v-v^2/2<=500000delta^2/9
       <=500000epsilon^2/1024 < (2/3)log(1+epsilon).       (33)

The last strict inequality uses epsilon=1/1000 and
log(1+epsilon)>=epsilon/(1+epsilon):
500000epsilon^2/1024=0.00048828125 is smaller than
2epsilon/[3(1+epsilon)]. No approximation to a root is needed.
Thus (32), with a strict margin, also holds for the inner radius, and
the integration argument applies to both inner shadow paths.

Consequently the first zero of a NONTRIVIAL formal action maximum,
among both reference bodies and both paths, is exactly t_c(R): all
A_t(v)<0 for v>0 and t<=t_c(R), while for t>t_c(R) the outer action
is positive at sufficiently small v>0 because

    X_d(v)=Rv+O(v^3), S(v)=R^(1/3)v+O(v^3).

The infimum lambda S/X_d is attained as a tangency limit, not at a
fixed shadow point. The notation at t=t_c(R) means zero limiting
action at tangency; every fixed positive-v action remains negative.

The exact459d perturbations do not create a limiting earlier threshold.
Their radii and a fixed number of derivatives differ by O(E). On either
shadow path the changes in X_d-X_d(0) and S are O(Ev). On [0,pi/2]
the derivative integral defining X_d is uniformly comparable to v;
on later parts where X_d is small the ratio S/X_d is large. Thus the
infimum ratio changes by O(E), with its limit t_c(R). The tangency
displacements themselves are O(E^2), and their weighted contribution
N O(E^2) tends to zero. This addresses the SAME sequence, without
reselecting a weight-dependent balance root.

This proves the formal action geometry supporting the first-pole
threshold. It does not prove that the actual complete current has that
action or its error estimate. In particular it cannot discharge(T).

## 9. Source scope and verification status

There are three distinct thresholds. The actual hypothesis(W_gamma)
supplies a complete-source limit for T<gamma. The canonical local profile
has first pole t_c(r_+). Section5 proves an actual failure of finite
N^4 scaling at and beyond that local threshold, without(W_gamma).
Section8 excludes an earlier maximum for the SPECIFIED formal first-mode
actions of these reference bodies, with an O(E) threshold change under
the exact perturbations. Additional actual-source control is required to
transfer that geometric calculation; convergence of a local bilateral
integral alone does not supply such control.

The missing source assertion can be specified without asking for a lower
two-path formula. On each actual shadow let Gamma_K be lambda times the
smaller of the two curvature actions int rho_(K,j)^(-2/3)ds from its
actual tangencies, and put Gamma_K=0 in illumination. A sufficient sharp
upper interface is: for every fixed eta in (0,1), there are C_eta and
a finite mu_eta with

    integral exp(2(1-eta)N Gamma_K)|w_j|^2 ds_Y
                       <=C_eta K^(mu_eta).                (W_action)

For T<t_c(R), choose eta with 1-eta>T/t_c(R). Section8 and the
O(E) perturbation bounds give
(1-eta)Gamma_K-T d.Y_j>=c_T ell_j-O(E^2), with c_T>0.
Indeed Gamma_K>=c ell_j, and d.Y_j is at most
Gamma_K/(t_c(R)-O(E))+O(E^2). The logarithmic matching argument of
Section4 then applies, proving(T) on every compact subcritical interval.
No lower two-path formula or differentiated exponential error is needed.
No such sharp normalized upper theorem is an accepted input here. The actual
weighted tightness threshold therefore remains unknown between the
available conditional gamma and the proved first-pole ceiling.

Native dependencies actually used:459d8bd60c5aab79 for the sequence,
geometry and algebraic source consequences; a857c2f17dbf9392 for the
already accepted sub-Airy statement and geometric comparison. No new
fact was submitted. W11 GMd622fb3d2db8610e is awareness only, represented
here solely by the explicit optional hypothesis(W_gamma), mu=7/3.

Gate-critical points are the canonical principal-model normalization
in Section2, relative logarithmic-strip extraction from the finite-order
actual expansion, and the complete signed-set bound(23). The conditional
tail transfer must be checked with its exact quantifiers. The unproved
all-p sign in(7) is not a claimed conclusion and cannot be silently added.

The exploratory computation in computation/W12_airy_norm_probe.py and
.json tested14 p values and found no negative C after numerical
minimization in w. It is not interval arithmetic, not a proof, and does
not enter any conclusion above. The new Chernoff/Airy reference
arXiv:1305.6053v2, Lemma7.1 and proof, was read as a possible integrated
Airy technique; its squared analytic denominator on a vertical contour
is different from(5), so no theorem from it is imported.
