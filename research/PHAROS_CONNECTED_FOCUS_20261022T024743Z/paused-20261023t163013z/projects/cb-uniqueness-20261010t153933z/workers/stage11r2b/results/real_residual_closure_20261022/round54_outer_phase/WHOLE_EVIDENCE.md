# R54 complete actual outer phase author packet

AUTHOR_UNVERIFIED. No gate. Numerical values are evidence only, not proof premises.

<!-- BEGIN S.md -->
# R54 — actual outer phase occupancy: source reduction and persistent barriers

execution_backend: PHAROS. Worker stage11r2b.
Status: AUTHOR_UNVERIFIED. One whole author result and one explicitly
noncertified numerical diagnostic. No fact_submit is authorized or made.
The result does not certify an outer phase entry on the frozen first
output or on a new initial member. It identifies the exact missing
original-field tests and a geometric obstruction that the numerical
original-field probe suggests is relevant.

## Fixed experiment and actual objects

Fix k>0 and d in S² before geometry, and p(x)=exp(ik d·x) with
coefficient one. A legal CB material is a nonempty bounded path-connected
open set with compact connected embedded one-sided C∞ boundary and
connected own exterior. For such a material E, U_E=p+s_E is its complete
sound-soft total field; s_E is outgoing and

 s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Normals point from material into fluid. All boundary densities below
are scalar normal derivatives, not densities multiplied by area.
Retain A={50/k<|x|<52/k}, Aplus={46/k<|x|<54/k},
X=H²(A;C)⊕H²(S²;C), and Yplus=H²(Aplus;C)⊕H²(S²;C),
with full complex FF4 in the second component and the unchanged native
Cartesian/covariant derivative norms.

Choose an orthonormal frame e3=d and put R=32/k, r=8/k,

 B0={(sqrt(x1²+x2²)-R)²+x3²<r²},
 Y0(θ,φ)=((R+r cosθ)cosφ,(R+r cosθ)sinφ,r sinθ),
 J0=r(R+r cosθ), H0=1/r+cosθ/(R+r cosθ),
 T(x1,x2,x3)=(-x1,-x2,x3).

Both angles are modulo 2π. Let Σ0=∂B0. Let f be exactly the complete
nonzero real finite Fourier polynomial fixed in fact_id
ac6edaca56e3ddfa §4, before n,h; f(θ,φ+π)=-f(θ,φ).
No Fourier coefficient is replaced or dropped. The full graph is
Y_a=Y0+a f ν0, the corresponding material is B_a, and

 Q_a(θ,φ)=(∂ν_a U_Ba)(Y_a(θ,φ)), q0=Q_0,
 P0(θ)=p(Y0)=exp(i8 sinθ).

The ambient extension is the native complete-wall cutoff map, identity
outside |x|<44/k. Let E0^+ and Λ0^+ be the complete outgoing exterior
Dirichlet solver and its material-normal derivative on Σ0. Incoming
Λ0^- is defined with the same normal. Let ℱ0 be the complete FF4 map of
E0^+, γ=k/(16π²), and

 T_rad=(Λ0^+-Λ0^-)/(2i)=γℱ0*ℱ0.

The adjoint uses the physical area J0 dθdφ. A phase entry means an actual
transverse zero of Q_a, or an embedded smooth closed curve in {Q_a≠0}
whose orientation satisfies Im(dQ_a/Q_a)(curve velocity)>0 everywhere.
All other zeros remain in the physical field.

## Author result

1. The exact original source is

 q0(θ)=ik sinθ P0(θ)-Λ0^+P0(θ).                         (S1)

It is independent of φ, analytic and not identically zero. Its zeros
are finitely many meridional points of finite orders, giving entire
azimuthal zero circles. None is a transverse surface zero. The
conjugate-reflection shortcut is false: the actual identity is

 q0(-θ)-conjugate(q0(θ))=-2i T_rad(conjugate(P0))(θ),      (S2)
 <conjugate(P0),T_rad conjugate(P0)> = γ||ℱ0 conjugate(P0)||²_2>0.

In particular the omitted correction in (S2) is not identically zero.
This is an identity of the original physical field, using a reflected
mathematical trace, not a second physical illumination.

2. There are a0>0 and finite C_q,C_2, fixed from B0,f and the complete
outer inverse before n,h, such that

 ||Q_a-q0||C1≤C_q |a|,
 ||Q_a-q0-a Q_1||C1≤C_2 a²,     |a|≤a0,
 Q_1=-Λ0^+(f q0)-H0 f q0.                              (S3)

Write the entire profile as f=Σ_{m odd, |m|≤M}f_m(θ)e^(imφ);
its meridional coefficients retain every selected Fourier term.
Rotational covariance defines the complete modal DtN Λ_m by
Λ0^+(g(θ)e^(imφ))=(Λ_m g)(θ)e^(imφ). Then

 Q_1=Σ_{m odd, |m|≤M}[-Λ_m(f_m q0)-H0 f_m q0]e^(imφ).   (S4)

No meridional or outgoing mode is truncated by this expression.
The exact finite-a symmetry is Q_a(θ,φ+π)=Q_-a(θ,φ), not
Q_a(θ,φ+π)=-Q_a(θ,φ). The nonlinear conormal has all higher
orders; on the local analytic parameter disk its Taylor coefficient
of order j has only |m|≤jM and m≡j mod 2. All these coefficients are
retained in Q_a. Local analyticity does not assert that the already
frozen amplitude lies in the smaller disk of native 60541.

3. On B0 a strict phase cycle exists if and only if q0 is nowhere zero
and, for one sign σ∈{1,-1},

 inf_θ σ Im(conjugate(q0)q0')>0.                        (S5)

If q0 has any zero, every zero-free component has a single-valued
phase, so no strict cycle exists on B0. If q0 is nowhere zero, define

 m0=min|q0|>0, ω0=Im(q0'/q0), w0=(2π)^-1∫_0^(2π)ω0∈Z.

For any a satisfying ||Q_a-q0||∞<m0/2, Q_a has no zeros, and its
phase period on a closed curve is 2πw0 times that curve's meridional
degree. Thus w0=0 excludes every strict phase cycle at that a.

There is a stronger stable obstruction even when w0≠0. Take a phase
lift ψ0 on the real meridional cover, ψ0'=ω0 and
ψ0(θ+2π)=ψ0(θ)+2πw0. Write σ=sign(w0) and
ψhat(t)=ψ0(σt). If some u<v<u+2π satisfy

 Δ=ψhat(u)-ψhat(v)>0,                                 (S6)

then every a with

 ||Q_a-q0||∞<m0/2,
 4||Q_a-q0||∞/m0<Δ                                    (S7)

has neither a transverse zero nor ANY strictly increasing-phase
closed curve. A curve need not be embedded for this exclusion.
This is a barrier for the actual conormal, not an arbitrary prescribed
map. Nonzero degree does not pay (S5) or bypass (S6).

Conversely, if the actual (S5) is certified with positive margins,
(S3) pays it on a fixed meridian for all sufficiently small |a|.
Reparameterization can then make phase speed constant. A reversal
or zero of phase speed on a fixed smooth loop cannot be removed by
a smooth orientation-preserving reparameterization.

4. Here is the exact zero-splitting test, covering every finite order
of a possible original zero. Suppose, at an ACTUAL zero θz,

 q0(θz+x)=c x^r_z+O(x^(r_z+1)), c≠0, r_z≥1,
 h(φ)=Q_1(θz,φ)/c=v(φ)+i w(φ).

If for some φz,tz∈R,

 w(φz)=0, tz^(r_z)+v(φz)=0,
 r_z tz^(r_z-1)w'(φz)≠0,                              (S8)

then for every sufficiently small positive a there is an ACTUAL
transverse zero of Q_a near
(θz+a^(1/r_z)tz,φz). Its real Jacobian determinant is

 |c|² r_z tz^(r_z-1)w'(φz) a^(2-1/r_z)
                 +o(a^(2-1/r_z)).                     (S9)

For r_z=1 the condition is simply a simple zero of w. Oddness of
w under φ↦φ+π does not establish a simple zero, or establish that
q0 has a zero in the first place. At q0=0 the complete nonlocal
-Λ_m(f_mq0) terms in (S4) remain. No incident-only or local-Hessian
replacement is legitimate.

5. The native selection can pay any already established positive
outer threshold before its final n,h, but cannot create the missing
certificate. For a new initial selection, retain exactly native
ac6's L=Obs Lδ, ell=||L||X, V0=Obs E0^+(q0f),
v0=||V0||X, η=(L,V0)_R/(ell v0)>0 and t0=1/4.
The complete original source error is

 R_seed=s²L+ε, ||ε||Yplus≤s²ell η/16, s=2π/n.

Consequently its actual first amplitude obeys

 (15/16)t0 s²ell η/v0 ≤ a_H ≤ (17/16)t0 s²ell η/v0.     (S10)

An additional threshold a_H<a_test fixed from actual outer fields
before n is paid by adding the upper inequality in (S10) to the
native even-n selection, followed by the unchanged full positive-h
source/root tests. All physical load, passive term, full Gram,
third coefficient, complementary field and six roots remain.
This is only a parameter-order statement. This round does not
choose a new n,h or change any frozen profile or body.

## Actual occupancy outcome and computational status

The accepted data provide a point with Im(conjugate(q0)q0')≠0 and
one positive observation pairing. They do not supply the zero set
of (S1), its winding, a uniform sign in (S5), or the values and
simple-zero test in (S8) for the complete fixed profile.

A bounded PHAROS DEFAULT computation solves the ORIGINAL torus
Dirichlet data by outgoing interior-ring potentials. Three numerical
resolutions suggest q0/k is zero-free, has meridional degree -1, and
has strong phase reversals. The smallest sampled/refined magnitude
is about 0.001214906, and phase rises about 1.299 radians on
θ∈[5.5,5.7], opposite to the orientation required by degree -1.
These are floating-point observations, not claims about the exact q0.
The numerical evidence is not a premise of parts 1–5.

The missing new input is a certified complete-outgoing conormal
error bound (or an analytic substitute) establishing the actual
zero/winding/phase data. The candidate numerical case would activate
the obstruction (S6)–(S7), not R53's stronger phase mechanism.
For the frozen first output an additional comparison with its
actual a_H is required. A new initial choice permits the extra
smallness comparison only AFTER the macroscopic certificate exists.

No physical no-go for larger allowed outer motion, no cap escape,
minimizer theorem, renewed H, exact pair or target completion is
asserted. R53 remains an unverified author object under separate
whole review and is not used as a predecessor.

<!-- END S.md -->

<!-- BEGIN P.md -->
# R54 complete proof and actual-field diagnostic

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All new reasoning is internal to this whole object. Numerical output is
kept in P8 as evidence only and is not used to prove P1–P7.

## P1. Exact physical source and the symmetries that survive radiation

We use fact_id edce6d1507222d53, parts 1–4, for complete outgoing
uniqueness, original source/FF4 identities and the Green radiation
normalization. Fact_id 9c6765dbbdd8695f supplies the complete exterior
inverse, scalar physical conormal calculus and radiation kernel.
Fact_id ac6edaca56e3ddfa fixes B0, the actual profile, original source,
parameter order and first finite output. Fact_id 60541c9bdc0832e4 is
used only for local analytic dependence of this exact fixed profile.
Native b0d83d237e1e7fff is context for continuation, not a claim about
zeros. No author result is an input.

The scattered field is exactly -E0^+(P0). Taking its normal derivative
and adding ∂ν0 p=ik sinθ P0 gives (S1). This uses the full outgoing
map on the complete own exterior. In particular it is not an
interior Dirichlet inverse, a principal-symbol approximation or the
incident conormal alone. The corresponding full source and far field
are

 s_B0(x)=-∫Σ0 Φ_k(x-y)q0(y)dS_y,
 F_B0(ω)=-∫Σ0 exp(-ikω·y)q0(y)dS_y,  all ω∈S².          (P1)

Every rotation about e3 preserves the obstacle and the prescribed
plane. Rotating U_B0 gives another solution of the same complete
outgoing problem; uniqueness identifies it with U_B0. Hence q0
depends only on θ. Analyticity at the analytic torus follows from
the actual analytic collar in native ac6/be009. If q0 vanished
identically, the zero Dirichlet and normal traces would give a zero
extension across a wall patch solving Helmholtz distributionally.
Interior regularity and analytic continuation on the connected own
exterior would force U_B0=0, contrary to p+s with outgoing s and
coefficient-one p. Thus q0 is not identically zero.

At each zero its convergent one-variable complex Taylor series has a
first nonzero coefficient. It isolates the zero on the real meridian.
An infinite zero set on the compact circle would have an accumulation
point and force every Taylor coefficient there to vanish. Therefore
the zero set is finite, with finite orders. Since ∂φq0=0, the real
surface derivative of (Re q0,Im q0) has rank at most one at every
point, including every zero.

Let S_z be reflection in x3=0, acting on wall traces by θ↦-θ.
The domain and the outgoing radiation condition are invariant under
S_z, so S_zΛ0^+=Λ0^+S_z. Complex conjugation, however, interchanges
outgoing and incoming solutions:

 conjugate(Λ0^+g)=Λ0^- conjugate(g).                    (P2)

Applying S_z to (S1), and separately conjugating (S1), gives

 S_zq0=-ik sinθ conjugate(P0)-Λ0^+conjugate(P0),
 conjugate(q0)=-ik sinθ conjugate(P0)-Λ0^-conjugate(P0).

Subtracting proves (S2). From the complete Green identity of
edce and the same-normal incoming/outgoing convention,

 <g,T_rad g>_L2(Σ0)=γ||ℱ0g||²_L2(S²).                  (P3)

If the right side vanished for g=conjugate(P0), complete Rellich
uniqueness would make E0^+g zero on the exterior, hence give g=0
on the wall, contradicting |P0|=1. This proves the strict positivity
in (S2) and shows that conjugate reflection is not an exact symmetry.
We have not replaced the original illumination by conjugate(p);
that function enters only in this identity of known operator traces.

The half-turn T preserves p and B0 and shifts φ by π. The meridional
half-turn θ↦θ+π is not an ambient Euclidean symmetry of this torus:
its cylindrical radius changes from R+r cosθ to R-r cosθ.
No parity in θ is inferred from T.

Scaling x to kx and using e3=d reduces U_B0 to the coefficient-one
solution at k=1 for the dimensionless radii 32 and 8. Thus
q0(θ)=k qhat0(θ); the zero set, phase, degree and phase reversals of
the base conormal are those of one fixed dimensionless scattering
problem. No microscopic n,h parameter occurs in this problem.

## P2. Complete physical shape response and its finite Fourier structure

Let Ψ_a be the native ambient extension of Y_a, identity near the
fixed weak sphere |x|=45/k. On the fixed complete fluid truncated by
that sphere set F_a=DΨ_a, j_a=det F_a and
M_a=j_a F_a^-1 F_a^-T. The complete variational operator is

 A_a(u,v)=∫(M_a∇u·∇bar v-k²j_a u bar v)
                    -<Λ45 Tr u,Tr v>,                  (P4)
 ℓ_p(v)=<∂r p-Λ45(p|S45),Tr v>.

The entire spherical outgoing operator is retained, with every
spherical harmonic. The load is independent of a because the map
is the identity near the sphere. Native 9c Part II supplies the
fixed inverse and H4 collar bounds. Reducing a0 if necessary gives
a common complete inverse bound and uniformly bounded coefficients
through the finite orders needed below. No inner inverse is
substituted into this outer estimate.

The physical normal and physical area are

 ν_a(Ψ_a y)=F_a^-Tν0/|F_a^-Tν0|,
 dS_a(Ψ_a y)=j_a|F_a^-Tν0|dS0.                         (P5)

For w_a=U_Ba∘Ψ_a, the exact scalar pullback is

 Q_a=|F_a^-Tν0| ∂ν0 w_a.                              (P6)

There is no area factor j_a in (P6). From the inverse identity,
smooth coefficient dependence, the complete H1 bound and the
zero-wall collar estimates, a↦w_a is differentiable in H4 on a
smaller complete collar. Native 9c equations R18–R29 give its
C1 conormal continuity, quadratic first-order remainder and
Lipschitz derivative. Along the one fixed smooth polynomial f,
all higher fixed parameter and spatial derivatives follow by
repeated differentiation of A_a w_a=ℓ_p on successively smaller
fixed collars. At each fixed order the only terms are derivatives
of the coefficients multiplied by already bounded derivatives
of w_a; A_a^-1 applies to the resulting complete load. There is
no changed physical load or omitted complementary field.

One may take, on a closed smaller interval,

 C_q=max(1,sup_|a|≤a0 ||∂aQ_a||C1),
 C_2=max(1,(1/2)sup_|a|≤a0 ||∂a²Q_a||C1).              (P7)

These are finite constants obtained from (P4)–(P6). Alternatively
native 9c's quadratic remainder directly bounds C_2 at a=0.
Taylor's integral formula proves (S3). All constants depend on
the actual complete B0 inverse, f, its full derivative norms,
fixed collars and physical normal transport before n,h.

For the first derivative, let u1 be the Eulerian derivative of
U_Ba at zero. The complete boundary trace differentiation gives
u1|Σ0=-f q0, hence u1=-E0^+(f q0) by outgoing uniqueness.
Differentiating the scalar normal trace gives

 Q_1=∂ν0 u1+f ∂νν U_B0-∇Σf·∇ΣU_B0.

The tangential gradient vanishes on the zero wall. In Fermi
coordinates the boundary Helmholtz equation gives
∂νν U_B0=-H0q0. This proves the full formula in (S3), including
its curvature term and the physical scalar convention.

Rotational covariance of the complete inverse makes each azimuthal
Fourier subspace invariant. Applying that inverse to the finite sum
f q0 proves (S4). Although its azimuthal sum is finite at first
order, Λ_m acts on the complete meridional function and includes
the whole outgoing condition. Its real and imaginary parts both
matter; in particular Λ_-m=Λ_m does not make Λ_m commute with
complex conjugation. Real f implies f_-m=conjugate(f_m), but the
source f_m q0 is still complex.

Since T Y_a(θ,φ)=Y_-a(θ,φ+π), uniqueness and normal transport give
Q_a(θ,φ+π)=Q_-a(θ,φ). Native 60541 supplies a local holomorphic
parameter disk for this exact fixed f and all its physical fields.
Differentiating the displayed symmetry gives parity (-1)^j at
order j. The boundary Taylor recurrence for the Eulerian field
multiplies lower coefficients by powers of f; at order j the
total degree in f and its angular derivatives is j. Complete
rotational inverses do not change azimuthal frequency. The same
holds for evaluation on Y_a and the matrix/normal factors in
(P5)–(P6). By induction every order-j coefficient has |m|≤jM.
We use this only as an exact description of the local series,
not as a finite truncation of Q_a or as occupancy of a frozen a_H.

The derivative of the full FF4 is -ℱ0(f q0), and the exact source
formula (P1), with B_a's own q_a and physical dS_a, holds at every
actual a. Thus none of the phase calculations cancels radiation.

## P3. Exact classification at the unperturbed outer torus

Suppose first that q0 has a zero. Every connected zero-free
component of the angle torus has the form I×S¹, with I a proper
meridional interval. A nonvanishing complex function on I has a
smooth argument ψ_I. Since q0 is independent of φ, its phase
one-form there is dψ_I. Its integral on every closed curve is
zero, whereas pointwise strict positive phase speed would give
a positive integral. No strict cycle is possible.

Suppose now q0 is nowhere zero. Integrate ω0=Im(q0'/q0) on the
real cover to obtain ψ0. The identity
q0/|q0|=exp(iψ0) follows by differentiating both sides and fixing
their value at one point. Periodicity implies
ψ0(θ+2π)-ψ0(θ)=2πw0 for an integer w0.

For any closed curve γ, its phase period is 2πw0 m, where m is
the degree of θ∘γ. If γ has strictly positive phase speed,
its period is positive, so m≠0. A map S¹→S¹ of nonzero degree
is onto: if a point were missing, its image would lie in an
interval and its degree would be zero. Therefore γ intersects
every meridional fiber.

If ω0 vanished at θ*, the phase form would vanish on the entire
fiber θ=θ*, and the strict speed would fail where γ meets it.
Thus ω0 has no zero, and by continuity has one strict sign.
Compactness and |q0|>0 give (S5). Conversely, under (S5) a fixed
φ meridian, oriented by σ, is an embedded strict phase cycle.
This proves both directions without assuming the value of w0.

Along a smooth fixed loop let v(t)=Im(Q'(γ(t))/Q(γ(t))).
An orientation-preserving smooth diffeomorphism of its parameter
multiplies v by a strictly positive derivative. Its sign and its
zeros cannot change. If v>0, set the new parameter proportional
to its accumulated phase; this has a smooth positive derivative
and gives constant positive phase speed. An integral of v alone
does not assert this pointwise property.

## P4. Why a phase reversal can obstruct every nearby loop

Let m0>0 and ||Q_a-q0||∞<m0/2. Set r_a=(Q_a-q0)/q0.
The values 1+r_a lie in the disk |z-1|<1/2, so its principal
logarithm is defined globally and periodically on the torus. Put

 β_a=Im Log(1+r_a),  ||β_a||∞≤2||Q_a-q0||∞/m0.          (P8)

The inequality follows from the convergent logarithm series and
sum_{j≥1}|r|^j/j≤|r|/(1-|r|)≤2|r|. Also Q_a has no zeros.
Its lifted phase on R×S¹ is

 ψ_a(θ,φ)=ψ0(θ)+β_a(θ,φ).                             (P9)

This proves the period assertion in S3, including zero
azimuthal period. In particular w0=0 makes the phase form
globally exact and excludes positive closed cycles.

Let w0≠0 and orient t=sign(w0)θ. A positive-phase closed curve
would have positive t-degree, because its phase period is
2π|w0| times that degree. Lift such a curve and repeat it
periodically. The lifted t coordinate is continuous and
increases by a positive multiple of 2π over each repetition.
It therefore has some subarc starting at t=u+2πj and ending,
later, at t=v+2πj for the u,v in (S6).

The phase difference on this subarc, evaluated using (P9), is at
most

 ψhat(v)-ψhat(u)+2||β_a||∞
 ≤-Δ+4||Q_a-q0||∞/m0<0.

This contradicts strict positive phase speed on the subarc.
The argument does not require monotonicity of the curve's
meridional coordinate or restrict how often it winds in φ.
Thus extra azimuthal excursions cannot evade the barrier.
This proves (S7) for all closed curves.

If ω0 has a value with sign opposite to w0, continuity provides
a compact interval satisfying (S6). This shows precisely why
even a certified nonzero winding can be inadequate here.
Nothing in this proof substitutes a freely chosen q.

For the positive alternative, let κ=inf σ Im(conjugate(q0)q0')>0,
M0=||q0||∞, M1=||q0'||∞, and δa=C_q|a|. From (S3),

 |Im(conjugate(Q_a)∂θQ_a)-Im(conjugate(q0)q0')|
                       ≤(M0+M1)δa+δa².                (P10)

The conditions δa<m0/2 and (M0+M1)δa+δa²<κ/2 preserve
the strict sign on every fixed-φ meridian. All thresholds use
only B0,f and actual macroscopic margins before n,h. These
margins have not been supplied by the accepted pointwise
nonconstant-phase argument.

## P5. Splitting any finite-order original zero with the actual fixed profile

At a genuine zero θz let its order and coefficient be r_z,c
as in S4. Put a=ε^(r_z) with ε>0 and θ=θz+εt. Analyticity
of q0 and smooth parameter dependence from P2 give, on a fixed
small rectangle about (tz,φz),

 Q_(ε^r_z)(θz+εt,φ)/(c ε^r_z)
       =t^r_z+Q_1(θz,φ)/c+O(ε)                       (P11)

in C1(t,φ). The apparent division extends smoothly to ε=0:
the first term has an order-r_z Taylor zero, and the shape
remainder is O(ε^(2r_z)). For higher differentiability use the
fixed-family smooth estimates in P2, or its local analytic
parameter version. The limiting real two-vector is

 (t^r_z+v(φ),w(φ)).

It vanishes at (tz,φz) by (S8). Its Jacobian determinant there
is r_z tz^(r_z-1)w'(φz), nonzero by the last condition. The
finite-dimensional implicit function theorem, equivalently
the contraction of its linearized inverse on a sufficiently
small fixed rectangle, gives an exact zero
(t(ε),φ(ε)) converging to (tz,φz).

For clarity, the contraction uses the limiting inverse J^-1.
Shrink the rectangle so ||I-J^-1 DF_0||<1/4 there. By C1
convergence in (P11), this bound is <1/2 for F_ε, and its
value at the limiting root tends to zero. A closed smaller
ball is mapped into itself by x↦x-J^-1F_ε(x). The fixed
point is the claimed exact zero and the Jacobian is invertible.
This is an actual field zero, not a zero of only its truncation.

Returning to (θ,φ), the two derivative columns have leading
orders c r_z tz^(r_z-1) ε^(r_z-1) and
c h'(φz) ε^r_z. Taking the real determinant, which equals
Im(conjugate(∂θQ_a)∂φQ_a), proves (S9). The graph Y_a is
an immersion, so invertibility in these coordinates is
transversality on the physical wall.

The full function h uses (S4). At θz the H0 f q0 term is
zero but the nonlocal response need not vanish. Its imaginary
part w is anti-periodic in φ. Anti-periodicity alone permits
w≡0 or zeros of higher multiplicity; it supplies none of the
rank condition in (S8). Moreover, the accepted phase point
θ* is explicitly chosen away from a zero and supplies no θz.
Native generic transversality makes a zero set transverse if
present; the empty zero set is already transverse. If m0>0,
(S3) gives an entire open interval with no zeros. This
explains why a genericity claim cannot fill the occupancy gap.

Every original zero has a finite order and is covered by this
analysis if its actual coefficient and response test are known.
No assertion excludes additional zeros of Q_a elsewhere.

## P6. Parameter order, complete source, and what initial refinement can pay

We use the complete native ac6 source, including its passive term.
Here is its definition, to make the source dependence explicit.
For its previously selected δ, θ*, inner parallel housing Cδ,
trace gδ=W0|∂Cδ and entire solver Eδ, set

 fδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδ fδ, c0=(1,i,0)^T,
 yδ=Yδ(θ*+π,π),
 Dδ=Jδ(θ*+π)Pδ,yδ fδ(θ*+π,π)^T.

Pδ,yδ is per unit physical area. A superscript infinity here,
only in these native source expressions, denotes FF4/(4π).
Let Fδ0=(Hδ0)^infinity, Eδ0=||Fδ0c0||²_2, b(H)=4πH^infinity(-d),
and

 rδ={-Im(c0* b(Dδ))-2k Re<Fδ0c0,Dδ^infinity c0>}/(kEδ0),
 Lδ=Dδc0+rδ Eδ gδ, L=Obs Lδ.                           (P12)

Thus the original linked load, complete Gram cross term and passive
derivative are in L. The positive pairing
(L,V0)_R=ell v0η is paid by the full profile selected in native
ac6; its positivity is not a statement about the conormal jet
at a zero or the sign of ω0 around a full meridian.

At the initial state the executed rule gives
a_H=t0(R_seed,V0)_R/v0². Native (S12) says
R_seed=s²L+ε with ||ε||Yplus≤s²ell η/16. The literal X norm
is bounded by Yplus, so

 |(ε,V0)_R|≤s²ell η v0/16.

Substituting proves both sides of (S10). In particular a_H>0
and, for new initial choices, a_H tends to zero at order s²
with constants already fixed before n. If a_test>0 is
established from the actual macroscopic field, append

 (17/16)t0 s²ell η/v0<a_test                            (P13)

to native ac6 (8.2). Every sufficiently large even n still
satisfies the finite intersection. At this one n retain all
rows, feedback, routes, root boxes and physical geometry.
Then choose one positive h using the full original native
Δb, ΔG, e_c, Eplus and conormal moduli in (8.3)–(8.5).
No enlarged envelope silently inherits the old h test.

The physical identities remain
Z=Re Z-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
Zα_h=b_h, U_D=w_h^phys α_h+v_h^phys.
All three coefficients, complementary field and six roots
are retained. No source error is differentiated to obtain P2.
The inner geometry stays fixed during the first outer step.

For a barrier certificate, one possible a_test is any number
below a0 and with C_q a_test<min(m0/2,m0Δ/4).
For a positive-cycle certificate use (P10).
For a zero-splitting certificate use the contraction threshold
in P5. Each threshold must be established from the ACTUAL
outer field and complete f first.

This proves a legitimate pre-n comparison method; it proves
no currently missing premise. The frozen native output has
its own immutable n,h,f,a_H. It must pass the actual numerical
or analytic comparison at that value and cannot be replaced
by a later more accurate seed. The inner q_D zeros are
properties of a different boundary problem. Since U_B depends
only on B and p, changing D cannot imply an outer q_B zero.

## P7. Exact missing certificate and a noncircular way to formulate it

The actual missing object is (S1), not a freely assignable dual
or density. For the fixed f it also includes the finite list
of full functions Λ_m(f_mq0) in (S4). Native finite inverse
bounds, local analytic continuation, and a nonzero phase
derivative at one point do not state their zero sets or
their global phase geometry.

A sufficient concrete certificate suggested by P8 is:
on the dimensionless original torus, prove

 min|qhat0|≥10^-3, w0=-1,
 ψ0(5.7)-ψ0(5.5)>1.                                   (P14)

These numerical constants are PROPOSED certification targets,
not conclusions. If (P14) is proved, apply P4 with
u=-5.7,v=-5.5 and Δ>1. Then
||Q_a-q0||∞<k·10^-3/8 suffices to exclude zeros and all strict
phase cycles. The native C_q and a newly initial choice can
pay that smallness; the frozen member needs its own comparison.
Thus the observed nonzero degree would support a robust
negative answer for sufficiently small first updates.

For a rigorous numerical approach, let Vtilde be a finite
sum of exact outgoing ring potentials with rings strictly
inside B0 and let Utilde=p+Vtilde. It solves the original
Helmholtz equation on the entire own exterior with outgoing
scattered part, but generally has nonzero boundary residual
rtilde=Utilde|Σ0. Complete uniqueness gives exactly

 U_B0-Utilde=-E0^+ rtilde,
 q0-qtilde=-Λ0^+ rtilde, qtilde=∂ν0 Utilde.             (P15)

For example an actual bound for
Λ0^+:H^(7/2)(Σ0)→H^(5/2)(Σ0) followed by the surface embedding
into C1 would convert a rigorous H^(7/2) residual bound into
a C1 conormal error. Weaker norms can suffice for the C0
homotopy/barrier test. These are ordinary source-to-solution
estimates for the whole outgoing operator, not errors on only
a finite set of receivers.

To use (P15), one must bound the full residual, ring quadrature
error, numerical coefficients and the relevant actual inverse
constant. A tiny residual at sampled wall points and an optical
balance check do not provide these bounds. In particular this
packet supplies no interval-certified inverse or continuous
residual estimate. The finite accepted existence of a norm
constant does not justify assigning it a convenient number.

An analytic proof of (S5), or a certified actual zero together
with (S8), would instead give a positive occupancy answer.
Nothing here precludes such a different result for a larger
allowed outer deformation. We do not promote the currently
missing certificate into a universal obstruction.

## P8. Bounded numerical test of the original macroscopic field

This section is explicitly computational evidence, not a proof.
Three DEFAULT pharos compute jobs were used: the original probe,
a dense phase/local-minimum refinement, and one fixed-interval
barrier readout. Scripts and complete JSON outputs are preserved.
No heavy job, arbitrary physical illumination or mathematical
computation outside pharos compute was used.

In dimensionless variables let source ring j have
ρj=32+rs cosθj, zj=rs sinθj, where rs is 6 or 6.5, strictly
less than the material minor radius 8. Its exact potential is

 K_j(x)=(1/2π)∫_0^(2π) Φ_1(x-(ρj cosφ,ρj sinφ,zj))dφ.

For a wall point (ρ,0,z), D²=ρ²+ρj²-2ρρj cosφ+(z-zj)².
The normal derivative integrand is

 exp(iD)/(4πD) (i-1/D)
        [(ρ-ρj cosφ)cosθ+(z-zj)sinθ]/D.

The coefficient vector solves overdetermined collocation of
Σ_j c_j K_j=-exp(i8 sinθ). Hence this is an approximation to
the original unit-plane boundary problem, not a chosen q.
Periodic azimuthal quadrature approximates the exact rings;
the ideal rings retain outgoing Helmholtz radiation everywhere.
Its full continuous FF4, without an angular cutoff, is

 Ftilde(μ)=Σ_j c_j exp(-iμ zj) J_0(ρj sqrt(1-μ²)),
                      -1≤μ≤1,                        (P16)

where J_0 is the Bessel function. Angular Gauss quadrature was
used only for the numerical optical check, not to redefine FF4.

The three source counts are 96,144,192, with 192,288,384
collocation points and 512,768,768 azimuthal quadrature nodes.
All three solves returned full numerical rank. Their off-grid
sampled Dirichlet residual maxima were respectively about
4.53·10^-12,1.63·10^-13,2.10·10^-13.

At 1024 evaluation points each reported winding -1, but the
largest adjacent phase step was about 2.794 radians. That
resolution was not treated as decisive. Fourier interpolation
of the smooth conormal to 65536 points reduced this to about
0.19245 radians and retained degree -1 at all three resolutions.
Direct ring evaluation with 1536 azimuthal nodes and local
scalar minimization gave the near-zero magnitude
0.001214906061 at θ≈1.220917831 for the last two solves.
The other small local minimum was about 0.002965871706 at
θ≈3.269362922. These are sampled numerical minima; they do
not assert absence of exact zeros.

The refined phase derivative ranges approximately from
-2008.8621 to 14.20004. The undivided current
Im(conjugate(qtilde)qtilde') takes values approximately
between -12.80193 and 13.66108. A robust positive-phase
interval is [5.5,5.7]: the readout gives phase rise about
1.29894, minimum sampled |qtilde| about 1.23858 and
minimum sampled phase derivative about 5.92256.
For observed degree -1, that rise gives the reverse-oriented
barrier candidate in (P14).

The FF4 optical defect
Im Ftilde(d)-(1/(16π²))||Ftilde||²_L2(S²)
is about -5.1·10^-9, compared with Im Ftilde(d)≈7474.438.
This consistency check retains the source/radiation
normalization but is not an error certificate.

The least singular values are about 1.7·10^-9,1.6·10^-12,
3.2·10^-12; coefficient norms are of order 2–3·10³.
These conditioning data are disclosed. Agreement between
resolutions does not replace the bound in (P15), nor do
FFT interpolation and floating-point minimization provide
interval enclosures. The computations therefore neither
establish the actual winding nor a physical lower bound.

The exact fixed ac6 polynomial was NOT numerically replaced
by a hand-chosen low Fourier mode. Its native selection is
an existence construction from a bump and a finite cutoff,
without a numerical coefficient table in the retrieved
packet. Accordingly no numerical Q_1 or frozen Q_aH is
claimed here. Formula (S4) states exactly what must be
computed or estimated if the actual profile is materialized.

## P9. Closing the assigned question at its honest scope

The source and symmetry calculation rules out the proposed
conjugate-reflection shortcut exactly. The phase analysis
separates nonzero degree from strict cycles and supplies a
stable obstruction on the actual source-defined field.
The zero-splitting calculation locates the precise complete
DtN data required if q0 has a zero of any finite order.
The accepted first-use source pays positive small thresholds
only after those actual tests have been certified.

Neither the literal frozen first output nor a specified
new initial member has been qualified for R53's stronger
outer phase entry in this round. The numerical evidence
points toward a zero-free, degree-minus-one, phase-reversing
base field; if certified, sufficiently small first outer
updates would have no such entry. This is not a proof that
every allowed outer state lacks an entry, and does not
alter any accepted finite H or R53's separate inner
source-gap argument.

There is no new cap/compactness theorem, cap escape,
physical descent price, renewal, exact separated pair,
verification verdict or fact. One whole author packet,
its complete computational limitations, and the required
natural report are the deliverables of this bounded task.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R54 outcome

execution_backend: PHAROS.
AUTHOR_UNVERIFIED_ACTUAL_OUTER_PHASE_SCREEN.
No gate, fact, new H, frozen-state mutation or exact-target completion.

The stronger outer phase hypothesis is NOT certified on the literal
native ac6 first output or on a new initial allowed member. This is
not because the conditional R53 theorem needs another restatement.
The missing input is the global phase/zero geometry of one explicit
original-plane conormal:

 q0(θ)=ik sinθ exp(i8 sinθ)-Λ0^+[exp(i8 sinθ)].

The whole S/P identifies that input, retains the complete outgoing
response of the exact finite Fourier profile, and proves a stable
geometric obstruction relevant to the actual-field numerical probe.

The author proof establishes the following internally.

- Rotation makes q0 azimuth-independent. Any original zeros are
  circles of finite meridional order, so none is a transverse outer
  surface zero.
- Conjugate reflection has the nonzero radiation correction
  q0(-θ)-bar(q0(θ))=-2i T_rad bar(P0). The complete outgoing field
  therefore does not have the often-inferred conjugate symmetry.
- The complete first conormal response is
  Q1=-Λ0^+(f q0)-H0f q0. Every odd azimuthal mode of the fixed f
  remains. Nonlinear Q_a has all higher orders, with the exact
  Q_a(φ+π)=Q_-a(φ) symmetry rather than oddness at fixed a.
- At B0 a strict phase cycle is equivalent to a globally nonzero
  conormal and a strict one-sign meridional phase derivative.
  Nonzero winding alone is weaker. A meridional phase reversal
  opposite the degree gives a phase-range barrier excluding ALL
  strictly increasing-phase closed curves under small C0 changes.
- At any actual finite-order zero, an explicit test on the complete
  Q1/c gives transverse zeros of the actual Q_a for every sufficiently
  small positive a. This does not assume that such a zero or test
  has been found.
- The exact native first amplitude lies between
  (15/16)t0 s²ell η/v0 and (17/16)t0 s²ell η/v0. An already proved
  macroscopic threshold can be paid before a NEW n,h selection,
  with the complete source and old native moduli retained.

The numerical test was directed at the actual dimensionless torus
response, not an arbitrary q. Outgoing interior-ring potentials were
fitted to the original trace -exp(i8 sinθ). Three source resolutions
gave consistent sampled/refined evidence for:

| Diagnostic | Floating-point observation |
|---|---:|
| Meridional winding | -1 |
| Near-smallest conormal magnitude | 0.001214906061 |
| Location of that minimum | θ≈1.220917831 |
| Refined phase derivative range | about -2008.862 to 14.200 |
| Phase rise on [5.5,5.7] | about 1.299 radians |
| Last off-grid sampled boundary residual | about 2.1·10^-13 |

No number in this table is a certified bound for the exact field.
The last two solves have least singular values of order 10^-12,
and only sampled residuals were checked. Dense phase interpolation,
direct local minimization and full-FF4 optical checks improve the
diagnostic but do not replace a complete inverse/error certificate.

If a rigorous calculation confirms
min|q0/k|≥10^-3, winding -1 and phase rise >1 on [5.5,5.7],
the proved phase-barrier result excludes both zeros and strict
phase cycles whenever ||Q_a-q0||∞<k·10^-3/8. This would be a
negative answer for sufficiently small new first updates even
though their conormal winds nontrivially. It would not exclude
larger paid outer motion. The frozen amplitude needs a separate
actual comparison, which has not been paid.

The precise next input is a certified complete-outgoing conormal
estimate (or analytic proof) establishing those base data, or an
actual zero plus the full-profile splitting test. The exact residual
identity q0-qtilde=-Λ0^+rtilde in P7 states the needed numerical
error conversion. A sampled residual is insufficient.

Route worth continuing: **uncertain** for obtaining the stronger
outer phase entry by an arbitrarily small native first update.
The evidence favors a persistent obstruction for that local route.
The useful next step is one certification of the macroscopic
original field, not another conditional phase or compactness
theorem. The exact-CB problem and feasible quantitative descent
remain open. No automatic successor is initiated.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_PARAMETER_COST_LEDGER.md -->
# R54 source, parameter, cost and reading ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Retrieval, personal reading, numerical evidence and native mathematical
acceptance are distinct throughout this ledger.

## Controlling scope and reading

TASK.md was read first and is preserved as TASK_SNAPSHOT.md. Its
AUTHOR-only/no-gate, no-private-memory and no-automatic-successor
directions control the generic worker workflow. No private memory,
including this worker's own notes or copied private recall, was read
or written in this round.

The complete fixed PROBLEM was read from the preceding public R53
packet and compared byte-for-byte with the current project PROBLEM;
the comparison was equal. The current GUIDANCE opening 1–85 and
392–425 do-not-cite/context section were read. OPERATOR 1–65 was
read. The full CURRENT PARALLEL24_COMMON and INTERFACE were read,
including the 15:41 DEEP8 wrong/one-gap notice. That rejected
uniform physical-C1 step is not a premise of this result.

The pinned PHAROS_LONG_TERM_TASK was read in full. SOURCE_INDEX
was read at its current-input and accepted-input scopes; its long
historical inventory caused display truncation and no complete
historical-inventory reading is claimed. READING_LEDGER opening
1–65 was read to distinguish historical readers and retrieval from
new primary reading. Its historical credit is not inherited.

The whole public R53 natural154218 report and complete
SOURCE_PARAMETER_COST_LEDGER were read. R53's definition of the
strict phase entry and its author status were consulted through
the public packet and fresh gm_get b0e0274f9d1b617f. R53's entire
proof was NOT re-proved or used as a predecessor here; its stronger
mechanism is the task's motivation only.

Indexed gm_search queried the assigned R53 packet, current related
directions, outer phase occupancy and verification history.
Indexed fact_search preceded proof work. Broad early results were
oversized; no hidden/truncated result is a proof premise.
All carrying mathematical facts were then fetched explicitly.

Skills applied: query-memory, obtain-immediate-conclusions,
direct-proving, construct-counterexamples (structural tests of
reflection/degree/generic-zero shortcuts), and compute for the
bounded original-field numerical question. No external theorem or
paper was newly imported. External references are empty; the native
facts retain their own transitive provenance.

## Native facts: exact scope of use and personal reading

Fresh fact_get(with_proof=true) returned full S/P for all five
objects below. Exact returned strings and individual source files
are preserved. Full retrieval is not full proof-reading credit.

| Native fact | Personal reading in this round | Exact use |
|---|---|---|
| ac6edaca56e3ddfa | Complete statement through native retrieval; P1–225, P290–360 and P709–833 read directly, with source definition from its full S | Literal original torus, actual q0, complete selected finite Fourier f, full Lδ, explicit eventual n/h source selection, full first output and immutable frozen scope |
| 9c6765dbbdd8695f | Full S; P260–339, P415–499, P872–1005 and P1136–1315 read directly | Scalar physical conormal derivative, full weak inverse, quadratic C1 conormal remainder and normal/area conventions; incoming/outgoing kernel normalization |
| edce6d1507222d53 | S1–180, using only complete one-obstacle parts 1–4 | Original source, complete FF4/Green and optical law, full outgoing uniqueness; no hypothetical equal-pair collar conclusion |
| 60541c9bdc0832e4 | Entire statement read; full P fetched, not freshly read as a whole | Only exact-fixed-profile local analytic parameter family and complete modal structure; no frozen a_H occupancy, moving inner-source C1 transfer or control price |
| b0d83d237e1e7fff | S1–110 read, full S/P fetched | Context only: actual stationary outer continuation preserves the same Cauchy data but states no zero or winding certificate |

The direct carrying predecessors are ac6, 9c, edce and 60541.
b0 is saved as task-required context. Native a29 is acknowledged
at its accepted conditional-range scope in TASK/common but is
not needed or invoked in the proof. No other AUTHOR result is
treated as a mathematical brick.

## Dependency order inside this whole author object

1. Full original source, complete outgoing inverse and physical
   symmetry identify q0 and its nonzero radiation correction.
2. Complete fixed-map shape differentiation gives Q1 and C1
   remainders for the unchanged entire f.
3. All-zero classification on the axisymmetric torus, the phase
   lift and the phase-range barrier are proved internally.
4. The finite-order actual-zero splitting test uses the same
   Q1 and the actual nonlinear remainder.
5. The native original source error proves the two-sided a_H
   bound and the exact allowed initial selection order.
6. A separate numerical diagnostic probes the original macroscopic
   field. Its values are not premises of steps 1–5.
7. The packet identifies the missing certificate and the unchanged
   frozen-state comparison, without claiming physical occupancy.

## Parameter and quantitative-cost table

| Order / quantity | Dependency and payment | Status |
|---|---|---|
| k,d,p,X,Yplus,FF4 | Original fixed experiment and master norms | Unchanged |
| B0 and q0 | Complete original outgoing solver, dimensionless radii 32,8 | Actual native field; zero/winding geometry unpaid |
| f and all f_m,F_j | Native complete real Fourier profile fixed before δ,n,h | Frozen; no coefficient changed or omitted |
| δ,Lδ,ell,v0,η,t0,e_* | Native actual source, passive term and positive full-X pairing | Retained exactly |
| a0,C_q,C_2 | Whole outer inverse, fixed collar, full f, smooth coefficients and scalar normal transport | Finite before n,h; no numerical magnitude claimed |
| m0,w0,strict sign κ | Global data of the actual q0 | Not certified by paid data or this computation |
| phase barrier Δ | Actual lifted phase difference in orientation of sign(w0) | Proved consumer; proposed [5.5,5.7] data only numerical |
| zero order r_z,c and h(φ) | Actual q0 zero and entire -Λ_m(f_mq0) response | No actual zero/test certified |
| a_test | Obtained only after one of the preceding actual tests | No occupied a_test for R53 claimed |
| NEW even n | Native (8.2), optionally plus (17/16)t0s²ellη/v0<a_test | Conditional selection order only; none chosen here |
| Complete finite source design | All real rows, feedback, full Gram/load, routes, clearances, strength/root boxes | Native retained; no new design materialized |
| Positive h and six roots | Native actual Δb,ΔG,e_c,Eplus plus conormal, geometry and complete inverse thresholds | Existing frozen h unchanged; no new h selected |
| Frozen a_H | Actual unchanged native first-step amplitude | No comparison with new phase thresholds claimed |
| Inner wall q_D and zeros | Complete separate own-exterior problem | Retained; never transferred to q_B |
| Higher fixed-order costs | Full finite f derivatives, complete fixed outer inverse and finite chart factors | Existing finite costs retained; no uniform all-class or all-order cap |

The inequality for a_H is two-sided and exact at the native residual
allowance. It does not use an upper price as a physical lower bound.
The C_q bound is sufficient for stability; a large value would not
prove impossibility of larger motion.

## All physical sources and geometry retained

The field source in P1 and at B_a always integrates scalar q against
its physical surface area. In the pullback, the normal factor is
|DΨ^-Tν0| while the area factor is det(DΨ)|DΨ^-Tν0|; they are
not interchanged. At nonzero a, Q_a is the actual updated conormal.

The native complete leading source Lδ in P12 includes Dδc0 and
rδEδgδ. The actual physical source identities keep the linked
unit-plane load, full three-column Gram, all three coefficients,
all six roots and the complementary field. The full initial
error is used only in C0/Yplus as native; it is not differentiated
to invent a uniform moving-thin-source estimate.

No body is physically modified in this round. A hypothetical
NEW initial inequality would precede n,h; all old frozen geometry,
positive channel/reach/gap bounds, finite H and full costs remain.
Native local continuation is not extended to an unpaid a_H or
to the whole drilled inner exterior. No KKT multiplier is
removed, and R52 cap minima are not treated as physical
second-order stationary points.

## Computation and its limits

The reasoned question was whether the actual dimensionless q0
appears to have zeros, nonzero winding or phase reversals.
The scripts live in project computation/ and were run only as:

 pharos compute computation/stage11r2b_r54_torus_probe.py
 pharos compute computation/stage11r2b_r54_torus_refine.py
 pharos compute computation/stage11r2b_r54_torus_barrier.py

All used DEFAULT; no --heavy, bare Python, symbolic run or other
mathematical computation was performed. The first run took about
43 seconds of reported solver time across its three resolutions;
the two refinement jobs were short. Scripts, complete result JSON
and raw npz arrays are preserved in the named computation directory.
Copies of all scripts/JSON are included in sources/.

The computational source rings are a representation basis inside
the obstacle, fitted to the original boundary data. They are not
physical actuators or auxiliary incident experiments. The ideal
ring fields retain exact exterior Helmholtz/outgoing behavior
and full FF4. Their numerical quadratures, sampled residuals,
linear solves, FFT interpolation and minima are not rigorous
enclosures. All field/topology conclusions from them remain
computational evidence only.

The precise missing error conversion is (P15), including an actual
full outgoing inverse/DtN constant and continuous residual norm.
No such quantitative certificate was produced. No numerical
statement is used inside the author proof of the reduction.

## Operational and documentary boundaries

No fact_submit, verifier request, Goal operation, new actor,
credential/account/model operation, external message/publication,
frozen-file edit or automatic successor was performed. Sources
and earlier author packets are unchanged. No private memory was
read or written. File discovery was confined to this worker's
public packet names; shared memories were accessed through
indexed tools. The exact task-requested common and expert files
were read at known project paths.

Documentary Node operations copy strings, compare native readback,
parse JSON and hash files; they do not perform mathematical
computation. A hash proves byte identity, not correctness.
The complete new evidence is published once as a native GM
proof_attempt, then read back exactly. The final timestamped
natural report is written under worker_report/stage11r2b/.

<!-- END SOURCE_PARAMETER_COST_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "execution_backend": "PHAROS",
  "round": 54,
  "status": "AUTHOR_UNVERIFIED",
  "physical_input": {
    "incident": "exp(ik d.x), coefficient one",
    "wavenumber_direction": "fixed before geometry",
    "far_field": "full complex FF4",
    "observer": "unchanged master X and Yplus",
    "base_torus": "major radius 32/k, minor radius 8/k, axis d"
  },
  "choice_order": [
    {
      "order": 1,
      "objects": "B0, exact q0, full outgoing DtN",
      "depends_on": "fixed original k,d and complete physical boundary problem",
      "new_certificates": "actual zero set, minimum, winding and phase reversals remain unpaid"
    },
    {
      "order": 2,
      "objects": "complete native f, every Fourier coefficient, delta and Ldelta",
      "depends_on": "native ac6 actual source selection",
      "frozen_change": false
    },
    {
      "order": 3,
      "objects": "a0, Cq, C2",
      "depends_on": "whole outer inverse, original load, full profile derivatives, fixed collars and normal factors",
      "scope": "finite actual local constants before n,h; no numerical values assigned"
    },
    {
      "order": 4,
      "objects": "positive phase, barrier or actual-zero splitting certificate",
      "depends_on": "actual q0 and full modal Q1",
      "status": "unproved for the physical field"
    },
    {
      "order": 5,
      "objects": "a_test",
      "depends_on": "previous actual certificate and Cq/C2",
      "status": "consumer only; no occupied phase-entry threshold"
    },
    {
      "order": 6,
      "objects": "one NEW initial even n, s=2pi/n",
      "inequality": "(17/16)t0 s^2 ell eta/v0 < a_test plus every native source predicate",
      "status": "not selected in this round"
    },
    {
      "order": 7,
      "objects": "entire finite row/route/root design and one positive h",
      "inequalities": "literal native ac6 (8.3)-(8.5), original Delta_b, Delta_G, e_c, Eplus; all six roots and q_D charts",
      "status": "not reselected; original frozen instance unchanged"
    },
    {
      "order": 8,
      "objects": "actual a_H and complete first outer output",
      "comparison": "(15/16)t0 s^2 ell eta/v0 <= a_H <= (17/16)t0 s^2 ell eta/v0",
      "status": "no new phase occupancy at the frozen a_H claimed"
    }
  ],
  "proposed_numerical_certification_targets": {
    "dimensionless_minimum": "min |qhat0| >= 0.001",
    "meridional_degree": -1,
    "phase_increment": "psi0(5.7)-psi0(5.5) > 1",
    "status": "targets only, not established",
    "consequence_if_certified": "no zeros and no strict phase cycle when ||Q_a-q0||_infinity < k*0.001/8"
  },
  "numerical_jobs": [
    "pharos compute computation/stage11r2b_r54_torus_probe.py",
    "pharos compute computation/stage11r2b_r54_torus_refine.py",
    "pharos compute computation/stage11r2b_r54_torus_barrier.py"
  ],
  "numerical_tier": "DEFAULT only",
  "numerical_proof_use": false,
  "frozen_instance_changed": false,
  "new_initial_instance_selected": false,
  "actual_outer_phase_entry_certified": false,
  "actual_outer_no_entry_certified": false,
  "new_fact_ids": []
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SELF_AUDIT.md -->
# R54 self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author review, not independent verification.

1. The only physical incidence is the prescribed coefficient-one
   plane. Reflected traces and interior numerical basis rings are
   mathematical identities/representations, not added experiments.
2. q0 is identified by the exact complete outgoing DtN. Neither
   incident-only data, q_D, a free dual nor a local symbol is used
   in its place.
3. The reflection correction retains Λ+−Λ− and is proved nonzero
   by full-FF4 positivity. φ half-turn symmetry is distinguished
   from the nonexistent meridional half-turn symmetry.
4. The shape derivative is the scalar material conormal. The
   curvature term has the negative sign; physical area has its
   own Jacobian. No nonlinear term is removed from Q_a.
5. Every selected Fourier mode of f is kept. Modal DtN maps are
   complete meridional/outgoing operators. Nonlinear parity does
   not assert oddness of Q_a at fixed positive a.
6. The phase-barrier proof works for any closed curve, including
   those with many azimuthal excursions. It uses a global periodic
   logarithm only where closeness to a certified nonvanishing q0
   justifies one. It does not divide at a zero.
7. Winding is not equated with a strict phase cycle. A smooth
   reparameterization preserves sign and zeros of phase speed.
8. Zero splitting begins from an ACTUAL original zero and its
   finite Taylor order, then proves an exact nonlinear zero by a
   C1 contraction. Neither existence nor simplicity is inferred
   from generic transversality or oddness.
9. The positive first-step amplitude comparison keeps η in both
   error and leading pairing, giving the exact factors 15/16 and
   17/16. Extra initial thresholds precede n,h; the frozen member
   is never reselected.
10. Native h errors retain their original symbols and actual
    qualifications. No stronger replacement envelope or rejected
    thin-channel C1 estimate is used.
11. The three numerical resolutions, conditioning, near-zero
    magnitudes and phase-resolution refinement are disclosed.
    None certifies actual nonvanishing, winding or a physical
    phase barrier. The exact required error identity is given.
12. No assertion treats the candidate small-amplitude barrier as
    an obstruction to every allowed outer deformation. No cap,
    minimizer, regularization, useful descent price, renewal or
    exact-CB conclusion is made.
13. Four native facts are carrying inputs, with b0 context only.
    R53 and all other AUTHOR packets remain unverified and unused
    as predecessors. No fact_submit is authorized or invoked.
14. Current task and expert/common scopes, actual source readings,
    computation commands and native GM readback are recorded.
    No private continuity memory or protected runtime/account
    file was accessed.

Remaining mathematical obligation: certify the macroscopic actual
q0 data and, for any positive zero-splitting route, the exact fixed
profile response. The existing frozen a_H needs its own comparison.
This is a stated gap in physical occupancy, not a hidden hypothesis.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "worker": "stage11r2b",
  "round": 54,
  "status": "AUTHOR_UNVERIFIED_ACTUAL_OUTER_PHASE_SCREEN",
  "carrying_native_facts": [
    "ac6edaca56e3ddfa",
    "9c6765dbbdd8695f",
    "edce6d1507222d53",
    "60541c9bdc0832e4"
  ],
  "native_context_only": ["b0d83d237e1e7fff"],
  "author_predecessors": [],
  "author_results": [
    "Exact original-source radiation correction to conjugate reflection",
    "Complete fixed-profile modal conormal response and true nonlinear half-turn parity",
    "Exact unperturbed phase-cycle classification and persistent phase-range barrier for all nearby closed loops",
    "Finite-order actual-zero splitting criterion with exact nonlinear transverse-zero conclusion",
    "Two-sided native first-amplitude bound and noncircular pre-n threshold payment"
  ],
  "computational_evidence": "Three source resolutions suggest no zero, degree -1 and phase reversals for the original dimensionless torus; not certified.",
  "first_unpaid_input": "Certified actual complete-outgoing q0 zero/winding/phase data; then full fixed-profile splitting test if relevant and actual frozen-a_H comparison",
  "outer_phase_entry_occupied": false,
  "outer_phase_obstruction_certified_for_actual_field": false,
  "new_initial_member_constructed": false,
  "old_frozen_member_changed": false,
  "new_fact_ids": [],
  "fact_submit_calls": 0,
  "goal_operations": 0,
  "new_actors": 0,
  "private_memory_reads": 0,
  "private_memory_writes": 0,
  "mathematical_compute_jobs_default": 3,
  "mathematical_compute_jobs_heavy": 0,
  "automatic_successor": false,
  "route_worth_continuing": "uncertain",
  "route_scope": "stronger outer phase entry through arbitrarily small native first updates",
  "recommended_next_step": "One rigorous macroscopic original-field certificate; do not infer strict cycles from the observed nonzero winding"
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  AC["native ac6: original torus, complete f, source and first use"] --> R["P1-P2 actual source and complete shape response"]
  N9["native 9c: full inverse, scalar conormal and radiation kernel"] --> R
  ED["native edce: original source and full FF4 Green law"] --> R
  AN["native 60541: local fixed-profile analytic family"] --> R
  R --> G["P3-P5 phase barriers and actual-zero splitting — AUTHOR"]
  AC --> C["P6 exact amplitude bounds and initial choice order — AUTHOR"]
  G --> O["Physical occupancy unresolved: missing actual q0/profile certificate"]
  C --> O
  NUM["DEFAULT computation: original-plane ring representation, floating point"] -. "evidence only, never a proof premise" .-> O
  R53["R53 AUTHOR global phase mechanism"] -. "motivation only; not a predecessor" .-> O

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN external_refs.json -->
[]

<!-- END external_refs.json -->

<!-- BEGIN SOURCE_BINDINGS.json -->
[
  {
    "fact_id": "ac6edaca56e3ddfa",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/ac6edaca56e3ddfa.S.md",
    "sha256": "06ff63764bc2462712ab1e96b7eaee9044199902ba23bebb8b100a21ae5c13d6",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "ac6edaca56e3ddfa",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/ac6edaca56e3ddfa.P.md",
    "sha256": "28833ee95e6c47bc682feb4ab2f646a9d8a8a7c641148310f462ba534d3a99a2",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "9c6765dbbdd8695f",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/9c6765dbbdd8695f.S.md",
    "sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "9c6765dbbdd8695f",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/9c6765dbbdd8695f.P.md",
    "sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "edce6d1507222d53",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/edce6d1507222d53.S.md",
    "sha256": "6f74fe155a64a1abddeb29644dacd4e1a3ef9af27b1896790d77573f9b3a216d",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "edce6d1507222d53",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/edce6d1507222d53.P.md",
    "sha256": "c37d49abf0f66ee043de39d07b55b528c1b8dd1edb10a62bbf8ff248ec5f7196",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "b0d83d237e1e7fff",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/b0d83d237e1e7fff.S.md",
    "sha256": "1e1556e523a3503d4907258150341f5ffd048977c429256313187da05a2e74a5",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "b0d83d237e1e7fff",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/b0d83d237e1e7fff.P.md",
    "sha256": "08484d19d7a8c5d5bc45beb575605729223db25821bfb3ce12c0b542e194e2a1",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "60541c9bdc0832e4",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/60541c9bdc0832e4.S.md",
    "sha256": "259058424ebfa281e2d66764f27ec5470d868aec2cd23fe68d4934261efbcdee",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  },
  {
    "fact_id": "60541c9bdc0832e4",
    "source": "fresh fact_get with_proof=true",
    "file": "sources/60541c9bdc0832e4.P.md",
    "sha256": "de0ef77d48087beb64d5a1cfb08328812d6fa597476597bbb205af8685941083",
    "exact_native_string": true,
    "packaging_terminal_lf_removed": true
  }
]

<!-- END SOURCE_BINDINGS.json -->

<!-- BEGIN sources/results.json -->
[
  {
    "source_count": 96,
    "source_minor_radius": 6.0,
    "azimuth_quadrature": 512,
    "collocation_count": 192,
    "rank": 96,
    "singular_max": 0.027994483058274254,
    "singular_min": 1.6761239416675361e-09,
    "coefficient_l2": 2759.213845650529,
    "off_grid_trace_max": 4.532827138785689e-12,
    "sample_min_abs_q": 0.0012746828895975574,
    "sample_max_abs_q": 2.1415449514678233,
    "sample_argmin_theta": 1.2218525130898223,
    "sample_winding": -1.0000000000000004,
    "max_neighbor_phase_step": 2.793532873244909,
    "sample_min_phase_derivative": -308.70364212459015,
    "sample_max_phase_derivative": 14.199721892835857,
    "optical_defect": -4.538378561846912e-09,
    "far_l2_squared": 1180315.9077688232,
    "forward_real": -1631.6738983962841,
    "forward_imag": 7474.437802934059,
    "elapsed_seconds": 3.8690719604492188,
    "status": "EXPLORATORY_FLOATING_POINT_NOT_CERTIFIED"
  },
  {
    "source_count": 144,
    "source_minor_radius": 6.0,
    "azimuth_quadrature": 768,
    "collocation_count": 288,
    "rank": 144,
    "singular_max": 0.04199172458741155,
    "singular_min": 1.5872229249915015e-12,
    "coefficient_l2": 2252.888671222317,
    "off_grid_trace_max": 1.6325281251365082e-13,
    "sample_min_abs_q": 0.0012746828866156076,
    "sample_max_abs_q": 2.1415449514737275,
    "sample_argmin_theta": 1.2218525130898223,
    "sample_winding": -1.0,
    "max_neighbor_phase_step": 2.793532878630619,
    "sample_min_phase_derivative": -308.7036430042892,
    "sample_max_phase_derivative": 14.19972190186772,
    "optical_defect": -5.09680830873549e-09,
    "far_l2_squared": 1180315.907769041,
    "forward_real": -1631.6738983966693,
    "forward_imag": 7474.437802934879,
    "elapsed_seconds": 14.398980617523193,
    "status": "EXPLORATORY_FLOATING_POINT_NOT_CERTIFIED"
  },
  {
    "source_count": 192,
    "source_minor_radius": 6.5,
    "azimuth_quadrature": 768,
    "collocation_count": 384,
    "rank": 192,
    "singular_max": 0.05766050109693655,
    "singular_min": 3.2218258224520263e-12,
    "coefficient_l2": 2640.2890303906543,
    "off_grid_trace_max": 2.0985336423078868e-13,
    "sample_min_abs_q": 0.0012746828865576145,
    "sample_max_abs_q": 2.141544951473825,
    "sample_argmin_theta": 1.2218525130898223,
    "sample_winding": -1.0000000000000002,
    "max_neighbor_phase_step": 2.7935328786336364,
    "sample_min_phase_derivative": -308.7036430013818,
    "sample_max_phase_derivative": 14.19972190144542,
    "optical_defect": -5.0595190259628e-09,
    "far_l2_squared": 1180315.9077690253,
    "forward_real": -1631.6738983967175,
    "forward_imag": 7474.437802934817,
    "elapsed_seconds": 24.29931402206421,
    "status": "EXPLORATORY_FLOATING_POINT_NOT_CERTIFIED"
  }
]

<!-- END sources/results.json -->

<!-- BEGIN sources/refined.json -->
[
  {
    "source_count": 96,
    "dense_points": 65536,
    "dense_sample_winding": -0.9999999999999994,
    "dense_max_phase_step": 0.19244672815231112,
    "dense_min_abs_q": 0.0012149466062462535,
    "dense_min_phase_derivative": -2008.8620515182954,
    "dense_max_phase_derivative": 14.200038724045188,
    "dense_min_current": -12.801934863195866,
    "dense_max_current": 13.661080337277136,
    "phase_difference_3p5_to_3p7": -0.7913080255402161,
    "local_minima": [
      {
        "theta": 0.9470621198463764,
        "abs_q": 0.039387349288619394,
        "q_real": -0.02252836778097947,
        "q_imag": 0.032308449809742235
      },
      {
        "theta": 1.2209178311887205,
        "abs_q": 0.001214906064163293,
        "q_real": -0.00039799142442531465,
        "q_imag": 0.0011478674012379009
      },
      {
        "theta": 1.498895073952446,
        "abs_q": 0.039914934442691286,
        "q_real": 0.023375904920884705,
        "q_imag": -0.03235381060546194
      },
      {
        "theta": 3.2693629219894924,
        "abs_q": 0.0029658717487838792,
        "q_real": -0.001244929348164725,
        "q_imag": -0.0026919409630065255
      },
      {
        "theta": 3.834884284841663,
        "abs_q": 0.8831427472531024,
        "q_real": 0.8702914851863944,
        "q_imag": -0.15011276707134802
      },
      {
        "theta": 4.361331456763159,
        "abs_q": 1.6720147756320378,
        "q_real": -1.5018081337966143,
        "q_imag": -0.7349868972942204
      }
    ],
    "status": "FLOATING_POINT_UNCERTIFIED_NO_ACTUAL_ZERO_OR_DEGREE_PROOF"
  },
  {
    "source_count": 144,
    "dense_points": 65536,
    "dense_sample_winding": -1.0000000000000013,
    "dense_max_phase_step": 0.1924467310099898,
    "dense_min_abs_q": 0.0012149466032210954,
    "dense_min_phase_derivative": -2008.8620820368083,
    "dense_max_phase_derivative": 14.200038732591661,
    "dense_min_current": -12.80193486442936,
    "dense_max_current": 13.661080336237395,
    "phase_difference_3p5_to_3p7": -0.7913080255580063,
    "local_minima": [
      {
        "theta": 0.9470621648186119,
        "abs_q": 0.03938734928555971,
        "q_real": -0.02252838751853778,
        "q_imag": 0.032308436043195776
      },
      {
        "theta": 1.220917831190833,
        "abs_q": 0.001214906061097623,
        "q_real": -0.0003979914227936199,
        "q_imag": 0.0011478673985589327
      },
      {
        "theta": 1.4988950963424055,
        "abs_q": 0.03991493443971843,
        "q_real": 0.02337589563979181,
        "q_imag": -0.0323538173074613
      },
      {
        "theta": 3.2693629219900364,
        "abs_q": 0.002965871705739337,
        "q_real": -0.0012449293373073267,
        "q_imag": -0.0026919409206029588
      },
      {
        "theta": 3.834884284883624,
        "abs_q": 0.8831427472698774,
        "q_real": 0.8702914851211587,
        "q_imag": -0.15011276754824832
      },
      {
        "theta": 4.361331457222361,
        "abs_q": 1.672014775625502,
        "q_real": -1.5018081352756136,
        "q_imag": -0.7349868942572932
      }
    ],
    "status": "FLOATING_POINT_UNCERTIFIED_NO_ACTUAL_ZERO_OR_DEGREE_PROOF"
  },
  {
    "source_count": 192,
    "dense_points": 65536,
    "dense_sample_winding": -0.9999999999999997,
    "dense_max_phase_step": 0.19244673101091464,
    "dense_min_abs_q": 0.0012149466031566778,
    "dense_min_phase_derivative": -2008.8620820563444,
    "dense_max_phase_derivative": 14.200038732081657,
    "dense_min_current": -12.801934864392416,
    "dense_max_current": 13.661080336217498,
    "phase_difference_3p5_to_3p7": -0.7913080255578286,
    "local_minima": [
      {
        "theta": 0.9470621345412155,
        "abs_q": 0.03938734928573275,
        "q_real": -0.022528374231395004,
        "q_imag": 0.03230844530841015
      },
      {
        "theta": 1.2209178311903215,
        "abs_q": 0.0012149060610485264,
        "q_real": -0.00039799142291896406,
        "q_imag": 0.001147867398463509
      },
      {
        "theta": 1.4988950733260076,
        "abs_q": 0.03991493443970572,
        "q_real": 0.023375905178621093,
        "q_imag": -0.0323538104155619
      },
      {
        "theta": 3.2693629219898064,
        "abs_q": 0.002965871705719666,
        "q_real": -0.0012449293361259106,
        "q_imag": -0.00269194092112765
      },
      {
        "theta": 3.8348842843908035,
        "abs_q": 0.883142747269884,
        "q_real": 0.870291486080625,
        "q_imag": -0.15011276198569992
      },
      {
        "theta": 4.361331454350005,
        "abs_q": 1.6720147756255637,
        "q_real": -1.501808125969665,
        "q_imag": -0.7349869132723976
      }
    ],
    "status": "FLOATING_POINT_UNCERTIFIED_NO_ACTUAL_ZERO_OR_DEGREE_PROOF"
  }
]

<!-- END sources/refined.json -->

<!-- BEGIN sources/barrier.json -->
{
  "status": "NUMERICAL_EVIDENCE_ONLY_NOT_AN_ERROR_CERTIFICATE",
  "intervals": [
    {
      "interval": [
        0.0,
        0.2
      ],
      "sample_actual_endpoints": [
        0.000803805932852076,
        0.19993368696025685
      ],
      "phase_rise": 1.8721058938232997,
      "interval_min_abs_q": 0.33595547703964357,
      "interval_min_phase_derivative": 9.222864209610877,
      "interval_min_current": 1.0823390418347953
    },
    {
      "interval": [
        5.5,
        5.7
      ],
      "sample_actual_endpoints": [
        5.500029056703633,
        5.699925928124981
      ],
      "phase_rise": 1.2989372298637463,
      "interval_min_abs_q": 1.2385847100935998,
      "interval_min_phase_derivative": 5.92256076885375,
      "interval_min_current": 10.800615967384962
    },
    {
      "interval": [
        5.0,
        5.3
      ],
      "sample_actual_endpoints": [
        5.000047193652157,
        5.2999404376838
      ],
      "phase_rise": 1.0088173799236024,
      "interval_min_abs_q": 1.7030314077303899,
      "interval_min_phase_derivative": 2.103843582032089,
      "interval_min_current": 7.551656897558438
    },
    {
      "interval": [
        4.8,
        5.2
      ],
      "sample_actual_endpoints": [
        4.800054448431567,
        5.199944065073504
      ],
      "phase_rise": 0.876920687776428,
      "interval_min_abs_q": 1.7777296417802115,
      "interval_min_phase_derivative": 0.906755355436877,
      "interval_min_current": 3.8895736143721162
    }
  ]
}

<!-- END sources/barrier.json -->
