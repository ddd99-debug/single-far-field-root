# Complete phase-energy variation with walls and zero cutoffs

Worker max, controlled round14, original stage20261011T061631Z.
AUTHOR / UNVERIFIED. This independent bounded probe is OUTSIDE the frozen
N13 submission and is NOT submitted. No second call is authorized.
MAIN28 is exposed advice, not a correctness premise. Its carrying
argument and the new source calculation are both given here.

## 1. Actual objects and separate domains

Fix the original strictly nested CB equal-data pair, arbitrary fixed
k>0,d in S², and coefficient-one plane p(X)=exp(ikd.X). Put
Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k²,
q=partial_nu- U, r=partial_nu+ U. The material-outward normals are
nu_±; the shell normals are -nu_- on Gamma_- and nu_+ on Gamma_+.
By accepted ccec61f8b1a236b2 and 9777c4cd61c4e2fd, U solves LU=0
on the connected actual G_-, is smooth on the closed shell, analytic
in its interior and across the original outer wall, and vanishes on
BOTH complete walls. Its behavior at infinity is
U=exp(ikd.X)+O(|X|^-1).

Let G_out be the outgoing inner-exterior Dirichlet Green function,
L_X G_out(X,y)=-delta_y, and P(X,y)=partial_nu_y G_out(X,y),
where y is on the COMPLETE Gamma_-. For real h define the actual source

 v=v_h=-integral_Gamma- h(y)q(y)P(X,y)dS_y,
 w_h=v|Gamma+, Ah=Im(bar r w_h),
 Hcal=ker A in real L², Hcal_0=closure_L²(Hcal intersect C-infinity_R).

Global differentiation below uses smooth real h, for which v is smooth
on the closed shell and v=-hq on Gamma_-. The separated collar
estimates also apply to all h in Hcal in L² with uniform source bounds.
Hcal_0 is not identified with Hcal. No arbitrary outer trace is used.

Put S=|U|² and J=Im(bar U grad U). They satisfy div J=0. Fix ANY connected
component C of {X in Omega:U(X)!=0}. On C put

 omega=U/|U|, alpha_ph=Im(dU/U), e_ph=|J|²/S.

When writing f(theta), theta is any local argument of omega and f is a
smooth real 2pi-periodic function. Thus f(theta), f'(theta), f''(theta)
are single valued even when there is no global argument. All spatial
gradients and measures are Euclidean. No assumption on the boundary
of C, number of components, nodal codimension or zero-set measure is made.

## 2. Complete check of MAIN28's original-field measure

Choose chi in C-infinity([0,infinity);[0,1]), zero on [0,1], one on
[4,infinity), with bounded derivatives. For epsilon>0 set
chi_epsilon=chi(S/epsilon²) on C. The test
chi_epsilon f(theta), extended by zero off C, is smooth with compact
support in Omega. To justify this without nodal regularity, every
relative boundary point of C has U=0: a small ball around a nonzero
point is connected and belongs to a single component. Near a zero,
chi_epsilon vanishes. Compactness of the complete physical boundary
and U=0 there make the cutoff vanish in a neighborhood of BOTH walls.
On its nonzero support |U|>=epsilon, so every derivative used in the
test is bounded for fixed epsilon.

Testing div J=0 gives the exact formula

 integral_C chi_epsilon f'(theta)e_ph
   =-integral_C f(theta)J.grad chi_epsilon.                 (2.1)

On A_epsilon={epsilon<=|U|<=2epsilon},

 |J|<=|U||grad U|, |grad S|<=2|U||grad U|,
 |J.grad chi_epsilon|<=8||chi'||_infinity |grad U|².

The error in (2.1) tends to zero, bounded by a fixed constant times
integral_(C intersect A_epsilon)|grad U|². Dominated convergence
applies because |grad U|² is integrable on the bounded closed shell
and the annulus indicator tends pointwise to zero, including at U=0.
Moreover e_ph<=|grad U|², so the left side tends to integral_C f'e_ph.

Define a finite positive Borel measure on the phase circle by
nu_C(E)=integral_(X in C,omega(X) in E)e_ph dV. Then
integral f' dnu_C=0 for every smooth periodic f. Every smooth
zero-mean periodic function g is such a derivative: its primitive
f(theta)=integral_0^theta g(t)dt is periodic. Therefore the integral
of every smooth g against nu_C is its circle average times nu_C(S¹).
Continuous periodic functions can be approximated uniformly by
periodic piecewise-linear interpolation and then smooth convolution
by a nonnegative compactly supported kernel of integral one. Uniform
approximation passes through finite measures. Hence

 nu_C = [nu_C(S¹)/(2pi)] dtheta.                           (2.2)

Its total mass is strictly positive in the actual setting. If it
were zero, continuity would make J=0 on C. A local argument would
be constant on a nonempty open patch, so one fixed real phase
projection Im(exp(-i theta_*)U) would vanish there. Analyticity and
connectedness of actual G_- would make it vanish everywhere in G_-.
At sufficiently large t_j d with kt_j-theta_*=pi/2 modulo 2pi,
the unit plane instead gives 1+O(1/t_j). This is a contradiction.

This checks MAIN28 at its original-field scope. Formula (2.2) does
NOT assert the same formula for U+t v, or identify its components.

## 3. Exact algebraic variation and BOTH physical wall traces

For bookkeeping only, put U_t=U+t v for real t. This is an algebraic
Helmholtz sum on the fixed shell, not an asserted physical equal-data
path or double-Dirichlet field. At t=0 define

 D_h=delta S=2Re(bar U v), W_h=delta J
       =Im(bar U grad v-v grad bar U), div W_h=0.

The divergence vanishes by expansion: gradient cross terms cancel
and LU=Lv=0 cancels the remaining Helmholtz terms. On C put
A=Re(v/U), B=Im(v/U). Direct product expansion gives

 D_h=2SA, W_h=Sgrad B+2AJ,
 delta e_ph=2J.W_h/S-e_ph D_h/S
            =2A e_ph+2J.grad B.                         (3.1)

In particular W_h and D_h are smooth through every zero; the quotients
need not be. The actual wall traces are exactly

 W_h.nu_Omega=0 on Gamma_-,
 W_h.nu_Omega=-Ah on Gamma_+;                            (3.2)

the full vector W_h is normal there. Indeed U=0, grad U is normal,
and W_h=-Im(v grad bar U). On Gamma_- use v=-hq; on Gamma_+ use v=w_h.
For smooth h in Hcal, W_h=0 on both walls. This does not give a
boundary value for B or for products B J at arbitrary critical zeros.

For the algebraic family the uncut wall current is
J_t.nu_Omega=t W_h.nu_Omega
             +t² Im(bar v partial_nuOmega v).
Thus the second-order wall term is not assumed zero and there is
no claim of double-Dirichlet preservation even when Ah=0.

For a fixed periodic f define on C

 V_(h,f)=f(theta)W_h+f'(theta)B J,
 ell_(h,f)=f''(theta)B e_ph
              +f'(theta)(2A e_ph+2J.grad B).             (3.3)

The first quantity is the pointwise variation of f(theta)J.
The second is that of f'(theta)e_ph. Product differentiation using
grad theta=J/S, (3.1) and div J=div W_h=0 gives

 div V_(h,f)=ell_(h,f) on C.                            (3.4)

Equation (3.4) alone does not allow integration through zeros.

## 4. Differentiate the regularized identity BEFORE limiting

Let rho_sigma be a smooth distance cutoff on the original shell,
zero within distance sigma of either original wall, one beyond
2sigma, and with derivative <=C/sigma. The two wall collars are
disjoint for small sigma. We also permit rho_sigma=1. At a fixed
epsilon>0 define

 chi_t=chi(|U_t|²/epsilon²),
 dotchi=chi'(S/epsilon²)D_h/epsilon².

For sufficiently small |t|, all tests chi_t f(arg U_t) extended
by zero off the FIXED original C are admissible. Specifically take
|t| ||v||_infinity<epsilon/2 on the closed shell. Wherever the
test is nonzero, |U|>epsilon/2. At every old component-boundary
point and both physical walls, U=0 and |U_t|<epsilon/2; the test
is identically zero in a neighborhood. This proves legitimacy of
differentiating on the fixed C at fixed epsilon. It does NOT
assert that C is a component of {U_t!=0}, and the allowable t
interval depends on epsilon.

The exact divergence identity for U_t is

 integral_C rho_sigma chi_t f'(arg U_t)e_ph,t
 +integral_C rho_sigma f(arg U_t)J_t.grad chi_t
 +integral_C chi_t f(arg U_t)J_t.grad rho_sigma
 =sum_(Gamma_-,Gamma_+) integral rho_sigma chi_t
                                  f(arg U_t)J_t.nu_Omega.          (4.1)

Every term has its zero extension where necessary. The RHS is zero
for the small t just specified, even with rho_sigma=1; both complete
wall terms are written, not dropped by a double-Dirichlet assumption.
There is no artificial old nodal-interface term at fixed epsilon,
because the test vanishes near it.

Differentiate (4.1). Abbreviate chi=chi_epsilon, V=V_(h,f),
ell=ell_(h,f), and evaluate all phase functions at U. The exact result is

 integral_C rho_sigma[chi ell+dotchi f'e_ph]
 +integral_C rho_sigma[V.grad chi+f J.grad dotchi]
 +integral_C [chi V+dotchi f J].grad rho_sigma
 =sum_(Gamma_-,Gamma_+) integral rho_sigma
                             [chi V+dotchi f J].nu_Omega=0.        (4.2)

ALL zero-cutoff derivatives are retained. In particular

 grad dotchi=chi''(S/epsilon²)D_h grad S/epsilon^4
                    +chi'(S/epsilon²)grad D_h/epsilon².           (4.3)

At the two physical walls the differentiated composite test vanishes:
chi and every derivative of chi vanish near S=0. Equations (3.2)
and the uncut second-order wall terms explain what is, and is not,
being asserted about the underlying source.

Now integrate f J.grad dotchi by parts, still at fixed epsilon.
div J=0 gives

 integral rho_sigma f J.grad dotchi
 =-integral rho_sigma dotchi f'e_ph
  -integral dotchi f J.grad rho_sigma.                   (4.4)

The boundary term is zero because dotchi is zero near all old zero
boundaries and both physical walls. The first term of (4.4) cancels
the dotchi contribution in the first line of (4.2); the second cancels
its wall-distance counterpart. Thus the COMPLETE first variation is

 integral_C rho_sigma chi ell
 =-integral_C rho_sigma V.grad chi
  -integral_C chi V.grad rho_sigma.                     (4.5)

There is no error discarded in (4.5) and no limiting interchange.
It is exactly the cutoff version of (3.4). A general fixed smooth
spatial test psi can replace rho_sigma; its artificial side flux
is the term integral chi V.grad psi.

## 5. Full source kernels, not independent phase perturbations

For X off Gamma_- set K(X,y)=q(y)P(X,y), with q INSIDE every
real/imaginary operation, and define on C

 W_y(X)=Im[bar U grad_X K-K grad_X bar U],
 a_y(X)=Re[K/U], b_y(X)=Im[K/U],
 V_y,f=f(theta)W_y+f'(theta)b_y J.

Then the exact complete source formulas are

 D_h=-2integral h(y)Re[bar U K(X,y)]dS_y,
 W_h=-integral h(y)W_y(X)dS_y,
 A=-integral h a_y, B=-integral h b_y,
 V_(h,f)=-integral h(y)V_y,f(X)dS_y,
 ell_(h,f)=-integral h(y){
      f'' b_y e_ph+f'[2a_y e_ph+2J.grad b_y]}dS_y.        (5.1)

All y integrals are over the complete original Gamma_-.
At fixed epsilon the support is separated from that wall, so
differentiation and Fubini are justified by uniform compact kernel
bounds. At the inner wall itself (3.2) uses actual smooth solution
traces, not differentiated diagonal Green integrals.

On any separated outer chart the actual inward normal trace is
z_h=-integral h(y)q(y)partial_n P(X(s,t,0),y)dS_y. All normal vectors,
unit derivatives and chart derivatives stay inside these kernels.
The source representation in (5.1) makes (4.5) an exact real-linear
identity in actual h, but does not itself make a local real-divisor
kernel vanish on Hcal_0.

## 6. The FIRST unpaid zero term is an actual flux

The original MAIN28 bound for J.grad chi does not control the
new term V.grad chi in (4.5). A generic pointwise estimate of the
uncancelled pieces of (4.2) gives a factor |v|/epsilon on the annulus,
not the old integrable bound |grad U|². Formula (4.4) cancels those
derivative pieces, but still leaves the boundary flux of V.

A precise conditional local calculation identifies it. Suppose an
ACTUAL interior zero interface Sigma has a regular smooth hypersurface
patch and U vanishes on it, with nonzero normal derivative a. This is
an additional hypothesis for this calculation; no such interface is
constructed or inferred. Let n>0 point into a chosen local side
contained in C and use inward Fermi coordinates. The Helmholtz
Taylor equation gives

 U=n a-(H/2)n²a+O(n³), v=w+n z+O(n²), a!=0.             (6.1)

H is real. On this side a local phase satisfies
theta=arg a+O(n²). Thus J_tan=O(n²), J_n=O(n³),
e_ph=O(n²), A=Re(w/a)/n+O(1), B=Im(w/a)/n+O(1).
Using (3.1) or the quotient derivatives shows ell=O(n).
Also

 V_n=f(arg a)[-Im(w bar a)]+O(n), V_tan=O(n).            (6.2)

The actual coefficient is
W_h.normal_in|Sigma=-Im(v_h bar a)
 =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.        (6.3)

No original-wall phase condition was imposed on this interior trace.

For a smooth spatial psi compactly supported in such a one-sided
tube, the zero-cutoff term has the limit

 lim_(epsilon->0) integral_(n>0) psi V.grad chi(S/epsilon²)dV
   =integral_Sigma psi(X,0) f(arg a(X))
                              [-Im(v_h(X)bar a(X))]dS.              (6.4)

To check (6.4), the cutoff annulus has n comparable to epsilon.
The normal derivative of chi integrates from 0 to1. The metric,
psi and V_n have O(epsilon) changes there, and
theta=arg a+O(epsilon²). Tangential derivatives of chi are bounded
on this annulus, V_tan=O(epsilon), and its thickness is O(epsilon),
so those terms tend to zero. This proves the sign and the coefficient.

Consequently the limit of (4.5), localized there, is

 integral psi ell
 =-integral V.grad psi
  -integral_Sigma psi f(arg a)[-Im(v_h bar a)]dS.         (6.5)

The minus sign is also the outward flux sign: the side n>0 has
outward normal -normal_in at Sigma. At noncritical ORIGINAL walls
the final coefficient in (6.3) is zero for actual h in Hcal
(and automatically at Gamma_-). At an interior zero interface no
such equation is supplied. If both local sides belong to the same
global C, their phase limits differ by pi and both oriented terms
must be kept; cancellation is not presumed for an arbitrary f.

The unpaid boundary functional in (6.4) is therefore concrete and
linear in the full actual qP source. The calculation neither proves
it nonzero for an actual Hcal source nor asserts all zero interfaces
have this regularity. At every other stratum the finite-epsilon
formula (4.5) remains the exact endpoint. A global claim that its
zero term tends to zero needs further estimates and, where (6.4)
applies, an actual annihilation statement.

## 7. The actual simple critical outer layer has a finite first variation

This section uses the SAME additional local actual-field hypotheses as
N13, and supplies its needed factor derivation internally. After this
probe was drafted, the separate N13 result was accepted as fact
e1a550f65eb9c368 and its exact native graph readback was checked.
That acceptance does not include this new variation probe. No unverified
finding is a premise for the calculation below.

Let X(s,t,n)=x(s,t)-n nu_+(x(s,t)), with n>=0 inward. The actual outer
wall chart is analytic by fact 9777c4cd61c4e2fd. Suppose

 a=partial_n U|0=e_u(s,t)t r_0(s,t),

where e_u is a nonzero real analytic unit and r_0 is nonzero complex
real analytic. Put b_0=e_u r_0 and
gamma=-(1/3)Im[(grad_Gamma b_0/b_0).grad_Gamma t]_(t=0).
Assume |gamma|>=gamma_*>0 on the compact s interval. These are actual
simple regular divisor and phase-gradient hypotheses, not a global
classification. All collars are decreased once independently of h.

Write the metric dn²+g_ab dy^a dy^b and j=sqrt(det g_ab),
H_geom=partial_n log j. The PDE gives

 U=n a-(n²/2)H_geom|0 a
  +(n³/6)[(H_geom²-partial_n H_geom-k²)|0 a-Delta_Gamma a]+O(n^4).
                                                                  (7.1)

Here all tangential derivatives of the wall value U vanish; differentiating
the Fermi Laplacian proves the coefficients. The function f_0=U/n is
analytic. At t=n=0, (f_0)_t=b_0!=0. On a small complex t disc the map
t -> t-f_0(s,t,n)/b_0(s,0) has derivative of modulus <=1/2 and takes
the disc into itself, after choosing |f_0(s,0,n)/b_0(s,0)|<=delta/2.
Uniform iteration gives an analytic fixed point zeta(s,n). It is
O(n²), since f_0(s,0,n)=O(n²). The divided difference
b=integral_0^1 (f_0)_t(s,zeta+u(t-zeta),n)du is nonzero on a smaller
domain and f_0=b(t-zeta). Substitution in (7.1) yields

 U=n b(T+i eta), T=t-x_c(s,n), x_c=Re zeta,
 eta=-Im zeta=gamma n²+O(n³),
 x_c=mu n²+O(n³),
 mu=(Delta_Gamma t)/6+(grad_Gamma log|b_0|.grad_Gamma t)/3 at t=0,
 b(s,t,0)=b_0(s,t), b_n(s,t,0)=-(H_geom/2)b_0(s,t).        (7.2)

In particular |eta| is comparable to n², x_c,n and eta_n are O(n),
x_c,s and eta_s are O(n²), and Im(b_n/b)=O(n). The real shift and
the phase of b have not been set to zero. For n>0 the patch has
no real zero.

For h in Hcal, the exact outer phase condition gives w_h=r_0 c_h
with c_h real analytic. Hence v_h/b is real at n=0, and the actual
normal-source formulas are

 v_h/b=C_h+i n H_h, C_h(s,t,0)=c_h/e_u,
 z_h=partial_n v_h|0=-integral h q partial_n P,
 H_h|0=Im[z_h/(e_u r_0)],
 (C_h)_n|0=Re[z_h/(e_u r_0)]+(H_geom/2)c_h/e_u.            (7.3)

Every fixed finite collection of derivatives has bounds C_m M,
where M=||h||_L², by the complete separated qP kernel, the nonzero
unit b, and integral division by n of the imaginary part. The
unknown real source c_0(s)=c_h(s,0) is retained. Equivalently

 c_0(s)=-integral h(y)Re[q(y)P(x(s,0),y)/r_0(s,0)]dS_y.  (7.4)

No statement setting (7.4) to zero is used in this section.

Set Q_c=T²+eta², so Q_c is comparable to T²+n^4 and
S is comparable to n²Q_c. All estimates below are uniform in s.
For vartheta_j=Im(b_j/b), the exact covariant current is

 J_t=-n²|b|²eta+S vartheta_t,
 J_s=n²|b|²(T eta_s+eta x_c,s)+S vartheta_s,
 J_n=n²|b|²(T eta_n+eta x_c,n)+S vartheta_n.               (7.5)

Thus, in the actual uniformly equivalent coordinate/Euclidean norms,

 |J|<=C n²(Q_c+n²),
 |J_n|<=C n³(|T|+n²+Q_c),
 e_ph<=C(n²Q_c+n^4+n^6/Q_c).                            (7.6)

The full variation current has equally useful bounds, without a
normal-source restriction. Since w_h=r_0 c_h and a=e_u t r_0,
its tangential covariant component has wall expansion

 (W_h)_a
 =n Im[bar a partial_a w_h-w_h partial_a bar a]+O(M n²)
 =2n e_u t c_h Im[bar r_0 partial_a r_0]+O(M n²).         (7.7)

It follows that |(W_h)_tan|<=CM n(|T|+n).
The normal value W_h,n|0=-Im(w_h bar a) is zero. In the Fermi
divergence identity div W_h=j^-1 partial_n(j W_h,n)
+j^-1 partial_a(j W_h^a)=0, every tangential component vanishes
on the wall. Hence partial_n W_h,n|0=0, and

 |W_h,n|<=CM n², |W_h|<=CM n(|T|+n).                    (7.8)

The normal derivative z_h is present in the O(M n²) terms and in
(7.3); it has not been set to zero. For arbitrary L² h all steps
in this separated collar use the same uniform kernel bounds.

From (7.2)-(7.3), |A|+|B|<=CM/(n sqrt(Q_c)). Equations (7.6)-(7.8)
then give

 |V_(h,f)|<=C_f M n, |V_(h,f),n|<=C_f M n²,             (7.9)

and the integrable bound

 |ell_(h,f)|<=C_f M[
 n sqrt(Q_c)+n³/sqrt(Q_c)+n^5/Q_c^(3/2)
 +n(|T|+n)+n³(|T|+n)/Q_c].                             (7.10)

For (7.10) use the exact equivalent expression
ell=f''B e_ph+f'[2J.W_h/S-2A e_ph]. No derivative of B
has been discarded: (3.1) proves this algebraic equality first.

The t interval is fixed and finite. Direct integration of
Q_c comparable to T²+n^4 gives

 integral dt/sqrt(Q_c)<=C(1+|log n|),
 integral dt/Q_c^(3/2)<=C n^-4,
 integral |T|dt/Q_c<=C(1+|log n|),
 integral dt/Q_c<=C n^-2.

These follow respectively from the elementary antiderivatives or
T=n²u and comparison of the large-u powers; shifted finite endpoints
remain uniformly bounded. The integral of sqrt(Q_c) is bounded.
Consequently

 integral_t |ell_(h,f)|dt <= C_f M n                   (7.11)

for small n, uniformly in s. This is a uniform L¹ bound for the
differentiated cutoff density on the full actual source ball, with no
c_0=0 assumption. It does not assert differentiability of an unregularized
measure in the parameter t or exchange the epsilon limit with
differentiation in t.

Let psi be a fixed smooth spatial cutoff compactly supported tangentially
in this chart and zero near its artificial inner collar end. It may
meet the actual wall n=0. Integrating div V=ell on n>=delta, using
(7.9), and then letting delta decrease to zero yields

 integral psi ell = -integral V.grad psi.               (7.12)

Indeed its physical wall flux is O(M delta²) and vanishes. The
volume integrals converge absolutely by (7.9)-(7.11).
Applying (4.5) with this psi and dominated convergence now proves

 lim_(epsilon->0) integral psi V.grad chi(S/epsilon²)=0. (7.13)

Thus the entire zero-cutoff first-variation flux on this simple
critical ORIGINAL outer patch is zero. This conclusion is not
obtained by suppressing c_0, by assuming v/U smooth, or by extending
a wall phase relation into an open collar.

Even the term dotchi f'e_ph that was cancelled in (4.4) tends
separately to zero here: on its annulus
|dotchi|<=CM/|U|, and (7.6) gives an integrable majorant
CM[n sqrt(Q_c)+n³/sqrt(Q_c)+n^5/Q_c^(3/2)].
Dominated convergence applies. No absolute limiting assertion is
made for every other differentiated cutoff term separately;
their cancellation was established exactly at finite epsilon.

## 8. Why the critical detector does not turn into a new first-order condition

The transverse frozen expression provides an explicit check of (7.12).
Freeze b_0 and the transverse metric weight at fixed s, retain
eta=gamma n², and let the actual leading source be v=b_0 C_0 with
C_0=c_0/e_u. These are leading terms of the actual factor/source
expansions, not independently chosen physical data. With
theta_0=arg b_0+arg(T+i eta),

 e_ph,0=g_0^{tt} n²|b_0|²eta²/(T²+eta²),
 ell_f,0=(C_0/n)partial_T[f'(theta_0)e_ph,0].             (8.1)

Equation (8.1) follows because in the transverse algebra
delta U=b_0 C_0=(C_0/n)partial_T U. The displayed transverse phase
energy is computed from J_t=-n²|b_0|²eta and S=n²|b_0|²(T²+eta²),
retaining the frozen inverse metric coefficient g_0^{tt}.
One can also differentiate f'e directly using (3.1).
No normal or unit error is omitted from the actual estimates:
they are all bounded in (7.5)-(7.11). Formula (8.1) is only the
frozen transverse explanatory term.

Its full real-line integral is zero, since f' is bounded and
e_ph,0 tends to zero at both T ends. Its absolute integral is
<=C_f |C_0| n, in agreement with (7.11). An actual localized
spatial test leaves its side-derivative term.

By comparison, the N13 imaginary QUOTIENT energy uses
S|grad Im(v/U)|² and has a positive coefficient proportional
to C_0² at order tau^(-1/3) under its smooth regulator.
The present first variation uses e_ph of U and its linear
variation, which is absolutely integrable at the same actual
critical patch. The identities (7.12)-(8.1) hold without setting
the source moment (7.4) to zero. This is the precise local
limitation of using the quantitative phase-energy identity
to force that real divisor condition.

No actual h in Hcal_0 with c_0!=0 is asserted to exist. Thus
automatic source annihilation is NOT REFUTED. The argument
identifies a failed implication, not a physical counterexample.

## 9. Both original walls, rigid controls, and remaining strata

For a noncritical compact patch of EITHER original wall, the actual
phase conditions give Im(w bar a)=0 in inward coordinates.
There B extends smoothly, A may have a real 1/n term,
J_tan=O(n²), J_n=O(n³), and W_n=O(n²). Hence
V_n=O(n²), ell=O(n), and the analogue of (7.12)-(7.13) holds.
The same proof uses both original traces -hq and w_h, respectively.

No exhaustion of all wall or interior zeros by these patches is
asserted. Critical inner points, higher outer multiplicities,
gamma=0, isolated/singular strata and unclassified interior zeros
stay in the exact finite-cutoff equation (4.5). At fixed epsilon,
letting sigma decrease to zero is harmless: chi is supported away
from both complete physical walls. Reversing these limits globally,
or discarding the remaining nodal flux, needs estimates not supplied
by MAIN28 or by the present local calculations.

All matched translations and axial rotations from accepted
ccec61f8b1a236b2 are admissible checks. Their fields are
v_b=ik(d.b)U-b.grad U and v_K=-(KX).grad U, K^T=-K,Kd=0.
They have c_0=0 on the simple outer divisor, with the actual normal
trace z_h/(e_u r_0)=-X_T.grad_Gamma t at the divisor retained.
On a conditional regular interior zero interface their trace is
v=-X_n a, so -Im(v bar a)=0 there as well. They therefore pass
the displayed zero-flux check. They are not claimed to span Hcal
or Hcal_0; these checks do not manufacture a nonzero actual
interior flux or a nonliftable actual source.

## 10. Exact outcome and first unpaid implication

MAIN28's positive constant phase-energy measure follows by the
complete original-field cutoff test, as reproduced in Section2.
Its complete actual-source first variation is (4.2), with both
physical walls and every zero-cutoff derivative written. All
variation-of-cutoff terms cancel at finite epsilon to (4.5).
This leaves a component-boundary flux of V=f W_h+f' B J.

The first unpaid global operation is the limit through the
remaining actual zero strata in (4.5). On a regular actual
interior nodal hypersurface the surviving term is explicitly
(6.4), with the complete qP kernel (6.3). No assumption makes
that interior weighted source moment vanish. Even if additional
estimates removed every such flux, the resulting equation would
be the integrated divergence identity (3.4), not the derivative
of a postulated equal-data path.

On the actual simple critical outer patch, the full first
variation is integrable uniformly on the Hcal source ball and
has no physical wall defect, without the missing c_0=0 condition.
The leading transverse contribution is a signed total derivative.
It therefore supplies no coercive real-divisor annihilator.
The missing local conclusion remains (7.4)=0 for every h in
Hcal_0 and every s, together with all other factor conditions
from accepted9777c4cd61c4e2fd. A genuine original-pair exclusion
would still be separate.

This probe is a complete AUTHOR / UNVERIFIED identity and
limitation result, not a new accepted fact or a claim that
general lifting is false. No topology persistence, global
integrability without proof, interchanged cutoff derivative,
extra field, physical construction, standalone spectral route,
or second verification call is used. General N/X/CB/SC remain OPEN.


