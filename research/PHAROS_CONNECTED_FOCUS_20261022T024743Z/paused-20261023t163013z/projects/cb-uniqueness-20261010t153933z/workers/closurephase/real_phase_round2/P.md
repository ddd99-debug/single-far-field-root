# Complete author proof

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED.
Native inputs: ac6edaca56e3ddfa, affc6ad13adab66d,
be009316fe50f7a8, 9c6765dbbdd8695f, edce6d1507222d53.
All new claims in S belong to this one proof. PriceR3
GM9dc8a48cd9b3792e and phaseR1 GM48f149704fd9023b are credited
method sources; their needed deductions are proved below. They are
not fact-graph predecessors. No new external theorem is invoked.

## 1. Independent source control on the frozen first path

Use the ac6 geometry and source notation, restated here to remove any
dependence on an author packet. B0 is the original torus with major
radius 32/k and minor radius 8/k. Its paid original-plane continuation
is W0. The inward parallel torus Cδ has minor radius 8/k-δ,
Γδ=∂Cδ, and g=W0|Γδ. Eδ and Pδ,y denote its complete outgoing
Dirichlet solver and physical-area kernel. Thus
W0=U_Cδ+Eδg. The fixed collar
Kδ={x:dist(x,∂B0)≤δ/4}
lies in the actual fluid of D and in the paid continuation region of W0.
The first outer path is Y_u=Y0+ufν0, 0≤u≤a_H, with D fixed.
Let ell>0 be the frozen leading-source X norm and η∈(0,1] its
positive source-angle constant from the chosen native ac6 instance;
t0=1/4 and e_* are that instance's declared controller constants.
They are fixed inputs, not selected using a target norm in this proof.

Put t_h=h³exp(-μ_ch/h). All three complete physical lifts w_h,j,
their full ordinary far-field columns F_h, the complementary field
v_h^bg and the full original load satisfy, by native ac6 §8.2 and
affc §6,
Z=t_h² A_n-ikG_h, G_h=F_h*F_h,
b_h=4πF_h(-d), Zα_h=b_h,
U_D=w_h α_h+v_h^bg.                                   (P1)
Here A_n is the actual real symmetric target at the same six roots.
Set Hhat=w_h/t_h, Fhat=F_h/t_h, Ghat=Fhat*Fhat,
bhat=4πFhat(-d), c_h=t_hα_h. Division of the full equation gives
c_h=(A_n-ikGhat)^(-1)bhat, U_D=Hhat c_h+v_h^bg.
All three coordinates, original load and Gram cross entries remain.

For each actual aperture p define the normalized physical trace
measure μ_h,j=t_h^-1 Tr_Γδ(w_h,j)dS. It is supported on all actual
apertures; ν_bg=Tr_Γδ(v_h^bg-U_Cδ)dS is the full complementary trace.
The kernel formula on G_Cδ gives EXACTLY
W0-U_D=EδΞ_h,
Ξ_h=g dS-ν_bg-Σ_j c_h,j μ_h,j.                         (P2)
This is the homogeneous exterior restriction of the complete field;
the lift/complementary volume forcing cancels in P1. It does not
discard the cavity, any channel, or the third coordinate.

For bookkeeping at the original endpoint y_p, let
m_pj=μ_h,j(aperture p) and
σ_pj=μ_h,j|aperture p-m_pjδ_y_p. Then
μ_h,j=Σ_p(m_pjδ_y_p+σ_pj), with σ_pj of zero total mass. The exact
spread contribution at x in Kδ is
∫aperture p [Pδ,y(x)-Pδ,y_p(x)]dμ_h,j(y).              (P3)
It is retained, not replaced by zero. Positive-h masses can be complex.

We now estimate P2 in every fixed C^j(Kδ) norm, using quantities
chosen independently of the value of that norm. Define
K_j0=sup_y ||Pδ,y||Cj(Kδ),
K_j1=sup_y ||∇Γδ,y Pδ,y||Cj(Kδ).
Both are finite. Indeed the complete kernel formula is
Pδ,y(x)=∂ν_y Φ_k(x-y)
        -Λ_Cδ[Φ_k(x-·)|Γδ](y), Φ_k(z)=exp(ik|z|)/(4π|z|).
The two compact sets have separation at least 3δ/4. Every fixed
derivative of the load is bounded. Native 9c's complete inverse and
boundary estimates bound the scalar DtN in every fixed Sobolev order.
Applying them after x differentiation and then surface Sobolev
embedding gives precisely the stated finite kernel constants.
Their values can depend badly on δ; δ is already fixed.

Let fδ=(Re g,Im g,cosφ) and H0=Eδ fδ. The native n×n shifted
periodic grid has spacing s0=2π/n and raw real rows
v_p=s0²Jδ(y_p)fδ(y_p). For the C^j(Kδ)-valued periodic three-column
function K(θ,φ)=Jδ(θ)Pδ,Yδ(θ,φ)fδ(θ,φ)^T, four integrations by
parts bound its Fourier coefficients by
M_j4(1+|l|²)^-2, l∈Z².
This summable majorant justifies the Fourier expansion in that
Banach space: its Fejér means converge uniformly by uniform
continuity, and the absolutely convergent series has those means.
Only l=nq survives the shifted product grid; shift phases have
absolute value one. Thus
||H_raw-H0||Cj≤C_Q M_j4 s0^4.                         (P4)
This is signed quadrature cancellation before taking the norm.

The native perturbation of all real rows has total size at most
s0^8. One original row of size at most V_*s0² is deleted, and the
actual feedback row has norm at most C_ζs0^8. Here
V_*=sup Jδ|fδ| and C_ζ is the fixed native feedback constant.
Consequently, for the actual finite columns H_n,
||H_n-H0||Cj≤D_j s0²,
D_j=C_Q M_j4+K_j0(V_*+1+C_ζ),                         (P5)
after enlarging fixed component-norm constants. s0≤1 is native.

Take also the product source norm N consisting of Yplus and the
smooth full far-field norm controlling evaluation at -d. The same
kernel argument gives ||H_n-H0||N≤D_Ns0². Put c0=(1,i,0)^T and
ρ(H)=-Im(c0*b(H))/(k||H^∞c0||²), b(H)=4πH^∞(-d).
The complete original-load identity gives ρ(H0)=1. Native affc
§2 gives the fixed column neighborhood with denominator at least
||H0^∞c0||²/2, 3/4<ρ(H_n)<5/4, and a finite Lipschitz constant
C_ρ for this quotient. The derivative uses both its numerator and
denominator. With c_n=ρ(H_n)c0 and G_j=||Eδg||Cj,
||Eδg-H_n c_n||Cj≤A_j s0²,
A_j=C_ρD_N G_j+(5√2/4)D_j.                           (P6)
No passive scalar or third interpolation equation has been removed.

Here is the transfer of the ALREADY paid positive-h error. Native
ac6 (8.3)-(8.5) provides positive K_0^+,K_1^+,H_K,g_K, constants
M_TV,C_bg,C_c, aperture mass error e_mass, diameter d_ap, and
e_c=2(Δ_b+kΔ_G C_c)/(k g_K), with
e_H^+=√3(K_0^+ e_mass+K_1^+ d_ap M_TV),
Eplus=C_bg K_0^+h³+e_H^+C_c+(H_K+e_H^+)e_c
                         ≤s0² ell η/32.             (P7)
K_0^+,K_1^+ are positive full Yplus kernel constants, not measured
residuals. The full coefficient identity is
c_h-c_n=(A_n-ikGhat)^(-1)
       [(bhat-b_n)+ik(Ghat-G_n)c_n].                  (P8)
Its plus sign follows by subtracting both full matrix equations.
Since Ghat≥g_K I/2, imaginary energy gives inverse norm at most
2/(k g_K), yielding the native e_c. This includes c_h,3.

Let H_j be a finite column bound throughout the original source box;
one choice is K_j0 σ_max Σ_p|r_p|, with the native maximum strength
σ_max and fixed norm-equivalence factors. Put
L_j=max(1,K_j0/K_0^+,K_j1/K_1^+,H_j/H_K).
P3, the actual mass errors and the diameter bound imply
||Hhat-H_n||Cj≤√3(K_j0 e_mass+K_j1d_ap M_TV)≤L_j e_H^+.
Keep the signed coefficient decomposition
Hhat c_h-H_n c_n=(Hhat-H_n)c_n+Hhat(c_h-c_n).
The complementary trace bound then gives
||U_D-[U_Cδ+H_n c_n]||Cj
 ≤C_bg K_j0h³+L_j e_H^+C_c+(H_j+L_j e_H^+)e_c
 ≤L_j Eplus.                                         (P9)
Every comparison is between the same nonnegative source moduli.
There is no exterior-to-wall inversion.

Combining P6-P9,
||W0-U_D||Cj(Kδ)≤s0² Ztilde_j,
Ztilde_j=A_j+L_j ell η/32.                            (P10)
Let C_Yj be the finite C^j composition bound under every Y_u, and
W_j=sup_(0≤u≤a_H)||fν0·∇W0∘Y_u||Cj.
Since W0 vanishes on ∂B0,
W0(Y_u)=∫_0^u fν0·∇W0(Y_v)dv.
Native ac6 supplies a_H≤t0 e0/v0,
e0≤c_+s0²ell, and e_u≥c_-s0²ell, where
c_+=1+η/16 and c_-=(47/64)(1-η/16)>0.
Because T_u=U_D|Σ_u, P10 proves
||T_u∘Y_u||Cj
 ≤s0²[C_Yj Ztilde_j+t0 c_+ell W_j/v0]
 ≤Z_j e_u,
Z_j=[C_Yj Ztilde_j+t0 c_+ell W_j/v0]/(c_-ell).          (P11)
No new threshold is imposed on h for a larger j. Only the finite
forward constants change. This internally establishes the part of
PriceR3 used here, with the full exact source retained.

The same constants and the paid atlas/area conversions provide
||T||H^r(Σ)≤Z^H_r e for every fixed integer r≥0.
The actual current q and ζ have every fixed derivative bounded by the
complete original-plane inverse and ac6 §5.4. Also m>0: zero complete
Dirichlet and conormal data would extend U_B by zero through a wall
patch, force it to vanish by Helmholtz continuation, and contradict
its original plane plus outgoing scattered part. On the compact
executed path the continuous positive m has a positive minimum.
This concerns the forward field, not a desired target ratio.

## 2. Current centering and its independent source norm

On G_B, U_D-U_B is outgoing with trace T; exterior uniqueness gives
U_D-U_B=E_BT and ∂N U_D=q+ΛT.
Native 9c's material shape formulas therefore give, for normal
velocities (a,b),
dot T=-C_a+b(q+ΛT), dot q=-Λ(qb)-Hbq, dot dS=Hb dS.
The direct product b|q|² is real. Differentiating Φ dS gives A in
S(5); the curvature contribution in dot q cancels the area term.
This cancellation does not remove curvature from dot(|q|²dS).

Native edce's original Green identity, or subtraction of the two
same-incident optical laws, gives ∫ΣΦ=γ||F_B-F_D||²=Π.
Its derivative is ∫A=2γ Re∫F_Lu conjugate(F_R).
Differentiating |q|²dS gives Bq(b)dS. Quotient differentiation of
(|q|²dS)/m gives β_b dS with Bq and β_b exactly as in S(4).
Now differentiating (Φ-Πρ)dS proves S(5) completely.
In particular ∫β_b=∫A°u=0. Tangential relabeling would add
divΣ(τΨ); none is used in the present normal graph at the output.

For the transpose, -Im∫ψ T conjugate(Λ(qb))
=Im∫ψ conjugate(T)Λ(qb)
=Im∫qb Λ(ψ conjugate(T)).
The last equality uses the BILINEAR transpose reciprocity of Λ.
It is not Hermitian self-adjointness. Applying the same transpose
calculation to Bq, and moving the optical projection to ψhat, gives
S(6). The separated inner kernel gives its g_D component by Fubini.
These formulas initially hold on smooth tests and extend continuously
to the stated Sobolev duals.

Here are finite independently defined constants for S(7).
Write r=s-1, let M_r be a multiplication constant
||vw||H^r≤M_r||v||C^r||w||H^r, and
N_ρ=1+||ρ||H^r||1||H^(-r).
The Leibniz formula in each fixed surface chart, followed by its
finite norm equivalences, supplies M_r. The scalar projection
z↦z-ρ∫z has norm at most N_ρ. Thus
D_s=M_r||q||C^r Z^H_r+γe_*||ρ||H^r
gives ||Ψ||Z_s≤D_s e.                               (P12)

Let D_Λ,s bound the complete Λ:H^s→H^(s-1), and put
P_s=N_ρ M_r[
 ||ζ conjugate(q)||C^r D_Λ,s Z^H_s
 +||Λ(qζ)||C^r Z^H_r]+γe_*||β_ζ||H^r.               (P13)
Every quantity is determined from complete forward kernels, current
geometry and P11 before seeking a phase control. S(5), P11 and
Π≤γe² prove ||A°h0||Z_s≤P_s e.
P13 includes the current optical scalar and all of β_ζ, including
the denominator derivative and curvature. There is no division by q.

This shows both why the proposed repair is small and what it does
not prove. A bound on the scalar Π is quadratic; the independent
centered spatial norm P12 is only linear. Neither P12 nor P13
asserts a small inverse constant.

## 3. Restoring the master-X pairing and its exact adjoint cost

Let K_E(x)=q_E(x)Obs P_E,x, an X-valued smooth function on the
complete wall of E=D,B. Its smoothness follows from positive
separation of the walls from the original observation annulus and
the complete FF4 kernels. Direct Cauchy-Schwarz gives
||Lu||X≤L_0||u||L²⊕L²,
L_0²=∫Γ||K_D||X²+∫Σ||K_B||X².                       (P14)
This includes full own-exterior inverses and potentially large
inner conormal norms. We may take L_s=L_0 with the spectral Sobolev
normalization. In C^6 one can take, for example,
C_L=L_0 sqrt(area(Γ)+area(Σ)).
No inner inverse has been bounded by the outer one.

Native ac6's first-output qualification gives the ACTUAL inequality
D_R≥(η/2)e||V||X≥d0e, d0=ηv_-/2.
Since Lh0=-V, S(8) yields
(R,Lu#)_R=(R,Lu)_R-t(u)D_R=-κe².
Cauchy-Schwarz and P14 bound
|t(u)|≤[||Lu||X+κe]/d0.
The triangle inequality gives all control costs S(10)-(11).
Multiplying this scalar bound by P13 gives the centered debit.
This calculation makes no assumption about the sign of (R,Lu).

For κ=0, χ(u)=(R,Lu)_R is a continuous real functional,
χ(h0)=-D_R, and Pu=u+χ(u)h0/D_R. Thus χ(Pu)=0 and P²=P.
Pairing A°Pu against ψ gives
〈A°Pu,ψ〉=〈A°u,ψ〉+χ(u)〈A°h0,ψ〉/D_R.
This proves S(12). Furthermore
||L*R||U_s'≤L_s e and
|〈A°h0,ψ〉|≤P_s e||ψ||Z_s'.
Dividing by D_R≥d0e proves the all-test estimate S(13).
No claim identifies this boundary test with a master-X adjoint.
The only master-X functional here is the explicit legitimate
χ=L*R. This avoids the representability error identified in the
ordinary-annihilator and phase-zero advice.

S(14) follows by adding the centered debit to the given phase error.
Its premise is deliberately not asserted to have been solved.
The paid implication has the useful threshold
d_s≥2(P_s/d0)(L_sM+κ)e²/(1-ε)
⇒ ||Ψ+A°u#||Z_s≤(1+ε)d_s/2.                          (P15)
When that threshold fails, one has instead the stated quadratic
allowance, not a contraction certificate.

The actual optical derivative remains
dot Π(u#)=2γ Re∫F_Lu# conjugate(F_R).
Its magnitude is at most 2γe||Lu#||X, hence quadratic when the
control cost is linear in e. Its SIGN need not follow from (9):
the master-X pairing also contains the annulus and differentiated
angular terms. The entire optical derivative was already included
in A°; it is not silently identified with residual descent.

## 4. Local physical realization with all geometry and remainder costs

The output pair has a strictly positive gap g, positive complete reaches,
positive marked channel radii, and finite complete outgoing inverse
norms K_D,K_B. Choose disjoint normal collars with widths smaller than
one eighth of g and of the relevant reaches, and inside |x|<44/k.
A fixed real normal cutoff extends each height to an ambient vector
field. Its C^j norm is at most E_E,j times the height C^j norm;
E_E,j is the finite product/chain-rule sum involving the actual atlas,
normal and cutoff derivatives through j. It retains the small positive
inner h scales.

Fix an integer s≥4 and p=s+8. There is a positive height radius r_geo
in the C^p product norm with the following explicit kinds of tests:
E_E,1 r_geo<1/4; E_E,0 r_geo<collar_width/4;
(E_D,0+E_B,0)r_geo<g/4;
K_E c_E E_E,1 r_geo<1/2 for E=D,B.                    (P16)
Here c_E bounds the full pulled weak-operator perturbation per unit
ambient C¹ norm. Include also the finite Fermi-chart differential
and off-diagonal separation tests that retain half of each reach.
If the marked current class C is to be retained, include
r_geo<min_i δ_i/(2 max(1,L_i)),
where δ_i is each actual positive output slack and L_i its finite
local Lipschitz bound in C^p. These bounds come from the same full
inverse/normal/area calculation, not from assumed future success.
One may shrink this single positive radius once; no source parameter
is changed.

For ||v||C^p<r_geo the contraction equation x=z-V(x) gives a global
ambient inverse. Independent maps preserve the connected material,
complete connected wall, own connected fluid and one-sided topology.
P16 retains positive gap and complete reach; the inner channel cores
retain their metric/separation margins. All sources on the complete
wall move with their own body; no fluid branch is removed.

For clarity the finite forward constants used below can be defined
without a target inverse. On each truncated complete exterior use
coefficients det F F^-1F^-T and det F, F=I+DV, the unchanged complete
sphere DtN and the original plane load. Matrix derivatives on
||F-I||≤1/4 have finite maxima at each fixed order. The inverse norm
is ≤2K_E. For a finite parameter multiindex μ the exact recursion is
A_v ∂^μU_v
 =-Σ_(0<ν≤μ) binom(μ,ν)(∂^νA_v)∂^(μ-ν)U_v.          (P17)
Start with ||U_v||H¹≤2K_E||ell_p||. This recursively bounds all
parameter derivatives, using the full inverse each time. Native
9c/ac6 collar estimates, applied after tangential difference quotients
and recovery of normal derivatives from the elliptic equation, give
each fixed required spatial order. The physical normal/area formulas
are
N_v∘χ=F^-T N/|F^-T N|,
χ* dS_v=det F |F^-T N| dS.                            (P18)
The denominator m_v stays above m/2 after one further shrink of
r_geo, using the same forward bounds.

For example the observer's quadratic remainder is bounded by
Q_R||v||C^p², where a permissible Q_R is the sum over both bodies of
(C_obs/2)[2(2K_E)^3 c_E1²+(2K_E)^2 c_E2]||ell_p||,
with the extension and coefficient norms included in c_E1,c_E2.
P17, the collar constants and P18 similarly bound the full second
Fréchet derivative of the pulled centered density. Let Q_s be half
the resulting bound C^p×C^p→Z_s, increased to at least one.
These are complete forward constants on an independently specified
small height ball. In particular they are not defined by
||Ψ||/e² or by a successful controller.

For v=θu#, 0≤θ≤1 in that ball, let Ψ_θ denote the current
centered density pulled to the original Σ with its full physical
Jacobian (not merely the scalar composed with the wall map). This proves
R_θ=R+θLu#+N_R, ||N_R||X≤Q_R θ² U²,
Ψ_θ=Ψ+θA°u#+N_Ψ, ||N_Ψ||Z_s≤Q_s θ² U²,              (P19)
where U=||u#||C^p. All products of source, normal and current-area
derivatives are included in P17-P19. The observer remains fixed.

Let W=||Lu#||X. The coefficient
J_R=W²+2(e+W)Q_R U²+Q_R²U^4
is strictly positive, since (R,Lu#)=-κe² implies W>0.
Expanding the full squared norm, retaining the cross and square
terms, gives
||R_θ||X²≤e²-2κθe²+θ²J_R.
A valid explicit positive choice is
θ=min{1,1/(2κ),r_geo/(2U),κe²/J_R}.                  (P20)
U>0 for the same reason. Hence
||R_θ||X²≤(1-κθ)e²<e².                               (P21)
This is a local physically realized decrease for every supplied u.
If desired e_θ>0 follows by additionally shrinking θ until
θW+Q_Rθ²U²<e/2. Such a smallness condition has an explicit positive
solution, for example the minimum with e/(4W) and sqrt(e/(4Q_RU²)).
It is not needed to infer the strict decrease.

Ambient C^j displacements and lengths are ≤θ E_E,j||u#_E||C^j.
Inverse-map costs follow recursively by differentiating χ∘χ^-1=I:
the first inverse derivative is bounded by 4/3, and each higher one
is a finite partition sum involving lower inverse derivatives and
the corresponding derivatives of χ. Differentiating that recursion
in θ bounds cumulative length. P18 costs one additional derivative
for normal and area norms. Regraphing uses the retained Fermi-map
inverse and its positive differential/separation margins. P17 then
gives complete pulled field and conormal C^j costs with finite
constants through the heights' C^(j+6) norms. All these finite
constants retain K_D,K_B, the actual channel scales and fixed charts.
Nothing here asserts uniformity over later states.

For an approximate phase-solving u as in S(14), P19 yields the
fully debited consequence
||Ψ_θ||Z_s
 ≤[1-θ(1-ε)]d_s
   +θ(P_s/d0)(L_sM+κ)e²+Q_s θ²U².                   (P22)
If additionally U≤M_p e, the final term is Q_sθ²M_p²e².
This is the exact simultaneous estimate. A source norm at quadratic
scale cannot be declared contracted without comparing these terms.
Neither a new phase solver nor a renewed source law is inferred
from the local realization.

## 5. The mixed construction, its prices and its exact residual scope

For independent normal graphs D_α and B_β, the complete physical
solutions depend on their OWN parameters. Because both ambient maps
are identity on the master observer, exact subtraction gives
R(α,β)=Obs U_Bβ-Obs U_Dα.
The common incident plane cancels. Thus its rectangle difference is
identically zero, not merely smaller than second order. This fact
was already noted in R1; the joint target witness below makes its
scope precise rather than claiming it as a newly discovered identity.

For the phase density, start instead with the inner derivative
-Im(conjugate(q_Bβ)V_D(a)|Σβ)dSβ.
The current outer normal derivative of V_D(a) is ΛC_a by complete
exterior uniqueness. Differentiate q_Bβ, this trace and physical
area. The curvature terms cancel, leaving
M=Im[C_a conjugate(Λ(qb))-b conjugate(q)ΛC_a].
The complete outgoing cross Green identity of native edce gives
∫Σ{b conjugate(q)ΛC_a-C_a conjugate(Λ(qb))}
 =2iγ∫S²F_VD(a) conjugate(F_VB(b)).
Taking negative imaginary parts proves the second equation of S(17).
The mixed derivative of Π(ρdS) is
[(∫M)ρ+Π_D(a)β_b]dS, because ρdS depends only on B.
This proves every term of S(15). No T-dependent term is appended
to M; T remains in Π_D through its actual far-field pairing.

The master-X energy must be computed separately. For J=||R||X²/2,
J_αβ=(R_α,R_β)_R+(R,R_αβ)_R
     =-(Obs V_D(a),Obs V_B(b))_R.                    (P23)
The last pairing includes ALL Cartesian observer derivatives and
ALL FF4 covariant derivatives in the original X. The FF4 L² cross
term in the optical law is only one part of this full pairing.

The finite nonzero local construction retains its complete price.
For any y∈Σ the smooth kernel P_D(y,x) is not identically zero on Γ.
Otherwise the outgoing Green function, as a function of x, would
have zero Cauchy data there; extension and continuation on the
connected punctured exterior would contradict its pole at y.
q_D has no open zero patch, for the same original-plane uniqueness
reason used for q. Thus P_D(y,x0)q_D(x0)≠0 somewhere. A real
nonnegative physical-area unit bump a near x0 can be fixed with
|C_a(y)-P_D(y,x0)q_D(x0)|
       <|P_D(y,x0)q_D(x0)|/2.
It has finite norms at each fixed order and C=C_a(y)≠0.

Native 9c's complete rank module supplies punctured real outer
rank at a q-zero. Its kernel proof also handles a nonzero q value:
in a tangent chart at y,
Re K(y,x)=|x-y|^-3/(2π)+O(|x-y|^-2),
Im K(y,x)=B0+O(|x-y|), B0>0.
If all q(x)K(y,x) lay in one real line, rotate that line to the
real axis and write the rotated q=u+iv. Let m0 be its finite least
nonzero Taylor degree; m0=0 at a nonzero q value. The imaginary
equation Av+Bu=0 and A≥c|x-y|^-3 imply v=O(|x-y|^(m0+3)).
Its leading terms are
v_(m0+3)(ω)/(2π)+B0u_m0(ω)=0.
Opposite parities at ω and -ω force u_m0=0, a contradiction.
The finite nonzero jet and kernel statements are the native 9c
inputs; no q-division or freely chosen complex speed occurs.

Hence choose real physical bumps b1,b2 on disjoint small punctured
supports with z_j=Λ(qb_j)(y) real-linearly independent. Set
Δ=Im(conjugate(z1)z2). Solving this actual real two-by-two system
gives S(19), and the triangle inequality gives S(20).
Since b=0 near y, M(a,b)(y)=Im(C conjugate(iC))=-|C|².
At q(y)=0, both ρ(y) and β_b(y) vanish, so the same value holds
for M°. The actual first-H statement certifies inner zeros only.
We have not presumed any outer q-zero, transverse or otherwise.

For a full norm bound, positive wall separation gives
||C_a||H^(s+1)(Σ)≤K_DΣ,s||a||L²(Γ),
where K_DΣ,s may be taken from the L² norms of all y derivatives
through s+1 of P_D(y,x)q_D(x), including chart factors.
Let B_s bound b↦β_b from H^s to H^(s-1); its formula S(4)
and the full Λ bound give B_s using m^-1,m^-2,q,H and area.
Leibniz estimates give a finite c_s such that
||M°(a,b)||Z_s
 ≤N_ρ c_s K_DΣ,s||a||L²||b||H^s
       +2γe||Obs V_D(a)||X B_s||b||H^s.              (P24)
Here |Π_D(a)|≤2γe||Obs V_D(a)||X uses the entire outgoing
far field. P24 retains the optical mean subtraction through N_ρ.
Substitution of S(20), and the finite C^j-to-H^s conversion, makes
the determinant |Δ|^-1, both bump profiles, K_DΣ,s and both
complete inverse dependencies explicit. It supplies no uniform
lower bound on Δ and no inverse estimate on functions of y.

For parameters α,β the construction is physically realized when
|α|E_D,1||a||C¹<1/4, |β|E_B,1||b||C¹<1/4,
|α|E_D,0||a||C⁰+|β|E_B,0||b||C⁰<g/4, and
K_Dc_D|α|E_D,1||a||C¹<1/2,
K_Bc_B|β|E_B,1||b||C¹<1/2,
together with the reach, channel and class-slack tests of P16.
These are concrete finite costs of these chosen profiles.
P17 through three parameter derivatives bounds the mixed-density
remainder by
C_s |αβ|(|α|+|β|)
in Z_s, with C_s retaining the above profile and inverse constants.
The residual rectangle remains exactly zero for all these parameters.

P24 gives a bounded bilinear map to Z_s and hence a bounded linear
map on the projective tensor completion T_s: for a finite tensor
Σ_i a_i⊗b_i, sum the bound by
C_s Σ_i||a_i||H^s||b_i||H^s and take the infimum over decompositions.
Its second output component, the mixed residual coefficient, is zero.
Equip Z_s⊕X with its Hilbert product norm. Then S(18) has norm one
since ||R/e||X=1. It vanishes on every such tensor output and pairs
to -e with (-Ψ,-R). Moreover
||π_X(Bmix w-(-Ψ,-R))||X=e
for EVERY tensor w. This is an exact actual-target obstruction
to the mixed-only actuator. Adding any number of mixed profiles,
raising the input regularity or admitting finite derivative loss
does not change its zero second component. It is not an obstruction
to the full first-order ordinary operator, whose h0 component has
the strictly favorable pairing S(3).

A nonzero mixed phase at a point therefore cannot itself supply
a term (R,R_αβ)_R: that term is zero. Pure second derivatives of
each own-wall field and the cross energy P23 remain in an actual
two-parameter step. Nor can a four-state rectangle difference be
treated as a single new physical residual control.

## 6. Direct attempts at the remaining actual phase estimate

The first direct attempt seeks a right inverse of A° using the
outer order-one term. The complete scalar principal coefficient is
Φ-2Πρ, multiplying |ξ|. The factor two comes from differentiating
the CURRENT |q|², not from Ψ alone. P11-P13 bound this coefficient
and the whole forward operator; they supply no positive lower bound,
range theorem or inverse price. Its degeneracy on this actual moved
outer wall has not been established or ruled out. Thus no failure
of all finite-loss estimates follows from this attempt.

The second attempt adds the separated inner transfer and the
independent mixed term. P24 pays their forward cost, including
actual profile determinants, but finite pointwise spanning supplies
no full-wall inverse. S(16)-(18) show precisely why an isolated mixed
actuator cannot by itself provide original-residual correction.
The formulas in §3 remove the extra first-order residual-pairing obstruction
AFTER a suitable phase control exists, but do not supply that control.
This distinguishes the present progress from another conditional
inverse or another derivation of first variation.

There are two informative counterchecks, with carefully different scopes.

First, optical centering plus all fixed-order relative trace bounds
does not imply that the centered source is quadratic. This is the
PriceR3 outgoing diagnostic, reconstructed to evaluate its centered
norm exactly. On the actual B choose a nonconstant real smooth ψ
supported where q≠0 with ∫|q|²ψ=0. Two real bumps with their
positive weighted integrals subtracted construct such a ψ.
Let A=E_B(qψ), C=E_B q and m=∫|q|². For small t>0 the map
b↦-(γ/m)||tF_A+bF_C||²
is a contraction on [-C0t²,0], with C0=4γ||F_A||²/m, after reducing
t so C0t||F_C||≤||F_A|| and its derivative bound is <1/2.
Its fixed point b(t) satisfies b(t)m=-γ||tF_A+b(t)F_C||².

Define the outgoing diagnostic R_t=i Obs(tA+b(t)C), with boundary
trace z_t=iq(tψ+b(t)) and formal T_t=-z_t. It obeys exactly
∫Im(conjugate(q)T_t)=γ||F_Rt||².
The optical centering cancels b(t) exactly:
Ψ_t=-t|q|²ψ.                                        (P25)
Exterior uniqueness gives ||Obs A||X>0, so
e_t=||R_t||X=t||Obs A||X+O(t²).
Every fixed trace norm is O(e_t), while
||Ψ_t||Z_s/e_t→|||q|²ψ||Z_s/||Obs A||X>0.
Thus the proposed quadratic inference is false under only those
two weakened hypotheses. This diagnostic is NOT asserted to be
the residual of any legal inner body or to satisfy the frozen
finite source P1-P3. It does not refute the actual-target estimate.

Second, the suggested local zero witness must retain its target
and nonlocal tail. At an outer q-zero y0, if one exists,
Ψ(y0)=0. For the physical delta distribution δ_y0, the exact
transpose S(6) has inner component zero and outer component
Im[q conjugate(T(y0))Λδ_y0].                          (P26)
All centering corrections vanish for this test. If T(y0)=0 the
delta annihilates the operator but ALSO the actual target.
If q has real-rank-two derivative and T(y0)≠0, its nonzero linear
jet times the real |x-y0|^-3 kernel shows that P26 is not zero.
A principal-symbol zero cannot discard this distribution.
Neither an outer zero nor its transversality is supplied by the
native inner-zero charts.

Likewise, for a fixed nonzero Ψ and fixed relative tolerance ε>0,
a norm-one sequence in Z_s' weakly converging to zero has
〈Ψ,ψ_j〉→0. The numerator of the candidate price lower bound
|〈Ψ,ψ_j〉|-ε||Ψ||Z_s
is eventually negative. A high-frequency near-annihilator without
a positive ACTUAL source pairing is not a price witness.
This observation uses only the definition of weak convergence.
It does not rule out finite-frequency tests, varying tolerances,
or a different genuine physical construction.

Accordingly no actual full A° near-annihilator witness, no complete
finite-loss inverse, and no actual phase contraction is claimed.
The exact mixed-only witness is the narrower result S(18).
The remaining load-bearing task is a source-specific full spatial
estimate for the complete A° or its residual-neutral projection
A°P, with costs compatible with P22. Whole ordinary-annihilator
classification and the general spectral price remain separate
assigned threads. No new physical state, source parameters,
verification submission, actor or automatic successor was used.
