# Spectral tests of the physical closed-wall mechanism

RH_MODE=RETHLAS_ONLY. Allowed history: current postcomparison packet, its
complete staged M8/M11 references, this session's frozen first-pass content,
and public primary literature. Requested model gpt-6-astra / ultra;
effective backend UNVERIFIED. This is an author candidate for root's review.

## Definitions and dependency boundary

Fix the original k>0 and d in S². An admissible D and its physical field U
always have exactly the meanings in the original input: D is bounded open
with smooth boundary, G=R³\closure(D) is connected, and
U=exp(ik x·d)+u^s with u^s outgoing. D and its boundary may be disconnected.

A **separated chamber** below means a nonempty bounded connected smooth
domain Ω with closure(Ω) compactly contained in G and U=0 on all of ∂Ω.
This is an additional configuration being tested, not an assumption about
an arbitrary equal-data pair. In particular its boundary need not describe
every discrepancy component arising from two intersecting obstacles.

For an affine axis c+R n, |n|=1, let R_t denote rotation about that axis and
let X=((n×(x-c))·∇) be its generator. On a rotation-invariant Ω, let E_0(Ω,k)
be the real vector space of rotation-invariant functions f in H¹_0(Ω)
satisfying -Δf=k²f. Multiplicity below is real dimension in this sector,
not the total multiplicity of k².

Standard foundations used with their precise scope are these.

1. A weak solution of constant-coefficient Helmholtz on an open subset of
   R³ is analytic there. A solution vanishing on a nonempty open subset of
   a connected domain vanishes on the whole domain. One justification is
   the harmonic lift e^{kt}u(x) in R⁴ and analyticity/unique continuation
   of harmonic functions. This also applies separately to real and
   imaginary parts.
2. The Dirichlet Laplacian on a bounded smooth domain is a positive
   self-adjoint operator on L² with compact resolvent. Its eigenvalues
   have finite multiplicity; the min-max formula is the infimum over
   j-dimensional subspaces of H¹_0 of the maximum Rayleigh quotient.
   The same statements hold in a closed symmetry subspace preserved by
   the Laplacian, by restriction of its quadratic form. Compactness follows
   from H¹_0 to L² compact embedding. These statements also justify all
   symmetry-sector eigenvalue counts below.
3. An outgoing Helmholtz solution outside a ball has, about any fixed
   center c, the expansion e^{ikr_c}r_c^{-1}(a_0(ω_c)+O(r_c^{-1})),
   with smooth angular coefficients and differentiable remainders of
   every fixed angular order. This follows from Green representation on
   a larger fixed sphere: its surface densities are smooth, and expanding
   the fundamental solution and its normal derivative at infinity gives
   the claimed bounds uniformly after any fixed angular differentiation.
   Consequently X^j u^s is outgoing and O(1/r_c) for every fixed j.
4. A finite-dimensional continuous unitary representation of circle
   rotations decomposes into finitely many characters e^{imt}, m in Z.
   Indeed its commuting unitary matrices diagonalize simultaneously;
   continuous scalar characters have this form, with integrality forced
   by period 2π. The corresponding infinitesimal eigenvalues are im.

No result about Herglotz angular support, imaginary translation, the pending
M74/M75 verdicts, or a formal build is used. The related symmetry method in
Borges--Lai is compared in SOURCE_COVERAGE.md; the following proof is written
out and does not apply that paper's obstacle-symmetry theorem as a black box.

# lemma lem:constant_phase_forbidden

## statement
Let V solve Helmholtz in a connected open G containing the complement of a
ball, with V=exp(ik x·d)+v and v outgoing there. Then V cannot have constant
complex phase on any nonempty open subset: there are no α in R and a real
function f on such a subset with V=e^{iα}f there. V need not obey any
obstacle boundary condition for this assertion.

## proof
Otherwise Im(e^{-iα}V) vanishes on that open set and hence throughout G by
real Helmholtz unique continuation. On x=t d at large positive t it equals
sin(kt-α)+O(t^{-1}). The sequence t_j=(α+π/2+2πj)/k, with j large, makes
this expression 1+O(t_j^{-1}), a contradiction. This is the same physical
constant-phase obstruction already used in the complete retained M8 proof;
its use here is explicitly reused content.

# lemma lem:rotational_wall_filter

## statement
If a separated chamber Ω is invariant under rotations about c+R n, then
n is parallel to d and dim_R E_0(Ω,k) is at least two. No rotation symmetry
of D is assumed.

## proof
U|Ω is a nonzero Dirichlet eigenfunction: zero trace gives H¹_0 membership,
and if it vanished in Ω, unique continuation would contradict its plane
wave at infinity. The finite-dimensional complex k² eigenspace is preserved
unitarily by rotations of Ω. Let M be its finite set of character indices
and put P(z)=product_{m in M}(z-im). The set M is nonempty. On Ω,
P(X)U=0. Since [Δ,X]=0, P(X)U solves Helmholtz throughout G, even though
rotations need not map G to itself. Unique continuation therefore gives
P(X)U=0 throughout G. We apply a local differential operator, not a global
rotation average through the possibly occupied obstacle.

Write N=deg P≥1 and L(x)=(n×(x-c))·d. If n is not parallel to d, L is a
nonzero linear function of x-c. Repeated application of X to p=exp(ikx·d)
shows P(X)p=p Q(x-c), where Q is a polynomial with degree-N homogeneous
part (ikL)^N. This follows inductively: X acting on a polynomial preserves
its degree, while multiplication by ikL raises it by one. Take x=c+t v
with L(c+v)≠0. Then |Q(tv)| grows as a nonzero constant times t^N.
But P(X)u^s=O(1/t) along this ray by the differentiated outgoing expansion.
This contradicts P(X)U=0 and proves n parallel to d.

In the parallel case Xp=0. If 0 were absent from M, the same identity would
read P(0)p+O(1/r)=0, impossible. Define the interpolation polynomial

    Q_0(z)=product_{m in M, m≠0} (z-im)/(-im).

The empty product is one. Then Q_0(0)=1, and V=Q_0(X)U solves Helmholtz
throughout G with exactly the same coefficient-one incident p and an
outgoing remainder. On Ω it equals the character-zero projection of U,
so V|Ω is in E_0(Ω,k) complexified. It is not identically zero there,
otherwise it would vanish in G, contradicting p at infinity. If E_0 had
real dimension one, V|Ω would be a complex scalar times one real
eigenfunction and would have constant phase. The preceding lemma excludes
this. Dimension zero was already excluded. Hence its real dimension is
at least two.

## scope and first unsupported extension
This proves a necessary condition for the stated chamber configuration.
The assertion that every original discrepancy can be represented by such a
smooth separated rotational Ω is unsupported and is not made.

# lemma lem:stable_near_ball_exclusion

## statement
Let α be the first positive zero of the spherical Bessel function j_1 and
let B be any ball of radius α/k. Fix an axis through its center parallel
to d. There is a C¹ neighborhood of the identity among smooth
rotation-equivariant diffeomorphisms F of closure(B) such that no domain
F(B) in this neighborhood can be a separated chamber for any admissible
physical obstacle D. The exterior obstacle may vary without symmetry or
size restrictions. The neighborhood restricts only the candidate chamber.

## proof
For clarity j_0(t)=sin(t)/t, j_1(t)=sin(t)/t²-cos(t)/t, and
j_{l+1}(t)=(2l+1)j_l(t)/t-j_{l-1}(t). Separating spherical harmonics gives
the radial equation for v(r)=r f_l(r),

    -v''+l(l+1)r^{-2}v=λv,  v(0)=v(R)=0,

with the regular endpoint condition at zero. The radial eigenvalues are
the squares of the positive j_l zeros divided by R². For fixed radial
index they strictly increase with l: compare quadratic forms and apply
min-max; for normalized v the potential difference is bounded below by
a strictly positive constant on (0,R). Thus l≥2 first eigenvalues exceed
the first l=1 eigenvalue. The l=0 roots are nπ, while α is strictly between
π and 3π/2: tan t=t has exactly one root in that interval, none in (0,π),
and j_1 changes sign there. In particular α is not an l=0 root. Higher
radial l=1 eigenvalues are strictly larger. Hence on B the only eigenmodes
at k² have l=1. The rotation-invariant sector has only m=0, so this
eigenvalue is simple and isolated in that sector.

Here is the needed stability without an assumption of simple total spectrum.
Pull back Dirichlet functions on F(B) to B. The energy and mass forms become

    a_F(v)=∫B |DF^{-T}∇v|² |det DF|,
    m_F(v)=∫B |v|² |det DF|.

For DF uniformly close to I, each lies between (1-ε) and (1+ε) times its
identity form, with ε→0 as ||DF-I||∞→0. Equivariance identifies the
invariant subspaces exactly. Min-max bounds each sector eigenvalue above
and below by multiplicative factors tending to one times its value on B.
Choose a fixed interval around k² containing exactly the one invariant
eigenvalue on B. The finitely many lower eigenvalues stay below it and the
next eigenvalue stays above it when F is close enough. All higher ones
stay above by ordering. Thus at most one invariant eigenvalue, counted
with multiplicity, lies at k² on F(B). The preceding necessary condition
requires at least two. This contradiction proves the claim.

## physical interpretation
The l=1 resonance exploited in M11 supplies three total ball eigenmodes,
but only one invariant mode. Using that multiplicity to justify an
axisymmetric full-wall repair fails even if the external physical obstacle
is changed arbitrarily. This does not obstruct nonaxisymmetric walls or
walls with a different spectral configuration. Nor does it convert M11's
screen into a new admissible obstacle: this is a test of a proposed repair.

# lemma lem:invariant_multiplicity_countertest

## statement
For every k>0 and every axis direction d, there exists a bounded connected
domain with real-analytic boundary, invariant under rotations about that
axis and with no nonparallel continuous rotation axis, such that its real
invariant Dirichlet eigenspace at k² has dimension at least two. This is an
auxiliary Dirichlet domain, not a physical scattering construction.

## proof
Start with A_a={x:a<|x|<1}, 0<a<1, and axis e_3. In the m=0 sector split
by reflection z↦-z into even (+) and odd (-) subspaces. Their ordered
Dirichlet eigenvalues are λ_j^+(a) and λ_j^-(a), counting multiplicity.
Separation of variables identifies the + sector with even l and the -
sector with odd l, one m=0 harmonic for each l. The radial operator is

    H_l=-d²/dr²+l(l+1)/r² on (a,1), with both endpoint values zero.

As a decreases to zero these sector eigenvalues converge to their ball
values. Domain monotonicity gives the lower bound by the ball. For the
upper bound, cut off any finite family of smooth ball eigenfunctions
inside r<2a, using a radial cutoff with gradient O(1/a). Its energy error
is O(a) and its mass error tends to zero, uniformly on their finite span.
It preserves both symmetry sectors. Min-max proves the asserted limit.

On the ball, λ_3^+(0)≤4π²: the first two radial l=0 modes have eigenvalues
π² and 4π², and the first l=2 mode is below 4π². The last fact follows
from j_2(t)=(3/t³-1/t)sin t-3cos t/t², which is positive near zero and
negative at 2π.

On the other hand λ_2^-(0)>4π². The first l=1 zero is below 2π but its
second zero is above 2π, directly from tan t=t and the intervening signs.
For l=3, the explicit recurrence gives

    j_3(2π)=(1/(2π)-15/(2π)³)>0.

The second j_3 zero is greater than the second j_1 zero by strict radial
min-max comparison, hence greater than 2π. Since j_3 is positive near
zero, all its positive zeros are simple by ODE uniqueness, and it is
positive at 2π, it has no first zero below 2π: at most one would be
possible there and one simple zero would reverse the sign. All higher odd
l have first roots still larger by the same comparison. Thus only one
odd-sector eigenvalue lies below 4π² and none equals it. We obtain the
strict endpoint inequality λ_3^+(a_0)<λ_2^-(a_0) for some sufficiently
small a_0>0.

At a_1=9/10 let w=1-a_1. Min-max against the constant potential bounds
every radial eigenvalue as

    n²π²/w²+l(l+1) ≤ λ_{l,n}(a_1)
       ≤ n²π²/w²+l(l+1)/a_1².

The first radial modes increase strictly with l. The first three even
eigenvalues therefore correspond to l=0,2,4 and n=1: the smallest second
radial eigenvalue is 4π²/w² and exceeds the l=4 upper bound. Likewise
the first two odd eigenvalues have l=1,3 and n=1, since the l=1 second
radial lower bound exceeds the l=3 first upper bound. These strict rank
comparisons follow even on replacing π² by 9 in their positive differences.
Consequently

    λ_3^+(a_1)-λ_2^-(a_1) ≥ 20-12/a_1² = 140/27 > 0.

Now fix a small ε>0 and apply the linear axial stretch
T_ε(x,y,z)=(x,y,(1+ε)z) to every A_a with a in [a_0,a_1]. It preserves
the rotation and reflection sectors. Under pullback its Rayleigh quotient
is

    (∫A_a [|∂xv|²+|∂yv|²+(1+ε)^{-2}|∂zv|²]) / ∫A_a|v|².

The determinant cancels, giving continuous eigenvalues in ε by min-max
with factors between (1+ε)^{-2} and 1. Thus the two strict endpoint
inequalities persist for all sufficiently small positive fixed ε.
Continuity in a on the compact interval follows in the same way by radial
smooth diffeomorphisms between annuli and the pulled-back energy/mass
forms; the maps preserve the two sectors. The intermediate value theorem
therefore gives an a_* in (a_0,a_1) where λ_3^+(T_εA_{a_*}) equals
λ_2^-(T_εA_{a_*})=λ>0. The two real eigenfunctions are independent because
their reflection parities differ. Both have m=0.

The domain T_εA_{a_*} is the region between two homothetic nonspherical
ellipsoids of revolution. It is bounded, connected, and analytic with two
boundary components. Each bounding ellipsoid has one distinct principal
axis and two equal transverse semiaxes; its only continuous rotation axis
is the z-axis. The same is true of the annular domain. Finally multiply
coordinates by s=√λ/k and rotate the z-axis onto d. Dirichlet eigenvalues
scale as λ/s²=k²; the geometric claims and multiplicity persist. This
scaling concerns an auxiliary domain only and asserts no transformation
of scattering amplitudes.

## scope and opposing implication
This construction satisfies the geometric and invariant-multiplicity
requirements of the parallel-axis filter. It refutes the attempted
universal-simplicity shortcut. It supplies no coefficient-one physical
exterior wave, no outgoing continuation from its eigenfunctions, and no
second admissible obstacle. Its hole does not license adding an annular
obstacle with disconnected exterior to the original class.

# lemma lem:solid_torus_multiplicity_countertest

## statement
The preceding invariant-multiplicity countertest can be made a bounded
connected real-analytic **solid torus with connected exterior**. In particular,
even the connected-exterior requirement on a candidate added obstacle does
not make its invariant Dirichlet eigenvalues universally simple. There is
still no assertion that the eigenfunctions extend to a physical field.

## proof
Retain the two fixed annulus parameters a_0 and a_1=9/10 and their strict
opposite parity inequalities from the preceding proof. Put ρ²=x_1²+x_2²,
t=|x|², and

    F_a(x)=(t-a²)(1-t)ρ²,
    Ω_{a,ε}={x:F_a(x)>ε},       ε>0.

For a in [a_0,a_1] this set lies in A_a and avoids the axis. Define
H_a(t)=t(t-a²)(1-t) on (a²,1). Its derivative is
-3t²+2(1+a²)t-a². It is positive at a² and negative at 1; the other root
of the derivative is below a², as can also be seen from the upward-then-
downward shape of this concave quadratic. Thus H_a has exactly one
critical point in this interval, a strict maximum M(a)>0. The maximum
depends continuously on a, so its minimum on [a_0,a_1] is positive.

There are no other positive critical values of F_a. To check this directly,
in coordinates (ρ,z) with ρ>0 the z derivative is
2zρ²(1+a²-2t) and the ρ derivative is
2ρ[(t-a²)(1-t)+ρ²(1+a²-2t)]. If z≠0 and the first vanishes, the second
is strictly positive in A_a. At z=0, criticality is exactly H_a'(t)=0.
On the axis F_a=0. Therefore for

    0<ε<min_{a in [a_0,a_1]} M(a)

every boundary ∂Ω_{a,ε} is a compact regular level of a polynomial, hence
real-analytic and smooth. The set is a solid torus: for each radius squared
t with H_a(t)>ε the allowed polar angles satisfy

    sin²θ > ε/H_a(t).

The allowed t form one interval (t_-,t_+), and the allowed θ form one
interval symmetric about π/2, shrinking to θ=π/2 at both endpoints.
Thus the meridian cross-section in the half-plane ρ>0 is a disk with
smooth boundary, wholly away from the axis; rotating it produces a solid
torus. The exterior R³\closure(Ω_{a,ε})={F_a<ε} is connected. More explicitly,
a point in this strict sublevel set between the radii t_- and t_+ is in one of the excluded polar
caps and can decrease sin²θ to zero at fixed radius without entering the
torus. Points at other radii can first move to the axis without entering
it. Along the axis they can escape to infinity. The same paths handle
the bounded central hole, which is open to infinity along the axis.

For each of the two fixed endpoint a values, the invariant parity
eigenvalues of Ω_{a,ε} converge to those of A_a as ε decreases to zero.
Here is the point that prevents silently retaining an annular obstacle.
The excluded axis segment has H¹ capacity zero in three dimensions.
For a small δ define a cylindrical cutoff χ_δ(ρ) equal to zero for
ρ≤δ², one for ρ≥δ, and log(ρ/δ²)/log(1/δ) between. In a fixed bounded
cylinder its gradient energy is bounded by

    C ∫_{δ²}^{δ} [ρ log²(1/δ)]^{-1} dρ
       = C/log(1/δ) → 0.

Its difference from one has support of volume tending to zero. Multiplying
any smooth compactly supported function of A_a by χ_δ therefore converges
to that function in H¹; smooth cutoffs and approximations give the same
claim with smooth functions supported away from the axis. Rotation and
reflection parity are preserved by this cutoff. Smooth compactly supported
functions are dense in H¹_0(A_a), and symmetry averaging projects an
approximation into either specified sector without increasing its error.
For any fixed finite collection of these approximants, its supports are
compactly inside A_a and separated from the axis. On those supports F_a
has a positive lower bound. For all sufficiently small ε the approximants
belong to H¹_0(Ω_{a,ε}). Min-max therefore gives the upper convergence
bound; Ω_{a,ε}⊂A_a gives the lower bound. This proves the convergence in
both sectors and for each fixed eigenvalue index.

Choose one positive ε below min_a M(a) and small enough that both strict
endpoint inequalities persist. At this fixed ε the domains and sector eigenvalues vary
continuously in a on [a_0,a_1]. To justify the domain dependence, all the
level boundaries stay in a compact set and are regular, uniformly in a.
Near them the smooth vector field

    V_a=-(∂_a F_a)∇F_a/|∇F_a|²

transports F_a=ε to the nearby level boundaries when integrated in a.
A symmetry-invariant cutoff extends it to a smooth bounded vector field
without altering it near the boundary. Its local flows are diffeomorphisms,
equivariant for axial rotations and the equatorial reflection. Pulling
back energy and mass forms and applying min-max, just as in the previous
lemmas, proves the desired continuity; local intervals cover the compact
parameter interval. The intermediate value theorem now gives an a_*
where λ_3^+(Ω_{a_*,ε})=λ_2^-(Ω_{a_*,ε})=λ. Opposite parity gives two
independent real invariant eigenfunctions.

The torus has no nonparallel continuous rotation axis. Its centroid is the
origin by its stated rotations and reflection symmetry. Every rotation
axis preserving a bounded set must contain its centroid. Two nonparallel
axes through the origin generate SO(3), whereas Ω_{a_*,ε} is nonempty
and omits the entire z-axis, inconsistent with SO(3) invariance. Finally
scale by √λ/k and rotate the z-axis to d. This preserves analyticity,
connected exterior and solid-torus topology, and puts the eigenvalue at
the prescribed k². No scattering data are transformed or asserted.

## admissibility and remaining limitation
The domain itself is now an admissible sound-soft obstacle shape, unlike
the annular shape if used as a solid added component. But its constructed
Dirichlet eigenfunctions are **interior auxiliary fields**, not the
physical exterior solution for any original obstacle. No equality between
these eigenfunctions and a coefficient-one plane-plus-outgoing field has
been proved. The geometric strengthening closes a flaw in the first
countertest, not the physical realization arrow.

# lemma lem:shape_moment_test

## statement
Suppose Ω_t is a differentiable smooth domain family with real normal speed
s at Ω_0=Ω, and f_t is a differentiable family of real Dirichlet solutions
of -Δf_t=k²f_t at the fixed k. Write q_f=∂ν f_0. Then, for every real
Dirichlet k² eigenfunction v of Ω,

    ∫∂Ω s q_f q_v = 0.                                  (1)

For the first l=1 eigenspace of a radius-α/k ball, choose basis f_i with
normal traces cω_i, c≠0. If two independent real eigenfunctions persist
at fixed k, the matrix M_ij=∫S² s(ω)ω_iω_j annihilates their two
coefficient vectors. This necessary first-order condition does not force
s=0. In particular s=ω_1ω_2ω_3 gives M=0, while
s=(15ω_3²-3)/2 gives M/(4π)=diag(0,0,1).

## proof
The Eulerian derivative f' solves the same homogeneous Helmholtz equation
inside Ω, and differentiating its moving zero boundary gives f'=-s q_f.
Green's second identity against the real Dirichlet eigenfunction v gives
0=-∫∂Ω f' q_v=∫∂Ω s q_f q_v. This is (1). The assertion is conditional
on the stated differentiable family; it makes no perturbation-theorem
assertion that such a family exists through a multiple eigenvalue.

On the ball the l=1 normal traces have the displayed form by separation
of variables and simplicity of the radial zero. The boundary measure
contributes only the positive radius-squared factor, so (1) gives the
matrix assertion. For the cubic velocity the integrands sω_iω_j have odd
total degree and are odd under ω↦-ω, so all their integrals vanish.
For the other velocity use the uniform sphere averages
E[ω_i²]=1/3, E[ω_3⁴]=1/5, and E[ω_1²ω_3²]=E[ω_2²ω_3²]=1/15;
cross terms vanish by coordinate reflection. The diagonal values are
0,0,1 after dividing by 4π. These averages follow by integrating polar
coordinates, or the general formula

    E[ω_1^{2a}ω_2^{2b}ω_3^{2c}]
       = (2a-1)!!(2b-1)!!(2c-1)!! / (2a+2b+2c+1)!!.

Odd powers integrate to zero and (-1)!!=1. The exact Fraction script
checks these matrices and the annular rational bounds independently of
floating-point arithmetic. The algebraic proof, not the finite check,
establishes the all-parameter statements.

## implication for the selected mechanism
Axisymmetric velocities can formally preserve the l=1 m=±1 pair while
moving m=0; this pair cannot serve the fixed parallel incident wave by
the sector filter. Nonaxisymmetric velocities have a large first-order
kernel, so the necessary moment test does not prohibit them. Neither
vanishing moments nor a finite-order kernel establishes nonlinear
persistence, remote physical controllability, or exact boundary zero.

# lemma lem:exact_added_obstacle_bridge

## statement
If an admissible physical D possesses a separated chamber Ω as defined
above and G_{D∪Ω} is connected, then D and D∪Ω are distinct admissible
obstacles for the original fixed k,d and coefficient-one plane wave, with
exactly the same full complex far fields.

## proof
The two disjoint smooth compact boundaries have positive separation.
Consequently D∪Ω is bounded open with smooth boundary ∂D disjoint-union
∂Ω, and its exterior is connected by the explicit hypothesis. It is
distinct from D since Ω is nonempty and disjoint from closure(D). The
restriction of U_D to G_{D∪Ω} solves Helmholtz, vanishes on both boundary
parts, and has exactly the original incident p and the same outgoing
scattered part near infinity. Uniqueness of the exterior sound-soft
scattering problem identifies this restriction with U_{D∪Ω}. For
completeness, uniqueness follows by the imaginary part of Green's identity
for an outgoing zero-boundary difference, its nonnegative far-field flux,
Rellich's zero-far-field lemma outside a ball, and unique continuation in
the connected exterior. Thus the far-field functions agree exactly in
the common normalization. No rotation, scaling or amplitude change of a
physical field is used.

## first unproved realization
No admissible D and Ω meeting the antecedent have been constructed. In
particular the solid-torus interior eigenfunctions above have not been
realized as the restriction of U_D. This is the first open arrow of the
chosen construction route. The bridge is a conditional implication, not
an existence statement or alternative B. It also does not claim that
all possible original equal-data pairs have this disjoint-added form.

## Reproducibility of this core

All existence and exclusion assertions above are analytic. Run
`exact_shape_tests.py` with the installed interpreter and `-B`; the retained
JSON gives only rational moment/rank tests. No crossing parameter, exterior
field or far-field equality was numerically certified. Read the appended
complete shape-compatibility derivation for the real-control range
obstruction and its separate exact outgoing-mode benchmark.
