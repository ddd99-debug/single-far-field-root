# Full proof for the selected component-pressure theorem

The selected claims are (A)-(B) in the frozen statement. The following complete author proof proves them as Lemmas 2-5. Its other stress and translation lemmas are included as contextual complete derivations, not as claims of original uniqueness. No reviewer verdict is a premise. The full needed regularity/Rellich foundations are reproduced afterward.

# C087 A1 — complete-wall stress, exact plane-wave sign, and a physical localization obstruction

RH_MODE=RETHLAS_ONLY. Exposure: HISTORY_AWARE NEW_CONTEXT. Configured role: gpt-6-astra / ultra; effective backend UNVERIFIED. This is AUTHOR_RESEARCH, not an independent verification return. Original whole problem: UNRESOLVED.

All normals point from material into its actual fluid. All fields below are evaluated only in their true exteriors, or are explicitly zero-extended through their own solids. The diagnostic construction is an actual unmatched physical configuration, not an original same-data counterpair.

## Definitions and dependency boundary

Fix the original k>0 and d in S², and p(x)=exp(ik d·x), with coefficient exactly one. For every admissible nonempty D, put G=R³\closure(D), U=p+s, Gamma=boundary(D), and q=partial_nu U. Use the far-field convention s(r theta)=exp(ikr) f(theta)/r+O(r^-2). A fixed different common convention merely rescales the corresponding f formulas.

We use original-wall smooth Dirichlet regularity; Lipschitz zero extension; real analyticity and continuation for constant-coefficient Helmholtz; outgoing Rellich uniqueness and the differentiated far-field expansion. Their full carrying arguments were read in phase_080/SUBMITTED_PROOF_REQ1.md, lines 719–766 (F1–F3), not a verifier verdict. The signed-source proof at lines 658–692 was also read. For clarity, the needed statements are:

* U and its first derivatives are smooth from the fluid side of every original C-infinity wall. W=U on G and W=0 on closure(D) is locally Lipschitz and (Delta+k²)W=q dS_Gamma.
* A distributional homogeneous Helmholtz solution is smooth and real analytic in its open domain; vanishing on a nonempty open subset of a connected domain forces it to vanish there.
* An outgoing solution outside a ball has the displayed far-field expansion and grad s=ik theta exp(ikr)f(theta)/r+O(r^-2), uniformly in theta. Zero far field forces it to vanish outside the ball, and then throughout each connected legal continuation domain.
* In a connected smooth exterior, an outgoing homogeneous Helmholtz field with zero complete Dirichlet trace is zero. This follows from the imaginary Green identity, the outgoing expansion, Rellich and continuation.

The fixed original direct problem supplies existence of each physical field used below. No field is extended as a homogeneous solution through its material.

P. A. Martin, “Quadratic quantities in acoustics: Scattering cross-section and radiation force,” Wave Motion 86 (2019), 63–78, DOI 10.1016/j.wavemoti.2018.12.009, paper_id=Martin2019-WaveMotion86-63, theorem_id=equations (15)–(16) and Section 3.2, arXiv id=not identified, supplies a primary comparison for stress conservation. Its definitions and derivation in Sections 2.2–3.2 were downloaded and read. Martin's acoustic stress is minus a positive dimensional constant times the mathematical tensor used here. We use no radiation-force formula as a black box: every needed identity is proved below.

# Lemma 1. Distributional complete-wall stress and joint multiplier identity

## statement

For a complex scalar Helmholtz field v define the real symmetric matrix

T(v)=2 Re(grad v tensor grad conjugate(v))-(|grad v|²-k²|v|²)I.

For an actual original field, its zero-extended tensor T(W), defined through weak first derivatives of W, satisfies

div T(W)=|q|² nu dS_Gamma.                                             (1)

For a hypothetical unchanged original same-data pair D1,D2, define W_j by its own zero extension and S=T(W2)-T(W1). Then S is a bounded, compactly supported tensor field, and

div S=|q2|² nu2 dS_Gamma2-|q1|² nu1 dS_Gamma1.                          (2)

Consequently every smooth vector field X, with no support restriction because both sides of (2) have bounded support, obeys

integral_Gamma2 |q2|² X·nu2 - integral_Gamma1 |q1|² X·nu1
   = -integral_R3 S:DX.                                               (3)

In particular the two complete pressure vectors P_j=integral_Gammaj |q_j|² nu_j and the two complete pressure torques M_j=integral_Gammaj x cross nu_j |q_j|² are equal.

The dilation identity is

integral_Gamma2 (x·nu2)|q2|²-integral_Gamma1 (x·nu1)|q1|²
 = -2k² integral_R3 (|W2|²-|W1|²).                                    (4)

The right-hand integrands in (3) and (4) are compactly supported differences; individual total-field integrals over all R³ are not asserted finite.

## proof

Write T_ab=2 Re(partial_a v conjugate(partial_b v))-(sum_c |partial_c v|²-k²|v|²)delta_ab. Differentiate and sum b. The terms containing mixed derivatives cancel, leaving

sum_b partial_b T_ab=2 Re(partial_a v conjugate(Delta v+k²v))=0

in an actual fluid region. On a complete physical Dirichlet wall, tangential derivatives of U vanish, so grad U=q nu and U=0. Therefore

T(U)|_Gamma=|q|²(2 nu tensor nu-I),   T(U)nu=|q|²nu.                    (5)

For a compactly supported smooth vector test X, integrate by parts only in G. The outward normal of G at its inner material wall is -nu. Thus

-integral_G T(U):DX=integral_Gamma T(U)nu·X
                  =integral_Gamma |q|²nu·X.

The zero extension of T(U) equals T(W) almost everywhere because grad W equals grad U in G and zero in D. This proves (1), including its sign, without any rough-boundary integration.

Equal original far fields imply U1=U2 only in E, the unbounded connected common exterior. Therefore their first derivatives, and hence S, agree with zero there. E contains the complement of a ball containing both solids. Thus S has compact support in R³\E. In every bounded common-fluid component H, the actual retained value is T(U2)-T(U1); it is not set to zero. Subtracting (1) proves (2), and distributional testing proves (3). A cutoff equal to one near the compact supports justifies an arbitrary smooth X.

For X constant, DX=0, giving P1=P2. For X=a cross x, DX is skew-symmetric, whereas S is symmetric, giving M1=M2. For X=x, DX=I. In a large ball on whose outer sphere the two fields agree, ordinary Green identities in the two original truncated smooth exteriors give

integral (|grad W2|²-|grad W1|²)
 = k² integral (|W2|²-|W1|²).                                        (6)

Indeed each inner-wall term is zero because its own value trace is zero; the outer sphere terms cancel because both the values and derivatives agree there. Since tr T(v)=-|grad v|²+3k²|v|² in three dimensions, (6) gives integral tr S=2k² integral(|W2|²-|W1|²). This proves (4).

All original material components and all original source measures remain. On a coincident wall the two actual signed measures are combined; neither is erased sourcewise. QED.

## scope and first hazardous inference

These identities are conservation laws. They do not themselves force S=0 or the pressure-source difference to vanish. In fact (5) has eigenvalues |q|²,-|q|²,-|q|² whenever q is nonzero. Positivity of the tensor is already false at a genuine physical wall.

# Lemma 2. A strict whole-obstacle sign that uses the exact unit plane wave

## statement

For every nonempty admissible D and its actual coefficient-one plane-wave field,

P_D := integral_Gamma |q|²nu
     = 2k² integral_S² (theta-d)|f(theta)|² dtheta.                    (7)

In particular d·P_D<0.

## proof

Use the stress and current of the scattered field s alone. Since div T(s)=0 in G, a truncated-exterior divergence theorem and the outgoing expansion give

integral_Gamma T(s)nu=lim_(R to infinity) integral_S_R T(s)theta
                    =2k² integral_S² theta|f(theta)|².               (8)

The scalar term (|grad s|²-k²|s|²) is O(R^-3), so its integrated contribution tends to zero. The leading tensor term is 2k²|f(theta)|² theta tensor theta/R². No plane-wave/outgoing stationary-phase exchange is used.

The current J(s)=Im(conjugate(s) grad s) is divergence-free. Thus

integral_Gamma Im(conjugate(s) partial_nu s)
    =k integral_S² |f|².                                             (9)

On the whole physical wall, s=-p and grad s=q nu-ik p d. As |p|=1,

Im(conjugate(s) partial_nu s)
 =-Im(conjugate(p)q)+k(d·nu).

Because Gamma is the entire boundary of a bounded smooth material set, integral_Gamma nu=0 component by component. Hence (9) yields

Im integral_Gamma conjugate(p)q=-k integral_S² |f|².                   (10)

Direct boundary algebra gives

T(s)nu
 =|q|²nu +2k²(d·nu)d-2k Im(conjugate(p)q)d.                           (11)

For verification of the cross-term sign, put z=conjugate(p)q. Then
|grad s|²-k²|s|²=|q|²-2k Im(z)(d·nu), and
2 Re(grad s conjugate(partial_nu s))
 =2|q|²nu-2k Im(z)[(d·nu)nu+d]+2k²(d·nu)d.
Subtracting the first scalar times nu yields (11).

Integrate (11), substitute (10), and compare with (8). This proves (7).

If d·P_D=0, the nonnegative continuous function (1-d·theta)|f(theta)|² has zero integral. It follows that f vanishes off {d}, and continuity gives f=0 everywhere. Rellich makes s=0 throughout connected G, so the boundary condition gives p=0 on Gamma. But p never vanishes and D is nonempty. This is impossible. QED.

## limitation

Equation (7) is for the complete obstacle. It does not assign the same sign to a selected wall component, to an active source support, or to a hypothetical defect. Such a component is illuminated by the original plane wave plus the fields scattered by all other material. Lemmas 3–5 provide an exact actual-geometry test of that localization.

# Lemma 3. The explicit outgoing Dirichlet Green kernel for a background ball

## statement

Fix R>0 and D0=B_R(0). For x,y outside closure(D0), define Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|). There exists an outgoing kernel G_R=Phi_k-H_R, with H_R smooth near every (z,z) with |z|>R, such that

(Delta_x+k²)G_R(x,y)=-delta_y(x),   G_R(x,y)=0 for |x|=R.

One explicit expression is, with r=|x| and rho=|y|,

H_R(x,y)=ik sum_(l=0)^infinity [(2l+1)/(4pi)]
 [j_l(kR)/h_l^(1)(kR)] h_l^(1)(kr) h_l^(1)(k rho)
 P_l(xhat·yhat).                                                     (12)

The series and every fixed spatial derivative converge locally uniformly for r,rho>R.

## proof

The spherical Bessel functions j_l and y_l are the regular and singular real solutions of
t²v''+2tv'+[t²-l(l+1)]v=0, normalized by
j_l(t)~t^l/(2l+1)!! and y_l(t)~-(2l-1)!!/t^(l+1) at zero; h_l^(1)=j_l+i y_l is outgoing. Their Wronskian is j_l y_l'-j_l' y_l=t^-2, as follows by differentiating the Wronskian and checking the displayed zero asymptotics. Therefore h_l^(1)(t) never vanishes for real t>0.

Separation of variables for the fundamental solution gives, for r<rho,

Phi_k(x-y)=ik sum_l [(2l+1)/(4pi)] j_l(kr)h_l^(1)(k rho)P_l(xhat·yhat). (13)

This can be checked directly by the radial equation on r<rho and r>rho, continuity at r=rho, and the derivative jump prescribed by the Wronskian; spherical harmonic completeness supplies the delta angular distribution. Formula (12) is homogeneous for r>R and its trace at r=R is exactly (13). It therefore cancels the full Dirichlet boundary value.

For completeness, the fixed-positive-argument large-l estimates used to differentiate the series are

j_l(t)=t^l/(2l+1)!! [1+O(1/l)],
h_l^(1)(t)=-i(2l-1)!! t^(-l-1)[1+O(1/l)],                            (14)

uniformly with finitely many t-derivatives on each compact subset of (0,infinity). For j_l, substitute the Frobenius series: after its leading term, each successive coefficient contains an additional factor at most C/(l+1). For y_l, the singular Frobenius series gives the same bound around its leading inverse-power term; the regular j_l contribution is smaller than any inverse power of l at fixed t. Differentiation introduces only polynomial factors in l on compact positive t-intervals. These facts also follow by substitution in the exact outgoing finite radial polynomial

h_l^(1)(t)=(-i)^(l+1) exp(it)/t
 sum_(m=0)^l [(l+m)!/(m!(l-m)!)] (i/(2t))^m.

Using (14), the magnitude of the degree-l summand in (12), after any fixed spatial derivatives and the elementary polynomial bounds for derivatives of P_l, is bounded on a compact region by C l^M (R²/(r rho))^l. The ratio is uniformly below one there. This proves local smooth convergence.

The outgoing character can be checked without exchanging an unbounded angular degree and a radius limit. Fix r0>R. In the finite polynomial for h_l, the absolute sum of its terms at kr0 is at most exp(kr0) times its highest inverse-power term: the ratio of the term m=l-j to the term m=l is at most (kr0)^j/j!, since each factor (l-s)/(2l-s) is at most 1/2. For r>=r0 every inverse radial power decreases. The expression r(partial_r-ik)h_l(kr) is consequently bounded by C(l+1)/r times the same absolute polynomial at kr0. After multiplication by the coefficients in (12), the resulting sum is bounded by a convergent series C l^M (R²/(r0 rho))^l. Hence the summed Sommerfeld remainder is O(1/r), uniformly in angle. Thus (12) is a genuine outgoing kernel. QED.

## scope

Only the background ball is needed for the hostile test. No general exterior Green theorem or new runtime is imported. The same local perturbation argument below would work for any fixed background having a Dirichlet Green kernel with the stated smooth correction, but that extension is not required for the diagnostic.

# Lemma 4. Complete small-ball pressure expansion with all background reaction retained

## statement

Let D0=B_R(0), let U0 be its actual coefficient-one plane-wave total field, and fix z with |z|>R. For every sufficiently small a>0, set D_a=D0 union B_a(z), and let U_a be the actual total field for the same k,d,p. Write q_a=partial_nu U_a on the new spherical wall, with nu(z+a omega)=omega.

There is a constant c_z, independent of a and omega, such that

q_a(z+a omega)=U0(z)/a+3 grad U0(z)·omega-4pi c_z U0(z)+O_L²(S²)(a),
c_z=ik/(4pi)-H_R(z,z).                                               (15)

In particular, for some finite C and all sufficiently small a,

| integral_partial B_a(z) |q_a|²nu -4pi a grad|U0(z)|² | <= C a².     (16)

This is an exact asymptotic estimate for the actual full two-obstacle direct problem, not a monopole truncation used as exact data.

## proof

Choose epsilon>0 so that closure(B_(2epsilon)(z)) lies in G0. For a<epsilon, D_a has two disjoint smooth complete material walls, is bounded, and has connected exterior. For connectivity, take any path in G0 and, if necessary, replace each portion crossing closure(B_a(z)) by a path in the connected spherical shell B_(2epsilon)(z)\closure(B_a(z)). Such detours stay in G0. This joins every exterior point to infinity.

On G0, extend U_a by zero through B_a(z), writing this extension as V_a. Then

(Delta+k²)(V_a-U0)=q_a dS_partial B_a(z).

Both fields have zero trace on the original background wall, and their difference is outgoing at infinity. The Green kernel from Lemma 3 and outgoing uniqueness therefore give the exact source formula throughout G0,

V_a(x)=U0(x)-integral_partial B_a(z) G_R(x,y)q_a(y)dS_y.              (17)

Indeed the right-hand side has the same distributional source and background trace; the difference is an outgoing homogeneous solution on connected G0, including across the small sphere because the sources cancel. It is zero by the stated uniqueness theorem. No background-wall density is deleted: its changed response is precisely included in H_R.

Take the continuous trace of (17) on the small sphere, put sigma_a(eta)=a q_a(z+a eta), and define

(A_a sigma)(omega)=integral_S² a G_R(z+a omega,z+a eta)sigma(eta)deta.
Then A_a sigma_a=U0(z+a omega).                                      (18)

Let S0 be the Laplace single layer on the unit sphere:

(S0 sigma)(omega)=integral_S² sigma(eta)/(4pi|omega-eta|)deta.

S0 is an isomorphism L²(S²) to H¹(S²). On spherical harmonics of degree l, its eigenvalue is 1/(2l+1). To see this, the harmonic potential of a degree-l density has radial factors r^l inside and r^(-l-1) outside; continuity and the unit normal-derivative jump give precisely this coefficient. Harmonic completeness then proves the isomorphism. With the H¹ norm defined by weights 1+l(l+1), the inverse norm is at most 2, since
(2l+1)² <= 4[1+l(l+1)].

Put J sigma=integral_S² sigma, interpreted as a constant function. The kernel has the exact operator expansion

A_a=S0+a c_z J+a² B_a,                                               (19)

where the operator norms of B_a:L²(S²)->H¹(S²) stay bounded for small a.

Here is a direct remainder estimate. Put r=|omega-eta| in [0,2]. The free-space contribution is
exp(ika r)/(4pi r). After subtracting 1/(4pi r)+ika/(4pi), its remainder is a² times a function uniformly bounded together with its first tangential omega derivatives. Taylor's formula bounds its value by C a² r and its derivative by C a² because |grad_omega r|<=1 almost everywhere. For the background correction, smoothness of H_R near (z,z) gives
-a H_R(z+a omega,z+a eta)=-a H_R(z,z)+O_W^(1,infinity)(a²).
A kernel with uniformly bounded value and first omega derivatives maps L² to H¹, by Cauchy–Schwarz on the finite-area sphere. Thus (19) and its norm bound follow without any finite-mode assumption.

Taylor expansion of the actual smooth background field gives, in H¹(S²),

U0(z+a omega)=u+a g·omega+O_H¹(a²),   u=U0(z), g=grad U0(z).           (20)

Multiplying (18) by S0^-1 gives
[I+a c_z S0^-1 J+a² S0^-1 B_a]sigma_a
 =u+3a g·omega+O_L²(a²).
The bracket differs from I by a bounded L² operator of norm O(a). For sufficiently small a its inverse is a norm-convergent Neumann series. Since S0^-1 J=J and J u=4pi u,

sigma_a=u+a[3g·omega-4pi c_z u]+O_L²(a²).                             (21)

Dividing by a proves (15). Notice that the constant term contains both ik/(4pi), from exact outgoing free-space propagation, and H_R(z,z), from the complete background reaction.

Since dS_y=a² d omega and q_a=sigma_a/a, the new-wall pressure is exactly
P_ball(a)=integral_S² |sigma_a(omega)|² omega d omega.
Use (21), Cauchy–Schwarz for its L² remainder, and
integral_S² omega=0, integral_S² omega_i omega_j=(4pi/3)delta_ij.
The constant correction -4pi c_z u integrates out of the term of order a. Therefore

P_ball(a)=8pi a Re(conjugate(u)g)+O(a²)
        =4pi a grad|U0(z)|²+O(a²).

All remainder constants are finite for the fixed k,R,z. More explicitly, they can be bounded using the L²->H¹ norm in (19), the displayed inverse norm <=2, and C² bounds for U0 on B_(2epsilon)(z). Taking a so small that the perturbation norm is <=1/2 gives a uniform inverse bound <=2, and hence a definite finite constant in (16). QED.

# Lemma 5. An actual physical component with the opposite directional pressure sign

## statement

For the original fixed k,d, there is an admissible actual obstacle consisting of two disjoint balls, with the exact incident field p=exp(ikd·x), such that

d·integral_(one complete ball wall) |q|²nu > 0,                       (22)

whereas the integral over both complete walls is strictly negative. The two-ball obstacle is provably not a same-data replacement for its single-ball background.

## proof

Take the background ball D0=B_(1/k)(0), with its actual field U0. Its downstream cap
C={y in boundary(D0):nu(y)·d>1/2}
is nonempty. The normal density q0 cannot vanish on the entire cap. If it did, both the value and normal derivative of U0 would vanish there. Extending U0 by zero through a small part of the ball along that cap would give a distributional homogeneous Helmholtz solution across it: the original zero-extension surface source is zero on the cap. Elliptic regularity and analytic continuation then force U0 to vanish first near the cap and then throughout G0. This contradicts U0=p+O(1/|x|) at infinity. Thus choose y in C with q0(y) nonzero.

Let n=nu(y), and put z_t=y+t n. Smooth wall regularity and U0=0 imply

U0(z_t)=t q0(y)+O(t²),
grad U0(z_t)=q0(y)n+O(t).
Therefore
d·grad|U0(z_t)|²
 =2t |q0(y)|² d·n+O(t²)>0                                          (23)

for all sufficiently small t>0. Also U0(z_t) is nonzero there. Fix one such t and z=z_t. Choose a positive a small enough for Lemma 4, for the ball to stay in the neighborhood where U0 is nonzero, and for
C a <= 2pi d·grad|U0(z)|²
with C the finite remainder constant in (16) (if C=0, this last restriction is unnecessary). It follows that

d·P_ball(a) >= 2pi a d·grad|U0(z)|²>0.

This is an exact sign for every sufficiently small legal a, proved with the complete error bound; it is not a sign inferred from a numerical sample.

The complete two-ball obstacle D_a is an admissible original-class obstacle by Lemma 4. Applying Lemma 2 to its actual U_a gives d·P_(D_a)<0. Therefore its background-ball pressure is more negative than the total pressure; retaining that complete original wall is essential.

Finally D_a and D0 cannot have equal full complex far fields. If they did, Rellich would give U_a=U0 on their connected common exterior G_(D_a). Taking the trace on the new ball wall would yield U0=0 there. But the new ball was chosen inside a neighborhood where U0 is nonzero. Contradiction. Thus this construction is explicitly an unmatched diagnostic, not alternative B of the original task. QED.

## first implication actually falsified

The universal implication
“original unit-plane incidence plus outgoing scattering implies d·integral_Gamma_alpha |q|²nu <=0 for every complete material component Gamma_alpha”
is false, even for two analytic balls with connected exterior.

This does NOT refute a stronger implication restricted to an actual same-data pair. Any such implication still requires a proof using the joint matching information. No equality-preserving repair or added-probe premise is assumed here.

# Lemma 6. Complete force and torque do not determine the far field

## statement

Fix any sound-soft ball B_R(0). Its translates B_R(t d), t in R, have identical complete pressure vector and identical complete pressure torque about the origin for the same fixed coefficient-one plane wave. Different t produce different full complex far fields.

## proof

If U0 is the physical field of the centered ball, then
U_t(x)=exp(ikt)U0(x-t d)
is its translated physical field, because its incident part is exactly p(x). Its far field is

f_t(theta)=exp(ikt(1-theta·d))f_0(theta),                              (24)

and q_t(x)=exp(ikt)q_0(x-t d). Thus the pressure vector is unchanged. By rotational symmetry of the ball and the original direction d, this vector is parallel to d. The centered torque is zero pointwise because x and nu are parallel on its wall. Under translation the torque changes by t d cross P_0=0, so it remains zero.

The far field f_0 is not identically zero by the argument in Lemma 2. If f_t=f_0 for t nonzero, (24) implies exp(ikt(1-theta·d))=1 on a nonempty open set where f_0 is nonzero. The real coordinate theta·d ranges over an interval on every such open set; an exponential with nonzero frequency cannot be identically one on that interval. Contradiction. QED.

# Theorem. Exact scope of the complete-wall stress route and its tested localization obstruction

## statement

At the original fixed k,d and coefficient-one p, every hypothetical unchanged admissible same-data pair satisfies the complete signed stress identity (2), all multiplier identities (3), equal complete pressure vectors and torques, and the dilation identity (4), with every original wall, all original material, and every hidden common-fluid field retained.

Every individual nonempty admissible obstacle satisfies the strict complete-wall pressure sign (7).

That complete-wall sign cannot be localized universally to a material component: an actual admissible two-ball configuration with the same original incident field has a complete component satisfying the opposite strict sign (22), while its total sign remains negative. The small-ball estimate producing this sign includes the full background Green response and an O(a²) error bound.

Equal complete force and torque alone cannot imply equal full complex far fields, as proved by the translated-ball family.

## proof

Lemma 1 proves the joint identities on the exact physical domains. Lemma 2 proves the global sign with the precise original plane wave. Lemmas 3–5 construct and control the actual two-ball test, including both complete walls and a proof that its data change. Lemma 6 proves the separate exact insufficiency diagnostic. QED.

## terminal effect, first open arrow, and reproducibility

Original uniqueness and an exact admissible same-data counterpair remain unresolved. No nonautomatic joint coercivity was obtained.

The first open arrow is:
**For an unchanged actual same-data pair, derive a coercive relation on the complete signed pressure/source data that forces the material difference to vanish, using the matching information and without assuming componentwise sign, positivity of T, repairability, or deletion of the common background.**

The automatic identities alone do not give that arrow. The whole-obstacle plane-wave sign is true, but its proposed localization is falsified by Lemma 5. This rules out a specific attempted repair of the stress method; it does not rule out all quadratic methods.

Reproduce the proof by checking the tensor divergence and wall algebra, the exact spherical Green construction (12), the L²->H¹ scaled-kernel estimate (19), and the two spherical moment integrals. The accompanying check_exact_algebra.py uses only the installed interpreter's standard library and exact rational arithmetic to check the spherical moment coefficient; it is a limited algebra check, not a numerical PDE certificate or proof verification. No verifier was called by A1. No formalization was attempted.


# Complete carrying foundations F1-F3

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

# Exact antecedent and sign accounting

# C087 A1 provenance and exact density-sign addendum v1

Created after the lead's 2026-09-27 message identifying phase051. The reviewed STATEMENT.md and PROOF.md bytes remain unchanged.

Frozen statement SHA256: e94a2e8b12f46ef348aac75080708145451c60234b4c2eeb03d0bb75c88d7f18
Frozen proof SHA256: c0e94e877ddea9c3f96791eacb53b6004deb0d4694693e303abedcaafe45f422

## Actual exposure and precise credit

At approximately 10:41 UTC, after completing and freezing the independent A1 packet, I read phase_051/S.md and phase_051/P.md in full on the lead's specific instruction. I had not read them before deriving the present packet. This is disclosed provenance, not a claim of worldwide novelty or of pristine blindness.

1. Phase051 S(A), P section 3 already supplies the classical complete-wall plane-wave pressure identity. A1 Lemma 2 is an independently written proof of that carried classical foundation, not a new inverse theorem.

2. Phase051 Appendix G section 2, equations (3)–(4), already supplies the full L²(S²)->H¹(S²) scaled Green-kernel inversion and the first-order layer-density expansion, with the complete old-wall response retained. A1 Lemma 4 independently reconstructed this mechanism. The all-mode inversion method is carried work, not newly credited here.

3. Phase051 S(B)–(C) and P sections 4–6 prove increase/decrease of the TOTAL momentum-transfer functional after adding a remote ball, and failure of strict-inclusion monotonicity. A1 does not claim this total-pressure conclusion as new.

4. The distinct present scoped conclusion is the pressure on the added COMPLETE MATERIAL COMPONENT:
   P_ball(a)=4pi a grad|U_background(z)|²+O(a²),
   and its downstream-placement use to prove an actual component with positive d-pressure despite strictly negative total d-pressure. That falsifies universal componentwise localization, rather than total inclusion monotonicity.

This exact scope is consistent with both proofs. No old verdict is a premise.

## Exact sign conversion from the carried layer density

Phase051 Appendix G uses G_D=Phi_k+H_D and writes the added actual scattered correction as

w_a(x)=integral_partial B_a(z) G_D(x,y)rho_a(y)dS_y,
mu_a(omega)=a rho_a(z+a omega).

Its complete solved sphere equation gives

mu_a=-u+a[-3g·omega+4pi c_D(z)u]+O_L²(a²),
u=U_D(z), g=grad U_D(z),
c_D(z)=ik/(4pi)+H_D(z,z).

A1 writes G_R=Phi_k-H_R, so H_D=-H_R and c_D=c_z. The relation to physical q_a is rho_a=-q_a, not rho_a=q_a.

To justify that sign without dropping any wall: define the layer expression V=U_D+w_a on all of G_D, including the new ball interior. It solves Helmholtz in that ball and has zero boundary trace by the exact sphere equation. For sufficiently small a it is zero inside. One elementary proof is to extend V by zero to the cube of side 2a surrounding the ball, apply the one-dimensional estimate integral|V|²<=4a² integral|partial_1 V|², and combine with the Dirichlet energy identity integral|grad V|²=k² integral|V|². If 4k²a²<1, V=0.

Thus V is the zero extension of the physical augmented total field through the new ball. Since (Delta+k²)G_D=-delta, its distributional source on that sphere is -rho_a dS. The physical zero extension has source +q_a dS with material-to-fluid normal. Therefore q_a=-rho_a exactly. This also follows directly from A1 equation (17), which starts with the actual physical q.

It follows that a q_a=-mu_a=u+a[3g·omega-4pi c_Du]+O_L²(a²). The exact sphere identities integral omega=0 and integral omega_i omega_j=(4pi/3)delta_ij give

integral_partial B_a(z)|q_a|²nu
 = integral_S²|a q_a|²omega
 =8pi a Re(conjugate(u)g)+O(a²)
 =4pi a grad|U_D(z)|²+O(a²).

The O(a²) pressure error follows from the O_L²(a²) scaled-density error by Cauchy–Schwarz. Hence the component conclusion can use the fully proved old Green/kernel foundations directly, once this physical density sign and pressure integration are included. There is no need to promote a finite-mode layer approximation to the actual field.

## Audit status

AUTHOR_RESEARCH. No independent verification verdict has been received by A1. The original target remains UNRESOLVED. This addendum repairs attribution and exposes an alternative exact dependency route; it does not change the frozen scoped statement.

