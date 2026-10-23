# Complete closurephase R5 author packet

AUTHOR_RESEARCH_UNVERIFIED. No native gate. One complete fixed-state proposition.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete proof of the fixed actual actuator certificate

AUTHOR_RESEARCH_UNVERIFIED. All steps below are internal to this single
S/P object. No new step is used as an accepted fact. Native facts are
cited by their actual identifiers; historical AUTHOR headers inside
their accepted payloads do not change fact-graph membership.

## P1. Actual state, complete derivative, and the fixed normalization

The actual existence, polynomial surface formula, original finite
parameters, first output and positive full geometric reserves are
those of fact ac6edaca56e3ddfa. The original finite three-column
construction and same-root representation are supplied there and in
fact affc6ad13adab66d. This proof does not reselect any of those data.

For a fixed smooth complete material E, use V_E={u in H¹(B_45/k\closure(E)):
Tr_∂E u=0}, with its actual H¹ norm. The complete weak outgoing
operator is
  a_E(u,v)=∫(∇u·∇conj(v)-k²u conj(v))
                -〈T_45 Tr u,Tr v〉.                    (P1)
Here T_45 contains EVERY sphere harmonic. Fact 9c6765dbbdd8695f,
Part I §0, proves that this operator is invertible without an interior
nonresonance assumption: the real comparison is Fredholm, the
positive imaginary part of every outgoing sphere eigenvalue kills
a null solution's outer trace, and complete outgoing uniqueness
kills the solution. Let K_E be the norm of this full inverse.
The inner K_D* is not a complementary or housing inverse.

The same fact, Part I §§1–2 and Part II, proves the following precise
actual-domain mechanism. For a real smooth compact ambient velocity
W, pull the complete equation under I+εW. The coefficients are
det(I+εDW)(I+εDW)^-1(I+εDW)^-T and det(I+εDW);
the sphere load is unchanged because the support is inside 44/k.
A Neumann series in the complete weak operator and the fixed-chart
Dirichlet estimates give differentiability in H¹ and every fixed
collar smooth norm. Differentiation of the zero wall trace yields
the outgoing Eulerian derivative -E_E(q_E W·ν_E).
Consequently the residual U_B-U_D has exactly (S4).
This is a derivative of the coefficient-one original plane problem.

Every L² actuator input gives a smooth compact real W=S_Eu. In fact,
for a multiindex β,
  ||∂^β exp(-τ_E〈D〉^(1/γ))u||∞
  ≤I_E,|β| ||u||2,
  I_E,r=(2π)^(-3/2)
     (∫R³ |ξ|^(2r) exp(-2τ_E〈ξ〉^(1/γ))dξ)^1/2.         (P2)
These explicit radial integrals are finite. Leibniz with the fixed
χ_E defines finite constants
  J_E,j=Σ_|α|≤j Σ_β≤α binom(α,β)
                     ||∂^(α-β)χ_E||∞ I_E,|β|.
Use Euclidean vector norms inside each derivative in this displayed
Cj sum. For a component-summed convention replace J_E,j by 3J_E,j.
Thus ||S_Eu||Cj≤J_E,j||u||2 for each fixed j.

The complete Green/Poisson construction of native9c gives smooth
observation-valued columns on each entire fixed wall. Write
  H_E=area(∂E) sup_y ||q_E(y)Obs P_E,y||X.
Then ||A+||≤H_D*J_D,0+H_B+J_B,0. This is one sufficient finite
full two-wall norm certificate; finite-order Green-load estimates
using K_E give the H_E. It does not replace an already fixed valid M.
All later estimates retain precisely the M in (S5), including its
possibly large inner-body contribution.

Actual small ambient paths for any one such velocity follow from
||εDW||∞<1/2 and the positive reach, gap and observation margins.
They preserve full CB connectedness by ambient isotopy. This
justifies tangent-space admissibility and the derivative. No
unit-sized path, nonlinear contraction or simultaneous nonlinear
budget for all N is asserted.

## P2. Quantitative geometry on this actual analytic outer wall

Use component sums throughout constant recipes. For a finite
trigonometric polynomial T, set
  C_T(r)=Σ_ℓ |T_ℓ| exp(r|ℓ|1).
This bounds its holomorphic continuation to |Im u_j|≤r. In particular
Y+=Y0+a f_Hν0 and S=∂1Y+×∂2Y+ are finite polynomials.
Put D=S·S, with the bilinear dot in its complex extension.
On real u, D=J+²≥j*².

Let C_D,1=Σ_ℓ |D_ℓ||ℓ|1 exp(|ℓ|1). Choose
  r_c=min(1,j*²/[2(1+C_D,1)]).
For |Im u_j|≤r_c, integration along the imaginary straight segment
gives |D(u)-D(Re u)|≤r_c C_D,1≤j*²/2.
Thus Re D≥j*²/2. The principal square root J=√D has its positive
real branch and |J^-1|≤√2/j*. The maximum |J| is at most
C_D(1)^1/2. Cauchy estimates, first on this strip and then on its
half-width, give derivative pairs for Y+,J,J^-1,ν+=S/J and their
finite derivatives. A pair (A,B) means all derivatives of total
order r are bounded by A B^r(r!)^γ, using l1 coordinate tensor and
component-sum norms. One can first obtain analytic pairs with r!
and then use r!≤(r!)^γ. Coordinate factors are included by using
the sum of component bounds and enlarging the growth constant.

Choose w>0 smaller than one quarter of the actual outer reach, one
quarter of the distance from Σ+ to the complement of the fixed χ_B=1
open neighborhood, and the fixed observation/support margins.
Further fixed reductions in this paragraph are made once. The map
  F(u,r)=Y+(u)+rν+(u), |r|<w,
is globally injective modulo torus periodicity and has positive
Jacobian. Choose the orientation of u so
  det DF=J+(u) W(u,r)>0.                               (P3)
The real extrema W_*,W* are finite with W_*>0; alternatively the
reach and curvature bounds give bounds after reducing w.
Equation (P3), including the separate J+, is the volume measure.

On finitely many lifts of torus rectangles use slightly larger
coordinate neighborhoods than the supports ultimately needed.
The real inverse matrix bound L, complex second-derivative bound H,
and available complex radius R_c are obtained from DF, its positive
real determinant and the preceding Cauchy estimates. More explicitly,
at a real center z0, choose
  r_z≤min(R_c/2,1/[4L(1+H)]), r_x=r_z/(4L).
For |z-z0|≤r_z the normalized derivative differs from the identity
by at most 1/4. The equation F(z)=x is a contraction after application
of DF(z0)^-1, for |x-F(z0)|≤r_x. It maps the coordinate ball into
itself and gives a holomorphic inverse branch there.
Cauchy's bound with this fixed r_x yields analytic derivative pairs
for the local u(x),r(x). This proves their quantitative regularity;
no global holomorphic inverse or complex physical material is needed.

Use a finite real covering with positive margins inside these inverse
charts. All minima, maxima, finite coefficient sums, Cauchy radii and
covering bounds in this paragraph are fixed geometric data.
They depend on the already fixed a,f_H,k and actual reserves, never
on μ,N,t. In particular choosing these local reference charts is
not a smallness assumption on a new graph over the old torus.

We record the elementary calculus used below. For Gevrey pairs,
  product: (A1A2,B1+B2),
  sum: (ΣAi,max Bi),
  derivative: (AB J_γ,1,2B),
  J_γ,l=sup_r≥0 2^-r((r+l)!/r!)^γ<∞.                  (P4)
Leibniz proves the product rule because
binom(n,r)(r!)^γ((n-r)!)^γ/(n!)^γ≤1.
The displayed J is a fixed finite polynomial-exponential supremum,
and can be bounded by maximizing its finitely many monomial terms.

For composition, use
  Comp((A,B),(H,C))=(2A,2C(1+2BH)).                    (P5)
Indeed, in the partition formula for a derivative of total order n,
with k blocks of positive sizes j_i summing to n,
k!Πj_i!≤n!. After division by (n!)^γ, the remaining nonnegative
coefficients are bounded by the coefficients of the scalar series
A/[1-BHCz/(1-Cz)]. On |z|≤[2C(1+2BH)]^-1 this is ≤2A.
This is jet majorization, and does not assume a Gevrey Taylor series
converges. For reciprocal of a real scalar ≥d>0, the outer analytic
function has pair (2/d,2/d) on disks of radius d/2.
Square roots and finite matrix inverses follow by this rule, the
positive lower bound and determinant polynomials.
All vectors/matrices use component sums, so no omitted component
factor is hidden in a scalar norm conversion.

## P3. Complete local factorial estimate, including its entrance

The following reconstructs the local mechanism in accepted
aa9b6ba2ea9d515f, P.1–P.4, for B+ as the actual fixed reference.
It uses neither that theorem's q-zero chart nor its nonlinear
carrier conclusion. All formulas below apply to ordinary geometric
source charts of B+.

Flatten the physical Helmholtz equation with F on the fluid side.
With J_F=DF and j_F=det DF it is
  Lu=Σ a_ij ∂ij u+Σ b_j∂j u+k²u,
  a=J_F^-1J_F^-T, b_j=j_F^-1 Σ_i∂i(j_F a_ij).          (P6)
The actual coefficients depend on the normal coordinate. Use P2,
(P4)–(P5) and the positive determinant to obtain finite H_c,A_c≥1
such that every coefficient c_η, |η|≤2, satisfies
  ||D^β c_η||∞≤H_c A_c^|β|(|β|!)^γ.
Let λ0I≤a≤Λ0I, E1=3H_c A_c, E_b=3H_c, E_c=k².
All these are obtained from geometry, not unknown solution derivatives.

Choose a common chart radius R0≤1 inside all chart/collar margins,
and R0≤λ0/[1000(1+E1+E_b+E_c)]. Choose a fixed radial cutoff with
first two derivatives bounded by C_χ. A permissible local estimate is
  ||D²v||L²(B_r^+)
    ≤C_D[||Lv||L²(B_(r+h)^+)
             +h^-1||Dv||L²(B_(r+h)^+)
             +h^-2||v||L²(B_(r+h)^+)],                 (P7)
for zero flat trace, R0/4≤r, 0<h≤r, r+h≤R0, where one may use
  C_D=10^6(1+λ0^-1)(1+Λ0+E_b+E_c)(1+C_χ)².

For clarity, this finite-order estimate comes from freezing the leading
matrix, transforming its quadratic form to the Laplacian while retaining
the boundary plane, and odd reflection for zero trace. Whole-space
Fourier transformation bounds the Hessian by λ0^-1 times the frozen
operator. Coefficient variation is ≤3E1R0; tangential Poincaré gives
||Dv||2≤2R0||D²v||2, ||v||2≤4R0²||D²v||2 for supported v.
The choice of R0 absorbs these three perturbations. Apply this bound
to a cutoff times v; its first two derivatives give (P7).
The H² entrance for a weak H¹ solution follows by tangential difference
quotients and then solving the equation for its second normal
derivative, using a33≥λ0. This is exactly the finite procedure in
native9c II.2 and nativeaa9b P.2, not an assumed all-order regularity
theorem. Set R=R0/2 and apply (P7) at r=R,h=R. It gives
  ||u||H²(B_R^+)≤C_st(||u||H¹(B_(2R)^+)+||Lu||L²(B_(2R)^+)). (P8)
For example C_st=1+C_D(1+R^-1+R^-2) is sufficient, with C_D
understood in the Hessian sum convention of (P7). The H¹ terms in
H² are bounded directly, and its second derivatives are bounded
by (P7). Native9c's difference-quotient argument justifies initial
H² membership; the displayed estimate supplies the constant.
In particular every homogeneous indexed load below has the explicit
entrance C_st C_pull K_ext||ell||. No unknown all-order norm is an
input. Repeated finite applications justify the differentiations.

Here Lu=0 and the flat trace is zero. Set E=||u||H²(B_R^+), which
must be retained. For m≥0 let d_m(r) be the maximum L² norm of order
m+2 derivatives with at most two normal indices. Put d_-1 for order
one and d_-2 for order zero. Define
  N_m=sup_R/2≤r<R (R-r)^(m+2)d_m(r)/[m!]^γ,             (P9)
where [m!]=1 for m<0. Then N_-2,N_-1,N_0≤E.
For |α|=m tangential, the exact equation is
  L∂_u^αu=-Σ_|η|≤2 Σ_0<β≤α binom(α,β)
                          (∂_u^β c_η)∂_u^(α-β)D^ηu.  (P10)
No lower-order or normal-coordinate coefficient is discarded.
Apply (P7) with h=(R-r)/(m+1). If |β|=j and l=2-|η|, the solution
factor is bounded by d_(m-j-l), l=0,1,2. There are at most ten
coefficient terms, with mixed derivatives combined. Thus
  d_m(r)≤C_D[h^-1d_(m-1)+h^-2d_(m-2)
       +10H_c Σ_j=1..m binom(m,j)A_c^j(j!)^γ
                              Σ_l=0..2 d_(m-j-l)]       (P11)
at r+h on the right.

After the weighting in (P9), the radius ratio powers are ≤8;
the cutoff ratios are ≤2 and ≤9. The factorial ratio
binom(m,j)(j!)^γ[(m-j-l)!]^γ/(m!)^γ is ≤1.
With x=A_cR and C5=10^6C_D(1+H_c), regrouping j+l gives
  N_m≤C5[N_(m-1)+N_(m-2)+Σ_i=1..m+2 x^i N_(m-i)].      (P12)
Define
  λ=16(1+C5)(1+A_cR+R),
  M_rec=λ² max(1,4C5)E.
The two initial negative indices and N0 are bounded by
M_rec λ^m. Inductively the ratio of (P12) to M_recλ^m is at most
  C5(λ^-1+λ^-2)+C5(x/λ)/(1-x/λ)<1.
Therefore, for n=|α|+j and j≤2,
  ||∂_u^α∂_r^j u||L²(B_R/2^+)≤M_rec(2λ/R)^n(n!)^γ.    (P13)
If E=0 the solution vanishes locally and all bounds hold separately.
Local homogeneous forcing has not been used to set E=0.

Divide the full equation by a33 and write
  ∂rr u=Σ_η3≤1, |η|≤2 c_N,η D^ηu.
P2 supplies pairs (H_N,A_N) for all these coefficients; enlarge H_N
to include their finite component sum. Put
  B=max(1,2λ/R,2A_N),
  ϑ=max(2,80H_N), H_U=max(M_rec,E), D0=Bϑ.
Then
  ||∂_u^α∂_r^j u||2≤H_U B^n(n!)^γ ϑ^j.               (P14)
To prove this, induct on total n, then on j at fixed n. Differentiating
the divided equation j-2 times normally and |α| times tangentially
retains every β derivative of every c_N,η. Terms with |η|=2 and β=0
have at most j-1 normal indices; all others have smaller total order.
Vandermonde and the factorial inequality bound the total coefficient
ratio by
  (10H_N/ϑ)Σ_r≥0(A_N/B)^r≤20H_N/ϑ≤1/4.
This closes the induction and pays all normal derivatives.

A fixed half-ball H²→L∞ extension and cutoff estimate gives
  ||D^αu||∞≤C_S R^-3/2 H_U D0^(n+2)((n+2)!)^γ
on B_R/4^+ and its flat face. C_S is a fixed numerical
extension/Sobolev constant, enlarged for the finitely many derivatives.
For example reflection by a linear combination of u(z,-r),u(z,-2r)
matches value and first derivative; Fourier Cauchy–Schwarz gives
the H² embedding. Scaling on a fixed half ball gives the displayed
conservative R^-3/2 factor for R≤1. Hence a field pair is
  A_U=C_S R^-3/2 H_U D0²J_γ,2, B_U=2D0.                (P15)
The physical scalar conormal on zero trace is
  ∂ν U(Y+(u))=sqrt(a33(u,0)) ∂_r u(u,0).               (P16)
It carries no area density. If (H_ν,B_ν) prices sqrt(a33), a pair is
  A_∂=H_ν A_U B_U J_γ,1, B_∂=B_ν+2B_U.               (P17)
Every growth constant here is independent of the entrance amplitude.
A_∂ is linear in E. The finite cover uses the smallest R and largest
listed constants. The estimates hold in the original torus coordinates,
whose local lifts differ by constants.

## P4. Whole observation-valued source kernel, including FF4

Let K_ext=K_B+ for (P1). The fixed sphere load of the original plane is
  ℓ_p(v)=〈∂_r p-T_45p,Tr v〉.
For x in the closed larger annulus define Φ_k(z)=exp(ik|z|)/(4π|z|),
  ℓ_x(v)=〈∂_r Φ_k(x-·)-T_45Φ_k(x-·),Tr v〉.
For ω on the entire unit sphere set p_ω(z)=exp(-ikω·z), and
  ℓ_ω(v)=〈∂_r p_ω-T_45p_ω,Tr v〉.                     (P18)
The observer-to-sphere distance is at least 1/k.
Trace bounds, ||T_45||, the sphere area, this distance, and explicit
derivatives of Φ_k and p_ω bound all x and covariant ω derivatives
through order two. Specifically define L_obs² to be the sum over
|β|≤2 of ∫Aplus ||∂_x^βℓ_x||V*² dx, plus the integrals over S²
of ||ℓ_ω||V*², ||∇_ωℓ_ω||V*², ||∇²_ωℓ_ω||V*².
The tensor norms can be taken as sums of component V* norms in a
fixed finite sphere atlas, with the fixed metric conversion factors.
This gives a finite explicit upper certificate for the same H² norm.
It contains no projection onto finitely many angular modes.
For a completely finite load recipe, let C_tr be the H¹→H^(1/2)
sphere trace norm, C_lip the C¹→H^(1/2) norm on that sphere, and
C_0 the L²→H^(-1/2) norm. For any of the indexed test functions g,
  ||ell_g||V*≤C_tr[C_0 area(S_45)^1/2||∂_r g||∞
                 +||T_45||C_lip(||g||∞+||∇_S g||∞)].
Apply this to the index derivatives as well. The finitely many free
kernel derivatives through total order three can be bounded by Cauchy
on a complex coordinate polydisk of radius (1/k)/(32sqrt(3)); its
square-root branch is safe because the real separation is ≥1/k.
The modulus of the free kernel there is bounded by exp(1/8)k/π
after a conservative enlargement. Test-plane derivatives are explicit
polynomials in k,z,ω times exp(-ikω·z), with |z|=45/k.
Sphere covariant derivatives add only the fixed sphere metric factors.
Multiply these finite suprema by the observer volumes/areas in the
definition of L_obs. This recipe makes L_obs independent of any
unknown high source derivative.

For any one of these loads and its indicated derivatives, the solution
A_B+^-1ℓ is homogeneous near Σ+ and has zero wall trace. Under F,
its entrance in (P8) is at most
  E_ℓ≤C_st C_pull K_ext ||ℓ||V*.                       (P19)
C_pull is the finite H¹ change-of-coordinate bound, from (P3) and
DF. Formulas (P9)–(P17) give
  ||∂_u^α ∂ν(A_B+^-1ℓ)(Y+(u))||
     ≤C_∂ K_ext ||ℓ||V* B_∂^|α|(|α|!)^γ,              (P20)
where C_∂ is the result of the displayed finite recipes with
E=C_st C_pull and K_ext||ℓ|| removed. This defines the constant
without a supremum over unknown high solution derivatives.

For ℓ_p this scalar trace is the actual q_B+.
For ℓ_x the solution is the zero-wall Green function in its source
variable, Φ_k(x-y)-E_B+[Φ_k(x-·)|Σ+](y).
It has exactly the sphere load in (P18); complete uniqueness identifies
it. Native9c Part I §2 proves the positive material-normal formula
P_B+,y(x)=∂ν_yG_B+(x,y).
For ℓ_ω the trace is precisely the FF4 Poisson kernel
  F_(P_B+,y)(ω)=∂ν_y[p_ω-E_B+(p_ω|Σ+)](y).             (P21)
There is no additional 4π: its asymptotic convention is already FF4.
This is also the actual source/observer mechanism of accepted
34fbf721b9d4334b, P§2. The mathematical indexed planes in (P18)
compute a kernel and do not change the sole physical illumination.

The inverse is bounded and independent of x,ω. Difference quotients
of the smooth load families converge in V*, hence their solutions
converge in H¹. The local finite-order estimate upgrades these
differences to the needed trace derivatives. Applying (P20) to
every index derivative and integrating its square proves, with
finite Q,P,B_q,B_P,
  ||∂_u^α(q_B+∘Y+)||∞≤Q B_q^|α|(|α|!)^γ,
  ||∂_u^α(κ+∘Y+)||L∞(Yplus)≤P B_P^|α|(|α|!)^γ,        (P22)
where Q=C_∂K_ext||ℓ_p|| and P=C_∂K_ext L_obs are permissible
after the finite chart factors. One may use B_q=B_P=B_∂.
Thus for the entire kernel K(u)=q_B+(Y+(u))κ+(Y+(u)),
  ||∂_u^α K||L∞(Yplus)≤QP B_K^|α|(|α|!)^γ,
  B_K=B_q+B_P.                                        (P23)
The amplitude can contain K_ext². Full inverse amplification is
retained; no complementary inverse is substituted.
Only physical fluid-side charts were used. No inward continuation
of the moved U_B+ is assumed. Analyticity of an individual observer
function alone would not give (P22); the common load estimate and
integration above are essential.

## P5. Exact real surface Fourier reproduction

The map Y+ is a Borel isomorphism between T² and Σ+, so pushforward
by its inverse preserves total variation. For every ℓ, |μhat(ℓ)|≤m.
Since μ is real, μhat(-ℓ)=conj(μhat(ℓ)), hence R_N and f_N are real.
Orthogonality gives
  ∫T² exp(-iℓ·u)R_N(u)du=μhat(ℓ) for |ℓ|∞≤N,
and zero for all other ℓ. In particular ∫Σ+f_NdS=μ(Σ+).
No positivity of f_N is required by the real ordinary actuator.

Because dS=J+du, the EXACT identity is
  Obs E_B+(q_B+ f_N)=∫T² K(u)R_N(u)du.                 (P24)
This accounts for the area density once. Multiplication by q was
never inverted.

Let Khat(ℓ)=(2π)^(-2)∫T²K(u)exp(-iℓ·u)du. For r=|ℓ|∞≥1,
integration by parts j times in a maximizing coordinate and (P23)
give
  ||Khat(ℓ)||Yplus≤QP(B_K/r)^j(j!)^γ.
Put σ=1/γ, x=(r/(2B_K))^σ, and take j=floor(x) when x≥2.
Then j≥x/2 and (B_K/r)^j(j!)^γ≤2^-j.
For x<2 use the j=0 bound. Consequently
  ||Khat(ℓ)||Yplus≤2QP exp(-c_s r^σ),
  c_s=log(2)/(2(2B_K)^σ).                              (P25)
This also proves absolute uniform convergence of the vector-valued
Fourier series. Uniform convergence permits integration against μbar.

There are exactly 8r integer vectors of max norm r. Comparing the
integrals of this absolutely convergent series against μbar and R_Ndu
gives
  ||K+μ-Obs E_B+(q_B+f_N)||Yplus
       ≤16QP m Σ_r>N r exp(-c_s r^σ)
       ≤C_s m exp(-a_s N^σ), a_s=c_s/2.                (P26)
One completely specified bound is
  C_s=16QP γ[
       d_s^(-2γ)Γ(2γ)+d_s^(-γ)Γ(γ)], d_s=c_s/2.        (P27)
Indeed Σ_r≥1 r exp(-d_s r^σ)
≤∫_0∞(x+1)exp(-d_s x^σ)dx, because on [r-1,r] the
integrand is at least r exp(-d_s r^σ).
Here Γ(z)=∫_0∞t^(z-1)exp(-t)dt; this notation only abbreviates a
finite elementary integral. No numerical evaluation is needed.

## P6. A fixed Gevrey extension with its complete L² and cutoff cost

We give explicit cutoff and partition recipes. Put β=1/(γ-1) and
b(t)=exp(-t^-β) for t>0, zero for t≤0. On the disk
|z-t|≤δ_b t, with δ_b=min(1/4,1/(8β)), the branch of z^-β obeys
Re z^-β≥c_b t^-β, c_b=(1+δ_b)^-β/2.
Cauchy and maximization of t^-j exp(-c_b t^-β) imply
  |b^(j)(t)|≤[δ_b^-1(c_bβ)^(-1/β)]^j (j!)^γ.           (P28)
For j=0 use |b|≤1. The maximization uses
sup_y≥0 y^(j/β)exp(-c_by)=(j/(e c_bβ))^(j/β)
and j!≥(j/e)^j. Every derivative tends to zero at t=0 from
the right, so zero extension is C∞ with the same bound.

The transition θ(t)=b(t)/(b(t)+b(1-t)) is zero for t≤0 and one
for t≥1. On [0,1] its denominator is ≥exp(-2^β), because one
argument is ≥1/2; outside this interval it is ≥exp(-1).
The pair for θ is thus explicitly obtained from (P28), sums,
products and (P5) for the reciprocal, retaining exp(2^β).
Fixed rescaling by a transition length ℓ multiplies its growth
constant by ℓ^-1. Choose
  ρ(r)=θ((r+3w/4)/(w/4)) θ((3w/4-r)/(w/4)).             (P29)
It equals one on [-w/2,w/2], is supported in [-3w/4,3w/4],
and is flat at the support edges. Its derivative pair (A_ρ,B_ρ)
and ||ρ||2≤sqrt(3w/2) are now fully specified by w and γ.
This is an auxiliary extension cutoff, not a change to χ_B or τ_B.

Choose finitely many ambient boxes whose smaller boxes cover a
neighborhood of the closed tube |r|≤3w/4, each larger box lying
inside one inverse chart from P2. Products of fixed translates and
rescalings of θ give nonnegative bumps ζ_j^0 supported in the
larger boxes and equal one in the smaller boxes.
Their sum Θ is ≥1 on a slightly enlarged neighborhood of the tube.
Set ζ_j=ζ_j^0/Θ there. Form products with ρ, and extend them by zero;
ρ vanishes on a neighborhood of the auxiliary outer boundary.
Thus no singular reciprocal is used near a support edge.
The pair for each ζ_jρ follows from (P4)–(P5), the lower bound one,
all box transition lengths and the finite box count. The sum of
the ζ_j is one wherever ρ≠0. This is an actual fixed finite
partition with quantitative Gevrey bounds.

The field F_N in (S8) is globally smooth by flatness of ρ, and is
real. Its exact normal trace is f_N. Formula (P3) gives
  ||F_N||2²
    =∫T²∫ |ρ(r)|² |R_N(u)|² W(u,r)/J+(u) dr du
    ≤(W*/j*)||ρ||2²||R_N||L²(T²)².                    (P30)
The normal is a unit vector at real points. By Parseval,
  ||R_N||L²(T²)²=(2π)^(-2)Σ_|ℓ|∞≤N |μhat(ℓ)|²
                 ≤m²(2N+1)²/(2π)².
For N≥1, this proves ||F_N||2≤C_F mN with C_F in (S10).
A point mass was never assigned an L² density norm.

On an ambient inverse chart with one lift u_j(x) of torus coordinates,
define the compact vector amplitude
  b_j(x)=ζ_j(x)ρ(r(x))ν+(u_j(x))/J+(u_j(x)).
It is smoothly zero extended, supported strictly inside the chart,
and has a pair (A_bj,B_bj) calculated by P2 and (P4)–(P5).
We have the exact finite expansion
  F_N(x)=(2π)^(-2)Σ_|ℓ|∞≤N μhat(ℓ)
                      Σ_j b_j(x)exp(iℓ·u_j(x)).         (P31)
Different local lifts differ by 2π integer vectors, so their phases
agree. The Fourier integral below is in ambient x coordinates;
no volume Jacobian is inserted again into b_j.

## P7. Uniform ambient high-frequency tail at a fixed width

Use Euclidean matrix norms in the phase-gradient test, and choose
  κ=max(1,2√2 max_j||D_xu_j||∞)
over neighborhoods of the compact amplitude supports.
For |ξ|≥κN, |ℓ|∞≤N, set
  φ(x)=x·ξ/|ξ|-(ℓ/|ξ|)·u_j(x).
Then |∇φ|≥1/2. The parameters ξ/|ξ| and ℓ/|ξ| range in fixed compact
sets, and all derivatives of the inverse coordinates have the paid
pairs of P2. Thus g=∇φ has a common pair, uniformly over these
parameters and the finite charts. Its Euclidean squared length is
≥1/4. Products, the reciprocal recipe at lower bound 1/4 and (P5)
give a uniform pair (A_V,B_V) for
  V=∇φ/|∇φ|².                                        (P32)
This uses only real derivatives of the phase. In the zeroth-order
vector bound include ||ξ/|ξ|||1≤sqrt(3).
All these constants are independent of μ,N,ℓ,ξ in this region.

Take
  B_*≥2 max(1,max_j B_bj,B_V),
  D_ibp≥12(1+A_V)(B_*+B_V).
For T b=div(Vb), applied componentwise to a vector amplitude, we claim
  ||∂^α T^r b_j||∞
     ≤A_bj B_*^|α| D_ibp^r((|α|+r)!)^γ.                 (P33)
At r=0 this is the amplitude pair. To pass from r to r+1,
expand T b=V·∇b+(div V)b. Let n=|α|. Summing all
multiindices β≤α of length l yields binom(n,l).
After division by the proposed factorial, the two factorial factors
are bounded by
  binom(n,l)/binom(n+r+1,l)^γ≤1,
  binom(n,l)/binom(n+r+1,l+1)^γ≤1,
respectively. The derivative powers leave B_* or B_V and
(B_V/B_*)^l. The three ambient components give total ratio at most
  3A_V(B_*+B_V)/[D_ibp(1-B_V/B_*)]<1.
This proves (P33), including all derivatives of V.
The amplitude support remains strictly inside its chart.

Since V·∇exp(-i|ξ|φ)=-i|ξ|exp(-i|ξ|φ), integration by parts r times
has no boundary term. For the unitary ambient Fourier transform,
  |Fourier[b_j exp(iℓ·u_j)](ξ)|
    ≤(2π)^(-3/2) vol(supp b_j) A_bj
                                    (D_ibp/|ξ|)^r(r!)^γ.
Use the same integer optimization as in P5. For every |ξ|≥κN,
  |Fourier[b_j exp(iℓ·u_j)](ξ)|
    ≤C_bj exp(-c_e |ξ|^σ),
  C_bj=2(2π)^(-3/2)vol(supp b_j)A_bj,
  c_e=log(2)/(2(2D_ibp)^σ).                              (P34)
This is a common mode estimate, not a separate analytic statement
with constants growing with ℓ.

By (P31) and |μhat|≤m,
  |Fhat_N(ξ)|≤C_T m N² exp(-c_e|ξ|^σ),
  C_T=9(2π)^(-2)Σ_j C_bj,  |ξ|≥κN.                   (P35)
The vector norm is the component sum used throughout.
Let V_N=Π_κN F_N. Fourier inversion and (P35) give
  ||V_N-F_N||∞
    ≤4π(2π)^(-3/2) C_T mN²
                         ∫_κN^∞ r²exp(-c_e r^σ)dr.     (P36)
Put d_e=c_eκ^σ/4, a_e=d_e. Split the exponential into two halves
before extending the radial integral to zero. Then
  ∫_0∞r²exp(-(c_e/2)r^σ)dr
       =γ(c_e/2)^(-3γ)Γ(3γ)=I_tail.
Also
  N²exp(-d_e N^σ)≤(2γ/(e d_e))^(2γ)=H_tail.
Consequently
  ||V_N-F_N||∞≤C_e m exp(-a_e N^σ),
  C_e=4π(2π)^(-3/2) C_T I_tail H_tail.                 (P37)
Here the remaining half-exponent is exp(-2d_eN^σ), of which one
d_e pays N². Every chart, volume, cutoff and transition cost occurs
in this explicit recipe. The fixed κ is selected once. There is
no width chosen as a function of the approximation tolerance.

## P8. The unchanged actuator and both error and preimage bounds

The Fourier transform of V_N is supported in |ξ|≤κN and has the
Hermitian symmetry of a real vector field. Multiplying by the real,
even, bounded-on-this-ball symbol exp(τ_B〈ξ〉^σ) preserves that
symmetry and produces an L² vector. With (S9),
  S_B u_N,B=-χ_B V_N, A+u_N=Obs E_B+(q_B+ V_N·ν+),      (P38)
because χ_B=1 on the wall. No global inverse for S_B is asserted.

The norm of a Fourier projection is one. Equations (P30) and (P38)
give
  ||u_N||H
  ≤exp(τ_B(1+κ²N²)^(σ/2)) C_FmN
  ≤exp(τ_B)C_FmN exp(τ_Bκ^σ N^σ).                      (P39)
The last step uses (1+x²)^(σ/2)≤1+x^σ for 0<σ<1.
This proves exactly C_pre,b_pre in (S10).

The complete kernel bound (P23) gives
  ||Obs E_B+(q_B+[(V_N-F_N)·ν+])||Yplus
       ≤area(Σ+) QP ||V_N-F_N||∞.                      (P40)
Combining (P26),(P37),(P40), take
  a_app=min(a_s,a_e),
  C_app=C_s+area(Σ+)QP C_e.                            (P41)
This proves (S6) at the entire claimed observer norm. A mean constraint
is not part of this ordinary real actuator; the exact surface
mass identity in P5 is recorded nevertheless. There was no division
by q or by an optical scalar.

For the finite-order velocity cost, bandlimiting and Cauchy–Schwarz
give, for |β|=r,
  ||∂^βV_N||∞
    ≤(2π)^(-3/2)
      [4π(κN)^(2r+3)/(2r+3)]^1/2 ||F_N||2
    ≤C_Fm (2π)^(-3/2)[4π/(2r+3)]^1/2
                                 κ^(r+3/2)N^(r+5/2).
Leibniz with the fixed χ_B proves (S14) with the finite sum over
its derivatives through j. This estimate charges the actual ambient
extension and cutoff. Geometric nonlinear application still needs
the appropriate small C¹ and full-inverse conditions from P1.

## P9. Full two-wall spectral certificate and the logarithmic factor

All spectral operations are on the real Hilbert spaces H and X.
The bounded positive self-adjoint operator G=Bcal Bcal* has spectrum
in [0,1]. The elementary spectral measure identity gives
  ||A+*P_t x||H²=M²〈G P_t x,P_t x〉X
                         ≤M²t||x||X².
Taking the operator norm and adjoint yields
  ||P_t A+u||X≤M sqrt(t)||u||H.                         (P42)
This uses the full A+ and the fixed M; the fact that our particular
u_N has zero inner slot does not change the projector.
No compactness, singular-value asymptotic or finite spectral truncation
is needed.

Apply P_t to K+μ-A+u_N, restrict Yplus to X, use (S6),(P42),
and infimize over integers N≥1. This proves (S12), including t=0.
At t=0 let N→∞, giving P0K+μ=0.

Put L=log(1/t), keeping a_app and b_pre distinct from the physical a.
One explicit threshold is
  L0=max(1,64γ²,8(1+a_app+b_pre)).
For L≥L0, γlog L≤γsqrt(L)≤L/8, so
  x_L=(L/2-γlog L)/(a_app+b_pre)≥1.
Choose N=ceil(x_L^γ). Concavity of z↦z^(1/γ) gives
  x_L≤N^(1/γ)≤x_L+1,
  N≤(x_L+1)^γ≤[1+1/(2(a_app+b_pre))]^γ L^γ.
Thus
  exp(-a_app N^(1/γ))≤t^α L^p_log,
and
  sqrt(t) N exp(b_pre N^(1/γ))
   ≤exp(b_pre)[1+1/(2(a_app+b_pre))]^γ t^α L^p_log,     (P43)
where α and p_log have exactly the values in (S13).
One may take
  C_pow=C_app+M C_pre exp(b_pre)[1+1/(2(a_app+b_pre))]^γ.
This proves the precise power and logarithmic exponent (S13).
For α'<α, sup_L≥L0 exp(-(α-α')L)L^p_log is finite, with a
bound obtained by maximizing at L=p_log/(α-α').
For e^-L0≤t≤1 use ||P_tK+μ||≤QPm and t^α'≥e^-α'L0.
These give the claimed global C_α'.

The positive power is a consequence of the matching stretched
exponential approximation and preimage bounds. It says nothing about
a lower inverse price or about the constants' nonlinear affordability.
In particular M remains in C_pow even if the inner inverse is large.

## P10. Exact actual source and the signed physical discrepancy

The native positive-h root has Re Z_h=t_h² A_n and
Z_h=Re Z_h-ik F_h*F_h, b_h=4πF_h(-d), Z_hα_h=b_h.
Writing Fhat_h=F_h/t_h gives
  Z_h=t_h² Mhat_h, b_h=t_h bhat_h,
  t_hα_h=c_h=Mhat_h^-1 bhat_h.
Therefore the complete physical representation is exactly (S17).
It keeps the complementary field, all three moment columns and all
six real root equations. Native ac6 P§8 and affc P§6 supply these
identities at this same frozen member; no C0 transmission estimate
is differentiated.

For an optional direct trace form, on the sealed housing define
the complex physical aperture measures
  μ_h,j=t_h^-1 Tr_∂Cδ(w_h,j^phys)dS,
  ν_bg=Tr_∂Cδ(v_h^bg-U_Cδ)dS,
  Ξ_h=gδdS-ν_bg-Σ_j=1..3 c_h,j μ_h,j.                  (P44)
The exact outgoing equality on G_Cδ is
  W0-U_D*=E_Cδ Ξ_h.
This follows by subtracting the complete physical traces and using
complete exterior uniqueness. It retains aperture spreads and all
background pieces; there is no replacement by point masses in (P44).
The W0 continuation is exactly the original paid one. No continuation
of the new outer field into its material is used.

On the same exterior U_B0-U_Cδ=E_Cδgδ. Subtract the complete physical
representation and add/subtract H_n c_n to get
  R0=Obs(E_Cδgδ-H_n c_n)+E_phys=s²L+Q_src+E_phys.         (P45)
The model coefficients obey (A_n-ikG_n)c_n=b_n.
Subtract this from Mhat_h c_h=bhat_h:
  Mhat_h(c_h-c_n)=(bhat_h-b_n)+ik(Ghat_h-G_n)c_n,
which proves (S19) with every off-diagonal Gram entry and the original
linked load. All ordinary far fields are FF4/(4π) here.

By the definition of μ0^r,
  K0 μ0^r=-s²δ[Jd K0(y0)+rδ Obs E_B0q0].
Consequently
  s²L=K0μ0^r+s²A_gap.                                 (P46)
This is exact at the finite δ and finite rδ of the actual source.
Neither is replaced by the leading small-gap limit from native34.
Equations (P45),(P46) give the complete initial decomposition.

Native ac6's full moving outer inverse and shape derivative apply
throughout its already executed path. The actual physical normal
velocity is v_v, including ν0·ν_v, and hence
  dR_v/dv=-V_v, R_a=R0-∫_0^a V_v dv.                  (P47)
The derivative and integral are in Yplus; its full field and far-field
norms follow from the complete inverse and unchanged sphere observation,
as in native ac6 P§5. This identity does not differentiate h-transfer
moduli, does not hold an old q fixed, and introduces no retuning.

Pushforward of μ0^r gives
  K+[(Ψ_a)#μ0^r]=K_a^tr μ0^r,
  K+(a v_a dS_a)=a V_a.                               (P48)
Thus inserting (P45)–(P48) proves (S20).
For the continuous part, changing variables from dS0 to dS_a gives
density 1/(j_a^surf∘Ψ_a^-1); the atom simply moves with its unchanged
mass. This proves the precise area assertion in (S16).
A diffeomorphic pushforward preserves total variation, so the triangle
inequality gives (S22). Every term of Δ_a is an actual signed observed
field and not a chosen nonnegative error modulus.

Applying the already proved (S12) to μa^r and the norm-one projector
to the exact sum R_a=K+μa^r+Δ_a gives (S21). This is the entire
honest application to the current residual. The additional hypotheses
listed after (S22), if independently established at this same state,
combine by the triangle inequality; no such establishment is made here.

## P11. Scope and stress tests

A Dirac measure at a conormal zero has K+μ=0; the construction and
bounds still apply, with no q division. Measures supported at arbitrary
points, negative masses and diffuse real parts are all treated by
their exact Fourier moments. The zero measure uses zero control.

A constant or a zero Fourier source gives the corresponding exact
finite moments; the only remaining error is the paid ambient cutoff.
Changing torus coordinate branches does not change the modes.
The volume Jacobian J+W was used only in (P30); the surface J+ was
divided only in (P24); a pushed physical measure does not acquire
a second J+. These distinguish the three measure conventions.

If G has an exact kernel, P0 includes it and the argument still proves
P0K+μ=0. In contrast it gives only P0R_a=P0Δ_a. A nonzero latter
component would prevent a vanishing power bound for the full residual.
This is an operator-level limitation, not a claimed physical CB example.
Even if P0Δ_a=0, its low-spectrum rate is a separate question.

The γ>1 assumption is essential to this fixed compact Gevrey cutoff
recipe. It is not claimed at γ=1. The source wall is this actual
analytic polynomial embedding, not an arbitrary C∞ member of the
eligible class. A future wall needs new paid positive-width data.
The physical n,h,δ,f_H,a and the smoothing τ_E,χ_E never depend on N,t.

The theorem supplies real linear tangent approximants. It does not
select a finite geometrically admissible nonlinear update or a renewed
input class. All current ordinary-phase, optical and signed-Δ
obligations stay distinct. The original exact connected-boundary
equal-FF4 endpoint remains open.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Result — fixed actual actuator power mechanism

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED.
One whole worker S/P is complete at the full assigned scope. No native
gate or mathematical acceptance is claimed.

For the actual analytic first-H outer wall and the unchanged real
ambient smoother, the candidate constructs real controls with
  error ≤ C_app m exp(-a_app N^(1/γ)),
  input norm ≤ C_pre m N exp(b_pre N^(1/γ)).
It consequently gives the precise full-two-wall-normalized certificate
  ||P_tK+μ||X ≤ C m t^[a_app/(2(a_app+b_pre))]
                  [log(1/t)]^[γ a_app/(a_app+b_pre)].
This is a power certificate for a real measure-generated source.
The complete physical residual still satisfies the exact
  ||P_tR_a||X ≤ ||μa^r||TV Ω(t)+||P_tΔ_a||X.

The proof reconstructs the source-variable factorial recursion on
the actual B+ from its analytic geometry and complete inverse.
All physical H²/FF4 observation loads, nonzero entrance norm,
tangential and normal coefficient derivatives are retained.
Signed surface Fourier moments cancel physical area exactly once.
A fixed Gevrey collar extension costs mN in ambient L², and a
uniform nonstationary-phase estimate controls ambient bandlimiting.
Every extension and actuator width is fixed before N,t.
Only the positive area density is divided, never the conormal.

The preimage is genuine real L², with zero inner slot and the correct
outer sign. The projector and normalization remain those of the full
two-wall map. The actual ambient velocities have explicit fixed-order
polynomial Cj bounds, but no nonlinear application budget is inferred.

The exact signed Δ_a includes finite gap, grid/passive error, full
physical background, all three coefficients and all Gram/load/root
terms, transported kernel and integrated motion remainder.
The old leading coefficient r_* does not replace rδ.
The source measure is specified from the actual frozen source and
executed path, not fitted by an inverse.

The requested complete mechanism was not reduced to the old
logarithmic positive-mollifier estimate. No substantive failure was
found in this author's full direct proof and self-audit; independent
whole review remains necessary. Numerical constants have not been
evaluated. This is not a demonstrated affordable nonlinear correction.

Route worth continuing: YES for independent whole review of this
one fixed-state proposition and for the separate signed-Δ payment.
The next physical arrow is a residual-relative low-spectrum estimate
for the exact Δ_a, together with a separately paid mass/residual ratio
on the same frozen state. No need to repeat the already written
measure-to-actuator construction or the prior conditional phase inverse.

No actual future smooth-wall Gevrey width, renewed controller,
source-current inverse, outer conormal zero or exact CB endpoint
has been established. Prior phase packets are preserved.


<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_COST_LEDGER.md -->
# Parameter, cost and quantifier ledger

execution_backend: PHAROS. All new conclusions are AUTHOR_UNVERIFIED.

| Order / object | Fixed definition and payment | Dependence and scope |
|---|---|---|
| Original physics | k,d, unit p, complete CB walls, entire FF4 | Unchanged |
| Actual member | Native ac6 D*,B+=B_af, δ,n,h, roots, rows/routes,f_H,a | Already executed; no reselection |
| Norms | Master annulus50–52/k and larger annulus46–54/k; full H² FF4 | Never shrunk or reweighted |
| Actuator | γ>1,τ_D,τ_B,χ_D,χ_B; χ=1 near corresponding full wall | Fixed before μ,N,t |
| Full weak inverses | K_D*,K_ext at sphere45/k with all DtN harmonics | May be large; no complement substitution |
| Full normalization | Original valid M≥max(1,||A+||) | Includes both walls; constant in spectral bound |
| Fourier geometry | Coefficients of actual Y+, S, D=S·S | No conormal or phase chart used |
| Area strip | j*>0; r_c≤j*²/[2(1+C_D,1)] | Positive analytic branch for J and J^-1 |
| Real tube | w within actual reach, χ_B plateau and support margin | Chosen once, independent of N,t |
| Coordinate inverses | L,H,R_c; r_z≤min(R_c/2,[4L(1+H)]^-1), r_x=r_z/(4L) | Finite holomorphic local inverses, positive margins |
| Finite geometry pairs | Y,J^-1,ν,F,DF^-1 and flattening coefficients | Cauchy + explicit Gevrey calculus |
| PDE radius | R0≤λ0/[1000(1+E1+E_b+E_c)], R=R0/2 | Fixed actual source charts |
| Finite estimate | C_D=10^6(1+λ0^-1)(1+Λ0+E_b+E_c)(1+Cχ)² | No derivative-order dependence |
| Entrance | C_st=1+C_D(1+R^-1+R^-2); E≤C_st C_pull K_ext||ell|| | Nonzero even at zero local forcing |
| Tangential recursion | C5,λ,M_rec of P3 | M_rec linear in E; all lower coefficient commutators |
| Normal recursion | H_N,A_N,B,ϑ,D0 | All normal coefficient derivatives retained |
| Scalar conormal | sqrt(a33)∂_r u | No physical-area factor |
| Observer loads | Original plane, separated Φ_k and entire indexed planes | Finite V* bounds through observer order2 |
| Kernel pairs | Q,P,B_q,B_P from P19–P23 | Can carry K_ext² in QP |
| Source μ | Arbitrary finite REAL measure on actual Σ+; m=TV | Constants independent of μ |
| Surface cutoff N | Integer N≥1 in exact signed Fourier reproduction | Only an approximation parameter |
| Area division | f_N=R_N/J+; dS=J+du | Cancels exactly once; never divide by q |
| Gevrey cutoff | β=1/(γ-1), b(t), transition θ, ρ with fixed w/4 transitions | Positive denominator exp(-2^β) retained |
| Chart partition | Fixed finite boxes, Θ≥1 on support neighborhood | Transition widths and count in every amplitude pair |
| Extension L² | C_F mN; C_F=3/(2π)sqrt(W*/j*)||ρ||2 | Actual volume J+W, unit ν, torus Parseval |
| Ambient cutoff ratio | κ≥max(1,2√2 max||D_xu||) | Fixed before N |
| Nonstationary pair | V=∇φ/|∇φ|², |∇φ|≥1/2 | Uniform in all ℓ,N,ξ in tail region |
| Repeated IBP | B_*≥2max(1,B_b,B_V), D_ibp≥12(1+A_V)(B_*+B_V) | Full derivative induction P33 |
| Surface decay | c_s=log2/[2(2B_K)^(1/γ)], a_s=c_s/2 | Full vector-valued Fourier tail |
| Ambient decay | c_e=log2/[2(2D_ibp)^(1/γ)], a_e=c_eκ^(1/γ)/4 | Pays N² mode count and 3D radial integration |
| Error constants | a_app=min(a_s,a_e), C_app=C_s+areaΣ+ QP C_e | Includes every physical area and load |
| Preimage | u_N=(0,-exp(τ_B〈D〉^(1/γ))Π_κN F_N) | Real L², correct physical outer sign |
| Preimage price | C_pre=e^τ_B C_F, b_pre=τ_Bκ^(1/γ) | Fixed smoother and Fourier support |
| Actual velocity Cj | C_j mN^(j+5/2) from bandlimit, L² and χ derivatives | A tangent estimate; no unit-step eligibility |
| Spectral balance | N=ceil(((L/2-γlog L)/(a_app+b_pre))^γ) | L=log1/t; no geometric parameter changes |
| Threshold | L≥max(1,64γ²,8(1+a_app+b_pre)) | Integer rounding explicitly paid |
| Source exponent | α=a_app/[2(a_app+b_pre)] | Positive, not asserted optimal |
| Log exponent | γa_app/(a_app+b_pre) | Retained; not discarded as a constant |
| Exact physical source | μ0^r=-s²δ(Jdδ_y0+rδdS0); μa^r=pushforward−a v_a dS_a | Finite actual rδ, correct normal transport |
| Exact remainder | s²A_gap+Q_src+E_phys+(K0-Ka^tr)μ0^r+aVa−∫V | Signed fields, not positive floors |
| Actual source ratio | m_a/e_a≤M1 | Separate actual payment, not implied by source power |
| Actual remainder rate | ||P_tΔ_a||≤CΔ e_a t^β+C0e_a² if proved | Separate currently unpaid physical estimate |
| Nonlinear/reentry | Full Taylor/geometry budgets, next actual regularity | Not concluded |

Quantifiers: first freeze the physical member, actuator and full M;
next fix every geometric, PDE, cutoff, coordinate and tail constant;
then for every finite real μ and every integer N construct u_N;
finally choose N(t) in a proof of the spectral upper bound.
There is no inverse-defined target norm or success-defined class.
Different μ or t never selects a different physical n,h,δ,f_H,a,τ,χ,w.
The source mass comparison and the signed Δ estimate are not folded
into C_app or a_app. All constants are finite symbolic recipes, not
certified numerical values or an affordability test.


<!-- END PARAMETER_COST_LEDGER.md -->

<!-- BEGIN SOURCE_LEDGER.md -->
# Exact source and actual-reading ledger

execution_backend: PHAROS. Documentary provenance, not verification.
TASK.md was read first and reread after drafting; it remained R5.
The current no-gate/no-private-memory/no-successor assignment controls
over the general worker promotion/continuation defaults.

## Controlling sources actually read

- PROBLEM.md: entire original physical problem and current direction.
- expert_guidance/GUIDANCE.md: current controlling opening, and the
  displayed native R18 acceptance/source-scope paragraphs. Historical
  material beyond displayed scope is not claimed reviewed.
- OPERATOR.md: lines1–80, current account/same-Goal and activation scope.
- PARALLEL24_COMMON.md and INTERFACE.md: entire texts, including the
  current exclusive gate reservation, complete master norms and full
  two-wall map. Historical “first H open” wording does not undo ac6.
- Pinned PHAROS_LONG_TERM_TASK.md: full text, with the final §§8–9
  restored in a separate bounded read after an oversized combined
  display. SOURCE_INDEX.md was inspected at its opening and relevant
  native/source entries; its whole historical inventory is not claimed
  read. READING_LEDGER.json was read fully in a separate final display.
- Entire GEVREY_EXPONENTIAL_ADVICE.md, all29 numbered formulas and
  limitations. Its first combined output was truncated; a separate
  untruncated whole-file read supplied the substantive reading.
- Entire sub69 GEVREY_EXPONENTIAL_READBACK/READ_SCOPE.md and both its
  SOURCES.sha256 and DELIVERABLES.sha256. The manifest entries identify
  earlier source scopes; their names do not confer fresh proof reading.
- Entire THREE_RETURNS_SYNTHESIS_1311.md and its entire directly linked
  THREE_RETURNS_SYNTHESIS_1311_SOURCES/READ_LEDGER.md.
  The other two reports summarized there were not separately reviewed.
- Entire ACTUAL_NEAR_ANNIHILATOR_PRICE_ADVICE.md, including its attached
  ledger. Used for the unchanged real actuator/full-M definitions only;
  its proposed full-residual certificate and controller are not premises.
- sub69's saved priceR2.evidence.md lines1–190: full actual member,
  complete source representation, real measure, physical-area transport,
  exact finite rδ and signed discrepancy formulas. This is AUTHOR
  awareness, not a predecessor. P10 reconstructs the identities from
  the native physical representation. The rest of that proof was not
  freshly read, and its mass/residual comparison is not promoted.

## Fresh native retrieval and carrying reading

All six complete structured fact_get objects, with proofs requested,
are saved under native/. Retrieval alone is not claimed proof reading.

| Native fact | Fresh substantive reading and use |
|---|---|
| aa9b6ba2ea9d515f (R18) | Entire statement; complete P.1–P.4, P.6, and the Gevrey cutoff/partition passage in P.9, with its surrounding opening. Complete local coefficient calculus, finite estimate, tangential/normal factorial recurrence, nonzero entrance, physical conormal and full source/FF4 mechanism read. The remaining carrier/DtN/geometry proof was only navigated by headings and is not used. |
| ac6edaca56e3ddfa | Entire statement; P§5.2–5.3 complete inverse/derivative/observer proof and P§8.2 full original same-root source/selection passage. Polynomial profile and output formulas inspected at their exact locations. Other parts of its proof are not claimed freshly audited. |
| 9c6765dbbdd8695f | Part I embedded statement/context and complete P.I §§0–2; complete P.II.1–II.2. Full outgoing inverse, physical shape derivative, Green transpose/Poisson sign, FF4 kernel, finite coefficient perturbation and boundary regularity. Later rank, genericity and source bibliography arguments are not used. |
| 34fbf721b9d4334b | Proof §2 complete moving Green-load, physical scalar/area and full Yplus/FF4 mechanism read. Its initial leading-source scope was checked; its theorem is not asserted for the frozen output. Other proof sections not freshly reviewed. |
| affc6ad13adab66d | Fixed physical/source definitions in statement lines18–142 and complete proof §6 (same roots, full lifts, complementary field, original load and Gram). The rest of the finite descent proof is not freshly reviewed. |
| edce6d1507222d53 | Complete object retrieved for provenance; no fresh whole-proof reading claimed. Its relevant one-obstacle conventions and mechanisms are carried through the complete native9c portions actually read. No independent new use of its later pair conclusions. |

The published R18 verification record 4c7a92745567d845 was found by a
verification-kind memory search; it reports correct and fact_id
aa9b6ba2ea9d515f. Its printed old AUTHOR header is historical.
Other returned verification summaries concerned different continuation
facts and are not verdicts on this packet. No verifier log was scanned.

Fresh fact_search queries located the relevant native facts and no
matching already-established whole approximation statement among the
returned hits. This is a graph-scope check, not a global novelty claim.

## Memory, methods and exclusions

Global memory ecd2d4a7b1deb110 was fetched fully for current direction.
Other initial search results were read as summaries, including the
prior phase and live source scopes. Own public R4 source ledger and
round report were read for provenance and the explicit no-private-memory
rule; old S/P and all private local_memory remained untouched.
Initial broad fact_search output was oversized; its unseen/truncated
parts are not credited as reading.

The query-memory, obtain-immediate-conclusions and direct-proving skills
were read at their developer-supplied explicit paths and applied to this
one whole argument. Their default fragment promotion/logging practices
are superseded here by the current whole-packet/no-gate contract.
All new steps stay internal to S/P. No new external paper or theorem
is invoked; the printed factorial and Fourier arguments are given
internally, anchored to the read native proofs. Earlier helpers'
Murthy/Runge/Gevrey paper reading is not inherited. No external_refs
entry or new literature verification is asserted.

File creation, JSON parsing, byte comparison, line counts, SHA-256
and source navigation are documentary operations. No mathematical
machine computation, private memory, credential/configuration read,
new actor, Goal call, native gate, external publication, changed
physical state or automatic successor occurred. Old phase packets
and every original advice/native source are preserved.

The whole GM readback and source/packet checksums are separate
documentary integrity records. They do not verify the mathematics.


<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Whole author self-audit

AUTHOR_RESEARCH_UNVERIFIED. This is not an independent mathematical verdict.

The full requested exponential construction and exact power/log factor
are retained in S6/S12/S13. No fallback to the previous logarithmic
positive-mollifier construction occurred.

Checks performed against the carrying native proofs and the entire
new S/P:

- The actual ac6 output embedding is finite trigonometric and analytic;
  a smooth cutoff in its earlier ambient map does not alter its wall.
- Positive area, collar reach, existing χ plateau and all local inverse
  margins are fixed on this actual wall.
- Full physical q and Poisson kernels are constructed from the entire
  outgoing inverse and original/observer sphere loads.
- Native R18 local recursion is reconstructed; its nonlinear q-zero
  theorem is not transplanted to B+. The entrance E is retained.
- Every lower coefficient commutator and every normal derivative appears
  in the recursion. Component sums avoid the recorded old norm error.
- The entrance constant was sharpened during drafting to the explicit
  C_st=1+C_D(1+R^-1+R^-2) by applying the displayed local estimate
  at r=h=R=R0/2. No unknown all-order field norm is an input.
- Observer derivatives commute with the fixed complete inverse;
  annulus integration and complete covariant FF4 H² are included.
- Scalar conormal, physical surface measure, tube volume Jacobian and
  pushforward measure have distinct formulas.
- μ real gives Fourier conjugate symmetry, so every approximant and
  L² preimage is real. Opposite modes are kept.
- Only J+ is inverted, not q or an optical divisor.
- The fixed compact Gevrey cutoff has an explicit positive transition
  denominator, and the ambient chart partition has a positive sum.
- The ambient tail proof has a uniform nonstationary vector-field
  pair and a complete derivative/IBP induction. Its constants do not
  depend on the surface mode or spectral cutoff.
- Two-dimensional mode counting and three-dimensional Fourier radial
  integration are paid with strict exponential margins.
- The L² extension price is mN by physical volume and Parseval.
- The positive inverse Fourier multiplier acts only on a compact
  frequency ball, so the displayed input exists in real L².
- The outer-slot minus sign produces +K approximation in the true
  residual derivative.
- The original full two-wall M and projector are retained despite zero
  inner slot of the constructed control.
- The integer rounding yields precisely the advertised power and
  logarithmic exponent; the rest of 0<t≤1 is handled separately.
- Every native Schur/Gram/load coefficient and the complementary field
  survive the exact residual identity. No C0 transfer was differentiated.
- Source mass/residual and signed-Δ spectral bounds are separate
  physical obligations; no full residual certificate is asserted.
- Fixed-order actual velocity costs are provided without asserting
  nonlinear eligibility, next-state regularity or convergence.

Consistency tests: zero measure, conormal-zero atom, arbitrary signed
atom, chart branch change, Fourier constant mode, exact spectral kernel,
and possible residual kernel component P0Δ all preserve the stated
scope. The last is a limitation, not an actual CB counterexample.

During documentary notation cleanup, a broad textual replacement
temporarily changed one superscript “phys” to “σhys”. The subsequent
search caught it and the final proof restores “phys”. Physical a,
the incident p, the inner D*, and approximation constants now have
distinct symbols. One attempted multi-hunk patch failed before changing
the file and was reapplied with ordered hunks. Neither event is a
mathematical computation or a change to a frozen source.

No native verifier was called. Independent whole review, and any later
main-authorized whole gate, remain outstanding.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "worker": "closurephase",
  "round": "R5",
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "native_gate_authorized": false,
  "native_gate_called": false,
  "new_fact_id": null,
  "scope": "One complete fixed-actual-actuator real-measure approximation and full two-wall spectral power certificate",
  "native_inputs": [
    "ac6edaca56e3ddfa",
    "aa9b6ba2ea9d515f",
    "9c6765dbbdd8695f",
    "affc6ad13adab66d",
    "34fbf721b9d4334b"
  ],
  "transitive_conventions": "edce6d1507222d53 via read native9c proof",
  "new_author_results": [
    "Complete actual B+ source-kernel factorial and observer recipe",
    "Real signed surface Fourier reproduction plus fixed Gevrey ambient extension",
    "Genuine unchanged-actuator real L2 preimages with mN stretched-exponential cost",
    "Exact full-M spectral power and logarithmic exponent",
    "Exact signed source residual decomposition retained internally"
  ],
  "unchanged": [
    "physical k,d,p,D*,B+,delta,n,h,f_H,a,rows,routes,six roots",
    "actuator gamma,tau_D,tau_B,chi_D,chi_B and full M",
    "master X/Yplus",
    "old phase packets and all native/advice sources"
  ],
  "unpaid": [
    "independent same-state mass/residual comparison",
    "low-spectrum control of exact signed Delta_a",
    "nonlinear affordability and next-state regularity/renewal",
    "original exact distinct equal-FF4 CB endpoint"
  ],
  "computation": "none; only documentary file/JSON/hash operations",
  "route_worth_continuing": "yes",
  "next_step": "Independent whole review of this exact packet; retain separate actual signed-Delta and source-ratio payments.",
  "automatic_successor": false,
  "private_memory_access": false,
  "goal_calls": false,
  "new_actors": false,
  "plan_gm": "d578445ff0233f11"
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  ac6["Native ac6: frozen actual first output"] --> whole
  r18["Native aa9b: read local factorial mechanism"] --> whole
  n9c["Native 9c: full inverse, derivative, Poisson and FF4"] --> whole
  affc["Native affc: full same-root source"] --> whole
  n34["Native 34: source-observer load mechanism"] --> whole
  advice["Advice: method and provenance only"] -.-> whole
  whole["AUTHOR R5: entire S/P internal proof"] --> measure["K+mu spectral power certificate"]
  whole --> exact["Exact R=K+mu_real+Delta"]
  measure --> conditional["Full residual estimate needs separate inputs"]
  exact --> conditional
  ratio["UNPAID HERE: same-state m/e"] --> conditional
  delta["UNPAID: projected signed Delta"] --> conditional
  conditional -.-> future["Nonlinear renewal and exact CB endpoint remain open"]


<!-- END DEPENDENCY_GRAPH.mmd -->
