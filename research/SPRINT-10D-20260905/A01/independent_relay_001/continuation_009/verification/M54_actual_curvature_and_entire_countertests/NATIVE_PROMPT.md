Run_id: 20260909T001930Z_7cfee0c8559e. Statement: # Complete scoped theorem: actual non-tempered curvature and two realization countertests

# The actual M47 incident curvature is not tempered

Device A; requested GPT-6 Astra / ultra; contract
A_INDEPENDENT_RELAY_V1_20260908. This is a proved logical corollary of the
specified complete mathematical proofs, not a new native-verifier response.

Fix k=1 and d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, U0(x)=j_1(|x|)Psi(x/|x|), and p(x)=exp(ix_z).
Use the exact canonical W_p=p+V_p and real analytic velocities f_a,f_b of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with the same coefficient-one
additive plane direction and outgoing convention h_l=j_l+i y_l. Put
kappa_R=j_1'(R), Q_R=f_R partial_r W_p(R), and
tau_1=y_1(b)/y_1(a). Let P_1 denote the orthogonal degree-one projection
on the real unit sphere, and define delta_+,delta_- by

    P_1(Q_b-tau_1 Q_a)=delta_+ Psi+delta_- bar(Psi).

The exact shell flux makes delta_+ real. Set

    h_b=0,
    h_a=delta_+/(tau_1 kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau_1 kappa_a),
    F_R=-Q_R-kappa_R Psi h_R,
    g_R=h_R+f_R+f_R^2/R.

Choose the same orthonormal complex spherical harmonics as in M47, and
write F_(R,lm) for the full coefficients of F_R. For l!=1 set

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a). Define the exact
M47 entire field

    v2_star(x)=sum_(l,m)(alpha_lm+i beta_lm)j_l(|x|)Y_lm(x/|x|),

using the regular extension at the origin. All determinants and the complete
global convergence are as proved in the supplied M47 construction; no finite
truncation defines v2_star.

Then the following conclusions hold.

1. There is no complex distribution mu on the real unit sphere for which
   v2_star(x)=<mu(omega),exp(i omega dot x)> for all real x.
2. v2_star, viewed as a global smooth function on R^3, is not tempered.
3. There do not exist finite constants C and M>=0 with
   |v2_star(x)|<=C(1+|x|)^M for every real x. In particular it has no finite
   complex measure or L2-density real-direction Herglotz representation.

The exact M51 dyadic construction applied to this particular v2_star still
gives a common incident path I_epsilon, smooth into C-infinity_loc(R^3),
with every value distribution-Herglotz and

    I_epsilon=(1-epsilon)U0+epsilon p+epsilon^2 v2_star
                  + a remainder flat in all fixed local seminorms.

On the unchanged M47 graph pair R+epsilon f_R+epsilon^2 g_R it preserves
actual O(epsilon^3) full complex scattered far-field agreement in every fixed
observation C^m norm. Its representing density path cannot be twice
differentiable at zero in strong D'(S^2), and the densities of its normalized
second correction have no one common finite-order distribution bound.
Precisely, for epsilon!=0 set

    V_epsilon=[I_epsilon-(1-epsilon)U0-epsilon p]/epsilon^2.

There are no fixed C,M and epsilon0>0 such that the unique representing
densities lambda_epsilon of these V_epsilon obey
|<lambda_epsilon,phi>|<=C||phi||_(C^M(S^2)) for all smooth phi and all
0<|epsilon|<epsilon0. This is a statement about the normalized correction,
not a growth-rate assertion about the unnormalized incidence densities.

No particular real ray of growth for v2_star is asserted. No nonzero-parameter
exact same-data pair, graph continuation to epsilon=1, or original fixed
coefficient-one plane-wave uniqueness or counterexample is claimed. M53 is
not a premise of this statement.


# Two countertests for analytic realization of entire incident fields

Fix any k>0 and d in S^2. Use complex-linear distribution pairings and

    E_k mu(x)=<mu(omega),exp(i k x dot omega)>,  mu in D'(S^2).

A distribution-Herglotz field means a field in this range, without an L2 or
measure restriction. Complex spatial dot products are bilinear; complex norms
are Hermitian Euclidean norms. The original coefficient-one plane is
p_d(x)=exp(i k x dot d)=E_k delta_d(x).

## A. An entire parameter curve with an escaping second jet

Choose one real L2(S^2)-normalized spherical harmonic Y_l of degree l for each
l>=1, and put

    W_l(x)=(4 pi i^l)^(-1) integral_(S^2) exp(i k x dot omega)Y_l(omega)dOmega,
    v(x)=sum_(l>=1) exp(sqrt(l)) W_l(x),
    V(t,x)=sum_(l>=1) exp(sqrt(l)-l t^2) W_l(x),
    J(t,x)=t^2 V(t,x).

1. V and J are jointly holomorphic on all C x C^3, solve the spatial Helmholtz
   equation, and define holomorphic curves in the compact-open topology of
   entire spatial functions. All fixed local spatial derivatives are allowed.
2. Every real-parameter J(t,.) is distribution-Herglotz. For real t!=0 its
   unique representing density mu_t is smooth; mu_0=0.
3. J(0)=partial_t J(0)=0 and partial_t^2 J(0)=2v, while v is not
   distribution-Herglotz. Also J(t)=t^2 v+O(t^4) in every local spatial smooth
   seminorm.
4. There are no finite constants C,M and epsilon>0 with

       |<mu_t,phi>| <= C ||phi||_(C^M(S^2))

   for all real |t|<epsilon and smooth phi. This concerns the unnormalized
   density of J itself. In fact one fixed smooth complex test phi has
   <mu_t,phi> unbounded on every such neighborhood; the density family is not
   weakly continuous at zero.
5. Given arbitrary fixed distribution-Herglotz U0=E_k mu0 and p=E_k mu_p, the
   endpoint-preserving curve

       I(t,x)=(1-t)U0(x)+t p(x)+t^2(1-t)V(t,x)

   is jointly entire, is distribution-Herglotz for every real t, has I(0)=U0,
   I'(0)=p-U0, I''(0)=2v, and I(1)=p exactly. Its correction has smooth density
   for real t!=0. Its full unnormalized density family still has no common
   finite-order bound and is not weakly continuous at zero. Its difference
   from (1-t)U0+t p+t^2(1-t)v is O(t^4) in every local smooth seminorm.

In particular p may be the same fixed coefficient-one p_d. Membership in the
distribution-Herglotz range is asserted for real parameters, not all complex
parameters. The density of the full affine path need not be smooth when its
chosen endpoint densities are distributions.

## B. Entire distribution-Herglotz coefficients with zero common global radius

For x in C^3 let z=x dot d and q=x dot x. Near t=0 on each fixed spatial
compact, choose the branch s(0,x)=1 of

    s(t,x)=sqrt(1+2tz+t^2q),
    F(t,x)=exp(i k (s(t,x)-1)/t)/s(t,x).

The apparent t=0 singularity is removable. Define the Taylor coefficients
without factorials by F(t,x)=sum_(n>=0)t^n V_n(x) on that local domain.

1. For every finite R, F is jointly holomorphic on
   {|t|<1/[4(1+R)]} x {|x|<R}, extends across t=0, and its Taylor series
   converges normally on smaller compact products. It solves the spatial
   Helmholtz equation. Its value at zero is exactly p_d.
2. Each V_n is globally entire and has the form P_n(x)p_d(x), where P_n is a
   polynomial of degree at most 2n. It solves (Delta+k^2)V_n=0 globally.
   Moreover V_n=E_k mu_n for a finite-order sphere distribution mu_n supported
   at d; one may take its order at most 2n. Thus every coefficient is itself
   distribution-Herglotz at the same fixed k and direction support d.
3. For every complex zeta,

       V_n(zeta d)=(-zeta)^n exp(i k zeta).

   For every t!=0, the scalar series sum t^n V_n(x) fails even the term test
   at x=-d/t. For real nonzero t that point is real. Consequently no positive
   common parameter radius makes this Taylor series converge in the
   compact-open space of globally entire fields. There is also no jointly
   holomorphic function on any fixed disc {|t|<rho} x C^3 having all these
   Taylor coefficients.
4. For each fixed t!=0, no globally entire spatial function can agree near
   x=0 with the spatial germ F(t,x): its axial restriction is
   exp(i k zeta)/(1+t zeta), with a genuine simple pole at zeta=-1/t.
   For positive real t, the real spatial germ is the outgoing point-source
   field

       exp(-i k/t) exp(i k |x+d/t|)/(t |x+d/t|),

   which has a nonzero 1/|x+d/t| singularity at the escaping source -d/t.

These are counterexamples to specific implications concerning field topology
and analytic Taylor realization. They supply no physical obstacle pair and no
equal far fields. B does not assert that smooth curves with these jets, or flat
modifications, are impossible; it does not establish divergence of the actual
shell recursion. A does not make the actual shell curvature subexponential.
No continuation of obstacle graphs to one, original fixed-plane uniqueness or
original physical counterexample is claimed.
. Proof:
# Complete proof of the actual-curvature corollary

This proof combines mathematical statements with their complete carrying
proofs. A `correct` label is not a premise. The exact source hashes, including
the complete public M47/M50/M51 proof packets, are in SOURCE_BINDING.json.

## 1. The M47 object meets the actual physical hypotheses of M50

The full M47 construction proves the field v2_star in STATEMENT.md is a
globally holomorphic solution of (Delta+1)v=0. Its regular coefficients are
geometrically bounded, and its complete outgoing companion is

    Z^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta).

Thus Z=v2_star+Z^s=sum(alpha_lm j_l+beta_lm y_l)Y_lm. The sign follows
from (alpha+i beta)j-i beta(j+i y)=alpha j+beta y. Its whole traces are
F_a,F_b, including all resonant degree-one conditions and both poles.

The actual common incident path in that construction is the polynomial

    I_poly(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v2_star.

It is C-infinity in epsilon in every local spatial C^m norm. Its epsilon
and epsilon^2 coefficients are p-U0 and v2_star, respectively; equivalently
I_poly''(0)=2v2_star. The convention in M50 is also the coefficient of
epsilon^2, not the unscaled second derivative. There is no factor-two change
in the hypothesis being applied.

The M47 shapes are the actual radial graphs

    rho_R(epsilon)=R+epsilon f_R+epsilon^2 g_R, R=a,b.

Their coefficients are real analytic and real-valued. On one sufficiently
small real parameter interval both radii remain positive and the two graphs
remain strictly separated, since b-a>0. The enclosed domains are bounded
smooth deformed balls with connected individual exteriors. These exact
polynomial graph paths are C^2 in every required spatial C^m norm.

The first total Eulerian coefficient is W=W_p-U0, while the additive first
field used to define the defect is W^+=W_p. Because U0 vanishes on both
spheres, the first trace is -kappa_R Psi f_R in either convention. At a
j_1 zero, U0''(R)=-2kappa_R Psi/R. The second boundary equation is therefore

    Z+f_R partial_r(W_p-U0)+kappa_R Psi(g_R-f_R^2/R)=0,

or, using g_R=h_R+f_R+f_R^2/R,

    Z^s+v2_star+Q_R+kappa_R Psi h_R=0.

These are exactly M50's whole boundary equations, with its canonical
first choice c=0. M50 allows every compatible real smooth first velocity;
the canonical M47 one is included. No first-velocity perturbation or
unproved identification of two different canonical solutions is needed.

Crucially, M47 does not stop at these formal equations. Its full fixed-domain
inverse, collar regularity, outgoing uniqueness, and fixed-sphere far-field
proof identify them with the true coefficients of the actual physical
scattering problems. Hence, for each fixed m,

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C^m)
        <= C_m |epsilon|^3

for sufficiently small epsilon. In particular the difference is
o(epsilon^2) in the C(S^2) observation norm required by M50.

## 2. Contradiction if this particular curvature is distribution-Herglotz

Assume there is a fixed complex distribution mu on the real unit sphere
such that v2_star(x)=<mu,exp(i omega dot x)>. All hypotheses of M50's actual
local nonexistence theorem now hold for the exact M47 polynomial path and
graph pair described above. That theorem rules out their actual
o(epsilon^2) far-field agreement, a contradiction.

For clarity, the underlying quantitative contradiction can be stated
without using a theorem label. Let q_R,l be the imaginary coefficient of
the same Q_R=f_R W_p'(R) in the positive basis Psi P_l', and put

    tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l,
    n_l=Re(tau_l)q_a,l-q_b,l,
    N(t)=sum_(l>=2)n_l P_l'(t).

This is exactly the canonical N of the physical-ray proof. The symbols
alpha_lm,beta_lm in M47 are full orthonormal-basis radial coefficients;
they are not the scalar A_l of M50's positive central basis. To avoid any
name collision, define the latter only by the actual m=1 projection

    v2_star^(1)(r,theta)=Psi sum_(l>=1) A_l j_l(r)P_l'(t).

If Y_l1=Psi P_l'/sqrt(N_l), N_l=4pi l(l+1)/(2l+1), then
A_l=(alpha_l1+i beta_l1)/sqrt(N_l). This is a basis conversion of the
same field. Other azimuthal components are retained in M47; they cannot
cancel the necessary central imaginary equations.

Write a_l=Im A_l and I_R=Im_# sum A_l j_l(R)P_l'. For the complete smooth
outgoing trace coefficients z_l of Z^s, the exact central equations give

    sigma_l Re z_l=n_l+y_l(a)sigma_l a_l, l>=2,
    N+Rop I_a-I_b in E2,
    Rop(P_l')=Re(tau_l)P_l'.

The identity Re(tau_l)j_l(a)-j_l(b)=y_l(a)sigma_l is exact, without a
standing approximation or division by y_l(a). Degree one changes no
incident trace, because j_1(a)=j_1(b)=0. Smoothness of Z^s and the full
sigma_l factorial bound give the E2 estimate exp(C sqrt(1+|t|)).

The assumed fixed distribution has some finite order M. The complete
M50 rotation-projection proof at theta_T=(sqrt(1+T^2),0,iT) gives

    |I_b(+-iT)| <= C(1+T)^M exp(bT)/sqrt(1+T^2).

The exact completed inner multiplier is bounded by
C(1+T)^(M+1)exp(cT), c=3a^2/(2b)<b. Combining these with the E2 term
and both signs of T yields

    |Ev N(iT)| <= C'(1+T)^(M-1)exp(bT), T>=1.

The full physical-ray two-root proof concerns precisely this actual N,
with completed products, all coefficients, and the same positive basis.
It establishes, with fixed C_*!=0,

    |Ev N(iT_n)| >= (|C_*|/2)r_n^5 exp(bT_n+3r_n/2),
    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3,

for every sufficiently large n. The nonzero constant uses

    xi=a/b, C0=xi/[2b^2(1-xi^2)], A_b=C0 xi,
    gamma_a=2bC0/(1-xi^2), gamma_b=xi^3 gamma_a,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    C_*=8 A_b gamma_b B_*/sqrt(3).

Here kappa_a<0<kappa_b. The proof retains both tying roots and chooses
the explicit sequence where their cosine is exactly one; it asserts no
lower bound at every large T. Dividing the upper and lower bounds by
exp(bT_n) would bound r_n^5 exp(3r_n/2) by a fixed power of r_n. This is
impossible. Thus this particular v2_star has no real-sphere distribution
representation.

## 3. Temperedness and polynomial growth

The complete Fourier argument in M51 proves, for fixed k>0, that a global
smooth Helmholtz field is tempered exactly when it is the extension of a
distribution on the real sphere. It proves the needed absence of normal
derivatives by defining-function division, not merely support containment.
Applying this equivalence at k=1 to v2_star proves it is not tempered.

If a global polynomial pointwise bound existed, v2_star would define a
tempered distribution by integration against Schwartz tests. This would
contradict the preceding conclusion. Noninteger finite exponents are covered
by increasing them to an integer. Finite complex measures and L2 sphere
densities are distributions, so their representations are also excluded.
This argument does not identify a particular real ray or numerical growth
rate for v2_star.

## 4. Compatibility with pointwise Herglotz-valued paths

M47 supplies the geometric coefficient bound that makes v2_star a
C-infinity-local limit of finite regular spherical waves. M51's explicit
dyadic construction therefore applies to this same field, U0 and p. It
gives a smooth local-field path I with every value distribution-Herglotz,
the same first two field coefficients as I_poly, and a flat local
difference from I_poly.

The uniform actual exterior solution operators and fixed-sphere far-field
map carry that flat difference to a flat difference in each scattered
far field. Thus the actual O(epsilon^3) agreement on the same M47 graphs
persists. This does not contradict Section 2: I''(0)/2=v2_star is not
distribution-Herglotz, so I fails M50's explicit second-coefficient
hypothesis even though its individual values belong to that class.

The now-established nonmembership also activates M51's exact topology
conclusion for the actual correction: no representing density curve can
be C^2 at zero in the strong distribution topology, and the normalized
second-correction densities cannot satisfy one uniform finite-order bound.
Continuity of the Herglotz map from strong D' to local smooth fields would
otherwise represent 2v2_star; alternatively a bounded-density subsequence
would represent v2_star. Both contradict Section 2.

No M53 assertion is used. Whether a separate candidate improves the
parameter regularity of a pointwise Herglotz-valued local-field path does
not by itself supply strong distribution differentiability. No conclusion
about that candidate or its current verification state is needed here.

The original target keeps one coefficient-one real plane wave fixed. Every
physical path in this corollary varies the incidence near the auxiliary
dipole base. The proven finite-order agreement is therefore neither an
original counterexample nor a proof of the original uniqueness conjecture.


# Complete accompanying file: PROOF.md

```text
# Complete elementary proof of the two entire-field countertests

Prepared by azimuthal_audit (Peirce), GPT-6 Astra/ultra, 2026-09-09.
The source constructions are the terminal native second-pass topology and
escaping-source manuscripts. This proof independently supplies all carrying
arguments for precisely the accompanying statement. It uses neither their
status labels nor an all-order shell theorem as a premise. No new verification
request has been made by this worker.

## 1. Conventions and elementary harmonic facts

Fix k>0, d in S^2, and surface measure dOmega on the unit sphere, of total
measure 4pi. Distribution pairings are complex linear, so a smooth density f
acts by <f,phi>=integral f phi dOmega, with no conjugation in this pairing.
Use a real orthonormal spherical-harmonic basis. If Y is a degree-l harmonic,
its homogeneous harmonic extension H satisfies H(r omega)=r^lY(omega).

The degree-l space has dimension 2l+1. Its projection kernel has constant
diagonal by rotational invariance, and the integral of that diagonal is its
dimension. Therefore for f in that space,

    ||f||_infinity <= sqrt((2l+1)/(4pi)) ||f||_2.                 (1.1)

Let X_1,X_2,X_3 be the rotation vector fields. They preserve each degree and
sum_j ||X_j f||_2^2=l(l+1)||f||_2^2. A word of q rotations thus has L2 operator
norm at most [l(l+1)]^(q/2). Applying (1.1) after each word, and then using
finitely many coordinate charts where rotations span the tangent space, gives

    ||Y_lm||_(C^M) <= C_M(1+l)^(M+1/2).                         (1.2)

A sequence decreasing faster than every polynomial in l therefore defines a
smooth harmonic series, with convergence of every derivative, even after the
multiplicity 2l+1 is included. Conversely, a smooth function has rapidly
decreasing harmonic coefficients by repeated integration by parts with the
spherical Laplacian; (1.2) then gives its C-infinity harmonic expansion.

For later use, a sphere distribution mu has finite order: continuity on the
Frechet space C-infinity of a compact manifold bounds it by C||phi||_(C^M) for
some finite M and C. Hence its harmonic coefficients grow at most polynomially
by (1.2). The exponential tests and all their fixed derivatives converge in
C-infinity uniformly on each complex compact in x. Consequently E_k mu is
entire, solves Helmholtz, and differentiation under its distribution pairing is
valid. In particular E_k delta_d is exactly the coefficient-one plane p_d.

## 2. Regular waves, all spatial compacts and coefficient recovery

For every real normalized Y_lm, define

    W_lm(x)=(4 pi i^l)^(-1)
                integral_(S^2) exp(i k x dot omega)Y_lm(omega)dOmega.

These entire functions solve (Delta_x+k^2)W_lm=0 by direct differentiation.
Orthogonality of a degree-l harmonic to every polynomial of degree below l
allows subtraction of the first l Taylor terms of the exponential. For the
Hermitian norm |x|<=R, |x dot omega|<=R, and ||Y_lm||_1<=sqrt(4pi). Thus

    |W_lm(x)| <= (4pi)^(-1/2) sum_(j>=l)(kR)^j/j!
               <= (4pi)^(-1/2) exp(kR)(kR)^l/l!.                (2.1)

The last inequality follows by (l+h)!>=l!h!. This bound is uniform in m and
includes all complex x on the ball. Cauchy estimates on larger complex balls
give the corresponding summability for each fixed spatial derivative.

The harmonic differential operator at zero recovers coefficients exactly:

    H_lm(partial_x) E_k mu(0)=(ik)^l <mu,Y_lm>,
    H_lm(partial_x) W_ns(0)
       =(ik)^l/(4pi i^n) integral Y_lm Y_ns
       =(ik)^l/(4pi i^l) delta_ln delta_ms.                    (2.2)

The real harmonic basis fixes the pairing in the integral. For a normally
convergent regular-wave series, its derivatives at zero may be computed
termwise. Thus if sum a_lm W_lm=E_k mu, then

    <mu,Y_lm>=a_lm/(4pi i^l).                                  (2.3)

This also proves uniqueness of mu: zero field gives zero coefficients, and
the C-infinity expansion in Section 1 then makes its action on every smooth
test function zero. No asymptotic coefficient recovery or fixed-radius
division by a Bessel zero is involved.

## 3. Proof of A: full parameter entireness and real densities

Choose one real normalized Y_l per degree l>=1 and write W_l for its wave.
For |t|<=T, l>=1,

    |exp(sqrt(l)-l t^2)| <= exp(sqrt(l)+l T^2)
                         <= exp((1+T^2)l).

By (2.1), the complete series for V is dominated on |t|<=T, |x|<=R by a fixed
constant times

    sum_(l>=1) [kR exp(1+T^2)]^l/l!.                           (3.1)

This converges for every finite T,R. Normal convergence of the holomorphic
summands proves joint holomorphy on all C x C^3. On a slightly larger compact,
Cauchy estimates justify every fixed parameter and spatial derivative and the
Helmholtz equation termwise. The same estimates prove holomorphy in the
compact-open topology of entire spatial functions. Multiplication by t^2 gives
these conclusions for J as well.

For fixed real t!=0 the coefficients exp(sqrt(l)-l t^2) decay exponentially:
once l>=4/t^4 they are bounded by exp(-l t^2/2). Hence

    rho_t(omega)=sum_(l>=1)
                   exp(sqrt(l)-l t^2)/(4pi i^l) Y_l(omega)      (3.2)

is smooth by (1.2). Its integral against the plane kernel equals V(t,x) by
uniform convergence of the density series. Therefore J(t)=E_k mu_t with
mu_t=t^2 rho_t for nonzero real t. At zero J=0 has density mu_0=0. These are
the unique densities by (2.2)-(2.3).

V is even and holomorphic in t, with V(0)=v. Therefore V-v=O(t^2) in every
local spatial smooth seminorm, J=t^2v+O(t^4), and the stated derivatives at
zero follow. Suppose v=E_k mu. Formula (2.3) would force

    |<mu,Y_l>|=exp(sqrt(l))/(4pi),                              (3.3)

contradicting the polynomial coefficient bound for every finite-order sphere
distribution in Section 1. Thus neither v nor 2v is distribution-Herglotz.

## 4. Proof of A: unnormalized blowup and the fixed test

Let t_l=l^(-1/2). It tends to zero, and the exact coefficient of the
unnormalized density is

    |<mu_(t_l),Y_l>|=exp(sqrt(l))/(4pi e l).                    (4.1)

For any fixed C,M this eventually exceeds C C_M(1+l)^(M+1/2). Thus no common
bound C||phi||_(C^M) can hold on any neighborhood of zero. This argument is for
mu_t itself, not only for mu_t/t^2.

A single fixed test proves the stronger weak-continuity assertion. Put

    phi=sum_(l>=1) i^l exp(-sqrt(l)/2)Y_l.

This is a smooth complex function by (1.2). For each fixed real t!=0, the
series for rho_t and phi are absolutely convergent together, and orthogonality
gives

    <mu_t,phi>=t^2/(4pi) sum_(l>=1) exp(sqrt(l)/2-l t^2).        (4.2)

Every term is positive real. At t=t_l its lth term is
exp(sqrt(l)/2)/(4pi e l), which tends to infinity. Hence this one test action
is unbounded arbitrarily close to zero, where its value is zero. In particular
the density curve is not weakly continuous. There is no invocation of a
uniform boundedness principle from local field analyticity; its required
pointwise boundedness on sphere tests fails explicitly.

For the affine endpoint path, its unique density for real t!=0 is

    nu_t=(1-t)mu0+t mu_p+(1-t)mu_t,

and nu_0=mu0. The affine family has a common finite-order bound on each compact
real interval, since mu0 and mu_p are fixed finite-order distributions. A
common finite-order bound for nu_t would, after subtraction, give one for
(1-t)mu_t. Formula (4.1) still contradicts it because 1-t_l>=1/2 for large l.
The same fixed test in (4.2) diverges after this bounded affine addition and
the factor 1-t_l, proving lack of weak continuity for nu_t.

The field I=(1-t)U0+t p+t^2(1-t)V is jointly entire by Section 3 and Section 1.
Its value and two derivatives at zero, its O(t^4) difference from the specified
polynomial path, and I(1)=p follow directly from evenness of V and the displayed
factor. Only the correction density is asserted smooth when the endpoints
have distributional densities. This proves all of A at every fixed k>0,
including the choice p=p_d with its exact amplitude and direction.

## 5. Proof of B: a common local analytic germ on each spatial compact

Write z=x dot d, q=x dot x, and set u=2tz+t^2q. If |x|<=R and
|t|<1/[4(1+R)], then |t|R<1/4 and

    |u| <= 2|t|R+|t|^2 R^2 < 9/16 < 1.                        (5.1)

The binomial series (1+u)^(1/2) thus defines a holomorphic branch s with
s(0,x)=1, nonzero on this domain. It is the square root with positive real
part, since 1+u lies in the right half-plane. In particular s+1 is nonzero.
The apparent division by t in F is removed by the exact identity

    (s-1)/t=(2z+tq)/(s+1).                                    (5.2)

The right side is jointly holomorphic through t=0, with value z. Thus

    F=exp(ik(2z+tq)/(s+1))/s

is jointly holomorphic on the asserted product domain and F(0,x)=exp(ikz).
Ordinary holomorphic Taylor theory on a larger compact within (5.1) proves
normal convergence in t on every smaller compact product, together with all
fixed derivatives. Different choices of R give the same Taylor coefficients
on overlaps, since their square-root branches agree near t=0.

There is a direct PDE check requiring no singular-source continuation theorem.
For t!=0, differentiation of s^2=1+2tz+t^2q gives

    grad_x s=t(d+tx)/s,
    grad_x s dot grad_x s=t^2,
    Delta_x s=2t^2/s.                                        (5.3)

The first dot product is bilinear, using d dot d=1. If
f(s)=exp(ik(s-1)/t)/s, then

    f''(s)+2 f'(s)/s=-(k^2/t^2) f(s).

Equations (5.3) yield (Delta_x+k^2)F=0. Joint holomorphy extends this identity
across t=0. Taking Taylor coefficients then gives the Helmholtz equation for
each coefficient on every spatial ball.

## 6. Proof of B: polynomial coefficients and entire extensions

In the binomial series write s=1+sum_(j>=1)s_j(x)t^j. Every s_j is a
homogeneous polynomial of degree j, because both z and q have spatial degree
equal to their power of t in 2tz+t^2q. Also s_1=z. The reciprocal expansion
1/s=sum_(j>=0)r_j(x)t^j has r_j homogeneous of degree j.

Now (s-1)/t=z+sum_(j>=1)s_(j+1)(x)t^j. In the exponential of the second sum,
each coefficient of t^n is a finite sum of polynomial products. A product of
factors indexed by j_1,...,j_h>=1 with sum j_i=n has degree
n+h<=2n. Multiplying by the coefficient r_j of 1/s leaves degree at most
j+2(n-j)<=2n. Hence

    V_n(x)=P_n(x)exp(ikz),   deg P_n<=2n,   P_0=1.             (6.1)

This formula defines V_n on all C^3. The locally derived PDE of Section 5
holds on every ball and therefore globally. Alternatively, the polynomial
identity Delta P_n+2ik d dot grad P_n=0 on a ball holds everywhere.

As finite checks on the normalization, with h=q-z^2 the first coefficients
are

    P_1=-z+(ik/2)h,
    P_2=(3z^2-q)/2-ik z h-(k^2/8)h^2.

They are not used to infer the all-order statement, which follows from the
finite coefficient operations above.

## 7. A polynomial-times-plane Helmholtz field is a sphere distribution extension

For completeness, the distribution-Herglotz conclusion in B is proved here
without importing a general Fourier characterization. Let
u(x)=P(x)exp(ik d dot x) with P a polynomial of degree m, and suppose
(Delta+k^2)u=0. In real frequency space put

    T=P(i partial_xi)delta_(kd).

This is a distribution of order at most m supported at kd. The derivative
convention <partial^alpha delta,psi>=(-1)^|alpha|partial^alpha psi(kd)
gives the exact identity

    <T,exp(i x dot xi)>=P(x)exp(ik d dot x)=u(x).               (7.1)

All these pairings are legitimate because T has compact point support. Acting
with the spatial PDE on (7.1) gives

    <(k^2-|xi|^2)T,exp(i x dot xi)>=0

for all real x. A finite linear combination of derivatives of delta at kd has
an exponential pairing equal to a polynomial in x times exp(ik d dot x).
The monomials are independent. Thus a zero exponential pairing implies a zero
point-supported distribution, and

    (|xi|^2-k^2)T=0.                                         (7.2)

Near kd, use the smooth coordinates (sigma,omega) with
sigma=|xi|^2-k^2 and omega=xi/|xi|. They are valid because k>0. Every smooth
function g vanishing on the sphere |xi|=k near kd is divisible there by sigma:
in these coordinates its quotient is

    integral_0^1 partial_sigma g(v sigma,omega)dv.

After an innocuous cutoff equal to one near the support of T, (7.2) says T
annihilates all such functions. In particular no normal derivative on the
sphere survives.

Choose a smooth cutoff chi supported in that collar and equal to one near kd,
and define the sphere distribution

    <mu,psi>=<T,chi(xi)psi(xi/|xi|)>.

The lift is continuous in each fixed C^m seminorm near kd, so mu has order at
most m. It is supported at d. For any smooth frequency test G, its difference
from the radial lift of psi(omega)=G(k omega) vanishes on |xi|=k near kd.
The division argument and support of T therefore give

    <T,G>=<mu,G(k omega)>.

Taking G(xi)=exp(i x dot xi) in (7.1) proves u=E_k mu, with the exact plus-sign
normalization and no unspecified Fourier constant. This works for every
complex x as well, either by the same pairing or by entire continuation.
Applying it to (6.1) gives mu_n supported at d, of order at most 2n, as claimed.
In particular V_0=p_d has mu_0=delta_d.

## 8. Proof of B: the exact axial pole and failure of a common radius

Restrict to the complex line x=zeta d. Then q=zeta^2 and
s^2=(1+t zeta)^2. The branch fixed by s(0,x)=1 is s=1+t zeta near t=0, so

    F(t,zeta d)=exp(ik zeta)/(1+t zeta),
    V_n(zeta d)=(-zeta)^n exp(ik zeta).                        (8.1)

The second equality holds for every complex zeta: it first holds from the
local Taylor expansion for each fixed zeta, and both sides are the resulting
entire coefficients. Fix any nonzero complex t and take zeta=-1/t. Then

    t^n V_n(-d/t)=exp(-ik/t)

for every n. This nonzero sequence does not tend to zero, so the Taylor series
cannot converge even pointwise at that spatial point. For real t the point is
real. Equivalently, on a compact containing -R d, R>0, the scalar Taylor radius
is exactly 1/R. It tends to zero over expanding spatial compacts.

Suppose a jointly holomorphic G on {|t|<rho} x C^3 had the coefficients V_n.
Choose real 0<t_0<rho and x_0=-d/t_0. The scalar holomorphic function
t -> G(t,x_0) has Taylor radius at least rho, yet its coefficient series fails
the term test at t=t_0 by (8.1). This contradiction proves the asserted absence
of a common globally entire analytic realization, independent of any choice of
topology stronger than point evaluation.

There is a second exact formulation at a fixed t!=0. If an entire spatial
function G_t agreed near x=0 with the spatial germ F(t,x), the entire function
of one variable

    (1+t zeta)G_t(zeta d)-exp(ik zeta)

would vanish near zero. The one-variable identity theorem would make it zero
everywhere. At zeta=-1/t its value is -exp(-ik/t), a contradiction. The axial
singularity is a genuine simple pole, not a branch-choice artifact.

For positive real t and real x near zero, the chosen branch is
s=t|x+d/t|. Thus F agrees there with

    exp(-ik/t) exp(ik|x+d/t|)/(t|x+d/t|).

This expression is defined on real space away from -d/t, solves Helmholtz
there, and is outgoing. As r=|x+d/t| tends to zero, rF tends to the nonzero
constant exp(-ik/t)/t. This is the asserted real-space 1/r point singularity.
We do not call the square-root germ a globally meromorphic function on C^3;
the rigorous complex pole assertion above concerns its axial restriction.
The source escapes to infinity as t tends to zero through positive reals.

## 9. Boundaries of the two conclusions

A uses a deliberately chosen subexponential coefficient sequence. No conclusion
about subexponential coefficients of an actual shell curvature follows. Its
entire field curve is not a curve in the distribution topology; Section 4
exhibits this distinction with one fixed test. Its exact incident endpoint
does not furnish any obstacle boundaries or equal far fields.

B is a counterexample to inferring one common analytic Taylor radius from
coefficientwise entire, Helmholtz and even distribution-Herglotz solvability.
It is not a counterexample to smooth Borel realization of jets, and does not
forbid flat modifications of a smooth family. The germ at nonzero t is
deliberately not an admissible entire incident field. Its singularity says
nothing by itself about convergence or divergence of a particular shell
recursion with different coefficients.

No statement here solves the original fixed-k,d coefficient-one-plane obstacle
problem, constructs a physical obstacle pair, or proves continuation of shape
solutions to parameter one. All new conclusions are precisely those in the
accompanying two-part statement, with complete proofs above.

```


# Complete accompanying file: proof.md

```text
# The actual two-sphere plane tangent cannot be repaired by a distribution Herglotz curvature

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is a separate consequence of the full incident-to-defect proof
and the full new physical-ray two-saddle proof. Neither a previous
verdict nor an extrapolation of a strict-sector asymptotic is a premise.

## 1. Exact theorem and topology

Fix k=1 and d=e_z. Let a<b be the first two positive zeros of j_1,
let Psi(theta)=theta_x+i theta_y, and set

    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z).

U_0 has its entire extension at the origin. Consider one incident
path v_epsilon, common to both obstacles, of entire Helmholtz fields.
Assume it is C^2 in epsilon in every local spatial C^m topology, with

    v_epsilon=(1-epsilon)U_0+epsilon p
                         +epsilon^2 v_2+o(epsilon^2),              (1.1)
    v_2(x)=<mu(omega),exp(i omega.x)>, mu in D'(S^2).               (1.2)

Here S^2 consists of real directions; mu may be complex. Every such
mu has finite distribution order M. In particular the theorem covers
every finite complex measure and every fixed polynomial path with
second coefficient (1.2).

There do not exist two real radial graph paths

    rho_R(epsilon,theta)=R+epsilon f_R(theta)
                            +epsilon^2 g_R(theta)+o(epsilon^2),
    R=a,b,                                                        (1.3)

C^2 in epsilon in every C^m(S^2), with arbitrary real smooth f_R,g_R,
whose actual sound-soft scattered far fields for v_epsilon satisfy

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C(S^2))
                                                    =o(epsilon^2). (1.4)

The associated obstacles are D_R(epsilon)={r theta:0<=r<rho_R(epsilon,theta)}.
For small epsilon they are bounded one-sided smooth balls with connected
exteriors, and the graphs remain separated. No restriction on their
azimuthal shape components is imposed.

The same conclusion holds if (1.1) is supplied by a common density
path mu_epsilon that is C^2 in the strong distribution topology,
with the stated first field jet: then v_2=H(mu_0''/2).
It does not apply to the larger class of paths that are merely
pointwise Herglotz for epsilon!=0 and C^2 only as local fields, without
a distribution Herglotz second coefficient.

This is an obstruction at the specified auxiliary two-sphere base
and specified first incident direction. The coefficient of p near
zero is epsilon. It is not the original fixed coefficient-one
plane-wave obstacle uniqueness statement.

## 2. From actual scattering to the modified central equations

We recall the physical differentiation argument with the new right
side rather than treating (1.1) as a linear incident path. Choose an
outer sphere S>b containing both graphs for sufficiently small
epsilon. Pull each truncated exterior to its fixed base annulus by
a real radial diffeomorphism equal to the identity near S. On the
zero inner-trace H^1 space the exact outgoing-DtN variational
operator is

    A_epsilon(u,v)=int(C_epsilon grad u.grad bar(v)
                                      -J_epsilon u bar(v))
                                      -<T gamma_S u,gamma_S v>.

The full fixed-domain and collar proofs establish that A_0 is
invertible, using the positive outgoing DtN flux, Rellich, the
Garding inequality and compactness. Its inverse requires no
nonresonant Dirichlet eigenvalue assumption for the ball. The
C^2 shape path gives a C^2 operator path and hence a C^2 inverse
on a sufficiently small interval by the operator Neumann formula.

The incident right side is now

    F_epsilon(v)=<partial_r v_epsilon-T v_epsilon,gamma_S v>.

It is C^2, and its second coefficient is the generally nonzero
functional F_2 associated with v_2. If material coefficients
are denoted u_0,u_1,u_2, the recursion is exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=F_2-A_1 u_1-A_2 u_0.                       (2.1)

Thus the second Eulerian TOTAL coefficient is v_2 plus an outgoing
coefficient, not an outgoing field by itself. Near the fixed outer
sphere the remainder is the incident remainder plus the outgoing
Poisson extension of its scattered trace. The bounded H^1 outgoing
extension, local gluing, and elliptic estimates in the complete
collar supplement give o(epsilon^2) in each fixed spatial norm;
the incident remainder and all its local derivatives have precisely
that order by (1.1). This explicitly replaces the zero incident
remainder used in the linear-path version of that proof.

The outgoing Cauchy trace on S maps continuously to the far field
in every C^m(S^2), by its smooth Green kernels and the bounded DtN
map H^(1/2)->H^(-1/2). Consequently (1.4) forces equality of both
outgoing Taylor coefficients in the two problems. Rellich first
identifies them on r>b, and the inner problem supplies the common
smooth outgoing coefficients on r>=a. No inward continuation of
an arbitrary outgoing trace through its own obstacle is assumed.

Write the common first additive field as W^+=p+V, and the second
as Z=v_2+Z^s. Boundary Taylor expansion gives exactly

    W^+(R)=-kappa_R Psi f_R,
    Z^s(R)+v_2(R)+Q_R+kappa_R Psi h_R=0,
    Q_R=f_R (W^+)'(R), h_R=g_R-f_R-f_R^2/R real,        (2.2)

where kappa_R=j_1'(R). In deriving this formula the first total
coefficient is W^+-U_0, and U_0''(R)=-2kappa_R Psi/R.
The whole pole behavior and real boundary condition remain present.

The full first-order kernel proof shows

    W^+=W_p+c i h_1 Psi,
    f_R=f_p,R+c y_1(R)/kappa_R, c real.                (2.3)

Here W_p,f_p are the complete canonical first solution; all its
infinite tails and the certified infinite inverse are included
among the carrying proofs. Formula (8.1) of PROOF.md proves that
(2.3) changes no imaginary central coefficient of degree l>=2.
Thus every possible first velocity in (1.3) has the very same
actual canonical central defect

    N(t)=sum_(l>=2)n_l P_l'(t),
    n_l=Re(tau_l)q_a,l-q_b,l, tau_l=h_l(b)/h_l(a).       (2.4)

The positive angular convention is Psi P_l'(t), with squared
norm 4pi l(l+1)/(2l+1). There is no sign conversion to the negative
Condon--Shortley associated-Legendre convention in (2.4).

## 3. Upper bound forced by a distribution Herglotz second coefficient

Write the m=1 incident component as

    v_2^(1)(R,theta)=Psi H_R(t),
    H_R(t)=sum A_l j_l(R)P_l'(t), a_l=Im A_l,
    I_R=Im_# H_R=(H_R-H_R#)/(2i).

Let Rop be the completed multiplier Rop(P_l')=Re(tau_l)P_l'.
The imaginary central equations of (2.2) give the exact identity

    sigma_l Re z_l
       =n_l+[Re(tau_l)j_l(a)-j_l(b)]a_l
       =n_l+y_l(a)sigma_l a_l, sigma_l=Im tau_l,        (3.1)
    N_H=N+Rop I_a-I_b in E2.                           (3.2)

Here z_l is the smooth inner outgoing trace coefficient of Z^s.
The full all-index sigma_l bound gives E2 and its entire estimate
C exp(C sqrt(1+|t|)). The l=1 incident traces vanish because
j_1(a)=j_1(b)=0. In particular no finite resonant mode has been
silently divided by zero.

For a distribution of order M, the complete mapping proof gives

    |A_l|<=C(1+l)^M,
    |I_b(iT)|<=C(1+T)^M exp(bT)/sqrt(1+T^2),            (3.3)
    |Rop I_a(iT)|<=C(1+T)^(M+1) exp(c_0T),
    c_0=3a^2/(2b)<b.                                  (3.4)

Equation (3.3) follows by applying the exact real-rotation m=1
projector to the Herglotz field at
theta_T=(sqrt(1+T^2),0,iT), using
|v_2(x)|<=C(1+||x||)^M exp(||Im x||), and treating both signs
of T before taking Im_#. Equation (3.4) uses the completed
derivative-Legendre series, |tau_l|<=C(a/b)^l and
|j_l(a)|<=a^l/(2l+1)!!. No multiplier is passed through a product.

Combining (3.2)--(3.4), their negative-T versions, and the strict
gap c_0<b yields, for T>=1,

    |Ev N(iT)|<=C(1+T)^(M-1)exp(bT).                   (3.5)

This bound holds for the ACTUAL unchanged N of (2.4). For a measure,
M=0, its prefactor can be taken C/(1+T). Its constant may depend
on the chosen distribution and the outgoing correction; it is
fixed once a path in the theorem has been fixed.

## 4. The actual two-saddle lower bound and the contradiction

We use the complete new physical-ray proof, frozen at

    continuation_009/physical_ray_stokes/PROOF.md
    SHA256 972c07742f0607579bd657dfadb6651502739852fe25862cdf8b0a56b7c72f14.

It is a carrying proof supplied in full, including its dependencies,
not a verdict. Define

    xi=a/b, C_0=xi/[2b^2(1-xi^2)], A_b=C_0 xi,
    gamma_a=2bC_0/(1-xi^2), gamma_b=xi^3 gamma_a,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2),
    C_*=8 A_b gamma_b B_*/sqrt(3).

The first j_1 zero lies in (pi,3pi/2), the second in (2pi,5pi/2),
and kappa_R=cos R at those zeros. Thus kappa_a<0<kappa_b,
B_*<0, and C_*!=0. Put

    r=(b^3T/4)^(1/3),
    Phi(r)=3sqrt(3)r/2+2pi/3.

For the very same actual N in (2.4), that full proof establishes

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
                              [cos(Phi(r))+O(1/r)].    (4.1)

The error is uniform and additive on the positive ray. Both roots
r exp(i pi/3) and r exp(-i pi/3) are retained. Completed products
are transferred using the new additive resolvent envelope, which
does not divide by the reflected field and remains valid at its
infinitely many ray zeros. The actual load's standing and radiation
remainders and the final output multiplier remain in (4.1).
Thus (4.1) is not obtained by taking a boundary value of the older
strict-sector theorem.

Choose the explicit sequence

    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3.

Then Phi(r_n)=2pi n, so (4.1) gives, for all sufficiently large n,

    |Ev N(iT_n)|>=(|C_*|/2)r_n^5 exp(bT_n+3r_n/2).     (4.2)

Combining (4.2) with (3.5) would give

    (|C_*|/2)r_n^5 exp(3r_n/2)
                                  <=C(1+4r_n^3/b^3)^(M-1).

This is impossible for every fixed finite M and C as n tends to
infinity. It proves the theorem. There is no assertion that the
lower bound (4.2) holds at every sufficiently large T; the true
even defect has infinitely many intervening zeros.

## 5. Precisely what has been excluded

The proof excludes every distribution Herglotz v_2, not just a
single choice, and every real first shape velocity compatible with
the common first incident direction. Therefore it also excludes
an O(epsilon^3) two-obstacle agreement or exact local agreement
under those hypotheses.

It implies that any entire v_2 providing the known arbitrary-entire
quadratic repair must fail to belong to the distribution Herglotz
class. No construction or convergence claim about unrestricted
incident paths is needed for the obstruction.

It does not exclude families whose individual nonzero-parameter
fields happen to be Herglotz while their second FIELD coefficient
is not distribution Herglotz. A second derivative in local field
topology alone does not supply (1.2). It does not claim a uniform
distribution order or norm along an unspecified path. It does not
exclude all entire incident curvatures or modify the frozen
arbitrary-entire repair. Nor does it produce distinct obstacles
with identical data for the fixed coefficient-one plane.

All arguments use complete local carrying proofs. No new numerical
or native verification run, Git operation, Goal/B action, publication,
installation, or recursive worker is part of this proof.



# Complete accompanying file: PROOF.md

```text
# Herglotz curvature: the exact modified central defect and its sharp growth envelope

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Bounded test at the auxiliary complex-dipole two-sphere base.
No sector asymptotic is extrapolated to the imaginary ray.
No native verdict is a mathematical premise.

## 1. Fixed data, complete boundary equations, and topology

Normalize k=1,d=e_z. Let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi,
p=e^(ix_z), kappa_R=j_1'(R), h_l=j_l+i y_l, and

    tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l, xi=a/b.

The positive m=1 angular basis is

    Psi P_l'(t)=exp(i phi)sqrt(1-t^2)P_l'(t), l>=1,
    N_l=||Psi P_l'||^2=4pi l(l+1)/(2l+1).                (1.1)

Use the complete canonical first-order construction W_p=p+V_p,
with real velocities f_p,R and W_p(R)=-kappa_R Psi f_p,R.
The actual canonical quadratic load is Q_p,R=f_p,R W_p'(R).
Let q_R,l be its imaginary m=1 coefficient in (1.1), and define
the exact existing defect, without replacing any multiplier,

    n_l=Re(tau_l)q_a,l-q_b,l,
    N(t)=sum_(l>=2)n_l P_l'(t).                         (1.2)

The complete first-order, range, and homogeneous-kernel proofs are
carrying sources. In particular sigma_l>0 for every l>=2,
tau_1 is real, and the only all-mode outgoing first-order freedom
is W_p+c i h_1 Psi, c real. These statements use the complete
finite inverse certificate and its analytic infinite tail.

Allow a second incident coefficient v_2, so that the incident path is

    (1-epsilon)U_0+epsilon p+epsilon^2 v_2+o(epsilon^2). (1.3)

At first one may simply assume the common smooth first/second
Eulerian fields and their whole boundary equations. For genuine
radial obstacle paths C^2 in each C^m norm and an incident path
C^2 in local smooth field topology, these equations follow from
the fixed outer-sphere DtN differentiation proof. If the actual
scattered far fields differ by o(epsilon^2), the two outgoing
first coefficients and the two outgoing second coefficients
coincide by Rellich on r>b and extend as common fields on r>=a.
The second common total coefficient is now Z=v_2+Z^s, not a
purely outgoing field.

Writing W^+=p+V for the common additive first field and
r_R=R+epsilon f_R+epsilon^2 g_R+o(epsilon^2), the exact equations are

    W^+(R)=-kappa_R Psi f_R,
    Z^s(R)+v_2(R)+Q_R+kappa_R Psi h_R=0,
    Q_R=f_R (W^+)'(R), h_R=g_R-f_R-f_R^2/R real.         (1.4)

The shift by -f_R in h_R is the interpolation shift from
W=W^+-U_0. Thus (1.4) does not silently use an additive illumination.

Equivalently, if z is the full inner spherical trace of Z^s,
the complete paired boundary system is

    z+v_2(a)+Q_a=-kappa_a Psi h_a,
    diag(tau)z+v_2(b)+Q_b=-kappa_b Psi h_b,              (1.5)

with z smooth and h_a,h_b real smooth on the entire sphere.
For azimuthal amplitudes F_m of either left side, the phase
condition away from the poles is F_m=overline(F_(2-m)); the
quotient by Psi must additionally extend smoothly at both poles.
No sufficiency for the whole paired system is inferred from the
central m=1 equations below. Those equations are necessary and
cannot be cancelled by other azimuthal sectors.

The entire incident v_2 has m=1 part

    v_2^(1)(r,theta)=Psi sum_(l>=1) A_l j_l(r)P_l'(t),
    a_l=Im A_l,
    H_R(t)=sum_(l>=1)A_l j_l(R)P_l'(t),
    I_R(t)=Im_# H_R(t)=[H_R(t)-H_R#(t)]/(2i),           (1.6)

where H#(t)=overline(H(overline(t))). The normalization A_l is
the coefficient in the positive basis (1.1), not an orthonormal
harmonic coefficient.

## 2. The exact incident-to-defect identity

Write the inner m=1 coefficients of Z^s as z_l=C_l+i D_l^z.
Then the central imaginary parts of (1.5) are exactly

    Im z_l=-(q_a,l+j_l(a)a_l),
    Im(tau_l z_l)=-(q_b,l+j_l(b)a_l).                  (2.1)

For l>=2 this is equivalent to

    sigma_l C_l
       =n_l+[Re(tau_l)j_l(a)-j_l(b)]a_l
       =n_l+y_l(a)sigma_l a_l.                        (2.2)

The last identity is exact. Indeed, with j,y at a and J,Y at b,

    Re(tau)=(Jj+Yy)/(j^2+y^2),
    Im(tau)=(Yj-Jy)/(j^2+y^2),

so Re(tau)j-J=y Im(tau). No approximation by y_l(b)/y_l(a)
has been made, and no division by a possibly zero y_l(a) is
needed in (2.2).

Let the completed real diagonal operator R act on the derivative
Legendre expansion by R(P_l')=Re(tau_l)P_l'. The modified defect is

    N_H(t)=sum_(l>=2)[n_l+y_l(a)sigma_l a_l]P_l'(t)
           =N(t)+R I_a(t)-I_b(t).                     (2.3)

There is no missing l=1 term on the right: j_1(a)=j_1(b)=0,
so both its incident traces vanish. The l=1 equation remains

    q_b,1=tau_1 q_a,1,

and Re z_1 is free. More generally the regular incident has zero
degree-one traces at both radii, so it changes none of the finite
annular resonance conditions.

If Z^s is smooth on r>=a, its inner coefficients z_l, and hence
C_l, are rapidly decreasing. The full all-degree bound is

    |sigma_l|<=C (ab)^l/[(2l-1)!!(2l+1)!!], l>=2.       (2.4)

Consequently (2.2), |P_l'(t)|<=l 3^l(1+|t|)^l, and
sum x^l/(l!)^2<=exp(2sqrt(x)) give

    |N_H(t)|<=C_0 exp(C_1 sqrt(1+|t|)), t in C.          (2.5)

This is the exact modified E2 necessity. In particular N itself
need not be E2 when a second incident coefficient is allowed.

Conversely, for the isolated m=1 block the exact smooth outgoing
criterion is that the real numbers

    C_l=n_l/sigma_l+y_l(a)a_l, l>=2,                   (2.6)

are rapidly decreasing, together with the l=1 condition.
The imaginary coefficients are already rapidly decreasing when
the data and v_2 are smooth. The ordinary outgoing spherical
extension then gives Z^s with smooth quotient by Psi in that
block; the remaining real quotient defines its real axial h_R.
This is a statement about the isolated central block only.

## 3. Real-direction Herglotz distributions and the exact coefficient bound

A real-direction distribution Herglotz field here means

    v_2(x)=<mu(omega), exp(i omega.x)>, omega in S^2,    (3.1)

where mu is an arbitrary complex distribution of finite order M
on the real unit sphere. A finite complex measure is the case M=0.
The word real refers to the directions, not to a requirement
that mu itself be real.

Take an order bound

    |<mu,phi>|<=C_mu max_(|w|<=M)||L_w phi||_infinity,   (3.2)

where L_w ranges over words in the three real rotation generators.
These derivatives control the ordinary C^M topology on the compact
sphere, so every finite-order distribution has such a bound after
choosing M and its constant.

Every derivative of exp(i omega.x) in (3.2) is a polynomial in x
of degree at most M, times that same exponential, with bounded
coefficients on S^2. Therefore the exact Paley-Wiener-type estimate
needed here is elementary:

    |v_2(x)|<=C_mu,M(1+||x||)^M exp(||Im x||), x in C^3. (3.3)

The same argument locally uniformly in x, or termwise power-series
differentiation, proves that v_2 is entire on C^3 and solves
(Delta+1)v_2=0. For a measure the stronger estimate is

    |v_2(x)|<=||mu||_TV exp(||Im x||).                  (3.4)

Let Yhat_l1=Psi P_l'/sqrt(N_l), the positive orthonormal m=1
basis. The plane-wave expansion gives exactly

    A_l=(4pi i^l/sqrt(N_l))<mu,overline(Yhat_l1)>.       (3.5)

A uniform all-degree bound is

    |A_l|<=C_mu,M(1+l)^M.                              (3.6)

To verify it without assuming pointwise derivative asymptotics,
on the degree-l harmonic space each rotation generator has
L2 operator norm at most sqrt(l(l+1)), by
-Delta_S=-sum L_j^2. A word of length M has norm at most
[l(l+1)]^(M/2). The addition formula bounds evaluation on that
space by sqrt((2l+1)/(4pi)) times the L2 norm. Thus the C^M
rotation norm of Yhat_l1 is at most C_M(1+l)^(M+1/2).
In (3.5), sqrt(N_l) is comparable to sqrt(l), giving (3.6).
For a finite measure one even has

    |A_l|<=||mu||_TV (2l+1)/sqrt(l(l+1))
                         <=(3/sqrt(2))||mu||_TV.       (3.7)

No analyticity of the density is assumed. The estimates apply
to every finite-order distribution, not only smooth Herglotz
densities.

## 4. The sharp outer mapping bound on the physical complex ray

Let

    theta_T=(sqrt(1+T^2),0,iT), T>=0.                   (4.1)

Then theta_T.theta_T=1,
||theta_T||=sqrt(1+2T^2), and ||Im(R theta_T)||=RT.
The azimuthal projector is the exact real-rotation average

    (P_m v)(x)=(1/(2pi))int_0^(2pi)
                                  exp(-im phi)v(Rot_phi x)dphi.

Real rotations preserve both the Hermitian norm and the norm
of the imaginary part. At the point R theta_T, the m=1
projection equals sqrt(1+T^2) H_R(iT). Thus (3.3) gives

    |H_R(iT)|+|H_R(-iT)|
       <=C_mu,M (1+T)^M exp(RT)/sqrt(1+T^2).            (4.2)

Both signs are included. In particular

    I_R(iT)=[H_R(iT)-overline(H_R(-iT))]/(2i)

and hence

    |I_R(iT)|<=C_mu,M (1+T)^M exp(RT)/sqrt(1+T^2).       (4.3)

The same bound holds at -iT and after taking the even part.
For a measure, each individual H_R bound and (4.3) have the
constant ||mu||_TV in place of C_mu,M and M=0.

This is a bound for Im_# on the completed analytic function.
It is not the numerical imaginary part of H_R(iT).
The real-rotation average is also why the bound remains valid
for arbitrary Herglotz azimuthal content, rather than just an
incident field already restricted to m=1.

## 5. The inner completed transfer has a strict smaller linear type

The inner term in (2.3) is treated as its exact completed
derivative-Legendre series. From the full Hankel bound,

    |tau_l|<=xi^(l+1) exp(b^2/(l+1))<=C xi^l,
    |j_l(a)|<=a^l/(2l+1)!!.

Use (3.6), (2l+1)!!>=2^l l!, and the complete polynomial
coefficient bound |P_l'(t)|<=l3^l(1+|t|)^l.
It follows that, with c=(3/2)a^2/b,

    |R I_a(t)|
       <=C sum_(l>=1)(1+l)^(M+1)[c(1+|t|)]^l/l!
       <=C_M(1+|t|)^(M+1) exp(c|t|).                  (5.1)

The last estimate follows by applying powers of x d/dx to e^x,
or by expressing l^q in falling factorials; the resulting
polynomial has fixed degree M+1. All degrees and finite
exceptions are included in the constant.

This c is strictly smaller than b: a<3pi/2 and b>2pi imply
a/b<3/4, and therefore c/b<(3/2)(3/4)^2=27/32<1.
The estimate is deliberately not advertised as a sharp type.
Its strict gap is all that is needed.

No output multiplier has been passed through a product.
No standing approximation nu_l has replaced Re tau_l.
Equation (5.1) bounds the exact operator that occurs in (2.3).

Combining (2.3), (2.5), (4.3) and (5.1) proves the necessary
physical-ray envelope

    |N(iT)| <= C (1+T)^M exp(bT)/sqrt(1+T^2)
             +C(1+T)^(M+1)exp(cT)
             +C exp(C sqrt(1+T)).                     (5.2)

The same holds at -iT and for Ev N(iT), where Ev F=(F(t)+F(-t))/2.
For T>=1 the strict-gap terms can be absorbed into the first
envelope by changing its constant:

    |Ev N(iT)|+|N(iT)|
                       <=C' (1+T)^(M-1) exp(bT).       (5.3)

For a finite measure M=0 this reads C' exp(bT)/(1+T).
Constants may depend on the particular distribution and the
smooth outgoing second coefficient. Nothing in (5.3) provides
a uniform constant over distributions of unbounded order.

Thus a proved sequence T_n tending to infinity for the ACTUAL
canonical defect with

    exp(-bT_n)|Ev N(iT_n)|

larger than every fixed power of T_n would exclude every
finite-order-distribution Herglotz second coefficient. A mere
positive linear exponential rate, N not in E2, or an open-sector
asymptotic is not enough. No such ray lower bound is proved or
assumed in this interface proof. The separate complete file
ACTUAL_HERGLOTZ_OBSTRUCTION.md applies the newly proved ray
lower bound and states the resulting actual nonexistence theorem.

## 6. An exact coefficient criterion for the isolated central block

The Herglotz restriction has a precise sequence version.
Choose L large enough that y_l(a)!=0 for l>=L; this follows
from the complete normalized y_l(a) tail. Define the real tail

    b_l^H=-n_l/[y_l(a)sigma_l], l>=L.                   (6.1)

Assume the l=1 resonance condition and smooth central data.
Then the isolated m=1 block has a finite-order-distribution
Herglotz second coefficient and a smooth outgoing correction
if and only if b_l^H is bounded by some polynomial in l.

For necessity, (2.6) gives
b_l^H=a_l-C_l/y_l(a). The first term is polynomial by (3.6).
The second is rapidly decreasing: C_l is rapid, and the
all-tail lower bound
|y_l(a)|>=(1/2)(2l-1)!!a^(-l-1) tends to infinity.
Thus b_l^H is polynomially bounded.

For sufficiency choose A_l=i b_l^H for l>=L and arbitrary
finite values, for instance zero, below L. This is the m=1
coefficient sequence of a finite-order distribution Herglotz
field: prescribe its harmonic distribution coefficients by
(3.5), namely sqrt(N_l)A_l/(4pi i^l), and set all other
azimuthal coefficients zero. These coefficients grow at most
polynomially; pairing them with the rapidly decreasing harmonic
coefficients of a smooth test function defines a distribution.
A weighted Cauchy-Schwarz estimate in a sufficiently high
Sobolev norm gives a finite-order bound (3.2).

For l>=L equation (2.6) now gives C_l=0. The imaginary trace
coefficient is -(q_a,l+j_l(a)a_l), which is rapidly decreasing.
All low degrees contribute finitely many coefficients; if a
low y_l(a) is zero no division was used there. The usual
outgoing spherical solution is therefore smooth. The central
phase equation defines real smooth h_R with smooth pole
behavior by the convergent P_l' quotient. This proves the
isolated-block criterion.

It is not a criterion for the whole paired system (1.5).
In particular no assertion that the other m pairs are solved
is hidden in this sufficiency direction. For finite measures,
polynomially bounded coefficients alone do not characterize
measures; only the necessary bounds (3.7),(5.3) are claimed.

## 7. Exact sharpness countertest: a genuine distribution Herglotz repair with non-E2 N

To show why the bT threshold cannot be omitted, consider the
explicit entire Helmholtz field

    v_*(x)=i(x_x+i x_y)exp(ix_z).                       (7.1)

The Helmholtz equation follows directly because the transverse
linear factor is harmonic and its gradient is perpendicular to
e_z. It is a real-direction Herglotz field of order one.
In local coordinates omega(u,v)=(u,v,sqrt(1-u^2-v^2)) near the
north pole, define

    <mu_*,phi>=(partial_u+i partial_v)
                                      (phi(omega(u,v)))|_(0,0).

Then <mu_*,exp(i omega.x)>=(i x_x-x_y)exp(ix_z)=v_*(x),
fixing the sign and normalization exactly.

Its complete m=1 quotient and imaginary analytic part are

    H_R^*(t)=iR exp(iRt), I_R^*(t)=R cos(Rt).            (7.2)

Now prescribe the explicitly NONCANONICAL test loads

    Q_R^*=-v_*(Rtheta), h_R^*=0.

The whole second-order boundary equations in (1.4), with the
prescribed test loads Q_R^*, are solved exactly by Z=v_* and
Z^s=0. No realization Q_R^*=f_R(W^+)' is asserted. These loads
are smooth, analytic, and have every shell
resonance compatibility; in particular their degree-one traces
vanish because j_1(a)=j_1(b)=0.

Their unmodified central defect is nevertheless

    N_*(t)=b cos(bt)-R[a cos(at)],                      (7.3)

and is even. Equation (5.1), now M=1, gives a strict smaller
type for its inner term. Therefore

    N_*(iT)=(b/2)exp(bT)[1+o(1)], T->infinity.           (7.4)

It is not E2 and has positive linear growth on the actual
imaginary ray, while its modified defect is exactly zero.

This is a sharp forcing/interface countertest, not the actual
canonical quadratic load and not an original obstacle pair.
It proves that using N not in E2, or even an exp(bT) imaginary
ray lower bound alone, as a Herglotz obstruction would be false.
A superpolynomial excess over exp(bT), as in the criterion
following (5.3), is the relevant comparison for arbitrary
finite-order distributions.

## 8. Every allowed smooth first velocity has the same necessary defect

The second incident coefficient changes no first-order equation.
For any smooth first solution with the same first incident
p-U_0, the complete all-mode kernel proof gives

    W^+=W_p+c i h_1(r)Psi,
    f_R=f_p,R+c y_1(R)/kappa_R, c real.

Its additive quadratic load differs from Q_p,R by

    c[f_p,R i h_1'(R)Psi
             +(y_1(R)/kappa_R)W_p'(R)]
       +c^2(y_1(R)/kappa_R)i h_1'(R)Psi.                (8.1)

The bracket has only m=0,2, and the last term is entirely
(l,m)=(1,1). Hence every imaginary central coefficient of
degree l>=2, and therefore the entire N in (1.2), is exactly
unchanged. The interpolation shift in (1.4) also has real
central coefficients and does not alter them.
The l=1 imaginary increment is c^2 y_1(R), which satisfies
the resonance relation automatically.

The complete kernel argument is not merely a canonical ansatz:
the m=0/2 homogeneous commutator is excluded by the actual
infinite first-order inverse; the signs
Im tau_0<0, Im tau_1=0, Im tau_l>0 for l>=2 and the real
pairing m<->2-m then exclude all remaining modes except
c i h_1 Psi. Its full proof, full certificate and analytic
tail are carrying sources. No historical PASS substitutes
for them.

Accordingly (2.3), (5.2)--(5.3), and the necessary direction
of (6.1) apply to arbitrary real smooth first velocities of
an actual two-jet far-field agreement path at this base,
provided its second incident coefficient v_2 itself belongs
to the specified distribution Herglotz class.

## 9. The incident-path topology restriction and exact scope

The assumption is on the second coefficient v_2, not merely
on each nonzero-parameter incident field separately.
It applies, for example, to the fixed polynomial path (1.3)
with such a v_2, or to a density path having a second derivative
in the strong distribution topology on S^2 and the stated
first jet. The Herglotz map is continuous into local smooth
field topology by testing its kernels and all x derivatives
on compact sets, so that distribution derivative supplies
a distribution Herglotz second field coefficient.

A path whose individual nonzero-parameter fields are Herglotz
but is only C^2 in local FIELD topology need not have a
distribution Herglotz second coefficient. No exclusion of
that larger class is claimed. In particular the constants
and distribution order in (3.2) may not be taken uniform
without an explicit hypothesis.

The existing open-sector actual contrast theorem has carrier
exp(bT cos(theta)) on t=T exp(i(pi/2+theta)), theta>0.
A real-direction Herglotz field on the associated complex
sphere has an exp(bT) envelope to leading linear order.
Consequently that sector theorem alone does not contradict
Herglotz mapping. This packet neither extrapolates it to
theta=0 nor assumes the two Stokes contributions do not cancel.
The independent real-ray calculation is a separate carrying proof,
used explicitly in ACTUAL_HERGLOTZ_OBSTRUCTION.md.

The result here is the exact modified full/central system,
all-degree Herglotz mapping bounds, a sharp finite-distribution
countertest, and a precise sequence criterion for the isolated
central block. It supplies a complete necessary obstruction
interface; by itself it does not prove that the actual canonical
second-order load violates it. The separate actual corollary
supplies that comparison using the complete new two-saddle proof.
There is no original fixed
coefficient-one plane uniqueness or counterexample conclusion.

No new numerical experiment, native call, Git/GitHub operation,
Goal/B action, installation, or recursive worker was performed.

```


# Complete accompanying file: PROOF.md

```text
# The full actual second-order contrast on the physical imaginary ray

Author: azimuthal_audit (Peirce), GPT-6 Astra/ultra. Continuation 009.
This is a new bounded calculation for the prescribed canonical two-sphere first-order solution. All carrying sources are complete mathematical proofs, not native-verifier verdicts. No frozen continuation-008 file is changed.

## 1. Exact assertion and carrying data

Normalize k=1. Let a<b be the first two positive roots of j1, and use the exact canonical first-order solution of COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. Retain the exact standing comparison, first-radiation correction, finite-index conventions, angular transforms, and complete actual load of ACTUAL_COMPLETED_CONTRAST.md. Those complete proofs are required dependencies of this theorem, with exact byte bindings in SOURCE_BINDING.json. Their previously proved strict-sector asymptotic is not used to infer a boundary value.

Put

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=j1'(R)=sin(R)/R=cos(R),
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2).

Here kappa_a<0<kappa_b, so B_*<0. All constants A_R,gamma_R,chi_R are positive. The operation # is f#(t)=conjugate(f(conjugate(t))), and Ev f=(f(t)+f(-t))/2.

The actual central defect, in the positive basis Psi P_l'(t), is

    N(t)=sum_(l>=2) n_l P_l'(t),
    n_l=Re(tau_l)q_(a,l)-q_(b,l),
    tau_l=h_l(b)/h_l(a).

Precisely, let W^(1)=p+V_p be the common canonical first total field for the additive plane direction, and set L_R=f_R partial_r W^(1) on r=R. Then

    q_(R,l)=Im { integral_(S^2) L_R conjugate(Psi P_l')dOmega
                                      /[4pi l(l+1)/(2l+1)] }.

These are the complete load coefficients of SECOND_ORDER_RANGE_AUDIT.md. In particular n_l is real and N#=N. For the interpolation direction W^(1)-U0, the change -kappa_R f_R Psi has zero imaginary coefficient in this formula, so it gives the same q_(R,l). The whole-field construction and complete first-radiation reduction give an entire N. This is the same N, with the same sign convention, as in the complete M46 contrast proof.

For T>0 set

    r=(b^3 T/4)^(1/3),
    w_+=r exp(i pi/3),  w_-=r exp(-i pi/3),
    Phi(r)=3sqrt(3)r/2+2pi/3,
    C_*=8 A_b gamma_b B_*/sqrt(3) != 0.

We prove the actual, full-series asymptotic

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
                        [cos(Phi(r))+O(1/r)].                 (1.1)

The remainder is additive: its absolute value before normalization is bounded by a fixed constant times r^4 exp(bT+3r/2), for every sufficiently large real T. No division by a cubic oscillatory factor occurs.

For n>=1 define

    r_n=4pi(n-1/3)/(3sqrt(3)),  T_n=4r_n^3/b^3.             (1.2)

Then Phi(r_n)=2pi n. Consequently, for all sufficiently large n,

    |Ev N(iT_n)| >= (|C_*|/2) r_n^5 exp(bT_n+3r_n/2).      (1.3)

Since N#=N, Ev N(iT)=Re N(iT), so the same lower bound holds for |N(iT_n)|. In particular neither of these values admits a bound C(1+T)^M exp(bT) for any fixed C,M along the whole positive imaginary ray. This is a statement about this auxiliary base and this full actual defect, not unrestricted obstacle uniqueness.

## 2. The complete load retained throughout

For clarity, the exact carrying reduction used here is recorded before any asymptotic operation. Let nu_l=y_l(b)/y_l(a) on the large tail, with the prescribed real finite extension, and let V(P_l')=nu_l P_l'. Pi removes l=1. With d_l=l(l-1)/[2(2l+1)] and p_l=(-i)^l, set

    e_l^0=nu_l-nu_(l-2), Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a), s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
              +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'',
    K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.

All finite coefficients are the actual carrying conventions, not a redefinition by these large-tail quotients. Let mu_l=y_l'/y_l and J_l^0=1/(R^2 y_l^2), again with the prescribed finite extensions. Superscripts 0 and 2 mean diagonal action in P_l and P_l'' respectively. Write

    D_R f=(mu_R)^0((1-t^2)f)-(1-t^2)(mu_R)^2 f,
    Q_R f=(J_R^0)^0((1-t^2)f)+(1-t^2)(J_R^0)^2 f,
    G_R=-sum (2l+1)i^l P_l/[R^2 y_l(R)],
    P_R=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].

The exact even first-radiation load is

    q_R^B=-Ev{-K_R^0 D_R(W_R^0)#
                +W_R^0 D_R(K_R^0)#
                +K_R^0 Q_R(K_R^0)#
                +K_R^0 P_R+W_R^0 G_R}/kappa_R.              (2.1)

The complete actual identity is

    Ev N=Pi(Vq_a^B-q_b^B)+E3
               +finite sums of Pi V(U_j E_j) and Pi(U_j E_j), (2.2)

where E_j are entire of order at most 1/7 and U_j are the explicit standing functions K_R^0,G_R,D_RK_R^0 and their # transforms, with possible fixed polynomial factors. The full carrying bootstrap proves Re s-s^0 in A5 and Im s-I in A7; expanding the exact quadratic load gives precisely (2.2). Products of a standing factor with E7 are retained, not classified as E7. Pure E3 terms and the output replacement error are handled separately. Throughout this proof V acts on each completed product appearing in (2.1) or (2.2).

## 3. Two-root endpoint expansion from exact compact integrals

We work in a fixed wedge around the physical ray, not by taking a limit in the earlier strict-sector theorem. Choose 0<eta<pi/4 and, when needed for short translations, a slightly larger eta still below pi/4. Write

    t=iT exp(i theta), |theta|<=eta,
    X=i chi^3 t/4=-(chi^3 T/4)exp(i theta),
    r_chi=(chi^3 T/4)^(1/3),
    w_+(t)=r_chi exp(i(pi+theta)/3),
    w_-(t)=r_chi exp(i(-pi+theta)/3),
    w_0(t)=-r_chi exp(i theta/3).

These are analytic branches on the wedge. Both Re w_+ and Re w_- are at least c r_chi; Re w_0 is at most -c r_chi. Define the positive envelope

    E_chi(t)=exp(3Re w_+(t))+exp(3Re w_-(t)).             (3.1)

On t=iT it equals 2exp(3r_chi/2). The two terms must both be retained.

Let

    F(X)=sum_(n>=0) X^n/[n!(1/2)_n(3/2)_n], D=X partial_X,
    A_F=1/(4sqrt(3)), a_m=-5/36+m(m-3)/6.

The exact compact beta identity is

    F(X)=(1/3) E sum_(j=+, -, 0) exp(3w_j (U_1U_2)^(1/3)),
    U_1~Beta(1/3,1/6), U_2~Beta(2/3,5/6).             (3.2)

The expectation is over independent real beta variables. This follows by their exact moments and the three-root exponential identity, and holds on the entire plane by locally uniform series. It is not an asymptotic choice of one exponential.

Apply complex Laplace expansion separately to the j=+ and j=- integrals. In either one Re w_j>=c|w_j|, uniformly on the enlarged wedge. With v_i=1-U_i and L=v_1+v_2, the exponent and density have the complete endpoint expansions

    3[(1-v_1)(1-v_2)]^(1/3)
       =3-L+(-v_1^2-v_2^2+v_1v_2)/3+O(L^3),
    (1-v_1)^(-2/3)(1-v_2)^(-1/3)
       =1+(2/3)v_1+(1/3)v_2+O(L^2).

On L<=epsilon_0 the absolute omitted integrand, after removing its leading exponential and beta powers, is bounded by

    C[L^2+|w_j|L^3+|w_j|^2L^4] exp(C|w_j|L^2).

Choose epsilon_0 so that this correction is dominated by half the damping from exp(-Re(w_j)L). Integrating on the full positive quadrant bounds the remainder by C exp(3Re w_j)|w_j|^-3. The complement L>epsilon_0 is exponentially smaller for that root, and extending the retained monomial integrals to the quadrant has the same property. The two density powers have exponents 1/6 and 5/6, summing to one. Their gamma integrals give A_F; the first density correction is 7/18, the exponent correction is -19/36, and their sum is -5/36. The third-root integral and all its fixed D derivatives are at most a fixed polynomial in r_chi because its exponential has nonpositive real part on the full compact domain.

The normalized remainder of each positive-root integral is analytic on a slightly larger wedge in its own root variable. Cauchy estimates on disks of radius proportional to |w_j| justify every fixed derivative of that individual remainder. Thus, for each fixed m>=0,

    D^m F(X)=A_F sum_(j=+, -) e^(3w_j) w_j^(m-1)
                      [1+a_m/w_j]
                +O(r_chi^(m-3) E_chi(t)).                (3.3)

The third-root polynomial bound is absorbed in this error. Formula (3.3) is additive even when the two main terms cancel. It is valid uniformly across the physical ray. It is proved directly from (3.2), not from the one-root sector formula.

## 4. Actual symbols, all angular tails, and two-root D/Q terms

We now use the complete coefficient identities in ACTUAL_BESSEL_SYMBOLS_v3.md, FIRST_ENDPOINT_COEFFICIENTS.md, and ANGULAR_SYMBOL_CLOSURE.md. They are identities and all-tail localized-symbol estimates, independently of any strict-sector asymptotic conclusion. A normalized ordinary Taylor symbol has, for every sufficiently small fixed delta>0, a finite signed Mellin measure on [delta,1], the stated atom and analytic endpoint density at one, and an actual O_delta(delta^n) coefficient error. Its geometric components below one are retained in that measure. The infinite lower Legendre powers and the complete D and Q triangular tails have already been summed in this exact symbol representation.

For completeness, this representation passes through (3.3) additively. For either positive root and x near one,

    3w_j(x^(1/3)-1)=-w_j(1-x)+O(|w_j|(1-x)^2).

Since Re w_j>=c r_chi, the same damped complex endpoint integral gives the endpoint-density contribution d/w_j with a remainder O(r_chi^-2) relative to that root's leading envelope. A measure separated from one has a strict cubic gap for both roots. The complete O_delta(delta^n) coefficient error has absolute bound polynomial times exp(3delta^(1/3)r_chi+o(r_chi)); choose delta small enough that 3delta^(1/3) is below the minimum of 3Re(w_j)/r_chi on the enlarged wedge. The representation is available for every such fixed delta, so this choice is valid. Finite angular polynomials are smaller still. No arbitrary small exponential type is being reclassified as a lower entire order.

The exact principal Taylor kernels are

    (W_R^0)# : -gamma_R A4(D)F(X_R),
        A4(n)=2n^4-(7/2)n^2+(3/2)n,
    Q_R(K_R^0)# : -2A_R B4(D)F(i z_R R^2 t/4),
        B4(n)=4n^4-4n^3-n^2+n,
    P_R : -(2D+1)F(iR^3t/4),
        z_a=beta, z_b=b.

The W symbol has atom one. At b its first density is d_b=-3b^2/4; the Q symbol has the same first density. Lower angular conversion changes the symbols only by terms with first four density jets zero. The Q downward tails start at proper inverse orders 3 and 7. The D double tail is also retained in its exact symbol: it has atom zero and first density 2/R. These facts are proven by the whole-symbol and whole-tail identities, not by assuming a general O(1/l) perturbation behaves as a Mellin symbol.

Set c_R=-gamma_R/(2sqrt(3)) and h_b=19/36+d_b. Equations (3.3) and the preceding finite measure integrals give

    (W_R^0)#(t)
       =c_R sum_(j=+, -) e^(3w_(R,j))[w_(R,j)^3+O(r_R^2)],
    D_R(W_R^0)#(t)
       =(2c_R/R) sum_(j=+, -) w_(R,j)^2 e^(3w_(R,j))
                                      +O(r_R E_(chi_R)(t)).       (4.1)

At b, the two finer expansions are

    (W_b^0)#=c_b^rad sum_j e^(3w_j)[w_j^3+h_b w_j^2]
                                      +O(r E_b),
    Q_b(K_b^0)#=c_b c_b^rad sum_j e^(3w_j)
                                 [w_j^3+(h_b-1)w_j^2]
                                      +O(r E_b),                 (4.2)
    c_b^rad=-gamma_b/(2sqrt(3)),
    c_b=4A_b/gamma_b=1/(A_b b^3)=2(1-xi^2)/(b xi^2).

The superscript rad here only distinguishes the negative radiation prefactor from the positive scalar c_b. The -1 in (4.2) is the exact coefficient of D^3 relative to D^4 in B4/A4. The matching density terms cancel. Consequently

    -Q_b(K_b^0)# + c_b(W_b^0)#
       =c_b c_b^rad sum_j w_j^2 e^(3w_j)+O(r E_b).       (4.3)

No ratio by W has been taken. The full outer plane-radiation term is O(E_b), up to a fixed polynomial term; it is three inverse root powers smaller than the W leading envelope. At a the Q cubic scale is a b^2<chi_a^3, and the plane-radiation scale is a^3<chi_a^3. On the physical ray these are strict cubic gaps, also after a fixed positive scaling. All these functions are globally entire of order at most 1/3 by their full factorial series.

## 5. Completed transfer with an additive envelope, allowing zeros

This is the new transfer interface needed on the tying-saddle ray. Let S_s(P_l')=s^(l+1)P_l', with s in a fixed compact subinterval of (0,1]. The exact pure-exponential kernel in COMPLETED_SECTOR_TRANSFER.md gives

    M_(s,t)(z)=S_s(e^(z dot))(t)/(s^2 e^(szt))
                =1+O(1/|t|)                            (5.1)

as a bounded analytic function on a fixed complex disk about each forward carrier -iz_0, z_0>0, uniformly on a slightly enlarged wedge about the positive imaginary ray. This use is legitimate at the physical ray: Re(zt)>=c|t| throughout that fixed disk and wedge. The exact compact beta kernel and its full endpoint error prove (5.1); its earlier proof did not exclude this ray. Its unconditional both-sign bound is

    |S_s(e^(z dot))(t)|
       <=C(1+|t|)^2 exp(max(0,Re(szt)))                  (5.2)

for z in a fixed compact set.

Let G be globally entire of some order sigma<1. Suppose on the enlarged wedge

    |G(z)|<=C E(z),
    E(z)=|z|^p[exp(3Re w_+(z))+exp(3Re w_-(z))],        (5.3)

where p is fixed and the roots have a fixed positive cubic scale. A finite sum of such envelopes is allowed. It is not assumed that G is nonzero. For a fixed circle |zeta|=r0, define the exact translated resolvent

    R_zeta G(z)=sum_(n>=0) G^(n)(z)/zeta^(n+1)
              =integral_(0 to infinity exp(-i arg zeta))
                                      e^(-zeta u)G(z+u)du.       (5.4)

Both formulas and their equality follow from the global sublinear bound and Cauchy estimates, exactly as in the full resolvent proof. The complete infinite ray is retained.

For |u|<=h|z| with a sufficiently small fixed h, the point z+u stays in the enlarged wedge. Each analytic cubic root satisfies |w_j(z+u)-w_j(z)|<=C|z|^-2/3|u|, and the power |z+u|^p/|z|^p is uniformly bounded. Thus

    E(z+u)<=C E(z) exp(C|z|^-2/3|u|).                   (5.5)

Integrating (5.5) against exp(-r0|u|) bounds the short part of (5.4) by C E(z), uniformly in the ray direction. For |u|>=h|z|, the global entire bound gives |G(z+u)|<=C exp(C'|u|^sigma). The envelope E(z) is bounded below by exp(-C''|z|^(1/3)) for large z (in fact it grows exponentially on the cubic scale). Since |u|>=h|z|, division by this lower bound costs only another sublinear exponential in |u|. The entire long tail, after multiplication by exp(-r0|u|), is therefore O(E(z)exp(-c|z|)). This proves

    |R_zeta G(z)|<=C E(z), |zeta|=r0.                   (5.6)

For an analytic multiplier m on a disk containing that circle, the exact contour action m(partial)G=(2pi i)^(-1) integral m(zeta)R_zeta G dzeta therefore satisfies

    |m(partial)G(z)|<=C ||m|| E(z).                    (5.7)

The entire Borel identity, with the pure kernel applied to the already completed product, gives exactly

    S_s[e^(z_0 dot)G](t)
       =s^2 e^(s z_0t) M_(s,t)(z_0+partial)G(st).

Using (5.1) and (5.7) with m=M-1 yields the additive theorem

    S_s[e^(z_0 dot)G](t)
       =s^2 e^(s z_0t)[G(st)+O(E(st)/|t|)].             (5.8)

This remains valid at every zero of G. Polynomial carrier factors are absorbed into G; they only change p. Uniformly bounded polynomial families are treated by the same estimates. Neither a one-root lower bound nor a zero-free logarithmic derivative is used.

## 6. Full standing and output Mellin integrals

The whole standing-symbol theorem gives, for each fixed small delta, a finite signed Mellin representation of K_R^0,G_R,D_R K_R^0 and their # transforms by polynomial carriers exp(+-izqt), delta<=q<=1, plus an entire remainder of exponential type at most delta z. On the wedge around iT the forward endpoint formulas, valid by ordinary complex Laplace damping, are

    K_R^0(t)=2i A_R z_R^3 t e^(-iz_Rt)[1+O(1/t)],
    (G_R)#(t)=-2it e^(-iRt)[1+O(1/t)],
    D_RK_R^0(t)=O(Kenv_R(t)/|t|),                      (6.1)
    Kenv_R(t)=(1+|t|)exp(Re(-iz_Rt)).

The opposite carrier evaluations have arbitrarily small linear type on this wedge, obtained from the full finite measure representation. Thus (6.1) itself has no tying cubic saddle.

Insert the exact standing Mellin integral into the input K_R^0 G before applying S_s. For q near one, (5.8) applies on a fixed carrier disk uniformly in q. The atom gives s^2 K_R^0(st)G(st) up to an additive O(Kenv_R(st)E(st)/|t|). The endpoint density is O(1/|t|) on that same envelope by the strict linear damping exp(-c|t|(1-q)). Support separated from one has a strict linear gap. The standing small-type remainder is represented by its Borel transform on a fixed circle of radius 2delta z; the complete both-sign sublinear estimate derived from (5.2) bounds its transferred product by polynomial times exp(2sdelta z|t|+C|t|^(1/3)). Choose delta sufficiently small. The contour norm is finite and the exact entire kernel justifies interchange. Hence

    S_s[K_R^0 G](t)
       =s^2 K_R^0(st)G(st)
                   +O(Kenv_R(st)E(st)/|t|),            (6.2)

with errors having a strict linear gap also allowed on the right. The same reasoning with the atom-zero standing symbol D_RK_R^0 gives its O(1/|t|) suppression after completed transfer.

The exact localized output identity is

    V f=S_xi f+integral_0^L e^y m(y)S_(xi exp(-y))f dy+R_L f,  (6.3)

where m is real entire on every finite interval and the coefficient multiplier of R_L is O_L((xi exp(-L))^l). For each fixed entire exponential-type completed input, L can be chosen so its R_L output has any prescribed sufficiently small linear type. This is the carrying full coefficient-to-entire estimate, not a formal Mellin inversion on (0,1]. Fix that L once.

Near y=0 the standing carrier in (6.2) is damped by exp(-c|t|y), whereas its envelope satisfies E(xi exp(-y)t)<=C E(xi t) exp(C|t|^(1/3)y). The entire bounded density e^y m(y) therefore has an integral O(Kenv_R(xi t)E(xi t)/|t|). For y separated from zero the linear gap is strict. Applying this to (6.3) yields

    V[K_R^0 G](t)=xi^2 K_R^0(xi t)G(xi t)
                    +O(Kenv_R(xi t)E(xi t)/|t|),      (6.4)

again permitting strict-linear-gap terms. The exact functions D_R(W_R^0)#, not a branch-valued surrogate W/w, are inserted for G. Their envelope is r_R^2 E_(chi_R), by (4.1). All other completed products are transferred using (5.8), (6.2), or their additive upper bounds. At no point is V moved through multiplication.

## 7. Every retained actual error and reflected product

For an arbitrary entire E7 function H and either carrier sign, the pure-kernel shrinking-Borel proof gives

    |S_s[e^(z_0 dot)H](t)|
       <=C(1+|t|)^M exp(max(0,Re(sz_0t))+C|t|^(1/7)).  (7.1)

This is an absolute whole-product bound, valid across the physical ray without zero-free hypotheses. Integrating over the exact standing finite Mellin measures, handling their small-type remainders by a fixed Borel circle, and then applying the full output identity (6.3), bounds every standing-times-E7 term in (2.2), at t=iT, by

    C(1+T)^M exp(bT+C T^(1/7))+C exp(cT), c<b.          (7.2)

All cutoffs are fixed after being chosen; no uniform bound as L tends to infinity is asserted. The pure E3 errors lack the positive linear carrier and are bounded by exp(C T^(1/3)), after changing constants. Pi changes a function by a finite polynomial. Each of these bounds is smaller than exp(bT+3r/2) times every fixed inverse power of r.

For the reflected terms in the exact Ev expansion, a backward standing factor has arbitrary small linear type on the wedge. Its partner is globally E3, so (5.2) and the full Borel argument give a strict linear gap before and after completed V. Finite-index polynomials satisfy the same bound. Thus no backward standing factor omitted in the next section has a hidden positive carrier b. Terms with a forward carrier but smaller cubic scale are kept until their scale is compared after compression by xi.

## 8. Actual inner and outer load on the tying ray

Each of K_R^0,W_R^0,G_R,P_R is phase preserving: f#(-t)=f(t). The real D and Q operators commute with # and parity. Expanding Ev in (2.1) exactly, the potentially forward-carrier terms are

    q_R^B(t)=(1/(2kappa_R)){
        K_R^0 D_R(W_R^0)# -(W_R^0)# D_R K_R^0
        -K_R^0 Q_R(K_R^0)# -K_R^0 P_R
        -(W_R^0)#(G_R)# } + backward-standing terms.    (8.1)

This retains the factor 1/2. The last term comes from reflecting the original W_R^0 G_R term, not from replacing # by a pointwise imaginary part. Section 7 controls the complete backward remainder.

At a, the first product in (8.1) is dominant in envelope. The D K product is suppressed by T^-1. The Q and P products have cubic scales a b^2 and a^3, respectively, both strictly smaller than chi_a^3. The G product has linear carrier a<beta. Apply (6.4) to the exact entire D_a(W_a^0)# factor. Since chi_a^3 xi=b^3, its two compressed root variables are exactly w_+,w_- at t=iT. Define

    S2(t)=w_+(t)^2e^(3w_+(t))+w_-(t)^2e^(3w_-(t)).

Equations (4.1), (6.1), and (6.4) give

    Vq_a^B(iT)=xi^2 K_a^0(xi iT)
                       [c_a/(kappa_a a)] S2(iT)
                   +O(T exp(bT) r E_b(iT)).             (8.2)

For example the Q cubic scale after compression is a^2 b<b^3, and the P scale is a^4/b<b^3. The G term retains a strict linear gap after compression. These comparisons justify absorbing every other term into the displayed additive error, regardless of zeros in S2.

At b, write c_b^rad=-gamma_b/(2sqrt(3)). From (6.1),

    (G_b)#=-c_b K_b^0+O(Kenv_b/T).

Combine this identity with (4.1)--(4.3) in the full bracket (8.1). The outer Q and G leading terms cancel, separately for both root contributions; their matching first density leaves exactly the term in (4.3). The remaining leading coefficient is

    (1/(2kappa_b)) c_b^rad (2/b+c_b)
       = c_b^rad/(kappa_b b xi^2).

The D K product is O(Kenv_b r^3 E_b/T)=O(Kenv_b E_b), and P_b has that same or smaller size. Both are below the stated O(Kenv_b r E_b) error. Hence

    q_b^B(iT)=K_b^0(iT)
                      [c_b^rad/(kappa_b b xi^2)] S2(iT)
                   +O(T exp(bT) r E_b(iT)).             (8.3)

This calculation uses the full first correction of Q, not only its leading constant. It is valid when either the W leading sum or S2 vanishes.

## 9. Two-radius subtraction and explicit real oscillation

The forward standing endpoint formulas give

    K_a^0(xi t)=xi^-3 K_b^0(t)+O(Kenv_b(t)/|t|),
    c_a=xi^-3 c_b^rad.

Substitute these into (8.2) and subtract (8.3). Include every error from (2.2) by Section 7. The result is the additive two-root identity

    Ev N(iT)=c_b^rad B_* K_b^0(iT) S2(iT)
                    +O(T exp(bT) r E_b(iT)).           (9.1)

At the physical ray,

    K_b^0(iT)=-2A_b b^3 T exp(bT)[1+O(1/T)]
             =-8A_b r^3 exp(bT)[1+O(r^-3)],
    S2(iT)=2r^2 exp(3r/2)
                           cos(3sqrt(3)r/2+2pi/3),
    E_b(iT)=2exp(3r/2).

Using c_b^rad=-gamma_b/(2sqrt(3)) in (9.1) proves (1.1), with error O(r^4 exp(bT+3r/2)). The numerical-looking phase 2pi/3 is the exact phase of w_+^2, and the prefactor contains both tying roots, the Ev factor 1/2, and the completed output factor xi^2. No fitted phase or truncated spectrum is involved.

The roots a and b lie respectively in (pi,3pi/2) and (2pi,5pi/2), so B_* is strictly negative by its displayed definition. This proves C_* is nonzero without an interval numerical approximation. Substitution of (1.2) gives cos(Phi(r_n))=1 exactly. The O(1/r_n) error is less than 1/2 for all sufficiently large n, yielding (1.3). The extra exp(3r_n/2) dominates every fixed power of T_n.

## 10. What fails, and the exact conclusion boundary

The earlier one-root relative theorem cannot simply be evaluated at this ray. Both roots have equal exponential modulus and both enter (9.1). Indeed the same direct calculation gives

    (W_b^0)#(iT)=(gamma_b/sqrt(3))r^3 exp(3r/2)
                 [cos(3sqrt(3)r/2)+O(1/r)].

This is real because of the exact phase-preserving symmetry. Its signs alternate on two explicit interlacing sequences where the displayed cosine is +1 and -1. Continuity forces infinitely many zeros on the physical ray. Thus an eventual zero-free/logarithmic-derivative hypothesis for this function on a sector containing the ray is false. The new additive resolvent is necessary, not a cosmetic change. The same sign argument applied to (1.1) gives infinitely many zeros of Ev N(iT), so this proof does not assert a comparable lower bound for every large T. The explicit subsequence is essential.

For comparison, a finite-order distribution g on real S^2 defines a Herglotz wave v(z)=<g(omega),exp(i omega dot z)>. By the defining finite-order seminorm bound on a compact smooth manifold, angular derivatives of the exponential give

    |v(z)|<=C(1+||z||)^M exp(|Im z|).

For the complex quadric point theta_T=(sqrt(1+T^2),0,iT), one has theta_T dot theta_T=1 and |Im(b theta_T)|=bT. Thus the physical Herglotz envelope there is a fixed polynomial times exp(bT). This elementary comparison by itself is not the incident-to-defect equation. That modified second-order equation and its exact angular projections are being derived independently; their full proof must be included before concluding nonexistence of a Herglotz correction. The present theorem supplies the full actual N lower bound needed for that comparison.

No exact equal-data physical family is constructed or excluded for arbitrary entire incidence by this theorem. There is no continuation to parameter one and no resolution of the original coefficient-one single-plane uniqueness Goal. No new native request, numerical experiment, installation, Git/GitHub, Goal/B action, or publication was performed by this author.

```


# Complete accompanying file: proof.md

```text
# Actual completed second-order contrast at the two-sphere base

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Candidate assembled from the complete first-order solution and complete
first-radiation reduction, with the new angular-symbol, ideal-sector,
and completed-transfer proofs. No verifier verdict is a premise.
The final theorem is for this prescribed first-order solution at this
two-sphere base; it is not unrestricted sound-soft uniqueness.

## 1. Exact data and the assertion

Set k=1. Let a<b be the first two positive zeros of j_1, let

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=sin(R)/R=cos(R), R=a,b.                       (1.1)

Use precisely the complete bounded first-order solution of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, its standing comparison and
the explicit first radiation of FIRST_BORN_ACTUAL_REDUCTION.md.
Write f#(t)=conjugate(f(conjugate(t))) and Ev f=(f(t)+f(-t))/2.
The real completed output V acts after expansion in P_l':

    V(P_l')=nu_l P_l', nu_l=y_l(b)/y_l(a), l>=1,          (1.2)

with the prescribed finite real extension at any exceptional index.
Pi removes the l=1 component. The actual second-order defect N is
the one in SECOND_ORDER_RANGE_AUDIT.md. Its complete first-radiation
reduction is reproduced in Section 2, so (1.2) never acts separately
on two factors of a product.

Fix any compact angular interval 0<theta_1<=theta<=theta_2<pi/2,
and choose a slightly larger interval still inside (0,pi/2) for
holomorphic error estimates. Put

    t=T exp(i(pi/2+theta)),
    w=(i b^3t/4)^(1/3), arg(i b^3t/4)=-pi+theta.        (1.3)

The assertion is the uniform actual asymptotic

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w
              *{ B_*+O(1/w) },
    B_* =1/(kappa_a a xi^4)-1/(kappa_b b xi^2) < 0.      (1.4)

Here K_R^0 is the exact standing boundary function, and W_R^0 is the
entire function given by the exact first-radiation formula, not a
finite approximation or an allowed perturbation model. In particular

    K_b^0(t)=2i A_b b^3t exp(-ibt)[1+O(1/t)],
    (W_b^0)#(t)=-(gamma_b/(2sqrt(3))) w^3 exp(3w)
                                                   [1+O(1/w)]. (1.5)

Consequently N is not in E2, where E2 means an entire function bounded
globally by C exp(A(1+|t|)^(1/2)). The necessary central second-order
outgoing range condition at this base therefore fails for this exact
first-order plane direction. The conversion of this failure into any
statement about nonlinear families must retain the hypotheses of the
complete range theorem; no arbitrary shape family or obstacle pair is
classified by (1.4).

## 2. The complete actual load and its retained errors

The exact quantities in the first-radiation formula, in the large tail,
are

    d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l,
    e_l^0=nu_l-nu_(l-2), Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a), s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
              +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'', K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.                       (2.1)

All actual finite conventions are retained. The full first-order
linear equation proves Re s-s^0 in A5 and Im s-I in A7, where Ar
means a bound CA^l/(l!)^r. This is the complete bootstrap using the
real and imaginary equations, not a finite inverse estimate. Its
entire version is F_R-K_R^0 in E5 and W_R-W_R^0 in E7.

Let mu_(R,l)=y_l'(R)/y_l(R), J_(R,l)^0=1/[R^2y_l(R)^2] in the large
tail, with the fixed finite real conventions. Superscripts 0 and 2
mean diagonal action in P_l and P_l'' respectively. Define

    D_R^0 f=(mu_R)^0((1-t^2)f)-(1-t^2)(mu_R)^2 f,
    Q_R^0 f=(J_R^0)^0((1-t^2)f)+(1-t^2)(J_R^0)^2 f,
    G_R^0=-sum (2l+1)i^l P_l/[R^2 y_l(R)],
    W_R^(p,0)=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].  (2.2)

The explicit even first radiation load is exactly

    q_R^B=-Ev{ -K_R^0 D_R^0(W_R^0)#
                 +W_R^0 D_R^0(K_R^0)#
                 +K_R^0 Q_R^0(K_R^0)#
                 +K_R^0 W_R^(p,0)+W_R^0 G_R^0 }/kappa_R. (2.3)

The full actual equation, not just its comparison, is

    Ev N=Pi(V q_a^B-q_b^B)+E3
               +finite sums of Pi V(U_j E_j) and Pi(U_j E_j), (2.4)

where each E_j is E7. The U_j are the explicit standing functions
K_R^0, G_R^0, D_R^0 K_R^0 and their # transforms, with possible fixed
polynomial factors. To check completeness, expand the exact even load

    -Ev{-F D W#+W D F#+F Q F#+W Q W#+F W^p+W F^p}/kappa.

An E5 real error times E3 is E3. An E7 radiation error times a standing
factor is retained in (2.4). The exact coefficient differences
C-mu in A4 and J-J^0 in A6 send the relevant radiation/standing inputs
to E7 when they must multiply a standing factor; the remaining products
are E3. The plane errors F^p-G^0 in E5 and W^p-W^(p,0) in E7 have the
same two possibilities. The term W Q W# is E3. These are all terms of
the finite substitution, which establishes the error list in (2.4).
The pure output replacement error is E5 and is included in E3.

## 3. Actual angular symbols and their sector consequences

The complete ANGULAR_SYMBOL_CLOSURE.md proves all the following
statements from the exact Bessel-symbol formulas and the finite
Legendre identities, including normally convergent infinite angular
tails and the O(exp(-Ln)) integer remainder for every fixed L.

First, every standing U_j in (2.4) has, for every sufficiently small
delta>0, an exact finite signed Mellin representation by polynomial
carriers P_q(t)exp(+-izqt), delta<=q<=1, with z<=beta at a and z<=b
at b, plus an entire error of exponential type at most delta z. The
endpoint atom of K_R^0 has mass 1 in its normalized ordinary Taylor
symbol. Thus on (1.3)

    K_R^0=2i A_R z_R^3t exp(-iz_Rt)[1+O(1/t)],
    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)],
    D_R^0 K_R^0/K_R^0=O(1/t),                            (3.1)

where z_a=beta, z_b=b. Their opposite-carrier evaluations have
arbitrarily small linear exponential type on this sector. These are
finite-integral conclusions, not inferences from a bare O(1/l) tail.

Second, the entire functions (W_R^0)# and their D transforms have
global order at most 1/3, and satisfy on a slightly larger sector

    (W_R^0)#=-(gamma_R/(2sqrt(3))) w_R^3 exp(3w_R)
                                                      [1+O(1/w_R)],
    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (3.2)

where w_R=(i chi_R^3 t/4)^(1/3) on the branch in (1.3). These
functions, and the nonzero transforms in (3.2), are zero-free for
large t there and have logarithmic derivatives O(|t|^-2/3).

Third, at the outer sphere the full Q and plane-radiation functions
obey

    Q_b^0(K_b^0)#/(W_b^0)#
              =(4A_b/gamma_b)[1-1/w+O(w^-2)],
    W_b^(p,0)/(W_b^0)#=O(w^-3).                         (3.3)

The Q function at a has cubic scale a b^2, strictly below chi_a^3;
the plane-radiation function there has cubic scale a^3. These functions
also have the actual uniform one-root estimates and their global
order-1/3 bounds.

The first correction in (3.3) is load-bearing. Its proof uses the
principal Taylor polynomials

    A4(n)=2n^4-7n^2/2+3n/2,
    B4(n)=4n^4-4n^3-n^2+n

for W# and Q(K^0)#, and the actual matching first endpoint densities
-3b^2/4. The two downwards Q tails first enter at inverse orders 3
and 7; the lower angular conversion enters at order 5. The D double
tail cannot change its first density 2/R. The complete ideal-sector
proof then gives D^3F/D^4F=1/w+O(w^-2) and the uniform Mellin endpoint
integrations. This identifies (3.3) with a total O(w^-2) error rather
than guessing it by a formal saddle substitution.

## 4. The completed output and standing-times-E7 errors

We give the exact use of output transfer. For every L>0 the localized
Volterra identity is

    V f=S_xi f+integral_0^L e^y m(y)S_(xi exp(-y))f dy+R_L f,
    S_s(P_l')=s^(l+1)P_l',                              (4.1)

where m is real entire on finite intervals and the coefficient
multiplier of R_L is bounded by C_L(xi exp(-L))^l. For every fixed
entire exponential-type input, choosing L sufficiently large bounds
R_L f by C_epsilon exp(epsilon|t|). This fact follows from the complete
angular projection estimate, not from uniform boundedness of m as
L tends to infinity. L is fixed once chosen.

The complete sector-transfer theorem proves, uniformly for s in the
fixed interval [xi exp(-L),xi] and for a fixed small complex disk about
the positive carrier w0=-izq,

    S_s[e^(w0 t)H(t)]
        =s^2 e^(s w0 t)H(st)[1+O(1/t)],                 (4.2)

whenever H is entire of global order below one and has the larger-
sector zero-free/logarithmic-derivative properties in (3.2). Its proof
uses the whole exact pure-exponential analytic multiplier and its
translated resolvent. A polynomial carrier factor can be absorbed into
H; its finitely many zeros are outside the large sector, and its
logarithmic derivative adds only O(1/t). Estimates are uniform for the
linear polynomials arising from a compact q interval near 1.

For K_R^0 H, insert the exact standing Mellin representation from
Section 3 before using (4.2). A fixed neighborhood of q=1 supplies the
atom and its endpoint density; all parameters are compact. The density
part is smaller by O(1/t), as is the complete multiplier remainder.
Support separated from 1 has a strict linear exponential gap. The
standing small-type remainder is handled without assigning it a
directional carrier: its Borel transform is analytic outside its
exponential-type disk, so represent it on a fixed circle of radius
2 delta z. The absolute completed bound (4.5), with E3 in place of
E7, applies to each pure exponential on that circle and bounds its
S_s output by a polynomial times exp(2s delta z |t|+C|t|^(1/3)).
This is negligible after choosing delta small relative to the forward
carrier. The fixed contour has finite norm and all interchanges follow
from the exact entire pure kernel. It follows that

    S_s[K_R^0 H](t)=s^2 K_R^0(st)H(st)[1+O(1/t)]        (4.3)

uniformly on this interval. The same argument gives the proper
O(1/t) suppression for D_R^0K_R^0 in place of K_R^0, and an upper
bound with the stated linear carrier and the actual cubic scale for
the other functions in Section 3.

In (4.1), the integral y>=eta>0 is smaller than the y=0 main term by
a strict linear exponential gap. For 0<=y<=eta, the logarithmic
derivatives in (3.2) give the ratio bound

    |H(xi exp(-y)t)/H(xi t)| <= C exp(C y |t|^(1/3)).

The corresponding standing carrier ratio is at most
C exp(-c y|t|), with a bounded polynomial ratio. Since m is bounded
on this finite interval, its whole integral is O(1/|t|) relative to
the main term. Consequently (4.3) implies the completed V statement

    V[K_R^0 H](t)=xi^2 K_R^0(xi t)H(xi t)[1+O(1/t)].    (4.4)

No factor in the input has been transferred separately in this proof.

Here are also the bounds for every retained error in (2.4). The
complete pure kernel and shrinking Borel contour give, for arbitrary
H in E7 and for either carrier sign,

    |S_s[e^(w0 t)H(t)]|
       <=C(1+|t|)^M exp(max(0,Re(sw0t))+C|t|^(1/7)).    (4.5)

This estimate needs no zero-free assertion for H. Integrate it over
the actual standing finite Mellin measures, and choose their small-
type remainders below half the positive linear carrier in (1.3).
Then use (4.1), choosing its fixed L large enough for the same purpose.
At the outer scale, all retained terms in (2.4) are bounded by

    C(1+T)^M exp(b T cos(theta)+C T^(1/7))
                  +C exp(c T), c<b cos(theta_2).        (4.6)

Constants are uniform for theta in its fixed compact interval. This
is exponentially smaller on the cubic scale than (1.4), since
Re w is bounded below by a positive multiple of T^(1/3).
The pure E3 terms have no positive linear carrier and are smaller
still. Pi changes the result only by a finite polynomial.

## 5. The full even-load contrast at each sphere

Each of K^0,W^0,G^0 and W^(p,0) is phase preserving in the sense
f#(-t)=f(t). All real operators D,Q commute with # and parity.
Expand Ev in (2.3) explicitly. On the sector (1.3), all terms with
a backward standing carrier are smaller by a strict linear gap.
The complete terms that can have the forward standing carrier are
therefore

    q_R^B(t)=1/(2kappa_R) {
         K_R^0 D_R^0(W_R^0)# -(W_R^0)# D_R^0K_R^0
         -K_R^0 Q_R^0(K_R^0)# -K_R^0 W_R^(p,0)
         -(W_R^0)#(G_R^0)# } +smaller terms.             (5.1)

The factor 1/2 is from Ev and is retained throughout. For example
the forward plane term in (5.1) comes from the value at -t of W G;
it is not obtained by replacing Im_# with a pointwise imaginary part.
The smaller terms in (5.1) are controlled by the both-sign version
of (4.5) with the global E3 functions, hence have no competing positive
linear carrier. The same conclusion holds after their completed V.

At a, the first term in (5.1) is dominant. Its D factor gives
2/(a w_a). The second term is relatively O(1/t). The Q and
plane-radiation terms have the smaller cubic scales a b^2 and a^3,
respectively. The plane term has linear exponent a<beta. Thus

    q_a^B(t)=K_a^0(t)(W_a^0)#(t)/(kappa_a a w_a)
                                                   [1+O(1/w_a)]. (5.2)

For transferring (5.2), use the exact first term
K_a^0 D_a^0(W_a^0)#/(2kappa_a), whose second factor is entire and
has the hypotheses of (4.4); do not apply an entire-function theorem
directly to the branch-valued approximation (W_a^0)#/w_a. Every other
term has the strict linear/cubic gap or O(1/t) suppression just
described, preserved by (4.2)--(4.5). It follows that

    V q_a^B(t)=xi^2 K_a^0(xi t)(W_a^0)#(xi t)
                         /(kappa_a a w) [1+O(1/w)].     (5.3)

At b, Q and the plane have the same leading size. Precisely

    c_b=4A_b/gamma_b=1/(A_b b^3)
                      =2(1-xi^2)/(b xi^2),
    (G_b^0)#/K_b^0=-c_b[1+O(1/t)].                    (5.4)

The leading Q and plane constants in (5.1) therefore cancel. Retain
the next term of (3.3), not only its leading value. Equations
(3.1)--(3.3) give the complete bracket in (5.1), divided by
K_b^0(W_b^0)#, as

    2/(bw)-O(1/t)-c_b(1-1/w+O(w^-2))
                       -O(w^-3)+c_b(1+O(1/t))
       =(2/b+c_b)/w+O(w^-2)
       =2/(b xi^2 w)+O(w^-2).                         (5.5)

All potential same-scale terms of (2.3) occur in (5.5). Hence

    q_b^B(t)=K_b^0(t)(W_b^0)#(t)/(kappa_b b xi^2 w)
                                                   [1+O(1/w)]. (5.6)

## 6. Completion of the actual two-radius calculation

The ordinary endpoint formulas give

    K_b^0(t)=xi^3 K_a^0(xi t)[1+O(1/t)],
    (W_b^0)#(t)=xi^3(W_a^0)#(xi t)[1+O(1/w)].          (6.1)

For the first identity use A_b=xi A_a, beta=b/xi, and the extra
factor xi t in (3.1). For the second, the exact ideal kernels have
gamma_b=xi^3 gamma_a and chi_a^3 xi=chi_b^3. The actual endpoint
atoms are both 1; their possibly different first densities affect
only the displayed O(1/w) relative error.

Insert (6.1) in (5.3), subtract (5.6), and use the full error bound
(4.6) in (2.4). The result is exactly (1.4). The signs in its constant
are fixed: the first j_1 root is in (pi,3pi/2), where cos(a)<0, and
the second is in (2pi,5pi/2), where cos(b)>0. The equation tan R=R
and monotonicity on these intervals identify these roots, so
kappa_a<0<kappa_b. Each term in B_* is strictly negative.

Finally (1.5) and (1.4) imply

    log|Ev N(t)|=b T cos(theta)+3Re w+O(log T)          (6.2)

uniformly on the fixed sector. Its positive linear term is incompatible
with the E2 bound. Since Ev preserves E2, N itself is not E2. This
finishes the asserted actual comparison, once the accompanying complete
ideal-sector and completed-transfer lemmas are included as carrying
proofs. It does not claim that a failure of this particular smooth
second-order continuation proves the original uniqueness Goal.

## 7. Dependency and audit boundary

The carrying inputs are the complete first-order M33 construction;
SECOND_ORDER_RANGE_AUDIT.md and its actual N definition;
TRIPLE_FACTORIAL_DECOMPOSITION.md; the complete localized output
representation; FIRST_BORN_ACTUAL_REDUCTION.md with its A5/A7 proof;
ACTUAL_BESSEL_SYMBOLS_v3.md and FIRST_ENDPOINT_COEFFICIENTS.md;
the new ANGULAR_SYMBOL_CLOSURE.md; the new complete ideal cubic-sector
proof; and COMPLETED_SECTOR_TRANSFER.md. A final source/hash manifest
will bind their exact bytes before this candidate is frozen. No
historical PASS is substituted for any of these proofs.

The original working file remains as the record of the failed
outer-plane dominance guess and the initially unproved next-order
calculation. Exact finite Fraction checks accompany the new angular
proof, but certify only the stated algebraic identities, not its
analytic all-tail conclusions. No numerical finite coefficient growth
is used to prove (1.4) or the failure of E2.


# Complete accompanying file: ANGULAR_SYMBOL_CLOSURE.md

```text
# Full angular conversion of the actual first-radiation load

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New mathematical work; no frozen source is modified. The local-symbol
statements below are proved here. Their sector consequences explicitly
use the separate complete ideal-Watson and completed-transfer proofs.
No verifier verdict is a premise. This is an auxiliary calculation for
the prescribed M33 first-order solution, not the unrestricted physical
obstacle-uniqueness theorem.

## 1. Definitions and the precise symbol algebra

Write D_l=(2l-1)!!, d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l. A symbol in M
has, for every L>0, the representation

    h_n=c+integral_0^L rho(y)exp(-ny)dy+O_L(exp(-Ln)),            (1.1)

where the same real-entire rho works for every L. S is the finite sum
of r^n M symbols, 0<r<=1. The full Bessel-symbol proof proves the closure
under products, fixed shifts, and inverses of M symbols with nonzero
limit by actual finite-interval convolution and Volterra inversion.
Only those operations, and the normally convergent sums established
below, are used. A rational function bounded at infinity is in M;
1/(n+c) has density exp(-cy). If a proper rational function is O(n^-m),
its density has zero derivatives of orders 0 through m-2 at zero.
This follows either by its exact Laplace integral or partial fractions.

All formulas concern sufficiently large n. Finite exceptional indices
are assigned their prescribed actual values. A finite alteration of
an angular expansion contributes an angular polynomial, retained in
every entire function below. In particular no small-index Bessel zero
is divided out.

For the actual standing coefficients, at each R=a,b put

    f_l=f_l^id H_l,  f_l^id=A z^l/D_(l-1),  H in S, H_l -> 1,
    (A,z)=(C,b^2/a) at a, and (C xi,b) at b.                  (1.2)

Here xi=a/b and C=xi/[2b^2(1-xi^2)]. The full real Bessel-symbol formulas
give (1.2), including its geometric terms. Also

    J_l^0=R^(2l) U_l(R)^(-2)/D_l^2,
    mu_l=-(l+1)/R+M_l,  M_l=(partial_R U_l(R))/U_l(R) in M.   (1.3)

The local density defining U is entire jointly in y and R on compact
positive-R sets; differentiating its displayed convergent series and
the complete beta-tail bounds proves (1.3). Thus the limiting constant
of M is zero. Shifting M by any two fixed indices preserves its first
density value. The difference M_(n+j)-M_(n+k) therefore has density
zero at y=0. We will also use the uniform shifted density e^(-jy)rho(y).

The actual radiation coefficients are

    w_l=g_l h_l,  g_l=gamma d_(l-2) chi^(3(l-2))
                           /[D_(l-3)D_(l-2)D_(l-1)],       (1.4)

where h in S, h_l -> 1. At a, chi^3=b^4/a and
gamma=2bC/(1-xi^2); at b, chi^3=b^3 and gamma_b=xi^3 gamma_a.
The exact first density of h_b is -3b^2/4. The exact first density
of U_l(b)^(-2) H_l at the outer sphere is also -3b^2/4. These two
equalities are proved by the eight-row density calculation in
FIRST_ENDPOINT_COEFFICIENTS.md, rather than inferred from an allowed
O(1/l) perturbation.

## 2. A summation fact with the entire remainder

We will form infinite sums of shifted S symbols multiplied by proper
rational functions. Here are the bounds justifying every such sum used
below, including its exponentially small integer error.

A product of m factors 1/(n+c_j), with real c_j>=-1 and |c_j|<=C(r+1),
has an inverse-Laplace density bounded on |y|<=L by

    exp(C(r+1)L) L^(m-1)/(m-1)!,                           (2.1)

and on y>=0 by exp(y)y^(m-1)/(m-1)!. Indeed each density is exp(-c_j y),
and convolution along the segment from 0 to y has simplex volume
|y|^(m-1)/(m-1)!; along that segment the sum of the absolute lengths is
|y|. This is why the exponent in (2.1) is O(rL), not O(r^2 L).
The bounded rational prefactors below are products of a fixed number
of expressions 1+O(r)/(n+c), with c>=-1. Their atoms and density norms
introduce only a fixed polynomial in r and an exp(C(r+1)L) factor.
Shifting a fixed S symbol by 2r multiplies its density by exp(-2ry)
and its atom by a number at most one for every positive geometric
summand. The bounds on complex disks again cost exp(2rL); on the real
interval they cost no such exponential.

Consequently a series with r-th rational density of degree m>=r,
coefficient at most K^r/r!, and the bounds just stated converges
normally on every complex y disk. The same is true without 1/r!
when m>=2r. Polynomial multiplicities in r do not matter. The sums
are real entire. If all summands are proper of order at least m0,
their summed density has zero derivatives through m0-2.

For completeness, these conclusions also preserve the O(exp(-Ln))
error in (1.1), not just a formal density. Fix L and take n>=N>2.
On the positive line each m-fold rational kernel has integral against
exp(-Ny) at most (N-1)^(-m). Its part y>=L against exp(-ny) is at most

    exp(NL) exp(-nL) (N-1)^(-m).                          (2.2)

The same estimate, with a fixed polynomial in r, holds for the stated
rational prefactors. In multiplying by a shifted S symbol, use its
actual representation on [0,L]. The error is at most
C_L exp(-Ln)exp(-2rL) times the bounded rational coefficient; the
convolution part crossing total length L is bounded by (2.2) times
the bounded density on [0,L]. Finite geometric summands are handled
separately. Choose N large enough that K/(N-1)^2<1 whenever the
1/r! is absent. Summing all these absolute errors gives C_L exp(-Ln).
The compact-disk density sums agree for all L, so this proves the full
local representation. The same argument covers a second index s<=r,
provided the remaining denominator count is at least 2r and the number
and prefactor norms of the s-summands are polynomial times K^r.

## 3. Exact conversion from Legendre to ordinary Taylor coefficients

The finite Legendre formula gives, for n,r>=0,

    [t^n]P_(n+2+2r)'' / [t^n]P_(n+2)''
                 =(-1)^r (n+5/2)_r/r!,
    [t^n]P_(n+2r) / [t^n]P_n
                 =(-1)^r (n+1/2)_r/r!,
    [t^n]P_(n+2)'' / [t^n]P_n=(2n+1)(2n+3).              (3.1)

The phases p_(n+2r)/p_n or i^(n+2r)/i^n supply a second (-1)^r.
Thus the lower angular terms have the nonalternating conversion factors
in (3.1), while any alternating sign in a radial tail below is retained.

For (1.4), write n=l-2. Its exact shifted ideal ratio is

    g_(n+2+2r)/g_(n+2)
       =(chi^6/64)^r (d_(n+2r)/d_n)
         /[(n-1/2)_(2r)(n+1/2)_(2r)(n+3/2)_(2r)].       (3.2)

The ratio of d's is exactly

    (1+2r/n)(1+2r/(n-1))(1-2r/(n+2r+1/2)).              (3.3)

In multiplying (3.2) by (n+5/2)_r/r!, cancel the numerator with
(n+3/2)_(2r). For r>=1 the remaining denominator has 5r linear
factors, namely the first two Pochhammers in (3.2), the factor
n+3/2, and (n+r+5/2)_(r-1). Section 2 applies. Hence the exact ordinary
Taylor symbol for W# differs from h_(n+2) by an S symbol whose density
vanishes to order four at zero. In particular that angular correction
is O(n^-5), with a complete local Mellin representation and full
geometric error, not an arbitrary O(n^-5) sequence.

For the A1 standing series (1.2), the corresponding exact factor is

    (z^2/4)^r (n+5/2)_r/[r!(n+3/2)_(2r)].               (3.4)

After the same cancellation there are r denominator factors. Section 2
applies with its 1/r!, proving that the exact ordinary Taylor symbol
is in S with atom 1. Its principal Taylor function is

    -A z^2 [2(-izt)+3] exp(-izt).                       (3.5)

Equivalently the exact standing function is, for every sufficiently
small fixed delta>0, a finite signed Mellin integral of polynomial
carriers of the form P_q(t)exp(-izqt), delta<=q<=1, plus an entire
error bounded by C_delta(1+|t|)^M exp(z delta |t|). The atom at q=1
in the coefficient symbol has mass 1, and the remaining endpoint
density is analytic. Equation (3.5) therefore gives

    K_R^0(t)=2i A z^3 t exp(-izt)[1+O(1/t)]             (3.6)

uniformly in every closed sector with Re(-izt)>=c|t|. This is the
ordinary complex Laplace endpoint estimate on a finite interval:
the continuous endpoint density contributes a relative O(1/|t|),
and all support separated from 1 has a strict linear exponential gap.
Choose delta below c/z before estimating the full geometric error.
On the opposite sector the same representation gives an upper bound
C_epsilon exp(epsilon |t|) for every epsilon>0. Finite polynomials
are included in these assertions.

The same argument applies to

    (G_R^0)#=sum_l (2l+1)p_l R^(l-1)U_l(R)^(-1)P_l/D_l.

Its principal Taylor function is (1/R-2it)exp(-iRt). The additional
rational factor (2n+4r+1)/(2n+1) in its r-th angular term is bounded
at infinity, and the denominator count is again r. Thus

    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)]                  (3.7)

with the same full finite-Mellin representation and opposite-sector
arbitrarily small linear-type bound.

## 4. The full D commutator, including its double angular tail

The exact identities in the two angular bases are

    (1-t^2)P_l''=-l(l-1)P_l
                          +2 sum_(j<l, same parity)(2j+1)P_j,
    D_mu P_l''=2 sum_(j<l, same parity)(2j+1)(mu_j-mu_l)P_j.  (4.1)

Consider the ordinary t^n coefficient in D_mu W#. Put l=n+2h+2 and
j=n+2s, where h>=0 and 0<=s<=h. Relative to the principal t^n
coefficient of W#, its exact summand is

    (-1)^(h+s) 2(2n+4s+1)(mu_(n+2s)-mu_(n+2h+2))
       /[(2n+1)(2n+3)] * (n+1/2)_s/s!
       * [g_(n+2h+2)/g_(n+2)] h_(n+2h+2).              (4.2)

The h=0 summand is

    [2(mu_n-mu_(n+2))/(2n+3)] h_(n+2)
          =[2/(Rn)+O(n^-2)] h_(n+2).                  (4.3)

This is an actual local-symbol expansion: the linear part of mu gives
mu_n-mu_(n+2)=2/R, and its M difference has density zero at zero.

For h>=1, cancel (n+1/2)_s in (3.2). At least 6h-s>=5h denominator
factors remain. The rational prefactor in (4.2) is O(1/n), apart from
the factor mu_(n+2s)-mu_(n+2h+2), whose constant is
2(h+1-s)/R and whose density obeys the shift bounds of Section 2.
It follows that every such summand is proper of order at least 5h+1.
The additional bounded rational factors (3.3) have polynomial h bounds.
Section 2, summed over s<=h with its factor 1/s!, proves normal
convergence of the entire densities and the whole O(exp(-Ln)) tail.
Thus the exact normalized Taylor coefficient of D_mu W# is an S
symbol with atom zero and first density 2/R. No double angular tail
can change that value.

For D_mu K^0, replace the triple-factorial shift (3.2) in (4.2) by
the A1 shift z^(2h)/[2^(2h)(n+3/2)_(2h)]. Cancellation removes at most
s<=h factors (the numerator starts at n+1/2; its initial factor may
instead be absorbed in the O(1/n) prefactor). Directly cancelling its
remaining s-1 factors leaves at least h+1 factors; after the prefactor
the total proper order is at least h+1 for h>=1. At h=0 (4.3) holds.
Here the double sum needs a little more detail because its denominator
count is smaller than in (4.2). For s>=1, the first numerator factor
n+1/2 cancels the 2n+1 part of the prefactor; the other s-1 factors
cancel in (n+3/2)_(2h). The remaining proper order is 2h-s+1.
For s=0 it is 2h+1, the same formula. Thus on a complex disk the
double sum is bounded, up to polynomial h factors, by

    sum_h K_L^h sum_(s=0)^h L^(2h-s)/(s!(2h-s)!)
         <=sum_h K_L^h (2L)^(2h)/(2h)!,

which converges. For the real-line tail estimate (2.2), the analogous
inner sum is bounded by (N-1)^(-2h-1)exp(N-1); choose N large and sum
the resulting geometric series in h. This proves the entire density
and the complete exp(-Ln) remainder for this double sum as well.
The result is
the ordinary standing symbol of atom zero and first density 2/R.
In particular

    D_mu K^0/K^0=O(1/t)                                 (4.4)

on its forward carrier sector. D_mu K^0 also has a finite polynomial-
carrier Mellin representation and an arbitrarily small-type remainder
as in Section 3. This last representation, not merely (4.4), controls
products with arbitrary E7 errors under output transfer.

## 5. The full Q term and the radiation part of the plane load

The exact real smoothing identity is

    Q_J P_l''=-2l(l-1)J_l P_l
                    +2 sum_(j<l, same parity)(2j+1)(J_j+J_l)P_j. (5.1)

Set zeta^3=zR^2, and put

    q_l^id=-2l(l-1)A zeta^(3l)/(D_(l-1)D_l^2),
    Z_l=U_l(R)^(-2),
    a_(l,r)=z^(2r)/[2^(2r)(l-1/2)_(2r)],
    b_(l,r)=R^(4r)/[2^(4r)(l+1/2)_(2r)^2].             (5.2)

The full P_l coefficient of Q_J(K^0)# is i^l q_l^id k_l, with exactly

    k_l=Z_l H_l -(2l+1)/(l(l-1)) sum_(r>=1)(-1)^r
           a_(l,r)[Z_l H_(l+2r)+b_(l,r)Z_(l+2r)H_(l+2r)]. (5.3)

The first tail in (5.3) has 2r denominator factors and an additional
proper factor O(1/l); the second has 6r factors and that same prefactor.
The convergence proof of Section 2 applies without dropping (-1)^r.
The first tail starts at proper order 3 and the second at order 7.
Therefore k is in S with atom 1 and first density equal to that of
Z H. These are full tails, including the J_l B(f) and B(Jf) pieces.

Convert this complete P_l series to ordinary Taylor coefficients.
The ideal q_(n+2r)^id/q_n^id contains the rational factor
(n+2r)(n+2r-1)/(n(n-1)) and 6r linear denominator factors. The
numerator (n+1/2)_r from (3.1) cancels r of them. Section 2 applies;
the lower-angular correction starts at order 5. Thus it does not
alter the first density of k either.

Write X=i zeta^3 t/4, D=X partial_X, and

    F(X)=sum_(n>=0) X^n/[n!(1/2)_n(3/2)_n].

The exact principal Taylor kernels of W# and Q_J(K^0)# are respectively

    -gamma A4(D)F,       A4(n)=2n^4-7n^2/2+3n/2,
    -2A B4(D)F,          B4(n)=4n^4-4n^3-n^2+n.            (5.4)

For W use X=i chi^3 t/4. These polynomials follow directly from the
finite double-factorial identities; no saddle substitution is used.
At the outer sphere zeta^3=chi_b^3=b^3, and both exact normalized
ordinary symbols have atom 1 and first density -3b^2/4. Angular
corrections in this section and Section 3 have first density zero.

The principal Taylor kernel for W_R^(p,0) is

    -(2D+1)F(iR^3t/4).                                  (5.5)

Its full ordinary Taylor normalization is in S with atom 1: before
angular conversion it is J_l(R)U_l(R)^(-2), and the conversion has the
same five-factor-per-step estimate. Thus at the outer scale it is
smaller than W_b# by O(w^-3) on a one-root sector. At the inner sphere
its cubic scale is only a^3.

## 6. Sector conclusions from the full ideal Watson theorem

This section uses the complete ideal-cubic proof as a dependency. Fix
0<theta_1<theta_2<pi/2, bounded away from both endpoints, and put
t=T exp(i(pi/2+theta)), theta in [theta_1,theta_2]. For each positive
chi set X=i chi^3 t/4 with arg X=-pi+theta and w=X^(1/3).
The ideal theorem gives, uniformly also on a slightly larger closed
sector and for any fixed Mellin scaling x in [delta,1],

    F(X)=(1/(4sqrt(3))) exp(3w)w^-1
                                  [1-5/(36w)+O(w^-2)],
    D^m F=w^m F[1+m(m-3)/(6w)+O(w^-2)]                  (6.1)

for each fixed m. Its proof includes the whole angular integral and
every differentiated error; the lower angular terms cannot be replaced
by a formal complex Poisson estimate.

Here is the local-symbol passage used with (6.1). If a normalized
ordinary Taylor symbol has atom c and density value d at x=1, its
application to any fixed polynomial in D times F has expansion

    c P(D)F+d P(D)F/w+O(P(D)F/w^2),                     (6.2)

provided its leading polynomial coefficient is nonzero. To prove this,
use its exact finite-interval Mellin representation. The endpoint
integral has exponent 3w(x^(1/3)-1), with derivative w at x=1;
Taylor-expand the analytic density and the uniformly controlled
prefactor there. Complex Laplace integration gives its first term
d/w with a uniform O(w^-2) error, since Re w>=c|w|. Support bounded
away from 1 is exponentially smaller. Choose delta sufficiently small
that the absolute full geometric remainder, bounded by an ideal
positive series at delta|X|, is exponentially smaller too. Such a
choice is legitimate because (6.1) is uniform on every fixed compact
scaling interval. This proves (6.2) with all coefficient errors present.
It also applies when c=0, d!=0, by using the lower bound for the
resulting d/w term. Holomorphic Cauchy estimates on the slightly larger
sector give the required logarithmic derivative O(|t|^-2/3).

Sections 3--5 now give, with full uniform errors,

    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (6.3)
    Q_b^0(K_b^0)#/(W_b^0)#
           =(4A_b/gamma_b)[1-1/w_b+O(w_b^-2)],         (6.4)
    W_b^(p,0)/(W_b^0)#=O(w_b^-3).                     (6.5)

For (6.4), the matching first density in (5.4) cancels exactly.
The ratio B4(D)F/A4(D)F is 2[1-1/w+O(w^-2)] by (6.1).
This is the first noncancelling correction after the leading plane/Q
cancellation; it is not obtained by replacing an alternating coefficient
error with its size. The inner Q term has scale a b^2, strictly smaller
than chi_a^3=b^4/a. All three transformed cubic functions are entire
of order at most 1/3 and have the one-root sector estimates just used.

The separate completed-transfer proof is needed before (6.3)--(6.5)
can be inserted under V. It is not permissible to factor V on products.
That final assembly is recorded separately, with every dependency and
the retained standing-times-E7 errors explicit.

```


# Complete accompanying file: PROOF.md

```text
# No second-order far-field agreement for any smooth first velocity at this base

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is a separate corollary of the complete actual-defect proof and
the complete all-mode homogeneous-kernel proof. No frozen input is
changed, and no verifier verdict is a mathematical premise.

## 1. Exact statement and topology

Normalize k=1 and d=e_z. Let a<b be the first two positive zeros of
j_1 and put

    Psi(theta)=theta_x+i theta_y,
    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z),
    v_epsilon=(1-epsilon)U_0+epsilon p.                    (1.1)

The value of U_0 at the origin is its smooth entire extension. The
incident field in (1.1) solves Helmholtz everywhere. Its plane-wave
coefficient is epsilon, not one except at the endpoint epsilon=1.

There do not exist two real radial graph paths rho_a,rho_b on an
interval about zero with the following properties:

* rho_R(0,theta)=R, and for every fixed nonnegative integer m the map
  epsilon -> rho_R(epsilon,.) is C^2 into the real Banach space C^m(S^2).
* D_R(epsilon)={rtheta:0<=r<rho_R(epsilon,theta)} carries the genuine
  sound-soft exterior total field for the common incidence (1.1), with
  the scattered field outgoing at wavenumber one.
* Their full complex scattered far-field difference is o(epsilon^2)
  in every fixed C^m(S^2) norm.

The first derivatives of both radial graphs are arbitrary real smooth
functions; they are not required to equal the canonical velocities.
Writing their Taylor coefficients as f_R and g_R, with g_R one half
the second derivative, the topology gives

    rho_R=R+epsilon f_R+epsilon^2 g_R+o_(C^m)(epsilon^2)   (1.2)

for every m. Positivity and the fixed gap b-a ensure that all sufficiently
small such graphs would be smooth, strictly nested, bounded deformed
balls with connected exteriors. Thus this statement has no additional
geometry exception for a graph that is small in the asserted topology.
The contradiction below already uses the far-field little-o in C^0;
the stated smooth topology is retained to match the complete physical
two-jet theorem exactly.

The theorem is local at this auxiliary Herglotz base. It asserts no
unrestricted fixed-plane uniqueness, no exact equality at epsilon!=0,
and no exclusion of paths without the stated two derivatives.

## 2. Genuine shape derivatives and a fixed radiation boundary

Here is the physical differentiation argument, including the topology
needed to extract outgoing fields from far-field agreement. It applies
to the arbitrary f_R,g_R in (1.2), not just the canonical pair.

Choose a fixed outer radius S>b+1 and work first for one R in {a,b}
on Omega_R={R<r<S}. Let X_R consist of H^1 functions with zero inner
trace. On r=S use the exact outgoing Dirichlet-to-Neumann map T with
spherical-harmonic multiplier lambda_l=h_l'(S)/h_l(S), h_l=j_l+i y_l.
The complete positive Hankel-square identity and Wronskian give

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2] > 0,
    |lambda_l|<=C(1+l).                                  (2.1)

Thus T is bounded H^(1/2)->H^(-1/2), its real form is nonpositive,
and its imaginary form is strictly positive on a nonzero trace. The
form

    A_0(u,w)=int_(Omega_R)(grad u.grad bar(w)-u bar(w))
                            -<T trace u,trace w>         (2.2)

is Fredholm of index zero on X_R. Indeed adding twice the L2 mass
term makes its real part coercive, and the removed mass operator is
compact by the H^1-to-L2 embedding. Its kernel is zero: the imaginary
part forces zero outer trace; the variational equation then gives
zero outer normal derivative. Radial harmonic ODE uniqueness in a
collar and unique continuation in the connected annulus give u=0.
Consequently A_0:X_R->X_R* is a bounded isomorphism.

Choose a smooth radial cutoff chi equal to one near R and zero near S.
The map

    F_epsilon(rtheta)=[r+chi(r)(rho_R(epsilon,theta)-R)]theta (2.3)

is a diffeomorphism of the fixed annulus to the moving annulus for
small epsilon, because the radius and radial derivative stay positive.
It is C^2 in every fixed spatial C^m norm and equals the identity in
an outer collar. Let J_epsilon=det DF_epsilon and
C_epsilon=J_epsilon DF_epsilon^(-1)DF_epsilon^(-T). The pulled-back
physical total field satisfies

    A_epsilon(u,w)=int_[C_epsilon grad u.grad bar(w)
                                 -J_epsilon u bar(w)]
                  -<T trace u,trace w>
       =<partial_r v_epsilon-Tv_epsilon,trace w>.        (2.4)

The coefficients are uniformly elliptic and C^2 in epsilon in the
operator norm X_R->X_R*. A Neumann series around the bounded inverse
of (2.2) proves that the inverse and the pulled-back solution are C^2
into H^1. This gives a Taylor remainder o(epsilon^2) in H^1.

The coefficients of this Taylor expansion are smooth up to the inner
sphere. To justify both that assertion and the stronger topology,
differentiate (2.4) at zero. The resulting fixed-domain equations have
smooth volume coefficients and data, with zero material Dirichlet
trace. The transformation is the identity near S, so they glue there
to their outgoing exterior continuations plus their entire incident
coefficients. Smooth Dirichlet regularity on an inner boundary patch
and ordinary interior regularity across S apply. The local estimate

    ||u||_(H^(j+2)(K))
       <=C_j(||L u||_(H^j(K'))+||u||_(H^1(K')))           (2.5)

holds on nested smooth boundary patches with zero trace, or on nested
interior patches. The constants are uniform for small epsilon because
ellipticity and each fixed number of coefficient derivatives are
uniformly bounded. Subtract the three Taylor coefficients in (2.4).
The resulting remainder forcing is o(epsilon^2) in each fixed Sobolev
norm, by the C^2-in-each-C^m assumption. Equation (2.5), iteration, and
Sobolev embedding upgrade the remainder to o(epsilon^2) in every fixed
spatial C^m norm on the closed inner collar and fixed outer collar.

The chain rule therefore defines smooth Eulerian coefficients

    U_R(epsilon)=U_0+epsilon W_R+epsilon^2 Z_R+o(epsilon^2) (2.6)

on compact subsets of the base exterior, extending smoothly to r=R.
They satisfy Helmholtz there. The first has incident p-U_0 and the
second is purely outgoing, since (1.1) is linear and the exact fixed
T in (2.4) does not vary. No inward continuation of a merely smooth
outgoing series is assumed: these are actual material/Eulerian
derivatives constructed by (2.4).

At epsilon=0 the physical total field is U_0 and its scattered field
is zero for both balls, by exterior Dirichlet uniqueness. Evaluating
the material trace at the moving inner sphere and using
partial_r U_0=kappa_R Psi and partial_r^2 U_0=-2kappa_R Psi/R gives

    W_R(Rtheta)+kappa_R Psi f_R=0,
    Z_R(Rtheta)+f_R partial_r W_R(Rtheta)
                         +kappa_R Psi(g_R-f_R^2/R)=0,     (2.7)

where kappa_R=j_1'(R) is nonzero and real. These are whole-boundary
identities, including the two zeros of Psi.

## 3. Far-field little-o supplies common outgoing derivatives

On the fixed outer collar the pullback is the identity. The exterior
Green representation maps its scattered Dirichlet trace phi to far
field by

    (1/(4pi)) int_(r=S)
       [phi(y) partial_(nu_y)e^(-i xhat.y)
                            -(T phi)(y)e^(-i xhat.y)]dS_y. (3.1)

This is bounded from H^(1/2)(S_S) to C^m(S^2) for every m: observation-
direction derivatives of both kernels are smooth on the compact
product of spheres, and T is bounded as in (2.1). The second integral
is understood by Sobolev duality. The actual scattered far fields
therefore have the complete expansion

    u_R^infinity(epsilon)
       =epsilon V_R^infinity+epsilon^2 Z_R^infinity
                                      +o_(C^m)(epsilon^2), (3.2)

where W_R=p-U_0+V_R and V_R is outgoing. The assumed difference
o(epsilon^2), first divided by epsilon and then by epsilon^2,
forces V_a^infinity=V_b^infinity and Z_a^infinity=Z_b^infinity.

Rellich uniqueness, or directly the outgoing spherical harmonic
expansion outside S, gives equality of the respective outgoing
fields on r>b. Thus V=V_a and Z=Z_a are common outgoing fields on
r>=a, smooth up to a, with the outer traces and derivatives in (2.7)
at b. Equality at b follows by the limits from r>b, where both
derivatives are smooth. In particular define

    W^+=p+V,
    Q_R^+=f_R partial_r W^+(Rtheta),
    h_R=g_R-f_R-f_R^2/R.                                (3.3)

Adding U_0 to W leaves its trace on both spheres unchanged. Substituting
partial_r W=partial_r W^+-kappa_R Psi in (2.7) gives exactly

    W^+(Rtheta)=-kappa_R Psi f_R,
    Z(Rtheta)+Q_R^++kappa_R Psi h_R=0, R=a,b,             (3.4)

where h_a,h_b are real smooth functions. This is the common outgoing
two-sphere second-order problem with the correct interpolation shift.
The proof has only used the connected base exterior r>b for equality;
it has not inferred equality in hidden components of an arbitrary
common exterior.

## 4. Every first velocity reduces to the same exact nonresonant defect

Let W_p=p+V_p and f_p,R be the canonical smooth first-order solution
constructed by the complete first-order proof. Its modes are m=0,2,
and f_p,R has modes -1,1. The complete all-mode kernel theorem says
that a smooth outgoing H on r>=a with H(Rtheta)/Psi real smooth at
both spheres must be

    H=c i h_1(r)Psi, c in R.                              (4.1)

We recall all its load-bearing ingredients so the classification is
not silently extended from the canonical ansatz. The exact positive
Hankel polynomial and Wronskian prove

    Im tau_0<0, Im tau_1=0, Im tau_l>0 for every l>=2,
    tau_l=h_l(b)/h_l(a).                                  (4.2)

Reality of H/Psi pairs the azimuthal sectors m and 2-m. For the
paired 0,2 sectors, the Legendre multiplication matrix B gives the
homogeneous equation

    [B diag(tau)-diag(bar(tau)) B]Y=0.                    (4.3)

For rapidly decreasing Y its parity tail sums satisfy HS=0, where
H is precisely the infinite tridiagonal operator of the full
first-order construction. That proof supplies two 64-by-64 Arb
inverse certificates with norm below 1000 and the complete analytic
tail norm ||H-H_0||<10^-200. The Neumann argument gives ||H^-1||<2000,
so (4.3) has only Y=0. The code and original complete certificate
are carrying dependencies, not a historical PASS premise.

After removing the 0,2 pair, the remaining inner harmonic coefficients
c_lm satisfy

    0=Im int bar(H(a))H(b)dOmega
                 =sum_(l,m) Im(tau_l)|c_lm|^2.           (4.4)

There is no l=0 term, since m=0 was removed. Smoothness ensures
absolute convergence; (4.2) removes every l>=2 coefficient. At l=1
the m=-1 coefficient would need an m=3 phase partner, which does not
exist at that degree. Only the real multiple of Psi remains. Since
h_1(R)=i y_1(R) at both roots, this is exactly (4.1). The full kernel
proof also proves (4.2) for all degrees by its continuous Hankel
argument increment, with no finite-degree sampling. This establishes
the classification used here once its complete supplied certificate
and analytic proof are included.

Apply it to H=W^+-W_p. Its incident parts cancel, so H is outgoing
and smooth on r>=a. By (3.4) its trace is
-kappa_R Psi(f_R-f_p,R), with the required real smooth quotient.
Thus

    W^+=W_p+c i h_1(r)Psi,
    f_R=f_p,R+c f_0,R, f_0,R=y_1(R)/kappa_R.              (4.5)

Equality of the velocities first follows away from the poles and
then at the poles by continuity; no division by Psi at its zeros is
made. The parameter c is the same at both spheres because it belongs
to the single common outgoing field.

For Q_p,R=f_p,R partial_r W_p, direct multiplication yields

    Q_R^+-Q_p,R
       =c[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
                          +c^2 f_0,R i h_1'(R)Psi.       (4.6)

The bracket has only azimuthal modes 0,2: f_p,R has -1,1, Psi has
mode 1, and partial_r W_p has 0,2. The last term is a constant
multiple of Psi, entirely in (l,m)=(1,1). Consequently, in the
positive m=1 basis Psi P_l'(theta_z), the imaginary coefficients
obey exactly

    q_R,l(Q_R^+)=q_R,l(Q_p,R) for every l>=2.             (4.7)

This is equality of the entire nonresonant sequence, not just its
leading asymptotic. The interpolation shift was already absorbed by
the real h_R in (3.3). Equivalently its contribution -kappa_R f_R Psi
has only real m=1 coefficients, because the m=0 part of the real
function f_R is real; it changes none of (4.7).

## 5. Central necessity and contradiction

For completeness, central necessity can be read directly from (3.4).
Write the inner m=1 coefficients of the common outgoing Z as z_l
in Psi P_l'. The outer ones are tau_l z_l. The m=1 coefficients
of Psi h_R are real, because h_R is real. Taking imaginary parts
of (3.4) at both spheres gives

    Im z_l=-q_a,l,
    Im(tau_l z_l)=-q_b,l,
    Im(tau_l) Re z_l=Re(tau_l)q_a,l-q_b,l=:n_l.          (5.1)

Smoothness of the inner trace of Z makes z_l rapidly decreasing in
every polynomially weighted norm; the unnormalized harmonic norms
only contribute polynomial factors. Thus (5.1) and the all-order
Hankel/Wronskian bound in the complete range proof give

    |Im tau_l| <= C (ab)^l/[(2l-1)!!(2l+1)!!], l>=2.    (5.2)

The constant absorbs the bounded fixed-radius exponential factors
in the exact Hankel estimates. Since both factorials dominate the
corresponding ordinary factorials, the entire nonresonant defect

    N_f(t)=sum_(l>=2)n_l P_l'(t)                          (5.3)

satisfies

    |N_f(t)|<=C_0 exp(C_1 sqrt(1+|t|)) on C.              (5.4)

One direct verification is to use |P_l'(t)|<=l 3^l(1+|t|)^l,
boundedness of l|Re z_l|, and the series
sum x^l/(l!)^2<=exp(2sqrt(x)). This proves the complete E2 bound,
with no inversion at l=1 and no additional paired-block sufficiency
assumption.

By (4.7), N_f is exactly the canonical actual N in the frozen
ACTUAL_COMPLETED_CONTRAST.md, for every allowed c. That complete
proof, including all its full carrying dependencies, establishes
on a closed sector t=T exp(i(pi/2+theta)), 0<theta_1<=theta<=theta_2<pi/2,

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w [B_*+O(1/w)],
    w=(i b^3 t/4)^(1/3), arg(i b^3 t/4)=-pi+theta,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    log|Ev N(t)|=bT cos(theta)+3Re w+O(log T).             (5.5)

Equation (5.5) is incompatible with (5.4), since Ev preserves E2
and cos(theta)>0. This contradiction proves the nonexistence in
Section 1 for every smooth first velocity.

The argument does not merely substitute arbitrary velocities into a
canonical-velocity equivalence theorem. It derives common actual
Eulerian fields from the assumed far-field agreement, classifies
their whole outgoing first-order difference using (4.1), and invokes
the exact nonresonant invariance (4.7) before applying central
necessity. These are the required bridges from the physical paths
to the already calculated defect.

## 6. Carrying sources and exact scope

The complete physical differentiability and far-field argument is
also in PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md, Sections 2--4; its
first-order smooth-topology companion is FAR_FIELD_TOPOLOGY_ADDENDUM.md.
Their proofs were read in full, not only their equivalence statements.
The present argument uses their shape calculus for arbitrary smooth
f_R,g_R. It does not need the paired-block sufficiency or its new
outer inverse, because only the direct central necessity (5.1) is used.

The full HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md supplies (4.1)--(4.7),
with its injectivity premise discharged by the complete first-order
construction, its actual finite certificate and its infinite tail.
The complete SECOND_ORDER_RANGE_AUDIT.md supplies the exact N
normalization and (5.2), and the actual completed-contrast packet
supplies (5.5) with all angular, Mellin, sector and error proofs.
The source manifest binds their exact bytes and the contrast packet's
complete dependency manifest. No prior verifier status replaces them.

This corollary concerns the fixed linear incident interpolation (1.1),
whose plane coefficient is epsilon. It excludes second-order tangency
of the two scattering far fields along the stated C^2 smooth radial
paths near this auxiliary base, including all allowed first velocities.
It is not an assertion of exact original coefficient-one plane data,
a global classification of shape paths, or completion of the original
inverse-obstacle Goal. No original assumptions have been replaced.

```


# Complete accompanying file: IDEAL_CUBIC_SECTOR_WATSON.md

```text
# Uniform cubic-sector asymptotics with the complete shifted angular kernel

Author: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
This is a bounded analytic result for the ideal kernel and a precise
localized-symbol corollary. It proves no actual completed N contrast or
physical obstacle pair. No native verifier is invoked by this author.

## 1. Definitions and complete claims

Let

    F(X)=sum_{n>=0} X^n/[n!(1/2)_n(3/2)_n],
    theta=X d/dX,    A_F=1/(4 sqrt(3)),
    P(n)=2n^4-(7/2)n^2+(3/2)n
        =n(n-1)(2n-1)(2n+3)/2.

Fix epsilon in (0,pi). On the closed sector

    |arg X|<=pi-epsilon,       w=X^(1/3),

use the principal cube root. All assertions below are uniform there as
|X| tends to infinity, and hold on a slightly larger open sector when
needed for differentiation. For every fixed nonnegative integer m,

    theta^m F(X)=A_F e^(3w) w^(m-1)
       [1+(-5/36+m(m-3)/6)/w+O(|w|^-2)].        (1.1)

The remainders after removal of the displayed exponential and power
are holomorphic functions of w. Every fixed j-th w derivative of the
O(|w|^-2) remainder is O(|w|^(-2-j)). In particular these are actual
asymptotic expansions, not formal solutions of a differential equation.

Now fix chi>0 and gamma>0, put D_l=(2l-1)!!,
d_l=l(l-1)/[2(2l+1)], and for l>=4 set

    g_l=gamma d_(l-2) chi^(3(l-2))
                     /[D_(l-3)D_(l-2)D_(l-1)].

For a fixed delta in (0,1) and sigma in [delta,1], define the entire
complete shifted angular kernel

    K_sigma(t)=sum_{l>=4}(-i)^l g_l sigma^l P_l''(t),
    X_sigma=-i chi^3 sigma t/4,  w_sigma=X_sigma^(1/3).

Restrict t so that |arg X_1|<=pi-epsilon. The same branch defines all
w_sigma=sigma^(1/3)w_1. Uniformly in sigma in [delta,1],

    K_sigma(t)=-2 gamma sigma^2 A_F e^(3w_sigma)w_sigma^3
                       [1+19/(36w_sigma)+O(|w_sigma|^-2)].    (1.2)

The exact sum of the leading Taylor monomials of all P_l'' is

    Ktilde_sigma(t)=-gamma sigma^2 P(theta)F(X_sigma).        (1.3)

It is only a comparison, not the full angular kernel. We prove the
stronger angular error

    K_sigma/Ktilde_sigma=1+O(|w_sigma|^-5).       (1.4)

Both denominators in these ratios are nonzero for all sufficiently large
t in the stated sector. For every fixed m, (t d/dt)^m K_sigma has (1.2)
with w_sigma^3 replaced by w_sigma^(m+3) and the first correction replaced by

    19/36 + m(m+5)/6.                           (1.5)

Normalized remainder derivatives have the same Cauchy bounds as above.
In particular K_sigma'/K_sigma=O(|t|^-2/3), uniformly in sigma.

The exact scaling ratio, still for the complete angular kernel, is

    K_sigma(t)/K_1(t)
       =sigma^3 exp(3w_1(sigma^(1/3)-1))
          [1+19/(36w_1)(sigma^(-1/3)-1)+O(|w_1|^-2)].       (1.6)

Consequently, for every fixed delta, there are c,C>0 such that

    |K_sigma/K_1|<=C exp(-c |t|^(1/3)(1-sigma)),
    |K_1(t)|>=c |w_1|^3 exp(3 Re w_1),

uniformly on the same sector and delta<=sigma<=1. The constants may
depend on epsilon,delta,chi,gamma. In particular no estimate on an
unassumed smaller scaling interval is needed. One may first choose any
sufficiently small fixed delta, then use these estimates on that interval.

The negative-imaginary Stokes ray for K is excluded. For K#(t)=K(-t),
replace X_sigma by +i chi^3 sigma t/4. This gives exactly the reflected
one-root sector used for W# in the working actual-contrast calculation.

## 2. Exact compact beta representations

For a,b>0 let Beta(a,b) denote the probability measure with density
u^(a-1)(1-u)^(b-1)/B(a,b) on (0,1). Its nth moment is
(a)_n/(a+b)_n, by the elementary beta integral. Define

    B_*(X)=sum_{n>=0} X^n/[n!(1/3)_n(2/3)_n].

The elementary product identity
(3n)!=3^(3n)n!(1/3)_n(2/3)_n proves

    B_*(X)=(1/3) sum_{omega^3=1} exp(3 omega X^(1/3)).        (2.1)

The right side is single-valued entire: only powers divisible by three
survive its exponential series.

Let U_1,U_2 be independent beta variables with parameters
(1/3,1/6) and (2/3,5/6). Taking their moments in (2.1) gives exactly

    F(X)=E B_*(X U_1 U_2).                     (2.2)

All such series converge locally uniformly, so this identity follows
by termwise integration against finite probability measures.

For the complete angular kernel introduce an independent
U_3~Beta(1,1/2), and put

    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48,
    H(Z)=P_7(Z d/dZ) E B_*(Z U_1 U_2 U_3).

Let dmu(u)=8(1-u^2)^(3/2)du/(3pi), -1<=u<=1. It is a probability
measure with even moments (1/2)_r/(3)_r. Expanding its generating
function, or comparing these moments, gives the exact polynomial identity

    P_(n+2)''(t)=3(5)_n/n!
                    integral [t+u sqrt(t^2-1)]^n dmu(u).    (2.3)

Its odd moments vanish, so the expression is independent of the square
root and polynomial even at t=+/-1. Indeed the generating calculation
uses (5)_(2r)(1/2)_r/[(2r)!(3)_r]=(5/2)_r/r! and produces
3 C_n^(5/2)(t), which equals P_(n+2)''.

The coefficient identity

    d_n(2n-1)(5)_n/(1/2)_n
                  =P_7(n)(1)_n/(3/2)_n,
    D_(n-1)D_n D_(n+1)
                  =8^n(1/2)_n^2(3/2)_n/(2n-1)

then gives, with all l>=4 terms and all lower angular powers retained,

    K_sigma(t)=-3 gamma sigma^2 integral
       H(-i chi^3 sigma[t+u sqrt(t^2-1)]/8) dmu(u).          (2.4)

The zeros of P_7 at n=0,1 remove exactly the two absent initial terms.
The factor sigma^2 comes from l=n+2. The sign comes from
(-i)^(n+2)=-(-i)^n. This verifies every scaling and phase in (2.4).

Replacing sqrt(t^2-1) by t in (2.4) retains just the leading monomial
of each P_l''. That leading coefficient times the three factorial
denominators is exactly

    4^-n P(n)/[n!(1/2)_n(3/2)_n].

Thus the replaced integral is precisely (1.3). Section 5 below estimates
the difference from the original complete angular integral; it is not
silently set to zero.

## 3. A uniform complex endpoint calculation for F

Write w=|w|e^(i alpha). Our sector gives
|alpha|<=pi/3-epsilon/3. Hence Re w>=c_epsilon|w|>0. There is also
g_epsilon>0 such that for omega!=1,

    Re w-max(0,Re(omega w))>=g_epsilon|w|.       (3.1)

For example one may use the minimum of cos((pi-epsilon)/3) and
sqrt(3)sin(epsilon/3). Thus in (2.2) the two other root integrals are
exponentially small relative to e^(3w) times any fixed inverse power
of w. This uses their complete compact integrals, not an alternating
sum estimate. Fixed derivatives introduce only polynomial factors.

For the omega=1 term let v_j=1-U_j. Its exponent is
3w[(1-v_1)(1-v_2)]^(1/3). The beta endpoint parameters are
b_1=1/6,b_2=5/6, with b_1+b_2=1; the other parameters are
a_1=1/3,a_2=2/3. Put L=v_1+v_2. On L<=eta for fixed small eta,

    3[(1-v_1)(1-v_2)]^(1/3)
       =3-L+Q_2(v)+O(L^3),
    Q_2(v)=(-v_1^2-v_2^2+v_1 v_2)/3,

and the non-power part of the beta density is

    (1-v_1)^(a_1-1)(1-v_2)^(a_2-1)
       =1+(1-a_1)v_1+(1-a_2)v_2+O(L^2).

These Taylor bounds have fixed constants. Choose eta so small that
the absolute correction C|w|L^2 is at most half the damping
c_epsilon|w|L. Taylor's exponential remainder then bounds the omitted
integrand after removing e^(3w-wL) by

    C[L^2+|w|L^3+|w|^2L^4]
                       exp(C|w|L^2).

Multiplication by v_1^(b_1-1)v_2^(b_2-1) and integration gives an
absolute error at most C e^(3 Re w)|w|^(-b_1-b_2-2)
=C e^(3 Re w)|w|^-3. To see this without a formal rescaling, use
the bound exp(-c_epsilon|w|L/2), integrate each monomial on the
positive quadrant, and apply the real gamma integral. All the errors
listed have exactly the required extra two inverse powers.

The omitted portion L>eta of the original compact integral is
exponentially small: [(1-v_1)(1-v_2)]^(1/3) is uniformly less than
one there, and the beta density is integrable. Extending the retained
monomial Laplace integrals to the whole positive quadrant also changes
them by exponentially small terms. The complex gamma integral, valid
for Re w>0, evaluates these retained integrals exactly.

The leading coefficient is

    A_F=Gamma(1/2)Gamma(3/2)/[3 Gamma(1/3)Gamma(2/3)]
       =1/(4 sqrt(3)).

For completeness the last simplification follows from the Gaussian
gamma value, its recurrence, and
Gamma(1/3)Gamma(2/3)=B(1/3,2/3)=3 integral_0^infinity (1+s^3)^-1 ds
=2pi/sqrt(3), obtained by partial fractions. The beta-gamma identity
itself follows by the positive change of variables in the double gamma
integral. No asymptotic constant is fitted to numerical values.

The linear density terms contribute

    [(1-a_1)b_1+(1-a_2)b_2]/w=7/(18w).

The exponent correction contributes

    [-b_1(b_1+1)-b_2(b_2+1)+b_1 b_2]/(3w)
       =-19/(36w).

Their sum is -5/(36w). Including (3.1) proves the actual uniform
expansion

    F(X)=A_F e^(3w)w^-1[1-5/(36w)+O(|w|^-2)].   (3.2)

## 4. Derivatives and polynomial theta operators

The normalized remainder in (3.2), as a function of w, is holomorphic
on the open sector. Apply the same proof with epsilon/2 instead of
epsilon. Around each sufficiently large w in the smaller sector, a
disk of radius c|w| stays in the larger one and has |w'| comparable
to |w|. Cauchy's formula therefore gives

    R^(j)(w)=O(|w|^(-2-j))

for every fixed j, where R is the normalized remainder in (3.2).
This is why differentiating the expansion is valid; no derivative
estimate is inferred solely from a bound on one ray.

Since theta=(w/3)d/dw, applying it to
e^(3w)w^p[1+b/w+O(w^-2)] gives

    e^(3w)w^(p+1)[1+(b+p/3)/w+O(w^-2)].

Starting from p=-1 and b=-5/36 and iterating proves (1.1). For a
fixed polynomial Q(theta)=q_m theta^m+q_(m-1)theta^(m-1)+... with
q_m nonzero, this also proves

    Q(theta)F=A_F q_m e^(3w)w^(m-1)
      [1+(-5/36+m(m-3)/6+q_(m-1)/q_m)/w+O(w^-2)].            (4.1)

For m=0 the formula is interpreted directly without q_(-1).
In particular theta^3 F/theta^4 F=1/w+O(w^-2), and

    [4theta^4-4theta^3-theta^2+theta]F
        /[2theta^4-(7/2)theta^2+(3/2)theta]F
            =2[1-1/w+O(w^-2)].                  (4.2)

All denominators are nonzero for sufficiently large w in the sector
by their nonzero leading asymptotic. These are ideal polynomial-kernel
ratios only; (4.2) by itself asserts no identity for an actual angular
Q or D transform.

## 5. Full angular error: relative O(w^-5)

It suffices to compare (2.4) with the same integral having sqrt(t^2-1)
replaced by t. Let

    q(t)=sqrt(1-t^-2),
    s=(1+u)/2,   s_t=(1+u q(t))/2,
    X=X_sigma,  w=X^(1/3),  V=U_1 U_2 U_3.

For |t|>2 use the branch q(t)=1+O(t^-2). On u>=0, s>=1/2 and

    s_t/s=1+O(t^-2),
    w V^(1/3)(s_t^(1/3)-s^(1/3))
                        =O(|w||t|^-2 V^(1/3))              (5.1)

uniformly. All fractional powers of s_t are taken by their continuation
from positive s, which is legitimate in this small relative neighborhood.

There is a fixed degree-seven polynomial Pi_7 such that

    P_7(Z d/dZ)exp(3 omega Z^(1/3))
       =Pi_7(omega Z^(1/3))exp(3 omega Z^(1/3)).

Using (5.1) and the elementary derivative bound for this polynomial
times an exponential, its change under s->s_t is bounded by

    C |t|^-2 (1+|w|)^8
       exp(3 Re(omega w)(sV)^(1/3)+C|w||t|^-2).             (5.2)

This bound is valid also when V=0, by continuity, with no inverse
power of a beta variable.

For the main root, the compact positive comparison integral satisfies

    E integral exp(3 Re w (sV)^(1/3)) dmu(u)
                         <= C e^(3 Re w)|w|^-4.             (5.3)

Here s=(1+u)/2 has Beta(5/2,5/2) distribution. Together with U_1,
U_2,U_3, its four upper-endpoint parameters sum to
5/2+1/6+5/6+1/2=4. An elementary bound proves (5.3): for four
numbers in [0,1], 1-(product)^(1/3) is at least one twelfth the sum
of their deficits from one. Each beta integral against
exp(-c|w|(1-U)) is O(|w|^-b), where b is its upper-endpoint
parameter. On U<=1/2 use exponential decay and integrability; on
U>=1/2 use the ordinary gamma integral. This proves the full bound,
including all ends of all compact probability integrals.

Integrating (5.2) for omega=1 and u>=0 therefore gives an error
at most C |t|^-2 |w|^4 e^(3 Re w). For omega!=1, (3.1) makes
the complete integral exponentially smaller, even with its polynomial
prefactors. The harmless factor exp(C|w||t|^-2) is uniformly bounded.

It remains to justify the whole u<0 part, since (5.1) cannot be used
relatively near u=-1. Define h(Z)=3 max_{a^3=Z} Re a. The exact
three-root representation gives

    |H(Z)|<=C(1+|Z|)^(7/3) exp(h(Z)).

Moreover h(Z+eta)<=h(Z)+3|eta|^(1/3): for any root a of Z+eta,
the product of its distances from the three roots of Z has modulus
|eta|, so one distance is at most |eta|^(1/3). This proves the
inequality without a branch hypothesis.

On u<0, 0<=s<1/2 and s_t=s+O(t^-2). Thus

    h(X s_t)<=3 Re w 2^(-1/3)+C|w||t|^(-2/3).

The last term is O(|w|^-1), uniformly for sigma in [delta,1], since
|t| is a fixed positive multiple of |w|^3/sigma. Both the original
and replaced u<0 integrals are consequently exponentially smaller
than e^(3 Re w) times any fixed power of w. No near-zero angular
endpoint has been omitted.

Combining the two u regions, and the prefactor in (2.4), proves

    |K_sigma-Ktilde_sigma|
       <= C sigma^2 |t|^-2 |w|^4 e^(3 Re w)
             +exponentially smaller terms.                 (5.4)

By (4.1), |Ktilde_sigma| is bounded below by a positive constant
times sigma^2 |w|^3 e^(3 Re w). Since |t|^-2 |w|=O(|w|^-5)
uniformly for sigma in [delta,1], (1.4) follows. Applying the larger-
sector Cauchy argument to the normalized error also proves its fixed
derivative bounds O(|w|^(-5-j)). This completes the necessary full
angular justification; a bound obtained by absolute summation at |t|
alone would not have given (5.4) in the reflected sector.

## 6. Complete kernel asymptotics, derivatives and scaling ratio

In P(theta), the leading coefficient is two, there is no theta^3 term,
and m=4 in (4.1). Its first correction is
-5/36+4(4-3)/6=19/36. Equations (1.2) and (1.4) follow, and the
relative angular error is much smaller than the two displayed inverse
powers needed here.

For fixed sigma, t d/dt=(w_sigma/3)d/dw_sigma. The normalized
derivative bound in Section 5 and the same induction as Section 4,
now starting with p=3, give (1.5). In particular

    (t K_sigma')/K_sigma
             =w_sigma+1-19/(108w_sigma)+O(|w_sigma|^-2).

Every fixed ordinary derivative has
K_sigma^(m)/K_sigma=O(|t|^(-2m/3)); this also follows by expressing
t^m d^m/dt^m as the falling-factorial polynomial in t d/dt.
The corresponding leading ordinary-derivative expansion is

    K_sigma^(m)/K_sigma
       =t^-m w_sigma^m
                [1+m(4-m)/(3w_sigma)+O(|w_sigma|^-2)].       (6.1)

All constants remain uniform for sigma in [delta,1]. If fixed scaling
derivatives are needed, the same bounds hold in a sufficiently small
complex neighborhood of that interval: keep sigma away from zero and
its argument small enough that X_sigma stays in a slightly larger
admissible sector. Cauchy's formula then gives fixed scaling derivatives
of the normalized remainders. No estimate is asserted at sigma=0.

Taking the quotient of (1.2) at sigma and one gives (1.6). Its bracket
is uniformly bounded and tends to one; sigma^3<=1, and

    1-sigma^(1/3)
       =(1-sigma)/(1+sigma^(1/3)+sigma^(2/3)) >= (1-sigma)/3.

Together with Re w_1>=c_epsilon|w_1|, this proves the uniform
exponential ratio bound in Section 1. The lower bound for K_1 follows
directly from its nonzero leading term. These statements hold for
every fixed delta in (0,1), so they supply the same-cutoff interface
required by the complete actual-symbol theorem on every fixed closed
subsector away from its Stokes ray.

## 7. First endpoint-density correction for a localized symbol

The following general corollary records exactly how much of the result
can be passed through the already supplied positive-support symbols.
It is not a completed quadratic-load theorem.

Suppose real coefficients c_l satisfy, for every sufficiently small
fixed delta>0,

    c_l/g_l=integral_[delta,1] sigma^l dmu_delta(sigma)
                       +O_delta(delta^l),

where mu_delta is a finite signed measure, has an atom of mass one
at sigma=1, and has a C^1 density rho(sigma) in a fixed neighborhood
of one, consistent across cutoffs. Assume the remainder away from that
neighborhood is a finite measure with support separated from one.
Allow any fixed finite angular polynomial, and put

    W(t)=sum_{l>=4}(-i)^l c_l P_l''(t)+that polynomial.

Then on every sector in Section 1,

    W(t)/K_1(t)=1+rho(1)/w_1+O(|w_1|^-2).       (7.1)

The normalized remainder has the same fixed derivative bounds. If a
further entire error bounded by C exp(A(1+|t|)^p), 0<=p<1/3, is added
to W, (7.1) and those derivative conclusions remain true.

The coefficient assumption for any one fixed delta bounds |c_l/g_l|
uniformly for large l. Thus W is entire by the factorial denominators.
The absolute form of (2.4), valid for every complex t, bounds both W
and K_sigma by C(1+|t|)^M exp(A(1+|t|)^(1/3)) for fixed constants.
Indeed |t+u sqrt(t^2-1)|<=2|t|+1 and the exact three-root formula
bounds H(Z) by C(1+|Z|)^(7/3)exp(3|Z|^(1/3)). This gives a global
order-at-most-one-third bound, not just a bound on the selected sector.
The permitted smaller-order entire addition preserves this global bound.

Here is the proof with the complete coefficient error retained. The
absolute angular series for O(delta^l)g_l is bounded by the positive
version of (2.4), at argument chi^3 delta(2|t|+1)/8. Consequently its
growth is at most a polynomial times
exp(3 delta^(1/3)|w_1|+o(|w_1|)). Choose delta so small that
delta^(1/3)<c_epsilon/2, using the slightly larger sector required
for derivatives if necessary. This error and the finite polynomial
are then exponentially small relative to the proved lower bound
for K_1. The choice is legitimate because the symbol representation
and the kernel ratio are available for every such fixed delta.

Interchanging the remaining finite measure and entire series on
compact t sets is justified by absolute convergence. Its atom gives
one exactly. On any closed interval below one, the proved ratio bound
makes its integral exponentially small. Near one put v=1-sigma.
Equation (1.6), the C^1 density, and Taylor expansion give

    sigma^3=1+O(v),
    3w_1(sigma^(1/3)-1)=-w_1 v+O(|w_1|v^2),
    rho(sigma)=rho(1)+O(v).

The first correction in the bracket of (1.6) is O(v/|w_1|), with a
uniform O(|w_1|^-2) remaining term. The same damped complex Laplace
argument used in Section 3 bounds the integrated difference from
rho(1)e^-w_1 v by O(|w_1|^-2). Extending the leading integral to
infinity gives rho(1)/w_1, with exponentially small endpoint error.
This proves (7.1) with its complete tail.

For derivatives, make this argument uniformly on the slightly larger
sector and apply Cauchy's formula to the normalized analytic remainder
as before. The added entire error of order p<1/3, and its Cauchy
derivatives, are exponentially small relative to K_1 there. In particular
W is eventually nonzero, and W'/W=O(|t|^-2/3) on the sector.

Thus a localized symbol changes the first normalized correction of
the complete kernel from 19/36 to 19/36+rho(1). This proves, with
actual remainders, why two such symbols with the same first endpoint
density have the same first correction. It does not by itself prove
that an actual transformed Q or D expression has the required same
ideal polynomial kernel; those angular identities are separate inputs.

## 8. Application boundary and exact counterchecks

For the fixed radii in the first-Born and actual-symbol packets, one
may substitute (chi_a,gamma_a) and (chi_b,gamma_b). Their complete
localized-symbol theorem supplies the hypotheses of Section 7 for
W_R^0, and their proved W_R-W_R^0 in E7 supplies the permitted
smaller-order addition. A full application must include those whole
proofs, rather than merely their hashes or native verdicts. Reflection
W_R#(t)=W_R(-t) changes the sign in X as specified in Section 1.

The present proof does not identify the full actual Q/D angular
transforms, control every standing-times-E7 product after completed
output transfer, or prove noncancellation of the actual two-radius/#
contrast. The working contrast formulas are motivations and test
inputs only. In particular the original obstacle Goal is not solved
by these ideal and localized-symbol estimates.

The separate exact Fraction countercheck verifies the first formal
coefficient using the differential equation
(theta^3-theta/4)F=XF, and verifies the polynomial derivative/ratio
coefficients. That check cannot choose the actual dominant exponential
or justify any asymptotic remainder: the beta integrals and whole
angular estimates above are the proofs of those facts.

```


# Complete accompanying file: COMPLETED_SECTOR_TRANSFER.md

```text
# Exact completed-sector transfer and a distribution-free resolvent estimate

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. New bounded interface proof, independent of the pending ideal cubic Watson calculation and of the final actual-contrast assembly. No native verification is a premise or was initiated by this worker.

This proof treats the exact Gegenbauer output operator on a completed product. It establishes a complex-sector pure-exponential multiplier, its relative action on an entire sublinear factor with a zero-free logarithmic-derivative bound, and an absolute bound for arbitrary sublinear remainders. It does not establish those zero-free sector hypotheses for a particular physical factor or prove a final defect asymptotic.

## 1. Operator and parameter domains

Let C_n(t)=C_n^{3/2}(t)=P_{n+1}'(t). If f is entire of exponential type, write its Gegenbauer expansion f=Σ_{n≥0}f_n^G C_n and define

    S_s f=Σ_{n≥0}s^{n+2}f_n^G C_n,  0<s≤1.       (1.1)

All series below converge normally on compact subsets of the complex t plane. Fix I=[s_0,s_1] with 0<s_0≤s_1≤1. Constants may depend on I; nothing is asserted uniformly as s_0→0.

For a relative multiplier estimate, fix a complex disk |w−w_0|≤R and a closed angular sector Σ_+ such that for a constant c>0,

    Re(wt)≥c|t|  whenever |w−w_0|≤R and t∈Σ_+.   (1.2)

The intended choices w_0=−iz with z>0 and t near the positive imaginary ray satisfy this after choosing a sufficiently small fixed disk and sector. A smaller closed sector Σ is assumed to lie strictly inside Σ_+. This margin will be used for short complex translations, not suppressed in a limiting argument. One may use a slightly larger disk/sector when Cauchy derivative estimates are needed.

The elementary entire class E_σ below means |G(z)|≤C exp(A(1+|z|)^σ) on the full complex plane, with fixed 0<σ<1. This is a global entire hypothesis, not merely a bound on one ray.

## 2. Exact pure-exponential coefficients

The norm and weighted Rodrigues identities are

    ∫_{−1}^1(1−v²)C_n(v)²dv=2(n+1)(n+2)/(2n+3),
    (1−v²)C_n(v)
      =[(-1)^n(n+2)/(2^{n+1}n!)] ∂_v^n(1−v²)^{n+1}.          (2.1)

For completeness the Rodrigues polynomial has degree n, is orthogonal to lower degrees after n integrations by parts, and has leading coefficient 2^n(3/2)_n/n!, which identifies it with C_n. The norm follows by integration by parts in the Legendre equation for P_{n+1}, together with its normalization ∫P_{n+1}²=2/(2n+3).

Integrating e^{wv} against (2.1), expanding the remaining even exponential terms, and using the beta integral yields exactly

    (e^{wt})_n^G
      =w^n/[2^n(3/2)_n] 0F1(;n+5/2;w²/4).       (2.2)

Indeed ∫_{−1}^1e^{wv}(1−v²)^{n+1}dv equals B(1/2,n+2) times that 0F1 series; the constants in (2.1) and its norm reduce to 1/[2^n(3/2)_n]. This is an exact coefficient identity for every complex w, including w=0, with no large-degree approximation.

Let

    σ_w(x)=x^{3/2} Σ_{m≥1}(w²/4)^m(1−x)^{m−1}/[m!(m−1)!],
    dν(v)=(1/2)(1−v)^{−1/2}dv,  0≤v≤1,
    dμ(u)=(2/π)sqrt(1−u²)du,  −1≤u≤1,
    Φ(Q)=(Q²+4Q+2)e^Q/2.                        (2.3)

The series for σ_w converges uniformly for x∈[0,1] and w in any compact set. In particular |σ_w(x)|≤C on such a set. The beta identity proves

    0F1(;n+5/2;w²/4)=1+∫_0^1σ_w(x)x^n dx.       (2.4)

The measure ν has moments (1)_n/(3/2)_n. Since (3)_n/(1)_n=(n+1)(n+2)/2, summing the exact coefficients produces Φ, not just its leading monomial.

The complete Gegenbauer angular integral is

    C_n(t)=(3)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u).   (2.5)

It follows either by expanding the even moments (1/2)_r/(2)_r or by summing its generating function, which is (1−2tz+z²)^{−3/2}. The result is independent of the square-root sign, by u→−u.

Combining (2.2)–(2.5) gives the exact compact integral

    S_s(e^{w·})(t)/s²
      =∫∫ [Φ(Z_u v)+∫_0^1σ_w(x)Φ(Z_u v x)dx]dν(v)dμ(u),
    Z_u=sw[t+u sqrt(t²−1)]/2.                   (2.6)

All exchanges are justified first by absolute uniform convergence on compact w,t sets, then by the identities above. For example (2.2) is bounded on compact w sets by C|w|^n/[2^n(3/2)_n], which dominates the geometric growth of (2.5) on compact t sets. Thus (2.6) includes the full infinite spectrum and every lower angular term.

## 3. Uniform holomorphic multiplier in an amplifying sector

Define

    M_{s,t}(w)=S_s(e^{w·})(t)/[s²e^{swt}].        (3.1)

For each fixed s,t this is entire in w. Under (1.2), uniformly for s∈I, w in the fixed disk, and t∈Σ_+ with |t|→∞,

    M_{s,t}(w)=1+O(|t|^{-1}).                    (3.2)

Here is a direct endpoint proof. Put Z=swt. Then Re Z≥c_1|t| and |Z| is bounded above and below by positive multiples of |t|. For |t|>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}); uniformly in u,

    Z_u=Z(1+u)/2+O(|t|^{-1}).                   (3.3)

In the part of (2.6) without x, substitute u=1−2p and v=1−q. The combined measures and the factor 1/2 in Φ give

    (2/π)∫_0^1∫_0^1 p^{1/2}(1−p)^{1/2}q^{−1/2}
                         (Q²+4Q+2)e^{Q−Z}dpdq,              (3.4)

where Q=Z(1−p)(1−q)+O(|t|^{-1}). The error is uniform on the full square. The quadratic term with that O(|t|^{-1}) perturbation omitted is

    (2/π)Z²∫∫p^{1/2}q^{−1/2}(1−p)^{5/2}(1−q)²
                                      e^{−Z(p+q−pq)}dpdq.   (3.5)

It equals 1+O(|Z|^{-1}) uniformly in the present complex right-half-plane sector. To see this without a complex Poisson absolute-value argument, replace the two bounded endpoint factors by 1 and p+q−pq by p+q. The endpoint-factor errors are bounded by C(p+q). For the exponential error use

    |e^{−Z(p+q−pq)}−e^{−Z(p+q)}|
       ≤|Z|pq e^{−(Re Z)(p+q)/2},               (3.6)

since p+q−θpq≥(p+q)/2 on the entire square for 0≤θ≤1. All resulting gamma-type integrals give O(|Z|^{-1}) after multiplication by Z². Extending the two separated integrals from [0,1] to [0,∞) changes them exponentially little. Their exact main value is

    (2/π)Z²[Γ(3/2)Z^{−3/2}][Γ(1/2)Z^{−1/2}]=1,             (3.7)

with the principal powers in Re Z>0.

The lower terms 4Q+2 in (3.4) give O(|Z|^{-1}) and O(|Z|^{-2}). The perturbation in Q from (3.3) changes its exponential by O(|t|^{-1}) and its polynomial by at most C(|Z|+1)|t|^{-1}; the same full-square bounds show a total O(|t|^{-1}) error. These estimates cover the entire p,q domain, including the part away from its dominant corner.

For the x part of (2.6), boundedness of σ_w and (3.3) give the normalized exponential bound

    |e^{Z_u v x−Z}|
      ≤C exp{−(Re Z)[1−x(1−p)(1−q)]}.

The bracket is at least [(1−x)+p+q]/3: it is separately at least each of the three summands, so it is at least their average. Integrating the weights p^{1/2}, q^{−1/2}, and the bounded x density supplies O(|Z|^{-3}), while the polynomial in Φ costs at most O(|Z|²). Thus the complete x contribution is O(|Z|^{-1}). This proves (3.2) with no discarded infinite tail.

Because M is holomorphic in w and (3.2) holds on a fixed larger disk, all fixed w derivatives of M−1 are also O(|t|^{-1}) on a smaller disk, with the usual Cauchy constants. In particular the estimate is a uniform analytic multiplier estimate, not merely pointwise asymptotics at real w.

## 4. A pure-exponential absolute bound for both carrier signs

There is also an unconditional bound without (1.2). For w in any fixed compact subset of C, s∈I, and all complex t,

    |S_s(e^{w·})(t)|
       ≤C(1+|t|)² exp(max{0,Re(swt)}).          (4.1)

For large |t|, (3.3) holds uniformly on the whole complex plane with the branch asymptotic to t. Each exponent in (2.6) is θswt+O(|t|^{-1}) for a real θ∈[0,1]. Its real part is therefore at most max{0,Re(swt)}+C|t|^{-1}. The polynomial Φ has size at most C(1+|t|)², the two probability measures have finite mass, and σ_w has a uniform L¹ bound. Bounded t is covered by compact convergence of the exact kernel. This proves (4.1).

The maximum with zero is essential in the claimed domain. We do not extend (3.2) to a sector where Re(wt) is negative. The estimate (4.1) is sufficient for arbitrary small-order remainder factors with either carrier sign.

## 5. Entire sublinear functions and the exact resolvent

For G∈E_σ define its Borel transform and translated resolvent by

    BG(ζ)=Σ_{n≥0}G^{(n)}(0)ζ^{−n−1},
    R_ζG(z)=Σ_{n≥0}G^{(n)}(z)ζ^{−n−1},  ζ≠0.  (5.1)

Both series converge normally on compact subsets of ζ≠0 (and compact z sets for the second). Indeed global order below one implies, for every ε>0, |G(z)|≤C_εe^{ε|z|}; Cauchy estimates on a circle of radius n/ε give |G^{(n)}(z)|≤C_ε' e^{ε|z|}sqrt(n+1)ε^n. Since ε is arbitrary, the derivative sequence has zero geometric growth rate.

The exact contour and ray formulas are

    G(z)=(1/(2πi))∮_{|ζ|=r} BG(ζ)e^{ζz}dζ,
    R_ζG(z)=∫_{0}^{∞e^{−i arg ζ}}e^{−ζu}G(z+u)du.            (5.2)

The first follows by multiplying absolutely convergent series. For the second, the global sublinear bound gives absolute convergence on that ray. The derivative estimate just given, with ε sufficiently smaller than |ζ|, permits termwise integration of the Taylor series of G(z+u); ∫e^{−ζu}u^n du=n!/ζ^{n+1}. Thus the ray integral equals (5.1), independently of the representation of arg ζ. No sector assumption is needed for these identities.

Suppose now that G is zero-free for sufficiently large z in the slightly larger sector Σ_+, and that, for some 0<ρ<1,

    |G'(z)/G(z)|≤C|z|^{ρ−1}                    (5.3)

there, uniformly on the sector. Such a bound must come from the actual factor's sector analysis; it is not a consequence of global order alone. A differentiated uniform nonzero unique-root asymptotic is one sufficient way to verify it.

On a fixed circle |ζ|=r_0>0, uniformly for z in the smaller sector Σ and |z|→∞,

    |R_ζG(z)/G(z)|≤C_{r_0},
    R_ζG(z)/G(z)=1/ζ+O(|z|^{ρ−1}).              (5.4)

Here are the whole-path estimates. Choose h>0 so small that the disk |u|≤h|z| about z stays inside Σ_+ and has |z+u| comparable with |z|. This is possible precisely because Σ has a fixed angular margin. On every initial ray segment of that length, integration of G'/G gives

    |G(z+u)/G(z)|≤exp(C|z|^{ρ−1}|u|),
    |G(z+u)/G(z)−1|
       ≤C|z|^{ρ−1}|u|exp(C|z|^{ρ−1}|u|).       (5.5)

The zero-free hypothesis ensures this integration is valid throughout that short segment. Multiplication by exp(−r_0|u|) and integration prove a uniform bound and an O(|z|^{ρ−1}) difference from the constant resolvent on the short part.

For the long part, a lower bound for G(z) follows from (5.3), rather than being left implicit. On a sufficiently large fixed-radius arc in Σ_+, G has a positive minimum modulus. Integrating (5.3) along radial segments gives |G(z)|≥c exp(−C|z|^ρ) in the smaller sector. The global E_σ upper bound then gives, for |u|≥h|z|,

    |G(z+u)/G(z)|≤C exp(C'|u|^σ+C''|u|^ρ).

The right side is subexponential in |u| and is absorbed by exp(−r_0|u|/2) after multiplication by the ray's exp(−r_0|u|), once |z| is large enough. The resulting long tail is O(exp(−c|z|)). The same holds for the omitted long part of the constant resolvent integral. This proves both estimates in (5.4). The infinite ray need not stay in Σ_+; only its explicitly short segment does.

Consequently, if m is analytic on a disk containing |ζ|≤r_0 and ||m||≤M there, the exact analytic multiplier action

    m(∂)G(z):=(1/(2πi))∮_{|ζ|=r_0}m(ζ)R_ζG(z)dζ
             =Σ_{n≥0}m_nG^{(n)}(z)             (5.6)

satisfies

    |m(∂)G(z)|≤C M|G(z)|,
    m(∂)G(z)/G(z)=m(0)+O(M|z|^{ρ−1}).          (5.7)

This is a uniform relative bound for a whole bounded analytic multiplier, not a finite Taylor truncation. Normal convergence of (5.1) and of the Taylor series of m on a smaller circle justifies (5.6).

## 6. Exact action on a completed product

For any entire G of global order below one, the exact identity is

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t} M_{s,t}(w_0+∂)G(st).       (6.1)

The meaning of the right side is (5.6), with m(ζ)=M_{s,t}(w_0+ζ). To verify it, insert the Borel contour for G into the completed input e^{w_0z}G(z). The exact pure-exponential series permits interchange with S_s on that fixed compact ζ circle, giving

    s²e^{sw_0t}(1/(2πi))∮ BG(ζ)e^{sζt}M_{s,t}(w_0+ζ)dζ.

Expanding the analytic multiplier on a smaller circle makes the contour of ζ^n BG(ζ)e^{sζt} equal G^{(n)}(st). This proves (6.1). The multiplication is completed before S_s acts; (6.1) is not a claim that S_s factors into two independent transfers.

Assume (1.2), the sector margin, and the actual G hypotheses (5.3) with its global E_σ bound. Fix r_0<R. Equations (3.2), (5.7) and (6.1) yield the uniform relative theorem

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t}G(st)[1+O(|t|^{-1})],        (6.2)

for s∈I and t in Σ. Indeed apply the first estimate of (5.7) to m=M−1, whose whole circle norm is O(|t|^{-1}). A slightly stronger recorded identity is

    S_s[e^{w_0·}G](t)/(s²e^{sw_0t}G(st))
       =M_{s,t}(w_0)+O(|t|^{ρ−2}),              (6.3)

by the second estimate of (5.7) applied to the same m. The scale st has the same angular sector and comparable modulus uniformly on I. These are full-product results, including all derivative orders in the multiplier and the complete translated resolvent tail.

Neither (6.2) nor (6.3) asserts the required nonzero/logarithmic-derivative properties for an as-yet unanalyzed cubic factor. Those hypotheses remain explicit interfaces to the separate ideal/actual sector proof.

## 7. Absolute completed bounds for arbitrary E_7 remainders

No lower bound, zero-free sector, or logarithmic-derivative estimate is needed for the following statement. Let G∈E_σ, 0<σ<1, and let w_0 range over any fixed compact subset of C. Then for s∈I and every complex t,

    |S_s[e^{w_0·}G](t)|
       ≤C(1+|t|)²
          exp(max{0,Re(sw_0t)}+C'(1+|t|)^σ).    (7.1)

The constants are uniform for any family G with uniform global E_σ constants.

To prove it, use the ray representation BG(ζ)=R_ζG(0). For r=|ζ|≤1, Young's elementary maximization bound A u^σ−ru/2≤C r^{−σ/(1−σ)} gives

    |BG(ζ)|≤(C/r)exp(C' r^{−σ/(1−σ)}).          (7.2)

In the exact completed Borel formula before normalization, choose the circle radius r_t=c_0(1+|t|)^{σ−1}, with any fixed sufficiently small c_0>0. All w_0+ζ stay in a fixed compact set. The pure bound (4.1) and

    max{0,Re(s(w_0+ζ)t)}
       ≤max{0,Re(sw_0t)}+s|ζ||t|

bound the integrand. The contour length cancels the 1/r_t in (7.2), and both r_t|t| and r_t^{−σ/(1−σ)} are O((1+|t|)^σ). This proves (7.1) without an absolute-value estimate on a complex Poisson tail.

For σ=1/7 the required contour radius is proportional to (1+|t|)^{−6/7}. The theorem applies to w_0=±izq with z in any fixed finite positive set and q in any compact [δ,1]. Multiplying G by a fixed polynomial preserves its E_σ class after adjusting constants, so polynomial carrier factors are also covered. Integration over a finite measure of carrier parameters is legitimate when the E_σ bounds and parameter ranges are uniform; it follows from the same entire-kernel bounds and finite total variation.

This absolute theorem controls an exact carrier times a small-order entire remainder. It does not silently replace an arbitrary standing function by a pure carrier, or show that multiplication and transfer preserve E_7 without the displayed carrier factor.

## 8. Scope and dependencies

The proof is self-contained at the level of entire functions, elementary beta integrals, and the exact derivative-Legendre definition of S_s. The exact pure kernel agrees with the complete geometric operator in the earlier localized-output proof; no numerical truncation or native verdict is used. The working actual-contrast file was read to determine the required interface, not accepted as a proved final asymptotic.

The unconditional conclusions are the pure-exponential analytic estimate (3.2), its both-sign bound (4.1), the resolvent estimates under the explicitly stated G hypotheses, the exact completed-product action (6.1), and the arbitrary E_σ completed bound (7.1). Relative transfer (6.2) requires the stated global entire and larger-sector zero-free logarithmic-derivative hypotheses. The separate ideal cubic Watson theorem, actual D/Q analysis, completed Mellin output integration, and final two-radius/# contrast have not been supplied by this interface alone. The original unrestricted fixed-plane obstacle uniqueness Goal remains unresolved.

```


# Complete accompanying file: DERIVATIVE_COROLLARY.md

```text
# Derivatives of the completed relative remainder

Use exactly the hypotheses of the relative theorem in `COMPLETED_SECTOR_TRANSFER.md`, including the strict angular margin Σ⊂interior(Σ_+). Choose an intermediate closed sector Σ' with Σ⊂interior(Σ') and Σ'⊂interior(Σ_+). The same relative proof applies on Σ', because its short translation disks still lie in Σ_+.

For s∈I define at sufficiently large t in Σ'

    E_s(t)=S_s[e^{w_0·}G](t)/(s²e^{sw_0t}G(st))−1.

Its numerator is entire, and its denominator is nonzero in that region by the zero-free hypothesis for G; hence E_s is holomorphic there. The complete relative theorem gives |E_s(t)|≤C/|t| uniformly in s and in Σ'. For t∈Σ and sufficiently large |t|, a disk of radius h|t| lies in Σ' and still satisfies the zero-free large-modulus condition, with h>0 independent of s,t. Cauchy's derivative estimate therefore gives, for every fixed nonnegative integer m,

    |∂_t^m E_s(t)|≤C_m |t|^{−m−1}

uniformly for s∈I and t∈Σ. Thus all fixed t derivatives of the completed relative error are controlled on the smaller sector. This conclusion concerns derivatives of the normalized ratio, not an unjustified termwise truncation of an infinite multiplier.

The same nested-sector argument gives t derivatives of M_{s,t}(w)−1 when w lies in a fixed smaller disk satisfying the uniform positive-real-part condition. No new ideal Watson or physical hypothesis is discharged by this elementary corollary.

```


# Complete accompanying file: MU_SYMBOL_RECURRENCE.md

```text
# Exact standing DtN symbol from a spherical recurrence

Independent supplementary proof, final_scope_audit, GPT-6 Astra/ultra.
This discharges the mu-symbol premise in the angular-closure proof
without differentiating a localized asymptotic remainder in radius.
It does not change any frozen source or supply an obstacle theorem.

Fix a real R>0 and wavenumber one. Let y_l be the spherical Neumann
function and define D_l=(2l-1)!! and

    U_l(R)=-R^(l+1)y_l(R)/D_l.

Use the complete actual Bessel-symbol result: the sequence U_l belongs
to the real localized Laplace class M with limiting constant one.
Here membership means that one real-entire density rho gives, for
every fixed L>0,

    z_l=c+integral_0^L rho(y)e^(-ly)dy+O_L(e^(-Ll)).

The supplied complete class proof establishes closure under fixed
shifts, products, and inverses when c is nonzero, with the full integer
remainder and a consistent density on every finite interval. The
following argument uses precisely these operations, not a formal
coefficient expansion. Since U_l tends to one, y_l(R) is nonzero for
all sufficiently large l.

For that tail define mu_l=y_l'(R)/y_l(R). The exact spherical recurrence
and the ratio of the two normalizations give

    y_l'(R)=y_(l-1)(R)-(l+1)y_l(R)/R,
    mu_l+(l+1)/R=y_(l-1)(R)/y_l(R)
       = [D_(l-1)/D_l] R U_(l-1)(R)/U_l(R)
       = R/(2l-1) U_(l-1)(R)/U_l(R).                    (1)

The minus signs in both normalized y functions cancel; there is no
extra minus sign or power of R. The recurrence also follows directly
from differentiating the usual spherical finite formula; equivalently
it is the y instance of the standard spherical derivative recurrence
[DLMF 10.51.2](https://dlmf.nist.gov/10.51.E2), whose containing HTML
page was opened and the displayed formula and n>=1 range checked in
this review. The tail here lies within that range.

The ratio U_(l-1)/U_l is in M and has constant one. The rational factor
R/(2l-1) has zero constant and exact density

    rho_R(y)=(R/2)exp(y/2),

because its full Laplace integral equals R/[2(l-1/2)] for l>1/2.
Restricting that integral to [0,L] leaves exactly an O_L(e^(-Ll))
remainder. Product closure therefore shows

    M_l:=mu_l+(l+1)/R is in M,
    its atom is zero, and its density at zero is R/2.    (2)

Indeed the density of the product is rho_R plus the convolution of
rho_R with the zero-constant part of the ratio; that convolution
vanishes at zero. No information about a radial derivative of the
original U density is needed.

For any fixed integer j, shifting M_l to M_(l+j) multiplies its
density by exp(-jy). Its value at zero remains R/2. Consequently for
fixed j,k the difference M_(l+j)-M_(l+k) has zero atom and density
value zero, together with the full local representation. In particular

    mu_l-mu_(l+2)=2/R + (M_l-M_(l+2)),

and the bracket has zero atom and first density zero. Multiplication
by 2/(2l+3) therefore gives zero atom and first density 2/R. This is
exactly the h=0 D-commutator value used in the angular proof. Statements
about larger shifts in its summed tails use the same shift formula,
whose complex-disk norm costs exp(|j|L), as recorded there.

All assertions concern the eventually nonzero tail. Fixed finite
exceptions are assigned the real conventions already specified in the
standing model. Such alterations do not affect M membership, and a
finite alteration of the diagonal mu changes the associated angular
functions by finite polynomials. No division is made at a finite
zero of y_l, and no extra nonresonance assumption has been introduced.

The complete dependency for M and U is ACTUAL_BESSEL_SYMBOLS_v3.md,
SHA256 9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968.
The recurrence and normalization yield all new assertions (1)-(2)
above; no native verdict, numerical truncation, or additional
formalization is used.

```


# Complete accompanying file: proof.md

```text
# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.

## 6. Exact angular kernel and reflected-sector estimate

The following complete ideal kernel identity is given in Section 6 of the first-Born source and is repeated here to specify precisely the angular dependence. Put n=l−2,

    dμ(u)=8(1−u²)^{3/2}du/(3π),  −1≤u≤1,
    B(z)=(1/3)Σ_{ω³=1}exp(3ω z^{1/3}),
    P_7(n)=n(n−1)(2n−1)(n+1)(n+2)(n+3)(n+4)/48,
    H(z)=P_7(z∂_z) E[B(zU_1U_2U_3)],            (6.1)

where the independent beta variables have parameter pairs (1/3,1/6), (2/3,5/6), (1,1/2). The sum of three exponentials is single-valued entire. Its coefficients follow from (3n)!=3^{3n}n!(1/3)_n(2/3)_n. The beta moments and

    P_{n+2}''(t)=3(5)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u)

then verify the identity by absolutely convergent series. In particular for x∈[0,1],

    K_{R,x}(t):=Σ_{l≥4}p_l g_{R,l}x^lP_l''(t)
       =−3γ_R x² ∫ H(−iχ_R³x[t+u sqrt(t²−1)]/8)dμ(u).        (6.2)

The x² factor is necessary because l=n+2. In general K_{R,x}(t) is not K_{R,1}(xt); no such false factorization is used.

Let h(z)=3 max_{w³=z}Re w. From (6.1), uniformly on the whole plane,

    |H(z)|≤C(1+|z|)^{7/3}exp(h(z)).             (6.3)

Indeed h(z)≥0, scaling its argument by U_1U_2U_3∈[0,1] cannot enlarge h, and P_7 contributes only a fixed polynomial in z^{1/3}. Also

    h(z+η)≤h(z)+3|η|^{1/3}.                     (6.4)

For any root w of z+η, the product of its three distances from the roots of z is |η|; at least one distance is ≤|η|^{1/3}. Taking real parts proves (6.4), with no branch choice.

For |t|=r>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}), so t+u sqrt(t²−1)=(1+u)t+O(r^{−1}) uniformly in u. Fix any φ_0<π/2 and write t=r exp(i(−π/2+φ)), |φ|≤φ_0. Equations (6.3)–(6.4) give, uniformly in x∈[0,1],

    |K_{R,x}(t)|≤C(1+r)^M
       exp{3(χ_R³x/4)^{1/3} r^{1/3}
                         cos[(π−|φ|)/3]+C r^{−1/3}}.        (6.5)

All constants can be chosen uniformly on this fixed closed reflected sector. At bounded r they can simply be enlarged.

Apply (5.7) coefficientwise in the entire series. On compact t sets the interchange with the finite signed measure is justified by absolute convergence. The exact result is

    W_R^0(t)=∫_[δ,1]K_{R,x}(t)dμ_{R,δ}(x)+E_{R,δ}(t)+P_R(t), (6.6)

where P_R is the fixed finite-mode polynomial. Absolute summation of the full angular expansion, including all lower Legendre terms, gives

    |E_{R,δ}(t)|≤C_δ(1+r)^M
               exp{3(χ_R³δ/4)^{1/3}r^{1/3}+o(r^{1/3})}.     (6.7)

One can obtain this directly from (6.2) with its argument replaced by the positive bound χ_R³δ(2r+1)/8: the ideal coefficients are nonnegative, and |P_l''(t)| is bounded by its complete Gegenbauer integral. Thus the arbitrary sign of the tail ε does not matter. The independent error function in (6.7) belongs to E_3 and therefore also E_2, with an arbitrarily small order-1/3 growth constant obtained from its explicit triple-factorial prefactor. This is not an inference that a generic arbitrary-small exponential-type error has lower order. Multiplication by a standing exponential-type factor and transfer of the completed product do not automatically preserve this smaller class.

Choose any fixed δ<1/8. Then the exponent in (6.7) is strictly smaller than the right side of (6.5) at x=1 throughout this reflected sector, since cos[(π−|φ|)/3]≥1/2. The finite total variation in (6.6) and (6.5) prove the unconditional uniform bound

    limsup_{r→∞} r^{−1/3} log|W_R^0(r e^{i(−π/2+φ)})|
       ≤3(χ_R³/4)^{1/3}cos[(π−|φ|)/3].          (6.8)

Uniformity means that for every η>0 a constant C_η gives the corresponding bound with η added to the coefficient of r^{1/3}, simultaneously for |φ|≤φ_0. In particular

    limsup_{T→∞}T^{−1/3}log|W_a^0(−iT)|≤(3/2)(b⁴/(4a))^{1/3},
    limsup_{T→∞}T^{−1/3}log|W_b^0(−iT)|≤(3/2)(b³/4)^{1/3}.    (6.9)

This is a result for the actual first-radiation formula. The sign-alternating O(1/l) countertest in the first-Born source does not belong to the same symbol class with the asserted positive-support representation and small geometric error, and therefore does not invalidate (6.8).

**Full-field corollary.** The complete first-Born theorem proves W_R−W_R^0∈E_7, that is, |W_R(t)−W_R^0(t)|≤C exp(A(1+|t|)^{1/7}). Its logarithm divided by r^{1/3} tends uniformly to zero. Since the bound in (6.8) has a strictly positive coefficient throughout the stated sector, the same uniform bound (6.8), including (6.9), holds for the complete actual W_R. This corollary uses the full first-Born remainder proof and its dependencies, not a verifier verdict. It does not alter the explicit-symbol proof for W_R^0.

## 7. Exact interface for an ideal one-root Watson theorem

This section is conditional, and is not needed for (5.7) or (6.8). It precisely states how the endpoint atom would pass an ideal asymptotic to the actual function.

Suppose on a fixed closed sub-sector strictly to one side of the reflected Stokes ray, the ideal K_{R,1}(t) is eventually nonzero, has a lower bound r^{−M}exp(c_0 r^{1/3}) for some c_0>0, and the completed ideal angular kernels obey, for some δ>0 and c,C>0,

    |K_{R,x}(t)/K_{R,1}(t)|
          ≤C exp[−c r^{1/3}(1−x)]  for δ≤x≤1.   (7.1)

Assume this same δ also satisfies 3(χ_R³δ/4)^{1/3}<c_0. Equivalently, an ideal theorem valid on every compact scaling interval may first supply such a δ and then (7.1) on that interval. No estimate on a smaller unassumed interval is used.

A usual uniform one-root Watson formula, including the Mellin scaling x, implies these conditions. They are stated here as conditions to be proved by the ideal-kernel analysis, not as consequences of a coefficientwise O(1/l) asymptotic.

Under (7.1), (5.7) gives

    W_R^0(t)/K_{R,1}(t)=1+O(r^{−1/3}).          (7.2)

To prove it, isolate the atom of mass 1 at x=1. On [1−η,1] the remaining density is bounded, and the integral of the right side of (7.1) is O(r^{−1/3}). All other atoms and density are separated from 1, so their finite total variation contributes an exponentially small ratio. Use the same δ specified in the hypothesis, which already satisfies 3(χ_R³δ/4)^{1/3}<c_0; the full geometric remainder in (6.7) and finite polynomial are then exponentially smaller than the assumed ideal lower bound. The same argument is uniform throughout the fixed sub-sector. The same ratio estimate holds with W_R in place of W_R^0 when the full-field E_7 remainder just stated is included, because it is exponentially small relative to the assumed ideal lower bound. No derivative estimate for (7.2) is asserted without an additional holomorphic-sector argument.

Thus the symbol analysis supplies both an unconditional reflected upper bound and a precise endpoint-preserving interface. The uniform ideal Watson theorem, its differentiated version if needed, and the actual completed two-radius/# contrast remain separate tasks. In particular (6.8) alone proves neither a nonzero leading contrast nor the full second-order obstruction.


# Complete accompanying file: FIRST_ENDPOINT_COEFFICIENTS.md

```text
# Exact first endpoint densities of the actual normalized symbols

This companion uses the exact definitions and full local Mellin algebra of `ACTUAL_BESSEL_SYMBOLS_v2.md` (and its wording/corollary successor `_v3`). It is a sequence/density calculation. It does not infer a reflected asymptotic merely from a coefficientwise expansion.

If z∈M has limit c and local Laplace density ρ, then for any fixed L>0 integration by parts, with the bounded derivative on [0,L], gives

    z_l=c+ρ(0)/l+O(l^{-2}).                     (1)

For z∈S the terms r^l with r<1 are exponentially small, and (1) holds with the endpoint density of its r=1 part. Thus its coefficient of 1/l is exactly the signed Mellin density at x=1. It is not an untracked asymptotic-error parameter.

The complete normalized Bessel densities in Section 3 give

    U_l(R)=1+R²/(4l)+O(l^{-2}),
    J_l(R)=1−R²/(4l)+O(l^{-2}).                 (2)

At y=0, multiplication of two symbols adds their first density values when both limits are 1, inversion negates that value, and any fixed integer shift leaves it unchanged. These facts follow directly from the convolution and Volterra formulas, since the convolution density vanishes at y=0.

Let D=b²−a². In the notation of the full proof, the actual first endpoint values are therefore

| Normalized symbol with limit 1 | Density at x=1, equivalently coefficient of 1/l |
| --- | --- |
| V_l=U_l(b)/U_l(a) | D/4 |
| E_l^*=(V_{l−2}−ξ²V_l)/(1−ξ²) | D/4 |
| B_l^*=J_l(b)−ξ^{2l+1}V_lJ_l(a) | −b²/4 |
| v_l^*=B_l^*/U_l(a) | −(a²+b²)/4 |
| s_l^*=[B_{l−2}^*+b²r_lB_l^*]/E_l^* | (a²−2b²)/4 |
| i_l^*=I_l/g_{a,l} | (a²−4b²)/4 |
| h_{a,l}=w_{a,l}^0/g_{a,l} | (a²−4b²)/4 |
| h_{b,l}=w_{b,l}^0/g_{b,l} | −3b²/4 |

Here is the full order check in the only nontrivial row. The second term in the braces of exact formula (5.3) is O(l^{-2}), the third O(l^{-6}), the fourth O(l^{-8}), and the last two are polynomially bounded times ξ^{2l}. Therefore only v_{l−2}^*s_{l−2}^*/E_l^* contributes to the first endpoint density. Its value is

    −(a²+b²)/4+(a²−2b²)/4−(b²−a²)/4
      =(a²−4b²)/4.

The exact ideal ratio R_l in (5.5) is O(l^{-6}); consequently passing from i^* to h_a changes no first density. The extra term in the second line of (5.6) is O(l^{-7}). Multiplication by V adds D/4, giving the h_b value −3b²/4. The rational factor d_{l−2} is already part of the exact ideal g; it has not been expanded a second time.

There is an exact matching first density in the other outer sequence appearing in the source's plane/radiation comparison. Set

    f_{b,l}^0=ν_l(s_l^0+s_{l+2}^0),
    f_{b,l}^{id}=ξ^{l+1} Cβ^l/D_{l−1},
    J_{b,l}^0=1/[b² y_l(b)²],
    J_{b,l}^{id}=b^{2l}/D_l².

Then

    f_{b,l}^0/f_{b,l}^{id}
       =V_l[s_l^*+A_{l+2}s_{l+2}^*]
       =1−b²/(4l)+O(l^{-2}),
    J_{b,l}^0/J_{b,l}^{id}=U_l(b)^{-2}
       =1−b²/(2l)+O(l^{-2}).

Their product has first density −3b²/4, exactly the same as w_{b,l}^0/g_{b,l}. Each normalized sequence also belongs to the full positive-support local Mellin class; this equality is therefore an equality of actual endpoint densities. It does not assert equality of the complete symbols or cancellation of a completed angular load. The angular conversion, differentiated operators, and final two-radius/# contrast require their own analysis.

All displayed expansions follow from exact local densities with O(l^{-2}) remainders and the retained geometric terms. No numerical samples, native verdict, or arbitrary O(1/l) sequence is used.

```


# Complete accompanying file: proof.md

```text
# Actual first radiation term with full fifth- and seventh-factorial errors

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New continuation008 derivation. This file does not modify the frozen
localized-transfer proof. No native verification was started here.

This calculation concerns the specified actual infinite solution HS=q.
It separates its phase-preserving error into A5 and its phase-changing
error after the explicit first radiation term into A7. It then substitutes
these exact estimates into the actual completed even load. In particular
the first radiation load is explicit in the real comparison Bessel data;
it no longer contains the unknown inverse H. The remaining errors are
kept after multiplication and output transfer. They are not all E7.

## 1. Exact scalar system and the real standing comparison

Use the fixed M33/M35 data, k=1, d=e_z, first two j_1 zeros a<b,
xi=a/b, beta=b^2/a, h_l=j_l+i y_l and tau_l=h_l(b)/h_l(a).
Let p_l=(-i)^l and normalize the exact and standing tail sequences by

    S_l=p_l s_l,  S_l^0=p_l s_l^0,  l>=2.

The standing s_l^0 are real. For all sufficiently large l the actual
M35 values are nu_l=y_l(b)/y_l(a), and define

    e_l^0=nu_l-nu_(l-2),
    Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a),
    eta_l=Re(tau_l)-nu_l,  t_l=Im(tau_l),
    d_l=l(l-1)/(2(2l+1)).                          (1.1)

All denominators in (1.1) are nonzero in the sufficiently large tail.
The exact prescribed finite standing conventions are retained; every
new sequence formula below is assigned any fixed finite real values
at the remaining indices. Such finite assignments will be included in
the error classes, not confused with a change to the actual solution.

The full M35 bounds give e_l^0 bounded below in absolute value by
c xi^(l-1), and s_l,s_l^0 in A1, s_l-s_l^0 in A3. Here Ar means the
sequence bound C A^l/(l!)^r; fixed shifts, polynomial/geometric factors,
finite changes and division by e_l^0 preserve each such class.
The standing equation at all sufficiently large l is exactly

    e_l^0 s_l^0=-(Delta_(l-2)+Delta_l)/2.          (1.2)

Normalize the actual full equation before dividing it by its complex
diagonal. Since p_(l-2)=p_(l+2)=-p_l, the M33 equation is exactly

    [e_l+d_l delta_l+d_(l-2)delta_(l-2)]s_l
      +d_(l-2)delta_(l-2)s_(l-2)
      +(1+d_l)delta_l s_(l+2)
         =-[R_(l-2)+R_l],                         (1.3)

where e_l=tau_l-conj(tau_(l-2)), delta_l=2i t_l and
R_l=[j_l(b)-conj(tau_l)j_l(a)]/2. Thus

    e_l=e_l^0+eta_l-eta_(l-2)+i(t_l+t_(l-2)),
    R_l=Delta_l/2-eta_l j_l(a)/2+i t_l j_l(a)/2.   (1.4)

The signs in (1.3) are relevant: both off-diagonal entries become
positive after the p_l normalization.

Define the real, local, three-term operator

    (Q_w z)_l=[(1+2d_l)w_l+(1+2d_(l-2))w_(l-2)]z_l
         +2d_(l-2)w_(l-2)z_(l-2)
         +2(1+d_l)w_l z_(l+2).                    (1.5)

Writing s_l=x_l+i z_l with real x_l,z_l, (1.3) gives the exact two
real equations

    (e_l^0+eta_l-eta_(l-2))x_l-(Q_t z)_l
       =-(Delta_(l-2)+Delta_l)/2
                      +[eta_(l-2)j_(l-2)(a)+eta_l j_l(a)]/2,
    (e_l^0+eta_l-eta_(l-2))z_l+(Q_t x)_l
       =-[t_(l-2)j_(l-2)(a)+t_l j_l(a)]/2.         (1.6)

## 2. The full first radiation term

The exact radial identities sharpen a point that is lost in a general
complex O(A2) bound:

    eta_l=Delta_l j_l(a)/|h_l(a)|^2 in A4,
    t_l=v_l/[1+(j_l(a)/y_l(a))^2],
    v in A2,  t-v in A6.                          (2.1)

Indeed j_l(a)/y_l(a) is A2, its square is A4, and 1 divided by one
plus that nonnegative square is bounded by one. The identities follow
by multiplying tau by conj(h_l(a))/conj(h_l(a)). All finite exceptions
are harmless for the sequence claims.

Define the explicit real sequence

    I_l=-{(Q_v s^0)_l
             +[v_(l-2)j_(l-2)(a)+v_l j_l(a)]/2}/e_l^0. (2.2)

It belongs to A3: each displayed product contains one A2 factor and
one A1 factor, and the diagonal denominator is only geometric.

**Theorem 2.1.** For the exact bounded M33 solution, not a truncation,

    Re s-s^0 in A5,
    Im s-I in A7.                                (2.3)

**Proof.** M35 supplies x in A1 and z in A3, because s^0 is real and
s-s^0 is A3. Subtract (1.2) from the first equation of (1.6), and divide
by e_l^0. The three types of resulting terms are eta times j_l(a),
eta times x, and Q_t z. The first two are A4 times A1 and the last
is A2 times A3. Every term is A5. Thus x-s^0 is A5.

For the second equation of (1.6), subtract (2.2) after division by e_l^0.
The complete difference has only the terms

    -(Q_t(x-s^0))_l/e_l^0,
    -(Q_(t-v)s^0)_l/e_l^0,
    -[(t-v)_(l-2)j_(l-2)(a)+(t-v)_l j_l(a)]/(2e_l^0),
    -(eta_l-eta_(l-2))z_l/e_l^0.                  (2.4)

Their classes are respectively A2*A5, A6*A1, A6*A1 and A4*A3,
all A7. Formula (2.4) includes the exact diagonal and source errors;
there is no unestimated inverse H or omitted tail. QED.

For Y_l=S_l-S_(l+2)=p_l(s_l+s_(l+2)), put

    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0.           (2.5)

Writing alpha_(R,l)=p_l(f_(R,l)+i w_(R,l)), with both sequences real,
the actual boundary fields satisfy

    f_(a)-f^0 in A5,
    f_(b)-nu f^0 in A5,
    w_(a)-w_(a)^0 in A7,
    w_(b)-w_(b)^0 in A7.                          (2.6)

For the outer identity, use alpha_b=tau alpha_a and (2.1),(2.3).
For example the imaginary difference consists of nu times an A7 error,
eta times an A3 factor, t times the A5 real error, and (t-v) times A1;
all are A7. The real differences are A5 by the same exact multiplication.

This also gives the exact first radiation term in the pair mismatch:

    w_(b)-nu w_(a)=v f^0+an A7 sequence.          (2.7)

The leading source in (2.7) is not arbitrarily prescribed radiation.
It is fixed by the same coefficient-one incident field through s^0.

## 3. Actual leading coefficient and its two radial scales

Let C=xi/[2b^2(1-xi^2)]>0, as in the complete M33 tail consequence.
From the exact real comparison formulas and elementary Bessel series,

    s_l^0=C beta^l/(2l-3)!! [1+O(1/l)],
    v_l=a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    e_l^0=-(1-xi^2)xi^(l-1)[1+O(1/l)].           (3.1)

The factors are eventually positive except e_l^0, which is negative.
The ratio s_(l-2)^0/s_l^0 is of order l^2 and the ratio v_(l-2)/v_l
is of order l^4. Inspection of every term in (2.2) shows that

    I_l=-2d_(l-2)v_(l-2)s_(l-2)^0/e_l^0
                                               [1+O(1/l)]. (3.2)

Here is the comparison of the remaining terms. The term
(1+2d_(l-2))v_(l-2)s_l^0 is smaller by O(l^-2), the terms with v_l
are smaller by at least O(l^-4), and the source v_(l-2)j_(l-2)(a)
has, relative to the displayed main term, a polynomial factor times
xi^(2l), since j_(l-2)(a)/s_(l-2)^0 is a polynomial factor times
(a/beta)^l=xi^(2l). The unshifted source is smaller still. Finite low
indices do not affect (3.2). This verifies the dominance against the
whole finite formula (2.2), not only one term selected from it.

Put chi_a^3=b^4/a and gamma_a=2bC/(1-xi^2)>0. Substituting (3.1)
into (3.2) gives

    I_l=gamma_a d_(l-2) chi_a^(3(l-2))
            /[(2l-7)!!(2l-5)!!(2l-3)!!] [1+O(1/l)]. (3.3)

Also I_(l+2)/I_l=O(l^-6), so w_(a,l)^0 has the same asymptotic.
The A7 error in (2.6) divided by (3.3) tends to zero faster than any
inverse power, even if its geometric constant is larger. Thus (3.3)
is a true asymptotic for the actual w_(a,l), not just its comparison.

At the outer sphere, the v_l f_l^0 term in (2.5) divided by nu_l I_l
is O(l^-7). Consequently

    w_(b,l)=nu_l I_l[1+O(1/l)].                   (3.4)

The outer triple-factorial scale is chi_b^3=xi chi_a^3=b^3.
Equations (3.3),(3.4) are actual leading coefficients. They do not, by
themselves, give asymptotics on a reflected ray: a separate countertest
in Section 6 identifies the precise danger in making that inference.

They do give a forward-ray theorem for the actual phase-changing fields
W_R defined in Section 4:

    lim_(T->infinity) T^(-1/3)log|W_a(iT)|
                                  =3(b^4/(4a))^(1/3),
    lim_(T->infinity) T^(-1/3)log|W_b(iT)|
                                  =3(b^3/4)^(1/3). (3.5)

Here is a full-tail justification. Put n=l-2. At iT all terms in
p_l P_l''(iT) have negative real phase. For the ideal main coefficient
in (3.3), its leading angular coefficient, apart from gamma_a, is

    4^(-n) n(n-1)(2n-1)(2n+3)
                          /[2 n!(1/2)_n(3/2)_n]. (3.6)

It differs from 4^(-n)/(n!)^3 only by a positive factor bounded above
and below by fixed powers of n+1. The exact lower angular terms multiply
it by a factor between 1 and exp((n+2)/(2T^2)), by the finite Legendre
formula. Thus the positive sum with x=chi_a^3 T/4 has logarithm
3x^(1/3)+o(T^(1/3)): the single term n=floor(x^(1/3)) gives the lower
bound by the elementary factorial estimate; the upper bound follows
by absorbing a polynomial into exp(epsilon n) and summing
sum x^n/(n!)^3<=exp(3x^(1/3)). The angular multiplier does not change
the limit. The O(1/l) error in (3.3) is uniformly small on the full
tail, and finitely many initial terms are polynomial. Hence the actual
sum cannot cancel the positive comparison. Formula (3.4) gives the
outer limit in the same way. Both actual fields are eventually nonzero
on the forward ray. This proof does not evaluate either reflected field.

## 4. Substitution into the actual even completed load

To avoid confusion with the physical plane residual G_R, use W_R for
the radiation part of K. Define the antilinear involution
Jf(t)=f#(-t). A function is called phase preserving here only to mean
Jf=f; no sign of its values or coefficients is meant.

Decompose the exact actual K as

    K_R=F_R+i W_R,  JF_R=F_R, JW_R=W_R.

By (2.6), F_R-K_R^0 is E5. The explicit first radiation functions

    W_R^0=sum_(l>=2)p_l w_(R,l)^0 P_l''           (4.1)

satisfy W_R-W_R^0 in E7. Here (2.2),(2.5) completely specify the tail;
arbitrary fixed finite assignments are included in the errors.

Let mu_(R,l)=y_l'(R)/y_l(R) in the sufficiently large tail, with the
fixed real finite convention, and define the real diagonal operators
mu^(0),mu^(2) in the P_l and P_l'' bases. Put

    D_R^0 f=mu_R^(0)((1-t^2)f)-(1-t^2)mu_R^(2)f,
    J_(R,l)^0=1/[R^2 y_l(R)^2],
    Q_R^0 f=(J_R^0)^(0)((1-t^2)f)
                            +(1-t^2)(J_R^0)^(2)f. (4.2)

Fixed finite real values may again be used where necessary. Write the
actual radial logarithmic derivative C_R+i J_R. Its exact Wronskian
identities yield

    C_R-mu_R in A4,   J_R-J_R^0 in A6.           (4.3)

The first follows from C-mu=-j/(R^2 y |h|^2). The second follows from
J=J^0/[1+(j/y)^2]. Let D_R,Q_R denote the same operators as (4.2)
with C_R,J_R respectively.

The plane residual has the exact decomposition

    G_R=F_R^p+i W_R^p,   JF_R^p=F_R^p, JW_R^p=W_R^p.

Its comparison functions are the existing M35 G_R^0 and the new

    W_R^{p,0}=-sum_(l>=0)(2l+1)i^l j_l(R)
                                      P_l/[R^2 y_l(R)^2]. (4.4)

All finite exceptions are assigned fixed real coefficients. Directly
from -i/h=(-y-i j)/|h|^2 one obtains

    F_R^p-G_R^0 in E5,  W_R^p-W_R^{p,0} in E7.   (4.5)

The actual H=P-(1-t^2)L# is exactly

    H=D_R K# +i Q_R K# +G_R.

Its phase-preserving components are therefore

    H_F=D_R F# +Q_R W# +F^p,
    H_W=-D_R W# +Q_R F# +W^p,
    H=H_F+i H_W.                                 (4.6)

For any phase-preserving Z, Im_# Z is odd, while
Ev Im_#(iZ)=Ev Z. Hence the exact actual even load is

    Ev q_R=-Ev{
        -F_R D_R W_R# +W_R D_R F_R#
        +F_R Q_R F_R# +W_R Q_R W_R#
        +F_R W_R^p +W_R F_R^p}/kappa_R.           (4.7)

Define its explicit first radiation approximation by

    q_R^{B}=-Ev{
        -K_R^0 D_R^0(W_R^0)# +W_R^0 D_R^0(K_R^0)#
        +K_R^0 Q_R^0(K_R^0)#
        +K_R^0 W_R^{p,0} +W_R^0 G_R^0}/kappa_R.  (4.8)

**Theorem 4.1.** The exact difference Ev q_R-q_R^B is a sum of an
E3 function and finitely many products U_j V_j, where U_j is one of
the explicit standing exponential-type functions or their real radial
transforms, and V_j is E7. In particular it is not asserted to be E3
or E7 after those products are formed.

**Proof.** Insert F=K^0+E5 and W=W^0+E7 in (4.7). In the first two
terms, a real-field error E5 multiplied by a radiation field E3 is E3.
A radiation error E7 multiplied by a standing function or its D-transform
has the stated retained form. Changing D to D^0 on W^0 produces A4*A3,
hence an E7 function, which may multiply K^0; changing D on K^0 produces
A4*A1= A5, which multiplies W^0 and is E3.

For F Q F#, the outer real error E5 times the J-smoothed A3 factor is
E3. Smoothing the inner E5 error gives A2*A5=A7, and changing J to
J^0 on K^0 gives A6*A1=A7; both may multiply K^0 and are retained.
The term W Q W# is E3 times E5, hence E3. Finally (4.5) makes the plane
terms have exactly the same two possibilities: products of E5 with E3,
or a standing E1 function times E7. Real angular transforms, the B-tail
operator, polynomial factors, # and Ev preserve the stated sequence
classes. All terms of the finite expansion have now been accounted for.
QED.

Consequently the actual completed even defect has the exact form

    Ev N=Pi(V q_a^B-q_b^B)+E3
         +a finite sum of Pi V(U_j V_j) and Pi(U_j V_j), (4.9)

with V_j in E7. The pure (T-V)q_a error is E5 and has been included
in E3. Formula (4.9) keeps V on completed products. The frozen localized
Mellin--Gegenbauer formula applies to every displayed completed term.
There is no claim that V of such a product factors or has a reflected
sector bound merely from its global exponential-type bound.

## 5. What the actual leading calculation suggests, not yet an asymptotic

The true coefficient result (3.3) identifies the candidate first
reflected radiation saddle at scale chi_a^3=b^4/a. After geometric
compression its scale is b^3, matching the actual outer radiation.
The two displayed terms in (4.8) which are potentially most relevant
on a forward carrier sector are the real-DtN commutator and
W_b^0 G_b^0. The relevant plane factor has the actual forward asymptotic

    (G_R^0)#(iT)=2T exp(RT)[1+O(1/T)].            (5.1)

To check (5.1), its coefficient after # is
-(2l+1)(-i)^l/[R^2y_l(R)]. Replace -1/y_l(R) by
R^(l+1)/(2l-1)!![1+O(1/l)], and use the positive finite Legendre
expansion at iT. Since the leading coefficient c_l obeys
c_l/(2l-1)!!=1/l!, the main sum is
R^-1 sum(2l+1)(RT)^l/l!=(2T+1/R)exp(RT).
The full angular multiplier is between 1 and exp(l/(2T^2)), so its
relative effect is O(1/T). The O(1/l) coefficient error has relative
effect O(1/T) by the same full Poisson-tail estimate used in M37; finite
initial terms are polynomial. This proves (5.1). Thus the outer factor
has exponent b, whereas its inner counterpart has the smaller exponent a.

This observation does not yet prove outer dominance. To do so requires
a reflected-sector expansion of W_R^0 and its D-transforms with a
remainder uniform under the two completed-product transfer integrals.
The true O(1/l) coefficient asymptotic (3.3) is insufficient for that
step. Section 6 gives an exact obstruction to using just such an error.
The exact first radiation formula (2.2), rather than a chosen error
sequence, is available for the further calculation.

## 6. Explicit reflected-ray countertest to the missing error inference

This test uses exactly the shifted angular main kernel in (3.3), not an
unrelated factorial order. Let chi>0, gamma>0, n=l-2, and put

    a_l=gamma d_(l-2) chi^(3(l-2))
                     /[(2l-7)!!(2l-5)!!(2l-3)!!], l>=4,
    W_0(t)=sum_(l>=4)p_l a_l P_l''(t),
    W_1(t)=sum_(l>=4)p_l a_l[1+(-1)^l/l]P_l''(t). (6.1)

Both have the coefficient asymptotic (3.3) with relative O(1/l) error
and both have the same forward logarithmic growth (3.5), with chi^3
in place of b^4/a. Nevertheless

    limsup T^(-1/3)log|W_0(-iT)| <=(3/2)(chi^3/4)^(1/3),
    lim T^(-1/3)log|W_1(-iT)| =3(chi^3/4)^(1/3). (6.2)

Thus a reflected bound with the smaller constant cannot follow from
the leading coefficient and O(1/l) error alone.

Here is a direct exact integral proof of the first bound, including all
Legendre terms. Define dmu(u)=[8/(3pi)](1-u^2)^(3/2)du on [-1,1].
Its even moments are (1/2)_r/(3)_r. The same generating-function proof
as in the frozen localized-transfer text yields

    P_(n+2)''(t)=3 (5)_n/n! integral
                              [t+u sqrt(t^2-1)]^n dmu(u). (6.3)

Set

    F(z)=sum_(n>=0) z^n/[n!(1/2)_n(3/2)_n],
    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48.

Let U_1,U_2,U_3 be independent beta variables with respective parameter
pairs (1/3,1/6), (2/3,5/6), and (1,1/2). These are probability measures;
their moment formulas follow by the beta integral. If
B(z)=sum z^n/[n!(1/3)_n(2/3)_n], then

    F(z)=E B(z U_1 U_2),
    B(z)=(1/3)sum_(omega^3=1)exp(3omega z^(1/3)). (6.4)

The latter identity is single-valued and follows by expanding the three
exponentials: only powers divisible by three survive, and
(3n)!=3^(3n)n!(1/3)_n(2/3)_n. Define

    H(z)=P_7(z d/dz) E B(z U_1 U_2 U_3).          (6.5)

The exact coefficient identity

    d_n(2n-1)(5)_n/(1/2)_n
                    =P_7(n)(1)_n/(3/2)_n

follows from (5)_n/(1)_n=(n+1)(n+2)(n+3)(n+4)/24 and
(3/2)_n=(2n+1)(1/2)_n. Consequently (6.3) gives exactly

    W_0(t)=-3gamma integral
                H(-i chi^3[t+u sqrt(t^2-1)]/8)dmu(u). (6.6)

All series are entire and locally uniformly convergent; differentiation
and the compact probability integrals are therefore justified termwise.
For z=-r<=0, each of the three exponentials in (6.4) has modulus at most
exp((3/2)r^(1/3)), since the largest real part among its cubic roots is
r^(1/3)/2. Applying P_7(z d/dz) changes the bound only by a fixed
polynomial in r^(1/3). The beta arguments have product in [0,1], so

    |H(-r)|<=C(1+r)^(7/3)exp((3/2)r^(1/3)).      (6.7)

For positive r one similarly has C(1+r)^(7/3)exp(3r^(1/3)).
At t=-iT choose sqrt(t^2-1)=-i sqrt(T^2+1). The argument of H in (6.6)
ranges over the real interval

    [-chi^3(T+sqrt(T^2+1))/8,
                        chi^3(sqrt(T^2+1)-T)/8].

Its positive endpoint is O(1/T), and its negative endpoint has modulus
chi^3 T/4[1+O(T^-2)]. Integrating (6.7) proves the first bound of (6.2).

For the second bound, subtract the two series in (6.1). At -iT the extra
factor (-1)^l changes every Legendre term to the same negative real
phase. Its absolute value is therefore the full positive main series
used in (3.5), with one additional divisor l. Such a divisor changes
only the polynomial factor in (3.6). The identical single-term lower
bound and entire-tail upper bound give

    lim T^(-1/3)log|(W_1-W_0)(-iT)|
                                     =3(chi^3/4)^(1/3).

The first bound in (6.2) is exponentially smaller on this scale and
cannot cancel the difference. This proves the second bound and completes
the countertest. It is not a change to the actual sequence from (2.2).

## 7. Exact remaining sector task and scope

The new actual information is stronger than a factorial bound: (2.2)
is an explicit full first radiation formula with an A7 error, (3.3)
computes its true leading coefficient and radial scale, (3.5) proves
actual forward field growth, and (4.8),(4.9) give the actual completed
even load modulo fully classified errors. None of these uses a finite
angular truncation or a verifier verdict.

The finite formula (2.2) consists of real Bessel quotient symbols. The
frozen localized Mellin theorem gives a route to representing their
normalized factors on a finite interval, with arbitrarily small
geometric tails. What has not yet been proved here is the full reflected
sector expansion of that formula and its D-transform, uniform after
completed-product transfer. In particular (6.1) shows why replacing
(2.2) with only the pointwise O(1/l) error in (3.3) loses information
that is essential on the reflected sector. The prescribed actual
formula, rather than an arbitrary allowed error, must be used there.

The formal outer-plane dominance noted in Section 5 is therefore not
promoted to a theorem. The exact errors in (4.9) include standing times
E7 functions under V; a global radial exponential-type bound does not
by itself prove they are smaller than a directional carrier. Establishing
that uniform sector estimate and the nonzero two-radius/# contrast is
the still outstanding actual calculation.

No native verifier, Git/GitHub or Goal action, B work, installation,
paid operation or recursive team was used. All new files are confined
to the authorized final_contrast directory. This work does not supply
an obstacle pair or unrestricted fixed-plane uniqueness theorem.


# Complete accompanying file: proof.md

```text
# Localized Mellin transfer of the complete actual defect

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Bounded continuation008 research. No native verification was run here.

This is an unconditional new representation of the actual four-channel
defect, with an arbitrarily small exponential-type error in addition to
the already known order-1/3 error. It uses a local Mellin density and a
Volterra resolvent, not a nonexistent full finite-measure Mellin transform.
The integral acts on each completed product. A separate exact test shows
that the strict entire-amplitude endpoint class proposed in M40 is not
preserved even by transfer of a pure carrier. Neither result proves that
the final actual defect is nonzero at its largest endpoint.

## 1. Fixed actual definitions and dependencies

Use k=1, d=e_z and the two specified positive j_1 roots a<b. Set
xi=a/b, beta=b^2/a, h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), and
kappa_R=j_1'(R). All these are the fixed quantities in the complete M33
first-order construction, not freely adjustable model parameters.

For an entire function f, f#(t)=conj(f(conj(t))),
Im_# f=(f-f#)/(2i), Ev f=(f(t)+f(-t))/2. Pi removes the constant
coefficient in the basis P_l', l>=1. Define

    T(P_l')=Re(tau_l)P_l',  V(P_l')=nu_l P_l',

where nu_l=y_l(b)/y_l(a) for all sufficiently large l, and the finite
initial real values are exactly the fixed M35 values. They are not changed.

The complete actual data and standing comparison are

    K_R=sum alpha_(R,l)P_l'',
    L_R=sum lambda_(R,l)alpha_(R,l)P_l'',
    P_R=sum lambda_(R,l)(B bar(alpha_R))_lP_l+G_R,
    alpha_(a,l)=Y_l, alpha_(b,l)=tau_l Y_l,
    lambda_(R,l)=h_l'(R)/h_l(R),
    G_R=sum [-i(2l+1)i^l/(R^2h_l(R))]P_l,
    (Bu)_j=-j(j-1)u_j+2(2j+1)sum_(l>j,l=j mod 2)u_l.

The exact Y is the unique bounded solution-derived sequence in the full
M33 construction. In particular the coefficient-one plane residual G_R
is retained. The complete M35 proof supplies standing K_R^0,L_R^0,P_R^0
and proves that their three differences are entire of order at most 1/3.
Let E_s mean a bound C exp(A(1+|t|)^(1/s)) with finite constants.

Put, exactly as in the full M40 reduction,

    E_R=K_R-K_R^0,
    H_R=P_R-(1-t^2)L_R#,
    H_R^0=P_R^0-(1-t^2)(L_R^0)#,
    h_R=H_R-H_R^0,
    X_R^0=K_R^0 H_R^0,
    X_R^1=E_R H_R^0,
    X_R^2=K_R^0 h_R,
    X_R^3=E_R h_R.

All X_R^j are entire of exponential type and X_R^3 is E_3. The load is

    q_R=-Im_#(K_R H_R)/kappa_R,
    N=Pi(T q_a-q_b).

Define the completed inner and outer sums

    A=(X_a^0+X_a^1+X_a^2)/kappa_a,
    B=(X_b^0+X_b^1+X_b^2)/kappa_b.                 (1.1)

The exact carrying reduction is

    N=-Im_# Pi(V A-B)+R_3,  R_3 in E_3.          (1.2)

Here R_3=-Im_#Pi[V X_a^3/kappa_a-X_b^3/kappa_b]
+Pi(T-V)q_a. For the even part one may replace A,B by

    A_e=Ev[(X_a^1+X_a^2)/kappa_a],
    B_e=Ev[(X_b^1+X_b^2)/kappa_b],               (1.3)

and R_3 by Ev R_3. These are four actual completed mixed products.
No factor in any X is transferred separately.

The full proofs of these carrying facts are the frozen M33 construction,
M35 decomposition, M34 range audit and M40 completed-channel reduction.
The latter includes a finite-data load countermodel. That countermodel
remains valid and is not used as though it obeyed the actual load law.
No verifier verdict is a mathematical premise.

## 2. Localized Mellin formula for normalized Neumann coefficients

For R>0 define, at each integer l>=0,

    u_l(R)=-R^(l+1)y_l(R)/(2l-1)!!,
    A_R=R^2/4.

The symbol A_R in this section is a scalar, unrelated to (1.1).
The exact elementary Bessel series proved in the full M37 text is

    u_l(R)=sum_(m>=0)(-A_R)^m/[m!(1/2-l)_m].      (2.1)

For 0<x<1 set

    f_R(x)=sum_(m>=1) A_R^m x^(-m-1/2)(1-x)^(m-1)
                                      /[m!(m-1)!]
          = R I_1(R sqrt((1-x)/x))/(2x sqrt(1-x)). (2.2)

The series defines I_1 here: I_1(2sqrt z)/sqrt z
=sum_(j>=0)z^j/[j!(j+1)!]. Thus (2.2) requires no choice of square
root in its series definition. The function is positive for real 0<x<1
and is analytic through x=1, with f_R(1)=A_R. It grows too quickly at
x=0 to give a full finite-measure moment representation.

**Theorem 2.1.** For every fixed 0<delta<1 there is a finite constant
C_(R,delta), independent of the integer l, such that

    u_l(R)=1+integral_delta^1 f_R(x)x^l dx+e_(R,l),
    |e_(R,l)|<=C_(R,delta)delta^l,  l>=0.         (2.3)

The error is not asserted to vanish. It includes the complete portion
of (2.1) beyond m=l. This formula is local near the moment endpoint 1.

**Proof.** For 1<=m<=l the summand of (2.1) is positive, and the beta
integral, evaluated by m-1 integrations by parts, gives exactly

    (-A_R)^m/[m!(1/2-l)_m]
       = A_R^m/[m!(m-1)!]
              integral_0^1 x^(l-m-1/2)(1-x)^(m-1)dx. (2.4)

Indeed the last integral is
(m-1)!/[(l-m+1/2)(l-m+3/2)...(l-1/2)].
All factors are positive, including when m=l.

The missing integral over [0,delta] in the sum of (2.4) is at most

    sum_(m=1)^l A_R^m delta^(l-m+1/2)
                   /[m!(m-1)!(l-m+1/2)]
       <=2sqrt(delta)delta^l
                   sum_(m>=1)(A_R/delta)^m/[m!(m-1)!]. (2.5)

This has the required bound, with a convergent explicit constant.

It remains to bound two tails, neither of which is silently omitted.
Writing m=l+s, s>=1, one has

    |(1/2-l)_(l+s)|=(1/2)_l(1/2)_s.

Since (l+s)!>=l!s!, the absolute tail of (2.1) satisfies

    sum_(m>l)|(-A_R)^m/[m!(1/2-l)_m]|
      <= A_R^l/[l!(1/2)_l]
                   sum_(s>=1) A_R^s/[s!(1/2)_s].  (2.6)

The last sum is finite. Also (1/2)_l>=l!/2^l, so the prefactor is
at most (2A_R)^l/(l!)^2, smaller than C delta^l for every fixed delta.

On [delta,1], uniform convergence in (2.2) permits termwise integration.
The portion with m>l is bounded by

    delta^(-1/2) sum_(m>l)(A_R/delta)^m/[m!(m-1)!]. (2.7)

It too is bounded by C delta^l: for any D>0 the series in (2.7)
has a factorially decreasing tail, and this follows directly by
bounding the term ratio D/[m(m+1)] by, for example, delta/2 beyond
a fixed index and absorbing the preceding finite indices into C.
Equations (2.5)--(2.7) prove (2.3), including l=0 after increasing C.
QED.

No limiting contour at x=0 and no finite-part integral is involved.
The fact that delta can be arbitrarily small does not assert uniform
control of C_(R,delta) as delta tends to zero.

## 3. The quotient is a local Volterra resolvent

Put x=e^(-y) and define the real analytic function on 0<=y<infinity

    rho_R(y)=e^(-y)f_R(e^(-y))
       =A_R exp(y/2) sum_(j>=0)[A_R(exp(y)-1)]^j/[j!(j+1)!]. (3.1)

The last series is entire in complex y; in particular its apparent
value at y=0 is removable. The first values are

    rho_R(0)=R^2/4,
    rho_R'(0)=R^2/8+R^4/32.                       (3.2)

Fix L>0. Ordinary additive convolution on [0,L] is
(f*g)(y)=integral_0^y f(y-v)g(v)dv. There is a unique real analytic
solution m=m_(a,b) of

    m+rho_a*m=rho_b-rho_a                         (3.3)

on every finite interval, with consistent restrictions as L changes.
In fact it is entire in complex y, using the series construction below.
For completeness its locally uniformly convergent formula is

    m=sum_(n>=0)(-1)^n rho_a^{*n}*(rho_b-rho_a),  (3.4)

where the n=0 term is rho_b-rho_a. If both input functions have
supremum at most M on [0,L], the n-th term is bounded by
2M^(n+1)y^n/n!. On each complex disk the same bound holds with |y|,
convolutions taken along the segment from 0 to y, and the supremum of
the entire input functions on that disk. This proves entire analyticity.
Uniqueness follows
by iterating the homogeneous convolution equation and using the same
factorial bound. In particular no reciprocal complex-degree function
and no unknown zeros of such a reciprocal are used.

**Theorem 3.1.** For every L>0, at all integer l>=0,

    nu_l=xi^(l+1)[1+integral_0^L m(y)e^(-ly)dy]
                   +r_(L,l),
    |r_(L,l)|<=C_L (xi e^(-L))^l.                (3.5)

The finite initial values of nu remain the actual fixed ones; their
contribution is part of r_(L,l). The first density values are exactly

    m(0)=(b^2-a^2)/4,
    m'(0)=(b^2-a^2)/8+(b^2-a^2)^2/32.             (3.6)

**Proof.** Write A_l=integral_0^L rho_a(y)e^(-ly)dy,
B_l=integral_0^L rho_b(y)e^(-ly)dy, and
M_l=integral_0^L m(y)e^(-ly)dy. Theorem 2.1 gives
u_l(a)=1+A_l+O(e^(-lL)) and u_l(b)=1+B_l+O(e^(-lL)).
Multiplying the two finite Laplace integrals and splitting the square
[0,L]^2 at y+v=L gives, by (3.3),

    (1+A_l)(1+M_l)-(1+B_l)
       =integral_{0<=y,v<=L, y+v>L}
                         rho_a(y)m(v)e^(-l(y+v))dy dv. (3.7)

Its absolute value is at most C_L e^(-lL). The errors from replacing
1+A_l,1+B_l by u_l(a),u_l(b) have the same bound, since M_l is bounded
uniformly in l. Further, u_l(a) tends to 1 by (2.3), so its absolute
value is bounded below by 1/2 for large l. Division yields
u_l(b)/u_l(a)=1+M_l+O(e^(-lL)). At these indices,
nu_l=xi^(l+1)u_l(b)/u_l(a). This proves (3.5) in the tail; any fixed
finite initial differences have the displayed bound after increasing
C_L. Finally evaluating (3.3) and its first derivative at zero yields
m(0)=rho_b(0)-rho_a(0) and
m'(0)=rho_b'(0)-rho_a'(0)-rho_a(0)m(0). Substitution of (3.2) proves
(3.6). QED.

For example, integration by parts near y=0, with the remaining interval
bounded exponentially, gives the legitimate integer asymptotic

    xi^(-l-1)nu_l
       =1+(b^2-a^2)/(4l)
          +[(b^2-a^2)/8+(b^2-a^2)^2/32]/l^2+O(l^-3).

Replacing l by n+1 reproduces both radial coefficients of the complete
M37 proof. Unlike a mere inverse-degree expansion, (3.5) retains the
whole density on a finite interval and an exponentially small remainder.

## 4. Exact geometric Gegenbauer transfer and its angular integral

For 0<s<1 let

    S_s f=sum_(n>=0)s^(n+2) f_n^G C_n^(3/2),
    f=sum f_n^G C_n^(3/2),  C_n^(3/2)=P_(n+1)'.

It acts on the coefficients of the completed f. Define its coefficient
generator

    J_f(z)=sum_(n>=0) [(3)_n/n!] f_n^G z^n.      (4.1)

This is entire for every f of exponential type. For all complex t,
and either choice of sqrt(t^2-1),

    S_s f(t)= (2s^2/pi) integral_-1^1 sqrt(1-u^2)
                   J_f(s[t+u sqrt(t^2-1)])du.     (4.2)

The independence of the square-root choice follows by u -> -u. Thus
(4.2) is a single-valued entire expression despite its convenient
square-root notation. There is no angular contour crossing problem.

The generator is explicitly determined by the Taylor coefficients a_m
of the completed f, without an inverse angular problem:

    J_f(z)=sum_(n>=0) (3)_n z^n/[2^n(3/2)_n]
        sum_(r>=0) a_(n+2r)(n+2r)!
                   /[n!4^r r!(n+5/2)_r].         (4.3a)

This is the exact derivative-Legendre projection, followed by (4.1).
The bounds below justify both sums locally uniformly. In particular
each a_m in (4.3a) is obtained from the fully multiplied actual X, not
from moving the output transform through its two factors.

Here is an elementary verification. For the probability measure
dmu(u)=(2/pi)sqrt(1-u^2)du, its even moments are
E u^(2r)=(1/2)_r/(2)_r and its odd moments vanish, by a beta integral.
The polynomials

    p_n(t)=[(3)_n/n!] E[t+u sqrt(t^2-1)]^n

therefore have the integral generating function
sum p_n(t)z^n=E[1-z(t+u sqrt(t^2-1))]^-3.
Expanding in the u term and inserting the moments gives

    [1-zt]^-3 sum_(r>=0) (3)_(2r)/(2r)!
         (1/2)_r/(2)_r [z^2(t^2-1)/(1-zt)^2]^r
       =[1-2tz+z^2]^-3/2.

For the last equality, (3)_(2r)(1/2)_r/[(2r)!(2)_r]
=(3/2)_r/r!. This is exactly the Gegenbauer generating series and
proves p_n=C_n^(3/2). Uniform convergence then proves (4.2).

We record estimates needed for the complete error, not just individual
terms. If f is entire of exponential type, for some B,C its ordinary
Taylor coefficients satisfy |a_n|<=C B^n/n!. The exact projection
formula from M37 gives

    |f_n^G|<= C B^n/[2^n(3/2)_n]
                                  exp(B^2/[4(n+5/2)]). (4.3)

It follows that J_f has exponential type at most B/2, with an inessential
polynomial factor absorbed by replacing B by any larger number. Formula
(4.2), or absolute summation of its coefficients, shows that S_s f has
type at most B s, in the same enlarged-constant sense. More generally,
if diagonal coefficients d_(n+1) obey |d_(n+1)|<=C_0 s^n, then

    Df=sum d_(n+1) f_n^G C_n^(3/2)

is entire of type at most B s. Indeed the integral polynomial bound is
|C_n^(3/2)(t)|<=[(3)_n/n!](2|t|+1)^n; insert (4.3) and absorb the
polynomial ratio (3)_n/(3/2)_n in an arbitrarily small geometric factor.
All these statements are uniform on the full complex t plane for fixed
f,s. They do not suppose its spectral coefficients have a common phase.

## 5. Application to the complete actual channels, with a small-type error

Combining (3.5) with the definitions in Section 4 gives the exact identity
for every entire completed f of exponential type:

    V f=S_xi f+integral_0^L e^y m(y)S_(xi e^-y)f dy+R_L f,
    (R_L f)_l=r_(L,l)f_l.                         (5.1)

The factor e^y is necessary: e^y(xi e^-y)^(l+1)
=xi^(l+1)e^(-ly). Every coefficient and factor in (5.1) is fixed.
The integral is a Bochner integral of entire functions on each compact
t set, justified directly by the uniform series bounds in Section 4.
By (3.5),(4.3), for every epsilon>0 one may choose L large enough that

    |R_L f(t)|<=C_epsilon exp(epsilon |t|)         (5.2)

for all complex t. The constant may depend on epsilon, f and the fixed
physical radii. Finite-mode conventions are included in R_L f; their
polynomial contributions also satisfy (5.2).

**Theorem 5.1 (actual complete defect).** For every epsilon>0 choose L
so that (5.2) holds for the actual A of (1.1). Then exactly

    N(t)=-Im_# Pi{
       S_xi A(t)+integral_0^L e^y m(y)S_(xi e^-y)A(t)dy-B(t)
                         }+R_3(t)+r_epsilon(t),  (5.3)

where R_3 is the actual explicit E_3 remainder in (1.2), r_epsilon
is real-entire, and |r_epsilon(t)|<=C_epsilon exp(epsilon|t|).
The same formula for Ev N uses exactly the actual four completed
products (1.3), Ev R_3 and an even real-entire r_epsilon.

**Proof.** Substitute (5.1) for V A in the exact identity (1.2), and
set r_epsilon=-Im_#Pi R_L A. The error estimate holds globally and
therefore also after # and Pi. The even identity follows from the
corresponding exact carrying reduction and the real parity-preserving
operators. This proves the theorem without an assumed endpoint factorization.
QED.

In particular, on the positive imaginary ray, the first term in braces
in (5.3) is the explicit double integral obtained by substituting

    S_s A(iT)=(2s^2/pi) integral_-1^1 sqrt(1-u^2)
                   J_A(i s[T+u sqrt(T^2+1)])du     (5.4)

into its finite y integral. To apply Im_# one also retains the identical
formula with A replaced by A#. It is not the numerical imaginary part
of (5.4). Formula (5.4) is also valid for the actual four-product A_e.
The generator J_A is formed after those products, using the exact
projection (4.3) before taking its bound. It is not a product of
generators of K and H.

This is a legal global representation, hence a legal formula on every
closed sector. Its continuous endpoint density m is explicit through
(2.2),(3.3), including the first two endpoint coefficients (3.6). It
keeps all orders of the transfer and supplies a total controllable
small-type remainder. It does not yet give the large-argument asymptotic
of the actual completed generator J_A near the endpoint u=1.

For this reason (5.3) is a concrete alternative to the overly rigid
entire-amplitude ansatz; it is not already a proof that its two-radius
and #-completed endpoint coefficient is nonzero. Choosing epsilon<b
does, however, separate the exact remaining integral from an error that
cannot by itself carry type b. No assertion that the error is E_2 follows
from arbitrarily small exponential type, and none is used.

## 6. Why the strict entire-amplitude endpoint class fails under actual V

The density's first two coefficients can also be checked at the actual
output endpoint, rather than just in a coefficientwise asymptotic. The
angular projection and all-tail Poisson argument in M37, with an exactly
geometric multiplier s^(l+1), give, uniformly for s in the fixed compact
interval [xi e^-L,xi] and every fixed z>0,

    S_s(exp(-izt))(iT)=s^2 exp(zsT)
              [1+g_1(s)/T+g_2(s)/T^2+O(T^-3)],
    g_1(s)=z(s^2-1)/(4s),
    g_2(s)=g_1(s)^2/2+3(1-s^2)/(8s^2).           (6.0)

Uniformity follows from precisely the same bounds: the Poisson mean is
zsT, bounded above and below by positive multiples of T, and every
angular remainder is uniformly bounded in that compact interval.
No radial asymptotic is needed for (6.0), since its multiplier is exactly
geometric. In the integral term of (5.1) make the exact substitution
u=1-e^-y. Its prefactors cancel: e^y s^2 dy=xi^2 du. After dividing by
xi^2 exp(zxi T), the resulting integrand is

    m(-log(1-u)) exp(-zxi T u)
         [1+g_1(xi(1-u))/T+g_2(xi(1-u))/T^2+O(T^-3)].

Expand only on a fixed small u interval. The complement is exponentially
small; the first interval has an O(u^2) Taylor remainder bounded by a
constant, which integrates to O(T^-3). Thus the integral contributes

    m(0)/(zxi T)
      +[m'(0)/(z^2xi^2)+g_1(xi)m(0)/(zxi)]/T^2+O(T^-3).

Choose L so that R_L(exp(-izt)) has type strictly below zxi. This is
possible by (5.2), and makes its normalized contribution exponentially
small. Adding (6.0) at s=xi therefore gives the exact full-tail
coefficient identities

    c_1=g_1(xi)+m(0)/(zxi),
    c_2=g_2(xi)+m'(0)/(z^2xi^2)+g_1(xi)m(0)/(zxi).

Equations (3.6) recover
c_1=(1-xi^2)(b^2-z^2)/(4zxi) and
c_2=c_1^2/2+[(b^2-a^2)+3z^2(1-xi^2)]/(8z^2xi^2).
This verifies the continuous output density, its e^y factor and both
endpoint shifts against the complete carrier transport. It is a
calculation for that explicit test function, not a substitution of it
for the actual completed A in (5.3).

This is an exact test of the proposed representation class, with the
same a,b,xi,nu and V as in (5.3); it is not a replacement for actual A.
The full M37 pure-carrier calculation proves

    V(exp(-ibt))(iT)
       =xi^2 exp(aT)[1+c_2/T^2+O(T^-3)],
    c_2=(1-xi^2)/(2xi^2)>0.                       (6.1)

All spectral tails and angular corrections are included in that formula.
It therefore contains no inference from a formal alternating sum.

**Proposition 6.1.** There are no entire F,G,Z_0 such that

    V(exp(-ibt))=exp(-iat)F+exp(iat)G+Z_0,         (6.2)

with F,G bounded by C exp(A(1+|t|)^sigma), sigma<1/2, and Z_0 in E_2.

**Proof.** First note the following stronger form of the slit-plane
lemma: an entire function of order bounded by sigma<1/2 which is bounded
on one ray is constant. Rotate the ray to the negative real axis, choose
sigma<s<1/2 and use the branch z^s with argument in (-pi,pi). On the slit
plane Re z^s>=cos(pi s)|z|^s. The maximum principle for
F(z)exp(-eta z^s) on a cut annulus makes the outer boundary tend to zero,
while the slit is bounded and the small circle tends to |F(0)|. Let
eta decrease to zero; F is bounded entire and hence constant by Cauchy's
derivative estimate.

If (6.2) held, divide its value at iT by exp(aT). Formula (6.1) would
give F(iT)=xi^2[1+c_2/T^2+O(T^-3)]+O(exp(-aT+O(sqrt T))), since G
has sublinear growth. Thus F is bounded on that ray, hence constant;
its limiting value is xi^2. But then (6.2) would make the difference
between the left side of (6.1) and xi^2 exp(aT) at most
exp(O(sqrt T))+exp(-aT+O(T^sigma)). Formula (6.1) makes the same
difference asymptotic to xi^2 c_2 exp(aT)/T^2, a contradiction. QED.

Even permitting finitely many isolated endpoint poles in amplitudes
does not by itself specify how actual branch or continuous-density
contributions are to be represented. Proposition 6.1 proves only the
failure of the strict entire-amplitude class (6.2). It does not prove
that actual N has such a contribution after all cancellations.

## 7. Exact new result and remaining calculation

The new affirmative conclusions are the localized moment theorem (2.3),
the quotient resolvent (3.5) and its application (5.3) to the fixed actual
six/four completed channels. These give an executable local endpoint
calculus with arbitrary small-type total error and no complex-degree
interpolation. The density coefficients (3.6) recover the M37 radial
corrections and provide checks on shifts and the factor e^y.

The final noncancellation has not been proved. More precisely, the
unresolved calculation is now the joint large-T behavior of the exact
generators J_A and J_(A#) in (5.4), and comparison with B and B#, after
the finite real y integration in (5.3). This calculation retains the
actual fixed-plane load law. The old finite-data load countermodel
cannot be substituted for A,B; conversely, the fact that large finite
actual coefficients are known does not supply this joint asymptotic.

The failed hypothesis retained here is closure of the strict M40 entire
endpoint-amplitude class under V. Proposition 6.1 disproves that closure.
It does not turn failure of that representation into an actual N
nonrange conclusion. The continuous local density in (5.3), rather than
a newly assumed entire endpoint amplitude, is the supplied alternative.

No native, Git/GitHub, Goal, B, installation, paid operation, or recursive
team was used. All new files are confined to the authorized c008 directory.
The unrestricted original fixed-plane obstacle Goal remains unresolved
by the bounded results here.


# Complete accompanying file: proof.md

```text
# Complete output channels and a sign-free endpoint contrast

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Complete bounded research candidate. No native check was started here.

This note gives an exact reduction of the actual N to six completed
products, or four mixed products for its even part, modulo an error of
growth order at most 1/3. It proves a sign-free sufficient-and-necessary
criterion within an explicitly stated paired-endpoint representation.
It also constructs a load-level countermodel retaining the actual output
operator, radiation carrier and any finite set of actual load coefficients,
yet having a polynomial completed defect. That countermodel deliberately
does not satisfy the fixed physical first-order load law. It identifies
what that load law must still supply; it is not an obstacle counterexample.

## 1. Exact actual data and function classes

Use k=1, d=e_z, and the first two positive zeros a<b of j_1. Put
xi=a/b, beta=b^2/a, h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), and
kappa_R=j_1'(R), R=a,b. Both kappas are nonzero real numbers.
For F entire set F#(t)=conj(F(conj(t))) and

    Im_# F=(F-F#)/(2i),  Re_# F=(F+F#)/2,
    Ev F=(F(t)+F(-t))/2.

These are operations on entire functions; Im_# at a nonreal argument
is not the numerical imaginary part at that argument.

Write f=sum_(l>=1) f_l P_l' and let Pi remove its l=1 term, a
constant. Define the actual and real-comparison output operators

    T f=sum Re(tau_l) f_l P_l',
    V f=sum nu_l f_l P_l',

where nu_l=y_l(b)/y_l(a) at all sufficiently large indices and the
finitely many lower values are those in the fixed M35 convention.
Both operators have real coefficients and commute with #, t -> -t,
Ev and Pi. They act on a completed function's output coefficients.

For s>0 denote by E_s the entire functions obeying

    |F(t)|<=C exp(A(1+|t|)^(1/s))                    (1.1)

for some finite constants C,A. Only s=1,3,5 below is needed.
The sequence class A_s is |f_l|<=C A^l/(l!)^s.

The complete M33/M35 data give actual K_R,L_R,P_R and standing
comparisons K_R^0,L_R^0,P_R^0, all in E_1, with

    E_R=K_R-K_R^0,
    F_R=L_R-L_R^0,
    D_R=P_R-P_R^0                                  (1.2)

in E_3. Their respective displayed angular coefficients are A_3.
All physical G_R, C_R and J_R terms are already part of these exact
P_R and L_R. No one of them is deleted in the following definitions.
The standing functions obey

    (K_R^0)#(t)=K_R^0(-t),
    (L_R^0)#(t)=L_R^0(-t),
    (P_R^0)#(t)=P_R^0(-t).                          (1.3)

The actual load and completed defect are exactly

    q_R=-[K_R P_R+(1-t^2)K_R# L_R
                   -K_R# P_R#-(1-t^2)K_R L_R#]/(2i kappa_R),
    N=Pi(T q_a-q_b).                               (1.4)

The actual q_R belong to E_1, have real derivative-Legendre
coefficients, and (T-V)q_a belongs to E_5. The last fact follows
coefficientwise from Re tau_l-nu_l in A_4 and q_(a,l) in A_1.
These are mathematical consequences of the complete frozen proofs,
not consequences inferred from a verifier verdict.

## 2. Closure needed to discard only genuinely small terms

For integer s>=1, membership in E_s is equivalent to an A_s bound
on the derivative-Legendre coefficients, with changed constants.
Here is the direction needed for products. Cauchy's estimate at a
radius proportional to n^s gives ordinary Taylor coefficients bounded
by C A^n/(n!)^s; the elementary bounds for log(n!) suffice, and
fixed polynomial factors are absorbed into A^n. The Taylor tail
starting at degree l-1 has the same factorial bound on [-1,1].
Projection onto P_l' with weight 1-t^2 annihilates lower polynomials.
The supremum of P_l' and its weighted squared norm
2l(l+1)/(2l+1) cost only polynomial factors. Thus the output
coefficients have an A_s bound. Conversely the finite Legendre
coefficient formula or recurrence bounds the absolute coefficient
sum by a fixed geometric factor times a polynomial, giving (1.1)
from A_s by sum x^l/(l!)^s<=exp(s x^(1/s)).

In particular a finite product of two E_3 functions is E_3. This
is an ordinary product bound exp(A r^(1/3))exp(B r^(1/3)), not a
claim that angular multiplication is coefficientwise or produces A_6.
Polynomial multiplication, #, reflection, Ev and Pi preserve E_3.
The geometrically bounded multipliers nu_l and Re tau_l preserve
A_s, hence V and T preserve E_s. The same reasoning shows E_5
is contained in E_3, which is contained in E_2.

This justifies discarding an E_3 times E_3 product for the E_2
necessary outgoing-growth test. It does not justify discarding an
E_1 times E_3 product. Those products are retained below.

## 3. Exact six-channel actual reduction

Define the exact linear difference

    H_R=P_R-(1-t^2)L_R#,
    H_R^0=P_R^0-(1-t^2)(L_R^0)#,
    h_R=H_R-H_R^0=D_R-(1-t^2)F_R#.                 (3.1)

Then h_R is E_3, H_R^0 is E_1, and a direct identity gives

    q_R=-Im_#(K_R H_R)/kappa_R.                    (3.2)

Indeed K H-K# H# equals exactly the four numerator terms of
(1.4), including their signs. This operation retains the physical
plane residual inside P. In particular it uses L#, not L, in H.

At each radius set

    X_R^0=K_R^0 H_R^0,
    X_R^1=E_R H_R^0,
    X_R^2=K_R^0 h_R,
    X_R^3=E_R h_R.                                 (3.3)

These four products sum exactly to K_R H_R. Define

    Z_6=V(X_a^0+X_a^1+X_a^2)/kappa_a
                          -(X_b^0+X_b^1+X_b^2)/kappa_b,
    Z_3=V X_a^3/kappa_a-X_b^3/kappa_b,
    R_N=-Im_# Pi Z_3+Pi(T-V)q_a.                   (3.4)

**Theorem 3.1.** For the actual first-order field,

    N=-Im_# Pi Z_6+R_N,  R_N in E_3.               (3.5)

Consequently N belongs to E_2 if and only if Im_# Pi Z_6 does.
Every potentially larger contribution in this exact reduction is
one of the six completed products in Z_6, followed by the output
V and the final # projection. No endpoint type has been assigned
to a product merely from the forward type of one of its factors.

**Proof.** By Section 2, X_R^3 is E_3 and therefore Z_3 is E_3.
The other term of R_N is E_5 by (1.4). Thus R_N is E_3.
Use (3.2), K H=sum X^j, and commutation of the real output
operators with Im_# and Pi to expand Pi(V q_a-q_b); then add
Pi(T-V)q_a. This gives (3.5) exactly. Since E_3 is contained in
E_2 and E_2 is closed under subtraction, the equivalence follows.
QED.

The complete actual even part has a smaller exact reduction. By
(1.3), (H_R^0)#(t)=H_R^0(-t). Hence (X_R^0)#(t)=X_R^0(-t).
The real parity-preserving V has the same property on V X_a^0.
Their Im_# contributions are therefore odd. Set

    Z_4=V(E_a H_a^0+K_a^0 h_a)/kappa_a
                             -(E_b H_b^0+K_b^0 h_b)/kappa_b.

**Corollary 3.2.** Exactly,

    Ev N=-Im_# Ev Pi Z_4+Ev R_N.                    (3.6)

Thus the E_2 test on the actual even part reduces to four mixed
completed products. No pure standing term can be used to infer
its sign. The small pure-radiation product is still retained in
R_N with its explicit formula, not set to zero.

The v3 sign countertest concerns this even part: degrees 77 and
79 give even P_l', and their phase-normalized coefficients have
opposite signs. That does not contradict (3.6); no sign of its
four mixed terms was assumed. It rules out imposing one common
sign on them simply to turn (3.6) into a lower bound.

## 4. Exact output kernels for all six channels

The complete M37 kernel is

    E_nu(w,t)=sum_(n>=0) nu_(n+1) w^n/[2^n(3/2)_n]
                      0F1(n+5/2;w^2/4) P_(n+1)'(t).

It is entire jointly in w,t. For any complete product X in (3.3),
form its ordinary Taylor coefficients x_m and its Borel transform
B_X(w)=sum m!x_m/w^(m+1). On a common sufficiently large circle,

    V X(t)=(2 pi i)^-1 integral B_X(w)E_nu(w,t)dw.   (4.1)

In particular the three inner and three outer potentially large
channels have the single exact expression

    Z_6(t)=(2 pi i)^-1 integral {
       [B_(X_a^0)+B_(X_a^1)+B_(X_a^2)]E_nu(w,t)/kappa_a
       -[B_(X_b^0)+B_(X_b^1)+B_(X_b^2)]exp(wt)/kappa_b }dw. (4.2)

The circle is outside the convergence radii of all six transforms,
which exist because all six products are E_1. Formula (4.2) is
an exact checkable list of the complete channels before phase
projection; (3.5) supplies that last projection. It contains no
factorization of V(fg), no contour displacement across an unproved
cut, and no truncation of a factorially small coefficient remainder.

It is not yet a classification of their Borel endpoint singularities.
The known positive-ray asymptotics of K^0 alone do not prove that
any of the six B_X in (4.2) has an isolated finite endpoint germ
with a specified coefficient. The obstruction in Section 7 below
shows why a nonzero transferred carrier by itself cannot fill this
missing inference.

## 5. A sign-free analytic lemma

**Lemma 5.1.** If F is a nonzero entire function satisfying
|F(t)|<=C exp(A(1+|t|)^sigma) with 0<=sigma<1/2, then on every
fixed ray

    limsup_(r->infinity) r^-1 log|F(r exp(i theta))|=0. (5.1)

In particular no eventual sign or fixed phase is needed to exclude
exponential decay on a ray.

**Proof.** The upper bound in (5.1) is immediate. If its limsup
were negative, F would tend to zero and be bounded along that ray.
Rotate it to the negative real axis. Choose sigma<s<1/2 and use
the branch of z^s with argument in (-pi,pi). On this slit plane,
Re z^s>=cos(pi s)|z|^s>0. If |F|<=M on the slit, apply the
maximum principle to F(z)exp(-epsilon z^s) on a large disk cut
along the slit and with a small concentric disk removed. Its
outer boundary tends uniformly to zero as the large radius tends
to infinity, since s>sigma. The two slit boundaries are bounded
by M. The small-circle bound tends to |F(0)|<=M. Hence
|F(z)exp(-epsilon z^s)|<=M throughout the slit plane. Let
epsilon decrease to zero. F is bounded on the plane and therefore
constant by Cauchy's estimate for its derivative. Its decay along
the ray makes that constant zero, a contradiction. QED.

Only the elementary maximum principle and Cauchy estimate were
used; no sector theorem with unstated order restrictions is needed.
In particular the strict threshold sigma<1/2 matters.

**Theorem 5.2 (paired-endpoint contrast).** Suppose for some b>0
an entire complex function Z has an exact representation

    Z(t)=exp(-ibt)F(t)+exp(+ibt)G(t)+Z_0(t),         (5.2)

where F,G obey a common bound of order sigma<1/2 and Z_0 is E_2.
Let r be E_2 with r#=r and define the completed real-entire function

    M(t)=-Im_# Pi Z(t)+r(t).

Put A=F-G#. Then:

    A=0 identically  => M is E_2;
    A not identically 0 =>
       limsup_(T->infinity) T^-1 log|M(iT)|=b.       (5.3)

Therefore within the exact hypotheses (5.2), M is E_2 if and
only if the endpoint contrast F-G# vanishes identically. One
certified nonzero Taylor coefficient of that contrast is enough
for the second conclusion; no uniform sign pattern is required.

**Proof.** Since # exchanges the two carriers, the large part of
Z-Z# is exactly

    exp(-ibt)A(t)-exp(+ibt)A#(t).                   (5.4)

If A=0 it vanishes. If A is nonzero, Lemma 5.1 gives arbitrarily
large T with |A(iT)|>=exp(-epsilon T), for every epsilon>0.
On that sequence the first term in (5.4) has magnitude at least
exp((b-epsilon)T). The second is at most exp(-bT+O(T^sigma));
the Z_0, r and removed-constant terms are exp(O(sqrt(T))). For
epsilon<b/2, these cannot cancel the first term when T is large.
The triangle inequality therefore gives limsup at least b-epsilon.
The global upper bounds give limsup at most b. Let epsilon decrease
to zero. This proves (5.3) and the equivalence. QED.

For the positive conclusion when A is nonzero, Z_0 need only satisfy
|Z_0(iT)|+|Z_0(-iT)|<=C exp((b-delta)T) for some delta>0.
Choose epsilon<delta/2 in the same proof. If A vanishes in this
weaker setting, only the remaining smaller exponential type is
deduced, not membership in E_2. Thus smaller positive endpoints
can be retained when testing an isolated largest pair.

The even part has the exact contrast

    A_ev(t)=[A(t)-A#(-t)]/2.                       (5.5)

Indeed Ev Z has coefficients [F(t)+G(-t)]/2 and
[G(t)+F(-t)]/2 at the two endpoints. Applying the theorem to
Ev Z proves the same alternatives with A_ev in place of A.
In the E_2-remainder setting, Ev M is E_2 if and only if A_ev=0.
For A(t)=sum a_n t^n, a nonzero even contrast is certified by
a_n-(-1)^n conj(a_n)!=0 at any one index. No assertion that all
such coefficients have a common sign occurs here.

For example, if an exact largest-endpoint decomposition is obtained
for each completed channel V X_a^j and X_b^j, j=0,1,2, with
endpoint factors F_(R,j),G_(R,j), the obligatory combined contrast
is

    A=sum_(j=0)^2 [F_(a,j)-G_(a,j)#]/kappa_a
                     -[F_(b,j)-G_(b,j)#]/kappa_b.  (5.6)

The inner factors in (5.6) belong to the already transferred products;
they are not products of separately transferred factors. For the
actual even part, j=0 drops and (5.5) must still be applied to the
remaining four-channel sum. Equations (5.5),(5.6) give exact
bookkeeping for a proposed common endpoint, without asserting
that the required actual endpoint decompositions have been proved.

This theorem directly concerns the final phase-completed function,
not merely R_rad or one field factor. Its contrast condition is
essential: taking G=F# makes the two large carrier contributions
#-real and removes them exactly from Im_#, even if F is nonzero
and has an essential Borel singularity. For the actual N, (3.5)
would allow applying this theorem to Z_6, but representation (5.2)
and the nonzero actual contrast have not been established.

## 6. A complete two-radius load countermodel with any finite data

The following negative test retains the actual output multiplier and
the actual small radiation function, not an unrelated local operator.
It is stated precisely at the level of entire loads, where it is true.

Let R=R_rad have the actual M35 coefficient asymptotic

    R(t)=i gamma sum_(l>=2)(-i)^l b^(3l)(1+epsilon_l)P_l''(t)
                     /[(2l-3)!!(2l-1)!!(2l+1)!!],
    gamma>0, epsilon_l=O(1/l).

Set F(t)=exp(-i beta t)R(t) and q_*(t)=Re_# F(t). Fix an integer
J>=2 and arbitrary real numbers A_l,B_l, 1<=l<=J. Let q_*,l
denote its derivative-Legendre coefficients, and define exactly

    A_poly=sum_(l=1)^J(A_l-q_*,l)P_l',
    q_a^*=q_*+A_poly,
    P=sum_(l=1)^J[Re(tau_l)A_l-B_l]P_l',
    q_b^*=T q_a^*-P.                               (6.1)

**Theorem 6.1.** These two loads are real-entire and of exponential
type. They have exactly the prescribed first J coefficients A_l,B_l,
and their actual completed-output defect is the polynomial

    Pi(T q_a^*-q_b^*)=Pi P.                        (6.2)

Nevertheless each load has a nonzero large forward carrier:

    log|q_a^*(iT)|
       =beta T+(3b/4^(1/3))T^(1/3)+o(T^(1/3)),
    log|q_b^*(iT)|
       =bT+(3b/4^(1/3))xi^(1/3)T^(1/3)+o(T^(1/3)). (6.3)

In particular the completed defect can satisfy the E_2 test while
both completed radius loads retain the same large carriers and the
actual nonzero radiation function used by M37.

If also B_1=tau_1 A_1, these loads admit a smooth outgoing isolated
m=1 second-order field meeting the two required imaginary traces;
thus the countertest can satisfy the entire central range condition,
not merely its necessary E_2 growth test.

**Proof of the algebraic assertions.** The scalar operators T, Pi
and Re_# have real coefficients and preserve the appropriate entire
spaces. Thus all coefficients in (6.1) are real. Projection onto
the first J degrees and direct substitution prove the interpolation
and (6.2). Nothing requires moving T through the product defining F.

**Proof of (6.3).** M35 proves
log|R(iT)|=(3b/4^(1/3))T^(1/3)+o(T^(1/3)) and R in E_3.
Consequently F#(iT)=exp(-beta T)R#(iT) is exponentially smaller
than F(iT). The finite polynomial does not affect the first formula.

For clarity the transfer of Re_# F must be checked, rather than
inferred from the numerical real part of the transferred value.
The full proof of M37 constructs positive numbers c_n and complex
d_n with d_n/c_n ->1 such that

    F(t)=-i sum (-i)^n d_n t^n,
    C(s):=sum c_n s^n=exp(beta s)A(s),
    A(s)=sum a_n s^n, a_n>0,
    (n+1)c_(n+1)<=K c_n, A in E_3.

The exact alternating Gegenbauer projection, with its entire tail
bounded, gives

    F_n^G=-i(-i)^n L_n^-1 c_n(1+o(1)),
    L_n=2^n(3/2)_n/n!.

These statements follow from the explicit Taylor coefficient formula
and a_(n+1)<=b^3a_n/[4(n+1)^3]; they are proved in the complete
M37 text and are used as mathematical lemmas here. Taking Re_#
keeps the real spectral coefficients: the odd n have leading
coefficient -i(-i)^n L_n^-1 c_n, while the even n contribute only
o(L_n^-1 c_n). At iT the retained odd n all have phase -i.
Their positive sum is asymptotically one half of C(xi T), since

    sum_(n odd)c_n s^n=[C(s)-C(-s)]/2,
    |C(-s)|<=exp(-beta s+O(s^(1/3)))=o(C(s)).

The angular correction at iT lies between 1 and exp(n/(4T^2));
C'<=K C bounds its effect on the whole positive sum by 1+O(1/T).
The o(1) spectral errors have total magnitude o(C(xi T)) after
discarding a fixed finite set, exactly as in M37. Therefore

    (V q_*)(iT) ~ -i xi^2 C(xi T)/2.

The same holds for T: (T-V)q_* is E_5 by its A_4 multiplier
and the A_1 coefficients of q_*. The finite polynomials in (6.1)
are negligible. The positive-series comparison in M37 gives
R(is)/[-i A(s)] ->1, so A(s) has the M35 order-1/3 logarithmic
growth. Since beta xi=b, the second formula of (6.3) follows.

For the optional central-range assertion, let p_l be the coefficient
of P in (6.1). At l>=2 put

    C_l^*=p_l/Im(tau_l),
    c_l^*=C_l^*-i q_(a,l)^*.

The first part has finite support, and q_(a,l)^* decreases factorially;
therefore c_l^* is rapidly decreasing. At l=1 choose any real part
and imaginary part -A_1. Since tau_1 is real, B_1=tau_1 A_1 is
exactly the remaining trace compatibility. The outgoing series

    Z(r,theta,phi)=sum_(l>=1)c_l^* h_l(r)/h_l(a)
                    exp(i phi)sqrt(1-t^2)P_l'(t)

has a smooth inner trace and the usual outgoing smooth extension for
r>=a, as established in the full M34 range proof. Directly,
Im c_l^*=-q_(a,l)^* and
Im(tau_l c_l^*)=p_l-Re(tau_l)q_(a,l)^*=-q_(b,l)^*.
Thus it has the two prescribed central imaginary traces. This
is only the isolated m=1 range statement and asserts no other
azimuthal or nonlinear physical condition. QED.

Take J=84 and choose A_l,B_l to be the exact first 84 coefficients
of the actual physical q_a,q_b. This is an explicit construction:
those numbers are the finite weighted integrals of the exact M33
fields. The model then agrees with all those exact values and hence
with every v3 enclosure there, including the m_79 sign and the large
finite forced coefficients. Its later defect coefficients are zero.
The actual l=1 Green compatibility gives B_1=tau_1 A_1, so this
choice also satisfies the optional full isolated-central-range assertion.
Thus even all these finite observations plus the actual output
operator and nonzero transferred radiation carrier do not, by
themselves, establish actual nonrange.

The exact condition deliberately missing from (6.1) is

    q_R^* = Q(K_R,L_R,P_R)

for the fixed, already determined physical first-order fields and
their coefficient-one plane residual G_R. In particular q_b^* was
chosen by output completion, rather than computed from that fixed
P_b. This countermodel is not claimed to meet the physical Helmholtz,
Dirichlet or two-sphere first-order identities for those fields.
It is not a nonunique obstacle pair. It isolates the extra physical
information that must rule out the cancellation, rather than adding
a sign or endpoint hypothesis to the original Goal.

## 7. What closed and the first remaining obstruction

The actual reduction (3.5) and its even version (3.6) are unconditional
consequences of the complete M33/M35 formulas. They improve the list
of potentially large actual channels without assuming that a mixed
term is small. Formula (4.2) is an exact output-kernel representation
for the completed channels. Theorem 5.2 is a sign-free endpoint
criterion for the final phase projection. Theorem 6.1 is a precise
countertest to inferring nonrange from large completed loads, finite
coefficient enclosures, and the M37 single-carrier theorem alone.

The actual first missing step is still identifiable: obtain a valid
isolated-endpoint representation of the actual Z_6 (or its even
four-channel part) and prove its completed contrast F-G# is nonzero.
A forward asymptotic for K^0 does not supply the reflected factor
in E H^0 or K^0 h. A nonzero R_rad does not decide the sum of those
channels at both radii. Nor does it decide the # projection even if
that sum has a nonzero complex carrier. These are separate possible
cancellations, explicitly exhibited by (5.4) and (6.1).

The failed exploratory inference retained here was: a nonzero actual
order-1/3 radiation endpoint, transported with a large carrier by M37,
must survive the completed N. Equations (5.4) and (6.1) refute that
inference at its stated information level. No positive coefficient
ansatz is adopted after the actual m_77/m_79 reversal.

No new numerical probe was run. The latest v3 full-tail proof and
the selected interval records were read; their computations were not
rerun and no interval center was substituted for an exact physical
coefficient in a purported proof. No native, Git, Goal, B or frozen
file action occurred. The original fixed-plane physical Goal remains
unresolved by these bounded statements.


# Complete accompanying file: proof.md

```text
# Exact output transfer, two carrier corrections, and a radiation test

Author: finite_span_attack, GPT-6 Astra/ultra. 2026-09-09.
Status: complete bounded mathematical candidate; no native verification run.

This note acts on the completed product, in the output basis P_l'. It
does not move the transfer to individual input factors. Its new conclusions
are an exact entire carrier kernel, an all-tail two-term transport expansion,
a matching-phase mixed-radiation transport theorem, and an exact obstruction
to an unrestricted reflected-ray inference. None proves noncancellation of
the actual second-order defect N.

## 1. Definitions and precise conclusions

Let 0<a<b, put xi=a/b and D=b^2-a^2, and let y_l,j_l,h_l=j_l+i y_l
be the spherical Neumann, regular Bessel, and outgoing Hankel functions.
Choose an integer l_0 sufficiently large that y_l(a),y_l(b)<0 for
l>=l_0. Define the real sequence

    nu_l=y_l(b)/y_l(a), l>=l_0,

and choose any fixed finite real values at the remaining indices.
In the actual application a,b are the first two positive j_1 zeros;
the low values are Re[h_l(b)/h_l(a)], as in the frozen M35 comparison.
No conclusion below is uniform in changing the radii, the finite values,
or the fixed positive carrier parameter z.

Write C_n=C_n^(3/2)=P_(n+1)' and expand an entire function of exponential
type as f=sum_(n>=0) f_n^G C_n. Define

    V f=sum_(n>=0) nu_(n+1) f_n^G C_n.                 (1.1)

This is exactly V_1 in the actual output equation. The removed l=1
component of N is a constant; it can be removed after applying (1.1).

The following statements are proved in full below.

**A. Exact carrier kernel.** Put

    E_nu(w,t)=sum_(n>=0) nu_(n+1) w^n/[2^n(3/2)_n]
                    0F1(n+5/2;w^2/4) C_n(t).        (1.2)

This is entire jointly in w,t, and equals V(exp(wt)). If
f(t)=sum a_m t^m has exponential type and B_f(w)=sum m!a_m/w^(m+1),
then on any positively oriented circle lying outside the convergence
radius of this last Laurent series,

    V f(t)=(1/(2 pi i)) integral B_f(w) E_nu(w,t) dw. (1.3)

Thus (1.3) is an exact Borel-kernel action on a completed product f.
It does not assume a complex-degree interpolation or an endpoint germ.

**B. Two transport corrections.** For each fixed z>0, as T tends to
positive infinity,

    (V exp(-izt))(iT)=xi^2 exp(z xi T)
                     [1+c_1/T+c_2/T^2+O(T^-3)],     (1.4)

where

    c_1=(1-xi^2)(b^2-z^2)/(4z xi),
    c_2=c_1^2/2+[D+3z^2(1-xi^2)]/(8z^2 xi^2).       (1.5)

In particular the first correction vanishes at z=b, but then

    c_2=(1-xi^2)/(2xi^2)>0.                         (1.6)

All finitely modified modes contribute only a polynomial and do not
alter (1.4). Reflection and conjugation give the corresponding growing
ray statement for exp(+izt) at -iT. No claim on its decaying ray iT is
implicit in (1.4).

**C. Actual radiation mixed-carrier test.** Suppose

    R(t)=i gamma sum_(l>=2) (-i)^l b^(3l)(1+epsilon_l)
                P_l''(t)/[(2l-3)!!(2l-1)!!(2l+1)!!], (1.7)

where gamma>0 and epsilon_l=O(1/l), allowed to be complex. Then for
every fixed z>0,

    (V[exp(-izt)R(t)])(iT)
           /[xi^2 exp(z xi T)R(i xi T)] ->1.         (1.8)

The denominator is nonzero for every sufficiently large T. In particular,

    log |V[exp(-izt)R(t)](iT)|
      =z xi T+(3b/4^(1/3)) xi^(1/3) T^(1/3)
                      +o(T^(1/3)).                 (1.9)

The actual R_rad=K_b-V_2 K_a satisfies (1.7), with gamma=a C and
C=xi/[2b^2(1-xi^2)], by the complete exact first-order/M35 derivation
recorded in Section 8. Statement C is a test on this specified function,
not an assertion that it is an uncanceled summand of actual N.

**D. Reflected-ray countertest.** Even within the allowed finite
conventions of M35, the high-degree real Neumann tail does not determine
a universal relative decaying-ray law

    (V exp(+izt))(iT) ~ xi^2 exp(-z xi T).           (1.10)

Two permissible choices can differ by a nonzero polynomial on this ray.
This exact test identifies why (1.4) must not be reflected to a decaying
ray without retaining the finite modes and the complete kernel.

## 2. Projection onto the derivative-Legendre output basis

The leading coefficient of C_n is

    L_n=2^n(3/2)_n/n!,

and its squared norm with weight 1-t^2 on [-1,1] is
2(n+1)(n+2)/(2n+3). Rodrigues' formula, followed by n integrations
by parts, shows that the coefficient of C_n in t^(n+2r) is

    beta_(n,r)=L_n^-1 (n+2r)!/
                    [n! 4^r r! (n+5/2)_r], r>=0.  (2.1)

The endpoint terms in those integrations vanish because the
Rodrigues factor is (1-t^2)^(n+1). To check the ratio without relying
on normalization conventions, divide the r-th integral by the r=0
integral. The derivative contributes (n+2r)!/[n!(2r)!], and the
beta integral contributes

    integral t^(2r)(1-t^2)^(n+1) dt /
    integral (1-t^2)^(n+1) dt
                =(2r)!/[4^r r! (n+5/2)_r].

For r=0 the coefficient is L_n^-1 by degree and leading coefficient.
This proves (2.1). Opposite parity gives zero, and degrees below n
give zero by orthogonality.

If f(t)=sum a_m t^m has exponential type, its output coefficient is
therefore exactly

    f_n^G=L_n^-1 sum_(r>=0) a_(n+2r)(n+2r)!/
                   [n!4^r r!(n+5/2)_r].            (2.2)

Taylor convergence on [-1,1] justifies integration term by term.
Substitution of a_m=w^m/m! proves (1.2). In particular the full
alternating sum for exp(-izt) is retained in 0F1, rather than
replaced with its leading term before its tail is bounded.

For fixed compact sets of w and t, the 0F1 term in (1.2) is bounded
by exp(|w|^2/[4(n+5/2)]). The absolute polynomial coefficient sum
of C_n is bounded by a fixed geometric factor times a polynomial
in n; this follows either from the Legendre recurrence and one
derivative, or directly from its finite formula. The denominator
(3/2)_n grows at least as n!, while |nu_(n+1)|<=C xi^(n+2) by
Section 3. Thus (1.2) converges locally uniformly on C^2.

The Laurent series B_f converges uniformly on any larger circle.
The standard coefficient-extraction integral
f(t)=(2 pi i)^-1 integral exp(wt)B_f(w)dw follows from uniform
convergence there. Formula (2.2), or uniform integration on [-1,1],
then permits projection under the contour integral. The joint local
uniform convergence of (1.2) permits summing those projected terms.
This proves (1.3) for every complex t. In particular one must first
form f=fg when applying this representation to a product; (1.3)
does not factor into two such integrals with separate multipliers.

## 3. Radial coefficient expansion with a controlled whole tail

For large l the exact power series is

    -R^(l+1)y_l(R)/(2l-1)!!
             =0F1(1/2-l;-R^2/4).                    (3.1)

One elementary derivation uses j_l(R)=sqrt(pi/(2R))J_(l+1/2)(R),
the power series for J, and y_l=(-1)^(l+1)j_(-l-1), verified by
the spherical recurrence and its l=0 values. The initial series
coefficient and the gamma half-integer recurrence give exactly
(3.1). Its parameter is a noninteger half-integer, so no denominator
vanishes.

Set l=n+1. For m<=floor(n/2), each factor in
(-n-1/2)_m has modulus at least n/2. Thus the terms with 3<=m
in this range are bounded by the tail of exp(R^2/(2n)), of order
O(n^-3). For m>floor(n/2), retain the first floor(n/2) factors
of size at least n/2 and bound every remaining factor below by 1/2.
The entire absolute tail is then at most

    n^(-floor(n/2)) exp(R^2/2),

up to an inessential fixed factor. This is smaller than every
fixed power of n^-1. Consequently (3.1), including its full
infinite tail, gives

    -R^(n+2)y_(n+1)(R)/(2n+1)!!
      =1+R^2/(4n)+(R^4/32-R^2/8)/n^2+O(n^-3).       (3.2)

This also proves negativity and nonvanishing for large n. Division
of the two expansions gives

    nu_(n+1)=xi^(n+2)
      [1+D/(4n)+(D^2/32-D/8)/n^2+O(n^-3)].           (3.3)

The remainder constants depend only on the fixed radii. Finitely
many prescribed values preserve the global geometric upper bound.
There is no assertion that all low y_l(a) are nonzero.

The positive-parameter 0F1 series has the simpler uniform tail bound
obtained from (n+5/2)_m>=n^m. Hence, for fixed z,

    0F1(n+5/2;-z^2/4)
      =1-z^2/(4n)+(5z^2/8+z^4/32)/n^2+O(n^-3).      (3.4)

Multiplication of (3.3) and (3.4) gives

    xi^(-n-2)nu_(n+1) 0F1(n+5/2;-z^2/4)
          =1+A/n+B/n^2+O(n^-3),                    (3.5)

where

    A=(D-z^2)/4,
    B=(D-z^2)^2/32+(5z^2-D)/8.                     (3.6)

This coefficient asymptotic will be used only within the full-tail
argument below, not on a possibly alternating reflected sum.

## 4. All-index angular bounds and Poisson summation

At iT, T>0, every term in the finite formula for C_n has phase i^n.
Writing

    C_n(iT)=i^n L_n T^n E_n(T),

one has E_n(T)>=1. Its r-th lower-power term divided by the preceding
term is

    (n-2r+2)(n-2r+1)/[4r(n-r+3/2)T^2]
                                             <=n/(4rT^2). (4.1)

The inequality follows by expansion, or from
(n-2r+2)(n-2r+1)<=n(n-r+3/2) for 1<=r<=floor(n/2).
Therefore

    1<=E_n(T)<=exp(n/(4T^2))                         (4.2)

for all n, not merely in a bounded saddle window. Its first two
lower-power terms are

    n(n-1)/[4(n+1/2)T^2],
    n(n-1)(n-2)(n-3)/[32(n+1/2)(n-1/2)T^4].         (4.3)

The terms after these are bounded by
exp(n/(4T^2))(n/(4T^2))^3/6.

Let mu=z xi T and let X have Poisson distribution of mean mu.
Apart from finitely many initial polynomial terms, formulas (1.2)
and (3.5) give the normalized expression in (1.4) as

    E[(1+A/X+B/X^2+O(X^-3)) E_X(T)].                 (4.4)

The expression with inverse powers is used only for sufficiently
large X. For all other indices the original exact coefficient is
used. They have exponentially small normalized contribution.

Here is the full-tail justification of (4.4). The normalized exact
radial coefficient in (3.5) is uniformly bounded at all indices;
(4.2) supplies exp(X/(4T^2)) as an all-index angular bound. The
Poisson generating identity E exp(sX)=exp(mu(exp(s)-1)) and fixed
positive/negative choices of s show that X outside [mu/2,2mu]
has exponentially small contribution, also with this angular weight.
This follows directly from exponential Markov bounds, adjusting s
by 1/(4T^2). The same holds for fixed initial modes. Thus a uniform
asymptotic estimate in the central interval can be summed with a
rigorously negligible entire complement.

On that interval, (4.3) and its remainder give

    E_X(T)=1+X/(4T^2)-3/(8T^2)
                           +X^2/(32T^4)+O(T^-3).   (4.5)

For example, the error in the first rational coefficient is
O(1/(XT^2)), that in the second is O(X/T^4), and all higher
terms are O(X^3/T^6); these are O(T^-3) there.

The needed Poisson identities, with any fixed low indices omitted,
are

    E X=mu, E X^2=mu^2+mu,
    E(1/X)=1/mu+1/mu^2+O(mu^-3),
    E(1/X^2)=1/mu^2+O(mu^-3).                       (4.6)

For completeness, expand 1/X about mu to the cubic term on the
central interval. Its remaining exact term is
(X-mu)^4/(mu^4 X). The identities
E(X-mu)=0, E(X-mu)^2=mu, E(X-mu)^3=mu,
E(X-mu)^4=3mu^2+mu, obtained by differentiating the generating
function, bound the remainder by O(mu^-3). The exponentially
small tails justify using full centered moments. A quadratic
expansion proves the second inverse-moment identity in the same
way. This proves (4.6) without a formal saddle approximation.

Multiplying (3.5) and (4.5), then using (4.6), yields

    c_1=A/(z xi)+z xi/4,
    c_2=(A+B)/(z^2 xi^2)-3/8+z^2 xi^2/32+A/4.        (4.7)

Substitution of (3.6) gives (1.5), and z=b gives (1.6).
All omitted terms have expectation O(T^-3) by the central bounds
and the controlled complement. This completes the proof of B.

## 5. A phase-controlled transfer lemma for completed functions

We first prove a reusable lemma. Suppose c_n>0 satisfy

    (n+1)c_(n+1)<=K c_n,                            (5.1)

and let d_n/c_n ->1, possibly with complex d_n. Put

    F(t)=-i sum_(n>=0)(-i)^n d_n t^n,
    C(s)=sum_(n>=0)c_n s^n.

Assume C(s) dominates every fixed polynomial as s tends to positive
infinity. Then

    (V F)(iT)/[-i xi^2 C(xi T)] ->1.                (5.2)

In particular F(i xi T)/[-i C(xi T)] ->1, so one can replace the
denominator in (5.2) by xi^2 F(i xi T).

**Proof.** Formula (2.2) gives the exact coefficient

    F_n^G=-i(-i)^n L_n^-1
       sum_(r>=0)(-1)^r d_(n+2r)(n+2r)!/
                      [n!4^r r!(n+5/2)_r].         (5.3)

By (5.1), c_(n+2r)/c_n<=K^(2r)n!/(n+2r)!.
Since |d_m|<=C_0 c_m at all m, the absolute contribution of every
r>=1 in (5.3), divided by c_n, is at most

    C_0[exp(K^2/[4(n+5/2)])-1]=O(1/n).             (5.4)

Thus, after controlling the full alternating tail,

    F_n^G=-i(-i)^n L_n^-1 c_n(1+o(1)).              (5.5)

Multiply by nu_(n+1)=xi^(n+2)(1+O(1/n)) and evaluate with (4.2).
The unperturbed positive sum is between C(xi T) and
C(xi T exp(1/(4T^2))). Differentiating its positive series and
using (5.1) gives C'(s)<=K C(s) for s>=0. The ratio of these
two bounds is therefore at most

    exp(K xi T[exp(1/(4T^2))-1])=1+O(1/T).          (5.6)

For the o(1) coefficient errors, discard a fixed finite set and
make the remaining relative errors arbitrarily small. The finite
part is polynomial and is negligible by the assumed growth of C;
the remaining absolute error is bounded by the same positive sum.
This proves (5.2). The assertion for F follows by the identical
positive-series argument without E_n. QED.

This lemma explicitly controls the alternating projection in (5.3).
It is not valid just because a spectral sequence has a pointwise
O(1/n) asymptotic: its positive Taylor comparison and factorial
ratio (5.1) are load-bearing assumptions.

## 6. Application to the exact radiation model

Let R be (1.7), first set all epsilon_l=0, and write

    R_0(t)=-i sum_(n>=0)(-i)^n a_n t^n, a_n>0.

The finite Legendre formula shows explicitly that

    a_n=gamma sum_(r>=0) b^(3l)/
           [(2l-3)!!(2l-1)!!(2l+1)!!]
           (2n+4+2r)!/[2^(n+2+2r)r!(n+2+r)!n!],
    l=n+2+2r.                                      (6.1)

There are no alternating summands in (6.1): the Legendre sign
(-1)^r cancels the phase gained by shifting l by 2r. The actual
Taylor coefficient is a_n(1+eta_n), where eta_n is a positive
weighted average of epsilon_(n+2+2r). Consequently eta_n=O(1/n).

Compare each r-th summand at n+1 with the same summand at n.
Its exact ratio is

    b^3(2n+5+2r)/
       [(n+1)(2l-1)(2l+1)(2l+3)]
                   <=b^3/[4(n+1)^3].               (6.2)

Indeed 2n+5+2r<=2l+1 and
(2l-1)(2l+3)>=(2n+3)(2n+7)>=4(n+1)^2.
Summing the positive terms proves

    a_(n+1)<=A a_n/(n+1)^3, A=b^3/4.               (6.3)

For z>0 define

    c_n=sum_(m=0)^n z^(n-m)a_m/(n-m)!,
    d_n=sum_(m=0)^n z^(n-m)a_m(1+eta_m)/(n-m)!.

These are exactly the Taylor comparisons for exp(-izt)R(t).
From (6.3), differentiation of exp(zs)sum a_m s^m gives
(n+1)c_(n+1)<=(z+A)c_n. Also d_n/c_n ->1. To see the latter
without assuming a saddle formula, fix M. After factoring z^n/n!,
the numerator weight from m<=M is O(n^M), whereas the single
positive term m=M+1 in c_n is bounded below by a positive
constant times n^(M+1). Thus the proportion at every fixed
finite set of m tends to zero. The remaining eta_m are uniformly
small when M is large. This proves the claimed ratio.

Finally C(s)=exp(zs)sum a_n s^n>=a_0 exp(zs), so it dominates
every polynomial. The lemma of Section 5 now proves (1.8), acting
on the full product exp(-izt)R rather than on its separate factors.

For completeness the exact growth of R used in (1.9) can be checked
directly. In the imaginary-ray sum, let c_l=(2l)!/[2^l(l!)^2] be
the leading coefficient of P_l. Apart from gamma and T^-2, the
positive ideal coefficient is

    l(l-1)c_l/[(2l-3)!!(2l-1)!!(2l+1)!!]
       =4^-l r_l/(l!)^3,
    r_l=l(l-1)(2l-1)/(2l+1) *16^l/binom(2l,l)^2.

For l>=2 the elementary central-binomial bounds give
(3/10)l^2<=r_l<=9l^4. The exact differentiated-Legendre lower
terms at iT have the same phase and a multiplier between 1 and
exp(l/(2T^2)). Thus, with x=b^3T/4, the ideal positive sum has
logarithm 3x^(1/3)+o(T^(1/3)): the term l=floor(x^(1/3)) gives
the lower bound by log(l!)=l log l-l+O(log(l+1)); for the upper
bound absorb a polynomial in l into exp(epsilon l) and use
sum x^l/(l!)^3<=exp(3x^(1/3)), then let epsilon decrease to zero.
The all-index extra factor exp(l/(2T^2)) replaces x by
x exp(1/(2T^2)) and has no effect on the limit. The complex
epsilon_l errors tend uniformly to zero in the tail, so rotating
by i leaves an eventually positive real part bounded below by
half of that tail. The finitely many discarded terms are polynomial.
Hence R(iT) is eventually nonzero and

    log|R(iT)|=(3b/4^(1/3))T^(1/3)+o(T^(1/3)).       (6.4)

Combining (6.4) with (1.8) proves (1.9).

## 7. Exact reflected-ray obstruction from permissible finite modes

The growing-ray theorem cannot be converted into a relative statement
on the opposite ray by discarding low modes. Here is a test using
precisely the conventions allowed by the frozen comparison.

For every sufficiently large l, the regular Bessel power series gives
j_l(a)>0,j_l(b)>0, and

    nu_l j_l(a)/j_l(b)=xi^(2l+1)(1+O(1/l))<1.

The Wronskian-free algebraic identity

    Re[h_l(b)/h_l(a)]-nu_l
       =[j_l(b)-nu_l j_l(a)]j_l(a)/|h_l(a)|^2        (7.1)

is therefore strictly positive at every sufficiently large l.
Choose two valid cutoff conventions whose l_0 values differ by one
at such an index l_*. Their V operators differ only by the nonzero
scalar (7.1) at that degree.

Choose z=a. By (2.2), the coefficient of P_(l_*)' in exp(+iat) is
nonzero for large l_*: the 0F1 factor is 1+O(1/l_*) and its
prefactor is nonzero. The difference of the two transferred fields
is thus exactly a nonzero constant times P_(l_*)'(t). At iT this
is a nonzero polynomial, whose magnitude has polynomial growth.
If both cutoffs obeyed (1.10), their difference would be
o(exp(-a xi T)), a contradiction. This proves statement D.

This is not an assertion about which of the two complete transforms
has which additional asymptotic component. It is an exact obstruction
to inferring a universal relative reflected-decay law from the common
infinite tail. Finite polynomials themselves satisfy the order-1/2
necessary bound, but multiplying them by standing carriers can matter
in the actual quadratic defect. The finite conventions cancel between
the full standing and radiation decomposition only when every term
is retained; the countertest does not change actual N.

## 8. Actual dependencies, use, and unresolved point

The kernel and pure-carrier statements A, B, D above depend only on
the fixed radial functions and have been proved here without M33 or
M34 verdicts. The radiation statement C is proved for the explicit
class (1.7). Its actual application uses the following mathematical
identities from the complete frozen first-order proof and M35:

    Y_l=C(-i)^l (b^2/a)^l/(2l-3)!! [1+O(1/l)],
    rho_l=h_l(b)/h_l(a)-y_l(b)/y_l(a)
       =i a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    R_rad=sum_(l>=2)rho_lY_l P_l''.

Their product is (1.7) with gamma=aC. The first identity is a
consequence of the actual bounded solution HS=q and its entire
analytic tail estimate, not a fit to computed coefficients. The
second follows by the exact expression
rho_l=[j_l(b)-nu_l j_l(a)]/h_l(a), the regular Bessel series and
(3.2). The complete carrying source texts are:

- continuation_006/shape_incidence_continuation/
  COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA-256
  7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
- The same directory/HIGHER_ORDER_ASYMPTOTIC_NOTE.md, SHA-256
  ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3.
- continuation_006/actual_noncancellation_followup/
  TRIPLE_FACTORIAL_DECOMPOSITION.md, SHA-256
  c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f.
- The same directory/ENDPOINT_RESEARCH_BOUNDARY.md, read in full.
- continuation_006/second_order_independent_attack/
  SECOND_ORDER_RANGE_AUDIT.md, SHA-256
  a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65.

In that exact application the completed load is

    q_R=-[K_R P_R+(1-t^2)K_R# L_R
               -K_R# P_R#-(1-t^2)K_R L_R#]/(2i kappa_R),
    N_nu=sum_(l>=2)[nu_l q_(a,l)-q_(b,l)]P_l'.

Formula (1.3) applies to q_a as written. Statement C supplies one
rigorously transported mixed radiation carrier, but q_a has not
been decomposed into a sum for which that carrier has a uniquely
nonzero coefficient at an isolated endpoint. In particular its
counterpropagating factors, finite polynomial cross terms, and
possible equal-endpoint cancellation with q_b remain present.
The matching-phase hypotheses of Section 5 have not been proved
for the actual completed q_a or N_nu. No assertion of actual N
growth follows from the present results.

No complex angular-order interpolation or unproved Mellin inversion
was used. A separately communicated identity for integer-order radial
coefficients has a positive integral part and a finite-segment correction;
it is not a proved finite-measure Mellin representation of the ratio
nu_l. The other investigation reports exponential growth at the zero
endpoint of a proposed normalized-y generating-function cut, so a
finite-measure or quotient-Mellin bridge has not been established.
Neither that report nor a contour displacement, quotient-zero estimate,
or vertical-growth estimate is a premise here. The explicit carrier
kernel (1.2) avoids those assumptions, at the cost of retaining a
complete spectral sum in its endpoint analysis.

No original same-data pair, nonlinear plane endpoint, all-orders
continuation, or unrestricted physical uniqueness theorem is claimed.
No frozen source, repository control file, Goal, B, native process,
or publication was changed or started by this bounded task.


# Complete accompanying file: SPECIAL_CARRIER_PRODUCT_IDENTITY.md

```text
# Exact explanation of the z=b cancellation

This supporting identity was suggested by azimuthal_audit during direct
coordination and independently checked here. It is not a cancellation
claim about N. It explains the vanishing c_1 and positive c_2 of the
complete output-transfer theorem by a separate exact coefficient identity.

The convergent plane Legendre series and its termwise derivative give

    exp(-izt)=sum_(l>=1) (2l+1)(-i)^(l-1) j_l(z)/z *P_l'(t).

This also follows directly from the exact 0F1 projection in the main
proof, so no additional expansion premise is needed. At every
sufficiently large index define

    M_l=[b j_l(b)y_l(b)]/[a j_l(a)y_l(a)].

Its denominators are nonzero there. At these indices one has exactly

    nu_l [(2l+1)(-i)^(l-1)j_l(b)/b]
       =xi^2 M_l [(2l+1)(-i)^(l-1)j_l(a)/a].

Thus V exp(-ibt)=xi^2 M exp(-iat) modulo finitely many modes, where
M acts on the complete output expansion. If some low j_l(a) is zero,
the undivided left-hand side is kept and placed into that finite
polynomial. In particular no division by the resonant j_1(a)=0 is
made in the actual two-sphere setting.

The convergent regular and irregular Bessel series, with the whole-tail
bounds of the main proof, yield

    R j_l(R)y_l(R)
       =-1/(2l+1) [1+R^2/(2l^2)+O(l^-3)].

To see the cancellation explicitly, the first regular correction is
-R^2/[2(2l+3)] and the first irregular correction is
+R^2/[2(2l-1)]. Their sum is
2R^2/[(2l-1)(2l+3)]=R^2/(2l^2)+O(l^-3).
The R^4 coefficients at order l^-2 are 1/32+1/32-1/16=0;
terms of degree at least R^6 have magnitude O(l^-3) for fixed R
by the proved full series estimates. Therefore

    M_l=1+(b^2-a^2)/(2l^2)+O(l^-3).

There is no 1/l term. On the forward ray for exp(-iat), the same
whole Poisson-summation estimates used in the main proof show that
the l^-2 multiplier contributes 1/(a^2T^2)+O(T^-3), relative to
exp(aT). Finite polynomials are exponentially negligible there.
Consequently

    V exp(-ibt)(iT)
      =xi^2 exp(aT)[1+(b^2-a^2)/(2a^2T^2)+O(T^-3)],

in agreement with c_1=0 and c_2=(1-xi^2)/(2xi^2)>0.
This exact regular-irregular product identity shows why a leading
coefficient transport alone would miss the first surviving correction.

```


# Complete accompanying file: exact_coefficient_checks_stdlib.py

```python
"""Exact coefficient checks with Python's standard library only.

Finite exact checks, not a substitute for the all-index written proof.
The original SymPy attempt and its import failure are preserved separately.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import sys

def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for j,v in enumerate(a):out[j]+=v
    for j,v in enumerate(b):out[j]+=v
    return out
def scale(a,c):return [v*c for v in a]
def legendre(n):
    if n==0:return [F(1)]
    a,b=[F(1)],[F(0),F(1)]
    for j in range(1,n):
        a,b=b,scale(add(scale([F(0)]+b,2*j+1),scale(a,-j)),F(1,j+1))
    return b
def derivative(a):return [j*a[j] for j in range(1,len(a))]
def rf(x,n):
    ans=F(1)
    for j in range(n):ans*=x+j
    return ans
def integral_weighted_monomial_times(a,p):
    out=F(0)
    for j,v in enumerate(a):
        m=j+p
        if m%2==0:out+=v*(F(2,m+1)-F(2,m+3))
    return out

projection=[]
for n in range(9):
    cn=derivative(legendre(n+1))
    leading=cn[-1]
    norm=F(2*(n+1)*(n+2),2*n+3)
    assert leading==2**n*rf(F(3,2),n)/factorial(n)
    for r in range(6):
        observed=integral_weighted_monomial_times(cn,n+2*r)/norm
        claimed=F(factorial(n+2*r),factorial(n)*4**r*factorial(r))/(
            leading*rf(n+F(5,2),r))
        assert observed==claimed,(n,r,observed,claimed)
        projection.append({'n':n,'r':r,'coefficient':str(observed)})

angular=[]
for n in range(2,13):
    cn=derivative(legendre(n+1))
    observed=-cn[n-2]/cn[n]
    claimed=F(n*(n-1),1)/(4*(n+F(1,2)))
    assert observed==claimed
    if n>=4:
        observed2=cn[n-4]/cn[n]
        claimed2=F(n*(n-1)*(n-2)*(n-3),1)/(32*(n+F(1,2))*(n-F(1,2)))
        assert observed2==claimed2
    angular.append({'n':n,'first_lower_positive_ratio':str(observed)})

class Poly:
    """Rational polynomials in three variables D,z,xi."""
    def __init__(self,value=0):
        self.p={k:F(v) for k,v in value.items() if v} if isinstance(value,dict) else ({(0,0,0):F(value)} if value else {})
    def __add__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out=self.p.copy()
        for k,v in other.p.items():out[k]=out.get(k,F(0))+v
        return Poly(out)
    __radd__=__add__
    def __neg__(self):return Poly({k:-v for k,v in self.p.items()})
    def __sub__(self,other):return self+-1*other
    def __rsub__(self,other):return other+-self
    def __mul__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out={}
        for k,v in self.p.items():
            for h,w in other.p.items():
                q=tuple(a+b for a,b in zip(k,h))
                out[q]=out.get(q,F(0))+v*w
        return Poly(out)
    __rmul__=__mul__
    def __pow__(self,n):
        out=Poly(1)
        for _ in range(n):out=out*self
        return out
    def substitute(self,values):
        out=Poly()
        for k,v in self.p.items():
            term=Poly(v)
            for e,val in zip(k,values):term=term*val**e
            out=out+term
        return out
    def record(self):return [{'powers_D_z_xi':list(k),'coefficient':str(v)} for k,v in sorted(self.p.items())]

D,z,x=Poly({(1,0,0):1}),Poly({(0,1,0):1}),Poly({(0,0,1):1})
A=(D-z*z)*F(1,4)
B=(D-z*z)**2*F(1,32)+(5*z*z-D)*F(1,8)
delta=D-z*z+z*z*x*x
assert not (4*A+z*z*x*x-delta).p
c2_scaled_raw=32*(A+B)-12*z*z*x*x+z**4*x**4+8*A*z*z*x*x
c2_scaled_compact=delta**2+4*(D+3*z*z*(1-x*x))
assert not (c2_scaled_raw-c2_scaled_compact).p
special_delta=delta.substitute([z*z*(1-x*x),z,x])
assert not special_delta.p
special_c2_scaled=c2_scaled_compact.substitute([z*z*(1-x*x),z,x])
assert not (special_c2_scaled-16*z*z*(1-x*x)).p

# The radial second coefficient of y_b/y_a: use aa=D, bb=z as
# independent dummy indeterminates in this purely polynomial identity.
aa,bb=D,z
ya1,yb1=aa*F(1,4),bb*F(1,4)
ya2,yb2=aa*aa*F(1,32)-aa*F(1,8),bb*bb*F(1,32)-bb*F(1,8)
ratio2=yb2+ya1*ya1-ya2-yb1*ya1
ratio2_claim=(bb-aa)**2*F(1,32)-(bb-aa)*F(1,8)
assert not (ratio2-ratio2_claim).p

result={
    'arithmetic':'Python standard-library arbitrary integers and Fraction; no floating-point arithmetic',
    'python_version':sys.version,
    'projection_checks':projection,
    'angular_checks':angular,
    'c2_times_32_z_squared_xi_squared':c2_scaled_compact.record(),
    'z_equals_b_c1':'0',
    'z_equals_b_c2':'(1-xi^2)/(2xi^2)',
    'all_assertions_satisfied':True,
    'scope':'Exact finite algebra checks only. Whole-tail and limiting claims are proved in EXACT_OUTPUT_TRANSFER.md. No actual-N noncancellation test.'}
out=Path(__file__).with_name('exact_coefficient_checks_stdlib.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_assertions_satisfied':True,'projection_count':len(projection),
    'angular_count':len(angular),'z_equals_b_c2':result['z_equals_b_c2'],'output':str(out)},indent=2))

```


# Complete accompanying file: exact_coefficient_checks_stdlib.json

```text
{
  "arithmetic": "Python standard-library arbitrary integers and Fraction; no floating-point arithmetic",
  "python_version": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "projection_checks": [
    {
      "n": 0,
      "r": 0,
      "coefficient": "1"
    },
    {
      "n": 0,
      "r": 1,
      "coefficient": "1/5"
    },
    {
      "n": 0,
      "r": 2,
      "coefficient": "3/35"
    },
    {
      "n": 0,
      "r": 3,
      "coefficient": "1/21"
    },
    {
      "n": 0,
      "r": 4,
      "coefficient": "1/33"
    },
    {
      "n": 0,
      "r": 5,
      "coefficient": "3/143"
    },
    {
      "n": 1,
      "r": 0,
      "coefficient": "1/3"
    },
    {
      "n": 1,
      "r": 1,
      "coefficient": "1/7"
    },
    {
      "n": 1,
      "r": 2,
      "coefficient": "5/63"
    },
    {
      "n": 1,
      "r": 3,
      "coefficient": "5/99"
    },
    {
      "n": 1,
      "r": 4,
      "coefficient": "5/143"
    },
    {
      "n": 1,
      "r": 5,
      "coefficient": "1/39"
    },
    {
      "n": 2,
      "r": 0,
      "coefficient": "2/15"
    },
    {
      "n": 2,
      "r": 1,
      "coefficient": "4/45"
    },
    {
      "n": 2,
      "r": 2,
      "coefficient": "2/33"
    },
    {
      "n": 2,
      "r": 3,
      "coefficient": "56/1287"
    },
    {
      "n": 2,
      "r": 4,
      "coefficient": "14/429"
    },
    {
      "n": 2,
      "r": 5,
      "coefficient": "28/1105"
    },
    {
      "n": 3,
      "r": 0,
      "coefficient": "2/35"
    },
    {
      "n": 3,
      "r": 1,
      "coefficient": "4/77"
    },
    {
      "n": 3,
      "r": 2,
      "coefficient": "6/143"
    },
    {
      "n": 3,
      "r": 3,
      "coefficient": "24/715"
    },
    {
      "n": 3,
      "r": 4,
      "coefficient": "6/221"
    },
    {
      "n": 3,
      "r": 5,
      "coefficient": "36/1615"
    },
    {
      "n": 4,
      "r": 0,
      "coefficient": "8/315"
    },
    {
      "n": 4,
      "r": 1,
      "coefficient": "8/273"
    },
    {
      "n": 4,
      "r": 2,
      "coefficient": "16/585"
    },
    {
      "n": 4,
      "r": 3,
      "coefficient": "16/663"
    },
    {
      "n": 4,
      "r": 4,
      "coefficient": "88/4199"
    },
    {
      "n": 4,
      "r": 5,
      "coefficient": "88/4845"
    },
    {
      "n": 5,
      "r": 0,
      "coefficient": "8/693"
    },
    {
      "n": 5,
      "r": 1,
      "coefficient": "8/495"
    },
    {
      "n": 5,
      "r": 2,
      "coefficient": "16/935"
    },
    {
      "n": 5,
      "r": 3,
      "coefficient": "16/969"
    },
    {
      "n": 5,
      "r": 4,
      "coefficient": "104/6783"
    },
    {
      "n": 5,
      "r": 5,
      "coefficient": "104/7429"
    },
    {
      "n": 6,
      "r": 0,
      "coefficient": "16/3003"
    },
    {
      "n": 6,
      "r": 1,
      "coefficient": "64/7293"
    },
    {
      "n": 6,
      "r": 2,
      "coefficient": "480/46189"
    },
    {
      "n": 6,
      "r": 3,
      "coefficient": "320/29393"
    },
    {
      "n": 6,
      "r": 4,
      "coefficient": "80/7429"
    },
    {
      "n": 6,
      "r": 5,
      "coefficient": "384/37145"
    },
    {
      "n": 7,
      "r": 0,
      "coefficient": "16/6435"
    },
    {
      "n": 7,
      "r": 1,
      "coefficient": "64/13585"
    },
    {
      "n": 7,
      "r": 2,
      "coefficient": "32/5187"
    },
    {
      "n": 7,
      "r": 3,
      "coefficient": "64/9177"
    },
    {
      "n": 7,
      "r": 4,
      "coefficient": "16/2185"
    },
    {
      "n": 7,
      "r": 5,
      "coefficient": "2176/294975"
    },
    {
      "n": 8,
      "r": 0,
      "coefficient": "128/109395"
    },
    {
      "n": 8,
      "r": 1,
      "coefficient": "128/51051"
    },
    {
      "n": 8,
      "r": 2,
      "coefficient": "128/35581"
    },
    {
      "n": 8,
      "r": 3,
      "coefficient": "128/29325"
    },
    {
      "n": 8,
      "r": 4,
      "coefficient": "256/52785"
    },
    {
      "n": 8,
      "r": 5,
      "coefficient": "256/50025"
    }
  ],
  "angular_checks": [
    {
      "n": 2,
      "first_lower_positive_ratio": "1/5"
    },
    {
      "n": 3,
      "first_lower_positive_ratio": "3/7"
    },
    {
      "n": 4,
      "first_lower_positive_ratio": "2/3"
    },
    {
      "n": 5,
      "first_lower_positive_ratio": "10/11"
    },
    {
      "n": 6,
      "first_lower_positive_ratio": "15/13"
    },
    {
      "n": 7,
      "first_lower_positive_ratio": "7/5"
    },
    {
      "n": 8,
      "first_lower_positive_ratio": "28/17"
    },
    {
      "n": 9,
      "first_lower_positive_ratio": "36/19"
    },
    {
      "n": 10,
      "first_lower_positive_ratio": "15/7"
    },
    {
      "n": 11,
      "first_lower_positive_ratio": "55/23"
    },
    {
      "n": 12,
      "first_lower_positive_ratio": "66/25"
    }
  ],
  "c2_times_32_z_squared_xi_squared": [
    {
      "powers_D_z_xi": [
        0,
        2,
        0
      ],
      "coefficient": "12"
    },
    {
      "powers_D_z_xi": [
        0,
        2,
        2
      ],
      "coefficient": "-12"
    },
    {
      "powers_D_z_xi": [
        0,
        4,
        0
      ],
      "coefficient": "1"
    },
    {
      "powers_D_z_xi": [
        0,
        4,
        2
      ],
      "coefficient": "-2"
    },
    {
      "powers_D_z_xi": [
        0,
        4,
        4
      ],
      "coefficient": "1"
    },
    {
      "powers_D_z_xi": [
        1,
        0,
        0
      ],
      "coefficient": "4"
    },
    {
      "powers_D_z_xi": [
        1,
        2,
        0
      ],
      "coefficient": "-2"
    },
    {
      "powers_D_z_xi": [
        1,
        2,
        2
      ],
      "coefficient": "2"
    },
    {
      "powers_D_z_xi": [
        2,
        0,
        0
      ],
      "coefficient": "1"
    }
  ],
  "z_equals_b_c1": "0",
  "z_equals_b_c2": "(1-xi^2)/(2xi^2)",
  "all_assertions_satisfied": true,
  "scope": "Exact finite algebra checks only. Whole-tail and limiting claims are proved in EXACT_OUTPUT_TRANSFER.md. No actual-N noncancellation test."
}

```


# Complete accompanying file: proof.md

```text
# An exact standing/actual decomposition with a nonzero radiation remainder

Complete author candidate, 2026-09-08 UTC. This is a new linear spectral
decomposition of the specified first-order field, together with exact
identities for its quadratic load. It does not assert noncancellation
of the full second-order defect N, a second-order obstruction, or a
solution of the original fixed-plane obstacle problem.

## 1. Explicit first-order dependency and notation

Set k=1, d=e_z. Let a,b be the unique roots of sin r−r cos r in
(4.493,4.494) and (7.725,7.726). Set ξ=a/b, β=b²/a,
h_l=j_l+i y_l, τ_l=h_l(b)/h_l(a), and κ_R=j_1'(R), R=a,b.
The base field is U_0=j_1(r)(θ_x+iθ_y).

We use the exact first-order solution proved in the complete frozen
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA256
7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
That proof, including its finite interval certificate and analytic tail
argument, is a carrying dependency, not an earlier verdict.

Here are the actual sequences from that proof. Put Y_0=Y_1=0,

    δ_j=τ_j−bar(τ_j),       d_j=j(j−1)/(2(2j+1)),
    r_j=(−i)^j[j_j(b)−bar(τ_j)j_j(a)]/2,
    e_j=τ_j−bar(τ_(j−2)),   q_j=(r_(j−2)−r_j)/e_j.

The bounded sequence S, indexed by j≥2, is the unique solution HS=q,
where

    (HS)_j =
       [1+d_jδ_j/e_j+d_(j−2)δ_(j−2)/e_j]S_j
       −[d_(j−2)δ_(j−2)/e_j]S_(j−2)
       −[(1+d_j)δ_j/e_j]S_(j+2).

Missing S_0,S_1 terms have zero coefficients. Every e_j is nonzero.
Define Y_j=S_j−S_(j+2). The proved solution satisfies the complete
infinite boundary system and has supergeometric decay.
For the positive carrier statement in Section 7 we also use the
explicit tail consequence, derived again below where needed,

    Y_l=C(−i)^l β^l/(2l−3)!! [1+O(1/l)],
    C=ξ/[2b²(1−ξ²)]>0.                                  (1)

Its complete derivation is in HIGHER_ORDER_ASYMPTOTIC_NOTE.md,
SHA256 ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3.
No numerical values of Y are used in this new proof.

Let B be the real angular coefficient operator

    (Bu)_j=−j(j−1)u_j
                 +2(2j+1)Σ_(l>j, l≡j mod 2)u_l.         (2)

Thus (1−t²)Σu_lP_l''(t)=Σ(Bu)_jP_j(t).
The actual boundary functions are

    α_a,l=Y_l,             α_b,l=τ_lY_l,
    K_R=Σ_(l≥2)α_R,l P_l'',
    λ_R,l=h_l'(R)/h_l(R)=C_R,l+iJ_R,l,
    L_R=Σ_(l≥2)λ_R,l α_R,l P_l'',
    G_R=Σ_(l≥0)g_R,lP_l,
    g_R,l=−i(2l+1)i^l/[R²h_l(R)],
    P_R=Σ_(l≥0)λ_R,l(B bar(α_R))_lP_l+G_R.              (3)

The last line is the actual azimuth-zero radial derivative, by the
complete first-order boundary equation and the spherical Wronskian.

## 2. The factorial sequence classes

For each positive integer s let A_s consist of sequences u_l for which
there are finite A,C>0 such that

    |u_l|≤C A^l/(l!)^s for every l≥0.                    (4)

Finite alterations do not change membership. Conjugation, fixed index
shifts, multiplication by polynomial or geometric factors, finite sums,
and parity tail summation preserve A_s. Division by a sequence whose
absolute value is bounded below by cη^l, c,η>0, also preserves A_s.
Coefficientwise products satisfy A_s·A_t⊂A_(s+t).
Also A_(s+1)⊂A_s.

For completeness, a fixed shift changes factorials only by a polynomial,
and every polynomial is bounded by a fixed exponential. For a tail,
l!/(l+m)!≤1/m!, so

    Σ_(m≥0) A^(l+m)/((l+m)!)^s
       ≤ A^l/(l!)^s Σ_(m≥0) A^m/(m!)^s.

This proves the claimed tail closure and hence closure under B in (2).
The other assertions follow directly from (4).

These are assertions about spectral coefficients. Multiplication of
the associated entire functions is not coefficientwise multiplication:
it mixes angular degrees. In particular an A_3 field times an A_1 field
is not generally an A_3 field. No such closure is used below.

If u∈A_s, any of Σu_lP_l, Σu_lP_l' or Σu_lP_l'' is entire and obeys

    |F(t)|≤C_0 exp(C_1(1+|t|)^(1/s)).                    (5)

Indeed the sum of absolute polynomial coefficients of P_l is at most
3^l, by its recurrence; differentiation introduces only a polynomial
factor in l. Absorb that factor into an exponential in (4). With
M=1+|t|, the resulting sum is bounded by
Σ(BM)^l/(l!)^s≤exp(s(BM)^(1/s)). The last inequality follows by
retaining terms of degree sl in the exponential series and using
(sl)!/(l!)^s≤s^(sl).

Conversely, every entire function with a bound C exp(B|t|) has its
coefficients in the P_l' expansion in A_1. Cauchy's estimate at radius
n/B bounds its Taylor coefficients by C(eB/n)^n. The elementary
factorial estimate n!=exp(n log n−n+O(log(n+1))) then bounds them by
C B_1^n/n!. Taylor tails on [-1,1] have the same factorial bound,
up to fixed index shifts. Projecting such a tail onto P_l' with the
positive weight 1−t² changes the bound only by a polynomial in l,
because ||P_l'||²_(L²(1−t²))=2l(l+1)/(2l+1).
Orthogonality removes the preceding Taylor polynomial. This proves
the assertion. Ordinary multiplication of finitely many entire
functions of exponential type preserves exponential type and hence
this A_1 coefficient conclusion.

## 3. The explicit real radial comparison

Choose a sufficiently large integer L such that, for l≥L−2,
y_l(a),y_l(b) are negative, and, for j≥L,

    ν_l:=y_l(b)/y_l(a)>0,
    |ν_j−ν_(j−2)|≥c ξ^(j−1),
    |e_j|≥c ξ^(j−1)                                    (6)

for some c>0. These conditions are proved below; the construction
does not rely on a numerical choice of L.
For the finitely many l<L−2, define ν_l=Re τ_l.

For j≥L put

    r_j^0=(−i)^j[j_j(b)−ν_j j_j(a)]/2,
    e_j^0=ν_j−ν_(j−2),
    S_j^0=(r_(j−2)^0−r_j^0)/e_j^0.

Set S_j^0=0 for 2≤j<L, and define

    Y_j^0=S_j^0−S_(j+2)^0,  j≥2,
    Y_0^0=Y_1^0=0,
    α_a,l^0=Y_l^0,       α_b,l^0=ν_lY_l^0.              (7)

In r_(L−2)^0 and r_(L−1)^0 use the same displayed r^0 formula.
This is an explicit comparison sequence: it sets the real-transfer
tail operator to the identity and solves its forcing by division.
It is not claimed to satisfy the physical plane-wave boundary problem.

The needed radial facts follow from the all-order bounds already
proved in the first-order dependency:

    |j_l(R)|≤R^l/(2l+1)!!,
    (2l−1)!! R^(−l−1)≤|h_l(R)|
      ≤(2l−1)!! R^(−l−1)exp(R²/(l+1)).                 (8)

On 0<R≤b the ratio |j_l|/|h_l| tends uniformly to zero as l grows.
Thus y_l cannot vanish there for sufficiently large l, and its
small-positive-R sign is negative. Since |h_l|²=j_l²+y_l²,

    y_l(R)=−(2l−1)!!R^(−l−1)[1+O(1/l)],
    ν_l=ξ^(l+1)[1+O(1/l)].                             (9)

Consequently e_j^0=ξ^(j−1)(ξ²−1)[1+O(1/j)], and the
same leading formula holds for e_j. This proves (6).

At each of the two radii, j_l, 1/h_l and, at the defined large
indices, 1/y_l belong to A_1. This follows from (8), the lower
bound |y_l|≥|h_l|/2 for large l, and (2l−1)!!≥l!.
The finite initial values can be chosen arbitrarily for these
sequence-class statements.

The exact transfer error is

    ρ_l:=τ_l−ν_l=[j_l(b)−ν_l j_l(a)]/h_l(a), l≥L−2.   (10)

The numerator is real and in A_1, since ν_l is geometrically bounded.
Therefore ρ∈A_2. Taking the real part gives the stronger fact

    Re τ_l−ν_l
       =[j_l(b)−ν_lj_l(a)]j_l(a)/|h_l(a)|² ∈A_4.      (11)

All finite initial definitions are harmless. In particular
δ_l=τ_l−bar(τ_l)∈A_2, and e_j−e_j^0∈A_2.

## 4. Exact triple-factorial remainder in the first-order field

**Theorem 4.1.** With the actual and comparison sequences defined
above,

    S∈A_1, Y∈A_1, Y^0∈A_1,
    S−S^0∈A_3, Y−Y^0∈A_3,
    α_R−α_R^0∈A_3, R=a,b.                            (12)

In particular

    K_R=K_R^0+E_R,
    K_R^0=Σα_R,l^0P_l'',
    |E_R(t)|≤C exp(C'(1+|t|)^(1/3)).                  (13)

**Proof.** Each r_j is in A_1. Division by the geometric lower
bound for e_j in (6) shows q∈A_1. Every one of the three entries
in row j of H−I is a polynomial factor times δ_j/e_j or
δ_(j−2)/e_j, hence belongs to A_2 as a sequence in j.

The already proved boundedness of S first gives
S−q=−(H−I)S∈A_2, since each row has only three entries.
It follows that S∈A_1. Apply the same row identity a second time:
each coefficient is in A_2 and the corresponding shifted S
sequence is in A_1. Coefficientwise multiplication now gives

    S−q∈A_3.                                        (14)

This is a bootstrap on the exact infinite equation, not an
estimate on a truncation.

For j≥L, r_j−r_j^0=−(−i)^j bar(ρ_j)j_j(a)/2∈A_3.
Also

    1/e_j−1/e_j^0=(e_j^0−e_j)/(e_j e_j^0)∈A_2,

using the two geometric lower bounds. In the difference between
q_j and S_j^0, the difference of the r numerators divided by
e_j is in A_3; the original real-comparison numerator is in
A_1 and multiplies the above A_2 reciprocal difference.
Thus q−S^0∈A_3. Combine with (14), then take the fixed shift
difference to obtain Y−Y^0∈A_3 and Y^0∈A_1.
Finally

    α_b−α_b^0=τ(Y−Y^0)+ρY^0∈A_3,

while the inner assertion is immediate. The finite initial
indices affect none of these memberships. Formula (5) proves
(13). QED.

Every Y_l^0 is (−i)^l times a real number. This is immediate
from (7), including the finite zero convention. The real ν_l
preserve that property. Hence, for F#(t)=bar(F(bar(t))),

    (K_R^0)#(t)=K_R^0(−t),
    K_R#(t)−K_R(−t)=E_R#(t)−E_R(−t).                  (15)

The last difference has growth at most order 1/3.
Equation (15) does not bound K_R(−iT), and therefore does not
prove slow growth of K_R#(iT).

## 5. Linear radial transforms have the same controlled remainder

For l≥L−2 set μ_R,l=y_l'(R)/y_l(R); for lower indices
choose μ_R,l=C_R,l. These are real. Define

    g_R,l^0=−(2l+1)i^l/[R² y_l(R)], l≥L−2,
    g_R,l^0=0 for lower indices,
    G_R^0=Σg_R,l^0P_l,
    L_R^0=Σμ_R,l α_R,l^0P_l'',
    P_R^0=Σμ_R,l(B bar(α_R^0))_lP_l+G_R^0.           (16)

The derivative recurrence shows μ_R,l and λ_R,l are bounded
by a constant times l+1. The exact Wronskian yields

    λ_R,l−μ_R,l=−1/[R²y_l(R)h_l(R)] ∈A_2,
    J_R,l=1/[R²|h_l(R)|²] ∈A_2.                      (17)

The difference between g_R,l and g_R,l^0 is

    (2l+1)i^l j_l(R)/[R²y_l(R)h_l(R)] ∈A_3.         (18)

Closure of B and Theorem 4.1 now show that the coefficients of

    K_R−K_R^0,  L_R−L_R^0,
    P_R−P_R^0,  G_R−G_R^0                            (19)

in their displayed respective bases all belong to A_3.
Indeed every new term is either a polynomially bounded
multiplier times an A_3 difference, or an A_2 multiplier
times an A_1 standing coefficient.

In addition, J_R^(2)K_R and J_R^(0)((1−t²)K_R#)
have A_3 coefficients. This proves order-1/3 growth for the
individual J-smoothed factors. It does not prove order-1/3
growth for their products with K_R.

For reference, (17) can be sharpened in its real part:
C_R,l−μ_R,l=−j_l(R)/[R²y_l(R)|h_l(R)|²]∈A_4.
This sharper fact is not needed for (19).

## 6. An explicit nonpolynomial small radiation component

The linear transfer of an entire K-basis series is denoted

    V_2(Σu_lP_l'')=Σν_lu_lP_l''.

Define the actual pair remainder

    R_rad(t)=K_b(t)−V_2 K_a(t)
            =Σ_(l≥2)ρ_lY_lP_l''(t).                  (20)

Then R_rad has A_3 coefficients by (10),(12). It also equals
E_b−V_2E_a exactly, because α_b^0=ν α_a^0.

This entire function is nonpolynomial, and its precise positive-ray
logarithmic growth is

    lim_(T→∞) T^(−1/3) log|R_rad(iT)|
                    =3b/4^(1/3)>0.                  (21)

Thus the sublinear-order radiation component is demonstrably
nontrivial. It is not an assumed reflected polynomial remainder.

**Proof.** The elementary Bessel asymptotic
j_l(R)=R^l/(2l+1)!![1+O(1/l)] follows directly from its convergent
power series, since the ratio after the leading term is O(1/l).
Equations (9),(10) imply

    ρ_l=i a(ab)^l/[(2l−1)!!(2l+1)!!][1+O(1/l)].

The correction ν_lj_l(a)/j_l(b) is O(ξ^(2l+1)).
Multiplying by (1) gives the actual nonzero coefficient asymptotic

    ρ_lY_l=i a C(−i)^l b^(3l)/
       [(2l−3)!!(2l−1)!!(2l+1)!!] [1+O(1/l)].       (22)

In particular infinitely many of these coefficients are nonzero.
If R_rad were a polynomial, multiplication by
(1−t²)e^(2iφ) would have only finitely many spherical-harmonic
degrees. Orthogonality would force its higher coefficients in
(20) to vanish. This proves nonpolynomiality.

To prove (21), at iT the polynomial P_l'' has the exact form

    P_l''(iT)=i^(l−2)l(l−1)c_lT^(l−2)E_l(T),
    c_l=(2l)!/[2^l(l!)²],
    1≤E_l(T)≤exp(l/(2T²)), T≥1.                      (23)

These are the all-index positive coefficient bounds proved in
UNIFORM_SUMMATION_SUPPLEMENT.md; they also follow immediately
from the finite Legendre coefficient formula.
The leading phases in (22),(23) are all −i.

Let x=b³T/4. The positive sum with E_l=1 has terms
whose logarithms, apart from the common T^−2 and constants, are

    l log x−3 log(l!)+O(log(l+1)).

This follows from c_l/(2l−1)!!=1/l! and
(2l−1)!!=2^l l! exp(O(log(l+1))).
Equivalently each coefficient differs from
4^−l/(l!)³ only by positive factors bounded above and
below by fixed powers of l+1.

A single term l=floor(x^(1/3)) and
log(l!)=l log l−l+O(log(l+1)) give a lower bound
exp(3x^(1/3)−O(log(x+1))), up to the common polynomial factor.
For an upper bound, any fixed polynomial factor in l is
bounded by C_epsilon exp(epsilon l). Therefore

    Σ_(l≥2)(l+1)^M x^l/(l!)³
       ≤C_epsilon exp(3(exp(epsilon)x)^(1/3)).

Let epsilon decrease to zero. The E_l bound in (23) replaces
x by x exp(1/(2T²)), which does not alter the normalized
logarithmic limit. Finally the O(1/l) complex error in (22)
cannot cancel this positive sum: discard finitely many initial
terms, bound the remaining relative error by any prescribed
small constant, and observe that the initial polynomial terms
are negligible compared with the lower exponential bound.
This proves (21). QED.

No nonvanishing theorem for the second-order defect N follows
from the nonvanishing of R_rad.

## 7. The actual quadratic remainder is retained, not discarded

For entire F set F#(t)=bar(F(bar(t))) and write s²=1−t².
Define the quadratic expression

    Q(K,L,P)=−[KP+s²K#L−K#P#−s²KL#]/(2iκ_R).

The actual central forcing is q_R=Q(K_R,L_R,P_R);
the standing comparison is q_R^0=Q(K_R^0,L_R^0,P_R^0).
Put E=K−K^0, F=L−L^0, H=P−P^0 at the same R.
Then exactly

    q_R−q_R^0=−1/(2iκ_R) {
       E P^0+K^0 H+E H
       +s²[E# L^0+(K^0)# F+E# F]
       −E#(P^0)#−(K^0)#H#−E#H#
       −s²[E(L^0)#+K^0F#+E F#] }.                   (24)

Each E,F,H has the A_3 field bound. Terms such as E P^0,
K^0 H and s²E#L^0 are still products with exponential-type
standing functions. They are not asserted to have order 1/3
or order 1/2. In particular (24) cannot be omitted in an
endpoint argument.

Because the standing coefficients have the indicated phase
parities and μ_R,l are real,

    (K_R^0)#(t)=K_R^0(−t),
    (L_R^0)#(t)=L_R^0(−t),
    (P_R^0)#(t)=P_R^0(−t).

Thus q_R^0(−t)=−q_R^0(t). This parity says nothing about
the size of the exact correction (24).

## 8. The output transfer has a smaller exact replacement error

Write q_R(t)=Σ_(l≥1)q_R,lP_l'(t), and define

    N(t)=Σ_(l≥2)[Re τ_l q_a,l−q_b,l]P_l'(t),
    N_ν(t)=Σ_(l≥2)[ν_l q_a,l−q_b,l]P_l'(t).           (25)

Every actual q_R is entire of exponential type: the linear
factors in (3) have A_1 coefficients, and (2) of Section 7
uses only their finite sums and products. More explicitly,
use the formula defining Q in Section 7. Section 2 therefore
gives q_R,l∈A_1.
Together with (11) this proves

    (Re τ_l−ν_l)q_a,l∈A_5,
    |N(t)−N_ν(t)|≤C exp(C'(1+|t|)^(1/5)).             (26)

Consequently the independent necessary outgoing condition
|N(t)|≤C exp(C' sqrt(1+|t|)) holds for N if and only if it
holds for N_ν, with possibly different constants. The transfer
in N_ν still acts on the completed product's output coefficients;
it is not split between the two input factors.

By (24) the remaining exact decomposition is

    N_ν=V_1 q_a^0−q_b^0
                 +V_1(q_a−q_a^0)−(q_b−q_b^0),          (27)

up to the removed degree-one polynomial, where
V_1(Σu_lP_l')=Σν_lu_lP_l'.
The correction in (27) retains all cross terms (24).
The standing part is odd in t. The actual even part can be
produced by the radiation corrections in (24), and is not
proved small by this parity decomposition.

## 9. Exact Borel representation of the small field remainder

This provides a precise endpoint interpretation of (13), without
assuming an endpoint description for K_R^0.
If E=Σu_lP_l'' with u∈A_3, its ordinary Taylor coefficients e_n
also satisfy |e_n|≤C A^n/(n!)³: bound the absolute coefficients
of P_l'' by l²3^l and sum the tail l≥n.
Hence its ordinary Borel transform

    B_E(ζ)=Σ_(n≥0) n! e_n ζ^(−n−1)                   (28)

converges locally uniformly for every ζ≠0, and is bounded
near zero by C|ζ|^−1 exp(C'/sqrt(|ζ|)).
For every r>0 one has the exact identity

    E(t)=(1/(2πi))∮_(|ζ|=r) exp(ζt)B_E(ζ)dζ.          (29)

The proof is uniform absolute convergence on the circle followed
by coefficient extraction. Thus the only possible finite Borel
singularity of this remainder is at zero. For R_rad in Section 6
that singularity is essential: a pole would make its Taylor
series a polynomial, contrary to (22).

Equations (28),(29) locate the Borel remainder exactly. They do
not give a Borel representation with a proved isolated endpoint
for the explicit standing sequence (7), nor do they eliminate
the endpoint contributions of the cross terms (24).

## 10. Exact conclusion and unresolved endpoint

The actual first-order field admits the explicit comparison (7)
with rigorously triple-factorial linear remainders. A nonzero
pair radiation component has exact order 1/3 growth (21).
The genuine output transfer may be replaced by the real ν
transfer modulo an order-1/5 function. These conclusions use
the exact full infinite solution; no finite coefficient test
or unreliable reflected-ray probe is used.

The actual second-order noncancellation remains unproved.
The precise remaining object is (27), with all cross terms
(24), and the output ν multiplier left in its correct place.
Its inner forward exponent compresses to the same b as the
outer one. Determining the relevant Borel endpoint germ of
the standing term and its radiation cross terms, or proving
a lower bound for this completed combination, is not supplied
by (12), (21) or (26).

In particular an exponential carrier times an order-1/3
remainder can still have positive exponential type, and can
also participate in cancellation with another such product.
Neither a formal inverse-power tail expansion nor the proven
nonzero radiation remainder settles the endpoint germ of N.
This is an explicit unresolved step of this bounded route,
not a declaration that the original Goal is blocked.


# Complete accompanying file: proof.md

```text
# Second-order compatibility and outgoing range at the complex dipole base

Independent bounded mathematical audit, 2026-09-09. Author: finite_span_attack.
No native verifier was called for this report. All claims below are scoped
to the auxiliary two-sphere continuation problem. The original inverse
obstacle problem with coefficient-one plane incidence remains unresolved.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE`: Sections 1–6, 9 and 10.
- `CONDITIONAL_ON_EXPLICIT_FIRST_ORDER_FIELD`: Sections 7–8 and the
  application of Section 6 to that field. The field is specified below;
  no earlier native verdict is used as a mathematical premise.
- `UNRESOLVED_ACTUAL_FORCING_NONCANCELLATION`: Section 11.

The conclusions are: the Taylor and angular identities are correct; for
the first two positive j_1 roots there are no other shell resonances;
the single remaining real Green compatibility is automatic. Nevertheless,
the m=1 outgoing phase problem has a separate, exact infinite range
condition. A real-analytic forcing can satisfy every shell compatibility
and fail that condition. For the actual plane-generated forcing, the
precise range defect and a useful entire-function growth test are derived,
but failure of its range condition is not proved here.

## 1. Base, conventions and second-order Taylor equation

Set k=1, d=e_z, r=|x|, t=theta_z, and

    s=sqrt(1-t^2),  Psi=theta_x+i theta_y=s exp(i phi),
    U_0(x)=j_1(r) Psi(theta).

Let a<b be the first two positive zeros of j_1; equivalently they are the
zeros of sin r-r cos r in (pi,3pi/2) and (2pi,5pi/2). They are simple.
Write kappa_R=j_1'(R), R=a,b. All spherical area integrals below use
dOmega, rather than the area measure R^2 dOmega on the physical sphere.
The outgoing spherical Hankel convention is h_l=j_l+i y_l.

Assume a twice differentiable candidate expansion, in a topology strong
enough to differentiate the boundary equation twice,

    U_epsilon=U_0+epsilon W+epsilon^2 Z+o(epsilon^2),
    r_R(epsilon,theta)=R+epsilon f_R(theta)+epsilon^2 g_R(theta)
                        +o(epsilon^2),

where f_R,g_R are real smooth. For a linear incident path, Z is purely
outgoing. Since j_1''(R)=-2 kappa_R/R, Taylor expansion at fixed theta gives

    W_R+kappa_R Psi f_R=0,                                  (1.1)
    Z_R+f_R partial_r W_R+kappa_R Psi(g_R-f_R^2/R)=0.          (1.2)

Define

    Q_R=f_R partial_r W_R,  h_R=g_R-f_R^2/R.

Thus the second-order problem is

    Z_R+Q_R+kappa_R Psi h_R=0,  h_R real.                    (1.3)

There is no angular Taylor derivative for a fixed-angle radial graph.
The factor 1/2 in the second radial Taylor term is precisely what gives
-kappa_R Psi f_R^2/R. This term belongs in the reconstructed g_R even
though it is absorbed into h_R when solving the phase equation.

For the additive incident path U_0+epsilon exp(iz), W=W_p=exp(iz)+V.
For the interpolating path (1-epsilon)U_0+epsilon exp(iz), W=W_p-U_0.
They have the same traces (1.1), and their Q_R differ by
-kappa_R Psi f_R. This difference is a real multiple of Psi. Consequently
it changes the real second displacement but none of the phase or
imaginary-projection conditions used below.

If W_p has azimuthal sectors 0,2 and f_R has sectors -1,1, Q_R has sectors
-1,1,3. Reality of (Z_R+Q_R)/Psi requires the m=3 amplitude to be the
conjugate of the m=-1 amplitude, and the m=1 amplitude to be real.
Smooth extension of this quotient at the poles remains a separate
condition; all sufficiency statements below check it in the m=1 block.

## 2. The associated-Legendre identity holds at every degree

Use the Condon–Shortley convention

    P_n^1=-s P_n',  P_n^3=-s^3 P_n'''.

Then, for every n>=3,

    P_n^3=-(n-1)(n-2)P_n^1
           +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1.       (2.1)

Here is an all-degree proof. Differentiating the Legendre differential
equation gives

    (1-t^2)P_n'''=4tP_n''-(n-1)(n+2)P_n'.

The usual polynomial derivative recurrence yields

    tP_n'=nP_n+P_{n-1}',
    tP_n''=(n-1)P_n'+P_{n-1}'',
    P_{n-1}'=sum_{0<=j<=n-2, j=n mod 2}(2j+1)P_j.

Substitution gives

    (1-t^2)P_n'''=-(n-1)(n-2)P_n'
                     +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j'.

Multiplying by -s proves (2.1). The j=0 derivative vanishes. Thus (2.1)
is not inferred from any finite matrix experiment. The accompanying
exact rational polynomial check is only a transcription check.

This triangular identity alone proves neither invertibility nor range
surjectivity for the resulting m=-1/3 radial commutator.

## 3. Complete shell resonance classification for these two radii

**Proposition 3.1.** On the annulus A={a<r<b}, the complex Dirichlet
kernel of Delta+1 is exactly

    span_C { j_1(r) theta_x, j_1(r) theta_y,
             j_1(r) theta_z }.                              (3.1)

In particular it has complex dimension three. No angular degree other
than l=1 resonates between these two spheres.

**Proof.** Separating spherical harmonics and writing psi(r)=r u_l(r),
the radial equation is

    -psi''+l(l+1)r^(-2) psi=psi,  psi(a)=psi(b)=0.            (3.2)

Since a,b are consecutive simple zeros, phi(r)=-rj_1(r)>0 on (a,b).
It solves (3.2) for l=1. For compactly supported smooth psi,
integration by parts gives the ground-state identity

    integral_a^b (|psi'|^2+(2/r^2-1)|psi|^2) dr
        = integral_a^b phi^2 |(psi/phi)'|^2 dr >=0.          (3.3)

By density the nonnegative left-hand side extends to every H_0^1
function. For l>=2, adding the strictly positive term
[l(l+1)-2] integral |psi|^2/r^2 rules out a nonzero solution of (3.2).
For l=1, a second-order ODE with the left endpoint value zero has a
one-dimensional solution space once its derivative is chosen; hence
its radial kernel is exactly the span of rj_1.

For l=0, a nonzero solution would require b-a to be an integer multiple
of pi. The root intervals give pi/2<b-a<3pi/2, so that multiple could
only be pi. But b=a+pi would imply tan b=tan a=a, whereas tan b=b.
This is impossible. Separation of variables proves (3.1). The positive
roots used here are indeed the first two: sin r-r cos r is positive
before its first crossing in (pi,3pi/2), and tan r-r is strictly
increasing between its poles with exactly one positive zero in each
of the displayed intervals. Simplicity follows either from its
derivative r sin r or from uniqueness for the radial ODE. QED.

This proof uses consecutiveness. It does not assert the same resonance
classification for an arbitrary pair of positive j_1 roots.

## 4. All shell Green conditions reduce to one real scalar

For smooth complex boundary values s_a,s_b, the Dirichlet problem

    (Delta+1)Z=0 on A,  Z|r=a=s_a,  Z|r=b=s_b

is solvable if and only if

    b^2 kappa_b integral theta s_b dOmega
       -a^2 kappa_a integral theta s_a dOmega=0 in C^3.      (4.1)

Necessity is Green's identity against (3.1), with the inner normal
equal to -partial_r. For sufficiency, extend the boundary data smoothly
into the annulus and solve the resulting zero-Dirichlet inhomogeneous
equation. The self-adjoint Dirichlet Laplacian has compact resolvent;
its eigenfunction expansion solves on the orthogonal complement of
the kernel, and orthogonality is exactly (4.1). Elliptic regularity
then supplies a smooth solution. This is ordinary bounded-annulus
solvability; no outgoing extension is asserted in this paragraph.

Apply (4.1) to s_R=-Q_R-kappa_R Psi h_R. If Q_R has sectors -1,1,3,
the theta_z equation is zero. We may restrict real h_R to sectors
0,2,-2, which also contribute zero to the theta_z equation. Put

    C=b^2 kappa_b integral (theta_x,theta_y)Q_b dOmega
       -a^2 kappa_a integral (theta_x,theta_y)Q_a dOmega.

For an arbitrary real h,

    integral (theta_x,theta_y) Psi h dOmega
       =(A_xx+iA_xy, A_xy+iA_yy),
    A_uv=integral theta_u theta_v h dOmega in R.             (4.2)

The image of (4.2) is exactly the three-dimensional real subspace

    {(v_x,v_y) in C^2 : Im v_x-Re v_y=0}.                   (4.3)

To see surjectivity, let h range over the real span of theta_x^2,
theta_x theta_y, theta_y^2. Its moment map is the Gram matrix of
these three independent functions. That matrix is positive definite,
because a nonzero quadratic of this form cannot vanish identically
on the sphere. These functions have only sectors 0,2,-2. Since the
nonzero weights b^2 kappa_b^2 and a^2 kappa_a^2 do not change the
image, h at just one boundary can remove every component of C in
(4.3). The sole remaining real compatibility is therefore

    Im integral bar(Psi)
       [b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega=0.           (4.4)

Thus (4.4), not six independent real obstructions, is the complete
shell Fredholm obstruction after allowing the unknown real second
displacements in the prescribed sectors.

For Q_R=f_R partial_r W_R and (1.1), (4.4) is automatic. Indeed
J=Im(bar(W) grad W) has div J=0 because W solves a real-coefficient
Helmholtz equation throughout A. Its integrated radial flux gives

    b^2 Im integral bar(W_b) partial_r W_b dOmega
       =a^2 Im integral bar(W_a) partial_r W_a dOmega.

Substitute W_R=-kappa_R Psi f_R with f_R real. The result is precisely
(4.4). This proves that there is no further *shell resonance*
obstruction in this setting. It does not prove the outgoing phase
problem solvable.

## 5. The exact m=1 outgoing phase equations

Use the positive convention

    T_l(t)=s P_l'(t)=-P_l^1(t),
    N_l=integral |exp(i phi)T_l|^2 dOmega
       =4pi l(l+1)/(2l+1),  l>=1.                          (5.1)

In particular exp(i phi)T_1=Psi. Write the m=1 part of Q_R as

    Q_R^(1)=exp(i phi) sum_{l>=1} qtilde_R,l T_l(t),
    q_R,l=Im qtilde_R,l in R.

A smooth outgoing m=1 field exterior to the inner sphere has the form

    Z^(1)=exp(i phi) sum_{l>=1} c_l [h_l(r)/h_l(a)]T_l(t).

Set tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l. The two phase equations in
this sector are

    Im c_l=-q_a,l,
    Im(tau_l c_l)=-q_b,l.                                  (5.2)

There are no zero denominators sigma_l for l>=2. In fact sigma_l=0
is equivalent to the real two-by-two determinant of j_l,y_l at a,b
being zero, hence to a nonzero real radial solution vanishing at both
endpoints. Proposition 3.1 excludes it. At l=1, tau_1 is real, and

    q_b,1=tau_1 q_a,1                                     (5.3)

is required; Re c_1 is free. The Wronskian j_1 y_1'-j_1' y_1=r^(-2)
at a root yields

    1/y_1(R)=-R^2 kappa_R,
    tau_1=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b).

Consequently (5.3) equals (4.4), with the common normalization N_1.
For l>=2, (5.2) determines exactly

    c_l=C_l-i q_a,l,
    C_l=[Re(tau_l) q_a,l-q_b,l]/sigma_l.                    (5.4)

No conjugate of an outgoing solution is being treated as outgoing.
Only the real and imaginary parts of its numerical boundary
coefficients have been separated.

## 6. A necessary and sufficient smooth range criterion for this block

Call a sequence rapidly decreasing if sup_l (1+l)^m|c_l|<infinity for
every integer m>=0. Suppose the m=1 data have the smooth divisibility

    Q_R^(1)=Psi F_R(t),  F_R in C^infinity([-1,1]).

Then the isolated m=1 part of (1.3) admits a smooth outgoing Z^(1)
on r>=a and real smooth axisymmetric h_a,h_b if and only if (5.3)
holds and the sequence C_l in (5.4), l>=2, is rapidly decreasing.

**Proof.** Smooth spherical harmonic coefficients are rapidly
decreasing. In this unnormalized convention the squared norm (5.1)
is only polynomial in l, so the same characterization applies.
Thus necessity follows from (5.4).

Conversely, q_a,l are rapidly decreasing by smoothness. Choose any
Re c_1 and the coefficients (5.4). The resulting inner sphere data
are smooth. Their unique outgoing spherical Poisson solution has the
displayed radial coefficients. The series and every spatial derivative
converge on r>=a locally: the ratios h_l(r)/h_l(a) and fixed radial
derivatives are bounded by a fixed polynomial in l uniformly on each
compact radial interval [a,L], as follows from the Hankel estimates
in Section 9 and h_l'=h_{l-1}-(l+1)h_l/r. Thus the solution is smooth
up to the inner sphere; alternatively this is the smooth exterior
Dirichlet solution for those data.

The phase equations make (Z_R^(1)+Q_R^(1))/Psi real away from the
poles. It extends smoothly across them: its Z contribution is
sum c_l [h_l(R)/h_l(a)]P_l'(t), which converges with every derivative
on [-1,1], since fixed derivatives of P_l grow only polynomially in
l there. Dividing by kappa_R gives the required real h_R. QED.

Therefore failure of this criterion excludes any full second-order
solution, even if additional azimuthal sectors are allowed: the m=1
projection of the real h term is controlled only by the real m=0
component of h. Passing finite truncations is insufficient.

## 7. Exact actual forcing and its weighted-current identity

Here we apply the preceding formulas to the explicitly constructed
plane direction, conditional on the stated smooth first-order field.
The author source uses

    V=sum_{l>=0} X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi) sum_{l>=2} Y_l h_l(r)/h_l(a)
                                   (1-t^2)P_l''(t),
    W_p=exp(irt)+V,
    K_R(t)=sum_{l>=2} Y_l h_l(R)/h_l(a) P_l''(t),
    W_p(R)=(1-t^2)bar(K_R)+Psi^2 K_R,
    f_R=-(Psi K_R+bar(Psi)bar(K_R))/kappa_R.                 (7.1)

The coefficients X_l,Y_l decrease faster than every geometric
sequence in the source's construction. In particular K_R is entire
in t. A bar on these functions in formulas restricted to real t means
ordinary complex conjugation; its entire extension is K_R^#(t)
=overline(K_R(overline(t))).

Define the complete radial derivatives

    A_R(t)=partial_r[exp(irt)+sum X_l h_l(r)/h_l(a)P_l(t)]|R,
    L_R(t)=sum Y_l h_l'(R)/h_l(a)P_l''(t).

Then partial_r W_p=A_R+Psi^2 L_R. Multiplication in (7.1) gives the
actual three quadratic amplitudes, including their signs:

    Q_R^(-1)=-exp(-i phi) s bar(K_R) A_R/kappa_R,
    Q_R^(1) =-exp( i phi) s [K_R A_R
                              +(1-t^2)bar(K_R)L_R]/kappa_R,
    Q_R^(3) =-exp(3i phi) s^3 K_R L_R/kappa_R.              (7.2)

Thus the m=1 forcing is smoothly divisible by Psi, and its quotient
extends to an entire function of t. This is the actual expression
whose projection enters (5.4); a different analytic forcing is not
a substitute for its analysis.

There is a useful coordinate-free expression for those coefficients.
Define

    F_l(R)=Im integral P_l'(t) bar(W_p(R)) partial_r W_p(R)
                   dOmega.

Then exactly

    q_R,l=-F_l(R)/(kappa_R N_l).                            (7.3)

Indeed the projection test function is Psi P_l', and from (1.1)
the imaginary part of bar(Psi) f_R partial_r W_p equals
-Im(bar(W_p)partial_r W_p)/kappa_R. Other azimuthal sectors integrate
to zero. Formula (7.3) follows.

Set J=Im(bar(W_p)grad W_p). Weighted integration of div J=0 gives

    b^2 F_l(b)-a^2 F_l(a)
       =integral_A grad(P_l'(t)) dot J dx
       =integral_A [P_l''(t)/r](d-t e_r) dot J dx.           (7.4)

For l=1 the right side vanishes because P_1'=1, recovering the
automatic compatibility. For l>=2 it is a genuine bulk term.
Ordinary current conservation therefore supplies no automatic
vanishing identity for every higher weighted moment. Formula (7.4)
does not assert that the actual bulk term, or the different transfer
defect in (5.4), is necessarily nonzero.

Replacing W_p by W_p-U_0 changes Q_R by -kappa_R Psi f_R. Its m=1
projection has real coefficients (the m=0 part of real f_R is real),
so every q_R,l and all range conclusions are unchanged.

## 8. Entire growth is a necessary test for the actual defect

The following converts the small denominator issue into a precise
analytic target. Define the exact transfer defect function

    N(t)=sum_{l>=2} n_l P_l'(t),
    n_l=Re(tau_l) q_a,l-q_b,l.                              (8.1)

For the actual forcing (7.2), this is an entire function. To justify
the coefficient assertion directly, if F is entire then its Taylor
polynomials approximate it uniformly on [-1,1] faster than every
geometric rate. Weighted orthogonality of P_l' against lower-degree
polynomials with weight 1-t^2 bounds its derivative-Legendre
coefficient by that approximation error times a polynomial in l.
Thus q_R,l are supergeometrically decreasing. Multiplication by
Re tau_l preserves that property, since tau_l is geometrically
bounded. This proves local uniform convergence of (8.1).

**Necessary growth condition.** If the actual m=1 second-order problem
has a smooth outgoing solution, there are finite constants C_0,C_1
such that, for every complex t,

    |N(t)| <= C_0 exp(C_1 sqrt(1+|t|)).                     (8.2)

**Proof.** By Section 6, n_l=sigma_l C_l with C_l rapidly decreasing.
Section 9 gives |sigma_l|<=C (ab)^l/(D_l E_l), where
D_l=(2l-1)!! and E_l=(2l+1)!!. Since D_l>=l! and E_l>=(l+1)!,
we may use the weaker denominator (l!)^2. The elementary Legendre
recurrence bounds the sum of absolute polynomial coefficients of
P_l by 3^l. Hence, with M=1+|t|,

    |P_l'(t)|<=l 3^l M^l.

Rapid decrease makes l|C_l| uniformly bounded. The absolute sum in
(8.1) is consequently bounded by a constant times

    sum_{l>=0} (3ab M)^l/(l!)^2 <= exp(2 sqrt(3ab M)).

The last inequality follows, for x>=0, by bounding the even terms of
exp(2 sqrt x): 4^l/(2l)! >=1/(l!)^2. This proves (8.2). QED.

In particular, strictly positive exponential growth along any complex
ray for the exact N would rule out a smooth second derivative. More
generally, any established growth exceeding order 1/2 suffices.
No such lower bound for the actual N is proved in this report.

## 9. Rigorous small denominators and an exact hostile forcing

For real R>0 the elementary spherical identities imply

    |j_l(R)|<=R^l/E_l,
    D_l R^(-l-1)<=|h_l(R)|
          <=D_l R^(-l-1)exp(R^2/(l+1)).                     (9.1)

For clarity these are all-order bounds. The first follows from

    j_l(R)=R^l/[2^(l+1)l!] integral_{-1}^1
                    exp(iRs)(1-s^2)^l ds

and the beta integral. For the second use the finite positive identity

    |h_l(R)|^2=sum_{m=0}^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] R^(-2m-2).

The m=l term is D_l^2 R^(-2l-2). Relative to it, the ratio between
successive terms p-1 and p, p=l-m, is

    2(l-p+1)R^2/[p(2l-2p+1)(2l-p+1)]
       <=2R^2/[p(l+1)].

The exponential series bounds the sum by exp(2R^2/(l+1)); take square
roots. The finite identity can also be proved by the initial values
and the spherical recurrence; it is recorded in DLMF 10.49.17–18.

As j_l,y_l are real on the positive axis,

    |sigma_l|
      <=|j_l(b)|/|h_l(a)|
          +|j_l(a)||h_l(b)|/|h_l(a)|^2
      <= a(ab)^l/(D_l E_l)
          [1+(a/b)^(2l+1)exp(b^2/(l+1))]
      <= C(a,b)(ab)^l/(D_l E_l).                           (9.2)

Thus the denominators in (5.4) are superfactorially small even though
they are all nonzero for l>=2.

Consider now the explicit analytic forcing, distinct from (7.2),

    Q_a=0,
    Q_b=i exp(i phi) sum_{l>=2} T_l(t)/l!
       =i Psi sum_{l>=2} P_l'(t)/l!.                       (9.3)

Its quotient by Psi is entire, so it is globally real analytic on
the sphere and smoothly divisible at both poles. It has no l=1
coefficient. All shell Green conditions are therefore satisfiable
by the real second displacements, by Section 4. Every finite m=1
system is also solvable. But (5.4) forces

    |C_l|=1/[l! |sigma_l|]
       >=D_l E_l/[C(a,b) l! (ab)^l]
       >=(l+1)!/[C(a,b)(ab)^l] -> infinity.                (9.4)

It cannot be the boundary sequence of a smooth outgoing field.
This gives an exact counterexample to the implication
“analytic forcing plus all shell Green compatibilities implies
outgoing phase solvability.” It is not a counterexample to second
order solvability for the specific plane-generated forcing.

## 10. The remaining l=1 freedom has a genuine auxiliary realization

The free real coefficient in the normalized l=1 channel is not an
extra scalar obstruction. There is an exact auxiliary family with
the original Herglotz incident field U_0 fixed. For small real delta set

    C(delta)=(exp(2i delta)-1)/2,
    U_delta=[j_1(r)+C(delta)h_1(r)]Psi
           =exp(i delta)[cos(delta)j_1(r)-sin(delta)y_1(r)]Psi.

The implicit function theorem gives real simple roots a(delta),b(delta)
near a,b of cos(delta)j_1-sin(delta)y_1. Both complete spherical
boundaries are zero boundaries of the same total field, and its
scattered part C(delta)h_1 Psi is outgoing with its source at the
origin, hidden in both balls. Their individual exteriors are connected.

At delta=0, C'(0)=i and

    R'(0)=y_1(R)/kappa_R,
    partial_delta U_delta|0=i h_1(r)Psi.

At r=a the normalized boundary coefficient i h_1(a)=-y_1(a) is real,
exactly the free direction in (5.4). Taking delta of order epsilon^2
illustrates the second-order homogeneous freedom. This family uses
the complex Herglotz incident field j_1 Psi, not coefficient-one
plane incidence. It provides no original-goal counterexample.

## 11. What remains open for the actual plane direction

The source's exact first-order tail equation HS=q implies, for large j,

    |S_j-q_j|<=30j H^*_(j-2) ||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Thus its leading tail is indeed controlled by the explicit forcing q,
with a superfactorial correction. This statement alone does not
establish the asymptotics of (8.1): (7.2) contains products of K with
its conjugate and with complete incident and outgoing radial
derivatives, followed by a transfer difference between two radii.
Possible cancellation must be treated at that combined level.

The root's 768-bit finite-matrix probe shows very large forced
coefficients stable across cutoffs 48,64,80. It explicitly does not
enclose the infinite first-order tail. Its output is therefore useful
diagnostic evidence, not a proof that C_l fails rapid decrease.

An independently checked basis conversion: in the recorded probe,

    T=+(K D0+bar(K)D2)/kappa_R

is used before imaginary projection. The controller confirms that
the probe uses the negative Condon–Shortley basis P_l^1=-sP_l',
whereas this report uses T_l=+sP_l'. In (7.2), Q_R^(1)=-exp(i phi)s T;
its projection against P_l^1 therefore has the positive integrand
implemented in that program. Consequently its stored q_a,q_b and
`forced_inner_coefficient_real` are the negatives of the q and C
defined in (5.4). Their magnitudes and the growth diagnostic are
unchanged. This is a basis conversion, not a mathematical sign error.
This audit preserves the source bytes and records that conversion.

The first exact unclosed condition is now explicit: prove that the
actual sequence

    [Re(tau_l)q_a,l-q_b,l]/Im(tau_l)

is not rapidly decreasing, or prove a lower growth bound contradicting
(8.2) for the entire function (8.1). Neither shell compatibility nor
a finite sequence of large coefficients settles this. The coupled
m=-1/3 outgoing range also remains independent; this report does not
certify its infinite inverse. No claim of a nonlinear continuation,
or of its impossibility, is made.

## 12. Inputs, sources and reproducibility boundary

Full author files read for this audit (relative to continuation_006):

- `root_second_order/SECOND_ORDER_RESEARCH.md`, SHA-256
  `4c304b14ccce0aa16d7e3e1f5e79dd22b3c4265cd219802309e438e221f8f6ec`.
- `shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`,
  SHA-256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
- `root_second_order/actual_forcing_arb_probe.py`, SHA-256
  `3ec898b4b8c8766fa24b26131577c1487b73f5e5f5bd81d2cd4a712b28b09c6e`.

The diagnostic JSON header and representative entries were read, not
promoted to an infinite certificate:

- `root_second_order/actual_forcing_arb_probe.json`, SHA-256
  `2073f7a193cbd5283b65f51ce64b790ba39669bc52a0e60fe1986777dd132a43`.

Primary normalization locators are
[DLMF 10.50.1, spherical Wronskian](https://dlmf.nist.gov/10.50.E1),
[DLMF 14.7, associated Legendre polynomials](https://dlmf.nist.gov/14.7),
and [DLMF 10.49.18, finite Hankel-square identity](https://dlmf.nist.gov/10.49.E18). The Taylor,
all-resonance exclusion, moment-map reduction, exact range test,
weighted-current identity and hostile forcing are derived here.

`exact_angular_checks.py` uses only the Python standard library and
exact rational arithmetic. Its finite checks are supporting
transcription tests, while Sections 2–9 contain the all-degree proofs.
No Arb finite block was rerun here. No native verifier, installation,
publication or B work was performed. The report is an author-level
independent mathematical audit awaiting any controller-selected review.


# Complete accompanying file: HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md

```text
# The homogeneous kernel and robustness of the m=1 second-order defect

Independent exact companion, 2026-09-09. No native verifier was called.
This concerns only the auxiliary complex dipole base, not an original
coefficient-one plane counterexample.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE` for the transfer-sign theorem.
- `CONDITIONAL_ON_EXPLICIT_M0_M2_COMMUTATOR_INJECTIVITY` for the complete
  kernel classification and robustness for all first-order solutions.

The stated injectivity premise is exactly the homogeneous infinite
operator treated in Sections 3–7 of the full first-order author proof,
not a conclusion inferred from a finite truncation or an earlier PASS.
The argument below does not reproduce that finite Arb certificate.
It makes the premise precise, derives the full-kernel conclusion from
it, and proves that its only freedom cannot alter the nonresonant
m=1 second-order forcing.

## 1. Exact all-degree signs of the outgoing transfer factors

Let a,b be the first two positive roots of j_1; k=1. Put

    tau_l=h_l(b)/h_l(a),  h_l=j_l+i y_l.

Then

    Im tau_0<0,  Im tau_1=0,  Im tau_l>0 for every l>=2.     (1.1)

**Proof.** Since h_l has no positive real zero, choose a continuous
argument alpha_l(r) on [a,b]. The Wronskian gives

    alpha_l'(r)=Im(h_l'(r)/h_l(r))
               =1/[r^2|h_l(r)|^2]>0.                       (1.2)

Use the exact positive polynomial

    |h_l(r)|^2=sum_{m=0}^l c_lm r^(-2m-2),
    c_lm=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (1.3)

For each fixed m>=1 its coefficient strictly increases with l>=m:

    c_(l+1),m/c_lm=(l+1+m)/(l+1-m)>1.

The m=0 coefficient is one, and the additional coefficients are
positive. In particular |h_l(r)|^2>|h_1(r)|^2 for every l>=2 and r>0.

From h_1(r)=-exp(ir)(1+i/r)/r, a continuous argument is
alpha_1=r+pi+atan(1/r). At a and b, tan R=R and the two roots lie in
successive positive tangent branches, so

    b-a=pi+atan b-atan a,
    alpha_1(b)-alpha_1(a)=pi.                              (1.4)

Equations (1.2)–(1.4) imply

    0<alpha_l(b)-alpha_l(a)<pi,  l>=2.

Thus their sine, and hence Im tau_l, is positive. For l=1 the sine
vanishes. Finally h_0=-i exp(ir)/r, so its argument increment is b-a,
which by (1.4) belongs to (pi,3pi/2). This sine is negative. QED.

The identity (1.3) and its elementary bounds are included in Section 9
of SECOND_ORDER_RANGE_AUDIT.md. This proof establishes the strict
signs for all angular degrees without numerical sampling.

## 2. The precise m=0/2 injectivity premise

Write Psi=theta_x+i theta_y, t=theta_z, and Q_l(t)=(1-t^2)P_l''(t).
Define B on rapidly decreasing coefficient sequences by

    (BY)_j=-j(j-1)Y_j
           +2(2j+1)sum_{l>j, l=j mod 2}Y_l,
    Y_0=Y_1=0.

The premise is:

    [B diag(tau)-diag(bar(tau))B]Y=0
      and Y rapidly decreasing  ==>  Y=0.                 (2.1)

In the first-order proof this follows from bounded invertibility on
ell-infinity of the explicit tridiagonal tail operator. More precisely,
put S_j=sum_{l>=j,l=j mod 2}Y_l, delta_j=tau_j-bar(tau_j),
d_j=j(j-1)/[2(2j+1)] and e_j=tau_j-bar(tau_(j-2)). Subtracting rows
turns (2.1) into HS=0 with

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
      -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
      -[(1+d_j)delta_j/e_j]S_(j+2),  j>=2.                  (2.2)

Missing S_0,S_1 terms have zero coefficients. The full author proof
shows all e_j nonzero and H invertible on ell-infinity by a finite
Arb inverse together with a quantitative infinite-tail estimate.
For the present theorem it is enough to assume precisely (2.1).

## 3. Complete homogeneous kernel under that premise

**Theorem 3.1.** Assume (2.1). Let W be a smooth outgoing Helmholtz
solution on r>=a such that

    W(R theta)=Psi(theta) h_R(theta),  R=a,b,
    h_a,h_b real and smooth on S^2.                        (3.1)

Then

    W(x)=t_0 i h_1(r)Psi(theta) for some real t_0.          (3.2)

In particular the homogeneous first-order kernel is one-dimensional
over R. All boundary and outgoing hypotheses in this statement are
part of the theorem; it does not classify arbitrary shell solutions.

**Proof.** An azimuthal mode m of W corresponds to mode m-1 of h_R.
Because h_R is real, its modes occur in conjugate pairs. Hence the
W phase condition decomposes into independent pairs

    m <--> 2-m,

with the singleton m=1. Smooth azimuthal projections are obtained by
integration of the rotation action and preserve both Helmholtz and
outgoing radiation. Keeping the real h_R modes -1,1 gives the paired
W sectors 0,2 and preserves (3.1), including smooth pole behavior.

Write that pair as

    W_02=sum X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi)sum Y_l h_l(r)/h_l(a) Q_l(t).

Smoothness implies rapid decrease of X,Y; the nonunit harmonic norms
are polynomial in l, which does not change this property. At r=a,
the phase condition says W_0=bar(W_2) as polar amplitudes, giving
X=bar(BY). At r=b it says diag(tau)X=bar(B diag(tau)Y). Taking the
conjugate of the latter and eliminating X gives exactly (2.1).
Therefore Y=0 and X=0.

Subtract this zero pair and call the remaining outgoing field W_*.
It still satisfies (3.1), and has no m=0 or m=2 modes. Pointwise,

    bar(W_*(a,theta)) W_*(b,theta)
        =|Psi(theta)|^2 h_*,a(theta)h_*,b(theta) in R.

Using an orthonormal spherical harmonic basis and writing c_lm for
the inner coefficients, orthogonality gives

    0=Im integral bar(W_*(a))W_*(b) dOmega
      =sum_(l,m) Im(tau_l)|c_lm|^2.                        (3.3)

The sum converges absolutely, since the boundary data are smooth
and tau_l are bounded. There is no l=0 contribution: its only
azimuthal mode would be m=0, already removed. By (1.1), every l>=2
coefficient in (3.3) vanishes. Only l=1 remains.

Of the l=1 possibilities, m=0 is absent. The m=-1 phase partner
would be m=3, which cannot occur at degree one, so (3.1) also forces
m=-1 to vanish. Thus W_*(a)=c Psi with c real, and outgoing separation
gives W=c h_1(r)Psi/h_1(a). Since h_1(a)=i y_1(a) and y_1(a) is
nonzero real, this is exactly (3.2). Conversely i h_1(R)=-y_1(R)
at either root, so every field (3.2) satisfies (3.1). QED.

## 4. The nonresonant m=1 quadratic defect is invariant

Take the additive particular plane direction W_p=exp(iz)+V in
azimuthal sectors 0,2, with real f_p,R in sectors -1,1 and

    W_p(R)=-kappa_R Psi f_p,R.

By Theorem 3.1, every other smooth outgoing correction for the same
incident direction differs by

    W_t=W_p+t i h_1(r)Psi,  t in R.

Its velocity is

    f_t,R=f_p,R+t f_0,R,
    f_0,R=y_1(R)/kappa_R,                                 (4.1)

because i h_1(R)=-y_1(R). For Q_t,R=f_t,R partial_r W_t(R),

    Q_t,R-Q_p,R
      =t[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
         +t^2 f_0,R i h_1'(R)Psi.                         (4.2)

The bracket has only azimuthal sectors 0,2: its first term is a
product of modes -1,1 with mode 1, and its second is a real constant
times the 0,2 derivative. Hence it makes no m=1 contribution. The
last term is a constant multiple of Psi and therefore lies entirely
in (l,m)=(1,1). It follows exactly that

    q_t,R,l=q_p,R,l for every l>=2.                        (4.3)

Here q means the imaginary coefficient in the positive basis
exp(i phi)s P_l', as in the range audit. Consequently the entire
nonresonant transfer defect N(t) of that audit, and the rapid-decay
condition for C_l, are independent of the homogeneous freedom.

For completeness the l=1 imaginary increment is t^2 y_1(R), since
Im(i h_1'(R))=j_1'(R)=kappa_R. It satisfies the resonance relation
automatically because tau_1=y_1(b)/y_1(a).

For the interpolating incidence derivative W_p-U_0, the same claim
holds. Its extra derivative -kappa_R Psi, multiplied by real f,
does not contribute to any imaginary m=1 coefficient of degree
l>=2. No incident-path convention is being silently changed.

Thus any rigorous nonresonant m=1 second-order obstruction for the
explicit particular plane direction would apply to every smooth
first-order solution of that direction, under (2.1). The obstruction
itself is not established by this kernel theorem.

## 5. Proof boundary

This companion uses the complete first-order author statement/proof
as an explicit conditional source for (2.1), at SHA-256
`7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
It does not claim a separate fresh verification of that certificate.
The transfer sign proof and reduction of all other azimuthal sectors
are independent exact calculations.

The auxiliary base is a complex Herglotz field. There is no continuation
to the target coefficient-one plane, no exact original same-data pair,
and no claim that first-order kernel classification is an implicit
function theorem. The actual higher-order noncancellation problem
remains exactly as specified in Section 11 of the range audit.

```


# Complete accompanying file: exact_angular_checks.py

```python
"""Exact rational transcription tests; not substitutes for all-degree proofs.

Standard library only. No floating arithmetic, special-function packages,
native verifier, or first-order finite matrix computation is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for j, c in enumerate(p):
        r[j] += c
    for j, c in enumerate(q):
        r[j] += c
    return trim(r)


def scale(p, c):
    return trim([F(c) * x for x in p])


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for j, c in enumerate(p):
        for k, d in enumerate(q):
            r[j + k] += c * d
    return trim(r)


def der(p):
    return trim([j * p[j] for j in range(1, len(p))] or [F(0)])


def integ(p):
    return sum((2 * p[j] / (j + 1) for j in range(0, len(p), 2)), F(0))


MAX_DEGREE = 64
P = [[F(1)], [F(0), F(1)]]
for l in range(1, MAX_DEGREE):
    P.append(scale(add(scale(mul([0, 1], P[-1]), 2*l+1),
                       scale(P[-2], -l)), F(1, l+1)))

checks_D = []
checks_norm = []
for n in range(1, MAX_DEGREE+1):
    dp = der(P[n])
    norm = integ(mul([1, 0, -1], mul(dp, dp)))
    exact_norm = F(2*n*(n+1), 2*n+1)
    assert norm == exact_norm
    checks_norm.append(n)
    if n >= 3:
        # Divide the Condon–Shortley identity by -sqrt(1-t^2).
        lhs = mul([1, 0, -1], der(der(dp)))
        rhs = scale(dp, -(n-1)*(n-2))
        for j in range(1, n-1):
            if j % 2 == n % 2:
                rhs = add(rhs, scale(der(P[j]), 4*(2*j+1)))
        assert trim(lhs) == trim(rhs)
        checks_D.append(n)

# Moment map in basis (theta_x^2, theta_x theta_y, theta_y^2),
# after dividing its Gram matrix by 4*pi/15.
gram = [[F(3), F(0), F(1)],
        [F(0), F(1), F(0)],
        [F(1), F(0), F(3)]]
principal_minors = [gram[0][0], gram[0][0]*gram[1][1],
                    gram[1][1]*(gram[0][0]*gram[2][2]-gram[0][2]**2)]
assert principal_minors == [F(3), F(3), F(8)]

result = {
    "status": "PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS",
    "arithmetic": "fractions.Fraction; no rounding or truncation error",
    "D_degrees": checks_D,
    "derivative_Legendre_norm_degrees": checks_norm,
    "scaled_Gram_principal_minors": [str(x) for x in principal_minors],
    "scope": "Finite exact angular checks only. All-degree identities, range theorem, "
             "and resonance proof are analytic in the companion report. "
             "No actual quadratic-forcing tail or nonlinear construction is certified."
}
path = Path(__file__).with_name("exact_angular_checks.json")
path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))

```


# Complete accompanying file: exact_angular_checks.json

```text
{
  "status": "PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS",
  "arithmetic": "fractions.Fraction; no rounding or truncation error",
  "D_degrees": [
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63,
    64
  ],
  "derivative_Legendre_norm_degrees": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63,
    64
  ],
  "scaled_Gram_principal_minors": [
    "3",
    "3",
    "8"
  ],
  "scope": "Finite exact angular checks only. All-degree identities, range theorem, and resonance proof are analytic in the companion report. No actual quadratic-forcing tail or nonlinear construction is certified."
}

```


# Complete accompanying file: FULL_FIRST_ORDER_KERNEL.md

```text
# Full first-order freedom at the complex dipole base

Root author candidate, not yet independently or natively verified.
It is a complete linearized kernel statement using the explicitly identified
certified infinite operator in the first-order construction as a dependency.
That full proof and certificate must accompany any fresh submission; a
previous verdict alone is not its mathematical premise.

Fix k=1, a,b the two roots isolated in the first-order construction,
Psi(theta)=theta_x+i theta_y, h_l=j_l+i y_l, and tau_l=h_l(b)/h_l(a).
Write kappa_R=j1'(R), R=a,b. All radial and azimuthal fields below use
the entire spherical geometry, including the poles.

## The claim

Suppose W is an outgoing homogeneous Helmholtz solution for r>a, smooth
up to r=a, and there are real smooth functions rho_a,rho_b on S2 such that

    W(R theta)=Psi(theta)rho_R(theta),  R=a,b.                 (1)

Then for a single real constant c,

    W(r,theta)=c h1(r)/h1(a) Psi(theta),
    rho_a=c,  rho_b=c tau_1.                                 (2)

Conversely every real c gives such a solution. Thus the kernel of the full
real shape/common-outgoing-field linear problem is exactly one dimensional
over the reals. In particular it is not necessary to assume that a possible
competing linearized solution has only the azimuthal modes of the chosen
ansatz. The assertion classifies all smooth outgoing homogeneous additions.

## 1. Signs of the radial transfer coefficients

The root intervals place a in (pi,3*pi/2) and b in (2*pi,5*pi/2).
For g(r)=sin r-r cos r one has g'=r sin r. Thus g is strictly decreasing
from a to 2*pi and strictly increasing from 2*pi to b, with g<0 throughout
(a,b). Therefore w(r)=-r j1(r)=-g(r)/r is positive there, vanishes at the
endpoints, and solves

    -w''+2 w/r^2=w.

For compactly supported smooth z in (a,b), integration by parts gives

    integral [|z'|^2+(2/r^2-1)|z|^2] dr
           = integral w^2 |(z/w)'|^2 dr >=0.                 (3)

The inequality extends to H_0^1(a,b) by density and boundedness of the
potential. Consequently for l>=2 and nonzero z in that space,

    integral [|z'|^2+(l(l+1)/r^2-1)|z|^2] dr
       >= [l(l+1)-2]/b^2 integral |z|^2 dr >0.              (4)

Set D_l(a,r)=j_l(a)y_l(r)-y_l(a)j_l(r). It is zero at r=a and has
positive derivative 1/a^2 there by the spherical Wronskian. If it had
another zero s in (a,b], the nonzero radial function r D_l(a,r) on
(a,s), extended by zero to (s,b), would lie in H_0^1(a,b). Its differential
equation and zero endpoint values would make the left side of (4) zero,
a contradiction. Thus D_l(a,b)>0 for every l>=2. Since

    Im(tau_l)=D_l(a,b)/|h_l(a)|^2,

we have Im(tau_l)>0 for every l>=2. At l=1 both j values vanish,
so tau_1=y1(b)/y1(a) is real and nonzero. No assertion of a generic
simple annular spectrum is used. The one possibly negative l=0
transfer coefficient will be handled by the separate certified block.

## 2. Decompose real phase traces by paired azimuthal orders

The restriction W_a has a convergent smooth spherical harmonic expansion
in an orthonormal complex harmonic basis Y_lm. Its outer-sphere trace is
obtained by multiplying each degree-l coefficient by tau_l. This follows
from the unique outgoing spherical Dirichlet solution. The sequence tau_l
is bounded and decreases geometrically at large l, by the complete Hankel
bounds in the first-order proof.

Expand the real function rho_R in azimuthal Fourier modes. Its mode p is
the conjugate of its mode -p. Multiplication by Psi=sin(theta)exp(i phi)
pairs the azimuthal modes m=1+p and m=1-p. For p=0 retain m=1 alone;
for p>=1 take the entire pair. Projection onto each such pair commutes
with the radial outgoing solution operator, since that operator depends
only on l. Rotational Fourier projection preserves smoothness at poles.

Each projected pair W^(p) still has the form Psi times a real smooth
function on both spheres. Therefore pointwise
conjugate(W_a^(p)) W_b^(p) is real. Parseval on the sphere gives

    0 = Im integral conjugate(W_a^(p)) W_b^(p) dtheta
      = sum_{l,m in this pair} Im(tau_l) |c_lm|^2.           (5)

The series is absolutely convergent; W_a is smooth and tau is bounded.

For p>=2 neither member of the pair has m=0. Thus no l=0 term occurs.
Every l>=2 summand is strictly positive unless its coefficient is zero,
by Section 1. Formula (5) removes them all. For p>=3 this removes the
whole pair. For p=2 a possible l=1,m=-1 term remains, but its paired
m=3 amplitude has already vanished. The real phase relation then forces
the m=-1 amplitude to vanish also. Hence every p>=2 pair is zero.

For p=0 the only possible survivor is l=1,m=1. It has the form c Psi;
(1) forces c real. Its outer transfer is c tau_1 Psi and is compatible
because tau_1 is real.

## 3. The exceptional m=0,2 pair has zero kernel

The p=1 pair is exactly the homogeneous version of the complete m=0/2
system in COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. In its unnormalized
notation write W_a=X_l P_l+exp(2i phi)Y_l Q_l, with
Q_l=(1-t^2)P_l'' and Y_0=Y_1=0. The smoothness of W_a implies rapid
coefficient decrease in these bases (their norms differ from orthonormal
ones only by powers of l). Thus the parity tail sums S_j=sum_{l>=j}Y_l
are bounded and all required sums converge absolutely.

The inner real phase relation gives X=conjugate(BY). The outer one gives

    [B diag(tau)-diag(conjugate(tau))B]Y=0.

The exact residual subtraction in Section 4 of the cited complete proof
then gives HS=0, where H is its full two-parity operator on ell-infinity.
Sections 5--7 and the actual Arb certificate prove that H has a bounded
inverse, not merely that finitely many modes have nonsingular matrices.
Hence S=0, Y=0, and X=0. This disposes of the exceptional pair.

Combining all Fourier projections yields (2). Conversely (2) is outgoing,
smooth at both spheres, and has the stated real phase traces because
tau_1 is real. This proves the claim.

## 4. Consequence for the actual plane-direction second-order forcing

Let W_* be the constructed first-order field for the interpolation
(1-epsilon)U0+epsilon plane, with real shape speeds f_*,R. Any other
first-order solution for this SAME incident derivative differs by a
homogeneous solution (2). Its corresponding speed differs by the real
constant -c tau_R/kappa_R, where tau_a=1 and tau_b=tau_1.

The additive version W_p=plane+V has only azimuthal modes 0,2 and
f_* has only modes -1,1. The interpolating W_*=W_p-U0 has one additional
m=1, l=1 component. The kernel field also has only m=1,l=1, and its
shape speed is constant on each sphere.

In the quadratic Taylor forcing Q_R=f_R partial_r W(R), cross products
of a kernel field with the additive W_p/f_* have only modes 0,2.
Kernel squared terms, and its cross term with -U0, have only degree
l=1,m=1. Therefore the central m=1 forcing coefficients in ALL degrees
l>=2 are unchanged by the one real kernel parameter.

The other Taylor term is a real multiple of kappa_R Psi and can be
absorbed by the real second-order normal speed; it contributes no
imaginary phase forcing after division by Psi. Thus if the actual
nonresonant central m=1 forcing from the constructed solution fails the
smooth outgoing range criterion, no other first-order solution for this
linear incident path can repair it by a homogeneous addition.

This statement does NOT prove that the actual forcing fails that range
criterion. The observed finite coefficient growth remains exploratory;
the exact infinite asymptotic/noncancellation question is open. It also
does not exclude different nonlinear paths of incident fields or prove
anything resembling original fixed-plane global uniqueness.

```


# Complete accompanying file: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md

```text
# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.

```


# Complete accompanying file: certify_complex_dipole.py

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: complex_dipole_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: FAR_FIELD_TOPOLOGY_ADDENDUM.md

```text
# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.

```


# Complete accompanying file: SOURCE_AUDIT.md

```text
# Primary source scope

Checked during continuation006 on 2026-09-08 UTC.
Only URLs, exact locators and our own source-scope notes are stored here;
no downloaded publisher PDF or full extracted paper is included.

## Kirsch: the physical shape derivative

Andreas Kirsch, The domain derivative and two applications in inverse
scattering theory, Inverse Problems 9 (1993), 81–96.
[Primary paper PDF](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Theorem 2.1 is on printed page 83; its fixed-domain variational proof
continues through pages 83–87. Section 2 was read from the full primary
PDF, including the three-dimensional setting and the complete Dirichlet
shape term. The applied result is differentiability under real C²
boundary perturbations: the derivative is outgoing and its boundary
trace is the negative normal speed times the base normal derivative.
The paper's far-field conclusion is also used.

The incident-field variation and the Herglotz base in this packet are
handled by linearity and integration of that fixed-incident formula.
This extension is explained in both manuscripts; it is not presented
as a separately quoted theorem from Kirsch. It supplies no nonlinear
implicit-function theorem for equal-data obstacle pairs.

The first primary PDF retrieval succeeded. Two later confirmation opens
returned a web-tool Internal Error; those failures do not add source
evidence, and no claim is made that they independently reread the PDF.

## NIST DLMF: exact spherical identities

[Section 10.49](https://dlmf.nist.gov/10.49), specifically equations
10.49.3 and 10.49.5, gives the j_0,j_1,y_0,y_1 initial formulas.
Equation 10.49.6 fixes the outgoing h_l convention.

[Equations 10.49.17–18](https://dlmf.nist.gov/10.49.E18) give the exact
finite positive-coefficient expansion for j_l(z)²+y_l(z)².
For positive real z this equals |h_l(z)|². The formulas, including
their factorial coefficients and summation limits, were read directly.
The manuscript derives its uniform upper and lower Hankel bounds from
these exact identities; the exponential inequalities are our estimates.

[Equations 10.51.1–2](https://dlmf.nist.gov/10.51) supply the three-term
recurrence and the derivative recurrence, for the spherical j,y,h
families. These were directly checked again before freezing.
The certificate uses their exact initial values and recurrence in
interval arithmetic.

The general large-radius convention is also consistent with
[Section 10.52](https://dlmf.nist.gov/10.52). The proof obtains outgoing
convergence through the spherical exterior Dirichlet solution, not by
an unproved interchange of an infinite angular sum and a pointwise
large-radius asymptotic.

No source asserts the new infinite coupled inverse, the polar
reconstruction, or a nonlinear plane-wave continuation. Those claims
have exactly the proofs and limits written in this packet.

```


# Complete accompanying file: SOURCE_ACCESS_SUPPLEMENT.md

```text
# Successful direct access to the Kirsch primary source

Supplement recorded on 2026-09-08 UTC. The frozen manuscripts,
SOURCE_AUDIT.md and their original checksums are preserved.

The previously cited ETH URL redirects to:
[Kirsch's complete primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
Opening that final URL directly also succeeds with the web tool.

An actual urllib.request retrieval, using the existing bundled Python,
returned HTTP 200 and a 596291-byte PDF with 17 pages. Its SHA256 is

    626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34

The completed UTF-8 extraction at 2026-09-08T18:43:22.953073+00:00
has process exit code zero. All printed pages 82–88 were then read
from that extraction; page hashes and exact zero-based PDF indices
are in SOURCE_ACCESS_UTF8_20260908.json. The PDF and extracted
full text were kept in memory and were not saved to the public
research directory. No local full-PDF copy is asserted.

The original access attempt had already retrieved and hashed the
same PDF successfully, but printing its later page text under
Windows GBK raised UnicodeEncodeError and the process exited one.
Its access metadata remains in SOURCE_ACCESS_20260908.json.
The separate UTF-8 run preserves this distinction; it does not
rewrite the earlier metadata as a successful complete printout.
The final check_kirsch_access.py accepts a fresh output filename
and must be run with Python -X utf8 on this host.

Printed page 83, PDF index 3, was additionally rendered directly
from the in-memory PDF with the already installed pypdfium2
library and visually inspected. Formula (2.5) explicitly has the
homogeneous exterior Helmholtz equation, boundary trace
u′=−(A·ν)∂νu_0, and outgoing radiation condition. The statement
assumes a C² boundary and a real C² deformation field. The proof
explicitly treats dimension three. No screenshot file or full
publisher page has been added to this public packet.

A first attempt at this memory rendering found that fitz was
not installed and exited one. No installation was attempted;
the existing pypdfium2 renderer succeeded. This rendering
failure has no bearing on the source formula or certificate.

Printed pp. 84–87 give the fixed-sphere exterior DtN variational
formulation, compact perturbation and invertibility, the
identity deformation outside its support, H¹ convergence of
the material difference quotient, and the Eulerian correction.
Printed p. 87 establishes the complete Dirichlet trace and
outgoing field. Printed p. 88 adds convergence on compact
exterior sets. FAR_FIELD_TOPOLOGY_ADDENDUM.md supplies the
explicit smooth far-field norm deduction needed here.

The fixed-incident theorem is used through its actual linear
variational proof for the smooth Herglotz base and the linear
incident perturbation. It does not state or prove a nonlinear
equal-data continuation. No extra assumptions from Kirsch's
later inverse-map discussion or Lemma 2.2 are used.

```


# Complete accompanying file: HIGHER_ORDER_ASYMPTOTIC_NOTE.md

```text
# Separate higher-order research note: exact first-order tail and quadratic load

Author derivation after the first-order packet was frozen.
No second-order numerical calculation or obstruction theorem is claimed.
This note does not change either first-order proof.

Use precisely the notation of COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md,
except write ξ=a/b for the radius ratio and β=b/ξ=b²/a.
The infinite first-order coefficients already constructed there satisfy
the asymptotic formula

    Y_j = C (−i)^j β^j/(2j−3)!! [1+O(1/j)],
    C = ξ/[2b²(1−ξ²)] > 0,                              (1)

as j tends to infinity through either parity. In particular this is
a nonzero asymptotic for the actual infinite solution, not a statement
about a finite truncation.

To verify it, for each fixed positive z the exact integral/power series
and positive Hankel-square bounds in the frozen proof give

    j_j(z)=z^j/(2j+1)!! [1+O(1/j)],
    h_j(z)=−i(2j−1)!! z^(−j−1) [1+O(1/j)].

The sign of y_j used here can be justified without a branch assumption:
on 0<z≤b the bound for j_j is eventually smaller than the leading
lower bound for |h_j|, so y_j cannot vanish there; its small-z sign
is negative. The estimates are uniform on the fixed interval [a,b].
Consequently

    e_j = ξ^(j−1)(ξ²−1)[1+O(1/j)],
    R_(j−2) = (−i)^(j−2)b^(j−2)/
                  [2(2j−3)!!] [1+O(1/j)],
    R_j/R_(j−2)=O(1/j²).

The correction involving τ_j j_j(a) in R_j is smaller than its
j_j(b) term by O(ξ^(2j+1)). Hence q_j has the quotient asymptotic
R_(j−2)/e_j. The frozen tail-row estimate gives

    |S_j−q_j| ≤ 30j H_(j−2)^* ||S||∞.

Dividing this estimate by the above nonzero asymptotic for |q_j|
leaves at most a fixed exponential times a polynomial divided by
(2j−5)!!, which tends to zero faster than every geometric sequence.
Thus S_j/q_j→1 with an error negligible compared with 1/j.
Also S_(j+2)/S_j=O(1/j²). Substitution of Y_j=S_j−S_(j+2)
now gives (1), with its displayed constant and phase.

Equivalently, comparison with j_j(β) gives

    Y_j = C(2j+1)(2j−1)(−i)^j j_j(β)[1+O(1/j)].          (2)

This displays the effective first-order tail scale β=b²/a, which
is larger than b. It does not by itself determine the indicator
function of an entire angular sum, or prove that any quadratic
combination of such sums has a nonzero leading coefficient.

There is also an exact useful reduction of the actual quadratic load.
For the additive first-order field W_p=plane+V, let t=θ_z,
s²=1−t², and at either sphere R write

    W_p(Rθ)=s² conjugate(K_R(t))+Ψ² K_R(t),
    ∂r W_p(Rθ)=P_R(t)+Ψ² L_R(t),
    f_R=−[Ψ K_R+conjugate(Ψ)conjugate(K_R)]/κ_R.

Here, with T_l(R)=h_l(R)/h_l(a) and λ_l(R)=h_l'(R)/h_l(R),

    K_R=Σ_(l≥2)T_l(R)Y_l P_l'',
    L_R=Σ_(l≥2)λ_l(R)T_l(R)Y_l P_l'',

and P_R is the exact derivative of the azimuth-zero part of W_p.
If T_R^(0) denotes the outgoing sphere DtN restricted to azimuth zero,
then

    P_R=T_R^(0)(s² conjugate(K_R))+G_R,
    G_R=∂r plane−T_R^(0)(plane|_R)
       =Σ_(l≥0) [−i(2l+1)i^l/(R² h_l(R))]P_l(t).       (3)

The last equality is exactly the spherical Wronskian
j_l h_l'−j_l' h_l=i/R², with no asymptotic replacement.

Multiplying the actual fields gives

    Q_R=f_R∂rW_p
      =−κ_R^−1 {
          conjugate(Ψ)conjugate(K_R)P_R
          +Ψ[K_R P_R+s²conjugate(K_R)L_R]
          +Ψ³ K_R L_R }.                              (4)

Thus the central m=1 phase forcing, after division by Ψ in that
single smooth sector, is exactly

    −κ_R^−1 Im[K_R P_R+s²conjugate(K_R)L_R].             (5)

Formula (4) is globally expressed in Cartesian angular coordinates;
the factors are entire functions of t. It does not discard a pole
condition. In particular a prospective second-order solution must
still satisfy the full smooth boundary equation, not only (5).
For interpolation W=W_p−U_0, Q acquires the additional term
−κ_R f_R Ψ, which is a real multiple of κ_R Ψ and is absorbed
by the real second-order displacement. Formula (5) is unchanged.

The root's m=1 resonant compatibility is a conserved annular flux
identity; it must not be counted again as a new obstruction.
For nonresonant high degrees the actual coefficient test has to use
the full load (3)–(5), including cancellations between the two
quadratic terms and the physical plane residual G_R.
Neither the asymptotic (1) nor an upper bound for products rules
out such cancellations. Establishing a nonzero asymptotic for the
two-radius combination of (5), strong enough to contradict outgoing
smoothness, remains an open step in this note.

```


# Complete accompanying file: ACTUAL_PRODUCT_REDUCTION.md

```text
# Actual second-order central load: exact cancellation and carrier asymptotics

Bounded author-side research, continuation006. The first-order packet is
unchanged. This note proves an exact reduction of the actual central load
and growth of its two forward carrier functions. It does not prove
noncancellation of the full two-radius defect, or a second-order obstruction.

## 1. Exact load and real DtN commutator

Use the exact infinite first-order solution from
../shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md.
Write ξ=a/b, β=b²/a, Ψ=θ_x+iθ_y, t=θ_z and s²=1−t².
At R=a,b put κ_R=j_1'(R), and write

    K_R(t)=Σ_(l≥2)Y_l [h_l(R)/h_l(a)] P_l''(t),
    L_R(t)=Σ_(l≥2)λ_l(R)Y_l[h_l(R)/h_l(a)]P_l''(t),
    λ_l(R)=h_l'(R)/h_l(R)=C_l(R)+iJ_l(R).

For an entire function F, F#(t)=conjugate(F(conjugate(t))).
Let C_R^(0) be the real diagonal operator with eigenvalues C_l(R)
in the P_l basis, and let C_R^(2) have the same eigenvalues in the
P_l'' basis. The latter convention means the physical m=2 factor
s²e^(2iφ) is factored out. Define J_R^(0),J_R^(2) similarly.
All functions to which these operators are applied here have
supergeometrically decaying angular coefficients, so every series
and product below converges on each compact complex t set.

The actual derivative of the azimuth-zero part is

    P_R=(C_R^(0)+iJ_R^(0))(s² K_R#)+G_R,
    G_R=Σ_(l≥0) [−i(2l+1)i^l/(R²h_l(R))]P_l(t).       (1)

The Wronskian proves (1) exactly, including its phase.
The central m=1 forcing in the positive basis
sqrt(1−t²)P_l'(t) is the entire real-on-real function

    q_R(t)=−[K_R P_R+s²K_R# L_R
                  −K_R# P_R#−s²K_R L_R#]/(2iκ_R).    (2)

Its Legendre-derivative coefficients are the q_R,l appearing in the
independent range audit. The interpolation correction −U_0 changes
the full quadratic load by a real multiple of κ_R Ψ and leaves (2)
unchanged.

Define the real-coefficient commutator

    D_R F=C_R^(0)(s²F)−s²C_R^(2)F.                    (3)

Splitting (2) by (1) gives exactly q_R=q_R^C+q_R^J+q_R^G, where

    q_R^C=−[K_R D_R K_R#−K_R# D_R K_R]/(2iκ_R),

    q_R^J=−[K_R J_R^(0)(s²K_R#)
                +K_R# J_R^(0)(s²K_R)
                +s²K_R# J_R^(2)K_R
                +s²K_R J_R^(2)K_R#]/(2κ_R),

    q_R^G=−[K_R G_R−K_R# G_R#]/(2iκ_R).             (4)

These signs follow by conjugating the factor i in each radiation term.
In particular the large symmetric real-DtN contribution cancels
identically. It is incorrect to estimate that contribution from one
of its two products alone.

The triangular identity for Q_m=s²P_m'' gives the exact polynomial
formula

    D_R(P_m'') =
      2 Σ_(0≤j<m, j≡m mod 2)
         (2j+1)[C_j(R)−C_m(R)]P_j.                  (5)

Its degree is at most m−2. The degree-m term in C_R^(0)Q_m has
canceled exactly against C_m Q_m. Formula (4), not a heuristic
principal-symbol product, is the real part that remains to analyze.

## 2. Exact forward-carrier asymptotics

The actual infinite coefficients obey the asymptotic proved in
../shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md:

    Y_l=C(−i)^l β^l/(2l−3)!! [1+O(1/l)],
    C=ξ/[2b²(1−ξ²)]>0.                              (6)

For R=a define z_R=β and A_R=C; for R=b define z_R=b and A_R=Cξ.
Since h_l(b)/h_l(a)=ξ^(l+1)[1+O(1/l)], the coefficients of K_R
are A_R(−i)^l z_R^l/(2l−3)!![1+O(1/l)].

The following asymptotics hold for the actual entire functions:

    K_R(iT)=−2A_R z_R³ T exp(z_R T)[1+O(1/T)],

    D_R K_R(iT)=−4A_R z_R²/R exp(z_R T)[1+O(1/T)],

    (D_R K_R)(iT)/K_R(iT)
              =2/(R z_R T)[1+O(1/T)],   T→+∞.      (7)

Here the errors may be complex; the nonzero leading terms are real.
They assert growth of these individual functions, not of q_R or N.

Here are direct details avoiding an unsupported transfer from
coefficient size to directional growth. Let
c_l=(2l)!/(2^l(l!)²), the leading coefficient of P_l.
At iT every term of i^(2−l)P_l''(iT) is nonnegative.
The ratios of successive lower powers are bounded by
l/(2mT²), so for l≥2,

    P_l''(iT)=i^(l−2)l(l−1)c_lT^(l−2) E_l(T),
    1≤E_l(T)≤exp(l/(2T²)).                          (8)

Thus all leading terms from (6) have the same negative phase.
The identity

    c_l/(2l−3)!!=(2l−1)/l!

reduces their sum to

    −A_R T^−2 Σ_(l≥2)(2l−1)l(l−1)(z_RT)^l/l!
      =−A_R[2z_R³T+3z_R²]exp(z_RT).                (9)

The E_l(T) factor changes this by a relative O(1/T): its upper
bound merely replaces z_RT by z_RT exp(1/(2T²)).
The coefficient error O(1/l) in (6) also changes the weighted
exponential sum by a relative O(1/T). Finitely many coefficients
contribute only a polynomial and hence do not affect (9).
This proves the first line of (7).

For the second line, the exact derivative recurrence and the
large-order Hankel bounds give

    C_l(R)=−(l+1)/R+O(1/l).

In (5), the highest term is therefore
2(2l−3)(2/R+O(1/l))P_(l−2). Lower terms have successive even
degree drops; at iT their total relative size is O(1/T²) in the
exponentially relevant window l comparable to z_RT.
Indeed |C_j−C_l|≤M_R(l−j+1) for all j≤l and
c_j/c_(l−2) is bounded by a constant times
2^(j−l+2)sqrt(l/(j+1)); the geometric factor T^(j−l+2)
makes the lower even-degree sum O(1/T²).
The finitely many low modes and the tails of the weighted
exponential sum can be bounded by the same positive sums used
in (8)–(9).

The exact leading-coefficient ratio is

    c_(l−2)/c_l=l(l−1)/[(2l−1)(2l−3)].

Thus the highest term of D_R(P_l'') is, relative to P_l''(iT),
2[C_(l−2)−C_l]/(2l−1)
=2/(Rl)[1+O(1/l)]. Weighted summation in (9) replaces 1/l
by 1/(z_RT)[1+O(1/T)]. This proves the other lines of (7).

## 3. The remaining cancellation is explicit

At points iT where K_R is nonzero, (4) can be written exactly as

    q_R^C(iT)=−K_R(iT)/(2iκ_R) ·
       [D_R K_R#(iT)
             −((D_R K_R)(iT)/K_R(iT))K_R#(iT)].    (10)

Although (7) controls the quotient in (10), it does not supply a
lower bound for its bracket. Neither (6) nor (7) rules out
substantial cancellation in that bracket. The radiation and plane
terms in (4) must also be included.

Moreover the entire defect relevant to an outgoing second derivative is

    N(t)=Σ_(l≥2)[Re(τ_l)q_a,l−q_b,l]P_l'(t).

The Re(τ_l) multiplier acts on the product's output coefficients.
It cannot be moved separately onto its two input factors. Its
leading geometric factor ξ^(l+1) compresses the inner forward
carrier scale β to ξβ=b, which is exactly the outer scale.
Therefore unequal single-radius carrier exponents do not, by
themselves, exclude cancellation in N.

In the leading homogeneous model, replacing transfer multipliers by
ξ^(l+1) and C_l by −(l+1)/R suggests a useful sign: the commutator
product has output degree two below the uncanceled product, and
its relative two-radius factor is ξ^5 κ_a/κ_b<0.
The derivatives κ_a and κ_b have opposite signs at these successive
j_1 zeros. This model suggests reinforcement. It is not a theorem
about N: subleading transfer terms acting on the slowly growing
conjugate factor and the possible cancellations in (10) have not
been bounded here. The model must not replace those estimates.

## 4. Exact scope of the bounded numerical test

The accompanying new probe evaluates the actual finite first-order
central functions on the imaginary t axis. It does not repeat the
root's large-degree coefficient test. It retains all C,J,G terms
in (4) and records their recombination residual.
Both runs used existing Python/Arb and exited zero; no package was
installed. Neither run encloses the error from the infinite
first-order angular tail, so neither is an existence or growth
certificate.

The first run used cutoff 384 at T=1,2,4,8,16. At the inner sphere
T=16 suffered severe cancellation error from this finite truncation:
log|K_a#(16i)| was about 160.27 and log|q_a(16i)| about 373.02.
The single follow-up at cutoff 768, restricted to T=8,16, changed
those to 36.39 and 252.76. Both cutoffs agreed at T=8.
The initial apparent large value is preserved and expressly not
accepted as an approximation to the infinite function.

At cutoff 768 the inner T=8 and 16 values give
log|K_a| about 112.07 and 218.92, while log|K_a#| is about
28.71 and 36.39. The corresponding outer q values have log
magnitudes about 86.13 and 155.99. These observations suggest a
forward exponential carrier times a slower conjugate contribution,
but they prove no growth law. No additional numerical queue is
proposed on the strength of these point values.

The independent range theorem says a smooth outgoing second
derivative would force N to have at most order-one-half growth.
This note neither establishes that condition nor disproves it.
The open step is a nonzero lower bound for the actual two-radius
combination of (4), with its slowly growing factors and transfers.
The unrestricted original inverse-obstacle Goal remains unresolved.

```


# Complete accompanying file: UNIFORM_SUMMATION_SUPPLEMENT.md

```text
# All-index proof of the two single-carrier asymptotics

This independent supplement supplies the uniform summation details for section 2 of the frozen `ACTUAL_PRODUCT_REDUCTION.md`. It does not change that source. It proves the stated asymptotics for each fixed R in {a,b}; no assertion uniform in varying R or about the reflected factor or full product defect is made.

## 1. Statement

Fix R>0, A>0, z>0. Put c_l=(2l)!/[2^l(l!)^2], the leading coefficient of P_l. Suppose

`alpha_l=A(-i)^l z^l/(2l-3)!! (1+eta_l)`, l>=2,

where eta_l=O(1/l), possibly complex. Define

`K(t)=sum_{l>=2} alpha_l P_l''(t)`.

Let real C_l satisfy `C_l=-(l+1)/R+O(1/l)` at large l, with finite values for all l>=0. Define D on this series by

`D(P_l'')=2 sum_{0<=j<l, j=l mod 2}(2j+1)(C_j-C_l)P_j`.

Then, as T tends to positive infinity,

`K(iT)=-2Az^3 T exp(zT)(1+O(1/T))`,

`DK(iT)=-(4Az^2/R) exp(zT)(1+O(1/T))`.

All constants may depend on the fixed data. The second quotient follows:

`DK(iT)/K(iT)=2/(RzT)(1+O(1/T))`.

The assumptions hold for the actual infinite coefficients and real outgoing DtN values in the frozen candidate, as checked in `AUDIT.md`. Factorial decay makes these series and their products locally uniformly convergent as entire functions.

## 2. Positive polynomial bounds on the imaginary ray

For T>=1, write

`P_n(iT)=i^n c_n T^n E_n^0(T)`,

`P_l''(iT)=i^{l-2}l(l-1)c_l T^{l-2} E_l^2(T)`.

The alternating real coefficients of a Legendre polynomial are made positive by these phases. The exact coefficient formula gives the ratio of the p-th lower term to the preceding term in P_n as

`(n-2p+2)(n-2p+1)/[2p(2n-2p+1)T^2]`.

For P_l'' the numerator is instead `(l-2p)(l-2p-1)`, with the same denominator at n=l. Each ratio, when its term is present, is at most n/(2pT^2), respectively l/(2pT^2). Thus

`1<=E_n^0(T)<=exp(n/(2T^2))`,

`1<=E_l^2(T)<=exp(l/(2T^2))`.

These estimates hold for every index, including indices much larger than T. In particular one need not discard a high-index region or interchange an uncontrolled saddle limit.

The exact leading-coefficient relation also yields, for 0<=j<=m,

`c_j/c_m <= B 2^{j-m} sqrt((m+1)/(j+1))`

with a universal constant B. Indeed

`c_j/c_m=2^{j-m} product_{n=j+1}^m [n/(n-1/2)]`,

and its extra logarithm is at most `sum_{n=j+1}^m 1/(2n-1)`. Comparing this decreasing sum with an integral gives a bound `1+(1/2)log[2(m+1)/(j+1)]`. Hence B=e sqrt(2) suffices; j=m is immediate.

## 3. Sum for K, with both errors controlled

By enlarging the constant in the asymptotic, `|eta_l|<=M/l` may be assumed for all l>=2: finitely many initial coefficients cause no problem because their leading comparison coefficients are nonzero.

Set x=zT and s=1/(2T^2). Using `c_l/(2l-3)!!=(2l-1)/l!`, the exact leading sum is

`-A T^-2 sum_{l>=2}(2l-1)l(l-1)x^l/l!`

`=-A T^-2(2x^3+3x^2)exp(x)`.

This identity follows either by applying x d/dx to exp(x) three times or by the factorial moments of the exponential series; no saddle approximation is involved.

Replacing E_l^2 by 1 introduces an absolute error bounded by A T^-2 times the difference between this positive polynomial-exponential sum at u=x exp(s) and at x. Since u-x=O(1/T), and u/x=1+O(1/T^2), the relative error is O(1/T).

The coefficient error is bounded by

`AM T^-2 sum_{l>=2}(2l-1)(l-1)u^l/l!`.

This is O(T^-2 u^2 exp(u)), compared with a leading magnitude of order T^-2 x^3 exp(x), so its relative size is O(1/T). It also controls the product of the coefficient and polynomial errors. Hence the first claimed asymptotic follows. The finite starting-index adjustments, if separated instead, would only be polynomials and exponentially negligible.

## 4. Uniform bound for the lower terms of D(P_l'')

The C_l hypothesis implies the two bounds

`C_{l-2}-C_l=(2/R)(1+epsilon_l)`, `|epsilon_l|<=M/l`, l>=2,

and

`|C_j-C_l|<=M_R(l-j+1)`, 0<=j<=l.

The finitely many small indices are included by increasing the constants. No sign of an individual small-index difference is assumed.

Put m=l-2 and

`B_l(T)=(4/R)(2l-3)c_m T^m >0`.

The highest j=m summand in D(P_l'')(iT) is exactly

`i^m B_l(T)(1+epsilon_l)E_m^0(T)`.

For each lower summand j=m-2n, n>=1, divide its magnitude by B_l(T). The coefficient-ratio bound above, `|C_j-C_l|<=M_R(2n+3)`, and

`[(2j+1)/(2m+1)]sqrt((m+1)/(j+1))<=2`

give an upper bound

`M(2n+3)(4T^2)^(-n) exp(ms)`.

For T>=1, the sum over every n>=1 is at most `M' T^-2 exp(ms)`, since the positive geometric series and its first moment converge uniformly when 1/(4T^2)<=1/4. Thus for all l>=2,

`D(P_l'')(iT)=i^m B_l(T)[(1+epsilon_l)E_m^0(T)+r_l(T)]`,

`|r_l(T)|<=M' T^-2 exp(ms)`.

This is an all-index bound. In particular it covers the entire weighted tail that was only briefly mentioned in the author text.

## 5. Exact exponential summation for DK

The key identity is

`(2l-3)c_{l-2}/(2l-3)!!=1/(l-2)!`.

Consequently the ideal highest-monomial sum, after multiplication by the leading alpha_l and its phase, is exactly

`-(4A/R) sum_{l>=2} z^l T^{l-2}/(l-2)!`

`=-(4Az^2/R)exp(x)`.

Using m=l-2, the full expression is

`DK(iT)=-(4Az^2/R) sum_{m>=0} x^m/m!`

`  * (1+eta_{m+2})[(1+epsilon_{m+2})E_m^0(T)+r_{m+2}(T)]`.

Both coefficient corrections are O(1/(m+2)); their product satisfies the same bound. Their sum, including the E factor, is controlled by

`M sum_{m>=0} u^m/[m!(m+2)] <= M exp(u)/u`,

where the inequality follows by writing the sum as `integral_0^1 t exp(ut) dt`. Since u=x exp(s), this is O(exp(x)/T).

The E_m^0-1 contribution is at most `exp(u)-exp(x)=O(exp(x)/T)`. The all-index lower-j remainder sums to at most `M T^-2 exp(u)=O(exp(x)/T^2)`. All sums here are positive absolute majorants over the complete index range. This proves the second asymptotic, including uniform control of its infinite tails.

The K leading term is nonzero, so K(iT) is nonzero for all sufficiently large T, even with complex errors. Dividing the two asymptotics proves the quotient assertion.

## 6. The precise omitted factor in the original abbreviated ratio

For the highest j=l-2 term compared with the full P_l''(iT), the exact ratio is

`[2(C_{l-2}-C_l)/(2l-1)] * [E_{l-2}^0(T)/E_l^2(T)]`.

The first bracket alone is the exact ratio of highest monomial coefficients. In a window l comparable to T, the second bracket equals 1+O(1/T), so its omission does not change the claimed asymptotic. Sections 4–5 supply a proof that does not need to choose such a window at all.

## 7. What this supplement does not infer

Neither the O(1/l) coefficient asymptotic nor the one-ray estimates control K#(iT), D K#(iT), their bracket in the exact product formula, or the output-coefficient transfer between the two radii. Those expressions involve alternating sums and potential cancellation. No slowly-growing-conjugate premise is accepted here. No numerical probe is used in this proof. There is no conclusion about failure of the actual second-order outgoing range or about the original obstacle conjecture.

```


# Fresh complete verification boundary

Independently verify the ENTIRE exact eight-point statement and ALL complete supplied proofs, including the full first-order construction and infinite certificate dependency, all-mode real phase kernel, second-order Taylor/Fredholm conditions, exact necessary-and-sufficient isolated central outgoing range, actual weighted current and entire-growth necessity, invariance under all homogeneous first derivatives, exact artificial nonrange forcing and auxiliary Herglotz family, actual infinite Y coefficient asymptotics, C/J/G product reduction and both single-carrier asymptotics. No previous PASS or reviewer opinion is a premise. Rerun the supplied finite Arb and exact angular checks with existing tools, retaining full outputs and source bindings. The complete uniform summation supplement corrects the omitted Legendre E ratio in the abbreviated original product text BEFORE this first native submission; examine it as part of the submitted proof, with all-index error bounds. Frozen original exposition is retained transparently. Finite large coefficients, numerical complex-ray probes, principal homogeneous model signs and conjectured slow reflected factors are explicitly NOT premises. Do not claim actual second-order failure, nonlinear equality, plane endpoint or original uniqueness. Check central-block sufficiency only in its stated divisible axisymmetric class; no promotion to full outgoing solvability. No install/upgrade/reset/paid fallback. Report any substantive gap or error without silently adding hypotheses or replacing an invalid argument. Original Goal remains UNRESOLVED.

```


# Fresh complete verification boundary

Independently verify the entire exact six-point new theorem and the complete TRIPLE_FACTORIAL_DECOMPOSITION proof, including actual HS=q bootstrap, fixed-index and parity-tail factorial classes, real Neumann transfer and geometric denominator bounds, all exact Wronskian identities, explicit nonpolynomial R_rad and its all-tail logarithmic lower-growth constant, exact quadratic cross terms and parity, A5 OUTPUT-transfer error, and ordinary Borel representation/essential singularity. The appended full earlier proof packet supplies ALL carrying first-order, infinite inverse/certificate, actual product and asymptotic dependencies in complete text, including the all-index summation correction. Its historical fresh-boundary paragraph is context only, not a new instruction to expand this six-point claim; no earlier PASS or reviewer outcome is supplied or usable as a premise. Recheck the complete carrying dependencies and numerical certificate as needed using existing tools only. Do not equate coefficientwise products with angular function multiplication. Do not discard A3 factors in products with exponential carriers. Do not infer an actual N growth lower bound or nonrange from R_rad being nonzero; the two are different exact functions. No second-order obstruction, nonlinear equality, pure-plane endpoint, original uniqueness or original pair is asserted. Report every real mathematical gap explicitly without silently repairing assumptions. No install/upgrade/reset/purchase/paid fallback.

```


# Fresh complete verification boundary

Independently verify all four complete new statements A-D and the full proof, including jointly entire kernel and exact Borel action on a completed product, derivative-Legendre normalization, uniform full radial hypergeometric tail with negative half-integer parameter, all-index angular estimates, complete Poisson tails and c1/c2, the mixed-carrier theorem with complex relative coefficient error and positive Taylor comparison, all alternating Gegenbauer projection terms and all-index ratio estimate, actual R_rad identification, and the permissible finite-cutoff reflected-ray countertest. Also check the complete supporting z=b product identity without division by low resonant j_1(a). The appended complete M35 proof packet includes the entire M34/first-order proof/code/certificates and corrected whole-index asymptotics; historical scope paragraphs in those dependencies do not redefine this request. No prior verdict is a mathematical premise. Replay exact code using existing runtime, inspect full carrying arguments as needed. Do not infer actual N noncancellation, a second-order obstruction, any nonlinear equal-data family, pure-plane endpoint, unrestricted original uniqueness or a distinct physical pair; none is claimed. Report all actual errors and gaps instead of silently strengthening assumptions. No installs, upgrades, reset/purchase, paid fallback, B or Goal actions.

```


# Complete accompanying file: ACTUAL_N_FULL_TAIL_COUNTERTEST_FROZEN.md

```text
# Actual central defect: an infinite-tail enclosure and a failed sign bridge

Complete bounded author candidate, continuation_007. The computation
concerns the exact full first-order field, not a replacement analytic
forcing. It disproves two specified sign extrapolations and establishes
large necessary second-order coefficients. It does not establish an
asymptotic law, failure of rapid decrease, or an original same-data pair.

## 1. Exact object and complete dependencies

Take k=1, d=e_z, the first two j_1 zeros a,b in
(4493/1000,4494/1000) and (7725/1000,7726/1000), and the exact
infinite first-order solution S,Y of M33. Its complete author proof
is ../../continuation_006/shape_incidence_continuation/
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA256
7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
This is a carrying proof dependency, including its finite Arb inverse
certificate and analytic infinite inverse. No verifier verdict is a premise.

Put h_l=j_l+i y_l, τ_l=h_l(b)/h_l(a), κ_R=j_1'(R),
α_a,l=Y_l, α_b,l=τ_lY_l. With B the exact triangular operator

    (Bu)_j=−j(j−1)u_j+2(2j+1)Σ_(l>j,l≡j mod 2)u_l,

define the actual entire functions

    K_R=Σ α_R,lP_l'',
    λ_R,l=h_l'(R)/h_l(R),    L_R=Σ λ_R,lα_R,lP_l'',
    g_R,l=−i(2l+1)i^l/[R²h_l(R)],
    P_R=Σ [λ_R,l(B bar(α_R))_l+g_R,l]P_l.

For F#(t)=bar(F(bar(t))), the full central load is

    q_R(t)=−[K_RP_R+(1−t²)K_R#L_R
                    −K_R#P_R#−(1−t²)K_RL_R#]/(2iκ_R).

Use its derivative-Legendre coefficients q_R=Σ_(l≥1)q_R,lP_l',
which are real. The exact completed-output defect is

    n_l=Re(τ_l)q_a,l−q_b,l,
    N=Σ_(l≥2)n_lP_l',
    C_l=n_l/Im(τ_l), l≥2.                             (1)

The complete M34 range proof shows Im τ_l>0 for l≥2 and that any
smooth outgoing second-order central field must have inner boundary
coefficients c_l=C_l−i q_a,l. Its positive angular convention is
exp(iφ)sqrt(1−t²)P_l', with squared norm
4πl(l+1)/(2l+1). The interpolation correction −U_0 leaves q_R
unchanged. Every C,J,G contribution in the displayed q is retained.

## 2. Precise conclusions

The authoritative source/run is actual_N_interval_evaluation_v3.py
and actual_N_interval_evaluation_v3.json. Its interval values imply:

* At degree 75, q_a,75>0, q_b,75>0, and Re τ_75>0. Therefore the
  two contributions Re τ_75 q_a,75 and −q_b,75 have opposite signs.
  Their ratio is enclosed near −0.17435325. They partially cancel.
* With m_l=(−1)^floor(l/2)n_l(2l−1)!!/b^l, m_77>0 but m_79<0.
  More concretely, m_77 is near 7.54292995917·10^8 and m_79 is
  near −1.97040727562·10^9, with disjoint signed interval enclosures.
* |C_40|>10^41, |C_60|>10^70, and |C_80|>10^102.

Thus the opposite signs of κ_a,κ_b do not force termwise
reinforcement of the actual two-radius load at every high degree.
The rule m_l>0 for all l≥40, suggested by its finite initial positive
block, is also false for this actual field. These are countertests to
specified proposed bridges, not retractions of a previously proved claim.
The data do not exclude a different eventual sign rule with a later
threshold; they motivate an oscillating endpoint model rather than
using one fixed phase as a premise.

For the canonical first derivative and either specified linear
incidence path (additive plane or plane-minus-base interpolation),
any purely outgoing second-order coefficient Z in the expansion
U_ε=U_0+εW+ε²Z+o(ε²) would satisfy

    ||Z(a·)||_(L²(S²))>10^103.                          (2)

Indeed its l=80,m=1 component has absolute coefficient at least
|C_80| and angular norm sqrt(4π·80·81/161)>10. Orthogonality
prevents other degrees or azimuths from canceling this norm.
There is no a priori upper bound contradicted by (2); a large finite
coefficient does not contradict smoothness or rapid decrease.

## 3. Explicit infinite inverse error

Let F be the 128 indices 2,…,129 in their two parity blocks.
Solve the exact finite principal system H_F S^F=q_F and extend S^F
by zero. The Arb solve encloses this exact finite vector, and verifies
||S^F||∞<M=10^6. Its roots are enclosed by 700 rational bisections
inside the original M33 isolating intervals. The derivative r sin r
has a fixed nonzero sign on each interval, so these are the same roots.

The full M33 proof gives ||H^−1||∞<2000 and, for j≥128,

    |e_j|>ξ^(j−1)/5,
    row_j|H−I|≤30j H*_(j−2),
    H*_l=8^(2l+1)/[(2l−1)!!(2l+1)!!],
    30·130·H*_128<10^−200.                             (3)

For clarity an explicit forcing bound, without an unspecified
constant, is

    |q_j|≤Q_j:=16^j/(2j−3)!!, j≥128.                  (4)

To verify it, write r_j=(−i)^j[j_j(b)−bar(τ_j)j_j(a)]/2.
For j≥126 the all-order M33 bounds give
|τ_j|≤2ξ^(j+1) and |r_j|≤(3/2)8^j/(2j+1)!!.
Use ξ>1/2 in (3), and note that the r_j bound is less than
the r_(j−2) bound because 64/[(2j−1)(2j+1)]<1. Then
|q_j|≤(15/128)16^j/(2j−3)!!<Q_j.

The residual HS^F−q vanishes on F. Outside F, the only additional
finite-vector entries occur in rows 130,131. Equations (3),(4)
and monotonicity of Q_j give

    ||S−S^F||∞≤ε_S:=2000[Q_130+10^−200 M].             (5)

The program evaluates this exact positive bound; it is less than
4.087·10^−96. In particular ||S||∞≤M_s=M+ε_S.

## 4. All angular tails, including the physical G tail

Set Y_l^F=S_l^F−S_(l+2)^F for 2≤l≤129 and zero elsewhere.
For these finite indices |Y_l−Y_l^F|≤2ε_S. For l≥130,
the exact row identity HS=q and (3),(4) give

    |S_l|≤Q_l+30lH*_(l−2)M_s.

Both terms decrease with l here. Consequently
|Y_l|≤2[Q_l+30lH*_(l−2)M_s]. The ratios of the two weighted
sequences (l+2)^5Q_l and (l+2)^5lH*_(l−2), respectively,
are bounded above for all l≥130 by

    (16/259)(133/132)^5 <1/8,
    (131/130)(133/132)^5·64/(257·259) <1/8.

Thus the full weighted difference is bounded by

    E_Y:=Σ_(l≥2)(l+2)^5|Y_l−Y_l^F|
       ≤2·128·131^5 ε_S
          +(16/7)132^5[Q_130+3900H*_128 M_s].          (6)

The positive Hankel-square formula implies |τ_l|≤1 for every l:
each term in its squared modulus acquires at most the factor ξ²
when the radius increases from a to b. The same formula shows
|h_(l−1)(R)/h_l(R)|≤1; its coefficients increase with l.
The radial derivative recurrence therefore gives |λ_R,l|≤l+2,
including l=0 from h_0'/h_0=i−1/R.

On the real interval [-1,1], |P_l|≤1 and
|P_l''|≤(l+2)(l+1)l(l−1)/8. A column l of B, followed by
multiplication by |λ_j|≤j+2 and absolute summation, is bounded
by 5(l+2)^3: the top term is at most (l+2)^3 and the lower
sum is at most 2(l+2)l². It follows that (6) controls all the
K,L,P errors from replacing α_R by its finite counterpart.

The genuine G tail must use the outer bound R<8 at both radii:

    |g_R,l|≤(2l+1)8^l/(2l−1)!!,
    Σ_(l≥130)|g_R,l|
       ≤E_G:=(8/7)261·8^130/(259)!!.                  (7)

The successive ratio is at most (8/261)(263/261)<1/8.
Hence each of K,L,P is uniformly approximated on [-1,1] by
the program's finite polynomial within

    ε:=5E_Y+E_G<2.018·10^−82.                         (8)

The finite P polynomial is constructed as λ B bar(α^F)+G^F
at each radius, using the exact full boundary representation.
It is not inferred by treating a truncated field as if it satisfied
the second sphere's boundary equation exactly.

## 5. Passing the full quadratic load and the completed output

The program checks the real-interval triangle bounds
||K^F||∞,||L^F||∞,||P^F||∞<B_0=10^5 at both radii.
At a j_1 root, κ_R=cos R and |κ_R|=1/sqrt(1+R²)>1/9.
Since |1−t²|≤1, ε<1, and q_R=−Im(K_RP_R+(1−t²)K_R#L_R)/κ_R
on the real interval, direct subtraction of the two complete
products gives

    ||q_R−q_R^F||∞≤100 B_0 ε.                        (9)

All mixed terms, and products of errors, are included in this bound.
There is no transfer of an output multiplier onto an input factor.

The coefficient projection has norm at most (2l+1)/3 for a
uniform error, because |P_l'|≤l(l+1)/2,
∫_(−1)^1(1−t²)dt=4/3, and the weighted squared norm of P_l'
is 2l(l+1)/(2l+1). Thus

    |q_R,l−q_R,l^F|≤(2l+1)100B_0ε/3.                (10)

The code performs the finite polynomial products and the weighted
projection integrals in Acb ball arithmetic, adds (10) to each real
coefficient ball, and only then computes n_l and C_l by (1), using
the actual spherical τ_l. The sign and lower-bound assertions in
Section 2 are verified on those enlarged balls. This is the explicit
bridge from a finite matrix and finite polynomial calculation to the
actual infinite forcing.

## 6. Execution and preserved preliminary versions

The corrected v3 run used the already installed Python/FLINT runtime,
2048-bit precision, and exited zero. Its full JSON records every
root interval, error bound, finite function bound, and requested
coefficient enclosure. No package was installed or native verifier
process started by this worker.

The initial v1 used a deliberately loose function bound 10^30;
v2 tightened it to the directly checked 10^5 and tested the phase
guess over degrees 40–84. During the proof audit an error in both
preliminary G-tail formulas was found: they used 5^l at the outer
radius, where 8^l is required. Their files and logs are preserved
as preliminary calculations, not used as the accepted tail argument.
Version v3 corrects that bound and its ratio test, reproduces all
values, and binds the asserted conclusions to the corrected formula.
The correction is author-side and preceded any native submission.

The generic nonrange conclusion still requires an actual tail or
growth theorem for N. The verified sign changes rule out the stated
simple reinforcement and fixed-phase bridges. They do not rule out
an oscillatory nonzero endpoint contribution or a different proof.

```


# Complete accompanying file: actual_N_interval_evaluation_v3.py

```python
"""Actual infinite central defect: finite interval values with an analytic tail.

This is a direct mathematical calculation, not a native verifier process.
Finite values do not imply failure of rapid decrease or an asymptotic law.
"""
from pathlib import Path
from math import factorial
import json, hashlib, datetime
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 2048
OUT = Path(__file__).resolve().parent
N = 129
TARGETS = (2, 12, 20) + tuple(range(40, 85))

def df(n):
    v = 1
    for j in range(n, 0, -2): v *= j
    return v

def root(left, right):
    lo, hi = fmpq(left), fmpq(right)
    box = arb(arb((lo+hi)/2), arb((hi-lo)/2))
    deriv = box*box.sin()
    assert not deriv.contains(0)
    def fun(x):
        x = arb(x)
        return x.sin()-x*x.cos()
    flo, fhi = fun(lo), fun(hi)
    assert flo*fhi < 0
    for _ in range(700):
        mid = (lo+hi)/2
        fm = fun(mid)
        assert not fm.contains(0)
        if flo*fm < 0: hi = mid
        else: lo, flo = mid, fm
    return arb(arb((lo+hi)/2), arb((hi-lo)/2)), {'left':str(lo),'right':str(hi),'bisections':700}

a,abox=root('4493/1000','4494/1000')
b,bbox=root('7725/1000','7726/1000')

def radial(r):
    # Direct special-function evaluation avoids unstable small j_l subtraction.
    jj=[(arb.pi()/(2*r)).sqrt()*r.bessel_j(arb(l)+arb(1)/2) for l in range(N+1)]
    yy=[-r.cos()/r,-r.cos()/r**2-r.sin()/r]
    for l in range(1,N): yy.append((2*l+1)*yy[-1]/r-yy[-2])
    hh=[acb(jj[l],yy[l]) for l in range(N+1)]
    lam=[-hh[1]/hh[0]]+[hh[l-1]/hh[l]-(l+1)/r for l in range(1,N+1)]
    kap=jj[0]-2*jj[1]/r
    assert abs(kap)>arb(1)/9
    return jj,hh,lam,kap

ja,ha,la,ka=radial(a)
jb,hb,lb,kb=radial(b)
tau=[hb[l]/ha[l] for l in range(N+1)]
delta=[z-z.conjugate() for z in tau]
dd=[arb(fmpq(l*(l-1),2*(2*l+1))) for l in range(N+1)]
rr=[acb(0,-1)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(N+1)]
S=[acb(0) for _ in range(N+3)]
for start in (2,3):
    ids=list(range(start,N+1,2)); size=len(ids)
    mat=acb_mat(size,size); rhs=acb_mat(size,1)
    for row,l in enumerate(ids):
        e=tau[l]-tau[l-2].conjugate()
        assert not e.contains(0)
        mat[row,row]=(e+dd[l]*delta[l]+dd[l-2]*delta[l-2])/e
        if row: mat[row,row-1]=-dd[l-2]*delta[l-2]/e
        if row+1<size: mat[row,row+1]=-(1+dd[l])*delta[l]/e
        rhs[row,0]=(rr[l-2]-rr[l])/e
    ss=mat.solve(rhs)
    for row,l in enumerate(ids): S[l]=ss[row,0]
Y=[S[l]-S[l+2] if l>=2 else acb(0) for l in range(N+1)]

# M33 proves ||H^-1||<2000 and every omitted row norm <10^-200.
# The complete new manuscript derives Q_l=16^l/(2l-3)!!, l>=128.
M = arb(10)**6
assert all(abs(z)<M for z in S)
Q130=arb(fmpq(16**130,df(257)))
H128=arb(fmpq(8**257,df(255)*df(257)))
assert 30*130*H128 < arb(10)**(-200)
epsS=2000*(Q130+arb(10)**(-200)*M)
Ms=M+epsS
finite_weight=2*128*arb(131)**5*epsS
tail_weight=arb(16)/7*arb(132)**5*(Q130+3900*H128*Ms)
g_tail=arb(8)/7*261*arb(fmpq(8**130,df(259)))
eps_linear=5*(finite_weight+tail_weight)+g_tail
assert arb(16)/259*(arb(133)/132)**5 < arb(1)/8
assert arb(131)/130*(arb(133)/132)**5*arb(64)/(257*259)<arb(1)/8
assert arb(8)/261*arb(263)/261<arb(1)/8

def plus(x,y):
    z=[acb(0) for _ in range(max(len(x),len(y)))]
    for i,v in enumerate(x): z[i]+=v
    for i,v in enumerate(y): z[i]+=v
    return z
def scale(x,c): return [v*c for v in x]
def mul(x,y):
    z=[acb(0) for _ in range(len(x)+len(y)-1)]
    for i,v in enumerate(x):
        for j,w in enumerate(y): z[i+j]+=v*w
    return z
def deriv(x): return [x[i]*i for i in range(1,len(x))] or [acb(0)]
def conj(x): return [v.conjugate() for v in x]
def integral(x): return sum((x[i]*arb(2)/(i+1) for i in range(0,len(x),2)),acb(0))
def combine(cs,ps):
    out=[acb(0)]
    for c,p in zip(cs,ps): out=plus(out,scale(p,c))
    return out
P=[[acb(1)],[acb(0),acb(1)]]
for l in range(1,N):
    P.append(scale(plus(scale([acb(0)]+P[-1],2*l+1),scale(P[-2],-l)),arb(1)/(l+1)))
P1=[deriv(p) for p in P]; P2=[deriv(p) for p in P1]
B = arb(10)**5
assert eps_linear < 1
error_q_sup=100*B*eps_linear
outrows=[]; qboth=[]
for radius,hh,lam,kap in ((a,ha,la,ka),(b,hb,lb,kb)):
    alpha=[Y[l]*hh[l]/ha[l] for l in range(N+1)]
    balpha=[-j*(j-1)*alpha[j].conjugate()+2*(2*j+1)*sum((alpha[l].conjugate() for l in range(j+2,N+1,2)),acb(0)) for j in range(N+1)]
    gg=[-acb(0,1)*(2*l+1)*acb(0,1)**l/(radius**2*hh[l]) for l in range(N+1)]
    pc=[lam[l]*balpha[l]+gg[l] for l in range(N+1)]
    # Bounds on the real interval, not sums of monomial coefficients.
    kbound=sum((abs(alpha[l])*arb((l+2)*(l+1)*l*(l-1))/8 for l in range(2,N+1)),arb(0))
    lbound=sum((abs(lam[l]*alpha[l])*arb((l+2)*(l+1)*l*(l-1))/8 for l in range(2,N+1)),arb(0))
    pbound=sum((abs(z) for z in pc),arb(0))
    assert kbound<B and lbound<B and pbound<B
    K=combine(alpha,P2); L=combine([lam[l]*alpha[l] for l in range(N+1)],P2); PP=combine(pc,P)
    T=scale(plus(mul(K,PP),mul([acb(1),acb(0),acb(-1)],mul(conj(K),L))),-1/kap)
    weighted=mul([acb(1),acb(0),acb(-1)],T)
    vals={}
    for l in TARGETS:
        norm=arb(2*l*(l+1))/(2*l+1)
        finite=integral(mul(weighted,P1[l])).imag/norm
        error=arb(2*l+1)/3*error_q_sup
        vals[l]=finite+arb(0,error)
    qboth.append(vals)
    outrows.append({'radius':str(radius),'K_bound':str(kbound),'L_bound':str(lbound),'P_bound':str(pbound)})
rows=[]
for l in TARGETS:
    qa,qb=qboth[0][l],qboth[1][l]
    nl=tau[l].real*qa-qb
    sig=tau[l].imag
    assert sig>0
    forced=nl/sig
    rows.append({'degree':l,'q_a_infinite':str(qa),'q_b_infinite':str(qb),'n_l_infinite':str(nl),'sigma_l':str(sig),'tau_real':str(tau[l].real),'forced_C_l_infinite':str(forced),'n_excludes_zero':not nl.contains(0),'phase_normalized_n':str((-1)**(l//2)*nl*df(2*l-1)/b**l)})
    print(json.dumps(rows[-1]),flush=True)
bydegree={row['degree']:row for row in rows}
assert arb(bydegree[75]['q_a_infinite'])>0 and arb(bydegree[75]['q_b_infinite'])>0 and arb(bydegree[75]['tau_real'])>0
assert arb(bydegree[77]['phase_normalized_n'])>0 and arb(bydegree[79]['phase_normalized_n'])<0
assert abs(arb(bydegree[40]['forced_C_l_infinite']))>arb(10)**41
assert abs(arb(bydegree[60]['forced_C_l_infinite']))>arb(10)**70
assert abs(arb(bydegree[80]['forced_C_l_infinite']))>arb(10)**102
result={'status':'ACTUAL_INFINITE_COEFFICIENT_ENCLOSURES_CONDITIONAL_ON_COMPLETE_M33_INVERSE_PROOF','precision_bits':ctx.prec,'finite_cutoff':N,'roots':{'a':abox,'b':bbox},'error_bounds':{'finite_S_bound':str(M),'Q130':str(Q130),'eps_S':str(epsS),'eps_linear':str(eps_linear),'error_q_sup':str(error_q_sup)},'finite_function_bounds':outrows,'rows':rows,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Exact actual full q(K,L,P) and output transfer retained. Finite coefficient values do not establish nonrapid decrease, positive exponential type, second-order impossibility, or the original Goal.'}
(OUT/'actual_N_interval_evaluation_v3.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')

```


# Complete accompanying file: actual_N_interval_evaluation_v3.json

```text
{
  "status": "ACTUAL_INFINITE_COEFFICIENT_ENCLOSURES_CONDITIONAL_ON_COMPLETE_M33_INVERSE_PROOF",
  "precision_bits": 2048,
  "finite_cutoff": 129,
  "roots": {
    "a": {
      "left": "11817972204952241782876685410858002878317521249020695146103076510835084860037062189344866201504995748852549495118435772412294215766265880912061591132722375936705156145390341088854361083985957664946777728444265838943/2630067950774186753620494941440064332775169901411586929749140451534366077148540411056833268138794225613491484428089108856509716125091901931563907385325940424977611835564222299095831878942161358635646625867890688000",
      "right": "23635944409904483565753370821716005756635042498041390292206153021670169720074124378689732403009991497705098990236871544824588431532531761824123182265444751873410312290780682177708722167971915329893555456888531677887/5260135901548373507240989882880128665550339802823173859498280903068732154297080822113666536277588451226982968856178217713019432250183803863127814770651880849955223671128444598191663757884322717271293251735781376000",
      "bisections": 700
    },
    "b": {
      "left": "507948431699731934989360175194327168896991841789072797019575848733815718166438340586216317573115106539280070953262078148406367259352824880301605303992443989830816176203623905239677324692674590333997682674882700351/65751698769354668840512373536001608319379247535289673243728511288359151928713510276420831703469855640337287110702227721412742903127297548289097684633148510624440295889105557477395796973554033965891165646697267200",
      "right": "40635874535978554799148814015546173511759347343125823761566067898705257453315067246897305405849208523142405676260966251872509380748225990424128424319395519186465294096289912419174185975413967226719814613990616028081/5260135901548373507240989882880128665550339802823173859498280903068732154297080822113666536277588451226982968856178217713019432250183803863127814770651880849955223671128444598191663757884322717271293251735781376000",
      "bisections": 700
    }
  },
  "error_bounds": {
    "finite_S_bound": "1000000.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "Q130": "[2.043003540239695797228095524569000287016107056119562573907255815780959996001289864011766038094944989552622656638901073243531536944843618022140931841687337675435878071818649383776008162713398199455835688550197155833171703416192579944904079395444211505258622078357407583161943962731447034693046086104969470584084566253513298810114355581334271524706709454763360988951429886253929787752865683989303656619495655178619840185322940119643320796919597270433973063678805409458849066626411983758702021591395492347770884880971406985903092381346681832802672525707495561322050603653918081339227892664050020687903460248606701656741e-99 +/- 2.95e-715]",
    "eps_S": "[4.086007080479391594456191049138000574032214112239125147814511631561919992002579728023532076189909979105245313277802146487063073889687236044281863683374675350871756143637298767552016325426796398911671377100394311666343406832385159889808158790888423010517244156714815166323887925462894069386092172209938941168169132507026597620228711162668543049413418909526721977902859772507859575505731367978607313238991310357239680370645880239286641593839194540867946127357610818917698133252823967517404043182790984695541769761942813971806184762693363665605345051414991122644101207307836162678455785328100041375806920497213403313482e-96 +/- 7.48e-712]",
    "eps_linear": "[2.017751025676150008604312647205931875568993669536227714794065149563317989880225943782492052199627893717297594888629421022922688330415907472335623049233583586260280803496143076122159933418294349750774529675510799224591403168087767801582348598022847029102216312081253029935295814244849098038956797477166420941803216088523909357504511820040454556307559062109266267837859129372766287586824676917346309839558011045003185927901425007393651589922485668311737765092211519153538266126221195489205070825244901834298770477494640218903145856719532842245542771202207014752231760146797925647435020656170154206502115178441855819393e-82 +/- 7.85e-698]",
    "error_q_sup": "[2.017751025676150008604312647205931875568993669536227714794065149563317989880225943782492052199627893717297594888629421022922688330415907472335623049233583586260280803496143076122159933418294349750774529675510799224591403168087767801582348598022847029102216312081253029935295814244849098038956797477166420941803216088523909357504511820040454556307559062109266267837859129372766287586824676917346309839558011045003185927901425007393651589922485668311737765092211519153538266126221195489205070825244901834298770477494640218903145856719532842245542771202207014752231760146797925647435020656170154206502115178441855819393e-75 +/- 8.43e-691]"
  },
  "finite_function_bounds": [
    {
      "radius": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691521769219861014280085689509738371692267865232281587533364363425577692477721831528335612619062174324320955254458428 +/- 3.16e-214]",
      "K_bound": "[30684.2468350613106376320369711930513559397217084884632356319880825435113478183726542372890472519682518817488111425725950616140843229515542544871537568955190880619874886989245582270501234725617851242799066206481 +/- 5.50e-206]",
      "L_bound": "[90177.542959892999193824469608166916076350374391411123054172144895441318385925452901736920334918998166359396257201274833777039260388008922578930202188547945390110468708375482194195560855691420489463753380208337 +/- 1.31e-205]",
      "P_bound": "[3983.1308591363834635454126155388379530453607739099407924016068588078017557096686301183747304394929164810607508149395292752625109084300830832560068552647359234337260510874844838543204836774400522664191672967522 +/- 6.02e-206]"
    },
    {
      "radius": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695786972777713469883904422993011687088415610438018641385353417483985825518674472833961627469493205472780231482520378512 +/- 4.97e-214]",
      "K_bound": "[122.90569123437184766140318882732349978947459092781976217972187055146870237118643282821899700895660369271706268974592012786668059991413067919782243675131787885290169571735029670365385921035065548547437388092686 +/- 4.99e-207]",
      "L_bound": "[105.95644731762031949023076784063822212824086796262945063714836063575091775508834054042274519507711008275541708896665685821017507616221609697150562256969487472748824547427106990499778796004908370464559499225143 +/- 3.14e-207]",
      "P_bound": "[12.52475987561872740249021591788599972771008122098840153900411606593189510130013647352969756253592683550066056216765459039411545399362946892484649517655548152573081294387298358022304240898493833793364969451749 +/- 4.08e-207]"
    }
  ],
  "rows": [
    {
      "degree": 2,
      "q_a_infinite": "[-303.74275010361715530867580454615376941383055150027576289900333531036877414422 +/- 8.32e-75]",
      "q_b_infinite": "[-0.31012187732079452419723674594923122261835329270420525256308626679820045634 +/- 5.16e-75]",
      "n_l_infinite": "[164.9442790636833979592620675932299714906110125356846486467156080683552163692 +/- 3.94e-74]",
      "sigma_l": "[0.1023357228815251337794392908950055828912437712027642379503862866747394311751771416873816541696414317133518625650250742591948965480966928147009975921225602839479216557383473049513301000055211419253557440512436493 +/- 5.68e-212]",
      "tau_real": "[-0.5420183926371911739951592944381200744426659291876131333103253497240279412858212924134764718470509617582036621237117931870248967006648252472776999513982076413465247233179831685048080759968861339741507761116675632 +/- 6.45e-212]",
      "forced_C_l_infinite": "[1611.795709447820865163246886853465960002645943082491098063906720354296326819 +/- 3.97e-73]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[-8.291502190709238822745062003676653708872309215914906573113354822306839895149 +/- 2.98e-76]"
    },
    {
      "degree": 12,
      "q_a_infinite": "[-54.4695944993353349194620415860917422531388432962377059590263579146998222710 +/- 2.71e-74]",
      "q_b_infinite": "[-0.2327981605823183472018624940831162868641733390605393698504685900396712835 +/- 6.00e-74]",
      "n_l_infinite": "[0.1098867400685463540130488403630663748185660756476729323532510486475929207 +/- 5.56e-74]",
      "sigma_l": "[1.11003244504386097127321145589437579466158449090289818231513699762199973850371872463915588979672194089416661260639395555154470299399772102978120668948219399329265573842847406390662794099579204359945796342847966561e-6 +/- 8.75e-219]",
      "tau_real": "[0.0022565143295728375482474766913232865039328235397718516352377680338751624622724380469387439119061747139224329635132150284506995278070057155466860407448199254962976195507012279363302665417333176227141752507704895373 +/- 3.64e-215]",
      "forced_C_l_infinite": "[98994.1695480841315285022123630339530435350157475465147980910357076165169 +/- 4.86e-68]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[0.769134506631515657528229713262490102133385071529783957839168645808072937 +/- 4.57e-73]"
    },
    {
      "degree": 20,
      "q_a_infinite": "[-5.5395709704451943408681354229354146216042974687030720729946582984623374961 +/- 7.35e-74]",
      "q_b_infinite": "[0.0008343632960471197867596058269334059716830150301782676967792575093381009 +/- 4.21e-74]",
      "n_l_infinite": "[-0.0009409697202859173379788644447418716535840779936953492972209374786025913 +/- 6.14e-74]",
      "sigma_l": "[2.6319834427916518932645885736192285076444596823019440685093445993056854505258515648276787700628183668550161550466471270688359220114954554622400187461212672963689944116285783869510640318417616806599721363190854778e-18 +/- 2.76e-230]",
      "tau_real": "[1.924452720392351911963842671739444020895179138698990691015186920528469243961978233888862953055919021795212827878041440544840468362895251311359778225402718152142120516070344952935899274514853926641790421640764764e-5 +/- 2.30e-216]",
      "forced_C_l_infinite": "[-357513540924050.7928843621758180350778674288190198353055130186255210493 +/- 1.35e-56]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[-525.1015096486895829788988326673721804273674036730304662648248904653620 +/- 3.03e-68]"
    },
    {
      "degree": 40,
      "q_a_infinite": "[4.6081924189861702365951346123400150331461207548981131556141803767e-8 +/- 2.96e-73]",
      "q_b_infinite": "[-1.47954672616846676433141631920694802212496457341417170816e-17 +/- 5.79e-74]",
      "n_l_infinite": "[2.80998247610780171521535655912793278346410901957065808171e-17 +/- 9.25e-74]",
      "sigma_l": "[2.2257530083325026970115911681099977573067477794497952490777585846543265271837092771455021483731203525896894891428269914645006725664037214626390015733203609687701272234379350337093663628910883578878911074990546164e-58 +/- 2.69e-270]",
      "tau_real": "[2.887109801356859867338806903788416222256823652919997740823980715961131234388516221743373795572158372496258766277814545552892832874294967598935227732348990030735127840277789621489255333183695130995071149346247050e-10 +/- 3.25e-221]",
      "forced_C_l_infinite": "[126248620830259780828960933201998829598562.196873257307583 +/- 7.06e-16]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[6824653.4048567971818162485443369949219596387046051883316 +/- 4.06e-50]"
    },
    {
      "degree": 41,
      "q_a_infinite": "[1.0547311938166487136782957694994868713102533239035747218100856760e-8 +/- 1.12e-73]",
      "q_b_infinite": "[-2.8544082731318327612713776396331568291979359935911323810e-18 +/- 7.09e-74]",
      "n_l_infinite": "[4.6144995185099063450134832764655899604170060201104497620e-18 +/- 8.47e-74]",
      "sigma_l": "[1.1627848691728857867469658436136550838017741834465217956101304436765212562871796327217967096193118751139604785516616711704522162505834284166613963108915572605231987416980329069913443299495532935486384731747082624e-60 +/- 1.62e-272]",
      "tau_real": "[1.668758121212865665776710671244360849934676135657686038505126117058871856452383765184028319690915767687950222965227763402697208697249089376502297457880094227239721565405040455688198719745516272273286986364340362e-10 +/- 3.17e-221]",
      "forced_C_l_infinite": "[3968489478016944267107992488599875516766837.7186422664408 +/- 9.53e-14]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[11750976.741840593405182408563551939964946735589932628959 +/- 2.16e-49]"
    },
    {
      "degree": 42,
      "q_a_infinite": "[-2.608679304742261185475604949204535865938131697975852033232147596e-9 +/- 4.09e-73]",
      "q_b_infinite": "[2.762904941208412297835252938003053405841239107810918281e-19 +/- 8.50e-74]",
      "n_l_infinite": "[-5.279877257650290652530038981430677316551811452883680486e-19 +/- 5.89e-74]",
      "sigma_l": "[5.7855964401718716826981512287770812930908024703005846395891534531982286187288295950488390832712163624946222461139723946934567925645569538491750192716166057204236756835012354172159761665505141023466519199517302737e-63 +/- 8.67e-275]",
      "tau_real": "[9.64845434188222869005254683432090320201141312747381684830994182162226380156359800975397647778628717251923603584915558752469549220906200295397669582388304018845356202328892282835044769043938826399804125046637392e-11 +/- 1.92e-221]",
      "forced_C_l_infinite": "[-91258996583132616133336127048932817740150628.1174574813 +/- 5.56e-11]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[14445701.43577616226231018168197393121774310627887252830 +/- 3.86e-48]"
    },
    {
      "degree": 43,
      "q_a_infinite": "[-4.81549652001432960059231405045618714474982543807941120734240344e-10 +/- 4.15e-73]",
      "q_b_infinite": "[4.22965756554302263561715117865688033718335588169452471e-20 +/- 8.17e-74]",
      "n_l_infinite": "[-6.91678163881727108857773428807436230109581441120410615e-20 +/- 6.75e-74]",
      "sigma_l": "[2.7449383259512487220628698234308966027460299321639978813036267589486681164703867346124757785755903470350602283021321610384538457795311967184076398911177277364658016804675359429578493700654012104244899142072985064e-65 +/- 3.05e-277]",
      "tau_real": "[5.580159931807514433951204475990326857949777575380005788595671831757070630602890567214460886062846159304726513790419988142186981627113338425118396602428534275298640583596105759104189910512579501575712518448905519e-11 +/- 5.89e-222]",
      "forced_C_l_infinite": "[-2519831346819162044415714249741056672642865768.20078115 +/- 2.15e-9]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[20822129.9777763823285324319759306886591353474734951083 +/- 4.10e-47]"
    },
    {
      "degree": 44,
      "q_a_infinite": "[1.277522079311677996611638744379739777694116779503318470632189801e-10 +/- 8.16e-74]",
      "q_b_infinite": "[-4.4575337923578200444780732238241351093101558761885242e-21 +/- 8.53e-74]",
      "n_l_infinite": "[8.5815438219267485368663023095886672061914177351649008e-21 +/- 6.30e-74]",
      "sigma_l": "[1.2431911014757145445731680649403931554957258780897400464277718685705938073418088924230662537432693616875467887916034232179130469558350760179123644012623263557623410695141766046916884145859393421286515563253530576e-67 +/- 3.86e-279]",
      "tau_real": "[3.228132097561024420794125346572736434957343133575782560828416429775742288649043090751273430098163694060234550529922932075373725959646419442337635404144773046762677468361145373596387198227876859438600785311288357e-11 +/- 3.90e-222]",
      "forced_C_l_infinite": "[69028356233728938444436511740832471303123612637.783154 +/- 9.07e-7]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[29093308.960465127479027763901484555693582336648794379 +/- 7.02e-46]"
    },
    {
      "degree": 45,
      "q_a_infinite": "[1.92933399928042680672442516930139024246911666674447373764187095e-11 +/- 9.01e-74]",
      "q_b_infinite": "[-5.533725940238984117058922122525687470310947890725315e-22 +/- 8.20e-74]",
      "n_l_infinite": "[9.137612710085092466760968947103335231925967014820670e-22 +/- 6.74e-74]",
      "sigma_l": "[5.3805507425196753517467207314949510545303648401868596049804392593726955869398588154497306817343741903799694232198152866473276417681762350745966803479131284481557599053460903469707772037847965896412216251789220266e-70 +/- 8.54e-282]",
      "tau_real": "[1.867943430836874470199286097661982504006577014067516239455275354046382196980294231234023249818083151200141950961868128755878098933249547781591884219215375691869057322986835057099182889880479075514529859525432191e-11 +/- 4.23e-222]",
      "forced_C_l_infinite": "[1698267175119328123821812724425579704876824645955.167 +/- 5.87e-4]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[35689281.27470058516577292786294977788523613303598791 +/- 4.10e-45]"
    },
    {
      "degree": 46,
      "q_a_infinite": "[-5.4743222436548418086631521650931146902220614277494284145190374e-12 +/- 7.45e-74]",
      "q_b_infinite": "[6.29444435810294040642549058826189010310026456935737e-23 +/- 6.77e-74]",
      "n_l_infinite": "[-1.22128810973164950863001341638724212532000155579102e-22 +/- 2.94e-73]",
      "sigma_l": "[2.2276187453036340495395143231247457381264808328896143006592170349459680822371688081774843469535169803526670363561436143087030263018898122201387850820325820520149944319099854466023486990945847031836598436360343748e-72 +/- 6.34e-284]",
      "tau_real": "[1.081126845624310030389954137404144747771941579306968099807529705117571639730727917773176917991814780760845375391203256648091722977071853839987319390361109626588339283777519136673509903661691144568717248387121630e-11 +/- 1.33e-222]",
      "forced_C_l_infinite": "[-54824826389453939889103694838613465937920393787831.1 +/- 0.0779]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[56189081.1714249732333831948397799485112183358608963 +/- 4.44e-44]"
    },
    {
      "degree": 47,
      "q_a_infinite": "[-6.82908016327991162769315956072912480763835787869346253927099e-13 +/- 1.16e-73]",
      "q_b_infinite": "[6.435335508683461024903575325801839440422847522113e-24 +/- 2.34e-73]",
      "n_l_infinite": "[-1.0709445407488699575345385036295834865834714107193e-23 +/- 2.00e-73]",
      "sigma_l": "[8.830850157321761904009932850885289372185877766116966334696537020741783178932451216166629039076001985606575251886236807624087673642884182194909512178047671539817405993762988399489180723252713894498698233198116694e-75 +/- 4.28e-286]",
      "tau_real": "[6.258690477507066461658024629272721115457035144272723892431777840301636750517029972943009988216132016974923648364062940622238477886077732724847269133171357669649387642360996056548427476470555723822120448174496129e-12 +/- 6.03e-223]",
      "forced_C_l_infinite": "[-1.21273096210440987011833773479343266262629426037003e+51 +/- 7.85]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[59315894.678898414209882455970968640173981403182430 +/- 6.47e-43]"
    },
    {
      "degree": 48,
      "q_a_infinite": "[2.071653339658775891057139377967540509858421987762835377228465e-13 +/- 6.99e-74]",
      "q_b_infinite": "[-7.85824564374688140242396339877496076786421060285e-25 +/- 2.13e-73]",
      "n_l_infinite": "[1.5365743635027576291700621473551651638112245693325e-24 +/- 9.41e-74]",
      "sigma_l": "[3.3551787240905698896170744605827004810054104250911255108245047746491465404269644075389287436394197479592781977907130462735195699167933349017593823095977597526072772564021453415609902002981523238709284804792983078e-77 +/- 5.79e-289]",
      "tau_real": "[3.623916148305614899771737420184266039433852352926548475321918690842857230532966953121963473623164235000303675667492411039425413331489480391405446464902477232235900337465303974657505508917198250310271158382682389e-12 +/- 8.13e-223]",
      "forced_C_l_infinite": "[4.579709427906110111091921031601536815025070024094e+52 +/- 3.43e+3]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[104657087.94240788524668443888950898572325155701039 +/- 8.07e-42]"
    },
    {
      "degree": 49,
      "q_a_infinite": "[2.1474886096947106197733567923607666136116494839652905369029e-14 +/- 5.33e-73]",
      "q_b_infinite": "[-6.6904700751800373274521861069395086807025928071e-26 +/- 3.13e-73]",
      "n_l_infinite": "[1.119745372212341354623507438350528950074474889903e-25 +/- 7.65e-74]",
      "sigma_l": "[1.2228330843065592458733606618116153251305241813932712231926017193826895920765222392104730336408907335691827437105863115046509459619634051311147243277837191322501350654125818060111579495498066013155111810018613623e-79 +/- 1.88e-291]",
      "tau_real": "[2.098722957875941446720996513630235244765080270111055511758363915895394711230660559519998887368869184563313692038891715147413972019862846701939068148068569227169699879118380991295992086906246949897432570938554344e-12 +/- 6.76e-223]",
      "forced_C_l_infinite": "[9.15697642288868409415244090637556649147271018116e+53 +/- 8.09e+5]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[95762048.5346036402920438412548058263578545911975 +/- 6.42e-41]"
    },
    {
      "degree": 50,
      "q_a_infinite": "[-6.9772995942956364738300269566331960789326044491247455304463e-15 +/- 7.66e-74]",
      "q_b_infinite": "[8.7446674432357794304503784534015909949130539693e-27 +/- 7.22e-74]",
      "n_l_infinite": "[-1.7226636539753876907752791260649233072937002504e-26 +/- 1.33e-73]",
      "sigma_l": "[4.2788587303882535568432560725249426489568193806696084471261976715291197588615033988821358333801956770314612998796724835683162503578862306245654633451731463267400988146998931636461847970164476049635372749549771158e-82 +/- 6.94e-294]",
      "tau_real": "[1.215652127572767426289023667043123054208643176792584582099995350902762136463348487800183488725468148137310175038800724366597806737847265395889251474001453923908993026380951450531180913124509026415235195776851971e-12 +/- 4.11e-223]",
      "forced_C_l_infinite": "[-4.0259886164063127430296304848136338577331492291e+55 +/- 2.78e+8]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[188797913.78403903347806670432468082234955856043 +/- 1.34e-39]"
    },
    {
      "degree": 51,
      "q_a_infinite": "[-6.02750161626095977368102961746804928815408848679526767713e-16 +/- 2.09e-73]",
      "q_b_infinite": "[6.249152626614063746187661193452161639878779130e-28 +/- 8.86e-74]",
      "n_l_infinite": "[-1.0494110765446742900261893956367455008251664291e-27 +/- 8.49e-74]",
      "sigma_l": "[1.4386455177391480392358345131325214949668568889357148129306248331431160950219861461430824815343938422951330500453131403428992820826430492802213864256632095879380642357033558463383860895330962063333054785876619893e-84 +/- 3.19e-296]",
      "tau_real": "[7.042649523943146017873969039209652635275140607304033037395202673891276250468437427102896887391691924666089446072080649954817700449476079553905554623210874873792654195352550549892756746846543892140841927020269462e-13 +/- 8.35e-224]",
      "forced_C_l_infinite": "[-7.294438161485664460505679573450776699250667636e+56 +/- 5.42e+10]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[150366493.4074437335454469485748555990394105953 +/- 3.50e-38]"
    },
    {
      "degree": 52,
      "q_a_infinite": "[2.105367700700781766108723085547407517079127194787271514969e-16 +/- 8.77e-74]",
      "q_b_infinite": "[-8.73335968494540257202838286741854114811448364e-29 +/- 7.98e-74]",
      "n_l_infinite": "[1.732466310854258261990038153939276938998421502e-28 +/- 7.38e-74]",
      "sigma_l": "[4.6514293365258604034510966468083789284303981602435264013105168603777203047602892458120861024569898753779554335725585884509106005462288644576215194059900005152098170078578166465897008903173576817546311309498266714e-87 +/- 4.27e-299]",
      "tau_real": "[4.080666489154138433254143227674278532024067488739442062769794254972706220769769350701315137473774893513835110637209943167784188645106605216384756199675042733531353411695203197496433631085906300127183118007051088e-13 +/- 4.79e-224]",
      "forced_C_l_infinite": "[3.72458912199283783369071093836017200810416730e+58 +/- 1.99e+13]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[330974705.952456950055855236324555656984951045 +/- 2.30e-37]"
    },
    {
      "degree": 53,
      "q_a_infinite": "[1.5158280307471179801484602962792650513506612813705484261e-17 +/- 3.97e-73]",
      "q_b_infinite": "[-5.266551975936757017068816721307444242202615e-30 +/- 4.38e-73]",
      "n_l_infinite": "[8.8511491718508266862572532576332269709458115e-30 +/- 8.13e-74]",
      "sigma_l": "[1.4472855945006713604893944994445042921107773960351525989562346812519122994277536117760790358361976148884541207207460633447263861149309884029803153741245032787987922431635896597539508058417225896599386094436102742e-89 +/- 4.28e-301]",
      "tau_real": "[2.364778275110337747738469407878687792385150962868306146044242051994582086864244386991910766190612017991507734926597022281096415424149327844026845216096064243521906538465161742321434740242588197527543050876402531e-13 +/- 6.11e-224]",
      "forced_C_l_infinite": "[6.1156894019280040958269830406916533298577148e+59 +/- 5.13e+15]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[229829789.90849739740630207648212147285908526 +/- 5.70e-36]"
    },
    {
      "degree": 54,
      "q_a_infinite": "[-5.724909797891642249479072893926595132113920339636932003e-18 +/- 2.95e-73]",
      "q_b_infinite": "[7.87396437001235499394541037641900424044986e-31 +/- 3.06e-73]",
      "n_l_infinite": "[-1.5720519667788950120569559620841785345496715e-30 +/- 7.87e-74]",
      "sigma_l": "[4.3368369682311800700996092362206049425073029161025483879701459321839500501634005548431548513794306873518971467361410950745154027126766876401680590484444797060545823327165102506788108803902601767017434220205847971e-92 +/- 4.63e-304]",
      "tau_real": "[1.370598939509284150397323608314491348068453642620757269006770525253519245911393529574533508896399911748528659596425426238479129048364092197425949590806801826637069779303949695261970719321123726411898438147820460e-13 +/- 1.64e-224]",
      "forced_C_l_infinite": "[-3.624881401571503525343378704118914636572006e+61 +/- 3.58e+18]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[565385530.7340258032330566543752695287110368 +/- 5.07e-35]"
    },
    {
      "degree": 55,
      "q_a_infinite": "[-3.42599446880818307387823120842226864051711438364890448e-19 +/- 5.21e-73]",
      "q_b_infinite": "[4.0196354918400200434968129618726694852022e-32 +/- 5.48e-73]",
      "n_l_infinite": "[-6.7415486516650814324881214792055646323210e-32 +/- 4.99e-73]",
      "sigma_l": "[1.2524114689845955048234567713812258643859299275291363025462629557517857771707182805842893201013132987626948395802744224402977313032448645058100601999190714332315559580017417210153570866558978028245275258481075308e-94 +/- 1.27e-306]",
      "tau_real": "[7.944884863669806841960081293359724748335965488264030917937738228100987467519056390852631782324142072039609884527049501477795717374842688997045190032144912455052929290007741247863433198119674100866236010330923610e-14 +/- 9.19e-225]",
      "forced_C_l_infinite": "[-5.38285445208423078400544993416418099492396e+62 +/- 8.65e+20]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[342098615.552629208158787769418083452088901 +/- 3.84e-34]"
    },
    {
      "degree": 56,
      "q_a_infinite": "[1.41013005573827255897028891502384820922831977434026748e-19 +/- 2.18e-73]",
      "q_b_infinite": "[-6.4419477482216364742759879386238698374469e-33 +/- 8.02e-74]",
      "n_l_infinite": "[1.2936932064833811392827986646329669796721e-32 +/- 5.05e-73]",
      "sigma_l": "[3.4879393577262252381020927635748479050513367930324937192971704635163086447102712375430353035564857789642734723633005862350121602594895151198522052357202057236017817619779192201663098803577595594197601861987201446e-97 +/- 4.93e-309]",
      "tau_real": "[4.605947011895814554210122085828273387590335414131365116479391516179928230654796960043439865367335764248064203229504887264242184962398073529380412470011790208454479783263948436400660194167962532951550252596525669e-14 +/- 6.22e-225]",
      "forced_C_l_infinite": "[3.7090473021490114263740899158185107129886e+64 +/- 5.39e+23]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[943264030.8740167307838065437504928918321 +/- 4.03e-32]"
    },
    {
      "degree": 57,
      "q_a_infinite": "[6.973953908737152100740330429024876263222890826093751e-21 +/- 3.20e-73]",
      "q_b_infinite": "[-2.787342799336294558258494810644456326668e-34 +/- 7.74e-74]",
      "n_l_infinite": "[4.649775293790100150870937965379597681235e-34 +/- 9.12e-74]",
      "sigma_l": "[9.373916257873442494478955303714199103248204560483979296665825872531417173456900216622918350389821813622436698385310879769575724714035324696828124332351972936817923601465193173607899526911815010917316710191487920e-100 +/- 5.49e-311]",
      "tau_real": "[2.670554636331194256268529176259316861772366165579116455628564038698771861256040525098055526806760974229292365164361279481961420624006444384114524882264107720852801970025531609090893457802381561618123158324779303e-14 +/- 6.40e-225]",
      "forced_C_l_infinite": "[4.96033372378872055540652290442278776205e+65 +/- 4.94e+26]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[495906430.034637437363453266392081223126 +/- 2.47e-31]"
    },
    {
      "degree": 58,
      "q_a_infinite": "[-3.1609852002712314618655577717322630611594417576650439e-21 +/- 8.03e-74]",
      "q_b_infinite": "[4.80443654571207608615204836621528705983e-35 +/- 9.69e-74]",
      "n_l_infinite": "[-9.6994619958054302077249265187652243941e-35 +/- 5.39e-73]",
      "sigma_l": "[2.4326284073054974345951736033289750737639280109650719588210886885870037067521937224094824773676836694757627216480354730759234168706659891910941544842425705793732106089109076861680503642628575042067000996688950382e-102 +/- 2.67e-314]",
      "tau_real": "[1.548575883769823288260963987762095084475148873728432332418309713436599578555431658285058075637848105221267867315331403637695403604724893880258504569071559601573844741025166001946509976722253641545758728288579535e-14 +/- 3.48e-225]",
      "forced_C_l_infinite": "[-3.98723535689902022716332787096588764334e+67 +/- 5.95e+28]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[1539928703.29816448816508925324786435333 +/- 3.92e-30]"
    },
    {
      "degree": 59,
      "q_a_infinite": "[-1.279917197682801126171376155418399206116490253594053e-22 +/- 8.77e-74]",
      "q_b_infinite": "[1.760783971028575723797233245853442975e-36 +/- 3.31e-73]",
      "n_l_infinite": "[-2.910237361776422416954450514338874692e-36 +/- 9.24e-74]",
      "sigma_l": "[6.0995229841227381257711082984266177005521840521889526691532771910669383232682758622731313741070048749452707805462968382434662815929937329602397037777723331049575383780404697061016877942573805131678639610317633405e-105 +/- 9.26e-317]",
      "tau_real": "[8.98068556957317349872015440589465648638680075086442144123755326439007403384082270829847717037291402949762764056991096398095818545949215574088595945616940640311978069673434665123014750298213902381842225632526269e-15 +/- 2.46e-225]",
      "forced_C_l_infinite": "[-4.771254029785390409859434115351578998e+68 +/- 6.07e+31]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[699768833.7012266905382751974319666983 +/- 3.03e-29]"
    },
    {
      "degree": 60,
      "q_a_infinite": "[6.4757947699599517269985665300343656800610222144777e-23 +/- 4.43e-73]",
      "q_b_infinite": "[-3.279890054852809687623490111789951888e-37 +/- 8.35e-74]",
      "n_l_infinite": "[6.652943296817493741424358862021726850e-37 +/- 8.90e-74]",
      "sigma_l": "[1.4785472641156846486434478921537231637157219718770350722963042660339967141194263221118202933130541262953754790570603753049179906226849340331861289620260081105803101327166380672423313142219541649173880584995139606e-107 +/- 3.63e-319]",
      "tau_real": "[5.208709296365709308896867011876467048013047053309260728975274325419015574895589232965686295141780752356881098987761736173783234197645637617906113237074712456668311496451670987233187778084856464397444150976587602e-15 +/- 8.94e-226]",
      "forced_C_l_infinite": "[4.499648714846192066558404775933854487e+70 +/- 6.24e+33]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2464190741.163513606875749412843389827 +/- 3.89e-28]"
    },
    {
      "degree": 61,
      "q_a_infinite": "[2.116867041589200116743839785705310471385937010990e-24 +/- 4.16e-73]",
      "q_b_infinite": "[-1.01548304258223832752885603940009547e-38 +/- 8.95e-74]",
      "n_l_infinite": "[1.6550496332541630005013965569840793e-38 +/- 1.53e-73]",
      "sigma_l": "[3.4668824131236153473549410282259451353017313945951076987363304856568232163156802174127828605144854290382090192756372694140439866070554422278166268136685919405664732144428572748490959246007262671585708174682296395e-110 +/- 5.64e-322]",
      "tau_real": "[3.021288432889868604813277849217722129580877172820224311100339184699248794523873127534278993594327924179862906516780827686784785318343136293061667228989009431533098013865942239169640424072557022559946100755227482e-15 +/- 4.96e-226]",
      "forced_C_l_infinite": "[4.7738845338079554329940622772915962e+71 +/- 5.03e+36]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[960161407.77709572351696841324869040 +/- 8.55e-27]"
    },
    {
      "degree": 62,
      "q_a_infinite": "[-1.217154723023393076970930346140712909869137748121e-24 +/- 2.53e-73]",
      "q_b_infinite": "[2.057276398379296865949214080870933e-39 +/- 2.31e-73]",
      "n_l_infinite": "[-4.190515031408533852488252346809227e-39 +/- 2.65e-73]",
      "sigma_l": "[7.867645537013698007006702634543118915282624767519744759999599895031749815672524729639732544978759134469437038037439175947298749309832193058489244687601086235476008967598522772562873367024472643166140885169273785e-113 +/- 2.34e-324]",
      "tau_real": "[1.752643762273958046421303347948749782341577827865309766448858004031961209377739264825055642246270134808184993265066831170888098208421953733836462402931714583150536493348048439111146599645602804107464124427177530e-15 +/- 3.15e-226]",
      "forced_C_l_infinite": "[-5.326263126235243271262769807076041e+73 +/- 3.62e+39]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[3870731903.9689161160236308287590439 +/- 8.22e-26]"
    },
    {
      "degree": 63,
      "q_a_infinite": "[-3.1463475258335125047711756493813760484348303016e-26 +/- 4.13e-73]",
      "q_b_infinite": "[5.35512707580087729097368413038748e-41 +/- 8.77e-74]",
      "n_l_infinite": "[-8.5543115889299757508518803782977e-41 +/- 3.20e-73]",
      "sigma_l": "[1.7289472298721910112270719900069619725622560407423751686077333715324657235415387669497537775018878150130883123756636752703736899803132340571762402119098158160403275391910228542552454257792880273080839393866043659e-115 +/- 3.68e-327]",
      "tau_real": "[1.016793118643684689828852724953810800689490464736453207952102214391077312663156700505210613870236816208622856504132249900990464324892531626166542202799373954606961982903489979462934900513859672926384707605080771e-15 +/- 3.56e-226]",
      "forced_C_l_infinite": "[-4.94769964122174870470084318395802e+74 +/- 6.38e+41]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[1278521753.06168618021216800320109 +/- 3.84e-24]"
    },
    {
      "degree": 64,
      "q_a_infinite": "[2.1062874888170595545036179257851338018448666696e-26 +/- 3.40e-73]",
      "q_b_infinite": "[-1.1896750367420085917956655445194e-41 +/- 5.32e-73]",
      "n_l_infinite": "[2.4322565465303363914158828450906e-41 +/- 1.02e-73]",
      "sigma_l": "[3.6810535870355541630279932690301815541141780727916548767711138175045062649557474734737824145518485281862881115152941821733695922871374450670384050290368443293160136037404543624231986514166575260384245342513730282e-118 +/- 4.82e-330]",
      "tau_real": "[5.89939178001855156848271117764678276467525189571668581577086394312472196254870498044994023954877475771862059145336546616431997551075982406321955431133128945487414532985899998168703763734965545565094780630489981e-16 +/- 1.31e-226]",
      "forced_C_l_infinite": "[6.6075010564817511700051864821143e+76 +/- 6.47e+44]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[5976177832.9935007838931359369014 +/- 5.77e-23]"
    },
    {
      "degree": 65,
      "q_a_infinite": "[4.17430142401236356932772797166578218280320592e-28 +/- 5.39e-73]",
      "q_b_infinite": "[-2.58439739101856774157076079853e-43 +/- 4.37e-73]",
      "n_l_infinite": "[4.01329036649967981206167510319e-43 +/- 3.73e-73]",
      "sigma_l": "[7.5968083608876399757914623451194443427927242627826204595750168155534730647827215525651717913496584469216233557995016774442499102868146043824399449085287213577719422839318400245104373677120020947411448167557610773e-121 +/- 9.80e-333]",
      "tau_real": "[3.423070905377148281962875357043687132896460024927161044733208010890313816927473423150890312639987911701508840351441614276333907552322313456474023342476176936054135872082636095945030908693002755964930058240449087e-16 +/- 4.62e-227]",
      "forced_C_l_infinite": "[5.28286377100442178994400651173e+77 +/- 1.90e+47]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[1646613903.867042758770899909420 +/- 3.77e-22]"
    },
    {
      "degree": 66,
      "q_a_infinite": "[-3.36686305778979458059357830350476486842058372e-28 +/- 3.01e-73]",
      "q_b_infinite": "[6.3625750649688574048648113738e-44 +/- 4.23e-73]",
      "n_l_infinite": "[-1.30503622781037194554684492886e-43 +/- 5.48e-73]",
      "sigma_l": "[1.5204332197708462738172854763514439623254565528673197631993447332855929882708785578378008563440821888534947260073322102143277373007287407660895344402391353164482707672636072939056145997038794397786083277763273361e-123 +/- 4.39e-335]",
      "tau_real": "[1.986355577385768672340904679229728859493230940309851879522053079661206252165151023002489457276129744033753742141778047479104927831787308785695164581670105684056260746270822939698185915719421625050751304379411564e-16 +/- 5.16e-227]",
      "forced_C_l_infinite": "[-8.58331829928750098393828845612e+79 +/- 8.02e+49]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[9079719104.98384109854414295501 +/- 7.39e-21]"
    },
    {
      "degree": 67,
      "q_a_infinite": "[-4.871734213679602902301938507068797382010005e-30 +/- 4.74e-73]",
      "q_b_infinite": "[1.141247992520851358207744988e-45 +/- 1.67e-73]",
      "n_l_infinite": "[-1.702829300881927710871156917e-45 +/- 3.36e-73]",
      "sigma_l": "[2.9524519499160568934761042737630332247344135775451270780020345209767795857264885286926361658969695455798897706180925347209071765479192446404955211421058329396828188998910728624983990401041937025896393751314585824e-126 +/- 3.55e-338]",
      "tau_real": "[1.152733880235465595184414810796730961815304384227119530550422616731391726231259930039995379885354242932328384182600794556390691610874713444695071838354493722746142152137811316924850965580710873818314772591366606e-16 +/- 5.59e-227]",
      "forced_C_l_infinite": "[-5.767508937547119005893934241e+80 +/- 7.61e+52]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2039670218.973114280246766435 +/- 5.65e-19]"
    },
    {
      "degree": 68,
      "q_a_infinite": "[4.986317686384738401363128133064676296545323e-30 +/- 2.73e-73]",
      "q_b_infinite": "[-3.15623392881920431662912036e-46 +/- 3.85e-73]",
      "n_l_infinite": "[6.49211563404562189846175338e-46 +/- 1.80e-73]",
      "sigma_l": "[5.5651096917396706961067841615434200167553098035447343534083911869778711689726027933723454672490762767326751710315928069409856179726259516004706485261472719294931694665996788518047661271565781016838650251070303169e-129 +/- 6.58e-341]",
      "tau_real": "[6.69007053909766646466884043137745671335865355268603339353830954348437096491639452236840915755912444721323184539706048822973231141826658502612838995185983136352594754826939456422392537601664484858754628994081325e-17 +/- 4.96e-227]",
      "forced_C_l_infinite": "[1.166574603854064598916190787e+83 +/- 1.80e+55]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[13589272562.72680703715523407 +/- 6.80e-18]"
    },
    {
      "degree": 69,
      "q_a_infinite": "[4.8387787420794478416825503443003783133419e-32 +/- 5.91e-73]",
      "q_b_infinite": "[-4.604229847104869456553955e-48 +/- 2.97e-73]",
      "n_l_infinite": "[6.483098274076814000363682e-48 +/- 2.24e-73]",
      "sigma_l": "[1.0186624925700300462614583724661915452421167286788228626748230741223799903373483642567026185929854663755831345792658340060290150505467405983437610917096992510581576732184799360271434995782792716818945654630501243e-131 +/- 2.76e-343]",
      "tau_real": "[3.882939326472504844534329906948191537573649451968758492372314614763071297515586210105428708223669518419439397544146754970333375669874071862753496436831666000508845325174923299784360395860098031804020895960737968e-17 +/- 8.20e-228]",
      "forced_C_l_infinite": "[6.364324122428724926913987e+83 +/- 5.58e+58]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2406581029.3177813946458722 +/- 7.34e-17]"
    },
    {
      "degree": 70,
      "q_a_infinite": "[-6.8611606465998716444907939257087392317191e-32 +/- 4.43e-73]",
      "q_b_infinite": "[1.456159073043576771587165e-48 +/- 2.27e-73]",
      "n_l_infinite": "[-3.002535203206521010548486e-48 +/- 2.53e-73]",
      "sigma_l": "[1.8114958686718698838991003384233251523657946492980968962732711853644426325542784847472518354496630571972791768952582615065347692238363766671493114879255343370725891857587427137804752360090509891592186738933794720e-134 +/- 3.23e-346]",
      "tau_real": "[2.253811286184166238948896793769665426689959795171729536899036866292357583680400011460719266822163718489831824945319649172212617467323747686381323736580621365454508582123791562108873855808042061061643629013780998e-17 +/- 3.72e-228]",
      "forced_C_l_infinite": "[-1.657489401512067814879821e+86 +/- 4.99e+61]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[20054329499.26275481931815 +/- 1.08e-15]"
    },
    {
      "degree": 71,
      "q_a_infinite": "[-3.73249249398592517640861784645639039400e-34 +/- 1.27e-73]",
      "q_b_infinite": "[1.6905980093450636518110e-50 +/- 2.04e-73]",
      "n_l_infinite": "[-2.1789121650038234131303e-50 +/- 2.04e-73]",
      "sigma_l": "[3.1309365818795074102551402507006899845648552359605272723109780487848712593414229784621341315382543360311062259258650379880043833640476653132039536879599089438128198009629493023937120791433110864357053158393452563e-137 +/- 6.50e-349]",
      "tau_real": "[1.308279002424167074389414674561458348356993152775553660813385944205076524256951686626511630609524064684442903860186618127695877485397471140135953315429568451378891309368387457957877509636065455634023493091839390e-17 +/- 4.29e-228]",
      "forced_C_l_infinite": "[-6.9592983058628997829326e+86 +/- 3.30e+63]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2656233370.8784243356120 +/- 6.05e-14]"
    },
    {
      "degree": 72,
      "q_a_infinite": "[8.79448671181056259691060238616336611472e-34 +/- 1.61e-73]",
      "q_b_infinite": "[-6.263868398351784163611e-51 +/- 2.97e-73]",
      "n_l_infinite": "[1.2942976491495084023863e-50 +/- 1.45e-73]",
      "sigma_l": "[5.2615711945835031652115447382258219801063216311967749536630385444804778652473759672308249785172321406466494832714910300349329156911984683247191024650463155254723709735671109012013275412071114904690091039307822920e-140 +/- 7.95e-352]",
      "tau_real": "[7.59465368703506775784161328713367636438024536646972759006728334576362941271347651149900110218183958605875081852569867737948312389563797842621764218961097685500646302981056041462133801567449341332180916341313056e-18 +/- 4.16e-228]",
      "forced_C_l_infinite": "[2.4599071290376462457011e+89 +/- 2.20e+66]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[29206805518.773165137073 +/- 3.91e-13]"
    },
    {
      "degree": 73,
      "q_a_infinite": "[1.415920236805005389041152505240322959e-36 +/- 3.09e-73]",
      "q_b_infinite": "[-5.6061575424616587167e-53 +/- 3.56e-73]",
      "n_l_infinite": "[6.2304356656775258654e-53 +/- 3.52e-73]",
      "sigma_l": "[8.600632486331298765705741662592238753563120834099768996134937770154076060803205943716629806466294994718161615173898394049162764394007072314818116464638062524187242988807155837634394074494706371157717470602175512e-143 +/- 4.07e-354]",
      "tau_real": "[4.40899216628570667091163634862492228352046201230940642404968477685454903289244167969850698174294572668286818727884969526511114881413160526652494943806363552037094845712362307378087146161517098796037193909705633e-18 +/- 4.01e-228]",
      "forced_C_l_infinite": "[7.2441598633348786289e+89 +/- 2.72e+69]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2638904469.21515708874 +/- 8.20e-12]"
    },
    {
      "degree": 74,
      "q_a_infinite": "[-1.0526280223550862111012471800452329749e-35 +/- 3.03e-73]",
      "q_b_infinite": "[2.5181933604381201258e-53 +/- 2.80e-73]",
      "n_l_infinite": "[-5.2126324974157457413e-53 +/- 2.11e-73]",
      "sigma_l": "[1.3679931592396381749968026242673306209834935559742990048464475041394184792121341820418367648161160798139970492231557400077438424752109910911514259972065113578143372912635524629998668396283587653972627646709583360e-145 +/- 3.12e-357]",
      "tau_real": "[2.559725828834815371725024622520760751640142738582525097633222744280046431886089632226727981143962992142926426734267394120698571730399837393207727370259866837393414784089775134336102405388585001224896838797293896e-18 +/- 3.21e-229]",
      "forced_C_l_infinite": "[-3.8104229266124736119e+92 +/- 5.45e+72]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[42011389784.175544067 +/- 3.51e-10]"
    },
    {
      "degree": 75,
      "q_a_infinite": "[1.9391142771955034310786661487747835e-38 +/- 4.60e-73]",
      "q_b_infinite": "[1.65288550891507026e-55 +/- 4.51e-73]",
      "n_l_infinite": "[-1.36469954446392238e-55 +/- 5.76e-73]",
      "sigma_l": "[2.1180510440567403367369220286092602510239614214225943897646670639466258325672583783343789373868807301984019589340503267551556782306031449246932730971803746953764438469734709572361045943606260447844509702224402137e-148 +/- 3.58e-360]",
      "tau_real": "[1.486173186594988300617140490229695956015718241003031207797845598449375196737760270155932394259517544037876471753210524046616886936033388067491169589962548592055129734188365721836951797601629805004519644540826300e-18 +/- 4.07e-229]",
      "forced_C_l_infinite": "[-6.44318534387202207e+92 +/- 7.83e+74]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2121390455.23562713 +/- 1.63e-9]"
    },
    {
      "degree": 76,
      "q_a_infinite": "[1.17917594671513839457253659123970130e-37 +/- 1.25e-73]",
      "q_b_infinite": "[-9.4820354231035024e-56 +/- 5.07e-73]",
      "n_l_infinite": "[1.96572828087800940e-55 +/- 5.49e-73]",
      "sigma_l": "[3.1933311068198881314525954258836409110560793336015136393086721397173168630836571765537880900522949135341543852548466682701179844006667494173679282591049622183130188594539182839269451590322589822237208245667258613e-151 +/- 5.65e-363]",
      "tau_real": "[8.62911715085611033854745951323289910907320363646791226936489596707411375830767332893121509219128653897172136062182041829915005023877884735732534228868989982520230665841091734582859665237037582992816615275182201e-19 +/- 3.28e-229]",
      "forced_C_l_infinite": "[6.15572959747227803e+95 +/- 3.62e+77]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[59727089366.2126346 +/- 6.58e-8]"
    },
    {
      "degree": 77,
      "q_a_infinite": "[-5.85318878245358441983192986997018e-40 +/- 4.88e-73]",
      "q_b_infinite": "[-4.18622485670215e-58 +/- 1.82e-73]",
      "n_l_infinite": "[1.25346850134324e-58 +/- 4.79e-73]",
      "sigma_l": "[4.6898447167291217127362823453795802876838732772186175878655400638314724298994133839536042751806124163554010837019684832918829232068109340569096003025600581541040080111166269568005840521798697816588166517482089120e-154 +/- 6.85e-366]",
      "tau_real": "[5.01052753355672606846743063087388222448675536069859531080858796976305456026034992505408083708108964908224965017638888525692805638743205466800520788332637423283549980212524233887951039677946752318587755883065862e-19 +/- 3.18e-229]",
      "forced_C_l_infinite": "[2.67272922037696e+95 +/- 3.76e+80]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[754292995.917138 +/- 6.34e-7]"
    },
    {
      "degree": 78,
      "q_a_infinite": "[-1.238931102267281888515404150219631e-39 +/- 3.55e-73]",
      "q_b_infinite": "[3.35100177709898e-58 +/- 1.35e-73]",
      "n_l_infinite": "[-6.95568458743768e-58 +/- 4.47e-73]",
      "sigma_l": "[6.7116290659962765288772772723592824795906487519238111447005788702380779670242652482407455578069122715744265440833737627228201509682300009750407367866054577892284760413373716500990877265259498958358542221020176480e-157 +/- 7.69e-369]",
      "tau_real": "[2.909510305893537467936822519002088781545396617736851968216012427897388195542271682074512190915743598434220716004853801851744032985493917766924599486732318605000570820711601251004209387218106361621868583003695363e-19 +/- 7.53e-230]",
      "forced_C_l_infinite": "[-1.036363082500772e+99 +/- 4.36e+83]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[83981878084.7607 +/- 3.62e-5]"
    },
    {
      "degree": 79,
      "q_a_infinite": "[9.657487877440769923695634921008e-42 +/- 5.08e-73]",
      "q_b_infinite": "[8.28681235840e-61 +/- 5.08e-73]",
      "n_l_infinite": "[8.03014326836e-61 +/- 3.18e-73]",
      "sigma_l": "[9.362602431096593051517383221694883180078924366646281101294048561293632202373083308332120127504969142200126039252984882564967167867843877595064137533185687814567016865089109592779714916474708407952701413827267263e-160 +/- 4.43e-371]",
      "tau_real": "[1.689565219633272703120621917460906033379886903082361993601105551164753619255989525539440817926058767662292474925564760982076493990884613095234347266254372497572439140031476741981343769909698603949999139301280453e-19 +/- 2.03e-230]",
      "forced_C_l_infinite": "[8.57682821358e+98 +/- 2.96e+86]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[-1970407275.621 +/- 3.82e-4]"
    },
    {
      "degree": 80,
      "q_a_infinite": "[1.2233469733579755714344708426468e-41 +/- 4.31e-73]",
      "q_b_infinite": "[-1.113651673739e-60 +/- 1.87e-73]",
      "n_l_infinite": "[2.313973160951e-60 +/- 3.60e-73]",
      "sigma_l": "[1.2735174232933661138585726343317206723226244766772127087817078172483182248321482290791283432971228338346406767503788271748944720848168570968827545230781798663716490194373636038372191411675122164325537981130023427e-162 +/- 5.33e-374]",
      "tau_real": "[9.81178286579561081109857600261418831734387015418026491424676144638841083584884515145248618266562851819411157581945682134165136788579986553250865454072478616900683509950172829979545575709886639423044794107100908e-20 +/- 3.09e-230]",
      "forced_C_l_infinite": "[1.816993720405e+102 +/- 3.57e+89]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[116862589246.05 +/- 7.84e-3]"
    },
    {
      "degree": 81,
      "q_a_infinite": "[-1.26862499879862519674781343232e-43 +/- 2.66e-73]",
      "q_b_infinite": "[-7.93194618e-64 +/- 3.65e-73]",
      "n_l_infinite": "[-6.435691732e-63 +/- 4.89e-73]",
      "sigma_l": "[1.6896232201710091635543674933700259188411569196948339092334591634808413542785672280032205383036067767707138578918094734395249338834887725287557404755613286121547783881868857156415635573293429779279075170052228753e-165 +/- 1.84e-377]",
      "tau_real": "[5.69820581887442502335836148656607974136043596063862359038209313661625161066064879433347614773169703591977823741267216678476104435508822117147531545256983183482648000352267527323545919524666138722398606149144905e-20 +/- 4.02e-230]",
      "forced_C_l_infinite": "[-3.8089508096e+102 +/- 7.12e+91]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[-6.773695199e+9 +/- 0.293]"
    },
    {
      "degree": 82,
      "q_a_infinite": "[-1.13737489381017077811467345334e-43 +/- 4.82e-73]",
      "q_b_infinite": "[3.486727229e-63 +/- 2.34e-73]",
      "n_l_infinite": "[-7.250718168e-63 +/- 3.33e-73]",
      "sigma_l": "[2.1871829970728520969725049872197819596108534477013275649840328998082876741198608501319593118594166204009246493558385719265931555280726473774359665551860996337631404035041186810973130869349410991465133061598734128e-168 +/- 2.66e-380]",
      "tau_real": "[3.309366999028216522981207350097132355620238053655731584506767168941143335856072796596950294190396158052907491401832379734994791009594376826691603377177151978318309609544213616180094248227046774279808391685585460e-20 +/- 5.69e-231]",
      "forced_C_l_infinite": "[-3.3150944287e+105 +/- 8.62e+94]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[1.6102243885e+11 +/- 4.76]"
    },
    {
      "degree": 83,
      "q_a_infinite": "[1.446579812621296599732656306e-45 +/- 5.47e-73]",
      "q_b_infinite": "[-3.099404e-66 +/- 3.08e-73]",
      "n_l_infinite": "[3.0903586e-65 +/- 3.91e-73]",
      "sigma_l": "[2.7632551166225183457773527950285737065722486030303326645376666888889511911315916442966840464606158925480557668786140008969530596702030104012717297929798439482120073199106968748059075795753959322732191744332743284e-171 +/- 6.23e-383]",
      "tau_real": "[1.922063454441306392277058588724001453977961299392621372286983338264286576667781063482103574292817147777521299562719640160662047507625453428535859095506050074142821905058880782942919161528848183667591370237766267e-20 +/- 3.19e-231]",
      "forced_C_l_infinite": "[1.11837613e+106 +/- 7.22e+97]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[-1.46583655e+10 +/- 73.1]"
    },
    {
      "degree": 84,
      "q_a_infinite": "[9.97423263392437336740101496e-46 +/- 4.21e-73]",
      "q_b_infinite": "[-1.0302154e-65 +/- 4.30e-73]",
      "n_l_infinite": "[2.1437031e-65 +/- 2.11e-73]",
      "sigma_l": "[3.4081966283509364846379210963323320307977625392908525636034899854769869074232478030293510335477852949355211391635401242360419324853233063754085625296715078146508737592671813978785644479248444165890950115801634470e-174 +/- 6.90e-386]",
      "tau_real": "[1.116364254778546082377347409753270367715246462752114556541777730462617283402013302191988817585517019651510578159437621938905466430794854059441297170354481374708858628390296529501877409720883079381447898746846177e-20 +/- 5.23e-231]",
      "forced_C_l_infinite": "[6.2898458e+108 +/- 7.79e+100]",
      "n_excludes_zero": true,
      "phase_normalized_n": "[2.1980883e+11 +/- 2.33e+3]"
    }
  ],
  "timestamp_utc": "2026-09-08T19:51:33.431643+00:00",
  "script_sha256": "39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b",
  "scope": "Exact actual full q(K,L,P) and output transfer retained. Finite coefficient values do not establish nonrapid decrease, positive exponential type, second-order impossibility, or the original Goal."
}

```


# Fresh complete verification boundary

Independently verify ALL three full new conclusions and all carrying mathematics: actual six-channel/even-four-channel reduction modulo an explicitly retained E3 function; sign-free conditional paired-endpoint contrast criterion; exact entire-load countermodel matching arbitrary finite real data, retaining both large carriers after Re_# and completed output transfer, and the optional full isolated central range. In particular verify E_s/A_s equivalence for derivative-Legendre expansions, ordinary E3 products versus coefficientwise multiplication, standing parity and E5 transfer difference, every conjugation sign in H=P-(1-t^2)L#, actual plane residual retained, V acting ONLY on completed products, exact Borel kernel, slit-plane maximum principle threshold <1/2, both directions and even contrast, and whole positive Gegenbauer/Taylor sum after Re_# (odd n share -i phase, even n are spectral errors). Do not infer the Re_# transport from a single nonreal evaluated real part. Check all-index tails and polynomial completion plus low l=1 compatibility. Appended full M37 proof packet supplies complete M35/M34/M33 mathematics and certificates, not prior correct verdicts. The actual N v3 proof/code/full JSON are appended solely for the claimed matching-to-finite-evidence context; no old erroneous Rayleigh sentence or Mellin conclusion is used. The load model deliberately violates the fixed physical load law; the actual endpoint representation and nonzero final contrast are NOT proved or assumed known. No actual N nonrange, full second-order impossibility, nonlinear pair, original uniqueness or fixed-plane counterexample is claimed. Report all errors/gaps in the whole packet. No installs/upgrades/reset/purchase/paid fallback/B or Goal actions.

```


# Complete accompanying file: exact_localized_kernel_checks.py

```python
"""Exact finite algebra checks; not a numerical test of actual N growth.

Python standard library only. The complete all-index bounds are in the proof.
All arithmetic below is Fraction/integer. No spherical mode truncation is
used to infer nonrange or noncancellation.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def rising(x, n):
    out = Q(1)
    for j in range(n):
        out *= x + j
    return out


def mul(a, b, degree):
    out = [Q(0)] * (degree + 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j <= degree:
                out[i + j] += ai * bj
    return out


def inverse(a, degree):
    assert a[0] == 1
    out = [Q(1)] + [Q(0)] * degree
    for n in range(1, degree + 1):
        out[n] = -sum(a[j] * out[n - j] for j in range(1, n + 1))
    return out


def rho_series(A, degree):
    exp_half = [Q(1, 2**n * factorial(n)) for n in range(degree + 1)]
    exp_minus_one = [Q(0)] + [Q(1, factorial(n)) for n in range(1, degree + 1)]
    power = [Q(1)] + [Q(0)] * degree
    acc = [Q(0)] * (degree + 1)
    for j in range(degree + 1):
        factor = Q(A ** (j + 1), factorial(j) * factorial(j + 1))
        acc = [v + factor * p for v, p in zip(acc, power)]
        power = mul(power, exp_minus_one, degree)
    return mul(exp_half, acc, degree)


def u_inverse_degree_series(A, degree):
    # Exact formal expansion of sum_m A^m/(m! product_{r<m}(l-r-1/2)).
    out = [Q(1)] + [Q(0)] * degree
    for m in range(1, degree + 1):
        term = [Q(1)] + [Q(0)] * (degree - m)
        for r in range(m):
            geom = [Q(2 * r + 1, 2) ** j for j in range(degree - m + 1)]
            term = mul(term, geom, degree - m)
        for n, c in enumerate(term):
            out[n + m] += Q(A**m, factorial(m)) * c
    return out


def resolvent(ra, rb, degree):
    # Taylor coefficients of m+ra*m=rb-ra. Convolution of y^i and y^j
    # is i!j!/(i+j+1)! times y^(i+j+1).
    out = [Q(0)] * (degree + 1)
    for n in range(degree + 1):
        lower = sum(
            ra[i] * out[n - 1 - i] * Q(factorial(i) * factorial(n - 1 - i), factorial(n))
            for i in range(n)
        )
        out[n] = rb[n] - ra[n] - lower
    return out


def run():
    beta_count = 0
    for ell in range(1, 41):
        for m in range(1, ell + 1):
            hypergeom = Q((-1) ** m, factorial(m)) / rising(Q(1, 2) - ell, m)
            integrated_density = Q(1, factorial(m)) / rising(Q(ell - m, 1) + Q(1, 2), m)
            assert hypergeom == integrated_density
            beta_count += 1

    angular_count = 0
    for r in range(41):
        lhs = rising(Q(3), 2 * r) * rising(Q(1, 2), r)
        lhs /= factorial(2 * r) * rising(Q(2), r)
        rhs = rising(Q(3, 2), r) / factorial(r)
        assert lhs == rhs
        angular_count += 1

    degree = 8
    rhos = {A: rho_series(A, degree - 1) for A in range(degree + 1)}
    us = {A: u_inverse_degree_series(A, degree) for A in range(degree + 1)}
    rho_checks = 0
    for A in range(degree + 1):
        for n in range(degree):
            assert factorial(n) * rhos[A][n] == us[A][n + 1]
            rho_checks += 1

    quotient_checks = 0
    for A in range(degree + 1):
        for B in range(degree + 1):
            m = resolvent(rhos[A], rhos[B], degree - 1)
            quotient = mul(us[B], inverse(us[A], degree), degree)
            for n in range(degree):
                assert factorial(n) * m[n] == quotient[n + 1]
                quotient_checks += 1
            delta = Q(B - A)
            assert m[0] == delta
            assert m[1] == delta / 2 + delta * delta / 2
            # ell=n+1 shift: delta/ell +(delta/2+delta^2/2)/ell^2.
            shifted_second = -m[0] + m[1]
            assert shifted_second == delta * delta / 2 - delta / 2

    script = Path(__file__)
    result = {
        "status": "ALL_EXACT_FINITE_ALGEBRA_CHECKS_PASSED",
        "arithmetic": "Python standard-library integer and Fraction only",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "beta_integral_coefficients": beta_count,
        "gegenbauer_integral_coefficients": angular_count,
        "rho_vs_normalized_y_formal_coefficients": rho_checks,
        "volterra_vs_quotient_formal_coefficients": quotient_checks,
        "maximum_inverse_degree_order": degree,
        "formal_parameter_grid": "A=R_a^2/4, B=R_b^2/4 independently 0,...,8",
        "grid_scope": "Each checked coefficient is polynomial of degree at most 8 separately in A and B; the 9x9 rational grid also certifies the corresponding finite polynomial identities.",
        "density_endpoint": {
            "rho_R(0)": "R^2/4",
            "rho_R_prime(0)": "R^2/8+R^4/32",
            "m(0)": "(b^2-a^2)/4",
            "m_prime(0)": "(b^2-a^2)/8+(b^2-a^2)^2/32",
            "shifted_l=n+1_second": "(b^2-a^2)^2/32-(b^2-a^2)/8"
        },
        "not_tested": "No actual-N asymptotic, noncancellation, interval quadrature, high-mode truncation or native verifier. Infinite-tail and growth claims require the written proof."
    }
    output = script.with_suffix('.json')
    output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()

```


# Complete accompanying file: exact_localized_kernel_checks.json

```text
{
  "status": "ALL_EXACT_FINITE_ALGEBRA_CHECKS_PASSED",
  "arithmetic": "Python standard-library integer and Fraction only",
  "script_sha256": "564ece1e42b6a57067b6be6d9a6b6fe8c6588c6f3ac2b1def83964d32132b077",
  "beta_integral_coefficients": 820,
  "gegenbauer_integral_coefficients": 41,
  "rho_vs_normalized_y_formal_coefficients": 72,
  "volterra_vs_quotient_formal_coefficients": 648,
  "maximum_inverse_degree_order": 8,
  "formal_parameter_grid": "A=R_a^2/4, B=R_b^2/4 independently 0,...,8",
  "grid_scope": "Each checked coefficient is polynomial of degree at most 8 separately in A and B; the 9x9 rational grid also certifies the corresponding finite polynomial identities.",
  "density_endpoint": {
    "rho_R(0)": "R^2/4",
    "rho_R_prime(0)": "R^2/8+R^4/32",
    "m(0)": "(b^2-a^2)/4",
    "m_prime(0)": "(b^2-a^2)/8+(b^2-a^2)^2/32",
    "shifted_l=n+1_second": "(b^2-a^2)^2/32-(b^2-a^2)/8"
  },
  "not_tested": "No actual-N asymptotic, noncancellation, interval quadrature, high-mode truncation or native verifier. Infinite-tail and growth claims require the written proof."
}

```


# Fresh complete verification boundary

This is the complete localized-transfer and actual completed-output representation theorem, including every assertion in the statement and the strict-amplitude-class nonclosure countertest. The full prior M40 carrying proof packet is appended as mathematical text, including its complete dependencies; an old verdict is not a premise. The new exact Fraction checker and actual output are supplied, but finite arithmetic does not substitute for any infinite-tail argument. Check all modes, distribution/convergence interfaces, actual completed N substitutions, arbitrary-small-type remainder and scope. The actual final nonzero contrast and original physical uniqueness remain unproved; do not accept either implicitly. A possible nu_0 is only a freely chosen finite-mode extension, while the physical V uses nu_(n+1), n>=0.

```


# Complete accompanying file: exact_shifted_kernel_checks.py

```python
"""Exact finite checks of independently derived kernel coefficients.

These do not test the actual infinite solution, a reflected asymptotic,
or noncancellation. All infinite error estimates are in the full proof.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def rising(x, n):
    value = Q(1)
    for j in range(n):
        value *= x + j
    return value


def odd_double_factorial(n):
    value = 1
    for j in range(1, n + 1, 2):
        value *= j
    return value


def main():
    leading_checks = 0
    beta_kernel_checks = 0
    for n in range(2, 49):
        d = Q(n * (n - 1), 2 * (2 * n + 1))
        angular = Q(factorial(2 * n + 4), 2 ** (n + 2) * factorial(n + 2) * factorial(n))
        df = odd_double_factorial(2*n-3) * odd_double_factorial(2*n-1) * odd_double_factorial(2*n+1)
        original = d * angular / df
        reduced = Q(n*(n-1)*(2*n-1)*(2*n+3), 2 * 4**n * factorial(n))
        reduced /= rising(Q(1, 2), n) * rising(Q(3, 2), n)
        assert original == reduced
        leading_checks += 1
        p7 = Q(n*(n-1)*(2*n-1)*(n+1)*(n+2)*(n+3)*(n+4), 48)
        original = d * (2*n-1) * rising(Q(5), n) / rising(Q(1, 2), n)
        reduced = p7 * rising(Q(1), n) / rising(Q(3, 2), n)
        assert original == reduced
        beta_kernel_checks += 1

    gegenbauer_checks = 0
    for r in range(41):
        left = rising(Q(5), 2*r) * rising(Q(1, 2), r)
        left /= factorial(2*r) * rising(Q(3), r)
        right = rising(Q(5, 2), r) / factorial(r)
        assert left == right
        gegenbauer_checks += 1

    triplication_checks = 0
    for n in range(49):
        assert factorial(3*n) == 3**(3*n) * factorial(n) * rising(Q(1, 3), n) * rising(Q(2, 3), n)
        triplication_checks += 1

    script = Path(__file__)
    result = {
        "status": "ALL_EXACT_FINITE_KERNEL_IDENTITIES_PASSED",
        "arithmetic": "Python standard-library integers and Fraction only",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "actual_main_angular_weight_checks": leading_checks,
        "seven_degree_beta_kernel_factor_checks": beta_kernel_checks,
        "lambda_five_halves_gegenbauer_checks": gegenbauer_checks,
        "three_root_exponential_coefficient_checks": triplication_checks,
        "total": leading_checks + beta_kernel_checks + gegenbauer_checks + triplication_checks,
        "scope": "Finite exact normalization checks only. The full actual A5/A7 bootstrap, infinite-tail forward growth and reflected countertest are proved in the text. No actual-N numerical probe, fit, truncation, interval solver or native verifier was run."
    }
    script.with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

```


# Complete accompanying file: exact_shifted_kernel_checks.json

```text
{
  "status": "ALL_EXACT_FINITE_KERNEL_IDENTITIES_PASSED",
  "arithmetic": "Python standard-library integers and Fraction only",
  "script_sha256": "c8b11062ac8711bb0e82c848fdbf3c7b4d90b333327d715140cf534f8010104e",
  "actual_main_angular_weight_checks": 47,
  "seven_degree_beta_kernel_factor_checks": 47,
  "lambda_five_halves_gegenbauer_checks": 41,
  "three_root_exponential_coefficient_checks": 49,
  "total": 184,
  "scope": "Finite exact normalization checks only. The full actual A5/A7 bootstrap, infinite-tail forward growth and reflected countertest are proved in the text. No actual-N numerical probe, fit, truncation, interval solver or native verifier was run."
}

```


# Fresh complete verification boundary

Independently check this entire exact first-radiation theorem and all its stated actual infinite-system/error/forward-growth/plane-comparison/reflected-countertest assertions. The appended full localized-transfer packet includes complete M40/M37/M35/M33 carrying mathematical texts and certificates; no old or currently pending verdict is a premise. The 184 exact finite checks do not replace infinite tails or directional bounds. In particular verify every A5/A7 error, every retained standing-times-E7 product before and after completed V, the exact gamma/chi scales, the full Legendre kernel and beta-integral reflected test. Do not infer an actual reflected-sector asymptotic or nonzero actual final contrast; those are expressly unproved. No auxiliary-incidence result may be treated as a physical original-goal pair. Return all actual errors or gaps in the complete scoped statement.

```


# Fresh complete verification boundary

Independently verify the complete four unconditional conclusions and the separately conditional same-cutoff Watson interface. Check the actual Bessel normalized symbols, all six exact I terms, every bounded rational/geometric factor, positive-support signed Mellin representation with true endpoint atom/density, adjacent-difference inverse, full angular kernel, uniform reflected-sector upper bound and extension to actual W through the full E7 theorem. The companion FIRST_ENDPOINT_COEFFICIENTS is part of this full proof. The complete M44 packet with all transitive M43/M40/M37/M35/M33 mathematical arguments and supplied certificates is appended; no prior or pending verdict is a premise. The initial cutoff-quantifier gap was repaired in preserved v2/v3 before this sole request; do not use an unassumed smaller cutoff. The ideal Watson hypotheses, actual completed contrast, N nonrange, nonlinear continuation and original uniqueness remain unproved here. In particular an upper bound is not a lower bound or a noncancellation result. Return every actual error/gap in the full scoped statement.

```


# Complete accompanying file: PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md

```text
# From the complete formal range to actual second-order far-field agreement

Complete author candidate. This supplies the physical meaning of the
complete paired-block criterion; it does not assert that its remaining
coefficient condition holds. The original fixed-plane Goal is unresolved.

## 1. Precise theorem

Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.

## 2. Exact transparent boundary and its invertibility

We give the full shape-dependence argument needed below, so that a
formal exterior field is not improperly extended through a moving
boundary. Fix one base radius R in {a,b}, and an outer sphere of
radius S>b+1. Let Omega={R<r<S} and

    X={u in H^1(Omega): trace u on r=R is zero}.

Use the exact outgoing Dirichlet-to-Neumann operator T on r=S. In
orthonormal spherical harmonics its multipliers are

    lambda_l=h_l'(S)/h_l(S).

All denominators are nonzero. The exact positive spherical identity
|h_l(S)|^2=sum_(m=0)^l A_(l,m) S^(-2m-2), with A_(l,m)>0 and
A_(l,0)=1, is supplied and proved/checked in the complete dependency.
Its logarithmic derivative gives directly

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2], 0<Im lambda_l<=1.      (4)

The imaginary part follows from j_l y_l'-j_l' y_l=1/S^2. Consequently
|lambda_l|<=C(1+l), T is bounded H^(1/2)->H^(-1/2), its real quadratic
form is nonpositive, and its imaginary quadratic form is strictly
positive on every nonzero boundary trace. These statements follow by
summing the harmonic coefficients, with their usual Sobolev weights.

The exact bounded-domain form for total field u is

    A_0(u,w)=int_Omega (grad u dot grad bar(w)-u bar(w))
                             -<T trace u,trace w>.       (5)

It defines a bounded map X->X*. Adding2 int_Omega u bar(w) makes its
real quadratic form at least ||u||_(H^1)^2, by (4). The complex
Lax--Milgram theorem gives an isomorphism for that augmented form.
The subtracted mass map is compact X->X* by the compact embedding
H^1(Omega)->L^2(Omega). Hence A_0 is Fredholm of index zero.

For completeness its kernel is zero. The imaginary part of A_0(u,u)=0
and (4) force every outer trace harmonic coefficient to vanish. The
variational equation then gives both zero Dirichlet and zero Neumann
data on the outer sphere. Harmonic radial ODE uniqueness in a collar,
followed by interior analyticity/unique continuation for Delta+1 on the
connected annulus, gives u=0. Thus A_0 is a bounded isomorphism X->X*.

Given any entire Helmholtz incident v, its right side in (5) is

    F_v(w)=<partial_r v-T v,trace w> on r=S.             (6)

Indeed extending u-v outside S by the outgoing spherical Poisson
solution of its boundary trace matches the normal derivatives because
of (5),(6). This produces exactly the physical exterior solution with
Dirichlet zero at r=R. Conversely the physical solution restricts to
(5). The bounded-domain problem therefore retains the exact radiation
condition and does not replace it by an approximate absorbing boundary.

The same equivalence holds for the smooth radial perturbations below.
The outer sphere and T do not change with epsilon.

## 3. Differentiability for actual moving obstacles

Let f,g be any real C-infinity functions on S^2. Choose a smooth radial
cutoff chi that is one in a collar of R and zero in a collar of S.
Define on the closed annulus

    F_epsilon(rtheta)=[r+chi(r)(epsilon f(theta)
                                      +epsilon^2g(theta))]theta. (7)

For sufficiently small real epsilon its radial derivative is positive,
and its radius stays positive. It is therefore a smooth diffeomorphism
from the fixed annulus to the one with inner radial graph (2), equal to
the identity near S. Write J_epsilon=det DF_epsilon and

    C_epsilon=J_epsilon(DF_epsilon)^(-1)(DF_epsilon)^(-T).

For real epsilon these are real coefficients, uniformly positive
elliptic for C_epsilon and positive for J_epsilon. Each coefficient is
C-infinity in epsilon in every fixed spatial C^m norm. The pullback
u_epsilon=U_epsilon compose F_epsilon belongs to the fixed space X and
satisfies

    A_epsilon(u,w)=int_Omega
       [C_epsilon grad u dot grad bar(w)-J_epsilon u bar(w)]
                                  -<T trace u,trace w>=F_(v_epsilon)(w).

The map epsilon->A_epsilon in bounded operators X->X* is C-infinity;
this follows directly from (7), the matrix inverse, determinant and
the uniform C^0 coefficient bounds in the form. By the bounded inverse
at zero, its inverse for small epsilon is given by the convergent
operator Neumann series

    A_epsilon^(-1)
      =[I+A_0^(-1)(A_epsilon-A_0)]^(-1) A_0^(-1).

It is C-infinity in operator norm. For (3) the right side (6) is
linear in epsilon. Thus the actual pulled-back solution u_epsilon is
C-infinity in epsilon with values in H^1. In particular it has a
third-order Taylor remainder bounded by O(epsilon^3) in H^1 after
its terms of degree0,1,2 are subtracted.

We also record why the required traces and Eulerian derivatives are
smooth, rather than assuming an inward continuation of an outgoing
formal series. The recursively differentiated equations at zero have
smooth volume coefficients and data; near S the transformation is
the identity, so each coefficient glues to its outgoing continuation
plus the appropriate entire incident derivative. Dirichlet regularity
at the smooth inner sphere and interior elliptic regularity across
the fixed outer sphere then give smoothness of each coefficient up
to the inner boundary. This uses the usual local elliptic estimate
for a uniformly elliptic smooth divergence-form operator with zero
Dirichlet boundary on a smooth patch:

    ||u||_(H^(m+2)(K)) <= C_m[||L u||_(H^m(K'))+||u||_(H^1(K'))],

for nested boundary patches with the zero trace condition; the interior
version applies at S after gluing. Coefficients are uniformly elliptic
with bounded derivatives for small epsilon, so the constants can be
chosen uniformly. Applying this estimate to the remainder equation,
whose forcing after inserting the three smooth Taylor coefficients is
O(epsilon^3) in every fixed spatial Sobolev norm, upgrades the local
Taylor remainder to that order in each fixed H^m, and hence in each
fixed C^m on the closed inner collar. This argument also applies to
two derivatives and an o(epsilon^2) remainder for the C^2 paths in (iii).

Define Eulerian coefficients U_1,U_2 on the fixed closed base exterior
from these material coefficients by the chain rule. Near the inner
boundary (7) has the straight radial form, so on r=R the material
coefficients are respectively

    U_0,
    U_1+f partial_r U_0,
    U_2+f partial_r U_1+g partial_r U_0
                                   +(f^2/2)partial_r^2 U_0.     (8)

Their traces vanish because the material Dirichlet trace is zero for
every epsilon. On every compact subset of the open base exterior they
are the actual Eulerian derivatives; differentiating the physical PDE
there gives (Delta+1)U_j=0. They extend smoothly to r=R by the material
formula. Their incident coefficients are those of v_epsilon: U_1 has
incident exp(iz)-U_0 and U_2 is purely outgoing. This last assertion also
follows immediately from the exact fixed T near S, so no inward extension
of a merely smooth outgoing U_2 is used.

## 4. Smooth far-field Taylor expansion

On the outer sphere, F_epsilon is the identity. The scattered Cauchy
trace is therefore trace(u_epsilon-v_epsilon) and T applied to that
trace. The exact exterior Green formula expresses its far field as

    (1/(4pi)) int_(r=S)
       [w(y) partial_(n_y) exp(-i hat(x) dot y)
                         -(T w)(y) exp(-i hat(x) dot y)] dS_y, (9)

where w=trace(u_epsilon-v_epsilon), and the second term is interpreted
as Sobolev duality when appropriate. The orientation is outward from
the ball. This is a bounded linear map from H^(1/2) to C^m(S^2) for
every fixed m: all derivatives in hat(x) of its kernel are smooth on
the compact product of spheres, and T is bounded as in (4).
Consequently the H^1 material Taylor expansion induces a far-field
Taylor expansion with O(epsilon^3) remainder in every fixed C^m.
Its coefficients are the far fields of the outgoing parts of U_1,U_2.

The exterior uniqueness used below may also be read directly from
the outgoing harmonic expansion: a zero full far field forces every
outgoing harmonic coefficient to vanish, hence the whole field outside
S is zero, and analyticity propagates equality throughout a connected
common exterior. The full complex data, rather than moduli, are used.

## 5. Proof of the equivalence

Assume (i). The complete paired-block theorem, with its supplied full
proof and new finite/infinite certificate, constructs a common smooth
outgoing Z and real h_a,h_b solving

    Z_R+f_R partial_r W_p+kappa_R Psi h_R=0,

because its scalar l=1 compatibility is automatically satisfied for
the exact canonical W_p. For incidence (3), take

    g_R=h_R+f_R+f_R^2/R.                                (10)

These are real smooth functions. At either base sphere,
partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Equations (8),(10) therefore give
exactly the required traces for U_1=W_p-U_0 and U_2=Z.

For the actual family (2),(3), the true first derivative has the same
incident part and the same inner boundary trace as W_p-U_0. Outgoing
Dirichlet uniqueness identifies them. Its true second coefficient is
purely outgoing and has the same boundary trace as Z by (8). The same
uniqueness identifies it with Z in that obstacle's base exterior.
Thus the first outgoing coefficients for the two families are the
same V, and the second are the same Z. Their zero-order scattered
fields vanish, since U_0 is zero on both base spheres. Formula (9)
proves the O(epsilon^3) far-field difference in (ii).

For small enough real epsilon the graphs in (2) are positive, smooth,
and remain strictly ordered because b-a>0 and the fixed f_R,g_R and
their first derivatives are bounded. The domains are genuine deformed
balls with connected exteriors and full Dirichlet boundary conditions.
Their coefficient-one plane endpoint has not been reached by this
small-parameter construction. This proves (i)->(ii).

Clearly (ii)->(iii). Conversely assume (iii). Section3 gives smooth
outgoing second coefficients Z_a,Z_b. Zero second far-field difference
and exterior uniqueness imply Z_a=Z_b outside the outer base ball.
Hence Z=Z_a is a common field satisfying the Taylor boundary equation
at both a and b with the prescribed first velocities. The interpolation
term -U_0 is absorbed by the real h shift, exactly as in (10).
The central necessity in the complete paired-block theorem now gives
rapid decrease of every C_l in (1). This proves (iii)->(i).

## 6. Dependency and original-goal boundary

The complete supplied paired-block theorem proves formal sufficiency,
necessity, polar regularity and the new infinite inverse. Its complete
first-order dependency proves existence of the actual canonical W_p,
including all angular tails and the specified incident normalization.
Neither theorem is replaced by its verifier status. The present proof
adds exact moving-domain differentiability and far-field realization,
using bounded forms, the explicit transparent boundary and local smooth
elliptic regularity. No additional numerical computation is a premise.

This equivalence still leaves the actual rapid decrease of C_l open.
Even if it held, it would provide agreement to second order near an
auxiliary Herglotz base, not exact agreement at any nonzero epsilon.
The original fixed k,d, coefficient-one plane, unrestricted smooth
obstacle uniqueness problem is neither proved nor refuted here.

```


# Complete accompanying file: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md

```text
# Fixed-sphere gluing and strong Taylor remainders

Independent proof supplement for `PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md`,
SHA-256 `f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69`.
Written by the independent reviewer on 2026-09-08 UTC. This supplies details
of the fixed-domain argument in Sections 2–4; it does not assume the actual
central sequence is rapidly decreasing. All fields are complex-valued and
all domain perturbations are real. The wavenumber is one.

## 1. A bounded outgoing extension for rough traces

Fix S>0 and eta>0. Use spherical harmonics orthonormal on the unit sphere;
the fixed scaling between that convention and the sphere of radius S is
absorbed in constants. Put h_l=j_l+i y_l, D_l=(2l-1)!!, D_0=1. The positive
identity used in the complete paired-block dependency gives, for r>0,

    D_l r^(-l-1) <= |h_l(r)|
       <= D_l r^(-l-1) exp(r^2/(l+1)).                  (A1)

This includes l=0. The same identity and the real Wronskian give

    -(l+1)/r <= Re(h_l'/h_l) <= -1/r,
    0 < Im(h_l'/h_l) = 1/(r^2 |h_l(r)|^2) <= 1.        (A2)

For phi=sum phi_lm Y_lm in H^(1/2)(r=S), define finite partial sums of

    P_S phi(r,theta)=sum phi_lm h_l(r)/h_l(S) Y_lm(theta).

For S<=r<=S+eta, (A1) gives

    |h_l(r)/h_l(S)| <= exp((S+eta)^2) (S/r)^(l+1).

Combining this with (A2) gives a constant C depending on S,eta, but not l,

    |partial_r(h_l(r)/h_l(S))|
       <= C(l+1)(S/r)^(l+1).                           (A3)

The elementary integral

    integral_S^(S+eta) (S/r)^(2l+2) dr <= S/(2l+1)

and harmonic orthogonality now control all three parts of the H^1 norm.
The radial volume factor r^2 is bounded above and below on this collar;
the integrated angular-gradient square of Y_lm is l(l+1). Thus

    ||P_S phi||_(H^1(S<r<S+eta))^2
        <= C sum_(l,m) (l+1)|phi_lm|^2
        <= C' ||phi||_(H^(1/2)(r=S))^2.                (A4)

First this holds for finite sums; applying it to differences proves H^1
convergence for the complete series. Continuity of the trace map gives
trace P_S phi=phi. The limit solves (Delta+1)P_S phi=0 weakly, and its weak
normal derivative on r=S is T phi, by finite-sum integration by parts and
the bound T:H^(1/2)->H^(-1/2). The same construction on every finite
exterior collar is the outgoing spherical Poisson solution. The usual
outgoing Green representation, or its finite-sum limit, identifies its
radiation condition and far field. No initial smoothness of phi is used.

## 2. Why the weak solution is smooth across the artificial sphere

Let u be the H^1 solution on R<r<S of the manuscript's bounded-domain
variational problem with an entire incident field v. Tests supported in
the interior give (Delta+1)u=0 there. Tests with arbitrary outer trace and
zero inner trace give the weak normal identity

    partial_r u = T gamma u + partial_r v - T gamma v
                 on r=S.                             (A5)

Such tests exist by the trace lifting theorem on the annulus, or directly
by a collar lifting. Define outside S

    u_ext = v + P_S(gamma u - gamma v).

Its Dirichlet trace equals gamma u, and (A5) says its derivative in the
same increasing-r direction equals the interior derivative. By (A4),
the two H^1 pieces glue to an H^1 function through the sphere. In the weak
equation their interface terms cancel, so the glued function satisfies
(Delta+1)u=0 distributionally in an open neighborhood of r=S. Interior
elliptic regularity then makes it smooth there. This proves regularity
across the interface without invoking an elliptic boundary theorem for
a nonlocal DtN boundary condition.

Exactly the same argument applies when there is a smooth volume forcing
supported away from S: near S the homogeneous equation and (A5) remain
unchanged. It applies to the deformed-domain pullbacks because their
diffeomorphisms and coefficients equal the identity and those of the
Laplacian in a fixed collar of S.

## 3. Material Taylor coefficients and their regularity

Fix real smooth f,g and the actual radial graph R+epsilon f+epsilon^2 g.
Let F_epsilon be the real diffeomorphism with cutoff used in the main
proof. On the fixed annulus define the complex Hilbert space

    X={u in H^1: gamma_inner u=0}.

The dual in the sesquilinear form is understood as the anti-dual. The
main proof establishes the bounded inverse A_0^(-1):X*->X using (A2),
coercivity after adding twice the mass form, compactness of the mass
map, and uniqueness. The matrices C_epsilon and scalars J_epsilon are
smooth functions of epsilon in every fixed spatial C^m norm. Hence
A_epsilon is smooth in the operator norm X->X*, and, on one sufficiently
small interval where ||A_0^(-1)(A_epsilon-A_0)||<1, so is its inverse.

Write Taylor coefficients, rather than unscaled derivatives, as

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+...,
    F_inc(epsilon)=F_0+epsilon F_1,
    u_epsilon=u_0+epsilon u_1+epsilon^2 u_2+O(epsilon^3) in X.

The incident right side is linear. The coefficient equations are exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=-A_1 u_1-A_2 u_0.                         (A6)

All u_j have zero inner trace. For j>=1 the coefficient operators A_j
are local divergence and mass operators with smooth coefficients
vanishing on a fixed neighborhood of S; they have no outer boundary
term. The base solution u_0 is smooth, by Dirichlet regularity at R and
the gluing argument of Section 2. Assume previous coefficients are smooth.
The volume forcing for the next equation in (A6) is then smooth. Smooth
Dirichlet boundary regularity applies at R. In an outer collar it glues
by Section 2 to its outgoing part plus its incident coefficient, which is
v_0, v_1, or zero according as j=0,1,2. Interior regularity applies at S.
This inductively proves u_0,u_1,u_2 are smooth on the closed annulus.
It also proves their smoothness on a fixed extended collar through S.

This is not an extension of a formal outgoing field inward across the
moving boundary. It constructs derivatives of the actual pulled-back
solution on a fixed domain. The inner boundary always remains the fixed
Dirichlet sphere in (A6).

## 4. The actual remainder in every fixed spatial norm

Set p_epsilon=u_0+epsilon u_1+epsilon^2 u_2 and
e_epsilon=u_epsilon-p_epsilon. Operator Taylor expansion gives
||e_epsilon||_H^1=O(epsilon^3). Let

    L_epsilon u = -div(C_epsilon grad u)-J_epsilon u.

Both u_epsilon and all its exact coefficient equations are homogeneous
in the interior before coefficient expansion. Consequently

    L_epsilon e_epsilon = -L_epsilon p_epsilon,
    gamma_inner e_epsilon=0.                          (A7)

The right side is O(epsilon^3) in H^m of the closed fixed annulus for
every fixed m: the terms of degrees zero, one and two vanish by (A6);
the C_epsilon,J_epsilon Taylor remainders have that order in every fixed
C^(m+2) norm; and p_epsilon has smooth fixed coefficients. The right
side vanishes near S. At S the incident remainder is zero because its
path is linear. Thus e_epsilon has precisely the homogeneous outgoing
condition partial_r e_epsilon=T gamma e_epsilon there.

For nested smooth boundary patches K contained in K' at R, the local
Dirichlet estimate is

    ||e_epsilon||_(H^(m+2)(K))
       <= C_m (||L_epsilon e_epsilon||_(H^m(K'))
                                  +||e_epsilon||_(H^1(K'))).  (A8)

Uniform ellipticity and uniform bounds on the finite number of spatial
coefficient derivatives required for fixed m give a constant C_m
independent of sufficiently small epsilon. Interior patches obey the
corresponding estimate. Near S, first extend the remainder by P_S;
(A4) keeps the extension O(epsilon^3) in H^1, and its equation is
homogeneous across S by Section 2. Interior estimates then give the
same high-order bound there. A finite patch cover and, when necessary,
nested patches for the regularity bootstrap yield

    ||e_epsilon||_(H^m(closed annulus))=O(epsilon^3)

for every fixed m, and hence the same conclusion in every fixed C^m
norm by Sobolev embedding with sufficiently many derivatives. Constants
may depend on m; uniformity in m is neither asserted nor required.

For a real C^2 path in every spatial C^m norm with expansion

    R_epsilon=R+epsilon f+epsilon^2 g+o(epsilon^2),

the cutoff map and the operator coefficients have the corresponding
C^2 Taylor expansions. Their inverse gives o(epsilon^2) in H^1 after
subtracting the degree-two polynomial. The right side of (A7) is then
o(epsilon^2) in each H^m; the same estimates give that remainder in
each fixed C^m. No third parameter derivative is required for this
version. On a small common parameter interval the C^1 spatial norm
ensures the maps remain diffeomorphisms; constants in the estimates
can subsequently depend on the chosen spatial order.

## 5. Eulerian fields, the interpolation term, and far fields

For fixed compact subsets of the open base exterior, the actual field
is defined there for every sufficiently small epsilon. Inverting the
smooth coordinate map and using the preceding strong expansion defines
its Eulerian coefficients U_0,U_1,U_2. They solve (Delta+1)U_j=0 there.
The material-to-Eulerian identities extend them smoothly to r=R. Since
the cutoff equals one near R, the exact degree-two boundary identity is

    U_2 + f partial_r U_1 + g partial_r U_0
                          +(f^2/2)partial_r^2 U_0=0.  (A9)

There are no angular derivatives of f in this formula: the specified
map is a straight radial graph map, not the time flow of a vector field.
The factor 1/2 is required because U_2 denotes the epsilon^2 coefficient.

For the manuscript's linear interpolation, U_1=W_p-U_0, while U_2 is
purely outgoing: near S the coordinate map is the identity and the
incident epsilon^2 coefficient vanishes. At a zero R of j_1,

    partial_r U_0=kappa_R Psi,
    partial_r^2 U_0=-2 kappa_R Psi/R.

Thus (A9) becomes

    U_2+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0.

The formal real coefficient is h=g-f-f^2/R, or equivalently
g=h+f+f^2/R. Every term in this change is real and smooth. The complete
formal paired-block theorem therefore applies without altering either
the incidence or the full boundary condition at the poles.

Finally gamma(u_epsilon-v_epsilon) on S has the H^(1/2) Taylor expansion.
The far-field map is the bounded linear map

    w -> (1/(4pi)) integral_(|y|=S)
          [w(y) partial_(nu_y) exp(-i hat(x).y)
                        -(T w)(y) exp(-i hat(x).y)] dS_y.

The normal points out of the ball. All hat(x) derivatives of the kernels
are smooth on a compact product; T is bounded H^(1/2)->H^(-1/2).
Sobolev duality proves boundedness into every C^m(S^2). Thus the weak
H^1 Taylor remainder already gives the required far-field O(epsilon^3),
or o(epsilon^2) for C^2 paths. Strong regularity is needed separately to
justify (A9), not to upgrade the far-field topology.

These steps justify the physical realization and necessity in the
three-way equivalence. They do not prove that its coefficient condition
holds, a nonlinear equal-data family exists, or the coefficient-one
plane endpoint can be reached.

```


# Complete accompanying file: exact_angular_checks.py

```python
"""Exact finite identities only; no asymptotic or physical claim is tested."""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path

counts = {}
def check(name, lhs, rhs):
    assert lhs == rhs, (name, lhs, rhs)
    counts[name] = counts.get(name, 0) + 1

def rise(x,n):
    ans=Q(1)
    for j in range(n): ans*=x+j
    return ans

def df(l):
    ans=1
    for j in range(1,l+1): ans*=2*j-1
    return ans

def d(n): return Q(n*(n-1),2*(2*n+1))

def leg(l,n,der=0):
    m=n+der
    if m>l or (l-m)%2: return Q(0)
    r=(l-m)//2
    base=Q((-1)**r*factorial(2*l-2*r),
           2**l*factorial(r)*factorial(l-r)*factorial(m))
    return base*Q(factorial(m),factorial(n))

def gid(l): return d(l-2)/Q(df(l-3)*df(l-2)*df(l-1))

for n in range(2,38):
    f=1/(Q(factorial(n))*rise(Q(1,2),n)*rise(Q(3,2),n))
    A=2*n**4-Q(7,2)*n*n+Q(3,2)*n
    B=4*n**4-4*n**3-n*n+n
    check('W_principal_polynomial',gid(n+2)*leg(n+2,n,2),A*f/4**n)
    check('Q_principal_polynomial',
          Q(n*(n-1),df(n-1)*df(n)**2)*leg(n,n),B*f/4**n)
    check('plane_radiation_polynomial',
          Q(2*n+1,df(n+1)*df(n)**2)*leg(n,n),(2*n+1)*f/4**n)
    for r in range(0,13):
        check('Psecond_conversion',leg(n+2+2*r,n,2)/leg(n+2,n,2),
              (-1)**r*rise(Q(n)+Q(5,2),r)/factorial(r))
        check('P_conversion',leg(n+2*r,n)/leg(n,n),
              (-1)**r*rise(Q(n)+Q(1,2),r)/factorial(r))
        if r:
            ratio=Q(1,64**r)*d(n+2*r)/d(n)
            ratio/=rise(Q(n)-Q(1,2),2*r)*rise(Q(n)+Q(1,2),2*r)*rise(Q(n)+Q(3,2),2*r)
            check('triple_factorial_shift',gid(n+2+2*r)/gid(n+2),ratio)
            factor=(1+Q(2*r,n))*(1+Q(2*r,n-1))*(1-Q(2*r,Q(n+2*r)+Q(1,2)))
            check('d_ratio_factored',d(n+2*r)/d(n),factor)
    for h in range(0,8):
        l=n+2*h+2
        for s in range(h+1):
            j=n+2*s
            # The arbitrary diagonal mu_j=j^2+3j+1 checks the exact D basis map.
            delta=(j*j+3*j+1)-(l*l+3*l+1)
            direct=(-1)**h*2*(2*j+1)*delta*leg(j,n)*gid(l)
            direct/=leg(n+2,n,2)*gid(n+2)
            displayed=(-1)**(h+s)*Q(2*(2*n+4*s+1)*delta,(2*n+1)*(2*n+3))
            displayed*=rise(Q(n)+Q(1,2),s)/factorial(s)*gid(l)/gid(n+2)
            check('D_double_index_formula',direct,displayed)

for l in range(2,39):
    for n in range(0,l+1):
        lhs=leg(l,n,2)-(leg(l,n-2,2) if n>=2 else 0)
        rhs=-l*(l-1)*leg(l,n)
        rhs+=sum(2*(2*j+1)*leg(j,n) for j in range(l%2,l,2))
        check('squared_sine_Psecond_identity',lhs,rhs)

result={"arithmetic":"fractions.Fraction; exact integers and rational numbers",
        "checks":counts,"total_checks":sum(counts.values()),
        "result":"all exact identities matched",
        "scope":"Finite algebraic checks only. The analytic full-tail proofs are not numerical tests."}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

```


# Complete accompanying file: exact_angular_checks.json

```text
{
  "arithmetic": "fractions.Fraction; exact integers and rational numbers",
  "checks": {
    "W_principal_polynomial": 36,
    "Q_principal_polynomial": 36,
    "plane_radiation_polynomial": 36,
    "Psecond_conversion": 468,
    "P_conversion": 468,
    "triple_factorial_shift": 432,
    "d_ratio_factored": 432,
    "D_double_index_formula": 1296,
    "squared_sine_Psecond_identity": 777
  },
  "total_checks": 3981,
  "result": "all exact identities matched",
  "scope": "Finite algebraic checks only. The analytic full-tail proofs are not numerical tests."
}

```


# Complete accompanying file: exact_watson_checks.py

```python
"""Exact finite counterchecks; the analytic proof, not this script, proves tails."""
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
import json, hashlib, sys

def rising(a, n):
    r = Q(1)
    for j in range(n): r *= a + j
    return r

def odd_df(l):
    r = 1
    for j in range(1, l+1): r *= 2*j-1
    return r

def clean(p): return {j: Q(a) for j, a in p.items() if a}
def add(p, q, c=Q(1)):
    r = dict(p)
    for j, a in q.items(): r[j] = r.get(j, Q(0)) + c*a
    return clean(r)
def shift(p, d): return {j+d: a for j, a in p.items()}
def deriv(p): return clean({j-1: j*a for j, a in p.items() if j})
def theta(p): return add(shift(p, 1), {j: Q(j,3)*a for j,a in p.items()})
def residual(p):
    return add(add(theta(theta(theta(p))), theta(p), -Q(1,4)), shift(p,3), -1)

checks = []
def check(name, actual, expected):
    ok = actual == expected
    checks.append({'name':name, 'passed':ok})
    if not ok: raise AssertionError((name, actual, expected))

# Independently construct Legendre polynomials by their three-term recurrence.
leg = [{0: Q(1)}, {1: Q(1)}]
for n in range(1,34):
    leg.append({j: a/Q(n+1) for j,a in add(
        {j: (2*n+1)*a for j,a in shift(leg[n],1).items()},leg[n-1],-n).items()})

for n in range(33):
    check(f'triplication_n{n}', factorial(3*n),
          3**(3*n)*factorial(n)*rising(Q(1,3),n)*rising(Q(2,3),n))
    # Whole polynomial, including every lower angular monomial.
    angular = {}
    for r in range(n//2+1):
        moment = rising(Q(1,2),r)/rising(Q(3),r)
        for q in range(r+1):
            degree = n-2*r+2*q
            value = Q(comb(n,2*r)*comb(r,q)*(-1)**(r-q))*moment
            angular[degree] = angular.get(degree,Q(0)) + value
    angular = clean({j: a*3*rising(Q(5),n)/factorial(n) for j,a in angular.items()})
    check(f'whole_shifted_angular_n{n}', angular, deriv(deriv(leg[n+2])))
    # Integral generating-function coefficient, not just leading angular power.
    r = n
    check(f'generating_moment_r{r}',
          rising(Q(5),2*r)*rising(Q(1,2),r)/(factorial(2*r)*rising(Q(3),r)),
          rising(Q(5,2),r)/factorial(r))
    if n >= 2:
        d = Q(n*(n-1),2*(2*n+1))
        p7 = Q(n*(n-1)*(2*n-1)*(n+1)*(n+2)*(n+3)*(n+4),48)
        p4 = Q(n*(n-1)*(2*n-1)*(2*n+3),2)
        check(f'H_polynomial_n{n}', d*(2*n-1)*rising(Q(5),n)/rising(Q(1,2),n),
              p7*rising(Q(1),n)/rising(Q(3,2),n))
        check(f'double_factorials_n{n}', odd_df(n-1)*odd_df(n)*odd_df(n+1),
              8**n*rising(Q(1,2),n)**2*rising(Q(3,2),n)/(2*n-1))
        check(f'principal_Taylor_n{n}',
              d*angular[n]/(odd_df(n-1)*odd_df(n)*odd_df(n+1)),
              p4/(4**n*factorial(n)*rising(Q(1,2),n)*rising(Q(3,2),n)))

# The formal equation is an independent arithmetic test of the integral result.
for p in range(-12,13):
    expected = clean({p+2:Q(p+1), p+1:Q(12*p*p+12*p-5,36),
                      p:Q(p*(4*p*p-9),108)})
    check(f'formal_ODE_power_p{p}',residual({p:Q(1)}),expected)

a1,a2,b1,b2=Q(1,3),Q(2,3),Q(1,6),Q(5,6)
linear=(1-a1)*b1+(1-a2)*b2
quadratic=(-b1*(b1+1)-b2*(b2+1)+b1*b2)/3
check('linear_beta_correction',linear,Q(7,18))
check('quadratic_beta_correction',quadratic,-Q(19,36))
check('total_beta_correction',linear+quadratic,-Q(5,36))
c1,c2=-Q(5,36),-Q(35,2592)
res = residual({-1:Q(1),-2:c1,-3:c2})
check('formal_first_remainder_order', all(j<=-2 for j in res), True)

f={-1:Q(1),-2:c1}
for m in range(13):
    check(f'theta_F_leading_m{m}', f.get(m-1,Q(0)), Q(1))
    check(f'theta_F_first_m{m}', f.get(m-2,Q(0)), c1+Q(m*(m-3),6))
    f=theta(f)

kernel={3:Q(1),2:Q(19,36)}
ordinary=dict(kernel)
for m in range(13):
    check(f'theta_K_first_m{m}',kernel.get(m+2,Q(0)),Q(19,36)+Q(m*(m+5),6))
    check(f'ordinary_K_first_m{m}',ordinary.get(m+2,Q(0)),Q(19,36)+Q(m*(4-m),3))
    kernel=theta(kernel)
    ordinary=add(theta(ordinary),ordinary,-m)
check('P_Q_over_P_W_first', (c1+Q(2,3)-1)-(c1+Q(2,3)), Q(-1))
check('K_scaling_sigma_power', Q(2)+Q(3,3), Q(3))
check('angular_endpoint_total',Q(5,2)+Q(1,6)+Q(5,6)+Q(1,2),Q(4))
check('angular_relative_error_power', -6+4-3,-5)

payload={'status':'PASS', 'check_count':len(checks), 'checks':checks,
         'scope':'Finite exact algebra only; no numerical/asymptotic/tail certificate.',
         'python':sys.version, 'executable':sys.executable,
         'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'beta_first_correction':str(linear+quadratic),
         'F_second_formal_coefficient':str(c2),
         'K_first_correction':'19/36'}
out=Path(__file__).with_name('exact_watson_checks.json')
out.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in payload.items() if k!='checks'},ensure_ascii=False))

```


# Complete accompanying file: exact_watson_checks.json

```text
{
  "status": "PASS",
  "check_count": 277,
  "checks": [
    {
      "name": "triplication_n0",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n0",
      "passed": true
    },
    {
      "name": "generating_moment_r0",
      "passed": true
    },
    {
      "name": "triplication_n1",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n1",
      "passed": true
    },
    {
      "name": "generating_moment_r1",
      "passed": true
    },
    {
      "name": "triplication_n2",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n2",
      "passed": true
    },
    {
      "name": "generating_moment_r2",
      "passed": true
    },
    {
      "name": "H_polynomial_n2",
      "passed": true
    },
    {
      "name": "double_factorials_n2",
      "passed": true
    },
    {
      "name": "principal_Taylor_n2",
      "passed": true
    },
    {
      "name": "triplication_n3",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n3",
      "passed": true
    },
    {
      "name": "generating_moment_r3",
      "passed": true
    },
    {
      "name": "H_polynomial_n3",
      "passed": true
    },
    {
      "name": "double_factorials_n3",
      "passed": true
    },
    {
      "name": "principal_Taylor_n3",
      "passed": true
    },
    {
      "name": "triplication_n4",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n4",
      "passed": true
    },
    {
      "name": "generating_moment_r4",
      "passed": true
    },
    {
      "name": "H_polynomial_n4",
      "passed": true
    },
    {
      "name": "double_factorials_n4",
      "passed": true
    },
    {
      "name": "principal_Taylor_n4",
      "passed": true
    },
    {
      "name": "triplication_n5",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n5",
      "passed": true
    },
    {
      "name": "generating_moment_r5",
      "passed": true
    },
    {
      "name": "H_polynomial_n5",
      "passed": true
    },
    {
      "name": "double_factorials_n5",
      "passed": true
    },
    {
      "name": "principal_Taylor_n5",
      "passed": true
    },
    {
      "name": "triplication_n6",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n6",
      "passed": true
    },
    {
      "name": "generating_moment_r6",
      "passed": true
    },
    {
      "name": "H_polynomial_n6",
      "passed": true
    },
    {
      "name": "double_factorials_n6",
      "passed": true
    },
    {
      "name": "principal_Taylor_n6",
      "passed": true
    },
    {
      "name": "triplication_n7",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n7",
      "passed": true
    },
    {
      "name": "generating_moment_r7",
      "passed": true
    },
    {
      "name": "H_polynomial_n7",
      "passed": true
    },
    {
      "name": "double_factorials_n7",
      "passed": true
    },
    {
      "name": "principal_Taylor_n7",
      "passed": true
    },
    {
      "name": "triplication_n8",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n8",
      "passed": true
    },
    {
      "name": "generating_moment_r8",
      "passed": true
    },
    {
      "name": "H_polynomial_n8",
      "passed": true
    },
    {
      "name": "double_factorials_n8",
      "passed": true
    },
    {
      "name": "principal_Taylor_n8",
      "passed": true
    },
    {
      "name": "triplication_n9",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n9",
      "passed": true
    },
    {
      "name": "generating_moment_r9",
      "passed": true
    },
    {
      "name": "H_polynomial_n9",
      "passed": true
    },
    {
      "name": "double_factorials_n9",
      "passed": true
    },
    {
      "name": "principal_Taylor_n9",
      "passed": true
    },
    {
      "name": "triplication_n10",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n10",
      "passed": true
    },
    {
      "name": "generating_moment_r10",
      "passed": true
    },
    {
      "name": "H_polynomial_n10",
      "passed": true
    },
    {
      "name": "double_factorials_n10",
      "passed": true
    },
    {
      "name": "principal_Taylor_n10",
      "passed": true
    },
    {
      "name": "triplication_n11",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n11",
      "passed": true
    },
    {
      "name": "generating_moment_r11",
      "passed": true
    },
    {
      "name": "H_polynomial_n11",
      "passed": true
    },
    {
      "name": "double_factorials_n11",
      "passed": true
    },
    {
      "name": "principal_Taylor_n11",
      "passed": true
    },
    {
      "name": "triplication_n12",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n12",
      "passed": true
    },
    {
      "name": "generating_moment_r12",
      "passed": true
    },
    {
      "name": "H_polynomial_n12",
      "passed": true
    },
    {
      "name": "double_factorials_n12",
      "passed": true
    },
    {
      "name": "principal_Taylor_n12",
      "passed": true
    },
    {
      "name": "triplication_n13",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n13",
      "passed": true
    },
    {
      "name": "generating_moment_r13",
      "passed": true
    },
    {
      "name": "H_polynomial_n13",
      "passed": true
    },
    {
      "name": "double_factorials_n13",
      "passed": true
    },
    {
      "name": "principal_Taylor_n13",
      "passed": true
    },
    {
      "name": "triplication_n14",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n14",
      "passed": true
    },
    {
      "name": "generating_moment_r14",
      "passed": true
    },
    {
      "name": "H_polynomial_n14",
      "passed": true
    },
    {
      "name": "double_factorials_n14",
      "passed": true
    },
    {
      "name": "principal_Taylor_n14",
      "passed": true
    },
    {
      "name": "triplication_n15",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n15",
      "passed": true
    },
    {
      "name": "generating_moment_r15",
      "passed": true
    },
    {
      "name": "H_polynomial_n15",
      "passed": true
    },
    {
      "name": "double_factorials_n15",
      "passed": true
    },
    {
      "name": "principal_Taylor_n15",
      "passed": true
    },
    {
      "name": "triplication_n16",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n16",
      "passed": true
    },
    {
      "name": "generating_moment_r16",
      "passed": true
    },
    {
      "name": "H_polynomial_n16",
      "passed": true
    },
    {
      "name": "double_factorials_n16",
      "passed": true
    },
    {
      "name": "principal_Taylor_n16",
      "passed": true
    },
    {
      "name": "triplication_n17",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n17",
      "passed": true
    },
    {
      "name": "generating_moment_r17",
      "passed": true
    },
    {
      "name": "H_polynomial_n17",
      "passed": true
    },
    {
      "name": "double_factorials_n17",
      "passed": true
    },
    {
      "name": "principal_Taylor_n17",
      "passed": true
    },
    {
      "name": "triplication_n18",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n18",
      "passed": true
    },
    {
      "name": "generating_moment_r18",
      "passed": true
    },
    {
      "name": "H_polynomial_n18",
      "passed": true
    },
    {
      "name": "double_factorials_n18",
      "passed": true
    },
    {
      "name": "principal_Taylor_n18",
      "passed": true
    },
    {
      "name": "triplication_n19",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n19",
      "passed": true
    },
    {
      "name": "generating_moment_r19",
      "passed": true
    },
    {
      "name": "H_polynomial_n19",
      "passed": true
    },
    {
      "name": "double_factorials_n19",
      "passed": true
    },
    {
      "name": "principal_Taylor_n19",
      "passed": true
    },
    {
      "name": "triplication_n20",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n20",
      "passed": true
    },
    {
      "name": "generating_moment_r20",
      "passed": true
    },
    {
      "name": "H_polynomial_n20",
      "passed": true
    },
    {
      "name": "double_factorials_n20",
      "passed": true
    },
    {
      "name": "principal_Taylor_n20",
      "passed": true
    },
    {
      "name": "triplication_n21",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n21",
      "passed": true
    },
    {
      "name": "generating_moment_r21",
      "passed": true
    },
    {
      "name": "H_polynomial_n21",
      "passed": true
    },
    {
      "name": "double_factorials_n21",
      "passed": true
    },
    {
      "name": "principal_Taylor_n21",
      "passed": true
    },
    {
      "name": "triplication_n22",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n22",
      "passed": true
    },
    {
      "name": "generating_moment_r22",
      "passed": true
    },
    {
      "name": "H_polynomial_n22",
      "passed": true
    },
    {
      "name": "double_factorials_n22",
      "passed": true
    },
    {
      "name": "principal_Taylor_n22",
      "passed": true
    },
    {
      "name": "triplication_n23",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n23",
      "passed": true
    },
    {
      "name": "generating_moment_r23",
      "passed": true
    },
    {
      "name": "H_polynomial_n23",
      "passed": true
    },
    {
      "name": "double_factorials_n23",
      "passed": true
    },
    {
      "name": "principal_Taylor_n23",
      "passed": true
    },
    {
      "name": "triplication_n24",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n24",
      "passed": true
    },
    {
      "name": "generating_moment_r24",
      "passed": true
    },
    {
      "name": "H_polynomial_n24",
      "passed": true
    },
    {
      "name": "double_factorials_n24",
      "passed": true
    },
    {
      "name": "principal_Taylor_n24",
      "passed": true
    },
    {
      "name": "triplication_n25",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n25",
      "passed": true
    },
    {
      "name": "generating_moment_r25",
      "passed": true
    },
    {
      "name": "H_polynomial_n25",
      "passed": true
    },
    {
      "name": "double_factorials_n25",
      "passed": true
    },
    {
      "name": "principal_Taylor_n25",
      "passed": true
    },
    {
      "name": "triplication_n26",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n26",
      "passed": true
    },
    {
      "name": "generating_moment_r26",
      "passed": true
    },
    {
      "name": "H_polynomial_n26",
      "passed": true
    },
    {
      "name": "double_factorials_n26",
      "passed": true
    },
    {
      "name": "principal_Taylor_n26",
      "passed": true
    },
    {
      "name": "triplication_n27",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n27",
      "passed": true
    },
    {
      "name": "generating_moment_r27",
      "passed": true
    },
    {
      "name": "H_polynomial_n27",
      "passed": true
    },
    {
      "name": "double_factorials_n27",
      "passed": true
    },
    {
      "name": "principal_Taylor_n27",
      "passed": true
    },
    {
      "name": "triplication_n28",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n28",
      "passed": true
    },
    {
      "name": "generating_moment_r28",
      "passed": true
    },
    {
      "name": "H_polynomial_n28",
      "passed": true
    },
    {
      "name": "double_factorials_n28",
      "passed": true
    },
    {
      "name": "principal_Taylor_n28",
      "passed": true
    },
    {
      "name": "triplication_n29",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n29",
      "passed": true
    },
    {
      "name": "generating_moment_r29",
      "passed": true
    },
    {
      "name": "H_polynomial_n29",
      "passed": true
    },
    {
      "name": "double_factorials_n29",
      "passed": true
    },
    {
      "name": "principal_Taylor_n29",
      "passed": true
    },
    {
      "name": "triplication_n30",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n30",
      "passed": true
    },
    {
      "name": "generating_moment_r30",
      "passed": true
    },
    {
      "name": "H_polynomial_n30",
      "passed": true
    },
    {
      "name": "double_factorials_n30",
      "passed": true
    },
    {
      "name": "principal_Taylor_n30",
      "passed": true
    },
    {
      "name": "triplication_n31",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n31",
      "passed": true
    },
    {
      "name": "generating_moment_r31",
      "passed": true
    },
    {
      "name": "H_polynomial_n31",
      "passed": true
    },
    {
      "name": "double_factorials_n31",
      "passed": true
    },
    {
      "name": "principal_Taylor_n31",
      "passed": true
    },
    {
      "name": "triplication_n32",
      "passed": true
    },
    {
      "name": "whole_shifted_angular_n32",
      "passed": true
    },
    {
      "name": "generating_moment_r32",
      "passed": true
    },
    {
      "name": "H_polynomial_n32",
      "passed": true
    },
    {
      "name": "double_factorials_n32",
      "passed": true
    },
    {
      "name": "principal_Taylor_n32",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-12",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-11",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-10",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-9",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-8",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-7",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-6",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-5",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-4",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-3",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-2",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p-1",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p0",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p1",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p2",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p3",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p4",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p5",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p6",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p7",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p8",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p9",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p10",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p11",
      "passed": true
    },
    {
      "name": "formal_ODE_power_p12",
      "passed": true
    },
    {
      "name": "linear_beta_correction",
      "passed": true
    },
    {
      "name": "quadratic_beta_correction",
      "passed": true
    },
    {
      "name": "total_beta_correction",
      "passed": true
    },
    {
      "name": "formal_first_remainder_order",
      "passed": true
    },
    {
      "name": "theta_F_leading_m0",
      "passed": true
    },
    {
      "name": "theta_F_first_m0",
      "passed": true
    },
    {
      "name": "theta_F_leading_m1",
      "passed": true
    },
    {
      "name": "theta_F_first_m1",
      "passed": true
    },
    {
      "name": "theta_F_leading_m2",
      "passed": true
    },
    {
      "name": "theta_F_first_m2",
      "passed": true
    },
    {
      "name": "theta_F_leading_m3",
      "passed": true
    },
    {
      "name": "theta_F_first_m3",
      "passed": true
    },
    {
      "name": "theta_F_leading_m4",
      "passed": true
    },
    {
      "name": "theta_F_first_m4",
      "passed": true
    },
    {
      "name": "theta_F_leading_m5",
      "passed": true
    },
    {
      "name": "theta_F_first_m5",
      "passed": true
    },
    {
      "name": "theta_F_leading_m6",
      "passed": true
    },
    {
      "name": "theta_F_first_m6",
      "passed": true
    },
    {
      "name": "theta_F_leading_m7",
      "passed": true
    },
    {
      "name": "theta_F_first_m7",
      "passed": true
    },
    {
      "name": "theta_F_leading_m8",
      "passed": true
    },
    {
      "name": "theta_F_first_m8",
      "passed": true
    },
    {
      "name": "theta_F_leading_m9",
      "passed": true
    },
    {
      "name": "theta_F_first_m9",
      "passed": true
    },
    {
      "name": "theta_F_leading_m10",
      "passed": true
    },
    {
      "name": "theta_F_first_m10",
      "passed": true
    },
    {
      "name": "theta_F_leading_m11",
      "passed": true
    },
    {
      "name": "theta_F_first_m11",
      "passed": true
    },
    {
      "name": "theta_F_leading_m12",
      "passed": true
    },
    {
      "name": "theta_F_first_m12",
      "passed": true
    },
    {
      "name": "theta_K_first_m0",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m0",
      "passed": true
    },
    {
      "name": "theta_K_first_m1",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m1",
      "passed": true
    },
    {
      "name": "theta_K_first_m2",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m2",
      "passed": true
    },
    {
      "name": "theta_K_first_m3",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m3",
      "passed": true
    },
    {
      "name": "theta_K_first_m4",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m4",
      "passed": true
    },
    {
      "name": "theta_K_first_m5",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m5",
      "passed": true
    },
    {
      "name": "theta_K_first_m6",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m6",
      "passed": true
    },
    {
      "name": "theta_K_first_m7",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m7",
      "passed": true
    },
    {
      "name": "theta_K_first_m8",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m8",
      "passed": true
    },
    {
      "name": "theta_K_first_m9",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m9",
      "passed": true
    },
    {
      "name": "theta_K_first_m10",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m10",
      "passed": true
    },
    {
      "name": "theta_K_first_m11",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m11",
      "passed": true
    },
    {
      "name": "theta_K_first_m12",
      "passed": true
    },
    {
      "name": "ordinary_K_first_m12",
      "passed": true
    },
    {
      "name": "P_Q_over_P_W_first",
      "passed": true
    },
    {
      "name": "K_scaling_sigma_power",
      "passed": true
    },
    {
      "name": "angular_endpoint_total",
      "passed": true
    },
    {
      "name": "angular_relative_error_power",
      "passed": true
    }
  ],
  "scope": "Finite exact algebra only; no numerical/asymptotic/tail certificate.",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "executable": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "source_sha256": "4a9885624e82bbfdb74b0645a38dbd83984f4ec50779abd58c3a90c171e3d573",
  "beta_first_correction": "-5/36",
  "F_second_formal_coefficient": "-35/2592",
  "K_first_correction": "19/36"
}

```


# Complete accompanying file: exact_kernel_checks.py

```python
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
from datetime import datetime, timezone
import json

def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]: p.pop()
    return p

def add(p,q):
    r=[Q(0)]*max(len(p),len(q))
    for i,a in enumerate(p): r[i]+=a
    for i,a in enumerate(q): r[i]+=a
    return trim(r)

def scale(p,a): return trim([x*a for x in p])
def mul(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return trim(r)

def power(p,n):
    r=[Q(1)]
    for _ in range(n): r=mul(r,p)
    return r

def deriv(p,n=1):
    for _ in range(n): p=[(i+1)*p[i+1] for i in range(len(p)-1)] or [Q(0)]
    return trim(p)

def poch(a,n):
    r=Q(1)
    for j in range(n): r*=a+j
    return r

def integral(p): return sum((2*a/Q(i+1) for i,a in enumerate(p) if i%2==0),Q(0))

C=[[Q(1)],[Q(0),Q(3)]]
for n in range(1,21):
    C.append(scale(add(scale([Q(0)]+C[n],2*n+3),scale(C[n-1],-(n+2))),Q(1,n+1)))
counts=dict(exponential_projection=0,angular_integral=0,weighted_rodrigues=0,orthogonal_norm=0,beta_generator=0)

for N in range(21):
    p=[Q(0)]
    for n in range(N%2,N+1,2):
        r=(N-n)//2
        a=Q(1)/(2**n*poch(Q(3,2),n)*4**r*factorial(r)*poch(Q(n)+Q(5,2),r))
        p=add(p,scale(C[n],a))
    assert p==[Q(0)]*N+[Q(1,factorial(N))]
    counts['exponential_projection']+=1

for n in range(21):
    p=[Q(0)]
    for r in range(n//2+1):
        term=mul([Q(0)]*(n-2*r)+[Q(1)],power([Q(-1),Q(0),Q(1)],r))
        p=add(p,scale(term,comb(n,2*r)*poch(Q(1,2),r)/poch(Q(2),r)))
    p=scale(p,poch(Q(3),n)/factorial(n))
    assert p==C[n]
    counts['angular_integral']+=1
    norm=integral(mul([Q(1),Q(0),Q(-1)],mul(C[n],C[n])))
    assert norm==Q(2*(n+1)*(n+2),2*n+3)
    counts['orthogonal_norm']+=1

for n in range(17):
    lhs=mul([Q(1),Q(0),Q(-1)],C[n])
    rhs=scale(deriv(power([Q(1),Q(0),Q(-1)],n+1),n),Q((-1)**n*(n+2),2**(n+1)*factorial(n)))
    assert lhs==rhs
    counts['weighted_rodrigues']+=1

for n in range(41):
    phi_coeff=Q((n+1)*(n+2),2*factorial(n))
    beta_moment=poch(Q(1),n)/poch(Q(3,2),n)
    assert phi_coeff*beta_moment==poch(Q(3),n)/(factorial(n)*poch(Q(3,2),n))
    counts['beta_generator']+=1

result=dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),arithmetic='Python standard-library exact integers and Fraction',status='all finite normalization checks passed',counts=counts,total=sum(counts.values()),scope='Finite exact normalization cross-checks; the complete infinite-series and sector theorems are the written proof, not certified by these samples',native_request=False)
out=Path(__file__).resolve().with_suffix('.json')
assert not out.exists(), 'Preserve each actual output; do not overwrite'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))

```


# Complete accompanying file: exact_kernel_checks.json

```text
{
  "timestamp_utc": "2026-09-08T22:14:00.655722+00:00",
  "arithmetic": "Python standard-library exact integers and Fraction",
  "status": "all finite normalization checks passed",
  "counts": {
    "exponential_projection": 21,
    "angular_integral": 21,
    "weighted_rodrigues": 17,
    "orthogonal_norm": 21,
    "beta_generator": 41
  },
  "total": 121,
  "scope": "Finite exact normalization cross-checks; the complete infinite-series and sector theorems are the written proof, not certified by these samples",
  "native_request": false
}

```


# Fresh complete verification boundary

Independently verify BOTH complete exact statements: the actual full infinite defect asymptotic with its strictly negative B_* and N not in E2, AND the nonexistence of ANY C2-in-each-Cm radial graph pair with arbitrary real first velocities and o(epsilon^2) full complex far-field difference at this auxiliary double-sphere base under the specified LINEAR illumination path. All complete new angular, Watson, completed-product and physical proofs are appended, as is the complete M45 carrying packet with full M44/M43/M40/M35/M34/M33 statements, analytic tails and supplied certificates. Earlier conditional Watson/contrast boundary notes in those preserved sources describe their earlier scope; they are not premises and the current new proofs must actually discharge the needed sector hypotheses. Check the WHOLE localized-symbol infinite sums and integer remainders, lower angular and double D tails, both Q tails, exact two endpoint density equality, true entire D/Q factors, complete product transfer including the entire resolvent tail, all standing-times-E7 and small-type errors, Ev factor1/2, leading Q/plane cancellation, next1/w correction and both xi scalings. The explicit MU_SYMBOL_RECURRENCE supplement is a complete independent alternate proof of the mu-symbol premise; no radial derivative of an uncontrolled remainder is required. Then check actual arbitrary-velocity shape dependence and strong Taylor topology, common outgoing first/second fields via full far-field equality and Rellich, exact all-azimuthal homogeneous kernel with its full infinite inverse proof/certificate, interpolation shift g-f-f^2/R, unchanged ALL l>=2 central coefficients, and direct E2 necessity. The M39 physical source and full collar supplement are supplied for their Sections2-4 shape/trace arguments; its paired-block sufficiency is not invoked for this nonexistence theorem. All three new exact checkers with original outputs are included for reproducibility, but finite algebra never substitutes for all-tail analytic proofs. Original fixed coefficient-one plane uniqueness and an exact original obstacle pair remain UNRESOLVED. No nonlinear/curved incident path, other base, or nonsmooth-in-parameter family is classified. Return every real error/gap; no previous or helper verdict is a premise.

```


# Fresh complete verification boundary

Verify the whole combined statement, not only the final contradiction. Check the direct two-root beta integral on the imaginary Stokes ray, full actual coefficient symbols and errors, the additive resolvent allowing zeros and completed-product output multipliers, exact constants/phases/explicit subsequence and infinite-zero claims. Check the full modified incident-to-defect equations, finite and infinite harmonic modes, all smooth first velocities, distribution rotation bounds, inner strict type, isolated-block criterion and genuine noncanonical forcing sharpness example. Check actual C2 shape/incident-to-far-field differentiation with the nonzero incident F2 retained; do not infer physical agreement from formal jets. The complete M46 mathematical packet, including every carrying proof and finite certificate, is appended. A prior correct verdict or author/peer confidence is not a premise. The claim concerns a distribution-Herglotz second field coefficient or strong D-prime density jet, not all paths pointwise Herglotz and only locally C2 as fields. No arbitrary-entire nonexistence, parameter-one continuation or original full fixed-plane uniqueness is asserted. Return every actual gap/error; do not silently strengthen or narrow hypotheses.

```


# Complete accompanying file: proof.md

```text
# Distributional incident jets versus locally smooth Herglotz-valued paths

Author: root, Device A, requested GPT-6 Astra / ultra. Written during continuation 009. This is a scope countertest, not a physical same-plane counterexample. No native verification verdict is used as a premise.

## 1. Definitions and exact claims

Fix k>0. For a distribution mu on the real unit sphere define

    E_k mu(z) = <mu(omega), exp(i k z dot omega)>, z in C^3.

Distribution pairings are complex linear in the test function. A finite measure and a smooth density are particular distributions; the coefficient-one incident plane wave is E_k delta_d. Here “distribution-Herglotz” means this entire class, not just the often narrower L2-density class.

Claim A. A globally defined smooth solution v of (Delta+k^2)v=0 is tempered if and only if v=E_k mu for a distribution mu on S^2. Such a representation is unique. It extends holomorphically to C^3 and satisfies

    |v(z)| <= C (1+|z|)^M exp(k |Im z|)                 (1)

for some finite M,C. In particular all these v have polynomial pointwise growth on R^3. Conversely any polynomially bounded smooth global Helmholtz solution is tempered and has this representation.

Claim B. Suppose an entire Helmholtz field v is a limit, in C^infinity on each real compact, of finite spherical regular waves. There is a C^infinity map I:(-epsilon_0,epsilon_0)->C^infinity_loc(R^3) such that

    I(0)=U0, I'(0)=p-U0, I''(0)=2v,
    I(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v
                  + a remainder flat at epsilon=0,     (2)

where U0 and p are any fixed distribution-Herglotz fields. For every nonzero epsilon the correction to (1-epsilon)U0+epsilon p has a smooth finite spherical-harmonic Herglotz density. Thus every I(epsilon), including I(0), is distribution-Herglotz. Flatness in (2) holds after every fixed number of parameter and spatial derivatives on every fixed compact. Claim B does not assert any common distribution bound on the normalized second-order correction.

Claim C. If v in Claim B is not distribution-Herglotz, I cannot have a representing density curve that is twice differentiable at zero in D'(S^2). Nor can its normalized second-order densities be bounded uniformly by one fixed finite-order distribution seminorm. These conclusions do not contradict the field curve's C^infinity local smoothness.

Application D. Apply Claim B to the entire quadratic correction v2 of the complete c008 M47 construction, with its unchanged real graph coefficients f_R,g_R and auxiliary base U0=j1(r)Psi, k=1, p=exp(iz). The resulting Herglotz-valued incident path gives actual far-field difference O(epsilon^3) on those graphs in each fixed C^m observation norm. No equality at nonzero epsilon, no graph continuation to epsilon=1, and no pair for the original fixed coefficient-one plane wave is claimed.

## 2. Proof of Claim A without a normal-derivative shortcut

For a distribution mu on the compact sphere, continuity means that for some integer M and C,

    |<mu,phi>| <= C max_{j<=M} ||nabla_S^j phi||_infinity.

Differentiating the exponential in a finite smooth atlas bounds this expression by the right side of (1): each fixed tangential derivative produces a polynomial in z with uniformly bounded smooth coefficients, while |exp(i k z dot omega)|<=exp(k |Im z|). Complex differentiation under the continuous pairing proves holomorphy and the Helmholtz equation. Restriction to real z is polynomially bounded, hence tempered.

Conversely let v be a tempered distribution solving the equation, and take the Fourier convention Fv(xi)=int exp(-i x dot xi)v(x) dx. Its transform T satisfies

    (|xi|^2-k^2) T = 0.                               (3)

For any smooth compactly supported test function whose support is disjoint from |xi|=k, division by |xi|^2-k^2 in (3) shows T annihilates it. Thus T is supported on that compact sphere. We must also rule out normal derivatives of surface distributions; support alone would not do so.

Put g(xi)=|xi|^2-k^2. In a collar of the sphere, g is a smooth normal coordinate because grad g is nonzero there. Any smooth function phi that vanishes on the sphere factors in this collar as g psi: in coordinates (omega,t=g), the fundamental theorem of calculus gives

    phi(omega,t)=t int_0^1 partial_t phi(omega,s t) ds.

A cutoff equal to one near the sphere permits this factorization to be used with a compactly supported psi, without changing T(phi). Equation (3) therefore says T(phi)=0 whenever phi has zero restriction to the sphere. Choose a fixed smooth compactly supported extension operator L from test functions on S^2 to the collar, satisfying (L f)(k omega)=f(omega). Define nu(f)=T(L f). This is a continuous distribution on S^2, and the preceding annihilation gives

    T(phi)=<nu(omega),phi(k omega)>.

Fourier inversion yields v=(2pi)^(-3) E_k nu as distributions. The right side is a smooth entire function, so equality is pointwise for the original smooth v. A different Fourier normalization only changes the harmless nonzero factor in the density. Injectivity follows by applying the Fourier transform and testing arbitrary L f. This proves Claim A, including the elimination of all normal derivative terms.

## 3. Finite spherical waves and the M47 approximation hypothesis

Use orthonormal complex spherical harmonics Y_lm. The plane-wave expansion gives

    int_S2 exp(i k x dot omega) Y_lm(omega) dOmega
       =4pi i^l j_l(k|x|) Y_lm(x/|x|).                (4)

Consequently every finite sum sum c_lm j_l(kr)Y_lm(theta) is E_k of the smooth finite density (4pi)^(-1) sum i^(-l)c_lm Y_lm. Formula (4) follows either by orthogonality in the full plane-wave expansion or by the Funk-Hecke integral; the phases here match the plus sign in E_k. At x=0 take the regular entire extension.

For application D the complete M47 proof supplies regular coefficients c_lm=alpha_lm+i beta_lm with |c_lm|<=C B^l, and a finite set of azimuthal orders. This is more than enough for partial sums to converge in C^infinity on each real compact. One direct check uses the homogeneous solid harmonic H_lm(z)=r^l Y_lm(z/r) and

    j_l(k r)/r^l = k^l/(2l+1)!!
       * sum_{q>=0} (-k^2 z dot z/2)^q /
           [q! product_{s=1}^q (2l+2s+1)].             (5)

This is an entire function of z dot z. On |z|<=R the series factor is at most exp(k^2 R^2/[2(2l+3)]). The solid-harmonic reproducing identity

    H_lm(z)=(2l+1)!!/(4pi l!)
              * int_S2 (z dot omega)^l Y_lm(omega)dOmega

and Cauchy-Schwarz bound it by (2l+1)!! R^l/(sqrt(4pi) l!). Combining with (5) bounds the degree-l contribution by a polynomial in l times C(B k R)^l/l!. This summable majorant proves compact complex convergence; Cauchy estimates on a slightly larger compact give every fixed spatial derivative. Thus no density approximation theorem with hidden domain hypotheses is needed for D.

## 4. Explicit smooth dyadic interpolation

Let ||f||_n be the maximum of real spatial derivatives through order n on |x|<=n. By the approximation hypothesis choose finite regular waves p_n such that

    ||p_n-v||_n <= 2^(-n^2), n>=1.                  (6)

Choose a nonnegative C^infinity bump eta that is zero outside [1/2,2], strictly positive in (1/2,2), and flat at both endpoints. For 0<|epsilon|<1/4 put

    chi_n(epsilon)=eta(2^n |epsilon|)
                        / sum_{j>=1} eta(2^j |epsilon|),
    V(epsilon)=sum_{n>=1} chi_n(epsilon) p_n.          (7)

The denominator is positive. At each nonzero epsilon only finitely many (indeed at most three) terms occur. On any neighborhood avoiding zero all sums are locally finite and smooth. Dyadic rescaling and compactness of one dyadic fundamental interval show, for each q,

    |partial_epsilon^q chi_n(epsilon)| <= C_q |epsilon|^(-q)

on its support, with constants independent of n. Active indices satisfy |n-log_2(1/|epsilon|)|<1. Set V(0)=v. For any fixed spatial compact, derivative order m, parameter order q and power L, sufficiently small epsilon has all active n>=m and containing that compact. Since sum chi_n=1, (6) gives

    ||partial_epsilon^q(V(epsilon)-v)||_{C^m(K)}
       <= C_q |epsilon|^(-q) max_active_n 2^(-n^2)
       = O(|epsilon|^L).                              (8)

For q>0 the equality uses sum partial^q chi_n=0. The quadratic exponent n^2 dominates every fixed multiple of log_2(1/|epsilon|). Repeated difference quotients and (8) show V is C^infinity into C^infinity_loc, with every positive-order derivative at zero equal to zero. Each V(epsilon), epsilon nonzero, is a finite sum of fields (4), with a smooth finite harmonic density. Define I by (2) with V replacing v. This proves Claim B.

## 5. Distribution topology is the missing uniform condition

The map E_k:D'(S^2)->C^infinity_loc(R^3) is continuous when distributions carry their strong topology. To see this directly, for fixed real compact K and finitely many spatial derivatives, all test functions (ik omega)^alpha exp(i k x dot omega), x in K, form a bounded subset of C^infinity(S^2). Strong convergence of distributions is uniform on that set. If mu(epsilon) is twice differentiable at zero in D' and E_k mu(epsilon)=I(epsilon), continuity gives E_k mu''(0)=I''(0)=2v. This is impossible if v is not distribution-Herglotz, by Claim A.

Let lambda_epsilon be the unique finite-density distribution representing V(epsilon). Suppose |<lambda_epsilon,phi>|<=C||phi||_{C^M} uniformly for small nonzero epsilon, for one fixed M,C. Along epsilon_j->0 the functionals extend to a bounded subset of the dual of the separable Banach space C^M(S^2). Banach-Alaoglu and a diagonal extraction on a countable dense set yield a weak-star convergent subsequence with limit lambda. Its restriction to C^infinity is a distribution. Evaluating the exponential tests and using (8) gives E_k lambda=v, a contradiction. This proves Claim C. The assertion concerns the normalized second correction, not a claimed lower bound on the unnormalized densities of I.

## 6. Actual scattering application and exact limitation

The complete M47 proof establishes actual smooth radial graphs R+epsilon f_R+epsilon^2 g_R, R=a,b, and actual scattered far-field difference O(epsilon^3) under the incident I_0(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v2. It also establishes uniform exterior Dirichlet solution estimates for these graphs for sufficiently small epsilon. Those are the only physical inputs used here; the full proof must accompany a fresh submission of D.

For each graph separately, scattering depends linearly on the incident boundary trace. The difference between incidents I(epsilon) and I_0(epsilon) is epsilon^2[V(epsilon)-v2]. By (8) it is flat in every fixed spatial norm on a ball containing all the graphs. Uniform Dirichlet-to-far-field bounds from the M47 collar argument therefore make the change in each actual far field flat as well. Subtracting the two obstacles preserves the existing O(epsilon^3) estimate. This proves D without asserting that finite matching becomes exact equality.

If the c009 two-saddle and incident-range candidates later prove that this v2 cannot be tempered, Claims B-C still apply: the incident curve can be Herglotz at each parameter while its second derivative leaves that class. Conversely a theorem expressly requiring a distribution-Herglotz second jet survives this countertest. The original target fixes one coefficient-one plane wave at one k,d throughout, and none of these auxiliary varying-incident paths supplies its missing global proof or exact physical counterexample.

## 7. Source and verification scope

Claim A is an independently written standard Fourier-distribution argument. Related primary literature located and read in this continuation: Barceló, Folch-Gabayet, Luque, Pérez-Esteva and Vilela, arXiv:2004.01508v1, definitions (7), (21)-(22) and Corollary 1.11; it characterizes spherical distribution extensions through weighted real-space growth. No quoted proof or Sobolev equivalence from that paper is a premise of the elementary argument above. Claim B is the explicit interpolation proof here. D relies on the complete c008 M47 proof, not its verifier verdict. Fresh verification status for this document is NOT_SUBMITTED at writing.


# Complete accompanying file: EXPLICIT_ESCAPE_EXAMPLE.md

```text
# An unconditional non-tempered jet example

This accompanies PROOF.md and does not depend on the pending actual-contrast theorem. Set k=1, zeta=(sqrt(2),0,i), so zeta dot zeta=1, and define

    v(x)=exp(i sqrt(2) x_x-x_z).

It is a globally holomorphic Helmholtz solution. On x=(0,0,-s), |v(x)|=exp(s), so Claim A of PROOF.md proves v is not tempered and has no real-direction spherical-distribution representation. This is a complex-direction incident field, not an original admissible plane incidence.

The finite spherical approximants required in Claim B exist explicitly. The complex-direction plane-wave expansion is

    v(r theta)=sum_(l>=0) (2l+1)i^l j_l(r) P_l(zeta dot theta).

For each l, P_l(zeta dot theta), restricted to real theta in S^2, is a complex spherical harmonic of degree l. Indeed r^l P_l((zeta dot x)/r) is a homogeneous harmonic polynomial when zeta dot zeta=1; this follows by substituting the Legendre differential equation into the Cartesian Laplacian. The displayed expansion follows from the entire one-variable identity exp(i r t)=sum (2l+1)i^l j_l(r)P_l(t), first on real t in [-1,1] and then for every complex t by uniform compact convergence. The finite polynomial formula for P_l bounds it and its fixed derivatives on compact t sets by a polynomial times a fixed geometric factor. Combined with the double-factorial decay of j_l on bounded r, this proves compact convergence with all spatial derivatives; the regular origin extension follows from the solid harmonics. Thus its degree-L partial sum is a finite regular wave with a smooth finite harmonic density by equation (4) in PROOF.md.

Choose those partial sums to achieve the explicit tolerances (6), and apply the dyadic formula (7). With U0=0 and p=exp(i x_z), the resulting

    I(epsilon)=epsilon p+epsilon^2 V(epsilon), I(0)=0,

is C^infinity in the local smooth-field topology, is distribution-Herglotz at every epsilon, and has I''(0)=2v outside the distribution-Herglotz class. The choice U0=0 is solely a transparent functional example. The same proof permits the actual auxiliary dipole U0 without changing the escaping second jet. This explicitly disproves the inference from pointwise membership plus local C^2 smoothness to distribution-Herglotz membership of the second jet. It does not disprove a claim requiring C^2 in the density-distribution topology.

No scattering pair is asserted in this unconditional example; the separate physical O(epsilon^3) application uses the full M47 correction instead of this v. All claims here have complete proofs independent of a numerical residual or native verdict. Fresh status: NOT_SUBMITTED at writing.

```


# Complete accompanying file: proof.md

```text
# Entire quadratic incident correction and actual second-order agreement

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded exact construction. No frozen linear-path theorem is changed;
no verifier verdict is a premise. The original fixed-plane Goal is unchanged.

## 1. Exact statement

Let k=1, d=e_z, and let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z)
and kappa_R=j_1'(R). The origin value of U_0 is its entire extension.
Use the complete canonical first-order field W_p=p+V_p and its real
analytic real velocities f_a,f_b, so that V_p is outgoing and smooth
on r>=a and

    W_p(Rtheta)=-kappa_R Psi f_R, R=a,b.                  (1.1)

There exist a globally entire Helmholtz function v_2 and real analytic
real functions g_a,g_b such that the actual radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2       (1.3)

have full complex scattered far-field difference O(epsilon^3) in every
fixed C^m(S^2) norm. The regular coefficients defining v_2 grow at most
geometrically, and its series extends holomorphically to all of C^3.
The common outgoing second-order remainder is smooth on r>=a. No
finite-measure Herglotz representation or bounded real-space incident
field is asserted for v_2.

The same graphs give O(epsilon^3) agreement for the endpoint-preserving
polynomial incident path

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                   +epsilon^2(1-epsilon)v_2. (1.4)

This incident field is exactly p at epsilon=1, but admissibility and
far-field agreement of the graphs are proved only for small epsilon.
There is no assertion of data equality at nonzero epsilon or graph
control at epsilon=1. The plane coefficient is epsilon in both paths.

Small epsilon makes (1.2) positive, smooth, strictly nested radial
graphs, hence bounded one-sided smooth obstacles with connected
individual exteriors. The result is a curved-illumination test at an
auxiliary Herglotz base, not an original coefficient-one plane pair.

## 2. Actual complete quadratic load has factorial angular decay

Define Q_R=f_R partial_r W_p(R). The canonical W_p has azimuthal modes
0,2 and f_R has modes -1,1, so Q_R has only -1,1,3. With t=theta_z,
s=sqrt(1-t^2) and the complete first-order amplitudes

    K_R=sum Y_l h_l(R)P_l''/h_l(a),
    A_R=partial_r[p+sum X_l h_l(r)P_l/h_l(a)] at R,
    L_R=sum Y_l h_l'(R)P_l''/h_l(a),

direct multiplication gives the exact three components

    Q_R^(-1)=-exp(-i phi)s K_R# A_R/kappa_R,
    Q_R^(1)=-exp(i phi)s[K_R A_R+(1-t^2)K_R# L_R]/kappa_R,
    Q_R^(3)=-exp(3i phi)s^3 K_R L_R/kappa_R.             (2.1)

Here F#(t)=conjugate(F(conjugate(t))). These are whole-sphere smooth
expressions: the factors exp(-i phi)s, exp(i phi)s and exp(3i phi)s^3
are bar(Psi), Psi and Psi^3.

The full first-order construction, rather than merely smoothness,
gives constants C,A with

    |X_l|+|Y_l|<=C A^l/l!.                               (2.2)

Indeed its exact row bound is |S_l|<=|q_l|+
30l H_(l-2)^*||S||_infinity, where
|q_l|<=C16^l/(2l-3)!! and
H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!]. Both terms satisfy an A1 bound
after changing the geometric constant. The fixed finite certificate
and the analytic infinite-tail inverse prove the bounded S used here.
Passing to Y_l=S_l-S_(l+2), applying the triangular B tail, and adding
the incident coefficients to form X all preserve A1. No finite
truncation is used to infer (2.2).

For each fixed R, the multipliers h_l(R)/h_l(a), h_l'(R)/h_l(a)
grow at most geometrically times a polynomial in l, by the complete
Hankel bounds and h_l'=h_(l-1)-(l+1)h_l/R. The finite Legendre formula
bounds its polynomial coefficients and fixed derivatives by C^l
times a polynomial in l. Thus K_R,A_R,L_R and every product in (2.1)
are entire functions of t of finite exponential type C exp(A|t|).

In an orthonormal spherical-harmonic basis their full coefficients
therefore satisfy

    |Q_(R,lm)|<=C B^l/l!, Q_(R,lm)=0 unless m=-1,1,3.    (2.3)

For a direct proof, each component is exp(im phi)s^|m|F_m(t), with
F_m entire of finite exponential type. Cauchy's estimate gives
Taylor coefficients bounded by C A^n/n!. Its Taylor polynomial
through degree l-|m|-1, multiplied by exp(im phi)s^|m|, is a
combination of spherical harmonics of degrees below l. Orthogonality
against degree l leaves only the uniform Taylor remainder, bounded
by C B^l/l! after the fixed shifts are absorbed. The L2 norm of the
test harmonic is one. This proves (2.3) at every sufficiently large
degree; finitely many exceptions enlarge C. Mere smoothness or
supergeometric decay would not supply the particular A1 estimate
needed below.

## 3. Explicit real correction for every l=1 resonance equation

Set tau=y_1(b)/y_1(a), which is real and nonzero. Because (2.1) has
no azimuthal order zero,

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).        (3.1)

Both basis functions have squared norm N=8pi/3, and

    delta_+=N^-1 int bar(Psi)(Q_b-tau Q_a)dOmega,
    delta_-=N^-1 int Psi(Q_b-tau Q_a)dOmega.             (3.2)

The coefficient delta_+ is real. Indeed
div Im(bar(W_p)grad W_p)=0 in a<r<b and (1.1) imply

    b^2 kappa_b Im int bar(Psi)Q_b dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a dOmega.           (3.3)

At a j_1 zero, the Wronskian j_1 y_1'-j_1' y_1=1/R^2 gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (3.4)

This proves Im delta_+=0. No condition is imposed on delta_-.

Choose the real polynomial functions

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a). (3.5)

The exact degree-one projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi), P_1(Psi^3)=0.     (3.6)

For the first, the only possible degree-one order is m=-1, and its
coefficient is int|Psi|^4/int|Psi|^2
=(32pi/15)/(8pi/3)=4/5. The second has order three. Consequently

    P_1(tau kappa_a Psi h_a)=P_1(Q_b-tau Q_a).

Define desired Dirichlet traces

    F_R=-Q_R-kappa_R Psi h_R.                           (3.7)

Then

    P_1(F_b)=tau P_1(F_a).                              (3.8)

This is every complex degree-one compatibility equation: m=0 is
identically zero, m=-1 is corrected by the two real quadratic
parameters, and the remaining imaginary m=1 condition is supplied by
the actual flux (3.3). The real constant in h_a corrects its real
part. No division by Psi occurs at a pole. The added finite polynomial
preserves (2.3) and its finite azimuthal support.

## 4. Exact radial solution and the entire/outgoing split

Choose orthonormal Y_lm, with the l=1 phases proportional to Psi,
bar(Psi) and theta_z. For l!=1 put

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.        (4.1)

All these determinants are nonzero. For l=0 their nonvanishing follows
from sin(b-a)!=0, since b-a is in (pi,3pi/2). For l>=2,

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0.              (4.2)

The complete all-degree proof is the positive-Hankel argument in the
homogeneous-kernel source: the continuous outgoing phase derivative is
1/[r^2|h_l(r)|^2]; the positive Hankel-square polynomial increases
strictly from l=1 to every l>=2, whereas the l=1 phase increment
between a and b is pi. Every l>=2 increment is therefore in (0,pi).
Thus (4.2) excludes all extra shell resonances.

At l=1 choose

    A_1m=0, B_1m=F_(a,1m)/y_1(a).                     (4.3)

Equation (3.8) gives both boundary values. The unused regular
degree-one coefficient is set to zero for definiteness.

The quantitative tail is essential. Write D_l=(2l-1)!! and
E_l=(2l+1)!!. For each fixed R>0 the complete normalized Bessel
series give, in a sufficiently large tail,

    j_l(R)=R^l J_l(R)/E_l, y_l(R)=-D_l R^(-l-1)U_l(R),
    1/2<=J_l(R),U_l(R)<=2.                              (4.4)

For J the complete power series with denominator (l+3/2)_s tends
to one directly. For U the complete localized integral and its
entire factorial remainder, proved in the supplied Bessel-symbol
source, give U_l(R)->1. Only these fixed-radius eventual positive
bounds are needed; no complex-degree continuation is assumed.

The ratio j_l(a)|y_l(b)|/[j_l(b)|y_l(a)|] is at most
16xi^(2l+1), xi=a/b. It is below 1/2 in a sufficiently large tail.
Together with (4.4), this yields

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (4.5)

By (2.3), (3.7) and (4.1),

    |A_lm|<=C(l+1)xi^l D_l
             [|F_(a,lm)|b^(-l-1)+|F_(b,lm)|a^(-l-1)],
    |B_lm|<=C(l+1)xi^l
             [a^l|F_(b,lm)|+b^l|F_(a,lm)|]/E_l.

Since D_l/l!<=2^l and E_l>=(l+1)!, fixed constants C,H give

    |A_lm|<=C H^l, |B_lm|<=C H^l/(l!)^2               (4.6)

for all l,m, with finite exceptions absorbed in C. This computation
shows exactly why the regular coefficients are geometric, not merely
coefficients of a field with a finite convergence radius.

Define

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta), r>=a,
    Z=v_2+Z^s.                                         (4.7)

The sign is fixed by y_l=(h_l-j_l)/i: Z equals
sum(A_lm j_l+B_lm y_l)Y_lm. Its two boundary values are exactly F_a,F_b
once convergence is established.

Here is a global entire proof for the regular sum. Let
H_lm(x)=r^lY_lm(theta) be the homogeneous harmonic polynomial. Then

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (4.8)

For the finite azimuthal orders -1,1,3, the finite Legendre formula
and its polynomial normalization factors bound |H_lm(x)| on a
complex ball of radius M by C^l(1+l)^q M^l. The remaining series
there is bounded by E_l^-1 exp(C_M/[2(2l+3)]). Equations (4.6),(4.8)
give normal convergence of v_2 on every compact subset of C^3,
with every complex derivative. Each term is entire and solves
(Delta+1)u=0, so the sum does also. We assert this entire class;
geometric regular coefficients alone would not establish a finite
Herglotz measure or bounded real-space illumination.

For the outgoing sum, the exact bound

    |h_l(r)|<=D_l r^(-l-1)exp(r^2/(l+1))               (4.9)

on each real compact radial interval [a,M], its derivative recurrence,
and (4.6) prove convergence with every spatial derivative up to a.
Its inner trace has A1 spherical coefficients. The unique outgoing
spherical Dirichlet solution with this smooth trace has precisely
the coefficients -i B_lm h_l(r), so it equals this sum on compact
radial intervals. This proves outgoing radiation and a smooth full
far field without an invalid interchange with a nonuniform
large-radius asymptotic. Thus

    Z(Rtheta)+Q_R+kappa_R Psi h_R=0, R=a,b,             (4.10)

holds on the entire boundaries, with one common globally entire
incident v_2 and one common outgoing remainder on r>=a.

## 5. Actual moving obstacles and the O(epsilon^3) far-field error

Set

    g_R=h_R+f_R+f_R^2/R.                                (5.1)

These are real analytic real functions. The zero-order total field
for either ball is U_0 with zero scattered part. For incidence (1.3),
the first Eulerian coefficient is

    W=W_p-U_0=p-U_0+V_p,                                (5.2)

because it has the correct incident coefficient and the trace
-kappa_R Psi f_R. Outgoing Dirichlet uniqueness identifies it with
each obstacle's genuine shape derivative.

In the convention of coefficients of epsilon and epsilon^2, the
second whole-boundary Taylor equation is

    Z_R+f_R partial_r W(Rtheta)
                    +kappa_R Psi(g_R-f_R^2/R)=0.         (5.3)

This follows from partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Substituting
partial_r W=partial_r W_p-kappa_R Psi and (5.1) makes (5.3)
exactly (4.10). The constructed Z has incident coefficient v_2.
The difference between it and the genuine second Eulerian
coefficient is therefore outgoing with zero whole boundary trace.
Exterior Dirichlet uniqueness identifies them for each base obstacle.

To specify the actual remainder, use a fixed outer sphere S>b+1
and the map

    (r,theta) -> [r+chi(r)(epsilon f_R+epsilon^2 g_R)]theta,

equal to the identity near S. For small epsilon it is a smooth
diffeomorphism of the fixed annulus. Use the exact outgoing DtN T
at S. Its multipliers h_l'(S)/h_l(S) are O(l+1), with nonpositive
real form and strictly positive imaginary form, by the positive
Hankel polynomial and Wronskian. Adding a positive mass term to
the fixed-annulus Helmholtz form makes its real part coercive;
the removed mass term is compact. A zero kernel is proved by the
imaginary part, outer Cauchy uniqueness and continuation. Thus the
base form is invertible.

The pulled-back volume coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic. The right side is
<partial_r v_epsilon-Tv_epsilon,trace test> on the fixed sphere.
A Neumann series around the inverse at zero gives smooth parameter
dependence in H1. Smooth Dirichlet elliptic regularity on the inner
collar and interior regularity across S upgrade the Taylor remainder
to O(epsilon^3) in each fixed spatial norm after the first three
coefficients are subtracted. The complete physical two-jet proof
gives this fixed-domain argument for smooth graph paths; its proof
uses an arbitrary entire incident field on S, so replacing its
linear right side by the quadratic (1.3) changes no invertibility
or regularity step. In particular no Herglotz norm of v_2 is required.

On S the outgoing trace-to-far-field map is exactly

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                 -(Tphi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for each m because all observation
derivatives of the kernels are smooth. The genuine scattered
far fields therefore have O(epsilon^3) Taylor remainders in each
C^m norm. Their zero-order coefficients vanish; their first
coefficients are both V_p^infinity; their second coefficients are
both (Z^s)^infinity. Subtraction proves the assertion for (1.3).

The endpoint-preserving path (1.4) adds only the third incident
coefficient -v_2. The same actual fixed-domain argument is smooth
in epsilon and its coefficients through degree two are identical.
Thus its actual far-field difference is also O(epsilon^3).
All these assertions concern small epsilon only.

## 6. Exact resolution and scope

The test shows that the linear-path second-order obstruction can
be removed by a globally entire quadratic incident coefficient.
The finite resonance is corrected by the real polynomial (3.5);
the whole forcing, not a finite angular subset, is solved by
(4.1)--(4.8). The all-order regular coefficient bound is what
distinguishes this construction from an unproved shell extension.

For the frozen linear incident path the second coefficient had to
be purely outgoing. Here the regular part in (4.7) is supplied as
the changed incident coefficient. This is exactly the changed
hypothesis, so there is no conflict with the all-first-order
linear-path nonexistence theorem. No old assumptions or files
are changed.

The construction gives actual second-order agreement, not exact
data equality at nonzero epsilon, a higher-order convergent scheme,
control up to epsilon=1, or a fixed coefficient-one plane pair.
No native, Git/GitHub, Goal, B, installation, paid operation or
recursive worker was used by this author.



# Complete accompanying file: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md

```text
# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.

```


# Complete accompanying file: certify_complex_dipole.py

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: complex_dipole_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: CERTIFICATE_REPLAY.certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md

```text
# The homogeneous kernel and robustness of the m=1 second-order defect

Independent exact companion, 2026-09-09. No native verifier was called.
This concerns only the auxiliary complex dipole base, not an original
coefficient-one plane counterexample.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE` for the transfer-sign theorem.
- `CONDITIONAL_ON_EXPLICIT_M0_M2_COMMUTATOR_INJECTIVITY` for the complete
  kernel classification and robustness for all first-order solutions.

The stated injectivity premise is exactly the homogeneous infinite
operator treated in Sections 3–7 of the full first-order author proof,
not a conclusion inferred from a finite truncation or an earlier PASS.
The argument below does not reproduce that finite Arb certificate.
It makes the premise precise, derives the full-kernel conclusion from
it, and proves that its only freedom cannot alter the nonresonant
m=1 second-order forcing.

## 1. Exact all-degree signs of the outgoing transfer factors

Let a,b be the first two positive roots of j_1; k=1. Put

    tau_l=h_l(b)/h_l(a),  h_l=j_l+i y_l.

Then

    Im tau_0<0,  Im tau_1=0,  Im tau_l>0 for every l>=2.     (1.1)

**Proof.** Since h_l has no positive real zero, choose a continuous
argument alpha_l(r) on [a,b]. The Wronskian gives

    alpha_l'(r)=Im(h_l'(r)/h_l(r))
               =1/[r^2|h_l(r)|^2]>0.                       (1.2)

Use the exact positive polynomial

    |h_l(r)|^2=sum_{m=0}^l c_lm r^(-2m-2),
    c_lm=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (1.3)

For each fixed m>=1 its coefficient strictly increases with l>=m:

    c_(l+1),m/c_lm=(l+1+m)/(l+1-m)>1.

The m=0 coefficient is one, and the additional coefficients are
positive. In particular |h_l(r)|^2>|h_1(r)|^2 for every l>=2 and r>0.

From h_1(r)=-exp(ir)(1+i/r)/r, a continuous argument is
alpha_1=r+pi+atan(1/r). At a and b, tan R=R and the two roots lie in
successive positive tangent branches, so

    b-a=pi+atan b-atan a,
    alpha_1(b)-alpha_1(a)=pi.                              (1.4)

Equations (1.2)–(1.4) imply

    0<alpha_l(b)-alpha_l(a)<pi,  l>=2.

Thus their sine, and hence Im tau_l, is positive. For l=1 the sine
vanishes. Finally h_0=-i exp(ir)/r, so its argument increment is b-a,
which by (1.4) belongs to (pi,3pi/2). This sine is negative. QED.

The identity (1.3) and its elementary bounds are included in Section 9
of SECOND_ORDER_RANGE_AUDIT.md. This proof establishes the strict
signs for all angular degrees without numerical sampling.

## 2. The precise m=0/2 injectivity premise

Write Psi=theta_x+i theta_y, t=theta_z, and Q_l(t)=(1-t^2)P_l''(t).
Define B on rapidly decreasing coefficient sequences by

    (BY)_j=-j(j-1)Y_j
           +2(2j+1)sum_{l>j, l=j mod 2}Y_l,
    Y_0=Y_1=0.

The premise is:

    [B diag(tau)-diag(bar(tau))B]Y=0
      and Y rapidly decreasing  ==>  Y=0.                 (2.1)

In the first-order proof this follows from bounded invertibility on
ell-infinity of the explicit tridiagonal tail operator. More precisely,
put S_j=sum_{l>=j,l=j mod 2}Y_l, delta_j=tau_j-bar(tau_j),
d_j=j(j-1)/[2(2j+1)] and e_j=tau_j-bar(tau_(j-2)). Subtracting rows
turns (2.1) into HS=0 with

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
      -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
      -[(1+d_j)delta_j/e_j]S_(j+2),  j>=2.                  (2.2)

Missing S_0,S_1 terms have zero coefficients. The full author proof
shows all e_j nonzero and H invertible on ell-infinity by a finite
Arb inverse together with a quantitative infinite-tail estimate.
For the present theorem it is enough to assume precisely (2.1).

## 3. Complete homogeneous kernel under that premise

**Theorem 3.1.** Assume (2.1). Let W be a smooth outgoing Helmholtz
solution on r>=a such that

    W(R theta)=Psi(theta) h_R(theta),  R=a,b,
    h_a,h_b real and smooth on S^2.                        (3.1)

Then

    W(x)=t_0 i h_1(r)Psi(theta) for some real t_0.          (3.2)

In particular the homogeneous first-order kernel is one-dimensional
over R. All boundary and outgoing hypotheses in this statement are
part of the theorem; it does not classify arbitrary shell solutions.

**Proof.** An azimuthal mode m of W corresponds to mode m-1 of h_R.
Because h_R is real, its modes occur in conjugate pairs. Hence the
W phase condition decomposes into independent pairs

    m <--> 2-m,

with the singleton m=1. Smooth azimuthal projections are obtained by
integration of the rotation action and preserve both Helmholtz and
outgoing radiation. Keeping the real h_R modes -1,1 gives the paired
W sectors 0,2 and preserves (3.1), including smooth pole behavior.

Write that pair as

    W_02=sum X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi)sum Y_l h_l(r)/h_l(a) Q_l(t).

Smoothness implies rapid decrease of X,Y; the nonunit harmonic norms
are polynomial in l, which does not change this property. At r=a,
the phase condition says W_0=bar(W_2) as polar amplitudes, giving
X=bar(BY). At r=b it says diag(tau)X=bar(B diag(tau)Y). Taking the
conjugate of the latter and eliminating X gives exactly (2.1).
Therefore Y=0 and X=0.

Subtract this zero pair and call the remaining outgoing field W_*.
It still satisfies (3.1), and has no m=0 or m=2 modes. Pointwise,

    bar(W_*(a,theta)) W_*(b,theta)
        =|Psi(theta)|^2 h_*,a(theta)h_*,b(theta) in R.

Using an orthonormal spherical harmonic basis and writing c_lm for
the inner coefficients, orthogonality gives

    0=Im integral bar(W_*(a))W_*(b) dOmega
      =sum_(l,m) Im(tau_l)|c_lm|^2.                        (3.3)

The sum converges absolutely, since the boundary data are smooth
and tau_l are bounded. There is no l=0 contribution: its only
azimuthal mode would be m=0, already removed. By (1.1), every l>=2
coefficient in (3.3) vanishes. Only l=1 remains.

Of the l=1 possibilities, m=0 is absent. The m=-1 phase partner
would be m=3, which cannot occur at degree one, so (3.1) also forces
m=-1 to vanish. Thus W_*(a)=c Psi with c real, and outgoing separation
gives W=c h_1(r)Psi/h_1(a). Since h_1(a)=i y_1(a) and y_1(a) is
nonzero real, this is exactly (3.2). Conversely i h_1(R)=-y_1(R)
at either root, so every field (3.2) satisfies (3.1). QED.

## 4. The nonresonant m=1 quadratic defect is invariant

Take the additive particular plane direction W_p=exp(iz)+V in
azimuthal sectors 0,2, with real f_p,R in sectors -1,1 and

    W_p(R)=-kappa_R Psi f_p,R.

By Theorem 3.1, every other smooth outgoing correction for the same
incident direction differs by

    W_t=W_p+t i h_1(r)Psi,  t in R.

Its velocity is

    f_t,R=f_p,R+t f_0,R,
    f_0,R=y_1(R)/kappa_R,                                 (4.1)

because i h_1(R)=-y_1(R). For Q_t,R=f_t,R partial_r W_t(R),

    Q_t,R-Q_p,R
      =t[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
         +t^2 f_0,R i h_1'(R)Psi.                         (4.2)

The bracket has only azimuthal sectors 0,2: its first term is a
product of modes -1,1 with mode 1, and its second is a real constant
times the 0,2 derivative. Hence it makes no m=1 contribution. The
last term is a constant multiple of Psi and therefore lies entirely
in (l,m)=(1,1). It follows exactly that

    q_t,R,l=q_p,R,l for every l>=2.                        (4.3)

Here q means the imaginary coefficient in the positive basis
exp(i phi)s P_l', as in the range audit. Consequently the entire
nonresonant transfer defect N(t) of that audit, and the rapid-decay
condition for C_l, are independent of the homogeneous freedom.

For completeness the l=1 imaginary increment is t^2 y_1(R), since
Im(i h_1'(R))=j_1'(R)=kappa_R. It satisfies the resonance relation
automatically because tau_1=y_1(b)/y_1(a).

For the interpolating incidence derivative W_p-U_0, the same claim
holds. Its extra derivative -kappa_R Psi, multiplied by real f,
does not contribute to any imaginary m=1 coefficient of degree
l>=2. No incident-path convention is being silently changed.

Thus any rigorous nonresonant m=1 second-order obstruction for the
explicit particular plane direction would apply to every smooth
first-order solution of that direction, under (2.1). The obstruction
itself is not established by this kernel theorem.

## 5. Proof boundary

This companion uses the complete first-order author statement/proof
as an explicit conditional source for (2.1), at SHA-256
`7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
It does not claim a separate fresh verification of that certificate.
The transfer sign proof and reduction of all other azimuthal sectors
are independent exact calculations.

The auxiliary base is a complex Herglotz field. There is no continuation
to the target coefficient-one plane, no exact original same-data pair,
and no claim that first-order kernel classification is an implicit
function theorem. The actual higher-order noncancellation problem
remains exactly as specified in Section 11 of the range audit.

```


# Complete accompanying file: SECOND_ORDER_RANGE_AUDIT.md

```text
# Second-order compatibility and outgoing range at the complex dipole base

Independent bounded mathematical audit, 2026-09-09. Author: finite_span_attack.
No native verifier was called for this report. All claims below are scoped
to the auxiliary two-sphere continuation problem. The original inverse
obstacle problem with coefficient-one plane incidence remains unresolved.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE`: Sections 1–6, 9 and 10.
- `CONDITIONAL_ON_EXPLICIT_FIRST_ORDER_FIELD`: Sections 7–8 and the
  application of Section 6 to that field. The field is specified below;
  no earlier native verdict is used as a mathematical premise.
- `UNRESOLVED_ACTUAL_FORCING_NONCANCELLATION`: Section 11.

The conclusions are: the Taylor and angular identities are correct; for
the first two positive j_1 roots there are no other shell resonances;
the single remaining real Green compatibility is automatic. Nevertheless,
the m=1 outgoing phase problem has a separate, exact infinite range
condition. A real-analytic forcing can satisfy every shell compatibility
and fail that condition. For the actual plane-generated forcing, the
precise range defect and a useful entire-function growth test are derived,
but failure of its range condition is not proved here.

## 1. Base, conventions and second-order Taylor equation

Set k=1, d=e_z, r=|x|, t=theta_z, and

    s=sqrt(1-t^2),  Psi=theta_x+i theta_y=s exp(i phi),
    U_0(x)=j_1(r) Psi(theta).

Let a<b be the first two positive zeros of j_1; equivalently they are the
zeros of sin r-r cos r in (pi,3pi/2) and (2pi,5pi/2). They are simple.
Write kappa_R=j_1'(R), R=a,b. All spherical area integrals below use
dOmega, rather than the area measure R^2 dOmega on the physical sphere.
The outgoing spherical Hankel convention is h_l=j_l+i y_l.

Assume a twice differentiable candidate expansion, in a topology strong
enough to differentiate the boundary equation twice,

    U_epsilon=U_0+epsilon W+epsilon^2 Z+o(epsilon^2),
    r_R(epsilon,theta)=R+epsilon f_R(theta)+epsilon^2 g_R(theta)
                        +o(epsilon^2),

where f_R,g_R are real smooth. For a linear incident path, Z is purely
outgoing. Since j_1''(R)=-2 kappa_R/R, Taylor expansion at fixed theta gives

    W_R+kappa_R Psi f_R=0,                                  (1.1)
    Z_R+f_R partial_r W_R+kappa_R Psi(g_R-f_R^2/R)=0.          (1.2)

Define

    Q_R=f_R partial_r W_R,  h_R=g_R-f_R^2/R.

Thus the second-order problem is

    Z_R+Q_R+kappa_R Psi h_R=0,  h_R real.                    (1.3)

There is no angular Taylor derivative for a fixed-angle radial graph.
The factor 1/2 in the second radial Taylor term is precisely what gives
-kappa_R Psi f_R^2/R. This term belongs in the reconstructed g_R even
though it is absorbed into h_R when solving the phase equation.

For the additive incident path U_0+epsilon exp(iz), W=W_p=exp(iz)+V.
For the interpolating path (1-epsilon)U_0+epsilon exp(iz), W=W_p-U_0.
They have the same traces (1.1), and their Q_R differ by
-kappa_R Psi f_R. This difference is a real multiple of Psi. Consequently
it changes the real second displacement but none of the phase or
imaginary-projection conditions used below.

If W_p has azimuthal sectors 0,2 and f_R has sectors -1,1, Q_R has sectors
-1,1,3. Reality of (Z_R+Q_R)/Psi requires the m=3 amplitude to be the
conjugate of the m=-1 amplitude, and the m=1 amplitude to be real.
Smooth extension of this quotient at the poles remains a separate
condition; all sufficiency statements below check it in the m=1 block.

## 2. The associated-Legendre identity holds at every degree

Use the Condon–Shortley convention

    P_n^1=-s P_n',  P_n^3=-s^3 P_n'''.

Then, for every n>=3,

    P_n^3=-(n-1)(n-2)P_n^1
           +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1.       (2.1)

Here is an all-degree proof. Differentiating the Legendre differential
equation gives

    (1-t^2)P_n'''=4tP_n''-(n-1)(n+2)P_n'.

The usual polynomial derivative recurrence yields

    tP_n'=nP_n+P_{n-1}',
    tP_n''=(n-1)P_n'+P_{n-1}'',
    P_{n-1}'=sum_{0<=j<=n-2, j=n mod 2}(2j+1)P_j.

Substitution gives

    (1-t^2)P_n'''=-(n-1)(n-2)P_n'
                     +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j'.

Multiplying by -s proves (2.1). The j=0 derivative vanishes. Thus (2.1)
is not inferred from any finite matrix experiment. The accompanying
exact rational polynomial check is only a transcription check.

This triangular identity alone proves neither invertibility nor range
surjectivity for the resulting m=-1/3 radial commutator.

## 3. Complete shell resonance classification for these two radii

**Proposition 3.1.** On the annulus A={a<r<b}, the complex Dirichlet
kernel of Delta+1 is exactly

    span_C { j_1(r) theta_x, j_1(r) theta_y,
             j_1(r) theta_z }.                              (3.1)

In particular it has complex dimension three. No angular degree other
than l=1 resonates between these two spheres.

**Proof.** Separating spherical harmonics and writing psi(r)=r u_l(r),
the radial equation is

    -psi''+l(l+1)r^(-2) psi=psi,  psi(a)=psi(b)=0.            (3.2)

Since a,b are consecutive simple zeros, phi(r)=-rj_1(r)>0 on (a,b).
It solves (3.2) for l=1. For compactly supported smooth psi,
integration by parts gives the ground-state identity

    integral_a^b (|psi'|^2+(2/r^2-1)|psi|^2) dr
        = integral_a^b phi^2 |(psi/phi)'|^2 dr >=0.          (3.3)

By density the nonnegative left-hand side extends to every H_0^1
function. For l>=2, adding the strictly positive term
[l(l+1)-2] integral |psi|^2/r^2 rules out a nonzero solution of (3.2).
For l=1, a second-order ODE with the left endpoint value zero has a
one-dimensional solution space once its derivative is chosen; hence
its radial kernel is exactly the span of rj_1.

For l=0, a nonzero solution would require b-a to be an integer multiple
of pi. The root intervals give pi/2<b-a<3pi/2, so that multiple could
only be pi. But b=a+pi would imply tan b=tan a=a, whereas tan b=b.
This is impossible. Separation of variables proves (3.1). The positive
roots used here are indeed the first two: sin r-r cos r is positive
before its first crossing in (pi,3pi/2), and tan r-r is strictly
increasing between its poles with exactly one positive zero in each
of the displayed intervals. Simplicity follows either from its
derivative r sin r or from uniqueness for the radial ODE. QED.

This proof uses consecutiveness. It does not assert the same resonance
classification for an arbitrary pair of positive j_1 roots.

## 4. All shell Green conditions reduce to one real scalar

For smooth complex boundary values s_a,s_b, the Dirichlet problem

    (Delta+1)Z=0 on A,  Z|r=a=s_a,  Z|r=b=s_b

is solvable if and only if

    b^2 kappa_b integral theta s_b dOmega
       -a^2 kappa_a integral theta s_a dOmega=0 in C^3.      (4.1)

Necessity is Green's identity against (3.1), with the inner normal
equal to -partial_r. For sufficiency, extend the boundary data smoothly
into the annulus and solve the resulting zero-Dirichlet inhomogeneous
equation. The self-adjoint Dirichlet Laplacian has compact resolvent;
its eigenfunction expansion solves on the orthogonal complement of
the kernel, and orthogonality is exactly (4.1). Elliptic regularity
then supplies a smooth solution. This is ordinary bounded-annulus
solvability; no outgoing extension is asserted in this paragraph.

Apply (4.1) to s_R=-Q_R-kappa_R Psi h_R. If Q_R has sectors -1,1,3,
the theta_z equation is zero. We may restrict real h_R to sectors
0,2,-2, which also contribute zero to the theta_z equation. Put

    C=b^2 kappa_b integral (theta_x,theta_y)Q_b dOmega
       -a^2 kappa_a integral (theta_x,theta_y)Q_a dOmega.

For an arbitrary real h,

    integral (theta_x,theta_y) Psi h dOmega
       =(A_xx+iA_xy, A_xy+iA_yy),
    A_uv=integral theta_u theta_v h dOmega in R.             (4.2)

The image of (4.2) is exactly the three-dimensional real subspace

    {(v_x,v_y) in C^2 : Im v_x-Re v_y=0}.                   (4.3)

To see surjectivity, let h range over the real span of theta_x^2,
theta_x theta_y, theta_y^2. Its moment map is the Gram matrix of
these three independent functions. That matrix is positive definite,
because a nonzero quadratic of this form cannot vanish identically
on the sphere. These functions have only sectors 0,2,-2. Since the
nonzero weights b^2 kappa_b^2 and a^2 kappa_a^2 do not change the
image, h at just one boundary can remove every component of C in
(4.3). The sole remaining real compatibility is therefore

    Im integral bar(Psi)
       [b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega=0.           (4.4)

Thus (4.4), not six independent real obstructions, is the complete
shell Fredholm obstruction after allowing the unknown real second
displacements in the prescribed sectors.

For Q_R=f_R partial_r W_R and (1.1), (4.4) is automatic. Indeed
J=Im(bar(W) grad W) has div J=0 because W solves a real-coefficient
Helmholtz equation throughout A. Its integrated radial flux gives

    b^2 Im integral bar(W_b) partial_r W_b dOmega
       =a^2 Im integral bar(W_a) partial_r W_a dOmega.

Substitute W_R=-kappa_R Psi f_R with f_R real. The result is precisely
(4.4). This proves that there is no further *shell resonance*
obstruction in this setting. It does not prove the outgoing phase
problem solvable.

## 5. The exact m=1 outgoing phase equations

Use the positive convention

    T_l(t)=s P_l'(t)=-P_l^1(t),
    N_l=integral |exp(i phi)T_l|^2 dOmega
       =4pi l(l+1)/(2l+1),  l>=1.                          (5.1)

In particular exp(i phi)T_1=Psi. Write the m=1 part of Q_R as

    Q_R^(1)=exp(i phi) sum_{l>=1} qtilde_R,l T_l(t),
    q_R,l=Im qtilde_R,l in R.

A smooth outgoing m=1 field exterior to the inner sphere has the form

    Z^(1)=exp(i phi) sum_{l>=1} c_l [h_l(r)/h_l(a)]T_l(t).

Set tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l. The two phase equations in
this sector are

    Im c_l=-q_a,l,
    Im(tau_l c_l)=-q_b,l.                                  (5.2)

There are no zero denominators sigma_l for l>=2. In fact sigma_l=0
is equivalent to the real two-by-two determinant of j_l,y_l at a,b
being zero, hence to a nonzero real radial solution vanishing at both
endpoints. Proposition 3.1 excludes it. At l=1, tau_1 is real, and

    q_b,1=tau_1 q_a,1                                     (5.3)

is required; Re c_1 is free. The Wronskian j_1 y_1'-j_1' y_1=r^(-2)
at a root yields

    1/y_1(R)=-R^2 kappa_R,
    tau_1=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b).

Consequently (5.3) equals (4.4), with the common normalization N_1.
For l>=2, (5.2) determines exactly

    c_l=C_l-i q_a,l,
    C_l=[Re(tau_l) q_a,l-q_b,l]/sigma_l.                    (5.4)

No conjugate of an outgoing solution is being treated as outgoing.
Only the real and imaginary parts of its numerical boundary
coefficients have been separated.

## 6. A necessary and sufficient smooth range criterion for this block

Call a sequence rapidly decreasing if sup_l (1+l)^m|c_l|<infinity for
every integer m>=0. Suppose the m=1 data have the smooth divisibility

    Q_R^(1)=Psi F_R(t),  F_R in C^infinity([-1,1]).

Then the isolated m=1 part of (1.3) admits a smooth outgoing Z^(1)
on r>=a and real smooth axisymmetric h_a,h_b if and only if (5.3)
holds and the sequence C_l in (5.4), l>=2, is rapidly decreasing.

**Proof.** Smooth spherical harmonic coefficients are rapidly
decreasing. In this unnormalized convention the squared norm (5.1)
is only polynomial in l, so the same characterization applies.
Thus necessity follows from (5.4).

Conversely, q_a,l are rapidly decreasing by smoothness. Choose any
Re c_1 and the coefficients (5.4). The resulting inner sphere data
are smooth. Their unique outgoing spherical Poisson solution has the
displayed radial coefficients. The series and every spatial derivative
converge on r>=a locally: the ratios h_l(r)/h_l(a) and fixed radial
derivatives are bounded by a fixed polynomial in l uniformly on each
compact radial interval [a,L], as follows from the Hankel estimates
in Section 9 and h_l'=h_{l-1}-(l+1)h_l/r. Thus the solution is smooth
up to the inner sphere; alternatively this is the smooth exterior
Dirichlet solution for those data.

The phase equations make (Z_R^(1)+Q_R^(1))/Psi real away from the
poles. It extends smoothly across them: its Z contribution is
sum c_l [h_l(R)/h_l(a)]P_l'(t), which converges with every derivative
on [-1,1], since fixed derivatives of P_l grow only polynomially in
l there. Dividing by kappa_R gives the required real h_R. QED.

Therefore failure of this criterion excludes any full second-order
solution, even if additional azimuthal sectors are allowed: the m=1
projection of the real h term is controlled only by the real m=0
component of h. Passing finite truncations is insufficient.

## 7. Exact actual forcing and its weighted-current identity

Here we apply the preceding formulas to the explicitly constructed
plane direction, conditional on the stated smooth first-order field.
The author source uses

    V=sum_{l>=0} X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi) sum_{l>=2} Y_l h_l(r)/h_l(a)
                                   (1-t^2)P_l''(t),
    W_p=exp(irt)+V,
    K_R(t)=sum_{l>=2} Y_l h_l(R)/h_l(a) P_l''(t),
    W_p(R)=(1-t^2)bar(K_R)+Psi^2 K_R,
    f_R=-(Psi K_R+bar(Psi)bar(K_R))/kappa_R.                 (7.1)

The coefficients X_l,Y_l decrease faster than every geometric
sequence in the source's construction. In particular K_R is entire
in t. A bar on these functions in formulas restricted to real t means
ordinary complex conjugation; its entire extension is K_R^#(t)
=overline(K_R(overline(t))).

Define the complete radial derivatives

    A_R(t)=partial_r[exp(irt)+sum X_l h_l(r)/h_l(a)P_l(t)]|R,
    L_R(t)=sum Y_l h_l'(R)/h_l(a)P_l''(t).

Then partial_r W_p=A_R+Psi^2 L_R. Multiplication in (7.1) gives the
actual three quadratic amplitudes, including their signs:

    Q_R^(-1)=-exp(-i phi) s bar(K_R) A_R/kappa_R,
    Q_R^(1) =-exp( i phi) s [K_R A_R
                              +(1-t^2)bar(K_R)L_R]/kappa_R,
    Q_R^(3) =-exp(3i phi) s^3 K_R L_R/kappa_R.              (7.2)

Thus the m=1 forcing is smoothly divisible by Psi, and its quotient
extends to an entire function of t. This is the actual expression
whose projection enters (5.4); a different analytic forcing is not
a substitute for its analysis.

There is a useful coordinate-free expression for those coefficients.
Define

    F_l(R)=Im integral P_l'(t) bar(W_p(R)) partial_r W_p(R)
                   dOmega.

Then exactly

    q_R,l=-F_l(R)/(kappa_R N_l).                            (7.3)

Indeed the projection test function is Psi P_l', and from (1.1)
the imaginary part of bar(Psi) f_R partial_r W_p equals
-Im(bar(W_p)partial_r W_p)/kappa_R. Other azimuthal sectors integrate
to zero. Formula (7.3) follows.

Set J=Im(bar(W_p)grad W_p). Weighted integration of div J=0 gives

    b^2 F_l(b)-a^2 F_l(a)
       =integral_A grad(P_l'(t)) dot J dx
       =integral_A [P_l''(t)/r](d-t e_r) dot J dx.           (7.4)

For l=1 the right side vanishes because P_1'=1, recovering the
automatic compatibility. For l>=2 it is a genuine bulk term.
Ordinary current conservation therefore supplies no automatic
vanishing identity for every higher weighted moment. Formula (7.4)
does not assert that the actual bulk term, or the different transfer
defect in (5.4), is necessarily nonzero.

Replacing W_p by W_p-U_0 changes Q_R by -kappa_R Psi f_R. Its m=1
projection has real coefficients (the m=0 part of real f_R is real),
so every q_R,l and all range conclusions are unchanged.

## 8. Entire growth is a necessary test for the actual defect

The following converts the small denominator issue into a precise
analytic target. Define the exact transfer defect function

    N(t)=sum_{l>=2} n_l P_l'(t),
    n_l=Re(tau_l) q_a,l-q_b,l.                              (8.1)

For the actual forcing (7.2), this is an entire function. To justify
the coefficient assertion directly, if F is entire then its Taylor
polynomials approximate it uniformly on [-1,1] faster than every
geometric rate. Weighted orthogonality of P_l' against lower-degree
polynomials with weight 1-t^2 bounds its derivative-Legendre
coefficient by that approximation error times a polynomial in l.
Thus q_R,l are supergeometrically decreasing. Multiplication by
Re tau_l preserves that property, since tau_l is geometrically
bounded. This proves local uniform convergence of (8.1).

**Necessary growth condition.** If the actual m=1 second-order problem
has a smooth outgoing solution, there are finite constants C_0,C_1
such that, for every complex t,

    |N(t)| <= C_0 exp(C_1 sqrt(1+|t|)).                     (8.2)

**Proof.** By Section 6, n_l=sigma_l C_l with C_l rapidly decreasing.
Section 9 gives |sigma_l|<=C (ab)^l/(D_l E_l), where
D_l=(2l-1)!! and E_l=(2l+1)!!. Since D_l>=l! and E_l>=(l+1)!,
we may use the weaker denominator (l!)^2. The elementary Legendre
recurrence bounds the sum of absolute polynomial coefficients of
P_l by 3^l. Hence, with M=1+|t|,

    |P_l'(t)|<=l 3^l M^l.

Rapid decrease makes l|C_l| uniformly bounded. The absolute sum in
(8.1) is consequently bounded by a constant times

    sum_{l>=0} (3ab M)^l/(l!)^2 <= exp(2 sqrt(3ab M)).

The last inequality follows, for x>=0, by bounding the even terms of
exp(2 sqrt x): 4^l/(2l)! >=1/(l!)^2. This proves (8.2). QED.

In particular, strictly positive exponential growth along any complex
ray for the exact N would rule out a smooth second derivative. More
generally, any established growth exceeding order 1/2 suffices.
No such lower bound for the actual N is proved in this report.

## 9. Rigorous small denominators and an exact hostile forcing

For real R>0 the elementary spherical identities imply

    |j_l(R)|<=R^l/E_l,
    D_l R^(-l-1)<=|h_l(R)|
          <=D_l R^(-l-1)exp(R^2/(l+1)).                     (9.1)

For clarity these are all-order bounds. The first follows from

    j_l(R)=R^l/[2^(l+1)l!] integral_{-1}^1
                    exp(iRs)(1-s^2)^l ds

and the beta integral. For the second use the finite positive identity

    |h_l(R)|^2=sum_{m=0}^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] R^(-2m-2).

The m=l term is D_l^2 R^(-2l-2). Relative to it, the ratio between
successive terms p-1 and p, p=l-m, is

    2(l-p+1)R^2/[p(2l-2p+1)(2l-p+1)]
       <=2R^2/[p(l+1)].

The exponential series bounds the sum by exp(2R^2/(l+1)); take square
roots. The finite identity can also be proved by the initial values
and the spherical recurrence; it is recorded in DLMF 10.49.17–18.

As j_l,y_l are real on the positive axis,

    |sigma_l|
      <=|j_l(b)|/|h_l(a)|
          +|j_l(a)||h_l(b)|/|h_l(a)|^2
      <= a(ab)^l/(D_l E_l)
          [1+(a/b)^(2l+1)exp(b^2/(l+1))]
      <= C(a,b)(ab)^l/(D_l E_l).                           (9.2)

Thus the denominators in (5.4) are superfactorially small even though
they are all nonzero for l>=2.

Consider now the explicit analytic forcing, distinct from (7.2),

    Q_a=0,
    Q_b=i exp(i phi) sum_{l>=2} T_l(t)/l!
       =i Psi sum_{l>=2} P_l'(t)/l!.                       (9.3)

Its quotient by Psi is entire, so it is globally real analytic on
the sphere and smoothly divisible at both poles. It has no l=1
coefficient. All shell Green conditions are therefore satisfiable
by the real second displacements, by Section 4. Every finite m=1
system is also solvable. But (5.4) forces

    |C_l|=1/[l! |sigma_l|]
       >=D_l E_l/[C(a,b) l! (ab)^l]
       >=(l+1)!/[C(a,b)(ab)^l] -> infinity.                (9.4)

It cannot be the boundary sequence of a smooth outgoing field.
This gives an exact counterexample to the implication
“analytic forcing plus all shell Green compatibilities implies
outgoing phase solvability.” It is not a counterexample to second
order solvability for the specific plane-generated forcing.

## 10. The remaining l=1 freedom has a genuine auxiliary realization

The free real coefficient in the normalized l=1 channel is not an
extra scalar obstruction. There is an exact auxiliary family with
the original Herglotz incident field U_0 fixed. For small real delta set

    C(delta)=(exp(2i delta)-1)/2,
    U_delta=[j_1(r)+C(delta)h_1(r)]Psi
           =exp(i delta)[cos(delta)j_1(r)-sin(delta)y_1(r)]Psi.

The implicit function theorem gives real simple roots a(delta),b(delta)
near a,b of cos(delta)j_1-sin(delta)y_1. Both complete spherical
boundaries are zero boundaries of the same total field, and its
scattered part C(delta)h_1 Psi is outgoing with its source at the
origin, hidden in both balls. Their individual exteriors are connected.

At delta=0, C'(0)=i and

    R'(0)=y_1(R)/kappa_R,
    partial_delta U_delta|0=i h_1(r)Psi.

At r=a the normalized boundary coefficient i h_1(a)=-y_1(a) is real,
exactly the free direction in (5.4). Taking delta of order epsilon^2
illustrates the second-order homogeneous freedom. This family uses
the complex Herglotz incident field j_1 Psi, not coefficient-one
plane incidence. It provides no original-goal counterexample.

## 11. What remains open for the actual plane direction

The source's exact first-order tail equation HS=q implies, for large j,

    |S_j-q_j|<=30j H^*_(j-2) ||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Thus its leading tail is indeed controlled by the explicit forcing q,
with a superfactorial correction. This statement alone does not
establish the asymptotics of (8.1): (7.2) contains products of K with
its conjugate and with complete incident and outgoing radial
derivatives, followed by a transfer difference between two radii.
Possible cancellation must be treated at that combined level.

The root's 768-bit finite-matrix probe shows very large forced
coefficients stable across cutoffs 48,64,80. It explicitly does not
enclose the infinite first-order tail. Its output is therefore useful
diagnostic evidence, not a proof that C_l fails rapid decrease.

An independently checked basis conversion: in the recorded probe,

    T=+(K D0+bar(K)D2)/kappa_R

is used before imaginary projection. The controller confirms that
the probe uses the negative Condon–Shortley basis P_l^1=-sP_l',
whereas this report uses T_l=+sP_l'. In (7.2), Q_R^(1)=-exp(i phi)s T;
its projection against P_l^1 therefore has the positive integrand
implemented in that program. Consequently its stored q_a,q_b and
`forced_inner_coefficient_real` are the negatives of the q and C
defined in (5.4). Their magnitudes and the growth diagnostic are
unchanged. This is a basis conversion, not a mathematical sign error.
This audit preserves the source bytes and records that conversion.

The first exact unclosed condition is now explicit: prove that the
actual sequence

    [Re(tau_l)q_a,l-q_b,l]/Im(tau_l)

is not rapidly decreasing, or prove a lower growth bound contradicting
(8.2) for the entire function (8.1). Neither shell compatibility nor
a finite sequence of large coefficients settles this. The coupled
m=-1/3 outgoing range also remains independent; this report does not
certify its infinite inverse. No claim of a nonlinear continuation,
or of its impossibility, is made.

## 12. Inputs, sources and reproducibility boundary

Full author files read for this audit (relative to continuation_006):

- `root_second_order/SECOND_ORDER_RESEARCH.md`, SHA-256
  `4c304b14ccce0aa16d7e3e1f5e79dd22b3c4265cd219802309e438e221f8f6ec`.
- `shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`,
  SHA-256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
- `root_second_order/actual_forcing_arb_probe.py`, SHA-256
  `3ec898b4b8c8766fa24b26131577c1487b73f5e5f5bd81d2cd4a712b28b09c6e`.

The diagnostic JSON header and representative entries were read, not
promoted to an infinite certificate:

- `root_second_order/actual_forcing_arb_probe.json`, SHA-256
  `2073f7a193cbd5283b65f51ce64b790ba39669bc52a0e60fe1986777dd132a43`.

Primary normalization locators are
[DLMF 10.50.1, spherical Wronskian](https://dlmf.nist.gov/10.50.E1),
[DLMF 14.7, associated Legendre polynomials](https://dlmf.nist.gov/14.7),
and [DLMF 10.49.18, finite Hankel-square identity](https://dlmf.nist.gov/10.49.E18). The Taylor,
all-resonance exclusion, moment-map reduction, exact range test,
weighted-current identity and hostile forcing are derived here.

`exact_angular_checks.py` uses only the Python standard library and
exact rational arithmetic. Its finite checks are supporting
transcription tests, while Sections 2–9 contain the all-degree proofs.
No Arb finite block was rerun here. No native verifier, installation,
publication or B work was performed. The report is an author-level
independent mathematical audit awaiting any controller-selected review.

```


# Complete accompanying file: ACTUAL_BESSEL_SYMBOLS_v3.md

```text
# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.

## 6. Exact angular kernel and reflected-sector estimate

The following complete ideal kernel identity is given in Section 6 of the first-Born source and is repeated here to specify precisely the angular dependence. Put n=l−2,

    dμ(u)=8(1−u²)^{3/2}du/(3π),  −1≤u≤1,
    B(z)=(1/3)Σ_{ω³=1}exp(3ω z^{1/3}),
    P_7(n)=n(n−1)(2n−1)(n+1)(n+2)(n+3)(n+4)/48,
    H(z)=P_7(z∂_z) E[B(zU_1U_2U_3)],            (6.1)

where the independent beta variables have parameter pairs (1/3,1/6), (2/3,5/6), (1,1/2). The sum of three exponentials is single-valued entire. Its coefficients follow from (3n)!=3^{3n}n!(1/3)_n(2/3)_n. The beta moments and

    P_{n+2}''(t)=3(5)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u)

then verify the identity by absolutely convergent series. In particular for x∈[0,1],

    K_{R,x}(t):=Σ_{l≥4}p_l g_{R,l}x^lP_l''(t)
       =−3γ_R x² ∫ H(−iχ_R³x[t+u sqrt(t²−1)]/8)dμ(u).        (6.2)

The x² factor is necessary because l=n+2. In general K_{R,x}(t) is not K_{R,1}(xt); no such false factorization is used.

Let h(z)=3 max_{w³=z}Re w. From (6.1), uniformly on the whole plane,

    |H(z)|≤C(1+|z|)^{7/3}exp(h(z)).             (6.3)

Indeed h(z)≥0, scaling its argument by U_1U_2U_3∈[0,1] cannot enlarge h, and P_7 contributes only a fixed polynomial in z^{1/3}. Also

    h(z+η)≤h(z)+3|η|^{1/3}.                     (6.4)

For any root w of z+η, the product of its three distances from the roots of z is |η|; at least one distance is ≤|η|^{1/3}. Taking real parts proves (6.4), with no branch choice.

For |t|=r>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}), so t+u sqrt(t²−1)=(1+u)t+O(r^{−1}) uniformly in u. Fix any φ_0<π/2 and write t=r exp(i(−π/2+φ)), |φ|≤φ_0. Equations (6.3)–(6.4) give, uniformly in x∈[0,1],

    |K_{R,x}(t)|≤C(1+r)^M
       exp{3(χ_R³x/4)^{1/3} r^{1/3}
                         cos[(π−|φ|)/3]+C r^{−1/3}}.        (6.5)

All constants can be chosen uniformly on this fixed closed reflected sector. At bounded r they can simply be enlarged.

Apply (5.7) coefficientwise in the entire series. On compact t sets the interchange with the finite signed measure is justified by absolute convergence. The exact result is

    W_R^0(t)=∫_[δ,1]K_{R,x}(t)dμ_{R,δ}(x)+E_{R,δ}(t)+P_R(t), (6.6)

where P_R is the fixed finite-mode polynomial. Absolute summation of the full angular expansion, including all lower Legendre terms, gives

    |E_{R,δ}(t)|≤C_δ(1+r)^M
               exp{3(χ_R³δ/4)^{1/3}r^{1/3}+o(r^{1/3})}.     (6.7)

One can obtain this directly from (6.2) with its argument replaced by the positive bound χ_R³δ(2r+1)/8: the ideal coefficients are nonnegative, and |P_l''(t)| is bounded by its complete Gegenbauer integral. Thus the arbitrary sign of the tail ε does not matter. The independent error function in (6.7) belongs to E_3 and therefore also E_2, with an arbitrarily small order-1/3 growth constant obtained from its explicit triple-factorial prefactor. This is not an inference that a generic arbitrary-small exponential-type error has lower order. Multiplication by a standing exponential-type factor and transfer of the completed product do not automatically preserve this smaller class.

Choose any fixed δ<1/8. Then the exponent in (6.7) is strictly smaller than the right side of (6.5) at x=1 throughout this reflected sector, since cos[(π−|φ|)/3]≥1/2. The finite total variation in (6.6) and (6.5) prove the unconditional uniform bound

    limsup_{r→∞} r^{−1/3} log|W_R^0(r e^{i(−π/2+φ)})|
       ≤3(χ_R³/4)^{1/3}cos[(π−|φ|)/3].          (6.8)

Uniformity means that for every η>0 a constant C_η gives the corresponding bound with η added to the coefficient of r^{1/3}, simultaneously for |φ|≤φ_0. In particular

    limsup_{T→∞}T^{−1/3}log|W_a^0(−iT)|≤(3/2)(b⁴/(4a))^{1/3},
    limsup_{T→∞}T^{−1/3}log|W_b^0(−iT)|≤(3/2)(b³/4)^{1/3}.    (6.9)

This is a result for the actual first-radiation formula. The sign-alternating O(1/l) countertest in the first-Born source does not belong to the same symbol class with the asserted positive-support representation and small geometric error, and therefore does not invalidate (6.8).

**Full-field corollary.** The complete first-Born theorem proves W_R−W_R^0∈E_7, that is, |W_R(t)−W_R^0(t)|≤C exp(A(1+|t|)^{1/7}). Its logarithm divided by r^{1/3} tends uniformly to zero. Since the bound in (6.8) has a strictly positive coefficient throughout the stated sector, the same uniform bound (6.8), including (6.9), holds for the complete actual W_R. This corollary uses the full first-Born remainder proof and its dependencies, not a verifier verdict. It does not alter the explicit-symbol proof for W_R^0.

## 7. Exact interface for an ideal one-root Watson theorem

This section is conditional, and is not needed for (5.7) or (6.8). It precisely states how the endpoint atom would pass an ideal asymptotic to the actual function.

Suppose on a fixed closed sub-sector strictly to one side of the reflected Stokes ray, the ideal K_{R,1}(t) is eventually nonzero, has a lower bound r^{−M}exp(c_0 r^{1/3}) for some c_0>0, and the completed ideal angular kernels obey, for some δ>0 and c,C>0,

    |K_{R,x}(t)/K_{R,1}(t)|
          ≤C exp[−c r^{1/3}(1−x)]  for δ≤x≤1.   (7.1)

Assume this same δ also satisfies 3(χ_R³δ/4)^{1/3}<c_0. Equivalently, an ideal theorem valid on every compact scaling interval may first supply such a δ and then (7.1) on that interval. No estimate on a smaller unassumed interval is used.

A usual uniform one-root Watson formula, including the Mellin scaling x, implies these conditions. They are stated here as conditions to be proved by the ideal-kernel analysis, not as consequences of a coefficientwise O(1/l) asymptotic.

Under (7.1), (5.7) gives

    W_R^0(t)/K_{R,1}(t)=1+O(r^{−1/3}).          (7.2)

To prove it, isolate the atom of mass 1 at x=1. On [1−η,1] the remaining density is bounded, and the integral of the right side of (7.1) is O(r^{−1/3}). All other atoms and density are separated from 1, so their finite total variation contributes an exponentially small ratio. Use the same δ specified in the hypothesis, which already satisfies 3(χ_R³δ/4)^{1/3}<c_0; the full geometric remainder in (6.7) and finite polynomial are then exponentially smaller than the assumed ideal lower bound. The same argument is uniform throughout the fixed sub-sector. The same ratio estimate holds with W_R in place of W_R^0 when the full-field E_7 remainder just stated is included, because it is exponentially small relative to the assumed ideal lower bound. No derivative estimate for (7.2) is asserted without an additional holomorphic-sector argument.

Thus the symbol analysis supplies both an unconditional reflected upper bound and a precise endpoint-preserving interface. The uniform ideal Watson theorem, its differentiated version if needed, and the actual completed two-radius/# contrast remain separate tasks. In particular (6.8) alone proves neither a nonzero leading contrast nor the full second-order obstruction.

```


# Complete accompanying file: PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md

```text
# From the complete formal range to actual second-order far-field agreement

Complete author candidate. This supplies the physical meaning of the
complete paired-block criterion; it does not assert that its remaining
coefficient condition holds. The original fixed-plane Goal is unresolved.

## 1. Precise theorem

Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.

## 2. Exact transparent boundary and its invertibility

We give the full shape-dependence argument needed below, so that a
formal exterior field is not improperly extended through a moving
boundary. Fix one base radius R in {a,b}, and an outer sphere of
radius S>b+1. Let Omega={R<r<S} and

    X={u in H^1(Omega): trace u on r=R is zero}.

Use the exact outgoing Dirichlet-to-Neumann operator T on r=S. In
orthonormal spherical harmonics its multipliers are

    lambda_l=h_l'(S)/h_l(S).

All denominators are nonzero. The exact positive spherical identity
|h_l(S)|^2=sum_(m=0)^l A_(l,m) S^(-2m-2), with A_(l,m)>0 and
A_(l,0)=1, is supplied and proved/checked in the complete dependency.
Its logarithmic derivative gives directly

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2], 0<Im lambda_l<=1.      (4)

The imaginary part follows from j_l y_l'-j_l' y_l=1/S^2. Consequently
|lambda_l|<=C(1+l), T is bounded H^(1/2)->H^(-1/2), its real quadratic
form is nonpositive, and its imaginary quadratic form is strictly
positive on every nonzero boundary trace. These statements follow by
summing the harmonic coefficients, with their usual Sobolev weights.

The exact bounded-domain form for total field u is

    A_0(u,w)=int_Omega (grad u dot grad bar(w)-u bar(w))
                             -<T trace u,trace w>.       (5)

It defines a bounded map X->X*. Adding2 int_Omega u bar(w) makes its
real quadratic form at least ||u||_(H^1)^2, by (4). The complex
Lax--Milgram theorem gives an isomorphism for that augmented form.
The subtracted mass map is compact X->X* by the compact embedding
H^1(Omega)->L^2(Omega). Hence A_0 is Fredholm of index zero.

For completeness its kernel is zero. The imaginary part of A_0(u,u)=0
and (4) force every outer trace harmonic coefficient to vanish. The
variational equation then gives both zero Dirichlet and zero Neumann
data on the outer sphere. Harmonic radial ODE uniqueness in a collar,
followed by interior analyticity/unique continuation for Delta+1 on the
connected annulus, gives u=0. Thus A_0 is a bounded isomorphism X->X*.

Given any entire Helmholtz incident v, its right side in (5) is

    F_v(w)=<partial_r v-T v,trace w> on r=S.             (6)

Indeed extending u-v outside S by the outgoing spherical Poisson
solution of its boundary trace matches the normal derivatives because
of (5),(6). This produces exactly the physical exterior solution with
Dirichlet zero at r=R. Conversely the physical solution restricts to
(5). The bounded-domain problem therefore retains the exact radiation
condition and does not replace it by an approximate absorbing boundary.

The same equivalence holds for the smooth radial perturbations below.
The outer sphere and T do not change with epsilon.

## 3. Differentiability for actual moving obstacles

Let f,g be any real C-infinity functions on S^2. Choose a smooth radial
cutoff chi that is one in a collar of R and zero in a collar of S.
Define on the closed annulus

    F_epsilon(rtheta)=[r+chi(r)(epsilon f(theta)
                                      +epsilon^2g(theta))]theta. (7)

For sufficiently small real epsilon its radial derivative is positive,
and its radius stays positive. It is therefore a smooth diffeomorphism
from the fixed annulus to the one with inner radial graph (2), equal to
the identity near S. Write J_epsilon=det DF_epsilon and

    C_epsilon=J_epsilon(DF_epsilon)^(-1)(DF_epsilon)^(-T).

For real epsilon these are real coefficients, uniformly positive
elliptic for C_epsilon and positive for J_epsilon. Each coefficient is
C-infinity in epsilon in every fixed spatial C^m norm. The pullback
u_epsilon=U_epsilon compose F_epsilon belongs to the fixed space X and
satisfies

    A_epsilon(u,w)=int_Omega
       [C_epsilon grad u dot grad bar(w)-J_epsilon u bar(w)]
                                  -<T trace u,trace w>=F_(v_epsilon)(w).

The map epsilon->A_epsilon in bounded operators X->X* is C-infinity;
this follows directly from (7), the matrix inverse, determinant and
the uniform C^0 coefficient bounds in the form. By the bounded inverse
at zero, its inverse for small epsilon is given by the convergent
operator Neumann series

    A_epsilon^(-1)
      =[I+A_0^(-1)(A_epsilon-A_0)]^(-1) A_0^(-1).

It is C-infinity in operator norm. For (3) the right side (6) is
linear in epsilon. Thus the actual pulled-back solution u_epsilon is
C-infinity in epsilon with values in H^1. In particular it has a
third-order Taylor remainder bounded by O(epsilon^3) in H^1 after
its terms of degree0,1,2 are subtracted.

We also record why the required traces and Eulerian derivatives are
smooth, rather than assuming an inward continuation of an outgoing
formal series. The recursively differentiated equations at zero have
smooth volume coefficients and data; near S the transformation is
the identity, so each coefficient glues to its outgoing continuation
plus the appropriate entire incident derivative. Dirichlet regularity
at the smooth inner sphere and interior elliptic regularity across
the fixed outer sphere then give smoothness of each coefficient up
to the inner boundary. This uses the usual local elliptic estimate
for a uniformly elliptic smooth divergence-form operator with zero
Dirichlet boundary on a smooth patch:

    ||u||_(H^(m+2)(K)) <= C_m[||L u||_(H^m(K'))+||u||_(H^1(K'))],

for nested boundary patches with the zero trace condition; the interior
version applies at S after gluing. Coefficients are uniformly elliptic
with bounded derivatives for small epsilon, so the constants can be
chosen uniformly. Applying this estimate to the remainder equation,
whose forcing after inserting the three smooth Taylor coefficients is
O(epsilon^3) in every fixed spatial Sobolev norm, upgrades the local
Taylor remainder to that order in each fixed H^m, and hence in each
fixed C^m on the closed inner collar. This argument also applies to
two derivatives and an o(epsilon^2) remainder for the C^2 paths in (iii).

Define Eulerian coefficients U_1,U_2 on the fixed closed base exterior
from these material coefficients by the chain rule. Near the inner
boundary (7) has the straight radial form, so on r=R the material
coefficients are respectively

    U_0,
    U_1+f partial_r U_0,
    U_2+f partial_r U_1+g partial_r U_0
                                   +(f^2/2)partial_r^2 U_0.     (8)

Their traces vanish because the material Dirichlet trace is zero for
every epsilon. On every compact subset of the open base exterior they
are the actual Eulerian derivatives; differentiating the physical PDE
there gives (Delta+1)U_j=0. They extend smoothly to r=R by the material
formula. Their incident coefficients are those of v_epsilon: U_1 has
incident exp(iz)-U_0 and U_2 is purely outgoing. This last assertion also
follows immediately from the exact fixed T near S, so no inward extension
of a merely smooth outgoing U_2 is used.

## 4. Smooth far-field Taylor expansion

On the outer sphere, F_epsilon is the identity. The scattered Cauchy
trace is therefore trace(u_epsilon-v_epsilon) and T applied to that
trace. The exact exterior Green formula expresses its far field as

    (1/(4pi)) int_(r=S)
       [w(y) partial_(n_y) exp(-i hat(x) dot y)
                         -(T w)(y) exp(-i hat(x) dot y)] dS_y, (9)

where w=trace(u_epsilon-v_epsilon), and the second term is interpreted
as Sobolev duality when appropriate. The orientation is outward from
the ball. This is a bounded linear map from H^(1/2) to C^m(S^2) for
every fixed m: all derivatives in hat(x) of its kernel are smooth on
the compact product of spheres, and T is bounded as in (4).
Consequently the H^1 material Taylor expansion induces a far-field
Taylor expansion with O(epsilon^3) remainder in every fixed C^m.
Its coefficients are the far fields of the outgoing parts of U_1,U_2.

The exterior uniqueness used below may also be read directly from
the outgoing harmonic expansion: a zero full far field forces every
outgoing harmonic coefficient to vanish, hence the whole field outside
S is zero, and analyticity propagates equality throughout a connected
common exterior. The full complex data, rather than moduli, are used.

## 5. Proof of the equivalence

Assume (i). The complete paired-block theorem, with its supplied full
proof and new finite/infinite certificate, constructs a common smooth
outgoing Z and real h_a,h_b solving

    Z_R+f_R partial_r W_p+kappa_R Psi h_R=0,

because its scalar l=1 compatibility is automatically satisfied for
the exact canonical W_p. For incidence (3), take

    g_R=h_R+f_R+f_R^2/R.                                (10)

These are real smooth functions. At either base sphere,
partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Equations (8),(10) therefore give
exactly the required traces for U_1=W_p-U_0 and U_2=Z.

For the actual family (2),(3), the true first derivative has the same
incident part and the same inner boundary trace as W_p-U_0. Outgoing
Dirichlet uniqueness identifies them. Its true second coefficient is
purely outgoing and has the same boundary trace as Z by (8). The same
uniqueness identifies it with Z in that obstacle's base exterior.
Thus the first outgoing coefficients for the two families are the
same V, and the second are the same Z. Their zero-order scattered
fields vanish, since U_0 is zero on both base spheres. Formula (9)
proves the O(epsilon^3) far-field difference in (ii).

For small enough real epsilon the graphs in (2) are positive, smooth,
and remain strictly ordered because b-a>0 and the fixed f_R,g_R and
their first derivatives are bounded. The domains are genuine deformed
balls with connected exteriors and full Dirichlet boundary conditions.
Their coefficient-one plane endpoint has not been reached by this
small-parameter construction. This proves (i)->(ii).

Clearly (ii)->(iii). Conversely assume (iii). Section3 gives smooth
outgoing second coefficients Z_a,Z_b. Zero second far-field difference
and exterior uniqueness imply Z_a=Z_b outside the outer base ball.
Hence Z=Z_a is a common field satisfying the Taylor boundary equation
at both a and b with the prescribed first velocities. The interpolation
term -U_0 is absorbed by the real h shift, exactly as in (10).
The central necessity in the complete paired-block theorem now gives
rapid decrease of every C_l in (1). This proves (iii)->(i).

## 6. Dependency and original-goal boundary

The complete supplied paired-block theorem proves formal sufficiency,
necessity, polar regularity and the new infinite inverse. Its complete
first-order dependency proves existence of the actual canonical W_p,
including all angular tails and the specified incident normalization.
Neither theorem is replaced by its verifier status. The present proof
adds exact moving-domain differentiability and far-field realization,
using bounded forms, the explicit transparent boundary and local smooth
elliptic regularity. No additional numerical computation is a premise.

This equivalence still leaves the actual rapid decrease of C_l open.
Even if it held, it would provide agreement to second order near an
auxiliary Herglotz base, not exact agreement at any nonzero epsilon.
The original fixed k,d, coefficient-one plane, unrestricted smooth
obstacle uniqueness problem is neither proved nor refuted here.

```


# Complete accompanying file: FAR_FIELD_TOPOLOGY_ADDENDUM.md

```text
# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.

```


# Complete accompanying file: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md

```text
# Fixed-sphere gluing and strong Taylor remainders

Independent proof supplement for `PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md`,
SHA-256 `f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69`.
Written by the independent reviewer on 2026-09-08 UTC. This supplies details
of the fixed-domain argument in Sections 2–4; it does not assume the actual
central sequence is rapidly decreasing. All fields are complex-valued and
all domain perturbations are real. The wavenumber is one.

## 1. A bounded outgoing extension for rough traces

Fix S>0 and eta>0. Use spherical harmonics orthonormal on the unit sphere;
the fixed scaling between that convention and the sphere of radius S is
absorbed in constants. Put h_l=j_l+i y_l, D_l=(2l-1)!!, D_0=1. The positive
identity used in the complete paired-block dependency gives, for r>0,

    D_l r^(-l-1) <= |h_l(r)|
       <= D_l r^(-l-1) exp(r^2/(l+1)).                  (A1)

This includes l=0. The same identity and the real Wronskian give

    -(l+1)/r <= Re(h_l'/h_l) <= -1/r,
    0 < Im(h_l'/h_l) = 1/(r^2 |h_l(r)|^2) <= 1.        (A2)

For phi=sum phi_lm Y_lm in H^(1/2)(r=S), define finite partial sums of

    P_S phi(r,theta)=sum phi_lm h_l(r)/h_l(S) Y_lm(theta).

For S<=r<=S+eta, (A1) gives

    |h_l(r)/h_l(S)| <= exp((S+eta)^2) (S/r)^(l+1).

Combining this with (A2) gives a constant C depending on S,eta, but not l,

    |partial_r(h_l(r)/h_l(S))|
       <= C(l+1)(S/r)^(l+1).                           (A3)

The elementary integral

    integral_S^(S+eta) (S/r)^(2l+2) dr <= S/(2l+1)

and harmonic orthogonality now control all three parts of the H^1 norm.
The radial volume factor r^2 is bounded above and below on this collar;
the integrated angular-gradient square of Y_lm is l(l+1). Thus

    ||P_S phi||_(H^1(S<r<S+eta))^2
        <= C sum_(l,m) (l+1)|phi_lm|^2
        <= C' ||phi||_(H^(1/2)(r=S))^2.                (A4)

First this holds for finite sums; applying it to differences proves H^1
convergence for the complete series. Continuity of the trace map gives
trace P_S phi=phi. The limit solves (Delta+1)P_S phi=0 weakly, and its weak
normal derivative on r=S is T phi, by finite-sum integration by parts and
the bound T:H^(1/2)->H^(-1/2). The same construction on every finite
exterior collar is the outgoing spherical Poisson solution. The usual
outgoing Green representation, or its finite-sum limit, identifies its
radiation condition and far field. No initial smoothness of phi is used.

## 2. Why the weak solution is smooth across the artificial sphere

Let u be the H^1 solution on R<r<S of the manuscript's bounded-domain
variational problem with an entire incident field v. Tests supported in
the interior give (Delta+1)u=0 there. Tests with arbitrary outer trace and
zero inner trace give the weak normal identity

    partial_r u = T gamma u + partial_r v - T gamma v
                 on r=S.                             (A5)

Such tests exist by the trace lifting theorem on the annulus, or directly
by a collar lifting. Define outside S

    u_ext = v + P_S(gamma u - gamma v).

Its Dirichlet trace equals gamma u, and (A5) says its derivative in the
same increasing-r direction equals the interior derivative. By (A4),
the two H^1 pieces glue to an H^1 function through the sphere. In the weak
equation their interface terms cancel, so the glued function satisfies
(Delta+1)u=0 distributionally in an open neighborhood of r=S. Interior
elliptic regularity then makes it smooth there. This proves regularity
across the interface without invoking an elliptic boundary theorem for
a nonlocal DtN boundary condition.

Exactly the same argument applies when there is a smooth volume forcing
supported away from S: near S the homogeneous equation and (A5) remain
unchanged. It applies to the deformed-domain pullbacks because their
diffeomorphisms and coefficients equal the identity and those of the
Laplacian in a fixed collar of S.

## 3. Material Taylor coefficients and their regularity

Fix real smooth f,g and the actual radial graph R+epsilon f+epsilon^2 g.
Let F_epsilon be the real diffeomorphism with cutoff used in the main
proof. On the fixed annulus define the complex Hilbert space

    X={u in H^1: gamma_inner u=0}.

The dual in the sesquilinear form is understood as the anti-dual. The
main proof establishes the bounded inverse A_0^(-1):X*->X using (A2),
coercivity after adding twice the mass form, compactness of the mass
map, and uniqueness. The matrices C_epsilon and scalars J_epsilon are
smooth functions of epsilon in every fixed spatial C^m norm. Hence
A_epsilon is smooth in the operator norm X->X*, and, on one sufficiently
small interval where ||A_0^(-1)(A_epsilon-A_0)||<1, so is its inverse.

Write Taylor coefficients, rather than unscaled derivatives, as

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+...,
    F_inc(epsilon)=F_0+epsilon F_1,
    u_epsilon=u_0+epsilon u_1+epsilon^2 u_2+O(epsilon^3) in X.

The incident right side is linear. The coefficient equations are exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=-A_1 u_1-A_2 u_0.                         (A6)

All u_j have zero inner trace. For j>=1 the coefficient operators A_j
are local divergence and mass operators with smooth coefficients
vanishing on a fixed neighborhood of S; they have no outer boundary
term. The base solution u_0 is smooth, by Dirichlet regularity at R and
the gluing argument of Section 2. Assume previous coefficients are smooth.
The volume forcing for the next equation in (A6) is then smooth. Smooth
Dirichlet boundary regularity applies at R. In an outer collar it glues
by Section 2 to its outgoing part plus its incident coefficient, which is
v_0, v_1, or zero according as j=0,1,2. Interior regularity applies at S.
This inductively proves u_0,u_1,u_2 are smooth on the closed annulus.
It also proves their smoothness on a fixed extended collar through S.

This is not an extension of a formal outgoing field inward across the
moving boundary. It constructs derivatives of the actual pulled-back
solution on a fixed domain. The inner boundary always remains the fixed
Dirichlet sphere in (A6).

## 4. The actual remainder in every fixed spatial norm

Set p_epsilon=u_0+epsilon u_1+epsilon^2 u_2 and
e_epsilon=u_epsilon-p_epsilon. Operator Taylor expansion gives
||e_epsilon||_H^1=O(epsilon^3). Let

    L_epsilon u = -div(C_epsilon grad u)-J_epsilon u.

Both u_epsilon and all its exact coefficient equations are homogeneous
in the interior before coefficient expansion. Consequently

    L_epsilon e_epsilon = -L_epsilon p_epsilon,
    gamma_inner e_epsilon=0.                          (A7)

The right side is O(epsilon^3) in H^m of the closed fixed annulus for
every fixed m: the terms of degrees zero, one and two vanish by (A6);
the C_epsilon,J_epsilon Taylor remainders have that order in every fixed
C^(m+2) norm; and p_epsilon has smooth fixed coefficients. The right
side vanishes near S. At S the incident remainder is zero because its
path is linear. Thus e_epsilon has precisely the homogeneous outgoing
condition partial_r e_epsilon=T gamma e_epsilon there.

For nested smooth boundary patches K contained in K' at R, the local
Dirichlet estimate is

    ||e_epsilon||_(H^(m+2)(K))
       <= C_m (||L_epsilon e_epsilon||_(H^m(K'))
                                  +||e_epsilon||_(H^1(K'))).  (A8)

Uniform ellipticity and uniform bounds on the finite number of spatial
coefficient derivatives required for fixed m give a constant C_m
independent of sufficiently small epsilon. Interior patches obey the
corresponding estimate. Near S, first extend the remainder by P_S;
(A4) keeps the extension O(epsilon^3) in H^1, and its equation is
homogeneous across S by Section 2. Interior estimates then give the
same high-order bound there. A finite patch cover and, when necessary,
nested patches for the regularity bootstrap yield

    ||e_epsilon||_(H^m(closed annulus))=O(epsilon^3)

for every fixed m, and hence the same conclusion in every fixed C^m
norm by Sobolev embedding with sufficiently many derivatives. Constants
may depend on m; uniformity in m is neither asserted nor required.

For a real C^2 path in every spatial C^m norm with expansion

    R_epsilon=R+epsilon f+epsilon^2 g+o(epsilon^2),

the cutoff map and the operator coefficients have the corresponding
C^2 Taylor expansions. Their inverse gives o(epsilon^2) in H^1 after
subtracting the degree-two polynomial. The right side of (A7) is then
o(epsilon^2) in each H^m; the same estimates give that remainder in
each fixed C^m. No third parameter derivative is required for this
version. On a small common parameter interval the C^1 spatial norm
ensures the maps remain diffeomorphisms; constants in the estimates
can subsequently depend on the chosen spatial order.

## 5. Eulerian fields, the interpolation term, and far fields

For fixed compact subsets of the open base exterior, the actual field
is defined there for every sufficiently small epsilon. Inverting the
smooth coordinate map and using the preceding strong expansion defines
its Eulerian coefficients U_0,U_1,U_2. They solve (Delta+1)U_j=0 there.
The material-to-Eulerian identities extend them smoothly to r=R. Since
the cutoff equals one near R, the exact degree-two boundary identity is

    U_2 + f partial_r U_1 + g partial_r U_0
                          +(f^2/2)partial_r^2 U_0=0.  (A9)

There are no angular derivatives of f in this formula: the specified
map is a straight radial graph map, not the time flow of a vector field.
The factor 1/2 is required because U_2 denotes the epsilon^2 coefficient.

For the manuscript's linear interpolation, U_1=W_p-U_0, while U_2 is
purely outgoing: near S the coordinate map is the identity and the
incident epsilon^2 coefficient vanishes. At a zero R of j_1,

    partial_r U_0=kappa_R Psi,
    partial_r^2 U_0=-2 kappa_R Psi/R.

Thus (A9) becomes

    U_2+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0.

The formal real coefficient is h=g-f-f^2/R, or equivalently
g=h+f+f^2/R. Every term in this change is real and smooth. The complete
formal paired-block theorem therefore applies without altering either
the incidence or the full boundary condition at the poles.

Finally gamma(u_epsilon-v_epsilon) on S has the H^(1/2) Taylor expansion.
The far-field map is the bounded linear map

    w -> (1/(4pi)) integral_(|y|=S)
          [w(y) partial_(nu_y) exp(-i hat(x).y)
                        -(T w)(y) exp(-i hat(x).y)] dS_y.

The normal points out of the ball. All hat(x) derivatives of the kernels
are smooth on a compact product; T is bounded H^(1/2)->H^(-1/2).
Sobolev duality proves boundedness into every C^m(S^2). Thus the weak
H^1 Taylor remainder already gives the required far-field O(epsilon^3),
or o(epsilon^2) for C^2 paths. Strong regularity is needed separately to
justify (A9), not to upgrade the far-field topology.

These steps justify the physical realization and necessity in the
three-way equivalence. They do not prove that its coefficient condition
holds, a nonlinear equal-data family exists, or the coefficient-one
plane endpoint can be reached.

```


# Complete accompanying file: CURVED_RIGHT_HAND_SIDE_ADDENDUM.md

```text
# Polynomial incident paths in the fixed-domain proof

This independent clarification accompanies the complete new curved-incident proof and the full M39 fixed-domain/collar proof. It supplies the changes to the latter when its incident right side has degree two or three. It does not extend the small-parameter result to epsilon=1.

Fix either R=a or R=b and a fixed outer sphere S>b+1. Let X be the H1 space on R<r<S with zero inner Dirichlet trace. Use the actual smooth real radial graph map, equal to the identity near S. Denote the corresponding pulled-back Helmholtz form by A_epsilon:X->X*, including the unchanged exact outgoing DtN T at S. Its uniformly elliptic coefficients are smooth in epsilon in each fixed spatial norm. The complete M39 argument proves A_0 is invertible and, on one sufficiently small interval, A_epsilon is invertible with a smooth operator inverse. That argument does not use the incident field to establish invertibility.

Write coefficient, not derivative, expansions

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+O(epsilon^3),
    v_epsilon=v_0+epsilon v_1+epsilon^2 v_2+epsilon^3 v_3,
    L_j(w)=<partial_r v_j-T v_j, trace w> on S.

For the quadratic path v_3=0. For the endpoint-preserving path v_3=-v_2. All four v_j are entire Helmholtz fields, and hence their fixed-sphere Cauchy traces are smooth. These define bounded anti-linear functionals on X. The actual material solution is

    u_epsilon=A_epsilon^{-1}(L_0+epsilon L_1+epsilon^2 L_2+epsilon^3 L_3).

Consequently it is smooth in epsilon with values in X, and its first three coefficients satisfy exactly

    A_0u_0=L_0,
    A_0u_1=L_1-A_1u_0,
    A_0u_2=L_2-A_1u_1-A_2u_0.

The only new term compared with the linear-incident version is L_2 in the last equation. The cubic L_3 does not change these three coefficients. Smooth Dirichlet regularity at the fixed inner sphere, and gluing across S to the outgoing part plus the corresponding incident coefficient v_j, prove that all u_j are smooth on a fixed closed extended annulus. The original homogeneous-kernel, coercivity and Fredholm argument are unchanged.

Set e_epsilon=u_epsilon-u_0-epsilon u_1-epsilon^2u_2. The operator Taylor formula gives ||e_epsilon||_H1=O(epsilon^3). Its inner trace is zero. Its volume equation has a smooth forcing O(epsilon^3) in each fixed spatial Sobolev norm, by subtracting the three exact coefficient equations. Near S, all deformation coefficients are identically those of the identity map. The correct outer condition on the remainder is

    partial_r e_epsilon-T trace e_epsilon
       =epsilon^3(partial_r v_3-T v_3).

Thus the incident remainder is zero for the quadratic path, but is generally **not zero** for the endpoint-preserving cubic path. No zero-incident-remainder sentence from the linear proof is being applied to that cubic path.

For the cubic case, extend e_epsilon across S as

    epsilon^3 v_3 + P_S(trace e_epsilon-epsilon^3 trace v_3),

where P_S is the bounded outgoing Poisson extension of the full M39 collar supplement. Its H1 norm in a fixed exterior collar is O(epsilon^3), since the trace term is O(epsilon^3) in H^(1/2) and v_3 is fixed smooth. The displayed boundary condition matches both traces and weak normal derivatives. The glued field solves the homogeneous Helmholtz equation near S, so interior regularity yields O(epsilon^3) in each fixed higher norm there. At the inner boundary the zero-Dirichlet remainder and uniformly elliptic local estimates give the same bound; a finite patch cover finishes the strong Taylor expansion. The quadratic case is the special case v_3=0.

The Eulerian coefficient formulas at the inner sphere therefore hold with the same exact factors:

    U_1+f partial_r U_0=0,
    U_2+f partial_r U_1+g partial_r U_0
                           +(f^2/2)partial_r^2 U_0=0.

Here U_1=W_p-U_0 and U_2=Z have incident coefficients v_1=p-U_0 and v_2. The formal second-order solution has those same incident coefficients and smooth boundary data. Their differences from the actual coefficients are outgoing with zero inner trace, so the physical outgoing Dirichlet uniqueness theorem identifies them. This is applied separately at R=a,b to identify one common V_p and one common Z^s; it does not identify the complete nonzero-epsilon scattered fields.

Finally the scattered trace on S is gamma(u_epsilon-v_epsilon). Its degree-two Taylor remainder is

    gamma e_epsilon-epsilon^3 gamma v_3=O(epsilon^3)

in H^(1/2). The fixed smooth-kernel far-field formula, with T applied to this trace, is bounded from H^(1/2) to every fixed C^m(S^2). Therefore the scattered far fields have O(epsilon^3) remainders for both paths. Constants may depend on m and on the fixed incident correction; neither boundedness of v_2 on all real space nor an L2 Herglotz density is needed.

```


# Fresh complete verification boundary

Independently verify the entire exact standalone statement and full curved-incident proof, including BOTH polynomial incident paths and their genuine O(epsilon^3) full far-field difference in each fixed Cm norm. No previous verifier or collaborator verdict is a premise. All nine author carrying sources are appended in full with the complete M33 certificate and code, actual normalized Bessel series/tail proof, exact physical shape proof, full collar/strong Taylor supplement, and NEW curved-right-hand-side supplement. The latter explicitly handles the nonzero -epsilon^3 v2 incident remainder for the endpoint-preserving cubic path; do not apply the earlier linear-path zero-remainder statement to it. Check the actual A1 estimate for X,Y from the whole infinite inverse and its analytic tail; complete angular products and all azimuthal modes; exact weighted flux and real delta_plus; global polynomial correction and 4/5 projection at all poles; no extra shell resonance at ANY degree; full determinant lower bound; exact Cramer coefficients A geometric and B A2; global holomorphic normal convergence on ALL C3 and the entire Helmholtz equation including origin; smooth outgoing series identification through the spherical Poisson solution rather than an invalid infinity interchange; genuine moving-domain first/second coefficients with shift g=h+f+f^2/R, incident right sides, strong Taylor remainder and outgoing-to-far-field boundedness. M39 is supplied for its physical Sections2-4 and the full supplement; its paired-block sufficiency is not needed. The M45 Bessel-symbol proof is supplied for complete Section3 normalized J/U limits; its unrelated reflected-sector conditional conclusions are NOT invoked. Native statuses in preserved historical sources are not premises. This result asserts auxiliary-base second-order agreement with a globally entire incident correction, not finite-measure Herglotz or bounded real-space illumination, exact equality at nonzero epsilon, all-order convergence, control/admissibility at epsilon=1, or an original fixed coefficient-one plane counterexample. The original Goal remains UNRESOLVED. Return every genuine gap or error.

```


# Fresh complete verification boundary

Independently verify the entire five-item statement and all proofs: tempered Fourier representation including exclusion of normal derivatives; strong-distribution and local-field topologies; finite-harmonic dyadic interpolation with all spatial/parameter derivatives; explicit complex-direction non-tempered counterexample; and the actual O(epsilon^3) two-obstacle scattering application. The exact complete M47 mathematical packet and every carrying proof/certificate are supplied, not a prior verdict premise. Check the full physical uniform solution estimates rather than a formal boundary jet. Do not assume that the actual M47 v2 is non-tempered; that claim is absent from this statement. Do not substitute exact equality, parameter-one continuation or original coefficient-one plane uniqueness. Native checks must return genuine gaps/errors; no peer-review approval is being supplied as evidence.

```


# Fresh complete verification boundary

Independently verify the ENTIRE combined statement: the specifically and fully defined actual M47 v2_star is not distribution-Herglotz or tempered and has no global polynomial pointwise bound; its actual M51 pointwise-Herglotz path and normalized density obstruction; all parts of countertest A (joint C x C3 entireness, exact jets and endpoint, smooth real-parameter densities, unnormalized no-common-order bound and one fixed test disproving weak continuity); all parts of countertest B (complete local holomorphic/PDE germ, every polynomial-times-the-same-plane Taylor coefficient globally entire Helmholtz, sphere distribution supported at d with order<=2n, exact axial coefficients/pole and absence of any common globally entire analytic Taylor radius). The complete carrying M50/M51/M47 mathematics is included, not prior verdicts. Check their exact k,d, normalization, whole boundary traces, real graph coefficients, actual physical remainder, common first/second jets, and the quantitative contradiction for the same canonical N. Do not assume nonmembership from a label, nor silently identify different bases. The new elementary A+B proof has no shell-recursion premise. M53 is not a premise. No exact physical obstacle pair, original uniqueness, global shape endpoint, or impossibility of smooth/flat Borel realization is claimed. No Hilbert-space map or arbitrary-seed all-mode extension is a claim in this combined statement.


Use AGENTS.md to verify the above proof for the statement.