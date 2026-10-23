# Actual-source annihilator bound on the qualified seed and its first outer path

execution_backend: PHAROS. Worker closureadjoint, continuation round 2.
Status: AUTHOR_RESEARCH / UNVERIFIED. One complete candidate, with internal
supporting arguments in P.md. No fact_submit is authorized or performed.
The native first-H fact is ac6edaca56e3ddfa. Nothing here upgrades its first
reuse to an invariant iteration or an exact original counterexample.

## Fixed objects, complete controls and duals

Fix k>0 and d in S² before geometry, and p(x)=exp(ik d·x) with coefficient
one. Legal CB materials are nonempty, bounded and path connected, with
complete connected compact embedded one-sided C∞ boundary and connected
own exterior. Every material normal points into its own fluid. Physical
area is used in all wall integrals. For an outgoing field w use FF4,
w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2), and w∞=F_w/(4π).

Let e3=d, R0=32/k, a0=8/k and let B be the actual outer solid torus
{(sqrt(x1²+x2²)-R0)²+x3²<a0²}. Set Σ=∂B, ν=ν_B, q=∂ν U_B, and
Y0(θ,φ)=((R0+a0 cosθ)cosφ,(R0+a0 cosθ)sinφ,a0 sinθ),
J0(θ)=a0(R0+a0 cosθ). The native be009316fe50f7a8 continuation of U_B
through its complete wall is denoted W. For a sufficiently small INITIAL
gap δ>0, Cδ is the torus of minor radius a0-δ, Γδ=∂Cδ,
Yδ=Y0-δν, Jδ=(a0-δ)(R0+(a0-δ)cosθ), and gδ=W|Γδ.
Eδ and Pδ,y are the complete outgoing Dirichlet solver and its kernel per
unit physical area for Cδ; δ=0 means B. Λ0 is the scalar outgoing DtN of B.

The fixed master observation spaces are

 A={50/k<|x|<52/k}, A+={46/k<|x|<54/k},
 X=H²(A;C)⊕H²(S²;C), Y+=H²(A+;C)⊕H²(S²;C).

Obs w=(w,F_w) on these sets. Cartesian multiindices through order two
occur once. The sphere norm is the sum of the squared L² norms of the
function, covariant gradient and covariant Hessian. The sphere has ordinary
area 4π. Inner products are conjugate-linear in the first entry; real
pairings mean their real parts. Restriction Y+→X has norm at most one.

For every material E, U_E=p+s_E is its actual solution of
(Δ+k²)U_E=0 on its complete own exterior, U_E=0 on its complete wall,
with s_E outgoing. E_E denotes the complete outgoing exterior Dirichlet
solver, P_E,y its physical-area Poisson kernel, and G_E⁺ its Dirichlet
Green function normalized by (Δ+k²)G_E⁺=-δ_y.

Let D=Dδ,n,h be an actual τ=0 inner seed of the ac6/affc/be009 construction,
with n finite even, s=2π/n and h>0. It has all n² channels, the whole
three-dimensional cavity kernel, all six real tuning coordinates, full
complement, original load and full radiation Gram. Its gap from Σ is at
least δ. All geometry lies inside |x|<44/k. No limiting h=0 material is used.
Write t_h=h³exp(-μ_ch/h), where μ_ch² is the lowest Dirichlet eigenvalue
of the unit disk. A_m is this design's fixed real symmetric 3-by-3 Schur
target. The complete lifts w_1,w_2,w_3 have unit coordinate moments in the
three real orthonormal degree-one cavity eigenfunctions and are orthogonal
to the entire zero-moment space for the full outgoing bilinear weak form.
Their Schur matrix is Z_h, with Re Z_h=t_h²A_m at the actual six-root.

For any actual strictly nested pair (D,Ba) below write Γ=∂D, Σa=∂Ba,
qa=∂ν_Ba U_Ba, qD=∂ν_D U_D, Ra=Obs(U_Ba-U_D), ea=||Ra||X.
The ordinary derivative for REAL smooth normal velocities is

 La(fD,fB)=Obs E_D(qD fD)-Obs E_Ba(qa fB).                 (S1)

The control norm is the direct sum of the physical H^r wall norms, for one
fixed integer r≥4; H^r uses all covariant derivatives through r. For a
continuous REAL functional λ on the ENTIRE product X put
λC(v)=λ(v)-iλ(iv), KE,y=Obs P_E,y, aE(y)=conj(λC(KE,y)), and ηa=aBa.
These are the actual pullbacks of λ, not freely chosen densities. The full
ordinary annihilator equations are

 Re(qD conj(aD))=0 on Γ,  Re(qa conj(ηa))=0 on Σa.         (S2)

All zeros are retained in these product equations. Define the outgoing
field on the complete G_D by

 za(x)=∫Σa G_D⁺(x,y)conj(ηa(y))dS_y.                    (S3)

It has zero complete trace on Γ and distributional equation
(Δ+k²)za=-conj(ηa)δΣa. The exact source identity, reconstructed in P, is

 λ(Ra)=-Re F_za(-d).                                    (S4)

No assertion of zero whole adjoint radiation is needed.

## The actual leading source and its internally proved cancellation

Choose θ* as in native ac6 before δ: Im(conj(q)q')(θ*)≠0 and
q(θ*+π)≠0. Put θb=θ*+π, y=Y0(θb,π), yδ=Yδ(θb,π), J=J0(θb),
c0=(1,i,0)^t, fδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδ fδ and Fδ0=Hδ0∞.
For a three-column source map H set b(H)=4πH∞(-d) and G(H)=(H∞)*H∞.
The exact leading source retained from ac6 is

 Dδsrc=Jδ(θb)Pδ,yδ fδ(θb,π)^t,
 rδ=[-Im(c0* b(Dδsrc))-2k Re〈Fδ0c0,Dδsrc∞c0〉]
                                            /(k||Fδ0c0||²),
 Lδ=Dδsrc c0+rδ Eδgδ.                                  (S5)

The superscript src distinguishes a source map from the material D.
Every far field inside this quotient is ordinary, not FF4.
Set Q=E0q, γQ=||Q∞||²L²(S²)>0, and

 r*=J/(kγQ){Im(conj(q(y))(Λ0q)(y))
                    -2k Re[q(y)〈Q∞,P0,y∞〉]},
 Z=-J q(y)Obs P0,y-r*Obs Q.                             (S6)

The half-turn T=diag(-1,-1,1) is an isometry of this exact Cartesian norm.
Let Z-= -J q(y)Obs(P0,y-P0,Ty)/2, z=||Z-||X>0 and c=z/2.
There are δ0>0 and finite C_L,C_U, depending only on B,p, the original
collar and selected point, for which every 0<δ≤δ0 satisfies

 |rδ-r*|≤C_rδ,  ||Obs Lδ-δZ||Y+≤C_Lδ²,
 cδ≤||Lδ||X≤||Lδ||Y+≤C_Uδ.                             (S7)

This includes the even passive part. It is reconstructed internally from
native shape calculus and the original reciprocal load; closureprice
GM3a0cce39b5685d4f receives method credit, not predecessor status.

For the actual finite source design there is a finite C_R(δ), independent
of sufficiently large n, such that the full source bias is ≤C_R(δ)s³.
The COMPLETE positive-h transfer modulus Eδ,n(h) is specified in P§4;
it includes aperture measures, all three coefficients, full Gram, original
load and background. It tends to zero for each fixed δ,n. Put

 Δ=C_R(δ)s³+Eδ,n(h),  ω=Δ/(s²δ).                         (S8)

Then the actual initial residual obeys

 ||R0-s²Obs Lδ||Y+≤Δ,
 (c-ω)s²δ≤e0≤(C_U+ω)s²δ.                               (S9)

Here e0 means the actual initial residual norm, not a projection threshold.
Assume ω≤c/2. For EVERY λ satisfying BOTH actual equations (S2) at a=0
(with λ≠0 for the relative quotient),

 |Re F_z0(-d)|≤[C_Ls²δ²+Δ]||λ||X',
 |λ(R0)|/(e0||λ||X')≤(C_Lδ+ω)/(c-ω).                   (S10)

The proof uses the outer equation as a sufficient cancellation. It does
not replace the full two-wall annihilator by an arbitrary outer density.

## Actual first outer path, with no updated-source hypothesis

Let f* be the one fixed real T-odd trigonometric polynomial selected in
native ac6 before δ,n,h. Let Ψa be its fixed collar map of height a f*;
Ba=Ψa(B), D stays EXACTLY fixed. Set

 f*,a(Ψa y)=f*(y)ν(y)·ν_Ba(Ψa y),
 Va=Obs E_Ba(qa f*,a), v0=||V0||X,
 a*=t0(R0,V0)_R/v0², t0=1/4.                            (S11)

We use only the accepted first path 0≤a≤a*. All of its native source,
geometry, first-reuse and reserve tests are intersected with the extra
initial choices in this statement. No previously frozen instance is
changed. Native ac6 gives actual derivative dRa/da=-Va, the path
Lipschitz constant Lresp, Taylor constant M and nonincrease ea≤e0.
Its response reserve gives the explicit lower bound

 ea≥κ e0, κ=47/64, for all 0≤a≤a*.                      (S12)

Let ℐa(y) be the physical area Jacobian Σ→Σa and define the reference
kernel of the ACTUAL outer derivative

 Ka(y)=qa(Ψa y)[ν(y)·ν_Ba(Ψa y)]ℐa(y)Obs P_Ba,Ψa y,
 Za=-J Ka(y)-r*∫Σ Ka(x)dS_x.                            (S13)

The same original point y occurs in the first term. A fixed outer constant
C_tr satisfies ||Za-Z||Y+≤C_tr|a| throughout a preselected small chart.
It depends on B,f*, all required finite derivatives and the complete outer
inverse, not on n,h or the inner inverse. Za is a mathematical test of the
actual outer wall equation; it is not a newly chosen physical source.

For every actual full two-wall annihilator at this MOVED pair,

 |λ(Ra)|≤N_a||λ||X',
 N_a=C_Ls²δ²+Δ+C_tr s²δ a+(Lresp/2)a².                  (S14)

Only the initial actual source representation is used. The new wall qa,
normal, area and Green kernel in (S13) are all current. No continuation of
U_B through the moved material, new passive solve, or differentiated h-limit
is assumed. This covers the actual first returned state a=a*, and does not
cover an arbitrary infinite sequence of later states.

Since a≤A0s²δ with A0=t0(C_U+c/2)/v0, (S14) gives

 N_a/ea≤[C_Lδ+ω+C_step s²δ]/[κ(c-ω)],
 C_step=C_tr A0+(Lresp/2)A0².                            (S15)

## Optical debit and exact constrained-retuned scope

At each actual Ba put γ=k/(16π²), χa=iqa, Waχ=Obs E_Baχa,
ma=||qa||²L²(Σa), and

 ℓ_D(v)=Im F_v(d)-2γ Re∫S² F_v conj(F_D),
 da=ℓ_D(Waχ), αa=γ||F_Ra||²/da,
 Ra,proj=Ra-αa Waχ.                                    (S16)

On one fixed small outer chart there are a uniform positive residual cap
e_proj and a finite C_proj such that ea≤e_proj implies
da≥ma/2>0 and ||Ra,proj-Ra||X≤C_proj ea². These constants depend only
on the outer chart and original p. The projection is not an ordinary
physical control. In particular nonradiating adjoints can acquire this
charged error. Combining (S4),(S14),(S16) proves

 |Re F_za(-d)+αa Re∫Σa iqa conj(ηa)|
       ≤[N_a+C_proj ea²]||λ||X'.                       (S17)

For a LOCAL R35 retuned inner map, use only a native-admissible exposed
support P separated from every mouth, route, cavity and tuning support.
Let τj be the six actual tuning normal velocities, κi=∂ν w_i|P for the
full lifts, C(f,u)=coordinates(Re Z(f,u)-t_h²A_m),
M_u=D_uC at the actual root, and C_f[f]=∫P f c_h dS,
where c_h=coordinates(Re[κiκj]). For
b_j=∫Γ τj Re(qD conj(aD))dS and μ=M_u^-T b, the retuned inner equation is

 Re(qD conj(aD))=μ·c_h on P,
 μ=M_u^-T(∫Γ τj Re(qD conj(aD)))_j.                     (S18)

Adjoin INDEPENDENT ordinary outer velocities, so the second equation in
(S2) still holds. This product is physical: C concerns only D; changing
the separate comparison material Ba does not enter D's source problem.
The candidate (S17) holds for every dual satisfying (S18) AND that outer
equation. All six columns are retained. No complete-wall retuned extension,
signed phase slot or unretuned N37 slot is inserted. For a different
constraint coupling the outer wall, (S17) is not asserted without proving
its actual outer admissible subspace.

## Near-annihilator coefficient and parameter order

Fix a nonnegative smooth bump β of integral one in a coordinate disk at y.
For 0<σ≤σ0 let βσ be its σ-scaled version, normalized by PHYSICAL area,
and let uσ=-Jβσ-r*. Its smooth ordinary outer response approximates Z:

 ||Obs E_B(q uσ)-Z||Y+≤C_b σ,
 ||uσ||H^r≤B_r(σ)≤C_r(1+σ^(-r-1)),
 ||uσ||C^j≤C_j(1+σ^(-j-2)).                            (S19)

Let T_r be a finite upper bound for physical H^r reference-vector transport
along the first path. For an arbitrary continuous λ, set
ρa=||La*λ|| in the declared control dual; use the actual retuned product
operator instead when (S18) is the control model. Then

 |λ(Ra,proj)|≤T_r[s²δ B_r(σ)+a||f*||H^r]ρa
       +[N_a+C_b' s²δσ+C_proj ea²]||λ||X'.              (S20)

C_b' is a uniform Lipschitz kernel bound on that path. This is an explicit
test coefficient for near-annihilators; it does not bound an inverse on all
targets. Its costs are separate from the exact-annihilator bound (S17).
The candidate test height s²δuσ has fixed-order geometric size at most
C_j s²δ(1+σ^(-j-2)); no such new motion is executed here. The native first
path's complete costs and strictly positive inner scales remain those of
ac6, including its potentially large full inner inverse.

For every desired 0<ε≤1/4 one may choose a sufficiently small INITIAL δ,
then a sufficiently large finite n, then ONE sufficiently small positive
h*, satisfying all native ac6 qualification tests and, uniformly along its
accepted first path,

 |Re F_za(-d)+αa Re∫Σa iqa conj(ηa)|≤ε ea||λ||X'.        (S21)

The inequalities selecting this common instance are explicit in P§8 and
PARAMETER_LEDGER.json. This is relative compatibility for a refined initial
subfamily with its actual first path. It is not a statement that any
already frozen seed meets an arbitrarily chosen ε. At fixed δ,n the only
vanishing h-term is Eδ,n(h); the gap and finite-grid terms remain. No
ε_h→0 at fixed design, O(e²) total ordinary defect, radiating witness,
invariant renewal, arbitrary moving-inner extension, or exact CB pair is
claimed. All assertions added here remain AUTHOR until whole verification.
