# Fixed actual actuator: real measure approximation and a spectral power certificate

execution_backend: PHAROS. Worker closurephase, round R5.
Status: AUTHOR_RESEARCH_UNVERIFIED. One complete statement/proof object.
No fact_submit is authorized or performed. All new arguments are internal
to P.md. This is a linear source certificate at one fixed actual state.

## Fixed physical objects, norms and actuator

Fix k>0 and d in S² before any geometry, and retain only the incident
plane p(x)=exp(ik d·x), with coefficient one. A legal CB material is
nonempty, bounded and path connected, with compact connected embedded
one-sided C∞ complete boundary and connected own exterior. For a material
E, U_E=p+s_E is the actual sound-soft total field on its entire exterior.
The normal ν_E points from material into fluid. For an outgoing field w,
FF4 means w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2).

Freeze the actual first output (D*,B+) of fact ac6edaca56e3ddfa. In its
frame e3=d, B0 is the torus of major radius 32/k and minor radius 8/k.
Its standard embedding is Y0(θ,φ), its normal is ν0, and the actual new
outer embedding is
  Y0(θ,φ)=((32/k+(8/k)cosθ)cosφ,
            (32/k+(8/k)cosθ)sinφ,(8/k)sinθ),
  ν0(θ,φ)=(cosθ cosφ,cosθ sinφ,sinθ),
  Y+(u)=Y0(u)+a f_H(u)ν0(u), u=(θ,φ) in T²=(R/2πZ)².       (S1)
Here f_H is the once-selected finite REAL trigonometric polynomial and
a>0 is the already executed amplitude. The gap δ>0, finite even physical
grid n, s=2π/n, positive physical channel parameter h, all source rows,
routes, six roots, inner material and physical plane remain fixed.
In particular Y+ is an actual analytic embedding. This does not impose
analyticity on all eligible smooth graphs of ac6.

Let Σ+=∂B+, J+(u)=|∂1Y+×∂2Y+|, and j*=min J+>0.
The observer norms are the unchanged
  X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
  Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C).
Volume H² uses each Cartesian multiindex through order two once; sphere
H² uses the function, covariant gradient and Hessian with ordinary area
4π. The sphere component is COMPLETE complex FF4. X is considered as a
real Hilbert space, with pairing Re〈·,·〉. Restriction Yplus→X has norm ≤1.

For any material E used below, let E_E denote its COMPLETE outgoing Dirichlet solver and
q_E=∂ν_E U_E. Its physical-area Poisson column P_E,y obeys
  E_E g(x)=∫∂E P_E,y(x)g(y)dS_y.
No area factor is included in a point column. Put
  κ+(y)=Obs P_B+,y, K+μ=∫Σ+ q_B+(y)κ+(y)dμ(y).            (S2)
The integral is a Bochner integral in Yplus, for any finite signed REAL
Borel measure μ. Write m=||μ||TV.

Retain the previously fixed real ambient actuator
  H=L²(R³;R³) ⊕ L²(R³;R³),
  S_E v=χ_E exp(-τ_E〈D〉^(1/γ))v, γ>1, τ_E>0,             (S3)
where the REAL C∞ cutoffs χ_E have compact support in |x|<44/k and equal
one on an open neighborhood of the corresponding complete wall.
All these choices precede μ,N and the spectral parameter t. The
Fourier convention is unitary:
  vhat(ξ)=(2π)^(-3/2)∫exp(-ix·ξ)v(x)dx, 〈ξ〉=(1+|ξ|²)^1/2.
Define the actual complete real derivative
  A+(u_D,u_B)=Obs{E_D*(q_D*(S_Du_D·ν_D*))
                      -E_B+(q_B+(S_Bu_B·ν_B+))}.        (S4)
Choose or retain ONE fixed valid full two-wall normalization
  M≥max(1,||A+||_(H→X)), Bcal=A+/M,
  G=Bcal Bcal*, P_t=1_[0,t](G), 0≤t≤1.                  (S5)
P0 includes the entire exact kernel. A previously declared M is not
replaced by an outer-only norm. P explains a sufficient finite bound
using both complete physical inverses and the fixed actuator constants.

## Complete fixed-state conclusion

There are finite constants C_app,C_pre>0 and a_app,b_pre>0 determined
by these fixed data, with the following properties. For every real
finite μ and every integer N≥1, there is an explicitly defined real
u_N in H, having zero inner slot, such that
  ||K+μ-A+u_N||Yplus ≤ C_app m exp(-a_app N^(1/γ)),
  ||u_N||H ≤ C_pre m N exp(b_pre N^(1/γ)).               (S6)
The same constants work for every μ,N. For m=0 use u_N=0.

Here is the entire construction. Push μ to μbar on T² using Y+^-1,
and set
  μhat(ℓ)=∫exp(-iℓ·u)dμbar(u),
  R_N(u)=(2π)^(-2)Σ_|ℓ|∞≤N μhat(ℓ)exp(iℓ·u),
  f_N(Y+(u))=R_N(u)/J+(u).                              (S7)
Choose ONCE a tube F(u,r)=Y+(u)+rν+(u), |r|<w, lying inside the
existing χ_B=1 neighborhood, and a real Gevrey-γ cutoff ρ supported
strictly inside this tube, equal to one near r=0. Define the ambient
vector field
  F_N(F(u,r))=ρ(r)R_N(u)ν+(u)/J+(u), F_N=0 outside.      (S8)
Choose ONCE κ≥1 from the inverse-coordinate bounds in P so that
κ≥2√2 max||D_xu|| on its finite collar charts. Put
  V_N=1_|D|≤κN F_N,
  u_N=(0,-exp(τ_B〈D〉^(1/γ))V_N).                      (S9)
The inverse multiplier in (S9) is applied only to a bandlimited
function, so it defines an actual real L² vector field. The outer
minus sign in (S4) is canceled by the minus sign in (S9).

Every all-order constant in (S6) has a recipe in P. It uses the finite
Fourier coefficients of the ACTUAL Y+, positive area/reach/chart
margins, the COMPLETE outer weak inverse at radius 45/k, original-plane
and full observer loads, the native R18 local factorial recursion
reconstructed for this wall, and explicit Gevrey cutoffs and coordinate
bounds. The entrance norm in that recursion is nonzero even for zero
local forcing. The observer estimate includes all annulus derivatives
through order two and the entire FF4 covariant H² norm.

For reference, if dx=J+(u)W(u,r)du dr in the tube and W≤W*,
one may take
  C_F=3/(2π) sqrt(W*/j*) ||ρ||L²(R),
  C_pre=exp(τ_B)C_F, b_pre=τ_B κ^(1/γ).                 (S10)
A recipe for a_app is min(a_s,a_e), where
  B_K=B_q+B_P,
  c_s=log(2)/(2(2B_K)^(1/γ)), a_s=c_s/2,
  c_e=log(2)/(2(2D_ibp)^(1/γ)), a_e=c_e κ^(1/γ)/4.         (S11)
Here (Q,B_q) and (P,B_P) are the whole source derivative bounds in P,
and D_ibp is the fixed repeated-integration constant there. Every constant
includes physical area, chart partitions, cutoff transitions, complete
inverse and source/observer amplitudes. There is no division by q_B+,
no outer-zero or phase-chart hypothesis, and no shrinking of w,χ,τ or
any physical parameter with N or t.

The resulting complete-normalization certificate is
  ||P_t K+μ||X ≤ m Ω(t),                                (S12)
  Ω(t)=inf_N≥1 {C_app exp(-a_app N^(1/γ))
          +M C_pre sqrt(t) N exp(b_pre N^(1/γ))}.
For sufficiently small t>0,
  Ω(t)≤C_pow t^α [log(1/t)]^p_log,
  α=a_app/[2(a_app+b_pre)],
  p_log=γ a_app/(a_app+b_pre).                           (S13)
In particular P0 K+μ=0. For every 0<α'<α there is a fixed finite C_α'
with ||P_tK+μ||X≤C_α' m t^α' for all 0<t≤1.
These are constructed upper certificates, not optimal prices or
singular-value lower estimates.

The actual smoothed ambient velocities are C∞ and compactly supported.
For every fixed integer j≥0, P gives explicit constants
  ||S_B u_N,B||Cj ≤ C_j m N^(j+5/2).                   (S14)
This bounds the velocities as elements of the actual tangent space.
It does not assert that their unit-amplitude application is geometrically
eligible or pays a nonlinear residual contraction.

## Exact full physical residual and its retained signed remainder

The following definitions make the application entirely explicit.
Let Cδ be the already fixed inward parallel torus, W0 the already paid
continuation of U_B0 to its exterior, and gδ=W0|∂Cδ. Its embedding and
area density are Yδ=Y0-δν0 and
Jδ(θ)=(8/k-δ)(32/k+(8/k-δ)cosθ). Keep the native selected point θ*.
Functions in (θ,φ) on this housing are read through Yδ. Set
  y0=Y0(θ*+π,π), yδ=Yδ(θ*+π,π), Jd=Jδ(θ*+π)>0.
Use the original finite rδ and leading observation L=Obs Lδ of ac6 (S2);
explicitly, put fδ=(Re gδ,Im gδ,cosφ), Hδ0=E_Cδ fδ,
c0=(1,i,0)^T, Fδ0=(Hδ0)^∞, Eδ0=||Fδ0c0||L²(S²)²>0,
Dδ=Jd P_Cδ,yδ fδ(yδ)^T, and
  rδ={-Im(c0* [4πDδ^∞(-d)])
          -2k Re〈Fδ0c0,Dδ^∞c0〉}/(k Eδ0).
Here ∞ is ordinary far field, FF4/(4π); rδ is real, and
  L=Obs[Jd gδ(yδ)P_Cδ,yδ+rδ E_Cδ gδ].                  (S15)
It is not replaced by its small-gap limit.

For 0≤v≤a use the already executed outer path Ψ_v,B_v. Define on Σ_v
  Ψ_v(Y0(u))=Y0(u)+v f_H(u)ν0(u), Σ_v=Ψ_v(Σ0),
  v_v(Ψ_v y)=f_H(y)ν0(y)·ν_v(Ψ_v y),
  V_v=Obs E_Bv(q_v v_v), R_v=Obs(U_Bv-U_D*).
In an expression with a repeated v, the subscript labels the state;
v_v is its scalar physical normal velocity, q_v=q_Bv and ν_v=ν_Bv.
Here f_H(Y0(u)) means f_H(u), and Σ0=∂B0. The whole Ψ_v is the
fixed native collar extension of this wall formula. Write K_v^tr for
the map on measures on Σ0 with kernel
  K_v^tr(y)=q_v(Ψ_v y)Obs P_Bv,Ψ_v y.
K_0=K_0^tr, whereas K+ in (S2) acts on physical Σ+.

Define the fixed, source-prescribed real measures
  μ0^r=-s²δ[Jd δ_y0+rδ dS0],
  μa^r=(Ψ_a)#μ0^r-a v_a dS_a.                          (S16)
The pushforward supplies no extra area factor. Its continuous density
from dS0, written on Σ_a, is -s²δ rδ/(j_a^surf∘Ψ_a^-1),
where Ψ_a*dS_a=j_a^surf dS0; its atom has mass -s²δJd.

Let H_n=Σ_p P_Cδ,y_p r_p^T retain every frozen real three-component
row, including feedback. Define its ordinary far-field Gram and load
  G_n=(H_n^∞)*H_n^∞, b_n=4π H_n^∞(-d),
  c_n=(A_n-ikG_n)^-1 b_n.
A_n is the original real six-entry Schur target. At the SAME actual
positive-h root put t_h=h³exp(-μ_ch/h),
  Hhat_h=w_h^phys/t_h, Fhat_h=Hhat_h^∞,
  Ghat_h=Fhat_h*Fhat_h, bhat_h=4πFhat_h(-d),
  Mhat_h=A_n-ikGhat_h, c_h=Mhat_h^-1 bhat_h,
  U_D*=v_h^bg+Hhat_h c_h.                              (S17)
Here * uses full sphere integration; ∞ is FF4/(4π). Define
  A_gap=L+δ[Jd K0(y0)+rδ Obs E_B0 q0],
  Q_src=Obs(E_Cδ gδ-H_n c_n)-s²L,
  E_phys=-Obs[(v_h^bg-U_Cδ)+(Hhat_h-H_n)c_h
                                      +H_n(c_h-c_n)].  (S18)
All three coefficients and cross-Gram entries remain, and exactly
  c_h-c_n=Mhat_h^-1[(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].      (S19)

Then the actual residual has the exact identity
  R_a=K+μa^r+Δ_a,
  Δ_a=s² A_gap+Q_src+E_phys+(K0-K_a^tr)μ0^r
                       +aV_a-∫_0^a V_v dv.            (S20)
This retains finite gap, signed grid/passive, physical background,
full Gram/load/root, transported kernel and integrated motion errors.
Consequently
  ||P_tR_a||X≤||μa^r||TV Ω(t)+||P_tΔ_a||X.              (S21)
The elementary mass bound is
  ||μa^r||TV≤s²δ[Jd+|rδ|area(Σ0)]
                         +a∫Σ_a |v_a|dS_a.            (S22)

A paid residual-relative mass bound ||μa^r||TV≤M1||R_a||X and a bound
on ||P_tΔ_a||X are separate physical inputs. Neither is deduced from
(S6) or (S13). In particular an independently paid estimate
  ||P_tΔ_a||X≤C_Δ||R_a||X t^β+C0||R_a||X², β>0,
would combine with (S21); it is not established here. An O(||Δ_a||)
allowance is not this spectral estimate and is not a positive error
floor. Subtracting an optical field changes Δ_a by that exact field.

No general C∞ wall Gevrey radius, future-state renewal, nonlinear
affordability, new physical design, actual inner-current inverse,
outer conormal zero or exact distinct equal-FF4 pair is claimed.
