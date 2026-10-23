# Fixed-body nonlinear phase costs and the unpaid target-renewal interface

execution_backend: PHAROS. Worker closurebudget, bounded round 1.
Status: AUTHOR_RESEARCH / UNVERIFIED. This is one complete proposition with
an internal proof and a precise unsuccessful iteration interface. No native
submission is authorized. Historical AUTHOR headers in native source copies
do not alter their accepted status.

## Physical data and norms

Fix k>0 and d in S² before geometry, and keep only p(x)=exp(ik d·x), with
coefficient one. A legal CB material E is a nonempty bounded path-connected
open set in R³ with compact connected embedded one-sided C∞ complete boundary
and connected own exterior G_E=R³\closure(E). Its actual total field U_E=p+s_E
solves Helmholtz on all G_E, is zero on all its wall, and s_E is outgoing.
Normals point from material into its own fluid. FF4 is
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Fix ONE strictly nested pair D,B with connected shell, positive gap, and
closure B contained in {|x|<44/k}. Both are legal CB. The inner material has
an actual transverse conormal zero. This includes any once-qualified native
ac6edaca56e3ddfa reference pair at its one finite n and positive h*, with its
marked actual q_D charts. The initial design and h* are never reselected;
actual channels may deform within the proved positive margins. E_D and Λ_D denote
the complete outgoing Dirichlet solver and its material-normal trace.

On Γ=∂D write q=∂ν U_D, H=div_Γν and J=Im(conj(q)∇_Γq). In one actual
q-coordinate disk choose the nested annuli A,A0,A1 of native N37,
fact_id 91c17995419db195. Fix a real smooth profile r supported in A1 with
physical-area integral zero. All its seminorms are fixed. Choose the finite
N37 phase/amplitude lists for both signs, with positive baseline circulation,
and write

 h_N^s=Σ_a a_a^s cos(Nφ_a),   s∈{+1,-1},
 g_N^s=H(h_N^s)²+2h_N^s Re[Λ_D(qh_N^s)/q],
 W_N^s=-E_D(qh_N^s),         V_r=(i/4)E_D(r/conj(q)).

The compensator is for the TOTAL carrier. All supported quotients use the
nonzero-q annulus and smooth zero extension. Every wall, radiative term,
mixed carrier, original load and fluid component belongs to these operators.
The phases are fixed, affine in q coordinates, and have fixed noncollision
margins. Their physical oscillation length is comparable to 1/N.

Let Z be the complete N37 norm: the sum of the supremum of the full FF4
holomorphic extension on a fixed complex angular neighborhood of real S²,
and the field supremum on a fixed positive complex tube around the entire
wall of B. All its clearances are chosen once. Put
m_N=max_s ||W_N^s||_Z>0 for all sufficiently large integers N.

The separate master norms, which are not identified with Z, are

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C).

The sphere component is full FF4. The norms are squared sums, with Cartesian
derivatives through order two once in the volume term and the function,
covariant gradient and covariant Hessian in the sphere term. They are real
Hilbert norms on outgoing observations. P proves a bounded Z→Yplus transfer
on these complete outgoing fields.

For ε>0 and integer N put
t=√(εN) and
P_j(ε,N)=√ε N^(j+1/2)+εN^(j+4), j=0,1,....
C^j wall norms mean maximum covariant derivative suprema through j.
Constants can depend on this fixed physical body, complete inverse, q chart,
annuli, r, phases, cutoffs and observation clearances, but not on ε,N.

## Proposition: complete costs on the fixed body

1. The physical amplitude path, for 0≤τ≤1, is

 ρ_D(τ)=τt h_N^s+(τ²t²/2)g_N^s.                         (S1)

For all sufficiently small members selected below it is a lawful actual
path on the whole material and has a fixed-collar ambient realization
Ψ_D(τ)=I+w_D(τ), supported in {|x|<44/k}. B stays fixed. In Z,

 sup_τ ||U_D(τ)-U_D-τ²ε sV_r||
 ≤ ε d(ε,N),
 d(ε,N)=C/N+√(N/ε)m_N+C√ε N^(13/2).                    (S2)

This estimate holds when tN³≤c and the graph path is inside the fixed
forward ball. The entire field excursion is O(ε), once d→0. It is not
estimated only by a larger O(√ε) geometry bound.

2. There are TWO precise selections with d→0 and P_j→0 for every fixed j.

The original native sequence is ε_N=m_N and t_N=√(Nm_N).
For a prescribed ε, choose N0 from N37 once, and define

 N(ε)=min{n≥max(N0,ceil(log(1/ε))): √n m_n≤ε}.             (S3)

This exists for every sufficiently small ε, uses neither monotonicity nor
a lower decay rate, and satisfies
N(ε)→∞ and N(ε)=O_β(ε^-β) for every β>0.
The same choice works for all finite orders. No continuity through integer
switches is asserted or required for the individual smooth τ-paths.

For either selection, every fixed j and every 0<α<1/2 have finite constants
C_j,α such that the complete forward ambient path cost is ≤C_j,α ε^α.
In particular α=1/4 can be used at EVERY fixed order, with different constants.

3. More explicitly, write L=1/k and
|v|_j=max_(0≤i≤j) L^(i-1)||D^i v||∞, and charge a path by
a_j=∫_0^1 |∂τ w_D(τ)|_j dτ.
There are finite extension and physical constants such that

 a_j≤E_j C_j P_j(ε,N).                                  (S4)

All inverse-map C^j path costs obey the same type of bound; normal, metric,
physical-area and reciprocal-area C^j costs obey C_j P_(j+1); complete
pulled field and scalar-conormal C^j costs on smaller complete-wall collars
obey C_j P_(j+6). Each therefore has an ε^α bound for all α<1/2.
The constants include the ACTUAL collar widths and their inverse powers,
whole-wall chart derivatives and the COMPLETE weak inverse K_D.

On the unchanged fixed zero-wall H¹ space inside the sphere 45/k, the full
operator remains invertible with norm ≤2K_D if
K_D C_A sup_τ||Dw_D(τ)||∞≤1/2, where C_A=40(1+k²) suffices.
Its difference from the reference inverse is ≤2K_D² C_A sup||Dw_D||∞.
The original plane-wave load is unchanged. No reduced three-mode inverse
or h-uniform bound replaces K_D.

After one finite low-order smallness choice, the gap, complete reach and
all marked channel clearances stay at least half their positive initial
bounds; all CB conditions and the number/topology of channels are preserved.
The actual q-zero and a smaller q-coordinate disk persist, with priced
coordinate and physical-area transport. These geometric conclusions do NOT
renew the target approximation condition below or the old Schur root.

4. The power boundary is sharp for these fixed carrier lists. For every
fixed integer j≥0, for all sufficiently small selected members,

 ||ρ_D(1)||_Cj ≥ c_j √ε N^(j+1/2).                       (S5)

This remains true upon adding ε times any fixed ordinary smooth height.
The corresponding ambient endpoint/path cost has a comparable lower bound.
In particular cost/√ε→∞; a uniform exponent 1/2 is false for these graphs,
while every exponent strictly below 1/2 is available. If r≠0, then
||Obs(U_D(1)-U_D)||_X is comparable to ε, so these statements also concern
the ACTUAL nonzero field increment. They do not compare cost to the
pre-existing two-body residual. For r=0 the baseline still costs geometry,
but its normalized phase signal is zero.

A useful exact test is ε→0 with N=ceil(ε^-β), 0<β<1/13. The physical
normalized response still tends to sV_r and the paths are C² small, yet
(S5) diverges whenever j+1/2>1/(2β). This fixed algebraic-frequency choice
therefore has no all-order vanishing/Hölder geometry certificate. It does
not rule out other frequency choices or other actuators.

## Realizing a fixed ACTUAL target: explicit conditional scope

Fix the current actual pair above and R=Obs(U_B-U_D), e=||R||_X>0.
SUPPLY real smooth ordinary heights f on ∂D and σ on ∂B, the fixed r above,
and a positive profile scale b, such that, using the true current q_B,

 A=Obs{E_D(qf)-V_r-E_B(q_B σ)},
 ||bA+R||_X≤e/8.                                       (S6)

This is a quantitative target-membership assumption. It is not supplied
by N37, by this proposition, or by the existence of a transverse zero.

For every sufficiently small prescribed 0<θ≤1/4 put ε=θb and choose (S3).
Use the SINGLE inner graph and actual outer graph

 ρ_D(τ)=τt h_N^+ + τ²(t²g_N^+/2+εf),
 ρ_B(τ)=τ² εσ.                                         (S7)

They admit disjoint fixed-collar ambient realizations. P pays every
ordinary/carrier, ordinary/compensator and two-body term in the same complete
physical maps. There is an explicit d_total(ε,N;f,σ)→0 such that, whenever

 d_total≤e/(8b),                                        (S8)

the actual endpoints satisfy

 ||R^+-(1-θ)R||_X≤θe/4,
 (1-5θ/4)e≤e^+≤(1-3θ/4)e,                              (S9)
 max_τ ||R(τ)||_X≤e+θe/4.

For every fixed order all the complete path, inverse, wall and field costs
are ≤C_j,α(θb)^α, α<1/2. If Δ=e-e^+, then
3θe/4≤Δ≤5θe/4 and the same costs are ≤C'_j,α(b/e)^α Δ^α.
This is a physical one-step implication for profiles selected at this
ONE base, not a theorem that these profiles exist at every updated pair.
No old outer conormal replaces q_B.

## What this resolves and what it leaves open

This is case (b), increasing oscillation on one body, with complete costs.
It is stronger than only case (a), a sequence of newly selected designs.
It supplies no case (c) trajectory of realized NEW targets satisfying (S6),
(S8), a nonstalling residual law and simultaneous cumulative allowances.

For changing designs all constants must carry the design index. Small seed
error and finite cost separately do not place the same member below its own
threshold. For successive updates on the frozen design, current fields,
q/area charts, normalized profile seminorms, supported kernels, inverse
bounds, frequency threshold and any retuning drift must be requalified.
Fixed h prevents scale collapse but supplies none of those quantitative
target bounds automatically.

R31 author 8fadd07da15c0ce2 is only the requested conditional consumer.
Its small total C² allowances and all-fixed-order summability have not
been filled. N48 author aa3fb4b0dd8e6d90 gives a lead for (S6) at its own
newly selected instance and different strong norm, not an accepted target
certificate for this frozen ac6 member or its next residual.
Native aa9b6ba2ea9d515f gives a true moving-input step only on its independent
Gevrey balls with output order s_+>s. Native edd0edcc980e8fcc controls a
different, retuned map on separated exposed supports; it cannot be
substituted for the unretuned response in (S2)/(S6).
Native c9b870abbc056ca4 excludes any purported separated exact endpoint
whose reference lies in its specified strong analytic near-sphere class.
No new theorem here removes that countercheck or asserts an exact CB pair.
