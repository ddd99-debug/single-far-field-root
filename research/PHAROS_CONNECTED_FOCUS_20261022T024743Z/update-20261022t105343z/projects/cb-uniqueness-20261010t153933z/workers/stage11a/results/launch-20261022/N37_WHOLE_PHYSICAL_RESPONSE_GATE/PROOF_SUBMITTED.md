# Complete author proof of the annular response candidate

AUTHOR_UNVERIFIED. This proof is one object with STATEMENT.md. No part
has been promoted to a native fact. The actual-body input is accepted
fact_id 710f3a7e2925744b, part B/E. The analytic response mechanism is
adapted from the precisely identified, originally reviewed C127
candidate002 (archive 821773b2f62ab669a6ceef19759acc3b1618e1f9).
Its exact original S/P and the source-reading ledger accompany this
proof. The new covariance and finite-multiphase implications are proved
below; they are not attributed to the historical review.

## 1. An exact circulation of the actual conormal

All objects are those of the statement. Smooth boundary regularity for
the fixed actual problem makes q smooth. At its transverse zero the
ordinary real inverse function theorem supplies a smooth coordinate
z=(u,v)=(Re q,Im q), after restricting the wall disk. Take its image to
contain |z|≤R*, reducing R* when necessary. The positive area density in
these coordinates is a smooth function μ(u,v)>0:

    dS=μ(u,v)du dv=μ(R,θ)R dR dθ.                                 (1.1)

This uses a positive density, so either orientation of the original
transverse Jacobian is allowed. The coordinate θ is periodic, not a
single-valued real phase on the whole annulus. The metric dual of J is
exactly

    J^flat=u dv-v du=R²dθ.                                      (1.2)

This is an identity for the actual q, not its linear approximation.
The vector field ∂θ means the coordinate vector at fixed R on the wall.
Put

    b=μ^(-1)∂θ,
    P_J=I-J⊗J/|J|²,
    S0=(b⊗b)/(b·J)+P_J.                                         (1.3)

On closure(A), b·J=R²/μ>0 by (1.2). In particular J is nonzero there.
For a tangent vector v,

    v·S0v=(v·b)²/(b·J)+|P_Jv|².                                (1.4)

If this vanishes, v is parallel to J and orthogonal to b, forcing v=0.
Thus S0 is positive definite, smooth, and has a positive smallest
eigenvalue on any compact subannulus. Also S0J=b.

Choose a nonnegative smooth radial χ(R), supported compactly in (a,b)
and equal to one on a neighborhood of [a0,b0]. Define, with zero
extension to the rest of Γ,

    K0=χ² S0,                 w0=K0J=χ² μ^(-1)∂θ.                (1.5)

The surface divergence of a coordinate vector V is

    div_Γ V=(μR)^(-1)[∂R(μR V^R)+∂θ(μR V^θ)].                  (1.6)

Consequently div_Γw0=(μR)^(-1)∂θ(Rχ²)=0. Moreover
w0·J=χ²R²/μ, strictly positive on A0. All extensions are smooth because
χ vanishes in neighborhoods of both boundary circles of A. The zero
x* and a full wall neighborhood of it are disjoint from these supports.
No trajectory assertion about J is needed: w0 is explicitly constructed
and need not be parallel to J.

The annular topology has a concrete role. On a region admitting a
single-valued arg q=ψ, one has J=|q|²∇ψ. If a compactly supported K≥0
there obeys div(KJ)=0, testing against ψ gives

    0=-∫ (J·KJ)/|q|² dS.

The integrand is nonnegative, hence KJ=0; positive definiteness where
J≠0 is impossible. A cutoff extends ψ only on a neighborhood of that
support, which is sufficient for this test. In the present annulus the
winding of the q-coordinate makes ψ unavailable as such a single-valued
test. Formula (1.5) therefore does not contradict the local phase polar.

## 2. Compact divergence inversion and the exact compatible class

For r∈R_A define the periodic smooth function

    f(R,θ)=μ(R,θ)R r(R,θ),
    A_r(θ)=∫_(a0)^(b0) f(s,θ)ds.                                (2.1)

The notation A_r here denotes a scalar angular function, not the
annulus or a scattering operator. Its circle integral is ∫Γ r dS=0.
Choose a real η0∈C∞_c((a1,b1)) with ∫η0(s)ds=1 and put

    B_r(θ)=∫_0^θ A_r(t)dt,
    V_r^R=(μR)^(-1)∫_(a0)^R [f(s,θ)-η0(s)A_r(θ)]ds,
    V_r^θ=(μR)^(-1)η0(R)B_r(θ).                                (2.2)

B_r is a smooth periodic function: its values at 0 and 2π agree
because A_r has zero mean, and all its derivatives agree because A_r
is smooth periodic. Formula (1.6) gives

    div_Γ V_r=(μR)^(-1)[f-η0 A_r+η0 ∂θB_r]=r.                  (2.3)

For R<a1 both entries in (2.2) vanish. For R>b1 the radial integral
equals A_r-A_r=0 and η0=0. Since r is globally smooth with support in
A1, its jets at either edge vanish; the same formulas give a smooth
zero extension of V_r with support in A1. There is no boundary flux or
missing cut in θ. Integration and multiplication on these fixed compact
coordinates show for every integer m≥0 that

    ||V_r||_C^m≤C_m||r||_C^m.                                  (2.4)

No derivative gain is claimed. These estimates follow by differentiating
the integrals: θ derivatives pass under the integrals, R derivatives
either differentiate fixed smooth coefficients or evaluate the
integrand; B_r uses at most the derivatives already present on the
right. Coordinate and covariant C^m norms are equivalent on the fixed
compact annulus.

Define the symmetric tensor, extended by zero,

    L_r=(V_r⊗J+J⊗V_r)/|J|²
                         -(V_r·J)(J⊗J)/|J|⁴.                   (2.5)

Its action on J is exactly V_r. It is supported in A1 and has the
claimed real-linear C^m bounds, since |J| has a positive lower bound
on A1. Thus div(L_rJ)=r. Conversely the integral of any compactly
supported divergence is zero, by integration of (1.6) or the surface
divergence theorem. This proves both sufficiency and necessity of the
single stated compatibility condition for this supported class.

Let κ>0 be the minimum eigenvalue of S0 on A1 and C0 a constant in
||L_r||_C0≤C0||r||_C0. Choose δ>0 with C0δ<κ/4. Then K0±L_r is
positive definite on A1 when ||r||_C0<δ; outside A1 it equals K0.
Since χ=1 on a neighborhood of A1, write it globally as

    K0±L_r=χ²(S0±L_r).                                         (2.6)

This factorization will avoid nonsmooth square roots at the support
edge. For arbitrary r choose a finite λ≥1 such that ||r/λ||_C0<δ,
and define

    K_r^±=λ(K0±L_(r/λ))=λK0±L_r.                              (2.7)

The cone therefore contains every r in R_A and its negative. Its
bounded neighborhood statement uses fixed baseline K0; the larger
statement allows its magnitude to increase. Neither says that physical
shapes have bounded cost relative to response.

## 3. A fixed finite phase list with exact positive coefficients

We first work on the small C0 ball and then use (2.7). On the compact
support of χ the tensor S0 is smooth positive definite. At each point
x choose three noncollinear vectors t1,t2,t3 in an orthonormal tangent
frame with angles 0, 2π/3 and 4π/3 and length one. They obey
Σt_j⊗t_j=(3/2)I. Put v_j=S0(x)^(1/2)t_j. The three tensors v_j⊗v_j
are linearly independent in the three-dimensional real space of
symmetric tangent endomorphisms. Indeed the same property holds for
t_j⊗t_j by their entries, and invertible congruence preserves it.
Moreover S0(x)=(2/3)Σv_j⊗v_j with all coefficients positive.

For a nonzero local phase φ define

    Q(φ)=|∇φ|^(-1)(I-e_φ⊗e_φ),  e_φ=∇φ/|∇φ|.                 (3.1)

In dimension two this is a positive rank-one tensor in the line
perpendicular to ∇φ. Choose a constant covector ξ_j in the (u,v)
coordinate plane so that ∇(ξ_j·z)(x) is a quarter-turn of v_j. This
is possible because the differential of z is invertible. At x,
Q(ξ_j·z)=(v_j⊗v_j)/|v_j|³. Thus S0(x) is a strictly positive linear
combination of these three Q tensors.

On a sufficiently small coordinate neighborhood O_x the three Q
tensors remain a basis and the unique coefficients representing S0
remain strictly positive. All gradients are nonzero there. Smooth
matrix inversion of this basis makes the coefficients smooth in the
point and real-linear in the tensor being represented. Shrink O_x
once more so its closure lies in the same neighborhood. A finite set
of these neighborhoods covers supp χ. By reducing δ if necessary,
the same three coefficients for each S0±L_r stay uniformly positive
on the corresponding compact neighborhood for every ||r||_C0<δ.
This reduction only uses the already proved C0 bound for L_r.

Choose a finite real smooth squared partition ζ_l, with each ζ_l
compactly supported in its neighborhood and Σ_l ζ_l²=1 on a
neighborhood of supp χ. For example take smooth bumps b_l with their
squared sum positive there and set ζ_l=b_l/(Σ b_i²)^(1/2), with a
cutoff on a slightly larger covered set. Let c_(lj)^± be the positive
smooth coefficients solving

    S0±L_r=Σ_(j=1)^3 c_(lj)^± Q(ξ_(lj)·z)

on O_l. The amplitudes χζ_l sqrt(c_(lj)^±), extended by zero, then
give exactly K0±L_r when their squared Q tensors are summed. The
positive lower margin for c makes every square root smooth. The fixed
χ factor, not a square root of an arbitrary vanishing tensor, gives
smooth compact support. For general r multiply the amplitudes for
r/λ by sqrt(λ).

It remains to pay ALL cross-phase conditions. Enumerate the finite
covectors just obtained. On the fixed compact coordinate disk used for
all amplitude supports, each nonzero ξ_j·z has strictly positive
minimum gradient and finite maximum gradient. Choose fixed positive
numbers c_j successively so that

    min |∇(c_j ξ_j·z)| > 2 max_(i<j) max |∇(c_i ξ_i·z)|.          (3.2)

The first covector has any positive scaling. Set φ_j=c_j ξ_j·z.
Multiplication of each amplitude by sqrt(c_j) preserves its tensor,
because Q(c_jφ)=Q(φ)/c_j. For i≠j, the reverse triangle inequality
now gives a strictly positive lower bound for |∇(φ_i±φ_j)| on every
overlap; a minimum over the finitely many pairs is positive. Each
2φ_j is noncritical as well. These phases are defined on the original
q-coordinate disk; arbitrary smooth extensions beyond neighborhoods
of their amplitude supports play no role.

This proves the finite decomposition in the statement, with a fixed
number M and fixed phases for the small ball and, by scaling, for all
r∈R_A. All phase constants are selected before N. No limiting number
of carriers, changing wall, or generic noncollision assumption is used.
The coefficients retain all derivatives of the specified r; they are
not claimed uniformly bounded in C^m on a merely C0 bounded set.

## 4. Complete fixed-domain forward problem and observation norm

This section states the precise analytic input being carried from
C127 candidate002 P §§1–2, with its construction, to identify the
constants used below. Choose a fixed tube x=y+sν(y) of the whole Γ
and a smooth cutoff β(s) equal to one near zero and zero near its ends.
Extend a real small normal graph ρ by

    Ψ_ρ(y+sν(y))=y+[s+β(s)ρ(y)]ν(y),

and by the identity outside this tube. Its perturbation is bounded
from C¹(Γ) to W^(1,∞). For sufficiently small C¹ norm it is an
orientation-preserving ambient diffeomorphism; small C² norm also
retains a positive tube/reach margin. Choose the tube inside Γ' and
disjoint from the fixed observer collar. It is identity near a large
enclosing sphere Σ_Rout.

On O=B_Rout\closure(D), let X0 be H¹(O) with zero inner Γ trace.
The pulled total field solves the complete weak problem

    A(ρ)u=ℓ_p,
    A(ρ)[u,v]=∫O C_ρ∇u·∇conj(v)-k²∫O J_ρu conj(v)
                    -〈Λ_Rout Tr u,Tr conj(v)〉,
    J_ρ=det DΨ_ρ,   C_ρ=J_ρ(DΨ_ρ)^(-1)(DΨ_ρ)^(-T),
    ℓ_p(v)=〈(∂R-Λ_Rout)p,Tr conj(v)〉.                          (4.1)

Here Λ_Rout is the full outgoing sphere DtN and the pairings are
bilinear before the displayed conjugation. The right side is fixed
because Ψ_ρ is identity near that sphere. Both the metric and mass
coefficients remain. The zero inner trace is exact. This is the actual
same-p problem at every real graph, with no auxiliary physical source.

The fixed operator A(0):X0→X0* has a bounded inverse. To see the
Fredholm reduction, compare its form with the coercive form using
∫(|∇u|²+|u|²) and the exterior Laplace sphere map, whose multipliers
are -(l+1)/Rout in the complete spherical basis. The volume difference
is compact by H¹→L², and the difference of the two sphere maps has
order less than one, hence is compact H^(1/2)→H^(-1/2). The kernel is
zero: its elements extend using the complete outgoing sphere map,
the imaginary Green identity annihilates the far field, and Rellich
uniqueness and continuation in the connected own exterior force zero.
Index zero then gives a finite fixed inverse norm M0.

The determinant and inverse coefficient functions in (4.1) are analytic
on a small complex C¹ ball. The transpose is not conjugated in that
extension. With ||A(ρ)-A(0)||≤C_A||ρ||_C¹, the inverse is analytic and
bounded by 2M0 inside a ball of radius below (2M0 C_A)^(-1), also
inside the geometric chart radius. No uniformity over other bodies or
shrinking gaps is asserted.

For observation at K_η^C, a fixed complete outgoing representation on
Γ' is holomorphic and bounded by the H^(1/2) trace on Γ'. Indeed the
squared complex distance to its source points has positive real part
when the real clearance exceeds 2η; use the principal square root in
exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y))). All relevant compact
complex observation points thus share a fixed holomorphic neighborhood.
The far-field representation on the outer sphere is bounded on Q_σ
by the same trace norms, since exp(-ikζ·x) and every fixed derivative
are uniformly smooth there. Ψ_ρ is identity at these representation
surfaces, so their traces are bounded by the pulled H¹ solution.

Consequently the complete outgoing increment map O(ρ)=U_(D_ρ)-U_D
is analytic from this C¹ ball into X and obeys, for fixed constants,

    ||DO(0)ρ||_X≤B1||ρ||_C¹,
    ||D²O(0)[ρ,σ]||_X≤B2||ρ||_C¹||σ||_C¹,
    ||O(ρ)-DO(0)ρ-D²O(0)[ρ,ρ]/2||_X≤B3||ρ||_C¹³.               (4.2)

Every value in X here is an outgoing difference in the common fixed
fluid. Cauchy estimates on a slightly smaller observation tube give
all fixed spatial derivatives on ∂B, including its actual smooth
same-oriented normal derivative. This uses no analyticity of ∂B and
no inverse continuation from the far field.

## 5. Exact compensation for the total finite profile

For either sign write h=h_N=Σa_j cos(Nφ_j), suppressing the sign in
this section. Set

    g=Hh²+2h Re[Λ_D(qh)/q],
    W=DO(0)h=-E_D[qh],
    Z=DO(0)g+D²O(0)[h,h].                                      (5.1)

Each quotient is only evaluated on a fixed open nonzero-q
neighborhood of the compact support of h and multiplied by h. This
defines a smooth zero extension through all other zeros of q.

Differentiating the exact zero trace along ρ(t)=th+t²g/2 gives the
Eulerian derivatives' complete boundary data

    W|Γ=-hq,
    Z|Γ=-2h∂νW-h²∂ν²U_D-gq.

These are derivatives of (4.1), rather than evaluations of a physical
field through material. On Γ the tangential trace derivatives vanish
and the Helmholtz equation gives ∂ν²U_D=-Hq. Since ∂νW=-Λ_D(qh),

    Z|Γ=2hΛ_D(qh)+Hh²q-gq
        =2i h Im(conj(q)Λ_D(qh))/conj(q).                       (5.2)

This uses the compensator of the total h. In particular Hh²,
hΛ_D(qh), and Z all contain every pair of distinct carriers. The
proof never replaces g by a sum of single-carrier compensators.
The operator Λ_D in (5.2) is the full outgoing map, including its
radiative imaginary part.

## 6. Multiphase averaging with every cross term retained

The following is the fixed smooth-surface calculation from C127 P §4
extended to the finite phase list of §3. Its specialized input is the
classical pseudodifferential calculus on a compact smooth surface.
Write Λ_D=L+iK entrywise, with L,K real operators. Outgoing bilinear
reciprocity makes both real symmetric in L²(dS). They retain the
complete exterior solution; they are not finite-mode operators.

For clarity the operator structure needed here follows from the layer
parametrix, not an inverse of a possibly resonant single-layer trace.
For Φ_+(x)=exp(ik|x|)/(4π|x|), (Δ+k²)Φ_+=-δ, the trace relation is
S_+Λ_+=-I/2+K_+. The single-layer trace has principal symbol
1/(2|ξ|), and the double-layer trace is order -1 on a smooth surface.
An elliptic parametrix gives Λ_+ of order one with principal -|ξ|.
The incoming kernels differ by smooth functions because
sin(k|x-y|)/|x-y| is smooth at the diagonal. The corresponding
parametrix comparison gives Λ_+-Λ_- smoothing. Real coefficients
give Λ_-=conj(Λ_+), so K is smoothing. Interior resonances do not
alter this argument.

For real h, with q=u+iv, put

    A_q h=Im(conj(q)Λ_D(qh))=(C+R_op)h,
    C=M_u L M_v-M_v L M_u,
    R_op=M_u K M_u+M_v K M_v.                                 (6.1)

C is skew-transpose on real L², R_op is smoothing, and C has order
zero with principal symbol i ξhat·J, in the convention D=-i∂.
For a real smooth test b exact transposition yields

    ∫ b h C h=(1/2)∫ h P_b h,      P_b=[M_b,C].                (6.2)

The order minus one principal symbol is

    p_(b,-1)(x,ξ)=-|ξ|^(-1)∇b·(I-ξhat⊗ξhat)J.                 (6.3)

It is even in ξ. The lower symbols of C contribute order at most -2
to this commutator. These formulas are invariant for the actual area
density; using half-density coordinates gives the same symbols.

For a classical operator P of order -1, a fixed smooth compact
amplitude a and a noncritical real phase φ, the localized oscillatory
expansion is

    P(a exp(±iNφ))
       =N^(-1)exp(±iNφ)p_-1(x,±dφ)a+O_L²(N^(-2)).             (6.4)

The remainder depends on finitely many fixed symbol, amplitude and
phase seminorms and the noncritical lower bound. This is obtained by
localizing its kernel at the diagonal, expanding around ±Ndφ in the
symbol integral, and integrating by parts off the diagonal. It is
uniform for test b in a set bounded in the finitely many seminorms
appearing in P_b. Smooth kernels applied to these supported oscillations
instead give O(N^(-L)) for every fixed L. No real-wall high-frequency
sideband is discarded in taking this weak estimate.

Expand the right side of (6.2) into ALL pairs h_i P_b h_j. The diagonal
terms, by (6.4) and the even symbol, satisfy

    ∫ h_j P_b h_j
       =(1/(2N))∫ a_j² p_(b,-1)(x,dφ_j)dS+O_b(N^(-2)).         (6.5)

The remaining cosine-square term has phase 2Nφ_j and is
nonstationary. For i≠j apply (6.4) to h_j first. Its leading products
with h_i have exactly the phases N(±φ_i±φ_j). Every one is
noncritical on the intersection of their supports by (3.2), so one
further integration by parts bounds their integral by O_b(N^(-2)),
including the exterior factor 1/N. The L² remainder in (6.4) has the
same bound after pairing with uniformly bounded h_i. Parts of the
operator kernel off the support diagonal are smooth and decrease to
arbitrary order by integration by parts in the oscillating input.
Thus all finitely many off-diagonal pairs are O_b(N^(-2)). The full
smoothing R_op term has arbitrary decay after multiplication by b h.

Combining (6.1)–(6.5), for K_r^s=Σa_j² Q(φ_j) and s∈{+1,-1},

    N∫ b h_N^s A_q h_N^s
       =-(1/4)∫∇b·K_r^s J+O_b(N^(-1))
       =(s/4)∫b r+O_b(N^(-1)).                                (6.6)

The first factor 1/2 comes from transposition; the other from the
real cosine average. The estimate holds for complex b by real-linear
extension to its real and imaginary parts. Its constants are uniform
for bounded smooth test families as specified above. This proves
additivity of the covariance limit only after retaining and estimating
the cross terms of the actual total profile.

## 7. Full strong observation and positivity of the common scale

For the fixed D, the full outgoing map E_D evaluated at K_η^C has a
kernel smooth in the boundary source variable and holomorphic in the
observation variable, uniformly in every fixed source seminorm on
the compact observation set. Its FF4 kernel has the same property on
Q_σ. These follow from the fixed outgoing representation and the
bounded fixed forward inverse: the observation-dependent smooth
boundary data have uniform derivatives, and boundary elliptic
regularity gives the claimed source-variable seminorms. This is
precisely the complete-kernel input used in C127 P §5; it does not
assume an analytic obstacle boundary.

Take these kernels divided by conj(q), with a cutoff equal to one on
all amplitude supports and supported in a slightly larger nonzero-q
annulus, as the test family b in (6.6). From (5.2) one obtains

    ||NZ_N^s-s(i/2)E_D[r/conj(q)]||_X≤C_r/N.                    (7.1)

The same uniform kernels tested directly against qh_N^s, and repeated
nonstationary integration by parts in each phase, give

    ||W_N^s||_X≤C_(L,r)N^(-L) for every fixed L.                 (7.2)

These are full X bounds, not weak far-field convergence or estimates
on finitely many modes.

The finite profiles cannot vanish identically for large N. Indeed the
same phase separation gives the real L² identity

    ||h_N^s||_L²² → (1/2)Σ_j∫(a_j^s)²dS>0.                    (7.3)

Every cross cosine product tends to zero, and each squared cosine
has mean 1/2. The limit is positive because K_r^s is nonzero positive
definite on the nonempty subannulus: in the small ball this follows
from (2.6), and in general from (2.7). Since q has no zeros on the
supports, qh_N^s is then nonzero. If the outgoing W_N^s had zero
far field, Rellich uniqueness and continuation in G would force zero
field and hence zero boundary data, a contradiction. Therefore its
X norm is strictly positive for all sufficiently large N.

Define the SAME scale for both signs by

    m_N=max(||W_N^+||_X,||W_N^-||_X),
    t_N=sqrt(Nm_N),       ε_N=m_N.                               (7.4)

It is positive and superalgebraically decreasing in the sense of
(7.2), with no assertion of monotonicity. Both t_N and m_N tend to
zero faster than any fixed inverse power. For either sign,

    ||t_N W_N^s||_X/ε_N≤t_N.                                   (7.5)

This avoids assuming that the two first variations have equal norms
or allowing a far-field-only scale to stand in for X.

## 8. Full nonlinear remainder and the actual two signs

The phases and amplitudes are fixed for the chosen r, with a finite
number M. Differentiation gives ||h_N^s||_C^m≤C_(m,r)N^m. The
complete fixed Λ_D has order one. For example its bounded map
H^(m+3)→H^(m+2), followed by the surface embedding H^(m+2)→C^m
and Leibniz differentiation at each order, gives the convenient bound

    ||g_N^s||_C^m≤C_(m,r)N^(m+3).                              (8.1)

To check the stated power, a term with j derivatives on h and m-j
on Λ_D(qh) is bounded by N^j N^(m-j+3)=N^(m+3).
Derivatives of the fixed q,1/q,H and cutoffs have no N dependence.
In particular ||h_N^s||_C¹≤C_rN and ||g_N^s||_C¹≤C_rN⁴.

Use the SINGLE normal graph ρ=th_N^s+t²g_N^s/2 in (4.2). The exact
terms through order two in t are tW_N^s+t²Z_N^s/2. The mixed Hessian
terms and the entire Taylor remainder have the bound

    ||Rem(N,t)||_X
       ≤C_r[|t|³N⁵+|t|⁴N⁸+(|t|N+|t|²N⁴)³].                   (8.2)

Specifically the mixed term is t³D²O(0)[h,g]/2 and the pure-g term
is t⁴D²O(0)[g,g]/8. For |t|N³≤1, within the fixed graph ball,
(8.2) is at most C'_r|t|³N⁵. The original source and all higher
physical response are included by (4.1) and (4.2); this is not a
formal second-jet approximation with an unspecified N-dependent error.

At t=t_N from (7.4) these hypotheses hold for large N, and

    ||Rem(N,t_N)||_X/ε_N≤C_r t_NN⁶→0.                          (8.3)

Since t_N²/(2ε_N)=N/2, (7.1), (7.5) and (8.3) give

    ||(U_(D_N^s)-U_D)/ε_N-s(i/4)E_D[r/conj(q)]||_X
                  ≤C_r/N+t_N+C_r t_NN⁶→0.                     (8.4)

This is (S1)–(S2) for each separately constructed physical field
relative to the SAME original U_D. No difference of two separate
physical responses was used to generate a negative direction.

The geometry bounds follow directly from (8.1):

    ||ρ_N^s||_C^m≤C_(m,r)(t_NN^m+t_N²N^(m+3))→0.               (8.5)

Thus for all sufficiently large finite N the graph extension in §4
is a smooth ambient diffeomorphism, identity off the chosen collar and
on a neighborhood of every wall point outside A. It carries the whole
material, whole boundary and whole own exterior diffeomorphically to
the new ones; all three connectedness conditions, one-sidedness and
topology are retained. Its displacement is eventually less than half
the fixed original D-to-B gap. Choosing the extension to be identity
near B also preserves the connected shell as an ambient image.
The physical loading remains p with coefficient one in (4.1).

The actual base zero is not divided out or replaced by a new source.
The wall is unchanged on a neighborhood of x*. On a smaller such
neighborhood the difference of actual fields has zero Dirichlet data
on a common fixed smooth wall and tends to zero in local H¹ by (4.1).
Boundary elliptic estimates give convergence of its conormal in C¹.
The transverse zero persists near x* by the inverse-function/degree
argument: on a small coordinate circle q is bounded away from zero,
the maps and their first derivatives converge, their degree remains
one in q coordinates, and their Jacobians stay invertible on the
enclosed disk. The perturbed zero need not sit at exactly x*.

If r≠0, the limiting datum r/conj(q) is smooth, supported and nonzero.
Its outgoing field and far field cannot vanish by the same injectivity
argument as §7. Its entire observer value trace cannot vanish either:
outgoing uniqueness in G_B would first force the field to vanish
outside B, then continuation through the connected G_D would force
its nonzero boundary datum to vanish. Hence the full Cauchy pair is
nonzero, and its convergence is controlled by X as asserted.

## 9. Costs, response range, and the precise endpoint boundary

Equation (7.3) gives ||h_N^s||_L²≥c_r>0 for all large N. From (8.1),
||g_N^s||_L²≤C_rN³. Therefore

    ||ρ_N^s||_L²≥t_N c_r-(t_N²/2)C_rN³≥(c_r/2)t_N,
    ||ρ_N^s||_L²/ε_N≥(c_r/2)N/t_N→∞.                          (9.1)

This is a lower bound on the actual constructed graphs, not an
inference from a divergent upper bound. The C^m upper costs can also
be written C_(m,r)[sqrt(ε_N)N^(m+1/2)+ε_NN^(m+4)]. No lower bound
on ε_N, inverse law N(ε), monotonicity, or uniform rate as the annulus
approaches the vortex is given. All annuli, the fixed body's forward
inverse, its supported q and J lower bounds, the finite phase list,
observer gap/complex width and the chosen r remain fixed before N.

The class r∈R_A is infinite dimensional and two-sided. Its image
(i/4)E_D[r/conj(q)] is nevertheless a specified real functional class
of outgoing fields; no arbitrary outgoing target, image closure, or
actual mismatch membership has been proved. For a nonzero r it is
outside the exact real smooth first-derivative image: equality with
-E_D[qh], h real, would by injectivity give
-|q|²h=i r/4 on its support, equating a real quantity to a nonzero
purely imaginary one. This repeats the exact-image test of C127 and
says nothing about closure.

If B moves as well, the first derivative of the pulled observer value
includes h_B(q_B+Λ_B f), where f=U_D|∂B and q_B is B's own actual
conormal for the same p. The fixed-B theorem does not remove this
term. The divergence inversion in §2 is a bounded tensor construction,
whereas (9.1) forbids identifying these particular physical sequences
with a shape correction of size O(ε_N).

In particular the statement cannot imply an automatic second zero
wall. One may choose a fixed enclosing observer from the strong
analytic near-sphere class in accepted fact_id c9b870abbc056ca4.
The present construction still provides the two signs there, but a
distinct legal separated exact partner at that observer is excluded
by that accepted fact. Thus response attainability and exact-wall
closure are logically separate. This proof supplies the former at the
stated author level, with the costs above, and leaves the latter open.


---

# Exact historical source-access appendix

The preceding complete N37 proof is unchanged. Original N37 statement SHA256: 210ac2666700d1304573f2e87b34b368a1ed3d5a5d4d5ca503257df0a6350fee. Original N37 proof SHA256: 1c0353991a7841007e5aa56800723893b57d99d95371cf351893c520e9f8b529.

Original C127 candidate002 source repository: materials/rethlas-history-20261021/repository.git. Fixed commit: 821773b2f62ab669a6ceef19759acc3b1618e1f9. Original path prefix: research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/.

Original review-scope location: research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md at the same commit. It records candidate002's two separate full reread addenda; historical service NOT_SUBMITTED and NOT_FORMALIZED. Those historical reviews concern the original single-carrier response, not the new N37 annular and multiphase implications. C127 is supplied as an exact historical source, not as a native predecessor.

## Original C127 candidate002/STATEMENT.md

Git blob: ae1c02d21f836ab620811dbd27de411315c11718. SHA256: a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7.

<!-- BEGIN EXACT C127 STATEMENT.md -->
# Complete compensated response of one actual sound-soft wall

This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 such that D, its ENTIRE boundary Gamma=partial D, and its WHOLE own exterior G=R3\closure(D) are EACH connected. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use

    E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).

For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that

    J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
    r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]

is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
    W_N=-E_D[q h_N].

For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and satisfies m_N=O(N^-L) for every fixed L, with no monotonicity assertion. Set

    t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
    rho_N=t_N h_N+(t_N^2/2)g_N.

For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies

    (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0

in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

The limiting G_D is not in the EXACT single-wall real first-derivative image

    { -T_D[q h]: h in C-infinity(Gamma;R) }.

No assertion about the closure of this image or a bounded inverse is made.

There is also a complete fixed-observation version. Let A and B each satisfy these material, whole-boundary and whole-exterior hypotheses, and let closure(A) be strictly inside B, with positive gap and connected shell. Apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies

    (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]

in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.

<!-- END EXACT C127 STATEMENT.md -->

## Original C127 candidate002/PROOF.md

Git blob: 18f326cfaa658d1f9a440cbe4699fc4ec1fae317. SHA256: d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074.

<!-- BEGIN EXACT C127 PROOF.md -->
# Proof of the scoped response statement

All physical fields are used only in their own fluids. Complex observation points below refer to holomorphic extensions of explicit outgoing representations, not to another obstacle's physical field in solid. All operators are complete; there is no spherical or wall-mode truncation.

## 1. Fixed actual forward problem and a lawful common chart

Choose a smooth tubular collar of the whole compact Gamma and an enclosing sphere Sigma_R. With x=y+s nu(y), extend a scalar normal graph rho by

    Psi_rho(y+s nu(y))=y+[s+eta(s)rho(y)]nu(y),

where eta=1 near zero, is zero near the collar ends, and is fixed. Outside the collar use the identity. The extension is linear and bounded from C1(Gamma) to W1,infinity. If its derivative differs from the identity by less than a fixed number below one, it is a global orientation-preserving diffeomorphism; for smooth rho it is smooth. It is identity near Sigma_R. A small C2 ball also retains a positive tubular/reach margin at this fixed compact embedded surface. Supported graphs retain every other wall point. For a nested pair choose disjoint collars narrower than a fixed fraction of its positive gap.

Let O=B_R minus closure(D), and X0={u in H1(O):Tr_Gamma u=0}. The exact pulled total field solves A(rho)u=l_p, where

    A(rho)[u,v]=int_O C_rho grad u . grad bar(v)
       -k^2 int_O J_rho u bar(v)
       -<Lambda_R Tr_Sigma u,Tr_Sigma v>,
    J_rho=det DPsi_rho,
    C_rho=J_rho DPsi_rho^-1 DPsi_rho^-T,
    l_p(v)=<(partial_r-Lambda_R)p,Tr_Sigma v>.

Here Lambda_R is the FULL outgoing sphere DtN. The nonzero original-plane right side is fixed because the deformation is identity on a neighborhood of Sigma_R. Metric AND mass are retained. The inner homogeneous Dirichlet trace is exactly zero, so no missing inner surface forcing is replaced by a source model.

For completeness the fixed inverse acts on X0 to X0*. Compare A(0) with the coercive form int(|grad u|^2+|u|^2)-<Lambda_R,0 u,u>, where Lambda_R,0 is the exterior Laplace sphere map with multipliers -(ell+1)/R. The volume difference is compact by H1 to L2 compactness; Lambda_R-Lambda_R,0 is lower order than one and therefore compact H1/2 to H-1/2. These full sphere maps have the standard complete separated outgoing spherical-Hankel construction; no finite rows are removed. A(0) is Fredholm of index zero. A kernel element extends to an outgoing homogeneous exterior field with zero whole Gamma trace. The imaginary Green identity forces its complete far field to vanish. Rellich and continuation in connected G force the field to vanish. Thus A(0) is an isomorphism, with finite norm M.

The coefficient maps J_rho,C_rho are analytic in D(Psi_rho) in Linfinity on a small complexified C1 ball; transpose, not complex conjugate transpose, is used in this analytic extension. On REAL rho this is precisely the physical change of variables. There is a fixed constant C_A such that ||A(rho)-A(0)||<=C_A||rho||C1. In a ball of radius less than 1/(2M C_A), Neumann inversion is analytic and bounded by 2M. This is a fixed physical FORWARD inverse, not a real shape-control inverse or an inverse uniform over unrelated geometries. It supplies a third-order Taylor bound in the C1 graph norm for the pulled weak solution. All source changes are included in A(rho)^-1 l_p.

## 2. Complete observation norms

On the fixed sphere let f be the scattered Dirichlet trace. For zeta.zeta=1 its outgoing far field is

    F(zeta)=int_Sigma [ f partial_n exp(-ik zeta.x)
                           -exp(-ik zeta.x) Lambda_R f ].

The bilinear DtN pairing is interpreted in H1/2,H-1/2. The exponential and its derivatives form a bounded smooth family on compact K_sigma. The displayed map is therefore bounded from H1/2(Sigma) into Y_sigma. Together with the H1 trace theorem, section 1 gives an analytic shape-to-far-field map on the fixed C1 ball. In particular for fixed constants B_j,

    ||D F(0)rho|| <= B_1||rho||C1,
    ||D2 F(0)[rho1,rho2]|| <= B_2||rho1||C1||rho2||C1,
    ||F(rho)-F(0)-DF(0)rho-D2F(0)[rho,rho]/2||
          <= B_3||rho||C1^3.                         (2.1)

Norms here may be Y_sigma. They are all-mode bounds. The compact complex characteristic manifold contains neighborhoods of the real sphere; Cauchy inequalities also give each fixed real angular C^m bound, with constants depending on m and sigma.

For the fixed-B assertion choose a compact real collar K of Gamma_B strictly in G_A, with positive distance from closure(A). Choose a smaller smooth outward offset Gamma_A' of A inside B, and support the normal extension strictly inside Gamma_A'. Choose eta>0 so the real clearance of K from Gamma_A' exceeds 2eta, and put K_eta^C={x+i y:x in K, |y|<=eta}. The squared complex distance to every source point on Gamma_A' has positive real part. The principal square-root branch in exp(ik sqrt((z-y0).(z-y0)))/(4pi sqrt((z-y0).(z-y0))) is therefore holomorphic on a neighborhood of this compact set.

The fixed complete outgoing representation on Gamma_A', using its true DtN, bounds the holomorphic field on K_eta^C by its H1/2 trace on Gamma_A'. The graph extension is identity there, so that trace is bounded by the same pulled H1 solution. Define for an outgoing variation

    ||v||_X=||v^infinity||_Ysigma+sup_(K_eta^C)|v|.

Thus (2.1) holds in X too. Reducing the real collar slightly, Cauchy estimates control every real spatial derivative on Gamma_B. Its fixed smooth charts and normal then give both complete value and normal C^m seminorms. No inverse continuation estimate from a small far field is used. No analyticity of Gamma_B is required.

## 3. Exact real compensated boundary jets

On a fixed compact nonzero-q patch choose real a,phi as in the statement. Their existence with nonzero limiting r is proved in section 6. Put h=h_N and g=g_N. For the graph x -> x+(t h+t^2 g/2)nu(x), denote Eulerian first and second total-field derivatives by W,Z. Only these derivatives are outgoing. Differentiating the entire zero-wall trace gives

    W|Gamma=-h q,
    Z|Gamma=-2h partial_nu W-h^2 partial_nu^2 U-gq.

These identities follow from the exact fixed-domain change of variables, so no actual unknown field is evaluated on an inadmissible solid segment. The boundary PDE and zero whole trace give partial_nu^2 U=-Hq, while W=E_D[-hq] gives partial_nu W=-Lambda_D(hq). Hence

    Z|Gamma=2h Lambda_D(qh)+H h^2q-gq
           =2i h Im(bar(q)Lambda_D(qh))/bar(q).        (3.1)

The real g in the statement cancels ONLY the source-parallel part. It includes the complete outgoing imaginary DtN, not just its principal symbol. Since h has compact support inside the nonzero-q patch, g and (3.1) extend smoothly by zero; division elsewhere is unnecessary. Normal rotation and area factors are accounted for by the exact moved-wall trace and the pulled metric/mass; none is an independent incident load.

## 4. Complete fixed-geometry operator calculation

We use the standard smooth-surface classical pseudodifferential calculus, including elliptic parametrices, the principal commutator rule, and the localized noncritical oscillatory expansion stated below. Its applicability to the present complete exterior is as follows. Write Lambda=L+iK entrywise. Bilinear outgoing reciprocity makes L,K real symmetric operators. With Phi+=exp(ik|x-y|)/(4pi|x-y|), (Delta+k^2) Phi+=-delta, the complete exterior representation gives

    S+ Lambda+=-I/2+K0+.

The single-layer trace S+ has principal symbol 1/(2|xi|_Gamma); the smooth-surface double-layer trace K0+ is order -1. An elliptic PARAMETRIX, not an assumed genuine single-layer inverse, proves Lambda+ is classical order one with principal symbol -|xi|_Gamma. Internal Dirichlet resonances do not obstruct this parametrix. Repeating the identity for incoming Phi- and subtracting, both S+-S- and K0+-K0- are smoothing because sin(k|x-y|)/|x-y| and all the needed derivatives are smooth across the diagonal. Another parametrix yields Lambda+-Lambda- smoothing. Real coefficients give Lambda-=bar(Lambda+), so K is smoothing. Every lower-order term of the true exterior operator remains in these conclusions.

Write q=u+i v, with u,v real, and define on real functions

    C=M_u L M_v-M_v L M_u,
    R=M_u K M_u+M_v K M_v,
    A_q h=Im(bar(q)Lambda(qh))=(C+R)h.

Here C is skew-adjoint for real L2(dS), R smoothing. With Fourier convention D=-i partial, cancellation of the order-one terms gives the order-zero principal symbol

    c_0(x,xi)=i hat(xi).J,  J=u grad v-v grad u.

For every real smooth test b, exact transposition gives

    int b h C h=(1/2)int h [M_b,C]h.                   (4.1)

The commutator is order minus one with principal symbol

    -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.      (4.2)

All gradients, norms and area are for the actual induced metric. Lower symbols of C contribute only order minus two after this commutator, including surface-density corrections. One may equivalently use half-density coordinates.

Precisely the standard oscillatory rule used is: if P is classical of order minus one with principal p_-1, a is supported in a smooth coordinate patch and dphi never vanishes there, then

    P(a exp(plus/minus iNphi))
      =N^-1 exp(plus/minus iNphi)p_-1(x,plus/minus dphi)a
                  +O_L2(N^-2).

The remainder uses finitely many fixed symbol/amplitude/phase seminorms and is uniform for bounded test families. This follows by the usual local oscillatory kernel expansion around plus/minus N dphi; integration by parts treats the part off the diagonal. It is the classical smooth calculus, not an analytic-boundary or high-energy scattering approximation.

Apply this rule to (4.1). The symbol (4.2) is even in xi. Both signs of the REAL cosine are kept; the cross terms with phase 2Nphi are nonstationary and rapidly decreasing. The cosine average and transposition each contribute one-half. The smoothing R term also decreases faster than every power after testing. Thus

    N int b h_N A_q h_N
       =-(1/4)int grad b . [a^2|grad phi|^-1 P_perp J]+O_b(N^-1)
       =(1/4)int b r+O_b(N^-1).                        (4.3)

The same holds for complex b by linearity. This is a weak statement on the wall; high-frequency wall sidebands have not been declared absent.

## 5. Uniform all-output limit

The complete outgoing map T_D has a kernel P_infinity(zeta,y), smooth in y and holomorphic in zeta, uniformly bounded in every fixed y seminorm on K_sigma. For example use the mixed-reciprocity kernel given by the actual normal response to exp(-ik zeta.x); its compact-boundary data are holomorphic in zeta, the fixed forward inverse is bounded, and smooth boundary regularity gives the stated seminorms. These are mathematical test incidences, not extra physical loading of D_N.

Apply (4.3) to the uniformly smooth tests P_infinity(zeta,y)/bar(q(y)), cut off to a slightly larger nonzero-q patch. From (3.1) one obtains

    ||N Z_N^infinity-(i/2)T_D[r/bar(q)]||_Ysigma<=C/N. (5.1)

Direct repeated integration by parts against the same smooth kernel gives

    ||W_N^infinity||_Ysigma<=C_L N^-L for every fixed L. (5.2)

In the fixed-B version, the outgoing Poisson kernel at K_eta^C is also holomorphic in the observation and smooth in the wall variable, uniformly on that compact set. The same argument proves (5.1)–(5.2) in X with the corresponding complete outgoing fields. It directly pays all fixed-B Cauchy derivatives, not by continuation from the far field. These are estimates of complete kernels and include all angular and spatial tails.

## 6. Actual original-plane nonvanishing

The actual q cannot vanish on an open wall patch. Nor can it have a constant phase on a nonzero-q open patch. For either assertion, the relevant complex field or a constant-phase-rotated real component of U has zero value and normal Cauchy data on that patch. Its local zero extension across that smooth wall solves the constant-coefficient Helmholtz equation distributionally: both jumps vanish. Elliptic regularity/analytic continuation makes it zero in a neighborhood, then in the connected own exterior. In the constant-phase case this would make U real up to one constant phase. Both conclusions contradict U=exp(ik d.x)+O(1/|x|) along an unbounded sequence on the d ray. This argument uses an auxiliary Cauchy-zero extension, not a physical field through material.

It follows that there is a patch with q nonzero and J nonzero at some point. Choose dphi there not parallel to J and shrink the patch so dphi stays nonzero. The vector V0=|grad phi|^-1 P_perp J is nonzero at that point. Choose a real compact bump with a=1 there and directional derivative V0.grad a different from -div(V0)/2. Then r=div(a^2 V0) is not identically zero. The datum r/bar(q) is smooth, supported and nonzero. Its complete outgoing far field is nonzero by Rellich and own-exterior continuation. This proves the nonvanishing in the statement without a quantitative normal lower bound outside the chosen patch.

## 7. Polynomial remainder and source-based amplitude

For every fixed m, ||h_N||Cm<=C_m N^m. Fixed-domain boundary elliptic regularity gives Lambda:H^(m+3)->H^(m+2). Surface dimension two and Sobolev embedding H^(m+2)->Cm, together with Leibniz on each derivative and the supported division, give

    ||g_N||Cm<=C_m N^(m+3).

In particular ||h_N||C1<=CN and ||g_N||C1<=CN^4. Insert rho=t h_N+t^2 g_N/2 in (2.1). The exact terms through order two are t W_N+t^2 Z_N/2. The remaining terms, including both mixed Hessian terms, obey

    ||Rem(N,t)||<=C[|t|^3 N^5+|t|^4 N^8
                                  +( |t|N+|t|^2N^4 )^3]. (7.1)

If |t|N^3<=1 this is at most C' |t|^3N^5. Constants come from the SAME fixed physical inverse, chart and observation norm and do not depend on N,t. No actual source derivative or high-frequency normal factor is silently frozen.

For the far-field statement m_N=||W_N^infinity||Ysigma>0. For the fixed-B statement use m_N=||W_N||X>0 instead; a far-field-only amplitude does not control near-field observations. Positivity follows because qh_N is nonzero and the full outgoing map is injective. Equations (5.2) imply t_N=sqrt(Nm_N) tends to zero faster than every fixed inverse power. With epsilon_N=t_N^2/N=m_N,

    ||t_N W_N||/epsilon_N<=t_N ->0,
    ||Rem(N,t_N)||/epsilon_N<=C t_N N^6 ->0.

Using (5.1) and the Taylor factor one-half now proves the claimed limit with factor i/4. Further,

    ||rho_N||Cm<=C_m[t_N N^m+t_N^2 N^(m+3)] ->0

for EVERY fixed m. Thus all sufficiently large finite graphs are lawful smooth ambient images and preserve topology, entire boundaries and own exteriors. For the nested version their displacement is eventually less than half the old gap. No diagonal collapse is used. This is a sequence of small physical responses at the fixed base, not an iteration towards matching.

## 8. Exact single-wall range distinction and fixed-B identification

If the nonzero limit G_D equaled -T_D[q h] for a smooth REAL h, complete far-field uniqueness would give -qh=i r/(4bar(q)) on the whole wall. On the supported patch multiplication by bar(q) equates a real quantity to a nonzero purely imaginary quantity, impossible. This says nothing about the closure of the derivative image or the combined two-wall derivative.

For fixed B all real observation points are in G_A for large N. With f=U_A|B, the actual own-exterior relation is partial_nuB U_A=q_B+Lambda_B f. The X convergence therefore gives the complete actual expansion

    (U_A_N|B, partial_nuB U_A_N-q_B)
      =(f,Lambda_B f)+epsilon_N(V|B,partial_nuB V)+o(epsilon_N)

in every fixed C^m norm. B and its actual q_B are fixed because its material does not change. The limiting value trace cannot be zero: outgoing uniqueness on B would then annihilate V outside B and continuation in connected G_A would contradict its nonzero A trace. Both fields keep exactly the original p; only their difference and V are outgoing.

## 9. Limit of the conclusion

The generated r is a supported divergence from a nonnegative squared real amplitude. Its sign cannot be freely chosen by negating the oscillation. Pairing the two-wall directions with the actual residual reproduces a positive-cone condition; no span-surjectivity or target-alignment assertion appears in this theorem. For a moving B the actual pulled value U_A,N(X_B,N) has first derivative -Tr_B E_A(q_A h_A)+h_B(q_B+Lambda_B f). Thus the fixed-B assertion is not a same-scale moving-wall assertion. The present proof supplies no equality of the two complete far fields, protected matching neighborhood, cumulative continuation, or CB/SC terminal result.

<!-- END EXACT C127 PROOF.md -->

## Original C127 candidate002/DEPENDENCIES.md

Git blob: 9a70b1ee456f034cfa5ac8a4de1805abf6a3a2f2. SHA256: c50c559ccbc872ec23e02c9d9bb80cdfffdd851989e4938af553a7cdc8a6cc7e.

<!-- BEGIN EXACT C127 DEPENDENCIES.md -->
# Exact dependency and comparison boundary

The declared validation object is STATEMENT.md and its complete PROOF.md, together with the present dependency boundary and the mathematical prior extracts listed below. It is a fixed-geometry nonlinear response result, not a solution of the original equal-data problem. No author, service, peer, ROOT or historical verdict is a premise.

## Analytic facts and their precise uses

1. For a bounded smooth obstacle with connected own exterior, the outgoing exterior Helmholtz Dirichlet problem at a real k>0 has a unique solution for every H^(1/2) boundary trace; its normal trace is in H^(-1/2). On smooth data all local boundary derivatives are smooth. No interior nonresonance is assumed. PROOF sections 1 and 4 reconstruct the fixed weak inverse, its exact outgoing sphere condition, and the layer parametrix used here. The norm of this fixed inverse is finite but is not uniform over a new class of domains.
2. Rellich uniqueness, distributional Cauchy-zero extension, and unique continuation are used in a connected actual exterior. A zero value and normal jump permit a local auxiliary extension of zero across a smooth wall. No unknown physical field is continued through an opponent's solid. Section 6 explains the source-specific plane-at-infinity contradiction.
3. Fixed smooth-domain trace/elliptic regularity, Rellich compact embedding and Sobolev embedding are used in the spaces and derivative orders printed in sections 1, 2 and 7. The exterior DtN is order one. The proof does not assume it is a real shape-control inverse.
4. The ordinary classical smooth pseudodifferential calculus supplies an elliptic parametrix, the leading commutator symbol, and the localized noncritical oscillatory expansion stated explicitly in section 4. The complete exterior sign and smoothing imaginary part are derived there using outgoing and incoming layer kernels. A parametrix is sufficient; no invertible single-layer trace at resonance is assumed. The full second jet and exact skew-adjoint identity precede the symbol estimate. No one-sided angular truncation occurs.
5. Bounded holomorphic observation follows from the fixed outgoing representation and compact complex observation sets. The shape-to-observation map is analytic on a fixed small complex C1 parameter ball by the weak-operator Neumann series. This is ordinary forward differentiability, not an analytic matching section. The separate fixed-B amplitude is defined using X, not Y_sigma alone.

These are standard analytic tools. The packet is not a claim to reprove general elliptic theory. Their complete specialized hypotheses, signs, domains and application are given in the proof; the historical mathematical extracts supply the closest full local derivations used for comparison.

## Exact local predecessor extracts

The extracts retain complete mathematical sections and omit prior report headers and verdict sections to protect the reviewers' initial reconstruction. Extraction intervals and original SHA256 are bound in PRIOR_SOURCE_BINDING.json. No original file is changed.

- C067 HOSTILE_SECOND_JET_CHECK, original blob 05a74726c324b48bd6c4acbcc0a181e692e2d246: complete mathematical sections 1–6, lines 7–195. This already derives full second jets, exterior DtN singular structure and smoothing incoming/outgoing difference, nonconstant-phase use, and real linear-span density. It expressly does not supply physical cone attainability or a quantitative nonlinear correction.
- C067 SIGN_CHECK, original blob fa80badd3b2dffd5b9884e19b3e90e5e833b0c58: complete mathematical sections 1–6, lines 7–274. This already derives the stationary residual Hessian, exact symmetrization, order-minus-one phase-gradient symbol, real oscillatory controls, and conditional descent when a sign is available. The variable monotone phase condition remains outside that conclusion. These formulas and the conditional sign test are REUSE, not a current novelty claim.
- C099 CORRUGATION_MODEL_TEST, original blob e0a62c300a1834590b994ee9830fef1fd667a4d5: entire 37-line note. This is an exact flat auxiliary calibration, not an actual bounded obstacle theorem. Its final unpaid arrow is curved whole-response phase transfer with nonlinear/strong costs. It is a comparison, not a premise about a physical candidate.

## Difference being put to independent scrutiny

The proposed additional statement is the complete output limit for a specifically compensated actual-wall corrugation, followed by a source-based amplitude choice that pays the nonlinear remainder in every fixed smooth geometry seminorm. It includes a separate full fixed-B Cauchy version in a stronger observation norm. It uses the SAME actual original-plane normal q and complete outgoing operator throughout.

The elementary phase nonvanishing, second-shape formulas, commutator calculus, fixed forward analytic inverse, optical law and the surviving cone condition are old/standard. None is separately submitted as a new result. Whether the assembled scoped statement is beyond these precisely read prior assertions is for separate assessment; worldwide and whole-corpus novelty are UNKNOWN.

## Excluded applications

No stationary pair, matched pair, decreasing residual, target-aligned cone, bounded inverse, cumulative matching path, new uniqueness region or original CB/SC terminal theorem is established. The fixed-B expansion is not a joint moving-wall expansion at the same scale. A far-field-only amplitude does not pay fixed-B near-field data. A real linear span is not a physical cone, and an exact-image distinction is not a closure or controllability theorem. Strong geometry cost divided by response scale diverges for this sequence. No C095/C105 inverse, auxiliary illumination or hidden acceptance is imported.

<!-- END EXACT C127 DEPENDENCIES.md -->

