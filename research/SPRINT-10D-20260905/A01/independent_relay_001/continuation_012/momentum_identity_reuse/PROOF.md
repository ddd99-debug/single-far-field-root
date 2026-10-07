# Proof of the original-plane total momentum identity

This is a complete author-side derivation for the scoped theorem in
`STATEMENT.md`. It is not a proof of either original inverse-obstacle
alternative. No independent verifier has been invoked by this helper.

## 1. Regularity and normalization

Throughout, k>0 and d∈S² have their original fixed values. The incident
wave is exactly p(x)=e^{ikd·x}, and U=p+s is the physical Dirichlet field
for the given admissible D. The vector ν points out of D. Every enclosing
sphere S_R has normal n=x/R pointing out of its ball.

The standard smooth exterior regularity statement needed here is that a
Helmholtz solution with smooth Dirichlet data on a C∞ boundary is C∞ up
to that boundary locally from the exterior, and is analytic at interior
points of its Helmholtz domain. It applies to s because its boundary
value is the smooth function −p. It makes all traces and integrations
below classical; the geometry of individual components is irrelevant.

We use the usual outgoing expansion, in the normalization of the task,

    s(rθ)=e^{ikr}f(θ)/r+O(r⁻²),                                  (1)

uniformly in θ. The standard radiating Helmholtz far-field statement
provides (1), s=O(r⁻¹), and ∂rs−iks=o(r⁻¹), uniformly. These are the
usual exterior consequences of the Sommerfeld condition in dimension
three. The differentiated expansions used below also follow directly
from the fixed-surface Green representation in Section 3; they are not
obtained by differentiating an unspecified O-term. This separates the
far-field normalization from any delicate incident-field asymptotics.

## 2. Conserved current, stress, and boundary orientation

For a smooth solution W of (Δ+k²)W=0 in a source-free region, set

    j[W]=Im(overline(W)∇W),
    T_ij[W]=Re(W_i overline(W_j))
               −(1/2)(|∇W|²−k²|W|²)δ_ij.

Here W_i=∂iW and repeated indices are summed. Direct differentiation
gives

    div j[W]=Im(|∇W|²+overline(W)ΔW)=0,
    ∂j Re(W_i overline(W_j))
       =(1/2)∂i|∇W|²−k²Re(W_i overline(W)).

Since ∂i|W|²=2Re(W_i overline(W)), it follows that

    ∂jT_ij[W]=0.                                                 (2)

On the sound-soft boundary, U=0 makes all tangential derivatives zero,
including at points where the normal derivative also vanishes. Hence

    ∇U=(∂νU)ν,
    T[U]ν=(1/2)|∂νU|²ν,
    j[U]·ν=0.                                                    (3)

For R large enough that closure(D) is inside B_R, apply the divergence
theorem to B_R\closure(D). Its inner boundary normal is −ν. Thus

    ∫S_R j[U]·n dS=0,
    ∫S_R T[U]n dS=(1/2)∫∂D |∂νU|²ν dS=−F_D.                   (4)

This computation sums over every boundary component of D. It requires
neither connected D nor connected ∂D.

For the incident wave alone,

    j[p]=kd,         T[p]=k²d⊗d.

Both have zero integrated flux over any smooth closed surface, because
the integral of its outward normal is zero.

## 3. The exact Green pairing at a finite radius

Let S=S_R enclose D, and put

    Φ(x,y)=e^{ik|x−y|}/(4π|x−y|).

For x outside S, the outgoing Green representation with n pointing
out of B_R is

    s(x)=∫S {s(y)∂n_yΦ(x,y)−Φ(x,y)∂n s(y)} dS_y.                (5)

To check the sign and limiting step, apply Green's second identity to
s and Φ(x,·) between S and a larger sphere S_L, deleting a small ball
around x. Since (Δ_y+k²)Φ(x,y)=−δ_x(y), the contribution at x is
−s(x). The inner sphere S has the negative of n as the annular normal.
The outer integral tends to zero: write its integrand as

    s(∂rΦ−ikΦ)−Φ(∂rs−iks).

For fixed x, Φ=O(L⁻¹), ∂rΦ−ikΦ=O(L⁻²), while Section 1 gives
s=O(L⁻¹) and ∂rs−iks=o(L⁻¹). Integration over area 4πL² therefore
gives a quantity tending to zero. These signs yield (5).

For y on the fixed compact S and x=rθ,

    Φ(x,y)=e^{ikr}(4πr)⁻¹(e^{−ikθ·y}+O(r⁻¹)),
    ∂n_yΦ(x,y)=e^{ikr}(4πr)⁻¹
                 (∂n_y e^{−ikθ·y}+O(r⁻¹)).

The errors, and the relevant angular and x derivatives, are uniform
because |rθ−y| has an ordinary uniform expansion for bounded y.
Consequently (5) gives the exact far-field formula

    4π f(θ)=∫S {s∂n e^{−ikθ·y}−e^{−ikθ·y}∂n s} dS.             (6)

In particular f is smooth (indeed real-analytic), and differentiating
the fixed-surface formula gives uniformly

    ∇s(rθ)=ikθ e^{ikr}f(θ)/r+O(r⁻²),
    ∂rs(rθ)=ik e^{ikr}f(θ)/r+O(r⁻²).                             (7)

Define the exact complex pairing

    B_R=∫S_R {overline(p)∂n s−s∂n overline(p)} dS.

Since overline(p)=e^{−ikd·y}, (6) gives, at every enclosing radius,

    B_R=−4π f(d).                                                (8)

No large-radius approximation has been made in this pairing.

## 4. Optical identity from current conservation

Expand j[p+s] into its incident, scattered, and mixed terms. The mixed
flux has the exact imaginary part

    Im∫S_R {overline(p)∂n s+overline(s)∂n p} dS
       =Im∫S_R {overline(p)∂n s−s∂n overline(p)} dS
       =Im B_R=−4π Im f(d),                                     (9)

because the two possible second terms are complex conjugates. The
incident flux vanishes. Equations (1), (7) show

    lim_R→∞ ∫S_R j[s]·n dS=k∫S²|f(θ)|²dθ.

Using current conservation in (4) and (9), we obtain

    4π Im f(d)=k∫S²|f(θ)|²dθ.                                  (10)

In particular there is no missing incident-amplitude factor: p has
coefficient exactly one in both (8) and (9).

## 5. Exact mixed momentum flux, with no stationary phase

Write

    T[p+s]=T[p]+T[s]+T_cross[p,s].

The i-th component of the mixed flux density can be written as

    (T_cross n)_i
      =Re{p_i∂n overline(s)+(∂i overline(s))∂n p
           −n_i(∇p·∇overline(s)−k²p overline(s))}.               (11)

We claim the following integrated identity for every enclosing sphere:

    ∫S_R (T_cross n)_i dS
      =Re∫S_R {p_i∂n overline(s)−overline(s)∂n p_i} dS.          (12)

Here is a direct proof. Put A_j=overline(s)p_j in a neighborhood of
S_R. Subtract the right-hand integrand in (12) from (11). Using
Δp=−k²p, the result before taking the real part is

    n_j {∂i A_j−δ_ij div A}.                                   (13)

Every smooth vector field A defined near a sphere can be extended
smoothly inside its ball without changing it in a smaller boundary
collar: multiply its inward collar restriction by a cutoff equal to
one near the sphere and zero before the collar ends. This extension
is purely a vector-field construction; it does not extend s through D
as a Helmholtz solution. The divergence of the tensor in braces is

    ∂j∂i A_j−∂i div A=0.

The divergence theorem therefore makes the integral of (13) zero,
proving (12). This argument uses only commuting derivatives and is
valid component by component for complex A.

Now p_i=ikd_i p. The pairing on the right of (12) is ikd_i times
overline(B_R). Hence, as Re(i overline(z))=Im z,

    ∫S_R T_cross[p,s]n dS
       =kd Im B_R=−4πk d Im f(d).                               (14)

This equality is exact at finite radius. Neither a formal split of
the plane wave into incoming/outgoing spherical waves nor an
uncontrolled oscillatory remainder is involved.

## 6. Outgoing momentum and nonvanishing of the far field

Equations (1), (7) give uniformly on S_R

    Re(∇s⊗overline(∇s))n
        =k²θ|f(θ)|²/R²+O(R⁻³),
    |∇s|²−k²|s|²=O(R⁻³).

Thus

    lim_R→∞ ∫S_R T[s]n dS=k²∫S²θ|f(θ)|²dθ.                     (15)

We also record why f cannot vanish identically for a nonempty D,
without adding a spectral or topology assumption. The standard
Rellich conclusion needed here is:

> If a radiating solution of (Δ+k²)s=0 outside a ball in R³ has
> zero far field, it vanishes outside that ball. If it solves the
> same equation in a connected larger open set, it vanishes there.

A short proof fixes each spherical-harmonic degree before taking a
limit. With an orthonormal spherical-harmonic basis Y_ℓm, its radial
coefficient a_ℓm(r)=∫S²s(rθ)overline(Y_ℓm(θ))dθ solves the radial
Helmholtz ODE. The radiation condition excludes its incoming solution,
so a_ℓm(r)=c_ℓm h_ℓ^(1)(kr). For this fixed degree,

    h_ℓ^(1)(kr)∼(−i)^(ℓ+1)e^{ikr}/(kr).

If f=0, (1) implies r e^{−ikr}a_ℓm(r)→0, forcing c_ℓm=0.
Completeness gives s=0 on each exterior sphere, hence outside the
ball. Analytic unique continuation for the constant-coefficient
Helmholtz equation gives zero on the connected exterior G_D. In
particular this proof never interchanges a nonuniform large-degree
Hankel asymptotic with an infinite series.

If f were zero for a nonempty sound-soft D, we would therefore have
s=0 in G_D and U=p on ∂D by continuity. But |p|=1 there, contradicting
U=0. Thus

    D≠∅ implies f is not identically zero.                       (16)

## 7. Source-free zero surfaces

Let Ω be bounded and smooth with closure(Ω)⊂G_D. Equation (2) and
the divergence theorem immediately imply

    ∫∂Ω T[U]n dS=0.                                             (17)

If U vanishes on the entire boundary, the calculation in (3) applies
there as well and yields

    (1/2)∫∂Ω |∂nU|²n dS=0.                                     (18)

No nonvanishing normal derivative, analyticity of ∂Ω, or star-shapedness
is required. The whole-volume hypothesis is essential. A large enclosing
sphere has its surface inside G_D, yet by (4) its stress flux is −F_D,
which will have nonzero forward component for nonempty D. One cannot
apply (17) through an enclosed obstacle where U is not a source-free
Helmholtz field.

## 8. Why a component is not a standalone scattering problem

If D is a finite disjoint union of smooth components D_a, define their
individual integrals using the joint physical field U_D:

    F_a[U_D]=−(1/2)∫∂D_a |∂νU_D|²ν dS.

Then exactly F_D=∑_aF_a[U_D]. The single total momentum identity does
not impose a sign on each summand.

There is a useful precise background version. Let D₀ and E have
disjoint closures, let their union have connected exterior, and
suppose a smooth domain Ω_E encloses E with closure(Ω_E) disjoint
from closure(D₀). Write

    U=U_{D₀∪E},   U₀=U_{D₀},   w=U−U₀,   Γ=∂Ω_E.

The background U₀ solves Helmholtz throughout Ω_E. Applying stress
conservation in Ω_E\closure(E), and then applying (17) to U₀, gives

    F_E[U]=−∫Γ T[U]n dS
          =−∫Γ {T[w]+T_cross[U₀,w]}n dS.                        (19)

This is an exact identity. In general ∇U₀≠ikd U₀, so the step from
(12) to the vector multiple (14) is unavailable with background U₀.
Moreover U₀ is defined in the exterior of D₀, so flux around E cannot
be moved across D₀ as if no other obstacle were present. This is
the explicit failed hypothesis behind a standalone forward-sign
argument for an individual component.

No negative-force component or satellite construction is being
asserted on the basis of (19) alone. A separate physical construction
is required to settle such an existence assertion. This helper is
not duplicating the parent's assigned construction.

## 9. Main theorem: total original-plane force and strict forward sign

For every admissible D and its coefficient-one physical field defined
in Section 1,

    F_D=k²∫S²(d−θ)|f(θ)|²dθ,
    F_D·d=k²∫S²(1−d·θ)|f(θ)|²dθ>0 when D≠∅.

Indeed, combine (4), zero incident stress flux, (14), and (15):

    F_D=4πk d Im f(d)−k²∫S²θ|f(θ)|²dθ.

Equation (10) then proves the asserted vector identity. The weight
1−d·θ is nonnegative and vanishes only at θ=d. Since f is continuous,
if the weighted integral were zero then f would vanish everywhere
away from d, hence also at d by continuity. This contradicts (16)
when D is nonempty. The empty-obstacle case has s=f=F_D=0.

This completes the scoped proof, with all original component and
geometry freedoms retained. No step uses several incidences or an
alternate illumination.

## Limitations, dependencies and reproduction

The conserved-tensor proof is direct. Green's identity, standard
smooth exterior regularity and outgoing expansion, completeness of
spherical harmonics, and analytic unique continuation are the
foundational dependencies, with their required forms stated above.
No retrieved paper theorem is used as an unexamined black box.

The primary source and its physical normalization are recorded in
`SOURCES.md`. Its relevant proofs were read in the downloaded text;
the present exact cross-stress reduction is supplied in full above.
All identities can be reproduced by the displayed differentiation,
Green integration, and fixed-surface limit. No executable numerical
claim, interval certificate, or formal proof is asserted.

There is no unsupported implication identified in the scoped author
derivation; independent verification remains for the parent. The first
open implication toward using force cancellation as an original
equal-data construction is that zero integrated force would have to
yield an entire boundary on which the unchanged physical U vanishes.
The proof gives no such converse to (18), and it does not resolve
either original inverse-obstacle alternative.
