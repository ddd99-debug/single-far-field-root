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