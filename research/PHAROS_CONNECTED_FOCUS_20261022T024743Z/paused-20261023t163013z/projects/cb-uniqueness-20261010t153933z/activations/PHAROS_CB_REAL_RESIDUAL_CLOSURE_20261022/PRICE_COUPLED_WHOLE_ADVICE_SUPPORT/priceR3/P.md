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
