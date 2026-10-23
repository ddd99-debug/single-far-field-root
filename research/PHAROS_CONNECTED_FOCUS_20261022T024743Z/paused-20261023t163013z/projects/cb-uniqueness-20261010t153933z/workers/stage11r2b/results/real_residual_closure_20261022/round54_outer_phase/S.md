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
