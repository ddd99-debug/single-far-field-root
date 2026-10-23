# Signed R7 endpoint: an angular-tail obstruction and a prequalified ordinary receiver

execution_backend: PHAROS. Worker closurephase, round R8.
AUTHOR_RESEARCH_UNVERIFIED / CHECKPOINT. No native gate.
This is one proposed whole result. It is not an accepted fact.

## Original physical data and conventions

Fix k>0 and d in S² before selecting either body. The only incident
field is p(x)=exp(ik d·x), with coefficient one. A legal CB material is
a nonempty bounded path-connected open subset of R³ with connected
compact embedded one-sided C∞ complete boundary and connected own
exterior. Its complete sound-soft field U_E=p+s_E solves Helmholtz
on G_E=R³\closure(E), vanishes on the entire wall, and has outgoing
s_E. Material normals point into the fluid. For outgoing w use
w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2), on all of S².

The fixed real Hilbert observer is
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C).
Y+ uses 46/k<|x|<54/k and the same complete FF4 term.
The volume H² norm counts each Cartesian multiindex through order two
once; the sphere norm uses value, covariant gradient and Hessian with
ordinary area. Obs denotes the complete field/FF4 observation.
The real pairing is the real part of the complex pairing conjugate-linear
in its first argument. All wall integrals and wall Sobolev norms use
physical area. C^j is the maximum of the physical covariant derivative
suprema through order j. No angular mode is discarded from a physical field.

Take e3=d, R=32/k, r=8/k and
B0={(sqrt(x1²+x2²)-R)²+x3²<r²}, Σ0=∂B0,
Y0(θ,φ)=((R+r cosθ)cosφ,(R+r cosθ)sinφ,r sinθ),
J0(θ)=r(R+r cosθ), q0=∂ν0 U_B0.
E0 is the complete outgoing Dirichlet solver, P0,y its kernel per
unit physical area, Λ0 its material-normal DtN map, and
A0u=Obs E0(q0 u), for a real wall profile u.

Use the point θ* of fact_id 34fbf721b9d4334b. Put
θb=θ*+π, y=Y0(θb,π), J=J0(θb), Q=E0q0,
gQ=||Q^∞||L²², where w^∞=F_w/(4π), and
r*=J/(k gQ){Im(conjugate(q0(y))(Λ0q0)(y))
           -2k Re[q0(y)<Q^∞,P0,y^∞>]}.
Thus r* is real, q0(y)≠0, and the full leading observation is
Z0=-J q0(y)Obs P0,y-r*Obs Q.
Set x0=||Z0||X>0, p0=||F_Z0||L²>0 and ξ0=p0/128.

Fix ONE real finite Fourier polynomial f on Σ0 with
||A0 f-Z0||Y+≤ξ0. In particular the R6 polynomial, including its
priced odd added mode, is allowed. This theorem does not change that f.
Let M be an integer bounding its azimuthal degree, Vf0=A0 f, and
vf=||Vf0||X>0. The finite Fourier degree refers to φ about the axis d,
not to a truncation of observed scattering data.

Let Π_M be the L²(S²) orthogonal projection onto azimuthal frequencies
|m|≤M about d. Define
Z1=Z0-Vf0, x1=||Z1||X, p1=||F_Z1||L²,
Htail=(I-Π_M)F_Z0, χ=||Htail||L².
The proposition proves χ>0 and hence 0<χ≤p1≤x1≤ξ0.
Set ζ=χ/1024, a NEW accuracy scale fixed before any microscopic choice.

## The actual source and the exact endpoint identity

For an initial gap δ>0 let Cδ have minor radius r-δ, Γδ=∂Cδ,
Yδ=Y0-δν0 and Jδ(θ)=(r-δ)(R+(r-δ)cosθ).
Use the original continued field W0 and gδ=W0|Γδ.
Write Eδ,Pδ for the complete housing solver and physical-area kernel,
c0=(1,i,0)^T, fδ=(Re gδ,Im gδ,cosφ),
Hδ0=Eδ fδ, Fδ0=(Hδ0)^∞, Eδ0=||Fδ0c0||L²², and
Dδ=Jδ(θb)Pδ,Yδ(θb,π) fδ(θb,π)^T.
For any three-column map H put
b(H)=4πH^∞(-d), G(H)=(H^∞)*H^∞,
ρ(H)=-Im(c0*b(H))/(k||H^∞c0||L²²).
Define
rδ={-Im(c0*b(Dδ))-2k Re<Fδ0c0,Dδ^∞c0>}/(k Eδ0),
Lδ=Dδc0+rδEδgδ, Wδ=δ^-1 Obs Lδ.
Native34 supplies ||Wδ-Z0||Y+≤C_L δ on its stated initial interval.

At one finite even grid n let s=2π/n and t=s²δ. Use exactly the initial
source parameter of native affc6ad13adab66d: its shifted positive grid,
real row perturbation, removed far row, fixed passive feedback row,
all n² channels, routes, full three-column H_n, ρ_n and real symmetric
A_n. The initial coefficient c_n=ρ_n c0 solves
(A_n-ikG_n)c_n=b_n in ALL THREE rows, where G_n=G(H_n), b_n=b(H_n).

The native cavity is the ball K0 centered at (32/k)e1 of radius z1/k,
where z1 is the first positive zero of the spherical Bessel function j1.
Its complete k² Dirichlet kernel consists of the three real L²-normalized
degree-one modes φ_j. The lifts w_h have their corresponding unit cavity
moments; v_h has all three moments zero. Their full complement retains
every other mode, channel, receiver and rounded mouth. The six protected
real quadratic cavity controls set the six independent real entries of
the symmetric full Schur matrix Z_h.

At one positive h let τ_h=h³exp(-μ_ch/h), where μ_ch² is the first
unit-disk Dirichlet eigenvalue. The literal channel radii are
ell_p h(1+hβ_p)/k with the native h²/(100k) rounding.
At the SAME six real roots Re Z_h=τ_h²A_n retain the complete lifts
w_h, background v_h and exact physical solution
U_Dh=v_h+Hhat_h c_h,
Hhat_h=w_h/τ_h, Ghat_h=(Hhat_h^∞)*Hhat_h^∞,
bhat_h=4πHhat_h^∞(-d), c_h=(A_n-ikGhat_h)^-1bhat_h.
The actual third coefficient is not set to zero.

Use a fixed complete outer collar map Ψ_b with boundary value
y↦y+b(y)ν0(y), supported inside41/k. Put B[b]=Ψ_b(B0).
For u=f or g below define its CURRENT normal profile and response by
u_b(Ψ_b y)=u(y)ν0(y)·ν_b(Ψ_b y),
V^u[b]=Obs E_B[b](q_B[b] u_b).
Write B_a=B[af], R_a=Obs(U_Ba-U_Dh) and Vf(a)=V^f[af].
The actual first-prefix amplitude is a=(R_0,Vf0)_R/(4vf²).

For every member for which these objects and the paid outer interval exist,
the following identity is exact, including signs:
R_t=t Z1+t(Wδ-Z0)+ε_src-ε_phys+N_f(t),                 (E1)
ε_phys=Obs[(v_h-U_Cδ)+(Hhat_h-H_n)c_n+Hhat_h(c_h-c_n)],
c_h-c_n=(A_n-ikGhat_h)^-1[(bhat_h-b_n)+ik(Ghat_h-G_n)c_n],
N_f(t)=-∫_0^t[Vf(u)-Vf0]du.
Here ε_src=Obs(U_B0-U_Cδ-H_n c_n)-s²Obs Lδ is the COMPLETE
signed finite-source remainder. P gives its quadrature, shifted-row,
feedback and passive formula, rather than assigning it a free sign.

Let C_src(δ) be the native fixed-gap source bound and E_nat+(h) the
complete native same-root transfer modulus, printed in P. Then
||R_t/t-Z1||Y+≤
C_Lδ+C_src(δ)s/δ+E_nat+(h)/t+M_f t =: E_end.           (E2)
M_f is the complete outer quadratic remainder constant.
This is a bound on the actual signed identity (E1).

For the previously selected R7 witness, its old absolute estimates alone
do NOT check E_end≤ζ. Neither positivity of R_t, its next angle, nor
an inherited optical divisor is asserted for that older witness.
If that actual R_t were zero, an exact legal distinct pair would require
the full legal-geometry and exact-zero proof and its independent acceptance;
it is not a consequence of an upper bound. If R_t≠0, its own norm is
the denominator for every next-use comparison.

## One explicit NEW initial strengthening and its conclusions

Before δ,n,h, fix a second real analytic profile
g=-J b_(σ,heat)-r*-f,                                 (E3)
where b_(σ,heat) is a physical-mass-one localized bump subsequently
smoothed by angular heat convolution. Choose its two positive scales
as in P so that
||A0g-Z1||Y+≤ζ.
Heat convolution need not preserve physical mass; its entire error is
charged. The SAME g has finite bounds G_j at every fixed j,
G_j≤F_j+|r*|+J A_j B_j Jmin^-1 σ^(-j-2),
where F_j=||f||Cj and the metric/bump constants are defined in P.
No new profile is chosen at the endpoint.

Choose the complete two-profile outer constants before δ,n,h.
Next choose δ with C_Lδ≤ζ/4; choose one finite even n satisfying
C_src(δ)s/δ≤ζ/4, M_f t≤ζ/4,
||V^g[tf]-A0g||Y+≤ζ, and the explicit geometry/class/tail tests
(P12) below; freeze the complete source design. Choose ONE positive h
with E_nat+(h)≤ζt/4 and all original source, six-root, Gram and actual
q-chart tests. This is an initial intersection, not a refinement of an
already frozen physical witness. The proof shows the intersection is
nonempty, with no h-dependent constant feeding back into n.

At THIS jointly selected same n,h pair, after the unchanged physical
path B_a→B_t at fixed D_h and fixed six roots:
1. R_t is positive in norm and
   (x1-ζ)t≤e_t:=||R_t||X≤(x1+ζ)t,
   ||R_t||Y+/e_t≤2(||Z1||Y++ζ)/x1.
2. With Vg(t)=V^g[tf], the actual next-response angle is ≥9/10,
   Re<F_Rt,F_Vg(t)>L²≥t p1²/2, and
   ||R_t-tVg(t)||X≤e_t/64.                            (E4)
   The real outer control u_B=-t g_(tf), with inner and phase slots zero,
   therefore has raw quarter-error price at most
   ||u_B||Cj/e_t≤2 C_g,j/x1
   and ||u_B||H4/e_t≤2 C_g,4H/x1.                     (E5)
   C_g,j and C_g,4H are forward transport bounds for this same g.
3. Let T_t be the complete current Dirichlet-data-to-FF4 map,
   γ=k/(16π²), C_g,area=2||g||L²(Σ0), and
   b_t=2γ Re(q_Bt conjugate(T_t*F_Rt)), with physical-area adjoint.
   Then
   ||b_t/e_t||L²(∂B_t)≥γ p1²/(2x1 C_g,area)>0.        (E6)
   The exact real optical payer
   u_B,opt=-||F_Rt||L²² g_(tf)/(2 Re<F_Rt,F_Vg(t)>)
   has normalized Cj price ≤(2x1/p1²)C_g,j.
   It is a linear slot, not a separately executed preparation.
   The corresponding exactly optical-compatible target has
   ||Z_comp||Y+/e_t≤
   2(||Z1||Y++ζ)/x1+(2x1/p1²) C_Vg,+.                 (E7)
4. The original single profile does not span this actual remainder.
   There is an explicit real functional Λ_t on the FULL X,
   ||Λ_t||=1, Λ_t(Vf(t))=0, such that
   Λ_t(R_t)≥χt/4. Consequently
   inf_(c∈R)||R_t-cVf(t)||X/e_t≥χ/(8x1)>0.            (E8)
   This excludes sufficiently accurate linear corrections restricted to
   the ONE old direction. The bound can be much less than 1/4.
   It excludes neither full ordinary controls nor their nonlinear paths.
   The projector Π_M is used only to construct this mathematical test.

## Independent ordinary-input class occupied at the actual endpoint

Here is the precise next-input statement. Let rB,K_B,H_B,Q_B be the
complete outer C6 ball, weak inverse, pulled H4 field and C1 conormal
bounds constructed in P on ||b||C6≤rB. Put
v_-=x1/2, v_+=2x1, μ=1/2, τ=1/4, G_j^+=max(1,G_j).
Let M_g and L_gg be the complete quadratic and response-Lipschitz
constants along g, and C*=max(1,M_g,L_gg). After δ but before n,h set
e*=min(1,v_-²/(64τC*),rB v_-/(64G_6^+),
                    δ v_-/(64G_0^+)).

After the INITIAL h is fixed, declare D*=D_h, a cap K_D on its full
pulled inverse, positive reach r_D and marked fluid-core clearance c_D,
strict pulled H4/C1 caps, a C6 ambient/inverse cap, and the actual
q_D zero-chart margins printed in P. These declarations impose no
further restriction on e*,n,h.

Consider independent smooth ambient images of D* and B0, supported
inside44/k, with all fixed seminorms finite. Define C_next by these five
tests, before executing the prefix:
(i) B=B[b], ||b||C6<rB/4, outer inverse≤K_B and pulled field/conormal
    bounds≤H_B,Q_B.
(ii) D passes the just-declared full inverse, reach, core-clearance,
     ambient C6, complete-field and actual-q-chart tests with strict slack.
(iii) Both materials, boundaries and own exteriors satisfy all original
      CB conditions; gap=dist(∂B,closure D)>3δ/4; geometry is inside44/k.
(iv) For ACTUAL R=Obs(U_B-U_D) and V=V^g[b],
     0<e=||R||X<e*, v_-<||V||X<v_+, (R,V)_R/(e||V||X)>μ.
(v) ||b||C6+2eG_6^+/v_-<rB/2,
    gap-2eG_0^+/v_->δ/2,
    M_g τe/v_-²<1/16 and L_gg τe/v_-²<1/16.

The ACTUAL endpoint (D_h,B_t) satisfies ALL five tests. This is not
a class defined as successful outputs or as a finite source curve.
Its control space includes arbitrary real smooth velocities on both
complete walls; the rule below chooses a particular outer velocity.

For any input in C_next the predeclared ordinary rule
a_g=τ(R,V)_R/||V||X², D_λ=D, B_λ=B[b+λa_g g]
is well defined, has all finite costs in P, and obeys
max_(0≤λ≤1)||R_λ||X=e,
47e/64≤||R_1||X≤sqrt(15/16)e.
This only specifies what the qualified next call can do. No additional
call is executed here, and return of its output to C_next is not claimed.
The existing prefix and B_a→B_t path have no residual increase on that
last segment, endpoint≤e_a/16, and complete cumulative outer costs C_j t.
All inner source, channel, root and field variations on those paths are
zero, with their full inverse retained. From the occupied endpoint a
separately priced small full-inner motion is locally available; this
does not supply a global migration corridor.

The new conclusion is an occupied NEXT INPUT based on the actual
signed remainder, with a source-specific obstruction to reusing the
old one-dimensional response and a preselected alternative. It is
not a trajectory, a uniform infinite renewal price, an exact pair,
or a statement about the unrelated frozen ac6/R39 endpoint.
