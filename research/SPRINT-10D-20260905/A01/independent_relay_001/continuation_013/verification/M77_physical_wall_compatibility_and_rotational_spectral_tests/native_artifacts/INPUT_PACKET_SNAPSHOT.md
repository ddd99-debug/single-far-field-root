Run_id: 20260909T080955Z_2ee7ec0415d4. Statement: # Scoped physical wall compatibility and spectral countertests

Fix k>0, d∈S², and exactly p(x)=exp(ik x·d). Let D be any bounded smooth
open obstacle, possibly disconnected, whose exterior G is connected. Let
U=p+u^s be its physical outgoing sound-soft field. The following assertions
are scoped conclusions, and neither original alternative A nor B is asserted.

1. If Ω is a nonempty bounded connected smooth domain with closure(Ω)
   compactly contained in G, U=0 on ∂Ω, and Ω is invariant under rotations
   about an affine axis c+R n, then n is parallel to d and the real
   rotation-invariant Dirichlet eigenspace of Ω at k² has dimension at
   least two. The obstacle D itself need not have any symmetry.
2. If α is the first positive j_1 zero, any ball of radius α/k has a C¹
   neighborhood among its smooth rotation-equivariant diffeomorphic
   images, about an axis through its center parallel to d, such that none
   of these images can be a chamber as in item 1 for any physical D.
3. Conversely, for every k,d there exists a bounded connected real-analytic
   solid torus with connected exterior, invariant about an axis parallel
   to d and no nonparallel continuous rotation axis, whose real invariant
   Dirichlet eigenspace at k² has dimension at least two. Its fields here
   are auxiliary interior eigenfunctions, with no physical realization
   asserted. An ellipsoidal-annulus version also exists.
4. For a differentiable family of smooth domains and real Dirichlet
   eigenfunctions at fixed k, normal speed s and initial eigenfunction f
   necessarily satisfy ∫ s(∂νf)(∂νv)=0 for every real initial k²
   eigenfunction v. On the first l=1 ball cluster these moments do not
   force s=0: the velocities ω_1ω_2ω_3 and (15ω_3²-3)/2 have normalized
   moment matrices 0 and diag(0,0,1), respectively.
5. Let Σ be a compact connected embedded smooth closed surface in G with
   U=0 on Σ. Write B for its bounded side, Γ=∂D, q_D=∂ν_D U and
   q=∂ν_Σ U, with normals outward from D and B. For smooth real normal
   speeds h on Γ and s on Σ, the derivative of the moving-wall trace is
   L(h,s)=A h+s q, where A h=w_h|Σ and w_h is the unique outgoing
   Helmholtz solution with trace -h q_D on Γ. It obeys
   ∫Σ conj(q)A h=-∫Γ∩B h|q_D|². Thus q is not identically zero and
   the nonzero real functional f↦Im∫Σ conj(q)f annihilates L.
   Solving L(h,s)=f requires f-A h∈q C∞(Σ;R); at zeros of q, projected
   imaginary compatibility alone is insufficient.
6. The projected operator K h=Im(conj(q)A h) is compact from real L²(Γ)
   into each fixed finite Sobolev space on Σ. With P(x,y) the exterior
   Dirichlet Poisson kernel using the outward-from-D normal, its real
   adjoint is K*η=-Im[q_D(y)∫Σ η(x)conj(q(x))P(x,y)dS_x]. In real
   L² its exact range consists of g orthogonal to ker K* for which the
   squared singular inverse coefficients sum to a finite number. This
   necessary projected condition still does not replace smooth real
   divisibility. No bounded right inverse onto an infinite-dimensional
   closed Hilbert target is available.
7. For an auxiliary outgoing Helmholtz Dirichlet solver between concentric
   radii 0<a<R, the spherical-harmonic transfer factors satisfy
   ρ^{l+1}≤|h_l^(1)(kR)/h_l^(1)(ka)|≤ρ^{l+1}exp((kR)²/(l+1)),
   ρ=a/R. The smooth remote trace Σ_{n≥1}ρ^nY_{2n,0} has no L² inner
   Dirichlet preimage, although every finite partial sum does. These are
   arbitrary auxiliary complex controls, not the physical shape law.
8. If a physical D and a chamber Ω as in item 1 without requiring its
   rotation hypothesis actually exist and G_{D∪Ω} is connected, then D
   and D∪Ω are distinct admissible original obstacles with exactly the
   same full complex far fields at the original k,d and coefficient one.

The unresolved original-target implication is existence of a physical D
realizing a complete zero boundary on a useful admissible chamber, with
the separation and connected-exterior conditions in item 8. The spectral
countertests and shape compatibility results do not establish that premise.
. Proof:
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


# Complete supporting real-shape and range derivation

# Real shape compatibility at a hypothetical physical zero wall

Supporting author derivation; no fresh verifier requested. RH_MODE=RETHLAS_ONLY.
Problem namespace: `relay001/continuation_013_postcomparison`.
The inherited requested role is gpt-6-astra / ultra; effective backend identity is UNVERIFIED.

## Scope and hypotheses

Keep the original prescribed real k>0, direction d, and incident field
p(x)=exp(ik x·d) with coefficient one. Let D be any nonempty original
admissible smooth sound-soft obstacle, possibly disconnected, with connected
exterior G. Write U=p+u^s for its physical field and Γ=∂D. Normals ν_D point
from D into G; q_D=∂ν_D U.

The additional hypothesis studied here is a compact connected embedded smooth
surface Σ without boundary contained in G, with U=0 on all of Σ. No existence of such a surface
is asserted. Let B be its bounded side, and let ν_Σ point out of B. Set
q=∂ν_Σ U on Σ. There is a positive distance between Σ and Γ. Apply the
statements separately to connected components if several such surfaces occur.
The connectedness used here selects a component of the proposed extra wall;
it imposes no connectedness hypothesis on the original obstacle class.

This is a strictly separated wall mechanism. An arbitrary original equal-data
pair can have intersecting obstacle boundaries and rough discrepancy chambers;
the results below do not turn their boundaries into a separated Σ.

## 1. Imported shape derivative, with source and applicability

The external result used is the following specialized form of Roland Potthast,
*Fréchet differentiability of boundary integral operators in inverse acoustic
scattering*, Inverse Problems 10 (1994), 431–447, Theorem 7 together with
Corollary 2 and Theorems 4–6. `paper_id=Potthast1994_IP10_431_447`,
`theorem_id=Theorem 7 / Corollary 2 / Theorems 4–6`, `arXiv_id=none`.
Primary full text: https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf
Local complete PDF and extracted text: `POT94.pdf`, `POT94.txt` in this folder.

Complete statement in the real-frequency, sound-soft specialization used here:
for a bounded obstacle with C² boundary, a fixed entire Helmholtz incident
field, and sufficiently small C² real vector deformations of the boundary,
the radiating scattered solution restricted to a compact set separated from
the boundary is Fréchet differentiable with respect to the deformation. At a
reference surface the derivative in direction V is the unique outgoing
Helmholtz solution with boundary data -V·∇U=-(V·ν_D)∂ν_D U. Its incident-field
derivative is zero. The boundary integral operators and their inverses, and
the remote potential operator, are differentiated on a fixed reference
boundary. There is no exclusion of real interior Dirichlet eigenfrequencies
for the combined-field representation.

Paper-context definitions: its R^s is the map from boundary to scattered field,
not intensity; its vector h is our V, not our scalar normal speed; its total
u is our U; its radiation condition is outgoing. Section 2 uses the combined
single/double layer operator I+K-iηS with real η≠0. Section 5 proves the
boundary characterization by differentiating that representation and taking
its boundary limit. The full Section 5 proof was read, including its final
continuity lemma. That proof treats the most singular potential estimate at
k=0 and states the same argument for k≠0; the Helmholtz kernel differs from
the Laplace kernel by a less singular smooth radial expansion. The remote
kernel estimates in Theorem 5 directly explain smoothing across separation.

The original problem allows disconnected D. The use of the result on a finite
union of boundary components introduces no new mathematical restriction:
cross-component kernels have positive separation and are smooth, while the
diagonal differentiability estimates are precisely the local estimates in
the paper. Invertibility of the combined field uses exterior uniqueness in
the connected G and the interior impedance energy identity on each component.
The latter identity holds on each bounded component separately. Smooth compact
boundary has finitely many components, since a compact manifold has a finite
connected chart cover. Thus the same proof and operator formula apply.

This derivative theorem is not an inverse theorem. It neither supplies a
right inverse nor changes a curve of complex zeros into a zero surface.

## 2. Exact real projection and the zero-derivative issue

### Statement

Let h∈C∞(Γ;R) and s∈C∞(Σ;R) be normal speeds of Γ and Σ. Define w_h by

    (Δ+k²)w_h=0 in G,    w_h=-h q_D on Γ,    w_h outgoing,

and define A h=w_h|Σ. The derivative of the moving-wall trace is

    L(h,s)=A h+s q.                                      (2.1)

The deformations are C²-differentiable smooth normal-graph families at zero.
Smooth compactly supported vector extensions in disjoint tubular
neighborhoods realize these motions. For sufficiently small parameters they
are diffeomorphisms and preserve original admissibility and separation.

For a prescribed smooth complex correction f, solving L(h,s)=f requires

    K h=g,  K h:=Im(conj(q) A h),  g:=Im(conj(q)f).        (2.2)

If q has no zeros, (2.2) is also sufficient, with

    s=Re(conj(q)(f-A h))/|q|².                            (2.3)

In general the necessary and sufficient condition is instead

    f-A h ∈ q C∞(Σ;R).                                  (2.4)

On {q≠0}, the quotient (f-A h)/q must be real and must extend as a smooth
real function across all zeros of q, with equality f-A h=q s there.

### Proof

Differentiate U_t(y+t hν_D)=0 on Γ. The incident field is fixed, so the
Eulerian derivative w_h is outgoing and has the boundary trace -h q_D.
The source result in Section 1 justifies differentiability. At Σ, the chain
rule gives w_h+s∂ν_Σ U, because the reference trace is zero and all tangential
derivatives vanish. This proves (2.1). Multiplication by conj(q) and imaginary
part eliminate real s, proving (2.2). When q≠0, a complex number r is a real
multiple of q exactly when Im(conj(q)r)=0, and its real multiplier is
Re(conj(q)r)/|q|². Compactness of Σ makes (2.3) smooth when q is nowhere zero.
Allowing zeros yields exactly (2.4), by the definition of a smooth real
multiplier. This also proves necessity, not merely an off-zero condition.

### Exact local countertest at zeros of q

The projection and vanishing on {q=0} do not suffice. In Euclidean coordinates
(x,y,t), for the same real k, let

    U_0(x,y,t)=exp(iky)t(x²-t²/3),   W(x,y,t)=exp(iky)x.

Both solve (Δ+k²)u=0 exactly: the y derivative cancels k², while
∂x²[t(x²-t²/3)]=2t and ∂t²[t(x²-t²/3)]=-2t. On the plane t=0,
U_0=0, q_0=exp(iky)x², and r=W|{t=0}=exp(iky)x. Hence
Im(conj(q_0)r)=0 and r vanishes whenever q_0 does. But r/q_0=1/x away from
x=0, so no continuous, hence no smooth, real s satisfies r=s q_0 on a patch
meeting x=0. This is a local Helmholtz countertest of the divisibility claim.
It is not a globally outgoing physical obstacle construction. Also it fixes
h=0; it does not prove other physical controls cannot alter the residual.

## 3. Explicit physical cokernel from flux conservation

### Statement

Every hypothetical complete wall in the above scope obeys

    ∫Σ conj(q) A h dS = -∫Γ∩B h |q_D|² dS.               (3.1)

Consequently

    ∫Σ K h dS=0,
    Im ∫Σ conj(q)L(h,s)dS=0                              (3.2)

for all real h,s. The function q is not identically zero. Thus the nonzero
real-linear functional f↦Im∫Σ conj(q)f annihilates the full trace derivative;
under the real L² complex pairing, L* has the nonzero vector i q in its kernel.
In particular the smooth complex target f=i q cannot be canceled by h,s.
No assumption that q is pointwise nonzero is needed.

### Proof

Set E=B\closure(D). Since Σ and Γ are disjoint smooth compact surfaces, E is
a bounded smooth domain, possibly disconnected; its boundary is Σ together
with the original boundary components lying in B. A component of D cannot
cross Σ because Σ is contained in G. All claims can be summed over components
of E. On Γ∩B the outward normal of E is -ν_D, while on Σ it is ν_Σ.

Apply Green's second identity to conj(U) and w_h. Both solve the same real
Helmholtz equation throughout E. U is zero on its entire boundary. Therefore

    0 = ∫∂E [conj(U)∂ν w_h-w_h∂ν conj(U)]
      = -∫Σ w_h conj(q) + ∫Γ∩B w_h conj(q_D)
      = -∫Σ w_h conj(q) - ∫Γ∩B h|q_D|².

This is (3.1). Its right side is real; adding s q adds only the real integral
∫Σ s|q|². This proves (3.2). If q vanished identically, U would have zero
Dirichlet and normal traces on Σ. Zero extension across any small surface
patch would be a weak Helmholtz solution, hence analytic by its harmonic lift
exp(kt)U in one extra coordinate. Unique continuation would give U=0 in
connected G, contradicting the coefficient-one plane plus an O(1/r) outgoing
scattered field at infinity. Thus ∫Σ|q|²>0. With f=i q the annihilating
functional equals ∫Σ|q|² and is nonzero, proving the last assertion.

### Why this is not a nonlinear nonexistence proof

The exact physical flux identity is already

    ∫Σ Im(conj(U_D)∂ν_Σ U_D)dS=0                         (3.3)

for every smooth closed Σ in G, even when its trace is not zero. Integrate
div Im(conj(U_D)∇U_D)=0 over E and use the zero physical trace on Γ. Differentiating
(3.3) at a zero wall yields (3.2), up to an irrelevant overall sign.

Thus f=i q is a countertest to arbitrary trace control, not an attainable
physical first-order defect. Every physical tangent automatically satisfies
the same conservation compatibility. Removing this cokernel or restricting
the target space is necessary in a proposed correction scheme, and can be
legitimate. The identity does not prove that a suitable constrained nonlinear
scheme fails. It also does not prove that the mean-zero condition is sufficient.

## 4. Remote compactness, exact adjoint, and actual range

### Statement and proof

Let G_D(x,y) be the outgoing exterior Dirichlet Green function, normalized by
(Δ_x+k²)G_D(x,y)=-δ_y and G_D=0 on Γ. Put

    P(x,y)=∂ν_D(y)G_D(x,y),  x∈Σ, y∈Γ.

Exterior Green representation has this positive sign because the exterior
domain normal on Γ is -ν_D. It gives

    A h(x)=-∫Γ P(x,y)q_D(y)h(y)dS_y.                     (4.1)

The kernel is smooth on Σ×Γ: the variables are separated, the boundary is
smooth, and the Green solution has smooth Dirichlet boundary regularity away
from its pole. Equivalently this follows by the bounded combined-field
inverse and the remote smooth potential in Section 1. Formula (4.1) extends
A from smooth h to L²(Γ;R); every derivative on Σ is bounded by C_m||h||L².
Thus A, and K h=Im(conj(q)A h), are compact into each fixed finite Sobolev
space on Σ, since one can bound one additional derivative and use compact
Sobolev embedding. This extension permits rough mathematical controls;
smooth genuine shape controls are a smaller admissible set.

With real L² pairings, direct Fubini gives the exact adjoint

    (K*η)(y)=-Im[ q_D(y)∫Σ η(x)conj(q(x))P(x,y)dS_x ].    (4.2)

For η=1 it vanishes identically by (3.1), first against every smooth real h,
then by density. This formula uses a complex bilinear kernel inside an
imaginary part; it is the adjoint of a real operator. No incoming/outgoing
conjugation convention is implicit.

For completeness, a real compact operator has singular vectors e_j,f_j and
positive singular numbers σ_j for its nonzero singular spectrum, with
K e_j=σ_j f_j and K*f_j=σ_j e_j. Their closed spans are (ker K)⊥ and
closure(range K), respectively. The complete L² range criterion is

    g∈range K  iff  g⊥ker K* and
                       ∑j |(g,f_j)L²|²/σ_j² < ∞.        (4.3)

Indeed, any solution's e_j coefficients must equal (g,f_j)/σ_j, so square
summability is necessary. Conversely these coefficients define h∈L² by
the displayed condition; applying bounded K and using g⊥ker K* gives K h=g.
Adding an arbitrary element of ker K gives every solution. For finite rank,
the same statement uses a finite sum. These are elementary consequences of
the spectral theorem for the positive compact operator K*K; no scattering
claim is encoded in that theorem.

Orthogonality alone characterizes the closure of the range, not its range.
Even after removing the explicit constant cokernel, no infinite-dimensional
fixed Sobolev target admits a bounded right inverse for K. If K R were the
identity on such a closed Hilbert target and R were bounded, the identity
would be compact; an orthonormal sequence disproves compactness. In fact a
compact operator from a Hilbert space cannot be onto an infinite-dimensional
Hilbert space: restriction to the orthogonal complement of its kernel and
the bounded inverse theorem would give that bounded right inverse.

This does not exclude inversion on a smaller compatible range with stronger
norms, an unbounded inverse used with additional estimates, special exact
defects, analytic methods with loss, or a nonperturbative construction. At
zeros of q, even a solution of (4.3) must still satisfy Section 2's smooth
real divisibility condition before it supplies a genuine wall motion.

## 5. Exact sphere benchmark: finite-mode correction need not converge

This benchmark uses a genuine outgoing exterior Helmholtz Dirichlet solver,
but arbitrary complex boundary controls, not the physical plane-wave shape
law. Its observation sphere is not claimed to be a physical zero wall.
It tests the proposed inference from arbitrarily accurate finite-mode
correction to an exact smooth correction.

### Statement

Fix any k>0 and 0<a<R. Use angular L²(S²) norms at both radii and let T map
the Dirichlet data of an outgoing solution at r=a to its trace at r=R. On a
normalized spherical harmonic Y_lm,

    T Y_lm = τ_l Y_lm,
    τ_l=h_l^(1)(kR)/h_l^(1)(ka),  ρ=a/R∈(0,1).            (5.1)

For every l≥0,

    ρ^(l+1) ≤ |τ_l| ≤ ρ^(l+1)exp((kR)²/(l+1)).          (5.2)

The smooth trace

    g = ∑n≥1 ρ^n Y_(2n,0)                               (5.3)

is not T f for any f∈L²(S²;C), although every finite sum in (5.3) is exactly
attainable. Its inverse coefficients are not even bounded, hence cannot
come from a smooth boundary function. Every finite truncation is a smooth
outgoing solution. The exact modes therefore expose a failure of the
infinite correction limit, with no floating-point premise.

### Proof

Separation of variables gives the radial ODE with outgoing solution
h_l^(1)(kr); its real and imaginary parts have a nonzero Wronskian, so its
denominator at positive real ka cannot vanish. This proves (5.1).

The exact finite Hankel formula, used and derived in retained M11 Section 7,
is

    h_l^(1)(z)=(-i)^(l+1)e^(iz)/z
              ∑m=0^l i^m(l+m)!/[m!(l-m)!(2z)^m].

It follows either by its order recurrence from h_0=-i e^(iz)/z, or by
substitution in the radial ODE and outgoing normalization. Its modulus is

    |h_l^(1)(z)|²=z^-2 Q_l(z),
    Q_l(z)=∑j=0^l c_lj z^-2j,
    c_lj=(l+j)!/(l-j)! · (2j)!/[4^j(j!)²] >0.             (5.4)

To verify the product coefficients without assuming away cancellations,
let v=z h_l^(1)(z). Its ODE v''+[1-l(l+1)/z²]v=0 implies

    Q_l'''+4[1-l(l+1)/z²]Q_l'+4l(l+1)Q_l/z³=0.

The finite product is even in 1/z with constant coefficient one. Matching
coefficients in this ODE gives

    c_l,j+1/c_lj=(2j+1)(l-j)(l+j+1)/(2(j+1)),

which proves (5.4). This is the identity reused from M11; the transfer bound
and range countertest below are the new application.

The squared transfer is

    |τ_l|²=ρ² Q_l(kR)/Q_l(ka).

The ratio is a weighted average of ρ^(2j), j=0,…,l, with positive weights
c_lj(ka)^(-2j). Its minimum is ρ^(2l), proving the lower bound in (5.2).
For the upper bound reverse the coefficients. If j=l-s and s≥1,

    c_l,j/c_l,j+1
      =2(j+1)/[(2j+1)s(l+j+1)] ≤ 2/[s(l+1)].

Multiplying the inequalities yields

    c_l,l-m/c_ll ≤ [2/(l+1)]^m/m!.

Consequently

    c_ll z^-2l ≤ Q_l(z)
        ≤ c_ll z^-2l ∑m=0^l [2z²/(l+1)]^m/m!
        ≤ c_ll z^-2l exp(2z²/(l+1)).

Use the upper bound at kR and the lower at ka and take square roots. This
proves (5.2), including l=0. The finite-harmonic partial sums in (5.3)
converge in every Sobolev norm because exponential coefficient decay beats
every polynomial in degree; compact-manifold Sobolev embedding makes g
C∞. If g=T f, uniqueness of harmonic coefficients forces

    |f_(2n,0)| = ρ^n/|τ_(2n)|
       ≥ ρ^(-n-1)exp(-(kR)²/(2n+1)) → ∞.

This contradicts square summability, proving nonattainability. Every finite
sum has the finite inverse with coefficients ρ^n/τ_(2n), proving the asserted
opposing finite-dimensional behavior.

For the prescribed k one may take a=1/k and R=2/k directly. Then ka=1,
kR=2 and ρ=1/2, without transforming the physical problem or changing any
incident amplitude. No incident field is part of this auxiliary control
benchmark. `exact_mode_test.py` checks (5.4), both finite rational transfer
bounds, and the inverse coefficients by exact Fraction arithmetic through
degree 80. The all-degree proof is the argument above, not that finite test.

## 6. Targeted retained-proof comparison and failure record

The complete staged M8 statement, proof, and auxiliary vortex, and the complete
M11 statement and proof with source audit were read in this helper after its
saved preliminary judgment. The attached M11 response was read as historical
evidence. No first-pass read is retroactively asserted.

M8 already establishes nonzero phase periods in each nonzero component of a
physical discrepancy chamber using its complete cutoff/phase-lift argument.
Its explicit outgoing monopole is nonphysical. M11 already establishes an
actual physical local regular vortex, with the complete fixed-radius window
limit, isolated degree-one pole, sequential parameter choices, edge-capacity
approximation, Mosco limits, and outgoing variational convergence. The
first-pass globally closed nodal ring and positive-volume periodic current
construction have different stated content; this helper does not re-audit
or promote them. M11 supplies neither of those global constructions.

What fails here is the further implication that the physical local vortex
can be promoted to a complete zero wall by arbitrary real shape correction.
No such sufficient implication follows from M11's C¹ convergence. Section 2
identifies the exact linear compatibility, Section 3 gives an intrinsic
physical cokernel, and Section 5 shows why finite trace correction does not
imply a convergent exact control. Those are real opposing arguments to
specific shortcuts. They do not show that every nonlinear physical route fails.

## 7. Original endpoint and first unproved arrow

Neither original alternative is resolved. The single first open arrow for
this mechanism is:

    an actually attainable physical near-wall configuration satisfying all
    range/divisibility conditions
      => an exact complete complex zero boundary of an admissible distinct
         second obstacle, or a proof that no original equal-data pair exists.

There is no current proof of the premise for a useful near-wall family, no
controlled infinite-dimensional nonlinear correction, and no second-obstacle
admissibility/equal-far-field conclusion. These are descriptions of the same
unclosed realization arrow, not accepted extra hypotheses. The separated-wall
analysis also does not cover every original overlapping equal-data geometry.
The quantitative sphere benchmark is auxiliary; the local polynomial example
is auxiliary; no computed residual or partial-mode equality is a terminal
claim. No verifier, formalization, or root publication was duplicated.

## Reproducibility

Read this complete file and the complete retained proofs named in
`SOURCE_COVERAGE.md`. Run, from the isolated generation workspace:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B results/relay001/continuation_013_postcomparison/shape_compatibility/exact_mode_test.py

The script reads only its own inputs/constants and writes its exact JSON
inside this helper folder. `-B` prevents bytecode output. Existing Poppler
extracted `POT94.txt`; no runtime or package was installed. Root owns any
subsequent complete fresh verification. This file is supporting author work.


# theorem thm:scoped_postcomparison_results

## statement

# Scoped physical wall compatibility and spectral countertests

Fix k>0, d∈S², and exactly p(x)=exp(ik x·d). Let D be any bounded smooth
open obstacle, possibly disconnected, whose exterior G is connected. Let
U=p+u^s be its physical outgoing sound-soft field. The following assertions
are scoped conclusions, and neither original alternative A nor B is asserted.

1. If Ω is a nonempty bounded connected smooth domain with closure(Ω)
   compactly contained in G, U=0 on ∂Ω, and Ω is invariant under rotations
   about an affine axis c+R n, then n is parallel to d and the real
   rotation-invariant Dirichlet eigenspace of Ω at k² has dimension at
   least two. The obstacle D itself need not have any symmetry.
2. If α is the first positive j_1 zero, any ball of radius α/k has a C¹
   neighborhood among its smooth rotation-equivariant diffeomorphic
   images, about an axis through its center parallel to d, such that none
   of these images can be a chamber as in item 1 for any physical D.
3. Conversely, for every k,d there exists a bounded connected real-analytic
   solid torus with connected exterior, invariant about an axis parallel
   to d and no nonparallel continuous rotation axis, whose real invariant
   Dirichlet eigenspace at k² has dimension at least two. Its fields here
   are auxiliary interior eigenfunctions, with no physical realization
   asserted. An ellipsoidal-annulus version also exists.
4. For a differentiable family of smooth domains and real Dirichlet
   eigenfunctions at fixed k, normal speed s and initial eigenfunction f
   necessarily satisfy ∫ s(∂νf)(∂νv)=0 for every real initial k²
   eigenfunction v. On the first l=1 ball cluster these moments do not
   force s=0: the velocities ω_1ω_2ω_3 and (15ω_3²-3)/2 have normalized
   moment matrices 0 and diag(0,0,1), respectively.
5. Let Σ be a compact connected embedded smooth closed surface in G with
   U=0 on Σ. Write B for its bounded side, Γ=∂D, q_D=∂ν_D U and
   q=∂ν_Σ U, with normals outward from D and B. For smooth real normal
   speeds h on Γ and s on Σ, the derivative of the moving-wall trace is
   L(h,s)=A h+s q, where A h=w_h|Σ and w_h is the unique outgoing
   Helmholtz solution with trace -h q_D on Γ. It obeys
   ∫Σ conj(q)A h=-∫Γ∩B h|q_D|². Thus q is not identically zero and
   the nonzero real functional f↦Im∫Σ conj(q)f annihilates L.
   Solving L(h,s)=f requires f-A h∈q C∞(Σ;R); at zeros of q, projected
   imaginary compatibility alone is insufficient.
6. The projected operator K h=Im(conj(q)A h) is compact from real L²(Γ)
   into each fixed finite Sobolev space on Σ. With P(x,y) the exterior
   Dirichlet Poisson kernel using the outward-from-D normal, its real
   adjoint is K*η=-Im[q_D(y)∫Σ η(x)conj(q(x))P(x,y)dS_x]. In real
   L² its exact range consists of g orthogonal to ker K* for which the
   squared singular inverse coefficients sum to a finite number. This
   necessary projected condition still does not replace smooth real
   divisibility. No bounded right inverse onto an infinite-dimensional
   closed Hilbert target is available.
7. For an auxiliary outgoing Helmholtz Dirichlet solver between concentric
   radii 0<a<R, the spherical-harmonic transfer factors satisfy
   ρ^{l+1}≤|h_l^(1)(kR)/h_l^(1)(ka)|≤ρ^{l+1}exp((kR)²/(l+1)),
   ρ=a/R. The smooth remote trace Σ_{n≥1}ρ^nY_{2n,0} has no L² inner
   Dirichlet preimage, although every finite partial sum does. These are
   arbitrary auxiliary complex controls, not the physical shape law.
8. If a physical D and a chamber Ω as in item 1 without requiring its
   rotation hypothesis actually exist and G_{D∪Ω} is connected, then D
   and D∪Ω are distinct admissible original obstacles with exactly the
   same full complex far fields at the original k,d and coefficient one.

The unresolved original-target implication is existence of a physical D
realizing a complete zero boundary on a useful admissible chamber, with
the separation and connected-exterior conditions in item 8. The spectral
countertests and shape compatibility results do not establish that premise.

## proof

Items 1–4 follow from the rotational filter, near-ball stability, annulus/solid-torus crossing and moment lemmas above. Items 5–7 follow from the complete supporting derivation, Sections 1–5. Item 8 is the exact added-obstacle bridge. All hypotheses are retained in their statements. This proves the scoped implications and auxiliary countertests, without establishing the physical existence premise of item 8. No original alternative is concluded.


# Complete accompanying file: SOURCE_COVERAGE.md

```text
# Source coverage and exact use

The authoritative input is `data/relay001/continuation_013_postcomparison.md`.
The complete M8 and M11 sources are listed in COMPARISON.md. Native memory
stores preliminary judgment, comparison ordering, searches, attempts,
countertests and failures in the new problem namespace.

## Public primary sources actually obtained and read

1. Stefanov and Uhlmann, *Local Uniqueness for the Fixed Energy Fixed Angle
   Inverse Problem in Obstacle Scattering*, author PDF
   https://www.math.purdue.edu/~stefanov/publications/obst.pdf .
   `paper_id=Stefanov_Uhlmann_Local_Uniqueness_Fixed_Energy_Fixed_Angle`,
   `theorem_id=Theorem 1`, `arXiv_id=none recorded`.
   Complete extracted article read, including the proposition and all proofs.
   Its precise local result is: for fixed k>0, direction θ in dimension
   n≥2, compact C² obstacles O_-⊂O_+ with connected complements and
   Vol(O_+\O_-)<ω_n k^{-n} enclose O_1,O_2; equality of their complete
   angular scattering amplitudes at that fixed incidence and frequency
   implies O_1=O_2. This is diagnostic for the abandoned fiber argument,
   not a premise of the new scoped theorem. The thin-shell condition
   supplies a Poincaré contradiction on a bounded discrepancy. Arbitrary
   pairs need not have such an enclosing shell; local uniqueness does not
   make an entire far-field fiber connected.

2. Borges and Lai, *Inverse scattering reconstruction of a three dimensional
   sound-soft axis-symmetric impenetrable object*, arXiv:2005.01541v1,
   https://arxiv.org/abs/2005.01541 .
   `paper_id=Borges_Lai_2020_Axisymmetric`, `theorem_id=3.1`.
   Downloaded PDF and extracted text. The initial whole-text tool output
   was truncated; a subsequent nontruncated read covered the complete
   theorem and proof at text lines 279–363, and a separate read covered
   the derivative and Newton context. The theorem assumes two sound-soft
   scatterers sharing the fixed rotation axis, nonparallel plane-wave
   incidence, and equal scattered fields on an enclosing measurement
   sphere; it concludes equality of the scatterers. Its finite-eigenspace
   Fourier argument is closely related to the nonparallel chamber test.
   The new proof uses local generator polynomials so the actual D need
   not be rotation invariant, and treats the parallel orientation through
   the invariant sector. Neither theorem covers arbitrary nonsymmetric
   discrepancies. The paper's multifrequency reconstruction is not used.
   No global literature-priority claim is made.

3. Potthast, *Fréchet differentiability of boundary integral operators in
   inverse acoustic scattering*, Inverse Problems 10 (1994), 431–447,
   DOI https://doi.org/10.1088/0266-5611/10/2/016 .
   Primary PDF https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf .
   `paper_id=Potthast1994_IP10_431_447`,
   `theorem_id=Theorem 7, Corollary 2, Theorems 4–6`, `arXiv_id=none`.
   The helper read the complete extracted article; root read its complete
   supplied proof, then the extracted Theorems 5–7/Corollary 2 and complete
   Section 5 including the last continuity lemma. Some PDF formulas are
   damaged in extraction, so the new proof explicitly derives the boundary
   chain rule and records the representation theorem's scope. The exact
   specialization and disconnected-component applicability appear in the
   complete appended proof, before use of the derivative. This is a
   differentiability theorem, not a surjectivity or inverse theorem.

The first two PDFs and extracted texts are in the new `refs/public` folder;
the Potthast files are in the new helper result folder. No runtime or
package was installed. Only existing Python and Poppler were used.

## Retrieval and skill record

Native `search_arxiv_theorems` was used on physical shape derivatives,
rotation/chamber compatibility, and invariant spectral multiplicity. The
queries returned mostly unrelated medium, fractional, layered, graph and
symmetry problems; none was silently imported. A result for arXiv:1505.02453
Theorem 3 concerns differentiable eigenvalue branches under a simple
splitting condition. It was not used to assume such a branch exists here;
the moment lemma explicitly assumes differentiability and proves only its
necessary condition. Web fallback found the primary sources above.
The helper's three separate native searches and rejection reasons are
preserved in its SOURCE_COVERAGE.md and native memory.

Native math skills used adaptively include obtain-immediate-conclusions,
search-math-results, construct-counterexamples, direct-proving,
propose-subgoal-decomposition-plans and identify-key-failures. Their outputs
are persisted. No proof-verification skill was invoked on these scoped
claims because the current input reserves full fresh requests to root.

```


# Complete accompanying file: COMPARISON.md

```text
# Complete targeted comparison and corrected scope

The full new input was read and native memory initialized under
`relay001/continuation_013_postcomparison`. The independent judgment and
research of the frozen first pass preceded the newly staged M8/M11 read.
The first pass did not demonstrably read those later staged files; this
continuation does not retroactively change that fact.

All six supported retained files in the new reference directory were read,
including every part of M11's Mosco limit and source audit. The historical
M11 response is evidence of its historical scoped check only.

| Content | Complete retained proof | Correct continuation treatment |
|---|---|---|
| Nonzero phase period for a hypothetical physical discrepancy | M8 proves it in every connected nonzero component using truncation and amplitude cutoffs | Reused, not a first-pass novelty; M8's quantifier is stronger than merely finding one such component |
| Explicit monopole vortex | M8's outgoing example has a codimension-two circle zero and no full sound-soft boundary | Auxiliary; it is not a physical obstacle |
| Physical local regular vortex | M11 uses fixed-radius small windows, an isolated l=1 pole, then smooth solid approximation | Already physically realized in M11; generic physical local vortex existence is not new here |
| M11 solid approximation | Complete edge-capacity cutoff, recovery/liminf, outer DtN coercivity and compactness arguments were supplied | Read in full; no alleged missing Mosco proof remains |
| Explicit globally closed nodal ring and positive-volume periodic current region | Not asserted by M8 or M11 | Distinct stated first-pass content, with its frozen certificates left to root's pending full verification; no global priority claim |
| Physical finite-volume recurrence | Not the same proof as M8's phase-lift contradiction | Distinct first-pass reasoning, without claiming phase-period priority |
| Full complex closed zero boundary or two equal-data original obstacles | Neither retained proof nor the first-pass ring/current construction supplies one | Still the original endpoint, not replaced by a local vortex or periodic stream torus |

The complete comparison motivated a further mechanism: real shape variation
and spectral control of a full added zero boundary. Three proposals were
screened: unrestricted wall correction, symmetry-sector control of a
candidate wall, and continuation along a constant-far-field fiber. The
first two were developed together; the last encounters the distinction
between local uniqueness and global injectivity.

The new sphere-transfer argument reuses M11's finite Hankel identity, with
a full derivation retained in the new proof. The capacity-zero technique
used to open an annulus along an axis is related to M11's edge cutoff;
the new torus level geometry, parity crossing and connected-exterior
argument are written out. M8's constant-phase obstruction is explicitly
reused in the new spectral projector argument.

No other lane's anticipated result is imported. M74 and M75 were reported
RUNNING in the new input; this continuation neither observed nor assumes
their later verdicts. Root owns the full fresh verification requests.

```


# Complete accompanying file: FAILURES.md

```text
# Actual opposing arguments and the remaining arrow

1. **Unrestricted real shape correction onto complex wall traces is false.**
   At a hypothetical complete physical wall, Green's identity supplies the
   exact nonzero cokernel f↦Im∫conj(q)f. The target i q violates it.
   This target is an arbitrary trace defect, not an attainable physical
   tangent, so the argument does not establish physical nonexistence.
2. **Projected compatibility across q=0 is insufficient.** The exact
   local Helmholtz fields e^{iky}t(x²-t²/3) and e^{iky}x yield q=e^{iky}x²
   and residual e^{iky}x. The projection and zero-set vanishing hold,
   but the required real quotient is 1/x, not a smooth wall speed.
3. **Finite correction does not establish an exact smooth correction.**
   The complete outgoing sphere-transfer example has every finite modal
   truncation in the range but its smooth limiting target outside even
   the L² range. The actual proof controls every degree; the Fraction
   computation only checks finite identities. Physical controls are more
   restricted than that auxiliary arbitrary complex control model.
4. **A symmetry-protected pair is not enough for parallel incidence.**
   Projecting the physical field onto m=0 preserves coefficient-one p.
   That sector must have real dimension at least two. The l=1 ball triplet
   has only one m=0 member; its small equivariant shape images fail too.
5. **Universal invariant-sector simplicity is false, even with connected
   exterior.** The parity-crossing construction gives analytic solid tori
   with two m=0 eigenfunctions at prescribed k². The earlier annular
   test alone did not check added-obstacle admissibility; its opposing
   topology and the strengthened torus proof are both retained.
6. **First-order spectral moments do not forbid nonsymmetric changes.**
   The exact nonzero cubic velocity has identically zero splitting moment
   matrix. This does not prove persistence at higher orders.
7. **Local uniqueness does not prove global injectivity.** The full
   Stefanov–Uhlmann proof excludes pairs in a sufficiently thin enclosing
   shell. It supplies no path between arbitrary equal-data obstacles.
   Even the elementary smooth map t↦(cos t,sin t) has nonzero derivative
   and local injectivity but repeated values at isolated parameter points.
   That example refutes the logical inference, not the scattering target.

There is one first open arrow for the chosen construction route:

> Realize a useful admissible chamber (the analytic torus is one tested
> candidate) as the complete complex zero boundary of a coefficient-one
> physical field U_D, with closure(Ω)⊂G_D and G_{D∪Ω} connected.

The current work has not even supplied a physical near-wall family meeting
the required exact range conditions. If this realization arrow were closed,
the proved added-obstacle bridge would give original alternative B. Without
it there is no pair, and no argument here excludes all original pairs.
Arbitrary overlapping, nonrotational or rough discrepancy geometry also
lies outside the separated-wall tests. These limitations are not extra
assumptions imposed on alternative A.

```


# Complete accompanying file: exact_shape_tests.py

```python
"""Exact rational checks for the shape/spectral tests; no physical counterpair.
Uses only the installed Python standard library. No numerical eigenvalue
or scattering solve is asserted. Analytic existence arguments are in PROOF.md.
"""
from fractions import Fraction as F
import json

def double_factorial(n):
    v = 1
    while n > 0:
        v *= n
        n -= 2
    return v

def sphere_average(exponents):
    if any(n % 2 for n in exponents):
        return F(0)
    numerator = 1
    for n in exponents:
        numerator *= double_factorial(n - 1)
    return F(numerator, double_factorial(sum(exponents) + 1))

def moment_matrix(poly):
    ans = []
    for i in range(3):
        row = []
        for j in range(3):
            value = F(0)
            for exponents, coefficient in poly.items():
                powers = list(exponents)
                powers[i] += 1
                powers[j] += 1
                value += coefficient * sphere_average(powers)
            row.append(value)
        ans.append(row)
    return ans

cubic = moment_matrix({(1, 1, 1): F(1)})
axisymmetric = moment_matrix({(0, 0, 0): F(-3, 2), (0, 0, 2): F(15, 2)})
assert cubic == [[F(0)] * 3 for _ in range(3)]
assert axisymmetric == [[F(0), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(1)]]

a = F(9, 10)
width = 1 - a
thin_parity_gap_lower = 20 - 12 / (a * a)
# pi^2 > 9 is a deliberately weak analytic lower bound.
even_second_radial_gap_lower = 3 * 9 / (width * width) - 20 / (a * a)
odd_second_radial_gap_lower = 3 * 9 / (width * width) + 2 - 12 / (a * a)
assert min(thin_parity_gap_lower, even_second_radial_gap_lower, odd_second_radial_gap_lower) > 0

report = {
    "claim_scope": "Exact spherical moments and thin-annulus comparison constants only",
    "arithmetic": "fractions.Fraction; normalized moments mean (4*pi)^-1 integral on S^2",
    "cubic_velocity_xyz_moment_matrix": cubic,
    "axisymmetric_velocity_(15z2-3)/2_moment_matrix": axisymmetric,
    "annulus_inner_radius": a,
    "even_third_minus_odd_second_lower_bound": thin_parity_gap_lower,
    "even_radial_rank_gap_lower_bound": even_second_radial_gap_lower,
    "odd_radial_rank_gap_lower_bound": odd_second_radial_gap_lower,
    "assertions_passed": True,
    "not_asserted": ["physical full zero wall", "equal far fields", "computed crossing parameter", "original uniqueness"]
}
print(json.dumps(report, default=str, indent=2, sort_keys=True))

```


# Complete accompanying file: SOURCE_COVERAGE.md

```text
# Source and read coverage

Full current input read: `data/relay001/continuation_013_postcomparison.md`.
Native `AGENTS.md` read. Native memory initialized in the new namespace before
reasoning; helper preliminary judgment saved before retained-proof comparison.

Complete retained files read from the new reference directory:

- M8_STATEMENT.md
- M8_PROOF.md
- M8_COMPLETE_AUXILIARY_VORTEX.md
- M11_STATEMENT.md
- M11_PROOF_WITH_SOURCE_AUDIT.md (all sections 1–8 and source audit)
- M11_ACTUAL_SCOPED_RESPONSE.json (historical evidence only)

M11 was read in nontruncated split calls after an initially truncated combined
tool response. No inference relies on omitted text. M8/M11 comparison and
exact reused content are stated in Sections 5–6 of STATEMENT_AND_PROOF.md.

Native skills read and used: obtain-immediate-conclusions, search-math-results,
construct-counterexamples. User-authorized new write roots supersede the search
skill's generic downloads-directory suggestion.

Native theorem searches (all performed before accepting related conclusions):

1. Sound-soft real shape derivative, separated compact trace, adjoint range.
   Results included arXiv:2007.11220 Theorem 1.1 and arXiv:2001.10279 Theorem 3.1.
   Neither was imported: the first concerns a different boundary functional
   with an extra spectral hypothesis; the second is two-dimensional layered
   two-incidence phaseless scattering. Other hits were irrelevant.
2. Imaginary Green identity and zero-mean projected shape obstruction.
   Results included arXiv:2211.11329 Lemma 2.1, a rough-interface Green identity,
   plus unrelated geometry/flow results. None was imported; the required
   physical real-shape identity was derived directly.
3. Spherical outgoing trace transfer and nonattainable smooth modal limits.
   Results were irrelevant spectral/zeta/fractal statements; none imported.
   The complete transfer proof was constructed from the explicit radial ODE.

Web fallback searched primary shape derivative literature and located:

- Potthast 1994, Inverse Problems 10, 431–447, DOI
  https://doi.org/10.1088/0266-5611/10/2/016
  Full author-research PDF hosted by ETH:
  https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf
  Downloaded in this helper folder; extracted by installed `pdftotext -layout`.
  Entire extracted article was read across calls, including Section 2 notation,
  Sections 3–4 kernel/inverse differentiability arguments, Section 5 derivative
  characterization and final continuity lemma. The selected theorem, meanings,
  disconnected-component extension and limitations appear in the proof.
- Djellouli–Farhat 1999 JMAA and Djellouli–Farhat–Mandel–Vanek 1999 IMA pages
  were search context only. Their abstracts were not substituted for proofs.

The failed first PDF extraction attempted `import pymupdf` and returned
ModuleNotFoundError. No installation or alternate runtime followed. Installed
Poppler extraction succeeded. No package, runtime, branch or old file changed.

This helper made no literature-priority claim, no original-goal promotion,
no verification request, no external paid API call, and no further delegation.

```


# Complete accompanying file: exact_mode_test.py

```python
"""Exact rational spherical transfer tests; no old imports or bytecode writes."""
from fractions import Fraction as F
from math import factorial, log10
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def coeff(ell, j):
    return F(factorial(ell+j)*factorial(2*j),
             factorial(ell-j)*4**j*factorial(j)**2)

def qpoly(ell, z):
    return sum((coeff(ell,j)/z**(2*j) for j in range(ell+1)), F(0))

def frac_text(x):
    return f"{x.numerator}/{x.denominator}"

def exact_hankel_poly_modulus(ell, z):
    real, imag = F(0), F(0)
    for m in range(ell+1):
        v=F(factorial(ell+m), factorial(m)*factorial(ell-m)*2**m)/z**m
        if m%4 == 0: real += v
        elif m%4 == 1: imag += v
        elif m%4 == 2: real -= v
        else: imag -= v
    return real**2+imag**2

rows=[]
assertions=0
for ell in range(81):
    qa,qb=qpoly(ell,F(1)),qpoly(ell,F(2))
    for z,qval in ((F(1),qa),(F(2),qb)):
        assert exact_hankel_poly_modulus(ell,z)==qval
        assertions+=1
        for j in range(ell):
            ratio=F((2*j+1)*(ell-j)*(ell+j+1),2*(j+1))
            assert coeff(ell,j+1)==coeff(ell,j)*ratio
            assertions+=1
        factor=sum((F(2*z*z,ell+1)**m/factorial(m)
                    for m in range(ell+1)),F(0))
        assert qval<=coeff(ell,ell)*z**(-2*ell)*factor
        assertions+=1
    tau2=F(1,4)*qb/qa
    low=F(1,2)**(2*ell+2)
    finite_exp=sum((F(8,ell+1)**m/factorial(m)
                    for m in range(ell+1)),F(0))
    assert low<=tau2<=low*finite_exp
    assertions+=2
    if ell%2==0 and ell>=2:
        n=ell//2
        g2=F(1,2)**(2*n)
        inverse2=g2/tau2
        assert inverse2>=g2/(low*finite_exp)
        assertions+=1
        if n in (1,2,5,10,20,40):
            rows.append({"ell":ell,"tau_abs_squared_exact":frac_text(tau2),
                         "target_coefficient_squared_exact":frac_text(g2),
                         "inverse_coefficient_squared_exact":frac_text(inverse2),
                         "inverse_coefficient_log10_abs_diagnostic":
                         (log10(inverse2.numerator)-log10(inverse2.denominator))/2})

# Exact polynomial cancellation behind the local q-zero countertest.
assert F(2)+(-F(1,3)*6)==0
assertions+=1
result={"arithmetic":"fractions.Fraction; exact assertions",
        "normalized_radii":{"ka":1,"kR":2,"a_over_R":"1/2"},
        "degrees_checked":[0,80],"assertions_passed":assertions,
        "exact_claim_scope":"Finite identities/bounds only. All-degree nonrange result is proved in STATEMENT_AND_PROOF.md.",
        "diagnostic_scope":"log10 columns are floating diagnostic displays only.",
        "selected_rows":rows}
out=ROOT/"EXACT_MODE_OUTPUT.json"
out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"assertions_passed":assertions,"output":str(out),
                  "selected_log10_inverse_abs":
                  [[r['ell'],r['inverse_coefficient_log10_abs_diagnostic']] for r in rows]},indent=2))

```


# Complete accompanying file: EXACT_MODE_OUTPUT.json

```text
{
  "arithmetic": "fractions.Fraction; exact assertions",
  "normalized_radii": {
    "ka": 1,
    "kR": 2,
    "a_over_R": "1/2"
  },
  "degrees_checked": [
    0,
    80
  ],
  "assertions_passed": 7007,
  "exact_claim_scope": "Finite identities/bounds only. All-degree nonrange result is proved in STATEMENT_AND_PROOF.md.",
  "diagnostic_scope": "log10 columns are floating diagnostic displays only.",
  "selected_rows": [
    {
      "ell": 2,
      "tau_abs_squared_exact": "37/832",
      "target_coefficient_squared_exact": "1/4",
      "inverse_coefficient_squared_exact": "208/37",
      "inverse_coefficient_log10_abs_diagnostic": 0.37493080544788326
    },
    {
      "ell": 4,
      "tau_abs_squared_exact": "20381/13051904",
      "target_coefficient_squared_exact": "1/16",
      "inverse_coefficient_squared_exact": "815744/20381",
      "inverse_coefficient_log10_abs_diagnostic": 0.8011641995714669
    },
    {
      "ell": 10,
      "tau_abs_squared_exact": "529822901090272901/1895292804057873822777344",
      "target_coefficient_squared_exact": "1/1024",
      "inverse_coefficient_squared_exact": "1850871878962767405056/529822901090272901",
      "inverse_coefficient_log10_abs_diagnostic": 1.7716228153661078
    },
    {
      "ell": 20,
      "tau_abs_squared_exact": "113356408891157860874708628762780136568438871901/461573122843667041587453975881369425947714396510975567069184",
      "target_coefficient_squared_exact": "1/1048576",
      "inverse_coefficient_squared_exact": "440190432399432221972898460275048662135805508147216384/113356408891157860874708628762780136568438871901",
      "inverse_coefficient_log10_abs_diagnostic": 3.294597259887741
    },
    {
      "ell": 40,
      "tau_abs_squared_exact": "6695183521678236875864798336200085256679986562612893656753356301410814954258137499224876424777976015007688837590338701/31169020204978356437045533524820283116773299484360820907069767068743583130392641711794404170267080208184564368644919207567648183906845394468864",
      "target_coefficient_squared_exact": "1/1099511627776",
      "inverse_coefficient_squared_exact": "28348058735881164863754323527992058295033802536964522830266802947102026455825254480982406830905420254734567032432932326235139211264/6695183521678236875864798336200085256679986562612893656753356301410814954258137499224876424777976015007688837590338701",
      "inverse_coefficient_log10_abs_diagnostic": 6.313380418985652
    },
    {
      "ell": 80,
      "tau_abs_squared_exact": "30449786577460714499863955172030207074020772402537026921443909767139758414862145709653231938007864434443877908539708826059379508649839360470342606858005538816055084766635846261239269110241048761678543920715233211658537214708994625376462107605811129142332369498006478498908150613803501/174682136177174440536316084746047094880556928406217114491603643847547256035660992897709212724150980187038847345787642480362942033826195827453604686410163246763281285388757836368405536149611993293053304186097933086636907772786254603328409221691038744699909732022905268123457931851229057889547301114855578782845784380296650462513332224",
      "target_coefficient_squared_exact": "1/1208925819614629174706176",
      "inverse_coefficient_squared_exact": "144493676405106549765221111761868017597524335968941993648631795132644005724829821558650799915005059886009622813300507964839621983299786248346500387327475048489453240231200839107391802678854349590722534136151371824385951263454828382327185740523958060605212654923233851892526272739500246795798571720196199809024/30449786577460714499863955172030207074020772402537026921443909767139758414862145709653231938007864434443877908539708826059379508649839360470342606858005538816055084766635846261239269110241048761678543920715233211658537214708994625376462107605811129142332369498006478498908150613803501",
      "inverse_coefficient_log10_abs_diagnostic": 12.338132294057118
    }
  ]
}

```


# Fresh complete verification boundary

Verify the ENTIRE eight-item statement and full assembled proof, including every core lemma and every section of the supporting real-shape derivation. Check all foundations at their precise scope by independent derivation or complete relevant primary-source reading. No source title, prior verifier verdict, author/helper agreement or finite arithmetic output is a proof premise. In particular check: local rotational generator polynomial continuation without symmetry of the physical D; outgoing angular derivatives; coefficient-one projection to m=0 and its real multiplicity bound; symmetry-sector min-max stability near the first l=1 ball; ALL spectral rank comparisons and annular parity crossing; polynomial-level solid torus geometry, regularity, connected exterior, zero H1 capacity of the removed axis, sector eigenvalue convergence/continuity, unique rotation axis and prescribed-k scaling; conditional shape differentiability and splitting moments; the Potthast source with full notation, hypotheses and complete relevant proof, including disconnected original obstacles; exact real trace projection and smooth divisibility at zeros; physical Green/flux cokernel and why it is not a physical impossibility; smooth separated Poisson kernel, adjoint signs, singular-value exact range and compactness; all-degree spherical Hankel transfer estimate and smooth nonattainable limit despite every finite truncation being attainable; and the conditional added-obstacle same-fixed-k,d coefficient-one full-far-field bridge with ALL admissibility assumptions. The solid torus gives only auxiliary interior eigenfunctions. NO physical field realizes its whole boundary here. The separated smooth rotational tests do not cover every original overlapping/nonrotational/rough discrepancy; this limitation is stated and is not an omitted part of a claimed unrestricted proof. Original alternatives remain UNRESOLVED. Preserve unsuccessful checks and all real source records. Existing installed tools only; native Astra/ultra for every model role, effective backend UNVERIFIED unless actually attested. No installs/upgrades/purchases/redemptions/extra paid APIs/model downgrade/B/Goal/Git/publication/merge. No Lean claim. Use noncyclic manifests with runtime-owned live logs explicitly excluded.


Use AGENTS.md to verify the above proof for the statement.