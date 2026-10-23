# R6 — Moving actual-target real sources on one fixed deep housing

execution_backend: PHAROS. Worker closuredeep. AUTHOR_UNVERIFIED.
One bounded whole consumer. No fact_submit, new fact, or automatic successor.
All new arguments are internal to P.md; R5, R46 and N59 are not predecessors.

## Physical objects and the independent common-field input

Fix the original k>0 and d in S², an orthonormal frame with e3=d, and
p(x)=exp(ik x3) with coefficient exactly one. A legal CB material is
nonempty, bounded and path connected, with compact connected embedded
one-sided smooth complete boundary and connected own exterior. Its actual
total field is U_E=p+s_E, with zero complete wall trace and outgoing s_E.
Use FF4: s_E(Rω)=exp(ikR)F_E(ω)/(4πR)+O(R^-2). Material normals point
into their own fluid. An infinity superscript below is ORDINARY far field,
equal to FF4/(4π).

Let C_b={(sqrt(x1²+x2²)-32/k)²+x3²<b²},
G_b=R³\closure(C_b), B=C_(8/k), and b_*=237/(50k).
Keep EXACTLY the nonzero real finite Fourier
profile f and its physical normal-graph family B_a from accepted
ac6edaca56e3ddfa: x_a(y)=y+a f(y)ν_B(y), y in ∂B. The profile is not
reselected. The frozen first-H amplitude, when discussed, is
a_H=t0(R_0,V_0)_R/||V_0||_X² from that fact's actually selected instance.
Here t0=1/4, D* is its frozen initial inner material,
R_0=Obs(U_B-U_D*), V_0=Obs E_B(q_B f), q_B=∂ν_B U_B,
E_B is the complete outgoing Dirichlet solver, and the subscript R
denotes the real part of the Hermitian X inner product.
It is a fixed number, not an additional selectable small parameter.

The fixed observers are
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C) and
Yplus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).
The sphere component is the COMPLETE complex FF4; each volume multiindex
of order at most two is counted once. All geometry stays inside 44/k;
the complete outgoing weak sphere is 45/k. Obs denotes these observations.

CW is an INDEPENDENT input: on an open interval containing a compact
interval I containing 0, actual fields W_a are supplied on all G_(b_*),
solve Helmholtz there, agree with U_(B_a) on its entire exterior, and
depend smoothly on a on every compact subset. The family includes the
accepted W_0 of b0d83d237e1e7fff. Supply finite mixed seminorms on the
fixed housing neighborhood used below, through every order that is used.
Every B_a is legal and contains that housing with a positive common gap.
This input is not deduced from finite jets, nor from the unaccepted R5.

P1 chooses ONCE a physical minor radius
b in (3799/(800k),3801/(800k)), and hence C=C_b, Γ=∂C.
The choice uses only accepted stationary data. It gives an actual phase
witness for g_0=W_0|Γ and independence of
f_0=(Re g_0,Im g_0,cos φ). No shell spectral hypothesis is assumed.
Put x0=(32/k)e1. The original cavity is K0=B_(z1/k)(x0),
with z1 the first positive
zero of spherical j1. Its same three real normalized eigenfunctions are
φ_j(x0+rω)=N_cav j1(kr)sqrt(3/(4π))ω_j, j=1,2,3,
where N_cav>0 gives L²(K0) normalization, and
q_cav=N_cav k j1'(z1)<0. All three are retained.

Let V=U_C, P the complete outgoing Dirichlet Poisson map of C, and P_y
its kernel per physical area. Define
g_a=W_a|Γ, f_a=(Re g_a,Im g_a,cos φ),
H^0(a)=P f_a, F^0=(H^0)^infinity,
G^0=(F^0)*F^0, b^0=4πF^0(-d), c0=(1,i,0)^t.
The adjoint in F*F uses the full L²(S²) inner product with ordinary
area; c0* is its usual conjugate transpose. The azimuthal angle is φ.
For the theorem on ALL of I the explicit additional test is
G^0(a)≥γ I_3 for some γ>0 throughout I. P1 proves this test on a
positive neighborhood of a=0, using CW and the native stationary data.
It is not asserted on every supplied CW interval or at a_H.

## One finite real source that tracks the actual moving target

Fix any finite derivative order J≥2 and positive tolerances for the
source approximation and its derivatives through J in Yplus. There is
ONE finite physical-area partition (Q_p) of Γ, with distinct fixed
sample points y_p, and arbitrarily small CONSTANT real vectors e_p,
such that the actual row law is

 r_p(a)=∫_(Q_p) f_a dS+e_p
       =r_p(0)+∫_(Q_p)(Re(g_a-g_0),Im(g_a-g_0),0)dS.       (S1)

The finite number m is fixed on I. All rows are real, nonzero and have
distinct unit directions ξ_p(a)=r_p(a)/|r_p(a)| throughout I; they avoid
the two cavity poles. These facts are achieved on the WHOLE compact
one-dimensional interval by the generic-constant construction in P3,
without changing the target or adding incident coefficients. One common
protected open tuning patch and two polar charts miss all swept entries.
The six controls are precisely the original quadratic-profile controls
on this one protected patch; once selected they remain fixed.

Set H=Σ_p P_(y_p)r_p^t, F=H^infinity, G=F*F, bvec=4πF(-d),
E=c0*G c0, N=-Im(c0*bvec), and

 ρ=N/(kE), c=ρ c0, A=A^t real, A33=0,                  (S2)
 A11=Re(bvec_1)/ρ-kG12,
 A12=A21=Im(bvec_1)/ρ+kG11=Re(bvec_2)/ρ-kG22,
 A22=Im(bvec_2)/ρ+kG12,
 A13=A31=Re(bvec_3)/ρ-kG23,
 A23=A32=Im(bvec_3)/ρ+kG13.                            (S3)

The mesh and perturbation inequalities in P4 give
G≥γ I_3/2, 3/4≤ρ≤5/4, (A-ikG)c=bvec, and
||(A-ikG)^-1||≤2/(kγ). All Gram cross terms and the third equation
remain; no load is adjusted independently. For the source predictor
S_src=V+Hc, P4 gives explicit bounds Q_r on

 sup_I ||∂_a^r Obs(S_src-W_a)||_Yplus≤Q_r, 0≤r≤J,       (S4)

and these Q_r can meet the preassigned finite list of tolerances with
this one initially selected finite mesh. The source coefficient c3=0
is a consequence of the full three-equation passive construction; the
ACTUAL physical third coefficient below is neither set to zero nor
discarded.

For a pre-existing native-type finite base design whose passive target
uses (S3), (S1) is used with its EXACT
r_p(0), cells, points and constants e_p. All base data are then unchanged.
The same derivative formulas hold and validity is guaranteed on a local
positive interval if the base margins pass. No new generic perturbation,
mesh, tuning patch or channel is permitted to repair a frozen design;
whole-interval margins must be checked for that literal design.

## Explicit derivative and route law

On the fixed housing, r_p'=∫_(Q_p)(Re g_a',Im g_a',0)dS,
r_p''=∫_(Q_p)(Re g_a'',Im g_a'',0)dS and
H'=ΣP_y r_p'^t, H''=ΣP_y r_p''^t. Parameter/spatial mixed
derivatives differentiate the same complete P_y kernel. P2 derives
g_a' from the actual outer shape law, with current q_(B_a), and the
second derivative from the full moving boundary condition.

The complete source derivatives include

 G'=F'^*F+F*F',
 G''=F''*F+2F'^*F'+F*F'', bvec^(r)=4πF^(r)(-d),
 ρ'=(N'-kρE')/(kE),
 ρ''=(N''-kρE''-2kρ'E')/(kE).                         (S5)

P4 supplies all A derivatives and the general mixed formulas. To specify
a two-coordinate physical traversal without inventing another outer
family, put q=s a and evaluate EVERY object at q; then
∂a T=s T', ∂s T=a T', ∂as T=T'+as T''.
This is a reparametrized one-dimensional family, not an independent
two-parameter controller theorem.

P5 constructs smooth disjoint normal-ended routes on ALL of I. In a
fixed radial collar of K0, a localized angular vector field rotates the
entry ξ_p(0) to the moving ξ_p(a), is zero on the two polar charts and
six-control support, and is zero near Γ. Its ambient flow transports
initial disjoint routes, preserving their radial straight ends. Let
ℓ_p(a) be their ACTUAL dimensionless lengths. With the original full-cell
constants μ>0 and γ_cell>0 of native428, set

 β_p=μ^-1 log(|r_p|/[γ_cell sqrt(3/(4π))ℓ_p³]),
 R_p(h,a)=hℓ_p(a)(1+hβ_p(a)), t_h=h³exp(-μ/h).           (S6)

R_p is a dimensionless radius; physical radii are R_p/k. Rebuild literal
circular distance tubes and the original smoothed minimum at h²/100.
Do not transport old circular cross-sections as ellipses. P5 gives first
and mixed length, strength, direction, β and radius derivatives and
finite complete geometric costs, with no unpriced routing assumption.

## Physical realization and what its derivatives do and do not prove

Apply accepted428d11a65fe08077 to this one supplied compact path. Its
entire I1–I5 are supplied in P5–P6. Its fixed-B optional I6 is replaced
here by the directly checked gap C⊂⊂B_a, which is enough for nesting.
All six real roots solve Re Z(h,a,u_h(a))=t_h² A(a). For one jointly
INITIAL positive h, the same original-plane actual fields satisfy

 sup_I ||Obs(U_(D_h(a))-W_a)||_Yplus≤Q_0+E_plus(h),
 E_plus(h)→0.                                         (S7)

The full source/passive/background identities are
Hhat=t_h^-1 w^phys, Fhat=Hhat^infinity,
Ghat=Fhat*Fhat, bhat=4πFhat(-d),
chat=(A-ikGhat)^-1 bhat, U_(D_h)=v_h^phys+Hhat chat.     (S8)
There are three actual entries of chat and three moment equations.

For all sufficiently small initially selected h, every D_h(a) is legal,
has genus m, positive channel radii ≥ℓ_min h/(2k), complete reach
≥c_geo h²/k and a uniform positive gap to B_a. On the same protected
polar charts Ψ_±(ζ)=x0+(z1/k)(ζ1,ζ2,±sqrt(1-|ζ|²)),
the normalized conormal approaches
κ(a)(ζ1+i ζ2), κ(a)=-q_cav ρ(a)sqrt(3/(4π))>0.
The actual charts have unique rank-two zeros, a nonzero annulus and
winding one, with uniform margins after the stated same-h test.

P7 derives EXACT first/second/mixed physical derivatives, including
moving moments, the full load, Gram, six roots, background and all three
coefficients. Its explicit fixed-h price is assembled from the pulled
saddle coefficients, its inverse and the six-root inverse. It includes
t_h^-1 and products which can cost t_h^-2. All fixed spatial, parameter,
normal, area and regraph costs are finite and recorded.

Neither S7 nor smoothness implies a small derivative of the finite-h
source error. P8 gives the exact signed derivative defect and the extra
same-h tests needed for physical C1/C2 tracking. Those tests are NOT
claimed to pass. In particular this theorem proves smooth leading-source
tracking and smooth physical realization with uniform C0 accuracy; it
does not prove h-uniform differentiated transmission or renewal.

## Occupancy, frozen endpoint and exact scope

At a=0 the deep phase/Gram premise is established from native stationary
sources, and the entire new finite deep design has an actual positive-h
realization by native428. Thus the local conditional input is occupied
once CW is supplied on a positive interval. No actual moving CW theorem
is accepted in this packet. No full G_D continuation of W_a is used.

This new deep initialization is not the shallow literal first-H body.
To use the construction at the frozen a_H one must prove CW on an interval
containing [0,a_H], check the full continuous and finite Gram/ρ/route/control
margins there, preserve the literal start if that is demanded, and pass
all transmission, conormal, geometry, residual and derivative budgets at
the SAME old h. A relocation from the first-H housing to this deep housing
needs a separate physical corridor. P9 states these tests exactly.

R5's unaccepted positive radius is not compared with a_H. Even its
acceptance would not establish a_H in that interval. Neither a_H nor h
is silently shrunk or reselected. No invariant class, next-H success,
exact finite atomic match, or exact distinct equal-FF4 pair is claimed.

Accepted inputs at used scopes: be009316fe50f7a8, b0d83d237e1e7fff,
ac6edaca56e3ddfa, edce6d1507222d53, 428d11a65fe08077 and
9c6765dbbdd8695f. The original exact CB problem remains open.
