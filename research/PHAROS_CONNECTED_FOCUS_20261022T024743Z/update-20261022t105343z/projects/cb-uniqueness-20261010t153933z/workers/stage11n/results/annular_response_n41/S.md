# Actual annular response and the unpaid target tail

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
