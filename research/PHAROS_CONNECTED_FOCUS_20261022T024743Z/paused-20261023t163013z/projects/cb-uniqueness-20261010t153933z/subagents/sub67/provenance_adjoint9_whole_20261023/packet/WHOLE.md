# closureadjoint R9 — whole frozen signed Gram packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
Bounded return under TASK.md. No gate or physical reselection.
Plan finding 4e62ebd97961c3fd. The exact original CB target is open.


<!-- BEGIN S.md -->

# Frozen signed Gram comparison after exact parity reduction

execution_backend: PHAROS. Worker closureadjoint, R9.
AUTHOR_UNVERIFIED / PARTIAL. One bounded whole proposition and diagnosis.
The sign needed for frozen raw strong-X occupancy is NOT established.

## Fixed member, conventions, and the same test

Fix k>0, d in S² and the coefficient-one incident plane p(x)=exp(ik d·x).
A legal CB material is nonempty, bounded, open and path-connected, with
compact connected embedded one-sided C∞ complete boundary and connected
own exterior. All fields solve the complete sound-soft exterior problem.
Normals point from material into its fluid. For outgoing w use full FF4,
w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2), and γ=k/(16π²).
The unchanged real Hilbert observers are X=H²({50/k<|x|<52/k})⊕H²(S²)
and Yplus=H²({46/k<|x|<54/k})⊕H²(S²). Their angular component is complete
complex FF4; Cartesian multiindices through order two are counted once.
On the sphere use covariant derivatives and ordinary area. All pairings
below are conjugate-linear in the first entry. Angular L² is denoted by
||·||₀ and its real pairing by (·,·)₀.

Retain the literal finite even n, s=2π/n, positive h, gap δ, rows, routes,
three columns, six roots, inner body D, outer torus B0, Fourier profile f,
spent amplitude a and executed path of fact_id ac6edaca56e3ddfa. The torus
has major radius 32/k, minor radius 8/k and axis d. Write Σ0=∂B0,
T=diag(-1,-1,1), Y_u(y)=y+u f(y)ν0(y), B_u=B_(u f), Σ_u=∂B_u,
q_u=∂ν_u U_Bu, c_u(y)=ν0(y)·ν_u(Y_u y), and
j_u(y)=dS_u(Y_u y)/dS0(y). The real polynomial f is T-odd. Its largest
azimuthal Fourier index is N. Surface areas throughout are PHYSICAL.
In the fixed frame e3=d the old torus coordinates are
Y0(θ,φ)=((32/k+(8/k)cosθ)cosφ,(32/k+(8/k)cosθ)sinφ,(8/k)sinθ).
For the housing set aδ=8/k-δ, replace 8/k by aδ in this formula to
obtain Yδ, and put Jδ(θ)=aδ(32/k+aδcosθ). At δ=0 this is J0.
The notation Y_u with a single wall-point argument denotes the motion
map, while Y0 and Yδ with two angular arguments denote these charts.

Let E_u be the entire outgoing Dirichlet solver, Q_u(ω,y) its full FF4
Poisson kernel, and T_u v=F_(E_u v). Here the subscript u distinguishes
the operator T_u from the geometric half-turn T. Put

 V_u=T_u(q_u v_u),  v_u(Y_u y)=f(y)c_u(y),  V=V_0,
 r_u=F_Bu-F_D,      r=r_a, r0=r_0, e=||Obs(U_Ba-U_D)||X,
 b_a=2γ Re(q_a conjugate(T_a* r)).                         (1)

Fact_id a29d2dae13ff679c gives raw augmented strong-X occupancy iff
b_a is not identically zero. We do not reprove that criterion.

Use the native selected point y=Y0(θ*+π,π), J=J0(θ*+π)>0, q0(y)≠0,

 Z=-J q0(y)Obs(P_0,y-P_0,Ty)/2, z=||Z||X,
 A=F_Z, V0=Obs E_0(q0 f), v=||V0||X,
 L=Obs Lδ, ell=||L||X, η=(L,V0)_X/(ell v),
 κ=a/(s²δ).                                             (2)

The complete native leading source is defined as follows. C=Cδ is the
old housing, E_C its outgoing solver, g=W0|∂C for the OLD continuation
W0 of U_B0, fδ=(Re g,Im g,cos φ), Hδ⁰=E_C fδ, c⁰=(1,i,0)^t,
Fδ⁰=(Hδ⁰)^∞, Eδ⁰=||Fδ⁰c⁰||₀², yδ=Yδ(θ*+π,π), and

 Dδ=Jδ(θ*+π)P_C,yδ fδ(θ*+π,π)^t,
 ρδ={-Im[(c⁰)* b(Dδ)]-2k Re<Fδ⁰c⁰,Dδ^∞c⁰>}/(kEδ⁰),
 b(H)=4πH^∞(-d),       Lδ=Dδ c⁰+ρδ E_C g.               (3)

Superscript ∞ means ORDINARY far field, FF4/(4π). The real scalar ρδ
is native ac6's rδ; this renamed LOCAL symbol avoids confusion with rδ
as a possible residual index. It is not assumed bounded as δ→0.

Define G11=||A||₀², G12=(A,V)₀, G22=||V||₀². Internally rebuilt below:
det G>0 and κ∈I=[75/448,153/448]. Let

 t_c=clamp(G12/G22,I), m_*²=G11-2t_c G12+t_c²G22>0,
 W=A-κV, m=||W||₀≥m_*.

Keep the same analytical real test as R8: a nonnegative fixed smooth
bump β of integral one on the unit coordinate disk, its physical-area
normalized copy β_σ about y, ζ_σ=-J(β_σ-β_σ∘T)/2, and

 σ=min{σ0,m_*/[8(1+C_at)]}, g0=ζ_σ-κ f,
 g_u(Y_u y)=g0(y)c_u(y), H_u=T_u(q_u g_u), H=H_0,
 M=(H,W)₀≥7m²/8>0, B1=||g0||L¹(Σ0)≤J+κ||f||L¹.        (4)

Here σ0 makes the two chart disks disjoint; C_at is a spatial Lipschitz
bound giving ||T_0(q0ζ_σ)-A||₀≤C_atσ. These are test parameters only.
No physical parameter or the old f is changed. For every fixed j,
||g_a||Cj≤C_j(Jσ^(-j-2)+κ||f||Cj) and
||g_a||Hj≤C'_j(Jσ^(-j-1)+κ||f||Hj), with all transport/metric factors.

## Exact source and the original paid errors

At the same actual six roots, let t_h=h³ exp(-μ_ch/h),
F_h=(w_h,1^∞,w_h,2^∞,w_h,3^∞), G_h=F_h*F_h, b_h=4πF_h(-d),
Re Z_h=t_h²A_n, Z_h=Re Z_h-ikG_h, and

 ĉ_h=t_h Z_h^-1 b_h=(A_n-ik Ĝ_h)^-1 b̂_h,
 Ĝ_h=t_h^-2G_h, b̂_h=t_h^-1 b_h,
 μ_h,j=t_h^-1 Tr_∂C(w_h,j)dS, ν_bg=Tr_∂C(v_h^bg-U_C)dS,
 Ξ_h=g dS-ν_bg-Σ_(j=1)^3 ĉ_h,j μ_h,j,
 r0=F_(E_C Ξ_h).                                       (5)

For the model H_n,j=Σ_p r_pj P_C,y_p, retain every row perturbation,
shifted deletion and feedback row. Set G_n=(H_n^∞)*H_n^∞,
b_n=4πH_n^∞(-d), c_n=(A_n-ikG_n)^-1b_n. Exactly,

 ĉ_h-c_n=(A_n-ikĜ_h)^-1[(b̂_h-b_n)+ik(Ĝ_h-G_n)c_n].      (6)

Use only the original native moduli, explicitly distinguished by nat:
Δ_b,nat=sup||b̂_h-b_n||, Δ_G,nat=sup||Ĝ_h-G_n|| over the old box,

 e_c,nat=2(Δ_b,nat+kΔ_G,nat C_c)/(kg_K),
 e_Hplus=√3(K0plus e_mass+K1plus d_ap M_TV),
 Eplus_nat=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c,nat. (7)

These are the moduli in the OLD h qualification, not enlarged kernel
envelopes. Its remainder is C_Rs³, retaining the shifted node.
Here g_K is the old full model Gram lower bound, C_c the old uniform
model coefficient bound, H_K the old full column-map Yplus bound;
K0plus,K1plus bound the physical-area Poisson kernel and its source
Lipschitz constant into Yplus. The quantities e_mass,d_ap,M_TV bound,
respectively, all complex aperture mass errors, physical spread and
each normalized column's total variation. The full background trace
has total variation at most C_bg h³. The positive μ_ch is the original
channel attenuation constant. All suprema refer to the same old box.
Write ε=r0-s²F_Lδ, with ||ε||₀≤C_Rs³+Eplus_nat.

Let k_H(x)=<H,Q_C(·,x)>₀ and define the signed source scalars

 E_gap=s²δ(H,δ^-1F_Lδ^- -A)₀,
 E_disc=(H,F_(E_Cg-H_n c_n)-s²F_Lδ)₀,
 E_fin=(H,r0-F_(E_Cg-H_n c_n))₀.                        (8)

All complex finite-h masses and spreads occur in E_fin. In particular,
with h_j=Σ_p r_pj k_H(y_p), d_j=∫k_H dμ_h,j-h_j, it equals

 E_fin=-Re[∫k_H dν_bg+Σ_j c_n,j d_j
                         +Σ_j(ĉ_h,j-c_n,j)(h_j+d_j)].  (9)

No conjugation is inserted on the complex-linear source coefficients.

## Parity resolves the transport term without an X-size envelope

For any angular function u put u^±=(u±u∘T)/2. Analytical negative-u
outer graphs are used only to prove symmetry; no negative physical step
or qualification of a new pair is asserted. The exact identities are

 H_-u=-H_u∘T, V_-u=-V_u∘T,
 H_u^- even in u, H_u^+ odd in u, and likewise for V_u.  (10)

Let Λ0 be the COMPLETE outgoing same-normal DtN map on Σ0 and
ℋ=div_Σ0 ν0. Define the explicit even angular vector

 B=H'_0=-T_0[fΛ0(q0g0)+g0Λ0(q0f)+ℋ f g0 q0].          (11)

It includes both ordered mixed terms and the curvature term. Define
the full pulled kernel and its actual forward derivative constants

 K_u(y)=j_u(y)c_u(y)q_u(Y_u y)Q_u(·,Y_u y),
 C_j^K=sup_(|u|≤a,y∈Σ0)||∂_u^j K_u(y)||₀, j=1,2,3,
 F1=||f||L¹(Σ0).                                       (12)

These constants are finite and derived from the full outer inverse in
P; they contain no derivative of the concentrated test. Their numerical
size or comparison with M is not certified by this finiteness.
Set

 α=H_a^- -H, βa=H_a^+ -aB,
 P^-=∫_0^a(V_u^- -V)du, P^+=∫_0^a V_u^+du,
 r^-=r0^- -aV-P^-, r^+=r0^+ -P^+,
 Rpar=(α,r^-)₀+(βa,r^+)₀-(H,P^-)₀-a(B,P^+)₀.           (13)

Then the SAME tested current density satisfies the exact identity

 I_a:=(2γ)^-1∫_Σa b_a g_a dS
   =s²δ M+E_gap+E_disc+E_fin+a(B,r0^+)₀+Rpar.          (14)

Its angular, physical-L¹ remainder bound is

 |Rpar|≤Pbound:= (a²/2)C_2^K B1||r^-||₀
   +(a³/6)C_3^K B1||r^+||₀
   +(a³/6)C_2^K F1||H||₀
   +(a³/2)C_1^K F1||B||₀.                             (15)

This removes the quadratic path contribution to the OLD odd test and
isolates the first current-test transport against the COMPLETE even
source. It does not delete that transport or replace r0^+ by an odd part.

## What finite Fourier structure and full passivity actually say

Let Π_m be the azimuthal Fourier projection, on Σ0 or on S² as appropriate;
the axisymmetric solvers commute with these projections. Write
f=Σ_(|j|≤N, j odd) f_j(θ)e^(ijφ), g0=Σ_(j odd) g_j(θ)e^(ijφ).
Let Λ_m be the exact meridional operator defined by
Λ0(u(θ)e^(imφ))=(Λ_m u)(θ)e^(imφ). Then

 Π_0 B=-T_0 Σ_(|j|≤N, j odd)
  [f_jΛ_-j(q0g_-j)+g_-jΛ_j(q0f_j)+ℋq0f_jg_-j].         (16)

The right-hand input is axisymmetric. As E_Cg is axisymmetric, the
entire passive contribution to the leading even-source pairing is

 (B,r0^+)₀=s²{Jδ Re[g(yδ) k_B(yδ)]
                      +ρδ(Π_0 B,F_(E_Cg))₀}+(B,ε^+)₀,
 k_B(x)=<B,Q_C(·,x)>₀.                                 (17)

Thus its passive term has a finite meridional Fourier reduction, using
the fixed f and g0. These forward solves and their resulting SIGN have
not been evaluated on the frozen member. Finite sums do not give a sign.

For comparison, with ℓ_0(u)=Im u(d)-2γ(u,F_B0)₀, the exact physical
optical law and its mixed derivative give

 ℓ_0(r0^+)=-γ||r0||₀²,
 ℓ_0(B)=-2γ(H,V)₀.                                    (18)

The full Schur law supplies

 Im(b̂_h* ĉ_h)=k ĉ_h*Ĝ_h ĉ_h≥0.                        (19)

Equations (18) and (19) do NOT identify (B,r0^+)₀ or the real contraction
in (9). P gives an algebraic sign countertest preserving linked
evaluation load, positive full three-column Gram, T-odd test and a
nonzero third coefficient. It refutes only the attempted inference from
those algebraic properties, not b_a≠0 for any physical CB pair.

Also Π_m V=0 for |m|>N, whereas

 ||Π_(|m|>N) A||₀>0,  m²≥||Π_(|m|>N) A||₀².           (20)

The boundary atom has infinitely many odd azimuthal modes. This explains
strict independence but supplies no paid lower bound relative to the
actual projected gap, aperture, or mixed-derivative terms. The physical
finite source and moved outer response are not truncated to |m|≤N.

## Outcome and the precise missing relation

Put S_signed=E_gap+E_disc+E_fin+a(B,r0^+)₀. A sufficient angular-only
comparison for this same test is

 s²δ M+S_signed>Pbound.                                (21)

It would give ||b_a/e||L²(Σa)≥2γ[s²δM+S_signed-Pbound]/(e||g_a||L²).
Neither (21) nor I_a>0 has been established. In particular (21) is a
conditional comparison, not a newly occupied margin or a solution by
renaming D_test. The actual improvement is (11)–(17): the lower path
order and the explicit, finite-mode passive contraction.

The old qualifications bound C_Zδ by z/8 and C_Rs³+Eplus_nat by
s²ellη/16. They contain no occupied angular relation bounding the
negative part of S_signed, with the COMPLETE even-source term (17),
by s²δM-Pbound. They also contain no such relation for its exact
aperture contractions (9) or kernel constants (12). The source and
passivity laws inspected here do not provide the missing relation.
C_Z is the native constant in ||δ^-1 Obs Lδ^- -Z||Yplus≤C_Zδ.

This is a bounded failure to derive the required sign from the existing
certificates, not a theorem that no further physical relation exists.
No physical impossibility, b_a=0 example, raw occupancy, useful divisor,
nonlinear affordability, renewed trajectory, or exact CB pair is claimed.
The same-certificate route is returned now; no automatic successor.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof and bounded sign audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Native carrying facts: ac6edaca56e3ddfa, a29d2dae13ff679c,
9c6765dbbdd8695f, edce6d1507222d53, affc6ad13adab66d.
R8 is a credited lead, not a predecessor. Every new argument is internal
to this whole object. No native gate is authorized for this worker.

## 1. Reconstruct the same angular Gram test

Native ac6 P3–P4 gives, in the exact unchanged observers,

 ||V0-Z||Yplus≤z/8, 7z/8≤v≤9z/8,
 ||δ^-1 Obs Lδ^- -Z||Yplus≤C_Zδ≤z/8,
 R0=s² Obs Lδ+ε_obs, ||ε_obs||Yplus≤s²ellη/16.

The actual damping is a=(1/4)(R0,V0)_X/v². Let
Aδ=(δ^-1 Obs Lδ^-,V0)_X/v². The difference between δ^-1 Obs Lδ^-
and V0 is at most z/4; hence |Aδ-1|≤2/7. The half-turn is unitary
for every individual Cartesian derivative term of X and for its angular
terms. Since V0 is odd, ellηv=δAδv². The residual error therefore gives

 |(ε_obs,V0)_X|/(s²δv²)≤Aδ/16,
 κ∈[(1/4)(15/16)(5/7),(1/4)(17/16)(9/7)]
   =[75/448,153/448].                                  (P1)

This keeps the ACTUAL spent coefficient; it does not choose a from an
angular objective. The complete even passive source was removed only
from this particular old-wall odd pairing, not from R0 or its norm.

If A=cV for any complex scalar c, full far-field uniqueness gives
-Jq0(y)(P_0,y-P_0,Ty)/2=cE_0(q0f) on the whole connected G_B0.
The right-hand conormal is smooth. Native 9c Part I §4, stated also
in ac6 P3, gives at source-free z' near y

 Re ∂ν P_0,y(z')=(2π)^-1|z'-y|^-3+O(|z'-y|^-2),

while its imaginary part and P_0,Ty's conormal are smooth there.
The nonzero complex coefficient -Jq0(y)/2 leaves a nonzero order-three
singularity. This contradicts the smooth right-hand side. Vanishing
V would contradict v>0 by full outgoing uniqueness. Consequently the
real Gram of A,V is positive definite, and completing its quadratic
form gives precisely S's clamped strictly positive minimum m_*.

For completeness, write the bump normalization in the old torus chart:

 Nσ=∫β(t)J0(θ*+π+σt1)dt,
 βσ(θ,φ)=σ^-2β((θ-θ*-π)/σ,(φ-π)/σ)/Nσ.

The integral is one with respect to physical dS0, and Nσ is between
the positive minimum and maximum of J0 on the chart. Rotational
invariance gives q0(Tz)=q0(z) and Q_0(ω,Tz)=Q_0(Tω,z). Thus

 T_0(q0ζσ)=-J/2 ∫βσ(z)q0(z)[Q_0(·,z)-Q_0(·,Tz)]dS0(z).

The complete smooth FF4 kernel of native 9c makes its integrand locally
Lipschitz into angular L². Its fixed Lipschitz bound C_at proves the
error C_atσ≤m_*/8. Therefore H=W+dσ with ||dσ||₀≤m/8, giving

 (H,W)₀≥7m²/8, 7m/8≤||H||₀≤9m/8.                     (P2)

Both profiles are real and odd. The two bump lobes have total physical
L¹ mass J, so B1≤J+κ||f||L¹. A derivative of order j of βσ costs at
most a fixed chart constant times σ^(-j-2); the physical support area
is O(σ²), giving Hj cost σ^(-j-1). Native ac6's exact normal transport
and bounded fixed-order chart/inverse derivatives give S's SAME-test
prices. In particular ||g_a||L²≤(5/4)||g0||L² and
||ζσ||L²=J||βσ||L²/√2. These prices may be large; no actuator is used.

## 2. Exact optical pairing and the full original source

The native a29 formula, with physical wall area and ordinary angular
area, gives for our real smooth test

 I_a=(2γ)^-1∫ b_a g_a dS=(H_a,r)₀.                    (P3)

No division by q_a occurs, so its zeros, crossings and complete wall
are all retained. A zero density implies zero for this test. A zero
test does not imply zero density.

The complete lift/complement identities in native affc P6 and ac6 P8.2
are Z_hα_h=b_h, Z_h=t_h²A_n-ikG_h, G_h=F_h*F_h,
b_h=4πF_h(-d), and U_D=Σ_j w_h,j α_h,j+v_h^bg.
Their volume forcings cancel. Outside the old housing each lift and
the complementary difference is homogeneous and outgoing. The complete
Poisson representation gives w_h,j/t_h=E_Cμ_h,j and
v_h^bg-U_C=E_Cν_bg. Since W0-U_C=E_Cg, subtraction proves (5).
Only the OLD W0 is continued; no U_Ba continuation is used.

Subtracting the two three-by-three coefficient equations proves (6).
For any complex z, A_n real symmetric and Ĝ_h≥g_KI/2 imply

 |z*(A_n-ikĜ_h)z|≥(kg_K/2)|z|².

Thus the inverse norm is at most 2/(kg_K), giving e_c,nat in (7)
from the original actual Δ_b,nat, Δ_G,nat. We do not replace either
by a potentially larger spatial-kernel envelope and retain the old
smallness qualification. A full matrix includes every cross term;
c_n,3=0 on the special model path would not make ĉ_h,3 vanish.

For each complex normalized aperture measure and each old mouth y_p,

 ∫_cap p k_H dμ_h,j
 =k_H(y_p)μ_h,j(cap p)
   +∫_cap p[k_H(x)-k_H(y_p)]dμ_h,j(x).                 (P4)

This is an exact mass-plus-spread decomposition. It proves (9) after
adding and subtracting the model. Put K_H0=sup|k_H| and let K_H1 be
its Lipschitz constant in the native physical source metric. Then

 dtest=√3(K_H0 e_mass+K_H1 d_ap M_TV),
 |E_fin|≤C_bg K_H0 h³+dtest C_c
                         +(||h_test||+dtest)e_c,nat.   (P5)

Here h_test=(h_1,h_2,h_3). The total background variation is
≤C_bg h³. Cauchy–Schwarz with the full FF4 kernel gives
K_H0≤||H||₀K0plus, K_H1≤||H||₀K1plus,
||h_test||≤||H||₀H_K, so (P5)≤||H||₀Eplus_nat.

The native shifted-deletion model gives the complete C_Rs³ remainder.
Its node moves by O(s), so the O(s²) deleted row gives O(s³), not O(s⁴).
The feedback, row perturbations, passive quotient and every column
remain in E_disc. No C0 thin-source convergence has been differentiated.
Because H is odd while C and g are axisymmetric, (H,F_(E_Cg))₀=0.
Combining (8) therefore yields the exact identity

 (H,r0^- -aV)₀=s²δM+E_gap+E_disc+E_fin.                (P6)

This initial signed contraction was already the R8 issue. We do not
advertise (P6) as a new sign evaluation.

## 3. The half-turn acts on the entire outer family

The native outer graph neighborhood is two-sided. The already paid
|a| ||f||C6 lies in its interior, so all B_u with |u|≤a are legal
outer bodies with the same complete inverse bounds. This use of negative
u is an analytical reflection of the existing path; D is kept fixed,
and no claim about a negative-u pair's eligibility or physical execution
is needed.

The identity f(Ty)=-f(y) gives Y_-u(Ty)=TY_u(y). Hence B_-u=TB_u.
The original plane is T-invariant. Uniqueness on the complete exterior
gives U_B_-u(Tx)=U_Bu(x), q_-u(TY_u y)=q_u(Y_u y), and the corresponding
kernel covariance. Normals and physical area transform by the same
orthogonal T. For odd g0 the transported data change sign, so
H_-u(ω)=-H_u(Tω). Substitution g0=f proves the identical law for V_u.

The angular projections to even and odd functions are orthogonal.
Consequently H_u^- and V_u^- are even in u, while H_u^+ and V_u^+
are odd in u. At u=0, H,V are odd and B=H'_0 is even. In particular

 (H_u^-)'|_0=0, (V_u^-)'|_0=0,
 H_0^+=V_0^+=0, (H_u^+)''|_0=0.                       (P7)

These statements concern the outer map. The inner D and the finite
aperture source have not been assumed T-symmetric.

## 4. Derive the complete mixed shape derivative

Let F(b) be the full scattered FF4 for the normal graph b over Σ0.
The native ac6 whole-neighborhood derivative gives
DF(uf)[g0]=-H_u. Thus B=-D²F(0)[f,g0]. We derive its Dirichlet
datum to identify every physical term.

Consider the two-parameter straight normal graph b=tf+vg0. Its actual
first Eulerian field derivatives are U_f=-E_0(q0f) and
U_g=-E_0(q0g0), by the zero complete wall condition and uniqueness.
Differentiate U_(t,v)(y+(tf+vg0)ν0(y))=0 once in each parameter.
The second Eulerian field U_fg has complete trace

 U_fg|Σ0=-f∂ν U_g-g0∂ν U_f-fg0∂νν U_B0.

Since U_B0 vanishes on the complete wall, its tangential derivatives
vanish there. The Fermi-coordinate Helmholtz equation gives
∂νν U_B0=-ℋq0. Therefore

 U_fg=E_0[fΛ0(q0g0)+g0Λ0(q0f)+ℋfg0q0].                (P8)

Taking FF4 and its negative proves (11). This calculation keeps the
full outgoing Λ0. It is transpose symmetric, not a self-adjoint real
operator. Replacing it by its real part, a leading symbol, or an
individual tube mode would change (P8). Formula (P8) also follows by
combining the material conormal derivative from native 9c Part I §1
with the actual solver derivative; the curvature term has the displayed
plus sign inside U_fg for the material normal used here.

## 5. Concentration-independent bounds through the required order

The exact physical-area representation is H_u=∫K_u(y)g0(y)dS0(y),
and V_u=∫K_u(y)f(y)dS0(y), for the SAME complete kernel in (12).
Its j_u factor occurs once. The normal factor c_u and q_u are actual;
the Poisson column is per unit CURRENT physical area.

Here is a forward construction of the finite C_j^K, without assumptions
about desired signs or inverse-control prices. On the native truncated
exterior write A_u for the complete weak operator, with unchanged
original-plane load ℓ_p and the unchanged full sphere DtN. Its matrix
coefficients are det(DΨ_u) and det(DΨ_u)DΨ_u^-1DΨ_u^-t. On the paid
compact ball they have bounded derivatives of any fixed parameter and
spatial order. The complete inverse has norm at most K_B.

For any unchanged load ℓ, successive operator differentiation gives

 U_ℓ^(j)=-A_u^-1 Σ_(l=1)^j binom(j,l) A_u^(l) U_ℓ^(j-l),
 U_ℓ^(0)=A_u^-1ℓ.                                    (P9)

To bound j=1,2,3, start with K_B||ℓ|| and use the displayed recurrence;
each norm is a finite polynomial in K_B and the coefficient-derivative
bounds, times ||ℓ||. The same equations in fixed complete collars and
the native Dirichlet elliptic estimates upgrade these bounds to H⁴:
the forcing is the finite Leibniz sum of coefficient derivatives times
lower parameter derivatives, with bounded W3,∞ coefficients. If a higher
spatial order is used, repeat the same collar induction on nested collars.
All chosen orders and separations are finite and fixed.

Use ℓ_p for q_u and the smooth indexed plane loads ℓ_ω for Q_u. Native
9c reciprocity states Q_u(ω,x)=∂ν U_Bu(x;-ω). These mathematical loads
do not add physical incident data. Their norms and every finite angular
derivative are uniformly bounded over the compact sphere. Trace the H⁴
bounds, multiply by the exact material normal factors, and use (P9)
through order three. Finally differentiate j_uc_u q_u Q_u by the product
rule. This gives the finite C_j^K of (12). No g0 derivative enters this
construction. Thus

 ||∂_u^j H_u||₀≤C_j^K B1,
 ||∂_u^j V_u||₀≤C_j^K F1, j=1,2,3.                   (P10)

Applying the integral Taylor formula to (P7) now proves

 ||α||₀≤(a²/2)C_2^K B1,
 ||βa||₀≤(a³/6)C_3^K B1,
 ||P^-||₀≤(a³/6)C_2^K F1,
 ||P^+||₀≤(a²/2)C_1^K F1.                             (P11)

For example H_u^+-uB has zero value and first-order remainder at zero,
and zero second derivative there; its integral third derivative has
weight (u-t)²/2. The third inequality integrates the second-order bound
for V_u^- -V. The fourth integrates ||V_u^+||₀≤uC_1^K F1.

These are bounds for a fixed smooth outer family, not uniformly over
new seeds or as h→0. Their physical test prices remain those of P1.

## 6. Exact parity-resolved signed identity

Native ac6's actual shape derivative is r'_u=-V_u. Projecting its
integral onto both angular parity sectors gives exactly (13)'s formulas
for r^-,r^+. In (P3) substitute H_a^-=H+α and H_a^+=aB+βa. Orthogonality
eliminates cross-parity terms and leaves

 I_a=(H,r0^- -aV)₀+a(B,r0^+)₀
          +(α,r^-)₀+(βa,r^+)₀-(H,P^-)₀-a(B,P^+)₀.

Use (P6) to obtain (14). Cauchy–Schwarz and (P11) give exactly (15).
Every norm in that remainder is the actual angular norm. In particular
we have not bounded it by z or silently replaced r^+ by zero.

This establishes a real cancellation: the old odd-test path contribution
is O(a³), because the order-a change of V_u is even. It also identifies
what cannot be canceled by this argument: the order-a even response B
pairs with r0^+, which includes the full passive source and finite errors.
No symmetry of the physical inner source supplies an additional zero.

## 7. Finite Fourier structure: exactly what it simplifies

Every axial rotation fixes B0, C and the original plane. Complete
uniqueness implies commutation of their Poisson, far-field and DtN
maps with those rotations. Fourier projections therefore commute as
well. In particular q0 and ℋ are axisymmetric and V has only f's
azimuthal frequencies. Expanding the three products in (11) and taking
frequency zero gives the finite sum (16); both terms of each pair are
present. Only the |j|≤N coefficients of g0 enter this zero mode, even
though g0 has infinitely many other frequencies.

The even part of (3) is

 F_Lδ^+=Jδ g(yδ)[Q_C(·,yδ)+Q_C(·,Tyδ)]/2
                                      +ρδ F_(E_Cg).

B is even, so its two point pairings coincide. The last source field is
axisymmetric, so it pairs only with Π_0B. Substituting
r0^+=s²F_Lδ^++ε^+ proves (17). This is an actual simplification of the
leading passive transport to finitely many meridional forward solves.
There is no assertion that the resulting real number is positive.
The exact ε retains all three physical coefficients and all errors.

The positive high-mode statement (20) has a different scope. If A had
no azimuthal modes beyond N, the corresponding projection of its
outgoing field would have zero full far field. Uniqueness would make
that field zero on G_B0. Its distributional Dirichlet trace would then
vanish. The physical-area trace of the Poisson combination is
-Jq0(y)(δ_y-δ_Ty)/2; its azimuthal coefficient at every odd m is a
nonzero multiple of exp(-imπ) times the point measure at θ*+π.
Thus it has nonzero coefficients for arbitrarily large odd m, a
contradiction. This distributional trace is just the defining Poisson
boundary operator, not a new physical source. Parseval and Π_>N V=0
prove the inequality in (20).

This qualitative tail does not truncate any exact physical response.
The source grid, shifted deletion, real row perturbations, individual
apertures, background and arbitrary fixed routes have their own angular
modes. The moved graph is also not a bandlimited scattering solution;
products in successive shape derivatives generate new frequencies.
Neither a finite input band nor the atom's singular boundary trace
gives a sign to the finite-h angular contractions.

## 8. Full optical and Schur laws do not provide the missing sign

The exact single-body law from native a29 P2, based on edce, is
Im F_E(d)=γ||F_E||₀² for every actual original-plane body in the
smooth graph neighborhood. Subtraction for B0 and D gives

 Im r0(d)-2γ(r0,F_B0)₀=-γ||r0||₀².

F_B0 is axisymmetric and a smooth T-odd angular field vanishes at d.
Thus the left side depends only on r0^+, proving the first identity
in (18). Differentiate the same single-body law in the two straight
normal-graph directions f,g0. Its first derivatives are -V,-H and
its mixed second derivative is -B. The result is
ℓ_0(-B)=2γ(V,H)₀, proving the second identity in (18).

These are real scalar constraints on r0^+ and B separately. They are
not an identity for their mutual real pairing. A useful reformulation
would require an additional source-specific relation between those two
vectors, rather than just the optical functional of each. We have not
derived such a relation. In particular neither optical theorem turns
the mixed outgoing DtN in (11) into a positive real form.

Likewise b̂_h=(A_n-ikĜ_h)ĉ_h and A_n real symmetric imply
Im(b̂_h*ĉ_h)=kĉ_h*Ĝ_hĉ_h. This is (19). The measured contraction in
(9), or the analogous k_B contraction from (17), uses a different
complex test row. No equation identifies that row with a multiple of
conjugate(b̂_h) having the required imaginary phase.

Here is the promised exact algebraic test of that proposed inference.
It is NOT a realization by a CB body or a change to the frozen source.
Take d=e3 and real orthonormal ordinary radiation columns

 F1(ω)=1/√(4π), F2(ω)=√(3/(4π))ω1,
 F3(ω)=√(3/(4π))ω2.

Then G=I3, the linked evaluation load is b=4πF(-d)=(b0,0,0)^t
with b0=2√π, and all three columns are retained. For real t and fixed
u≠0 put

 A(t)=[[0,t,u],[t,0,0],[u,0,0]], D_t=k²+t²+u²,
 c(t)=b0/D_t (ik,t,u)^t.                               (P12)

Multiplication gives (A(t)-ikI)c(t)=b. The third coefficient is nonzero,
and Im(b*c)=k||c||²=kb0²/D_t>0. For the odd test Htest=F2/(4π),
the full-FF4 test row satisfies <Htest,4πF_j>=δ_2j. Consequently

 Re Σ_j <Htest,4πF_j>c_j(t)=b0t/D_t,

which takes either sign. Thus full positive Gram, genuine linked
evaluation load, real symmetric Schur matrix, odd test, and nonzero
third coefficient do not algebraically sign a different real test
contraction. The actual ac6 interpolation matrix, Poisson columns,
geometry and parameter predicates are not realized by this diagnostic;
no physical impossibility or actual negative moment follows from it.

This countertest addresses only the proposed passivity shortcut. It
does not refute an additional identity special to the exact frozen
fields. Such an identity is precisely what this bounded attempt did
not obtain.

## 9. Audit of the old qualifications and the stopping point

The native initial gap condition is C_Zδ≤z/8. The old source choices
give ||ε_obs||Yplus≤s²ellη/16. By P1,

 (C_Rs³+Eplus_nat)/(s²δ)≤ellη/(16δ)
                       =Aδv/16≤9z/128.                (P13)

These are full-X/Yplus source reserves. Even after the parity gain,
using them in the angular gap/discrepancy test only gives a bound
proportional to z||H||₀. No inequality in these qualifications compares
it with m². We do not repeat the R8 frequency-scaling diagnostic or
mistake that lack of a scalar comparison for a physical failure.

The finite Fourier argument supplies an actual positive tail but no
paid error bound relative to that tail. The mixed-DtN argument supplies
(11), (16), (17), with all passive contributions intact, but no sign or
useful angular domination. The full optical and Schur laws supply
(18), (19), which constrain different contractions. Thus two direct
attempts have been carried through: parity/forward Hessian reduction,
and Fourier/passivity evaluation. Their common missing input is the
same SOURCE-SPECIFIC real angular comparison, now explicitly located.

For this test, it would suffice to establish on the unchanged member

 E_gap+E_disc+E_fin+a(B,r0^+)₀ > -s²δM+Pbound.           (P14)

P5, (16), (17) and the actual kernel derivatives identify the quantities
to evaluate or dominate. Writing (P14) is not a proof of it. If only
absolute bounds are used, the sharper source-specific versions must
be proved for the actual angular kernels and original nat moduli; no
reselected δ,n,h or enlarged-modulus old qualification is available.

If (P14) held, (14) would make I_a positive and physical-area
Cauchy–Schwarz in (P3) would give the stated normalized divisor bound.
Native a29 could then be used at its conditional scope. At present
neither this premise nor the exact sign of I_a is known.

The assignment explicitly asks for a bounded stop when the old
qualifications do not supply the relation. We return that result now.
The finite Fourier and parity reductions are available for an eventual
certified evaluation, but another generic test or larger finite upper
bound would repeat this unpaid input. No conclusion about the best
physical price, the existence of a stationary density, or the original
CB target follows from this bounded failure.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Result of the bounded frozen signed-Gram probe

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
Route worth continuing with the SAME certificates alone: **no**.
An actual source-specific bound or certified evaluation remains possible
but has not been obtained. No physical impossibility is asserted.

The same R8 test, same actual κ=a/(s²δ), and unchanged ac6 member have
an exact parity-resolved identity

 (2γ)^-1∫b_a g_a dS
 =s²δM+E_gap+E_disc+E_fin+a(B,r0^+)₀+Rpar,

where M≥7||A-κV||₀²/8>0 and

 B=-T_0[fΛ0(q0g0)+g0Λ0(q0f)+ℋfg0q0].

Parity removes the order-a² path contribution in the old odd test.
The remaining path terms are bounded at order a³. The odd part of the
test transport starts at a²; its even part starts at aB and pairs with
the COMPLETE even source. Physical-L¹ kernel bounds make these estimates
independent of the test's concentration derivatives. All physical Cj/Hj
test prices are still present.

The axisymmetric passive part of (B,r0^+)₀ reduces exactly to finitely
many meridional Fourier solves determined by the frozen polynomial f.
The atom's high azimuthal tail also gives strict Gram independence.
Neither calculation evaluates a useful sign or error-to-margin ratio
on this frozen member. The full physical source is not bandlimited.

The physical optical laws constrain ℓ_0(r0^+) and ℓ_0(B), not their
mutual angular pairing. The full linked Schur law constrains the
imaginary quadratic contraction Im(b̂_h*ĉ_h), not the signed real
aperture/test contraction. An exact three-column algebraic diagnostic
retains the linked evaluation load, G>0, odd test and nonzero third
coefficient while giving either real sign. It refutes only that proposed
algebraic inference; it does not realize or alter a physical CB body.

The first unpaid relation is an actual bound/evaluation of

 E_gap+E_disc+E_fin+a(B,r0^+)₀

against -s²δM+Pbound, with Pbound given in S15. The passive source,
background, all complex mass/spread errors, full three coefficients,
full Gram/load, six roots and shifted O(s³) term are retained. Only
Δ_b,nat,Δ_G,nat,e_c,nat,Eplus_nat enter already paid qualifications;
no larger replacement modulus inherits an old h threshold.

This resolves the assigned bounded diagnostic: the available old
qualifications and inspected exact identities do not pay the sign.
It does not resolve b_a≠0, a useful normalized divisor, raw occupancy,
nonlinear affordability, renewal or the exact original CB target.
The reduction is new; merely restating its final conditional inequality
is explicitly not counted as an evaluated D_test.

Recommendation: park further same-certificate Gram/moment probes. Reopen
this frozen route only for the displayed source-specific angular estimate
or a certified evaluation of its actual forward data. New-initial optical
qualification belongs to a different member and cannot be imported here.
No gate, new actor, physical move, reselection or automatic successor.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Exact reading, native scope and preservation ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Retrieval, reading, author derivation and verifier acceptance are distinct.

TASK.md was read first and reread after proof drafting; it remains R9.
The controlling exact task asks to stop after a bounded attempt if the
old qualifications supply no relation paying the frozen signed margin.
Its common contract says "No fact_submit/gate" and forbids private-memory
reads, new actors, Goal calls, physical reselection and an automatic
successor. Those specific instructions govern this return. No approval
or new gate was requested. Reasoning is preserved in this public packet,
not copied out of any worker-private memory.

Read this round: complete project PROBLEM.md; current GUIDANCE.md first
100 lines; OPERATOR.md first70 lines; complete activation
PARALLEL24_COMMON.md and INTERFACE.md; complete pinned
materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/
dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md;
SOURCE_INDEX.md first75 lines and complete READING_LEDGER.json.
The current common correction preserving ORIGINAL Δ_b,nat,Δ_G,nat,
e_c,nat,Eplus_nat was read and is implemented explicitly in S7.
Long historical guidance and every linked historical paper were not
newly read. No source or private-home directory scan was used.

Public continuity: complete R8 S/P and its result, source/cost/parameter,
self-audit/state/native-binding material were consulted through its
whole native GM entry and public files; complete natural report
worker_report/closureadjoint/20261023T152653Z.md was read. Complete R7
S/P/RESULT and SOURCE_LEDGER were read, as was R6 SOURCE_LEDGER.
These are public author packets, never correctness premises.
R8's existing test and its stated open comparison are preserved.
R7's projected-target reserve comparison is not re-proved as new output.

GM and fact searches preceded proof, including old frozen Gram/source
errors, the current strong-range scope, parity/mixed-Hessian candidates
and verification-kind recall. No returned accepted fact supplied the
new angular comparison. New-initial closurephase R6 and stage11r2b R53
appeared as AUTHOR search summaries; their proofs were not read or used.
Their changed initial hypotheses are not granted to this frozen member.

Fresh fact_get(with_proof=true) retrieved the following five complete
native objects. All ten statement/proof strings were compared against
the preserved public R8 native snapshots and agree with at most one
added terminal LF. NATIVE_BINDINGS.json records the comparisons. This
retrieval does not claim a full personal reread of every long proof.

| fact_id | Personally read carrying scope this round | Use |
|---|---|---|
| ac6edaca56e3ddfa | Complete statement; proof §§3–4, 5.2–5.4, 8.1–8.2 | Actual odd Fourier f, old gap/source qualifications, full mixed forward inverse, executed first path and exact original nat moduli |
| a29d2dae13ff679c | Statement §§1–3 through all-dual formula; complete proof §2 | Actual b, full-area test pairing, exact raw strong-X criterion, full optical theorem. No new range or Runge proof is claimed |
| 9c6765dbbdd8695f | Proof Part I §§1–2; singularity as stated/read in native ac6 P3; relevant proof headings searched | Complete normal shape derivative, material normal convention, physical-area Poisson/FF4 covariance, outgoing uniqueness and smooth kernel. Generic transversality is not used |
| affc6ad13adab66d | Proof interpolation passage in §3, complete §4 and §6 | Same-root full aperture/background source, linked original load, all Gram coefficients, shifted O(s³) and unaltered native moduli |
| edce6d1507222d53 | Complete native retrieval; carrying optical/Green scope through accepted a29 P2 and native9c | Original-plane complete FF4 law and normalization. No fresh reread of its entire rotational source theorem is claimed |

The new parity identities, full mixed derivative, kernel derivative
recurrence, cubic old-test path gain, passive finite Fourier reduction,
optical derivative audit and algebraic sign diagnostic are internal to
this ONE proof. R8 is not cited as a mathematical predecessor.

Skills read at their developer-declared paths: query-memory,
obtain-immediate-conclusions, direct-proving, construct-counterexamples,
identify-key-failures. The author derivation and common failure diagnosis
are recorded in the whole proof_attempt; no independent fact is claimed.
No new external result is invoked. No mathematical computation was needed.
Text comparisons, SHA-256 checks and file generation are documentary
operations, not numerical evidence for the mathematics.

Preservation checks: all 24 R8 payload/checkpoint checks, all20 R7 and
all19 R6 payload checks passed from their correct packet directories.
No previous packet was edited. These outputs are preserved in the R9
INTEGRITY_LOG.json. Task reread confirmed no steering change during this
bounded return.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN COST_LEDGER.md -->

# Source, angular-error and parameter-cost ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Definition and retained scope | Paid statement | Missing payment |
|---|---|---|---|
| A,V,G,m,κ | Complete angular FF4 of native atom and frozen Fourier response | Gram positive; actual κ in [75/448,153/448] | No useful angular error-to-margin ratio |
| g0,g_a | SAME R8 physical-area test; actual normal transport | Same-test Cj/Hj costs and L¹ mass B1≤J+κ||f||L¹ | No physical actuator used |
| σ | Analytical concentration scale from m_* and kernel Lipschitz constant | Positive fixed scale; M≥7m²/8 | Not a physical channel or a new f |
| C_j^K, j=1,2,3 | Actual full pulled angular kernel derivatives, S12/P9–P10 | Finite; H derivatives cost C_j^K B1 | No new smallness threshold is paid by finiteness |
| B=H'_0 | Complete mixed normal-graph Hessian, S11 | Two ordered outgoing DtN terms plus curvature, even parity | No sign against the complete even residual |
| α, βa | Odd/even transport remainders | a² C_2^K B1/2; a³ C_3^K B1/6 | Exact r^-,r^+ factors remain |
| P^-,P^+ | Actual integrated outer response in both parity sectors | a³ C_2^K F1/6; a² C_1^K F1/2 | Their signed pairings are not dropped |
| Rpar | S13 exact four-term remainder | Angular-only Pbound in S15 | Pbound vs s²δM remains unproved |
| Passive source | ρδ E_Cg, with native load/full Gram derivative defining ρδ | Retained in r0^+, S17 and all r^+ remainders | No assumption that ρδ is bounded or its contraction favorable |
| Finite Fourier reduction | Π_0B in S16 | Finitely many exact meridional solves; same f,g0 | Forward values/sign not evaluated |
| Atomic high modes | Π_(|m|>N)A | Strictly positive tail by physical Poisson trace | No lower bound relative to actual projected errors |
| Gap error | E_gap of S8 | Native C_Zδ≤z/8; exact angular contraction kept | Native bound uses z, not the needed angular margin |
| Model error | E_disc, including shifted deletion/passivity/feedback/real perturbations | C_Rs³, at the old finite n | No s⁴ replacement or new n |
| Finite-h error | S9/P4–P5 | Every complex aperture mass and spread, background and 3 coefficients | Exact real sign unproved |
| Δ_b,nat, Δ_G,nat | Original suprema of ACTUAL linked load/full Gram errors | Old native h thresholds apply to these quantities | Larger replacements do not inherit those thresholds |
| e_c,nat | 2(Δ_b,nat+kΔ_G,nat C_c)/(kg_K) | Full matrix bound, including actual third coefficient | No deletion of cross terms |
| Eplus_nat | Native complete background/column/coefficient sum S7 | Old source qualification | No differentiation or angular relative-error upgrade |
| Optical laws | S18 for actual fields; S19 for full Schur coefficients | Exact scalar identities | They constrain different contractions from S14 |
| Normalized divisor | Conditional bound following S21 | Follows if S21 is proved | S21 is not occupied |
| Native a29 consumer | Raw strong-X criterion and conditional price | Accepted at its exact scope | Actual b≠0 and useful physical realization still unpaid |

The sharp finite-h scalar bound is

 dtest=√3(K_H0 e_mass+K_H1 d_ap M_TV),
 |E_fin|≤C_bg K_H0 h³+dtest C_c+(||h_test||+dtest)e_c,nat.

Here K_H0,K_H1 are the complete scalar-kernel magnitude/Lipschitz bounds
and h_test,j=Σ_p r_pj k_H(y_p). They depend on the actual angular test;
replacing them by ||H||₀ times old Yplus majorants is allowed as an
upper estimate, but gives no positive sign. Every sum runs over the
full physical source, including the third column.

The new C_j^K are forward constants from the existing full outer inverse,
indexed Green loads, complete collar regularity and physical area/normal
factors. Their fixed-f dependence is explicit in the recurrence P9.
The concentrated test enters only through B1 in these kernel estimates.
Its physical Cj/Hj norms still have the powers of σ stated in S4.

No total error upper bound is interpreted as a necessary physical price.
Failure to certify S21 does not show that its exact left side is negative,
that b_a vanishes, or that another allowed correction cannot be afforded.
No same-state numerical enclosure was available, and none was fabricated.

<!-- END COST_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED_PARTIAL",
  "round": "R9",
  "frozen_physical_data": ["k", "d", "unit p", "B0", "theta_*", "f", "Fourier order N", "delta", "finite even n", "s=2pi/n", "positive h", "all rows and routes", "A_n", "all three columns", "six roots", "D", "spent amplitude a", "executed path", "X", "Yplus"],
  "test_data": "Same R8 analytical beta/sigma0/C_at rule; sigma determined by the actual Gram; g0=zeta_sigma-kappa f. No physical reselection.",
  "derived": [
    {"quantity": "kappa", "definition": "a/(s^2 delta)", "range": "[75/448,153/448]", "selected": false},
    {"quantity": "m_*,m,M", "definition": "Actual angular Gram compact minimum, norm and signed test margin", "paid": "m>=m_*>0, M>=7m^2/8", "unpaid": "useful error-to-margin comparison"},
    {"quantity": "B", "definition": "H'_0, exact complete mixed shape derivative S11", "paid": "even parity and explicit outgoing DtN formula", "unpaid": "sign of (B,r0^+)"},
    {"quantity": "C_j^K", "definition": "suprema of actual angular kernel derivatives j=1,2,3 on [-a,a]", "paid": "finite by complete inverse recurrence", "unpaid": "smallness relative to Gram margin"},
    {"quantity": "Pbound", "definition": "S15 angular/L1 parity remainder", "paid": "absolute remainder bound", "unpaid": "S21"},
    {"quantity": "Pi_0 B", "definition": "finite frozen-f meridional contraction S16", "paid": "exact reduction", "unpaid": "forward value and sign"},
    {"quantity": "Eplus_nat", "definition": "original complete source modulus S7", "paid": "original old-h qualification only", "replacement_envelopes_inherit_qualification": false}
  ],
  "selection_order": "All physical data are already frozen. The same analytical test is reconstructed from its actual Gram. The remaining quantities are derived forward responses and errors, not new smallness selections.",
  "unpaid": ["S21 or exact I_a>0", "actual b_a nonvanishing", "useful normalized divisor", "physical nonlinear affordability", "renewal", "exact original CB pair"],
  "quantifier": "One unchanged positive-h member; every fixed j test price belongs to the same smooth test. No uniform claim over n,h,frequency or repeated states.",
  "stop_rule": "Bounded R9 task exhausted when no occupied angular source/mixed-derivative comparison follows from the old qualifications. No automatic successor."
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SELF_AUDIT.md -->

# Whole-object self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author audit, not an independent verification verdict.

1. The native ac6 physical member, κ, original f and all source parameters
   stay fixed. The existing R8 test is reconstructed internally; no second
   generic family or favorable new physical choice is introduced.
2. The Gram positivity proof uses the actual point/smooth singularity.
   It is not inferred from a full-X angle. The positive Fourier tail is
   qualitative; no useful angular lower fraction is asserted.
3. Negative-u outer graphs are only an exact reflection device inside the
   old symmetric graph neighborhood. No negative physical step, new pair
   qualification, or reflected D is used.
4. The complete kernel carries physical j_u, actual c_u,q_u and Q_u.
   Its derivative bounds use L¹ test mass, while physical derivative prices
   remain separate and explicit. Third parameter derivatives follow from
   the full inverse recurrence and collar equations, not C0 source limits.
5. The mixed shape derivative has both ordered DtN products and curvature.
   Its sign is checked by differentiating the full boundary equation and
   the physical optical theorem. No real-part-only DtN is substituted.
6. The tested path gains cubic order by parity, but even-source transport
   survives as a(B,r0^+)₀. S17 and the remainder retain the full passive
   source, physical errors and actual third coefficient.
7. The finite Fourier simplification concerns only Π_0B's pairing with the
   axisymmetric passive source. It does not truncate the actual source,
   the FF4 norm or the moved scattering solution.
8. The exact source retains complex aperture masses and spread, full load,
   full Gram, all six roots and background. The finite-model remainder is
   O(s³), including the shifted node. No physical source is freely chosen.
9. Only the original actual nat load/Gram moduli enter the paid h tests.
   No larger kernel envelope inherits those tests by a notation change.
10. The three-column sign diagnostic is explicitly algebraic. It preserves
    its declared load/Gram/test/third-coefficient assumptions, but does not
    claim the exact ac6 interpolation/source/geometry predicates. Its
    conclusion cannot be used to assert a physical negative result.
11. S21 is not called evaluated or occupied. The new content is the exact
    parity/Hessian reduction and finite passive-mode formula; its signed
    forward values remain unknown.
12. No b=0 conclusion follows from one zero test. No source error upper
    majorant is a lower bound on the best physical cost. There is no claim
    of b≠0, useful divisor, raw occupancy, physical affordability or endpoint.
13. No external paper, free incoming extension, inward continuation of B_a,
    extra illumination, q division or removed shell resonance enters.
14. No fact_submit, Goal call, new actor, physical change, mathematical
    computation, private-memory read, external publication or automatic
    successor occurred. The current task's bounded-stop instruction is
    respected; the main problem remains open.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "round": "R9",
  "status": "AUTHOR_UNVERIFIED_PARTIAL_BOUNDED_RETURN",
  "fact_id": null,
  "plan_id": "4e62ebd97961c3fd",
  "new_content": [
    "same-test parity-resolved full source/path/move identity",
    "complete mixed outgoing DtN expression for the surviving even transport",
    "cubic old-odd-test path bound with L1 kernel prices",
    "finite meridional Fourier reduction of the full leading passive contraction",
    "exact physical optical-law derivative and linked-load sign diagnostic",
    "precise source-specific angular relation still missing"
  ],
  "not_established": ["occupied frozen optical sign", "b_a nonzero", "raw occupancy", "useful divisor", "physical affordability", "renewal", "exact CB pair"],
  "route_worth_continuing": "no",
  "route_scope": "Repeating Gram/moment/passivity manipulations under the same old certificates; an independent source-specific estimate or certified evaluation remains a possible different input.",
  "next_step": "Park same-certificate probes. Reopen only to prove/evaluate S21 on the unchanged member; do not import new-initial qualification.",
  "fact_submit_calls": 0,
  "goal_calls": 0,
  "new_actors": 0,
  "mathematical_computations": 0,
  "physical_reselections": 0,
  "automatic_successor": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  ac6["native ac6: frozen source, f, executed path and old budgets"] --> R9["R9 WHOLE AUTHOR: parity, full mixed derivative and signed source audit"]
  a29["native a29: actual density, optical law and conditional strong range"] --> R9
  n9c["native 9c: complete inverse, kernel and material shape derivative"] --> R9
  affc["native affc: 3-column source, linked load, Gram and original errors"] --> R9
  edce["native edce via native consumers: complete unit-plane FF4 law"] --> R9
  R9 --> gap["UNPAID: actual source/mixed-derivative angular domination S21"]
  gap --> conditional["Only if paid: positive divisor and a29 conditional consumer"]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_BINDINGS.json -->

{
  "execution_backend": "PHAROS",
  "note": "Fresh fact_get(with_proof=true), byte-text comparison against the preserved public R8 native snapshots; retrieval and personally read scope are distinct.",
  "bindings": [
    {
      "id": "ac6edaca56e3ddfa",
      "field": "statement",
      "path": "optical_gram_round8/native/ac6edaca56e3ddfa.statement.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 12844,
      "local_chars": 12845,
      "exit_code": 0
    },
    {
      "id": "ac6edaca56e3ddfa",
      "field": "proof",
      "path": "optical_gram_round8/native/ac6edaca56e3ddfa.proof.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 47113,
      "local_chars": 47114,
      "exit_code": 0
    },
    {
      "id": "a29d2dae13ff679c",
      "field": "statement",
      "path": "optical_gram_round8/native/a29d2dae13ff679c.statement.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 13496,
      "local_chars": 13497,
      "exit_code": 0
    },
    {
      "id": "a29d2dae13ff679c",
      "field": "proof",
      "path": "optical_gram_round8/native/a29d2dae13ff679c.proof.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 42341,
      "local_chars": 42342,
      "exit_code": 0
    },
    {
      "id": "9c6765dbbdd8695f",
      "field": "statement",
      "path": "optical_gram_round8/native/9c6765dbbdd8695f.statement.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 5278,
      "local_chars": 5279,
      "exit_code": 0
    },
    {
      "id": "9c6765dbbdd8695f",
      "field": "proof",
      "path": "optical_gram_round8/native/9c6765dbbdd8695f.proof.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 146436,
      "local_chars": 146437,
      "exit_code": 0
    },
    {
      "id": "edce6d1507222d53",
      "field": "statement",
      "path": "optical_gram_round8/native/edce6d1507222d53.statement.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 14212,
      "local_chars": 14213,
      "exit_code": 0
    },
    {
      "id": "edce6d1507222d53",
      "field": "proof",
      "path": "optical_gram_round8/native/edce6d1507222d53.proof.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 46063,
      "local_chars": 46064,
      "exit_code": 0
    },
    {
      "id": "affc6ad13adab66d",
      "field": "statement",
      "path": "optical_gram_round8/native/affc6ad13adab66d.statement.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 15355,
      "local_chars": 15356,
      "exit_code": 0
    },
    {
      "id": "affc6ad13adab66d",
      "field": "proof",
      "path": "optical_gram_round8/native/affc6ad13adab66d.proof.md",
      "exact_or_one_added_terminal_lf": true,
      "native_chars": 46126,
      "local_chars": 46127,
      "exit_code": 0
    }
  ]
}

<!-- END NATIVE_BINDINGS.json -->

<!-- BEGIN INTEGRITY_LOG.json -->

{
  "execution_backend": "PHAROS",
  "kind": "documentary_integrity_not_mathematical_verification",
  "checks": [
    {
      "packet": "optical_gram_round8",
      "status": "fulfilled",
      "result": {
        "chunk_id": "3ca544",
        "wall_time_seconds": 0.000003221,
        "exit_code": 0,
        "original_token_count": 164,
        "output": "WHOLE.md: OK\nS.md: OK\nP.md: OK\nRESULT.md: OK\nSOURCE_LEDGER.md: OK\nCOST_LEDGER.md: OK\nPARAMETER_LEDGER.json: OK\nSELF_AUDIT.md: OK\nSTATE_DELTA.json: OK\nDEPENDENCY_GRAPH.mmd: OK\nNATIVE_BINDINGS.json: OK\nINTEGRITY_LOG.txt: OK\nnative/9c6765dbbdd8695f.proof.md: OK\nnative/9c6765dbbdd8695f.statement.md: OK\nnative/a29d2dae13ff679c.proof.md: OK\nnative/a29d2dae13ff679c.statement.md: OK\nnative/ac6edaca56e3ddfa.proof.md: OK\nnative/ac6edaca56e3ddfa.statement.md: OK\nnative/affc6ad13adab66d.proof.md: OK\nnative/affc6ad13adab66d.statement.md: OK\nnative/edce6d1507222d53.proof.md: OK\nnative/edce6d1507222d53.statement.md: OK\nGM_READBACK.json: OK\nGM_BINDING.json: OK\n"
      }
    },
    {
      "packet": "optical_projection_round7",
      "status": "fulfilled",
      "result": {
        "chunk_id": "c4e2c7",
        "wall_time_seconds": 0.000002586,
        "exit_code": 0,
        "original_token_count": 135,
        "output": "WHOLE.md: OK\nS.md: OK\nP.md: OK\nRESULT.md: OK\nCOST_LEDGER.md: OK\nSOURCE_LEDGER.md: OK\nSELF_AUDIT.md: OK\nPARAMETER_LEDGER.json: OK\nSTATE_DELTA.json: OK\nDEPENDENCY_GRAPH.mmd: OK\nNATIVE_BINDINGS.json: OK\nnative/9c6765dbbdd8695f.proof.md: OK\nnative/9c6765dbbdd8695f.statement.md: OK\nnative/ac6edaca56e3ddfa.proof.md: OK\nnative/ac6edaca56e3ddfa.statement.md: OK\nnative/affc6ad13adab66d.proof.md: OK\nnative/affc6ad13adab66d.statement.md: OK\nnative/edce6d1507222d53.proof.md: OK\nnative/edce6d1507222d53.statement.md: OK\nleads/budgetR3_whole.md: OK\n"
      }
    },
    {
      "packet": "actual_adjoint_round6",
      "status": "fulfilled",
      "result": {
        "chunk_id": "74bbf2",
        "wall_time_seconds": 0.000002612,
        "exit_code": 0,
        "original_token_count": 121,
        "output": "S.md: OK\nP.md: OK\nRESULT.md: OK\nCOST_LEDGER.md: OK\nSOURCE_LEDGER.md: OK\nPARAMETER_LEDGER.json: OK\nSELF_AUDIT.md: OK\nSTATE_DELTA.json: OK\nDEPENDENCY_GRAPH.mmd: OK\nNATIVE_BINDINGS.json: OK\nWHOLE.md: OK\nnative/ac6edaca56e3ddfa.statement.md: OK\nnative/ac6edaca56e3ddfa.proof.md: OK\nnative/9c6765dbbdd8695f.statement.md: OK\nnative/9c6765dbbdd8695f.proof.md: OK\nnative/edce6d1507222d53.statement.md: OK\nnative/edce6d1507222d53.proof.md: OK\nleads/R49_whole.md: OK\nleads/priceR4_whole.md: OK\n"
      }
    }
  ]
}

<!-- END INTEGRITY_LOG.json -->
