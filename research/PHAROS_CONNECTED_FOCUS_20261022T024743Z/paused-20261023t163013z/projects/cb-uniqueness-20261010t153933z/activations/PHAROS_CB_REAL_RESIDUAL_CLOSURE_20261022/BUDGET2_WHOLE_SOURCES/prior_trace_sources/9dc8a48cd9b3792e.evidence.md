# Exact finite physical source and the remaining real phase at first H

execution_backend: PHAROS. Worker closureprice, bounded round 3.
Status: AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.
The result below is one internally proved source/price reduction. It does
not assert the unproved strict comparison (S14).

## 1. Original problem and the frozen instance

Fix the original k>0 and d in S² and the sole incident field
p(x)=exp(ik d·x), with coefficient one. A legal CB material is a nonempty
bounded path-connected open subset of R³ with compact connected embedded
one-sided C∞ complete boundary and connected own exterior. Its complete
sound-soft total field is U_E=p+s_E. The scattered field is outgoing and
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2); F_E is the full complex FF4.
Material normals point into the corresponding own exterior.

Use ONE instance of accepted fact ac6edaca56e3ddfa, already qualified and
already updated once. All of its parameters and physical geometry are
frozen. In its frame e3=d, B0 is the solid torus with major radius 32/k
and minor radius 8/k. Let Σ0=∂B0, ν0 its material normal, Y0 its standard
periodic parameterization, and W0 the accepted continuation of U_B0.
Cδ is the torus with minor radius 8/k-δ, Γδ=∂Cδ, and
Yδ=Y0-δν0. The already selected δ>0 lies in the paid continuation collar.
Let g=W0|Γδ, Eδ the complete outgoing Dirichlet solver on G_Cδ, and
Pδ,y its kernel per unit physical area. Thus W0=U_Cδ+Eδ g.

The finite even n, s=2π/n≤1, positive h, all n² routes, mouths,
roundings, real source rows, real symmetric Schur target A_n and all six
physical roots are fixed. D* denotes the resulting entire inner material.
The complete executed outer path is

  Y_u=Y0+u f ν0,  Σ_u=∂B_u,  0≤u≤a,                  (S1)

where f is the once-selected real trigonometric polynomial and a is the
actual accepted first-H step. D* and its entire physical solution are
unchanged. Let Ψ_u be the accepted ambient realization of this graph,
q_u=∂ν_u U_Bu the NEW original-plane conormal, E_u the complete outgoing
solver for B_u, and Λ_u its outgoing DtN with material normal.

The fixed observation spaces are

  X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
  Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C),             (S2)

with full FF4 in the second entry and the fixed native Cartesian and
covariant derivative norms. Obs denotes these observations. Write
R_u=Obs(U_Bu-U_D*) and e_u=||R_u||X. The source scale ell>0, angle
0<η≤1, t0=1/4 and v0>0 are the original ac6 constants. In particular,

  (1-η/16)s²ell≤e0≤(1+η/16)s²ell,
  e_u≥47e0/64, e_u≤e0,
  a≤t0 e0/v0, a||f||∞<δ/256.                        (S3)

All geometries lie inside 44/k. Both own exteriors, all boundary and
material connectedness conditions, the positive h channel scales, the
complete pair inverses and the gap >15δ/16 are those of the accepted
executed path. No new gap, grid, channel or h is chosen in this result.

## 2. Exact finite-h source, including its finite atomic information

Put t_h=h³exp(-μ_ch/h), where μ_ch is the fixed first transverse channel
constant. At the SAME six-root solution let w_h,j, j=1,2,3, be all three
complete physical lifts and v_h^bg the complementary original-plane
field. Put Hhat_h=w_h/t_h, Fhat_h=Hhat_h^∞, where ∞ means FF4/(4π),
and retain the full linked system

  Ghat_h=Fhat_h*Fhat_h, bhat_h=4πFhat_h(-d),
  c_h=(A_n-ikGhat_h)^(-1)bhat_h,
  U_D*=v_h^bg+Hhat_h c_h.                              (S4)

Here * is conjugate transpose with the full sphere integral. None of the
three coefficients, cross Gram entries or background is discarded.
Define complex physical trace measures on Γδ by

  μ_h,j=t_h^(-1)Tr_Γδ(w_h,j)dS,
  ν_bg=Tr_Γδ(v_h^bg-U_Cδ)dS,
  Ξ_h=g dS-ν_bg-Σ_(j=1)^3 c_h,j μ_h,j.                 (S5)

For each actual aperture A_p,h, with its original endpoint y_p, let
m_pj=μ_h,j(A_p,h), and let
σ_pj=μ_h,j|A_p,h-m_pj δ_y_p, with δ_y_p the unit point mass at y_p.
These complex spread measures have zero
mass, and μ_h,j=Σ_p(m_pj δ_y_p+σ_pj) EXACTLY. Thus

  Ξ_h=g dS-ν_bg-Σ_p b_p δ_y_p-Σ_(j,p)c_h,j σ_pj,
  b_p=Σ_j c_h,j m_pj.                                 (S6)

The atoms in (S6) are an exact bookkeeping decomposition together with
their spreads, not a claim that positive-h aperture traces are atomic.
Every old endpoint and the feedback endpoint are retained; the originally
replaced far endpoint has no physical aperture. No limit is taken.

On the actual new wall define the forward trace

  z_u(x)=-W0(x)+∫_Γδ Pδ,y(x)dΞ_h(y)=-U_D*(x),
  R_u=Obs E_u z_u.                                    (S7)

Equivalently z_u=-p+∫_∂D* Φ_k(x-y)q_D*(y)dS_y, where
q_D*=∂ν_D* U_D* and Φ_k(x)=exp(ik|x|)/(4π|x|).
That integral includes the complete inner
wall, cavity, channels, mouth rims and all roundings.
For each y∈Γδ, exterior uniqueness gives the exact kernel factorization

  Obs Pδ,y=∫_Σu (Obs P_Bu,x) Pδ,y(x)dS_x.              (S8)

The positive separation between Γδ and Σ_u makes (S8) a smooth transfer.
It does not continue U_Bu inside its wall. It removes the need to replace
g by -δq0 or Pδ by P0 in the representation of the residual.

## 3. Source-specific relative trace and an explicit real density

Let Kδ={x:dist(x,Σ0)≤δ/4}, a fixed complete collar in G_Cδ. There are
explicit finite constants Z_j, one for every fixed integer j≥0, obtained
from the frozen source, the full kernels on Kδ, and the original positive
source-error moduli, such that on the ENTIRE executed first-H path

  ||z_u∘Y_u||Cj(T²)≤Z_j e_u.                          (S9)

The constants are constructed in P §§3–4. In particular they use the
already paid Eplus(h)≤s²ell η/32, the actual finite quadrature cancellation,
the complete coefficient error and (S3). They are not defined as
||z_u||/e_u, and no arbitrary exterior-to-wall inverse is asserted.
There is no new order-dependent h or n selection. The constants may be
large and are not asserted uniform as δ→0 or across other designs.

For any specified λ>0 define directly from (S4)–(S7) and the new q_u

  m_(u,λ)=Re(z_u conjugate(q_u))/(|q_u|²+λ²),
  dμ_(u,λ)=m_(u,λ)dS_u,
  H_(u,λ)=Obs E_u(q_u m_(u,λ)).                        (S10)

This is a real smooth physical normal density with no division at a
conormal zero and no control inverse. If A_* bounds the physical area of
Σ_u, then

  ||μ_(u,λ)||TV≤A_* Z_0 e_u/(2λ),
  ||m_(u,λ)||Cj(Σ_u)≤B_j(λ)e_u, j≥0.                 (S11)

Here B_j has an explicit derivative recurrence in P §5, using Z_0,...,Z_j,
the actual q_u derivative bounds, λ and fixed chart conversions. Thus
all fixed derivative costs are paid, without smoothing a limiting atom.
This is a cost for this specified density, not yet a price theorem for
approximating the actual residual to relative error <1.

## 4. Exact signed discrepancy and what remains unresolved

Set J_u=Im(z_u conjugate(q_u)), a real phase density. Algebra gives

  D_(u,λ):=R_u-H_(u,λ)
   =Obs E_u[(λ² z_u+i q_u J_u)/(|q_u|²+λ²)].            (S12)

Equations (S5)–(S7) and P §2 expand this signed field in the original
finite source masses, zero-mass spreads, all c_h,j and ν_bg. No Q_src,
small-gap remainder, kernel-transport remainder or response-integral
remainder is introduced in this current-wall identity. Their physical
content has been retained in z_u and J_u, not proved zero or small by
renaming it. Taking a norm occurs only after the complete signed sum.

The original full-shell and outgoing Green identities imply

  ∫_Σu J_u dS_u=-k||F_(U_Bu-U_D*)||L²(S²)²/(16π²).     (S13)

This scalar does not bound the signed phase observation in (S12).
The first still-unproved comparison for the proposed density is

  β_λ=||D_(a,λ)||Yplus/e_a<1                           (S14)

for at least one λ whose actual costs B_j(λ) are retained. Neither (S9)
nor (S13) is claimed to establish (S14).

The regularization part can be paid at this fixed output. Apply accepted
2c98210dc59fde04, part 3, to the actual B_a: there are C_q>0, ε_q>0
and an integer N_q≥1 with area{|q_a|≤τ}≤C_q τ^(1/N_q) for
0<τ≤ε_q. Let P_* bound ||Obs P_Bu,x||Yplus over the first path and
C_P=max(1,P_*Z_0). For any 0<α<1 choose only controller parameters

  τ=min(ε_q,[α/(2C_P C_q)]^N_q),
  λ=τ min(1,sqrt[α/(2C_P A_*)]).                      (S14a)

Then ||Obs E_a[λ²z_a/(|q_a|²+λ²)]||Yplus≤α e_a.
All B_j(λ) costs remain in (S11). Thus the concrete sufficient unresolved
test is ||Obs E_a[iq_aJ_a/(|q_a|²+λ²)]||Yplus<(1-α)e_a.
The sublevel constants belong to this new actual wall; no uniform
sublevel margin over future states or cheap λ is claimed.

There is now a source-paid quadratic transport statement that was only
conditional on a relative wall-trace estimate in the preceding round.
Write the physical velocity on Σ_u as X_u=v_uν_u+w_u, with w_u tangential,
so v_u=f ν0·ν_u under the graph parameterization. The exact density law is

  ∂_u Ψ_u^*(J_u dS_u)
   =Ψ_u^*{[Im(v_uΛ_u z_u conjugate(q_u)
               -z_u conjugate(Λ_u(q_u v_u)))
              +div_Σu(J_u w_u)]dS_u}.                 (S15)

Using (S9) and complete fixed-neighborhood DtN bounds gives finite C_J with

  ||Ψ_u^*(J_u dS_u)-J_0 dS0||TV≤C_J u e0
                       ≤(C_J t0/v0)e0².               (S16)

For fixed λ the PHASE part of (S12), denoted
T_(u,λ)=Obs E_u[i q_u J_u/(|q_u|²+λ²)], also satisfies
||T_(a,λ)-T_(0,λ)||Yplus≤C_T(λ)a e0. The constant includes the new
Poisson kernel, new q, area and full inverse. These are upper estimates;
their constants were not part of the old e_* selection. More importantly,
the inherited exact finite-source T_(0,λ) is still present. Neither
quadratic scale nor a finite constant certifies (S14) at this fixed seed.

P §8 strengthens the earlier scalar diagnostic: even all-order relative
wall-trace bounds plus (S13) do not imply a contractive local real
projection. The diagnostic is an outgoing field on the actual B_a, not
the residual of a constructed legal inner material. It therefore refutes
only that weakened inference, not the actual-pair estimate (S14).

## 5. Conditional physical consumer and scope

If (S14) is independently proved with β_λ≤β<1, m_(a,λ) already is a
smooth real control. P §9 specifies a positive complete outer normal
step θ m_(a,λ) with nonlinear error ≤C_for θ²B_6(λ)²e_a² and

  e_next≤[1-θ(1-β)/2]e_a<e_a.                         (S17)

Its amplitude is an explicit minimum of the new complete inverse,
reach, gap and nonlinear margins. All ambient, inverse, physical-normal,
physical-area, finite regraph, field and conormal costs at each fixed
order are recorded there; the unchanged inner body keeps every original
channel and its full inverse. No such new step is executed or claimed
qualified because (S14) is unresolved. Even proving it once would not
renew a controller class or produce a legal distinct zero-residual limit.

This answers the assigned alternative (ii) at AUTHOR scope: exact source
transfer removes the asymptotic truncations and pays relative wall-trace
and specified real-density costs, while an exact signed physical phase
comparison remains open. There is no new accepted fact, positive residual
floor, ordinary/two-wall control obstruction, reseeding, or exact CB pair.
# Proof, full source ledger, and the remaining phase comparison

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All new steps below are internal to one coherent candidate. No step is
promoted to a fact. The current TASK forbids fact_submit and a successor.

## 1. Native inputs and the exact normalized original-load equations

Accepted ac6edaca56e3ddfa supplies the frozen finite positive-h instance,
the literal executed first-H path, all inequalities (S3), its independent
complete outer inverse neighborhood, and its unchanged inner geometry.
Its proof §8.2 prints the scalar source moduli used below. Accepted
affc6ad13adab66d supplies the complete finite rows, feedback, original
three-column Schur interpolation and same-root aperture/error formulas.
Accepted be009316fe50f7a8 supplies the original torus, its paid complete
collar, the physical source construction and its full complement.
Accepted 9c6765dbbdd8695f supplies the complete outgoing weak inverse,
fixed-order boundary estimates, actual shape and scalar conormal formulas.
Accepted edce6d1507222d53, part 1, supplies the original physical source
and full Green/FF4 identities. Accepted 2c98210dc59fde04, part 3, is used
only for the stated conormal sublevel estimate on the actual new B_a.

The two previous closureprice packets and their GM entries are AUTHOR
leads, not predecessors. In particular neither r_delta→r_* nor any R2
source or phase lemma is cited as established. Needed identities are
derived here. No new external theorem is imported independently of the
listed native facts.

At the original six-root solution the full physical identities are

  Z=t_h² A_n-ikG_h, G_h=F_h*F_h,
  b_h=4πF_h(-d), Zα_h=b_h,
  U_D*=w_h α_h+v_h^bg.                                 (P1)

Because Hhat_h=w_h/t_h, F_h=t_h Fhat_h and c_h=t_h α_h,
division of (P1) by t_h gives exactly (S4). The six real root equations
are still Re Z=t_h² A_n. The complex original load has not been freely
chosen. The full background compensates the lift volume forcing; only
their sum is the original homogeneous total field on the entire G_D*.

Let H_n=Σ_p Pδ,y_p r_p^T be the complete finite model at the original
source parameter zero; all rows are real three-vectors, including the
nonzero feedback row. Put F_n=H_n^∞, G_n=F_n*F_n,
b_n=4πF_n(-d), c0=(1,i,0)^T and

  ρ_n=-Im(c0*b_n)/(k||F_n c0||²), c_n=ρ_n c0.

The accepted full interpolation gives
(A_n-ikG_n)c_n=b_n, 3/4<ρ_n<5/4. This retains the third matrix equation
even though the model c_n,3 is zero. No assertion c_h,3=0 is made.
Subtracting this equation from (S4) gives the exact identity

  c_h-c_n=(A_n-ikGhat_h)^(-1)
                [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].        (P2)

Its plus sign before the Gram difference is essential. On the native
source box G_n≥g_K I and Δ_G≤g_K/2. Since A_n is real symmetric,
the imaginary part of c*(A_n-ikGhat_h)c is -k c*Ghat_h c.
Cauchy--Schwarz therefore bounds the inverse by 2/(k g_K).
Writing the native coefficient bound C_c=sup_box|c| and errors Δ_b,Δ_G,

  |c_h-c_n|≤e_c=2(Δ_b+kΔ_G C_c)/(k g_K).               (P3)

This estimate accounts for all three coefficients and all Gram entries.
No derivative of a limiting transmission formula is used.

## 2. Complete physical source and exact transfer to the new wall

On G_Cδ each normalized lift is outgoing and homogeneous, with its exact
trace measure μ_h,j on Γδ. These measures are supported on the actual
apertures. The complementary difference v_h^bg-U_Cδ is outgoing there,
with trace ν_bg. The native exterior representation gives

  U_D*=U_Cδ+Eδ(ν_bg+Σ_j c_h,j μ_h,j),
  W0-U_D*=Eδ Ξ_h.                                     (P4)

These are kernel integrals of actual finite trace measures. No point
Dirac datum is inserted into an H¹ weak inverse. For each aperture,
subtracting and adding its exact mass at y_p gives (S6). In particular,
at x separated from Γδ the exact spread contribution is

  B_pj(x)=∫_A_p,h [Pδ,y(x)-Pδ,y_p(x)]dμ_h,j(y).          (P5)

Thus the full wall datum has the literal finite-source expression

  z_u(x)=-W0(x)+(Eδg)(x)-(Eδν_bg)(x)
             -Σ_p b_p Pδ,y_p(x)-Σ_(p,j)c_h,j B_pj(x).  (P6)

The finite-h masses m_pj in b_p=Σ_jc_h,jm_pj may be complex. Neither
b_p nor B_pj is replaced by a real multiple of g(y_p). The spreads have
zero mass but generally nonzero fields. They remain in (P6) exactly.

The accepted a||f||∞<δ/256 puts every Σ_u in the interior of Kδ.
That entire collar is outside Cδ and a positive distance from Γδ.
It is a paid continuation domain of the OLD W0. It is also contained
in the actual fluid for D*. Subtracting W0 in (P4) therefore gives
z_u=-U_D* on Σ_u. U_Bu-U_D* is outgoing in G_Bu and has trace z_u;
complete exterior uniqueness proves (S7).

For any fixed y∈Γδ, Pδ,y is homogeneous and outgoing in the complete
G_Bu, and smooth at Σ_u. Applying the same uniqueness to its wall
trace proves (S8), including its complete FF4. The source/observer
kernels are smooth on separated compact products; their full derivative
and FF4 bounds give an integrable majorant against the finite measures.
Fubini therefore applies also to (S6). This justifies exact transfer
before taking any norm. In particular no approximation between the two
Poisson kernels, no parallel-gap Taylor expansion, and no transport of
an old limiting atomic controller is needed in (S12).

For comparison with the original physical wall, edce part 1 gives
U_D*=p-∫_∂D*Φ_k q_D*dS on the complete own exterior. Restriction to
Σ_u yields the second formula of (S7). Equality with (P6) verifies that
the cavity, all channel walls and their complementary effects have not
been omitted in the housing-source notation.

The current-wall real projection is REAL-linear, not complex-linear.
To make the signed finite-source content of (S12) completely explicit,
set at x∈Σ_u

  d_λ=|q_u|²+λ²,
  A_λ=(|q_u|²+2λ²)/(2d_λ), B_λ=-q_u²/(2d_λ).

Then

  D_(u,λ)=∫_Σu (Obs P_Bu,x)
                          [A_λ(x)z_u(x)+B_λ(x)bar z_u(x)]dS_x, (P7)

where z_u is exactly (P6). Accordingly the conjugated source term has
bar c_h,j and bar m_pj, not c_h,j. For example its phase density is

  J_u=Im{bar q_u[-W0+Eδg-Eδν_bg
                         -Σ_p b_pPδ,y_p-Σ_(p,j)c_h,jB_pj]}.  (P8)

Equations (P5)–(P8) are the promised signed finite-n, finite-h formula.
They display every remaining source coefficient before any absolute
values or error allowances are introduced.

## 3. Signed finite quadrature pays a complete collar norm

We now prove (S9) using the original source budgets, not an inverse
estimate from an arbitrary observed field. Give C^j(Kδ) its usual finite
Cartesian derivative supremum norm. Define positive kernel constants

  K_j,0=sup_(y∈Γδ)||Pδ,y||Cj(Kδ),
  K_j,1=sup_(y∈Γδ)||∇_Γδ,y Pδ,y||Cj(Kδ).              (P9)

If the accepted d_ap is measured by Euclidean rather than surface
distance, include the fixed chart equivalence in K_j,1. These constants
are finite at every fixed j. Indeed the full Green formula is
Pδ,y(x)=∂ν_yΦ_k(x-y)-Λ_Cδ[Φ_k(x-·)|Γδ](y).
The product Kδ×Γδ has separation at least 3δ/4. Each x derivative of
the boundary load is smooth with every finite y derivative bounded.
The complete fixed inverse and its elliptic boundary estimates give
Λ_Cδ:H^(r+1)→H^r for each fixed r; Sobolev embedding after choosing r
large enough bounds the needed y derivatives. The same proof bounds
mixed derivatives and the smooth full far field. These are precisely
the accepted complete kernels, not their flat, real, or low-mode parts.

Write fδ=(Re g,Im g,cosφ), Jδ for physical area in periodic coordinates,
H0=Eδ fδ, and G_j=||Eδg||Cj(Kδ). The actual raw rule consists of the
shifted n×n periodic nodes from affc with raw rows
v_p=s²Jδ(y_p)fδ(y_p). For the Banach-valued periodic function

  T_j(θ,φ)=Jδ(θ) Pδ,Yδ(θ,φ) fδ(θ,φ)^T
               with values in C^j(Kδ;L(C³,C)),

let M_j,4 be a bound for (1-∂θ²-∂φ²)²T_j. Four integrations by parts
bound its Fourier coefficient at l∈Z² by M_j,4(1+|l|²)^(-2).
The latter sequence is summable. Fejér convolution identifies the
absolutely convergent series with T_j. The finite product rule kills
all frequencies except l=nq, q∈Z². The shifts contribute unit-modulus
factors only. Thus, with an explicit fixed lattice sum C_Q,

  ||H_raw-H0||Cj(Kδ)≤C_Q M_j,4 s⁴.                    (P10)

The grid and weights are the actual frozen ones. This is signed
quadrature cancellation, not a sum of absolute cell errors.

Let V_*=sup_T² Jδ|fδ|. The original real row perturbations obey
Σ|r_p-v_p|≤s⁸, and the exact feedback vector has norm |ζ|≤C_ζs⁸,
with C_ζ the original source constant. Removing the old p0 row and
inserting that feedback row therefore gives the finite bound

  ||H_n-H0||Cj(Kδ)≤D_j s²,
  D_j=C_Q M_j,4+K_j,0(V_*+1+C_ζ),                    (P11)

because s≤1. No deleted endpoint is replaced by its limiting antipode.
All three components occur in (P10)–(P11).

Use also the fixed source norm N consisting of Yplus together with the
smooth full far-field norm used for b(H)=4πH∞(-d). The same proof gives
||H_n-H0||N≤D_Ns². The accepted passive quotient on its fixed column
neighborhood has E(H)=||H∞c0||²≥E(H0)/2, and its original-load identity
gives ρ(H0)=1. Its quotient formula has a finite Lipschitz constant
C_ρ there: the numerator is a bounded linear functional of b(H), the
denominator is the displayed positive quadratic form, and the quotient
derivative uses both terms. These are the native constants of affc
proof (2.4), applied at this same H_n. Consequently

  |ρ_n-1|≤C_ρ D_Ns².                                  (P12)

This assertion uses the full load and radiation energy; it does not
drop the passive contribution. From H0c0=Eδg, (P11)–(P12), and
|c0|=sqrt(2),

  ||Eδg-H_n c_n||Cj(Kδ)≤A_j s²,
  A_j=C_ρD_N G_j+(5sqrt(2)/4)D_j.                    (P13)

The constants in (P9)–(P13) concern the frozen housing and smooth
outer collar. They require no new grid threshold for higher j.

One cannot replace this argument by the total variation of the raw
exact source. The finite atomic model source g dS-Σ_pρ_n(r_p·c0)δ_y_p
has total variation
||g||L¹(Γδ)+Σ_p|ρ_n(r_p·c0)|≥||g||L¹(Γδ)>0,
because its continuous and atomic parts are mutually singular. Its
observed residual is nevertheless O(s²). This is an observation about
source variation, not an observed residual lower bound and not a
physical-control impossibility. It explains why the signed finite
source must be integrated against the kernel before its norm is taken.

## 4. Transfer the already paid positive-h moduli, without reselection

Use exactly the native scalar data in ac6 proof (8.3): K_0^+,K_1^+>0
for the full Yplus kernel and its source derivative, M_TV for each
normalized aperture measure, e_mass for the sum of aperture mass
errors, d_ap for its diameter, C_bg h³ for the complementary trace,
C_c for the full model coefficients, H_K>0 for the source column norm
on the native box, and e_c from (P3). Thus

  e_H^+=sqrt(3)[K_0^+ e_mass+K_1^+ d_ap M_TV],
  Eplus=C_bg K_0^+h³+e_H^+C_c+(H_K+e_H^+)e_c
                         ≤s²ell η/32.                (P14)

All quantities in (P14) are already evaluated or bounded at the fixed
positive h. We will not make any of them smaller.

Let M_rows=Σ_p|r_p| and let σ_max be the fixed largest strength in the
native box (at most 5/2 in the stated box). Define

  H_j=K_j,0 σ_max M_rows,
  L_j=max(1,K_j,0/K_0^+,K_j,1/K_1^+,H_j/H_K).           (P15)

H_j bounds the complete finite-model column C^j(Kδ) norm throughout
that box. The positive denominators in (P15) are original scalar
constants, not the observed error. No uniformity in an unrelated source
design or in a vanishing δ is being asserted.

For each exact column, subtract its actual aperture mass at y_p as in
(P5), then compare that mass with the full real row r_pj. The signed
identity followed by the kernel Lipschitz bound yields

  ||Hhat_h-H_n||_(C³→Cj(Kδ))
    ≤e_H^j:=sqrt(3)[K_j,0 e_mass+K_j,1 d_ap M_TV]
    ≤L_j e_H^+.                                       (P16)

The actual coefficient difference is kept as
Hhat_h c_h-H_n c_n=(Hhat_h-H_n)c_n+Hhat_h(c_h-c_n).
Together with (P3), the background trace bound and (P15)–(P16), this gives

  ||U_D*-[U_Cδ+H_n c_n]||Cj(Kδ)
   ≤C_bg K_j,0h³+e_H^j C_c+(H_j+e_H^j)e_c
   ≤L_j Eplus.                                       (P17)

The last inequality is term by term in nonnegative source moduli.
It is not the generally false implication that a small exterior
observation controls an arbitrary wall trace. In particular it preserves
the full coefficient/load/Gram mismatch and includes c_h,3.

Combining (P13), (P14), (P17) and W0=U_Cδ+Eδg gives

  ||W0-U_D*||Cj(Kδ)≤s² Ztilde_j,
  Ztilde_j=A_j+L_j ell η/32.                           (P18)

For the finite first-H path choose C_Y,j as a composition bound from
C^j(Kδ) to C^j(T²) under all Y_u. These are finite chain-rule sums in
the original Y0, ν0, f and a, bounded using the original height ball.
Let

  W_j=sup_(0≤u≤a)||fν0·∇W0∘Y_u||Cj(T²),
  c_-=(47/64)(1-η/16), c_+=1+η/16.

The function W0 vanishes on Σ0, so the exact fundamental theorem of
calculus along the graph gives
W0(Y_u)=∫_0^u fν0·∇W0(Y_t)dt. Therefore (P6), (P18), and (S3) imply

  ||z_u∘Y_u||Cj
  ≤s² C_Y,j Ztilde_j+u W_j
  ≤s²[C_Y,j Ztilde_j+t0 c_+ ell W_j/v0].              (P19)

As e_u≥c_-s²ell, a permitted explicit choice in (S9) is

  Z_j=[C_Y,j Ztilde_j+t0 c_+ell W_j/v0]/(c_-ell).       (P20)

This is the new relative trace estimate. It uses no measured trace
divided by the measured residual. Every number in (P20) is specified
by the original source margins and separated forward kernels. The
constants can be large; (P20) does not assert a small phase angle.
It holds simultaneously at each fixed order without additional h
thresholds. The moving U_Bu is never continued into its material.

## 5. The explicit real profile and all derivative costs

Pull q_u back by Y_u. For each j let Q_j be a bound for all its ordinary
partial derivatives of exact order j on the finite first-H path. The
complete weak inverse, scalar normal formula and fixed-order collar
regularity of ac6 §5 give finite Q_j at every order. They use the new
physical q_u and the full fixed original load. The same argument applied
to separated observer Green loads and far-field plane test loads gives
finite bounds P_* for the observed Poisson kernel and its first physical
parameter derivatives. These mathematical loads do not add physical
incidence. Only the original p determines q_u.

Algebra on each wall gives
q_u Re(z_u bar q_u)=|q_u|²z_u-iq_u Im(z_u bar q_u).
Division by |q_u|²+λ² proves (S10) and (S12). The scalar inequality
r/(r²+λ²)≤1/(2λ) for r≥0 proves the total-variation bound (S11).
The measure is m_(u,λ)dS_u with the actual physical area. In periodic
coordinates this means m_(u,λ)(Y_u)J_u^surf dθdφ, where
J_u^surf=|∂θY_u×∂φY_u|. This area density is not the phase density J_u.

Here is one explicit all-order recipe for the profile constants. Increase
Z_j,Q_j to bound each partial derivative of exact order j. Define

  d_j=Σ_(r=0)^j binom(j,r)Q_r Q_(j-r)       (j≥1),
  n_j=Σ_(r=0)^j binom(j,r)Z_r Q_(j-r)       (j≥0),
  I_0(λ)=λ^(-2),
  I_j(λ)=λ^(-2)Σ_(r=1)^j binom(j,r)d_r I_(j-r)(λ), j≥1.
                                                               (P21)

Differentiate (|q|²+λ²)(|q|²+λ²)^(-1)=1. For a multiindex of length j,
the sum of its binomial coefficients of total suborder r is binom(j,r).
Induction therefore bounds every order-j derivative of the reciprocal
by I_j. The numerator Re(z bar q) has corresponding bound n_j e_u
by (P20) and Leibniz. Consequently a valid physical C^j constant is

  B_j(λ)=C_atlas,j Σ_(l=0)^j Σ_(r=0)^l
                               binom(l,r)n_r I_(l-r)(λ),          (P22)

where C_atlas,j is the finite conversion from these periodic derivative
bounds to the complete physical C^j norm on Σ_u. The lower and upper
surface metric bounds are paid by the original graph neighborhood.
Equations (P21)–(P22) specify every cost in (S11), including near zeros
of q. No analytic width or uniformity as j→∞ is asserted.

The density is defined by forward data before any success test. It is
not K^(-1)R, a least-norm control, or a norm defined by a desired fit.
The source-specific bound (P20) makes its price linear in e_u. Whether
its response approximates R_u to a strict relative factor is a separate
question about the exact complex field (P7).

## 6. Regularization is payable on the actual new wall

Apply accepted fact 2c98210dc59fde04 part 3 with D=B_a and its actual
original-plane conormal q_a. Its hypotheses hold by ac6: B_a is bounded,
smooth, one-sided, has complete connected own exterior, and the incident
plane is the same coefficient-one p. The stated estimate for any fixed
phase, in particular phase zero, implies

  area{|q_a|≤τ}≤area{|Im q_a|≤τ}≤C_q τ^(1/N_q),
                     0<τ≤ε_q.                         (P23)

No uniformity of these constants over future walls is claimed. Let A_*
bound area(Σ_u) and set C_P=max(1,P_*Z_0). Splitting Σ_a at |q_a|=τ,

  ∫_Σa λ²/(|q_a|²+λ²)dS
        ≤C_q τ^(1/N_q)+A_*λ²/τ².                      (P24)

Choose τ and λ by (S14a). Both are strictly positive and depend only
on the actual new wall, the source constants and the requested fraction
α. Each term on the right of (P24) is at most α/(2C_P). By the exact
kernel formula and ||z_a||∞≤Z_0e_a,

  ||G_(a,λ)||Yplus≤α e_a,
  G_(u,λ):=Obs E_u[λ²z_u/(|q_u|²+λ²)].                 (P25)

This is an actual relative estimate at the unchanged first-H output.
The potentially large B_j(λ) in (P22) are part of its price. λ is a
controller regularization, not a new physical h, grid or housing gap.
The remaining signed term is

  T_(u,λ):=Obs E_u[iq_u J_u/(|q_u|²+λ²)],
  D_(u,λ)=G_(u,λ)+T_(u,λ).                            (P26)

The sufficient comparison ||T_(a,λ)||Yplus<(1-α)e_a has NOT been proved.
The necessary actual test for this density remains the norm of the
SIGNED sum (P26); cancellation between its two terms is allowed.

## 7. Exact physical phase, paid transport, and the unresolved alternative

Integrate the imaginary Green energy of the ACTUAL U_D* in the complete
shell B_u\closure(D*). It has zero trace on every part of the inner wall.
Its outer value is -z_u and its outer derivative is q_u-Λ_u z_u because
U_Bu-U_D* is the outgoing field with trace z_u. Hence

  Im∫_Σu bar z_u q_u dS
       =Im∫_Σu bar z_u Λ_u z_u dS
       =k||F_Ru||²/(16π²).                             (P27)

The last equality is the diagonal outgoing Green identity in edce part 1.
Taking the conjugate in the first integrand proves (S13), with its minus
sign. No shell kernel, interior branch or radiation mode is deleted.

For a current purely normal outer velocity v, D* is fixed, so
dot z=-v(q-Λz). The exact scalar conormal derivative is
dot q=-Λ(qv)-H v q, where H=div_Σν. Differentiating J=Im(z bar q) gives

  dot J=Im(vΛz bar q-z conjugate(Λ(qv)))-H v J.

The real term -v|q|² disappears from the imaginary part. The physical
area derivative is Hv dS, which cancels the last term only AFTER
differentiating the density. A tangential velocity w adds the scalar
material derivatives w·∇z and w·∇q, and div_Σw to the area derivative;
together these add div_Σ(Jw). This proves (S15) for the actual graph
velocity fν0, whose tangential part is retained at u>0.

Here (P20) now supplies the relative estimate needed for a quantitative
transport bound. In fixed pulled charts write C_z,1 e0 for the bound on
||z_u||H¹(Σ_u), and C_z,0 e0 for its L² bound; these constants follow
from Z_0,Z_1 and the paid metric/area bounds. Let L_Λ bound the complete
Λ_u:H¹→L² on the finite path, let V,W bound respectively ||v_u||∞ and
||w_u||C¹, and let Q0,Q1 bound q_u in C⁰,C¹. Let C_qv bound
||q_uv_u||H¹. All are finite from the complete inverse, charts, f and
q bounds. Cauchy--Schwarz bounds the first two terms of (S15) in L¹ by

  [sqrt(A_*)V Q0 L_Λ C_z,1
                       +C_z,0 L_Λ C_qv]e0.

The divergence term is bounded by
sqrt(A_*) C_met W[(Q0+Q1)C_z,1+Q0C_z,0]e0,
where C_met is the fixed chart-to-physical divergence constant. Define
C_J to be the sum of these finite expressions. Pullback of a density
preserves its total variation, so integration proves (S16).
This controls phase TRANSPORT by O(a e0), not the size of J_0 itself.

For clarity the corresponding full observed phase estimate is also paid.
On Σ0 set j_u=Ψ_u^*(J_u dS_u) and

  K_(u,λ)(y)=i q_u(Ψ_u y) Obs P_Bu,Ψuy
                            /(|q_u(Ψ_u y)|²+λ²).

Then T_(u,λ)=K_(u,λ)j_u. Let Pdot and Qdot bound the material u
derivatives of the full observed Poisson kernel and q_u. They follow
by differentiating the complete weak inverse for the fixed original
and separated observer loads, including the normal multiplier. The
inverse identity is dot A^(-1)=-A^(-1)dot A A^(-1), and the nested
collar estimates control its normal trace. Thus

  ||K_(u,λ)||_(TV→Yplus)≤P_* /(2λ),
  ||dot K_(u,λ)||_(TV→Yplus)
                  ≤Pdot/(2λ)+3P_*Qdot/λ²=:D_K(λ).     (P28)

The last bound follows by real differentiation of q/(|q|²+λ²); its
derivative has norm at most 3|dot q|/λ². Also
||j_0||TV≤A_*Q0Z_0 e0. Therefore

  ||T_(a,λ)-T_(0,λ)||Yplus≤C_T(λ)a e0,
  C_T(λ)=P_*C_J/(2λ)+D_K(λ)A_*Q0Z_0.                 (P29)

Both q variation and Poisson variation are present. Even the source-paid
quadratic scaling a e0≤t0 e0²/v0 does not establish that this error
fits the unused native contraction margin: the old e_* did not contain
C_T(λ). More decisively, (P29) leaves the exact inherited finite-source
T_(0,λ), given by (P6), (P8), and (P26).

Two direct attempts have thus reached distinct exact interfaces:

1. Keeping the full source and transferring it by (S8) eliminates the
   prior asymptotic residual split from the representation, and (P20)
   pays its actual wall trace. The remaining comparison is the signed
   phase observation (P26), not Q_src or a small-gap Taylor estimate.
2. Using the exact phase evolution and the new trace bound pays the
   change (P29), but does not remove T_(0,λ). The optical scalar (P27)
   only tests J against one weight. The entire kernel-weighted phase
   family in (P26) is still required.

A fully specified sufficient numerical/symbolic certificate, if one
were later supplied at these same parameters, is

  α+[||T_(0,λ)||Yplus+C_T(λ)a e0]/e_a<1.              (P30)

We have not proved (P30) or the sharper exact signed test (S14).
Neither failure to certify an upper bound nor the nonzero right side
of (P27) is a positive residual floor. Other real densities and the
complete two-wall controls remain available to the broader project.

## 8. Countertest of the weakened inference, including relative traces

This test does NOT construct an inner physical material. Fix the actual
B_a, its original q=q_a and its complete solver E_a. Since q is not
identically zero, choose a nonconstant real smooth ψ supported on two
nonzero-q patches with ∫ψ|q|²dS=0. Two nonnegative smooth bumps with
positive weighted integrals, with one rescaled and subtracted, give
such a ψ. Set A=E_a(qψ), C=E_a q and M_q=∫|q|²dS>0. The ordinary
far field A∞ is nonzero by exterior uniqueness and the nonzero trace.

For sufficiently small real t>0 the map

  b↦-(k/M_q)||tA∞+bC∞||²                             (P31)

is a contraction on [-C0t²,0], with C0=4k||A∞||²/M_q. In detail,
if C0t||C∞||≤||A∞||, its image has magnitude at most C0t², and its
Lipschitz constant is at most
(2k/M_q)||C∞||(t||A∞||+C0t²||C∞||)<1/2 after reducing t.
Successive iteration is Cauchy, so it has a real fixed point b(t)=O(t²).

The outgoing diagnostic w_t=i(tA+bC) has trace
z_t=iq(tψ+b), and hence Re(z_t bar q)=0 everywhere. For EVERY λ>0
its density (S10) is zero and its discrepancy is the entire w_t.
Nevertheless (P31) gives exactly

  ∫Im(z_t bar q)dS=bM_q=-k||w_t∞||²
                            =-k||F_wt||²/(16π²).      (P32)

Moreover e_t=||Obs w_t||X satisfies e_t/t→||Obs A||X>0.
For every fixed j, ||z_t||Cj≤C_j t≤C'_j e_t, with C'_j independent
of small t. Thus even a uniform family of ALL fixed-order relative
wall-trace bounds, together with the exact scalar law, does not force
the local projection error below e_t. Indeed its Yplus error divided
by e_t is at least one since the X annulus is contained in Aplus.

This extends the earlier scalar diagnostic to the new relative-trace
input. It does not assert that z_t=-U_D on Σ_a for any legal nested D,
or that it obeys the full source construction (S4)–(S6). Consequently
it refutes only the weakened scalar-plus-trace inference. The actual
physical phase estimate (S14) is NOT refuted by this example.

## 9. Conditional actual next-step cost, and why it is not renewal

Suppose, in addition to the statements already derived, that the ACTUAL
signed test (S14) has been proved with β_λ≤β<1. Let m=m_(a,λ),
e=e_a, and enlarge B_j(λ) to be positive. Choose a complete two-sided
normal collar of Σ_a of radius ρ1<reach(Σ_a)/8, supported inside
44/k, and a fixed cutoff equal to one at the wall. Let E_j be the
explicit finite product/chain-rule extension constants, so the ambient
extension H_m of mν_a obeys ||H_m||Cj≤E_j B_j e.

Fix a height radius r1>0 at this NEW wall satisfying all of the following:
E_1r1<1/4, E_0r1<ρ1/4; the complete weak perturbation obeys
K_Ba c_A r1<1/2; and the finite Fermi-chart differential and separated-
pair margins retain at least half the current outer reach. These are
actual positive margins of the compact new wall, established by the
normal-map and complete inverse argument in ac6 §5. They require no
change of the inner geometry or h.

For a real height b in this ball the pulled original-plane problem has
coefficients det(F_b)F_b^(-1)F_b^(-T), det(F_b), the full sphere DtN,
and the unchanged original load ℓ_p. Matrix differentiation on
||F_b-I||<1/4 supplies finite c_A1,c_A2. With K=2K_Ba, inverse
differentiation and the fixed full observer map give

  ||R_next-R_a+θ Obs E_a(q_a m)||Yplus
      ≤C_for θ²||m||C6²≤C_for θ²B_6²e²,               (P33)
  C_for=(C_obs/2)(2K³c_A1²+K²c_A2)||ℓ_p||,

with the extension constants included in c_A1,c_A2. No radiation mode,
normal factor or field component is truncated. The inner inverse is
unchanged; the complete pair inverse is bounded by max(K_D*,2K_Ba).

Writing gap_a=dist(Σ_a,closure D*), choose

  θ=min{1, r1/(2B_6e), gap_a/(4B_0e),
                               (1-β)/(2C_for B_6²e)}. (P34)

Then every intermediate geometry is legal, the outer reach stays
positive, the gap is at least 3gap_a/4 and every inner channel/reach
bound is unchanged. The linear target error is θβe, and the rest is
bounded by (P33), so
e_next≤(1-θ)e+θβe+C_forθ²B_6²e²
       ≤[1-θ(1-β)/2]e, proving the CONDITIONAL (S17).

Here are the all-order geometry and field costs; no order is suppressed.
At order j the ambient displacement and path length are at most
E_j θB_j e. For Φ=I+H and Ξ=Φ^(-1), the inverse costs follow from

  Ξ-I=-H∘Ξ,
  DΞ-I=-(DΦ∘Ξ)^(-1)(DH∘Ξ),
  D^jΞ=-(DΦ∘Ξ)^(-1)
    Σ_(partitions π,|π|≥2)(D^|π|Φ∘Ξ)
                   [D^|Q1|Ξ,...,D^|Q_|π||Ξ], j≥2.     (P35)

All inverse derivatives on the right have lower order; ||DΞ||≤4/3.
The finite partition sum, its differentiated path version, and the
given B_0,...,B_j therefore explicitly determine inverse displacement
and length constants times θe. The formulas

  ν_next∘Φ=DΦ^(-T)ν_a/|DΦ^(-T)ν_a|,
  Φ^*dS_next=det(DΦ)|DΦ^(-T)ν_a|dS_a                  (P36)

give finite normal and physical-area costs through B_(j+1). The retained
reach permits finite regraphs; their inverses use the same recursion
and the positive normal-map differential margins. For the full fields,
the pulled difference equation is
L_b(u_b-u_0)=-(L_b-L_0)u_0 with zero complete wall trace.
The entire H¹ inverse and the fixed-order collar estimates bound its
H^(j+4) norm by finite Leibniz sums in the coefficient differences
through j+6 derivatives. With (P22), these give finite field and
conormal costs C_j^field θ B_(j+6)e (after increasing the finite
constants to include lower orders). This records the complete source,
normal and area transport, not just an exterior far-field cost.

Everything in this section after its first sentence is conditional on
the unproved strict phase comparison. (P34) has not been executed.
Even if it could be executed once, (P29) preserves inherited phase,
and (P20) was proved using this particular finite source and the native
lower residual bound on the FIRST path. It supplies no new-source
description after an arbitrary inner move and no all-state invariant
controller. Infinite nonstagnation, all-order summable costs, positive
limiting scales and a distinct exact CB pair remain outside this result.

The bounded assignment therefore returns alternative (ii): a complete
exact-source reduction, source-paid relative trace/density costs and
regularization, and the precise still-unpaid signed phase field. No
positive bound above is a residual floor, and no physical no-go is claimed.
# Result of the exact finite-source round

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Assigned alternative reached: **(ii), an exact signed phase term remains
unresolved**. Route worth continuing: **uncertain** for this particular
local real-projection controller.

At the already frozen ac6 first-H output, the entire finite-n, positive-h
physical source can be transferred exactly to the new outer wall. Its
three Schur coefficients, full original load and Gram, complementary
field, all actual aperture masses and zero-mass aperture spreads remain.
The transfer identity S(8) removes any need for a small-gap expansion or
collapsed limiting atom in the representation. Thus Q_src and A_gap are
not separate errors in this representation. Their physical contributions
have been retained, not proved zero.

The new useful author estimate is source-specific:

  ||-U_D*∘Y_u||Cj(T²) ≤ Z_j e_u

on the entire executed first-H path, for every fixed j. P(20) gives the
constants from signed finite quadrature and ratios of full collar-kernel
constants to the positive source moduli already paid by ac6. It does not
infer a wall estimate from arbitrary exterior smallness, and it makes
no new choice of δ, n or h.

The explicitly defined real density

  m_λ=Re(z_a conjugate(q_a))/(|q_a|²+λ²),  z_a=-U_D*|Σ_a,

therefore has all fixed-order costs ||m_λ||Cj≤B_j(λ)e_a and
TV(m_λdS_a)≤A_*Z_0e_a/(2λ). Its current physical area and new q_a are
used. It is defined from forward source data, not by a control inverse.

Its exact signed error is

  R_a-Obs E_a(q_a m_λ)
   =Obs E_a[(λ²z_a+iq_a Im(z_a conjugate(q_a)))/(|q_a|²+λ²)].

The accepted actual-conormal sublevel estimate 2c98210dc59fde04 pays
the λ² term to any prescribed fraction αe_a through the explicit
controller-only choice S(14a). The resulting, possibly large, B_j(λ)
costs remain. The first unproved arrow is the remaining full signed
phase observation: no bound below (1-α)e_a has been obtained, nor has
the sharper exact combined error been proved <e_a.

The relative trace estimate also pays phase-density transport along the
first path by C_J a e0, and the full observed phase change by
C_T(λ)a e0. These are of quadratic scale because a=O(e0). They retain
the original finite-source phase term T_(0,λ). Their constants were not
part of the old e_* selection, so quadratic scale alone is not a paid
fixed-seed contraction margin.

An internally reconstructed diagnostic shows that all-order relative
wall-trace bounds plus the optical scalar still do not imply a
contractive local real projection. It is an outgoing-field diagnostic;
no legal inner body producing it is asserted. The actual physical
phase question is neither solved nor refuted.

P §9 gives all geometry, inverse, field, conormal and normal/area costs
for an actual next outer step IF the strict signed test is supplied.
No such step, renewal, all-state invariant class, nonstagnating infinite
trajectory or exact distinct CB pair is claimed.

Recommended next work, only if separately assigned by main: estimate
the exact kernel-weighted phase field P(8), P(26) using the full physical
source, or improve this real controller with the actual two-wall phase
mechanism. Repeating the R1 small-gap family theorem, shrinking the
frozen design, bounding raw source TV, or using only the scalar flux
would not settle the remaining comparison. Near-annihilator pricing
and two-wall phase correction remain with their assigned workers.

No fact_submit, mathematical computation, new actors, Goal changes or
automatic successor occurred. Previous packets are preserved.
# Source, costs, and quantifiers

execution_backend: PHAROS. All new conclusions are AUTHOR_UNVERIFIED.

| Object | Exact definition / cost | Scope and unresolved comparison |
|---|---|---|
| k,d,p | Preassigned k,d; p=exp(ikd·x), coefficient one | No new physical incidence |
| δ,n,h and roots | One accepted ac6 instance | Frozen throughout; no higher-order reselection |
| D* | Complete actual drilled material, fixed during first H | All walls, channels and hidden fluid retained |
| B_u,q_u,E_u,Λ_u | Actual outer path and new physical operators | No old q substituted; no new B inward continuation |
| X,Yplus | Fixed master Cartesian H² annuli and full complex FF4 H² | No altered domain, weights or angular truncation |
| c_h | Full (A_n-ikGhat_h)^(-1)bhat_h | Original linked load, all Gram cross terms, three coefficients |
| c_h-c_n | Exact identity P(2) | Full original load/Gram errors; norm ≤native e_c |
| ν_bg | Exact complementary trace relative to U_Cδ | Retained in equality; TV≤C_bg h³ used only for estimates |
| μ_h,j | Exact normalized physical aperture trace measures | All three lifts, actual full surfaces |
| m_pj,σ_pj | Actual aperture masses and zero-mass spreads | Exact decomposition; spreads not discarded |
| Ξ_h | g dS-ν_bg-Σc_h,jμ_h,j | Generally complex; raw TV is not claimed proportional to e |
| z_u | Exact transfer S(7), or full ∂D* single-layer source | Defined before a new controller |
| Gap transfer | Exact composition of complete Poisson kernels S(8) | No asymptotic A_gap or Q_src term introduced |
| Finite grid | Full raw grid, deleted row, real perturbations, feedback | C^j(Kδ) error D_j s² by signed quadrature P(11) |
| Passive scalar | Exact ρ_n from original load and full radiation | |ρ_n-1|≤C_ρD_Ns²; no r_* limit |
| Eplus(h) | Original nonnegative scalar moduli, P(14) | Already ≤s²ell η/32; never reduced in this round |
| L_j | max of actual collar/Yplus kernel and source-column ratios | Transfer cost, can be large; not an inverse of observations |
| Z_j | Explicit P(20), from source and accepted e lower bound | ||z_u||Cj≤Z_j e_u on the first path only |
| q bounds | All fixed-order Q_j from complete first-path inverse/collars | No uniformity over future states asserted |
| λ | Positive controller regularization | May be chosen at the new wall; not a physical reseed |
| m_(u,λ) | Explicit real part in S(10) | TV≤A_*Z_0 e_u/(2λ) |
| B_j(λ) | Derivative recurrence P(21)–(22) | Every fixed C^j profile cost ≤B_j(λ)e_u; λ dependence retained |
| C_q,N_q,ε_q | Native 2c sublevel constants of actual q_a | Fixed new wall only, not an invariant class margin |
| α,τ,λ choice | S(14a) | Pays regularization observation ≤αe_a at unchanged geometry |
| Phase J_u | Im(z_u conjugate(q_u)) with exact source P(8) | Its optical integral is quadratic; full weighted phase still open |
| Phase transport | Exact material-density law S(15) | TV change ≤C_J a e0; includes tangential divergence and area |
| Observed phase transport | P(28)–(29) | ≤C_T(λ)a e0, inherited T_(0,λ) remains |
| β_λ | Norm of the entire signed S(12) divided by e_a | Strict <1 NOT proved; upper bounds are not floors |
| Conditional θ | Explicit minimum P(34) | Only after actual β<1; not executed |
| Outer forward error | C_for θ² B_6² e_a² | Full weak inverse, original load, observer and radiation |
| Ambient / inverse | E_jθB_j e_a and finite recursive P(35) costs | Every fixed order, positive global differential margin |
| Normal / area | Physical formulas P(36), through B_(j+1) | No Jacobian omitted or counted twice |
| Field / conormal | Complete difference equation; through B_(j+6) | All fixed orders finite, no free analytic/Gevrey width |
| Reach / gap | Half outer reach; gap≥3gap_a/4 conditional step | Every inner scale unchanged; pair inverse max(K_D*,2K_Ba) |
| Renewal | Requires new source/phase qualification beyond first path | Neither paid nor asserted |

Quantifiers: first inherit ONE already chosen physical instance. For each
fixed derivative order j construct finite constants, without changing that
instance. For each desired regularization fraction α choose only λ from
actual new-wall sublevel data and retain every cost. A strict phase bound
is still a separate unproved predicate. No simultaneous statement over
changing designs, δ→0, h→0, increasing channel count or infinite updates
is being inferred from these finite formulas.
{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "physical_instance": "ac6edaca56e3ddfa accepted first-H input and actual first output",
  "frozen": ["k", "d", "coefficient-one p", "delta", "finite even n", "positive h", "all source rows", "feedback", "all routes and mouths", "full real target A_n", "six roots", "D_star", "original first-H f and a"],
  "selection_order": [
    {"stage": 1, "quantities": ["c_h", "nu_bg", "mu_h_j", "aperture masses", "zero-mass spreads", "Xi_h"], "rule": "Exact same-root physical definitions; no selections"},
    {"stage": 2, "quantities": ["new q_u", "new Poisson kernel", "z_u"], "rule": "Exact current-wall source transfer before a new controller"},
    {"stage": 3, "quantities": ["K_j0", "K_j1", "D_j", "A_j", "L_j", "Z_j"], "rule": "Construct from source/kernel data and already paid Eplus; P9-P20, every fixed j, no new n/h"},
    {"stage": 4, "quantities": ["alpha", "C_q", "N_q", "epsilon_q", "tau", "lambda"], "rule": "Native sublevel data on actual B_a and S14a; controller regularization only"},
    {"stage": 5, "quantities": ["m_lambda", "B_j(lambda)", "G_a_lambda", "T_a_lambda"], "rule": "Explicit forward-data density, derivative recurrence, exact signed discrepancy"},
    {"stage": 6, "quantities": ["beta_lambda"], "rule": "Actual Yplus discrepancy divided by e_a; strict inequality remains UNPROVED"},
    {"stage": 7, "quantities": ["rho1", "r1", "C_for", "theta"], "rule": "Conditional full-cost next outer step only if beta_lambda<1 is independently established; not executed"}
  ],
  "accepted_margins_used": [
    "e_0 >= (1-eta/16) s^2 ell",
    "e_u >= 47 e_0/64 and e_u <= e_0 on first path",
    "a <= t0 e_0/v0",
    "a ||f||_infinity < delta/256",
    "Eplus(h) <= s^2 ell eta/32",
    "full Gram perturbation <= g_K/2",
    "source rho_n in (3/4,5/4)",
    "original complete inverses, reach and positive channels"
  ],
  "author_paid_estimates": [
    "all fixed-order relative wall traces S9",
    "all fixed-order specified real-density costs S11",
    "regularization observation <=alpha e_a by S14a",
    "phase-density transport <=C_J a e0",
    "full observed phase transport <=C_T(lambda) a e0"
  ],
  "unpaid": [
    "the entire signed beta_lambda<1 comparison at the frozen first-H output",
    "a sufficient weighted phase norm <(1-alpha)e_a",
    "original e_star does not automatically pay new C_T(lambda) constants",
    "uniform new-source/phase renewal and all limiting geometry requirements"
  ],
  "no_gate": true,
  "no_new_physical_parameters": true,
  "no_computation": true,
  "no_automatic_successor": true
}
# Source identities, reading scope, and native status

execution_backend: PHAROS. Retrieval, actual reading and acceptance are
different claims. New R3 statements are AUTHOR_UNVERIFIED.

## Governing material

Read the current TASK.md and the COMPLETE
activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL24_COMMON.md.
The latter permits only the one whole-price gate assigned elsewhere;
this task has no fact_submit release and no automatic successor.
Read the fixed PROBLEM, newest OPERATOR direction, complete GUIDANCE
in bounded ranges, the complete pinned PHAROS_LONG_TERM_TASK, and the
SOURCE_INDEX at its carrying/source-verdict scope, together with the
READING_LEDGER and the fixed observer INTERFACE. Old historical direction
headers were not treated as current commands. No full archive re-audit
or inheritance of another reader's proof coverage is claimed.

Read own local notes/events, the complete preceding R2 natural report,
R2 S/P/RESULT and source/cost/parameter ledgers. Read R1 RESULT as a
historical lead; no R1 theorem is used. Exact gm_get readbacks of
GM71c3072c336bd785 and GM3a0cce39b5685d4f match their saved WHOLE.md
evidence byte for byte. They remain unverified with fact_id null.

Targeted gm_search recalled R2's failed source-transport and scalar-only
shortcuts, the separate adjoint work, and the sole R32 price gate.
fact_search before the new source/trace proof returned the existing
ac6/be009/affc family, not a separately accepted renewed phase price.
Broad initial displays that were truncated were not counted as full
reading; carrying ranges were recovered in bounded displays.

## Native mathematical inputs

| Fact | Actual R3 reading / retrieval | Exact use |
|---|---|---|
| ac6edaca56e3ddfa | Fresh complete S/P retrieval; entire S; P 340–540 and 650–900 in the existing local capture | Frozen actual instance/path; source budgets; full weak inverse and shape formulas; initial selection, lower residual and positive geometry margins |
| affc6ad13adab66d | Fresh S/P retrieval; S 1–275; P 1–235, 284–345, 435–625 | Complete grid/rows/feedback, exact passive interpolation, source norms and aperture/background/third-coefficient moduli |
| be009316fe50f7a8 | Fresh complete S/P retrieval; complete S; P first 160 lines | Original physical construction and exact paid collar/kernel; detailed finite-h source estimates consumed through accepted affc/ac6 |
| 9c6765dbbdd8695f | Fresh complete S/P retrieval; entire S; P 169–365 and 1240–1315 | Full outgoing inverse, finite-order regularity, actual scalar conormal and shape transport, complete Poisson mechanism |
| edce6d1507222d53 | Fresh complete S/P retrieval; S 1–145 including complete part 1 | Full physical source and outgoing Green identities with exact FF4 coefficient; no use of its later rotation theorem |
| 2c98210dc59fde04 | Fresh complete statement retrieval/read; proof not fetched in R3 | Part 3 only: fixed actual-conormal sublevel estimate. Applied to the actual legal B_a, no uniform new-wall class claim |

Line ranges refer to the S/P text captures, not canonical files with
metadata prefixes. Full proof retrieval is not full proof re-reading.
Historic AUTHOR headings inside accepted native text do not remove its
graph membership. Conversely no author or helper packet is a native
predecessor merely because it has been read or received by main.

The eight earlier ac6/affc/9c/edce S/P captures were compared to fresh
native tool strings in full: each equals its native payload plus exactly
one terminal LF. Native be009 S/P and 2c S are additionally captured in
this packet. Exact per-file hashes and comparison results are recorded
in NATIVE_READBACK.json. These bindings are integrity checks, not new
mathematical verification.

## Proof boundaries and external sources

P1–P8 reconstruct the exact source and real-linear projection internally.
P9–P20 derive the new relative trace transfer from accepted source moduli.
P21–P29 derive the costs, regularization and phase transport internally.
P31–P32 reconstruct the diagnostic and prove its additional relative-trace
property; it is not an actual nested-pair counterexample.
P33–P36 are a conditional complete next-step consumer, with the actual
strict phase test stated as the unproved premise.

No external literature result is newly imported, so no new external_refs
entry is being asserted. The native facts retain their own literature
provenance. No primary-source search, mathematical computation or new
actor was necessary for this source-specific algebra and PDE application.

Skills read/applied: query-memory, obtain-immediate-conclusions,
direct-proving and construct-counterexamples. The current no-gate task
overrides the default verification/retry workflow: none of this packet
is promoted to a fact or used as a verified downstream predecessor.
# Author scope and proof audit

This is an AUTHOR self-check, not independent review or verifier acceptance.

1. The current TASK and complete PARALLEL24_COMMON expressly prohibit a
   native gate and automatic successor. No fact_submit or actor launch
   occurred. The proposed result is one bounded source/phase reduction.
2. δ,n,h, every row, the physical six roots and the actual first-H output
   are frozen. The proof changes only possible controller parameters λ
   and, conditionally, θ. Neither is a physical reselection.
3. The full original-load equation P(1), exact coefficient difference P(2),
   background and third coefficient are present. Complex aperture masses
   are not identified with real rows at positive h.
4. Atomization is exactly masses PLUS zero-mass spreads. No concentration
   limit is upgraded to total-variation convergence. P(6) keeps all terms.
5. Poisson composition uses the positive separation Γδ-to-Σ_u and the
   complete outgoing problem. No new outer field is continued into its
   material. Only the already paid W0 collar is used.
6. The relative trace bound is derived from finite signed quadrature and
   positive source moduli. It is not asserted for arbitrary small outgoing
   observations. Every constant in P(20) precedes division by the known
   native lower bound c_-s²ell; none is defined by ||z||/e.
7. All fixed C^j costs use the same h. Higher kernel constants grow with j
   but multiply the already paid scalar errors. No new smallness threshold
   is silently imposed to get S9.
8. The real projection is not complex-linear. P(7) includes the conjugated
   finite source and hence conjugated coefficients. The actual phase sign
   is J=Im(z bar q), whose integral is negative in FF4 normalization.
9. Actual conormal sublevel constants are obtained only at B_a via native
   2c part 3. They are not uniform over later geometries. λ can be costly;
   its derivative price is retained in P(21)–(22).
10. The regularization term is paid. The signed phase observation is NOT.
    Quadratic transport does not make inherited phase quadratic and does
    not automatically fit old e_star. All such limitations are explicit.
11. The countertest retains the optical scalar and all-order relative
    traces, but has no physical inner-body realization. It refutes only
    the weakened inference, not the actual-pair estimate or two-wall range.
12. The conditional next step includes complete inverse, load, fields,
    normals, area, reach, gap and every fixed-order geometry cost. It is
    not executed and is not an invariant renewal theorem.
13. No positive upper bound is reported as a floor. Exact signed sums can
    cancel. No original CB pair or global obstruction is claimed.
14. Prior R1/R2 author results were used only as leads and failure history.
    All newly used formulas are derived internally or cite native facts.

First unproved arrow: S14, or the sufficient weighted phase comparison
following S14a, at this same frozen first-H output. That is the requested
alternative (ii), not a hidden assumption inside a positive price claim.
{
  "before": "R2 had a mass-priced transported limiting real source and a signed discrepancy retaining A_gap, Q_src, E_phys, kernel transport and a response integral; canonical real projection lacked source-paid relative wall trace.",
  "after_author_only": "Exact finite-h source transfer to the current wall, all-order relative trace from already paid source moduli, explicit real-density costs, paid regularization from actual q sublevels, and source-paid quadratic phase transport. Exact full phase observation still unbounded by a strict relative margin.",
  "new_verified_facts": [],
  "fact_submit_calls": 0,
  "physical_instance_changes": 0,
  "first_unproved_arrow": "beta_lambda<1 for the full signed current-wall discrepancy",
  "route_worth_continuing": "uncertain",
  "automatic_successor": false
}
flowchart TD
  A[ac6: frozen actual first H and source margins] --> T[AUTHOR: exact finite physical source transfer]
  B[affc and be009: full rows, apertures, original Schur and background] --> T
  C[9c and edce: complete inverse, Poisson, shape and Green identities] --> T
  T --> R[AUTHOR: all-order relative wall trace via signed source estimates]
  R --> M[AUTHOR: explicit real density with all Cj costs]
  Q[2c part 3: actual q sublevel bound] --> G[AUTHOR: regularization error paid]
  M --> G
  T --> P[Exact signed phase observation]
  R --> V[AUTHOR: quadratic first-path phase transport]
  P --> O[OPEN: strict relative phase or combined error bound]
  V --> O
  G --> O
  O -. if proved .-> N[Conditional next physical outer step]
  N -. no renewal established .-> E[OPEN: exact distinct legal CB endpoint]
{
  "execution_backend": "PHAROS",
  "identity": "native source integrity, not new mathematical verification",
  "native_retrievals": [
    {
      "fact_id": "ac6edaca56e3ddfa",
      "field": "statement",
      "path": "results/post_first_h_source/native/ac6edaca56e3ddfa.S.md",
      "native_chars": 12844,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576"
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "field": "proof",
      "path": "results/post_first_h_source/native/ac6edaca56e3ddfa.P.md",
      "native_chars": 47113,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661"
    },
    {
      "fact_id": "affc6ad13adab66d",
      "field": "statement",
      "path": "results/post_first_h_source/native/affc6ad13adab66d.S.md",
      "native_chars": 15355,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305"
    },
    {
      "fact_id": "affc6ad13adab66d",
      "field": "proof",
      "path": "results/post_first_h_source/native/affc6ad13adab66d.P.md",
      "native_chars": 46126,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787"
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "statement",
      "path": "results/post_first_h_source/native/edce6d1507222d53.S.md",
      "native_chars": 14212,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b"
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "proof",
      "path": "results/post_first_h_source/native/edce6d1507222d53.P.md",
      "native_chars": 46063,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "statement",
      "path": "results/post_first_h_source/native/9c6765dbbdd8695f.S.md",
      "native_chars": 5278,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "proof",
      "path": "results/post_first_h_source/native/9c6765dbbdd8695f.P.md",
      "native_chars": 146436,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07"
    },
    {
      "fact_id": "be009316fe50f7a8",
      "field": "statement",
      "path": "results/round3_exact_finite_source/native/be009316fe50f7a8.S.md",
      "native_chars": 7640,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a"
    },
    {
      "fact_id": "be009316fe50f7a8",
      "field": "proof",
      "path": "results/round3_exact_finite_source/native/be009316fe50f7a8.P.md",
      "native_chars": 51545,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838"
    },
    {
      "fact_id": "2c98210dc59fde04",
      "field": "statement",
      "path": "results/round3_exact_finite_source/native/2c98210dc59fde04.S.md",
      "native_chars": 10374,
      "exact": false,
      "equals_native_plus_one_lf": true,
      "capture_sha256": "4663f666d4c067b9fe55c27cd2a0dddfed0f7fe570aed74ddeaae3fef4b1c681"
    }
  ],
  "previous_author_evidence": [
    {
      "gm_id": "71c3072c336bd785",
      "status": "unverified",
      "fact_id": null,
      "evidence_exactly_matches": "results/post_first_h_source/WHOLE.md",
      "sha256": "6c1a89845f6122db57aa90ca1257f3f851b23ce182dec425c0d8f88ec85067a9"
    },
    {
      "gm_id": "3a0cce39b5685d4f",
      "status": "unverified",
      "fact_id": null,
      "evidence_exactly_matches": "results/full_source_price/WHOLE.md",
      "sha256": "4938e494d6196294a2420f39d1c7852f4c0e5ab0d23d413d8abe41eebc320f3c"
    }
  ],
  "all_native_captures_equal_payload_or_payload_plus_one_lf": true
}

