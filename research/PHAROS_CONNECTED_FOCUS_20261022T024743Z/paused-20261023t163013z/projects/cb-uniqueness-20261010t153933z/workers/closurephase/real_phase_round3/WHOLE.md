# Complete closurephase R3 author packet

AUTHOR_RESEARCH_UNVERIFIED. execution_backend: PHAROS.
One whole proof/diagnosis. No fact_submit or mathematical verification.

<!-- BEGIN S.md -->

# Conserved inner current: actual error comparison and cubic outer repair

execution_backend: PHAROS. Worker closurephase, bounded continuation R3.
Status: AUTHOR_RESEARCH_UNVERIFIED. No native submission is authorized.
This statement, its proof and source reconstruction are one author object.
The current question is NOT settled by the displayed conservation formula.

## Fixed objects and declared prices

Fix the original k>0, d in S² and coefficient-one plane p=exp(ik d.x).
Take exactly the first output (D,B) of native ac6edaca56e3ddfa, with its
already fixed finite n, positive h, six roots, routes and source. Each body
is nonempty, bounded, path connected, with connected compact smooth
embedded one-sided complete boundary and connected own exterior. D is
strictly inside B. Put Γ=∂D, Σ=∂B; ν_D,N point into the own exteriors.
U_D,U_B are the complete original sound-soft total fields. Define

 q_D=∂ν_D U_D, q=∂N U_B, z=-U_D|Σ, c=∂N U_D|Σ,
 H=divΣ N, E_D,E_B=complete outgoing Dirichlet solvers,
 Λ=∂N E_B, T_DB g=(E_D g)|Σ, O_E g=Obs E_E g.

All wall integrals use physical area. The observations are unchanged:
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C), and Yplus has annulus
46/k<|x|<54/k with the same full FF4 component. FF4 is
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2). The inner products are
conjugate-linear first; (.,.)_R denotes their real part. Set

 R=Obs(U_B-U_D)=O_B z, e=||R||X>0, γ=k/(16π²),
 Π=γ||F_R||²L², m=∫Σ|q|²>0, ρ=|q|²/m,
 Φ=-Im(bar q z), Ψ=Φ-Πρ,
 Q=Im(bar z Λz), J_c=Im(z bar c), K=Im(z gradΣ bar z).

K is a real tangential vector field. No phase angle or division by z,q,c
is used. For real smooth normal velocities u=(a,b), define

 C_a=T_DB(q_D a), L u=O_D(q_D a)-O_B(q b).

Fix an integer s≥4. The declared price is ||u||U_s for the real Hilbert
space U_s=H^s(Γ;R)⊕H^s(Σ;R); phase error is in Z_s=H^(s-1)(Σ;R).
The spectral norms of 1-Δ on the fixed physical surfaces are used. The
forward operator spends one derivative. Physical realization additionally
uses p_s=s+8 derivatives in the ordinary C^p_s norm. No finite-loss
right inverse is claimed. The results hold separately for each fixed s;
they do not supply a common infinite-order inverse or uniform h bound.

For comparison define the COMPLETE centered density derivative by

 B_q b=-2Re(bar q Λ(qb))-Hb|q|²,
 β_b=(B_q b-ρ∫ΣB_q b)/m,
 A(a,b)=-Im(bar q C_a)-b Im(bar q Λz)-Im(bar z Λ(qb)),
 A°u=A u-ρ∫ΣA u-Πβ_b.                                      (S1)

All phase derivatives mean the density pulled to fixed Σ, including its
physical area Jacobian. Scalar pullback has a different curvature term.

## Complete current and joint observation linearization

Exterior uniqueness and shell conservation give exactly

 c=q-Λz, J_c=-Ψ+Θ, Θ=Q-Πρ,
 ∫ΣQ=Π, ∫ΣJ_c=∫ΣΨ=∫ΣΘ=0.                              (S2)

The independent material derivatives, including the normal variation, are

 dot z=C_a-bc,
 dot c=-ΛC_a-Hbc+divΣ(b gradΣ z)+k²bz,
 dot dS=Hb dS.                                           (S3)

Thus the complete density derivative is

 A_c(a,b)=I_c a+divΣ(bK),
 I_c a=Im(C_a bar c-z overline(ΛC_a))
      =Im(C_a bar c+bar z ΛC_a).                          (S4)

In particular ∫ΣA_c u=0. The curvature and k² terms cancel for the
specific algebraic reasons proved in P; the full complex outgoing Λ
remains in I_c. The outer column is a differential transport operator,
not the old |ξ|-multiplier with its radiation part omitted.

For a real smooth test ψ, the real transpose is

 g_D[ψ](x)=Im{q_D(x)∫ΣP_D(y,x)
                 [ψ(y)bar c(y)+Λ(ψ bar z)(y)]dS_y},
 g_B[ψ]=-K.gradΣ ψ,
 A_c*ψ=(g_D[ψ],g_B[ψ]).                                  (S5)

It extends distributionally from Z_s' to U_s'. Here P_D is the complete
physical-area Poisson kernel. With t denoting the BILINEAR transpose,

 T_DB^t(bar c+Λbar z)=bar q_D.                            (S6)

Consequently A_c*1=0, and its pairing with the ACTUAL J_c is also zero.
This exact cokernel direction is compatible, not a source separator.

For λ(x)=Re〈Z,x〉X in X', set
 a_E(y)=〈Obs P_E,y,Z〉X. Then a_D=T_DB* a_B, where this * is
the Hermitian trace transpose. The full joint transpose of (A_c,L) is

 (A_c,L)*(ψ,λ)=
 (g_D[ψ]+Re(q_D bar a_D), -K.gradΣψ-Re(q bar a_B)).       (S7)

The formula retains the forced inner observation pullback. A boundary
test ψ has not thereby been granted a bounded master-X lift.

The physical observed derivative is EXACTLY

 L u=O_B dot z-O_B(bΛz).                                (S8)

Its correction term is included in all observation and pairing statements.

## Actual source estimates and comparison of complete correction errors

P reconstructs from the native complete finite source, signed quadrature,
and the actual first-H residual lower bound constants Z_j<∞ satisfying
||z||Cj≤Z_j e for every fixed j. These constants are not ||z||Cj/e
defined after observing the target. All three actual complex coefficients,
Gram/load terms, aperture spreads, complementary field and physical areas
are retained. This gives finite FORWARD-defined T_s,E_s,B_s,M_s such that

 ||Θ||Z_s≤T_s e²,
 ||A_c+A°||U_s→Z_s≤E_s e,
 ||A_c(0,b)||Z_s≤B_s e²||b||Hs,
 ||O_B(bΛz)||X≤M_s e||b||Hs.                            (S9)

These estimates are at the frozen state, with all design/inverse/gap
dependence retained. In particular the last term is O(e²), not zero,
at control cost O(e).

For ANY nonempty subset F of real smooth controls with ||u||U_s≤M e,
including any common additional physical-cost or residual-pairing tests,
define

 d_c(F)=inf_(u∈F)||J_c+A_c u||Z_s,
 d_°(F)=inf_(u∈F)||Ψ+A°u||Z_s.

Then the two ACTUAL source correction errors obey

 |d_c(F)-d_°(F)|≤(T_s+E_s M)e².                         (S10)

The same bound holds for the distances of
(J_c+A_cu,R+Lu) and (-(Ψ+A°u),R+Lu) in Z_s⊕X over F.
Thus this is a comparison of the complete same-control problem, retaining
the original physical residual, not just an identity between sources.
The operator transpose difference satisfies the corresponding bound
||(A_c+A°)*ψ||U_s'≤E_s e||ψ||Z_s'.

At a prescribed actual budget, changing the current can change the
computed error by the displayed quadratic allowance. It supplies neither
control whose error is below that allowance nor an exact range equivalence.
If the actual phase norm is itself O(e²), the allowance can be decisive.
No unspecified smallness of these constants at the frozen e is asserted.

The comparison also survives COMPLETE physical updates. For independent
normal graph heights u=(a,b) in the fixed C^p_s radius constructed in P,
let Jtilde_c,u and Ψtilde_u be the updated actual densities pulled back
from the new outer wall, including area. A finite forward constant N_s
satisfies

 ||Jtilde_c,u+Ψtilde_u||Z_s≤N_s(e+||u||C^p_s)².          (S10b)

Thus the same physical update of cost ≤M_p e changes the interpretation
of its phase error by at most N_s(1+M_p)²e². This bound uses the OLD
e; it asserts no relative source bound by the NEW residual and no renewal.

## Cubic cost of restoring the negative master-X pairing

Let ζ be the CURRENT normal profile of native ac6, namely
ζ(χ_H y)=f(y)ν0(y).N(χ_H y) for its executed outer map χ_H.
Put h0=(0,ζ), V=O_B(qζ), D_R=(R,V)_R. The native actual output
angle gives D_R≥d0 e>0, where d0=η(v0/2)/2 uses the original
positive constants η,v0 of that same instance. Lh0=-V.
Let L_s bound L:U_s→X, and put G_s=B_s||ζ||Hs. For any κ>0 and
any real smooth u define

 t(u)=((R,Lu)_R+κe²)/D_R, u#=u+t(u)h0.                 (S11)

Then, exactly, (R,Lu#)_R=-κe², and

 |t(u)|≤(L_s||u||U_s+κe)/d0,
 ||u#||U_s≤||u||U_s+||h0||U_s(L_s||u||U_s+κe)/d0,
 ||A_cu#-A_cu||Z_s≤(G_s/d0)e²(L_s||u||U_s+κe).         (S12)

For ||u||U_s≤M e the current debit is at most
(G_s/d0)(L_sM+κ)e³. The old centered debit is only bounded
quadratically. For the homogeneous projection P_Ru=u+(R,Lu)_R h0/D_R,

 ||(A_cP_R)*ψ-A_c*ψ||U_s'≤(G_s L_s/d0)e²||ψ||Z_s'.    (S13)

Neither (S11) nor its improved debit supplies the missing u.
Ordinary two-wall nonlinear remainder is still O(||u#||C^p_s²).

There is also a PHYSICAL, finite outer-motion version of the cubic law.
Hold D fixed and let Y_t(y)=y+t b(y)N(y), 0≤t≤1, with
Bcost=||b||C^p_s in the independently specified legal radius of P.
Let J_c,b denote the actual inner current on Y_1(Σ), and let
Jtilde_c,b be its pulled density including area. There is a finite
forward constant H_s, independent of b in that radius, such that

 ||Jtilde_c,b-J_c||Z_s≤H_s Bcost(e+Bcost)².              (S14)

Every fixed C^j geometric, inverse-map, normal, area, regraph and actual
outer-field cost is paid by the complete forward construction in P.
In particular Bcost≤M_p e gives a cubic bound
H_s M_p(1+M_p)²e³. It shows precisely how little a small outer-only
physical correction can change this actual current. A nonzero lower
bound for ||J_c||/e is NOT asserted; no full two-wall obstruction follows.

## Outcome and exact remaining question

This architecture removes the outgoing optical scalar from the density
exactly, improves the pairing-repair phase debit, and replaces the outer
phase column by tangential-current transport. It does NOT supply an
affordable correction for the complete actual J_c. At cost O(e), the
full correction problem agrees with the old centered problem up to the
priced O(e²) allowance (S10). The remaining leading phase burden lies in
the real separated inner transfer; its all-mode source-specific price is
not established here. P tests the outer transport and the full adjoint
directly and records why neither yields a solution or a source-violating
full-map witness. No outer transverse q-zero, constant-phase projection,
missing incident column, shell nonresonance or hypothetical chart is used.

The exact original-CB endpoint, a renewable correction and a finite-loss
full inverse or genuine full-operator actual-target obstruction remain open.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Complete author proof and actual-source diagnosis

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED.
Direct native inputs: ac6edaca56e3ddfa, affc6ad13adab66d,
be009316fe50f7a8, 9c6765dbbdd8695f and edce6d1507222d53.
The old R1/R2 and the three task-named helper reports are method leads.
Every new step needed here is included in this proof; no author finding
is a correctness premise. The no-gate rule prevents native promotion.

## 1. The whole shell and the two different physical maps

Use the objects of S. The open set Ω=B\closure(D) is entirely fluid
for D. Its complete boundary consists of Σ with normal N and Γ with
normal -ν_D. There is no claim that it is fluid for B. The identities
below integrate over every component if Ω is disconnected.

On G_B the difference U_B-U_D is outgoing and has trace z. Complete
exterior uniqueness from native 9c gives U_B-U_D=E_Bz. Taking the
physical normal derivative proves c=q-Λz. No extension of U_B into
its material and no bounded-shell inverse is involved.

For the actual smooth Helmholtz field U_D let
j_D=Im(bar U_D grad U_D). Its divergence is
Im(grad bar U_D.grad U_D+bar U_D ΔU_D)=0 because k is real.
On Γ, U_D=0, so j_D has zero normal flux. On Σ, U_D=-z gives
j_D.N=Im(-bar z c)=Im(z bar c)=J_c, whereas its tangential part
is Im(bar z grad z)=-K. The divergence theorem gives ∫ΣJ_c=0.

The two-outgoing Green identity in native edce, part 1, with both
traces equal to z gives

 2i∫ΣIm(bar z Λz)=2iγ||F_EBz||L²².

Consequently ∫Q=Π. The pointwise computation
Im(z bar c)=Im(z bar q)-Im(z overline(Λz))=-Φ+Q
proves every identity in S2, including ∫Φ=Π and ∫Ψ=0.
The sign is tied to z=-U_D and to material-outward normals.

Native 9c's full fixed-domain argument gives the actual Eulerian
derivatives U_D'=-E_D(q_Da), U_B'=-E_B(qb) for independent real
normal velocities. The master observer lies outside their supports.
Thus R'=L(a,b). At the moving evaluation wall, differentiating -U_D
gives z'=C_a-bc. Since O_D=O_BT_DB by exterior uniqueness,

 L(a,b)=O_B(C_a-qb)
       =O_B(C_a-bc)-O_B(bΛz).

This proves S8. A proof based on O_B z' alone would use the wrong
physical derivative even though it differentiates the correct trace.

## 2. Complete material current derivative, with area and lower terms

The scalar material normal derivative obeys the differentiation identity

 c'=-∂N E_D(q_Da)+b∂NN U_D-gradΣ b.gradΣ U_D.

It follows by differentiating N_t(Y_t)=DΦ_t^-T N/|DΦ_t^-T N|:
N'=-gradΣ b. The first term is -ΛC_a, because E_D(q_Da) is
outgoing on G_B with trace C_a. On Σ, the Helmholtz equation in Fermi
coordinates is ∂NN U_D+Hc+ΔΣ(U_D|Σ)+k²U_D|Σ=0. Since U_D|Σ=-z,

 c'=-ΛC_a-Hbc+b(ΔΣ+k²)z+gradΣ b.gradΣ z.

This is the second formula S3. It includes the normal change, curvature,
tangential Laplacian and wavenumber term. Also (dS)'=Hb dS.

Differentiate J_c dS by the product rule. The term -b c bar c from
z' is real. The term -Hb z bar c from c' cancels the area term
Hb J_c. The k²b z bar z term is real. What remains is

 Im(C_a bar c-z overline(ΛC_a))
       +Im(z divΣ(b gradΣ bar z)).                       (P1)

The last term is divΣ(bK): expanding that divergence adds
b gradΣ z.gradΣ bar z, which is real. This proves S4 with all
lower-order terms accounted for. The scalar current pullback derivative
alone is A_c(a,b)-HbJ_c. Replacing density by scalar would therefore
destroy the conservation statement and the later physical estimate.

If the evaluation wall has an additional tangential velocity τ, the
same normal calculation plus tangential reparameterization gives

 D_material(J_c dS)=[I_c a+divΣ(bK+τJ_c)]dS.            (P2)

For example, the tangential term follows in local coordinates by
differentiating J_c(Y_t) times the area determinant under the surface
flow of τ: it is τ.grad J_c+J_c divτ. No change of incident field
is part of this reparameterization.

## 3. The exact real transpose and its conservation test

For real ψ, use Im(-z overline(ΛC))=Im(bar z ΛC) and the bilinear
transpose symmetry ∫fΛg=∫gΛf from native 9c. Then

 ∫Σψ I_c a=Im∫Σ C_a[ψ bar c+Λ(ψ bar z)].               (P3)

Insert C_a(y)=∫ΓP_D(y,x)q_D(x)a(x)dS_x and interchange the separated
smooth integrals. This is g_D in S5. Surface integration by parts on the
complete closed Σ gives ∫ψ div(bK)=-∫b K.gradψ. These operations
prove S5 first for smooth tests. The fixed-order bounds in §5 imply its
extension by distributional duality to H^(1-s)→H^(-s)⊕H^(-s).

There is a useful exact check on every complex conjugation in P3.
Let g be ANY smooth complex trace on Γ, v=E_Dg, C=T_DBg. Apply
the bilinear Green identity in Ω to v and bar U_D. The outer boundary
term is -bar z ΛC-C bar c; the inner term, with normal -ν_D and
bar U_D=0, is g bar q_D. Hence

 ∫Σ C(bar c+Λbar z)=∫Γg bar q_D.                       (P4)

The bilinear symmetry of Λ proves S6. In particular g=q_Da, a real,
makes the right side ∫a|q_D|² real. Thus ∫I_c a=0; combining with
the outer divergence gives ∫A_cu=0 and A_c*1=0 independently of
differentiating the conservation law. The full radiation contribution
inside Λ is needed for P4; a real principal-symbol replacement need
not satisfy it.

For the joint observation adjoint, any continuous real functional on
the complex Hilbert space X has the representation λ(x)=Re〈Z,x〉X.
Using the physical-area Poisson formula, define
a_E(y)=〈Obs P_E,y,Z〉X. It gives

 λ(O_Eg)=Re∫Γ_E g bar a_E.

Since O_D=O_BT_DB, this forces a_D=T_DB* a_B. Substituting
g=q_Da and g=qb in the actual signed residual derivative proves S7.
All annular Cartesian and far-field angular derivatives of X occur
inside this kernel pairing. This construction starts with an actual
bounded λ. It does not assign an observation lift to arbitrary ψ or
allow one to choose a_D independently of a_B.

## 4. Reconstructing the actual source bound without adopting R2

This section repeats the carrying source argument internally because
the earlier R2 and PriceR3 are unverified. Use native ac6 §§7–8,
affc §§1–2,6, and the original torus/source construction be009.
All parameters below are those of the SAME first-H instance.

Let B0 be the torus of major radius 32/k and minor radius 8/k. Its
paid original-plane continuation is W0. The inward parallel torus Cδ
has wall Γδ and g=W0|Γδ; Eδ is its outgoing Dirichlet solver.
The complete collar Kδ={dist(x,∂B0)≤δ/4} is in the actual fluid
of D and the paid continuation domain. The executed outer evaluation
maps Y_u=Y0+u fν0, 0≤u≤a_H, lie in Kδ. No continuation of the
moved U_B is used here.

Let t_h=h³exp(-μ_ch/h) be the native channel transfer scale. The
three actual lifts w_h,j, ordinary far-field columns F_h, complementary
field v_bg, full Gram G_h and original load b_h satisfy literally

 Z_h=t_h² A_n-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
 Z_h α_h=b_h, U_D=w_h α_h+v_bg.                         (P5)

Set Hhat=w_h/t_h, Fhat=F_h/t_h, Ghat=G_h/t_h²,
bhat=b_h/t_h, c_h=t_h α_h. Then

 c_h=(A_n-ikGhat)^-1 bhat,
 μ_h,j=t_h^-1 TrΓδ(w_h,j)dS,
 ν_bg=TrΓδ(v_bg-U_Cδ)dS,
 Ξ_h=g dS-ν_bg-Σ_(j=1)^3 c_h,j μ_h,j,
 W0-U_D=Eδ Ξ_h.                                      (P6)

The lift and complementary volume forcing cancels in the complete
equation P5. Thus P6 is exact on the exterior of Cδ. No coefficient,
conjugate, physical aperture trace or part of the background is deleted.
For an aperture at endpoint y_p write its exact mass m_pj and spread
σ_pj=μ_h,j|aperture-m_pj δ_y_p. The zero-mass contribution is exactly

 ∫aperture[Pδ,y(x)-Pδ,y_p(x)]dμ_h,j(y),                 (P7)

and is estimated, not set to zero.

For each fixed j let K_j0,K_j1 bound the C^j(Kδ) norm of Pδ,y
and its first source derivative. They are finite independently of the
target norm: the exact kernel is

 Pδ,y(x)=∂ν_y Φ_k(x-y)-Λ_Cδ[Φ_k(x-.)|Γδ](y),
 Φ_k(x)=exp(ik|x|)/(4π|x|).

The two compact sets are separated by at least 3δ/4. Differentiating
the free load, applying the complete outgoing inverse and fixed-wall
collar estimates of native9c, and then surface Sobolev embedding bounds
all required source/observer derivatives. These are forward constants.

Put s0=2π/n, fδ=(Re g,Im g,cosφ), H0=Eδ fδ, c0=(1,i,0)^T.
The raw native grid has rows s0² Jδ(y_p)fδ(y_p). For its
C^j(Kδ)-valued integrand, four periodic integrations by parts give
Fourier coefficients bounded by M_j4(1+|l|²)^-2, l∈Z². This is a
summable sequence. The Fourier series equals the function, since its
Fejér means converge uniformly by continuity and those means share
the coefficients. The shifted n×n rule leaves only l=nq. Therefore

 ||H_raw-H0||Cj≤C_Q M_j4 s0^4.

The total real-row perturbation is ≤s0^8, the deleted row has size
≤V_*s0² with V_*=sup Jδ|fδ|, and the full actual feedback row has
size ≤C_fb s0^8. Consequently, with the finite constants enlarged for
three-column norms and s0≤1,

 ||H_n-H0||Cj≤D_j s0²,
 D_j=C_Q M_j4+K_j0(V_*+1+C_fb).                        (P8)

The same proof in the product of Yplus and the smooth full far-field
norm controlling evaluation at -d gives D_N. On the native source
box define ρsrc(H)=-Im(c0*b(H))/(k||H∞c0||²), b(H)=4πH∞(-d).
Native affc's complete optical/load identity gives ρsrc(H0)=1 and
its denominator stays above ||H0∞c0||²/2. Its full quotient derivative
therefore has a finite bound C_ρ. With c_n=ρsrc(H_n)c0,
3/4<ρsrc(H_n)<5/4, and G_j=||Eδg||Cj,

 ||Eδg-H_n c_n||Cj≤A_j s0²,
 A_j=C_ρ D_N G_j+(5sqrt(2)/4)D_j.                      (P9)

Here ρsrc is a different scalar from the area-normalized ρ in S.

Now transfer the ALREADY PAID positive-h source moduli. Native ac6
provides positive constants K_0^+,K_1^+,H_K,g_K and nonnegative
moduli e_mass,d_ap,M_TV,Δ_b,Δ_G,C_bg,C_c satisfying

 e_H^+=sqrt(3)(K_0^+e_mass+K_1^+d_ap M_TV),
 e_c=2(Δ_b+kΔ_G C_c)/(k g_K),
 Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c
       ≤s0² ell η/32.                                 (P10)

ell>0,η>0 are the frozen leading-observation norm and angle of ac6.
The exact coefficient subtraction is

 c_h-c_n=(A_n-ikGhat)^-1[(bhat-b_n)+ik(Ghat-G_n)c_n].    (P11)

The positive native Gram bound Ghat≥g_K I/2 and the imaginary part
of the full equation give inverse norm ≤2/(k g_K), hence the bound
e_c on ALL three coordinates in P11. These are source moduli, not
the unknown phase being divided by e.

Let H_j be a finite C^j column bound throughout the original source
box, for example K_j0 times the native maximum strength times the sum
of row lengths, with norm equivalence factors included. Put
L_j=max(1,K_j0/K_0^+,K_j1/K_1^+,H_j/H_K). The total-variation
bound, P7 and the actual mass error give
||Hhat-H_n||Cj≤L_j e_H^+. The complete background and P11 give

 ||U_D-[U_Cδ+H_n c_n]||Cj≤L_j Eplus.

Together with P9, this proves

 ||W0-U_D||Cj(Kδ)≤s0² Ztilde_j,
 Ztilde_j=A_j+L_j ell η/32.                            (P12)

For the already executed path, native ac6 gives
e_u≥c_-s0²ell, e0≤c_+s0²ell, a_H≤t0 e0/v0,
t0=1/4, c_+=1+η/16, c_-=(47/64)(1-η/16)>0.
Let C_Yj bound composition by every Y_u, and
W_j=sup_u||fν0.grad W0∘Y_u||Cj. Because W0=0 at u=0,

 ||U_D∘Y_u||Cj
 ≤s0²[C_Yj Ztilde_j+t0 c_+ell W_j/v0]
 ≤Z_j e_u,
 Z_j=[C_Yj Ztilde_j+t0 c_+ell W_j/v0]/(c_-ell).         (P13)

This proves the source estimate required in S on the same instance,
without selecting a smaller h for a larger j. Each constant is finite
for its fixed derivative order and can depend badly on δ,n,h. No
exterior-to-wall inverse was used. The native actual q, physical ζ,
normals and areas have the full fixed-order forward bounds. Finally
m>0: a zero complete q together with the zero trace would force the
actual U_B to vanish by zero extension and Helmholtz continuation,
contradicting its original incident plane plus outgoing scattered field.

## 5. Explicit forward constants for the complete comparison

All constants in this section are fixed BEFORE seeking u. Let r=s-1.
Choose c_s≥1 bounding the finite atlas/Sobolev equivalences, multiplication
by C^s functions, and surface divergence H^s→H^r used below. The
Leibniz rule in each of finitely many charts supplies such a number.
Let λ_s bound Λ:H^s→H^r. From P13, the same source norm at orders
through s+4, the complete Λ bound and Sobolev embedding choose
Zhat_s so that

 ||z||C^(s+2)+||z||H^(s+3)+||Λz||C^s+||Λz||H^r
 ≤Zhat_s e.                                           (P14)

This recipe does not define Zhat_s by the left side divided by e.
Let D_s bound a→C_a:L²(Γ)→H^s(Σ). One explicit finite upper
bound is the sum of L²(Σ×Γ) norms of all y derivatives through s of
P_D(y,x)q_D(x), with the atlas constants. It includes the full inner
inverse and the actual small gap. There is no complex-control extension
in the use of this bound: a is always real.

Let Q_s=||q||C^s, R_s=||ρ||H^r, and let β_s bound the explicit
operator b→β_b:H^s→H^r. To obtain β_s, bound each of
bar qΛ(qb), Hb|q|², its integral, and the factors 1/m and ρ/m
in S1 by the same multiplication, Λ and integral norms. Let L_s
bound L:U_s→X. For example one may use

 L_s²=∫Γ||q_D(x)Obs P_D,x||X²dS_x
          +∫Σ||q(y)Obs P_B,y||X²dS_y,                  (P15)

since H^s dominates L². This retains the complete annular/full-FF4
observer. Its individual columns also bound the full L² far fields.
Let O_s bound O_B:H^s→X by the separated full Poisson kernel.

Multiplication and P14 give
||Q||H^r≤c_s Zhat_s²e² and ||K||C^s≤c_s Zhat_s²e²
after increasing c_s to cover the vector contractions. Thus one can
take T_s=c_s Zhat_s²+γR_s and B_s=c_s² Zhat_s² in S9.
The last estimate S9 holds with M_s=O_s c_s Zhat_s.

We derive the centered operator S1 internally rather than inheriting R1.
Set T=-z=U_D|Σ. The material laws are
T'=-C_a+b(q+ΛT), q'=-Λ(qb)-Hbq, (dS)'=Hb dS.
The product rule for Φ=Im(bar qT) gives A in S1. The curvature
cancels from this density but remains in B_q, the density derivative
of |q|². Differentiation of m and of ΠρdS gives precisely A° in
S1. The optical derivative is

 ∫ΣA u=Π'(u)=2γ Re∫S²F_Lu bar F_R.                    (P16)

Put E=A_c+A°. For the inner component, with
ℓ(a)=∫ΣIm(bar q C_a), the exact expression is

 E(a,0)=Im(-C_a overline(Λz)+bar zΛC_a)+ρℓ(a),
 ℓ(a)=-2γ Re∫S²F_OD(q_Da) bar F_R.                    (P17)

The second formula follows from P16, including its sign. In particular
the scalar term is O(e)||a||, even though q itself need not be small.
Using P14–P15, an upper bound for this column divided by e is

 E_D,s=c_s D_s Zhat_s(1+λ_s)+2γR_s L_s.

For the outer component write
A_Bb=-b Im(bar qΛz)-Im(bar zΛ(qb)). Then exactly

 E(0,b)=div(bK)+A_Bb
       +2γρ Re∫S²F_OB(qb) bar F_R-Πβ_b.                (P18)

Every nonlocal and radiative term is present. Since e<e_*≤1, one
permissible upper bound for this column divided by e is

 E_B,s=B_s e_*+c_s² Q_s Zhat_s
             +c_s² Zhat_s λ_s Q_s+2γR_s L_s+γe_*β_s.

Taking E_s=sqrt(2)(E_D,s+E_B,s) is more than sufficient for S9.
This displays the source, complete inverse, normalization and area
prices. None of these constants is an inverse price for A_c or A°.

For every u in the common feasible set F,

 (J_c+A_cu)+(Ψ+A°u)=Θ+E u,
 ||Θ+E u||Z_s≤(T_s+E_sM)e².                            (P19)

The reverse triangle inequality gives the pointwise difference of the
two phase error norms. Taking infima, first in one direction and then
in the other, proves S10. The same calculation in Z_s⊕X has zero
second component because BOTH problems use exactly R+Lu. It works for
any shared finite smooth-cost and negative-pairing restrictions. It
needs no minimizer, closed-range assertion or new dual lift.

For instance, if one supplied a centered control of cost ≤Me with
phase error δ, the very same control has actual-current error at most
δ+(T_s+E_sM)e², and conversely. A fixed relative improvement transfers
only if this allowance fits the actual margin. We have not proved
such a margin, a positive lower bound for the phase norm, or smallness
of E_s e at this frozen source. Exact solvability can change at the
quadratic scale; S10 makes no claim to exclude that possibility.

## 6. Cubic residual-pairing repair and its finite physical meaning

The actual first-output angle of native ac6 is
(R,V)_R≥(η/2)e||V||X and ||V||X>v0/2. Hence
D_R≥d0 e with d0=ηv0/4. The current ζ includes the physical normal
factor ν0.N. The formula in S11 and Lh0=-V give

 (R,Lu#)_R=(R,Lu)_R-tD_R=-κe².

The Cauchy–Schwarz estimate with P15 proves the scalar/control bounds
S12. Formula S4 is particularly useful here:
A_ch0=div(ζK), so ||A_ch0||Z_s≤G_s e². Multiplication by the
bound for t proves the cubic phase allowance in S12.

The homogeneous P_R satisfies P_R²=P_R, since the functional
χ(u)=(R,Lu)_R has χ(h0)=-D_R. Taking its real transpose gives

 (A_cP_R)*ψ-A_c*ψ=[〈A_ch0,ψ〉/D_R] L*R.

The numerator is at most G_s e²||ψ||, ||L*R||≤L_s e, and
D_R≥d0 e. This proves S13 for every real distributional test in
the declared space. It is a statement about this explicit projection,
not a general near-annihilator price theorem.

The observed correction S8 remains quadratic at O(e) cost, including
after this repair. The cubic CURRENT allowance does not permit dropping
O_B(bΛz), changing the observer, or identifying the optical L² pairing
with the full master-X pairing.

For complete physical realization choose disjoint normal collars of Γ
and Σ, within |x|<44/k, with widths below one eighth of the actual
gap and reaches. Extend each normal height by a fixed real cutoff.
Let E_E,j be its C^j extension bound, with all cutoff/normal/chart
derivatives included. Let K_E be the full outgoing weak inverse norm
for that body. Choose a positive C^p_s radius r_geo satisfying

 E_E,1 r_geo<1/4,
 E_E,0 r_geo<min(collar_width/4,clearance_to_44/k/4),
 (E_D,0+E_B,0)r_geo<gap/4,
 K_E c_E E_E,1 r_geo<1/2.                              (P20)

Here c_E is the full pulled-operator coefficient bound. Also retain
half of the normal-coordinate differential/separation margins defining
the two reaches and the actual marked channel-core clearances. These
are finite positive tests at the frozen n,h; they may impose a very
small r_geo. If current class membership is demanded, additionally
compare each actual strict slack to its independently bounded local
forward Lipschitz constant. No such additional membership is assumed.

The equation x=y-V(x) gives a global ambient inverse when ||DV||<1/4.
The independent maps preserve material, wall and exterior connectedness
and one-sided topology. The separation and channel tests keep all own
fluid branches and positive scales. The physical area and normal are

 N_v∘Φ=F^-T N/|F^-T N|,
 Φ*dS_v=det F |F^-T N|dS, F=I+DV.                      (P21)

The complete weak operator has coefficients det F F^-1F^-T and det F,
the unchanged all-mode outgoing sphere DtN, and the original load.
The last condition in P20 gives inverse norm ≤2K_E. Its parameter
derivatives are controlled by the exact recursion

 A_v ∂^μ U_v=-Σ_(0<ν≤μ) binom(μ,ν)(∂^νA_v)∂^(μ-ν)U_v.
                                                               (P22)

The starting bound is 2K_E||ell_p||. Differentiating the rational
matrix coefficients on ||F-I||≤1/4 supplies finite operator constants.
Applying the native9c collar estimates after tangential difference
quotients, then solving for the highest normal derivative using its
positive coefficient in the equation, gives each fixed spatial order.
This proves actual field/conormal differentiability at the complete
wall and on the evaluation collar; no exterior observation convergence
is substituted for it. Two parameter derivatives of P22, followed by
P21 and the Leibniz rule, give finite constants Q_R,Q_c,s with

 ||R_θ-R-θLu#||X≤Q_R θ²U²,
 ||Jtilde_c,θ-J_c-θA_cu#||Z_s≤Q_c,s θ²U²,
 U=||u#||C^p_s, 0≤θ≤1, θU<r_geo.                      (P23)

All constants retain both inverses, fixed collar widths, actual source
and high-derivative geometry. This general two-wall remainder is
quadratic even when the extra linear pairing-repair debit is cubic.

For completeness, set W=||Lu#||X and
J_R=W²+2(e+W)Q_RU²+Q_R²U^4. Because κ>0 and e>0,
(R,Lu#)_R=-κe² implies W,U,J_R>0. Expanding the FULL squared
residual using P23 gives
||R_θ||X²≤e²-2κθe²+θ²J_R. A sufficient actual positive step is

 θ=min(1,1/(2κ),r_geo/(2U),κe²/J_R).

It yields ||R_θ||X²≤(1-κθ)e²<e². This is a local finite step
for a supplied u; it is not a fixed-factor renewal or an endpoint proof.

Every fixed C^j displacement and path length costs at most the extension
bound times θ||u#||C^j. Inverse derivatives follow by differentiating
Φ∘Φ^-1=I: the highest inverse derivative is -(DΦ∘Φ^-1)^-1
times the finite partition sum of lower inverse derivatives and higher
derivatives of Φ. Since the first inverse norm is ≤4/3, induction
gives finite explicit costs. Differentiating P21 costs one additional
derivative; regraph costs follow from the retained Fermi differential
and separation margins and the same inverse recursion. P22 plus collar
estimates pay complete fields/conormals through heights of order j+6.
All profiles here are smooth. No common high-order smallness or uniform
future-state bound is inferred from the finite list P20.

The same complete forward construction proves S10b without replacing the
physical update by its derivative. Shrink the one C^p_s radius so that
the new m is ≥m/2, using the physical q/area continuity just proved.
The uniform full inverse and collar estimates bound the updated Λ in
the needed finite orders and bound the pulled updated ρ in H^r.
P22 and the evaluation chain rule give

 ||z_u∘Y_u||H^s+||z_u∘Y_u||C^s≤C_s(e+||u||C^p_s),
 ||R_u||X≤C_s(e+||u||C^p_s).

The first estimate combines the OLD source bound P13 with the bounded
change of the actual inner field and the outer evaluation; the second
uses the unchanged observer and full forward derivative. At the updated
pair, the exact identity S2 still reads J_c,u+Ψ_u=Q_u-Π_uρ_u.
Multiplication, the current full Λ bound, Π_u≤γ||R_u||X² and the
bounded physical pullback/area therefore give S10b. These constants
control a fixed small neighborhood from complete inverses; they do not
come from a presumed new residual contraction. In particular division
by a possibly much smaller e_u is not justified.

## 7. Finite outer graphs: the cubic current law is physical

This sharper assertion uses that D stays FIXED. Choose r_geo smaller
if necessary so every Y_t(y)=y+t b(y)N(y) lies in a fixed compact
two-sided evaluation collar in G_D. The actual U_D is smooth there;
let its required C^(p_s+3) norms be bounded using the complete forward
inverse, or P6 and W0 on the smaller continuation collar. These norms
are finite and are not divided by e. For Bcost=||b||C^p_s≤r_geo,
Taylor integration of U_D(Y_t) at t=0, with the full chain rule,
gives uniformly in t

 ||z_t∘Y_t||C^(s+2)≤C_s(e+Bcost),
 ||c_t∘Y_t||C^(s+1)≤C_s.                              (P24)

The first inequality uses P13 for the initial tangential trace and
the ambient normal derivatives of the fixed U_D for the increment.
All induced-metric and pullback constants are bounded by P20–P21.
Therefore

 ||K_t∘Y_t||C^s≤C_s(e+Bcost)²,
 ||J_c,t∘Y_t||C^s≤C_s(e+Bcost).                        (P25)

The physical velocity on Σ_t is W_t(Y_ty)=b(y)N(y). Decompose it
as v_t N_t+τ_t. The normal formula and its derivatives give

 ||v_t∘Y_t||H^s≤C_s Bcost,
 ||τ_t∘Y_t||H^s≤C_s t Bcost².                          (P26)

Indeed N_t∘Y_t-N is O(tBcost) in C^(s+1), and τ_t is b times
the tangential projection of N onto Σ_t. This extra small factor is
essential. The family is an ordinary physical graph, not a pure normal
velocity path in the current coordinates.

Apply P2 with a=0 on Σ_t and pull its complete density to Σ.
In coordinates the pullback of divΣ_t F_t dS_t is
∂_i(J_t F_t^i∘Y_t)dξ, including the actual area and inverse coordinate
matrix. Their derivatives are uniformly bounded by P21. Consequently
P25–P26 and the product/divergence estimates yield

 ||∂t Jtilde_c,t||H^r
 ≤C_s[Bcost(e+Bcost)²+Bcost²(e+Bcost)]
 ≤H_s Bcost(e+Bcost)².                                 (P27)

Integrate from 0 to 1, increasing H_s once, to obtain S14. All
terms in (P27) arose from the actual fixed inner field and the complete
outer surface. The changed outer scattering solution does not enter
J_c itself, but its inverse, observed residual and costs remain as in §6.

If only this outer graph is allowed, the triangle inequality gives the
ACTUAL necessary lower bound

 ||Jtilde_c,b||Z_s≥||J_c||Z_s-H_s Bcost(e+Bcost)².        (P28)

At Bcost≤M_p e it is ||J_c|| minus the stated cubic allowance.
There is no known positive lower bound for ||J_c||/e on this frozen
instance, so (P28) is not promoted to a nonzero actual obstruction.
More importantly, allowing a changes U_D and adds the complete I_c a
term. P28 does not exclude the full operator asked for in TASK.

## 8. Direct attempts to solve the actual correction and their failure tests

The affine full-current target equation is

 I_c a+divΣ(bK)=-J_c.                                  (P29)

It has the exact constant-test compatibility by §3. That is the only
compatibility supplied by the shell integral. We tried two distinct
ways to turn P29 into a source-specific finite-price correction.

First, use the OUTER transport. On a patch where K≠0, its flow
coordinates convert div(bK)=w to a scalar first-order equation along
each flow line. Multiplying by the integrating factor for divK and
integrating determines b after specifying transversal data. This local
procedure retains all derivatives transverse to the flow; it does not
provide a global periodic or zero-point compatibility theorem. The
actual coefficient is O(e²), so S9 also gives the precise necessary
outer-only linear price, when d_c0=||J_c||Z_s>0,

 ||b||Hs≥(1-ε)d_c0/(B_s e²)

for ||J_c+A_c(0,b)||≤εd_c0, 0≤ε<1, provided B_s>0.
If B_s=0 the response is zero and no such strict improvement exists
unless d_c0=0. This is scoped to outer-only controls. Neither the
actual d_c0 nor the global flow compatibility is supplied by the native
inner q_D charts. We have not assumed an outer zero of q or of z.

The fragile inference 'zero mean suffices for transport solvability'
fails even for a nowhere-zero phase-generated vector field: on a flat
two-torus take z(x,y)=exp(ix), so K=(-1,0). The smooth target sin y
has zero mean, but -∂x b=sin y has no periodic solution: integrate
in x. This is only a diagnostic against that inference. It is NOT a
legal original-plane pair, NOT the frozen actual J_c, and NOT a
counterexample to P29 with inner controls. No full obstruction is
drawn from it.

Second, retain BOTH walls and test the complete adjoint. By S5 an
exact annihilator must solve simultaneously

 K.gradψ=0,
 Im{q_D T_DB^t[ψ bar c+Λ(ψ bar z)]}=0 on Γ.             (P30)

Constants satisfy P30 and pair to zero with the source. A test constant
along a local outer flow does not generally satisfy the nonlocal inner
condition. An arbitrary prescribed outer phase multiplier need not
lift to the original master observer; S7 retains the forced inner
component whenever an actual observation functional is used.

For every ψ∈Z_s' and u solving the target to relative ε in the
declared norm, real duality gives, when the numerator is positive,

 ||u||U_s≥[|〈J_c,ψ〉|-ε||J_c||Z_s||ψ||Z_s']
                         /||A_c*ψ||U_s'.             (P31)

The sign of ψ can be reversed to obtain the absolute value. A zero
denominator with positive numerator would be a genuine full-map
obstruction. The known constant test has numerator zero. A norm-one
weakly-null high-frequency sequence has 〈J_c,ψ_j〉→0, so its numerator
is eventually nonpositive at every fixed ε>0 and nonzero actual target.
Thus approximate annihilation without an actual positive source pairing
does not settle the price. No such positive full-map witness emerged.

The corresponding attempted constructive solve uses the smoothing
inner map a→C_a, with the entire Λ term in I_c. A finite selection of
point-spanning real bumps has finite profile costs but does not solve
P29 in H^r or bound its inverse. The transfer kernel is smooth across
the fixed positive gap; raising its forward regularity supplies no lower
bound on its image norm. The quantitative comparison S10 shows that at
O(e) costs this same leading source-price problem was already present
in A°. The cubic outer repair removes no missing all-mode inverse.

One can formulate the exact remaining affordable target as a smooth
u with ||u||U_s≤M e, independently paid C^p_s and all needed finite
geometry norms, and ||J_c+A_cu||Z_s below a prescribed fraction of
||J_c||, or at a demonstrated quadratic allowance. No such u has been
constructed here; M is not being defined by a desired solution. An
independently proved full-map witness violating P31 would also settle
the negative alternative, but has not been found.

The surviving conclusion is precise. Conservation changes the exact
scalar compatibility and gives a smaller debit for outer residual repair.
The complete actual attainable-error comparison, including L, is only
quadratically different. It does not prove exact range equivalence or
rule out a useful mechanism acting at that scale. Further work should
attack the source-specific INNER image in P29 or produce a genuine
test for P30–P31, rather than repeat the optical mean argument. The
original exact CB problem and the renewable finite-price correction
remain open. This is a bounded whole diagnosis, not a success claim.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R3 result and exact limitation

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED.
No fact_submit, no new fact, no verifier verdict, no automatic successor.

The conserved inner-field current has an exact scalar compatibility, but
this round does not obtain the full actual-source correction. The new
quantitative result compares the COMPLETE correction problem at the same
physical controls and costs; it does more than rename the phase.

At the same frozen native ac6 first output, put z=-U_D|Σ,
c=q_B-Λ_Bz and K=Im(z gradΣ bar z). The exact density derivative is

 A_c(a,b)=Im(C_a bar c-z overline(Λ_B C_a))+divΣ(bK).

The whole real transpose and its master-X component are in S5–S7.
The constant test is an exact annihilator and is compatible with the
actual target. Its proof keeps the entire shell and the identity
T_DB^t(bar c+Λ_Bbar z)=bar q_D. No extra illumination, outer q-zero,
shell nonresonance or bounded lift of an arbitrary phase test is assumed.

The complete finite-source reconstruction yields ||z||Cj≤Z_j e on
this same instance. It retains all three actual complex coefficients,
full Gram and load, background, aperture spreads and areas. Consequently
J_c+Ψ=O(e²) and A_c+A°=O(e) as H^s⊕H^s→H^(s-1), for every
fixed s≥4, with explicit forward-defined constants. At a common O(e)
control budget, the infimal ACTUAL phase errors, or the joint phase and
unchanged physical-residual errors, differ by at most a priced O(e²).
The same comparison holds for actual nonlinear updates with C^(s+8)
cost O(e), measured using the old e. It is not a renewed source estimate.

There is a useful improvement in the repair cost. The native current
first-H direction restores (R,Lu)_X,R=-κe² at O(e) cost, with O(e³)
linear current debit instead of the old O(e²) centered debit. Its
residual-neutral projected-adjoint change is O(e²). The physical map
difference -O_B(bΛ_Bz) still costs O(e²) and remains present.

For a genuine outer-only graph of height norm Bcost, the complete pulled
current changes by at most H_s Bcost(e+Bcost)². In particular an O(e)
graph changes this current by only O(e³). This includes physical normal,
area and tangential graph-velocity terms. It is a scoped outer estimate,
not a full two-wall obstruction. Ordinary two-wall Taylor remainder
remains quadratic, and no positive actual lower bound for ||J_c||/e
has been obtained.

Two direct solves were tested. Outer transport needs global compatibility
beyond zero mean and has a coefficient only O(e²). Full adjoint tests
must additionally satisfy the inner nonlocal equation; the known constant
test has zero source pairing, and weakly-null high-frequency tests do not
give a fixed-tolerance price witness. No actual full-map separator and no
source-specific finite-loss inverse was found.

Route worth continuing: uncertain. The change of current has a real
useful cubic repair property, but it does not remove the leading actual
source-price problem. At quadratic scale the two problems can still differ;
exact range equivalence and general impossibility are not claimed. The
next useful target is the actual inner image and price in P29, or a genuine
full-adjoint actual-source witness. Repeating the shell mean or adding a
local point-rank calculation would not settle that target.

The original exact legal distinct CB pair and renewable correction remain
open. Main retains independent whole review and any later gate decision.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_COST_LEDGER.md -->

# Parameter, norm and cost ledger

All new bounds belong to one AUTHOR_RESEARCH_UNVERIFIED packet.
No new seed parameter is selected and no constant is uniform in n,h.

| Quantity | Definition and source | Cost/quantifier retained |
|---|---|---|
| k,d,p | Original k>0,d∈S²,p=exp(ik d.x) | Fixed before geometry; unit coefficient |
| D,B | Actual first output of ac6edaca56e3ddfa | Same finite n, positive h, six roots, all routes and fluid |
| e,R | Actual residual and unchanged full X norm | e>0; no padded error or change of observer |
| U_s,Z_s | H^s⊕H^s real controls, H^(s-1) density error | Every fixed integer s≥4; one forward derivative spent |
| p_s | s+8 | Finite ordinary derivative order used for nonlinear geometry and Taylor |
| Z_j | P13, from signed complete quadrature and native nonnegative source moduli | Source-bound constant is independent of a desired correction; not an unknown target/e ratio |
| K_j0,K_j1 | Full housing Poisson derivatives on the complete separated collar | Retain δ and complete outgoing inverse |
| c_h | (A_n-ikGhat)^-1 bhat | All three actual complex coordinates; exact original load and Gram |
| Ξ_h | g dS-ν_bg-Σ c_h,j μ_h,j | All exact aperture masses/spreads and complementary source |
| λ_s,D_s,L_s,O_s | Full outgoing DtN, separated inner transfer, original residual and outer observation bounds | Retain both full inverses, q_D, q and physical areas; no replacement norm |
| T_s,E_s | P14–P18 forward product and radiation constants | Target difference T_s e² and operator difference E_s e |
| B_s,M_s | P14–P15 product/divergence/observer constants | Outer current response B_s e²||b||Hs; physical-map debit M_s e||b||Hs |
| F | ANY common nonempty smooth feasible set with ||u||U_s≤M e | May retain actual geometry and negative pairing; does not assert an inverse or successful control |
| ζ,h0 | Native transported current profile with ν0.N | Old f or old conormal not substituted |
| d0 | ηv0/4, from native current first-output angle | Positive actual lower bound D_R≥d0e; no angle renewal |
| t(u) | ((R,Lu)_R+κe²)/D_R | At O(e) input cost, O(e) repair height |
| G_s | B_s||ζ||Hs | Current repair debit ≤(G_s/d0)(L_sM+κ)e³ |
| K_D,K_B | Complete weak inverse norms on own exteriors | All sphere modes, all inner walls and resonant complement retained |
| r_geo | P20, reach/channel/Fermi margins, and new m≥m/2 test | One positive finite-order local radius, not an iteration basin |
| Q_R,Q_c,s | Two derivatives of full inverse/normal/area recursions | Ordinary two-wall nonlinear error O(||u||C^p_s²) |
| N_s | Updated full inverse plus old source and physical area | Nonlinear current/centered difference ≤N_s(e+||u||C^p_s)²; old e only |
| H_s | P24–P27, full fixed U_D evaluation collar and graph geometry | Physical outer current change ≤H_s Bcost(e+Bcost)² |
| General C^j costs | Extension, inverse-map partitions, normal/area, regraph and PDE recursion | Separate finite constants at every fixed j, requiring heights through j+6 for fields/conormals |

Unpaid quantities: a source-specific full correction of J_c; its price
with all actual required high norms; a positive fixed-state phase norm
lower bound if one wants an outer obstruction; a positive-source full
adjoint witness; current-source relative bounds by the next residual;
renewed eligibility, a nonstagnating iteration and a legal exact endpoint.

The quadratic comparison allowance and cubic repair debit are retained
as numbers with these constants. They are never declared below a frozen
contraction margin merely because their powers of e look favorable.

<!-- END PARAMETER_COST_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Author self-audit — not independent verification

The full packet was checked at the following mathematical transitions.

- Signs: z=-U_D, c=q-Λz, J_c=-Φ+Q, and J_c=-Ψ+(Q-Πρ).
  Material normals and FF4 give ∫Q=Π. The shell inner normal is -ν_D.
- Area: dot c includes -Hbc; dot dS=Hb dS cancels that term in
  the density derivative. The k² and -b|c|² contributions are real.
  Scalar pullback is explicitly different.
- Full operator: outgoing Λ remains in the inner term and its transpose.
  P4 verifies the constant test using the exact shell Green identity.
  Neither principal symbol nor pointwise mixed rank is used as an inverse.
- Adjoint: Λ is bilinearly transpose symmetric, not Hermitian self-adjoint.
  The observation adjoint uses the original X and forces the inner density.
- Source: the independently priced source reconstruction is internal.
  It retains finite positive h, all three coefficients, full Gram/load,
  complementary field, signed quadrature and exact physical spreads.
- Error comparison: both affine problems use the same feasible controls
  and the same physical L. Nonlinear comparison uses the old e, not an
  unproved relative bound by a new small residual. No exact range equality
  follows from an O(e) operator perturbation.
- Pairing repair: the actual current ζ and native new angle are used.
  The gain to cubic is for current debit; the observed-map debit remains
  quadratic, as does the general two-wall nonlinear remainder.
- Finite outer graph: tangential velocity is O(Bcost²), not zero.
  P24–P27 retain its J_c contribution, moving metric and physical area.
  This gives a physical estimate, not merely an infinitesimal formula.
- Scope tests: the flat-torus transport example only refutes zero-mean
  sufficiency for a general transport equation. It is not a physical
  pair, a source counterexample or a full two-wall obstruction. No actual
  outer q-zero, z-zero, phase-flow condition or lower ||J_c||/e is assumed.
- Limit: an affine or physical current correction would still need the
  unchanged observed residual and full geometry costs. The exact endpoint
  and a renewable actual-source price remain open.

Documentary checks verify copies/hashes only. No mathematical computation,
independent review or native fact_submit was performed. The current task
and common activation explicitly reserve the single gate for another
consumer. New results remain one whole author object.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Source, reading and provenance ledger

execution_backend: PHAROS. This is a documentary record, not verification.

## Controlling scope

TASK.md was read first and reread after writing the proof. It remained
the R3 conserved-inner-current assignment on the same frozen pair.
The entire activation PARALLEL24_COMMON.md was read, including its
explicit rule: "ALL other new tasks: NO fact_submit, NO gate
retries/fragments, NO new actors/Goal, no automatic next round. Return
one coherent whole S/P/RESULT and exact native GM readback with hashes,
full source/cost/quantifier ledger and complete timestamped natural report."
That current restriction controls this bounded worker round. The general
verify-proof workflow is not permission to open another gate.

The full PROBLEM.md and the current opening of expert_guidance/GUIDANCE.md
through line110 were read. OPERATOR.md lines1–55 were read. The complete
pinned PHAROS_LONG_TERM_TASK.md was read with its previously truncated
ending restored in two bounded reads. Its changing historical scope is
not used to revoke the current explicit first-output assignment.
INTERFACE.md was displayed; its fixed master observation and physical
map are used, not its historical pre-ac6 H-open status. The complete
pinned READING_LEDGER.json was read. SOURCE_INDEX.md's relevant source
and scope sections were inspected; the large all-fact enumeration was
truncated and is not credited as a complete read or a theorem review.
The first root-level COMMON.md/GUIDANCE.md guesses did not exist; the
correct task-named activation and expert-guidance paths were then read.

## Actual native retrieval and reading

All five listed facts were freshly retrieved with fact_get(with_proof=true)
using this session's project binding. Their exact returned objects are
stored in native/ID.json. Their old AUTHOR headers are part of historical
accepted payloads; current fact-graph membership is the correctness source.
No author packet has been promoted by copying it.

| Native fact | Actual reading this round and use |
|---|---|
| ac6edaca56e3ddfa | Entire statement; complete proof section5 and sections7–8, displayed untruncated. Same frozen source/output, actual angle/profile, exact source moduli, complete inverse, positive geometry and all fixed-order forward estimates. Other proof sections retrieved but not freshly read as a whole. |
| affc6ad13adab66d | Entire statement in two successive character slices; complete proof sections1–2 and6, untruncated. Complete quadrature, passive quotient, original load/Gram and actual all-three-coefficient aperture/complementary bounds. No new parameter derivative is inferred from its C0 source transfer. |
| be009316fe50f7a8 | Entire statement, untruncated. Original torus/source/continuation and positive-scale construction; detailed carrying moduli consumed via ac6/affc. Its entire proof was retrieved, not freshly reread. |
| 9c6765dbbdd8695f | Entire main statement; complete internal rank-module proof sections0–2, untruncated. Full outgoing inverse, smooth wall/Green kernels, exact scalar material derivative, normal/area distinction and bilinear DtN transpose. Later genericity/singular-rank sections were not needed or reread. |
| edce6d1507222d53 | Statement through complete one-obstacle parts1–4; complete proof section2. Original Green/source and full FF4 signs are used; the two-outgoing identity is also explicitly restated in native9c section0. No later rotational/collar conclusion is used. |

The initial broad fact_search display was oversized. It is not treated
as complete reading of returned facts. Subsequent fresh targeted native
retrieval restored all carrying portions above. No fact with the new
whole same-source comparison/cubic physical-outer conclusion was found
in the limited current search. This is not a worldwide novelty claim.

## Shared awareness and advice

The full ba7d67b49e76a4c7 main receipt was retrieved and read. It is
awareness about exact scopes, not a predecessor. The own local R1/R2
notes/events and source ledgers were read. The entire R2 statement and
the carrying source/repair proof portions were read; initially oversized
proof output was restored where needed. New P section4 independently
reconstructs the source bound, so no R2 conclusion is a correctness premise.

All three task-named advice reports were read in full, in bounded displays:
RETHLAS_ERROR_IDENTITY_ADVICE.md, PHASE_LOCAL_IMAGE_ADVICE.md and
MASTER_DUAL_LIFT_ADVICE.md in the activation. Their historical or external
primary sources were not freshly read by this worker and receive no
inherited reading credit. No historical R/J inverse, local chart occupancy,
general phase-division estimate or observation-lift theorem is imported.
P sections1–3 reconstruct the needed shell/current/adjoint identities from
native facts. P sections4–7 prove the source and cost statements within
this one packet.

Other gm_search hits were used only at summary scope, including the
verification-only search. That search returned unrelated large statements
and correction traces; the oversized output is not a complete review of
those facts or their rejections. No verdict on this packet was returned.

## Skills and actual operations

The developer-supplied query-memory, obtain-immediate-conclusions,
direct-proving, construct-counterexamples, identify-key-failures and
verify-proof SKILL.md files were read at their explicit supplied paths.
The first five inform the internal derivation, direct solves and failure
tests. The verify-proof gate is withheld by the current no-gate assignment;
no independent downstream fact is built on this unverified packet.

No external mathematical paper is newly used as a premise. Native proofs'
bibliographies are not claimed as fresh primary reading. No new external_refs
entry is asserted. No mathematical machine computation was needed or run.
File creation, JSON comparison, slicing and SHA-256 checks are documentary
operations only; they do not verify mathematics.

No new actor, Goal/model/account operation, gate, automatic successor,
other-worker private-memory read or external publication occurred. Only
the worker's own files, explicitly named shared project materials and
the shared memory/fact tools were used. Previous author packets and native
facts remain unchanged. Whole GM publication and exact readback are
documentary evidence, not a fact-graph promotion.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closurephase",
  "round": "R3",
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "task": "Conserved inner-trace phase and actual full correction image",
  "same_frozen_instance": true,
  "native_inputs": [
    "ac6edaca56e3ddfa",
    "affc6ad13adab66d",
    "be009316fe50f7a8",
    "9c6765dbbdd8695f",
    "edce6d1507222d53"
  ],
  "new_author_results": [
    "Complete actual-current density derivative and full real/master-X adjoint",
    "Actual-source O(e²) target and O(e) operator comparison; constrained complete error comparison and physical nonlinear comparison",
    "Cubic current debit for the native residual-pairing repair and O(e²) projection-adjoint change",
    "Physical finite outer graph current change bounded by H_s B(e+B)^2 with all normal/area/tangential terms"
  ],
  "not_established": [
    "Affordable actual full-source correction",
    "Finite-loss full inverse",
    "Positive-source full-operator obstruction",
    "Positive lower bound for ||J_c||/e on frozen instance",
    "Renewed relative-source bound or uniform controller",
    "Exact legal distinct original-CB pair"
  ],
  "route_worth_continuing": "uncertain",
  "first_unproved_arrow": "Actual real inner image/price in I_c a + div(bK) = -J_c at complete finite geometry costs",
  "fact_submit_calls": 0,
  "new_actors": 0,
  "goal_operations": 0,
  "mathematical_computations": 0,
  "automatic_successor": false,
  "plan_gm": "75f9ab001f2f67f4"
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  N9["native 9c: complete inverse, shape, kernel, transpose"] --> S["S3-S7: complete current and joint adjoint"]
  NE["native edce: complete Green and FF4"] --> S
  NA["native ac6: same first output and current angle"] --> F["P4: exact finite-source reconstruction"]
  NF["native affc/be009: complete source and physical seed"] --> F
  N9 --> F
  F --> C["S9-S10b: actual error comparison at paid budgets"]
  S --> C
  F --> B["S12-S14: cubic current repair and finite outer graph"]
  S --> B
  NA --> B
  C --> O["OPEN: full actual inner-current source correction or full-map witness"]
  B --> O
  O --> E["OPEN: renewed correction and exact legal distinct CB endpoint"]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_READBACK.json -->

{
  "operation": "Fresh native fact_get payload versus local saved JSON strings",
  "mathematical_verification": false,
  "checks": [
    {
      "id": "ac6edaca56e3ddfa",
      "statement_exact": true,
      "proof_exact": true,
      "predecessors_exact": true
    },
    {
      "id": "affc6ad13adab66d",
      "statement_exact": true,
      "proof_exact": true,
      "predecessors_exact": true
    },
    {
      "id": "be009316fe50f7a8",
      "statement_exact": true,
      "proof_exact": true,
      "predecessors_exact": true
    },
    {
      "id": "9c6765dbbdd8695f",
      "statement_exact": true,
      "proof_exact": true,
      "predecessors_exact": true
    },
    {
      "id": "edce6d1507222d53",
      "statement_exact": true,
      "proof_exact": true,
      "predecessors_exact": true
    }
  ]
}

<!-- END NATIVE_READBACK.json -->


