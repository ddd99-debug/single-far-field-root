# Complete signed actual-field gauge on the original shell

AUTHOR DERIVATION v2 — UNVERIFIED. Worker max, controlled round12,
stage20261011T061631Z. This is the independent finite probe requested
in TASK, separate from the frozen whole N11 submission. Its accepted
dependencies are ccec61f8b1a236b2 and9777c4cd61c4e2fd. MAIN21 is the
question's provenance, not a mathematical premise. No new external
theorem, physical source, measurement or obstacle is introduced.

## 1. Original fields and scope

Fix k>0 and d in S^2 before the original strictly nested CB pair
D_- compactly contained in D_+. Each original material, complete
smooth embedded one-sided boundary Gamma_±, and own exterior is
connected. Suppose their complete complex FF4 far fields agree for
p(x)=exp(ik d dot x), coefficient one. Let U=U_- be the common total
field on the outer exterior, extended through the COMPLETE original
shell Omega=D_+ minus closure(D_-). It solves LU=0, L=Delta+k^2,
and U=0 on both original walls. The normals nu_± point out of their
respective materials. Thus nu_Omega=nu_+ on Gamma_+ and -nu_- on Gamma_-.

Put q=partial_nu- U, r=partial_nu+ U. Let G be the original outgoing
inner-exterior Dirichlet Green function, L_zG(z,x)=-delta_x, and
P(x,y)=partial_nu_y G(x,y) for y in the COMPLETE Gamma_-.
Take the SAME real smooth h in H=ker A, where

 v=v_h=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w=v|Gamma+,  Ah=Im(conjugate(r)w).

The complete inner trace is v=-hq; v solves Lv=0 and is outgoing.
The shell argument uses smooth h, so v is smooth on closure(Omega).
It does not assign an inner H1 trace to an arbitrary L2 control.
All source kernels near the outer wall extend continuously in real
L2 h by the accepted facts; H0=closure_L2(H intersect smooth) remains
distinct from H. No zero-free hypothesis on U is imposed anywhere.

We derive one full regularized signed identity and identify what a
source estimate would still have to control. The local calculations
near regular walls and zeros below are calibrations of that global
identity, not replacements for the complete integration domain.

## 2. The quotient and its exact signed current

Only temporarily, on the open set U!=0, write

 f=v/U=a+i b,  S=|U|^2,  T=|v|^2,
 J=Im(conjugate(U)grad U),  J_v=Im(conjugate(v)grad v).

Here a,b are real functions. From LU=Lv=0,

 div(U^2 grad f)=div(U grad v-v grad U)=0,
 div(S grad f)+2i J dot grad f=0,  div J=0.                (2.1)

The latter follows either by expanding the former or from
grad U/U=grad S/(2S)+iJ/S. No phase branch is required.
Define the real quotient flux and current density

 F=Re[S conjugate(f)grad f]
       =(grad T)/2-T grad S/(2S),
 E=S|grad f|^2,
 C=2J dot(b grad a-a grad b)
       =-2J dot J_v/S+2T|J|^2/S^2.                       (2.2)

The last equality uses
Im(conjugate(f)grad f)=J_v/S-TJ/S^2.
Multiplication of (2.1) by conjugate(f), followed by its real part,
gives the local differential identity

 div F=E-C.                                             (2.3)

For a real smooth psi and a smooth domain O compactly separated from
the zero set, this gives the full boundary formula

 integral_O psi^2 E
  =integral_boundary(O) psi^2 F dot nu
      -2integral_O psi F dot grad psi
      +integral_O psi^2 C.                              (2.4)

Neither C nor the boundary flux has a fixed favorable sign.
The next section replaces every quotient in (2.4) on the whole shell.

## 3. A smooth regularization retaining every zero

For tau>0 put S_tau=S+tau^2 and define the globally smooth vectors

 P_tau=grad S/(2S_tau),  Q_tau=J/S_tau,
 A_tau=P_tau+i Q_tau=conjugate(U)grad U/S_tau,
 F_tau=(grad T)/2-T P_tau.                               (3.1)

A_tau is a complex vector, not the boundary operator A. Define

 E_tau=|grad v-v A_tau|^2,
 C_tau=-2Q_tau dot J_v+2T|Q_tau|^2,
 D_tau=tau^2 T[|grad U|^2/S_tau^2+k^2/S_tau].              (3.2)

E_tau and D_tau are nonnegative; C_tau is signed. All are ordinary
smooth functions, even at every interior zero and at both walls.
The exact identity is

 div F_tau=E_tau-C_tau-D_tau.                            (3.3)

Here is the entire algebra, including the defect that would be lost
by simply replacing S with S_tau in (2.4). The Helmholtz equations give

 Delta S=2|grad U|^2-2k^2S,
 Delta T=2|grad v|^2-2k^2T,
 |P_tau|^2+|Q_tau|^2=S|grad U|^2/S_tau^2.

Expanding the first two terms of (3.2) cancels their J_v contributions:

 E_tau-C_tau
  =|grad v|^2-grad T dot P_tau
                       +T(|P_tau|^2-|Q_tau|^2).

On the other hand,

 div F_tau
  =|grad v|^2-k^2T-grad T dot P_tau
              -T(|grad U|^2-k^2S)/S_tau+2T|P_tau|^2.

Subtracting these two expressions and using the last identity above
gives exactly -D_tau. This establishes (3.3), with its signs.

Since U=0 on both complete walls, grad S=J=0 there. Hence

 F_tau dot nu_Omega=Re(conjugate(v)partial_nu_Omega v)
                                          on boundary(Omega). (3.4)

For every real psi smooth on the closed shell the resulting exact
FULL-SHELL signed identity is

 integral_Omega psi^2 E_tau
  =integral_boundary(Omega) psi^2
                         Re(conjugate(v)partial_nu_Omega v)
       -2integral_Omega psi F_tau dot grad psi
       +integral_Omega psi^2(C_tau+D_tau).                 (3.5)

The two original wall contributions for psi=1 are explicitly

 B_v=Re integral_Gamma+ conjugate(w)zeta_+
                  +integral_Gamma- h Re(conjugate(q)zeta_-),   (3.6)
 zeta_+=partial_nu+ v=-integral_Gamma- hq partial_nu_x P,
 zeta_-=partial_nu- v on the original inner wall.

The sign on Gamma_- uses v=-hq and nu_Omega=-nu_-.
No diagonal value of the separated kernel is claimed for zeta_-;
it is the actual smooth inner Neumann trace of the outgoing solution.

For psi=1, (3.3)--(3.6) say, for EVERY tau>0,

 integral_Omega(E_tau-C_tau-D_tau)
       =B_v=integral_Omega(|grad v|^2-k^2|v|^2).           (3.7)

In fact the stronger exact decomposition is

 E_tau-C_tau-D_tau
       =|grad v|^2-k^2T-div(T P_tau).                    (3.8)

The boundary value of T P_tau is zero for positive tau. Thus (3.7)
does not introduce a new positive condition: it is the complete
physical Green energy with all gauge terms retained.

## 4. Topology and controlled removal of both wall cutoffs

The global regularization needs no assumption on the dimension,
regularity or capacity of any zero set. For a fixed smooth h and
0<tau<=1, use

 |A_tau|<=||grad U||_infinity/(2tau),
 |partial A_tau|<=C_U(1+tau^-2).

The first bound follows from sqrt(S)/(S+tau^2)<=1/(2tau).
For the second, differentiate conjugate(U)grad U/S_tau;
the terms with one second derivative of U are bounded by C/tau,
and the remaining terms by C/tau^2, since
S/(S+tau^2)^2<=1/(4tau^2).
Consequently

 ||E_tau||_L1+||C_tau||_L1+||D_tau||_L1
       <=C_U,k(1+tau^-2)||v||_H1^2,                       (4.1)
 ||F_tau||_C1<=C_U,k(1+tau^-2)||v||_C2^2.                 (4.2)

The C norm bound may absorb a fixed geometric constant. These are
bounds with explicit possible growth, not small-error estimates.

For both original walls choose disjoint fixed smooth inward collars,
with inward distance rho_- on Gamma_- and rho_+ on Gamma_+.
Their inward normals are respectively nu_- and -nu_+.
Let chi0 be a fixed smooth real function on [0,infinity), zero near 0,
one for arguments >=2, with 0<=chi0<=1. Define psi_sigma to equal
chi0(rho_±/sigma) in the respective collars and one elsewhere, for
sigma>0 smaller than a fixed collar width. It vanishes near BOTH walls.
This is only a cutoff in the integral; Omega and its sources do not change.

Equation (3.3) has the exact error formula

 integral psi_sigma^2(E_tau-C_tau-D_tau)
                 =-2integral psi_sigma F_tau dot grad psi_sigma. (4.3)

In each collar, write dV=J(y,rho)dS_y drho with J(y,0)=1.
Substitution rho=sigma u into the right side gives

 -integral dS_y integral_0^2 (chi0^2)'(u)
                       F_tau(y,sigma u) dot grad rho J(y,sigma u)du.

The integral of (chi0^2)' is one. Since grad rho is the inward
normal at the wall, this tends to its OUTWARD physical flux (3.4).
Taylor's integral formula bounds its error by
C sigma||F_tau||_C1. There is no interaction of the collars because
they are disjoint. In particular,

 -2integral psi_sigma F_tau dot grad psi_sigma
        =B_v+O(C_U,v sigma(1+tau^-2)).                    (4.4)

The integral removed from the left side is bounded by
C_U,v sigma(1+tau^-2), using the pointwise counterparts of (4.1).
For fixed tau these statements justify sigma->0 in the ordinary
L1 topology and recover (3.7). A simultaneous choice
sigma=tau^3 also gives an O(tau) total error. No wall flux is
silently made zero; both emerge from the explicit cutoff error.
This handles every point of either wall, including every critical
zero of q or r, without assuming an analytic inner wall.

There is also a precise limiting topology across ALL INTERIOR zeros.
On every compact subset of Omega,

 log(S+tau^2)->log S in L1_loc.                           (4.5)

For completeness this uses only the analyticity already supplied
by the accepted outgoing foundation. At any point choose a real
phase projection u=Re(exp(-i theta)U) with a nonzero analytic germ,
then a real direction and integer m>=0 such that its m-th derivative
has magnitude at least c>0 on a small product box. For m=0 it is
bounded away from zero. For m>=1, on each parallel interval the set
|u|<epsilon has length at most C_m(epsilon/c)^(1/m).
Here is a direct proof: if its length is mu>0, greedily choose
m+1 points in it separated by delta=mu/[2(m+1)]. The union of
the deleted radius-delta intervals before the last choice has
length at most 2m delta<mu. Their m-th divided difference has
magnitude at most (m+1)epsilon delta^-m; repeated Rolle's theorem
identifies it with u^(m)(xi)/m!, whose magnitude is at least c/m!.
Rearrangement gives the claimed estimate. Fubini gives the
sublevel bound on the box. Since |U|>=|u|, integration of these
bounds at epsilon=exp(-t) proves local integrability of the
negative part of log S. Finite compact covers suffice, and
dominated convergence proves (4.5).

It follows that, in real vector distributions on Omega,

 F_tau -> F_*=(grad T)/2-(T/2)grad log S,
 E_tau-C_tau-D_tau -> div F_*.                            (4.6)

The product T grad log S is multiplication of a distribution by
the smooth function T. It is not declared absolutely integrable.
An interior real zero hypersurface can already produce a principal
value in that derivative. The terms E_tau,C_tau,D_tau are NOT
asserted to converge separately or to have uniform L1 norms.
Equations (3.5),(4.3),(4.4) fix the full-shell flux through the chosen
regularization. No trace of the limiting distribution F_* at either
wall, and no zero boundary counterterm for it, is assumed.
Together these are a full-shell signed identity in a justified
topology, not merely a formal quotient on a zero-free patch.

## 5. The complete physical source quadratic

All of the preceding quantities use the SAME actual v_h. Their
source content can be written without a quotient or a free trace.
For x in Omega define

 K_tau(x,y)=q(y)[grad_x P(x,y)-A_tau(x)P(x,y)].

Then

 E_tau(x)=integral_Gamma- integral_Gamma- h(y)h(z)
                     Re[K_tau(x,y) dot conjugate(K_tau(x,z))]dS_y dS_z,
 T(x)=integral_Gamma- integral_Gamma- h(y)h(z)
                Re[q(y)conjugate(q(z))P(x,y)conjugate(P(x,z))]dS_y dS_z,
 J_v(x)=integral_Gamma- integral_Gamma- h(y)h(z)
                Im[q(y)conjugate(q(z))grad_xP(x,y)conjugate(P(x,z))]
                                                        dS_y dS_z. (5.1)

D_tau is T times its explicit coefficient in (3.2), and C_tau
is the displayed linear combination of J_v and T in that equation.
For fixed interior x these separated integrals and derivatives are
legitimate. Their boundary limits are taken as the actual smooth
solution, not by an unjustified diagonal kernel exchange.
All original q components and all metric derivatives implicit in
grad_x P remain. No source strength, wave or domain has been varied.

The phase condition is only the complete outer identity
Im(conjugate(r)w)=0. It imposes no pointwise imaginary identity in
the open shell on the double integrals (5.1). The next two sections
expose precisely the wall remainder and normal source left by it.

## 6. Both wall counterterms and the real divisor moments

Let Gamma_j be either original wall. In a compact noncritical patch
use inward distance rho>0 into Omega and set
a=partial_rho U|wall, w_j=v|wall, zeta_in=partial_rho v|wall.
Let H_in=div(grad rho)|wall. Thus a=q on the inner wall and a=-r
on the outer wall; zeta_in=zeta_- or -zeta_+, respectively.
The PDE at the zero wall gives

 U=rho a-(H_in/2)rho^2 a+O(rho^3),
 v=w_j+rho zeta_in+O(rho^2).                              (6.1)

On this patch a is bounded away from zero. The unregularized flux
of (2.2) has inward component

 F_rho=-|w_j|^2/rho-Re(conjugate(w_j)zeta_in)
                              +(H_in/2)|w_j|^2+O(rho).   (6.2)

Thus the OUTWARD flux at the cut rho=sigma is

 |w_j|^2/sigma+Re(conjugate(w_j)zeta_in)
                              -(H_in/2)|w_j|^2+O(sigma). (6.3)

Its surface Jacobian is 1+H_in sigma+O(sigma^2), so its integrated
finite part, after subtracting the displayed 1/sigma term with the
original wall measure, includes

 Re(conjugate(w_j)zeta_in)+(H_in/2)|w_j|^2.                (6.4)

In outer material-normal coordinate n=-rho, the unweighted flux is

 F_n=-|w|^2/n-Re(conjugate(w)zeta_+)+(H_+/2)|w|^2+O(n),   (6.5)

where H_+=div nu_+. At n=-sigma its integrated finite coefficient
is -Re(conjugate(w)zeta_+)-(H_+/2)|w|^2.
Every normal trace and curvature term has been retained.
These expansions are uniform only on the stated noncritical
patches. They may NOT be used uniformly across r=0 or q=0.

Now take the actual outer regular-divisor chart
r=rho_div r0, rho_div=e(s,t)t^m, with e real nonzero and r0 complex
nonzero. For actual h in H write w=r0 c_h, c_h real analytic.
Here rho_div is a divisor, not the inward distance rho of (6.1).
Define exactly

 c_j(s)=(1/j!)partial_t^j c_h(s,0),
 M_j(s,y)=(1/j!)partial_t^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0),
 N_j(s,y)=(1/j!)partial_t^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0).

The separated actual source gives c_j=-integral hM_j, while the
ENTIRE phase equation gives integral hN_j=0. The reciprocal unit
is differentiated inside both kernels.

For t!=0 the singular flux coefficient in (6.5) is

 |w|^2=|r0|^2 c_h^2.                                    (6.6)

This coefficient is analytic even though the expansion itself is
not uniform as t->0. If all c_j for j<ell vanish, its first possible
coefficient at t^(2ell) is exactly

 |r0(s,0)|^2 [integral_Gamma- h(y)M_ell(s,y)dS_y]^2.        (6.7)

Thus the full phase equation makes the primitive coefficient real;
it does not cancel this real quadratic in the flux calculation.
No actual nonzero M_ell moment on H is asserted. Formula (6.7)
identifies the same real source quantity that the N11 differentiated
energy detects. One cannot infer its vanishing by dropping the
singular counterterm, or interchange t->0 and sigma->0 in (6.5).
The global tau identity (3.5) supplies the regularization at the
critical curve and at every other zero.

The finite normal pairing itself is

 Re(conjugate(w)zeta_+)
       =|r0|^2 c_h Re(zeta_+/r0),
 Im(conjugate(w)zeta_+)
       =|r0|^2 c_h Im(zeta_+/r0),                         (6.8)
 zeta_+/r0=-integral_Gamma- h(y)q(y)
                           partial_nu_xP(x,y)/r0(x)dS_y.

Both real and imaginary normal sources survive. No independently
chosen normal trace is used.

## 7. First signed current near the outer divisor

Keep the outer material-normal coordinate n, so n<0 in the shell.
On a noncritical patch put

 alpha_h=w/r=c_h/rho_div in R,
 beta_h=Im(zeta_+/r0),
 b0=Im(zeta_+/r)=beta_h/rho_div,
 j_r=Im(conjugate(r)grad_Gamma r),
 j0=Im(conjugate(r0)grad_Gamma r0).

All derivatives use the actual surface metric. In particular
j_r=rho_div^2 j0. The wall PDE gives the third Taylor coefficient

 U=n r-(H_+/2)n^2 r
       +(n^3/6)[(H_+^2-partial_n H_+-k^2)r-Delta_Gamma r]
       +O(n^4).

Consequently the actual current components are

 J_tangent=n^2 j_r+O(n^3),
 J_n=-(n^3/3)div_Gamma j_r+O(n^4).                        (7.1)

For the normal component, the imaginary products of the first and
third coefficients have coefficients -1/2 and +1/6; their sum is
-(1/3)Im(conjugate(r)Delta_Gamma r)=-(1/3)div_Gamma j_r.
This explains the normal current term rather than suppressing it.

The SAME quotient satisfies, for fixed noncritical t,

 f=alpha_h/n+zeta_+/r+(H_+/2)alpha_h+O(n).
Hence a=alpha_h/n+O(1) and b=b0+O(n). Substitution in the
signed current C=2J dot(b grad a-a grad b) yields

 C=n {2 j_r dot(b0 grad_Gamma alpha_h-alpha_h grad_Gamma b0)
              +(2/3)alpha_h b0 div_Gamma j_r}+O(n^2).    (7.2)

The normal term in (7.1) is essential for the second summand.
After substituting the actual primitive quantities, (7.2) becomes

 C/n =
  2 j0 dot(beta_h grad_Gamma c_h-c_h grad_Gamma beta_h)
   +(2/3)c_h beta_h div_Gamma j0
   +(4/3)c_h beta_h j0 dot grad_Gamma log|rho_div|+O(n).   (7.3)

Here grad log|rho_div|=grad e/e+m grad t/t on t!=0.
The remainder O(n) is uniform only on compact subsets of t!=0.
We make no uniform or integrable assertion about it at t=0.

Equation (7.3) explicitly retains the potentially singular source
coupling c_h beta_h to the actual phase current. The terms in
j0 contain every first unit derivative; div j0 includes the second
unit and surface metric derivatives. The actual normal kernel is

 beta_h=-integral_Gamma- h(y)
                Im[q(y)partial_nu_xP(x,y)/r0(x)]dS_y.     (7.4)

It is NOT a derivative of the known boundary phase equation in the
normal direction. To exhibit the remaining normal equations without
discarding reciprocal-unit terms, extend r0 constantly in n and put
z=v/r0=a0+i b0_field, omega_a=(partial_a r0)/r0, and
W=(Delta_(Gamma_n)r0)/r0. Direct substitution into Lv=0 gives

 z_nn+H(s,t,n)z_n+Delta_(Gamma_n)z+k^2z
                          +2g^{ab}omega_a z_b+Wz=0.     (7.5)

At n=0, z=c_h is real and Im z_n=beta_h. Thus

 Im z_nn+H_+ beta_h
       =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,         (7.6)
 Re z_nn+H_+ Re z_n
       =-Delta_Gamma c_h-k^2c_h
          -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.       (7.7)

There is no positive multiple of |c_h|^2 that these equations set
to zero. They are equations with the full normal source (7.4).
The signed current and the singular flux must therefore stay in
one estimate. Neither the full boundary phase equation nor this
calculation removes a real moment M_j.

## 8. Actual translations calibrate the singular terms

The accepted control fact ccec61f8b1a236b2 supplies, for every real
constant vector b,

 h_b=b dot nu_-,  g_b=b dot nu_+,
 v_b=ik(d dot b)U-b dot grad U,  w_b=-r g_b.               (8.1)

This is an actual matching pair of tangent controls of the SAME
original pair. All primitive boundary remainders vanish.

For any noncritical patch of either original wall let a and w_j
be as in Section6 and let chi(y,rho) be a fixed smooth nonnegative
test supported in a sufficiently small one-sided collar. Then

 tau integral chi D_tau dV
       ->(pi/4)integral_wall chi(y,0)|a(y)||w_j(y)|^2dS_y, (8.2)
 tau integral chi E_tau dV
       ->(pi/4)integral_wall chi(y,0)|a(y)||w_j(y)|^2dS_y, (8.3)
 tau integral chi C_tau dV ->0.                          (8.4)

These limits do not assume phase compatibility. To prove them use
U=rho a+O(rho^2), v=w_j+O(rho), and scale rho=tau u/|a|.
The leading normal factors are respectively

 tau^2 |w_j|^2 |a|^2/(|a|^2rho^2+tau^2)^2,
 |w_j|^2 |a|^4rho^2/(|a|^2rho^2+tau^2)^2.

The two half-line integrals are
integral_0^infinity (1+u^2)^(-2)du=pi/4 and
integral_0^infinity u^2(1+u^2)^(-2)du=pi/4,
obtained by u=tan theta. Fixed compact u intervals converge
uniformly; the first tail is O(R^-3) and the second O(R^-1).
The O(1) error in the normal gauge contributes at most a cross
term O(tau log(1/tau)) after multiplying the integral by tau.
All tangential gauges are uniformly bounded on this patch.
The k^2 part of D_tau is bounded by k^2T. By (7.1), and its inward
coordinate version, Q_tau is uniformly bounded here, so C_tau is
uniformly bounded as well. These estimates justify the limits and
retain the actual surface Jacobian.

Choose an inner point with q!=0, which exists by ccec. Set the
constant b equal to nu_- at that point. Then h_b and the actual
trace w_-=-h_b q are nonzero on a smaller patch. Equations
(8.2),(8.3) imply for this FIXED smooth matched translation

 integral_Omega D_tau >=c/tau,
 integral_Omega E_tau >=c/tau                             (8.5)

for small tau, with c>0. The control can be normalized in L2.
Thus neither positivity nor actual smooth matching makes the
zero-wall defect small; it cancels the same leading energy even
on perfectly liftable controls. This is a method calibration,
not a nonliftable source or a counterexample to uniqueness.

The normal-source check on the regular outer divisor is exact.
Put b_n=b dot nu_+, b_T=b-b_n nu_+. Since U vanishes on the wall,
Hess U(nu_+,tau)=partial_tau r and Hess U(nu_+,nu_+)=-H_+r.
Differentiating (8.1) gives

 zeta_b/r0=ik(d dot b)rho_div+H_+b_n rho_div
             -b_T dot grad_Gamma rho_div
             -rho_div b_T dot grad_Gamma r0/r0.           (8.6)

Therefore c_h=-rho_div b_n and

 beta_h=rho_div[k d dot b-b_T dot Im(grad_Gamma r0/r0)].    (8.7)

The quotient's normal imaginary coefficient generally survives;
it is not set to zero by smooth divisibility. For j=m-1,

 (1/j!)partial_t^j(zeta_b/r0)_(t=0)
                     =-m e(s,0)b_T dot grad_Gamma t.      (8.8)

This real normal moment is nonzero for a suitable b. Its source
is the full j-th derivative of -integral hq partial_nu_xP/r0,
including all normal-vector and reciprocal-unit derivatives.
The boundary moments M_j of the SAME translation remain zero.

Equation (8.7) can actually be nonzero in every open outer chart.
Analyticity and connectedness of Gamma_+ imply that d dot nu_+
cannot vanish on an open chart: otherwise it vanishes on the
whole compact wall, contradicting an extremum of d dot x.
Choose a point where both d dot nu_+ and rho_div are nonzero and
take constant b=nu_+ at that point. Then b_T=0 there and (8.7)
is nonzero. This explicitly checks the surviving normal phase
against an original-source control.

## 9. A retained interior nodal contribution

The regularization (3.1)--(4.6) already covers ALL interior zeros.
There is a useful explicit conditional formula on an actual regular
complex nodal curve, which shows what would be lost by deleting it.

Suppose in an interior coordinate neighborhood that u=Re U and
z=Im U have linearly independent real gradients at their common
zero set C. This is an additional local rank condition, not asserted
for every zero. C is a smooth curve there. For a compactly supported
smooth test chi in a sufficiently small such neighborhood,

 integral chi D_tau dV
  -> pi integral_C chi |v_h|^2
       (|grad u|^2+|grad z|^2)/|grad u cross grad z| dlength. (9.1)

To check the formula, use coordinates (s,u,z), with s arclength on
C. At u=z=0 the volume Jacobian is
1/|grad u cross grad z|. The transverse scalar kernel is

 tau^2/(u^2+z^2+tau^2)^2,

whose integral over R^2 equals pi, by polar coordinates, and whose
mass outside a fixed transverse radius tends to zero. Uniform
continuity of the remaining smooth factors and that tail bound
give (9.1). The k^2 part of D_tau tends to zero by dominated
convergence since it is bounded by k^2T and the zero set has volume
measure zero. Thus (9.1) retains the exact actual-source value
|v_h|^2=|integral hqP|^2 on the original interior nodal curve.

For the actual translations (8.1), at U=0 one has
v_b=-b dot grad U. At a rank-two point one can choose a constant
real b making this nonzero. It stays nonzero on a curve segment,
so the right side of (9.1) is strictly positive for a suitable
nonnegative chi. These are still smoothly matching controls with
zero boundary remainders. The formula is conditional on that
actual stratum; it does not construct a new U or assert its occurrence.
Other singular strata remain in the full D_tau and distributional
identity, without a claim that (9.1) classifies them.

## 10. First unpaid arrow and the separate global consumer

This finite probe has reached a complete signed identity on the
FULL original shell, with all singular contributions retained:

* the entire signed current C_tau in (3.2);
* the positive zero-set defect D_tau, including both wall layers
  and every interior zero, in (3.2),(4.3)--(4.6);
* both actual wall fluxes (3.6), with actual qP normal sources;
* the real divisor source quadratic (6.7), and the signed coupling
  c_h beta_h to the actual unit current in (7.3).

The first unpaid boundary implication is still

 h in H0 ==> integral_Gamma- h(y)M_j(s,y)dS_y=0
                 for every j<m and the ENTIRE s interval. (10.1)

The phase equation pays only the N_j quadrature. The full smooth
transpose still requires BOTH
Re(q partial_nu- Z_lambda)=0 and Re(r conjugate(lambda))=0;
support at the critical divisor supplies no omitted inner condition.
No new joint-transpose multiplier has been manufactured.

At arbitrary factors, isolated zeros and singular strata, the entire
analytic primitive-divisor remainder functions of accepted9777 remain
the endpoint. One regular chart, finite Sobolev order or nodal formula
is not substituted for that all-factor statement. Nothing here proves
H0=H, and the full-shell energy itself was used only for smooth h.

The two actual-source calibrations (8.5) and (9.1) show concretely why
one cannot infer a small zero-set defect from tangent matching.
The exact signed combination (3.7) returns the ordinary physical
Green identity. A new inequality would have to exploit correlation
of current, zero-set defect, normal traces and the SAME source, and
distinguish lower divisor jets from the already matched translations.
No such inequality, and no nonzero boundary remainder on H0, is proved.

Finally, even successful automatic lifting would remain tangent
information. It would not integrate into an equal-data path or
exclude an isolated original pair. That global consumer is separate.
General N/X/CB/SC uniqueness remains OPEN. No C043 capacity or
actual-pair-sequence premise, no positive/nonvanishing U, new physical
balls/tubes, source strength, incident direction, or second-matching
construction has been assumed.

Route assessment: uncertain for a correlated signed source estimate;
no for dropping the current/zero-set counterterms or inferring their
smallness merely from smooth matching. This derivation is AUTHOR /
UNVERIFIED and is not part of the single frozen N11 verifier call.

## 11. Comparison with the newly read MAIN22 and operator regularizations

Read at the later natural control point, after the first complete
version of this derivation: MAIN_22_GLOBAL_GAUGE_RESIDUAL.md and the
entire OPERATOR_HEARTBEAT_1152_GLOBAL_REGULARIZATION.md, including its
comparison subsection3a. Both are AUTHOR / UNVERIFIED advice.
Their wall concentration and translation diagnostic overlap with
Section8 here; this overlap is not counted as a second source advance.
The following identities are derived directly, not imported as facts.

Use tau=eta and D=S+tau^2. Their smooth quotient is

 f_tilde=v conjugate(U)/D.

It has zero trace on both walls. Our Section3 instead regularizes the
logarithmic connection in the quotient flux. Write

 K=grad v-v A_tau,  chi=S/D.

The exact change of variables, valid also at U=0, is

 D grad f_tilde=conjugate(U)K+(tau^2 v/D)grad conjugate(U). (11.1)

Indeed differentiating v conjugate(U)/D and using
grad S=conjugate(U)grad U+U grad conjugate(U) gives (11.1).
Consequently the operator note's D-weighted energy density is

 E_tilde=D|grad f_tilde|^2
  =(S/D)E_tau
    +(2tau^2/D^2)Re[conjugate(U)K dot conjugate(v)grad U]
    +(tau^4/D^3)T|grad U|^2.                              (11.2)

No equality between E_tilde and E_tau is assumed. The exact two
current densities and real fluxes satisfy

 C_tilde=2J dot(Im(f_tilde)grad Re(f_tilde)
                          -Re(f_tilde)grad Im(f_tilde))
         =C_tau+(2tau^2/D^2)J dot J_v,                    (11.3)
 F_tilde=Re[D conjugate(f_tilde)grad f_tilde]
         =chi F_tau+(tau^2 T/(2D^2))grad S.              (11.4)

To verify (11.3), on U!=0 write f_tilde=chi f with chi real.
The imaginary part of conjugate(f_tilde)grad f_tilde is
chi^2 Im(conjugate(f)grad f), since the term with grad chi is real.
Substitute (2.2); the resulting expression is smooth and so extends
to U=0. Formula (11.4) follows directly from (11.1).
F_tilde vanishes at both walls, whereas F_tau has the actual
physical flux (3.4). The difference is explicit, not discarded.

There are also two distinct exact forced equations for f_tilde:

 div(D grad f_tilde)+2iJ dot grad f_tilde=R_D,
 R_D=2tau^2[grad conjugate(U) dot grad(v/D)-k^2 f_tilde],  (11.5)
 div(S grad f_tilde)+2iJ dot grad f_tilde=R_S,
 R_S=tau^2 conjugate(U)[v Delta S+2grad S dot grad v]/D^2
                       -2tau^2 v conjugate(U)|grad S|^2/D^3,
 R_D=R_S+tau^2 Delta f_tilde.                             (11.6)

For (11.5), D grad f_tilde=grad(v conjugate(U))-f_tilde grad S.
Apply divergence, use LU=Lv=0 and
-grad S+2iJ=-2U grad conjugate(U). The remaining expression is
2grad conjugate(U) dot grad(v-U f_tilde)-2k^2tau^2 f_tilde,
and v-U f_tilde=tau^2 v/D. This gives (11.5) with no division by U.
Subtracting tau^2 Delta f_tilde and expanding its smooth quotient
gives (11.6). The full source in both residuals is obtained by
substituting the SAME -integral hqP and its interior derivatives.

Integrating (11.5) against conjugate(f_tilde) yields

 integral E_tilde
       =integral C_tilde-Re integral conjugate(f_tilde)R_D. (11.7)

The zero boundary energy flux is because f_tilde=0, not because
its normal flux vanishes. On the actual walls,

 D partial_nuOmega f_tilde=h|q|^2 on Gamma_-,
 D partial_nuOmega f_tilde=w conjugate(r) on Gamma_+.     (11.8)

Its unweighted residual integral is zero by the accepted shell
Green pairing, while the weighted residual in (11.7) need not
vanish. Equations (11.1)--(11.8) therefore reconcile the regularizers
and retain their different counterterms and current pairings.

On a noncritical wall patch the respective normal profiles, with
u=|a|rho/tau, have one-sided scaled integrals

 our E_tau: integral_0^infinity u^2/(1+u^2)^2 du=pi/4,
 operator E_tilde:
       integral_0^infinity(1-u^2)^2/(1+u^2)^3 du=pi/4,
 MAIN22 S|grad f_tilde|^2:
       integral_0^infinity u^2(1-u^2)^2/(1+u^2)^4 du=pi/8.

The last two follow from u=tan theta:
the integrands become respectively cos^2(2theta) and
sin^2(theta)cos^2(2theta). Integration over [0,pi/2] gives
pi/4 and pi/8. Their difference is tau^2|grad f_tilde|^2
and contributes pi/8. The identical pi/4 constants of the first
two energies do not identify their densities or erase (11.2).
The same actual translations exhibit positive wall layers in all
three forms, as both main/operator advice and Section8 show.

The additional content of this worker's probe is the explicit
all-zero logarithmic distribution topology (4.5)--(4.6), controlled
two-wall cutoff error (4.4), real-divisor flux coefficients (6.7),
normal-current source coupling (7.3)--(7.7), and conditional actual
interior nodal measure (9.1). It remains unverified and does not
claim the missing correlated source estimate.

The WHOLE prior N11 result has meanwhile been natively accepted
as fact0432438feecbf0d8, with exact full statement/proof/predecessor
readback. That fact's verified limitation and source-layer criterion
are the appropriate comparison; the present gauge calculations are
not included in its accepted scope. There was exactly one submission
this round and no submission of this gauge.

