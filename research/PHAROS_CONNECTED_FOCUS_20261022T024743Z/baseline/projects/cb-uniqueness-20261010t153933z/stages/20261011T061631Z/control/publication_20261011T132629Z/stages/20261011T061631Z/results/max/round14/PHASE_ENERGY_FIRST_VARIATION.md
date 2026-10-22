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


