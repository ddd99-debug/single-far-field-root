# Exact quadratic graph uniqueness and its full-sphere counterattack

RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend
UNVERIFIED. These are new author arguments for complete controller-owned
verification. No staged or pending native verdict is a premise.

## 1. Definitions, conventions and the candidate being tested

Write physical coordinates as (y,z) in R2 x R and frequency coordinates
as (eta,s). The Fourier convention is

    F_+(a)(y,z)=a(exp(i[y dot eta+zs])).

A finite-order angular distribution g on the radius-k sphere gives an
intrinsic sphere distribution w with (k^2-|eta|^2-s^2)w=0 and W=F_+(w).
Conversely this multiplication equation for a distribution supported on
the sphere says it has normal order zero, so it is the pushforward of an
angular distribution. Tangential distributional derivatives are allowed.
The normalization from the unit sphere is eta=k omega_perp, s=k omega_z.

The staged (LG) asks for injectivity on every compact positive-branch
spectrum for every real analytic critical graph. We prove the following
substantial instance for ALL finite distributional orders:

    If C is a real symmetric positive or negative definite 2x2 matrix,
    Q(y,z)=z-y^T C y, and the support of g omits the south axial pole,
    W(y,y^T C y)=0 on a nonempty real open set implies g=0.       (QG)

The support hypothesis can equivalently be imposed as s>=b>-k on the
compact angular support. A strict positive cap is a special case. By
reflection in z, omission of the north pole instead also suffices. The
full-sphere construction in Section 7 shows why that extension cannot
simply omit both support qualifications.

This proof uses exact entire division and a distributional duality
argument on a compact frequency ball. It does not infer fixed-frequency
injectivity from a semiclassical symbol, a finite jet or an L2 assumption
on the unknown distribution.

## 2. Exact global division with preserved Fourier growth

Because f(y)=y^T C y is polynomial, W(y,f(y)) is entire in two complex
variables. Its zero real open set makes it identically zero. Consequently

    W=Q A,
    A(y,z)=integral_0^1 W_z(y,f(y)+t(z-f(y)))dt               (1)

is a global entire factorization. The integral proves entireness; it is
NOT used to estimate growth, since doing so would introduce |y|^2 in an
exponential bound. Instead fix any complex point (y,z) and put q=Q(y,z).
At least one of rho=1,2 satisfies |rho-|q||>=1/2. On |t|=rho,
|Q(y,z+t)|=|q+t|>=1/2. Cauchy's formula for the entire function
t -> A(y,z+t) therefore gives the uniform estimate

    |A(y,z)| <= 2 sup_{|t|<=2}|W(y,z+t)|.                    (2)

This is a complete growth argument for this monic global factor, not a
promotion of the staged local implicit factor into a global one.

Here is the precise Fourier support input. The Paley-Wiener-Schwartz
theorem in the convention F_+ states: for a compact convex set K, an
entire F satisfying |F(Z)|<=C(1+|Z|)^N exp(H_K(-Im Z)), where
H_K(v)=sup_{xi in K}v dot xi, is F_+(a) for a distribution supported in
K; the Fourier transform is injective. We use this standard distributional
Fourier theorem, not a statement about finite measures only.
Source identifier: paper_id=RigatWielonsky2023, arXiv_id=2304.02318v1,
theorem_id=Theorem 2.1 (quoted Paley-Wiener statement), with sign changed
to our F_+ convention. Its complete statement and the polynomial-division
use in the proof of Theorem 1.1 were read in the downloaded primary PDF.
The theorem is a foundational input; the graph division estimate (2) is
proved here. No boundary-potential regularity assertion from that paper
is imported.

To check the supporting set without a hidden exact-support estimate,
choose b'<b, b'>-k and a smooth sphere cutoff chi equal to one near supp g
and supported in s>=b'. Finite order bounds g by a fixed C^m norm of
chi exp(i X dot xi). Differentiating gives a polynomial in X times the
same exponential. Thus W has the displayed bound for

    K={|eta|^2+s^2<=k^2, s>=b'}.                            (3)

The shift t e_z in (2) changes its exponent by at most 2k and its
polynomial factor by a fixed multiple. Hence A has the same bound for
K and A=F_+(a) with supp a contained in (3). This is a compactly supported
distribution; it has NOT been assumed to be a function or to have a trace.

Multiplication by a physical coordinate corresponds to i times frequency
differentiation. Therefore (1) is exactly

    P_C a=w,    P_C=i partial_s+div_eta(C grad_eta).          (4)

The source w is intrinsic on the sphere. All its angular derivatives
annihilate a test function whose restriction to that sphere is zero.

## 3. A smooth dual problem on the moving frequency ball

We need only a dual equation with smooth compact interior forcing. The
unknown a in (4) will remain a distribution throughout.

Fix -k<s0<s1<k and put rho(s)=sqrt(k^2-s^2). On the region
O={s0<s<s1, |eta|<rho(s)}, the equation P_C u=F with zero lateral
Dirichlet value and zero terminal data has a smooth solution up to the
lateral boundary for every F in C_c^infinity(O). It is zero near s1 if
F is zero there. We now prove this precise assertion.

Put x=eta/rho(s), tau'(s)=rho(s)^(-2), and

    alpha(s)=rho'(s)/(4rho(s))=-s/(4rho(s)^2),
    u(eta,s)=rho(s)^(-1)
       exp(i alpha(s) eta^T C^(-1)eta) v(x,tau(s)).          (5)

The exponent -1 is minus half the transverse dimension, which is two.
Direct differentiation gives

    P_C u=rho^(-3) exp(i alpha eta^T C^(-1)eta)
       [i v_tau+div_x(C grad_x)v
                     +(k^2/4)x^T C^(-1)x v].              (6)

Indeed the gradient term cancels because 4alpha=rho'/rho, the amplitude
term cancels for the same reason, and
alpha'+4alpha^2=rho''/(4rho), rho^3 rho''=-k^2.
These equalities retain every term of the transformation.

On the fixed unit disk define the Dirichlet operator

    H_C=-div(C grad)-(k^2/4)x^T C^(-1)x.                    (7)

It is self-adjoint on L2(B1), with domain H2(B1) intersect H0^1(B1).
If C is positive definite, it is a uniformly elliptic Dirichlet operator
with a bounded real smooth potential; if C is negative definite, -H_C
has that property. The standard Dirichlet construction by the closed
quadratic form, compact H0^1-to-L2 embedding and elliptic regularity
gives an orthonormal real-eigenvalue basis and smooth eigenfunctions up
to the boundary. Equivalently its unitary group preserves every domain
D(H_C^m). These foundational elliptic facts apply on the explicitly
bounded smooth disk, not on the unknown physical obstacle.

For full detail about the regularity actually required, after (5) the
forcing remains smooth, compact in time and away from the disk boundary.
It belongs to D(H_C^m) for every integer m, as do all its time derivatives.
The terminal Duhamel formula

    v(tau)=i integral_tau^tau1
            exp(-i H_C(tau-sigma)) F_tilde(sigma)d sigma    (8)

converges in all these graph norms. Differentiating in time introduces
only further powers of H_C and derivatives of F_tilde, so the same
conclusion holds for every time derivative. Elliptic estimates and
Sobolev embedding imply joint C-infinity regularity on the closed disk
over every compact time interval. The Dirichlet trace is zero; terminal
zero forcing makes (8) identically zero near tau1. Transforming back
proves the dual assertion. This also spells out why no moving-boundary
uniqueness theorem for a rough unknown was silently used.

For the transpose P_C^t=-i partial_s+div(C grad), solve the just-proved
problem with conjugate forcing and conjugate its solution. This supplies
the corresponding smooth transpose solution.

## 4. Duality removes the entire interior distribution

We claim a=0 in the open ball |eta|^2+s^2<k^2. Take any test function
phi compactly supported in that ball. Because a has support (3), its
pairing is unchanged if phi is first cut off below a number strictly
less than b'. Choose s0<b' and s1<k, with the remaining support of phi
strictly between them. Section 3 gives a smooth Psi on the closed moving
ball such that P_C^t Psi=phi inside, Psi=0 on its lateral sphere and Psi
is zero near s1.

Extend Psi smoothly through the lateral boundary, and multiply by a
compact spatial cutoff equal to one near the closed ball. A smooth
extension exists after the fixed-disk change of variables in (5), by
the usual extension of smooth functions on a smooth manifold with
boundary. Cut off in s below b', in a region disjoint from supp a,
and extend it by zero above s1. We obtain an ambient compact smooth test
function, still called Psi. Its restriction to the sphere is zero on a
neighborhood of supp w. Therefore

    w(Psi)=0,    a(P_C^t Psi)=0.                          (9)

The difference P_C^t Psi-phi is zero throughout the relevant interior
ball and is smooth across its boundary. Thus it is flat to every order
on the relevant closed ball. A finite-order distribution supported in a
closed set annihilates any smooth function flat on that set. To verify
this last elementary fact, multiply the test function by cutoffs in
shrinking neighborhoods of the set: Taylor's estimate of arbitrarily
high order makes every derivative through the distribution's fixed
order tend uniformly to zero, whereas the distributional pairing is
unchanged. The lower time cutoff contributes only where a is absent.
Consequently a(P_C^t Psi-phi)=0, and (9) implies a(phi)=0.

No trace, L2 norm, regularity or boundary value for a was asserted. All
boundary smoothness belonged to the dual test Psi. This is the step that
repairs the initially unproved moving-domain energy shortcut.

## 5. Removal of sphere layers and the remaining pole

The previous section and (3) put supp a on the sphere, with s>=b'>-k.
On a coordinate patch of this sphere, any finite-order supported
distribution can be written as a finite sum

    a=sum_{j=0}^M a_j(tangent coordinates) delta^(j)(normal coordinate).

This follows by Taylor expansion of test functions in the normal
coordinate through the distribution's order, with the flat remainder
annihilated as above. The representation is unique by testing successively
against powers of that coordinate times a cutoff.

Away from the axial poles, the coefficient of the highest normal
derivative in the second-order part of P_C is a nonzero multiple of
eta^T C eta. Definiteness makes this nonzero whenever eta!=0. Thus if
a_M is nonzero, P_C a has a nonzero normal delta derivative of order M+2.
But w in (4) has normal order zero. Comparing the unique normal expansions
forces a_M=0, and downward induction forces a=0 on that patch. The first
s derivative is lower normal order and cannot cancel the top term.
Therefore a is supported only at (eta,s)=(0,k); the south pole was
excluded by (3).

A distribution supported at one point has a polynomial Fourier factor:
A=e^{ikz}R(y,z), with R polynomial. Hence

    W=e^{ikz}P,   P=(z-y^T C y)R,
    (Delta_y+partial_z^2+2ik partial_z)P=0.              (10)

For completeness the final polynomial obstruction is proved here.
Give y weight one and z weight two, and let P_N be the highest nonzero
weighted part. Equation (10) gives

    Delta_y P_N+2ik partial_z P_N=0,
    P_N=(z-y^T C y)R_(N-2).                            (11)

Let sigma=1 for positive C and -1 for negative C. On the bounded ellipse
E={sigma y^T C y<1}, put H(y)=P_N(y,sigma). It vanishes on the boundary.
Weighted Euler's identity gives

    Delta H+ik sigma(N H-y dot grad H)=0.

Multiply by conjugate(H), integrate over E, and take imaginary parts.
The Laplace term is real, and
Re integral_E conjugate(H)y dot grad H=-integral_E |H|^2 because H=0
on the boundary and the dimension is two. Therefore

    k sigma (N+1) integral_E |H|^2=0.

So H=0. Weighted homogeneity then makes P_N zero on the open half-space
of z with sign sigma, and hence identically zero as a polynomial. This
contradiction excludes nonzero P, proving a=w=g=0 and completing (QG).

The bounded helper independently derived the broader weighted polynomial
argument, including all definite-leading polynomial graphs and polynomial
cylinders. Its complete proof is reproduced as support. The argument above
is the exact quadratic part needed to close the general-distribution proof.

## 6. A constructive counterattack when both poles are allowed

We now build an actual global zero paraboloid, rather than a finite jet.
It is an auxiliary full-sphere measure and deliberately violates the
strict-cap hypothesis. Set k=1 and C=I. On the unit disk choose the radial
Dirichlet eigenfunction of

    H=-Delta-|x|^2/4,
    H phi=lambda phi, phi(0)=1, phi(1)=0.              (12)

An exact specification suitable for reproduction is

    phi(r)=sum_{n>=0} a_n r^(2n), a_0=1, a_-1=0,
    a_n=-lambda a_(n-1)/(4n^2)-a_(n-2)/(16n^2),
    lambda is the unique zero of phi_lambda(1) in (5,6). (13)

The series is entire in r and locally analytic in lambda. The new
GRAPH_CHECKS.json gives a complete-tail Arb proof of the endpoint signs
and negative lambda derivative throughout [5,6], so (13) exists uniquely.
Its enclosure is lambda=5.7285936653802301377985990840429034606453...
and phi'(1)=-1.257490943858966919185438150600452875108...
with the actual rigorous intervals retained. No decimal is the definition.
Alternatively any nonzero radial eigenfunction of (12) would suffice.

Write rho=sqrt(1-s^2), tau=atanh s. Define a compactly supported L1
frequency function inside the unit ball by

    a(eta,s)=rho^(-1) exp(-i s|eta|^2/(4rho^2))
                 exp(-i lambda tau) phi(|eta|/rho),
       -1<s<1, |eta|<rho,
    a=0 elsewhere.                                    (14)

The lens identity (6) and (12) give (i partial_s+Delta_eta)a=0 in the
open ball. The lateral trace is zero. At each fixed s,
||a(.,s)||_L1=rho ||phi||_L1(B1), so a is integrable and its time-slice
mass tends to zero at both endpoint poles.

Let w=(i partial_s+Delta_eta)a distributionally. Integration by parts on
truncated moving balls gives only the negative spatial normal derivative
on the lateral boundary. The time-end terms tend to zero by the preceding
L1 bound. Since the spatial boundary length is rho dtheta and the full
unit-sphere area element is dtheta ds, the resulting density is exactly

    dg(omega)=G(s)dS(omega),
    G(s)=-phi'(1)(1-s^2)^(-1/2)
               exp(-is/4-i lambda atanh s),  -1<s<1. (15)

Here dS is ordinary, not normalized, surface area. Indeed the spatial
normal derivative in (14) is rho^(-2) exp(-is/4-i lambda tau)phi'(1),
which after multiplication by rho gives (15). Its absolute integral is

    ||g||_TV=2pi^2 |phi'(1)|<infinity.                  (16)

Thus no hidden normal derivatives at the poles remain. The dominated
limit of the boundary integrals is justified by the integrable factor
rho^(-1). The density is nonzero for every -1<s<1, and its support is the
ENTIRE sphere, including both poles. It is axisymmetric, and
G(-s)=conjugate(G(s)), so the resulting real-space wave is real-valued.

Let A=F_+(a) and W=F_+(g). Fourier transformation of the exact equation
for w gives

    W(y,z)=(z-|y|^2) A(y,z).                           (17)

The measure g is intrinsic on the unit sphere, so (Delta+1)W=0.
Both functions are entire, and W vanishes at EVERY real point of the
paraboloid z=|y|^2. W is nonzero: phi'(1)!=0 by the certificate (also
by uniqueness for the radial ODE at r=1), so g!=0 and Fourier injectivity
applies. This is an exact whole unbounded zero surface, not merely a
formal local Cauchy solution or an approximate integral.

The strict-cap conclusion (QG) is consistent with (15), because this
measure has nonzero density arbitrarily near BOTH axial poles. It is not
an LG counterexample, since no positive normal branch contains its support.
It is not a complete bounded obstacle wall or a fixed-plane physical pair.

## 7. Actual independent integral and eigenfunction checks

For rho_phys=|y|, the rotational integral of (15), followed by s=tanh t,
is

    W(rho_phys,z)=-2pi phi'(1) integral_R
      sech t exp(i(z-1/4)tanh t-i lambda t)
                   J0(rho_phys sech t) dt.            (18)

The identity J0(q)=(2pi)^(-1) integral_0^(2pi) exp(iq cos theta)dtheta
follows by expanding the exponential and integrating powers, and in
particular |J0(q)|<=1 for real q. The same bound holds when the integrand
for W_z gains the factor i tanh t. Hence the omitted tails |t|>T in (18),
before its constant prefactor, have modulus <4 exp(-T).

check_paraboloid_integrals.py used the installed 256-bit Acb rigorous
integrator on [-80,80], the complete exact lambda bracket and the
certified phi'(1) interval. It added that analytic tail bound. The
full-measure enclosures contain zero at (r,z)=(0,0),(1,1),(2,4), and
exclude zero at (0,1/4). They also give

    W_z(0,0)=0.0154319422339168318936546075
                  with error <5e-29.                 (19)

Thus the actual paraboloid vertex is regular. These are independent
full-integral interval tests. Equation (17), proved by distributions and
Green's formula, is the reason the ENTIRE paraboloid is zero.

For the eigenfunction certificate, use N=80 and exact rational majorants
b_n for |a_n| at |lambda|<=6, obtained from (13) with both signs positive.
Let A_N=6/(4N^2), B_N=1/(16N^2). The omitted coefficient sum obeys

    sum_{n>=N} b_n <=
    [(A_N+B_N)b_(N-1)+B_N b_(N-2)]/(1-A_N-B_N).        (20)

This follows by summing the recurrence with its coefficients bounded by
A_N and B_N. Differentiate (13) in lambda; the analogous positive
majorant has the additional term b_(n-1)/(4n^2). Its tail is bounded by
the same expression with derivative majorants plus
(b_(N-1)+tail)/(4N^2), all divided by 1-A_N-B_N. For phi'(1), use n b_n
and coefficients A_N N/(N-1), B_N N/(N-2), then multiply the resulting
tail by two. The complete exact rational bounds are in GRAPH_CHECKS.json.
They bound the infinite functions, not just the degree-158 polynomial.

The first script attempt accidentally promoted a zero term in the
majorant recurrence to Python float. It failed before issuing a
certificate. The V1 source and real traceback remain retained. V2 uses
Fraction(0) in every rational branch and passed 155 exact/interval
assertions. No failed output was overwritten or represented as successful.

## 8. Source comparison and remaining mathematical scope

Rigat-Wielonsky, Boundary value problems and Heisenberg uniqueness pairs,
arXiv:2304.02318v1, Theorem 1.1, assumes explicit continuity and interior
Dirichlet uniqueness for a layer potential. Its Schrodinger example,
Theorem 1.2(ii)/Section 4.2, uses a rectangle and stated C2 densities.
Those assumptions do not apply to arbitrary finite-order cap distributions.
The complete theorem/proof and Schrodinger subsection were read. The
method suggested the global division interface; Sections 3-5 above supply
the new smooth-dual argument, pole analysis and polynomial closure needed
here. We do not import its rectangle theorem as a general graph result.

Srivastava, Non-harmonic cones are Heisenberg uniqueness pairs for the
Fourier transform on Rn, arXiv:1507.02624, Theorem 4.2, was downloaded and
its full Section 4.1-4.2 argument and definitions read. Its L1_sym class
requires equal coefficients across different spherical-harmonic degrees,
not merely rotational symmetry about an axis. No conclusion of that
theorem is used here. In particular (15), although axisymmetric, is a
nonzero zero-mean measure; equal all degree-zero-azimuth coefficients to
its zero constant coefficient would force it to be zero. It is not in
that restricted class. No unrestricted theorem is taken from an abstract.

The first remaining LG arrow is now narrower but still substantial:

    an arbitrary finite-order positive-branch distribution and an exact
    real analytic critical graph outside the proved classes
       -> injectivity, or a genuine counterexample satisfying those hypotheses.

Indefinite quadratic graphs are not covered by the fixed-disk elliptic
Dirichlet argument. General analytic graphs need not define a global
entire factor; general higher-degree polynomial graphs lead to a different
spectral operator without the established dual theory. No high-frequency
ellipticity or finite rank calculation supplies these missing statements.

Even full LG would remain auxiliary to the original problem. The exact
physical bridge obstruction and additional whole-wall tests are proved
in OTHER_PROOFS.md and included in the complete final packet. Neither
original alternative A nor B is established.
