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
