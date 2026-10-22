## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.
All constants below can be uniform over the indicated compact
similarities: kappa has a positive lower bound, and every fixed finite
geometric derivative and the boundary length have uniform bounds.

Put omega=exp(i*pi/3), fix a small b>0, and consider the cylinder
C_b=(R/length Z) x (0,b). Its normal coordinate is r=omega t. Write

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is the exact pullback of -Delta-K^2 to the complex-normal contour.
Require Dirichlet data at t=0,b and periodicity in s. Norms in this
section use the real measure ds dt. For u smooth with these boundary
conditions, integration by parts gives the EXACT identity

    B_K(u,u):=integral A(P_Ku) conjugate(u)
      =integral[omega^(-2)A |u_t|^2
                +A^(-1)|u_s|^2-K^2 A|u|^2].             (2)

No kappa' term is lost: both differential terms in (1) are in the
divergence form needed for (2). Taking the imaginary part yields

    -Im B_K(u,u)=(sqrt(3)/2) integral[
        (1+kappa t)|u_t|^2
        +(kappa t/|A|^2)|u_s|^2
        +K^2 kappa t |u|^2].                            (3)

In particular, EVERY term on the right is nonnegative. The positive
K^2 kappa t term is essential; this is an identity for the full
Helmholtz operator with the complex density A, not just its principal
normal part.

Here is an elementary Airy-scale inequality sufficient for our purpose.
If v(0)=0, a>0, and a^(-1/3)<b, split its L2 norm at h=a^(-1/3).
The fundamental theorem of calculus and Cauchy-Schwarz give

    integral_0^h |v|^2 <=(h^2/2) integral_0^h |v'|^2,
    integral_h^b |v|^2 <=h^(-1) integral_h^b t|v|^2.

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and
mixed second derivatives; the equation then controls u_tt because
omega^(-2)A is bounded away from zero. Lower-order terms are absorbed
with the interpolation bound for the H1 norm. This gives the
Dirichlet estimate, with constants independent of K after moving
K^2u to the right,

    ||u||_(H2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

This argument applies in periodic charts and at each flat cylinder end;
the same estimates follow by a partition in s. With (5), it proves

    ||P_K^(-1)f||_(H2)<=C K^(2/3)||f||_2.               (7)

These estimates use no field asymptotics, no incidence, and no curvature
analyticity. The strict positive curvature in (3)-(4) is indispensable.

## 2. An exponential tangential weight with a uniform inverse

The boundary distance ell to illumination is nonnegative, periodic and
1-Lipschitz. Smooth it by a fixed nonnegative periodic mollifier at
scale N^(-1), where N=K^(1/3), and call the result ell_N. Then

    |ell_N-ell|<=C/N, |ell_N'|<=1, |ell_N''|<=C N.         (8)

Put Phi=gamma N ell_N. The exact conjugation formula is

    exp(Phi)P_K exp(-Phi)=P_K+B_Phi,
    B_Phi=2 A^(-2)Phi' partial_s
        +A^(-1)partial_s(A^(-1)Phi')-A^(-2)(Phi')^2.     (9)

By (5)-(6),(8),

    ||B_Phi P_K^(-1)||_(L2->L2)
       <=C gamma+C(gamma+gamma^2)K^(-2/3).               (10)

Choose ONCE 0<gamma<=1 sufficiently small, and then K_0 large, so
that the right side is at most 1/2. A Neumann inverse gives

    (P_K+B_Phi)^(-1)
       =P_K^(-1)(I+B_Phi P_K^(-1))^(-1).                (11)

In particular, for P_Ku=f with zero traces at both cylinder ends,

    ||exp(Phi)u||_(H2)<=C K^(2/3)||exp(Phi)f||_2.        (12)

The H2 bound here follows directly from (7),(11); it does not assume
second derivatives of ell_N are uniformly bounded independent of K.
Their explicit O(N) size has already been included in (10).

The weight covers the full boundary and both glancing points. No
one-way propagation selection has occurred. The small gamma obtained
from (10) is a proved positive exponential-decay threshold, not the
optimal first creeping-wave attenuation constant.

## 3. Place the ACTUAL unit-plane solution on this cylinder

Let u=p+s_ext, p(x)=exp(iK alpha.x), be the actual total field. Set
q=partial_nu u and w=q/K. By fact_id 51d952a7eaff5c6e,

    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.

There is no mixed s,t second derivative in P_K. For beta=eta,
eta_s=chi_N'(eta_1-eta_0) and
eta_ss=chi_N''(eta_1-eta_0); the normal derivatives of eta are
(1-chi_N) times those of eta_0 plus chi_N times those of eta_1.
Thus the following four classes exhaust the exact residual,
including all coefficient derivatives and cutoff products.

* The first term has weighted L2 norm smaller than every inverse power
  of K by (16), since sup Phi=O(N).
* The eta_0 normal-cutoff terms have t-support O(1/K). Wherever
  1-chi_N is nonzero, ell<=2/N or the point is illuminated. The
  exponential weight is bounded there by (8). Formula (18) is bounded
  for t<=2/K, and derivatives of p_c of order a cost at most C_a K^a.
  The resulting L2 bound is C K^2 K^(-1/2)=C K^(3/2).
* Terms with s-derivatives of chi_N have ell in [1/N,2/N], where the
  weight is bounded and alpha.nu>=0, so |p_c|<=1. Their pointwise
  bound is C(NK+N^2), and their s-support has length O(1/N).
  Their L2 norm is at most C K^(7/6).
* Normal derivatives of eta_1 are supported at fixed positive t and
  in shadow. Uniform convexity gives alpha.nu>=c ell throughout
  shadow: in normal angle this is sin v>=2min(v,pi-v)/pi, and
  arclength and angle are uniformly comparable. Thus (18), even after
  multiplication by exp(Phi), is at most
  C exp[-(cK-gamma N)ell]. Since chi_N is supported at ell>=1/N,
  these terms are exponentially small in K^(2/3), times a polynomial.

These four bounds prove

    ||exp(Phi)f_K||_2<=C K^(3/2).                        (21)

Equations (12),(17),(19),(21) and the H2 normal-trace estimate give

    ||exp(Phi)q||_(L2(boundary B))
        <=C ||exp(Phi)U_c||_(H2)
        <=C K^(13/6).

Divide by K and use (8) to replace ell_N by ell. This proves (S).
The proof uses only the original coefficient-one wave, the actual
source (14), and exact PDE correction. All constants above are uniform
in alpha: tangency cutoffs use the normal angle, the reference
contours form a finite fixed list, and the compact similarities have uniform metric
and derivative bounds. There is no hidden source-location constant.

## 4. Actual Airy input, with its precise use

The high-frequency input is used with the following exact source
conventions and scopes. ER06 is Fatih Ecevit--Fernando Reitich,
Analysis of Multiple Scattering Iterations for High-frequency Scattering
Problems I: The Two-dimensional Case, MPI-MiS Preprint137/2006,
Theorem2.1, (2.12)-(2.13). It explicitly keeps incidence alpha.
ER09 is the published article with the same authors/title, Numerische
Mathematik114 (2009),271-354, DOI10.1007/s00211-009-0249-z,
Theorem2.1, Corollary2.1 and Remark2.1. Its displayed theorem suppresses
alpha, and its printed remainder exponent differs from the preprint.
We keep that distinction. Both concern the actual total-field normal
current on a fixed positive-curvature convex obstacle, not an
arbitrarily chosen density. ER09(2.5) defines that current with the
material-to-fluid normal and (2.6) explains how to avoid any reliance
on invertibility of the uncombined boundary integral equation at
interior resonances. Only fixed-body incidence and frequency vary here.

In the normalization

    q_B(K,alpha,x)=K exp(iK alpha.x)V_B(K,alpha,x),

their expansion near both tangencies has the form

    V_B=sum_(p=0)^P sum_(q=0)^Q
          K^(-1/3-2p/3-q)b_pq(alpha,x)Psi^(p)(N Z(alpha,x))
          +R_PQ.                                       (22)

For every prescribed M>0, finite P,Q can be chosen with
|R_PQ|<=C_M K^(-M), uniformly on fixed tangency charts and the fixed
incidence set. The coefficients and Z are smooth there, Z has simple
zeros, and Z is positive in illumination and negative in shadow.
The global absolute envelope needed below follows from the global
extension of this expansion. The source is the actual total-field
normal derivative for the unit plane wave, not a freely chosen density.
More explicitly, ER06 gives the normalized exponent
-1-min(2P/3,Q+1/3)+|a|/3 for partial_x^a R_PQ.
ER09 Theorem2.1 gives the weaker normalized exponent
-1-min(2P/3,Q)+|a|/3 (and the additional -2n/3 for n frequency
derivatives). Use this weaker exponent here. For any prescribed M,
choose fixed P,Q with 1+min(2P/3,Q)>=M. The direction parameter and
constants are supplied by ER06's explicit parameterized formulation;
we only weaken its error to the published rate. No estimate of the
growth of constants in P,Q is used. Only a=0 is needed for the
logarithmic matching. Smooth incidence-dependent coefficients, simple
zeros and the stated direction-uniform remainder yield uniform
constants on the compact incidence set.

The accompanying Fock function bounds used here are stated and explained
in Victor Dominguez--Ivan G. Graham--Valery P. Smyshlyaev,
A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering, Numerische Mathematik106 (2007),471-510,
DOI10.1007/s00211-007-0071-4 (DGS07), Section5, Theorem5.1,
Remark 5.2, Corollary 5.3 and its proof, especially (5.3)-(5.15):

    Psi(u)=a_0 u+O(u^(-2)) as u->+infinity, a_0 nonzero,
    Psi^(p)(u)=O_p((1+|u|)^(2p)exp(-b|u|)) as u->-infinity,
    a_0 b_00 Z=2i alpha.nu on illumination.             (23)

Here b>0 can be chosen independent of any FIXED finite list of p,
by decreasing the first-root exponent in DGS (5.5). Formula (5.5)
retains the highly oscillatory cubic phase; only its modulus is used
on shadow in this proof. Its sign convention has alpha_1 equal to
exp(-2pi i/3) times the rightmost negative Ai zero, giving positive
Im alpha_1 and therefore decay for negative u.

For the low-order estimate, DGS07 Corollary5.3 and its proof give
the global normalized remainder exponent
-min{2(P+1)/3,Q+1}, with a further +n/3 for n boundary derivatives.
Choose P=1,Q=0: the remainder is O(K^(-1)).
The p=1 term is K^(-1)b_10 Psi', also O(K^(-1)).
On illumination, the p=0 term differs from a_0 b_00 Z by
O(N^(-1)(1+N ell_g)^(-2)); this follows from the positive-side
expansion in (23), smoothness on a bounded argument interval, and
the simple zeros of Z. The identity a_0 b_00 Z=2i alpha.nu is
DGS07(5.15)'s leading coefficient identity, obtained by matching its
illuminated expansion (5.13). Consequently, with
V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[K^(-1)
           +N^(-1)(1+N ell_g)^(-2)],                    (24)

where ell_g is distance to the nearer tangency on either side.
We use (24) in illumination, not as a weighted shadow estimate.

The exact transformation under similarities is

    q_(LsRB)(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (25)

Thus only frequency and incidence on the same two reference bodies
vary. The asymptotic constants required in (22)-(24) have precisely
the explicit incidence scope in ER; no variable-shape asymptotic
theorem or DGS Remark 6.6 interpretation is used.

## 5. Quantitative logarithmic matching in the full-current norm

Apply (S) directly to the rescaled actual bodies
Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
Y_+(theta)=s_KR_(phi_K)X_+(theta+phi_K), at frequency K and incidence d.
Write w_j(theta)=q_(A_j)(LY_j(theta))/k. Define ell on each shadow
as its arclength distance to the nearer tangency. In what follows it
is this RESCALED arclength, not physical arclength.

For a suitable lambda>0, uniformly on the fixed shadow tangency
charts, (22)-(23) imply that any one sufficiently high finite
truncation A_(K,M) in (22) satisfies

    |A_(K,M)(x)|<=C_M N^(-1)exp(-lambda N ell(x)),
    |V_K(x)-A_(K,M)(x)|<=C_M K^(-M).                    (26)

The harmless finite polynomial powers in (23) have been absorbed by
decreasing lambda. The finite list of coefficients is bounded. We
choose lambda once from the simple zeros of Z and the positive Fock
decay rate, then use finite truncations; no uniformity in truncation
order is asserted.

Fix

    0<T<=min(1,gamma/4,lambda/4).

Choose fixed D>0 and M>0 so that

    2(gamma-T)D>=8, M>TD+3, and set ell_0=D log K/N.     (27)

For large K this lies inside the fixed tangency charts. On shadow
define the explicitly truncated current

    w_app=exp(iK d.Y) A_(K,M) for ell<=ell_0,
    w_app=0 for ell>ell_0.                              (28)

No PDE boundary condition is asserted for this approximation; its
purpose is a weighted current comparison. The current w itself
remains the complete actual current everywhere.

The geometry supplied by fact_id 459d8bd60c5aab79 gives
max_glancing |d.Y|=O(E_K^2). On shadow, |d.Y-d.Y_glancing|<=ell
along the nearer path. For sigma<=TN and a=a_(sigma,z), |z|<=Z,
the transverse part of sigma a.Y is bounded by C_Z, the difference
between the d coefficient and one contributes at most C_Z/sigma,
and sigma E_K^2=o(1). Thus

    exp(2sigma a.Y)<=C_Z exp(2sigma ell).                (29)

Using (S) and (27), the actual complete tail satisfies

    integral_(shadow,ell>ell_0) exp(2sigma a.Y)|w|^2 ds
       <=C_Z K^(7/3-2(gamma-T)D)
       <=C_Z K^(-17/3).                                (30)

On ell<=ell_0, (26),(29) bound the squared remainder integral by
C_Z K^(-2M+2TD). Since |a.nu|<=1, (27)-(30) give the promised
explicit weighted error

    integral_shadow exp(2sigma a.Y)|a.nu|
                    |w-w_app|^2 ds <=C_Z K^(-5),        (31)

uniformly for 2Z+1<=sigma<=TN, |z|<=Z. This is an actual full-current squared-error estimate. It is
not itself a linear pressure error of order K^(-5). For the positive
measure dmu=exp(2sigma a.Y)|a.nu|ds and r=w-w_app,
Cauchy--Schwarz gives, for either square encoding,

    integral ||w|^2-|w_app|^2| dmu,
    integral |w^2-w_app^2| dmu
       <= ||r||_(L2(dmu)) [2||w_app||_(L2(dmu))+||r||_(L2(dmu))].

Below we use an even simpler absolute bound on the complete shadow
current, which retains these factors and does not require linear
transfer of the K^(-5) exponent.

Moreover |a.nu|<=C_Z(ell+sigma^(-1)) near either tangency. Equations
(26),(29) and T<=lambda/4 therefore give

    integral_shadow exp(2sigma a.Y)|a.nu| |w|^2 ds
        <=C_Z[N^(-4)+N^(-3)/sigma]+C_Z K^(-5).           (32)

Indeed the two integrals of ell exp(-cNell) and exp(-cNell)/sigma
are O(N^(-2)) and O((N sigma)^(-1)), respectively, before the
N^(-2) current factor. The residual is controlled using
|w|^2<=2|w_app|^2+2|w-w_app|^2.

For the real rank-one matrix Q(w)Q(w)^T, trace is |w|^2 and
chi:=M_11-M_22+2iM_12 is w^2. Absolute values of BOTH are bounded by
|w|^2. Thus (30)-(32) bound the signed shadow contributions without
discarding their signs or any phase. Two-path competition elsewhere
on shadow is included in w in (30). We do not conclude that its chi
averages to zero; we prove its complete weighted contribution is small
in this restricted range. This distinction is necessary because the
two-path product in chi can be nonoscillatory.

## 6. Illuminated pressure error, with both encodings retained

Set Pi_j=P_(A_j)/(k^2L), with tau=sigma/L. On each rescaled wall
write w=exp(iK d.Y)V and V_0=2i min(d.nu,0). In either illuminated
endpoint chart use v>=0 for inward angular distance from tangency.
The accepted geometry, positive curvature, and bounded transverse
weight give

    exp(2sigma a.Y)<=C_Z exp(-c sigma v),
    |a.nu|<=C_Z(v+sigma^(-1)), |V_0|<=C v.               (33)

The compact illuminated remainder is exponentially suppressed in sigma.
Arclength and angular distance are uniformly comparable. By (24),

    ||V|^2-|V_0|^2|, |V^2-V_0^2|
      <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
             +K^(-2)+N^(-2)(1+Nv)^(-4)].                (34)

Multiplication by (33) and integration give, for 1<=sigma<=N,

    E_ill<=C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                         +N^(-4)+K^(-2)sigma^(-2)].     (35)

For clarity, the potentially largest term comes from

    N^(-1)integral_0^infinity
       exp(-c sigma v)(v+sigma^(-1))v(1+Nv)^(-2)dv.

Putting u=Nv, its v^2 piece is O((K sigma)^(-1)); its
v/sigma piece is O(log(2+N/sigma)/(K sigma)), by splitting u at
1 and N/sigma. The square term has integrable u(1+u)^(-4) and
(1+u)^(-4), yielding O(N^(-4)+(K sigma)^(-1)). The remaining
constant cross term and square term are O(K^(-1)sigma^(-3)) and
O(K^(-2)sigma^(-2)); these are covered by (35).

Define the geometric illuminated scalar

    J_j=integral_(-pi/2)^(pi/2)
       exp(2sigma a.Y_j)(a.n)cos(theta)^2 rho_(K,j)dtheta.

Combining (32),(35), with t=sigma/N, controls both the actual
trace error relative to 4J_j and the actual chi error relative to
the geometrical complex-square integral:

    sigma^4 E_source
       <=C_Z[t^3 log(2+1/t)+t^4]+o_K(1).                (36)

The o_K(1) is uniform for S<=sigma<=TN and any fixed S>=2Z+1.
The shadow term sigma^3/K=t^3 is absorbed by the logarithm in (36).
The K^(-5) term in (32) and K^(-2)sigma^2 in (35) tend uniformly
to zero after the stated scaling. No differentiation of an actual
remainder was needed.

## 7. Complete signed geometric margin and the remaining chi

The following signed endpoint calculation is proved here. No W10 result is a predecessor.
The accepted glancing jets imply, at theta_top=pi/2 and theta_bottom=-pi/2,

    d.Y_j(theta_top/bottom)=O(E_K^2),
    e.Y_j(theta_top)=r_j+O(E_K),
    e.Y_j(theta_bottom)=-r_j+O(E_K),
    rho_(K,j)(theta_top/bottom)=r_j+O(E_K),              (37)

with uniform finite derivative bounds. For sigma<=TN,
sigma E_K^2=o(1). At the top set theta=pi/2-u/sigma. Then

    sigma d.Y=-r_j u+o(1), e.Y=r_j+o(1),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho_(K,j)=r_j+o(1).

The upper contribution to sigma^4 J_j tends to

    exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].

At the lower endpoint z is replaced by -z. Thus define

    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).         (38)

Here is also a two-parameter bound for the endpoint limit.
Let v be inward angle and v=u/sigma. Taylor's theorem with the
uniform geometric jets in (37) gives, for 0<=u<=v_0 sigma,

    sigma d.Y = -r_j u
      +O(sigma E_K^2+E_K u+u^2/sigma),
    e.Y = +/- r_j+O(E_K+u/sigma),
    sigma(a.n)=+/- z-u+O_Z(u^2/sigma+u/sigma^2),
    sigma^2 cos(theta)^2=u^2+O(u^4/sigma^2),
    rho_(K,j)=r_j+O(E_K+u/sigma).

The constants depend only on the fixed chart and Z.
The coefficient sqrt(1-z^2/sigma^2) of d differs from one by
O_Z(sigma^(-2)). Use the negative linear bound (33) for both
interpolated endpoint exponents, reducing v_0 if necessary.
Integration against (1+u)^m exp(-cu), plus the exponentially small
complement of the fixed endpoint charts, bounds the geometric error
by C_Z[sigma^(-1)+E_K+sigma E_K^2]
+C_Z sigma^4 exp(-c sigma). Since sigma<=TN,
E_K+sigma E_K^2 tends to zero uniformly. Thus a decreasing bound
omega_Z(S) tending to zero can be chosen so that

    sup_(S<=sigma<=TN,|z|<=Z)|sigma^4 J_j-F_(r_j)(z)|
         <=omega_Z(S)+o_K(1).                           (39)

The leading chi integral is

    -4 integral_illumination exp(2sigma a.Y)(a.n)
            cos(theta)^2 rho_(K,j) exp(2iK d.Y)dtheta.   (40)

After the same endpoint substitution, its scaled amplitude and its
u derivative have integrable bounds C_Z(1+u)^m exp(-cu). The phase
derivative has modulus at least cK/sigma in fixed endpoint charts,
because d.Y'=rho sin(theta); its second u derivative is O(K/sigma^2).
Integration by parts with a fixed angular cutoff bounds the scaled
endpoint integrals by C_Z sigma/K. The u=0 boundary term vanishes
because cos(theta)^2 does, and the other cutoff boundary term vanishes.
The middle illuminated arc has the absolute exponentially small bound.
Therefore the scaled (40) is at most omega_Z(S)+o_K(1) in (39)'s range.
This averaging is applied ONLY to the explicit illuminated GO current.

For a real symmetric 2 by 2 matrix, its eigenvalues are
(trace +/- |chi|)/2. Equations (36),(39),(40) consequently give

    ||sigma^4 Pi_j-2F_(r_j)(z)I_2||
      <=C_Z[t^3 log(2+1/t)+t^4]+omega_Z(S)+o_K(1).       (41)

This is a quantitative comparison, not a claim that the exact Airy
limit equals the GO limit at fixed positive t.

Differentiate (38), put w=rz, and use |sinh(2w)|<=cosh(2w):

    partial_r F_r(z)
      =r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
      >=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
      >=(11/16)r^(-4).

The last quadratic has minimum 11/16. Hence, for every real z,

    F_(1+epsilon)(z)-F_1(z)>=c_epsilon.                 (42)

## 8. Fixed positive t interval, quantitative overlap, and scope

Fix the constants gamma,lambda,T,D,M above and the resulting C_Z in
(41). The function

    b(t)=t^3 log(2+1/t)+t^4

is increasing for t>0 and tends to zero as t decreases to zero.
Choose a FIXED t_* with

    0<t_*<=T, 2C_Z b(t_*)<=c_epsilon/3.                 (43)

Choose S_*>=2Z+1 so that 2omega_Z(S_*)<=c_epsilon/3,
then K_* so the sum of the two uniform o_K(1) errors is at most
c_epsilon/3. Subtract (41) for the two walls and apply (42).
The limiting signed margin is at least 2c_epsilon I_2, and the
combined error is at most c_epsilon. This proves (T).

This includes a genuine nonzero fixed interval of Airy-scale parameters:
for every fixed 0<t<=t_*, sigma=tK^(1/3) eventually satisfies the
theorem. The threshold in (43) may be small and depends on Z and the
geometric gap. It is not a claimed optimal action threshold.

For every fixed 0<eta<1/3, the earlier power-loss upper endpoint obeys

    K^(1/3-eta)<=t_*K^(1/3) whenever K>=t_*^(-1/eta).

Thus the new band contains the old S<=sigma<=K^(1/3-eta) range after
the explicit threshold above and an increase of the fixed lower cutoff.
Their overlap is nonempty once K^(1/3-eta) exceeds that lower cutoff.
This is one and the same exact-balanced sequence; no roots, shapes or
physical k,d have been reselected as a function of eta or t.

The first remaining forward-cone range is t>t_*: even below T, (41)
need not keep an error smaller than the outer-minus-inner margin.
A signed Fock-profile comparison or a sharper actual argument is then
needed. Above the proved decay thresholds a remote shadow action can
compete with glancing, and both creeping paths and the nonoscillatory
cross term in chi must be retained. This proof makes no sign claim
there. The accepted all-direction tail from 51d952a7eaff5c6e still
begins at sigma>=A K, and general directions outside the stated forward
cone remain outside (T). Neither S_W nor the original single-wave
uniqueness problem is settled.

