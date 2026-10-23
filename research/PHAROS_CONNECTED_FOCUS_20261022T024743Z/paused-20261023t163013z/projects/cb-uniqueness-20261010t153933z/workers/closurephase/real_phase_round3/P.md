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
