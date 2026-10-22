# Proof and source-specific failure budget

execution_backend: PHAROS. stage11n41. **AUTHOR_UNVERIFIED.**
This is one integrated audit, with definitions and conditional seed
interfaces in S.md. No new intermediate assertion is an accepted fact.
The exact positive-h calculations, complementary transmission bound,
and source-specific tail test are supplied here in full. The new
aperture-cell limit of the seed is not silently assumed accepted.

## 1. Reading boundary and what must actually be consumed

The complete native author packet a57548fcb044f7fd was obtained and
saved as sources/SEED_GM.md. Its S, P, RESULT, SOURCE_READINGS and
SELF_AUDIT, and its 20261022T055648Z natural report, were read. Its
proof uses a sesquilinear receiver energy, unlike the previously
rejected bilinear formulation. Its transfer is at the same outgoing
Schur root. It retains the original load and opposing volume forcings.
These distinctions are necessary for the calculation here.

This is not a second whole independent verdict on that seed. The
question assigned here is what its own same-body estimates would pay.
The exact new consumer does not need a quantitative cell limit; the
asymptotic finite frame and positive limiting target distance use the
explicit estimates (I1)–(I3). This dependence is retained as a
conditional interface because no native fact for the seed exists.
The outcome is more than a formal conditional representation: it
identifies the exact actual d_h in (T3), reconstructs the full
suppressed complement estimate, and proves the necessary inequality
(T5), which can be checked at one positive physical design without
knowing a rate for e_mass,m.

The full fixed outgoing problem and smooth Dirichlet/Green conventions
come from accepted 710f3a7e2925744b at its fixed-domain scope and
edce6d1507222d53, part 1. No one-port geometry or zero of 710 is
transferred to this toroidal construction. The actual full-wall flux
condition is accepted 3079f11ab880c409; it is kept as a limitation,
not replaced by a root formula or by this linear cost estimate.

## 2. Uniform full complementary inverse for this geometry

Use the pulled-back bilinear form, without conjugation,

 B_u(v,z)=∫(A_u∇v·∇z-k²J_u vz)-<Λ_T Tr v,Tr z>,
 A_u=det(DT_u)DT_u^-1 DT_u^-T,   J_u=det(DT_u).

The outer DtN is complete. Its degree-l multiplier is
k(h_l^(1))'(kT)/h_l^(1)(kT), whose imaginary part is positive and
whose difference from -(l+1)/T is O((l+1)^-1). Thus the difference
from the exterior Laplace DtN is compact H^(1/2)→H^(-1/2).
The positive quadratic form
Q(z)=∫|∇z|²-<Λ_Lap Tr z,conj(Tr z)> controls ambient H¹:
otherwise compact L² convergence of a unit sequence with vanishing
gradient and outer trace would give a zero constant and contradict
normalization. Mass and the outgoing-minus-Laplace correction are
compact. This is the fixed-inverse construction of 710, used for
these spaces with its hypotheses checked below.

At h=0 the zero-material space is the direct sum of the zero-boundary
cavity space and the exterior-of-C zero-boundary space. The complete
Dirichlet k² eigenspace of K0 is exactly span(φ1,φ2,φ3): the radial
one-dimensional operator is -∂_r²+l(l+1)/r²; the l=0 zeros are nπ,
π<z1<3π/2, every higher l has strictly greater first eigenvalue
than l=1, and all later radial eigenvalues at l=1 are greater.
Removing these three moments leaves an invertible cavity restriction.
The exterior restriction is invertible by outgoing uniqueness and
Fredholm index zero. Unique continuation applies to connected G_C.

Every fixed member of this limiting moment-zero space W0 belongs to
W_h because the smoothed material is contained in C\closure(K0).
Every ambient H¹-bounded sequence in W_h has a weak limit in W0:
outside the finite limiting route arcs the material eventually fills
C\closure(K0), those arcs have measure zero, and ambient H¹ enforces
the limiting zero traces. The three moments pass to the limit.

If the complementary inverse norms were unbounded, choose unit
approximate null vectors. Test against each fixed W0 vector to
identify their weak limit as zero. Test next with their conjugates,
which remain moment zero since the φ_j are real. Compact mass and
outer-boundary corrections tend to zero, contradicting coercivity
of Q. This proves the uniform complete W_h inverse at u=0. A
small fixed form-norm perturbation proves the same for the actual
u_h=O(h³). It removes no additional modes and makes no assertion
that the FULL resonant inverse is uniformly bounded.

The same argument on W0 with the small pulled-back coefficients gives
a uniformly bounded closed-cavity complementary inverse. This is the
closed comparison used in §4, not an additional tuning equation.

For later use, the residual of φ_j against a moment-zero test is a
normal trace on the inner aperture caps, plus an O(|u_h|) form error.
The fixed spherical trace H¹→H^(1/2)→L⁴ and area O(h²) give dual
norm O(h^(3/2)). Consequently

 ||w_(h,j)-φ_j||_H1≤C_m h^(3/2).                         (2.1)

The exact Schur equations give
-(Δ+k²)w_(h,j)^phys=Σ_i(S_h)_ij σ_i, where
σ_i=(φ_i/J_(u_h))∘T_(u_h)^-1. They are supported inside the cavity.
The usual Green calculation, with the conjugate inserted for energy,
gives S_h^T=S_h and

 (S_h-S_h*)/(2i)=-k(w_h^∞)*(w_h^∞).

Hence at the same real tuning root Re S_h=t²A_m,
S_h=t²M_h with M_h=A_m-ikF_h*F_h exactly. No free damping matrix is
substituted. The load of the original plane is the one in S.md.

## 3. Exact nonzero-Dirichlet Schur identity

Let f be any smooth complex boundary value compactly supported in the
protected cap, and let u=E_Dh^+f. Define its physical moment vector
a_i=∫σ_i u, equivalently ℓ_i(u∘T_(u_h)). Let

 b_j(f)=∫_(∂D_h)κ_(h,j) f dS.

Test the homogeneous equation for u against w_(h,j)^phys, which has
zero trace on the COMPLETE wall. Since u is outgoing, its complete
outer DtN contribution is also homogeneous. Thus B(u,w_j)=0.
Integrating the lift equation against u, with fluid normal -ν_Dh
on the material wall, gives

 B(w_j,u)=(S_h a)_j-∫κ_(h,j)f dS.

The outer bilinear pairing is symmetric, so

 S_h a=b(f).                                             (3.1)

This sign includes the material-to-fluid normal. There is no complex
conjugation in (3.1), because this is a bilinear Green identity.
The radiation energy identity in §2 is a different, conjugated use.

Let v_h[f]=u-w_h^phys a. It has boundary f, all three moments zero,
and B(v_h[f],z)=0 for every z∈W_h. This characterizes it uniquely by
the complementary inverse. It need not be homogeneous in the cavity:

 -(Δ+k²)v_h[f]=-Σ_j b_j(f)σ_j.

That forcing cancels the entire lift forcing in u. It vanishes in
every tube and outside C. Thus

 E_Dh^+f=w_h^phys S_h^-1 b(f)+v_h[f]                     (3.2)

is an exact full-domain representation, not a projected field model.
In particular v_h[f] is distinct from the original-plane background
v_h^phys in S.md. They share the full complementary space, but their
loads and boundary values are different.

## 4. Cap data cross the complete nonresonant complement only once

We prove the estimate

 ||v_h[f]|G_C||_Y≤C_m t||f||_H^(1/2)(∂D_h)              (4.1)

for ALL the above cap data. The fixed positive separation of their
support from the mouths is essential; no frequency cutoff is imposed.

First solve the closed-cavity comparison with the SAME small real
u_h, the same nonzero cap trace f and zero moments. To construct it,
take a bounded trace extension supported in the fixed cap collar,
subtract its three moments using the zero-trace φ_j, and solve the
remaining equation on W0 with the full closed complementary inverse.
Call the physical cavity solution v0[f], extended by zero outside
the cavity. Its nonzero cap trace is shared by v_h[f]; their difference
has zero material trace and is a valid zero-material H¹ function.
One can equivalently extend both through the cap using the same
fixed lifting, which cancels in the difference.

We have ||v0[f]||_H1≤C_m||f||_H^(1/2). Its weak equation on the
cavity is a linear combination of the three σ_j, with coefficients
bounded by this same norm: subtract the three moments of a test to
reduce it to W0. Near every mouth, its boundary value is zero and
its equation has smooth finite-dimensional forcing. The supports
are a fixed positive distance away. Fixed-patch boundary elliptic
estimates therefore bound every fixed derivative of its mouth
normal trace by C_(m,s)||f||_H^(1/2). These constants do not depend
on the oscillation of f within the protected cap.

Integrate v0[f] against a test in W_h. The entire volume source
vanishes against that test by its moment-zero condition. The only
remaining residual is the closed-cavity normal trace on the opened
inner apertures. Its dual norm is bounded by

 C_m||f||_H^(1/2)|apertures|^(3/4)
 ≤C_m h^(3/2)||f||_H^(1/2),

using the fixed-sphere L⁴ trace estimate. The comparison surfaces
agree near every mouth because T_(u_h) is identity there. The full
W_h inverse yields

 ||v_h[f]-v0[f]||_H1≤C_m h^(3/2)||f||_H^(1/2).            (4.2)

In particular this bounds v_h[f] in all the tubes and the entire
outer receiver, where v0[f] is zero. All modes remain in (4.2).

Choose cuts at a fixed large multiple of each tube radius within
the straight end collars. Inlet scaled elliptic estimates, including
the smooth zero side wall, convert (4.2) to the inlet value/conormal
pairing bound C_m h³||f||_H^(1/2)². For clarity, in a strip of size
r_p~h the Poincare estimate is ||v||_L2≤C r_p||∇v||_L2.
Rescaling the strip by r_p and the value by r_p makes its H¹ norm
bounded by C_m||f||_H^(1/2). The cut flux scales back by r_p³.
The strip equation is homogeneous; the volume source lies inside
the cavity. The extra inlet term from differentiating the exponential
weight is bounded as well: b_p times the squared cut trace is of
order r_p^-1·r_p^4=r_p³ in the same normalization. Thus this bound
does not assume a modal approximation.

The receiver contains all outer stubs, all rounded mouths and the
whole exterior of C up to the same outer sphere. Its energy is

 a_rec(v,w)=∫_rec(∇v·∇conj(w)-k²v conj(w))
               -<Λ_T Tr v,conj(Tr w)>.

For homogeneous outgoing receiver solutions, with arbitrary complex
cut traces, Re a_rec(w,w)≥c_m||w||_H1(rec)² at small h.
Here is the argument needed for this use. Reflect the cut traces
into strips of length comparable to r_p and cut them off in one
more strip. Transverse Poincare pays the cutoff gradient uniformly,
giving an ambient H¹ extension. A normalized countersequence has
a weak limit solving the zero-wall outgoing exterior-of-C equation
away from the finitely many limiting mouth points. Cutoffs in balls
of radius s about those points have gradient-square integral O(s);
smooth-test approximation removes the points from the weak equation.
The limit is zero by outgoing uniqueness. Compact mass and the
outgoing-minus-Laplace boundary terms now tend to zero. The positive
gradient/Laplace energy controls the ambient extension and hence the
receiver norm, contradicting normalization. This proves the claim.
Replacing this sesquilinear energy by a bilinear quadratic form
would invalidate it; no such replacement occurs here.

In dimensionless tube coordinates, write r_p=ℓ_p h(1+β_p h) and
use the exact parallel-frame tube metric

 ds² g_p²+r_p²|dz_⊥|²,   g_p=1-r_p c_p(s)·z_⊥.

For a fixed sufficiently large C_*, put B=μ/h-C_* and choose the
weight exp(b_p(s-Mr_p)), b_p=B/(ℓ_p-2Mr_p). Each weight equals one
at the inlet and exp(B) at the receiver. Since the fixed design has
bounded curvature and β values, C_* can be chosen so that

 b_p=μ/r_p-O(1),     μ/r_p-b_p≥c_*>0,

with c_* large enough to dominate the fixed curvature terms. Multiply
the homogeneous equation by weight² times the conjugated field in
all tubes and by exp(2B) times its conjugate in the single receiver.
Every interface conormal cancels. With W=weight v, the axial form
is g_p^-1(|∂_sW|²-b_p²|W|²). The transverse part is
g_p r_p^-2|∇_⊥W|², with measure r_p²ds dz_⊥. The disk Poincare
bound, the positive deficit, and g_p=1+O(r_p) leave the positive
axial term, nonnegative transverse excess, and c_m h^-1|W|².
The physical Helmholtz mass is smaller and is absorbed. Apply the
proved receiver inequality. The inlet flux bound gives

 ||v_h[f]||_H1(rec)
 ≤C_m h^(3/2)exp(-μ/h)||f||_H^(1/2).                    (4.3)

The receiver's uniform extension and the fixed ∂C L⁴ trace give,
on outer apertures of area O(h²),

 ||Tr_(∂C)v_h[f]||_L1
 ≤C_m h^(3/2)||v_h[f]||_H1(rec)
 ≤C_m h³exp(-μ/h)||f||_H^(1/2)=C_m t||f||_H^(1/2).       (4.4)

The trace is zero on the rest of ∂C. Outside C the field is exactly
P applied to this COMPLETE trace, since its volume source is inside
C. The separated full Poisson kernel maps its L¹ norm to the fixed
complex collar and full FF4 norm with a constant K_Y,0. Equations
(4.3)–(4.4) prove (4.1). This proof uses neither a rate for aperture
mass convergence nor the three-column far-field limit. It supplies
an operator estimate for every cap datum in the full trace norm.

## 5. Exact density and the leading balanced moments

On the fixed protected chart, (I3) makes the real map
f_h(s)=tq_h(Ψ_+(s))/a_m C¹-close to the identity. Its derivative
has smallest singular value at least 1/2 after reducing h. The
contraction s=z-(f_h(s)-s), on a slightly larger disk, supplies its
inverse on the chosen annulus. Higher inverse derivatives follow
by repeatedly differentiating f_h(s_h(z))=z; for every fixed order
the inverse matrices remain bounded and (I3) bounds the remaining
terms. The same argument gives convergence at that fixed order.
The area formula is exactly J_h in S, and det Ds_h stays positive.
This proves all the normalized chart and area bounds in S §2.

Density transport (I4) preserves the actual area mean exactly.
Division by conj(q_h) gives the explicit boundary value

 f_r(Θ_h(z))=(i t/(4a_m))
                 r(z)J0(z)/(conj(z)J_h(z)).             (5.1)

Every denominator is bounded away from zero on the support. Smooth
coordinate changes with bounded first derivatives and inverses
preserve the H^(1/2) difference-quotient norm on this fixed compact
support. Multiplication by the uniformly Lipschitz factors is also
bounded: expand the product difference and bound its second term
using the Lipschitz constant and the integrable remaining kernel.
Thus ||f_r||_H^(1/2)≤C_m t N(r). The C^s bounds follow by the
product and chain rules, for each fixed s. Changing from normalized
z to raw q=(a_m/t)z gives the stated area derivative powers.

For completeness, (2.1) can be upgraded on the protected caps for
each lift. Its local equation has forcing Σ_i(S_h)_ijσ_i and zero
trace on the same fixed spherical wall. The source is smooth there.
The receiver bound applied to the lifts gives ||w_h^∞||≤C_m t;
with Re S_h=t²A_m and the exact radiation identity, S_h=O(t²).
Fixed nested boundary estimates applied to w_j-φ_j therefore give

 ||κ_(h,j)∘Ψ_+-κ_j^0∘Ψ_+||_C^s≤C_(m,s)h^(3/2),
 κ_j^0=-q0 sqrt(3/(4π))ω_j.                              (5.2)

The upgrade for the actual total field uses homogeneity and zero
trace directly in (I3), as in seed P §9. It uses finite smooth
regularity, without assuming an analytic bound on the drilled wall.

Substitute (5.1) in (3.1). The J_h factors cancel, and exactly
b(f_r)=(it/4)L_h r. Outside C, (3.2) and S_h=t²M_h give

 V_h[r]=(i/4)H_h M_h^-1 L_h r+v_h[f_r]|G_C.

Equation (4.1) proves (R1), with R_h[r]=v_h[f_r]|G_C and full
bound C_m t²N(r). In particular the two powers of t have separate
origins: one from 1/conj(q_h), one from complement transmission.

Equations (5.2) and the chart convergence give
||L_h-L_m||≤C_m(h^(3/2)+ε_cap) on this full profile space. At the
limit the ratio of the real lift conormal to a_m conj(z) is exactly
ω_j/(ρ_m conj(z)). Since

 Re(z)/conj(z)=(1+exp(2iθ))/2,
 Im(z)/conj(z)=(exp(2iθ)-1)/(2i),

the true mean-zero condition gives (R2). It is a complex hyperplane:
for c_m=ρ_m(1,i,0), c_m*l=ρ_m(l1-i l2)=0. The phase is (1,-i,0)
in the load hyperplane, not (1,i,0). Confusing these conjugations
would incorrectly assign the leading range.

To verify surjectivity without discarding other profiles, choose a
real nonnegative smooth radial bump χ supported strictly inside the
annulus. Use

 r(ρ,θ)=χ(ρ)(A cos(2θ)+B sin(2θ)+C cosθ+D sinθ).

Its area mean is zero because J0 is radial. Angular integration gives

 A2=π(A+iB)∫χ(ρ)J0(ρ)ρ dρ,
 A1=π(C+iD)∫χ(ρ)J0(ρ)sqrt(1-ρ²)dρ.

Both real integrals are positive. Thus A1,A2 range independently
over C. This is an explicit bounded finite-dimensional right inverse
for the LEADING moment map. Every other smooth real profile is still
covered by (R1) and its full norm bound; the Fourier calculation is
only a range witness, not a truncation of the response operator.

Because G_m>0, M_m is invertible: for any z,
|Im(z*M_mz)|=k z*G_mz≥kg_m|z|², where g_m=λ_minG_m.
It follows that ||M_m^-1||≤1/(kg_m). Also H_m is injective because
its far-field Gram is positive. This proves the exact leading rank.
For small h the same bound with 2/(kg_m) holds for M_h^-1.
From (I1), the complete normalized Gram differs from G_m by
O_m(e_H,m), and the inverse identity gives
||M_h^-1-M_m^-1||≤C_m e_H,m. Insert these estimates and (5.2) in
(R1) to obtain (R4). No radiation diagonalization or discarded
cross term is used.

## 6. Resolve the actual target into the leading frame and its remainder

No free target is introduced. On G_C the original-plane terms cancel,
and the exact full target is

 Z_h=W-U_Dh=Pg-H_h c_h-B_h.

Adding and subtracting H_m c_m and H_m c_h gives (T1). This keeps the
original quadrature/passive bias, normalized coefficient error, whole
column error and original complementary background separately. The
total estimate is

 ||Z_h||_Y≤Q_m+||H_m||e_c,m+e_H,m||c_h||+C_m h³.          (6.1)

It is compatible with the seed's E_m formula; its terms are the same
actual errors, grouped differently. It does not say any term lies in
the balanced frame.

Here is a completely specified projection for that frame. Let J be
the 3×2 matrix with columns (1,-i,0)^T and (0,0,1)^T. Define
B_m^bal=H_m M_m^-1 J and its ordinary far-field map C_m^bal.
The latter has positive Hermitian Gram because G_m>0 and J has
independent columns. For any outgoing v in Y put

 Π_m^bal v=B_m^bal[(C_m^bal)*C_m^bal]^-1(C_m^bal)*J_∞v.

It is a bounded complex-linear projection on Y with range exactly
(R3). The same range is the real four-dimensional attainable leading
space, by §5. Applying Π and I-Π to (T1) proves (T2) exactly. In
particular Z_h^bal is an actual, computable projection of this target,
and the explicit four bump profiles give it a leading realization
with N≤C_m||Z_h^bal||_Y. Its ACTUAL response has the full error (R4).

For the finite coefficient contribution let d=c_m-c_h. The functional
λ(d)=c_m*M_m d is complex linear. Since
n_m=M_m^-1c_m/(c_m*c_m) has λ(n_m)=1,

 H_m d=H_m[d-λ(d)n_m]+λ(d)H_m n_m.

The first term is in the balanced frame, while the second is the one
complex-dimensional complementary direction in ran H_m, unless its
coefficient vanishes. Its coefficient is bounded by C_m e_c,m.
This is an algebraic splitting inside the full three-column image;
it is not asserted to coincide with the far-field orthogonal split.
The matrix and q conjugations in λ are essential.

The quadrature error Δ_m is the fixed actual difference
Pg-H_m c_m, including the optical rescaling ρ_m. It is not a generic
outgoing vector. Its component (I-Π_m^bal)Δ_m is not set to zero.
Neither the small norm Q_m nor the optical scalar identity puts it
in the balanced frame. The next section proves a nonzero component
outside even the larger three-column image.

## 7. A strictly positive tail of this actual target at fixed m

First g is nonzero. The layer Ω=B\closure(C) has orthogonal inward
toroidal coordinates of thickness δ, with area factor
J_t=(a-t)(R0+(a-t)cosθ). Its maximum/minimum ratio gives
J_min/J_max≥21/40. Apply the one-dimensional Dirichlet inequality
on each normal segment and integrate in θ,φ:

 ∫_Ω|∇u|²≥(21/40)π²δ^-2∫_Ω|u|²>k²∫_Ω|u|²

for u∈H¹_0(Ω), since δ≤1/(2k). If g=0, W has zero values on both
complete boundary components of Ω, so this inequality and its
Helmholtz equation force W=0 there. Unique continuation on the
connected G_C would then force U_B=0 in its exterior. Its value is
exp(iks)+O(s^-1) along x=sd as s→infinity, which cannot
vanish. Thus g≠0.
This proof uses the actual original unit plane. It needs no extension
of U_B into the cavity or through the deep material of C.

Suppose J_∞Pg belongs to ran F_m. Then for some z∈C³ the complete
ordinary far fields of Pg and H_m z agree. Their difference is an
outgoing homogeneous field in G_C. Rellich gives zero outside an
enclosing sphere, and unique continuation on connected G_C gives

 Pg=H_m z throughout G_C.                                (7.1)

For a source point y_p, the Dirichlet Poisson kernel P_(y_p), as a
function of the field point, has smooth zero boundary trace on
every relatively compact boundary patch not containing y_p.
This follows directly from the Dirichlet Green kernel: away from
the diagonal it is smooth up to both boundary variables, vanishes
when the field variable is on ∂C, and differentiation in the source
normal preserves that zero. The Green kernel is symmetric by its
bilinear Green identity; the outgoing-outgoing Wronskian at infinity
vanishes. Thus this assertion uses the full physical Poisson kernel,
not a point monopole placed in free space.

Take boundary limits of (7.1) on each patch avoiding the finitely
many y_p. Every term of the finite sum H_m z has zero trace there,
so g=0 on ∂C\{y_p}. Smoothness of g gives g=0 everywhere, the
contradiction just proved. Therefore J_∞Pg is NOT in ran F_m.
The latter is finite dimensional and closed in L²(S²), so

 d_m=dist_(L2)(J_∞Pg,ran F_m)>0.                          (7.2)

It also satisfies d_m≤||J_∞(Pg-H_m c_m)||_2≤Q_m/sqrt(4π).
This is the actual finite quadrature target error, not a new
high-frequency inverse-test target. There is no claimed positive
lower bound uniform over improving designs m.

For the exact positive-h columns use

 P_h^3=F_h(F_h*F_h)^-1 F_h*,
 P_m^3=F_m G_m^-1 F_m*.

Under (I1) the full Grams are positive for small h, and expansion
of this formula plus the inverse identity gives
||P_h^3-P_m^3||_(L2→L2)≤C_m e_H,m. Consequently

 | ||(I-P_h^3)J_∞(Pg-B_h)||_2-d_m |
 ≤||(P_h^3-P_m^3)J_∞Pg||_2+||J_∞B_h||_2
 ≤C_m(e_H,m+h³).                                        (7.3)

The resonant actual coefficient c_h drops out EXACTLY from the first
norm because H_h c_h lies in the physical three-column range.
This is the useful residual factorization: a normalized coefficient
error is not charged to the infinite target tail. The background
and actual column movement are still retained in (7.3).

There is a direct finite-h measurement formula, requiring no limit:
let v=J_∞(Pg-B_h) and z=F_h*v. Then

 d_h²=||v||_2²-z*(F_h*F_h)^-1 z.                         (7.4)

It uses the full sphere integrals, linked fields and same physical
root. It is not a projected residual norm used in place of the full
error: the orthogonal projection supplies a lower bound on the full
error, while (R1) supplies its complete response bound. If a column
rank failed before the small-h regime, use the orthogonal projection
onto its actual range in (T3); the exact quotient argument below
still holds, though (7.3) requires the nondegenerate limit.

## 8. The exponential price is in the unresolved actual tail

Apply I-P_h^3 to the ordinary far field of (R1). Its entire Schur
term vanishes, with all three columns and all radiation cross terms
retained. The full complement satisfies

 ||(I-P_h^3)J_∞V_h[r]||_2≤C_m t²N(r).                   (8.1)

On the other hand (T1) gives
||(I-P_h^3)J_∞Z_h||_2=d_h. If
||Z_h-V_h[r]||_Y≤ε, orthogonal projection has norm one and
||J_∞(Z_h-V_h[r])||_2≤ε/sqrt(4π). The triangle inequality gives

 d_h≤ε/sqrt(4π)+C_m t²N(r),                              (8.2)

which proves (T5). By (7.3), at each fixed m there is a sufficiently
small positive h range with d_h≥d_m/2. For the stated ε range,
(T6) follows from t^-2=h^-6exp(2μ/h).

The argument for (8.1) does not use the area mean or the reality of
r. It therefore remains a necessary obstruction even for arbitrary
complex cap controls. It is not merely the A36 scalar flux failure
in another notation. Nor does it prove the lower bound is sharp or
that any such correction exists. It is compatible with a further
global compatibility obstruction making correction impossible.

There is an even more primitive version before invoking the seed's
normalized conormal size. For any specified nonvanishing actual cap
q_h and cap datum f=(i/4)r_h/conj(q_h), (3.2) and (4.1) give

 d_h≤ε/sqrt(4π)+C_m t||r_h/conj(q_h)||_H^(1/2).           (8.3)

This uses the actual field and the geometric complement estimate.
The transition from (8.3) to (8.2) is exactly the physical chart and
reciprocal-conormal bound in (I3)–(I4). Thus a failure of that seed
interface is exposed, rather than hidden in an alleged complete
inverse. No new aperture theorem is needed for the quotient estimate.

At a fixed m, taking h smaller improves the unknown cell modulus
eventually and stabilizes d_h near the NONZERO d_m, while the
complement transmission t² decays exponentially. This is a precise
obstruction to a uniformly bounded annular-profile correction at
that frozen design. It directly locates the cost in the portion of
the actual residual outside the complete physical resonant frame.

## 9. Same-m,h quantitative ledger and the first unpaid comparison

All constants below depend on the frozen finite design, k,d, the
fixed source and observation collars, and fixed derivative order.
None is silently uniform over m or over all derivative orders.

| Object at the same m,h | Obtained bound |
|---|---|
| Geometric parameter | t=h³exp(-μ/h) |
| Actual normalized cap conormal | t q_h=a_m z in Θ_h coordinates |
| Normalized chart and area derivatives | bounded C^s; error C_(m,s)ε_cap for each fixed s |
| Raw-q area derivative of order j | at most C_(m,j)(t/a_m)^(2+j) |
| Raw-q inverse physical chart derivative of order j≥1 | at most C_(m,j)(t/a_m)^j |
| Transported profile | H^(1/2) norm at most C_mN(r); all fixed C^s analogues |
| Actual boundary datum | at most C_m tN(r) in H^(1/2) |
| Leading balanced response | (i/4)H_mM_m^-1L_mr; norm at most C_mN(r), real rank four |
| Full response outside actual THREE columns | at most C_m t²N(r) in Y |
| Entire leading-response error | at most C_m(e_H,m+ε_cap+t²)N(r) in Y |
| Full target | Q_m+||H_m||e_c,m+e_H,m||c_h||+C_mh³ in Y |
| Actual target outside actual THREE columns | exact d_h in L² ordinary far field |
| Its limit and error | d_m>0; error at most C_m(e_H,m+h³) |
| Smallest route radius | at least c_m h/k |
| Rounding width | h²/(100k) |
| Full normal tubular radius | at least c_m h²/k |
| Fixed exterior gap and collar | δ and η, chosen before m,h |
| Protected physical chart scale | Rr_m, positive at fixed m |

The geometry entries are for the same rooted body. They follow from
the seed's finite separated routes, the smooth two-constraint corner
graphs at scale h², and a fixed O(h³) retuning supported away from
all junctions. In particular the local curvature bound O_m(kh^-2)
is supplemented by nonlocal separation O_m(h/k); curvature alone
would not prove a global tubular radius. The seed P §9 supplies that
complete local/nonlocal argument. This audit neither improves it to
an h-independent whole-wall radius nor treats it as an upper bound.
A fixed protected cap admits a fixed-m ambient support margin of
its own; this does not supply a nonlinear field-response radius.

To turn (7.3) into a numerical threshold one would need the actual
cell modulus at the selected h, through
e_H,m≤C_m(e_mass,m(h)+h). Merely knowing it tends to zero cannot
select h that also satisfies a separate cost margin. More precisely,
for ANY proposed profile allowance A_(m,h), the actual necessary
condition is (T7), with d_h given by (7.4). A sufficient claim would
additionally require a full target approximation/control estimate
and a nonlinear physical realization estimate; neither is inferred.

At fixed m, even proving e_mass,m=O(h^N) for some N would not erase
d_m. For improving m, Q_m→0 implies only the upper bound
d_m≤Q_m/sqrt(4π); it gives no useful joint comparison of d_m, the
cell error, t_h², design constants and geometric/nonlinear allowances.
Choosing m after h or optimizing both without these bounds would
change quantifiers. We do not do it.

The earlier N39/N40 weak-error propagation/interpolation mechanism
is not used. Here the actual finite source construction identifies
the remainder, and a direct operator factorization isolates its
exponential transfer price. This is a meaningful stronger diagnosis
of this frozen seed consumer, not an improved full inverse.

## 10. Stress tests, scope and stopping point

1. **Could 1/conj(q_h) alone make the cap exponentially useless?**
   No. Formula (R1) has t from the datum, t^-2 from the full Schur
   inverse and t from the exterior lift. The four-real-dimensional
   leading range is of order one for bounded profiles.
2. **Could resonance cancel all cost?** No at fixed m for this actual
   target. Its distance d_m from all three limiting columns is
   positive by its nonzero smooth housing trace, and (8.2) charges
   that component t^-2 in profile norm.
3. **Could a real mean-zero profile have only one complex moment?**
   No. The explicit angular modes 1 and 2 in §5 give two independent
   complex moments. Conversely no third complex moment survives:
   c_m*L_mr is exactly the true area mean.
4. **Could all unlisted profiles escape the estimate?** No. The full
   complementary bound (4.1) is an operator estimate in H^(1/2),
   and all leading errors are bounded by the full N(r). High angular
   or radial oscillations are charged in that norm.
5. **Could coefficient drift be mistaken for the infinite tail?**
   No. The projection uses the ACTUAL H_h and kills H_h c_h exactly.
   The remaining Pg-B_h and the column movement are explicit.
6. **Does d_m>0 prove a lower bound uniform in quadrature?** No.
   The exact upper bound by Q_m demonstrates why that inference is
   unavailable. The fixed-design and joint-design conclusions differ.
7. **Does the target already meet the balanced full-wall flux test?**
   Not established. Accepted 3079f11ab880c409 gives the actual off-root
   condition. No scalar outer correction or complete real shape
   correction is included here. The stronger tail estimate applies
   even without the real/mean restriction, but it does not solve
   the scalar condition.
8. **Could the same d_h be used after an outer correction?** Not
   without recalculation. For a genuine outgoing correction Z_h^corr,
   the exact analogue is ||(I-P_h^3)J_∞Z_h^corr||. A correction may
   alter that quantity. Positivity for uncorrected Z_h is not a
   theorem about that different target.

The assigned bounded failure is therefore precise: finite resonant
moments are paid, the actual remaining target tail has the necessary
cost (T5), and no same-design nonlinear budget is supplied. The
unverified seed interface remains explicit. There is no full inverse,
zero-wall iteration, exact pair, new gate, or automatic successor.
