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
