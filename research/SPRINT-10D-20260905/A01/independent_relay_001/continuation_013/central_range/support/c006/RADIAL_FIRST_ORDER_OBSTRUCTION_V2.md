# A full-spectrum first-order obstruction at constant-phase spherical bases

Author candidate, continuation006. This concerns continuation from a Herglotz
incident field. It is not an equal-data pair for the original single-plane
problem. No native verifier has been called by this author.

## 1. Shape/incidence derivative with the complete boundary condition

Rescale x by k, so initially k=1. Physical normal velocities at general k
are the dimensionless velocities below divided by k.

Let a<b be positive. Let a smooth common incident field v_ε satisfy
v_ε=v_0+εw+o(ε) in every needed compact smooth norm, with each v_ε solving
Helmholtz near both obstacles. Consider real normal deformations

    ∂D_ε={ (a+εf(θ)+o(ε))θ : θ∈S² },
    ∂H_ε={ (b+εg(θ)+o(ε))θ : θ∈S² },

with f,g real and C² (smooth suffices). Let the two physical base total
fields coincide outside the larger sphere and have normal derivatives
g_a and g_b on their respective full boundaries.

Write the Eulerian derivatives of the scattered fields as V_a,V_b.
They are outgoing Helmholtz solutions. Differentiating the actual zero
Dirichlet trace gives

    w(aθ)+V_a(aθ)=−f(θ)g_a(θ),
    w(bθ)+V_b(bθ)=−g(θ)g_b(θ).                 (1.1)

If the two full far fields agree to first order, their outgoing derivatives
have equal far fields. Rellich uniqueness makes V_a=V_b for r>b. Hence
there is a common outgoing V on r>a, smooth up to r=a, satisfying both
conditions in (1.1).

Conversely, if such a common V and real smooth f,g exist, exterior
Dirichlet uniqueness identifies V with both scattered-field derivatives
on their respective exterior domains. Thus (1.1) is sufficient for equality
of the first derivatives of the full far fields. It does not assert equality
of the nonlinear far fields for nonzero ε.

The boundary differentiation is direct: differentiating
U_ε((R+εf)θ)=0 yields U'+f∂_rU_0=0; tangential derivatives of the zero
base trace vanish. For differentiability of the physical solution and
far-field maps, Kirsch's Theorem 2.1 gives the outgoing derivative with
this boundary condition for real C² perturbations in dimensions two and
three. Its proof on pp. 83–87 uses a fixed-domain variational formulation
and invertibility. A varying incident field adds the fixed linear
Dirichlet scattering response to w; the change in its shape response is
multiplied by ε and tends to zero. The same proof applies to the smooth
Herglotz bases here, or follows by integration of the plane-wave formula.
[Kirsch, primary full text](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

For purposes of the impossibility theorem, even assuming existence of
the derivatives in (1.1) is enough: the contradiction is already in that
necessary linear problem.

## 2. Exact radial base

For any a>0 and positive integer n, put b=a+nπ and use

    v_0(x)=j_0(r)=(4π)^−1∫_{S²} exp(ix·ω) dω.

The total field for a ball of radius R is

    U_R(r)=j_0(r)−[j_0(R)/h_0(R)]h_0(r)
          =exp(−iR) sin(r−R)/r,                (2.1)

where h_l=h_l^(1). This is verified from j_0=sin(r)/r and
h_0=−i exp(ir)/r. Both signs change when R is increased by nπ,
so the two physical fields agree. Their derivatives are

    g_a=γ/a,   g_b=(−1)^n γ/b,   γ=exp(−ia).   (2.2)

Every allowed real shape variation therefore forces

    Im(γ^−1 W)=0 on both spheres,  W=w+V.     (2.3)

Nothing in this argument treats Im V as outgoing. In general it is not.
We keep the complex outgoing expansion of V before taking imaginary parts.

## 3. The exact infinite angular system

Use a real orthonormal spherical-harmonic basis Y_lm. Write

    w(rθ)=Σ b_lm j_l(r)Y_lm(θ),
    V(rθ)=Σ c_lm h_l(r)Y_lm(θ).               (3.1)

For an entire incident solution these expansions converge on compact
spheres; the outgoing solution is expanded on every sphere r>a.
The plane wave is included, even though its incident density is a Dirac
distribution rather than an L² Herglotz density.

Put β_lm=b_lm/γ and η_lm=c_lm/γ. Since j_l,y_l are real for real r,
the imaginary trace equations are exactly

    [ j_l(a)  y_l(a) ] [ Im β_lm+Im η_lm ] = [0],
    [ j_l(b)  y_l(b) ] [ Re η_lm         ]   [0].        (3.2)

If

    D_l=j_l(a)y_l(b)−j_l(b)y_l(a) ≠0,

then

    c_lm=−iγ Im(b_lm/γ)
         =−(b_lm−γ² conjugate(b_lm))/2.       (3.3)

This is a constraint at every nonresonant angular degree, not a truncated
matrix test.

Only finitely many degrees can be resonant. If D_l=0, some nonzero
combination u(r) of j_l(r),y_l(r) vanishes at a and b. Its radial energy
identity is

    ∫_a^b [r²|u'|²+l(l+1)|u|²]dr
       =∫_a^b r²|u|²dr.

The derivative term is strictly positive and r≤b. Therefore

    l(l+1)<b².                               (3.4)

Consequently (3.3) holds for all sufficiently large l, without any
unproved assertion that the entire annulus spectrum is simple.

## 4. Plane-wave direction is impossible

Take the actual direction toward the prescribed plane,

    w(x)=exp(ix·d)−j_0(r).

More generally the same proof allows subtracting any finite spherical
harmonic incident field. For all sufficiently large l,

    b_lm=4π i^l Y_lm(d).                      (4.1)

The outgoing far-field coefficients of V are
c_lm(−i)^(l+1), in the convention
V(rθ)=exp(ir)V∞(θ)/r+O(r^−2). Substitution of (4.1) in (3.3) yields,
as a distribution on the observation sphere,

    V∞=2πi[δ_d−γ²δ_(−d)]+P,                 (4.2)

where P is a finite spherical-harmonic sum accommodating the finitely
many resonant and low-degree exceptions.

To verify (4.2), use Y_lm(−d)=(−1)^lY_lm(d) and
δ_d=ΣY_lm(d)Y_lm. Distinct points d and −d cannot cancel their Dirac
singularities, and neither coefficient is zero. A finite smooth P cannot
remove them. But a physical outgoing solution smooth outside a ball has
a smooth, in fact analytic, far field. This is a contradiction.

An equivalent elementary L² proof rotates coordinates so d is the pole:
b_l0=sqrt(4π(2l+1))i^l. The forced coefficients in (3.3) have magnitudes
sqrt(4π(2l+1)) times |sin a| on one parity and |cos a| on the other.
At least one parity is nonzero, so their squares are not summable.

At general k, the radii are a/k,b/k and (4.2) has the prefactor 2πi/k.
The conclusion is unchanged.

**Theorem R.** No differentiable family of real smooth nested boundary
deformations of the radial equal-data pair (2.1), whose common incident
derivative is the prescribed plane minus the radial base, can have equal
full far fields to first order. Equivalently, its exact linearized
boundary/common-outgoing-field problem has no solution.

The theorem does not prohibit paths whose first derivative is tangent
to another direction, paths with a stationary first derivative, large
changes of the base, or nondifferentiable limits. It is not global
uniqueness for the prescribed plane.

## 5. Constant-phase real angular bases have the same obstruction

Suppose a two-sphere equal-data base has

    U_0(rθ)=γ F_L(r)Y(θ),

where |γ|=1, F_L is real, F_L(a)=F_L(b)=0, its two radial derivatives
are nonzero, and Y is a real spherical harmonic. Its incident part has
only degree L. Such examples include two distinct positive zeros of
j_L and incident j_L(r)Y(θ), for which the scattered field is zero.

For real shape velocities the right sides of (1.1), divided by γ, are
real on the whole sphere, including the zeros of Y. Thus (2.3), the exact modal constraint (3.3), the finite-resonance
bound (3.4), and the distribution contradiction (4.2) apply with this
arbitrary unit complex γ. These prove the claim without dividing by Y.
For the alternative L² argument alone, write γ=exp(−iα), α real; its
parity weights are |sin α| and |cos α|. The |sin a| and |cos a| weights
in Section 4 are specific to the radial base γ=exp(−ia).

**Theorem R'.** Every such fixed-phase real-angular base is obstructed
in the plane-minus-base incidence direction, with the same exact
finite-resonance and Dirac-far-field proof.

This covers every single real spherical harmonic, not a genuinely
complex harmonic with independent real and imaginary parts. For the
latter the trace condition is a coupled one and (3.2) is invalid.

## 6. A real standing-wave control has exact local continuations

Choose a=π, b=2π and v_0=j_0(r), so the common physical scattered field
is zero and both radial derivatives are real and nonzero. For the real
incident family

    v_ε(x)=(1−ε)j_0(r)+ε cos(x·d),

the scalar real implicit-function theorem gives, uniformly over S²,
real analytic radial graphs r_a(ε,θ), r_b(ε,θ) close to a,b on which
v_ε is exactly zero. The radial derivatives of v_0 are bounded away
from zero, so compactness patches the local solutions uniquely into
global smooth graphs. For small ε these graphs remain positive,
disjoint and strictly nested, and bound smooth star-shaped balls with
connected exteriors.

For each resulting obstacle, v_ε itself is the physical total field:
it is entire Helmholtz, has the full zero Dirichlet trace, and has zero
scattered field. Hence both full far fields agree exactly and vanish.
The shape derivatives are

    f_R(θ)=−[cos(Rθ·d)−j_0(R)]/j_0'(R).

This is an exact small-ε family for a real standing-wave incident field.
It neither reaches ε=1 in this argument nor supplies a single-plane
counterexample. Its role is to show that the radial obstruction is
specifically sensitive to the complex plane-wave direction.

## 7. Sources and limits

Kirsch (1993), Theorem 2.1, printed p. 83 and proof pp. 83–87, was read
from the primary full text linked above. The theorem concerns real C²
boundary deformations and the outgoing derivative with the full
Dirichlet shape term; it is not a nonlinear continuation theorem.

Spherical functions and their large-radius convention agree with the
[NIST spherical definitions](https://dlmf.nist.gov/10.47),
[explicit formulas](https://dlmf.nist.gov/10.49), and
[limiting forms](https://dlmf.nist.gov/10.52).
The finite-resonance bound, distribution identity and continuation
control are derived here, rather than inferred from a source verdict.

Only author-side mathematical development is claimed. The unrestricted
original fixed-plane sound-soft uniqueness problem remains unresolved.
