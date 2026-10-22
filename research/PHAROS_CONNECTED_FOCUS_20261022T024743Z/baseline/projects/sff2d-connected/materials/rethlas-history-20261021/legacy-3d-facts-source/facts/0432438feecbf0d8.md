---
fact_id: 0432438feecbf0d8
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [9777c4cd61c4e2fd, ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual regular-divisor source layers and limitations of signed energy tests

Fix k>0 and d in S^2, before choosing obstacles, and use the single
incident plane p(x)=exp(ik d dot x) with coefficient one. Let D_- and
D_+ be nonempty bounded open subsets of R^3 with complete smooth
embedded one-sided boundaries Gamma_- and Gamma_+. Each material,
complete boundary and own exterior G_±=R^3 minus closure(D_±) is
connected, and closure(D_-) is compactly contained in D_+.
Let U_±=p+s_± be their sound-soft total fields, with outgoing s_± and
equal complete complex far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put U=U_-, Omega=D_+ minus closure(D_-), and L=Delta+k^2.
The material-outward normals are nu_±, and q=partial_nu- U,
r=partial_nu+ U. In particular U=0 on both original walls.

Let G(z,x) be the outgoing Dirichlet Green function of G_-, normalized
by L_z G(z,x)=-delta_x, and set P(x,y)=partial_nu_y G(x,y) for
y in Gamma_-. For real h in L^2(Gamma_-), define away from Gamma_-

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=Vh=v_h|Gamma+,  Ah=Im(conjugate(r)w_h),  B(h,g)=w_h+rg.

For smooth real h, v_h is the actual outgoing shape derivative with
complete inner trace -hq. The separated integral, rather than an
unasserted H^1 inner trace, defines it for general L^2 h.
All L^2 spaces use surface area. Set
H=ker A in real L^2 and H0=closure_L2(H intersect C-infinity_R).
These spaces are not assumed equal. The analytic-source and control
properties used below are the precise conclusions of facts
9777c4cd61c4e2fd and ccec61f8b1a236b2.

Assume an actual outer-wall analytic chart x=x(s,t) has a neighborhood
of a compact rectangle on which

 r(s,t)=rho(s,t)r0(s,t),  rho(s,t)=e(s,t)t^m,

where m is an integer at least one, e is a nowhere-zero real analytic
function, and r0 is a nowhere-zero complex-valued real analytic
function. The curve t=0 is a regular real divisor of this actual r.
This is an additional local hypothesis, not an assertion about every
zero of r. Fixed smaller rectangles may be used below.
For h in H put c_h=w_h/r0; it is real analytic.
For epsilon>0 define on the complete outer wall

 f_epsilon=epsilon^2/(epsilon^2+|r|^2),
 g_epsilon=-Re(conjugate(r)w_h)/(epsilon^2+|r|^2),
 E_epsilon=B(h,g_epsilon)=f_epsilon w_h  (h in H).

Every g_epsilon is a real smooth outer velocity. No uniform bound on
its norm or deformation interval is assumed. Let D=partial_t,
g_ab=partial_a x dot partial_b x, g^{ab}=(g_ab)^(-1), and
J=sqrt(det g_ab), where a,b range over s,t. Let chi be a real smooth
cutoff supported in the chart, equal to one on a smaller rectangle
meeting t=0. Define

 N_epsilon(h)=integral chi^2 J |D^m E_epsilon|^2 dsdt,
 c_j(s)=D^j c_h(s,0)/j!,
 M_j(s,y)=D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!,
 N_j(s,y)=D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!.

Re and Im act on real chart variables before holomorphic
complexification; all reciprocal-unit derivatives are included.
The following is one local source-layer and energy-test proposition.

1. Exact source layers and both energy transpose terms.

For all h in H the entire phase equation gives

 integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0,
 integral h N_j(s,.)=0,  c_j(s)=-integral h M_j(s,.).

Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|^2, and for
0<=ell<=m and A>0 set

 I_(m,ell)(A)=integral_R |partial_u^m[u^ell/(1+A u^(2m))]|^2 du.

This number is finite and positive. On the actual source subspace of
H where c_j vanishes identically on the chart for every j<ell,

 delta^(2m-2ell-1) N_epsilon(h)
  -> integral chi(s,0)^2 J(s,0)|r0(s,0)|^2 I_(m,ell)(A_*(s))
                    [integral_Gamma- h(y)M_ell(s,y)dS_y]^2 ds.

Convergence is uniform on its L^2 unit ball. If the first nonzero
coefficient of a fixed actual source has order ell<m and
chi(s,0)c_ell(s) is not identically zero, then for small epsilon
N_epsilon(h)>=C_h epsilon^((2ell-2m+1)/m) with C_h>0.
If all c_j for j<m vanish, then on each fixed smaller rectangle

 ||E_epsilon||_H^m <= C epsilon^(1/(2m))||h||_L2,

where H^m uses the induced metric, equivalently all coordinate
derivatives through order m. Consequently, for each fixed actual h,
an o(epsilon^(-1/(2m))) bound for ||D^m E_epsilon|| on every smaller
rectangle would force c_h to be divisible by rho in real analytic
functions. No such bound on all H or all smooth H is asserted.

The norm is the complete real quadratic source form

 N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                                   M_epsilon(y,z)dS_y dS_z,
 P_epsilon,m(s,t;y)=sum_(j=0)^m binom(m,j)(D^j f_epsilon)
                                           D^(m-j)P(x(s,t),y),
 M_epsilon(y,z)=Re{q(y)conjugate(q(z)) integral chi^2 J
                 P_epsilon,m(s,t;y)conjugate(P_epsilon,m(s,t;z))dsdt}.

For a complex smooth multiplier lambda, or a tangential distribution,
define Z_lambda(z)=<conjugate(lambda(x)),G(z,x)> on the complete outer
wall, K_lambda=Re(q partial_nu- Z_lambda), and
C_lambda=Re(r conjugate(lambda)). Distribution pairings are complex
linear in the test function. Extend by zero the smooth multiplier

 lambda_epsilon=(-1)^m J^(-1)D^m[J chi^2 D^m E_epsilon].

Then

 N_epsilon=-integral_Gamma- h K_(lambda_epsilon)
                       +integral_Gamma+ g_epsilon C_(lambda_epsilon)
           =-integral_Gamma- h K_(f_epsilon lambda_epsilon).

Neither K_lambda=0 nor C_lambda=0 is assumed for this multiplier.

2. Complete signed energy identity.

Use shell-side Fermi coordinates
X(s,t,n)=x(s,t)+n nu_+(x(s,t)) for -a<n<=0, with a>0 smaller than the
wall gap and tubular radius. Now g_ab,g^{ab},J_n are the actual metric,
inverse metric and surface density at n=constant. Put
b_geom=partial_n log J_n and beta^b=J_n^(-1)partial_a(J_n g^{ab}), so

 L=partial_n^2+b_geom partial_n+g^{ab}partial_a partial_b
                                              +beta^b partial_b+k^2.

Extend f_epsilon constantly in n. Choose real smooth eta(n), gamma(n)
equal to one near zero and zero near -a, with gamma>=0, and set
alpha=eta chi, p_der=m-1, z=D^p_der(f_epsilon v_h), and
phi_epsilon=alpha z. Extend phi by zero outside this chart in the
complete Omega. Its exact forcing F_epsilon=L phi_epsilon is

 F_epsilon=alpha{D^p_der[(Delta f_epsilon)v_h
                         +2g^{ab}(f_epsilon)_a(v_h)_b]
                        +[L,D^p_der](f_epsilon v_h)}
          +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,
 [L,D^p_der]u=-sum_(j=1)^p_der binom(p_der,j){
       (D^j b_geom)partial_n D^(p_der-j)u
      +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
      +(D^j beta^b)partial_b D^(p_der-j)u}.

The empty sum is zero. Delta is the actual Euclidean Laplacian in
these coordinates. In particular Delta f=g^{ab}f_ab+beta^b f_b and
Delta alpha=alpha_nn+b_geom alpha_n+g^{ab}alpha_ab+beta^b alpha_b.
Every unit, denominator, cutoff and metric derivative is retained.
Equivalently,

 F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y.

Write zeta_h=partial_nu+ v_h=-integral_Gamma- hq partial_nu_x P.
At n=0, phi=chi D^p_der E_epsilon and
phi_n=chi D^p_der(f_epsilon zeta_h).
For the vector field gamma(n)nu_+, extended by zero, the full-shell
Rellich identity is

 integral_Gamma+ (|phi_n|^2-|grad_Gamma phi|^2+k^2|phi|^2)
                         =integral_Omega R_epsilon dV,
 R_epsilon=2gamma Re(F_epsilon conjugate(phi_n))
       +(gamma'-b_geom gamma)|phi_n|^2
       -[gamma partial_n g^{ab}+(gamma'+b_geom gamma)g^{ab}]
                                         Re(phi_a conjugate(phi_b))
       +(gamma'+b_geom gamma)k^2|phi|^2.

The inner flux is zero because the test vanishes near that wall.
The integration domain and inner source remain complete.

Set a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)) and
C_m(s)=I_(m,0)(A_*(s)). For each actual h, uniformly for bounded
L^2 source norm on this fixed collar,

 delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
   -> -C_m(s)partial_n[J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_h(s,n)|^2]

in L^1(ds dn). In particular

 delta^(2m-1) integral_Omega R_epsilon dV
   -> -integral C_m(s)J(s,0)g^{tt}(s,0)chi(s,0)^2
                       |r0(s,0)|^2 [integral h M_0(s,.)]^2 ds.

This is exactly the leading limit of the negative tangential outer
flux. It repeats that actual source quadratic on both sides of the
identity and does not set it equal to zero.

3. Limitation witnessed by actual translations.

For every actual regular-divisor chart of the stated kind there are
allowed cutoffs and a nonzero constant real vector b such that the
fixed actual translation control h_b=b dot nu_- (rescaled to L^2 norm
one if desired) has

 v_b=ik(d dot b)U-b dot grad U,  w_b=-r(b dot nu_+).

All its boundary divisor remainders vanish, and its local H^m matching
error has the decay in part 1. Nevertheless for this SAME control,

 liminf_(epsilon->0) delta^(2m-1)integral_Omega |R_epsilon[v_b]|dV>0.

That absolute integral diverges at least as epsilon^((1-2m)/m),
although the signed leading integral is zero. This is a conditional
limitation of this absolute estimate, not a construction of a matching
pair or a nonliftable source.

4. Divisor transpose tests and the actual normal source.

For fixed s and 0<=j<m let T_j f=D^j[f(x(s,t))]_(t=0)/j! and set

 Z_j(z;s)=T_j[G(z,x)/r0(x)],
 Y_j(z;s)=T_j[partial_nu_x G(z,x)/r0(x)].

The actual normal vector and reciprocal unit are differentiated.
Then M_j=Re(q partial_nu- Z_j), N_j=Im(q partial_nu- Z_j).
Define lambda_j by conjugate(lambda_j)=r0^(-1)T_j, with
<r0^(-1)T_j,f>=T_j(f/r0). One has

 C_(lambda_j)=rho T_j=0,  K_(lambda_j)=M_j,
 C_(i lambda_j)=0,        K_(i lambda_j)=N_j.

A joint transpose multiplier requires BOTH K_lambda=0 on the complete
inner wall and C_lambda=0 on the complete outer wall.
The wanted boundary source conclusion is M_j perpendicular to H0;
it is not asserted or replaced by M_j=0.
Locally lambda_j cannot be a distributional limit of L^2 multipliers
with C_lambda=0: those satisfy Re(r0 conjugate(lambda))=0, whereas
Re(r0 conjugate(lambda_j))=T_j.

Extend r0 constantly in n and write z_h=v_h/r0=a_h^0+i b_h^0,
omega_a=(partial_a r0)/r0, W=(Delta_(Gamma_n) r0)/r0. Its equation is

 (z_h)_nn+b_geom(z_h)_n+Delta_(Gamma_n)z_h+k^2 z_h
                         +2g^{ab}omega_a(z_h)_b+W z_h=0.

At n=0 its real and imaginary equations retain

 (b_h^0)_nn+b_geom(b_h^0)_n
        =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,
 (b_h^0)_n=-integral_Gamma- h Im[q partial_nu_x P/r0],
 (a_h^0)_nn+b_geom(a_h^0)_n
        =-Delta_Gamma c_h-k^2 c_h
                     -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.

For a constant translation vector b, put b_n=b dot nu_+,
b_T=b-b_n nu_+, and H_geom=b_geom(s,t,0). Its exact normal trace is

 zeta_b/r0=ik(d dot b)rho+H_geom b_n rho
                  -b_T dot grad_Gamma rho
                  -rho b_T dot (grad_Gamma r0/r0).

In particular the complete normal-jet source moment of order m-1 is

 -integral_Gamma- (b dot nu_-)q partial_nu- Y_(m-1)
                      =-m e(s,0)b_T dot grad_Gamma t.

It is real and nonzero at a curve point for a suitable constant b,
although every target BOUNDARY moment M_j for that translation is zero.
Moreover every nonempty open subchart contains a point and an actual
translation with

 Im(zeta_b/r0)=rho[k d dot b-b_T dot Im(grad_Gamma r0/r0)] !=0.

Thus real outer boundary phase for actual matching controls does not
in general extend as real v_b/r0 through an open collar.

5. Scope of the remaining source and global questions.

Every identity retains the same complete hqP source. For every u in
the full shell eigenspace {u in H_0^1(Omega;C):Lu=0}, put
q_u=partial_nu- u, r_u=partial_nu+ u. One still has

 integral_Gamma+ g_epsilon r r_u
        =integral_Gamma- hq q_u+integral_Gamma+ E_epsilon r_u.

Both u=U and u=conjugate(U) are retained. Common translations and
axial rotations about an axis parallel to d annihilate the boundary
divisor remainders; they are not asserted to span H or H0.
The unpaid regular-chart source conclusion is

 integral_Gamma- h(y)M_j(s,y)dS_y=0
              for every h in H0, every j<m, and the entire s interval.

At arbitrary zero strata the endpoint remains the complete analytic
primitive-divisor remainder criterion of fact 9777c4cd61c4e2fd, with
all factors, multiplicities and analytic coefficient functions.
The proof recalls its full contour source formula; the regular-chart
calculation does not claim to treat every singular or isolated zero.
No uniform derivative bound on all phase controls, automatic lifting,
equal-data path, exclusion of an isolated original pair, or general
N/X/CB/SC uniqueness theorem is asserted.

## proof
# Complete proof of the regular-divisor source-layer and energy-test proposition

This submission uses exactly the accepted facts 9777c4cd61c4e2fd and
ccec61f8b1a236b2. No new external theorem is imported. The historical
source-scope and version labels in the following preserved N11 v2 body
record its authoring round; they are not a claim about this submission's
service status. Every mathematical line of that entire body is retained.
References in it to MAIN18 identify the calculation being checked; the
calculation, source bounds, limits, metric identity and actual-control
tests are proved here and do not use that unverified advice as a premise.
The proof's b in its Fermi operator is b_geom in the statement; its
b_vec or translation b is the constant real translation vector. These
local names designate different objects. Its section numbers are internal
equation locators, not undeclared external results.

# Differentiated physical energy at a regular divisor

AUTHOR DERIVATION v2 — UNVERIFIED. max, controlled round11, same project
and stage20261011T061631Z. No fact_submit turn is allocated or used.
This is one coherent source/norm/energy calculation, not a replacement
or resubmission of accepted9777c4cd61c4e2fd or ccec61f8b1a236b2.
The prior round10 bodies remain unchanged. MAIN18 is checked below,
not used as an accepted premise. General N/X/CB/SC remain OPEN.

The outcome is a concrete failure of one proposed energy-estimation
step, together with the exact actual-source term still requiring a
bound. No nonliftable source or original matching pair is constructed.

## 1. Original objects, regular chart, and the claimed producer

Fix k>0 and d in S2 before the obstacles and use only the incident
plane p(x)=exp(ik d.x), with coefficient one. Suppose the original
strictly nested CB pair D_- compactly contained in D_+ has equal
complete complex FF4 far fields. Both complete original smooth
one-sided boundaries Gamma_-/Gamma_+, their materials and their own
exteriors are connected. Keep the complete shell
Omega=D_+ minus closure(D_-), every shell mode, and the original
physical total field U=U_-; U=0 on both walls. The normals nu_-/nu_+
point out of their respective materials. Write

  L=Delta+k²,  q=partial_nu- U,  r=partial_nu+ U.

Let G(z,x) be the outgoing inner-exterior Dirichlet Green function,
L_z G(z,x)=-delta_x, and P(x,y)=partial_nu_y G(x,y). The accepted
facts supply, for real smooth h,

  v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
  w_h=Vh=v_h|Gamma+,  Ah=Im(bar(r)w_h),  B(h,g)=w_h+r g.       (1.1)

They also supply the separated-kernel extension for real L2 h,
the full real/distributional transpose, outer analyticity, and uniform
analytic source bounds. An L2 source is not assigned an inner H1 trace.
Set H=ker A in real L2 and
H0=closure_L2(H intersect C-infinity_R). These remain distinct.

On the ACTUAL regular divisor chart under investigation suppose

  x=x(s,t),  r=rho r0,  rho=e(s,t)t^m,  m>=1,                 (1.2)

where e is a nonzero real analytic unit and r0 is complex real-analytic
and nowhere zero on a compact rectangle. This is a conditional chart
of the original r, not an assertion that it occurs or a substituted
global model. The real zero curve is t=0. In this file "transverse jet"
means differentiation in t within Gamma_+; "normal jet" means
differentiation in the material normal nu_+.

For every actual h in H, accepted9777 gives

  w_h=r0 c_h,                 c_h real analytic.             (1.3)

All estimates below on such a chart may shrink it by fixed amounts
independent of h. Since r0 is nonzero, c_h=w_h/r0 and all its fixed
derivatives there have bounds C_N||h||_L2.

For the SAME h define on the complete outer wall

  Q=|r|², d_epsilon=epsilon²+Q, f_epsilon=epsilon²/d_epsilon,
  g_epsilon=-Re(bar(r)w_h)/d_epsilon,
  E_epsilon=B(h,g_epsilon)=f_epsilon w_h,  h in H.            (1.4)

The last equality follows from
E_epsilon=(epsilon² w_h+i r Ah)/d_epsilon, before imposing Ah=0.
Each g_epsilon is real and smooth and is an actual allowed outer
shape velocity. Its norm and deformation interval need not be uniform.

The desired producer is a uniform bound, preferably a positive power
of epsilon, on partial_t^m E_epsilon for smooth h in H with
||h||_L2<=1. Sections2--3 identify its full source content.
Sections4--6 perform the differentiated physical energy test.
Section7 directly tests the remaining point/transverse/normal jets.

## 2. Complete differentiation and the source quadratic form

Let g_ab=partial_a x.partial_b x, g^{ab} its inverse, and
J=sqrt(det g_ab)>0, with a,b in {s,t}. These are the ACTUAL metric
coefficients. Choose a real smooth cutoff chi compactly supported
in the chart, equal to1 on a smaller rectangle meeting t=0.
Write D=partial_t and

  N_epsilon(h)=integral chi² J |D^m E_epsilon|² dsdt.          (2.1)

No coefficient derivative is omitted in the following recurrences.
For a multi-index alpha in (s,t), put f_alpha=partial^alpha f_epsilon.
Then

  f_0=epsilon²/d_epsilon,
  f_alpha=-d_epsilon^(-1)
        sum_(0<beta<=alpha) binom(alpha,beta) Q_beta
                                      f_(alpha-beta),       (2.2)

where

  Q_alpha=sum_(alpha1+alpha2+alpha3+alpha4=alpha)
     multinomial(alpha;alpha1,alpha2,alpha3,alpha4)
     rho_alpha1 rho_alpha2 (r0)_alpha3 (bar r0)_alpha4.        (2.3)

Here Q=rho² r0 bar(r0); all conjugations are on real chart variables.
For rho=e t^m,

  partial_s^a partial_t^j rho
    =sum_(l=0)^min(j,m) binom(j,l) m!/(m-l)!
                    t^(m-l) partial_s^a partial_t^(j-l)e.    (2.4)

Thus derivatives of the actual unit e and both components of r0,
including cross terms, are present. Recurrence (2.2) is obtained by
differentiating d_epsilon f_epsilon=epsilon²; it is valid at t=0.
For example f_t=-epsilon² Q_t/d_epsilon² and
f_tt=2epsilon² Q_t²/d_epsilon³-epsilon² Q_tt/d_epsilon².

The full differentiated source is

  D^m E_epsilon(s,t)
    =-integral_Gamma- h(y)q(y) P_epsilon,m(s,t;y)dS_y,
  P_epsilon,m=sum_(j=0)^m binom(m,j) f_(0,j)
                                     D^(m-j)P(x(s,t),y).    (2.5)

All derivatives of the chart map in D^j P are included by composition
with the displayed x(s,t). No q component is replaced by a free load.
Consequently (2.1) is the exact real quadratic source form

  N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                         M_epsilon(y,z)dS_y dS_z,
  M_epsilon(y,z)=Re{q(y)bar(q(z))
       integral chi² J P_epsilon,m(s,t;y)
                         bar(P_epsilon,m(s,t;z)) dsdt}.      (2.6)

This positive semidefinite form is evaluated only on the actual h.
It is not positivity of a mixed stress, nor an independent choice of
any of its source coefficients.

There is also an exact integration-by-parts/Green version. Extend by
zero outside the chart the smooth function

  lambda_epsilon=(-1)^m J^(-1)
                 D^m[J chi² D^m E_epsilon].                (2.7)

Thus every derivative of J and chi in this formal adjoint is retained.
For example the D^m numerator is
sum_(a+b+c=m) multinomial(m;a,b,c)(D^a J)(D^b chi²)
D^(m+c)E_epsilon. There are no edge terms because chi is compactly
supported. The actual Green transpose from ccec gives

  N_epsilon
    =-integral_Gamma- h K_(lambda_epsilon)
                         +integral_Gamma+ g_epsilon C_(lambda_epsilon)
    =-integral_Gamma- h K_(f_epsilon lambda_epsilon),        (2.8)
  K_lambda=Re(q partial_nu- Z_lambda),
  C_lambda=Re(r bar(lambda)),
  Z_lambda(z)=integral_Gamma+ G(z,x)bar(lambda(x))dS_x.

The second equality uses E_epsilon=f_epsilon w_h with real f_epsilon.
The complete outer term in the first equality has not disappeared
by the phase equation. In general neither C_(lambda_epsilon)=0 nor
C_(f_epsilon lambda_epsilon)=0 holds. Imposing also K_lambda=0 would be
an additional transpose condition, not a consequence of choosing an
energy test. Formula (2.8) names the exact signed physical pairing
that a derivative-energy estimate would have to bound.

## 3. Uniform source-layer calculation and check of MAIN18

Take real components BEFORE any holomorphic extension, and define
the two complete original-source kernels

  M_j(s,y)=(1/j!) D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0),
  N_j(s,y)=(1/j!) D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0).     (3.1)

Derivatives of r0^(-1) are part of these kernels. Explicitly, if
u=1/r0, then u_0=1/r0 and
u_alpha=-r0^(-1)sum_(0<beta<=alpha)binom(alpha,beta)
(r0)_beta u_(alpha-beta). In (3.1) one uses the product sum
D^j(uP)=sum_a binom(j,a)(D^a u)(D^(j-a)P).
Thus q, both phase components, and all inverse-unit derivatives stay.

For h in H the ENTIRE local phase equation is

  integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0.     (3.2)

Indeed Ah=-rho |r0|² times that integral. Cancel the nonzero analytic
factor as a germ and then continue on the real chart. In particular
every s and t derivative of (3.2) is zero. Define

  c_j(s)=(1/j!)D^j c_h(s,0)
        =-integral_Gamma- h(y)M_j(s,y)dS_y.                 (3.3)

Equation (3.2) gives the corresponding N_j moments, not the M_j
moments. This distinction does not assert that an M_j moment is
actually nonzero on H.

Here is a quantitative version that retains the source family.
Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|²>0, and

  I_(m,l)(A)=integral_R
      |partial_u^m[u^l/(1+A u^(2m))]|² du,   0<=l<=m.       (3.4)

This is finite and strictly positive. The rational function is not a
polynomial of degree<m; its m-th derivative cannot vanish identically.
At infinity that derivative is O(|u|^(l-3m)), including l=m.

For 0<=l<=m restrict, if needed, to the ACTUAL sources whose coefficient
functions c_j vanish identically for j<l on this chart. No existence of
a source with c_l nonzero is assumed. Taylor's integral formula then
writes c_h=t^l beta_h with bounds for every fixed derivative of beta_h
by C||h||_L2 on a smaller rectangle. For l=0 this just says beta_h=c_h.
The exact rescaled expression is

  delta^(m-l)D^m E_epsilon(s,delta u)
   =partial_u^m[
       u^l r0(s,delta u)beta_h(s,delta u)
        /(1+|e(s,delta u)r0(s,delta u)|² u^(2m))].            (3.5)

On each fixed bounded u interval this tends uniformly to
r0(s,0)c_l(s) partial_u^m[u^l/(1+A_*(s)u^(2m))].
The convergence is uniform for ||h||_L2<=1 in the specified actual
source subspace.

We give the tail justification, so no assertion rests on convergence
on expanding intervals. Let A(s,t)=|e r0|². It has a positive lower
bound, and all required derivatives are bounded. For |u|>=1 within
the rescaled chart, the product rule and (2.2) give

  |partial_u^a(1+A(s,delta u)u^(2m))^(-1)|
                                  <=C_a |u|^(-2m-a).      (3.6)

Every derivative of A(s,delta u) costs delta; delta|u| is bounded
on the fixed chart, which pays each lost power of u. The same
observation gives
|partial_u^b[r0(s,delta u)beta_h(s,delta u)]|
<=C_b||h|| |u|^(-b). Applying the product rule to u^l proves that
the absolute value of (3.5) is bounded by
C||h||(1+|u|)^(l-3m), uniformly in epsilon. This square is integrable.
For |u|<=1 the uniform bound follows directly from (2.2).
These estimates also apply after the finitely many s derivatives
used below.

Dominated convergence, or a fixed tail followed by uniform convergence
on its complement, now proves

  delta^(2m-2l-1) N_epsilon(h)
   -> integral chi(s,0)² J(s,0)|r0(s,0)|²
                       c_l(s)² I_(m,l)(A_*(s)) ds.         (3.7)

The convergence of these quadratic forms is uniform on the unit ball
of the indicated actual source subspace. This is more than a freely
prescribed-trace rescaling: substitution of (3.3) makes the limit

  integral chi(s,0)² J(s,0)|r0(s,0)|² I_(m,l)(A_*(s))
          [integral_Gamma- h(y)M_l(s,y)dS_y]² ds.           (3.8)

Every source is the SAME h and the full original qP appears twice.
No sign of h or missing source component was assumed.

If a fixed actual source has a first nonzero coefficient l<m, shrink
the s interval until its magnitude is bounded below. Formula (3.7)
gives N_epsilon>=c epsilon^((2l-2m+1)/m). This checks MAIN18's divergent
lower bound. If all j<m coefficients vanish, take l=m in (3.5)--(3.6)
and apply the same bounds to mixed derivatives of total order<=m.
They give

  ||E_epsilon||_H^m(smaller chart)
                 <=C epsilon^(1/(2m))||h||_L2              (3.9)

on that locally divisible source subspace. This does not require
asserting global membership in the smooth lifting domain.
The real-coordinate and metric Sobolev norms are equivalent on the
fixed compact chart, since their smooth coefficient matrices and
inverses are bounded.

Thus MAIN18's fixed-source criterion and exponents are correct at
author level, with no amendment to round10. Even the weaker bound
||D^m E_epsilon||=o(epsilon^(-1/(2m))) would force local divisibility:
the least divergent possible nonzero coefficient is l=m-1.
But none of (3.7)--(3.9) proves that bound on all of H intersect smooth.
The actual producer still needs to kill (3.8). Continuity of each
source kernel would extend a proved vanishing on smooth H to H0,
not automatically to H.

## 4. Complete differentiated PDE, including the collar metric

Use shell-side Fermi coordinates

  X(s,t,n)=x(s,t)+n nu_+(x(s,t)),        -a<n<=0,

with a fixed positive a smaller than the original wall gap. The collar
is a place for a TEST; the integration domain below is the COMPLETE
Omega. Write g_ab(s,t,n), g^{ab}(s,t,n), J_n=sqrt(det g_ab),
b=partial_n log J_n, and

  beta^b=J_n^(-1)partial_a(J_n g^{ab}).

The exact scalar operator is

  L=partial_n²+b partial_n+g^{ab}partial_a partial_b
                         +beta^b partial_b+k².             (4.1)

All metric derivatives below are of these actual functions.
They can equivalently be generated by
partial_t^j(g^{-1})=-g^{-1}sum_(l=1)^j binom(j,l)
(partial_t^l g)partial_t^(j-l)(g^{-1}), and
partial_a log J_n=(1/2)tr(g^{-1}partial_a g).
Thus derivatives of the inverse, determinant and beta coefficients
are not treated as constants.

Extend f_epsilon(s,t) constantly in n. Let p_der=m-1,
eta(n)=1 near0 and zero near -a, and alpha(s,t,n)=eta(n)chi(s,t).
Put

  phi_epsilon=alpha D^p_der(f_epsilon v_h).                (4.2)

The cutoff is smooth, supported inside the displayed collar chart,
and identically zero near the COMPLETE inner wall. Set z=D^p_der(fv).
The complete forcing is

  F_epsilon=L phi_epsilon
    =alpha{D^p_der[(Delta f)v_h+2g^{ab}f_a(v_h)_b]
                             +[L,D^p_der](f v_h)}
       +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,    (4.3)
  Delta f=g^{ab}f_ab+beta^b f_b,
  Delta alpha=alpha_nn+b alpha_n+g^{ab}alpha_ab+beta^b alpha_b,
  [L,D^p_der]u
    =-sum_(j=1)^p_der binom(p_der,j){
        (D^j b)partial_n D^(p_der-j)u
       +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
       +(D^j beta^b)partial_b D^(p_der-j)u}.                (4.4)

For p_der=0 the sum is empty. The signs in (4.4) follow by expanding
D^p_der(b partial_n u), and the same product rule for the other variable
coefficients. All outer-cutoff and normal-cutoff derivatives in (4.3)
are retained. The first D^p_der block, for example, is exactly

  sum_(j+l+v=p_der) multinomial(p_der;j,l,v){
   (D^j g^{ab})(D^l f_ab)(D^v v_h)
   +(D^j beta^b)(D^l f_b)(D^v v_h)
   +2(D^j g^{ab})(D^l f_a)(D^v (v_h)_b)}.                  (4.5)

Equations (2.2)--(2.4) provide every denominator/rho/r0 derivative in
this expression and in (4.4). In particular the term
alpha g^{tt}(D^(m+1)f)v_h is present in the highest transverse order.
It is not removed by Ah=0.

There is an exact full-source form for ALL these terms:

  phi_epsilon(X)=-integral_Gamma- h(y)q(y)
                  alpha D^p_der[f_epsilon P(X,y)]dS_y,
  F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y. (4.6)

No boundary integral was truncated in y. Every original qP component
enters the volume forcing, not just a selected leading moment.
At the actual outer wall,

  phi_epsilon=chi D^p_der E_epsilon,
  partial_n phi_epsilon=chi D^p_der(f_epsilon zeta_h),
  zeta_h=partial_nu+ v_h
        =-integral_Gamma- h q partial_nu_x P(x,y)dS_y.       (4.7)

The normal vector's s,t derivatives are included when differentiating
the last kernel. Coordinates commute before evaluation, so (4.7)
has no suppressed commutator. eta'=0 near0.

For completeness, the uncut bilinear shell Green formula, for any
smooth test Z, is

  integral_Omega v_h LZ
    =integral_Gamma+ (w_h partial_nu+ Z-Z zeta_h)
      +integral_Gamma- (h q partial_nu- Z
                                    +Z partial_nu- v_h).  (4.8)

Both signs use the shell inner normal -nu_-. With tests vanishing
near Gamma_- these last terms are exactly zero; the physical source
in (4.6)--(4.7) is still the complete hq. A cutoff in a mathematical
test neither deletes a wall nor changes the fluid domain.

## 5. Exact real energy identity and its leading physical term

Choose a real vector field X_vec=gamma(n)nu_+ in the outer collar, with
gamma=1 near0, gamma>=0, and gamma zero before the collar ends.
Extend it by zero to the rest of the full shell. It need not be
tangent to the physical walls. For any smooth phi the Euclidean
vector field

  T=2Re[(X_vec.grad bar(phi))grad phi]
                             -X_vec(|grad phi|²-k²|phi|²)

satisfies

  div T=2Re[(Lphi)X_vec.grad bar(phi)]
       +2Re(partial_i phi partial_j bar(phi))partial_i (X_vec)_j
                         -(div X_vec)(|grad phi|²-k²|phi|²). (5.1)

This follows by the ordinary product rule: the second-derivative
cross terms cancel and the k² term restores L. Integrating over
the complete Omega with phi=phi_epsilon gives

  integral_Gamma+ (|partial_n phi|²-|grad_Gamma phi|²+k²|phi|²)
                    =integral_Omega R_epsilon dV,          (5.2)

where in the collar, exactly,

  R_epsilon=
     2gamma Re(F_epsilon bar(phi_n))
    +(gamma'-b gamma)|phi_n|²
    -[gamma partial_n g^{ab}+(gamma'+b gamma)g^{ab}]
                                      Re(phi_a bar(phi_b))
    +(gamma'+b gamma)k²|phi|².                              (5.3)

To verify the metric term, div X_vec=gamma'+b gamma, while the tangential
part of twice the symmetric gradient of X_vec has contravariant
coefficients -gamma partial_n g^{ab}. Its normal part is 2gamma'.
Thus (5.3) includes the normal variation of the surface metric.
The inner boundary flux is zero because phi and its derivatives
are zero there. No patch-edge terms occur. Omega has no boundary
at infinity; no radiation term has been asserted zero for v_h.

Every outer boundary term in (5.2) is kept. In particular
|partial_n phi|² is (4.7), not an imposed zero. The tangential term is

  g^{tt}|chi D^m E+chi_t D^p_der E|²
  +2g^{st}Re[(chi D^m E+chi_t D^p_der E)
                 conjugate(chi partial_s D^p_der E+chi_s D^p_der E)]
  +g^{ss}|chi partial_s D^p_der E+chi_s D^p_der E|²,        (5.4)

integrated with J. This gives the target norm and all its lower
cross/cutoff terms explicitly. The positive definiteness of the
fixed metric makes it comparable to the corresponding coordinate
derivatives; no sign is assigned to the right side of (5.2).

The leading singular scale can be computed, including its metric
cancellation. Put delta=epsilon^(1/m), let

  F_s(u)=1/(1+A_*(s)u^(2m)),
  a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)),
  C_m(s)=integral_R |F_s^(m)(u)|²du>0.                     (5.5)

This a_h is still the complete original source integral (1.1).
There is no change of h with epsilon. On bounded u intervals,

  phi(s,delta u,n)=delta^(-p_der)a_h(s,n)F_s^(p_der)(u)
                                                   +O(delta^(1-p_der)),
  phi_n=delta^(-p_der)(a_h)_n F_s^(p_der)+O(delta^(1-p_der)),
  phi_t=delta^(-m)a_h F_s^(m)+O(delta^(1-m)),
  F_epsilon=delta^(-m-1)g^{tt}(s,0,n)a_h F_s^(m+1)
                                                   +O(delta^(-m)). (5.6)

All errors here are uniform on compact (s,n,u) sets for bounded
actual source norm. They follow from (4.1)--(4.6), or by directly
applying L to (4.2). The rational derivative bounds (3.6), with
the smooth n coefficients on a compact collar, give integrable
majorants for the products in (5.3). Hence the following limit is
also valid after integrating in t and then in (s,n), and in L1(s,n):

  delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
     -> -C_m(s)partial_n{
           J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_h(s,n)|²}.       (5.7)

Here is the full principal cancellation. The first term of (5.3)
contributes, before multiplication by J_n,

  2gamma g^{tt} Re(a_h bar((a_h)_n))
                        integral F_s^(m+1)F_s^(m-1)
   =-gamma g^{tt}partial_n|a_h|² C_m.

Integration by parts in u is legitimate by the decay in (3.6),
and gives integral F_s^(m+1)F_s^(m-1)=-C_m. The only other term at
this scale is the tt metric stress

  -[gamma partial_n g^{tt}+(gamma'+b gamma)g^{tt}]
                                               |a_h|² C_m.

Multiplying by J_n, with partial_n J_n=bJ_n, their sum is EXACTLY
the derivative in (5.7). The nn, ss, st, mass and cutoff effects
of smaller transverse order tend to zero at this leading scale;
they remain in the exact identities (4.3)--(5.4). No derivative
of r0, e or the metric was set to zero to obtain this cancellation.

At the inner end of the test collar eta=0. At n=0, gamma=eta=1.
Thus integration of (5.7) gives

  delta^(2m-1) integral_Omega R_epsilon
   -> -integral C_m(s)J(s,0)g^{tt}(s,0)
                          chi(s,0)²|w_h(s,0)|² ds.         (5.8)

The outer normal-derivative and mass terms of (5.2) are smaller by
delta² at this scale, and its tangential term has precisely the
negative limit on the right of (5.8). The phase equation makes
w_h(s,0)=r0(s,0)c_0(s); it does not make this expression zero.
Consequently the leading physical energy balance is the same
positive source quadratic (3.8), with the metric factor g^{tt},
on BOTH sides of (5.2). It is a normal fundamental-theorem identity,
not a new equation setting the source quadratic to zero.

This identifies the first uncontrolled term without prescribing
c_0 independently:

  integral C_m J g^{tt} chi(s,0)² |r0(s,0)|²
             [integral_Gamma- h(y)M_0(s,y)dS_y]² ds.        (5.9)

If this happens to vanish for all actual phase sources, the higher
j<m source terms in (3.8) still remain. No claim of a nonzero
value of (5.9) on H has been made.

## 6. A definite failure of absolute energy estimation, using an actual control

One might try to bound the right side of (5.2) in absolute value
term by term by a small source norm. That step fails on an ACTUAL
matching control, conditionally on the regular chart (1.2).

For a constant real vector b, accepted ccec gives the common
translation control h_b=b.nu_- and actual field

  v_b=ik(d.b)U-b.grad U,   w_b=-r(b.nu_+).                  (6.1)

Its outer matching speed is b.nu_+, so c_h=-rho(b.nu_+) and
ALL its primitive remainders vanish. Its actual regularization
therefore satisfies (3.9); normalize h_b in L2 if needed.

We show that some such b has v_b(X(s,0,n)) not identically zero
in the test collar. This is a finite local consequence of the
original PDE, not a chosen lower source. At a point of the regular
curve choose orthonormal tangent coordinates, with t normal to the
curve within the wall and s along it; this preserves the form (1.2)
by changing the unit e. The leading normal trace is
r=a_0 t^m plus higher-degree terms, a_0=e(s0,0)r0(s0,0)!=0.

The Taylor equations for U in Fermi coordinates show that every
homogeneous term of degree<=m vanishes: each has zero value and
zero normal derivative on n=0 and its normal second derivative
is determined by the lower-degree equation. At degree m+1 the
principal Euclidean Laplacian is the only term of that degree.
The unique HARMONIC polynomial with zero value and normal derivative a_0 t^m
on n=0 is

  U_(m+1)(s,t,n)=a_0 Im[(t+i n)^(m+1)]/(m+1).              (6.2)

Uniqueness follows by the same polynomial recursion in n; no
separate harmonic polynomial with zero Cauchy data can be added.
There is no s term in its prescribed leading Cauchy data.
For m even its normal derivative on t=0 is a nonzero multiple of
a_0 n^m; for m odd its t derivative is such a multiple. Choose
the corresponding CONSTANT ambient vector b at the chart center.
The term ik(d.b)U in (6.1) has higher order. Hence v_b on t=0
is nonzero at some sufficiently small negative n, and by continuity
on a nonempty set of (s,n). The chosen nonzero constant b has
h_b not identically zero on the complete bounded inner wall
(use an extremum of the linear function b.x).

Choose chi positive around that s and eta,gamma positive at such n.
For this SAME normalized actual control, let

  H_b(s,n)=J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_b(s,n)|².

It is nonnegative and positive somewhere, but is zero at n=0
because r=0 on t=0, and zero at the inner end because eta=0.
Therefore its normal derivative has nonzero absolute integral.
The L1 convergence in (5.7) and
|integral_t R J_n dt|<=integral_t |R|J_n dt imply

  liminf_(epsilon->0) delta^(2m-1)
                       integral_Omega |R_epsilon[v_b]|dV
       >=integral C_m(s)|partial_n H_b(s,n)|dsdn>0.         (6.3)

The unscaled absolute integral thus diverges at least as
epsilon^((1-2m)/m), although the TRUE H^m boundary error tends to0
at rate epsilon^(1/(2m)). Even the absolute value of the combined
Rellich volume density is too large; summing absolute values of its
individual forcing/stress terms is no improvement.

Its signed leading integral is zero, as (5.8) requires. The
cancellation is essential even on these exactly liftable physical
controls. This is a definite obstruction to THIS absolute weighted
energy estimate, not a counterexample to a sharper signed identity,
automatic lifting, existence/nonexistence of a matching pair, or
general uniqueness. The actual phase-compatible source estimate is
not refuted by this test.

## 7. Direct full point, transverse-jet and normal-jet source test

The first possible unpaid implication is already

  h in H intersect smooth  ==>  integral h M_0(s,.)=0
                                      for all s.          (7.1)

If (7.1) holds, (3.8) requires the analogous statement for each
j<m. Work directly with the SAME original Green function. For
fixed s and j<m let T_j f=(1/j!)D^j f(x(s,t))_(t=0) and put

  Z_j(z;s)=T_j[G(z,x(s,t))/r0(s,t)],
  Y_j(z;s)=T_j[partial_nu_x G(z,x(s,t))/r0(s,t)].            (7.2)

The T_j includes every derivative of the reciprocal unit. In Y_j
it also differentiates the actual normal field. These are point
Green probes with the indicated jets, not independent physical
sources or new illuminations. By separation from Gamma_-,

  M_j=Re(q partial_nu- Z_j), N_j=Im(q partial_nu- Z_j),
  Re/Im(q partial_nu- Y_j)
    =T_j Re/Im[q partial_nu_x P(x(s,t),y)/r0(s,t)].          (7.3)

In particular c_j=-integral h M_j and integral h N_j=0.
All kernels are smooth on the COMPLETE inner wall and analytic
in s. No evaluation away from the real chart is followed by a
nonholomorphic Re operation.

Both real transpose equations can now be checked explicitly.
Let bar(lambda_j)=(1/r0)T_j as a tangential point distribution.
Then Z_(lambda_j)=Z_j and

  C_(lambda_j)=Re(r bar(lambda_j))=rho T_j=0,               (7.4)
  K_(lambda_j)=M_j.

For the phase quadrature use lambda_j^phase=i lambda_j.
Its potential is -i Z_j, and

  C_(lambda_j^phase)=0, K_(lambda_j^phase)=N_j.              (7.5)

Equation (3.2) proves N_j perpendicular to H; it does NOT prove
N_j=0 on all inner controls. Similarly the wanted conclusion is
M_j perpendicular to H0, not the stronger condition M_j=0.
A joint B* multiplier would require BOTH C_lambda=0 and
K_lambda=0 on the complete inner wall. Neither (7.4) nor support
at r=0 supplies that second equation. No joint-transpose kernel
is claimed from these point probes.

An attempted local continuation of the phase condition encounters
a further explicit actual kernel. To see this with every unit term,
extend r0 constantly in n and define in the original collar

  z_h=v_h/r0=a_h^0+i b_h^0,
  omega_a=(partial_a r0)/r0,
  W=(Delta_(Gamma_n) r0)/r0.

These a_h^0,b_h^0 are real components, unrelated to the cutoff a_h
of (5.5). Direct substitution into Lv_h=0 gives

  (z_h)_nn+b(z_h)_n+Delta_(Gamma_n)z_h+k²z_h
                        +2g^{ab}omega_a(z_h)_b+W z_h=0.   (7.6)

In particular W=g^{ab}(r0)_ab/r0+beta^b(r0)_b/r0;
all metric and first/second unit derivatives are retained.
On the outer wall, b_h^0=0 and a_h^0=c_h. Hence

  (b_h^0)_nn+b(s,t,0)(b_h^0)_n
    =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,             (7.7)
  (b_h^0)_n(s,t,0)
    =-integral_Gamma- h(y)Im[
            q(y)partial_nu_x P(x(s,t),y)/r0(s,t)]dS_y.     (7.8)

All s,t derivatives of b_h^0's boundary value vanish, but (7.8)
is not supplied by the phase equation. At (s,0), (7.7) is the
first precise normal-jet physical pairing that a Cauchy-continuation
attempt would also have to control. It is the SAME h, with the
whole qP normal derivative retained. If one writes r0=R exp(i theta)
locally, its right side is
-2grad theta.grad c_h-(Delta theta+2grad log R.grad theta)c_h;
there is no positive multiple of |c_h|².

For clarity the real equation at the same wall is also retained:

  (a_h^0)_nn+b(a_h^0)_n
    =-Delta_Gamma c_h-k²c_h
        -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.          (7.9)

Repeated normal differentiation of (7.6), with the full derivatives
of b,g^{ab},beta^b and W, determines higher normal jets from the
two initial actual traces c_h and zeta_h/r0. This is a recurrence,
not a further zero Cauchy condition. Equations (7.7)--(7.9) therefore
do not turn the known imaginary point moments into (7.1). No free
normal trace is chosen here to argue otherwise.

The actual translation controls give a further check of these NORMAL
kernels, without selecting any new trace. Write H_geom=b(s,t,0)
for the mean-curvature coefficient in (4.1), let b_vec be a constant
real translation vector, and put
b_n=b_vec.nu_+, b_T=b_vec-b_n nu_+. Since the whole wall trace of U
is zero, its Hessian satisfies
Hess U(nu_+,tau)=partial_tau r for tangent tau and
Hess U(nu_+,nu_+)=-H_geom r. Differentiating the actual field (6.1)
therefore gives the exact identity

  zeta_(b_vec)/r0
    =ik(d.b_vec)rho+H_geom b_n rho
       -b_T.grad_Gamma rho
       -rho b_T.grad_Gamma(log r0).                       (7.10)

Here grad(log r0) means grad r0/r0 and needs no global choice of a
logarithm. Thus for j=m-1 the complete normal-jet source moment is

  -integral_Gamma- (b_vec.nu_-)q partial_nu- Y_(m-1)
       =-m e(s,0)b_T.grad_Gamma t,                        (7.11)

which is REAL and nonzero at a chosen curve point when b_vec is
chosen transverse to the curve within its tangent plane. In
particular the real normal-jet kernel at this order does not
annihilate all smooth phase sources; its imaginary part does
annihilate these particular translations. Formula (7.11) does not
contradict the target boundary moments M_j, all of which vanish
for the same translations. It prevents replacing the full normal
kernel by a zero source in (7.6).

There is also an actual obstruction to extending boundary phase
through an entire open collar. From (7.10),

  Im(zeta_(b_vec)/r0)
       =rho[k d.b_vec-b_T.grad_Gamma(arg r0)].             (7.12)

Every nonempty open chart of the compact connected analytic outer
wall contains a point with d.nu_+!=0: otherwise analyticity would
give d.nu_+=0 on the whole wall, contradicting a maximum of d.x.
The nonzero set of rho is dense too. Choose a point in the chart
where both are nonzero and set the CONSTANT b_vec equal to its
outer normal. At that point b_T=0 and (7.12) is nonzero. The
corresponding actual translation has real v_b/r0 on the entire
outer chart but a nonzero imaginary normal derivative there.
Therefore boundary phase implies collar phase is false even on
these original-source matching controls. This does not assert a
nonzero imaginary normal jet of order j<m on the critical curve;
the precise critical-stratum claim remains (7.11).

There is an unconditional local caution about approximating the
point test. Every L2 multiplier with C_lambda=0 on this chart obeys
Re(r0 bar(lambda))=0 almost everywhere, since rho is real and nonzero
almost everywhere. The equation survives distributional limits.
But Re(r0 bar(lambda_j))=T_j, whereas
Re(r0 bar(lambda_j^phase))=0. Thus the real point probe (7.4) cannot
be approximated in distributions by these regular phase multipliers,
even locally on the chart. This concerns the outer test topology
only. It neither proves nor disproves M_j perpendicular to H0
after the actual source map is applied.

The accepted radiation identity remains another scope check:
each nonzero proper-support lambda_j has positive radiation norm
and the backward angular zero; adding any complete-shell conormal
density leaves its radiation unchanged. These are precisely the
conclusions of9777, not a proof that the source moments vanish.
We do not repeat an incoming radiation-return field as an outgoing
shape source, or turn mixed stress into a nonnegative pairing.

## 8. Arbitrary factors, complete shell checks, and the endpoint

The regular chart probe does not replace the general analytic divisor.
For completeness the retained general source operator is as follows.
Write the actual primitive factorization r=rho(a0+i b0),
gcd(a0,b0)=1, and prepare a0=e0 P0, rho=e_rho D in a common
regular direction. Let P0 have degree n (P0=1 if n=0),
D(s,t)=sum_(l=0)^M d_l(s)t^l be monic with M>=1, and d_M=1.
Use nested fixed contours |xi|=R0>|zeta|=Rrho outside all the
prepared roots, and set

  beta_j(s,zeta)=sum_(l=j+1)^M d_l(s)zeta^(l-1-j),
  K_j(s,y)=(1/(2pi i)^2)oint_zeta oint_xi
     beta_j(s,zeta) Re[q(y)P(x(s,xi),y)]
       /[D(s,zeta)P0(s,xi)e0(s,xi)(xi-zeta)] dxi dzeta.      (8.1)

The Re in (8.1) denotes the holomorphic complexification of the
real-chart component, not taking a real part at complex xi.
For every actual h in H the primitive remainder coefficient is
-integral_Gamma- h K_j. Its entire analytic s function, every
prime multiplicity, and all isolated/singular real zeros are kept.
The nonzero unit e_rho enters the quotient; it does not enter the
ideal's remainder test. No unit is commuted through an arbitrary
source-kernel quotient. This is the accepted9777 contour construction
in the explicit round10 convention, preserved unchanged.

The complete shell pairing for EVERY shell mode e is still

  integral_Gamma+ g_epsilon r r_e
     =integral_Gamma- h q q_e+integral_Gamma+ E_epsilon r_e, (8.2)

where q_e=partial_nu- e and r_e=partial_nu+ e. It follows from
accepted9777 by substituting E_epsilon=w_h+r g_epsilon.
Taking e=U and e=bar(U) retains separately q²/r² and |q|²/|r|².
No shell truncation or sign on h,g is used. The actual translations
and axial rotations from ccec annihilate all coefficients in (8.1);
they are not asserted to span H or H0.

The outcome of the two finite producer attempts is now concrete.

* The exact differentiated Green and Rellich identities are (2.8)
  and (4.3)--(5.4). Their first singular source term is (5.9).
  The phase equation does not algebraically cancel it. Its leading
  signed balance is (5.7), not coercivity.
* The absolute-value energy estimate fails already on the actual
  common translation in Section6. This is a method failure with
  the original source, not a counterexample to source divisibility.
* Direct application of the full point and normal-jet Green kernels
  gives (7.3)--(7.9). The remaining real moments are M_j; the known
  phase moments are N_j, and the first normal phase trace is the
  physical pairing (7.8). No vanishing of the real M_j moments has
  been proved, nor any actual nonzero one constructed.

The unpaid regular-stratum arrow is therefore

  h in H0 ==> integral_Gamma- h(y)M_j(s,y)dS_y=0
                     for every j<m and the ENTIRE s interval. (8.3)

The full endpoint remains the same statement for (8.1) on every
actual factor chart. There is no claim that one fixed finite Sobolev
order treats all isolated/singular factors. H0 is not replaced by H.

Even a positive completion of (8.3) would concern tangent controls
at a hypothetical matching pair. No integrability into an equal-data
path, exclusion of an isolated original pair, or general N/X/CB/SC
theorem follows from the current calculation. That separate global
consumer remains unpaid.

## intuition
The regularized boundary norm detects every lower real divisor jet. The signed physical energy repeats its leading actual-source quadratic, while actual translations prove that taking absolute volume energy loses essential cancellation and that real boundary phase need not propagate into a collar. No automatic source divisibility or original-pair exclusion is asserted.
