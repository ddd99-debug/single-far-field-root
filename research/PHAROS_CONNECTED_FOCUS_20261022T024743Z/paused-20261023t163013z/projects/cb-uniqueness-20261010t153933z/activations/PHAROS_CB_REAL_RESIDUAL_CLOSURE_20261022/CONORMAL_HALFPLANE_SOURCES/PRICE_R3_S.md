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
