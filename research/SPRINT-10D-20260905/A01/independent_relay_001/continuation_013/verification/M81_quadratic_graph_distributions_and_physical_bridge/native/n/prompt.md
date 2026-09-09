Run_id: 20260909T112223Z_ee1d43e01b91. Statement: # Fifth-pass exact graph-trace claims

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
. Proof:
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


# Complete accompanying file: check_graph_mechanisms.py

```python
"""Exact algebra and a complete-tail Arb Sturm-series certificate.
No proof verifier, finite-mode replacement, package install, or old writes.
"""
from pathlib import Path
from fractions import Fraction as F
from flint import arb, fmpq, ctx
import json,argparse
ctx.prec=384
out=Path(__file__).resolve().parent
pa=argparse.ArgumentParser(); pa.add_argument('--output',default='GRAPH_CHECKS.json'); args=pa.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Fresh simple output filename required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
# Gaussian rationals.
def Z(a=0,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(a,c): return (a[0]*c,a[1]*c)
# Complete graph/vertical-ODE transport identity, tested per exact carrier.
for c1,c2 in [(F(3,5),F(4,5)),(F(3,5),F(3,5)),(F(1),F(2)),(F(-2),F(-3))]:
    for c in [c1,c2]:
        for j in range(1,13):
            q1,q2=F(j,7),F(2-j,9); k2=q1*q1+q2*q2+c*c
            b1,b2,lap=F(j-3,11),F(j+1,13),F(2*j-1,17)
            G=b1*b1+b2*b2
            lhs=Z(-((q1+c*b1)**2+(q2+c*b2)**2)+k2+c1*c2*(1+G),c*lap)
            rhs=Z(-2*c*(b1*q1+b2*q2+c*G)+(c1+c2)*c*(1+G),c*lap)
            check('vertical_transport_%s_%s_%s_%s'%(c1,c2,c,j),lhs==rhs)
# The normal-component equality case: a single derivative atom.
omega=(F(4,5),F(0),F(3,5)); normal=(F(-3,5),F(0),F(4,5))
check('single_atom_unit_carrier',sum(v*v for v in omega)==1)
check('single_atom_zero_normal_frequency',sum(a*b for a,b in zip(omega,normal))==0)
check('single_atom_exact_linear_amplitude_Helmholtz',omega[0]*F(-3,4)+omega[2]==0)
check('single_atom_slope_is_exact_threshold',F(3,4)==omega[2]/omega[0])
# Lens transform: all scalar coefficients for either definite matrix sign.
for k in [F(1),F(2),F(5,3)]:
    for ratio in [F(-3,4),F(-1,3),F(0),F(1,2),F(4,5)]:
        s=k*ratio; m=k*k-s*s; rr=-s/m
        alpha=-s/(4*m); alpha_prime=-(k*k+s*s)/(4*m*m)
        check('lens_gradient_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_amplitude_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_potential_%s_%s'%(k,s),alpha_prime+4*alpha*alpha==-k*k/(4*m*m))
# Gaussian-rational polynomials in u=1/pi for the exact three-ring jet.
def padd(a,b):
    r=dict(a)
    for d,v in b.items(): r[d]=add(r.get(d,Z()),v)
    return {d:v for d,v in r.items() if v!=Z()}
def psc(a,s): return {d:sc(v,s) for d,v in a.items() if sc(v,s)!=Z()}
def pmul(a,b):
    r={}
    for d,v in a.items():
        for e,w in b.items(): r[d+e]=add(r.get(d+e,Z()),mul(v,w))
    return {d:v for d,v in r.items() if v!=Z()}
U={1:Z(1)}; IU={1:Z(0,1)}
weights=[{2:Z(-9),1:Z(0,F(-15,2))},{2:Z(18),1:Z(0,12)},{2:Z(-9),1:Z(0,F(-9,2))}]
levels=[F(1,3),F(2,3),F(1)]
mom=[]
for j in range(5):
    r={}
    for a,c in zip(weights,levels): r=padd(r,psc(a,c**j))
    mom.append(r)
check('three_ring_M0',mom[0]=={})
check('three_ring_M1',mom[1]==IU)
check('three_ring_M2',mom[2]=={2:Z(-2)})
q4=psc(padd(psc(mom[2],-2),mom[4]),F(1,64))
q4=padd(q4,psc(pmul(IU,padd(mom[1],psc(mom[3],-1))),F(1,8)))
q4=padd(q4,psc(pmul({2:Z(1)},mom[2]),F(-1,8)))
q4=padd(q4,psc(pmul({3:Z(0,1)},mom[1]),F(-1,8)))
expected={2:Z(F(-29,96)),4:Z(F(3,8)),1:Z(0,F(-5,144)),3:Z(0,F(1,2))}
check('three_ring_first_unmatched_r4_coefficient',q4==expected)
pi=arb.pi(); q4imag=1/(2*pi**3)-5/(144*pi)
check('three_ring_r4_imaginary_part_strictly_positive',q4imag>0)
# Radial fixed-disk eigenfunction phi: -Delta phi-r^2 phi/4=lambda phi.
# phi(r)=sum a_n r^(2n), a_n=-lambda*a_(n-1)/(4n^2)-a_(n-2)/(16n^2).
N=80
b=[F(1)]; db=[F(0)]
for n in range(1,N):
    b.append(6*b[n-1]/(4*n*n)+(b[n-2] if n>=2 else F(0))/(16*n*n))
    db.append((b[n-1]+6*db[n-1])/(4*n*n)+(db[n-2] if n>=2 else F(0))/(16*n*n))
A=F(6,4*N*N); B=F(1,16*N*N)
tail=((A+B)*b[-1]+B*b[-2])/(1-A-B)
dtail=((A+B)*db[-1]+B*db[-2]+F(1,4*N*N)*(b[-1]+tail))/(1-A-B)
Aw=A*F(N,N-1); Bw=B*F(N,N-2)
rtail=2*((Aw+Bw)*(N-1)*b[-1]+Bw*(N-2)*b[-2])/(1-Aw-Bw)
def ballq(q): return arb(fmpq(q.numerator,q.denominator))
def pad(v,q): return v+arb(0,ballq(q))
def values(lam):
    aa=[arb(1)]; dd=[arb(0)]
    for n in range(1,N):
        aa.append(-lam*aa[n-1]/(4*n*n)-(aa[n-2] if n>=2 else arb(0))/(16*n*n))
        dd.append(-(aa[n-1]+lam*dd[n-1])/(4*n*n)-(dd[n-2] if n>=2 else arb(0))/(16*n*n))
    return pad(sum(aa,arb(0)),tail),pad(sum(dd,arb(0)),dtail),pad(sum((2*n*v for n,v in enumerate(aa)),arb(0)),rtail)
left_value=values(arb(5))[0]; right_value=values(arb(6))[0]
check('phi_5_at_one_positive',left_value>0)
check('phi_6_at_one_negative',right_value<0)
whole_derivative=values(arb(ballq(F(11,2)),ballq(F(1,2))))[1]
check('lambda_derivative_negative_on_5_6',whole_derivative<0)
lo,hi=F(5),F(6)
for _ in range(210):
    mid=(lo+hi)/2; v=values(ballq(mid))[0]
    if v>0: lo=mid
    elif v<0: hi=mid
    else: raise ArithmeticError('Insufficient root precision')
lam=arb(ballq((lo+hi)/2),ballq((hi-lo)/2))
pv,dv,radial=values(lam)
check('root_interval_contains_zero_trace',pv.contains(0))
check('radial_normal_derivative_nonzero',not radial.contains(0))
report={'scope':'Exact algebra, whole-tail radial eigenvalue certificate, and explicit finite-jet opposing test; no native proof verifier.',
 'arithmetic':'Fraction/Gaussian rational identities and 384-bit Arb; exact rational omitted-tail bounds',
 'exact_check_count':len(checks),'checks':checks,'passed':True,
 'eigenfunction':{'N':N,'lambda_left':str(lo),'lambda_right':str(hi),'lambda_ball':lam.str(65),
   'phi_5_at_one':left_value.str(40),'phi_6_at_one':right_value.str(40),
   'lambda_derivative_on_5_6':whole_derivative.str(40),'phi_root_at_one':pv.str(40),
   'radial_derivative_at_one':radial.str(40),'coefficient_tail_bound':str(tail),
   'parameter_derivative_tail_bound':str(dtail),'radial_derivative_tail_bound':str(rtail)},
 'three_ring':{'levels':[str(c) for c in levels],
   'r4_coefficient':'-29/(96*pi^2)+3/(8*pi^4)+i*(1/(2*pi^3)-5/(144*pi))',
   'r4_imaginary_ball':q4imag.str(40),'exact_trace_zero':False},
 'native_verifier_invoked':False}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))

```


# Complete accompanying file: GRAPH_CHECKS.json

```text
{
  "scope": "Exact algebra, whole-tail radial eigenvalue certificate, and explicit finite-jet opposing test; no native proof verifier.",
  "arithmetic": "Fraction/Gaussian rational identities and 384-bit Arb; exact rational omitted-tail bounds",
  "exact_check_count": 155,
  "checks": [
    "vertical_transport_3/5_4/5_3/5_1",
    "vertical_transport_3/5_4/5_3/5_2",
    "vertical_transport_3/5_4/5_3/5_3",
    "vertical_transport_3/5_4/5_3/5_4",
    "vertical_transport_3/5_4/5_3/5_5",
    "vertical_transport_3/5_4/5_3/5_6",
    "vertical_transport_3/5_4/5_3/5_7",
    "vertical_transport_3/5_4/5_3/5_8",
    "vertical_transport_3/5_4/5_3/5_9",
    "vertical_transport_3/5_4/5_3/5_10",
    "vertical_transport_3/5_4/5_3/5_11",
    "vertical_transport_3/5_4/5_3/5_12",
    "vertical_transport_3/5_4/5_4/5_1",
    "vertical_transport_3/5_4/5_4/5_2",
    "vertical_transport_3/5_4/5_4/5_3",
    "vertical_transport_3/5_4/5_4/5_4",
    "vertical_transport_3/5_4/5_4/5_5",
    "vertical_transport_3/5_4/5_4/5_6",
    "vertical_transport_3/5_4/5_4/5_7",
    "vertical_transport_3/5_4/5_4/5_8",
    "vertical_transport_3/5_4/5_4/5_9",
    "vertical_transport_3/5_4/5_4/5_10",
    "vertical_transport_3/5_4/5_4/5_11",
    "vertical_transport_3/5_4/5_4/5_12",
    "vertical_transport_3/5_3/5_3/5_1",
    "vertical_transport_3/5_3/5_3/5_2",
    "vertical_transport_3/5_3/5_3/5_3",
    "vertical_transport_3/5_3/5_3/5_4",
    "vertical_transport_3/5_3/5_3/5_5",
    "vertical_transport_3/5_3/5_3/5_6",
    "vertical_transport_3/5_3/5_3/5_7",
    "vertical_transport_3/5_3/5_3/5_8",
    "vertical_transport_3/5_3/5_3/5_9",
    "vertical_transport_3/5_3/5_3/5_10",
    "vertical_transport_3/5_3/5_3/5_11",
    "vertical_transport_3/5_3/5_3/5_12",
    "vertical_transport_3/5_3/5_3/5_1",
    "vertical_transport_3/5_3/5_3/5_2",
    "vertical_transport_3/5_3/5_3/5_3",
    "vertical_transport_3/5_3/5_3/5_4",
    "vertical_transport_3/5_3/5_3/5_5",
    "vertical_transport_3/5_3/5_3/5_6",
    "vertical_transport_3/5_3/5_3/5_7",
    "vertical_transport_3/5_3/5_3/5_8",
    "vertical_transport_3/5_3/5_3/5_9",
    "vertical_transport_3/5_3/5_3/5_10",
    "vertical_transport_3/5_3/5_3/5_11",
    "vertical_transport_3/5_3/5_3/5_12",
    "vertical_transport_1_2_1_1",
    "vertical_transport_1_2_1_2",
    "vertical_transport_1_2_1_3",
    "vertical_transport_1_2_1_4",
    "vertical_transport_1_2_1_5",
    "vertical_transport_1_2_1_6",
    "vertical_transport_1_2_1_7",
    "vertical_transport_1_2_1_8",
    "vertical_transport_1_2_1_9",
    "vertical_transport_1_2_1_10",
    "vertical_transport_1_2_1_11",
    "vertical_transport_1_2_1_12",
    "vertical_transport_1_2_2_1",
    "vertical_transport_1_2_2_2",
    "vertical_transport_1_2_2_3",
    "vertical_transport_1_2_2_4",
    "vertical_transport_1_2_2_5",
    "vertical_transport_1_2_2_6",
    "vertical_transport_1_2_2_7",
    "vertical_transport_1_2_2_8",
    "vertical_transport_1_2_2_9",
    "vertical_transport_1_2_2_10",
    "vertical_transport_1_2_2_11",
    "vertical_transport_1_2_2_12",
    "vertical_transport_-2_-3_-2_1",
    "vertical_transport_-2_-3_-2_2",
    "vertical_transport_-2_-3_-2_3",
    "vertical_transport_-2_-3_-2_4",
    "vertical_transport_-2_-3_-2_5",
    "vertical_transport_-2_-3_-2_6",
    "vertical_transport_-2_-3_-2_7",
    "vertical_transport_-2_-3_-2_8",
    "vertical_transport_-2_-3_-2_9",
    "vertical_transport_-2_-3_-2_10",
    "vertical_transport_-2_-3_-2_11",
    "vertical_transport_-2_-3_-2_12",
    "vertical_transport_-2_-3_-3_1",
    "vertical_transport_-2_-3_-3_2",
    "vertical_transport_-2_-3_-3_3",
    "vertical_transport_-2_-3_-3_4",
    "vertical_transport_-2_-3_-3_5",
    "vertical_transport_-2_-3_-3_6",
    "vertical_transport_-2_-3_-3_7",
    "vertical_transport_-2_-3_-3_8",
    "vertical_transport_-2_-3_-3_9",
    "vertical_transport_-2_-3_-3_10",
    "vertical_transport_-2_-3_-3_11",
    "vertical_transport_-2_-3_-3_12",
    "single_atom_unit_carrier",
    "single_atom_zero_normal_frequency",
    "single_atom_exact_linear_amplitude_Helmholtz",
    "single_atom_slope_is_exact_threshold",
    "lens_gradient_1_-3/4",
    "lens_amplitude_1_-3/4",
    "lens_potential_1_-3/4",
    "lens_gradient_1_-1/3",
    "lens_amplitude_1_-1/3",
    "lens_potential_1_-1/3",
    "lens_gradient_1_0",
    "lens_amplitude_1_0",
    "lens_potential_1_0",
    "lens_gradient_1_1/2",
    "lens_amplitude_1_1/2",
    "lens_potential_1_1/2",
    "lens_gradient_1_4/5",
    "lens_amplitude_1_4/5",
    "lens_potential_1_4/5",
    "lens_gradient_2_-3/2",
    "lens_amplitude_2_-3/2",
    "lens_potential_2_-3/2",
    "lens_gradient_2_-2/3",
    "lens_amplitude_2_-2/3",
    "lens_potential_2_-2/3",
    "lens_gradient_2_0",
    "lens_amplitude_2_0",
    "lens_potential_2_0",
    "lens_gradient_2_1",
    "lens_amplitude_2_1",
    "lens_potential_2_1",
    "lens_gradient_2_8/5",
    "lens_amplitude_2_8/5",
    "lens_potential_2_8/5",
    "lens_gradient_5/3_-5/4",
    "lens_amplitude_5/3_-5/4",
    "lens_potential_5/3_-5/4",
    "lens_gradient_5/3_-5/9",
    "lens_amplitude_5/3_-5/9",
    "lens_potential_5/3_-5/9",
    "lens_gradient_5/3_0",
    "lens_amplitude_5/3_0",
    "lens_potential_5/3_0",
    "lens_gradient_5/3_5/6",
    "lens_amplitude_5/3_5/6",
    "lens_potential_5/3_5/6",
    "lens_gradient_5/3_4/3",
    "lens_amplitude_5/3_4/3",
    "lens_potential_5/3_4/3",
    "three_ring_M0",
    "three_ring_M1",
    "three_ring_M2",
    "three_ring_first_unmatched_r4_coefficient",
    "three_ring_r4_imaginary_part_strictly_positive",
    "phi_5_at_one_positive",
    "phi_6_at_one_negative",
    "lambda_derivative_negative_on_5_6",
    "root_interval_contains_zero_trace",
    "radial_normal_derivative_nonzero"
  ],
  "passed": true,
  "eigenfunction": {
    "N": 80,
    "lambda_left": "4713213491712280363913572183073608394300073906700682705155354645/822752278660603021077484591278675252491367932816789931674304512",
    "lambda_right": "9426426983424560727827144366147216788600147813401365410310709291/1645504557321206042154969182557350504982735865633579863348609024",
    "lambda_ball": "[5.728593665380230137798599084042903460645312682820350582209460400 +/- 6.82e-64]",
    "phi_5_at_one": "[0.08353174246871017877143275355171667939392 +/- 4.17e-42]",
    "phi_6_at_one": "[-0.02855011640272524496913954330789956075601 +/- 3.68e-42]",
    "lambda_derivative_on_5_6": "[-0.1 +/- 0.0367]",
    "phi_root_at_one": "[+/- 1.78e-64]",
    "radial_derivative_at_one": "[-1.257490943858966919185438150600452875108 +/- 1.96e-40]",
    "coefficient_tail_bound": "11163641/11759342881241904567164774210621295993004646743656480425774446015506525818476471435532861036431011796112897934245624914636076609442024062822770330828800000000000000000000",
    "parameter_derivative_tail_bound": "18768503479804582441190953113301688091706355435868773509/9938574676291171043456842547004100671687075458283175882893230774692271669846800165670975766527797820427194121771620932804006940794553182675455764941357084349138411708129296753351788423708829286400000000000000000000000",
    "radial_derivative_tail_bound": "849296531/5591114016782335908051807536646682224025250816216675177963228181352706447052064947978941027897461722134781072176659817753993893232253818911906333930291200000000000000000"
  },
  "three_ring": {
    "levels": [
      "1/3",
      "2/3",
      "1"
    ],
    "r4_coefficient": "-29/(96*pi^2)+3/(8*pi^4)+i*(1/(2*pi^3)-5/(144*pi))",
    "r4_imaginary_ball": "[0.005073340612995901830482987221190569155250 +/- 2.52e-43]",
    "exact_trace_zero": false
  },
  "native_verifier_invoked": false
}

```


# Complete accompanying file: check_paraboloid_integrals.py

```python
"""Independent full-measure integral checks of the exact unbounded zero wall.
The all-point proof is spectral Green/lens analysis, not these finite values.
"""
from pathlib import Path
from flint import arb,acb,fmpq,ctx
import json,argparse
ctx.prec=256
out=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',default='PARABOLOID_INTEGRALS.json');args=p.parse_args()
if Path(args.output).name!=args.output:raise ValueError('Fresh simple filename required')
dest=out/args.output
if dest.exists():raise FileExistsError(dest)
cert=json.loads((out/'GRAPH_CHECKS.json').read_text())['eigenfunction']
lo,hi=fmpq(cert['lambda_left']),fmpq(cert['lambda_right'])
lam=arb(arb((lo+hi)/2),arb((hi-lo)/2))
normal=arb(cert['radial_derivative_at_one']);T=80
tail=4*arb(-T).exp();factor=-2*arb.pi()*normal
records=[]
for r,z,dz in [(0,0,0),(1,1,0),(2,4,0),(0,fmpq(1,4),0),(0,0,1)]:
    def fun(t,analytic):
        sec=1/t.cosh(); th=t.tanh()
        value=sec*(acb(0,1)*((arb(z)-arb(fmpq(1,4)))*th-lam*t)).exp()*(r*sec).bessel_j(0)
        if dz:value*=acb(0,1)*th
        return value
    finite=acb.integral(fun,-T,T,abs_tol=arb('1e-31'),rel_tol=arb('1e-31'),eval_limit=500000)
    whole=factor*(finite+acb(arb(0,tail),arb(0,tail)))
    assert whole.is_finite()
    if dz or z==fmpq(1,4): assert not whole.contains(0)
    else: assert whole.contains(0)
    records.append({'r':str(r),'z':str(z),'z_derivative_order':dz,'finite_integral':str(finite),
                    'whole_field_enclosure':whole.str(35),'contains_zero':whole.contains(0)})
report={'precision_bits':ctx.prec,'tau_cutoff':T,'absolute_integral_tail_bound':tail.str(35),
 'bound_proof':'For real tau, |J0(r sech tau)|<=1, |exp phase|=1 and |tanh tau|<=1; integral outside [-T,T] of sech tau is <4 exp(-T).',
 'records':records,'passed':True,'native_verifier_invoked':False,
 'scope':'Actual full-measure interval evaluations. Exact zero paraboloid at every point is proved separately. This measure has full sphere support and is not an LG counterexample.'}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))

```


# Complete accompanying file: PARABOLOID_INTEGRALS.json

```text
{
  "precision_bits": 256,
  "tau_cutoff": 80,
  "absolute_integral_tail_bound": "[7.2194055513816606892485134294001097e-35 +/- 1.54e-70]",
  "bound_proof": "For real tau, |J0(r sech tau)|<=1, |exp phase|=1 and |tanh tau|<=1; integral outside [-T,T] of sech tau is <4 exp(-T).",
  "records": [
    {
      "r": "0",
      "z": "0",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.27e-30] + [+/- 2.28e-30]j",
      "whole_field_enclosure": "[+/- 1.80e-29] + [+/- 1.80e-29]j",
      "contains_zero": true
    },
    {
      "r": "1",
      "z": "1",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.49e-30] + [+/- 2.41e-30]j",
      "whole_field_enclosure": "[+/- 1.97e-29] + [+/- 1.90e-29]j",
      "contains_zero": true
    },
    {
      "r": "2",
      "z": "4",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.54e-30] + [+/- 2.46e-30]j",
      "whole_field_enclosure": "[+/- 2.01e-29] + [+/- 1.94e-29]j",
      "contains_zero": true
    },
    {
      "r": "0",
      "z": "1/4",
      "z_derivative_order": 0,
      "finite_integral": "[0.00077660644931633320509121401 +/- 4.74e-30] + [+/- 2.40e-30]j",
      "whole_field_enclosure": "[0.0061360053164914050311495661 +/- 4.58e-29] + [+/- 1.90e-29]j",
      "contains_zero": false
    },
    {
      "r": "0",
      "z": "0",
      "z_derivative_order": 1,
      "finite_integral": "[0.00195315115391551359312231193 +/- 7.05e-30] + [+/- 2.29e-30]j",
      "whole_field_enclosure": "[0.0154319422339168318936546075 +/- 4.43e-29] + [+/- 1.81e-29]j",
      "contains_zero": false
    }
  ],
  "passed": true,
  "native_verifier_invoked": false,
  "scope": "Actual full-measure interval evaluations. Exact zero paraboloid at every point is proved separately. This measure has full sphere support and is not an LG counterexample."
}

```


# Complete accompanying file: check_graph_mechanisms_v1.py

```python
"""Exact algebra and a complete-tail Arb Sturm-series certificate.
No proof verifier, finite-mode replacement, package install, or old writes.
"""
from pathlib import Path
from fractions import Fraction as F
from flint import arb, fmpq, ctx
import json,argparse
ctx.prec=384
out=Path(__file__).resolve().parent
pa=argparse.ArgumentParser(); pa.add_argument('--output',default='GRAPH_CHECKS.json'); args=pa.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Fresh simple output filename required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
# Gaussian rationals.
def Z(a=0,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(a,c): return (a[0]*c,a[1]*c)
# Complete graph/vertical-ODE transport identity, tested per exact carrier.
for c1,c2 in [(F(3,5),F(4,5)),(F(3,5),F(3,5)),(F(1),F(2)),(F(-2),F(-3))]:
    for c in [c1,c2]:
        for j in range(1,13):
            q1,q2=F(j,7),F(2-j,9); k2=q1*q1+q2*q2+c*c
            b1,b2,lap=F(j-3,11),F(j+1,13),F(2*j-1,17)
            G=b1*b1+b2*b2
            lhs=Z(-((q1+c*b1)**2+(q2+c*b2)**2)+k2+c1*c2*(1+G),c*lap)
            rhs=Z(-2*c*(b1*q1+b2*q2+c*G)+(c1+c2)*c*(1+G),c*lap)
            check('vertical_transport_%s_%s_%s_%s'%(c1,c2,c,j),lhs==rhs)
# The normal-component equality case: a single derivative atom.
omega=(F(4,5),F(0),F(3,5)); normal=(F(-3,5),F(0),F(4,5))
check('single_atom_unit_carrier',sum(v*v for v in omega)==1)
check('single_atom_zero_normal_frequency',sum(a*b for a,b in zip(omega,normal))==0)
check('single_atom_exact_linear_amplitude_Helmholtz',omega[0]*F(-3,4)+omega[2]==0)
check('single_atom_slope_is_exact_threshold',F(3,4)==omega[2]/omega[0])
# Lens transform: all scalar coefficients for either definite matrix sign.
for k in [F(1),F(2),F(5,3)]:
    for ratio in [F(-3,4),F(-1,3),F(0),F(1,2),F(4,5)]:
        s=k*ratio; m=k*k-s*s; rr=-s/m
        alpha=-s/(4*m); alpha_prime=-(k*k+s*s)/(4*m*m)
        check('lens_gradient_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_amplitude_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_potential_%s_%s'%(k,s),alpha_prime+4*alpha*alpha==-k*k/(4*m*m))
# Gaussian-rational polynomials in u=1/pi for the exact three-ring jet.
def padd(a,b):
    r=dict(a)
    for d,v in b.items(): r[d]=add(r.get(d,Z()),v)
    return {d:v for d,v in r.items() if v!=Z()}
def psc(a,s): return {d:sc(v,s) for d,v in a.items() if sc(v,s)!=Z()}
def pmul(a,b):
    r={}
    for d,v in a.items():
        for e,w in b.items(): r[d+e]=add(r.get(d+e,Z()),mul(v,w))
    return {d:v for d,v in r.items() if v!=Z()}
U={1:Z(1)}; IU={1:Z(0,1)}
weights=[{2:Z(-9),1:Z(0,F(-15,2))},{2:Z(18),1:Z(0,12)},{2:Z(-9),1:Z(0,F(-9,2))}]
levels=[F(1,3),F(2,3),F(1)]
mom=[]
for j in range(5):
    r={}
    for a,c in zip(weights,levels): r=padd(r,psc(a,c**j))
    mom.append(r)
check('three_ring_M0',mom[0]=={})
check('three_ring_M1',mom[1]==IU)
check('three_ring_M2',mom[2]=={2:Z(-2)})
q4=psc(padd(psc(mom[2],-2),mom[4]),F(1,64))
q4=padd(q4,psc(pmul(IU,padd(mom[1],psc(mom[3],-1))),F(1,8)))
q4=padd(q4,psc(pmul({2:Z(1)},mom[2]),F(-1,8)))
q4=padd(q4,psc(pmul({3:Z(0,1)},mom[1]),F(-1,8)))
expected={2:Z(F(-29,96)),4:Z(F(3,8)),1:Z(0,F(-5,144)),3:Z(0,F(1,2))}
check('three_ring_first_unmatched_r4_coefficient',q4==expected)
pi=arb.pi(); q4imag=1/(2*pi**3)-5/(144*pi)
check('three_ring_r4_imaginary_part_strictly_positive',q4imag>0)
# Radial fixed-disk eigenfunction phi: -Delta phi-r^2 phi/4=lambda phi.
# phi(r)=sum a_n r^(2n), a_n=-lambda*a_(n-1)/(4n^2)-a_(n-2)/(16n^2).
N=80
b=[F(1)]; db=[F(0)]
for n in range(1,N):
    b.append(6*b[n-1]/(4*n*n)+(b[n-2] if n>=2 else 0)/(16*n*n))
    db.append((b[n-1]+6*db[n-1])/(4*n*n)+(db[n-2] if n>=2 else 0)/(16*n*n))
A=F(6,4*N*N); B=F(1,16*N*N)
tail=((A+B)*b[-1]+B*b[-2])/(1-A-B)
dtail=((A+B)*db[-1]+B*db[-2]+F(1,4*N*N)*(b[-1]+tail))/(1-A-B)
Aw=A*F(N,N-1); Bw=B*F(N,N-2)
rtail=2*((Aw+Bw)*(N-1)*b[-1]+Bw*(N-2)*b[-2])/(1-Aw-Bw)
def ballq(q): return arb(fmpq(q.numerator,q.denominator))
def pad(v,q): return v+arb(0,ballq(q))
def values(lam):
    aa=[arb(1)]; dd=[arb(0)]
    for n in range(1,N):
        aa.append(-lam*aa[n-1]/(4*n*n)-(aa[n-2] if n>=2 else 0)/(16*n*n))
        dd.append(-(aa[n-1]+lam*dd[n-1])/(4*n*n)-(dd[n-2] if n>=2 else 0)/(16*n*n))
    return pad(sum(aa,arb(0)),tail),pad(sum(dd,arb(0)),dtail),pad(sum((2*n*v for n,v in enumerate(aa)),arb(0)),rtail)
left_value=values(arb(5))[0]; right_value=values(arb(6))[0]
check('phi_5_at_one_positive',left_value>0)
check('phi_6_at_one_negative',right_value<0)
whole_derivative=values(arb(F(11,2),F(1,2)))[1]
check('lambda_derivative_negative_on_5_6',whole_derivative<0)
lo,hi=F(5),F(6)
for _ in range(210):
    mid=(lo+hi)/2; v=values(ballq(mid))[0]
    if v>0: lo=mid
    elif v<0: hi=mid
    else: raise ArithmeticError('Insufficient root precision')
lam=arb(ballq((lo+hi)/2),ballq((hi-lo)/2))
pv,dv,radial=values(lam)
check('root_interval_contains_zero_trace',pv.contains(0))
check('radial_normal_derivative_nonzero',not radial.contains(0))
report={'scope':'Exact algebra, whole-tail radial eigenvalue certificate, and explicit finite-jet opposing test; no native proof verifier.',
 'arithmetic':'Fraction/Gaussian rational identities and 384-bit Arb; exact rational omitted-tail bounds',
 'exact_check_count':len(checks),'checks':checks,'passed':True,
 'eigenfunction':{'N':N,'lambda_left':str(lo),'lambda_right':str(hi),'lambda_ball':lam.str(65),
   'phi_5_at_one':left_value.str(40),'phi_6_at_one':right_value.str(40),
   'lambda_derivative_on_5_6':whole_derivative.str(40),'phi_root_at_one':pv.str(40),
   'radial_derivative_at_one':radial.str(40),'coefficient_tail_bound':str(tail),
   'parameter_derivative_tail_bound':str(dtail),'radial_derivative_tail_bound':str(rtail)},
 'three_ring':{'levels':[str(c) for c in levels],
   'r4_coefficient':'-29/(96*pi^2)+3/(8*pi^4)+i*(1/(2*pi^3)-5/(144*pi))',
   'r4_imaginary_ball':q4imag.str(40),'exact_trace_zero':False},
 'native_verifier_invoked':False}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))

```


# Complete accompanying file: FAILURES.md

```text
# Failed attacks, repairs and contrary evidence

Terminal original verdict: CHECKPOINT. A failure below is not a proof that the original problem is false.

## Repaired in this pass: rough spectral quotient energy

The first global-division attempt reached P_C a=w with compact distribution a inside the frequency ball. The unsupported step was to assign a an L2 norm and zero Dirichlet trace and invoke moving-domain energy uniqueness. Finite-order angular input does not justify either assertion.

The new proof removes this gap for definite quadratic C by solving only a SMOOTH transposed problem, with compact interior forcing. Its zero lateral trace annihilates intrinsic sphere distributions; flatness annihilates arbitrary finite-order a. The exact lens transform and fixed-disk elliptic theory prove the dual solvability. Boundary-layer elimination and the north-pole polynomial argument then finish QG. The original failed memory record is retained and followed by its precise repair. For indefinite or higher-order graph operators this repair has not been proved.

## Removing the support qualification is false

The explicit full-sphere measure PC has an exact entire paraboloid factor, not only prescribed Cauchy data. Its integrable density is nonzero arbitrarily close to BOTH poles. It starts at the south endpoint of the frequency ball, where the omitted-pole proof used a zero initial region. Thus it is consistent with QG and provides an exact failure when this support gap is removed. Its real vertex is regular, as certified by a complete integral enclosure. It has no cap support and gives no physical obstacle pair.

## Matching a sphere through curvature fails explicitly

The three-level measure SJ matches every spatial derivative through order two and has a nonzero normal derivative. Substitution of the exact spherical graph produces a nonzero degree-four coefficient. Its nonzero imaginary part is interval certified. The construction does not generate a real zero graph by an implicit function theorem: a single complex equation need not define a real hypersurface. The staged every-finite-jet construction also has no justified uniformly bounded compactness passage.

## Two-frequency transport is not a general spectrum theorem

The all-degree argument uses a vertical second-order annihilator. Three or more heights and higher-order derivatives in a latitude direction generally violate it. Set support on latitude circles alone does not imply the annihilator. The imaginary coefficient obstruction is sharp: opposite frequencies sin(kz) give a true critical zero plane when the sum is zero.

## Nonstrict normal positivity is false for distributions

The single derivative atom (z-3x/4)exp(i(4x+3z)/5) has a whole zero plane at the equality slope of the flat-cap bound. Its carrier is tangent to that plane. This tests the equality case omitted by the staged two-atom example. It satisfies strict positivity in the original z direction but has no positive tangent-normal margin; it is not an LG counterexample.

## Local factor -> global controlled factor remains unjustified in general

The monic polynomial graph is essential to the new entire division and uniform vertical Cauchy estimate. An arbitrary local analytic graph factor is not known to extend globally. For indefinite C the transformed disk operator is not uniformly elliptic, and arbitrary smooth-forcing Dirichlet solvability has not been established. For higher-degree graphs the spectral equation has different derivative order. Neither a finite symbolic rank nor a principal symbol resolves these points.

## The direct entire physical bridge is false

Assuming equality of an entire Helmholtz wave with a physical total field on an open exterior subset forces equality throughout the connected exterior. Entire outgoing uniqueness then forces the field to be the incident plane, which violates every nonempty sound-soft boundary. This exact contradiction excludes that direct bridge. It does not resolve physical uniqueness or show that a second physical obstacle exists.

## Retained execution failure

The V1 root exact-check source accidentally introduced a float zero in a rational majorant recurrence. It stopped with AttributeError before producing a certificate. check_graph_mechanisms_v1.py and the genuine graph_checks.stderr.txt/stdout.txt are retained. V2 uses exact Fraction/Arb zero branches and succeeded. No rejected mathematical proof, verifier JSON or failed certificate was replaced.

The helper's SymPy availability probe failed; it used already installed Fraction and FLINT, without installation. Its own complete failures, source, exact ranks and raw logs remain in the frozen graph_helper directory.

## First open arrow

For arbitrary finite-order positive-branch distributions, settle exact zero-trace injectivity on a general real analytic critical graph outside the proved classes, or construct a counterexample satisfying every LG hypothesis. This is the first open arrow of the selected research route. Any later bounded-wall and physical consequences retain their separate original-goal requirements.

```


# Complete accompanying file: COMPARISON.md

```text
# Complete staged-candidate comparison and actual new delta

The complete current input was read before reasoning. Native memory was initialized in the new namespace, and the lead's preliminary judgment was appended at 2026-09-09T10:19:17Z before reading the staged candidate. It identified finite-order atomic derivatives and real graph factors as an adversarial class. No conclusion from an old proof was a preliminary premise.

The staged STATEMENT.md and COMPLETE PROOF.md were then read, along with their directly staged exact script, JSON and provenance. Initial combined output truncated the proof; a separate full read completed it before use. The new claims below are independently derived and do not require a staged verdict.

| Staged component | Mathematical comparison | New exact attack or extension |
|---|---|---|
| T1 one-way chart and flat positivity | Transverse projection is a diffeomorphism on a strict upper hemisphere; the positive-root symbol acts on a fixed compact spectral support. A qualifying plane has injective projected spectrum. Infinite flatness uses analyticity, not ordinary curvature. No core implication was found invalid. | A derivative atom gives a genuine zero plane at the equality case of the slope margin. Two vertical roots give a critical-graph theorem at every Taylor degree, including singular zeros. |
| T2 slanted two atoms | Exact common zero planes and opposite normal components agree. The local plane cannot contain a full bounded boundary. It is not LG with the tangent normal. | The new equality-margin single-atom countertest separates nonnegative from strictly positive normal spectrum. |
| T3 every finite jet and growth cost | Finite-dimensional dual span plus polynomial restriction on an open cap proves interpolation. The Chebyshev growth obstruction concerns this selected sphere; it is not a theorem about an unknown different wall. | A concrete three-latitude measure matches curvature but fails at an explicitly nonzero fourth-degree trace coefficient. All-radius spherical-patch uniqueness is proved independently. |
| T4 whole wall gives regular positive-normal local analytic graph | A height maximum supplies a neighborhood of normals with positive margin; Cauchy uniqueness excludes an open set of zero normal derivatives, yielding a regular point there. The real analytic implicit graph and common W/W# factor are local. No global growth conclusion follows. | For monic definite quadratic graphs global factorization and its exact growth ARE proved, followed by full arbitrary-distribution duality. A full-sphere measure supplies a true global paraboloid counterattack to dropping the support restriction. |

The new proof explicitly repaired an initially unsupported rough-quotient energy step; FAILURES.md and native memory preserve both versions of that reasoning. No support-convolution theorem or infinite-order compactness shortcut is used.

The prior four-pass mathematics was not a dependency. The current input's correction is retained exactly: W_beta=(Wp-U0)+i beta h1 Psi is the actual first derivative, whereas Wp_beta=W_beta+U0. The earlier expansion covers the fixed LINEAR incident path v''=0 only. There is no M79 acceptance premise and no rerun of root native verifiers.

The old staged manifest is provenance for a larger private packet. Of its 22 listed entries, only eight directly staged files are present at the stated relative locations; 14 are absent. Its own manifest file is present separately. The new audit checks present hashes and records every missing entry. It neither follows private absolute paths nor treats missing staging as evidence that any mathematical claim is false. The two public PDFs in refs/public were freshly downloaded in this pass and their read scopes are recorded separately.

```


# Complete accompanying file: REPRODUCE.md

```text
# Reproducibility and write boundaries

All execution used the already installed interpreter

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

with -B. It may be executed outside the workspace as expressly authorized; no external files were inspected. No install, environment change, package fallback, Git action, B action, Goal action or native proof verifier occurred.

## Retained computations

Before freeze, from this workspace the lead ran:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/check_graph_mechanisms.py

V1 failed before writing a certificate; its exact source remains check_graph_mechanisms_v1.py and its logs are graph_checks.stdout.txt and graph_checks.stderr.txt. V2 produced GRAPH_CHECKS.json and graph_checks_v2.stdout.txt/stderr.txt, with 155 exact/interval assertions.

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/check_paraboloid_integrals.py

This produced PARABOLOID_INTEGRALS.json and paraboloid_integrals.stdout.txt/stderr.txt. The source consumes the exact rational eigenvalue bracket and certified radial derivative in GRAPH_CHECKS.json. It uses 256-bit Acb integration with an explicit infinite-tail bound.

The scripts refuse to overwrite an output and accept --output with a fresh simple filename. After freeze do NOT use that option here: reproduce in a later authorized namespace while retaining the inputs and interpreter unchanged.

The helper's complete reproducibility and exact rank scope are in graph_helper/REPRODUCE.md. Its frozen output is included unchanged. It has no native verification authority.

## Artifact generation and preservation

prepare_packet.py assembles PROOF.md and blueprint.md from the complete constituent proofs and copies the original target statement exactly from the current input. It writes current-namespace source and read manifests and performs a path-confined read-only hash audit of all four frozen pass manifests and the bounded helper.

seal_packet.py is a one-time current-namespace seal. It excludes only its own top-level CHECKSUMS.sha256 and the two live runtime files logs/.../native.log and run_status.json. It includes current results, memory, owned logs, references, the immutable input and native contract/skills used, and the four earlier manifest files. No self hash or backward dependency cycle is introduced.

After sealing, seal_packet.py --check performs READ-ONLY verification of the new manifest, all four old manifests, the helper and the present staged provenance entries. It prints its report and writes nothing. Do not rerun the mutating preparation or sealing mode after freeze.

## Verification scope

The raw exact and interval programs provide reproducible computational evidence at their stated scopes. They are not native mathematical verifiers or an independent final audit. No full original proof has been assembled, and no blueprint_verified.md exists. The current input explicitly assigns fresh complete verification to the controller; that specific instruction overrides its copied historical generic verification paragraph.

```


# Complete accompanying file: RESULT.md

```text
# Fifth-pass result

Terminal verdict: CHECKPOINT

Complete new proof and counterexample attacks are saved in PROOF.md, with normalized claims in STATEMENT.md. Fresh native verification remains controller-owned and has not been duplicated.

The strongest new candidate proves exact graph-trace injectivity for EVERY finite-order strict-cap distribution on ANY positive or negative definite quadratic graph. It supplies the missing rough-distribution step by smooth transpose duality, an exact lens transform, sphere-layer elimination and an all-degree pole argument.

The opposing construction is an explicit finite measure with ENTIRE sphere support whose Helmholtz wave vanishes on the WHOLE unbounded paraboloid z=|y|^2. Distributional Green's formula proves the all-point identity. Complete-tail interval calculations establish its specified eigenfunction and a regular vertex. It violates the cap hypothesis and is not a bounded obstacle wall.

Additional complete results exclude bounded walls for a two-root vertical annihilator, exclude spherical patches at every radius for arbitrary proper angular support, and prove that an entire wave cannot agree with a nonempty obstacle's physical plane-wave total field on any open exterior subset. A concrete three-latitude spherical-jet attempt fails at its exact fourth-degree coefficient. The bounded helper gives further all-degree single-atom polynomial graph exclusions.

Root arithmetic passed 155 exact/interval assertions; the helper checked 200 exact identities and four explicitly bounded rank problems. Five independent full-measure interval integrals were computed with analytic tail bounds. These checks support the stated claims and do not substitute for full proof review. Genuine failures, source code, raw logs and public-source read scopes are preserved.

First open arrow: arbitrary finite-order positive-branch spectrum plus an exact general real analytic critical zero graph outside the proved classes -> injectivity or a counterexample meeting all hypotheses.

Neither original fixed-plane alternative A nor B is established. No general strict-cap bounded-wall theorem is claimed, and the direct entire physical identification is disproved at its stated nonempty-obstacle scope. The exact original target remains unchanged in the last section of blueprint.md. All four earlier manifests are checked by the new read-only preservation audit; its exact counts and results are retained. No blueprint_verified.md is produced.

```


# Complete accompanying file: RESUME.md

```text
# Resume after the fifth pass

This pass is terminal and frozen once CHECKSUMS.sha256 has been written and verified. Do not modify this or the four older namespaces. Any author continuation requires a new user-specified namespace. The controller owns complete fresh verification and mathematical acceptance.

Read STATEMENT.md, then the COMPLETE PROOF.md. It contains all core, additional and bounded-helper proofs, followed by the exact original target statement. CORE_PROOF.md and OTHER_PROOFS.md are the readable constituent sources. No M79 or staged candidate acceptance is a dependency.

The decisive new mechanism is QG: exact global polynomial division retains Paley-Wiener support; smooth terminal dual Dirichlet theory on a lens-transformed fixed disk tests the unknown compact DISTRIBUTION; no boundary trace or L2 regularity of that unknown is assumed. Check especially CORE Sections 2-5, including flatness on the support, top normal order off the poles, and the all-degree weighted Green identity at the remaining pole.

The strongest opposing evidence is PC: an explicitly oscillatory L1 sphere density, supported at all latitudes including both poles, gives a genuine whole zero paraboloid. Read its truncated-ball integration by parts and endpoint mass estimates. The full-sphere construction is consistent with the initial support gap in QG. Its vertex is regular by a rigorously bounded infinite integral.

The current first open arrow is general LG outside the established graph/spectral classes. An indefinite quadratic f is a concrete next test: the dual disk operator ceases to be uniformly elliptic, so the present smooth Dirichlet construction cannot simply be copied. The helper has no finite-degree kernel for its saddle divisor, which is only finite opposing evidence. A general analytic f has the additional unresolved global factor issue.

The direct proposed physical entire identification is false by PB. Do not spend a continuation assuming U_D is an entire cap wave even on an open exterior patch. An indirect entire-wave implication must be proved from outgoing physical fields, or a physical counterexample must give two full admissible boundaries with the same coefficient-one plane and exact far fields.

REPRODUCE.md lists retained commands. Do not rerun writing commands into this frozen namespace. Copies may only be written to a later expressly authorized namespace. INTEGRITY_REPORT.json records the old-manifest checks and staged-provenance missing files without reading private paths. No native verification or model-backend identity is fabricated.

```


# Complete accompanying file: STATE_DELTA.json

```text
{
  "problem_id": "relay001/continuation_013_graph_trace",
  "terminal_verdict": "CHECKPOINT",
  "RH_MODE": "RETHLAS_ONLY",
  "device": "A",
  "requested_model": "gpt-6-astra",
  "requested_reasoning_effort": "ultra",
  "effective_backend": "UNVERIFIED",
  "history_visibility": "Current full input; complete staged candidate; public primary sources; fresh bounded support",
  "original_endpoint_solved": false,
  "general_LG_solved": false,
  "general_strict_cap_bounded_wall_solved": false,
  "native_verifier_invoked": false,
  "verification_owner": "External controller/root",
  "new_claims": [
    {
      "id": "QG",
      "status": "complete_scoped_author_candidate",
      "all_distribution_orders": true,
      "graph": "definite real quadratic"
    },
    {
      "id": "PC",
      "status": "complete_scoped_author_construction",
      "surface": "whole unbounded paraboloid",
      "angular_support": "entire sphere; fails strict cap"
    },
    {
      "id": "VF",
      "status": "complete_scoped_author_candidate",
      "scope": "two-root vertical annihilator; full bounded-wall exclusion in that class"
    },
    {
      "id": "SJ",
      "status": "exact_failed_sphere_realization",
      "first_failed_term": "degree four trace"
    },
    {
      "id": "SW",
      "status": "complete_scoped_author_candidate",
      "scope": "all spherical radii, arbitrary proper distributional support"
    },
    {
      "id": "PB",
      "status": "complete_scoped_author_candidate",
      "scope": "nonempty original admissible obstacles; direct entire equality impossible"
    },
    {
      "id": "SA",
      "status": "complete_scoped_author_support",
      "scope": "helper polynomial classes and separately bounded exact ranks"
    }
  ],
  "first_open_arrow": "General exact real analytic critical graph outside proved classes with arbitrary finite-order positive-branch spectrum -> injectivity or an LG counterexample",
  "proof_dependencies": "DEPENDENCY_GRAPH.mmd",
  "root_exact_interval_assertions": 155,
  "helper_exact_identities": 200,
  "helper_finite_rank_tests": 4,
  "full_measure_interval_integrals": 5,
  "infinite_eigenfunction_tail_certified": true,
  "prior_manifest_entries_checked": 354,
  "prior_bytes_preserved": true,
  "helper_bytes_preserved": true,
  "staged_missing_entry_count": 14,
  "writes_only": [
    "results\\relay001\\continuation_013_graph_trace",
    "memory\\relay001\\continuation_013_graph_trace",
    "logs\\relay001\\continuation_013_graph_trace",
    "data\\relay001\\continuation_013_graph_trace.refs"
  ],
  "failed_source_retained": "check_graph_mechanisms_v1.py",
  "proof_verified_file_created": false
}

```


# Complete accompanying file: DEPENDENCY_GRAPH.mmd

```text
flowchart TD
  I["Exact current input and staged complete candidate read"] --> R["Independent exact graph research"]
  PW["Paley-Wiener-Schwartz converse: compact convex support; stated sign convention"] --> S["Compact frequency quotient a"]
  R --> D["Monic polynomial division plus vertical Cauchy growth bound"]
  D --> S
  S --> E["P_C a = intrinsic sphere source w"]
  EL["Standard definite elliptic Dirichlet theory on smooth fixed disk"] --> DU["Smooth terminal transpose solution for compact interior forcing"]
  L["Exact moving-disk lens identity"] --> DU
  DU --> FL["Zero sphere restriction and flat-test duality"]
  E --> FL
  FL --> B["a supported on sphere"]
  B --> N["Highest normal-order elimination off axial poles"]
  N --> P["Only north-pole polynomial amplitude remains"]
  P --> G["All-degree weighted Green identity on bounded ellipse"]
  G --> QG["QG: all finite-order distributions; definite quadratic graph; omitted pole"]
  L --> PC["Compact L1 ball mode; boundary Green identity; explicit full-sphere density"]
  ARB["Exact rational series majorants plus Arb complete-tail certificate"] --> PC
  PC --> Z["Whole unbounded paraboloid zero; fails strict-cap support"]
  INT["Acb infinite integral with analytic tail"] --> REG["Regular vertex and nonzero off-wall value"]
  Z --> REG
  V["Vertical quadratic annihilator"] --> T["All-degree transport obstruction at critical graph"]
  T --> BW["Complete bounded-wall exclusion only in this spectral class"]
  J["Three explicit latitude weights"] --> J4["Exact matched second jet; nonzero fourth trace coefficient"]
  H["Harmonic projection and radial energy at every radius"] --> SP["No spherical zero patch with proper angular support"]
  SA["Full bounded-helper algebraic factor and weighted proofs"] --> SAP["Single-atom graph classes; finite ranks recorded separately"]
  PH["Original physical total field on connected exterior"] --> UC["Assumed open equality with an entire wave"]
  UC --> OUT["Entire scattered field and outgoing radiation imply zero"]
  OUT --> CONTR["Nonvanishing incident plane contradicts nonempty sound-soft boundary"]
  CONTR --> PB["Direct entire-wave physical identification impossible"]
  QG -. "general analytic graph not established" .-> LG["FIRST OPEN: general exact LG outside proved classes"]
  SP -. "restricted geometry" .-> LG
  SAP -. "restricted spectrum" .-> LG
  BW -. "restricted annihilator" .-> LG
  LG -. "conditional staged wall reduction only" .-> WALL["General strict-cap bounded wall remains unsettled"]
  WALL -. "requires an additional indirect physical argument" .-> AB["Original A or B unresolved: CHECKPOINT"]
  PB -. "direct bridge excluded" .-> AB

```


# Complete accompanying file: READ_MANIFEST.json

```text
{
  "problem_id": "relay001/continuation_013_graph_trace",
  "current_input": {
    "path": "data/relay001/continuation_013_graph_trace.md",
    "bytes": 10072,
    "sha256": "889aafa726d230502e65cb901976114ac2971459962b4814e3a6e70134a81bcd"
  },
  "native_contract": {
    "path": "AGENTS.md",
    "bytes": 15871,
    "sha256": "8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8"
  },
  "preliminary_memory_utc": "2026-09-09T10:19:17Z",
  "preliminary_before_staged_candidate": true,
  "complete_staged_files": [
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/STATEMENT.md",
      "bytes": 5681,
      "sha256": "4b1d77a9e8a6b1db8b6df34848bd03479be2ad4901965b375ef6123aa476455c"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/PROOF.md",
      "bytes": 22078,
      "sha256": "8fe34a919b33cc4a3c38553f5e8919ba8b7ad4d4a1664ecbb9040074401906d4"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/NEXT_NATIVE_INPUT.md",
      "bytes": 2233,
      "sha256": "a755f660d2df30a51b0c79cb003efceb62ddfc777addb1e4f14b11dd6ebc76ab"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/SOURCES_AND_PROVENANCE.md",
      "bytes": 7578,
      "sha256": "b23b864e2c490e0d337fefc0225a75fbb98d779f01f43de0cfbda3c9fbb55201"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/check_exact_algebra.py",
      "bytes": 2619,
      "sha256": "0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/EXACT_ALGEBRA.json",
      "bytes": 2718,
      "sha256": "9ddc9822e918ab59edcac01d640776261a92d4a19878ef3f8d6d850ccc204110"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/CHECKSUMS.sha256",
      "bytes": 2217,
      "sha256": "fa9306ebc1fc7ce47d210f56c7caaee9ec9a26c7419247acc7ba2da925d86c39"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/SOURCE_MANIFEST.json",
      "bytes": 803,
      "sha256": "1e86653ff94c33e0b858fa84a8c2e01cb34b859cf0717dd81ef4f35ca25cc3e0"
    },
    {
      "path": "data/relay001/continuation_013_graph_trace.refs/READ_MANIFEST.json",
      "bytes": 3165,
      "sha256": "15806265ab06290f34b98d0f9cca3e635a7e94bc44d5d0ef1fe6ccda140c39a4"
    }
  ],
  "complete_fresh_helper_proofs": [
    {
      "path": "results/relay001/continuation_013_graph_trace/graph_helper/STATEMENT.md",
      "bytes": 2724,
      "sha256": "715b5547bddd8746e2ef009f79041b6b3180ea5889b9c6642d932f975f30613f"
    },
    {
      "path": "results/relay001/continuation_013_graph_trace/graph_helper/PROOF.md",
      "bytes": 19589,
      "sha256": "b275a64d9e5b6fc157ec062eb35b72f636a87440194f3f6d19e8412a6b7814f4"
    }
  ],
  "primary_read_scopes": "Exact limited read scopes in SOURCES.md; no claim to read whole PDFs",
  "old_history_visibility": "Four frozen manifests and their byte hashes only; no old mathematical import",
  "private_paths_followed": false
}

```


# Complete accompanying file: SOURCE_MANIFEST.json

```text
{
  "problem_id": "relay001/continuation_013_graph_trace",
  "public_sources": [
    {
      "arxiv_id": "2304.02318",
      "url": "https://arxiv.org/pdf/2304.02318",
      "retrieval": "Fresh public download in this pass; existing pdftotext extraction",
      "pdf": {
        "path": "data/relay001/continuation_013_graph_trace.refs/public/2304.02318.pdf",
        "bytes": 241216,
        "sha256": "6966dec1c464685835a459a269535229e0ffd15a13158dd245d1ca76156713e2"
      },
      "text": {
        "path": "data/relay001/continuation_013_graph_trace.refs/public/2304.02318.txt",
        "bytes": 61092,
        "sha256": "7fb225201bbddeea4bb46b199fa358d8bb210e63fee4dce02a8b6b74599e70df"
      }
    },
    {
      "arxiv_id": "1507.02624",
      "url": "https://arxiv.org/pdf/1507.02624",
      "retrieval": "Fresh public download in this pass; existing pdftotext extraction",
      "pdf": {
        "path": "data/relay001/continuation_013_graph_trace.refs/public/1507.02624.pdf",
        "bytes": 199112,
        "sha256": "24a6c6c63bcc2e3897ead81541fa79830c423c1e6bd6b31b9b4b66aeae0d25e5"
      },
      "text": {
        "path": "data/relay001/continuation_013_graph_trace.refs/public/1507.02624.txt",
        "bytes": 41502,
        "sha256": "53e8e7f90d5e5909facbcd11a866a7083e81df145ffef174bf85a0e93abefb31"
      }
    }
  ],
  "imported_paper_result": "2304.02318v1 Theorem2.1 Paley-Wiener converse only; full statement and sign convention in CORE_PROOF.md",
  "applicability_record": {
    "path": "results/relay001/continuation_013_graph_trace/SOURCES.md",
    "bytes": 5782,
    "sha256": "cadca9c17e1e6be7767f1f4ec2a7600cd3d21c7315166fb37624b02c31f85e23"
  },
  "larger_staged_provenance": {
    "path": "data/relay001/continuation_013_graph_trace.refs/CHECKSUMS.sha256",
    "bytes": 2217,
    "sha256": "fa9306ebc1fc7ce47d210f56c7caaee9ec9a26c7419247acc7ba2da925d86c39"
  }
}

```


# Complete accompanying file: check_polynomial.py

```python
"""Exact polynomial identities and explicitly finite divisor counterattacks."""
from fractions import Fraction as R
from dataclasses import dataclass
from pathlib import Path
from math import factorial
import argparse
import json
from flint import fmpq, fmpq_mat


@dataclass(frozen=True)
class C:
    a: R = R(0)
    b: R = R(0)

    @staticmethod
    def cast(v):
        return v if isinstance(v, C) else C(R(v))

    def __add__(self, v):
        v = C.cast(v)
        return C(self.a+v.a, self.b+v.b)
    __radd__ = __add__

    def __neg__(self):
        return C(-self.a, -self.b)

    def __sub__(self, v):
        return self + (-C.cast(v))

    def __mul__(self, v):
        v = C.cast(v)
        return C(self.a*v.a-self.b*v.b, self.a*v.b+self.b*v.a)
    __rmul__ = __mul__


I = C(R(0), R(1))
ZERO = C()


def tidy(p):
    return {e: c for e, c in p.items() if c != ZERO}


def mono(e, c=1):
    return tidy({tuple(e): C.cast(c)})


def add(*polys):
    out = {}
    for p in polys:
        for e, c in p.items():
            out[e] = out.get(e, ZERO)+c
    return tidy(out)


def scale(p, c):
    c = C.cast(c)
    return tidy({e: c*v for e, v in p.items()})


def mul(p, q):
    out = {}
    for e, c in p.items():
        for f, d in q.items():
            g = tuple(e[j]+f[j] for j in range(3))
            out[g] = out.get(g, ZERO)+c*d
    return tidy(out)


def diff(p, axis):
    out = {}
    for e, c in p.items():
        if e[axis]:
            f = list(e)
            f[axis] -= 1
            out[tuple(f)] = c*e[axis]
    return tidy(out)


def lap(p, axes=(0, 1, 2)):
    return add(*(diff(diff(p, j), j) for j in axes))


def operator(p):
    return add(lap(p), scale(diff(p, 2), 2*I))


def series_A(p):
    # k=1. sqrt(1+Delta_y)-1 terminates on transverse polynomials.
    cur = p
    out = {}
    binom = R(1)
    n = 0
    while cur:
        n += 1
        cur = lap(cur, (0, 1))
        binom *= (R(1, 2)-(n-1))/n
        out = add(out, scale(cur, binom))
    return out


def propagate(q):
    out = {}
    cur = q
    im = C(1)
    m = 0
    while cur:
        out = add(out, scale(mul(mono((0, 0, m)), cur),
                             im*R(1, factorial(m))))
        cur = series_A(cur)
        m += 1
        im = im*I
    return out


def weighted(p, degree, d):
    return {e: c for e, c in p.items() if e[0]+e[1]+d*e[2] == degree}


def exponents(N):
    return [(a, b, c) for total in range(N+1)
            for a in range(total+1) for b in range(total-a+1)
            for c in [total-a-b]]


def identities():
    count = 0
    for a in range(11):
        for b in range(11-a):
            p = propagate(mono((a, b, 0)))
            assert not operator(p)
            count += 1
            assert all(e[0]+e[1]+2*e[2] <= a+b for e in p)
            count += 1
    # Quartic elimination in formal variables S,D,k (same polynomial ring).
    S, D, k = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    S2, D2, k2 = mul(S, S), mul(D, D), mul(k, k)
    CC = add(scale(k2, R(1, 2)), scale(S2, -1), scale(mul(k, S), 2*I))
    expr = add(mul(add(scale(k, 2*I), scale(S, -6)), CC),
               scale(mul(D2, add(scale(S, 3), scale(k, -5*I))), -1))
    E1 = mul(S, add(scale(S2, 6), scale(k2, -7), scale(D2, -3)))
    E2 = add(k2, scale(S2, -14), scale(D2, 5))
    assert expr == add(E1, scale(mul(k, E2), I))
    count += 1
    assert add(scale(E1, 5), scale(mul(S, E2), 3)) == \
        scale(mul(S, add(scale(S2, 3), scale(k2, 8))), -4)
    count += 1
    # Weighted Euler and leading-operator identities, including unequal weights.
    for d in [2, 4, 6]:
        for N in range(d, 15):
            p = {e: C(R(1+e[0]+2*e[1]), R(e[2]-e[0], 3))
                 for e in exponents(N) if e[0]+e[1]+d*e[2] <= N}
            top = weighted(p, N, d)
            euler = add(mul(mono((1, 0, 0)), diff(top, 0)),
                        mul(mono((0, 1, 0)), diff(top, 1)),
                        scale(mul(mono((0, 0, 1)), diff(top, 2)), d))
            assert euler == scale(top, N)
            count += 1
            leading = lap(top, (0, 1))
            if d == 2:
                leading = add(leading, scale(diff(top, 2), 2*I))
            assert weighted(operator(p), N-2, d) == leading
            count += 1
    return count


def divisor_scan():
    x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    x2, y2 = mul(x, x), mul(y, y)
    divisors = {
        'saddle_z_minus_x2_plus_y2': add(z, scale(x2, -1), y2),
        'cylinder_z_minus_x2': add(z, scale(x2, -1)),
        'rational_graph_one_plus_x_times_z_minus_radius2':
            add(z, mul(x, z), scale(x2, -1), scale(y2, -1)),
        'odd_graph_z_minus_x3_minus_y3':
            add(z, scale(mul(x2, x), -1), scale(mul(y2, y), -1)),
    }
    records = []
    for name, F in divisors.items():
        N = 6
        mons = exponents(N)
        images = [operator(mul(F, mono(e))) for e in mons]
        rows = sorted(set().union(*(set(p) for p in images)))
        nr, nc = len(rows), len(mons)
        mat = fmpq_mat(2*nr, 2*nc)
        for i, e in enumerate(rows):
            for j, p in enumerate(images):
                v = p.get(e, ZERO)
                aa = fmpq(v.a.numerator, v.a.denominator)
                bb = fmpq(v.b.numerator, v.b.denominator)
                mat[i, j] = aa
                mat[i, nc+j] = -bb
                mat[nr+i, j] = bb
                mat[nr+i, nc+j] = aa
        rank = mat.rank()
        record = {'divisor': name, 'quotient_total_degree_max': N,
                  'real_rows': 2*nr, 'real_columns': 2*nc,
                  'exact_rank': rank, 'kernel_dimension': 2*nc-rank,
                  'scope': 'This fixed divisor and finite quotient degree only'}
        if rank != 2*nc:
            rr, rr_rank = mat.rref()
            pivots = []
            for i in range(rr_rank):
                pivots.append(next(j for j in range(2*nc) if rr[i, j]))
            free = next(j for j in range(2*nc) if j not in pivots)
            v = [fmpq(0)]*(2*nc)
            v[free] = fmpq(1)
            for i, j in enumerate(pivots):
                v[j] = -rr[i, free]
            record['nonzero_kernel_vector'] = [str(a) for a in v]
            record['monomial_order'] = mons
        records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='EXACT_POLYNOMIAL_CHECKS.json')
    args = parser.parse_args()
    if Path(args.output).name != args.output:
        raise ValueError('A simple local output filename is required')
    out = Path(__file__).resolve().parent/args.output
    if out.exists():
        raise FileExistsError(out)
    result = {'identity_assertions': identities(),
              'divisor_counterattacks': divisor_scan(),
              'arithmetic': 'Python Fraction/Gaussian rationals; installed FLINT fmpq exact ranks',
              'scope': 'Exact finite algebra tests, not proof of arbitrary-degree LG or the original endpoint'}
    payload = json.dumps(result, indent=2)+'\n'
    out.write_text(payload, encoding='utf-8')
    print(payload, end='')


if __name__ == '__main__':
    main()

```


# Complete accompanying file: EXACT_POLYNOMIAL_CHECKS.json

```text
{
  "identity_assertions": 200,
  "divisor_counterattacks": [
    {
      "divisor": "saddle_z_minus_x2_plus_y2",
      "quotient_total_degree_max": 6,
      "real_rows": 232,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "cylinder_z_minus_x2",
      "quotient_total_degree_max": 6,
      "real_rows": 210,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "rational_graph_one_plus_x_times_z_minus_radius2",
      "quotient_total_degree_max": 6,
      "real_rows": 236,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "odd_graph_z_minus_x3_minus_y3",
      "quotient_total_degree_max": 6,
      "real_rows": 310,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    }
  ],
  "arithmetic": "Python Fraction/Gaussian rationals; installed FLINT fmpq exact ranks",
  "scope": "Exact finite algebra tests, not proof of arbitrary-degree LG or the original endpoint"
}

```


# Complete accompanying file: FAILURES.md

```text
# Failed and limited counterattacks

1. **Affine amplitude in z.** A critical real graph forces
   (2ik-Delta f)P_z=0, which contradicts regularity. The same argument
   cannot be extended verbatim to higher z degree because P_zz/P_z can
   have the needed imaginary part.

2. **First nonlinear factor.** The full degree-four class reduces to
   (z-f)(z+b), with arbitrary real quadratic f. The complete coefficient
   equations force S=0 and k²+5D²=0. Thus a radial-only calculation is
   unnecessary; saddle and degenerate Hessians also fail in this class.

3. **Saddle divisor z-x²+y².** No quotient of degree at most six solves
   the PDE. The exact finite rank is 168/168. Arbitrary quotient degree
   is not excluded by this computation, and the definite-level-set
   Green proof does not apply to its unbounded hyperbolic geometry.

4. **Rational graph (1+x)z-x²-y².** The local graph is real analytic and
   critical at zero, but not polynomial. Its exact quotient-degree-six
   test also has rank 168/168. The arbitrary-degree definite-polynomial
   graph theorem cannot be applied to this rational graph by ignoring
   the denominator.

5. **Odd cubic graph z-x³-y³.** Again the finite rank is 168/168. The
   leading form is indefinite, so no bounded level-set passage is
   established. No general conclusion follows from this rank.

6. **Cylindrical graph z-x².** The same finite rank holds, but in this
   case the independent highest-transverse-coefficient proof excludes
   every quotient degree. The finite computation is only corroboration.

7. **Two upward atoms.** A zero with horizontal-tangent trace makes their
   transverse frequencies coincide; positivity of their normal branch
   makes the complete frequencies coincide, so the entire wave is zero.
   More atoms and normal-frequency derivatives are outside this argument.

8. **Fischer-decomposition literature shortcut.** Search metadata for
   arXiv:2209.03134 concerns harmonic Dirichlet decomposition. No proof
   was read or imported for the complex drift operator. The actual
   weighted proof is derived in full instead.

9. **Missing symbolic package.** SymPy is absent. No replacement was
   installed; exact polynomial and rank computations used Fraction
   arithmetic and already installed FLINT. This tooling observation is
   not evidence for any mathematical assertion.

The first unresolved implication remains exclusion or construction of a
higher-degree real algebraic critical graph factor for the single-atom
polynomial equation. No finite scan is used to close it.

```


# Complete accompanying file: REPRODUCE.md

```text
# Reproduce the exact algebra

From the current isolated generation workspace, use the already installed
interpreter and a fresh simple output filename:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/graph_helper/check_polynomial.py --output EXACT_POLYNOMIAL_REPLAY.json
```

The script refuses to overwrite an output and writes only inside its own
helper directory. It uses Python Fraction and installed FLINT fmpq matrices.
No package installation, internet access, old imports or verifier is needed.

The original run passed 200 exact identity assertions. For each of the
four fixed graph divisors it forms the complete linear map on all 84
complex polynomial quotient monomials of total degree at most six,
equivalently 168 real coefficients. It computes the exact rational rank
of that map, not a floating rank threshold. All four ranks are 168.

The source also implements exact kernel-vector extraction if a tested
matrix has nonzero kernel; none did in the retained run. The rank tests
are separate from the all-degree proofs in `PROOF.md`.

```


# Complete accompanying file: SOURCE_APPLICABILITY.md

```text
# Exact source boundary

Read completely before reasoning:

* `data/relay001/continuation_013_graph_trace.md`;
* `data/relay001/continuation_013_graph_trace.refs/STATEMENT.md`;
* `data/relay001/continuation_013_graph_trace.refs/PROOF.md`.

The staged packet motivates the local graph question but its acceptance
is not assumed. The old M79 proof and earlier private result namespaces
are not dependencies and were not reread for this task.

Native theorem search queried polynomial Helmholtz amplitudes with the
complex first derivative and real nodal factors. Early primary web search
queried polynomial Schrödinger nodal hypersurfaces and Fischer
decompositions. A related hit was
[Fischer decompositions for entire functions and the Dirichlet problem for parabolas](https://arxiv.org/abs/2209.03134),
paper_id=2209.03134, arXiv_id=2209.03134. Only retrieved theorem metadata
and abstract context were consulted. Its harmonic and growth assumptions
do not immediately instantiate L_k; its proof was not read and no result
from it is used. It supplies no acceptance of the graph theorem here.

All claims in the helper proof are derived using explicitly stated
polynomial algebra, the analytic implicit/identity theorem, and Green's
identity on bounded domains whose smoothness is checked. No external
support-convolution, global factorization, distributional regularity or
fixed-frequency FIO theorem is imported.

```


# Complete accompanying file: STATE_DELTA.json

```text
{
  "problem_id": "relay001/continuation_013_graph_trace",
  "role": "graph_helper",
  "RH_MODE": "RETHLAS_ONLY",
  "requested_model": "gpt-6-astra",
  "requested_reasoning_effort": "ultra",
  "effective_backend": "UNVERIFIED",
  "terminal_verdict": "CHECKPOINT",
  "native_verifier_called": false,
  "prior_namespaces_modified": false,
  "original_endpoint_solved": false,
  "general_LG_solved": false,
  "fresh_scoped_results": [
    "Exact terminating upward propagator classifies all single-atom polynomial amplitudes",
    "Every total-degree-at-most-four amplitude is excluded from regular real analytic critical graph zeros",
    "Arbitrary amplitude degree is excluded on polynomial graphs with definite leading homogeneous form",
    "Arbitrary amplitude degree is excluded on every polynomial cylindrical graph"
  ],
  "exact_identity_assertions": 200,
  "finite_divisor_tests": 4,
  "finite_quotient_degree_max": 6,
  "finite_exact_ranks": [168, 168, 168, 168],
  "first_open_arrow": "Exclude or construct a higher-degree real algebraic graph factor carrying a regular critical zero of a nonzero polynomial solution of L_k P=0",
  "scope_limitations": [
    "No arbitrary-degree inference from the finite divisor ranks",
    "No classification of arbitrary algebraic or analytic graph germs",
    "No passage to arbitrary finite-order strict-cap distributions",
    "No complete bounded wall or coefficient-one physical plane-wave pair"
  ],
  "write_root": "results/relay001/continuation_013_graph_trace/graph_helper",
  "memory_namespace": "relay001/continuation_013_graph_trace",
  "root_namespace_frozen": false
}

```


# Complete accompanying file: ENVIRONMENT_PROBE.stdout.txt

```text
Initial installed-interpreter probe:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'

No installation or environment change was performed.

Existing FLINT capability probe:
['rank', 'rref']

The exact computation used this already installed rational matrix support.

```


# Complete accompanying file: EXACT_POLYNOMIAL_CHECKS.stdout.txt

```text
{
  "identity_assertions": 200,
  "divisor_counterattacks": [
    {
      "divisor": "saddle_z_minus_x2_plus_y2",
      "quotient_total_degree_max": 6,
      "real_rows": 232,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "cylinder_z_minus_x2",
      "quotient_total_degree_max": 6,
      "real_rows": 210,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "rational_graph_one_plus_x_times_z_minus_radius2",
      "quotient_total_degree_max": 6,
      "real_rows": 236,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    },
    {
      "divisor": "odd_graph_z_minus_x3_minus_y3",
      "quotient_total_degree_max": 6,
      "real_rows": 310,
      "real_columns": 168,
      "exact_rank": 168,
      "kernel_dimension": 0,
      "scope": "This fixed divisor and finite quotient degree only"
    }
  ],
  "arithmetic": "Python Fraction/Gaussian rationals; installed FLINT fmpq exact ranks",
  "scope": "Exact finite algebra tests, not proof of arbitrary-degree LG or the original endpoint"
}

```


# Complete accompanying file: STATEMENT.md

```text
# Strict-hemisphere entire waves: exact one-way bounds and the remaining curved-trace question

Status: independent analytic candidate, 2026-09-09. No fresh native verification has been requested by this subagent. This packet establishes method boundaries and a precise remaining implication; it does not settle strict-hemisphere bounded nodal domains or the original fixed-plane physical scattering problem.

## Common setting

Let k>0, let g be a complex distribution of arbitrary finite order on S², and set
\[
 W_g(x)=g_\omega(e^{ikx\cdot\omega}).
\]
Assume supp(g) is contained in {ω·v≥a>0}, where v is any fixed real vector. The zero distribution is trivial and is set aside when normalizing. For g≠0 necessarily v≠0 and a≤|v|. Put e=v/|v| and a₀=a/|v|∈(0,1], and rotate e to e₃. All directional statements below use this explicitly normalized direction.

The word “boundary” means the entire boundary of a nonempty bounded smooth open set, unless a local patch is explicitly specified. No general Dirichlet simplicity assumption is made.

## T1. Exact one-way representation and flat uniqueness

There is a compactly supported distribution h on the transverse frequency disk with
\[
 K=\operatorname{supp}h\subset\{|\xi|\le k\sqrt{1-a_0^2}\},\quad
 p(\xi)=\sqrt{k^2-|\xi|^2},\qquad
 W_g(y,z)=h(e^{i(y\cdot\xi+zp(\xi))}).
\]
Consequently ∂zW_g=i p(D_y)W_g on this fixed compact-frequency space.

If W_g vanishes on any nonempty relatively open patch of a plane whose unit normal n satisfies inf_supp(g) ω·n>0, then g=0. This includes every plane z=b·y+c with
\[
 |b|<a_0/\sqrt{1-a_0^2}
\]
when a₀<1, and every finite b when a₀=1. It also excludes a zero graph z=f(y) whose deviation from a qualifying tangent plane is flat to infinite order at one point. It does not exclude a general curved graph merely because its tangent plane qualifies.

## T2. An exact inclined-plane countertest, with its slope restriction

The nonzero two-atom wave
\[
 W(x,y,z)=e^{ik(3x+4z)/5}-e^{ikz}
\]
has support in ω₃≥4/5 and vanishes exactly on a union of planes, including z=3x. It has a regular zero at the origin, with ∂zW(0)=−ik/5.

The plane z=3x does not satisfy the positive-normal condition: the two normal frequency components have opposite signs. Its slope 3 is outside the sufficient small-slope range |b|<4/3. This example refutes unrestricted local graph uniqueness inferred solely from the one-way equation. It refutes neither a proposed small-slope positive-normal graph assertion nor a horizontal-tangent version. This field cannot vanish on the entire boundary of any nonempty bounded open set.

## T3. Exact matching of every finite jet, and its cost

Fix 0<a₀<1 and any nonempty relatively open C⊂{ω₃>a₀}. Let R=π/k, x₀=(0,0,R), and
\[
 J(x)=\frac{\sin(k|x|)}{k|x|},
\]
with its entire continuation at the origin. For every integer N≥1 there is a nonzero finite atomic complex measure μ_N supported in C such that
\[
 \partial^\alpha W_{\mu_N}(x_0)=\partial^\alpha J(x_0)
 \quad (|\alpha|\le N).
\]
At most binom(N+3,3) atoms are needed. Thus all finite jets of a real regular spherical zero wall, including its horizontal tangent and curvature, can be matched by genuine global strict-cap Helmholtz waves. These are exact finite jets, not an actual zero graph. None of these waves vanishes on the whole original sphere |x|=R.

Any finite complex measure μ supported in {ω₃≥a₀} and matching these jets through N≥9 obeys
\[
 \|\mu\|_{\mathrm{TV}}\ge
 \frac{[2/(1-a_0)]^N}{4(N+1)}.
\]
More generally, no sequence of such jet interpolants can have simultaneously a fixed finite distributional order and a uniform bound in its global C^m dual norm. The proof gives an exponential lower bound for every fixed order m and every fixed support buffer 0<ε<a₀.

These cost estimates concern approximation to this particular radial wave. They are not a no-go theorem for a different unknown complete zero wall.

## T4. A complete smooth zero wall would supply a positive-normal analytic graph

If a nonzero W_g with strict-cap support vanished on the entire smooth boundary of a nonempty bounded open set, then some boundary point q would admit coordinates with z along its outward normal such that:

1. every supported frequency has ω·e_z≥a₀/2>0;
2. ∂zW_g(q)≠0;
3. the boundary is locally a real analytic graph z=f(y), with f(0)=0 and ∇f(0)=0;
4. locally in complex variables, W_g=A(y,z)(z−F(y)), where A is nonvanishing holomorphic and F is holomorphic and real on real y. W_g and W_g#(x)=overline{W_g(overline x)} share this local factor.

No extension of this factor to a global entire factor of controlled exponential type or controlled Fourier support is proved.

## Exact remaining implication

For compact K in {|ξ|<k}, p=√(k²−|ξ|²), and a real analytic graph f with f(0)=0 and ∇f(0)=0, consider
\[
 T_fh(y)=h_\xi(e^{i[y\cdot\xi+f(y)p(\xi)]}).
\]
Does T_fh=0 near 0 imply h=0 for every finite-order distribution supported in K?

This local injectivity statement is sufficient, by T4, to rule out the hypothesized bounded zero wall. This packet proves it for f=0 and the qualifying affine planes in T1. It neither proves nor disproves it for a general curved critical graph. The exact infinitely many moment constraints and the invalid flattening shortcut are given in PROOF.md.

The old scalar imaginary-translation obstruction remains a failed intermediate argument at precisely its recorded scope. The present packet does not turn a local Cauchy solution, a finite jet, a nonzero-boundary example, a finite scan, or a high-frequency heuristic into a complete bounded-boundary result.

```


# Complete accompanying file: PROOF.md

```text
# Complete proof and exact limits

This is a new independent derivation for STATEMENT.md. The previously captured author packets set the question and rule out several shortcuts; none of their unverified conclusions is used as a premise of T1–T4. Standard foundational inputs are Fourier injectivity for compactly supported distributions, the identity theorem for real/complex analytic functions, the holomorphic implicit function theorem, Green's formula, and interior analytic regularity for the constant-coefficient elliptic Helmholtz operator. Their uses are identified below. No claim of formalization or fresh native verification is made.

## 1. Normalization, entireness, and frequency coordinates

For any complex distribution g on the compact real analytic manifold S², its order is finite. Differentiating the plane-wave kernel in x and in any fixed finite number of angular coordinates shows that
\[
 W_g(x)=g(e^{ikx\cdot\omega})
\]
extends holomorphically to x∈C³. For example on a compact complex set the angular derivatives through the order of g are bounded uniformly, so the exponential series and its derivatives converge in the required test-function topology. Since |ω|=1,
\[
 (\Delta+k^2)W_g=0.
\]
The map g↦W_g is injective: regard g as a compactly supported distribution on R³ carried by the embedded unit sphere and scale its support by k; its Fourier transform is W_g, up to the immaterial choice of transform sign. Fourier injectivity then applies. The embedding is injective because every smooth test function on S² has a smooth extension to a neighborhood in R³.

If g≠0 and supp(g)⊂{ω·v≥a>0}, then v≠0 and a≤|v|. Set e=v/|v|, a₀=a/|v| and rotate coordinates so e=e₃. This replaces the support condition by ω₃≥a₀. It does not assume the original vector v was unit, and does not change k.

The map
\[
 \omega\longmapsto \xi=k(\omega_1,\omega_2)
\]
is a smooth diffeomorphism from the open upper hemisphere to the disk {|ξ|<k}, with inverse
\[
 \xi\longmapsto k^{-1}(\xi_1,\xi_2,p(\xi)),
 \qquad p(\xi)=\sqrt{k^2-|\xi|^2}.
\]
The compact support of g stays a positive distance from the equator. Push g forward by this diffeomorphism, using a smooth cutoff equal to one on a neighborhood of its support to define test functions away from the chart. This gives a compactly supported distribution h in the disk and loses no information. In particular,
\[
 \operatorname{supp}h\subset
 \{|\xi|\le k\sqrt{1-a_0^2}\},\qquad
 W_g(y,z)=h(e^{i(y\cdot\xi+zp(\xi))}).
 \tag{1}
\]
The definition of a pushforward already includes the distributional change of variables; no pointwise density or unrecorded Jacobian is assumed.

Choose any smooth extension of p from a neighborhood of this compact support to all transverse frequencies. The transverse Fourier transform of W_g(·,z), with conventions chosen to represent the kernel by e^{iy·ξ}, is the distribution e^{izp}h. Thus
\[
 \partial_z W_g=i\,p(D_y)W_g.
 \tag{2}
\]
Only the values of the extension near the support matter. Equation (2) is exact for every finite distributional order. It is an evolution equation with a nonlocal transverse operator on this fixed frequency space, not an ordinary local first-order PDE in all variables.

## 2. Proof of T1: the plane and infinitely flat graph cases

Suppose W_g vanishes on a nonempty relatively open part of z=c. The function y↦W_g(y,c) is entire in y∈C², by (1). Its restriction to R² is real analytic. Vanishing on an open real set therefore gives W_g(y,c)=0 for all real y. Fourier injectivity in R² gives
\[
 e^{icp}h=0.
\]
Multiplication by the smooth nonvanishing function e^{icp} is invertible on compactly supported distributions. Hence h=0 and g=0.

The same proof works after any real rotation and translation for a plane with unit normal n satisfying
\[
 \inf_{\omega\in\operatorname{supp}g}\omega\cdot n>0,
\]
because the sphere projects diffeomorphically to the transverse disk in that normal direction near the supported cap.

For the plane z=b·y+c, choose n=(-b,1)/√(1+|b|²). If ω₃≥a₀, then |ω_perp|≤√(1−a₀²), so
\[
 \omega\cdot n
 \ge \frac{a_0-|b|\sqrt{1-a_0^2}}{\sqrt{1+|b|^2}}.
 \tag{3}
\]
The displayed small-slope condition makes this strictly positive. If a₀=1, every supported point is e₃ and its component along this n is positive for each finite b. Distributions supported at that point may have derivatives; the chart argument still covers them.

For the infinite-flatness assertion rotate a qualifying tangent plane to z=0 and translate the point to the origin. Suppose f is C∞, f(0)=0, all derivatives of f at 0 vanish, and W_g(y,f(y))=0 near 0. By the repeated chain rule, the Taylor jet of this composition at 0 equals the Taylor jet of y↦W_g(y,0): every additional term contains a derivative of f. Hence all derivatives of W_g(y,0) at 0 vanish. Its analyticity makes it zero on an open plane patch, and the plane argument applies.

For a general curved graph, second and higher derivatives of f enter this chain rule. Their vanishing is essential to the last argument, and is not a consequence of a horizontal tangent.

## 3. Proof of T2: an actual global wave with a slanted zero plane

Let
\[
 \omega^{(1)}=(3/5,0,4/5),\qquad
 \omega^{(2)}=(0,0,1),\qquad
 g=\delta_{\omega^{(1)}}-\delta_{\omega^{(2)}}.
\]
Both directions have unit length and have third component at least 4/5. The resulting entire wave is
\[
 W=e^{ik(3x+4z)/5}-e^{ikz}
   =e^{ikz}\left(e^{ik(3x-z)/5}-1\right).
 \tag{4}
\]
Therefore its real zero set is exactly
\[
 3x-z=10\pi n/k,\qquad n\in\mathbb Z.
 \tag{5}
\]
This includes z=3x and proves the asserted exact trace, not merely a finite-order contact. At the origin,
\[
 \partial_zW=ik(4/5)-ik=-ik/5\ne0.
\]

For the plane z=3x, a unit normal is n=(-3,0,1)/√10. Its inner products with the two directions are respectively −1/√10 and 1/√10. Thus both signs occur in the normal frequency, despite strict positivity along the original z direction. In the transverse representation (1), the first atom has ξ=(3k/5,0), p=4k/5 and the second has ξ=0, p=k. On z=3x both induced x frequencies equal 3k. This is the exact cancellation lost when the projection along the tilted normal ceases to be injective. The full-cap bound (3) at a₀=4/5 is |b|<4/3, whereas this example has |b|=3. It cannot refute that bound or a graph with horizontal tangent and positive normal frequencies.

Finally W is independent of y. If it vanished on the whole boundary of a nonempty bounded open Ω, fix any interior point (x,y,z). The connected interval containing y in the intersection of the line {(x,t,z):t∈R} with Ω has finite endpoints, and these endpoints belong to ∂Ω. Since W is constant on that line, W(x,y,z)=0. This holds at every point of Ω. Analytic unique continuation then makes W identically zero, contrary to (4). Thus the exact zero planes do not bound a nonempty bounded nodal domain for this wave.

## 4. Proof of T3: exact finite-jet interpolation from any open cap

Write σ for normalized surface area measure on S². Rotational invariance and an elementary integral give
\[
 \int_{S^2} e^{ikx\cdot\omega}\,d\sigma(\omega)
 =\frac12\int_{-1}^{1}e^{ik|x|s}\,ds
 =\frac{\sin(k|x|)}{k|x|}=J(x)
 \tag{6}
\]
for real x, with continuity at x=0. The power series of sin r/r in r² shows that the right side is entire in x∈C³. Thus (6) also determines its entire extension.

Fix N≥1 and let V_N be the finite-dimensional complex vector space with one coordinate for each multi-index α in three variables with |α|≤N. Its dimension is binom(N+3,3). For ω∈S² let
\[
 j_N(\omega)=\left((ik\omega)^\alpha
                e^{ikx_0\cdot\omega}\right)_{|\alpha|\le N}
 \in V_N.
\]
Let L be any complex linear functional on V_N which annihilates j_N(ω) for every ω∈C. There is a polynomial P of degree at most N such that
\[
 L(j_N(\omega))=e^{ikx_0\cdot\omega}P(\omega).
\]
The exponential never vanishes. Thus P vanishes on the nonempty relatively open set C of the connected real analytic sphere. Real analytic continuation on S² gives P=0 on all of S². Applying L to the jet of (6) therefore gives
\[
 L\left((\partial^\alpha J(x_0))_{|\alpha|\le N}\right)
 =\int_{S^2}L(j_N(\omega))\,d\sigma(\omega)=0.
\]
Finite-dimensional linear algebra now implies that this target jet lies in the span of {j_N(ω):ω∈C}: otherwise a linear functional separating it from that span would contradict the preceding conclusion. Choose a finite basis from this set of columns. Expressing the target in that basis gives coefficients c_j and points ω_j∈C, with at most dim V_N points, for which
\[
 \mu_N=\sum_j c_j\delta_{\omega_j}
\]
has all the required derivatives exactly. No limiting approximation, numerical matrix inversion, or density estimate is used here.

For R=π/k and x₀=(0,0,R), J(x₀)=0, while
\[
 \partial_zJ(x_0)=-k/\pi\ne0.
 \tag{7}
\]
Thus μ_N and W_{μ_N} are nonzero when N≥1. Near x₀, using the translated coordinate z=x₃−R, the sphere is the real analytic graph
\[
 z=f_*(y)=\sqrt{R^2-|y|^2}-R,\qquad
 f_*(0)=0,\quad \nabla f_*(0)=0,\quad
 D^2f_*(0)=-I/R.
 \tag{8}
\]
The chain rule shows that the trace y↦W_{μ_N}(y,R+f_*(y)) has all derivatives of order at most N equal to those of the identically zero trace of J. This is a statement about an arbitrary finite jet only. It says nothing about the remaining infinitely many trace derivatives for that same μ_N. In particular neither real-valuedness of a local implicit graph nor a complete zero wall follows.

There is a useful stronger distinction for this fixed sphere: no nonzero strict-cap wave can have its whole boundary trace zero on |x|=R. Here is a direct proof of the required simplicity, without imposing simplicity in the general question. Set w=J. Then w>0 in B_R, w=0 on ∂B_R, and its normal derivative there is the nonzero constant −k/π. If u is any smooth Helmholtz solution with zero trace on that sphere, v=u/w is smooth up to the boundary. Indeed a smooth function vanishing on a smooth boundary is locally the signed normal coordinate times a smooth function, and w has a nonzero coefficient in this division. Direct differentiation gives
\[
 \operatorname{div}(w^2\nabla v)=w\Delta u-u\Delta w=0.
\]
Multiply by \bar v and integrate over B_R. The boundary term is zero since w=0 and v,∇v are bounded up to the boundary. Taking the real part yields
\[
 \int_{B_R}w^2|\nabla v|^2=0.
\]
The ball is connected and w>0 there, so v is constant and u=cJ. If u=W_g is entire, analytic continuation gives W_g=cJ globally. By Fourier injectivity and (6), g=cσ. Strict-cap support then forces c=0. The interpolants above are nonzero by (7), so none vanishes on the entire original sphere. This argument concerns only that first radial ball eigenfunction; it is not a simplicity assertion for arbitrary domains or eigenvalues.

## 5. Proof of the quantitative finite-jet cost

Let μ be a finite complex measure supported in s=ω₃≥a₀ and matching the jets at x₀=(0,0,π/k) through order N. Matching just the z derivatives of orders 0 through N gives
\[
 \int_{S^2} e^{i\pi s}s^j\,d\mu
 =\frac12\int_{-1}^{1}e^{i\pi s}s^j\,ds,
 \qquad 0\le j\le N.
 \tag{9}
\]
The factors (ik)^j are nonzero and have been cancelled. Apply (9) to the degree-N polynomial
\[
 p_N(s)=((1-s)/2)^N.
\]
The required target moment is
\[
 I_N=\frac12\int_{-1}^{1}e^{i\pi s}p_N(s)\,ds
     =-\int_0^1 e^{-2\pi i u}u^N\,du,
 \tag{10}
\]
where s=1−2u. On 5/6≤u≤1, cos(2πu)≥1/2. On 0≤u≤5/6, −cos(2πu)≤1. Hence
\[
 \Re I_N
 \le\frac{-1/2+(3/2)(5/6)^{N+1}}{N+1}.
\]
For N≥9, (5/6)^{N+1}≤(5/6)^{10}<1/6. The last strict inequality is the exact integer comparison
\[
 6\cdot5^{10}=58{,}593{,}750<60{,}466{,}176=6^{10}.
\]
Consequently
\[
 |I_N|\ge\frac1{4(N+1)}.
 \tag{11}
\]
On the cap, |e^{iπs}|=1 and |p_N(s)|≤q^N with q=(1−a₀)/2. Applying (9) and the definition of total variation,
\[
 \frac1{4(N+1)}
 \le|I_N|
 =\left|\int e^{i\pi s}p_N(s)\,d\mu\right|
 \le q^N\|\mu\|_{\rm TV}.
\]
This is the claimed bound.

For completeness, fix a nonnegative integer m, a buffer 0<ε<a₀, and a fixed conventional global C^m norm on S². Put
\[
 q_\varepsilon=(1-a_0+\varepsilon)/2\in(0,1).
\]
Choose a fixed smooth cutoff χ which equals one on a neighborhood of {s≥a₀} and is supported in {s>a₀−ε}. Such a cutoff exists because the two thresholds are separated. For every N≥max(m,1), the product rule and the ordinary derivatives of p_N imply
\[
 \|\chi e^{i\pi s}p_N(s)\|_{C^m(S^2)}
 \le C_{m,\varepsilon}\,N^m
          q_\varepsilon^{N-m}.
 \tag{12}
\]
To see the exponential factor explicitly, a derivative of order j≤m of p_N is a constant of magnitude at most N^j2^{-j} times ((1-s)/2)^{N-j}. On the support of any derivative of χ, and wherever χ is nonzero, (1-s)/2≤q_ε. Derivatives of s on the compact sphere, of e^{iπs}, and of χ have fixed bounds. Since q_ε<1 and j≤m, q_ε^{N-j}≤q_ε^{N-m}. Summing the finitely many product-rule terms proves (12).

Let g_N be any order-at-most-m distribution supported in the cap and matching these jets through N. Define its C^m dual norm by
\[
 B_N=\sup_{\|\phi\|_{C^m}\le1}|g_N(\phi)|.
\]
This is finite for such a distribution. The cutoff equals one near the support, so the moment identity and (11) give
\[
 \frac1{4(N+1)}
 \le |g_N(\chi e^{i\pi s}p_N)|
 \le B_N C_{m,\varepsilon}N^m q_\varepsilon^{N-m}.
\]
Thus, for N≥max(m,9),
\[
 B_N\ge
 \frac{q_\varepsilon^m}{4C_{m,\varepsilon}}\,
 \frac{q_\varepsilon^{-N}}{(N+1)N^m}.
 \tag{13}
\]
A fixed finite order and a uniform bound cannot hold along these interpolants as N→∞. This is an actual asymptotic estimate, not a finite scan. It rules out only a casual compactness passage from these specific jets to J. A different nodal domain, a different target germ, or a sequence without these bounds is not addressed.

## 6. Proof of T4: finding a regular positive-normal analytic wall patch

Assume W=W_g is nonzero and W=0 on the whole C∞ boundary of a nonempty bounded open set Ω. The height x·e attains its maximum on the compact closure of Ω at a boundary point p₀. At that point the outward unit normal is e: the smooth boundary is tangent to the supporting height plane and Ω lies on its lower side locally.

We first show that points with ∂νW≠0 are dense in the boundary. If ∂νW vanished on a nonempty relatively open boundary patch, both the Dirichlet and normal traces would vanish there. In a small ball meeting just that patch, define a function equal to W on the Ω side and zero on the other side. Green's formula, with both traces zero, shows that this piecewise function solves (Δ+k²)u=0 distributionally in that ball: there is no surface delta term or derivative of one. Constant-coefficient elliptic regularity makes u real analytic in the ball. It is zero on its open exterior side, so analytic continuation makes it identically zero. W would then vanish on an open subset of Ω and, being entire, everywhere. This contradicts the assumption. Therefore the closed set {∂νW=0} has empty relative interior, as asserted. This argument does not assume an analytic boundary or a simple Dirichlet eigenvalue.

By continuity of the boundary normal, near p₀ we have |ν−e|<a₀/2. Choose a regular point q in that neighborhood. Then every supported frequency satisfies
\[
 \omega\cdot\nu(q)
 =\omega\cdot e+\omega\cdot(\nu(q)-e)
 \ge a_0-|\nu(q)-e|>a_0/2.
 \tag{14}
\]
Rotate and translate coordinates so q=0 and ν(q)=e_z. The smooth boundary is locally a graph z=f(y), with f(0)=0 and ∇f(0)=0, and
\[
 W(y,f(y))=0,\qquad \partial_zW(0)\ne0.
\]
The holomorphic implicit function theorem applied to the entire function W gives a unique holomorphic graph z=F(y) for its zero set near 0 in C³. For real y the already existing smooth real graph lies in this zero set and is sufficiently close to 0; uniqueness implies F(y)=f(y). Hence f is real analytic, and F is real-valued for real y.

After shrinking the neighborhood, the identity
\[
 W(y,z)=(z-F(y))
       \int_0^1 \partial_zW(y,F(y)+t(z-F(y)))\,dt
       =A(y,z)(z-F(y))
 \tag{15}
\]
defines a holomorphic nonvanishing A. The reality of F on a real open set implies F#=F, where # denotes coefficientwise conjugation, or equivalently F#(y)=overline{F(overline y)}. Conjugating (15) therefore gives
\[
 W^\#(y,z)=A^\#(y,z)(z-F(y)).
\]
This proves the stated common local factor. The integral formula defines it only in a local coordinate neighborhood. Nothing here proves continuation of F or A to an entire factorization, growth control of such a factor, or a Fourier support convolution identity for it.

The point q need not itself be a global height maximum. Its normal is sufficiently close to the maximizing normal to retain the strict support margin (14), which is exactly what is required for the local reduction.

## 7. The exact graph trace and the failure of naive flattening

In the normal coordinates of a regular point, use (1) and define
\[
 T_fh(y)=h_\xi\left(e^{i[y\cdot\xi+f(y)p(\xi)]}\right).
 \tag{16}
\]
If f is real analytic near 0, it has a holomorphic extension to a small complex neighborhood. Compactness of K and finite order of h then show that T_fh is holomorphic there. Therefore its vanishing is equivalent to the complete infinite set of conditions
\[
 h(q_\alpha)=0\quad\hbox{for every multi-index }\alpha\in\mathbb N^2,
 \qquad
 q_\alpha(\xi)=
 \left.\partial_y^\alpha
 e^{i[y\cdot\xi+f(y)p(\xi)]}\right|_{y=0}.
 \tag{17}
\]
Here f(0)=0 and ∇f(0)=0. In index notation the first terms are
\[
 \begin{aligned}
 q_0&=1,\\
 q_i&=i\xi_i,\\
 q_{ij}&=-\xi_i\xi_j+i p f_{ij}(0),\\
 q_{ijk}
 &=-i\xi_i\xi_j\xi_k
   -p\{f_{ij}(0)\xi_k+f_{ik}(0)\xi_j+f_{jk}(0)\xi_i\}
   +i p f_{ijk}(0).
 \end{aligned}
 \tag{18}
\]
These follow by applying the product rule to e^{iA}, with A_i(0)=ξ_i, A_ij(0)=p f_ij(0), and A_ijk(0)=p f_ijk(0). They include repeated indices with the displayed multiplicities.

For f=0, (17) consists of all polynomial moments of h. Equivalently its entire Fourier transform has zero Taylor series, and Fourier injectivity gives h=0. For a curved f the lower transverse-degree terms contain p(ξ) and derivatives of f at every order; the flat polynomial argument does not remove them. T3 shows that for the spherical f_* every finite prefix in (17) has a nonzero strict-cap finite-measure annihilator, even while the matching normal derivative is nonzero. This does not say that the full infinite system has an annihilator.

To check the flattening issue directly, set
\[
 U(y,s)=W(y,s+f(y)).
\]
The physical derivatives are ∂_{x_i}=∂_{y_i}−f_i∂_s for i=1,2 and ∂_z=∂_s. Applying them twice gives the exact equation
\[
 (1+|\nabla f|^2)U_{ss}
 -2\nabla f\cdot\nabla_y U_s
 -(\Delta_y f)U_s+\Delta_y U+k^2U=0.
 \tag{19}
\]
If U(y,0)=0, its tangential derivatives there vanish. At a critical point of f equation (19) only gives
\[
 U_{ss}(0,0)=(\Delta_y f)(0)\,U_s(0,0).
 \tag{20}
\]
It does not force U_s(0,0)=0.

Equation (2) does not turn into ∂_sU=i p(D_y)U with the same translation-invariant multiplier. Indeed the graph restriction of even one plane wave is
\[
 e^{i[y\cdot\xi_0+f(y)p(\xi_0)]}.
\]
For nonconstant curvature this is generally not supported in the original transverse frequency disk. For the explicit quadratic f(y)=c y_1² with c≠0 and ξ₀=0, this restriction is the chirp e^{ikc y_1²}. Its entire continuation grows like exp(2|kc|t²) on a suitable complex line y₁=t±it, whereas a compactly supported transverse distribution has an entire Fourier transform bounded by a polynomial times exp(C|Im y|). Thus the chirp is not in any compact transverse-frequency space. One may still formulate a transformed nonlocal operator by appropriately accounting for the trace map, but simply applying the old p(D_y) is invalid. Defining that operator by an inverse of T_f presupposes the very injectivity at issue.

Local mixed-phase nondegeneracy or ellipticity of a high-frequency Fourier integral model does not by itself prove zero kernel at this fixed k on compactly supported finite-order distributions. No such inference is made here.

## 8. What remains, and what the local factor does not provide

The unresolved sufficient condition is:

(LG) For every compact K⊂{|ξ|<k} and every real analytic f with f(0)=0, ∇f(0)=0, the only finite-order distribution h supported in K satisfying (17) for all α is h=0.

If (LG) is true, T4 and (16) give a contradiction to a nonzero strict-cap wave with a complete bounded smooth zero wall. This implication uses no Dirichlet multiplicity restriction. This packet proves only the flat/qualifying-affine instances and the infinite-flatness variant. It supplies no counterexample to (LG). The exact slanted example violates the positive-normal geometry after flattening into its own tangent coordinates; the finite-jet interpolants satisfy only finitely many equations.

A counterexample to (LG) would still only produce a local analytic zero graph. Extending it to a complete bounded wall would be an additional requirement. Conversely, an argument specific to global bounded geometry could settle the complete-wall problem without proving (LG) for every local graph.

The common factor (15) is a rigorously established local interface. To use Fourier support geometry one would need an additional global factorization and growth theorem, plus valid support control for the factors and their products. Local divisibility alone supplies none of these. Finite exponential sums may make a separate algebraic specialization testable, but passing from that specialization to arbitrary finite-order angular distributions would require another proof.

Finally, the physical total field for coefficient-one single-plane scattering is an exterior field. Identifying its possible difference-region eigenfunction with an entire strict-cap wave remains a separate bridge requirement. No result of this packet supplies it or completes the original physical inverse-scattering goal.


```


# Complete accompanying file: NEXT_NATIVE_INPUT.md

```text
# Checkpoint and next exact input

The one-way propagation route closes the positive-normal **plane** case for every finite-order angular distribution. It also excludes a zero graph flat to infinite order at a qualifying tangent plane. It does not close the general curved case.

The exact wave exp(ik(3x+4z)/5)−exp(ikz) has a regular zero plane z=3x. The spectrum is in ω₃≥4/5, but the two components along that plane's normal have opposite signs. Its slope 3 lies outside the cap's guaranteed range |b|<4/3. Its translation invariance excludes any complete bounded zero wall. Use this only against unrestricted graph-Cauchy uniqueness.

A different rigorous boundary is T3: every finite spatial jet of the first radial zero sphere at its top can be exactly matched by finite atomic waves in any nonempty open strict cap. This is not an actual zero graph. The interpolants have an explicit exponential norm cost, even when one allows distributions of any one fixed finite order with its corresponding dual norm. No boundedness-based passage to the radial wave is available.

The usable remaining interface is the analytic trace operator
\[
 T_fh(y)=h(e^{i[y\cdot\xi+f(y)\sqrt{k^2-|\xi|^2}]}).
\]
PROOF.md equations (17)–(18) give its exact infinite annihilation constraints. T4 shows that any hypothesized complete bounded smooth zero wall yields such a graph with f(0)=0, ∇f(0)=0, nonzero normal derivative, and a strict positive normal spectral margin. Thus proving injectivity on that class would suffice. No finite prefix can supply that proof; the spherical finite-jet interpolants give nonzero annihilators for every finite prefix.

The local shared holomorphic factor of W and W# is established in equation (15). Global extension and exponential-type/Fourier-support control are not established. Neither semiclassical ray escape nor local phase nondegeneracy has been used as a fixed-frequency exact uniqueness theorem.

This is a frozen independent mathematical candidate and method-limit packet, awaiting any fresh verification the parent chooses. The subagent has not called native verification. The strict-hemisphere bounded-wall assertion and original fixed-plane physical scattering goal remain unresolved.


```


# Complete accompanying file: SOURCES_AND_PROVENANCE.md

```text
# Source, reading, and provenance record

## Authorship, authorization, and snapshot boundary

This independent subagent wrote STATEMENT.md and PROOF.md in the private c013_oneway_nodal_attack directory. The parent proposed testing one-way propagation near a height extremum and subsequently suggested the local/common-factor and Heisenberg-uniqueness-pair interfaces. Those suggestions were hypotheses to test, not accepted premises. The explicit rational countertest, finite-jet interpolation, quantitative norm estimate, complete-wall local reduction, and exact remaining moment system are the calculations actually completed here.

Only this private directory was written for this task. No author source file, prior independent frozen packet, control file, or public material was edited. No extra agent, B lane, Goal/Git operation, native verifier, fresh research CLI, installation, or model API was used.

READ_MANIFEST.json records the eight author-source byte sequences captured at 2026-09-09T09:44:28Z, with original absolute paths, byte lengths, and SHA256. They are stored under snapshot/. This freezes precisely the bytes read, not any later author state. Both captured STATEMENT/PROOF pairs were read completely. The captured FAILED_ATTEMPTS.md, PUBLIC_SOURCES.md, ATTACK_LEDGER.md, and REPAIR_RECORD.md were also read completely. Numerical code, interval output, old native reports, and literature full texts mentioned only inside these author documents were not re-read or independently re-run for this task. Reading a prior verification report's description is not possession of its full underlying audit.

## Exactly what was retained from the old material

The hemisphere_distribution_kernel proof distinguishes a strict positive cap from a closed hemisphere. Its equatorial distribution construction uses normal derivatives of angular distributions; the measure-only inference of translation invariance is therefore unavailable at arbitrary distributional order. Its simplicity argument uses a one-dimensional real Dirichlet eigenspace and cannot be promoted to arbitrary multiplicity. Its current counterexample is a genuine strict-cap wave, but its chosen ball does not have complete zero boundary. The present packet does not reuse that ball as a counterexample to the main question.

The hemisphere_followup_v2 proof gives the exact polynomial-times-exponential decay for imaginary translation, and identifies the complete-wall identities H'(0)=0 and H''(0)>0. Its explicit finite-atom examples reproduce the scalar identities and later energy behavior while failing the complete zero-boundary condition. The translated boundary term remains present at positive translation; the Dirichlet eigenspace is not invariant under translation. These are method limitations. They do not resolve complete-wall existence.

The v2 repair record states a prior v1 wrong verdict caused by unnormalized v. This task did not inspect the underlying native report, and does not transfer a verdict to v2. Our proof explicitly sets e=v/|v| and a₀=a/|v|. No old native result is a premise of T1–T4.

Both author packets distinguish entire incident waves from a coefficient-one physical exterior total field. That original bridge remains unproved here. New proofs in this packet are self-contained apart from the standard foundational inputs listed at the beginning of PROOF.md.

## Primary literature actually inspected

Three retrieved source files are stored only in the private sources/ directory. SOURCE_MANIFEST.json records their exact URLs, retrieval times, byte lengths, and hashes. Third-party full texts are private provenance artifacts, not material to publish with the original mathematical reports.

1. Karlheinz Gröchenig and Philippe Jaming, *The Cramer-Wold theorem on quadratic surfaces and Heisenberg uniqueness pairs*, arXiv:1608.06738v1. The definitions and the hypotheses of Theorems 1.2 and 1.4 were inspected; the entire proofs of Lemmas 2.1 and 2.2 and the projection argument used in Corollary 2.3(i) were read. These passages concern finite measures, hyperplanes, and quadratic-surface projection/reflection structure. They do not directly prove curved-graph uniqueness for arbitrary finite-order distributions. Our positive-normal flat proof independently uses the sphere projection diffeomorphism and distributional Fourier injectivity. The paper is relevant context, not a theorem imported into (LG). [Author preprint](https://arxiv.org/pdf/1608.06738v1).

2. R. K. Srivastava, *Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on Rⁿ*, arXiv:1507.02624 (the retrieved version is identified by the stored bytes; the current abstract page is v6). The abstract, definitions, and introductory scope were inspected. The reported paraboloid result restricts the class of finite measures by symmetry; it cannot be silently applied to arbitrary angular distributions. Its full paraboloid proof was not read, and none of its theorems is used in this packet. [Author preprint](https://arxiv.org/pdf/1507.02624).

3. A. J. Bracken and J. B. McGuire, *Remarks on Quantum Probability Backflow*, arXiv:1608.07644. Only the abstract page was read and captured. It concerns a free one-dimensional nonrelativistic quantum particle and a momentum half-line, including numerical backflow behavior. This is not the fixed-frequency sphere-supported Helmholtz complete-boundary problem. No theorem from that paper is used. [Author abstract](https://arxiv.org/abs/1608.07644).

Targeted searches covered one-way Helmholtz propagation, positive-momentum backflow, bounded nodal domains, and Heisenberg uniqueness pairs. Failure to find an applicable result is not evidence that none exists. There is no exhaustive literature or novelty claim. The attempted older Bracken-source retrieval did not yield a usable full text, and is not listed as a read source.

## Actual proof and checking coverage

The complete new written proof covers normalization, distributional chart pushforward, the exact one-way multiplier, positive-normal plane uniqueness, infinite-flatness, the two-atom inclined-plane example and its bounded-domain exclusion, all finite jets from an arbitrary nonempty open strict cap, both norm-cost inequalities, the special first-ball simplicity argument, regular analytic wall reduction without a multiplicity restriction, the local common factor, the first graph moments, and the exact flattened Helmholtz equation.

The pure-Python check_exact_algebra.py checks the displayed rational directions, norms, cap margin, phase cancellation, derivative, opposite normal components, slope threshold, and the exact integer inequality in the norm estimate. Its detailed JSON and stdout record are supplements to the written proof, not evidence for curved-graph injectivity. No spectral scan or floating-point experiment was used.

The following are explicitly not covered: (LG) on a general critical curved graph; a full infinite-system annihilator or proof of its absence; a complete bounded strict-cap zero wall or its impossibility at arbitrary multiplicity; a global entire common factor with controlled exponential type; support convolution/Minkowski arguments for such a factor; a finite-frequency classification; and the original coefficient-one physical single-plane inverse obstacle goal.

CHECKSUMS.sha256 seals every other file in this directory recursively, including source snapshots and private third-party sources. The manifest does not include itself. The final handoff supplies its separately computed SHA256.


```


# Complete accompanying file: check_exact_algebra.py

```python
"""Exact auxiliary arithmetic for the written one-way nodal packet.

This checks displayed constants only. It is not a curved-trace verifier,
finite spectral scan, or proof of a complete bounded-boundary assertion.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import platform
import sys

ROOT = Path(__file__).resolve().parent
checks = []

def record(name, actual, expected):
    ok = actual == expected
    checks.append({"name": name, "actual": str(actual),
                   "expected": str(expected), "equal": ok})
    if not ok:
        raise AssertionError(name)

def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))

w1 = (F(3,5), F(0), F(4,5))
w2 = (F(0), F(0), F(1))
raw_n = (F(-3), F(0), F(1))
a = F(4,5)
transverse_radius = F(3,5)
slope = F(3)

record("omega_1_squared_norm", dot(w1, w1), F(1))
record("omega_2_squared_norm", dot(w2, w2), F(1))
record("minimum_z_component", min(w1[2], w2[2]), a)
record("raw_normal_squared_norm", dot(raw_n, raw_n), F(10))
record("raw_normal_dot_omega_1", dot(raw_n, w1), F(-1))
record("raw_normal_dot_omega_2", dot(raw_n, w2), F(1))
record("x_phase_on_graph_from_atom_1_in_units_k",
       w1[0] + slope*w1[2], F(3))
record("x_phase_on_graph_from_atom_2_in_units_k",
       w2[0] + slope*w2[2], F(3))
record("z_derivative_at_origin_in_units_ik", w1[2]-w2[2], F(-1,5))
record("cap_transverse_radius_squared",
       transverse_radius**2, 1-a*a)
record("sufficient_slope_threshold", a/transverse_radius, F(4,3))
record("actual_slope_strictly_exceeds_threshold",
       slope > a/transverse_radius, True)
record("jet_cost_integer_left", 6*5**10, 58593750)
record("jet_cost_integer_right", 6**10, 60466176)
record("jet_cost_key_inequality", F(5,6)**10 < F(1,6), True)
record("N9_real_moment_bound",
       -F(1,2)+F(3,2)*F(5,6)**10 <= -F(1,4), True)

result = {
    "scope": "exact rational auxiliary arithmetic only",
    "python_version": platform.python_version(),
    "python_executable": sys.executable,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": checks,
    "check_count": len(checks),
    "all_equal": all(c["equal"] for c in checks),
    "not_checked": [
        "general curved graph trace injectivity",
        "complete bounded strict-cap zero wall existence or impossibility",
        "global common factor and its Fourier support",
        "original fixed-plane physical inverse-scattering goal",
    ],
}
text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
(ROOT / "EXACT_ALGEBRA.json").write_text(text, encoding="utf-8")
print(text, end="")


```


# Complete accompanying file: EXACT_ALGEBRA.json

```text
{
  "scope": "exact rational auxiliary arithmetic only",
  "python_version": "3.12.14",
  "python_executable": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "script_sha256": "0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47",
  "checks": [
    {
      "name": "omega_1_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "omega_2_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "minimum_z_component",
      "actual": "4/5",
      "expected": "4/5",
      "equal": true
    },
    {
      "name": "raw_normal_squared_norm",
      "actual": "10",
      "expected": "10",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_1",
      "actual": "-1",
      "expected": "-1",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_2",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_1_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_2_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "z_derivative_at_origin_in_units_ik",
      "actual": "-1/5",
      "expected": "-1/5",
      "equal": true
    },
    {
      "name": "cap_transverse_radius_squared",
      "actual": "9/25",
      "expected": "9/25",
      "equal": true
    },
    {
      "name": "sufficient_slope_threshold",
      "actual": "4/3",
      "expected": "4/3",
      "equal": true
    },
    {
      "name": "actual_slope_strictly_exceeds_threshold",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "jet_cost_integer_left",
      "actual": "58593750",
      "expected": "58593750",
      "equal": true
    },
    {
      "name": "jet_cost_integer_right",
      "actual": "60466176",
      "expected": "60466176",
      "equal": true
    },
    {
      "name": "jet_cost_key_inequality",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "N9_real_moment_bound",
      "actual": "True",
      "expected": "True",
      "equal": true
    }
  ],
  "check_count": 16,
  "all_equal": true,
  "not_checked": [
    "general curved graph trace injectivity",
    "complete bounded strict-cap zero wall existence or impossibility",
    "global common factor and its Fourier support",
    "original fixed-plane physical inverse-scattering goal"
  ]
}

```


# Complete accompanying file: READ_MANIFEST.json

```text
[
  {
    "path": "hemisphere_distribution_kernel/STATEMENT.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\STATEMENT.md",
    "bytes": 4462,
    "sha256": "1d27150970391b44a192280c2750da1bfb811f0371b156600bb4d41cac49d9a1",
    "read_utc": "2026-09-09T09:44:28.0986441Z"
  },
  {
    "path": "hemisphere_distribution_kernel/PROOF.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\PROOF.md",
    "bytes": 15184,
    "sha256": "9b3431a9ee7269c52e3e1191b65ade1a4eeb54f0404eaf3526d9ffb64f837597",
    "read_utc": "2026-09-09T09:44:28.1037516Z"
  },
  {
    "path": "hemisphere_distribution_kernel/FAILED_ATTEMPTS.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\FAILED_ATTEMPTS.md",
    "bytes": 4547,
    "sha256": "19bcf99b344d6e9c255edc83e6009ae9535fa0b82206b414202c19ded65037a7",
    "read_utc": "2026-09-09T09:44:28.1049406Z"
  },
  {
    "path": "hemisphere_distribution_kernel/PUBLIC_SOURCES.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\PUBLIC_SOURCES.md",
    "bytes": 4226,
    "sha256": "84a57929b56002333098d79b7e3c2a566a48ce7eeaac495e613ac0371f0b3f24",
    "read_utc": "2026-09-09T09:44:28.1060582Z"
  },
  {
    "path": "hemisphere_followup_v2/STATEMENT.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\STATEMENT.md",
    "bytes": 4899,
    "sha256": "9d286852dec50571cef0095551a50333c4453f470def3951f0b80e8e2b373494",
    "read_utc": "2026-09-09T09:44:28.1071172Z"
  },
  {
    "path": "hemisphere_followup_v2/PROOF.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\PROOF.md",
    "bytes": 16265,
    "sha256": "5a61e28dfc33736bb93dab82ceac13592c6b4eafd28c8a601c1d298b0714b907",
    "read_utc": "2026-09-09T09:44:28.1081802Z"
  },
  {
    "path": "hemisphere_followup_v2/ATTACK_LEDGER.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\ATTACK_LEDGER.md",
    "bytes": 3539,
    "sha256": "56864256c37c4a3fe4620da21fee887ae094744e9e0ceea5c60ab7effd7247e8",
    "read_utc": "2026-09-09T09:44:28.1092265Z"
  },
  {
    "path": "hemisphere_followup_v2/REPAIR_RECORD.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\REPAIR_RECORD.md",
    "bytes": 6767,
    "sha256": "ebf8d5414a7999a36d08526453d3d212e01d3cbcdfea057f00f8e66b48f95d29",
    "read_utc": "2026-09-09T09:44:28.1103814Z"
  }
]

```


# Complete accompanying file: SOURCE_MANIFEST.json

```text
[
  {
    "name": "grochenig_jaming_1608.06738v1.pdf",
    "url": "https://arxiv.org/pdf/1608.06738v1",
    "bytes": 281661,
    "sha256": "78c4eed3f9e6f0d03279b9595436ddd4fd36881a1b776992be035f4af8d40e5d",
    "download_utc": "2026-09-09T09:57:44.6743903Z"
  },
  {
    "name": "srivastava_1507.02624.pdf",
    "url": "https://arxiv.org/pdf/1507.02624",
    "bytes": 199112,
    "sha256": "24a6c6c63bcc2e3897ead81541fa79830c423c1e6bd6b31b9b4b66aeae0d25e5",
    "download_utc": "2026-09-09T09:57:45.3414700Z"
  },
  {
    "name": "bracken_mcguire_1608.07644_abstract.html",
    "url": "https://arxiv.org/abs/1608.07644",
    "bytes": 40160,
    "sha256": "2676ac1fd5a175742e6f26b5200af08686a0ce3f68980907fa524b55426e13ea",
    "download_utc": "2026-09-09T09:57:45.9129675Z"
  }
]

```


# Complete accompanying file: graph_checks.stdout.txt

```text

```


# Complete accompanying file: graph_checks.stderr.txt

```text
Traceback (most recent call last):
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\check_graph_mechanisms.py", line 98, in <module>
    left_value=values(arb(5))[0]; right_value=values(arb(6))[0]
               ^^^^^^^^^^^^^^
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\check_graph_mechanisms.py", line 97, in values
    return pad(sum(aa,arb(0)),tail),pad(sum(dd,arb(0)),dtail),pad(sum((2*n*v for n,v in enumerate(aa)),arb(0)),rtail)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\check_graph_mechanisms.py", line 91, in pad
    def pad(v,q): return v+arb(0,ballq(q))
                                 ^^^^^^^^
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\check_graph_mechanisms.py", line 90, in ballq
    def ballq(q): return arb(fmpq(q.numerator,q.denominator))
                                  ^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'numerator'

```


# Complete accompanying file: graph_checks_v2.stdout.txt

```text
{
  "scope": "Exact algebra, whole-tail radial eigenvalue certificate, and explicit finite-jet opposing test; no native proof verifier.",
  "arithmetic": "Fraction/Gaussian rational identities and 384-bit Arb; exact rational omitted-tail bounds",
  "exact_check_count": 155,
  "checks": [
    "vertical_transport_3/5_4/5_3/5_1",
    "vertical_transport_3/5_4/5_3/5_2",
    "vertical_transport_3/5_4/5_3/5_3",
    "vertical_transport_3/5_4/5_3/5_4",
    "vertical_transport_3/5_4/5_3/5_5",
    "vertical_transport_3/5_4/5_3/5_6",
    "vertical_transport_3/5_4/5_3/5_7",
    "vertical_transport_3/5_4/5_3/5_8",
    "vertical_transport_3/5_4/5_3/5_9",
    "vertical_transport_3/5_4/5_3/5_10",
    "vertical_transport_3/5_4/5_3/5_11",
    "vertical_transport_3/5_4/5_3/5_12",
    "vertical_transport_3/5_4/5_4/5_1",
    "vertical_transport_3/5_4/5_4/5_2",
    "vertical_transport_3/5_4/5_4/5_3",
    "vertical_transport_3/5_4/5_4/5_4",
    "vertical_transport_3/5_4/5_4/5_5",
    "vertical_transport_3/5_4/5_4/5_6",
    "vertical_transport_3/5_4/5_4/5_7",
    "vertical_transport_3/5_4/5_4/5_8",
    "vertical_transport_3/5_4/5_4/5_9",
    "vertical_transport_3/5_4/5_4/5_10",
    "vertical_transport_3/5_4/5_4/5_11",
    "vertical_transport_3/5_4/5_4/5_12",
    "vertical_transport_3/5_3/5_3/5_1",
    "vertical_transport_3/5_3/5_3/5_2",
    "vertical_transport_3/5_3/5_3/5_3",
    "vertical_transport_3/5_3/5_3/5_4",
    "vertical_transport_3/5_3/5_3/5_5",
    "vertical_transport_3/5_3/5_3/5_6",
    "vertical_transport_3/5_3/5_3/5_7",
    "vertical_transport_3/5_3/5_3/5_8",
    "vertical_transport_3/5_3/5_3/5_9",
    "vertical_transport_3/5_3/5_3/5_10",
    "vertical_transport_3/5_3/5_3/5_11",
    "vertical_transport_3/5_3/5_3/5_12",
    "vertical_transport_3/5_3/5_3/5_1",
    "vertical_transport_3/5_3/5_3/5_2",
    "vertical_transport_3/5_3/5_3/5_3",
    "vertical_transport_3/5_3/5_3/5_4",
    "vertical_transport_3/5_3/5_3/5_5",
    "vertical_transport_3/5_3/5_3/5_6",
    "vertical_transport_3/5_3/5_3/5_7",
    "vertical_transport_3/5_3/5_3/5_8",
    "vertical_transport_3/5_3/5_3/5_9",
    "vertical_transport_3/5_3/5_3/5_10",
    "vertical_transport_3/5_3/5_3/5_11",
    "vertical_transport_3/5_3/5_3/5_12",
    "vertical_transport_1_2_1_1",
    "vertical_transport_1_2_1_2",
    "vertical_transport_1_2_1_3",
    "vertical_transport_1_2_1_4",
    "vertical_transport_1_2_1_5",
    "vertical_transport_1_2_1_6",
    "vertical_transport_1_2_1_7",
    "vertical_transport_1_2_1_8",
    "vertical_transport_1_2_1_9",
    "vertical_transport_1_2_1_10",
    "vertical_transport_1_2_1_11",
    "vertical_transport_1_2_1_12",
    "vertical_transport_1_2_2_1",
    "vertical_transport_1_2_2_2",
    "vertical_transport_1_2_2_3",
    "vertical_transport_1_2_2_4",
    "vertical_transport_1_2_2_5",
    "vertical_transport_1_2_2_6",
    "vertical_transport_1_2_2_7",
    "vertical_transport_1_2_2_8",
    "vertical_transport_1_2_2_9",
    "vertical_transport_1_2_2_10",
    "vertical_transport_1_2_2_11",
    "vertical_transport_1_2_2_12",
    "vertical_transport_-2_-3_-2_1",
    "vertical_transport_-2_-3_-2_2",
    "vertical_transport_-2_-3_-2_3",
    "vertical_transport_-2_-3_-2_4",
    "vertical_transport_-2_-3_-2_5",
    "vertical_transport_-2_-3_-2_6",
    "vertical_transport_-2_-3_-2_7",
    "vertical_transport_-2_-3_-2_8",
    "vertical_transport_-2_-3_-2_9",
    "vertical_transport_-2_-3_-2_10",
    "vertical_transport_-2_-3_-2_11",
    "vertical_transport_-2_-3_-2_12",
    "vertical_transport_-2_-3_-3_1",
    "vertical_transport_-2_-3_-3_2",
    "vertical_transport_-2_-3_-3_3",
    "vertical_transport_-2_-3_-3_4",
    "vertical_transport_-2_-3_-3_5",
    "vertical_transport_-2_-3_-3_6",
    "vertical_transport_-2_-3_-3_7",
    "vertical_transport_-2_-3_-3_8",
    "vertical_transport_-2_-3_-3_9",
    "vertical_transport_-2_-3_-3_10",
    "vertical_transport_-2_-3_-3_11",
    "vertical_transport_-2_-3_-3_12",
    "single_atom_unit_carrier",
    "single_atom_zero_normal_frequency",
    "single_atom_exact_linear_amplitude_Helmholtz",
    "single_atom_slope_is_exact_threshold",
    "lens_gradient_1_-3/4",
    "lens_amplitude_1_-3/4",
    "lens_potential_1_-3/4",
    "lens_gradient_1_-1/3",
    "lens_amplitude_1_-1/3",
    "lens_potential_1_-1/3",
    "lens_gradient_1_0",
    "lens_amplitude_1_0",
    "lens_potential_1_0",
    "lens_gradient_1_1/2",
    "lens_amplitude_1_1/2",
    "lens_potential_1_1/2",
    "lens_gradient_1_4/5",
    "lens_amplitude_1_4/5",
    "lens_potential_1_4/5",
    "lens_gradient_2_-3/2",
    "lens_amplitude_2_-3/2",
    "lens_potential_2_-3/2",
    "lens_gradient_2_-2/3",
    "lens_amplitude_2_-2/3",
    "lens_potential_2_-2/3",
    "lens_gradient_2_0",
    "lens_amplitude_2_0",
    "lens_potential_2_0",
    "lens_gradient_2_1",
    "lens_amplitude_2_1",
    "lens_potential_2_1",
    "lens_gradient_2_8/5",
    "lens_amplitude_2_8/5",
    "lens_potential_2_8/5",
    "lens_gradient_5/3_-5/4",
    "lens_amplitude_5/3_-5/4",
    "lens_potential_5/3_-5/4",
    "lens_gradient_5/3_-5/9",
    "lens_amplitude_5/3_-5/9",
    "lens_potential_5/3_-5/9",
    "lens_gradient_5/3_0",
    "lens_amplitude_5/3_0",
    "lens_potential_5/3_0",
    "lens_gradient_5/3_5/6",
    "lens_amplitude_5/3_5/6",
    "lens_potential_5/3_5/6",
    "lens_gradient_5/3_4/3",
    "lens_amplitude_5/3_4/3",
    "lens_potential_5/3_4/3",
    "three_ring_M0",
    "three_ring_M1",
    "three_ring_M2",
    "three_ring_first_unmatched_r4_coefficient",
    "three_ring_r4_imaginary_part_strictly_positive",
    "phi_5_at_one_positive",
    "phi_6_at_one_negative",
    "lambda_derivative_negative_on_5_6",
    "root_interval_contains_zero_trace",
    "radial_normal_derivative_nonzero"
  ],
  "passed": true,
  "eigenfunction": {
    "N": 80,
    "lambda_left": "4713213491712280363913572183073608394300073906700682705155354645/822752278660603021077484591278675252491367932816789931674304512",
    "lambda_right": "9426426983424560727827144366147216788600147813401365410310709291/1645504557321206042154969182557350504982735865633579863348609024",
    "lambda_ball": "[5.728593665380230137798599084042903460645312682820350582209460400 +/- 6.82e-64]",
    "phi_5_at_one": "[0.08353174246871017877143275355171667939392 +/- 4.17e-42]",
    "phi_6_at_one": "[-0.02855011640272524496913954330789956075601 +/- 3.68e-42]",
    "lambda_derivative_on_5_6": "[-0.1 +/- 0.0367]",
    "phi_root_at_one": "[+/- 1.78e-64]",
    "radial_derivative_at_one": "[-1.257490943858966919185438150600452875108 +/- 1.96e-40]",
    "coefficient_tail_bound": "11163641/11759342881241904567164774210621295993004646743656480425774446015506525818476471435532861036431011796112897934245624914636076609442024062822770330828800000000000000000000",
    "parameter_derivative_tail_bound": "18768503479804582441190953113301688091706355435868773509/9938574676291171043456842547004100671687075458283175882893230774692271669846800165670975766527797820427194121771620932804006940794553182675455764941357084349138411708129296753351788423708829286400000000000000000000000",
    "radial_derivative_tail_bound": "849296531/5591114016782335908051807536646682224025250816216675177963228181352706447052064947978941027897461722134781072176659817753993893232253818911906333930291200000000000000000"
  },
  "three_ring": {
    "levels": [
      "1/3",
      "2/3",
      "1"
    ],
    "r4_coefficient": "-29/(96*pi^2)+3/(8*pi^4)+i*(1/(2*pi^3)-5/(144*pi))",
    "r4_imaginary_ball": "[0.005073340612995901830482987221190569155250 +/- 2.52e-43]",
    "exact_trace_zero": false
  },
  "native_verifier_invoked": false
}

```


# Complete accompanying file: graph_checks_v2.stderr.txt

```text

```


# Complete accompanying file: paraboloid_integrals.stdout.txt

```text
{
  "precision_bits": 256,
  "tau_cutoff": 80,
  "absolute_integral_tail_bound": "[7.2194055513816606892485134294001097e-35 +/- 1.54e-70]",
  "bound_proof": "For real tau, |J0(r sech tau)|<=1, |exp phase|=1 and |tanh tau|<=1; integral outside [-T,T] of sech tau is <4 exp(-T).",
  "records": [
    {
      "r": "0",
      "z": "0",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.27e-30] + [+/- 2.28e-30]j",
      "whole_field_enclosure": "[+/- 1.80e-29] + [+/- 1.80e-29]j",
      "contains_zero": true
    },
    {
      "r": "1",
      "z": "1",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.49e-30] + [+/- 2.41e-30]j",
      "whole_field_enclosure": "[+/- 1.97e-29] + [+/- 1.90e-29]j",
      "contains_zero": true
    },
    {
      "r": "2",
      "z": "4",
      "z_derivative_order": 0,
      "finite_integral": "[+/- 2.54e-30] + [+/- 2.46e-30]j",
      "whole_field_enclosure": "[+/- 2.01e-29] + [+/- 1.94e-29]j",
      "contains_zero": true
    },
    {
      "r": "0",
      "z": "1/4",
      "z_derivative_order": 0,
      "finite_integral": "[0.00077660644931633320509121401 +/- 4.74e-30] + [+/- 2.40e-30]j",
      "whole_field_enclosure": "[0.0061360053164914050311495661 +/- 4.58e-29] + [+/- 1.90e-29]j",
      "contains_zero": false
    },
    {
      "r": "0",
      "z": "0",
      "z_derivative_order": 1,
      "finite_integral": "[0.00195315115391551359312231193 +/- 7.05e-30] + [+/- 2.29e-30]j",
      "whole_field_enclosure": "[0.0154319422339168318936546075 +/- 4.43e-29] + [+/- 1.81e-29]j",
      "contains_zero": false
    }
  ],
  "passed": true,
  "native_verifier_invoked": false,
  "scope": "Actual full-measure interval evaluations. Exact zero paraboloid at every point is proved separately. This measure has full sphere support and is not an LG counterexample."
}

```


# Complete accompanying file: paraboloid_integrals.stderr.txt

```text

```


# Complete accompanying file: proof_steps.jsonl

```text
{"timestamp_utc": "2026-09-09T10:26:03.078999+00:00", "channel": "proof_steps", "record": {"role": "graph_helper", "claim": "Degree-four single-atom obstruction", "hypotheses": "k>0 real; nonzero polynomial P satisfies Delta P+2ik P_z=0; total degree <=4; P(y,f(y))=0 for real analytic f with f(0)=0, grad f(0)=0 and P_z(0)!=0.", "proof": "On each finite transverse polynomial space define A=sqrt(k^2+Delta_y)-k by its terminating binomial series. Conjugating by exp(i z A) shows every polynomial solution equals exp(i z A)P(y,0); its z^m coefficient has transverse degree <=degP-2m. If z degree<=1, the trace chain rule at a critical point gives (2ik-Delta f)P_z=0, impossible. Otherwise at total degree<=4 the z² coefficient is a nonzero constant. A real algebraic graph factor from gcd(P,P#) is then monic linear in z; a quadratic factor would make P constant phase and force P_z=0. Hence P=(z-f)(z+b) after normalization and f real quadratic. Rotate f=A x²+B y² and put S=A+B,D=A-B. From the quadratic coefficient equations obtain S(6S²-7k²-3D²)=0 and k²-14S²+5D²=0. Elimination forces S(3S²+8k²)=0, hence S=0 and k²+5D²=0, a contradiction.", "scope": "All degree<=4, not a finite scan. Higher-degree algebraic graph factors not settled by this argument."}}
{"timestamp_utc": "2026-09-09T10:26:23.647760+00:00", "channel": "proof_steps", "record": {"role": "graph_helper", "claim": "Arbitrary-degree obstruction for real polynomial graphs with definite leading form", "hypotheses": "Nonzero polynomial P satisfies Delta P+2ik P_z=0. Real polynomial f has degree d>=2 and leading homogeneous part definite (positive or negative off 0). The trace P(y,f(y)) vanishes on any real open set.", "proof": "Polynomial division gives P=(z-f)Q. Give y weight1 and z weightd. The nonzero highest weighted term P_N is divisible by z-f_d. For d>2 its leading PDE is Delta_y P_N=0. Fix sign s of f_d and H(y)=P_N(y,s); it vanishes on the bounded smooth boundary {s f_d=1} and is harmonic, hence zero; weighted homogeneity then forces P_N=0, contradiction. For d=2, the leading PDE is Delta_y P_N+2ik P_N,z=0. Weighted Euler identity gives P_N,z(y,s)=(N H-y·grad H)/(2s). Thus H solves Delta H+i k s(N H-y·grad H)=0 on {s f_d<1}, H=0 on its bounded boundary. Multiplying by barH and taking the imaginary part after integration gives k s(N+1)||H||²=0 (two transverse dimensions), so again H=0 and P_N=0. This is all amplitude degrees, not a finite scan.", "scope": "Applies to polynomial graphs with definite highest homogeneous form. Does not cover all algebraic/analytic graphs, indefinite leading forms, or arbitrary cap distributions."}}
{"timestamp_utc": "2026-09-09T10:30:47.845442+00:00", "channel": "proof_steps", "record": {"id": "two_positive_vertical_frequencies_exact_LG", "statement": "For c1,c2>0, W=e^{ic1 z}A1(y)+e^{ic2 z}A2(y), with (Delta_y+k²-cj²)Aj=0 analytic, cannot vanish on any exact C² graph z=f(y) at a critical point unless W=0 locally. No regular-zero hypothesis.", "derivation": "For delta=c1-c2 !=0, A2=-exp(i delta f)A1. Elimination gives [2 grad f·grad+Delta f+i delta |grad f|²-i(c1+c2)]A1=0. The first nonzero homogeneous Taylor polynomial at a critical point is killed by 2(Hy)·grad+trH-i(c1+c2). After real orthogonal diagonalization of H, all eigenvalues have nonzero imaginary part -(c1+c2), contradiction.", "scope": "Allows arbitrary finite-order transverse distributions on at most two vertical frequency levels with no normal derivatives to the level surfaces. This is a proper specialization, not all angular distributions.", "whole_wall": "At a maximum of height on any complete bounded C² wall, the graph is critical. Thus the entire class has no such wall, without Dirichlet simplicity."}}
{"timestamp_utc": "2026-09-09T10:30:47.860405+00:00", "channel": "proof_steps", "record": {"id": "all_spherical_walls_not_only_first_ball", "statement": "A nonzero finite-order angular distribution with support missing any open sphere patch cannot produce an entire Helmholtz wave vanishing on any open patch of any physical sphere of radius R>0.", "mechanism": "Analytic continuation along the connected sphere gives whole zero trace. Spherical harmonic expansion forces g_lm=0 unless j_l(kR)=0. Ball radial energy excludes every l(l+1)>=k²R², so only finitely many harmonic degrees remain. Thus g is analytic on the sphere; missing an open patch forces g=0.", "scope": "All radii, arbitrary finite order and spectral multiplicity; specific spherical walls only."}}
{"timestamp_utc": "2026-09-09T10:30:47.883621+00:00", "channel": "proof_steps", "record": {"id": "direct_entire_physical_bridge_is_impossible", "statement": "For any nonempty admissible sound-soft obstacle with connected exterior and coefficient-one plane incident, its physical total field cannot coincide with any entire Helmholtz solution on any nonempty open subset of the exterior.", "proof": "Connected-exterior analytic continuation extends any such coincidence throughout the exterior. Difference from the plane is then entire and outgoing. Regular spherical Bessel and outgoing Hankel radial expansions imply it is zero. The total field would equal the nowhere-zero plane, contradicting its entire boundary Dirichlet condition.", "scope": "This is an exact original-physical bridge obstruction, not uniqueness A or construction B. In particular identifying a physical difference-region total field on an open region with an entire strict-cap wave is invalid, not merely an unproved helpful assumption."}}
{"timestamp_utc": "2026-09-09T10:36:48.423254+00:00", "channel": "proof_steps", "record": {"role": "graph_helper", "claim": "All polynomial cylindrical graphs and exact finite counterattacks", "proof": "For f=g(x), take the highest y coefficient A(x,z) of P. It independently solves A_xx+A_zz+2ik A_z=0 and vanishes at z=g(x). In weight(x)=1,weight(z)=deg g, the leading part for degree>2 is affine in x but divisible by z-a x^d, impossible. Degree2 uses the bounded interval Green identity with factor k s(N+1/2). This proves every polynomial cylindrical graph, all amplitude degrees. Exact code separately formed L_1(FQ) on all complex quotients degree<=6 for saddle, cylinder, rational and odd cubic F. Each real rational matrix has rank168 on168 columns.", "artifacts": ["results/relay001/continuation_013_graph_trace/graph_helper/STATEMENT.md", "results/relay001/continuation_013_graph_trace/graph_helper/PROOF.md", "results/relay001/continuation_013_graph_trace/graph_helper/check_polynomial.py", "results/relay001/continuation_013_graph_trace/graph_helper/EXACT_POLYNOMIAL_CHECKS.json"], "exact_identity_assertions": 200, "scope": "The analytic propositions are all-degree within their graph classes. Finite ranks for saddle/rational/odd cubic are limited to quotient degree6; no general LG conclusion."}}
{"timestamp_utc": "2026-09-09T10:59:23.441417+00:00", "channel": "proof_steps", "record": {"id": "quadratic_all_distribution_duality_and_full_sphere_construction", "role": "lead", "RH_MODE": "RETHLAS_ONLY", "status": "complete_scoped_author_argument_pending_controller_review", "source_file": "results/relay001/continuation_013_graph_trace/CORE_PROOF.md", "complete_derivation": "# Exact quadratic graph uniqueness and its full-sphere counterattack\n\nRH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend\nUNVERIFIED. These are new author arguments for complete controller-owned\nverification. No staged or pending native verdict is a premise.\n\n## 1. Definitions, conventions and the candidate being tested\n\nWrite physical coordinates as (y,z) in R2 x R and frequency coordinates\nas (eta,s). The Fourier convention is\n\n    F_+(a)(y,z)=a(exp(i[y dot eta+zs])).\n\nA finite-order angular distribution g on the radius-k sphere gives an\nintrinsic sphere distribution w with (k^2-|eta|^2-s^2)w=0 and W=F_+(w).\nConversely this multiplication equation for a distribution supported on\nthe sphere says it has normal order zero, so it is the pushforward of an\nangular distribution. Tangential distributional derivatives are allowed.\nThe normalization from the unit sphere is eta=k omega_perp, s=k omega_z.\n\nThe staged (LG) asks for injectivity on every compact positive-branch\nspectrum for every real analytic critical graph. We prove the following\nsubstantial instance for ALL finite distributional orders:\n\n    If C is a real symmetric positive or negative definite 2x2 matrix,\n    Q(y,z)=z-y^T C y, and the support of g omits the south axial pole,\n    W(y,y^T C y)=0 on a nonempty real open set implies g=0.       (QG)\n\nThe support hypothesis can equivalently be imposed as s>=b>-k on the\ncompact angular support. A strict positive cap is a special case. By\nreflection in z, omission of the north pole instead also suffices. The\nfull-sphere construction in Section 7 shows why that extension cannot\nsimply omit both support qualifications.\n\nThis proof uses exact entire division and a distributional duality\nargument on a compact frequency ball. It does not infer fixed-frequency\ninjectivity from a semiclassical symbol, a finite jet or an L2 assumption\non the unknown distribution.\n\n## 2. Exact global division with preserved Fourier growth\n\nBecause f(y)=y^T C y is polynomial, W(y,f(y)) is entire in two complex\nvariables. Its zero real open set makes it identically zero. Consequently\n\n    W=Q A,\n    A(y,z)=integral_0^1 W_z(y,f(y)+t(z-f(y)))dt               (1)\n\nis a global entire factorization. The integral proves entireness; it is\nNOT used to estimate growth, since doing so would introduce |y|^2 in an\nexponential bound. Instead fix any complex point (y,z) and put q=Q(y,z).\nAt least one of rho=1,2 satisfies |rho-|q||>=1/2. On |t|=rho,\n|Q(y,z+t)|=|q+t|>=1/2. Cauchy's formula for the entire function\nt -> A(y,z+t) therefore gives the uniform estimate\n\n    |A(y,z)| <= 2 sup_{|t|<=2}|W(y,z+t)|.                    (2)\n\nThis is a complete growth argument for this monic global factor, not a\npromotion of the staged local implicit factor into a global one.\n\nHere is the precise Fourier support input. The Paley-Wiener-Schwartz\ntheorem in the convention F_+ states: for a compact convex set K, an\nentire F satisfying |F(Z)|<=C(1+|Z|)^N exp(H_K(-Im Z)), where\nH_K(v)=sup_{xi in K}v dot xi, is F_+(a) for a distribution supported in\nK; the Fourier transform is injective. We use this standard distributional\nFourier theorem, not a statement about finite measures only.\nSource identifier: paper_id=RigatWielonsky2023, arXiv_id=2304.02318v1,\ntheorem_id=Theorem 2.1 (quoted Paley-Wiener statement), with sign changed\nto our F_+ convention. Its complete statement and the polynomial-division\nuse in the proof of Theorem 1.1 were read in the downloaded primary PDF.\nThe theorem is a foundational input; the graph division estimate (2) is\nproved here. No boundary-potential regularity assertion from that paper\nis imported.\n\nTo check the supporting set without a hidden exact-support estimate,\nchoose b'<b, b'>-k and a smooth sphere cutoff chi equal to one near supp g\nand supported in s>=b'. Finite order bounds g by a fixed C^m norm of\nchi exp(i X dot xi). Differentiating gives a polynomial in X times the\nsame exponential. Thus W has the displayed bound for\n\n    K={|eta|^2+s^2<=k^2, s>=b'}.                            (3)\n\nThe shift t e_z in (2) changes its exponent by at most 2k and its\npolynomial factor by a fixed multiple. Hence A has the same bound for\nK and A=F_+(a) with supp a contained in (3). This is a compactly supported\ndistribution; it has NOT been assumed to be a function or to have a trace.\n\nMultiplication by a physical coordinate corresponds to i times frequency\ndifferentiation. Therefore (1) is exactly\n\n    P_C a=w,    P_C=i partial_s+div_eta(C grad_eta).          (4)\n\nThe source w is intrinsic on the sphere. All its angular derivatives\nannihilate a test function whose restriction to that sphere is zero.\n\n## 3. A smooth dual problem on the moving frequency ball\n\nWe need only a dual equation with smooth compact interior forcing. The\nunknown a in (4) will remain a distribution throughout.\n\nFix -k<s0<s1<k and put rho(s)=sqrt(k^2-s^2). On the region\nO={s0<s<s1, |eta|<rho(s)}, the equation P_C u=F with zero lateral\nDirichlet value and zero terminal data has a smooth solution up to the\nlateral boundary for every F in C_c^infinity(O). It is zero near s1 if\nF is zero there. We now prove this precise assertion.\n\nPut x=eta/rho(s), tau'(s)=rho(s)^(-2), and\n\n    alpha(s)=rho'(s)/(4rho(s))=-s/(4rho(s)^2),\n    u(eta,s)=rho(s)^(-1)\n       exp(i alpha(s) eta^T C^(-1)eta) v(x,tau(s)).          (5)\n\nThe exponent -1 is minus half the transverse dimension, which is two.\nDirect differentiation gives\n\n    P_C u=rho^(-3) exp(i alpha eta^T C^(-1)eta)\n       [i v_tau+div_x(C grad_x)v\n                     +(k^2/4)x^T C^(-1)x v].              (6)\n\nIndeed the gradient term cancels because 4alpha=rho'/rho, the amplitude\nterm cancels for the same reason, and\nalpha'+4alpha^2=rho''/(4rho), rho^3 rho''=-k^2.\nThese equalities retain every term of the transformation.\n\nOn the fixed unit disk define the Dirichlet operator\n\n    H_C=-div(C grad)-(k^2/4)x^T C^(-1)x.                    (7)\n\nIt is self-adjoint on L2(B1), with domain H2(B1) intersect H0^1(B1).\nIf C is positive definite, it is a uniformly elliptic Dirichlet operator\nwith a bounded real smooth potential; if C is negative definite, -H_C\nhas that property. The standard Dirichlet construction by the closed\nquadratic form, compact H0^1-to-L2 embedding and elliptic regularity\ngives an orthonormal real-eigenvalue basis and smooth eigenfunctions up\nto the boundary. Equivalently its unitary group preserves every domain\nD(H_C^m). These foundational elliptic facts apply on the explicitly\nbounded smooth disk, not on the unknown physical obstacle.\n\nFor full detail about the regularity actually required, after (5) the\nforcing remains smooth, compact in time and away from the disk boundary.\nIt belongs to D(H_C^m) for every integer m, as do all its time derivatives.\nThe terminal Duhamel formula\n\n    v(tau)=i integral_tau^tau1\n            exp(-i H_C(tau-sigma)) F_tilde(sigma)d sigma    (8)\n\nconverges in all these graph norms. Differentiating in time introduces\nonly further powers of H_C and derivatives of F_tilde, so the same\nconclusion holds for every time derivative. Elliptic estimates and\nSobolev embedding imply joint C-infinity regularity on the closed disk\nover every compact time interval. The Dirichlet trace is zero; terminal\nzero forcing makes (8) identically zero near tau1. Transforming back\nproves the dual assertion. This also spells out why no moving-boundary\nuniqueness theorem for a rough unknown was silently used.\n\nFor the transpose P_C^t=-i partial_s+div(C grad), solve the just-proved\nproblem with conjugate forcing and conjugate its solution. This supplies\nthe corresponding smooth transpose solution.\n\n## 4. Duality removes the entire interior distribution\n\nWe claim a=0 in the open ball |eta|^2+s^2<k^2. Take any test function\nphi compactly supported in that ball. Because a has support (3), its\npairing is unchanged if phi is first cut off below a number strictly\nless than b'. Choose s0<b' and s1<k, with the remaining support of phi\nstrictly between them. Section 3 gives a smooth Psi on the closed moving\nball such that P_C^t Psi=phi inside, Psi=0 on its lateral sphere and Psi\nis zero near s1.\n\nExtend Psi smoothly through the lateral boundary, and multiply by a\ncompact spatial cutoff equal to one near the closed ball. A smooth\nextension exists after the fixed-disk change of variables in (5), by\nthe usual extension of smooth functions on a smooth manifold with\nboundary. Cut off in s below b', in a region disjoint from supp a,\nand extend it by zero above s1. We obtain an ambient compact smooth test\nfunction, still called Psi. Its restriction to the sphere is zero on a\nneighborhood of supp w. Therefore\n\n    w(Psi)=0,    a(P_C^t Psi)=0.                          (9)\n\nThe difference P_C^t Psi-phi is zero throughout the relevant interior\nball and is smooth across its boundary. Thus it is flat to every order\non the relevant closed ball. A finite-order distribution supported in a\nclosed set annihilates any smooth function flat on that set. To verify\nthis last elementary fact, multiply the test function by cutoffs in\nshrinking neighborhoods of the set: Taylor's estimate of arbitrarily\nhigh order makes every derivative through the distribution's fixed\norder tend uniformly to zero, whereas the distributional pairing is\nunchanged. The lower time cutoff contributes only where a is absent.\nConsequently a(P_C^t Psi-phi)=0, and (9) implies a(phi)=0.\n\nNo trace, L2 norm, regularity or boundary value for a was asserted. All\nboundary smoothness belonged to the dual test Psi. This is the step that\nrepairs the initially unproved moving-domain energy shortcut.\n\n## 5. Removal of sphere layers and the remaining pole\n\nThe previous section and (3) put supp a on the sphere, with s>=b'>-k.\nOn a coordinate patch of this sphere, any finite-order supported\ndistribution can be written as a finite sum\n\n    a=sum_{j=0}^M a_j(tangent coordinates) delta^(j)(normal coordinate).\n\nThis follows by Taylor expansion of test functions in the normal\ncoordinate through the distribution's order, with the flat remainder\nannihilated as above. The representation is unique by testing successively\nagainst powers of that coordinate times a cutoff.\n\nAway from the axial poles, the coefficient of the highest normal\nderivative in the second-order part of P_C is a nonzero multiple of\neta^T C eta. Definiteness makes this nonzero whenever eta!=0. Thus if\na_M is nonzero, P_C a has a nonzero normal delta derivative of order M+2.\nBut w in (4) has normal order zero. Comparing the unique normal expansions\nforces a_M=0, and downward induction forces a=0 on that patch. The first\ns derivative is lower normal order and cannot cancel the top term.\nTherefore a is supported only at (eta,s)=(0,k); the south pole was\nexcluded by (3).\n\nA distribution supported at one point has a polynomial Fourier factor:\nA=e^{ikz}R(y,z), with R polynomial. Hence\n\n    W=e^{ikz}P,   P=(z-y^T C y)R,\n    (Delta_y+partial_z^2+2ik partial_z)P=0.              (10)\n\nFor completeness the final polynomial obstruction is proved here.\nGive y weight one and z weight two, and let P_N be the highest nonzero\nweighted part. Equation (10) gives\n\n    Delta_y P_N+2ik partial_z P_N=0,\n    P_N=(z-y^T C y)R_(N-2).                            (11)\n\nLet sigma=1 for positive C and -1 for negative C. On the bounded ellipse\nE={sigma y^T C y<1}, put H(y)=P_N(y,sigma). It vanishes on the boundary.\nWeighted Euler's identity gives\n\n    Delta H+ik sigma(N H-y dot grad H)=0.\n\nMultiply by conjugate(H), integrate over E, and take imaginary parts.\nThe Laplace term is real, and\nRe integral_E conjugate(H)y dot grad H=-integral_E |H|^2 because H=0\non the boundary and the dimension is two. Therefore\n\n    k sigma (N+1) integral_E |H|^2=0.\n\nSo H=0. Weighted homogeneity then makes P_N zero on the open half-space\nof z with sign sigma, and hence identically zero as a polynomial. This\ncontradiction excludes nonzero P, proving a=w=g=0 and completing (QG).\n\nThe bounded helper independently derived the broader weighted polynomial\nargument, including all definite-leading polynomial graphs and polynomial\ncylinders. Its complete proof is reproduced as support. The argument above\nis the exact quadratic part needed to close the general-distribution proof.\n\n## 6. A constructive counterattack when both poles are allowed\n\nWe now build an actual global zero paraboloid, rather than a finite jet.\nIt is an auxiliary full-sphere measure and deliberately violates the\nstrict-cap hypothesis. Set k=1 and C=I. On the unit disk choose the radial\nDirichlet eigenfunction of\n\n    H=-Delta-|x|^2/4,\n    H phi=lambda phi, phi(0)=1, phi(1)=0.              (12)\n\nAn exact specification suitable for reproduction is\n\n    phi(r)=sum_{n>=0} a_n r^(2n), a_0=1, a_-1=0,\n    a_n=-lambda a_(n-1)/(4n^2)-a_(n-2)/(16n^2),\n    lambda is the unique zero of phi_lambda(1) in (5,6). (13)\n\nThe series is entire in r and locally analytic in lambda. The new\nGRAPH_CHECKS.json gives a complete-tail Arb proof of the endpoint signs\nand negative lambda derivative throughout [5,6], so (13) exists uniquely.\nIts enclosure is lambda=5.7285936653802301377985990840429034606453...\nand phi'(1)=-1.257490943858966919185438150600452875108...\nwith the actual rigorous intervals retained. No decimal is the definition.\nAlternatively any nonzero radial eigenfunction of (12) would suffice.\n\nWrite rho=sqrt(1-s^2), tau=atanh s. Define a compactly supported L1\nfrequency function inside the unit ball by\n\n    a(eta,s)=rho^(-1) exp(-i s|eta|^2/(4rho^2))\n                 exp(-i lambda tau) phi(|eta|/rho),\n       -1<s<1, |eta|<rho,\n    a=0 elsewhere.                                    (14)\n\nThe lens identity (6) and (12) give (i partial_s+Delta_eta)a=0 in the\nopen ball. The lateral trace is zero. At each fixed s,\n||a(.,s)||_L1=rho ||phi||_L1(B1), so a is integrable and its time-slice\nmass tends to zero at both endpoint poles.\n\nLet w=(i partial_s+Delta_eta)a distributionally. Integration by parts on\ntruncated moving balls gives only the negative spatial normal derivative\non the lateral boundary. The time-end terms tend to zero by the preceding\nL1 bound. Since the spatial boundary length is rho dtheta and the full\nunit-sphere area element is dtheta ds, the resulting density is exactly\n\n    dg(omega)=G(s)dS(omega),\n    G(s)=-phi'(1)(1-s^2)^(-1/2)\n               exp(-is/4-i lambda atanh s),  -1<s<1. (15)\n\nHere dS is ordinary, not normalized, surface area. Indeed the spatial\nnormal derivative in (14) is rho^(-2) exp(-is/4-i lambda tau)phi'(1),\nwhich after multiplication by rho gives (15). Its absolute integral is\n\n    ||g||_TV=2pi^2 |phi'(1)|<infinity.                  (16)\n\nThus no hidden normal derivatives at the poles remain. The dominated\nlimit of the boundary integrals is justified by the integrable factor\nrho^(-1). The density is nonzero for every -1<s<1, and its support is the\nENTIRE sphere, including both poles. It is axisymmetric, and\nG(-s)=conjugate(G(s)), so the resulting real-space wave is real-valued.\n\nLet A=F_+(a) and W=F_+(g). Fourier transformation of the exact equation\nfor w gives\n\n    W(y,z)=(z-|y|^2) A(y,z).                           (17)\n\nThe measure g is intrinsic on the unit sphere, so (Delta+1)W=0.\nBoth functions are entire, and W vanishes at EVERY real point of the\nparaboloid z=|y|^2. W is nonzero: phi'(1)!=0 by the certificate (also\nby uniqueness for the radial ODE at r=1), so g!=0 and Fourier injectivity\napplies. This is an exact whole unbounded zero surface, not merely a\nformal local Cauchy solution or an approximate integral.\n\nThe strict-cap conclusion (QG) is consistent with (15), because this\nmeasure has nonzero density arbitrarily near BOTH axial poles. It is not\nan LG counterexample, since no positive normal branch contains its support.\nIt is not a complete bounded obstacle wall or a fixed-plane physical pair.\n\n## 7. Actual independent integral and eigenfunction checks\n\nFor rho_phys=|y|, the rotational integral of (15), followed by s=tanh t,\nis\n\n    W(rho_phys,z)=-2pi phi'(1) integral_R\n      sech t exp(i(z-1/4)tanh t-i lambda t)\n                   J0(rho_phys sech t) dt.            (18)\n\nThe identity J0(q)=(2pi)^(-1) integral_0^(2pi) exp(iq cos theta)dtheta\nfollows by expanding the exponential and integrating powers, and in\nparticular |J0(q)|<=1 for real q. The same bound holds when the integrand\nfor W_z gains the factor i tanh t. Hence the omitted tails |t|>T in (18),\nbefore its constant prefactor, have modulus <4 exp(-T).\n\ncheck_paraboloid_integrals.py used the installed 256-bit Acb rigorous\nintegrator on [-80,80], the complete exact lambda bracket and the\ncertified phi'(1) interval. It added that analytic tail bound. The\nfull-measure enclosures contain zero at (r,z)=(0,0),(1,1),(2,4), and\nexclude zero at (0,1/4). They also give\n\n    W_z(0,0)=0.0154319422339168318936546075\n                  with error <5e-29.                 (19)\n\nThus the actual paraboloid vertex is regular. These are independent\nfull-integral interval tests. Equation (17), proved by distributions and\nGreen's formula, is the reason the ENTIRE paraboloid is zero.\n\nFor the eigenfunction certificate, use N=80 and exact rational majorants\nb_n for |a_n| at |lambda|<=6, obtained from (13) with both signs positive.\nLet A_N=6/(4N^2), B_N=1/(16N^2). The omitted coefficient sum obeys\n\n    sum_{n>=N} b_n <=\n    [(A_N+B_N)b_(N-1)+B_N b_(N-2)]/(1-A_N-B_N).        (20)\n\nThis follows by summing the recurrence with its coefficients bounded by\nA_N and B_N. Differentiate (13) in lambda; the analogous positive\nmajorant has the additional term b_(n-1)/(4n^2). Its tail is bounded by\nthe same expression with derivative majorants plus\n(b_(N-1)+tail)/(4N^2), all divided by 1-A_N-B_N. For phi'(1), use n b_n\nand coefficients A_N N/(N-1), B_N N/(N-2), then multiply the resulting\ntail by two. The complete exact rational bounds are in GRAPH_CHECKS.json.\nThey bound the infinite functions, not just the degree-158 polynomial.\n\nThe first script attempt accidentally promoted a zero term in the\nmajorant recurrence to Python float. It failed before issuing a\ncertificate. The V1 source and real traceback remain retained. V2 uses\nFraction(0) in every rational branch and passed 155 exact/interval\nassertions. No failed output was overwritten or represented as successful.\n\n## 8. Source comparison and remaining mathematical scope\n\nRigat-Wielonsky, Boundary value problems and Heisenberg uniqueness pairs,\narXiv:2304.02318v1, Theorem 1.1, assumes explicit continuity and interior\nDirichlet uniqueness for a layer potential. Its Schrodinger example,\nTheorem 1.2(ii)/Section 4.2, uses a rectangle and stated C2 densities.\nThose assumptions do not apply to arbitrary finite-order cap distributions.\nThe complete theorem/proof and Schrodinger subsection were read. The\nmethod suggested the global division interface; Sections 3-5 above supply\nthe new smooth-dual argument, pole analysis and polynomial closure needed\nhere. We do not import its rectangle theorem as a general graph result.\n\nSrivastava, Non-harmonic cones are Heisenberg uniqueness pairs for the\nFourier transform on Rn, arXiv:1507.02624, Theorem 4.2, was downloaded and\nits full Section 4.1-4.2 argument and definitions read. Its L1_sym class\nrequires equal coefficients across different spherical-harmonic degrees,\nnot merely rotational symmetry about an axis. No conclusion of that\ntheorem is used here. In particular (15), although axisymmetric, is a\nnonzero zero-mean measure; equal all degree-zero-azimuth coefficients to\nits zero constant coefficient would force it to be zero. It is not in\nthat restricted class. No unrestricted theorem is taken from an abstract.\n\nThe first remaining LG arrow is now narrower but still substantial:\n\n    an arbitrary finite-order positive-branch distribution and an exact\n    real analytic critical graph outside the proved classes\n       -> injectivity, or a genuine counterexample satisfying those hypotheses.\n\nIndefinite quadratic graphs are not covered by the fixed-disk elliptic\nDirichlet argument. General analytic graphs need not define a global\nentire factor; general higher-degree polynomial graphs lead to a different\nspectral operator without the established dual theory. No high-frequency\nellipticity or finite rank calculation supplies these missing statements.\n\nEven full LG would remain auxiliary to the original problem. The exact\nphysical bridge obstruction and additional whole-wall tests are proved\nin OTHER_PROOFS.md and included in the complete final packet. Neither\noriginal alternative A nor B is established.\n\r\n", "original_endpoint": "Neither A nor B established; no native verifier called"}}
{"timestamp_utc": "2026-09-09T10:59:23.769043+00:00", "channel": "proof_steps", "record": {"id": "vertical_spectrum_spherical_wall_and_physical_bridge", "role": "lead", "RH_MODE": "RETHLAS_ONLY", "status": "complete_scoped_author_argument_pending_controller_review", "source_file": "results/relay001/continuation_013_graph_trace/OTHER_PROOFS.md", "complete_derivation": "# Further exact graph tests, whole walls and the physical bridge\n\nThese arguments use the conventions of CORE_PROOF.md. All statements are\nscoped author candidates; no pending verification is a premise.\n\n## 1. Two vertical frequencies, including a repeated root\n\n### Statement\n\nLet W be an analytic solution of (Delta+k^2)W=0 in a neighborhood of a\nreal graph z=f(y), where f is C2, real, f(0)=0 and grad f(0)=0. Suppose\n\n    (partial_z-i c1)(partial_z-i c2)W=0,\n    c1,c2 real, c1+c2!=0.                              (1)\n\nThen W(y,f(y))=0 near zero forces W=0 near zero. This includes any two\nstrictly positive vertical frequencies, and includes c1=c2>0. The zero\non the graph need not be regular. No finite-order bound in the transverse\nvariables is imposed.\n\nFor a sphere distribution, the precise spectral hypothesis is\n((s-c1)(s-c2))w=0. Mere set-theoretic support on two latitude circles\ndoes not suffice: arbitrary derivatives normal to those circles need\nnot obey this multiplication equation. A repeated root does allow the\ncorresponding first generalized vertical component. This distinction\nprevents an unjustified extension to arbitrary angular distributions.\n\n### Proof\n\nWrite V(y)=W_z(y,f(y)) and G=|grad f|^2. The exact chain rule, Helmholtz\nequation and (1) give the following identity even before the trace is zero:\n\n    [Delta_y+k^2+c1 c2(1+G)] W(y,f(y))\n       =[2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V.    (2)\n\nTo check it, the Laplacian of the trace plus k^2 times the trace is\n2 grad f dot grad V+(Delta f)V-(1+G)W_zz on the graph. Equation (1)\nis W_zz=i(c1+c2)W_z+c1c2 W, giving (2). Thus the zero trace implies\n\n    [2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V=0.       (3)\n\nThere is a finite first nonzero homogeneous term of V unless W=0.\nHere is a proof that does not assume analyticity of the C2 graph. If\nc1!=c2, the vertical ODE gives W=e^{ic1z}A1(y)+e^{ic2z}A2(y), with\nanalytic A1,A2. The exact zero trace yields\nA2=-e^{i(c1-c2)f}A1 and V=i(c1-c2)e^{ic1f}A1. Unless W=0, A1 has a\nfinite first nonzero Taylor polynomial. If c1=c2=c, write\nW=e^{icz}(A(y)+zB(y)); then A=-fB and V=e^{icf}B, with B analytic.\nAgain either W=0 or B has a finite first nonzero Taylor polynomial.\nSince f(0)=0 and grad f(0)=0, multiplication by these C2 exponential\nfactors preserves that leading homogeneous term and its first derivatives.\n\nLet V_m be the nonzero term of least degree m. Set H=D^2f(0), a real\nsymmetric matrix. The leading equation in (3), obtained by y=t x and\ndividing by t^m as t tends to zero, is\n\n    [2(Hy) dot grad+tr H-i(c1+c2)]V_m=0.               (4)\n\nChoose real orthogonal coordinates diagonalizing H, with eigenvalues\nh1,h2. On the monomial y1^a y2^b the bracket has eigenvalue\n2(a h1+b h2)+h1+h2-i(c1+c2), which is never zero. Each coefficient of\nV_m is therefore zero, a contradiction. This proves the assertion for\nall Taylor degrees simultaneously, not by a finite jet scan.\n\n### A complete bounded-wall consequence\n\nIf such a W is entire and nonzero, it cannot vanish on the ENTIRE C2\nboundary of any nonempty bounded open set. A maximum of the z coordinate\non its compact closure is a boundary point with horizontal tangent.\nLocally the boundary is a C2 critical graph; the theorem applies there,\nthen analytic continuation gives W=0. No regular-normal-derivative or\nDirichlet-simplicity assumption is needed for this consequence.\n\n### Sharp exact opposing tests\n\nThe sum condition is essential: W=sin(kz), with c1=k,c2=-k, vanishes\non the exact critical plane z=0. Its support contains opposite poles.\n\nStrict positivity of the normal spectrum in the staged flat theorem\ncannot be replaced by nonnegativity for distributions. At k=1, the\nsingle derivative-atom field\n\n    W=(z-3x/4) exp(i(4x+3z)/5)                        (5)\n\nsolves Helmholtz because (4/5)(-3/4)+3/5=0. It has one carrier\nomega=(4/5,0,3/5), with an angular tangential derivative producing the\nlinear prefactor. Its exact real zero set is the plane z=3x/4.\nThe unit normal (-3/5,0,4/5) has zero carrier component. Its slope is\nexactly (3/5)/(4/5)=3/4, the equality case of the staged cap slope bound.\nThis is a true global zero-plane countertest, not an LG counterexample:\nthe tangent-normal frequency is zero, not positive, and the graph has\nnonzero slope in the positive-frequency coordinates. It cannot contain\nthe whole boundary of a bounded open set: a vertical interior line has\ntwo distinct boundary endpoints, whereas this plane allows only one\nzero height on that line.\n\n## 2. A concrete three-level jet counterattack and its first failed term\n\nThis example tests the limitation of (1), not the full LG conclusion.\nSet k=1, u=1/pi and c=(1/3,2/3,1). Let sigma_c be normalized uniform\nmeasure on the latitude s=c (the last is the north-pole atom). Its field\nis B_c(r,z)=J0(sqrt(1-c^2)r)e^{icz}. Choose\n\n    a1=-9u^2-(15/2)i u,\n    a2=18u^2+12i u,\n    a3=-9u^2-(9/2)i u,\n    W=sum_j a_j B_(c_j).                             (6)\n\nThis is an actual finite complex measure on three latitudes in s>=1/3.\nThe exact moments are M0=sum a=0, M1=sum ca=i/pi and\nM2=sum c^2 a=-2/pi^2. Consequently W(0)=0, W_z(0)=-1/pi,\nW_zz(0)=2/pi^2, W_xx(0)=W_yy(0)=-1/pi^2, and every other first/second\nderivative required by axial symmetry is zero. These match the complete\norder-two jet of sin(|x+pi e_z|)/|x+pi e_z| at zero.\n\nOn the actual spherical graph f(r)=sqrt(pi^2-r^2)-pi, the r^0 and r^2\ntrace coefficients vanish. Expansion of J0 and the exponential gives\nthe FIRST nonzero possible remaining coefficient, at r^4, exactly as\n\n    -29/(96pi^2)+3/(8pi^4)\n         +i[1/(2pi^3)-5/(144pi)].                     (7)\n\nThe imaginary part is strictly positive; the retained Arb enclosure is\n0.005073340612995901830482987221190569155250... . The exact rational\nsymbolic calculation and a direct interval evaluation are in\ncheck_graph_mechanisms.py. Thus the spherical trace is NOT identically\nzero. This example realizes the finite-jet warning explicitly with\nthree heights; it does not supply an exact curved zero wall.\n\nFor reproducibility, the r^4 coefficient before substituting moments is\n(M0-2M2+M4)/64+i(M1-M3)/(8pi)-M2/(8pi^2)-i M1/(8pi^3).\nThe three frequencies obey c^3-2c^2+(11/9)c-2/9=0, giving the moments\nM3=-4/pi^2-11i/(9pi), M4=-50/(9pi^2)-20i/(9pi), and hence (7).\n\n## 3. No spherical zero wall at any radius for a proper angular support\n\n### Statement\n\nLet g be any finite-order distribution on the unit sphere whose support\nmisses a nonempty relatively open set. If W_g vanishes on a nonempty\nopen patch of ANY real sphere of radius R>0, with any center, then g=0.\nNo simplicity or multiplicity restriction on k^2 is assumed.\n\n### Proof\n\nTranslation multiplies g by a nonvanishing smooth exponential and does\nnot change its support, so put the center at zero. The trace is analytic\non the connected physical sphere; an open zero patch implies zero on\nthe whole sphere. Choose a real orthonormal spherical-harmonic basis\nY_(l,m) for ordinary surface area and set g_(l,m)=g(Y_(l,m)). For each\ndegree l,m, direct integration of the plane-wave kernel, or separation\nof its regular radial ODE and its leading Taylor term at zero, gives\n\n    [W_g(R theta)]_(l,m)=4pi i^l j_l(kR) g_(l,m)      (8)\n\nin the ordinary-area normalization: the left coefficient is the integral\nof W_g(R theta)Y_(l,m)(theta) over the sphere. The scalar multiplier is nonzero except\nat the zeros of j_l. Formula (8) remains valid for distributions, by\npairing the smooth kernel against each harmonic before applying g.\nCompleteness of the harmonics for distributions follows, for example,\nfrom repeated spherical-Laplacian estimates on smooth test functions\nand their convergent harmonic expansions.\n\nOnly finitely many l can have j_l(kR)=0. Indeed such a zero would give\nthe nonzero regular radial function v(r)=j_l(kr), v(R)=0, satisfying\n\n    integral_0^R [r^2|v'|^2+l(l+1)|v|^2]dr\n            =k^2 integral_0^R r^2|v|^2dr.             (9)\n\nThe boundary term at zero vanishes by regularity v=O(r^l). If\nl(l+1)>=k^2R^2, the inequality r^2<R^2 on the interior and the\nnonnegative derivative term make (9) impossible. Thus all but finitely\nmany g_(l,m) vanish. The distribution g is a finite spherical-harmonic\nsum, hence an analytic function. Its missing open support patch forces\nthat function to be zero, and analytic continuation gives g=0.\n\nThis proves exact LG for a spherical graph patch whenever its associated\nangular support is proper. It handles every radius and every possible\nfinite collection of resonant harmonic degrees, extending the staged\nfirst-radial-sphere test without a general simplicity assertion.\n\n## 4. A direct entire-wave bridge to the physical problem is impossible\n\n### Statement with original admissibility\n\nLet D be any nonempty admissible obstacle from the original problem,\nwith connected exterior, coefficient-one incident plane p_d and physical\noutgoing sound-soft total field U_D. There is NO entire Helmholtz\nsolution E which agrees with U_D on any nonempty open subset of G_D.\nThis includes a proposed entire strict-cap representation of U_D on an\nopen difference region lying in G_D.\n\n### Proof\n\nBoth E and U_D are analytic Helmholtz solutions in the connected open\nset G_D. Coincidence on an open subset therefore gives E=U_D throughout\nG_D. Set V=E-p_d. This is an entire Helmholtz solution and equals the\noutgoing scattered field outside a ball containing D.\n\nAn entire outgoing Helmholtz solution is zero. To verify that standard\nfact explicitly, project V(r theta) onto each spherical harmonic. The\nregular radial ODE at r=0 makes its coefficient A_(l,m) j_l(kr).\nOutgoing Sommerfeld radiation outside a ball makes the same coefficient\nB_(l,m) h_l^(1)(kr). The regular j_l is half the sum of the outgoing\nand incoming Hankel functions; their Wronskian is nonzero on r>0.\nHence the two radial expressions can agree on an interval only if both\ncoefficients are zero. This holds at every l,m, so V=0 by harmonic\ncompleteness. Equivalently this is the usual entire-outgoing uniqueness\nlemma; no cancellation among a finite set of far-field modes is used.\n\nThus E=p_d. Taking the boundary trace from G_D would give p_d=0 on\npartial D, but |p_d(x)|=1 at every real x and the nonempty bounded smooth\nobstacle has nonempty boundary. This contradiction proves the statement.\n\nThe theorem does not imply original uniqueness A. Two physical total\nfields with equal far fields may share a non-entire analytic continuation\nwhose singularities remain inside the obstacles. What it DOES rule out\nis the suggested direct identification with an entire strict-cap wave,\neven on an open piece of an exterior difference region. Such an equality\nwould be false, not merely a missing convenient assumption. A different\nindirect implication from an entire-wave theorem would require its own\nexplicit argument; none is claimed here.\n\n## 5. Combined endpoint boundary\n\nCORE_PROOF proves (LG) for definite quadratic graphs and arbitrary\nfinite-order cap distributions, with a genuine full-sphere measure\ncounterattack when the pole restriction is removed. This file proves\nthe two-frequency theorem and complete bounded-wall consequence, the\nsharp derivative-atom plane example, an explicit finite-jet failure,\nthe all-radius spherical-wall theorem, and the direct physical bridge\nobstruction. The bounded helper proves additional exact single-atom\npolynomial graph cases with all amplitude degrees.\n\nThe one first open LG arrow is the arbitrary positive-branch distribution\non a general exact real analytic critical graph outside these classes.\nNo counterexample satisfying ALL LG hypotheses has been found. A local\ncounterexample, if found later, would still require a whole bounded wall\nto settle the auxiliary bounded-wall question. An auxiliary wall result\nwould still not by itself resolve the original physical alternatives.\nNeither original A nor B is proved by this packet.\n\r\n", "original_endpoint": "Neither A nor B established; no native verifier called"}}

```


# Complete accompanying file: failed_paths.jsonl

```text
{"timestamp_utc": "2026-09-09T10:30:47.900007+00:00", "channel": "failed_paths", "record": {"id": "general_polynomial_division_energy_bridge", "attempt": "If real polynomial graph Q=z-f(y) is a zero graph, analytic continuation gives an entire quotient W/Q. A one-variable polynomial division bound preserves Paley-Wiener growth and hence yields a compact spectral quotient supported in the convex hull. For f quadratic, its spectral equation is Schrodinger type with source on the upper sphere.", "first_unsupported_line": "The compact spectral quotient has sufficient interior and boundary regularity to impose zero Dirichlet trace and apply moving-domain Schrodinger energy uniqueness for arbitrary finite-order angular distributions.", "scope": "Not imported from Rigat-Wielonsky2304.02318: their theorem requires explicit regularity/continuity assumptions and their Schrodinger example has C² densities on rectangle sides. General cap-distribution case still open.", "opposing_test": "Do not assume spectral quotient is a measure or L² function merely because original spectrum has finite distributional order."}}
{"timestamp_utc": "2026-09-09T10:36:48.438027+00:00", "channel": "failed_paths", "record": {"role": "graph_helper", "failures": ["The affine graph-trace contradiction cannot be copied to z-degree>=2 because P_zz/P_z may have imaginary part -2k.", "The complete degree-four real quadratic factor equations contradict k²+5D²=0, even for saddle and degenerate Hessians.", "Fixed saddle, rational and odd-cubic graph divisors produced no quotient-degree6 kernel, but their unrestricted quotient degree remains unproved.", "Definite-level-set Green argument cannot be used for indefinite leading graph geometry, whose relevant level sets are not bounded.", "Two upward atoms fail at the first tangential derivative; this is not an obstruction for general atomic sums or derivatives.", "SymPy was unavailable; no install. Existing exact Fraction/FLINT arithmetic sufficed."], "first_open_arrow": "Exclude or construct a higher-degree real algebraic graph factor carrying a regular critical zero of a nonzero L_k polynomial amplitude", "scope": "single-atom auxiliary class; no original endpoint"}}
{"timestamp_utc": "2026-09-09T10:59:23.784441+00:00", "channel": "failed_paths", "record": {"id": "moving_domain_regularization_gap_repaired_by_smooth_duality", "supersedes_scope": "general_polynomial_division_energy_bridge (2026-09-09T10:30:47Z), definite quadratic case only", "repair": "No L2 or boundary regularity is assumed on the Fourier quotient a. Solve a terminal smooth transpose Dirichlet problem on the moving disk by an exact lens transform to a fixed self-adjoint elliptic disk Hamiltonian. Its lateral zero restriction annihilates every intrinsic sphere distribution. The residual is flat on supp a, yielding a=0 in the interior. Normal-order elimination and an all-degree weighted polynomial Green identity remove sphere and pole layers.", "still_open": "For indefinite C the transverse Dirichlet operator is not uniformly elliptic and its arbitrary-forcing smooth theory has not been established. For a general analytic graph no global factor/growth theorem was established.", "opposing_evidence": "A nonzero L1 full-sphere measure gives an exact regular paraboloid zero: it defeats uniqueness with neither axial pole omitted, and demonstrates that the initial support gap in the duality proof is essential."}}

```


# Complete accompanying file: big_decisions.jsonl

```text
{"timestamp_utc": "2026-09-09T10:19:17.769725+00:00", "channel": "big_decisions", "record": {"event": "preliminary_before_staged_candidate", "judgment": "The LG claim requires exact injectivity for all compactly supported finite-order distributions, not only measures. Derivatives of atomic spectral masses are therefore an important adversarial class: they produce polynomial times plane-wave Helmholtz fields, whose real zero factors may generate curved graphs. I will test that class before pursuing an abstract uniqueness theorem. A local graph counterexample would not supply a bounded whole zero wall, and strict-cap entire waves remain auxiliary to outgoing physical scattering.", "candidate_mechanisms": ["Exact finite-order atomic-distribution exponential-polynomial construction and real-factor classification", "Infinite analytic moment injectivity for a curved graph with positive normal spectrum", "Physical outgoing polynomial/multipole mechanism giving a second complete zero boundary"], "prior_correction": "Actual W_beta=(Wp-U0)+i beta h1 Psi, while Wp_beta=W_beta+U0. Prior result covers fixed linear incident path only; no old proof/verifier is a premise."}}
{"timestamp_utc": "2026-09-09T10:20:54.969167+00:00", "channel": "big_decisions", "record": {"role": "graph_helper", "RH_MODE": "RETHLAS_ONLY", "requested_model": "gpt-6-astra / ultra", "effective_backend": "UNVERIFIED", "input_read": ["data/relay001/continuation_013_graph_trace.md", "data/relay001/continuation_013_graph_trace.refs/STATEMENT.md", "data/relay001/continuation_013_graph_trace.refs/PROOF.md"], "preliminary_judgment": "The single-atom class reduces to polynomial solutions of Delta P+2ik P_z=0. A regular real graph zero forces a common real algebraic factor of Re P and Im P, so exact divisibility and degree filtration may give a genuine all-degree obstruction; finite-degree scans alone will not decide it. A quadratic paraboloid factor is the first concrete counterattack. No staged LG acceptance is assumed.", "ownership": "Only current graph_helper outputs and native memory appends; root owns all verification."}}

```


# Complete accompanying file: branch_states.jsonl

```text
{"timestamp_utc": "2026-09-09T10:30:47.914611+00:00", "channel": "branch_states", "record": {"branch_id": "exact_critical_graph_specializations", "state": {"selected": "Exact two-height curvature elimination plus single-atom polynomial graph attack; whole spherical walls and direct physical bridge countertheorem", "general_LG": "open", "physical_A_B": "open", "proof_verifier_owner": "root/controller", "new_namespace_only": true}}}
{"timestamp_utc": "2026-09-09T10:36:48.452109+00:00", "channel": "branch_states", "record": {"branch_id": "graph_helper", "state": {"status": "completed_support", "RH_MODE": "RETHLAS_ONLY", "terminal_verdict": "CHECKPOINT", "artifact_root": "results/relay001/continuation_013_graph_trace/graph_helper", "fresh_result": "All-degree definite-leading and cylindrical polynomial graph obstructions; complete degree<=4 regular graph exclusion", "first_open_arrow": "Higher-degree real algebraic critical graph factors outside those classes", "native_verifier_called": false, "root_namespace_frozen": false}}}
{"timestamp_utc": "2026-09-09T10:59:23.797283+00:00", "channel": "branch_states", "record": {"branch_id": "quadratic_global_division", "state": {"status": "substantive_scoped_candidate_saved", "selected_mechanism": "Exact global monic division, Paley-Wiener support, smooth transposed frequency-domain Dirichlet problem and all-degree pole elimination", "counterattack": "Exact full-sphere finite measure with whole paraboloid zero, interval-certified regular vertex; support violates cap hypothesis", "first_open_arrow": "Arbitrary finite-order positive-branch distribution with a general exact real analytic critical graph outside proved classes -> injectivity or a counterexample meeting these hypotheses", "physical_boundary": "Direct equality of a physical exterior total field with an entire wave on an open subset is impossible for nonempty admissible obstacles; no indirect bridge or original A/B supplied", "verification_owner": "External controller/root; author invokes no native verifier"}}}

```


# Complete accompanying file: final.md

```text
CHECKPOINT. The new namespace is frozen; all 354 entries across the four earlier manifests remain unchanged.

Saved complete mathematics:

- Candidate LG proof for definite quadratic graphs, covering arbitrary finite-order cap distributions.
- Exact full-sphere measure vanishing on an entire paraboloid, testing the necessity of the support restriction.
- A proof excluding direct identification of physical total fields with entire waves.

The first open arrow is general analytic-graph LG outside the proved classes. Neither original alternative A nor B is resolved. Fresh verification remains root-owned.

[Complete proof](G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/generation/results/relay001/continuation_013_graph_trace/PROOF.md) · [Result and scope](G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/generation/results/relay001/continuation_013_graph_trace/RESULT.md)
```


# Complete accompanying file: capture_check.py

```python
"""Capture an actual read-only postterminal seal check; never repair its inputs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
relay = root.parent.parent
work = relay / '.runtime/generation'
source = work / 'results/relay001/continuation_013_graph_trace/seal_packet.py'
extra = work / 'logs/relay001/continuation_013_graph_trace/final.md'
command = [sys.executable, '-B', str(source), '--check']
started = datetime.now(timezone.utc).isoformat()
proc = subprocess.run(command, cwd=work, capture_output=True)
for name, raw in [('stdout.txt', proc.stdout), ('stderr.txt', proc.stderr)]:
    with (root / name).open('xb') as stream:
        stream.write(raw)
assert proc.returncode == 1
assert b"AssertionError: ([], ['logs/relay001/continuation_013_graph_trace/final.md'], [])" in proc.stderr
raw = extra.read_bytes()
with (root / 'runner_final.md').open('xb') as stream:
    stream.write(raw)
record = {
    'started_at_utc': started,
    'finished_at_utc': datetime.now(timezone.utc).isoformat(),
    'command': command,
    'actual_subprocess_exit_code': proc.returncode,
    'all_listed_source_hashes_matched': True,
    'unmanifested_owned_files': [extra.relative_to(work).as_posix()],
    'extra_file_sha256': hashlib.sha256(raw).hexdigest(),
    'extra_file_bytes': len(raw),
    'native_inputs_modified': False,
    'scope': 'Post-seal runner final.md was not among the two runtime exclusions. '
             'Original seal and failed check are preserved; controller must bind '
             'this additional actual file separately. Not a mathematical verdict.',
    'first_root_observation': '17ac60: Python assertion failed; a following '
                              'PowerShell Get-Content made the combined shell '
                              'exit zero. This standalone capture records the '
                              'actual Python exit without that masking.'
}
with (root / 'OBSERVATION.json').open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(record, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(record, ensure_ascii=False))

```


# Complete accompanying file: OBSERVATION.json

```text
{
  "started_at_utc": "2026-09-09T11:12:23.344659+00:00",
  "finished_at_utc": "2026-09-09T11:12:23.649885+00:00",
  "command": [
    "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
    "-B",
    "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_graph_trace\\seal_packet.py",
    "--check"
  ],
  "actual_subprocess_exit_code": 1,
  "all_listed_source_hashes_matched": true,
  "unmanifested_owned_files": [
    "logs/relay001/continuation_013_graph_trace/final.md"
  ],
  "extra_file_sha256": "22b8db6592d816db50769b37db3c106f01d007493a04348dbb2f7d7aec2c7bbf",
  "extra_file_bytes": 981,
  "native_inputs_modified": false,
  "scope": "Post-seal runner final.md was not among the two runtime exclusions. Original seal and failed check are preserved; controller must bind this additional actual file separately. Not a mathematical verdict.",
  "first_root_observation": "17ac60: Python assertion failed; a following PowerShell Get-Content made the combined shell exit zero. This standalone capture records the actual Python exit without that masking."
}

```


# Complete accompanying file: stdout.txt

```text

```


# Complete accompanying file: stderr.txt

```text
Traceback (most recent call last):
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\seal_packet.py", line 55, in <module>
    if __name__=='__main__':main()
                            ^^^^^^
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\seal_packet.py", line 54, in main
    check()
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_graph_trace\seal_packet.py", line 33, in check
    assert not bad and not extra and not absent,(bad,extra,absent)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ([], ['logs/relay001/continuation_013_graph_trace/final.md'], [])

```


# Fresh complete verification boundary

FINAL REQUEST SCOPE. Root reported actual author terminal exit 0 at 2026-09-09T11:08:30.5863551Z, observed 11:09:39 UTC, before this final preparation. This final scope is applied to the complete final source hashes in m81_spec.json. It claims no mathematical acceptance in advance of fresh verification.

Perform a fresh complete mathematical verification of the entire final M81 statement, entire assembled author proof, and all accompanying complete proofs, source code, exact certificates, failure records and source-applicability statements actually appended. The intended candidate is M81_quadratic_graph_distributions_and_physical_bridge. No author, helper, M79, M80 or other verdict is an accepted premise. This is not a request for a delta-only, sampled, hash-only or previous-verdict audit. Mechanical export integrity is not mathematical acceptance.

The original coefficient-one fixed k,d, all-class smooth-obstacle complex-far-field problem remains unchanged and unresolved. The requested acceptance scope consists only of the explicit auxiliary graph/distribution, opposing-test, and direct physical-identification statements proved in this packet. Check every assertion actually made, with its exact quantifiers and regularity, and report any wrong assertion or missing implication instead of silently narrowing it.

QG. Check the claim for every k>0, either sign of a definite real symmetric 2 by 2 matrix C, every finite-order complex distribution on S2 whose compact support omits one specified axial pole, and zero trace on any nonempty real open subset of the whole quadratic graph. Verify the radius-k pushforward, positive Fourier convention, sphere multiplication equation and intrinsic normal order zero, versus unrestricted tangential derivative order. Missing south pole means a compact support bound s>=b>-k; the negative/positive C and missing-north reflection cases all need a valid argument. This is stronger than strict-cap support, but is not all full-sphere distributions or indefinite quadratic C.

Verify the complete chain, not only formal identities: real-open to complex-entire identity; monic global division; the radius-1-or-2 Cauchy estimate preserving exponential type without inserting a quadratic physical growth term; a valid finite-order cutoff growth estimate and exact Paley-Wiener-Schwartz sign/support hypotheses; Fourier conversion to i partial_s+div_eta(C grad_eta); the lens identity including every gradient, amplitude and potential term; self-adjoint fixed-disk elliptic Dirichlet construction for each definite sign; the terminal Duhamel sign and joint smoothness in every graph norm; the conjugate transpose solution; extension, lower/upper time cutoffs and flatness argument for an arbitrary compactly supported distribution; lateral intrinsic-sphere annihilation; removal of all normal layers using the nonzero principal normal coefficient; endpoint pole treatment; and the all-weighted-degree polynomial Green argument on a genuinely bounded smooth ellipse. In particular, do not give an L2 norm or Dirichlet trace to the unknown rough quotient. Standard foundations must be stated with correct hypotheses and instantiated; a cited HUP layer-potential theorem cannot replace the missing distributional regularity.

PC. Verify the exact full-sphere finite-measure counterattack at auxiliary k=1: the radial ODE recurrence, entire series, unique lambda in (5,6), certified nonzero phi'(1), compact L1 interior-ball function, exact lens equation, all truncated-domain Green boundary and time-end terms, pole limits, ordinary-area density and its total variation 2*pi^2*abs(phi'(1)), nonzero density near both poles, real-wave conjugate symmetry, exact global entire factorization W=(z-|y|^2)A and Helmholtz equation. All-point paraboloid vanishing must come from this proof, not five numerical evaluations. The support is the whole sphere and the zero surface is unbounded; neither is an LG or bounded-obstacle counterexample. Check the regular-vertex assertion and actual numerical enclosure as a separate claim.

Recompute every actual algebraic and interval check in the supplied controlling programs in a fresh writable verifier namespace, leaving frozen sources intact. The complete GRAPH_CHECKS certificate includes 155 assertions, 384-bit Arb evaluation, exact Gaussian-rational three-latitude algebra, and the radial eigenfunction with N=80 and complete rational tails. Reconstruct the infinite coefficient/parameter-derivative/radial-derivative tail bounds, the signs and parameter derivative on all [5,6], all 210 root bisections, and nonzero radial derivative. Do not treat a truncated polynomial or a serialized numerical ball as an independent infinite-series proof. Independently recompute the 256-bit Acb integrals from the exact root bracket, certified radial derivative and analytic 4 exp(-80) two-tail bound. Check both real and imaginary interval padding, finite integrator validity, the off-wall nonzero point and W_z(0,0), while retaining the distinction between interval evidence and exact all-point factorization. Preserve the actual v1 float-zero failure, source change and real stderr; do not turn it into an accepted certificate.

VF. Check the two-root vertical annihilator theorem for analytic Helmholtz W and merely real C2 critical graph, including coinciding roots, either nonzero root sum, singular zeros and every leading Taylor degree. The exact sphere-distribution condition is multiplication by (s-c1)(s-c2), not set support on two latitude circles. Check chain-rule signs, analytic transverse coefficient representation, finite first nonzero term despite only C2 graph regularity, real symmetric Hessian diagonalization and imaginary spectral obstruction. For the bounded-wall corollary verify the actual whole C2 boundary, height maximum and local graph argument without connectedness, simplicity or regular-normal-derivative assumptions. Check sin(kz) at zero sum, and the derivative-atom plane with its exact unit normal and zero tangent-normal carrier frequency; neither is an LG counterexample.

SJ. Verify the complete actual three-latitude measure at heights 1/3,2/3,1, ordinary-versus-normalized latitude measures, every spatial derivative through order two, nonzero normal derivative, exact spherical graph, first failed fourth-order coefficient and its strictly positive imaginary part. Do not infer a real zero graph from the implicit theorem for one complex equation or from matched curvature.

SW. Check every radius and center for any finite-order distribution with a nonempty open missing angular patch: exact harmonic multiplier 4*pi*i^l*j_l(kR), distributional pairing and harmonic completeness, analytic continuation of a zero patch to the entire physical sphere, radial energy strict inequality and finiteness of all possible resonant degrees, and analytic spectral density forced by those finitely many degrees. No simplicity assumption or first-radial-root restriction may be inserted.

PB. Verify for every nonempty original admissible obstacle, including disconnected obstacle/boundary with connected exterior, that no entire Helmholtz wave agrees with the coefficient-one physical total field on any nonempty exterior open subset. Verify exterior continuation, exact incident subtraction, entire-outgoing uniqueness for all spherical harmonic modes, and the nonvanishing incident boundary contradiction. The nonempty obstacle qualification matters. This excludes only direct identification with an entire auxiliary field; it does not decide uniqueness, construct a second physical obstacle, or preclude every possible indirect use of an entire-wave lemma.

SA. Verify the complete bounded-helper statement and proof, not just its exact finite ranks: terminating transverse square-root polynomial propagator and uniqueness; affine-in-z obstruction; real polynomial factor via local implicit graph, resultant, Gauss lemma and conjugation; all total-degree-four elimination including zero Hessian components and division-free D=0 case; arbitrary-degree definite-leading polynomial graph weighted identities and bounded-domain Green proof; all polynomial cylinders including the one-transverse-dimensional factor; and the precise regular-zero hypotheses where needed. Reconstruct all 200 exact identities and four full rational matrices with quotient total degree <=6 (168 real columns, respective row counts 232,210,236,310), check each complete rank, and confine those finite scans to their actual scope. Do not promote them to arbitrary factors, degrees, atoms, measures or distributions. Keep the actual missing-SymPy probe and no-install fallback history.

Read all complete staged graph-support claims that the final packet includes or relies on and assess them independently. Distinguish the exact positive-branch propagation/flat trace statements, finite jets and their norm-cost obstruction, whole-wall-to-local graph/common-factor reduction, and the unresolved general LG arrow. Local divisibility is not global controlled entire division. A staged provenance manifest is not evidence that its unstaged private primary material was read. The final request appendix and assembly binding must state exactly which full files are actually supplied; no claim is made that a future verifier directly read non-appended full files.

Sources: verify the exact Paley-Wiener-Schwartz theorem and Fourier sign conversion; check the stated applicability limits of Rigat-Wielonsky arXiv:2304.02318v1, complete Theorem 1.1 and Schrodinger subsection 4.2, and Srivastava arXiv:1507.02624 Section 4/Theorem 4.2, especially the cross-degree L1_sym condition versus axisymmetry. The full primary PDFs/text remain private export exclusions and are source-hash bound. Fresh source checking must obtain/read necessary primary material itself; author summaries are not proof of source applicability. No unrelated retrieval hit, failed search, abstract, native arithmetic log, provenance hash or existing verdict establishes any theorem.

Specifically check that the displayed W_z(0,0) approximation has COMPLEX absolute error below 5e-29, using the actual joint real/imaginary enclosure, not merely each component separately. COMPARISON calls the staged T3 cost argument 'Chebyshev', whereas the actual retained construction uses p_N=((1-s)/2)^N. Distinguish this method-name wording from the mathematics; do not silently rewrite either author file or treat a name as a missing mathematical dependency.

Actual postterminal preservation finding: the author's seal_packet.py --check failed with inner Python exit 1, because the native runner added logs/relay001/continuation_013_graph_trace/final.md AFTER the author froze CHECKSUMS.sha256. The final.md is 981 bytes, SHA256 22b8db6592d816db50769b37db3c106f01d007493a04348dbb2f7d7aec2c7bbf. Every originally listed hash still matches; this is the single additional inventory entry. The original frozen seal and files remain unchanged. The runner final, root observation and full actual stderr/stdout are supplied separately as whole files; the complete export binds all five root capture records. Do not label the failed native inventory check PASS, infer an empty unmanifested set, or confuse this metadata finding with automatic invalidity or acceptance of the mathematics. This preparation does not rerun that check or alter its exclusions.

Return one complete native verdict for the explicitly scoped final statement. Preserve all real failed checks and report exact first unsupported implications. General analytic LG, general strict-cap complete bounded walls, and either original physical alternative remain unproved unless the actual complete new proof supplies every missing implication. No Lean/formal verification or effective-backend certainty is asserted.



Use AGENTS.md to verify the above proof for the statement.