# Complete fifth-pass graph-trace research packet

Terminal original verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
Complete author arguments for controller-owned fresh verification. No native verifier was called.
All supporting definitions and scoped results precede the unchanged original target at the end.

# Fifth-pass exact graph-trace claims

problem_id=relay001/continuation_013_graph_trace
RH_MODE=RETHLAS_ONLY; DEVICE=A.
Requested gpt-6-astra / ultra for lead and one bounded helper; effective backend UNVERIFIED.
History visibility: the complete current input and complete staged graph candidate, its directly staged support, public primary literature, fresh work and preservation-only hashes of four frozen passes.
All statements below are scoped author candidates for controller-owned fresh verification. No M79 or staged candidate verdict is a premise. Terminal original verdict: CHECKPOINT.

## Definitions

Fix k>0. Write x=(y,z) in R2 x R. For an arbitrary finite-order complex distribution g on S2 put W_g(x)=g(exp(ik x dot omega)). Its intrinsic radius-k sphere distribution w obeys (k^2-|eta|^2-s^2)w=0; no derivatives in the normal direction to that sphere are allowed by this identity, while arbitrary tangential derivatives are allowed. A strict positive branch means supp g is contained in omega_z>=a>0. The local hypothesis (LG) asks for exact injectivity of the trace W_g(y,f(y)) near zero when f is real analytic, f(0)=0 and grad f(0)=0.

## QG: all finite-order distributions on a definite quadratic graph

Let C be any real symmetric positive or negative definite 2x2 matrix. If supp g omits the south axial pole (equivalently s>=b>-k on its compact support) and

    W_g(y,y^T C y)=0

on any nonempty real open set, then g=0. Omission of the north pole instead also suffices, by reflection. In particular this proves the exact LG conclusion for every such definite quadratic graph and every finite-order strict-cap distribution, with no order bound or regular-zero hypothesis.

Dependencies: global monic entire division with a proved growth bound; the precisely stated Paley-Wiener-Schwartz converse; standard uniformly elliptic self-adjoint Dirichlet spectral theory on a fixed smooth disk; an explicitly derived lens identity; smooth transpose duality for a compactly supported distribution; normal-order elimination; an all-degree weighted polynomial Green identity. CORE_PROOF.md Sections 1-5 prove the complete chain. No layer-potential regularity for the unknown quotient is assumed.

Scope: this does not include indefinite quadratic C, arbitrary analytic f, all bounded zero walls or the original physical alternatives.

## PC: full-sphere finite-measure counterattack, exact whole paraboloid

At k=1 there exists a nonzero finite measure g=G(s)dS on the ENTIRE unit sphere such that W_g is real on real space and

    W_g(y,z)=(z-|y|^2) A(y,z),

where A is entire. Thus every point of the unbounded paraboloid z=|y|^2 is an exact zero.

Define phi(r)=sum a_n r^(2n), a0=1, a_-1=0,
a_n=-lambda a_(n-1)/(4n^2)-a_(n-2)/(16n^2).
Let lambda be the unique root phi_lambda(1)=0 in (5,6). Then the explicit density, for -1<s<1 and ordinary area dS, is

    G(s)=-phi'(1)(1-s^2)^(-1/2)
         exp(-is/4-i lambda atanh(s)).

It has total variation 2pi^2|phi'(1)| and support including both poles. CORE_PROOF.md Sections 6-7 prove the all-point factorization by a compact L1 spectral function, the exact lens equation and distributional Green's formula. Complete-tail interval arithmetic establishes the specified eigenvalue, phi'(1)!=0 and W_z(0,0)!=0; the latter lies in 0.0154319422339168318936546075 with error below 5e-29.

Scope: the strict-cap hypothesis fails; this is not an LG counterexample, a bounded whole zero wall or a physical scattering pair. No normalization back to the original fixed k,d is asserted for this auxiliary k=1 example.

## VF: two vertical roots and a complete bounded-wall exclusion

Let W be analytic Helmholtz near a real C2 graph z=f(y), with f(0)=0 and grad f(0)=0. Assume

    (partial_z-i c1)(partial_z-i c2)W=0,
    c1,c2 real and c1+c2!=0.

Exact zero trace implies W=0 near zero. This includes repeated roots and singular zeros. An entire nonzero W obeying this annihilator cannot vanish on the ENTIRE C2 boundary of any nonempty bounded open set, because a height maximum is such a critical graph. No connectedness or spectral-simplicity condition is imposed.

The equivalent sphere-distribution hypothesis is the multiplication identity (s-c1)(s-c2)w=0. Set-theoretic support on two latitude circles is insufficient for arbitrary distributions. OTHER_PROOFS.md Section 1 gives the all-Taylor-degree transport proof and sharp opposing tests: sin(kz) when c1+c2=0, and the tangential derivative-atom plane (z-3x/4)exp(i(4x+3z)/5) at zero normal frequency.

## SJ: explicit failure of a three-latitude spherical jet realization

There is a finite complex measure at heights 1/3,2/3,1 matching the complete order-two spatial jet of the translated first radial sphere at its vertex, with nonzero normal derivative. Its exact spherical trace fails at degree four, with coefficient

    -29/(96pi^2)+3/(8pi^4)+i[1/(2pi^3)-5/(144pi)],

whose imaginary part is strictly positive. The complete measure and calculation are in OTHER_PROOFS.md Section 2 and GRAPH_CHECKS.json. It is opposing evidence against upgrading matched curvature to an exact wall.

## SW: every spherical radius, arbitrary proper angular support

For any finite-order g whose support misses a nonempty relatively open subset of S2, vanishing of W_g on any open patch of a real sphere of any radius R>0 and any center implies g=0. The proof uses harmonic projection and a radial energy bound showing only finitely many resonant degrees are possible. It assumes no Dirichlet simplicity and handles all multiplicities. OTHER_PROOFS.md Section 3 contains the full proof.

## PB: the direct entire-wave physical identification is impossible

For any NONEMPTY obstacle D admissible in the exact original problem, its physical coefficient-one plane-wave total field U_D cannot agree with any entire Helmholtz wave E on any nonempty open subset of G_D. Connected exterior continuation and the entire-outgoing uniqueness argument would force U_D=p_d, contradicting its sound-soft boundary. OTHER_PROOFS.md Section 4 proves this without a surrogate incident field.

Scope: the nonempty qualification is necessary; this theorem does not imply original uniqueness. It excludes direct entire identification even on an open exterior difference region. It does not exclude a different, proved indirect use of an entire-wave lemma.

## SA: complete bounded-helper single-atom results

For W=e^{ikz}P with polynomial P satisfying Delta P+2ik P_z=0, the retained complete graph_helper/STATEMENT.md and PROOF.md prove:

1. the unique terminating transverse square-root propagator representation;
2. no regular critical real analytic graph for total amplitude degree at most four, and for any amplitude affine in z;
3. no polynomial graph with definite leading homogeneous part of degree at least two, for arbitrary amplitude degree;
4. no polynomial cylindrical graph of degree at least two, for arbitrary amplitude degree.

Its four exact rank exclusions have quotient degree at most six; only the analytic arguments in items 1-4 apply beyond a finite scan. The helper is author support and was not an independent native verifier.

## One first unresolved implication and original boundary

First open arrow: an arbitrary finite-order positive-branch distribution with zero trace on a general exact real analytic critical graph outside the classes above -> injectivity, or a counterexample satisfying all those hypotheses.

No such counterexample was constructed. General LG remains open in this packet. Neither a general strict-cap bounded-wall exclusion nor a nonzero strict-cap complete bounded wall has been supplied. The direct physical identification proposed as an easy bridge is false by PB; an indirect physical argument would be additional work. Neither alternative A nor B of the unchanged original problem is established. The exact original statement is reproduced, without paraphrase, as the last theorem-target statement in PROOF.md and blueprint.md.


---

# Complete core derivation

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


---

# Complete additional derivations and opposing tests

# Further exact graph tests, whole walls and the physical bridge

These arguments use the conventions of CORE_PROOF.md. All statements are
scoped author candidates; no pending verification is a premise.

## 1. Two vertical frequencies, including a repeated root

### Statement

Let W be an analytic solution of (Delta+k^2)W=0 in a neighborhood of a
real graph z=f(y), where f is C2, real, f(0)=0 and grad f(0)=0. Suppose

    (partial_z-i c1)(partial_z-i c2)W=0,
    c1,c2 real, c1+c2!=0.                              (1)

Then W(y,f(y))=0 near zero forces W=0 near zero. This includes any two
strictly positive vertical frequencies, and includes c1=c2>0. The zero
on the graph need not be regular. No finite-order bound in the transverse
variables is imposed.

For a sphere distribution, the precise spectral hypothesis is
((s-c1)(s-c2))w=0. Mere set-theoretic support on two latitude circles
does not suffice: arbitrary derivatives normal to those circles need
not obey this multiplication equation. A repeated root does allow the
corresponding first generalized vertical component. This distinction
prevents an unjustified extension to arbitrary angular distributions.

### Proof

Write V(y)=W_z(y,f(y)) and G=|grad f|^2. The exact chain rule, Helmholtz
equation and (1) give the following identity even before the trace is zero:

    [Delta_y+k^2+c1 c2(1+G)] W(y,f(y))
       =[2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V.    (2)

To check it, the Laplacian of the trace plus k^2 times the trace is
2 grad f dot grad V+(Delta f)V-(1+G)W_zz on the graph. Equation (1)
is W_zz=i(c1+c2)W_z+c1c2 W, giving (2). Thus the zero trace implies

    [2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V=0.       (3)

There is a finite first nonzero homogeneous term of V unless W=0.
Here is a proof that does not assume analyticity of the C2 graph. If
c1!=c2, the vertical ODE gives W=e^{ic1z}A1(y)+e^{ic2z}A2(y), with
analytic A1,A2. The exact zero trace yields
A2=-e^{i(c1-c2)f}A1 and V=i(c1-c2)e^{ic1f}A1. Unless W=0, A1 has a
finite first nonzero Taylor polynomial. If c1=c2=c, write
W=e^{icz}(A(y)+zB(y)); then A=-fB and V=e^{icf}B, with B analytic.
Again either W=0 or B has a finite first nonzero Taylor polynomial.
Since f(0)=0 and grad f(0)=0, multiplication by these C2 exponential
factors preserves that leading homogeneous term and its first derivatives.

Let V_m be the nonzero term of least degree m. Set H=D^2f(0), a real
symmetric matrix. The leading equation in (3), obtained by y=t x and
dividing by t^m as t tends to zero, is

    [2(Hy) dot grad+tr H-i(c1+c2)]V_m=0.               (4)

Choose real orthogonal coordinates diagonalizing H, with eigenvalues
h1,h2. On the monomial y1^a y2^b the bracket has eigenvalue
2(a h1+b h2)+h1+h2-i(c1+c2), which is never zero. Each coefficient of
V_m is therefore zero, a contradiction. This proves the assertion for
all Taylor degrees simultaneously, not by a finite jet scan.

### A complete bounded-wall consequence

If such a W is entire and nonzero, it cannot vanish on the ENTIRE C2
boundary of any nonempty bounded open set. A maximum of the z coordinate
on its compact closure is a boundary point with horizontal tangent.
Locally the boundary is a C2 critical graph; the theorem applies there,
then analytic continuation gives W=0. No regular-normal-derivative or
Dirichlet-simplicity assumption is needed for this consequence.

### Sharp exact opposing tests

The sum condition is essential: W=sin(kz), with c1=k,c2=-k, vanishes
on the exact critical plane z=0. Its support contains opposite poles.

Strict positivity of the normal spectrum in the staged flat theorem
cannot be replaced by nonnegativity for distributions. At k=1, the
single derivative-atom field

    W=(z-3x/4) exp(i(4x+3z)/5)                        (5)

solves Helmholtz because (4/5)(-3/4)+3/5=0. It has one carrier
omega=(4/5,0,3/5), with an angular tangential derivative producing the
linear prefactor. Its exact real zero set is the plane z=3x/4.
The unit normal (-3/5,0,4/5) has zero carrier component. Its slope is
exactly (3/5)/(4/5)=3/4, the equality case of the staged cap slope bound.
This is a true global zero-plane countertest, not an LG counterexample:
the tangent-normal frequency is zero, not positive, and the graph has
nonzero slope in the positive-frequency coordinates. It cannot contain
the whole boundary of a bounded open set: a vertical interior line has
two distinct boundary endpoints, whereas this plane allows only one
zero height on that line.

## 2. A concrete three-level jet counterattack and its first failed term

This example tests the limitation of (1), not the full LG conclusion.
Set k=1, u=1/pi and c=(1/3,2/3,1). Let sigma_c be normalized uniform
measure on the latitude s=c (the last is the north-pole atom). Its field
is B_c(r,z)=J0(sqrt(1-c^2)r)e^{icz}. Choose

    a1=-9u^2-(15/2)i u,
    a2=18u^2+12i u,
    a3=-9u^2-(9/2)i u,
    W=sum_j a_j B_(c_j).                             (6)

This is an actual finite complex measure on three latitudes in s>=1/3.
The exact moments are M0=sum a=0, M1=sum ca=i/pi and
M2=sum c^2 a=-2/pi^2. Consequently W(0)=0, W_z(0)=-1/pi,
W_zz(0)=2/pi^2, W_xx(0)=W_yy(0)=-1/pi^2, and every other first/second
derivative required by axial symmetry is zero. These match the complete
order-two jet of sin(|x+pi e_z|)/|x+pi e_z| at zero.

On the actual spherical graph f(r)=sqrt(pi^2-r^2)-pi, the r^0 and r^2
trace coefficients vanish. Expansion of J0 and the exponential gives
the FIRST nonzero possible remaining coefficient, at r^4, exactly as

    -29/(96pi^2)+3/(8pi^4)
         +i[1/(2pi^3)-5/(144pi)].                     (7)

The imaginary part is strictly positive; the retained Arb enclosure is
0.005073340612995901830482987221190569155250... . The exact rational
symbolic calculation and a direct interval evaluation are in
check_graph_mechanisms.py. Thus the spherical trace is NOT identically
zero. This example realizes the finite-jet warning explicitly with
three heights; it does not supply an exact curved zero wall.

For reproducibility, the r^4 coefficient before substituting moments is
(M0-2M2+M4)/64+i(M1-M3)/(8pi)-M2/(8pi^2)-i M1/(8pi^3).
The three frequencies obey c^3-2c^2+(11/9)c-2/9=0, giving the moments
M3=-4/pi^2-11i/(9pi), M4=-50/(9pi^2)-20i/(9pi), and hence (7).

## 3. No spherical zero wall at any radius for a proper angular support

### Statement

Let g be any finite-order distribution on the unit sphere whose support
misses a nonempty relatively open set. If W_g vanishes on a nonempty
open patch of ANY real sphere of radius R>0, with any center, then g=0.
No simplicity or multiplicity restriction on k^2 is assumed.

### Proof

Translation multiplies g by a nonvanishing smooth exponential and does
not change its support, so put the center at zero. The trace is analytic
on the connected physical sphere; an open zero patch implies zero on
the whole sphere. Choose a real orthonormal spherical-harmonic basis
Y_(l,m) for ordinary surface area and set g_(l,m)=g(Y_(l,m)). For each
degree l,m, direct integration of the plane-wave kernel, or separation
of its regular radial ODE and its leading Taylor term at zero, gives

    [W_g(R theta)]_(l,m)=4pi i^l j_l(kR) g_(l,m)      (8)

in the ordinary-area normalization: the left coefficient is the integral
of W_g(R theta)Y_(l,m)(theta) over the sphere. The scalar multiplier is nonzero except
at the zeros of j_l. Formula (8) remains valid for distributions, by
pairing the smooth kernel against each harmonic before applying g.
Completeness of the harmonics for distributions follows, for example,
from repeated spherical-Laplacian estimates on smooth test functions
and their convergent harmonic expansions.

Only finitely many l can have j_l(kR)=0. Indeed such a zero would give
the nonzero regular radial function v(r)=j_l(kr), v(R)=0, satisfying

    integral_0^R [r^2|v'|^2+l(l+1)|v|^2]dr
            =k^2 integral_0^R r^2|v|^2dr.             (9)

The boundary term at zero vanishes by regularity v=O(r^l). If
l(l+1)>=k^2R^2, the inequality r^2<R^2 on the interior and the
nonnegative derivative term make (9) impossible. Thus all but finitely
many g_(l,m) vanish. The distribution g is a finite spherical-harmonic
sum, hence an analytic function. Its missing open support patch forces
that function to be zero, and analytic continuation gives g=0.

This proves exact LG for a spherical graph patch whenever its associated
angular support is proper. It handles every radius and every possible
finite collection of resonant harmonic degrees, extending the staged
first-radial-sphere test without a general simplicity assertion.

## 4. A direct entire-wave bridge to the physical problem is impossible

### Statement with original admissibility

Let D be any nonempty admissible obstacle from the original problem,
with connected exterior, coefficient-one incident plane p_d and physical
outgoing sound-soft total field U_D. There is NO entire Helmholtz
solution E which agrees with U_D on any nonempty open subset of G_D.
This includes a proposed entire strict-cap representation of U_D on an
open difference region lying in G_D.

### Proof

Both E and U_D are analytic Helmholtz solutions in the connected open
set G_D. Coincidence on an open subset therefore gives E=U_D throughout
G_D. Set V=E-p_d. This is an entire Helmholtz solution and equals the
outgoing scattered field outside a ball containing D.

An entire outgoing Helmholtz solution is zero. To verify that standard
fact explicitly, project V(r theta) onto each spherical harmonic. The
regular radial ODE at r=0 makes its coefficient A_(l,m) j_l(kr).
Outgoing Sommerfeld radiation outside a ball makes the same coefficient
B_(l,m) h_l^(1)(kr). The regular j_l is half the sum of the outgoing
and incoming Hankel functions; their Wronskian is nonzero on r>0.
Hence the two radial expressions can agree on an interval only if both
coefficients are zero. This holds at every l,m, so V=0 by harmonic
completeness. Equivalently this is the usual entire-outgoing uniqueness
lemma; no cancellation among a finite set of far-field modes is used.

Thus E=p_d. Taking the boundary trace from G_D would give p_d=0 on
partial D, but |p_d(x)|=1 at every real x and the nonempty bounded smooth
obstacle has nonempty boundary. This contradiction proves the statement.

The theorem does not imply original uniqueness A. Two physical total
fields with equal far fields may share a non-entire analytic continuation
whose singularities remain inside the obstacles. What it DOES rule out
is the suggested direct identification with an entire strict-cap wave,
even on an open piece of an exterior difference region. Such an equality
would be false, not merely a missing convenient assumption. A different
indirect implication from an entire-wave theorem would require its own
explicit argument; none is claimed here.

## 5. Combined endpoint boundary

CORE_PROOF proves (LG) for definite quadratic graphs and arbitrary
finite-order cap distributions, with a genuine full-sphere measure
counterattack when the pole restriction is removed. This file proves
the two-frequency theorem and complete bounded-wall consequence, the
sharp derivative-atom plane example, an explicit finite-jet failure,
the all-radius spherical-wall theorem, and the direct physical bridge
obstruction. The bounded helper proves additional exact single-atom
polynomial graph cases with all amplitude degrees.

The one first open LG arrow is the arbitrary positive-branch distribution
on a general exact real analytic critical graph outside these classes.
No counterexample satisfying ALL LG hypotheses has been found. A local
counterexample, if found later, would still require a whole bounded wall
to settle the auxiliary bounded-wall question. An auxiliary wall result
would still not by itself resolve the original physical alternatives.
Neither original A nor B is proved by this packet.


---

# Complete bounded-helper supporting proof (unchanged contents)

# Single-atom polynomial graph-trace obstructions

RH_MODE=RETHLAS_ONLY. Requested inherited model gpt-6-astra / ultra;
effective backend UNVERIFIED. Bounded author support only; no native
verifier was called. All earlier namespaces are frozen.

Fix k>0. Let P be a complex polynomial in (x,y,z), and put

    W(x,y,z)=exp(ikz)P(x,y,z),
    L_k P=(partial_x^2+partial_y^2+partial_z^2)P+2ik partial_z P.

This is the single spectral atom at the strictly positive normal carrier
k e_z, with finite tangential distribution derivatives. All polynomial
amplitudes considered below satisfy L_k P=0.

The complete supporting proof establishes the following exact scoped
statements.

1. Every polynomial solution is uniquely determined by Q(x,y)=P(x,y,0):
   P=exp(iz[sqrt(k^2+Delta_(x,y))-k])Q, where both series terminate on
   polynomials. Its z^m coefficient has transverse degree at most
   deg(Q)-2m.
2. If P has total degree at most four, it cannot have a regular real
   analytic zero graph z=f(x,y) with f(0)=0, grad f(0)=0 and P_z(0)!=0.
   More generally, any amplitude affine in z is excluded at such a point,
   with no bound on its transverse degree.
3. For arbitrary amplitude degree, if f is a real polynomial of degree
   d>=2 whose leading homogeneous part is positive or negative definite,
   P(x,y,f(x,y))=0 on any nonempty open real set forces P=0. This assertion
   does not require a regular zero or a critical point.
4. For arbitrary amplitude degree, the same conclusion holds for every
   real polynomial cylindrical graph z=g(x) with deg(g)>=2, after any
   transverse rotation and translation. A constant horizontal graph is
   also injective. Thus it covers all such graphs having a critical point.

The exact computation separately tests four fixed real graph divisors at
k=1, with polynomial quotient degree at most six. In every case the real
linear map Q -> L_1(FQ) has rank 168 on 168 columns. These finite ranks are
not assertions for arbitrary quotient degree. The four divisors are

    z-x^2+y^2,
    z-x^2,
    (1+x)z-x^2-y^2,
    z-x^3-y^3.

Two hundred exact rational polynomial identities also check the finite
propagator, weighted leading equations, and quartic elimination used in
the analytic derivation. No approximate residual or floating scan is used.

The general single-atom problem for arbitrary-degree polynomial amplitude
and arbitrary regular real analytic critical graph remains unresolved.
In particular this packet does not classify higher-degree real algebraic
graph factors with indefinite leading geometry. It does not prove (LG)
for arbitrary finite-order strict-cap distributions, a complete bounded
zero wall, or either alternative of the original fixed-plane problem.


# Complete single-atom derivation and counterattacks

RH_MODE=RETHLAS_ONLY. Requested inherited gpt-6-astra / ultra, effective
backend UNVERIFIED. This bounded supporting proof is not a fresh native
verification or an original-endpoint certificate. The root owns both.

The complete current input and its staged complete STATEMENT.md and
PROOF.md were read before reasoning. No staged LG or earlier lane verdict
is a premise. The proof below is independent polynomial and Green-identity
analysis. All new files stay in this helper directory and append-only
memory uses problem_id=relay001/continuation_013_graph_trace.

## 1. Polynomial propagation from a single atom

Let Delta_T=partial_x^2+partial_y^2 and

    L_k=Delta_T+partial_z^2+2ik partial_z, k>0.

For each finite-dimensional space E_n of transverse polynomials of degree
at most n, Delta_T is nilpotent. Therefore the binomial expression

    A=sqrt(k^2+Delta_T)-k
      =sum_(j>=1) binom(1/2,j) k^(1-2j) Delta_T^j      (1)

terminates on E_n. It has real coefficients, lowers transverse degree by
at least two, commutes with Delta_T, and satisfies
A^2+2kA=Delta_T. The identities hold exactly because a formal power-series
identity may be reduced modulo a nilpotent operator. In particular k+A
is invertible on E_n, with a terminating geometric-series inverse.

### Lemma 1

Every polynomial solution of L_k P=0 is

    P(x,y,z)=exp(izA)Q(x,y), Q=P(x,y,0).               (2)

Both exponentials needed here terminate, and the z^m coefficient of P
has transverse degree at most deg(Q)-2m. Conversely (2) solves L_k P=0
for every transverse polynomial Q.

### Proof

Choose n large enough to contain all transverse coefficients of P, and
set T(z)=exp(-izA)P(z); this is a polynomial in z with coefficients in E_n.
Conjugating the equation gives

    T''+2i(k+A)T'=0.                                  (3)

The constant term in the conjugated operator vanishes because
Delta_T-A^2-2kA=0. If T had positive z degree M, the highest coefficient
of (3), at degree M-1, would be 2i(k+A)M T_M=0.
Invertibility of k+A implies T_M=0, a contradiction. Thus T is constant,
and evaluating at z=0 proves (2). The converse follows by the same
calculation. Since each application of A lowers degree by at least two,
the stated coefficient bound follows. Also deg(P)=deg(Q): the leading
transverse term occurs already at z=0, while every term containing z
has total degree no greater than deg(Q)-m.

This class is precisely the point-supported transverse-frequency class
at xi=0 in the upper-hemisphere chart. Any polynomial Q is the Fourier
transform of a finite linear combination of derivatives of delta_0;
the propagation factor exp(iz p(xi)) with
p(xi)=sqrt(k^2-|xi|^2) becomes exp(ikz)exp(izA) on its polynomial Fourier
transform. This can equally be checked term by term, using
Delta_T exp(i y dot xi)=-|xi|^2 exp(i y dot xi).
The carrier's normal frequency is k>0 throughout. No downward branch
exp(-ikz) is hidden in (2); the polynomial requirement killed it in (3).

## 2. A general affine-in-z obstruction

### Lemma 2

Suppose L_k P=0 near zero and P is affine in z. It cannot vanish on a
real C2 graph z=f(x,y) with f(0)=0, grad f(0)=0 and P_z(0)!=0.
There is no degree assumption in x,y.

### Proof

Differentiate P(x,y,f(x,y))=0. At the critical point,
P_x=P_y=0 and

    Delta_T P=-(Delta_T f)P_z.

Since P_zz=0, the PDE at this point gives
(2ik-Delta_T f)P_z=0. Its first factor cannot be zero, because f is real
and k>0. This contradicts P_z!=0. By Lemma 1 it already excludes every
polynomial amplitude of total degree at most three.

The general second-order identity, without the affine assumption, is

    P_zz/P_z=Delta_T f-2ik.                           (4)

This explicitly identifies why simply repeating the affine argument at
higher degree fails: the imaginary part of P_zz/P_z may cancel -2k.

## 3. Extracting a real polynomial graph factor at a regular point

### Lemma 3

If a complex polynomial P vanishes on a real analytic graph near zero,
and P_z(0)!=0, there is an irreducible polynomial F with real coefficients
and a complex polynomial Q such that

    P=FQ, F(0)=0, F_z(0)!=0, Q(0)!=0.                 (5)

The graph germ is the zero germ of F. This does not assert that the graph
function itself is polynomial.

### Proof

Factor P into irreducible complex polynomial factors. At zero exactly
one factor vanishes, it has multiplicity one, and it has nonzero z
derivative; otherwise the product rule would give P_z(0)=0. Denote this
factor by F. Its unique holomorphic implicit graph agrees with the given
real analytic graph. Reflection of the coefficients gives F#, which
vanishes on the same real graph because that graph is real. Analytic
continuation in the two graph variables makes the two complex graph
germs identical.

For clarity the algebraic consequence requires no global entire-factor
theorem. Regard F and F# as polynomials in z over C(x,y). Their resultant
vanishes on an open set of (x,y), since they share the implicit root there,
so the resultant is the zero polynomial. They have a common factor over
C(x,y); clearing denominators and Gauss' lemma produce a common
polynomial factor. Neither has a factor depending only on x,y, since F
is irreducible and F_z(0)!=0. Irreducibility therefore implies F#=cF
for a nonzero constant c. Applying # twice gives |c|=1. Multiplying F by
an appropriate constant phase makes its coefficients real. This changes
Q by the inverse phase and proves (5).

This is an ordinary polynomial UFD/resultant argument. It is available
here because P is polynomial. It is not the unjustified extension of
a local holomorphic factor to an entire factor of controlled growth
disallowed in the full staged problem.

## 4. Complete obstruction through total degree four

### Proposition 4

Let P be a polynomial of total degree at most four satisfying L_k P=0.
There is no regular real analytic critical graph zero as in Lemma 2.

### Proof

By Lemma 1 the z degree is at most two; the affine case is excluded.
In the remaining case

    P=a z^2+C(x,y)z+D(x,y),
    a!=0 constant, deg C<=2, deg D<=4.                (6)

Use Lemma 3. A real irreducible factor F carrying the graph has positive
z degree. If its z degree were two, Q would be independent of z, and
comparison of the z^2 coefficients in P=FQ would make both Q and that
coefficient of F constants. Thus P would be a constant multiple of a
real polynomial. The real and imaginary parts of L_k P=0 would then
give P_z=0, a contradiction.

Consequently F and Q both have z degree one. Their leading coefficients
in C[x,y] have product a!=0, so both are nonzero constants. After scaling,

    P/a=(z-f(x,y))(z+b(x,y)),                         (7)

where f is a real polynomial and b is complex. The implicit graph equals
f, so f(0)=0 and grad f(0)=0. Comparison with (6) gives
deg(b-f)<=2 and deg(fb)<=4. If deg f>2, b has the same leading term as f,
and deg(fb)=2 deg f>4, impossible. Thus f has degree at most two. A
transverse real rotation diagonalizes its real quadratic form:

    f=A x^2+B y^2, A,B real.                         (8)

Allow A or B, or both, to be zero. The following elimination covers all
these cases; it does not presume definite curvature.

Substitute (7) into the PDE and compare coefficients of z and z^0:

    Delta_T b=Delta_T f-4ik,
    -Delta_T(fb)+2+2ik(b-f)=0.                       (9)

Only the homogeneous quadratic part b_2 enters the quadratic terms of
the second equation. Set

    S=A+B, D=A-B, r2=x^2+y^2, s2=x^2-y^2,
    f=(S/2)r2+(D/2)s2,
    b_2=u r2+v s2+w xy, u,v,w complex.

The first equation in (9) gives u=S/2-ik. Direct differentiation gives

    Delta_T(f r2)=8S r2+6D s2,
    Delta_T(f s2)=4D r2+6S s2,
    Delta_T(f xy)=6S xy.

The quadratic part of (9) is (2ik-Delta_T(f times ·))b_2=2ik f. Its
two relevant equations are

    (2ik-8S)u-4D v=ikS,
    -6D u+(2ik-6S)v=ikD.                             (10)

The xy equation is harmless; no value of w can alter (10). Substituting
u yields

    Dv=k^2/2-S^2+2ikS,
    (2ik-6S)v=D(3S-5ik).

Eliminate v by multiplying the second equation by D, not by dividing
by D. Thus zero D is also covered. Taking real and imaginary parts gives

    E1:=S(6S^2-7k^2-3D^2)=0,
    E2:=k^2-14S^2+5D^2=0.                            (11)

The exact identity 5E1+3S E2=-4S(3S^2+8k^2) implies S=0 because S is
real and k>0. Then E2=k^2+5D^2 cannot vanish. This contradiction proves
the proposition for every real quadratic graph, including saddles and
degenerate Hessians, and hence for every original graph germ permitted
by degree four. No finite coefficient scan is the proof.

## 5. Arbitrary amplitude degree and definite polynomial graphs

### Lemma 5: a weighted leading equation

Let f be real polynomial of degree d>=2, with leading homogeneous part
f_d. If P(x,y,f(x,y))=0 on a nonempty real open set, polynomial division
by the monic polynomial z-f gives

    P=(z-f)Q.                                       (12)

Indeed the remainder is P(x,y,f(x,y)), a polynomial vanishing on an open
set, and hence identically zero. Give x,y weight one and z weight d.
If P_N is the highest nonzero weighted homogeneous part of P, then

    P_N=(z-f_d)Q_(N-d).                              (13)

The leading product cannot cancel since the polynomial ring is an
integral domain. If L_k P=0, comparison of the terms of weight N-2 gives

    Delta_T P_N=0,                    d>2;
    Delta_T P_N+2ik partial_z P_N=0,  d=2.            (14)

For d>2, the z derivative lowers weight by d>2 and the second z
derivative by 2d>2. For d=2 the first z derivative contributes at exactly
weight N-2 and the second still does not. Lower weighted pieces of P
cannot contribute at this highest weight. These are exact leading
equations, not a paraxial approximation to the physical PDE.

### Proposition 6

Assume f_d is positive definite or negative definite on R2 minus zero.
Then no nonzero polynomial P solving L_k P=0 has the trace in Lemma 5.
No bound on deg P, no critical-point assumption, and no regular-zero
assumption are needed.

### Proof

Let s=1 or -1 be the sign of f_d, so q=s f_d>0 away from zero. The
domain E={q<1} is bounded, contains zero, and has smooth boundary. To
check these properties, homogeneity and compactness of the unit circle
give q(y)>=c|y|^d with c>0. Euler's identity y dot grad q=dq makes
grad q nonzero at q=1. In particular ordinary Green identities apply.

Set H(y)=P_N(y,s). Equation (13) makes H zero on partial E, because
f_d=s there. If d>2, (14) makes H harmonic. Multiplying its equation
by conjugate(H), integrating, and using H=0 on the boundary gives
int_E |grad H|^2=0. Thus H=0 throughout E, and being polynomial it is
identically zero.

If d=2, weighted Euler's identity gives

    y dot grad H+2s P_N,z(y,s)=N H.

Equation (14) becomes

    Delta_T H+iks(N H-y dot grad H)=0.               (15)

Multiply by conjugate(H), integrate over E, and take the imaginary part.
The Laplace contribution is the real number -int_E |grad H|^2. Also

    Re int_E conjugate(H) y dot grad H
      = (1/2)int_E y dot grad |H|^2
      =-int_E |H|^2,

since the transverse dimension is two and H vanishes on the boundary.
Thus the imaginary part of (15) is exactly

    ks(N+1)int_E |H|^2=0.                           (16)

Because k>0 and N>=0, H is zero. The sign s causes no problem.

Finally H identically zero forces P_N identically zero, not merely a
zero slice. Weighted homogeneity states
P_N(lambda y,lambda^d z)=lambda^N P_N(y,z) for lambda>0. For every
z of sign s choose lambda=|z|^(1/d), so
P_N(y,z)=lambda^N H(y/lambda)=0. This is an open real set, so the
polynomial P_N is zero everywhere, contrary to its definition. The
contradiction proves the proposition.

The strict definiteness of f_d is a substantive hypothesis. For a saddle
or a general algebraic graph, the level-set domain used above need not
be bounded. Omitting that point would invalidate (16)'s boundary argument.

## 6. Every polynomial cylindrical graph

### Proposition 7

Let f(x,y)=g(x) for a real polynomial g of degree d>=2. If a polynomial
P solves L_k P=0 and P(x,y,g(x))=0 on a real open set, then P=0.
The same statement holds after transverse rotations and translations.

### Proof

Assume P is nonzero and let M be its highest degree in y. Its coefficient
A(x,z) at y^M is nonzero. The coefficient of y^M in the PDE is

    A_xx+A_zz+2ik A_z=0,

because no higher y coefficients can contribute through partial_y^2.
The zero trace is a polynomial identity, so A(x,g(x))=0.
Apply the weighted argument of Lemma 5 in one transverse dimension.
For d>2, its highest weighted part A_N satisfies A_N,xx=0 and is divisible
by z-a x^d, where a!=0 is the leading coefficient of g. The first
condition makes its degree in x at most one, while the second makes that
degree at least d, a contradiction in the polynomial ring R[z][x]
(or C[z][x]).

For d=2 the leading term a x^2 is definite in one dimension. The preceding
Green proof applies to the bounded interval {|a|x^2<1}; in (16) the factor
N+1 is replaced by N+1/2. It is again nonzero. This proves the result.
Transverse rotations and translations preserve Delta_T and partial_z.
A constant horizontal graph is injective directly from (2), since its
propagator is invertible. The only affine graph with a critical point
is such a constant graph.

## 7. Actual counterattacks and their exact scope

### A. The first possible quadratic factor

The exact candidate class (7) was tested symbolically with an arbitrary
real Hessian, not merely a radial paraboloid. Equations (9)-(11) show its
failure at the precise contradictory equality k^2+5D^2=0. This closes
the entire total-degree-four case. The tempting local ratio in (4) can
be satisfied at one point, but the full polynomial coefficient equations
cannot be satisfied by this class.

### B. Fixed higher-degree divisors outside the definite theorem

At k=1 `check_polynomial.py` forms every monomial quotient Q of total
degree at most six for each of the four fixed real divisors

    F1=z-x^2+y^2,
    F2=z-x^2,
    F3=(1+x)z-x^2-y^2,
    F4=z-x^3-y^3.

All have a real analytic graph germ with f(0)=0 and grad f(0)=0, and
F_z(0)=1. F3 gives the nonpolynomial rational graph
f=(x^2+y^2)/(1+x) near zero. F1 has indefinite quadratic leading form;
F4 has an odd-degree indefinite leading form. Thus three tests target
classes not covered by Proposition 6 or Proposition 7.

For a real monomial quotient M, write L_1(FM)=a+i b with real rational
coefficient vectors a,b. The real matrix on complex quotient coefficients
is the block matrix [[a,-b],[b,a]]. Each test has 84 complex quotient
monomials, hence 168 real columns. The exact FLINT rational ranks are

    F1: 232 rows, rank 168;
    F2: 210 rows, rank 168;
    F3: 236 rows, rank 168;
    F4: 310 rows, rank 168.

Thus no nonzero quotient in that finite space produces a Helmholtz
amplitude divisible by the tested F. These are exact finite-dimensional
exclusions, including quotients with Q(0)=0. For F1,F3,F4 the first
unsupported extension would be to arbitrary quotient degree. Nothing in
the rank computation proves that extension. F2 is independently covered
for every degree by Proposition 7.

### C. The simplest multi-atom alternative

Two distinct upward atoms cannot give a regular horizontal-tangent graph.
Write W=c1 exp(i[xi1 dot y+p1 z])+c2 exp(i[xi2 dot y+p2 z]), with
p_j=sqrt(k^2-|xi_j|^2)>0. At a zero at the origin c2=-c1. A critical graph
trace gives partial_y W(0)=i c1(xi1-xi2)=0. Unless both coefficients vanish,
xi1=xi2, and the positive branch then gives p1=p2. The whole wave is zero.
This is an exact first-jet obstruction for two atoms. It does not apply
to more atoms or their derivatives; the staged finite-jet construction
already shows why a finite-prefix argument cannot be extended casually.

## 8. Reproducibility, source applicability, and missing tools

`check_polynomial.py` uses exact Python Fraction arithmetic for a sparse
polynomial ring over Gaussian rationals, plus the already installed FLINT
fmpq matrix rank routine. Its 200 exact polynomial identity checks include
all transverse monomial data of degree at most ten in (2), the coefficient
degree bound, the two formal quartic elimination identities, and weighted
Euler/leading-PDE identities for weights d=2,4,6. The four ranks are kept
separate in `EXACT_POLYNOMIAL_CHECKS.json`.

An initial probe found that SymPy is not installed. No package was installed
or runtime changed. The derivation was implemented using exact arithmetic
already available. `ENVIRONMENT_PROBE.stdout.txt` retains that limitation.

Native theorem search and early public primary web search found related
Fischer-decomposition work, including arXiv:2209.03134, but supplied no
direct theorem for this complex drift polynomial problem. Only search
metadata and the abstract were consulted; that paper's proof was not
read or imported. Its harmonic Dirichlet setting is different from
L_k. The weighted leading argument here is proved in full, and does not
depend on an asserted Fischer decomposition or a support-factor theorem.
No absence of a search result is treated as a mathematical obstruction.

The foundational facts used above are finite polynomial unique
factorization/resultants, the analytic implicit/identity theorem, ordinary
polynomial division, and Green's identity on the explicitly bounded
smooth sets E. Each is applied with its hypotheses checked in the proof.
No nonlocal trace inverse, global Paley-Wiener factorization, or unproved
boundary regularity theorem is invoked.

## 9. Combined scoped theorem and exact remaining arrow

### Statement

For every fixed k>0 and every polynomial P satisfying L_k P=0, statements
1-4 of this helper's complete STATEMENT.md hold. In particular no amplitude
of total degree at most four has a regular real analytic graph zero with
horizontal tangent. For arbitrary amplitude degree, no nonzero such field
vanishes on a polynomial graph with definite leading homogeneous part, or
on a polynomial cylindrical graph. The exact finite divisor tests have
the bounded scopes stated in Section 7.

### Proof

Lemma 1 proves the polynomial representation, Lemma 2 proves the affine
case, Lemma 3 supplies the real polynomial factor needed for Proposition 4,
and its complete coefficient elimination excludes degree four.
Lemma 5 and the bounded-domain identities prove Proposition 6 for all
amplitude degrees. Proposition 7 covers cylindrical polynomial graphs.
The exact matrix construction proves precisely the four stated finite
counterattack exclusions.

### Scope and first open implication

The first open implication for this helper's larger single-atom question
is: every higher-degree real irreducible polynomial factor F of a solution
of L_k P=0, carrying a regular real critical graph germ, must force P=0.
The proved graph classes do not exhaust such factors; the rational and
indefinite examples illustrate the remaining geometry. No arbitrary-degree
claim follows from their finite ranks.

Even resolving that single-atom implication would not prove LG for general
compactly supported finite-order distributions. These entire auxiliary
waves are also not automatically physical exterior total fields with the
prescribed coefficient-one plane incident field. No complete bounded zero
wall or distinct admissible physical equal-far-field pair is constructed.
No uniqueness assertion for all original admissible obstacles is proved.
Root verification and original-target adjudication are outside this helper.


---

# Source assumptions and applicability

# Sources, complete-read boundaries and exact applicability

Only current staged input, allowed local skills, public primary papers and fresh derivations inform this pass. The four older namespaces are read for preservation hashes only. No private source paths from the staged provenance were followed. No exhaustive novelty assertion is made.

## Rigat and Wielonsky

Stephane Rigat and Franck Wielonsky, Boundary value problems and Heisenberg uniqueness pairs.
paper_id=RigatWielonsky2023; arXiv_id=2304.02318v1.
Public PDF: https://arxiv.org/pdf/2304.02318
New retained files: data/relay001/continuation_013_graph_trace.refs/public/2304.02318.pdf and .txt.

Actual read: complete introduction and Theorems 1.1, 1.2, 1.3; relevant preliminaries including the complete Theorem 2.1 statement; COMPLETE proof of Theorem 1.1; COMPLETE Schrodinger subsection 4.2, including Proposition 4.4 and Theorem 4.5. No claim of reading every unrelated subsection is made. The PDF was freshly retrieved here and text-extracted with the existing pdftotext.

Imported foundational statement, theorem_id=Theorem 2.1: if K is compact convex in R^n and F is entire with |F(Z)|<=C(1+|Z|)^N exp(H_K(-Im Z)), then F is the positive-sign Fourier transform of a distribution supported in K. Here H_K(v)=sup_(xi in K)xi dot v. The source uses the opposite Fourier sign; the displayed sign is the exact conversion. Fourier injectivity is a standard accompanying distributional Fourier fact.

Instantiation: the proved vertical Cauchy division bound preserves precisely this estimate for K={|eta|^2+s^2<=k^2,s>=b'>-k}. Thus the quotient has compact support in K. No analytic-continuation-of-varieties theorem is needed: the graph is globally monic and its composition entire.

Diagnostic non-import: Theorem 1.1 uses specified convex boundary geometry, continuity and solution-class regularity for a layer potential and uniqueness of an interior Dirichlet problem. Its Schrodinger example treats a rectangle with prescribed C2 densities. These assumptions are not available for an arbitrary finite-order sphere distribution. Its proof suggested the division interface but cannot supply the missing regularity. CORE Sections 3-5 replace that gap with a new smooth dual proof. No general HUP theorem is invoked.

## Srivastava

R. K. Srivastava, Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on R^n.
paper_id=Srivastava2015; arXiv_id=1507.02624.
Public PDF: https://arxiv.org/pdf/1507.02624
New retained files: data/relay001/continuation_013_graph_trace.refs/public/1507.02624.pdf and .txt.

Actual read: Section 4 through the COMPLETE proof of Theorem 4.2, including Lemma 4.1 and the definitions and spherical harmonic expansion (4.2)-(4.3). The source's Fourier sign is negative and its surface area normalized; neither convention is silently transferred to the new ordinary-area positive-sign construction.

No theorem is imported. Theorem 4.2 concerns a special L1_sym class, defined by equality C_k^l=C_(k')^l across harmonic degrees whenever |l|<=min(k,k'). It is not the class of all axisymmetric densities. Our nonzero axisymmetric density has mean zero because its trace vanishes at the origin. If it satisfied the displayed cross-degree condition then all its m=0 coefficients would equal its zero constant coefficient, and all other coefficients already vanish by axisymmetry; harmonic completeness would force g=0. It therefore lies outside that class. An unrestricted paraboloid theorem cannot be inferred from this source.

## Other retrieval

The actual native search_arxiv_theorems response is retained verbatim as THEOREM_SEARCH_RAW.json. Its returned statements from arXiv:1704.05598, 1902.01744 and math/9811118 concern different operators and geometries. None is imported or used as evidence of impossibility.

Early public web searches identified the HUP leads above. Abstracts alone supplied no theorem. The helper consulted the abstract of arXiv:2209.03134 for Fischer-decomposition terminology only; it imported no result. The current input's Grochenig-Jaming arXiv:1608.06738 reference remains a lead, not a read proof or dependency.

A further native search targeting the actual new paraboloid/Schrodinger mechanism is saved verbatim in QUADRATIC_SEARCH_RAW.json. It returned arXiv:2211.05687 (phaseless STFT sampling), 2004.04392 (electromagnetic polyhedra) and 1001.2998 (impedance concentric electromagnetic spheres). Their different data, equations and hypotheses supply no applicable result. No missing search hit is treated as proof of novelty or impossibility.

## Standard foundations and actual new reasoning

The proof explicitly states the self-adjoint uniformly elliptic Dirichlet operator on the smooth fixed disk, its domain H2 intersect H0^1, the sign reduction for negative C, the real smooth potential, and the unitary Duhamel construction in every operator domain. This is standard elliptic spectral theory, not an unexamined moving-boundary result. Its instantiated hypotheses and smoothness argument are spelled out in CORE Section 3.

The identity theorem, Fourier injectivity, finite-order point-supported distributions, smooth extension, distributional flatness, Green's identity, harmonic completeness and the regular/outgoing radial Helmholtz decomposition are used with explicit roles in the proofs. The specialized lens, normal-layer, polynomial, transport, sphere-energy and physical-bridge arguments are derived here. No Archon/Lean formalization or hidden replacement theorem is claimed.

SOURCE_MANIFEST.json records actual public file hashes and extraction artifacts. READ_MANIFEST.json records staged/read scopes. The preserved larger staged manifest is not a declaration that its private files were available or read.


---

# theorem-target original_fixed_plane_problem

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.


## proof status

CHECKPOINT. The original alternatives above remain unresolved. The complete earlier sections prove scoped graph and physical-bridge candidates and give exact opposing constructions. They provide neither a general strict-cap bounded-wall theorem nor two physical admissible obstacles with equal full complex far fields for the coefficient-one incident plane.

The one first open implication of the selected route is general LG outside the proved classes: arbitrary finite-order positive-branch spectrum with an exact real analytic critical zero trace implies zero spectrum, or an explicit counterexample satisfying all those hypotheses. Even that auxiliary implication would require a separate indirect physical argument. The direct entire identification is impossible by PB. No accepted original proof or blueprint_verified.md is claimed.
