# Proof and complete limitation of the N07 comparison

AUTHOR_UNVERIFIED, execution backend PHAROS. This is the proof of the
single statement in STATEMENT.md. Every new internal assertion belongs
to this one unverified object. No author manuscript is used as a fact.

## 1. Accepted entrance, complete sources, and current measure

The accepted fact ddd197d425ff2446, A and proof §§2--4, gives

    ||w||_L²(a dx)<=C||w||_H¹(Omega),
    ||a b||_H^-1(R³)<=C||b||_L²(a dx),                    (1.1)

where the second density is zero extended and the functional has its
literal all-H¹ meaning. Its proof works for every b in L²(a dx):
apply weighted Cauchy--Schwarz to the first inequality. In particular
it applies to b=psi and b=vartheta^s. The truncated free potential
H^-1-to-H¹ bound in that fact's proof §3, followed by the complete
Dirichlet correction of ccec61f8b1a236b2, gives

    ||R_tau(a b)||_H¹(Omega)<=C||b||_a,
                         tau=in,out.                    (1.2)

Incoming follows by conjugation, not by identifying the two inverses.
For bounded b the same ball estimate and potential-difference proof
give the literal Green integral and continuity near the entire outer
wall. All b used in the original three sources are bounded. No global
H¹ norm over the unbounded exterior is claimed.

The smooth interior surface Gamma_+ is positively separated from the
inner wall. A density beta in L²(Gamma_+) defines a compact H^-1 source
by the surface trace inequality. The same construction gives

    ||R_tau(beta delta_Gamma+)||_H¹(Omega)<=C||beta||_L². (1.3)

This is also explicitly the surface-source construction in accepted
ccec61f8b1a236b2 proof §0.5. It includes the entire outer surface and
does not invert a resonant single-layer operator.

For smooth periodic H, use chi_epsilon(rho) H(theta) as a test in div J=0,
where chi is zero for rho<=epsilon and one for rho>=2epsilon. It is
supported away from both physical walls and the nodal set. Since
J.grad theta=mu and |J|<=rho|grad U|,

    0=integral chi_epsilon H'(theta)mu
            +integral chi_epsilon'(rho)H(theta) J.grad rho.

The second integrand is bounded by C_H |grad U|² on
0<rho<2epsilon and tends to zero in L¹. The first converges by
mu<=|grad U|². The resulting finite positive phase measure annihilates
every derivative of a periodic smooth function. Testing exponentials
identifies every nonconstant Fourier coefficient as zero; uniform
approximation by trigonometric polynomials identifies the measure as
kappa dt. Here 2pi kappa=integral mu. Strict positivity follows, for
example, from the actual nonconstant inner conormal phase supplied by
ccec61f8b1a236b2: on a smaller smooth collar phase coordinate box,
U=nA with A!=0 and a nonzero tangential phase derivative, so mu>0 on
an open interior subset. This uses the SAME original q. There is no
global argument, regular phase fibration, or discarded critical set.

For any original source f_j, its shell Green law is

    Q(g_j,w)-F_j(w)
      =<Lambda_out t_j,Tr_+w>-<eta_j,Tr_-w>,             (1.4)

with eta_j the complete inner material-normal conormal defined using
that particular all-H¹ functional. Take w=z in the ENTIRE E and
integrate instead on the smooth z. This gives

    F_j(z)=integral_Gamma+ t_j bar r_z.                 (1.5)

Putting z=U and bar U and using the zero ±2 moments of mu proves
STATEMENT (1.2). In particular F_+(U)=M and F_-(bar U)=M: the phase
sources are definitely NOT compatible with a zero two-wall Dirichlet
inverse. The other equations (1.5) remain in force for every mode.

## 2. Whole phase-cut distributions and their norm

First fix delta>0 and c. All angular derivatives of h=h_delta,c are
bounded. The homogeneous map z->z h(arg z), and its conjugate-factor
variant z->bar z h(arg z), extended by zero at z=0, are Lipschitz.
Their derivatives in polar coordinates are bounded by a constant
depending on h. Hence V_s=U_s h(theta) belongs to H_0¹(Omega), has
zero complete physical-wall trace, and satisfies |grad V_s|<=C_h|grad U|.
Off Z the amplitude and phase equations are

    Lrho=a,  div(rho² grad theta)=0,
    L(U_s h(theta))=a vartheta^s(h''+2is h').             (2.1)

The cancellation of grad rho.grad theta terms follows from the second
equation. Substitution of h'=1-pi eta_delta and h''=-pi eta_delta'
gives the stated volume density 2is f_s-D_sdelta.

The distributional accounting at Z and the walls is as follows.
At a regular interior nodal sheet choose signed distance n and write
U=nA(y,n), A!=0. Across n=0 the phase changes by pi. Since h is
pi-periodic, the first normal derivative of U_s h is the same from
both sides, namely A_s h(arg A), where A_+=A and A_-=bar A.
There is no sheet delta. At the inner wall the shell normal is -nu_-,
so minus the shell-outward derivative of the zero extension is
q_s h(arg q). At the outer wall the inward phase is arg(-r);
pi-periodicity identifies h(arg(-r)) with h(arg r), giving the source
-r_s h(arg r). At conormal zeros these densities are zero, not quotients.

Here is a measure domination argument that pays ALL remaining strata
without presuming that bounded gradient alone excludes a singular
distribution. Take either real component of V_s and write its homogeneous
map as F(z)=|z| f(arg z), with smooth real f. Choose C larger than both
||f||_infinity and ||f+f''||_infinity. The functions

    H_±(z)=C|z|±F(z)

are nonnegative, Lipschitz, convex, and homogeneous of degree one.
Indeed their Hessian off zero is (C±(f+f''))/|z| in the angular unit
direction and zero in the radial direction. Along a line through zero
the two one-sided slopes are ordered because H_±(v)+H_±(-v)>=0;
this also verifies convexity on those segments.

Mollify H_± in its two real arguments by a nonnegative radius-epsilon
kernel. Its Hessian is positive semidefinite. Writing u=(Re U,Im U),
Lu=0 gives

    L[H_±,epsilon(u)]
      =sum_l D²H_±,epsilon(u)[partial_l u,partial_l u]
          +k²[H_±,epsilon(u)-DH_±,epsilon(u).u]
      >=-C' epsilon.

The last bound follows directly from Euler's degree-one identity:
the bracket is an average of -DH_±(u-y).y and is bounded by the
Lipschitz constant times epsilon. Uniform convergence of the mollified
functions proves L H_±(U)>=0 distributionally in Omega. A positive
distribution is an order-zero measure: on each compact set domination
by a fixed nonnegative test bounds its action by the sup norm, and
completion on continuous tests gives that measure. Since the sum is
2C Lrho, the accepted finite amplitude measure bounds both measures
in the whole open shell. Thus the interior signed measure LF satisfies

    -C Lrho <= LF <= C Lrho.                            (2.4)

The boundary source is also fully determined, including at critical
points. In an inward normal collar U=n A(y,n) for n>=0, with A smooth
even where its boundary value is zero. Homogeneity gives exactly
F(U)=n F(A). Its inward normal derivative is
F(A)+n partial_n F(A), converging uniformly in essential bound to
F(A(y,0)); the second term is bounded by n times the fixed Lipschitz
constant and ||partial_n A||. Hence zero extension adds F(q) at the
inner wall and F(-r) at the outer wall. For H_± these densities are
nonnegative. The global version of (2.4) is consequently

    -C nu <= L(F(U)^0) <= C nu,
    nu=L(rho^0),                                       (2.5)

where nu is precisely the accepted complete amplitude measure in
a47c11bc04d476f2 and ddd197d425ff2446. This proves that no component
of the new distribution can charge an exceptional set of zero nu mass,
including every wall-critical set. On a regular interior sheet the
normal jump is F(A)+F(-A), which is zero for the present pi-periodic
cut; for a general angular test it gives exactly (3.4) below. The volume
calculation and the wall terms already evaluated therefore exhaust
the distribution. This proves the complete formula (2.1) of STATEMENT.
It also extends its measure pairings to all H¹ functions by the accepted
nu trace estimate. The constant C depends on the fixed angular h;
no uniform distributional bound for D_sdelta as delta decreases is
being asserted.

On G_- the inner surface is its boundary, and V_s has zero trace
there. Its source is 2is f_s-D_sdelta-B_sdelta. A compactly supported
field satisfies both incoming and outgoing conditions. Applying the
unique corresponding inverse proves

    R_tau D_sdelta=V_sdelta+2is R_tau f_s-R_tau B_sdelta. (2.2)

The outer source is uniformly bounded in H^-1 because
||h_delta,c||_infinity<=pi/2. Thus (1.3) bounds its response in H¹,
uniformly in delta and c.

The exact energy requires no positivity of Q on H_0¹. Test LU_s=0
against U_s h² and take real parts. Expanding this weak equation
cancels the h² and the 2h grad h terms in Q(U_s h,U_s h), leaving

    Q(V_s,V_s)=integral rho²|grad h(theta)|²
             =integral mu |h'(theta)|².                (2.3)

The compositions used in this test are Lipschitz maps of U for fixed
delta and have zero wall trace, so they are admissible H_0¹ tests.
There are two cut peaks in the full 2pi phase circle. Consequently

    integral_0^(2pi)|1-pi eta_delta(t-c)|²dt
                       =2pi² I_eta/delta-2pi.

The L² norm of V_s is uniformly bounded. It follows that
sqrt(delta)||V_s||_H¹ tends to sqrt(2kappa pi² I_eta).
The difference R_tau D_sdelta-V_s is uniformly H¹ bounded by (2.2),
proving the same exact leading norm for the actual cut response.
Thus bounded h is not a bound for its source response.

## 3. Complete conditional phase quantities and the angular equation

Only this section folds theta modulo pi, exactly because the actual
cut is pi-periodic. The factors vartheta^s in its densities are still
the actual oriented phase; they are NOT replaced by a function on
the folded circle.

The full phase measure a dx is absolutely continuous relative to mu dx
after pushforward: a set of phase measure zero for mu has preimage of
zero a mass, since rho>0 wherever a contributes. Therefore it has a
density lambda(t) on the 2pi circle. The densities in STATEMENT §3
exist for the same reason, using a v in L¹ by (1.1) and (1.2).

Here the displayed level integrals can be obtained without importing a
global coarea theorem about singular circle maps. Cover {rho>0,
|grad theta|>0} by countably many local phase charts and choose a
nonnegative subordinate partition. On each chart use theta as one
coordinate and ordinary change of variables. The volume Jacobian
relative to surface area is 1/|grad theta|. Exhaust these charts and
sum the nonnegative formulas, then use absolute integrability for
the complex weighted versions. The remaining regular phase-critical
set has a=mu=0; Z likewise has no volume source. This yields exactly

    lambda=int_Sigma rho|grad theta|,
    kappa=int_Sigma rho²|grad theta|,
    m_g=int_Sigma rho|grad theta|g,
    n_g=int_Sigma rho²|grad theta|g                       (3.1)

for almost every full phase, with all fiber components included.
The second equality is the already proved current pushforward.
It gives lambda>=kappa/||rho||_infinity. Testing the defining conditional
expectation against bounded phase functions gives phi=m_g/lambda.
Consequently the exact full-circle covariance density is

    Ccal=n_g-kappa m_g/lambda
        =int_Sigma rho²|grad theta|psi.                  (3.2)

It is bounded by kappa||psi||_infinity and satisfies
integral exp(±it) Ccal(t)dt=F0(bar U), F0(U)=0, respectively.
Folding (3.2), and retaining vartheta^-s on both halves, gives the
minus sign between its two values in STATEMENT (3.6). This supplies
the actual covariance; it is not a freely chosen error term.

Fix v=v^tau, t_v=Tr_+v. For every real smooth pi-periodic h, the
same whole-source calculation in §2 for U_s h gives, inside Omega,
L(U_s h)=f_s(h''+2is h'), with no sheet source. Since U_s h has
zero wall trace, the v equation and integration by parts on U_s h give

    integral_Omega mu psi vartheta^-s h(theta)
       =-integral_Omega a vartheta^-s v (h''-2is h')(theta)
             +integral_Gamma+ t_v bar r_s h(arg r).     (3.3)

This remains valid at H¹ scope. Both volume densities are continuous
all-H¹ functionals by (1.1); the conormal of U_s h is the explicit
bounded wall density from §2; approximation of v in H¹ and the
measure trace bound pass the equality to the admitted response.
The inner boundary term is exactly Tr_-v=0. Its conormal is retained
elsewhere and is never declared zero.

Equation (3.3) is the distribution equation
C''+2is C'=B-K on T_pi. Both its mass and its exp(2ist) moment vanish
SEPARATELY for B and K: use (1.5) with U_s and U_-s for B and use
F0(U_s)=F0(U_-s)=0 for K. This verifies the resonant compatibilities
before any inversion.

There is no omitted nodal term hidden by the folding. If one instead
uses a general 2pi-periodic h, the regular sheet contributes

    N_s^v(h)=integral_R (Tr_R v) bar A_s
                               [h(arg A)-h(arg A+pi)]dH². (3.4)

This is finite by the full sigma trace estimate in ddd197d425ff2446;
its definition is independent of the orientation of the sheet.
The outer term then has h(arg(-r)), and the full-circle equation is
C_full''+2is C_full'=B_full-K_full-N_s^v.
For a pi-periodic test (3.4) is exactly zero on each sheet, and the
outer phase shift is exactly removed. Thus (3.3) performs a proved
cancellation, not a deletion of the actual nodal trace. Exceptional
and wall-critical sets are handled by the fixed-h calculation in §2.

This angular equation is the gauge/folded version of the earlier N03
response equation. Its derivation is repeated here solely to justify
the NEW singular cut evaluation; its mere existence or Lipschitz
consequence is not claimed as a new mechanism.

## 4. Evaluate the finite limit, including atoms and both free coefficients

Write F=B-K dt and C=C_s^v for the actual quantities just established.
Since F has zero mass, it has a periodic BV primitive P of mean zero.
One explicit construction takes the cumulative measure from a base
point, subtracts its mean, and uses the average of its left and right
limits for the precise value. Equivalently,

    P^*(c)=(1/pi)integral_Tpi h_c(t) dF(t),              (4.1)

with the midpoint convention at the jumps of h_c. To check the sign,
write h_0'=1-pi delta_0 distributionally; the convolution
P=-(1/pi)h_0*F has derivative F because F(T_pi)=0.
The odd midpoint representative of h_0 gives (4.1).
This also proves ||P||_infinity<=||F||_TV, with an inessential possible
improvement of the constant unused here.

The angular equation says J_s:=C'+2is C has derivative F. Therefore
J_s=P+constant as distributions. Integrating around the circle fixes
the constant exactly:

    C'+2is C=P+(2is/pi)X_s^v.                           (4.2)

Initially C is L¹. The right side is bounded, so C' is L¹ and C has
an absolutely continuous representative. That representative is
bounded on the compact circle; (4.2) now implies C' is bounded.
Thus C is Lipschitz and J_s is BV. This argument does not require a
regular phase fiber at the chosen cut or atom-free boundary phase data.

Define Fourier coefficients with period pi as in STATEMENT. The exact
equation is -4n(n+s) C_hat_n=Fhat_n. At n=0,-s its right side vanishes.
The first coefficient is X_s^v/pi. Since

    C_-s^v(t)=exp(2ist) C_s^v(t),                       (4.3)

the second is X_-s^v/pi. Inverting all the OTHER coefficients gives
STATEMENT (4.1). The series converges absolutely and uniformly:
|Fhat_n|<=||F||_TV/pi and the denominators grow quadratically.
This proves that the homogeneous coefficients are precisely the two
actual mixed works. No coefficient is set to zero by convention.

Now take tau=in or out and v=v^opp. Bilinear reciprocity, justified
independently in §5, gives at every positive delta

    F0(R_tau D_sdelta)
       =pi integral_Tpi C_s^v(t)
                  [eta_delta'(t-c)-2is eta_delta(t-c)]dt
       =-pi integral_Tpi eta_delta(t-c) J_s(t)dt.        (4.4)

An even approximate identity at a BV jump converges to the average
of the one-sided values. To see this directly, split the integral
at c and use the existence of each one-sided limit and the half-mass
of the even kernel. Therefore (4.2) evaluates its limit as

    -2is X_s^v-pi P_s^{v,*}(c).                         (4.5)

For the surface source the same reciprocity gives
F0(R_tau B_sdelta)=integral_Gamma+ t_v bar r_s h_delta,c(arg r).
The density t_v bar r_s is integrable on the ENTIRE wall. The uniformly
bounded h_delta,c converges pointwise everywhere, including to zero
at its jumps. Dominated convergence therefore gives B_s^v(h_c),
including any atoms in this pushforward measure. The same argument
with integrable mu psi gives F0(V_sdelta)->K_s(h_c).

Formula (4.1) is now exactly the boundary-minus-covariance evaluation
in STATEMENT (3.2). Substitution in the canonically paired identity
(2.2) yields

    [-2is X_s^v-pi P_s^{v,*}(c)]
        +[B_s^v(h_c)-K_s(h_c)]=-2is X_s^v.             (4.6)

This proves the complete cancellation for every cut center, with
the entire boundary and covariance evaluated. It supplies no new
equation for X_s^v. In particular setting the cut load to zero would
discard the very constant coefficient being tested.

There is a concrete uniform estimate independent of the cut width.
Put A=integral a and R2=(integral a rho²)^(1/2). By (1.1)--(1.3),

    |F0(R_tau f_s)|<=C delta_a sqrt(A),
    |F0(R_tau B_sdelta)|<=C delta_a (pi/2)||r||_L²,
    |F0(V_sdelta)|<=delta_a (pi/2)R2.

Pairing (2.2), with conjugation of its scalar 2is, gives

    |F0(R_tau D_sdelta)|
       <=delta_a[2C sqrt(A)+(pi/2)(C||r||_L²+R2)].      (4.7)

The constants come from the fixed actual geometry and measure trace,
not a bound on delta-dependent cut responses. Also

    ||F_s^v||_TV<=||r||_L²||t_v||_L²+integral mu|psi|
                 <=delta_a(C||r||_L²+R2),              (4.8)

so (4.5) gives an independently consistent finite primitive bound.
Neither bound tends to zero as delta->0. The strict norm divergence
of §2 and these finite pairings are compatible.

## 5. Independent incoming/outgoing Green comparison, before Schwarz

This comparison does not use the phase-cut ODE or its BV conclusion.
For two compact admitted volume sources b,c in the shell, let
w=R_tau b and z=R_tau c. The bilinear (NOT Hermitian) Green difference
on a large truncation of G_- has zero inner term because both complete
inner traces vanish. Its sphere term tends to zero: two outgoing
fields, or two incoming fields, have their equal leading radial
derivatives cancel in w partial_R z-z partial_R w. Consequently

    integral b R_tau c=integral c R_tau b.              (5.1)

For the H^-1 sources in use this can also be checked by bounded source
cutoffs away from the wall, applying the identity there, and taking
the (1.1)--(1.2) limits. The literal source integrals converge by the
a-measure trace estimate. With a surface source on Gamma_+, the same
identity follows from (1.3) and the weak Green law, retaining its full
surface integral. Thus this argument covers (4.4) and its wall term.

Conjugation gives bar g_s=R_in f_-s. Apply (5.1), first incoming and
then outgoing, to obtain

    H_0s=integral f0 R_in f_-s=integral f_-s v^in,
    bar H_s0=integral f_-s R_out f0=integral f0 R_out f_-s. (5.2)

In particular the work in a cut test with R_out is paired with v^in,
and conversely. The anti-linearity of F0 in its test slot gives
F0(2is R_tau f_s)=-2is F0(R_tau f_s). Both conventions are essential.

The accepted literal Green formula gives the two iterated kernel
expressions of STATEMENT (1.3). More precisely, each inner integral
is absolutely convergent for every x in Omega, by the source-ball
estimate of ddd197d425ff2446 proof §3. After that integral is taken,
the outer product is absolutely integrable by (1.1). Reciprocity is
proved by (5.1), not by presuming an unproved global absolute bound
for the double kernel integral as both points approach Gamma_-.
This is the precise meaning of the displayed iterated integrals.

Subtract the kernels BEFORE applying any estimate. Since
G_in-G_out=-2i Im G_out, this gives

    H_0s-bar H_s0=-2i Rcal_s.                            (5.3)

The inner integral defining Rcal_s is one half the difference of the
two admitted responses divided by i, so its outer product has the
same literal all-H¹ meaning. The imaginary kernel's pole singularity
cancels; no new pointwise boundary-kernel estimate is needed here.

For all j,l, the Hermitian shell laws (1.4) instead give

    H_jl-bar H_lj
       =overline(<Lambda_out t_l,t_j>)
                            -<Lambda_out t_j,t_l>.     (5.4)

Carry this exact flux through the whole original exterior G_+ to a
large sphere. Its inner normal is -nu_+, and the outgoing FF4 sphere
flux is 2ik/(16pi²) integral A_j bar A_l. Hence

    H_jl-bar H_lj=-2ic_k integral A_j bar A_l.           (5.5)

Comparing (5.3) and (5.5) proves STATEMENT (4.2). It exhibits the exact
actual-source correlation that was lost by identifying incoming and
outgoing fields. Only after this calculation can Schwarz give

    |H_0s|<=delta_a||Q_a g_s||_a,
    |H_s0|<=delta_a||Q_a R_in f_s||_a,
    |Rcal_s|<=delta_a||Q_a(g_s-R_in f_s)||_a/2.         (5.6)

These are finite source-dependent bounds, not a sign or rank bound.
The final norm can vanish without the individual projected responses
vanishing, so the N05 nonmembership argument does not resolve (5.3).

## 6. Actual q/r source representation and original plane returns

No phase source or response is an extra measurement. To expose the
original common-source constraint explicitly, for tau=in,out set

    zeta_s^tau=Q_a R_tau f_s in H_a,
    W_s^tau=Phi_out*(a conjugate(zeta_s^tau)),
    Phi_out(x)=exp(ik|x|)/(4pi|x|).

The potential is a compact-source H¹ potential, by (1.1) and the
truncated-kernel argument. Self-adjointness of Q_a, followed by the
ACCEPTED whole original identities U=p-S_-q and S_+r=p in D_+, gives

    F0(R_tau f_s)=(p,zeta_s^tau)_a
       =(S_-q,zeta_s^tau)_a=(S_+r,zeta_s^tau)_a
       =integral_Gamma- q W_s^tau dS
        =integral_Gamma+ r W_s^tau dS.                 (6.1)

The first equality uses psi=Q_a p; the next uses U in the entire E.
There is no conjugate on q or r in these last BILINEAR layer pairings;
the conjugation is inside the density a conjugate(zeta). For tau=out
the left side is H_0s; for tau=in it is bar H_s0.

Here the surface-integrated free-kernel expressions are genuinely
absolutely integrable. In a smooth compact surface chart the integral
of 1/|x-y| over y is uniformly bounded for x in the closed shell:
the local polar area estimate is bounded by C integral_0^1 dr, and
the separated part is bounded. Thus integrating |q| or |r| first
bounds it by a fixed constant times integral a|zeta|, which is finite.
Bounded coefficient approximation in L²(a dx) and (1.1) identifies
this integral with the H¹ potential trace pairing in (6.1). This also
justifies the whole-source representation when zeta is not bounded.
It is a direct q/r expression of all four cross entries, not an
arbitrary-source model of the original constraint.

For every j=0,+,- extend g_j by zero into D_-. Its complete distributional
equation is Lg_j^0=-f_j+eta_j delta_Gamma-. Outgoing representation and
the normalization L Phi_out=-delta give

    g_j^0=Phi_out*f_j-S_-eta_j.

Taking its FF4 far field at d yields

    <eta_j,p|Gamma->=F_j(p)-A_j(d).                     (6.2)

The inner term has not disappeared because g_j has zero inner trace.
For s=±1 its prescribed input can also be displayed without a new
phase approximation:

    F_s(p)=integral_0^(2pi) exp(ist) conjugate(m_p(t))dt,
    m_p(t)=integral_Sigma_t rho|grad theta|p dH².         (6.3)

Equivalently m_p=lambda[phi+P_a e_a]. These actual moments are not zero
by the normal equations for f0. For j=0 the return is delta_a²-A0(d).
Even if A0 were proved zero, its value would be the strictly positive
delta_a², leaving the separate opposite-return estimate unpaid.

## 7. Full shell reconstruction, all lower modes, and resonant reverse work

This is a second form of the direct Green comparison, included to
check that the phase-source resonances have not been lost in (5.3).
Take the COMPLETE real orthonormal Dirichlet Laplace basis
(e_n,lambda_n), with all multiplicities, supplied by the accepted
amplitude/spectral framework. Let I_E={n:lambda_n=k²}.

For each j choose the harmonic Laplace lift of traces (0,t_j) and
subtract its L² projection onto the ENTIRE E; call the result ell_j.
It is H¹, L²-orthogonal to E, has exactly those traces, and Lell_j is
L². The harmonic lift is obtained from a bounded trace lift by the
positive Dirichlet Laplace variational inverse; no Helmholtz
nonresonance is assumed. Define

    f_jn=F_j(e_n), b_jn=f_jn-Q(ell_j,e_n).

For n in I_E, (1.5) says EXACTLY b_jn=0, because
Q(ell_j,e_n)=integral t_j r_en=f_jn. It does NOT say f_jn=0
for a phase source. In particular the U or bar U combinations of
these equations carry M, as already computed.

The full response has the expansion

    g_j=ell_j+sum_(n notin I_E) b_jn e_n/(lambda_n-k²)
                   +sum_(n in I_E) gamma_jn e_n,        (7.1)
    gamma_jn=integral_Omega g_j e_n.

The nonresonant series converges in H_0¹. Indeed b_jn are the coefficients
of the H^-1 functional F_j-Q(ell_j,.), so sum |b_jn|²/lambda_n is finite;
lambda_n²/(lambda_n-k²)² is bounded off the finite resonant space.
This proves convergence without changing signs below k². The reduced
part has literal source f_j+Lell_j. Its conormals therefore use this
same all-H¹ functional. Together with those of ell_j and the entire
last sum, they obey

    r_(ell_j)+r_(reduced_j)+sum gamma_jn r_en=Lambda_out t_j,
    eta_j=q_(ell_j)+q_(reduced_j)+sum gamma_jn q_en.       (7.2)

These are the actual exterior coupling conditions; no choice of lift
or resonance representative changes them or makes gamma_jn arbitrary.

Applying the source functionals to (7.1) computes the cross entries:

    H_0s=F0(ell_s)
           +sum_(n notin I_E) f_0n conjugate(b_sn)/(lambda_n-k²),
    H_s0=F_s(ell_0)
           +sum_(n notin I_E) f_sn conjugate(b_0n)/(lambda_n-k²)
           +sum_(n in I_E) f_sn conjugate(gamma_0n).      (7.3)

The series converge by the same energy Cauchy--Schwarz estimate.
The missing resonant term in the FIRST line is justified by F0(E)=0.
The last term in the SECOND line has no such justification for deletion.
Neither actual phase source annihilates E. It might have a particular
zero value for a particular field, but no such value is proved here.

Subtracting the conjugate of the second line gives the exact expression

    H_0s-bar H_s0
       =F0(ell_s)-overline(F_s(ell_0))
        +sum_(n notin I_E)
          [conjugate(f_sn)Q(ell_0,e_n)
                 -f_0n conjugate(Q(ell_s,e_n))]/(lambda_n-k²)
        -sum_(n in I_E) conjugate(f_sn) gamma_0n.        (7.4)

The f_0n conjugate(f_sn) terms cancel, but ALL lift and resonant terms
remain. Inserting (7.2) reduces (7.4) to the complete wall flux (5.4),
not to zero. In particular a putative positive reduced Helmholtz
inverse is unavailable: every mode with lambda_n<k² is still present.
No assertion that the actual signed series has either sign is made.

## 8. Radiation rank test and the exact scope of the failure

For the same actual sources, define G_jl=integral A_j bar A_l.
If c_+ A_++c_- A_-=0, exterior zero-far-field uniqueness in G_+ gives
zero complete outer trace. Testing that trace by r and bar r in (1.2)
gives M c_+=M c_-=0. Hence the phase block is positive definite.
The same argument shows A0 in their span implies A0=0. Thus the
full rank is two in the nonradiating canonical case and three in
the radiating case. This is the MAIN21 interface, independently
checked here, and not a rank upper bound.

The first implementation was the exact phase-cut inverse. Its
delta^-1/2 response cost is real, its canonical pairing has the finite
limit (4.5), and the COMPLETE wall/covariance contribution is (4.1).
After this evaluation the cut relation has lost no remainder: it
returns precisely the two homogeneous coefficients X_±^v in (4.3).
Those are the actual cross works. Accordingly this implementation
is dependent, even when every cut center is used.

The second implementation was the full incoming/outgoing difference
(5.3), with actual q/r representations (6.1) and the entire signed
shell reconstruction (7.3)--(7.4), before Schwarz. It reduces neither
to a phase-source normal equation nor to the covariance forcing.
Its surviving quantity is the explicit common-source integral

    integral_Omega a(x)Q_a p(x)
       [integral_Omega Im G_out(x,y)a(y)vartheta(y)^-s dy]dx,

with U=p-S_-q defining a and vartheta and with the SAME original
q/r defining the physical plane identities. This is Rcal_s, exactly
c_k G_0s, including the entire exterior and every resonant conormal.
The direct estimates (4.7), (4.8), and (5.6) do not assign it a sign
or relate the canonical diagonal to the phase span in the opposite
direction. Even a zero cross vector would allow a positive canonical
diagonal; it cannot be used alone as a nonradiation criterion.

No arbitrary-source example is being offered as a physical consumer.
No physical source is varied, and the free Fourier coefficients in
(4.1) are not asserted physically variable. The proved limitation is
that the calculated cut equations do not determine them, while the
independent full Green comparison is the actual unpaid correlation.
No general impossibility theorem for other methods is claimed.

The result therefore supplies an evaluated finite source limit and a
complete test failure, not an original-pair contradiction. There is no
rank<=2 conclusion, canonical nonradiation, nodal-image result, or
opposite inner-plane return estimate. General N/X/CB/SC remain OPEN.
