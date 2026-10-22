started_at_utc: 2026-10-22T07:18:40.503269+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16279-f324-7361-9ec7-ab46df632fce
--------
user
Run_id: 20261022T071840Z_6cd647ce7bee. Statement: # Actual annular response and the unpaid target tail

execution_backend: PHAROS. Worker stage11n, continuation round41.
Status: **AUTHOR_UNVERIFIED; complete bounded source-specific audit.**
No native gate, accepted new fact, physical correction theorem or original
equal-FF4 pair is claimed. The seed GM a57548fcb044f7fd remains unverified.

## 1. Fixed physical objects and the precise seed interface

Fix the original k>0 and unit vector d before geometry, and retain
p(x)=exp(ik d·x) with coefficient one. In an orthonormal frame with
e3=d, set R0=32/k, a=8/k and

 B={(sqrt(x1²+x2²)-R0)²+x3²<a²},   x0=R0 e1.

Let W be the actual continuation of U_B across its complete analytic
wall. Fix the positive inward width used by the seed, choose
δ=min(ε_B/4,1/(2k)), b=a-δ, and set

 C={(sqrt(x1²+x2²)-R0)²+x3²<b²}.

Thus W is defined on all G_C=R³\closure(C). Write V=U_C,
g=W|∂C, and P=P_C for the complete outgoing Dirichlet Poisson map
of C with physical-area kernel P_y. Exactly W=V+Pg.
Use the same complete real collar K={dist(x,∂B)≤δ/4}, fixed complex
width η, and norm

 ||v||_Y=max(||v||_H∞(O_η),4π||v^∞||_C0(S²)),
 O_η={z∈C³:dist(z,K)<η}.

Here v^∞ is the ordinary outgoing far field; its FF4 coefficient is
4πv^∞. Put J_∞v=v^∞ in L²(S²,dω). Then
||J_∞v||_2≤||v||_Y/sqrt(4π). All far fields are complete and complex.

Freeze ONE finite design m from the seed: its distinct outer points
y_p∈∂C, real rows R_p∈R³, disjoint routes, lengths ℓ_p, β_p,
protected patches, and six retuning controls. It has the reference
cavity K0=B_R(x0), R=z1/k, where z1 is the first positive zero of j1.
Let φ_j=N j1(kr) sqrt(3/(4π))ω_j be its real L²-orthonormal degree-one
Dirichlet modes, and let q0=Nk j1'(z1)<0.

For 0<h<h_m the ACTUAL material D_h is precisely the seed's smoothed
drilled toroidal housing, with dimensionless route radii
ℓ_p h(1+β_p h), rounding width h²/100, and the same real root u_h.
The deformation T_(u_h) is identity near every route, ∂C and the two
protected polar caps. The material, complete boundary and own exterior
are connected. No new route, chamber, mode, illumination or root is used.

Put t=t_h=h³exp(-μ/h), where μ² is the disk ground eigenvalue.
In reference coordinates define moments ℓ_j(v)=∫_K0 φ_jv. The
zero-material space V_h and its full moment-zero subspace W_h use one
outer truncation sphere and its complete outgoing DtN. Let w_(h,j)
be the full moment-normalized outgoing lifts, and S_h their symmetric
Schur matrix. Superscript phys denotes composition with T_(u_h)^-1.
For the actual original-plane solution write

 U_Dh=w_h^phys α_h+v_h^phys,       c_h=tα_h,
 H_h=t^-1 w_h^phys|G_C,           B_h=v_h^phys|G_C-V,
 M_h=t^-2 S_h=A_m-ik F_h*F_h,     F_h=J_∞H_h.

All three moments, every complementary mode, the actual incident load
and all radiation cross terms remain. In particular
M_h c_h=b_h/t, with (b_h)_j=4π(w_(h,j)^phys)^∞(-d).

The limiting finite columns and matrix named in this audit are

 H_m z=Σ_p P_(y_p)(R_p·z),  F_m=J_∞H_m,
 G_m=F_m*F_m>0,            M_m=A_m-ikG_m,
 c_m=ρ_m(1,i,0),           1/2<ρ_m<3/2.

This audit DOES NOT promote the seed's new transfer theorem to a native
fact. For its asymptotic statements it explicitly exposes the following
same-root seed interfaces, with the exact norm and error functions used
there:

 ||H_h-H_m||_(C³→Y)≤e_H,m(h)→0,
 ||c_h-c_m||≤e_c,m(h)→0,
 ||B_h||_Y≤C_m h³,                                       (I1)
 e_H,m=√3[K_Y,0 e_mass,m+K_Y,1 d_ap,h M_TV,m],
 d_ap,h≤C_m h,    e_mass,m(h)→0.                          (I2)

On protected cavity caps the same proof's local homogeneous PDE gives,
for each FIXED integer s≥0,

 ||t q_h∘Ψ_±-a_m(s1+i s2)||_C^(s+1)≤C_(m,s)ε_cap(h),
 ε_cap=h^(3/2)+e_c,m(h)+t,                                (I3)
 a_m=-q0ρ_m sqrt(3/(4π))>0,
 Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤r_m.

Here q_h=∂_(ν_Dh)U_Dh is the ACTUAL conormal. The normal points from
material into fluid, and equals -ω on the cavity wall. Constants in
(I3) may depend on s; no analytic/Gevrey bound in s is asserted.
These interfaces are explicitly conditional pending the seed's own
whole check. The exact decomposition below does not require (I1).
The full complementary estimate is reconstructed in P, not inferred
by dividing an absolute error by t. The concrete target-tail input is
an exact far-field projection defined below, not an unspecified inverse.

## 2. Actual phase chart, density transport and full profile norm

Use the plus cap; the minus cap changes only a sign in the third
leading moment. Take a fixed closed subannulus inside
5r_m/8<|z|<7r_m/8 and allow real smooth profiles r supported there.
Set J0(z)=R²/sqrt(1-|z|²), and require ∫r(z)J0(z)dz=0.
The profile norm is N(r)=||r||_(H^(1/2)(R²)), with zero extension.
All charts and supports below stay a fixed positive distance from
their endpoints and from every mouth and control support.

Define the exact normalized phase map
f_h(s)=t q_h(Ψ_+(s))/a_m, identifying C with R². For small h it is
invertible on a neighborhood of this annulus. Let s_h=f_h^-1,
Θ_h=Ψ_+∘s_h and let J_h be its physical area density:

 J_h(z)=R² det(Ds_h(z))/sqrt(1-|s_h(z)|²)>0.

Transport the REAL profile with its full density:

 r_h(Θ_h(z))=r(z)J0(z)/J_h(z),
 ∫_(∂D_h)r_h dS=0,       q_h(Θ_h(z))=(a_m/t)z.            (I4)

Extend r_h by zero. The actual outgoing response being audited is

 V_h[r]=(i/4)E_Dh^+[r_h/conj(q_h)].                       (I5)

For every fixed integer s, Θ_h,J_h and their inverses have bounded
C^s norms and converge to their spherical limits with error
C_(m,s)ε_cap. The physical profile transport is bounded in H^(1/2)
and C^s, uniformly at this fixed m. Its boundary datum has norm
≤C_m t N(r) in H^(1/2)(∂D_h), and ≤C_(m,s)t||r||_C^s.
In the UNNORMALIZED q coordinates u+iv=q_h, physical area has density
(t/a_m)²J_h((t/a_m)(u,v)); its derivative of order j is bounded by
C_(m,j)(t/a_m)^(2+j). The corresponding inverse physical chart is
Θ_h((t/a_m)(u,v)); its derivatives of order j≥1 are bounded by
C_(m,j)(t/a_m)^j. No unscaled chart or flat-area convention is used.

## 3. Full Schur response and leading range

Put κ_(h,j)=∂_(ν_Dh)w_(h,j)^phys on the cap and define the exact
complex moment functional on real profiles by

 (L_h r)_j=∫ [κ_(h,j)(Θ_h(z))/(a_m conj(z))]r(z)J0(z)dz.

Then the ENTIRE observer response has the exact decomposition

 V_h[r]|G_C=(i/4)H_h M_h^-1 L_h r+R_h[r],
 ||R_h[r]||_Y≤C_m t² N(r).                               (R1)

The same estimate holds for all smooth profiles in the specified
space, including profiles depending on h with unbounded norm. The
bound is homogeneous in their full H^(1/2) norm; it is not a statement
about finitely many Fourier coefficients only.

Let z=ρ exp(iθ), ω_+(z)=(Re z,Im z,sqrt(1-|z|²)). Define

 L_m r=ρ_m^-1∫[ω_+(z)/conj(z)]r(z)J0(z)dz,
 A2(r)=∫r e^(2iθ)J0 dz,
 A1(r)=∫r [sqrt(1-ρ²)/ρ]e^(iθ)J0 dz.

The real mean-zero condition gives exactly

 L_m r=(A2/(2ρ_m),-i A2/(2ρ_m),A1/ρ_m),
 ran_R L_m={l∈C³:c_m*l=0}.                               (R2)

Both complex moments A1,A2 vary independently. Thus the leading full
observer range is the complex TWO-dimensional (real FOUR-dimensional)
space

 F_m^bal=H_m M_m^-1{l:c_m*l=0}.                           (R3)

In particular all three physical columns and the full 3×3 inverse
occur, even though this leading balanced image has real dimension four.
There is a finite fixed-m right inverse into smooth real profiles for
this leading frame. A unit leading response costs at most C_m in N.
It is not an inverse for the whole observer target.

The complete leading approximation, in the actual Y norm, obeys

 ||V_h[r]-(i/4)H_m M_m^-1L_m r||_Y
 ≤C_m[e_H,m+ε_cap+t²]N(r).                               (R4)

It uses (I1)–(I3); no rate is invented for e_mass,m. Equation (R1)
is stronger for the part outside the ACTUAL three-column frame than
the total leading-frame error (R4).

## 4. The actual target, its finite part and its nonzero remaining tail

The target is Z_h=W-U_Dh on G_C, outgoing. Put

 Δ_m=Pg-H_m c_m,              ||Δ_m||_Y=Q_m,
 D_h^col=H_h-H_m.

Its exact full decomposition is

 Z_h=Δ_m+H_m(c_m-c_h)-D_h^col c_h-B_h.                    (T1)

Let Π_m^bal be the bounded projection onto (R3) obtained by orthogonal
projection of the COMPLETE ordinary far field onto the corresponding
two columns and lifting by those same columns. Then

 Z_h^bal=Π_m^bal Z_h,
 Z_h^rem=(I-Π_m^bal)Δ_m
   +(I-Π_m^bal)H_m(c_m-c_h)
   -(I-Π_m^bal)(D_h^col c_h+B_h).                         (T2)

All terms are actual target, quadrature/passive, receiver or original
background errors. The finite coefficient term belongs to the frame
precisely when c_m*M_m(c_m-c_h)=0; no such condition is assumed.
Its complementary coefficient can be displayed using
n_m=M_m^-1c_m/(c_m*c_m): for any d∈C³,
d-[c_m*M_m d]n_m is in M_m^-1(c_m^⊥).
Equations (T1)–(T2) identify the target's frame components without
substituting an arbitrary outgoing test field.

There is a sharper unavoidable part outside even ALL THREE columns.
Let P_h^3 be the orthogonal projection in L²(S²) onto ran F_h, and
P_m^3 the projection onto ran F_m. Define the exactly checkable scalar

 d_h=||(I-P_h^3)J_∞(Pg-B_h)||_2,
 d_m=||(I-P_m^3)J_∞Pg||_2.                               (T3)

These are distances of the ACTUAL target's far field to the entire
physical lift span: (I-P_h^3)J_∞Z_h=(I-P_h^3)J_∞(Pg-B_h).
For this finite design,

 d_m>0,   d_m≤Q_m/sqrt(4π),
 |d_h-d_m|≤C_m(e_H,m+h³),   d_h→d_m.                     (T4)

The strict positivity uses the actual smooth nonzero g and the finite
point-Poisson construction H_m. Every H_m column has zero boundary
trace on ∂C away from the finitely many y_p. Equality Pg=H_m z would
force smooth g=0 off that finite set and hence everywhere. The full
layer's nonresonance and the original unit plane exclude g≡0.
Rellich and unique continuation make the same argument valid from
far-field equality. No arbitrary analytic target is used.

For every profile r and every ε≥0 with
||Z_h-V_h[r]||_Y≤ε, (R1) gives the NECESSARY inequality

 C_m t² N(r)≥d_h-ε/sqrt(4π).                             (T5)

Consequently, at this fixed m, all sufficiently small h with
ε≤sqrt(4π)d_m/4 require

 N(r)≥[d_m/(4C_m)]h^-6 exp(2μ/h).                        (T6)

This is a lower cost for the actual source-specific remaining tail,
not a claim that it is attainable. It remains valid if the profile
is complex or the mean constraint is dropped. Keeping the mean-zero
real constraint can only restrict available corrections further.

## 5. Same-parameter limits and the bounded failure

The geometric ledger is the seed's same finite-m, positive-h ledger:
channel radius ≥c_m h/k, rounding width h²/(100k), full normal tubular
radius ≥c_m h²/k, outer gap ≥δ, protected physical chart radius Rr_m.
A common conservative whole-wall displacement allowance is a fixed
small multiple of min(c_m h²/k,δ,Rr_m). Pure cap-supported ambient
deformations also have fixed-m local geometric margins, but neither
margin is a nonlinear response radius. No proportionality between
profile norm N(r) and an admissible physical deformation is assumed.

The resonant cancellation pays finite moments. The actual infinite
target tail (T3) is transmitted only through the suppressed complement
in (R1). At fixed finite design its required profile cost diverges
exponentially as h→0. This rules out an h-uniform bounded-profile
consumer for this particular uncorrected target and this annular
channel; it does not rule out an original pair or a different repair.

Across varying m and h, a necessary budget for a separately supplied
profile allowance A_(m,h) and desired residual ε_(m,h) is

 d_h≤ε_(m,h)/sqrt(4π)+C_m t_h² A_(m,h).                   (T7)

No such comparison is supplied. The missing quantitative inputs are
the ACTUAL d_h (or a sharp source-specific estimate for it), the
cell/receiver error at the selected h, their dependence on m, and any
nonlinear physical allowance A_(m,h). Merely e_mass,m→0 or Q_m→0
does not decide (T7). Even a faster cell rate alone does not remove
the positive fixed-m quadrature tail d_m.

This differs from the parked weak-norm propagation certificate:
(T5) is a direct same-body quotient estimate for the original target,
obtained from the exact Schur/complement factorization; it uses no
three-ball chain or arbitrary inverse-test target. It proves a real
fixed-design obstruction while leaving joint design selection open.
No outer scalar correction is included. For any such genuine corrected
outgoing target its own projection in (T3) would have to be recomputed;
positivity here cannot be silently transferred to it. The exact A36
flux condition, accepted fact 3079f11ab880c409, remains an additional
condition and is not solved by this cost audit.
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, inspect its cited facts, and write the verdict to the specified JSON file.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g glossary.json -g '710f3a7e2925744b.md' -g 'edce6d1507222d53.md' -g '3079f11ab880c409.md' -g 'a57548fcb044f7fd.md' . ../fact_graph ../expert_guidance .agents /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../fact_graph/facts/edce6d1507222d53.md
../fact_graph/facts/3079f11ab880c409.md
../fact_graph/facts/710f3a7e2925744b.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../fact_graph/facts/710f3a7e2925744b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

## C. An independently paid non-spherical observation family

Fix one finite-h body from B. Choose a sphere S_ℛ sufficiently large that
|s_D|≤1/2 there. Set T0=U_D|S_ℛ and M0=∫S_ℛ|T0|²>0.
For all sufficiently small nonzero real δ, the full radial surfaces
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²},
with bounded materials Eδ={rω:ω∈S², 0≤r<ℛ+δ[(d·ω)²-1/3]},
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
d∈S², radius a0>0 and center c0∈R³ there are σ*>0 and η*>0
such that the material
{c0+rω:ω∈S², 0≤r<a0+F(ω)}
has singleton full same-p CB fiber among all legal competitors whenever
F is real on S², holomorphic on an open neighborhood in
Q={ω∈C³:ω·ω=1} of the closure of
Q_(σ*)={ω∈Q:|Im ω|<σ*},
and sup_(closure Q_(σ*))|F|<η*. The complex dot product here is bilinear;
vector absolute values use the Hermitian norm. Singleton fiber means
that equality of all complex FF4 values for the fixed coefficient-one
p forces equality of the two materials. We use a0=ℛ,c0=0.
This is a strong analytic norm, not the C∞ shape topology.

The polynomial Fδ(ω)=δ[(d·ω)²-1/3] is entire on that complex quadric and
satisfies sup|Fδ|≤|δ|(4/3+2σ*²). Hence δ in C can additionally be chosen
to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
no distinct legal D compactly contained in Eδ with U_D|Σδ=0: exterior
uniqueness would imply the same full complex FF4 data and the accepted
fact would force D=Eδ. The competitor need not resemble a sphere.

More generally, a proposed convergent descent with legal limit bodies,
positive limiting separation, continuous convergence of the actual
fields at the limiting wall, residual tending to zero, and observation
limit in that covered strong analytic family is impossible. An arbitrary
smooth observation variation need not remain in the strong analytic
family. No claim is made about endpoints outside the accepted range.

On R² with real coordinates (x,y), the separate local diagnostic
functions g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) have
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

## proof
# Complete physical source and descent proof

Execution backend PHAROS. Worker stage11n, 2026-10-22.
One whole gate candidate. The statement is S.md.
The complete independent reconstruction of stage11a is carried internally
in Sections 1–10 below; its immutable original and the b18 original are
preserved separately. Statement-level norms and definitions are those
explicitly specified in this packet's S.md.
Every new assertion below is internal to this one candidate. The n27/n29
and b17/b18 manuscripts are provenance and objects audited, never accepted
predecessors. The native accepted inputs actually used are
2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
c9b870abbc056ca4 for the endpoint boundary only.

## 1. Fixed outgoing problems, notation, and the scalar cavity complement

We use bilinear forms without conjugation when defining the Schur scalar.
When deriving energy estimates we insert a conjugated test. All matrix
norms that might appear are operator norms; the constructed Schur object
is a scalar, so the rejected multidimensional Frobenius estimate is not
used.

For a sphere of radius Rcut the complete outgoing multiplier in degree l is
λ_l=k(h_l^(1))'(kRcut)/h_l^(1)(kRcut).
The j_l,y_l Wronskian gives nonzero denominators and
Im λ_l=1/(k Rcut² |h_l^(1)(kRcut)|²)>0.
The finite outgoing formula
h_l^(1)(z)=(-i)^(l+1)e^(iz)z^(-1)
 Σ_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j
follows by inserting the finite inverse-power ansatz in the radial ODE.
Its large-l expansion at fixed z, with fixed z derivatives, gives
λ_l=-(l+1)/Rcut+O((l+1)^(-1)).
One can obtain the uniform remainder by factoring the highest inverse
power: the remaining finite sum has coefficients (-iz)^m/m! times
Π_(a=0)^(m-1) 2(l-a)/(2l-a), which approach those of exp(-iz), with
O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
derivative estimates. The reciprocal outgoing denominators have
factorial decay.

Consequently the outgoing-minus-Laplace DtN is compact
H^(1/2)→H^(-1/2). On ambient H¹(B_Rcut),
Q(u)=∫|∇u|²-〈Λ_Lap u,conjugate(u)〉
controls ||u||_(H¹)²: otherwise a normalized sequence has vanishing
gradient and outer trace, and compact L² convergence makes its limit a
constant with zero trace, a contradiction. Mass and the outgoing
DtN correction are compact forms. Restrictions to closed zero-material
subspaces are therefore Fredholm of index zero. The imaginary energy
identity of a homogeneous outgoing zero-wall field sets every exterior
spherical coefficient to zero. Constant-coefficient unique continuation
then makes the field zero on its connected own fluid. This supplies the
fixed full outgoing inverse at every real k, including possible interior
Dirichlet eigenvalues. It also supplies full, untruncated far-field maps.

For the smoothed one-port material, mδ≤min and |mδ-min|≤δ follow from
concavity and the zero mean of the smoothing variables. Its partial
derivatives are nonnegative, sum to one, and involve only coordinates
within 2δ of the minimum. At separated minima the affine averaging leaves
the minimum unchanged. The cutoff part of Gtube prevents an opening at
the negative pole. In its transition zone the transverse squared distance
in the shell is bounded below independently of h, so it cannot be active.
Only one spherical constraint and the cylindrical constraint can be
simultaneously active. At each of their edges the spherical gradient has
a uniformly nonzero axial component and the cylindrical gradient is
transverse. No positive convex combination can vanish. Thus the complete
rounded zero level is a compact smooth embedded one-sided boundary.

For completeness, the unrounded shell is the product of an interval
with a sphere minus one disk. Angular radial changes in a fixed cap chart
make the cap independent of shell radius. This surface-with-boundary is
a disk. In a two-constraint corner chart the two constraint values are
coordinates. Translation along (1,1) increases both the minimum and its
smoothed version at unit speed. Their zero graphs differ by at most δ;
interpolating the translation to the identity outside the corner collar
is a homeomorphism carrying one material to the other. Thus the rounded
material is connected and its boundary double has genus zero. The cavity,
positive cylindrical passage, and infinite exterior remain connected;
rounding enlarges the fluid by these same attached corner collars.

For |s| small, ||DTs-I||<1/2 and the equation x=y-(Ts(x)-x) is a contraction.
This proves global invertibility of the ambient map, with a smooth inverse.
It moves both the inner wall and its junction coherently and is identity
near S_L. All legality statements therefore hold at each positive h.

The function φ in S.md has L² norm one, is positive in B_R, and solves
-Δφ=k²φ with zero boundary. Its value at zero is its smooth limit
k/sqrt(2πR). The identity
∫B_R(|∇u|²-k²|u|²)=∫B_R φ²|∇(u/φ)|²
for compactly supported smooth u establishes the lower spectral bound by
density. Equality has one-dimensional kernel: applying the identity to
interior cutoffs of a zero-energy minimizer, or equivalently testing its
weak equation against φ times cutoffs of u/φ, gives ∇(u/φ)=0 in every
interior compact set. Connectedness gives a multiple of φ. Compact
H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.

At h=0 the ambient zero-material space is the direct sum of H¹_0(B_R)
and the exterior-of-B_L zero-trace space up to S_Rcut. It is contained in
V_h because the rounded material lies inside the closed shell. Every
H¹-bounded sequence in V_h has a weak limit zero throughout the shell:
compact sets away from the single axis are eventually material, and the
axis has measure zero. Ambient H¹ membership enforces the zero traces
on both limiting spheres. Moment-zero sequences have moment-zero limits.

The restriction of B_0 to W_0 is injective. The cavity block has had its
entire one-dimensional kernel removed; a restricted null vector also pairs
to zero with φ by its eigenfunction identity, so it is a full kernel
vector and vanishes. The exterior block vanishes by outgoing uniqueness.
Fredholm index zero gives an inverse. If the W_h inverse norms were
unbounded, take unit approximate null vectors, pass to the just-described
weak limit, and test against every fixed W_0 vector. The limit is zero.
Testing the approximate equation against the conjugated vector then
contradicts coercivity of Q, since its compact mass and boundary terms
converge to zero. This proves a uniform complementary inverse.
A fixed small complex s ball follows by a form-norm Neumann series.
Only the single complete ground-state direction was removed.

## 2. Exact Schur tuning and the same original load

At s=0, B_0(φ,t)=∫S_R q* t for t in V_h. The trace is supported in an
O(h²)-area cap including its rounded rim. The fixed-sphere trace estimate
H¹→H^(1/2)→L⁴ yields
|B_0(φ,t)|≤C h^(3/2)||t||_(H¹).
The full complementary inverse therefore gives
||w_0-φ||_(H¹)≤C h^(3/2).
Since ℓ(w_0)=1 and B_0(w_0,W_h)=0,
Z_h(0)=B_0(w_0,φ)=B_0(φ,w_0-φ)=O(h³).

Differentiating the fixed-space lift equation is legitimate on the
complex s ball. Both lift derivatives have zero moment, giving the exact
formula Z_h'(s)=B_s'(w_s,w_s). Second derivatives are uniformly bounded.
At zero, replacement of both lifts by φ costs O(h^(3/2)).
For the real radial velocity V_s(x)=Rχ(|x|)x/|x|, expand the derivative
of J_s and A_s. For two Helmholtz fields u,v its volume integrand is the
divergence of
V_s(∇u·∇v-k²uv)-(V_s·∇u)∇v-(V_s·∇v)∇u.
At a zero-Dirichlet cavity wall the flux is
-(V_s·n)∂n u∂n v. Hence
Z_h'(0)=-R q*² |S_R|+O(h^(3/2))=-2k²+O(h^(3/2)).
In particular the real derivative stays away from zero.

Write Re Z_h(s)=Re Z_h(0)+L_h s+R_h(s), with L_h→-2k²,
|R_h(s)|≤Cs² and |R_h'(s)|≤C|s|. For fixed ε, Aε is finite and
t_h² Aε=o(h³). The map
s↦L_h^(-1)(t_h²Aε-Re Z_h(0)-R_h(s))
is invariant and contracting on |s|≤Cε h³ for small h. It gives the exact
real root s_h=O(h³). The derivative remains nonzero on a small fixed
s interval, giving uniqueness there. No second eigenvalue constraint
has been imposed.

Let L_p(t)=〈(∂r-Λ_(S_Rcut))p,t〉 be the actual unit-plane load.
Let v_h in W_h solve B_s(v_h,t)=L_p(t) for all t in W_h.
The physical total field has exactly the decomposition
U_h=α_h w_s^phys+v_h^phys, Z_h α_h=L_p(w_s)=b_h.
Every test t in V_h decomposes as ℓ(t)w_s plus a vector in W_h, so
B_s(w_s,t)=Z_hℓ(t).
After the real change of variables this is the full volume source
-L_k w_s^phys=Z_h (φ/J_s)∘Ts^(-1), supported in Ts(B_R).
The lift is not a homogeneous exterior field throughout the cavity.

Outside all forcing and the material, the lift is outgoing. The
bilinear Wronskian of this lift and p on S_Rcut equals its FF4 far field
at -d, namely 4π f_h(-d), where f_h is its ordinary far field. Therefore
b_h=4π f_h(-d).
Testing the preceding moment identity against conjugate(w_s) uses
ℓ(conjugate(w_s))=1 and yields
Im Z_h=-k∫S²|f_h|².
This is the whole radiation Gram; the coefficient is k in ordinary
normalization, or k/(16π²) in FF4. Thus
Z_h=Re Z_h-ik G_h, G_h=||f_h||_2².
If Z_h vanished, the lift would be homogeneous outgoing on the full
connected fluid with zero wall and unit moment, contradicting uniqueness.

The filled-ball total field V, zero extended inside B_L, is a member of
W_0⊂W_h. Its complementary residual is the outer-cap functional
∫S_L g0 t, because Ts is identity there. Consequently
||v_h^phys-V||_(H¹(B_Rcut))≤C h^(3/2)
and its S_L trace has L¹ norm ≤Ch³. These are absolute estimates on
the complementary field, whose coefficient in U_h is one.

## 3. Relative transmission, all modes, and tuning stability

This section pays the estimate needed before multiplication by α_h.
Use dimensionless z=kx and fix Mcut>4. Cut the exact reference cylinder
at axial distances Mcut h from the two poles. The between-cut length is
l_h=1-2Mcut h. The receiver consists of the terminal stub, the entire rounded
outer junction, and the complete exterior up to S_Rcut. Ts is identity
on the receiver.

For every homogeneous outgoing receiver solution u with arbitrary
admissible disk trace and zero material trace, its sesquilinear form
obeys Re a_out(u,u)≥c||u||_(H¹(receiver))², for small h.
Here is the compactness proof. Reflect through the cut into a cylindrical
strip of length h and cut the extension off in the next strip.
The side Dirichlet condition gives
h^(-2)∫strip|u|²≤C∫strip|∇u|²,
so the extension has a uniform ambient H¹ and gradient bound. The
ambient gradient-plus-outer-trace inequality from §1 controls its norm.
If the receiver estimate failed, normalize a sequence to receiver H¹
norm one. Its extension has a weak limit supported outside B_L with
zero trace on S_L. Away from the limiting mouth point it solves the
homogeneous exterior equation with the full outgoing truncation.
A cutoff deleting a radius-r ball around the point has squared gradient
integral O(r); apply it first to smooth tests, then use density. Thus
the limiting weak equation holds through that point. Outgoing uniqueness
sets the limit to zero. The compact mass and DtN corrections vanish,
contradicting the positive reference energy. This proof estimates actual
receiving solutions, and includes all radiation modes.

For complex |s|≤c0h² the fixed-space lift is holomorphic and
||w_s-φ||_(H¹)≤C(h^(3/2)+|s|)≤Ch^(3/2).
Near an inlet cut, φ=0. Rescale space by h and values by h^(-1).
Transverse Poincare bounds the complete scaled H¹ norm. The pulled-back
coefficients differ from identity by O(h²), and their scaled fixed
derivatives are bounded. Interior and zero-side-wall elliptic estimates
on a smaller strip give an H² bound. Rescaling the trace product gives
|∫cut(A_s∇w_s·ν)conjugate(w_s)|≤C_(Mcut) h³.
No fundamental-mode assumption is made at the inlet.

Take β_h=μ/h-C_* with C_* fixed and sufficiently large. Multiply by the
real weight exp(β_h t) on the cylinder, starting at the inlet, and its
terminal constant exp(β_h l_h) on the entire receiver. Test the
homogeneous equation there with the weight squared times conjugate(w_s).
Every internal conormal term cancels. With u equal to weight times w_s,
the identity-coefficient tube integrand is
|∇u|²-(1+β_h²)|u|².
For complex coefficients the real-part error is at most
Ch²(|∇u|²+(1+β_h²)|u|²).
The first complete transverse Dirichlet eigenvalue gives
(1-Ch²)μ²/h²-(1+Ch²)(1+β_h²)≥c/h.
The remaining axial energy has a positive coefficient. The receiver
contributes at least c exp(2β_h l_h)||w_s||²_(H¹(receiver)).
The inlet flux bounds the right-hand side. Hence, uniformly on this
complex ball,
||w_s||_(H¹(receiver))≤C_(Mcut) h^(3/2)exp(-μ/h),
||Tr_(S_L)w_s||_(L¹)≤C_(Mcut) h³exp(-μ/h)=C_(Mcut) t_h.                 (3.1)
The L¹ bound follows by the receiver extension and the fixed-sphere L⁴
trace inequality. The finite exp(2Mcut μ+C_*) loss is included in C_(Mcut);
there is no exp(δ/h) loss. Every rounded outer piece is inside the
receiver, not discarded from this estimate.

We next identify the nonzero mass at s=0. The positive form D0+Λhalf
on the full energy trace space X is coercive. Its two harmonic extension
energies also show the functionals 1 and ψ_1 are continuous on X.
Their solutions f_in and f_out from S.md therefore exist uniquely.
For the entrance cell (lower half-space joined to the positive tube),
take unit background -t in the lower half-space. The derivative matching
equation for its trace is
-1+Λhalf f_in=-D0 f_in.
The correction is nonnegative: its negative part is an admissible energy
test and would have zero energy. The nonzero forcing and the harmonic
maximum principle make it positive on an interior disk. Thus A_in>0.
For the exit cell (upper half-space joined to the negative tube), prescribe
the growing tube component exp(-μt)ψ_1. The derivative matching equation
is D0 f_out-2μψ_1=-Λhalf f_out. Symmetry gives
∫Dunit f_out=2μ〈f_in,ψ_1〉=2μ A_in.                           (3.2)

The correction w_0-φ, extended through the material by zero and cut off
beyond the fixed outer sphere with a bounded extension, has squared
gradient norm O(h³). Blowing up the inner pole by h and dividing values
by h makes this a bounded D^(1,2)(R³) family with a uniform L⁶ bound.
The boundary spheres become planes, the relative rounding width is
O(h), and the mass coefficient in the scaled equation is h².
The volume source Z_h φ has vanishing scaled local size. The background
φ/h tends to (q*/k)min(t,0). Compact interior tests identify each weak
limit as the entrance problem with this linear part and a finite-energy
correction. The limiting cell is Lipschitz, and zero-extension membership
preserves its zero-wall energy condition; tests compactly inside it and
density suffice, without a uniform estimate at a shrinking rim.
A zero-wall finite-energy harmonic difference is zero by cutoff energy
testing. Thus every subsequence has the same entrance limit.
On a fixed positive tube slice, compact trace convergence and local
elliptic estimates identify the first decaying coefficient, measured
from the inner pole, divided by h as -(q*/k)A_in.

To transport this coefficient, use the complete disk expansion on the
exact cylinder at s=0. For every j,
κ_j=(λ_j/h²-1)^(1/2),
u_j(t)=A_(j,h)exp(-κ_j t)+C_(j,h)exp(κ_j(t-1)).
The endpoint equations are invertible; equivalently their DtN block is
κ_j[[coth(κ_j l_h),-csch(κ_j l_h)],
    [-csch(κ_j l_h),coth(κ_j l_h)]].
These blocks act on the whole energy-weighted trace sequence space.
The inlet bound and (3.1) bound both endpoint sequences. Solving the
two equations shows that the reflected term at the inlet carries a
round-trip exponential and is o(h). Thus the entrance calculation
indeed determines A_(1,h)/h, not merely the sum of incoming and reflected
fundamental coefficients.

For all j≥2 simultaneously, the off-diagonal block after removing the
natural energy weights and dividing by the first exponential is bounded
by C h^(-N)exp[-(sqrt(λ_2)-μ)(1-2Mcut h)/h] for some finite N.
This follows from csch(x)≤Cexp(-x) for x≥1; the remaining supremum of
polynomial κ_j factors times exp[-(κ_j-κ_2)l_h] is bounded for small h.
It is an operator estimate on the entire tail. Reflected exit modes
remain in the complete exit problem. Also κ_1=μ/h+O(h), so
exp(-κ_1)/exp(-μ/h)→1.

Divide the receiver field by h exp(-μ/h), blow up the outer pole by h,
and use (3.1). Its extensions have bounded Dirichlet energy on the
receiving half-space and each fixed tube segment. The far cutoff escapes
to infinity in scaled coordinates. The limiting equation is harmonic,
with zero wall, finite-energy half-space part, and growing tube
component -(q*/k)A_in exp(-μt)ψ_1. All other incoming modes have vanished
by the operator estimate. On a fixed negative slice the remaining
complete trace is in X; its decaying modal extension has finite energy
toward negative infinity. Subtraction of the specified growing term
therefore leaves precisely the finite-energy correction class.
Cutoff energy testing again makes the exit limit unique. It is
-(q*/k)A_in times the full exit-cell solution.

Bounded local H¹ extensions give compact L² trace convergence on each
fixed scaled disk. The actual sphere is a C¹-small graph there. The
part of the rounded cap outside the limiting disk has vanishing scaled
area and a bounded L⁴ trace, so it contributes vanishing L¹ mass.
Restoring physical area h²/k² gives, by (3.2),
t_h^(-1)∫S_L Tr w_0 dS→-(q*/k³)A_in∫f_out=m>0.              (3.3)

The S_L trace is a Banach-valued holomorphic map on |s|≤c0h², bounded in
L¹ by Ct_h. Cauchy's formula gives ||∂s Tr w_s||_1≤Ct_h/h² on the
half-sized ball. The same real root from §2 has |s_h|=O(h³), hence
||Tr w_(s_h)-Tr w_0||_1≤C h t_h.                            (3.4)
Both the mass limit and the total-variation bound survive at that exact
root. This relative bound is the essential interface; a polynomial
absolute error would fail after multiplying by α_h.


## 4. Complete physical coefficients and actual wall convergence

For the filled ball, the full Poisson kernel and its ordinary far field,
in a real orthonormal harmonic basis on the unit sphere, are
P_(Lξ)(rω)=L^(-2)Σ_(l,m) h_l^(1)(kr)/h_l^(1)(kL) Y_lm(ω)Y_lm(ξ),
P_(Lξ)^∞(θ)=(kL²)^(-1)Σ_(l,m) (-i)^(l+1)/h_l^(1)(kL)
                                       Y_lm(θ)Y_lm(ξ).
The first series is smooth with all fixed derivatives on separated
exterior collars; the second converges factorially with all derivatives.
There is no finite angular truncation. Exterior uniqueness gives the
exact Poisson representation for every actual S_L trace.

The trace of the lift is supported in a cap of diameter O(h/k).
Equations (3.1), (3.3), and (3.4), followed by this complete kernel, imply
t_h^(-1)w_h^phys→mP_y on separated collars,
t_h^(-1)f_h→mP_y^∞ in every fixed C^j(S²),
t_h^(-2)G_h→m²J.
A zero J would give zero far field for P_y and hence zero field by its
full outgoing expansion and continuation, contradicting its boundary
distribution δ_y. Thus J>0.

The reciprocity constant can be checked without another physical input.
For the outgoing Dirichlet Green function of B_L, its far field in x is
(4π)^(-1) times the total field in y for the plane exp(-ikθ·y).
Differentiation in the material normal at y gives
4πP_y^∞(-d)=g0(y)=B.
This is a kernel identity, not an extra measured illumination. It follows
also by the full exterior Green representation and its bilinear symmetry.
It is consistent with the FF4 Green/source convention in accepted
fact_id edce6d1507222d53, part 1.

At the exact tuning root the finite scalar equation becomes
(Aε-ik t_h^(-2)G_h)(t_hα_h)=t_h^(-1)b_h.
Its limit is nonzero in the denominator because J>0. Hence
t_hα_h→c=(Aε-ikm²J)^(-1)mB,
mc=B/(aε-ikJ)=zε.
The background, column, load, and Gram are therefore linked as
H=mP_y, b=mB, G=m²J. The incident coefficient stayed one.
In the scalar case the elementary inverse bound is
|(A-ikG)^(-1)|≤1/(kG); no multidimensional Frobenius inequality enters.

Let μ_h be the actual trace U_h|S_L times physical surface measure,
extended by zero off the aperture. It satisfies
sup_h ||μ_h||_TV<∞, μ_h(S_L)→zε,
because |α_h|=O(t_h^(-1)), the lift trace has L¹ size O(t_h),
and the complementary trace has L¹ size O(h³). Its support has diameter
O(h/k) about y. It need not converge in total variation to a Dirac mass.
The exact representation outside S_L is
U_h=V+∫S_L P_ζ dμ_h(ζ).                                    (4.1)

For a compact K⊂S_L\{y}, the true fluid conormal of P_ζ and any fixed
tangential derivative in x are smooth on K times a sufficiently small
cap about y. The same holds after one ζ derivative. Thus (4.1), including
its boundary limit, gives for every fixed j
||∂n U_h-(g0+zε K_y)||_(C^j(K))
 ≤C_(K,j)|μ_h(S_L)-zε|+C_(K,j)(h/k)||μ_h||_TV→0,             (4.2)
where K_y(x)=∂_(r_x)P_y(x) on S_L away from y. This proves the actual
boundary derivative convergence. Convergence on a separated exterior
collar alone has not been used to infer (4.2).

## 5. The local kernel, source regularity, and two scaled zeros

Here is the precise analytic input and its normal convention.
Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1 (2021), Propositions 3.2, 3.4,
Corollary 3.5 and equations (3.6)–(3.10), constructs a classical
order-one tangential factor whose boundary symbol gives the DtN symbol.
In the paper's compact smooth Riemannian manifold with boundary and
smooth Euclidean vector bundle with compatible connection, a boundary
normal frame writes the negative connection Laplacian as
D_t²+iF D_t+Q(x,D_x), where t increases into the domain.
Proposition 3.2 constructs a classical tangential A of order one with
-L=(D_t+iF-iA)(D_t+iA) modulo a smoothing operator.
Its leading symbol is -sqrt(g^ij ξ_iξ_j). Proposition 3.4 identifies
the inward-coordinate derivative of the Dirichlet solution with
A at t=0 modulo smoothing; Corollary 3.5 identifies their complete
symbols. The recursion divides each next homogeneous equation by
2sqrt(g^ij ξ_iξ_j). These are the full local assertions used here.
The scalar trivial bundle gives our scalar factor, and the added
zero-order potential enters at order minus one. We use the factorization,
rather than the paper's compact-domain existence conclusion.

The paper calls ν outward in §2, but its equation (3.4) differentiates
the inward coordinate defined in §3.1. We therefore fix the sign directly:
in the half-space t>0 the decaying Fourier solution is exp(-t|ξ|), so
our derivative into the fluid has symbol -|ξ|. This explicit check
resolves the convention and does not import any compact-domain
solvability theorem into exterior scattering.

For additional detail of the adaptation, in fluid normal coordinates
L_k=∂t²+H(t)∂t+Δ_(Γ_t)+k².
Factoring into tangential first-order factors equates the principal
square to |ξ|²; the decaying root is negative. Successive homogeneous
symbol equations determine each next coefficient by division by 2|ξ|.
The potential k² occurs only in the degree-zero residual equation,
hence first changes the degree-minus-one coefficient. A boundary Poisson
parametrix localized in this collar has smoothing errors at the boundary
and compact smooth forcing away from it. The full outgoing inverse
from §1 corrects these errors smoothly up to the wall. Thus it has the
same local symbol for the actual exterior problem, regardless of an
interior eigenvalue or a cavity and positive channel. This also explains
why all lower symbol orders are retained.

The imaginary part of the full exterior DtN has a smooth real symmetric
kernel. Indeed bilinear Green symmetry makes the DtN transpose symmetric.
The outgoing flux form identifies its anti-Hermitian part with the Gram
of the complete Poisson far fields. Those far fields are smooth in the
source boundary point (they are conormals of the smooth actual
plane-wave response by reciprocity) and in the radiation direction.
Taking the two boundary normal derivatives in the Green identity gives
Im K_y(x)=k∫S² P_x^∞(θ)conjugate(P_y^∞(θ))dθ.                (5.1)
Transpose symmetry makes this kernel real symmetric. This identity is
smooth including x=y. The singular portion of the kernel is real.

For the same sphere at k=0 the complete exterior Poisson kernel is
P_y^Lap(rω)=(r²-L²)/(4πL|rω-y|³).
For example, it follows from the generating series of all Laplace
multipliers (L/r)^(l+1); its integral is L/r, as required for constant
boundary data. Differentiation on the sphere away from y gives
∂r P_y^Lap=1/(2π|x-y|³), with a positive sign.
The k and zero local symbols agree in orders one and zero, so their
difference has order minus one. On a local frequency shell |ξ|≈2^j,
a kernel derivative of order m has bound
C_N 2^(j(1+m))(1+2^j|x-y|)^(-N).
Sum shells below and above 2^j|x-y|=1, with N>1+m. For m=0,1 this yields
K_y(x)=1/(2π|x-y|³)+R_y(x),
|R_y(x)|≤C|x-y|^(-1), |∇_Γ R_y(x)|≤C|x-y|^(-2).             (5.2)
The same shell argument supplies any fixed higher off-diagonal
derivative used in (4.2), including derivatives in y. Smooth coordinate
and global errors add bounded kernels. The estimate is differentiated
at the operator level, not inferred by differentiating a bare asymptotic
of a sequence of eigenvalues.

Accepted fact_id 2c98210dc59fde04 part 1 says that the complete physical
current Im(conjugate(g0)dg0) is not flat at any boundary point. If it
were identically zero on S_L this would be impossible. At a point
where it is nonzero both B≠0 and a=d arg g0≠0. Continuity makes their
joint strict condition open, so a fixed dense enumeration can select
such a point. This fact is used only here, for the phase-regular port.

Put Xε(z)=exp_y(εz) in an orthonormal tangent frame. On a compact annulus
in the tangent plane,
zε/B=-2πε³+i4π²kJε⁶+O(ε⁹),
g0(Xε(z))/B=1+ε(dg0/B)_y(z)+O_(C¹)(ε²).
Chord and geodesic distance differ relatively by O_(C¹)(ε²).
The real remainder in (5.2) multiplied by ε³ is O_(C¹)(ε²).
The smooth imaginary kernel from (5.1) contributes O_(C¹)(ε³);
the imaginary coefficient multiplying the inverse-cube real kernel
has the same order. Consequently the anisotropically scaled real map
Fε(z)=(Re[(g0+zεK_y)(Xε(z))/B],
        ε^(-1)Im[(g0+zεK_y)(Xε(z))/B])
converges in C¹ on every such annulus to
F0(z)=(1-|z|^(-3),a(z)).                                   (5.3)
The second output row's remainder is O(ε), including the original
Taylor remainder and all kernel terms.

Choose e1=a^sharp/|a|. The two zeros of F0 are ±e2; its Jacobian rows
there are 3(±e2)^T and (|a|,0), with determinant ∓3|a|.
To keep quantitative slack explicit, choose two disjoint disks of
radius r0<1/8 around ±e2 on which
||I-J_±^(-1)DF0||<1/8, where J_±=DF0(±e2).
Choose ε so small that, on each of those closed disks,
sup ||J_±^(-1)(DFε-DF0)||_op<1/8 and
||J_±^(-1)Fε(±e2)||<r0/8. The maps
z↦z-J_±^(-1)Fε(z) have derivative norm <1/4 and send each disk
strictly into itself. Their unique fixed points give two transverse
zeros. Multiplication by B has real determinant |B|²; undoing the
imaginary-output scaling contributes ε and undoing the input scaling
contributes ε^(-2). Thus their physical Jacobians are
|B|² ε^(-1)(∓3|a|+o(1)).
The opposite signs are part of the conclusion, not a claim of a nonzero
total degree on the complete closed wall.

Now hold ε fixed. Let F_(h,ε) be the map in (5.3) with the limiting
conormal replaced by the actual ∂n U_h. Equation (4.2) gives its C¹
convergence to Fε on these same disks. Choose h so small that
sup ||J_±^(-1)(DF_(h,ε)-DFε)||_op<1/8 and
||J_±^(-1)(F_(h,ε)(±e2)-Fε(±e2))||<r0/8.
All these are induced Euclidean operator or vector norms. The actual maps
have derivative contraction norm <3/8 and center displacement <r0/4,
so still send the radius-r0 disks strictly inside themselves.
They have genuine transverse zeros of the finite-h physical conormal.
This explicit choice avoids demanding an improved center error from
h when an earlier ε error was already fixed.

Decrease h until the complete mouth and rounding cap radius is <ε/8.
The zero disks lie near distance ε from y and have radius <ε/8.
A smaller open patch about either zero is therefore separated from
the mouth by >ε/4. Its radial inward collar can be chosen of width
min(ε/32,1/(8k)), reduced if necessary, and is disjoint from the
inner tuning support. Every margin here is positive before selecting
any descent direction. No simultaneous ε,h limit is required.

## 6. Exact variations and the moving adjoint source

Fix one finite-h body, or more generally any fixed legal D and Σ in S.A.
The complete truncated outgoing weak problem on the fixed fluid domain
has an inverse by §1. Pulling a fixed smooth graph curve back to this
domain gives C² coefficient and boundary-load families. A norm-small
inverse perturbation proves C² dependence in H¹; local boundary elliptic
estimates in fixed smooth charts give all traces needed below.
The same argument with lifted Dirichlet data gives continuity of the
full outgoing DtN H^(1/2)→H^(-1/2) under a fixed smooth graph family.
All constants may depend on this fixed positive-h geometry.

The adjoint is S_Σ conjugate(T) minus its full outgoing Γ-Dirichlet
correction. It satisfies L_k v=-conjugate(T)δΣ and the jumps in S.md.
For an outgoing homogeneous w with trace f on Γ, split the bilinear
Green identity at Σ. The fluid-outward inner normal is -n and the
outgoing/outgoing infinity Wronskian vanishes, giving
∫Σ conjugate(T)w=∫Γ f q.                                   (6.1)

Take graph curves f(t)=tρ+t²α/2 and σ(t)=tη+t²β/2, with real smooth
ρ,α supported in P and η,β on the whole Σ. Let w be the Eulerian first
physical field derivative and a2 the second. Since the original plane
is fixed, w and a2 are outgoing. Twice differentiating the actual
zero trace at the material wall gives
w|Γ=-ρg,
a2|Γ=2ρΛΓ(ρg)+HΓρ²g-αg, HΓ=div_Γ n.                        (6.2)
Here ∂n²U=-HΓg follows from the Helmholtz equation and zero tangential
trace. Let W=w|Σ. The observation trace derivatives are
dot T=W+ηr,
ddot T=a2|Σ+2η∂N w+η²∂N²U+βr.                              (6.3)
Thus the complete reference-area first variation is
K'=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).                      (6.4)

Before stationarity the second derivative includes the curvature and
acceleration pairings from (6.2)–(6.3). At joint stationarity these
pairings vanish, and only then the full joint Hessian becomes
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η²,
Q(ρ)=||W||²_(L²(Σ))+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U).                               (6.5)
No response norm, mixed term, radiating mode, or part of the induced
complete source is omitted.

The distributional source derivative provides a separate check of
the reference-area convention. At the moving Σ its physical density
is conjugate(T_t)/J_t, with J_t the surface Jacobian. Testing its
pushforward against φ gives
∫Σ conjugate(T_t(x))φ(x+σ(t,x)N(x))dS_x.
Differentiation yields
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),
dot v|Γ=-ρq.                                               (6.6)
The jumps are [dot v]=ηconjugate(T) and
[∂N dot v]=-conjugate(W)-ηconjugate(r).
Indeed for a piecewise homogeneous u,
L_k u=div([u]NδΣ)+[∂N u]δΣ at the interface.
If jumps are instead differentiated geometrically, the HΣηconjugate(T)
term from the reciprocal area factor cancels the shifted second normal
derivative term. No extra curvature source survives in this objective.

All original-wall sources are retained as well: for extension by zero
inside D, L_k(1_G w)=(∂n w)δΓ+div((w|Γ)nδΓ).
Having zero Dirichlet trace outside P does not erase its induced
conormal on the rest of Γ.


## 7. The real Hessian symbol and division through the actual zero

Assume the two stationarity equations from (6.4). At a transverse zero use
the actual coordinates (x,y)=(Re g,Im g), and write q=A+iC with A,C real.
The stationary equation is xA-yC=0. On x=0, continuity gives C(0,y)=0
including y=0. Hence
C(x,y)=x b(x,y), b(x,y)=∫_0^1 ∂x C(tx,y)dt.
Substituting gives A=yb first for x≠0 and then everywhere. Therefore
q=i b conjugate(g) with one real smooth b through the zero.
In particular q itself vanishes at that zero. This is smooth division
by a coordinate via the fundamental theorem of calculus, not division
by the complex conormal.

Let ΛΓ=Rop+iIop denote real and imaginary kernels. Green reciprocity
makes them real bilinearly symmetric. Section 5 gives principal symbol
-|ξ| for Rop, with the entire Iop smoothing. Write g=u+iv0.
Expanding the material quadratic term in (6.5), and symmetrizing for
real controls, gives the exact real symmetric operator
Aop=M_(v0)[M_b,Rop]M_u-M_u[M_b,Rop]M_(v0)
 -M_(bu)Iop M_u-M_u Iop M_(bu)
 -M_(bv0)Iop M_(v0)-M_(v0)Iop M_(bv0).                     (7.1)
The first line equals
M_(v0)[[M_b,Rop],M_u]-M_u[[M_b,Rop],M_(v0)].
The would-be order-zero contributions therefore cancel as an exact
operator identity, not just at one cotangent point.

With the convention D=-i∂, the double commutator [[M_b,Rop],M_u]
has principal symbol ∂ξ²(-|ξ|)(db,du).
On a nonzero-g patch, u dv0-v0 du=|g|²dθ for θ=arg g, where dθ
is the single-valued one-form Im(dg/g). Since
∂ξ²(-|ξ|)=-(Id-ξhat⊗ξhat)/|ξ|,
the resulting degree-minus-one symbol is
a_(-1)(x,ξ)=|g|²/|ξ| [db·dθ-(db·ξhat)(dθ·ξhat)]
           =|g|²/|ξ| db(τ)dθ(τ),                          (7.2)
with τ a unit tangent perpendicular to ξ. Coordinate measure and the
lower-order symbol of Rop contribute only lower orders after the two
commutators. The map ρ↦W is smoothing because Γ and Σ have positive
separation, so its positive squared norm also contributes no symbol.

If (7.2) is negative somewhere, choose a bump A0 and a real local phase
ψ with dψ≠0 so it remains negative on the bump support. The real test
ρ_N=A0 cos(Nψ) gives
Q(ρ_N)=(2N)^(-1)∫A0² a_(-1)(x,dψ)dS+O(N^(-2)).             (7.3)
To see the sign and factor, apply the local symbol integral separately
to exp(±iNψ). The diagonal products give one half of the degree-minus-one
symbol; the same-sign oscillatory products have nonstationary phase.
Every smoothing contribution, including ||W||², decreases faster than
any fixed inverse power. The lower symbol terms yield O(N^(-2)).
This works with a finite sufficiently large N, which is then fixed.

If no such negative symbol point exists, (7.2) is nonnegative for every
tangent direction on the punctured g-coordinate disk. For a nonzero
real covector β, the condition α(t)β(t)≥0 for every t implies
α=λβ, λ≥0. Indeed a nonzero restriction of α to ker β, added with either
sign to a vector where β=1, would contradict the condition; the
remaining scalar coefficient is nonnegative. Here dθ is nonzero
throughout the punctured disk because g is a coordinate map. Thus
db=λ dθ with smooth λ≥0 there.

For each sufficiently small s>0 use the actual closed curve
γ_s(t)=g^(-1)(s exp(it)), 0≤t≤2π.
It has dθ(dot γ_s)=1, independently of the sign of the physical
Jacobian of g. Periodicity of the single-valued smooth b gives
0=∫_0^(2π) λ(γ_s(t))dt.
Every integrand is continuous and nonnegative, so λ=0 on each circle.
Their union fills the punctured disk. Therefore b is constant there,
and smoothness extends the same constant c across its center.

This argument proves the necessary symbol implication for the full
Hessian before using its material restriction. It does not claim
symbol nonnegativity suffices for the Hessian to be nonnegative.
Conversely, excluding the constant case below forces a negative symbol
point and hence an actual negative material-only direction by (7.3).

## 8. Connected fluid, the entire observation jump, and the contradiction

The whole Ω=E\closure(D) is connected. A point in Ω has a path to infinity
in the connected own fluid of D. Stop it at the first crossing of Σ;
the part before crossing lies in Ω and reaches its interior collar.
The collar of the complete connected Σ is connected and disjoint from
D, because the separation is positive. Every component of Ω meets that
same collar. This includes the cavity and the full positive passage.

If q=i c conjugate(g) on the open zero patch, set z=v-i c conjugate(U)
in Ω. It has zero Dirichlet and conormal data there on Γ. Zero extension
through a smaller smooth patch produces a distributionally homogeneous
Helmholtz solution, since both interface distributions vanish. Interior
elliptic analyticity and connected continuation yield z=0 on all Ω.
For example analyticity follows locally by lifting a Helmholtz solution
u(x) to the harmonic function exp(kt)u(x) in one extra variable.

Continuation stops at Σ. Its exterior outgoing trace is
v|Σ=i c conjugate(T), while its inner derivative is
i c conjugate(r). The full source jump therefore gives
i c(ΛΣ conjugate(T)-conjugate(r))=-conjugate(T).             (8.1)
Green's identity for U on the whole Ω gives
Im∫Σ conjugate(T)r=0; the whole-Σ stationarity equation gives the
real part zero. Multiplication of (8.1) by T and full-wall integration
gives
i c AΣ=-M, AΣ=∫Σ TΛΣ conjugate(T).                          (8.2)
If c=0 then (8.1) would give M=0. Otherwise AΣ=iM/c, so Re AΣ=0.
This contradicts the independent EΣ(T)≠0.

As a normalization check, the homogeneous outgoing field with trace
conjugate(T) on Σ has nonzero far field when T≠0, by uniqueness.
The full FF4 flux identity of accepted edce6d1507222d53 part 1 gives
Im AΣ=k||F_(EΣ conjugate(T))||²/(16π²)>0,
and (8.2) also implies c>0. This sign is compatible but is not needed
for the real-energy contradiction. Neither a source term nor a
bounded hidden-fluid component was removed.

It follows that joint stationarity under the hypotheses of S.A forces
a negative symbol point in (7.2); otherwise the preceding phase circles
and jump give a contradiction. A finite-frequency real material
direction from (7.3) has Q<0 in the entire Hessian (6.5).

## 9. A finite legal step and the non-spherical energy margin

If FΓ=Re(gq) is not identically zero on P, choose a nonnegative bump χ0
meeting its nonzero set and set ρ=χ0FΓ, η=0. Then
K'=-∫χ0FΓ²<0.
If FΓ=0 but FΣ=Re(conjugate(T)r) is not identically zero, set ρ=0 and
η=-FΣ on the complete observation wall, giving K'=-∫ΣFΣ²<0.
If both vanish, §8 supplies a fixed smooth material-only direction
with K'=0, K''=Q<0.

Extend the selected controls using fixed normal collars to compactly
supported ambient smooth vector fields Vρ,Vη. They can be chosen with
finite C¹ bounds controlled by the corresponding fixed C¹ graph norms.
For the constructed material the support near P avoids the cavity,
channel, mouth and inner tuning. Choose t>0 after these fields, the
body, the zero, and any oscillation integer N have been fixed. Impose
t(||DVρ||∞+||DVη||∞)<1/4,
t(||ρ||∞+||η||∞)<dist(closure(D),Σ)/4,
and displacements smaller than half both collar widths.
The ambient maps are global diffeomorphisms and preserve the complete
material, boundary and fluid topology, positive channel, and strict
nesting. Their support leaves the old inner geometric tuning unchanged.

The actual fixed-geometry Taylor expansion from §6 now gives a decrease:
in a first-order case make its remainder smaller than -tK'/2; in the
stationary case make it smaller than -t²Q/4. Further decrease t until
the change in K is less than K(0,0)/2. Then
0<K(tρ,tη)<K(0,0).
This is a finite step for the full objective. The changed Schur scalar,
original-plane load and radiation Gram are the ones of the changed
physical domain; no effective coefficient is frozen during variation.

The observation energy condition is separately paid as follows.
For real z>0 set P_l(z)=|z h_l^(1)(z)|². Multiplying the finite
outgoing formula by its conjugate makes this a polynomial in z^(-2):
P_l(z)=Σ_(j=0)^l a_(l,j)z^(-2j), a_(l,0)=1.
Odd powers cancel in conjugate pairs. The radial ODE gives
P_l'''+4(1-l(l+1)/z²)P_l'+4l(l+1)z^(-3)P_l=0.
Matching coefficients gives
a_(l,j+1)=[(2j+1)(l(l+1)-j(j+1))/(2(j+1))]a_(l,j)>0
for 0≤j<l. Thus for every l,
Re[k(h_l^(1))'(kℛ)/h_l^(1)(kℛ)]
=-1/ℛ-(1/ℛ) [Σ j a_(l,j)(kℛ)^(-2j)]/
                       [Σ a_(l,j)(kℛ)^(-2j)] ≤-1/ℛ.
Finite harmonic sums and density in H^(1/2) give the full quadratic
inequality
Re∫S_ℛ conjugate(f)Λ f≤-||f||²/ℛ.                         (9.1)
The real multipliers have absolute value at most (l+1)/ℛ, so the
quadratic pairing converges on this trace space. This proof sums every
angular mode.

The outgoing decay of the fixed finite-h s_D permits ℛ with |s_D|≤1/2.
Since |p|=1, M0>0 and (9.1) applied to f=conjugate(T0) yields
E_(S_ℛ)(T0)≤-M0/ℛ.
For the quadrupole graph Σδ, the actual U_D is smooth in a neighborhood
of all surfaces for sufficiently small δ. Its pulled-back trace and
the surface Jacobian are continuous. The full outgoing map on these
surfaces is continuous H^(1/2)→H^(-1/2) by the pullback inverse and
normal-trace argument in §6. Consequently
|E_(Σδ)(Tδ)-E_(S_ℛ)(T0)|<M0/(2ℛ)
for |δ| sufficiently small. Reduce |δ| further to preserve strict
enclosure and positive radial graphs. The radial function is even and
nonconstant for δ≠0. A sphere with this central symmetry would have
center zero and constant radius, so these surfaces are non-spherical.
This proves S.C. No arbitrary-surface negativity is inferred.

## 10. Endpoint audit and exact local diagnostic

The theorem's quantifiers are ordered: choose k,d and a phase-regular
port; choose ε and its finite Aε; choose h>0 and the exact real root;
fix the actual zero patch and observation wall; fix a smooth descent
direction and, if needed, a finite N; only then choose t. All source
coefficients at the first limit come from the same root.

Even strict decrease at every nonzero iterate supplies neither a
quantitative decrease rate nor a geometric compactness theorem. Positive
decreases can have a finite sum with a positive limiting residual.
Directions, inverse norms and Taylor constants may deteriorate. If the
reference area is reset at successive walls, even the objectives being
compared require a uniformly controlled identification of their measures.

A repeated descent argument would have to pay at least the following
interfaces in its chosen topology:
* positive separation and strict differentness, nonzero channel width,
  embedded collars and reach, bounded support, complete material and own
  fluid connectivity, and control of accumulated graph derivatives;
* a transverse zero with quantitative inverse-Jacobian and C¹-conormal
  control on a patch that stays away from mouth and tuning regions;
* actual complete source/load/Gram estimates and forward/adjoint inverse
  bounds for the changed bodies, rather than retained effective coefficients;
* a suitably normalized nonvanishing observation-energy condition,
  trace regularity, fixed-area comparisons and Taylor remainders;
* enough cumulative decrease and enough compactness to pass the physical
  fields and whole-wall traces to a legal limiting scattering problem.
The present proof pays these only locally at one fixed body and one
step. In a regular limit with T→0 in H^(1/2), the unnormalized energy
also tends to zero, so a fixed absolute negative energy margin is not
the appropriate possible root budget. No iteration theorem is asserted.

There is a stronger exact endpoint restriction in the specified family.
Use accepted fact_id c9b870abbc056ca4 at the fixed sphere S_ℛ and the
same k,d. Let its complex width and norm threshold be σ*,η*.
For ω=u+iv on ω·ω=1 with |v|≤σ*, |ω|²=1+2|v|².
Therefore the entire polynomial graph
Fδ(ω)=δ[(d·ω)²-1/3]
satisfies sup|Fδ|≤|δ|(4/3+2σ*²).
Taking δ in the non-spherical energy family smaller if necessary gives
a strict accepted strong-analytic margin.

If a legal D compactly contained in this Eδ had U_D=0 on all Σδ,
the restriction of U_D outside Eδ would solve exactly Eδ's sound-soft
problem for p. Outgoing uniqueness gives U_D=U_(Eδ) there and equality
of their full complex FF4 data. The accepted singleton fiber theorem
forces D=Eδ, contradicting strict nesting. It imposes no sphere-like
assumption on D, so the cavity of the source construction does not
evade this endpoint restriction.

The same argument applies to convergent sequences with legal limit
bodies, strict limiting separation, convergent actual wall traces,
residual tending to zero, and observation limit inside that accepted
strong analytic neighborhood. At least one of these premises must fail.
An arbitrary smooth η can leave the strong analytic class, even when
small in finitely many smooth norms. The statement does not rule on an
endpoint outside the accepted class. The finite step intentionally
keeps its residual positive and is consistent with all these facts.

Finally, g=(x²+y²)exp(ix), b=x and q=i b conjugate(g) give the claimed
local diagnostic. The only zero of g is the origin, dg(0)=0,
Re(gq)=0, db=d arg g=dx off the zero, and
Im(conjugate(g)dg)=(x²+y²)²dx has a nonzero finite jet.
Nevertheless b is nonconstant, and the phase winds zero times around
any small circle. This verifies only the failure of a local
smooth-function implication from nonflatness; it is neither a physical
Helmholtz realization nor an obstacle counterexample.

The reconstructed proof therefore preserves both the physical
source-zero theorem and its finite full-objective consumer, with the
explicit one-step scope in S.md. No original CB pair, root, convergent
iteration, or general uniqueness conclusion has been established.

## intuition
The exact one-port scalar cavity and same-plane load produce two actual transverse boundary conormal zeros. At joint residual stationarity a rank-two zero allows smooth real division and phase circles; the full adjoint jump and independent observation energy then force a finite negative Hessian direction. The complete physical source construction, finite descent and endpoint limitation are submitted as one object.

exec
/bin/bash -lc 'cat ../fact_graph/facts/edce6d1507222d53.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/3079f11ab880c409.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 3079f11ab880c409
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [710f3a7e2925744b, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete-wall range closure for the prescribed balanced phase controls

Worker stage11a, round36 / A36. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete candidate proposition.
No native verification gate is assigned or invoked. All assertions below
are conclusions of the accompanying author proof, not newly accepted facts.

## Fixed actual objects and pairing

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing geometry, and retain
the coefficient-one plane \(p(x)=\exp(ikd\cdot x)\). A legal CB material
is a nonempty bounded path-connected open subset of \(\mathbb R^3\) with
compact, connected, smooth, embedded, one-sided complete boundary and
connected complete own exterior. Let \(D\) be such an actual material,
\(\Gamma=\partial D\), and \(G_D=\mathbb R^3\setminus\overline D\).
Its actual sound-soft field is \(U=p+s_D\), where
\((\Delta+k^2)U=0\) on all \(G_D\), \(U|_\Gamma=0\), and \(s_D\)
is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
\(q=\partial_\nu U\).

Let \(B\) be any legal CB material with \(\overline D\Subset B\), put
\(\Sigma=\partial B\), and assume the entire shell
\(\Omega=B\setminus\overline D\) is connected. Its boundary normals are
\(-\nu\) on \(\Gamma\) and \(N\) on \(\Sigma\), with \(N\) pointing
out of \(B\). Set
\[
T=U|_\Sigma,\qquad Q=\partial_NU|_\Sigma.
\]
The wall \(\Sigma\) is an observation surface; it is not inserted into
the scattering problem defining \(U\). All surfaces and surface measures
are complete physical surfaces. No second matched body is hypothesized.

Choose any nonempty relatively compact open subset \(O\) of \(\Gamma\)
on which \(q\) never vanishes. It need not be connected. Define
\[
\mathcal R_O=\{r\in C_c^\infty(O;\mathbb R):\int_\Gamma r\,dS=0\}.
\]
Extend \(r/\bar q\) by zero off \(O\); its support is compact inside
\(O\), so this is smooth on the whole \(\Gamma\). Every zero of \(q\)
outside \(O\) remains in the problem.

Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
with trace \(g\) on \(\Gamma\), and
\(E_D^-g=\overline{E_D^+\bar g}\) for its incoming counterpart.
Use \(E_B^\pm\) analogously on \(G_B=\mathbb R^3\setminus\overline B\),
and define the complete DtN maps
\[
\Lambda^\pm f=\partial_NE_B^\pm f|_\Sigma,
\qquad \Lambda^-f=\overline{\Lambda^+\bar f}.
\]
They map \(H^{1/2}(\Sigma)\) to \(H^{-1/2}(\Sigma)\). Incoming means
the conjugate of an outgoing field. The FF4 convention for any outgoing
field \(w\) is
\[
w(R\theta)=\frac{e^{ikR}}{4\pi R}F_w(\theta)+O(R^{-2}).
\]

The target is the complete real Hilbert space
\(Y=H^{1/2}(\Sigma;\mathbb C)_{\mathbb R}\). Surface Sobolev norms use
the weights \((1+\lambda_j)^s\) of the area-orthonormal eigenbasis of
\(-\Delta_\Sigma\). Identify its real dual with
\(H^{-1/2}(\Sigma;\mathbb C)\) by
\[
[f,\lambda]_{\mathbb R}
 =\operatorname{Re}\langle f,\bar\lambda\rangle_\Sigma,
\]
where the bracket on the right extends the **bilinear** area integral.
For smooth data this is \(\operatorname{Re}\int_\Sigma f\bar\lambda\).

For real smooth \(h\) on the complete \(\Gamma\), \(r\in\mathcal R_O\),
and real smooth \(\sigma\) on the complete \(\Sigma\), define
\[
K(h,r)=\gamma_\Sigma E_D^+[-qh+i r/\bar q],\qquad
L(h,r,\sigma)=K(h,r)+Q\sigma.                         \tag{1}
\]
The \(r\) variable is the specified enlarged mathematical control
space. Its physical nonlinear realization is not a premise or a conclusion.

## Exact adjoint and the single candidate annihilator

For \(\lambda\in H^{-1/2}(\Sigma)\), let \(v_\lambda\) be the incoming
surface-source solution on \(G_D\) satisfying
\[
(\Delta+k^2)v_\lambda=-\lambda\delta_\Sigma,\qquad
v_\lambda|_\Gamma=0.
\]
It is locally \(H^1\), is homogeneous on each side of \(\Sigma\), and
has same-normal jumps
\[
[v_\lambda]_{\rm out-in}=0,\qquad
[\partial_Nv_\lambda]_{\rm out-in}=-\lambda.           \tag{2}
\]
Set \(a_\lambda=\partial_\nu v_\lambda|_\Gamma\), a smooth function
because the source and \(\Gamma\) are separated. The exact real transpose is
\[
\begin{split}
[L(h,r,\sigma),\lambda]_{\mathbb R}
={}&-\int_\Gamma h\operatorname{Re}(q\bar a_\lambda)
 +\int_O r\operatorname{Im}(a_\lambda/q)\\
 &+\operatorname{Re}\langle Q\sigma,\bar\lambda\rangle_\Sigma.
\end{split}                                                       \tag{3}
\]

Define the actual smooth functions and real functional
\[
\lambda_* = i(Q-\Lambda^-T),\qquad
\ell_*(f)=[f,\lambda_*]_{\mathbb R},\qquad
\delta_* =\operatorname{Im}(\bar Q\Lambda^-T)
          =-\operatorname{Im}(Q\Lambda^+\bar T).         \tag{4}
\]
Then \(\lambda_*\ne0\). The complete annihilators are exactly
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}K
       =\mathbb R\lambda_*,                             \tag{5}
\]
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}L
 =\begin{cases}
   \mathbb R\lambda_*,&\delta_*\equiv0\text{ on all }\Sigma,\\
   \{0\},&\delta_*\not\equiv0.
  \end{cases}                                          \tag{6}
\]
In particular, no additional continuous annihilator comes from any
conormal zero, wall handle, shell resonance, or unused part of either wall.
This refers to the stated complete topology and control space.

More explicitly, every annihilator of \(K\) has a single real constant
\(c\) such that
\[
a_\lambda=i c q\quad\hbox{on }O,\qquad
v_\lambda=i c U\quad\hbox{throughout }\Omega,\qquad
\lambda=c\lambda_* .                                  \tag{7}
\]
The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
its source is \(-\bar\lambda\delta_\Sigma\), its shell value is
\(-ic\bar U\), and its jump is \(-\bar\lambda\). Continuation of the
locked field stops at \(\Sigma\); (2) determines its exterior extension.

## Complete range closures and the actual correction residual

In \(Y\),
\[
\overline{\operatorname{Ran}K}=\ker\ell_*,\qquad
\overline{\operatorname{Ran}L}
 =\begin{cases}
   \ker\ell_*,&\delta_*\equiv0,\\
   Y,&\delta_*\not\equiv0.
  \end{cases}                                          \tag{8}
\]
The same formulas hold for the closure of these smooth-control ranges in
\(H^t(\Sigma;\mathbb C)_{\mathbb R}\) for every real \(t\le1/2\),
including \(L^2\). No stronger spatial topology is asserted here.

Let
\[
\mathcal P(T)=\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2. \tag{9}
\]
It is strictly positive when \(T\ne0\). The exact off-root identities are
\[
\ell_*(T)=-\mathcal P(T),\qquad
\ell_*(L(h,r,\sigma))=\int_\Sigma\sigma\delta_* .       \tag{10}
\]
Consequently, if \(T\ne0\) and \(\delta_*\equiv0\), the actual Newton
target \(-T\) is outside even the closure of the full range, and
\[
\operatorname{dist}_{Y}(-T,\overline{\operatorname{Ran}L})
 =\frac{\mathcal P(T)}{\|\lambda_*\|_{H^{-1/2}(\Sigma)}}>0. \tag{11}
\]
Every exact solution of \(L(h,r,\sigma)=-T\) would have to obey
\[
\int_\Sigma\sigma\delta_*=\mathcal P(T).                \tag{12}
\]
The same scalar equality holds in the limit for any sequence approximating
\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
\[
\sigma_0=\mathcal P(T)\delta_*/\int_\Sigma\delta_*^2.
\]
Then \(-T-Q\sigma_0\in\overline{\operatorname{Ran}K}\). This gives
qualitative approximation, with no bound on the inner controls.

The incident-plane work and the whole exterior DtN are explicit. With
\(p_\Sigma=p|_\Sigma\) and
\[
j_p=\partial_Np-\Lambda^+p_\Sigma,
\]
one has
\[
Q=j_p+\Lambda^+T,\quad
\lambda_*=i\{j_p+(\Lambda^+-\Lambda^-)T\},\quad
\operatorname{Im}\int_\Sigma\bar T j_p=-\mathcal P(T).  \tag{13}
\]
Thus the original coefficient-one incident work has not been replaced by
a free density or suppressed by an outgoing assumption on \(U\).

For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
has the precise off-root error
\[
[W,iQ]_{\mathbb R}
 =\operatorname{Im}\int_\Sigma\bar T\Lambda^+W
 =\operatorname{Im}\int_\Sigma W\Lambda^+\bar T.         \tag{14}
\]
The correction \(-i\Lambda^-T\) in (4) cancels exactly this term.

At \(T=0\), \(\lambda_*=iQ\ne0\), \(\delta_*=0\), and
\[
\overline{\operatorname{Ran}L}
 =\{f\in Y:\operatorname{Im}\int_\Sigma f\bar Q=0\}.  \tag{15}
\]
This is the one real flux compatibility at an exact root, stated only
conditionally on such a root. No existence of an enclosing zero wall is
asserted.

## Actual-body instantiation and scope

One may freeze any sufficiently small but strictly positive member of the
actual original-plane family of accepted fact **710f3a7e2925744b**, part B.
Around either of its transverse conormal zeros there is a small deleted
chart disk with no other zero; a relatively compact annulus there supplies
\(O\). The argument works for every \(D\) and \(O\) above and does not
require the transverse-zero construction beyond this instantiation.

This determines the continuous compatibility of the specified enlarged
space. It proves no closed range, bounded inverse, analytic-width estimate,
physical realization of all \(r\), summable geometric cost, nonlinear
correction, or original counterpair. The survival condition in (6) is an
exact criterion, not a claim that it always holds or always fails off root.

## proof
# Proof of the complete-wall annihilator and off-root defect

AUTHOR_UNVERIFIED, stage11a round36. The notation and complete hypotheses
are those defined before the claims in S.md. This is one candidate proof;
its internal steps are not separately promoted to facts.

## 1. Accepted analytic inputs and the actual full forward problem

Accepted fact **710f3a7e2925744b**, Definitions and proof §6, supplies the
complete smooth-exterior Dirichlet solution, the separated-surface source
construction, the material normal convention, and the full fixed-wall
Green pairing. Its proof §8 gives the smooth-boundary zero-extension
argument and shows explicitly that continuation must stop at the
observation source. These inputs are used at their stated linear analytic
scope. The nonlinear Hessian or finite-descent conclusion is not used.
The FF4 flux convention is also contained in accepted fact
**edce6d1507222d53**, part 1, for arbitrary outgoing fields and their full
wall traces. We reproduce the needed Green calculations below, including
the different source density and conjugations in the present problem.

The geometry is fixed throughout. No uniform inverse as the shell gap
shrinks is needed. Outgoing and incoming Dirichlet problems on a complete
smooth exterior are unique; the incoming one follows by conjugation.
All data used for the forward control problems are smooth. Complete
exterior elliptic regularity makes their restrictions to \(\Sigma\)
smooth. Positive separation from \(\Gamma\) ensures this even for weak
inner data. No inversion of a shell Dirichlet problem occurs, so the
frequency may be a Dirichlet eigenfrequency of the shell.

For clarity, the full incoming fundamental solution is
\(\Phi^-(x)=e^{-ik|x|}/(4\pi|x|)\), with
\((\Delta+k^2)\Phi^-=-\delta_0\). For
\(\lambda\in H^{-1/2}(\Sigma)\), define its incoming single layer
\[
S^-_\Sigma\lambda(x)
 =\langle\Phi^-(x-\cdot),\lambda\rangle_\Sigma
\quad(x\notin\Sigma).
\]
Its local finite-energy extension is continuous across \(\Sigma\), and
its normal derivative has out-minus-in jump \(-\lambda\). This also
follows by testing the distributional equation against a smooth test
function: for a continuous piecewise homogeneous field, the surface
coefficient in \((\Delta+k^2)v\) is precisely the difference of the two
same-normal derivatives. The energy trace mapping can be checked with
the full truncated inverse of fact 710f3a7e2925744b, proof §1, as follows.
Fix an enclosing sphere \(S_R\) outside \(\overline B\), let
\(X_R=\{z\in H^1(B_R\setminus\overline D):z|_\Gamma=0\}\), and impose
the complete incoming sphere DtN \(\Lambda^-_R\). The incoming form is
the conjugate of that fact's Fredholm-invertible outgoing form:
\[
\mathfrak a^-(v,z)=
\int_{B_R\setminus\overline D}(\nabla v\cdot\nabla\bar z-k^2v\bar z)
-\langle\Lambda^-_R\gamma_Rv,\overline{\gamma_Rz}\rangle.
\]
The functional \(z\mapsto\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
is bounded on \(X_R\) by the interior trace theorem. Solving
\(\mathfrak a^-(v,z)=\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
and extending through the exact incoming sphere DtN gives
\(\|v\|_{H^1(B_R\setminus\overline D)}
\le C_R\|\lambda\|_{H^{-1/2}(\Sigma)}\).
This solution has distributional source \(-\lambda\delta_\Sigma\).
For smooth densities it is the Dirichlet-corrected layer (P1) below.
Approximation of \(\lambda\) by smooth densities now proves that the
source construction and the weak jump identity extend to all
\(H^{-1/2}\) densities. No layer boundary operator is inverted at an
interior eigenfrequency.

The trace \(b_\lambda=\gamma_\Gamma S^-_\Sigma\lambda\) is smooth,
since the two compact surfaces have positive distance. Define
\[
v_\lambda=S^-_\Sigma\lambda-E_D^-b_\lambda.             \tag{P1}
\]
The correction is homogeneous through \(\Sigma\); it creates no jump
there. Thus (P1) has zero trace on all \(\Gamma\), is incoming at
infinity, is locally \(H^1\), and has exactly source and jumps (2).
The difference of two such solutions is a homogeneous incoming
Dirichlet solution on all \(G_D\), hence vanishes. This proves existence
and uniqueness of the adjoint at the claimed regularity. The conormal
\(a_\lambda\) is smooth on \(\Gamma\) by boundary regularity and the
gap. All of \(\Gamma\), not just the controlled patch, is present in
(P1).

## 2. Derivation of the transpose, with both radiation signs

Let \(w=E_D^+g\), for smooth \(g\) on \(\Gamma\). The conjugate
\(\bar v_\lambda\) is outgoing. Apply the bilinear Green identity to
\(w,\bar v_\lambda\) separately on \(\Omega\) and on the portion of
\(G_B\) inside a large sphere. The combined contribution of the inner
boundary is
\(-\int_\Gamma g\bar a_\lambda\), because the fluid normal there is
\(-\nu\). The two contributions at \(\Sigma\) combine to
\[
-\langle w,[\partial_N\bar v_\lambda]\rangle_\Sigma
 =\langle\gamma_\Sigma w,\bar\lambda\rangle_\Sigma.
\]
The terms containing \(\partial_Nw\) cancel because the adjoint trace
is continuous. The bilinear Wronskian on the large sphere tends to zero:
both \(w\) and \(\bar v_\lambda\) are outgoing. One must not replace
this with a same-sign sesquilinear Wronskian, which generally has a
nonzero radiative limit. Consequently
\[
\langle\gamma_\Sigma E_D^+g,\bar\lambda\rangle_\Sigma
 =\int_\Gamma g\bar a_\lambda.                        \tag{P2}
\]
One can first prove (P2) for smooth \(\lambda\) and pass by continuity
using (P1), so no classical normal trace is incorrectly imposed on an
arbitrary dual density at \(\Sigma\).

For \(g=-qh+i r/\bar q\), take real parts. On \(O\), write
\(z=a_\lambda/q\). Since
\(\operatorname{Re}(i\bar z)=\operatorname{Im}z\), the second term is
\(\int_O r\operatorname{Im}(a_\lambda/q)\). Adding the direct
observation variation gives exactly (3). In the outgoing bilinear
notation \(z_\lambda=\bar v_\lambda\), the same identity is
\(\int_\Sigma w\bar\lambda=\int_\Gamma g\partial_\nu z_\lambda\).
These are two conventions for the same transpose, not two independent
adjoints.

## 3. The phase constraint forces a single constant

Suppose \(\lambda\) annihilates all \(K(h,r)\). The complete real
\(h\) tests imply
\[
\operatorname{Re}(q\bar a_\lambda)=0\quad\hbox{on }\Gamma.
                                                               \tag{P3}
\]
In particular, \(\operatorname{Re}(a_\lambda/q)=0\) on \(O\).
The \(r\) tests say that the smooth real function
\(b=\operatorname{Im}(a_\lambda/q)\) is orthogonal to all compactly
supported smooth tests on \(O\) with total integral zero.

Choose once a real \(\psi\in C_c^\infty(O)\) with integral one. For
each real \(\varphi\in C_c^\infty(O)\), the function
\(r=\varphi-(\int\varphi)\psi\) is allowed. Therefore
\[
\int_O\varphi b=(\int_O\varphi)\int_O\psi b.
\]
The fundamental test-function identity gives \(b=c\) on all \(O\),
where \(c=\int_O\psi b\in\mathbb R\). This also handles disconnected
\(O\): only one total-integral constraint was imposed, so there is one
constant, not a separate constant for each component. Together with
(P3),
\[
a_\lambda=i c q\quad\hbox{on }O.                       \tag{P4}
\]
Division has been used only on \(O\), where it is authorized by the
nonvanishing assumption.

## 4. Cauchy propagation through the entire connected shell

Set \(z=v_\lambda-i c U\) in \(\Omega\). It solves the homogeneous
Helmholtz equation, and its Dirichlet and \(\nu\)-normal data vanish
on \(O\). Choose a smaller nonempty smooth wall patch compactly
contained in \(O\). Extend \(z\) by zero through that patch into a
small material-side neighborhood. Its distributional Helmholtz equation
has no surface value or derivative source, because both Cauchy traces
are zero. The extension is therefore a homogeneous solution through
the patch. Such solutions are analytic in the Euclidean interior: the
lift \(e^{kt}z(x)\) is harmonic in one additional real variable.
It vanishes on an open material-side set and hence throughout a small
connected neighborhood. Interior continuation on the connected
\(\Omega\) now gives
\[
v_\lambda=i c U\quad\hbox{on all }\Omega.               \tag{P5}
\]
No analytic wall, simple eigenvalue, absence of handles, or continuation
through a conormal zero was required. In particular (P5) supplies the
inner Cauchy data on every piece of \(\Gamma\), including every zero
of \(q\). It also shows that the controls off \(O\) introduce no
further annihilator.

## 5. The observation jump determines the density completely

As an \(H^1\) field the adjoint has one trace across \(\Sigma\).
Equation (P5) makes it \(icT\). Its incoming exterior restriction is
therefore \(icE_B^-T\), by the complete exterior Dirichlet uniqueness.
The inner derivative is \(icQ\), and the outer derivative is
\(ic\Lambda^-T\). The actual jump equation, not continuation of
\(icU\) into \(G_B\), gives
\[
-\lambda=ic(\Lambda^-T-Q),\qquad
\lambda=c\lambda_* .                                  \tag{P6}
\]
This proves in particular that any continuous annihilator, initially
only in \(H^{-1/2}\), is smooth.

Conversely define a piecewise field by \(icU\) on \(\Omega\) and
\(icE_B^-T\) on \(G_B\). Its traces coincide, it has zero trace on
all \(\Gamma\), and its derivative jump is \(-c\lambda_*\).
It is an incoming solution of precisely the adjoint problem with that
density, hence is \(v_{c\lambda_*}\). Its inner derivative is
\(icq\), and (3) for the inner controls reduces to
\(c\int_O r=0\). Thus every \(c\lambda_*\) annihilates \(K\).
Nonvanishing of \(\lambda_*\) is checked in §7. This proves (5).

For the observation motion, pointwise calculation gives
\[
\operatorname{Re}(Q\bar\lambda_*)
 =\operatorname{Re}[-i|Q|^2+iQ\Lambda^+\bar T]
 =-\operatorname{Im}(Q\Lambda^+\bar T)=\delta_* .         \tag{P7}
\]
This calculation uses \(\overline{\Lambda^-T}=\Lambda^+\bar T\).
The real \(\sigma\) tests on the complete \(\Sigma\) annihilate
\(c\lambda_*\) exactly when \(c\delta_*=0\) as a smooth real
function. The two alternatives (6) follow. At no point is division by
\(Q\) used; its complete zero set remains allowed.

## 6. Duality gives range closure, without an inverse assertion

Every continuous real-linear functional on \(Y\) has the stated
pairing with a unique \(\lambda\in H^{-1/2}(\Sigma;\mathbb C)\).
The annihilator of a linear subspace equals the annihilator of its
closure. If a vector lies outside a closed linear subspace of a real
Hilbert space, its orthogonal projection onto the orthogonal complement
gives a continuous real functional separating it from that subspace.
Applying this fact to (5) and (6) proves exactly (8).

For \(t\le1/2\), a continuous dual density for \(H^t\) belongs to
\(H^{-t}\subset H^{-1/2}\), so any annihilator in that dual was already
classified above. Conversely \(\lambda_*\), being smooth, belongs
to every such dual. The same real separation argument proves the
claimed \(H^t\) closures. This is an upgrade of the adjoint's regularity
and a compatible family of weaker target topologies; it does not make
a claim in an unexamined stronger or analytic topology.

No statement here bounds control norms. In particular, density says
that each target in the stated closure can be approximated by smooth
controls; it does not assert a convergent control sequence, membership
in the exact range, or a right inverse. Positive-gap smoothing of the
inner propagation is fully consistent with the result.

## 7. Full radiation and the strictly positive off-root compatibility

The bounded-shell energy identity for the actual total field is
\[
\int_\Omega(|\nabla U|^2-k^2|U|^2)
  =\int_\Sigma\bar T Q,
\qquad \operatorname{Im}\int_\Sigma\bar T Q=0.          \tag{P8}
\]
The term on \(\Gamma\) vanishes because the complete Dirichlet trace
of \(U\) is zero. This is a bounded-domain identity. It does not
assume that \(U=p+s_D\) is outgoing.

For smooth \(f,g\) on \(\Sigma\), apply the bilinear Green identity
to \(E_B^+f,E_B^+g\) in the truncated exterior. Its outgoing-outgoing
Wronskian at infinity is zero, so
\[
\int_\Sigma f\Lambda^+g=\int_\Sigma g\Lambda^+f.         \tag{P9}
\]
Together with \(\Lambda^-g=\overline{\Lambda^+\bar g}\), this says
that the sesquilinear adjoint of \(\Lambda^+\), in the natural trace
duality, is exactly \(\Lambda^-\):
\(\int(\Lambda^+f)\bar g=\int f\,\overline{\Lambda^-g}\).
In the sesquilinear energy identity for \(w=E_B^+T\), the imaginary
outer flux equals the imaginary \(\Sigma\) flux. Its FF4 expansion
gives
\[
\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\lim_{R\to\infty}\operatorname{Im}\int_{S_R}\bar w\partial_Rw
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}|F_w|^2.           \tag{P10}
\]
The normalization agrees with accepted fact edce6d1507222d53, part 1.
If the right side is zero, outgoing Rellich uniqueness makes \(w=0\)
in the connected exterior, hence \(T=0\). Therefore (9) is strictly
positive for nonzero \(T\). Bilinear reciprocity (P9) also gives
\(\int T\Lambda^+\bar T=\int\bar T\Lambda^+T\); thus either of
these full quadratic expressions has the same radiation term.

Using (P8), (P9), and the exact definition of \(\lambda_*\),
\[
\begin{split}
\ell_*(T)
 &=\operatorname{Re}\int_\Sigma T[-i\bar Q+i\Lambda^+\bar T]\\
 &=\operatorname{Im}\int_\Sigma T\bar Q
   -\operatorname{Im}\int_\Sigma T\Lambda^+\bar T
 =-\mathcal P(T).                                      \tag{P11}
\end{split}
\]
If \(T\ne0\), this proves \(\lambda_*\ne0\). If \(T=0\) and
\(Q=0\) as well, the same zero-extension and continuation argument
applied at \(\Sigma\) would make \(U=0\) on the connected \(G_D\).
That contradicts \(U=p+s_D\), \(|p|=1\), and \(s_D=O(|x|^{-1})\).
Thus \(T=0\) implies \(Q\not\equiv0\), and
\(\lambda_*=iQ\ne0\). Nonvanishing in (5) is now proved in all cases.

Equations (5) and (P7) give
\(\ell_*(L)=\int\sigma\delta_*\). Combining this with (P11) yields
the exact scalar requirement (12), also for approximation by continuity.
When \(\delta_*=0\) and \(T\ne0\), the distance to the closed
hyperplane \(\ker\ell_*\) is \(|\ell_*(-T)|/\|\ell_*\|_{Y'}\).
The spectral Sobolev duality in S.md gives
\(\|\ell_*\|_{Y'}=\|\lambda_*\|_{H^{-1/2}}\): the real supremum
equals the complex dual supremum by rotating a test vector. This proves
(11). When \(\delta_*\ne0\), the specified \(\sigma_0\) has
\(\int\sigma_0\delta_*=\mathcal P(T)\); hence
\(\ell_*(-T-Q\sigma_0)=0\), proving the stated approximation result.

At \(T=0\), all DtN residual terms vanish, and (6), (8) reduce to
(15). The one real annihilator survives every real outer motion because
\(\operatorname{Re}(Q\overline{iQ})=0\) pointwise. This conditional
root calculation is compatible with any independent obstruction to
the existence of a root in a particular geometric family.

## 8. Original incident work and the naive root-density error

On \(G_B\), the actual scattered field \(s_D\) is outgoing and has
trace \(T-p_\Sigma\). Thus it is \(E_B^+(T-p_\Sigma)\) there. Taking
the complete outward normal derivative gives
\[
Q=\partial_Np+\Lambda^+(T-p_\Sigma)=j_p+\Lambda^+T.
                                                               \tag{P12}
\]
This is an identity for the one fixed field \(U_D\). The expression
\(j_p\) is completely determined by the original plane and the
complete exterior DtN of the chosen test body \(B\). Equivalently it
is the conormal of the ordinary same-plane sound-soft response of
\(B\), whose existence requires no matching assumption. Substitution
in (4) and (P8) proves all three identities in (13). In particular the
incident work \(\operatorname{Im}\int\bar Tj_p\) exactly balances
the positive radiation \(\mathcal P(T)\); neither is discarded.

Finally take \(w=E_D^+[-qh+i r/\bar q]\), \(W=w|_\Sigma\). In the
shell, the bilinear Green identity for \(\bar U,w\), with fluid
normal \(-\nu\) on \(\Gamma\), gives
\[
\int_\Sigma(\bar T\partial_Nw-W\bar Q)
  =-\int_\Gamma(-qh+i r/\bar q)\bar q
  =\int_\Gamma |q|^2h-i\int_Or.                        \tag{P13}
\]
The last term is zero and the remaining right side is real. On the
whole exterior of \(B\), \(w\) is outgoing, so
\(\partial_Nw=\Lambda^+W\). Taking imaginary parts of (P13), and
then using (P9), gives precisely (14). Subtracting the contribution
of \(i\Lambda^-T\) cancels it. This independently checks the
conjugation and orientation in (P6).

## 9. What the result decides

The prescribed local complex freedom modulo its one real integral does
force constant Cauchy locking on the entire connected shell. It leaves
exactly one continuous defect for the fixed observation wall, and either
that one or none after the full real observation motion. The exact
survival test is the full function \(\delta_*\), not just a scalar
integral, and its off-root correction residual is the positive full
radiation \(\mathcal P(T)\).

For the actual 710f3a7e2925744b body one freezes an allowed positive
parameter member. The real inverse function theorem at one of its
rank-two conormal zeros isolates that zero in a smooth chart; choose
any smaller annulus compactly inside the punctured chart for \(O\).
No part of the zero or any other wall is removed from the physical
problem. This supplies the requested actual-body instance without
reconstructing the accepted finite source descent.

The proof is independent of whether the r controls have the C127/n37
nonlinear realization. Establishing that separate arrow, or obtaining
a quantitative inverse and nonlinear budget after it, is not part of
this result. No hypothetical second matched obstacle, prescribed free
source, auxiliary physical incidence, or conclusion of an exact pair
has entered the argument.

## intuition
One complete A36 theorem: fixed-wall annihilators are exactly the real multiples of i(Q-Lambda^-T); full real observation motion removes this defect exactly when Im(conjugate(Q)Lambda^-T) is not identically zero. This submission preserves the entire frozen author statement and proof byte-for-byte, including their historical AUTHOR_UNVERIFIED headers. No physical phase realization, quantitative inverse, nonlinear iteration, or original pair is asserted. Direct accepted dependencies are used only at their full-exterior analytic/Green and FF4 scopes.

 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

## intuition
The complete coefficient-one plane source makes equality of the translation and rotation radiation fields rigid: a real Killing flow crossing a physical wall would force the scattered wave to have constant modulus on an open fluid set. Full wall tangency then forces axial incidence and rotation invariance. The same original derivative traces have a quantitative mismatch on the exact accepted cosine collar; their full current matrix retains the source load and diagonal joint matching kernel.

 succeeded in 0ms:
# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n42同设计加入完整实外壁后实际相位余项（n41已自然交完整成本障碍并停止受限消费者）、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

06:50实际后继覆盖：n41自然交actualtail指数必要费用候选，n42已新TASK生效。三个helper自然返回全main读后，使用新Murthyprimary启r2a16完整movinglocalGevreyinput；sub61实际exposedphase入口迁移、sub63 N41wholecost独立读，sub62结束不重启。a41/r2b33在途保护，四工人＋两helper。下一control07:15:31、macro10:15:31UTC，均原锚。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg --files --hidden -g AGENTS.md -g glossary.json -g '*a57548fcb044f7fd*' . .. /home/ddd/src/Pharos/agents/contracts" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 476ms:
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/AGENTS.md
../delivery/inputs/materials/research_archive/AGENTS.md
../materials/history-preservation-20261021/archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md

exec
/bin/bash -lc "rg -n -A 14 -B 3 '"'^## Do not cite|''^### Do not cite'"' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n '"'^##|''^#|fixed|complement|Fredholm|inverse|Green|Rellich|outgoing|Do not cite|superseded'"' ../fact_graph/facts/710f3a7e2925744b.md ../fact_graph/facts/edce6d1507222d53.md ../fact_graph/facts/3079f11ab880c409.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
157-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
158-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
159-
160:## Do not cite / superseded
161-
162-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
163-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
164-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
165-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
166-
167-## 当前 main 已接收启动指令
168-
169-2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。
170-
171-## 扩容执行门禁核对（2026-10-21 12:15 UTC）
172-
173-新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。
174-

 succeeded in 0ms:
../fact_graph/facts/3079f11ab880c409.md:10:## statement
../fact_graph/facts/3079f11ab880c409.md:11:# Complete-wall range closure for the prescribed balanced phase controls
../fact_graph/facts/3079f11ab880c409.md:18:## Fixed actual objects and pairing
../fact_graph/facts/3079f11ab880c409.md:28:is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
../fact_graph/facts/3079f11ab880c409.md:52:Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
../fact_graph/facts/3079f11ab880c409.md:62:the conjugate of an outgoing field. The FF4 convention for any outgoing
../fact_graph/facts/3079f11ab880c409.md:89:## Exact adjoint and the single candidate annihilator
../fact_graph/facts/3079f11ab880c409.md:144:The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
../fact_graph/facts/3079f11ab880c409.md:149:## Complete range closures and the actual correction residual
../fact_graph/facts/3079f11ab880c409.md:185:\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
../fact_graph/facts/3079f11ab880c409.md:204:a free density or suppressed by an outgoing assumption on \(U\).
../fact_graph/facts/3079f11ab880c409.md:206:For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
../fact_graph/facts/3079f11ab880c409.md:224:## Actual-body instantiation and scope
../fact_graph/facts/3079f11ab880c409.md:234:space. It proves no closed range, bounded inverse, analytic-width estimate,
../fact_graph/facts/3079f11ab880c409.md:239:## proof
../fact_graph/facts/3079f11ab880c409.md:240:# Proof of the complete-wall annihilator and off-root defect
../fact_graph/facts/3079f11ab880c409.md:246:## 1. Accepted analytic inputs and the actual full forward problem
../fact_graph/facts/3079f11ab880c409.md:250:construction, the material normal convention, and the full fixed-wall
../fact_graph/facts/3079f11ab880c409.md:251:Green pairing. Its proof §8 gives the smooth-boundary zero-extension
../fact_graph/facts/3079f11ab880c409.md:256:**edce6d1507222d53**, part 1, for arbitrary outgoing fields and their full
../fact_graph/facts/3079f11ab880c409.md:257:wall traces. We reproduce the needed Green calculations below, including
../fact_graph/facts/3079f11ab880c409.md:260:The geometry is fixed throughout. No uniform inverse as the shell gap
../fact_graph/facts/3079f11ab880c409.md:284:the full truncated inverse of fact 710f3a7e2925744b, proof §1, as follows.
../fact_graph/facts/3079f11ab880c409.md:288:the conjugate of that fact's Fredholm-invertible outgoing form:
../fact_graph/facts/3079f11ab880c409.md:322:## 2. Derivation of the transpose, with both radiation signs
../fact_graph/facts/3079f11ab880c409.md:325:\(\bar v_\lambda\) is outgoing. Apply the bilinear Green identity to
../fact_graph/facts/3079f11ab880c409.md:337:both \(w\) and \(\bar v_\lambda\) are outgoing. One must not replace
../fact_graph/facts/3079f11ab880c409.md:352:observation variation gives exactly (3). In the outgoing bilinear
../fact_graph/facts/3079f11ab880c409.md:358:## 3. The phase constraint forces a single constant
../fact_graph/facts/3079f11ab880c409.md:388:## 4. Cauchy propagation through the entire connected shell
../fact_graph/facts/3079f11ab880c409.md:411:## 5. The observation jump determines the density completely
../fact_graph/facts/3079f11ab880c409.md:447:## 6. Duality gives range closure, without an inverse assertion
../fact_graph/facts/3079f11ab880c409.md:453:Hilbert space, its orthogonal projection onto the orthogonal complement
../fact_graph/facts/3079f11ab880c409.md:468:in the exact range, or a right inverse. Positive-gap smoothing of the
../fact_graph/facts/3079f11ab880c409.md:471:## 7. Full radiation and the strictly positive off-root compatibility
../fact_graph/facts/3079f11ab880c409.md:481:assume that \(U=p+s_D\) is outgoing.
../fact_graph/facts/3079f11ab880c409.md:483:For smooth \(f,g\) on \(\Sigma\), apply the bilinear Green identity
../fact_graph/facts/3079f11ab880c409.md:484:to \(E_B^+f,E_B^+g\) in the truncated exterior. Its outgoing-outgoing
../fact_graph/facts/3079f11ab880c409.md:502:If the right side is zero, outgoing Rellich uniqueness makes \(w=0\)
../fact_graph/facts/3079f11ab880c409.md:543:## 8. Original incident work and the naive root-density error
../fact_graph/facts/3079f11ab880c409.md:545:On \(G_B\), the actual scattered field \(s_D\) is outgoing and has
../fact_graph/facts/3079f11ab880c409.md:552:This is an identity for the one fixed field \(U_D\). The expression
../fact_graph/facts/3079f11ab880c409.md:562:shell, the bilinear Green identity for \(\bar U,w\), with fluid
../fact_graph/facts/3079f11ab880c409.md:570:whole exterior of \(B\), \(w\) is outgoing, so
../fact_graph/facts/3079f11ab880c409.md:576:## 9. What the result decides
../fact_graph/facts/3079f11ab880c409.md:580:exactly one continuous defect for the fixed observation wall, and either
../fact_graph/facts/3079f11ab880c409.md:587:parameter member. The real inverse function theorem at one of its
../fact_graph/facts/3079f11ab880c409.md:596:a quantitative inverse and nonlinear budget after it, is not part of
../fact_graph/facts/3079f11ab880c409.md:601:## intuition
../fact_graph/facts/3079f11ab880c409.md:602:One complete A36 theorem: fixed-wall annihilators are exactly the real multiples of i(Q-Lambda^-T); full real observation motion removes this defect exactly when Im(conjugate(Q)Lambda^-T) is not identically zero. This submission preserves the entire frozen author statement and proof byte-for-byte, including their historical AUTHOR_UNVERIFIED headers. No physical phase realization, quantitative inverse, nonlinear iteration, or original pair is asserted. Direct accepted dependencies are used only at their full-exterior analytic/Green and FF4 scopes.
../fact_graph/facts/edce6d1507222d53.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:18:(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
../fact_graph/facts/edce6d1507222d53.md:32:Define the two outgoing fields, their complete wall traces, normal
../fact_graph/facts/edce6d1507222d53.md:55:1. Complete source and Green convention.
../fact_graph/facts/edce6d1507222d53.md:56:For any outgoing Helmholtz solution v in G with smooth complete wall
../fact_graph/facts/edce6d1507222d53.md:68:For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
../fact_graph/facts/edce6d1507222d53.md:104:In particular cancellation of Kp in the mixed Green form does not delete
../fact_graph/facts/edce6d1507222d53.md:129:The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
../fact_graph/facts/edce6d1507222d53.md:135:This bound is at fixed geometry and frequency; no smallness relative to
../fact_graph/facts/edce6d1507222d53.md:169:inverse as xi=rho exp(i phi). Define
../fact_graph/facts/edce6d1507222d53.md:218:fixed actual field and geometry, the following bounds hold:
../fact_graph/facts/edce6d1507222d53.md:239:Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:303:specified here. Neither is a real-frequency interior inverse.
../fact_graph/facts/edce6d1507222d53.md:310:In (2.9), pp.104–105, outgoing means
../fact_graph/facts/edce6d1507222d53.md:319:pp.116–117, give the interior/exterior Green representations, with
../fact_graph/facts/edce6d1507222d53.md:346:function through every Sobolev order. Smooth outgoing data for a general
../fact_graph/facts/edce6d1507222d53.md:355:For a C^2 Helmholtz solution on a ball, Green representation against
../fact_graph/facts/edce6d1507222d53.md:370:An outgoing solution outside it equals its double-minus-single layer on
../fact_graph/facts/edce6d1507222d53.md:388:of Green's identity gives
../fact_graph/facts/edce6d1507222d53.md:390:so the same argument gives outgoing Dirichlet uniqueness.
../fact_graph/facts/edce6d1507222d53.md:396:obtained by Green on a large truncation with a small ball around x
../fact_graph/facts/edce6d1507222d53.md:398:outgoing-outgoing flux tends to zero by the Sommerfeld condition.
../fact_graph/facts/edce6d1507222d53.md:399:All later far-field differentiations are of fixed compact-surface
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:423:and $s$ outgoing. The material-outward unit normal is $\nu$, and
../fact_graph/facts/edce6d1507222d53.md:471:The two outgoing derivatives of the SAME scattered field are
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:532:Let $v$ be any smooth outgoing Helmholtz solution in this one original
../fact_graph/facts/edce6d1507222d53.md:534:centered far field $F_{v,o}$. Direct Green identities give
../fact_graph/facts/edce6d1507222d53.md:557:The part of the outer Green flux containing $\overline p$ equals
../fact_graph/facts/edce6d1507222d53.md:563:To verify the sign, the outgoing exterior representation is
../fact_graph/facts/edce6d1507222d53.md:579:Applying Green with the entire plane produces precisely the negative of
../fact_graph/facts/edce6d1507222d53.md:580:this expression in the outer flux. The outgoing/incoming part involving
../fact_graph/facts/edce6d1507222d53.md:595:by differentiating (2.2) on a fixed enclosing surface; all its densities
../fact_graph/facts/edce6d1507222d53.md:596:are smooth and fixed.
../fact_graph/facts/edce6d1507222d53.md:614:giving (2.3). For x in the material, the exterior Green representation of s is zero.
../fact_graph/facts/edce6d1507222d53.md:638:Any resonant nullspace of that trace remains; the physical $q$ is fixed
../fact_graph/facts/edce6d1507222d53.md:642:their own $q_j$. Equality of $F$ identifies their outgoing layer fields
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:827:For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives
../fact_graph/facts/edce6d1507222d53.md:934:The field \(v_{DK}=\mathcal D KU\) is outgoing because
../fact_graph/facts/edce6d1507222d53.md:982:by Green inside the original material, since the entire field $P=Kp$
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1030:outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1157:An outgoing Helmholtz field cannot have that property. On a small ball
../fact_graph/facts/edce6d1507222d53.md:1173:of \(G\), contradicting outgoing decay. For completeness, interior
../fact_graph/facts/edce6d1507222d53.md:1174:analyticity follows directly from Green representation on a small ball:
../fact_graph/facts/edce6d1507222d53.md:1225:using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
../fact_graph/facts/edce6d1507222d53.md:1243:inverse flow gives equality of the rotated and original material.
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1295:uniformly with the derivatives used here. The leading $Q$ is a fixed
../fact_graph/facts/edce6d1507222d53.md:1334:Define the exact local source mismatch of the two ACTUAL outgoing fields
../fact_graph/facts/edce6d1507222d53.md:1349:outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
../fact_graph/facts/edce6d1507222d53.md:1400:sufficiently small $s>0$, depending on this actual fixed field,
../fact_graph/facts/edce6d1507222d53.md:1471:For this fixed two-dimensional outgoing span a finite boundary-to-far
../fact_graph/facts/edce6d1507222d53.md:1473:Defining that constant from the inverse radiation matrix would be
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1522:where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
../fact_graph/facts/edce6d1507222d53.md:1523:map with normal $\nu$. This map is well defined at the fixed real $k$
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1714:e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
../fact_graph/facts/edce6d1507222d53.md:1753:s below a fixed positive threshold. This proves the stated constants,
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition
../fact_graph/facts/710f3a7e2925744b.md:10:## statement
../fact_graph/facts/710f3a7e2925744b.md:11:# Physical conormal transverse zeros and one complete residual descent
../fact_graph/facts/710f3a7e2925744b.md:20:## Definitions
../fact_graph/facts/710f3a7e2925744b.md:27:s_D is outgoing. The full complex FF4 convention is
../fact_graph/facts/710f3a7e2925744b.md:36:fixed open patch P, and σ on the complete Σ, define
../fact_graph/facts/710f3a7e2925744b.md:38:This uses the fixed reference area on Σ.
../fact_graph/facts/710f3a7e2925744b.md:40:For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
../fact_graph/facts/710f3a7e2925744b.md:42:Let v be the outgoing solution on G of
../fact_graph/facts/710f3a7e2925744b.md:57:outgoing boundary solutions are understood in this class. Surface-source
../fact_graph/facts/710f3a7e2925744b.md:72:norms. A scalar norm is absolute value. No Frobenius inverse bound is
../fact_graph/facts/710f3a7e2925744b.md:73:claimed. For fixed compact wall patches, C^j is the sum of sup norms
../fact_graph/facts/710f3a7e2925744b.md:74:of induced covariant derivatives through j; fixed smooth charts give
../fact_graph/facts/710f3a7e2925744b.md:88:ambient diffeomorphisms in fixed disjoint collars. These extensions
../fact_graph/facts/710f3a7e2925744b.md:95:outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
../fact_graph/facts/710f3a7e2925744b.md:105:For the fixed-reference-area objective the adjoint on a deformed
../fact_graph/facts/710f3a7e2925744b.md:119:## A. Exact physical consumer
../fact_graph/facts/710f3a7e2925744b.md:126:K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
../fact_graph/facts/710f3a7e2925744b.md:133:surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.
../fact_graph/facts/710f3a7e2925744b.md:135:## B. A specified one-port realization of A's source hypothesis
../fact_graph/facts/710f3a7e2925744b.md:141:Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
../fact_graph/facts/710f3a7e2925744b.md:164:extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
../fact_graph/facts/710f3a7e2925744b.md:169:For the pulled-back full outgoing bilinear form
../fact_graph/facts/710f3a7e2925744b.md:173:Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
../fact_graph/facts/710f3a7e2925744b.md:176:outgoing extension beyond S_Rcut. Small complex s are used only in the
../fact_graph/facts/710f3a7e2925744b.md:177:holomorphic coefficient family J_s,A_s and its fixed-space inverse;
../fact_graph/facts/710f3a7e2925744b.md:194:An inverse of D0+Λhalf is always the full energy inverse X'→X;
../fact_graph/facts/710f3a7e2925744b.md:202:For each fixed ε and all sufficiently small h>0 there is a unique small
../fact_graph/facts/710f3a7e2925744b.md:208:For every compact K in S_L\{y} and each fixed integer j≥0,
../fact_graph/facts/710f3a7e2925744b.md:209:∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.
../fact_graph/facts/710f3a7e2925744b.md:217:For the already fixed small ε, the actual finite-h conormal has a transverse
../fact_graph/facts/710f3a7e2925744b.md:222:## C. An independently paid non-spherical observation family
../fact_graph/facts/710f3a7e2925744b.md:234:## D. Endpoint scope, including accepted reference uniqueness
../fact_graph/facts/710f3a7e2925744b.md:237:bound on the amount of decrease, no uniform inverse or Taylor remainder,
../fact_graph/facts/710f3a7e2925744b.md:240:Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
../fact_graph/facts/710f3a7e2925744b.md:250:that equality of all complex FF4 values for the fixed coefficient-one
../fact_graph/facts/710f3a7e2925744b.md:256:to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
../fact_graph/facts/710f3a7e2925744b.md:275:## E. Combined physical conclusion
../fact_graph/facts/710f3a7e2925744b.md:281:one such fixed body, the complete non-spherical observation walls in C
../fact_graph/facts/710f3a7e2925744b.md:283:Consequently a fixed real smooth direction and every sufficiently small
../fact_graph/facts/710f3a7e2925744b.md:296:## proof
../fact_graph/facts/710f3a7e2925744b.md:297:# Complete physical source and descent proof
../fact_graph/facts/710f3a7e2925744b.md:311:## 1. Fixed outgoing problems, notation, and the scalar cavity complement
../fact_graph/facts/710f3a7e2925744b.md:319:For a sphere of radius Rcut the complete outgoing multiplier in degree l is
../fact_graph/facts/710f3a7e2925744b.md:323:The finite outgoing formula
../fact_graph/facts/710f3a7e2925744b.md:326:follows by inserting the finite inverse-power ansatz in the radial ODE.
../fact_graph/facts/710f3a7e2925744b.md:327:Its large-l expansion at fixed z, with fixed z derivatives, gives
../fact_graph/facts/710f3a7e2925744b.md:329:One can obtain the uniform remainder by factoring the highest inverse
../fact_graph/facts/710f3a7e2925744b.md:332:O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
../fact_graph/facts/710f3a7e2925744b.md:333:derivative estimates. The reciprocal outgoing denominators have
../fact_graph/facts/710f3a7e2925744b.md:336:Consequently the outgoing-minus-Laplace DtN is compact
../fact_graph/facts/710f3a7e2925744b.md:341:constant with zero trace, a contradiction. Mass and the outgoing
../fact_graph/facts/710f3a7e2925744b.md:343:subspaces are therefore Fredholm of index zero. The imaginary energy
../fact_graph/facts/710f3a7e2925744b.md:344:identity of a homogeneous outgoing zero-wall field sets every exterior
../fact_graph/facts/710f3a7e2925744b.md:347:fixed full outgoing inverse at every real k, including possible interior
../fact_graph/facts/710f3a7e2925744b.md:364:with a sphere minus one disk. Angular radial changes in a fixed cap chart
../fact_graph/facts/710f3a7e2925744b.md:376:This proves global invertibility of the ambient map, with a smooth inverse.
../fact_graph/facts/710f3a7e2925744b.md:389:H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.
../fact_graph/facts/710f3a7e2925744b.md:402:vector and vanishes. The exterior block vanishes by outgoing uniqueness.
../fact_graph/facts/710f3a7e2925744b.md:403:Fredholm index zero gives an inverse. If the W_h inverse norms were
../fact_graph/facts/710f3a7e2925744b.md:405:weak limit, and test against every fixed W_0 vector. The limit is zero.
../fact_graph/facts/710f3a7e2925744b.md:408:converge to zero. This proves a uniform complementary inverse.
../fact_graph/facts/710f3a7e2925744b.md:409:A fixed small complex s ball follows by a form-norm Neumann series.
../fact_graph/facts/710f3a7e2925744b.md:412:## 2. Exact Schur tuning and the same original load
../fact_graph/facts/710f3a7e2925744b.md:415:O(h²)-area cap including its rounded rim. The fixed-sphere trace estimate
../fact_graph/facts/710f3a7e2925744b.md:418:The full complementary inverse therefore gives
../fact_graph/facts/710f3a7e2925744b.md:423:Differentiating the fixed-space lift equation is legitimate on the
../fact_graph/facts/710f3a7e2925744b.md:437:|R_h(s)|≤Cs² and |R_h'(s)|≤C|s|. For fixed ε, Aε is finite and
../fact_graph/facts/710f3a7e2925744b.md:441:real root s_h=O(h³). The derivative remains nonzero on a small fixed
../fact_graph/facts/710f3a7e2925744b.md:455:Outside all forcing and the material, the lift is outgoing. The
../fact_graph/facts/710f3a7e2925744b.md:465:If Z_h vanished, the lift would be homogeneous outgoing on the full
../fact_graph/facts/710f3a7e2925744b.md:469:W_0⊂W_h. Its complementary residual is the outer-cap functional
../fact_graph/facts/710f3a7e2925744b.md:473:the complementary field, whose coefficient in U_h is one.
../fact_graph/facts/710f3a7e2925744b.md:475:## 3. Relative transmission, all modes, and tuning stability
../fact_graph/facts/710f3a7e2925744b.md:484:For every homogeneous outgoing receiver solution u with arbitrary
../fact_graph/facts/710f3a7e2925744b.md:496:homogeneous exterior equation with the full outgoing truncation.
../fact_graph/facts/710f3a7e2925744b.md:504:For complex |s|≤c0h² the fixed-space lift is holomorphic and
../fact_graph/facts/710f3a7e2925744b.md:508:coefficients differ from identity by O(h²), and their scaled fixed
../fact_graph/facts/710f3a7e2925744b.md:514:Take β_h=μ/h-C_* with C_* fixed and sufficiently large. Multiply by the
../fact_graph/facts/710f3a7e2925744b.md:531:The L¹ bound follows by the receiver extension and the fixed-sphere L⁴
../fact_graph/facts/710f3a7e2925744b.md:553:beyond the fixed outer sphere with a bounded extension, has squared
../fact_graph/facts/710f3a7e2925744b.md:566:On a fixed positive tube slice, compact trace convergence and local
../fact_graph/facts/710f3a7e2925744b.md:595:receiving half-space and each fixed tube segment. The far cutoff escapes
../fact_graph/facts/710f3a7e2925744b.md:599:by the operator estimate. On a fixed negative slice the remaining
../fact_graph/facts/710f3a7e2925744b.md:607:fixed scaled disk. The actual sphere is a C¹-small graph there. The
../fact_graph/facts/710f3a7e2925744b.md:622:## 4. Complete physical coefficients and actual wall convergence
../fact_graph/facts/710f3a7e2925744b.md:629:The first series is smooth with all fixed derivatives on separated
../fact_graph/facts/710f3a7e2925744b.md:637:t_h^(-1)f_h→mP_y^∞ in every fixed C^j(S²),
../fact_graph/facts/710f3a7e2925744b.md:640:full outgoing expansion and continuation, contradicting its boundary
../fact_graph/facts/710f3a7e2925744b.md:644:For the outgoing Dirichlet Green function of B_L, its far field in x is
../fact_graph/facts/710f3a7e2925744b.md:649:also by the full exterior Green representation and its bilinear symmetry.
../fact_graph/facts/710f3a7e2925744b.md:650:It is consistent with the FF4 Green/source convention in accepted
../fact_graph/facts/710f3a7e2925744b.md:660:In the scalar case the elementary inverse bound is
../fact_graph/facts/710f3a7e2925744b.md:667:and the complementary trace has L¹ size O(h³). Its support has diameter
../fact_graph/facts/710f3a7e2925744b.md:672:For a compact K⊂S_L\{y}, the true fluid conormal of P_ζ and any fixed
../fact_graph/facts/710f3a7e2925744b.md:675:its boundary limit, gives for every fixed j
../fact_graph/facts/710f3a7e2925744b.md:682:## 5. The local kernel, source regularity, and two scaled zeros
../fact_graph/facts/710f3a7e2925744b.md:719:and compact smooth forcing away from it. The full outgoing inverse
../fact_graph/facts/710f3a7e2925744b.md:726:kernel. Indeed bilinear Green symmetry makes the DtN transpose symmetric.
../fact_graph/facts/710f3a7e2925744b.md:727:The outgoing flux form identifies its anti-Hermitian part with the Gram
../fact_graph/facts/710f3a7e2925744b.md:731:Taking the two boundary normal derivatives in the Green identity gives
../fact_graph/facts/710f3a7e2925744b.md:749:The same shell argument supplies any fixed higher off-diagonal
../fact_graph/facts/710f3a7e2925744b.md:759:joint strict condition open, so a fixed dense enumeration can select
../fact_graph/facts/710f3a7e2925744b.md:769:the imaginary coefficient multiplying the inverse-cube real kernel
../fact_graph/facts/710f3a7e2925744b.md:787:strictly into itself. Their unique fixed points give two transverse
../fact_graph/facts/710f3a7e2925744b.md:795:Now hold ε fixed. Let F_(h,ε) be the map in (5.3) with the limiting
../fact_graph/facts/710f3a7e2925744b.md:805:h when an earlier ε error was already fixed.
../fact_graph/facts/710f3a7e2925744b.md:815:## 6. Exact variations and the moving adjoint source
../fact_graph/facts/710f3a7e2925744b.md:817:Fix one finite-h body, or more generally any fixed legal D and Σ in S.A.
../fact_graph/facts/710f3a7e2925744b.md:818:The complete truncated outgoing weak problem on the fixed fluid domain
../fact_graph/facts/710f3a7e2925744b.md:819:has an inverse by §1. Pulling a fixed smooth graph curve back to this
../fact_graph/facts/710f3a7e2925744b.md:821:inverse perturbation proves C² dependence in H¹; local boundary elliptic
../fact_graph/facts/710f3a7e2925744b.md:822:estimates in fixed smooth charts give all traces needed below.
../fact_graph/facts/710f3a7e2925744b.md:824:full outgoing DtN H^(1/2)→H^(-1/2) under a fixed smooth graph family.
../fact_graph/facts/710f3a7e2925744b.md:825:All constants may depend on this fixed positive-h geometry.
../fact_graph/facts/710f3a7e2925744b.md:827:The adjoint is S_Σ conjugate(T) minus its full outgoing Γ-Dirichlet
../fact_graph/facts/710f3a7e2925744b.md:829:For an outgoing homogeneous w with trace f on Γ, split the bilinear
../fact_graph/facts/710f3a7e2925744b.md:830:Green identity at Σ. The fluid-outward inner normal is -n and the
../fact_graph/facts/710f3a7e2925744b.md:831:outgoing/outgoing infinity Wronskian vanishes, giving
../fact_graph/facts/710f3a7e2925744b.md:837:is fixed, w and a2 are outgoing. Twice differentiating the actual
../fact_graph/facts/710f3a7e2925744b.md:881:## 7. The real Hessian symbol and division through the actual zero
../fact_graph/facts/710f3a7e2925744b.md:894:Let ΛΓ=Rop+iIop denote real and imaginary kernels. Green reciprocity
../fact_graph/facts/710f3a7e2925744b.md:928:any fixed inverse power. The lower symbol terms yield O(N^(-2)).
../fact_graph/facts/710f3a7e2925744b.md:929:This works with a finite sufficiently large N, which is then fixed.
../fact_graph/facts/710f3a7e2925744b.md:955:## 8. Connected fluid, the entire observation jump, and the contradiction
../fact_graph/facts/710f3a7e2925744b.md:972:Continuation stops at Σ. Its exterior outgoing trace is
../fact_graph/facts/710f3a7e2925744b.md:976:Green's identity for U on the whole Ω gives
../fact_graph/facts/710f3a7e2925744b.md:984:As a normalization check, the homogeneous outgoing field with trace
../fact_graph/facts/710f3a7e2925744b.md:997:## 9. A finite legal step and the non-spherical energy margin
../fact_graph/facts/710f3a7e2925744b.md:1004:If both vanish, §8 supplies a fixed smooth material-only direction
../fact_graph/facts/710f3a7e2925744b.md:1007:Extend the selected controls using fixed normal collars to compactly
../fact_graph/facts/710f3a7e2925744b.md:1009:finite C¹ bounds controlled by the corresponding fixed C¹ graph norms.
../fact_graph/facts/710f3a7e2925744b.md:1012:body, the zero, and any oscillation integer N have been fixed. Impose
../fact_graph/facts/710f3a7e2925744b.md:1020:The actual fixed-geometry Taylor expansion from §6 now gives a decrease:
../fact_graph/facts/710f3a7e2925744b.md:1031:outgoing formula by its conjugate makes this a polynomial in z^(-2):
../fact_graph/facts/710f3a7e2925744b.md:1048:The outgoing decay of the fixed finite-h s_D permits ℛ with |s_D|≤1/2.
../fact_graph/facts/710f3a7e2925744b.md:1053:the surface Jacobian are continuous. The full outgoing map on these
../fact_graph/facts/710f3a7e2925744b.md:1054:surfaces is continuous H^(1/2)→H^(-1/2) by the pullback inverse and
../fact_graph/facts/710f3a7e2925744b.md:1063:## 10. Endpoint audit and exact local diagnostic
../fact_graph/facts/710f3a7e2925744b.md:1074:Directions, inverse norms and Taylor constants may deteriorate. If the
../fact_graph/facts/710f3a7e2925744b.md:1083:* a transverse zero with quantitative inverse-Jacobian and C¹-conormal
../fact_graph/facts/710f3a7e2925744b.md:1085:* actual complete source/load/Gram estimates and forward/adjoint inverse
../fact_graph/facts/710f3a7e2925744b.md:1088:  trace regularity, fixed-area comparisons and Taylor remainders;
../fact_graph/facts/710f3a7e2925744b.md:1091:The present proof pays these only locally at one fixed body and one
../fact_graph/facts/710f3a7e2925744b.md:1093:also tends to zero, so a fixed absolute negative energy margin is not
../fact_graph/facts/710f3a7e2925744b.md:1097:Use accepted fact_id c9b870abbc056ca4 at the fixed sphere S_ℛ and the
../fact_graph/facts/710f3a7e2925744b.md:1137:## intuition

exec
/bin/bash -lc 'ls -la ../fact_graph' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
total 12
drwxr-xr-x  3 ddd ddd 4096 Oct 11 00:18 .
drwxr-xr-x 33 ddd ddd 4096 Oct 22 15:13 ..
drwxr-xr-x  2 ddd ddd 4096 Oct 22 14:51 facts

 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put

codex
The cited facts support the fixed-domain scattering and Green identities within the scope claimed. I’m now checking the new uniform estimate through the tubes and receiver; it is essential to the claimed exponential cost bound.

exec
/bin/bash -lc "sed -n '1,238p' ../fact_graph/facts/3079f11ab880c409.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 3079f11ab880c409
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [710f3a7e2925744b, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete-wall range closure for the prescribed balanced phase controls

Worker stage11a, round36 / A36. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete candidate proposition.
No native verification gate is assigned or invoked. All assertions below
are conclusions of the accompanying author proof, not newly accepted facts.

## Fixed actual objects and pairing

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing geometry, and retain
the coefficient-one plane \(p(x)=\exp(ikd\cdot x)\). A legal CB material
is a nonempty bounded path-connected open subset of \(\mathbb R^3\) with
compact, connected, smooth, embedded, one-sided complete boundary and
connected complete own exterior. Let \(D\) be such an actual material,
\(\Gamma=\partial D\), and \(G_D=\mathbb R^3\setminus\overline D\).
Its actual sound-soft field is \(U=p+s_D\), where
\((\Delta+k^2)U=0\) on all \(G_D\), \(U|_\Gamma=0\), and \(s_D\)
is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
\(q=\partial_\nu U\).

Let \(B\) be any legal CB material with \(\overline D\Subset B\), put
\(\Sigma=\partial B\), and assume the entire shell
\(\Omega=B\setminus\overline D\) is connected. Its boundary normals are
\(-\nu\) on \(\Gamma\) and \(N\) on \(\Sigma\), with \(N\) pointing
out of \(B\). Set
\[
T=U|_\Sigma,\qquad Q=\partial_NU|_\Sigma.
\]
The wall \(\Sigma\) is an observation surface; it is not inserted into
the scattering problem defining \(U\). All surfaces and surface measures
are complete physical surfaces. No second matched body is hypothesized.

Choose any nonempty relatively compact open subset \(O\) of \(\Gamma\)
on which \(q\) never vanishes. It need not be connected. Define
\[
\mathcal R_O=\{r\in C_c^\infty(O;\mathbb R):\int_\Gamma r\,dS=0\}.
\]
Extend \(r/\bar q\) by zero off \(O\); its support is compact inside
\(O\), so this is smooth on the whole \(\Gamma\). Every zero of \(q\)
outside \(O\) remains in the problem.

Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
with trace \(g\) on \(\Gamma\), and
\(E_D^-g=\overline{E_D^+\bar g}\) for its incoming counterpart.
Use \(E_B^\pm\) analogously on \(G_B=\mathbb R^3\setminus\overline B\),
and define the complete DtN maps
\[
\Lambda^\pm f=\partial_NE_B^\pm f|_\Sigma,
\qquad \Lambda^-f=\overline{\Lambda^+\bar f}.
\]
They map \(H^{1/2}(\Sigma)\) to \(H^{-1/2}(\Sigma)\). Incoming means
the conjugate of an outgoing field. The FF4 convention for any outgoing
field \(w\) is
\[
w(R\theta)=\frac{e^{ikR}}{4\pi R}F_w(\theta)+O(R^{-2}).
\]

The target is the complete real Hilbert space
\(Y=H^{1/2}(\Sigma;\mathbb C)_{\mathbb R}\). Surface Sobolev norms use
the weights \((1+\lambda_j)^s\) of the area-orthonormal eigenbasis of
\(-\Delta_\Sigma\). Identify its real dual with
\(H^{-1/2}(\Sigma;\mathbb C)\) by
\[
[f,\lambda]_{\mathbb R}
 =\operatorname{Re}\langle f,\bar\lambda\rangle_\Sigma,
\]
where the bracket on the right extends the **bilinear** area integral.
For smooth data this is \(\operatorname{Re}\int_\Sigma f\bar\lambda\).

For real smooth \(h\) on the complete \(\Gamma\), \(r\in\mathcal R_O\),
and real smooth \(\sigma\) on the complete \(\Sigma\), define
\[
K(h,r)=\gamma_\Sigma E_D^+[-qh+i r/\bar q],\qquad
L(h,r,\sigma)=K(h,r)+Q\sigma.                         \tag{1}
\]
The \(r\) variable is the specified enlarged mathematical control
space. Its physical nonlinear realization is not a premise or a conclusion.

## Exact adjoint and the single candidate annihilator

For \(\lambda\in H^{-1/2}(\Sigma)\), let \(v_\lambda\) be the incoming
surface-source solution on \(G_D\) satisfying
\[
(\Delta+k^2)v_\lambda=-\lambda\delta_\Sigma,\qquad
v_\lambda|_\Gamma=0.
\]
It is locally \(H^1\), is homogeneous on each side of \(\Sigma\), and
has same-normal jumps
\[
[v_\lambda]_{\rm out-in}=0,\qquad
[\partial_Nv_\lambda]_{\rm out-in}=-\lambda.           \tag{2}
\]
Set \(a_\lambda=\partial_\nu v_\lambda|_\Gamma\), a smooth function
because the source and \(\Gamma\) are separated. The exact real transpose is
\[
\begin{split}
[L(h,r,\sigma),\lambda]_{\mathbb R}
={}&-\int_\Gamma h\operatorname{Re}(q\bar a_\lambda)
 +\int_O r\operatorname{Im}(a_\lambda/q)\\
 &+\operatorname{Re}\langle Q\sigma,\bar\lambda\rangle_\Sigma.
\end{split}                                                       \tag{3}
\]

Define the actual smooth functions and real functional
\[
\lambda_* = i(Q-\Lambda^-T),\qquad
\ell_*(f)=[f,\lambda_*]_{\mathbb R},\qquad
\delta_* =\operatorname{Im}(\bar Q\Lambda^-T)
          =-\operatorname{Im}(Q\Lambda^+\bar T).         \tag{4}
\]
Then \(\lambda_*\ne0\). The complete annihilators are exactly
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}K
       =\mathbb R\lambda_*,                             \tag{5}
\]
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}L
 =\begin{cases}
   \mathbb R\lambda_*,&\delta_*\equiv0\text{ on all }\Sigma,\\
   \{0\},&\delta_*\not\equiv0.
  \end{cases}                                          \tag{6}
\]
In particular, no additional continuous annihilator comes from any
conormal zero, wall handle, shell resonance, or unused part of either wall.
This refers to the stated complete topology and control space.

More explicitly, every annihilator of \(K\) has a single real constant
\(c\) such that
\[
a_\lambda=i c q\quad\hbox{on }O,\qquad
v_\lambda=i c U\quad\hbox{throughout }\Omega,\qquad
\lambda=c\lambda_* .                                  \tag{7}
\]
The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
its source is \(-\bar\lambda\delta_\Sigma\), its shell value is
\(-ic\bar U\), and its jump is \(-\bar\lambda\). Continuation of the
locked field stops at \(\Sigma\); (2) determines its exterior extension.

## Complete range closures and the actual correction residual

In \(Y\),
\[
\overline{\operatorname{Ran}K}=\ker\ell_*,\qquad
\overline{\operatorname{Ran}L}
 =\begin{cases}
   \ker\ell_*,&\delta_*\equiv0,\\
   Y,&\delta_*\not\equiv0.
  \end{cases}                                          \tag{8}
\]
The same formulas hold for the closure of these smooth-control ranges in
\(H^t(\Sigma;\mathbb C)_{\mathbb R}\) for every real \(t\le1/2\),
including \(L^2\). No stronger spatial topology is asserted here.

Let
\[
\mathcal P(T)=\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2. \tag{9}
\]
It is strictly positive when \(T\ne0\). The exact off-root identities are
\[
\ell_*(T)=-\mathcal P(T),\qquad
\ell_*(L(h,r,\sigma))=\int_\Sigma\sigma\delta_* .       \tag{10}
\]
Consequently, if \(T\ne0\) and \(\delta_*\equiv0\), the actual Newton
target \(-T\) is outside even the closure of the full range, and
\[
\operatorname{dist}_{Y}(-T,\overline{\operatorname{Ran}L})
 =\frac{\mathcal P(T)}{\|\lambda_*\|_{H^{-1/2}(\Sigma)}}>0. \tag{11}
\]
Every exact solution of \(L(h,r,\sigma)=-T\) would have to obey
\[
\int_\Sigma\sigma\delta_*=\mathcal P(T).                \tag{12}
\]
The same scalar equality holds in the limit for any sequence approximating
\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
\[
\sigma_0=\mathcal P(T)\delta_*/\int_\Sigma\delta_*^2.
\]
Then \(-T-Q\sigma_0\in\overline{\operatorname{Ran}K}\). This gives
qualitative approximation, with no bound on the inner controls.

The incident-plane work and the whole exterior DtN are explicit. With
\(p_\Sigma=p|_\Sigma\) and
\[
j_p=\partial_Np-\Lambda^+p_\Sigma,
\]
one has
\[
Q=j_p+\Lambda^+T,\quad
\lambda_*=i\{j_p+(\Lambda^+-\Lambda^-)T\},\quad
\operatorname{Im}\int_\Sigma\bar T j_p=-\mathcal P(T).  \tag{13}
\]
Thus the original coefficient-one incident work has not been replaced by
a free density or suppressed by an outgoing assumption on \(U\).

For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
has the precise off-root error
\[
[W,iQ]_{\mathbb R}
 =\operatorname{Im}\int_\Sigma\bar T\Lambda^+W
 =\operatorname{Im}\int_\Sigma W\Lambda^+\bar T.         \tag{14}
\]
The correction \(-i\Lambda^-T\) in (4) cancels exactly this term.

At \(T=0\), \(\lambda_*=iQ\ne0\), \(\delta_*=0\), and
\[
\overline{\operatorname{Ran}L}
 =\{f\in Y:\operatorname{Im}\int_\Sigma f\bar Q=0\}.  \tag{15}
\]
This is the one real flux compatibility at an exact root, stated only
conditionally on such a root. No existence of an enclosing zero wall is
asserted.

## Actual-body instantiation and scope

One may freeze any sufficiently small but strictly positive member of the
actual original-plane family of accepted fact **710f3a7e2925744b**, part B.
Around either of its transverse conormal zeros there is a small deleted
chart disk with no other zero; a relatively compact annulus there supplies
\(O\). The argument works for every \(D\) and \(O\) above and does not
require the transverse-zero construction beyond this instantiation.

This determines the continuous compatibility of the specified enlarged
space. It proves no closed range, bounded inverse, analytic-width estimate,
physical realization of all \(r\), summable geometric cost, nonlinear
correction, or original counterpair. The survival condition in (6) is an
exact criterion, not a claim that it always holds or always fails off root.


exec
/bin/bash -lc "sed -n '311,451p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Fixed outgoing problems, notation, and the scalar cavity complement

We use bilinear forms without conjugation when defining the Schur scalar.
When deriving energy estimates we insert a conjugated test. All matrix
norms that might appear are operator norms; the constructed Schur object
is a scalar, so the rejected multidimensional Frobenius estimate is not
used.

For a sphere of radius Rcut the complete outgoing multiplier in degree l is
λ_l=k(h_l^(1))'(kRcut)/h_l^(1)(kRcut).
The j_l,y_l Wronskian gives nonzero denominators and
Im λ_l=1/(k Rcut² |h_l^(1)(kRcut)|²)>0.
The finite outgoing formula
h_l^(1)(z)=(-i)^(l+1)e^(iz)z^(-1)
 Σ_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j
follows by inserting the finite inverse-power ansatz in the radial ODE.
Its large-l expansion at fixed z, with fixed z derivatives, gives
λ_l=-(l+1)/Rcut+O((l+1)^(-1)).
One can obtain the uniform remainder by factoring the highest inverse
power: the remaining finite sum has coefficients (-iz)^m/m! times
Π_(a=0)^(m-1) 2(l-a)/(2l-a), which approach those of exp(-iz), with
O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
derivative estimates. The reciprocal outgoing denominators have
factorial decay.

Consequently the outgoing-minus-Laplace DtN is compact
H^(1/2)→H^(-1/2). On ambient H¹(B_Rcut),
Q(u)=∫|∇u|²-〈Λ_Lap u,conjugate(u)〉
controls ||u||_(H¹)²: otherwise a normalized sequence has vanishing
gradient and outer trace, and compact L² convergence makes its limit a
constant with zero trace, a contradiction. Mass and the outgoing
DtN correction are compact forms. Restrictions to closed zero-material
subspaces are therefore Fredholm of index zero. The imaginary energy
identity of a homogeneous outgoing zero-wall field sets every exterior
spherical coefficient to zero. Constant-coefficient unique continuation
then makes the field zero on its connected own fluid. This supplies the
fixed full outgoing inverse at every real k, including possible interior
Dirichlet eigenvalues. It also supplies full, untruncated far-field maps.

For the smoothed one-port material, mδ≤min and |mδ-min|≤δ follow from
concavity and the zero mean of the smoothing variables. Its partial
derivatives are nonnegative, sum to one, and involve only coordinates
within 2δ of the minimum. At separated minima the affine averaging leaves
the minimum unchanged. The cutoff part of Gtube prevents an opening at
the negative pole. In its transition zone the transverse squared distance
in the shell is bounded below independently of h, so it cannot be active.
Only one spherical constraint and the cylindrical constraint can be
simultaneously active. At each of their edges the spherical gradient has
a uniformly nonzero axial component and the cylindrical gradient is
transverse. No positive convex combination can vanish. Thus the complete
rounded zero level is a compact smooth embedded one-sided boundary.

For completeness, the unrounded shell is the product of an interval
with a sphere minus one disk. Angular radial changes in a fixed cap chart
make the cap independent of shell radius. This surface-with-boundary is
a disk. In a two-constraint corner chart the two constraint values are
coordinates. Translation along (1,1) increases both the minimum and its
smoothed version at unit speed. Their zero graphs differ by at most δ;
interpolating the translation to the identity outside the corner collar
is a homeomorphism carrying one material to the other. Thus the rounded
material is connected and its boundary double has genus zero. The cavity,
positive cylindrical passage, and infinite exterior remain connected;
rounding enlarges the fluid by these same attached corner collars.

For |s| small, ||DTs-I||<1/2 and the equation x=y-(Ts(x)-x) is a contraction.
This proves global invertibility of the ambient map, with a smooth inverse.
It moves both the inner wall and its junction coherently and is identity
near S_L. All legality statements therefore hold at each positive h.

The function φ in S.md has L² norm one, is positive in B_R, and solves
-Δφ=k²φ with zero boundary. Its value at zero is its smooth limit
k/sqrt(2πR). The identity
∫B_R(|∇u|²-k²|u|²)=∫B_R φ²|∇(u/φ)|²
for compactly supported smooth u establishes the lower spectral bound by
density. Equality has one-dimensional kernel: applying the identity to
interior cutoffs of a zero-energy minimizer, or equivalently testing its
weak equation against φ times cutoffs of u/φ, gives ∇(u/φ)=0 in every
interior compact set. Connectedness gives a multiple of φ. Compact
H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.

At h=0 the ambient zero-material space is the direct sum of H¹_0(B_R)
and the exterior-of-B_L zero-trace space up to S_Rcut. It is contained in
V_h because the rounded material lies inside the closed shell. Every
H¹-bounded sequence in V_h has a weak limit zero throughout the shell:
compact sets away from the single axis are eventually material, and the
axis has measure zero. Ambient H¹ membership enforces the zero traces
on both limiting spheres. Moment-zero sequences have moment-zero limits.

The restriction of B_0 to W_0 is injective. The cavity block has had its
entire one-dimensional kernel removed; a restricted null vector also pairs
to zero with φ by its eigenfunction identity, so it is a full kernel
vector and vanishes. The exterior block vanishes by outgoing uniqueness.
Fredholm index zero gives an inverse. If the W_h inverse norms were
unbounded, take unit approximate null vectors, pass to the just-described
weak limit, and test against every fixed W_0 vector. The limit is zero.
Testing the approximate equation against the conjugated vector then
contradicts coercivity of Q, since its compact mass and boundary terms
converge to zero. This proves a uniform complementary inverse.
A fixed small complex s ball follows by a form-norm Neumann series.
Only the single complete ground-state direction was removed.

## 2. Exact Schur tuning and the same original load

At s=0, B_0(φ,t)=∫S_R q* t for t in V_h. The trace is supported in an
O(h²)-area cap including its rounded rim. The fixed-sphere trace estimate
H¹→H^(1/2)→L⁴ yields
|B_0(φ,t)|≤C h^(3/2)||t||_(H¹).
The full complementary inverse therefore gives
||w_0-φ||_(H¹)≤C h^(3/2).
Since ℓ(w_0)=1 and B_0(w_0,W_h)=0,
Z_h(0)=B_0(w_0,φ)=B_0(φ,w_0-φ)=O(h³).

Differentiating the fixed-space lift equation is legitimate on the
complex s ball. Both lift derivatives have zero moment, giving the exact
formula Z_h'(s)=B_s'(w_s,w_s). Second derivatives are uniformly bounded.
At zero, replacement of both lifts by φ costs O(h^(3/2)).
For the real radial velocity V_s(x)=Rχ(|x|)x/|x|, expand the derivative
of J_s and A_s. For two Helmholtz fields u,v its volume integrand is the
divergence of
V_s(∇u·∇v-k²uv)-(V_s·∇u)∇v-(V_s·∇v)∇u.
At a zero-Dirichlet cavity wall the flux is
-(V_s·n)∂n u∂n v. Hence
Z_h'(0)=-R q*² |S_R|+O(h^(3/2))=-2k²+O(h^(3/2)).
In particular the real derivative stays away from zero.

Write Re Z_h(s)=Re Z_h(0)+L_h s+R_h(s), with L_h→-2k²,
|R_h(s)|≤Cs² and |R_h'(s)|≤C|s|. For fixed ε, Aε is finite and
t_h² Aε=o(h³). The map
s↦L_h^(-1)(t_h²Aε-Re Z_h(0)-R_h(s))
is invariant and contracting on |s|≤Cε h³ for small h. It gives the exact
real root s_h=O(h³). The derivative remains nonzero on a small fixed
s interval, giving uniqueness there. No second eigenvalue constraint
has been imposed.

Let L_p(t)=〈(∂r-Λ_(S_Rcut))p,t〉 be the actual unit-plane load.
Let v_h in W_h solve B_s(v_h,t)=L_p(t) for all t in W_h.
The physical total field has exactly the decomposition
U_h=α_h w_s^phys+v_h^phys, Z_h α_h=L_p(w_s)=b_h.
Every test t in V_h decomposes as ℓ(t)w_s plus a vector in W_h, so
B_s(w_s,t)=Z_hℓ(t).
After the real change of variables this is the full volume source

exec
/bin/bash -lc "sed -n '239,291p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.


exec
/bin/bash -lc "rg -n 'a57548fcb044f7fd|stage11n41|six retuning|toroidal housing|e_mass,m|M_TV,m' ../fact_graph/facts" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/be009316fe50f7a8.md:142:   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
../fact_graph/facts/be009316fe50f7a8.md:160:No rate for e_mass,m relative to h² is claimed. The finite design,
../fact_graph/facts/be009316fe50f7a8.md:401:all the inner endpoints. This will support the six retuning controls.
../fact_graph/facts/be009316fe50f7a8.md:449:toroidal housing, agreeing near its wall with
../fact_graph/facts/be009316fe50f7a8.md:1006: sup_h max_j||μ_(h,j)||_TV=M_TV,m<∞,
../fact_graph/facts/be009316fe50f7a8.md:1078: e_mass,m(h)=max_j ∑_p |μ_(h,j)(aperture p)-r_(p,j)|→0,
../fact_graph/facts/be009316fe50f7a8.md:1079: e_H(h)=sqrt(3)[K_Y,0 e_mass,m(h)+K_Y,1 d_h M_TV,m].        (8.5)
../fact_graph/facts/be009316fe50f7a8.md:1258:the cell modulus e_mass,m(h) relative to h². Shrinking h at fixed
../fact_graph/facts/be009316fe50f7a8.md:1279:One fixed inward toroidal housing supports a complete target-adapted three-moment physical source. The unchanged proof couples the full original-plane approximation to actual protected degree-one conormal zero charts on the same finite positive-h body, and explicitly excludes a residual/reach or nonlinear correction budget and an exact CB pair.

exec
/bin/bash -lc "sed -n '1,205p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: be009316fe50f7a8
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
glossary_introduces: {}
external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
---

## statement
# Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.

## proof
# Complete author proof attempt

execution_backend: PHAROS. stage11r2b, round32.
**AUTHOR_UNVERIFIED.** Definitions and quantifiers are in S.md. All
arguments below belong to this one candidate, not to separately
accepted lemmas. No gate is authorized in this task.

## 1. The actual target domain and its fixed observation norm

The meridional section of B is a disk of radius a=8/k centered at
(R0,0), R0=32/k, separated from the rotation axis. This gives a bounded
connected solid torus with analytic embedded boundary. Its complement
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary
piece is real analytic through that piece. The result is grounded by
Ma, Qian, Wu, Zhang, *Symmetry of hypersurfaces with symmetric boundary*,
arXiv:2211.06836v2, Theorem 4.6 and its Definitions 4.4–4.5; its primary
linear proof is Morrey, *Multiple Integrals in the Calculus of
Variations*, §6.6, particularly (6.6.24)–(6.6.40).

exec
/bin/bash -lc "sed -n '451,485p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
After the real change of variables this is the full volume source
-L_k w_s^phys=Z_h (φ/J_s)∘Ts^(-1), supported in Ts(B_R).
The lift is not a homogeneous exterior field throughout the cavity.

Outside all forcing and the material, the lift is outgoing. The
bilinear Wronskian of this lift and p on S_Rcut equals its FF4 far field
at -d, namely 4π f_h(-d), where f_h is its ordinary far field. Therefore
b_h=4π f_h(-d).
Testing the preceding moment identity against conjugate(w_s) uses
ℓ(conjugate(w_s))=1 and yields
Im Z_h=-k∫S²|f_h|².
This is the whole radiation Gram; the coefficient is k in ordinary
normalization, or k/(16π²) in FF4. Thus
Z_h=Re Z_h-ik G_h, G_h=||f_h||_2².
If Z_h vanished, the lift would be homogeneous outgoing on the full
connected fluid with zero wall and unit moment, contradicting uniqueness.

The filled-ball total field V, zero extended inside B_L, is a member of
W_0⊂W_h. Its complementary residual is the outer-cap functional
∫S_L g0 t, because Ts is identity there. Consequently
||v_h^phys-V||_(H¹(B_Rcut))≤C h^(3/2)
and its S_L trace has L¹ norm ≤Ch³. These are absolute estimates on
the complementary field, whose coefficient in U_h is one.

## 3. Relative transmission, all modes, and tuning stability

This section pays the estimate needed before multiplication by α_h.
Use dimensionless z=kx and fix Mcut>4. Cut the exact reference cylinder
at axial distances Mcut h from the two poles. The between-cut length is
l_h=1-2Mcut h. The receiver consists of the terminal stub, the entire rounded
outer junction, and the complete exterior up to S_Rcut. Ts is identity
on the receiver.

For every homogeneous outgoing receiver solution u with arbitrary
admissible disk trace and zero material trace, its sesquilinear form

codex
The phase-chart calculation, four-dimensional leading range, and far-field projection inequality are consistent so far. I also found a related toroidal construction in the fact graph. I’m checking whether it supplies the seed data used here, especially the tuning root and geometric bounds.

exec
/bin/bash -lc "sed -n '615,805p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '365,535p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For two cavity eigenfunctions, the variation integrand is the
divergence of
V(∇φ_i·∇φ_j-k²φ_iφ_j)-(V·∇φ_i)∇φ_j-(V·∇φ_j)∇φ_i.
Its boundary flux is -(V·n_K0)∂_nφ_i∂_nφ_j. Replacing the lifts
by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
real derivative at zero tends to

 u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)

This is invertible onto Sym_3: its matrix in the basis T_α is the
negative constant -R³q0² times the Gram of the six functions
Y^TT_αY in L²(χdω). A quadratic form zero on an open spherical
patch is zero on the whole sphere by analyticity, and its values
on the coordinate axes and their pairwise sums determine all its
coefficients. That Gram is positive definite.

For every bounded real symmetric target A the contraction

 u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
 L_h=D_u Re Z(h,0),  ||R_h(u)||≤C|u|²,

maps a ball |u|≤C_Ah³ into itself and contracts there for all small
h. The inverse of L_h is uniformly bounded at the fixed design,
and t_h²=o(h³). Therefore there is the same actual real root

 Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)

This tunes the opened outgoing problem, not a second closed-cavity
eigenvalue equation. Its ball is contained in |u|≤c h² for small h.

## 5. Exact source, original load, full radiation and background

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the
Hermitian pairing. This is an operator-norm statement.

Extend V=U_C by zero into C. It belongs to W_0⊂W_h and T_u is
identity on its nonzero support. Its complementary residual is
the complete outer-aperture trace functional ∫_ΓC(∂_νV)t. The fixed
smooth torus H¹→L⁴ trace estimate and cap area O(h²) give dual
norm O(h^(3/2)). The full complementary inverse thus implies

 ||v_h^phys-V||_H1≤Ch^(3/2),
 ||Tr_ΓC v_h^phys||_L1≤Ch³.                               (5.4)

The second bound uses Hölder on the full aperture trace and the
same ambient H¹ estimate; V has zero Γ_C trace. Outside C the
difference is exactly P applied to that trace. Equations (1.4)
therefore give ||v_h^phys-V||_Y≤C K_Y,0 h³. In particular the full
background, not just three coefficients, is controlled.

## 6. Complete receiver energy and curved relative transmission

Work in dimensionless coordinates, where the tube equation is
(Δ_z+1)w=0. Constants may depend on k and the fixed finite routing.
For this section r_p=ℓ_ph(1+β_ph). Fix M>4 and cut tube p at
s=M r_p and s=ℓ_p-M r_p in its fixed straight end collars. One
receiver consists of **all** outer stubs, all rounded outer mouths,
and the entire exterior of C up to S_T. It is not a collection of
independent terminal impedances.

The receiver energy is explicitly **sesquilinear**, linear in its
first argument:

 a_rec^E(v,w)=∫_rec(∇v·∇conjugate(w)-v conjugate(w))
          -<Λ_dim Tr v,conjugate(Tr w)>.                  (6.1)

Λ_dim is the dimensionless complete outgoing DtN on the truncation
sphere. This is B_rec(v,conjugate(w)), not B_rec(v,w). The bilinear
Schur convention in (4.1) is not used for a quadratic energy.
There is no artificial cut boundary term in (6.1).

For every homogeneous outgoing receiver solution, with arbitrary
admissible complex traces on its artificial cuts and zero material
trace, one has for all sufficiently small h

 Re a_rec^E(w,w)≥c||w||_H1(rec)².                         (6.2)

Here is the full compactness proof in the toroidal receiver. Reflect
across each straight cut into a further strip of length r_p and
cut off in a second strip. Transverse Poincare bounds the cutoff
cost r_p^-2||w||² by its transverse energy, giving a uniform ambient
H¹ extension, zero beyond those strips inside C. If (6.2) failed,
normalize receiver solutions to H¹ norm one and pass to a weak
ambient limit. It has zero trace on Γ_C away from the finitely
many mouth points, and is zero in the interior of C. It solves the
homogeneous outgoing exterior problem away from those points.
For a point, a cutoff in a ball of radius s has gradient-square
integral O(s); use such cutoffs on smooth tests and then H¹ density
to remove every point from the weak equation. Thus the limit is
a zero-wall outgoing solution on all G_C, and is zero by §4.
Compact mass and outgoing-minus-Laplace boundary terms then tend
to zero. The positive gradient plus Laplace outer energy controls
the receiver H¹ norm: it controls the ambient extension by §4,
and the extension gradient costs at most a fixed multiple of the
receiver gradient by the strip estimate. This contradicts the
normalized unit norm and proves (6.2).

This explicit conjugation is the repair required by the complete
n35 reader. Without it, replacing w by iw reverses a bilinear
quadratic form and makes a positive inequality impossible. Nothing
in the argument restricts physical cut data to real values.

For the three lifts, |u|≤ch², the inlet flux magnitudes are O(h³).
Indeed φ_j=0 outside the cavity and (4.2) bounds the field there
by Ch^(3/2) in H¹. Rescale a straight inlet strip by r_p and values
by r_p. Transverse Poincare bounds the full scaled H¹ norm. Local
homogeneous elliptic estimates up to the smooth zero side wall
bound the value/conormal pairing on a smaller strip, which scales
back as r_p³. This uses all transverse modes. The physical
coefficients are Euclidean on these strips even for complex u,
because the controls are supported away from every channel.

Put

 B_h=μ/h-C_*,  b_(p,h)=B_h/(ℓ_p-2Mr_p),
 wgt_p(s)=exp(b_(p,h)(s-Mr_p)).

All weights equal one at the inlet cuts and equal exp(B_h) at
the receiver. Choose the fixed C_* sufficiently large, depending
on the finite curves, M and the compact β box, that

 b_(p,h)=μ/r_p-O(1),       μ/r_p-b_(p,h)≥c_*>0.            (6.3)

The positive deficit c_* can dominate the fixed curvature bounds.
Use a relatively parallel normal frame E_i along each γ_p, defined
by E_i'=-(γ_p''·E_i)γ_p'. Differentiation verifies its orthonormality.
The disk section is rotation invariant, and the exact tube metric is
diag(g_p²,r_p²,r_p²), g_p=1-r_p c_p(s)·t, |t|<1. No torsion
coefficient has been dropped.

Test the homogeneous equation with wgt² times the conjugated field
in the tubes and with exp(2B_h) times its conjugate in the receiver.
The conormals cancel at the common interfaces. With W=wgt w the
axial energy is g_p^-1|∂_sW|²-b_(p,h)²g_p^-1|W|²; the other
terms are g_p r_p^-2|∇_tW|²-g_p|W|², with the measure factor r_p².
Transverse Poincare, g_p=1+O(r_p), and (6.3) leave a positive axial
term, the nonnegative transverse excess, and c h^-1|W|². The
O(r_p) threshold perturbation is O(1/h) and is paid by c_*; it
does not impose exp(ε/h) loss. Apply (6.2) to the entire receiver.
The inlet flux bound O(h³) gives

 ∑||wgt_p w_j||_L2(tube p)²≤Ch⁴,
 ||w_j||_H1(rec)≤Ch^(3/2)e^-μ/h,
 ||Tr_ΓC w_j||_L1≤Ch³e^-μ/h.                              (6.4)

The final bound uses the uniform receiver extension, the fixed Γ_C
L⁴ trace bound and total aperture area O(h²). The full exterior
interaction of all mouths occurs in (6.2)–(6.4). These estimates

 succeeded in 0ms:
Im∫_ΓC conjugate(g)∂_{ν_C}W=0. Since W=V+Pg and the full outgoing
flux is Im∫conjugate(g)Λ_Cg=k||(Pg)^∞||², (2.2) gives

 Im(c0*b^0)+k c0*G^0c0=0.                                (2.3)

All terms use the same g, actual V and exterior P. The thin-layer
nonresonance proved the independent phases; the optical identity
itself follows from the actual layer field, including every mode.

## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)

in the full field/far-field operator norm to any requested accuracy.

For this finite list choose two caps about ±e3 whose closed doubled
charts miss every ξ_p; choose r_m in (0,1/4) still smaller. Choose a
third nonempty open cavity patch whose closure misses those caps and
all the inner endpoints. This will support the six retuning controls.
No fixed lower bound on these patch sizes as m changes is asserted.

The reference ball K0 fits in C. The formula
j1(z)=(sin z-z cos z)/z² puts z1 between π and 3π/2<5. A ball
centered on the core circle with radius z1/k lies in the distance-b
tube about that circle, with at least b-R>2/k margin.
C\closure(K0) is connected. For example, a path in the torus that
meets K0 can be moved onto a small surrounding spherical collar
contained in C; that collar is connected. Its open interior paths
can then be perturbed as needed.

Use dimensionless coordinates z=kx. At each specified endpoint take
a short fixed straight segment normal to its wall, directed through
the material. They can be chosen in disjoint neighborhoods, missing
the protected cavity patches. Connect the remaining segment ends by
polygonal arcs in k(C\closure(K0)). Perturb finitely many vertices in
small open boxes. Intersection of two nonadjacent one-dimensional
segments in three dimensions imposes a proper lower-dimensional
condition. There are finitely many such conditions, and their union
does not fill the vertex box. This selects disjoint embedded arcs,
also avoiding the protected neighborhoods. Smooth their corners at
a sufficiently small fixed scale, preserving the straight ends,
and reparameterize by arclength. Compactness gives positive mutual
clearances, positive distances from unintended walls, and positive
tubular radii. Denote these curves by γ_p and their lengths by ℓ_p.

Let μ² be the disk ground eigenvalue and ψ1 its positive normalized
eigenfunction. On the disk energy trace space E, the sum of the
complete tube and half-space energies is the positive form D0+Λ_H,
where D0=sqrt(-Δ_disk) and Λ_H is the DtN of the zero-extended trace
in a half-space. Define

 f_in=(D0+Λ_H)^-1 1,  A_in=<f_in,ψ1>,
 f_out=(D0+Λ_H)^-1(2μψ1),
 η_cell=A_in∫ f_out=2μ A_in²,  γ=-q0 η_cell/k³.             (3.3)

Section 7 proves A_in>0 and the cell law; hence γ>0. After the
actual finite route lengths are fixed choose

 β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (3.4)

Every β_p is finite. Fix a compact box about these values. Drill
dimensionless radii ℓ_p h(1+β_p h), positive for all sufficiently
small h uniformly on the box. These are the only channels used.

Here is a full smooth construction. Take material-positive defining
functions G_in=(|z-kx0|²-z1²)/(2z1) and a smooth G_C for the solid
toroidal housing, agreeing near its wall with
[(kb)²-(sqrt((z·e1)²+(z·e2)²)-kR0)²-(z·e3)²]/(2kb).
It is smooth near C, which is
separated from the rotation axis, and can be extended to a smooth
strictly negative function outside a larger toroidal neighborhood.
It has no additional zero. Around each extended γ_p take
G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)), extending it to a large
strictly positive value outside its fixed tubular neighborhood with
cutoffs in squared distance. The extensions through both walls
prevent an artificial tube cap. Define

 Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)

where m_s is min convolved with a fixed even nonnegative smooth
product probability density supported in (-s,s) in each coordinate.
Concavity and zero mean give m_s≤min, |m_s-min|≤s. Its partial
derivatives are nonnegative and sum to one; it agrees with the
unique active affine coordinate when the gaps exceed 2s.
Only a wall function and its one tube function can be active at a
corner. The wall gradient has a nonzero axial component in the
straight normal end collar, whereas the tube gradient is transverse.
Their positive convex combination cannot vanish. At a single active
constraint its gradient is nonzero. This proves a smooth embedded
one-sided full wall, with Dhat_h in k(C\closure(K0)).

The unrounded wall is a torus with m disks removed and a sphere with
m disks removed, joined by m annuli. It is connected, with Euler
characteristic (0-m)+(2-m)=2-2m, so genus m. In a corner the two
active defining functions are independent coordinates. Translation
in their (1,1) direction increases min and its mollification at unit
speed; their zero graphs differ by at most h²/100. A cutoff
translation identifies the rounded and cornered surfaces locally,
so this topology is preserved. Every nonempty bounded material
component has boundary, and its adjacent component is locally
constant along a connected one-sided wall. Hence there is exactly
one material component. It is path connected because it is open.
The cavity, all channels, and the connected exterior of C are joined
through positive openings, proving connected own fluid. Inside B
the complete layer Ω is connected and joins those same channels,
so B\closure(D_h) is connected as well.

Choose χ≥0, smooth and positive on a smaller part of the protected
third cavity patch. For a Frobenius-orthonormal basis T_α of Sym_3,
use f_u(ω)=χ(ω)∑_(α=1)^6 u_α Y(ω)^T T_αY(ω). A radial cutoff
near the cavity defines the ambient map

 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,

equal to the identity outside that patch collar. Its derivative is
within 1/2 of the identity for small |u|, and the contraction
x=y-(T_u(x)-x) proves global invertibility. It is identity near all
tubes, junctions, Γ_C and both polar charts. The actual body is
D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
condition and closure(D_(h,u))⊂closure(C)⊂B. In particular the outer
gap is at least δ, independently of m and h.

## 4. Complete complementary inverse and real outgoing Schur root

Fix an outer truncation sphere S_T containing the whole torus and
all constructions. All following spaces are subspaces of the one
ambient H¹(B_T), with its usual norm. Put

 V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
 ℓ_j(v)=∫_K0 φ_j v,       W_h=∩_(j=1)^3 ker ℓ_j in V_h.

The bilinear pullback form, with **no conjugation**, is

 B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
 J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)

Boundary duality in (4.1) is bilinear. Energy tests below explicitly
insert conjugation. Λ_T is the complete outgoing DtN, with every
spherical multiplier k(h_l^(1))'(kT)/h_l^(1)(kT).

We first justify the entire closed-cavity complement. The radial
transform v(r)=r u_l(r) gives -v''+l(l+1)r^-2v=λv on (0,R), with
the regular zero condition at zero and v(R)=0. At l=0 the eigenvalues
are (nπ/R)². The first l=1 zero z1 lies in (π,3π/2); there are no
earlier zeros because sin z-z cos z stays positive up to π and its
first subsequent zero is the first root of tan z=z. It is simple by
the ODE, and its eigenfunction is positive before that zero. The
l≥2 radial form is strictly larger than the l=1 form, due to the
strictly positive potential increment [l(l+1)-2]/r². Higher l=1
radial eigenvalues are strictly larger by the one-dimensional
Dirichlet Sturm problem. The l=0 first eigenvalue is smaller and its
second larger since π<z1<2π. Thus the complete k² kernel is exactly

exec
/bin/bash -lc "sed -n '1130,1215p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
closed charts |s|≤r_m. Every aperture, rounding region and control
support misses these patches and a fixed collar inside the cavity.
The wall there is exactly the reference sphere, with material
normal ν_Dh=-ω.

In the reference variables, (4.2), (5.4) and (8.7) give

 ||t_h U_Dh∘T_(u_h)-∑_j c_j^m φ_j||_H1(B_T)
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (9.1)

Indeed t_hα_h stays bounded, w_j-φ_j=O(h^(3/2)), the coefficient
difference is e_c,m, and v_h has uniformly bounded H¹ norm. The
maps T_(u_h) are identity on the protected collar. There the
difference in (9.1) solves the homogeneous Helmholtz equation and
has zero trace on the same fixed smooth spherical wall: U_Dh is
the actual homogeneous total field, and each φ_j solves that
equation on the cavity side. Local Dirichlet regularity on nested
fixed patches upgrades (9.1) to an H^s bound for each fixed s.
For example flatten the fixed wall, apply the H² estimate with a
cutoff on the larger patch, then differentiate tangentially and
use the equation for the normal derivatives; iteration gives
the stated finite-s bounds. Sobolev embedding at s large enough
controls the normal trace and one tangential derivative. This is
a local boundary estimate with constants depending on the fixed
protected patch, not an inference of normal convergence from H¹
without a PDE.

Since ∂_{ν_Dh}φ_j=-q0Y_j on these patches and c^m=ρ_m(1,i,0),
we obtain

 ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)
       ≤C_m(h^(3/2)+e_c,m(h)+t_h)=:e_q,m(h)→0,             (9.2)

with a_m=-q0ρ_m sqrt(3/(4π))>0. This proves (S2) for the actual
material conormal with its correct inward-to-cavity sign.

Choose h small enough that e_q,m(h)≤a_m r_m/16, and identify C
with R². Write t_h q_h∘Ψ_±=a_m s+E_h(s). The map
s↦-E_h(s)/a_m takes the closed radius-r_m/4 disk into the
radius-r_m/16 disk and has derivative norm at most r_m/16<1/16.
The contraction theorem gives a zero there. On the full radius-r_m
disk, a_m I+D E_h has smallest singular value at least a_m/2.
For s,t in that disk, integration along the straight segment gives
|a_m(s-t)+E_h(s)-E_h(t)|≥(a_m-||D E_h||)|s-t|; hence the zero
is unique in the chart. Its actual q_h derivative has smallest
singular value at least a_m/(2t_h). Since Ψ_± is a smooth chart
immersion, this is rank two on the actual wall.

On r_m/2≤|s|≤r_m,
|t_h q_h|≥a_m r_m/2-a_m r_m/16≥a_m r_m/4.
For s=r(cosθ,sinθ), the error value is at most a_m r/8 and its
θ derivative at most a_m r/16. Therefore

 Im(conjugate(t_hq_h)∂_θ(t_hq_h))
       ≥(1-1/8-1/16-1/128)a_m²r²,
 |t_hq_h|²≤(1+1/8)²a_m²r².

Their quotient is greater than 1/2. This proves the local argument
derivative in (S3). Homotopy through a_m s+τ E_h(s), 0≤τ≤1,
never crosses zero on a circle in this annulus, so its winding is
one. The two chart orientations on the sphere are opposite; no
contradictory nonzero total index on the closed wall is asserted.
The nonzero annulus, its positive physical radii, and the derivative
margin are all on the very same D_h as the residual (8.9).

We record geometric scales rather than silently treating h→0 as
a legal compact limit. For this frozen finite routing choose a
positive clearance less than all curve tubular radii, mutual curve
distances, distances from protected pieces, and straight end lengths.
For h sufficiently small, all radii r_p(h) lie between
ℓ_p h/2 and 3ℓ_p h/2, are below a fixed fraction of that clearance,
and the rounding width h²/100 is a small fraction of every radius.
The complete wall gradients in (3.5) are bounded below at zero:
on single active pieces this is a fixed wall or tube bound, and
at the normal junctions the two gradients have an angle bounded
away from opposition. The fixed mollifier has first derivatives
bounded and second derivatives O(h^-2); the original tube Hessian
is O(h^-1). Thus all principal curvatures of the smoothed wall
are bounded by C_m k h^-2 in physical units.

For completeness this local curvature bound is combined with
separation, rather than used alone to assert reach. Away from a
single prescribed corner or one smooth surface piece, distinct
parts of the finite construction have separation at least c_m h:
distinct routes and distant wall pieces have a fixed separation;
opposite sides of one tube have separation comparable to its

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc "sed -n '275,310p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

## proof
# Complete physical source and descent proof

Execution backend PHAROS. Worker stage11n, 2026-10-22.
One whole gate candidate. The statement is S.md.
The complete independent reconstruction of stage11a is carried internally
in Sections 1–10 below; its immutable original and the b18 original are
preserved separately. Statement-level norms and definitions are those
explicitly specified in this packet's S.md.
Every new assertion below is internal to this one candidate. The n27/n29
and b17/b18 manuscripts are provenance and objects audited, never accepted
predecessors. The native accepted inputs actually used are
2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
c9b870abbc056ca4 for the endpoint boundary only.


exec
/bin/bash -lc "sed -n '1210,1245p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For completeness this local curvature bound is combined with
separation, rather than used alone to assert reach. Away from a
single prescribed corner or one smooth surface piece, distinct
parts of the finite construction have separation at least c_m h:
distinct routes and distant wall pieces have a fixed separation;
opposite sides of one tube have separation comparable to its
radius; the only shrinking wall/tube encounters are its specified
normal corner charts. In each such corner chart rescaling by h²
gives a graph with uniformly bounded second derivative and a
gradient lower bound; the two active coordinates remain uniformly
independent. A smaller fixed graph disk in these scaled charts
has injective normal coordinates for distances c_m h². The same
holds on the fixed sphere, torus and tubular pieces. If two normal
segments from nonlocal pieces intersected at smaller distance,
their basepoints would be within 2c_m h², contradicting the
separation just described. Within a local graph the mean-value
estimate for its Lipschitz normal, after reducing c_m, precludes
such an intersection. This gives a complete normal tubular radius
at least c_m h²/k. The retuning is identity at all junctions and
tubes and is O(h³) in C² on a fixed protected patch, so the same
conclusion holds, with a reduced c_m, at u_h(A_m).

The constants c_m may be made smaller to cover all finite local
charts. They are positive at this design, not asserted uniform
over m. The following is the actual simultaneous ledger:

| Quantity | Bound at the same finite design and positive h |
|---|---|
| Complete residual and FF4 difference | Q_m+E_m(h), (8.4)–(8.9) |
| Outer gap to ∂B | at least δ, independent of m,h |
| Observation real collar and complex width | K,η fixed before m,h |
| Smallest physical channel radius | at least c_m h/k |
| Physical rounding scale | h²/(100k) |
| Complete wall normal tubular radius | at least c_m h²/k |
| Polar chart physical radius | Rr_m, independent of h |
| Normalized actual conormal error | e_q,m(h), (9.2) |

codex
The remaining issue is source completeness. The proof imports the small tuning-root bound and whole-wall tubular-radius bound from the unsigned seed, beyond the explicitly conditional estimates (I1)–(I3). I’ll record these as gaps. The related signed fact may supply a repair, but the submission needs to identify and cite the same construction.

exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..10063caca7423e760e9b9f7d57e2ba22b4900531
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
+        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
+      },
+      {
+        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
+        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
+      },
+      {
+        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
+        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..10063caca7423e760e9b9f7d57e2ba22b4900531
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
+        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
+      },
+      {
+        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
+        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
+      },
+      {
+        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
+        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
      },
      {
        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
      },
      {
        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..10063caca7423e760e9b9f7d57e2ba22b4900531
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
+        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
+      },
+      {
+        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
+        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
+      },
+      {
+        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
+        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
+}

codex
{
  "verification_report": {
    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
      },
      {
        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
      },
      {
        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..10063caca7423e760e9b9f7d57e2ba22b4900531
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
+        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
+      },
+      {
+        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
+        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
+      },
+      {
+        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
+        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
+}

tokens used
101,190
{
  "verification_report": {
    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
      },
      {
        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
      },
      {
        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
}
