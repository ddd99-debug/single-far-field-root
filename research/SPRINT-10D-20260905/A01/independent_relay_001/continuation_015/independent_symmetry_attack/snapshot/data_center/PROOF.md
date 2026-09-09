# Complete proof of the data-center candidate, conditional only on the
# separately supplied complete continuous Killing-symmetry theorem

## 1. Nonzero data and positive definite matrix

For a nonempty admissible D, F cannot vanish identically: the outgoing
Rellich lemma and connected exterior imply u_D^s=0 throughout its exterior;
its continuous trace would give exp(ikx·d)=0 on ∂D, impossible. Exterior
elliptic regularity and a compact enclosing-sphere representation give a
smooth (indeed analytic) far field, so the integrals are finite.

For any real z≠0,

    zᵀ A(F)z=∫ |F(η)|² (|z|²−(z·η)²) dS.

The integrand is nonnegative. Since a continuous nonzero F is nonzero on a
nonempty open subset of S², that subset contains points other than ±z/|z|,
and a smaller positive-measure open set where both factors are strictly
positive. Thus the integral is positive. This proves invertibility without
any lower bound on |F| at all directions. A is a real symmetric matrix and
v is real by definition. Multiplying F by a nonzero complex constant scales
A and v by the same positive modulus squared, and hence leaves c_k fixed.

## 2. Exact physical covariance at the same coefficient-one incidence

Let y=R⁻¹(x−a) and define

    U_g(x)=exp(ik a·d) U_D(y).

Since R is orthogonal and Rd=d, the incident part is exactly
exp(ik a·d) exp(ik R⁻¹(x−a)·d)=exp(ikx·d). The scattered part solves the
same Helmholtz equation in the transformed connected exterior, is outgoing,
and has zero total trace on g∂D. Existence and uniqueness of the physical
exterior Dirichlet problem therefore identify U_g with U_{gD}. Reflections
cause no change to the Laplacian or outgoing condition.

Uniformly for η∈S² and x=rη,

    |x−a|=r−a·η+O(r⁻¹),
    R⁻¹(x−a)/|x−a|=R⁻¹η+O(r⁻¹).

The ordinary uniform far-field expansion gives

    u_{gD}^s(rη)=e^{ikr}/r
       exp(ik(a·d−a·η))F(R⁻¹η)+O(r⁻²).

Thus the stated formula for T_g is exact for the far-field coefficient.
The maps T_g form an action: for g=(R,a), h=(S,b), their composition has
(RS,Rb+a), and b·d=(Rb)·d; substitution gives T_gT_h=T_{gh}.

## 3. Transformation of the integrals

Write P_η=I−ηηᵀ, ξ=R⁻¹η, and Q(η)=exp(ik(a·d−a·η)). Since surface measure
is orthogonally invariant and P_η=R P_ξ Rᵀ,

    A(T_gF)=∫|F(ξ)|²P_η dS=R A(F) Rᵀ.

The sphere-gradient chain rule, valid for every orthogonal R, yields

    ∇S(T_gF)(η)=Q(η)[R(∇SF)(ξ)−ik F(ξ)P_η a].

Multiplying by conjugate(T_gF), taking imaginary parts and integrating gives

    v(T_gF)=R v(F)−k ∫ |F(ξ)|²P_η a dS
            =R v(F)−k A(T_gF)a.

Consequently

    −k⁻¹ A(T_gF)⁻¹v(T_gF)
       =−k⁻¹ R A(F)⁻¹v(F)+a=R c_k(F)+a.

Every g with T_gF=F fixes c_k(F). In particular for such g its translation
is necessarily a=c−Rc. This point is a data-defined reference; nothing here
identifies it with the geometric centroid or places it inside the obstacle.

## 4. Closed stabilizer and elementary subgroup classification

Continuity of g↦T_gF in C(S²), and the exact action law, make H_F a closed
subgroup of the rigid motions preserving d. Every element fixes c. Such
motions are precisely x↦c+R(x−c) with Rd=d, so H_F identifies with a closed
subgroup K of the compact orthogonal group of the plane d⊥, namely O(2).
The embedding and its inverse are continuous, so K really is closed.

For completeness the only fact about compact groups needed here is elementary.
K_+=K∩SO(2) is a closed subgroup of circle rotations. If it has nonzero angles
arbitrarily close to zero, their integer multiples approximate every angle:
given target θ and angle ε_n→0, choose the nearest integer multiple of ε_n,
whose distance to θ modulo 2π is at most |ε_n|/2. Closedness then gives all
circle rotations. If zero is isolated in its angle set, compactness implies
K_+ is finite (an infinite subset of a compact circle would have an accumulation
point, and pairwise quotients would accumulate at zero). A finite subgroup
is cyclic: choose its smallest positive angle; Euclidean division of other
angles leaves no positive smaller remainder, and division of 2π shows the
angle is 2π/N. Finally, K has at most two cosets of K_+ distinguished by
determinant. Thus an infinite K contains all SO(2); it equals SO(2) if it has
no reflection, and equals O(2) if it has one. A finite K is cyclic or dihedral,
though this name is not needed for the finite-index conclusion.

## 5. Infinite stabilizer forces actual full axial symmetry

If H_F is infinite, it contains every rotation about c+Rd. Differentiating
T_{g_t}F=F at t=0 gives the zero Killing generator of the companion theorem
with ω=d (or a nonzero scalar multiple) and b=−ω×c. Here b·d=0 and ω×d=0.
The sign of the derivative is the negative of L_ωF+ik(b·η−b·d)F; its vanishing
is independent of that overall sign. The complete companion theorem gives
g_tD=D for every real t. Its proof must check genuine outgoingness, connected
exterior propagation, density of nonzero boundary normal derivative, and
complete flow invariance; this note does not replace it by an assumption
that D was symmetric to start with.

A set invariant under every rotation about a line is also invariant under
every reflection in a plane containing that line. Indeed, in coordinates
relative to c, each point is specified by axial height z and transverse
radius r; all transverse angular positions at the same r,z belong to its
rotation orbit, including its image under each such reflection. This covers
r=0 as well. Thus every rigid motion preserving d and fixing c preserves D
once all these rotations do. In particular H_F⊆H_D. The opposite inclusion
always follows from the covariance and uniqueness of the physical field,
so H_F=H_D in the infinite case.

## 6. Count of actual obstacles, and excluded rigid motions

Equal-data images gD are exactly the images of elements g∈H_F. Two elements
g₁,g₂ give the same obstacle if and only if g₂⁻¹g₁∈H_D, so distinct images
are in bijection with the cosets of H_D in H_F. This is a set bijection and
does not require H_D to be normal. In the infinite case the index is one;
in the finite case it is a finite integer. Every nonidentity orientation-
preserving element of finite K is a finite-order rotation around c+Rd.

A nonzero translation fixes no point, so cannot lie in H_F. A genuine screw
motion with nonzero axial displacement likewise fixes no point. An irrational
angle rotation generates a dense subgroup of circle rotations, so its
presence in the closed H_F makes H_F infinite and forces gD=D. This excludes
distinct images of all three stated forms. It does not exclude a finite-order
rotation or reflection when H_F is finite, and says nothing about a distinct
obstacle outside this same-incidence rigid orbit.

## 7. Exact algebraic attacks on signs and hidden phase assumptions

The formulas apply to arbitrary nonzero C¹ sphere functions, so synthetic
tests can check the data algebra without pretending to construct an obstacle.
For F_a(η)=exp(ik(a·d−a·η)), A=(8π/3)I and v=−k(8π/3)a, giving c_k(F_a)=a.
This verifies the minus sign and the full three-dimensional translation,
including a parallel to d. Reversing the phase sign reverses c_k; a constant
global phase disappears. This is an auxiliary data test, not physical obstacle
far-field realizability.

For F(η)=1+i t η₁ with real t, elementary sphere moments give

    A=(8π/3)diag(1+t²/5,1+2t²/5,1+2t²/5),
    v=(8πt/3)e₁,
    c_k=−t/[k(1+t²/5)] e₁.

The integrals follow from ∫η_i²=4π/3, ∫η_i⁴=4π/5,
∫η_i²η_j²=4π/15 for i≠j and parity. These moments follow directly from
rotational invariance and spherical coordinates. They show that the reference
point need not vanish for data with even modulus; modulus symmetry alone
cannot substitute for complete complex-data symmetry. For F=η₁, whose
zero set is a full great circle, A remains strictly positive and v=0. Thus
zeros of F and absence of a global phase branch are harmless for this proof.

No floating-point computation or spectral truncation is used. All remaining
physical burden lies in the exact covariance, standard exterior uniqueness,
and the explicitly supplied complete Killing-symmetry dependency.
